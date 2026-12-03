"""S185 — S3-G06-B1: third-millennium Mesopotamia, Syria and Elam. PROPOSED 2026-11-17 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-17-S185-G06-B1.md. Template: changes/S183_G05_B7.py (ancient patterns from S152_G04_B1.py).
West Asia Rules R1–R8 a (standards v1.51; R1 a: Elam cut by §3.1/§3.3, the Awan kingdom c. 2350–2100 BCE).

Batch (S184 plan): Akkadian Empire (P00003), Gutian dynasty (P00004), Third Dynasty of Ur (P00008). Adds (S184 C003–C007,
C009, C010, C012, C014, C016): Kish, Uruk, First Dynasty of Ur, Lagash, Umma, Adab, Mari, Ebla, Urkesh, the Awan dynasty
(R1 a); the post-Akkadian restorations of Lagash, Mari and Uruk by switch D1. Tests: Uruk in the Late Uruk period (C001, D2),
Akshak (C011), Nagar (C013, D3), Lullubi and Simurrum (C015). Crosswalks: "Sumerian City-States", "Gutian Dynasty",
"Akkadian Empire", "Elam". No fetch lines from S184 (fetch_wikidata.py has not written since S183; no "not found" reported).
Administrations (W10): none (the land passes from city-state to city-state or empire, all polities in the data).

All dates on the middle chronology (Sargon 2334 BCE), as in the data, enwiki and the CDLI wiki.

Switches (recommendation first; see the report):
  D1 Post-Akkadian restorations (Lagash under Puzur-Mama to Nammahani c. 2200–2110, Mari under the shakkanakkus c. 2200–1900,
     Uruk under the Fourth and Fifth Dynasties c. 2153–2112): 'a' separate polities (§3.3: a restoration after more than 25
     years is a new polity unless a dependency gap kept self-government; under Akkad the cities were ruled by governors the
     kings appointed and moved, I1/V1, so no self-government bridges the gaps of 140, 90 and 160 years) | 'b' second spans of
     the Early Dynastic polities (one polity each with a gap).
  D2 Uruk in the Late Uruk period (S184 C001, tier C test): 'a' added (T-C1–T-C4 shown: the largest settlement of Lower
     Mesopotamia above towns and villages; the Eanna and Anu precincts; proto-cuneiform accounts, seals and bullae) | 'b'
     recorded non_polity (one centre among several in the Uruk culture; T-C1 not shown).
  D3 Nagar (S184 C013): 'a' recorded i4 (the Ebla texts name only one king, Mara-Il; the "En of Nagar" is otherwise unnamed,
     so the screen's test of two successive kings fails) | 'b' recorded defer (the Ebla archive describes a kingdom with 17
     dependent towns, treaties and a dynastic marriage: decide at the Stage 3 close).

Run from the repo root:  python changes/S185_G06_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3')
SW = {k: os.environ.get(f'S185_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S185')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
AKK, GUT, UR3 = 'P00003', 'P00004', 'P00008'
TAG = ('S3-G06-B1 (S185): ', 'S3-G06-B1（S185）：')
CLIO = 'cliopatria'
CDR, CDE, CDU, BUC, URJ = 'cdli_rulers', 'cdli_ed_rulers', 'cdli_uruk', 'buccellati_urkesh', 'ur2014_cities'
WHE = 'worldhistory_elam'
MC = ('Middle chronology. ', '中年代学。')

# ------------------------------------------------------------------ sources
for args in [
        (CDR, 'CDLI wiki, "Rulers of Mesopotamia" (Cuneiform Digital Library Initiative; tables by period, conventional middle chronology)', 'https://cdli.ox.ac.uk/wiki/rulers_of_mesopotamia', DATE,
         'Read (built-in browser): Kiš — Enmebaraggesi, Uhub (c. 2570), Mesalim (c. 2550), Enbi-Ištar (c. 2430), Ur-Zababa (c. 2340); Uruk — Enšakušanna (c. 2430–2400), Lugalkinišedudu (c. 2400), Lugaltarsi, Lugalzagesi (c. 2340–2316); Ur — Meskalamdug, Akalamdug (c. 2600), Mesannepada, Aannepada, Meskiʾagnunna (c. 2485–2450), Elulu (c. 2445); Lagaš — En-hegal (c. 2570), Lugalšagengur, Ur-Nanše (c. 2520), Eannatum (c. 2450), Enmetena (c. 2420), Urukagina (c. 2350); the Mari kings Ikun-Šamaš to Hidaʾar and the Ebla kings to Išʾar-Damu; Akkad — Sargon 2334–2279, Rimuš 2278–2270, Man-ištušu 2269–2255, Narâm-Sîn 2254–2218, Šar-kali-šarri 2217–2193, Šu-turul 2168–2154; the Gutian dynasty (21 kings, Tirigan); Uruk IV — Ur-nigina 2153–2147, Ur-gigira 2146–2141; Uruk V — Utu-hegal 2123–2113; Ur III — Ur-Nammu 2112–2095, Šulgi 2094–2047, Amar-Sîn 2046–2038, Šu-Sîn 2037–2029, Ibbi-Sîn 2028–2004; Lagaš II — Ur-Baʾu (c. 2150), Gudea (c. 2120), Nam(a)hani (c. 2100); the šakkanakkus of Mari Šu-Dagan to Hitlal-Erra.'),
        (CDE, 'CDLI wiki, "Early Dynastic Rulers of Babylonia" and "Early Dynastic IIIb"', 'https://cdli.ox.ac.uk/wiki/early_dynastic_rulers_of_babylonia', DATE,
         'Read (built-in browser): the rulers of Adab known from the King List and their own inscriptions, order unknown (Nin-KISAL-si, Me-ba-LAK551, Bara-heNIdu, Lugalda-lu, LUM-ma, MUG-si, E.IGI.NIM-pa\'e, Lugal-Ane-mundu, Mes-kigala); the First Dynasty of Lagash with two ancestors of Ur-Nanshe (Enhegal, Lugalshagengur) to Urukagina; Ur-Nanshe\'s reign the start of a continuous documentary tradition; the Lagash–Umma border war over the Guedena.'),
        (CDU, 'CDLI wiki, "Uruk (modern Warka)" (after Englund 1998)', 'https://cdli.ox.ac.uk/wiki/uruk_mod._warka', DATE,
         'Read through a search extract: in the Uruk period (4000–3000 BC) the site was the largest in Mesopotamia; it grew to about 400 ha in the Early Dynastic period; the Eanna precinct of the Late Uruk period.'),
        (URJ, 'J. Ur, "Households and the Emergence of Cities in Ancient Mesopotamia", Cambridge Archaeological Journal 24 (2014) (read through search extracts)', 'https://scholar.harvard.edu/sites/scholar.harvard.edu/files/jasonur/files/ur_2014_caj_households_and_the_emergence_of_cities.pdf', DATE,
         'Read through search extracts: the first cities emerged in Mesopotamia in the fourth millennium BC, the best known of which is Uruk (Warka); places like Uruk and Tell Brak exceeded one hundred hectares (citing Adams 1972, Finkbeiner 1991); the debate on social complexity (Algaze 2008, Pollock 1999).'),
        (BUC, 'G. Buccellati and M. Kelly-Buccellati, the Urkesh excavation reports (urkesh.org): "Urkesh. First Hurrian Capital" (1997), "The Seals of the King of Urkesh" (1996), "The Royal Palace and the Daughter of Naram-Sin" (2000), "Monumental Urban Complex" (2005) (read through search extracts)', 'https://urkesh.org/', DATE,
         'Read through search extracts: the seals of the reigning Hurrian dynasty — King Tupkish, Queen Uqnitum and courtiers — in the royal palace; the title endan, found nowhere else, known first from the Tish-atal inscriptions; Tupkish reigned at the height of the Akkadian dynasty, his strata dating to the early part of Naram-Sin\'s reign or slightly earlier; the seals of Naram-Sin\'s daughter Tar\'am-Agade in the palace.'),
        (WHE, 'World History Encyclopedia, "Elam" (after the Encyclopaedia Iranica) (read through a search extract; cited in S184)', 'https://www.worldhistory.org/elam/', DATE,
         'Read through a search extract: Old Elamite period c. 2700–1600 BCE (the Awan dynasty c. 2350–2150, then Shimashki, the Sukkalmah from c. 1970), Middle Elamite c. 1500–1100, Neo-Elamite c. 1100–539 BCE.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for tid, en, zh, nen, nzh in [
        ('title.ensi', 'Ensi', '恩西',
         'Sumerian ruler of a city-state ("lord", Akkadian iššiakkum), used by independent rulers (Lagash, Umma, Adab) and later by provincial governors; kept untranslated (A.4)',
         '苏美尔城邦统治者之称（“主”，阿卡德语iššiakkum），独立之拉格什、温马、阿达卜统治者多用之，后为行省总督之称；保留原称（A.4）'),
        ('title.endan', 'Endan', '恩丹',
         'Hurrian royal title of the rulers of Urkesh, written with the logogram LUGAL; kept untranslated (A.4)',
         '乌尔卡什统治者之胡里安王号，以LUGAL表意字书写；保留原称（A.4）'),
        ('title.shakkanakku', 'Shakkanakku', '沙卡纳库',
         '"Military governor": the title of Akkad\'s governors of Mari, kept by the independent dynasty that followed (some also styled themselves king); kept untranslated (A.4)',
         '“军事总督”：阿卡德驻马里总督之称，其后独立王朝沿用（部分兼称王）；保留原称（A.4）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='m', source=W, note_en=nen, note_zh=nzh)
d.add_term('languages', id='lang.elamite', en='Elamite', zh='埃兰语', note_en='Isolate; written in Linear Elamite and cuneiform', note_zh='孤立语言；以线形埃兰文与楔形文字书写',
           level='language', iso639_3='elx', glottocode='elam1244', wikidata='Q35470', source=W)
d.add_term('languages', id='lang.eblaite', en='Eblaite', zh='埃勃拉语', parent='lang.semitic', note_en='East Semitic language of the Ebla archive (c. 2400–2300 BCE)',
           note_zh='埃勃拉档案之东闪米特语（约前2400—前2300年）', level='language', iso639_3='xeb', glottocode='ebla1238', wikidata='Q35345', source=W)
d.add_term('religions', id='rel.elamite_religion', en='Elamite religion', zh='埃兰宗教', parent='rel.ancient_near_eastern',
           note_en='The cults of Inshushinak, Humban and Kiririsha', note_zh='因舒希纳克、洪班、基里里沙诸神之祭祀', level='tradition', source=W)
d.add_term('religions', id='rel.hurrian_religion', en='Hurrian religion', zh='胡里安宗教', parent='rel.ancient_near_eastern',
           note_en='The cults of Kumarbi, Teshub and Hebat', note_zh='库马尔比、特舒卜、赫帕特诸神之祭祀', level='tradition', wikidata='Q21086150', source=W)
d.add_term('ethnic_groups', id='eth.elamite', en='Elamite', zh='埃兰', note_en='The people of Elam (Susiana and the Zagros highlands); speakers of the Elamite isolate',
           note_zh='埃兰之民（苏萨平原与扎格罗斯高地）；操孤立之埃兰语', level='people', source=W)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.kish', 'Kish', '基什', 'Tell al-Uhaymir and Tell Ingharra', '乌海米尔丘与英加拉丘', 'IRQ', '32.54', '44.605', 'Q132272',
         'City-state of northern Babylonia whose king\'s title, "king of Kish", came to mean hegemony', '巴比伦尼亚北部城邦，其王号“基什之王”后成为霸权之称'),
        ('place.uruk', 'Uruk', '乌鲁克', 'Warka', '瓦尔卡', 'IRQ', '31.324', '45.637', 'Q168518',
         'The largest city of Lower Mesopotamia in the 4th and 3rd millennia BCE, with the Eanna and Anu precincts', '前4至前3千纪下美索不达米亚最大城市，有埃安纳与安努神域'),
        ('place.girsu', 'Girsu', '吉尔苏', 'Tello', '泰洛', 'IRQ', '31.562', '46.178', 'Q853946',
         'Seat of the rulers of the state of Lagash, with the temple of Ningirsu (Eninnu)', '拉格什国统治者驻地，有宁吉尔苏神庙（埃宁努）'),
        ('place.umma', 'Umma', '温马', 'Tell Jokha', '约卡丘', 'IRQ', '31.667', '45.888', 'Q740952',
         'City-state on the border canal with Lagash (the Guedena)', '与拉格什以边界运河（古埃丁纳）相邻之城邦'),
        ('place.mari', 'Mari', '马里', 'Tell Hariri', '哈里里丘', 'SYR', '34.549', '40.89', 'Q244762',
         'City on the middle Euphrates controlling the river route between Sumer and Syria', '幼发拉底河中游之城，控扼苏美尔与叙利亚间之河道'),
        ('place.ebla', 'Ebla', '埃勃拉', 'Tell Mardikh', '马尔迪赫丘', 'SYR', '35.798', '36.798', 'Q5743',
         'Capital of the kingdom of the Ebla archive in north-western Syria', '叙利亚西北埃勃拉档案所载王国之都'),
        ('place.urkesh', 'Urkesh', '乌尔卡什', 'Tell Mozan', '莫赞丘', 'SYR', '37.057', '40.997', 'Q1758030',
         'Hurrian city at the foot of the Tur Abdin, with the palace of Tupkish and the temple terrace', '图尔阿卜丁山麓之胡里安城市，有图普基什王宫与神庙台基'),
        ('place.susa', 'Susa', '苏萨', 'Shush', '舒什', 'IRN', '32.191', '48.258', 'Q180773',
         'The chief city of lowland Elam (Susiana)', '埃兰低地（苏西亚那）之首要城市'),
        ('place.awan', 'Awan', '阿万', 'Awan (proposed site near Godin Tepe and Khorramabad)', '阿万（拟定遗址）', 'IRN', '33.487', '48.354', 'Q96372858',
         'Seat of the Awan kings in the Zagros; the site is not identified with certainty (enwiki point)', '扎格罗斯山中阿万诸王驻地；遗址尚无确定比定（英文维基坐标）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
d.set_term('places', 'place.ur', lat='30.962', lon='46.105', wikidata='Q5699', source=W, reason='coordinates and QID from the English Wikipedia API (S185)')
d.set_term('places', 'place.adab', lat='31.947', lon='45.626', wikidata='Q346445', modern_en='Bismaya', modern_zh='比斯马亚', source=W, reason='coordinates and QID from the English Wikipedia API (S185)')
d.set_term('places', 'place.akkad', modern_en='Unlocated, in northern Babylonia', modern_zh='未定位，在巴比伦尼亚北部', note_en='The capital of Sargon and his successors; the site has not been found', note_zh='萨尔贡及其继承者之都；遗址未发现', source=W, reason='the city is unlocated: no coordinates (S185)')

# ------------------------------------------------------------------ 1. fields and names (existing polities)
d.set_polity(AKK, enwiki='Akkadian Empire', wikidata='Q4461035', present_day_codes='IRQ;SYR;IRN', source=W + ';' + CLIO)
d.set_polity(GUT, enwiki='Gutian rule in Mesopotamia', wikidata='Q1064034', source=W)
d.set_polity(UR3, enwiki='Third Dynasty of Ur', wikidata='Q723587', present_day_codes='IRQ;IRN', source=W)
for pid, typ, en, zh, nen, nzh in [
        (AKK, 'historiographic', 'Sargonic dynasty', '萨尔贡王朝', 'The dynasty of Sargon (the Sargonic or Old Akkadian period)', '萨尔贡之王朝（萨尔贡时期或古阿卡德时期）'),
        (UR3, 'historiographic', 'Neo-Sumerian Empire', '新苏美尔帝国', 'Common name of the Ur III state', '乌尔第三王朝国家之通称'),
        (UR3, 'historiographic', 'Ur III', '乌尔第三王朝', 'Short form used in Assyriology', '亚述学所用简称'),
        (GUT, 'historiographic', 'Gutian period', '库提时期', 'The period between the fall of Akkad and Ur III in Assyriological usage', '亚述学中阿卡德衰亡至乌尔第三王朝之间之时期')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. adds (S184 C003–C016; R1 a; D1, D2)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
T_C = ('Evidence tier C (I4 v1.24): ', '证据等级C（I4 v1.24）：')
CITY = ('A Sumerian city-state (I6 v1.33 Sumer row: no filter, each city tested on I1–I4): ', '苏美尔城邦（I6 v1.33苏美尔一行：无过滤，各城依I1—I4检验）：')
SKLN = ('The Sumerian King List\'s legendary reigns are not entered (S49 rule 3).', '《苏美尔王表》之传说王不录（S49第3条）。')

def SP(s, e, src, en, zh, cert='disputed', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def GAP(s, e, src, gen, gzh, en, zh):
    """D1 b: a later span after a dependency gap (§3.3a; the cities under Akkad's governors), note opening as V6 requires."""
    return SP(s, e, src, f'After a dependency gap ({gen}), restored as ' + en + ' ' + TAG[0] + 'D1 b: one polity with a dependency gap.',
              f'经依附中断（{gzh}）后，复兴为' + zh + TAG[1] + 'D1 b：一政权含依附中断。', tag=False)

# --- Kish (C003)
KISH = add('kish', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Kish', 'name_zh': '基什', 'enwiki': 'Kish (Sumer)', 'wikidata': 'Q132272',
                    'founder_en': 'Enmebaragesi', 'founder_zh': '恩美巴拉格西'},
           [SP(-2600, -2334, 'enwiki;' + CDR,
               'S184 C003. ' + CITY[0] + 'the kingdom of Kish in northern Babylonia. Starts c. 2600 BCE with Enmebaragesi, the first king of the King List attested in his own inscriptions (alabaster vase fragments "Mebarasi, king of Kish"); Mesilim (c. 2550) arbitrated the border of Lagash and Umma, and his title "king of Kish" became a claim to hegemony that later rulers of Lagash, Uruk and Akshak took. Ends c. 2334 BCE: Sargon, cup-bearer of Ur-Zababa, took the kingship and founded Akkad (King List; CDLI dates). Middle chronology; reigns before Enmebaragesi\'s are mythical. Traditional (nominal) start: c. 2900 BCE (the King List\'s first dynasty of Kish "after the flood", reigns of hundreds of years). ' + T_A[0] + 'the inscriptions of Enmebaragesi, Mesilim and Enbi-Ishtar in the first half of the span.',
               'S184 C003。' + CITY[1] + '巴比伦尼亚北部之基什王国。约前2600年为始，以恩美巴拉格西为首：王表中首位有自身铭文可证之王（雪花石膏瓶残片“基什之王美巴拉西”）；麦西里姆（约前2550年）裁定拉格什与温马之边界，其“基什之王”称号后成为霸权之称，拉格什、乌鲁克、阿克沙克诸王相继袭用。约前2334年止：乌尔-扎巴巴之持杯者萨尔贡夺取王权，建立阿卡德（王表；CDLI年代）。中年代学；恩美巴拉格西之前诸王皆属神话。传统（名义）起始：约前2900年（王表“洪水之后”之基什第一王朝，诸王在位动辄数百年）。' + T_A[1] + '恩美巴拉格西、麦西里姆与恩比-伊什塔尔之铭文均在前半期。')],
           [P(-2600, -2550, 'Enmebaragesi\'s kingdom', '恩美巴拉格西之王国',
              'From Enmebaragesi (c. 2600 BCE), who "made the land of Elam submit" in the King List, to the accession of Mesilim.',
              '自恩美巴拉格西（约前2600年）起，王表称其“使埃兰之地臣服”，至麦西里姆即位止。'),
            P(-2550, -2430, 'From Mesilim', '自麦西里姆起',
              'From Mesilim (c. 2550 BCE), who fixed the Lagash–Umma border and dedicated a mace head at Girsu, through Uhub\'s successors and the claims of Lagash and Akshak to the kingship of Kish.',
              '自麦西里姆（约前2550年）起：其划定拉格什—温马边界并于吉尔苏献祭权标头；继以乌胡卜之后诸王，拉格什与阿克沙克相继称“基什之王”。'),
            P(-2430, -2334, 'Enbi-Ishtar to Ur-Zababa', '恩比-伊什塔尔至乌尔-扎巴巴',
              'From Enbi-Ishtar (c. 2430 BCE), defeated by Enshakushanna of Uruk, to Ur-Zababa, whose cup-bearer Sargon took the kingship (c. 2334 BCE).',
              '自恩比-伊什塔尔（约前2430年，为乌鲁克之恩沙库珊纳所败）起，至乌尔-扎巴巴止，其持杯者萨尔贡夺取王权（约前2334年）。')],
           'enwiki;' + CDR, TAG[0] + 'S184 C003 added')

