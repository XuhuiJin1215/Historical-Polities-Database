"""S66 — 2.14 close, C5b: rule-driven name calibration (standards v1.25, §8).

Xuhui approved the S65 options N1–N9 (2026-11-07), with notes: Query by Year still shows the name valid in that year
(N1); N4 keeps families of similar polities consistent and allows judgement where enwiki/zhwiki are poorly organised;
the three N1 edge cases follow the conventional name (Crown of Castile; Egypt under the Muhammad Ali dynasty; Electorate
of Hanover). This script applies the rule-driven part: N1, N2, N3, N7, N8 and the Liechtenstein name (N6). The
per-polity title checks (N4–N6) are C5c, at the start of Stage 3.

Run from the repo root:  python changes/S66_C5b_names.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S66')
W = 'enwiki'
d.add_source('unterm', 'UNTERM, United Nations terminology database (country names)', 'https://unterm.un.org/', '2026-11-07')
d.add_source('fmprc', 'Ministry of Foreign Affairs of the PRC, 国家和组织 (country names)', 'https://www.mfa.gov.cn/web/gjhdq_676201/', '2026-11-07')


def drop_name(pid, name_type, name_en, why):
    before = len(d.t['polity_names'])
    d.t['polity_names'] = [n for n in d.t['polity_names']
                           if not (n['polity_id'] == pid and n['name_type'] == name_type and n['name_en'] == name_en)]
    if len(d.t['polity_names']) != before:
        d._touch('polity_names'); d._note('delete_row', pid, f'polity_names: {name_type} {name_en} ({why})', W)


def has_name(pid, name_en):
    return any(n['polity_id'] == pid and n['name_en'] == name_en for n in d.t['polity_names'])


# ---------------------------------------------------------------- N1 two-thirds rule, conventional form (v1.25 §8.2)
N1 = [  # pid, new EN, new ZH, qualifier EN, qualifier ZH, why, old label kept as (type, start, end) unless already a name row
    ('P00681', 'Joseon', '朝鲜王朝', '', '', 'Joseon 1392–1897 = 98% of the span (Korean Empire 1897–1905)', None),
    ('P00659', 'Electorate of Saxony', '萨克森选侯国', '', '', 'electorate 1356–1806 = 88% of the span', None),
    ('P00726', 'Archduchy of Austria', '奥地利大公国', '', '', 'archduchy 1453–1804 = 85% of the span',
     ('conventional', 1804, 1867)),
    ('P00823', 'Electorate of Bavaria', '巴伐利亚选侯国', '', '', 'electorate 1623–1806 = 73% of the span', None),
    ('P00852', 'Electorate of Hanover', '汉诺威选侯国', '', '', 'electorate 1692–1814 = 68% of the span; conventional name '
     '(official: Electorate of Brunswick-Lüneburg; Xuhui S65)', None),
    ('P00579', 'Crown of Castile', '卡斯蒂利亚联合王国', '', '', 'Crown of Castile 1230–1716 = 76% of the span; Castile continues '
     'as the Kingdom of Spain (S63 D2); qualifier "to 1873" no longer needed (N7)', None),
    ('P00924', 'Egypt', '埃及', 'Muhammad Ali dynasty', '穆罕默德·阿里王朝', 'eyalet period 1805–1867 = 81% of the span; '
     'conventional form instead of "Eyalet of Egypt" (Xuhui S65), as Afghanistan (Barakzai dynasty)', None),
]
for pid, en, zh, qen, qzh, why, keep_old in N1:
    P = d.polity(pid)
    old_en, old_zh = P['name_en'], P['name_zh']
    if keep_old and not has_name(pid, old_en):
        t, a, b = keep_old
        d.add_name(pid, t, old_en, old_zh, start=a, end=b, source=W, note_en='Display label until S66', note_zh='S66前之显示名称')
    drop_name(pid, 'conventional', en, 'now the display label')
    d.set_polity(pid, name_en=en, name_zh=zh, qualifier_en=qen, qualifier_zh=qzh, source=W)
    d._note('relabel', pid, f'{old_en} -> {en} (N1, v1.25 §8.2: {why})', W)
if not has_name('P00924', 'Egypt under Muhammad Ali'):
    d.add_name('P00924', 'alternative', 'Egypt under Muhammad Ali', '穆罕默德·阿里治下的埃及', start=1805, end=1848, source=W)

# ---------------------------------------------------------------- N2 current states: full official name (UNTERM / 外交部)
N2 = [  # pid, EN, ZH, short name kept as alternative
    ('P00888', 'State of Kuwait', '科威特国', ('Kuwait', '科威特')),
    ('P01015', 'Sultanate of Oman', '阿曼苏丹国', ('Oman', '阿曼')),
    ('P01050', 'Kingdom of Saudi Arabia', '沙特阿拉伯王国', ('Saudi Arabia', '沙特阿拉伯')),
    ('P01149', 'Republic of the Sudan', '苏丹共和国', None),
    ('P01107', 'Ireland', '爱尔兰', None),            # "Republic of Ireland" stays as the (former) conventional name row
    ('P01108', 'Lebanese Republic', '黎巴嫩共和国', None),
    ('P01173', 'Gabonese Republic', '加蓬共和国', None),
    ('P00869', 'Principality of Liechtenstein', '列支敦士登公国', None),   # Chinese name only (N6)
]
for pid, en, zh, short in N2:
    d.set_polity(pid, name_en=en, name_zh=zh, source='unterm' if d.polity(pid)['name_en'] != en else 'fmprc')
    if short and not has_name(pid, short[0]):
        d.add_name(pid, 'alternative', short[0], short[1], source='unterm', note_en='Short name', note_zh='简称')

# ---------------------------------------------------------------- N3 lower-case "dynasty" (numbered "Nth Dynasty of X" keep enwiki's capital)
DYN = re.compile(r'(?<=[\w\)] )Dynasty\b(?! of)')
for P in d.t['polities']:
    ch = {f: DYN.sub('dynasty', P[f]) for f in ('name_en', 'qualifier_en') if DYN.search(P[f])}
    if ch:
        d.set_polity(P['polity_id'], source=W, **ch)
n3 = 0
for n in d.t['polity_names']:
    if DYN.search(n['name_en']):
        n['name_en'] = DYN.sub('dynasty', n['name_en']); n3 += 1
if n3:
    d._touch('polity_names'); d._note('rename_names', 'polity_names', f'{n3} name rows: "X Dynasty" -> "X dynasty" (N3, v1.25 §8.2)', W)

# ---------------------------------------------------------------- N8 present-day codes: core rule (v1.25 §8.4)
N8 = {
    'P00184': ('HUN', 'Hunnic heartland in Pannonia; the rest conquests'),
    'P00196': ('MEX', 'capitals Dzibanché and Calakmul'),
    'P00225': ('FRA;BEL;DEU', 'capitals Tournai, Soissons, Paris, Metz, Aachen'),
    'P00256': ('HUN', 'ring and heartland in the Pannonian basin'),
    'P00272': ('CZE;SVK', 'heartland Moravia and western Slovakia'),
    'P00278': ('NLD', 'core around Utrecht and Dorestad'),
    'P00301': ('TCD;NGA', 'capitals Njimi (Kanem) and Ngazargamu, Kukawa (Bornu)'),
    'P00329': ('UZB;TJK', 'capitals Samarkand and Bukhara; core Transoxiana (Khorasan a governed province)'),
    'P00337': ('DEU;ITA', 'seats Aachen and Pavia'),
    'P00338': ('DEU;AUT;CZE', 'seats in Germany, Vienna and Prague'),
    'P00355': ('CZE', 'Bohemia proper; the crown lands in Silesia and Lusatia are not the core'),
    'P00367': ('HUN;SVK', 'capitals Esztergom, Székesfehérvár, Buda and Pozsony (1536–1783)'),
    'P00409': ('DNK', 'capitals Roskilde and Copenhagen; Norway, Iceland, Scania and Schleswig are not the core'),
    'P00430': ('POL', 'capitals Gniezno, Kraków'),
    'P00432': ('SWE', 'capital Stockholm; Finland an integral province, not the core'),
    'P00433': ('AFG;PAK', 'capitals Ghazni and Lahore'),
    'P00575': ('POL;RUS', 'capitals Marienburg and Königsberg'),
    'P00582': ('MLI;GIN', 'heartland Manden'),
    'P00659': ('DEU', 'capital Dresden'),
    'P00726': ('AUT', 'capital Vienna; the other Habsburg crowns are separate polities or union members (v1.23)'),
    'P00780': ('DEU;POL;RUS', 'Ducal Prussia (Königsberg) and Brandenburg (Berlin)'),
    'P00804': ('POL;LTU', 'union of the Crown of Poland and the Grand Duchy of Lithuania'),
    'P00823': ('DEU', 'capital Munich'),
    'P00920': ('FRA', 'capital Paris; annexed departments are conquests'),
    'P00927': ('HTI', 'capital Port-au-Prince; the east 1822–1844 a conquest'),
    'P00961': ('MEX', 'capital Mexico City; Central America annexed'),
    'P00999': ('MEX', 'capital Mexico City'),
    'P01028': ('AUT;HUN', 'dual monarchy of two states'),
    'P01035': ('DEU', 'federal state whose members did not become present-day states'),
    'P01069': ('FIN', 'capital Helsinki'),
    'P01073': ('DEU', 'capital Berlin; annexations are not the core'),
    'P01074': ('CZE;SVK', 'Czech lands and Slovakia; Subcarpathian Ruthenia not the core'),
    'P01075': ('POL', 'capital Warsaw'),
    'P01083': ('HUN', 'capital Budapest'),
    'P01403': ('ARM;TUR', 'Greater Armenia around the Ararat plain'),
    'P01404': ('ARM;TUR', 'Greater Armenia around the Ararat plain'),
    'P01405': ('SYR', 'capital Aleppo'),
    'P01436': ('DEU', 'capital Berlin-Cölln'),
}
for pid, (codes, why) in N8.items():
    old = d.polity(pid)['present_day_codes']
    d.set_polity(pid, present_day_codes=codes, source=W)
    d._note('codes', pid, f'{old} -> {codes} (N8 core rule, v1.25 §8.4: {why})', W)

d.save()
print('S66 done:', len(N1), 'relabels (N1),', len(N2), 'current-state names (N2),', len(N8), 'code lists (N8)')
