"""S537 - Cliopatria v0.2.2 adoption, part 2: crosswalk notes and one row that go with the rebuilt geo/ (S536 D1-D5 a;
S537 decisions in the report). Applied after S536_cliopatria_v022.py, together with geo/ rebuilt from v0.2.2.

  1. Abkhazia and Iberia 888-1009 (S536 D2 a): build_maps.CORRECTIONS cuts v0.2.2's merged "Kingdom of the Iberians"
     along v0.2.1's border; the notes of both rows say so.
  2. The RSFSR (S534 D8): v0.2.2's "Russian Republic" 1918-1919 snapshots are Soviet-held Russia; a row draws them for the
     RSFSR in place of a circle at Moscow (18.3 million km², which reached Rome); the Russian Republic row of P00600 notes it.
  3. Appended note sentences (S536's, and S529-S531's "Map (S5xx)"): a full stop before them.
  4. Occupation remnants: draw_years leaves out v0.2.2's remnant snapshots of six occupied polities.
  5. Notes of the rows touched by the new corrections (Northern Wei, Rouran, Volhynia).
  6. Kievan Rus' 1056-1132: the principalities v0.2.2 draws apart, where not polities of their own, drawn with it.
  7. Xuhui's answers: the RSFSR filled with the Soviet republics 1920-21 (D4 b); Nordic and Polish-Lithuanian kingdoms
     (D9-D10) and the Vakataka branches (D11) drawn from the new corrections.
Run from the repo root:  python changes/S537_cliopatria_v022_geo.py [--dry]
"""
import re, sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S537'
DRY = '--dry' in sys.argv
SRC = 'cliopatria'
RELEASE = 'v0.2.2'

d = Data('.', session=SES)
cw = d.t['crosswalk_cliopatria']


def row(pid, name):
    r = [x for x in cw if x['polity_id'] == pid and x['cliopatria_name'] == name]
    assert len(r) == 1, (pid, name, len(r))
    return r[0]


def put(r, note_en, note_zh):
    d.set_crosswalk(r['polity_id'], r['cliopatria_name'], relation=r['relation'], draw=r['draw'], draw_years=r['draw_years'],
                    hatch_years=r['hatch_years'], release=RELEASE, wikidata=r['wikidata'], note_en=note_en, note_zh=note_zh,
                    source=SRC)


# 3. full stops before appended note sentences: S536's "Cliopatria v0.2.2 (S536): …" (137 English, 136 Chinese notes ran
#    on without one) and the S529-S531 "Map (S5xx): …" sentences (29 and 29); first, so that 1 and 2 replace whole sentences
EN_TAIL = re.compile(r'(?<!new in)(?<! [Ii]n) (Cliopatria v0\.2\.2 \(S536\): |Map \(S5\d\d\): )')
ZH_TAIL = re.compile(r' (Cliopatria v0\.2\.2（S536）：|地图（S5\d\d）：)')
n_en = n_zh = 0


def en_fix(m):
    global n_en
    if m.string[m.start() - 1] in '.!?':
        return m.group(0)
    n_en += 1
    return '. ' + m.group(1)


def zh_fix(m):
    global n_zh
    n_zh += 1
    return m.group(1) if m.string[m.start() - 1] == '。' else '。' + m.group(1)   # the space goes either way


for r in list(cw):
    en = EN_TAIL.sub(en_fix, r['note_en']) if r['note_en'] else ''
    zh = ZH_TAIL.sub(zh_fix, r['note_zh']) if r['note_zh'] else ''
    if (en, zh) != (r['note_en'], r['note_zh']):
        put(r, en, zh)
print(f'full stops: {n_en} English sentences given one; {n_zh} Chinese sentences joined without the space')