# --- Uruk, Early Dynastic (C009); D1 b adds the post-Akkadian span
URK_S1 = SP(-2430, -2316, 'enwiki;' + CDR,
            'S184 C009. ' + CITY[0] + 'the kingdom of Uruk from its first datable king. Starts c. 2430 BCE with Enshakushanna, "lord of Sumer and king of all the land", who sacked Kish; Lugal-kinishe-dudu (c. 2400) styled himself "king of Uruk and Ur" and made a brotherhood treaty with Enmetena of Lagash. Lugalzagesi, ensi of Umma, took Uruk (c. 2340), ruled Sumer from it as "king of the land" and destroyed Lagash; Sargon defeated and captured him (c. 2316 BCE), the end of the polity. Earlier names of Uruk (Lumma, Ursangpae) are attested only as contemporaries in other cities\' records. Traditional (nominal) start: c. 2900 BCE (the King List\'s First Dynasty of Uruk, Meshkiangasher, Enmerkar, Lugalbanda and Gilgamesh, with legendary reigns). ' + T_A[0] + 'royal inscriptions of Enshakushanna, Lugal-kinishe-dudu and Lugalzagesi.',
            'S184 C009。' + CITY[1] + '自首位有年代可考之王起之乌鲁克王国。约前2430年为始，以恩沙库珊纳为首，其称“苏美尔之主、全地之王”，洗劫基什；卢加尔-基尼舍-杜杜（约前2400年）称“乌鲁克与乌尔之王”，与拉格什之恩美铁那缔结兄弟盟约。温马恩西卢加尔扎克西取乌鲁克（约前2340年），以之为都号“全地之王”统治苏美尔，毁拉格什；萨尔贡败而擒之（约前2316年），政权终。乌鲁克更早之名（卢马、乌尔桑帕埃）仅见于他城记载之同时代人。传统（名义）起始：约前2900年（王表之乌鲁克第一王朝：美斯基昂加舍尔、恩美卡尔、卢加尔班达与吉尔伽美什，在位年数属传说）。' + T_A[1] + '恩沙库珊纳、卢加尔-基尼舍-杜杜与卢加尔扎克西之王室铭文。')
URK_P = [P(-2430, -2340, 'Enshakushanna and Lugal-kinishe-dudu', '恩沙库珊纳与卢加尔-基尼舍-杜杜',
           'From Enshakushanna (c. 2430 BCE), who claimed the lordship of Sumer, through Lugal-kinishe-dudu\'s union of Uruk and Ur (c. 2400) and his treaty with Lagash, to the conquest of Uruk by Lugalzagesi of Umma.',
           '自恩沙库珊纳（约前2430年）称苏美尔之主起，经卢加尔-基尼舍-杜杜合乌鲁克与乌尔（约前2400年）及与拉格什之盟约，至温马之卢加尔扎克西取乌鲁克止。'),
         P(-2340, -2316, 'Reign of Lugalzagesi', '卢加尔扎克西在位时期',
           'From Lugalzagesi\'s seizure of Uruk (c. 2340 BCE): king of the land over Uruk, Ur, Umma, Lagash, Larsa and Nippur, until Sargon defeated him (c. 2316 BCE).',
           '自卢加尔扎克西取乌鲁克（约前2340年）起：以“全地之王”统辖乌鲁克、乌尔、温马、拉格什、拉尔萨与尼普尔，至萨尔贡败之（约前2316年）止。')]
URK2_EN = ('the kingdom of Uruk after the fall of Akkad. Ur-nigin, perhaps formerly Akkad\'s governor, took the kingship of Uruk (2153 BCE) and was followed by his son Ur-gigir (2146–2141); the King List then has three kings known from it alone and puts the kingship in Gutium. Utu-hengal (2123–2113) took the title "king of the four quarters", defeated the Gutian king Tirigan and made Ur-Nammu governor of Ur, who succeeded him as king (2112 BCE), the end of the polity (CDLI dates).')
URK2_ZH = ('阿卡德衰亡后之乌鲁克王国。乌尔-尼金（或曾为阿卡德之总督）取乌鲁克王权（前2153年），其子乌尔-吉吉尔继之（前2146—前2141年）；王表其后列三王（仅见于王表），继以王权归于库提。乌图赫加尔（前2123—前2113年）号“四方之王”，败库提王提里甘，任乌尔-纳姆为乌尔总督，后者继其为王（前2112年），政权终（CDLI年代）。')
URK2_P = [P(-2153, -2123, 'Fourth Dynasty of Uruk', '乌鲁克第四王朝',
            'From Ur-nigin\'s kingship at Uruk after the fall of Akkad (2153 BCE), through his son Ur-gigir and the kings known from the King List alone, to the accession of Utu-hengal.',
            '自阿卡德衰亡后乌尔-尼金于乌鲁克称王（前2153年）起，经其子乌尔-吉吉尔及仅见于王表之诸王，至乌图赫加尔即位止。'),
          P(-2123, -2112, 'Reign of Utu-hengal', '乌图赫加尔在位时期',
            'From Utu-hengal\'s accession (2123 BCE): his war against the Gutian king Tirigan and his rule as king of the four quarters, until Ur-Nammu succeeded him (2112 BCE).',
            '自乌图赫加尔即位（前2123年）起：其与库提王提里甘之战及以“四方之王”统治，至乌尔-纳姆继位（前2112年）止。')]
if A1:
    URK = add('uruk', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Uruk', 'name_zh': '乌鲁克', 'qualifier_en': 'Early Dynastic', 'qualifier_zh': '早王朝',
                       'enwiki': 'Uruk', 'wikidata': 'Q168518', 'founder_en': 'Enshakushanna', 'founder_zh': '恩沙库珊纳'},
              [URK_S1], URK_P, 'enwiki;' + CDR, TAG[0] + 'S184 C009 added')
    URK2 = add('uruk2', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Uruk', 'name_zh': '乌鲁克', 'qualifier_en': 'Fourth and Fifth Dynasties', 'qualifier_zh': '第四、第五王朝',
                         'enwiki': 'Uruk', 'founder_en': 'Ur-nigin', 'founder_zh': '乌尔-尼金'},
               [SP(-2153, -2112, 'enwiki;' + CDR, 'S184 C009, second part (D1 a: a restoration after more than 25 years under Akkadian governors is a new polity, §3.3). ' + URK2_EN + ' ' + T_A[0] + 'the inscriptions of Ur-nigin, Ur-gigir and Utu-hengal.',
                   'S184 C009第二部分（D1 a：经阿卡德总督统治逾25年后之复兴为新政权，§3.3）。' + URK2_ZH + T_A[1] + '乌尔-尼金、乌尔-吉吉尔与乌图赫加尔之铭文。')],
               URK2_P, 'enwiki;' + CDR, TAG[0] + 'S184 C009 post-Akkadian kingdom added (D1 a)')
else:
    URK = add('uruk', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Uruk', 'name_zh': '乌鲁克', 'enwiki': 'Uruk', 'wikidata': 'Q168518',
                       'founder_en': 'Enshakushanna', 'founder_zh': '恩沙库珊纳'},
              [URK_S1, GAP(-2153, -2112, 'enwiki;' + CDR, '2316–2153: Uruk governed by Akkad\'s governors', '前2316—前2153年：乌鲁克由阿卡德总督治理', URK2_EN, URK2_ZH)],
              URK_P + URK2_P, 'enwiki;' + CDR, TAG[0] + 'S184 C009 added with its post-Akkadian span (D1 b)')
    URK2 = URK

# --- First Dynasty of Ur (C004)
UR1 = add('ur1', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'First Dynasty of Ur', 'name_zh': '乌尔第一王朝', 'enwiki': 'First Dynasty of Ur', 'wikidata': 'Q11942754',
                  'founder_en': 'Mesannepada', 'founder_zh': '美斯安尼帕达'},
          [SP(-2600, -2400, 'enwiki;' + CDR,
              'S184 C004. ' + CITY[0] + 'the kingdom of Ur. Starts c. 2600 BCE with the kings of the Royal Cemetery (Akalamdug and Meskalamdug, CDLI c. 2600), whose tombs and inscribed objects give the title "king of Ur"; Mesannepada, the King List\'s founder of the First Dynasty, styled himself king of Kish, and his son A\'annepada built the temple at Tell al-Ubaid. Ends c. 2400 BCE: Lugal-kinishe-dudu of Uruk ruled as "king of Uruk and Ur", after which Ur belonged to Uruk and then to Lugalzagesi and Akkad. The polity is named as in enwiki ("First Dynasty of Ur") beside the Third Dynasty already in the data. ' + T_A[0] + 'the Royal Cemetery inscriptions and Mesannepada\'s seal and inscriptions.',
              'S184 C004。' + CITY[1] + '乌尔王国。约前2600年为始，以王陵诸王（阿卡拉姆杜格与美斯卡拉姆杜格，CDLI约前2600年）为首，其墓葬与刻铭器物载“乌尔之王”之号；王表之第一王朝创立者美斯安尼帕达自称基什之王，其子阿安尼帕达建乌拜德丘神庙。约前2400年止：乌鲁克之卢加尔-基尼舍-杜杜称“乌鲁克与乌尔之王”，此后乌尔属乌鲁克，继属卢加尔扎克西与阿卡德。依英文维基名为“乌尔第一王朝”，与本数据已有之第三王朝并列。' + T_A[1] + '王陵铭文与美斯安尼帕达之印章及铭文。')],
          [P(-2600, -2500, 'Kings of the Royal Cemetery', '王陵诸王',
             'From the kings buried in the Royal Cemetery (c. 2600 BCE), Akalamdug and Meskalamdug with Queen Puabi, to the accession of Mesannepada.',
             '自葬于王陵之诸王（约前2600年）阿卡拉姆杜格、美斯卡拉姆杜格与王后普阿比起，至美斯安尼帕达即位止。'),
           P(-2500, -2400, 'Mesannepada\'s dynasty', '美斯安尼帕达之王朝',
             'From Mesannepada (c. 2500 BCE), who took the title king of Kish, through Meskiagnunna and Elulu, to the union of Ur with Uruk under Lugal-kinishe-dudu (c. 2400 BCE).',
             '自美斯安尼帕达（约前2500年）称基什之王起，经美斯基亚格努纳与埃卢卢，至乌尔并入卢加尔-基尼舍-杜杜之乌鲁克（约前2400年）止。')],
          'enwiki;' + CDR, TAG[0] + 'S184 C004 added')

# --- Lagash (C005); D1 a: two polities, D1 b: one with a gap
LAG1_EN = ('the state of Lagash (Girsu, Lagash and Nina) from its first known kings. Starts c. 2570 BCE with En-hegal, "king of Lagash", and Lugalshaengur, ensi under Mesilim of Kish; Ur-Nanshe (c. 2520) founded the dynasty whose inscriptions begin a continuous documentary record (CDLI). Eannatum (c. 2450) defeated Umma (the Stele of the Vultures) and briefly held Uruk, Ur and Kish; Enmetena (c. 2420) renewed the Umma border treaty; after the priest Enentarzi took power (c. 2400) Urukagina issued his reforms (c. 2350). Ends c. 2340 BCE when Lugalzagesi of Umma sacked Girsu; Lagash was thereafter ruled by his and Akkad\'s governors.')
LAG1_ZH = ('自首批已知诸王起之拉格什国（吉尔苏、拉格什与尼纳）。约前2570年为始，以“拉格什之王”恩-赫加尔及基什之麦西里姆治下之恩西卢加尔沙恩古尔为首；乌尔-南什（约前2520年）建立王朝，其铭文开连续文献记载之端（CDLI）。安纳吐姆（约前2450年）败温马（鹫碑），一度据有乌鲁克、乌尔与基什；恩美铁那（约前2420年）重订与温马之边界条约；祭司恩恩塔尔齐掌权（约前2400年）后，乌鲁卡基那颁布改革（约前2350年）。约前2340年止：温马之卢加尔扎克西洗劫吉尔苏，此后拉格什由其及阿卡德之总督治理。')
LAG2_EN = ('the state of Lagash after Akkad\'s decline. Puzur-Mama, ensi under Shar-kali-sharri, took the title "king of Lagash" (c. 2200 BCE), the first independent ruler after the Akkadian governors Ki-Ku-id, Engilsa, Ur-A and Lugal-ushumgal; Ur-Baba (c. 2164–2144) and his son-in-law Gudea (c. 2144–2124) built the Eninnu and traded with Magan, Meluhha and the cedar mountains while the Gutians held the north. Ends c. 2110 BCE when Ur-Nammu of Ur killed Nammahani and annexed Lagash as a province. The order of the kings between Puzur-Mama and Ur-Baba (Ur-Ningirsu I, Ur-Mama, Ur-Utu, Lu-Baba, Lugula, Kaku) is uncertain and they are not entered. Nominal start: c. 2260 BCE (Ki-Ku-id, first of the line, as Akkad\'s governor).')
LAG2_ZH = ('阿卡德衰落后之拉格什国。沙尔-卡利-沙利治下之恩西普祖尔-马马称“拉格什之王”（约前2200年），为继阿卡德总督基-库-伊德、恩吉尔萨、乌尔-阿与卢加尔-乌舒姆加尔之后首位独立统治者；乌尔-巴巴（约前2164—前2144年）及其婿古地亚（约前2144—前2124年）建埃宁努神庙，于库提人据北方时与马甘、麦路哈及雪松山通商。约前2110年止：乌尔之乌尔-纳姆杀纳姆马哈尼，并拉格什为行省。普祖尔-马马与乌尔-巴巴之间诸王（乌尔-宁吉尔苏一世、乌尔-马马、乌尔-乌图、卢-巴巴、卢古拉、卡库）次序不明，不录。名义起始：约前2260年（家族首位基-库-伊德，为阿卡德总督）。')
LAG1_P = [P(-2570, -2520, 'Before Ur-Nanshe', '乌尔-南什之前',
            'From En-hegal (c. 2570 BCE) and Lugalshaengur, ensi under Mesilim of Kish, to the accession of Ur-Nanshe.',
            '自恩-赫加尔（约前2570年）与基什之麦西里姆治下之恩西卢加尔沙恩古尔起，至乌尔-南什即位止。'),
          P(-2520, -2400, 'Dynasty of Ur-Nanshe', '乌尔-南什王朝',
            'From Ur-Nanshe (c. 2520 BCE): Eannatum\'s victory over Umma and the Stele of the Vultures, Enmetena\'s border treaty, to the seizure of power by the priest Enentarzi (c. 2400 BCE).',
            '自乌尔-南什（约前2520年）起：安纳吐姆胜温马与鹫碑，恩美铁那之边界条约，至祭司恩恩塔尔齐掌权（约前2400年）止。'),
          P(-2400, -2340, 'Enentarzi to Urukagina', '恩恩塔尔齐至乌鲁卡基那',
            'From Enentarzi (c. 2400 BCE) through Lugalanda and Urukagina\'s reforms (c. 2350) to the sack of Girsu by Lugalzagesi (c. 2340 BCE).',
            '自恩恩塔尔齐（约前2400年）起，经卢加尔安达与乌鲁卡基那之改革（约前2350年），至卢加尔扎克西洗劫吉尔苏（约前2340年）止。')]
LAG2_P = [P(-2200, -2144, 'Puzur-Mama to Ur-Baba', '普祖尔-马马至乌尔-巴巴',
            'From Puzur-Mama\'s royal title (c. 2200 BCE), as Akkad lost its provinces, through Ur-Baba\'s reign, to the accession of Gudea.',
            '自普祖尔-马马称王（约前2200年，时阿卡德失其诸省）起，经乌尔-巴巴在位，至古地亚即位止。'),
          P(-2144, -2110, 'Gudea and his successors', '古地亚及其继任者',
            'From Gudea\'s accession (c. 2144 BCE): the rebuilding of the Eninnu and the Gudea cylinders, his son Ur-Ningirsu II and the last rulers, until Ur-Nammu killed Nammahani (c. 2110 BCE).',
            '自古地亚即位（约前2144年）起：重建埃宁努神庙与古地亚圆筒铭文，其子乌尔-宁吉尔苏二世及末代诸统治者，至乌尔-纳姆杀纳姆马哈尼（约前2110年）止。')]
if A1:
    LAG = add('lagash', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'First Dynasty of Lagash', 'name_zh': '拉格什第一王朝', 'enwiki': 'Lagash', 'wikidata': 'Q207330',
                         'founder_en': 'Ur-Nanshe', 'founder_zh': '乌尔-南什'},
              [SP(-2570, -2340, 'enwiki;' + CDR + ';' + CDE, 'S184 C005 (D1 a). ' + CITY[0] + LAG1_EN + ' ' + T_A[0] + 'the inscriptions of En-hegal and the Ur-Nanshe dynasty and the Girsu temple archive.',
                  'S184 C005（D1 a）。' + CITY[1] + LAG1_ZH + T_A[1] + '恩-赫加尔与乌尔-南什王朝之铭文及吉尔苏神庙档案。')],
              LAG1_P, 'enwiki;' + CDR, TAG[0] + 'S184 C005 added (D1 a)')
    LAG2 = add('lagash2', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Second Dynasty of Lagash', 'name_zh': '拉格什第二王朝', 'enwiki': 'Lagash',
                           'founder_en': 'Puzur-Mama', 'founder_zh': '普祖尔-马马'},
               [SP(-2200, -2110, 'enwiki;' + CDR, 'S184 C005, second part (D1 a: a restoration after more than 25 years under Akkadian governors is a new polity, §3.3). ' + LAG2_EN + ' ' + T_A[0] + 'the inscriptions and statues of Puzur-Mama, Ur-Baba and Gudea.',
                   'S184 C005第二部分（D1 a：经阿卡德总督统治逾25年后之复兴为新政权，§3.3）。' + LAG2_ZH + T_A[1] + '普祖尔-马马、乌尔-巴巴与古地亚之铭文与雕像。')],
               LAG2_P, 'enwiki;' + CDR, TAG[0] + 'S184 C005 Second Dynasty added (D1 a)')
else:
    LAG = add('lagash', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Lagash', 'name_zh': '拉格什', 'enwiki': 'Lagash', 'wikidata': 'Q207330',
                         'founder_en': 'Ur-Nanshe', 'founder_zh': '乌尔-南什'},
              [SP(-2570, -2340, 'enwiki;' + CDR + ';' + CDE, 'S184 C005 (D1 b). ' + CITY[0] + LAG1_EN + ' ' + T_A[0] + 'the inscriptions of En-hegal and the Ur-Nanshe dynasty and the Girsu temple archive.',
                  'S184 C005（D1 b）。' + CITY[1] + LAG1_ZH + T_A[1] + '恩-赫加尔与乌尔-南什王朝之铭文及吉尔苏神庙档案。'),
               GAP(-2200, -2110, 'enwiki;' + CDR, '2340–2200: Lagash under the governors of Lugalzagesi and Akkad', '前2340—前2200年：拉格什由卢加尔扎克西与阿卡德之总督治理', LAG2_EN, LAG2_ZH)],
              LAG1_P + LAG2_P, 'enwiki;' + CDR, TAG[0] + 'S184 C005 added with its Second Dynasty span (D1 b)')
    LAG2 = LAG

# --- Umma (C010)
UMMA = add('umma', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Umma', 'name_zh': '温马', 'enwiki': 'Umma', 'wikidata': 'Q740952',
                    'founder_en': 'Pabilgagaltuku', 'founder_zh': '帕比尔加加尔图库'},
           [SP(-2500, -2340, 'enwiki;' + CDE,
               'S184 C010. ' + CITY[0] + 'the state of Umma (Gisha), Lagash\'s rival for the Guedena. Starts c. 2500 BCE with Pabilgagaltuku, ensi of Umma and opponent of Ur-Nanshe; Enakalle lost to Eannatum, Ur-Lumma to Enmetena, and Il (c. 2420) took the title king of Umma. Ends c. 2340 BCE when its ensi Lugalzagesi took Uruk and made it his capital: Umma was ruled from then on by his and Akkad\'s governors (Mese, Shurushken). The order of Me\'annedu, Ushurdu and Edin is uncertain and they are not entered. ' + T_A[0] + 'the inscriptions of Pabilgagaltuku, Enakalle and Il and the Lagash accounts of the border war.',
               'S184 C010。' + CITY[1] + '温马国（吉沙），与拉格什争夺古埃丁纳。约前2500年为始，以温马恩西、乌尔-南什之敌帕比尔加加尔图库为首；恩阿卡莱败于安纳吐姆，乌尔-卢马败于恩美铁那，伊勒（约前2420年）称温马之王。约前2340年止：其恩西卢加尔扎克西取乌鲁克并以之为都，此后温马由其及阿卡德之总督（梅塞、舒鲁什肯）治理。梅安内杜、乌舒尔杜与埃丁次序不明，不录。' + T_A[1] + '帕比尔加加尔图库、恩阿卡莱与伊勒之铭文及拉格什关于边界战争之记载。')],
           [P(-2500, -2420, 'Pabilgagaltuku to Ur-Lumma', '帕比尔加加尔图库至乌尔-卢马',
              'From Pabilgagaltuku (c. 2500 BCE) through the defeats of Enakalle by Eannatum and of Ur-Lumma by Enmetena, to the accession of Il.',
              '自帕比尔加加尔图库（约前2500年）起，经恩阿卡莱败于安纳吐姆、乌尔-卢马败于恩美铁那，至伊勒即位止。'),
            P(-2420, -2340, 'Il to Lugalzagesi', '伊勒至卢加尔扎克西',
              'From Il (c. 2420 BCE), who called himself king of Umma, through Gishakidu and Ukush, to Lugalzagesi\'s seizure of Uruk (c. 2340 BCE).',
              '自自称温马之王之伊勒（约前2420年）起，经吉沙基杜与乌库什，至卢加尔扎克西取乌鲁克（约前2340年）止。')],
           'enwiki;' + CDE, TAG[0] + 'S184 C010 added')

