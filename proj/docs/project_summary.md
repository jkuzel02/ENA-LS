# CoolRoute Brno – Souhrn provedené práce a postupu

Tento dokument shrnuje všechny datové, analytické, kartografické a aplikační kroky, které byly provedeny v rámci projektu **CoolRoute Brno** (ENA-LS). Může sloužit jako podklad pro progress report, závěrečnou prezentaci i obhajobu projektu.

---

## 1. Přechod z pilotní oblasti na celé město Brno
Původně byl projekt omezen na pilotní oblast centra Brna (`PilotniOblast.zip`). Po konzultaci s vyučujícím byl rozsah rozšířen na **celé město Brno včetně Bystrce a Brněnské přehrady**:
- Ze základní mapy byla odstraněna vrstva `Interest area` i duplicitní/surové vrstvy (`Průzkum maloobchodní sítě`, staré `Buildings - old`, duplicitní `Benches` a `Coffee and Tea`).
- Všechny vrstvy v mapě byly sjednoceny do čistého anglického názvosloví (`Comparison routes`, `Benches`, `Cafes & Restaurants`, `Public transport stops in Brno (MHD)`, `Stairs`, `Sidewalks`, `Pedestrian crossings`, `Public transport routes / transit_routes`, `Buildings`, `Drinking fountains`, `Drinking fountains - cooler zone`, `Watercourses`, `Watercourses - cooler zone`, `Brno reservoir`, `Trees and bushes`, `Green surfaces`, `Temperature`).

---

## 2. Příprava a zpracování dat (lokálně v Pythonu)

### A. Lavičky pro celé Brno (`benches_brno_clean.geojson`)
- Ze zdrojového exportu z Overpass Turbo (`src/Benches_BrnoCele.geojson`) byl Python skriptem vyčištěn dataset **7 438 laviček** pro celé Brno:
  - sjednocení všech geometrií (body, linie, polygony) na čistý `Point` (požadavek ArcGIS Online),
  - odstranění problematických OSM klíčů se znakem `@` a vnořených struktur,
  - zachování čistých atributů: `osm_id`, `backrest`, `covered`, `material`, `seats`.

### B. 3D budovy s výškami z EUBUCCO v0.2 (`prepare_brno_buildings.py`)
- Z portálu `https://eubucco.com/data/download/v0.2` byl stažen regionální GeoPackage **`CZ06.gpkg`** (NUTS 2 Jihovýchod, 444 MB).
- Skript [`prepare_brno_buildings.py`](prepare_brno_buildings.py) pomocí knihoven `geopandas` a `pyogrio`:
  - převedl bounding box Brna včetně přehrady `(16.40, 49.09, 16.75, 49.30)` do metrického `EPSG:3035` pro rychlé prostorové načtení bez zahlcení RAM,
  - zjednodušil geometrii polygonů o `0.2 m` (`simplify(0.2, preserve_topology=True)`) v metrickém CRS kvůli plynulému vykreslování,
  - zvalidoval geometrie (`make_valid()`), sjednotil je na `Polygon`, ošetřil `NaN` výšky a převedl výsledek do `EPSG:4326`,
  - kvůli limitu 50 000 prvků při přímém nahrávání GeoPackage do ArcGIS Online rozdělil všech **155 719 budov** (100 % s nenulovou výškou) do 4 částí po max. 45 000 budovách (`brno_buildings_part1.gpkg` – `part4.gpkg`).

### C. Brněnská přehrada (`brnenska_prehrada.geojson`)
- Protože oficiální katalog `OpenDataBrno` nenabízí samostatnou polygonovou vrstvu vodních ploch, byl z OSM vytažen přesný polygon vodní nádrže **Brněnská přehrada** (`brnenska_prehrada.geojson`), přidán jako vrstva `Brno reservoir` a barevně sjednocen s `Watercourses`.

---

## 3. Prostorové analýzy a porovnání tras

### A. Ochlazovací a dosahové zóny v ArcGIS Online (`Analysis → Create Buffers`)
Přímo v ArcGIS Online Map Vieweru byly spočítány analytické buffer zóny (`Dissolve`):
- **`Watercourses - cooler zone`:** 25m ochlazovací koridor podél vodních toků.
- **`Drinking fountains - cooler zone`:** 100m dosahová zóna kolem veřejných pítek (ukazuje dostupnost vody i „suchá místa“ ve městě).

### B. 3D analýza stínů (`3D Brno - CoolRoute`)
- V ArcGIS Scene Vieweru byla na základě EUBUCCO budov s výškami vytvořena 3D scéna s nástrojem **Daylight / Shadows** (např. letní odpoledne 15. 6. v 15:30), která sloužila jak k reálnému ověření stínu podél navrhovaných tras, tak jako interaktivní 3D přepínač v aplikaci.

