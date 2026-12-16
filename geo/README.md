# geo/ — map geometry (Stage 5, from S524)

Built by `python scripts/build_maps.py --clio PATH --ne DIR` (needs `shapely` and `mapshaper`; about 10 minutes on two cores
since the S537 island retention); run it again only when the Cliopatria release, the simplification or the corrections change. Then `python scripts/build_layers.py --clio PATH --ne DIR` (S529) for the
pieces and the "Who ruled here?" grid; run it again when a crosswalk `hatch_years` changes or shapes are added to or taken
from the crosswalk. Ordinary data edits need only `build.py`, which reads these files and
writes `maps.json` (the map mode of each polity in each year; `scripts/maps.py`) and, from S528, each polity file's
`map` block for the polity page's Map tab (key years, the Cliopatria area of its shapes, the names of its outline shapes).

| File | Contents |
|---|---|
| `manifest.json` | Cliopatria release, credits, simplification, the era table (years, file, number of shapes, size) |
| `shapes.csv` | One row per Cliopatria row: `k` (the shape's number in the era files), name, type (POLITY or RELATION), years, area in km², Wikidata, a label point, the era files it is in |
| `eras/eNN.json` | TopoJSON, object `shapes`: every shape alive in the era (a shape crossing an era boundary is in both); geometry id = `k` |
| `base.json` | TopoJSON, objects `land`, `lakes`, `rivers` (major rivers only) |
| `pieces.csv`, `pieces/eNN.json` | S529 (Stage 5g), by `scripts/build_layers.py`: the shapes of crosswalk rows with `hatch_years` cut by present-day borders into a solid piece and hatched pieces (one per present-day country), numbered from 100001; areas measured on the original geometry |
| `here/X_Y.json` | S529: "Who ruled here?" — per ten-degree tile, the shapes and pieces holding the centre of each half-degree cell (runs of numbers as first and minus the count) |

Coordinates are WGS84 longitude and latitude; the site projects them (Equal Earth). Coastlines and rivers are modern.

## Sources and licences
- **Territories:** Cliopatria v0.2.2 (Seshat Global History Databank), `cliopatria.geojson` (from S537; v0.2.1 before),
  https://github.com/Seshat-Global-History-Databank/cliopatria (tag `v0.2.2`). Licence: CC BY 4.0. The shapes are simplified
  (mapshaper, 4 % of vertices kept, weighted, shapes kept, no `-clean`; quantised to 1e5; S527: every shape checked against Cliopatria's area, none over 1.3×). **Modified (S530, S531, S537):** (1) corrections before simplifying (`CORRECTIONS` in `build_maps.py`, 127 entries since S537, each listed with its reason in `manifest.json` `corrections`; areas scaled to match): Hainan moved from the Republic of China to the PRC 1950–52; the 1895–97 snapshots of Iran and the Dutch East Indies swapped back; Gran Colombia 1824 without Upper Peru; Sudan 2012–13 without South Sudan; Indonesia 1950–62 without West New Guinea; the Chola Empire without Sri Lanka 1070–71; the Kingdom of Sardinia without Piedmont 1800–02; Bougainville moved from Australia to the Territory of Papua and New Guinea 1946–75; the Hunnic Empire without Armenia 397–401; S537: Pingcheng and the land south of the Yinshan moved from the Rouran Khaganate to Northern Wei 402–533; Volhynia 1056–1191 without the Pontic steppe; Cliopatria v0.2.2's merged "Kingdom of the Iberians" 888–1009 cut along v0.2.1's border into Iberia (Tao-Klarjeti) and Abkhazia ("Georgia"); Norway, Denmark and Sweden 1402–1537 and Poland and Lithuania 1450–1571 extracted from the union shapes ("(Kalmar Union)", "Denmark-Norway", "House of Jagiellon") with their own last separate snapshots (Poland also Royal Prussia); the Vakataka realm 330–480 cut along 77.5° E into the senior branch (east) and "Vakataka Kingdom (Vatsagulma)" (west). Of the 30 S530/S531 entries, 12 were dropped in S537 because v0.2.2 fixed them (the United Arab Republic, Pisa, Genoa, the Netherlands/Luxembourg, Ukraine/Crimea). A split, a cut or an extract adds a row to `shapes.csv` (13,340 rows); (2) islands (S537): parts of at least 150 km² that the simplification dropped or kept less than 70 % of are put back (simplified by 0.01°), and so are the base map's islands Cliopatria's shape holds at least half of (islands drawn joined to the mainland, e.g. Singapore); a check after the coast fit stops the build if a shape loses one of 27 test islands (Hawaiʻi, Malta, Bahrain, Singapore …); (3) every POLITY shape and every piece fitted to the base map's coast (`scripts/coastfit.py`): clipped to the land, grown by up to 0.25° into bare coastal land that no contemporary shape covers (at most a quarter more), and given the rest of any island it holds at least half of; areas in `shapes.csv`/`pieces.csv` stay those of the original geometry. The "Who ruled here?" grid counts a cell held by either the original or the fitted geometry.
  Credit on the site: "Territories: Cliopatria v0.2.2 (Seshat Global History Databank), CC BY 4.0".
- **Present-day borders for the hatched layer (S529):** Natural Earth 1:50m admin 0 countries, public domain; used only to
  cut realms' shapes into home and colonies, so the line between them is modern. Where a realm's own land and occupied land lie in one present-day country, its home is
  instead its own shape of a stated year (`hatch_years` `@YEAR`, S531: the German Empire's 1880 extent, Nazi Germany's 1937,
  Israel's 1949–55 lines, Finland's 1939, Russia's 2013).
- **Base map:** Natural Earth 1:50m land, lakes and rivers (https://www.naturalearthdata.com/, via
  https://github.com/nvkelso/natural-earth-vector). Public domain.