# --- Adab (C006)
ADAB = add('adab', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Adab', 'name_zh': '阿达卜', 'enwiki': 'Adab (city)', 'wikidata': 'Q346445',
                    'founder_en': '', 'founder_zh': ''},
           [SP(-2500, -2340, 'enwiki;' + CDE,
               'S184 C006. ' + CITY[0] + 'the city-state of Adab. Starts c. 2500 BCE with its first datable rulers, the ensi Nin-kisalsi and the king Lugal-dalu, both known from their own inscriptions; E-iginimpa\'e and Mug-si (c. 2400) followed. The CDLI wiki lists nine Early Dynastic rulers of Adab "whose chronological order is unknown"; Lugal-Anne-mundu, the King List\'s only king of Adab, credited with an empire of the four quarters, is known from late copies only. Ends c. 2340 BCE: Meskigal ruled Adab as a vassal of Lugalzagesi and then of Sargon and Rimush. ' + T_A[0] + 'the rulers\' own inscriptions from the excavations of 1903–1905 and later.',
               'S184 C006。' + CITY[1] + '阿达卜城邦。约前2500年为始，以首批有年代可考之统治者恩西宁-基萨尔西与国王卢加尔-达卢为首，二人皆有自身铭文；其后为埃-伊吉宁帕埃与穆格西（约前2400年）。CDLI维基列阿达卜早王朝统治者九人，“年代次序不明”；王表中阿达卜唯一之王卢加尔-安内-蒙杜，传有“四方”之帝国，仅见于晚期抄本。约前2340年止：梅斯基加尔以卢加尔扎克西、继以萨尔贡与里木什之附庸统治阿达卜。' + T_A[1] + '1903—1905年及其后发掘所得统治者自身铭文。')],
           [P(-2500, -2340, 'Early Dynastic Adab', '早王朝阿达卜',
              'Long phase: the whole span, with no datable turning point (the order of the rulers is unknown). From Nin-kisalsi and Lugal-dalu (c. 2500 BCE) to the submission of Meskigal to Lugalzagesi (c. 2340 BCE).',
              '长阶段：全段，无可考之转折点（诸统治者次序不明）。自宁-基萨尔西与卢加尔-达卢（约前2500年）起，至梅斯基加尔臣服卢加尔扎克西（约前2340年）止。')],
           'enwiki;' + CDE, TAG[0] + 'S184 C006 added')

# --- Mari (C007); D1 a: two polities
MARI1_EN = ('the second kingdom of Mari on the middle Euphrates (City II, rebuilt before 2500 BCE). Starts c. 2500 BCE with Ikun-Shamash and Iku-Shamagan, kings known from votive statues in the temples of Mari; Ansud (c. 2423) and his successors fought Ebla for the trade routes, Iblul-Il (c. 2380) took tribute from Ebla, and Enna-Dagan\'s letter to Ebla lists their victories. Ends c. 2290 BCE when Sargon of Akkad destroyed Mari (his year name "Year in which Mari was destroyed"), about a decade after Ebla\'s destruction under Hidar. The King List\'s "dynasty of Mari" (Anbu to Sharrum-iter) is not attested and is not entered.')
MARI1_ZH = ('幼发拉底河中游马里之第二王国（第二城，前2500年前重建）。约前2500年为始，以马里神庙还愿雕像所载之王伊昆-沙马什与伊库-沙马甘为首；安苏德（约前2423年）及其后诸王与埃勃拉争夺商路，伊布卢勒-伊勒（约前2380年）向埃勃拉索贡，恩纳-达干致埃勃拉之信历数其胜绩。约前2290年止：阿卡德之萨尔贡毁马里（其年名“毁马里之年”），在希达尔治下埃勃拉被毁约十年后。王表之“马里王朝”（安布至沙鲁姆-伊特尔）无证据，不录。')
MARI2_EN = ('Mari under the shakkanakku dynasty. Akkad rebuilt Mari and ruled it through "military governors" (shakkanakku), the first, Ididish, appointed c. 2266 BCE; the office became hereditary and Mari gained its independence as Akkad disintegrated under Shar-kali-sharri (enwiki), counted from Ishma-Dagan (c. 2200 BCE). Under Ur III Mari was nominally in Ur\'s hegemony (a Mari princess married a son of Ur-Nammu), without an Ur governor or tribute that would fail I5; Apil-kin, Puzur-Ishtar and their successors used the royal title. Ends c. 1900 BCE with the last attested shakkanakku; the lists have lacunae after Hanun-Dagan (c. 2008), and the Lim dynasty (c. 1830) is a separate polity (G06-B2). Nominal start: c. 2266 BCE (Ididish appointed governor by Akkad).')
MARI2_ZH = ('沙卡纳库王朝治下之马里。阿卡德重建马里，以“军事总督”（沙卡纳库）治之，首任伊迪迪什约前2266年受任；此职世袭，阿卡德于沙尔-卡利-沙利时瓦解，马里遂独立（英文维基），自伊什马-达干（约前2200年）起算。乌尔第三王朝时马里名义上在乌尔霸权之下（马里公主嫁乌尔-纳姆之子），然无乌尔总督或贡赋足以使之不符I5；阿皮尔-金、普祖尔-伊什塔尔及其后继者用王号。约前1900年止，以最后一位有证据之沙卡纳库为限；汉农-达干（约前2008年）之后王表多有缺漏，利姆王朝（约前1830年）为另一政权（G06-B2）。名义起始：约前2266年（伊迪迪什受阿卡德任命为总督）。')
MARI1_P = [P(-2500, -2423, 'Ikun-Shamash and Iku-Shamagan', '伊昆-沙马什与伊库-沙马甘',
             'From the rebuilding of Mari and its first known kings (c. 2500 BCE), Ikun-Shamash and Iku-Shamagan, to the accession of Ansud.',
             '自马里重建及其首批已知之王伊昆-沙马什与伊库-沙马甘（约前2500年）起，至安苏德即位止。'),
           P(-2423, -2290, 'From Ansud: the war with Ebla', '自安苏德起：与埃勃拉之战',
             'From Ansud (c. 2423 BCE): the Mari–Ebla war, Iblul-Il\'s tribute from Ebla, the battle near Terqa, until Sargon destroyed Mari (c. 2290 BCE).',
             '自安苏德（约前2423年）起：马里—埃勃拉战争，伊布卢勒-伊勒向埃勃拉索贡，泰尔卡附近之战，至萨尔贡毁马里（约前2290年）止。')]
MARI2_P = [P(-2200, -2127, 'Shakkanakkus after Akkad', '阿卡德之后之沙卡纳库',
             'From Ishma-Dagan (c. 2200 BCE), as Akkad disintegrated, through Nur-Mer, Ishtup-Ilum and Ishgum-Addu, to the accession of Apil-kin.',
             '自阿卡德瓦解时之伊什马-达干（约前2200年）起，经努尔-梅尔、伊什图普-伊卢姆与伊什古姆-阿杜，至阿皮尔-金即位止。'),
           P(-2127, -2004, 'Apil-kin\'s line beside Ur', '阿皮尔-金一系与乌尔并立',
             'From Apil-kin (c. 2127 BCE), who used the royal title, through Puzur-Ishtar and Hanun-Dagan, beside the hegemony of Ur, to the Elamite sack of Ur (2004 BCE).',
             '自用王号之阿皮尔-金（约前2127年）起，经普祖尔-伊什塔尔与汉农-达干，与乌尔霸权并立，至埃兰人洗劫乌尔（前2004年）止。'),
           P(-2004, -1900, 'The last shakkanakkus', '最后之沙卡纳库',
             'From the fall of Ur (2004 BCE): the last shakkanakkus known from seals (Isi-Dagan, Ennin-Dagan, Amer-Nunu, Tir-Dagan), until the record ends (c. 1900 BCE).',
             '自乌尔陷落（前2004年）起：仅见于印章之最后诸沙卡纳库（伊西-达干、恩宁-达干、阿梅尔-努努、提尔-达干），至记载中断（约前1900年）止。')]
if A1:
    MARI = add('mari', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Mari', 'name_zh': '马里', 'qualifier_en': 'Early Dynastic', 'qualifier_zh': '早王朝',
                        'enwiki': 'Mari, Syria', 'wikidata': 'Q244762', 'founder_en': 'Ikun-Shamash', 'founder_zh': '伊昆-沙马什'},
               [SP(-2500, -2290, 'enwiki;' + CDR, 'S184 C007 (D1 a). ' + MARI1_EN + ' ' + T_A[0] + 'the kings\' votive inscriptions at Mari and the Ebla archive.',
                   'S184 C007（D1 a）。' + MARI1_ZH + T_A[1] + '马里诸王之还愿铭文与埃勃拉档案。')],
               MARI1_P, 'enwiki;' + CDR, TAG[0] + 'S184 C007 added (D1 a)')
    MARI2 = add('mari2', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Shakkanakku dynasty of Mari', 'name_zh': '马里沙卡纳库王朝',
                          'enwiki': 'Shakkanakku', 'wikidata': 'Q15639328', 'founder_en': 'Ishma-Dagan', 'founder_zh': '伊什马-达干'},
                [SP(-2200, -1900, 'enwiki;' + CDR, 'S184 C007, second part (D1 a: a restoration after more than 25 years under governors appointed by Akkad is a new polity, §3.3). ' + MARI2_EN + ' ' + T_A[0] + 'the statues and inscriptions of Ishtup-Ilum, Iddi-ilum and Puzur-Ishtar and the Ur III texts.',
                    'S184 C007第二部分（D1 a：经阿卡德所任总督统治逾25年后之复兴为新政权，§3.3）。' + MARI2_ZH + T_A[1] + '伊什图普-伊卢姆、伊迪-伊卢姆与普祖尔-伊什塔尔之雕像与铭文及乌尔第三王朝文书。')],
                MARI2_P, 'enwiki;' + CDR, TAG[0] + 'S184 C007 shakkanakku dynasty added (D1 a)')
else:
    MARI = add('mari', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Mari', 'name_zh': '马里', 'qualifier_en': 'Early Dynastic and Shakkanakku', 'qualifier_zh': '早王朝与沙卡纳库',
                        'enwiki': 'Mari, Syria', 'wikidata': 'Q244762', 'founder_en': 'Ikun-Shamash', 'founder_zh': '伊昆-沙马什'},
               [SP(-2500, -2290, 'enwiki;' + CDR, 'S184 C007 (D1 b). ' + MARI1_EN + ' ' + T_A[0] + 'the kings\' votive inscriptions at Mari and the Ebla archive.',
                   'S184 C007（D1 b）。' + MARI1_ZH + T_A[1] + '马里诸王之还愿铭文与埃勃拉档案。'),
                GAP(-2200, -1900, 'enwiki;' + CDR, '2290–2200: Mari destroyed by Sargon and governed by Akkad\'s shakkanakkus', '前2290—前2200年：马里为萨尔贡所毁，由阿卡德之沙卡纳库治理', MARI2_EN, MARI2_ZH)],
               MARI1_P + MARI2_P, 'enwiki;' + CDR, TAG[0] + 'S184 C007 added with its shakkanakku span (D1 b)')
    MARI2 = MARI

# --- Ebla (C012)
EBLA = add('ebla', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Ebla', 'name_zh': '埃勃拉', 'enwiki': 'Ebla', 'wikidata': 'Q5743',
                    'founder_en': '', 'founder_zh': ''},
           [SP(-2400, -2300, 'enwiki;' + CDR,
               'S184 C012. The first kingdom of Ebla in north-western Syria, known from the palace archive of about 17,000 tablet fragments (c. 2400–2300 BCE). Starts c. 2400 BCE with Kun-Damu, the earliest king attested outside the offering lists (in Enna-Dagan\'s letter); Igrish-Halam paid tribute to Mari, Irkab-Damu (c. 2351–2340) and Isar-Damu (c. 2340–2305) with the viziers Ibrium and Ibbi-Sipish fought Mari, allied with Nagar and Kish, and won near Terqa. Ends c. 2300 BCE with the burning of the palace, attributed to Mari or to Sargon. The 26 earlier kings of the offering lists (from Sakume) are known only from those lists and are not entered; the Middle Bronze kingdom is tested in G06-B3. Traditional (nominal) start: c. 2700 BCE (the earlier kings of the offering lists). ' + T_A[0] + 'the Ebla archive, kept during the whole span.',
               'S184 C012。叙利亚西北埃勃拉第一王国，见于约一万七千片泥板残片之王宫档案（约前2400—前2300年）。约前2400年为始，以供奉表之外首位有证据之王库恩-达穆（见恩纳-达干之信）为首；伊格里什-哈拉姆向马里纳贡，伊尔卡布-达穆（约前2351—前2340年）与伊沙尔-达穆（约前2340—前2305年）偕宰相伊布里乌姆与伊比-西皮什与马里交战，联合纳加尔与基什，胜于泰尔卡附近。约前2300年止：王宫被焚，或归于马里，或归于萨尔贡。供奉表所列更早之二十六王（自萨库梅起）仅见于此表，不录；中青铜时代王国于G06-B3检验。传统（名义）起始：约前2700年（供奉表所列早期诸王）。' + T_A[1] + '埃勃拉档案，涵盖全期。')],
           [P(-2400, -2300, 'Kingdom of the Ebla archive', '埃勃拉档案时代之王国',
              'The whole polity: from Kun-Damu (c. 2400 BCE) through the reigns of the archive (Igrish-Halam, Irkab-Damu, Isar-Damu) and the war with Mari, to the burning of the palace (c. 2300 BCE).',
              '政权全期：自库恩-达穆（约前2400年）起，经档案所载诸王（伊格里什-哈拉姆、伊尔卡布-达穆、伊沙尔-达穆）与对马里之战，至王宫被焚（约前2300年）止。')],
           'enwiki;' + CDR, TAG[0] + 'S184 C012 added')

# --- Urkesh (C016)
URKS = add('urkesh', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Urkesh', 'name_zh': '乌尔卡什', 'enwiki': 'Urkesh', 'wikidata': 'Q1758030',
                      'founder_en': 'Tupkish', 'founder_zh': '图普基什'},
           [SP(-2250, -2000, 'enwiki;' + BUC,
               'S184 C016. The Hurrian kingdom of Urkesh (Tell Mozan), whose rulers bore the title endan, found nowhere else. Starts c. 2250 BCE with Tupkish, "endan of Urkesh" and "king of Urkesh and Nagar", whose palace and the seals of his queen Uqnitum date to the early reign of Naram-Sin (Buccellati); Naram-Sin\'s daughter Tar\'am-Agade lived in the palace, probably as queen, an alliance rather than rule by Akkad. Two unnamed successors occupied the palace. Ends c. 2000 BCE with Tish-atal, endan of Urkesh, whose foundation inscription (the Louvre lions) is the earliest text in Hurrian; his date is disputed. The span runs from the first to the last record of the third millennium (I4 v1.42 practice); Atal-shen\'s later "kingdom of Urkesh and Nawar" (c. 1800) and Urkesh as a vassal of Mari belong to the second-millennium system (I6 v1.51 row). ' + T_A[0] + 'the royal seals of Tupkish and Uqnitum in the first half of the span.',
               'S184 C016。乌尔卡什（莫赞丘）之胡里安王国，其统治者号“恩丹”，此号别处无见。约前2250年为始，以“乌尔卡什之恩丹”“乌尔卡什与纳加尔之王”图普基什为首，其王宫与王后乌克尼图姆之印章属纳拉姆辛在位早期（布切拉蒂）；纳拉姆辛之女塔拉姆-阿加德居此宫，或为王后，乃联姻而非阿卡德统治。其后两位佚名继承者沿用此宫。约前2000年止，以乌尔卡什之恩丹提什-阿塔尔为限，其奠基铭文（卢浮宫铜狮）为最早之胡里安语文献，年代有争议。年代自前三千纪之首条至末条记载（I4 v1.42之例）；阿塔尔-申晚期之“乌尔卡什与纳瓦尔王国”（约前1800年）及乌尔卡什为马里附庸之时属前二千纪体系（I6 v1.51一行）。' + T_A[1] + '前半期即有图普基什与乌克尼图姆之王室印章。')],
           [P(-2250, -2000, 'Kingdom of the endans', '恩丹之王国',
              'Long phase: the whole span, with no datable turning point between the two attested rulers. From Tupkish\'s palace (c. 2250 BCE) to Tish-atal\'s temple foundation (c. 2000 BCE).',
              '长阶段：全段，两位有证据之统治者之间无可考之转折点。自图普基什之王宫（约前2250年）起，至提什-阿塔尔奠基神庙（约前2000年）止。')],
           'enwiki;' + BUC, TAG[0] + 'S184 C016 added')

# --- Awan dynasty (C014; R1 a)
AWAN = add('awan', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Awan dynasty', 'name_zh': '阿万王朝', 'enwiki': 'Awan dynasty', 'wikidata': 'Q1077960',
                    'founder_en': 'Luh-ishan', 'founder_zh': '卢赫-伊尚'},
           [SP(-2350, -2100, 'enwiki;' + WHE,
               'S184 C014 (R1 a, standards v1.51: the Awan kingdom c. 2350–2100 BCE, to the Ur III conquest of Susa). The Elamite kingdom of Awan in the Zagros, with Susa from the reign of Puzur-Inshushinak. Starts c. 2350 BCE with the first contemporary record of its kings: Sargon defeated "Luh-ishan king of Elam, son of Hishiprashini" and took booty from Awan, and Rimush defeated Emahsini (c. 2270), after which lowland Elam round Susa was held by Akkad\'s governors (Eshpum, Epirmupi, Ili-ishmani) while the Awan kings kept the highlands; Naram-Sin made a treaty, the oldest document in Elamite, with a king of Awan (probably Hita). Puzur-Inshushinak, governor of Susa, made himself "mighty king of Elam" (c. 2125 BCE), took Anshan and raided Akkad and Eshnunna, writing in Linear Elamite. Ends c. 2100 BCE when Ur-Nammu of Ur defeated him and took Susa; the Shimashki kings followed (G06-B2). Traditional (nominal) start: c. 2500 BCE (Peli, the first of twelve kings on the Old Babylonian Awan king list from Susa). ' + T_A[0] + 'Sargon\'s and Rimush\'s inscriptions in the first half of the span.',
               'S184 C014（R1 a，标准v1.51：阿万王国约前2350—前2100年，至乌尔第三王朝征服苏萨止）。扎格罗斯山中之埃兰阿万王国，自普祖尔-因舒希纳克时兼有苏萨。约前2350年为始，以其诸王之首条同时代记载为据：萨尔贡败“埃兰之王卢赫-伊尚，希希普拉希尼之子”，自阿万掠得战利品；里木什败埃马赫西尼（约前2270年），此后苏萨一带之埃兰低地由阿卡德总督（埃什普姆、埃皮尔穆皮、伊利-伊什马尼）治理，阿万诸王仍保高地；纳拉姆辛与一位阿万王（或为希塔）立约，为最古之埃兰语文献。苏萨总督普祖尔-因舒希纳克自立为“埃兰之强王”（约前2125年），取安善，掠阿卡德与埃什努纳，以线形埃兰文书写。约前2100年止：乌尔之乌尔-纳姆败之并取苏萨；继之者为希马什基诸王（G06-B2）。传统（名义）起始：约前2500年（苏萨出土古巴比伦时期阿万王表十二王之首佩利）。' + T_A[1] + '前半期有萨尔贡与里木什之铭文。')],
           [P(-2350, -2270, 'Luh-ishan and Emahsini', '卢赫-伊尚与埃马赫西尼',
              'From the Awan kings named in Sargon\'s inscriptions (c. 2350 BCE) to Rimush\'s Elamite campaign (c. 2270 BCE).',
              '自萨尔贡铭文所载之阿万诸王（约前2350年）起，至里木什之埃兰战役（约前2270年）止。'),
            P(-2270, -2125, 'Awan beside Akkadian Susa', '阿卡德苏萨之侧之阿万',
              'From Rimush\'s Elamite campaign (c. 2270 BCE): the highland kingdom beside Akkad\'s governors at Susa, Naram-Sin\'s treaty with a king of Awan, to the accession of Puzur-Inshushinak.',
              '自里木什之埃兰战役（约前2270年）起：高地王国与阿卡德驻苏萨总督并立，纳拉姆辛与阿万王之条约，至普祖尔-因舒希纳克即位止。'),
            P(-2125, -2100, 'Reign of Puzur-Inshushinak', '普祖尔-因舒希纳克在位时期',
              'From Puzur-Inshushinak\'s kingship over Elam (c. 2125 BCE): the conquest of Anshan, the raids on Akkad and Eshnunna, Linear Elamite inscriptions, until Ur-Nammu took Susa (c. 2100 BCE).',
              '自普祖尔-因舒希纳克王埃兰（约前2125年）起：征服安善，掠阿卡德与埃什努纳，线形埃兰文铭文，至乌尔-纳姆取苏萨（约前2100年）止。')],
           'enwiki;' + WHE, TAG[0] + 'S184 C014 added (R1 a)')