### C. 4 porovnávací scénáře (`Comparison routes` – celkem 8 tras)
Vrstva `Comparison routes` byla rozšířena o sloupec **`distance_km`** a doplněna o 4 kompletní scénáře (vždy **Google Maps** vs. **CoolRoute**), vygenerované po reálné pěší síti OSM (`routed-foot`), ověřené v **Mapy.com** a **3D Scene Vieweru** (včetně uložených PDF podkladů) a obohacené o reálný počet laviček v dosahu 50 m z vašeho datasetu:

| Scénář | Režim | Google Maps | CoolRoute |
|---|---|---|---|
| **1. Faculty of Law, Masaryk University – Freedom Square** | `on foot` | `2.0 km`, `25 min`, `25 %` stín, `1` pítko, `16` laviček | `2.5 km`, `34 min`, `75 %` stín, `4` pítka, `40` laviček |
| **2. Mendel University – Česká** | `on foot` | `2.0 km`, `28 min`, `20 %` stín, `1` pítko, `65` laviček | `2.3 km`, `32 min`, `75 %` stín, `3` pítka, `101` laviček |
| **3. Main Railway Station – Špilberk Castle** *(5 zastávek)* | `on foot` | `2.4 km`, `37 min`, `25 %` stín, `2` pítka, `99` laviček | `2.7 km`, `52 min`, `75 %` stín, `4` pítka, `214` laviček |
| **4. VIDA! Science Centre – WWI Memorial (Brno Reservoir)** | `on foot / public transport` | `9.1 km`, `40 min`, `30 %` stín, `0` pítek, `175` laviček | `9.3 km`, `57 min`, `75 %` stín, `1` pítko, `180` laviček |

---

## 4. Webová aplikace v ArcGIS Experience Builder (`CoolRoute Brno`)
- **Veřejný odkaz:** `https://experience.arcgis.com/experience/baf5461d461644a0aa4e6928b0a72d79`
- **Vizuální identita:** Vytvořeno vlastní minimalistické logo (`coolroute_logo_transparent.png`), tmavě modrozelená hlavička sladěná s barvami mapy a čistý podklad `Light Gray Canvas`.
- **Funkcionality aplikace:**
  - **Levý panel se záložkami (`Routes | Legend`)** postavený přes `Section` + `Views Navigation`.
  - **Karty porovnávacích tras (`List of routes`)** s metrikami (délka, čas, % stínu, pítka, lavičky) a automatickým přiblížením mapy po kliknutí.
  - **Horní lišta filtrů (`Filter`)** se 4 jednoklikacími přepínači (`Only CoolRoute`, `Benches with backrest`, `Routes with public transport`, `70%+ of shadows`) a tlačítkem `Reset all filters`.
  - **Přepínání 2D / 3D (`3D Brno - CoolRoute`)** vlevo dole + nástroj **Shadow** pro simulaci stínů v různou denní dobu.
  - **Informační okno `About`** přístupné z pravého horního rohu hlavičky s popisem aplikace, funkcí, zdrojů dat a autorů.
  - **Upravené pop-upy a viditelnost vrstev (`Visible range`)**: `Comparison routes` viditelné i z pohledu na celé Brno, detailní vrstvy (`Benches`, `Cafes`, `MHD`, `Stairs`, `Pedestrian crossings`) se zapínají postupně při přiblížení; české názvy polí u `Temperature` přejmenovány přes *Display name* do angličtiny.
  - **Veřejné sdílení:** Na `Comparison_route` vypnuto `Enable editing` a všechny vrstvy i aplikace nasdíleny na `Everyone (public)`.

---

## 5. Verzování v GitHub repozitáři (`jkuzel02/ENA-LS`, větev `main`)
Všechny připravené datasety, skripty a podklady byly přehledně nahrány do `proj/data/` ve 4 logických commitech:
- `3c210cc` – *Add prepared Brno datasets and overview to proj/data* (`brno_buildings_part1–4.gpkg`, `layers_overview.md`, `prepare_brno_buildings.py`, vyčištěné lavičky a vrstvy v `src/`)
- `495a32d` – *Add Brno Reservoir water body polygon GeoJSON to proj/data* (`brnenska_prehrada.geojson`)
- `94bf3b5` – *Add comparison route GeoJSON datasets* (`proj/data/routes/*.geojson`)
- `9909f56` – *Add route validation PDF documentation* (`proj/data/docs/*.pdf`)
