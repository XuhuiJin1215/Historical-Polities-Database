"""S525 - Stage 5c: crosswalk refinement (S524 D4 a). Schema v1.28.
Every crosswalk row gets `draw` (fill, outline, colony) and, where needed, `draw_years` (the years whose shapes it may use).

  D   draw for every row. The rule (report §2):
        RELATION entity (alliance, vassalage, personal union)            -> outline   (S524 D3)
        composite "(X)" = the polity with its dependencies                -> outline; colony when the extra land is colonial
        same, contains                                                    -> fill      (the polity's own territory, or a piece of it)
        part: median of (shape area / our area that year) over the shapes inside the polity's years
              <= 1.6 -> fill (a time slice of the same state);  > 2.5 -> outline (a larger entity)
      and the hand decisions in HAND (unions, leagues, systems of states, colonial entities, same land with a smaller
      area figure of ours, wrong land); every `part` row in the band 1.6-2.5 or with no shape inside its years, and every
      `contains` row above 1.6, must be in HAND (the script stops otherwise).
  Y   draw_years for rows whose Cliopatria layer carries another territory or a stray fragment inside the polity's years
      (YEARS; e.g. Mali 1960 = the federation with Senegal, Italy 1944/1946 = the Tianjin concession).
  A   two rows added: Cliopatria v0.2.1 stores Prussia 1809-1867 under "Confederation of the Rhine" and "German
      Confederation" (label points in Prussia, areas 170-447 thousand km2; both confederations are non-polities here, X0908,
      X0909), while its "Kingdom of Prussia" rows of 1807-1847 are fragments (Memel 1,787 km2, Neuchatel 594 km2).
  X   one row deleted: "Nabhani Dynasty" (1169-1176) is drawn in Yemen (label 44.5 E, 14.6 N); the polity is Oman's.
Run from the repo root:  python changes/S525_crosswalk_5c.py [--dry] [--diff FILE]
"""
import collections, csv, statistics, sys
sys.path.insert(0, 'scripts')
from edit_ops import Data
import maps

SES = 'S525'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
SRC = 'cliopatria'
FILL_MAX, OUTLINE_MIN = 1.6, 2.5