# 1. Abkhazia (P00321, "Georgia") and the Kingdom of the Iberians (P00360)
r = row('P00360', 'Kingdom of the Iberians')
en, zh = r['note_en'], r['note_zh']
old_en = ' Cliopatria v0.2.2 (S536): snapshots 814–1009 (24.2 to 111.2 thousand km²).'
old_zh = 'Cliopatria v0.2.2（S536）：快照814—1009年（2.42万至11.12万平方公里）。'
assert en.endswith(old_en) and zh.endswith(old_zh), (en, zh)
put(r, en[:-len(old_en)] + ' Cliopatria v0.2.2 (S536, S537): snapshots 814–999 (24.2 to 24.6 thousand km²). v0.2.2 merged the '
    'Kingdom of Abkhazia into its 888–1009 snapshots; a correction cuts them along v0.2.1\'s border, and the 1000–1009 '
    'snapshot, Abkhazia\'s alone, is drawn as "Georgia".',
    zh[:-len(old_zh)] + 'Cliopatria v0.2.2（S536、S537）：快照814—999年（2.42万至2.46万平方公里）。v0.2.2将阿布哈兹王国并入其888—1009年快照；'
    '经修正按v0.2.1的边界切分，1000—1009年快照仅为阿布哈兹，改作“Georgia”绘出。')
r = row('P00321', 'Georgia')
put(r, r['note_en'] + '. Cliopatria v0.2.2 (S537): its 888–1009 snapshots sit inside the "Kingdom of the Iberians"; a '
    'correction cuts them out again as "Georgia" (59.1 to 86.6 thousand km²).',
    r['note_zh'] + '。Cliopatria v0.2.2（S537）：其888—1009年快照并入“Kingdom of the Iberians”，经修正重新切出，仍作“Georgia”'
    '（5.91万至8.66万平方公里）。')

# 2. The RSFSR (P01068) and the Russian Republic row of Russia (P00600)
r = row('P00600', 'Russian Republic')
assert r['note_en'].endswith('(S217 C103)'), r['note_en']
put(r, r['note_en'] + '. Cliopatria v0.2.2 (S537): the 1918–1919 snapshots now draw Soviet-held Russia only (2.41 and 1.76 '
    'million km²; the Whites are the "Russian State"), used for the Russian Socialist Federative Soviet Republic.',
    r['note_zh'] + '。Cliopatria v0.2.2（S537）：1918—1919年快照改为仅绘苏维埃控制的俄国（240.77万与175.74万平方公里；白军为“Russian '
    'State”），用于俄罗斯社会主义联邦苏维埃共和国。')
before = len(cw)
d.set_crosswalk('P01068', 'Russian Republic', relation='part', draw='fill', draw_years='1918:1919', hatch_years='',
                release=RELEASE, wikidata='Q139319',
                note_en='Snapshots 1918–1919 (2.41 and 1.76 million km²): Soviet-held Russia (the 1917 snapshot is the '
                        "Provisional Government's Russia, not used); the RSFSR's territory in place of a circle at Moscow, "
                        '1917 and 1920–1922 taking the nearest snapshot (S537, S534 D8)',
                note_zh='快照1918—1919年（240.77万与175.74万平方公里）：苏维埃控制的俄国（1917年快照为临时政府时期的俄国，不用）；'
                        '以此绘出该国疆域，取代以莫斯科为中心的圆，1917年与1920—1922年取最近年份的快照（S537、S534 D8）',
                source=SRC)

