# Historical Polities v2 — Schema Specification

**Status:** **v1.35** (S552: `retired_ids.replaced_by` of a removed polity names the `exclusions.csv` row that now lists it (by the test it fails, with its region, years and names), or the polity it became part of; old links follow it (`retired.json`, the site opens the row on Not included); V19 warns on a removed polity that points nowhere and refuses an exclusion target for any other retired ID; `edit_ops.set_retired`; `meta.json` gains `site_version` (`build.SITE_VERSION`, the release the build becomes, shown in the footer) (§2.12, §2.20, §4, §5)); **v1.34** (S545, P11-5b: `polity_attributes.scope`, empty = the home country, `empire` = the home country with its colonies, protectorates, mandates, leases, trust territories and condominiums (standards v1.86 §7.1, S544 D2 c); enum `attribute_scope` with its label in `vocab/enums.csv`; key, sort order and `edit_ops` row lookup carry the scope; V4 (scope only on prevalence rows of the three population axes), V8 (an empire row is never primary), V23 per scope and empire rows only in years with a colonial administration (§2.6, §4); polity files gain `attributes_empire`, the "With colonies" view of each axis that has empire rows, and `attributes.json` and the Year map read home rows only (§5)); **v1.33** (S540, P11-2: `languages` branches may nest and a `language` term may stand above languages (a macrolanguage over its Glottolog subgroup), `ethnic_groups` groupings may nest (standards v1.82 §7a); build output `attributes.json`, the polity rows of every language, religion, ethnic group and government type for the Explore blocks (§3, §5)); **v1.32** (S535: `polity_names.name_type` value `native`, an official name in one of the polity's own languages, listed on the Names tab and never used as the name of a year (`years.json` `n` keeps `official` and `conventional`); enum label in `vocab/enums.csv`; V4 accepts it (§2.3; standards v1.80 §8)); **v1.31** (S531, the Cliopatria cross-check: a `hatch_years` home code may be `@YEAR`, the row's own Cliopatria shape alive in that year (`1914:1918=@1913`, `1936:=@1937,AUT`), for realms whose own and occupied land share a present-day country; V42 checks that the year has a shape of the row; `build_maps.CORRECTIONS` gains `split` and `copy` (§2.21, §4, §5.2)); **v1.30** (S529, Stage 5g: `crosswalk_cliopatria.hatch_years` (`FROM:TO` ranges, each optionally `=ISO,ISO`) splits a filled row's shapes in those years by present-day borders: land outside the home countries (those of the polity's capitals in the year, or the listed codes) is drawn hatched, the rest solid; V42 checks the form, that the row is `fill` and that the codes are in `vocab/countries.csv`; `scripts/build_layers.py` writes `geo/pieces.csv`, `geo/pieces/eNN.json` and the "Who ruled here?" grid `geo/here/`; `maps.json` gains the hatched layer `h`, `hn`, `pe` and `here` (§2.21, §4, §5)); **v1.29** (S526, Stage 5d: `vocab/places.csv` column `coord_precision` (`approx`, `region`; enum `coord_precision`) says how exactly a pin marks its place; capital role `centre` (standards v1.79 §7.3); V4 and V43 check both (§2.6, §3, §4)); **v1.28** (S525, Stage 5c: `crosswalk_cliopatria.draw` (`fill`, `outline`, `colony`; enum `crosswalk_draw`) says how a row's Cliopatria shapes are drawn, and `draw_years` limits the years whose shapes a row may use; V42 checks both (a RELATION entity is an outline, a composite is never filled, `draw_years` well formed and leaving a shape); `scripts/maps.py` reads them instead of the area test (§2.21, §4)); **v1.27** (S524, Stage 5b: `crosswalk_cliopatria.release` holds the Cliopatria GitHub tag, `v0.2.1` (was `v0.21`), V42 accepts a tag of the form `v0.2.1` (§2.21, §4); map files in `geo/` built by `scripts/build_maps.py` (§5.1)); **v1.26** (S521, website changes part 1 (S520 D2, D4, D10): `polities.region2_id` dropped, one region per polity (§2.1); `polities.note_place` (`page`, `sources`) says where the site shows a polity note (§2.1); `vocab/countries.csv` column `continent` by UN M49 (§3); enums `note_place` and `continent`; V4 checks them; `index.json` and polity files lose `region2`, polity files carry `note_place` (§5)); **v1.25** (S457, Stage M1h-2a: check V53, the form of displayed Chinese notes (standards v1.76 §8 rule 9 N4), reported for the note columns already read (`scripts/zh_names.V53_SCOPE`), and the `edit_ops` guard on new Chinese note text (§4)); **v1.24** (S452, Stage M1h-1a: check V52, the form of Chinese names and labels (standards v1.72 §8), reported for the tables already read (`scripts/zh_names.py`), and the `edit_ops` guard on new Chinese name text (§4)); **v1.23** (S450, Stage M1g-6, the M1g close: check V48 also finds method references by name (the A test, the rung, the ladder, ladder eras, rubric anchors, numbered rules, case notes), file names and paths, unit keys and earlier stored values, and reads `sources.citation` (`validate.PLAIN_TEXT`); **V48 and V50 are errors** (no longer transitional); `edit_ops.set_citation` and the save-time guard on citations; the site shows stored texts without display-time filtering (§4, §5)); **v1.22** (S449, Stage M1g-5: the change log in parts, `changes/log-1-stages0-3.csv` (S12–S385) and `changes/log-2-stage4-m1g.csv` (S386–S448) frozen, `changes/log-3.csv` live; `scripts/changelog.py` read by `edit_ops`, `validate.py`, `build.py` and the compare scripts; `edit_ops` writes only the live part; check V51 (§2.13, §4)); **v1.21** (S448, Stage M1g-4: `rulers.source_note_en`/`source_note_zh` filled by the split of the ruler notes (§2.10, standards v1.70 A.1); check V48 also finds Appendix A references (A.3), vocabulary IDs (`gov.mon`), bare field names (`restoration_of`) and an empty "(§)"; checks V49 and V50 (§4); `build.py` gives each ruler its source note); **v1.20** (S447, Stage M1g-3: check V48 also finds codes joined by a slash ("T2/V1") and the working words backticked field names, bare batch codes, "Stage N", "screened", "calibration list", "batch" and "this session", §4); **v1.19** (S446, Stage M1g-2: check V48 also reads the `en`/`zh` labels of `vocab/enums.csv`, §4; the `exclusion_outcome` labels in plain words); **v1.18** (S445, Stage M1g-1: `rulers.source_note_en`/`source_note_zh` (§2.10), the displayed text columns and check V48 (§4), V29 through the accepted-warnings list (§4.1), `edit_ops.set_text` and its save-time guard, the `qen`/`qzh` fields of `index.json` (§5); **v1.17** S385, Stage 3 close: the accepted-warnings list frozen at the `Stage-3` release, CI runs the validator with `--strict`, §4.1; `scripts/compare_stage2.py`; **v1.16** S384: V12 counts the present-day codes of administrations; **v1.15** S367: check V47, names and duplicates, and `docs/accepted-warnings.csv` (§4.1); `edit_ops.set_name`, `merge()` leaves other polities' union memberships alone; **v1.14** S146: `administrations.admin_polity_ids` may be empty for an `international_administration` run by an international organisation, check V30; S144a: §2.15 Stage 3 rule follows standards v1.46, no table change; S138b: check V46, nominal-year labels; v1.0 frozen S05 + amendments S07: ruler role `effective_ruler`; S11: change log `changes/log.csv`, checks V17–V19, rules for merging and splitting polities; S13: ruler `alt_name_en`/`alt_name_zh`, check V20; **v1.4** S18: V20 allows `alt_name_zh` in the form temple name（era name）; **v1.5** S45: personal unions, `unions.csv` and `union_members.csv` (§2.4a), check V21; S69: check V22 and generated justifications in the build, no table change; **v1.6** S71: time-varying attributes on two axes (status and prevalence bands), attribute `ideology` and `vocab/ideologies.csv`, vocabulary levels and external codes, shared phase boundary year, checks V23–V25; **v1.7** S73: `measures.csv` per-value method, source and certainty, `administrations.csv` (§2.15), enums `measure_method` and `admin_type`, checks V26–V30, build `administrations.json`; S75: check V31, TWN in `countries.csv`; **v1.8** S77: events, `events.csv` and `event_polities.csv` (§2.16–2.17), `vocab/event_types.csv`, enums `event_role` and `event_marks`, checks V32–V35, build `events.json` and per-polity `timeline`; **v1.9** S79: flags, `flags.csv` and `media.csv` (§2.18–2.19), `scripts/fetch_media.py`, enums `flag_evidence` and `licence`, checks V36–V39, build `media.json` and flag fields; **v1.10** S82: gap-filling, `exclusions.csv` and `crosswalk_cliopatria.csv` (§2.20–2.21), enums `exclusion_outcome` and `crosswalk_relation`, checks V40–V42, build `exclusions.json` and per-polity `cliopatria`; **v1.11** S84: `polities.wikidata` and `polities.enwiki`, `scripts/fetch_wikidata.py` and its request list, check V43, Stage 3 review sheets (`review_sheet.py --stage3`); S85: check V44 and the Cliopatria/Seshat columns of the Stage 3 polity sheet, no table change; **v1.12** S87: precision values `unknown` and `floruit` for ruler bounds only, check V45 (polity-level ratings row once every phase is graded), `edit_ops` `rephase`, `set_rating`, `delete_rating`, `delete_relation`). Later changes by amendment, as for the standards.
**Implements:** [`standards.md`](standards.md) v1.0. Where this spec and the standards disagree, the standards win, unless the difference is listed in §9 as a proposed amendment.
**Legend:** ✅ follows from the standards or was confirmed by Xuhui (S05) · 🟡 proposed, to be settled at the stage named.