WHY = {
    'U': 'a union, league or confederation of several polities: outline',
    'S': 'a system of states or a larger entity that holds other polities: outline',
    'C': 'colonial land: the hatched layer',
    'T': 'the same land (a time slice of the state; our area figure is smaller): fill',
    'W': 'the shapes lie outside the polity (another territory, a misplaced polygon or a stray fragment): outline',
    'K': 'kept as the polity\'s own territory: fill',
}
# (polity_id, cliopatria_name) -> (draw, reason)
HAND = {
    # part rows in the band 1.6-2.5 or without a shape inside the polity's years
    ('P00040', 'Twenty-third Dynasty of Egypt'): ('fill', 'T'),
    ('P00058', 'Peloponnesian League'): ('outline', 'U'),
    ('P00143', 'Mahan'): ('outline', 'U'),
    ('P00348', 'Middle Franks'): ('outline', 'S'),
    ('P00356', 'Kalmar Union'): ('outline', 'U'),
    ('P00358', "Rus'"): ('fill', 'T'),
    ('P00431', 'Ngô Dynasty'): ('fill', 'T'),
    ('P00432', 'Kalmar Union'): ('outline', 'U'),
    ('P00432', 'United Kingdoms of Sweden and Norway'): ('outline', 'U'),
    ('P00435', 'Ngô Dynasty'): ('fill', 'T'),
    ('P00447', 'Ngô Dynasty'): ('fill', 'T'),
    ('P00487', 'Angevin Empire'): ('outline', 'S'),
    ('P00553', 'Halych-Volhynia occupation'): ('outline', 'W'),
    ('P00626', 'Bahrani Dynasty'): ('fill', 'T'),
    ('P00726', 'Austrian Empire'): ('fill', 'T'),
    ('P00780', 'Brandenburg-Prussia'): ('outline', 'U'),
    ('P00867', 'House of Savoy'): ('outline', 'S'),
    ('P00947', 'United Kingdoms of Sweden and Norway'): ('outline', 'U'),
    ('P01040', 'Kingdom of Bulgaria'): ('fill', 'T'),
    ('P01073', 'Nazi Germany'): ('fill', 'K'),
    ('P01139', 'Republic of China'): ('fill', 'T'),
    ('P01226', 'Kingdom of Cambodia'): ('fill', 'T'),
    ('P01284', 'Saint Kitts'): ('outline', 'W'),
    ('P01321', 'Russian-occupied territories'): ('outline', 'U'),
    ('P01365', 'Kingdom of Dali'): ('fill', 'T'),
    ('P01405', 'Hamdanid Emirates'): ('outline', 'U'),
    ('P01426', 'Danelaw'): ('outline', 'S'),
    ('P01797', 'Kazakh Khanate'): ('outline', 'S'),
    ('P01811', 'Sumerian City-States'): ('outline', 'S'),
    ('P01814', 'Sumerian City-States'): ('outline', 'S'),
    ('P01821', 'Elam'): ('fill', 'T'),
    ('P01855', 'Neo-Hittite states'): ('outline', 'S'),
    ('P01859', 'Neo-Hittite states'): ('outline', 'S'),
    ('P01862', 'Neo-Hittite states'): ('outline', 'S'),
    ('P01865', 'Neo-Hittite states'): ('outline', 'S'),
    ('P01866', 'Neo-Hittite states'): ('outline', 'S'),
    ('P01911', 'Zengid dynasty'): ('outline', 'U'),
    ('P01912', 'Zengid dynasty'): ('outline', 'U'),
    ('P02008', 'Livonian Conference'): ('outline', 'U'),
    ('P00726', 'Habsburg Monarchy'): ('outline', 'U'),
    ('P00926', 'Empire of Haiti'): ('outline', 'S'),
    ('P00939', 'Empire of Haiti'): ('outline', 'S'),
    ('P01604', 'Shan States'): ('outline', 'S'),
    # part rows above 2.5 that are the polity's own land (fill)
    ('P00040', 'New Kingdom of Egypt'): ('fill', 'T'),
    ('P00093', 'Thirtieth Dynasty of Egypt'): ('fill', 'T'),
    ('P00870', 'Kingdom of Sardinia'): ('fill', 'T'),
    ('P00948', 'Kingdom of Monaco'): ('fill', 'T'),
    ('P00948', 'Principality of Monaco'): ('fill', 'T'),
    ('P01369', 'Kazakh Khanate'): ('outline', 'S'),
    ('P02068', 'Kingdom of Arles'): ('outline', 'W'),
    ('P00892', 'Gorkha Kingdom'): ('fill', 'T'),
    # part rows at or below 1.6 that are unions, larger entities, colonies or another land
    ('P00356', 'Norway-Denmark'): ('outline', 'U'),
    ('P00409', 'Denmark-England'): ('outline', 'U'),
    ('P01428', 'Denmark-England'): ('outline', 'U'),
    ('P00528', 'Iberian Union'): ('outline', 'U'),
    ('P00579', 'Iberian Union'): ('outline', 'U'),
    ('P00584', 'House of Jagiellon'): ('outline', 'U'),
    ('P00889', 'Trucial States'): ('outline', 'U'),
    ('P01068', 'Republics of the Soviet Union'): ('outline', 'U'),
    ('P01330', 'Russian-occupied territories'): ('outline', 'U'),
    ('P00748', 'Eastern Chagatai Khanate'): ('outline', 'S'),
    ('P02219', 'Italian Nationalists'): ('outline', 'W'),
    ('P01399', 'Himyarite Kingdom'): ('outline', 'W'),
    ('P00487', 'English Colonial Empire'): ('colony', 'C'),
    ('P00859', 'British Colonial Empire'): ('colony', 'C'),
    ('P00859', 'British Raj'): ('colony', 'C'),
    ('P00974', 'Belgian Congo'): ('colony', 'C'),
    ('P01115', 'Free French'): ('colony', 'C'),
    # contains rows
    ('P00026', 'Assyrian Egypt'): ('outline', 'W'),
    ('P00136', 'Indo-Scythians'): ('outline', 'S'),
    ('P00229', 'Ostrogoths'): ('fill', 'K'),
    ('P00489', 'Norman Italy'): ('outline', 'S'),
    ('P02136', 'Norman Italy'): ('outline', 'S'),
    ('P02138', 'County of Rosellón'): ('outline', 'S'),
    ('P00409', 'Greenland'): ('colony', 'C'),
    ('P00432', 'New Sweden'): ('colony', 'C'),
    ('P01062', 'Empire of China'): ('fill', 'K'),
    # composites carrying colonial land (other composites: outline by the rule)
    ('P00487', '(Kingdom of England)'): ('colony', 'C'),
    ('P00812', '(Dutch Republic)'): ('colony', 'C'),
    ('P00905', '(Batavian Republic)'): ('colony', 'C'),
    ('P00950', '(Netherlands)'): ('colony', 'C'),
    ('P00859', '(British Empire)'): ('colony', 'C'),
    ('P00949', '(Bourbon Kingdom of France)'): ('colony', 'C'),
    ('P00972', '(Bourbon Kingdom of France)'): ('colony', 'C'),
    ('P01001', '(French Second Republic)'): ('colony', 'C'),
    ('P01008', '(Second French Empire)'): ('colony', 'C'),
    ('P01033', '(French Third Republic)'): ('colony', 'C'),
    ('P01115', '(French Fourth Republic)'): ('colony', 'C'),
    ('P02099', '(Vichy France)'): ('colony', 'C'),
    ('P01335', '(Russian Federation)'): ('colony', 'C'),
}
# (polity_id, cliopatria_name) -> (draw_years, reason)
YEARS = {
    ('P01175', 'Mali Federation'): ('1961:', 'the 1960 layer is the federation with Senegal (X1358)'),
    ('P00609', 'Kingdom of Sicily'): (':1278', 'from 1279 the layer is the island kingdom (and a 0.5 thousand km2 fragment)'),
    ('P00521', 'Kingdom of Sicily'): (':1278;1285:', '1279-1284: a 0.5 thousand km2 fragment 860 km from Palermo'),
    ('P01139', 'Republic of China'): ('1950:', 'the 1949 layer is the whole mainland (10.1 million km2)'),
    ('P00094', 'Han'): (':-207', 'the -206 to -204 layer is Liu Bang\'s kingdom of Han'),
    ('P00124', 'Han Dynasty'): (':5', '6-13: a 0.1 thousand km2 fragment'),
    ('P00870', 'Kingdom of Italy'): (':1938;1945:1945', '1939-1943: Albania and occupied land (323 to 455 thousand km2; ours 296-310), the 1938 shape stands for the core (S523 D12); 1944 and 1946: the Tianjin concession only (0.3 thousand km2)'),
    ('P00947', 'Kingdom of Norway'): (':1940;1945:', '1941-1944: Jan Mayen only (0.4 thousand km2)'),
    ('P00409', 'Denmark-Norway'): (':1939', '1940: a 1.4 thousand km2 fragment'),
    ('P00409', 'Kingdom of Denmark'): (':1401', '1402-1406: a 0.1 thousand km2 fragment'),
    ('P00409', '(Kingdom of Denmark)'): (':1401', '1402-1406: a 0.1 thousand km2 fragment'),
    ('P00780', 'Kingdom of Prussia'): (':1806', '1807-1863: fragments (Memel, Neuchatel); Prussia itself is under the confederation names'),
    ('P00176', 'Byzantine Empire'): (':1205;1227:', '1206-1226: a 4.3 thousand km2 fragment in the Latin years'),
    ('P00513', 'Almohad Caliphate'): (':1249;1260:', '1250-1259: a 1.2 thousand km2 fragment in Murcia'),
    ('P00385', 'Fatimid Caliphate'): (':1168', '1169-1176: Arabian land after the caliphate'),
    ('P00761', 'Safavid Dynasty'): (':1726', '1727-1737: 0.1-0.3 thousand km2 fragments'),
    ('P00999', 'Centralist Mexico'): (':1845', '1846-1847: a 0.6 thousand km2 fragment'),
    ('P00999', 'Federated Republic of Mexico'): (':1864;1866:', '1865: 0.2 thousand km2 in Yucatán'),
    ('P01050', 'Emirate of Nejd'): (':1894;1905:', '1895-1904: a 0.05 thousand km2 fragment near Ha\'il'),
    ('P00225', 'Kingdom of the Franks'): (':660;666:', '661-665: a 0.1 thousand km2 fragment'),
    ('P00487', 'Kingdom of England'): (':1647;1653:', '1648-1652: a 20 thousand km2 remnant 480 km from London'),
    ('P00573', 'Blue Horde'): (':1401', '1402-1449: an 18.8 thousand km2 remnant 755 km from Sarai'),
    ('P00824', 'Yarubid dynasty'): (':1740', '1741-1743: the East African coast only'),
    ('P01073', 'Nazi Germany'): (':1939', 'from 1940 the layer includes occupied countries (1.6 to 3.3 million km2; ours 0.7): the 1939 shape stands for the core (S523 D12; the hatched occupied land comes in 5g)'),
    ('P01032', 'Empire of Japan'): (':1931', 'from 1932 the layer includes Manchukuo and later occupied China and South-East Asia (2.1 to 7.1 million km2; ours 0.75): the 1931 shape stands for the core (S523 D12)'),
    ('P00892', 'Gorkha Kingdom'): ('1769:', 'before 1769 the layer gives Gorkha the later kingdom\'s extent (148 thousand km2; ours 5.5 to 32)'),
}
ADD = [
    ('P00780', 'Confederation of the Rhine', 'part', 'fill', '1809:1814', 'Q154741',
     'Cliopatria v0.2.1 stores Prussia\'s territory of 1809–1814 under this name (label point in East Prussia; '
     '170.6 and 258.1 thousand km²); the confederation itself is not a polity here (X0908)',
     'Cliopatria v0.2.1将普鲁士1809—1814年的疆域记于此名下（标注点在东普鲁士；17.06万与25.81万平方公里）；'
     '该邦联本身在本数据中不作为政权（X0908）'),
    ('P00780', 'German Confederation', 'part', 'fill', '1815:1867', 'Q151624',
     'Cliopatria v0.2.1 stores Prussia\'s territory of 1815–1867 under this name (label point in Brandenburg; '
     '281.4 to 446.9 thousand km²); the confederation itself is not a polity here (X0909)',
     'Cliopatria v0.2.1将普鲁士1815—1867年的疆域记于此名下（标注点在勃兰登堡；28.14万至44.69万平方公里）；'
     '该邦联本身在本数据中不作为政权（X0909）'),
]
DELETE = [('P00534', 'Nabhani Dynasty',
           'Cliopatria v0.2.1 draws "Nabhani Dynasty" (1169–1176) in Yemen (label 44.5 E, 14.6 N); the polity is the Nabhani '
           'dynasty of Oman, so the shapes are not its territory (S525)')]
