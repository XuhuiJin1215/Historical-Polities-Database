"""S273 — S3-G11-B19a: the Iberian crowns and Portugal — the Crown of Castile (Spain to 1873), the Crown of Aragon, the Kingdom of Majorca
and the Kingdom of Portugal (to 1910) (standards v1.58; S250 screening, batch plan B19, candidates C047 and C097). B19 was split by Xuhui
(2026-11-23: ~50 phases and ~340 ruler rows against the W1 guide): B19a Iberia (this script), B19b the southern Italian kingdoms with the
Sardinia add. Every ruler row checked against the English Wikipedia lists ("List of Portuguese monarchs", "List of Castilian monarchs",
"List of heads of state of Spain", "List of Aragonese monarchs", "Kingdom of Majorca", "List of regents", "List of Spanish regents",
"List of prime ministers of Portugal", "List of prime ministers of Spain") and WorldStatesmen "Portugal" and "Spain" (read in the built-in
browser, 2026-11-23); re-phasing, dated attributes, codes, per-phase measures, events, the flag check, relations, administrations (W10),
records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S273). Report notes/sessions/2026-11-23-S273-G11-B19a.md. Templates: changes/S272_G11_B18.py, changes/S271_G11_B17.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Majorca's gap 1286–1295: 'a' kept (enwiki reigns 1276–1286, 1295–1311; WorldStatesmen "1286–1298 part of Aragón") | 'b' removed, one
     span 1276–1344 (James II kept Roussillon, Cerdanya and Montpellier and his court at Perpignan while Alfonso III held the islands; §3.3a).
  D2 Constitutional episodes before 1834 (Ph2 a, de facto): 'a' phases at each change of government type (Portugal 1820, 1823, 1826, 1828,
     1834; Spain 1808, 1814, 1820, 1823, 1834), with the heads of government of Spain's Trienio from the enwiki list | 'b' one phase each
     (Portugal 1820–1834, Spain 1808–1834), autocratic, the constitutional years in the notes.
  D3 The War of the Spanish Succession in the Crown of Aragon (screening C097): 'a' a phase 1705–1716 (Archduke Charles III recognised in the
     realms; S217 R3 a) after a short phase 1700–1705 (the house of Bourbon, Ph2 b) | 'b' one phase 1700–1716 with Charles III a rival row.
  D4 The label of P00579: 'a' kept "Crown of Castile", with "Monarchy of Spain" (1516–1716) and "Kingdom of Spain" (1716–1873) as names |
     'b' relabelled "Kingdom of Spain" with the qualifier "Castile–Spain".
  D5 Heads of government of Portugal's constitutional monarchy: 'a' 50 rows from the enwiki list (1834–1910; terms under a month left out,
     A.3) | 'b' none (monarch rows only, as before).

Run from the repo root:  python changes/S273_G11_B19a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S273')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
POR, ARA, CAS, MAJ = 'P00528', 'P00539', 'P00579', 'P00605'
FRA, FREMP, UK, HRE, AUS, GRA, BRA, NAV = 'P00339', 'P00920', 'P00859', 'P00338', 'P00726', 'P00580', 'P00964', 'P00333'
REPPT, REPES = 'P01059', 'P01036'
TAG = ('S3-G11-B19a (S273): ', 'S3-G11-B19a（S273）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV, HOG = 'monarch', 'regent', 'rival_claimant', 'head_of_government'
KING, QUEEN, RGT, QRGT, PRN, CNT, PM = ('title.king', 'title.queen', 'title.regent_shezheng', 'title.queen_regent', 'title.prince',
                                       'title.count_bojue', 'title.prime_minister_shouxiang')

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_iberia_b19a', 'English Wikipedia, "List of Portuguese monarchs", "List of Castilian monarchs", "List of heads of state of Spain", '
        '"List of Aragonese monarchs", "Kingdom of Majorca", "James II of Majorca", "James III of Majorca", "List of regents", "List of Spanish regents", '
        '"List of prime ministers of Portugal", "List of prime ministers of Spain", "Kingdom of Portugal", "Crown of Castile", "Crown of Aragon" '
        'and the event articles (read through the API in the built-in browser, S273)',
        'https://en.wikipedia.org/wiki/List_of_Portuguese_monarchs',
        'Portugal from São Mamede (24 June 1128), king from 1139, the Philippine kings 1580/1581–1640, the Braganza restoration 1 December 1640, '
        'the Republic 5 October 1910; Castile and León united 1230; the Crown of Aragon from 1162/1164, the interregnum 1410–1412, the claimants '
        'of 1462–1472, Charles III 1705–1707 in Aragon; Majorca 1276–1286, 1295–1344; prime ministers of Portugal from 24 September 1834 and of '
        'Spain (first secretaries of state to 1823, presidents of the council of ministers from 1823).'),
    WP=('worldstatesmen_portugal', 'WorldStatesmen.org, "Portugal" (Portugal.htm: chronology, counts and kings, regents, governors of the kingdom '
        '1807–1820, prime ministers) (read in the built-in browser, S273)', 'https://www.worldstatesmen.org/Portugal.htm',
        'Independent list of the kings and regents from 1112 with days, the Philippine kings from 17 July 1580, António I in dissidence (19 June '
        '1580 – 11 August 1583), the regencies of 1807–1821, Maria II in rebellion in the Azores from 15 March 1830, and the prime ministers from '
        '24 September 1834.'),
    WE=('worldstatesmen_spain', 'WorldStatesmen.org, "Spain" (Spain.html: Castile and León, the Spanish Monarchy, Aragon, Majorca, Navarre, '
        'regents, rival kings and prime ministers) (read in the built-in browser, S273)', 'https://www.worldstatesmen.org/Spain.html',
        'Independent list of the kings of Castile and Spain with the regencies and the kings "in rebellion" (Henry of Trastámara 1366–1369, '
        'Alfonso 1465–1468, Joanna 1474–1479, Charles III 1703–1714, Joseph I 1808–1813, the Carlists), Aragon with Petronilla to 1164 and the '
        'regents, Majorca "1286–1298 part of Aragón", and the prime ministers from 1835.'),
    BR=('britannica_portugal_b19a', 'Encyclopaedia Britannica, "Portugal": the sections "Medieval social and economic development", "Control of the sea trade", '
        '"Constitutionalism" and "Overseas empire" (read through search extracts, S273)', 'https://www.britannica.com/place/Portugal/Constitutionalism',
        'Philip II occupied Portugal in 1580 and Terceira held out for António of Crato; the duke of Bragança crowned John IV on 15 December 1640; the '
        'constitutionalist revolution began in Porto on 24 August 1820; Peter\'s conditional abdication for Maria (May 1826); the First Republic declared on '
        '5 October 1910.'),
    BV=('bvd_corona_castilla', 'Biblioteca Virtual de Defensa (Ministerio de Defensa, Spain), authority record "Corona de Castilla" (read through a search '
        'extract, S273)', 'https://bibliotecavirtual.defensa.gob.es/BVMDefensa/es/consulta_aut/registro.do?id=348576',
        'The Crown of Castile as a historical entity begins with the last and definitive union of the kingdoms of León and Castile in 1230, when Ferdinand III, '
        'king of Castile from 1217, became king of León; Charles I king of Aragon, Majorca, Valencia, Sicily and of Castile and León 1516–1556.'),
    WC=('wiki_flags_iberia_b19a', 'English Wikipedia, "Flag of Spain", "Flag of Portugal", "Senyera", "List of Portuguese flags", "List of '
        'Spanish flags" (read through the API in the built-in browser, S273)', 'https://en.wikipedia.org/wiki/Flag_of_Spain',
        'The red-yellow naval ensign of 1785 adopted by all the armed forces in 1843; the blue-and-white flag of the constitutional monarchy '
        '(1830–1910); the four bars, the royal flag of the kings of the Crown of Aragon.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SP_ = ';'.join((W, LS, WP))            # Portugal rows
SE_ = ';'.join((W, LS, WE))            # Castile, Spain, Aragon, Majorca rows
SPB = ';'.join((W, LS, WP, BR))
SEB = ';'.join((W, LS, WE, BV))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2): a change of government type', '强制分界（Ph2）：政体变更')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ date notes: 'D.M.Y', 'M.Y', 'Y', ranges with '–', terms with '; ' (S272)
MON_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def _tok(t, fill=()):
    c = t.startswith('c'); t = t[1:] if c else t
    q = '?' in t; t = t.replace('?', '')
    parts = t.split('.')
    if fill and len(parts[-1]) < 3:
        parts = parts + list(fill[len(parts):])
    y = parts[-1]; m = parts[-2] if len(parts) >= 2 else ''; dd = parts[-3] if len(parts) >= 3 else ''
    def mon(x, zh):
        if not x:
            return ''
        if zh:
            return f'{x}月'
        return '/'.join(MON_EN[int(v) - 1] for v in x.split('/'))
    en = ' '.join(v for v in (dd, mon(m, False), y) if v)
    zh = f'{y}年' + (mon(m, True) if m else '') + (f'{dd}日' if dd else '')
    return ('c. ' if c else '') + en + ('?' if q else ''), ('约' if c else '') + zh + ('？' if q else ''), parts
def _rng(r):
    if '–' not in r:
        return _tok(r)[:2]
    a, b = r.split('–')
    be, bz, bp = _tok(b)
    ae, az, _ = _tok(a, bp)
    return f'{ae} – {be}', f'{az}—{bz}'
def D(s):
    if s in ('', None):
        return 'not listed', '未列'
    out = [_rng(t.strip()) for t in s.split(';')]
    return '; '.join(o[0] for o in out), '；'.join(o[1] for o in out)
def N(wiki, ws='=', xen='', xzh=''):
    we, wz = D(wiki)
    se, sz = (we, wz) if ws == '=' else D(ws)
    en = f'enwiki list: {we}; WorldStatesmen: {se}' + (f'. {xen}' if xen else '')
    zh = f'英文维基列表：{wz}；WorldStatesmen：{sz}' + (f'。{xzh}' if xzh else '')
    return en, zh


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-23)
def g_(x):
    return f'{float(x):g}'
for id_, en, zh, nen, nzh, cc, lat, lon, q in [
        ('place.coimbra', 'Coimbra', '科英布拉', 'Seat of the first kings of Portugal (to 1255)', '葡萄牙早期国王之驻地（至1255年）', 'PRT', '40.20277778', '-8.41388889', 'Q45412'),
        ('place.valladolid', 'Valladolid', '巴利亚多利德', 'Seat of the Castilian court (1492–1561, 1601–1606)', '卡斯蒂利亚宫廷驻地（1492—1561、1601—1606年）', 'ESP', '41.65277778', '-4.72361111', 'Q8356'),
        ('place.cadiz', 'Cádiz', '加的斯', 'Seat of the Regency and the Cortes of Cádiz (1810–1813)', '摄政会议与加的斯议会之驻地（1810—1813年）', 'ESP', '36.535', '-6.2975', 'Q15682')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=en, modern_zh=zh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
for pl, lat, lon, q, why in [('place.lisbon', '38.72527778', '-9.15', 'Q597', 'Lisbon'), ('place.rio_de_janeiro', '-22.91111111', '-43.20555556', 'Q8678', 'Rio de Janeiro'),
                             ('place.perpignan', '42.6986', '2.8956', 'Q6730', 'Perpignan')]:
    d.set_term('places', pl, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason=f'coordinates and QID from the enwiki API "{why}" (S273)')
d.set_term('places', 'place.madrid', lat='40.4168', lon='-3.7038', wikidata='Q2807', source=W,
           reason='QID from the enwiki API "Madrid"; hand point (the API gives no coordinates) at the Puerta del Sol (S273)')

d.add_term('countries', id='GIB', en='Gibraltar', zh='直布罗陀', is_current='true', note_en='British overseas territory (ISO 3166 GIB)', note_zh='英国海外领地（ISO 3166 GIB）', source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(POR, source=SPB, enwiki='Kingdom of Portugal', wikidata='Q45670', present_day_codes='PRT;BRA', founder_en='Afonso I', founder_zh='阿方索一世')
d.set_polity(CAS, source=SEB, enwiki='Crown of Castile', wikidata='Q217196', present_day_codes='ESP')
d.set_polity(ARA, source=SEB, enwiki='Crown of Aragon', wikidata='Q204920', present_day_codes='ESP;FRA;AND')
d.set_polity(MAJ, source=SE_, enwiki='Kingdom of Majorca', wikidata='Q836676', present_day_codes='ESP;FRA')

assert [(s['start'], s['end']) for s in d.spans(POR)] == [('1128', '1910')]
d.set_span(POR, 1, start_precision=X, end_precision=X, certainty=C, source=SPB,
           note_en=TAG[0] + 'The Kingdom of Portugal. Counted from the Battle of São Mamede (24 June 1128), when Afonso Henriques took the County of Portugal from his '
           'mother\'s party and ruled it on his own; he styled himself king from 1139 (Ourique), and León recognised the kingdom at Zamora (1143). The Avis '
           'dynasty was chosen by the Cortes of Coimbra within the royal house (1385, §3.2). Philip II of Spain was acclaimed King of Portugal (1580; Cortes of '
           'Tomar 1581): the Iberian Union (1580–1640) was a personal union in which Portugal kept its own laws, Cortes, council and empire (v1.15), and the '
           'Braganza restoration of 1 December 1640 is a phase. The court ruled from Rio de Janeiro (1808–1821) and the United Kingdom with Brazil (1815–1822) '
           'is a phase; the French occupations of 1807–1811 took the capital but not the state (§3.3a). Ends with the revolution of 5 October 1910. '
           'Nominal start: 1096 (the County of Portugal under Henry of Burgundy and Theresa, recorded X1071).',
           note_zh=TAG[1] + '葡萄牙王国。自圣马梅德之战（1128年6月24日）起算：是日阿方索·恩里克斯自其母一派手中夺得葡萄牙伯国而自行统治；1139年（欧里基）起称王，1143年萨莫拉条约'
           '获莱昂承认。阿维斯王朝由科英布拉议会于王室之内选立（1385年，§3.2）。西班牙腓力二世获拥立为葡萄牙国王（1580年；1581年托马尔议会）：伊比利亚联盟（1580—1640年）'
           '为共主邦联，葡萄牙保有自身法律、议会、御前会议与帝国（v1.15），1640年12月1日布拉干萨复国为一阶段。宫廷驻里约热内卢施政（1808—1821年），与巴西组成联合王国'
           '（1815—1822年）为一阶段；1807—1811年法军占领首都而未灭其国（§3.3a）。1910年10月5日革命而止。名义起始：1096年（勃艮第的亨利与特雷莎治下之葡萄牙伯国，另行记录X1071）。')

assert [(s['start'], s['end']) for s in d.spans(CAS)] == [('1230', '1873')]
d.set_span(CAS, 1, start_precision=X, end_precision=X, certainty=C, source=SEB,
           note_en=TAG[0] + 'The Crown of Castile, from the definitive union of Castile and León under Ferdinand III (Treaty of Benavente, 1230). The Trastámara '
           'accession (1369) was by a bastard of the royal house (§3.2, R2 internal). Isabella I and Ferdinand II ruled Castile and Aragon in a personal union '
           'from 1479; Charles I inherited both crowns (1516). The Monarchy of Spain was a composite monarchy: Castile, which held the Indies, kept its own laws, '
           'Cortes and councils beside the Crown of Aragon, and Sicily, Naples, Sardinia and Portugal (1580–1640) were linked to it in personal unions (v1.15, '
           'S63). Philip V of Bourbon inherited by the will of Charles II (1700): a new house by inheritance is a phase (R2). The Nueva Planta decrees (1707–1716) '
           'abolished the institutions of the Crown of Aragon and extended Castile\'s laws and councils to it: an incorporation, so Castile continues as the '
           'Kingdom of Spain (S63). After the Bayonne abdications (1808) Napoleon installed Joseph Bonaparte (recorded), but the juntas, the Supreme Central Junta '
           '(1808–1810) and the Regency with the Cortes of Cádiz (1810–1814) governed in the name of the captive Ferdinand VII and held part of Spain and the '
           'Indies: capital lost, territory held, not a gap (§3.3a). The revolution of 1868 and the election of Amadeo I (1870) stay inside (§3.4). Ends with '
           'Amadeo\'s abdication and the First Republic (11 February 1873).',
           note_zh=TAG[1] + '卡斯蒂利亚联合王国，自斐迪南三世时卡斯蒂利亚与莱昂永久合并（贝纳文特条约，1230年）起算。特拉斯塔马拉家族即位（1369年）出自王室庶子（§3.2，R2内部）。'
           '伊莎贝拉一世与斐迪南二世自1479年以共主邦联并治卡斯蒂利亚与阿拉贡；1516年查理一世兼承两王冠。西班牙君主国为复合君主国：领有西印度之卡斯蒂利亚保有自身法律、议会'
           '与御前会议，与阿拉贡联合王国并立，西西里、那不勒斯、撒丁与葡萄牙（1580—1640年）以共主邦联与之相连（v1.15，S63）。波旁家族之腓力五世依查理二世遗嘱继位'
           '（1700年）：继承所致之新王室为一阶段（R2）。新基本法令（1707—1716年）废除阿拉贡联合王国之制度，以卡斯蒂利亚之法律与御前会议施于其地：属并入，故卡斯蒂利亚'
           '延续为西班牙王国（S63）。巴约讷退位（1808年）后拿破仑立约瑟夫·波拿巴（另行记录），然诸洪他、最高中央洪他（1808—1810年）与摄政会议及加的斯议会（1810—1814年）'
           '以被囚之斐迪南七世之名施政，保有西班牙部分与西印度：失首都而保有领土，非中断（§3.3a）。1868年革命与阿马德奥一世之当选（1870年）计入其内（§3.4）。阿马德奥退位'
           '与第一共和国成立（1873年2月11日）而止。')

assert [(s['start'], s['end']) for s in d.spans(ARA)] == [('1162', '1716')]
d.set_span(ARA, 1, start_precision=X, end_precision=X, certainty=C, source=SEB,
           note_en=TAG[0] + 'The Crown of Aragon, from the death of Ramon Berenguer IV (6 August 1162), when his son Alfonso II, heir of Petronilla of Aragon, became '
           'count of Barcelona; Petronilla gave him the kingdom in 1164. The Compromise of Caspe chose Ferdinand of Antequera (1412, §3.2) after the interregnum '
           'of 1410–1412. From 1479 its kings were also kings of Castile (personal union, v1.15); its realms (Aragon, Catalonia, Valencia, Majorca) kept their own '
           'Cortes, laws and coinage and, from 1494, their own Council of Aragon. In the War of the Spanish Succession they recognised the Habsburg claimant '
           'Charles III (Valencia and Aragon 1705–1707, Catalonia to 1714, Majorca to 1715; a phase, S217 R3 a). Ends with the Nueva Planta decrees, which '
           'abolished its institutions and laws (Valencia and Aragon 1707, Catalonia 1716; the Kingdom of Majorca 1715; S63, v1.15).',
           note_zh=TAG[1] + '阿拉贡联合王国，自拉蒙·贝伦格尔四世卒（1162年8月6日）起算：其子、阿拉贡女王佩特罗尼拉之继承人阿方索二世是年为巴塞罗那伯爵；1164年佩特罗尼拉以'
           '王国授之。1410—1412年空位之后，卡斯佩协定选立安特克拉之斐迪南（1412年，§3.2）。1479年起其国王兼卡斯蒂利亚国王（共主邦联，v1.15）；诸王国（阿拉贡、加泰罗尼亚、'
           '巴伦西亚、马略卡）各保议会、法律与货币，1494年起并设阿拉贡御前会议。西班牙王位继承战争中承认哈布斯堡王位主张者卡洛斯三世（巴伦西亚与阿拉贡1705—1707年，'
           '加泰罗尼亚至1714年，马略卡至1715年；为一阶段，S217 R3 a）。新基本法令废除其制度与法律（巴伦西亚与阿拉贡1707年，加泰罗尼亚1716年；马略卡王国1715年；S63，'
           'v1.15）而止。')

assert [(s['start'], s['end']) for s in d.spans(MAJ)] == [('1276', '1286'), ('1295', '1344')]
d.set_span(MAJ, 1, start_precision=X, end_precision=X, certainty=C, source=SE_,
           note_en=TAG[0] + 'The Kingdom of Majorca: the Balearic Islands, the counties of Roussillon and Cerdanya and the lordship of Montpellier, left by James I of '
           'Aragon to his younger son James II (27 July 1276). By the Treaty of Perpignan (1279) James did homage to his brother Peter III for the kingdom, '
           'keeping his own succession, laws, coinage and army (I5; Ph2 d). Ends in this span when Alfonso III of Aragon took the islands (1285–1286), James '
           'having sided with France in the Aragonese Crusade (D1 a: a gap, after WorldStatesmen; James kept the mainland counties and Montpellier).',
           note_zh=TAG[1] + '马略卡王国：巴利阿里群岛、鲁西永与塞尔达尼亚伯国及蒙彼利埃领地，阿拉贡之海梅一世以之遗其幼子海梅二世（1276年7月27日）。依佩皮尼昂条约（1279年）'
           '海梅就王国向其兄佩德罗三世行臣礼，仍保有自身继承、法律、货币与军队（I5；Ph2 d）。海梅于阿拉贡十字军中附法国，阿拉贡之阿方索三世取其群岛（1285—1286年），'
           '本时段于此止（D1 a：依WorldStatesmen作中断；海梅保有大陆诸伯国与蒙彼利埃）。')
d.set_span(MAJ, 2, start_precision=X, end_precision=X, certainty=C, source=SE_,
           note_en='After a gap (1286–1295: Aragonese rule of the islands), the Treaty of Anagni (20 June 1295) restored the islands to James II, who renewed his '
           'homage to James II of Aragon (Treaty of Argilers, 1298; WorldStatesmen counts the restoration from 1298). Sancho and James III followed; James III '
           'refused homage to Peter IV in 1342, and Peter IV took Majorca (May 1343) and Roussillon and Cerdanya (July 1344) and annexed the kingdom to the Crown '
           '(29 March 1344). Nominal end: 1349 (James III, holding Montpellier, which he sold to France, was killed at Llucmajor trying to recover the islands; his '
           'heirs claimed the crown to 1375 and 1406).',
           note_zh='经中断（1286—1295年：阿拉贡治群岛）后，阿纳尼条约（1295年6月20日）以群岛归还海梅二世，其重向阿拉贡之海梅二世行臣礼（阿热莱斯条约，1298年；WorldStatesmen'
           '自1298年计复国）。继以桑乔与海梅三世；海梅三世1342年拒向佩德罗四世行臣礼，佩德罗四世取马略卡（1343年5月）与鲁西永、塞尔达尼亚（1344年7月），并将王国并入王冠'
           '（1344年3月29日）。名义终止：1349年（海梅三世保有蒙彼利埃，售予法国，欲复群岛而战死于柳克马约尔；其继承人主张王位至1375与1406年）。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[POR] = d.rephase(POR, [
    P(1128, 1249, 'Afonso Henriques to the conquest of the Algarve', '阿方索·恩里克斯至征服阿尔加维',
      'From São Mamede (1128): Ourique and the royal title (1139), Zamora (1143), the conquest of Santarém and Lisbon (1147), Sancho I\'s and Afonso II\'s reigns, '
      'the deposition of Sancho II, until Afonso III\'s conquest of Faro and the last towns of the Algarve (1249).',
      '自圣马梅德之战（1128年）起：欧里基之战与王号（1139年），萨莫拉条约（1143年），攻取圣塔伦与里斯本（1147年），桑乔一世与阿方索二世之治，桑乔二世被废，至阿方索三世攻取'
      '法鲁及阿尔加维最后诸城（1249年）止。'),
    P(1249, 1385, 'Afonso III to the crisis of 1383–1385', '阿方索三世至1383—1385年危机',
      'From the conquest of the Algarve (1249): the move of the court to Lisbon, Denis I\'s university and Order of Christ, the war of Afonso IV and Salado (1340), '
      'Peter I and Ferdinand I\'s wars with Castile, until the interregnum after Ferdinand\'s death and the Cortes of Coimbra (1383–1385).',
      '自征服阿尔加维（1249年）起：宫廷迁里斯本，迪尼什一世之大学与基督骑士团，阿方索四世之战与萨拉多之战（1340年），佩德罗一世与斐迪南一世对卡斯蒂利亚之战，至斐迪南卒后'
      '之空位与科英布拉议会（1383—1385年）止。'),
    P(1385, 1495, 'House of Aviz to John II', '阿维斯王朝至若昂二世',
      'From John I\'s election (1385; Ph2 b): Aljubarrota and the Treaty of Windsor, Ceuta (1415), Madeira and the Azores, Henry the Navigator, the regency of '
      'Peter of Coimbra and Alfarrobeira (1449), Afonso V\'s Castilian war (1475–1479), John II\'s royal power, the Cape (1488) and Tordesillas (1494), until '
      'Manuel I (1495).',
      '自若昂一世当选（1385年；Ph2 b）起：阿尔茹巴罗塔之战与温莎条约，休达（1415年），马德拉与亚速尔，航海者恩里克，科英布拉的佩德罗之摄政与阿尔法罗贝拉之战（1449年），'
      '阿方索五世之卡斯蒂利亚战争（1475—1479年），若昂二世之王权，好望角（1488年）与托德西利亚斯条约（1494年），至曼努埃尔一世（1495年）止。'),
    P(1495, 1580, 'Manuel I to the succession crisis', '曼努埃尔一世至王位继承危机',
      'From Manuel I\'s accession (1495): Vasco da Gama\'s voyage (1498), Brazil (1500), Goa and Malacca, the spice trade of the Casa da Índia, John III, the '
      'Inquisition (1536) and the captaincies of Brazil, Sebastian\'s death at Alcácer Quibir (1578) and Henry\'s reign, until the Spanish succession (1580).',
      '自曼努埃尔一世即位（1495年）起：达伽马之航行（1498年），巴西（1500年），果阿与马六甲，印度商馆之香料贸易，若昂三世，宗教裁判所（1536年）与巴西诸都督辖区，塞巴斯蒂昂'
      '死于三王战役（1578年）与恩里克之治，至西班牙继承（1580年）止。'),
    P(1580, 1640, 'Iberian Union', '伊比利亚联盟',
      'From Philip I\'s acclamation (1580; Ph2 b): the Cortes of Tomar\'s guarantees (1581), António of Crato\'s resistance in the Azores (to 1583), the Dutch '
      'and English attacks on the empire, the Union of Arms, until the revolution of 1 December 1640.',
      '自腓力一世受拥立（1580年；Ph2 b）起：托马尔议会之保证（1581年），克拉图的安东尼奥于亚速尔之抵抗（至1583年），荷兰与英格兰攻击帝国，武力联盟，至1640年12月1日革命止。'),
    P(1640, 1706, 'Restoration and Peter II', '复国与佩德罗二世',
      'From the Braganza restoration (1640; Ph2 b): the Restoration War and the Treaty of Lisbon (1668), the regencies of Luisa and Peter and the deposition of '
      'Afonso VI, the gold of Minas Gerais (1690s), the Methuen Treaty (1703), until John V\'s accession (1706).',
      '自布拉干萨复国（1640年；Ph2 b）起：复国战争与里斯本条约（1668年），路易莎与佩德罗之摄政及阿方索六世被废，米纳斯吉拉斯之金（1690年代），梅休因条约（1703年），'
      '至若昂五世即位（1706年）止。'),
    P(1706, 1777, 'John V and Joseph I', '若昂五世与若泽一世',
      'From John V\'s accession (1706; Ph2 a: the Cortes no longer summoned): Brazilian gold and diamonds, Mafra, Joseph I\'s minister Pombal, the earthquake of '
      '1755, the Távora affair and the expulsion of the Jesuits (1759), until Maria I\'s accession and Pombal\'s fall (1777).',
      '自若昂五世即位（1706年；Ph2 a：议会不复召集）起：巴西之金与钻石，马夫拉宫，若泽一世之大臣庞巴尔，1755年地震，塔沃拉家族事件与驱逐耶稣会（1759年），至玛丽亚一世即位'
      '与庞巴尔失势（1777年）止。'),
    P(1777, 1807, 'Maria I and the prince regent', '玛丽亚一世与摄政王子',
      'From Maria I\'s accession (1777): the Viradeira, the Academy of Sciences, the regency of Prince John (1792/1799), the War of the Oranges and the loss of '
      'Olivenza (1801), until the French invasion and the court\'s departure for Brazil (November 1807).',
      '自玛丽亚一世即位（1777年）起：“转向”，科学院，若昂王子之摄政（1792/1799年），橙子战争与失奥利文萨（1801年），至法军入侵与宫廷启程赴巴西（1807年11月）止。'),
    P(1807, 1820, 'Court in Rio de Janeiro', '宫廷驻里约热内卢',
      'From the transfer of the court to Brazil (1807; Ph3): the French invasions and the Peninsular War (1807–1811), the opening of Brazil\'s ports (1808), '
      'Beresford\'s regency in Lisbon, the United Kingdom of Portugal, Brazil and the Algarves (1815), until the liberal revolution in Porto (August 1820).',
      '自宫廷迁往巴西（1807年；Ph3）起：法军入侵与半岛战争（1807—1811年），巴西港口开放（1808年），贝雷斯福德于里斯本之摄政，葡萄牙、巴西和阿尔加维联合王国（1815年），'
      '至波尔图自由革命（1820年8月）止。'),
    P(1820, 1823, 'Liberal revolution of 1820', '1820年自由革命',
      'From the revolution in Porto (24 August 1820; Ph2 a): the Cortes and the Constitution of 1822, John VI\'s return (1821) and the independence of Brazil '
      '(1822), until the Vilafrancada (May 1823).',
      '自波尔图革命（1820年8月24日；Ph2 a）起：制宪议会与1822年宪法，若昂六世返国（1821年）与巴西独立（1822年），至维拉弗兰卡达政变（1823年5月）止。'),
    P(1823, 1826, 'From the Vilafrancada to the Charter', '自维拉弗兰卡达至宪章',
      'From the Vilafrancada (1823; Ph2 a): absolutism restored by John VI, the Abrilada (1824), the recognition of Brazil (1825), until John VI\'s death and the '
      'Constitutional Charter (1826).',
      '自维拉弗兰卡达政变（1823年；Ph2 a）起：若昂六世恢复专制，四月政变（1824年），承认巴西（1825年），至若昂六世卒与宪章（1826年）止。'),
    P(1826, 1828, 'Constitutional Charter of 1826', '1826年宪章',
      'From Peter IV\'s Charter (April 1826; Ph2 a): his abdication for Maria II, the regency of Isabel Maria and the Cortes of 1826–1827, until Miguel\'s '
      'acclamation as king (1828).',
      '自佩德罗四世之宪章（1826年4月；Ph2 a）起：其让位于玛丽亚二世，伊莎贝尔·玛丽亚之摄政与1826—1827年议会，至米格尔受拥立为王（1828年）止。'),
    P(1828, 1834, 'Miguelism and the Liberal Wars', '米格尔派与自由战争',
      'From Miguel\'s acclamation (1828; Ph2 a): the absolutist reign, the liberal regency on Terceira (1830), Peter\'s landing at Mindelo and the siege of Porto '
      '(1832–1833), until the Concession of Evoramonte (26 May 1834).',
      '自米格尔受拥立（1828年；Ph2 a）起：专制之治，特塞拉岛之自由派摄政（1830年），佩德罗于明德卢登陆与波尔图之围（1832—1833年），至埃武拉蒙特协定（1834年5月26日）止。'),
    P(1834, 1851, 'Septembrism and Cabralism', '九月派与卡布拉尔派',
      'From Evoramonte (1834; Ph2 a): the dissolution of the religious orders, the September Revolution and the Constitution of 1838, Costa Cabral\'s rule and '
      'the restored Charter (1842), Maria da Fonte and the Patuleia (1846–1847), until Saldanha\'s rising (1851).',
      '自埃武拉蒙特（1834年；Ph2 a）起：解散修会，九月革命与1838年宪法，科斯塔·卡布拉尔之治与恢复宪章（1842年），玛丽亚·达·丰特起义与帕图莱亚内战（1846—1847年），'
      '至萨尔达尼亚起事（1851年）止。'),
    P(1851, 1890, 'Regeneration', '复兴时期',
      'From the Regeneração (1 May 1851; Ph3): the Additional Act (1852), Fontes Pereira de Melo\'s railways and roads, the rotation of the Regenerator and '
      'Progressist parties, the African expeditions and the Berlin conference, until the British Ultimatum (January 1890).',
      '自复兴运动（1851年5月1日；Ph3）起：补充法（1852年），丰特斯·佩雷拉·德梅洛之铁路与道路，复兴党与进步党轮流执政，非洲远征与柏林会议，至英国最后通牒（1890年1月）止。'),
    P(1890, 1910, 'From the Ultimatum to the Republic', '自最后通牒至共和',
      'From the British Ultimatum (1890; Ph3): the republican rising in Porto (1891), the bankruptcy of 1892, the campaigns in Mozambique and Angola, João '
      'Franco\'s rule by decree, the regicide (1908) and Manuel II, until the revolution of 5 October 1910.',
      '自英国最后通牒（1890年；Ph3）起：波尔图共和起义（1891年），1892年破产，莫桑比克与安哥拉之战，若昂·佛朗哥以敕令施政，弑君案（1908年）与曼努埃尔二世，至1910年10月5日革命止。')],
    source=SPB, reason='re-phased (§1a)')

PH[CAS] = d.rephase(CAS, [
    P(1230, 1284, 'Ferdinand III and Alfonso X', '斐迪南三世与阿方索十世',
      'From the union of Castile and León (1230): the conquest of Córdoba (1236), Murcia (1243), Jaén (1246) and Seville (1248), Alfonso X\'s Siete Partidas and '
      'Castilian chancery, the Mudéjar revolt (1264–1266), until Sancho IV (1284).',
      '自卡斯蒂利亚与莱昂合并（1230年）起：攻取科尔多瓦（1236年）、穆尔西亚（1243年）、哈恩（1246年）与塞维利亚（1248年），阿方索十世之《七章法典》与卡斯蒂利亚语文书院，'
      '穆德哈尔起义（1264—1266年），至桑乔四世（1284年）止。'),
    P(1284, 1369, 'Sancho IV to Peter I', '桑乔四世至佩德罗一世',
      'From Sancho IV\'s accession (1284): the minorities of Ferdinand IV and Alfonso XI, Salado (1340) and Algeciras (1344), the Black Death, Peter I\'s reign and '
      'the civil war with Henry of Trastámara, until Montiel (1369).',
      '自桑乔四世即位（1284年）起：斐迪南四世与阿方索十一世之幼主时期，萨拉多（1340年）与阿尔赫西拉斯（1344年），黑死病，佩德罗一世之治及与特拉斯塔马拉的恩里克之内战，'
      '至蒙铁尔之战（1369年）止。'),
    P(1369, 1474, 'Trastámara Castile', '特拉斯塔马拉家族之卡斯蒂利亚',
      'From Henry II\'s victory (1369; Ph2 b): the alliance with France, Aljubarrota (1385), the Canaries (1402), the regency of Ferdinand of Antequera, John II and '
      'Álvaro de Luna, Henry IV and the civil war of his half-brother Alfonso, until Isabella I (1474).',
      '自恩里克二世获胜（1369年；Ph2 b）起：与法国结盟，阿尔茹巴罗塔之战（1385年），加那利群岛（1402年），安特克拉的斐迪南之摄政，胡安二世与阿尔瓦罗·德卢纳，恩里克四世及'
      '其异母弟阿方索之内战，至伊莎贝拉一世（1474年）止。'),
    P(1474, 1516, 'Catholic Monarchs', '天主教双王',
      'From Isabella I\'s accession (1474): the War of the Castilian Succession, the union with Aragon (1479), the Inquisition, the conquest of Granada and '
      'Columbus (1492), the expulsion of the Jews, Navarre (1512), Joanna and the regencies of Ferdinand and Cisneros, until Charles I (1516).',
      '自伊莎贝拉一世即位（1474年）起：卡斯蒂利亚王位继承战争，与阿拉贡联合（1479年），宗教裁判所，攻取格拉纳达与哥伦布（1492年），驱逐犹太人，纳瓦拉（1512年），胡安娜'
      '与斐迪南、西斯内罗斯之摄政，至查理一世（1516年）止。'),
    P(1516, 1598, 'Charles I and Philip II', '查理一世与腓力二世',
      'From Charles I\'s accession (1516; Ph2 a, b): the Comuneros (1520–1522), the conquests of Mexico and Peru, the Italian wars, Philip II\'s Madrid (1561), '
      'Lepanto (1571), Portugal (1580) and the Armada (1588), until Philip II\'s death (1598).',
      '自查理一世即位（1516年；Ph2 a、b）起：公社起义（1520—1522年），征服墨西哥与秘鲁，意大利战争，腓力二世定都马德里（1561年），勒班陀（1571年），葡萄牙（1580年）'
      '与无敌舰队（1588年），至腓力二世卒（1598年）止。'),
    P(1598, 1665, 'Philip III and Philip IV', '腓力三世与腓力四世',
      'From Philip III\'s accession (1598): Lerma, the expulsion of the Moriscos (1609–1614), Olivares and the Thirty Years\' War, the revolts of Catalonia and '
      'Portugal (1640), the Peace of the Pyrenees (1659), until Philip IV\'s death (1665).',
      '自腓力三世即位（1598年）起：莱尔马，驱逐摩里斯科人（1609—1614年），奥利瓦雷斯与三十年战争，加泰罗尼亚与葡萄牙之叛（1640年），比利牛斯和约（1659年），至腓力四世卒'
      '（1665年）止。'),
    P(1665, 1700, 'Reign of Charles II', '查理二世之治',
      'From Charles II\'s accession (1665): Mariana of Austria\'s regency, the recognition of Portugal (1668), the wars with Louis XIV, until his death without an '
      'heir (1700).',
      '自查理二世即位（1665年）起：奥地利的马里亚纳之摄政，承认葡萄牙（1668年），对路易十四之战，至其无嗣而卒（1700年）止。'),
    P(1700, 1746, 'Reign of Philip V', '腓力五世之治',
      'From Philip V\'s accession (1700; Ph2 b): the War of the Spanish Succession, the Nueva Planta (1707–1716) and Utrecht (1713), Alberoni\'s Italian wars, '
      'Louis I (1724), the Family Compacts, until Philip\'s death (1746).',
      '自腓力五世即位（1700年；Ph2 b）起：西班牙王位继承战争，新基本法令（1707—1716年）与乌得勒支和约（1713年），阿尔贝罗尼之意大利战争，路易斯一世（1724年），家族盟约，'
      '至腓力卒（1746年）止。'),
    P(1746, 1808, 'Ferdinand VI to Charles IV', '斐迪南六世至卡洛斯四世',
      'From Ferdinand VI\'s accession (1746): Ensenada\'s reforms, Charles III\'s ministers and the Esquilache riots (1766), the expulsion of the Jesuits (1767), '
      'free trade with the Indies, Charles IV and Godoy, Trafalgar (1805), until the mutiny of Aranjuez and the Bayonne abdications (1808).',
      '自斐迪南六世即位（1746年）起：恩塞纳达之改革，卡洛斯三世之大臣与埃斯基拉切暴动（1766年），驱逐耶稣会（1767年），与西印度自由贸易，卡洛斯四世与戈多伊，特拉法加'
      '（1805年），至阿兰胡埃斯兵变与巴约讷退位（1808年）止。'),
    P(1808, 1814, 'Peninsular War', '半岛战争',
      'From the Bayonne abdications and the rising of 2 May (1808; Ph2 a: the juntas govern for the captive king): Bailén, the Supreme Central Junta, the Regency '
      'and the Cortes of Cádiz with the Constitution of 1812, the wars of independence in America, until Ferdinand VII\'s return (1814).',
      '自巴约讷退位与五月二日起义（1808年；Ph2 a：诸洪他代被囚之国王施政）起：拜伦之战，最高中央洪他，摄政会议与加的斯议会及1812年宪法，美洲独立战争，至斐迪南七世归国'
      '（1814年）止。'),
    P(1814, 1820, 'Absolutist restoration', '专制复辟',
      'From Ferdinand VII\'s decree of 4 May 1814 (Ph2 a): the Constitution annulled, the liberals persecuted, the wars in America, until Riego\'s rising (1820).',
      '自斐迪南七世1814年5月4日之敕令（Ph2 a）起：废宪法，迫害自由派，美洲之战，至列戈起义（1820年）止。'),
    P(1820, 1823, 'Trienio Liberal', '自由三年',
      'From Riego\'s rising and the king\'s oath to the Constitution of 1812 (March 1820; Ph2 a): the liberal governments, the independence of Mexico and Peru '
      '(1821), the Regency of Urgell, until the French intervention restored absolutism (1823).',
      '自列戈起义与国王宣誓遵守1812年宪法（1820年3月；Ph2 a）起：自由派政府，墨西哥与秘鲁独立（1821年），乌赫尔摄政会议，至法国干涉恢复专制（1823年）止。'),
    P(1823, 1834, 'Ominous Decade', '不祥的十年',
      'From the restoration of absolutism (October 1823; Ph2 a): the loss of mainland America (Ayacucho, 1824), the Pragmatic Sanction (1830), Ferdinand VII\'s '
      'death and Maria Christina\'s regency (1833), until the Royal Statute (April 1834).',
      '自恢复专制（1823年10月；Ph2 a）起：失美洲大陆（阿亚库乔，1824年），国事诏书（1830年），斐迪南七世卒与玛丽亚·克里斯蒂娜之摄政（1833年），至王国法令（1834年4月）止。'),
    P(1834, 1843, 'Regencies and the First Carlist War', '摄政与第一次卡洛斯战争',
      'From the Royal Statute (1834; Ph2 a): the First Carlist War and the Embrace of Vergara (1839), Mendizábal\'s confiscation of church lands, the Constitution '
      'of 1837, Espartero\'s regency (1840–1843), until Isabella II was declared of age (November 1843).',
      '自王国法令（1834年；Ph2 a）起：第一次卡洛斯战争与贝尔加拉之拥（1839年），门迪萨瓦尔没收教会土地，1837年宪法，埃斯帕特罗之摄政（1840—1843年），至宣布伊莎贝拉二世成年'
      '（1843年11月）止。'),
    P(1843, 1868, 'Reign of Isabella II', '伊莎贝拉二世亲政',
      'From the declaration of Isabella II\'s majority (1843): the Moderate Decade and the Constitution of 1845, the Progressive Biennium (1854–1856), the Liberal '
      'Union, the war in Morocco (1859–1860), Santo Domingo (1861–1865), until the Glorious Revolution (September 1868).',
      '自宣布伊莎贝拉二世成年（1843年）起：温和派十年与1845年宪法，进步派两年（1854—1856年），自由联盟，摩洛哥战争（1859—1860年），圣多明各（1861—1865年），至光荣革命'
      '（1868年9月）止。'),
    P(1868, 1873, 'Democratic Sexennium', '民主六年',
      'From the Glorious Revolution (1868; Ph3): the Provisional Government, the Constitution of 1869 and Serrano\'s regency, Prim\'s murder and Amadeo I (1870), '
      'the Cuban Ten Years\' War and the Third Carlist War, until Amadeo\'s abdication and the Republic (February 1873).',
      '自光荣革命（1868年；Ph3）起：临时政府，1869年宪法与塞拉诺之摄政，普里姆遇刺与阿马德奥一世（1870年），古巴十年战争与第三次卡洛斯战争，至阿马德奥退位与共和国'
      '（1873年2月）止。',
      short=('a period of its own in historiography (Ph5): the revolution of 1868 and the elective monarchy of Amadeo, the end of the span',
             '史学上自成一期（Ph5）：1868年革命与阿马德奥之选举君主制，时段之终'))],
    source=SEB, reason='re-phased (§1a)')

PH[ARA] = d.rephase(ARA, [
    P(1162, 1276, 'Alfonso II to James I', '阿方索二世至海梅一世',
      'From the union of Aragon and Barcelona (1162): Alfonso II\'s Provence and Roussillon, Peter II\'s defeat at Muret (1213), James I\'s conquests of Majorca '
      '(1229–1231) and Valencia (1238), the Treaty of Corbeil (1258), until his death and the division of his realms (1276).',
      '自阿拉贡与巴塞罗那合一（1162年）起：阿方索二世之普罗旺斯与鲁西永，佩德罗二世败于米雷（1213年），海梅一世征服马略卡（1229—1231年）与巴伦西亚（1238年），科尔贝条约'
      '（1258年），至其卒与诸领地之分割（1276年）止。'),
    P(1276, 1336, 'Peter III to Alfonso IV', '佩德罗三世至阿方索四世',
      'From Peter III\'s accession (1276): the Sicilian Vespers (1282) and the Aragonese Crusade (1285), the Privileges of the Union (1287), the conquest of '
      'Sardinia (1323–1326), until Peter IV (1336).',
      '自佩德罗三世即位（1276年）起：西西里晚祷（1282年）与阿拉贡十字军（1285年），联盟特权（1287年），征服撒丁（1323—1326年），至佩德罗四世（1336年）止。'),
    P(1336, 1412, 'Peter IV to the Compromise of Caspe', '佩德罗四世至卡斯佩协定',
      'From Peter IV\'s accession (1336): the annexation of Majorca (1344), the War of the Union (1347–1348), the Black Death, the War of the Two Peters (1356–1369), '
      'the duchies of Athens and Neopatras, John I and Martin, the end of the house of Barcelona (1410) and the interregnum, until Caspe (1412).',
      '自佩德罗四世即位（1336年）起：吞并马略卡（1344年），联盟战争（1347—1348年），黑死病，两佩德罗战争（1356—1369年），雅典与新帕特拉公国，胡安一世与马丁，巴塞罗那家族之终'
      '（1410年）与空位，至卡斯佩（1412年）止。'),
    P(1412, 1479, 'Trastámara Aragon', '特拉斯塔马拉家族之阿拉贡',
      'From Ferdinand I\'s election at Caspe (1412; Ph2 b): Alfonso V\'s conquest of Naples (1442), John II and the Catalan Civil War (1462–1472) with its rival '
      'kings, until Ferdinand II\'s accession and the union with Castile (1479).',
      '自斐迪南一世于卡斯佩当选（1412年；Ph2 b）起：阿方索五世征服那不勒斯（1442年），胡安二世与加泰罗尼亚内战（1462—1472年）及其对立国王，至斐迪南二世即位与卡斯蒂利亚'
      '联合（1479年）止。'),
    P(1479, 1516, 'Reign of Ferdinand II', '斐迪南二世之治',
      'From Ferdinand II\'s accession (1479; the union with Castile): the Inquisition, the Sentence of Guadalupe (1486), the Council of Aragon (1494), the Italian '
      'wars and Naples (1504), Navarre (1512), until his death (1516).',
      '自斐迪南二世即位（1479年；与卡斯蒂利亚联合）起：宗教裁判所，瓜达卢佩判决（1486年），阿拉贡御前会议（1494年），意大利战争与那不勒斯（1504年），纳瓦拉（1512年），至其卒'
      '（1516年）止。'),
    P(1516, 1640, 'Habsburg Crown of Aragon', '哈布斯堡家族之阿拉贡王冠',
      'From Charles I\'s accession (1516; Ph2 b): the revolt of the Brotherhoods (1519–1523), the viceroys, the alterations of Aragon (1591), the expulsion of the '
      'Moriscos (1609–1614), the Union of Arms, until the Reapers\' War (1640).',
      '自查理一世即位（1516年；Ph2 b）起：兄弟会起义（1519—1523年），诸总督，阿拉贡骚乱（1591年），驱逐摩里斯科人（1609—1614年），武力联盟，至收割者战争（1640年）止。'),
    P(1640, 1700, 'Reapers\' War to the end of the Habsburgs', '收割者战争至哈布斯堡家族之终',
      'From the Reapers\' War (1640; Ph3: a civil war and foreign occupation): Catalonia under France (1641–1652), the Peace of the Pyrenees and the loss of '
      'Roussillon (1659), until Charles II\'s death (1700).',
      '自收割者战争（1640年；Ph3：内战与外国占领）起：法国治下之加泰罗尼亚（1641—1652年），比利牛斯和约与失鲁西永（1659年），至查理二世卒（1700年）止。'),
    P(1700, 1705, 'Philip IV of Aragon', '阿拉贡之腓力四世',
      'From Philip of Bourbon\'s accession (1700; Ph2 b): the Cortes of Barcelona (1701–1702), the war of the Grand Alliance, until the Pact of Genoa and the '
      'landing of Archduke Charles at Barcelona (1705).',
      '自波旁的腓力即位（1700年；Ph2 b）起：巴塞罗那议会（1701—1702年），大同盟战争，至热那亚协定与卡洛斯大公于巴塞罗那登陆（1705年）止。',
      short=('a mandatory boundary (Ph2 b: the house of Bourbon) before the rival government of 1705 (D3 a)', '强制分界（Ph2 b：波旁家族）在1705年对立政府之前（D3 a）')),
    P(1705, 1716, 'Archduke Charles and the Nueva Planta', '卡洛斯大公与新基本法令',
      'From the siege of Barcelona (1705; Ph3: a rival king of the monarchy recognised in the realms, D3 a): Charles III in Valencia and Aragon to Almansa (1707), '
      'the Nueva Planta of Valencia and Aragon (1707), the siege of Barcelona (1713–1714), until the Nueva Planta of Majorca (1715) and Catalonia (1716).',
      '自巴塞罗那之围（1705年；Ph3：各王国承认君主国之对立国王，D3 a）起：卡洛斯三世据巴伦西亚与阿拉贡至阿尔曼萨之战（1707年），巴伦西亚与阿拉贡之新基本法令（1707年），'
      '巴塞罗那之围（1713—1714年），至马略卡（1715年）与加泰罗尼亚（1716年）之新基本法令止。')],
    source=SEB, reason='re-phased (§1a)')

PH[MAJ] = d.rephase(MAJ, [
    P(1276, 1279, 'James II before Perpignan', '佩皮尼昂条约前之海梅二世',
      'From James I\'s death (1276): James II king of Majorca, count of Roussillon and Cerdanya and lord of Montpellier, until he did homage to Peter III (1279).',
      '自海梅一世卒（1276年）起：海梅二世为马略卡国王、鲁西永与塞尔达尼亚伯爵及蒙彼利埃领主，至其向佩德罗三世行臣礼（1279年）止。',
      short=('a mandatory boundary (Ph2 d): the vassalage of 1279', '强制分界（Ph2 d）：1279年之藩属')),
    P(1279, 1286, 'Vassal of Aragon to the conquest', '为阿拉贡封臣至被征服',
      'From the Treaty of Perpignan (1279; Ph2 d): the alliance with France in the Aragonese Crusade, Peter III\'s seizure of Perpignan (1285), until Alfonso III\'s '
      'conquest of the islands (1285–1286).',
      '自佩皮尼昂条约（1279年；Ph2 d）起：阿拉贡十字军中与法国结盟，佩德罗三世夺佩皮尼昂（1285年），至阿方索三世征服群岛（1285—1286年）止。',
      short=('the end of the span (D1 a)', '时段之终（D1 a）')),
    P(1295, 1324, 'James II restored and Sancho', '海梅二世复位与桑乔',
      'After the gap, from the Treaty of Anagni (1295; Ph2 c): the renewed homage (1298), the Bellver castle and the palaces of Palma and Perpignan, the consulates in '
      'North Africa, Sancho\'s reign, until his death (1324).',
      '中断之后，自阿纳尼条约（1295年；Ph2 c）起：重行臣礼（1298年），贝尔维尔城堡与帕尔马、佩皮尼昂之王宫，北非诸领事馆，桑乔之治，至其卒（1324年）止。'),
    P(1324, 1344, 'Reign of James III', '海梅三世之治',
      'From James III\'s accession (1324): his uncle Philip\'s regency (to 1329), the Leges palatinae (1337), the war with Genoa, his refusal of homage (1342), until '
      'Peter IV\'s conquest (1343–1344).',
      '自海梅三世即位（1324年）起：其叔腓力之摄政（至1329年），《宫廷法典》（1337年），与热那亚之战，其拒行臣礼（1342年），至佩德罗四世征服（1343—1344年）止。')],
    source=SE_, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def find(pid_, name, s, role=None):
    rs = [r for r in d.t['rulers'] if r['polity_id'] == pid_ and r['name_en'] == name and r['start'] == str(s) and (role is None or r['role'] == role)]
    assert len(rs) == 1, (pid_, name, s, role, len(rs))
    return rs[0]
def chk(pid_, name, old, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, role=None, **f):
    global N_SET
    r = find(pid_, name, old, role)
    nen, nzh = N(wiki, ws, xen, xzh)
    if src is None:
        src = SP_ if pid_ == POR else SE_
        if ws == '':
            src = ';'.join((W, LS))
    d.set_ruler(r['ruler_id'], source=src, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=f.pop('is_acting', F), certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F):
    global N_ADD
    nen, nzh = N(wiki, ws, xen, xzh)
    if src is None:
        src = SP_ if pid_ == POR else SE_
        if ws == '':
            src = ';'.join((W, LS))
        if wiki == '':
            src = ';'.join((W, WP if pid_ == POR else WE))
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh)
    N_ADD += 1

# --- Portugal: 37 legacy monarch rows (enwiki "List of Portuguese monarchs"; WorldStatesmen "Portugal")
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Afonso I', 1128, 1139, 1185, '25.7.1139–6.12.1185', '27.7.1139–6.12.1185', 'King from Ourique (1139); his rule from São Mamede (1128) as prince is a separate row',
         '欧里基之战（1139年）后称王；其自圣马梅德之战（1128年）以亲王身份之统治另列一行', {}),
        ('Sancho I', 1185, 1185, 1211, '6.12.1185–26.3.1211', '=', '', '', {}),
        ('Afonso II', 1211, 1211, 1223, '26.3.1211–25.3.1223', '=', '', '', {}),
        ('Sancho II', 1223, 1223, 1248, '25.3.1223–4.12.1247', '25.3.1223–4.1.1248', 'Declared deposed by Innocent IV (1245, 1246); died at Toledo on 4 January 1248',
         '为英诺森四世宣布废黜（1245、1246年）；1248年1月4日卒于托莱多', {}),
        ('Afonso III', 1248, 1248, 1279, '4.1.1248–16.2.1279', '=', 'Regent from 1245, a separate row', '1245年起摄政，另列一行', {}),
        ('Denis I', 1279, 1279, 1325, '16.2.1279–7.1.1325', '=', '', '', {}),
        ('Afonso IV', 1325, 1325, 1357, '7.1.1325–28.5.1357', '=', '', '', {}),
        ('Peter I', 1357, 1357, 1367, '28.5.1357–18.1.1367', '=', 'Co-ruler from 5 August 1355 (WorldStatesmen)', '1355年8月5日起共治（WorldStatesmen）', {}),
        ('Ferdinand I', 1367, 1367, 1383, '18.1.1367–22.10.1383', '=', 'His death opened the interregnum of 1383–1385', '其卒开启1383—1385年之空位', {}),
        ('John I', 1385, 1385, 1433, '6.4.1385–14.8.1433', '=', 'Elected by the Cortes of Coimbra; regent from December 1383, a separate row',
         '由科英布拉议会选立；1383年12月起摄政，另列一行', {}),
        ('Edward I', 1433, 1433, 1438, '14.8.1433–9.9.1438', '=', '', '', {}),
        ('Afonso V', 1438, 1438, 1481, '13.9.1438–11.11.1477; 15.11.1477–28.8.1481', '9.9.1438–28.8.1481', 'His abdication for his son John in November 1477 lasted four days',
         '1477年11月让位于其子若昂，仅四日', {}),
        ('John II', 1481, 1481, 1495, '28.8.1481–25.10.1495', '=', '', '', {}),
        ('Manuel I', 1495, 1495, 1521, '25.10.1495–13.12.1521', '=', '', '', {}),
        ('John III', 1521, 1521, 1557, '13.12.1521–11.6.1557', '=', '', '', {}),
        ('Sebastian I', 1557, 1557, 1578, '11.6.1557–4.8.1578', '=', 'Killed at Alcácer Quibir', '战死于三王战役', {}),
        ('Henry I', 1578, 1578, 1580, '4.8.1578–31.1.1580', '24.8.1578–31.1.1580', 'The governors of the kingdom ruled from his death until Philip I (1580)',
         '其卒后至腓力一世（1580年）由王国总督理政', {}),
        ('Philip I', 1581, 1580, 1598, '17.4.1581–13.9.1598', '17.7.1580–13.9.1598', 'Philip II of Spain; recognised in 1580, acclaimed by the Cortes of Tomar (April 1581)',
         '西班牙腓力二世；1580年获承认，1581年4月托马尔议会拥立', {}),
        ('Philip II', 1598, 1598, 1621, '13.9.1598–31.3.1621', '=', 'Philip III of Spain', '西班牙腓力三世', {}),
        ('Philip III', 1621, 1621, 1640, '31.3.1621–1.12.1640', '=', 'Philip IV of Spain; deposed in Portugal by the revolution of 1 December 1640',
         '西班牙腓力四世；为1640年12月1日革命所废', {}),
        ('John IV', 1640, 1640, 1656, '1.12.1640–6.11.1656', '15.12.1640–6.11.1656', 'Acclaimed on 1 December, crowned on 15 December 1640', '12月1日受拥立，1640年12月15日加冕', {}),
        ('Afonso VI', 1656, 1656, 1683, '6.11.1656–12.9.1683', '=', 'Deposed by his brother Peter (1667–1668), who ruled as regent; king in name until his death',
         '为其弟佩德罗所废（1667—1668年），佩德罗摄政；至其卒仍为名义国王', {}),
        ('Peter II', 1683, 1683, 1706, '12.9.1683–9.12.1706', '=', 'Regent from 1667, a separate row', '1667年起摄政，另列一行', {}),
        ('John V', 1706, 1706, 1750, '9.12.1706–31.7.1750', '=', '', '', {}),
        ('Joseph I', 1750, 1750, 1777, '31.7.1750–24.2.1777', '=', '', '', {}),
        ('Peter III', 1777, 1777, 1786, '24.2.1777–25.5.1786', '=', 'King jure uxoris beside Maria I', '依妻之权与玛丽亚一世并为国王', {}),
        ('Maria I', 1777, 1777, 1816, '24.2.1777–20.3.1816', '=', 'Insane from 1792; her son John governed as regent, a separate row', '1792年起精神失常；其子若昂摄政，另列一行', {}),
        ('John VI', 1816, 1816, 1826, '20.3.1816–10.3.1826', '=', 'Ruled from Rio de Janeiro until July 1821', '至1821年7月于里约热内卢施政', {}),
        ('Peter IV', 1826, 1826, 1826, '10.3.1826–2.5.1826', '=', 'Emperor Peter I of Brazil; granted the Charter and abdicated for his daughter',
         '巴西皇帝佩德罗一世；颁宪章后让位于其女', {}),
        ('Maria II', 1826, 1826, 1828, '2.5.1826–23.6.1828', '2.5.1826–7.7.1828', 'Deposed when Miguel was acclaimed king', '米格尔受拥立为王时被废', {}),
        ('Miguel I', 1828, 1828, 1834, '26.2.1828–6.5.1834', '7.7.1828–26.5.1834', 'Regent from 26 February 1828, acclaimed king by the Cortes (June–July 1828); gave up the crown at Evoramonte',
         '1828年2月26日起摄政，6—7月为议会拥立为王；于埃武拉蒙特弃王位', {}),
        ('Maria II', 1834, 1834, 1853, '26.5.1834–15.11.1853', '=', '', '', {}),
        ('Ferdinand II', 1837, 1837, 1853, '16.9.1837–15.11.1853', '=', 'King jure uxoris after the birth of an heir', '嗣子诞生后依妻之权为国王', {}),
        ('Peter V', 1853, 1853, 1861, '15.11.1853–11.11.1861', '=', '', '', {}),
        ('Louis I', 1861, 1861, 1889, '11.11.1861–19.10.1889', '=', '', '', {}),
        ('Carlos I', 1889, 1889, 1908, '19.10.1889–1.2.1908', '=', 'Killed in the Lisbon regicide', '于里斯本弑君案中遇害', {}),
        ('Manuel II', 1908, 1908, 1910, '1.2.1908–5.10.1910', '=', 'Deposed by the revolution of 5 October 1910', '为1910年10月5日革命所废', {})]:
    chk(POR, name, old, s, e, wiki, ws, xe, xz, **kw)

# --- Portugal: the prince, regents and rival claimants (List of regents; WorldStatesmen)
for role, title, en, zh, s, e, wiki, ws, xe, xz, cert in [
        (MON, PRN, 'Afonso Henriques', '阿方索·恩里克斯', 1128, 1139, '', '24.6.1128–27.7.1139', 'Ruler of Portugal from São Mamede, styled princeps from about 1137; king from 1139 (Afonso I)',
         '自圣马梅德之战起统治葡萄牙，约1137年起称亲王；1139年起为国王（阿方索一世）', C),
        (REG, RGT, 'Afonso, Count of Boulogne', '布洛涅伯爵阿方索', 1245, 1248, '1245–1248', '21.9.1245–4.1.1248', '"Regent and Defender of the Kingdom" after Innocent IV deposed Sancho II',
         '英诺森四世废桑乔二世后称“王国摄政与守护者”', C),
        (REG, QRGT, 'Leonor Teles', '莱昂诺尔·特莱斯', 1383, 1384, '1383', '22.10.1383–13.1.1384', 'Regent for her daughter Beatrice', '为其女贝亚特丽斯摄政', C),
        (RIV, QUEEN, 'Beatrice', '贝亚特丽斯', 1383, 1385, '1383–1385', '22.10.1383–6.4.1385', 'Daughter of Ferdinand I, wife of John I of Castile; her claim was rejected by the Cortes of Coimbra',
         '斐迪南一世之女，卡斯蒂利亚胡安一世之妻；其继位主张为科英布拉议会所拒', DI),
        (RIV, KING, 'John I of Castile', '卡斯蒂利亚的胡安一世', 1384, 1385, '', '13.1.1384–14.8.1385', 'King of Castile, claimant in his wife Beatrice\'s right; defeated at Aljubarrota',
         '卡斯蒂利亚国王，以其妻贝亚特丽斯之权主张王位；败于阿尔茹巴罗塔', C),
        (REG, RGT, 'John, Master of Aviz', '阿维斯大团长若昂', 1383, 1385, '1384–1385', '16.12.1383–6.4.1385', '"Regent and Defender of the Kingdom" in the interregnum; king as John I from 1385',
         '空位期间之“王国摄政与守护者”；1385年起为国王若昂一世', C),
        (REG, QRGT, 'Eleanor of Aragon', '阿拉贡的莱昂诺尔', 1438, 1439, '1438–1439', '10.9.1438–31.10.1440', 'Regent for her son Afonso V until the Cortes gave the regency to Peter of Coimbra',
         '为其子阿方索五世摄政，至议会改授科英布拉的佩德罗', C),
        (REG, RGT, 'Peter, Duke of Coimbra', '科英布拉公爵佩德罗', 1439, 1448, '1439–1448', '9.9.1438–11.7.1448', 'Regent for his nephew Afonso V; killed at Alfarrobeira (1449)',
         '为其侄阿方索五世摄政；1449年战死于阿尔法罗贝拉', C),
        (REG, QRGT, 'Catherine of Austria', '奥地利的卡塔琳娜', 1557, 1562, '1557–1562', '11.6.1557–12.12.1562', 'Regent for her grandson Sebastian', '为其孙塞巴斯蒂昂摄政', C),
        (REG, RGT, 'Henry, Cardinal', '枢机主教恩里克', 1562, 1568, '1562–1568', '11.6.1557–20.1.1568', 'Regent for his grandnephew Sebastian (jointly from 1557 in WorldStatesmen); king as Henry I from 1578',
         '为其侄孙塞巴斯蒂昂摄政（WorldStatesmen作1557年起共同摄政）；1578年起为国王恩里克一世', C),
        (RIV, KING, 'António, Prior of Crato', '克拉图修道院长安东尼奥', 1580, 1583, '24.7.1580–25.8.1583', '19.6.1580–11.8.1583', 'Acclaimed at Santarém; defeated at Alcântara (1580), held out in the Azores to 1583',
         '于圣塔伦受拥立；1580年败于阿尔坎塔拉，据亚速尔至1583年', C),
        (REG, QRGT, 'Luisa de Guzmán', '路易莎·德古斯曼', 1656, 1662, '1656–1662', '6.11.1656–23.6.1662', 'Regent for her son Afonso VI', '为其子阿方索六世摄政', C),
        (REG, RGT, 'Peter, Prince Regent', '摄政王子佩德罗', 1667, 1683, '1668–1683', '23.11.1667–12.9.1683', 'Ruled for his deposed brother Afonso VI; king as Peter II from 1683',
         '为被废之兄阿方索六世摄政；1683年起为国王佩德罗二世', C),
        (REG, QRGT, 'Mariana Victoria of Spain', '西班牙的马里亚纳·维多利亚', 1776, 1777, '', '29.11.1776–24.2.1777', 'Regent in Joseph I\'s last illness', '若泽一世病笃时摄政', C),
        (REG, RGT, 'John, Prince Regent', '摄政王子若昂', 1799, 1816, '1792–1816', '15.7.1799–20.3.1816', 'Governed for his insane mother from 1792, regent in form from 15 July 1799; king as John VI from 1816',
         '1792年起代其精神失常之母理政，1799年7月15日正式摄政；1816年起为国王若昂六世', C),
        (REG, RGT, 'Isabel Maria of Braganza', '布拉干萨的伊莎贝尔·玛丽亚', 1826, 1828, '1826–1828', '10.3.1826–26.2.1828', 'President of the Council of Regency', '摄政会议主席', C),
        (RIV, QUEEN, 'Maria II', '玛丽亚二世', 1830, 1834, '', '15.3.1830–26.5.1834', 'Queen for the liberals against Miguel I, with the Regency on Terceira from March 1830',
         '自由派所奉之女王，与米格尔一世对立，1830年3月起有特塞拉岛摄政会议', C),
        (REG, RGT, 'Peter, Duke of Braganza', '布拉干萨公爵佩德罗', 1831, 1834, '1831–1834', '15.3.1830–20.9.1834', 'The former Peter IV, regent for his daughter Maria II in the Azores and, after Evoramonte, in Lisbon',
         '前国王佩德罗四世，于亚速尔并于埃武拉蒙特后在里斯本为其女玛丽亚二世摄政', C),
        (REG, RGT, 'Ferdinand II', '费尔南多二世', 1853, 1855, '1853–1855', '19.12.1853–16.9.1855', 'Regent for his son Peter V', '为其子佩德罗五世摄政', C)]:
    add(POR, role, title, en, zh, s, e, wiki, ws, xe, xz, cert=cert)

# --- Portugal: heads of government 1834–1910 (D5 a; enwiki "List of prime ministers of Portugal", WorldStatesmen; terms under a month left out, A.3)
PMS_PT = [
    ('Duke of Palmela', '帕尔梅拉公爵', '24.9.1834–4.5.1835'), ('Duke of Saldanha', '萨尔达尼亚公爵', '27.5.1835–18.11.1835'),
    ('José Jorge Loureiro', '若泽·若热·洛雷罗', '18.11.1835–20.4.1836'), ('Duke of Terceira', '特塞拉公爵', '20.4.1836–10.9.1836'),
    ('Count of Lumiares', '卢米亚雷斯伯爵', '10.9.1836–4.11.1836'), ('Marquis of Sá da Bandeira', '萨达班代拉侯爵', '5.11.1836–1.6.1837'),
    ('António Dias de Oliveira', '安东尼奥·迪亚斯·德奥利韦拉', '1.6.1837–2.8.1837'), ('Marquis of Sá da Bandeira', '萨达班代拉侯爵', '2.8.1837–18.4.1839'),
    ('Baron of Ribeira de Sabrosa', '里贝拉德萨布罗萨男爵', '18.4.1839–26.11.1839'), ('Count of Bonfim', '邦芬伯爵', '26.11.1839–9.6.1841'),
    ('Joaquim António de Aguiar', '若阿金·安东尼奥·德阿吉亚尔', '9.6.1841–7.2.1842'), ('Duke of Terceira', '特塞拉公爵', '9.2.1842–20.5.1846'),
    ('Duke of Palmela', '帕尔梅拉公爵', '20.5.1846–6.10.1846'), ('Duke of Saldanha', '萨尔达尼亚公爵', '6.10.1846–18.6.1849'),
    ('António Bernardo da Costa Cabral', '安东尼奥·贝尔纳多·达科斯塔·卡布拉尔', '18.6.1849–26.4.1851'), ('Duke of Saldanha', '萨尔达尼亚公爵', '1.5.1851–6.6.1856'),
    ('Duke of Loulé', '洛莱公爵', '6.6.1856–16.3.1859'), ('Duke of Terceira', '特塞拉公爵', '16.3.1859–1.5.1860'),
    ('Joaquim António de Aguiar', '若阿金·安东尼奥·德阿吉亚尔', '1.5.1860–4.7.1860'), ('Duke of Loulé', '洛莱公爵', '4.7.1860–17.4.1865'),
    ('Marquis of Sá da Bandeira', '萨达班代拉侯爵', '17.4.1865–4.9.1865'), ('Joaquim António de Aguiar', '若阿金·安东尼奥·德阿吉亚尔', '4.9.1865–4.1.1868'),
    ('Duke of Ávila and Bolama', '阿维拉与博拉马公爵', '4.1.1868–22.7.1868'), ('Marquis of Sá da Bandeira', '萨达班代拉侯爵', '22.7.1868–11.8.1869'),
    ('Duke of Loulé', '洛莱公爵', '11.8.1869–19.5.1870'), ('Duke of Saldanha', '萨尔达尼亚公爵', '19.5.1870–29.8.1870'),
    ('Marquis of Sá da Bandeira', '萨达班代拉侯爵', '29.8.1870–29.10.1870'), ('Duke of Ávila and Bolama', '阿维拉与博拉马公爵', '29.10.1870–13.9.1871'),
    ('António Maria de Fontes Pereira de Melo', '安东尼奥·玛丽亚·德丰特斯·佩雷拉·德梅洛', '13.9.1871–6.3.1877'), ('Duke of Ávila and Bolama', '阿维拉与博拉马公爵', '6.3.1877–26.1.1878'),
    ('António Maria de Fontes Pereira de Melo', '安东尼奥·玛丽亚·德丰特斯·佩雷拉·德梅洛', '26.1.1878–29.5.1879'), ('Anselmo José Braamcamp', '安塞尔莫·若泽·布拉安坎普', '29.5.1879–23.3.1881'),
    ('António Rodrigues Sampaio', '安东尼奥·罗德里格斯·桑帕约', '23.3.1881–14.11.1881'), ('António Maria de Fontes Pereira de Melo', '安东尼奥·玛丽亚·德丰特斯·佩雷拉·德梅洛', '14.11.1881–16.2.1886'),
    ('José Luciano de Castro', '若泽·卢西亚诺·德卡斯特罗', '16.2.1886–14.1.1890'), ('António de Serpa Pimentel', '安东尼奥·德塞尔帕·皮门特尔', '14.1.1890–11.10.1890'),
    ('João Crisóstomo de Abreu e Sousa', '若昂·克里索斯托莫·德阿布雷乌-索萨', '11.10.1890–18.1.1892'), ('José Dias Ferreira', '若泽·迪亚斯·费雷拉', '18.1.1892–22.2.1893'),
    ('Ernesto Hintze Ribeiro', '恩内斯托·欣策·里贝罗', '22.2.1893–5.2.1897'), ('José Luciano de Castro', '若泽·卢西亚诺·德卡斯特罗', '5.2.1897–26.7.1900'),
    ('Ernesto Hintze Ribeiro', '恩内斯托·欣策·里贝罗', '26.7.1900–20.10.1904'), ('José Luciano de Castro', '若泽·卢西亚诺·德卡斯特罗', '20.10.1904–19.3.1906'),
    ('Ernesto Hintze Ribeiro', '恩内斯托·欣策·里贝罗', '19.3.1906–19.5.1906'), ('João Franco', '若昂·佛朗哥', '19.5.1906–4.2.1908'),
    ('Francisco Joaquim Ferreira do Amaral', '弗朗西斯科·若阿金·费雷拉·多阿马拉尔', '4.2.1908–26.12.1908'), ('Artur de Campos Henriques', '阿图尔·德坎波斯·恩里克斯', '26.12.1908–11.4.1909'),
    ('Sebastião Teles', '塞巴斯蒂昂·特莱斯', '11.4.1909–14.5.1909'), ('Venceslau de Lima', '文塞斯劳·德利马', '14.5.1909–22.12.1909'),
    ('Francisco da Veiga Beirão', '弗朗西斯科·达韦加·贝朗', '22.12.1909–26.6.1910'), ('António Teixeira de Sousa', '安东尼奥·特谢拉·德索萨', '26.6.1910–5.10.1910')]
for en, zh, dt in PMS_PT:
    a_, b_ = dt.split('–')
    add(POR, HOG, PM, en, zh, int(a_.split('.')[-1]), int(b_.split('.')[-1]), dt, '=', 'President of the Council of Ministers; WorldStatesmen gives the same years',
        '内阁会议主席；WorldStatesmen年份相同')
assert len(PMS_PT) == 50

# --- Castile and Spain: 29 legacy monarch rows (enwiki "List of Castilian monarchs", "List of heads of state of Spain"; WorldStatesmen "Spain")
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Ferdinand III', 1230, 1230, 1252, '30.8.1217–30.5.1252', '31.8.1217–30.5.1252', 'King of Castile from 1217 and of León from 1230; clipped to the span (A.7)',
         '1217年起为卡斯蒂利亚国王，1230年起兼莱昂国王；依时段截取（A.7）', {}),
        ('Alfonso X', 1252, 1252, 1284, '30.5.1252–4.4.1284', '=', 'His son Sancho took power against him in 1282', '其子桑乔1282年起与之争权', {}),
        ('Sancho IV', 1284, 1284, 1295, '4.4.1284–25.4.1295', '=', '', '', {}),
        ('Ferdinand IV', 1295, 1295, 1312, '25.4.1295–7.9.1312', '=', 'Under regents until 1301', '至1301年由摄政辅政', {}),
        ('Alfonso XI', 1312, 1312, 1350, '7.9.1312–26.3.1350', '=', 'Under regents until 1325', '至1325年由摄政辅政', {}),
        ('Peter', 1350, 1350, 1369, '26.3.1350–23.3.1369', '=', 'Killed at Montiel by his half-brother Henry', '于蒙铁尔为其异母兄恩里克所杀', {}),
        ('Henry II', 1369, 1369, 1379, '23.3.1369–29.5.1379', '=', 'Proclaimed king in 1366; that claim is a separate row', '1366年称王；其主张另列一行', {}),
        ('John I', 1379, 1379, 1390, '29.5.1379–9.10.1390', '=', '', '', {}),
        ('Henry III', 1390, 1390, 1406, '9.10.1390–25.12.1406', '=', '', '', {}),
        ('John II', 1406, 1406, 1454, '25.12.1406–21.7.1454', '=', '', '', {}),
        ('Henry IV', 1454, 1454, 1474, '21.7.1454–11.12.1474', '=', '', '', {}),
        ('Isabella I', 1474, 1474, 1504, '11.12.1474–26.11.1504', '=', '', '', {}),
        ('Ferdinand V', 1475, 1475, 1504, '15.1.1475–26.11.1504', '11.12.1474–26.11.1504', 'Co-monarch by the Concord of Segovia; Ferdinand II of Aragon; regent of Castile 1504–1506 and 1507–1516 (separate rows)',
         '依塞哥维亚协定为共治君主；即阿拉贡之斐迪南二世；1504—1506与1507—1516年为卡斯蒂利亚摄政（另列）', {}),
        ('Philip I', 1504, 1506, 1506, '27.6.1506–25.9.1506', '12.7.1506–25.9.1506', 'King jure uxoris from his arrival in Castile', '自抵卡斯蒂利亚起依妻之权为国王', {}),
        ('Joanna I', 1504, 1504, 1555, '26.11.1504–12.4.1555', '=', 'Held unable to rule; regents governed for her and from 1516 her son Charles', '被视为不能理政；由摄政代治，1516年起由其子查理', {}),
        ('Charles I', 1516, 1516, 1556, '14.3.1516–16.1.1556', '23.1.1516–16.1.1556', 'Proclaimed co-monarch with his mother; Emperor Charles V', '与其母并称君主；即皇帝查理五世', {}),
        ('Philip II', 1556, 1556, 1598, '16.1.1556–13.9.1598', '=', '', '', {}),
        ('Philip III', 1598, 1598, 1621, '13.9.1598–31.3.1621', '=', '', '', {}),
        ('Philip IV', 1621, 1621, 1665, '31.3.1621–17.9.1665', '=', '', '', {}),
        ('Charles II', 1665, 1665, 1700, '17.9.1665–1.11.1700', '=', '', '', {}),
        ('Philip V', 1700, 1700, 1724, '16.11.1700–14.1.1724', '1.11.1700–15.1.1724', 'A Junta of Government ruled until his arrival (February 1701); abdicated for his son Louis',
         '其抵达（1701年2月）前由政务洪他理政；让位于其子路易斯', {}),
        ('Louis I', 1724, 1724, 1724, '14.1.1724–31.8.1724', '15.1.1724–31.8.1724', '', '', {}),
        ('Philip V', 1724, 1724, 1746, '6.9.1724–9.7.1746', '=', 'Resumed the throne after Louis I\'s death', '路易斯一世卒后复位', {}),
        ('Ferdinand VI', 1746, 1746, 1759, '9.7.1746–10.8.1759', '=', '', '', {}),
        ('Charles III', 1759, 1759, 1788, '10.8.1759–14.12.1788', '17.10.1759–14.12.1788', 'King of Naples until he came to Spain (October 1759)', '至1759年10月抵西班牙前为那不勒斯国王', {}),
        ('Charles IV', 1788, 1788, 1808, '14.12.1788–19.3.1808', '=', 'Abdicated after the mutiny of Aranjuez', '阿兰胡埃斯兵变后退位', {}),
        ('Ferdinand VII', 1808, 1808, 1833, '19.3.1808–6.5.1808; 11.12.1813–29.9.1833', '=', 'A captive at Valençay (1808–1813), in whose name the juntas, the Regency and the Cortes governed (§3.3a); one row across the captivity',
         '囚于瓦朗赛（1808—1813年），诸洪他、摄政会议与议会以其名施政（§3.3a）；囚禁期间合为一行', {}),
        ('Isabella II', 1843, 1833, 1868, '29.9.1833–30.9.1868', '=', 'Queen from her father\'s death under her mother\'s and Espartero\'s regencies; declared of age 8 November 1843',
         '自其父卒为女王，先后由其母与埃斯帕特罗摄政；1843年11月8日宣布成年', {}),
        ('Amadeo I', 1871, 1870, 1873, '4.12.1870–11.2.1873', '2.1.1871–11.2.1873', 'Elected by the Cortes (16 November 1870), accepted on 4 December and entered Madrid on 2 January 1871; abdicated',
         '为议会选立（1870年11月16日），12月4日接受，1871年1月2日入马德里；退位', {})]:
    chk(CAS, name, old, s, e, wiki, ws, xe, xz, role=MON, **kw)
for name, old, s, e, wiki, ws, xe, xz in [
        ('Maria Christina', 1833, 1833, 1840, '1833–1840', '29.9.1833–12.10.1840', 'Regent for her daughter Isabella II; resigned and went into exile', '为其女伊莎贝拉二世摄政；辞职出亡'),
        ('Baldomero Espartero', 1840, 1840, 1843, '1840–1843', '12.10.1840–23.7.1843', 'President of the provisional regency, regent from 10 May 1841; overthrown in 1843', '临时摄政会议主席，1841年5月10日起为摄政；1843年被推翻'),
        ('Francisco Serrano', 1869, 1869, 1871, '18.6.1869–2.1.1871', '=', 'Regent under the Constitution of 1869 until Amadeo I', '依1869年宪法为摄政，至阿马德奥一世')]:
    chk(CAS, name, old, s, e, wiki, ws, xe, xz, role=REG)

# --- Castile and Spain: regents and rival kings added (List of Spanish regents; WorldStatesmen "Spain")
for role, title, en, zh, s, e, wiki, ws, xe, xz, cert in [
        (REG, QRGT, 'María de Molina', '玛丽亚·德莫利纳', 1295, 1302, '', '25.4.1295–2.1302', 'Regent with Infante Henry for her son Ferdinand IV', '与恩里克王子同为其子斐迪南四世摄政', C),
        (REG, RGT, 'Henry of Castile, the Senator', '“元老”卡斯蒂利亚的恩里克', 1295, 1302, '', '25.4.1295–2.1302', 'Regent for his great-nephew Ferdinand IV', '为其侄孙斐迪南四世摄政', C),
        (RIV, KING, 'Alfonso de la Cerda', '阿方索·德拉塞尔达', 1296, 1304, '', '21.1.1296–8.8.1304', 'Grandson of Alfonso X, proclaimed king in León with Aragonese support', '阿方索十世之孙，得阿拉贡支持于莱昂称王', C),
        (RIV, KING, 'John of Castile, Lord of Valencia de Campos', '巴伦西亚德坎波斯领主卡斯蒂利亚的胡安', 1296, 1300, '', '1296–26.6.1300', 'Son of Alfonso X, proclaimed King of León in rebellion',
         '阿方索十世之子，叛而称莱昂国王', C),
        (REG, QRGT, 'María de Molina', '玛丽亚·德莫利纳', 1312, 1321, '', '7.9.1312–1.7.1321', 'Co-regent for her grandson Alfonso XI until her death', '为其孙阿方索十一世共同摄政，至其卒', C),
        (REG, RGT, 'Peter of Castile, Lord of Cameros', '卡梅罗斯领主卡斯蒂利亚的佩德罗', 1312, 1319, '', '7.9.1312–25.6.1319', 'Co-regent for Alfonso XI; killed fighting Granada (1319)', '为阿方索十一世共同摄政；1319年战死于格拉纳达', C),
        (REG, RGT, 'John of Castile, Lord of Valencia de Campos', '巴伦西亚德坎波斯领主卡斯蒂利亚的胡安', 1312, 1319, '', '7.9.1312–25.6.1319', 'Co-regent for Alfonso XI; killed fighting Granada (1319)',
         '为阿方索十一世共同摄政；1319年战死于格拉纳达', C),
        (REG, RGT, 'Juan Manuel, Lord of Peñafiel', '佩尼亚菲耶尔领主胡安·曼努埃尔', 1321, 1325, '', '1.7.1321–13.8.1325', 'Co-regent for Alfonso XI in Castile', '于卡斯蒂利亚为阿方索十一世共同摄政', C),
        (RIV, KING, 'Henry of Trastámara', '特拉斯塔马拉的恩里克', 1366, 1369, '', '5.4.1366–23.3.1369', 'Proclaimed king at Calahorra (1366) against his half-brother Peter; king as Henry II from 1369',
         '1366年于卡拉奥拉称王以对抗其异母弟佩德罗；1369年起为国王恩里克二世', C),
        (REG, RGT, 'Juan García Manrique', '胡安·加西亚·曼里克', 1390, 1393, '', '9.10.1390–2.8.1393', 'Archbishop of Santiago, regent for Henry III', '圣地亚哥大主教，为恩里克三世摄政', PR),
        (REG, RGT, 'Ferdinand of Antequera', '安特克拉的斐迪南', 1406, 1416, '1406–1416', '25.12.1406–2.4.1416', 'Co-regent for his nephew John II, from 1412 King Ferdinand I of Aragon',
         '为其侄胡安二世共同摄政，1412年起为阿拉贡国王斐迪南一世', C),
        (REG, QRGT, 'Catherine of Lancaster', '兰开斯特的凯瑟琳', 1406, 1418, '1406–1418', '25.12.1406–2.6.1418', 'Co-regent for her son John II until her death', '为其子胡安二世共同摄政，至其卒', C),
        (RIV, KING, 'Alfonso of Castile', '卡斯蒂利亚的阿方索', 1465, 1468, '', '5.6.1465–5.7.1468', 'Half-brother of Henry IV, proclaimed king by the nobles at Ávila ("Alfonso XII")',
         '恩里克四世之异母弟，贵族于阿维拉拥立为王（“阿方索十二世”）', C),
        (RIV, QUEEN, 'Joanna la Beltraneja', '贝尔特兰的胡安娜', 1474, 1479, '', '12.12.1474–4.9.1479', 'Daughter of Henry IV, claimant against Isabella I with Afonso V of Portugal; gave up her claim at Alcáçovas',
         '恩里克四世之女，与葡萄牙阿方索五世共同对抗伊莎贝拉一世；于阿尔卡索瓦什放弃主张', C),
        (REG, RGT, 'Ferdinand V', '斐迪南五世', 1504, 1506, '26.11.1504–27.6.1506', '26.11.1504–12.7.1506', 'Administrator and governor of Castile for his daughter Joanna', '为其女胡安娜任卡斯蒂利亚管理者与总督', C),
        (REG, RGT, 'Francisco Jiménez de Cisneros', '弗朗西斯科·希门尼斯·德西斯内罗斯', 1506, 1507, '', '25.9.1506–21.8.1507', 'Archbishop of Toledo, governor after Philip I\'s death', '托莱多大主教，腓力一世卒后任总督', C),
        (REG, RGT, 'Ferdinand V', '斐迪南五世', 1507, 1516, '17.8.1507–23.1.1516', '21.8.1507–23.1.1516', 'Governor of Castile for his daughter Joanna, held unable to rule', '为被视为不能理政之女胡安娜任卡斯蒂利亚总督', C),
        (REG, RGT, 'Francisco Jiménez de Cisneros', '弗朗西斯科·希门尼斯·德西斯内罗斯', 1516, 1517, '23.1.1516–19.9.1517', '23.1.1516–8.11.1517', 'Governor until Charles I arrived in Spain', '任总督至查理一世抵西班牙', C),
        (REG, QRGT, 'Mariana of Austria', '奥地利的马里亚纳', 1665, 1675, '1665–1675', '17.9.1665–6.11.1675', 'Regent for her son Charles II', '为其子查理二世摄政', C),
        (RIV, KING, 'Archduke Charles', '卡洛斯大公', 1705, 1714, '12.9.1703–2.7.1715', '12.9.1703–25.9.1714', 'Charles III to his partisans; Habsburg claimant, proclaimed in Vienna (1703); ruled from Barcelona 1705–1711 and briefly entered Madrid (1706, 1710)',
         '其拥护者称卡洛斯三世；哈布斯堡王位主张者，1703年于维也纳称王；1705—1711年据巴塞罗那施政，曾短暂入马德里（1706、1710年）', C),
        (RIV, KING, 'Joseph I', '何塞一世', 1808, 1813, '6.6.1808–11.12.1813', '7.7.1808–11.12.1813', 'Joseph Bonaparte, made king by Napoleon; ruled the occupied provinces from Madrid (recorded)',
         '约瑟夫·波拿巴，拿破仑立为国王；于马德里统治被占诸省（另行记录）', C),
        (RIV, KING, 'Carlos V', '卡洛斯五世', 1833, 1839, '', '1.10.1833–31.8.1839', 'The Carlist king; Infante Carlos, brother of Ferdinand VII, claimant in the First Carlist War; his court held the Basque provinces and Navarre',
         '卡洛斯派之王；斐迪南七世之弟卡洛斯王子，第一次卡洛斯战争之王位主张者；其朝廷据巴斯克诸省与纳瓦拉', C),
        (RIV, KING, 'Carlos VII', '卡洛斯七世', 1872, 1873, '', '2.5.1872–28.2.1876', 'The Carlist king, claimant in the Third Carlist War; clipped to the span (A.7), his state at Estella lasted to 1876',
         '卡洛斯派之王，第三次卡洛斯战争之王位主张者；依时段截取（A.7），其于埃斯特利亚之政权延续至1876年', C)]:
    add(CAS, role, title, en, zh, s, e, wiki, ws, xe, xz, cert=cert)

# --- Spain: 46 legacy heads of government checked (enwiki "List of prime ministers of Spain"; WorldStatesmen)
HOG_ES = [
    ('Rosa', '15.1.1834–7.6.1835', ''), ('Toreno', '7.6.1835–14.9.1835', ''), ('Mendizábal', '25.9.1835–15.5.1836', 'Interim'), ('Istúriz', '15.5.1836–14.8.1836', ''),
    ('Calatrava', '14.8.1836–10.3.1837; 3.4.1837–18.8.1837', 'Two terms with an acting minister between'), ('Espartero', '18.8.1837–18.10.1837', ''),
    ('Bardají', '18.10.1837–16.12.1837', ''), ('Ofalia', '16.12.1837–6.9.1838', ''), ('Frías', '6.9.1838–9.12.1838', ''),
    ('Pérez de Castro', '9.12.1838–20.7.1840', 'WorldStatesmen: Alaix acting to 3 February 1839'), ('Espartero', '16.9.1840–10.5.1841', 'Also president of the provisional regency'),
    ('González', '20.5.1841–17.6.1842', ''), ('Rodil', '17.6.1842–9.5.1843', ''), ('López', '9.5.1843–19.5.1843; 23.7.1843–20.11.1843', 'President of the provisional government in the second term'),
    ('Gómez Becerra', '19.5.1843–23.7.1843', ''), ('González Bravo', '5.12.1843–3.5.1844', ''), ('Narváez', '3.5.1844–11.2.1846', ''),
    ('Miraflores', '12.2.1846–16.3.1846', ''), ('Istúriz', '5.4.1846–28.1.1847', ''), ('Sotomayor', '28.1.1847–28.3.1847', ''), ('Pacheco', '28.3.1847–31.8.1847', ''),
    ('Narváez', '4.10.1847–10.1.1851', 'With the one-day ministry of Clonard (19–20 October 1849)'), ('Bravo Murillo', '14.1.1851–14.12.1852', ''),
    ('Roncali', '14.12.1852–14.4.1853', ''), ('Lersundi', '14.4.1853–19.9.1853', ''), ('Sartorius', '19.9.1853–17.7.1854', ''),
    ('Espartero', '19.7.1854–14.7.1856', 'WorldStatesmen from 29 July 1854'), ('O\'Donnell', '14.7.1856–12.10.1856', ''), ('Narváez', '12.10.1856–15.10.1857', ''),
    ('Armero', '15.10.1857–14.1.1858', ''), ('Istúriz', '14.1.1858–30.6.1858', ''), ('O\'Donnell', '30.6.1858–2.3.1863', 'Calderón Collantes acting in the Moroccan war (a separate row)'),
    ('Miraflores', '2.3.1863–17.1.1864', ''), ('Arrazola', '17.1.1864–1.3.1864', ''), ('Mon', '1.3.1864–16.9.1864', ''), ('Narváez', '16.9.1864–21.6.1865', ''),
    ('O\'Donnell', '21.6.1865–10.7.1866', ''), ('Narváez', '10.7.1866–23.4.1868', 'Died in office'), ('González Bravo', '23.4.1868–19.9.1868', ''),
    ('Serrano', '3.10.1868–18.6.1869', 'President of the Provisional Government (WorldStatesmen from 8 October)'), ('Prim', '18.6.1869–27.12.1870', 'Killed in office'),
    ('Serrano', '4.1.1871–24.7.1871', ''), ('Ruiz Zorrilla', '24.7.1871–5.10.1871', ''), ('Malcampo', '5.10.1871–21.12.1871', ''),
    ('Sagasta', '21.12.1871–26.5.1872', ''), ('Ruiz Zorrilla', '13.6.1872–11.2.1873', 'WorldStatesmen from 16 June 1872')]
legacy_hog = sorted([r for r in d.t['rulers'] if r['polity_id'] == CAS and r['role'] == HOG], key=lambda r: (int(r['start']), r['ruler_id']))
assert len(legacy_hog) == len(HOG_ES) == 46, (len(legacy_hog), len(HOG_ES))
USED = set()
for key, dt, xe in HOG_ES:
    y0 = dt.split('–')[0].split('.')[-1]
    cand = [x for x in legacy_hog if x['ruler_id'] not in USED and key in x['name_en'] and x['start'] == y0]
    assert len(cand) == 1, (key, dt, [x['name_en'] for x in cand])
    r = cand[0]; USED.add(r['ruler_id'])
    a_, b_ = dt.split(';')[0].split('–')[0], dt.split(';')[-1].split('–')[1]
    nen, nzh = N(dt, '=' if 'WorldStatesmen' not in xe else '', xe, '')
    if 'WorldStatesmen' in xe:
        nen = f'enwiki list: {D(dt)[0]}' + (f'. {xe}' if xe else ''); nzh = f'英文维基列表：{D(dt)[1]}'
    d.set_ruler(r['ruler_id'], source=SE_, start=a_.split('.')[-1], end=b_.split('.')[-1], start_precision=X, end_precision=X, is_acting=F, certainty=C,
                note_en=nen, note_zh=nzh)
    N_SET += 1
# --- Spain: heads of government of the Trienio (D2 a) and an acting head (enwiki list; terms under a month left out, A.3)
for en, zh, dt, acting, xe, xz in [
        ('Evaristo Pérez de Castro', '埃瓦里斯托·佩雷斯·德卡斯特罗', '18.3.1820–2.3.1821', F, 'First Secretary of State, head of the first constitutional ministry', '首席国务大臣，首届立宪内阁首脑'),
        ('Joaquín Anduaga', '华金·安杜阿加', '2.3.1821–23.4.1821', T, 'Acting First Secretary of State', '代理首席国务大臣'),
        ('Eusebio Bardají y Azara', '欧塞维奥·巴尔达希-阿萨拉', '23.4.1821–8.1.1822', F, 'First Secretary of State', '首席国务大臣'),
        ('Francisco Martínez de la Rosa', '弗朗西斯科·马丁内斯·德拉罗萨', '28.2.1822–5.8.1822', F, 'First Secretary of State; fell after the royal guard\'s rising of July 1822', '首席国务大臣；1822年7月御林军起事后去职'),
        ('Evaristo Fernández de San Miguel', '埃瓦里斯托·费尔南德斯·德圣米格尔', '5.8.1822–25.4.1823', F, 'First Secretary of State of the exaltado ministry', '激进派内阁之首席国务大臣'),
        ('José María Pando', '何塞·玛丽亚·潘多', '13.5.1823–29.8.1823', F, 'First Secretary of State with the Cortes at Seville and Cádiz', '首席国务大臣，随议会驻塞维利亚与加的斯'),
        ('Saturnino Calderón Collantes', '萨图尔尼诺·卡尔德隆·科兰特斯', '7.11.1859–30.4.1860', T, 'Interim while O\'Donnell commanded in the war in Morocco', '奥唐奈指挥摩洛哥战争期间之代理')]:
    a_, b_ = dt.split('–')
    nen, nzh = f'enwiki list: {D(dt)[0]}. {xe}', f'英文维基列表：{D(dt)[1]}。{xz}'
    d.add_ruler(CAS, source=';'.join((W, LS)), role=HOG, title_id=PM, name_en=en, name_zh=zh, start=a_.split('.')[-1], end=b_.split('.')[-1], start_precision=X,
                end_precision=X, is_acting=acting, certainty=C, note_en=nen, note_zh=nzh)
    N_ADD += 1

# --- Crown of Aragon: 22 legacy rows (enwiki "List of Aragonese monarchs"; WorldStatesmen "Spain": Aragon)
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Alfonso II', 1162, 1162, 1196, '18.7.1164–25.4.1196', '18.6.1164–25.4.1196', 'Count of Barcelona from 6 August 1162; King of Aragon on Petronilla\'s abdication (1164)',
         '1162年8月6日起为巴塞罗那伯爵；1164年佩特罗尼拉让位后为阿拉贡国王', {}),
        ('Peter II', 1196, 1196, 1213, '25.4.1196–13.9.1213', '25.4.1196–12.9.1213', 'Killed at Muret', '战死于米雷', {}),
        ('James I', 1213, 1213, 1276, '13.9.1213–27.7.1276', '12.9.1213–27.7.1276', 'Under a regency until 1218', '至1218年由摄政辅政', {}),
        ('Peter III', 1276, 1276, 1285, '27.7.1276–2.11.1285', '27.7.1276–11.11.1285', 'King of Sicily from 1282', '1282年起兼西西里国王', {}),
        ('Alfonso III', 1285, 1285, 1291, '2.11.1285–18.6.1291', '11.11.1285–17.6.1291', '', '', {}),
        ('James II', 1291, 1291, 1327, '18.6.1291–2.11.1327', '=', '', '', {}),
        ('Alfonso IV', 1327, 1327, 1336, '2.11.1327–24.1.1336', '=', '', '', {}),
        ('Peter IV', 1336, 1336, 1387, '24.1.1336–5.1.1387', '=', '', '', {}),
        ('John I', 1387, 1387, 1396, '5.1.1387–19.5.1396', '=', '', '', {}),
        ('Martin', 1396, 1396, 1410, '19.5.1396–31.5.1410', '=', 'His death without a legitimate heir opened the interregnum (1410–1412)', '其无合法继承人而卒，开启空位期（1410—1412年）', {}),
        ('Ferdinand I', 1412, 1412, 1416, '24.6.1412–2.4.1416', '5.8.1412–2.4.1416', 'Chosen by the Compromise of Caspe', '由卡斯佩协定选立', {}),
        ('Alfonso V', 1416, 1416, 1458, '2.4.1416–27.6.1458', '=', 'King of Naples from 1442', '1442年起兼那不勒斯国王', {}),
        ('John II', 1458, 1458, 1479, '27.6.1458–19.1.1479', '=', 'Catalonia rose against him (1462–1472) under rival kings (separate rows)', '加泰罗尼亚奉对立国王反叛之（1462—1472年；另列）', {}),
        ('Ferdinand II', 1479, 1479, 1516, '19.1.1479–23.1.1516', '=', '', '', {}),
        ('Joanna', 1516, 1516, 1555, '23.1.1516–12.4.1555', '=', 'Joanna of Castile; her son Charles reigned with her', '即卡斯蒂利亚的胡安娜；其子查理与之并为君主', dict(title_id=QUEEN)),
        ('Charles I', 1516, 1516, 1556, '23.1.1516–16.1.1556', '=', '', '', {}),
        ('Philip I', 1556, 1556, 1598, '16.1.1556–13.9.1598', '=', 'Philip II of Spain', '西班牙腓力二世', {}),
        ('Philip II', 1598, 1598, 1621, '13.9.1598–31.3.1621', '=', 'Philip III of Spain', '西班牙腓力三世', {}),
        ('Philip III', 1621, 1621, 1665, '31.3.1621–17.9.1665', '=', 'Philip IV of Spain', '西班牙腓力四世', {}),
        ('Charles II', 1665, 1665, 1700, '17.9.1665–1.11.1700', '=', '', '', {}),
        ('Philip IV', 1700, 1700, 1716, '1.11.1700–1705; 1707', '1.11.1700–15.1.1724', 'Philip V of Spain; lost Valencia and Aragon to Charles III (1705–1707) and Catalonia to 1714; clipped to the span (A.7)',
         '即西班牙腓力五世；巴伦西亚与阿拉贡（1705—1707年）及加泰罗尼亚（至1714年）曾归卡洛斯三世；依时段截取（A.7）', {}),
        ('Charles III', 1705, 1705, 1714, '1705–1707', '12.9.1703–7.9.1714', 'Archduke Charles of Austria; recognised in Catalonia (1705–1714), Valencia and Aragon (1705–1707) and Majorca (1706–1715); left Barcelona as Emperor Charles VI (1711), his wife governing to 1713',
         '奥地利之卡洛斯大公；加泰罗尼亚（1705—1714年）、巴伦西亚与阿拉贡（1705—1707年）及马略卡（1706—1715年）承认之；1711年以皇帝查理六世身份离巴塞罗那，其妻理政至1713年', {})]:
    chk(ARA, name, old, s, e, wiki, ws, xe, xz, **kw)
for role, title, en, zh, s, e, wiki, ws, xe, xz, cert in [
        (MON, QUEEN, 'Petronilla', '佩特罗尼拉', 1162, 1164, '1137–1164', '13.9.1137–18.6.1164', 'Queen of Aragon, who gave the kingdom to her son Alfonso II (1164); clipped to the span (A.7)',
         '阿拉贡女王，1164年以王国授其子阿方索二世；依时段截取（A.7）', C),
        (REG, RGT, 'Sancho, Count of Roussillon', '鲁西永伯爵桑乔', 1213, 1218, '', '12.9.1213–9.1218', 'Procurator of the realm in James I\'s minority', '海梅一世幼年时之王国代理人', C),
        (REG, QRGT, 'Maria de Luna', '玛丽亚·德卢纳', 1396, 1397, '', '19.5.1396–27.5.1397', 'Regent until her husband Martin came from Sicily', '摄政至其夫马丁自西西里归来', C),
        (RIV, KING, 'Henry IV of Castile', '卡斯蒂利亚的恩里克四世', 1462, 1463, '1462–1463', '', 'King offered by the Generalitat of Catalonia against John II', '加泰罗尼亚自治政府奉以对抗胡安二世之国王', C),
        (RIV, KING, 'Peter, Constable of Portugal', '葡萄牙统帅佩德罗', 1463, 1466, '1463–1466', '', 'Grandson of James of Urgell, king for the Catalan rebels until his death', '乌赫尔的海梅之外孙，加泰罗尼亚叛军所奉之国王，至其卒', C),
        (RIV, KING, 'René of Anjou', '安茹的勒内', 1466, 1472, '1466–1472', '', 'King for the Catalan rebels, represented by his son John of Lorraine; Barcelona surrendered in 1472',
         '加泰罗尼亚叛军所奉之国王，由其子洛林的约翰代理；1472年巴塞罗那投降', C),
        (RIV, CNT, 'Louis XIII of France', '法国路易十三', 1641, 1643, '', '23.1.1641–14.5.1643', 'Count of Barcelona for the Catalan rebels (recorded X1022)', '加泰罗尼亚叛军所奉之巴塞罗那伯爵（另行记录X1022）', C),
        (RIV, CNT, 'Louis XIV of France', '法国路易十四', 1643, 1652, '', '14.5.1643–13.10.1652', 'Count of Barcelona until Barcelona surrendered to Philip IV', '为巴塞罗那伯爵，至巴塞罗那降于腓力四世', C)]:
    add(ARA, role, title, en, zh, s, e, wiki, ws, xe, xz, cert=cert, src=';'.join((W, WE)) if wiki == '' else (';'.join((W, LS)) if ws == '' else None))

# --- Kingdom of Majorca: 4 legacy rows (enwiki "Kingdom of Majorca"; WorldStatesmen "Spain": Mallorca)
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('James II', 1276, 1276, 1286, '27.7.1276–1286', '27.7.1276–1286', 'Kept Roussillon, Cerdanya and Montpellier while Aragon held the islands (1286–1295)', '阿拉贡据群岛时（1286—1295年）仍保有鲁西永、塞尔达尼亚与蒙彼利埃', {}),
        ('James II', 1295, 1295, 1311, '1295–29.5.1311', '1298–29.5.1311', 'Restored by the Treaty of Anagni; WorldStatesmen counts from the homage of 1298', '依阿纳尼条约复位；WorldStatesmen自1298年之臣礼起算', {}),
        ('Sancho', 1311, 1311, 1324, '29.5.1311–4.9.1324', '=', '', '', {}),
        ('James III', 1324, 1324, 1344, '4.9.1324–c1344', '4.9.1324–27.5.1343', 'Lost Majorca (1343) and Roussillon (1344); killed at Llucmajor (1349)', '失马略卡（1343年）与鲁西永（1344年）；1349年战死于柳克马约尔', {})]:
    chk(MAJ, name, old, s, e, wiki, ws, xe, xz, **kw)
add(MAJ, REG, RGT, 'Philip of Majorca', '马略卡的腓力', 1324, 1329, '1324–1329', '', 'Regent for his nephew James III ("James III of Majorca")', '为其侄海梅三世摄政（英文维基“马略卡的海梅三世”）', cert=PR,
    src=';'.join((W, LS)))

# ------------------------------------------------------------------ 4. attributes (§7): dated rows over every span; legacy rows replaced
ALL = (POR, CAS, ARA, MAJ)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)

# government type (Ph2 a: changes only at phase starts, V24; D2 a)
GOV = {
    POR: [('gov.mon', 1128, 1706, 'Hereditary monarchy with the Cortes, which chose John I (1385) and acclaimed John IV (1641)', '世袭君主制，设议会，议会选立若昂一世（1385年）并拥立若昂四世（1641年）'),
          ('gov.mon.absolute', 1706, 1820, 'Absolute monarchy: the Cortes were not summoned after 1698; government by the king\'s secretaries of state (Pombal)', '君主专制：1698年后不复召集议会；由国王之国务秘书施政（庞巴尔）'),
          ('gov.mon.constitutional', 1820, 1823, 'The Cortes of 1821–1822 and the Constitution of 1822, sworn by John VI', '1821—1822年议会与若昂六世宣誓遵守之1822年宪法'),
          ('gov.mon.absolute', 1823, 1826, 'Absolutism restored after the Vilafrancada', '维拉弗兰卡达政变后恢复专制'),
          ('gov.mon.constitutional', 1826, 1828, 'The Constitutional Charter of 1826 and its Cortes', '1826年宪章及其议会'),
          ('gov.mon.absolute', 1828, 1834, 'Miguel I acclaimed by the traditional Cortes of the three estates (1828), absolute rule', '米格尔一世为传统三级议会拥立（1828年），专制统治'),
          ('gov.mon.constitutional', 1834, 1910, 'Constitutional monarchy under the Charter (restored 1834 and 1842) and the Constitution of 1838, with a president of the council of ministers; João Franco\'s rule by decree (1907–1908) inside',
           '宪章（1834与1842年恢复）与1838年宪法下之君主立宪制，设内阁会议主席；若昂·佛朗哥以敕令施政（1907—1908年）计入其内')],
    CAS: [('gov.mon', 1230, 1516, 'Hereditary monarchy with the Cortes of Castile and León', '设卡斯蒂利亚与莱昂议会之世袭君主制'),
          ('gov.mon.absolute', 1516, 1808, 'The Habsburg and Bourbon monarchy governing through councils and, from 1714, secretaries of state; the Cortes reduced to oaths and grants',
           '哈布斯堡与波旁君主国，经诸御前会议、1714年起经国务秘书施政；议会仅司宣誓与拨款'),
          ('gov.provisional', 1808, 1814, 'The juntas, the Supreme Central Junta (1808–1810) and the Regency with the Cortes of Cádiz (1810–1814) governing for the captive Ferdinand VII',
           '诸洪他、最高中央洪他（1808—1810年）与摄政会议及加的斯议会（1810—1814年）代被囚之斐迪南七世施政'),
          ('gov.mon.absolute', 1814, 1820, 'Ferdinand VII\'s absolute rule after annulling the Constitution of 1812', '斐迪南七世废1812年宪法后之专制统治'),
          ('gov.mon.constitutional', 1820, 1823, 'The Constitution of 1812 restored, with the first secretary of state at the head of the ministry', '恢复1812年宪法，首席国务大臣为内阁首脑'),
          ('gov.mon.absolute', 1823, 1834, 'Absolutism restored by the French intervention', '法国干涉恢复专制'),
          ('gov.mon.constitutional', 1834, 1873, 'Constitutional monarchy under the Royal Statute and the Constitutions of 1837, 1845 and 1869, with a president of the council of ministers; the Provisional Government of 1868–1869 inside (a call)',
           '王国法令与1837、1845、1869年宪法下之君主立宪制，设内阁会议主席；1868—1869年临时政府计入其内（判定）')],
    ARA: [('gov.mon', 1162, 1716, 'A composite monarchy of realms with their own Cortes, laws and Generalitat or Diputación, bound to the king by pacts (pactism)', '诸王国各有议会、法律与自治政府或代表会议之复合君主制，以契约与国王相约（契约主义）')],
    MAJ: [('gov.mon', 1276, 1286, 'Hereditary monarchy, vassal of Aragon from 1279', '世袭君主制，1279年起为阿拉贡封臣'),
          ('gov.mon', 1295, 1344, 'Hereditary monarchy, vassal of Aragon', '世袭君主制，为阿拉贡封臣')]}
for pid_, rows_ in GOV.items():
    for i, (v, s, e, nen, nzh) in enumerate(rows_):
        A(pid_, 'government_type', v, '', s, e, nen, nzh, primary=T if i == 0 else F, src={POR: SPB, CAS: SEB, ARA: SEB, MAJ: SE_}[pid_])

# religion
A(POR, 'religion', 'rel.catholicism', 'official', 1128, 1910, 'Catholic Christianity, the religion of the state; the Inquisition from 1536 to 1821', '天主教，国教；1536—1821年设宗教裁判所', src=SPB)
A(POR, 'religion', 'rel.judaism', 'minor', 1128, 1497, 'Jewish communities until the forced conversions of 1497', '犹太社群，至1497年强迫改宗', cert=PR, primary=F, src=SPB)
A(POR, 'religion', 'rel.islam', 'minor', 1128, 1497, 'Muslim communities (mouros forros) until the expulsion of 1496–1497', '穆斯林社群（自由摩尔人），至1496—1497年驱逐', cert=PR, primary=F, src=SPB)
A(CAS, 'religion', 'rel.catholicism', 'official', 1230, 1873, 'Catholic Christianity, the religion of the state (the Constitution of 1869 allowed other cults)', '天主教，国教（1869年宪法容许他教）', src=SEB)
A(CAS, 'religion', 'rel.islam', 'minor', 1230, 1502, 'Mudéjars, the Muslims of the conquered lands, until the conversions of 1502; the Moriscos expelled 1609–1614', '穆德哈尔人即被征服地之穆斯林，至1502年改宗；摩里斯科人于1609—1614年被逐', cert=PR, primary=F, src=SEB)
A(CAS, 'religion', 'rel.judaism', 'minor', 1230, 1492, 'Jewish communities until the Alhambra Decree (1492)', '犹太社群，至阿尔罕布拉法令（1492年）', cert=PR, primary=F, src=SEB)
A(ARA, 'religion', 'rel.catholicism', 'official', 1162, 1716, 'Catholic Christianity', '天主教', src=SEB)
A(ARA, 'religion', 'rel.islam', 'minor', 1162, 1526, 'Mudéjars of Aragon and Valencia, a large share of Valencia\'s people, until the forced conversions of 1525–1526; the Moriscos expelled 1609–1614',
  '阿拉贡与巴伦西亚之穆德哈尔人，占巴伦西亚人口甚多，至1525—1526年强迫改宗；摩里斯科人于1609—1614年被逐', cert=PR, primary=F, src=SEB)
A(ARA, 'religion', 'rel.judaism', 'minor', 1162, 1492, 'Jewish communities (the pogroms of 1391) until the expulsion of 1492', '犹太社群（1391年迫害），至1492年驱逐', cert=PR, primary=F, src=SEB)
for a_, b_ in ((1276, 1286), (1295, 1344)):
    A(MAJ, 'religion', 'rel.catholicism', 'official', a_, b_, 'Catholic Christianity', '天主教', primary=T if a_ == 1276 else F, src=SE_)
    A(MAJ, 'religion', 'rel.judaism', 'minor', a_, b_, 'The Jewish communities (call) of Palma and Perpignan', '帕尔马与佩皮尼昂之犹太社群（判定）', cert=PR, primary=F, src=SE_)

# ethnic groups
A(POR, 'ethnic_group', 'eth.portuguese', 'ruling', 1128, 1910, 'The Portuguese kings and nobility; under the Philippine kings Castilian viceroys and councillors beside Portuguese officials', '葡萄牙国王与贵族；腓力王朝时卡斯蒂利亚之总督与顾问与葡萄牙官员并存', src=SPB)
A(POR, 'ethnic_group', 'eth.portuguese', 'majority', 1128, 1910, 'Portuguese in the kingdom; enslaved and free Africans and the peoples of Brazil, Africa and Asia in the colonies', '本土为葡萄牙人；殖民地有被奴役与自由之非洲人及巴西、非洲、亚洲诸民族', cert=PR, primary=F, src=SPB)
A(CAS, 'ethnic_group', 'eth.spaniard', 'ruling', 1230, 1873, 'The Castilian, later Spanish, kings, nobility and officials (kings of Flemish, French and Italian birth in 1516, 1700 and 1870)', '卡斯蒂利亚（后为西班牙）之国王、贵族与官员（1516、1700、1870年之国王分生于佛兰德、法国与意大利）', src=SEB)
A(CAS, 'ethnic_group', 'eth.spaniard', 'major', 1230, 1873, 'Castilians and other Spaniards; from the 16th century the indigenous peoples, mestizos and Africans of the Indies were a large share of the population',
  '卡斯蒂利亚人与其他西班牙人；16世纪起西印度之原住民、混血者与非洲人占人口甚多', cert=PR, primary=F, src=SEB)
A(ARA, 'ethnic_group', 'eth.catalan', 'ruling', 1162, 1412, 'The house of Barcelona and the Catalan and Aragonese nobility', '巴塞罗那家族与加泰罗尼亚、阿拉贡贵族', src=SEB)
A(ARA, 'ethnic_group', 'eth.spaniard', 'ruling', 1412, 1716, 'The Castilian house of Trastámara (1412) and the Habsburg and Bourbon kings, with the nobility of the realms', '卡斯蒂利亚之特拉斯塔马拉家族（1412年）及哈布斯堡、波旁诸王，与诸王国之贵族', primary=F, src=SEB)
A(ARA, 'ethnic_group', 'eth.catalan', 'major', 1162, 1716, 'Catalans of Catalonia, Valencia and the Balearics, beside Aragonese and the Mudéjars and Moriscos', '加泰罗尼亚、巴伦西亚与巴利阿里之加泰罗尼亚人，兼有阿拉贡人及穆德哈尔人与摩里斯科人', cert=PR, primary=F, src=SEB)
for a_, b_ in ((1276, 1286), (1295, 1344)):
    A(MAJ, 'ethnic_group', 'eth.catalan', 'ruling', a_, b_, 'The house of Barcelona and the Catalan settlers', '巴塞罗那家族与加泰罗尼亚移民', primary=T if a_ == 1276 else F, src=SE_)
    A(MAJ, 'ethnic_group', 'eth.catalan', 'predominant', a_, b_, 'Catalans of the islands and Roussillon; Occitans at Montpellier', '群岛与鲁西永之加泰罗尼亚人；蒙彼利埃之奥克人', cert=PR, primary=F, src=SE_)

# languages
A(POR, 'language', 'lang.latin', 'official', 1128, 1290, 'Latin of the charters until Denis I made Portuguese the language of the chancery', '特许状之拉丁语，至迪尼什一世以葡萄牙语为文书院语言', src=SPB)
A(POR, 'language', 'lang.galician_portuguese', 'official', 1279, 1500, 'Galician-Portuguese, the chancery language from Denis I (the stage before modern Portuguese)', '加利西亚—葡萄牙语，迪尼什一世起为文书院语言（现代葡萄牙语之前身）', primary=F, src=SPB)
A(POR, 'language', 'lang.portuguese', 'official', 1500, 1910, 'Portuguese', '葡萄牙语', primary=F, src=SPB)
A(POR, 'language', 'lang.portuguese', 'predominant', 1128, 1910, 'Portuguese (Galician-Portuguese in the Middle Ages)', '葡萄牙语（中世纪为加利西亚—葡萄牙语）', cert=PR, primary=F, src=SPB)
A(CAS, 'language', 'lang.latin', 'official', 1230, 1252, 'Latin of the charters, with Castilian under Ferdinand III', '特许状之拉丁语，斐迪南三世时兼用卡斯蒂利亚语', src=SEB)
A(CAS, 'language', 'lang.old_spanish', 'official', 1252, 1500, 'Castilian, the chancery language from Alfonso X', '卡斯蒂利亚语，阿方索十世起为文书院语言', primary=F, src=SEB)
A(CAS, 'language', 'lang.spanish', 'official', 1500, 1873, 'Spanish', '西班牙语', primary=F, src=SEB)
A(CAS, 'language', 'lang.spanish', 'majority', 1230, 1873, 'Castilian (Spanish), with Galician, Basque and Asturleonese in the kingdom and the indigenous languages of the Indies', '卡斯蒂利亚语（西班牙语），王国内兼有加利西亚语、巴斯克语与阿斯图里亚斯—莱昂语，西印度有原住民诸语', cert=PR, primary=F, src=SEB)
A(ARA, 'language', 'lang.latin', 'official', 1162, 1716, 'Latin of the royal chancery', '王室文书院之拉丁语', src=SEB)
A(ARA, 'language', 'lang.catalan', 'official', 1250, 1716, 'Catalan of the chancery, the Cortes of Catalonia and Valencia and the chronicles', '文书院、加泰罗尼亚与巴伦西亚议会及编年史所用之加泰罗尼亚语', primary=F, src=SEB)
A(ARA, 'language', 'lang.navarro_aragonese', 'official', 1162, 1500, 'Aragonese in the Kingdom of Aragon, replaced by Castilian in the 15th century', '阿拉贡王国用阿拉贡语，15世纪为卡斯蒂利亚语所取代', cert=PR, primary=F, src=SEB)
A(ARA, 'language', 'lang.catalan', 'majority', 1162, 1716, 'Catalan, with Aragonese and Castilian in Aragon and Arabic among the Mudéjars of Valencia', '加泰罗尼亚语，阿拉贡兼用阿拉贡语与卡斯蒂利亚语，巴伦西亚之穆德哈尔人用阿拉伯语', cert=PR, primary=F, src=SEB)
for a_, b_ in ((1276, 1286), (1295, 1344)):
    A(MAJ, 'language', 'lang.latin', 'official', a_, b_, 'Latin of the chancery (the Leges palatinae, 1337)', '文书院之拉丁语（《宫廷法典》，1337年）', primary=T if a_ == 1276 else F, src=SE_)
    A(MAJ, 'language', 'lang.catalan', 'predominant', a_, b_, 'Catalan', '加泰罗尼亚语', cert=PR, primary=F, src=SE_)

# capitals (seats of the court and government)
CAPS = {
    POR: [('place.coimbra', 1128, 1255, 'Coimbra (with Guimarães in the first years)', '科英布拉（初年兼及吉马良斯）', PR), ('place.lisbon', 1255, 1808, 'Lisbon', '里斯本', C),
          ('place.rio_de_janeiro', 1808, 1821, 'Rio de Janeiro, seat of the court', '里约热内卢，宫廷驻地', C), ('place.lisbon', 1821, 1910, 'Lisbon', '里斯本', C)],
    CAS: [('place.burgos', 1230, 1492, 'Burgos, "head of Castile"; the court was itinerant (Toledo, Valladolid, Seville)', '布尔戈斯，“卡斯蒂利亚之首”；宫廷巡行（托莱多、巴利亚多利德、塞维利亚）', PR),
          ('place.valladolid', 1492, 1561, 'Valladolid, the usual seat of the court and the chancery', '巴利亚多利德，宫廷与高等法院之常驻地', PR), ('place.madrid', 1561, 1601, 'Madrid', '马德里', C),
          ('place.valladolid', 1601, 1606, 'Valladolid under Philip III', '腓力三世时之巴利亚多利德', C), ('place.madrid', 1606, 1808, 'Madrid', '马德里', C),
          ('place.seville', 1808, 1810, 'Seville, seat of the Supreme Central Junta', '塞维利亚，最高中央洪他驻地', C), ('place.cadiz', 1810, 1813, 'Cádiz, seat of the Regency and the Cortes', '加的斯，摄政会议与议会驻地', C),
          ('place.madrid', 1813, 1873, 'Madrid', '马德里', C)],
    ARA: [('place.zaragoza', 1162, 1716, 'Zaragoza, capital of the Kingdom of Aragon and coronation city; the court was itinerant', '萨拉戈萨，阿拉贡王国之都与加冕之城；宫廷巡行', PR),
          ('place.barcelona', 1162, 1716, 'Barcelona, seat of the count-kings\' palace and of the Generalitat', '巴塞罗那，伯爵—国王之王宫与自治政府驻地', PR)],
    MAJ: [('place.perpignan', 1276, 1286, 'Perpignan, the royal palace', '佩皮尼昂，王宫所在', C), ('place.perpignan', 1295, 1344, 'Perpignan, the royal palace', '佩皮尼昂，王宫所在', C),
          ('place.palma', 1276, 1286, 'Palma (Ciutat de Mallorca)', '帕尔马（马略卡城）', C), ('place.palma', 1295, 1344, 'Palma (Ciutat de Mallorca)', '帕尔马（马略卡城）', C)]}
for pid_, caps in CAPS.items():
    for i, (pl, a_, b_, nen, nzh, cert) in enumerate(caps):
        A(pid_, 'capital', pl, 'seat', a_, b_, nen, nzh, primary=T if i == 0 else F, cert=cert, src={POR: SP_, CAS: SE_, ARA: SE_, MAJ: SE_}[pid_])

# ------------------------------------------------------------------ 5. names, relations
for pid_, typ, en, zh, s, e, nen, nzh, src in [
        (POR, 'official', 'Reino de Portugal e dos Algarves', '葡萄牙及阿尔加维王国', 1249, 1815, 'The style "Kingdom of Portugal and the Algarve" from the conquest of the Algarve', '自征服阿尔加维起之称号“葡萄牙及阿尔加维王国”', SP_),
        (POR, 'official', 'United Kingdom of Portugal, Brazil and the Algarves', '葡萄牙、巴西和阿尔加维联合王国', 1815, 1822, 'Brazil raised to a kingdom (16 December 1815) until its independence', '巴西升为王国（1815年12月16日）至其独立', SP_),
        (POR, 'official', 'Reino de Portugal e dos Algarves', '葡萄牙及阿尔加维王国', 1822, 1910, 'The style resumed after Brazil\'s independence', '巴西独立后恢复之称号', SP_),
        (ARA, 'official', 'Corona de Aragón', '阿拉贡王冠', 1162, 1716, 'The Spanish name; Catalan Corona d\'Aragó', '西班牙语名称；加泰罗尼亚语作Corona d\'Aragó', SE_),
        (MAJ, 'official', 'Regne de Mallorca', '马略卡王国（加泰罗尼亚语名）', 1276, 1286, 'The Catalan name; Latin Regnum Maioricarum', '加泰罗尼亚语名称；拉丁语作Regnum Maioricarum', SE_),
        (MAJ, 'official', 'Regne de Mallorca', '马略卡王国（加泰罗尼亚语名）', 1295, 1344, 'The Catalan name; Latin Regnum Maioricarum', '加泰罗尼亚语名称；拉丁语作Regnum Maioricarum', SE_)]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

d.delete_relation(MAJ, ARA, 'vassal_of', '1279', reason='split at the gap (V10): one row per span', source=SE_)
REL = [((MAJ, ARA, 'vassal_of'), dict(start='1279', end='1286', certainty=C, source=SE_, note_en='Treaty of Perpignan: homage for the kingdom, own succession, laws and army kept',
                                       note_zh='佩皮尼昂条约：就王国行臣礼，保有自身继承、法律与军队')),
       ((MAJ, ARA, 'vassal_of'), dict(start='1295', end='1344', certainty=C, source=SE_, note_en='Homage renewed after the Treaty of Anagni (Argilers, 1298); refused by James III in 1342',
                                       note_zh='阿纳尼条约后重行臣礼（阿热莱斯，1298年）；海梅三世1342年拒之')),
       ((MAJ, ARA, 'merged_into'), dict(start='1344', certainty=C, source=SE_, note_en='Peter IV annexed the kingdom to the Crown of Aragon (29 March 1344)', note_zh='佩德罗四世将王国并入阿拉贡王冠（1344年3月29日）'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²; colonies counted, §7b)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **{**G, **kw})
KP, PE, CC_, SPE, CA, KM = 'Kingdom of Portugal', '(Portuguese Empire)', 'Crown of Castile', '(Spanish Empire)', 'Crown of Aragon', 'Kingdom of Majorca'
AR_EST = ('Aragon, Catalonia, Valencia, Majorca, Roussillon and Cerdanya; Sicily, Sardinia and Naples, separate kingdoms in personal union, left out; estimate',
          '阿拉贡、加泰罗尼亚、巴伦西亚、马略卡、鲁西永与塞尔达尼亚；西西里、撒丁与那不勒斯为共主邦联下之独立王国，不计；估计')
MEAS = {
  POR: [MG(86.4, 1245, KP, '1241–1249', 0.8, 1245, 'the kingdom before the Algarve', '征服阿尔加维前之王国'),
        MG(91.91, 1300, KP, '1250–1414', 1.2, 1340, 'before the Black Death', '黑死病之前'),
        MG(108.99, 1494, KP, '1492–1496', 1.1, 1490, 'with Madeira, the Azores and Ceuta', '含马德拉、亚速尔与休达'),
        MG(588.67, 1580, PE, '1579–1581', 1.6, 1570, 'with the colonies and factories', '含殖民地与商馆'),
        MG(1089.93, 1640, PE, '1640–1641', 2.2, 1620, 'with Brazil and the Asian and African posts', '含巴西及亚非据点'),
        MG(1462.68, 1706, PE, '1706–1708', 2.6, 1700, 'with Brazil', '含巴西'),
        MG(6675.3, 1776, PE, '1775–1777', 4.5, 1770, 'Portugal about 2.8 million and Brazil about 1.7 million', '葡萄牙约280万，巴西约170万'),
        MG(8031.61, 1806, PE, '1805–1808', 6.0, 1800, 'Portugal and Brazil about 3 million each', '葡萄牙与巴西各约300万'),
        MG(8210.74, 1820, PE, '1820–1823', 6.8, 1819, 'Brazil\'s count of 1819 (3.6 million) with Portugal', '巴西1819年统计（360万）与葡萄牙'),
        MG(8210.74, 1821, PE, '1820–1823', 7.0, 1821, 'with Brazil until 1822', '含巴西至1822年'),
        MG(216.47, 1825, PE, '1824–1833', 3.6, 1825, 'without Brazil', '不含巴西'),
        MG(216.47, 1827, PE, '1824–1833', 3.65, 1827, 'without Brazil', '不含巴西'),
        MG(216.61, 1834, PE, '1834–1835', 3.7, 1830, 'without Brazil', '不含巴西'),
        MG(216.61, 1840, PE, '1834–1835', 4.2, 1850, 'Portugal 3.5 million (1841) and the colonies', '葡萄牙350万（1841年）与殖民地'),
        MG(1450.59, 1890, PE, '1890–1894', 8.0, 1890, 'Portugal 5.0 million (census of 1890) and the African colonies', '葡萄牙500万（1890年普查）与非洲殖民地'),
        MG(1965.87, 1905, PE, '1900–1907', 13.0, 1910, 'Portugal 6.0 million (census of 1911) and the colonies', '葡萄牙600万（1911年普查）与殖民地')],
  CAS: [MG(354.31, 1255, CC_, '1250–1259', 3.5, 1280, 'Castile and León with Andalusia', '含安达卢西亚之卡斯蒂利亚与莱昂'),
        MG(369.6, 1365, CC_, '1363–1374', 4.0, 1340, 'before the Black Death', '黑死病之前'),
        MG(369.6, 1370, CC_, '1363–1374', 3.8, 1470, 'the 15th century', '15世纪'),
        MG(535.55, 1515, CC_, '1512–1515', 4.8, 1500, 'Castile with Granada, Navarre and the first Indies', '含格拉纳达、纳瓦拉与最初西印度之卡斯蒂利亚'),
        MG(7201.5, 1597, SPE, '1595–1599', 17.0, 1590, 'Castile about 6.5 million and the Indies; the layer draws the Aragonese realms and, 1580–1640, Portugal with Castile', '卡斯蒂利亚约650万及西印度；该图层将阿拉贡诸王国及1580—1640年之葡萄牙与卡斯蒂利亚合绘'),
        MG(7922.17, 1630, SPE, '1629–1631', 18.0, 1620, 'with the Indies; the layer includes Portugal (Iberian Union)', '含西印度；该图层含葡萄牙（伊比利亚联盟）'),
        MG(7563.47, 1700, SPE, '1700–1701', 18.5, 1700, 'with the Indies', '含西印度'),
        MG(7663.47, 1742, SPE, '1741–1743', 20.0, 1740, 'Spain and the Indies', '西班牙与西印度'),
        MG(11796.87, 1806, SPE, '1806', 29.0, 1800, 'Spain 10.5 million (census of 1797), the Indies and the Philippines', '西班牙1050万（1797年普查）、西印度与菲律宾'),
        MG(11795.53, 1808, SPE, '1807–1808', 28.5, 1810, 'the patriot provinces with the Indies', '爱国派诸省及西印度'),
        MG(8998.53, 1815, SPE, '1815–1819', 26.0, 1815, 'losses in America', '失美洲部分'),
        MG(8326.53, 1820, SPE, '1820–1821', 25.0, 1820, 'before the independence of Mexico and Peru', '墨西哥与秘鲁独立之前'),
        MG(2477.97, 1823, SPE, '1822–1823', 15.5, 1833, 'Spain 12 million, Cuba, Puerto Rico and the Philippines', '西班牙1200万、古巴、波多黎各与菲律宾'),
        MG(982.82, 1840, SPE, '1840–1852', 17.0, 1843, 'Spain and the remaining colonies', '西班牙与余存殖民地'),
        MG(1036.86, 1862, SPE, '1861–1872', 21.5, 1860, 'Spain 15.6 million (census of 1860), Cuba, Puerto Rico and the Philippines', '西班牙1560万（1860年普查）、古巴、波多黎各与菲律宾'),
        MG(1036.86, 1870, SPE, '1861–1872', 22.5, 1870, 'Spain and the colonies', '西班牙与殖民地')],
  ARA: [MG(104.58, 1270, CA, '1260–1278', 0.9, 1270, 'with Majorca and Valencia', '含马略卡与巴伦西亚'),
        M(107, 1290, 'Aragon, Catalonia and Valencia with the islands under Aragonese rule (1286–1295); Sicily and Sardinia left out; estimate',
          '阿拉贡、加泰罗尼亚与巴伦西亚及阿拉贡治下之群岛（1286—1295年）；西西里与撒丁不计；估计', 1.1, 1300, 'before the Black Death', '黑死病之前'),
        M(112, 1350, *AR_EST, 1.0, 1340, 'before the Black Death; about 0.8 million by 1400', '黑死病之前；1400年约80万'),
        M(112, 1450, *AR_EST, 0.9, 1450, 'Catalonia in decline, Valencia growing', '加泰罗尼亚衰退，巴伦西亚增长'),
        M(112, 1500, *AR_EST, 0.95, 1500, 'about 1500', '约1500年'),
        M(112, 1600, *AR_EST, 1.3, 1600, 'before the expulsion of the Moriscos', '驱逐摩里斯科人之前'),
        M(112, 1640, *AR_EST, 1.2, 1650, 'war and plague; Roussillon lost in 1659', '战争与瘟疫；1659年失鲁西永'),
        M(108, 1700, 'the realms after the loss of Roussillon; estimate', '失鲁西永后之诸王国；估计', 1.45, 1700, 'about 1700', '约1700年'),
        M(108, 1705, 'the realms after the loss of Roussillon; estimate (Cliopatria "Pro-Habsburg Spain" 1706–1708, 107.6, the part held for Charles III)',
          '失鲁西永后之诸王国；估计（Cliopatria“Pro-Habsburg Spain”1706—1708年，10.76万，为奉卡洛斯三世之部分）', 1.5, 1710, 'about 1710', '约1710年')],
  MAJ: [MG(12.51, 1279, KM, '1279–1304', 0.18, 1279, 'the islands, Roussillon, Cerdanya and Montpellier', '群岛、鲁西永、塞尔达尼亚与蒙彼利埃'),
        MG(12.51, 1285, KM, '1279–1304', 0.2, 1285, 'the same lands', '同上诸地'),
        MG(13.5, 1310, KM, '1305–1332', 0.22, 1310, 'the restored kingdom', '复国后之王国'),
        MG(13.5, 1340, KM, '1333–1343', 0.21, 1340, 'before the Black Death', '黑死病之前')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
SIC, NAP_A, LEON, ENG, MAR, FR_R = 'P00521', 'P00609', 'P00304', 'P00487', 'P00587', 'P00949'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # Portugal
    ('Battle of São Mamede', '圣马梅德之战', 'evt.battle', 1128, 1128, [(POR, 'party', ST_)], 'Afonso Henriques defeated the party of his mother Theresa and Fernão Peres de Trava near Guimarães (24 June 1128) and took the county.',
     '阿方索·恩里克斯于吉马良斯附近击败其母特雷莎与费尔南·佩雷斯·德特拉瓦一派（1128年6月24日），夺得伯国。', dict(source=SPB, wikidata='Q2733432')),
    ('Battle of Ourique', '欧里基战役', 'evt.battle', 1139, 1139, [(POR, 'party', '')], 'Afonso Henriques defeated an Almoravid army (25 July 1139) and took the title of king.', '阿方索·恩里克斯击败穆拉比特军（1139年7月25日）并称王。',
     dict(source=SP_, wikidata='Q1328537')),
    ('Treaty of Zamora', '萨莫拉条约', 'evt.treaty', 1143, 1143, [(POR, 'party', ''), (LEON, 'party', '')], 'Alfonso VII of León recognised Afonso Henriques as king (5 October 1143).', '莱昂之阿方索七世承认阿方索·恩里克斯为国王（1143年10月5日）。',
     dict(source=SP_, wikidata='Q2745374')),
    ('Siege of Lisbon', '围攻里斯本', 'evt.siege', 1147, 1147, [(POR, 'party', '')], 'Afonso I took Lisbon with crusaders bound for the Holy Land (1 July – 25 October 1147).', '阿方索一世借道往圣地之十字军攻取里斯本（1147年7月1日—10月25日）。',
     dict(source=SP_, wikidata='Q815177')),
    ('Portuguese conquest of the Algarve', '葡萄牙征服阿尔加维', 'evt.invasion', 1238, 1249, [(POR, 'party', PH_)], 'The Order of Santiago and then Afonso III took the Algarve; Faro, Loulé and Albufeira fell in 1249.',
     '圣地亚哥骑士团继以阿方索三世攻取阿尔加维；1249年取法鲁、洛莱与阿尔布费拉。', dict(source=SP_, wikidata='Q122639684')),
    ('1383–1385 Portuguese interregnum', '1383—1385年葡萄牙空位期', 'evt.civil_war', 1383, 1385, [(POR, 'party', PH_), (CAS, 'party', '')],
     'After Ferdinand I\'s death the supporters of Beatrice and John I of Castile fought the Master of Aviz, whom the Cortes of Coimbra elected king (6 April 1385).',
     '斐迪南一世卒后，贝亚特丽斯与卡斯蒂利亚胡安一世之拥护者与阿维斯大团长相争，科英布拉议会选立后者为王（1385年4月6日）。', dict(source=SPB, wikidata='Q2105495')),
    ('Battle of Aljubarrota', '阿尔茹巴罗塔战役', 'evt.battle', 1385, 1385, [(POR, 'party', ''), (CAS, 'party', '')], 'John I and Nuno Álvares Pereira defeated John I of Castile (14 August 1385).',
     '若昂一世与努诺·阿尔瓦雷斯·佩雷拉击败卡斯蒂利亚之胡安一世（1385年8月14日）。', dict(source=SP_, wikidata='Q1341972')),
    ('Treaty of Windsor (1386)', '1386年温莎条约', 'evt.treaty', 1386, 1386, [(POR, 'party', ''), (ENG, 'party', '')], 'The perpetual alliance of Portugal and England (9 May 1386).', '葡萄牙与英格兰之永久同盟（1386年5月9日）。',
     dict(source=SP_, wikidata='Q717346')),
    ('Portuguese conquest of Ceuta', '葡萄牙攻占休达', 'evt.invasion', 1415, 1415, [(POR, 'party', ''), (MAR, 'affected', '')], 'John I took Ceuta from the Marinids (21 August 1415), the first Portuguese conquest in Africa.',
     '若昂一世自马林王朝手中攻占休达（1415年8月21日），为葡萄牙在非洲之首次征服。', dict(source=SP_, wikidata='Q2888296')),
    ('Battle of Alfarrobeira', '阿尔法罗贝拉战役', 'evt.battle', 1449, 1449, [(POR, 'party', '')], 'Afonso V\'s army defeated and killed his uncle and former regent Peter of Coimbra (20 May 1449).',
     '阿方索五世之军击败并杀其叔、前摄政科英布拉的佩德罗（1449年5月20日）。', dict(source=SP_, wikidata='Q2887822')),
    ('War of the Castilian Succession', '卡斯蒂利亚王位继承战争', 'evt.war', 1475, 1479, [(CAS, 'party', ''), (POR, 'party', ''), (ARA, 'party', '')],
     'Afonso V of Portugal backed Joanna la Beltraneja against Isabella I and Ferdinand; ended by the Treaty of Alcáçovas.', '葡萄牙之阿方索五世支持贝尔特兰的胡安娜对抗伊莎贝拉一世与斐迪南；以阿尔卡索瓦什和约告终。',
     dict(source=SEB, wikidata='Q282135')),
    ('Treaty of Alcáçovas', '阿尔卡索瓦什和约', 'evt.treaty', 1479, 1479, [(POR, 'party', ''), (CAS, 'party', '')], 'Peace between Portugal and Castile, dividing the Atlantic (4 September 1479).', '葡萄牙与卡斯蒂利亚之和约，划分大西洋（1479年9月4日）。',
     dict(source=SP_, wikidata='Q593355')),
    ('Treaty of Tordesillas', '托德西利亚斯条约', 'evt.treaty', 1494, 1494, [(POR, 'party', ''), (CAS, 'party', '')], 'Portugal and Castile divided the newly found lands along a meridian (7 June 1494).',
     '葡萄牙与卡斯蒂利亚沿一经线划分新发现之土地（1494年6月7日）。', dict(source=SP_, wikidata='Q180897')),
    ('Battle of Alcácer Quibir', '三王战役', 'evt.battle', 1578, 1578, [(POR, 'party', '')], 'King Sebastian\'s army was destroyed in Morocco and he was killed (4 August 1578), leaving no heir.', '塞巴斯蒂昂国王之军于摩洛哥覆没，国王战死（1578年8月4日），无嗣。',
     dict(source=SP_, wikidata='Q1121532')),
    ('War of the Portuguese Succession', '葡萄牙王位继承战争', 'evt.war', 1580, 1583, [(POR, 'party', PH_), (CAS, 'party', '')], 'Philip II\'s army under Alba defeated António of Crato at Alcântara (1580); the Azores held out until 1583.',
     '腓力二世之军在阿尔瓦率领下于阿尔坎塔拉败克拉图的安东尼奥（1580年）；亚速尔坚守至1583年。', dict(source=SPB, wikidata='Q3298746')),
    ('Portuguese Restoration War', '葡萄牙王政复辟战争', 'evt.war', 1640, 1668, [(POR, 'party', PH_), (CAS, 'party', '')], 'The war that followed the revolution of 1 December 1640, won at Ameixial (1663) and Montes Claros (1665).',
     '1640年12月1日革命后之战争，以阿梅希亚尔（1663年）与蒙特斯克拉罗斯（1665年）之胜告终。', dict(source=SPB, wikidata='Q1501724')),
    ('Treaty of Lisbon (1668)', '里斯本条约（1668年）', 'evt.treaty', 1668, 1668, [(POR, 'party', ''), (CAS, 'party', '')], 'Spain recognised the independence of Portugal (13 February 1668).', '西班牙承认葡萄牙独立（1668年2月13日）。',
     dict(source=SP_, wikidata='Q1456443')),
    ('Methuen Treaty', '梅休因条约', 'evt.treaty', 1703, 1703, [(POR, 'party', ''), (ENG, 'party', '')], 'The military and commercial treaties with England (1703), wine for cloth.', '与英格兰之军事与通商条约（1703年），以葡萄酒换呢绒。',
     dict(source=SP_, wikidata='Q1435156')),
    ('1755 Lisbon earthquake', '1755年里斯本大地震', 'evt.natural_disaster', 1755, 1755, [(POR, 'affected', ''), (CAS, 'affected', '')], 'The earthquake, tsunami and fire that destroyed most of Lisbon (1 November 1755).',
     '摧毁里斯本大部之地震、海啸与大火（1755年11月1日）。', dict(source=SP_, wikidata='Q191055')),
    ('Invasion of Portugal (1807)', '法西联军入侵葡萄牙（1807年）', 'evt.invasion', 1807, 1807, [(POR, 'affected', PH_), (FREMP, 'party', ''), (CAS, 'party', '')],
     'Junot\'s French and Spanish army occupied Lisbon (30 November 1807) as the court sailed for Brazil.', '朱诺之法西联军占领里斯本（1807年11月30日），宫廷航往巴西。', dict(source=SPB, wikidata='Q3402214')),
    ('Peninsular War', '半岛战争', 'evt.war', 1807, 1814, [(POR, 'party', ''), (CAS, 'party', PH_), (FREMP, 'party', ''), (UK, 'party', '')],
     'Spain, Portugal and Britain against Napoleon\'s France, from the invasion of Portugal to the battles in southern France (1814).', '西班牙、葡萄牙与英国对抗拿破仑之法国，自入侵葡萄牙至法国南部诸战（1814年）。',
     dict(source=SEB, wikidata='Q152499')),
    ('Liberal Revolution of 1820', '1820年葡萄牙自由革命', 'evt.revolution', 1820, 1820, [(POR, 'party', PH_)], 'The garrison of Porto rose for a constitution (24 August 1820) and called the Cortes.', '波尔图驻军为宪法起事（1820年8月24日）并召集议会。',
     dict(source=SPB, wikidata='Q1822923')),
    ('Independence of Brazil', '巴西独立', 'evt.independence', 1822, 1822, [(POR, 'affected', ''), (BRA, 'party', '')], 'Prince Peter proclaimed the independence of Brazil (7 September 1822); Portugal recognised it in 1825.',
     '佩德罗王子宣布巴西独立（1822年9月7日）；葡萄牙于1825年承认。', dict(source=SP_, wikidata='Q1548600')),
    ('Vilafrancada', '维拉弗兰卡达政变', 'evt.coup', 1823, 1823, [(POR, 'party', PH_)], 'Prince Miguel\'s rising at Vila Franca de Xira (27 May 1823) ended the constitutional regime.', '米格尔王子于维拉弗兰卡德希拉起事（1823年5月27日），终结立宪政体。',
     dict(source=SP_, wikidata='Q3558365')),
    ('Constitutional Charter of 1826', '1826年宪章', 'evt.constitution', 1826, 1826, [(POR, 'party', PH_)], 'The charter granted by Peter IV (29 April 1826), in force 1826–1828, 1834–1836 and 1842–1910.',
     '佩德罗四世所颁之宪章（1826年4月29日），施行于1826—1828、1834—1836与1842—1910年。', dict(source=SP_, wikidata='Q355503')),
    ('Liberal Wars', '自由战争', 'evt.civil_war', 1828, 1834, [(POR, 'party', PH_)], 'The civil war between the absolutists of Miguel I and the liberals of Maria II and Peter.', '米格尔一世之专制派与玛丽亚二世及佩德罗之自由派间之内战。',
     dict(source=SPB, wikidata='Q1237867')),
    ('Concession of Evoramonte', '埃武拉蒙特协定', 'evt.treaty', 1834, 1834, [(POR, 'party', PH_)], 'Miguel I surrendered and went into exile (26 May 1834), ending the civil war.', '米格尔一世投降出亡（1834年5月26日），内战结束。',
     dict(source=SP_, wikidata='Q2822845')),
    ('Revolution of Maria da Fonte', '玛丽亚·达·丰特革命', 'evt.revolt', 1846, 1846, [(POR, 'party', '')], 'A popular rising in the Minho against Costa Cabral (spring 1846), followed by the Patuleia civil war (1846–1847).',
     '米尼奥反对科斯塔·卡布拉尔之民众起义（1846年春），继以帕图莱亚内战（1846—1847年）。', dict(source=SP_, wikidata='Q760027')),
    ('Saldanha\'s rising of 1851', '1851年萨尔达尼亚起事', 'evt.coup', 1851, 1851, [(POR, 'party', PH_)], 'Marshal Saldanha\'s military rising (1 May 1851) overthrew Costa Cabral and opened the Regeneração.',
     '萨尔达尼亚元帅之军事起事（1851年5月1日）推翻科斯塔·卡布拉尔，开启复兴时期。', dict(source=SP_)),
    ('1890 British Ultimatum', '1890年英国最后通牒', 'evt.treaty', 1890, 1890, [(POR, 'affected', PH_), (UK, 'party', '')],
     'Britain demanded the withdrawal of Portuguese forces between Angola and Mozambique (11 January 1890); Portugal yielded, and the treaty of 1891 fixed the borders.',
     '英国要求葡萄牙撤出安哥拉与莫桑比克之间之军队（1890年1月11日）；葡萄牙让步，1891年条约划定边界。', dict(source=SP_, wikidata='Q3320778')),
    ('Lisbon Regicide', '里斯本弑君案', 'evt.assassination', 1908, 1908, [(POR, 'affected', '')], 'King Carlos I and Crown Prince Luís Filipe were shot in Lisbon (1 February 1908).', '国王卡洛斯一世与王储路易斯·菲利佩于里斯本遭枪杀（1908年2月1日）。',
     dict(source=SP_, wikidata='Q2665185')),
    ('5 October 1910 revolution', '1910年10月5日革命', 'evt.revolution', 1910, 1910, [(POR, 'affected', EN_), (REPPT, 'party', '')], 'The republican revolution in Lisbon deposed Manuel II (5 October 1910).',
     '里斯本共和革命废黜曼努埃尔二世（1910年10月5日）。', dict(source=SPB, wikidata='Q638903')),
    # Castile and Spain
    ('Treaty of Almizra', '阿尔米斯拉条约', 'evt.treaty', 1244, 1244, [(ARA, 'party', ''), (CAS, 'party', '')], 'James I and the infante Alfonso of Castile fixed the border between Valencia and Murcia (26 March 1244).',
     '海梅一世与卡斯蒂利亚王子阿方索划定巴伦西亚与穆尔西亚之界（1244年3月26日）。', dict(source=SE_, wikidata='Q2984671')),
    ('Castilian Civil War (1351–1369)', '卡斯蒂利亚内战（1351—1369年）', 'evt.civil_war', 1351, 1369, [(CAS, 'party', ''), (ARA, 'party', '')],
     'The war between Peter I and his half-brother Henry of Trastámara, with English and French armies, ending at Montiel.', '佩德罗一世与其异母兄特拉斯塔马拉的恩里克之战，英法军队参与，以蒙铁尔之战告终。', dict(source=SEB)),
    ('Battle of Nájera', '纳赫拉战役', 'evt.battle', 1367, 1367, [(CAS, 'party', '')], 'Peter I and Edward the Black Prince defeated Henry of Trastámara (3 April 1367).', '佩德罗一世与黑太子爱德华击败特拉斯塔马拉的恩里克（1367年4月3日）。',
     dict(source=SE_, wikidata='Q1631158')),
    ('Battle of Montiel', '蒙铁尔之战', 'evt.battle', 1369, 1369, [(CAS, 'party', PH_)], 'Henry of Trastámara and Du Guesclin defeated Peter I (14 March 1369); Henry killed Peter on 23 March.', '特拉斯塔马拉的恩里克与杜·盖克兰击败佩德罗一世（1369年3月14日）；3月23日恩里克杀佩德罗。',
     dict(source=SE_, wikidata='Q922200')),
    ('Alhambra Decree', '阿尔罕布拉法令', 'evt.religious', 1492, 1492, [(CAS, 'party', ''), (ARA, 'party', '')], 'The Catholic Monarchs ordered the expulsion of the Jews who would not convert (31 March 1492).', '天主教双王下令驱逐不愿改宗之犹太人（1492年3月31日）。',
     dict(source=SEB, wikidata='Q1061030')),
    ('Revolt of the Brotherhoods', '兄弟会起义', 'evt.revolt', 1519, 1523, [(ARA, 'affected', '')], 'The guilds of Valencia and Majorca rose against the nobility (the Germanies) and were crushed.', '巴伦西亚与马略卡之行会反抗贵族（兄弟会），遭镇压。',
     dict(source=SE_, wikidata='Q3098752')),
    ('Revolt of the Comuneros', '公社起义', 'evt.revolt', 1520, 1522, [(CAS, 'affected', '')], 'The Castilian towns rose against Charles I\'s government and were defeated at Villalar (23 April 1521).', '卡斯蒂利亚诸城反抗查理一世之政府，败于比利亚拉尔（1521年4月23日）。',
     dict(source=SEB, wikidata='Q151663')),
    ('Alterations of Aragon', '阿拉贡骚乱', 'evt.revolt', 1591, 1592, [(ARA, 'affected', '')], 'Zaragoza rose to protect Antonio Pérez under the fueros; Philip II\'s army entered and the Justicia was executed.', '萨拉戈萨依特权法保护安东尼奥·佩雷斯而起事；腓力二世之军入城，大法官被处决。',
     dict(source=SE_, wikidata='Q3572847')),
    ('Expulsion of the Moriscos', '驱逐摩里斯科人', 'evt.religious', 1609, 1614, [(CAS, 'party', ''), (ARA, 'affected', '')], 'About 300,000 Moriscos were expelled, a third of them from Valencia.', '约30万摩里斯科人被逐，三分之一来自巴伦西亚。',
     dict(source=SEB, wikidata='Q2345573')),
    ('Reapers\' War', '收割者战争', 'evt.war', 1640, 1659, [(ARA, 'party', PH_), (CAS, 'party', ''), (FRA, 'party', '')], 'The revolt of Catalonia against Philip IV, which put it under French rule (1641–1652); ended by the Peace of the Pyrenees.',
     '加泰罗尼亚反抗腓力四世，使其归法国统治（1641—1652年）；以比利牛斯和约告终。', dict(source=SEB, wikidata='Q1348955')),
    ('Siege of Barcelona (1705)', '巴塞罗那围城战（1705年）', 'evt.siege', 1705, 1705, [(ARA, 'party', PH_), (CAS, 'party', '')], 'The allies took Barcelona for Archduke Charles (October 1705); Catalonia, Valencia and Aragon recognised him.',
     '同盟军为卡洛斯大公攻取巴塞罗那（1705年10月）；加泰罗尼亚、巴伦西亚与阿拉贡承认之。', dict(source=SEB, wikidata='Q638462')),
    ('Battle of Almansa', '阿尔曼萨之战', 'evt.battle', 1707, 1707, [(ARA, 'party', ''), (CAS, 'party', '')], 'The Bourbon army defeated the allies (25 April 1707) and retook Valencia and Aragon.', '波旁军击败同盟军（1707年4月25日），收复巴伦西亚与阿拉贡。',
     dict(source=SE_, wikidata='Q320394')),
    ('Nueva Planta decrees', '新基本法令', 'evt.reform', 1707, 1716, [(ARA, 'affected', EN_), (CAS, 'party', '')], 'Philip V abolished the institutions and laws of Valencia and Aragon (1707), Majorca (1715) and Catalonia (1716).',
     '腓力五世废除巴伦西亚与阿拉贡（1707年）、马略卡（1715年）及加泰罗尼亚（1716年）之制度与法律。', dict(source=SEB, wikidata='Q1990620')),
    ('Siege of Barcelona (1713–1714)', '巴塞罗那围城战（1713—1714年）', 'evt.siege', 1713, 1714, [(ARA, 'party', ''), (CAS, 'party', '')], 'Barcelona resisted Philip V\'s army after the allies left and fell on 11 September 1714.',
     '同盟撤离后巴塞罗那抵抗腓力五世之军，1714年9月11日陷落。', dict(source=SEB, wikidata='Q688436')),
    ('Esquilache Riots', '埃斯基拉切暴动', 'evt.revolt', 1766, 1766, [(CAS, 'affected', '')], 'Riots in Madrid and other towns forced Charles III to dismiss his minister Esquilache (March 1766).', '马德里等城之暴动迫使卡洛斯三世罢免大臣埃斯基拉切（1766年3月）。',
     dict(source=SE_, wikidata='Q1883498')),
    ('Battle of Trafalgar', '特拉法加海战', 'evt.battle', 1805, 1805, [(CAS, 'party', ''), (FREMP, 'party', ''), (UK, 'party', '')], 'Nelson\'s fleet destroyed the Franco-Spanish fleet (21 October 1805).', '纳尔逊之舰队歼灭法西联合舰队（1805年10月21日）。',
     dict(source=SE_, wikidata='Q171416')),
    ('Tumult of Aranjuez', '阿兰胡埃斯兵变', 'evt.revolt', 1808, 1808, [(CAS, 'party', '')], 'A riot at Aranjuez brought down Godoy and forced Charles IV to abdicate for Ferdinand VII (17–19 March 1808).', '阿兰胡埃斯之骚乱推翻戈多伊，迫使卡洛斯四世让位于斐迪南七世（1808年3月17—19日）。',
     dict(source=SE_, wikidata='Q3178811')),
    ('Abdications of Bayonne', '巴约讷退位', 'evt.succession', 1808, 1808, [(CAS, 'affected', ''), (FREMP, 'party', '')], 'Napoleon obtained the renunciation of the crown by Ferdinand VII and Charles IV (May 1808) and gave it to Joseph.',
     '拿破仑迫使斐迪南七世与卡洛斯四世放弃王位（1808年5月），以之授约瑟夫。', dict(source=SEB, wikidata='Q2821316')),
    ('Dos de Mayo Uprising', '五月二日起义', 'evt.revolt', 1808, 1808, [(CAS, 'party', '')], 'Madrid rose against the French (2 May 1808), the start of the war of independence.', '马德里反抗法军（1808年5月2日），独立战争之始。',
     dict(source=SE_, wikidata='Q181146')),
    ('Battle of Bailén', '拜伦之战', 'evt.battle', 1808, 1808, [(CAS, 'party', ''), (FREMP, 'party', '')], 'Castaños\'s Spanish army forced Dupont\'s corps to surrender (19–22 July 1808).', '卡斯塔尼奥斯之西班牙军迫杜邦军团投降（1808年7月19—22日）。',
     dict(source=SE_, wikidata='Q1364346')),
    ('Spanish Constitution of 1812', '1812年西班牙宪法', 'evt.constitution', 1812, 1812, [(CAS, 'party', '')], 'The constitution of the Cortes of Cádiz (19 March 1812), annulled in 1814 and restored 1820–1823.', '加的斯议会之宪法（1812年3月19日），1814年废止，1820—1823年恢复。',
     dict(source=SEB, wikidata='Q1421412')),
    ('Treaty of Valençay', '瓦朗赛条约', 'evt.treaty', 1813, 1813, [(CAS, 'party', ''), (FREMP, 'party', '')], 'Napoleon restored the crown to Ferdinand VII (11 December 1813).', '拿破仑将王位归还斐迪南七世（1813年12月11日）。',
     dict(source=SE_, wikidata='Q370922')),
    ('Riego\'s pronunciamiento', '列戈起义', 'evt.coup', 1820, 1820, [(CAS, 'party', PH_)], 'Rafael del Riego\'s expeditionary army proclaimed the Constitution of 1812 (1 January 1820); the king swore to it on 9 March.',
     '拉斐尔·德列戈之远征军宣布恢复1812年宪法（1820年1月1日）；国王于3月9日宣誓遵守。', dict(source=SEB)),
    ('Hundred Thousand Sons of Saint Louis', '圣路易十万子弟', 'evt.invasion', 1823, 1823, [(CAS, 'affected', PH_), (FR_R, 'party', '')], 'The French army sent by Louis XVIII restored Ferdinand VII\'s absolute power (April–October 1823).',
     '路易十八所遣之法军恢复斐迪南七世之专制权力（1823年4—10月）。', dict(source=SEB, wikidata='Q1450594')),
    ('First Carlist War', '第一次卡洛斯战争', 'evt.civil_war', 1833, 1840, [(CAS, 'party', '')], 'The war of Infante Carlos\'s supporters against Isabella II\'s government, decided by the Convention of Vergara.', '卡洛斯王子之拥护者对伊莎贝拉二世政府之战，以贝尔加拉协定告终。',
     dict(source=SEB, wikidata='Q2341073')),
    ('Spanish Royal Statute of 1834', '1834年王国法令', 'evt.constitution', 1834, 1834, [(CAS, 'party', PH_)], 'Maria Christina\'s charter creating a two-chamber Cortes (in force 10 April 1834).', '玛丽亚·克里斯蒂娜所颁设两院制议会之宪章（1834年4月10日施行）。',
     dict(source=SEB, wikidata='Q545977')),
    ('Spanish Constitution of 1837', '1837年西班牙宪法', 'evt.constitution', 1837, 1837, [(CAS, 'party', '')], 'The progressive constitution (18 June 1837).', '进步派宪法（1837年6月18日）。', dict(source=SE_, wikidata='Q1814484')),
    ('Convention of Vergara', '贝尔加拉协定', 'evt.treaty', 1839, 1839, [(CAS, 'party', '')], 'Espartero and the Carlist general Maroto ended the war in the north (31 August 1839).', '埃斯帕特罗与卡洛斯派将领马罗托结束北方之战（1839年8月31日）。',
     dict(source=SE_, wikidata='Q2996259')),
    ('Declaration of Isabella II\'s majority', '宣布伊莎贝拉二世成年', 'evt.succession', 1843, 1843, [(CAS, 'party', PH_)], 'After Espartero\'s fall the Cortes declared the queen of age at 13 (8 November 1843), ending the regencies.',
     '埃斯帕特罗倒台后，议会宣布女王13岁成年（1843年11月8日），摄政遂告终。', dict(source=SEB)),
    ('Spanish Constitution of 1845', '1845年西班牙宪法', 'evt.constitution', 1845, 1845, [(CAS, 'party', '')], 'The moderate constitution (23 May 1845).', '温和派宪法（1845年5月23日）。', dict(source=SE_, wikidata='Q1567593')),
    ('Hispano-Moroccan War (1859–1860)', '第一次摩洛哥战争', 'evt.war', 1859, 1860, [(CAS, 'party', '')], 'O\'Donnell\'s campaign took Tetuán (February 1860); the Treaty of Wad-Ras enlarged Ceuta.', '奥唐奈之战役取得得土安（1860年2月）；瓦德拉斯条约扩大休达。',
     dict(source=SE_, wikidata='Q1540737')),
    ('Glorious Revolution (Spain)', '西班牙光荣革命', 'evt.revolution', 1868, 1868, [(CAS, 'party', PH_)], 'The rising of Prim, Serrano and Topete deposed Isabella II (September 1868).', '普里姆、塞拉诺与托佩特之起事废黜伊莎贝拉二世（1868年9月）。',
     dict(source=SEB, wikidata='Q1540751')),
    ('Spanish Constitution of 1869', '1869年西班牙宪法', 'evt.constitution', 1869, 1869, [(CAS, 'party', '')], 'The democratic monarchical constitution with universal male suffrage (1 June 1869).', '实行成年男子普选之民主君主制宪法（1869年6月1日）。',
     dict(source=SE_, wikidata='Q1814738')),
    ('Third Carlist War', '第三次卡洛斯战争', 'evt.civil_war', 1872, 1876, [(CAS, 'party', ''), (REPES, 'party', '')], 'The rising of the supporters of Carlos VII, with a Carlist state at Estella, defeated in 1876.', '卡洛斯七世拥护者之起事，于埃斯特利亚建卡洛斯派政权，1876年失败。',
     dict(source=SE_, wikidata='Q957532')),
    ('Abdication of Amadeo I', '阿马德奥一世退位', 'evt.succession', 1873, 1873, [(CAS, 'affected', EN_), (REPES, 'party', '')], 'Amadeo I abdicated and the Cortes proclaimed the Republic (11 February 1873).', '阿马德奥一世退位，议会宣布共和国（1873年2月11日）。',
     dict(source=SEB)),
    # Crown of Aragon and Majorca
    ('Battle of Muret', '米雷之战', 'evt.battle', 1213, 1213, [(ARA, 'party', ''), (FRA, 'party', '')], 'Simon de Montfort\'s crusaders defeated and killed Peter II (12 September 1213).', '西蒙·德蒙福尔之十字军击败并杀佩德罗二世（1213年9月12日）。',
     dict(source=SE_, wikidata='Q1354080')),
    ('Conquest of Majorca', '征服马略卡', 'evt.invasion', 1229, 1231, [(ARA, 'party', '')], 'James I took Majorca from the Almohad governor (Palma fell on 31 December 1229).', '海梅一世自穆瓦希德总督手中取马略卡（帕尔马于1229年12月31日陷落）。',
     dict(source=SE_, wikidata='Q1106980')),
    ('Treaty of Corbeil (1258)', '科尔贝条约（1258年）', 'evt.treaty', 1258, 1258, [(ARA, 'party', ''), (FRA, 'party', '')], 'James I gave up his claims in Occitania and Louis IX his claim to the Catalan counties (11 May 1258).',
     '海梅一世放弃于奥克西塔尼亚之主张，路易九世放弃对加泰罗尼亚诸伯国之主张（1258年5月11日）。', dict(source=SE_, wikidata='Q175636')),
    ('Death of James I of Aragon', '阿拉贡的海梅一世之死', 'evt.succession', 1276, 1276, [(MAJ, 'party', ST_), (ARA, 'affected', '')], 'James I died at Valencia (27 July 1276); by his will Peter III took the mainland crowns and James II Majorca.',
     '海梅一世卒于巴伦西亚（1276年7月27日）；依其遗嘱，佩德罗三世得大陆诸王冠，海梅二世得马略卡。', dict(source=SE_)),
    ('Treaty of Perpignan (1279)', '佩皮尼昂条约（1279年）', 'evt.treaty', 1279, 1279, [(MAJ, 'party', PH_), (ARA, 'party', '')], 'James II of Majorca did homage to his brother Peter III for his kingdom (20 January 1279).',
     '马略卡之海梅二世就其王国向其兄佩德罗三世行臣礼（1279年1月20日）。', dict(source=SE_)),
    ('Sicilian Vespers', '西西里晚祷', 'evt.revolt', 1282, 1282, [(ARA, 'party', ''), (SIC, 'party', ''), (NAP_A, 'affected', '')], 'The rising at Palermo (30 March 1282) drove out the Angevins; the Sicilians offered the crown to Peter III.',
     '巴勒莫起事（1282年3月30日）逐安茹家族；西西里人以王冠奉佩德罗三世。', dict(source=SE_, wikidata='Q207327')),
    ('War of the Sicilian Vespers', '西西里晚祷战争', 'evt.war', 1282, 1302, [(ARA, 'party', ''), (NAP_A, 'party', '')], 'The war of the Crown of Aragon and Sicily against the Angevins, France and the papacy, ended by the Peace of Caltabellotta.',
     '阿拉贡王冠与西西里对安茹家族、法国与教廷之战，以卡尔塔贝洛塔和约告终。', dict(source=SE_, wikidata='Q2599340')),
    ('Aragonese conquest of Majorca (1285–1287)', '阿拉贡征服马略卡（1285—1287年）', 'evt.invasion', 1285, 1287, [(MAJ, 'affected', EN_), (ARA, 'party', '')],
     'Alfonso III took Majorca (1285–1286) and Menorca (1287) from his uncle, who had sided with France.', '阿方索三世自附法国之叔父手中取马略卡（1285—1286年）与梅诺卡（1287年）。', dict(source=SE_)),
    ('Treaty of Anagni', '阿纳尼条约', 'evt.treaty', 1295, 1295, [(MAJ, 'party', ST_), (ARA, 'party', ''), (FRA, 'party', ''), (NAP_A, 'party', '')],
     'The peace that ended the Aragonese Crusade and restored the Balearic Islands to James II of Majorca (20 June 1295).', '结束阿拉贡十字军并以巴利阿里群岛归还马略卡之海梅二世之和约（1295年6月20日）。',
     dict(source=SE_, wikidata='Q1456414')),
    ('Annexation of Majorca by Peter IV', '佩德罗四世吞并马略卡', 'evt.annexation', 1343, 1344, [(MAJ, 'affected', EN_), (ARA, 'party', '')],
     'Peter IV took Majorca (May 1343) and Roussillon and Cerdanya (July 1344) and joined the kingdom to the Crown (29 March 1344).', '佩德罗四世取马略卡（1343年5月）与鲁西永、塞尔达尼亚（1344年7月），并将王国并入王冠（1344年3月29日）。',
     dict(source=SE_)),
    ('Battle of Llucmajor', '柳克马约尔之战', 'evt.battle', 1349, 1349, [(ARA, 'party', '')], 'James III, trying to recover Majorca, was killed by Peter IV\'s army (25 October 1349).', '海梅三世欲复马略卡，为佩德罗四世之军所杀（1349年10月25日）。',
     dict(source=SE_, wikidata='Q2889149')),
    ('War of the Two Peters', '两佩德罗战争', 'evt.war', 1356, 1369, [(ARA, 'party', ''), (CAS, 'party', '')], 'The war between Peter IV of Aragon and Peter I of Castile, merged into the Castilian civil war.', '阿拉贡之佩德罗四世与卡斯蒂利亚之佩德罗一世之战，并入卡斯蒂利亚内战。',
     dict(source=SE_, wikidata='Q2664602')),
    ('Compromise of Caspe', '卡斯佩协定', 'evt.election', 1412, 1412, [(ARA, 'party', PH_)], 'Nine delegates of Aragon, Catalonia and Valencia chose Ferdinand of Antequera king (28 June 1412).', '阿拉贡、加泰罗尼亚与巴伦西亚之九名代表选立安特克拉的斐迪南为王（1412年6月28日）。',
     dict(source=SEB, wikidata='Q1541862'))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E04047', CAS, 'party', '', 'Spain fought for the Habsburgs until the Peace of the Pyrenees', '西班牙为哈布斯堡而战至比利牛斯和约'),
         ('E04049', CAS, 'party', '', 'Spain recognised the Dutch Republic at Münster (1648)', '西班牙于明斯特承认荷兰共和国（1648年）'),
         ('E04554', ARA, 'affected', '', 'Roussillon and northern Cerdanya ceded to France', '鲁西永与塞尔达尼亚北部割予法国'),
         ('E03445', CAS, 'party', '', 'The Holy League fleet under Don John of Austria', '奥地利的唐胡安统率之神圣同盟舰队'),
         ('E04249', CAS, 'party', '', 'Philip V against the Habsburg claimant', '腓力五世对抗哈布斯堡王位主张者'),
         ('E04249', ARA, 'party', '', 'The realms recognised Charles III (1705–1714)', '诸王国承认卡洛斯三世（1705—1714年）'),
         ('E04249', POR, 'party', '', 'Portugal joined the Grand Alliance (1703)', '葡萄牙加入大同盟（1703年）'),
         ('E04557', CAS, 'party', '', 'Spain gave up its European dependencies, Gibraltar and Minorca', '西班牙放弃欧洲属地、直布罗陀与梅诺卡'),
         ('E04127', CAS, 'party', '', 'Spain fought in Italy against Austria', '西班牙于意大利对抗奥地利'),
         ('E04221', CAS, 'party', '', 'Spain entered the war in 1762 and lost Florida', '西班牙1762年参战，失佛罗里达'),
         ('E04221', POR, 'party', '', 'The Franco-Spanish invasion of Portugal (1762) was repelled with British help', '法西入侵葡萄牙（1762年）得英国之助被击退')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s273_flag_check.py)
SRCF = ';'.join((W, WC))
d.add_flag(POR, start=1834, end=1910, start_precision=X, end_precision=X, commons_file='Flag of Portugal (1830–1910).svg', name_en='Blue-and-white flag',
           name_zh='蓝白旗', evidence='official', certainty=C, source=SRCF,
           note_en='The blue-and-white flag with the royal arms, decreed by the liberal regency on Terceira (18 October 1830) and the national flag of the constitutional '
           'monarchy from the liberal victory (1834) to the Republic (enwiki "Flag of Portugal", "List of Portuguese flags").',
           note_zh='饰王室纹章之蓝白旗，特塞拉岛自由派摄政会议所定（1830年10月18日），自自由派胜利（1834年）至共和国为君主立宪国之国旗（英文维基“葡萄牙国旗”“葡萄牙旗帜列表”）。')
d.add_flag(CAS, start=1843, end=1873, start_precision=X, end_precision=X, commons_file='Flag of Spain (1785–1873, 1875–1931).svg', name_en='Red-yellow flag',
           name_zh='红黄旗', evidence='official', certainty=C, source=SRCF,
           note_en='The red-yellow-red naval ensign of Charles III (1785), adopted by all the armed forces and as the national flag on land by Isabella II\'s decree of 13 '
           'October 1843 (enwiki "Flag of Spain"); earlier flags on land were royal banners and military colours (not recorded, §7c strict).',
           note_zh='卡洛斯三世之红黄红海军旗（1785年），依伊莎贝拉二世1843年10月13日之敕令为全军所用并为陆上国旗（英文维基“西班牙国旗”）；此前陆上之旗为王旗与军旗（不录，§7c严格）。')
d.add_flag(ARA, start=1162, end=1716, start_precision=CI, end_precision=X, commons_file='Royal Banner of Aragón.svg', name_en='Royal banner of Aragon (the four bars)',
           name_zh='阿拉贡王旗（四条纹）', evidence='attested', certainty=PR, source=SRCF,
           note_en='Four red pales on gold, the royal sign (senyal reial) of the kings of the Crown of Aragon, carried as their banner (raised over Valencia in 1238; enwiki '
           '"Senyera"); first on Ramon Berenguer IV\'s seal as arms (c. 1150).',
           note_zh='金底四红条，阿拉贡联合王国诸王之王家标志（王旗），用为其旗（1238年升于巴伦西亚；英文维基“四条纹旗”）；最早以纹章见于拉蒙·贝伦格尔四世之印（约1150年）。')

# ------------------------------------------------------------------ 9. administrations (W10): occupations, client states and colonies on the polities' land
AD = []
for kw in [
        dict(name_en='French occupation of Portugal (1807–1808)', name_zh='法国占领葡萄牙（1807—1808年）', type='military_occupation', start=1807, end=1808,
             admin_polity_ids=f'{FREMP};{CAS}', present_day_codes='PRT', certainty=C, source=SPB,
             note_en='Junot\'s government in Lisbon, with Spanish troops in the north and south (to February 1808), until the Convention of Cintra (August 1808); the court and the kingdom continued from Rio de Janeiro.',
             note_zh='朱诺于里斯本之统治，西班牙军驻北部与南部（至1808年2月），至辛特拉协定（1808年8月）；宫廷与王国自里约热内卢延续。'),
        dict(name_en='Kingdom of Spain under Joseph Bonaparte (1808–1813)', name_zh='约瑟夫·波拿巴治下之西班牙王国（1808—1813年）', type='client_state', start=1808, end=1813,
             admin_polity_ids=FREMP, present_day_codes='ESP', certainty=C, source=SEB,
             note_en='Napoleon\'s brother Joseph I ruled the occupied provinces from Madrid under the Bayonne Statute; the French marshals governed much of the north directly; ended by the Treaty of Valençay (recorded).',
             note_zh='拿破仑之兄何塞一世依巴约讷法令于马德里统治被占诸省；北部大半由法国元帅直辖；以瓦朗赛条约告终（另行记录）。'),
        dict(name_en='French Catalonia (1641–1652)', name_zh='法国治下之加泰罗尼亚（1641—1652年）', type='protectorate', start=1641, end=1652, admin_polity_ids=FRA,
             present_day_codes='ESP;FRA', certainty=C, source=SEB,
             note_en='Catalonia under Louis XIII and Louis XIV as counts of Barcelona, governed by French viceroys, until Barcelona surrendered to Philip IV (October 1652); Roussillon stayed French (1659).',
             note_zh='奉路易十三与路易十四为巴塞罗那伯爵之加泰罗尼亚，由法国总督治理，至巴塞罗那降于腓力四世（1652年10月）；鲁西永仍归法国（1659年）。'),
        dict(name_en='British Gibraltar', name_zh='英属直布罗陀', type='colony', start=1704, end='', admin_polity_ids=UK, present_day_codes='GIB',
             wikidata='Q1410', certainty=C, source=SE_,
             note_en='Taken by an Anglo-Dutch fleet for Archduke Charles (August 1704) and ceded to Britain by the Treaty of Utrecht (1713); a British overseas territory.',
             note_zh='英荷舰队为卡洛斯大公攻取（1704年8月），依乌得勒支和约割予英国（1713年）；英国海外领地。'),
        dict(name_en='British Minorca (1708–1756)', name_zh='英属梅诺卡（1708—1756年）', type='colony', start=1708, end=1756, admin_polity_ids=UK,
             present_day_codes='ESP', certainty=C, source=SE_, note_en='Taken for Charles III (1708), ceded by the Treaty of Utrecht (1713), until the French capture (1756).',
             note_zh='为卡洛斯三世攻取（1708年），依乌得勒支和约割让（1713年），至法国攻占（1756年）。'),
        dict(name_en='French occupation of Minorca (1756–1763)', name_zh='法国占领梅诺卡（1756—1763年）', type='military_occupation', start=1756, end=1763, admin_polity_ids=FRA,
             present_day_codes='ESP', certainty=C, source=SE_, note_en='From the fall of Fort St Philip until the Treaty of Paris returned the island to Britain.',
             note_zh='自圣腓力堡陷落至巴黎条约归还英国。'),
        dict(name_en='British Minorca (1763–1782)', name_zh='英属梅诺卡（1763—1782年）', type='colony', start=1763, end=1782, admin_polity_ids=UK,
             present_day_codes='ESP', certainty=C, source=SE_, note_en='Restored to Britain in 1763 until the Franco-Spanish capture (February 1782).', note_zh='1763年归还英国，至法西攻占（1782年2月）。'),
        dict(name_en='British occupation of Minorca (1798–1802)', name_zh='英国占领梅诺卡（1798—1802年）', type='military_occupation', start=1798, end=1802, admin_polity_ids=UK,
             present_day_codes='ESP', certainty=C, source=SE_, note_en='Occupied by Britain until the Peace of Amiens restored it to Spain.', note_zh='为英国占领，至亚眠和约归还西班牙。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Kingdom of Spain under Joseph Bonaparte', '约瑟夫·波拿巴治下之西班牙王国', 1808, 1813, X, X, 'i2_t3', CAS, SEB,
         'Tested (S273): Napoleon gave the crown he had taken at Bayonne to his brother Joseph (6 June 1808); the kingdom rested on the French armies, which governed the '
         'northern provinces directly from 1810, and ended when Napoleon restored Ferdinand VII (Treaty of Valençay, 1813): a state created and kept by a patron (I2 T3). '
         'The patriot governments held the polity\'s continuity (P00579); the occupied land is an administration.',
         '已检验（S273）：拿破仑以其于巴约讷所得之王冠授其兄约瑟夫（1808年6月6日）；王国依赖法军，1810年起法军直辖北方诸省，至拿破仑归还斐迪南七世（瓦朗赛条约，1813年）而终：'
         '为扶植者所建所维之国（I2 T3）。爱国派政府承续本政权（P00579）；被占之地列为行政区。'),
        ('Regency of Urgell', '乌赫尔摄政会议', 1822, 1823, X, X, 'i3', CAS, ';'.join((W, LS, WE)),
         'Tested (S273): the absolutist regency set up at La Seu d\'Urgell (August 1822) "during the captivity of Ferdinand VII" held parts of Catalonia and Navarre until '
         'driven into France (November 1822); its members returned with the French in 1823 and governed as the regency of 1823: under a year of its own control (I3).',
         '已检验（S273）：于拉塞乌杜尔赫尔成立（1822年8月）之专制派摄政会议，“于斐迪南七世被囚期间”据加泰罗尼亚与纳瓦拉之部分，至被逐入法国（1822年11月）；其成员1823年随法军'
         '归来并以1823年摄政会议施政：自行控制不足一年（I3）。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (POR, 'Kingdom of Portugal', 'same', 'Q45670', 'Snapshots 1147–1911 (0.6 to 1,941.6 thousand km², with colonies from the 1880s; 1139–1146 drawn as "County of Portugal"; date_check: 1911 after the end in 1910)',
         '快照1147—1911年（0.6千至194.16万平方公里，1880年代起含殖民地；1139—1146年绘为“County of Portugal”；date_check：1910年终止后之1911年）'),
        (CAS, 'Crown of Castile', 'same', 'Q217196', 'Snapshots 1236–1515 (311.1 to 535.6 thousand km²)', '快照1236—1515年（31.11万至53.56万平方公里）'),
        (CAS, 'Kingdom of Spain', 'part', 'Q29', 'Snapshots 1516–2024: Castile with the Aragonese realms (and Portugal 1580–1640 as "Iberian Union"); P00579 to 1873, then the later Spanish polities',
         '快照1516—2024年：卡斯蒂利亚与阿拉贡诸王国（1580—1640年连同葡萄牙绘为“Iberian Union”）；1873年前为P00579，其后为西班牙诸政权'),
        (CAS, 'Iberian Union', 'part', 'Q377350', 'Snapshots 1582–1639: Castile, Aragon and Portugal drawn as one', '快照1582—1639年：卡斯蒂利亚、阿拉贡与葡萄牙合绘'),
        (POR, 'Iberian Union', 'part', 'Q377350', 'Snapshots 1582–1639: Portugal drawn with the Spanish crowns', '快照1582—1639年：葡萄牙与西班牙诸王冠合绘'),
        (ARA, 'Crown of Aragon', 'same', 'Q204920', 'Snapshots 1169–1515 (60.2 to 243.5 thousand km²; drawn with Sardinia, Sicily and Naples, separate kingdoms in the data)',
         '快照1169—1515年（6.02万至24.35万平方公里；连同撒丁、西西里与那不勒斯绘出，本数据中各为独立王国）'),
        (ARA, 'Pro-Habsburg Spain', 'contains', 'Q600093', 'Snapshots 1702–1708: the realms that recognised Charles III (screening C097: a phase)', '快照1702—1708年：承认卡洛斯三世之诸王国（筛选C097：一阶段）'),
        (ARA, 'Catalonia', 'contains', 'Q5705', 'Snapshot 1640–1641: Catalonia in revolt (recorded X1022)', '快照1640—1641年：起事之加泰罗尼亚（另行记录X1022）'),
        (MAJ, 'Kingdom of Majorca', 'same', 'Q836676', 'Snapshots 1279–1343 (12.5 to 13.5 thousand km²; drawn through the gap of 1286–1295)', '快照1279—1343年（1.25万至1.35万平方公里；1286—1295年之中断期间亦绘出）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Ottoman Empire 1451–1683 (no. 11: A S A B A B), Republic of Venice 1205–1508 (no. 21: A B A B A B), Dutch Republic 1649–1713
# (no. 22: S A A A A B), United Kingdom 1816–1870 (no. 23: S S S S S B), Western Qin (no. 6: C C C C C C, a typical small state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
AGR = g('C', 'Agrarian economy with regional trade.', '农业经济兼区域贸易。')
CIV = g('D', 'Civil war and coups.', '内战与政变。')
INST = g('D', 'Short governments, coups and regencies.', '政府短命、政变与摄政。')
WARD = g('D', 'War devastation and lost revenue.', '战争残破与财政流失。')
SMW = g('C', 'Wars without decisive result.', '战事无决定性结果。')
RT = {
  POR: [CC(AGR, g('B', 'Conquered Lisbon and the Alentejo from the Almohads.', '自穆瓦希德攻取里斯本与阿连特茹。'), OC, NT, g('B', 'A durable monarchy recognised by León and the papacy.', '获莱昂与教廷承认之稳固君主国。'), ORD),
        CC(g('B', 'Lisbon\'s trade and Denis I\'s agrarian reforms.', '里斯本之贸易与迪尼什一世之农业改革。'), g('B', 'Won at Salado with Castile.', '与卡斯蒂利亚共胜于萨拉多。'),
           g('B', 'The university (1290) and the troubadour court.', '大学（1290年）与吟游诗人宫廷。'), NT, g('B', 'Stable royal government; the Cortes regular.', '王政稳定；议会常设。'), ORD),
        CC(g('B', 'Atlantic islands, sugar and Guinea gold.', '大西洋诸岛、糖与几内亚之金。'), g('B', 'Aljubarrota and Ceuta, defeat at Tangier.', '阿尔茹巴罗塔与休达，丹吉尔之败。'),
           g('B', 'Fernão Lopes\'s chronicles and the Batalha monastery.', '费尔南·洛佩斯之编年史与巴塔利亚修道院。'), g('A', 'The caravel and ocean navigation round Africa.', '卡拉维尔帆船与绕非洲之远洋航海。'),
           g('B', 'John II\'s strong royal government.', '若昂二世之强势王政。'), ORD),
        CC(g('A', 'The Cape route and the spice monopoly.', '好望角航线与香料专营。'), g('A', 'Naval victories at Diu and the conquest of Goa and Malacca.', '第乌海战之胜与攻取果阿、马六甲。'),
           g('A', 'Camões and the Manueline style.', '卡蒙斯与曼努埃尔式风格。'), g('A', 'Leading navigation and cartography of the age.', '当世领先之航海与制图。'),
           g('B', 'A centralised crown ruling a global empire.', '统治全球帝国之中央集权王室。'), ORD),
        CC(g('B', 'Brazilian sugar against Dutch losses in Asia.', '巴西之糖对抗荷兰于亚洲之掠夺。'), g('C', 'Lost Hormuz and Asian posts.', '失霍尔木兹与亚洲据点。'), g('B', 'Baroque art and António Vieira.', '巴洛克艺术与安东尼奥·维埃拉。'), NT,
           g('C', 'An absent king and Castilian councils.', '国王不在，卡斯蒂利亚议事会。'), ORD),
        CC(g('B', 'Brazil\'s sugar and, from the 1690s, gold.', '巴西之糖，1690年代起之金。'), g('B', 'Won the Restoration War at Ameixial and Montes Claros.', '于阿梅希亚尔与蒙特斯克拉罗斯赢得复国战争。'), OC, NT,
           g('B', 'The restored Braganza monarchy.', '复国之布拉干萨君主国。'), ORD),
        CC(g('A', 'Brazilian gold and diamonds, Pombal\'s trading companies.', '巴西之金与钻石，庞巴尔之贸易公司。'), g('C', 'No major war won.', '无重大胜仗。'),
           g('B', 'Mafra, the Pombaline rebuilding of Lisbon.', '马夫拉宫与庞巴尔重建里斯本。'), g('B', 'The Pombaline cage against earthquakes.', '庞巴尔式抗震木构。'),
           g('B', 'Pombal\'s centralised reforms.', '庞巴尔之集权改革。'), g('C', 'Inquisition, the Távora trial and slavery in Brazil.', '宗教裁判所、塔沃拉审判与巴西奴隶制。')),
        CC(AGR, g('C', 'Lost Olivenza in the War of the Oranges.', '橙子战争失奥利文萨。'), g('B', 'The Academy of Sciences (1779).', '科学院（1779年）。'), NT, g('C', 'A regency for an insane queen.', '为失常之女王摄政。'), ORD),
        CC(WARD, g('C', 'Expelled the French only under Wellington.', '仅在威灵顿麾下驱逐法军。'), OC, NT, g('D', 'Court in Brazil, British regency in Lisbon.', '宫廷在巴西，英人摄政于里斯本。'),
           g('D', 'Three invasions and famine.', '三次入侵与饥荒。')),
        CC(g('C', 'Brazil\'s trade lost.', '失巴西之贸易。'), SMW, OC, NT, g('C', 'The first constitution, quickly overthrown.', '首部宪法，旋被推翻。'), ORD),
        CC(AGR, SMW, OC, NT, g('D', 'Vilafrancada and Abrilada coups.', '维拉弗兰卡达与四月政变。'), ORD),
        CC(AGR, SMW, OC, NT, g('C', 'A regency under the Charter.', '宪章下之摄政。'), ORD),
        CC(WARD, g('C', 'Civil war won by the liberals.', '自由派赢得内战。'), OC, NT, CIV, g('D', 'Civil war and repression.', '内战与镇压。')),
        CC(AGR, SMW, g('B', 'Romanticism of Garrett and Herculano.', '加雷特与埃尔库拉诺之浪漫主义。'), NT, INST, ORD),
        CC(g('B', 'Railways, roads and telegraph of Fontismo.', '丰特斯主义之铁路、道路与电报。'), SMW, g('B', 'Eça de Queirós and the Generation of 1870.', '埃萨·德克罗兹与1870年一代。'),
           g('B', 'Railways and telegraph spread.', '铁路与电报普及。'), g('B', 'Rotation of parties under the Charter.', '宪章下政党轮替。'), ORD),
        CC(g('D', 'The state bankruptcy of 1892.', '1892年国家破产。'), g('C', 'Colonial wars in Mozambique and Angola.', '莫桑比克与安哥拉之殖民战争。'), g('B', 'The Generation of 1870 and early modernism.', '1870年一代与早期现代主义。'), NT,
           g('D', 'Rule by decree and the regicide.', '以敕令施政与弑君案。'), ORD)],
  CAS: [CC(g('B', 'Seville\'s trade and the Mesta\'s wool.', '塞维利亚之贸易与梅斯塔之羊毛。'), g('A', 'Conquest of Córdoba, Jaén, Seville and Murcia.', '攻取科尔多瓦、哈恩、塞维利亚与穆尔西亚。'),
           g('A', 'Alfonso X\'s Toledo school, Partidas and Cantigas.', '阿方索十世之托莱多学派、《七章法典》与《圣母歌集》。'), g('B', 'The Alfonsine tables.', '阿方索星表。'), g('B', 'Royal law over a united crown.', '统一王冠之王室法度。'), ORD),
        CC(g('B', 'Wool exports to Flanders.', '羊毛输往佛兰德。'), g('B', 'Salado and Algeciras.', '萨拉多与阿尔赫西拉斯。'), g('B', 'Juan Manuel and the Archpriest of Hita.', '胡安·曼努埃尔与伊塔大司铎。'), NT,
           g('D', 'Minorities and civil war.', '幼主时期与内战。'), g('D', 'Black Death and civil war.', '黑死病与内战。')),
        CC(g('B', 'Wool trade and the consulate of Burgos.', '羊毛贸易与布尔戈斯商会。'), g('B', 'Naval power in the Hundred Years\' War.', '百年战争中之海上力量。'), g('B', 'Gothic and the poetry of Santillana.', '哥特式与桑蒂利亚纳之诗。'), NT,
           g('C', 'Noble factions and royal favourites.', '贵族派系与王室宠臣。'), g('C', 'The pogroms of 1391.', '1391年之迫害。')),
        CC(g('A', 'Granada, the Canaries and the first American wealth.', '格拉纳达、加那利与最初之美洲财富。'), g('A', 'Granada and the Great Captain in Italy.', '格拉纳达与“大将军”于意大利。'),
           g('A', 'Nebrija\'s grammar and La Celestina.', '内夫里哈之语法与《塞莱斯蒂娜》。'), g('B', 'Ocean navigation and printing.', '远洋航海与印刷。'),
           g('A', 'The Catholic Monarchs\' councils and Hermandad.', '天主教双王之御前会议与神圣兄弟会。'), g('D', 'Inquisition and the expulsion of the Jews.', '宗教裁判所与驱逐犹太人。')),
        CC(g('A', 'American silver and the Seville monopoly.', '美洲白银与塞维利亚专营。'), g('S', 'The tercios, Pavia, Lepanto and the conquest of America.', '大方阵、帕维亚、勒班陀与征服美洲。'),
           g('A', 'The School of Salamanca and the Escorial.', '萨拉曼卡学派与埃斯科里亚尔。'), g('B', 'Galleons and the Manila route.', '大帆船与马尼拉航线。'),
           g('A', 'A council system ruling a world empire.', '统治世界帝国之御前会议体系。'), g('C', 'Inquisition and the Comuneros\' defeat.', '宗教裁判所与公社起义之败。')),
        CC(g('C', 'Bankruptcies and inflation.', '破产与通胀。'), g('A', 'A great power until Rocroi (1643).', '罗克鲁瓦之战（1643年）前为强国。'), g('S', 'Cervantes, Lope, Calderón and Velázquez.', '塞万提斯、洛佩、卡尔德隆与委拉斯开兹。'), NT,
           g('C', 'Royal favourites and the revolts of 1640.', '王室宠臣与1640年诸叛。'), g('D', 'Expulsion of the Moriscos and plague.', '驱逐摩里斯科人与瘟疫。')),
        CC(g('D', 'Depression and debasement.', '萧条与货币贬值。'), g('C', 'Losses to Louis XIV.', '败于路易十四。'), g('B', 'Late Baroque painting and Sor Juana.', '晚期巴洛克绘画与胡安娜修女。'), NT,
           g('D', 'A sickly king and court factions.', '病弱之王与宫廷派系。'), ORD),
        CC(g('C', 'Recovery under the new dynasty.', '新王朝下之复苏。'), g('B', 'Won the succession war, regained Naples and Sicily for the dynasty.', '赢得继承战争，为王室复得那不勒斯与西西里。'), OC, NT,
           g('B', 'Bourbon secretaries of state and Nueva Planta.', '波旁之国务秘书与新基本法令。'), ORD),
        CC(g('B', 'Free trade with the Indies.', '与西印度自由贸易。'), g('B', 'Recovered Minorca and Florida (1783).', '收复梅诺卡与佛罗里达（1783年）。'), g('B', 'The Enlightenment and Goya.', '启蒙运动与戈雅。'),
           g('B', 'Royal factories and scientific expeditions.', '王家工场与科学考察。'), g('B', 'Enlightened reforms of Charles III.', '卡洛斯三世之开明改革。'), ORD),
        CC(WARD, g('C', 'Bailén and the guerrilla, with British armies.', '拜伦之战与游击战，借英军之力。'), g('B', 'The Constitution of Cádiz and Goya\'s Disasters.', '加的斯宪法与戈雅之《战争的灾难》。'), NT,
           g('D', 'Captive king and occupied capital.', '国王被囚，首都被占。'), g('D', 'War, famine and atrocities.', '战争、饥荒与暴行。')),
        CC(WARD, g('D', 'Losing the wars in America.', '美洲战争失利。'), OC, NT, g('D', 'Absolutism and persecution.', '专制与迫害。'), g('D', 'Repression of liberals.', '镇压自由派。')),
        CC(WARD, g('D', 'Lost Mexico and Peru; invaded by France.', '失墨西哥与秘鲁；遭法国入侵。'), OC, NT, g('C', 'Short constitutional ministries.', '短命之立宪内阁。'), ORD),
        CC(WARD, g('D', 'Mainland America lost.', '失美洲大陆。'), OC, NT, g('D', 'Absolutist repression.', '专制镇压。'), ORD),
        CC(g('C', 'Sale of church lands.', '出售教会土地。'), g('C', 'Won the Carlist war.', '赢得卡洛斯战争。'), g('B', 'Romanticism of Larra and Espronceda.', '拉腊与埃斯普龙塞达之浪漫主义。'), NT, INST,
           g('D', 'Civil war.', '内战。')),
        CC(g('B', 'Railways and banks from 1848.', '1848年起之铁路与银行。'), g('C', 'Won in Morocco, failed in Santo Domingo.', '胜于摩洛哥，败于圣多明各。'), g('B', 'Zorrilla, Bécquer and the zarzuela.', '索里利亚、贝克尔与萨苏埃拉。'),
           g('B', 'Railways and telegraph.', '铁路与电报。'), g('C', 'Pronunciamientos and court favourites.', '军事政变与宫廷宠臣。'), ORD),
        CC(g('C', 'Free trade and the peseta (1868).', '自由贸易与比塞塔（1868年）。'), g('D', 'Cuban and Carlist wars.', '古巴与卡洛斯战争。'), g('B', 'Galdós and the Generation of 1868.', '加尔多斯与1868年一代。'), NT,
           g('D', 'Revolution, Prim\'s murder and abdication.', '革命、普里姆遇刺与退位。'), g('C', 'Universal male suffrage.', '成年男子普选。'))],
  ARA: [CC(g('B', 'Barcelona\'s Mediterranean trade.', '巴塞罗那之地中海贸易。'), g('A', 'Conquest of Majorca and Valencia.', '征服马略卡与巴伦西亚。'), g('B', 'Troubadours and the Llibre dels fets.', '吟游诗人与《功业之书》。'), NT,
           g('B', 'Cortes and the Usatges.', '议会与《惯例法》。'), ORD),
        CC(g('A', 'A Mediterranean trade empire and the Consulate of the Sea.', '地中海贸易帝国与海事法庭。'), g('A', 'Won the war of the Vespers; Sardinia conquered.', '赢得晚祷战争；征服撒丁。'),
           g('B', 'Ramon Llull and Muntaner.', '拉蒙·柳利与蒙塔内尔。'), g('B', 'Catalan navigation and the Majorcan charts.', '加泰罗尼亚航海与马略卡海图。'), g('B', 'Pactist government with the Cortes.', '与议会共治之契约政体。'), ORD),
        CC(g('C', 'Crises of the Black Death.', '黑死病之危机。'), g('B', 'Held its own against Castile.', '与卡斯蒂利亚相持。'), g('A', 'Catalan Gothic, Metge and Eiximenis.', '加泰罗尼亚哥特式、梅特赫与埃希梅尼斯。'), NT,
           g('B', 'The Generalitat (1359).', '自治政府（1359年）。'), g('D', 'Black Death and the pogroms of 1391.', '黑死病与1391年之迫害。')),
        CC(g('C', 'Barcelona declining, Valencia rising.', '巴塞罗那衰，巴伦西亚兴。'), g('B', 'Conquest of Naples (1442).', '征服那不勒斯（1442年）。'), g('A', 'Ausiàs March and Tirant lo Blanc.', '奥西亚斯·马尔奇与《白骑士蒂朗》。'), NT,
           CIV, g('D', 'Remença revolts and civil war.', '雷门萨农民起义与内战。')),
        CC(g('B', 'Valencia\'s trade and finance.', '巴伦西亚之贸易与金融。'), g('B', 'Italian wars and Naples (1504).', '意大利战争与那不勒斯（1504年）。'), OC, NT,
           g('B', 'Guadalupe sentence and the Council of Aragon.', '瓜达卢佩判决与阿拉贡御前会议。'), ORD),
        CC(AGR, SMW, g('B', 'Valencian Renaissance painting.', '巴伦西亚文艺复兴绘画。'), NT, g('C', 'Viceroys; the revolts of 1519 and 1591.', '诸总督；1519与1591年之乱。'),
           g('D', 'Expulsion of the Moriscos from Valencia.', '自巴伦西亚驱逐摩里斯科人。')),
        CC(WARD, g('D', 'Catalonia lost to France for a decade.', '加泰罗尼亚失于法国十年。'), OC, NT, g('D', 'Revolt and French rule.', '叛乱与法国统治。'), g('D', 'War and plague.', '战争与瘟疫。')),
        CC(AGR, SMW, OC, NT, g('C', 'The Cortes of 1701–1702.', '1701—1702年议会。'), ORD),
        CC(WARD, g('D', 'Defeat at Almansa and Barcelona.', '败于阿尔曼萨与巴塞罗那。'), OC, NT, g('D', 'Rival kings, then Nueva Planta.', '对立国王，继以新基本法令。'), g('D', 'Sieges and repression.', '围城与镇压。'))],
  MAJ: [CC(g('B', 'Palma\'s Mediterranean trade.', '帕尔马之地中海贸易。'), SMW, OC, NT, ORD, ORD),
        CC(g('B', 'Palma\'s Mediterranean trade.', '帕尔马之地中海贸易。'), g('D', 'Lost the islands to Aragon.', '群岛失于阿拉贡。'), OC, NT, g('C', 'A vassal king.', '封臣之王。'), ORD),
        CC(g('B', 'Consulates in North Africa and a new coinage.', '北非领事馆与新币。'), SMW, g('B', 'Ramon Llull and the palaces of Palma and Perpignan.', '拉蒙·柳利与帕尔马、佩皮尼昂之王宫。'), NT,
           g('B', 'James II\'s reforms of towns and coinage.', '海梅二世之城镇与币制改革。'), ORD),
        CC(g('B', 'Palma\'s trade despite the Genoese war.', '虽与热那亚交战，帕尔马贸易仍兴。'), g('D', 'Conquered by Peter IV.', '为佩德罗四世所征服。'), g('B', 'The Leges palatinae manuscript.', '《宫廷法典》手稿。'),
           g('B', 'The Majorcan cartographic school (Dulcert, 1339).', '马略卡制图学派（杜尔塞特，1339年）。'), g('C', 'A vassal king refusing homage.', '拒行臣礼之封臣之王。'), ORD)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
SRC_P = {POR: SPB, CAS: SEB, ARA: SEB, MAJ: SE_}
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC_P[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1])