# --- Uruk in the Late Uruk period (C001, tier C; D2)
LUR = None
if A2:
    LUR = add('late_uruk', {'evidence_tier': 'C', 'present_day_codes': 'IRQ', 'name_en': 'Uruk', 'name_zh': '乌鲁克', 'qualifier_en': 'Late Uruk period', 'qualifier_zh': '晚期乌鲁克时期',
                            'enwiki': 'Uruk period', 'wikidata': 'Q731494'},
              [SP(-3400, -3100, 'enwiki;' + CDU + ';' + URJ,
                  'S184 C001 (D2 a). The city-state of Uruk in the Late Uruk period (Eanna levels VI–IV), the centre of the "Uruk expansion" across Mesopotamia, Susiana, Syria and south-east Anatolia. Counted from the rise of the Late Uruk city (c. 3400 BCE) to the end of Eanna IV (c. 3100 BCE); the Jemdet Nasr period and the Early Dynastic city are not counted (the Early Dynastic kingdom starts with its first datable king, c. 2430 BCE). Named after the city (T-C2), the period\'s name is an alternative name. ' + T_C[0] + 'no readable contemporary record (the proto-cuneiform tablets are accounts and lexical lists that name no ruler; T-C7); hierarchy: the largest settlement of Lower Mesopotamia (100–250 ha; CDLI, Ur 2014) above towns and villages of the Warka survey; monuments: the Eanna precinct (the Limestone and Stone-Cone temples, the great courts) and the Anu ziggurat with the White Temple; administration: proto-cuneiform accounts, cylinder seals and sealed bullae with tokens, bevelled-rim ration bowls.',
                  'S184 C001（D2 a）。晚期乌鲁克时期（埃安纳第六至第四层）之乌鲁克城邦，“乌鲁克扩张”遍及美索不达米亚、苏西亚那、叙利亚与安纳托利亚东南之中心。自晚期乌鲁克城市兴起（约前3400年）起算，至埃安纳第四层结束（约前3100年）止；杰姆代特·奈斯尔时期与早王朝城市不计（早王朝王国自首位有年代可考之王起，约前2430年）。以城市命名（T-C2），时期名为别名。' + T_C[1] + '无可释读之同时代记载（原始楔形文字泥板为账目与词表，未载统治者之名；T-C7）；聚落层级：下美索不达米亚最大聚落（100至250公顷；CDLI，厄尔2014年），居瓦尔卡调查所见城镇与村落之上；纪念性建筑：埃安纳神域（石灰石神庙、石锥神庙与大庭院）及安努塔庙与白庙；中央管理：原始楔形文字账目、滚印与封泥球及筹码、斜沿配给碗。',
                  cert='disputed', sp='century', ep='century')],
              [P(-3400, -3100, 'The Late Uruk city', '晚期乌鲁克城市',
                 'Long phase: the whole polity (tier C). From the growth of the Late Uruk city (c. 3400 BCE): the Eanna precinct, the first proto-cuneiform tablets (Uruk IV) and the Uruk expansion, until the end of Eanna IV (c. 3100 BCE).',
                 '长阶段：政权全期（C级）。自晚期乌鲁克城市扩张（约前3400年）起：埃安纳神域，最早之原始楔形文字泥板（乌鲁克第四层）与乌鲁克扩张，至埃安纳第四层结束（约前3100年）止。')],
              'enwiki;' + CDU, TAG[0] + 'S184 C001 added as tier C (D2 a)')
    d.add_name(LUR, 'alternative', 'Uruk period', '乌鲁克时期', source=W, note_en='The archaeological period (T-C2)', note_zh='考古时期名（T-C2）')

NEW = [KISH, URK] + ([URK2] if A1 else []) + [UR1, LAG] + ([LAG2] if A1 else []) + [UMMA, ADAB, MARI] + ([MARI2] if A1 else []) + [EBLA, URKS, AWAN] + ([LUR] if A2 else [])
LEG = [AKK, GUT, UR3]
ALL = LEG + NEW
for pid, typ, en, zh, nen, nzh in [
        (KISH, 'historiographic', 'Kish civilisation', '基什文明', 'Gelb\'s name for the East Semitic culture of northern Babylonia, Mari and Ebla, of which Kish was the centre', '格尔布对以基什为中心之巴比伦尼亚北部、马里与埃勃拉东闪米特文化之称'),
        (URKS, 'alternative', 'Tell Mozan', '莫赞丘', 'The modern name of the site', '遗址今名'),
        (AWAN, 'historiographic', 'Old Elamite period (Awan)', '古埃兰时期（阿万）', 'The first part of the Old Elamite period', '古埃兰时期之第一段')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans of the existing polities (dates unchanged; notes in the standard form)
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)
SPN(AKK, 1, 'enwiki;' + CDR + ';' + CLIO,
    'the empire of Sargon and his successors, the first state to unite Sumer and Akkad with Elam and Upper Mesopotamia. Starts 2334 BCE: Sargon, cup-bearer of Ur-Zababa of Kish, made himself king, founded Akkad and defeated Lugalzagesi of Uruk and the Sumerian cities, then campaigned to Mari, Ebla and Elam; Naram-Sin (2254–2218) put down the Great Revolt, took the title "king of the four quarters" and was deified. After Shar-kali-sharri (2217–2193) the empire broke up ("Who was king? Who was not king?"), and Dudu and Shu-turul ruled only the region of Akkad. Ends 2154 BCE with Shu-turul (CDLI; enwiki 2334–2154). ' + MC[0] + T_A[0] + 'Sargon\'s and his successors\' royal inscriptions and year names.',
    '萨尔贡及其后继者之帝国，首个合苏美尔与阿卡德并兼有埃兰与上美索不达米亚之国家。前2334年为始：基什之乌尔-扎巴巴之持杯者萨尔贡自立为王，建阿卡德，败乌鲁克之卢加尔扎克西与苏美尔诸城，继而远征马里、埃勃拉与埃兰；纳拉姆辛（前2254—前2218年）平定大叛乱，号“四方之王”并自神化。沙尔-卡利-沙利（前2217—前2193年）之后帝国解体（“谁为王？谁非王？”），杜杜与舒-图鲁尔仅统阿卡德一地。前2154年止，以舒-图鲁尔为限（CDLI；英文维基前2334—前2154年）。' + MC[1] + T_A[1] + '萨尔贡及其后继者之王室铭文与年名。',
    start_precision='circa', end_precision='circa')
SPN(GUT, 1, 'enwiki;' + CDR,
    'the Gutian kings who ruled parts of Mesopotamia after Akkad. Starts c. 2220 BCE with Erridupizir, "king of Gutium and of the four quarters", known from his own inscriptions copied at Nippur, who fought Naram-Sin\'s successors from the Zagros; the King List\'s Gutian dynasty (twenty-one kings in about 91 years, Imta to Tirigan) took the kingship of the land after Akkad\'s fall, with Adab and Umma among the cities that dated by Gutian kings (Lugalannatum of Umma under Si\'um). Ends c. 2119 BCE when Utu-hengal of Uruk defeated Tirigan. The reigns are the King List\'s and certainty is disputed; enwiki also gives c. 2141–2050 BCE on the short chronology. ' + MC[0] + T_A[0] + 'Erridupizir\'s inscriptions and the year names and dedications of Lagash and Umma.',
    '阿卡德之后统治美索不达米亚部分地区之库提诸王。约前2220年为始，以“库提与四方之王”埃里杜皮齐尔为首，其铭文见于尼普尔抄本，自扎格罗斯山与纳拉姆辛之后继者交战；王表之库提王朝（约91年间二十一王，伊姆塔至提里甘）于阿卡德衰亡后取得“全地之王权”，阿达卜与温马等城以库提王纪年（温马之卢加尔安纳吐姆在锡乌姆治下）。约前2119年止：乌鲁克之乌图赫加尔败提里甘。在位年数取自王表，确定性有争议；英文维基另按短年代学作约前2141—前2050年。' + MC[1] + T_A[1] + '埃里杜皮齐尔之铭文及拉格什与温马之年名与献辞。',
    certainty='disputed', start_precision='circa', end_precision='circa')
SPN(UR3, 1, 'enwiki;' + CDR,
    'the Neo-Sumerian state of the Third Dynasty of Ur. Starts 2112 BCE: Ur-Nammu, Utu-hengal\'s governor of Ur, succeeded him as king of Sumer and Akkad, defeated Puzur-Inshushinak and killed Nammahani of Lagash; Shulgi (2094–2047) reorganised the state into provinces under appointed ensis with the bala tax and standard measures, and took the periphery from the Zagros to Susa. Ends 2004 BCE when the Elamites under the Shimashki king Kindattu sacked Ur and led Ibbi-Sin captive; Ishbi-Erra of Isin had held the north since 2017 (CDLI dates). ' + MC[0] + T_A[0] + 'royal inscriptions, year names and about 100,000 administrative tablets.',
    '乌尔第三王朝之新苏美尔国家。前2112年为始：乌图赫加尔之乌尔总督乌尔-纳姆继其为苏美尔与阿卡德之王，败普祖尔-因舒希纳克，杀拉格什之纳姆马哈尼；舒尔吉（前2094—前2047年）将国家改组为由委任恩西治理之诸省，行巴拉税制与标准度量衡，取自扎格罗斯至苏萨之边地。前2004年止：希马什基王金达图率埃兰人洗劫乌尔，掳伊比-辛；伊辛之伊什比-埃拉自前2017年起据北方（CDLI年代）。' + MC[1] + T_A[1] + '王室铭文、年名与约十万件行政泥板。',
    start_precision='circa', end_precision='circa')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(AKK, [P(-2334, -2255, 'Sargon and his sons', '萨尔贡及其子',
           'From Sargon\'s kingship (2334 BCE): the conquest of Sumer, the campaigns to Mari, Ebla and Elam, and the reigns of Rimush and Manishtushu with their revolts, to the accession of Naram-Sin.',
           '自萨尔贡称王（前2334年）起：征服苏美尔，远征马里、埃勃拉与埃兰，里木什与马尼什图苏在位及其间之叛乱，至纳拉姆辛即位止。'),
         P(-2255, -2193, 'Naram-Sin and Shar-kali-sharri', '纳拉姆辛与沙尔-卡利-沙利',
           'From Naram-Sin\'s accession (2255 BCE): the Great Revolt, his deification and campaigns to Magan and the Taurus, and Shar-kali-sharri\'s wars with the Gutians and Amorites, until his death (2193 BCE).',
           '自纳拉姆辛即位（前2255年）起：大叛乱，其自神化及远征马甘与托罗斯山，沙尔-卡利-沙利与库提人及亚摩利人之战，至其卒（前2193年）止。'),
         P(-2193, -2154, 'From the anarchy to Shu-turul', '自无主时期至舒-图鲁尔',
           'From the death of Shar-kali-sharri (2193 BCE): the rival kings of the King List\'s anarchy, then Dudu and Shu-turul over the region of Akkad, until the end of the dynasty (2154 BCE).',
           '自沙尔-卡利-沙利之卒（前2193年）起：王表“无主时期”之争立诸王，继以杜杜与舒-图鲁尔统阿卡德一地，至王朝终（前2154年）止。')], src='enwiki;' + CDR)
rp(GUT, [P(-2220, -2155, 'Erridupizir and the first Gutian kings', '埃里杜皮齐尔与早期库提诸王',
           'From Erridupizir (c. 2220 BCE), who fought Akkad from the Zagros, through the King List\'s first Gutian kings, to the accession of Yarla as Akkad ended.',
           '自自扎格罗斯山与阿卡德交战之埃里杜皮齐尔（约前2220年）起，经王表所列早期库提诸王，至阿卡德终结时亚尔拉即位止。'),
         P(-2155, -2119, 'Gutian kings after Akkad', '阿卡德之后之库提诸王',
           'From Yarla\'s accession (c. 2155 BCE): the Gutian kings with the kingship of the land after Akkad\'s fall, dating Umma and Adab, until Utu-hengal defeated Tirigan (c. 2119 BCE).',
           '自亚尔拉即位（约前2155年）起：阿卡德衰亡后据有全地王权之库提诸王，温马与阿达卜以其纪年，至乌图赫加尔败提里甘（约前2119年）止。')], src='enwiki;' + CDR)
rp(UR3, [P(-2112, -2094, 'Reign of Ur-Nammu', '乌尔-纳姆在位时期',
           'From Ur-Nammu\'s kingship (2112 BCE): the defeat of Puzur-Inshushinak and of Lagash, the Code of Ur-Nammu and the ziggurat of Ur, until his death in battle.',
           '自乌尔-纳姆称王（前2112年）起：败普祖尔-因舒希纳克与拉格什，《乌尔-纳姆法典》与乌尔塔庙，至其战殁止。'),
         P(-2094, -2046, 'Reign of Shulgi', '舒尔吉在位时期',
           'From Shulgi\'s accession (2094 BCE): the reforms of the provinces, the bala, the calendar and the standard measures, the conquest of the Zagros periphery and Susa, and his deification.',
           '自舒尔吉即位（前2094年）起：行省、巴拉税制、历法与标准度量衡之改革，征服扎格罗斯边地与苏萨，并自神化。'),
         P(-2046, -2028, 'Amar-Sin and Shu-Sin', '阿马尔-辛与舒-辛',
           'From Amar-Sin\'s accession (2046 BCE): the campaigns in the north, Shu-Sin\'s wall against the Amorites and his Zagros wars, to the accession of Ibbi-Sin.',
           '自阿马尔-辛即位（前2046年）起：北方战役，舒-辛防亚摩利人之城墙与扎格罗斯之战，至伊比-辛即位止。'),
         P(-2028, -2004, 'Reign of Ibbi-Sin', '伊比-辛在位时期',
           'From Ibbi-Sin\'s accession (2028 BCE): the break-away of the provinces from 2026, the famine and Ishbi-Erra\'s rise at Isin, until the Elamite sack of Ur (2004 BCE).',
           '自伊比-辛即位（前2028年）起：诸省自前2026年起相继脱离，饥荒与伊什比-埃拉崛起于伊辛，至埃兰人洗劫乌尔（前2004年）止。')], src='enwiki;' + CDR)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row against the CDLI wiki; no usable zhwiki lists)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEG}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src='enwiki;' + CDR, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def FL(pid, en, zh, y, title, x_en='', x_zh='', cert='probable', lst=('enwiki', '英文维基'), src='enwiki;' + CDR, alt_en='', alt_zh=''):
    return R(pid, None, en, zh, y, '', title, sp='floruit', cert=cert, x_en=x_en, x_zh=x_zh, lst=lst, src=src, alt_en=alt_en, alt_zh=alt_zh)
KING, ENSI, ENDAN, SHAK = 'title.king', 'title.ensi', 'title.endan', 'title.shakkanakku'
CD = ('enwiki and CDLI wiki "Rulers of Mesopotamia"', '英文维基与CDLI维基“美索不达米亚统治者”')

# --- Akkad (legacy rows: enwiki "Akkadian Empire" timeline and "List of kings of Akkad"; CDLI dates)
LAK = ('enwiki "Akkadian Empire" (timeline of rulers); CDLI', '英文维基“阿卡德帝国”（统治者年表）；CDLI')
R(AKK, 'R000041', 'Sargon', '萨尔贡', -2334, -2279, KING, lst=LAK, cert='certain', alt_en='Sargon of Akkad', alt_zh='阿卡德的萨尔贡', x_en='CDLI 2334–2279; founder, formerly cup-bearer of Ur-Zababa of Kish', x_zh='CDLI前2334—前2279年；开国之君，原为基什乌尔-扎巴巴之持杯者')
R(AKK, 'R000042', 'Rimush', '里木什', -2279, -2270, KING, lst=LAK, cert='certain', x_en='CDLI 2278–2270; son of Sargon', x_zh='CDLI前2278—前2270年；萨尔贡之子')
R(AKK, 'R000043', 'Manishtushu', '马尼什图苏', -2270, -2255, KING, lst=LAK, cert='certain', x_en='CDLI 2269–2255; son of Sargon', x_zh='CDLI前2269—前2255年；萨尔贡之子')
R(AKK, 'R000044', 'Naram-Sin', '纳拉姆辛', -2255, -2218, KING, lst=LAK, cert='certain', x_en='CDLI 2254–2218; son of Manishtushu; "king of the four quarters", deified', x_zh='CDLI前2254—前2218年；马尼什图苏之子；号“四方之王”，自神化')
R(AKK, 'R000045', 'Shar-Kali-Sharri', '沙尔-卡利-沙利', -2218, -2193, KING, lst=LAK, cert='certain', x_en='CDLI 2217–2193; son of Naram-Sin', x_zh='CDLI前2217—前2193年；纳拉姆辛之子')
for rid, en in (('R000046', 'Igigi'), ('R000047', 'Imi'), ('R000048', 'Nanum'), ('R000049', 'Ilulu')):
    r_ = row(rid)
    R(AKK, rid, en, r_['name_zh'], r_['start'], r_['end'], KING, lst=('enwiki "List of kings of Akkad"', '英文维基“阿卡德国王列表”'), cert='disputed',
      x_en='one of the four rivals of the King List\'s anarchy after Shar-kali-sharri ("Who was king? Who was not king?"), together about three years', x_zh='沙尔-卡利-沙利之后王表“无主时期”四位争立者之一（“谁为王？谁非王？”），合计约三年')
R(AKK, 'R000050', 'Dudu', '杜杜', -2189, -2168, KING, lst=LAK, x_en='enwiki 2189–2168; ruled the region of Akkad', x_zh='英文维基前2189—前2168年；统阿卡德一地')
R(AKK, 'R000051', 'Shu-turul', '舒-图鲁尔', -2168, -2154, KING, lst=LAK, x_en='CDLI 2168–2154; son of Dudu, the last king', x_zh='CDLI前2168—前2154年；杜杜之子，末代君主')

# --- Gutians (legacy rows: enwiki "Gutian rule in Mesopotamia", list of rulers; King List reigns, middle chronology)
LGU = ('enwiki "Gutian rule in Mesopotamia" (list of rulers, King List reigns, middle chronology)', '英文维基“库提人统治美索不达米亚”（统治者列表，王表在位年数，中年代学）')
R(GUT, 'R000052', 'Erridupizir', '埃里杜皮齐尔', -2220, -2211, KING, lst=LGU, cert='probable', x_en='not on the King List; known from his own inscriptions copied at Nippur; "king of Gutium and of the four quarters"', x_zh='不见于王表；见于尼普尔所存其铭文抄本；“库提与四方之王”')
for rid in ('R000053', 'R000054', 'R000055', 'R000056', 'R000057', 'R000058', 'R000059', 'R000060', 'R000061', 'R000062', 'R000063', 'R000064',
            'R000065', 'R000066', 'R000067', 'R000068', 'R000069', 'R000070', 'R000071', 'R000072'):
    r_ = row(rid)
    extra = {'R000065': ('known from a mace head inscription found at Sippar', '见于西帕尔出土之权标头铭文'),
             'R000070': ('known from an inscription of Nammahni of Umma', '见于温马之纳姆马赫尼之铭文'),
             'R000071': ('known from a foundation inscription at Umma (Lugalannatum)', '见于温马之奠基铭文（卢加尔安纳吐姆）'),
             'R000072': ('reigned forty days; defeated by Utu-hengal of Uruk', '在位四十日；为乌鲁克之乌图赫加尔所败')}.get(rid, ('King List only', '仅见于王表'))
    R(GUT, rid, r_['name_en'], r_['name_zh'], r_['start'], r_['end'], KING, lst=LGU, cert='disputed' if rid not in ('R000065', 'R000070', 'R000071', 'R000072') else 'probable',
      x_en=extra[0], x_zh=extra[1])

# --- Ur III (legacy rows: enwiki; CDLI dates)
LU3 = ('enwiki "Third Dynasty of Ur"; CDLI', '英文维基“乌尔第三王朝”；CDLI')
R(UR3, 'R000086', 'Ur-Nammu', '乌尔-纳姆', -2112, -2094, KING, lst=LU3, cert='certain', x_en='CDLI 2112–2095; formerly Utu-hengal\'s governor of Ur; died in battle', x_zh='CDLI前2112—前2095年；原为乌图赫加尔之乌尔总督；战殁')
R(UR3, 'R000087', 'Shulgi', '舒尔吉', -2094, -2046, KING, lst=LU3, cert='certain', x_en='CDLI 2094–2047; son of Ur-Nammu; deified', x_zh='CDLI前2094—前2047年；乌尔-纳姆之子；自神化')
R(UR3, 'R000088', 'Amar-Sin', '阿马尔-辛', -2046, -2038, KING, lst=LU3, cert='certain', x_en='CDLI 2046–2038', x_zh='CDLI前2046—前2038年')
R(UR3, 'R000089', 'Shu-Sin', '舒-辛', -2037, -2029, KING, lst=LU3, cert='certain', x_en='CDLI 2037–2029; built the wall against the Amorites', x_zh='CDLI前2037—前2029年；筑防亚摩利人之城墙')
R(UR3, 'R000090', 'Ibbi-Sin', '伊比-辛', -2028, -2004, KING, lst=LU3, cert='certain', x_en='CDLI 2028–2004; taken captive to Elam', x_zh='CDLI前2028—前2004年；被掳往埃兰')
assert USED == LEGACY, LEGACY - USED

