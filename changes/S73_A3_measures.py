"""S73 — Stage 3 A3 applied: schema v1.7, standards v1.29 §7b (Xuhui approved S72 D1–D14, 2026-11-08; open questions:
colonial populations count (1, "as long as the standards are consistent across polities"), dependency gaps count to the
overlord (2)).

What this script changes (the schema, validator, build, workbook scripts and docs change with it):
  1. data/administrations.csv (new, S72 D13): the empty table of non-polity territories. Rows are added in the Stage 3 batches
     only for gaps, dependency gaps, client states and condominiums that touch a polity in the batch; colonies in Stage 6.
  2. data/measures.csv (S72 D12): the shared `certainty` and `source` columns (empty in all 1,261 rows) are replaced by per-value
     columns `area_method/_source/_certainty` and `population_method/_source/_certainty`; every legacy value gets method
     `legacy` (V26 then requires a year and a source only for values entered from now on).
  3. vocab/enums.csv: bilingual labels for `measure_method` (6) and `admin_type` (10).
  4. data/sources.csv: Cliopatria (CC BY 4.0), used as the area source for P01402 and as the cross-check in the batches.
  5. P01402 Abbasid Caliphate (restored, 1152–1258): the area copied from the first caliphate (11.1 M km²) is replaced by the
     Cliopatria polygon (c. 168,000 km², 1202–1205: Iraq from Tikrit to the Gulf, with al-Nasir's Khuzestan conquests);
     Area grade S -> C (V15). The population (30 M, also copied) stays `legacy` and is corrected in the G04 batch: no sourced
     figure was found in S73 (S72 §2.6).
All other measure corrections listed in S72 §2.6 are made in the regional batches, where each polity is opened anyway.

Run from the repo root:  python changes/S73_A3_measures.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))

# the new table must exist before the data are loaded
if not os.path.exists('data/administrations.csv'):
    with open('data/administrations.csv', 'w', encoding='utf-8', newline='') as f:
        f.write('admin_id,name_en,name_zh,type,start,end,start_precision,end_precision,admin_polity_ids,native_polity_id,'
                'present_day_codes,wikidata,certainty,source,note_en,note_zh\n')
from edit_ops import Data

d = Data('.', session='S73')

# 1. administrations.csv: created above (empty); logged
d._note('add_table', 'data/administrations.csv', 'new empty table of non-polity territories (schema v1.7 §2.15; S72 D13)')
d._touch('administrations')

# 2. measures.csv: per-value provenance columns; legacy methods
assert all(not m.get('certainty') and not m.get('source') for m in d.t['measures']), 'old certainty/source columns are not empty'
n_area = n_pop = 0
for m in d.t['measures']:
    m.pop('certainty', None); m.pop('source', None)
    if m['area_kkm2'] and not m['area_method']:
        m['area_method'] = 'legacy'; n_area += 1
    if m['population_m'] and not m['population_method']:
        m['population_method'] = 'legacy'; n_pop += 1
d._touch('measures')
d._note('set_measure', '*', f'schema v1.7: columns certainty/source (empty in every row) replaced by area_/population_ method, source, '
                            f'certainty; method legacy on {n_area} areas and {n_pop} populations (S72 D12)')

# 3. enum labels
ENUMS = [
    ('measure_method', 'census', 'Census or official count', '普查或官方统计'),
    ('measure_method', 'published', 'Published estimate', '已发表的估计'),
    ('measure_method', 'gis', 'Computed from map polygons', '据地图多边形测算'),
    ('measure_method', 'derived', 'Derived from published figures', '据已发表数据推算'),
    ('measure_method', 'estimate', 'Estimate (basis in the note)', '估计（依据见注释）'),
    ('measure_method', 'legacy', 'Legacy value (unsourced)', '旧版数值（无出处）'),
    ('admin_type', 'colony', 'Colony', '殖民地'),
    ('admin_type', 'protectorate', 'Protectorate', '保护国'),
    ('admin_type', 'mandate', 'League of Nations mandate', '国际联盟委任统治地'),
    ('admin_type', 'trust_territory', 'UN trust territory', '联合国托管领土'),
    ('admin_type', 'leased_territory', 'Leased territory', '租借地'),
    ('admin_type', 'condominium', 'Condominium', '共管地'),
    ('admin_type', 'military_occupation', 'Military occupation', '军事占领'),
    ('admin_type', 'occupation_zone', 'Occupation zone', '占领区'),
    ('admin_type', 'international_administration', 'International administration', '国际共管'),
    ('admin_type', 'client_state', 'Client or puppet state', '附庸或傀儡政权'),
]
have = {(e['field'], e['value']) for e in d.t['vocab/enums']}
sort_of = {}
for field, value, en, zh in ENUMS:
    sort_of[field] = sort_of.get(field, 0) + 1
    if (field, value) not in have:
        d.t['vocab/enums'].append({'field': field, 'value': value, 'en': en, 'zh': zh, 'sort': str(sort_of[field])})
        d._note('add_enum', f'{field}.{value}', f'{en} / {zh}', 'enwiki')
d._touch('vocab/enums')

# 4. source
d.add_source('cliopatria', 'Cliopatria — geospatial database of world-wide political entities, 3400 BCE–2024 CE (Seshat Global History '
             'Databank; Scientific Data 12, 247, 2025), release cliopatria_polities_only_v021, CC BY 4.0',
             'https://github.com/Seshat-Global-History-Databank/cliopatria', '2026-11-08')

# 5. P01402: copied area replaced
d.set_measure('P01402', area_kkm2='168', area_year='1202', area_method='gis', area_source='cliopatria', area_certainty='probable',
              note_en='Area: Cliopatria polygon for 1202–1205 (Iraq from Tikrit to the Persian Gulf, with Khuzestan under al-Nasir); '
                      'the earlier 11.1 million km² was copied from the first caliphate (S68, S72). Population still legacy (copied): '
                      'to be corrected in the G04 batch.',
              note_zh='面积：据Cliopatria 1202—1205年多边形（伊拉克自提克里特至波斯湾，含纳绥尔时期所得胡齐斯坦）；原1110万平方公里系由前期哈里发国照抄（S68、S72）。'
                      '人口仍为旧值（照抄），待G04批次更正。',
              source='cliopatria;britannica', reason='copied legacy area corrected (S72 §2.6, D10 gis)')
r = next(r for r in d.t['ratings'] if r['scope_id'] == 'P01402')
if r['area'] != 'C':
    d._note('set_grade', 'P01402', f'area {r["area"]} -> C (168 thousand km², V15)', 'cliopatria')
    r['area'] = 'C'
    d._touch('ratings')

d.save()