ENUMS = [('crosswalk_draw', 'fill', 'Filled: the polity\'s territory', '填充：本政权疆域', '1'),
         ('crosswalk_draw', 'outline', 'Outline only: a larger entity', '仅轮廓：更大的实体', '2'),
         ('crosswalk_draw', 'colony', 'Hatched: colonies and dependencies', '斜线：殖民地与属地', '3')]

d = Data('.', session=SES)
R = maps.Resolver('.', 2026, D=d.t, V={'places': d.t['vocab/places']})
rel_names = R.relation_names
stats = collections.Counter(); diff = []

def logd(cls, key, col, old, new):
    stats[(cls, new if col == 'draw' else col)] += 1
    diff.append({'class': cls, 'id': key, 'column': col, 'old': old, 'new': new})

def median_ratio(pid, n):
    """Median of shape area / our area that year, over the entity's shapes inside the polity's spans (None if none)."""
    out = []
    for a, b, k in R.by_name.get(n, []):
        for s0, s1 in R.spans[pid]:
            lo, hi = max(a, s0), min(b, s1)
            if lo <= hi:
                y = (lo + hi) // 2 or 1
                ours = R._area(pid, y)
                if ours:
                    out.append(R.shape_area[k] / ours)
    return statistics.median(out) if out else None