# --- Kish
LK = ('enwiki "Kish (Sumer)" (list of rulers); CDLI', '英文维基“基什（苏美尔）”（统治者列表）；CDLI')
FL(KISH, 'Enmebaragesi', '恩美巴拉格西', -2600, KING, 'the earliest King List ruler attested in his own inscriptions ("Mebarasi, king of Kish"); enwiki c. 2750, here c. 2600 with the Early Dynastic II date of his vase fragments', '王表中最早有自身铭文可证之统治者（“基什之王美巴拉西”）；英文维基作约前2750年，此处依其瓶残片之早王朝II期年代作约前2600年', cert='disputed', lst=LK)
FL(KISH, 'Uhub', '乌胡卜', -2570, ENSI, 'CDLI c. 2570; vase fragments with the title ensi of Kish', 'CDLI约前2570年；瓶残片载“基什之恩西”', lst=LK)
FL(KISH, 'Mesilim', '麦西里姆', -2550, KING, 'CDLI c. 2550; fixed the Lagash–Umma border; mace head at Girsu', 'CDLI约前2550年；划定拉格什—温马边界；吉尔苏之权标头', lst=LK, alt_en='Mesalim', alt_zh='美萨里姆')
FL(KISH, 'Enbi-Ishtar', '恩比-伊什塔尔', -2430, KING, 'CDLI c. 2430; defeated by Enshakushanna of Uruk', 'CDLI约前2430年；为乌鲁克之恩沙库珊纳所败', lst=LK)
FL(KISH, 'Ur-Zababa', '乌尔-扎巴巴', -2340, KING, 'CDLI c. 2340; Sargon was his cup-bearer (King List)', 'CDLI约前2340年；萨尔贡为其持杯者（王表）', lst=LK)
# --- Uruk
LUK = ('enwiki "Uruk" (list of rulers); CDLI', '英文维基“乌鲁克”（统治者列表）；CDLI')
R(URK, None, 'Enshakushanna', '恩沙库珊纳', -2430, -2400, KING, lst=LUK, x_en='CDLI c. 2430–2400; "lord of Sumer and king of all the land"', x_zh='CDLI约前2430—前2400年；“苏美尔之主、全地之王”')
FL(URK, 'Lugal-kinishe-dudu', '卢加尔-基尼舍-杜杜', -2400, KING, 'CDLI c. 2400; "king of Uruk and Ur"; treaty of brotherhood with Enmetena of Lagash', 'CDLI约前2400年；“乌鲁克与乌尔之王”；与拉格什之恩美铁那结兄弟之盟', lst=LUK)
FL(URK, 'Lugal-kisal-si', '卢加尔-基萨尔-西', -2390, KING, 'son of Lugal-kinishe-dudu, "king of Uruk and Ur"; enwiki c. 2400', '卢加尔-基尼舍-杜杜之子，“乌鲁克与乌尔之王”；英文维基约前2400年', cert='disputed', lst=LUK)
R(URK, None, 'Lugalzagesi', '卢加尔扎克西', -2340, -2316, KING, lst=LUK, alt_en='Lugal-zage-si', alt_zh='卢加尔-扎吉-西', x_en='CDLI c. 2340–2316; formerly ensi of Umma; "king of the land"; captured by Sargon', x_zh='CDLI约前2340—前2316年；原为温马恩西；“全地之王”；为萨尔贡所擒')
R(URK2, None, 'Ur-nigin', '乌尔-尼金', -2153, -2147, KING, lst=LUK, x_en='CDLI 2153–2147; Fourth Dynasty of Uruk', x_zh='CDLI前2153—前2147年；乌鲁克第四王朝')
R(URK2, None, 'Ur-gigir', '乌尔-吉吉尔', -2146, -2141, KING, lst=LUK, x_en='CDLI 2146–2141; son of Ur-nigin', x_zh='CDLI前2146—前2141年；乌尔-尼金之子')
R(URK2, None, 'Utu-hengal', '乌图赫加尔', -2123, -2113, KING, lst=LUK, alt_en='Utu-hegal', alt_zh='乌图-赫加尔', x_en='CDLI 2123–2113; Fifth Dynasty; "king of the four quarters"; defeated the Gutian Tirigan', x_zh='CDLI前2123—前2113年；第五王朝；“四方之王”；败库提王提里甘')
# --- Ur I
LU1 = ('enwiki "First Dynasty of Ur" (list of rulers); CDLI', '英文维基“乌尔第一王朝”（统治者列表）；CDLI')
FL(UR1, 'Akalamdug', '阿卡拉姆杜格', -2600, KING, 'CDLI c. 2600; king of Ur on objects from the Royal Cemetery', 'CDLI约前2600年；王陵器物载“乌尔之王”', lst=LU1)
FL(UR1, 'Meskalamdug', '美斯卡拉姆杜格', -2590, KING, 'king of Ur and of Kish on beads and tomb objects (PG 755, the gold helmet); CDLI c. 2600, enwiki c. 2500', '珠饰与墓中器物载乌尔与基什之王（PG 755，金盔）；CDLI约前2600年，英文维基约前2500年', cert='disputed', lst=LU1)
FL(UR1, 'Mesannepada', '美斯安尼帕达', -2500, KING, 'enwiki c. 2500; founder of the First Dynasty in the King List; "king of Kish" on his seal', '英文维基约前2500年；王表之第一王朝创立者；其印章称“基什之王”', lst=LU1)
R(UR1, None, 'Meskiagnunna', '美斯基亚格努纳', -2485, -2450, KING, lst=LU1, alt_en='Meskiagnun', alt_zh='美斯基亚格努恩', x_en='CDLI c. 2485–2450; son of Mesannepada', x_zh='CDLI约前2485—前2450年；美斯安尼帕达之子')
FL(UR1, 'Elulu', '埃卢卢', -2445, KING, 'CDLI c. 2445', 'CDLI约前2445年', lst=LU1)
# --- Lagash (First Dynasty)
LLA = ('enwiki "Lagash" (list of rulers); CDLI', '英文维基“拉格什”（统治者列表）；CDLI')
FL(LAG, 'En-hegal', '恩-赫加尔', -2570, KING, 'CDLI c. 2570; "king of Lagash" on a land-purchase tablet', 'CDLI约前2570年；土地买卖泥板载“拉格什之王”', lst=LLA)
FL(LAG, 'Lugalshaengur', '卢加尔沙恩古尔', -2550, ENSI, 'ensi of Lagash on the mace head of Mesilim of Kish; enwiki c. 2530', '基什麦西里姆之权标头载“拉格什之恩西”；英文维基约前2530年', cert='disputed', lst=LLA)
FL(LAG, 'Ur-Nanshe', '乌尔-南什', -2520, KING, 'CDLI c. 2520; founder of the dynasty, son of Gunidu', 'CDLI约前2520年；王朝创立者，古尼杜之子', lst=LLA)
FL(LAG, 'Akurgal', '阿库尔加尔', -2500, KING, 'son of Ur-Nanshe; enwiki c. 2500', '乌尔-南什之子；英文维基约前2500年', lst=LLA)
FL(LAG, 'Eannatum', '安纳吐姆', -2450, ENSI, 'CDLI c. 2450; grandson of Ur-Nanshe; victor over Umma (Stele of the Vultures); took the kingship of Kish', 'CDLI约前2450年；乌尔-南什之孙；胜温马（鹫碑）；取基什王位', lst=LLA)
FL(LAG, 'Enannatum I', '恩安纳吐姆一世', -2425, ENSI, 'brother of Eannatum; enwiki c. 2425', '安纳吐姆之弟；英文维基约前2425年', lst=LLA)
FL(LAG, 'Enmetena', '恩美铁那', -2420, ENSI, 'CDLI c. 2420; son of Enannatum I; border treaty with Umma and brotherhood with Uruk', 'CDLI约前2420年；恩安纳吐姆一世之子；与温马订边界条约，与乌鲁克结兄弟之盟', lst=LLA, alt_en='Entemena', alt_zh='恩铁美那')
FL(LAG, 'Enannatum II', '恩安纳吐姆二世', -2405, ENSI, 'son of Enmetena, the last of Ur-Nanshe\'s line; enwiki c. 2400', '恩美铁那之子，乌尔-南什一系之末；英文维基约前2400年', cert='disputed', lst=LLA)
FL(LAG, 'Enentarzi', '恩恩塔尔齐', -2400, ENSI, 'a priest of Ningirsu who took power; enwiki c. 2400', '宁吉尔苏之祭司，夺取政权；英文维基约前2400年', lst=LLA)
FL(LAG, 'Lugalanda', '卢加尔安达', -2390, ENSI, 'son of Enentarzi; enwiki c. 2400 (six years)', '恩恩塔尔齐之子；英文维基约前2400年（六年）', cert='disputed', lst=LLA)
R(LAG, None, 'Urukagina', '乌鲁卡基那', -2350, -2340, KING, lst=LLA, alt_en='Uruinimgina', alt_zh='乌鲁伊尼姆基那', x_en='CDLI c. 2350; "king of Lagash"; his reforms; defeated by Lugalzagesi', x_zh='CDLI约前2350年；“拉格什之王”；其改革；为卢加尔扎克西所败')
# --- Lagash (Second Dynasty)
FL(LAG2, 'Puzur-Mama', '普祖尔-马马', -2200, KING, 'ensi under Shar-kali-sharri who took the title king of Lagash; enwiki "wrested independence from the Akkadian empire"', '沙尔-卡利-沙利治下之恩西，后称拉格什之王；英文维基：“自阿卡德帝国取得独立”', cert='disputed', lst=LLA)
R(LAG2, None, 'Ur-Baba', '乌尔-巴巴', -2164, -2144, ENSI, lst=LLA, alt_en='Ur-Bau', alt_zh='乌尔-巴乌', x_en='enwiki c. 2164–2144 (CDLI c. 2150); also "king of Lagash"', x_zh='英文维基约前2164—前2144年（CDLI约前2150年）；亦称“拉格什之王”')
R(LAG2, None, 'Gudea', '古地亚', -2144, -2124, ENSI, lst=LLA, x_en='enwiki c. 2144–2124 (CDLI c. 2120); son-in-law of Ur-Baba; builder of the Eninnu', x_zh='英文维基约前2144—前2124年（CDLI约前2120年）；乌尔-巴巴之婿；埃宁努神庙之建造者')
R(LAG2, None, 'Ur-Ningirsu II', '乌尔-宁吉尔苏二世', -2124, -2119, ENSI, lst=LLA, x_en='son of Gudea', x_zh='古地亚之子')
R(LAG2, None, 'Pirig-me', '皮里格-梅', -2119, -2117, ENSI, lst=LLA, x_en='son of Ur-Ningirsu II', x_zh='乌尔-宁吉尔苏二世之子')
R(LAG2, None, 'Ur-gar', '乌尔-加尔', -2117, -2113, ENSI, lst=LLA, x_en='son-in-law of Ur-Baba', x_zh='乌尔-巴巴之婿')
R(LAG2, None, 'Nammahani', '纳姆马哈尼', -2113, -2110, ENSI, lst=LLA, alt_en='Nam-mahani', alt_zh='纳姆-马哈尼', x_en='CDLI c. 2100; grandson of Kaku; killed by Ur-Nammu', x_zh='CDLI约前2100年；卡库之孙；为乌尔-纳姆所杀')
# --- Umma
LUM = ('enwiki "Umma" (list of rulers); CDLI', '英文维基“温马”（统治者列表）；CDLI')
FL(UMMA, 'Pabilgagaltuku', '帕比尔加加尔图库', -2500, ENSI, 'enwiki c. 2500; contemporary of Ur-Nanshe', '英文维基约前2500年；与乌尔-南什同时', lst=LUM, src='enwiki;' + CDE)
FL(UMMA, 'Ush', '乌什', -2455, ENSI, 'enwiki c. 2455; contemporary of Akurgal', '英文维基约前2455年；与阿库尔加尔同时', lst=LUM, src='enwiki;' + CDE)
FL(UMMA, 'Enakalle', '恩阿卡莱', -2445, ENSI, 'enwiki c. 2445; defeated by Eannatum', '英文维基约前2445年；为安纳吐姆所败', lst=LUM, src='enwiki;' + CDE)
FL(UMMA, 'Ur-Lumma', '乌尔-卢马', -2425, ENSI, 'son of Enakalle; defeated by Enmetena', '恩阿卡莱之子；为恩美铁那所败', lst=LUM, src='enwiki;' + CDE)
FL(UMMA, 'Il', '伊勒', -2420, KING, 'cousin of Ur-Lumma; "king of Umma"', '乌尔-卢马之堂兄弟；“温马之王”', lst=LUM, src='enwiki;' + CDE)
FL(UMMA, 'Gishakidu', '吉沙基杜', -2400, ENSI, 'son of Il', '伊勒之子', lst=LUM, src='enwiki;' + CDE)
FL(UMMA, 'Ukush', '乌库什', -2360, ENSI, 'father of Lugalzagesi; enwiki c. 2350', '卢加尔扎克西之父；英文维基约前2350年', cert='disputed', lst=LUM, src='enwiki;' + CDE)
FL(UMMA, 'Lugalzagesi', '卢加尔扎克西', -2350, ENSI, 'as ensi of Umma, sacked Girsu before he took Uruk (c. 2340); his kingship is a row of the Uruk polity', '以温马恩西洗劫吉尔苏，后取乌鲁克（约前2340年）；其王位列于乌鲁克政权', lst=LUM, src='enwiki;' + CDE, alt_en='Lugal-zage-si', alt_zh='卢加尔-扎吉-西')
# --- Adab
LAD = ('enwiki "Adab (city)" (list of rulers); CDLI', '英文维基“阿达卜（城市）”（统治者列表）；CDLI')
FL(ADAB, 'Nin-kisalsi', '宁-基萨尔西', -2500, ENSI, 'enwiki c. 2500; contemporary of Mesilim', '英文维基约前2500年；与麦西里姆同时', lst=LAD, src='enwiki;' + CDE)
FL(ADAB, 'Lugal-dalu', '卢加尔-达卢', -2490, KING, 'enwiki c. 2500; "king of Adab" on his statue; contemporary of Ur-Nanshe', '英文维基约前2500年；其雕像载“阿达卜之王”；与乌尔-南什同时', cert='disputed', lst=LAD, src='enwiki;' + CDE)
FL(ADAB, 'E-iginimpa\'e', '埃-伊吉宁帕埃', -2400, ENSI, 'enwiki c. 2400', '英文维基约前2400年', lst=LAD, src='enwiki;' + CDE)
FL(ADAB, 'Mug-si', '穆格西', -2390, ENSI, 'enwiki c. 2400; contemporary of Enakalle of Umma', '英文维基约前2400年；与温马之恩阿卡莱同时', cert='disputed', lst=LAD, src='enwiki;' + CDE)
# --- Mari
LMA = ('enwiki "List of kings of Mari"; CDLI', '英文维基“马里国王列表”；CDLI')
FL(MARI, 'Ikun-Shamash', '伊昆-沙马什', -2500, KING, 'enwiki c. 2500; "king" on a votive statue', '英文维基约前2500年；还愿雕像载“王”', lst=LMA)
FL(MARI, 'Iku-Shamagan', '伊库-沙马甘', -2490, KING, 'enwiki c. 2500; votive statue in the temple of Ninni-Zaza', '英文维基约前2500年；尼尼-扎扎神庙之还愿雕像', cert='disputed', lst=LMA)
R(MARI, None, 'Ansud', '安苏德', -2423, -2416, KING, lst=LMA, alt_en='Anubu', alt_zh='阿努布', x_en='enwiki c. 2423–2416; first king in Enna-Dagan\'s letter, attacked Ebla', x_zh='英文维基约前2423—前2416年；恩纳-达干之信所列首王，攻埃勃拉')
R(MARI, None, 'Sa\'umu', '萨乌穆', -2416, -2400, KING, lst=LMA, x_en='enwiki c. 2416–2400', x_zh='英文维基约前2416—前2400年')
FL(MARI, 'Ishtup-Ishar', '伊什图普-伊沙尔', -2400, KING, 'enwiki c. 2400; took Emar', '英文维基约前2400年；取埃马尔', lst=LMA)
FL(MARI, 'Iblul-Il', '伊布卢勒-伊勒', -2380, KING, 'enwiki c. 2380; took tribute from Igrish-Halam of Ebla', '英文维基约前2380年；向埃勃拉之伊格里什-哈拉姆索贡', lst=LMA)
FL(MARI, 'Nizi', '尼齐', -2360, KING, 'enwiki c. 2360', '英文维基约前2360年', lst=LMA)
FL(MARI, 'Enna-Dagan', '恩纳-达干', -2355, KING, 'enwiki c. 2355; his letter to Ebla', '英文维基约前2355年；其致埃勃拉之信', lst=LMA)
R(MARI, None, 'Ishqi-Mari', '伊什奇-马里', -2350, -2330, KING, lst=LMA, cert='disputed', alt_en='Lamgi-Mari', alt_zh='兰吉-马里', x_en='enwiki c. 2350–2330; royal seal with battle scenes', x_zh='英文维基约前2350—前2330年；王室印章刻战争场面')
FL(MARI, 'Ikun-Ishar', '伊昆-伊沙尔', -2320, KING, 'enwiki c. 2320', '英文维基约前2320年', lst=LMA)
FL(MARI, 'Hidar', '希达尔', -2300, KING, 'enwiki c. 2300; Ebla destroyed in his reign', '英文维基约前2300年；埃勃拉于其在位时被毁', lst=LMA)
for en, zh, s, e, x_en, x_zh, cert in [
        ('Ishma-Dagan', '伊什马-达干', -2200, -2154, 'enwiki c. 2200–2154', '英文维基约前2200—前2154年', 'probable'),
        ('Nur-Mer', '努尔-梅尔', -2154, -2148, 'son of Ishma-Dagan', '伊什马-达干之子', 'probable'),
        ('Ishtup-Ilum', '伊什图普-伊卢姆', -2148, -2136, 'son of Ishma-Dagan; his statue', '伊什马-达干之子；有雕像', 'probable'),
        ('Ishgum-Addu', '伊什古姆-阿杜', -2136, -2127, 'enwiki c. 2136–2127', '英文维基约前2136—前2127年', 'probable'),
        ('Apil-kin', '阿皮尔-金', -2127, -2091, 'son of Ishgum-Addu; called king (lugal) by his daughter', '伊什古姆-阿杜之子；其女称之为王', 'probable'),
        ('Iddi-ilum', '伊迪-伊卢姆', -2091, -2085, 'his votive statue', '其还愿雕像', 'probable'),
        ('Ili-Ishar', '伊利-伊沙尔', -2085, -2072, 'name on a brick', '名见于砖铭', 'probable'),
        ('Tura-Dagan', '图拉-达干', -2072, -2050, 'son of Apil-kin', '阿皮尔-金之子', 'probable'),
        ('Puzur-Ishtar', '普祖尔-伊什塔尔', -2050, -2025, 'son of Tura-Dagan; used the royal title', '图拉-达干之子；用王号', 'probable'),
        ('Hitlal-Erra', '希特拉勒-埃拉', -2025, -2017, 'son of Puzur-Ishtar', '普祖尔-伊什塔尔之子', 'probable'),
        ('Hanun-Dagan', '汉农-达干', -2017, -2008, 'son of Puzur-Ishtar; after him the lists have lacunae', '普祖尔-伊什塔尔之子；其后列表多缺', 'probable')]:
    R(MARI2, None, en, zh, s, e, SHAK, lst=LMA, cert=cert, x_en=x_en, x_zh=x_zh)
for en, zh, y, x_en, x_zh in [('Isi-Dagan', '伊西-达干', -2000, 'enwiki c. 2000; name on a seal', '英文维基约前2000年；名见于印章'),
                              ('Ennin-Dagan', '恩宁-达干', -1950, 'son of Isi-Dagan; enwiki c. 1900', '伊西-达干之子；英文维基约前1900年'),
                              ('Amer-Nunu', '阿梅尔-努努', -1920, 'enwiki c. 1900; name on a seal', '英文维基约前1900年；名见于印章'),
                              ('Tir-Dagan', '提尔-达干', -1900, 'enwiki c. 1900', '英文维基约前1900年')]:
    FL(MARI2, en, zh, y, SHAK, x_en, x_zh, cert='disputed', lst=LMA)
# --- Ebla
LEB = ('enwiki "List of kings of Ebla"; CDLI', '英文维基“埃勃拉国王列表”；CDLI')
FL(EBLA, 'Kun-Damu', '库恩-达穆', -2400, KING, 'enwiki c. 2400; defeated Mari', '英文维基约前2400年；败马里', lst=LEB)
FL(EBLA, 'Adub-Damu', '阿杜布-达穆', -2380, KING, 'enwiki c. 2380; short reign', '英文维基约前2380年；在位甚短', lst=LEB)
R(EBLA, None, 'Igrish-Halam', '伊格里什-哈拉姆', -2363, -2351, KING, lst=LEB, x_en='enwiki c. 2360 (12 years); tributary of Iblul-Il of Mari', x_zh='英文维基约前2360年（十二年）；向马里之伊布卢勒-伊勒纳贡')
R(EBLA, None, 'Irkab-Damu', '伊尔卡布-达穆', -2351, -2340, KING, lst=LEB, x_en='enwiki c. 2351–2340; son of Igrish-Halam; ended the tribute to Mari', x_zh='英文维基约前2351—前2340年；伊格里什-哈拉姆之子；终止向马里纳贡')
R(EBLA, None, 'Isar-Damu', '伊沙尔-达穆', -2340, -2305, KING, lst=LEB, x_en='enwiki c. 2340–2305; son of Irkab-Damu; with the viziers Ibrium and Ibbi-Sipish', x_zh='英文维基约前2340—前2305年；伊尔卡布-达穆之子；宰相伊布里乌姆与伊比-西皮什辅政')
# --- Urkesh
LUS = ('enwiki "Urkesh" (rulers); Buccellati', '英文维基“乌尔卡什”（统治者）；布切拉蒂')
FL(URKS, 'Tupkish', '图普基什', -2250, ENDAN, '"endan of Urkesh" and "king of Urkesh and Nagar" on royal seals; contemporary of Naram-Sin', '王室印章载“乌尔卡什之恩丹”与“乌尔卡什与纳加尔之王”；与纳拉姆辛同时', lst=LUS, src='enwiki;' + BUC)
FL(URKS, 'Tish-atal', '提什-阿塔尔', -2000, ENDAN, 'endan of Urkesh in the foundation inscription of the temple of Nergal (the Louvre lions); enwiki c. 2000, the date disputed', '奈尔伽尔神庙奠基铭文（卢浮宫铜狮）载乌尔卡什之恩丹；英文维基约前2000年，年代有争议', cert='disputed', lst=LUS, src='enwiki;' + BUC)
# --- Awan
LAW = ('enwiki "Awan dynasty" (list of rulers)', '英文维基“阿万王朝”（统治者列表）')
FL(AWAN, 'Luh-ishan', '卢赫-伊尚', -2325, KING, '"king of Elam, son of Hishiprashini", defeated by Sargon; eighth on the Awan king list', '“埃兰之王，希希普拉希尼之子”，为萨尔贡所败；阿万王表第八王', lst=LAW, src='enwiki;' + WHE)
FL(AWAN, 'Emahsini', '埃马赫西尼', -2275, KING, 'king of Elam defeated by Rimush; not on the Awan king list', '为里木什所败之埃兰王；不见于阿万王表', cert='disputed', lst=LAW, src='enwiki;' + WHE)
FL(AWAN, 'Hita', '希塔', -2250, KING, 'probably the king of Awan of Naram-Sin\'s treaty (the name is not preserved in it); eleventh on the king list', '或即纳拉姆辛条约中之阿万王（条约未存其名）；王表第十一王', cert='disputed', lst=LAW, src='enwiki;' + WHE, alt_en='Khita', alt_zh='希塔')
R(AWAN, None, 'Puzur-Inshushinak', '普祖尔-因舒希纳克', -2125, -2110, KING, lst=('enwiki "Puzur-Inshushinak"', '英文维基“普祖尔-因舒希纳克”'), src='enwiki;' + WHE, alt_en='Kutik-Inshushinak', alt_zh='库提克-因舒希纳克',
  x_en='enwiki c. 2125–2110; governor of Susa and shakkanakku of Elam, then "mighty king of Elam"; defeated by Ur-Nammu', x_zh='英文维基约前2125—前2110年；苏萨总督兼埃兰沙卡纳库，后称“埃兰之强王”；为乌尔-纳姆所败')

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def att_all(pid, attr, val, role, nen='', nzh='', cert='probable', src=W, primary=True):
    for i, (s, e) in enumerate(spans_of(pid)):
        att(pid, attr, val, role, s, e, 'true' if (i == 0 and primary) else 'false', nen, nzh, cert, src)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