# 4. Occupation remnants (S537, capital-in-territory scan): v0.2.2 leaves an occupied home country as a remnant of under
#    2 % of the snapshot before; the polity goes on in our data, so draw_years leaves the remnant out and the nearest
#    snapshot is drawn (lighter, "territory of year Y"), as with Norway 1941-1944 since S525
REMNANT = [
    ('P00974', 'Kingdom of Belgium', ':1914;1919:', 'Belgium 1915–1918 (488 km²: the Tianjin concession; Belgium occupied)',
     '比利时1915—1918年（488平方公里：仅天津租界；比利时本土被占领）'),
    ('P00947', 'Kingdom of Norway', ':1939;1945:', 'Norway 1940 (371 km²: Jan Mayen)', '挪威1940年（371平方公里：扬马延岛）'),
    ('P00409', 'Denmark', ':1939;1941:', 'Denmark 1940 (1.5 thousand km²: the Faroes)', '丹麦1940年（1,469平方公里：法罗群岛）'),
    ('P01115', 'Free French', ':1942;1944:', 'Free France 1943 (297 km²: Saint-Pierre and Miquelon)',
     '自由法国1943年（297平方公里：圣皮埃尔和密克隆）'),
    ('P00967', 'Emirate of Nejd', ':1839;1846:', 'Nejd 1840–1845 (193 km² in the Empty Quarter; the Egyptian occupation)',
     '内志1840—1845年（鲁卜哈利沙漠中193平方公里；埃及占领时期）'),
    ('P00026', 'Neo-Assyrian Empire', ':-651;-615:', 'the empire 650–616 BCE (99 km²; v0.2.2 draws its land as "Assyrian Egypt")',
     '前650—前616年的帝国（99平方公里；v0.2.2将其疆域绘作“Assyrian Egypt”）'),
]
for pid, name, win, what_en, what_zh in REMNANT:
    r = row(pid, name)
    assert r['draw_years'] in ('', ':1940;1945:'), (pid, r['draw_years'])
    sep_en = '' if r['note_en'].endswith('.') else '.'
    sep_zh = '' if r['note_zh'].endswith('。') else '。'
    d.set_crosswalk(pid, name, relation=r['relation'], draw=r['draw'], draw_years=win, hatch_years=r['hatch_years'],
                    release=RELEASE, wikidata=r['wikidata'],
                    note_en=r['note_en'] + sep_en + f' Cliopatria v0.2.2 (S537): the remnant of {what_en} is left out; '
                            'those years take the nearest snapshot.',
                    note_zh=r['note_zh'] + sep_zh + f'Cliopatria v0.2.2（S537）：{what_zh}的残片不用，这些年份取最近年份的快照。',
                    source=SRC)
print(f'remnants left out: {len(REMNANT)} rows')

# 5. Notes for the new build_maps.CORRECTIONS (capital-in-territory scan): Northern Wei / Rouran, Volhynia
NOTES = [
    ('P00190', 'Northern Wei',
     'Cliopatria v0.2.2 (S537): a correction gives it the Rouran land south of 41.3° N and east of 110.5° E in 402–533 '
     '(Pingcheng, its capital to 493, with northern Shanxi and Hebei: about 100 thousand km²).',
     'Cliopatria v0.2.2（S537）：经修正，402—533年北纬41.3°以南、东经110.5°以东的柔然图形划归北魏（含其493年前的都城平城及晋北、冀北，约10万平方公里）。'),
    ('P00201', 'Rouran Khaganate',
     'Cliopatria v0.2.2 (S537): its land south of 41.3° N and east of 110.5° E goes to Northern Wei in 402–533 (a correction).',
     'Cliopatria v0.2.2（S537）：402—533年其北纬41.3°以南、东经110.5°以东部分经修正划归北魏。'),
    ('P00437', 'Principality of Volhynia',
     'Cliopatria v0.2.2 (S537): its 1056–1191 snapshots also carry the Pontic steppe and a piece of Crimea (up to 534 '
     'thousand km²); a correction drops them.',
     'Cliopatria v0.2.2（S537）：其1056—1191年快照另含黑海北岸草原与克里米亚一角（至多53.4万平方公里），经修正去除。'),
]
for pid, name, en, zh in NOTES:
    r = row(pid, name)
    sep_en = '' if r['note_en'].endswith('.') else '.'
    sep_zh = '' if r['note_zh'].endswith('。') else '。'
    put(r, r['note_en'] + sep_en + ' ' + en, r['note_zh'] + sep_zh + zh)

# 6. Kievan Rus' 1056-1132 (S537, capital-in-territory scan): from 1056 v0.2.2 draws the principalities apart from
#    "Kievan Rus'", which keeps the northern lands without Kiev. The principalities that are not polities of their own in
#    the data in those years are drawn with Kievan Rus' (relation contains: tier 1, drawn together with its own shape).
RUS = [('Principality of Kiev', 'Q1483430', '1056:1131'), ('Principality of Pereyaslavl', 'Q1261908', '1056:1132'),
       ('Principality of Chernigov', 'Q1322662', '1056:1096'), ('Principality of Rostov-Suzdal', 'Q83546', '1056:1124'),
       ('Principality of Smolensk', 'Q1483495', '1056:1124'), ('Principality of Volhynia', 'Q680472', '1056:1132'),
       ('Principality of Peremyshl', 'Q4350658', '1056:1083'), ('Principality of Ryazan', 'Q269109', '1094:1126')]
