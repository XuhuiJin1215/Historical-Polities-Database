"""S529 - Stage 5g: the colonies and occupations layer (S523 D5, D12; S527 D10). Schema v1.30.

  H   `crosswalk_cliopatria.hatch_years` (new column) on the filled rows whose Cliopatria shapes carry colonies, protectorates
      or occupied land inside the home country's polygon (S525 list `5g-filled-with-overseas-land.csv`, the occupation
      stopgaps of S525 §3): in those years scripts/build_pieces.py cuts each shape by present-day borders (Natural Earth);
      the part in the home countries (those of the polity's capitals in the year, or the codes after '=') stays solid, the
      rest goes to the hatched layer in the polity's colour (S527 D10: every power the same way).
  W   the S525 occupation stopgaps lifted (draw_years): Nazi Germany (:1939), Empire of Japan (:1931); Kingdom of Italy keeps
      only the Tianjin-only years out (1944, 1946); Denmark-Norway's :1939 stays (the 1940 layer is Denmark alone).
  C   colonial Cliopatria entities not yet in the crosswalk added as `colony` rows of the power that held them (clipped to
      the power's spans on the map): the Spanish and Portuguese composites, Italian Africa, German Africa, New France, French
      India, Saint-Domingue 1800-1804 ("French Louisiana"), the French colonies 1805-1814, Danish India, the Danish Gold Coast,
      and Australia 1905-1941 under Britain (the layer is crosswalked to P01049, which starts in 1942).
  D   Free French (P01115, 1940-1944) from colony to fill: the lands Free France held are the territory of that phase.
  F   "Estado Novo" (1926-1975: Portugal with its colonies; until now Portugal 1926-1975 was drawn from 1925 or 1976) added as
      a filled row of the Portuguese Republic with hatch_years.
  A   A0059 Allied occupation of Japan: native polity P01032 (the Empire of Japan), so that the occupied islands are drawn
      hatched in 1945-1952, when no Japanese polity is alive (S523 D12: holes filled from the native polity's shape).
Run from the repo root:  python changes/S529_colonies_5g.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S529'
DRY = '--dry' in sys.argv
SRC = 'cliopatria'

# (polity_id, cliopatria_name) -> (hatch_years, draw_years or None to keep, reason)
HATCH = {
    ('P00528', 'Kingdom of Portugal'): ('1415:', None, 'Portugal with its colonies (Ceuta from 1415; Africa from the 1880s)'),
    ('P01059', 'Portuguese Republic'): ('1911:1925', None, 'Portugal with its colonies 1911–1925'),
    ('P00812', 'Dutch Republic'): ('1582:', None, 'the Republic with its larger colonies'),
    ('P00905', 'Batavian Republic'): ('1796:', None, 'the Republic with its colonies'),
    ('P00859', 'Kingdom of Great Britain'): ('1707:1800;1801:1922=GBR,IRL;1923:', None,
                                             'Great Britain with its colonies and dependencies (Ireland home 1801–1922)'),
    ('P00579', 'Kingdom of Spain'): ('1516:', None, 'Castile with the Aragonese realms and the overseas lands'),
    ('P01036', 'First Spanish Republic'): ('1873:', None, 'Spain with its colonies'),
    ('P01037', 'Kingdom of Spain'): ('1874:', None, 'Spain with its colonies and the Moroccan protectorate'),
    ('P01099', 'Second Spanish Republic'): ('1931:', None, 'Spain with its colonies and the Moroccan protectorate'),
    ('P01106', 'Francoist Spain'): ('1936:', None, 'Spain with its colonies and the Moroccan protectorate'),
    ('P00974', 'Kingdom of Belgium'): ('1830:', None, 'Belgium (the Congo is a separate colony row)'),
    ('P01035', 'German Empire'): ('1867:', None, 'Germany with its colonies and Kiautschou'),
    ('P01032', 'Empire of Japan'): ('1868:', '', 'Japan with its colonies (Taiwan, Korea, Karafuto, Kwantung, the South Seas) '
                                                 'and from 1932 Manchukuo and the occupied lands; the :1931 stopgap lifted'),
    ('P01073', 'Nazi Germany'): ('1936:=DEU,AUT', '', 'Germany with Austria; the Sudetenland, the Protectorate, the annexed and '
                                                      'occupied lands hatched; the :1939 stopgap lifted'),
    ('P00870', 'Kingdom of Italy'): ('1861:', ':1943;1945:1945', 'Italy with the Dodecanese, Albania and the occupied lands '
                                                                  '1939–1943 (1944 and 1946 are Tianjin only: left out)'),
    ('P01157', 'French Fifth Republic'): ('1958:', None, 'France with Algeria to 1962, the Community 1958–1960 and the '
                                                          'overseas collectivities (overseas departments are home)'),
    ('P00895', 'United States of America'): ('1776:', None, 'the United States with its territories outside the present-day '
                                                            'country (the Philippines, Puerto Rico, Guam, the Canal Zone …)'),
    ('P00409', 'Denmark'): ('1945:', None, 'Denmark with Greenland and the Faroe Islands'),
    ('P01033', 'French Third Republic'): ('1871:', None, 'France with the occupied Rhineland and the Saar (1919–1935)'),
    ('P01115', 'French Fourth Republic'): ('1945:', None, 'France with its zones of occupation in Germany and Austria and the Saar'),
    ('P01087', 'Union of Soviet Socialist Republics'): (
        '1922:=RUS,UKR,BLR,KAZ,UZB,TKM,KGZ,TJK,GEO,ARM,AZE,MDA,LTU,LVA,EST', None,
        'the Union with the fifteen republics as home; the Soviet zones of occupation in Germany and Austria, Porkkala and '
        'the other lands outside the republics hatched'),
    ('P00409', 'Denmark-Norway'): ('1526:1658=DNK,NOR,SWE;1659:=DNK,NOR', None,
                                   'Denmark-Norway with Iceland, the Faroes, Greenland and the duchies (Scania home to 1658)'),
}
WIN_EN = ' Map (S529): from Stage 5g the years {h} are split by present-day borders: land outside the home countries is drawn hatched (colonies, protectorates, occupied land).'
WIN_ZH = ' 地图（S529）：自第5g阶段起，{h}年的图形按今日国界切分：本土以外的土地以斜线绘出（殖民地、保护地、占领地）。'

# new colony rows: (polity_id, cliopatria_name, relation, draw_years, wikidata, note_en, note_zh)
COLONY = [
    ('P00579', '(Spanish Empire)', 'composite', '', 'Q80702',
     'Composite 1516–1931: Spain with its empire overseas; drawn as the hatched layer (S529)',
     '合成实体1516—1931年：西班牙连同其海外帝国；以斜线层绘出（S529）'),
    ('P01036', '(Spanish Empire)', 'composite', '', 'Q80702',
     'Composite 1516–1931: Spain with its empire overseas; drawn as the hatched layer (S529)',
     '合成实体1516—1931年：西班牙连同其海外帝国；以斜线层绘出（S529）'),
    ('P01037', '(Spanish Empire)', 'composite', '', 'Q80702',
     'Composite 1516–1931: Spain with its empire overseas; drawn as the hatched layer (S529)',
     '合成实体1516—1931年：西班牙连同其海外帝国；以斜线层绘出（S529）'),
    ('P00528', '(Portuguese Empire)', 'composite', '', 'Q200464',
     'Composite 1502–1910: Portugal with its empire overseas; drawn as the hatched layer (S529)',
     '合成实体1502—1910年：葡萄牙连同其海外帝国；以斜线层绘出（S529）'),
    ('P00870', 'Italian Africa', 'part', '', 'Q926295',
     'Snapshots 1890–1943: Eritrea, Somaliland, Libya and from 1936 Ethiopia; the hatched layer (S529)',
     '快照1890—1943年：厄立特里亚、索马里兰、利比亚，1936年起含埃塞俄比亚；斜线层（S529）'),
    ('P01035', 'German Africa', 'part', '', 'Q5551337',
     'Snapshots 1871–1918: the German colonies in Africa; the hatched layer (S529)',
     '快照1871—1918年：德国在非洲的殖民地；斜线层（S529）'),
    ('P00339', 'New France', 'part', '', 'Q170604',
     'Snapshots 1609–1791: the French settlements in North America; the hatched layer (S529)',
     '快照1609—1791年：法国在北美的定居地；斜线层（S529）'),
    ('P00339', 'French India', 'part', '', '',
     'Snapshots 1673–1847: the French stations in India and the Mascarenes; the hatched layer (S529)',
     '快照1673—1847年：法国在印度的商站与马斯克林群岛；斜线层（S529）'),
    ('P00904', 'French Louisiana', 'part', '', 'Q5501836',
     'Snapshots 1800–1804: the layer lies on Hispaniola (Saint-Domingue), not Louisiana; the hatched layer (S529)',
     '快照1800—1804年：此图层位于伊斯帕尼奥拉岛（圣多明各），并非路易斯安那；斜线层（S529）'),
    ('P00920', 'First French colonial empire', 'part', '', '',
     'Snapshots 1805–1814: the remaining French colonies; the hatched layer (S529)',
     '快照1805—1814年：法国余下的殖民地；斜线层（S529）'),
    ('P00409', 'Danish India', 'part', '', '',
     'Snapshots 1757–1808: Tranquebar and the other Danish stations; the hatched layer (S529)',
     '快照1757—1808年：特兰奎巴等丹麦商站；斜线层（S529）'),
    ('P00409', 'Danish Gold Coast', 'part', '', 'Q1144591',
     'Snapshots 1659–1852: the Danish forts on the Gold Coast; the hatched layer (S529)',
     '快照1659—1852年：丹麦在黄金海岸的要塞；斜线层（S529）'),
    ('P00859', 'Commonwealth of Australia', 'part', ':1941', 'Q408',
     'Snapshots 1905–1941 of this layer: Australia as a British dominion before it counts as sovereign here (1942, '
     'P01049); the hatched layer (S529)',
     '此图层1905—1941年的快照：澳大利亚在本数据计为主权国家（1942年，P01049）之前作为英国自治领；斜线层（S529）'),
]
# rows whose draw changes: (polity_id, cliopatria_name) -> (draw, reason)
DRAW = {('P01115', 'Free French'): ('fill', 'the lands Free France held 1940–1944 (French Equatorial Africa and the colonies that '
                                            'rallied) are the territory of its Free France phase, with its capital Brazzaville; '
                                            'as a colony row the polity was drawn 1940–1944 from its 1945 shape, over occupied '
                                            'and Vichy France (S529)')}
FILL = [('P01059', 'Estado Novo', 'part', '1926:1975', '1926:1975', 'Q824489',
         'Snapshots 1926–1975: Portugal with its colonies (2,198 to 2,202 thousand km²); until S529 Portugal 1926–1975 was drawn '
         'from the 1925 or 1976 shape; from S529 the colonies are hatched (hatch_years)',
         '快照1926—1975年：葡萄牙连同其殖民地（219.8万至220.2万平方公里）；S529之前葡萄牙1926—1975年借用1925年或1976年的图形；'
         '自S529起殖民地以斜线绘出（hatch_years）')]

d = Data('.', session=SES)
n = {'H': 0, 'W': 0, 'C': 0, 'F': 0, 'A': 0}
rows = {(r['polity_id'], r['cliopatria_name']): r for r in d.t['crosswalk_cliopatria']}
for key, (hy, dy, why) in HATCH.items():
    r = rows[key]
    old_dy = r['draw_years']
    d.set_crosswalk(key[0], key[1], relation=r['relation'], draw=r['draw'], draw_years=r['draw_years'] if dy is None else dy,
                    hatch_years=hy, release=r['release'], wikidata=r['wikidata'],
                    note_en=r['note_en'] + WIN_EN.format(h=hy), note_zh=r['note_zh'] + WIN_ZH.format(h=hy), source=SRC)
    d.log[-1]['detail'] += f'. {why} (S529 H, S527 D10, S523 D12)'
    n['H'] += 1
    if dy is not None and dy != old_dy:
        n['W'] += 1
for (pid, name), (dr, why) in DRAW.items():
    r = rows[(pid, name)]
    d.set_crosswalk(pid, name, relation=r['relation'], draw=dr, release=r['release'], wikidata=r['wikidata'],
                    note_en=r['note_en'], note_zh=r['note_zh'], source=SRC)
    d.log[-1]['detail'] += f'. {why}'
    n['D'] = n.get('D', 0) + 1
for pid, name, rel, dy, q, en, zh in COLONY:
    d.set_crosswalk(pid, name, relation=rel, draw='colony', draw_years=dy, wikidata=q, note_en=en, note_zh=zh, source=SRC)
    n['C'] += 1
for pid, name, rel, dy, hy, q, en, zh in FILL:
    d.set_crosswalk(pid, name, relation=rel, draw='fill', draw_years=dy, hatch_years=hy, wikidata=q, note_en=en, note_zh=zh,
                    source=SRC)
    n['F'] += 1
d.set_administration('A0059', native_polity_id='P01032', source='enwiki',
                     reason='the occupied state was the Empire of Japan (its span ends 1945; Japan from 1952 is P01127); '
                            'the map draws its last shape hatched in the occupiers\' colours 1945–1952 (S529, S523 D12)')
n['A'] += 1
print(f'{SES}: {n}')
if not DRY:
    d.save()