ABS, MESO, SUM, AKL, SUMR = 'gov.mon.absolute', 'rel.mesopotamia_polytheism', 'lang.sumerian', 'lang.akkadian', 'eth.sumer'
GOVN = ('Hereditary kingship with the palace and temple households; the ruler as the god\'s steward', '世袭王权，依托王宫与神庙经济；统治者为神之管家')
MESN = ('The city\'s gods and the Sumerian pantheon of Nippur (Enlil)', '城邦诸神与尼普尔之苏美尔众神（恩利尔）')
SUMN = ('Sumerian, the written language of the royal inscriptions and accounts', '苏美尔语，王室铭文与账目之书面语言')
for pid, seat, sn in [(KISH, 'place.kish', ('Kish', '基什')), (URK, 'place.uruk', ('Uruk', '乌鲁克')), (UR1, 'place.ur', ('Ur', '乌尔')),
                      (LAG, 'place.girsu', ('Girsu, the seat of the rulers and of the Ningirsu temple', '吉尔苏，统治者驻地与宁吉尔苏神庙所在')),
                      (UMMA, 'place.umma', ('Umma', '温马')), (ADAB, 'place.adab', ('Adab (Bismaya)', '阿达卜（比斯马亚）'))]:
    att_rng(pid, 'government_type', ABS, '', spans_of(pid)[0][0], spans_of(pid)[0][1], 'true', *GOVN)
    att_rng(pid, 'capital', seat, 'seat', spans_of(pid)[0][0], spans_of(pid)[0][1], 'true', *sn)
    att_rng(pid, 'religion', MESO, 'official', spans_of(pid)[0][0], spans_of(pid)[0][1], 'true', *MESN)
    att_rng(pid, 'language', SUM, 'official', spans_of(pid)[0][0], spans_of(pid)[0][1], 'true', *SUMN)
    if pid == KISH:
        att_rng(pid, 'ethnic_group', AKL.replace('lang', 'eth'), 'ruling', -2600, -2334, 'true', 'East Semitic: the Kish kings\' names are partly Semitic (Enbi-Ishtar, the King List\'s Kish dynasties), in the north of Babylonia where Semitic speakers prevailed', '东闪米特：基什诸王之名部分为闪米特语（恩比-伊什塔尔、王表之基什诸王朝），巴比伦尼亚北部以闪米特语族为主', cert='disputed')
    elif pid == URK:
        att_rng(pid, 'ethnic_group', SUMR, 'ruling', spans_of(pid)[0][0], spans_of(pid)[0][1], 'true')
    else:
        att_rng(pid, 'ethnic_group', SUMR, 'ruling', spans_of(pid)[0][0], spans_of(pid)[0][1], 'true')
# the post-Akkadian polities (D1 a separate; D1 b second spans of the same polities)
for pid, seat, sn, s, e in [(URK2, 'place.uruk', ('Uruk', '乌鲁克'), -2153, -2112), (LAG2, 'place.girsu', ('Girsu', '吉尔苏'), -2200, -2110)]:
    pr = 'true' if A1 else 'false'
    att_rng(pid, 'government_type', ABS, '', s, e, pr, *GOVN)
    att_rng(pid, 'capital', seat, 'seat', s, e, pr, *sn)
    att_rng(pid, 'religion', MESO, 'official', s, e, pr, *MESN)
    att_rng(pid, 'language', SUM, 'official', s, e, pr, *SUMN)
    att_rng(pid, 'ethnic_group', SUMR, 'ruling', s, e, pr)
# Mari
MARN = ('The gods of Mari (Ishtar, Ninni-Zaza, Shamash, Ninhursag; Dagan from the shakkanakku period), within the Mesopotamian tradition', '马里诸神（伊什塔尔、尼尼-扎扎、沙马什、宁胡尔萨格；沙卡纳库时期有达干），属美索不达米亚传统')
att_rng(MARI, 'government_type', ABS, '', -2500, -2290, 'true', 'Kings (lugal) with a palace that also served as a temple', '国王（卢伽尔），王宫兼为神庙')
att_rng(MARI, 'capital', 'place.mari', 'seat', -2500, -2290, 'true', 'Mari (City II)', '马里（第二城）')
att_rng(MARI, 'religion', MESO, 'official', -2500, -2290, 'true', *MARN)
att_rng(MARI, 'language', AKL, 'official', -2500, -2290, 'true', 'An East Semitic written language close to Eblaite and Old Akkadian, with Sumerograms (enwiki)', '东闪米特书面语，近于埃勃拉语与古阿卡德语，夹用苏美尔表意字（英文维基）', cert='disputed')
att_rng(MARI, 'ethnic_group', 'eth.semitic_peoples', 'ruling', -2500, -2290, 'true', 'Grouping kept: East Semitic speakers of the "Kish civilisation"; no narrower name is attested (§7a)', '保留族群总称：“基什文明”之东闪米特语族；无更具体之名可考（§7a）', cert='disputed')
pr = 'true' if A1 else 'false'
att_rng(MARI2, 'government_type', ABS, '', -2200, -1900, pr, 'Hereditary shakkanakkus, some using the royal title', '世袭沙卡纳库，部分称王')
att_rng(MARI2, 'capital', 'place.mari', 'seat', -2200, -1900, pr, 'Mari (City III)', '马里（第三城）')
att_rng(MARI2, 'religion', MESO, 'official', -2200, -1900, pr, *MARN)
att_rng(MARI2, 'language', AKL, 'official', -2200, -1900, pr, 'Akkadian, the language of the shakkanakkus\' inscriptions', '阿卡德语，沙卡纳库铭文所用语言')
att_rng(MARI2, 'ethnic_group', 'eth.semitic_peoples', 'ruling', -2200, -1900, pr, 'Grouping kept: the shakkanakkus bear Akkadian and West Semitic names (Ishtup-Ilum, Hanun-Dagan); no narrower name is attested (§7a)', '保留族群总称：沙卡纳库之名有阿卡德语与西闪米特语（伊什图普-伊卢姆、汉农-达干）；无更具体之名可考（§7a）', cert='disputed')
# Ebla
att_rng(EBLA, 'government_type', ABS, '', -2400, -2300, 'true', 'A king (en) with a powerful vizier and thirteen dignitaries over a bureaucracy of about 11,700 (enwiki)', '国王（恩）与权重之宰相及十三位大臣，统辖约11,700人之官僚体系（英文维基）')
att_rng(EBLA, 'capital', 'place.ebla', 'seat', -2400, -2300, 'true', 'Ebla (Tell Mardikh), Palace G', '埃勃拉（马尔迪赫丘），G宫')
att_rng(EBLA, 'religion', 'rel.west_semitic_polytheism', 'official', -2400, -2300, 'true', 'The gods of Ebla (Kura, Hadda, Ishhara, Dagan)', '埃勃拉诸神（库拉、哈达、伊什哈拉、达干）')
att_rng(EBLA, 'language', 'lang.eblaite', 'official', -2400, -2300, 'true', 'Eblaite written in cuneiform with Sumerograms; bilingual Sumerian–Eblaite lists', '以楔形文字夹用苏美尔表意字书写之埃勃拉语；苏美尔—埃勃拉双语词表')
att_rng(EBLA, 'ethnic_group', 'eth.semitic_peoples', 'ruling', -2400, -2300, 'true', 'Grouping kept: the Eblaites, East Semitic speakers of the "Kish civilisation"; no narrower people term (§7a)', '保留族群总称：埃勃拉人，“基什文明”之东闪米特语族；无更具体之民族名（§7a）')
# Urkesh
att_rng(URKS, 'government_type', ABS, '', -2250, -2000, 'true', 'The endan with his queen and court in the royal palace', '恩丹偕王后与宫廷居于王宫')
att_rng(URKS, 'capital', 'place.urkesh', 'seat', -2250, -2000, 'true', 'Urkesh (Tell Mozan)', '乌尔卡什（莫赞丘）')
att_rng(URKS, 'religion', 'rel.hurrian_religion', 'official', -2250, -2000, 'true', 'Kumarbi\'s temple on the great terrace; Nergal in Tish-atal\'s inscription', '大台基上之库马尔比神庙；提什-阿塔尔铭文中之奈尔伽尔', cert='disputed')
att_rng(URKS, 'language', AKL, 'official', -2250, -2000, 'true', 'Most inscriptions are in Akkadian or Sumerian; Tish-atal\'s inscription is the earliest text in Hurrian', '铭文多为阿卡德语或苏美尔语；提什-阿塔尔之铭文为最早之胡里安语文献', cert='disputed')
att_rng(URKS, 'ethnic_group', 'eth.hurrian', 'ruling', -2250, -2000, 'true', 'The kings\' Hurrian names (Tupkish, Tish-atal) and title (Buccellati)', '诸王之胡里安语名（图普基什、提什-阿塔尔）与王号（布切拉蒂）', src='enwiki;' + BUC)
# Awan
att_rng(AWAN, 'government_type', ABS, '', -2350, -2100, 'true', 'Hereditary kings of Awan ("king of Elam")', '阿万之世袭国王（“埃兰之王”）')
att_rng(AWAN, 'capital', 'place.awan', 'seat', -2350, -2125, 'true', 'Awan in the Zagros (site not identified with certainty)', '扎格罗斯山中之阿万（遗址无确定比定）', cert='disputed')
att_rng(AWAN, 'capital', 'place.susa', 'seat', -2125, -2100, 'false', 'Susa, Puzur-Inshushinak\'s seat', '苏萨，普祖尔-因舒希纳克之驻地')
att_rng(AWAN, 'religion', 'rel.elamite_religion', 'official', -2350, -2100, 'true', 'Inshushinak of Susa, whose temple Puzur-Inshushinak enlarged', '苏萨之因舒希纳克，普祖尔-因舒希纳克扩建其神庙')
att_rng(AWAN, 'language', AKL, 'official', -2350, -2100, 'true', 'Akkadian in the inscriptions; the treaty with Naram-Sin in Elamite', '铭文用阿卡德语；与纳拉姆辛之条约用埃兰语', cert='disputed')
att_rng(AWAN, 'language', 'lang.elamite', 'official', -2125, -2100, 'false', 'Linear Elamite inscriptions under Puzur-Inshushinak', '普祖尔-因舒希纳克时之线形埃兰文铭文')
att_rng(AWAN, 'ethnic_group', 'eth.elamite', 'ruling', -2350, -2100, 'true')
# Late Uruk (tier C): the seat only (T-C5, as the Indus centre-states)
if A2:
    d.add_attribute(LUR, 'capital', 'place.uruk', 'seat', start=-3400, end=-3100, is_primary='true', source='enwiki;' + CDU, start_precision='century', end_precision='century', certainty='probable')
# legacy polities
att_rng(AKK, 'government_type', ABS, '', -2334, -2154, 'true', 'Divine and military kingship over provinces under appointed governors (ensi) and royal estates', '神化与军事王权，统辖由委任总督（恩西）治理之诸省与王室庄园')
att_rng(AKK, 'capital', 'place.akkad', 'seat', -2334, -2154, 'true', 'Akkad (unlocated)', '阿卡德（未定位）')
att_rng(AKK, 'religion', MESO, 'official', -2334, -2154, 'true', 'The Mesopotamian pantheon; Ishtar and Ilaba of Akkad; Naram-Sin deified', '美索不达米亚众神；阿卡德之伊什塔尔与伊拉巴；纳拉姆辛自神化')
att_rng(AKK, 'language', AKL, 'official', -2334, -2154, 'true', 'Old Akkadian, the administrative language across the empire', '古阿卡德语，帝国全境之行政语言')
att_rng(AKK, 'language', SUM, 'official', -2334, -2154, 'false', 'Sumerian kept in the southern cities and in bilingual inscriptions', '南方诸城与双语铭文仍用苏美尔语')
att_rng(AKK, 'ethnic_group', 'eth.akkadian', 'ruling', -2334, -2154, 'true')
att_rng(GUT, 'government_type', ABS, '', -2220, -2119, 'true', 'Kings of Gutium with short reigns over Mesopotamian cities ruled by local ensis', '库提诸王，在位短暂，统辖由本地恩西治理之美索不达米亚诸城', cert='disputed')
att_rng(GUT, 'capital', 'place.adab', 'seat', -2220, -2119, 'true', 'Adab (enwiki infobox); the Gutian homeland lay in the Zagros', '阿达卜（英文维基信息框）；库提人故地在扎格罗斯山', cert='disputed')
att_rng(GUT, 'religion', MESO, 'official', -2220, -2119, 'true', 'Erridupizir\'s dedications to Enlil at Nippur', '埃里杜皮齐尔于尼普尔献给恩利尔', cert='disputed')
att_rng(GUT, 'language', AKL, 'official', -2220, -2119, 'true', 'The Gutian kings\' inscriptions are in Akkadian; the Gutian language is known only from names (the legacy official row lang.gutian is replaced)', '库提诸王之铭文用阿卡德语；库提语仅见于人名（旧官方语言行lang.gutian被替换）')
att_rng(GUT, 'ethnic_group', 'eth.guti', 'ruling', -2220, -2119, 'true')
d.delete_term('languages', 'lang.gutian', reason='used only by the legacy official row of P00004, replaced: the Gutian kings wrote in Akkadian (S185)', source=W)
att_rng(UR3, 'government_type', ABS, '', -2112, -2004, 'true', 'Deified kings over provinces under appointed ensis and military governors (shagina), with the bala taxation', '神化之王统辖由委任恩西与军事总督治理之诸省，行巴拉税制')
att_rng(UR3, 'capital', 'place.ur', 'seat', -2112, -2004, 'true', 'Ur, with Nippur as the religious centre and Puzrish-Dagan (Drehem) as the livestock centre', '乌尔；尼普尔为宗教中心，普兹里什-达甘（德雷海姆）为牲畜中心')
att_rng(UR3, 'religion', MESO, 'official', -2112, -2004, 'true', 'Nanna of Ur and Enlil of Nippur; deified kings from Shulgi', '乌尔之南纳与尼普尔之恩利尔；舒尔吉起王者神化')
att_rng(UR3, 'language', SUM, 'official', -2112, -2004, 'true', 'Sumerian, the language of administration and literature', '苏美尔语，行政与文学之语言')
att_rng(UR3, 'language', AKL, 'official', -2112, -2004, 'false', 'Akkadian beside Sumerian in the north and in letters', '北方与书信中与苏美尔语并用之阿卡德语')
att_rng(UR3, 'ethnic_group', SUMR, 'ruling', -2112, -2004, 'true')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
CITYP = ('Population: order of magnitude for the city and its villages (Ebla\'s kingdom about 200,000 and Mari about 40,000 in enwiki); every credible value gives the same grade (D11).',
         '人口：城市及其村落之数量级（英文维基：埃勃拉王国约20万，马里城约4万）；一切可信数值所得等级相同（D11）。')
def CS(a, ay, p, py, aen, azh):
    """A city-state phase: area estimate (thousand km²) and population estimate, both D by every credible value."""
    return (a, ay, 'estimate', W, 'disputed', p, py, 'estimate', W, 'disputed', aen + ' ' + CITYP[0], azh + CITYP[1])
EMPP = ('Population: estimate (order of magnitude; no published figure was found; Lower Mesopotamia\'s population is put at well under three million in the late third millennium BCE, so every credible value gives Population D).',
        '人口：估计（数量级；未见已发表数字；前三千纪晚期下美索不达米亚人口远不足三百万，故一切可信数值所得人口等级均为D）。')
