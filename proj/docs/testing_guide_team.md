# CoolRoute Brno – Detailní testovací scénář pro tým (Jirka & Dominik)

**Odkaz na publikovanou aplikaci:**
https://experience.arcgis.com/experience/baf5461d461644a0aa4e6928b0a72d79

> **Proč testujeme jen přes tenhle veřejný odkaz:**
> V ArcGIS Online nám zlobí týmová oprávnění pro sdílené úpravy, takže se spolehlivě dostanete jen na tuhle publikovanou webovou aplikaci. A to je vlastně výhoda – otestujete ji **přesně očima běžného uživatele a vyučujícího** (ideálně ji otevřete v **anonymním okně prohlížeče**, ať máme 100% jistotu, že nic nevyžaduje přihlášení do MENDELU!).

---

## Jak hlásit chyby a připomínky (pro oba)
U každé chyby nebo nápadu si prosím poznamenejte:
1. **Kde to je** (např. *karta 3. trasy*, *pop-up u lavičky*, *3D režim*, *mobilní zobrazení*).
2. **Co jste udělali** (např. *zapnul jsem filtr Only CoolRoute a klikl na Legend*).
3. **Co je špatně / co přejmenovat** (překlep, český text v anglické aplikaci, uříznutý text, divná ikona, nefunkční klik, překryv na mapě).
4. **Screenshot** (ideálně udělat rychlý screen a poslat do týmového chatu).

---

# ČÁST 1: TESTOVÁNÍ PRO JIRKU
**Zaměření:** *Trasy, filtry, pop-upy vrstev, schody/přechody/MHD a celková datová přesnost.*

## 1.1 První načtení a hlavička (`Header` + `About`)
- [x] Otevři odkaz v **anonymním okně** (Chrome / Safari / Firefox).
- [x] Zkontroluj, že **nevyskočí žádné přihlašovací okno ArcGIS Online** (ani u samotné stránky, ani u jedné z vrstev).
- [x] Vlevo nahoře zkontroluj **logo CoolRoute** a název **`CoolRoute Brno`** – není logo rozmazané, oříznuté nebo s bílým čtvercem kolem?
- [x] Vpravo nahoře klikni na tlačítko **`About`**:
  - Otevře se informační okno čistě a bez HTML chyb/značek?
  - Přečti si celý anglický text – najdeš nějaký překlep, divnou formulaci nebo chybějící mezeru?
  - Zkontroluj jména autorů a zdroje dat (`data.brno.cz`, `EUBUCCO v0.2`, `OpenStreetMap`).
  - Zkus okno zavřít tlačítkem **`OK`** i křížkem **`X`**.

## 1.2 Levý panel – Seznam tras (`Routes`)
- [x] Projdi postupně **všech 8 karet tras** (4 scénáře × `Google Maps` a `CoolRoute`) odshora dolů:
  1. *Faculty of Law, Masaryk University – Freedom Square*
  2. *Mendel University – Česká*
  3. *Main Railway Station – Špilberk Castle*
  4. *VIDA! Science Centre – WWI Memorial (Brno Reservoir)*
- [ ] U každé karty zkontroluj:
  - Jsou vidět **všechny řádky textu** bez uříznutí (`Route`, `Distance`, `Time`, `Percentage of shadow`, `Fountains`, `Benches`)?
  - Sedí barva proužku vlevo (růžová/červená = Google Maps, tyrkysová = CoolRoute)?
  - Jsou všechny texty **100% anglicky** a bez překlepů (např. *Percentage*, ne *Percantage*)?
- [x] **Klikni postupně na každou z 8 karet:**
  - Přiblíží se mapa plynule přesně na vybranou trasu?
  - Zvýrazní se trasa na mapě tak, aby šla hned poznat?
  - Klikni na tu samou kartu podruhé (odznačení) – vrátí se zvýraznění normálně zpět?