R.shape_area = {}
with open('geo/shapes.csv', encoding='utf-8', newline='') as f:
    for s in csv.DictReader(f):
        R.shape_area[int(s['k'])] = float(s['area_km2'])

# ---- X, A
for pid, name, why in DELETE:
    d.delete_crosswalk(pid, name, reason=why, source=SRC)
    logd('X', f'{pid};{name}', 'row', 'present', 'deleted')
for pid, name, rel, draw, yrs, q, en, zh in ADD:
    d.set_crosswalk(pid, name, relation=rel, draw=draw, draw_years=yrs, wikidata=q, note_en=en, note_zh=zh, source=SRC)
    logd('A', f'{pid};{name}', 'row', '', f'{rel}/{draw}/{yrs}')

# ---- D, Y
used = set(); problems = []
for r in sorted(d.t['crosswalk_cliopatria'], key=lambda r: (r['polity_id'], r['cliopatria_name'])):
    key = (r['polity_id'], r['cliopatria_name'])
    if key in {(a[0], a[1]) for a in ADD}:
        continue
    rel, n = r['relation'], r['cliopatria_name']
    ratio = median_ratio(*key)
    if n in rel_names:
        draw, why = 'outline', 'a Cliopatria RELATION entity (two states together): outline (S524 D3)'
        if key in HAND:
            problems.append(f'{key}: RELATION entity in HAND')
    elif key in HAND:
        draw, code = HAND[key]; used.add(key)
        why = WHY[code] + (f' (area ratio {ratio:.2f})' if ratio is not None else ' (no shape inside the polity\'s years)')
    elif rel == 'composite':
        draw, why = 'outline', 'a composite: the polity with its dependencies; its own shape comes from the other rows: outline'
    elif rel == 'same':
        draw, why = 'fill', 'the polity\'s own shape: fill'
    elif rel == 'contains':
        if ratio is not None and ratio > FILL_MAX:
            problems.append(f'{key}: contains with ratio {ratio:.2f} not decided')
        draw, why = 'fill', 'a piece or stage of the polity: fill'
    else:   # part
        if ratio is None or FILL_MAX < ratio <= OUTLINE_MIN:
            problems.append(f'{key}: part with ratio {ratio} not decided')
            continue
        draw = 'fill' if ratio <= FILL_MAX else 'outline'
        why = (f'a time slice of the same state (area ratio {ratio:.2f} <= {FILL_MAX}): fill' if draw == 'fill'
               else f'a larger entity (area ratio {ratio:.2f} > {OUTLINE_MIN}): outline')
    yrs, ywhy = YEARS.get(key, ('', ''))
    if yrs:
        used.add(('Y',) + key)
    old_d, old_y = r['draw'], r['draw_years']
    full_why = why + (f'; years {yrs}: {ywhy}' if yrs else '')
    d.set_crosswalk(r['polity_id'], n, relation=rel, draw=draw, draw_years=yrs, release=r['release'], wikidata=r['wikidata'],
                    note_en=r['note_en'], note_zh=r['note_zh'], source=SRC)
    d.log[-1]['detail'] += f'. {full_why} (S525 rule, S524 D4)'
    logd('D', f'{r["polity_id"]};{n}', 'draw', old_d, draw)
    if yrs:
        logd('Y', f'{r["polity_id"]};{n}', 'draw_years', old_y, yrs)
    r['_why'] = full_why