for name, qid, win in RUS:
    y0, y1 = win.split(':')
    d.set_crosswalk('P00358', name, relation='contains', draw='fill', draw_years=win, hatch_years='', release=RELEASE,
                    wikidata=qid,
                    note_en=f'Cliopatria v0.2.2 (S537): one of the principalities v0.2.2 draws apart from "Kievan Rus\'" from '
                            f'1056; drawn as part of Kievan Rus\' in {y0}–{y1}, while it is not a polity of its own in the data',
                    note_zh=f'Cliopatria v0.2.2（S537）：v0.2.2自1056年起将其与“Kievan Rus\'”分绘；{y0}—{y1}年本数据中'
                            '该公国尚非独立政权，计入基辅罗斯绘出',
                    source=SRC)
r = row('P00358', "Kievan Rus'")
sep_en = '' if r['note_en'].endswith('.') else '.'
sep_zh = '' if r['note_zh'].endswith('。') else '。'
put(r, r['note_en'] + sep_en + ' Cliopatria v0.2.2 (S537): from 1056 v0.2.2 draws the principalities apart, leaving "Kievan '
    'Rus\'" the northern lands without Kiev; the principalities that are not polities of their own in the data are drawn '
    'with it to 1132 (8 rows).',
    r['note_zh'] + sep_zh + 'Cliopatria v0.2.2（S537）：v0.2.2自1056年起将诸公国分绘，“Kievan Rus\'”仅余北方土地而不含基辅；本数据中'
    '尚非独立政权的公国随其绘出，至1132年（8行）。')

# 7. Xuhui's answers (2026-12-16): D4 b (the RSFSR also filled with the Soviet republics 1920-21), D9-D11 a (new
#    build_maps.CORRECTIONS: kingdoms cut out of the Kalmar and Jagiellonian unions' shapes; the Vakataka realm cut at 77.5 E)
def upd(pid, name, add_en, add_zh, **kw):
    r = row(pid, name)
    f = dict(relation=r['relation'], draw=r['draw'], draw_years=r['draw_years'], hatch_years=r['hatch_years'])
    f.update(kw)
    sep_en = '' if r['note_en'].endswith('.') else '.'
    sep_zh = '' if r['note_zh'].endswith('。') else '。'
    d.set_crosswalk(pid, name, release=RELEASE, wikidata=r['wikidata'], source=SRC,
                    note_en=r['note_en'] + sep_en + ' ' + add_en, note_zh=r['note_zh'] + sep_zh + add_zh, **f)


upd('P01068', 'Republics of the Soviet Union',
    'S537 (D4 b): filled for 1920–1921 (and 1922 as the nearest snapshot), though it also takes in the other Soviet '
    'republics, Bukhara and Khorezm.',
    'S537（D4 b）：1920—1921年填色绘出（1922年取最近年份的快照），虽然其中亦含其他苏维埃共和国及布哈拉、花剌子模。',
    draw='fill', draw_years='1920:1921')
_K_EN = ('Cliopatria v0.2.2 (S537): from {y} Cliopatria draws it only inside the {u}; a correction gives it the part of '
         'that shape inside its own {t} snapshot{extra}, so it is drawn to {e}.')
_K_ZH = 'Cliopatria v0.2.2（S537）：自{y}年起Cliopatria仅将其绘于{uz}之内；经修正，取该图形中位于其{t}年快照以内的部分{extra}，绘至{e}年。'
upd('P00356', 'Old Kingdom of Norway',
    _K_EN.format(y=1402, u='Kalmar Union (and from 1526 Denmark-Norway)', t='1395–1401', extra='', e=1537),
    _K_ZH.format(y=1402, uz='卡尔马联盟（1526年起为丹麦—挪威）', t='1395—1401', extra='', e=1537))
