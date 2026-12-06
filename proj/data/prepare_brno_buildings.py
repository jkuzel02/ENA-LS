"""Příprava a zjednodušení datasetu budov s výškami (EUBUCCO v0.2) pro Brno + rozdělení pro ArcGIS Online."""

from pathlib import Path
import math
import geopandas as gpd
import pyogrio
from pyproj import Transformer

INPUT_GPKG = Path(
    "/Users/vojta/.gemini/antigravity/brain/386b9b1b-2bd0-486d-8208-b3224e7205e0"
    "/browser_sandbox/downloads/CZ06.gpkg"
)
OUTPUT_DIR = Path(".")
BRNO_BBOX_4326 = (16.40, 49.09, 16.75, 49.30)
TARGET_COLS = ["id", "height", "type", "age"]
MAX_FEATURES_PER_FILE = 45_000
SIMPLIFY_TOLERANCE_M = 0.2


def main() -> None:
    # 1. Načteme metadata bez načítání celého kraje do RAM
    info = pyogrio.read_info(INPUT_GPKG)
    src_crs = info["crs"]
    available_fields = set(info["fields"])
    cols_to_read = [c for c in TARGET_COLS if c in available_fields]

    # 2. Převod bboxu do metrického CRS souboru (EPSG:3035) pro rychlý prostorový filtr
    transformer = Transformer.from_crs("EPSG:4326", src_crs, always_xy=True)
    minx, miny = transformer.transform(BRNO_BBOX_4326[0], BRNO_BBOX_4326[1])
    maxx, maxy = transformer.transform(BRNO_BBOX_4326[2], BRNO_BBOX_4326[3])
    read_bbox = (minx, miny, maxx, maxy)

    # 3. Načtení budov v oblasti Brna (stále v metrickém CRS EPSG:3035)
    gdf = gpd.read_file(
        INPUT_GPKG,
        bbox=read_bbox,
        columns=cols_to_read,
        engine="pyogrio",
    )
    if gdf.crs is None:
        gdf = gdf.set_crs(src_crs)

    # 4. Zjednodušení geometrie o 0.2 m v metrickém CRS před převodem do EPSG:4326,
    #    aby polygony neměly zbytečně moc vrcholů a nezasekly Map Viewer
    gdf["geometry"] = gdf.geometry.simplify(SIMPLIFY_TOLERANCE_M, preserve_topology=True)

    # 5. Validace geometrií a sjednocení na jednoduché Polygony
    invalid_mask = ~gdf.geometry.is_valid
    if invalid_mask.any():
        gdf.loc[invalid_mask, "geometry"] = gdf.loc[invalid_mask, "geometry"].make_valid()

    gdf = gdf[~gdf.geometry.is_empty & gdf.geometry.notna()].copy()
    gdf = gdf[gdf.geometry.geom_type.isin(["Polygon", "MultiPolygon"])].copy()
    if (gdf.geometry.geom_type == "MultiPolygon").any():
        gdf = gdf.explode(index_parts=False).reset_index(drop=True)
        gdf = gdf[gdf.geometry.geom_type == "Polygon"].copy()

    # Opětovná kontrola validity po simplify/explode
    invalid_after = ~gdf.geometry.is_valid
    if invalid_after.any():
        gdf.loc[invalid_after, "geometry"] = gdf.loc[invalid_after, "geometry"].make_valid()
        gdf = gdf[gdf.geometry.geom_type == "Polygon"].copy()

    # 6. Ošetření NaN výšek
    if "height" in gdf.columns:
        gdf["height"] = gdf["height"].fillna(0).astype(float)

    # 7. Seřazení podle Y souřadnice (od jihu na sever) ještě před převodem, aby části tvořily čisté pásy
    gdf["_sort_y"] = gdf.geometry.centroid.y
    gdf = gdf.sort_values("_sort_y").drop(columns=["_sort_y"]).reset_index(drop=True)

    # 8. Převod do EPSG:4326 (WGS 84) pro ArcGIS Online
    gdf = gdf.to_crs("EPSG:4326")

    total = len(gdf)
    num_parts = math.ceil(total / MAX_FEATURES_PER_FILE)
    print(f"Celkový počet budov po zjednodušení a validaci: {total:,}")
    print(f"Rozděluji do {num_parts} souborů po max. {MAX_FEATURES_PER_FILE:,} budovách:")

    for i in range(num_parts):
        start = i * MAX_FEATURES_PER_FILE
        end = min((i + 1) * MAX_FEATURES_PER_FILE, total)
        part = gdf.iloc[start:end].copy()
        out_path = OUTPUT_DIR / f"brno_buildings_part{i + 1}.gpkg"
        part.to_file(out_path, driver="GPKG", engine="pyogrio")
        size_mb = out_path.stat().st_size / (1024 * 1024)
        print(f"  - {out_path.name}: {len(part):,} budov ({size_mb:.2f} MB), bbox={tuple(round(x, 4) for x in part.total_bounds)}")


if __name__ == "__main__":
    main()