missing = [k for k in HAND if k not in used] + [k for k in YEARS if ('Y',) + k not in used]
if problems or missing:
    raise SystemExit('S525 stopped:\n  ' + '\n  '.join(problems + [f'unused {m}' for m in missing]))

have = {(e['field'], e['value']) for e in d.t['vocab/enums']}
for f, v, en, zh, so in ENUMS:
    if (f, v) not in have:
        d.t['vocab/enums'].append({'field': f, 'value': v, 'en': en, 'zh': zh, 'sort': so})
        d._note('add_enum', f'{f}.{v}', f'vocab/enums: {en} / {zh} (schema v1.28, S525)', '')
        logd('E', f'{f}.{v}', 'en', '', en)
d._touch('vocab/enums')

# the reason of each row goes to the review list (not to the data: the crosswalk notes stay as they are)
with open('../s525_draw_reasons.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(['polity_id', 'cliopatria_name', 'relation', 'draw', 'draw_years', 'reason'])
    for r in sorted(d.t['crosswalk_cliopatria'], key=lambda r: (r['polity_id'], r['cliopatria_name'])):
        w.writerow([r['polity_id'], r['cliopatria_name'], r['relation'], r['draw'], r['draw_years'],
                    r.pop('_why', 'added (S525 A)')])

print(f'{SES}: {len(diff)} changes')
for (c, v), n in sorted(stats.items()):
    print(f'  {c:<2} {v:<12} {n:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
if not DRY:
    d.save()
