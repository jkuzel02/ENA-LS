# CoolRoute Brno – Přehled vrstev a jejich zdrojů

Přehled vrstev použitých v mapě **`CoolRoute Brno - základní mapa`** v ArcGIS Online, odkud pocházejí a k čemu slouží.

---

## 1. Vlastní / týmově připravené vrstvy (vloženo ze složky `src/`)

| Název vrstvy v ArcGIS Online | Původní soubor / zdroj dat | Popis a poznámky |
|---|---|---|
| **Lavičky / Resting objects** | [`CoolRoute_lavicky.geojson`](src/CoolRoute_lavicky.geojson) (původně *Mobiliář městských částí* + obohacení z OpenStreetMap přes Spatial Join) | **1 299 bodů** v pilotní oblasti. Obsahuje typ sezení (`object_type`), opěradlo (`backrest`), materiál, stav. Stylováno s clusteringem. |
| **Schody / Stairs** | [`CoolRoute_schody.geojson`](src/CoolRoute_schody.geojson) (OpenStreetMap přes Overpass Turbo, porovnáno s GIS Brno a EUBUCCO budovami) | **75 linií** v pilotní oblasti (přístupnostní bariéry / fyzická námaha). Obsahuje `step_count`, `handrail`, `incline` atd. |
| **Vnitřní útočiště / Indoor refuges** | [`CoolRoute_kavarny_cajovny_knihovny.geojson`](src/CoolRoute_kavarny_cajovny_knihovny.geojson) (vyfiltrováno z datasetu *Průzkum maloobchodní sítě města Brna 2025* na pilotní oblast) | **175 bodů** (kavárny, čajovny, knihovny, obchodní prostory), kde se lze schovat před horkem. Obsahuje název (`nazev`), typ (`objekt`) a otevírací dobu. |
| **Pilotní oblast / Pilot study area** | [`PilotniOblast.zip`](src/PilotniOblast.zip) | Vymezení zájmového území centra Brna (Veveří, Černá Pole, Zábrdovice, Trnitá, Staré Brno, Brno-střed). |

---

## 2. Oficiální data města Brna (`data.brno.cz` / `gis.brno.cz`)

| Název vrstvy v ArcGIS Online | Zdroj | K čemu v projektu slouží |
|---|---|---|
| **Pítka / Drinking fountains** | `data.brno.cz` – *Pítka / Drinking fountains* | Zdroje pitné vody podél trasy. |
| **Pasport zeleně – plochy zeleně** | `data.brno.cz` – *Greenery registry - green surfaces* | Parky a travnaté/zelené plochy (nižší tepelná zátěž, stín). |
| **Pasport zeleně – stromy, keře** | `data.brno.cz` – *Greenery registry - trees, bushes* | Jednotlivé stromy poskytující přímý stín nad chodníky. |
| **Vodní toky / Watercourses** | `data.brno.cz` – *Vodní toky / Watercourses* | Řeky/toky s ochlazovacím mikroklimatickým efektem. |
| **Chodníky / Sidewalks** | `data.brno.cz` – *Chodníky / Sidewalks* | Pěší komunikační síť v Brně. |
| **Přechody / Pedestrian crossings** | `data.brno.cz` – *Přechody / Pedestrian crossings* | Bezpečné přecházení silnic při návrhu pěších tras. |
| **Průměrné aktuální teploty vzduchu** | `datahub.brno.cz` – *Average air temperatures NOVÉ* | Teplotní kontext / teplotní ostrovy ve městě. |
| **Basemap brno základní mapa šedá 3D tiled – Budovy** | `gis.brno.cz` – MapServer vrstva `334` | 3D budovy pro posouzení stínění zástavbou. |

---

## Poznámka k odstraněné vrstvě
- **`Průzkum maloobchodní sítě města Brna / Brno retail research (2025)`** byla z mapy odstraněna, protože v mapě je už její vyfiltrovaná a na pilotní oblast oříznutá verze (**Vnitřní útočiště / Indoor refuges**).
