"""S301 — S3-G13-B4: the middle and lower Niger and the Sokoto Caliphate — the Kingdom of Nri (P00474), the Ife Empire (P00503), the
Kingdom of Benin (P00542), the Sokoto Caliphate (P00922); the Nupe Kingdom and the Kingdom of Warri added (S297 C041, C030); the Kingdom
of Zazzau at Zuba and Abuja (P00451) and the Kingdom of Katsina at Maradi (P02262) tested (S300); Igodomigodo (C004), Igala (C034),
Borgu (C035), the Niger Delta and Cross River states (C036), the Aro and the Igbo kingdoms (C050), the emirates (C060, R1), Ningi and the
Hadejia revolt (C067), the Daura lineages, Wukari, Yauri and Say and Ife after 1420 tested. Standards v1.60.
Every ruler row checked against the English Wikipedia articles ("Oba of Benin" after Ben-Amos 1995, "List of sultans of Sokoto",
"Bida Emirate" § Rulers after Stewart 1989, "Kingdom of Warri" § Kings, "Suleja Emirate" § List of rulers, "List of rulers of Nri" after
Onwuejeogwu 1981) and an independent list: WorldStatesmen "Nigerian Traditional States" (Edo from 1689, Sokoto, Nupe from 1679, Warri
from 1674, Abuja) and "Niger traditional states" (Maradi), the History Files "Obas of Benin (Edo)" (web fetch), read 2026-11-25;
Britannica ("Benin", "Ile-Ife", "Bida", "Tsoede", "Nri") by search extract.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, crosswalk (Sokoto) and ratings (rubric v2.1).
No flags (none attested, §7c: the Sokoto flag on Commons is "self-made", lacking an insignia source); no administrations (W10).
PROPOSED 2026-11-25 (S301). Report notes/sessions/2026-11-25-S301-G13-B4.md. Templates: changes/S300_G13_B3.py, changes/S299_G13_B2.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Kingdom of Nri: 'a' retired (remove_polity): the eze Nri held ritual authority without an army or a government over the towns that
     acknowledged him ("religious but not political power", Britannica; allegiance "through ritual oath", not force, enwiki), the reading
     the Oceania note gives sacred chiefs and ritual networks (I1, v1.48) | 'b' kept, 1043–1911, with the 15 eze as rulers (tier B).
  D2 The end of Warri: 'a' 1848, the death of Olu Akengbuwa: an interregnum of 88 years followed, and the office of Governor of the Benin
     River that the trading houses held from 1851 was created by the British consul Beecroft (recorded i2_t3) | 'b' 1894, the governors
     as the continuing Itsekiri state, ended by the war with Nana (R3 a: the 1884 treaty first acted on) | 'c' 1884 (the treaty year).
  D3 Zazzau after 1808: 'a' one polity continued without a gap: Muhammad Makau held Zuba with the title Sarkin Zazzau, his brother Abu Ja
     founded Abuja (1828), which held out until the British (1902) (§3.3a: losing the capital while holding territory is not a gap) |
     'b' the Abuja kingdom as a polity of its own, 1828–1902 (succeeded_by from Zazzau).
  D4 Katsina at Maradi: 'a' a second span of the Kingdom of Katsina, c. 1819–1899: the Korau line under Dan Kasawa took Maradi from the
     Fulani about ten years after Katsina fell, and ruled it until the Voulet–Chanoine mission (§3.3: the same house and title, a gap of
     about 13 years; as Gobir at Tsibiri and Kebbi at Argungu, S300 D3–D4) | 'b' Maradi as a polity of its own (restoration_of).
  D5 The end of the Nupe Kingdom: 'a' 1835: Usman Zaki, son of the Fulani malam Dendo, took the title of etsu under Gwandu's flag
     (Stewart; enwiki), and the Edegi line's later claimants (Jia, Maza, Ma'azu Isa) were rivals or puppets: a member of the caliphate
     from 1835 (R1 a, recorded with the emirates) | 'b' 1856, when WorldStatesmen begins the Fulani dynasty at Bida.
  D6 Tested groups that pass I1–I5 but were not planned as adds (Igala, the Delta and Cross River states, Ningi, the Hadejia breakaway,
     Wukari, Yauri and Say): 'a' recorded `defer` and carried to an adds batch S3-G13-G1 after B11 (Borgu to B9 with Oyo and Nikki, Ife
     after 1420 to B9, the Daura lineages to G14 with Damagaram) | 'b' Igala, Ningi and Wukari added now (+~6 phases, +~25 rows).
Run from the repo root:  python changes/S301_G13_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S301')
DATE = '2026-11-25'
W, CLIO = 'enwiki', 'cliopatria'
NRI, IFE, BEN, SOK = 'P00474', 'P00503', 'P00542', 'P00922'
ZAZ, KAT, GOB, KEB, OYO, BORNU = 'P00451', 'P02262', 'P02263', 'P02264', 'P00806', 'P00301'
TAG = ('S3-G13-B4 (S301): ', 'S3-G13-B4（S301）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, UN, EX, CE = 'circa', 'floruit', 'unknown', 'exact', 'century'

# ------------------------------------------------------------------ sources (2026-11-25)
S = dict(
    NG=('enwiki_lower_niger_g13b4', 'English Wikipedia, "Kingdom of Benin", "Oba of Benin" (after Ben-Amos 1995), "Ife Empire", "Kingdom of Nri", '
        '"List of rulers of Nri" (after Onwuejeogwu 1981), "Òbalíke", "Sokoto Caliphate", "List of sultans of Sokoto", "Bida Emirate" (rulers after Stewart 1989), '
        '"Nupe people", "Tsoede", "Kingdom of Warri" (kings 1480 to present), "Nana Olomu", "Suleja Emirate", "Maradi, Niger", "Igala Kingdom", "Igodomigodo" '
        '(read through the API in the built-in browser, S301)', 'https://en.wikipedia.org/wiki/Kingdom_of_Benin',
        'Benin: Igodomigodo of the Ogiso (900–1180), Ile-Ibinu (1180–1255) with Eweka I crowned c. 1200, Ubini under Ewedo (1255–1440), Edo from Ewuare (1440); '
        'the Portuguese under d\'Aveiro (1485); Esigie\'s victory over Igala; Ehengbuda the last warrior king; the civil war from c. 1689 settled by Akenzua\'s '
        'victory (1721); the Gallwey treaty (1892) and the expedition of 1897. Sokoto: founded 21 February 1804, Burmi 27 July 1903, Gwandu the western seat. '
        'Nupe: Tsoede 1531, the civil war of 1796–1805, Nupe part of the Fulani empire 1835. Warri: Ginuwa c. 1480, the Catholic Olus from 1597, the '
        'interregnum from 14 June 1848 to 1936; Beecroft created the Governor of the Benin River (1851). Abuja: Makau at Zuba, Abu Ja founded Abuja (1828), '
        'British occupation 1902. Maradi: the Katsina state in exile, destroyed by the Voulet–Chanoine mission (1899).'),
    WB=('worldstatesmen_nigeria_native_b4', 'WorldStatesmen, "Nigerian Traditional States": Edo (Benin), Sokoto, Nupe (Bida), Warri, Abuja, Igala, Borgu (Bussa), '
        'Kalabari, Nembe, Opobo, Akwa Akpa, Ningi, Hadejia, Daura, Wukari, Yawuri; "Niger traditional states": Maradi (built-in browser, S301)',
        'https://www.worldstatesmen.org/Nigeria_native.html',
        'The independent list: Edo from 1689 (Osemwede 1816–1851, Adolo 1851–1888, Benin City conquered 9 September 1897); Sokoto with day dates from '
        '21 February 1804 (British 15 March 1903); Nupe from 1679 (the Fulbe dynasty from 1856); Warri from 1674 (Akengbuwa to 14 June 1848, the Governors of the '
        'River from 4 April 1851); Abuja (Makau 1804–1825, Abu Ja 1825–1851, Abu Kwaka 1851–1877, Ibrahim 1877–1902); Maradi (Sarkin Katsina from 1807).'),
    HF=('historyfiles_obas_of_benin', 'The History Files, "African Kingdoms: Benin Empire (Edo)", obas of Benin (web fetch, S301)',
        'https://www.historyfiles.co.uk/KingListsAfrica/AfricaEdo.htm',
        'Independent list for Benin before 1689: the same reign dates as Ben-Amos (Eweka I 1200–1235 … Ehengbuda 1578–1606 … Akengbedo 1684–1689), Olua 1473–1483, '
        'Obanosa sometimes from 1814 after an interregnum, Osemwede 1816–1851; civil war c. 1700–1710; monarchy suppressed 9 September 1897.'),
    BN=('britannica_niger_forest_states', 'Encyclopaedia Britannica, "Benin (historical kingdom)", "Ile-Ife", "Bida", "Tsoede", "Nri" (search extracts, S301)',
        'https://www.britannica.com/place/Benin-historical-kingdom-West-Africa',
        'Independent source: Benin fl. 13th–19th century, Ewuare\'s hereditary succession and conquests, Ozolua the Conqueror; Ife a kingdom by the early 11th '
        'century, its naturalistic heads from the late 12th or early 13th; Bida captured about 1531 by Tsoede, founder of the Nupe kingdom; the eze nri held '
        '"religious but not political power" over much of Igboland.'),
    MS=('maradi_smith_johnston', 'M. G. Smith, "The Hausa kingdom of Maradi under Dan Baskore, 1854–75" (in West African Kingdoms in the Nineteenth Century; '
        'Taylor & Francis abstract) and H. A. S. Johnston, The Fulani Empire of Sokoto, ch. 19 (search extracts, S301)',
        'https://www.taylorfrancis.com/chapters/hausa-kingdom-maradi-dan-baskore-1854%E2%80%9375-smith/e/10.4324/9780429491641-4',
        'Independent source for Maradi: Dan Kasawa died c. 1831, about ten years after the Maradi revolt, and Maradi became the successor state of Hausa Katsina; '
        'Dan Baskore (1854–75, Smith; 1857–79, Johnston) walled Maradi and raided Katsina, Daura, Kano and Zaria.'),
    IT=('itsekiri_governors_benin_river', 'Urhobo Historical Society, "Treaties with Itsekiri of Benin River: Editor\'s introduction", and P. C. Lloyd, "The '
        'Itsekiri in the nineteenth century" (Journal of African History 4, 1963) (search extracts, S301)',
        'https://urhobodigitallibrarymuseum.com/treaties-with-itsekiri-of-benin-river-editors-introduction/',
        'Independent source: "at the insistence of" Consul Beecroft the office of Governor of Benin River was created among the Itsekiri (1851) to curb the '
        'rivalries of the trading houses; the 1884 protection treaty signed by Nana; the interregnum from 1848 with no central royal power.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
WG, WN = 'worldstatesmen_nigeria_native', 'worldstatesmen_niger_native'

# ------------------------------------------------------------------ vocabulary terms
d.add_term('titles', id='title.etsu', en='Etsu', zh='埃楚', note_en='King of the Nupe', note_zh='努佩之王', gender='m', source=W)
d.add_term('titles', id='title.olu', en='Olu', zh='奥卢', note_en='King of the Itsekiri of Warri', note_zh='瓦里伊策基里人之王', gender='m', source=W)
d.add_term('languages', id='lang.nupe', en='Nupe', zh='努佩语', parent='lang.atlantic_congo', level='language', iso639_3='nup', glottocode='nupe1254', source=W)
d.add_term('languages', id='lang.itsekiri', en='Itsekiri', zh='伊策基里语', parent='lang.atlantic_congo', level='language', iso639_3='its', glottocode='itse1239', source=W)
d.add_term('ethnic_groups', id='eth.nupe', en='Nupe', zh='努佩', parent='eth.atlantic_congo_peoples', level='people', source=W)
d.add_term('ethnic_groups', id='eth.itsekiri', en='Itsekiri', zh='伊策基里', parent='eth.atlantic_congo_peoples', level='people', source=W)
for f_ in [dict(id='place.nupeko', en='Nupeko', zh='努佩科', note_en='Tsoede\'s first seat on the Niger, by tradition', note_zh='传说中措埃德于尼日尔河畔之最早驻地',
                modern_en='Nupeko', modern_zh='努佩科', country='NGA'),
           dict(id='place.gbara', en='Gbara', zh='格巴拉', note_en='Capital of the Nupe kings before the civil war of 1796', note_zh='1796年内战前努佩诸王之都城',
                modern_en='Gbara', modern_zh='格巴拉', country='NGA'),
           dict(id='place.raba', en='Raba', zh='拉巴', note_en='Niger town, seat of Etsu Majiya II and then of the Fulani at Nupe', note_zh='尼日尔河畔之镇，埃楚马吉亚二世及其后努佩富拉尼人之驻地',
                modern_en='Rabah', modern_zh='拉巴', country='NGA'),
           dict(id='place.ode_itsekiri', en='Ode-Itsekiri', zh='奥德伊策基里', note_en='Big Warri, the royal town of the Olu from the early 16th century',
                note_zh='大瓦里，16世纪初起奥卢之王城', modern_en='Ode-Itsekiri', modern_zh='奥德伊策基里', country='NGA'),
           dict(id='place.zuba', en='Zuba', zh='祖巴', note_en='Koro town where the Habe king of Zazzau took refuge (1808)', note_zh='扎造之哈贝王避居之科罗镇（1808年）',
                modern_en='Zuba', modern_zh='祖巴', country='NGA'),
           dict(id='place.abuja_suleja', en='Abuja (Suleja)', zh='阿布贾（苏莱贾）', note_en='Walled town founded by Abu Ja (1828), renamed Suleja in 1976; not the federal capital',
                note_zh='阿布·贾所建有城墙之镇（1828年），1976年改名苏莱贾；非联邦首都', modern_en='Suleja', modern_zh='苏莱贾', country='NGA'),
           dict(id='place.maradi', en='Maradi', zh='马拉迪', modern_en='Maradi', modern_zh='马拉迪', country='NER'),
           dict(id='place.gwandu', en='Gwandu', zh='关杜', note_en='Abdullahi dan Fodio\'s seat, the western capital of the Sokoto Caliphate', note_zh='阿卜杜拉希·丹·福迪奥之驻地，索科托哈里发国之西都',
                modern_en='Gwandu', modern_zh='关杜', country='NGA')]:
    d.add_term('places', source=W, **f_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {IFE: ';'.join((W, NG, BN)), BEN: ';'.join((W, NG, WB, HF, BN)), SOK: ';'.join((W, NG, WB, CLIO)),
       ZAZ: ';'.join((W, NG, WB, WG)), KAT: ';'.join((W, NG, WB, WN, MS))}

# ------------------------------------------------------------------ 1. D1 a: the Kingdom of Nri retired
assert [(s['start'], s['end']) for s in d.spans(NRI)] == [('1043', '1912')] and len(d.rulers(NRI)) == 15
d.remove_polity(NRI, reason_en='S301 D1 a (S3-G13-B4): the eze Nri held ritual, not political, authority (Britannica: "religious but not political power"; '
                'allegiance obtained "through ritual oath", not force, enwiki): no army and no government over the towns that acknowledged him, the reading the '
                'Oceania note gives sacred chiefs and ritual networks (I1, v1.48); the Nri town-group is an Igbo village group (X1259)',
                reason_zh='S301 D1 a（S3-G13-B4）：埃泽·恩里所持为仪式而非政治权威（不列颠百科：“宗教而非政治之权力”；英文维基：以“仪式誓约”而非武力取得效忠）：无军队，'
                '对奉其为主之诸镇亦无政府，与大洋洲案例注释对神圣首领与仪式网络之读法相同（I1，v1.48）；恩里诸镇为伊博村落群（X1259）', source=';'.join((W, NG, BN)))

for voc, tid in (('places', 'place.igbo_ukwu'), ('religions', 'rel.igbo_religion'), ('titles', 'title.eze')):
    d.delete_term(voc, tid, reason='unused after D1 a (S301): used only by the Kingdom of Nri; lang.igbo and eth.igbo are kept for Biafra (B11)', source=W)

# ------------------------------------------------------------------ 2. legacy polities: labels and spans
d.set_polity(IFE, source=SRC[IFE], enwiki='Ife Empire', wikidata='Q110051642', evidence_tier='B')
d.set_polity(BEN, source=SRC[BEN], enwiki='Kingdom of Benin', wikidata='Q171203', evidence_tier='A', founder_en='Eweka I', founder_zh='埃韦卡一世')
d.set_polity(SOK, source=SRC[SOK], enwiki='Sokoto Caliphate', wikidata='Q600524', evidence_tier='A')
assert [(s['start'], s['end']) for s in d.spans(IFE)] == [('1100', '1420')]
d.set_span(IFE, 1, start=1000, start_precision=CI, end_precision=CI, certainty=DI, source=SRC[IFE],
           note_en=TAG[0] + 'The Yoruba kingdom of the Ooni at Ile-Ife in its classical period: the Oduduwa group built the first wall of the city (10th–11th '
           'centuries) and defeated the Obatala house; Ife was the capital of a well-established kingdom by the early 11th century (Britannica) and flourished '
           'between the 11th and 15th centuries, with glass-bead making, the naturalistic brass and terracotta heads (late 12th to early 15th centuries), a second '
           'wall and potsherd pavements (13th–14th centuries) and a city of perhaps 70,000–105,000 (mid-14th century). Ibn Battuta heard at Mali of "Yufi", '
           'probably Ife (1352). Its rule reached Owu and Oyo to the north and Ijebu to the south; Benin took its dynasty from Ife. The end (c. 1420, enwiki) marks '
           'the abandonment of the pavements and the eclipse of Ife by Oyo and Benin, not a dissolution: the Ooni kingdom continued as a smaller state, tested in '
           'B9 with the other Yoruba kingdoms. The rulers of the classical period are not dated (none entered). Evidence tier B (I4 v1.24): no contemporary '
           'written record before Ibn Battuta\'s hearsay (1352, after the midpoint 1210); known from archaeology and tradition.',
           note_zh=TAG[1] + '伊费城奥尼之约鲁巴王国古典时期：奥杜杜瓦一派筑城之第一道城墙（10—11世纪）并胜奥巴塔拉一系；至11世纪初伊费已为一成熟王国之都城（不列颠百科），盛于11至15世纪，'
           '有玻璃珠制造、写实之铜与陶首像（12世纪末至15世纪初）、第二道城墙与陶片铺地（13—14世纪），城中或有七万至十万五千人（14世纪中叶）。伊本·白图泰于马里闻“尤菲”，盖即伊费'
           '（1352年）。其统治北及奥武与奥约，南至伊杰布；贝宁王统出自伊费。终年（约1420年，英文维基）标志铺地废弃、伊费为奥约与贝宁所掩，而非灭亡：奥尼王国以小邦延续，于B9与其他'
           '约鲁巴王国一并检验。古典时期诸王无年代（不录）。证据等级B（I4 v1.24）：伊本·白图泰之传闻（1352年，在中点1210年之后）以前无同时代文字记载；据考古与传说可知。')
assert [(s['start'], s['end']) for s in d.spans(BEN)] == [('1180', '1897')]
d.set_span(BEN, 1, start=1200, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[BEN],
           note_en=TAG[0] + 'The Edo kingdom of Benin under the Oba dynasty: after the overthrow of the last Ogiso, Owodo, the chiefs sent to Ife for a prince; '
           'Oranmiyan\'s son Eweka was crowned at Usama about 1200 (Ben-Amos; the traditional date in Egharevba is 1180), and Ewedo moved the palace to Edo and '
           'renamed the state Ubini (1255). Ewuare seized the throne (1440), walled the city and conquered the Edo-speaking lands; the Portuguese arrived under '
           'João Afonso de Aveiro (1485). Esigie defeated Igala (1515–1516) and exchanged embassies with Portugal; under Orhogbua and Ehengbuda Benin reached the '
           'Lagos lagoon and the Niger delta. Officials\' power grew in the 17th century; a civil war from c. 1689 sacked the city, and Akenzua I\'s victory '
           '(1721) restored the monarchy. The kingdom kept its independence through the palm-oil trade; Ovonramwen signed a protection treaty with Vice-Consul '
           'Gallwey (1892), but Britain did not act on it until Phillips\'s mission was ambushed (January 1897): R3 a, the treaty year is no end. Ends with the '
           'punitive expedition, which took Benin City (18 February 1897); Ovonramwen surrendered and was deposed and exiled to Calabar (September 1897). The '
           'Ogiso kings of Igodomigodo (c. 900–1180) are tradition only (X1285). Evidence tier A (I4 v1.24): first contemporary record 1485 (the Portuguese), '
           'within the first half (midpoint 1548).',
           note_zh=TAG[1] + '奥巴王朝之埃多贝宁王国：末代奥吉索奥沃多被废后，诸酋向伊费求王子；奥兰米扬之子埃韦卡约1200年于乌萨马加冕（本-阿莫斯；埃加雷瓦之传统年代为1180年），埃韦多迁宫'
           '于埃多并改国名为乌比尼（1255年）。埃瓦雷夺位（1440年），筑城并征服操埃多语诸地；葡萄牙人随若昂·阿方索·德阿韦罗至（1485年）。埃西吉败伊加拉（1515—1516年）并与葡萄牙互遣'
           '使节；奥尔霍格布瓦与埃亨布达时贝宁势达拉各斯潟湖与尼日尔三角洲。17世纪官员权势日盛；约1689年起之内战致都城遭劫，阿肯祖瓦一世之胜（1721年）复君权。王国以棕榈油贸易保持独立；'
           '奥冯拉姆文与副领事加尔韦订保护条约（1892年），然英国至菲利普斯使团遇伏（1897年1月）方据之行事：依R3 a，条约之年不为终止。英国讨伐军取贝宁城（1897年2月18日）而止；'
           '奥冯拉姆文投降，被废并流放卡拉巴尔（1897年9月）。伊戈多米戈多之奥吉索诸王（约900—1180年）仅见传说（X1285）。证据等级A（I4 v1.24）：最早同时代记载为1485年（葡萄牙人），'
           '在前半期内（中点1548年）。')
assert [(s['start'], s['end']) for s in d.spans(SOK)] == [('1804', '1903')]
d.set_span(SOK, 1, start_precision=EX, end_precision=EX, certainty=C, source=SRC[SOK],
           note_en=TAG[0] + 'The caliphate of Usman dan Fodio and his successors: the shaykh\'s hijra from Degel to Gudu and his election as amir al-mu\'minin '
           '(21 February 1804) began the jihad against Gobir; his flag-bearers took the Hausa capitals (Alkalawa fell 3 October 1808). Usman divided the '
           'administration between his son Muhammad Bello at Sokoto (the east) and his brother Abdullahi at Gwandu (the west, 1812); Bello took the title of '
           'sultan (1817). About thirty emirates from Liptako to Adamawa held their flags from the caliph, who (or Gwandu for the west) approved and could remove '
           'their emirs: they are members of the caliphate (v1.60 R1 a; recorded X1286). The Royal Niger Company\'s treaties with Sokoto and Gwandu (1885) were '
           'read by the caliph as payments to him and never acted on before the conquest (R3 a). Ends with the British conquest: Kano (February) and Sokoto '
           '(15 March 1903) taken by Lugard\'s forces, and Sultan Attahiru I killed at Burmi (27 July 1903); the sultanate continued as a traditional office '
           'under British rule. Evidence tier A (I4 v1.24): the caliphate\'s own writings and contemporary European records (Clapperton 1824).',
           note_zh=TAG[1] + '奥斯曼·丹·福迪奥及其继承者之哈里发国：谢赫自德格尔迁往古杜并被推为信士的长官（1804年2月21日），由此对戈比尔发动圣战；其持旗者夺取豪萨诸都（阿尔卡拉瓦1808年10月'
           '3日陷落）。奥斯曼将行政分予其子穆罕默德·贝洛（索科托，东部）与其弟阿卜杜拉希（关杜，西部，1812年）；贝洛称苏丹（1817年）。自利普塔科至阿达马瓦约三十个埃米尔国自哈里发'
           '领旗，哈里发（西部由关杜）核准并可罢免其埃米尔：皆为哈里发国之成员（v1.60 R1 a；记于X1286）。皇家尼日尔公司与索科托及关杜之条约（1885年），哈里发视作向己之贡奉，征服前'
           '从未据以行事（R3 a）。英国征服而止：卢加德之军取卡诺（2月）与索科托（1903年3月15日），苏丹阿塔希鲁一世战死于布尔米（1903年7月27日）；苏丹之位于英国治下作为传统职位延续。'
           '证据等级A（I4 v1.24）：哈里发国自身著述与同时代欧洲记载（克拉珀顿，1824年）。')

# --- D3 a: Zazzau continued at Zuba and Abuja to 1902
assert [(s['start'], s['end']) for s in d.spans(ZAZ)] == [('1010', '1808')]
zsp = d.spans(ZAZ)[0]
d.set_span(ZAZ, 1, end=1902, end_precision=EX, source=';'.join((zsp['source'], NG, WB)),
           note_en=zsp['note_en'].replace(
               'Ends with the capture of Zaria by the jihad (31 December 1808); the Fulani emirs of Zaria were members of the Sokoto Caliphate (v1.60 R1 a). '
               'Muhammad Makau fled to Zuba and kept the title Sarkin Zazzau; his brother Abu Ja founded Abuja (1828), which held out until the British (1902): '
               'tested in B4 with the Habe successor states (S297 C014).',
               'The jihad took Zaria (31 December 1808), whose Fulani emirs were members of the Sokoto Caliphate (v1.60 R1 a); Muhammad Makau withdrew to the Koro '
               'town of Zuba with the Hausa nobility and kept the title Sarkin Zazzau (S301 D3 a: losing the capital while holding territory is not a gap, §3.3a). '
               'His brother Abu Ja founded Abuja (1828), whose walls withstood Zaria\'s attacks; the Habe kings traded with Bida and Zaria from Abu Kwaka\'s reign '
               '(1851–1877). Ends with the British occupation of Abuja after its people closed the Lokoja–Zaria road (1902; WorldStatesmen, enwiki "Suleja Emirate").'),
           note_zh=zsp['note_zh'].replace(
               '1808年12月31日圣战军攻取扎里亚而止；扎里亚之富拉尼埃米尔为索科托哈里发国之成员（v1.60 R1 a）。穆罕默德·马考逃往祖巴而保留扎造王号；其弟阿布·贾建阿布贾（1828年），至英国人至'
               '（1902年）未降：于B4与豪萨继承诸国一并检验（S297 C014）。',
               '圣战军取扎里亚（1808年12月31日），其富拉尼埃米尔为索科托哈里发国之成员（v1.60 R1 a）；穆罕默德·马考率豪萨贵族退居科罗人之祖巴镇，保留扎造王号（S301 D3 a：失都城而仍据领土'
               '不算中断，§3.3a）。其弟阿布·贾建阿布贾（1828年），城墙屡挡扎里亚之攻；自阿布·夸卡时（1851—1877年）哈贝诸王与比达及扎里亚通商。阿布贾人阻断洛科贾—扎里亚道路后为英国占领'
               '而止（1902年；WorldStatesmen，英文维基《苏莱贾埃米尔国》）。'))
assert 'S301 D3 a' in d.spans(ZAZ)[0]['note_en'] and 'S301 D3 a' in d.spans(ZAZ)[0]['note_zh']

# --- D4 a: Katsina's second span at Maradi
ksp = d.spans(KAT)[0]
d.set_span(KAT, 1, source=';'.join((ksp['source'], NG, WN, MS)),
           note_en=ksp['note_en'].replace('The Korau line continued at Maradi (from 1807), tested in B4 (S297 C014).',
                                          'The Korau line continued at Maradi (second span, S301 D4 a).'),
           note_zh=ksp['note_zh'].replace('科劳一系于马拉迪延续（1807年起），于B4检验（S297 C014）。', '科劳一系于马拉迪延续（第二时段，S301 D4 a）。'))
assert 'S301 D4 a' in d.spans(KAT)[0]['note_en'] and 'S301 D4 a' in d.spans(KAT)[0]['note_zh']
d.add_span(KAT, start=1819, end=1899, start_precision=CI, end_precision=EX, certainty=PR, source=SRC[KAT],
           note_en='After a gap (1806–1819: Katsina taken by the jihad; Dan Kasawa, son of Agwaragi, led the Katsinawa in exile from 1807), the Katsina house '
           'ruled again at Maradi, whose Hausa chiefs rose against their Fulani governors with Dan Kasawa\'s help (c. 1819; S301 D4 a: the same house and title, a '
           'gap of about 13 years, §3.3). ' + TAG[0] + 'Dan Kasawa died c. 1831 (Smith), "about ten years after the Maradi revolt", and Maradi became "the site '
           'of the successor-state of Hausa Katsina". Rauda joined Ali of Gobir against Bello and was routed at Gawakuke (1836); Dan Baskore (1851–1873 '
           'WorldStatesmen; 1854–75 Smith) walled Maradi and raided Katsina, Daura, Kano and northern Zaria. Ends with the destruction of the town by the '
           'Voulet–Chanoine mission and the French occupation (1899; enwiki "Maradi, Niger").',
           note_zh='经中断（1806—1819年：卡齐纳为圣战军所取；阿格瓦拉吉之子丹·卡萨瓦自1807年率流亡之卡齐纳人）后，卡齐纳王室复于马拉迪统治：马拉迪之豪萨首领得丹·卡萨瓦之助起而反其富拉尼'
           '长官（约1819年；S301 D4 a：同一王室与王号，中断约13年，§3.3）。' + TAG[1] + '丹·卡萨瓦约卒于1831年（史密斯），“马拉迪起事约十年后”，马拉迪遂成“豪萨卡齐纳继承国之所在”。'
           '劳达联合戈比尔之阿里抗贝洛，败于加瓦库凯（1836年）；丹·巴斯科雷（1851—1873年，WorldStatesmen；1854—1875年，史密斯）筑马拉迪城墙，袭卡齐纳、多拉、卡诺与扎里亚北部。'
           '沃莱—沙努安远征队毁城、法国占领而止（1899年；英文维基《马拉迪（尼日尔）》）。',
           phase=dict(name_en='Dan Kasawa and the war against Sokoto', name_zh='丹·卡萨瓦与抗索科托之战', start='1819', end='1851',
                      note_en='From the Maradi revolt (c. 1819): Dan Kasawa\'s alliance with Gobir, Rauda\'s defeat at Gawakuke (1836), the shifting kings of the 1840s, '
                      'until the accession of Dan Baskore (1851, WorldStatesmen; 1854, Smith).',
                      note_zh='自马拉迪起事（约1819年）起：丹·卡萨瓦与戈比尔结盟，劳达败于加瓦库凯（1836年），1840年代诸王更迭，至丹·巴斯科雷即位（1851年，WorldStatesmen；1854年，史密斯）止。'))

# --- new polities: the Nupe Kingdom (D5 a) and the Kingdom of Warri (D2 a)
NUP_SRC = ';'.join((W, NG, WB, BN))
WAR_SRC = ';'.join((W, NG, WB, IT))
NUP = d.add_polity(
    fields=dict(name_en='Nupe Kingdom', name_zh='努佩王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Tsoede', founder_zh='措埃德',
                evidence_tier='B', enwiki='Bida Emirate', wikidata='Q4903979'),
    spans=[dict(start=1531, end=1835, start_precision=CI, end_precision=CI, certainty=DI, source=NUP_SRC,
                note_en=TAG[0] + 'The Nupe kingdom of the etsu between the Niger and the Kaduna (S297 C041): by tradition Tsoede (Edegi), son of an ata of Idah by a '
                'Nupe woman, threw off Igala\'s overlordship and united the Nupe towns (1531, Stewart; Britannica: Bida "captured about 1531 by Tsoede ... the founder '
                'of the Nupe kingdom"); Mason argues that the Tsoede story is a later invention. Nupe was a military power of the Niger–Benue confluence, raided by Oyo '
                'and raiding it, with four zones of government under ranked officials (Britannica); Jibrin was the first Muslim etsu (c. 1770) and Ma\'azu took the '
                'kingdom to its height. The civil war between Jimada and Majiya II (from 1796) split it until 1805; the Fulani malam Dendo became kingmaker to '
                'Majiya II and Idrisu II. Ends when Dendo\'s son Usman Zaki took the title of etsu under the flag of Gwandu (1835, D5 a: "in 1835 Nupe became part of '
                'the Fulani Empire", Stewart via enwiki); the later etsus of the Edegi line (Jia, Maza, Ma\'azu Isa) were rivals or puppets, and the emirs of Nupe at '
                'Bida (from 1856) were members of the Sokoto Caliphate (v1.60 R1 a; X1286). Evidence tier B (I4 v1.24): the first contemporary record of the kingdom '
                'is the 19th-century travellers (Park 1806 by hearsay, Clapperton 1826, the Landers 1830), after the midpoint (1683); the king list is tradition '
                'before the late 17th century.',
                note_zh=TAG[1] + '尼日尔河与卡杜纳河之间埃楚之努佩王国（S297 C041）：传说措埃德（埃德吉）为伊达之阿塔与努佩女子所生，摆脱伊加拉之宗主权，统一努佩诸镇（1531年，斯图尔特；不列颠'
                '百科：比达“约1531年为努佩王国之创立者措埃德所取”）；梅森认为措埃德故事系后起之附会。努佩为尼日尔—贝努埃汇流处之军事强国，与奥约互相攻掠，分四区由有品级之官员治理（不列颠百科）；'
                '吉布林为首位穆斯林埃楚（约1770年），马阿祖时国势极盛。吉马达与马吉亚二世之内战（1796年起）使国家分裂至1805年；富拉尼学者登多成为马吉亚二世与伊德里苏二世之拥立者。登多之子'
                '乌斯曼·扎基奉关杜之旗称埃楚而止（1835年，D5 a：“1835年努佩成为富拉尼帝国之一部”，英文维基引斯图尔特）；其后埃德吉一系之埃楚（吉亚、马扎、马阿祖·伊萨）或为对立者或为傀儡，'
                '比达之努佩埃米尔（1856年起）为索科托哈里发国之成员（v1.60 R1 a；X1286）。证据等级B（I4 v1.24）：王国最早同时代记载为19世纪旅行者（帕克1806年得自传闻，克拉珀顿1826年，兰德'
                '兄弟1830年），在中点（1683年）之后；17世纪末以前王表出自传说。')],
    phases=[P(1531, 1679, 'Tsoede and the early etsus', '措埃德与早期诸埃楚',
              'From Tsoede\'s unification of the Nupe towns (1531, tradition): the bronzes credited to him, the early etsus at Nupeko and Gbara, until the accession '
              'of Abdu Waliyi (1679), with whom the independent list begins.',
              '自措埃德统一努佩诸镇（1531年，传说）起：归于其名下之青铜器，早期诸埃楚驻努佩科与格巴拉，至阿卜杜·瓦利伊即位（1679年，独立王表自此始）止。'),
            P(1679, 1759, 'The dated etsus of Gbara', '格巴拉有年代之诸埃楚',
              'From Abdu Waliyi (1679): a dated succession of short reigns, the wars with Oyo across the Niger, until the first reign of Ma\'azu (1759).',
              '自阿卜杜·瓦利伊（1679年）起：有年代而诸王在位短促，渡尼日尔河与奥约交战，至马阿祖首次即位（1759年）止。'),
            P(1759, 1796, 'The reigns of Ma\'azu', '马阿祖之世',
              'From Ma\'azu\'s first reign (1759): Islam at court under Jibrin\'s successors, Ma\'azu\'s campaigns into northern Yorubaland, until the civil war (1796).',
              '自马阿祖首次即位（1759年）起：吉布林之后伊斯兰入宫廷，马阿祖征入约鲁巴北部，至内战（1796年）止。'),
            P(1796, 1835, 'Civil war and the Fulani kingmakers', '内战与富拉尼拥立者',
              'From the war between Jimada and Majiya II (1796): the kingdom split until 1805, the rise of malam Dendo at Raba, Idrisu II and Majiya II, until Usman '
              'Zaki took the title (1835).',
              '自吉马达与马吉亚二世之战（1796年）起：国家分裂至1805年，学者登多于拉巴崛起，伊德里苏二世与马吉亚二世，至乌斯曼·扎基称埃楚（1835年）止。')],
    ratings={}, source=NUP_SRC, reason_en='S297 C041 add: the Nupe kingdom of the Edegi line (D5 a, to 1835)')
WAR = d.add_polity(
    fields=dict(name_en='Kingdom of Warri', name_zh='瓦里王国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Ginuwa', founder_zh='吉努瓦',
                evidence_tier='A', enwiki='Kingdom of Warri', wikidata='Q6412679'),
    spans=[dict(start=1480, end=1848, start_precision=CI, end_precision=EX, certainty=PR, source=WAR_SRC,
                note_en=TAG[0] + 'The Itsekiri kingdom of the Olu in the western Niger delta (S297 C030), also called Iwere: by Benin and Itsekiri tradition Ginuwa, a son '
                'of Oba Olua of Benin, settled at Ijala and founded the kingdom (c. 1480); his son Ijijen reached Ode-Itsekiri (Big Warri). Probably subordinate to '
                'Benin in its first years (Moore), it had its own kings, wars and foreign relations. Portuguese missionaries came in the 16th century; from Dom '
                'Sebastião Atorongboye (1597) every Olu was a Catholic, his son Dom Domingos studied at Coimbra (1600–1611) and married a Portuguese noblewoman, and '
                'Olu Antonio Domingos wrote to the Pope (1652). A naval power of war canoes, Warri controlled the trade of the Benin and Forcados rivers under '
                'Erejuwa (1760–1795). Ends with the death of Olu Akengbuwa (14 June 1848), after which a dynastic crisis left the throne empty for 88 years (D2 a): the '
                'trading houses ruled without a king, and the office of Governor of the Benin River that their chiefs held from 1851 was created at the insistence '
                'of the British consul Beecroft (recorded X1287); the kingship was restored only in 1936 under British rule. Evidence tier A (I4 v1.24): first '
                'contemporary record the Portuguese letters of the late 16th century (written records from 1570, enwiki), within the first half (midpoint 1664).',
                note_zh=TAG[1] + '尼日尔三角洲西部奥卢之伊策基里王国（S297 C030），亦称伊韦雷：依贝宁与伊策基里传说，贝宁奥巴奥卢瓦之子吉努瓦定居伊贾拉而建国（约1480年）；其子伊吉延始至奥德伊策'
                '基里（大瓦里）。立国之初或臣属贝宁（摩尔），然自有国王、战争与外交。16世纪葡萄牙传教士至；自唐·塞巴斯蒂昂·阿托龙博耶（1597年）起历代奥卢皆奉天主教，其子唐·多明戈斯就学科英布拉'
                '（1600—1611年）并娶葡萄牙贵女，奥卢安东尼奥·多明戈斯致书教皇（1652年）。瓦里以战船称雄水上，埃雷朱瓦时（1760—1795年）控制贝宁河与福卡多斯河之贸易。奥卢阿肯布瓦去世'
                '（1848年6月14日）而止，此后王室危机致王位空悬88年（D2 a）：诸商号无王而治，其首领自1851年所任之“贝宁河总督”一职系应英国领事比克罗夫特之坚持而设（记于X1287）；王位迟至1936年'
                '方于英国治下恢复。证据等级A（I4 v1.24）：最早同时代记载为16世纪末葡萄牙书信（英文维基：文字记载始于1570年），在前半期内（中点1664年）。')],
    phases=[P(1480, 1570, 'Ginuwa and the first Olus', '吉努瓦与早期诸奥卢',
              'From Ginuwa\'s settlement at Ijala (c. 1480): the move to Ode-Itsekiri, Irame\'s banishment of the old gods, the integration of the Ekpenede, until the '
              'accession of Esigie (1570), when written records begin.',
              '自吉努瓦定居伊贾拉（约1480年）起：迁奥德伊策基里，伊拉梅逐旧神，埃克佩内德人之融合，至埃西吉即位（1570年，文字记载自此始）止。'),
            P(1570, 1674, 'The Catholic kings', '天主教诸王',
              'From Esigie\'s accession (1570): the conversion of Atorongboye, Dom Domingos at Coimbra, the Luso-Itsekiri kings and the letter to the Pope, until Dom '
              'Matias\'s death (1674).',
              '自埃西吉即位（1570年）起：阿托龙博耶皈依，唐·多明戈斯就学科英布拉，葡伊混血诸王与致教皇书，至唐·马蒂亚斯去世（1674年）止。'),
            P(1674, 1760, 'Warri and the Atlantic trade', '瓦里与大西洋贸易',
              'From Abejoye (1674): the slave and cloth trade with the Portuguese and Dutch, firearms adopted by the navy, until the accession of Erejuwa (1760).',
              '自阿贝乔耶（1674年）起：与葡萄牙人及荷兰人之奴隶与布匹贸易，水军采用火器，至埃雷朱瓦即位（1760年）止。'),
            P(1760, 1848, 'Erejuwa and Akengbuwa', '埃雷朱瓦与阿肯布瓦',
              'From Erejuwa\'s accession (1760): control of the rivers to the Calabar tributaries (Landolphe), the palm-oil trade, until the death of Akengbuwa (1848).',
              '自埃雷朱瓦即位（1760年）起：控制诸河直至卡拉巴尔诸支流（朗多尔夫），棕榈油贸易，至阿肯布瓦去世（1848年）止。')],
    ratings={}, source=WAR_SRC, reason_en='S297 C030 add: the Itsekiri kingdom of Warri (D2 a, to 1848)')
for p_ in (NUP, WAR):
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
SRC[NUP], SRC[WAR] = NUP_SRC, WAR_SRC
ALL = (IFE, BEN, SOK, ZAZ, KAT, NUP, WAR)

# relations
d.add_relation(NUP, SOK, 'succeeded_by', start='1835', certainty=PR, source=NUP_SRC, note_en='Usman Zaki etsu under the flag of Gwandu: the Nupe (Bida) Emirate in the caliphate',
               note_zh='乌斯曼·扎基奉关杜之旗为埃楚：哈里发国中之努佩（比达）埃米尔国')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def keep(pid_, upto=None, end=None):
    """The existing phases of a polity (unchanged), the last one optionally given a new end."""
    out = []
    for p_ in sorted(d.phases(pid_), key=lambda q: int(q['start'])):
        if upto is not None and int(p_['start']) > upto:
            continue
        out.append({k: p_[k] for k in ('start', 'end', 'name_en', 'name_zh', 'note_en', 'note_zh')})
    if end is not None:
        out[-1]['end'] = str(end)
    return out
PH = {}
PH[IFE] = d.rephase(IFE, [
    P(1000, 1200, 'The walled city of Oduduwa', '奥杜杜瓦之城',
      'From the first wall of Ile-Ife and the victory of the Oduduwa group over the Obatala house (10th–11th centuries): a capital of a well-established kingdom '
      'by the early 11th century, glass beads traded to the Niger bend, until the naturalistic sculpture of the late 12th century.',
      '自伊莱-伊费筑第一道城墙、奥杜杜瓦一派胜奥巴塔拉一系（10—11世纪）起：至11世纪初已为成熟王国之都，玻璃珠远销尼日尔河曲，至12世纪末写实雕塑出现止。',
      long_=('known from archaeology alone, with no datable reign or event', '仅据考古可知，无可定年之在位或事件')),
    P(1200, 1370, 'The classical period', '古典时期',
      'From the naturalistic heads and the second wall (c. 1200): potsherd pavements, the bead road to the Sahel, rule from Oyo to Ijebu and the city of the '
      'mid-14th century, until the decline of the pavements (late 14th century).',
      '自写实首像与第二道城墙（约1200年）起：陶片铺地，通萨赫勒之珠路，统治自奥约至伊杰布，14世纪中叶之大城，至14世纪末铺地衰落止。',
      long_=('the archaeological sequence gives no sharper turning point inside the classical period', '考古序列于古典时期内无更清晰之转折')),
    P(1370, 1420, 'The late classical decades', '古典晚期',
      'From the end of pavement building (late 14th century): depopulation and the rise of Oyo and Benin, until the end of the classical period (c. 1420).',
      '自铺地营建终止（14世纪末）起：人口减少，奥约与贝宁兴起，至古典时期结束（约1420年）止。')], source=SRC[IFE])
PH[BEN] = d.rephase(BEN, [
    P(1200, 1255, 'Ile-Ibinu', '伊莱-伊比努',
      'From Eweka I\'s coronation at Usama (c. 1200): the Ife dynasty among the uzama chiefs, the short reigns of Uwakhuahen and Ehenmihen, until Ewedo\'s '
      'accession (1255).', '自埃韦卡一世于乌萨马加冕（约1200年）起：伊费王统处乌扎马诸酋之间，乌瓦胡阿亨与埃亨米亨之短促在位，至埃韦多即位（1255年）止。'),
    P(1255, 1440, 'Ubini', '乌比尼',
      'From Ewedo\'s accession (1255): the palace moved to Edo, the state renamed Ubini, a palace bureaucracy and Oguola\'s brass-casting, until Ewuare\'s seizure '
      'of the throne (1440).', '自埃韦多即位（1255年）起：宫室迁埃多，国名改乌比尼，宫廷官僚与奥古奥拉之铸铜，至埃瓦雷夺位（1440年）止。',
      long_=('the king list runs on with no datable turning point between Ewedo and Ewuare', '王表延续，自埃韦多至埃瓦雷无可定之转折')),
    P(1440, 1504, 'Ewuare and the warrior kings', '埃瓦雷与武王',
      'From Ewuare\'s coup (1440): the inner wall and moat, conquests among the Edo-speaking peoples, the city renamed Edo, the Portuguese (1485), Ozolua the '
      'Conqueror, until Esigie\'s accession (1504).', '自埃瓦雷政变（1440年）起：内城墙与壕沟，征服操埃多语诸族，城改名埃多，葡萄牙人至（1485年），征服者奥佐卢阿，至埃西吉即位（1504年）止。'),
    P(1504, 1606, 'Esigie, Orhogbua and Ehengbuda', '埃西吉、奥尔霍格布瓦与埃亨布达',
      'From Esigie\'s accession (1504): the defeat of Igala (1515–1516), the embassy to Portugal, Queen Idia, Orhogbua and the Lagos lagoon, until the death of '
      'Ehengbuda, the last warrior king (1606).', '自埃西吉即位（1504年）起：败伊加拉（1515—1516年），遣使葡萄牙，王太后伊迪娅，奥尔霍格布瓦与拉各斯潟湖，至末代武王埃亨布达去世（1606年）止。'),
    P(1606, 1689, 'The power of the chiefs', '诸酋专权',
      'From Ohuan\'s accession (1606): the loss of the western conquests, officials controlling trade and army, short reigns after the end of the father-to-son '
      'line (1641), until the outbreak of the civil war (c. 1689).', '自奥胡安即位（1606年）起：失西部所征之地，官员控制贸易与军队，父子相承之系断绝（1641年）后诸王在位短促，至内战爆发（约1689年）止。'),
    P(1689, 1713, 'The civil war', '内战',
      'From the revolt of Iyase Ode and the lesser officials (c. 1689): the sack of Benin City, Ewuakpe\'s negotiated peace, the succession war of Ozuere and '
      'Akenzua, until Akenzua\'s accession (1713).', '自伊亚塞·奥德与下级官员起事（约1689年）起：贝宁城遭劫，埃乌阿克佩议和，奥祖埃雷与阿肯祖瓦争位之战，至阿肯祖瓦即位（1713年）止。'),
    P(1713, 1816, 'The restored monarchy', '君权之复',
      'From Akenzua I\'s accession (1713): his victory with the Ezomo (1721), the reconquest of the rebel areas, the wealth of the European trade, Akengbuda\'s '
      'long reign, until Osemwende\'s accession (1816).', '自阿肯祖瓦一世即位（1713年）起：与埃佐莫共胜（1721年），收复叛地，欧洲贸易之富，阿肯布达之久治，至奥塞姆文德即位（1816年）止。'),
    P(1816, 1897, 'Palm oil and the British', '棕榈油与英国人',
      'From Osemwende\'s accession (1816): the palm-oil trade under royal control, Burton\'s visit (1862), the refused treaties of the 1880s, the Gallwey treaty '
      '(1892), until the expedition of 1897.', '自奥塞姆文德即位（1816年）起：王室控制之棕榈油贸易，伯顿来访（1862年），1880年代屡拒订约，加尔韦条约（1892年），至1897年之远征止。')],
    source=SRC[BEN])
PH[SOK] = d.rephase(SOK, [
    P(1804, 1817, 'The jihad of Usman dan Fodio', '奥斯曼·丹·福迪奥之圣战',
      'From the hijra to Gudu and Usman\'s election (1804): Tabkin Kwotto, the fall of the Hausa capitals and Alkalawa (1808), the founding of Sokoto (1809), the '
      'division between Bello and Abdullahi (1812), until Usman\'s death (1817).',
      '自迁往古杜、奥斯曼被推举（1804年）起：塔布金夸托之战，豪萨诸都与阿尔卡拉瓦陷落（1808年），建索科托（1809年），贝洛与阿卜杜拉希分治（1812年），至奥斯曼去世（1817年）止。'),
    P(1817, 1837, 'Muhammad Bello', '穆罕默德·贝洛',
      'From Bello\'s accession as sultan (1817): the revolt of Abd al-Salam, the war with Bornu, ribats on the frontiers, Clapperton\'s visits, Gawakuke (1836), '
      'until Bello\'s death (1837).', '自贝洛即苏丹位（1817年）起：阿卜杜·萨拉姆之叛，与博尔努之战，边疆之堡寨，克拉珀顿来访，加瓦库凯之战（1836年），至贝洛去世（1837年）止。'),
    P(1837, 1859, 'Atiku and Aliyu Babba', '阿蒂库与阿利尤·巴巴',
      'From Atiku\'s accession (1837): the wars with Gobir, Maradi and Kebbi, the restoration of Kebbi at Argungu (1849), the Hadejia revolt, until Aliyu Babba\'s '
      'death (1859).', '自阿蒂库即位（1837年）起：与戈比尔、马拉迪及凯比之战，凯比于阿尔贡古复国（1849年），哈德贾之叛，至阿利尤·巴巴去世（1859年）止。'),
    P(1859, 1881, 'The mid-century caliphate', '世纪中叶之哈里发国',
      'From Ahmadu Atiku\'s accession (1859): the end of the Hadejia revolt (1863), the treaty with Kebbi (1867), slave plantations and the expansion of Bida and '
      'Adamawa, until Mu\'azu\'s death (1881).', '自艾哈迈杜·阿蒂库即位（1859年）起：哈德贾之叛平定（1863年），与凯比订约（1867年），奴隶种植园与比达、阿达马瓦之扩张，至穆阿祖去世（1881年）止。'),
    P(1881, 1903, 'Umaru, Abd al-Rahman and the British', '乌马鲁、阿卜杜·拉赫曼与英国人',
      'From Umaru\'s accession (1881): the Royal Niger Company treaties (1885), the Mahdist challenge, the Yusufawa revolt in Kano, the Company\'s conquest of '
      'Bida and Ilorin (1897), until the fall of Sokoto and Burmi (1903).',
      '自乌马鲁即位（1881年）起：皇家尼日尔公司条约（1885年），马赫迪派之挑战，卡诺之尤苏法瓦叛乱，公司征服比达与伊洛林（1897年），至索科托陷落与布尔米之战（1903年）止。')],
    source=SRC[SOK])
d.set_phase('P00451-07', end='1808', source=SRC[ZAZ], reason='D3 a (S301): the phase ends at the fall of Zaria; Zuba and Abuja follow')
PH[ZAZ] = d.rephase(ZAZ, keep(ZAZ) + [
    P(1808, 1828, 'Zuba', '祖巴',
      'From the fall of Zaria (31 December 1808): Muhammad Makau and the Hausa nobility at the Koro town of Zuba, until Abu Ja founded Abuja (1828).',
      '自扎里亚陷落（1808年12月31日）起：穆罕默德·马考与豪萨贵族居科罗人之祖巴镇，至阿布·贾建阿布贾（1828年）止。'),
    P(1828, 1902, 'Abuja', '阿布贾',
      'From the founding of Abuja (1828): its walls against Zaria, trade with Bida and Zaria under Abu Kwaka, Ibrahim\'s reign, until the British occupation '
      '(1902).', '自建阿布贾（1828年）起：城墙御扎里亚，阿布·夸卡时与比达及扎里亚通商，易卜拉欣之治，至英国占领（1902年）止。')], source=SRC[ZAZ])
PH[KAT] = d.rephase(KAT, keep(KAT) + [
    P(1851, 1899, 'Dan Baskore and the last kings of Maradi', '丹·巴斯科雷与马拉迪末代诸王',
      'From Dan Baskore\'s accession (1851, WorldStatesmen; 1854, Smith): the walls of Maradi, raids into Katsina, Daura, Kano and Zaria, the alternating kings of the 1890s, until the '
      'Voulet–Chanoine mission (1899).', '自丹·巴斯科雷即位（1851年，WorldStatesmen；1854年，史密斯）起：马拉迪城墙，袭卡齐纳、多拉、卡诺与扎里亚，1890年代诸王交替，至沃莱—沙努安远征（1899年）止。')], source=SRC[KAT])

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CI, ep=CI, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', src=None, **f):
    global N_ADD
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- Benin: 35 legacy rows (enwiki "Oba of Benin" after Ben-Amos 1995; the History Files list; WorldStatesmen from 1689). The legacy dates were
#     Egharevba's (Eweka I from 1180); Ben-Amos's are entered, with Egharevba's in the note where they differ.
BA, BAZ = 'enwiki (Ben-Amos) and the History Files', '英文维基（本-阿莫斯）与History Files'
BW, BWZ = 'WorldStatesmen', 'WorldStatesmen'
for rid, s, e, sp, ep, cert, ren, nen, nzh in [
        ('R009074', 1200, 1235, CI, CI, DI, None, f'{BA} c. 1200–1235; Egharevba 1180–1246; crowned with regalia sent from Ife by his father Oranmiyan', f'{BAZ}作约1200—1235年；埃加雷瓦作1180—1246年；以其父奥兰米扬自伊费所送王器加冕'),
        ('R009075', 1235, 1243, CI, CI, DI, ('Uwakhuahen', '乌瓦胡阿亨'), f'{BA} 1235–1243; Egharevba 1246–1250', f'{BAZ}作1235—1243年；埃加雷瓦作1246—1250年'),
        ('R009076', 1243, 1255, CI, CI, DI, ('Ehenmihen', '埃亨米亨'), f'{BA} 1243–1255; Egharevba 1250–1260', f'{BAZ}作1243—1255年；埃加雷瓦作1250—1260年'),
        ('R009077', 1255, 1280, CI, CI, DI, None, f'{BA} 1255–1280; moved the palace to Edo and renamed the state Ubini', f'{BAZ}作1255—1280年；迁宫于埃多并改国名为乌比尼'),
        ('R009078', 1280, 1295, CI, CI, DI, None, f'{BA} 1280–1295; brass-casting introduced from Ife in his reign (tradition)', f'{BAZ}作1280—1295年；传说其时自伊费传入铸铜'),
        ('R009079', 1295, 1299, CI, CI, DI, None, f'{BA} 1295–1299', f'{BAZ}作1295—1299年'),
        ('R009080', 1299, 1334, CI, CI, DI, None, f'{BA} 1299–1334', f'{BAZ}作1299—1334年'),
        ('R009081', 1334, 1370, CI, CI, DI, None, f'{BA} 1334–1370', f'{BAZ}作1334—1370年'),
        ('R009082', 1370, 1400, CI, CI, DI, None, f'{BA} 1370–1400', f'{BAZ}作1370—1400年'),
        ('R009083', 1400, 1430, CI, CI, DI, None, f'{BA} 1400–1430', f'{BAZ}作1400—1430年'),
        ('R009084', 1430, 1440, CI, CI, DI, None, f'{BA} 1430–1440; overthrown by his brother Ewuare', f'{BAZ}作1430—1440年；为其弟埃瓦雷所推翻'),
        ('R009085', 1440, 1473, CI, CI, PR, ('Ewuare the Great', '大埃瓦雷'), f'{BA} 1440–1473; Britannica: established hereditary succession and expanded the kingdom', f'{BAZ}作1440—1473年；不列颠百科：确立世袭并扩张王国'),
        ('R009086', 1473, 1473, CI, CI, PR, None, f'{BA}: reigned fourteen days (1473)', f'{BAZ}：在位十四日（1473年）'),
        ('R009087', 1473, 1480, CI, CI, DI, None, f'enwiki 1473–1480; the History Files 1473–1483', '英文维基作1473—1480年；History Files作1473—1483年'),
        ('R009088', 1483, 1504, CI, CI, PR, None, f'{BA} 1483–1504; Britannica "Ozolua the Conqueror (c. 1481–c. 1504)"', f'{BAZ}作1483—1504年；不列颠百科作“征服者奥佐卢阿（约1481—约1504年）”'),
        ('R009089', 1504, 1550, CI, CI, PR, None, f'{BA} 1504–1550; defeated Igala (1515–1516) and sent an envoy to Portugal', f'{BAZ}作1504—1550年；败伊加拉（1515—1516年）并遣使葡萄牙'),
        ('R009090', 1550, 1578, CI, CI, PR, None, f'{BA} 1550–1578', f'{BAZ}作1550—1578年'),
        ('R009091', 1578, 1606, CI, CI, PR, None, f'{BA} 1578–1606; the last of the warrior kings', f'{BAZ}作1578—1606年；末代武王'),
        ('R009092', 1606, 1641, CI, CI, PR, None, f'{BA} 1606–1641; the father-to-son line from Eweka I may end with him (enwiki)', f'{BAZ}作1606—1641年；自埃韦卡一世以来父子相承之系或止于其身（英文维基）'),
        ('R009093', 1641, 1661, CI, CI, PR, None, f'{BA} 1641–1661', f'{BAZ}作1641—1661年'),
        ('R009094', 1661, 1669, CI, CI, PR, None, f'{BA} 1661–1669', f'{BAZ}作1661—1669年'),
        ('R009095', 1669, 1675, CI, CI, PR, None, f'{BA} 1669–1675', f'{BAZ}作1669—1675年'),
        ('R009096', 1675, 1684, CI, CI, PR, ('Ahenkpaye', '阿亨克帕耶'), f'{BA} 1675–1684', f'{BAZ}作1675—1684年'),
        ('R009097', 1684, 1689, CI, CI, PR, None, f'{BA} 1684–1689', f'{BAZ}作1684—1689年'),
        ('R009098', 1689, 1700, EX, EX, C, ('Oroghene', '奥罗盖内'), f'{BA} and {BW} 1689–1700 (Oreoghenen)', f'{BAZ}与{BWZ}作1689—1700年（奥雷奥盖嫩）'),
        ('R009099', 1700, 1712, EX, EX, C, None, f'{BA} and {BW} 1700–1712; the civil war with Iyase Ode', f'{BAZ}与{BWZ}作1700—1712年；与伊亚塞·奥德之内战'),
        ('R009100', 1712, 1713, EX, EX, C, None, f'{BA} and {BW} 1712–1713; fought his brother Akenzua with the Iyase Ode until 1721', f'{BAZ}与{BWZ}作1712—1713年；与伊亚塞·奥德共战其弟阿肯祖瓦至1721年'),
        ('R009101', 1713, 1735, EX, EX, C, None, f'{BA} and {BW} 1713–1735 ("Nisonorho"); the data had 1740', f'{BAZ}与{BWZ}作1713—1735年（“尼索诺尔霍”）；原数据作1740年'),
        ('R009102', 1735, 1750, EX, EX, C, ('Eresonyen', '埃雷松延'), f'{BA} and {BW} 1735–1750', f'{BAZ}与{BWZ}作1735—1750年'),
        ('R009103', 1750, 1804, EX, EX, C, None, f'{BA} and {BW} 1750–1804', f'{BAZ}与{BWZ}作1750—1804年'),
        ('R009104', 1804, 1816, EX, EX, PR, None, f'{BA} and {BW} 1804–1816; the History Files notes a start in 1814 after an interregnum', f'{BAZ}与{BWZ}作1804—1816年；History Files载或于空位后1814年即位'),
        ('R009105', 1816, 1816, EX, EX, C, ('Ogbebor', '奥格贝博尔'), f'{BA} and {BW}: eight months in 1816', f'{BAZ}与{BWZ}：1816年在位八月'),
        ('R009106', 1816, 1848, EX, EX, DI, ('Osemwede', '奥塞姆韦德'), f'enwiki 1816–1848; {BW} and the History Files 1816–1851', f'英文维基作1816—1848年；{BWZ}与History Files作1816—1851年'),
        ('R009107', 1848, 1888, EX, EX, DI, None, f'enwiki 1848–1888; {BW} and the History Files 1851–1888', f'英文维基作1848—1888年；{BWZ}与History Files作1851—1888年'),
        ('R009108', 1888, 1897, EX, EX, C, ('Ovonramwen Nogbaisi', '奥冯拉姆文·诺格拜西'), f'{BA} and {BW} 1888 – 9 September 1897 (deposed; exiled to Calabar, d. 1914)', f'{BAZ}与{BWZ}作1888年—1897年9月9日（被废；流放卡拉巴尔，卒于1914年）')]:
    chk(BEN, rid, s, e, cert, nen, nzh, 'title.oba', sp=sp, ep=ep)
    if ren:
        d.rename_ruler(rid, source=SRC[BEN], name_en=ren[0], name_zh=ren[1], reason='spelling of the enwiki list (Ben-Amos)')

# --- Sokoto: 12 legacy rows (enwiki "List of sultans of Sokoto" and WorldStatesmen, both with day dates)
for rid, s, e, title, nen, nzh in [
        ('R016778', 1804, 1817, 'title.amir_al_muminin', 'WorldStatesmen 21 February 1804 – 20 April 1817 (amir al-mu\'minin; did not take the title of sultan)', 'WorldStatesmen作1804年2月21日—1817年4月20日（信士的长官；未称苏丹）'),
        ('R016779', 1817, 1837, 'title.sultan_of_sokoto', 'enwiki 21 April 1817 – 25 October 1837; WorldStatesmen 20 April 1817 – 26 October 1837', '英文维基作1817年4月21日—1837年10月25日；WorldStatesmen作1817年4月20日—1837年10月26日'),
        ('R016780', 1837, 1842, 'title.sultan_of_sokoto', 'enwiki 26 October 1837 – 23 November 1842 (WorldStatesmen the same)', '英文维基作1837年10月26日—1842年11月23日（WorldStatesmen同）'),
        ('R016781', 1842, 1859, 'title.sultan_of_sokoto', 'enwiki 30 November 1842 – 21 October 1859 (WorldStatesmen the same)', '英文维基作1842年11月30日—1859年10月21日（WorldStatesmen同）'),
        ('R016782', 1859, 1866, 'title.sultan_of_sokoto', 'enwiki 24 October 1859 – 2 November 1866 (WorldStatesmen the same)', '英文维基作1859年10月24日—1866年11月2日（WorldStatesmen同）'),
        ('R016783', 1866, 1867, 'title.sultan_of_sokoto', 'enwiki 6 November 1866 – 18 October 1867; WorldStatesmen 2 November 1866 – 20 October 1867', '英文维基作1866年11月6日—1867年10月18日；WorldStatesmen作1866年11月2日—1867年10月20日'),
        ('R016784', 1867, 1873, 'title.sultan_of_sokoto', 'enwiki 21 October 1867 – 12 March 1873 (WorldStatesmen the same)', '英文维基作1867年10月21日—1873年3月12日（WorldStatesmen同）'),
        ('R016785', 1873, 1877, 'title.sultan_of_sokoto', 'enwiki 16 March 1873 – 28 March 1877 (WorldStatesmen the same)', '英文维基作1873年3月16日—1877年3月28日（WorldStatesmen同）'),
        ('R016786', 1877, 1881, 'title.sultan_of_sokoto', 'enwiki 6 April 1877 – 26 September 1881; WorldStatesmen to 28 September', '英文维基作1877年4月6日—1881年9月26日；WorldStatesmen作至9月28日'),
        ('R016787', 1881, 1891, 'title.sultan_of_sokoto', 'enwiki 3 October 1881 – 25 March 1891 (WorldStatesmen the same)', '英文维基作1881年10月3日—1891年3月25日（WorldStatesmen同）'),
        ('R016788', 1891, 1902, 'title.sultan_of_sokoto', 'enwiki 25 March 1891 – 10 October 1902 (WorldStatesmen the same)', '英文维基作1891年3月25日—1902年10月10日（WorldStatesmen同）'),
        ('R016789', 1902, 1903, 'title.sultan_of_sokoto', 'enwiki 13 October 1902 – 15 March 1903, when Sokoto fell; killed at Burmi (27 July 1903)', '英文维基作1902年10月13日—1903年3月15日索科托陷落；战死于布尔米（1903年7月27日）')]:
    chk(SOK, rid, s, e, C, nen, nzh, title, sp=EX, ep=EX)

# --- Zazzau at Zuba and Abuja (D3 a): Makau's row extended; 3 rows added (enwiki "Suleja Emirate" and WorldStatesmen "Abuja", the same list)
r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == 'R007634')
assert r_['name_en'] == 'Makkam' and r_['end'] == '1808'
d.set_ruler('R007634', source=SRC[ZAZ], end='1825', end_precision=EX,
            note_en=r_['note_en'] + '; at Zuba from 1808 with the title Sarkin Zazzau until his death in 1825 (enwiki "Suleja Emirate" and WorldStatesmen "Abuja", '
            'which date his reign from 1804)', note_zh=r_['note_zh'] + '；1808年起居祖巴，保留扎造王号，至1825年去世（英文维基《苏莱贾埃米尔国》与WorldStatesmen“阿布贾”，二者自1804年起算其在位）',
            reason='D3 a (S301): Zazzau continued at Zuba')
SA, SAZ = 'enwiki "Suleja Emirate" and WorldStatesmen "Abuja"', '英文维基《苏莱贾埃米尔国》与WorldStatesmen“阿布贾”'
for en, zh, aen, azh, s, e, sp, ep, nen, nzh in [
        ('Abu Ja', '阿布·贾', 'Jatau dan Ishaqu Jatau', '贾陶·丹·伊斯哈克·贾陶', 1825, 1851, EX, EX, f'{SA} 1825 – 2 August 1851; founded Abuja (1828) and took the title Sarkin Abuja beside Sarkin Zazzau', f'{SAZ}作1825年—1851年8月2日；建阿布贾（1828年），于扎造王号外兼称阿布贾王'),
        ('Abu Kwaka', '阿布·夸卡', 'Dogon Sarki', '多贡·萨尔基', 1851, 1877, EX, EX, f'{SA} 2 August 1851 – 29 July 1877; opened trade with Bida and Zaria', f'{SAZ}作1851年8月2日—1877年7月29日；开与比达及扎里亚之贸易'),
        ('Ibrahim Iyalai', '易卜拉欣·伊亚莱', 'Dodon Gwari', '多东·瓜里', 1877, 1902, EX, EX, f'{SA} 29 July 1877 – August 1902, when the British occupied Abuja', f'{SAZ}作1877年7月29日—1902年8月英国占领阿布贾')]:
    add(ZAZ, en, zh, s, e, C, nen, nzh, 'title.sarkin', sp=sp, ep=ep, alt_name_en=aen, alt_name_zh=azh)

# --- Katsina at Maradi (D4 a): WorldStatesmen "Maradi" (Sarkin Katsina from 1807); Smith and Johnston for Dan Kasawa and Dan Baskore
MW, MWZ = 'WorldStatesmen "Maradi"', 'WorldStatesmen“马拉迪”'
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Dan Kasawa', '丹·卡萨瓦', 1819, 1830, CI, EX, PR, f'{MW} 1807–1830 (son of Agwaragi; led the Katsinawa in exile from 1807); at Maradi from the revolt of c. 1819; Smith: died c. 1831', f'{MWZ}作1807—1830年（阿格瓦拉吉之子；1807年起率流亡之卡齐纳人）；约1819年起事后居马拉迪；史密斯：约卒于1831年'),
        ('Rauda', '劳达', 1830, 1835, EX, EX, PR, f'{MW} 1830–1835 (son of Magaji); routed with Ali of Gobir at Gawakuke (1836, enwiki)', f'{MWZ}作1830—1835年（马加吉之子）；与戈比尔之阿里共败于加瓦库凯（1836年，英文维基）'),
        ('Umaru Dan Mari', '乌马鲁·丹·马里', 1835, 1842, EX, EX, PR, f'{MW} 1835–1842 (son of Gwozo); defeated at Ruma (Smith)', f'{MWZ}作1835—1842年（格沃佐之子）；败于鲁马（史密斯）'),
        ('Binoni', '比诺尼', 1842, 1847, EX, EX, PR, f'{MW} 1842–1847 (son of Agwaragi)', f'{MWZ}作1842—1847年（阿格瓦拉吉之子）'),
        ('Dan Mahedi', '丹·马赫迪', 1847, 1850, EX, EX, PR, f'{MW} 1847–1850 (son of Agwaragi)', f'{MWZ}作1847—1850年（阿格瓦拉吉之子）'),
        ('Dan Baura', '丹·鲍拉', 1850, 1851, EX, EX, PR, f'{MW} 1850–1851 (son of Agwaragi)', f'{MWZ}作1850—1851年（阿格瓦拉吉之子）'),
        ('Dan Baskore', '丹·巴斯科雷', 1851, 1873, EX, EX, DI, f'{MW} 1851–1873 ("Labran", son of Rauda); Smith 1854–75; Johnston 1857–1879; walled Maradi', f'{MWZ}作1851—1873年（“拉布兰”，劳达之子）；史密斯作1854—1875年；约翰斯顿作1857—1879年；筑马拉迪城墙'),
        ('Barmu', '巴尔穆', 1873, 1878, EX, EX, PR, f'{MW} 1873–1878 (son of Dan Kasawa)', f'{MWZ}作1873—1878年（丹·卡萨瓦之子）'),
        ('Mazawaje', '马扎瓦杰', 1878, 1880, EX, EX, PR, f'{MW} 1878–1880 (son of Dan Kasawa)', f'{MWZ}作1878—1880年（丹·卡萨瓦之子）'),
        ('Malam', '马拉姆', 1880, 1882, EX, EX, PR, f'{MW} 1880–1882 (son of Dan Kasawa)', f'{MWZ}作1880—1882年（丹·卡萨瓦之子）'),
        ('Salao Mazallaji', '萨拉奥·马扎拉吉', 1882, 1887, EX, EX, PR, f'{MW} 1882–1887 (son of Dan Mahedi)', f'{MWZ}作1882—1887年（丹·马赫迪之子）'),
        ('Dan Kaka', '丹·卡卡', 1887, 1890, EX, EX, PR, f'{MW} 1887–1890 (Dan Gulbi, son of Dan Mari)', f'{MWZ}作1887—1890年（丹·古尔比，丹·马里之子）'),
        ('Dan Dadi', '丹·达迪', 1890, 1890, EX, EX, PR, f'{MW} 1890 (son of Binoni)', f'{MWZ}作1890年（比诺尼之子）'),
        ('Mijinyawa', '米金亚瓦', 1890, 1892, EX, EX, PR, f'{MW} 1890–1892, first reign (son of Barmu)', f'{MWZ}作1890—1892年，第一次（巴尔穆之子）'),
        ('Naybo', '奈博', 1892, 1894, EX, EX, PR, f'{MW} 1892–1894 (son of Dan Baura)', f'{MWZ}作1892—1894年（丹·鲍拉之子）'),
        ('Mijinyawa', '米金亚瓦', 1894, 1897, EX, EX, PR, f'{MW} 1894–1897, second reign', f'{MWZ}作1894—1897年，第二次'),
        ('Daci', '达奇', 1897, 1898, EX, EX, PR, f'{MW} 1897–1898, first reign (son of Binoni)', f'{MWZ}作1897—1898年，第一次（比诺尼之子）'),
        ('Kure', '库雷', 1898, 1898, EX, EX, PR, f'{MW} 1898, first reign (son of Malam)', f'{MWZ}作1898年，第一次（马拉姆之子）'),
        ('Daci', '达奇', 1898, 1898, EX, EX, PR, f'{MW} 1898, second reign', f'{MWZ}作1898年，第二次'),
        ('Mijinyawa', '米金亚瓦', 1898, 1898, EX, EX, PR, f'{MW} 1898, third reign', f'{MWZ}作1898年，第三次'),
        ('Kure', '库雷', 1898, 1899, EX, EX, PR, f'{MW} 1898–1904, second reign; entered to the French occupation (1899); under French rule to 1904 and again 1904–1920', f'{MWZ}作1898—1904年，第二次；录至法国占领（1899年）；法国治下在位至1904年，1904—1920年再任')]:
    add(KAT, en, zh, s, e, cert, nen, nzh, 'title.sarkin', sp=sp, ep=ep)

# --- Nupe (new): enwiki "Bida Emirate" after Stewart 1989; WorldStatesmen from 1679
NS, NSZ = 'enwiki (Stewart)', '英文维基（斯图尔特）'
NW, NWZ = 'WorldStatesmen "Nupe (Bida)"', 'WorldStatesmen“努佩（比达）”'
for en, zh, aen, azh, s, e, sp, ep, cert, role, nen, nzh in [
        ('Tsoede', '措埃德', 'Edegi', '埃德吉', 1531, 1591, CI, CI, DI, 'monarch', f'{NS} 1531–1591; WorldStatesmen: "Nupe state re-founded by Edegi" (1531); Britannica: captured Bida about 1531; tradition (Mason: a later invention)', f'{NSZ}作1531—1591年；WorldStatesmen：“埃德吉重建努佩国”（1531年）；不列颠百科：约1531年取比达；出自传说（梅森：后起附会）'),
        ('Shaba', '沙巴', 'Tsoacha', '措阿查', 1591, 1600, CI, CI, DI, 'monarch', f'{NS} 1591–1600', f'{NSZ}作1591—1600年'),
        ('Zaulla', '扎乌拉', 'Zagulla', '扎古拉', 1600, 1625, CI, CI, DI, 'monarch', f'{NS} 1600–1625', f'{NSZ}作1600—1625年'),
        ('Jiga', '吉加', 'Jia', '吉亚', 1625, 1670, CI, CI, DI, 'monarch', f'{NS} 1625–1670', f'{NSZ}作1625—1670年'),
        ('Mamman Wari', '马曼·瓦里', '', '', 1670, 1679, CI, CI, DI, 'monarch', f'{NS} 1670–1679', f'{NSZ}作1670—1679年'),
        ('Abdu Waliyi', '阿卜杜·瓦利伊', '', '', 1679, 1700, CI, CI, PR, 'monarch', f'{NS} and {NW} 1679–1700', f'{NSZ}与{NWZ}作1679—1700年'),
        ('Aliyu', '阿利尤', 'Alyu', '阿柳', 1700, 1710, CI, CI, PR, 'monarch', f'{NS} 1700–1710; {NW} 1700–1709', f'{NSZ}作1700—1710年；{NWZ}作1700—1709年'),
        ('Ganamace', '加纳马切', 'Saci', '萨奇', 1710, 1713, CI, CI, PR, 'monarch', f'{NS} and {NW} 1710–1713', f'{NSZ}与{NWZ}作1710—1713年'),
        ('Ibrahima', '易卜拉希马', '', '', 1713, 1717, CI, CI, PR, 'monarch', f'{NS} and {NW} 1713–1717', f'{NSZ}与{NWZ}作1713—1717年'),
        ('Idrisu I', '伊德里苏一世', 'Isa', '伊萨', 1717, 1721, CI, CI, PR, 'monarch', f'{NS} and {NW} 1717–1721', f'{NSZ}与{NWZ}作1717—1721年'),
        ('Tsado', '察多', 'Abdullahi Tsado I', '阿卜杜拉希·察多一世', 1721, 1742, CI, CI, PR, 'monarch', f'{NS} and {NW} 1721–1742', f'{NSZ}与{NWZ}作1721—1742年'),
        ('Abu Bakr Kolo', '阿布·巴克尔·科洛', '', '', 1742, 1746, CI, CI, PR, 'monarch', f'{NS} and {NW} 1742–1746', f'{NSZ}与{NWZ}作1742—1746年'),
        ('Jibrin', '吉布林', 'Jibrilu', '吉布里卢', 1746, 1759, CI, CI, PR, 'monarch', f'{NS} and {NW} 1746–1759; the first Muslim etsu (enwiki "Bida Emirate": c. 1770)', f'{NSZ}与{NWZ}作1746—1759年；首位穆斯林埃楚（英文维基《比达埃米尔国》作约1770年）'),
        ('Ma\'azu', '马阿祖', '', '', 1759, 1767, CI, CI, PR, 'monarch', f'{NS} and {NW} 1759–1767, first reign', f'{NSZ}与{NWZ}作1759—1767年，第一次'),
        ('Majiya I', '马吉亚一世', 'Zubayru', '祖拜鲁', 1767, 1777, CI, CI, PR, 'monarch', f'{NS} and {NW} 1767–1777', f'{NSZ}与{NWZ}作1767—1777年'),
        ('Iliyasu', '伊利亚苏', 'Muhammad Lafia', '穆罕默德·拉菲亚', 1777, 1778, CI, CI, PR, 'monarch', f'{NS} and {NW} 1777–1778', f'{NSZ}与{NWZ}作1777—1778年'),
        ('Ma\'azu', '马阿祖', '', '', 1778, 1795, CI, CI, PR, 'monarch', f'{NS} and {NW} 1778–1795, second reign; the kingdom at its height', f'{NSZ}与{NWZ}作1778—1795年，第二次；国势极盛'),
        ('Alikolo Tankari', '阿利科洛·坦卡里', '', '', 1795, 1795, CI, CI, PR, 'monarch', f'{NS} and {NW} 1795', f'{NSZ}与{NWZ}作1795年'),
        ('Mamma', '马马', '', '', 1795, 1796, CI, CI, PR, 'monarch', f'{NS} and {NW} 1795–1796', f'{NSZ}与{NWZ}作1795—1796年'),
        ('Jimada', '吉马达', '', '', 1796, 1805, CI, EX, PR, 'monarch', f'{NS} 1796–1805, in East Nupe; {NW}: etsu from 1796 with Mamma briefly restored, d. 1805', f'{NSZ}作1796—1805年，治东努佩；{NWZ}：1796年起为埃楚，其间马马一度复位，卒于1805年'),
        ('Majiya II', '马吉亚二世', '', '', 1796, 1805, CI, EX, PR, 'rival_claimant', f'{NS}: ruled West Nupe from 1796 until Jimada\'s death; {NW}: "in rebellion from 1796"', f'{NSZ}：1796年起治西努佩，至吉马达去世；{NWZ}：“1796年起反叛”'),
        ('Majiya II', '马吉亚二世', '', '', 1805, 1810, EX, CI, PR, 'monarch', f'{NS}: the kingdom reunited after 1805, to 1810 (first reign as sole etsu)', f'{NSZ}：1805年后国家重归统一，至1810年（首次独掌埃楚之位）'),
        ('Idrisu II', '伊德里苏二世', '', '', 1810, 1830, CI, CI, PR, 'monarch', f'{NS} and {NW} 1810–1830 (WorldStatesmen: in rebellion to 1849 after his deposition)', f'{NSZ}与{NWZ}作1810—1830年（WorldStatesmen：被废后反叛至1849年）'),
        ('Majiya II', '马吉亚二世', '', '', 1830, 1834, CI, CI, PR, 'monarch', f'{NS} and {NW} 1830–1834, second reign (d. 1835)', f'{NSZ}与{NWZ}作1830—1834年，第二次（卒于1835年）'),
        ('Tsado II', '察多二世', '', '', 1834, 1835, CI, CI, PR, 'monarch', f'{NS} 1834–1835 (Nupe "became part of the Fulani Empire" 1835); {NW} 1834–1836', f'{NSZ}作1834—1835年（1835年努佩“成为富拉尼帝国之一部”）；{NWZ}作1834—1836年')]:
    kw = dict(alt_name_en=aen, alt_name_zh=azh) if aen else {}
    add(NUP, en, zh, s, e, cert, nen, nzh, 'title.etsu', sp=sp, ep=ep, role=role, **kw)

# --- Warri (new): enwiki "Kingdom of Warri" § Kings; WorldStatesmen from 1674
WW, WWZ = 'WorldStatesmen "Warri"', 'WorldStatesmen“瓦里”'
WE, WEZ = 'enwiki', '英文维基'
for en, zh, aen, azh, s, e, sp, ep, cert, nen, nzh in [
        ('Ginuwa', '吉努瓦', '', '', 1480, 1510, CI, CI, DI, f'{WE} 1480–1510; son of Oba Olua of Benin (tradition); settled at Ijala', f'{WEZ}作1480—1510年；贝宁奥巴奥卢瓦之子（传说）；定居伊贾拉'),
        ('Ijijen', '伊吉延', 'Ogbowuru', '奥格博乌鲁', 1510, 1538, CI, CI, DI, f'{WE} 1510–1538; the first Olu at Ode-Itsekiri', f'{WEZ}作1510—1538年；首位居奥德伊策基里之奥卢'),
        ('Irame', '伊拉梅', '', '', 1538, 1550, CI, CI, DI, f'{WE} 1538–1550', f'{WEZ}作1538—1550年'),
        ('Ojoluwa', '奥乔卢瓦', '', '', 1550, 1570, CI, CI, DI, f'{WE} 1550–1570', f'{WEZ}作1550—1570年'),
        ('Esigie', '埃西吉', '', '', 1570, 1597, CI, CI, DI, f'{WE} 1570–1597', f'{WEZ}作1570—1597年'),
        ('Atorongboye', '阿托龙博耶', 'Dom Sebastião I', '唐·塞巴斯蒂昂一世', 1597, 1625, CI, CI, DI, f'{WE} 1597–1625, the first Catholic Olu; the article\'s text dates his coronation to 1570', f'{WEZ}作1597—1625年，首位天主教奥卢；条目正文定其加冕于1570年'),
        ('Atuwatse I', '阿图瓦策一世', 'Dom Domingos', '唐·多明戈斯', 1625, 1643, CI, CI, PR, f'{WE} 1625–1643; educated at Coimbra (1600–1611)', f'{WEZ}作1625—1643年；就学科英布拉（1600—1611年）'),
        ('Obanighenren', '奥巴尼根伦', 'Dom António Domingos', '唐·安东尼奥·多明戈斯', 1643, 1654, CI, CI, PR, f'{WE} 1643–1654; wrote to the Pope (1652)', f'{WEZ}作1643—1654年；致书教皇（1652年）'),
        ('Omoluyiri', '奥莫卢伊里', 'Dom Matias', '唐·马蒂亚斯', 1654, 1674, CI, CI, PR, f'{WE} 1654–1674', f'{WEZ}作1654—1674年'),
        ('Abejoye', '阿贝乔耶', 'Dom Luigi', '唐·路易吉', 1674, 1701, CI, CI, PR, f'{WE} 1674–1701; {WW} 1674–c. 1700', f'{WEZ}作1674—1701年；{WWZ}作1674—约1700年'),
        ('Akenjoye', '阿肯乔耶', 'Dom Sebastião II', '唐·塞巴斯蒂昂二世', 1701, 1709, CI, CI, PR, f'{WE} 1701–1709; {WW} c. 1700–17..', f'{WEZ}作1701—1709年；{WWZ}作约1700—17..年'),
        ('Omagboye', '奥马格博耶', 'Dom Miguel', '唐·米格尔', 1709, 1730, CI, CI, DI, f'{WE} 1709–1730; {WW} 17..–c. 1710', f'{WEZ}作1709—1730年；{WWZ}作17..—约1710年'),
        ('Akengboye', '阿肯格博耶', 'Dom Agostinho', '唐·阿戈斯蒂尼奥', 1730, 1734, CI, CI, DI, f'{WE} 1730–1734; {WW} c. 1710–c. 1735', f'{WEZ}作1730—1734年；{WWZ}作约1710—约1735年'),
        ('Atogbuwa', '阿托格布瓦', 'Dom Manuel Otobia', '唐·曼努埃尔·奥托比亚', 1734, 1760, CI, EX, PR, f'{WE} 1734–1760; {WW} c. 1735–1760', f'{WEZ}作1734—1760年；{WWZ}作约1735—1760年'),
        ('Erejuwa I', '埃雷朱瓦一世', 'Dom Sebastião Otobia', '唐·塞巴斯蒂昂·奥托比亚', 1760, 1795, EX, EX, C, f'{WE} and {WW} 1760–1795', f'{WEZ}与{WWZ}作1760—1795年'),
        ('Akengbuwa', '阿肯布瓦', 'Dom João', '唐·若昂', 1795, 1848, EX, EX, C, f'{WE} and {WW} 1795 – 14 June 1848; the last Catholic Olu', f'{WEZ}与{WWZ}作1795年—1848年6月14日；末代天主教奥卢')]:
    kw = dict(alt_name_en=aen, alt_name_zh=azh) if aen else {}
    add(WAR, en, zh, s, e, cert, nen, nzh, 'title.olu', sp=sp, ep=ep, **kw)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in (IFE, BEN, SOK):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Ife
A(IFE, 'government_type', 'gov.mon.elective', '', 1000, 1420, 'The Ooni chosen from the royal houses by the kingmakers (enwiki infobox: elective monarchy)', '奥尼由拥立者于王室诸支中推选（英文维基信息框：选举君主制）', cert=DI)
A(IFE, 'language', 'lang.yoruba', 'official', 1000, 1420, 'Yoruba, with other dialects and languages in the north (enwiki)', '约鲁巴语，北部另有他种方言与语言（英文维基）', cert=PR)
A(IFE, 'ethnic_group', 'eth.yoruba', 'ruling', 1000, 1420, 'The house of Oduduwa', '奥杜杜瓦王室', cert=C)
A(IFE, 'religion', 'rel.yoruba_religion', 'official', 1000, 1420, 'The cults of Oduduwa, Obatala and Ifa; the Ooni a sacred king', '奥杜杜瓦、奥巴塔拉与伊法之崇拜；奥尼为神圣之王', cert=C)
A(IFE, 'capital', 'place.ife', 'seat', 1000, 1420, 'Ile-Ife within its inner and outer walls', '内外城墙之内之伊莱-伊费', cert=C)
# Benin
A(BEN, 'government_type', 'gov.mon', '', 1200, 1440, 'The Oba beside the uzama, the hereditary kingmakers who had invited the dynasty', '奥巴与世袭拥立者乌扎马诸酋共治，后者迎立此王朝', cert=PR)
A(BEN, 'government_type', 'gov.mon.absolute', '', 1440, 1897, 'From Ewuare the Oba was the supreme political, judicial, economic and spiritual leader (Britannica), with hereditary succession', '自埃瓦雷起奥巴为最高之政治、司法、经济与宗教首领（不列颠百科），王位世袭', cert=PR)
A(BEN, 'language', 'lang.edo', 'official', 1200, 1897, 'Edo, the language of the court and the city', '埃多语，宫廷与都城之语言', cert=C)
A(BEN, 'ethnic_group', 'eth.edo', 'ruling', 1200, 1897, 'The Oba dynasty and the Edo chiefs', '奥巴王朝与埃多诸酋', cert=C)
A(BEN, 'religion', 'rel.edo_religion', 'official', 1200, 1897, 'The divine kingship and the state cults of the royal ancestors; Christian missions under Esigie did not last', '神圣王权与王室祖先之国家祭祀；埃西吉时之基督教传教未能持久', cert=C)
A(BEN, 'capital', 'place.edo', 'seat', 1200, 1897, 'Benin City (Edo); the first palace was at Usama, moved by Ewedo (1255)', '贝宁城（埃多）；最初宫室在乌萨马，埃韦多迁之（1255年）', cert=C)
# Sokoto
A(SOK, 'government_type', 'gov.theocracy', '', 1804, 1903, 'The caliph (amir al-mu\'minin, from Bello also sultan), elected by the council from the descendants of Usman dan Fodio, over the emirs', '哈里发（信士的长官，自贝洛起兼称苏丹）由议事会于奥斯曼·丹·福迪奥后裔中推选，统辖诸埃米尔', cert=C)
A(SOK, 'language', 'lang.classical_arabic', 'official', 1804, 1903, 'Arabic of the caliphate\'s government and its scholars\' writings (enwiki infobox)', '哈里发国政府与学者著述所用之阿拉伯语（英文维基信息框）', cert=C)
A(SOK, 'language', 'lang.hausa', 'majority', 1804, 1903, 'Hausa, the common language of the caliphate (enwiki infobox, with Fulfulde)', '豪萨语，哈里发国之通用语（英文维基信息框，并有富拉语）', cert=DI)
A(SOK, 'ethnic_group', 'eth.fula', 'ruling', 1804, 1903, 'The Fulani house of Usman dan Fodio and the Fulani emirs', '奥斯曼·丹·福迪奥之富拉尼家族与富拉尼埃米尔', cert=C)
A(SOK, 'religion', 'rel.sunni_islam', 'official', 1804, 1903, 'Maliki Sunni Islam and the Qadiriyya of the jihad', '马立克派逊尼伊斯兰与圣战之卡迪里耶', cert=C)
A(SOK, 'capital', 'place.sokoto', 'seat', 1809, 1903, 'Sokoto, founded as a camp (1809); Bello resided at Wurno in his last years', '索科托，1809年建营；贝洛晚年居武尔诺', cert=C)
A(SOK, 'capital', 'place.gwandu', 'secondary', 1812, 1903, 'Gwandu, Abdullahi\'s seat for the western emirates (with Bodinga 1811–1817 and Ambursa 1860–1876, enwiki infobox)', '关杜，阿卜杜拉希统西部诸埃米尔国之驻地（另有博丁加1811—1817年与安布尔萨1860—1876年，英文维基信息框）', cert=PR)
# Zazzau (D3 a): rows to 1808 extended to 1902; capitals at Zuba and Abuja
for attr, val, role, s in [('ethnic_group', 'eth.hausa', 'ruling', '1010'), ('language', 'lang.hausa', 'official', '1010'), ('religion', 'rel.hausa_animism', 'majority', '1456'),
                           ('religion', 'rel.sunni_islam', 'official', '1456'), ('government_type', 'gov.mon.elective', '', '1010')]:
    d.set_attribute(ZAZ, attr, val, role, s, end='1902', source=SRC[ZAZ], reason='D3 a (S301): the kingdom continued at Zuba and Abuja to 1902')
A(ZAZ, 'capital', 'place.zuba', 'seat', 1808, 1828, 'Zuba, the Koro town where Makau took refuge', '马考避居之科罗人祖巴镇', cert=PR)
A(ZAZ, 'capital', 'place.abuja_suleja', 'seat', 1828, 1902, 'Abuja (now Suleja), walled from 1829', '阿布贾（今苏莱贾），1829年起筑城墙', cert=C)
# Katsina at Maradi (D4 a)
GOVN = ('The sarki chosen by the electors from the royal lineages and ruling through titled officials and a council (the sarauta system)',
        '萨尔基由选王者于王族诸支中推选，以有爵官员与议事会施政（萨劳塔制）')
A(KAT, 'government_type', 'gov.mon.elective', '', 1819, 1899, *GOVN)
A(KAT, 'language', 'lang.hausa', 'official', 1819, 1899, 'Hausa, the language of the court and the people', '豪萨语，朝廷与民间之语言', cert=C)
A(KAT, 'ethnic_group', 'eth.hausa', 'ruling', 1819, 1899, 'Hausa ruling houses', '豪萨王室', cert=C)
A(KAT, 'religion', 'rel.sunni_islam', 'official', 1819, 1899, 'Muslim kings at Maradi', '马拉迪之穆斯林国王', cert=PR)
A(KAT, 'religion', 'rel.hausa_animism', 'majority', 1819, 1899, 'The Maradi chiefs kept the old cults beside Islam (Smith)', '马拉迪诸首领于伊斯兰外仍守旧祀（史密斯）', cert=DI)
A(KAT, 'capital', 'place.maradi', 'seat', 1819, 1899, 'Maradi on the Goulbi N\'Maradi, walled under Dan Baskore', '戈尔比恩马拉迪河畔之马拉迪，丹·巴斯科雷时筑城墙', cert=C)
# Nupe
A(NUP, 'government_type', 'gov.mon', '', 1531, 1835, 'The etsu over four zones of ranked officials; the Beni and Kede kingdoms within it (Britannica)', '埃楚统辖四区有品级之官员；贝尼与凯德二王国在其内（不列颠百科）', cert=PR)
A(NUP, 'language', 'lang.nupe', 'official', 1531, 1835, 'Nupe', '努佩语', cert=C)
A(NUP, 'ethnic_group', 'eth.nupe', 'ruling', 1531, 1835, 'The Edegi line of the etsus', '埃楚之埃德吉一系', cert=C)
A(NUP, 'religion', 'rel.african_traditional', 'official', 1531, 1770, 'The sacred kingship and the cults of the Nupe before the first Muslim etsu', '首位穆斯林埃楚之前努佩之神圣王权与诸崇拜', cert=PR)
A(NUP, 'religion', 'rel.sunni_islam', 'official', 1770, 1835, 'From Jibrin, the first Muslim etsu (c. 1770, enwiki)', '始于首位穆斯林埃楚吉布林（约1770年，英文维基）', cert=DI)
A(NUP, 'religion', 'rel.african_traditional', 'majority', 1770, 1835, 'The Nupe countryside kept the old religion', '努佩乡间仍守旧教', cert=DI)
A(NUP, 'capital', 'place.nupeko', 'seat', 1531, 1600, 'Nupeko, Tsoede\'s seat by tradition', '传说中措埃德之驻地努佩科', cert=DI)
A(NUP, 'capital', 'place.gbara', 'seat', 1600, 1796, 'Gbara, the royal town before the civil war', '内战前之王城格巴拉', cert=DI)
A(NUP, 'capital', 'place.raba', 'seat', 1796, 1835, 'Raba, seat of Majiya II and of malam Dendo', '马吉亚二世与学者登多之驻地拉巴', cert=DI)
# Warri
A(WAR, 'government_type', 'gov.mon', '', 1480, 1848, 'The Olu with the councils of chiefs (the Ologbotsere first among them)', '奥卢与诸酋议事会（以奥洛博策雷为首）', cert=PR)
A(WAR, 'language', 'lang.itsekiri', 'official', 1480, 1848, 'Itsekiri; the Catholic Olus also wrote Portuguese', '伊策基里语；天主教诸奥卢亦用葡萄牙文', cert=C)
A(WAR, 'ethnic_group', 'eth.itsekiri', 'ruling', 1480, 1848, 'The house of Ginuwa', '吉努瓦王室', cert=C)
A(WAR, 'religion', 'rel.african_traditional', 'official', 1480, 1597, 'The Itsekiri cults before the conversion of the Olus', '诸奥卢皈依前之伊策基里崇拜', cert=PR)
A(WAR, 'religion', 'rel.catholicism', 'official', 1597, 1848, 'Every Olu from Atorongboye (1597) to Akengbuwa was a Catholic (enwiki)', '自阿托龙博耶（1597年）至阿肯布瓦历代奥卢皆奉天主教（英文维基）', cert=PR)
A(WAR, 'religion', 'rel.african_traditional', 'majority', 1597, 1848, 'The people largely kept the old religion', '民众多守旧教', cert=DI)
A(WAR, 'capital', 'place.ode_itsekiri', 'seat', 1480, 1848, 'Ode-Itsekiri (Big Warri) from Ijijen; Ginuwa first settled at Ijala', '自伊吉延起居奥德伊策基里（大瓦里）；吉努瓦初居伊贾拉', cert=PR)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (IFE, 'alternative', 'Kingdom of Ife', '伊费王国', 1000, 1420, 'The name in Britannica and most accounts', '不列颠百科及多数著述所用之名'),
        (BEN, 'historiographic', 'Ile-Ibinu', '伊莱-伊比努', 1200, 1255, 'The name of Oranmiyan\'s tradition, the "land of vexation"', '奥兰米扬传说之名，“烦恼之地”'),
        (BEN, 'alternative', 'Ubini', '乌比尼', 1255, 1440, 'Ewedo\'s name for the state', '埃韦多所定之国名'),
        (BEN, 'alternative', 'Edo', '埃多', 1440, 1897, 'The name of the capital from c. 1470, extended to the state and its people', '约1470年起之都城名，后及于国家与人民'),
        (BEN, 'historiographic', 'Benin Empire', '贝宁帝国', 1440, 1606, 'The kingdom of the warrior kings in the literature', '著述中武王时代之王国'),
        (SOK, 'alternative', 'Sultanate of Sokoto', '索科托苏丹国', 1817, 1903, 'After the title of sultan taken by Bello', '因贝洛所称之苏丹号'),
        (SOK, 'historiographic', 'Fulani Empire', '富拉尼帝国', 1804, 1903, 'The name in Johnston and the colonial literature', '约翰斯顿与殖民时代著述所用之名'),
        (ZAZ, 'alternative', 'Abuja', '阿布贾', 1828, 1902, 'After Abu Ja\'s town; known later as the Suleja Emirate', '以阿布·贾之城为名；后称苏莱贾埃米尔国'),
        (KAT, 'alternative', 'Maradi', '马拉迪', 1819, 1899, 'The Katsina state in exile after its seat (WorldStatesmen "Maradi")', '流亡之卡齐纳国以驻地为名（WorldStatesmen“马拉迪”）'),
        (NUP, 'alternative', 'Nufe', '努费', 1531, 1835, 'The Hausa and Arabic name', '豪萨语与阿拉伯语之名'),
        (WAR, 'alternative', 'Iwere', '伊韦雷', 1480, 1848, 'The Itsekiri name of the kingdom (Oye Iwere)', '王国之伊策基里语名（奥耶伊韦雷）'),
        (WAR, 'alternative', 'Itsekiri Kingdom', '伊策基里王国', 1480, 1848, 'After its people', '以其民为名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh):
    return (a, ay, 'estimate', W, DI, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', W, DI, pen, pzh)
FOR = ('the forest belt, about 10–20 per km²; no published figure', '森林带，每平方公里约10—20人；无公开数字')
DEL = ('the creeks and islands of the delta; no published figure', '三角洲之溪流与岛屿；无公开数字')
SAV = ('the savanna of the middle belt, about 10–15 per km²; no published figure', '中部地带草原，每平方公里约10—15人；无公开数字')
SUD = ('the Sudan savanna, about 10–20 per km²; no published figure', '苏丹草原，每平方公里约10—20人；无公开数字')
CAL = ('about 12–15 per km² over the caliphate; no census before the British', '哈里发国全境每平方公里约12—15人；英国人到来前无普查')
def GA(yrs_, xen='', xzh=''):
    return (f'Cliopatria "Sokoto Caliphate" {yrs_}, drawn with the member emirates' + (f'; {xen}' if xen else ''),
            f'Cliopatria“索科托哈里发国”{yrs_}年，含成员埃米尔国' + (f'；{xzh}' if xzh else ''))
MEAS = {
    IFE: [E(30, 1100, 'Ile-Ife and the towns of the Ife confederacy', '伊莱-伊费及伊费联盟诸镇', 0.3, 1100, *FOR),
          (52, 1350, 'published', W, DI, 'enwiki infobox: 52,000 km² in the mid-14th century, from Owu and Oyo to Ijebu; no Cliopatria layer', '英文维基信息框：14世纪中叶5.2万平方公里，自奥武、奥约至伊杰布；Cliopatria无图层',
           0.8, 1350, 'estimate', W, DI, 'a capital of 70,000–105,000 (enwiki) in a kingdom of the forest belt', '都城七万至十万五千人（英文维基），处森林带之王国'),
          E(30, 1400, 'the shrunken kingdom of the early 15th century', '15世纪初收缩之王国', 0.4, 1400, *FOR)],
    BEN: [E(5, 1230, 'Benin City and the chiefdoms around it', '贝宁城及周围诸酋邦', 0.1, 1230, *FOR),
          E(10, 1350, 'the Edo heartland', '埃多腹地', 0.2, 1350, *FOR),
          E(40, 1480, 'the Edo-speaking lands conquered by Ewuare and Ozolua', '埃瓦雷与奥佐卢阿所征操埃多语诸地', 0.5, 1480, *FOR),
          E(70, 1560, 'from the Lagos lagoon to the western Niger delta, tributaries in eastern Yorubaland not counted', '自拉各斯潟湖至尼日尔三角洲西部，约鲁巴东部之纳贡者不计', 0.8, 1560, *FOR),
          E(50, 1650, 'after the loss of the western conquests', '失西部所征之地后', 0.6, 1650, *FOR),
          E(40, 1700, 'the kingdom in civil war', '内战中之王国', 0.5, 1700, *FOR),
          E(50, 1760, 'the restored kingdom under Akenzua and Akengbuda', '阿肯祖瓦与阿肯布达时复兴之王国', 0.6, 1760, *FOR),
          E(40, 1860, 'the kingdom of the palm-oil era', '棕榈油时代之王国', 0.5, 1860, *FOR)],
    SOK: [(615.2, 1810, 'gis', CLIO, PR, *GA('1809–1819', '479.2 for 1805–1808', '1805—1808年为47.92万'), 5, 1810, 'estimate', W, DI, *CAL),
          (630.4, 1825, 'gis', CLIO, PR, *GA('1820–1833'), 7, 1825, 'estimate', W, DI, *CAL),
          (792.7, 1845, 'gis', CLIO, PR, *GA('1840–1894'), 10, 1845, 'estimate', W, DI, *CAL),
          (792.7, 1870, 'gis', CLIO, PR, *GA('1840–1894'), 10, 1870, 'estimate', W, DI, *CAL),
          (794.8, 1897, 'gis', CLIO, PR, *GA('1895–1899', 'enwiki infobox 488,500 km² in 1900 (Lovejoy)', '英文维基信息框1900年为48.85万平方公里（洛夫乔伊）'), 10, 1897, 'estimate', W, DI, *CAL)],
    ZAZ: [E(5, 1815, 'Zuba and the Koro country around it', '祖巴及周围科罗人之地', 0.05, 1815, *SAV),
          E(8, 1860, 'Abuja with its Koro and Gwari dependants', '阿布贾及其科罗与瓜里附属', 0.1, 1860, *SAV)],
    KAT: [E(8, 1830, 'the Maradi valley', '马拉迪河谷', 0.08, 1830, *SUD),
          E(10, 1870, 'Maradi and its marches at Dan Baskore\'s height', '丹·巴斯科雷极盛时之马拉迪及其边地', 0.1, 1870, *SUD)],
    NUP: [E(10, 1600, 'the Nupe towns between the Niger and the Kaduna', '尼日尔河与卡杜纳河间之努佩诸镇', 0.2, 1600, *SAV),
          E(15, 1720, 'Nupe with the Beni and Kede', '含贝尼与凯德之努佩', 0.3, 1720, *SAV),
          E(25, 1780, 'Nupe with tributaries across the Niger under Ma\'azu', '马阿祖时含尼日尔河对岸纳贡者之努佩', 0.4, 1780, *SAV),
          E(15, 1815, 'the kingdom divided by civil war and the Fulani', '为内战与富拉尼人所裂之王国', 0.3, 1815, *SAV)],
    WAR: [E(3, 1520, 'Ode-Itsekiri and the creeks of the Benin river', '奥德伊策基里与贝宁河诸溪', 0.02, 1520, *DEL),
          E(4, 1620, 'the Itsekiri creeks and trading towns', '伊策基里诸溪与商镇', 0.03, 1620, *DEL),
          E(5, 1720, 'the Benin and Escravos rivers', '贝宁河与埃斯克拉沃斯河', 0.04, 1720, *DEL),
          E(8, 1790, 'the rivers to the Calabar tributaries under Erejuwa (Landolphe)', '埃雷朱瓦时诸河直至卡拉巴尔诸支流（朗多尔夫）', 0.05, 1790, *DEL)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
NEWPH = {pid_: (ph_rows(pid_) if pid_ not in (ZAZ, KAT) else ph_rows(pid_)[-2:]) for pid_ in ALL}
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = NEWPH[pid_]
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. crosswalk (Cliopatria v0.21, cloned 2026-11-25)
d.set_crosswalk(SOK, 'Sokoto Caliphate', relation='same', wikidata='Q600524', source=CLIO,
                note_en='Snapshots 1805–1904 (479.2, 615.2, 630.4, 792.7, 798.8, 794.8, 792.3 thousand km²), drawn with the member emirates; the data has 1804–1903 '
                '(date_check: start +1, end +1)', note_zh='快照1805—1904年（47.92万、61.52万、63.04万、79.27万、79.88万、79.48万、79.23万平方公里），含成员埃米尔国；本数据为1804—1903年'
                '（date_check：起始+1，终止+1）')

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
# Benin
ev('Coronation of Eweka I', '埃韦卡一世加冕', 'evt.succession', 1200, 1200, [(BEN, 'party', ST_)],
   'Oranmiyan\'s son Eweka was crowned at Usama with regalia sent from Ife, founding the Oba dynasty after the Ogiso (Ben-Amos c. 1200; Egharevba 1180).',
   '奥兰米扬之子埃韦卡以伊费所送王器于乌萨马加冕，继奥吉索而开奥巴王朝（本-阿莫斯作约1200年；埃加雷瓦作1180年）。', SRC[BEN], certainty=DI)
ev('Ewuare\'s seizure of the Benin throne', '埃瓦雷夺取贝宁王位', 'evt.coup', 1440, 1440, [(BEN, 'party', PH_)],
   'Ewuare overthrew his brother Uwaifiokun, walled Benin City with the inner rampart and moat and began the conquests of the warrior kings.',
   '埃瓦雷推翻其兄乌瓦伊菲奥昆，以内城墙与壕沟围贝宁城，开武王征伐之端。', SRC[BEN])
ev('Benin–Igala war', '贝宁—伊加拉战争', 'evt.war', 1515, 1516, [(BEN, 'party', '')],
   'Esigie defeated an Igala invasion and expanded the kingdom eastwards, with Portuguese soldiers and missionaries in his army (enwiki).',
   '埃西吉击退伊加拉入侵并向东扩张，军中有葡萄牙士兵与传教士（英文维基）。', SRC[BEN])
ev('Benin civil war', '贝宁内战', 'evt.civil_war', 1689, 1721, [(BEN, 'party', PH_)],
   'Iyase Ode and the lesser officials revolted; Benin City was sacked, and the war of Ozuere and Akenzua ended with Akenzua\'s victory with the Ezomo (1721).',
   '伊亚塞·奥德与下级官员起事；贝宁城遭劫，奥祖埃雷与阿肯祖瓦之战以阿肯祖瓦与埃佐莫共胜而终（1721年）。', SRC[BEN], certainty=DI)
ev('Gallwey Treaty', '加尔韦条约', 'evt.treaty', 1892, 1892, [(BEN, 'party', '')],
   'Vice-Consul Henry Gallwey obtained Ovonramwen\'s signature to a treaty placing Benin under British protection; Britain did not act on it before 1897 (R3 a).',
   '副领事亨利·加尔韦取得奥冯拉姆文签署置贝宁于英国保护下之条约；1897年前英国未据之行事（R3 a）。', SRC[BEN], start_precision=EX, end_precision=EX)
ev('Benin Expedition of 1897', '1897年贝宁远征', 'evt.invasion', 1897, 1897, [(BEN, 'affected', EN_)],
   'After the ambush of Phillips\'s mission, Rawson\'s force took and burned Benin City (18 February 1897) and looted the Benin Bronzes; Ovonramwen was exiled.',
   '菲利普斯使团遇伏后，罗森之军攻占并焚毁贝宁城（1897年2月18日），掠走贝宁青铜器；奥冯拉姆文被流放。', SRC[BEN], start_precision=EX, end_precision=EX, certainty=C, wikidata='Q3966451')
# Sokoto
ev('Hijra of Usman dan Fodio', '奥斯曼·丹·福迪奥之迁徙', 'evt.revolt', 1804, 1804, [(SOK, 'party', ST_), (GOB, 'affected', '')],
   'Usman dan Fodio withdrew from Degel to Gudu and was elected amir al-mu\'minin (21 February 1804), beginning the jihad against Gobir.',
   '奥斯曼·丹·福迪奥自德格尔迁往古杜，被推为信士的长官（1804年2月21日），由此对戈比尔发动圣战。', SRC[SOK], start_precision=EX, end_precision=EX, certainty=C)
ev('Battle of Tabkin Kwotto', '塔布金夸托之战', 'evt.battle', 1804, 1804, [(SOK, 'party', ''), (GOB, 'party', '')],
   'The shaykh\'s community defeated the army of Yunfa of Gobir at the lake of Kwotto (June 1804), the jihad\'s first victory.',
   '谢赫之社群于夸托湖败戈比尔王云法之军（1804年6月），为圣战首胜。', SRC[SOK], start_precision=EX, end_precision=EX)
ev('Division of the Sokoto Caliphate', '索科托哈里发国之分治', 'evt.reform', 1812, 1812, [(SOK, 'party', '')],
   'Usman dan Fodio gave the eastern emirates to his son Muhammad Bello at Sokoto and the western to his brother Abdullahi at Gwandu.',
   '奥斯曼·丹·福迪奥以东部诸埃米尔国付其子穆罕默德·贝洛（索科托），西部付其弟阿卜杜拉希（关杜）。', SRC[SOK])
ev('Revolt of Abd al-Salam', '阿卜杜·萨拉姆之叛', 'evt.revolt', 1817, 1818, [(SOK, 'affected', PH_)],
   'The Hausa jihad leader Abd al-Salam, denied a share of the rewards, rose against Bello on his accession and was defeated.',
   '豪萨圣战首领阿卜杜·萨拉姆未得应有之赏，于贝洛即位时起兵，兵败。', SRC[SOK])
ev('Revolt of Buhari of Hadejia', '哈德贾布哈里之叛', 'evt.revolt', 1848, 1863, [(SOK, 'affected', '')],
   'Emir Buhari of Hadejia, deposed by Sokoto, retook his emirate (1852) and made war on Kano, Katagum and Bornu until his death (1863) (WorldStatesmen; X1294).',
   '哈德贾埃米尔布哈里为索科托所废，复夺其国（1852年），与卡诺、卡塔古姆及博尔努交战至死（1863年）（WorldStatesmen；X1294）。', SRC[SOK], certainty=DI)
ev('Royal Niger Company treaties with Sokoto and Gwandu', '皇家尼日尔公司与索科托及关杜之条约', 'evt.treaty', 1885, 1885, [(SOK, 'party', '')],
   'Joseph Thomson obtained treaties the Company read as cessions of trading rights and the caliph as tribute paid to him; not acted on before the conquest (R3 a).',
   '约瑟夫·汤姆森取得之条约，公司视作割让贸易权，哈里发视作向己纳贡；征服前未据以行事（R3 a）。', SRC[SOK])
ev('Royal Niger Company conquest of Bida and Ilorin', '皇家尼日尔公司征服比达与伊洛林', 'evt.invasion', 1897, 1897, [(SOK, 'affected', '')],
   'Goldie\'s Company troops defeated the emir of Nupe at Bida and took Ilorin, the first emirates lost to the British (enwiki "Bida Emirate").',
   '戈尔迪之公司军败努佩埃米尔于比达并取伊洛林，为最早失于英国之埃米尔国（英文维基《比达埃米尔国》）。', SRC[SOK], certainty=C)
ev('British conquest of the Sokoto Caliphate', '英国征服索科托哈里发国', 'evt.invasion', 1903, 1903, [(SOK, 'affected', EN_)],
   'Lugard\'s forces took Kano (February) and Sokoto (15 March 1903); Sultan Attahiru I was killed at Burmi (27 July 1903).',
   '卢加德之军取卡诺（2月）与索科托（1903年3月15日）；苏丹阿塔希鲁一世战死于布尔米（1903年7月27日）。', SRC[SOK], start_precision=EX, end_precision=EX, certainty=C)
# Zazzau (D3 a)
d.link_event('E06449', ZAZ, 'affected', PH_, source=SRC[ZAZ])
ev('British occupation of Abuja', '英国占领阿布贾', 'evt.annexation', 1902, 1902, [(ZAZ, 'affected', EN_)],
   'After Abuja\'s men disrupted the Lokoja–Zaria road, the British occupied the town (August 1902); it became an emirate of Northern Nigeria.',
   '阿布贾人阻断洛科贾—扎里亚道路后，英国占领该城（1902年8月）；其成为北尼日利亚之一埃米尔国。', SRC[ZAZ], start_precision=EX, end_precision=EX, certainty=C)
# Katsina at Maradi (D4 a)
ev('Maradi revolt', '马拉迪起事', 'evt.revolt', 1819, 1821, [(KAT, 'party', ST_), (SOK, 'affected', '')],
   'The Hausa chiefs of Maradi rose against their Fulani governors and brought in Dan Kasawa, who made Maradi the seat of the exiled Katsina kingdom (Smith).',
   '马拉迪之豪萨首领反其富拉尼长官，迎丹·卡萨瓦入主，后者遂以马拉迪为流亡卡齐纳王国之驻地（史密斯）。', SRC[KAT], certainty=DI)
d.link_event('E06458', KAT, 'party', '', source=SRC[KAT])
ev('Destruction of Maradi', '马拉迪之毁', 'evt.invasion', 1899, 1899, [(KAT, 'affected', EN_)],
   'The Voulet–Chanoine mission destroyed the town of Maradi on its march to Lake Chad, and the French occupied the Hausa states of Maradi and Tsibiri.',
   '沃莱—沙努安远征队于赴乍得湖途中毁马拉迪城，法国遂占马拉迪与齐比里之豪萨诸国。', SRC[KAT], start_precision=EX, end_precision=EX, certainty=C)
# Nupe
ev('Unification of Nupe under Tsoede', '措埃德统一努佩', 'evt.unification', 1531, 1531, [(NUP, 'party', ST_)],
   'Tsoede (Edegi), son of an ata of Idah, threw off Igala rule, killed the chief of Nupeko and united the twelve Nupe towns (tradition; Britannica c. 1531).',
   '伊达阿塔之子措埃德（埃德吉）摆脱伊加拉统治，杀努佩科之首领，统一努佩十二镇（传说；不列颠百科作约1531年）。', SRC[NUP], certainty=DI)
ev('Nupe civil war', '努佩内战', 'evt.civil_war', 1796, 1805, [(NUP, 'party', PH_)],
   'Jimada and Majiya II, grandsons of Iliyasu, fought for the throne and split the kingdom into East and West Nupe until Jimada\'s death (1805).',
   '伊利亚苏之孙吉马达与马吉亚二世争位，国分东西努佩，至吉马达去世（1805年）。', SRC[NUP])
ev('Fulani takeover of Nupe', '富拉尼人夺取努佩', 'evt.coup', 1835, 1835, [(NUP, 'affected', EN_), (SOK, 'party', '')],
   'Usman Zaki, son of the Fulani malam Dendo, took the title of etsu under Gwandu\'s flag; Nupe "became part of the Fulani Empire" (Stewart).',
   '富拉尼学者登多之子乌斯曼·扎基奉关杜之旗称埃楚；努佩“成为富拉尼帝国之一部”（斯图尔特）。', SRC[NUP], certainty=DI)
# Warri
ev('Christianisation of Warri', '瓦里之基督教化', 'evt.conversion', 1570, 1611, [(WAR, 'party', PH_)],
   'Portuguese missionaries converted the Olus: Atorongboye was baptised Dom Sebastião, and his son Dom Domingos studied at Coimbra (1600–1611).',
   '葡萄牙传教士使诸奥卢皈依：阿托龙博耶受洗名唐·塞巴斯蒂昂，其子唐·多明戈斯就学科英布拉（1600—1611年）。', SRC[WAR], certainty=DI)
ev('Death of Olu Akengbuwa', '奥卢阿肯布瓦之死', 'evt.succession', 1848, 1848, [(WAR, 'affected', EN_)],
   'Akengbuwa died (14 June 1848) and his heirs soon after; the throne stayed empty for 88 years while the trading houses ruled.',
   '阿肯布瓦去世（1848年6月14日），其继承人亦相继而亡；王位空悬88年，由诸商号主事。', SRC[WAR], start_precision=EX, end_precision=EX, certainty=C)

# ------------------------------------------------------------------ 10. records (exclusions.csv): S297 C004, C034, C035, C036, C050, C060, C067; S300 tests; D2 a, D6 a
XS = []
G1 = ('carried to the adds batch S3-G13-G1 after B11 (S301 D6 a)', '移交B11之后之增补批次S3-G13-G1（S301 D6 a）')
for nen, nzh, s, e, sp, ep, out, rel_, ren, rzh, src in [
        ('Igodomigodo, the kingdom of the Ogiso (c. 900–1180)', '伊戈多米戈多，奥吉索之王国（约900—1180年）', 900, 1180, CE, CI, 'i4', BEN,
         'Tested on I4 (S297 C004): the 31 Ogiso of Benin tradition, from Igodo to Owodo, are known only from the oral record written down by Egharevba (1934), '
         'with no dated succession and no contemporary record; the walls and the city\'s growth from c. 850 (Connah) attest a settlement, not a dated government. '
         'The traditional start of the Oba kingdom (P00542) is recorded in its note (S301)',
         '依I4检验（S297 C004）：贝宁传说中自伊戈多至奥沃多之31位奥吉索，仅见于埃加雷瓦（1934年）所录之口传，无有年代之继承，亦无同时代记载；城墙与约850年以来城市之扩展（康纳）证其'
         '聚落，而非有年代之政府。奥巴王国（P00542）之传统起始记于其注释（S301）', ';'.join((W, NG, HF))),
        ('Emirates of the Sokoto Caliphate (Gwandu, Kano, Zazzau, Katsina, Bauchi, Adamawa, Gombe, Hadejia, Katagum, Ilorin, Nupe at Bida, Kontagora, Liptako and the others), 1804–1903',
         '索科托哈里发国诸埃米尔国（关杜、卡诺、扎造、卡齐纳、包奇、阿达马瓦、贡贝、哈德贾、卡塔古姆、伊洛林、比达之努佩、孔塔戈拉、利普塔科等），1804—1903年', 1804, 1903, EX, EX, 'i5_v1', SOK,
         'R1 a (v1.60; S297 C060): the emirs held their flags from the caliph, who (or the emir of Gwandu for the west) approved, turbaned and could remove them and '
         'confirmed their chief officials; their wars were the caliphate\'s jihad, with peace among them kept from Sokoto. About thirty emirates at the end of the '
         '19th century, Adamawa with more than forty sub-emirates; Nupe under the Fulani from 1835 (D5 a) and Ilorin from c. 1823 are among them. Gwandu is the '
         'western seat in P00922\'s note. Houses outside the flag system (Yauri, Say) and the breakaways (the Hadejia revolt) are tested singly (X1294, X1297) (S301)',
         'R1 a（v1.60；S297 C060）：诸埃米尔自哈里发领旗，哈里发（西部由关杜埃米尔）核准、缠头并可罢免之，并确认其主要官员；其战争为哈里发国之圣战，彼此和平由索科托维持。19世纪末约三十'
         '国，阿达马瓦下有四十余个次级埃米尔国；1835年起富拉尼治下之努佩（D5 a）与约1823年起之伊洛林皆在其中。关杜为P00922注释中之西都。旗制外之家族（亚乌里、萨伊）与叛离者（哈德贾之叛）'
         '另行检验（X1294、X1297）（S301）', ';'.join((W, NG, WB))),
        ('Itsekiri under the Governors of the Benin River (1851–1894)', '贝宁河总督治下之伊策基里（1851—1894年）', 1851, 1894, EX, EX, 'i2_t3', WAR,
         'D2 a (S301): after Olu Akengbuwa\'s death (1848) the Itsekiri had no king for 88 years; the office of Governor of the Benin River was created "at the '
         'insistence" of the British consul Beecroft (1851) and passed between the trading houses (Idiare, Tsanomi, Olomu, Nana); Nana signed the protection treaty '
         'of 1884 and was overthrown by the British in 1894. The office was a creation of the consul, not the restored kingdom (T3)',
         'D2 a（S301）：奥卢阿肯布瓦去世（1848年）后伊策基里无王88年；“贝宁河总督”一职系应英国领事比克罗夫特之“坚持”而设（1851年），于诸商号间轮替（伊迪亚雷、察诺米、奥洛穆、纳纳）；'
         '纳纳签1884年保护条约，1894年为英国所推翻。此职为领事所设，非复兴之王国（T3）', ';'.join((W, NG, WB, IT))),
        ('Igala Kingdom (the ata of Idah, c. 1500–1900)', '伊加拉王国（伊达之阿塔，约1500—1900年）', 1500, 1900, CE, EX, 'defer', NUP,
         'Tested on I4 and V1–V3 (S297 C034): the ata of Idah fought Benin (1515–1516) and held Nupe in tribute before Tsoede; the kings before Ekalaga (to 1835) are '
         'undated (WorldStatesmen; enwiki gives mechanical 30-year dates to 1687), and the dated atas from 1835 to Amaga (1876–1900) were independent until the '
         'British. Passes from 1835 at least (contemporary records from the Lander brothers, 1830, and Baikie, 1854): ' + G1[0],
         '依I4与V1—V3检验（S297 C034）：伊达之阿塔与贝宁交战（1515—1516年），措埃德前曾使努佩纳贡；埃卡拉加（至1835年）以前诸王无年代（WorldStatesmen；英文维基至1687年为机械之三十年'
         '一代），1835年起至阿马加（1876—1900年）有年代之阿塔至英国人到来前独立。至少自1835年起符合（同时代记载始于兰德兄弟1830年与贝基1854年）：' + G1[1], ';'.join((W, NG, WB))),
        ('Borgu kingdoms (Bussa, Nikki, Illo; c. 1500–1898)', '博尔古诸王国（布萨、尼基、伊洛；约1500—1898年）', 1500, 1898, CE, EX, 'defer', OYO,
         'Tested on I4 and I5 (S297 C035): Bussa has dated kings from 1730 (WorldStatesmen) and contemporary records (Park died there in 1806; Clapperton and the '
         'Landers 1826–1830); Nikki, its rival in modern Benin, and the relation of the Borgu states to one another and to Oyo decide whether one or several pass: '
         'carried to B9 with Oyo and the Bight of Benin (S301 D6 a)',
         '依I4与I5检验（S297 C035）：布萨自1730年起有有年代之王（WorldStatesmen）及同时代记载（帕克1806年死于此；克拉珀顿与兰德兄弟1826—1830年）；其于今贝宁之劲敌尼基，以及博尔古诸国'
         '彼此及与奥约之关系，决定一国或数国符合：移交B9与奥约及贝宁湾一并处理（S301 D6 a）', ';'.join((W, WB))),
        ('Niger Delta and Cross River trading states (Bonny, Kalabari or New Calabar, Nembe or Brass, Okrika, Opobo 1869–1887; the Efik towns of Old Calabar; Aboh)',
         '尼日尔三角洲与克罗斯河之商业国家（邦尼、卡拉巴里或新卡拉巴尔、嫩贝或布拉斯、奥克里卡、1869—1887年之奥波博；旧卡拉巴尔之埃菲克诸镇；阿博）', 1600, 1900, CE, EX, 'defer', WAR,
         'Tested on I1 and I4 (S297 C036): city-states of canoe houses under kings (amanyanabo), named in European records from the 17th century; Kalabari has dated '
         'kings from c. 1680 and Duke Town (Akwa Akpa) from c. 1680 (WorldStatesmen), Opobo was founded by Jaja (1869) and ended with his deportation (1887); '
         'Nembe\'s kings are undated before the 19th century. Several pass; each ends under R3 a (Bonny 1886, Opobo 1887, Duke Town 1896): ' + G1[0],
         '依I1与I4检验（S297 C036）：以独木舟商号为基础、由国王（阿曼亚纳博）统治之城邦，17世纪起见于欧洲记载；卡拉巴里与公爵镇（阿夸阿克帕）约1680年起有有年代之王（WorldStatesmen），'
         '奥波博由贾贾所建（1869年），因其被放逐而止（1887年）；嫩贝19世纪以前诸王无年代。数国符合；各依R3 a定其终止（邦尼1886年、奥波博1887年、公爵镇1896年）：' + G1[1], ';'.join((W, WB))),
        ('Aro Confederacy (c. 1640–1902)', '阿罗联盟（约1640—1902年）', 1640, 1902, CE, EX, 'non_polity', None,
         'Tested on I1 and I5 (S297 C050): a network of Aro trading settlements around the oracle of Arochukwu (Ibini Ukpabi), with mercenary allies (Abam, Ohafia), '
         'not a territorial government; ended by the Anglo-Aro War (1901–1902). As the ritual networks of the Oceania note (v1.48) and the Nri reading (S301 D1 a)',
         '依I1与I5检验（S297 C050）：以阿罗丘库神谕（伊比尼·乌克帕比）为中心之阿罗商业聚落网络，有雇佣盟友（阿巴姆、奥哈菲亚），非领土政府；英阿战争（1901—1902年）而终。与大洋洲案例注释'
         '（v1.48）之仪式网络及恩里之读法（S301 D1 a）相同', ';'.join((W, NG))),
        ('Igbo and Ibibio kingdoms (Nnewi, Onitsha, Aboh on the Niger, the Ibibio of Obio)', '伊博与伊比比奥诸王国（恩内维、奥尼查、尼日尔河畔之阿博、奥比奥之伊比比奥）', 1600, 1900, CE, CI, 'i4', None,
         'Tested on I4 (S297 C050): the obi of Onitsha and the kings of Nnewi and Aboh appear in 19th-century records (the Landers, Baikie), but their earlier '
         'successions are undated and the towns were small; no succession of two dated rulers before the 19th century in the sources read (S301)',
         '依I4检验（S297 C050）：奥尼查之奥比与恩内维、阿博诸王见于19世纪记载（兰德兄弟、贝基），然其更早之继承无年代，诸镇规模亦小；所读史料中19世纪以前无两代有年代之统治者（S301）', ';'.join((W, WB))),
        ('Ningi (the non-Muslim mountain state, c. 1846–1902)', '宁吉（非穆斯林山地国家，约1846—1902年）', 1846, 1902, CI, EX, 'defer', SOK,
         'Tested on I1 and I3 (S297 C067): founded by the malam Hamza with Butawa and Warjawa refugees from Kano (WorldStatesmen from 1827), it held the hills against '
         'Bauchi and Kano and raided them until the British; dated rulers from Hamza to Usman Danyaya (1890–1902). Passes: ' + G1[0],
         '依I1与I3检验（S297 C067）：由学者哈姆扎率自卡诺逃来之布塔瓦与瓦尔贾瓦人所建（WorldStatesmen自1827年起），据山抗包奇与卡诺并袭扰之，至英国人到来；自哈姆扎至乌斯曼·丹亚亚'
         '（1890—1902年）诸王有年代。符合：' + G1[1], ';'.join((W, WB))),
        ('Hadejia under Emir Buhari (1848–1863)', '埃米尔布哈里治下之哈德贾（1848—1863年）', 1848, 1863, EX, EX, 'defer', SOK,
         'Tested singly under R1 a (S297 C067): Buhari, deposed by Sokoto (1848), retook Hadejia (1852), defeated the caliph\'s armies and raided Kano, Katagum and '
         'Bornu until his death (1863), when Hadejia returned to the caliphate; a breakaway making its own war for more than a year passes: ' + G1[0],
         '依R1 a单独检验（S297 C067）：布哈里为索科托所废（1848年），复夺哈德贾（1852年），败哈里发之军，袭卡诺、卡塔古姆与博尔努，至死（1863年）哈德贾复归哈里发国；叛离而自行作战逾一年'
         '者符合：' + G1[1], ';'.join((W, WB))),
        ('Daura lineages at Zango and Baure (1806–1906)', '多拉之赞戈与鲍雷支系（1806—1906年）', 1806, 1906, EX, EX, 'defer', KAT,
         'Tested (S300): after the Fulani took Daura (1806) the Hausa house split into lineages at Zango (from 1851) and Baure, with dated kings (WorldStatesmen); '
         'both lay in the borderland of Damagaram, whose protection or overlordship decides V1–V3: carried to G14 with Damagaram (X1283) (S301 D6 a)',
         '检验（S300）：富拉尼人取多拉（1806年）后，豪萨王室分支于赞戈（1851年起）与鲍雷，诸王有年代（WorldStatesmen）；二者皆处达马加拉姆边地，其保护或宗主权决定V1—V3：移交G14与'
         '达马加拉姆（X1283）一并处理（S301 D6 a）', ';'.join((W, WB))),
        ('Wukari, the Jukun kingdom of the Aku Uka (c. 1820–1900)', '武卡里，阿库·乌卡之朱昆王国（约1820—1900年）', 1820, 1900, CI, EX, 'defer', SOK,
         'Tested on I1 and I4 (S300; X1282): the Aku Uka have dated reigns from Angyu Zikenyu (1820–1854) to Agudu Manu (1871–1902), and the centre moved to Wukari '
         '(1855); attacked by the Chamba and the emirate of Muri but not ruled by them in the sources read. Passes for 1820–1900: ' + G1[0],
         '依I1与I4检验（S300；X1282）：阿库·乌卡自安久·齐肯尤（1820—1854年）至阿古杜·马努（1871—1902年）在位有年代，1855年中心迁武卡里；所读史料中虽受查姆巴人与穆里埃米尔国攻击，'
         '然未为其统治。1820—1900年符合：' + G1[1], ';'.join((W, WB))),
        ('Yauri and Say, houses outside the flag system (1810–1901)', '亚乌里与萨伊，旗制外之家族（1810—1901年）', 1810, 1901, EX, EX, 'defer', SOK,
         'Tested singly under R1 a: the Sarkin Yawuri kept the old Hausa house, "within the realm of the jihad" from 1810 but not holding a flag (WorldStatesmen), and '
         'the emirate of Say on the Niger was founded by a scholar who never took a flag; whether they paid tribute only or were members decides V1: ' + G1[0],
         '依R1 a单独检验：亚乌里王保有旧豪萨王室，1810年起“处圣战范围内”而未领旗（WorldStatesmen），尼日尔河畔之萨伊埃米尔国由一位始终未领旗之学者所建；仅纳贡抑或为成员，决定V1：' + G1[1], ';'.join((W, WB))),
        ('Kingdom of the Ooni at Ile-Ife after the classical period (c. 1420–1893)', '古典时期后伊莱-伊费之奥尼王国（约1420—1893年）', 1420, 1893, CI, EX, 'defer', IFE,
         'Tested (S297, from S39): the Ooni kingdom continued after Ife\'s eclipse, spared by Oyo in return for the sword of Oranmiyan (Britannica), at war with '
         'Modakeke from the 1830s; its Ooni are undated before the 19th century (WorldStatesmen "Ile Ife"): carried to B9 with the other Yoruba kingdoms (S301 D6 a)',
         '检验（S297，承S39）：伊费见掩后奥尼王国延续，以奥兰米扬之剑换取奥约不攻（不列颠百科），1830年代起与莫达克克交战；19世纪以前诸奥尼无年代（WorldStatesmen“伊莱伊费”）：移交B9与'
         '其他约鲁巴王国一并处理（S301 D6 a）', ';'.join((W, NG, WB, BN)))]:
    kw = dict(related_polity_id=rel_) if rel_ else {}
    XS.append(d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.west_africa', outcome=out,
                              reason_en=ren, reason_zh=rzh, source=src, **kw))

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
FT = g('C', 'Standard forest iron-working, farming and earthen building of the period.', '当时森林带通行之冶铁、农耕与土建。')
SV = g('C', 'Standard Sudanic iron, cavalry, cotton weaving and earthen building of the period.', '当时苏丹地区通行之铁器、骑兵、棉织与土坯建筑。')
DT = g('C', 'War canoes, salt-making and the delta crafts of the period.', '当时三角洲之战船、制盐与手工。')
RT = {
  IFE: [CC(g('B', 'Glass beads traded to the Niger bend and Koumbi Saleh.', '玻璃珠远销尼日尔河曲与昆比萨利赫。'), L('the Oduduwa–Obatala conflict.', '奥杜杜瓦与奥巴塔拉之争。'),
           g('B', 'An urban cult centre, the origin place of the Yoruba.', '城市祭祀中心，约鲁巴人之起源地。'), g('B', 'Indigenous high-lime glass making, one of few in the world.', '本土高石灰玻璃制造，世所罕见。'),
           L('a walled capital over allied mega-houses.', '统辖联盟诸大户之有墙都城。'), ORDY),
        CC(g('A', 'The largest emporium of the forest belt; beads, cloth and the bead road to the Sahel.', '森林带最大之市场；珠、布与通萨赫勒之珠路。'), g('C', 'Rule from Owu and Oyo to Ijebu (enwiki).', '统治自奥武、奥约至伊杰布（英文维基）。'),
           g('S', 'The naturalistic Ife heads in brass and terracotta, a peak of world sculpture.', '写实之伊费铜与陶首像，世界雕塑之高峰。'), g('A', 'Lost-wax brass casting, glass and potsherd pavements.', '失蜡铸铜、玻璃与陶片铺地。'),
           g('C', 'A sacred kingship at the head of dependent kingdoms.', '居诸附属王国之首之神圣王权。'), g('B', 'A city of 70,000–105,000.', '七万至十万五千人之城。')),
        CC(g('C', 'Pavements abandoned and trade shifting to Oyo and Benin.', '铺地废弃，贸易转向奥约与贝宁。'), ORDY, g('B', 'Sculpture continued into the early 15th century.', '雕塑延续至15世纪初。'),
           g('B', 'The casting tradition passed to Benin.', '铸造传统传至贝宁。'), L('a shrinking kingdom.', '日渐收缩之王国。'), L('depopulation of the city.', '都城人口减少。'))],
  BEN: [CC(L('farming and local trade.', '农耕与本地贸易。'), L('the war with Ogiamwen\'s party.', '与奥吉亚姆文一派之争。'), L('the Ife regalia and the new dynasty.', '伊费王器与新王朝。'), FT,
           g('C', 'An imported dynasty among powerful uzama chiefs.', '外来王朝处强势乌扎马诸酋之间。'), ORDY),
        CC(g('C', 'Trade with Ife and the interior.', '与伊费及内陆之贸易。'), L('raids on neighbouring chiefdoms.', '袭扰邻近酋邦。'), g('B', 'Brass-casting begun under Oguola.', '奥古奥拉时始铸铜。'), FT,
           g('C', 'A palace bureaucracy under Ewedo.', '埃韦多时之宫廷官僚。'), ORDY),
        CC(g('B', 'Pepper, ivory and cloth; the Portuguese trade from 1485.', '胡椒、象牙与布匹；1485年起与葡萄牙人贸易。'), g('A', 'Ewuare\'s and Ozolua\'s conquests of the Edo lands.', '埃瓦雷与奥佐卢阿征服埃多诸地。'),
           g('A', 'Royal brass heads and the court art of Edo.', '王室铜首像与埃多宫廷艺术。'), g('A', 'The inner rampart and moat, among the largest earthworks.', '内城墙与壕沟，跻身最大土木工程之列。'),
           g('B', 'Hereditary kingship and palace societies under Ewuare.', '埃瓦雷时之世袭王权与宫廷会社。'), g('C', 'A walled city with craft guilds.', '有手工行会之城。')),
        CC(g('A', 'The leading forest state in the Atlantic trade; Rhineland manillas cast into bronzes.', '大西洋贸易中首要之森林国家；莱茵兰手镯熔铸为青铜器。'), g('A', 'Defeated Igala; rule to the Lagos lagoon.', '败伊加拉；统治达拉各斯潟湖。'),
           g('S', 'The Benin Bronzes, the plaques and the Idia ivory mask.', '贝宁青铜器、铜饰板与伊迪娅象牙面具。'), g('A', 'Brass casting and ivory carving at their height.', '铸铜与象牙雕刻之极盛。'),
           g('B', 'Guilds, chiefs and provincial governors under a strong oba.', '强势奥巴下之行会、诸酋与省长。'), g('B', 'Queen-mother office and a cosmopolitan court.', '王太后之职与开放之宫廷。')),
        CC(g('B', 'Cloth replaced pepper and ivory in the European trade.', '布匹取代胡椒与象牙成为对欧贸易大宗。'), g('C', 'Western conquests lost.', '失西部所征之地。'),
           g('B', 'Court art continued.', '宫廷艺术延续。'), FT, g('C', 'Chiefs controlling trade and army; short reigns.', '诸酋控制贸易与军队；诸王在位短促。'), ORDY),
        CC(g('C', 'Trade disrupted by civil war.', '内战扰乱贸易。'), g('C', 'The city sacked; a long succession war.', '都城遭劫；长期争位之战。'), ORDY, FT,
           g('D', 'Royal authority collapsed before the rebels.', '王权于叛军前崩溃。'), g('D', 'Benin City depopulated by the war.', '贝宁城因战乱人口锐减。')),
        CC(g('B', 'Akenzua among the richest obas from the European trade.', '阿肯祖瓦以对欧贸易成为最富之奥巴之一。'), g('C', 'Reconquest of the rebel areas.', '收复叛地。'),
           g('B', 'Bronze and ivory revived for the restored court.', '为复兴之宫廷重振青铜与象牙艺术。'), FT, g('B', 'Monarchy restored with the Ezomo.', '与埃佐莫共复君权。'), ORDY),
        CC(g('B', 'Palm oil under a royal monopoly.', '王室专营之棕榈油。'), g('C', 'No standing army; the city fell in days (1897).', '无常备军；都城数日即陷（1897年）。'),
           g('B', 'The state cults and court art to the end.', '国家祭祀与宫廷艺术延续至终。'), FT, g('C', 'Resisted treaties until 1892; overthrown in 1897.', '拒订约至1892年；1897年被推翻。'), ORDY)],
  SOK: [CC(g('C', 'War economy of the jihad.', '圣战之战时经济。'), g('S', 'Overthrew the Hausa kingdoms in four years.', '四年内推翻豪萨诸王国。'),
           g('A', 'The writings of Usman, Abdullahi and Bello.', '奥斯曼、阿卜杜拉希与贝洛之著述。'), SV, g('B', 'Flag-bearers made emirs under a caliph.', '持旗者封为埃米尔，统于哈里发。'), g('C', 'Wars and slaving of the jihad.', '圣战之战乱与掠奴。')),
        CC(g('B', 'Kano\'s cloth and the caravan trade revived.', '卡诺布匹与商队贸易复兴。'), g('A', 'Ribats on the frontiers; Gawakuke.', '边疆堡寨；加瓦库凯之战。'),
           g('S', 'Bello\'s histories and the scholarship of the jihad leadership.', '贝洛之史著与圣战领袖之学术。'), SV, g('A', 'A caliphate over some thirty emirates.', '统辖约三十个埃米尔国之哈里发国。'), g('B', 'Clapperton\'s ordered towns; slavery widespread.', '克拉珀顿所见秩序井然之城镇；奴隶制普遍。')),
        CC(g('B', 'Plantation slavery and the Kano cloth trade.', '种植园奴隶制与卡诺布匹贸易。'), g('B', 'Wars with Gobir, Maradi and Kebbi.', '与戈比尔、马拉迪及凯比之战。'),
           g('A', 'Nana Asma\'u and the scholarly tradition.', '娜娜·阿斯玛乌与学术传统。'), SV, g('B', 'Turbaning of emirs; Hadejia defied Sokoto.', '为埃米尔缠头；哈德贾抗命。'), g('C', 'A society of free and slave estates.', '自由民与奴隶庄园并存之社会。')),
        CC(g('A', 'One of the largest economies of 19th-century Africa (Lovejoy).', '19世纪非洲最大经济体之一（洛夫乔伊）。'), g('B', 'Expansion in Bida and Adamawa.', '比达与阿达马瓦之扩张。'),
           g('A', 'Islamic learning across the emirates.', '诸埃米尔国之伊斯兰学术。'), SV, g('B', 'Peace with Kebbi by treaty (1867).', '与凯比订约议和（1867年）。'), g('C', 'Slaves perhaps half the population.', '奴隶或占人口之半。')),
        CC(g('B', 'The caravan economy until the British.', '商队经济延续至英国人到来。'), g('C', 'Lost the southern emirates and then the capital.', '先失南部诸埃米尔国，后失都城。'),
           g('B', 'Mahdist and Tijani currents among scholars.', '学者中之马赫迪派与提加尼派思潮。'), SV, g('C', 'Revolts in Kano; the caliphate\'s authority weakening.', '卡诺内乱；哈里发权威渐衰。'), ORDY)],
  ZAZ: [CC(L('refugee settlement among the Koro.', '科罗人中之难民聚落。'), g('C', 'Held Zuba against Zaria.', '据祖巴抗扎里亚。'), ORDY, SV, g('C', 'A Habe court in exile.', '流亡之哈贝朝廷。'), ORDY),
        CC(g('C', 'Trade with Bida and Zaria from Abu Kwaka.', '阿布·夸卡起与比达及扎里亚通商。'), g('C', 'Walls that withstood Zaria\'s attacks.', '城墙屡挡扎里亚之攻。'),
           g('C', 'Old Hausa court titles kept at Abuja.', '阿布贾保存旧豪萨朝廷官号。'), SV, g('C', 'A stable succession of four kings.', '四王相继，继承稳定。'), ORDY)],
  KAT: [CC(L('raiding and farming in the Maradi valley.', '马拉迪河谷之劫掠与农耕。'), g('C', 'War with Sokoto; defeat at Gawakuke.', '与索科托交战；败于加瓦库凯。'), ORDY, SV,
           g('C', 'Royal titles divorced from power (Smith).', '王室官号与实权分离（史密斯）。'), ORDY),
        CC(L('raiding economy and caravans.', '劫掠经济与商队。'), g('B', 'Dan Baskore\'s raids deep into the caliphate.', '丹·巴斯科雷深入哈里发国之袭击。'), ORDY, SV,
           g('D', 'Kings deposed and restored in quick succession.', '诸王屡废屡立。'), ORDY)],
  NUP: [CC(g('C', 'River trade between the Niger and the Kaduna.', '尼日尔河与卡杜纳河间之河运贸易。'), g('B', 'Threw off Igala and raided Oyo.', '摆脱伊加拉并袭奥约。'),
           g('B', 'The Tsoede bronzes credited to the founder.', '归于开国者之措埃德青铜器。'), g('B', 'Bronze casting and glass beads.', '青铜铸造与玻璃珠。'), L('a tradition-based king list.', '出自传说之王表。'), ORDY),
        CC(g('C', 'Cloth, glass beads and slaves for the northern markets.', '为北方市场供布、玻璃珠与奴隶。'), g('C', 'Wars with Oyo across the Niger.', '渡尼日尔河与奥约交战。'), ORDY,
           g('B', 'Glass and brass crafts of Bida\'s guilds.', '比达行会之玻璃与铜器。'), g('C', 'Four zones under ranked officials.', '四区由有品级官员治理。'), ORDY),
        CC(g('B', 'A trading crossroads of the middle Niger.', '尼日尔河中游之贸易枢纽。'), g('B', 'Ma\'azu\'s campaigns into northern Yorubaland.', '马阿祖征入约鲁巴北部。'),
           g('C', 'Islam reached the court.', '伊斯兰入宫廷。'), g('B', 'Glass and brass crafts of Bida\'s guilds.', '比达行会之玻璃与铜器。'), g('C', 'A strong etsu over the Beni and Kede.', '强势埃楚统辖贝尼与凯德。'), ORDY),
        CC(g('C', 'Trade disrupted by war.', '战乱扰乱贸易。'), g('C', 'Civil war; Fulani bands took over the army.', '内战；富拉尼部众控制军队。'), ORDY,
           g('B', 'Glass and brass crafts of Bida\'s guilds.', '比达行会之玻璃与铜器。'), g('D', 'A divided kingdom under Fulani kingmakers.', '受富拉尼拥立者操纵之分裂王国。'), ORDY)],
  WAR: [CC(L('fishing and salt in the creeks.', '溪流中之渔业与制盐。'), L('settlement wars with the Ijaw.', '与伊乔人之定居战争。'), L('the founding tradition from Benin.', '源自贝宁之建国传说。'), DT,
           L('a small kingdom probably under Benin at first.', '初或臣属贝宁之小王国。'), ORDY),
        CC(g('B', 'Middleman trade with the Portuguese.', '与葡萄牙人之中介贸易。'), g('C', 'A navy of war canoes (60,000, an exaggeration).', '战船水军（号称六万，属夸大）。'),
           g('B', 'Catholic kings, a Coimbra-educated Olu, letters to the Pope.', '天主教诸王，就学科英布拉之奥卢，致教皇书。'), DT, g('C', 'Kings with Portuguese titles and councils of chiefs.', '有葡萄牙称号之王与诸酋议事会。'), ORDY),
        CC(g('B', 'Slave and cloth trade with the Portuguese and Dutch.', '与葡萄牙人及荷兰人之奴隶与布匹贸易。'), g('C', 'Firearms adopted by the navy.', '水军采用火器。'), g('C', 'Catholic court rites continued.', '天主教宫廷仪礼延续。'), DT,
           g('C', 'Short reigns of the early 18th century.', '18世纪初诸王在位短促。'), ORDY),
        CC(g('B', 'Control of the river trade to the Calabar tributaries.', '控制直至卡拉巴尔诸支流之河运贸易。'), g('B', 'The most powerful naval state of the western delta (Dawson).', '三角洲西部最强之水上国家（道森）。'),
           g('C', 'The last Catholic Olus.', '末代天主教诸奥卢。'), g('B', 'Swivel-mounted blunderbuss batteries on war canoes (Landolphe).', '战船上之旋转式排铳（朗多尔夫）。'), g('C', 'A long reign ending in a succession crisis.', '久治而终于继承危机。'), ORDY)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = NEWPH[pid_]
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted with Nri 15; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS[0], '…', XS[-1])