## 1.3 Horní lišta filtrů (`Filter`)
- [x] Zkontroluj vizuálně lištu filtrů nad mapou – **neobjevuje se nikde zbytečný šedý posuvník**, nejsou okraje pilulek oříznuté?
- [x] Otestuj každý přepínač zvlášť:
  1. Zapni **`Only CoolRoute`** → vlevo musí zůstat přesně **4 karty** (jen CoolRoute) a na mapě zmizet všechny červené trasy Google Maps.
  2. Vypni `Only CoolRoute` a zapni **`Routes with public transport`** → musí zůstat jen **2 karty** (*VIDA! – WWI Memorial*).
  3. Vypni předchozí a zapni **`70%+ of shadows`** → musí zůstat jen trasy s 70 %+ stínu.
  4. Zapni **`Benches with backrest`** a přibliž mapu na ulici (např. Lužánky nebo Moravské náměstí) → ubude část laviček (zůstanou jen ty s opěradlem)?
- [x] **Otestuj kombinaci více filtrů najednou** (např. `Only CoolRoute` + `Routes with public transport` → měla by zůstat přesně 1 karta: CoolRoute na přehradu).
- [x] Klikni úplně vpravo na kulaté tlačítko **`Reset`** (šipka dokola) → vypnou se všechny filtry najednou a vrátí se všech 8 tras?

## 1.4 Kontrola geometrie tras a datových detailů na mapě
- [ ] Přibliž se postupně na **začátek a konec každé ze 4 tras** – začínají a končí *Google Maps* a *CoolRoute* na stejném místě?
- [ ] Zkontroluj trasu **VIDA! – WWI Memorial** u přehrady (Bystrc / Kníničky):
  - Nevede žádný úsek nelogicky do vody nebo do slepé ulice („vracečka“)?
  - Je dobře čitelný rozdíl mezi trasou přes Přístaviště a trasou podél Svratky (`Přehradní`)?
- [ ] Přibliž se na úroveň ulice v centru (např. Česká / Špilberk / Zelný trh) a zkontroluj svoje vrstvy:
  - Zobrazují se **Schody (`Stairs`)** a **Přechody (`Pedestrian crossings`)** ve správném přiblížení?
  - Klikni na 2–3 prvky z vrstev **`Stairs`**, **`Comparison routes`** a **`Public transport stops (MHD)`** – co vyskočí v pop-upu? Nejsou tam zbytečné technické sloupce (`OBJECTID`, `FID_...`, `GlobalID`) nebo české názvy polí?

---

# ČÁST 2: TESTOVÁNÍ PRO DOMINIKA
**Zaměření:** *Legenda, 2D vs. 3D + stíny, zoomování, pop-upy (lavičky, pítka, kavárny, teploty), vyhledávání a responzivita (mobil/tablet).*

## 2.1 Levý panel – Přepínání záložek a Legenda (`Routes | Legend`)
- [ ] Klikni nahoře vlevo na záložku **`Legend`** a pak zpět na **`Routes`**:
  - Funguje přepínání plynule a bez problikávání nebo překrývání textů?
  - Je aktivní záložka jasně barevně odlišená?
- [ ] V záložce **`Legend`** zkontroluj postupně **každou položku legendy** odshora dolů (v oddáleném i přiblíženém stavu mapy):
  - Jsou **všechny názvy vrstev i podpopisky v angličtině**? (Hlavně zkontroluj **`Temperature`** – jestli tam ještě někde nezůstalo české `teplota`, nebo u MHD `transit_routes` místo hezkého anglického názvu!)
  - Odpovídají barvy a ikonky v legendě tomu, co je skutečně vidět na mapě?
  - Nedubluje se nějaká vrstva v legendě dvakrát?
- [ ] Zkontroluj i **ikonku Legendy v pravém horním rohu mapy** (pokud tam ještě je) – dává smysl ji tam mít podruhé, když už je vlevo záložka `Legend`, nebo by bylo lepší ji z mapy odstranit?

## 2.2 Zoomování a čitelnost vrstev (celé Brno → čtvrť → ulice)
- [ ] **Oddal mapu úplně na celé Brno** (tlačítkem `-` nebo kolečkem myši):
  - Jsou pořád vidět všechny 4 porovnávací trasy (`Comparison routes`), modrá Brněnská přehrada (`Brno reservoir`), vodní toky a zeleň?
  - Není mapa při oddálení přeplácaná ikonkami?