MEAS = {
    AKK: [(390, -2279, 'gis', CLIO, 'probable', 1.6, -2279, 'estimate', W, 'disputed',
           'Area: Cliopatria polygon "Akkadian Empire" 2300–2251 BCE, 390 thousand km². ' + EMPP[0], '面积：Cliopatria“Akkadian Empire”前2300—前2251年多边形，39万平方公里。' + EMPP[1]),
          (527, -2230, 'gis', CLIO, 'probable', 2.0, -2230, 'estimate', W, 'disputed',
           'Area: Cliopatria polygon "Akkadian Empire" 2250–2201 BCE, 527 thousand km² (the enwiki infobox gives 800,000 km² for 2250 BCE; both are Area C). ' + EMPP[0], '面积：Cliopatria“Akkadian Empire”前2250—前2201年多边形，52.7万平方公里（英文维基信息框作前2250年80万平方公里；二者皆为面积C）。' + EMPP[1]),
          (18, -2180, 'estimate', W, 'disputed', 0.17, -2180, 'estimate', W, 'disputed',
           'Area: estimate for the region of Akkad held by Dudu and Shu-turul (Cliopatria\'s 2200–2101 polygon, 297 thousand km², repeats the empire\'s outline and is not used). Population: estimate (order of magnitude).', '面积：杜杜与舒-图鲁尔所据阿卡德地区之估计（Cliopatria前2200—前2101年多边形29.7万平方公里沿用帝国轮廓，未采用）。人口：估计（数量级）。')],
    GUT: [(60, -2190, 'estimate', W, 'disputed', 0.45, -2190, 'estimate', W, 'disputed',
           'Area: estimate for the Gutian lands in the Zagros and the cities that dated by Gutian kings (order of magnitude). Population: estimate (order of magnitude).', '面积：扎格罗斯山之库提地与以库提王纪年之诸城之估计（数量级）。人口：估计（数量级）。'),
          (131, -2130, 'gis', CLIO, 'disputed', 1.0, -2130, 'estimate', W, 'disputed',
           'Area: Cliopatria polygon "Gutian Dynasty", dated 2100–2001 BCE, 131 thousand km², used for the Gutian kings after Akkad. Population: estimate (order of magnitude).', '面积：Cliopatria“Gutian Dynasty”多边形，标作前2100—前2001年，13.1万平方公里，用于阿卡德之后之库提诸王。人口：估计（数量级）。')],
    UR3: [(80, -2100, 'estimate', W, 'disputed', 1.2, -2100, 'estimate', W, 'disputed',
           'Area: estimate for Sumer and Akkad with Susa after Ur-Nammu\'s wars (no Ur III polygon in Cliopatria; its "Sumerian City-States" polygon of 2100–2001 BCE is 12.6 thousand km²). ' + EMPP[0], '面积：乌尔-纳姆诸战后苏美尔与阿卡德连同苏萨之估计（Cliopatria无乌尔第三王朝多边形；其前2100—前2001年“Sumerian City-States”多边形为1.26万平方公里）。' + EMPP[1]),
          (150, -2050, 'estimate', W, 'disputed', 1.8, -2050, 'estimate', W, 'disputed',
           'Area: estimate for the core provinces with the Zagros periphery under military governors (order of magnitude; the legacy figure was 160 thousand km²). ' + EMPP[0], '面积：核心诸省连同由军事总督治理之扎格罗斯边地之估计（数量级；旧数据为16万平方公里）。' + EMPP[1]),
          (140, -2035, 'estimate', W, 'disputed', 1.7, -2035, 'estimate', W, 'disputed',
           'Area: estimate (the provinces and periphery under Amar-Sin and Shu-Sin, order of magnitude). ' + EMPP[0], '面积：估计（阿马尔-辛与舒-辛时之诸省与边地，数量级）。' + EMPP[1]),
          (30, -2015, 'estimate', W, 'disputed', 0.5, -2015, 'estimate', W, 'disputed',
           'Area: estimate for the land round Ur after the provinces broke away (order of magnitude). Population: estimate (order of magnitude).', '面积：诸省脱离后乌尔周边之估计（数量级）。人口：估计（数量级）。')],
    KISH: [CS(4.5, -2600, 0.07, -2600, 'Area: estimate for Kish and its northern Babylonian hinterland (order of magnitude).', '面积：基什及其巴比伦尼亚北部腹地之估计（数量级）。'),
           CS(6, -2550, 0.12, -2550, 'Area: estimate for Kish under Mesilim (order of magnitude).', '面积：麦西里姆时基什之估计（数量级）。'),
           CS(5, -2400, 0.1, -2400, 'Area: estimate for Kish (order of magnitude).', '面积：基什之估计（数量级）。')],
    URK: [CS(8, -2400, 0.15, -2400, 'Area: estimate for Uruk with Ur (order of magnitude).', '面积：乌鲁克连同乌尔之估计（数量级）。'),
          CS(40, -2330, 0.55, -2330, 'Area: estimate for Lugalzagesi\'s Sumer (Uruk, Ur, Umma, Lagash, Larsa, Nippur; Cliopatria\'s "Sumerian City-States" of 2500–2301 BCE cover 107 thousand km² for all Sumer).', '面积：卢加尔扎克西之苏美尔（乌鲁克、乌尔、温马、拉格什、拉尔萨、尼普尔）之估计（Cliopatria前2500—前2301年“Sumerian City-States”合苏美尔全境10.7万平方公里）。')],
    'URK2': [CS(5, -2145, 0.09, -2145, 'Area: estimate for Uruk and its hinterland (order of magnitude).', '面积：乌鲁克及其腹地之估计（数量级）。'),
             CS(25, -2115, 0.35, -2115, 'Area: estimate for Utu-hengal\'s Sumer (order of magnitude).', '面积：乌图赫加尔之苏美尔之估计（数量级）。')],
    UR1: [CS(3, -2550, 0.05, -2550, 'Area: estimate for Ur and its hinterland (order of magnitude).', '面积：乌尔及其腹地之估计（数量级）。'),
          CS(3.5, -2470, 0.06, -2470, 'Area: estimate for Ur under Mesannepada\'s dynasty (order of magnitude).', '面积：美斯安尼帕达王朝时乌尔之估计（数量级）。')],
    LAG: [CS(2.5, -2550, 0.08, -2550, 'Area: estimate for the state of Lagash (Girsu, Lagash, Nina) (order of magnitude).', '面积：拉格什国（吉尔苏、拉格什、尼纳）之估计（数量级）。'),
          CS(3, -2450, 0.1, -2450, 'Area: estimate for Lagash with the Guedena (order of magnitude).', '面积：拉格什连同古埃丁纳之估计（数量级）。'),
          CS(3, -2350, 0.11, -2350, 'Area: estimate for Lagash under Urukagina (order of magnitude).', '面积：乌鲁卡基那时拉格什之估计（数量级）。')],
    'LAG2': [CS(3, -2160, 0.09, -2160, 'Area: estimate for Lagash under Ur-Baba (order of magnitude).', '面积：乌尔-巴巴时拉格什之估计（数量级）。'),
             CS(4, -2130, 0.13, -2130, 'Area: estimate for Gudea\'s Lagash (order of magnitude).', '面积：古地亚之拉格什之估计（数量级）。')],
    UMMA: [CS(2, -2450, 0.045, -2450, 'Area: estimate for Umma (order of magnitude).', '面积：温马之估计（数量级）。'),
           CS(2.5, -2350, 0.06, -2350, 'Area: estimate for Umma with the Guedena under Lugalzagesi (order of magnitude).', '面积：卢加尔扎克西时温马连同古埃丁纳之估计（数量级）。')],
    ADAB: [CS(1.5, -2450, 0.04, -2450, 'Area: estimate for Adab (order of magnitude).', '面积：阿达卜之估计（数量级）。')],
    MARI: [CS(11, -2450, 0.085, -2450, 'Area: estimate for Mari\'s stretch of the middle Euphrates (order of magnitude).', '面积：马里所据幼发拉底河中游一段之估计（数量级）。'),
           CS(20, -2380, 0.12, -2380, 'Area: estimate for Mari with Emar and the conquests on the Euphrates (order of magnitude).', '面积：马里连同埃马尔与幼发拉底河沿岸所征之地之估计（数量级）。')],
    'MARI2': [CS(12, -2150, 0.09, -2150, 'Area: estimate for the shakkanakkus\' Mari (order of magnitude).', '面积：沙卡纳库之马里之估计（数量级）。'),
              CS(15, -2060, 0.11, -2060, 'Area: estimate (order of magnitude).', '面积：估计（数量级）。'),
              CS(10, -1950, 0.07, -1950, 'Area: estimate (order of magnitude).', '面积：估计（数量级）。')],
    EBLA: [(26, -2340, 'estimate', W, 'disputed', 0.2, -2340, 'published', W, 'probable',
            'Area: estimate for the kingdom of Ebla with its dependent towns in north-western Syria (order of magnitude). Population: over 200,000 in the kingdom, about 40,000 in the capital (enwiki).', '面积：埃勃拉王国连同叙利亚西北诸附属城镇之估计（数量级）。人口：王国逾20万，都城约4万（英文维基）。')],
    URKS: [CS(5.5, -2250, 0.04, -2250, 'Area: estimate for Urkesh and the highlands to its north (order of magnitude).', '面积：乌尔卡什及其北部高地之估计（数量级）。')],
    AWAN: [(40, -2325, 'estimate', W, 'disputed', 0.28, -2325, 'estimate', W, 'disputed', 'Area: estimate for Awan with lowland Elam before Akkad\'s conquest (order of magnitude). Population: estimate (order of magnitude).', '面积：阿卡德征服前阿万连同埃兰低地之估计（数量级）。人口：估计（数量级）。'),
           (25, -2200, 'estimate', W, 'disputed', 0.18, -2200, 'estimate', W, 'disputed', 'Area: estimate for the highland kingdom without Susiana (order of magnitude). Population: estimate (order of magnitude).', '面积：不含苏西亚那之高地王国之估计（数量级）。人口：估计（数量级）。'),
           (90, -2110, 'gis', CLIO, 'disputed', 0.55, -2110, 'estimate', W, 'disputed', 'Area: Cliopatria polygon "Elam" 2200–2101 BCE, 90 thousand km² (Puzur-Inshushinak\'s Elam with Anshan). Population: estimate (order of magnitude).', '面积：Cliopatria“Elam”前2200—前2101年多边形，9万平方公里（普祖尔-因舒希纳克之埃兰连同安善）。人口：估计（数量级）。')],
}
if A2:
    MEAS[LUR] = [(5.5, -3200, 'estimate', W, 'disputed', 0.06, -3200, 'estimate', W, 'disputed',
                  'Area: estimate for the city and the villages of the Warka survey round it (order of magnitude). Population: the city of tens of thousands (100–250 ha) with its villages; every credible value gives the same grade (D11).', '面积：城市及瓦尔卡调查所见周边村落之估计（数量级）。人口：数万人之城市（100至250公顷）连同村落；一切可信数值所得等级相同（D11）。')]
if A1:
    MEAS[URK2], MEAS[LAG2], MEAS[MARI2] = MEAS.pop('URK2'), MEAS.pop('LAG2'), MEAS.pop('MARI2')
else:
    MEAS[URK] += MEAS.pop('URK2'); MEAS[LAG] += MEAS.pop('LAG2'); MEAS[MARI] += MEAS.pop('MARI2')
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src='enwiki;' + CDR, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
ev('Arbitration of Mesilim', '麦西里姆之仲裁', 'evt.treaty', -2550, -2550, [(KISH, 'party', ''), (LAG, 'party', '')],
   'Mesilim, king of Kish, measured the border between Lagash and Umma and set up a stele, the boundary the later rulers of Lagash invoked against Umma.',
   '基什之王麦西里姆丈量拉格什与温马之边界并立碑，后世拉格什统治者据此与温马相争。', src='enwiki;' + CDE)
ev('Umma–Lagash war', '温马—拉格什战争', 'evt.war', -2500, -2340, [(LAG, 'party', ''), (UMMA, 'party', '')],
   'The border war over the Guedena, the earliest well-documented war between states: Eannatum\'s victory (Stele of the Vultures), Enmetena\'s treaty, and Lugalzagesi\'s sack of Girsu that ended it.',
   '双方为古埃丁纳边界而战，为最早有翔实记载之国家间战争：安纳吐姆之胜（鹫碑），恩美铁那之条约，终以卢加尔扎克西洗劫吉尔苏。', src='enwiki;' + CDE, wikidata='Q2407681')
ev('Mari–Ebla war', '马里—埃勃拉战争', 'evt.war', -2423, -2300, [(MARI, 'party', ''), (EBLA, 'party', '')],
   'The long war for the Euphrates and Syrian trade routes: Mari\'s kings from Ansud took Ebla\'s towns and Iblul-Il exacted tribute; Ebla with Nagar and Kish won near Terqa, shortly before Ebla\'s destruction.',
   '双方为争夺幼发拉底河与叙利亚商路长期交战：自安苏德起马里诸王夺取埃勃拉城镇，伊布卢勒-伊勒索取贡赋；埃勃拉联合纳加尔与基什胜于泰尔卡附近，不久埃勃拉被毁。', src='enwiki')
ev('Reforms of Urukagina', '乌鲁卡基那改革', 'evt.reform', -2350, -2350, [(LAG, 'party', '')],
   'Urukagina of Lagash proclaimed the restoration of the god Ningirsu\'s rights, removing officials\' exactions and protecting widows and orphans, the earliest recorded legal reform.',
   '拉格什之乌鲁卡基那宣布恢复宁吉尔苏神之权利，废除官吏之苛索，保护寡妇孤儿，为最早有记载之法律改革。', src='enwiki;' + CDE)
ev('Conquests of Lugalzagesi', '卢加尔扎克西之征服', 'evt.invasion', -2340, -2340, [(UMMA, 'party', 'end'), (URK, 'party', 'phase'), (LAG, 'affected', 'end'), (ADAB, 'affected', 'end')],
   'Lugalzagesi, ensi of Umma, sacked Girsu, took Uruk and made it his capital, and ruled Sumer as "king of the land", with Adab\'s ruler as his vassal.',
   '温马恩西卢加尔扎克西洗劫吉尔苏，取乌鲁克并以之为都，以“全地之王”统治苏美尔，阿达卜统治者为其附庸。')
ev('Conquests of Sargon of Akkad', '阿卡德的萨尔贡之征服', 'evt.invasion', -2334, -2316, [(AKK, 'party', 'start'), (KISH, 'affected', 'end'), (URK, 'affected', 'end')],
   'Sargon took the kingship of Kish from Ur-Zababa, founded Akkad and defeated Lugalzagesi and fifty ensis of Sumer, bringing him to Nippur in a neck-stock.',
   '萨尔贡自乌尔-扎巴巴夺取基什王权，建阿卡德，败卢加尔扎克西与苏美尔五十恩西，以枷锁押卢加尔扎克西至尼普尔。')
ev('Destruction of Ebla', '埃勃拉之毁灭', 'evt.invasion', -2300, -2300, [(EBLA, 'affected', 'end')],
   'Palace G of Ebla was burned, preserving the archive; the destruction is attributed to Mari (perhaps Ishqi-Mari) or to Sargon of Akkad.',
   '埃勃拉G宫被焚，档案因而保存；毁灭者或为马里（或即伊什奇-马里），或为阿卡德之萨尔贡。', src='enwiki', certainty='disputed')
ev('Destruction of Mari by Sargon', '萨尔贡毁马里', 'evt.invasion', -2290, -2290, [(AKK, 'party', ''), (MARI, 'affected', 'end')],
   'Sargon destroyed and burned Mari, recorded in his year name "Year in which Mari was destroyed"; the city lay deserted for two generations.',
   '萨尔贡毁焚马里，见于其年名“毁马里之年”；此城荒废两代。', src='enwiki')
ev('Rimush\'s Elamite campaign', '里木什之埃兰战役', 'evt.war', -2270, -2270, [(AKK, 'party', ''), (AWAN, 'affected', 'phase')],
   'Rimush defeated Emahsini of Elam and the forces of Elam and Warahshe "between Awan and Susa"; lowland Elam round Susa came under Akkad\'s governors.',
   '里木什败埃兰之埃马赫西尼及埃兰与瓦拉赫舍之军于“阿万与苏萨之间”；苏萨一带之埃兰低地遂归阿卡德总督治理。', src='enwiki;' + WHE)
ev('Great Revolt against Naram-Sin', '反纳拉姆辛大叛乱', 'evt.revolt', -2250, -2250, [(AKK, 'affected', '')],
   'Coalitions led by Iphur-Kish of Kish and Amar-girid of Uruk rose against Naram-Sin, who defeated them in nine battles in one year and then took divine honours.',
   '基什之伊普胡尔-基什与乌鲁克之阿马尔-吉里德所率联盟反叛纳拉姆辛，其于一年之内九战败之，继而自居神位。', src='enwiki')
ev('Utu-hengal\'s war against Tirigan', '乌图赫加尔对提里甘之战', 'evt.war', -2119, -2119, [(URK2, 'party', ''), (GUT, 'affected', 'end')],
   'Utu-hengal of Uruk defeated the Gutian king Tirigan, who fled to Dubrum and was handed over; the victory stele ends Gutian rule in Sumer.',
   '乌鲁克之乌图赫加尔败库提王提里甘，后者逃至杜布鲁姆被执交；其胜利碑标志库提人在苏美尔统治之终结。', src='enwiki')
ev('Ur-Nammu\'s conquest of Lagash', '乌尔-纳姆征服拉格什', 'evt.invasion', -2110, -2110, [(UR3, 'party', ''), (LAG2, 'affected', 'end')],
   'Ur-Nammu killed Nammahani of Lagash (the prologue of his law code) and made Lagash a province under an appointed ensi.',
   '乌尔-纳姆杀拉格什之纳姆马哈尼（见其法典序言），并以拉格什为由委任恩西治理之行省。', src='enwiki')
ev('Code of Ur-Nammu', '乌尔-纳姆法典', 'evt.constitution', -2100, -2100, [(UR3, 'party', '')],
   'The oldest surviving law code, issued under Ur-Nammu or Shulgi: a prologue on justice and casuistic laws with fixed fines.',
   '现存最古之法典，颁于乌尔-纳姆或舒尔吉时：序言论正义，继以列举式条文与定额罚金。', src='enwiki', wikidata='Q705693')
ev('Ur-Nammu\'s conquest of Susa', '乌尔-纳姆征服苏萨', 'evt.invasion', -2100, -2100, [(UR3, 'party', ''), (AWAN, 'affected', 'end')],
   'Ur-Nammu retook the northern cities occupied by Puzur-Inshushinak and went on to conquer Susa, ending the Awan kingdom.',
   '乌尔-纳姆收复普祖尔-因舒希纳克所占北方诸城，继而征服苏萨，阿万王国遂亡。', src='enwiki;' + WHE)
ev('Sack of Ur (2004 BCE)', '乌尔之陷落（前2004年）', 'evt.invasion', -2004, -2004, [(UR3, 'affected', 'end'), (MARI2, 'affected', 'phase')],
   'The Elamites under the Shimashki king Kindattu sacked Ur and led Ibbi-Sin captive to Anshan, ending the Third Dynasty and Ur\'s hegemony over Mari.',
   '希马什基王金达图率埃兰人洗劫乌尔，掳伊比-辛至安善，乌尔第三王朝及其对马里之霸权遂终。')

# ------------------------------------------------------------------ 9. records (exclusions.csv): tested and recorded (S184 C001, C011, C013, C015)
REC = [dict(name_en='Akshak', name_zh='阿克沙克', start=-2450, end=-2340, outcome='i4', region_id=WA, source='enwiki;' + CDE,
            reason_en='Zuzu, king of Akshak, is attested as an opponent of Eannatum of Lagash; the King List\'s six kings of Akshak (Unzi to Shu-Suen) are known from it alone, so no succession of two rulers is recorded at the time (the S184 test; T-C7: a name alone is not a record of a polity); the city\'s site is not identified (S184 C011; S185)',
            reason_zh='阿克沙克之王祖祖见为拉格什安纳吐姆之敌；王表所列阿克沙克六王（温齐至舒-苏恩）仅见于王表，故无两位统治者相继之同时代记载（S184之检验；T-C7：仅有名号不足以证明政权存在）；城址未定（S184 C011；S185）'),
       dict(name_en='Nagar (Tell Brak)', name_zh='纳加尔（布拉克丘）', start=-2400, end=-2300, outcome='i4' if A3 else 'defer', region_id=WA, source='enwiki', related_polity_id=EBLA,
            reason_en=('The Ebla archive records a kingdom of Nagar in the Khabur basin with at least 17 dependent towns (Nabada among them), a treaty and a dynastic marriage with Ebla, and defeat by Mari; but it names only one king, Mara-Il, and otherwise calls the ruler "En" without a name, so the screen\'s test of two successive kings fails (' + ('S185 D3 a' if A3 else 'S185 D3 b: deferred to the Stage 3 close, the archive describing a kingdom') + '); Nagar was burned c. 2300 BCE and rebuilt as an Akkadian centre (S184 C013; S185)'),
            reason_zh=('埃勃拉档案载哈布尔盆地之纳加尔王国，至少辖十七座附属城镇（纳巴达在内），与埃勃拉立约联姻，曾为马里所败；然仅载一王马拉-伊勒，余则称统治者为“恩”而不名，故筛选所定两位相继之王之检验不成立（' + ('S185 D3 a' if A3 else 'S185 D3 b：暂缓至第三阶段收尾，因档案所述确为一王国') + '）；纳加尔约前2300年被焚，后重建为阿卡德之中心（S184 C013；S185）')),
       dict(name_en='Lullubi and Simurrum', name_zh='卢卢比与西穆鲁姆', start=-2300, end=-2000, outcome='i4', region_id=WA, source='enwiki', related_polity_id=AKK,
            reason_en='Zagros peoples and towns known from their enemies\' records and rock reliefs: the Lullubi rulers Immashkush, Anubanini and Satuni are scattered over two centuries with no succession, and Simurrum has one ruler of the Akkadian period (Ka-Nisba) and governors appointed by Ur III (I1); the independent kingdom of Iddi-Sin and his son Zabazuna (early second millennium) belongs to the I6 v1.51 system of G06-B2 (S184 C015; S185)',
            reason_zh='扎格罗斯山之民族与城镇，见于其敌之记载与摩崖浮雕：卢卢比统治者伊马什库什、阿努巴尼尼与萨图尼散见于两百年间，无相继之记载；西穆鲁姆在阿卡德时期仅一位统治者（卡-尼斯巴），乌尔第三王朝时为委任之总督（I1）；伊迪-辛及其子扎巴祖纳之独立王国（前二千纪初）属G06-B2之I6 v1.51体系（S184 C015；S185）')]