upd('P00409', 'Kingdom of Denmark',
    _K_EN.format(y=1402, u='Kalmar Union', t='1395–1401', extra=' (the 1402–1406 fragment replaced)', e=1525),
    _K_ZH.format(y=1402, uz='卡尔马联盟', t='1395—1401', extra='（1402—1406年的残片被替换）', e=1525), draw_years=':1525')
upd('P00409', 'Denmark-Norway',
    'S537 (D9 a): Norway, a kingdom of its own in personal union to 1537, is hatched in 1526–1537 and solid from 1538.',
    'S537（D9 a）：挪威至1537年仍为共主邦联中的独立王国，1526—1537年以斜线绘出，1538年起为实色。',
    hatch_years='1526:1537=DNK,SWE;1538:1658=DNK,NOR,SWE;1659:=DNK,NOR')
upd('P00432', 'Kingdom of Sweden',
    _K_EN.format(y=1402, u='Kalmar Union', t='1395–1401', extra=' (1402–1501, 1521–1525; 1502–1520 and from 1526 its own '
                 'snapshots)', e=1525),
    _K_ZH.format(y=1402, uz='卡尔马联盟', t='1395—1401', extra='（1402—1501年、1521—1525年；1502—1520年及1526年起用其自身快照）',
                 e=1525))
upd('P02040', 'Kingdom of Poland',
    _K_EN.format(y=1450, u='"House of Jagiellon"', t='1440–1449', extra=' and Royal Prussia (from 1466)', e=1569),
    _K_ZH.format(y=1450, uz='“House of Jagiellon”', t='1440—1449', extra='及王室普鲁士（1466年起）', e=1569))
upd('P00584', 'Grand Duchy of Lithuania',
    _K_EN.format(y=1450, u='"House of Jagiellon"', t='1431–1449', extra=' (its losses to Muscovy follow the union\'s shape)',
                 e=1569),
    _K_ZH.format(y=1450, uz='“House of Jagiellon”', t='1431—1449', extra='（其被莫斯科夺去的土地随联合图形变化）', e=1569))
upd('P00159', 'Vakataka Kingdom',
    'Cliopatria v0.2.2 (S537 D11): in 330–480 a correction cuts the realm along 77.5° E (low confidence); this branch '
    'keeps the east (Nagpur, Wardha), the Vatsagulma branch takes the west.',
    'Cliopatria v0.2.2（S537 D11）：330—480年经修正沿东经77.5°切分（把握较低）；本支保留东部（那格浦尔、瓦尔达），西部归跋沙古拉姆支。')
upd('P01678', 'Vakataka Kingdom',
    'S537 (D11 a): from 481, after the senior branch, Harishena\'s line holds the whole realm: filled for 481–510.',
    'S537（D11 a）：481年起长支已绝，诃梨犀那一系据有全境：481—510年填色绘出。',
    relation='contains', draw='fill', draw_years='481:510')
d.set_crosswalk('P01678', 'Vakataka Kingdom (Vatsagulma)', relation='same', draw='fill', draw_years='', hatch_years='',
                release=RELEASE, wikidata='',
                note_en='Made by a correction (S537 D11): the Vākāṭaka realm west of 77.5° E in 330–480 (149 to 284 thousand '
                        'km²; Washim, Ajanta, to the Godavari); a straight line, low confidence',
                note_zh='由修正生成（S537 D11）：330—480年伐迦陀迦疆域中东经77.5°以西部分（14.9万至28.4万平方公里；瓦希姆、阿旃陀，至戈达瓦里河）；'
                        '直线切分，把握较低',
                source=SRC)

after = len(d.t['crosswalk_cliopatria'])
assert (before, after) == (1703, 1713), (before, after)
assert all(x['release'] == RELEASE for x in d.t['crosswalk_cliopatria'])
print(f'crosswalk: {before} -> {after} rows; P01068 "Russian Republic", 8 Kievan Rus\' principality rows and the '
      'Vatsagulma row added')
if not DRY:
    d.save()
