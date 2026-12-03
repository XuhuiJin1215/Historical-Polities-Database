"""S285 — S3-G12-B1: Egypt to c. 1550 BCE — the Early Dynastic Period (P00001), the Old Kingdom (P00002), the Seventh–Eighth Dynasties
(P00005), the Ninth–Tenth Dynasties (P00006), the Middle Kingdom with the Theban kingdom of the Eleventh Dynasty and the Thirteenth Dynasty
(P00010), the Fourteenth Dynasty (P00014), the Abydos Dynasty (P00015), the Fifteenth (Hyksos) Dynasty (P00016) and the Sixteenth Dynasty
(P00018). Standards v1.59; S284 screening (C002 the Naqada III centres and Dynasty 0 tested; C003 the legacy line; the S33 cuts checked
against the Elam reading, S184 R1 a).
Every ruler row checked against the English Wikipedia "List of pharaohs" (rendered tables) and the infobox of each king's article, and
against the king lists of UCL Digital Egypt for Universities (Dynasty 0–2, Old Kingdom, First Intermediate Period, Middle Kingdom, and the
Second Intermediate Period in the new arrangement and after Ryholt 1997), read in the built-in browser (2026-11-24). Dates follow the
conventional chronology of the data (Shaw, Ryholt for the Thirteenth to Sixteenth Dynasties) and are circa throughout.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, crosswalk (Cliopatria v0.21, cloned 2026-11-24) and
ratings (rubric v2.1; anchors no. 14 P00002-01 and no. 15 P00005-01 kept). No flags (none attested, §7c); no administrations (W10: the
land passes from polity to polity).
PROPOSED 2026-11-24 (S285). Report notes/sessions/2026-11-24-S285-G12-B1.md. Templates: changes/S283_G11_B26b.py, changes/S185_G06_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Dynasty 0 (S284 C002): 'a' P00001 counted from the Thinite kings of Dynasty 0 (Iry-Hor, c. 3170 BCE): serekh-marked kings of Abydos
     named in contemporary inscriptions in succession (Iry-Hor, Ka, then Narmer), a first phase before the unification (c. 3100); Nekhen,
     Naqada and the Lower Egyptian kings of the Palermo Stone recorded i4 (X1185) | 'b' P00001 kept from Narmer (c. 3150) and Dynasty 0
     recorded with them in X1185 (i4).
  D2 The S33 cuts against the Elam reading (S184 R1 a; S284 §4 "report any case that reads differently"): 'a' the cuts stand (Early
     Dynastic | Old Kingdom | Seventh–Eighth | Ninth–Tenth Dynasties, by the historiography test of v1.11 R2) | 'b' the first three
     merged into one polity c. 3150–2160 (written at application if chosen).
Run from the repo root:  python changes/S285_G12_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S285')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
ED, OK, D78, D910, MK, D14, ABY, HYK, D16 = 'P00001', 'P00002', 'P00005', 'P00006', 'P00010', 'P00014', 'P00015', 'P00016', 'P00018'
NK = 'P00022'
ALL = (ED, OK, D78, D910, MK, D14, ABY, HYK, D16)
TAG = ('S3-G12-B1 (S285): ', 'S3-G12-B1（S285）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
PH_T, QR = 'title.pharaoh', 'title.queen_regent'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    LP=('enwiki_pharaohs_g12b1', 'English Wikipedia, "List of pharaohs" (the sections Protodynastic period to Abydos Dynasty, rendered tables), the infoboxes '
        'of about 200 king articles, and "Dynasty 0", "Naqada III", "Early Dynastic Period of Egypt", "First Dynasty of Egypt", "Second Dynasty of Egypt", '
        '"Old Kingdom of Egypt", "Fourth Dynasty of Egypt", "Fifth Dynasty of Egypt", "Eighth Dynasty of Egypt", "First Intermediate Period of Egypt", '
        '"Ninth Dynasty of Egypt", "Eleventh Dynasty of Egypt", "Middle Kingdom of Egypt", "Fourteenth Dynasty of Egypt", "Abydos Dynasty", "Fifteenth '
        'Dynasty of Egypt", "Hyksos", "Itjtawy", "Avaris" (read through the API in the built-in browser, S285)', 'https://en.wikipedia.org/wiki/List_of_pharaohs',
        'Dynasty 0: Iry-Hor (c. 3170), Ka (c. 3150), Scorpion II (32nd century), Narmer (c. 3100); the First Dynasty from Narmer to Qa\'a, Hor-Aha\'s accession '
        'placed by radiocarbon at 3111–3045 (68%); the Second Dynasty c. 2890–2686 with the Ramesside-only kings and Seth-Peribsen and Sekhemib in Upper Egypt; '
        'the Old Kingdom c. 2700–2200 (Djoser c. 2686–2648, the Fourth Dynasty c. 2613–2498); the Eighth Dynasty, 17 kings at Memphis, overthrown by the '
        'nomarchs of Herakleopolis; the First Intermediate Period c. 2181–2055; the Eleventh Dynasty c. 2150–1991 at Thebes; the Middle Kingdom from '
        'Mentuhotep II\'s reunification to the end of the Twelfth or the mid Thirteenth Dynasty; the Thirteenth Dynasty after Ryholt (Sobekhotep I 1803–1800 to '
        'Sobekhotep VII and the kings of 1663–1649); the Fourteenth Dynasty c. 1725–1650 (or c. 1805–1650, Ryholt), at Avaris or Xois; the Abydos Dynasty c. '
        '1650–1600; the Fifteenth Dynasty c. 1650–1550 (Semqen to Khamudi; Apepi c. 1575–1540); the Sixteenth Dynasty at Thebes (Djehuty to Shedwaset, '
        '1649–1582 after Ryholt).'),
    UC=('ucl_digitalegypt_kings', 'UCL, Digital Egypt for Universities, chronology: "Kings from Dynasty 0 – Dynasty 2", "Old Kingdom", "First Intermediate '
        'Period", "Middle Kingdom", "Kings of the Second Intermediate Period" (the new arrangement, after the Turin king list, and the list after Ryholt 1997: '
        '336–405) (read in the built-in browser, S285)', 'https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/index.html',
        'The independent list for every row: Dynasty 0 (Crocodile, Iry-Hor, Ka, Scorpion, Narmer); Dynasty 1 (about 3000–2750) and 2 (about 2750–2650); '
        'Dynasty 3 (2686–2600), 4 (2600–2450), 5 (2450–2300), 6 (2300–2181); Dynasty 8 (17 kings, Netjerikare to Neferirkare) and Dynasty 9–10 (Khety I to '
        'Merykare); Dynasty 11 first part 2160–2025; Mentuhotep II 2046–1995 to Sobekneferu 1798/97–1794/93; the Thirteenth to Seventeenth Dynasties in two '
        'arrangements; Dynasty 7 a later literary figure.'),
    SN=('snape_population_butzer', 'S. Snape (University of Liverpool), "Estimating population in ancient Egypt" (The Complete Cities of Ancient Egypt), after K. W. '
        'Butzer, Early Hydraulic Civilization in Egypt (Chicago 1976) (search extracts of the reprints at brewminate.com and erenow.org, S285)',
        'https://brewminate.com/estimating-population-in-ancient-egypt/',
        'Butzer\'s carrying-capacity figures, "the ones most often used as a rule of thumb": about 870,000 at the unification (3000 BC), about 1.6 million in the '
        'late Old Kingdom (2500 BC), about 2 million in the Middle Kingdom (1800 BC). Independent source for the populations.'),
    ZK=('zakrzewski_2003', 'S. R. Zakrzewski, "Variation in ancient Egyptian stature and body proportions", American Journal of Physical Anthropology 121 (2003) '
        '219–229 (search extract, S285)', 'https://eprints.soton.ac.uk/12076/1/2003AJPA121pp219-229.pdf',
        'After Butzer (1976): about 16,000 km² under cultivation in the Late Predynastic, supporting about 300,000 people; about 1.5 million in the Old Kingdom.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCW = ';'.join((W, LP, UC))
SRC = {p: SRCW for p in ALL}

d.add_term('places', id='place.itjtawy', en='Itjtawy', zh='伊特塔维', note_en='Royal city founded by Amenemhat I; not yet located, probably near Lisht',
           note_zh='阿蒙涅姆赫特一世所建王城；确址未明，或在利斯特附近', modern_en='Lisht (probable)', modern_zh='利斯特（可能）', country='EGY',
           lat='29.57', lon='31.231', wikidata='Q389285', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. polities, labels and spans (D1 a, D2 a)
for pid_, en_, q_ in [(ED, 'Early Dynastic Period of Egypt', 'Q187979'), (OK, 'Old Kingdom of Egypt', 'Q177819'), (D78, 'Eighth Dynasty of Egypt', 'Q1400616'),
                      (D910, 'Ninth Dynasty of Egypt', 'Q728449'), (MK, 'Middle Kingdom of Egypt', 'Q191324'), (D14, 'Fourteenth Dynasty of Egypt', 'Q650945'),
                      (ABY, 'Abydos Dynasty', 'Q15631010'), (HYK, 'Fifteenth Dynasty of Egypt', 'Q728479'), (D16, 'Sixteenth Dynasty of Egypt', 'Q737695')]:
    d.set_polity(pid_, source=SRCW, enwiki=en_, wikidata=q_)
d.set_polity(D14, source=SRCW, founder_en='Nehesy', founder_zh='内赫西')

assert [(s['start'], s['end']) for s in d.spans(ED)] == [('-3150', '-2686')]
d.set_span(ED, 1, start='-3170', start_precision=CI, end_precision=CI, certainty=DI, source=SRCW,
           note_en=TAG[0] + 'The Thinite kingdom and the Early Dynastic Period of Egypt (D1 a): counted from the kings of Dynasty 0 buried at Abydos (Umm el-Qa\'ab) '
           'whose names appear in serekhs and ink inscriptions in succession (Iry-Hor, c. 3170, and Ka, c. 3150; tier A by T-C7, the earliest readable '
           'hieroglyphic records), the same royal cemetery and line from which Narmer completed the unification of Upper and Lower Egypt (c. 3100). The First '
           'and Second Dynasties ruled from Thinis with Memphis as the northern centre; the strife between Horus and Seth kings at the end of the Second Dynasty '
           '(Seth-Peribsen in Upper Egypt) ended under Khasekhemwy. Ends with Djoser\'s accession and the Third Dynasty at Memphis (c. 2686): the descent of '
           'Djoser from Khasekhemwy through Nimaathap is probable, but historiography treats the Old Kingdom as a state period of its own, so the S28/S33 cut '
           'stands (D2 a). The rival centres of Nekhen and Naqada and the Lower Egyptian kings of the Palermo Stone are recorded (X1185). Dates in the '
           'conventional chronology, circa; the start is disputed.',
           note_zh=TAG[1] + '提尼斯王国与埃及早王朝时期（D1 a）：自葬于阿拜多斯（乌姆卡布）之零王朝诸王起算，其名以塞拉赫与墨书铭文相继见载（伊利—荷尔约前3170年、卡约前3150年；'
           '依T-C7为A级，最早之可读象形文字记录），纳尔迈即出此同一王陵与王系，完成上下埃及之统一（约前3100年）。第一、第二王朝都提尼斯，孟菲斯为北方中心；第二王朝末荷鲁斯王与塞特王'
           '之争（上埃及之塞特—伯里布森）至哈塞海姆威而止。以左塞尔即位、第三王朝定都孟菲斯（约前2686年）终：左塞尔经尼玛阿哈普出自哈塞海姆威之说可能，然史学以古王国为独立之国家时期，'
           '故S28/S33之切分保留（D2 a）。涅亨与涅伽达之对立中心及巴勒莫石碑所载下埃及诸王另录（X1185）。年代依通行年表，均为约数；起始有争议。')
assert [(s['start'], s['end']) for s in d.spans(OK)] == [('-2686', '-2181')]
d.set_span(OK, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Old Kingdom of Egypt: the Third to Sixth Dynasties at Memphis, from Djoser\'s accession (c. 2686) to the death of Netjerkare '
           'Siptah, the last king of the Sixth Dynasty in the Turin list (c. 2181). Kept apart from the Early Dynastic Period and from the Eighth Dynasty by the '
           'historiography test of v1.11 R2 (separate period articles; D2 a): the Third Dynasty\'s descent from Khasekhemwy is probable but not established (S28 '
           'note), and the Memphite kings after Siptah are counted as the First Intermediate Period. The dynastic changes inside it (Sneferu probably Huni\'s son; '
           'Userkaf probably of Khufu\'s line; Teti married to Unas\'s daughter) are phases.',
           note_zh=TAG[1] + '埃及古王国：孟菲斯之第三至第六王朝，自左塞尔即位（约前2686年）至都灵王表所载第六王朝末王奈杰尔卡拉·西普塔赫之卒（约前2181年）。依v1.11 R2之史学检验'
           '（各有时期条目；D2 a）与早王朝时期及第八王朝分立：第三王朝出自哈塞海姆威之说可能但未确证（S28说明），西普塔赫之后之孟菲斯诸王归入第一中间期。其内之王朝更替（斯尼弗鲁或为'
           '胡尼之子；乌塞尔卡夫或出胡夫一系；特提娶乌纳斯之女）为阶段。')
assert [(s['start'], s['end']) for s in d.spans(D78)] == [('-2181', '-2160')]
d.set_span(D78, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Eighth Dynasty of Egypt (with the Seventh, which Manetho\'s "seventy kings for seventy days" makes a literary figure): about '
           'seventeen Memphite kings after the Old Kingdom, several with Neferkare names that claim Pepi II\'s line, ruling in quick succession while the '
           'nomarchs held the provinces (the Coptos decrees). Ended when the nomarchs of Herakleopolis took the kingship (c. 2160; D2 a: a new polity by the '
           'historiography test of v1.11 R2).',
           note_zh=TAG[1] + '埃及第八王朝（连同第七王朝；曼涅托所谓“七十王七十日”属文学修辞）：古王国之后孟菲斯约十七王，多以奈费尔卡拉为名以示承佩皮二世之统，相继短暂在位，'
           '时诺姆长据各地（科普托斯敕令）。赫拉克利奥波利斯之诺姆长夺取王位（约前2160年）而止（D2 a：依v1.11 R2之史学检验为新政体）。')
assert [(s['start'], s['end']) for s in d.spans(D910)] == [('-2160', '-2050')]
d.set_span(D910, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Ninth and Tenth Dynasties of Egypt, the kings of Herakleopolis (Khety I to Merikare), who took the kingship from the Memphite line '
           'by force (Manetho\'s Achthoes "more terrible than his predecessors") and ruled Lower and Middle Egypt; there is no contemporary evidence for a '
           'division between the two dynasties (UCL). From c. 2150 the Theban kingdom of the Intefs (P00010) held Upper Egypt against them, the border war '
           'running around Abydos and Asyut. Ended by Mentuhotep II\'s conquest of Herakleopolis (c. 2050).',
           note_zh=TAG[1] + '埃及第九、第十王朝，即赫拉克利奥波利斯诸王（赫提一世至美利卡拉），以武力自孟菲斯一系夺取王位（曼涅托称阿赫托伊斯“较其前人更为暴虐”），统下埃及与中埃及；'
           '两王朝之分并无同时代证据（UCL）。约前2150年起底比斯因特夫诸王之王国（P00010）据上埃及与之相抗，边界战事在阿拜多斯与艾斯尤特一带。孟图霍特普二世攻取赫拉克利奥波利斯'
           '（约前2050年）而止。')
assert [(s['start'], s['end']) for s in d.spans(MK)] == [('-2150', '-1650')]
d.set_span(MK, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Theban kingdom of the Eleventh Dynasty (Mentuhotep I and the Intefs, from c. 2150), which Mentuhotep II extended over all Egypt by '
           'conquering Herakleopolis (c. 2055–2050), and the Middle Kingdom that followed: the Twelfth Dynasty of Amenemhat I, the vizier, an internal takeover '
           '(R2 v1.11) who moved the residence to Itjtawy, and the Thirteenth Dynasty at Itjtawy, many short reigns under a stable administration. The '
           'conventional Middle Kingdom ends with the Twelfth Dynasty (1802) or in the mid Thirteenth (c. 1700); the polity continues while the Thirteenth '
           'Dynasty kept its own government, losing the eastern Delta to the Fourteenth Dynasty (c. 1725), until the Hyksos took Memphis (c. 1650).',
           note_zh=TAG[1] + '第十一王朝之底比斯王国（孟图霍特普一世与因特夫诸王，约前2150年起），孟图霍特普二世攻取赫拉克利奥波利斯（约前2055—前2050年）而统一全埃及，继之为中王国：'
           '维齐尔阿蒙涅姆赫特一世之第十二王朝属内部夺权（R2 v1.11），迁居伊特塔维；第十三王朝仍都伊特塔维，在位多短而行政稳定。通行之中王国止于第十二王朝末（前1802年）或第十三王朝'
           '中期（约前1700年）；本政体则延续至第十三王朝仍自有政府之时，约前1725年东三角洲为第十四王朝所据，至希克索斯攻取孟菲斯（约前1650年）而止。')
assert [(s['start'], s['end']) for s in d.spans(D14)] == [('-1725', '-1650')]
d.set_span(D14, 1, start_precision=CI, end_precision=CI, certainty=DI, source=SRCW,
           note_en=TAG[0] + 'The Fourteenth Dynasty of Egypt, kings of the eastern Delta beside the Thirteenth Dynasty, from Nehesy (c. 1705), the first king '
           'in the Turin list, and his predecessors (c. 1725, the conventional start). Their capital was Avaris (Ryholt) or Xois (Manetho). Ryholt\'s earlier '
           'kings known from seals (Yakbim, Ya\'ammu, Qareh, Ammu, Sheshi) would move the start to c. 1805; their position is disputed and they are not entered. '
           'Most reigns were very short. Ended by the Hyksos of the Fifteenth Dynasty (c. 1650).',
           note_zh=TAG[1] + '埃及第十四王朝，与第十三王朝并立之东三角洲诸王，自都灵王表首王内赫西（约前1705年）及其前人（约前1725年，通行之始）起。都阿瓦里斯（赖霍尔特）或克索伊斯'
           '（曼涅托）。赖霍尔特据印章所列之更早诸王（雅克比姆、雅阿穆、卡雷赫、阿穆、谢希）将使起始提前至约前1805年；其位置有争议，不录。在位多甚短。为第十五王朝之希克索斯所灭'
           '（约前1650年）。')
assert [(s['start'], s['end']) for s in d.spans(ABY)] == [('-1650', '-1600')]
d.set_span(ABY, 1, start_precision=CI, end_precision=CI, certainty=DI, source=SRCW,
           note_en=TAG[0] + 'The Abydos Dynasty, a local kingdom of Middle and Upper Egypt proposed by Ryholt from the Turin list and confirmed by the tomb of '
           'Woseribre Senebkay at Abydos (found 2014), contemporary with the Fifteenth and Sixteenth Dynasties (c. 1650–1600). Its end is unknown; it was '
           'probably absorbed by Thebes or the Hyksos.',
           note_zh=TAG[1] + '阿拜多斯王朝，赖霍尔特据都灵王表所提出之中、上埃及地方王国，阿拜多斯之沃塞里布拉·塞内布卡伊墓（2014年发现）证实之，与第十五、第十六王朝同时（约前1650—'
           '前1600年）。其终未详，或为底比斯或希克索斯所并。')
assert [(s['start'], s['end']) for s in d.spans(HYK)] == [('-1650', '-1550')]
d.set_span(HYK, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Fifteenth Dynasty of Egypt, the Hyksos ("rulers of foreign lands") of West Semitic origin at Avaris, who took Memphis (c. 1650) and '
           'ruled Lower and Middle Egypt up to Cusae, with the Theban kings and Kerma as their neighbours; they took Thebes about 1582. Ahmose I of Thebes '
           '(P00022) took Avaris and expelled them (c. 1550; Ryholt dates Khamudi to 1541–1540).',
           note_zh=TAG[1] + '埃及第十五王朝，阿瓦里斯之西闪米特裔希克索斯（“异邦之统治者”），约前1650年攻取孟菲斯，统下埃及与中埃及至库塞，与底比斯诸王及凯尔迈为邻；约前1582年攻取底比斯。'
           '底比斯之雅赫摩斯一世（P00022）攻取阿瓦里斯并驱逐之（约前1550年；赖霍尔特定哈穆迪为前1541—前1540年）。')
assert [(s['start'], s['end']) for s in d.spans(D16)] == [('-1649', '-1582')]
d.set_span(D16, 1, start_precision=CI, end_precision=CI, certainty=PR, source=SRCW,
           note_en=TAG[0] + 'The Sixteenth Dynasty of Egypt, Theban kings after the fall of Memphis (Ryholt; Manetho\'s sixteenth dynasty were Hyksos vassals), '
           'from Djehuty (c. 1649) to Sekhemre Shedwaset; Nebiryraw I reigned 26 years. Ended when the Hyksos took Thebes (c. 1582); the Seventeenth Dynasty '
           'that followed at Thebes begins the New Kingdom line (P00022).',
           note_zh=TAG[1] + '埃及第十六王朝，孟菲斯陷落后之底比斯诸王（赖霍尔特；曼涅托之第十六王朝为希克索斯附庸），自杰胡提（约前1649年）至塞赫姆拉·谢德瓦塞特；内比里亚乌一世在位'
           '26年。希克索斯攻取底比斯（约前1582年）而止；其后之底比斯第十七王朝为新王国一系之始（P00022）。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[ED] = d.rephase(ED, [
    P(-3170, -3100, 'The Thinite kingdom of Dynasty 0', '零王朝之提尼斯王国',
      'From the first kings named in succession at Abydos (Iry-Hor, Ka; D1 a): an Upper Egyptian kingdom beside the rival centres of Nekhen and Naqada, with '
      'the earliest hieroglyphic labels and serekhs, wars into the Delta (Scorpion II), until Narmer\'s unification of the Two Lands (c. 3100).',
      '自阿拜多斯相继见载之最早诸王（伊利—荷尔、卡；D1 a）起：与涅亨、涅伽达对立中心并存之上埃及王国，有最早之象形文字标签与塞拉赫，用兵三角洲（蝎子王二世），至纳尔迈统一两地'
      '（约前3100年）止。'),
    P(-3100, -2890, 'The First Dynasty', '第一王朝',
      'From Narmer\'s unification (c. 3100; Ph3: the whole valley and Delta): the royal tombs and retainer burials at Abydos, the foundation of Memphis, the '
      'double crown and the royal annals, campaigns in Nubia and Sinai, until the end of Qa\'a\'s reign (c. 2890).',
      '自纳尔迈统一（约前3100年；Ph3：全河谷与三角洲）起：阿拜多斯之王陵与殉葬，孟菲斯之建立，双冠与王室年鉴，远征努比亚与西奈，至卡阿王朝末（约前2890年）止。',
      long_=('the dynasty has no datable turning point inside it; the two centuries of the First Dynasty are one era in the sources',
             '王朝内无可确定年代之转折；第一王朝两百年于史料中为一时代')),
    P(-2890, -2686, 'The Second Dynasty', '第二王朝',
      'From Hotepsekhemwy\'s accession (c. 2890): royal tombs at Saqqara, the division of the country at the end of Nynetjer\'s reign, the Seth king '
      'Peribsen in Upper Egypt, and the reunification under Khasekhemwy, until Djoser\'s accession (c. 2686).',
      '自赫特普塞赫姆威即位（约前2890年）起：萨卡拉之王陵，尼内杰尔晚年国家分裂，上埃及之塞特王伯里布森，至哈塞海姆威重新统一，至左塞尔即位（约前2686年）止。',
      long_=('the order of the kings between Nynetjer and Khasekhemwy is unknown, so no datable boundary exists inside the dynasty',
             '尼内杰尔与哈塞海姆威之间诸王次序不明，故王朝内无可确定年代之分界'))],
    source=SRCW, reason='re-phased (§1a)')
PH[OK] = d.rephase(OK, [
    P(-2686, -2498, 'The pyramid age: the Third and Fourth Dynasties', '金字塔时代：第三、第四王朝',
      'From Djoser\'s accession (c. 2686): the Step Pyramid, Sneferu\'s pyramids at Meidum and Dahshur, the Giza pyramids of Khufu, Khafre and Menkaure, '
      'the centralised state of the vizier and the nomarchs, until Shepseskaf\'s death (c. 2498). Kept as one phase for rubric anchor no. 14.',
      '自左塞尔即位（约前2686年）起：阶梯金字塔，斯尼弗鲁于美杜姆与代赫舒尔之金字塔，胡夫、哈夫拉与孟考拉之吉萨金字塔，维齐尔与诺姆长之集权国家，至谢普塞斯卡夫卒（约前2498年）止。'
      '为评分基准第14号保留为一阶段。',
      long_=('the Third and Fourth Dynasties are probably one house (Sneferu was probably Huni\'s son, so Ph2 b does not apply), and the pyramid age is graded '
             'as one era (rubric anchor no. 14)', '第三、第四王朝或属同一王室（斯尼弗鲁或为胡尼之子，故Ph2 b不适用），金字塔时代按一时代评分（评分基准第14号）')),
    P(-2498, -2345, 'The Fifth Dynasty', '第五王朝',
      'From Userkaf\'s accession (c. 2498): the sun temples and pyramids at Abusir, the cult of Ra, the expeditions to Punt and Byblos, Djedkare\'s '
      'administrative reforms and the Pyramid Texts of Unas, until Teti\'s accession (c. 2345).',
      '自乌塞尔卡夫即位（约前2498年）起：阿布西尔之太阳神庙与金字塔，拉神崇拜，远航蓬特与比布鲁斯，杰德卡拉之行政改革与乌纳斯金字塔铭文，至特提即位（约前2345年）止。',
      long_=('the Fifth Dynasty is one era in the sources and has no datable turning point inside it (153 years)', '第五王朝于史料中为一时代，期间无可确定年代之转折（153年）')),
    P(-2345, -2278, 'The early Sixth Dynasty', '第六王朝前期',
      'From Teti\'s accession (c. 2345): Pepi I\'s long reign and the campaigns of Weni against the "sand-dwellers" of Canaan, Merenre\'s Nubian expeditions '
      '(Harkhuf), and the growing power of provincial nomarchs, until Pepi II\'s accession (c. 2278).',
      '自特提即位（约前2345年）起：佩皮一世长期在位与韦尼征讨迦南“沙居者”，梅伦拉之努比亚远征（哈尔胡夫），各地诺姆长之势渐盛，至佩皮二世即位（约前2278年）止。'),
    P(-2278, -2181, 'Pepi II and the end of the Old Kingdom', '佩皮二世与古王国之终',
      'From Pepi II\'s accession as a child (c. 2278; Ph3: a reign historiography treats as an era of its own): the longest reign of the period, hereditary '
      'nomarchs and decentralisation, low Nile floods, the short reigns of Merenre II and Netjerkare Siptah, until the end of the Sixth Dynasty (c. 2181).',
      '自佩皮二世幼年即位（约前2278年；Ph3：史学视为独立时代之王朝）起：同期最长之在位，诺姆长世袭与分权，尼罗河低水位，梅伦拉二世与奈杰尔卡拉·西普塔赫之短暂在位，至第六王朝终'
      '（约前2181年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D78] = d.rephase(D78, [
    P(-2181, -2160, 'The Memphite kings of the Eighth Dynasty', '第八王朝之孟菲斯诸王',
      'From the end of the Sixth Dynasty (c. 2181): about seventeen short reigns at Memphis, Qakare Ibi\'s small pyramid, the Coptos decrees of Neferkaure '
      'and Neferkauhor for the nomarch Shemay, until the Herakleopolitan seizure of the kingship (c. 2160).',
      '自第六王朝终（约前2181年）起：孟菲斯约十七位短暂在位之王，卡卡拉·伊比之小金字塔，奈费尔考拉与奈费尔考霍尔颁予诺姆长舍迈之科普托斯敕令，至赫拉克利奥波利斯夺取王位（约前2160年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D910] = d.rephase(D910, [
    P(-2160, -2050, 'The Herakleopolitan kingdom', '赫拉克利奥波利斯王国',
      'From the seizure of the kingship by the nomarchs of Herakleopolis (c. 2160): Lower and Middle Egypt under the Khety kings, the war with Thebes over '
      'Abydos and the Thinite nome, the Teaching for King Merikare, until Mentuhotep II took Herakleopolis (c. 2050).',
      '自赫拉克利奥波利斯诺姆长夺取王位（约前2160年）起：赫提诸王治下之下埃及与中埃及，与底比斯争夺阿拜多斯与提尼斯诺姆之战，《给美利卡拉王的教谕》，至孟图霍特普二世攻取赫拉克利奥波利斯'
      '（约前2050年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[MK] = d.rephase(MK, [
    P(-2150, -2055, 'The Theban kingdom of the Eleventh Dynasty', '第十一王朝之底比斯王国',
      'From the Theban rulers\' assumption of the kingship (Mentuhotep I, Intef I, c. 2150): Upper Egypt from Elephantine to Abydos under Intef II\'s 49-year '
      'reign, the war with Herakleopolis, until Mentuhotep II\'s reunification (c. 2055).',
      '自底比斯统治者称王（孟图霍特普一世、因特夫一世，约前2150年）起：因特夫二世在位49年间据有自象岛至阿拜多斯之上埃及，与赫拉克利奥波利斯交战，至孟图霍特普二世重新统一'
      '（约前2055年）止。'),
    P(-2055, -1991, 'The reunified Eleventh Dynasty', '重新统一之第十一王朝',
      'From Mentuhotep II\'s reunification (c. 2055; Ph3: the whole of Egypt): the temple at Deir el-Bahari, campaigns in Nubia, Mentuhotep III\'s expedition '
      'to Punt, until the vizier Amenemhat took the throne (c. 1991).',
      '自孟图霍特普二世重新统一（约前2055年；Ph3：全埃及）起：代尔拜赫里神庙，用兵努比亚，孟图霍特普三世远航蓬特，至维齐尔阿蒙涅姆赫特登基（约前1991年）止。'),
    P(-1991, -1878, 'The early Twelfth Dynasty', '第十二王朝前期',
      'From Amenemhat I\'s accession (c. 1991; Ph2 b: a new ruling house): the new residence at Itjtawy, co-regencies, Senusret I\'s conquest of Lower Nubia '
      'to the Second Cataract and the classical literature (Sinuhe), until Senusret III\'s accession (c. 1878).',
      '自阿蒙涅姆赫特一世即位（约前1991年；Ph2 b：新王室）起：新都伊特塔维，共治制，辛努塞尔特一世征服下努比亚至第二瀑布与古典文学（《辛努亥的故事》），至辛努塞尔特三世即位'
      '（约前1878年）止。'),
    P(-1878, -1802, 'Senusret III and the late Twelfth Dynasty', '辛努塞尔特三世与第十二王朝后期',
      'From Senusret III\'s accession (c. 1878; Ph3: the reform of the provinces and the Nubian conquest): the nomarchs curbed, the fortresses at Semna, '
      'Amenemhat III\'s works in the Faiyum and his long reign, until Sobekneferu\'s death (c. 1802).',
      '自辛努塞尔特三世即位（约前1878年；Ph3：地方改革与征服努比亚）起：抑制诺姆长，塞姆纳要塞，阿蒙涅姆赫特三世之法尤姆工程与长期在位，至索贝克奈弗鲁卒（约前1802年）止。'),
    P(-1802, -1725, 'The Thirteenth Dynasty at Itjtawy', '伊特塔维之第十三王朝',
      'From Sekhemre Khutawy Sobekhotep\'s accession (c. 1802; Ph2 b: a new line): many short reigns from Itjtawy under strong viziers, Lower Nubia still '
      'held, until the eastern Delta broke away under the Fourteenth Dynasty (c. 1725).',
      '自塞赫姆拉·胡塔维·索贝克霍特普即位（约前1802年；Ph2 b：新王系）起：伊特塔维诸王在位多短，倚强势维齐尔治国，仍据下努比亚，至东三角洲为第十四王朝所据（约前1725年）止。'),
    P(-1725, -1650, 'The later Thirteenth Dynasty', '第十三王朝后期',
      'From the secession of the eastern Delta (c. 1725; Ph3: the loss of the Delta): Neferhotep I and Sobekhotep IV, the long reign of Merneferre Ay, the '
      'loss of Lower Nubia to Kerma, until the Hyksos took Memphis (c. 1650).',
      '自东三角洲分立（约前1725年；Ph3：失三角洲）起：奈费尔霍特普一世与索贝克霍特普四世，梅尔奈费尔拉·阿伊之长期在位，下努比亚为凯尔迈所夺，至希克索斯攻取孟菲斯（约前1650年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D14] = d.rephase(D14, [
    P(-1725, -1650, 'The Delta kingdom of the Fourteenth Dynasty', '第十四王朝之三角洲王国',
      'From the secession of the eastern Delta (c. 1725): Nehesy and about fifty short reigns in the Turin list, famine and possibly plague at Avaris '
      '(Ryholt), until the Hyksos conquest (c. 1650).',
      '自东三角洲分立（约前1725年）起：都灵王表所载内赫西及约五十位短暂在位之王，阿瓦里斯之饥荒或疫病（赖霍尔特），至希克索斯征服（约前1650年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[ABY] = d.rephase(ABY, [
    P(-1650, -1600, 'The Abydos kingdom', '阿拜多斯王国',
      'From the fall of Memphis (c. 1650): a local line at Abydos (Senebkay, Wepwawetemsaf, Pantjeny) whose tombs reused Middle Kingdom stone, until its '
      'disappearance (c. 1600).',
      '自孟菲斯陷落（约前1650年）起：阿拜多斯之地方王系（塞内布卡伊、韦普瓦韦特姆萨夫、潘杰尼），其墓葬重用中王国石材，至其消失（约前1600年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[HYK] = d.rephase(HYK, [
    P(-1650, -1550, 'Hyksos rule from Avaris', '阿瓦里斯之希克索斯统治',
      'From the Hyksos conquest of Memphis (c. 1650): Lower and Middle Egypt ruled from Avaris with Egyptian scribes, trade with the Levant, Cyprus and Crete, '
      'the horse and chariot, Khyan\'s finds from Knossos to Hattusa, Apepi\'s long reign and the copying of the Rhind papyrus, the conquest of Thebes '
      '(c. 1582), until Ahmose I took Avaris (c. 1550).',
      '自希克索斯攻取孟菲斯（约前1650年）起：自阿瓦里斯以埃及书吏统治下埃及与中埃及，与黎凡特、塞浦路斯与克里特通商，马与战车，赫扬之物远见于克诺索斯与哈图沙，阿佩皮长期在位与'
      '《莱因德纸草书》之抄写，攻取底比斯（约前1582年），至雅赫摩斯一世攻取阿瓦里斯（约前1550年）止。')],
    source=SRCW, reason='re-phased (§1a)')
PH[D16] = d.rephase(D16, [
    P(-1649, -1582, 'The Theban kingdom of the Sixteenth Dynasty', '第十六王朝之底比斯王国',
      'From the fall of Memphis and the rise of a Theban line (Djehuty, c. 1649): Upper Egypt from Thebes against the Hyksos, famine under Neferhotep III, '
      'Nebiryraw I\'s 26-year reign, until the Hyksos took Thebes (c. 1582).',
      '自孟菲斯陷落、底比斯王系兴起（杰胡提，约前1649年）起：以底比斯据上埃及抗希克索斯，奈费尔霍特普三世时之饥荒，内比里亚乌一世在位26年，至希克索斯攻取底比斯（约前1582年）止。')],
    source=SRCW, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
# Each note: the position in enwiki "List of pharaohs" with the king article's infobox, and the position in the UCL Digital Egypt lists.
N_SET = N_ADD = N_DEL = 0
SAME = ('same order', '同序')
def _note(no, ien, izh, u, xen='', xzh=''):
    a_en = f'enwiki list no. {no}' if no else 'enwiki list (position uncertain)'
    a_zh = f'英文维基列表第{no}位' if no else '英文维基列表（位置未定）'
    en = a_en + (f', infobox {ien}' if ien else '') + f'; UCL Digital Egypt: {u[0]}' + (f'. {xen}' if xen else '')
    zh = a_zh + (f'，信息框{izh}' if izh else '') + f'；UCL数字埃及：{u[1]}' + (f'。{xzh}' if xzh else '')
    return en, zh
def chk(pid_, rid, s, e, cert, no, ien, izh, u=SAME, xen='', xzh='', sp=CI, ep=CI, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    nen, nzh = _note(no, ien, izh, u, xen, xzh)
    d.set_ruler(rid, source=SRCW, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, no, ien, izh, u, xen='', xzh='', role='monarch', title=PH_T, **f):
    global N_ADD
    nen, nzh = _note(no, ien, izh, u, xen, xzh)
    if e == '':
        sp, ep = 'floruit', 'unknown'
    else:
        sp, ep = CI, CI
    d.add_ruler(pid_, source=SRCW, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
FL_EN, FL_ZH = 'floruit placed in the list order; no reign dates are known', '依列表次序定其在位可考年份；在位年代不详'

# --- the Early Dynastic Period: 13 legacy rows, 10 added (D1 a: Dynasty 0)
assert len(d.rulers(ED)) == 13, len(d.rulers(ED))
add(ED, 'Iry-Hor', '伊利—荷尔', -3170, '', DI, None, 'c. 3170, Naqada IIIB2', '约前3170年，涅伽达三期B2', ('Dynasty 0, after "Crocodile"', '零王朝，列于“鳄鱼”之后'),
    'Protodynastic list (Upper Egypt) no. 14; tomb B0/1/2 at Umm el-Qa\'ab; his name on ink inscriptions and jars; possibly read Ra; ' + FL_EN,
    '原王朝列表（上埃及）第14位；乌姆卡布之B0/1/2墓；其名见于墨书与陶罐；或读作拉；' + FL_ZH)
add(ED, 'Ka', '卡', -3150, '', DI, None, 'c. 3150', '约前3150年', ('Dynasty 0, after Iry-Hor', '零王朝，列于伊利—荷尔之后'),
    'Protodynastic list (Upper Egypt) no. 15 (alternatively Sekhen); serekhs on jars from Abydos to the Delta; ' + FL_EN,
    '原王朝列表（上埃及）第15位（或读塞亨）；塞拉赫见于自阿拜多斯至三角洲之陶罐；' + FL_ZH)
add(ED, 'Scorpion II', '蝎子王二世', -3130, '', DI, None, '32nd century BC', '前32世纪', ('Dynasty 0, "Scorpion", before Narmer', '零王朝，“蝎子”，列于纳尔迈之前'),
    'Protodynastic list (Upper Egypt) no. 16; the Scorpion Macehead from Hierakonpolis; perhaps a king of Nekhen rather than Thinis, and perhaps the same as '
    'Scorpion I; ' + FL_EN, '原王朝列表（上埃及）第16位；希拉孔波利斯之蝎子王权标头；或为涅亨而非提尼斯之王，或与蝎子王一世为同一人；' + FL_ZH)
chk(ED, 'R000001', -3130, -3100, PR, 1, 'c. 3100', '约前3100年', ('the last king of Dynasty 0', '零王朝末王'),
    'Meni (Menes) of the Ramesside lists; completed the unification', '拉美西斯时代王表之美尼（美尼斯）；完成统一')
chk(ED, 'R000002', -3100, -3050, PR, 2, 'about 35 years; radiocarbon accession 3111–3045 (68%)', '约35年；放射性碳测定即位于前3111—前3045年（68%）',
    ('first of Dynasty 1 (about 3000–2750)', '第一王朝（约前3000—前2750年）首王'), 'End moved from 3000 BCE (a hundred-year reign) to fit the reign length',
    '止年由前3000年（百年在位）移前以合在位年数')
chk(ED, 'R000003', -3050, -3000, PR, 3, 'about 40 years, c. 3000; Royal Annals 47 years', '约40年，约前3000年；王室年鉴47年', SAME,
    'Start moved from 3000 to follow Hor-Aha', '始年由前3000年移前以接荷尔—阿哈')
chk(ED, 'R000004', -3000, -2980, PR, 4, '10–16 years, c. 2980', '10—16年，约前2980年')
chk(ED, 'R000006', -2970, -2960, PR, None, 'c. 2965', '约前2965年', ('Queen Merytneit, after Djet', '王后美丽奈茨，列于哲特之后'),
    'Listed as a queen: "almost certainly ruled as regent during Den\'s minority"; re-entered as regent (A.3), not as a reigning queen',
    '列为王后：“几可确定于登年幼时摄政”；改作摄政（A.3），非在位女王', role='regent', title_id=QR)
chk(ED, 'R000005', -2970, -2930, PR, 5, '42 years from c. 2970', '自约前2970年起42年')
chk(ED, 'R000007', -2930, -2920, PR, 6, '8–10 years, c. 2930', '8—10年，约前2930年')
chk(ED, 'R000008', -2920, -2910, PR, 7, '8½ years, c. 2920', '8年半，约前2920年')
chk(ED, 'R000009', -2910, -2890, PR, 8, 'c. 33 years, c. 2910', '约33年，约前2910年', name_zh='卡阿')
chk(ED, 'R000010', -2890, -2865, PR, 1, '25–29 or 38 years, 29th century', '25—29或38年，前29世纪', ('first of Dynasty 2', '第二王朝首王'))
chk(ED, 'R000011', -2865, -2852, PR, 2, '10–14 years', '10—14年', ('Raneb (the older reading), second', '拉内布（旧读），第二位'))
chk(ED, 'R000012', -2852, -2815, PR, 3, '35–49 years, most probably 40', '35—49年，最可能为40年', SAME,
    'Egypt was divided by the end of his reign', '其末年埃及分裂')
for en, zh, y, no, ien, izh, u, xen, xzh in [
        ('Wadjenes', '瓦杰内斯', -2800, 4, 'c. 2800–2780', '约前2800—前2780年', ('not listed (perhaps Weneg)', '未列（或即韦内格）'),
         'Ramesside lists only; Turin gives a lifespan of 70 years', '仅见于拉美西斯时代王表；都灵王表载其寿70岁'),
        ('Senedj', '塞内德', -2780, 5, 'c. 2780–2740?', '约前2780—前2740年？', ('Sened, after Peribsen', '塞内德，列于伯里布森之后'),
         'Ramesside lists and a later cult', '见于拉美西斯时代王表与后世祭祀'),
        ('Neferkare I', '奈费尔卡拉一世', -2760, 6, '', '', ('not listed', '未列'), 'Ramesside lists only (Manetho\'s Khaires, 17 years)',
         '仅见于拉美西斯时代王表（曼涅托之凯雷斯，17年）'),
        ('Neferkasokar', '奈费尔卡索卡尔', -2745, 7, '8 years 3 months', '8年3个月', ('not listed', '未列'), 'Ramesside lists only', '仅见于拉美西斯时代王表'),
        ('Hudjefa I', '胡杰法一世', -2725, 8, '11 years 8 months 4 days, 28th century', '11年8个月4日，前28世纪', ('not listed', '未列'),
         'A lacuna in the Turin list ("missing") counted as a king', '都灵王表之缺文（“佚失”）被计为一王'),
        ('Seth-Peribsen', '塞特—伯里布森', -2740, None, 'length unknown', '在位年数不详', ('Peribsen', '伯里布森'),
         'Upper Egypt only; a Seth king, perhaps Nynetjer\'s successor in the south; tomb at Abydos', '仅据上埃及；塞特王，或为尼内杰尔于南方之继承者；墓在阿拜多斯'),
        ('Sekhemib-Perenmaat', '塞赫姆伊布—佩伦玛阿特', -2720, None, 'c. 2720', '约前2720年', ('Sekhemib', '塞赫姆伊布'),
         'Probably ruled in Upper Egypt; perhaps the same as Peribsen', '或统上埃及；或与伯里布森为同一人')]:
    add(ED, en, zh, y, '', DI, no, ien, izh, u, xen + '; ' + FL_EN, xzh + '；' + FL_ZH)
chk(ED, 'R000013', -2703, -2686, PR, 9, '18 years, c. 2690', '18年，约前2690年', ('Khasekhem and Khasekhemwy (perhaps one king), last', '哈塞海姆与哈塞海姆威（或为一人），末位'),
    'Reunited the country; his serekh names both Horus and Seth', '重新统一国家；其塞拉赫兼署荷鲁斯与塞特')

# --- the Old Kingdom: 27 legacy rows
assert len(d.rulers(OK)) == 27, len(d.rulers(OK))
for rid, s, e, cert, no, ien, izh, u, xen, xzh, kw in [
        ('R000014', -2686, -2648, PR, 1, 'c. 2686–2648 (Van de Mieroop)', '约前2686—前2648年（范德米鲁普）', ('Netjerkhet (Djoser), first of Dynasty 3 (2686–2600)', '奈杰里赫特（左塞尔），第三王朝（前2686—前2600年）首王'), '', '', {}),
        ('R000015', -2648, -2641, PR, 2, '6 or 7 years, c. 2650', '6或7年，约前2650年', SAME, '', '', {}),
        ('R000016', -2641, -2639, DI, 3, 'Turin 18 years, "most likely less"', '都灵王表18年，“很可能更短”', ('fourth, as Sanakht (Nebka?)', '第四位，作萨纳赫特（内布卡？）'),
         'Position disputed; dates squeezed between Sekhemkhet and Huni (the legacy rows overlapped)', '位置有争议；年代限于塞赫姆赫特与胡尼之间（旧数据重叠）', {}),
        ('R000018', -2639, -2637, DI, 4, 'duration unknown', '在位年数不详', ('third', '第三位'),
         'Position disputed; dates squeezed between Sekhemkhet and Huni (the legacy rows overlapped)', '位置有争议；年代限于塞赫姆赫特与胡尼之间（旧数据重叠）', {}),
        ('R000017', -2637, -2613, PR, 5, 'unknown; 24 years in the legacy rows', '不详；旧数据24年', SAME, 'First well-attested throne name', '首个确证之王名', {}),
        ('R000019', -2613, -2589, PR, 1, '24, 30 or 48 years, c. 2600', '24、30或48年，约前2600年', ('Snefru, first of Dynasty 4 (2600–2450)', '斯尼弗鲁，第四王朝（前2600—前2450年）首王'), '', '', {}),
        ('R000020', -2589, -2566, PR, 2, 'early 26th century (proposed 2579–2556)', '前26世纪初（拟定前2579—前2556年）', SAME, '', '', {}),
        ('R000021', -2566, -2558, PR, 3, '7 to 23 years', '7至23年', SAME, '', '', {}),
        ('R000022', -2558, -2532, PR, 4, 'c. 2558 – c. 2532', '约前2558—约前2532年', SAME, '', '', {}),
        ('R000023', -2532, -2503, PR, 5, 'c. 2532 – c. 2503', '约前2532—约前2503年', ('after Nebka (Bikheris)', '列于内布卡（比克里斯）之后'), '', '', {}),
        ('R000024', -2503, -2498, PR, 6, 'probably four years', '或为4年', SAME, '', '', {}),
        ('R000025', -2498, -2491, PR, 1, '7 years', '7年', ('first of Dynasty 5 (2450–2300)', '第五王朝（前2450—前2300年）首王'), '', '', {}),
        ('R000026', -2491, -2477, PR, 2, '13 years', '13年', SAME, '', '', {}),
        ('R000027', -2477, -2460, PR, 3, '8, 10, 11 or 20 years', '8、10、11或20年', SAME, '', '', {}),
        ('R000028', -2460, -2458, PR, 5, 'two years or less', '两年或更短', ('after Shepseskare', '列于谢普塞斯卡拉之后'),
         'The data follows Verner\'s order (Neferefre before Shepseskare)', '本数据从韦尔纳之序（奈费尔艾弗拉在谢普塞斯卡拉之前）', {}),
        ('R000029', -2458, -2458, DI, 4, 'a few months, c. 2458 (Verner)', '数月，约前2458年（韦尔纳）', ('before Neferefre', '列于奈费尔艾弗拉之前'),
         'Order disputed (Verner places him after Neferefre)', '次序有争议（韦尔纳置于奈费尔艾弗拉之后）', {}),
        ('R000030', -2458, -2422, PR, 6, 'c. 2458 – c. 2422', '约前2458—约前2422年', SAME, '', '', {}),
        ('R000031', -2422, -2414, PR, 7, '8 to 9 years', '8至9年', SAME, '', '', {}),
        ('R000032', -2414, -2375, PR, 8, 'at least 33, perhaps over 44 years', '至少33年，或逾44年', SAME, '', '', {}),
        ('R000033', -2375, -2345, PR, 9, 'c. 2375 – c. 2345', '约前2375—约前2345年', SAME, '', '', {}),
        ('R000034', -2345, -2333, PR, 1, 'c. 2345 – c. 2333', '约前2345—约前2333年', ('first of Dynasty 6 (2300–2181)', '第六王朝（前2300—前2181年）首王'), '', '', {}),
        ('R000035', -2333, -2331, PR, 2, '2 to 4 years', '2至4年', ('not listed', '未列'), 'Abydos list and the Royal Annals of South Saqqara', '见于阿拜多斯王表与南萨卡拉王室年鉴', {}),
        ('R000036', -2331, -2287, PR, 3, 'over 40 years', '逾40年', SAME, '', '', {}),
        ('R000037', -2287, -2278, PR, 4, '6–7 or 9–11 years', '6—7或9—11年', ('Merenre', '梅伦拉'), 'Named by his throne and personal names, as enwiki',
         '依英文维基以王名与本名并称', dict(name_en='Merenre Nemtyemsaf I', alt_name_en='Merenre I', alt_name_zh='梅伦拉一世')),
        ('R000038', -2278, -2184, PR, 5, '2284 – probably c. 2216 or 2184', '前2284—约前2216或前2184年', SAME, '', '', {}),
        ('R000039', -2184, -2184, PR, 6, 'about 1 year', '约1年', ('not listed', '未列'), 'Named by his throne and personal names, as enwiki',
         '依英文维基以王名与本名并称', dict(name_en='Merenre Nemtyemsaf II', alt_name_en='Merenre II', alt_name_zh='梅伦拉二世')),
        ('R000040', -2184, -2181, PR, 1, 'c. 2184–2181', '约前2184—前2181年', ('Netjerikare, first of Dynasty 8', '奈杰里卡拉，第八王朝首王'),
         'enwiki and UCL list him first of the Seventh–Eighth Dynasties; the Turin list (Ryholt) closes the Sixth Dynasty with him, the reading the span follows',
         '英文维基与UCL列其为第七—八王朝首王；都灵王表（赖霍尔特）以其为第六王朝末王，本时段从之', {})]:
    chk(OK, rid, s, e, cert, no, ien, izh, u, xen, xzh, **kw)

# --- the Seventh–Eighth Dynasties: 6 legacy rows, 10 added
assert len(d.rulers(D78)) == 6, len(d.rulers(D78))
chk(D78, 'R000073', -2181, -2179, PR, 2, 'probably short, c. 2181', '或甚短，约前2181年', ('second of Dynasty 8', '第八王朝第二位'))
chk(D78, 'R000074', -2179, -2178, PR, 3, 'unknown duration', '在位年数不详', SAME)
HI_EN, HI_ZH = 'the infoboxes date these kings on a higher scheme (c. 2198–2171); placed here in the list order between Neferkare II and Qakare Ibi', \
    '信息框以较高之年代体系定此数王（约前2198—前2171年）；此依列表次序置于奈费尔卡拉二世与卡卡拉·伊比之间'
for en, zh, y, no, att in [('Neferkare Neby', '奈费尔卡拉·内比', -2178, 4, True), ('Djedkare Shemai', '杰德卡拉·舍迈', -2177, 5, False),
                           ('Neferkare Khendu', '奈费尔卡拉·亨杜', -2177, 6, False), ('Merenhor', '梅伦霍尔', -2176, 7, False),
                           ('Neferkamin', '奈费尔卡敏', -2175, 8, True), ('Nikare', '尼卡拉', -2174, 9, True), ('Neferkare Tereru', '奈费尔卡拉·特雷鲁', -2173, 10, False),
                           ('Neferkahor', '奈费尔卡霍尔', -2172, 11, True), ('Neferkare Pepiseneb', '奈费尔卡拉·佩皮塞内布', -2171, 12, False),
                           ('Neferkamin Anu', '奈费尔卡敏·阿努', -2170, 13, False)]:
    a_en, a_zh = ('attested in contemporary records', '有同时代记录') if att else ('known from the Abydos list', '见于阿拜多斯王表')
    add(D78, en, zh, y, '', DI, no, '', '', SAME, f'{a_en}; {HI_EN}; {FL_EN}', f'{a_zh}；{HI_ZH}；{FL_ZH}')
chk(D78, 'R000075', -2170, -2167, PR, 14, 'about 2 years 1 month, c. 2170–2167', '约2年1个月，约前2170—前2167年', SAME, 'Pyramid at Saqqara', '萨卡拉之金字塔')
chk(D78, 'R000076', -2167, -2163, PR, 15, '4 years 2 months, c. 2167–2163', '4年2个月，约前2167—前2163年', ('Neferkawre Kha…', '奈费尔考拉·哈……'), 'Coptos decrees', '科普托斯敕令')
chk(D78, 'R000077', -2163, -2161, PR, 16, 'about 2 years, c. 2163–2161', '约2年，约前2163—前2161年', ('Neferkawhor Khuwihap', '奈费尔考霍尔·胡维哈普'), 'Coptos decrees', '科普托斯敕令')
chk(D78, 'R000078', -2161, -2160, PR, 17, 'about 1½ years, c. 2161–2160', '约1年半，约前2161—前2160年', ('last of Dynasty 8', '第八王朝末王'),
    'Neferirkare II; his nomen Pepi (III) found in 2014', '奈费尔伊尔卡拉二世；2014年发现其本名佩皮（三世）')

# --- the Ninth–Tenth Dynasties: 3 legacy rows, 5 added
assert len(d.rulers(D910)) == 3, len(d.rulers(D910))
chk(D910, 'R000079', -2160, -2130, DI, 1, 'c. 2160 – ?', '约前2160年—？', ('Meryibre Khety, near the end of the Ninth–Tenth Dynasty list', '美利伊布拉·赫提，列于第九—十王朝末段'),
    'Believed by some to be the founder (Manetho\'s Achthoes); position disputed', '或以为开国之君（曼涅托之阿赫托伊斯）；位置有争议')
for en, zh, y, no, ien, izh, u, xen, xzh in [
        ('Neferkare VII', '奈费尔卡拉七世', -2140, 3, 'c. 2140', '约前2140年', ('Neferkare, second', '奈费尔卡拉，第二位'), '', ''),
        ('Nebkaure Khety', '内布考拉·赫提', -2135, 4, 'between 2160 and 2130', '前2160至前2130年之间', ('Nebkawre Khety', '内布考拉·赫提'),
         'The king of the tale of the Eloquent Peasant', '《能言善辩的农夫》中之王'),
        ('Setut', '塞图特', -2130, 5, 'between 2160 and 2130', '前2160至前2130年之间', ('Senen…', '塞嫩……'), 'Alternatively Senen', '或作塞嫩'),
        ('Meryhathor', '美利哈托尔', -2125, None, 'c. 2130 – ?', '约前2130年—？', ('not listed', '未列'), 'A damaged graffito at Hatnub', '哈特努布之残损涂刻'),
        ('Neferkare VIII', '奈费尔卡拉八世', -2100, 16, 'between 2130 and 2040', '前2130至前2040年之间', ('not listed', '未列'),
         'Possibly named in the tomb of Ankhtifi', '或见于安赫提菲墓')]:
    add(D910, en, zh, y, '', DI, no, ien, izh, u, (xen + '; ' if xen else '') + FL_EN, (xzh + '；' if xzh else '') + FL_ZH)
chk(D910, 'R000080', -2130, -2100, DI, 17, 'about 50 years', '约50年', ('Wahkare Khety', '瓦赫卡拉·赫提'),
    'Possible author of the Teaching for King Merikare', '或为《给美利卡拉王的教谕》之作者')
chk(D910, 'R000081', -2100, -2050, PR, 18, '21st century BC', '前21世纪', ('last', '末位'), 'Main rival of the Theban kings', '底比斯诸王之主要对手')

# --- the Middle Kingdom with the Theban kingdom and the Thirteenth Dynasty: 52 legacy rows, 6 added
assert len(d.rulers(MK)) == 52, len(d.rulers(MK))
D11 = ('Dynasty 11 first part, southern Egypt only (2160–2025)', '第十一王朝前段，仅南埃及（前2160—前2025年）')
for rid, s, e, cert, no, ien, izh, u, xen, xzh, kw in [
        ('R000082', -2150, -2134, PR, 1, '"16 full years", c. 2125 ± 15', '“16整年”，约前2125±15年', ('not listed (Dynasty 11 begins with Intef I)', '未列（第十一王朝始于因特夫一世）'),
         'Tepia, the Theban nomarch given the royal title by his successors; moved from 2134–2118 to precede Intef I', '泰皮亚，底比斯诺姆长，其后继者追授王号；由前2134—前2118年移前以先于因特夫一世', {}),
        ('R000083', -2134, -2118, PR, 2, '2134–2118', '前2134—前2118年', ('Intef (I) Sehertawy', '因特夫（一世）塞赫尔塔维'),
         'Moved from 2118–2112 to the infobox dates; the years 2118–2112 are not covered', '由前2118—前2112年移至信息框年代；前2118—前2112年无人', {}),
        ('R000084', -2112, -2063, PR, 3, '49 years, 2112–2063', '49年，前2112—前2063年', ('Intef (II) Wahankh', '因特夫（二世）瓦汉赫'), '', '', {}),
        ('R000085', -2063, -2061, PR, 4, '8 years; 2069–2061 or 2063–2055', '8年；前2069—前2061或前2063—前2055年', ('Intef (III) Nakhtnebtepnefer', '因特夫（三世）纳赫特内布特普奈菲尔'), '', '', {}),
        ('R000091', -2060, -2009, PR, 5, 'South Egypt c. 2060; 51 years; reunification c. 2050 ± 15', '南埃及约前2060年起；51年；约前2050±15年统一',
         ('2046–1995', '前2046—前1995年'), '', '', {}),
        ('R000092', -2009, -1997, PR, 6, 'c. 2009 – c. 1997', '约前2009—约前1997年', ('1995–1983', '前1995—前1983年'), '', '', {}),
        ('R000093', -1997, -1991, PR, 7, 'c. 1997 – c. 1991', '约前1997—约前1991年', ('1983–1976', '前1983—前1976年'), '', '', {}),
        ('R000094', -1991, -1962, PR, 1, '29–30 years; c. 1991–1962', '29—30年；约前1991—前1962年', ('1976–1947', '前1976—前1947年'),
         'The vizier of Mentuhotep IV; founder of Itjtawy', '孟图霍特普四世之维齐尔；伊特塔维之建立者', {}),
        ('R000095', -1962, -1926, PR, 2, 'c. 1962–1926', '约前1962—前1926年', ('1956–1911/10', '前1956—前1911/10年'), 'Sole reign; co-regent of his father for ten years',
         '独立在位；先与其父共治十年', {}),
        ('R000096', -1926, -1895, PR, 3, 'c. 1926–1895', '约前1926—前1895年', ('1914–1879/76', '前1914—前1879/76年'), '', '', {}),
        ('R000097', -1895, -1878, PR, 4, 'about 16 years sole reign after 3 years\' co-regency', '共治3年后独立在位约16年', ('1882–1872', '前1882—前1872年'), '', '', {}),
        ('R000098', -1878, -1839, PR, 5, 'c. 1878 – c. 1839', '约前1878—约前1839年', ('1872–1853', '前1872—前1853年'), '', '', {}),
        ('R000099', -1839, -1814, PR, 6, 'at least 45 years, 19th–18th centuries', '至少45年，前19—前18世纪', ('1853–1806/05', '前1853—前1806/05年'),
         'Dated here from the end of the co-regency', '此自共治结束起算', {}),
        ('R000100', -1814, -1806, PR, 7, '9 years 3 months 27 days (proposals 1822–1764)', '9年3个月27日（诸说前1822—前1764年）', ('1807/06–1798/97', '前1807/06—前1798/97年'), '', '', {}),
        ('R000101', -1806, -1802, PR, 8, '3 years 10 months 24 days', '3年10个月24日', ('1798/97–1794/93', '前1798/97—前1794/93年'), '', '', {})]:
    chk(MK, rid, s, e, cert, no, ien, izh, u if u != SAME else D11, xen, xzh, **kw)
RY = ('Ryholt\'s list, same order', '赖霍尔特列表，同序')
for rid, s, e, cert, no, ien, izh, u, xen, xzh, kw in [
        ('R000102', -1802, -1800, PR, 1, '4 years, Ryholt 1803–1800', '4年，赖霍尔特前1803—前1800年', ('Sobkhotep I Sekhemrekhutawy, first (Ryholt)', '索贝克霍特普一世塞赫姆拉胡塔维，首位（赖霍尔特）'),
         'Renamed to the enwiki article name', '改用英文维基条目之名', dict(name_en='Sekhemre Khutawy Sobekhotep', name_zh='塞赫姆拉·胡塔维·索贝克霍特普', alt_name_en='Sobekhotep I', alt_name_zh='索贝克霍特普一世')),
        ('R000103', -1800, -1796, PR, 2, '1800–1796', '前1800—前1796年', ('Sonbef Sekhemkare', '松贝夫·塞赫姆卡拉'), '', '', {}),
        ('R000104', -1796, -1796, PR, 3, '1796', '前1796年', RY, '', '', {}),
        ('R000105', -1796, -1793, PR, 4, '1796–1793 (Ryholt)', '前1796—前1793年（赖霍尔特）', RY, '', '', {}),
        ('R000106', -1793, -1792, PR, 5, '1793–1791', '前1793—前1791年', RY, '', '', {}),
        ('R000107', -1792, -1790, PR, 6, 'Hotepibre, 1791–1788 (Ryholt)', '霍特普伊布拉，前1791—前1788年（赖霍尔特）', RY, '', '', {}),
        ('R000108', -1790, -1788, PR, 7, 'very short, c. 1788', '甚短，约前1788年', RY, '', '', {}),
        ('R000109', -1788, -1785, PR, 8, '1788–1785', '前1788—前1785年', RY, '', '', {}),
        ('R000110', -1785, -1783, PR, 9, '1785–1783 (Ryholt)', '前1785—前1783年（赖霍尔特）', RY, '', '', {}),
        ('R000111', -1783, -1781, PR, 10, '2 years, 1783–1781', '2年，前1783—前1781年', RY, '', '', {}),
        ('R000112', -1781, -1781, PR, 11, 'very short, c. 1781', '甚短，约前1781年', RY, '', '', {}),
        ('R000113', -1781, -1780, PR, 12, '7 months', '7个月', RY, '', '', {}),
        ('R000114', -1780, -1777, PR, 13, '3 to 4½ years', '3至4年半', RY, 'Khaankhre Sobekhotep', '哈安赫拉·索贝克霍特普', dict(alt_name_en='Khaankhre Sobekhotep', alt_name_zh='哈安赫拉·索贝克霍特普')),
        ('R000115', -1777, -1777, PR, 14, '4 months, 1777', '4个月，前1777年', RY, '', '', {}),
        ('R000116', -1777, -1775, PR, 15, '1777–1775 (Ryholt)', '前1777—前1775年（赖霍尔特）', RY, 'Hor Awibre', '霍尔·阿维布拉', {}),
        ('R000117', -1775, -1772, PR, 16, '1775–1772 (Ryholt)', '前1775—前1772年（赖霍尔特）', RY, 'Renamed with his Horus name, as enwiki', '依英文维基加其荷鲁斯名',
         dict(name_en='Sekhemrekhutawy Khabaw', name_zh='塞赫姆拉胡塔维·哈巴乌')),
        ('R000118', -1772, -1770, PR, 17, '1772–1770 (Ryholt)', '前1772—前1770年（赖霍尔特）', RY, '', '', {}),
        ('R000119', -1770, -1769, DI, 18, 'uncertain date', '年代不详', RY, 'Perhaps the same as Senebkay of Abydos', '或与阿拜多斯之塞内布卡伊为同一人', {}),
        ('R000120', -1769, -1767, PR, 20, '1 year attested, 1770–1765', '确证1年，前1770—前1765年', RY, '', '', {}),
        ('R000121', -1767, -1764, PR, 21, '2 years', '2年', ('Wegaf Khutawyre after Kay Amenemhat (Ryholt); first of the dynasty in the new arrangement', '韦伽夫·胡塔维拉，列于凯·阿蒙涅姆赫特之后（赖霍尔特）；新编排列为王朝首位'), '', '', {}),
        ('R000122', -1764, -1759, PR, 22, 'five years from 1764', '自前1764年起5年', RY, 'Start moved from 1767 to the infobox', '始年由前1767年移至信息框年代', {}),
        ('R000123', -1759, -1757, PR, 23, 'under 10 years, from 1759', '不足10年，自前1759年起', RY, '', '', {}),
        ('R000124', -1757, -1755, PR, 24, 'under 10 years, 1759–1749', '不足10年，前1759—前1749年间', RY, '', '', {}),
        ('R000125', -1755, -1755, PR, 25, 'probably under 5 years, ending 1749', '或不足5年，止于前1749年', RY, '', '', {}),
        ('R000126', -1755, -1751, PR, 26, '4 years 2 months', '4年2个月', RY, '', '', {}),
        ('R000127', -1751, -1740, PR, 27, '11 years 1–4 months', '11年1—4个月', RY, '', '', {}),
        ('R000128', -1740, -1739, PR, 28, 'under a year, co-regent with Neferhotep I', '不足1年，与奈费尔霍特普一世共治', RY, '', '', {}),
        ('R000129', -1739, -1730, PR, 29, '8–9 years', '8—9年', RY, '', '', {}),
        ('R000130', -1730, -1727, PR, 30, 'c. 3 years', '约3年', RY, 'Merhotepre Sobekhotep', '梅尔霍特普拉·索贝克霍特普', dict(alt_name_en='Merhotepre Sobekhotep', alt_name_zh='梅尔霍特普拉·索贝克霍特普')),
        ('R000131', -1720, -1716, PR, 31, '4 years 8 months, 1719–1715', '4年8个月，前1719—前1715年', RY, 'Khahotepre Sobekhotep', '哈霍特普拉·索贝克霍特普', dict(alt_name_en='Khahotepre Sobekhotep', alt_name_zh='哈霍特普拉·索贝克霍特普')),
        ('R000132', -1713, -1703, PR, 32, '10 years 8 months (Turin)', '10年8个月（都灵王表）', RY, '', '', {}),
        ('R000133', -1703, -1680, PR, 33, '23 years 8 months, 1701–1677', '23年8个月，前1701—前1677年', RY, '', '', {}),
        ('R000134', -1677, -1675, PR, 34, '2 years 3–4 months, 1677–1675', '2年3—4个月，前1677—前1675年', ('Ini Merhotepre, first of the kings attested only in Upper Egypt', '伊尼·梅尔霍特普拉，仅见于上埃及之诸王首位'), '', '', {}),
        ('R000135', -1675, -1672, PR, 35, '3 years, 1675–1672', '3年，前1675—前1672年', RY, '', '', {}),
        ('R000136', -1672, -1669, PR, 36, '3 years', '3年', RY, 'Perhaps the same as Neferhotep II (Mersekhemre), not entered separately', '或与奈费尔霍特普二世（梅尔塞赫姆拉）为同一人，不另录', {}),
        ('R000137', -1669, -1664, PR, 37, '5 years', '5年', RY, '', '', {}),
        ('R000138', -1664, -1662, PR, 38, 'about 2½ years (Ryholt)', '约2年半（赖霍尔特）', RY, '', '', {})]:
    chk(MK, rid, s, e, cert, no, ien, izh, u, xen, xzh, **kw)
for en, zh, y, no, ien, izh in [('Merkheperre', '梅尔赫佩拉', -1662, 39, 'between 1663 and 1649', '前1663至前1649年之间'),
                                ('Merkare', '梅尔卡拉', -1661, 40, 'between 1663 and 1649', '前1663至前1649年之间'),
                                ('Mershepsesre Ini II', '梅尔舍普塞斯拉·伊尼二世', -1660, 42, 'unknown length', '在位年数不详'),
                                ('Sewahenre Senebmiu', '塞瓦亨拉·塞内布米乌', -1659, 43, 'after 1660, possibly one year', '前1660年后，或1年'),
                                ('Sewadjare Mentuhotep', '塞瓦杰拉·门图霍特普', -1655, 44, 'very short, probably 1655', '甚短，或为前1655年'),
                                ('Seheqenre Sankhptahi', '塞赫肯拉·桑赫普塔希', -1652, 45, 'unknown duration', '在位年数不详')]:
    add(MK, en, zh, y, '', DI, no, ien, izh, ('Ryholt\'s list (late Thirteenth Dynasty, position partly uncertain)', '赖霍尔特列表（第十三王朝后期，位置部分未定）'),
        'Thirteenth Dynasty kings attested in Upper Egypt before the fall of Memphis; ' + FL_EN, '孟菲斯陷落前见于上埃及之第十三王朝诸王；' + FL_ZH)

# --- the Fourteenth Dynasty: 19 legacy rows (founder now Nehesy)
assert len(d.rulers(D14)) == 19, len(d.rulers(D14))
CONT = ('Ryholt\'s list; one of the three kings "known from contemporary sources"', '赖霍尔特列表；三位“有同时代史料”之王之一')
for rid, s, e, no, ien, izh, u in [
        ('R000176', -1705, -1705, 2, 'months, c. 1705 (Turin: 0 years, x months, 3 days)', '数月，约前1705年（都灵王表：0年x月3日）', CONT),
        ('R000177', -1705, -1705, 3, 'Turin 3 […]', '都灵王表3[…]', RY), ('R000178', -1705, -1704, 4, '1 year 5 months 15 days', '1年5个月15日', RY),
        ('R000179', -1704, -1700, 5, '3–4 years, c. 1704–1699', '3—4年，约前1704—前1699年', RY), ('R000180', -1700, -1699, 6, '3–4 years, ending 1699', '3—4年，止于前1699年', CONT),
        ('R000181', -1699, -1698, 7, 'about 1 year, after 1699', '约1年，前1699年后', RY), ('R000182', -1698, -1694, 8, 'c. 1694–1693', '约前1694—前1693年', RY),
        ('R000183', -1694, -1693, 9, 'months', '数月', RY), ('R000184', -1690, -1689, 13, '[…] and 18 days', '[…]又18日', RY),
        ('R000185', -1689, -1688, 14, '[…] and 29 days', '[…]又29日', RY), ('R000186', -1688, -1687, 15, 'at least 5 months', '至少5个月', RY),
        ('R000187', -1685, -1684, 17, '2 months, between 1690 and 1649', '2个月，前1690至前1649年间', CONT), ('R000188', -1684, -1683, 18, '2 months 5 days', '2个月5日', RY),
        ('R000189', -1683, -1682, 19, '[…] and 19 days', '[…]又19日', RY), ('R000190', -1680, -1679, 22, '(1) year (?)', '（1）年（？）', RY),
        ('R000191', -1677, -1676, 25, 'lost', '佚', RY), ('R000192', -1676, -1675, 26, 'lost', '佚', RY),
        ('R000193', -1675, -1674, 27, 'lost (Hapu… Semenenre)', '佚（哈普……塞门恩拉）', RY), ('R000194', -1674, -1673, 28, 'lost (Nebnati Djedkare)', '佚（内布纳蒂·杰德卡拉）', RY)]:
    chk(D14, rid, s, e, PR, no, ien, izh, u, 'Order and reign lengths from the Turin list; years assigned in that order', '次序与在位年数据都灵王表；年代依此次序推定')

# --- the Abydos Dynasty: 3 legacy rows, 1 added
assert len(d.rulers(ABY)) == 3, len(d.rulers(ABY))
ABL = ('Ryholt\'s list, position within the Abydos Dynasty uncertain', '赖霍尔特列表，于阿拜多斯王朝内位置未定')
chk(ABY, 'R000195', -1650, -1634, DI, None, 'c. 1650/1600', '约前1650/1600年', ('Woser…re, first lines of the Turin group (Ryholt)', '沃塞尔……拉，都灵王表此组首行（赖霍尔特）'),
    'Tomb found at Abydos in 2014; possibly the same as Sebkay', '2014年于阿拜多斯发现其墓；或与塞布卡伊为同一人')
chk(ABY, 'R000196', -1634, -1617, DI, None, 'uncertain, 17th century', '不详，前17世纪', ABL, 'May belong to the late 16th or 13th Dynasty', '或属第十六或第十三王朝晚期')
chk(ABY, 'R000197', -1617, -1600, DI, None, 'uncertain, 17th century', '不详，前17世纪', ABL, 'May belong to the late 16th or 13th Dynasty', '或属第十六或第十三王朝晚期')
add(ABY, 'Snaaib', '斯奈伊布', -1605, '', DI, None, 'uncertain, 17th century', '不详，前17世纪', ABL, 'Known from a stela at Gebelein; may belong to the late '
    'Thirteenth Dynasty; ' + FL_EN, '见于盖伯伦之石碑；或属第十三王朝晚期；' + FL_ZH)

# --- the Fifteenth (Hyksos) Dynasty: 6 legacy rows, 1 deleted, 1 added
assert len(d.rulers(HYK)) == 6, len(d.rulers(HYK))
r_ = next(r for r in d.t['rulers'] if r['ruler_id'] == 'R000198')
assert r_['name_en'] == 'Salitis'
d.delete_ruler('R000198', reason='Salitis is Manetho\'s Greek name for the first Hyksos king, whom enwiki\'s list gives as Semqen (?) (R000199, now with Salitis '
               'as alternative name); Shaw gives "Salitis/Sekerher": one king entered twice', source=SRCW)
N_DEL += 1
HY = ('Ryholt\'s list (Samuqenu, \'Aper-\'Anati, Sakir-Har, Khayan, Apophis, Khamudi); the new arrangement lists Sakir-Har first',
      '赖霍尔特列表（萨穆肯努、阿佩尔—阿纳蒂、萨基尔—哈尔、赫扬、阿波菲斯、哈穆迪）；新编排以萨基尔—哈尔为首')
chk(HYK, 'R000199', -1650, -1630, DI, 1, 'between 1649 and 1621 (Ryholt)', '前1649至前1621年间（赖霍尔特）', HY, 'Manetho\'s Salitis; position and identity uncertain',
    '曼涅托之萨利提斯；位置与身份未定', alt_name_en='Salitis', alt_name_zh='萨利提斯')
chk(HYK, 'R000200', -1630, -1620, DI, 2, 'unknown duration', '在位年数不详', HY, 'Manetho\'s Beon (?); position uncertain', '曼涅托之贝翁（？）；位置未定',
    alt_name_en='Beon', alt_name_zh='贝翁')
add(HYK, 'Sakir-Har', '萨基尔—哈尔', -1620, -1610, DI, 3, 'c. 16th century', '约前16世纪', HY, 'Called heqa-khasut on a doorjamb from Avaris; position uncertain; dates '
    'placed in the list order', '阿瓦里斯门框铭文称其为“异邦之统治者”；位置未定；年代依列表次序推定')
chk(HYK, 'R000202', -1610, -1590, PR, 4, 'debated; second half of the 17th century; 10+ years (Turin)', '有争议；前17世纪后半；10年以上（都灵王表）', HY,
    'Order corrected: before Apepi (the legacy rows overlapped and reversed them)', '次序更正：在阿佩皮之前（旧数据重叠且颠倒）')
chk(HYK, 'R000201', -1590, -1555, PR, 5, '35–40 years, c. 1575–1540; year 33 attested', '35—40年，约前1575—前1540年；确证第33年', HY,
    'Renamed to the enwiki name; the Rhind papyrus was copied in his year 33', '改用英文维基之名；《莱因德纸草书》抄于其第33年', name_en='Apepi', name_zh='阿佩皮',
    alt_name_en='Apophis', alt_name_zh='阿波菲斯')
chk(HYK, 'R000203', -1555, -1550, PR, 6, '1541–1540 (Ryholt), 1534–1522 (Franke)', '前1541—前1540年（赖霍尔特）、前1534—前1522年（弗兰克）', HY,
    'Clipped to the conventional end of the span (c. 1550); defeated by Ahmose I', '按时段通行止年（约前1550年）截取；为雅赫摩斯一世所败')

# --- the Sixteenth Dynasty: 9 legacy rows, 5 added
assert len(d.rulers(D16)) == 9, len(d.rulers(D16))
for rid, s, e, no, ien, izh in [('R000232', -1649, -1645, 2, '3 years, c. 1650', '3年，约前1650年'), ('R000233', -1645, -1629, 3, '16 years?, 1645–1629', '16年？，前1645—前1629年'),
                                ('R000234', -1629, -1628, 4, '1 year, c. 1629–1628', '1年，约前1629—前1628年'), ('R000235', -1628, -1627, 5, '1 year, c. 1628–1627', '1年，约前1628—前1627年'),
                                ('R000236', -1627, -1601, 6, '26 years, 1627–1601', '26年，前1627—前1601年'), ('R000237', -1601, -1601, 7, 'c. 1600', '约前1600年'),
                                ('R000238', -1601, -1600, 8, 'c. 1600 or 1580', '约前1600或前1580年'), ('R000239', -1600, -1588, 9, '12 years, 1600–1588', '12年，前1600—前1588年'),
                                ('R000240', -1588, -1588, 10, 'lost', '佚')]:
    chk(D16, rid, s, e, PR, no, ien, izh, ('Ryholt\'s list, same order', '赖霍尔特列表，同序'))
UN16 = ('Ryholt\'s list, position within the Sixteenth Dynasty uncertain', '赖霍尔特列表，于第十六王朝内位置未定')
for en, zh, y, no, ien, izh in [('Dedumose I', '杜杜摩斯一世', -1588, None, '17th or 16th century', '前17或前16世纪'),
                                ('Dedumose II', '杜杜摩斯二世', -1586, None, 'between 1588 and 1582 (Ryholt)', '前1588至前1582年间（赖霍尔特）'),
                                ('Djedankhre Montemsaf', '杰丹赫拉·蒙特姆萨夫', -1585, None, 'uncertain, c. 1590', '不详，约前1590年'),
                                ('Merankhre Mentuhotep', '梅兰赫拉·门图霍特普', -1584, None, 'short, c. 1585', '甚短，约前1585年'),
                                ('Senusret IV', '辛努塞尔特四世', -1583, None, 'late 17th to early 16th century', '前17世纪末至前16世纪初')]:
    add(D16, en, zh, y, '', DI, no, ien, izh, UN16, 'enwiki lists him in the late Thirteenth Dynasty, Ryholt in the Sixteenth; ' + FL_EN,
        '英文维基列于第十三王朝后期，赖霍尔特列于第十六王朝；' + FL_ZH)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPAN = {p: (int(d.spans(p)[0]['start']), int(d.spans(p)[0]['end'])) for p in ALL}
GOV = ('Divine kingship: the king as the living Horus, ruling through a vizier, treasury and royal estates; no council or law limited him',
       '神圣王权：国王为在世之荷鲁斯，经维齐尔、府库与王家地产施政；无议会或法律限制其权')
GOV_R = ('Divine kingship over a reduced realm, the provinces under hereditary nomarchs', '领土缩减之神圣王权，各地由世袭诺姆长治理')
REL = ('The Egyptian gods of the king\'s cult (Horus, Ra, Osiris) and the local temples', '王室崇拜之埃及诸神（荷鲁斯、拉、奥西里斯）与各地神庙')
LAN = ('Egyptian, written in hieroglyphs and hieratic', '埃及语，以象形文字与僧侣体书写')
for pid_ in ALL:
    s, e = SPAN[pid_]
    A(pid_, 'government_type', 'gov.mon.absolute', '', s, e, *(GOV if pid_ in (ED, OK, MK, HYK) else GOV_R))
    if pid_ == HYK:
        A(pid_, 'language', 'lang.egyptian', 'official', s, e, 'Egyptian in the kings\' titularies, seals and scribal copies (the Rhind papyrus); the kings\' own '
          'West Semitic speech is known only from their names, so the legacy row "West Semitic, official" is replaced', '王衔、印章与书吏抄本（《莱因德纸草书》）用埃及语；'
          '诸王之西闪米特母语仅见于其名，故旧数据“西闪米特语，官方”一行予以替换', cert=PR)
    else:
        A(pid_, 'language', 'lang.egyptian', 'official', s, e, *LAN, cert=C)
    A(pid_, 'religion', 'rel.ancient_egyptian_religion', 'official', s, e, *REL, cert=C)
    if pid_ == HYK:
        A(pid_, 'ethnic_group', 'eth.hyksos', 'ruling', s, e, 'Kings with West Semitic names (Khyan, Yanassi, Sakir-Har) of Levantine origin', '具西闪米特语名（赫扬、雅纳西、萨基尔—哈尔）之黎凡特裔诸王')
        A(pid_, 'ethnic_group', 'eth.ancient_egyptian', 'predominant', s, e, 'The Egyptian population of Lower and Middle Egypt', '下埃及与中埃及之埃及居民', primary=F)
    elif pid_ == D14:
        A(pid_, 'ethnic_group', 'eth.semitic_peoples', 'ruling', s, e, 'Grouping kept: Ryholt reads the dynasty as of Canaanite descent (Nehesy\'s name means "the Nubian"); '
          'no narrower name is attested (§7a)', '保留族群总称：赖霍尔特以本王朝为迦南裔（内赫西之名意为“努比亚人”）；无更具体之名可考（§7a）', cert=DI)
        A(pid_, 'ethnic_group', 'eth.ancient_egyptian', 'predominant', s, e, 'The Egyptian and Asiatic population of the eastern Delta', '东三角洲之埃及与亚洲裔居民', primary=F, cert=DI)
    else:
        A(pid_, 'ethnic_group', 'eth.ancient_egyptian', 'ruling', s, e, 'Egyptian kings', '埃及本土诸王', cert=C)
CAP = [(ED, 'place.thinis', 'seat', -3170, -2686, 'Thinis near Abydos, the seat of the Thinite kings (site unlocated; the royal tombs at Abydos)', '阿拜多斯附近之提尼斯，提尼斯诸王驻地（遗址未定；王陵在阿拜多斯）', PR),
       (ED, 'place.memphis', 'secondary', -3100, -2686, 'Memphis, founded at the unification as the northern centre; tombs of the officials at Saqqara', '孟菲斯，统一时所建之北方中心；官员墓在萨卡拉', PR),
       (OK, 'place.memphis', 'seat', -2686, -2181, 'Memphis, with the pyramid fields from Abu Rawash to Dahshur', '孟菲斯，金字塔区自阿布拉瓦什至代赫舒尔', C),
       (D78, 'place.memphis', 'seat', -2181, -2160, 'Memphis (Qakare Ibi\'s pyramid at Saqqara)', '孟菲斯（卡卡拉·伊比之萨卡拉金字塔）', PR),
       (D910, 'place.heracleopolis_magna', 'seat', -2160, -2050, 'Herakleopolis Magna', '赫拉克利奥波利斯', C),
       (MK, 'place.thebes', 'seat', -2150, -1971, 'Thebes, the seat of the Eleventh Dynasty and of Amenemhat I\'s first years', '底比斯，第十一王朝与阿蒙涅姆赫特一世初年之驻地', C),
       (MK, 'place.itjtawy', 'seat', -1971, -1650, 'Itjtawy, founded by Amenemhat I about his twentieth year, the residence of the Twelfth and Thirteenth Dynasties', '伊特塔维，阿蒙涅姆赫特一世约于其第二十年所建，第十二与第十三王朝之居所', PR),
       (D14, 'place.avaris', 'seat', -1725, -1650, 'Avaris (Ryholt); Manetho places the dynasty at Xois', '阿瓦里斯（赖霍尔特）；曼涅托置之于克索伊斯', DI),
       (ABY, 'place.abydos', 'seat', -1650, -1600, 'Abydos, the site of the royal tombs', '阿拜多斯，王陵所在', PR),
       (HYK, 'place.avaris', 'seat', -1650, -1550, 'Avaris (Tell el-Dab\'a)', '阿瓦里斯（泰勒达巴阿）', C),
       (D16, 'place.thebes', 'seat', -1649, -1582, 'Thebes', '底比斯', C)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

d.delete_term('languages', 'lang.west_semitic', reason='unused after the Fifteenth Dynasty\'s language row was corrected to Egyptian (V12)', source=SRCW)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ED, 'historiographic', 'Dynasty 0', '零王朝', -3170, -3100, 'The Protodynastic kings of Naqada III before the unification', '统一前涅伽达三期之原王朝诸王'),
        (ED, 'historiographic', 'Thinite Period', '提尼斯时期', -3100, -2686, 'The First and Second Dynasties, from their seat at Thinis', '第一、第二王朝，因都提尼斯而名'),
        (OK, 'historiographic', 'Age of the Pyramids', '金字塔时代', -2686, -2181, 'The usual description of the Old Kingdom', '古王国之通称'),
        (D78, 'historiographic', 'Seventh–Eighth Dynasty of Egypt', '埃及第七—八王朝', -2181, -2160, 'Manetho\'s Seventh Dynasty is usually counted with the Eighth', '曼涅托之第七王朝通常与第八王朝合计'),
        (D910, 'historiographic', 'Herakleopolitan Period', '赫拉克利奥波利斯时期', -2160, -2050, 'The Ninth and Tenth Dynasties, from their seat', '第九、第十王朝，因其驻地而名'),
        (HYK, 'historiographic', 'Hyksos', '希克索斯', -1650, -1550, 'Egyptian heqau khasut, "rulers of foreign lands", the title of the Fifteenth Dynasty kings', '埃及语heqau khasut，“异邦之统治者”，第十五王朝诸王之称号')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def GA(name, yrs_, xen='', xzh=''):
    return (f'Cliopatria "{name}" {yrs_}' + (f'; {xen}' if xen else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{xzh}' if xzh else ''))
EGY = 93.3
BZ = ';'.join((SN, ZK))
BUTZ = ('Butzer\'s carrying-capacity estimate', '布策尔依承载力之估计')
MEAS = {}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS[ED] = [(10, -3150, 'estimate', W, DI, 'the Thinite realm from Abydos to the Nile valley north of it, before the unification; no Cliopatria layer', '统一前自阿拜多斯向北之提尼斯辖境；Cliopatria无图层',
             0.2, -3150, 'estimate', BZ, DI, 'a part of the Late Predynastic population of about 300,000 (Butzer, after Zakrzewski)', '晚前王朝约30万人口之一部分（布策尔，据扎克热夫斯基）'),
            (EGY, -3000, 'gis', CLIO, PR, *GA('Early Dynastic Period of Egypt', '−3000 to −2701', 'the valley, the Delta and the desert margins', '河谷、三角洲与沙漠边缘'),
             0.87, -3000, 'published', SN, PR, 'Butzer: about 870,000 at the unification', '布策尔：统一时约87万'),
            (EGY, -2700, 'gis', CLIO, PR, *GA('Early Dynastic Period of Egypt', '−2700 to −2501'),
             1.2, -2700, 'estimate', BZ, DI, 'between Butzer\'s 0.87 million at 3000 and 1.6 million at 2500', '介于布策尔前3000年之87万与前2500年之160万之间')]
MEAS[OK] = [(EGY, -2600, 'gis', CLIO, PR, *GA('Early Dynastic Period of Egypt', '−2700 to −2501', 'the layer carries this name to 2501 (date_check)', '图层以此名延至前2501年（date_check）'),
             1.6, -2500, 'published', BZ, PR, 'Butzer: about 1.6 million in the late Old Kingdom (2500 BC); Zakrzewski: 1.5 million', '布策尔：古王国后期（前2500年）约160万；扎克热夫斯基：150万'),
            (EGY, -2450, 'gis', CLIO, PR, *GA('Old Kingdom of Egypt', '−2500 to −2301'),
             1.6, -2450, 'published', BZ, PR, 'Butzer\'s figure for 2500 BC carried to the Fifth Dynasty', '布策尔前2500年之数延用于第五王朝'),
            (EGY, -2300, 'gis', CLIO, PR, *GA('Old Kingdom of Egypt', '−2300 to −2251'),
             1.6, -2300, 'estimate', BZ, DI, 'Butzer\'s 1.6 million, no decline yet recorded', '布策尔之160万，尚无衰减记载'),
            (EGY, -2250, 'gis', CLIO, PR, *GA('Old Kingdom of Egypt', '−2250 to −2201'),
             1.5, -2250, 'estimate', BZ, DI, 'a little below Butzer\'s 1.6 million, with the low floods at the end', '略低于布策尔之160万，末期尼罗河低水位')]
MEAS[D78] = [(74.5, -2170, 'gis', CLIO, DI, *GA('Lower Egypt', '−2200 to −2101', 'the northern realm of Memphis and later Herakleopolis; the Memphite kings\' real control was smaller', '孟菲斯及其后赫拉克利奥波利斯之北方辖境；孟菲斯诸王实控更小'),
              1.0, -2170, 'estimate', BZ, DI, 'the Lower and Middle Egyptian part of about 1.5 million', '约150万中下埃及之部分')]
MEAS[D910] = [(74.5, -2100, 'gis', CLIO, PR, *GA('Lower Egypt', '−2100 to −2001'),
               1.1, -2100, 'estimate', BZ, DI, 'Lower and Middle Egypt, the larger part of the country', '下埃及与中埃及，全国之大部')]
MEAS[MK] = [(19.7, -2100, 'gis', CLIO, PR, *GA('Upper Egypt', '−2100 to −2001'),
             0.5, -2100, 'estimate', BZ, DI, 'Upper Egypt from Elephantine to Abydos', '自象岛至阿拜多斯之上埃及'),
            (EGY, -2000, 'gis', CLIO, PR, *GA('Middle Kingdom of Egypt', '−2000 to −1801'),
             1.5, -2000, 'estimate', BZ, DI, 'the reunited country after the First Intermediate Period', '第一中间期后重新统一之全国'),
            (EGY, -1950, 'gis', CLIO, PR, *GA('Middle Kingdom of Egypt', '−2000 to −1801', 'Lower Nubia\'s fortresses not drawn', '未绘下努比亚要塞'),
             1.8, -1950, 'estimate', BZ, DI, 'between Butzer\'s 1.6 and 2 million', '介于布策尔之160万与200万之间'),
            (EGY, -1850, 'gis', CLIO, PR, *GA('Middle Kingdom of Egypt', '−2000 to −1801'),
             2.0, -1850, 'published', BZ, PR, 'Butzer: about 2 million in the Middle Kingdom (1800 BC)', '布策尔：中王国（前1800年）约200万'),
            (EGY, -1802, 'gis', CLIO, PR, *GA('Middle Kingdom of Egypt', '−2000 to −1801', 'the layers of −1800 to −1601 (433 thousand) draw the Western Desert and are not used', '前1800—前1601年图层（43.3万）计入西部沙漠，不用'),
             2.0, -1800, 'published', BZ, PR, 'Butzer: about 2 million (1800 BC)', '布策尔：约200万（前1800年）'),
            (60, -1700, 'estimate', W, DI, 'Upper and Middle Egypt without the eastern Delta; no usable Cliopatria layer', '不含东三角洲之上埃及与中埃及；Cliopatria无可用图层',
             1.5, -1700, 'estimate', BZ, DI, 'about three-quarters of Butzer\'s 2 million', '约布策尔200万之四分之三')]
MEAS[D14] = [(57.1, -1725, 'gis', CLIO, DI, *GA('Hyksos', '−1800 to −1701', 'the eastern Delta realm of Avaris before the Fifteenth Dynasty', '第十五王朝之前阿瓦里斯之东三角洲辖境'),
              0.5, -1700, 'estimate', BZ, DI, 'the eastern Delta', '东三角洲')]
MEAS[ABY] = [(5, -1630, 'estimate', W, DI, 'the Thinite nome around Abydos and perhaps its neighbours; no Cliopatria layer', '阿拜多斯周边之提尼斯诺姆，或及邻近诺姆；Cliopatria无图层',
              0.1, -1630, 'estimate', BZ, DI, 'one or two nomes of Upper Egypt', '上埃及一二诺姆')]
MEAS[HYK] = [(87.5, -1650, 'gis', CLIO, PR, *GA('Hyksos', '−1700 to −1601', 'Lower and Middle Egypt to Cusae; the −1600 to −1501 layer (134.2) adds the southern Levant, "Fifteenth Dynasty of Egypt" −1600 to −1501 has 34.5',
                                                  '下埃及与中埃及至库塞；前1600—前1501年图层（13.42万）计入南黎凡特，“Fifteenth Dynasty of Egypt”前1600—前1501年为3.45万'),
              1.2, -1600, 'estimate', BZ, DI, 'Lower and Middle Egypt, the larger part of the country', '下埃及与中埃及，全国之大部')]
MEAS[D16] = [(24.6, -1600, 'gis', CLIO, PR, *GA('Sixteenth Dynasty of Egypt', '−1600 to −1501'),
              0.4, -1600, 'estimate', BZ, DI, 'the Theban part of Upper Egypt', '上埃及之底比斯一带')]
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=CI, end_precision=CI, note_en=nen, note_zh=nzh,
                              source=SRCW, links=links, **kw))
ev('Unification of Upper and Lower Egypt', '上下埃及之统一', 'evt.unification', -3100, -3100, [(ED, 'party', PH_)],
   'Narmer of Thinis completed the conquest of the Delta and ruled the Two Lands (the Narmer Palette); Memphis was founded as the northern centre.',
   '提尼斯之纳尔迈完成对三角洲之征服而统两地（纳尔迈调色板）；建孟菲斯为北方中心。', place_id='place.thinis')
ev('Accession of Hotepsekhemwy', '赫特普塞赫姆威即位', 'evt.succession', -2890, -2890, [(ED, 'party', PH_)],
   'Hotepsekhemwy began the Second Dynasty, the first king buried at Saqqara.', '赫特普塞赫姆威开第二王朝，为首位葬于萨卡拉之王。')
ev('Accession of Djoser', '左塞尔即位', 'evt.succession', -2686, -2686, [(ED, 'affected', EN_), (OK, 'party', ST_)],
   'Djoser, probably Khasekhemwy\'s son by Nimaathap, began the Third Dynasty at Memphis and built the Step Pyramid.', '左塞尔，或为哈塞海姆威与尼玛阿哈普之子，开孟菲斯第三王朝，建阶梯金字塔。')
ev('Accession of Userkaf', '乌塞尔卡夫即位', 'evt.succession', -2498, -2498, [(OK, 'party', PH_)],
   'Userkaf began the Fifth Dynasty and built the first sun temple at Abusir.', '乌塞尔卡夫开第五王朝，于阿布西尔建首座太阳神庙。')
ev('Accession of Teti', '特提即位', 'evt.succession', -2345, -2345, [(OK, 'party', PH_)],
   'Teti, married to Unas\'s daughter Iput, began the Sixth Dynasty.', '特提，娶乌纳斯之女伊普特，开第六王朝。')
ev('Accession of Pepi II', '佩皮二世即位', 'evt.succession', -2278, -2278, [(OK, 'party', PH_)],
   'Pepi II succeeded as a child; his reign of over sixty years saw the rise of hereditary nomarchs.', '佩皮二世幼年即位；其六十余年在位期间世袭诺姆长兴起。')
ev('4.2-kiloyear event', '4.2千年事件', 'evt.natural_disaster', -2200, -2150, [(OK, 'affected', EN_), (D78, 'affected', ST_), (D910, 'affected', '')],
   'A severe drought with low Nile floods; the nomarchs\' tomb inscriptions record famine as the Old Kingdom broke up.', '严重干旱与尼罗河低水位；诺姆长墓铭记载古王国瓦解时之饥荒。',
   certainty=DI)
ev('Herakleopolitan seizure of the kingship', '赫拉克利奥波利斯夺取王位', 'evt.coup', -2160, -2160, [(D78, 'affected', EN_), (D910, 'party', ST_)],
   'The nomarchs of Herakleopolis took the kingship from the Memphite line (Manetho\'s Achthoes, "more terrible than his predecessors").',
   '赫拉克利奥波利斯之诺姆长自孟菲斯一系夺取王位（曼涅托之阿赫托伊斯，“较其前人更为暴虐”）。')
ev('Rise of the Theban kingdom', '底比斯王国之兴起', 'evt.revolt', -2150, -2150, [(MK, 'party', ST_), (D910, 'affected', '')],
   'The Theban rulers Mentuhotep I and Intef I took the royal title and held Upper Egypt against Herakleopolis.', '底比斯统治者孟图霍特普一世与因特夫一世称王，据上埃及与赫拉克利奥波利斯相抗。')
ev('Reunification of Egypt by Mentuhotep II', '孟图霍特普二世重新统一埃及', 'evt.unification', -2055, -2050, [(MK, 'party', PH_), (D910, 'affected', EN_)],
   'Mentuhotep II conquered Herakleopolis and reunited Egypt, beginning the Middle Kingdom.', '孟图霍特普二世攻取赫拉克利奥波利斯，重新统一埃及，中王国由此始。', place_id='place.heracleopolis_magna')
ev('Accession of Amenemhat I', '阿蒙涅姆赫特一世即位', 'evt.succession', -1991, -1991, [(MK, 'party', PH_)],
   'The vizier Amenemhat took the throne from Mentuhotep IV, began the Twelfth Dynasty and later moved the residence to Itjtawy.', '维齐尔阿蒙涅姆赫特自孟图霍特普四世取得王位，开第十二王朝，后迁居伊特塔维。')
ev('Reforms of Senusret III', '辛努塞尔特三世之改革', 'evt.reform', -1878, -1839, [(MK, 'party', PH_)],
   'Senusret III curbed the hereditary nomarchs, reorganised the administration and conquered Nubia to Semna.', '辛努塞尔特三世抑制世袭诺姆长，重整行政，并征服努比亚至塞姆纳。')
ev('Accession of Sekhemre Khutawy Sobekhotep', '塞赫姆拉·胡塔维·索贝克霍特普即位', 'evt.succession', -1802, -1802, [(MK, 'party', PH_)],
   'After Sobekneferu\'s death the Thirteenth Dynasty began at Itjtawy (Ryholt\'s Sobekhotep I).', '索贝克奈弗鲁卒后，第十三王朝于伊特塔维开始（赖霍尔特之索贝克霍特普一世）。')
ev('Secession of the Fourteenth Dynasty', '第十四王朝之分立', 'evt.revolt', -1725, -1725, [(MK, 'affected', PH_), (D14, 'party', ST_)],
   'Kings at Avaris in the eastern Delta broke away from the Thirteenth Dynasty.', '东三角洲阿瓦里斯之诸王脱离第十三王朝。', certainty=DI)
ev('Hyksos conquest of Memphis', '希克索斯攻取孟菲斯', 'evt.invasion', -1650, -1649, [(HYK, 'party', ST_), (MK, 'affected', EN_), (D14, 'affected', EN_),
                                                                                      (ABY, 'affected', ST_), (D16, 'affected', ST_)],
   'The Hyksos of the Fifteenth Dynasty took Avaris and Memphis; local kingdoms arose at Abydos and Thebes.', '第十五王朝之希克索斯攻取阿瓦里斯与孟菲斯；阿拜多斯与底比斯兴起地方王国。',
   place_id='place.memphis')
ev('Hyksos conquest of Thebes', '希克索斯攻取底比斯', 'evt.invasion', -1582, -1582, [(HYK, 'party', ''), (D16, 'affected', EN_)],
   'The Hyksos took Thebes and ended the Sixteenth Dynasty (Ryholt).', '希克索斯攻取底比斯，第十六王朝终（赖霍尔特）。', place_id='place.thebes', certainty=DI)
ev('Expulsion of the Hyksos', '驱逐希克索斯', 'evt.siege', -1550, -1550, [(HYK, 'affected', EN_), (NK, 'party', '')],
   'Ahmose I of Thebes took Avaris after a siege and drove the Hyksos from Egypt.', '底比斯之雅赫摩斯一世围攻并攻取阿瓦里斯，将希克索斯逐出埃及。', place_id='place.avaris')

# ------------------------------------------------------------------ 8. records (exclusions.csv): S284 C002 (D1 a)
X_NEW = d.add_exclusion(
    name_en='Naqada III centres of Nekhen and Naqada and the Lower Egyptian kings of the Palermo Stone (c. 3300–3100 BCE)',
    name_zh='涅伽达三期之涅亨与涅伽达中心及巴勒莫石碑所载下埃及诸王（约前3300—前3100年）', start=-3300, end=-3100, start_precision='century', end_precision='century',
    region_id='reg.north_africa', outcome='i4', related_polity_id=ED,
    reason_en='Tested under T-C1 (S284 C002): the literature names proto-kingdoms at Thinis, Nekhen (Hierakonpolis) and Naqada, but only Thinis has kings named in '
    'succession in contemporary marks (Iry-Hor, Ka: P00001 from c. 3170, D1 a). Nekhen and Naqada have monuments and elite tombs but no succession of named '
    'rulers (the Scorpion Macehead\'s king is placed with Thinis); the Lower Egyptian kings are names in the Fifth Dynasty annals of the Palermo Stone, a later '
    'record (T-C7) (S285)',
    reason_zh='依T-C1检验（S284 C002）：文献列提尼斯、涅亨（希拉孔波利斯）与涅伽达为原王国，然唯提尼斯有同时代标记所载相继之王（伊利—荷尔、卡：P00001自约前3170年，D1 a）。'
    '涅亨与涅伽达有纪念建筑与精英墓葬而无相继之具名统治者（蝎子王权标头之王归于提尼斯）；下埃及诸王仅为第五王朝巴勒莫石碑年鉴所载之名，属后世记载（T-C7）（S285）',
    source=SRCW)

# ------------------------------------------------------------------ 9. relations; administrations (W10): none — the land passes from polity to polity
for f_, t_, s_, nen, nzh in [(MK, HYK, -1650, 'The Hyksos took Memphis and Itjtawy', '希克索斯攻取孟菲斯与伊特塔维'),
                             (D14, HYK, -1650, 'The Hyksos took Avaris', '希克索斯攻取阿瓦里斯')]:
    d.add_relation(f_, t_, 'succeeded_by', start=s_, certainty=PR, source=SRCW, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags: none attested (§7c strict)
for pid_, name, rel_, q, nen, nzh in [
        (ED, 'Early Dynastic Period of Egypt', 'same', 'Q187979', 'Snapshots −3000 to −2501 (93.3 thousand km²); the data has c. 3170–2686 (date_check: the layer runs 185 years into the Old Kingdom)',
         '快照前3000—前2501年（9.33万平方公里）；本数据为约前3170—前2686年（date_check：图层延入古王国185年）'),
        (OK, 'Old Kingdom of Egypt', 'same', 'Q177819', 'Snapshots −2500 to −2201 (93.3 thousand km²); the data has c. 2686–2181 (date_check)',
         '快照前2500—前2201年（9.33万平方公里）；本数据为约前2686—前2181年（date_check）'),
        (D78, 'Lower Egypt', 'part', 'Q463871', 'Snapshot −2200 to −2101 (74.5 thousand km²), the northern realm shared with the Herakleopolitan kings',
         '快照前2200—前2101年（7.45万平方公里），与赫拉克利奥波利斯诸王共享之北方辖境'),
        (D910, 'Lower Egypt', 'part', 'Q463871', 'Snapshots −2200 to −2001 (74.5 thousand km²)', '快照前2200—前2001年（7.45万平方公里）'),
        (MK, 'Upper Egypt', 'part', 'Q203751', 'Snapshots −2200 to −2001 (19.7 thousand km²), the Theban kingdom', '快照前2200—前2001年（1.97万平方公里），即底比斯王国'),
        (MK, 'Middle Kingdom of Egypt', 'same', 'Q191324', 'Snapshots −2000 to −1601 (93.3, then 433.2 thousand km² with the Western Desert)', '快照前2000—前1601年（9.33万，其后计入西部沙漠为43.32万平方公里）'),
        (D14, 'Hyksos', 'part', 'Q192319', 'The −1800 to −1701 snapshot (57.1 thousand km²), the eastern Delta before the Fifteenth Dynasty', '前1800—前1701年快照（5.71万平方公里），第十五王朝之前之东三角洲'),
        (HYK, 'Hyksos', 'part', 'Q192319', 'Snapshots −1700 to −1501 (87.5 and 134.2 thousand km²)', '快照前1700—前1501年（8.75万与13.42万平方公里）'),
        (HYK, 'Fifteenth Dynasty of Egypt', 'same', 'Q728479', 'Snapshot −1600 to −1501 (34.5 thousand km²), smaller than the "Hyksos" layer of the same years',
         '快照前1600—前1501年（3.45万平方公里），小于同期“Hyksos”图层'),
        (D16, 'Sixteenth Dynasty of Egypt', 'same', 'Q737695', 'Snapshot −1600 to −1501 (24.6 thousand km²); the data ends c. 1582 (date_check)', '快照前1600—前1501年（2.46万平方公里）；本数据止于约前1582年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors kept: no. 14 Old Kingdom P00002-01 (A C A A A B) and no. 15 Seventh–Eighth Dynasty P00005-01 (D D C C D D); compared with S185 (Akkad, Ur III).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ET = g('C', 'Standard Egyptian techniques of the period.', '当时埃及通行技术。')
RT = {
  ED: [CC(L('an Upper Egyptian farming realm with long-distance trade.', '上埃及农业王国，兼营远程贸易。'), L('wars into the Delta.', '用兵三角洲。'),
          g('B', 'The earliest hieroglyphic writing: labels and serekhs at Abydos.', '最早之象形文字：阿拜多斯之标签与塞拉赫。'), ET,
          L('a king with officials and storehouses.', '有官员与仓储之王权。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Royal estates and storehouses redistributing the Nile surplus.', '王家地产与仓储再分配尼罗河剩余。'), g('C', 'Campaigns into Nubia and Sinai.', '远征努比亚与西奈。'),
          g('B', 'Royal annals, monumental tombs and the canon of Egyptian art.', '王室年鉴、纪念性陵墓与埃及艺术范式。'), g('B', 'Copper tools, mud-brick mastabas, early stone working.', '铜器、泥砖马斯塔巴与早期石作。'),
          g('B', 'A treasury and officials governing the united valley.', '府库与官员治理统一之河谷。'), g('C', 'Retainer sacrifice at the royal tombs.', '王陵殉葬。')),
       CC(g('B', 'Institutional growth despite scant evidence.', '证据虽少而制度发展。'), g('C', 'Civil strife at the end of the dynasty.', '王朝末期内乱。'),
          g('B', 'The Horus and Seth royal ideology developed.', '荷鲁斯与塞特王权观念之发展。'), g('B', 'Stone building at Saqqara and Hierakonpolis.', '萨卡拉与希拉孔波利斯之石构建筑。'),
          g('C', 'The country divided, then reunited by Khasekhemwy.', '国家分裂，后由哈塞海姆威重新统一。'), L('ordinary for the period.', '同期一般水平。'))],
  OK: [CC(g('A', 'Nile surplus organised by the state fed the pyramid-building workforce.', '国家组织之尼罗河农业剩余供养金字塔工程劳力。'),
          g('C', 'Expeditions to Nubia and Sinai, but no sustained conquest.', '远征努比亚与西奈，但无持续征服。'),
          g('A', 'Hieroglyphic monumental culture and royal ideology shaped the region for millennia.', '象形文字纪念性文化与王权观念影响本区域数千年。'),
          g('A', 'The Giza pyramids put Egyptian stone engineering at the world frontier.', '吉萨金字塔代表当时世界最高之石构工程水平。'),
          g('A', 'Vizier, nomarchs and a regular cattle census administered the whole valley.', '维齐尔、诺姆长与定期牲畜普查治理全境。'),
          g('B', 'Granaries and organised labour in the core; little evidence beyond the elite.', '核心区有粮仓与组织化劳作；精英之外证据较少。')),
       CC(g('A', 'A rich state economy with trade to Punt and Byblos.', '富庶之国家经济，通商蓬特与比布鲁斯。'), g('C', 'Expeditions, no standing conquests.', '远征而无持续征服。'),
          g('A', 'Sun temples, tomb reliefs and the Pyramid Texts.', '太阳神庙、墓室浮雕与金字塔铭文。'), g('B', 'Smaller pyramids of lesser masonry.', '金字塔较小、石工较逊。'),
          g('A', 'A growing bureaucracy, reformed under Djedkare.', '官僚体系扩大，杰德卡拉时改革。'), g('B', 'Prosperous elite and organised labour.', '精英富庶，劳作有组织。')),
       CC(g('B', 'Still prosperous, more wealth held in the provinces.', '仍富庶，财富渐聚于各地。'), g('B', 'Weni\'s campaigns in Canaan and Nubian expeditions.', '韦尼征讨迦南与努比亚远征。'),
          g('B', 'Autobiographies of officials and the Pyramid Texts.', '官员自传与金字塔铭文。'), ET,
          g('B', 'Effective rule with rising provincial nomarchs.', '统治有效而地方诺姆长渐强。'), g('B', 'Ordinary prosperity for Egypt.', '埃及一般之富庶。')),
       CC(g('C', 'Declining royal revenue and low floods.', '王室收入下降，尼罗河低水位。'), g('C', 'Expeditions continued, then lapsed.', '远征延续而后中止。'),
          g('B', 'Harkhuf\'s and the nomarchs\' tomb inscriptions.', '哈尔胡夫与诺姆长墓铭。'), ET,
          g('C', 'Hereditary nomarchs eroded central power.', '世袭诺姆长削弱中央权力。'), g('C', 'Famine at the end of the period.', '期末饥荒。'))],
  D78: [CC(g('D', 'Central redistribution failed; famine texts describe breakdown.', '中央再分配体系崩溃；饥荒文献描述经济崩坏。'),
           g('D', 'Could not hold the provinces against nomarchs and incursions.', '无力控制地方诺姆长与外敌入侵。'),
           g('C', 'Continued the Egyptian literate tradition with little new output.', '延续埃及书面传统，少有新作。'),
           g('C', 'Still used the standard technology of Egypt in its time.', '仍使用当时埃及通行技术。'),
           g('D', 'Many short reigns at Memphis with authority in name only.', '孟菲斯诸王在位短暂，权威名存实亡。'),
           g('D', 'Famine and disorder recorded in nomarchs\' tomb inscriptions.', '诺姆长墓铭记载饥荒与动乱。'))],
  D910: [CC(g('C', 'Recovery in Middle Egypt after the famines.', '饥荒后中埃及之复苏。'), g('C', 'Long border war with Thebes.', '与底比斯长期边界战争。'),
            g('B', 'The Teaching for Merikare and the Eloquent Peasant.', '《给美利卡拉王的教谕》与《能言善辩的农夫》。'), ET,
            g('C', 'Kings relying on allied nomarchs.', '倚靠盟友诺姆长之王权。'), g('C', 'Local recovery, recurring famine.', '地方复苏，饥荒时现。'))],
  MK: [CC(g('C', 'A provincial economy of Upper Egypt.', '上埃及之地方经济。'), g('B', 'Won Upper Egypt and fought Herakleopolis for decades.', '取得上埃及并与赫拉克利奥波利斯交战数十年。'),
          g('C', 'Provincial art and stelae at Thebes.', '底比斯之地方艺术与石碑。'), ET, g('C', 'A nomarch house turned royal.', '诺姆长家族转为王室。'), g('C', 'Ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Recovery of the whole valley\'s economy.', '全河谷经济之恢复。'), g('B', 'Reunified Egypt by conquest; campaigns in Nubia.', '以征服重新统一埃及；用兵努比亚。'),
          g('B', 'The Deir el-Bahari temple of Mentuhotep II.', '孟图霍特普二世之代尔拜赫里神庙。'), ET, g('B', 'A restored central administration.', '恢复之中央行政。'), g('B', 'Order restored after the famines.', '饥荒后秩序恢复。')),
       CC(g('A', 'Prosperity, mining and trade from Nubia to Byblos.', '繁荣，自努比亚至比布鲁斯之采矿与贸易。'), g('B', 'Conquest of Lower Nubia and its fortresses.', '征服下努比亚并筑要塞。'),
          g('A', 'The classical age of Egyptian literature.', '埃及文学之古典时代。'), g('B', 'Pyramids, fortresses and irrigation works.', '金字塔、要塞与灌溉工程。'),
          g('A', 'Co-regencies and a strong bureaucracy from Itjtawy.', '共治制与自伊特塔维施政之强大官僚体系。'), g('B', 'Prosperity reaching the middle class of officials.', '繁荣及于中层官吏。')),
       CC(g('A', 'Faiyum reclamation and peak prosperity.', '法尤姆垦殖与繁荣之顶峰。'), g('B', 'Senusret III\'s Nubian conquest to Semna.', '辛努塞尔特三世征服努比亚至塞姆纳。'),
          g('A', 'Royal portraiture and the Hawara labyrinth.', '王家肖像与哈瓦拉迷宫。'), g('B', 'Large hydraulic works in the Faiyum.', '法尤姆之大型水利工程。'),
          g('A', 'Senusret III\'s reform curbed the nomarchs.', '辛努塞尔特三世之改革抑制诺姆长。'), g('B', 'Prosperity under a strong state.', '强大国家下之繁荣。')),
       CC(g('B', 'A stable economy under the viziers.', '维齐尔治下经济稳定。'), g('C', 'Held Lower Nubia; no new conquests.', '据下努比亚；无新征服。'),
          g('B', 'Continued Middle Kingdom culture.', '延续中王国文化。'), ET, g('B', 'Many short reigns, but a stable administration.', '在位多短而行政稳定。'), g('B', 'Ordinary prosperity for Egypt.', '埃及一般之富庶。')),
       CC(g('C', 'A shrinking realm without the Delta trade.', '失三角洲贸易之缩小国土。'), g('C', 'Lost Lower Nubia to Kerma.', '下努比亚为凯尔迈所夺。'),
          g('C', 'Ordinary output.', '文化产出一般。'), ET, g('C', 'Short reigns and a weakening state.', '在位短暂，国家渐弱。'), g('C', 'Ordinary for the period.', '同期一般水平。'))],
  D14: [CC(L('Delta trade with the Levant at Avaris.', '阿瓦里斯与黎凡特之三角洲贸易。'), L('no recorded wars.', '无战事记载。'), L('few monuments.', '纪念物甚少。'), ET,
           g('D', 'About fifty very short reigns in the Turin list.', '都灵王表载约五十位甚短之在位。'), g('D', 'Famine and possibly plague at Avaris (Ryholt).', '阿瓦里斯之饥荒或疫病（赖霍尔特）。'))],
  ABY: [CC(L('a local economy around Abydos.', '阿拜多斯周边之地方经济。'), L('no recorded wars.', '无战事记载。'), L('modest tombs reusing older stone.', '重用旧石材之简朴墓葬。'), ET,
           L('a local royal line.', '地方王系。'), L('ordinary for the period.', '同期一般水平。'))],
  HYK: [CC(g('B', 'Avaris a great Delta port trading with the Levant, Cyprus and Crete.', '阿瓦里斯为三角洲大港，通商黎凡特、塞浦路斯与克里特。'),
           g('B', 'Conquered Memphis and Thebes; horse and chariot.', '攻取孟菲斯与底比斯；马与战车。'),
           g('B', 'The Rhind papyrus copied; Khyan\'s objects from Knossos to Hattusa.', '《莱因德纸草书》之抄写；赫扬之物远至克诺索斯与哈图沙。'),
           g('B', 'Brought the chariot and composite bow to Egypt.', '将战车与复合弓引入埃及。'), g('C', 'Egyptian scribes under foreign kings; vassals in the south.', '外族君主任用埃及书吏；南方有附庸。'),
           g('C', 'Ordinary for the period.', '同期一般水平。'))],
  D16: [CC(g('D', 'A poor Theban realm cut off from the north.', '与北方隔绝之贫困底比斯王国。'), g('C', 'Fought the Hyksos and was conquered.', '与希克索斯交战而终被征服。'),
           L('few monuments.', '纪念物甚少。'), ET, L('a Theban royal line.', '底比斯王系。'), g('D', 'Famine under Neferhotep III.', '奈费尔霍特普三世时之饥荒。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
for sid, want in (('P00002-01', ('A', 'C', 'A', 'A', 'A', 'B')), ('P00005-01', ('D', 'D', 'C', 'C', 'D', 'D'))):
    r_ = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    assert tuple(r_[k] for k in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')) == want, (sid, 'rubric anchor changed')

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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| record', X_NEW)