if not A2:
    REC.append(dict(name_en='Uruk in the Late Uruk period', name_zh='晚期乌鲁克时期之乌鲁克', start=-3400, end=-3100, outcome='non_polity', region_id=WA, source='enwiki;' + CDU + ';' + URJ,
                    reason_en='The Late Uruk city (100–250 ha) with the Eanna and Anu precincts and the first proto-cuneiform accounts was the largest of several centres of the Uruk culture (Susa, Tell Brak and the Euphrates colonies among them); with no evidence that it dominated the others, T-C1 is not shown and the culture is not a polity (S184 C001; S185 D2 b)',
                    reason_zh='晚期乌鲁克城市（100至250公顷）有埃安纳与安努神域及最早之原始楔形文字账目，为乌鲁克文化诸中心中最大者（苏萨、布拉克丘与幼发拉底河诸殖民点等）；无证据表明其支配他城，T-C1未能证明，该文化非政权（S184 C001；S185 D2 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 10. administrations (W10): none — the batch's land passes from city-state to city-state or empire, all polities in the data

# ------------------------------------------------------------------ 10b. relations
for f_, t_, typ, y, nen, nzh in [
        (UR1, URK, 'merged_into', -2400, 'Lugal-kinishe-dudu ruled as "king of Uruk and Ur".', '卢加尔-基尼舍-杜杜称“乌鲁克与乌尔之王”。'),
        (UMMA, URK, 'merged_into', -2340, 'Lugalzagesi, ensi of Umma, took Uruk and made it his capital.', '温马恩西卢加尔扎克西取乌鲁克并以之为都。'),
        (LAG, URK, 'merged_into', -2340, 'Lugalzagesi sacked Girsu and ruled Lagash through governors.', '卢加尔扎克西洗劫吉尔苏，以总督治拉格什。'),
        (ADAB, URK, 'merged_into', -2340, 'Meskigal of Adab became Lugalzagesi\'s vassal.', '阿达卜之梅斯基加尔成为卢加尔扎克西之附庸。'),
        (KISH, AKK, 'succeeded_by', -2334, 'Sargon, Ur-Zababa\'s cup-bearer, took the kingship of Kish and founded Akkad.', '乌尔-扎巴巴之持杯者萨尔贡夺取基什王权，建立阿卡德。'),
        (URK, AKK, 'merged_into', -2316, 'Sargon defeated Lugalzagesi and took Sumer.', '萨尔贡败卢加尔扎克西，取苏美尔。'),
        (MARI, AKK, 'merged_into', -2290, 'Sargon destroyed Mari; Akkad later rebuilt it under shakkanakku governors.', '萨尔贡毁马里；阿卡德后以沙卡纳库总督重建之。'),
        (URK2, UR3, 'succeeded_by', -2112, 'Ur-Nammu, Utu-hengal\'s governor of Ur, succeeded him as king.', '乌图赫加尔之乌尔总督乌尔-纳姆继其为王。'),
        (LAG2, UR3, 'merged_into', -2110, 'Ur-Nammu killed Nammahani and annexed Lagash.', '乌尔-纳姆杀纳姆马哈尼，并吞拉格什。'),
        (AWAN, UR3, 'merged_into', -2100, 'Ur-Nammu conquered Susa.', '乌尔-纳姆征服苏萨。')]:
    d.add_relation(f_, t_, typ, start=y, certainty='probable', source='enwiki;' + CDR, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(AKK, 'Akkadian Empire', 'same', 'Q4461035', 'Snapshots 2300–2101 BCE (390, 527 and 297 thousand km²); the data has 2334–2154 BCE (date_check: start 34 years late, end 53 years late)',
   '快照前2300—前2101年（39万、52.7万与29.7万平方公里）；本数据为前2334—前2154年（date_check：起始晚34年，终止晚53年）')
CW(GUT, 'Gutian Dynasty', 'same', 'Q1064034', 'One snapshot dated 2100–2001 BCE (131 thousand km²); the data has c. 2220–2119 BCE (date_check)',
   '一张快照，标作前2100—前2001年（13.1万平方公里）；本数据为约前2220—前2119年（date_check）')
CW(UR3, 'Sumerian City-States', 'part', 'Q2345840', 'Cliopatria has no Ur III entity; its "Sumerian City-States" polygon of 2100–2001 BCE (12.6 thousand km²) covers part of Ur III\'s core',
   'Cliopatria无乌尔第三王朝实体；其前2100—前2001年“Sumerian City-States”多边形（1.26万平方公里）覆盖乌尔第三王朝核心之一部')
SCS = ('One of the city-states inside Cliopatria\'s composite "Sumerian City-States" (3400–1801 BCE; 107 thousand km² for 2500–2301 BCE)', 'Cliopatria合成实体“Sumerian City-States”（前3400—前1801年；前2500—前2301年为10.7万平方公里）内之城邦之一')
for pid in [KISH, URK, UR1, LAG, UMMA, ADAB] + ([URK2, LAG2] if A1 else []):
    CW(pid, 'Sumerian City-States', 'part', 'Q2345840', *SCS)
if A2:
    CW(LUR, 'Sumerian City-States', 'part', 'Q2345840', 'The Late Uruk city inside the composite\'s first snapshots (3400–3001 BCE; 22–36 thousand km²)', '该合成实体最早快照（前3400—前3001年；2.2万至3.6万平方公里）中之晚期乌鲁克城市')
CW(AWAN, 'Elam', 'part', 'Q128904', 'The Awan kingdom is the part of Cliopatria\'s "Elam" for 2200–2101 BCE (90 thousand km²) and the earliest snapshot (3200–2701 BCE) is earlier than this polity',
   '阿万王国为Cliopatria“Elam”前2200—前2101年部分（9万平方公里）；最早快照（前3200—前2701年）早于本政权')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #14 Old Kingdom of Egypt (P00002-01; A C A A A B),
#     #15 Seventh–Eighth Dynasty of Egypt (collapse), #6 Western Qin (typical small state); the Indus centre-states (S152) and Liangzhu for tier C.
#     Akkad and Ur III are the empires of their time beside the Old Kingdom; the city-states default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
CT = g('C', 'Bronze-casting, irrigation and brick building standard in Sumer.', '青铜铸造、灌溉与砖构为苏美尔通行技术。')
SC = g('C', 'Temple and palace rations; scribal training for the few.', '神庙与王宫配给；书吏培训限于少数人。')
CU = g('C', 'Sumerian royal inscriptions and temple building in the common tradition.', '苏美尔王室铭文与神庙营建，属共同传统。')
GC = g('C', 'Palace and temple households under a hereditary ruler.', '世袭统治者治下之王宫与神庙经济。')
EC = g('C', 'Irrigated barley, wool and dates with temple redistribution.', '灌溉大麦、羊毛与椰枣，神庙再分配。')
RT = {}
RT[AKK] = [CC(g('A', 'Trade ships from Meluhha, Magan and Dilmun docked at Akkad; tribute from Mari, Ebla and Elam.', '麦路哈、马甘与迪尔蒙商船泊于阿卡德；马里、埃勃拉与埃兰纳贡。'),
              g('A', 'Sargon\'s standing army of 5,400; campaigns to the Cedar Forest and Elam.', '萨尔贡常备军五千四百人；远征雪松林与埃兰。'),
              g('A', 'Akkadian spread as the written language of the Near East; Enheduanna\'s hymns.', '阿卡德语成为近东书面语言；恩赫杜安娜之赞美诗。'),
              g('B', 'Lost-wax copper casting and fine Akkadian seal-cutting.', '失蜡法铸铜与精美之阿卡德印章雕刻。'),
              g('B', 'Appointed governors and royal estates, but revolts at each accession.', '委任总督与王室庄园，然每次即位皆有叛乱。'), SC),
           CC(g('A', 'Standard measures and state accounting across the empire; Magan conquered.', '帝国全境之标准度量与国家簿记；征服马甘。'),
              g('A', 'Naram-Sin won nine battles in one year and reached the Taurus and Magan.', '纳拉姆辛一年九战，兵至托罗斯山与马甘。'),
              g('A', 'The Victory Stele of Naram-Sin and the Bassetki statue; royal deification.', '纳拉姆辛胜利碑与巴塞特基铜像；王者神化。'),
              g('B', 'Life-size copper casting (Bassetki statue).', '真人大小之铜像铸造（巴塞特基铜像）。'),
              g('A', 'Standardised administration, year names and governors across the four quarters.', '四方之内划一之行政、年名与总督。'), SC),
           CC(g('D', 'Trade routes cut; the empire\'s revenue lost.', '商路断绝；帝国岁入丧失。'), g('D', 'Lost the provinces to Gutians, Elam and the cities.', '诸省失于库提人、埃兰与诸城。'),
              g('C', 'Akkadian tradition kept at Akkad.', '阿卡德仍承其传统。'), ORD, g('D', 'Four rival kings in three years before Dudu.', '杜杜之前三年间四王争立。'), g('D', 'Famine and disorder of the Gutian period.', '库提时期之饥荒与动乱。'))]
RT[GUT] = [CC(le('C', 'cities kept their local economies.', '诸城各保其地方经济。'), g('B', 'Erridupizir fought Akkad and raided Lullubi and Simurrum.', '埃里杜皮齐尔与阿卡德交战，掠卢卢比与西穆鲁姆。'),
              le('C', 'Akkadian inscriptions of Erridupizir only.', '仅有埃里杜皮齐尔之阿卡德语铭文。'), le('C', 'no Gutian works known.', '未见库提人之作。'),
              g('D', 'Twenty-one kings in about 91 years; short reigns.', '约91年间二十一王；在位短暂。'), le('C', 'the cities\' welfare under local ensis.', '诸城民生由本地恩西维持。')),
           CC(le('C', 'Lagash and Umma prospered under Gutian overlords.', '拉格什与温马在库提宗主下繁荣。'), g('C', 'Held the kingship of the land until Utu-hengal.', '据全地之王权至乌图赫加尔。'),
              le('C', 'dedications by Gutian kings at Umma.', '库提诸王于温马之献辞。'), le('C', 'no Gutian works known.', '未见库提人之作。'),
              g('D', 'Reigns of one to seven years; Tirigan ruled forty days.', '在位一至七年；提里甘仅四十日。'), le('C', 'later tradition calls them oppressors.', '后世传说称之为压迫者。'))]
RT[UR3] = [CC(g('A', 'Canals and the Magan trade restored; standard weights.', '修复运河与马甘贸易；标准砝码。'), g('B', 'Defeated Puzur-Inshushinak and the Gutians\' successors.', '败普祖尔-因舒希纳克与库提人之后继者。'),
              g('A', 'The Code of Ur-Nammu, the oldest surviving law code.', '《乌尔-纳姆法典》，现存最古之法典。'), g('B', 'The ziggurat of Ur, the first great stepped temple.', '乌尔塔庙，首座大型阶梯神庙。'),
              g('A', 'Codified law and provinces under appointed ensis.', '成文法与由委任恩西治理之诸省。'), g('B', 'Law protecting the widow and the orphan; rations.', '保护寡妇孤儿之法律；配给制。')),
           CC(g('A', 'The bala system and Drehem\'s livestock centre; about 100,000 accounts.', '巴拉税制与德雷海姆牲畜中心；约十万件账目。'), g('A', 'Campaigns across the Zagros; Susa and the periphery held.', '远征扎格罗斯；据有苏萨与边地。'),
              g('A', 'Sumerian hymns and the scribal schools (edubba) shaped later literature.', '苏美尔赞美诗与书吏学校塑造后世文学。'), g('B', 'A standard calendar, weights and measures.', '标准历法与度量衡。'),
              g('A', 'Provinces, military governors and a uniform bookkeeping bureaucracy.', '诸省、军事总督与划一之簿记官僚体系。'), g('B', 'Ration system and labour records for state workers.', '国家劳工之配给制与劳动记录。')),
           CC(g('A', 'The redistributive economy at its fullest extent.', '再分配经济达于极盛。'), g('B', 'Shu-Sin\'s wall against the Amorites; Zagros wars.', '舒-辛防亚摩利人之城墙；扎格罗斯之战。'),
              g('B', 'Royal hymns and love songs of Shu-Sin.', '舒-辛之王室赞美诗与情歌。'), g('B', 'Standard calendar and accounting kept.', '保持标准历法与簿记。'),
              g('A', 'The provincial bureaucracy intact.', '行省官僚体系完好。'), g('B', 'Rations and labour records.', '配给与劳动记录。')),
           CC(g('D', 'Grain prices rose sixty-fold in the famine.', '饥荒中粮价上涨六十倍。'), g('D', 'Provinces broke away; Ur sacked by Elam.', '诸省脱离；乌尔为埃兰所洗劫。'),
              g('C', 'Sumerian scribal tradition continued.', '苏美尔书吏传统延续。'), ORD, g('D', 'Ishbi-Erra and the provinces defied the king.', '伊什比-埃拉与诸省违抗王命。'), g('D', 'Famine in Ur.', '乌尔之饥荒。'))]
RT[KISH] = [CC(EC, g('B', 'Enmebaragesi "made the land of Elam submit" (King List).', '王表称恩美巴拉格西“使埃兰之地臣服”。'), CU, CT, GC, SC),
            CC(EC, g('B', 'Mesilim\'s hegemony: he arbitrated between Lagash and Umma.', '麦西里姆之霸权：裁决拉格什与温马之争。'), g('C', 'Mesilim\'s mace head at Girsu.', '麦西里姆献于吉尔苏之权标头。'), CT, GC, SC),
            CC(EC, g('C', 'Defeated by Enshakushanna of Uruk.', '为乌鲁克之恩沙库珊纳所败。'), CU, CT, GC, SC)]
URK_R = [CC(EC, g('B', 'Enshakushanna sacked Kish; Uruk joined Ur.', '恩沙库珊纳洗劫基什；乌鲁克合并乌尔。'), CU, CT, GC, SC),
         CC(g('C', 'Tribute from the Sumerian cities.', '苏美尔诸城之贡赋。'), g('B', 'Lugalzagesi conquered Sumer from the Gulf to the Mediterranean (his claim).', '卢加尔扎克西征服苏美尔，自称疆域自海湾至地中海。'),
            g('C', 'The Nippur vase inscriptions of Lugalzagesi.', '卢加尔扎克西之尼普尔瓶铭文。'), CT, g('C', 'Rule through the conquered cities\' governors.', '借被征服诸城之总督统治。'), SC)]
URK2_R = [CC(EC, g('C', 'Held Uruk after Akkad.', '阿卡德之后守乌鲁克。'), CU, CT, GC, SC),
          CC(EC, g('B', 'Utu-hengal defeated the Gutian king Tirigan.', '乌图赫加尔败库提王提里甘。'), g('C', 'The victory stele of Utu-hengal.', '乌图赫加尔之胜利碑。'), CT,
             g('C', 'Appointed Ur-Nammu governor of Ur.', '任乌尔-纳姆为乌尔总督。'), SC)]
RT[UR1] = [CC(g('B', 'Royal Cemetery: gold, silver, lapis from Afghanistan and carnelian from the Indus.', '王陵：金、银、阿富汗青金石与印度河光玉髓。'), g('C', 'The Standard of Ur shows chariots and infantry.', '乌尔军旗绘战车与步兵。'),
              g('B', 'The Standard of Ur, the lyres and the Ram in a Thicket.', '乌尔军旗、竖琴与“灌木丛中的公羊”。'), g('B', 'Gold-working: the helmet of Meskalamdug.', '金器工艺：美斯卡拉姆杜格金盔。'), GC,
              g('C', 'Retainer burials beside the kings.', '王陵中之殉葬。')),
           CC(g('B', 'Long-distance trade through the Gulf continued.', '经海湾之长途贸易延续。'), g('C', 'Mesannepada claimed the kingship of Kish.', '美斯安尼帕达称基什之王。'),
              g('C', 'A\'annepada\'s temple at Tell al-Ubaid.', '阿安尼帕达之乌拜德丘神庙。'), CT, GC, SC)]
LAG1_R = [CC(EC, le('C', 'Lugalshaengur was ensi under Mesilim.', '卢加尔沙恩古尔为麦西里姆治下之恩西。'), CU, CT, GC, SC),
          CC(g('B', 'Temple estates of Girsu; Ur-Nanshe\'s ships from Dilmun.', '吉尔苏神庙庄园；乌尔-南什之船自迪尔蒙载木材。'), g('B', 'Eannatum defeated Umma and briefly held Uruk, Ur and Kish.', '安纳吐姆败温马，一度据有乌鲁克、乌尔与基什。'),
             g('B', 'The Stele of the Vultures and Ur-Nanshe\'s reliefs.', '鹫碑与乌尔-南什之浮雕。'), CT, g('B', 'The Girsu temple bureaucracy and Enmetena\'s treaties.', '吉尔苏神庙官僚体系与恩美铁那之条约。'), SC),
          CC(g('B', 'The Girsu archive of Lugalanda and Urukagina.', '卢加尔安达与乌鲁卡基那之吉尔苏档案。'), g('C', 'Lost Girsu to Lugalzagesi.', '吉尔苏失于卢加尔扎克西。'), CU, CT,
             g('B', 'Urukagina\'s reforms against officials\' exactions.', '乌鲁卡基那改革，禁官吏苛索。'), g('B', 'Reforms protecting widows and orphans.', '保护寡妇孤儿之改革。'))]
LAG2_R = [CC(EC, g('C', 'Held Lagash as Akkad fell.', '阿卡德衰落时守拉格什。'), CU, CT, GC, SC),
          CC(g('B', 'Gudea imported cedar, diorite and gold from Magan and Meluhha.', '古地亚自马甘与麦路哈输入雪松、闪长岩与黄金。'), g('C', 'Gudea\'s one campaign against Anshan.', '古地亚对安善之一次征伐。'),
             g('B', 'The Gudea cylinders and diorite statues.', '古地亚圆筒铭文与闪长岩雕像。'), CT, g('B', 'Temple building and a stable dynasty of governors.', '营建神庙，恩西王朝稳定。'), SC)]
RT[UMMA] = [CC(EC, g('C', 'Lost the Guedena to Eannatum.', '古埃丁纳失于安纳吐姆。'), CU, CT, GC, SC),
            CC(EC, g('B', 'Il retook the Guedena; Lugalzagesi sacked Girsu.', '伊勒夺回古埃丁纳；卢加尔扎克西洗劫吉尔苏。'), CU, CT, GC, SC)]
RT[ADAB] = [CC(le('C', 'an ordinary Sumerian city economy.', '一般苏美尔城市经济。'), le('C', 'no recorded wars.', '无战争记载。'), CU, CT, le('C', 'the rulers\' order is unknown.', '诸统治者次序不明。'), SC)]
MARI1_R = [CC(g('B', 'Toll on the Euphrates route between Sumer and Syria.', '征收苏美尔与叙利亚间幼发拉底河道之税。'), le('C', 'early kings known from statues.', '早期诸王仅见于雕像。'),
              g('B', 'Votive statues of Ebih-Il and Iku-Shamagan.', '埃比赫-伊勒与伊库-沙马甘之还愿雕像。'), CT, GC, SC),
           CC(g('B', 'Control of the Euphrates trade to Ebla and Emar.', '控制通往埃勃拉与埃马尔之幼发拉底河贸易。'), g('B', 'Iblul-Il took tribute from Ebla.', '伊布卢勒-伊勒向埃勃拉索贡。'),
              g('B', 'Palace-temple of Mari and its statues.', '马里之宫庙及其雕像。'), CT, GC, SC)]
MARI2_R = [CC(g('B', 'The Euphrates route reopened after Akkad.', '阿卡德之后重开幼发拉底河道。'), le('C', 'no recorded wars.', '无战争记载。'), g('B', 'The statue of Ishtup-Ilum.', '伊什图普-伊卢姆之雕像。'), CT, GC, SC),
           CC(g('B', 'Trade with Ur; a Mari princess at Ur\'s court.', '与乌尔通商；马里公主入乌尔宫廷。'), le('C', 'no recorded wars.', '无战争记载。'), g('B', 'The statue of Puzur-Ishtar.', '普祖尔-伊什塔尔之雕像。'), CT, GC, SC),
           CC(le('C', 'few records after Hanun-Dagan.', '汉农-达干之后记载甚少。'), le('C', 'no recorded wars.', '无战争记载。'), le('C', 'seals only.', '仅存印章。'), CT, le('C', 'the lists have lacunae.', '列表多有缺漏。'), SC)]
RT[EBLA] = [CC(g('B', 'Textile and metal trade; 140,000 sheep and goats; wealth equal to Sumer\'s great cities.', '纺织与金属贸易；羊十四万头；财富可比苏美尔大城。'), g('B', 'Won at Terqa with Nagar and Kish.', '联合纳加尔与基什胜于泰尔卡。'),
              g('B', 'The Ebla archive: bilingual Sumerian–Eblaite lists, the earliest Semitic texts.', '埃勃拉档案：苏美尔—埃勃拉双语词表，最早之闪米特语文献。'), CT,
              g('B', 'A vizier and thirteen dignitaries over a bureaucracy of 11,700.', '宰相与十三大臣统辖一万一千七百人之官僚体系。'), SC)]
RT[URKS] = [CC(le('C', 'copper from the highlands to the north.', '北部高地之铜。'), le('C', 'no recorded wars.', '无战争记载。'), g('B', 'The Urkesh lions, the earliest Hurrian text.', '乌尔卡什铜狮，最早之胡里安语文献。'), CT,
              le('C', 'a palace and court known from seals.', '王宫与宫廷仅见于印章。'), SC)]
RT[AWAN] = [CC(le('C', 'a highland economy with Susiana.', '高地经济连同苏西亚那。'), g('C', 'Elam and Warahshe fought Sargon and Rimush and lost.', '埃兰与瓦拉赫舍与萨尔贡、里木什交战而败。'), le('C', 'no Awan works known.', '未见阿万之作。'), CT, le('C', 'kings known from Akkad\'s inscriptions.', '诸王仅见于阿卡德铭文。'), SC),
            CC(le('C', 'the highlands without Susa.', '无苏萨之高地。'), g('C', 'Treaty with Naram-Sin as an ally.', '以盟友身份与纳拉姆辛立约。'), g('C', 'The treaty with Naram-Sin, the oldest Elamite document.', '与纳拉姆辛之条约，最古之埃兰语文献。'), CT, le('C', 'little known of the government.', '政府所知甚少。'), SC),
            CC(g('C', 'Booty from the raids on Akkad and Eshnunna.', '掠阿卡德与埃什努纳所得。'), g('B', 'Puzur-Inshushinak took Anshan, Eshnunna and Akkad.', '普祖尔-因舒希纳克取安善、埃什努纳与阿卡德。'),
             g('B', 'Linear Elamite inscriptions and the temple of Inshushinak.', '线形埃兰文铭文与因舒希纳克神庙。'), CT, g('C', 'Personal rule of a conqueror.', '征服者之个人统治。'), SC)]
if A2:
    RT[LUR] = [CC(g('A', 'The Uruk expansion: colonies and trade from Susa to the Euphrates and Anatolia.', '乌鲁克扩张：自苏萨至幼发拉底河与安纳托利亚之殖民点与贸易。'), le('C', 'city walls are later; little evidence of war.', '城墙为后起；战争证据甚少。'),
                  g('A', 'Monumental temples and cylinder-seal art copied across the Near East.', '纪念性神庙与滚印艺术为近东各地效仿。'),
                  g('S', 'Proto-cuneiform: the first writing, with bookkeeping and the potter\'s wheel.', '原始楔形文字：最早之文字，兼有簿记与陶轮。'),
                  g('B', 'Temple administration with accounts, seals and ration bowls.', '神庙行政，有账目、印章与配给碗。'), le('C', 'standard ration bowls point to dependent labour.', '标准配给碗显示依附劳动。'))]
if A1:
    RT[URK], RT[URK2], RT[LAG], RT[LAG2], RT[MARI], RT[MARI2] = URK_R, URK2_R, LAG1_R, LAG2_R, MARI1_R, MARI2_R
else:
    RT[URK], RT[LAG], RT[MARI] = URK_R + URK2_R, LAG1_R + LAG2_R, MARI1_R + MARI2_R
RSRC = {p: 'enwiki;' + CDR for p in ALL}
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