This document defines every table in `data/` and `vocab/`: file name, columns, types, keys, and validation rules. It also maps each legacy column to its v2 home (§8), so the Stage 1 migration can be checked for losslessness.

---

## 1. Conventions (all tables)

| Topic | Rule |
|---|---|
| Format | CSV, UTF-8 **without** BOM, LF line endings, comma separator, RFC 4180 quoting, one header row. |
| Editing | The Excel workbook is the editor (one sheet per table, same name and columns). `export.py` writes the CSVs; the CSVs are canonical in git. ✅ |
| Helper columns | Workbook columns whose name starts with `_` (e.g. `_polity_label` next to `polity_id`) are for the editor's convenience and are **not exported**. ✅ |
| Row order | Each CSV is written sorted by its primary key, so diffs stay small. |
| Text | Unicode NFC. Trimmed; no double spaces; non-breaking hyphens (U+2011) and non-breaking spaces replaced by ASCII equivalents. |
| Empty | An empty cell means "none / not applicable". In `end` columns it means **present** (§6 of the standards). |
| Years | Integers, historical numbering, BCE negative, **no 0**. Ranges are inclusive. |
| Precision | `start_precision` / `end_precision` ∈ `exact, circa, decade, century`; in `rulers.csv` only, also `unknown` (v1.12: the year is empty because that bound is not known; an empty `end` without it means present) and `floruit` (v1.12: the year is one in which the ruler is attested as reigning, not a bound). **Empty = exact** ✅. Legacy dates are *not verified*: a migrated row has an empty `source`, which marks it as unchecked until Stage 2 reviews it. How uncertain years feed duration grades and Query by Year: standards §6.1. |
| Booleans | `true` / `false` (lowercase). |
| Lists | Only `present_day_codes` holds a list, separated by `;` with no spaces (`CHN;MNG`). Every other multi-valued fact is a separate row. |
| Bilingual | Every human-readable field is a pair `<field>_en`, `<field>_zh`. ✅ |
| Provenance | `certainty` ∈ `certain, probable, disputed` (empty = certain); `source` = a key in `data/sources.csv`, or a `;`-separated list of keys. Empty allowed for migrated legacy data only (from Stage 2, required on new or changed facts). ✅ |

### 1.1 Identifiers ✅
| Entity | Format | Assignment |
|---|---|---|
| Polity | `P00001` | See [ID plan](../../notes/id-assignment-plan.md). Never reused, never renumbered. |
| Lineage | `L0001` | Next free number. |
| Union | `U0001` | Next free number (v1.5). |
| Event | `E00001` | Next free number (v1.8); never reused (`retired_ids.csv`). |
| Phase | `P00001-01` | Polity ID + 2-digit sequence. A new phase takes the next free sequence number; existing phases are never renumbered, even if a phase is inserted between them. Display order comes from `start`, not from the number. ✅ |
| Ruler row | `R000001` | Next free number. |
| Vocabulary term | prefixed slug: `reg.`, `eth.`, `lang.`, `rel.`, `place.`, `gov.`, `title.`, `ideo.`, `evt.` (v1.8) | Lowercase ASCII from the English term, `_` for spaces. A slug may *look* hierarchical (`gov.party.communist`) but the `parent` column is authoritative. On a collision, append a short distinguishing word chosen in review (never a bare `_2`). |

---

## 2. Polity tables (`data/`)

### 2.1 `polities.csv` — one row per polity
| Column | Type | Req. | Notes |
|---|---|---|---|
| `polity_id` | id | ✔ | PK |
| `name_en`, `name_zh` | text | ✔ | Conventional (display) name, without qualifier |
| `qualifier_en`, `qualifier_zh` | text | | Disambiguator, e.g. `state` / `诸侯国`, `Ten Kingdoms` / `十国`. Label = `name (qualifier)` in EN, `name（qualifier）` in ZH |
| `lineage_id` | → `lineages` | | A polity belongs to at most one lineage ✅ |
| `region_id` | → `vocab/regions` | ✔ | Core region; one region per polity (v1.26, S520 D2: the secondary region `region2_id` dropped) |
| `present_day_codes` | list of ISO 3166-1 alpha-3 | ✔ | → `vocab/countries` |
| `founder_en`, `founder_zh` | text | | Founder of the first span ✅ |
| `evidence_tier` | enum `A, B, C` | ✔ | Legacy data migrates as `A`; Stage 2 assigns B/C where needed ✅ |
| `wikidata` | `Q…` | | v1.11 (S84): the polity's Wikidata item, written by `scripts/fetch_wikidata.py` from `enwiki` (never typed, except to correct) |
| `enwiki` | text | | v1.11: the English Wikipedia article title with spaces (`Kingdom of England`); set in the batch. Gives the site a Wikipedia link and the script its lookup key |
| `note_en`, `note_zh` | text | | |
| `note_place` | enum `page`, `sources` | with a note | v1.26 (S520 D4): `page` = a descriptive note shown under the polity's heading; `sources` = a note about Wikipedia/Wikidata coverage or editorial history, shown in the Sources tab. Set exactly when the polity has a note (V4) |

Start and end are **not** stored here: they are derived from `spans.csv` (first start, last end). The overview table's single-value columns (religion, capital, …) come from the `is_primary` rows of `polity_attributes.csv`.

**Rules:** label unique per language across all polities; `present_day_codes` all exist in `vocab/countries`.

### 2.2 `spans.csv` — continuous periods of existence ✅ (§1, §3.3)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `polity_id` | → `polities` | ✔ | PK part 1 |
| `span_no` | int ≥ 1 | ✔ | PK part 2, chronological |
| `start`, `end` | year | ✔ / | `end` empty = present (last span only) |
| `start_precision`, `end_precision` | enum | | |
| `certainty`, `source`, `note_en`, `note_zh` | | | |

**Rules:** every polity has ≥ 1 span; spans of one polity don't overlap and are in order; gaps between spans ≤ 25 years (§3.3); only the last span may have an empty `end`.

### 2.3 `polity_names.csv` — names other than the display name ✅ (§8)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `polity_id` | → `polities` | ✔ | |
| `name_type` | enum `official, native, historiographic, alternative, conventional` | ✔ | `conventional` here = a *former* conventional name (time-ranged); the current one lives in `polities.csv`. `native` (v1.32, S535): the official name in one of the polity's own languages, its language named in the note; `official` is the English name with its Chinese |
| `name_en`, `name_zh` | text | ✔ (one of) | A name may exist in one language only |
| `start`, `end` | year | | Empty = whole polity |
| `source`, `note_en`, `note_zh` | | | |

PK: (`polity_id`, `name_type`, `name_en`, `name_zh`, `start`). Empty in Stage 1; populated in Stage 2.

### 2.4 `lineages.csv` ✅ (§1)
`lineage_id` (PK), `name_en`, `name_zh`, `note_en`, `note_zh`. Members are the polities with this `lineage_id`, ordered by start. A lineage carries no ratings. Empty in Stage 1.

### 2.4a `unions.csv` and `union_members.csv` — personal unions ✅ (v1.5, S45; standards v1.15)
A personal union is a named group of polities that shared a monarch while each stayed its own polity (standards §3.2). Unlike a lineage, a polity can belong to several unions, and each membership has years.

`unions.csv`: `union_id` (PK, `U0001`), `name_en`, `name_zh`, `note_en`, `note_zh`.

`union_members.csv`:
| Column | Type | Req. | Notes |
|---|---|---|---|
| `union_id` | → `unions` | ✔ | |
| `polity_id` | → `polities` | ✔ | |
| `start`, `end` | year | `start` ✔ | Years of this polity's membership; empty `end` = present. A broken union is several rows (e.g. Poland–Lithuania 1386–1434, 1447–1492, 1501–1569). |
| `source`, `note_en`, `note_zh` | | | |

PK: (`union_id`, `polity_id`, `start`). The union's own years are computed (earliest start to latest end). A union carries no ratings and is not a polity. Merging polities rekeys memberships (and joins ranges that touch); splitting cuts them at the split year; removing a polity deletes them.

### 2.5 `relations.csv` ✅ (§4)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `from_id`, `to_id` | → `polities` | ✔ | `from_id ≠ to_id` |
| `type` | enum `succeeded_by, restoration_of, split_from, merged_into, vassal_of, member_of, claims_succession_of` | ✔ | |
| `start`, `end` | year | | Required for `vassal_of`, `member_of` |
| `certainty`, `source`, `note_en`, `note_zh` | | | |

PK: (`from_id`, `to_id`, `type`, `start`). Empty in Stage 1.

