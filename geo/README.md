# geo/ — map geometry (Stage 5, from S524)

Built by `python scripts/build_maps.py --clio PATH --ne DIR` (needs `shapely` and `mapshaper`; about 5 minutes on two cores
since the S530 coast fit); run it again only when the Cliopatria release, the simplification or the corrections change. Then `python scripts/build_layers.py --clio PATH --ne DIR` (S529) for the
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
- **Territories:** Cliopatria v0.2.1 (Seshat Global History Databank), `cliopatria_polities_only_v021.geojson`,
  https://github.com/Seshat-Global-History-Databank/cliopatria (tag `v0.2.1`). Licence: CC BY 4.0. The shapes are simplified
  (mapshaper, 4 % of vertices kept, weighted, shapes kept, no `-clean`; quantised to 1e5; S527: every shape checked against Cliopatria's area, none over 1.3×). **Modified (S530, S531):** (1) corrections before simplifying (`CORRECTIONS` in `build_maps.py`, 30 entries, each listed with its reason in `manifest.json` `corrections`; areas scaled to match): S530 Hainan moved from "Republic of China" 1950–2023 (taken by the PRC in 1950) to the PRC 1950–52; S531 (cross-check against CShapes 2.0 and Cliopatria itself): the 1895–97 snapshots of Iran and the Dutch East Indies swapped back, Gran Colombia 1824–29 without Bolivia, Sudan 2012–13 without South Sudan, Indonesia 1950–62 without West New Guinea, the United Arab Republic 1962–66 without Syria, Pisa without Corsica from 1285 and Sardinia from 1326, the Chola Empire without Sri Lanka from 1070, the Kingdom of Sardinia without Piedmont 1800–13, Genoa without Corsica from 1769, Bougainville moved from Australia to Papua New Guinea 1946–75, the Netherlands without Luxembourg from 1890, the Huns without Armenia 397–406, Ukraine without Crimea from 2014 (hatched as Russian-occupied); a shape split at a year adds a row to `shapes.csv` (13,806 rows); (2) every POLITY shape and every piece fitted to the base map's coast (`scripts/coastfit.py`): clipped to the land, grown by up to 0.25° into bare coastal land that no contemporary shape covers (at most a quarter more), and given the rest of any island it holds at least half of; areas in `shapes.csv`/`pieces.csv` stay those of the original geometry. The "Who ruled here?" grid counts a cell held by either the original or the fitted geometry.
  Credit on the site: "Territories: Cliopatria v0.2.1 (Seshat Global History Databank), CC BY 4.0".
- **Present-day borders for the hatched layer (S529):** Natural Earth 1:50m admin 0 countries, public domain; used only to
  cut realms' shapes into home and colonies, so the line between them is modern. Where a realm's own land and occupied land lie in one present-day country, its home is
  instead its own shape of a stated year (`hatch_years` `@YEAR`, S531: the German Empire's 1880 extent, Nazi Germany's 1937,
  Israel's 1949–55 lines, Finland's 1939, Russia's 2013).
- **Base map:** Natural Earth 1:50m land, lakes and rivers (https://www.naturalearthdata.com/, via
  https://github.com/nvkelso/natural-earth-vector). Public domain.