- [ ] **Klikni na tlačítko `Home` (domeček vlevo nahoře v mapě):**
  - Na jakou část Brna se mapa vycentruje? Dává ten výchozí pohled smysl (jsou hned vidět trasy)?
- [ ] **Přibliž mapu na úroveň ulice** (např. Park Lužánky, Moravské náměstí, Náměstí Svobody):
  - Funguje hezky **clustering u laviček (`Benches`)** a **kaváren (`Cafes & Restaurants`)** – rozpadají se kolečka s čísly plynule na jednotlivé ikonky?
  - Jsou dobře čitelné modré zóny kolem pítek (**`Drinking fountains - cooler zone`**) a řek (**`Watercourses - cooler zone`**)?

## 2.3 Kontrola Pop-upů (klikání na objekty v mapě)
Klikni v mapě alespoň na 2 prvky od každého typu a zkontroluj, jestli je vyskakovací okno **čisté, srozumitelné a anglicky**:
- [ ] **Lavička (`Benches`):** zobrazuje smysluplné údaje (např. `backrest`, `material`), nebo tam straší technické sloupce (`OBJECTID`, prázdné řádky)?
- [ ] **Kavárna / restaurace (`Cafes & Restaurants`):** zobrazuje název a otevírací dobu/typ? Nejsou tam desítky surových českých sloupců?
- [ ] **Pítko (`Drinking fountains`):** co se zobrazí po kliknutí? Je to čitelné?
- [ ] **Teplota vzduchu (`Temperature`):** zkontroluj pop-up – je tam **`Temperature (°C)`** a **`Measured at`**, nebo ještě české `teplota` / `cas`?
- [ ] **Brno reservoir / Green surfaces / Watercourses:** když klikneš na přehradu nebo park, nevyskočí otravný prázdný pop-up? (Pokud ano, poznamenej, že by se tam měl pop-up vypnout.)

## 2.4 3D režim (`3D Brno - CoolRoute`), stíny (`Shadow`) a vyhledávání (`Search`)
- [ ] Vlevo dole na mapě klikni na náhled **`3D Brno`** (přepnutí do 3D scény):
  - Načtou se plynule 3D budovy s výškami z EUBUCCO?
  - Funguje otáčení a naklánění scény (pravé tlačítko myši / kompas)?
- [ ] V pravém horním rohu klikni na nástroj **`Shadow`** (stíny / Daylight):
  - Zobrazují se reálné stíny budov?
  - Zkus posunout čas (např. **9:00 ráno → 15:00 odpoledne → 19:00 večer**) a datum na červen/červenec – mění se stíny plynule?
- [ ] Přepni se zpátky do **2D mapy** – vrátí se všechno bez chyby?
- [ ] Vyzkoušej nástroj **`Search`** (lupa vpravo nahoře, pokud je zapnutá): zkus vyhledat např. `Náměstí Svobody, Brno` nebo `Lužánky` – najde to správné místo a přiblíží mapu?

## 2.5 Responzivita (mobil / zúžené okno prohlížeče)
- [ ] Otevři aplikaci **na mobilu** (nebo v prohlížeči zmáčkni `F12` → přepni na mobilní náhled / zmenši okno na šířku telefonu):
  - Dá se aplikace na mobilu normálně ovládat?
  - Nepřekrývají se filtry, hlavička (`CoolRoute Brno` + `About`), seznam tras a mapa?
  - Jde se na mobilu dostat na záložku `Legend` i na tlačítko `About`?

---

## Rychlý závěrečný checklist (pro oba)
- [ ] Našli jste nějaký **český text**, který by měl být anglicky?
- [ ] Našli jste nějaký **překlep** nebo **uříznutý text**?
- [ ] Narazili jste na nějaký **zbytečný / nefunkční prvek** nebo chybu v konzoli?
- [ ] Celkový dojem: **Co jednu věc byste ještě doladili**, než to ukážeme na finální prezentaci?