### 2.6 `polity_attributes.csv` — time-varying categorical facts ✅ (§7; v1.6, S71)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `polity_id` | → `polities` | ✔ | |
| `attribute` | enum `ethnic_group, language, religion, ideology, capital, government_type` | ✔ | `ideology` new in v1.6 (standards §7, S70 D5) |
| `value_id` | → the matching vocabulary | ✔ | `ethnic_group` → `vocab/ethnic_groups`, `language` → `vocab/languages`, `religion` → `vocab/religions`, `ideology` → `vocab/ideologies`, `capital` → `vocab/places`, `government_type` → `vocab/government_types` |
| `role` | enum; the allowed set depends on the attribute | | A row is either a **status** row or a **prevalence** row (below) |
| `scope` | enum `attribute_scope`: empty or `empire` | | v1.34 (S545; standards v1.86 §7.1): empty = the home country (for a polity without colonies, its whole territory); `empire` = the home country with its colonies, protectorates, mandates, leases, trust territories and condominiums, the territory of the Population grade. Prevalence rows of `ethnic_group`, `language`, `religion` only; in the years an axis's `empire` rows cover they are a complete set of bands for the whole; never primary |
| `start`, `end` | year | | Empty both = whole polity |
| `start_precision`, `end_precision` | precision | | v1.6: prevalence changes are usually dated `circa`, `decade` or `century` |
| `share_pct` | decimal 0–100 | | v1.6: optional, prevalence rows only; a census or scholarly estimate; must lie inside the row's band |
| `share_year` | year | | v1.6: year of `share_pct` |
| `is_primary` | bool | ✔ | Exactly one `true` per (polity, attribute) for every attribute the polity has; chosen by the rule in standards §7 |
| `certainty`, `source`, `note_en`, `note_zh` | | | |

**Roles (v1.6, S70 D1–D4, D10):**

