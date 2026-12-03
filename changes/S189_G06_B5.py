"""S189 — S3-G06-B5: the southern Levant, Phoenicia and Philistia, c. 1100–332 BCE. PROPOSED 2026-11-17 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-17-S189-G06-B5.md. Template: changes/S188_G06_B4.py. West Asia Rules R1–R8 a (standards v1.51).

Batch (S184 plan): Edom (P00027), Moab (P00028), Ammon (P00037), Aram-Damascus (P00033), the United Kingdom of Israel (P00042), Israel
(P00056), Judah (P00057): notes rewritten, re-phased, rulers checked and sourced, dated attributes, per-phase measures and v2.1 ratings.
Adds under R3 a (two successive rulers named in contemporary records): Tyre, Sidon (Persian-era kingdom), Byblos, Arwad, Gaza, Ashkelon,
Ashdod, Ekron; Sidon under Abdi-Milkutti (D3). Tests: Gath (i4), Sidon before 701 (i4), Ashdod after 711 (D4).
Crosswalks: "Kingdom of Israel", "Kingdom of Judah", "Phoenicia" (composite), "Philistia" (composite).
Administrations (W10): none (every polity's land passes to Assyria, Babylon, Persia or Macedonia, all in the data).

Chronology: the kings of Israel and Judah after Thiele (the Thiele column of enwiki "Kings of Israel and Judah"; co-regencies kept as the
legacy rows had them); Tyre after enwiki "King of Tyre" (Menander in Josephus) and Josephus, Against Apion 1.156–158 for 573–532; Sidon and
Byblos after enwiki "King of Sidon" and "King of Byblos" (the Persian-era kings after Elayi's work, with her lower dates for Sidon noted);
Assyrian synchronisms from the annals (Tiglath-Pileser III's tribute list of 734, Sennacherib 701, Esarhaddon's list of 673).

Switches (recommendation first; see the report):
  D1 The United Kingdom of Israel (P00042, c. 1047–930): 'a' removed: R3 a (v1.51) asks for two successive rulers named in contemporary records
     and records a kingdom known only from the Bible as i4; no record of Saul, David or Solomon from their own time exists (the Tel Dan
     stele's "House of David", c. 840, names Judah's dynasty a century later); Judah and Israel keep their own starts (c. 930) and the united
     monarchy goes into Judah's note as traditional (nominal) start | 'b' (decided by Xuhui, 2026-11-17) kept as tier B under the I4 table
     (known mainly from later written tradition with some archaeological support), treated as Xia (P00009) is: one phase, no ruler rows
     (Saul, Ish-bosheth, David and Solomon go into the note), every uncertainty labelled; the R3 reading that admits it is carried to the
     roadmap for the next standards amendment.
  D2 Starts of Edom, Moab, Ammon and Aram-Damascus: 'a' by the start rules: Edom c. 845 (the revolt from Judah under Jehoram, Kings narrative,
     S49 rule 1; first record c. 803), Moab c. 900 (Kemosh-yat, Mesha's father, the first attested ruler, S49 rule 2), Ammon 853 (Baasha at
     Qarqar, the first record, S187 D1 a), Damascus c. 885 (Ben-Hadad I, the first king with events in Kings; Hezion and Tabrimmon are
     genealogy, S49 rule 3), the legacy dates as traditional (nominal) starts | 'b' keep the legacy starts (c. 1250, 1250, 1000, 1150).
  D3 Sidon under Abdi-Milkutti (c. 680–677): 'a' a polity of its own: the king who followed Sennacherib's appointee Tuba'lu allied with
     Sanduarri and resisted Esarhaddon for three years (own war, V3; S188 D2 a: a vassal king's own war counts from its year); nominal start 701
     | 'b' recorded i5_v1 (Sidon after 701 under a king set up by Sennacherib; the revolt as an Assyrian vassal's rising).
  D4 Ashdod after Sargon II's annexation (711): 'a' recorded i5_v1: Ashdod became an Assyrian province and the kings who reappear by 701
     (Mitinti, Ahimilki) ruled a vassal kingdom that Assyria restored alongside the province (Tadmor; Aster) | 'b' a second polity
     "Ashdod (701–c. 604)" linked by restoration_of (§3.3 criterion 1 not shown, S28).

Run from the repo root:  python changes/S189_G06_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4')
SW = {k: os.environ.get(f'S189_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S189')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
EDO, MOA, AMM, DAM, UNI, ISR, JUD = 'P00027', 'P00028', 'P00037', 'P00033', 'P00042', 'P00056', 'P00057'
ASY, NBE, ACH, MAC = 'P00026', 'P00082', 'P00085', 'P00078'
TAG = ('S3-G06-B5 (S189): ', 'S3-G06-B5（S189）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
TP1, OSG, AST, WBA, LSI, LED, LAM, LQA = ('oracc_tiglath_pileser_i_03', 'oracc_sargon_ii', 'aster_ashdod_jnes', 'wibilex_esarhaddon', 'livius_sidon',
                                         'livius_edomites', 'livius_ammon', 'livius_qarqar')
CMS, AEK, CAH, ELA, JAP, MZR, CLN, LAC, EJA, JNH = ('cojs_mesha_stele', 'archaeology_ekron_1998', 'cojs_ahiram', 'elayi_2006_chronology',
                                                   'josephus_against_apion', 'mazar_2010_united_monarchy', 'cline_david_solomon',
                                                   'livius_ashurbanipal_c', 'encjud_aram_damascus', 'janeh_2019_hofkalender')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17)
for args in [
        (TP1, 'Oracc RIAo, "Tiglath-pileser I 03" (Assur; read through a search extract)', 'https://oracc.museum.upenn.edu/riao/ria3/Q005928/html', DATE,
         'Read through a search extract: "I continued to the land Amurru (and) conquered the land Amurru in its entirety. I received the payment of Byblos, Sidon, (and) Arwad."'),
        (OSG, 'Assyrian Empire Builders (Oracc, UCL), "Sargon II, king of Assyria" (read through a search extract)', 'https://oracc.museum.upenn.edu/saao/aebp/essentials/kings/sargonii/index.html', DATE,
         'Read through a search extract: the annexation of the Philistine kingdom of Ashdod in 711 BC was successful.'),
        (AST, 'S. Z. Aster, "Ashdod in the Assyrian Period", Journal of Near Eastern Studies (offprint, lisa.biu.ac.il; read through a search extract)', 'https://lisa.biu.ac.il/sites/lisa/files/shared/Ashdod%20in%20the%20Assyrian%20Period%20Aster%20JNES%20Offprint.pdf', DATE,
         'Read through a search extract: after the destruction of 712 Ashdod functioned first successively and then concurrently as Assyrian province and vassal kingdom.'),
        (WBA, 'WiBiLex (Deutsche Bibelgesellschaft), "Asarhaddon" (die-bibel.de; read through a search extract)', 'https://www.die-bibel.de/stichwort/13973', DATE,
         'Read through a search extract: in his fourth year (677) Esarhaddon marched against Abdi-Milkuti of Sidon, who was beheaded; after 677 twelve kings of the coast (Arwad, Ekron, Ashdod, Ammon, Byblos, Gaza, Ashkelon, Judah, Moab, Samsimurruna, Tyre, Edom) supplied building materials for Nineveh.'),
        (LSI, 'Livius.org, "Sidon" (read through a search extract)', 'https://livius.org/articles/place/sidon', DATE,
         'Read through a search extract: Esarhaddon conquered Sidon in 677/676; the city was sacked and its king Abdilmilkutti forced to flee; for the first Greek authors "Sidon" was another word for Phoenicia.'),
        (LED, 'Livius.org, "Edomites" (read through a search extract)', 'https://livius.org/articles/people/edomites', DATE,
         'Read through a search extract: only during the reign of Jehoram (848–842) is Edom mentioned as autonomous; an Assyrian palace was excavated at Bozra; Edom was invaded by Nabonidus in 553.'),
        (LAM, 'Livius.org, "Ammon (kingdom)" (read through a search extract)', 'https://www.livius.org/articles/place/ammon-kingdom/', DATE,
         'Read through a search extract: Ammonite troops under king Baasha fought at Qarqar (853); Sanipu paid tribute to Tiglath-pileser III in 733 and his successor Pudu-il was a vassal of Sennacherib and Esarhaddon; Amminadab I was a contemporary of Ashurbanipal; the Tell Siran bottle (c. 600) names Amminadab II, son of Hissalel, son of Amminadab.'),
        (LQA, 'Livius.org, "Qarqar (853 BCE)" (read through a search extract)', 'https://www.livius.org/battle/qarqar-853-bce/', DATE,
         'Read through a search extract: the Kurkh Stela lists 2,000 chariots and 10,000 troops of Ahab the Israelite, 500 troops of Byblos and 200 troops of Matinu-Ba\'al of the city of Arvad among the coalition of 853.'),
        (CMS, 'Center for Online Judaic Studies, "Moabite Stone, c. 840 BCE" (read through a search extract)', 'https://cojs.org/moabite_stone-_c-_840_bce/', DATE,
         'Read through a search extract: "I am Mesha, son of Kemosh[-yatti], the king of Moab, the Dibonite. My father was king over Moab for thirty years, and I became king after my father"; Omri oppressed Moab many days.'),
        (AEK, 'Archaeology Magazine (Archaeological Institute of America), "Ekron identity confirmed" (January/February 1998; read through a search extract)', 'https://archive.archaeology.org/9801/abstracts/ekron.html', DATE,
         'Read through a search extract: the Tel Miqne inscription names Ekron and five of its rulers, two of whom are mentioned as kings in texts other than the Bible.'),
        (CAH, 'Center for Online Judaic Studies, "Sarcophagus of Ahirom, 10th century BCE" (read through a search extract)', 'https://cojs.org/sarcophagus_of_ahirom-_10th_century_bce/', DATE,
         'Read through a search extract: the inscription reads "Sarcophagus made by Ittobaal, son of Ahiram, king of Byblos, for Ahiram his father"; Ahiram likely ruled in the 10th century BCE.'),
        (ELA, 'J. Elayi, "An Updated Chronology of the Reigns of Phoenician Kings during the Persian Period (539–333 BCE)", Transeuphratène 32 (2006) (reference and review read through search extracts)', 'https://etana.org/node/9966', DATE,
         'Read through search extracts (the article\'s record on etana.org; A. Nunn\'s review in Abstracta Iranica): the study covers the kings of Sidon, Tyre, Byblos and Arwad; Baalshillem II\'s dated coins anchor the Sidonian chronology.'),
        (JAP, 'Josephus, Against Apion 1.154–160 (tr. W. Whiston; lexundria.com and the Perseus text)', 'https://lexundria.com/j_ap/1.156-1.159/wst', DATE,
         'Read: Nebuchadnezzar besieged Tyre for thirteen years under Ithobal; Baal reigned ten years; then judges (Ecnibalus two months, Chelbes ten months, Abbar three months, Mitgonus and Gerastratus six years); Balatorus reigned one year; the Tyrians fetched Merbalus from Babylon (four years) and then his brother Hirom (twenty years), in whose fourteenth year Cyrus took power.'),
        (MZR, 'A. Mazar, "Archaeology and the Biblical Narrative: The Case of the United Monarchy", in One God – One Cult – One Nation, BZAW 405 (2010) (academia.edu; read through a search extract)', 'https://www.academia.edu/2503754', DATE,
         'Read through a search extract: the mention of btdwd, "the house of David", as a title of Judah in the Tel Dan stele, probably erected by Hazael, should be given the weight it deserves; Shoshenq I\'s raid c. 925/920; the scope of the united monarchy remains debated.'),
        (CLN, 'E. H. Cline, "Did David and Solomon Exist?", The Bible and Interpretation (University of Arizona; read through a search extract)', 'https://bibleinterp.arizona.edu/articles/cline35709', DATE,
         'Read through a search extract: the Tel Dan stele, erected about 842 BCE, is the first and earliest extra-biblical textual attestation of the House of David; the existence of David and Solomon has been debated since the early 1990s.'),
        (LAC, 'Livius.org, ANET 295, "Aššurbanipal Cylinder C" (read through a search extract)', 'https://www.livius.org/sources/content/anet/295-assurbanipal-cylinder-c', DATE,
         'Read through a search extract: Iakinlu, king of Arvad, who had not submitted to any of the kings of my family, submitted and brought his daughter with a great dowry to Nineveh.'),
        (EJA, 'Encyclopaedia Judaica, "Aram-Damascus" (encyclopedia.com; read through a search extract)', 'https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/aram-damascus', DATE,
         'Read through a search extract: Rezon son of Eliada established the kingdom late in Solomon\'s rule (1 Kings 11); under the dynasty of Hezion, Tabrimmon and Ben-Hadad it rose to prominence; Hazael deposed the Ben-Hadad dynasty; Shalmaneser III defeated Damascus in 841 and 838.'),
        (JNH, 'Journal of Ancient Near Eastern History (2019), article on the Neo-Babylonian West (degruyterbrill.com, doi 10.1515/janeh-2019-0003; read through a search extract)', 'https://www.degruyterbrill.com/document/doi/10.1515/janeh-2019-0003', DATE,
         'Read through a search extract: unlike the Assyrian provinces, Nebuchadnezzar mentions the kings of, among others, Sidon, Tyre and Ashdod in the Hofkalender, a building inscription for his palace.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa'):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; hand points marked)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.tyre', 'Tyre', '推罗', 'Sour', '苏尔', 'LBN', '33.271', '35.196', 'Q82070', 'The island city of the kings of Tyre', '推罗诸王之岛城'),
        ('place.sidon', 'Sidon', '西顿', 'Saida', '赛达', 'LBN', '33.561', '35.376', 'Q163490', 'Phoenician port city, seat of the Eshmunazar and Baalshillem kings', '腓尼基港城，埃什穆纳扎尔与巴阿尔希勒姆诸王之都'),
        ('place.byblos', 'Byblos', '比布鲁斯', 'Jbeil', '朱拜勒', 'LBN', '34.124', '35.652', 'Q173532', 'Phoenician Gubla, seat of its kings', '腓尼基之古卜拉，其王之都'),
        ('place.arwad', 'Arwad', '阿尔瓦德', 'Arwad', '阿尔瓦德', 'SYR', '34.856', '35.858', 'Q377802', 'The island city of Arwad (Aradus) with its mainland towns', '阿尔瓦德（阿拉都斯）岛城，兼辖大陆诸镇'),
        ('place.gaza', 'Gaza', '加沙', 'Gaza', '加沙', 'PSE', '31.508', '34.46', 'Q47492', 'Philistine city, terminus of the Arabian caravan trade', '非利士城市，阿拉伯商路之终点'),
        ('place.ashkelon', 'Ashkelon', '亚实基伦', 'Tel Ashkelon', '阿什凯隆遗址', 'ISR', '31.662', '34.546', 'Q104664899', 'Philistine port city (ancient Ascalon)', '非利士港城（古阿斯卡隆）'),
        ('place.ashdod', 'Ashdod', '亚实突', 'Tel Ashdod', '阿什杜德遗址', 'ISR', '31.754', '34.662', 'Q122059851', 'Philistine city (ancient Azotus)', '非利士城市（古阿佐托斯）'),
        ('place.ekron', 'Ekron', '以革伦', 'Tel Miqne', '米克尼遗址', 'ISR', '31.778', '34.849', 'Q1323557', 'Philistine city at Tel Miqne (hand point, approximate)', '米克尼遗址之非利士城市（手定坐标，约略）'),
        ('place.tirzah', 'Tirzah', '得撒', 'Tell el-Farah (North)', '北法拉遗址', 'PSE', '32.287', '35.338', 'Q2002121', 'Royal city of Israel before Omri built Samaria (hand point, approximate)', '暗利建撒马利亚以前以色列之王城（手定坐标，约略）'),
        ('place.shechem', 'Shechem', '示剑', 'Tell Balata, Nablus', '纳布卢斯巴拉塔遗址', 'PSE', '32.214', '35.282', 'Q7951237', 'Where Jeroboam I was made king (1 Kings 12)', '耶罗波安一世受立为王之地（列王纪上12章）'),
]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.jerusalem', '31.779', '35.226', 'Q1218'), ('place.samaria', '32.276', '35.195', 'Q1757438'),
                            ('place.damascus', '33.513', '36.309', 'Q3766'), ('place.dibon', '31.499', '35.786', 'Q1019166'),
                            ('place.bozrah', '30.739', '35.607', 'Q4952895'), ('place.rabbath_ammon', '31.954', '35.934', 'Q3157009')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W,
               reason='coordinates and QID from the English Wikipedia API (Rabbath Ammon: hand point at the Amman Citadel, whose QID it takes) (S189)')
d.add_term('languages', id='lang.phoenician', en='Phoenician', zh='腓尼基语', parent='lang.semitic', note_en='The Canaanite language of Tyre, Sidon, Byblos and Arwad',
           note_zh='推罗、西顿、比布鲁斯与阿尔瓦德之迦南语', level='language', iso639_3='phn', glottocode='phoe1239', wikidata='Q36734', source=W)
d.add_term('languages', id='lang.philistine', en='Philistine', zh='非利士语', parent='', note_en='The language of the Philistine cities, known from short inscriptions and names; unclassified (Iron Age texts are in a local Canaanite script); no ISO 639-3 or Glottolog code',
           note_zh='非利士诸城之语言，仅从短铭与人名可知；未分类（铁器时代文本用本地迦南文字）；无ISO 639-3或Glottolog代码', level='language', wikidata='Q2230924', source=W)
d.add_term('ethnic_groups', id='eth.philistine', en='Philistine', zh='非利士', parent='', note_en='The people of the five Philistine cities of the southern coastal plain, of Aegean origin in part',
           note_zh='南部沿海平原非利士五城之民，部分源自爱琴海地区', level='people', wikidata='Q193776', source=W)

# ------------------------------------------------------------------ 1. D1: the United Kingdom of Israel
UM_EN = ('the united monarchy of Saul, David and Solomon (c. 1047–930 BCE in the Books of Samuel and Kings) has no record from its own time: '
         'the Tel Dan stele (c. 840) names Judah\'s dynasty as the "House of David" a century later, and the extent of David\'s and Solomon\'s '
         'kingdom is debated (Finkelstein\'s low chronology against Mazar\'s modified traditional chronology)')
UM_ZH = ('扫罗、大卫与所罗门之统一王国（撒母耳记与列王纪所载约前1047—前930年）无同时代记载：但丘石碑（约前840年）于一个世纪后称犹大王朝为“大卫家”，'
         '大卫与所罗门王国之范围有争议（芬克尔斯坦之低年代说与马扎尔之修正传统年代说）')
if A1:
    d.remove_polity(UNI, reason_en='Removed under R3 a (standards v1.51): a kingdom of the Iron Age Levant needs two successive rulers named in contemporary records, and one known only from the Bible is i4; ' + UM_EN + '; recorded in the notes of Israel (P00056) and Judah (P00057) (S189 D1 a)',
                    reason_zh='依R3 a（标准v1.51）删除：铁器时代黎凡特之王国须有同时代记载所载之相继两王，仅见于圣经者为i4；' + UM_ZH + '；记于以色列（P00056）与犹大（P00057）之注（S189 D1 a）',
                    source='enwiki;' + MZR + ';' + CLN)
    d.delete_term('places', 'place.gibeah', reason='unused after the removal of the united monarchy (P00042; V12) (S189 D1 a)', source=W)

# ------------------------------------------------------------------ 2. adds (S184 C057, C067, C058, C068, C049–C052; R3 a; D3, D4)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Tyre (C057)
TYR = add('tyre', {'evidence_tier': 'A', 'present_day_codes': 'LBN', 'name_en': 'Tyre', 'name_zh': '推罗', 'enwiki': 'Tyre, Lebanon', 'wikidata': 'Q82070',
                   'founder_en': 'Abibaal', 'founder_zh': '阿比巴勒'},
          [SP(-993, -332, 'enwiki;' + JAP,
              'S184 C057 (R3 a). The Phoenician kingdom of the island city of Tyre. Starts c. 993 BCE with Abibaal, the first king of the Tyrian king list that Menander of Ephesus drew from the city\'s annals (Josephus, Against Apion 1.116–127; S49 rule 2: a reliable king list); his son Hiram I (980–947) traded with Solomon. Its kings were "kings of the Sidonians" and ruled Sidon until 701 (Ithobaal I, Luli). Under Ithobaal I and Pygmalion Tyre founded Kition and Carthage (traditionally 814). It paid tribute to Assyria from Ashurnasirpal II but kept its kings and made its own wars: Luli withstood Shalmaneser V and revolted against Sennacherib (701), when Sidon and the mainland were lost; Baal I made a treaty with Esarhaddon and later revolted. Ithobaal III withstood Nebuchadnezzar II for thirteen years (586–573); under Babylon Baal II, a board of judges (shoftim) and kings fetched from Babylon, princes of the house (investiture), ruled. Under Persia its kings kept their dynasty, coinage and fleet. Ends in 332 BCE, when Alexander took the island city after a seven-month siege. Two successive rulers in contemporary records: Hiram II and Mattan II (Tiglath-Pileser III, 738–730). Reigns after enwiki\'s "King of Tyre" and Josephus. ' + T_A[0] + 'first contemporary record c. 877 (Ashurnasirpal II\'s tribute of Tyre); Ba\'li-manzer (Baal-Eser II) in Shalmaneser III\'s annals (841).',
              'S184 C057（R3 a）。推罗岛城之腓尼基王国。约前993年为始，以阿比巴勒为首，即以弗所之米南德据城邦年鉴所编推罗王表之首王（约瑟夫斯《驳阿皮翁》1.116—127；S49第2条：可靠之王表）；其子希兰一世（前980—前947年）与所罗门通商。其王称“西顿人之王”，至前701年兼治西顿（谒巴力一世、卢里）。谒巴力一世与皮格马利翁时推罗建基提翁与迦太基（传统定为前814年）。自亚述纳西尔帕二世起向亚述纳贡，然仍有其王，自行征战：卢里抵御沙尔马那塞尔五世，又反辛那赫里布（前701年），是年失西顿与大陆；巴力一世与以撒哈顿立约，后亦起事。谒巴力三世抵御尼布甲尼撒二世十三年（前586—前573年）；巴比伦时巴力二世、士师（shoftim）会议与自巴比伦迎回之王（本家王子：属册封）相继治理。波斯时其王保有王朝、钱币与舰队。前332年止：亚历山大围城七月取岛城。同时代记载所载相继两王：希兰二世与马坦二世（提格拉-帕拉萨尔三世，前738—前730年）。在位年代依英文维基“推罗国王”与约瑟夫斯。' + T_A[1] + '最早同时代记载约为前877年（亚述纳西尔帕二世所受推罗之贡）；沙尔马那塞尔三世年代记载巴力-曼泽尔（巴力-埃泽尔二世，前841年）。', cert='disputed', ep='')],
          [P(-993, -878, 'Abibaal and Hiram I\'s house', '阿比巴勒与希兰一世一系',
             'From Abibaal (c. 993 BCE): Hiram I\'s cedar trade with Jerusalem and the temple of Melqart, his successors and the four brothers, until Ithobaal I (878 BCE).',
             '自阿比巴勒（约前993年）起：希兰一世与耶路撒冷之雪松贸易及麦勒卡特神庙，其后继者与四兄弟相继，至谒巴力一世（前878年）止。'),
           P(-878, -785, 'Ithobaal I to Pygmalion', '谒巴力一世至皮格马利翁',
             'From Ithobaal I (878 BCE): the alliance with Israel, tribute to Ashurnasirpal II and Shalmaneser III (841), the foundation of Kition and Carthage, until the end of Pygmalion\'s reign (785 BCE).',
             '自谒巴力一世（前878年）起：与以色列结盟，向亚述纳西尔帕二世与沙尔马那塞尔三世纳贡（前841年），建基提翁与迦太基，至皮格马利翁统治终（前785年）止。'),
           P(-785, -701, 'Tyre under the Assyrian tributary kings', '亚述纳贡时期诸王',
             'From the end of Pygmalion\'s reign (785 BCE): a gap in the king list, Hiram II and Mattan II\'s tribute to Tiglath-Pileser III, Luli\'s resistance to Shalmaneser V and his recovery of Cyprus, until Sennacherib\'s campaign (701 BCE).',
             '自皮格马利翁统治终（前785年）起：王表有缺，希兰二世与马坦二世向提格拉-帕拉萨尔三世纳贡，卢里抵御沙尔马那塞尔五世并收复塞浦路斯，至辛那赫里布之远征（前701年）止。'),
           P(-701, -573, 'The island kingdom', '岛国时期',
             'From Sennacherib\'s campaign (701 BCE): Sidon and the mainland lost, Baal I\'s treaty with Esarhaddon and revolt, Egypt\'s influence after Assyria, and Ithobaal III\'s thirteen-year resistance to Nebuchadnezzar II, until the end of the siege (573 BCE).',
             '自辛那赫里布之远征（前701年）起：失西顿与大陆，巴力一世与以撒哈顿立约及起事，亚述之后埃及之影响，谒巴力三世抵御尼布甲尼撒二世十三年，至围城终（前573年）止。'),
           P(-573, -539, 'Tyre under Babylon', '巴比伦时期',
             'From the end of the siege (573 BCE): Baal II, the judges (shoftim), Merbal and Hiram III fetched from Babylon, until Cyrus II took Babylon (539 BCE).',
             '自围城终（前573年）起：巴力二世，士师（shoftim），自巴比伦迎回之梅尔巴勒与希兰三世，至居鲁士二世取巴比伦（前539年）止。'),
           P(-539, -332, 'Tyre under Persia', '波斯时期',
             'From Cyrus II\'s conquest of Babylon (539 BCE): kings with their own coinage and fleet serving the Persian navy, a short capture by Evagoras of Salamis, until Alexander\'s siege (332 BCE).',
             '自居鲁士二世取巴比伦（前539年）起：诸王自铸钱币，舰队服役于波斯海军，萨拉米斯之埃瓦戈拉斯一度攻取，至亚历山大围城（前332年）止。')],
          'enwiki;' + JAP, TAG[0] + 'S184 C057 added (R3 a)')

# --- Sidon under Abdi-Milkutti (D3)
SDA = None
SDA_EN = ('After Sennacherib\'s campaign (701) Sidon was taken from the Tyrian king Luli and given a king of its own, Tuba\'lu (Ethbaal), whom '
          'Sennacherib set on the throne; his successor Abdi-Milkutti, during Esarhaddon\'s war of succession, swore an alliance with Sanduarri '
          'of Kundu and Sissu and rose against Assyria; Esarhaddon besieged Sidon, took and destroyed it (677), beheaded the king and made its '
          'land a province (Kar-Esarhaddon). ')
SDA_ZH = ('辛那赫里布远征（前701年）后，西顿脱离推罗王卢里，另立其王：辛那赫里布所立之图巴卢（谒巴力）；其后继者阿卜迪-米尔库提于以撒哈顿争位之战时，'
          '与昆杜与西苏之桑杜阿里盟誓，起兵反亚述；以撒哈顿围西顿，取而毁之（前677年），斩其王，以其地为行省（卡尔-以撒哈顿）。')
if A3:
    SDA = add('sda', {'evidence_tier': 'A', 'present_day_codes': 'LBN', 'name_en': 'Sidon', 'name_zh': '西顿', 'qualifier_en': 'Abdi-Milkutti',
                      'qualifier_zh': '阿卜迪-米尔库提', 'enwiki': 'Abdi-Milkutti', 'wikidata': 'Q308132', 'founder_en': 'Abdi-Milkutti', 'founder_zh': '阿卜迪-米尔库提'},
              [SP(-680, -677, 'enwiki;' + WBA + ';' + LSI, 'Sidon in revolt against Assyria. ' + SDA_EN + 'A polity from Abdi-Milkutti\'s accession and revolt (c. 680): his three-year war is the city\'s own (V3), as a vassal king\'s own war counts from its year (S188 D2 a); Tuba\'lu, Sennacherib\'s appointee, fails V1. Nominal start: 701 BCE (Tuba\'lu set on the throne by Sennacherib). Two successive rulers in contemporary records: Tuba\'lu and Abdi-Milkutti (S189 D3 a). ' + T_A[0] + 'first contemporary record 677 (Esarhaddon\'s Nineveh prism and chronicle).',
                  '反亚述之西顿。' + SDA_ZH + '自阿卜迪-米尔库提即位起兵（约前680年）起为政权：其三年之战为本城自主之战（V3），附庸之王之自主战争自其年起计（S188 D2 a）；辛那赫里布所立之图巴卢不符V1。名义起始：前701年（辛那赫里布立图巴卢为王）。同时代记载所载相继两王：图巴卢与阿卜迪-米尔库提（S189 D3 a）。' + T_A[1] + '最早同时代记载为前677年（以撒哈顿尼尼微棱柱与编年史）。', cert='probable', ep='')],
              [P(-680, -677, 'The revolt of Abdi-Milkutti', '阿卜迪-米尔库提之叛',
                 'The whole polity: from Abdi-Milkutti\'s accession and alliance with Sanduarri (c. 680 BCE), the three-year siege by Esarhaddon, until the fall and destruction of Sidon (677 BCE).',
                 '政权全期：自阿卜迪-米尔库提即位并与桑杜阿里结盟（约前680年）起，以撒哈顿围城三年，至西顿陷落被毁（前677年）止。')],
              'enwiki;' + WBA, TAG[0] + 'Sidon under Abdi-Milkutti added (D3 a)')

# --- Sidon, the Persian-era kingdom (C067)
SDP = add('sdp', {'evidence_tier': 'A', 'present_day_codes': 'LBN', 'name_en': 'Sidon', 'name_zh': '西顿', 'qualifier_en': 'Eshmunazar and Baalshillem dynasties',
                  'qualifier_zh': '埃什穆纳扎尔与巴阿尔希勒姆王朝', 'enwiki': 'Sidon', 'wikidata': 'Q163490', 'founder_en': 'Eshmunazar I', 'founder_zh': '埃什穆纳扎尔一世'},
          [SP(-575, -346, 'enwiki;' + ELA + ';' + JNH,
              'S184 C067 (R3 a). The kingdom of Sidon restored after the Assyrian province: a king of Sidon appears among the kings in Nebuchadnezzar II\'s Hofkalender (c. 570) and Eshmunazar I, priest of Astarte, founded the dynasty whose sarcophagi and temple inscriptions name Tabnit I, Eshmunazar II (the Persian king granted him Dor and Joppa), Bodashtart and Yatonmilk; after a break the Baalshillem dynasty ruled with dated coins, and Abdashtart I (Straton I) dealt with Athens. A new polity, not a later span of Sidon under Abdi-Milkutti: about a century of Assyrian and Babylonian rule and no tie between the houses (§3.3). Starts c. 575 BCE with Eshmunazar I (dates after enwiki; Elayi puts the Eshmunazar dynasty about seventy years lower). Ends in 346 BCE: Tennes (Tabnit II) led the Phoenician revolt against Artaxerxes III (351), Sidon was taken and burned, and the Persians installed Evagoras II, a Cypriot prince from outside the house (V1). Nominal end: 333 BCE (Abdashtart II, king under Persia from 342, deposed by Alexander). ' + T_A[0] + 'first contemporary record c. 570 (Nebuchadnezzar II\'s Hofkalender naming the king of Sidon); the Eshmunazar inscriptions from the late 6th century.',
              'S184 C067（R3 a）。亚述行省之后复立之西顿王国：尼布甲尼撒二世之《宫廷名录》（约前570年）列有西顿王，阿斯塔特祭司埃什穆纳扎尔一世开创王朝，其石棺与神庙铭文载塔布尼特一世、埃什穆纳扎尔二世（波斯王赐以多珥与约帕）、博达什塔特与亚通米尔克；中断之后巴阿尔希勒姆王朝统治，有纪年钱币，阿卜达什塔特一世（斯特拉同一世）与雅典往来。为新政权，非阿卜迪-米尔库提治下西顿之后续一段：亚述与巴比伦统治约一个世纪，两家无关联（§3.3）。约前575年为始，以埃什穆纳扎尔一世为首（年代依英文维基；埃拉伊将埃什穆纳扎尔王朝定晚约七十年）。前346年止：坦内斯（塔布尼特二世）领导腓尼基人反阿尔塔薛西斯三世（前351年），西顿被攻陷焚毁，波斯人立塞浦路斯王子埃瓦戈拉斯二世，系外来者（V1）。名义终止：前333年（阿卜达什塔特二世，自前342年于波斯治下为王，为亚历山大所废）。' + T_A[1] + '最早同时代记载约为前570年（尼布甲尼撒二世《宫廷名录》载西顿王）；埃什穆纳扎尔诸铭文属前6世纪末。', cert='disputed', ep='')],
          [P(-575, -539, 'Eshmunazar I and Tabnit I', '埃什穆纳扎尔一世与塔布尼特一世',
             'From Eshmunazar I (c. 575 BCE): the kingdom restored under Babylon, the temple of Eshmun and Tabnit I\'s reign, until Cyrus II took Babylon (539 BCE).',
             '自埃什穆纳扎尔一世（约前575年）起：巴比伦治下复国，埃什蒙神庙，塔布尼特一世在位，至居鲁士二世取巴比伦（前539年）止。'),
           P(-539, -479, 'Eshmunazar II to Tetramnestos', '埃什穆纳扎尔二世至特特拉姆涅斯托斯',
             'From Eshmunazar II (539 BCE): the regency of Amoashtart, Dor and Joppa granted by the Persian king, Bodashtart\'s temples and the Sidonian fleet at Salamis (480), until the end of the Eshmunazar dynasty (479 BCE).',
             '自埃什穆纳扎尔二世（前539年）起：阿莫阿什塔特摄政，波斯王赐多珥与约帕，博达什塔特修神庙，西顿舰队参与萨拉米斯海战（前480年），至埃什穆纳扎尔王朝终（前479年）止。'),
           P(-479, -346, 'The Baalshillem dynasty and Tennes', '巴阿尔希勒姆王朝与坦内斯',
             'From the end of the Eshmunazar dynasty (479 BCE): kings little known until Baalshillem I, the first dated coins under Baalshillem II, Abdashtart I\'s ties with Athens, until Tennes\' revolt and the fall of Sidon (346 BCE).',
             '自埃什穆纳扎尔王朝终（前479年）起：诸王少为人知，至巴阿尔希勒姆一世，巴阿尔希勒姆二世始有纪年钱币，阿卜达什塔特一世与雅典往来，至坦内斯之叛与西顿陷落（前346年）止。')],
          'enwiki;' + ELA, TAG[0] + 'S184 C067 added (R3 a)')

# --- Byblos (C058)
BYB = add('byb', {'evidence_tier': 'A', 'present_day_codes': 'LBN', 'name_en': 'Byblos', 'name_zh': '比布鲁斯', 'enwiki': 'Byblos', 'wikidata': 'Q173532',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-1100, -333, 'enwiki;' + TP1 + ';' + CAH,
              'S184 C058 (R3 a). The Phoenician city-kingdom of Byblos (Gubla). The Bronze Age kingdom of the Amarna letters (Rib-Hadda) was an Egyptian vassal filtered under R2 a; the Iron Age kingdom starts c. 1100 BCE, its first record after the Bronze Age collapse: Tiglath-Pileser I received the payment of Byblos, Sidon and Arwad (S187 D1 a: a kingdom recorded before its first named ruler starts at its first contemporary record); Zakar-Baal is its king in the Story of Wenamun (c. 1075). The royal inscriptions of the 10th century, the earliest in the Phoenician alphabet, name Ahiram, his son Ittobaal, Yehimilk, Abibaal (on a statue of Shoshenq I) and Elibaal (on a bust of Osorkon I). Tributary to Assyria from Ashurnasirpal II and to Babylon, it kept its kings; under Persia its kings struck coins. Ends in 333 BCE, when Aynel (Enylos) submitted to Alexander and sent his ships to the siege of Tyre (V3). Nominal end: c. 330 BCE (Aynel kept his throne under Alexander). Two successive rulers in contemporary records: Ahiram and Ittobaal (the sarcophagus). ' + T_A[0] + 'first contemporary record c. 1100 (Tiglath-Pileser I\'s inscription); royal inscriptions from c. 1000.',
              'S184 C058（R3 a）。比布鲁斯（古卜拉）之腓尼基城邦王国。阿马尔纳书信时期之青铜时代王国（里布-哈达）为埃及附庸，依R2 a过滤；铁器时代王国约前1100年为始，即青铜时代崩溃后之首见记载：提格拉-帕拉萨尔一世受比布鲁斯、西顿与阿尔瓦德之贡（S187 D1 a：首位具名统治者之前已有记载之王国，以最早同时代记载为始）；《温阿蒙历险记》（约前1075年）载其王扎卡尔-巴阿尔。10世纪之王室铭文为最早之腓尼基字母铭文，载阿希拉姆、其子伊托巴阿尔、耶希米尔克、阿比巴阿尔（舍顺克一世雕像）与埃利巴阿尔（奥索尔孔一世胸像）。自亚述纳西尔帕二世起向亚述、后向巴比伦纳贡，仍有其王；波斯时其王铸币。前333年止：艾恩埃勒（埃尼洛斯）降亚历山大，遣舰助围推罗（V3）。名义终止：约前330年（艾恩埃勒于亚历山大治下保有王位）。同时代记载所载相继两王：阿希拉姆与伊托巴阿尔（石棺）。' + T_A[1] + '最早同时代记载约为前1100年（提格拉-帕拉萨尔一世铭文）；王室铭文始于约前1000年。', cert='disputed', ep='')],
          [P(-1100, -1000, 'Byblos after the Bronze Age', '青铜时代之后之比布鲁斯',
             'From its first record after the Bronze Age collapse (c. 1100 BCE): tribute to Tiglath-Pileser I and Zakar-Baal\'s dealings with Wenamun, until Ahiram (c. 1000 BCE).',
             '自青铜时代崩溃后之首见记载（约前1100年）起：向提格拉-帕拉萨尔一世纳贡，扎卡尔-巴阿尔与温阿蒙之往来，至阿希拉姆（约前1000年）止。'),
           P(-1000, -900, 'The kings of the royal inscriptions', '王室铭文时期诸王',
             'From Ahiram (c. 1000 BCE): the sarcophagus and building inscriptions of Ittobaal, Yehimilk, Abibaal and Elibaal and gifts from the Egyptian kings, until Shipitbaal I (c. 900 BCE).',
             '自阿希拉姆（约前1000年）起：伊托巴阿尔、耶希米尔克、阿比巴阿尔与埃利巴阿尔之石棺与营建铭文，埃及诸王之赠礼，至希皮特巴阿尔一世（约前900年）止。'),
           P(-900, -740, 'Byblos and the Assyrian advance', '亚述东来时期',
             'From Shipitbaal I (c. 900 BCE): tribute to Ashurnasirpal II, troops at Qarqar (853) and kings unknown for a century, until Tiglath-Pileser III\'s tributary Shipitbaal II (c. 740 BCE).',
             '自希皮特巴阿尔一世（约前900年）起：向亚述纳西尔帕二世纳贡，派兵赴卡尔卡尔（前853年），诸王百年不详，至提格拉-帕拉萨尔三世之纳贡者希皮特巴阿尔二世（约前740年）止。'),
           P(-740, -539, 'Byblos under Assyria and Babylon', '亚述与巴比伦时期',
             'From Shipitbaal II (c. 740 BCE): Urumilki\'s tribute to Sennacherib, Milkiasaph under Esarhaddon and Ashurbanipal, and Babylonian rule, until Cyrus II took Babylon (539 BCE).',
             '自希皮特巴阿尔二世（约前740年）起：乌鲁米尔基向辛那赫里布纳贡，米尔基阿萨夫于以撒哈顿与亚述巴尼拔时在位，巴比伦统治，至居鲁士二世取巴比伦（前539年）止。'),
           P(-539, -333, 'Byblos under Persia', '波斯时期',
             'From Cyrus II\'s conquest of Babylon (539 BCE): Yehawmilk\'s stele for the Lady of Byblos, the coin-striking kings Elpaal, Ozbaal and Urimilk III, until Aynel\'s submission to Alexander (333 BCE).',
             '自居鲁士二世取巴比伦（前539年）起：耶哈乌米尔克为比布鲁斯女神立碑，铸币之王埃尔帕阿尔、奥兹巴阿尔与乌里米尔克三世，至艾恩埃勒降亚历山大（前333年）止。')],
          'enwiki;' + TP1, TAG[0] + 'S184 C058 added (R3 a)')

# --- Arwad (C068)
ARW = add('arw', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Arwad', 'name_zh': '阿尔瓦德', 'enwiki': 'Arwad', 'wikidata': 'Q377802',
                  'founder_en': '', 'founder_zh': ''},
          [SP(-1100, -333, 'enwiki;' + TP1 + ';' + LAC,
              'S184 C068 (R3 a). The Phoenician island kingdom of Arwad (Aradus) with its mainland towns. Starts c. 1100 BCE, its first record after the Bronze Age collapse: Tiglath-Pileser I received its payment and sailed in its ships (S187 D1 a). Mattan-baal sent 200 troops to Qarqar (853); Abdi-li\'ti paid tribute to Sennacherib (701) and Mattan-baal II to Esarhaddon; Yakinlu, who "had not submitted to the kings" of Assyria, submitted to Ashurbanipal, who chose his son Azi-baal among his sons (a prince of the house: investiture). Under Persia its kings struck coins and led their fleet (Maharbaal at Salamis, 480). Ends in 333 BCE, when Gerostratos and his son Straton submitted to Alexander and sent their ships to the siege of Tyre (V3). Nominal end: c. 330 BCE (the kingship continued under Alexander). Two successive rulers in contemporary records: Yakinlu and Azi-baal (Ashurbanipal\'s annals). ' + T_A[0] + 'first contemporary record c. 1100 (Tiglath-Pileser I\'s inscription); Mattan-baal at Qarqar (853).',
              'S184 C068（R3 a）。阿尔瓦德（阿拉都斯）岛国及其大陆诸镇之腓尼基王国。约前1100年为始，即青铜时代崩溃后之首见记载：提格拉-帕拉萨尔一世受其贡并乘其船（S187 D1 a）。马坦-巴阿尔遣兵二百赴卡尔卡尔（前853年）；阿卜迪-利提向辛那赫里布纳贡（前701年），马坦-巴阿尔二世向以撒哈顿纳贡；“未曾臣服”亚述诸王之亚金卢臣服于亚述巴尼拔，亚述巴尼拔于其诸子中择阿齐-巴阿尔（本家王子：属册封）。波斯时其王铸币并统率舰队（马哈尔巴阿尔参与萨拉米斯海战，前480年）。前333年止：格罗斯特拉托斯与其子斯特拉同降亚历山大，遣舰助围推罗（V3）。名义终止：约前330年（王位于亚历山大治下延续）。同时代记载所载相继两王：亚金卢与阿齐-巴阿尔（亚述巴尼拔年代记）。' + T_A[1] + '最早同时代记载约为前1100年（提格拉-帕拉萨尔一世铭文）；马坦-巴阿尔见于卡尔卡尔（前853年）。', cert='disputed', ep='')],
          [P(-1100, -853, 'Arwad before Qarqar', '卡尔卡尔之前之阿尔瓦德',
             'From its first record after the Bronze Age collapse (c. 1100 BCE): the ships that carried Tiglath-Pileser I and tribute to Ashurnasirpal II, until Mattan-baal\'s troops at Qarqar (853 BCE).',
             '自青铜时代崩溃后之首见记载（约前1100年）起：载提格拉-帕拉萨尔一世之船，向亚述纳西尔帕二世纳贡，至马坦-巴阿尔之军赴卡尔卡尔（前853年）止。'),
           P(-853, -701, 'From Qarqar to Sennacherib', '自卡尔卡尔至辛那赫里布',
             'From the battle of Qarqar (853 BCE): Mattan-baal\'s contingent against Shalmaneser III, tribute to Tiglath-Pileser III, until Abdi-li\'ti\'s tribute to Sennacherib (701 BCE).',
             '自卡尔卡尔之战（前853年）起：马坦-巴阿尔之军抗沙尔马那塞尔三世，向提格拉-帕拉萨尔三世纳贡，至阿卜迪-利提向辛那赫里布纳贡（前701年）止。'),
           P(-701, -539, 'Arwad under Assyria and Babylon', '亚述与巴比伦时期',
             'From Sennacherib\'s campaign (701 BCE): Mattan-baal II, Yakinlu\'s submission to Ashurbanipal and his sons, and Babylonian rule, until Cyrus II took Babylon (539 BCE).',
             '自辛那赫里布之远征（前701年）起：马坦-巴阿尔二世，亚金卢臣服于亚述巴尼拔及其诸子，巴比伦统治，至居鲁士二世取巴比伦（前539年）止。'),
           P(-539, -333, 'Arwad under Persia', '波斯时期',
             'From Cyrus II\'s conquest of Babylon (539 BCE): kings with their own coinage, the fleet at Salamis and the Phoenician council at Tripolis, until Gerostratos\' submission to Alexander (333 BCE).',
             '自居鲁士二世取巴比伦（前539年）起：诸王自铸钱币，舰队参与萨拉米斯海战，腓尼基诸城于的黎波里共议，至格罗斯特拉托斯降亚历山大（前333年）止。')],
          'enwiki;' + LAC, TAG[0] + 'S184 C068 added (R3 a)')

# --- the Philistine cities (C049–C052)
PHL_EN = ('The Philistine cities had kings in the Iron Age, but no record names one before Tiglath-Pileser III\'s campaign of 734, so each city starts '
          'at its first contemporary record (S187 D1 a); the five lords of the Bible are in the note. ')
PHL_ZH = ('非利士诸城于铁器时代各有其王，然提格拉-帕拉萨尔三世前734年之远征以前未见记载其王者，故各城以其最早同时代记载为始（S187 D1 a）；圣经所载五城首领记于注。')
GAZ = add('gaz', {'evidence_tier': 'A', 'present_day_codes': 'PSE', 'name_en': 'Gaza', 'name_zh': '加沙', 'enwiki': 'Gaza City', 'wikidata': 'Q47492',
                  'founder_en': 'Hanunu', 'founder_zh': '哈努努'},
          [SP(-734, -604, 'enwiki;' + WBA + ';' + JNH,
              'S184 C049 (R3 a). The Philistine kingdom of Gaza, terminus of the Arabian caravan trade. ' + PHL_EN + 'Starts in 734 BCE, when Hanunu fled to Egypt before Tiglath-Pileser III and was then reinstated as a tributary; he joined the Egyptian army at Raphia against Sargon II (720) and was carried off to Assur; Sil-Bel was king from 701 to after 667, receiving Judahite towns from Sennacherib. Ends c. 604 BCE with Nebuchadnezzar II\'s campaign in Philistia (disputed: the city may have passed between Egypt and Babylon from 609). Nominal end: c. 570 BCE (a king of Gaza among the kings at Nebuchadnezzar II\'s court). Two successive rulers in contemporary records: Hanunu and Sil-Bel (with an unnamed king between them). Traditional (nominal) start: c. 1150 BCE (Philistine settlement; Gaza among the five cities of the Philistine lords in the Bible). ' + T_A[0] + 'first contemporary record 734 (Tiglath-Pileser III\'s annals).',
              'S184 C049（R3 a）。加沙之非利士王国，阿拉伯商路之终点。' + PHL_ZH + '前734年为始：哈努努于提格拉-帕拉萨尔三世之前逃往埃及，后复位为纳贡者；其于拉菲亚与埃及军共抗萨尔贡二世（前720年），被押往亚述城；西勒-贝勒自前701年至前667年以后为王，受辛那赫里布所赐犹大诸城。约前604年止：尼布甲尼撒二世征非利士（有争议：自前609年起或于埃及与巴比伦之间易手）。名义终止：约前570年（尼布甲尼撒二世宫廷诸王中有加沙王）。同时代记载所载相继两王：哈努努与西勒-贝勒（其间有一未具名之王）。传统（名义）起始：约前1150年（非利士人定居；圣经所载非利士首领五城之一）。' + T_A[1] + '最早同时代记载为前734年（提格拉-帕拉萨尔三世年代记）。', cert='disputed', sp='', ep='circa')],
          [P(-734, -604, 'Hanunu and Sil-Bel', '哈努努与西勒-贝勒',
             'The whole polity: from Hanunu\'s flight and return (734 BCE), the battle of Raphia (720), Sil-Bel\'s long reign as Assyria\'s tributary and the Egyptian and Babylonian wars, until Nebuchadnezzar II\'s campaign in Philistia (c. 604 BCE).',
             '政权全期：自哈努努出逃与复位（前734年）起，拉菲亚之战（前720年），西勒-贝勒作为亚述纳贡者长期在位，埃及与巴比伦之战，至尼布甲尼撒二世征非利士（约前604年）止。')],
          'enwiki;' + WBA, TAG[0] + 'S184 C049 added (R3 a)')
ASK = add('ask', {'evidence_tier': 'A', 'present_day_codes': 'ISR', 'name_en': 'Ashkelon', 'name_zh': '亚实基伦', 'enwiki': 'Ascalon', 'wikidata': 'Q104664899',
                  'founder_en': 'Mitinti I', 'founder_zh': '米廷提一世'},
          [SP(-734, -604, 'enwiki;' + WBA,
              'S184 C050 (R3 a). The Philistine port kingdom of Ashkelon. ' + PHL_EN + 'Starts in 734 BCE with Mitinti I, a tributary of Tiglath-Pileser III who rebelled and was overthrown by Rukibtu (c. 732); Sidqa revolted against Sennacherib (701) and was deported, and Sennacherib set Sharru-lu-dari, Rukibtu\'s son, on the throne (a prince of the house: investiture); Sidqa\'s son Mitinti II reigned under Esarhaddon and Ashurbanipal. Ends in 604 BCE, when Nebuchadnezzar II took and destroyed the city and deported its king (the sons of Aga, king of Ashkelon, in the Babylonian ration lists). Two successive rulers in contemporary records: Mitinti I and Rukibtu. Traditional (nominal) start: c. 1150 BCE (Philistine settlement; one of the five cities of the Philistine lords in the Bible). ' + T_A[0] + 'first contemporary record 734 (Tiglath-Pileser III\'s annals).',
              'S184 C050（R3 a）。亚实基伦之非利士港国。' + PHL_ZH + '前734年为始，以米廷提一世为首，其为提格拉-帕拉萨尔三世之纳贡者，起事后为鲁基布图所推翻（约前732年）；西德卡反辛那赫里布（前701年）被流放，辛那赫里布立鲁基布图之子沙鲁-卢-达里为王（本家王子：属册封）；西德卡之子米廷提二世于以撒哈顿与亚述巴尼拔时在位。前604年止：尼布甲尼撒二世取城毁之，流放其王（巴比伦配给名单载亚实基伦王阿加之子）。同时代记载所载相继两王：米廷提一世与鲁基布图。传统（名义）起始：约前1150年（非利士人定居；圣经所载非利士首领五城之一）。' + T_A[1] + '最早同时代记载为前734年（提格拉-帕拉萨尔三世年代记）。', cert='probable', sp='', ep='')],
          [P(-734, -701, 'Mitinti I to Sidqa', '米廷提一世至西德卡',
             'From Mitinti I (734 BCE): the rebellion against Tiglath-Pileser III, Rukibtu\'s usurpation and Sidqa\'s revolt, until Sennacherib\'s campaign (701 BCE).',
             '自米廷提一世（前734年）起：反提格拉-帕拉萨尔三世，鲁基布图篡位，西德卡起事，至辛那赫里布之远征（前701年）止。'),
           P(-701, -604, 'Sharru-lu-dari and Mitinti II', '沙鲁-卢-达里与米廷提二世',
             'From Sennacherib\'s campaign (701 BCE): Sharru-lu-dari, Mitinti II under Esarhaddon and Ashurbanipal, the wine trade and the late kings, until Nebuchadnezzar II destroyed the city (604 BCE).',
             '自辛那赫里布之远征（前701年）起：沙鲁-卢-达里，米廷提二世于以撒哈顿与亚述巴尼拔时在位，葡萄酒贸易与末代诸王，至尼布甲尼撒二世毁城（前604年）止。')],
          'enwiki;' + WBA, TAG[0] + 'S184 C050 added (R3 a)')
ASD = add('asd', {'evidence_tier': 'A', 'present_day_codes': 'ISR', 'name_en': 'Ashdod', 'name_zh': '亚实突', 'enwiki': 'Ashdod (ancient city)', 'wikidata': 'Q122059851',
                  'founder_en': 'Azuri', 'founder_zh': '阿祖里'},
          [SP(-713, -711, 'enwiki;' + OSG + ';' + AST,
              'S184 C051 (R3 a). The Philistine kingdom of Ashdod. ' + PHL_EN + 'Starts c. 713 BCE, when Sargon II\'s annals first name its king Azuri, who withheld tribute and was deposed; Sargon set up his brother Ahimiti (a prince of the house: investiture), whom the people of Ashdod replaced with Yamani; Yamani drew Judah, Edom, Moab and Egypt into a revolt, Sargon\'s army took Ashdod (711) and made it a province, and Yamani fled to Kush and was handed over. The kings named at Ashdod from 701 (Mitinti, Ahimilki) ruled a vassal kingdom that Assyria restored beside the province (' + ('recorded i5_v1, S189 D4 a' if A4 else 'a polity of its own, S189 D4 b') + '). Two successive rulers in contemporary records: Azuri and Ahimiti. Traditional (nominal) start: c. 1150 BCE (Philistine settlement; one of the five cities of the Philistine lords in the Bible). ' + T_A[0] + 'first contemporary record c. 713 (Sargon II\'s annals).',
              'S184 C051（R3 a）。亚实突之非利士王国。' + PHL_ZH + '约前713年为始：萨尔贡二世年代记首载其王阿祖里，其拒纳贡被废；萨尔贡立其弟阿希米提（本家王子：属册封），亚实突人以亚马尼代之；亚马尼联合犹大、以东、摩押与埃及起事，萨尔贡之军取亚实突（前711年），以为行省，亚马尼逃往库施后被交出。自前701年见于亚实突之王（米廷提、阿希米尔基）统治亚述于行省之旁复立之附庸王国（' + ('记为i5_v1，S189 D4 a' if A4 else '另为政权，S189 D4 b') + '）。同时代记载所载相继两王：阿祖里与阿希米提。传统（名义）起始：约前1150年（非利士人定居；圣经所载非利士首领五城之一）。' + T_A[1] + '最早同时代记载约为前713年（萨尔贡二世年代记）。', cert='probable', sp='circa', ep='')],
          [P(-713, -711, 'Azuri, Ahimiti and Yamani', '阿祖里、阿希米提与亚马尼',
             'The whole polity: from Azuri\'s refusal of tribute (c. 713 BCE), Ahimiti set up by Sargon II and Yamani chosen by the people, until Sargon\'s capture of Ashdod (711 BCE).',
             '政权全期：自阿祖里拒纳贡（约前713年）起，萨尔贡二世立阿希米提，亚实突人推亚马尼，至萨尔贡取亚实突（前711年）止。')],
          'enwiki;' + OSG, TAG[0] + 'S184 C051 added (R3 a)')
AS2 = None
if not A4:
    AS2 = add('as2', {'evidence_tier': 'A', 'present_day_codes': 'ISR', 'name_en': 'Ashdod', 'name_zh': '亚实突', 'qualifier_en': 'Assyrian-era kings',
                      'qualifier_zh': '亚述时期诸王', 'enwiki': 'Ashdod (ancient city)', 'founder_en': 'Mitinti', 'founder_zh': '米廷提'},
              [SP(-701, -604, 'enwiki;' + AST + ';' + JNH,
                  'The kingdom of Ashdod restored after Sargon II\'s province: Mitinti was its king by 701 and received Judahite towns from Sennacherib, and Ahimilki is named under Esarhaddon and Ashurbanipal; Psamtik I besieged the city for many years (Herodotus). A polity of its own, not a later span of Ashdod (to 711): no tie between the houses is shown (§3.3 criterion 1, S28; S189 D4 b). Ends c. 604 BCE with Nebuchadnezzar II\'s campaign in Philistia. Nominal end: c. 570 BCE (a king of Ashdod among the kings at Nebuchadnezzar II\'s court). ' + T_A[0] + 'first contemporary record 701 (Sennacherib\'s annals).',
                  '萨尔贡二世设行省之后复立之亚实突王国：米廷提至迟于前701年为王，受辛那赫里布所赐犹大诸城，阿希米尔基见于以撒哈顿与亚述巴尼拔时；普萨美提克一世围城多年（希罗多德）。自成政权，非亚实突（至前711年）之后续一段：两家无可证之联系（§3.3第1项，S28；S189 D4 b）。约前604年止：尼布甲尼撒二世征非利士。名义终止：约前570年（尼布甲尼撒二世宫廷诸王中有亚实突王）。' + T_A[1] + '最早同时代记载为前701年（辛那赫里布年代记）。', cert='disputed', sp='', ep='circa')],
              [P(-701, -604, 'Mitinti and Ahimilki', '米廷提与阿希米尔基',
                 'The whole polity: from Mitinti\'s reign under Sennacherib (701 BCE), Ahimilki under Esarhaddon and Ashurbanipal and the Egyptian siege, until Nebuchadnezzar II\'s campaign in Philistia (c. 604 BCE).',
                 '政权全期：自米廷提于辛那赫里布时在位（前701年）起，阿希米尔基于以撒哈顿与亚述巴尼拔时在位，埃及围城，至尼布甲尼撒二世征非利士（约前604年）止。')],
              'enwiki;' + AST, TAG[0] + 'Ashdod after 711 added (D4 b)')
EKR = add('ekr', {'evidence_tier': 'A', 'present_day_codes': 'ISR', 'name_en': 'Ekron', 'name_zh': '以革伦', 'enwiki': 'Ekron', 'wikidata': 'Q1323557',
                  'founder_en': 'Padi', 'founder_zh': '帕迪'},
          [SP(-712, -604, 'enwiki;' + AEK + ';' + WBA,
              'S184 C052 (R3 a). The Philistine kingdom of Ekron (Tel Miqne). ' + PHL_EN + 'Starts c. 712 BCE, when Sargon II\'s reliefs at Dur-Sharrukin name the city under siege; Padi, Assyria\'s loyal king, was handed to Hezekiah by Ekron\'s nobles in the revolt of 701 and restored by Sennacherib (the same king: investiture); his son Ikausu (Achish) reigned under Esarhaddon and Ashurbanipal and built the temple whose inscription names him, Padi and three earlier generations (Ysd, Ada, Ya\'ir, a genealogy not entered as rulers, S49 rule 3); Ekron became the largest olive-oil centre of the Levant. Ends in 604 BCE, when Nebuchadnezzar II destroyed the city (the Adon papyrus, an appeal to Egypt by a king of a Philistine city, may be Ekron\'s). Two successive rulers in contemporary records: Padi and Ikausu. Traditional (nominal) start: c. 1150 BCE (Philistine settlement; one of the five cities of the Philistine lords in the Bible). ' + T_A[0] + 'first contemporary record c. 712 (Sargon II\'s relief); Padi in Sennacherib\'s annals (701).',
              'S184 C052（R3 a）。以革伦（米克尼遗址）之非利士王国。' + PHL_ZH + '约前712年为始：萨尔贡二世于杜尔-沙鲁金之浮雕载此城被围；亚述之忠顺之王帕迪于前701年之起事中被以革伦贵族交与希西家，辛那赫里布使其复位（同一王：属册封）；其子伊卡乌苏（亚吉）于以撒哈顿与亚述巴尼拔时在位，所建神庙之铭文载其名、帕迪及更早三代（耶斯德、阿达、雅伊尔，谱系，不列为统治者，S49第3条）；以革伦成为黎凡特最大之橄榄油中心。前604年止：尼布甲尼撒二世毁城（阿顿纸草为某非利士城之王向埃及求援之书，或属以革伦）。同时代记载所载相继两王：帕迪与伊卡乌苏。传统（名义）起始：约前1150年（非利士人定居；圣经所载非利士首领五城之一）。' + T_A[1] + '最早同时代记载约为前712年（萨尔贡二世浮雕）；帕迪见于辛那赫里布年代记（前701年）。', cert='probable', sp='circa', ep='')],
          [P(-712, -604, 'Padi and Ikausu', '帕迪与伊卡乌苏',
             'The whole polity: from Sargon II\'s siege (c. 712 BCE), Padi\'s deposition and restoration (701), Ikausu\'s temple and the olive-oil industry, until Nebuchadnezzar II destroyed the city (604 BCE).',
             '政权全期：自萨尔贡二世围城（约前712年）起，帕迪被废与复位（前701年），伊卡乌苏之神庙与橄榄油产业，至尼布甲尼撒二世毁城（前604年）止。')],
          'enwiki;' + AEK, TAG[0] + 'S184 C052 added (R3 a)')

NEW = [TYR] + ([SDA] if A3 else []) + [SDP, BYB, ARW, GAZ, ASK, ASD] + ([AS2] if not A4 else []) + [EKR]
LEG = [ISR, JUD, EDO, MOA, AMM, DAM] + ([] if A1 else [UNI])
for pid, typ, en, zh, s, e, nen, nzh in [
        (TYR, 'alternative', 'Kingdom of the Sidonians', '西顿人之王国', -993, -701, 'The title of the kings of Tyre, who ruled Sidon until 701 (Ithobaal I "king of the Sidonians", 1 Kings 16:31)', '推罗诸王之号，至前701年兼治西顿（谒巴力一世“西顿人之王”，列王纪上16:31）'),
        (BYB, 'official', 'Gubla', '古卜拉', '', '', 'The city\'s own Phoenician name (Gebal in the Bible)', '本城之腓尼基语名（圣经作迦巴勒）'),
        (ARW, 'alternative', 'Aradus', '阿拉都斯', '', '', 'The Greek name of the island city', '岛城之希腊语名'),
        (ASK, 'alternative', 'Ascalon', '阿斯卡隆', '', '', 'The Greek and Latin name', '希腊与拉丁语名'),
        (ASD, 'alternative', 'Azotus', '阿佐托斯', '', '', 'The Greek name', '希腊语名'),
        (ISR, 'alternative', 'Kingdom of Samaria', '撒马利亚王国', '', '', 'After its capital; also the Northern Kingdom', '依其都城；亦称北国'),
        (ISR, 'alternative', 'Bit-Humri', '比特-胡姆里', -885, -720, 'The "House of Omri", the Assyrian name of the kingdom', '“暗利家”，亚述对该国之称'),
        (JUD, 'alternative', 'House of David', '大卫家', '', '', 'Bytdwd, the name of the kingdom in the Tel Dan stele (c. 840)', '但丘石碑（约前840年）对该国之称bytdwd'),
        (DAM, 'alternative', 'Bit-Hazaili', '比特-哈扎伊利', -842, -732, 'The "House of Hazael", an Assyrian name of the kingdom', '“哈薛家”，亚述对该国之称'),
        (AMM, 'alternative', 'Bit-Ammon', '比特-亚扪', '', '', 'The Assyrian name of the kingdom', '亚述对该国之称'),
        (EDO, 'alternative', 'Udumu', '乌杜穆', '', '', 'The Assyrian name of the kingdom', '亚述对该国之称')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
d.set_polity(ISR, enwiki='Kingdom of Israel (Samaria)', wikidata='Q230407', source=W + ';' + CLIO)
d.set_polity(JUD, enwiki='Kingdom of Judah', wikidata='Q48685', source=W + ';' + CLIO)
d.set_polity(EDO, enwiki='Edom', wikidata='Q208475', founder_en='', founder_zh='', evidence_tier='A' if A2 else 'B', source=W + ';' + LED)
d.set_polity(MOA, enwiki='Moab', wikidata='Q326304', founder_en='Kemosh-yat', founder_zh='基抹-亚特', evidence_tier='A' if A2 else 'B', source=W + ';' + CMS)
d.set_polity(AMM, enwiki='Ammon', wikidata='Q473353', founder_en='', founder_zh='', source=W + ';' + LAM)
d.set_polity(DAM, enwiki='Aram-Damascus', wikidata='Q625649', evidence_tier='A' if A2 else 'B', source=W + ';' + EJA,
             **({'founder_en': 'Ben-Hadad I', 'founder_zh': '便哈达一世'} if A2 else {'founder_en': 'Rezon', 'founder_zh': '利逊'}))
if not A1:
    d.set_polity(UNI, enwiki='Kingdom of Israel (united monarchy)', wikidata='Q3185305', source=W + ';' + MZR)

# Israel (P00056)
ISR_EN = ('the Kingdom of Israel (Samaria), the northern Israelite kingdom. Starts c. 930 BCE, when the northern tribes rejected Rehoboam and made Jeroboam I king '
          'at Shechem (1 Kings 12; a narrative tradition from the court annals that the references treat as historical, S49 rule 1). Jeroboam ruled from Shechem '
          'and Tirzah; three short-lived houses followed until Omri (885) built Samaria; the Omrides allied with Tyre and Judah, subdued Moab, and Ahab led '
          '2,000 chariots at Qarqar (853). Jehu\'s coup (841) was followed by tribute to Shalmaneser III and the loss of Transjordan to Hazael; Jeroboam II '
          'restored the kingdom. After 753 four kings were murdered in ten years; Menahem paid tribute to Tiglath-Pileser III, Pekah\'s war with Damascus '
          'against Judah led to the annexation of Galilee and Gilead (732), and Hoshea, who killed Pekah and was confirmed by Tiglath-Pileser (a native '
          'king: investiture), withheld tribute and turned to Egypt. Ends c. 720 BCE: Shalmaneser V besieged Samaria (724–722) and Sargon II took it and '
          'deported its people (720), making it an Assyrian province. ' + ('The united monarchy before it is not counted (S189 D1 a; see Judah). ' if A1 else 'In the biblical account it split from the united monarchy (P00042, a tier B polity whose unity is disputed; S189 D1 b). ') +
          'Reigns after Thiele (enwiki "Kings of Israel and Judah"). ' + T_A[0] + 'first contemporary record 853 (Ahab on the Kurkh Monolith); Omri in the Mesha stele (c. 840).')
ISR_ZH = ('以色列王国（撒马利亚），以色列人之北方王国。约前930年为始：北方诸支派拒罗波安，于示剑立耶罗波安一世为王（列王纪上12章；源于宫廷年鉴之叙事传统，学界视为史实，S49第1条）。'
          '耶罗波安都示剑与得撒；其后三家短祚相继，至暗利（前885年）建撒马利亚；暗利王朝与推罗、犹大结盟，制服摩押，亚哈率战车二千参与卡尔卡尔之战（前853年）。'
          '耶户政变（前841年）后向沙尔马那塞尔三世纳贡，约旦河东之地失于哈薛；耶罗波安二世复兴国势。前753年后十年间四王遇弑；米拿现向提格拉-帕拉萨尔三世纳贡，'
          '比加与大马士革共攻犹大，致加利利与基列被吞并（前732年），弑比加之何细亚获提格拉-帕拉萨尔认可（本国之人：属册封），后拒纳贡而求助埃及。'
          '约前720年止：沙尔马那塞尔五世围撒马利亚（前724—前722年），萨尔贡二世取之并迁其民（前720年），以为亚述行省。' + ('其前之统一王国不计（S189 D1 a；见犹大）。' if A1 else '据圣经，其自统一王国（P00042，证据等级B，其统一有争议）分出（S189 D1 b）。') +
          '在位年代依蒂勒（英文维基“以色列与犹大诸王”）。' + T_A[1] + '最早同时代记载为前853年（库尔赫石碑载亚哈）；米沙石碑载暗利（约前840年）。')
SPN(ISR, 1, 'enwiki;' + LQA + ';' + CMS, ISR_EN[0].upper() + ISR_EN[1:], ISR_ZH, certainty='probable', start=-930, end=-720, start_precision='circa', end_precision='circa')
rp(ISR, [P(-930, -885, 'Jeroboam I to Zimri', '耶罗波安一世至心利',
           'From Jeroboam I (c. 930 BCE): the kingdom at Shechem and Tirzah, the shrines of Bethel and Dan, Shoshenq I\'s campaign and the short houses of Baasha and Zimri, until Omri (885 BCE).',
           '自耶罗波安一世（约前930年）起：都示剑与得撒，伯特利与但之圣所，舍顺克一世之远征，巴沙与心利之短祚，至暗利（前885年）止。'),
         P(-885, -841, 'The Omrides', '暗利王朝',
           'From Omri (885 BCE): Samaria built, the alliance with Tyre, Moab subdued, Ahab at Qarqar (853) and Mesha\'s revolt, until Jehu\'s coup (841 BCE).',
           '自暗利（前885年）起：建撒马利亚，与推罗结盟，制服摩押，亚哈参与卡尔卡尔之战（前853年）与米沙之叛，至耶户政变（前841年）止。'),
         P(-841, -753, 'The house of Jehu', '耶户王朝',
           'From Jehu\'s coup (841 BCE): tribute to Shalmaneser III, Hazael\'s wars, Jehoash\'s recovery and Jeroboam II\'s prosperity, until the murder of Zechariah (753 BCE).',
           '自耶户政变（前841年）起：向沙尔马那塞尔三世纳贡，哈薛之战，约阿施收复失地，耶罗波安二世之繁荣，至撒迦利雅遇弑（前753年）止。'),
         P(-753, -732, 'The last houses and the Syro-Ephraimite war', '末代诸家与叙利亚-以法莲战争',
           'From the murder of Zechariah (753 BCE): Shallum, Menahem\'s tribute to Tiglath-Pileser III, Pekah\'s alliance with Rezin against Judah, until the Assyrian annexation of Galilee and Gilead (732 BCE).',
           '自撒迦利雅遇弑（前753年）起：沙龙，米拿现向提格拉-帕拉萨尔三世纳贡，比加与利汛联盟攻犹大，至亚述吞并加利利与基列（前732年）止。'),
         P(-732, -720, 'Hoshea and the fall of Samaria', '何细亚与撒马利亚陷落',
           'From Hoshea (732 BCE): the rump kingdom round Samaria, the appeal to Egypt and Shalmaneser V\'s siege, until Sargon II took Samaria (c. 720 BCE).',
           '自何细亚（前732年）起：撒马利亚周围之残余王国，求助埃及，沙尔马那塞尔五世围城，至萨尔贡二世取撒马利亚（约前720年）止。')], src='enwiki;' + LQA)

# Judah (P00057)
JUD_EN = ('the Kingdom of Judah, ruled from Jerusalem by the House of David. Starts c. 930 BCE, when Rehoboam kept Judah and Benjamin after the northern tribes broke away '
          '(1 Kings 12; S49 rule 1). ' + ('Traditional (nominal) start: c. 1010 BCE (David king at Hebron and Jerusalem in the Books of Samuel; ' + UM_EN + ', so the united monarchy is not counted, S189 D1 a). ' if A1 else 'In the biblical account it continued the united monarchy (P00042, a tier B polity whose unity is disputed; S189 D1 b) under the House of David, which the Tel Dan stele names. ') +
          'Shoshenq I campaigned against it (c. 925); Jehoshaphat allied with the Omrides; Athaliah of Omri\'s house seized the throne (841–835) until the priest Jehoiada restored the Davidic '
          'Jehoash; Amaziah fought Edom and Israel and Uzziah prospered. Ahaz paid tribute to Tiglath-Pileser III against Israel and Damascus (734); Hezekiah reformed the cult, '
          'cut the Siloam tunnel and revolted, losing 46 towns to Sennacherib (701) but keeping Jerusalem; Manasseh was a long-lived vassal and Josiah reformed the cult on '
          'Deuteronomy. After Josiah fell at Megiddo (609) Necho II and then Nebuchadnezzar II set princes of the house on the throne (investiture); Jehoiakim and Zedekiah '
          'revolted. Ends in 587 BCE, when Nebuchadnezzar took and destroyed Jerusalem and deported its people. Reigns after Thiele, with his co-regencies. ' +
          T_A[0] + 'first contemporary record c. 840 (the Tel Dan stele\'s "House of David"); Ahaz in Tiglath-Pileser III\'s list (734), Hezekiah in Sennacherib\'s annals.')
JUD_ZH = ('犹大王国，大卫家都耶路撒冷而治。约前930年为始：北方诸支派分离后，罗波安保有犹大与便雅悯（列王纪上12章；S49第1条）。' + ('传统（名义）起始：约前1010年（撒母耳记载大卫于希伯伦与耶路撒冷为王；' + UM_ZH + '，故统一王国不计，S189 D1 a）。' if A1 else '据圣经，其由大卫家延续统一王国（P00042，证据等级B，其统一有争议；S189 D1 b），但丘石碑载有大卫家之名。') +
          '舍顺克一世征之（约前925年）；约沙法与暗利王朝结盟；暗利家之亚他利雅篡位（前841—前835年），至祭司耶何耶大复立大卫后裔约阿施；亚玛谢与以东及以色列交战，乌西雅时国家繁荣。'
          '亚哈斯向提格拉-帕拉萨尔三世纳贡以抗以色列与大马士革（前734年）；希西家改革祭祀，凿西罗亚水道并起事，四十六城失于辛那赫里布（前701年）而保耶路撒冷；玛拿西长期为附庸，'
          '约西亚依申命记改革祭祀。约西亚战死于米吉多（前609年）后，尼科二世与尼布甲尼撒二世先后立本家王子为王（属册封）；约雅敬与西底家起事。前587年止：尼布甲尼撒取耶路撒冷毁之，迁其民。'
          '在位年代依蒂勒，含其共治之年。' + T_A[1] + '最早同时代记载约为前840年（但丘石碑之“大卫家”）；提格拉-帕拉萨尔三世名单载亚哈斯（前734年），辛那赫里布年代记载希西家。')
SPN(JUD, 1, 'enwiki;' + MZR + ';' + CLN, JUD_EN[0].upper() + JUD_EN[1:], JUD_ZH, certainty='probable', start=-930, end=-587, start_precision='circa', end_precision='')
rp(JUD, [P(-930, -870, 'Rehoboam to Asa', '罗波安至亚撒',
           'From Rehoboam (c. 930 BCE): the division of the kingdom, Shoshenq I\'s campaign, the border war with Israel and Asa\'s appeal to Ben-Hadad I, until Jehoshaphat (870 BCE).',
           '自罗波安（约前930年）起：王国分裂，舍顺克一世之远征，与以色列之边界战争，亚撒求助于便哈达一世，至约沙法（前870年）止。'),
         P(-870, -796, 'Jehoshaphat to Jehoash', '约沙法至约阿施',
           'From Jehoshaphat (870 BCE): the alliance with the Omrides, Edom\'s revolt, Athaliah\'s usurpation and Jehoash\'s restoration under Hazael\'s threat, until Amaziah (796 BCE).',
           '自约沙法（前870年）起：与暗利王朝结盟，以东之叛，亚他利雅篡位，约阿施于哈薛威胁下复位，至亚玛谢（前796年）止。'),
         P(-796, -732, 'Amaziah to Jotham', '亚玛谢至约坦',
           'From Amaziah (796 BCE): the war with Edom, defeat by Jehoash of Israel, Uzziah\'s long prosperous reign and Jotham, until Ahaz\'s submission to Tiglath-Pileser III (732 BCE).',
           '自亚玛谢（前796年）起：与以东交战，败于以色列之约阿施，乌西雅长期繁荣之治与约坦，至亚哈斯臣服于提格拉-帕拉萨尔三世（前732年）止。'),
         P(-732, -687, 'Ahaz and Hezekiah', '亚哈斯与希西家',
           'From Ahaz\'s vassalage (732 BCE): Hezekiah\'s reform, the Siloam tunnel, the revolt and Sennacherib\'s campaign (701), until Manasseh\'s sole rule (687 BCE).',
           '自亚哈斯称臣（前732年）起：希西家之改革，西罗亚水道，起事与辛那赫里布之远征（前701年），至玛拿西独治（前687年）止。'),
         P(-687, -609, 'Manasseh to Josiah', '玛拿西至约西亚',
           'From Manasseh (687 BCE): half a century of Assyrian vassalage and recovery, Amon\'s murder and Josiah\'s reform on Deuteronomy, until Josiah\'s death at Megiddo (609 BCE).',
           '自玛拿西（前687年）起：半个世纪之亚述附庸与复苏，亚们遇弑，约西亚依申命记改革，至约西亚战死于米吉多（前609年）止。'),
         P(-609, -587, 'The last kings of Judah', '犹大末代诸王',
           'From Josiah\'s death (609 BCE): Egyptian and Babylonian overlordship, Jehoiakim\'s revolt, the deportation of 597 and Zedekiah\'s revolt, until the fall of Jerusalem (587 BCE).',
           '自约西亚之死（前609年）起：埃及与巴比伦之宗主权，约雅敬之叛，前597年之流放与西底家之叛，至耶路撒冷陷落（前587年）止。')], src='enwiki;' + MZR)

# United monarchy (D1 b, decided): tier B as Xia (P00009): one phase, no ruler rows, every uncertainty labelled
if not A1:
    SPN(UNI, 1, 'enwiki;' + MZR + ';' + CLN,
        'The united monarchy of the Israelite tribes under Saul, David and Solomon, as the Books of Samuel and Kings (compiled in the 7th–6th centuries BCE, probably from older sources) describe it. Kept under the I4 table as a tier B polity, as Xia (P00009) is: known mainly from later written tradition, with some outside and archaeological support (S189 D1 b). What is uncertain, and how it is labelled: (1) existence and nature: no record from its own time names Saul, David or Solomon; most scholars accept a polity ruled by David and Solomon on a smaller scale than the Bible\'s, others see a chiefdom in Judah disconnected from the northern tribes (Finkelstein), so certainty is disputed; (2) unity: whether one kingdom ever ruled both Israel and Judah is the point most in doubt; (3) extent: the Bible\'s realm from the Euphrates to Egypt is generally read as exaggerated, and Cliopatria\'s polygon (20.1 thousand km²) is one modern reconstruction; (4) dates: the traditional chronology (Saul c. 1047, David c. 1010–970, Solomon c. 970–931, as enwiki gives them) is an estimate counted back from the regnal years of Kings; Finkelstein\'s low chronology moves the 10th-century buildings into the 9th century, and Mazar\'s modified chronology keeps them in the 10th; (5) rulers: Saul, Ish-bosheth (king over Israel while David reigned at Hebron), David and Solomon are known only from the Bible and are not entered as ruler rows, as Xia\'s kings are not. Outside support: the Tel Dan stele (c. 842 BCE) names Judah\'s dynasty the "House of David" about 130 years after David; Khirbet Qeiyafa (a fortified town of the early 10th century) and Jerusalem\'s Stepped Stone Structure are argued as evidence of a 10th-century state, but their dating and attribution are disputed. Ends c. 930 BCE, when, in the biblical account, the northern tribes rejected Rehoboam and the kingdoms of Israel and Judah went separate ways. ' + T_B[0] + 'no contemporary written record; the Tel Dan stele (c. 842) names the dynasty about a century after the polity\'s end.',
        '扫罗、大卫与所罗门统领以色列诸支派之统一王国，如撒母耳记与列王纪（成书于前7—前6世纪，或据更早之资料）所述。依I4表作为证据等级B之政权保留，与夏（P00009）同：主要见于后世文献，有若干外部与考古之佐证（S189 D1 b）。不确定之处及其标注：（1）存在与性质：无同时代记载载扫罗、大卫或所罗门；多数学者承认有大卫与所罗门统治之政权，然规模小于圣经所述，亦有学者视之为犹大一地与北方诸支派无涉之酋邦（芬克尔斯坦），故确定性标为“有争议”；（2）统一：是否曾有一国兼治以色列与犹大，为最受质疑之点；（3）范围：圣经所述自幼发拉底河至埃及之疆域一般被视为夸大，Cliopatria之多边形（2.01万平方公里）为一种现代复原；（4）年代：传统年代（扫罗约前1047年，大卫约前1010—前970年，所罗门约前970—前931年，依英文维基）系据列王纪之在位年数上推之估计；芬克尔斯坦之低年代说将10世纪之建筑移至9世纪，马扎尔之修正年代说仍定于10世纪；（5）统治者：扫罗、伊施波设（大卫于希伯伦为王时治以色列）、大卫与所罗门仅见于圣经，不列为统治者行，与夏之诸王同。外部佐证：但丘石碑（约前842年）于大卫之后约130年称犹大王朝为“大卫家”；凯亚法遗址（10世纪初之设防城镇）与耶路撒冷阶梯石构被视为10世纪国家之证据，然其年代与归属有争议。约前930年止：据圣经，北方诸支派拒罗波安，以色列与犹大分立。' + T_B[1] + '无同时代书面记载；但丘石碑（约前842年）于该政权终结约一个世纪后载其王朝。',
        certainty='disputed', start=-1047, end=-930, start_precision='circa', end_precision='circa')
    rp(UNI, [P(-1047, -930, 'The united monarchy', '统一王国',
               'The whole polity, as the Bible describes it: Saul\'s kingship and wars with the Philistines, David at Hebron and Jerusalem, Solomon\'s temple and alliance with Hiram of Tyre, until the division (c. 930 BCE); the events, extent and dates are those of the biblical account and are disputed.',
               '政权全期，依圣经所述：扫罗为王并与非利士交战，大卫于希伯伦与耶路撒冷为王，所罗门建圣殿并与推罗之希兰结盟，至王国分裂（约前930年）止；事迹、范围与年代均据圣经所述，均有争议。')], src='enwiki;' + MZR)

# Edom, Moab, Ammon, Damascus (D2)
ES_ = -845 if A2 else -1250
EDO_EN = ('the kingdom of Edom south of the Dead Sea, with Bozrah (Busayra) as its capital. ' + (
    'Starts c. 845 BCE, when Edom revolted from Judah under Jehoram "and set a king over themselves" (2 Kings 8:20; before it "there was no king in Edom; a deputy was king", 1 Kings 22:47), the Kings narrative read under S49 rule 1; the first contemporary record of the kingdom is Adad-nirari III\'s list of tributaries (c. 803). Traditional (nominal) start: c. 1250 BCE (the kings of Edom "before any king reigned over Israel" in Genesis 36; Edom as a land in Egyptian texts; the 10th-century copper works of Faynan argued as an early kingdom). '
    if A2 else
    'Starts c. 1250 BCE (legacy date kept, S189 D2 b): Edom appears as a land in Egyptian texts of the 13th century, Genesis 36 lists kings "before any king reigned over Israel", and the 10th-century copper works of Faynan are argued as an early kingdom; Edom revolted from Judah under Jehoram (c. 845). ') +
    'Three kings are named in the Assyrian records: Qaus-malaka (734), Aya-ramu (701) and Qaus-gabri (673–667); Edom paid tribute, joined Yamani\'s revolt (711) and grew rich on the Arabian trade, with an Assyrian-style palace at Busayra, and in the 6th century spread into the Negev. Ends c. 553 BCE, when Nabonidus campaigned in Edom on his way to Tayma (the Sela relief). ')
EDO_ZH = ('死海以南之以东王国，都波斯拉（布塞拉）。' + (
    '约前845年为始：约兰时以东背叛犹大，“自立为王”（列王纪下8:20；此前“以东没有王，有总督代理王事”，列王纪上22:47），依S49第1条采列王纪之叙事；该国最早同时代记载为阿达德-尼拉里三世之纳贡者名单（约前803年）。传统（名义）起始：约前1250年（创世记36章“以色列人未有君王治理以先”之以东诸王；埃及文献中之以东之地；费南10世纪之铜矿被视为早期王国之证）。'
    if A2 else
    '约前1250年为始（保留旧年代，S189 D2 b）：以东于13世纪埃及文献中为一地名，创世记36章列“以色列人未有君王治理以先”之诸王，费南10世纪之铜矿被视为早期王国之证；约兰时以东背叛犹大（约前845年）。') +
    '亚述记载载三王：考斯-马拉卡（前734年）、阿亚-拉穆（前701年）与考斯-加布里（前673—前667年）；以东纳贡，参与亚马尼之叛（前711年），因阿拉伯商路而富，布塞拉有亚述式宫殿，6世纪向内盖夫扩展。约前553年止：那波尼德往泰马途中征以东（塞拉浮雕）。')
SPN(EDO, 1, 'enwiki;' + LED, EDO_EN[0].upper() + EDO_EN[1:] + (T_A[0] + 'first contemporary record c. 803 (Adad-nirari III\'s list of tributaries); Qaus-malaka (734).' if A2 else
    T_B[0] + 'first contemporary record c. 803 (Adad-nirari III\'s list of tributaries), after the midpoint (c. 902) of the span.'),
    EDO_ZH + (T_A[1] + '最早同时代记载约为前803年（阿达德-尼拉里三世纳贡者名单）；考斯-马拉卡（前734年）。' if A2 else T_B[1] + '最早同时代记载约为前803年（阿达德-尼拉里三世纳贡者名单），晚于本段中点（约前902年）。'),
    certainty='disputed', start=ES_, end=-553, start_precision='circa' if A2 else 'century', end_precision='circa')
EDO_P = ([P(-1250, -845, 'Early Edom', '早期以东',
            'From its first appearance as a land in Egyptian texts (c. 1250 BCE): the highland settlements, the copper works of Faynan and Judah\'s overlordship in the Bible, until the revolt against Jehoram (c. 845 BCE).',
            '自其于埃及文献中首现为地名（约前1250年）起：高原聚落，费南铜矿，圣经所载犹大之宗主权，至反约兰之叛（约前845年）止。')] if not A2 else []) + [
         P(-845, -734, 'The independent kingdom', '独立王国',
           'From the revolt against Jehoram (c. 845 BCE): Amaziah\'s war against Edom, tribute to Adad-nirari III and the rise of Bozrah, until Qaus-malaka\'s tribute to Tiglath-Pileser III (734 BCE).',
           '自反约兰之叛（约前845年）起：亚玛谢征以东，向阿达德-尼拉里三世纳贡，波斯拉兴起，至考斯-马拉卡向提格拉-帕拉萨尔三世纳贡（前734年）止。'),
         P(-734, -605, 'Edom under Assyria', '亚述时期',
           'From Qaus-malaka\'s tribute (734 BCE): Aya-ramu and Qaus-gabri as tributaries, the revolt of 711, the caravan trade and the palace of Busayra, until Assyria\'s fall in the west (605 BCE).',
           '自考斯-马拉卡纳贡（前734年）起：阿亚-拉穆与考斯-加布里为纳贡者，前711年之叛，商路贸易与布塞拉宫殿，至亚述于西方覆亡（前605年）止。'),
         P(-605, -553, 'Edom under Babylon', '巴比伦时期',
           'From the battle of Carchemish (605 BCE): Babylonian overlordship, the spread into the Negev after Judah\'s fall, until Nabonidus\' campaign (c. 553 BCE).',
           '自卡尔凯美什之战（前605年）起：巴比伦之宗主权，犹大亡后扩展至内盖夫，至那波尼德之征（约前553年）止。')]
rp(EDO, EDO_P, src='enwiki;' + LED)

MS_ = -900 if A2 else -1250
MOA_EN = ('the kingdom of Moab east of the Dead Sea, with Dibon as its capital. ' + (
    'Starts c. 900 BCE with Kemosh-yat, Mesha\'s father, who "was king over Moab thirty years" (the Mesha stele; the El-Kerak inscription), the first attested ruler (S49 rule 2). Traditional (nominal) start: c. 1250 BCE (Moab among the lands in Ramesses II\'s Luxor list; Balak and Eglon in the Bible). '
    if A2 else
    'Starts c. 1250 BCE (legacy date kept, S189 D2 b): Moab is listed among the lands of Ramesses II\'s campaign, and the Bible names its kings Balak and Eglon; Kemosh-yat, Mesha\'s father, reigned from c. 900. ') +
    'Omri subdued Moab and Israel held the land of Medeba for forty years; Mesha (c. 840) threw off Israel\'s rule after Ahab\'s death, took Ataroth, Nebo and Jahaz and raised the stele of Dibon. Salamanu paid tribute to Tiglath-Pileser III, Kammusu-nadbi to Sennacherib and Musuri to Esarhaddon; Kamas-halta defeated the Qedarites for Ashurbanipal. Ends in 582 BCE, when Nebuchadnezzar II\'s campaign (Josephus) made Moab a Babylonian province. ')
MOA_ZH = ('死海以东之摩押王国，都底本。' + (
    '约前900年为始，以米沙之父基抹-亚特为首，其“治摩押三十年”（米沙石碑；卡拉克铭文），为首位可考之统治者（S49第2条）。传统（名义）起始：约前1250年（拉美西斯二世卢克索名单中之摩押；圣经所载巴勒与伊矶伦）。'
    if A2 else
    '约前1250年为始（保留旧年代，S189 D2 b）：拉美西斯二世远征诸地中列有摩押，圣经载其王巴勒与伊矶伦；米沙之父基抹-亚特自约前900年起为王。') +
    '暗利制服摩押，以色列据米底巴之地四十年；米沙（约前840年）于亚哈死后摆脱以色列之统治，取亚他录、尼波与雅杂，立底本之碑。萨拉马努向提格拉-帕拉萨尔三世纳贡，卡穆苏-纳德比向辛那赫里布纳贡，穆苏里向以撒哈顿纳贡；卡马斯-哈尔塔为亚述巴尼拔击败基达人。前582年止：尼布甲尼撒二世之征（约瑟夫斯）使摩押成为巴比伦行省。')
SPN(MOA, 1, 'enwiki;' + CMS, MOA_EN[0].upper() + MOA_EN[1:] + (T_A[0] + 'first contemporary record c. 840 (the Mesha stele).' if A2 else T_B[0] + 'first contemporary record c. 840 (the Mesha stele), after the midpoint (c. 916) of the span.'),
    MOA_ZH + (T_A[1] + '最早同时代记载约为前840年（米沙石碑）。' if A2 else T_B[1] + '最早同时代记载约为前840年（米沙石碑），晚于本段中点（约前916年）。'),
    certainty='disputed', start=MS_, end=-582, start_precision='circa' if A2 else 'century', end_precision='circa')
MOA_P = ([P(-1250, -900, 'Early Moab', '早期摩押',
            'From Moab\'s appearance in Ramesses II\'s list (c. 1250 BCE): the highland kingdom of the biblical stories, until Kemosh-yat (c. 900 BCE).',
            '自摩押见于拉美西斯二世名单（约前1250年）起：圣经故事中之高原王国，至基抹-亚特（约前900年）止。')] if not A2 else []) + [
         P(-900, -850, 'Kemosh-yat and Omride overlordship', '基抹-亚特与暗利王朝之宗主权',
           'From Kemosh-yat (c. 900 BCE): Omri\'s conquest of Medeba and the tribute of lambs and wool to Israel, until Mesha\'s revolt (c. 850 BCE).',
           '自基抹-亚特（约前900年）起：暗利取米底巴，向以色列纳羔羊与羊毛之贡，至米沙之叛（约前850年）止。'),
         P(-850, -734, 'Mesha and the independent kingdom', '米沙与独立王国',
           'From Mesha\'s revolt (c. 850 BCE): Ataroth, Nebo and Jahaz taken, the stele of Dibon, the war with Israel, Judah and Edom and the 8th-century expansion, until Salamanu\'s tribute to Tiglath-Pileser III (734 BCE).',
           '自米沙之叛（约前850年）起：取亚他录、尼波与雅杂，立底本之碑，与以色列、犹大及以东交战，8世纪之扩张，至萨拉马努向提格拉-帕拉萨尔三世纳贡（前734年）止。'),
         P(-734, -605, 'Moab under Assyria', '亚述时期',
           'From Salamanu\'s tribute (734 BCE): Kammusu-nadbi, Musuri and Kamas-halta as tributaries and the wars with the Qedarites, until Assyria\'s fall in the west (605 BCE).',
           '自萨拉马努纳贡（前734年）起：卡穆苏-纳德比、穆苏里与卡马斯-哈尔塔为纳贡者，与基达人之战，至亚述于西方覆亡（前605年）止。'),
         P(-605, -582, 'Moab under Babylon', '巴比伦时期',
           'From the battle of Carchemish (605 BCE): Babylonian overlordship and the Moabite raids on Judah, until Nebuchadnezzar II\'s campaign (582 BCE).',
           '自卡尔凯美什之战（前605年）起：巴比伦之宗主权，摩押人侵扰犹大，至尼布甲尼撒二世之征（前582年）止。')]
rp(MOA, MOA_P, src='enwiki;' + CMS)

AS_ = -853 if A2 else -1000
AMM_EN = ('the kingdom of the Ammonites on the Transjordanian plateau, with Rabbath Ammon (Amman) as its capital. ' + (
    'Starts in 853 BCE, its first record: Baasha son of Ruhubi led Ammonite troops at Qarqar (the Kurkh Monolith; the reading "Ammon" is disputed) (S187 D1 a). Traditional (nominal) start: c. 1000 BCE (Nahash and Hanun in the Books of Samuel; the Amman Citadel inscription of the 9th century). '
    if A2 else
    'Starts c. 1000 BCE (legacy date kept, S189 D2 b): the Books of Samuel name its kings Nahash and Hanun, and the Amman Citadel inscription is of the 9th century; Baasha son of Ruhubi led Ammonite troops at Qarqar (853). ') +
    'Sanipu paid tribute to Tiglath-Pileser III and Pudu-ilu to Sennacherib and Esarhaddon; the kingdom prospered under Assyria, with Amminadab I, Hissalel and Amminadab II named on the Tell Siran bottle; Baalis plotted Gedaliah\'s murder after Judah\'s fall. Ends in 582 BCE, when Nebuchadnezzar II\'s campaign (Josephus) made Ammon a Babylonian province. ')
AMM_ZH = ('约旦河东高原上之亚扪人王国，都拉巴特亚扪（安曼）。' + (
    '前853年为始，即其首见记载：鲁胡比之子巴沙率亚扪军参与卡尔卡尔之战（库尔赫石碑；释读为“亚扪”有争议）（S187 D1 a）。传统（名义）起始：约前1000年（撒母耳记所载拿辖与哈嫩；9世纪之安曼城堡铭文）。'
    if A2 else
    '约前1000年为始（保留旧年代，S189 D2 b）：撒母耳记载其王拿辖与哈嫩，安曼城堡铭文属9世纪；鲁胡比之子巴沙率亚扪军参与卡尔卡尔之战（前853年）。') +
    '萨尼普向提格拉-帕拉萨尔三世纳贡，普杜-伊卢向辛那赫里布与以撒哈顿纳贡；亚述时王国繁荣，锡兰青铜瓶载阿米那达一世、希沙利勒与阿米那达二世；犹大亡后巴力念谋杀基大利。前582年止：尼布甲尼撒二世之征（约瑟夫斯）使亚扪成为巴比伦行省。')
SPN(AMM, 1, 'enwiki;' + LAM, AMM_EN[0].upper() + AMM_EN[1:] + T_A[0] + 'first contemporary record 853 (the Kurkh Monolith); Sanipu (734).',
    AMM_ZH + T_A[1] + '最早同时代记载为前853年（库尔赫石碑）；萨尼普（前734年）。', certainty='disputed', start=AS_, end=-582, start_precision='' if A2 else 'century', end_precision='circa')
AMM_P = ([P(-1000, -853, 'Early Ammon', '早期亚扪',
            'From the kingdom of the Books of Samuel (c. 1000 BCE): Nahash and Hanun, the wars with Israel, the citadel of Rabbah, until Qarqar (853 BCE).',
            '自撒母耳记所载之王国（约前1000年）起：拿辖与哈嫩，与以色列交战，拉巴城堡，至卡尔卡尔（前853年）止。')] if not A2 else []) + [
         P(-853, -734, 'Ammon from Qarqar to Tiglath-Pileser III', '自卡尔卡尔至提格拉-帕拉萨尔三世',
           'From Baasha\'s troops at Qarqar (853 BCE): the citadel and watchtowers of the plateau, until Sanipu\'s tribute to Tiglath-Pileser III (734 BCE).',
           '自巴沙之军赴卡尔卡尔（前853年）起：高原之城堡与瞭望塔，至萨尼普向提格拉-帕拉萨尔三世纳贡（前734年）止。'),
         P(-734, -605, 'Ammon under Assyria', '亚述时期',
           'From Sanipu\'s tribute (734 BCE): Pudu-ilu, Amminadab I and Hissalel as tributaries and the prosperity of the plateau, until Assyria\'s fall in the west (605 BCE).',
           '自萨尼普纳贡（前734年）起：普杜-伊卢、阿米那达一世与希沙利勒为纳贡者，高原繁荣，至亚述于西方覆亡（前605年）止。'),
         P(-605, -582, 'Ammon under Babylon', '巴比伦时期',
           'From the battle of Carchemish (605 BCE): Amminadab II and Baalis, the plots after Judah\'s fall, until Nebuchadnezzar II\'s campaign (582 BCE).',
           '自卡尔凯美什之战（前605年）起：阿米那达二世与巴力念，犹大亡后之谋，至尼布甲尼撒二世之征（前582年）止。')]
rp(AMM, AMM_P, src='enwiki;' + LAM)

DS_ = -885 if A2 else -1150
DAM_EN = ('the Aramaean kingdom of Damascus (Aram, "the land of his donkey" and Bit-Hazaili in Assyrian). ' + (
    'Starts c. 885 BCE with Ben-Hadad I, son of Tabrimmon, son of Hezion, whom Asa of Judah paid to attack Baasha of Israel (1 Kings 15:18–20), the first king with events in the Kings narrative (S49 rule 1); Hezion and Tabrimmon are names in his genealogy and are not entered (S49 rule 3). Traditional (nominal) start: c. 950 BCE (Rezon son of Eliada, who "reigned in Damascus" against Solomon, 1 Kings 11; Aramaean settlement from the late 12th century). '
    if A2 else
    'Starts c. 1150 BCE (legacy date kept, S189 D2 b): Aramaeans settled in southern Syria from the late 12th century; Rezon son of Eliada "reigned in Damascus" against Solomon (1 Kings 11), and Hezion and Tabrimmon preceded Ben-Hadad I (c. 885). ') +
    'Hadadezer led the coalition of twelve kings against Shalmaneser III at Qarqar (853); Hazael, a usurper, made Damascus the leading power of the southern Levant, took Israel\'s Transjordan and Gath and raised the Tel Dan stele; his son Bar-Hadad lost to Zakkur of Hamath and Adad-nirari III; Rezin paid tribute to Tiglath-Pileser III and with Pekah of Israel attacked Judah. Ends in 732 BCE, when Tiglath-Pileser III took Damascus, executed Rezin and made it a province. Reigns after enwiki (Hadadezer identified with the biblical Ben-Hadad II). ')
DAM_ZH = ('大马士革之阿拉姆王国（亚述称“其驴之地”及比特-哈扎伊利）。' + (
    '约前885年为始，以希旬之孙、他布临门之子便哈达一世为首，犹大王亚撒以财物请其攻以色列王巴沙（列王纪上15:18—20），为列王纪叙事中首位有事迹之王（S49第1条）；希旬与他布临门仅见于其谱系，不列入（S49第3条）。传统（名义）起始：约前950年（以利亚大之子利逊于所罗门时“在大马士革作王”，列王纪上11章；12世纪末起阿拉姆人定居）。'
    if A2 else
    '约前1150年为始（保留旧年代，S189 D2 b）：12世纪末起阿拉姆人定居叙利亚南部；以利亚大之子利逊于所罗门时“在大马士革作王”（列王纪上11章），希旬与他布临门在便哈达一世（约前885年）之前。') +
    '哈大底谢率十二王联军于卡尔卡尔抗沙尔马那塞尔三世（前853年）；篡位者哈薛使大马士革成为黎凡特南部之霸主，取以色列约旦河东之地与迦特，立但丘石碑；其子巴尔-哈达败于哈马之扎库尔与阿达德-尼拉里三世；利汛向提格拉-帕拉萨尔三世纳贡，与以色列之比加共攻犹大。前732年止：提格拉-帕拉萨尔三世取大马士革，处死利汛，以为行省。在位年代依英文维基（哈大底谢即圣经之便哈达二世）。')
SPN(DAM, 1, 'enwiki;' + EJA, DAM_EN[0].upper() + DAM_EN[1:] + (T_A[0] + 'first contemporary record 853 (Hadadezer on the Kurkh Monolith).' if A2 else T_B[0] + 'first contemporary record 853 (Hadadezer on the Kurkh Monolith), after the midpoint (c. 941) of the span.'),
    DAM_ZH + (T_A[1] + '最早同时代记载为前853年（库尔赫石碑载哈大底谢）。' if A2 else T_B[1] + '最早同时代记载为前853年（库尔赫石碑载哈大底谢），晚于本段中点（约前941年）。'),
    certainty='disputed', start=DS_, end=-732, start_precision='circa' if A2 else 'century', end_precision='')
DAM_P = ([P(-1150, -885, 'Early Aram-Damascus', '早期亚兰大马士革',
            'From the Aramaean settlement (c. 1150 BCE): Rezon\'s kingship against Solomon, Hezion and Tabrimmon, until Ben-Hadad I (c. 885 BCE).',
            '自阿拉姆人定居（约前1150年）起：利逊抗所罗门而称王，希旬与他布临门，至便哈达一世（约前885年）止。')] if not A2 else []) + [
         P(-885, -842, 'Ben-Hadad I and Hadadezer', '便哈达一世与哈大底谢',
           'From Ben-Hadad I (c. 885 BCE): the wars with Israel, Hadadezer\'s coalition at Qarqar (853) and the later campaigns of Shalmaneser III, until Hazael\'s usurpation (842 BCE).',
           '自便哈达一世（约前885年）起：与以色列交战，哈大底谢之联军赴卡尔卡尔（前853年）及沙尔马那塞尔三世之后续征伐，至哈薛篡位（前842年）止。'),
         P(-842, -796, 'Hazael', '哈薛',
           'From Hazael (842 BCE): Shalmaneser III\'s sieges (841, 838), the conquest of Israel\'s Transjordan and Gath, the Tel Dan stele and hegemony over the southern Levant, until his death (796 BCE).',
           '自哈薛（前842年）起：沙尔马那塞尔三世围城（前841、前838年），取以色列约旦河东之地与迦特，立但丘石碑，称霸黎凡特南部，至其卒（前796年）止。'),
         P(-796, -732, 'Bar-Hadad to Rezin', '巴尔-哈达至利汛',
           'From Bar-Hadad (796 BCE): defeat by Zakkur of Hamath and Adad-nirari III, Hadiyanu\'s tribute, Rezin\'s alliance with Pekah against Judah, until Tiglath-Pileser III took Damascus (732 BCE).',
           '自巴尔-哈达（前796年）起：败于哈马之扎库尔与阿达德-尼拉里三世，哈底亚努纳贡，利汛与比加联盟攻犹大，至提格拉-帕拉萨尔三世取大马士革（前732年）止。')]
rp(DAM, DAM_P, src='enwiki;' + EJA)

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row; the annals and inscriptions above for the decisive facts)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEG}
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.king', role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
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
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', lst=('enwiki', '英文维基'), src=W, alt_en='', alt_zh='', rid=None, title='title.king'):
    return R(pid, rid, en, zh, y, '', sp='floruit', cert=cert, x_en=x_en, x_zh=x_zh, lst=lst, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)

# --- Israel and Judah (legacy; Thiele as in enwiki "Kings of Israel and Judah")
LIJ = ('enwiki "Kings of Israel and Judah" (Thiele)', '英文维基“以色列与犹大诸王”（蒂勒）')
for rid, en, zh, s, e, cert, role, x_en, x_zh in [
        ('R001017', 'Jeroboam I', '耶罗波安一世', -930, -910, 'probable', 'monarch', 'c. 931–910 (Thiele); led the revolt of the northern tribes', '约前931—前910年（蒂勒）；领导北方诸支派之叛'),
        ('R001018', 'Nadab', '拿答', -910, -909, 'probable', 'monarch', 'c. 910–909; son; killed by Baasha', '约前910—前909年；其子；为巴沙所杀'),
        ('R001019', 'Baasha', '巴沙', -909, -886, 'probable', 'monarch', 'c. 909–886; of the house of Issachar, usurped the throne', '约前909—前886年；以萨迦家人，篡位'),
        ('R001020', 'Elah', '以拉', -886, -885, 'probable', 'monarch', 'c. 886–885; son; killed by Zimri', '约前886—前885年；其子；为心利所杀'),
        ('R001021', 'Zimri', '心利', -885, -885, 'probable', 'monarch', 'c. 885, seven days; a chariot commander who burned the palace of Tirzah over himself', '约前885年，七日；战车长，焚得撒王宫而死'),
        ('R001022', 'Tibni', '提比尼', -885, -880, 'probable', 'rival_claimant', 'c. 885–880; rival of Omri, backed by half the people', '约前885—前880年；暗利之对手，得半数百姓拥戴'),
        ('R001023', 'Omri', '暗利', -885, -874, 'probable', 'monarch', 'c. 885–874 (from 880 alone); army commander; built Samaria; "Omri king of Israel" in the Mesha stele', '约前885—前874年（自前880年独治）；军队统帅；建撒马利亚；米沙石碑称“以色列王暗利”'),
        ('R001024', 'Ahab', '亚哈', -874, -853, 'certain', 'monarch', 'c. 874–853; son; "Ahab the Israelite" at Qarqar (Kurkh Monolith)', '约前874—前853年；其子；卡尔卡尔之“以色列人亚哈”（库尔赫石碑）'),
        ('R001025', 'Ahaziah', '亚哈谢', -853, -852, 'probable', 'monarch', 'c. 853–852; son', '约前853—前852年；其子'),
        ('R001026', 'Joram', '约兰', -852, -841, 'probable', 'monarch', 'c. 852–841; brother; killed by Jehu (the Tel Dan stele claims Hazael killed him)', '约前852—前841年；其弟；为耶户所杀（但丘石碑称为哈薛所杀）'),
        ('R001027', 'Jehu', '耶户', -841, -814, 'certain', 'monarch', '841–814; army commander who seized the throne; paid tribute to Shalmaneser III (Black Obelisk)', '前841—前814年；夺位之军队统帅；向沙尔马那塞尔三世纳贡（黑色方尖碑）'),
        ('R001028', 'Jehoahaz', '约哈斯', -814, -798, 'probable', 'monarch', 'c. 814–798; son', '约前814—前798年；其子'),
        ('R001029', 'Jehoash', '约阿施', -798, -782, 'probable', 'monarch', 'c. 798–782; son; "Joash of Samaria" on the Tell al-Rimah stele', '约前798—前782年；其子；泰勒里马石碑之“撒马利亚之约阿施”'),
        ('R001030', 'Jeroboam II', '耶罗波安二世', -782, -753, 'probable', 'monarch', 'c. 782–753 (co-regent from 793); son', '约前782—前753年（自前793年共治）；其子'),
        ('R001031', 'Zechariah', '撒迦利雅', -753, -752, 'probable', 'monarch', 'c. 753, six months; son; killed by Shallum', '约前753年，六个月；其子；为沙龙所杀'),
        ('R001032', 'Shallum', '沙龙', -752, -752, 'probable', 'monarch', 'c. 752, one month; killed by Menahem', '约前752年，一个月；为米拿现所杀'),
        ('R001033', 'Menahem', '米拿现', -752, -742, 'probable', 'monarch', 'c. 752–742; paid tribute to Tiglath-Pileser III (738)', '约前752—前742年；向提格拉-帕拉萨尔三世纳贡（前738年）'),
        ('R001034', 'Pekahiah', '比加辖', -742, -740, 'probable', 'monarch', 'c. 742–740; son; killed by Pekah', '约前742—前740年；其子；为比加所杀'),
        ('R001035', 'Pekah', '比加', -740, -732, 'probable', 'monarch', 'c. 740–732; an officer who killed Pekahiah; deposed in Tiglath-Pileser III\'s annals', '约前740—前732年；弑比加辖之军官；提格拉-帕拉萨尔三世年代记称其被废'),
        ('R001036', 'Hoshea', '何细亚', -732, -722, 'probable', 'monarch', 'c. 732–722; killed Pekah and was confirmed by Tiglath-Pileser III ("I installed Hoshea"); imprisoned by Shalmaneser V before Samaria fell', '约前732—前722年；弑比加，得提格拉-帕拉萨尔三世认可（“我立何细亚”）；撒马利亚陷落前为沙尔马那塞尔五世所囚')]:
    R(ISR, rid, en, zh, s, e, role=role, cert=cert, lst=LIJ, x_en=x_en, x_zh=x_zh, src='enwiki;' + LQA)
for rid, en, zh, s, e, cert, title, x_en, x_zh in [
        ('R001037', 'Rehoboam', '罗波安', -930, -913, 'probable', 'title.king', 'c. 931–913 (Thiele); son of Solomon', '约前931—前913年（蒂勒）；所罗门之子'),
        ('R001038', 'Abijah', '亚比央', -913, -911, 'probable', 'title.king', 'c. 913–911; son', '约前913—前911年；其子'),
        ('R001039', 'Asa', '亚撒', -911, -870, 'probable', 'title.king', 'c. 911–870; son', '约前911—前870年；其子'),
        ('R001040', 'Jehoshaphat', '约沙法', -870, -848, 'probable', 'title.king', 'c. 870–848 (co-regent from 873); son; ally of Ahab', '约前870—前848年（自前873年共治）；其子；亚哈之盟友'),
        ('R001041', 'Jehoram', '约兰', -848, -841, 'probable', 'title.king', 'c. 848–841 (co-regent from 853); son; married Athaliah of Omri\'s house', '约前848—前841年（自前853年共治）；其子；娶暗利家之亚他利雅'),
        ('R001042', 'Ahaziah', '亚哈谢', -841, -841, 'probable', 'title.king', 'c. 841; son; killed by Jehu (the Tel Dan stele: by Hazael)', '约前841年；其子；为耶户所杀（但丘石碑：为哈薛所杀）'),
        ('R001043', 'Athaliah', '亚他利雅', -841, -835, 'probable', 'title.queen', 'c. 841–835; widow of Jehoram and daughter of Ahab or Omri; seized the throne, killed in Jehoiada\'s coup', '约前841—前835年；约兰之遗孀，亚哈或暗利之女；篡位，死于耶何耶大之政变'),
        ('R001044', 'Jehoash', '约阿施', -835, -796, 'probable', 'title.king', 'c. 835–796; son of Ahaziah, restored by the priest Jehoiada; murdered', '约前835—前796年；亚哈谢之子，祭司耶何耶大复立之；遇弑'),
        ('R001045', 'Amaziah', '亚玛谢', -796, -767, 'probable', 'title.king', 'c. 796–767; son; murdered at Lachish', '约前796—前767年；其子；于拉吉遇弑'),
        ('R001046', 'Uzziah', '乌西雅', -792, -740, 'probable', 'title.king', 'c. 792–740 (alone from 767; Thiele\'s co-regency); son; also Azariah', '约前792—前740年（自前767年独治；蒂勒之共治说）；其子；又名亚撒利雅'),
        ('R001047', 'Jotham', '约坦', -750, -735, 'probable', 'title.king', 'c. 750–735 (co-regent while Uzziah was ill); son', '约前750—前735年（乌西雅患病时共治）；其子'),
        ('R001048', 'Ahaz', '亚哈斯', -735, -716, 'certain', 'title.king', 'c. 735–716 (alone from 732); son; "Jehoahaz of Judah" paid tribute to Tiglath-Pileser III (734)', '约前735—前716年（自前732年独治）；其子；“犹大之约哈斯”向提格拉-帕拉萨尔三世纳贡（前734年）'),
        ('R001049', 'Hezekiah', '希西家', -716, -687, 'certain', 'title.king', 'c. 716–687; son; besieged by Sennacherib (701), named in his annals', '约前716—前687年；其子；为辛那赫里布所围（前701年），见于其年代记'),
        ('R001050', 'Manasseh', '玛拿西', -697, -643, 'certain', 'title.king', 'c. 697–643 (alone from 687); son; named among Esarhaddon\'s and Ashurbanipal\'s tributaries', '约前697—前643年（自前687年独治）；其子；见于以撒哈顿与亚述巴尼拔之纳贡者名单'),
        ('R001051', 'Amon', '亚们', -643, -641, 'probable', 'title.king', 'c. 643–641; son; murdered by his officials', '约前643—前641年；其子；为其臣所弑'),
        ('R001052', 'Josiah', '约西亚', -641, -609, 'probable', 'title.king', 'c. 641–609; son; reformed the cult; killed by Necho II at Megiddo', '约前641—前609年；其子；改革祭祀；于米吉多为尼科二世所杀'),
        ('R001053', 'Jehoahaz', '约哈斯', -609, -609, 'probable', 'title.king', '609, three months; son; deposed and taken to Egypt by Necho II', '前609年，三个月；其子；为尼科二世所废，押往埃及'),
        ('R001054', 'Jehoiakim', '约雅敬', -609, -598, 'probable', 'title.king', '609–598; brother, set on the throne by Necho II (a prince of the house); later revolted against Babylon', '前609—前598年；其兄，尼科二世所立（本家王子）；后叛巴比伦'),
        ('R001055', 'Jehoiachin', '约雅斤', -598, -597, 'certain', 'title.king', '598–597, three months; son; surrendered to Nebuchadnezzar II; rations at Babylon in the Babylonian tablets', '前598—前597年，三个月；其子；降尼布甲尼撒二世；巴比伦泥板载其于巴比伦之配给'),
        ('R001056', 'Zedekiah', '西底家', -597, -587, 'probable', 'title.king', '597–587 (Thiele 586); uncle, set on the throne by Nebuchadnezzar II (a prince of the house); revolted, blinded and taken to Babylon', '前597—前587年（蒂勒作前586年）；其叔，尼布甲尼撒二世所立（本家王子）；起事，被剜目押往巴比伦')]:
    R(JUD, rid, en, zh, s, e, title=title, cert=cert, lst=LIJ, x_en=x_en, x_zh=x_zh, src='enwiki;' + MZR)
if not A1:
    for rid, nm in (('R000659', 'Saul'), ('R000661', 'Ish-bosheth'), ('R000660', 'David'), ('R000662', 'Solomon')):
        DEL(rid, f'{nm} is known only from the Bible: not entered as a ruler row of the tier B united monarchy, as the kings of Xia (P00009) are not; named in the span note (S189 D1 b)')

# --- Edom, Moab, Ammon (legacy; the Assyrian and native records)
for rid, en, zh, y, x_en, x_zh in [
        ('R000360', 'Qaus-malaka', '考斯-马拉卡', -734, 'tributary of Tiglath-Pileser III (the list of 734)', '提格拉-帕拉萨尔三世之纳贡者（前734年名单）'),
        ('R000361', 'Aya-ramu', '阿亚-拉穆', -701, 'tributary of Sennacherib (701)', '辛那赫里布之纳贡者（前701年）'),
        ('R000362', 'Qaus-gabri', '考斯-加布里', -673, 'tributary of Esarhaddon (673) and Ashurbanipal (667); seal "Qos-gabar, king of Edom"', '以撒哈顿（前673年）与亚述巴尼拔（前667年）之纳贡者；“以东王考斯-加巴尔”印章')]:
    FL(EDO, en, zh, y, x_en, x_zh, cert='probable', lst=('enwiki "Edom"; Assyrian annals', '英文维基“以东”；亚述年代记'), src='enwiki;' + WBA, rid=rid)
R(MOA, 'R000363', 'Kemosh-yat', '基抹-亚特', -900, -870, cert='disputed', lst=('enwiki "Moab"; the Mesha stele', '英文维基“摩押”；米沙石碑'), src='enwiki;' + CMS,
  x_en='c. 900–870; Mesha\'s father, who "was king over Moab thirty years" (name partly restored; the El-Kerak inscription)', x_zh='约前900—前870年；米沙之父，“治摩押三十年”（名字部分补出；卡拉克铭文）')
R(MOA, 'R000364', 'Mesha', '米沙', -870, -840, cert='probable', lst=('enwiki "Moab"; the Mesha stele', '英文维基“摩押”；米沙石碑'), src='enwiki;' + CMS,
  x_en='c. 870–840; son; revolted against Israel after Ahab\'s death; raised the stele of Dibon', x_zh='约前870—前840年；其子；亚哈死后叛以色列；立底本之碑')
for rid, en, zh, y, x_en, x_zh in [
        ('R000365', 'Salamanu', '萨拉马努', -734, 'tributary of Tiglath-Pileser III (734)', '提格拉-帕拉萨尔三世之纳贡者（前734年）'),
        ('R000366', 'Kammusu-nadbi', '卡穆苏-纳德比', -701, 'tributary of Sennacherib (701)', '辛那赫里布之纳贡者（前701年）'),
        ('R000367', 'Musuri', '穆苏里', -673, 'tributary of Esarhaddon (673) and Ashurbanipal (667)', '以撒哈顿（前673年）与亚述巴尼拔（前667年）之纳贡者'),
        ('R000368', 'Kamas-halta', '卡马斯-哈尔塔', -650, 'defeated Ammuladi of Qedar for Ashurbanipal', '为亚述巴尼拔击败基达之阿穆拉迪')]:
    FL(MOA, en, zh, y, x_en, x_zh, cert='probable', lst=('enwiki "Moab"; Assyrian annals', '英文维基“摩押”；亚述年代记'), src='enwiki;' + WBA, rid=rid)
LAMM = ('enwiki "Ammon"; Livius "Ammon (kingdom)"', '英文维基“亚扪”；Livius“亚扪王国”')
FL(AMM, 'Baasha son of Ruhubi', '鲁胡比之子巴沙', -853, 'led Ammonite troops at Qarqar (Kurkh Monolith); the reading "Ammon" is disputed', '率亚扪军参与卡尔卡尔之战（库尔赫石碑）；释读为“亚扪”有争议',
   cert='disputed', lst=LAMM, src='enwiki;' + LAM, rid='R000390')
for rid, en, zh, y, cert, alt, x_en, x_zh in [
        ('R000391', 'Sanipu', '萨尼普', -734, 'probable', ('Shanip', '沙尼普'), 'tributary of Tiglath-Pileser III (734)', '提格拉-帕拉萨尔三世之纳贡者（前734年）'),
        ('R000392', 'Pudu-ilu', '普杜-伊卢', -701, 'probable', ('Padael', '帕达埃勒'), 'tributary of Sennacherib (701) and Esarhaddon (673)', '辛那赫里布（前701年）与以撒哈顿（前673年）之纳贡者'),
        ('R000393', 'Barakel', '巴拉克勒', -670, 'disputed', ('', ''), 'known from seals; his place in the line is uncertain', '见于印章；其在王系中之位置不明'),
        ('R000394', 'Amminadab I', '亚米拿达一世', -667, 'probable', ('', ''), 'tributary of Ashurbanipal; named on the Tell Siran bottle', '亚述巴尼拔之纳贡者；锡兰青铜瓶载其名')]:
    FL(AMM, en, zh, y, x_en, x_zh, cert=cert, lst=LAMM, src='enwiki;' + LAM, rid=rid, alt_en=alt[0], alt_zh=alt[1])
R(AMM, 'R000395', 'Hissalel', '希沙利勒', -640, -620, cert='disputed', lst=LAMM, src='enwiki;' + LAM, x_en='c. 640–620; son; named on the Tell Siran bottle', x_zh='约前640—前620年；其子；锡兰青铜瓶载其名')
R(AMM, 'R000396', 'Amminadab II', '亚米拿达二世', -620, -590, cert='disputed', lst=LAMM, src='enwiki;' + LAM, x_en='c. 620–590; son; the Tell Siran bottle (c. 600) was made for him', x_zh='约前620—前590年；其子；锡兰青铜瓶（约前600年）为其所制')
R(AMM, 'R000397', 'Baalis', '巴力念', -590, -582, cert='disputed', lst=LAMM, src='enwiki;' + LAM, x_en='c. 590–582; instigated the murder of Gedaliah (Jeremiah 40:14); a seal of "Baʿalyashaʿ, king of the Ammonites" from Tell el-Umeiri', x_zh='约前590—前582年；唆使谋杀基大利（耶利米书40:14）；乌迈里遗址出土“亚扪王巴阿利亚沙”之印章')

# --- Damascus (legacy; enwiki "Aram-Damascus" and the kings' articles)
LDM = ('enwiki "Aram-Damascus"; Encyclopaedia Judaica', '英文维基“亚兰大马士革”；《犹太百科全书》')
if A2:
    DEL('R000382', 'Hezion is a name in Ben-Hadad I\'s genealogy (1 Kings 15:18), before the start (S49 rule 3; S189 D2 a)')
    DEL('R000383', 'Tabrimmon is a name in Ben-Hadad I\'s genealogy (1 Kings 15:18), before the start (S49 rule 3; S189 D2 a)')
else:
    FL(DAM, 'Hezion', '希旬', -960, 'grandfather of Ben-Hadad I in 1 Kings 15:18; perhaps the Rezon of 1 Kings 11', '列王纪上15:18所载便哈达一世之祖父；或即列王纪上11章之利逊', lst=LDM, src='enwiki;' + EJA, rid='R000382')
    FL(DAM, 'Tabrimmon', '他布临门', -930, 'father of Ben-Hadad I in 1 Kings 15:18', '列王纪上15:18所载便哈达一世之父', lst=LDM, src='enwiki;' + EJA, rid='R000383')
R(DAM, 'R000384', 'Ben-Hadad I', '便哈达一世', -885, -865, cert='disputed', lst=LDM, src='enwiki;' + EJA, x_en='c. 885–865; son of Tabrimmon; attacked Israel at Asa\'s request (1 Kings 15)', x_zh='约前885—前865年；他布临门之子；应亚撒之请攻以色列（列王纪上15章）')
R(DAM, 'R000385', 'Hadadezer', '哈大底谢', -865, -842, cert='probable', lst=LDM, src='enwiki;' + LQA, alt_en='Ben-Hadad II', alt_zh='便哈达二世',
  x_en='c. 865–842; "Adad-idri of Damascus", leader of the coalition at Qarqar (853); probably the biblical Ben-Hadad II', x_zh='约前865—前842年；“大马士革之阿达德-伊德里”，卡尔卡尔联军之首（前853年）；或即圣经之便哈达二世')
R(DAM, 'R000386', 'Hazael', '哈薛', -842, -796, cert='certain', lst=LDM, src='enwiki;' + EJA, x_en='842–796; a court official who usurped the throne ("son of a nobody" in Shalmaneser III\'s annals); the Tel Dan stele', x_zh='前842—前796年；篡位之朝臣（沙尔马那塞尔三世年代记称“无名之辈之子”）；但丘石碑')
R(DAM, 'R000387', 'Ben-Hadad III', '便哈达三世', -796, -792, cert='probable', lst=LDM, src='enwiki;' + EJA, alt_en='Bar-Hadad', alt_zh='巴尔-哈达',
  x_en='c. 796–792; son of Hazael; "Bar-Hadad son of Hazael" in the Zakkur stele; perhaps the Mari\' of Adad-nirari III\'s inscriptions; the end of his reign is uncertain', x_zh='约前796—前792年；哈薛之子；扎库尔石碑之“哈薛之子巴尔-哈达”；或即阿达德-尼拉里三世铭文中之马里；其统治终年不明')
FL(DAM, 'Hadiyanu', '哈底亚努', -773, 'paid tribute to the Assyrian commander Shamshi-ilu (773; the Pazarcık stele)', '向亚述统帅沙姆希-伊卢纳贡（前773年；帕扎尔哲克石碑）', cert='probable', lst=LDM, src='enwiki;' + EJA, rid='R000388')
R(DAM, 'R000389', 'Rezin', '利汛', -754, -732, cert='certain', lst=LDM, src='enwiki;' + EJA, alt_en='Rahianu', alt_zh='拉希亚努', x_en='754–732; tributary of Tiglath-Pileser III, then his enemy; executed when Damascus fell', x_zh='前754—前732年；提格拉-帕拉萨尔三世之纳贡者，后与之为敌；大马士革陷落时被处死')
assert USED | DROP == LEGACY, LEGACY - USED - DROP

# --- Tyre (new; enwiki "King of Tyre" after Menander in Josephus; Josephus, Against Apion 1.156–158 for 573–532)
LTY = ('enwiki "King of Tyre" (Menander in Josephus)', '英文维基“推罗国王”（约瑟夫斯所引米南德）')
TS = 'enwiki;' + JAP
for en, zh, s, e, cert, x_en, x_zh in [
        ('Abibaal', '阿比巴勒', -993, -981, 'disputed', 'c. 993–981 (start conjectural); father of Hiram I', '约前993—前981年（起始系推定）；希兰一世之父'),
        ('Hiram I', '希兰一世', -980, -947, 'probable', 'c. 980–947; son; ally of Solomon', '约前980—前947年；其子；所罗门之盟友'),
        ('Baal-Eser I', '巴力-埃泽尔一世', -946, -930, 'probable', 'c. 946–930; son', '约前946—前930年；其子'),
        ('Abdastartus', '阿卜达斯塔图斯', -929, -921, 'probable', 'c. 929–921; son; killed by the four sons of his nurse', '约前929—前921年；其子；为其乳母之四子所杀'),
        ('Astartus', '阿斯塔图斯', -920, -901, 'probable', 'c. 920–901; eldest of the four brothers', '约前920—前901年；四兄弟之长'),
        ('Deleastartus', '德勒阿斯塔图斯', -900, -889, 'probable', 'c. 900–889; brother', '约前900—前889年；其弟'),
        ('Astarymus', '阿斯塔里穆斯', -888, -880, 'probable', 'c. 888–880; brother', '约前888—前880年；其弟'),
        ('Phelles', '费勒斯', -879, -879, 'probable', 'c. 879, eight months; the last of the brothers; killed by Ithobaal', '约前879年，八个月；诸兄弟之末；为谒巴力所杀'),
        ('Ithobaal I', '谒巴力一世', -878, -847, 'probable', 'c. 878–847; priest of Astarte; father of Jezebel; "king of the Sidonians"', '约前878—前847年；阿斯塔特祭司；耶洗别之父；“西顿人之王”'),
        ('Baal-Eser II', '巴力-埃泽尔二世', -846, -841, 'certain', 'c. 846–841; son; Ba\'li-manzer paid tribute to Shalmaneser III (841)', '约前846—前841年；其子；巴力-曼泽尔向沙尔马那塞尔三世纳贡（前841年）'),
        ('Mattan I', '马坦一世', -840, -832, 'probable', 'c. 840–832; son; father of Pygmalion and Elissa (Dido)', '约前840—前832年；其子；皮格马利翁与埃莉莎（狄多）之父'),
        ('Pygmalion', '皮格马利翁', -831, -785, 'probable', 'c. 831–785; son; Elissa fled and founded Carthage', '约前831—前785年；其子；埃莉莎出走，建迦太基'),
        ('Ithobaal II', '谒巴力二世', -750, -739, 'probable', 'c. 750–739; tributary of Tiglath-Pileser III (the Iran stele)', '约前750—前739年；提格拉-帕拉萨尔三世之纳贡者（伊朗石碑）'),
        ('Hiram II', '希兰二世', -739, -730, 'certain', 'c. 739–730; tributary of Tiglath-Pileser III (738)', '约前739—前730年；提格拉-帕拉萨尔三世之纳贡者（前738年）'),
        ('Mattan II', '马坦二世', -730, -729, 'certain', 'c. 730–729; paid tribute of 150 talents to Tiglath-Pileser III', '约前730—前729年；向提格拉-帕拉萨尔三世纳贡一百五十塔兰同'),
        ('Luli', '卢里', -729, -694, 'certain', 'c. 729–694; Elulaios; withstood Shalmaneser V, fled to Kition before Sennacherib (701)', '约前729—前694年；埃卢莱奥斯；抵御沙尔马那塞尔五世，辛那赫里布至时逃往基提翁（前701年）'),
        ('Abd-Melqart', '阿卜德-麦勒卡特', -694, -680, 'disputed', 'c. 694–680 (after enwiki\'s list)', '约前694—前680年（依英文维基王表）'),
        ('Baal I', '巴力一世', -680, -660, 'certain', 'c. 680–660; made a treaty with Esarhaddon and later revolted with Taharqa', '约前680—前660年；与以撒哈顿立约，后与塔哈尔卡共起事'),
        ('Ithobaal III', '谒巴力三世', -591, -573, 'probable', 'c. 591–573; withstood Nebuchadnezzar II for thirteen years (Ezekiel 28)', '约前591—前573年；抵御尼布甲尼撒二世十三年（以西结书28章）'),
        ('Baal II', '巴力二世', -573, -563, 'probable', 'c. 573–563; ten years (Josephus)', '约前573—前563年；十年（约瑟夫斯）')]:
    R(TYR, None, en, zh, s, e, cert=cert, lst=LTY, x_en=x_en, x_zh=x_zh, src=TS)
for en, zh, s, e, act, x_en, x_zh in [
        ('Ecnibalus', '埃克尼巴卢斯', -563, -563, 'true', 'judge, two months (Josephus); son of Baslacus', '士师，两个月（约瑟夫斯）；巴斯拉库斯之子'),
        ('Chelbes', '切尔贝斯', -563, -562, 'true', 'judge, ten months (Josephus); son of Abdeus', '士师，十个月（约瑟夫斯）；阿卜德乌斯之子'),
        ('Abbar', '阿巴尔', -562, -562, 'true', 'the high priest, judge for three months (Josephus)', '大祭司，任士师三个月（约瑟夫斯）'),
        ('Mitgonus', '米特戈努斯', -562, -556, 'false', 'judge with his brother Gerastratus for six years (Josephus); sons of Abdelemus', '与其弟格拉斯特拉图斯同任士师六年（约瑟夫斯）；阿卜德勒穆斯之子'),
        ('Gerastratus', '格拉斯特拉图斯', -562, -556, 'false', 'judge with his brother Mitgonus for six years (Josephus)', '与其兄米特戈努斯同任士师六年（约瑟夫斯）')]:
    rid_ = R(TYR, None, en, zh, s, e, title='title.judge', role='head_of_state', cert='disputed', lst=('Josephus, Against Apion 1.157', '约瑟夫斯《驳阿皮翁》1.157'), x_en=x_en, x_zh=x_zh, src=TS)
for en, zh, s, e, cert, x_en, x_zh in [
        ('Balatorus', '巴拉托鲁斯', -556, -555, 'disputed', 'one year (Josephus)', '一年（约瑟夫斯）'),
        ('Merbalus', '梅尔巴卢斯', -555, -551, 'disputed', 'four years; fetched by the Tyrians from Babylon, where the royal family was held (Josephus)', '四年；推罗人自巴比伦迎回，王族被扣于彼（约瑟夫斯）'),
        ('Hiram III', '希兰三世', -551, -532, 'probable', 'c. 551–532; brother, also fetched from Babylon; Cyrus II took power in his fourteenth year (Josephus)', '约前551—前532年；其弟，亦自巴比伦迎回；居鲁士二世于其第十四年掌权（约瑟夫斯）')]:
    R(TYR, None, en, zh, s, e, cert=cert, lst=('Josephus, Against Apion 1.157–158; enwiki "King of Tyre"', '约瑟夫斯《驳阿皮翁》1.157—158；英文维基“推罗国王”'), x_en=x_en, x_zh=x_zh, src=TS)
FL(TYR, 'Mattan III', '马坦三世', -480, 'commander of the Tyrian ships in Xerxes\' fleet, "Matten son of Siromus" (Herodotus 7.98); numbered IV in enwiki\'s list', '薛西斯舰队中推罗船只之统领，“西罗穆斯之子马滕”（希罗多德7.98）；英文维基王表作四世', lst=LTY, src='enwiki;' + ELA)
FL(TYR, 'Azemilcus', '阿泽米尔库斯', -333, 'Ozmilk of the coins; king during Alexander\'s siege (332), when he was with the Persian fleet (Arrian)', '钱币之奥兹米尔克；亚历山大围城时（前332年）之王，时随波斯舰队在外（阿里安）', cert='probable', lst=LTY, src='enwiki;' + ELA)

# --- Sidon (new)
if A3:
    R(SDA, None, 'Abdi-Milkutti', '阿卜迪-米尔库提', -680, -677, cert='certain', lst=('enwiki "Abdi-Milkutti"; Esarhaddon\'s annals', '英文维基“阿卜迪-米尔库提”；以撒哈顿年代记'), src='enwiki;' + WBA,
      x_en='c. 680–677; allied with Sanduarri against Esarhaddon; beheaded when Sidon fell (677); Tuba\'lu (701–c. 680), Sennacherib\'s appointee before him, is not entered (V1)', x_zh='约前680—前677年；与桑杜阿里结盟抗以撒哈顿；西顿陷落时被斩（前677年）；其前辛那赫里布所立之图巴卢（前701—约前680年）不列入（V1）')
LSD = ('enwiki "King of Sidon" (Elayi\'s lower dates in brackets where given)', '英文维基“西顿国王”（括号内为埃拉伊之较晚年代）')
SS = 'enwiki;' + ELA
for en, zh, s, e, role, title, cert, x_en, x_zh in [
        ('Eshmunazar I', '埃什穆纳扎尔一世', -575, -550, 'monarch', 'title.king', 'disputed', 'c. 575–550; priest of Astarte, founder of the dynasty', '约前575—前550年；阿斯塔特祭司，王朝开创者'),
        ('Tabnit I', '塔布尼特一世', -549, -539, 'monarch', 'title.king', 'probable', 'c. 549–539; son; his sarcophagus is in Istanbul', '约前549—前539年；其子；其石棺藏伊斯坦布尔'),
        ('Eshmunazar II', '埃什穆纳扎尔二世', -539, -525, 'monarch', 'title.king', 'probable', 'c. 539–525; son, born after his father\'s death; his sarcophagus records Dor and Joppa granted by the Persian king', '约前539—前525年；其子，遗腹而生；其石棺载波斯王赐以多珥与约帕'),
        ('Amoashtart', '阿莫阿什塔特', -539, -525, 'regent', 'title.regent', 'probable', 'c. 539–525; queen mother and priestess of Astarte, regent for her son', '约前539—前525年；王太后与阿斯塔特女祭司，为其子摄政'),
        ('Bodashtart', '博达什塔特', -525, -515, 'monarch', 'title.king', 'probable', 'c. 525–515; grandson of Eshmunazar I; temple of Eshmun inscriptions', '约前525—前515年；埃什穆纳扎尔一世之孙；埃什蒙神庙铭文'),
        ('Yatonmilk', '亚通米尔克', -515, -486, 'monarch', 'title.king', 'disputed', 'c. 515–486; son', '约前515—前486年；其子'),
        ('Anysos', '阿尼索斯', -486, -480, 'monarch', 'title.king', 'disputed', 'c. 486–480', '约前486—前480年'),
        ('Tetramnestos', '特特拉姆涅斯托斯', -480, -479, 'monarch', 'title.king', 'disputed', 'c. 480–479; commander of the Sidonian ships at Salamis (Herodotus)', '约前480—前479年；萨拉米斯海战时西顿船只之统领（希罗多德）'),
        ('Baalshillem I', '巴阿尔希勒姆一世', -450, -426, 'monarch', 'title.king', 'disputed', 'c. 450–426; founder of the second dynasty', '约前450—前426年；第二王朝开创者'),
        ('Abdamon', '阿卜达蒙', -425, -410, 'monarch', 'title.king', 'disputed', 'from c. 425; son', '约前425年起；其子'),
        ('Baana', '巴阿纳', -410, -401, 'monarch', 'title.king', 'disputed', 'to c. 401; son', '至约前401年；其子'),
        ('Baalshillem II', '巴阿尔希勒姆二世', -401, -366, 'monarch', 'title.king', 'probable', 'c. 401–366; son; the first Sidonian coins dated by regnal year', '约前401—前366年；其子；首批以在位年纪年之西顿钱币'),
        ('Abdashtart I', '阿卜达什塔特一世', -365, -352, 'monarch', 'title.king', 'probable', 'c. 365–352; Straton I; honoured by Athens; joined the Satraps\' Revolt', '约前365—前352年；斯特拉同一世；受雅典之荣誉；参与总督之叛'),
        ('Tennes', '坦内斯', -351, -347, 'monarch', 'title.king', 'probable', 'c. 351–347; Tabnit II; led the Phoenician revolt against Artaxerxes III and was executed', '约前351—前347年；塔布尼特二世；领导腓尼基人反阿尔塔薛西斯三世，被处死')]:
    if e == -410 and en == 'Abdamon':
        R(SDP, None, en, zh, s, '', role=role, title=title, cert=cert, lst=LSD, x_en=x_en, x_zh=x_zh, src=SS)
    elif en == 'Baana':
        R(SDP, None, en, zh, '', e, role=role, title=title, cert=cert, lst=LSD, x_en=x_en, x_zh=x_zh, src=SS)
    else:
        R(SDP, None, en, zh, s, e, role=role, title=title, cert=cert, lst=LSD, x_en=x_en, x_zh=x_zh, src=SS)

# --- Byblos (new; enwiki "King of Byblos")
LBY = ('enwiki "King of Byblos"', '英文维基“比布鲁斯国王”')
for en, zh, y, cert, x_en, x_zh, src in [
        ('Zakar-Baal', '扎卡尔-巴阿尔', -1075, 'disputed', 'king of Byblos in the Story of Wenamun (a literary text of the 11th century)', '《温阿蒙历险记》（11世纪之文学文本）中之比布鲁斯王', W),
        ('Ahiram', '阿希拉姆', -1000, 'probable', 'his sarcophagus bears the earliest long Phoenician inscription (c. 1000)', '其石棺有最早之腓尼基长铭（约前1000年）', 'enwiki;' + CAH),
        ('Ittobaal', '伊托巴阿尔', -990, 'probable', 'son of Ahiram, "king of Byblos" on his father\'s sarcophagus', '阿希拉姆之子，其父石棺称“比布鲁斯王”', 'enwiki;' + CAH),
        ('Yehimilk', '耶希米尔克', -940, 'probable', 'building inscription (KAI 4)', '营建铭文（KAI 4）', W),
        ('Abibaal', '阿比巴阿尔', -930, 'probable', 'inscription on a statue of Shoshenq I', '舍顺克一世雕像上之铭文', W),
        ('Elibaal', '埃利巴阿尔', -920, 'probable', 'son of Yehimilk; inscription on a bust of Osorkon I', '耶希米尔克之子；奥索尔孔一世胸像上之铭文', W),
        ('Shipitbaal I', '希皮特巴阿尔一世', -900, 'probable', 'son of Elibaal (KAI 7)', '埃利巴阿尔之子（KAI 7）', W),
        ('Shipitbaal II', '希皮特巴阿尔二世', -738, 'certain', 'tributary of Tiglath-Pileser III in his eighth year (738)', '提格拉-帕拉萨尔三世第八年之纳贡者（前738年）', W),
        ('Urumilki I', '乌鲁米尔基一世', -701, 'certain', 'tributary of Sennacherib (701)', '辛那赫里布之纳贡者（前701年）', 'enwiki;' + WBA),
        ('Milkiasaph', '米尔基阿萨夫', -673, 'certain', 'tributary of Esarhaddon (673) and Ashurbanipal (667)', '以撒哈顿（前673年）与亚述巴尼拔（前667年）之纳贡者', 'enwiki;' + WBA),
        ('Shipitbaal III', '希皮特巴阿尔三世', -500, 'disputed', 'c. 500', '约前500年', 'enwiki;' + ELA),
        ('Urimilk II', '乌里米尔克二世', -480, 'disputed', 'c. 480', '约前480年', 'enwiki;' + ELA),
        ('Yeharbaal', '耶哈尔巴阿尔', -470, 'disputed', 'son of Urimilk II', '乌里米尔克二世之子', 'enwiki;' + ELA),
        ('Yehawmilk', '耶哈乌米尔克', -450, 'probable', 'son of Yeharbaal; his stele for the Lady of Byblos (KAI 10)', '耶哈尔巴阿尔之子；为比布鲁斯女神所立之碑（KAI 10）', 'enwiki;' + ELA),
        ('Elpaal', '埃尔帕阿尔', -425, 'disputed', 'known from coins', '见于钱币', 'enwiki;' + ELA),
        ('Ozbaal', '奥兹巴阿尔', -400, 'disputed', 'son of Batnoam and the priest Paltibaal; coins', '巴特诺阿姆与祭司帕尔提巴阿尔之子；钱币', 'enwiki;' + ELA),
        ('Urimilk III', '乌里米尔克三世', -375, 'disputed', 'known from coins', '见于钱币', 'enwiki;' + ELA),
        ('Aynel', '艾恩埃勒', -333, 'probable', 'Enylos; submitted to Alexander and served at the siege of Tyre (Arrian)', '埃尼洛斯；降亚历山大，参与围推罗（阿里安）', 'enwiki;' + ELA)]:
    FL(BYB, en, zh, y, x_en, x_zh, cert=cert, lst=LBY, src=src)

# --- Arwad (new; enwiki "Arwad", the Assyrian annals, Herodotus and Arrian)
LAR = ('enwiki "Arwad"; Assyrian annals', '英文维基“阿尔瓦德”；亚述年代记')
for en, zh, y, cert, x_en, x_zh, src in [
        ('Mattan-baal I', '马坦-巴阿尔一世', -853, 'certain', '"Matinu-Ba\'al of the city of Arvad" at Qarqar (853)', '卡尔卡尔之“阿尔瓦德城之马蒂努-巴阿尔”（前853年）', 'enwiki;' + LQA),
        ('Abdi-li\'ti', '阿卜迪-利提', -701, 'certain', 'tributary of Sennacherib (701)', '辛那赫里布之纳贡者（前701年）', 'enwiki;' + WBA),
        ('Mattan-baal II', '马坦-巴阿尔二世', -673, 'probable', 'tributary of Esarhaddon (673)', '以撒哈顿之纳贡者（前673年）', 'enwiki;' + WBA),
        ('Yakinlu', '亚金卢', -664, 'certain', 'submitted to Ashurbanipal and sent his daughter to Nineveh (Cylinder C)', '臣服于亚述巴尼拔，遣其女往尼尼微（C圆筒）', 'enwiki;' + LAC),
        ('Azi-baal', '阿齐-巴阿尔', -650, 'probable', 'son of Yakinlu, chosen by Ashurbanipal among his brothers (investiture)', '亚金卢之子，亚述巴尼拔于诸兄弟中择立（属册封）', 'enwiki;' + LAC),
        ('Maharbaal', '马哈尔巴阿尔', -480, 'probable', '"Merbalus son of Agbalus of Aradus", commander of its ships in Xerxes\' fleet (Herodotus 7.98)', '“阿拉都斯之阿格巴卢斯之子梅尔巴卢斯”，薛西斯舰队中其船只之统领（希罗多德7.98）', 'enwiki;' + ELA),
        ('Gerostratos', '格罗斯特拉托斯', -333, 'probable', 'submitted to Alexander through his son Straton while serving in the Persian fleet (Arrian)', '时在波斯舰队，经其子斯特拉同降亚历山大（阿里安）', 'enwiki;' + ELA)]:
    FL(ARW, en, zh, y, x_en, x_zh, cert=cert, lst=LAR, src=src)

# --- the Philistine kings (the Assyrian annals; enwiki kings' articles)
LPH = ('enwiki kings\' articles; Assyrian annals', '英文维基诸王条目；亚述年代记')
R(GAZ, None, 'Hanunu', '哈努努', -734, -720, sp='', ep='', cert='certain', lst=LPH, src='enwiki;' + WBA,
  x_en='734–720; fled to Egypt before Tiglath-Pileser III and was reinstated; captured after Raphia and carried to Assur', x_zh='前734—前720年；于提格拉-帕拉萨尔三世之前逃往埃及后复位；拉菲亚战后被俘押往亚述城')
FL(GAZ, 'Sil-Bel', '西勒-贝勒', -701, 'king from 701 to after 667 (Sennacherib, Esarhaddon, Ashurbanipal); an unnamed king reigned between Hanunu and him', '自前701年至前667年以后为王（辛那赫里布、以撒哈顿、亚述巴尼拔）；其与哈努努之间有一未具名之王', cert='certain', lst=LPH, src='enwiki;' + WBA)
R(ASK, None, 'Mitinti I', '米廷提一世', -734, -732, sp='', ep='circa', cert='probable', lst=LPH, src='enwiki;' + WBA, x_en='734–c. 732; rebelled against Tiglath-Pileser III and was overthrown', x_zh='前734—约前732年；反提格拉-帕拉萨尔三世被推翻')
FL(ASK, 'Rukibtu', '鲁基布图', -732, 'usurped the throne from Mitinti I (Tiglath-Pileser III\'s annals); died before Sargon II\'s reign ended', '自米廷提一世篡位（提格拉-帕拉萨尔三世年代记）；萨尔贡二世在位时已卒', cert='probable', lst=LPH, src='enwiki;' + WBA)
FL(ASK, 'Sidqa', '西德卡', -701, 'revolted against Sennacherib and was deported with his family (701)', '反辛那赫里布，与其家人被流放（前701年）', cert='certain', lst=LPH, src='enwiki;' + WBA)
FL(ASK, 'Sharru-lu-dari', '沙鲁-卢-达里', -700, 'son of Rukibtu, set on the throne by Sennacherib (701; a prince of the house)', '鲁基布图之子，辛那赫里布立之为王（前701年；本家王子）', cert='probable', lst=LPH, src='enwiki;' + WBA)
FL(ASK, 'Mitinti II', '米廷提二世', -673, 'son of Sidqa; tributary of Esarhaddon (673) and Ashurbanipal (667)', '西德卡之子；以撒哈顿（前673年）与亚述巴尼拔（前667年）之纳贡者', cert='certain', lst=LPH, src='enwiki;' + WBA)
FL(ASK, 'Aga', '阿加', -604, 'king of Ashkelon whose sons received rations at Babylon after 604', '亚实基伦王，其诸子于前604年后在巴比伦受配给', cert='disputed', lst=LPH, src=W)
FL(ASD, 'Azuri', '阿祖里', -713, 'withheld tribute and was deposed by Sargon II', '拒纳贡，为萨尔贡二世所废', cert='certain', lst=LPH, src='enwiki;' + OSG)
R(ASD, None, 'Ahimiti', '阿希米提', -713, -712, cert='probable', lst=LPH, src='enwiki;' + OSG, x_en='c. 713–712; brother of Azuri, set up by Sargon II (a prince of the house); deposed by the people', x_zh='约前713—前712年；阿祖里之弟，萨尔贡二世所立（本家王子）；为国人所废')
R(ASD, None, 'Yamani', '亚马尼', -712, -711, cert='probable', lst=LPH, src='enwiki;' + OSG, alt_en='Iamani', alt_zh='亚马尼', x_en='c. 712–711; chosen by the people of Ashdod; fled to Kush and was handed over to Assyria', x_zh='约前712—前711年；亚实突人所推；逃往库施后被交与亚述')
if not A4:
    FL(AS2, 'Mitinti', '米廷提', -701, 'king of Ashdod who received Judahite towns from Sennacherib (701)', '受辛那赫里布所赐犹大诸城之亚实突王（前701年）', cert='certain', lst=LPH, src='enwiki;' + AST)
    FL(AS2, 'Ahimilki', '阿希米尔基', -673, 'tributary of Esarhaddon (673) and Ashurbanipal (667)', '以撒哈顿（前673年）与亚述巴尼拔（前667年）之纳贡者', cert='certain', lst=LPH, src='enwiki;' + AST)
FL(EKR, 'Padi', '帕迪', -701, 'deposed by Ekron\'s nobles and handed to Hezekiah, restored by Sennacherib (701); a docket of 699', '为以革伦贵族所废并交与希西家，辛那赫里布使其复位（前701年）；前699年之文书', cert='certain', lst=LPH, src='enwiki;' + AEK)
FL(EKR, 'Ikausu', '伊卡乌苏', -673, 'son of Padi (the Ekron inscription); tributary of Esarhaddon (673) and Ashurbanipal (667)', '帕迪之子（以革伦铭文）；以撒哈顿（前673年）与亚述巴尼拔（前667年）之纳贡者', cert='certain', lst=LPH, src='enwiki;' + AEK, alt_en='Achish', alt_zh='亚吉')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS = 'gov.mon.absolute'
def std(pid, seat, gov_n, rel, rel_n, lang, lang_n, eth, eth_n=('', ''), eth_cert='probable', cap_n=('', ''), gov=ABS, cap_cert='probable', src=W):
    s, e = whole(pid)
    att_rng(pid, 'government_type', gov, '', s, e, 'true', *gov_n, src=src)
    if seat:
        att_rng(pid, 'capital', seat, 'seat', s, e, 'true', *cap_n, cert=cap_cert, src=src)
    att_rng(pid, 'religion', rel, 'official', s, e, 'true', *rel_n, src=src)
    att_rng(pid, 'language', lang, 'official', s, e, 'true', *lang_n, src=src)
    if eth:
        att_rng(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', *eth_n, cert=eth_cert, src=src)
YHW = ('The cult of Yahweh at the royal shrines; Baal worship at court under the Omrides', '王家圣所之雅威崇拜；暗利王朝时宫廷崇拜巴力')
HEB = ('Old Hebrew, written in the Paleo-Hebrew script (the Samaria ostraca)', '古希伯来语，以古希伯来字母书写（撒马利亚陶片）')
std(ISR, '', ('Hereditary kingship, often seized by army commanders; a royal administration at Samaria', '世袭王权，屡为军队统帅所夺；撒马利亚之王室行政'), 'rel.yahwism', YHW,
    'lang.biblical_hebrew', HEB, 'eth.israelite', src='enwiki;' + LQA)
att_rng(ISR, 'capital', 'place.shechem', 'seat', -930, -925, 'false', 'Shechem, where Jeroboam I was made king, and Penuel', '耶罗波安一世受立之示剑及毗努伊勒', cert='disputed')
att_rng(ISR, 'capital', 'place.tirzah', 'seat', -925, -880, 'false', 'Tirzah under Jeroboam I\'s successors', '耶罗波安一世后继者所都之得撒', cert='disputed')
att_rng(ISR, 'capital', 'place.samaria', 'seat', -880, -720, 'true', 'Samaria, built by Omri', '暗利所建之撒马利亚')
std(JUD, 'place.jerusalem', ('Hereditary kingship of the House of David', '大卫家之世袭王权'), 'rel.yahwism', ('The cult of Yahweh in the Jerusalem temple, centralised by Hezekiah and Josiah', '耶路撒冷圣殿之雅威崇拜，希西家与约西亚使之集中'),
    'lang.biblical_hebrew', ('Old Hebrew (the Siloam inscription, the Lachish and Arad ostraca)', '古希伯来语（西罗亚铭文、拉吉与亚拉得陶片）'), 'eth.israelite', src='enwiki;' + MZR)
std(EDO, 'place.bozrah', ('Hereditary kingship', '世袭王权'), 'rel.canaanite_polytheism', ('The cult of Qos', '考斯神崇拜'), 'lang.edomite', ('Edomite, a Canaanite language', '以东语，迦南语之一'), 'eth.edomite',
    cap_n=('Bozrah (Busayra), the royal city with an Assyrian-style palace', '波斯拉（布塞拉），有亚述式宫殿之王城'), cap_cert='disputed', src='enwiki;' + LED)
std(MOA, 'place.dibon', ('Hereditary kingship', '世袭王权'), 'rel.canaanite_polytheism', ('The cult of Kemosh', '基抹神崇拜'), 'lang.moabite', ('Moabite (the Mesha stele)', '摩押语（米沙石碑）'), 'eth.moabite',
    cap_n=('Dibon, Mesha\'s city; Kir-hareseth (Kerak) the later royal fortress', '底本，米沙之城；后期王家要塞为吉珥哈列设（卡拉克）'), src='enwiki;' + CMS)
std(AMM, 'place.rabbath_ammon', ('Hereditary kingship', '世袭王权'), 'rel.canaanite_polytheism', ('The cult of Milkom', '米勒公神崇拜'), 'lang.ammonite', ('Ammonite (the Amman Citadel and Tell Siran inscriptions)', '亚扪语（安曼城堡与锡兰铭文）'), 'eth.ammonite', src='enwiki;' + LAM)
std(DAM, 'place.damascus', ('Hereditary kingship, seized by Hazael', '世袭王权，曾为哈薛所篡'), 'rel.west_semitic_polytheism', ('The cult of Hadad (Rimmon) of Damascus', '大马士革之哈达（临门）崇拜'), 'lang.old_aramaic', ('Old Aramaic (the Tel Dan stele)', '古阿拉姆语（但丘石碑）'), 'eth.aramean', src='enwiki;' + EJA)
if not A1:
    s_, e_ = whole(UNI)
    att_rng(UNI, 'government_type', 'gov.mon', '', s_, e_, 'true', 'Kingship over the Israelite tribes as the Bible describes it; whether it was a state or a chiefdom is disputed', '圣经所述统领以色列诸支派之王权；为国家抑或酋邦有争议', cert='disputed', src='enwiki;' + MZR)
    att_rng(UNI, 'capital', 'place.jerusalem', 'seat', -1010, -930, 'true', 'Jerusalem, taken by David in the biblical account; the size of the 10th-century town is disputed', '据圣经大卫所取之耶路撒冷；10世纪城邑之规模有争议', cert='disputed', src='enwiki;' + MZR)
    att_rng(UNI, 'capital', 'place.gibeah', 'seat', -1047, -1010, 'false', 'Gibeah, Saul\'s seat in the Bible', '圣经所载扫罗之居地基比亚', cert='disputed', src='enwiki;' + MZR)
    att_rng(UNI, 'religion', 'rel.yahwism', 'official', s_, e_, 'true', 'The cult of Yahweh; Solomon\'s temple is known only from the Bible', '雅威崇拜；所罗门圣殿仅见于圣经', cert='disputed', src='enwiki;' + MZR)
    att_rng(UNI, 'language', 'lang.biblical_hebrew', 'official', s_, e_, 'true', 'Early Hebrew; no royal inscription survives (the Khirbet Qeiyafa ostracon is of disputed language)', '早期希伯来语；无王室铭文存世（凯亚法陶片之语言有争议）', cert='disputed', src='enwiki;' + MZR)
    att_rng(UNI, 'ethnic_group', 'eth.israelite', 'ruling', s_, e_, 'true', 'The Israelite tribes', '以色列诸支派', cert='probable', src='enwiki;' + MZR)
PHN = ('Phoenician', '腓尼基语')
CNR = ('rel.canaanite_polytheism')
std(TYR, 'place.tyre', ('Hereditary kingship; a board of judges (shoftim) ruled c. 563–556', '世袭王权；约前563—前556年由士师（shoftim）会议治理'), CNR, ('Melqart, the Baal of Tyre, and Astarte', '推罗之巴力麦勒卡特与阿斯塔特'), 'lang.phoenician', PHN, 'eth.phoenician', src='enwiki;' + JAP)
att_rng(TYR, 'capital', 'place.sidon', 'secondary', -993, -701, 'false', 'Sidon, ruled by the kings of Tyre as "kings of the Sidonians"', '推罗诸王以“西顿人之王”兼治之西顿', cert='disputed')
if A3:
    std(SDA, 'place.sidon', ('Kingship of Sidon in revolt against Assyria', '反亚述之西顿王权'), CNR, ('Eshmun and Astarte', '埃什蒙与阿斯塔特'), 'lang.phoenician', PHN, 'eth.phoenician', src='enwiki;' + WBA)
std(SDP, 'place.sidon', ('Hereditary kingship of the Eshmunazar and Baalshillem houses, priests of Astarte', '埃什穆纳扎尔与巴阿尔希勒姆两家之世袭王权，兼阿斯塔特祭司'), CNR, ('Eshmun and Astarte (the temple of Eshmun at Bustan esh-Sheikh)', '埃什蒙与阿斯塔特（布斯坦谢赫之埃什蒙神庙）'), 'lang.phoenician', PHN, 'eth.phoenician', src='enwiki;' + ELA)
std(BYB, 'place.byblos', ('Hereditary kingship', '世袭王权'), CNR, ('Baalat Gebal, the Lady of Byblos', '比布鲁斯女神巴阿拉特-格巴勒'), 'lang.phoenician', ('Phoenician (the Byblian royal inscriptions)', '腓尼基语（比布鲁斯王室铭文）'), 'eth.phoenician', src='enwiki;' + CAH)
std(ARW, 'place.arwad', ('Hereditary kingship', '世袭王权'), CNR, ('Phoenician cults (Baal and Astarte)', '腓尼基诸神（巴力与阿斯塔特）'), 'lang.phoenician', PHN, 'eth.phoenician', src='enwiki;' + LAC)
PRL = ('Dagon, Baal-Zebub and the goddess of Ekron (Ptgyh), West Semitic and Aegean cults', '大衮、巴力西卜与以革伦女神（Ptgyh），西闪米特与爱琴海诸神')
PLG = ('Philistine; inscriptions in a local Canaanite script', '非利士语；以本地迦南文字书写之铭文')
for pid, seat in ((GAZ, 'place.gaza'), (ASK, 'place.ashkelon'), (ASD, 'place.ashdod'), (EKR, 'place.ekron')) + (((AS2, 'place.ashdod'),) if not A4 else ()):
    std(pid, seat, ('Hereditary kingship', '世袭王权'), 'rel.west_semitic_polytheism', PRL, 'lang.philistine', PLG, 'eth.philistine', src='enwiki;' + WBA)
att_rng(EKR, 'language', 'lang.phoenician', 'official', -712, -604, 'false', 'The royal dedicatory inscription is in a dialect close to Phoenician', '王室献祭铭文所用方言近于腓尼基语', src='enwiki;' + AEK)

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
EPOP = ('Population: estimate (order of magnitude; published estimates for the Iron Age kingdoms of the southern Levant, e.g. Broshi and Finkelstein\'s c. 350,000 for Israel and c. 110,000 for Judah in the 8th century, all give Population D).',
        '人口：估计（数量级；黎凡特南部铁器时代诸国之已发表估计，如布罗希与芬克尔斯坦所估8世纪以色列约35万、犹大约11万，均为人口等级D）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs} BCE, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”前{yrs.replace("–", "—前")}年多边形，{a:g}千平方公里。' + azh)
KI, KJ = 'Kingdom of Israel', 'Kingdom of Judah'
MEAS = {
    ISR: [E(16, -910, 0.26, 'Samaria, the Jezreel valley, Galilee and Gilead (Cliopatria\'s 1000–901 polygon draws the united monarchy).', '撒马利亚、耶斯列平原、加利利与基列（Cliopatria前1000—前901年多边形绘统一王国）。'),
          G(13.7, -860, 0.3, KI, '900–801'),
          G(13.4, -790, 0.35, KI, '800–751', 'Jeroboam II\'s recovered lands in Transjordan are partly outside it.', '耶罗波安二世收复之约旦河东之地部分在外。'),
          G(13.4, -745, 0.33, KI, '750–701', 'Drawn before the annexation of Galilee and Gilead (732).', '绘于加利利与基列被吞并（前732年）之前。'),
          E(3.5, -725, 0.15, 'the hill country of Samaria after Galilee and Gilead were annexed.', '加利利与基列被吞并后之撒马利亚山地。')],
    JUD: [G(3.7, -890, 0.075, KJ, '900–801', 'A small polygon of the Judaean hills; the Negev and the Shephelah are partly outside it.', '犹大山地之小多边形；内盖夫与谢费拉部分在外。', 'disputed'),
          G(3.7, -840, 0.085, KJ, '900–801', 'The same snapshot as the previous phase.', '与上一阶段同一快照。', 'disputed'),
          G(4.3, -770, 0.1, KJ, '800–751', 'Uzziah\'s hold on the Negev and Elath is partly outside it.', '乌西雅于内盖夫与以拉他之控制部分在外。', 'disputed'),
          G(4.3, -710, 0.12, KJ, '750–701', 'Drawn before Sennacherib took 46 towns (701).', '绘于辛那赫里布取四十六城（前701年）之前。', 'disputed'),
          E(6, -640, 0.115, 'the Judaean hills, the Shephelah regained in part and the Negev under Manasseh and Josiah.', '玛拿西与约西亚治下之犹大山地、部分收复之谢费拉与内盖夫。'),
          E(5, -600, 0.095, 'Judah before the Babylonian conquest.', '巴比伦征服前之犹大。')],
    EDO: ([E(9, -1000, 0.025, 'the Edomite highlands and the copper district of Faynan.', '以东高原与费南铜矿区。')] if not A2 else []) + [
          E(14, -800, 0.035, 'the plateau from the Wadi al-Hasa to the Gulf of Aqaba.', '自哈萨河谷至亚喀巴湾之高原。'),
          E(20, -700, 0.045, 'the plateau with the Arabah and the caravan routes.', '高原及阿拉巴谷地与商路。'),
          E(24, -580, 0.05, 'with the northern Negev after Judah\'s fall.', '含犹大亡后之内盖夫北部。')],
    MOA: ([E(5.5, -1000, 0.03, 'the Karak plateau south of the Arnon.', '亚嫩河以南之卡拉克高原。')] if not A2 else []) + [
          E(6, -880, 0.045, 'the plateau south of the Arnon, Medeba held by Israel.', '亚嫩河以南之高原，米底巴为以色列所据。'),
          E(9.5, -820, 0.06, 'with Medeba, Ataroth, Nebo and Jahaz won by Mesha.', '含米沙所取之米底巴、亚他录、尼波与雅杂。'),
          E(10.5, -700, 0.065, 'the plateau north and south of the Arnon.', '亚嫩河南北之高原。'),
          E(10, -595, 0.055, 'Moab before the Babylonian conquest.', '巴比伦征服前之摩押。')],
    AMM: ([E(4.5, -950, 0.025, 'the plateau round Rabbath Ammon.', '拉巴特亚扪周围之高原。')] if not A2 else []) + [
          E(5.5, -800, 0.035, 'the plateau round Rabbath Ammon to the Jabbok.', '拉巴特亚扪周围至雅博河之高原。'),
          E(7.5, -680, 0.05, 'with parts of Gilead after Israel\'s fall.', '含以色列亡后基列之一部。'),
          E(7.8, -595, 0.045, 'Ammon before the Babylonian conquest.', '巴比伦征服前之亚扪。')],
    DAM: ([E(12, -1000, 0.09, 'the Damascus oasis and southern Syria.', '大马士革绿洲与叙利亚南部。')] if not A2 else []) + [
          E(22, -860, 0.18, 'the Damascus oasis, the Hauran and the Beqaa.', '大马士革绿洲、豪兰与贝卡谷地。'),
          E(36, -820, 0.27, 'with the Golan and Israel\'s Transjordan under Hazael.', '含哈薛时之戈兰与以色列约旦河东之地。'),
          E(26, -760, 0.21, 'the kingdom after Hazael\'s conquests were lost.', '失哈薛所征服之地后之王国。')],
    TYR: [E(2.4, -950, 0.044, 'Tyre and Sidon with their mainland territories.', '推罗与西顿及其大陆领土。'),
          E(3.1, -850, 0.06, 'Tyre and Sidon with the mainland and Kition in Cyprus.', '推罗与西顿、大陆领土及塞浦路斯之基提翁。'),
          E(3.6, -720, 0.07, 'with the mainland coast from Akko to Sidon and Kition.', '含自阿卡至西顿之大陆海岸与基提翁。'),
          E(1.1, -670, 0.032, 'the island city and a small mainland territory after 701.', '前701年后之岛城与少许大陆领土。'),
          E(0.9, -560, 0.022, 'the island city after the siege.', '围城之后之岛城。'),
          E(1.4, -400, 0.042, 'the island city and the mainland territory under Persia.', '波斯时之岛城与大陆领土。')],
    SDP: [E(1.3, -560, 0.03, 'Sidon and its mainland territory.', '西顿及其大陆领土。'),
          E(2.1, -500, 0.042, 'with Dor and Joppa granted by the Persian king.', '含波斯王所赐之多珥与约帕。'),
          E(2.2, -380, 0.052, 'Sidon, the largest Phoenician city of the Persian period, with its territory.', '波斯时期最大之腓尼基城西顿及其领土。')],
    BYB: [E(0.8, -1050, 0.012, 'the city and its coastal plain.', '城邑及其沿海平原。'),
          E(0.95, -950, 0.016, 'the city and the coast from the Nahr Ibrahim to Batroun.', '城邑及自易卜拉欣河至巴特伦之海岸。'),
          E(1.05, -800, 0.018, 'the city and its coast.', '城邑及其海岸。'),
          E(1.15, -650, 0.021, 'the city and its coast.', '城邑及其海岸。'),
          E(1.25, -450, 0.024, 'the city and its coast under Persia.', '波斯时之城邑及其海岸。')],
    ARW: [E(0.9, -1000, 0.011, 'the island and its mainland towns.', '岛屿及其大陆诸镇。'),
          E(1.4, -800, 0.017, 'the island and the mainland from Amrit to Simyra.', '岛屿及自阿姆里特至西米拉之大陆。'),
          E(1.6, -650, 0.019, 'the island and its mainland towns.', '岛屿及其大陆诸镇。'),
          E(1.9, -450, 0.026, 'the island and its mainland towns under Persia.', '波斯时之岛屿及其大陆诸镇。')],
    GAZ: [E(1.3, -700, 0.023, 'the city and its hinterland to Raphia.', '城邑及至拉菲亚之腹地。')],
    ASK: [E(0.7, -730, 0.014, 'the city and its coastal hinterland.', '城邑及其沿海腹地。'),
          E(0.85, -650, 0.019, 'with Joppa and the towns lost by Sidqa restored in part.', '含部分复归之约帕及西德卡所失诸镇。')],
    ASD: [E(0.55, -712, 0.013, 'the city and its hinterland with Ashdod-Yam.', '城邑及其腹地与亚实突海港。')],
    EKR: [E(0.45, -660, 0.011, 'the city at Tel Miqne and the Judahite towns given by Sennacherib.', '米克尼遗址之城邑及辛那赫里布所赐之犹大诸镇。')],
}
if A3:
    MEAS[SDA] = [E(1.2, -678, 0.028, 'Sidon and its mainland territory.', '西顿及其大陆领土。')]
if not A4:
    MEAS[AS2] = [E(0.6, -680, 0.016, 'the city and its hinterland beside the Assyrian province.', '亚述行省之旁之城邑及其腹地。')]
if not A1:
    MEAS[UNI] = [G(20.1, -970, 0.3, KI, '1000–901', 'Cliopatria\'s polygon of the united monarchy, one modern reconstruction: the Bible\'s realm is far larger and the minimal readings (a polity of the Judaean hills) far smaller; Area D on every reading below 100 thousand km².', 'Cliopatria之统一王国多边形，为一种现代复原：圣经所述疆域大得多，最小之解读（犹大山地之政权）小得多；凡十万平方公里以下之解读均为面积等级D。', 'disputed')]
GRADED = LEG + NEW
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 7. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
for pid in (ISR, DAM, AMM, ARW, BYB):
    d.link_event('E02783', pid, 'party', '', source='enwiki;' + LQA)
ev('Shoshenq I\'s campaign in the Levant', '舍顺克一世之黎凡特远征', 'evt.invasion', -925, -925, [(JUD, 'affected', ''), (ISR, 'affected', '')],
   'Pharaoh Shoshenq I campaigned through Judah and Israel; his Karnak list names towns of both, and Kings records tribute from Rehoboam\'s Jerusalem.',
   '法老舍顺克一世征伐犹大与以色列；其卡纳克名单列两国诸城，列王纪载罗波安时耶路撒冷纳贡。', certainty='probable', start_precision='circa', end_precision='circa')
ev('Mesha\'s revolt', '米沙之叛', 'evt.revolt', -850, -850, [(MOA, 'party', 'phase'), (ISR, 'affected', '')],
   'Mesha of Moab threw off Israel\'s rule after Ahab\'s death and took Ataroth, Nebo and Jahaz; a campaign of Israel, Judah and Edom against Moab failed (2 Kings 3).',
   '摩押王米沙于亚哈死后摆脱以色列之统治，取亚他录、尼波与雅杂；以色列、犹大与以东联军征摩押未果（列王纪下3章）。', src='enwiki;' + CMS, start_precision='circa', end_precision='circa')
ev('Jehu\'s coup', '耶户政变', 'evt.coup', -841, -841, [(ISR, 'party', 'phase'), (JUD, 'affected', '')],
   'The army commander Jehu killed Joram of Israel and Ahaziah of Judah and wiped out the house of Omri; he then paid tribute to Shalmaneser III.',
   '军队统帅耶户杀以色列之约兰与犹大之亚哈谢，尽灭暗利家；随后向沙尔马那塞尔三世纳贡。')
ev('Shalmaneser III\'s campaign of 841', '沙尔马那塞尔三世前841年之远征', 'evt.invasion', -841, -841, [(DAM, 'affected', ''), (ISR, 'affected', ''), (TYR, 'affected', '')],
   'Shalmaneser III defeated Hazael, besieged Damascus and received tribute from Jehu of Israel and from Tyre and Sidon (the Black Obelisk).',
   '沙尔马那塞尔三世败哈薛，围大马士革，受以色列之耶户及推罗与西顿之贡（黑色方尖碑）。', certainty='certain', src='enwiki;' + EJA)
ev('Hazael\'s wars against Israel and Judah', '哈薛攻以色列与犹大之战', 'evt.war', -842, -800, [(DAM, 'party', 'phase'), (ISR, 'affected', ''), (JUD, 'affected', '')],
   'Hazael of Damascus took Israel\'s lands east of the Jordan, destroyed Gath and made Jehoash of Judah pay tribute; the Tel Dan stele claims his victory over the kings of Israel and the House of David.',
   '大马士革之哈薛取以色列约旦河东之地，毁迦特，使犹大之约阿施纳贡；但丘石碑称其胜以色列王与大卫家之王。', src='enwiki;' + MZR, start_precision='', end_precision='circa')
ev('Syro-Ephraimite war', '叙利亚-以法莲战争', 'evt.war', -734, -732, [(DAM, 'party', 'end'), (ISR, 'party', 'phase'), (JUD, 'affected', 'phase')],
   'Rezin of Damascus and Pekah of Israel attacked Judah; Ahaz appealed to Tiglath-Pileser III, who took Damascus (732), executed Rezin and annexed Galilee and Gilead.',
   '大马士革之利汛与以色列之比加攻犹大；亚哈斯求助于提格拉-帕拉萨尔三世，其取大马士革（前732年），处死利汛，吞并加利利与基列。', certainty='certain', src='enwiki;' + EJA)
ev('Tiglath-Pileser III\'s campaign in Philistia', '提格拉-帕拉萨尔三世征非利士', 'evt.invasion', -734, -734, [(GAZ, 'affected', 'start'), (ASK, 'affected', 'start')],
   'Tiglath-Pileser III marched down the coast to the Brook of Egypt; Hanunu of Gaza fled to Egypt and was later reinstated, and Mitinti of Ashkelon became a tributary.',
   '提格拉-帕拉萨尔三世沿海岸南下至埃及小河；加沙之哈努努逃往埃及，后复位，亚实基伦之米廷提成为纳贡者。', certainty='certain', src='enwiki;' + WBA)
ev('Fall of Samaria', '撒马利亚陷落', 'evt.siege', -724, -720, [(ISR, 'affected', 'end'), (ASY, 'party', '')],
   'Shalmaneser V besieged Samaria for three years; Sargon II completed its capture, deported 27,290 people and made Israel the province of Samaria.',
   '沙尔马那塞尔五世围撒马利亚三年；萨尔贡二世完成攻取，迁民二万七千二百九十人，以以色列为撒马利亚省。', certainty='certain', src='enwiki;' + LQA, start_precision='', end_precision='circa')
ev('Battle of Raphia', '拉菲亚之战', 'evt.battle', -720, -720, [(GAZ, 'party', ''), (ASY, 'party', '')],
   'Sargon II defeated Hanunu of Gaza and an Egyptian army at Raphia, sacked the town and carried Hanunu off to Assur.',
   '萨尔贡二世于拉菲亚败加沙之哈努努及埃及军，劫掠该城，将哈努努押往亚述城。', certainty='certain', src='enwiki;' + WBA)
ev('Revolt of Ashdod', '亚实突之叛', 'evt.revolt', -713, -711, [(ASD, 'party', 'end'), (JUD, 'party', ''), (EDO, 'party', ''), (MOA, 'party', ''), (ASY, 'party', '')],
   'Azuri and then Yamani of Ashdod withheld tribute and drew Judah, Edom, Moab and Egypt into a revolt; Sargon II\'s army took Ashdod (711) and made it a province.',
   '亚实突之阿祖里与亚马尼先后拒纳贡，联合犹大、以东、摩押与埃及起事；萨尔贡二世之军取亚实突（前711年），以为行省。', src='enwiki;' + OSG, start_precision='circa', end_precision='')
ev('Sennacherib\'s campaign in the Levant', '辛那赫里布之黎凡特远征', 'evt.invasion', -701, -701,
   [(ASY, 'party', ''), (JUD, 'affected', ''), (TYR, 'affected', 'phase'), (ASK, 'affected', 'phase'), (EKR, 'affected', ''), (GAZ, 'party', ''), (ARW, 'party', 'phase'), (BYB, 'party', '')],
   'Sennacherib drove Luli of Tyre to Cyprus, deported Sidqa of Ashkelon, defeated the Egyptians at Eltekeh, restored Padi to Ekron, took 46 towns of Judah and besieged Jerusalem, where Hezekiah submitted and paid tribute.',
   '辛那赫里布逐推罗之卢里至塞浦路斯，流放亚实基伦之西德卡，于伊利提基败埃及人，使帕迪复位于以革伦，取犹大四十六城，围耶路撒冷，希西家臣服纳贡。', certainty='certain', src='enwiki;' + WBA)
if A3:
    ev('Esarhaddon\'s siege of Sidon', '以撒哈顿围西顿', 'evt.siege', -680, -677, [(SDA, 'affected', 'end'), (ASY, 'party', '')],
       'Esarhaddon besieged Sidon for three years, took and destroyed it, beheaded Abdi-Milkutti and Sanduarri and built Kar-Esarhaddon on its land.',
       '以撒哈顿围西顿三年，取而毁之，斩阿卜迪-米尔库提与桑杜阿里，于其地建卡尔-以撒哈顿。', certainty='certain', src='enwiki;' + WBA, start_precision='circa', end_precision='')
ev('Esarhaddon\'s treaty with Baal of Tyre', '以撒哈顿与推罗巴力之约', 'evt.treaty', -675, -675, [(TYR, 'party', ''), (ASY, 'party', '')],
   'Esarhaddon bound Baal I of Tyre by a treaty that placed an Assyrian official beside him and regulated Tyre\'s shipping and trade.',
   '以撒哈顿与推罗之巴力一世立约，于其侧设亚述官员，并规定推罗之航运与贸易。', start_precision='circa', end_precision='circa')
ev('Battle of Carchemish', '卡尔凯美什之战', 'evt.battle', -605, -605, [(NBE, 'party', ''), (EDO, 'affected', 'phase'), (MOA, 'affected', 'phase'), (AMM, 'affected', 'phase'), (JUD, 'affected', '')],
   'Nebuchadnezzar, crown prince of Babylon, destroyed the Egyptian army of Necho II at Carchemish; the kingdoms of the southern Levant passed under Babylonian overlordship.',
   '巴比伦王储尼布甲尼撒于卡尔凯美什歼尼科二世之埃及军；黎凡特南部诸国转归巴比伦宗主权之下。', certainty='certain', src='enwiki;' + JNH)
for pid in (TYR, SDP, BYB, ARW):
    d.link_event('E02806', pid, 'affected', 'phase', source=W)
ev('Battle of Megiddo', '米吉多之战', 'evt.battle', -609, -609, [(JUD, 'affected', 'phase')],
   'Josiah of Judah met Necho II at Megiddo as the Egyptian army marched to help Assyria and was killed; Necho deposed his son Jehoahaz.',
   '埃及军北上援亚述时，犹大之约西亚于米吉多迎击尼科二世而战死；尼科废其子约哈斯。', certainty='certain', src='enwiki;' + MZR)
ev('Nebuchadnezzar II\'s campaign in Philistia', '尼布甲尼撒二世征非利士', 'evt.invasion', -604, -604, [(NBE, 'party', ''), (ASK, 'affected', 'end'), (EKR, 'affected', 'end'), (GAZ, 'affected', 'end')] + ([(AS2, 'affected', 'end')] if not A4 else []),
   'Nebuchadnezzar II took and destroyed Ashkelon in the winter of 604 and Ekron in the same campaign, deporting their people; the Philistine kingdoms ended.',
   '尼布甲尼撒二世于前604年冬取亚实基伦毁之，同役毁以革伦，迁其民；非利士诸国终。', certainty='certain', src='enwiki;' + JNH)
ev('Siege of Jerusalem (597 BCE)', '耶路撒冷之围（前597年）', 'evt.siege', -597, -597, [(NBE, 'party', ''), (JUD, 'affected', '')],
   'Nebuchadnezzar II took Jerusalem, deported Jehoiachin and the elite to Babylon and set Zedekiah on the throne (the Babylonian Chronicle).',
   '尼布甲尼撒二世取耶路撒冷，流放约雅斤及贵族至巴比伦，立西底家为王（《巴比伦编年史》）。', certainty='certain', src='enwiki;' + MZR)
ev('Fall of Jerusalem (587 BCE)', '耶路撒冷陷落（前587年）', 'evt.siege', -589, -587, [(NBE, 'party', ''), (JUD, 'affected', 'end'), (AMM, 'party', '')],
   'After Zedekiah\'s revolt Nebuchadnezzar II besieged Jerusalem, took it, burned the temple and deported much of the population; Ammon\'s king later backed Gedaliah\'s murderer.',
   '西底家起事后，尼布甲尼撒二世围耶路撒冷，攻取之，焚圣殿，迁其民之大部；亚扪王后支持刺杀基大利者。', certainty='certain', src='enwiki;' + MZR, start_precision='circa', end_precision='')
ev('Siege of Tyre (586–573 BCE)', '推罗之围（前586—前573年）', 'evt.siege', -586, -573, [(NBE, 'party', ''), (TYR, 'affected', 'phase')],
   'Nebuchadnezzar II besieged Tyre for thirteen years under Ithobaal III; the city submitted on terms, and the royal family was later held at Babylon.',
   '尼布甲尼撒二世于谒巴力三世时围推罗十三年；该城有条件归顺，王族后被扣于巴比伦。', src='enwiki;' + JAP, start_precision='circa', end_precision='circa')
ev('Nebuchadnezzar II\'s campaign against Ammon and Moab', '尼布甲尼撒二世征亚扪与摩押', 'evt.annexation', -582, -582, [(NBE, 'party', ''), (AMM, 'affected', 'end'), (MOA, 'affected', 'end')],
   'In his 23rd year Nebuchadnezzar II campaigned in Coele-Syria and subdued Ammon and Moab (Josephus), which became Babylonian provinces.',
   '尼布甲尼撒二世于其第二十三年征叙利亚低地，制服亚扪与摩押（约瑟夫斯），二国成为巴比伦行省。', certainty='disputed', src='enwiki;' + LAM)
ev('Nabonidus\' campaign in Edom', '那波尼德征以东', 'evt.annexation', -553, -553, [(NBE, 'party', ''), (EDO, 'affected', 'end')],
   'Nabonidus campaigned through Edom on his way to Tayma; a relief at Sela commemorates him, and the Edomite kingdom disappears.',
   '那波尼德往泰马途中征以东；塞拉有其纪念浮雕，以东王国自此消失。', certainty='probable', src='enwiki;' + LED, start_precision='circa', end_precision='circa')
ev('Revolt of Tennes', '坦内斯之叛', 'evt.revolt', -351, -346, [(SDP, 'party', 'end'), (ACH, 'party', '')],
   'Tennes of Sidon led the Phoenician cities in revolt against Artaxerxes III; the king took Sidon, which burned with many of its people, and Tennes was executed.',
   '西顿之坦内斯领导腓尼基诸城反阿尔塔薛西斯三世；国王取西顿，城焚，民多死，坦内斯被处死。', certainty='probable', src='enwiki;' + ELA, start_precision='circa', end_precision='circa')
ev('Submission of Byblos and Arwad to Alexander', '比布鲁斯与阿尔瓦德降亚历山大', 'evt.annexation', -333, -333, [(MAC, 'party', ''), (BYB, 'affected', 'end'), (ARW, 'affected', 'end')],
   'After Issus Gerostratos of Arwad, through his son Straton, and Aynel of Byblos submitted to Alexander and their ships joined the siege of Tyre.',
   '伊苏斯战后，阿尔瓦德之格罗斯特拉托斯经其子斯特拉同、比布鲁斯之艾恩埃勒降亚历山大，其舰加入围推罗之役。', certainty='certain', src='enwiki;' + ELA)
ev('Siege of Tyre (332 BCE)', '推罗之围（前332年）', 'evt.siege', -332, -332, [(MAC, 'party', ''), (TYR, 'affected', 'end')],
   'Alexander besieged the island city for seven months, built a mole to it and took it by storm; many of its people were killed or sold.',
   '亚历山大围岛城七月，筑堤通之，强攻而取；其民多被杀或被卖。', certainty='certain', src='enwiki;' + ELA)

# ------------------------------------------------------------------ 8. records (exclusions.csv)
REC = [dict(name_en='Gath', name_zh='迦特', start=-1150, end=-830, outcome='i4', region_id=WA, source='enwiki', related_polity_id=DAM,
            reason_en='Tested (S184 C053): the Philistine city at Tell es-Safi, destroyed by Hazael of Damascus (c. 830; the siege works found in its excavations); its kings (Achish, Maoch) are known only from the Bible, and no contemporary record names a ruler of Gath (R3 test: i4; S189)',
            reason_zh='经检验（S184 C053）：萨菲丘之非利士城市，为大马士革之哈薛所毁（约前830年；发掘所见围城工事）；其王（亚吉、玛俄）仅见于圣经，无同时代记载载迦特之统治者（R3检验：i4；S189）'),
       dict(name_en='Sidon before 701 BCE', name_zh='前701年以前之西顿', start=-1100, end=-701, outcome='i4', region_id=WA, source='enwiki;' + TP1, related_polity_id=TYR,
            reason_en='The city of Sidon appears in Tiglath-Pileser I\'s inscription (c. 1100), the Story of Wenamun and Shalmaneser III\'s tribute lists, but no contemporary record names a king of Sidon apart from the kings of Tyre, who called themselves "kings of the Sidonians" and ruled Sidon until 701 (Ithobaal I, Luli); so no Sidonian kingdom of its own can be shown (R3 test: i4; S189)',
            reason_zh='西顿城见于提格拉-帕拉萨尔一世铭文（约前1100年）、《温阿蒙历险记》与沙尔马那塞尔三世之纳贡名单，然无同时代记载载推罗诸王以外之西顿王；推罗诸王自称“西顿人之王”，至前701年兼治西顿（谒巴力一世、卢里）；故无从证明西顿自有王国（R3检验：i4；S189）')]
if A4:
    REC.append(dict(name_en='Ashdod after 711 BCE (Mitinti, Ahimilki)', name_zh='前711年以后之亚实突（米廷提、阿希米尔基）', start=-701, end=-604, outcome='i5_v1', region_id=WA, source='enwiki;' + AST + ';' + OSG, related_polity_id=ASY,
                    reason_en='Sargon II annexed Ashdod as a province in 711; the kings named there from 701 (Mitinti, who received Judahite towns from Sennacherib, and Ahimilki under Esarhaddon and Ashurbanipal) ruled a vassal kingdom that Assyria restored beside its province, with no tie to the house of Azuri shown (V1: kingship granted by the overlord; Tadmor; Aster) (S189 D4 a)',
                    reason_zh='萨尔贡二世于前711年并亚实突为行省；自前701年见于该地之王（受辛那赫里布所赐犹大诸城之米廷提，及以撒哈顿与亚述巴尼拔时之阿希米尔基）统治亚述于其行省之旁复立之附庸王国，与阿祖里一家无可证之联系（V1：宗主所授之王位；塔德莫尔；阿斯特）（S189 D4 a）'))
if not A3:
    REC.append(dict(name_en='Sidon under Tuba\'lu and Abdi-Milkutti', name_zh='图巴卢与阿卜迪-米尔库提治下之西顿', start=-701, end=-677, outcome='i5_v1', region_id=WA, source='enwiki;' + WBA + ';' + LSI, related_polity_id=ASY,
                    reason_en='After 701 Sennacherib set Tuba\'lu on the throne of Sidon (V1: a king installed by the overlord); his successor Abdi-Milkutti\'s rising (c. 680–677) is read as an Assyrian vassal\'s revolt, ended by Esarhaddon\'s destruction of the city and its annexation (S189 D3 b)',
                    reason_zh='前701年后辛那赫里布立图巴卢为西顿王（V1：宗主所立之王）；其后继者阿卜迪-米尔库提之起事（约前680—前677年）视为亚述附庸之叛，以以撒哈顿毁城并吞其地而终（S189 D3 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 9. administrations (W10): none — every polity's land passes to Assyria, Babylon, Persia or Macedonia, all in the data

# ------------------------------------------------------------------ 10. relations
REL = [(ISR, ASY, 'merged_into', -720, '', 'Sargon II took Samaria and made Israel a province.', '萨尔贡二世取撒马利亚，以以色列为行省。', 'certain'),
       (DAM, ASY, 'merged_into', -732, '', 'Tiglath-Pileser III took Damascus and made it a province.', '提格拉-帕拉萨尔三世取大马士革，以为行省。', 'certain'),
       (JUD, NBE, 'merged_into', -587, '', 'Nebuchadnezzar II took Jerusalem; Judah became a Babylonian province.', '尼布甲尼撒二世取耶路撒冷；犹大成为巴比伦行省。', 'certain'),
       (EDO, NBE, 'merged_into', -553, '', 'Nabonidus campaigned in Edom.', '那波尼德征以东。', 'disputed'),
       (MOA, NBE, 'merged_into', -582, '', 'Nebuchadnezzar II made Moab a province.', '尼布甲尼撒二世以摩押为行省。', 'disputed'),
       (AMM, NBE, 'merged_into', -582, '', 'Nebuchadnezzar II made Ammon a province.', '尼布甲尼撒二世以亚扪为行省。', 'disputed'),
       (GAZ, NBE, 'merged_into', -604, '', 'Nebuchadnezzar II subdued Philistia.', '尼布甲尼撒二世征服非利士。', 'disputed'),
       (ASK, NBE, 'merged_into', -604, '', 'Nebuchadnezzar II destroyed Ashkelon.', '尼布甲尼撒二世毁亚实基伦。', 'certain'),
       (EKR, NBE, 'merged_into', -604, '', 'Nebuchadnezzar II destroyed Ekron.', '尼布甲尼撒二世毁以革伦。', 'certain'),
       (ASD, ASY, 'merged_into', -711, '', 'Sargon II made Ashdod a province.', '萨尔贡二世以亚实突为行省。', 'certain'),
       (SDP, ACH, 'merged_into', -346, '', 'Artaxerxes III took Sidon and installed Evagoras II.', '阿尔塔薛西斯三世取西顿，立埃瓦戈拉斯二世。', 'probable'),
       (TYR, MAC, 'merged_into', -332, '', 'Alexander took Tyre.', '亚历山大取推罗。', 'certain'),
       (BYB, MAC, 'merged_into', -333, '', 'Byblos submitted to Alexander.', '比布鲁斯降亚历山大。', 'certain'),
       (ARW, MAC, 'merged_into', -333, '', 'Arwad submitted to Alexander.', '阿尔瓦德降亚历山大。', 'certain')]
if A3:
    REL.append((SDA, ASY, 'merged_into', -677, '', 'Esarhaddon destroyed Sidon and made its land a province.', '以撒哈顿毁西顿，以其地为行省。', 'certain'))
if not A4:
    REL += [(AS2, ASD, 'restoration_of', '', '', 'The kingship of Ashdod restored after Sargon II\'s province (D4 b).', '萨尔贡二世设行省后亚实突王位复立（D4 b）。', 'disputed'),
            (AS2, NBE, 'merged_into', -604, '', 'Nebuchadnezzar II subdued Philistia.', '尼布甲尼撒二世征服非利士。', 'disputed')]
if not A1:
    REL += [(ISR, UNI, 'split_from', -930, '', 'In the biblical account the northern tribes rejected Rehoboam; the earlier unity is disputed.', '据圣经，北方诸支派拒罗波安；此前之统一有争议。', 'disputed'),
            (UNI, JUD, 'succeeded_by', '', '', 'The House of David continued in Judah (the Tel Dan stele names it); the earlier unity is disputed.', '大卫家延续于犹大（但丘石碑载其名）；此前之统一有争议。', 'disputed')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ISR, 'Kingdom of Israel', 'same', 'Q3185305', 'Snapshots 1000–701 BCE (13.4–20.1 thousand km²); the data has c. 930–720 (date_check: Cliopatria starts 70 years earlier with the united monarchy, whose Wikidata item it carries, and its last snapshot runs past 720)',
   '快照前1000—前701年（1.34万至2.01万平方公里）；本数据为约前930—前720年（date_check：Cliopatria起始早70年，含统一王国，并用其维基数据条目；末快照延至前720年之后）')
if not A1:
    CW(UNI, 'Kingdom of Israel', 'part', 'Q3185305', 'The snapshot 1000–901 BCE (20.1 thousand km²) of Cliopatria\'s "Kingdom of Israel" draws the united monarchy and carries its Wikidata item; the data has c. 1047–930 (date_check: one reconstruction of a disputed extent)', 'Cliopatria“Kingdom of Israel”前1000—前901年快照（2.01万平方公里）绘统一王国并用其维基数据条目；本数据为约前1047—前930年（date_check：范围有争议，此为一种复原）')
CW(JUD, 'Kingdom of Judah', 'same', 'Q48685', 'Snapshots 900–701 BCE (3.7–4.3 thousand km²); the data has c. 930–587 (date_check: Cliopatria starts 30 years later and ends 114 years earlier)',
   '快照前900—前701年（3,700至4,300平方公里）；本数据为约前930—前587年（date_check：Cliopatria起始晚30年，终止早114年）')
for pid, nm in ((TYR, 'Tyre'), (BYB, 'Byblos'), (ARW, 'Arwad'), (SDP, 'Sidon')):
    CW(pid, 'Phoenicia', 'part', 'Q41642', f'{nm} is one of the cities of the composite "Phoenicia" (snapshots 1150–501 BCE, 12.5–35.1 thousand km², member of "(Phoenician Empire)")',
       f'{nm}为合成实体“Phoenicia”（快照前1150—前501年，1.25万至3.51万平方公里，属“(Phoenician Empire)”）诸城之一')
for pid, nm in ((GAZ, 'Gaza'), (ASK, 'Ashkelon'), (ASD, 'Ashdod'), (EKR, 'Ekron')):
    CW(pid, 'Philistia', 'part', 'Q7185566', f'{nm} is one of the cities of the composite "Philistia" (snapshots 1150–701 BCE, 3.1–10.9 thousand km²)',
       f'{nm}为合成实体“Philistia”（快照前1150—前701年，3,100至1.09万平方公里）诸城之一')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #14 Old Kingdom of Egypt (A C A A A B), #6 Western Qin (typical
#     small state); the Assyrian phases of S188 for the great powers; small kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
CT = g('C', 'Iron working, chariots and walled towns standard for the region.', '铁器、战车与城墙为本地区通行技术。')
SC = g('C', 'Farming villages and towns; literacy confined to scribes.', '农村与城镇；识字限于书吏。')
CU = g('C', 'Temples and short inscriptions in the common tradition.', '神庙与短铭，属共同传统。')
GC = g('C', 'Hereditary kingship with officials.', '世袭王权，设官员。')
EC = g('C', 'Farming and herding with local trade.', '农牧与地方贸易。')
EP = g('B', 'Maritime trade in timber, metals and purple cloth.', '木材、金属与紫布之海上贸易。')
TP = g('B', 'Shipbuilding, purple dye and glass.', '造船、紫染与玻璃。')
RT = {}
RT[ISR] = [
    CC(EC, g('C', 'Wars with Judah and Damascus.', '与犹大及大马士革交战。'), CU, CT, g('C', 'Three short-lived houses in 45 years.', '四十五年间三家短祚。'), SC),
    CC(g('B', 'Samaria\'s ivories and trade with Tyre.', '撒马利亚之象牙与对推罗之贸易。'), g('B', '2,000 chariots at Qarqar; Moab subdued.', '卡尔卡尔战车二千；制服摩押。'),
       g('B', 'The palace of Samaria and its ivory work.', '撒马利亚宫殿与象牙工艺。'), CT, g('B', 'A new capital and fortified cities.', '新都与筑城。'), SC),
    CC(g('B', 'Royal estates of the Samaria ostraca.', '撒马利亚陶片所载王室庄园。'), g('B', 'Lost Transjordan, then won it back under Jeroboam II.', '先失约旦河东，耶罗波安二世时收复。'),
       g('B', 'The prophets Amos and Hosea.', '先知阿摩司与何西阿。'), CT, g('B', 'A dynasty of four generations.', '历四代之王朝。'), SC),
    CC(g('C', 'Heavy tribute to Assyria.', '向亚述纳重贡。'), g('C', 'Lost Galilee and Gilead.', '失加利利与基列。'), CU, CT, g('D', 'Four kings murdered in ten years.', '十年间四王遇弑。'), SC),
    CC(EC, g('D', 'Samaria besieged and taken.', '撒马利亚被围攻陷。'), CU, CT, GC, SC)]
RT[JUD] = [
    CC(EC, g('C', 'Shoshenq\'s raid and the border war with Israel.', '舍顺克之侵掠与对以色列之边界战争。'), CU, CT, GC, SC),
    CC(EC, g('C', 'Lost Edom; threatened by Hazael.', '失以东；受哈薛威胁。'), CU, CT, g('C', 'Athaliah\'s usurpation and restoration.', '亚他利雅篡位与复辟。'), SC),
    CC(g('B', 'Uzziah\'s farms and the Elath trade.', '乌西雅之农业与以拉他贸易。'), g('B', 'Amaziah beat Edom.', '亚玛谢败以东。'), CU, CT, GC, SC),
    CC(g('B', 'Royal storage jars (lmlk) and olive oil.', '王室储罐（lmlk）与橄榄油。'), g('C', 'Lost 46 towns to Sennacherib.', '四十六城失于辛那赫里布。'),
       g('B', 'The Siloam inscription; Hezekiah\'s cult reform.', '西罗亚铭文；希西家之祭祀改革。'), g('B', 'The Siloam tunnel.', '西罗亚水道。'), g('B', 'A royal administration of the storage jars.', '储罐所示之王室行政。'), SC),
    CC(g('B', 'Recovery under Assyrian vassalage.', '亚述附庸时期之复苏。'), g('C', 'A vassal; Josiah died at Megiddo.', '附庸；约西亚死于米吉多。'),
       g('A', 'Josiah\'s reform and Deuteronomy, core of the Hebrew Bible.', '约西亚之改革与申命记，希伯来圣经之核心。'), CT, g('B', 'A long, stable reign and Josiah\'s reforms.', '长期稳定之治与约西亚之改革。'), SC),
    CC(EC, g('D', 'Two revolts crushed by Babylon.', '两次起事为巴比伦所平。'), g('B', 'The Lachish letters and Jeremiah.', '拉吉信札与耶利米。'), CT, g('D', 'Kings set up by Egypt and Babylon.', '诸王为埃及与巴比伦所立。'), SC)]
RT[EDO] = ([CC(le('C', 'herding and copper.', '畜牧与铜。'), le('C', 'no records of its own.', '无自身记载。'), le('C', 'no inscriptions.', '无铭文。'), CT, le('C', 'a kingdom is disputed.', '王国之存在有争议。'), SC)] if not A2 else []) + [
    CC(EC, g('C', 'Won its revolt; lost to Amaziah.', '叛乱成功；败于亚玛谢。'), CU, CT, le('C', 'no king named.', '无王见名。'), SC),
    CC(g('B', 'The Arabian caravan trade.', '阿拉伯商路贸易。'), g('C', 'Joined the revolt of 711.', '参与前711年之叛。'), CU, CT, g('C', 'A palace at Busayra.', '布塞拉之宫殿。'), SC),
    CC(EC, g('C', 'Spread into the Negev.', '扩展至内盖夫。'), CU, CT, GC, SC)]
RT[MOA] = ([CC(le('C', 'herding and farming.', '畜牧与农耕。'), le('C', 'no records of its own.', '无自身记载。'), le('C', 'no inscriptions.', '无铭文。'), CT, le('C', 'kings known only from the Bible.', '诸王仅见于圣经。'), SC)] if not A2 else []) + [
    CC(EC, g('C', 'Lost Medeba to Omri.', '米底巴失于暗利。'), CU, CT, GC, SC),
    CC(EC, g('B', 'Mesha retook Medeba, Nebo and Jahaz.', '米沙收复米底巴、尼波与雅杂。'), g('B', 'The Mesha stele, the longest inscription of the region.', '米沙石碑，本地区最长之铭文。'), CT, GC, SC),
    CC(EC, g('C', 'A tributary; beat the Qedarites.', '纳贡者；败基达人。'), CU, CT, GC, SC),
    CC(EC, g('D', 'Conquered by Babylon.', '为巴比伦所灭。'), CU, CT, GC, SC)]
RT[AMM] = ([CC(le('C', 'herding and farming.', '畜牧与农耕。'), le('C', 'no records of its own.', '无自身记载。'), le('C', 'no inscriptions.', '无铭文。'), CT, le('C', 'kings known only from the Bible.', '诸王仅见于圣经。'), SC)] if not A2 else []) + [
    CC(EC, g('C', 'Troops at Qarqar.', '派兵赴卡尔卡尔。'), CU, CT, le('C', 'one king named.', '仅一王见名。'), SC),
    CC(g('B', 'Prosperity of the plateau under Assyria.', '亚述时高原之繁荣。'), g('C', 'A tributary.', '纳贡者。'), g('B', 'The Tell Siran bottle and royal seals.', '锡兰青铜瓶与王室印章。'), CT, GC, SC),
    CC(EC, g('D', 'Conquered by Babylon.', '为巴比伦所灭。'), CU, CT, GC, SC)]
RT[DAM] = ([CC(le('C', 'the Damascus oasis.', '大马士革绿洲。'), le('C', 'no records of its own.', '无自身记载。'), le('C', 'no inscriptions.', '无铭文。'), CT, le('C', 'kings known from the Bible.', '诸王见于圣经。'), SC)] if not A2 else []) + [
    CC(g('B', 'Trade quarters in Samaria and the oasis.', '撒马利亚之商区与绿洲。'), g('B', 'Led the coalition of twelve kings at Qarqar.', '率十二王联军于卡尔卡尔。'), CU, CT, g('B', 'Hadadezer\'s leadership of the coalition.', '哈大底谢统领联军。'), SC),
    CC(g('B', 'Tribute of the southern Levant.', '黎凡特南部之贡赋。'), g('A', 'Hazael ruled from Gath to the Euphrates bend; withstood Shalmaneser III.', '哈薛控制自迦特至幼发拉底河曲；抵御沙尔马那塞尔三世。'),
       g('B', 'The Tel Dan stele and Aramaic inscriptions.', '但丘石碑与阿拉姆语铭文。'), CT, g('B', 'A hegemony over neighbouring kings.', '对邻国诸王之霸权。'), SC),
    CC(EC, g('C', 'Lost to Zakkur and Assyria; fell in 732.', '败于扎库尔与亚述；前732年亡。'), CU, CT, GC, SC)]
if not A1:
    RT[UNI] = [CC(le('C', 'hill-country farming; the 10th-century economy is known from disputed sites.', '山地农耕；10世纪之经济仅见于有争议之遗址。'),
                  le('C', 'wars known only from the Bible.', '战事仅见于圣经。'),
                  le('C', 'no inscriptions of its own; Tel Dan\'s "House of David" is a century later.', '无自身铭文；但丘之“大卫家”晚一个世纪。'),
                  le('C', 'casemate walls at Khirbet Qeiyafa, of disputed date and attribution.', '凯亚法之双层城墙，年代与归属有争议。'),
                  le('C', 'a state or a chiefdom is disputed.', '为国家抑或酋邦有争议。'), SC)]
RT[TYR] = [
    CC(EP, g('C', 'No wars recorded.', '无战争记载。'), CU, TP, GC, SC),
    CC(g('A', 'Trade and colonies from Cyprus to Carthage.', '自塞浦路斯至迦太基之贸易与殖民。'), g('B', 'A war fleet; colonies held.', '战舰；保有殖民地。'),
       g('B', 'The Phoenician alphabet carried west by its traders.', '其商人将腓尼基字母传至西方。'), TP, g('B', 'Kingship over Tyre and Sidon.', '兼治推罗与西顿之王权。'), SC),
    CC(g('A', 'Mediterranean trade at its height.', '地中海贸易臻于鼎盛。'), g('B', 'Withstood Shalmaneser V for five years.', '抵御沙尔马那塞尔五世五年。'), CU, TP, g('B', 'Kingship over Tyre and Sidon.', '兼治推罗与西顿之王权。'), SC),
    CC(g('B', 'Island trade praised by Ezekiel.', '以西结所称之岛城贸易。'), g('B', 'Withstood Nebuchadnezzar for thirteen years.', '抵御尼布甲尼撒十三年。'), CU, TP, GC, SC),
    CC(EC, g('C', 'No wars under Babylon.', '巴比伦时无战事。'), CU, CT, g('C', 'Judges and kings fetched from Babylon.', '士师与自巴比伦迎回之王。'), SC),
    CC(EP, g('B', 'Its fleet; resisted Alexander seven months.', '其舰队；抵御亚历山大七月。'), CU, TP, GC, SC)]
if A3:
    RT[SDA] = [CC(EC, g('C', 'A three-year siege, lost.', '围城三年而陷。'), CU, CT, le('C', 'one king acting on his own.', '仅一王自主行事。'), SC)]
RT[SDP] = [
    CC(EP, g('C', 'No wars recorded.', '无战争记载。'), g('B', 'The temple of Eshmun.', '埃什蒙神庙。'), TP, GC, SC),
    CC(EP, g('B', 'The largest Phoenician fleet in Xerxes\' navy.', '薛西斯海军中最大之腓尼基舰队。'), g('B', 'Royal sarcophagi and temple inscriptions.', '王室石棺与神庙铭文。'), TP, g('B', 'Dor and Joppa granted; a stable dynasty.', '受赐多珥与约帕；王朝稳定。'), SC),
    CC(g('B', 'Dated silver coinage and trade.', '纪年银币与贸易。'), g('B', 'Led the revolt against Artaxerxes III.', '领导反阿尔塔薛西斯三世之叛。'), CU, TP, g('C', 'A new dynasty; ties with Athens.', '新王朝；与雅典往来。'), SC)]
RT[BYB] = [
    CC(g('C', 'Cedar trade with Egypt (Wenamun).', '与埃及之雪松贸易（温阿蒙）。'), le('C', 'no wars recorded.', '无战争记载。'), le('C', 'a literary record only.', '仅有文学记载。'), CT, le('C', 'one king named.', '仅一王见名。'), SC),
    CC(g('B', 'Cedar trade and gifts from Egypt.', '雪松贸易与埃及之赠礼。'), g('C', 'No wars recorded.', '无战争记载。'), g('B', 'The earliest royal inscriptions in the alphabet.', '最早之字母王室铭文。'), CT, GC, SC),
    CC(EC, le('C', 'troops at Qarqar.', '派兵赴卡尔卡尔。'), CU, CT, le('C', 'kings unknown for a century.', '诸王百年不详。'), SC),
    CC(EC, g('C', 'A tributary.', '纳贡者。'), CU, CT, GC, SC),
    CC(g('B', 'Silver coinage and trade.', '银币与贸易。'), g('C', 'Ships in the Persian fleet.', '舰船服役于波斯舰队。'), g('B', 'Yehawmilk\'s stele for the Lady of Byblos.', '耶哈乌米尔克为比布鲁斯女神所立之碑。'), CT, GC, SC)]
RT[ARW] = [
    CC(g('C', 'Ships and sea trade.', '船舶与海上贸易。'), le('C', 'no wars recorded.', '无战争记载。'), le('C', 'no inscriptions.', '无铭文。'), CT, le('C', 'no king named.', '无王见名。'), SC),
    CC(EP, g('B', 'A contingent at Qarqar; a fleet.', '卡尔卡尔之兵；舰队。'), CU, TP, GC, SC),
    CC(EP, g('C', 'Submitted to Ashurbanipal.', '臣服于亚述巴尼拔。'), CU, TP, GC, SC),
    CC(EP, g('B', 'Its fleet at Salamis.', '其舰队参与萨拉米斯海战。'), CU, TP, GC, SC)]
RT[GAZ] = [CC(g('B', 'Terminus of the Arabian incense trade.', '阿拉伯香料商路之终点。'), g('C', 'Defeated with Egypt at Raphia.', '与埃及于拉菲亚战败。'), CU, CT, GC, SC)]
RT[ASK] = [CC(g('B', 'A port with wine and sea trade.', '葡萄酒与海上贸易之港。'), g('C', 'A rebellion put down.', '叛乱被平。'), CU, CT, g('C', 'A usurpation.', '篡位。'), SC),
           CC(g('B', 'Wine presses and sea trade.', '葡萄酒压榨与海上贸易。'), g('C', 'A tributary until destroyed.', '纳贡至被毁。'), CU, CT, GC, SC)]
RT[ASD] = [CC(EC, g('C', 'A revolt crushed by Sargon II.', '叛乱为萨尔贡二世所平。'), CU, CT, g('C', 'Three kings in three years.', '三年三王。'), SC)]
RT[EKR] = [CC(g('B', 'The largest olive-oil industry of the Levant.', '黎凡特最大之橄榄油产业。'), g('C', 'A tributary until destroyed.', '纳贡至被毁。'), g('B', 'The royal temple inscription.', '王室神庙铭文。'), CT, GC, SC)]
if not A4:
    RT[AS2] = [CC(EC, g('C', 'A tributary until destroyed.', '纳贡至被毁。'), CU, CT, le('C', 'two kings named.', '仅二王见名。'), SC)]
RSRC = {ISR: 'enwiki;' + LQA, JUD: 'enwiki;' + MZR, EDO: 'enwiki;' + LED, MOA: 'enwiki;' + CMS, AMM: 'enwiki;' + LAM, DAM: 'enwiki;' + EJA,
        TYR: 'enwiki;' + JAP, SDP: 'enwiki;' + ELA, BYB: 'enwiki;' + CAH, ARW: 'enwiki;' + LAC, GAZ: 'enwiki;' + WBA, ASK: 'enwiki;' + WBA,
        ASD: 'enwiki;' + OSG, EKR: 'enwiki;' + AEK}
for k, v in ((SDA, WBA), (AS2, AST), (UNI if not A1 else None, MZR)):
    if k:
        RSRC[k] = 'enwiki;' + v
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