| Attribute | Status roles | Prevalence bands |
|---|---|---|
| `religion` | `official`, `ruling` | `predominant` (≥ 80%), `majority` (50–79%), `major` (20–49%), `minor` (10–19%), `small` (5–9%), `minimal` (< 5%, only on a value that also has a status row for the same years) |
| `language` | `official`, `liturgical` | same bands |
| `ethnic_group` | `ruling` | same bands |
| `ideology` | `official` | — |
| `capital` | `seat`, `official`, `secondary`, `centre` (v1.29: the realm's centre where no capital is known, standards v1.79 §7.3) (`symbolic`: legacy rows only, replaced in the Stage 3 batches) | — |
| `government_type` | — (empty) | — |

PK: (`polity_id`, `attribute`, `value_id`, `role`, `start`, `scope`) (scope v1.34). Rows must fall inside the polity's spans. A row with an empty `source` is a legacy value, re-assessed in Stage 3.
**Stage 1 migration:** each legacy single value → one row, empty `start`/`end`, `is_primary = true`, roles: ethnic `ruling`, language `official`, religion `official`, capital `symbolic` ✅. `government_type` was new and is filled in Stage 3. **S71:** the legacy religion rows that were ideologies moved to `ideology` (Confucianism, Legalism; State atheism → Marxism–Leninism) or were removed (Secularity), and the vocabularies were reclassified.

### 2.7 `measures.csv` — area and population ✅ (standards v1.1; **v1.7**, S73: standards §7b)
Kept out of `polity_attributes` because they are numbers, not vocabulary terms, and each value belongs to exactly one phase (it feeds that phase's grade).

| Column | Type | Req. | Notes |
|---|---|---|---|
| `scope_id` | polity ID or phase ID | ✔ | PK. A **phase** ID = that phase's peak (Stage 3, one row per phase graded under rubric v2); a **polity** ID = the legacy whole-polity peak, deleted once every phase has its own row |
| `area_kkm2` | decimal ≥ 0 | | Peak controlled area (standards §7b: land plus inland waters), thousand km² |
| `area_year` | year | with a non-legacy value | Year of the peak, inside the scope |
| `area_method` | enum `census, published, gis, derived, estimate, legacy` | with a value | v1.7 (S72 D10) |
| `area_source` | source key(s) | unless method `legacy` | v1.7 |
| `area_certainty` | `certain, probable, disputed` | | v1.7; `disputed` required near a threshold without a sourced figure (§7b D11) |
| `population_m` | decimal ≥ 0 | | Peak population over the same territory, millions (estimated actual population) |
| `population_year`, `population_method`, `population_source`, `population_certainty` | as for area | | v1.7 |
| `note_en`, `note_zh` | text | | What is included or excluded, ranges, register conversions |

v1.7 replaced the shared `certainty` and `source` columns (empty in every row) with the per-value columns; the 1,261 legacy rows carry method `legacy`.

**Link to grades:** where a scope has a value here, its stored Area/Population grade in `ratings.csv` must match the rubric threshold for that value (V15). The build uses the phase rows when they exist: the polity peak is the maximum over its phases, per value.

### 2.8 `phases.csv` ✅ (§1, §9)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `phase_id` | id | ✔ | PK |
| `polity_id` | → `polities` | ✔ | Must equal the prefix of `phase_id` |
| `name_en`, `name_zh` | text | ✔ EN | ZH filled in Stage 3 |
| `start`, `end` | year | ✔ / | |
| `note_en`, `note_zh` | text | | Legacy notes → `note_en` |
| `legacy_score` | int 20–100 | | Legacy typed phase score; read-only, dropped once Stage 3 grades the phase |

**Rules:** a polity's phases tile its spans exactly: no gaps, first start = first span start, last end = last span end, and no phase crosses a gap between spans. **v1.6 (S70 D14):** consecutive phases may share their boundary year (`next.start = prev.end`, the year of the turning event) or meet at a year edge (`next.start = prev.end + 1`); no other overlap. In per-year views (Query by Year) a shared year shows both phases as a turning point. How phases are cut: standards §1a.

### 2.9 `ratings.csv` — grades for all nine dimensions ✅ (wide: one row per graded scope)
All nine dimensions are stored per phase, because Duration, Area and Population also change from phase to phase. The three quantitative grades are checked against the numbers wherever the numbers exist (V15), so a grade and its number can never disagree.

| Column | Type | Req. | Notes |
|---|---|---|---|
| `scope_id` | polity ID or phase ID | ✔ | PK. Polity ID = legacy whole-polity grades (Stage 1); phase ID = per-phase grades (Stage 3) |
| `dur`, `area`, `pop` | grade `S, A, B, C, D` | ✔ | Duration, Area, Population. `dur` = the polity's age at the end of the phase (option B; for a polity row, its full duration). `area`/`pop` = the phase's peak |
| `econ`, `mil`, `cult`, `tech`, `gov`, `soc` | grade `S, A, B, C, D` | ✔ | Economics, Military, Culture, Technology, Governance, Social |
| `dur_why_en`, `dur_why_zh`, … `soc_why_en`, `soc_why_zh` | text | | One-line justification per dimension (18 columns). Optional for `dur`, which is mechanical |
| `method` | enum `legacy, manual, ai_assisted` | ✔ | |
| `rubric_version` | text | ✔ | e.g. `1.1`; legacy rows: `legacy` ✅ §9.3 |
| `prompt_version` | text | | Required when `method = ai_assisted` (file in `docs/prompts/`) |
| `rated_on` | date `YYYY-MM-DD` | | |
| `note_en`, `note_zh` | | | |

**Scores (computed by `build.py`, never stored):**
- *Phase score* = dur×1 + area×2 + pop×2 + econ×3 + mil×3 + cult×3 + tech×3 + gov×2 + soc×1 (S=5 … D=1), range 20–100.
- *Overall* = envelope: each dimension's best grade across the polity's phase rows, then the formula. While a polity has no phase rows, its polity row is used. ✅ §9.2
- *Peak phase score* = highest phase score.

### 2.10 `rulers.csv` ✅ (Appendix A.1)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `ruler_id` | id | ✔ | PK |
| `polity_id` | → `polities` | ✔ | |
| `role` | enum `monarch, head_of_state, head_of_government, party_leader, governor_general, regent, rival_claimant, effective_ruler` | ✔ | `effective_ruler` added in v1.1 (standards v1.2) |
| `title_id` | → `vocab/titles` | ✔ | |
| `name_en`, `name_zh` | text | ✔ | Main name (A.5). **No brackets** (V20): alternative names go to `alt_name_*`, circumstances to `note_*` |
| `alt_name_en`, `alt_name_zh` | text | | *v1.3:* another name the ruler is known by: temple, posthumous or regnal name, regnal number, personal or baptismal name, epithet, peerage title held in office (e.g. 赵顼 / 宋神宗; Prajadhipok / Rama VII; John Hope / Earl of Hopetoun). Displayed as `name（alt）` |
| `start`, `end` | year | ✔ (one of) | A.2: omit rows with both unknown |
| `start_precision`, `end_precision` | enum | | |
| `is_acting` | bool | ✔ | Default `false` |
| `certainty`, `source`, `note_en`, `note_zh` | | | `note_*`: what a reader needs about the row (circumstances, month dates, a remark on the dates) |
| `source_note_en`, `source_note_zh` | text | | *v1.18 (S445; S444 D6 a):* the citation part of a ruler's note (the list, article or work the row was read from, with its dates where they differ), kept apart from the remark so the site can show it under "Sources". Filled in Stage M1g-4 (S448) by splitting the existing notes (`scripts/m1g_split.py`; standards v1.70 A.1): `note_*` keeps the remark, `source_note_*` the citation; both languages filled together (V49) |

**Rules:** within the polity's spans (A.7, validator flags); `start ≤ end`; title gender consistent with role (gendered titles only for monarchs and regents, A.4).

### 2.11 `sources.csv` ✅ (§10)
`source_id` (PK, short key: `enwiki`, `zhwiki`, `britannica`, …), `citation`, `url`, `accessed` (date), `note`. Seeded with the A.6 keys.

### 2.12 `retired_ids.csv` ✅
`id` (PK, a polity or lineage ID that no longer exists), `replaced_by` (the surviving ID, or empty), `reason_en`, `reason_zh`, `session` (e.g. `S12`). Keeps IDs from ever being reused and lets old links redirect. Empty in Stage 1. *v1.35 (S552):* a removed polity's `replaced_by` is the `exclusions.csv` row that lists it (`X…`), or the polity it became part of (`P…`), set by `edit_ops.set_retired`; no other retired ID points at an exclusion.

### 2.13 `changes/log-*.csv` — change log ✅ (v1.2, S11; in parts from v1.22, S449)
Every scripted change from Stage 2 onward is logged here by `scripts/edit_ops.py`. Not part of the workbook; never edited by hand.

*In parts (v1.22, S449; GitHub refuses files over 100 MB):* `changes/log-1-stages0-3.csv` (S12–S385) and `changes/log-2-stage4-m1g.csv` (S386–S448) are frozen; the part with the highest number (`changes/log-3.csv` from S449) is live. `scripts/changelog.py` lists and reads the parts in order (`parts()`, `read_all()`); `edit_ops` reads every part (phase numbers are never reused) and writes only the live part, refusing to save if a frozen part would change. When V51 reports a part over 80 MB, the next session's script starts a new live part with `changelog.new_part(repo, 'log-4-….csv')` and its report says so. An older checkout with a single `changes/log.csv` is still read. The columns are the same in every part.

| Column | Notes |
|---|---|
| `session` | e.g. `S12` |
| `seq` | running number within the session |
| `op` | `set_span`, `verify_span`, `add_span`, `absorb_phase`, `merge`, `split`, `set_polity`, `add_polity`, `add_ruler`, `move_ruler`, `set_ruler`, `verify_ruler`, `delete_ruler`, `add_name`, `add_relation`, `add_lineage`, `add_source`, `add_term`, `rename_ruler` (source optional: without one it is a mechanical move); mechanical follow-ups: `rekey_phase`, `split_phase`, `set_phase`, `set_grade`, `set_measure`, `set_attribute`, `move_attribute`, `delete_row`; v1.7: `add_administration`, `add_table`; v1.8: `add_event`, `set_event`, `link_event` (source required), `unlink_event`, `delete_event` (logged as `delete_row`); v1.9: `add_flag`, `set_flag` (source required), `delete_flag`; v1.10: `add_exclusion`, `set_exclusion` (source required), `delete_exclusion` (logged as `delete_row`), `set_crosswalk` (source optional), `delete_crosswalk` |
| `ids` | affected IDs; `old->new` for re-keyed IDs |
| `detail` | what changed, old → new. Deleted rows are stored in full as JSON, so nothing is lost |
| `source` | source key(s); required for fact-changing ops (V17) |

The script that made a session's changes is kept next to the log as `changes/Sxx_<topic>.py`, so every change can be replayed and read.

### 2.14 Merging and splitting polities ✅ (v1.2, S11; implements standards §3.3 and R1–R3)
**Merge** (a restoration that continues the earlier polity): the surviving polity is the earlier one. The absorbed polity's spans become further spans; its phases get new phase IDs under the surviving polity (next free numbers; the mapping is logged); its rulers, names and relations move across. Attribute rows that repeat a surviving whole-polity value are dropped; differing values become time-ranged rows (not primary) and the surviving polity's own whole-polity row for that attribute is limited to its original period. Polity-level grades become the envelope of the two (best grade per dimension), Duration is recomputed from the spans (gap excluded); measures keep the higher peak. The absorbed ID goes into `retired_ids.csv` with `replaced_by`.
**Split** at year *y*: the existing polity keeps its ID and ends in *y*; the new polity gets the next free polity ID and starts in *y*. Phases after *y* move (new IDs); a phase crossing *y* is split in two. Rulers starting in or after *y* move unless listed otherwise. Whole-polity attributes are copied to both; polity-level grades and measures are copied to the new polity and flagged for re-rating; Duration is recomputed for both. A `succeeded_by` relation links the two by default.
**Shortening a span** (e.g. a polity now ending at protectorate status, I2): phases wholly outside the new span are deleted (logged in full with their ratings and measures); rulers left outside are reported for review, never deleted automatically.

### 2.15 `administrations.csv` — non-polity territories ✅ (v1.7, S73; standards §7b, S72 D13)
Territories that are not polities, for the measures rule and the Stage 6 map layer (S61). No ratings, phases or rulers.

| Column | Type | Req. | Notes |
|---|---|---|---|
| `admin_id` | id `A0001` | ✔ | PK; never reused (`retired_ids.csv`) |
| `name_en`, `name_zh` | text | ✔ EN | "Allied occupation of Japan (SCAP)", "Manchukuo", "Anglo-Egyptian Sudan" |
| `type` | enum `admin_type` | ✔ | `colony, protectorate, mandate, trust_territory, leased_territory, condominium, military_occupation, occupation_zone, international_administration, client_state` |
| `start`, `end`, `start_precision`, `end_precision` | year, enum | ✔ / | |
| `admin_polity_ids` | `;`-list of polity IDs | ✔* | Effective administrator first (condominiums: at least two). *Empty only for an `international_administration` run by an international organisation (v1.14, S146), named in `name_en` and the note |
| `native_polity_id` | polity ID | | The polity in a gap, dependency gap or nominal continuation in these years |
| `present_day_codes` | `;`-list of country codes | | |
| `wikidata` | `Q…` | | |
| `certainty`, `source`, `note_en`, `note_zh` | | | |

**Counted or not** is derived from `type`, never stored: `colony`, `protectorate`, `mandate`, `trust_territory`, `leased_territory`, `condominium` count to the first administrator; `military_occupation`, `occupation_zone`, `international_administration`, `client_state` count to nobody. From S3-G02-B11 (standards v1.46 §7b D13, S144a) every Stage 3 batch adds rows for all non-polity territories over its polities' land, colonies included: in their gaps and dependency gaps, and between a polity's end and the next polity in the data; the G02 region close fills G01 and G02 (before v1.46 only gaps, dependency gaps, client states and condominiums, with colonies left to Stage 6). Edits: `edit_ops.add_administration`.

### 2.16 `events.csv` — named events ✅ (v1.8, S77; standards §4a)
Only events that no other table holds (standards §4a D3): starts, ends, gaps, relations, unions and dated attribute changes are derived by the build and never stored here. An event may *mark* such a derived change through `event_polities.marks`.

| Column | Type | Req. | Notes |
|---|---|---|---|
| `event_id` | id `E00001` | ✔ | PK |
| `name_en`, `name_zh` | text | ✔ | English and Chinese Wikipedia titles where they exist (§4a D7) |
| `type` | → `vocab/event_types` | ✔ | A term at level `type`, not a family (V32) |
| `start`, `end` | year | ✔ / | **`end` = `start` for a one-year event; empty `end` = ongoing** (the general convention of §1) |
| `start_precision`, `end_precision` | precision | | |
| `start_month`, `start_day` | int | | Optional; CE dates with an exact start year only; day requires month (V32). Orders events inside a year |
| `place_id` | → `vocab/places` | | Battles, sieges, treaties, councils |
| `wikidata` | `Q…` | | |
| `certainty`, `source` | | ✔ source | Source required for every event (V32; no legacy rows) |
| `note_en`, `note_zh` | text | ✔ EN | One or two sentences: what happened and the outcome; neutral, no grade words |

### 2.17 `event_polities.csv` — links of events to polities ✅ (v1.8, S77; standards §4a)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `event_id` | → `events` | ✔ | PK (`event_id`, `polity_id`) |
| `polity_id` | → `polities` | ✔ | Linked only if the event passes the test E1–E4 for this polity (§4a D1) |
| `role` | enum `event_role`: `party`, `affected` | ✔ | `party` acted in it (belligerent, signatory, the state that reformed); `affected` was changed by it without acting |
| `marks` | enum `event_marks`: `start`, `end`, `phase` | | The event is a boundary of this polity: `start`/`end` = a span of the polity starts/ends within the event's years; `phase` = a phase of the polity starts within them (V34) |
| `note_en`, `note_zh` | text | | What the event meant for this polity, where it differs from the main note |

**Rules:** every event has at least one link, and its years overlap each linked polity's existence (first start to last end; a link during a gap is allowed) (V33). Phases and rulers are not stored on events: the site places an event in the phase and under the rulers of its year (§4a D8). Edits: `edit_ops.add_event` (with its links), `set_event`, `link_event`, `unlink_event`, `delete_event`. Merges re-point links (a duplicate link of the absorbed polity is logged and dropped, with a note if its `marks` differed); splits leave links with the old polity and report those from the split year on; removing a polity deletes its links and reports events left without any.

### 2.18 `flags.csv` — principal flags over time ✅ (v1.9, S79; standards §7c)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `polity_id` | → `polities` | ✔ | PK (`polity_id`, `start`) |
| `start`, `end`, `start_precision`, `end_precision` | year, precision | ✔ / | Inside one span of the polity (split a row at a gap); consecutive rows may share the year of change, no other overlap |
| `commons_file` | text | ✔ | Wikimedia Commons file name without `File:` (`Flag of England.svg`) → `media.csv` |
| `name_en`, `name_zh` | text | | Only for flags with a name (Union Flag / 联合旗; Yellow Dragon Flag / 黄龙旗) |
| `evidence` | enum `flag_evidence`: `official`, `attested`, `depicted` | ✔ | Standards §7c D2 |
| `is_primary` | bool | ✔ | Exactly one per polity with flags: the row covering most years (earliest on ties); recomputed by `edit_ops` |
| `certainty`, `source` | | ✔ source | Source for the design and its dates (enwiki, fotw, flaginstitute, a decree) |
| `note_en`, `note_zh` | text | | Adoption, disputed dates, variants left out, "no free image" |

**No row = no attested flag** in those years: the site shows the neutral placeholder (standards §7c D12). Merges move rows and recompute the primary; splits divide a row crossing the split year; removing a polity deletes its rows.

### 2.19 `media.csv` — licence metadata of the flag images ✅ (v1.9, S79)
Written by `scripts/fetch_media.py` from the Wikimedia Commons API (never typed by hand, except to correct metadata); not logged in `changes/log.csv`, since it can be regenerated at any time.

| Column | Notes |
|---|---|
| `commons_file` | PK, as in `flags.csv` |
| `licence` | enum `licence`: `public_domain`, `cc0`, `cc_by`, `cc_by_sa` (free) or `other` (not usable; V38 error) |
| `licence_name`, `licence_url` | As stated on Commons ("CC BY-SA 3.0") |
| `author`, `credit` | Attribution text, plain text from the file page |
| `attribution_required` | bool (false for public domain and CC0) |
| `sha1`, `width`, `height`, `mime` | Change detection (`--recheck`) and layout |
| `retrieved` | Date of the last query |

**Images** are not stored in `repo/`: `fetch_media.py` saves a PNG or JPEG rendering at a fixed width (320 px by default) in `../build/media/` under an ASCII-safe name with a short hash (`media_filename()`), which `build.py` uses too. A renamed Commons file is recorded under the name in `flags.csv` and reported, so the batch can update the row.


### 2.20 `exclusions.csv` — candidates screened out ✅ (v1.10, S82; standards v1.33 I6 and the coverage rule, S81 D2/D3)
One row per candidate that a regional batch tested and did not add. *v1.35 (S552):* a polity that was in the data and was removed is listed here too, by the test it fails (its reason ends "Formerly an entry of its own."), and its retired ID points at the row (`retired_ids.replaced_by`); the build still adds any removed polity that points nowhere, with outcome `removed` and no region (V19 warns).

| Column | Type | Req. | Notes |
|---|---|---|---|
| `exclusion_id` | `X0001` | ✔ | PK; retired, never reused, when a row is deleted (e.g. the candidate is added after all) |
| `name_en`, `name_zh` | text | ✔ | The candidate's usual name (enwiki/zhwiki) |
| `start`, `end`, `start_precision`, `end_precision` | year, precision | ✔ start | Years the candidate claimed or existed |
| `region_id` | → `regions` | ✔ | |
| `outcome` | enum `exclusion_outcome`: `i1`, `i2_t1`, `i2_t2`, `i2_t3`, `i3`, `i4`, `i5_v1`, `i5_v2`, `i5_v3`, `filter`, `non_polity`, `defer` | ✔ | The first test it fails (S81 D2). `defer` = sources insufficient, decided by the Stage 3 close |
| `related_polity_id` | → `polities` or a retired ID | | Overlord, patron, the system it belongs to (`filter`), the state it broke from; re-pointed by merges |
| `reason_en`, `reason_zh` | text | ✔ | One or two sentences: the facts that decide the test |
| `source` | → `sources` | ✔ | |
| `session` | `S82` | ✔ | Session that screened it |

### 2.21 `crosswalk_cliopatria.csv` — polity ↔ Cliopatria entity ✅ (v1.10, S82; S81 D7; the Stage 6 crosswalk)
| Column | Type | Req. | Notes |
|---|---|---|---|
| `polity_id` | → `polities` | ✔ | PK (`polity_id`, `cliopatria_name`); a polity may map to several entities |
| `cliopatria_name` | text | ✔ | Cliopatria's `Name`, exactly (composites keep their parentheses) |
| `relation` | enum `crosswalk_relation`: `same`, `part` (the polity is part of the entity, in time or space), `contains` (the polity contains the entity), `composite` (the entity is a Cliopatria composite such as "(Holy Roman Empire)") | ✔ | |
| `draw` | enum `crosswalk_draw` (v1.28, S525): `fill` (the shapes are the polity's territory, or a piece or stage of it: filled on the maps), `outline` (a larger entity, a union, league or system of states, a composite, or land outside the polity: an outline on the polity page only), `colony` (colonies and dependencies of the polity: the hatched layer) | ✔ | Rule (S525 report §2): a Cliopatria RELATION entity → `outline`; a composite → `outline`, or `colony` when its extra land is colonial; `same`, `contains` → `fill`; `part` → `fill` when the median of shape area ÷ our area that year (over the shapes inside the polity's years) is ≤ 1.6, `outline` above 2.5; the band between and the exceptions are decided by hand (`changes/S525_crosswalk_5c.py`) |
| `draw_years` | `FROM:TO` ranges separated by `;`, an end may be empty (`1961:`, `:1278;1285:`) (v1.28, S525) | | Only the shapes of these years are used: for layers that carry another territory or a stray fragment inside the polity's years (Mali 1960, Italy 1944 and 1946). Empty: all years |
| `hatch_years` | `FROM:TO` ranges separated by `;`, each optionally followed by `=` and ISO codes separated by `,` (`1415:`, `1707:1800;1801:1922=GBR,IRL;1923:`; v1.31: a code may be `@YEAR`, `1914:1918=@1913`) (v1.30, S529) | | Only on a `fill` row. In these years the row's shapes are cut by present-day borders (Natural Earth): the part in the home countries (those of the polity's capitals in the year, or the codes given; `@YEAR` = the row's own shape alive that year, v1.31) grown by a quarter of a degree stays solid; the rest is drawn hatched in the polity's colour, one piece per present-day country (colonies, protectorates, occupied land inside the home shape, S527 D10, S523 D12). Built by `scripts/build_layers.py`. Empty: never split |
| `wikidata` | `Q…` | | Cliopatria's QID for the entity (a starting point for the polity's own QID, not the same thing) |
| `release` | `v0.2.1` | ✔ | Cliopatria release used: its GitHub tag (v1.27, S524; `v0.21` before) |
| `note_en`, `note_zh` | text | | Differences of definition or dates |

A year with a `same`/`contains` fill shape does not fill the polity's `part` shapes (S524 D2). Filled in the regional batches from `notes/review/A7-coverage-candidates.csv`. Merges move rows (duplicates dropped and logged); splits leave rows with the old polity and report them; removing a polity deletes its rows.
---

### 2.22 Wikidata requests and `scripts/fetch_wikidata.py` ✅ (v1.11, S84; S83 D7)
The workspace cannot reach Wikidata, so QIDs and coordinates come from a script Xuhui runs after each applied batch:
`python scripts/fetch_wikidata.py` (then `validate.py`). It queries (a) every polity with `enwiki` set and `wikidata` empty and (b) the open rows of the request list `../notes/fetch/wikidata-requests.csv` (outside `repo/`, never uploaded; columns `table`, `id`, `enwiki`, `session`, `status`, `note`), written by `edit_ops.request_wikidata(table, term_id, enwiki)` for vocabulary terms (`places`, `languages`, `religions`, `ethnic_groups`, `ideologies`). It stores the QID of the item linked to the exact enwiki title and, for places, its coordinates (P625, 4 decimals) in `lat`/`lon`. A redirect, a disambiguation page, a missing title or a different stored QID is reported with its status in the request list and not stored; the next batch corrects the title. `--dry-run` shows the changes; `--force` replaces stored values; `--fixtures` runs offline on recorded answers. The script keeps column and row order and writes numbers as the workbook export does, so the round trip stays byte-identical.

## 3. Vocabularies (`vocab/`)

All vocabularies share: `id` (PK), `en`, `zh`, `parent` (→ same table, acyclic, optional), `note_en`, `note_zh`. Extra columns:

| File | Extra columns | Seeded from (Stage 1) |
|---|---|---|
| `regions.csv` | `sort` | Legacy `Region` (24 values) |
| `countries.csv` | `iso3` = `id` (no prefix), `is_current`, `continent` (v1.26: `africa`, `america`, `asia`, `europe`, `oceania` by UN M49 (source `un_m49`); Kosovo and Taiwan by geography; the site groups today's countries by it) | Legacy `Code` (199 values) + ISO list; TWN added S75 (geographic unit, standards v1.30 §8) |
| `ethnic_groups.csv` | `level` (`grouping`, `people`), `wikidata` (v1.6); v1.33: groupings nest (Indo-European peoples › Germanic peoples) | Legacy `Ethnic Group` (333); reclassified S71 (standards §7a) |
| `languages.csv` | `level` (`family`, `branch`, `language`, `stage`), `iso639_3`, `glottocode`, `wikidata` (v1.6); v1.33: branches nest, a macrolanguage term may be a parent (Glottolog 5.4, S540) | Legacy `Language` (352); reclassified S71 by ISO 639-3 and Glottolog 5.2.1 |
| `religions.csv` | `level` (`family`, `tradition`, `branch`, `school`), `wikidata` (v1.6) | Legacy `Religion` (106); reclassified S71 |
| `ideologies.csv` | `wikidata` (v1.6, new) | 15 seed terms (S71) |
| `places.csv` | `modern_en`, `modern_zh`, `country` (→ countries), `lat`, `lon`, `wikidata` (v1.6), `coord_precision` (v1.29, S526: empty = the site; `approx` = an approximate or proposed position; `region` = only the region is known, the pin stands in it) | Legacy `Capital` + `Present Day Location` (≈946 pairs); coordinates in Stage 3 (WGS 84, 3 decimals, from Wikidata P625 at the historical site) |
| `government_types.csv` | `roles` (`;`-list of ruler roles), `definition_en`, `definition_zh` | Appendix B (19 types) ✅ |
| `titles.csv` | `gender` (`m, f, n`), `rank_note` | Legacy ruler titles (436 EN/ZH pairs) + A.4 list ✅ |
| `event_types.csv` | `level` (`family`, `type`) (v1.8, new) | 7 families, 24 types (S77; standards §4a D6); only `type` terms are used by events |
| `enums.csv` | `field`, `value`, `en`, `zh`, `sort` (PK = `field`+`value`; no `id`/`parent`) | Bilingual labels for every enum in this spec (roles, bands, vocabulary levels, relation types, name types, precision, certainty, tiers, method, gender; v1.8: event roles and marks; v1.9: flag evidence, licences; v1.10: exclusion outcomes, crosswalk relations; v1.26: continents, note places), so the site never hard-codes them |

Each distinct legacy `"English / 中文"` pair becomes one term. Spelling variants that clearly mean the same thing are merged in the vocabulary step, and the merge is logged in the session report.

---

## 4. Validation (`validate.py`, run locally and by GitHub Actions)

Errors block; warnings are reported.

| # | Check | Level |
|---|---|---|
| V1 | Headers exactly as specified; required columns non-empty | error |
| V2 | Primary keys unique; ID formats valid | error |
| V3 | Every foreign key resolves (incl. vocab `parent`, `present_day_codes`) | error |
| V4 | Enum values valid; attribute roles allowed for the attribute; `share_pct`/`share_year` only on prevalence rows; `scope` (v1.34) only on prevalence rows of ethnic group, language and religion; vocabulary `level` valid (error); a parent at a lower level than its child (warning) (v1.6) | error / warning |
| V5 | Years are integers ≠ 0; `start ≤ end`; empty `end` only where allowed | error |
| V6 | Spans ordered, non-overlapping, gaps ≤ 25 years (error); the note of a span after a gap opens with "After a gap (A–B: cause)" / "经中断（A—B年：原因）" or the dependency-gap form (warning, standards v1.13) | error / warning |
| V7 | Phases tile spans exactly (v1.6: a shared boundary year is allowed) | error |
| V8 | Exactly one `is_primary` per (polity, attribute); v1.34: never on an `empire` row | error |
| V9 | Labels unique per language | error |
| V10 | Ruler, attribute, name and relation dates inside the polity's spans | warning (A.7) |
| V11 | No retired ID used anywhere | error |
| V12 | Vocabulary terms unused by any row (seeded vocabularies `government_types`, `ideologies` and `event_types` exempt; event places count as used; v1.16: the present-day codes of `administrations.csv` count as used) | warning |
| V13 | `ai_assisted` rating without `prompt_version` | error |
| V14 | Missing `_zh` where `_en` is filled (phase notes exempt until Stage 3) | warning |
| V15 | `dur` matches the age at phase end; `area`/`pop` match the thresholds wherever `measures.csv` has a value for that scope | error |
| V16 | Borderline duration: a non-exact start or end whose uncertainty window (standards §6.1) could move the Duration grade across a band | warning |
| V17 | Provenance (v1.2): fact-changing rows in the change log (`changes/log-*.csv`, v1.22) have a source; every `source` key exists in `sources.csv` (error); span precision/certainty set without a source (warning) | error / warning |
| V18 | Relations (v1.2): no duplicates; `succeeded_by`/`restoration_of` not recorded in both directions and in time order (error); lineages with fewer than 2 members (warning) | error / warning |
| V20 | Ruler names (v1.3): no brackets in `name_*` or `alt_name_*` (error), except `alt_name_zh` written temple name（era name）, e.g. 明成祖（永乐） (v1.4, S18); `alt_name_zh` missing where `alt_name_en` is filled (V14 warning) | error |
| V19 | Retired IDs (v1.2): a retired ID no longer exists; `replaced_by` is not itself retired (error); `session` filled (warning); *v1.35:* a removed polity points at its exclusion row or a polity (warning), and only a removed polity may point at an exclusion (error) | error / warning |
| V21 | Personal unions (v1.5): each membership's years lie inside its polity's spans; every union has at least 2 member polities; every membership overlaps another member's; source keys exist | error |
| V22 | Rating rows with `rubric_version` ≥ 2.0 (method not `legacy`) have both `_why_en` and `_why_zh` for the six qualitative dimensions (rubric v2.0 G7, S69) | warning |
| V23 | Prevalence (v1.6): at any year the band lower bounds of one attribute sum to ≤ 100% (per value, the highest band counts); `share_pct` inside its band; `minimal` only with a status row for the same value and years; v1.34: the sum is checked per `scope`, and an `empire` row only in years in which the polity administered a colony, protectorate, mandate, leased territory, trust territory or condominium (the first-listed power of a condominium) | error |
| V24 | A government-type row that starts where no phase starts (standards §1a Ph2a) | warning |
| V25 | Phases graded under rubric v2: evaluative word in the name, missing `name_zh`, under 10 years in a multi-phase polity or over 150 years in a tier A polity without "Short phase:" / "Long phase:" in the note (standards §1a) | warning |
| V26 | Measures (v1.7): a value has a method; a non-legacy value has a year and a source; years inside the scope; no year/method/source/certainty without a value | error |
| V27 | A phase graded under rubric v2 without both area and population in `measures.csv`; a polity row kept although every phase has its own | warning |
| V28 | A non-legacy value within ±10% of a grade threshold that is only an `estimate` or has certainty `probable`/`disputed` (standards §7b D11) | warning |
| V29 | Identical non-legacy area and population on two polities (copied placeholders) | warning |
| V30 | `administrations.csv`: administering and native polities exist; administering polity exists in those years (warning); no duplicates; a condominium has two or more administrators; country codes and Wikidata IDs valid | error |
| V31 | Present-day codes (standards v1.30 §8): the first code is not the country of any of the polity's capitals, or a capital's country is missing from the codes | warning |
| V32 | Events (v1.8): `type` is a `type`-level term, not a family; `source` present; month 1–12 and a valid day, CE only, exact start year, day only with a month; Wikidata ID valid (errors); `note_zh` missing (warning) | error / warning |
| V33 | Every event is linked to at least one polity; the event's years overlap each linked polity's existence | error |
| V34 | `marks`: a span start (`start`), span end (`end`) or phase start (`phase`) of the linked polity lies within the event's years | error |
| V36 | Flags (v1.9): `commons_file` without `File:` and with an image extension; `source` present; each row inside one span; no overlap within a polity beyond a shared year; exactly one `is_primary` per polity with flags (errors); the primary is not the row covering most years (warning) | error / warning |
| V37 | A flag whose file has no `media.csv` row yet (run `fetch_media.py`) | warning |
| V38 | `media.csv`: licence `other` (not free); attribution required without author or credit; bad `sha1`, `width`, `height` | error |
| V39 | A `media.csv` row used by no flag; a `depicted` flag without certainty `probable` or `disputed` | warning |
| V35 | A phase graded under rubric v2 whose start is neither a derived change (span boundary, relation, union, dated status/capital/government row, accession of a monarch, head of state, party leader or effective leader, in that year or the year before) nor marked by a stored event (standards §1a Ph3, §4a) | warning |
| V40 | Exclusions (v1.10): region exists; `related_polity_id` is a polity or a retired ID; session like `S82`; whole years, end not before start; no duplicate name + start (errors); a name that is also the label of a polity in overlapping years; `defer` rows; an I2/I5/filter outcome without `related_polity_id` (warnings) | error / warning |
| V41 | Tier C polities (standards v1.33 I4 T-C4/T-C5): first span note without "Evidence tier C"; ruler rows on a tier C polity | warning |
| V43 | Wikidata and enwiki (v1.11): polity `wikidata` like `Q123`; `enwiki` a title with spaces, not a URL; place `lat`/`lon` numbers in range and set together, `coord_precision` only with coordinates (v1.29) (errors); one QID on several polities, one QID on several terms of a vocabulary, a place with a QID but no coordinates (warnings) | error / warning |
| V45 | Rating rows (v1.12, S87): a polity-level ratings row while every phase of the polity has a rubric-v2 row | warning |
| V46 | Nominal years (v1.13, S138b; standards v1.44): a span note with a nominal-year wording other than "Nominal start: / Nominal end: / Traditional (nominal) start:" and "名义起始： / 名义终止： / 传统（名义）起始：", or with such a label in one language only (`scripts/nominal_labels.py`) | warning |
| V48 | Working codes in displayed texts (v1.18, S445; standards v1.69 §8): a session, batch, decision, screening or version code, a rule reference or an internal ID in a column of `validate.DISPLAY_TEXT` (notes, reasons, rating lines and vocabulary notes of the tables the site shows, EN and ZH, and from v1.19 (S446) the `en`/`zh` labels of `vocab/enums.csv`; from v1.20 (S447) also a code after a slash and the working words: a backticked field name (`` `enwiki` ``), a bare batch code (B7a), "Stage N" (in Chinese 第N阶段 before 收尾, 批次, 之读法 and the like, not 第二阶段 for a phase), "screened", "calibration list", "batch" (批次) and "this session"; not `ratings.note`, `crosswalk_cliopatria.note`, the `session` columns or the change log; from v1.21 (S448) also an Appendix A reference (A.2, A.3, A.4, A.7), a vocabulary ID (`gov.mon.dual`, `place.shule`), a bare field name (`restoration_of`, `vassal_of`, `effective_ruler`, `date_check` …) and an empty "(§)"; from v1.23 (S450) also a method reference by name ("(A test, 3)", "the rung", "the ladder", "E06", "rubric anchor", "rule 2", "restoration rule c3", "case note", 依阶梯, 评级锚点, 规则3), a file name or path (`exclusions.csv`, `notes/review/`), a unit key (`Jiangxia_E`) and an earlier stored value ("Previous value: gis …"), and the source citations, `sources.citation` (`validate.PLAIN_TEXT`)). `edit_ops` refuses to save a new displayed text or citation with such a code (`Data.save()`), unless an accepted-warnings row for V48 names the row and the code | **error** from the M1g close (S450 D3; a warning not counted by `--strict` S445–S449); reported first as a warning so that an accepted-warnings row can clear a reviewed false hit, then raised to an error |
| V49 | Ruler remark and source note in both languages (v1.21, S448; standards v1.70 A.1): `note_en` and `note_zh` both filled or both empty; the same for `source_note_en` and `source_note_zh` | error |
| V50 | Source names in a ruler's remark (v1.21, S448): a database source (enwiki, zhwiki and the other wikis, WorldStatesmen, 英文维基 …) named in `rulers.note_*`; it belongs in `source_note_*`. A reviewed exception is an accepted-warnings row | **error** from the M1g close (S450 D3; transitional S448–S449); an accepted-warnings row clears a reviewed exception |
| V51 | Change-log size (v1.22, S449): a part of the change log over 80 MB (GitHub refuses files over 100 MB); start a new live part | warning |
| V52 | Chinese names and labels (v1.24, S452; standards v1.72 §8): in a Chinese name or label column of a table already read (`scripts/zh_names.V52_SCOPE`; all of `ZH_NAME_COLS` at the M1h close), Latin letters outside Roman numerals and the allowed forms, traditional characters outside `zh_names.TRAD_ALLOW`, ASCII brackets, a separator other than `·` (•, ‧, ・, |, －, a full stop between characters) or a label over 40 characters. `edit_ops` refuses new text that fails it in any Chinese name column. A reviewed exception is an accepted-warnings row (id = the row key, match = the fault) | warning during M1h; **error** at the M1h close |
| V53 | Chinese notes (v1.25, S457; standards v1.76 §8 rule 9 N4): in a displayed note column already read (`scripts/zh_names.V53_SCOPE`: phase, event and event-polity notes and the six grade lines from S457; h3 and h4 columns as they are read), ASCII brackets or punctuation between Chinese characters, a hyphenated number range, an English ordinal on a number, a lower-case Latin word outside brackets or quotation marks (outside `zh_names.NOTE_LATIN_ALLOW`), or traditional characters outside `zh_names.TRAD_ALLOW`. `edit_ops` refuses new text that fails it there. A reviewed exception is an accepted-warnings row (match = the fault) | warning during M1h; **error** at the M1h close |
| V47 | Names and duplicates (v1.15, S367; the S224 name-uniqueness practice and the S216 duplicate check; display labels stay V9): an alternative name (`polity_names`) equal to another polity's `name_en` or `name_zh` without a note in that language; two ruler rows of one polity with the same name, role and title whose known years overlap; two events with the same `name_en`, `name_zh` or `wikidata`; two polities in different regions with the same name, Chinese name, QID or enwiki title and overlapping spans | warning |
| V44 | Source policy (standards §10 S3/S4; S85, narrowed in S126 v1.41): a Wikipedia-only fact marked `certain` — a span of a polity touched by a decisive change logged from S85 on (`set_span`, `add_span`, `add_gap`, `merge`, `split`, `add_polity`), or a non-legacy measure value, whose only sources are `enwiki`/`zhwiki` and whose certainty is `certain` | warning |
| V42 | Cliopatria crosswalk (v1.10): `wikidata` like `Q123`; `release` like `v0.2.1` (a release tag, v1.27; errors); v1.27: when `geo/` is present, every `cliopatria_name` is a name in `geo/shapes.csv` and `release` equals `geo/manifest.json` (errors); `composite` relation and parenthesised name disagree (warning); v1.28: `draw` set (V1) and in `crosswalk_draw` (V4); a Cliopatria RELATION entity has `draw` `outline`, a composite is not `fill`, `draw_years` well formed and leaving at least one shape of the entity (errors); v1.30: `hatch_years` well formed, only on a `fill` row, its codes in `vocab/countries.csv` (errors); v1.31: an `@YEAR` home names a year with a shape of the row (error); *S533 (no version change):* every split run in `geo/pieces.csv` (polity, shape, years) has a solid `core` piece (error: a home that misses the shape left P00528 1809–1820 with nothing to draw) | error / warning |


### 4.1 Accepted warnings (v1.15, S367; S366 D2 a)

Warnings are review prompts, not defects. A warning that has been reviewed and is right as it stands is listed in `docs/accepted-warnings.csv` (UTF-8, LF) with the columns `check` (V1–V53), `id` (the polity, phase, ruler, event, administration, QID or vocabulary ID named in the message; matched as a whole token), `match` (optional text the message must also contain, e.g. `area` or `no coordinates`), `reason` (why it stands) and `session` (e.g. S367). The validator counts such warnings as *accepted* and lists them only with `--show-accepted`; `--strict` fails on open warnings only. A row that no longer matches any warning is itself reported as a warning (remove it). Errors are never accepted, except that V48 and V50 (S450) are matched against this list before they are raised to errors. A release shows 0 errors and only new warnings.

**V29 from S445 (v1.18; S444 D5 a):** identical area and population on two polities are acknowledged only by a V29 row here (id = the later scope, match = `same area and population as <the earlier scope>`, the reason taken from the note); the former sentence "V29: checked against …" left the measure notes, and V29 no longer reads notes (923 rows, session S445). **V48:** a reviewed false hit (a code-like name that is not a working code) is a row with id = the row's ID (a source ID for a citation) and match = the code.

**Frozen at the Stage 3 close (v1.17, S385):** the list stood at **1,254 rows** (V16 616, V28 585, V43 46, V31 2, V35 2, V10 1, V30 1, V40 1; sessions S367, S370, S373, S374) when the `Stage-3` release was tagged. From then on the GitHub workflow runs `validate.py --strict`, so any new open warning fails the run (a red ✗): it is either fixed in the data or accepted by a new row whose `session` names the session that reviewed it, with its reason in the report. Rows are never added to silence a warning without that review, and a stale row is removed in the session that finds it.

---

## 5. Build outputs (summary; detailed with `build.py`)
`scripts/build.py` reads every table above and writes, to `../build/data/` by default (outside `repo/`; `--out` to change): `attributes.json` (v1.33, S540: per attribute `language`, `religion`, `ethnic_group`, `government_type`, each term's rows `[polity, role, start, end, primary]`, start and end empty where the polity's own apply; read by the Explore blocks; home rows only from v1.34), `index.json` (one row per polity: labels, years, duration, region, countries, primary attributes, area, population, envelope grades, Overall, peak phase score, and `[start, end, score]` per phase for Query by Year), `vocab.json` (all terms and enum labels; v1.6 includes `ideologies`), `unions.json` (v1.5: each union's names, notes, computed years and members with their years), `administrations.json` (v1.7: each non-polity territory with its type, years, administering polities and the polity it counts to, if any), `meta.json` (build date, present year, versions, counts; v1.35 `site_version`) `media.json` (v1.9: every flag image with a free licence on record: local image path, licence, author, credit, Commons page, size, for hover credits and a credits page), `events.json` (v1.8: every stored event with its type, years, month/day, place, notes and polity links), `exclusions.json` (v1.10: every `exclusions.csv` row plus the polities removed since Stage 2 — retired IDs without a replacement, named from the change log — with outcome `removed`, for a "Not included" list) and `polity/P00001.json` (everything about one polity; rulers pre-sorted by Appendix A.8; a `lineage` block and, v1.5, a `unions` block: each union with this polity's ranges and its partners; v1.8: a `timeline` merging the derived entries — `start`, `end`, `gap`, `restored`, `relation`/`relation_end`, `union_join`/`union_leave`, dated status, capital and government `attribute` rows — with the stored `event`s, sorted by year, month and day; a derived boundary carries `marked_by` (the stored events that mark it) and sorts with them; each phase carries `marked_by` for a `phase` mark; v1.9: `flags` (each row with its `image` path once fetched, else none: the site shows the placeholder) and, per phase, the flags in use; v1.10: `cliopatria`, the crosswalk rows; v1.11: `wikidata`, `enwiki`; v1.34: `attributes_empire`, per axis with `empire` rows the "With colonies" view — the home prevalence rows cut around the years the empire rows cover, the empire rows, and the status rows). `index.json` rows carry `flag` (primary image) and `flags` (`[start, end, image]` per row, for Query by Year). `index.json` rows carry `unions` (a list of union IDs) for filtering, and *v1.18 (S387, noted in S445):* `qen`, `qzh`, the polity's qualifier in each language, which the site shows faded beside the name. It refuses to build if the validator reports errors. Phase score = computed from the phase's ratings row, else its `legacy_score`. *S69:* each graded phase carries `why` (per dimension, `en`/`zh`): the stored justifications, with Duration, Area and Population lines generated from the age at phase end and the phase's `measures.csv` row when the stored text is empty ("Peak c. 6.1 million km² (50 BCE)." / 「高峰约609万平方公里（前50年）。」; without a figure: "Estimated; no recorded figure."). Computed values (start/end, durations, scores) exist only in these outputs. `search.json` and `search_rulers.json` (S555, website redesign R2; the search palette's index, no schema change): `search.json` holds `names` (per polity every other name, both languages) and `terms` (`[id, en, zh, attribute, polities]` for each language, religion, ethnic group and government type in use); `search_rulers.json` holds `rulers` (one row per ruler: `[name_en, name_zh, position in index.json, start, end, position in titles]`, plus the alternative names where recorded), `titles` (`[en, zh]`) and `n` (the length of `index.json`, checked by the site). `years.json` (S556, website redesign R3; no schema change): each phase row `p` is `[start, end, score, grades, name_en, name_zh, area, population]`, the last two being the phase's `measures` figures (`area_kkm2`, `population_m`; empty where none is recorded), shown and sortable in Query by Year's list. *S557:* in `years.json` a capital row `c` that is not the seat ends with its rank (1 official, 2 secondary, 3 centre, 4 other; the seat has none), so the Year map pins the seat and the lists name the seat and the official capital (no schema change).

### 5.2 Map layers (v1.30, S529)
`scripts/build_layers.py` (run by Claude after `build_maps.py`, and again when a `hatch_years` value changes or shapes are added to or taken from the crosswalk) writes `geo/pieces.csv` and `geo/pieces/eNN.json` (the solid and hatched pieces of the rows with `hatch_years`, numbered from 100001) and `geo/here/X_Y.json` (per ten-degree tile, the shapes and pieces holding the centre of each half-degree cell, runs of consecutive numbers as first and minus the count). `maps.py` reads the pieces: a split shape is drawn as its solid piece, and `maps.json` gains `h` (the hatched layer: `[id, from, to, [ruling polities], kind, ref]`; kind `s` a piece outside the home countries (ref: present-day country), `c` a shape of a `colony` row (clipped to the polity's spans), `d` the last territory of a polity while administrations that begin when it ends last, at most 50 years (ref: the administrations; the ruling polities are the first administrator alive, or all alive ones for zones, condominiums and international administrations; several: drawn grey and cross-hatched)), `hn` (names of the colonial shapes), `pe` (eras with pieces) and `here` (the grid's cell and tile size and tile names). *S530 (Stage 5h, no table change):* the shapes in `geo/eras/` and the pieces in `geo/pieces/` are fitted to the base map's coast by `scripts/coastfit.py` (clipped to the land, grown into bare coastal land no contemporary shape covers, whole islands completed), and `build_maps.CORRECTIONS` corrects Cliopatria's geometry before simplifying (Hainan out of the Republic of China 1950–2023); `geo/manifest.json` records both (`coast_fit`, `corrections`); the grid counts a cell held by the original or the fitted geometry. *S531 (schema v1.31):* `CORRECTIONS` also `split`s a shape at a year (one row more in `geo/shapes.csv`) and `copy`s another shape's geometry; 29 new entries (30 in all) correct 13 faults found by the cross-check against CShapes 2.0 and Cliopatria itself (S531 report). *S533 (no table change):* `build_layers.py` stops when a split leaves no solid core (the home countries miss the shape) and lists split runs whose home, taken from the capitals, is not the row's usual one (a court abroad or in exile); `maps.py` stops on a filled year with nothing to draw; `meta.json` gains `facts_checked_to` (`build.FACTS_CHECKED_TO`, the month to which present-day facts were checked).

## 6. AI ruler import
AI output may keep the master prompt's 5-column `Polity / Title / Name / Start / End` TSV with `"English / 中文"` cells (Appendix A). `import_rulers.py` splits the pairs, resolves polity and title IDs (stopping on anything unmatched), maps acting titles to `is_acting`, and appends new `R` IDs.

## 7. Workbook layout
Sheet order: polities, spans, phases, measures, ratings, polity_attributes, rulers, polity_names, relations, lineages, unions, union_members, administrations (v1.7), events, event_polities (v1.8), flags, media (v1.9), exclusions, crosswalk_cliopatria (v1.10), sources, retired_ids, then the `vocab_*` sheets. Dropdowns (data validation) on every enum and foreign-key column point at the vocabulary sheets. Helper columns (`_…`) can show labels via lookup formulas.

## 8. Legacy → v2 mapping (losslessness checklist)

| Legacy file · column | v2 location |
|---|---|
| polities · Political Entities | `polities.name_*` + `qualifier_*` (split at ` / `, then at the bracketed qualifier) |
| polities · Start, End | `spans` (span 1); End `2026` → empty (205 rows); `2024` (Ba'athist Syria) stays |
| polities · Ethnic Group, Language, Religion, Capital | `polity_attributes` rows → vocab terms |
| polities · Present Day Location | `vocab/places.modern_*` of the capital |
| polities · Founder | `polities.founder_*` |
| polities · Code | `polities.present_day_codes` (and `places.country`) |
| polities · Region | `polities.region_id` |
| polities · Duration (year) | dropped: computed |
| polities · Area, Population (numbers) | `measures` (polity row) |
| polities · Duration/Area/Population grades | `ratings` (polity row); checked against the numbers (V15). Mahameghavahana's Duration S → A (499 years, §6) |
| polities · Economics … Social | `ratings` (polity row, `method = legacy`, `rubric_version = legacy`) |
| polities · Overall; D…S numeric helper columns; spacer columns | dropped: computed / redundant |
| phases · Polity | `phases.polity_id` |
| phases · Start Year, End Year, Region, Overall Score | dropped: denormalised copies (4 rows disagree on years, 5 on Overall) |
| phases · Phase Name, Phase Start, Phase End, Notes | `phases.name_en`, `start`, `end`, `note_en` |
| phases · Phase Score | `phases.legacy_score` |
| rulers · Polity | `rulers.polity_id` |
| rulers · Title | `rulers.title_id` (+ `is_acting` for "Acting …" titles) |
| rulers · Name | `rulers.name_*`; "(anti-king)" / "（对立王）" → `role = rival_claimant` |
| rulers · Start, End | `rulers.start`, `end` |
| workbook · Query sheet | dropped: replaced by the site's Query by Year |

---

## 9. Decisions (S05)

| # | Decision | Status |
|---|---|---|
| 1 | Area and population in `measures.csv` (standards amended to v1.1) | ✅ |
| 2 | Ratings stored wide, **all nine dimensions** per phase; D/A/P checked against the numbers (V15) | ✅ (changed from the proposal, which stored only six) |
| 3 | Phase IDs never renumbered | ✅ |
| 4 | Empty precision = exact; empty certainty = certain. Legacy dates stay flagged as unverified (empty `source`) until Stage 2 | ✅ |
| 5 | Legacy polities default to evidence tier A | ✅ |
| 6 | `retired_ids.csv` for merged and removed polities | ✅ |
| 7 | `_`-prefixed helper columns, not exported | ✅ |
| 9 | (S13, v1.3) Ruler alternative names in `alt_name_en`/`alt_name_zh`; no brackets in names (V20); for Sinosphere monarchs the personal name stays the main name | ✅ |
| 8 | (S11, v1.2) Change log `changes/log.csv` + per-session change scripts; merge/split rules §2.14; checks V17–V19 | ✅ |
