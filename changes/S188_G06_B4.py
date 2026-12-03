"""S188 — S3-G06-B4: Assyria, Babylonia, Elam, Urartu and the Zagros in the Iron Age, c. 1363–539 BCE. PROPOSED 2026-11-17 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-17-S188-G06-B4.md. Template: changes/S187_G06_B3.py. West Asia Rules R1–R8 a (standards v1.51).

Batch (S184 plan): Assyria (P00026) from Ashur-uballit I (its legacy phases -01 to -06 re-cut; the B2 phases -07 to -10 kept), the Neo-Babylonian
Empire (P00082), Urartu (P00061), the Median Kingdom (P00071). Adds (S184 C048, C081, C074, C090): Babylonia from the Second Dynasty of Isin to
Dynasty E, the Neo-Elamite kingdom (R1 a), Mannaea; the Teispid kingdom of Anshan (D5). Tests (S184 C055, C071, C082): Diauehi and Etiuni,
Hubushkia, Musasir and Shubria, Ellipi (passes: added). Carried from S187: the date of Saushtatar's sack of Assur (D6). Crosswalks: "Assyria",
"Neo-Assyrian Empire", "Assyrian Egypt", "Babylonia" (composite), "Elam", "Kingdom of Urartu", "Median Kingdom", "Neo-Babylonian Empire".
Administrations (W10): none (every polity's land passes straight to another polity in the data).

Chronology: Assyrian and Babylonian reigns as enwiki's "List of Assyrian kings" and "List of kings of Babylon" (Chen 2020 and Radner 2015; the
CDLI wiki tables, a few years higher for the Second Dynasty of Isin, in the notes). Elam after enwiki's "List of rulers of Elam"; Urartu after
"List of kings of Urartu" (the article's later chronology in the notes).

Switches (recommendation first; see the report):
  D1 Babylon's native kings under Assyrian domination: 'a' two polities of their own: Marduk-apla-iddina II's kingdom (722–710) and the rebel kings
     Nergal-ushezib and Mushezib-Marduk (694–689); §3.3 criterion 1 fails (neither came from the house deposed in 729; S28: a claimed descent,
     here from Eriba-Marduk, is not enough) | 'b' spans 2 and 3 of Babylonia, the kingship of Babylon read as not tied to one house (Dynasty E
     already held Chaldean kings).
  D2 Shamash-shum-ukin's revolt (652–648): 'a' a polity of its own under R4 a (an appanage king of the Sargonid house who made war on its head) |
     'b' recorded i5_v1 (installed by Esarhaddon, a closely watched vassal; the revolt an Assyrian civil war).
  D3 The late Elamite kings of Susa (c. 635–c. 539): 'a' a polity of its own (not a second span of the Neo-Elamite kingdom: no tie to Humban-haltash
     III's house, §3.3 criterion 1) | 'b' recorded defer (the order of the kings is tentative).
  D4 Start of the Median Kingdom: 'a' c. 625 BCE with Cyaxares, the first king in contemporary records (S49 rule 2: enwiki finds no unified Median
     state under Deioces in the Assyrian records); the Herodotean start as traditional (nominal) start | 'b' keep c. 700 BCE (S49 rule 1: Herodotus'
     narrative, Deioces possibly the Daiukku of Sargon's annals).
  D5 The Teispid kingdom of Anshan: 'a' the first phase of the Achaemenid Empire (P00085 from c. 635; §3.2: Cyrus II succeeded his father as king of
     Anshan and conquered Media, growth under the same house; v1.19: title elevations do not split) | 'b' a polity of its own (c. 635–550),
     P00085 from 550 as now.
  D6 Saushtatar's sack of Assur: 'a' c. 1475 BCE, under Nur-ili of Assur (enwiki "Mitanni": "during the reign of Nur-ili"; Shaushtatar c. 1480–1460),
     with Assyria's phase boundary and the vassal relation moved and Shaushtatar's row starting c. 1480 | 'b' keep c. 1430 (the Mitanni table's dates).

Run from the repo root:  python changes/S188_G06_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S188_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S188')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
ASY, NBE, URA, MED, ACH, KAS, MIT, EGY, ELM = 'P00026', 'P00082', 'P00061', 'P00071', 'P00085', 'P00020', 'P00023', 'P00022', 'P01830'
TAG = ('S3-G06-B4 (S188): ', 'S3-G06-B4（S188）：')
CLIO = 'cliopatria'
CDL, BRA, WHE = 'cdli_rulers', 'britannica_rise_assyria', 'worldhistory_elam'
IMA, IDE, ICY, OMA, ACX = 'iranica_mannea', 'iranica_deioces', 'iranica_cyrus_i', 'oracc_mannea', 'academia_cyaxares'
HEL, CSN, WHU = 'historyfiles_ellipi', 'cdli_shutruk_nahhunte_ii', 'worldhistory_urartu'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
KL = ('Reigns after enwiki\'s king list (Chen 2020); the CDLI wiki dates differ by a few years where noted. ', '在位年代依英文维基王表（陈2020年）；CDLI维基年代略有出入处注明。')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17)
for args in [
        (IMA, 'Encyclopaedia Iranica, "Mannea" (iranicaonline.org ?p=1316; read through a search extract)', 'https://www.iranicaonline.org/?p=1316', DATE,
         'Read through a search extract: a region south-east of Lake Urmia centred on Saqqez; Azā, 719–716 BCE, son of Iranzu and brother of Ullusunu; governors under Ullusunu (Daiukku, Bagdatti of Uishdish).'),
        (IDE, 'Encyclopaedia Iranica, "Deioces" (iranicaonline.org ?p=8226; read through a search extract)', 'https://www.iranicaonline.org/?p=8226', DATE,
         'Read through a search extract: Herodotus\' account rests on oral tradition; there is not a single authentic cuneiform source to confirm that Sargon\'s Daiukku and Herodotus\' Deioces were the same person.'),
        (ICY, 'Encyclopaedia Iranica, "Cyrus i. Cyrus I" (read through a search extract)', 'https://www.iranicaonline.org/articles/cyrus-ii', DATE,
         'Read through a search extract: Cyrus the Great called himself son of Cambyses, grandson of Cyrus and great-grandson of Teispes, each "great king, king of Anshan"; the generations dated about thirty years apart.'),
        (OMA, 'Assyrian Empire Builders (Oracc, University College London), "Mannea, a forgotten kingdom of Iran" (read through a search extract)', 'https://oracc.museum.upenn.edu/saao/aebp/Essentials/Countries/Mannea/index.html', DATE,
         'Read through a search extract: in 719 BCE Iranzu was still king of Mannea and a loyal Assyrian vassal; Mitatti of Zikirtu rebelled; Iranzu died shortly afterwards and his son Aza ascended the throne.'),
        (ACX, 'Article on Herodotus\' Median chronology (academia.edu 6442985; read through a search extract)', 'https://www.academia.edu/6442985', DATE,
         'Read through a search extract: the Babylonian Chronicle attests the rule of Cyaxares over a powerful Median state from at least 615 to 585 BCE.'),
        (HEL, 'History Files, "Ellipi" (read through a search extract)', 'https://www.historyfiles.co.uk/KingListsMiddEast/MesopotamiaEllipi.htm', DATE,
         'Read through a search extract: Dalta of Ellipi, an enemy of Sargon from about 722 BCE, paid tribute in Sargon\'s eighth year (c. 715) and was rescued by Assyrian troops from a coup; his death led to a succession war between his nephews Nibe and Ishpabara.'),
        (CSN, 'CDLI wiki, "Shutruk-Nahhunte II" (read through a search extract)', 'https://cdli.ox.ac.uk/wiki/shutruk-nahhunte_ii', DATE,
         'Read through a search extract: Shutruk-Nahhunte II backed Nibe, claimant to the throne of Dalta of Ellipi, against Ishpabara, backed by Assyria; both sent armies and the Assyrians won.'),
        (WHU, 'World History Encyclopedia, "Urartu Civilization" (read through a search extract)', 'https://www.worldhistory.org/Urartu_Civilization/', DATE,
         'Read through a search extract: the kingdom\'s first known monarch was Arame, c. 860–840 BCE; regional governors represented the king in the provinces; its enemies included the Cimmerians, Scythians and finally the Medes.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa'):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; hand points marked)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.kalhu', 'Kalhu', '卡尔胡', 'Nimrud', '尼姆鲁德', 'IRQ', '36.098', '43.329', 'Q237614',
         'Assyrian royal capital from Ashurnasirpal II (c. 879 BCE) to Sargon II', '亚述王都，自亚述纳西尔帕二世（约前879年）至萨尔贡二世'),
        ('place.kar_tukulti_ninurta', 'Kar-Tukulti-Ninurta', '卡尔-图库尔蒂-尼努尔塔', 'Tulul al-Aqar', '图卢勒阿卡尔', 'IRQ', '35.5', '43.27', 'Q165841',
         'Tukulti-Ninurta I\'s new capital across the Tigris from Assur (hand point, approximate)', '图库尔蒂-尼努尔塔一世于亚述城对岸所建之新都（手定坐标，约略）'),
        ('place.dur_sharrukin', 'Dur-Sharrukin', '杜尔-沙鲁金', 'Khorsabad', '霍尔萨巴德', 'IRQ', '36.509', '43.229', 'Q253208',
         'Sargon II\'s capital, inaugurated in 706 BCE and abandoned after his death', '萨尔贡二世之都，前706年落成，其卒后废弃'),
        ('place.harran', 'Harran', '哈兰', 'Harran', '哈兰', 'TUR', '36.871', '39.025', 'Q199547',
         'Seat of Ashur-uballit II after the fall of Nineveh (612–610 BCE)', '尼尼微陷落后亚述-乌巴利特二世之驻地（前612—前610年）'),
        ('place.madaktu', 'Madaktu', '马达克图', 'Darreh Shahr', '达雷沙赫尔', 'IRN', '33.14', '47.38', 'Q5224521',
         'Royal city of the Neo-Elamite kings in the hills north of Susa (identification disputed; hand point at Darreh Shahr, approximate)', '新埃兰诸王于苏萨以北山地之王城（比定有争议；手定坐标于达雷沙赫尔，约略）'),
        ('place.izirtu', 'Izirtu', '伊兹尔图', 'Qalaichi, near Bukan', '布坎附近卡莱奇', 'IRN', '36.53', '46.2', 'Q1676142',
         'Capital of Mannaea (Zirta), probably at Qalaichi (hand point, approximate)', '曼奈之都（兹尔塔），或在卡莱奇（手定坐标，约略）'),
        ('place.marubishti', 'Marubishti', '马鲁比什提', 'Unlocated, in Luristan', '未定位，在洛雷斯坦', 'IRN', '', '', '',
         'Royal city of Ellipi taken by Sennacherib in 702 BCE; the site has not been found', '埃利皮之王城，前702年为西拿基立所取；遗址未发现'),
]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.nineveh', '36.359', '43.153', 'Q5680'), ('place.ecbatana', '34.806', '48.516', 'Q696193'),
                            ('place.persepolis', '29.935', '52.89', 'Q129072'), ('place.tushpa', '38.503', '43.338', 'Q766324'),
                            ('place.anshan', '30.011', '52.409', 'Q569107')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W,
               reason='coordinates and QID from the English Wikipedia API (Tushpa: hand point at the Van fortress; Anshan: the QID was a wrong item) (S188)')
d.add_term('languages', id='lang.mannaean', en='Mannaean', zh='曼奈语', parent='', note_en='The unidentified language of Mannaea (Hurro-Urartian or other); no ISO 639-3 or Glottolog code',
           note_zh='曼奈之未识别语言（或属胡里-乌拉尔图语系）；无ISO 639-3或Glottolog代码', level='language', source=W)
d.add_term('ethnic_groups', id='eth.mannaean', en='Mannaean', zh='曼奈', parent='', note_en='The people of Mannaea south of Lake Urmia', note_zh='乌尔米耶湖以南曼奈之民',
           level='people', source=W)

# ------------------------------------------------------------------ 1. fields and names (existing polities)
d.set_polity(ASY, enwiki='Assyria', wikidata='Q41137', present_day_codes='IRQ;SYR;TUR', source=W + ';' + CLIO)
d.set_polity(NBE, enwiki='Neo-Babylonian Empire', wikidata='Q624887', source=W + ';' + CLIO)
d.set_polity(URA, enwiki='Urartu', wikidata='Q185068', source=W + ';' + CLIO)
d.set_polity(MED, enwiki='Median kingdom', wikidata='Q20437507', source=W, evidence_tier='A' if A4 else 'B',
             **({'founder_en': 'Cyaxares', 'founder_zh': '基亚克萨雷斯'} if A4 else {}))
if A5:
    d.set_polity(ACH, enwiki='Achaemenid Empire', wikidata='Q389688', founder_en='Teispes', founder_zh='泰斯皮斯', source=W + ';' + ICY)
for pid, typ, en, zh, s, e, nen, nzh in [
        (URA, 'alternative', 'Kingdom of Van', '凡王国', '', '', 'Modern name after its capital Tushpa (Van)', '依其都图什帕（凡城）之今名'),
        (URA, 'official', 'Biainili', '比艾尼利', '', '', 'The kingdom\'s own name in its inscriptions', '王国铭文中之自称'),
        (URA, 'alternative', 'Ararat', '亚拉腊', '', '', 'The Hebrew form of the name', '希伯来语之名'),
        (NBE, 'historiographic', 'Chaldean dynasty', '迦勒底王朝', '', '', 'Dynasty X of Babylon; the name follows the Greek and biblical usage', '巴比伦第十王朝；名称沿希腊与圣经之用法'),
        (MED, 'alternative', 'Media', '米底', '', '', 'The land and kingdom of the Medes (Māda)', '米底人之地与王国（Māda）')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. adds (S184 C048, C081, C074, C090, C082; R1 a; D1–D5)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Babylonia from the Second Dynasty of Isin to Dynasty E (C048; v1.11; D1)
BAB_EN = ('the Babylonian kingdom after the Kassites. Starts c. 1153 BCE with Marduk-kabit-ahheshu of the Second Dynasty of Isin (CDLI c. 1154; '
          'Brinkman\'s dates, about four years higher, in Britannica), who rose while the Elamites held Babylon after ending the Kassite dynasty; '
          'Nebuchadnezzar I defeated Elam and brought Marduk\'s statue back from Susa. The Second Sealand, Bazi and Elamite dynasties and Dynasty E are '
          'changes of house inside the state, which kept its capital, institutions and name (v1.11). Shamshi-Adad V of Assyria took Marduk-balassu-iqbi '
          'and Baba-aha-iddina captive (813–812) and Babylonia was without a king for at least four years, but he did not annex it and it stayed '
          'independent ("there was no king in the land"), so the interregnum is a phase, not a gap. Chaldean chiefs (Eriba-Marduk of Bit-Yakin, '
          'Nabu-shuma-ishkun of Bit-Dakkuri) held the throne in the 8th century; Nabonassar\'s accession (748) opened the Babylonian era of the '
          'astronomical records. Ends in 729 BCE, when Tiglath-Pileser III took Shapiya, ended the reign of the Chaldean Nabu-mukin-zeri and was '
          'proclaimed king of Babylon himself; Babylonia was then ruled by the Assyrian kings or their appointees for a century, apart from ')
BAB_ZH = ('加喜特王朝之后之巴比伦王国。约前1153年为始，以伊辛第二王朝之马尔杜克-卡比特-阿赫舍舒为首（CDLI作约前1154年；布林克曼之年代约高四年，见大英百科），'
          '其于埃兰人终结加喜特王朝而据巴比伦之际兴起；尼布甲尼撒一世败埃兰，自苏萨迎回马尔杜克神像。第二海国、巴兹与埃兰诸王朝及E王朝为国家内部之易姓，'
          '都城、制度与国名如故（v1.11）。亚述之沙姆希-阿达德五世俘马尔杜克-巴拉苏-伊克比与巴巴-阿哈-伊丁纳（前813—前812年），巴比伦尼亚无王至少四年，'
          '然其未吞并之，巴比伦尼亚仍独立（“其地无王”），故此空位期为阶段而非中断。8世纪时迦勒底诸酋（比特-亚金之埃里巴-马尔杜克、比特-达库里之纳布-舒马-伊什昆）'
          '据有王位；那波那萨尔即位（前748年）开天文记录之巴比伦纪元。前729年止：提格拉-帕拉萨尔三世取沙皮亚，终结迦勒底人纳布-穆金-泽里之统治，自立为巴比伦王；'
          '此后巴比伦尼亚由亚述诸王或其所立之人统治达一个世纪，')
if A1:
    BAB_EN += 'the native kingdoms of Marduk-apla-iddina II (722–710) and of the rebel kings (694–689), which are polities of their own (S188 D1 a). '
    BAB_ZH += '其间马尔杜克-阿普拉-伊丁纳二世之王国（前722—前710年）与诸起事之王（前694—前689年）另为政权（S188 D1 a）。'
else:
    BAB_EN += 'the reigns of Marduk-apla-iddina II (722–710) and of the rebel kings (694–689), its later spans (S188 D1 b). '
    BAB_ZH += '其间马尔杜克-阿普拉-伊丁纳二世（前722—前710年）与诸起事之王（前694—前689年）之统治为其后续各段（S188 D1 b）。'
BAB_EN += KL[0] + T_A[0] + 'first contemporary record c. 1150 (kudurrus and inscriptions of the Second Dynasty of Isin).'
BAB_ZH += KL[1] + T_A[1] + '最早同时代记载约为前1150年（伊辛第二王朝之界碑与铭文）。'
BAB_SPANS = [SP(-1153, -729, 'enwiki;' + CDL, 'S184 C048. ' + BAB_EN, 'S184 C048。' + BAB_ZH, sp='circa', ep='')]
MB_EN = ('Marduk-apla-iddina II, chief of the Chaldean Bit-Yakin tribe of the Sealand, who had paid tribute to Tiglath-Pileser III as "king of the Sealand", '
         'was proclaimed king of Babylon on Shalmaneser V\'s death (722); with Humban-nikash I of Elam he fought Sargon II at Der (720) and kept Babylon '
         'independent for twelve years, rebuilding the temples of Uruk, until Sargon drove him out (710) and took Dur-Yakin. His return in 703 lasted '
         'nine months (§3.3a: shorter than a year, not counted). ')
MB_ZH = ('迦勒底海国比特-亚金部之酋长马尔杜克-阿普拉-伊丁纳二世，曾以“海国之王”向提格拉-帕拉萨尔三世纳贡，沙尔马那塞尔五世卒（前722年）时被拥立为巴比伦王；'
         '其与埃兰之洪班-尼卡什一世于德尔与萨尔贡二世交战（前720年），保巴比伦独立十二年，重修乌鲁克神庙，至萨尔贡逐之（前710年）并取杜尔-亚金。'
         '其于前703年复入，仅九个月（§3.3a：不足一年，不计）。')
RB_EN = ('After the Elamites captured Ashur-nadin-shumi, Sennacherib\'s son and appointee, they placed the Babylonian nobleman Nergal-ushezib on the throne '
         '(694; a native of Babylonia, so investiture rather than an outsider installed, V1); after his capture at Nippur (693) the Babylonians chose the '
         'Chaldean Mushezib-Marduk of Bit-Dakkuri, who fought Sennacherib with Humban-menanu of Elam at Halule (691) and held Babylon until its sack '
         '(689). ')
RB_ZH = ('埃兰人擒辛那赫里布之子与所立之王亚述-纳丁-舒米后，立巴比伦贵族内尔伽尔-乌舍兹布为王（前694年；其为巴比伦尼亚本地人，属册封而非外来者被立，V1）；'
         '其于尼普尔被擒（前693年）后，巴比伦人推比特-达库里之迦勒底人穆舍兹布-马尔杜克为王，其与埃兰之洪班-美纳努于哈卢勒与辛那赫里布交战（前691年），'
         '据巴比伦至其被毁（前689年）。')
BAB_PH = [P(-1153, -1121, 'Marduk-kabit-ahheshu to Ninurta-nadin-shumi', '马尔杜克-卡比特-阿赫舍舒至尼努尔塔-纳丁-舒米',
            'From Marduk-kabit-ahheshu (c. 1153 BCE): the Second Dynasty of Isin rising against the Elamite occupation, Itti-Marduk-balatu and Ninurta-nadin-shumi, until Nebuchadnezzar I (c. 1121 BCE).',
            '自马尔杜克-卡比特-阿赫舍舒（约前1153年）起：伊辛第二王朝抗埃兰之占领而兴，伊提-马尔杜克-巴拉图与尼努尔塔-纳丁-舒米，至尼布甲尼撒一世（约前1121年）止。'),
          P(-1121, -1099, 'Nebuchadnezzar I', '尼布甲尼撒一世',
            'From Nebuchadnezzar I (c. 1121 BCE): the defeat of Elam, the sack of Susa and the return of Marduk\'s statue, wars with Assyria, until his death (c. 1100 BCE).',
            '自尼布甲尼撒一世（约前1121年）起：败埃兰，毁苏萨，迎回马尔杜克神像，与亚述交战，至其卒（约前1100年）止。'),
          P(-1099, -1021, 'The later kings of the Second Dynasty of Isin', '伊辛第二王朝后期诸王',
            'From Enlil-nadin-apli (c. 1099 BCE): Marduk-nadin-ahhe\'s wars with Tiglath-Pileser I, famine and the Aramaean incursions, Adad-apla-iddina, until the end of the dynasty (c. 1022 BCE).',
            '自恩利尔-纳丁-阿普利（约前1099年）起：马尔杜克-纳丁-阿赫与提格拉-帕拉萨尔一世交战，饥荒与阿拉姆人入侵，阿达德-阿普拉-伊丁纳，至王朝终（约前1022年）止。'),
          P(-1021, -974, 'The Second Sealand, Bazi and Elamite dynasties', '第二海国、巴兹与埃兰诸王朝',
            'From Simbar-shipak (c. 1021 BCE): short dynasties of Kassite and Elamite descent amid Aramaean raids that stopped the New Year festival, until Nabu-mukin-apli (c. 974 BCE).',
            '自辛巴尔-希帕克（约前1021年）起：加喜特与埃兰血统之短命王朝，阿拉姆人侵扰致新年庆典中断，至纳布-穆金-阿普利（约前974年）止。'),
          P(-974, -886, 'Nabu-mukin-apli to Nabu-shuma-ukin I', '纳布-穆金-阿普利至纳布-舒马-乌金一世',
            'From Nabu-mukin-apli (c. 974 BCE), founder of Dynasty E: a long reign under Aramaean pressure, poorly recorded successors and border wars with Assyria, until Nabu-apla-iddina (c. 886 BCE).',
            '自E王朝开创者纳布-穆金-阿普利（约前974年）起：于阿拉姆人压力下长期在位，后继者记载甚少，与亚述有边界之战，至纳布-阿普拉-伊丁纳（约前886年）止。'),
          P(-886, -813, 'Nabu-apla-iddina to Marduk-balassu-iqbi', '纳布-阿普拉-伊丁纳至马尔杜克-巴拉苏-伊克比',
            'From Nabu-apla-iddina (c. 886 BCE): the Sun-god tablet of Sippar, Marduk-zakir-shumi I\'s treaty with Shalmaneser III against his rebel brother, Marduk-balassu-iqbi\'s war with Shamshi-Adad V, until his capture (813 BCE).',
            '自纳布-阿普拉-伊丁纳（约前886年）起：西巴尔之太阳神碑，马尔杜克-扎基尔-舒米一世与沙尔马那塞尔三世结约以平其弟之叛，马尔杜克-巴拉苏-伊克比与沙姆希-阿达德五世交战，至其被俘（前813年）止。'),
          P(-813, -769, 'Baba-aha-iddina and the interregnum', '巴巴-阿哈-伊丁纳与空位期',
            'From Baba-aha-iddina (813 BCE): his capture by Shamshi-Adad V, at least four years without a king, and the obscure reigns of Ninurta-apla-X, Marduk-bel-zeri and Marduk-apla-usur, until Eriba-Marduk (c. 769 BCE).',
            '自巴巴-阿哈-伊丁纳（前813年）起：其为沙姆希-阿达德五世所俘，至少四年无王，尼努尔塔-阿普拉-X、马尔杜克-贝勒-泽里与马尔杜克-阿普拉-乌苏尔之统治晦暗不明，至埃里巴-马尔杜克（约前769年）止。'),
          P(-769, -748, 'The Chaldean kings Eriba-Marduk and Nabu-shuma-ishkun', '迦勒底诸王埃里巴-马尔杜克与纳布-舒马-伊什昆',
            'From Eriba-Marduk (c. 769 BCE) of Bit-Yakin: order restored at Babylon and Borsippa, then Nabu-shuma-ishkun of Bit-Dakkuri, until Nabonassar (748 BCE).',
            '自比特-亚金之埃里巴-马尔杜克（约前769年）起：巴比伦与博尔西帕恢复秩序，继以比特-达库里之纳布-舒马-伊什昆，至那波那萨尔（前748年）止。'),
          P(-748, -729, 'Nabonassar to Nabu-mukin-zeri', '那波那萨尔至纳布-穆金-泽里',
            'From Nabonassar (748 BCE): the Nabonassar era and the Babylonian Chronicle, Tiglath-Pileser III\'s campaign (745), Nabu-nadin-zeri and Nabu-mukin-zeri, until Tiglath-Pileser III took Babylon (729 BCE).',
            '自那波那萨尔（前748年）起：那波那萨尔纪元与《巴比伦编年史》，提格拉-帕拉萨尔三世之远征（前745年），纳布-纳丁-泽里与纳布-穆金-泽里，至提格拉-帕拉萨尔三世取巴比伦（前729年）止。')]
BAB = add('babylonia', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Babylonia', 'name_zh': '巴比伦尼亚',
                        'qualifier_en': 'Second Dynasty of Isin to Dynasty E', 'qualifier_zh': '伊辛第二王朝至E王朝',
                        'enwiki': 'Babylonia', 'wikidata': 'Q47690', 'founder_en': 'Marduk-kabit-ahheshu', 'founder_zh': '马尔杜克-卡比特-阿赫舍舒'},
          BAB_SPANS, BAB_PH, 'enwiki;' + CDL, TAG[0] + 'S184 C048 added (v1.11; D1 ' + SW['D1'] + ')')
if not A1:
    d.add_span(BAB, start=-722, end=-710, start_precision='', end_precision='', certainty='probable', source='enwiki;' + CDL,
               note_en='After a gap (729–722: Tiglath-Pileser III and Shalmaneser V ruled Babylon as its kings), ' + MB_EN + 'The kingship of Babylon is read as not tied to one house (Dynasty E already held Chaldean kings; Marduk-apla-iddina claimed descent from Eriba-Marduk; S188 D1 b).',
               note_zh='经中断（前729—前722年：提格拉-帕拉萨尔三世与沙尔马那塞尔五世以巴比伦王之身份统治巴比伦）后，' + MB_ZH + '巴比伦王位视为不系于一家（E王朝已有迦勒底诸王；马尔杜克-阿普拉-伊丁纳自称埃里巴-马尔杜克之后；S188 D1 b）。',
               phase=dict(name_en='Marduk-apla-iddina II', name_zh='马尔杜克-阿普拉-伊丁纳二世',
                          note_en='From Marduk-apla-iddina II\'s proclamation (722 BCE): the battle of Der, the alliance with Elam and the rebuilding of Uruk\'s temples, until Sargon II drove him out (710 BCE).',
                          note_zh='自马尔杜克-阿普拉-伊丁纳二世被拥立（前722年）起：德尔之战，与埃兰结盟，重修乌鲁克神庙，至萨尔贡二世逐之（前710年）止。'))
    d.add_span(BAB, start=-694, end=-689, start_precision='', end_precision='', certainty='probable', source='enwiki;' + CDL,
               note_en='After a gap (710–694: Sargon II, Sennacherib and their appointees Bel-ibni and Ashur-nadin-shumi ruled Babylon; Marduk-apla-iddina\'s return of 703 lasted nine months), ' + RB_EN + '(S188 D1 b).',
               note_zh='经中断（前710—前694年：萨尔贡二世、辛那赫里布及其所立之贝勒-伊布尼与亚述-纳丁-舒米统治巴比伦；马尔杜克-阿普拉-伊丁纳前703年之复入仅九个月）后，' + RB_ZH + '（S188 D1 b）。',
               phase=dict(name_en='Nergal-ushezib and Mushezib-Marduk', name_zh='内尔伽尔-乌舍兹布与穆舍兹布-马尔杜克',
                          note_en='Short phase: the whole span. From the Elamite capture of Babylon (694 BCE): Nergal-ushezib, Mushezib-Marduk and the battle of Halule, until Sennacherib\'s sack of Babylon (689 BCE).',
                          note_zh='短阶段：本段全期。自埃兰取巴比伦（前694年）起：内尔伽尔-乌舍兹布、穆舍兹布-马尔杜克与哈卢勒之战，至辛那赫里布毁巴比伦（前689年）止。'))
MBD = RBL = None
if A1:
    MBD = add('mbd', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Babylon', 'name_zh': '巴比伦', 'qualifier_en': 'Marduk-apla-iddina II',
                      'qualifier_zh': '马尔杜克-阿普拉-伊丁纳二世', 'enwiki': 'Marduk-apla-iddina II', 'founder_en': 'Marduk-apla-iddina II', 'founder_zh': '马尔杜克-阿普拉-伊丁纳二世'},
              [SP(-722, -710, 'enwiki;' + CDL, 'Babylon under the Chaldean king ' + MB_EN + 'Not a later span of Babylonia (to 729): §3.3 criterion 1 fails, since he did not come from the house deposed in 729 and his claimed descent from Eriba-Marduk is not enough (S28; S188 D1 a). ' + T_A[0] + 'first contemporary record 722 (the Babylonian Chronicle; his Uruk cylinder).',
                  '迦勒底王治下之巴比伦。' + MB_ZH + '非巴比伦尼亚（至前729年）之后续一段：§3.3第1项不成立，其非前729年被废之家族，自称埃里巴-马尔杜克之后亦不足（S28；S188 D1 a）。' + T_A[1] + '最早同时代记载为前722年（《巴比伦编年史》；其乌鲁克圆筒铭文）。', sp='', ep='')],
              [P(-722, -710, 'Marduk-apla-iddina II', '马尔杜克-阿普拉-伊丁纳二世',
                 'The whole polity: from Marduk-apla-iddina II\'s proclamation (722 BCE), the battle of Der, the alliance with Elam and the rebuilding of Uruk\'s temples, until Sargon II drove him out (710 BCE).',
                 '政权全期：自马尔杜克-阿普拉-伊丁纳二世被拥立（前722年）起，德尔之战，与埃兰结盟，重修乌鲁克神庙，至萨尔贡二世逐之（前710年）止。')],
              'enwiki;' + CDL, TAG[0] + 'Babylon under Marduk-apla-iddina II added (D1 a)')
    RBL = add('rbl', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Babylon', 'name_zh': '巴比伦', 'qualifier_en': 'Nergal-ushezib and Mushezib-Marduk',
                      'qualifier_zh': '内尔伽尔-乌舍兹布与穆舍兹布-马尔杜克', 'enwiki': 'Mushezib-Marduk', 'founder_en': 'Nergal-ushezib', 'founder_zh': '内尔伽尔-乌舍兹布'},
              [SP(-694, -689, 'enwiki;' + CDL, 'Babylon under its rebel kings. ' + RB_EN + 'A polity of its own for about five years (I3: about a year suffices); not a later span of Babylonia or of Marduk-apla-iddina\'s kingdom (other houses; S188 D1 a). ' + T_A[0] + 'first contemporary record 694 (the Babylonian Chronicle).',
                  '起事诸王治下之巴比伦。' + RB_ZH + '自成政权约五年（I3：约一年即足）；非巴比伦尼亚或马尔杜克-阿普拉-伊丁纳王国之后续一段（另属他家；S188 D1 a）。' + T_A[1] + '最早同时代记载为前694年（《巴比伦编年史》）。', sp='', ep='')],
              [P(-694, -689, 'Nergal-ushezib and Mushezib-Marduk', '内尔伽尔-乌舍兹布与穆舍兹布-马尔杜克',
                 'The whole polity: from the Elamite capture of Babylon (694 BCE), Nergal-ushezib, Mushezib-Marduk and the battle of Halule, until Sennacherib\'s sack of Babylon (689 BCE).',
                 '政权全期：自埃兰取巴比伦（前694年）起，内尔伽尔-乌舍兹布、穆舍兹布-马尔杜克与哈卢勒之战，至辛那赫里布毁巴比伦（前689年）止。')],
              'enwiki;' + CDL, TAG[0] + 'Babylon under its rebel kings added (D1 a)')

# --- Shamash-shum-ukin's revolt (D2)
SSU = None
SSU_EN = ('Shamash-shum-ukin, elder son of Esarhaddon, was designated king of Babylon by his father and invested by his brother Ashurbanipal (668), but ruled '
          'as a closely watched vassal without substantial forces until 652, when he revolted with the Babylonian cities, the Chaldeans, Elam and the Arabs; '
          'Ashurbanipal besieged Babylon, which fell in 648, and Shamash-shum-ukin died in the fire. ')
SSU_ZH = ('以撒哈顿之长子沙马什-舒姆-乌金由其父指定为巴比伦王，由其弟亚述巴尼拔授位（前668年），然始终为受严密监视之附庸，无重兵，至前652年联合巴比伦诸城、迦勒底人、'
          '埃兰与阿拉伯人起兵；亚述巴尼拔围巴比伦，前648年城陷，沙马什-舒姆-乌金死于火中。')
if A2:
    SSU = add('ssu', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Babylon', 'name_zh': '巴比伦', 'qualifier_en': 'Shamash-shum-ukin\'s revolt',
                      'qualifier_zh': '沙马什-舒姆-乌金之叛', 'enwiki': 'Šamaš-šuma-ukin', 'founder_en': 'Shamash-shum-ukin', 'founder_zh': '沙马什-舒姆-乌金'},
              [SP(-652, -648, 'enwiki;' + CDL, 'Babylon in revolt against Assyria. ' + SSU_EN + 'A polity from the revolt: under R4 a (v1.51) an appanage king of the Sargonid house who makes war on its head is a polity from the year he does so; his vassal years (668–652) fail I5 V3 (S188 D2 a). Nominal start: 668 BCE (his accession as Ashurbanipal\'s vassal). ' + T_A[0] + 'first contemporary record 652 (the Babylonian Chronicle; Ashurbanipal\'s annals).',
                  '反亚述之巴比伦。' + SSU_ZH + '自起兵起为政权：依R4 a（v1.51），萨尔贡王族之封王与家长交战者，自其年起为政权；其附庸之年（前668—前652年）不符I5 V3（S188 D2 a）。名义起始：前668年（以亚述巴尼拔附庸身份即位）。' + T_A[1] + '最早同时代记载为前652年（《巴比伦编年史》；亚述巴尼拔年代记）。', sp='', ep='')],
              [P(-652, -648, 'The revolt of Shamash-shum-ukin', '沙马什-舒姆-乌金之叛',
                 'The whole polity: from the revolt (652 BCE), the coalition with Elam, the Chaldeans and the Arabs and the siege of Babylon, until its fall and the king\'s death (648 BCE).',
                 '政权全期：自起兵（前652年）起，与埃兰、迦勒底人与阿拉伯人结盟，巴比伦被围，至城陷王死（前648年）止。')],
              'enwiki;' + CDL, TAG[0] + 'Babylon under Shamash-shum-ukin\'s revolt added (R4 a; D2 a)')

# --- Neo-Elamite kingdom (C081; R1 a)
NEL = add('nel', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Elam', 'name_zh': '埃兰', 'qualifier_en': 'Neo-Elamite kingdom',
                  'qualifier_zh': '新埃兰王国', 'enwiki': 'Elam', 'founder_en': 'Humban-tahra', 'founder_zh': '洪班-塔赫拉'},
          [SP(-814, -645, 'enwiki;' + WHE,
              'S184 C081. R1 a (standards v1.51): the Neo-Elamite kingdom after the dark age (c. 1100–814), which exceeds §3.3\'s 25 years, so not a later span of the Middle Elamite kingdom. The kingdom of the kings of Anshan and Susa. Starts c. 814 BCE, its first record after the dark age: Elamite troops fought for Marduk-balassu-iqbi of Babylon against Shamshi-Adad V (S187 D1 a: a kingdom recorded before its first named ruler starts at its first contemporary record); Humban-tahra (c. 760) is its first named king. Humban-nikash I fought Sargon II at Der (720) beside Marduk-apla-iddina II; Shutruk-Nahhunte II, Hallutash-Inshushinak I and Humban-menanu backed the Babylonian revolts against Sennacherib (Halule, 691); under the Hubanid line Urtak and Teumman invaded Babylonia, Teumman fell at the Ulai (653), and the princes Ashurbanipal backed (Ummanigash, Tammaritu I, a house restored by him: investiture) and their rivals joined Shamash-shum-ukin\'s revolt. Ends c. 645 BCE, after Ashurbanipal\'s sack of Susa (646) and the flight and capture of Humban-haltash III; Elamite rule survived only in local kingdoms (the kings of Susa, c. 635–539, recorded separately: S188 D3). Reigns after enwiki\'s "List of rulers of Elam". ' + T_A[0] + 'first contemporary record c. 814 (Shamshi-Adad V\'s inscription); Babylonian and Assyrian chronicles from Humban-nikash I.',
              'S184 C081。R1 a（标准v1.51）：黑暗时代（约前1100—前814年）之后之新埃兰王国，黑暗时代逾§3.3之25年，故非中埃兰王国之后续一段。安善与苏萨诸王之王国。约前814年为始，即黑暗时代后之首见记载：埃兰军为巴比伦之马尔杜克-巴拉苏-伊克比与沙姆希-阿达德五世作战（S187 D1 a：首位具名统治者之前已有记载之王国，以最早同时代记载为始）；洪班-塔赫拉（约前760年）为首位具名之王。洪班-尼卡什一世与马尔杜克-阿普拉-伊丁纳二世于德尔与萨尔贡二世交战（前720年）；舒特鲁克-纳洪特二世、哈卢塔什-因舒希纳克一世与洪班-美纳努支持巴比伦反辛那赫里布之起事（哈卢勒，前691年）；胡班王系之乌尔塔克与特乌曼侵巴比伦尼亚，特乌曼战死于乌莱河（前653年），亚述巴尼拔所扶之诸王子（乌马尼加什、塔马里图一世，本家之人：属册封）及其对手皆加入沙马什-舒姆-乌金之叛。约前645年止：亚述巴尼拔毁苏萨（前646年），洪班-哈尔塔什三世出逃被擒；此后埃兰之统治仅存于地方王国（苏萨诸王，约前635—前539年，另录：S188 D3）。在位年代依英文维基“埃兰统治者列表”。' + T_A[1] + '最早同时代记载约为前814年（沙姆希-阿达德五世铭文）；自洪班-尼卡什一世起有巴比伦与亚述编年史。', cert='disputed')],
          [P(-814, -743, 'The early Neo-Elamite kingdom', '早期新埃兰王国',
             'From the first record after the dark age (c. 814 BCE): Elamite troops at Der for Babylon, Humban-tahra the first named king, until Humban-nikash I (743 BCE).',
             '自黑暗时代后之首见记载（约前814年）起：埃兰军赴德尔援巴比伦，洪班-塔赫拉为首位具名之王，至洪班-尼卡什一世（前743年）止。'),
           P(-743, -717, 'Humban-nikash I', '洪班-尼卡什一世',
             'From Humban-nikash I (743 BCE): the alliance with Marduk-apla-iddina II and the battle of Der against Sargon II, until Shutruk-Nahhunte II (717 BCE).',
             '自洪班-尼卡什一世（前743年）起：与马尔杜克-阿普拉-伊丁纳二世结盟，于德尔与萨尔贡二世交战，至舒特鲁克-纳洪特二世（前717年）止。'),
           P(-717, -688, 'Shutruk-Nahhunte II to Humban-menanu', '舒特鲁克-纳洪特二世至洪班-美纳努',
             'From Shutruk-Nahhunte II (717 BCE): the contest over Ellipi, Sennacherib\'s campaign into Elam, the capture of Ashur-nadin-shumi and the battle of Halule, until Humban-haltash I (688 BCE).',
             '自舒特鲁克-纳洪特二世（前717年）起：争埃利皮，辛那赫里布进军埃兰，擒亚述-纳丁-舒米，哈卢勒之战，至洪班-哈尔塔什一世（前688年）止。'),
           P(-688, -653, 'The Hubanid kings to Teumman', '胡班王系至特乌曼',
             'From Humban-haltash I (688 BCE): peace and then war with Esarhaddon and Ashurbanipal, Urtak\'s invasion of Babylonia and Teumman\'s reign, until his death at the Ulai (653 BCE).',
             '自洪班-哈尔塔什一世（前688年）起：与以撒哈顿及亚述巴尼拔先和后战，乌尔塔克侵巴比伦尼亚，特乌曼在位，至其战死于乌莱河（前653年）止。'),
           P(-653, -645, 'The last Neo-Elamite kings', '末代新埃兰诸王',
             'From the battle of the Ulai (653 BCE): rival kings backed by Assyria and by Babylon, the war of Shamash-shum-ukin, Ashurbanipal\'s campaigns and the sack of Susa (646), until Humban-haltash III\'s capture (c. 645 BCE).',
             '自乌莱河之战（前653年）起：亚述与巴比伦各扶之争立诸王，沙马什-舒姆-乌金之战，亚述巴尼拔诸役与毁苏萨（前646年），至洪班-哈尔塔什三世被擒（约前645年）止。')],
          'enwiki;' + WHE, TAG[0] + 'S184 C081 added (R1 a)')

# --- the late Elamite kings of Susa (D3)
LEL = None
if A3:
    LEL = add('lel', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Elam', 'name_zh': '埃兰', 'qualifier_en': 'Late Elamite kings of Susa',
                      'qualifier_zh': '晚期埃兰之苏萨诸王', 'enwiki': 'Elam', 'founder_en': 'Shutur-Nahhunte', 'founder_zh': '舒图尔-纳洪特'},
              [SP(-635, -539, 'enwiki;' + WHE,
                  'The Elamite kingdom of Susa after the Assyrian sack. Starts c. 635 BCE with Shutur-Nahhunte, son of Indada (whose royal status is speculative), who treated with Nabopolassar and received back the Elamite gods taken by Assyria; his son Humban-kitin, Hallutash-Inshushinak II (in Babylonian records, c. 598–583), Ummanunu (archives of Susa), Shilhak-Inshushinak II and Atta-hamiti-Inshushinak I, who again called himself "king of Anshan and Susa" and campaigned, followed in a tentative order; other rulers held Zamin and Ayapir at the same time. Not a later span of the Neo-Elamite kingdom: the kings have no known tie to Humban-haltash III\'s house (§3.3 criterion 1; S188 D3 a). Ends c. 539 BCE, when Cyrus II took Babylonia and Susa\'s gods were returned (the Cyrus Cylinder). Nominal end: c. 530 BCE (Tepti-Humban-Inshushinak II, possibly ruling as Cyrus\'s vassal). Order and dates tentative, after enwiki\'s "List of rulers of Elam". ' + T_A[0] + 'first contemporary record c. 626 (Shutur-Nahhunte\'s dealings with Nabopolassar in the Babylonian records).',
                  '亚述毁城之后之苏萨埃兰王国。约前635年为始，以因达达（其王位身份存疑）之子舒图尔-纳洪特为首，其与那波帕拉萨尔往来，收回为亚述所掠之埃兰诸神；其子洪班-基廷、哈卢塔什-因舒希纳克二世（见于巴比伦记载，约前598—前583年）、乌马努努（见于苏萨档案）、希尔哈克-因舒希纳克二世与复称“安善与苏萨之王”并有征战之阿塔-哈米提-因舒希纳克一世相继，次序未定；同时另有统治者据扎明与阿亚皮尔。非新埃兰王国之后续一段：诸王与洪班-哈尔塔什三世一家无可考之联系（§3.3第1项；S188 D3 a）。约前539年止：居鲁士二世取巴比伦尼亚，苏萨诸神获归（居鲁士圆筒）。名义终止：约前530年（特普提-洪班-因舒希纳克二世，或以居鲁士附庸身份统治）。次序与年代未定，依英文维基“埃兰统治者列表”。' + T_A[1] + '最早同时代记载约为前626年（巴比伦记载中舒图尔-纳洪特与那波帕拉萨尔之往来）。', cert='disputed')],
              [P(-635, -595, 'Shutur-Nahhunte and Humban-kitin', '舒图尔-纳洪特与洪班-基廷',
                 'From Shutur-Nahhunte (c. 635 BCE): diplomacy with Nabopolassar and the return of the gods and his son Humban-kitin, until Hallutash-Inshushinak II (c. 595 BCE).',
                 '自舒图尔-纳洪特（约前635年）起：与那波帕拉萨尔之外交与诸神之归还，及其子洪班-基廷，至哈卢塔什-因舒希纳克二世（约前595年）止。'),
               P(-595, -539, 'The last kings of Anshan and Susa', '末代安善与苏萨诸王',
                 'From Hallutash-Inshushinak II (c. 595 BCE): the kings of the first half of the 6th century, Ummanunu, Shilhak-Inshushinak II and Atta-hamiti-Inshushinak I\'s campaigns, Tepti-Humban-Inshushinak II, until Cyrus II\'s conquest of Babylonia (c. 539 BCE).',
                 '自哈卢塔什-因舒希纳克二世（约前595年）起：6世纪前半期诸王，乌马努努、希尔哈克-因舒希纳克二世与阿塔-哈米提-因舒希纳克一世之征战，特普提-洪班-因舒希纳克二世，至居鲁士二世征服巴比伦尼亚（约前539年）止。')],
              'enwiki;' + WHE, TAG[0] + 'the late Elamite kingdom of Susa added (D3 a)')

# --- Mannaea (C074)
MAN = add('man', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Mannaea', 'name_zh': '曼奈', 'enwiki': 'Mannaea', 'wikidata': 'Q552328',
                  'founder_en': 'Udaki', 'founder_zh': '乌达基'},
          [SP(-828, -615, 'enwiki;' + IMA + ';' + OMA,
              'S184 C074. The kingdom south of Lake Urmia, with Izirtu (Zirta) as its capital. Starts c. 828 BCE, when Shalmaneser III\'s annals first name Mannaea and its ruler Udaki; contested between Urartu and Assyria, it grew under Iranzu (c. 740–719), a tributary of Tiglath-Pileser III and Sargon II who lost Zikirtu to Mitatti\'s revolt. Iranzu\'s son Aza was overthrown with Urartian help (716) by his brother Ullusunu, whom Sargon confirmed after taking Izirtu (a prince of the house: investiture, V1). Ahsheri (fl. 676–c. 659) enlarged the kingdom while paying tribute, was defeated by Ashurbanipal (c. 660) and killed in a revolt; Ualli, his son, stayed Assyria\'s ally. Ends c. 615 BCE: Mannaean troops fought beside the Assyrians against Nabopolassar at Qablinu (616) and the land passed under the Medes between 615 and 611. ' + T_A[0] + 'first contemporary record c. 828 (Shalmaneser III\'s annals).',
              'S184 C074。乌尔米耶湖以南之王国，都伊兹尔图（兹尔塔）。约前828年为始，沙尔马那塞尔三世年代记首载曼奈及其统治者乌达基；乌拉尔图与亚述争之，伊兰祖（约前740—前719年）时国势渐强，其为提格拉-帕拉萨尔三世与萨尔贡二世之纳贡者，因米塔提之叛失兹基尔图。伊兰祖之子阿扎被其弟乌卢苏努借乌拉尔图之助推翻（前716年），萨尔贡取伊兹尔图后认可乌卢苏努（本家王子：属册封，V1）。阿赫舍里（约前676—前659年）纳贡而拓土，为亚述巴尼拔所败（约前660年），死于叛乱；其子瓦利仍为亚述之盟友。约前615年止：曼奈军与亚述人于卡布利努共抗那波帕拉萨尔（前616年），其地于前615—前611年间归于米底。' + T_A[1] + '最早同时代记载约为前828年（沙尔马那塞尔三世年代记）。', cert='disputed')],
          [P(-828, -740, 'Udaki and the early kingdom', '乌达基与早期王国',
             'From the first record of Mannaea and Udaki (c. 828 BCE): Assyrian and Urartian campaigns and Urartian forts on its land, until Iranzu (c. 740 BCE).',
             '自曼奈与乌达基首见记载（约前828年）起：亚述与乌拉尔图之征伐，乌拉尔图于其地筑堡，至伊兰祖（约前740年）止。'),
           P(-740, -716, 'Iranzu and Aza', '伊兰祖与阿扎',
             'From Iranzu (c. 740 BCE): the kingdom at its height as Assyria\'s ally against Urartu, the secession of Zikirtu (719), Aza\'s short reign, until his overthrow (716 BCE).',
             '自伊兰祖（约前740年）起：王国鼎盛，为亚述之盟友以抗乌拉尔图，兹基尔图分离（前719年），阿扎短暂在位，至其被推翻（前716年）止。'),
           P(-716, -660, 'Ullusunu and Ahsheri', '乌卢苏努与阿赫舍里',
             'From Ullusunu (716 BCE): Sargon II\'s capture of Izirtu and the horse trade, the Cimmerians, Ahsheri\'s expansion and revolts against Esarhaddon, until his defeat by Ashurbanipal (c. 660 BCE).',
             '自乌卢苏努（前716年）起：萨尔贡二世取伊兹尔图与马匹贸易，辛梅里安人，阿赫舍里之拓土与反以撒哈顿，至其为亚述巴尼拔所败（约前660年）止。'),
           P(-660, -615, 'Ualli and the last years', '瓦利与末年',
             'From Ahsheri\'s defeat (c. 660 BCE): revolt and his death, Ualli as Assyria\'s ally, the Scythians and the rise of the Medes, until the defeat at Qablinu and the Median conquest (c. 615 BCE).',
             '自阿赫舍里之败（约前660年）起：叛乱与其死，瓦利为亚述之盟友，斯基泰人与米底之兴，至卡布利努之败与米底征服（约前615年）止。')],
          'enwiki;' + IMA, TAG[0] + 'S184 C074 added')

# --- Ellipi (C082 tested: two successive rulers in Assyrian records, Ishpabara a prince of the house backed by Sargon II: added)
ELP = add('elp', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Ellipi', 'name_zh': '埃利皮', 'enwiki': 'Ellipi', 'wikidata': 'Q1332370',
                  'founder_en': 'Dalta', 'founder_zh': '达尔塔'},
          [SP(-715, -702, 'enwiki;' + HEL + ';' + CSN,
              'S184 C082, tested: the Zagros kingdom between Babylonia, Media, Mannaea and Elam, ruled from Marubishti, with an Elamite population and an Iranian dynasty. Two successive kings are named in contemporary records (the R3 test): Dalta, at first Sargon II\'s enemy, paid tribute from Sargon\'s eighth year and is dated from then (c. 715; earlier mentions of the land name no king); after his death (707) his nephews fought for the throne, Nibe with Elamite and Ishpabara with Assyrian troops (a prince of the house: investiture, V1). Ishpabara joined Marduk-apla-iddina II\'s revolt (703), its own war (V3). Ends in 702 BCE, when Sennacherib took Marubishti and Akkuddu and added part of the land to the province of Harhar; Ellipi then disappears from the records. ' + T_A[0] + 'first contemporary record c. 715 (Sargon II\'s annals).',
              'S184 C082，经检验：扎格罗斯山中之王国，介于巴比伦尼亚、米底、曼奈与埃兰之间，都马鲁比什提，居民属埃兰系，王朝为伊朗系。同时代记载载有两位相继之王（R3之检验）：达尔塔初为萨尔贡二世之敌，自萨尔贡第八年起纳贡，自此起算（约前715年；此前提及其地者未载其王）；其卒（前707年）后诸侄争位，尼贝得埃兰之兵，伊什帕巴拉得亚述之兵（本家王子：属册封，V1）。伊什帕巴拉参与马尔杜克-阿普拉-伊丁纳二世之叛（前703年），为其自主之战（V3）。前702年止：西拿基立取马鲁比什提与阿库杜，割其地一部入哈尔哈尔省；此后埃利皮不见于记载。' + T_A[1] + '最早同时代记载约为前715年（萨尔贡二世年代记）。', cert='disputed', ep='')],
          [P(-715, -702, 'Dalta and Ishpabara', '达尔塔与伊什帕巴拉',
             'The whole polity: from Dalta\'s first dated record (c. 715 BCE), the Assyrian rescue from a coup, the succession war of Nibe and Ishpabara (707) and the revolt of 703, until Sennacherib took Marubishti (702 BCE).',
             '政权全期：自达尔塔首见纪年记载（约前715年）起，亚述助其平定政变，尼贝与伊什帕巴拉争位之战（前707年），前703年之叛，至西拿基立取马鲁比什提（前702年）止。')],
          'enwiki;' + HEL, TAG[0] + 'S184 C082 tested and added')

# --- the Teispid kingdom of Anshan (C090; D5)
ANS_EN = ('the kingdom of Anshan (the plain of Marvdasht in Fars) under the Teispids. Teispes, son of Achaemenes, became king of Anshan as Elamite power '
          'weakened after the Assyrian sack of Susa (Briant dates his accession c. 635 BCE; enwiki\'s "Teispes" gives 675–640); Cyrus I and Cambyses I followed, '
          'each "great king, king of Anshan" in the Cyrus Cylinder, and Cambyses married Mandane, daughter of Astyages (Herodotus); whether Anshan was a Median '
          'vassal is known only from Herodotus. Kurash of Parsumash, who sent tribute and his son Arukku to Ashurbanipal (c. 646), may be Cyrus I (disputed). '
          'Cyrus II succeeded his father (559), rose against Astyages (553) and took Ecbatana (550). ')
ANS_ZH = ('泰斯皮斯王朝治下之安善王国（法尔斯之马尔乌达什特平原）。阿契美尼斯之子泰斯皮斯于亚述毁苏萨、埃兰势衰之际为安善王（布里昂定其即位约在前635年；英文维基“泰斯皮斯”作前675—前640年）；'
          '居鲁士一世与冈比西斯一世相继，居鲁士圆筒各称“大王，安善王”，冈比西斯娶阿斯提阿格斯之女曼达尼（希罗多德）；安善是否为米底之附庸仅见于希罗多德。'
          '向亚述巴尼拔纳贡并遣子阿鲁库为质之帕尔苏马什之库拉什（约前646年）或即居鲁士一世（有争议）。居鲁士二世继其父（前559年），起兵反阿斯提阿格斯（前553年），取埃克巴坦那（前550年）。')
ANS = None
ANS_PH = P(-635, -550, 'The kingdom of Anshan', '安善王国',
           'From Teispes\' kingship (c. 635 BCE): Cyrus I, Cambyses I and the marriage to the Median house, Cyrus II\'s accession (559) and revolt against Astyages, until the capture of Ecbatana (550 BCE).',
           '自泰斯皮斯为王（约前635年）起：居鲁士一世、冈比西斯一世与米底王室联姻，居鲁士二世即位（前559年）并反阿斯提阿格斯，至取埃克巴坦那（前550年）止。')
if not A5:
    ANS = add('ans', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Anshan', 'name_zh': '安善', 'qualifier_en': 'Teispid kingdom',
                      'qualifier_zh': '泰斯皮斯王国', 'enwiki': 'Teispids', 'wikidata': 'Q2400993', 'founder_en': 'Teispes', 'founder_zh': '泰斯皮斯'},
              [SP(-635, -550, 'enwiki;' + ICY, 'S184 C090. ' + ANS_EN[0].upper() + ANS_EN[1:] + 'Ends in 550 BCE, when Cyrus II\'s conquest of Media is read as the foundation of the Achaemenid Empire (P00085; S188 D5 b). ' + T_A[0] + 'first contemporary record c. 646 (Kurash of Parsumash in Ashurbanipal\'s inscription, if he is Cyrus I) and the seal of "Kurash of Anshan, son of Teispes" from Persepolis.',
                  'S184 C090。' + ANS_ZH + '前550年止：居鲁士二世征服米底视为阿契美尼德帝国（P00085）之建立（S188 D5 b）。' + T_A[1] + '最早同时代记载约为前646年（亚述巴尼拔铭文中之帕尔苏马什之库拉什，若其即居鲁士一世）及波斯波利斯出土之“安善之库拉什，泰斯皮斯之子”印章。', cert='disputed', ep='')],
              [ANS_PH], 'enwiki;' + ICY, TAG[0] + 'S184 C090 added (D5 b)')
ACHK = ANS if not A5 else ACH   # the polity that holds the Teispid kings

NEW = [BAB] + ([MBD, RBL] if A1 else []) + ([SSU] if A2 else []) + [NEL] + ([LEL] if A3 else []) + [MAN, ELP] + ([ANS] if not A5 else [])
LEG = [ASY, NBE, URA, MED]
for pid, typ, en, zh, nen, nzh in [
        (BAB, 'alternative', 'Karduniash', '卡尔杜尼亚什', 'The Kassite-era name of the land, still used in Assyrian records', '加喜特时代之国名，亚述记载仍沿用'),
        (BAB, 'historiographic', 'Second Dynasty of Isin', '伊辛第二王朝', 'Dynasty IV of Babylon (c. 1153–1022 BCE)', '巴比伦第四王朝（约前1153—前1022年）'),
        (BAB, 'historiographic', 'Dynasty E', 'E王朝', 'Dynasty VIII of Babylon (c. 975–732 BCE), a mixed line of kings', '巴比伦第八王朝（约前975—前732年），诸王出自不同家族'),
        (NEL, 'alternative', 'Anshan and Susa', '安善与苏萨', 'The kings\' title "king of Anshan and Susa"', '诸王之号“安善与苏萨之王”'),
        (MAN, 'alternative', 'Minni', '米尼', 'The biblical name (Jeremiah 51:27)', '圣经之名（耶利米书51:27）')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def keep(pid, phid, **ch):
    p = next(x for x in d.phases(pid) if x['phase_id'] == phid)
    q = {k: p[k] for k in ('start', 'end', 'name_en', 'name_zh', 'note_en', 'note_zh')}
    q.update({k: str(v) for k, v in ch.items()})
    return q

# Assyria (P00026): one span c. 1735–609; the B2 phases kept (D6 moves the boundary of -09/-10); the legacy phases -01 to -06 re-cut
SACK = -1475 if A6 else -1430
SPN(ASY, 1, 'enwiki;' + CDL + ';' + BRA,
    'Assyria from the end of Shamshi-Adad\'s line to the fall of Harran. Starts c. 1735 BCE: Puzur-Sin drove Asinum, "of foreign seed", from Assur and restored native rule; after the usurpers, Bel-bani founded the Adaside dynasty (c. 1700), which ruled Assyria to its end (S186 D1 a). Assur was a tributary of Mitanni from Saushtatar\'s sack (' + ('c. 1475, under Nur-ili: S188 D6 a' if A6 else 'c. 1430: S188 D6 b') + ') to Ashur-uballit I but kept its own kings, building and treaties, so I2 holds. Ashur-uballit I (1363–1328) threw off the overlordship and wrote to Pharaoh as a great king; Adad-nirari I and Shalmaneser I conquered Hanigalbat, and Tukulti-Ninurta I defeated the Hittites at Nihriya and ruled Babylon (1225–1216). After his murder (1207) and a long decline, Tiglath-Pileser I fought the Aramaeans to the Mediterranean; Assyria then shrank to its heartland until Ashur-dan II and Adad-nirari II (934–891) began the reconquest. Ashurnasirpal II and Shalmaneser III made Assyria the dominant power; after the civil war of 827–820 and the age of the magnates, Tiglath-Pileser III (745–727) built the provincial empire, ruled Babylon from 729 and made the Levant provinces; Sargon II, Sennacherib, Esarhaddon and Ashurbanipal took Israel, Musasir, Egypt (671) and Susa (646). After Ashurbanipal the Babylonians under Nabopolassar and the Medes under Cyaxares took Assur (614), Nineveh (612) and Harran (610). Ends in 609 BCE, when Ashur-uballit II, ruling at Harran with the title of crown prince, failed to retake it with Egyptian help; the monarchy was never restored. ' + KL[0] + 'Evidence tier A (I4 v1.24): royal inscriptions from Assur and the Assyrian King List.',
    '沙姆希-阿达德一系终结至哈兰陷落之亚述。约前1735年为始：普祖尔-辛将“异族之种”阿西努姆逐出亚述城，恢复本土统治；诸篡位者之后，贝勒-巴尼开阿达西王朝（约前1700年），统治亚述至终（S186 D1 a）。自绍什塔塔尔洗劫（' + ('约前1475年，努尔-伊利在位时：S188 D6 a' if A6 else '约前1430年：S188 D6 b') + '）至亚述-乌巴利特一世，亚述城为米坦尼之纳贡国，然仍有其王，营建立约如故，故I2成立。亚述-乌巴利特一世（前1363—前1328年）摆脱宗主，以大王之身份致书法老；阿达德-尼拉里一世与沙尔马那塞尔一世征服哈尼加尔巴特，图库尔蒂-尼努尔塔一世于尼赫里亚败赫梯，统治巴比伦（前1225—前1216年）。其遇弑（前1207年）后长期衰落，提格拉-帕拉萨尔一世与阿拉姆人战至地中海；此后亚述退守本土，至亚述-丹二世与阿达德-尼拉里二世（前934—前891年）始收复失地。亚述纳西尔帕二世与沙尔马那塞尔三世使亚述成为霸主；前827—前820年内战与权臣时代之后，提格拉-帕拉萨尔三世（前745—前727年）建立行省帝国，自前729年统治巴比伦，以黎凡特为行省；萨尔贡二世、辛那赫里布、以撒哈顿与亚述巴尼拔取以色列、穆萨西尔、埃及（前671年）与苏萨（前646年）。亚述巴尼拔之后，那波帕拉萨尔之巴比伦人与基亚克萨雷斯之米底人取亚述城（前614年）、尼尼微（前612年）与哈兰（前610年）。前609年止：以王储名号据哈兰之亚述-乌巴利特二世借埃及之助反攻哈兰失败；王政自此不复。' + KL[1] + '证据等级A（I4 v1.24）：亚述城之王室铭文与《亚述王表》。',
    start_precision='circa', end_precision='')
if A6:   # D6 a: the boundary of the B2 phases -09/-10 moves to c. 1475 (set before the re-phasing so both keep their IDs and grades)
    d.set_phase('P00026-09', end=str(SACK), source='enwiki;' + CDL, reason='S188 D6 a',
                note_en='From Puzur-Ashur III (c. 1521 BCE): the city walls extended, border treaties with Babylonia and gifts from Egypt, until Saushtatar\'s sack of Assur under Nur-ili (c. 1475 BCE).',
                note_zh='自普祖尔-亚述三世（约前1521年）起：扩建城墙，与巴比伦尼亚立边界之约，得埃及之赠礼，至努尔-伊利在位时绍什塔塔尔洗劫亚述城（约前1475年）止。')
    d.set_phase('P00026-10', start=str(SACK), source='enwiki;' + CDL, reason='S188 D6 a',
                note_en='From Saushtatar\'s sack of Assur (c. 1475 BCE, under Nur-ili): Assur a tributary of Mitanni that kept its own kings, building and treaties with Babylon and Egypt, until Ashur-uballit I (c. 1363 BCE).',
                note_zh='自绍什塔塔尔洗劫亚述城（约前1475年，努尔-伊利在位时）起：亚述城为米坦尼之纳贡国，仍有其王，营建如故，与巴比伦、埃及立约通好，至亚述-乌巴利特一世（约前1363年）止。')
ASY_P = [keep(ASY, 'P00026-07'), keep(ASY, 'P00026-08'), keep(ASY, 'P00026-09'), keep(ASY, 'P00026-10')]
ASY_P += [
    P(-1363, -1305, 'Ashur-uballit I to Arik-den-ili', '亚述-乌巴利特一世至阿里克-丹-伊利',
      'From Ashur-uballit I (1363 BCE): the end of Mitanni\'s overlordship, the Amarna letters to Pharaoh, intervention in Babylon\'s succession and wars in the Zagros, until Adad-nirari I (1305 BCE).',
      '自亚述-乌巴利特一世（前1363年）起：摆脱米坦尼宗主权，致法老之阿马尔纳书信，干预巴比伦之继承，征战扎格罗斯山，至阿达德-尼拉里一世（前1305年）止。'),
    P(-1305, -1206, 'Adad-nirari I to Tukulti-Ninurta I', '阿达德-尼拉里一世至图库尔蒂-尼努尔塔一世',
      'From Adad-nirari I (1305 BCE): the conquest of Hanigalbat, Shalmaneser I\'s provinces to the Euphrates, Tukulti-Ninurta I\'s victory at Nihriya, his rule of Babylon and new capital, until his murder (1207 BCE).',
      '自阿达德-尼拉里一世（前1305年）起：征服哈尼加尔巴特，沙尔马那塞尔一世设行省至幼发拉底河，图库尔蒂-尼努尔塔一世胜于尼赫里亚，统治巴比伦，建新都，至其遇弑（前1207年）止。'),
    P(-1206, -1114, 'From Tukulti-Ninurta I\'s murder to Ashur-resh-ishi I', '自图库尔蒂-尼努尔塔一世遇弑至亚述-雷什-伊希一世',
      'From Tukulti-Ninurta I\'s murder (1207 BCE): disputed successions, Babylonian and Elamite pressure, Ashur-dan I\'s long reign and Ashur-resh-ishi I\'s wars with Nebuchadnezzar I, until Tiglath-Pileser I (1114 BCE).',
      '自图库尔蒂-尼努尔塔一世遇弑（前1207年）起：继承纷争，巴比伦与埃兰之压力，亚述-丹一世长期在位，亚述-雷什-伊希一世与尼布甲尼撒一世交战，至提格拉-帕拉萨尔一世（前1114年）止。'),
    P(-1114, -1055, 'Tiglath-Pileser I and Ashur-bel-kala', '提格拉-帕拉萨尔一世与亚述-贝勒-卡拉',
      'From Tiglath-Pileser I (1114 BCE): campaigns against the Mushki, Nairi and the Aramaeans to the Mediterranean, the sack of Babylon, Ashur-bel-kala\'s wars, until his death (1056 BCE).',
      '自提格拉-帕拉萨尔一世（前1114年）起：征穆什基、奈里与阿拉姆人直至地中海，劫掠巴比伦，亚述-贝勒-卡拉之战，至其卒（前1056年）止。'),
    P(-1055, -934, 'The Aramaean retreat', '阿拉姆人压境下之退缩',
      'From Ashur-bel-kala\'s death (1056 BCE): a century of contraction to the Assyrian heartland under Aramaean pressure and poorly recorded kings, until Ashur-dan II (934 BCE).',
      '自亚述-贝勒-卡拉之卒（前1056年）起：阿拉姆人压境，退守亚述本土达一世纪，诸王记载甚少，至亚述-丹二世（前934年）止。'),
    P(-934, -859, 'Ashur-dan II to Ashurnasirpal II', '亚述-丹二世至亚述纳西尔帕二世',
      'From Ashur-dan II (934 BCE): the reconquest of the Assyrian lands, Adad-nirari II\'s wars with Babylon, Ashurnasirpal II\'s campaigns to the Mediterranean and his capital at Kalhu, until Shalmaneser III (859 BCE).',
      '自亚述-丹二世（前934年）起：收复亚述旧地，阿达德-尼拉里二世与巴比伦交战，亚述纳西尔帕二世征伐至地中海并都卡尔胡，至沙尔马那塞尔三世（前859年）止。'),
    P(-859, -824, 'Shalmaneser III', '沙尔马那塞尔三世',
      'From Shalmaneser III (859 BCE): the battle of Qarqar (853), the treaty with Babylon, campaigns against Urartu and Damascus and tribute from Israel, until the civil war and his death (824 BCE).',
      '自沙尔马那塞尔三世（前859年）起：卡尔卡尔之战（前853年），与巴比伦立约，征乌拉尔图与大马士革，以色列纳贡，至内战与其卒（前824年）止。'),
    P(-824, -745, 'Shamshi-Adad V to Ashur-nirari V', '沙姆希-阿达德五世至亚述-尼拉里五世',
      'From Shamshi-Adad V (824 BCE): the end of the civil war, the capture of Babylon\'s kings, Adad-nirari III and Shammuramat, the magnates\' power and Urartian rivalry, until Tiglath-Pileser III (745 BCE).',
      '自沙姆希-阿达德五世（前824年）起：内战结束，俘巴比伦诸王，阿达德-尼拉里三世与沙穆拉马特，权臣擅权与乌拉尔图争雄，至提格拉-帕拉萨尔三世（前745年）止。'),
    P(-745, -705, 'Tiglath-Pileser III to Sargon II', '提格拉-帕拉萨尔三世至萨尔贡二世',
      'From Tiglath-Pileser III (745 BCE): the provincial reform and standing army, the kingship of Babylon (729), the fall of Samaria (722), Sargon II\'s eighth campaign (714) and Dur-Sharrukin, until his death in Tabal (705 BCE).',
      '自提格拉-帕拉萨尔三世（前745年）起：行省改革与常备军，兼巴比伦王位（前729年），撒马利亚陷落（前722年），萨尔贡二世第八次远征（前714年）与杜尔-沙鲁金，至其战死于塔巴勒（前705年）止。'),
    P(-705, -669, 'Sennacherib and Esarhaddon', '辛那赫里布与以撒哈顿',
      'From Sennacherib (705 BCE): Nineveh rebuilt as capital, the campaign against Judah (701), the destruction of Babylon (689), Esarhaddon\'s rebuilding of Babylon and conquest of Egypt (671), until his death (669 BCE).',
      '自辛那赫里布（前705年）起：重建尼尼微为都，征犹大（前701年），毁巴比伦（前689年），以撒哈顿重建巴比伦并征服埃及（前671年），至其卒（前669年）止。'),
    P(-669, -631, 'Ashurbanipal', '亚述巴尼拔',
      'From Ashurbanipal (669 BCE): the loss of Egypt, the civil war with Shamash-shum-ukin (652–648), the destruction of Elam and the sack of Susa (646) and the library of Nineveh, until his death (631 BCE).',
      '自亚述巴尼拔（前669年）起：失埃及，与沙马什-舒姆-乌金之内战（前652—前648年），灭埃兰，毁苏萨（前646年），尼尼微图书馆，至其卒（前631年）止。'),
    P(-631, -609, 'The fall of Assyria', '亚述之覆亡',
      'From Ashur-etil-ilani (631 BCE): Sin-shumu-lishir\'s revolt, the loss of Babylonia to Nabopolassar, the fall of Assur (614), Nineveh (612) and Harran (610), until Ashur-uballit II\'s failure to retake Harran (609 BCE).',
      '自亚述-埃提勒-伊拉尼（前631年）起：辛-舒穆-利希尔之叛，失巴比伦尼亚于那波帕拉萨尔，亚述城（前614年）、尼尼微（前612年）与哈兰（前610年）相继陷落，至亚述-乌巴利特二世反攻哈兰失败（前609年）止。')]
rp(ASY, ASY_P, src='enwiki;' + CDL)

# Neo-Babylonian Empire (P00082)
SPN(NBE, 1, 'enwiki;' + CDL,
    'the Chaldean (Dynasty X) kingdom of Babylon. Starts in 626 BCE, when Nabopolassar, a Babylonian rebel, defeated Sin-shar-ishkun\'s army and was crowned at Babylon (22/23 November 626) after a century of Assyrian rule (v1.11: a new polity, not a later span of Babylonia, which ended in 729; the native kingdoms of 722–710, 694–689 and 652–648 are other houses). Nabopolassar with Cyaxares of Media destroyed Assyria (614–609); Nebuchadnezzar II defeated Egypt at Carchemish (605), took Jerusalem (597, 587) and rebuilt Babylon; after three short reigns, Nabonidus (556–539) spent ten years at Tayma while his son Belshazzar governed Babylon. Ends in 539 BCE, when Cyrus II defeated the Babylonians at Opis and entered Babylon. ' + KL[0] + T_A[0] + 'first contemporary record 626 (the Babylonian Chronicle; Nabopolassar\'s inscriptions).',
    '迦勒底（第十王朝）巴比伦王国。前626年为始：巴比伦起事者那波帕拉萨尔败辛-沙尔-伊什昆之军，于巴比伦加冕（前626年11月22/23日），时亚述已统治一个世纪（v1.11：新政权，非止于前729年之巴比伦尼亚之后续一段；前722—前710年、前694—前689年与前652—前648年之本土王国另属他家）。那波帕拉萨尔与米底之基亚克萨雷斯灭亚述（前614—前609年）；尼布甲尼撒二世于卡尔凯美什败埃及（前605年），取耶路撒冷（前597、前587年），重建巴比伦；三短朝之后，那波尼德（前556—前539年）居泰马十年，其子伯沙撒治巴比伦。前539年止：居鲁士二世于奥皮斯败巴比伦人，入巴比伦。' + KL[1] + T_A[1] + '最早同时代记载为前626年（《巴比伦编年史》；那波帕拉萨尔铭文）。',
    certainty='certain', start_precision='', end_precision='')
rp(NBE, [P(-626, -605, 'Nabopolassar', '那波帕拉萨尔',
           'From Nabopolassar\'s coronation (626 BCE): the expulsion of the Assyrians from Babylonia, the alliance with Cyaxares and the fall of Assur, Nineveh and Harran, until his death (605 BCE).',
           '自那波帕拉萨尔加冕（前626年）起：逐亚述人出巴比伦尼亚，与基亚克萨雷斯结盟，亚述城、尼尼微与哈兰相继陷落，至其卒（前605年）止。'),
         P(-605, -562, 'Nebuchadnezzar II', '尼布甲尼撒二世',
           'From Nebuchadnezzar II (605 BCE): the victory at Carchemish, the conquest of the Levant, the destruction of Jerusalem (587) and the rebuilding of Babylon with the Ishtar Gate, until his death (562 BCE).',
           '自尼布甲尼撒二世（前605年）起：卡尔凯美什之胜，征服黎凡特，毁耶路撒冷（前587年），重建巴比伦与伊什塔尔门，至其卒（前562年）止。'),
         P(-562, -539, 'From Amel-Marduk to Nabonidus', '自阿梅勒-马尔杜克至那波尼德',
           'From Amel-Marduk (562 BCE): three short reigns, Nabonidus\' accession (556), his years at Tayma and Belshazzar\'s regency, until Cyrus II took Babylon (539 BCE).',
           '自阿梅勒-马尔杜克（前562年）起：三短朝，那波尼德即位（前556年），其居泰马与伯沙撒摄政，至居鲁士二世取巴比伦（前539年）止。')], src='enwiki;' + CDL)

# Urartu (P00061): end c. 585 (Rusa IV; the Medes took Van c. 590)
SPN(URA, 1, 'enwiki;' + WHU,
    'the kingdom of Urartu (Biainili) round Lake Van. Starts c. 858 BCE with Arame, under whom the Nairi lands became a kingdom, first named in Shalmaneser III\'s annals (his capitals Sugunia and Arzashkun were taken in 858–856); Sarduri I (who may have founded a new line, a change inside the state) moved the capital to Tushpa, Ishpuini took Musasir, Menua organised the provinces and Argishti I and Sarduri II made Urartu the largest power of the Armenian highlands until Tiglath-Pileser III defeated it (743, 735). Sargon II\'s eighth campaign (714) sacked Musasir; Argishti II and Rusa II restored the kingdom (Rusahinili, Teishebaini); after Rusa II Urartu called Ashurbanipal "father" and declined under Cimmerian and Scythian attacks. Ends c. 585 BCE with Rusa IV, the last king of the list; the Medes took Van c. 590 (some historians date the end to Cyrus II, 547). Reigns after enwiki\'s "List of kings of Urartu" (the article "Urartu" gives a later chronology for the last kings: Rusa III c. 620–609, Rusa IV c. 609–590). ' + T_A[0] + 'first contemporary record 858 (Shalmaneser III\'s annals); Urartian inscriptions from Sarduri I.',
    '凡湖周围之乌拉尔图王国（比艾尼利）。约前858年为始，以阿拉姆为首，其时奈里诸地合为一国，首见于沙尔马那塞尔三世年代记（其都苏古尼亚与阿尔扎什昆于前858—前856年被取）；萨尔杜里一世（或开新王系，属国内之变）迁都图什帕，伊什普伊尼取穆萨西尔，梅努阿整顿诸省，阿尔吉什提一世与萨尔杜里二世使乌拉尔图成为亚美尼亚高原最强之国，至提格拉-帕拉萨尔三世败之（前743、前735年）。萨尔贡二世第八次远征（前714年）劫穆萨西尔；阿尔吉什提二世与鲁萨二世复兴王国（鲁萨希尼利、泰舍拜尼）；鲁萨二世之后乌拉尔图称亚述巴尼拔为“父”，于辛梅里安人与斯基泰人之攻击下衰落。约前585年止，以王表末王鲁萨四世为终；米底约于前590年取凡城（有史家定其终于居鲁士二世，前547年）。在位年代依英文维基“乌拉尔图国王列表”（“乌拉尔图”条目于末代诸王用较晚年代：鲁萨三世约前620—前609年，鲁萨四世约前609—前590年）。' + T_A[1] + '最早同时代记载为前858年（沙尔马那塞尔三世年代记）；自萨尔杜里一世起有乌拉尔图铭文。',
    certainty='disputed', start_precision='circa', end_precision='circa', end=-585)
rp(URA, [P(-858, -834, 'Arame and Lutipri', '阿拉姆与卢提普里',
           'From Arame (c. 858 BCE): the unification of the Nairi lands, Shalmaneser III\'s capture of Sugunia and Arzashkun, Lutipri, until Sarduri I (c. 834 BCE).',
           '自阿拉姆（约前858年）起：奈里诸地统一，沙尔马那塞尔三世取苏古尼亚与阿尔扎什昆，卢提普里，至萨尔杜里一世（约前834年）止。'),
         P(-834, -785, 'Sarduri I to Menua', '萨尔杜里一世至梅努阿',
           'From Sarduri I (c. 834 BCE): the capital at Tushpa, Ishpuini\'s conquest of Musasir and the cult of Haldi, Menua\'s provinces, canals and fortresses, until Argishti I (c. 785 BCE).',
           '自萨尔杜里一世（约前834年）起：都图什帕，伊什普伊尼取穆萨西尔，奉哈尔迪，梅努阿设诸省、开运河、筑要塞，至阿尔吉什提一世（约前785年）止。'),
         P(-785, -735, 'Argishti I and Sarduri II', '阿尔吉什提一世与萨尔杜里二世',
           'From Argishti I (c. 785 BCE): Erebuni founded (782), conquests to Lake Sevan and the upper Euphrates, Sarduri II\'s hegemony over northern Syria, until his defeat by Tiglath-Pileser III (743) and Rusa I (c. 735 BCE).',
           '自阿尔吉什提一世（约前785年）起：建埃里布尼（前782年），征服至塞凡湖与幼发拉底河上游，萨尔杜里二世称霸北叙利亚，至其为提格拉-帕拉萨尔三世所败（前743年）及鲁萨一世（约前735年）止。'),
         P(-735, -714, 'Rusa I', '鲁萨一世',
           'From Rusa I (c. 735 BCE): the siege of Tushpa, the rebuilding of the kingdom, the Cimmerian defeat and Sargon II\'s eighth campaign with the sack of Musasir, until Rusa\'s death (714 BCE).',
           '自鲁萨一世（约前735年）起：图什帕被围，重整王国，败于辛梅里安人，萨尔贡二世第八次远征与穆萨西尔被劫，至鲁萨之死（前714年）止。'),
         P(-714, -639, 'Argishti II and Rusa II', '阿尔吉什提二世与鲁萨二世',
           'From Argishti II (714 BCE): recovery against the Cimmerians, peace with Assyria, Rusa II\'s new fortress cities of Rusahinili and Teishebaini, until Sarduri III (c. 639 BCE).',
           '自阿尔吉什提二世（前714年）起：抵御辛梅里安人而复兴，与亚述和好，鲁萨二世建新要塞城鲁萨希尼利与泰舍拜尼，至萨尔杜里三世（约前639年）止。'),
         P(-639, -585, 'The last kings of Urartu', '乌拉尔图末代诸王',
           'From Sarduri III (c. 639 BCE): deference to Ashurbanipal, Scythian and Median attacks, Erimena\'s line and the last Rusas, until the Median conquest (c. 590–585 BCE).',
           '自萨尔杜里三世（约前639年）起：尊亚述巴尼拔为父，斯基泰与米底之攻击，埃里梅纳一系与末代诸鲁萨，至米底征服（约前590—前585年）止。')], src='enwiki;' + WHU)

# Median Kingdom (P00071; D4)
MS = -625 if A4 else -700
MED_EN = ('the kingdom of the Medes with Ecbatana as its capital. ' + (
    'Starts c. 625 BCE with Cyaxares (Umakishtar), the first Median king named in contemporary records (the Babylonian Chronicle, from 615), who reorganised the army (Herodotus); enwiki finds no unified Median state of the kind Herodotus describes for Deioces in the Assyrian records of the early 7th century, and Iranica finds no cuneiform source tying Sargon\'s Daiukku to Deioces, so the start is the first attested ruler (S49 rule 2; S188 D4 a). Traditional (nominal) start: c. 700 BCE (Deioces, founder of Ecbatana in Herodotus; his son Phraortes, perhaps the Kashtaritu of Esarhaddon\'s queries). '
    if A4 else
    'Starts c. 700 BCE with Deioces, who according to Herodotus united the Medes and founded Ecbatana (S49 rule 1: a narrative tradition; he may be the Daiukku of Sargon\'s annals; S188 D4 b); Phraortes, perhaps the Kashtaritu of Esarhaddon\'s oracle queries (672), followed. ') +
    'Cyaxares with Nabopolassar took Assur (614), Nineveh (612) and Harran (610), then overran Mannaea and Urartu and fought Lydia until the battle of the Eclipse (585); Astyages (585–550) married his daughter to Cambyses I of Anshan. Ends in 550 BCE, when Cyrus II took Ecbatana. Many historians now doubt a Median empire with state institutions and see a loose confederacy (enwiki). ')
MED_ZH = ('以埃克巴坦那为都之米底王国。' + (
    '约前625年为始，以首位见于同时代记载之米底王基亚克萨雷斯（乌马基什塔尔，见于《巴比伦编年史》，自前615年起）为首，其整编军队（希罗多德）；英文维基认为7世纪初亚述记载中不见希罗多德所述戴奥凯斯时之统一米底国家，伊朗百科亦无楔形文献证明萨尔贡之达尤库即戴奥凯斯，故以首位可考之统治者为始（S49第2条；S188 D4 a）。传统（名义）起始：约前700年（希罗多德所记埃克巴坦那之建立者戴奥凯斯；其子弗拉欧尔特斯或即以撒哈顿卜辞中之卡什塔里图）。'
    if A4 else
    '约前700年为始，以戴奥凯斯为首，据希罗多德其统一米底人并建埃克巴坦那（S49第1条：叙事传统；其或即萨尔贡年代记中之达尤库；S188 D4 b）；弗拉欧尔特斯继之，或即以撒哈顿卜辞（前672年）中之卡什塔里图。') +
    '基亚克萨雷斯与那波帕拉萨尔取亚述城（前614年）、尼尼微（前612年）与哈兰（前610年），继而席卷曼奈与乌拉尔图，与吕底亚交战至日食之战（前585年）；阿斯提阿格斯（前585—前550年）以其女嫁安善之冈比西斯一世。前550年止：居鲁士二世取埃克巴坦那。今多有史家怀疑存在具国家制度之米底帝国，视之为松散之联盟（英文维基）。')
SPN(MED, 1, 'enwiki;' + IDE + ';' + ACX, MED_EN + (T_A[0] + 'first contemporary record 615 (the Babylonian Chronicle naming Umakishtar).' if A4 else
    'Evidence tier B (I4 v1.24): first contemporary record 615 (the Babylonian Chronicle naming Umakishtar), within 25 years of the midpoint (625), so borderline (rule 3): the line before it rests on Herodotus\' tradition.'),
    MED_ZH + (T_A[1] + '最早同时代记载为前615年（《巴比伦编年史》载乌马基什塔尔）。' if A4 else '证据等级B（I4 v1.24）：最早同时代记载为前615年（《巴比伦编年史》载乌马基什塔尔），距中点（前625年）不足25年，属临界（第3条）：此前之王系出自希罗多德之传统。'),
    certainty='disputed', start=MS, start_precision='circa', end_precision='')
MED_P = ([P(-700, -625, 'Deioces and Phraortes', '戴奥凯斯与弗拉欧尔特斯',
            'From Deioces (c. 700 BCE in Herodotus): the founding of Ecbatana, Phraortes\' wars with Assyria and the Scythian interregnum of Herodotus, until Cyaxares (c. 625 BCE).',
            '自戴奥凯斯（希罗多德所记约前700年）起：建埃克巴坦那，弗拉欧尔特斯与亚述交战，希罗多德所记斯基泰人统治期，至基亚克萨雷斯（约前625年）止。')] if not A4 else []) + [
         P(-625, -585, 'Cyaxares', '基亚克萨雷斯',
           'From Cyaxares (c. 625 BCE): the army reorganised, the fall of Assur, Nineveh and Harran with Babylon, the conquest of Mannaea and Urartu and the Lydian war, until the battle of the Eclipse (585 BCE).',
           '自基亚克萨雷斯（约前625年）起：整编军队，与巴比伦共取亚述城、尼尼微与哈兰，征服曼奈与乌拉尔图，与吕底亚交战，至日食之战（前585年）止。'),
         P(-585, -550, 'Astyages', '阿斯提阿格斯',
           'From Astyages (585 BCE): the peace with Lydia on the Halys, the marriage alliance with Anshan and the revolt of Cyrus II (553), until Cyrus took Ecbatana (550 BCE).',
           '自阿斯提阿格斯（前585年）起：与吕底亚以哈里斯河为界议和，与安善联姻，居鲁士二世起兵（前553年），至居鲁士取埃克巴坦那（前550年）止。')]
rp(MED, MED_P, src='enwiki;' + IDE)

# Achaemenid Empire (P00085; D5 a): the Teispid kingdom of Anshan as its first phase; the rest of P00085 is left to G06-B8
if A5:
    d.set_span(ACH, 1, start=-635, start_precision='circa', certainty='disputed', source='enwiki;' + ICY,
               note_en=TAG[0] + 'The Achaemenid realm from ' + ANS_EN + 'Under §3.2 the kingdom of Anshan and the empire are one polity: Cyrus II succeeded his father as king of Anshan and conquered Media (550), Lydia (547) and Babylon (539) as growth under the same house, and his new titles do not split it (v1.19; S188 D5 a). Ends in 330 BCE (Darius III\'s death after Gaugamela). The phases after 550 are reviewed in G06-B8. Evidence tier A (I4 v1.24): first contemporary record c. 646 (Kurash of Parsumash in Ashurbanipal\'s inscription, if he is Cyrus I) and the seal of "Kurash of Anshan, son of Teispes" from Persepolis; the Cyrus Cylinder (539) for the line.',
               note_zh=TAG[1] + '阿契美尼德王朝之国：' + ANS_ZH + '依§3.2，安善王国与帝国为同一政权：居鲁士二世继其父为安善王，征服米底（前550年）、吕底亚（前547年）与巴比伦（前539年），属同一王室下之扩张，其新王号不致分裂（v1.19；S188 D5 a）。前330年止（高加米拉之后大流士三世之死）。前550年以后之阶段于G06-B8审校。证据等级A（I4 v1.24）：最早同时代记载约为前646年（亚述巴尼拔铭文中之帕尔苏马什之库拉什，若其即居鲁士一世）及波斯波利斯出土之“安善之库拉什，泰斯皮斯之子”印章；王系见居鲁士圆筒（前539年）。')
    d.set_phase('P00085-01', start='-550', source=W, reason='the phase moved back to 550 after the span start was moved to c. 635 (S188 D5 a)')
    rp(ACH, [ANS_PH, keep(ACH, 'P00085-01'), keep(ACH, 'P00085-02'), keep(ACH, 'P00085-03')], src='enwiki;' + ICY)

# Mitanni (P00023): Shaushtatar's accession under D6 a
if A6:
    d.set_ruler('R000316', end='-1481', source='enwiki;britannica_mitanni', reason='end moved with Shaushtatar\'s accession (S188 D6 a)')
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == 'R000317')
    d.set_ruler('R000317', start='-1480', source='enwiki;britannica_mitanni', reason='S188 D6 a: enwiki "Mitanni" (prose) c. 1480–1460, the sack of Assur under Nur-ili (c. 1484–1473)',
                note_en=r_['note_en'] + '; enwiki "Mitanni" (prose) gives c. 1480–1460 and the sack of Assur under Nur-ili, followed here (S188 D6 a)',
                note_zh=r_['note_zh'] + '；英文维基“米坦尼”（正文）作约前1480—前1460年，洗劫亚述城在努尔-伊利时，今从之（S188 D6 a）')
    d.set_event('E02758', start=str(SACK), end=str(SACK), source='enwiki;britannica_mitanni', reason='S188 D6 a',
                note_en='Saushtatar of Mitanni sacked Assur during the reign of Nur-ili and carried its silver and gold doors to Washukanni (the Shattiwaza treaty); Assur became Mitanni\'s tributary until Ashur-uballit I.',
                note_zh='米坦尼之绍什塔塔尔于努尔-伊利在位时洗劫亚述城，将其金银之门运往瓦舒卡尼（沙提瓦扎条约）；亚述城为米坦尼之纳贡国，至亚述-乌巴利特一世止。')
    rel = next(x for x in d.t['relations'] if x['from_id'] == ASY and x['to_id'] == MIT and x['type'] == 'vassal_of')
    d.delete_relation(ASY, MIT, 'vassal_of', rel['start'], reason='start moved to c. 1475 (S188 D6 a)', source=W)
    d.add_relation(ASY, MIT, 'vassal_of', start=SACK, end=-1363, certainty='probable', source='enwiki;' + CDL + ';' + BRA,
                   note_en='Assur paid tribute to Mitanni after Saushtatar\'s sack (under Nur-ili) but kept its own kings and treaties (S186 D1 a; S188 D6 a).',
                   note_zh='绍什塔塔尔（努尔-伊利时）洗劫后亚述城向米坦尼纳贡，然仍有其王与条约（S186 D1 a；S188 D6 a）。')

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row; CDLI wiki and the sources above for the decisive facts; zhwiki has no fuller lists)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if (r['polity_id'] in (NBE, URA, MED)) or (r['polity_id'] == ASY and r['start'] and int(r['start']) >= -1363)}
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

# --- Assyria from Ashur-uballit I (legacy; enwiki "List of Assyrian kings", Chen 2020; CDLI wiki "Rulers of Mesopotamia")
LAS = ('enwiki "List of Assyrian kings" (Chen 2020); CDLI wiki', '英文维基“亚述国王列表”（陈2020年）；CDLI维基')
AS_ = 'enwiki;' + CDL
for rid, en, zh, s, e, x_en, x_zh in [
        ('R000334', 'Ashur-uballit I', '亚述-乌巴利特一世', -1363, -1328, 'c. 1363–1328; son of Eriba-Adad I; first to call himself "king of the land of Assyria"; letters to Akhenaten', '约前1363—前1328年；埃里巴-阿达德一世之子；首称“亚述之地之王”；致埃赫那吞之书信'),
        ('R000335', 'Enlil-nirari', '恩利尔-尼拉里', -1327, -1318, 'c. 1327–1318; son', '约前1327—前1318年；其子'),
        ('R000336', 'Arik-den-ili', '阿里克-丹-伊利', -1317, -1306, 'c. 1317–1306; son', '约前1317—前1306年；其子'),
        ('R000337', 'Adad-nirari I', '阿达德-尼拉里一世', -1305, -1274, 'c. 1305–1274; son of Arik-den-ili (his own inscriptions); conquered Hanigalbat', '约前1305—前1274年；阿里克-丹-伊利之子（据其铭文）；征服哈尼加尔巴特'),
        ('R000338', 'Shalmaneser I', '沙尔马那塞尔一世', -1273, -1244, 'c. 1273–1244; son', '约前1273—前1244年；其子'),
        ('R000339', 'Tukulti-Ninurta I', '图库尔蒂-尼努尔塔一世', -1243, -1207, 'c. 1243–1207; son; took Babylon; murdered', '约前1243—前1207年；其子；取巴比伦；遇弑'),
        ('R000340', 'Ashur-nadin-apli', '亚述-纳丁-阿普利', -1206, -1203, 'c. 1206–1203; son, usurped the throne from his father', '约前1206—前1203年；其子，篡其父之位'),
        ('R000341', 'Ashur-nirari III', '亚述-尼拉里三世', -1202, -1197, 'c. 1202–1197; son of Ashur-nadin-apli', '约前1202—前1197年；亚述-纳丁-阿普利之子'),
        ('R000342', 'Enlil-kudurri-usur', '恩利尔-库杜里-乌苏尔', -1196, -1192, 'c. 1196–1192; son of Tukulti-Ninurta I', '约前1196—前1192年；图库尔蒂-尼努尔塔一世之子'),
        ('R000343', 'Ninurta-apal-Ekur', '尼努尔塔-阿帕勒-埃库尔', -1191, -1179, 'c. 1191–1179 (13 years; the king lists also give 3); a distant cousin who usurped the throne', '约前1191—前1179年（13年；王表或作3年）；篡位之远房宗亲'),
        ('R000344', 'Ashur-dan I', '亚述-丹一世', -1178, -1133, 'c. 1178–1133 (46 years); son', '约前1178—前1133年（46年）；其子'),
        ('R000345', 'Ninurta-tukulti-Ashur', '尼努尔塔-图库尔蒂-亚述', -1132, -1132, 'c. 1132, ruled "briefly"; son', '约前1132年，“短暂”在位；其子'),
        ('R000346', 'Mutakkil-Nusku', '穆塔基勒-努斯库', -1132, -1132, 'c. 1132, ruled "briefly"; brother, usurped the throne', '约前1132年，“短暂”在位；其弟，篡位'),
        ('R000347', 'Ashur-resh-ishi I', '亚述-雷什-伊希一世', -1132, -1115, '1132–1115; son of Mutakkil-Nusku', '前1132—前1115年；穆塔基勒-努斯库之子'),
        ('R000348', 'Tiglath-Pileser I', '提格拉-帕拉萨尔一世', -1114, -1076, '1114–1076; son', '前1114—前1076年；其子'),
        ('R000349', 'Asharid-apal-Ekur', '阿沙里德-阿帕勒-埃库尔', -1075, -1074, '1075–1074; son', '前1075—前1074年；其子'),
        ('R000350', 'Ashur-bel-kala', '亚述-贝勒-卡拉', -1073, -1056, '1073–1056; son of Tiglath-Pileser I', '前1073—前1056年；提格拉-帕拉萨尔一世之子'),
        ('R000351', 'Eriba-Adad II', '埃里巴-阿达德二世', -1055, -1054, '1055–1054; son', '前1055—前1054年；其子'),
        ('R000352', 'Shamshi-Adad IV', '沙姆希-阿达德四世', -1053, -1050, '1053–1050; son of Tiglath-Pileser I, usurped the throne from his nephew', '前1053—前1050年；提格拉-帕拉萨尔一世之子，篡其侄之位'),
        ('R000353', 'Ashurnasirpal I', '亚述纳西尔帕一世', -1049, -1031, '1049–1031; son', '前1049—前1031年；其子'),
        ('R000354', 'Shalmaneser II', '沙尔马那塞尔二世', -1030, -1019, '1030–1019; son (CDLI 1031–1020)', '前1030—前1019年；其子（CDLI作前1031—前1020年）'),
        ('R000355', 'Ashur-nirari IV', '亚述-尼拉里四世', -1018, -1013, '1018–1013; son (CDLI 1019–1014)', '前1018—前1013年；其子（CDLI作前1019—前1014年）'),
        ('R000356', 'Ashur-rabi II', '亚述-拉比二世', -1012, -972, '1012–972; son of Ashurnasirpal I (CDLI 1013–973)', '前1012—前972年；亚述纳西尔帕一世之子（CDLI作前1013—前973年）'),
        ('R000357', 'Ashur-resh-ishi II', '亚述-雷什-伊希二世', -971, -967, '971–967; son', '前971—前967年；其子'),
        ('R000358', 'Tiglath-Pileser II', '提格拉-帕拉萨尔二世', -966, -935, '966–935; son', '前966—前935年；其子'),
        ('R000359', 'Ashur-dan II', '亚述-丹二世', -934, -912, '934–912; son; began the reconquest', '前934—前912年；其子；始收复失地')]:
    pre = s < -1132
    R(ASY, rid, en, zh, s, e, sp='circa' if pre else '', ep='circa' if pre else '', cert='probable', lst=LAS, x_en=x_en, x_zh=x_zh, src=AS_)
for rid, en, zh, s, e, x_en, x_zh, role in [
        ('R001119', 'Adad-nirari II', '阿达德-尼拉里二世', -911, -891, '911–891; son of Ashur-dan II; the eponym canon dates every year from here', '前911—前891年；亚述-丹二世之子；自此起名年官表逐年可考', 'monarch'),
        ('R001120', 'Tukulti-Ninurta II', '图库尔蒂-尼努尔塔二世', -890, -884, '890–884; son', '前890—前884年；其子', 'monarch'),
        ('R001121', 'Ashurnasirpal II', '亚述纳西尔帕二世', -884, -859, '884–859; son; moved the capital to Kalhu', '前884—前859年；其子；迁都卡尔胡', 'monarch'),
        ('R001122', 'Shalmaneser III', '沙尔马那塞尔三世', -859, -824, '859–824; son; Qarqar (853)', '前859—前824年；其子；卡尔卡尔（前853年）', 'monarch'),
        ('R001123', 'Shamshi-Adad V', '沙姆希-阿达德五世', -824, -811, '824–811; son; won the civil war against his brother Ashur-danin-pal', '前824—前811年；其子；于内战中胜其兄亚述-达宁-帕勒', 'monarch'),
        ('R001124', 'Adad-nirari III', '阿达德-尼拉里三世', -811, -783, '811–783; son; his mother Shammuramat influential early in the reign', '前811—前783年；其子；在位初其母沙穆拉马特有权势', 'monarch'),
        ('R001125', 'Shalmaneser IV', '沙尔马那塞尔四世', -783, -773, '783–773; son of Adad-nirari III', '前783—前773年；阿达德-尼拉里三世之子', 'monarch'),
        ('R001126', 'Ashur-dan III', '亚述-丹三世', -773, -755, '773–755; son of Adad-nirari III', '前773—前755年；阿达德-尼拉里三世之子', 'monarch'),
        ('R001127', 'Ashur-nirari V', '亚述-尼拉里五世', -755, -745, '755–745; son of Adad-nirari III; perhaps deposed by Tiglath-Pileser III', '前755—前745年；阿达德-尼拉里三世之子；或为提格拉-帕拉萨尔三世所废', 'monarch'),
        ('R001128', 'Tiglath-Pileser III', '提格拉-帕拉萨尔三世', -745, -727, '745–727; son of Adad-nirari III or Ashur-nirari V; king of Babylon (Pulu) from 729', '前745—前727年；阿达德-尼拉里三世或亚述-尼拉里五世之子；自前729年兼巴比伦王（普卢）', 'monarch'),
        ('R001129', 'Shalmaneser V', '沙尔马那塞尔五世', -727, -722, '727–722; son; deposed by Sargon II', '前727—前722年；其子；为萨尔贡二世所废', 'monarch'),
        ('R001130', 'Sargon II', '萨尔贡二世', -722, -705, '722–705; seized the throne in a palace coup, claimed to be a son of Tiglath-Pileser III; killed in Tabal', '前722—前705年；宫廷政变夺位，自称提格拉-帕拉萨尔三世之子；战死于塔巴勒', 'monarch'),
        ('R001131', 'Sennacherib', '辛那赫里布', -705, -681, '705–681; son; murdered by his son Arda-Mulissu', '前705—前681年；其子；为其子阿尔达-穆利苏所弑', 'monarch'),
        ('R001132', 'Esarhaddon', '以撒哈顿', -681, -669, '681–669; son; won a six-week civil war', '前681—前669年；其子；经六周内战即位', 'monarch'),
        ('R001133', 'Ashurbanipal', '亚述巴尼拔', -669, -631, '669–631; son; fate unclear', '前669—前631年；其子；结局不明', 'monarch'),
        ('R001134', 'Ashur-etil-ilani', '亚述-埃提勒-伊拉尼', -631, -627, '631–627; son', '前631—前627年；其子', 'monarch'),
        ('R001135', 'Sin-shar-ishkun', '辛-沙尔-伊什昆', -627, -612, '627–612; son of Ashurbanipal; died at the fall of Nineveh', '前627—前612年；亚述巴尼拔之子；死于尼尼微陷落', 'monarch'),
        ('R001136', 'Sin-shumu-lishir', '辛-舒穆-利希尔', -626, -626, '626 (three months); a eunuch general who rebelled against Sin-shar-ishkun and held northern Babylonia', '前626年（三个月）；反辛-沙尔-伊什昆之宦官将领，据巴比伦尼亚北部', 'rival_claimant'),
        ('R001137', 'Ashur-uballit II', '亚述-乌巴利特二世', -612, -609, '612–609; perhaps a son of Sin-shar-ishkun; ruled at Harran with the title of crown prince, uncrowned', '前612—前609年；或为辛-沙尔-伊什昆之子；以王储名号据哈兰，未加冕', 'monarch')]:
    R(ASY, rid, en, zh, s, e, role=role, sp='', ep='', cert='certain' if rid != 'R001137' else 'probable', lst=LAS, x_en=x_en, x_zh=x_zh, src=AS_)

# --- Neo-Babylonian Empire (legacy; enwiki "List of kings of Babylon", Dynasty X)
LNB = ('enwiki "List of kings of Babylon" (Dynasty X); CDLI wiki', '英文维基“巴比伦国王列表”（第十王朝）；CDLI维基')
for rid, en, zh, s, e, x_en, x_zh in [
        ('R001344', 'Nabopolassar', '那波帕拉萨尔', -626, -605, '22/23 November 626 – 15 August 605; a Babylonian rebel who defeated Sin-shar-ishkun', '前626年11月22/23日—前605年8月15日；击败辛-沙尔-伊什昆之巴比伦起事者'),
        ('R001345', 'Nebuchadnezzar II', '尼布甲尼撒二世', -605, -562, '605–562; son', '前605—前562年；其子'),
        ('R001346', 'Amel-Marduk', '阿梅勒-马尔杜克', -562, -560, '562–560; son; the biblical Evil-Merodach', '前562—前560年；其子；圣经之以未米罗达'),
        ('R001347', 'Neriglissar', '内里格利萨尔', -560, -556, '560–556; son-in-law of Nebuchadnezzar II, usurped the throne', '前560—前556年；尼布甲尼撒二世之婿，篡位'),
        ('R001348', 'Labashi-Marduk', '拉巴什-马尔杜克', -556, -556, '556 (about two months); son', '前556年（约两个月）；其子'),
        ('R001349', 'Nabonidus', '那波尼德', -556, -539, '556–539; usurped the throne; lived at Tayma c. 552–543', '前556—前539年；篡位；约前552—前543年居泰马')]:
    R(NBE, rid, en, zh, s, e, sp='', ep='', cert='certain', lst=LNB, x_en=x_en, x_zh=x_zh, src='enwiki;' + CDL)
R(NBE, None, 'Belshazzar', '伯沙撒', -553, -543, role='regent', cert='probable', lst=LNB, src='enwiki;' + CDL,
  x_en='c. 553–543; son of Nabonidus, entrusted with the kingship at Babylon while his father was at Tayma', x_zh='约前553—前543年；那波尼德之子，其父居泰马时受托掌巴比伦王权')

# --- Urartu (legacy; enwiki "List of kings of Urartu")
LUR = ('enwiki "List of kings of Urartu"', '英文维基“乌拉尔图国王列表”')
for rid, en, zh, s, e, cert, x_en, x_zh in [
        ('R001174', 'Arame', '阿拉姆', -858, -844, 'probable', '858–844; first in Shalmaneser III\'s annals', '前858—前844年；首见于沙尔马那塞尔三世年代记'),
        ('R001175', 'Lutipri', '卢提普里', -844, -834, 'disputed', '844–834 (?); unclear whether he was king of Urartu; father of Sarduri I', '前844—前834年（？）；是否为乌拉尔图王不明；萨尔杜里一世之父'),
        ('R001176', 'Sarduri I', '萨尔杜里一世', -834, -828, 'probable', '834–828; moved the capital to Tushpa; Ishtarduri in Assyrian sources', '前834—前828年；迁都图什帕；亚述文献称伊什塔尔杜里'),
        ('R001177', 'Ishpuini', '伊什普伊尼', -828, -810, 'probable', '828–810; son; conquered Musasir', '前828—前810年；其子；征服穆萨西尔'),
        ('R001178', 'Menua', '梅努阿', -810, -785, 'probable', '810–785; son; co-ruled with his father and with his son Inushpua', '前810—前785年；其子；先与其父、后与其子伊努什普阿共治'),
        ('R001179', 'Inushpua', '伊努什普阿', -788, -786, 'disputed', '788–786; son of Menua, co-ruler', '前788—前786年；梅努阿之子，共治者'),
        ('R001180', 'Argishti I', '阿尔吉什提一世', -785, -763, 'probable', '785–763 (the article "Urartu": 785–753); son of Menua; founded Erebuni', '前785—前763年（“乌拉尔图”条目作前785—前753年）；梅努阿之子；建埃里布尼'),
        ('R001181', 'Sarduri II', '萨尔杜里二世', -763, -735, 'probable', '763–735 (the article: 753–735); son', '前763—前735年（该条目作前753—前735年）；其子'),
        ('R001182', 'Rusa I', '鲁萨一世', -735, -714, 'probable', '735–714; son; defeated by Sargon II', '前735—前714年；其子；为萨尔贡二世所败'),
        ('R001183', 'Melartua', '梅拉尔图阿', -714, -714, 'disputed', '714; son, briefly king, killed by Urartian nobles', '前714年；其子，短暂为王，为乌拉尔图贵族所杀'),
        ('R001184', 'Argishti II', '阿尔吉什提二世', -714, -680, 'probable', '714–680 (the article: 714–685); son of Rusa I', '前714—前680年（该条目作前714—前685年）；鲁萨一世之子'),
        ('R001185', 'Rusa II', '鲁萨二世', -680, -639, 'probable', '680–639 (the article: 685–645); son', '前680—前639年（该条目作前685—前645年）；其子'),
        ('R001186', 'Sarduri III', '萨尔杜里三世', -639, -635, 'probable', '639–635; son; called Ashurbanipal "father"', '前639—前635年；其子；称亚述巴尼拔为“父”'),
        ('R001187', 'Erimena', '埃里梅纳', -635, -629, 'disputed', '635–629 (?); whether he reigned is uncertain', '前635—前629年（？）；是否在位不明'),
        ('R001188', 'Rusa III', '鲁萨三世', -629, -615, 'disputed', '629–615 (the article: 620–609); son of Erimena (Rusa Erimenahi)', '前629—前615年（该条目作前620—前609年）；埃里梅纳之子（鲁萨·埃里梅纳希）'),
        ('R001189', 'Sarduri IV', '萨尔杜里四世', -615, -595, 'disputed', '615–595; son of Rusa III', '前615—前595年；鲁萨三世之子'),
        ('R001190', 'Rusa IV', '鲁萨四世', -595, -585, 'disputed', '595–585 (the article: 609–590 or 585); Median and Scythian raids', '前595—前585年（该条目作前609—前590或前585年）；米底与斯基泰人侵扰')]:
    R(URA, rid, en, zh, s, e, cert=cert, lst=LUR, x_en=x_en, x_zh=x_zh, src='enwiki;' + WHU)

# --- Median Kingdom (legacy; enwiki "Median kingdom", Iranica chronologies)
LMD = ('enwiki "Median kingdom" (after Iranica)', '英文维基“米底王国”（依伊朗百科）')
if A4:
    DEL('R001293', 'Deioces is known only from Herodotus\' tradition, before the polity\'s start (S49 rule 3; S188 D4 a)')
    DEL('R001294', 'Phraortes is known only from Herodotus\' tradition, before the polity\'s start (S49 rule 3; S188 D4 a)')
else:
    R(MED, 'R001293', 'Deioces', '戴奥凯斯', -700, -678, cert='disputed', lst=LMD, src='enwiki;' + IDE, x_en='Diakonoff\'s 700–678 (Herodotus 700–647, Cameron 728–675); known only from Herodotus', x_zh='迪亚科诺夫作前700—前678年（希罗多德前700—前647年，卡梅伦前728—前675年）；仅见于希罗多德')
    R(MED, 'R001294', 'Phraortes', '弗拉欧尔特斯', -678, -625, cert='disputed', lst=LMD, src='enwiki;' + IDE, x_en='Diakonoff\'s 678–625 (Herodotus 647–625); perhaps the Kashtaritu of Esarhaddon\'s queries', x_zh='迪亚科诺夫作前678—前625年（希罗多德前647—前625年）；或即以撒哈顿卜辞之卡什塔里图')
R(MED, 'R001295', 'Cyaxares', '基亚克萨雷斯', -625, -585, cert='probable', lst=LMD, src='enwiki;' + ACX, alt_en='Umakishtar', alt_zh='乌马基什塔尔',
  x_en='625–585 in every chronology but Grantovski\'s (620–584); Umakishtar of the Babylonian Chronicle (615–585)', x_zh='除格兰托夫斯基（前620—前584年）外诸说皆作前625—前585年；《巴比伦编年史》之乌马基什塔尔（前615—前585年）')
R(MED, 'R001296', 'Astyages', '阿斯提阿格斯', -585, -550, ep='', cert='probable', lst=LMD, src='enwiki;' + ACX, alt_en='Ishtumegu', alt_zh='伊什图美古',
  x_en='585–550; son; Ishtumegu of the Nabonidus Chronicle, defeated by Cyrus II', x_zh='前585—前550年；其子；《那波尼德编年史》之伊什图美古，为居鲁士二世所败')
assert USED | DROP == LEGACY, LEGACY - USED - DROP

# --- Babylonia from the Second Dynasty of Isin to Dynasty E (enwiki "List of kings of Babylon", Dynasties IV–VIII and IX to 729; CDLI wiki)
LBB = ('enwiki "List of kings of Babylon"; CDLI wiki', '英文维基“巴比伦国王列表”；CDLI维基')
BS = 'enwiki;' + CDL
for en, zh, s, e, cert, x_en, x_zh in [
        ('Marduk-kabit-ahheshu', '马尔杜克-卡比特-阿赫舍舒', -1153, -1136, 'probable', 'c. 1153–1136 (CDLI 1154–1141); founder of the Second Dynasty of Isin', '约前1153—前1136年（CDLI作前1154—前1141年）；伊辛第二王朝开创者'),
        ('Itti-Marduk-balatu', '伊提-马尔杜克-巴拉图', -1135, -1128, 'probable', 'c. 1135–1128 (CDLI 1140–1133); son', '约前1135—前1128年（CDLI作前1140—前1133年）；其子'),
        ('Ninurta-nadin-shumi', '尼努尔塔-纳丁-舒米', -1127, -1122, 'probable', 'c. 1127–1122 (CDLI 1132–1127); perhaps a relative', '约前1127—前1122年（CDLI作前1132—前1127年）；或为其亲属'),
        ('Nebuchadnezzar I', '尼布甲尼撒一世', -1121, -1100, 'certain', 'c. 1121–1100 (CDLI 1126–1105); son; defeated Elam', '约前1121—前1100年（CDLI作前1126—前1105年）；其子；败埃兰'),
        ('Enlil-nadin-apli', '恩利尔-纳丁-阿普利', -1099, -1096, 'probable', 'c. 1099–1096; son', '约前1099—前1096年；其子'),
        ('Marduk-nadin-ahhe', '马尔杜克-纳丁-阿赫', -1095, -1078, 'probable', 'c. 1095–1078; son of Ninurta-nadin-shumi, usurped the throne', '约前1095—前1078年；尼努尔塔-纳丁-舒米之子，篡位'),
        ('Marduk-shapik-zeri', '马尔杜克-沙皮克-泽里', -1077, -1065, 'probable', 'c. 1077–1065; perhaps a son', '约前1077—前1065年；或为其子'),
        ('Adad-apla-iddina', '阿达德-阿普拉-伊丁纳', -1064, -1043, 'probable', 'c. 1064–1043; a usurper unrelated to the earlier kings', '约前1064—前1043年；与前王无亲之篡位者'),
        ('Marduk-ahhe-eriba', '马尔杜克-阿赫-埃里巴', -1042, -1042, 'probable', 'c. 1042', '约前1042年'),
        ('Marduk-zer-X', '马尔杜克-泽尔-X', -1041, -1030, 'disputed', 'c. 1041–1030; name broken', '约前1041—前1030年；名字残缺'),
        ('Nabu-shum-libur', '纳布-舒姆-利布尔', -1029, -1022, 'probable', 'c. 1029–1022; last of the dynasty', '约前1029—前1022年；王朝末王'),
        ('Simbar-shipak', '辛巴尔-希帕克', -1021, -1004, 'probable', 'c. 1021–1004; Second Sealand dynasty, probably of Kassite descent', '约前1021—前1004年；第二海国王朝，或为加喜特血统'),
        ('Ea-mukin-zeri', '埃阿-穆金-泽里', -1004, -1004, 'probable', 'c. 1004; usurper of the Bit-Hashmar clan', '约前1004年；比特-哈什马尔族之篡位者'),
        ('Kashshu-nadin-ahi', '卡舒-纳丁-阿希', -1003, -1001, 'probable', 'c. 1003–1001', '约前1003—前1001年'),
        ('Eulmash-shakin-shumi', '埃乌尔马什-沙金-舒米', -1000, -984, 'probable', 'c. 1000–984; Bazi dynasty', '约前1000—前984年；巴兹王朝'),
        ('Ninurta-kudurri-usur I', '尼努尔塔-库杜里-乌苏尔一世', -983, -981, 'probable', 'c. 983–981', '约前983—前981年'),
        ('Shirikti-shuqamuna', '希里克提-舒卡穆纳', -981, -981, 'probable', 'c. 981; brother; three months', '约前981年；其弟；三个月'),
        ('Mar-biti-apla-usur', '马尔-比提-阿普拉-乌苏尔', -980, -975, 'probable', 'c. 980–975; the Elamite dynasty, of Elamite ancestry', '约前980—前975年；埃兰王朝，埃兰血统'),
        ('Nabu-mukin-apli', '纳布-穆金-阿普利', -974, -939, 'probable', 'c. 974–939; first of Dynasty E', '约前974—前939年；E王朝首王'),
        ('Ninurta-kudurri-usur II', '尼努尔塔-库杜里-乌苏尔二世', -939, -939, 'probable', 'c. 939; son', '约前939年；其子'),
        ('Mar-biti-ahhe-iddina', '马尔-比提-阿赫-伊丁纳', -938, '', 'probable', 'from c. 938; son of Nabu-mukin-apli', '约前938年起；纳布-穆金-阿普利之子'),
        ('Shamash-mudammiq', '沙马什-穆达米克', '', -901, 'probable', 'to c. 901; defeated by Adad-nirari II', '至约前901年；为阿达德-尼拉里二世所败'),
        ('Nabu-shuma-ukin I', '纳布-舒马-乌金一世', -900, -887, 'probable', 'c. 900–887 (CDLI 899–888)', '约前900—前887年（CDLI作前899—前888年）'),
        ('Nabu-apla-iddina', '纳布-阿普拉-伊丁纳', -886, -853, 'certain', 'c. 886–853; son', '约前886—前853年；其子'),
        ('Marduk-zakir-shumi I', '马尔杜克-扎基尔-舒米一世', -852, -825, 'certain', 'c. 852–825; son; ally of Shalmaneser III', '约前852—前825年；其子；沙尔马那塞尔三世之盟友'),
        ('Marduk-balassu-iqbi', '马尔杜克-巴拉苏-伊克比', -824, -813, 'probable', 'c. 824–813; son; captured by Shamshi-Adad V', '约前824—前813年；其子；为沙姆希-阿达德五世所俘'),
        ('Baba-aha-iddina', '巴巴-阿哈-伊丁纳', -813, -812, 'probable', '813–812; captured by Shamshi-Adad V; at least four years without a king followed', '前813—前812年；为沙姆希-阿达德五世所俘；其后至少四年无王'),
        ('Marduk-apla-usur', '马尔杜克-阿普拉-乌苏尔', '', -769, 'disputed', 'to c. 769; a Chaldean chief; Ninurta-apla-X and Marduk-bel-zeri before him are undated', '至约前769年；迦勒底酋长；其前之尼努尔塔-阿普拉-X与马尔杜克-贝勒-泽里无年代'),
        ('Eriba-Marduk', '埃里巴-马尔杜克', -769, -760, 'probable', 'c. 769–760; chief of Bit-Yakin', '约前769—前760年；比特-亚金酋长'),
        ('Nabu-shuma-ishkun', '纳布-舒马-伊什昆', -760, -748, 'probable', 'c. 760–748; chief of Bit-Dakkuri', '约前760—前748年；比特-达库里酋长'),
        ('Nabonassar', '那波那萨尔', -748, -734, 'certain', '748–734 (CDLI 747–734); the era of Nabonassar', '前748—前734年（CDLI作前747—前734年）；那波那萨尔纪元'),
        ('Nabu-nadin-zeri', '纳布-纳丁-泽里', -734, -732, 'certain', '734–732; son; killed in a revolt', '前734—前732年；其子；死于叛乱'),
        ('Nabu-shuma-ukin II', '纳布-舒马-乌金二世', -732, -732, 'probable', '732 (about a month); leader of the revolt', '前732年（约一个月）；叛乱首领'),
        ('Nabu-mukin-zeri', '纳布-穆金-泽里', -732, -729, 'certain', '732–729 (CDLI 731–729); chief of Bit-Amukani, usurped the throne; Shapiya taken by Tiglath-Pileser III', '前732—前729年（CDLI作前731—前729年）；比特-阿穆卡尼酋长，篡位；沙皮亚为提格拉-帕拉萨尔三世所取')]:
    exact = s != '' and s > -749 or (s == '' and e > -749)
    R(BAB, None, en, zh, s, e, sp='' if exact else 'circa', ep='' if exact else 'circa', cert=cert, lst=LBB, x_en=x_en, x_zh=x_zh, src=BS)
MBP = MBD if A1 else BAB
RBP = RBL if A1 else BAB
R(MBP, None, 'Marduk-apla-iddina II', '马尔杜克-阿普拉-伊丁纳二世', -722, -710, sp='', ep='', cert='certain', lst=LBB, src=BS, alt_en='Merodach-baladan', alt_zh='米罗达巴拉但',
  x_en='722–710 (CDLI 721–710); chief of Bit-Yakin, "dynasty of the Sealand" in King List A; his second reign of nine months (703) not entered (shorter than the polity\'s one-year rule)', x_zh='前722—前710年（CDLI作前721—前710年）；比特-亚金酋长，王表A称“海国王朝”；前703年九个月之复位未录')
R(RBP, None, 'Nergal-ushezib', '内尔伽尔-乌舍兹布', -694, -693, sp='', ep='', cert='certain', lst=LBB, src=BS, x_en='694–693; a Babylonian of the Gahal family placed on the throne by the Elamites; captured near Nippur (September 693)', x_zh='前694—前693年；埃兰人所立之巴比伦加哈勒家族之人；于尼普尔附近被擒（前693年9月）')
R(RBP, None, 'Mushezib-Marduk', '穆舍兹布-马尔杜克', -693, -689, sp='', ep='', cert='certain', lst=LBB, src=BS, x_en='693–689 (CDLI 692–689); chief of Bit-Dakkuri; fell at Sennacherib\'s sack of Babylon', x_zh='前693—前689年（CDLI作前692—前689年）；比特-达库里酋长；死于辛那赫里布毁巴比伦')
if A2:
    R(SSU, None, 'Shamash-shum-ukin', '沙马什-舒姆-乌金', -652, -648, sp='', ep='', cert='certain', lst=LBB, src=BS, alt_en='Šamaš-šuma-ukin', alt_zh='沙马什·舒姆·乌金',
      x_en='king of Babylon 668–648 as Ashurbanipal\'s vassal; entered from his revolt (652); died in the fall of Babylon', x_zh='前668—前648年以亚述巴尼拔附庸身份为巴比伦王；自其起兵（前652年）起录；死于巴比伦陷落')

# --- Neo-Elamite kingdom (enwiki "List of rulers of Elam": the First Neo-Elamite and Hubanid dynasties)
LEM = ('enwiki "List of rulers of Elam"', '英文维基“埃兰统治者列表”')
ES = 'enwiki;' + WHE
for en, zh, s, e, cert, x_en, x_zh in [
        ('Humban-tahra', '洪班-塔赫拉', -760, -743, 'disputed', 'c. 760–743; the first Neo-Elamite king named, in Babylonian sources', '约前760—前743年；首位见名之新埃兰王，见于巴比伦文献'),
        ('Humban-nikash I', '洪班-尼卡什一世', -743, -717, 'probable', '743–717; son; ally of Marduk-apla-iddina II', '前743—前717年；其子；马尔杜克-阿普拉-伊丁纳二世之盟友'),
        ('Shutruk-Nahhunte II', '舒特鲁克-纳洪特二世', -717, -699, 'probable', '717–699; son of a daughter of Humban-tahra', '前717—前699年；洪班-塔赫拉之外孙'),
        ('Hallutash-Inshushinak I', '哈卢塔什-因舒希纳克一世', -699, -693, 'probable', '699–693; brother', '前699—前693年；其弟'),
        ('Kutur-Nahhunte', '库图尔-纳洪特', -693, -692, 'probable', '693–692; son; taken prisoner in a rebellion and killed', '前693—前692年；其子；于叛乱中被俘遇害'),
        ('Humban-menanu', '洪班-美纳努', -692, -688, 'probable', '692–688; son of Hallutash-Inshushinak I; commanded at Halule (691)', '前692—前688年；哈卢塔什-因舒希纳克一世之子；统军于哈卢勒（前691年）'),
        ('Humban-haltash I', '洪班-哈尔塔什一世', -688, -681, 'probable', '688–681; founder of the Hubanid line', '前688—前681年；胡班王系开创者'),
        ('Humban-haltash II', '洪班-哈尔塔什二世', -681, -674, 'probable', '681–c. 674; son', '前681—约前674年；其子'),
        ('Urtak', '乌尔塔克', -674, -664, 'probable', 'c. 674–664; son of Humban-haltash I; invaded Babylonia', '约前674—前664年；洪班-哈尔塔什一世之子；侵巴比伦尼亚'),
        ('Teumman', '特乌曼', -664, -653, 'probable', '664–653; killed at the Ulai', '前664—前653年；战死于乌莱河'),
        ('Ummanigash', '乌马尼加什', -653, -652, 'probable', '653–652 at Madaktu; son of Urtak, set up by Ashurbanipal (a prince of the house: investiture)', '前653—前652年，在马达克图；乌尔塔克之子，亚述巴尼拔所立（本家王子：属册封）'),
        ('Tammaritu I', '塔马里图一世', -653, -652, 'disputed', '653–652 at Hidalu; son of Urtak, co-ruler set up by Ashurbanipal', '前653—前652年，在希达卢；乌尔塔克之子，亚述巴尼拔所立之共治者'),
        ('Tammaritu II', '塔马里图二世', -652, -649, 'probable', '652–649 (first reign); grandson of Urtak; joined Shamash-shum-ukin\'s revolt', '前652—前649年（第一次在位）；乌尔塔克之孙；加入沙马什-舒姆-乌金之叛'),
        ('Indabibi', '因达比比', -649, -648, 'probable', '649–648; a general who overthrew Tammaritu II; deposed', '前649—前648年；推翻塔马里图二世之将领；被废'),
        ('Humban-haltash III', '洪班-哈尔塔什三世', -648, -647, 'probable', '648–647 (first reign); fled into the mountains', '前648—前647年（第一次在位）；逃入山中'),
        ('Tammaritu II', '塔马里图二世', -647, -647, 'disputed', '647 (second reign); restored at Susa by Ashurbanipal and soon deposed', '前647年（第二次在位）；亚述巴尼拔于苏萨复立之，旋被废'),
        ('Pa\'e', '帕埃', -647, -646, 'disputed', '647–646; seized power', '前647—前646年；夺权'),
        ('Humban-haltash III', '洪班-哈尔塔什三世', -646, -645, 'probable', '646–645 (second reign); defeated by Ashurbanipal, later captured', '前646—前645年（第二次在位）；为亚述巴尼拔所败，后被擒')]:
    R(NEL, None, en, zh, s, e, sp='circa' if s < -743 else '', ep='circa' if e > -646 or s < -743 else '', cert=cert, lst=LEM, x_en=x_en, x_zh=x_zh, src=ES)
if A3:
    for en, zh, s, e, cert, x_en, x_zh in [
            ('Shutur-Nahhunte', '舒图尔-纳洪特', -635, -610, 'disputed', 'c. 635–610; son of Indada (whose royal status is speculative); dealings with Nabopolassar', '约前635—前610年；因达达（其王位身份存疑）之子；与那波帕拉萨尔往来'),
            ('Hallutash-Inshushinak II', '哈卢塔什-因舒希纳克二世', -595, -580, 'disputed', 'c. 598/593–583/578; in Babylonian records', '约前598/593—前583/578年；见于巴比伦记载'),
            ('Tepti-Humban-Inshushinak II', '特普提-洪班-因舒希纳克二世', -550, -539, 'disputed', 'c. 550–530; son of Shilhak-Inshushinak II; possibly a vassal of Cyrus II from 539', '约前550—前530年；希尔哈克-因舒希纳克二世之子；自前539年起或为居鲁士二世之附庸')]:
        R(LEL, None, en, zh, s, e, cert=cert, lst=LEM, x_en=x_en, x_zh=x_zh, src=ES)
    for en, zh, y, x_en, x_zh in [
            ('Humban-kitin', '洪班-基廷', -605, 'late 7th or early 6th century; son of Shutur-Nahhunte', '7世纪末或6世纪初；舒图尔-纳洪特之子'),
            ('Humban-Shuturuk', '洪班-舒图鲁克', -590, 'early 6th century; "son of Shati-hupiti"', '6世纪初；“沙提-胡皮提之子”'),
            ('Ummanunu', '乌马努努', -575, 'first half of the 6th century; in the archives of Susa', '6世纪前半期；见于苏萨档案'),
            ('Shilhak-Inshushinak II', '希尔哈克-因舒希纳克二世', -565, 'first half of the 6th century; a royal inscription', '6世纪前半期；一篇王室铭文'),
            ('Atta-hamiti-Inshushinak I', '阿塔-哈米提-因舒希纳克一世', -560, 'first half of the 6th century; "son of Hutran-Tepti", king of Anshan and Susa, campaigns', '6世纪前半期；“胡特兰-特普提之子”，安善与苏萨之王，有征战')]:
        FL(LEL, en, zh, y, x_en, x_zh, lst=LEM, src=ES)

# --- Mannaea (enwiki "Mannaea"; Iranica "Mannea"; Oracc "Mannea")
LMN = ('enwiki "Mannaea"; Iranica "Mannea"', '英文维基“曼奈”；伊朗百科“曼奈”')
MS_ = 'enwiki;' + IMA + ';' + OMA
FL(MAN, 'Udaki', '乌达基', -828, 'its earliest recorded ruler, in Shalmaneser III\'s 30th year', '最早见载之统治者，见于沙尔马那塞尔三世第30年', lst=LMN, src=MS_, cert='probable', alt_en='Ualki', alt_zh='瓦尔基')
R(MAN, None, 'Iranzu', '伊兰祖', -740, -719, cert='probable', lst=LMN, src=MS_, x_en='c. 740–719; vassal of Tiglath-Pileser III (744) and still king in 719 (Oracc); the height of the kingdom (enwiki c. 725–720)', x_zh='约前740—前719年；提格拉-帕拉萨尔三世之附庸（前744年），前719年仍为王（Oracc）；王国鼎盛（英文维基作约前725—前720年）')
R(MAN, None, 'Aza', '阿扎', -719, -716, sp='', ep='', cert='probable', lst=LMN, src=MS_, x_en='719–716 (Iranica); son of Iranzu; overthrown and killed', x_zh='前719—前716年（伊朗百科）；伊兰祖之子；被推翻杀害')
FL(MAN, 'Ullusunu', '乌卢苏努', -716, 'from 716; brother of Aza, raised with Urartian help and confirmed by Sargon II', '自前716年；阿扎之弟，借乌拉尔图之助即位，萨尔贡二世认可之', lst=LMN, src=MS_, cert='probable')
R(MAN, None, 'Ahsheri', '阿赫舍里', '', -659, cert='probable', lst=LMN, src=MS_, x_en='attested from Esarhaddon\'s reign (c. 676) to his death in a revolt after Ashurbanipal\'s victory (c. 659)', x_zh='自以撒哈顿时（约前676年）见载，至亚述巴尼拔得胜后死于叛乱（约前659年）')
FL(MAN, 'Ualli', '瓦利', -659, 'son of Ahsheri; Assyria\'s ally against the Medes', '阿赫舍里之子；亚述之盟友，抗米底', lst=LMN, src=MS_, cert='probable')

# --- Ellipi (enwiki "Ellipi"; History Files; CDLI wiki)
LEP = ('enwiki "Ellipi"; History Files', '英文维基“埃利皮”；History Files')
EPS = 'enwiki;' + HEL + ';' + CSN
R(ELP, None, 'Dalta', '达尔塔', -715, -707, cert='probable', lst=LEP, src=EPS, alt_en='Talta', alt_zh='塔尔塔', x_en='tributary of Sargon II from c. 715, earlier his enemy; died 707', x_zh='约前715年起向萨尔贡二世纳贡，此前为其敌；前707年卒')
R(ELP, None, 'Ishpabara', '伊什帕巴拉', -707, -702, sp='', ep='', cert='probable', lst=LEP, src=EPS, alt_en='Ispabara', alt_zh='伊斯帕巴拉', x_en='707–702; nephew of Dalta, won the succession war with Assyrian troops; fled from Sennacherib', x_zh='前707—前702年；达尔塔之侄，得亚述兵胜于争位之战；避西拿基立而逃')
R(ELP, None, 'Nibe', '尼贝', -707, -707, role='rival_claimant', sp='', ep='', cert='probable', lst=LEP, src=EPS, x_en='707; nephew of Dalta, claimant backed by Shutruk-Nahhunte II of Elam; defeated', x_zh='前707年；达尔塔之侄，得埃兰之舒特鲁克-纳洪特二世支持之争位者；兵败')

# --- the Teispid kings of Anshan (enwiki "Teispids", "Teispes", "Cyrus I", "Cambyses I"; Iranica "Cyrus i")
LAN = ('enwiki "Teispids" and the kings\' articles; Iranica "Cyrus i"', '英文维基“泰斯皮斯王朝”及诸王条目；伊朗百科“居鲁士一世”')
AN_ = 'enwiki;' + ICY
FL(ACHK, 'Teispes', '泰斯皮斯', -635, 'king of Anshan; accession c. 635 in Briant (enwiki "Teispes" gives 675–640); son of Achaemenes in Darius\' genealogy', '安善王；布里昂定其即位约在前635年（英文维基“泰斯皮斯”作前675—前640年）；大流士所列谱系称其为阿契美尼斯之子', lst=LAN, src=AN_)
R(ACHK, None, 'Cyrus I', '居鲁士一世', -600, -580, cert='disputed', lst=LAN, src=AN_, x_en='c. 600–580 (others c. 652–600, if he is Kurash of Parsumash); son', x_zh='约前600—前580年（或作约前652—前600年，若其即帕尔苏马什之库拉什）；其子')
R(ACHK, None, 'Cambyses I', '冈比西斯一世', -580, -559, ep='', cert='probable', lst=LAN, src=AN_, x_en='c. 580–559; son; married Mandane, daughter of Astyages', x_zh='约前580—前559年；其子；娶阿斯提阿格斯之女曼达尼')
R(ACHK, None, 'Cyrus II', '居鲁士二世', -559, -550, sp='', ep='', cert='certain', lst=LAN, src=AN_, alt_en='Cyrus the Great', alt_zh='居鲁士大帝', x_en='559–550 as king of Anshan; from 550 king of the Medes and Persians (the shahanshah row)', x_zh='前559—前550年为安善王；自前550年为米底与波斯之王（见沙汉沙一行）')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows (and the B2 rows of Assyria) replaced by dated rows over each whole polity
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
ABS, AKL, MES = 'gov.mon.absolute', 'lang.akkadian', 'rel.mesopotamia_polytheism'
def std(pid, seat, gov_n, rel, rel_n, lang, lang_n, eth, eth_n=('', ''), eth_cert='probable', cap_n=('', ''), gov=ABS, cap_cert='probable', src=W):
    s, e = whole(pid)
    att_rng(pid, 'government_type', gov, '', s, e, 'true', *gov_n, src=src)
    if seat:
        att_rng(pid, 'capital', seat, 'seat', s, e, 'true', *cap_n, cert=cap_cert, src=src)
    att_rng(pid, 'religion', rel, 'official', s, e, 'true', *rel_n, src=src)
    att_rng(pid, 'language', lang, 'official', s, e, 'true', *lang_n, src=src)
    if eth:
        att_rng(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', *eth_n, cert=eth_cert, src=src)
# Assyria (whole span c. 1735–609)
std(ASY, '', ('Hereditary kingship of the Adaside house: the "steward of Ashur" (iššiak Aššur) and, from Ashur-uballit I, "king of the land of Assyria", with eponym officials, governors and from Tiglath-Pileser III a provincial empire', '阿达西王族之世袭王权：“阿舒尔之代理人”（iššiak Aššur），自亚述-乌巴利特一世起称“亚述之地之王”，设名年官与总督，自提格拉-帕拉萨尔三世起为行省帝国'),
    MES, ('The cult of the god Ashur at Assur with the Mesopotamian pantheon', '亚述城之阿舒尔神崇拜及美索不达米亚诸神'), AKL, ('Akkadian (the Assyrian dialect); Aramaic spread as the common language of the empire from the 8th century', '阿卡德语（亚述方言）；8世纪起阿拉姆语成为帝国通用语'),
    'eth.assyrian', src='enwiki;' + CDL)
att_rng(ASY, 'language', 'lang.old_aramaic', 'official', -745, -609, 'false', 'Aramaic, written beside Akkadian by royal scribes from Tiglath-Pileser III', '自提格拉-帕拉萨尔三世起王室书吏与阿卡德语并用阿拉姆语', src=W)
att_rng(ASY, 'capital', 'place.assur', 'seat', -1735, -879, 'true', 'Assur, the city of the god Ashur, seat of the kings until Ashurnasirpal II', '阿舒尔神之城亚述城，至亚述纳西尔帕二世为王居', src=W)
att_rng(ASY, 'capital', 'place.assur', 'secondary', -879, -614, 'false', 'Assur, still the religious capital and royal burial place after the move to Kalhu', '迁都卡尔胡后亚述城仍为宗教中心与王陵所在', src=W)
att_rng(ASY, 'capital', 'place.kar_tukulti_ninurta', 'seat', -1233, -1207, 'false', 'Kar-Tukulti-Ninurta, Tukulti-Ninurta I\'s new royal city', '卡尔-图库尔蒂-尼努尔塔，图库尔蒂-尼努尔塔一世之新王城', cert='disputed', src=W)
att_rng(ASY, 'capital', 'place.kalhu', 'seat', -879, -706, 'false', 'Kalhu (Nimrud), from Ashurnasirpal II\'s inauguration of his palace', '卡尔胡（尼姆鲁德），自亚述纳西尔帕二世宫殿落成', src=W)
att_rng(ASY, 'capital', 'place.dur_sharrukin', 'seat', -706, -705, 'false', 'Dur-Sharrukin, Sargon II\'s new city, abandoned at his death', '杜尔-沙鲁金，萨尔贡二世之新城，其卒后废弃', src=W)
att_rng(ASY, 'capital', 'place.nineveh', 'seat', -705, -612, 'false', 'Nineveh, from Sennacherib to its fall', '尼尼微，自辛那赫里布至其陷落', src=W)
att_rng(ASY, 'capital', 'place.harran', 'seat', -612, -609, 'false', 'Harran, Ashur-uballit II\'s seat', '哈兰，亚述-乌巴利特二世之驻地', src=W)
att_rng(ASY, 'ethnic_group', 'eth.aramean', 'major', -1000, -609, 'false', 'Aramaeans settled across Upper Mesopotamia and deported throughout the empire', '阿拉姆人遍居上美索不达米亚，并被迁徙至帝国各地', cert='disputed', src=W)
# Neo-Babylonian Empire
std(NBE, 'place.babylon', ('Hereditary kingship of Babylon with provincial governors; the king took Marduk\'s hand at the New Year festival', '巴比伦之世袭王权，设诸省总督；国王于新年庆典执马尔杜克之手'), MES, ('Marduk of Babylon and the Babylonian pantheon; Nabonidus favoured Sin of Harran', '巴比伦之马尔杜克与巴比伦诸神；那波尼德尊哈兰之辛'),
    AKL, ('Akkadian (Babylonian) for royal inscriptions and records', '王室铭文与档案用阿卡德语（巴比伦方言）'), 'eth.chaldean', ('A Chaldean dynasty in Greek and biblical usage; Nabopolassar\'s origin is debated', '希腊与圣经用法称迦勒底王朝；那波帕拉萨尔之出身有争议'), 'disputed', src='enwiki;' + CDL)
att_rng(NBE, 'language', 'lang.old_aramaic', 'official', -626, -539, 'false', 'Aramaic, the everyday language of the empire', '阿拉姆语，帝国之日常语言')
# Urartu
std(URA, 'place.tushpa', ('Hereditary kingship with provincial governors and royal fortress cities', '世袭王权，设诸省总督与王家要塞城'), 'rel.urartu_polytheism', ('Haldi, Teisheba and Shivini; the temple of Haldi at Musasir', '哈尔迪、泰舍巴与希维尼；穆萨西尔之哈尔迪神庙'),
    'lang.urartian', ('Urartian, written in cuneiform in the royal inscriptions', '乌拉尔图语，王室铭文以楔形文字书写'), 'eth.urartean', src='enwiki;' + WHU,
    cap_n=('Tushpa (Van) from Sarduri I; Arame\'s capitals were Sugunia and Arzashkun', '自萨尔杜里一世起都图什帕（凡城）；阿拉姆之都为苏古尼亚与阿尔扎什昆'))
att_rng(URA, 'language', AKL, 'official', -834, -828, 'false', 'Akkadian in Sarduri I\'s inscriptions', '萨尔杜里一世之铭文用阿卡德语')
# Median Kingdom
std(MED, 'place.ecbatana', ('Kingship over the Median tribes and their chiefs; whether there were state institutions is disputed', '统领米底诸部及其首领之王权；是否有国家制度有争议'), 'rel.ancient_iranian_polytheism', ('Old Iranian religion with the Magi as a Median tribe of priests', '古伊朗宗教，麻葛为米底之祭司部落'),
    'lang.median', ('Median, an Old Iranian language known only from loanwords', '米底语，仅从借词可知之古伊朗语'), 'eth.medes', gov='gov.mon', src='enwiki;' + IDE)
# Babylonia (adds)
CHN = ('Chaldean kings from Bit-Yakin and Bit-Dakkuri', '出自比特-亚金与比特-达库里之迦勒底诸王')
std(BAB, 'place.babylon', ('Hereditary kingship of Babylon, passing between houses (Isin II, Sealand II, Bazi, Elamite, Dynasty E)', '巴比伦之世袭王权，于诸家之间更替（伊辛第二王朝、第二海国、巴兹、埃兰、E王朝）'), MES, ('Marduk of Babylon and the Babylonian pantheon', '巴比伦之马尔杜克与巴比伦诸神'),
    AKL, ('Akkadian (Babylonian)', '阿卡德语（巴比伦方言）'), 'eth.akkadian', ('Babylonians; kings of Kassite, Elamite and Chaldean descent at times', '巴比伦人；有时为加喜特、埃兰与迦勒底血统之王'), src='enwiki;' + CDL)
att_rng(BAB, 'capital', 'place.isin', 'secondary', -1153, -1100, 'false', 'Isin, the home city of the Second Dynasty of Isin', '伊辛，伊辛第二王朝之故城', cert='disputed')
att_rng(BAB, 'ethnic_group', 'eth.chaldean', 'ruling', -769, -748, 'false', *CHN)
att_rng(BAB, 'ethnic_group', 'eth.chaldean', 'ruling', -732, -729, 'false', 'Nabu-mukin-zeri of Bit-Amukani', '比特-阿穆卡尼之纳布-穆金-泽里')
if not A1:
    att_rng(BAB, 'ethnic_group', 'eth.chaldean', 'ruling', -722, -710, 'false', 'Marduk-apla-iddina II of Bit-Yakin', '比特-亚金之马尔杜克-阿普拉-伊丁纳二世')
    att_rng(BAB, 'ethnic_group', 'eth.chaldean', 'ruling', -693, -689, 'false', 'Mushezib-Marduk of Bit-Dakkuri', '比特-达库里之穆舍兹布-马尔杜克')
else:
    std(MBD, 'place.babylon', ('Kingship of Babylon held by the chief of Bit-Yakin', '比特-亚金酋长所据之巴比伦王位'), MES, ('Marduk of Babylon; the temples of Uruk rebuilt', '巴比伦之马尔杜克；重修乌鲁克神庙'), AKL, ('Akkadian (Babylonian)', '阿卡德语（巴比伦方言）'), 'eth.chaldean', src='enwiki;' + CDL)
    std(RBL, 'place.babylon', ('Kingship of Babylon held by rebel kings chosen with Elamite backing', '得埃兰支持之起事诸王所据之巴比伦王位'), MES, ('Marduk of Babylon', '巴比伦之马尔杜克'), AKL, ('Akkadian (Babylonian)', '阿卡德语（巴比伦方言）'), 'eth.akkadian', src='enwiki;' + CDL)
    att_rng(RBL, 'ethnic_group', 'eth.chaldean', 'ruling', -693, -689, 'false', 'Mushezib-Marduk of Bit-Dakkuri', '比特-达库里之穆舍兹布-马尔杜克')
if A2:
    std(SSU, 'place.babylon', ('Kingship of Babylon held by an Assyrian prince in revolt against his brother', '反其弟之亚述王子所据之巴比伦王位'), MES, ('Marduk of Babylon; the king took part in the New Year festival', '巴比伦之马尔杜克；国王参与新年庆典'), AKL, ('Akkadian (Babylonian)', '阿卡德语（巴比伦方言）'),
        'eth.assyrian', ('An Assyrian prince of the Sargonid house', '萨尔贡王族之亚述王子'), src='enwiki;' + CDL)
# Elam
ELG = ('Hereditary kingship of the "king of Anshan and Susa", passing between related lines', '“安善与苏萨之王”之世袭王权，于相关诸系之间更替')
std(NEL, 'place.susa', ELG, 'rel.elamite_religion', ('Inshushinak of Susa, Humban and the Elamite pantheon', '苏萨之因舒希纳克、洪班与埃兰诸神'), 'lang.elamite', ('Neo-Elamite, written in cuneiform', '新埃兰语，以楔形文字书写'), 'eth.elamite', src='enwiki;' + WHE)
att_rng(NEL, 'capital', 'place.madaktu', 'secondary', -700, -647, 'false', 'Madaktu, royal residence in the hills in the Assyrian wars', '马达克图，亚述战争中之山地王居', cert='disputed')
if A3:
    std(LEL, 'place.susa', ('Kingship at Susa; Atta-hamiti-Inshushinak I revived the title "king of Anshan and Susa"', '苏萨之王权；阿塔-哈米提-因舒希纳克一世恢复“安善与苏萨之王”之号'), 'rel.elamite_religion', ('Inshushinak of Susa and the Elamite gods returned by Nabopolassar', '苏萨之因舒希纳克与那波帕拉萨尔归还之埃兰诸神'),
        'lang.elamite', ('Neo-Elamite (the Acropole archive of Susa)', '新埃兰语（苏萨卫城档案）'), 'eth.elamite', gov='gov.mon', src='enwiki;' + WHE)
# Mannaea, Ellipi, Anshan
std(MAN, 'place.izirtu', ('Kingship with an aristocracy that limited the king and provincial governors (Zikirtu, Uishdish)', '王权受贵族约束，设诸省总督（兹基尔图、乌伊什迪什）'), 'rel.ancient_near_eastern', ('Haldi and Hadad named on the Qalaichi stele; no closer term in the vocabulary', '卡莱奇碑铭载哈尔迪与哈达德；词表无更切之项'),
    'lang.mannaean', ('Unidentified; an Aramaic stele at Qalaichi', '未识别；卡莱奇有阿拉姆语碑'), 'eth.mannaean', gov='gov.mon', cap_cert='disputed', src='enwiki;' + IMA,
    cap_n=('Izirtu (Zirta), probably Qalaichi near Bukan', '伊兹尔图（兹尔塔），或为布坎附近之卡莱奇'))
std(ELP, 'place.marubishti', ('Hereditary kingship of an Iranian dynasty', '伊朗系王朝之世袭王权'), 'rel.elamite_religion', ('Probably Elamite cults (the people were close relatives of the Elamites)', '或为埃兰诸神（其民与埃兰人相近）'),
    'lang.elamite', ('Probably Elamite; the royal names are Iranian', '或为埃兰语；王名为伊朗语'), 'eth.elamite', ('An Elamite population under an Iranicized dynasty', '伊朗化王朝治下之埃兰系居民'), 'disputed', gov='gov.mon', cap_cert='disputed', src='enwiki;' + HEL)
if not A5:
    std(ANS, 'place.anshan', ('Hereditary kingship of the Teispids, "great king, king of Anshan"', '泰斯皮斯王族之世袭王权，“大王，安善王”'), 'rel.ancient_iranian_polytheism', ('Old Iranian religion', '古伊朗宗教'),
        'lang.old_persian', ('Old Persian; Elamite used for records', '古波斯语；档案用埃兰语'), 'eth.persian', gov='gov.mon', src='enwiki;' + ICY)
    att_rng(ANS, 'language', 'lang.elamite', 'official', -635, -550, 'false', 'Elamite, the written language of Anshan', '埃兰语，安善之书面语言')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
EPOP = ('Population: estimate (order of magnitude; no published figure was found; every credible value gives Population D).',
        '人口：估计（数量级；未见已发表数字；一切可信数值所得人口等级均为D）。')
EPC = ('Population: estimate (order of magnitude for the empire with its provinces; published guesses for the Neo-Assyrian and Neo-Babylonian empires run to several million, Population C).',
       '人口：估计（含诸省之帝国之数量级；新亚述与新巴比伦帝国之已发表推测达数百万，人口等级C）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    pe = EPC if p >= 3 else EPOP
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + pe[0], azh + pe[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs} BCE, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”前{yrs.replace("–", "—前")}年多边形，{a:g}千平方公里。' + azh)
NA = 'Neo-Assyrian Empire'
MEAS = {
    ASY: [E(65, -1340, 0.5, 'Assur, Nineveh and Arbela with the lands won from Mitanni east of the Tigris.', '亚述城、尼尼微与阿尔贝拉，及自米坦尼所得底格里斯河以东之地。'),
          G(445.8, -1230, 1.2, 'Assyria', '1240–1221', 'With Hanigalbat to the Euphrates; Babylon is drawn separately.', '含至幼发拉底河之哈尼加尔巴特；巴比伦另绘。'),
          G(467.3, -1175, 1.0, 'Assyria', '1200–1151', 'The polygon keeps the 13th-century frontiers; the kingdom lost ground in this phase.', '多边形沿用13世纪疆界；本阶段王国有所退缩。', 'disputed'),
          G(515.1, -1090, 1.1, 'Assyria', '1100–1001', 'Drawn to the Euphrates and beyond; Tiglath-Pileser I\'s campaigns reached the Mediterranean.', '绘至幼发拉底河以西；提格拉-帕拉萨尔一世之远征达地中海。', 'disputed'),
          G(25.5, -980, 0.4, 'Assyria', '1000–901', 'The heartland round Assur and Nineveh.', '亚述城与尼尼微周围之本土。'),
          G(250.5, -870, 1.5, NA, '900–801'),
          G(250.5, -840, 1.8, NA, '900–801', 'The same snapshot as the previous phase.', '与上一阶段同一快照。'),
          G(482.0, -780, 2.0, NA, '800–751'),
          G(479.8, -720, 3.5, NA, '750–701', 'With the provinces of the Levant; Babylonia under the Assyrian king from 729.', '含黎凡特诸省；自前729年巴比伦尼亚归亚述王统治。'),
          G(920.3, -690, 5.0, NA, '700–676'),
          G(1400.7, -660, 7.0, NA, '675–616', 'Egypt (671–c. 656) is drawn separately as "Assyrian Egypt".', '埃及（前671—约前656年）另绘为“Assyrian Egypt”。'),
          G(555.8, -612, 2.5, NA, '615–601', 'Drawn after the loss of Babylonia; Assur and Nineveh fell within the phase.', '绘于失巴比伦尼亚之后；本阶段内亚述城与尼尼微陷落。', 'disputed')],
    NBE: [G(152.4, -610, 2.0, 'Babylonia', '615–601', 'Babylonia before the Assyrian lands were divided.', '亚述之地瓜分前之巴比伦尼亚。'),
          G(703.4, -590, 3.5, 'Neo-Babylonian Empire', '600–551'),
          G(569.7, -545, 3.4, 'Neo-Babylonian Empire', '550–541')],
    URA: [E(40, -850, 0.35, 'the Nairi lands round Lake Van under Arame.', '阿拉姆治下凡湖周围之奈里诸地。'),
          G(53.1, -790, 0.6, 'Kingdom of Urartu', '800–751', 'The polygon draws the Van basin; Menua\'s conquests to the north are partly outside it.', '多边形绘凡湖盆地；梅努阿北方之征服部分在外。', 'disputed'),
          G(160.5, -745, 0.9, 'Kingdom of Urartu', '750–701'),
          G(160.5, -725, 0.8, 'Kingdom of Urartu', '750–701', 'The same snapshot as the previous phase.', '与上一阶段同一快照。'),
          G(160.5, -705, 0.85, 'Kingdom of Urartu', '750–701', 'The same snapshot; the frontiers held after 714.', '同一快照；前714年后疆界维持。'),
          G(161.6, -610, 0.6, 'Kingdom of Urartu', '615–601', 'The polygon keeps the old frontiers of a declining kingdom.', '多边形沿用衰落王国之旧疆界。', 'disputed')],
    MED: ([E(150, -650, 1.0, 'the Median lands round Ecbatana, if a kingdom existed then (disputed).', '埃克巴坦那周围之米底诸地，若其时已有王国（有争议）。')] if not A4 else []) + [
          G(2062.1, -605, 2.5, 'Median Kingdom', '615–601', 'A very large polygon from the Halys to Central Asia; the extent of Median rule is disputed.', '自哈里斯河至中亚之巨大多边形；米底统治之范围有争议。', 'disputed'),
          G(2243.4, -570, 3.5, 'Median Kingdom', '600–551', 'The same caution applies.', '同上。', 'disputed')],
    BAB: [G(132.6, -1152, 1.0, 'Babylonia', '1200–1151'),
          G(132.6, -1100, 1.1, 'Babylonia', '1100–1001'),
          G(132.6, -1060, 0.9, 'Babylonia', '1100–1001', 'The same snapshot as the previous phase.', '与上一阶段同一快照。'),
          G(25.2, -990, 0.6, 'Babylonia', '1000–901', 'Babylon and the northern cities only.', '仅巴比伦与北部诸城。'),
          G(25.2, -930, 0.65, 'Babylonia', '1000–901', 'The same snapshot.', '同一快照。'),
          G(118.9, -850, 1.0, 'Babylonia', '900–801'),
          G(118.9, -805, 0.9, 'Babylonia', '900–801', 'The same snapshot; the kingdom was without a king for part of the phase.', '同一快照；本阶段部分时间无王。'),
          E(80, -760, 1.0, 'Babylonia with the cities of Akkad and Sumer, without the tribal lands it claimed.', '含阿卡德与苏美尔诸城之巴比伦尼亚，不含其名义所辖之部落地区。'),
          E(90, -740, 1.1, 'Babylonia under Nabonassar and his successors.', '那波那萨尔及其后继者治下之巴比伦尼亚。')] + (
          [] if A1 else [E(90, -715, 1.2, 'Babylonia with the Sealand of Bit-Yakin.', '含比特-亚金海国之巴比伦尼亚。'),
                         E(55, -691, 0.8, 'Babylon and the cities of northern Babylonia.', '巴比伦与巴比伦尼亚北部诸城。')]),
    NEL: [G(46.1, -810, 0.4, 'Elam', '900–801'),
          G(59.6, -730, 0.5, 'Elam', '800–701'),
          G(59.6, -705, 0.55, 'Elam', '800–701', 'The same snapshot as the previous phase.', '与上一阶段同一快照。'),
          G(46.1, -670, 0.5, 'Elam', '700–651'),
          G(45.9, -648, 0.4, 'Elam', '650–631', 'Drawn before the Assyrian devastation of 646.', '绘于前646年亚述蹂躏之前。', 'disputed')],
    MAN: [E(27, -800, 0.2, 'the plain south of Lake Urmia round Izirtu.', '伊兹尔图周围乌尔米耶湖以南之平原。'),
          E(50, -725, 0.35, 'the kingdom at its height under Iranzu, with Zikirtu and Uishdish.', '伊兰祖治下鼎盛之王国，含兹基尔图与乌伊什迪什。'),
          E(45, -680, 0.3, 'the kingdom without Zikirtu, enlarged again under Ahsheri.', '失兹基尔图、阿赫舍里时复拓之王国。'),
          E(35, -640, 0.25, 'the kingdom reduced after Ahsheri\'s defeat.', '阿赫舍里败后缩小之王国。')],
    ELP: [E(20, -710, 0.18, 'the valleys of Luristan round Marubishti.', '马鲁比什提周围洛雷斯坦诸谷地。')],
}
if A1:
    MEAS[MBD] = [E(90, -715, 1.2, 'Babylonia with the Sealand of Bit-Yakin.', '含比特-亚金海国之巴比伦尼亚。')]
    MEAS[RBL] = [E(55, -691, 0.8, 'Babylon and the cities of northern Babylonia.', '巴比伦与巴比伦尼亚北部诸城。')]
if A2:
    MEAS[SSU] = [G(133.9, -650, 1.05, 'Babylonia', '650–631', 'The polygon of Babylonia under Assyrian rule; in the revolt the king held the cities of Akkad and the Chaldean lands.', '亚述统治下巴比伦尼亚之多边形；起兵时国王据阿卡德诸城与迦勒底之地。', 'disputed')]
if A3:
    MEAS[LEL] = [G(43.9, -610, 0.35, 'Elam', '615–601'),
                 E(33, -570, 0.3, 'Susiana under the kings of Susa.', '苏萨诸王治下之苏西亚那。')]
ANS_M = E(40, -580, 0.4, 'the plain of Marvdasht and the highlands of Fars.', '马尔乌达什特平原与法尔斯高地。')
if not A5:
    MEAS[ANS] = [ANS_M]
GRADED = LEG + NEW
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
B2_PH = {'P00026-07', 'P00026-08', 'P00026-09', 'P00026-10'}
for pid in GRADED:
    rows = [r for r in ph_rows(pid) if r[0] not in B2_PH]
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
if A5:
    sid = ph_rows(ACH)[0][0]
    put_measure(sid, ANS_M)
if A6:   # the B2 phase -09 now ends c. 1475: its area/population year moves inside it
    d.set_measure('P00026-09', area_year='-1490', population_year='-1490', source=W, reason='phase now ends c. 1475 (S188 D6 a)')

# ------------------------------------------------------------------ 7. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', 'circa' if s < -911 else ''); kw.setdefault('end_precision', 'circa' if e < -911 else '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
d.link_event('E02761', BAB, 'party', '', source=W)
ev('Tiglath-Pileser I\'s sack of Babylon', '提格拉-帕拉萨尔一世劫掠巴比伦', 'evt.invasion', -1090, -1090, [(ASY, 'party', ''), (BAB, 'affected', '')],
   'Tiglath-Pileser I defeated Marduk-nadin-ahhe and plundered Babylon, Dur-Kurigalzu and Sippar, avenging Babylonian raids on Assyria.',
   '提格拉-帕拉萨尔一世败马尔杜克-纳丁-阿赫，劫掠巴比伦、杜尔-库里加尔祖与西巴尔，以报巴比伦之侵扰。', certainty='disputed')
ev('Battle of Qarqar', '卡尔卡尔之战', 'evt.battle', -853, -853, [(ASY, 'party', '')],
   'Shalmaneser III fought a coalition of twelve kings led by Hadadezer of Damascus, Irhuleni of Hamath and Ahab of Israel on the Orontes; the outcome was indecisive.',
   '沙尔马那塞尔三世于奥龙特斯河畔与大马士革之哈达底谢、哈马之伊尔胡莱尼及以色列之亚哈所率十二王联军交战，胜负未决。', certainty='certain')
ev('Shalmaneser III\'s intervention in Babylonia', '沙尔马那塞尔三世干预巴比伦尼亚', 'evt.war', -851, -850, [(ASY, 'party', ''), (BAB, 'party', '')],
   'At Marduk-zakir-shumi I\'s request Shalmaneser III defeated his rebel brother Marduk-bel-usate and campaigned against the Chaldeans; the two kings were bound by treaty.',
   '应马尔杜克-扎基尔-舒米一世之请，沙尔马那塞尔三世击败其叛弟马尔杜克-贝勒-乌萨特，并征伐迦勒底人；两王立约相结。')
ev('Shamshi-Adad V\'s Babylonian campaigns', '沙姆希-阿达德五世之巴比伦战役', 'evt.war', -814, -812, [(ASY, 'party', ''), (BAB, 'affected', ''), (NEL, 'party', 'start')],
   'Shamshi-Adad V defeated Marduk-balassu-iqbi and his Elamite, Chaldean and Aramaean allies at Der, then captured Baba-aha-iddina and carried off the gods of many cities; Babylonia was left without a king.',
   '沙姆希-阿达德五世于德尔败马尔杜克-巴拉苏-伊克比及其埃兰、迦勒底与阿拉姆盟军，继而俘巴巴-阿哈-伊丁纳，掠走诸城之神像；巴比伦尼亚自此无王。', certainty='probable')
ev('Ashurbanipal\'s campaign against Mannaea', '亚述巴尼拔征曼奈', 'evt.invasion', -660, -660, [(ASY, 'party', ''), (MAN, 'affected', 'phase')],
   'Ashurbanipal\'s army defeated Ahsheri of Mannaea and took his towns; a revolt followed in which Ahsheri was killed and his son Ualli submitted.',
   '亚述巴尼拔之军败曼奈之阿赫舍里，取其诸城；随即叛乱，阿赫舍里被杀，其子瓦利归顺。', certainty='disputed', start_precision='circa', end_precision='circa')
ev('Battle of Arpad', '阿尔帕德之战', 'evt.battle', -743, -743, [(ASY, 'party', ''), (URA, 'affected', '')],
   'Tiglath-Pileser III defeated Sarduri II of Urartu and his Syrian allies near Arpad, breaking Urartian hegemony in northern Syria.',
   '提格拉-帕拉萨尔三世于阿尔帕德附近败乌拉尔图之萨尔杜里二世及其叙利亚盟友，终结乌拉尔图于北叙利亚之霸权。')
ev('Tiglath-Pileser III\'s conquest of Babylon', '提格拉-帕拉萨尔三世征服巴比伦', 'evt.annexation', -729, -729, [(ASY, 'party', ''), (BAB, 'affected', 'end')],
   'Tiglath-Pileser III took Shapiya, ended Nabu-mukin-zeri\'s reign and was proclaimed king of Babylon (Pulu), taking Bel\'s hand at the New Year festival.',
   '提格拉-帕拉萨尔三世取沙皮亚，终结纳布-穆金-泽里之统治，被拥为巴比伦王（普卢），于新年庆典执贝勒之手。', certainty='certain')
ev('Battle of Der', '德尔之战', 'evt.battle', -720, -720, [(ASY, 'party', ''), (NEL, 'party', ''), (MBP, 'party', '')],
   'Sargon II fought Humban-nikash I of Elam near Der; both kings and Marduk-apla-iddina II claimed victory, and Babylon stayed independent.',
   '萨尔贡二世于德尔附近与埃兰之洪班-尼卡什一世交战；两王与马尔杜克-阿普拉-伊丁纳二世皆称胜，巴比伦仍保独立。')
ev('Sargon II\'s eighth campaign', '萨尔贡二世之第八次远征', 'evt.invasion', -714, -714, [(ASY, 'party', ''), (URA, 'affected', 'phase'), (MAN, 'party', '')],
   'Sargon II marched through Mannaea, defeated Rusa I at Mount Waush and sacked Musasir and its temple of Haldi; his letter to the god Ashur describes the campaign.',
   '萨尔贡二世行经曼奈，于瓦乌什山败鲁萨一世，劫穆萨西尔及其哈尔迪神庙；其致阿舒尔神之书信记此役。', certainty='certain')
ev('Sargon II\'s capture of Babylon', '萨尔贡二世取巴比伦', 'evt.invasion', -710, -710, [(ASY, 'party', ''), (MBP, 'affected', 'end')],
   'Sargon II drove Marduk-apla-iddina II from Babylon, took Bel\'s hand as king of Babylon and besieged Dur-Yakin.',
   '萨尔贡二世逐马尔杜克-阿普拉-伊丁纳二世出巴比伦，以巴比伦王身份执贝勒之手，围杜尔-亚金。', certainty='certain')
ev('Succession war in Ellipi', '埃利皮继承之战', 'evt.civil_war', -707, -707, [(ELP, 'party', ''), (ASY, 'party', ''), (NEL, 'party', '')],
   'After Dalta\'s death his nephews Nibe, backed by Shutruk-Nahhunte II of Elam, and Ishpabara, backed by Sargon II, fought for the throne; the Assyrians won.',
   '达尔塔卒后，其侄尼贝得埃兰之舒特鲁克-纳洪特二世支持，伊什帕巴拉得萨尔贡二世支持，二人争位；亚述一方得胜。', src='enwiki;' + CSN)
ev('Sennacherib\'s conquest of Ellipi', '西拿基立征服埃利皮', 'evt.invasion', -702, -702, [(ASY, 'party', ''), (ELP, 'affected', 'end')],
   'Sennacherib took Marubishti and Akkuddu and 34 towns; Ishpabara fled and part of Ellipi was added to the province of Harhar.',
   '西拿基立取马鲁比什提、阿库杜及三十四镇；伊什帕巴拉出逃，埃利皮之一部并入哈尔哈尔省。')
ev('Battle of Halule', '哈卢勒之战', 'evt.battle', -691, -691, [(ASY, 'party', ''), (NEL, 'party', ''), (RBP, 'party', '')],
   'Sennacherib fought the Elamite and Babylonian army of Humban-menanu and Mushezib-Marduk at Halule on the Tigris; both sides claimed victory.',
   '辛那赫里布于底格里斯河畔哈卢勒与洪班-美纳努及穆舍兹布-马尔杜克之埃兰-巴比伦联军交战；双方皆称胜。')
ev('Sennacherib\'s sack of Babylon', '辛那赫里布毁巴比伦', 'evt.invasion', -689, -689, [(ASY, 'party', ''), (RBP, 'affected', 'end')],
   'After a long siege Sennacherib took Babylon, sacked and flooded it and carried off Marduk\'s statue.',
   '经长期围城，辛那赫里布取巴比伦，劫掠并引水淹城，掠走马尔杜克神像。', certainty='certain')
ev('Assyrian conquest of Egypt', '亚述征服埃及', 'evt.invasion', -671, -671, [(ASY, 'party', '')],
   'Esarhaddon defeated Taharqa and took Memphis; Assyria ruled Egypt through local kings until Psamtik I threw off its control (c. 656).',
   '以撒哈顿败塔哈尔卡，取孟菲斯；亚述通过地方诸王统治埃及，至普萨美提克一世摆脱其控制（约前656年）。', certainty='certain')
ev('Battle of the Ulai', '乌莱河之战', 'evt.battle', -653, -653, [(ASY, 'party', ''), (NEL, 'affected', 'phase')],
   'Ashurbanipal\'s army defeated and killed Teumman of Elam and his son on the Ulai near Susa, and set up Urtak\'s sons as kings.',
   '亚述巴尼拔之军于苏萨附近乌莱河败杀埃兰王特乌曼及其子，立乌尔塔克诸子为王。')
ev('Babylonian revolt of Shamash-shum-ukin', '沙马什-舒姆-乌金之巴比伦起兵', 'evt.civil_war', -652, -648, [(ASY, 'party', ''), (SSU, 'party', 'start'), (NEL, 'party', '')],
   'Shamash-shum-ukin, king of Babylon, rose against his brother Ashurbanipal with the Babylonian cities, the Chaldeans, Elam and the Arabs; Babylon fell after a long siege (648).',
   '巴比伦王沙马什-舒姆-乌金联合巴比伦诸城、迦勒底人、埃兰与阿拉伯人起兵反其弟亚述巴尼拔；巴比伦经长期围困后陷落（前648年）。', certainty='certain')
ev('Sack of Susa', '苏萨之劫', 'evt.invasion', -646, -646, [(ASY, 'party', ''), (NEL, 'affected', '')],
   'Ashurbanipal took and plundered Susa, destroyed its ziggurat and royal tombs and carried off its gods and people.',
   '亚述巴尼拔取并劫掠苏萨，毁其塔庙与王陵，掠走其神像与居民。', certainty='certain')
ev('Revolt of Nabopolassar', '那波帕拉萨尔起兵', 'evt.revolt', -626, -626, [(NBE, 'party', 'start'), (ASY, 'affected', '')],
   'Nabopolassar defeated Sin-shar-ishkun\'s army outside Babylon and was crowned king on 22/23 November 626.',
   '那波帕拉萨尔于巴比伦城外败辛-沙尔-伊什昆之军，于前626年11月22/23日加冕。', certainty='certain')
ev('Fall of Nineveh', '尼尼微陷落', 'evt.siege', -612, -612, [(NBE, 'party', ''), (MED, 'party', ''), (ASY, 'affected', '')],
   'The Babylonians under Nabopolassar and the Medes under Cyaxares took Nineveh after a three-month siege; Sin-shar-ishkun died.',
   '那波帕拉萨尔之巴比伦人与基亚克萨雷斯之米底人围城三月后取尼尼微；辛-沙尔-伊什昆死。', certainty='certain')
ev('Fall of Harran', '哈兰陷落', 'evt.siege', -610, -609, [(NBE, 'party', ''), (MED, 'party', ''), (ASY, 'affected', 'end')],
   'The Babylonians and Medes took Harran (610); Ashur-uballit II and an Egyptian army under Necho II failed to retake it (609).',
   '巴比伦人与米底人取哈兰（前610年）；亚述-乌巴利特二世与尼科二世之埃及军反攻未果（前609年）。', certainty='certain')
ev('Median conquest of Urartu', '米底征服乌拉尔图', 'evt.invasion', -590, -585, [(MED, 'party', ''), (URA, 'affected', 'end')],
   'The Medes and Scythians overran Urartu and took Van; the dates are disputed (from 609 to 590, or later).',
   '米底人与斯基泰人席卷乌拉尔图，取凡城；年代有争议（自前609至前590年，或更晚）。', certainty='disputed', start_precision='circa', end_precision='circa')
ev('Battle of the Eclipse', '日食之战', 'evt.battle', -585, -585, [(MED, 'party', 'phase'), ('P00031', 'party', '')],
   'A solar eclipse stopped a battle between the Medes and the Lydians on the Halys; peace was made and the Halys became the frontier.',
   '米底与吕底亚于哈里斯河畔交战时适逢日食，战事中止，议和，以哈里斯河为界。', certainty='probable')
ev('Cyrus II\'s revolt against Astyages', '居鲁士二世反阿斯提阿格斯', 'evt.war', -553, -550, [(ACHK, 'party', ''), (MED, 'affected', 'end')],
   'Cyrus II of Anshan rose against Astyages; Astyages\' army mutinied and handed him over, and Cyrus took Ecbatana (the Nabonidus Chronicle).',
   '安善之居鲁士二世起兵反阿斯提阿格斯；阿斯提阿格斯之军哗变，将其交出，居鲁士取埃克巴坦那（《那波尼德编年史》）。', certainty='certain')
ev('Fall of Babylon', '巴比伦陷落', 'evt.invasion', -539, -539, [(ACH, 'party', ''), (NBE, 'affected', 'end'), (LEL, 'affected', 'end')],
   'Cyrus II defeated the Babylonians at Opis and his army entered Babylon without a battle; Nabonidus was captured and the gods taken to Babylon were returned to their cities.',
   '居鲁士二世于奥皮斯败巴比伦人，其军不战而入巴比伦；那波尼德被擒，被带至巴比伦之诸神归还其城。', certainty='certain')

# ------------------------------------------------------------------ 8. records (exclusions.csv)
REC = [dict(name_en='Diauehi and Etiuni', name_zh='迪阿乌埃希与埃提乌尼', start=-1118, end=-760, outcome='non_polity', region_id=WA, source=W, related_polity_id=URA,
            reason_en='Tested (S184 C055): Diauehi (Daiaeni) was a tribal union of the upper Euphrates and Çoruh valleys; its kings appear singly in Assyrian and Urartian records centuries apart (Sien 1118, Asia 845, Utupursi c. 790–770, defeated and made tributary by Menua and Argishti I), so no government with a succession can be shown; Etiuni is a collective land-name for tribes north of Urartu (S188)',
            reason_zh='经检验（S184 C055）：迪阿乌埃希（达伊埃尼）为幼发拉底河上游与乔鲁赫河谷之部落联盟；其王在亚述与乌拉尔图记载中零星出现，相隔数百年（前1118年之西恩、前845年之阿西亚、约前790—前770年之乌图普尔西，为梅努阿与阿尔吉什提一世所败而纳贡），无从证明有相继之政府；埃提乌尼为乌拉尔图以北诸部落之统称（S188）'),
       dict(name_en='Hubushkia', name_zh='胡布什基亚', start=-881, end=-714, outcome='i4', region_id=WA, source=W, related_polity_id=ASY,
            reason_en='Tested (S184 C071): a kingdom between Assyria and Urartu, perhaps on the upper Great Zab; its kings Kaki (881) and Data (829) are named singly in the Assyrian annals with no attested succession, and it lost its independence to Assyria and Urartu (R3 test: two successive rulers not shown; S188)',
            reason_zh='经检验（S184 C071）：介于亚述与乌拉尔图之间之王国，或在大扎卜河上游；其王卡基（前881年）与达塔（前829年）于亚述年代记中零星见名，无可考之继承，后失独立于亚述与乌拉尔图（R3检验：未见相继两王；S188）'),
       dict(name_en='Musasir', name_zh='穆萨西尔', start=-825, end=-714, outcome='i5_v3', region_id=WA, source=W, related_polity_id=URA,
            reason_en='Tested (S184 C071): the temple city of Haldi, acquired by Ishpuini of Urartu c. 800 (the Kelashin stele); its king Urzana deferred to Rusa I, and its temple was the Urartian kings\' sanctuary, so it made no war or treaties of its own (V3); one ruler named (S188)',
            reason_zh='经检验（S184 C071）：哈尔迪神之庙城，约前800年为乌拉尔图之伊什普伊尼所得（凯拉欣碑）；其王乌尔扎纳听命于鲁萨一世，其庙为乌拉尔图诸王之圣所，无自主之战与约（V3）；仅一王见名（S188）'),
       dict(name_en='Shubria', name_zh='舒卜里亚', start=-880, end=-673, outcome='i4', region_id=WA, source=W, related_polity_id=ASY,
            reason_en='Tested (S184 C071): the kingdom south-west of Lake Van that sheltered fugitives from Assyria and Urartu; only two kings are named, Anhitti (880s–854) and Ik-Teshub (673), not successive; under Urartu c. 735–714 and conquered by Esarhaddon (673–672) (R3 test: two successive rulers not shown; S188)',
            reason_zh='经检验（S184 C071）：凡湖西南收容亚述与乌拉尔图逃亡者之王国；仅见两王，安希提（前880年代—前854年）与伊克-特舒卜（前673年），并不相继；约前735—前714年属乌拉尔图，为以撒哈顿所征服（前673—前672年）（R3检验：未见相继两王；S188）'),
       dict(name_en='Chaldean tribal houses (Bit-Yakin, Bit-Dakkuri, Bit-Amukani) outside their chiefs\' kingship of Babylon', name_zh='迦勒底诸部（比特-亚金、比特-达库里、比特-阿穆卡尼）其酋长据巴比伦王位以外之时期',
            start=-878, end=-626, outcome='non_polity', region_id=WA, source=W, related_polity_id=BAB,
            reason_en='The Chaldean "houses" were tribal groups in southern Babylonia whose chiefs paid tribute to Babylon or Assyria and at times took the throne of Babylon (Eriba-Marduk, Nabu-shuma-ishkun, Nabu-mukin-zeri, Marduk-apla-iddina II, Mushezib-Marduk); those kingships are recorded with Babylonia and its successors, and as tribes they had no state apart from them (S188)',
            reason_zh='迦勒底诸“家”为巴比伦尼亚南部之部落，其酋长向巴比伦或亚述纳贡，时或登巴比伦王位（埃里巴-马尔杜克、纳布-舒马-伊什昆、纳布-穆金-泽里、马尔杜克-阿普拉-伊丁纳二世、穆舍兹布-马尔杜克）；其王位已随巴比伦尼亚及其后继者记录，作为部落则无独立于此之国家（S188）')]
if not A2:
    REC.append(dict(name_en='Babylon under Shamash-shum-ukin', name_zh='沙马什-舒姆-乌金治下之巴比伦', start=-668, end=-648, outcome='i5_v1', region_id=WA, source='enwiki;' + CDL, related_polity_id=ASY,
                    reason_en='Shamash-shum-ukin, an Assyrian prince, was designated by Esarhaddon and invested by Ashurbanipal as a closely watched vassal without substantial forces (V1: installed by the overlord); his revolt (652–648) is treated as an Assyrian civil war (S188 D2 b)',
                    reason_zh='亚述王子沙马什-舒姆-乌金由以撒哈顿指定、亚述巴尼拔授位，为无重兵、受严密监视之附庸（V1：宗主所立）；其起兵（前652—前648年）视为亚述内战（S188 D2 b）'))
if not A3:
    REC.append(dict(name_en='Late Elamite kings of Susa', name_zh='晚期埃兰之苏萨诸王', start=-635, end=-539, outcome='defer', region_id=WA, source='enwiki;' + WHE, related_polity_id=NEL,
                    reason_en='Shutur-Nahhunte (c. 635–610), Hallutash-Inshushinak II, Ummanunu, Atta-hamiti-Inshushinak I and others ruled at Susa with other rulers at Zamin and Ayapir; their order is tentative and not tied to Humban-haltash III\'s house, so neither a later span of the Neo-Elamite kingdom nor, yet, a polity; deferred to the Stage 3 close (S188 D3 b)',
                    reason_zh='舒图尔-纳洪特（约前635—前610年）、哈卢塔什-因舒希纳克二世、乌马努努、阿塔-哈米提-因舒希纳克一世等统治苏萨，同时另有统治者据扎明与阿亚皮尔；其次序未定，且与洪班-哈尔塔什三世一家无关，故既非新埃兰王国之后续一段，亦暂不列为政权；暂缓至第三阶段收尾（S188 D3 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 9. administrations (W10): none — Babylonia under Assyria (729–626), Mannaea, Urartu, Ellipi and Elam pass to Assyria, Media, Babylon or Persia, all in the data

# ------------------------------------------------------------------ 10. relations
REL = [(BAB, ASY, 'merged_into', -729, '', 'Tiglath-Pileser III became king of Babylon.', '提格拉-帕拉萨尔三世为巴比伦王。', 'certain'),
       (KAS, BAB, 'succeeded_by', '', '', 'The Second Dynasty of Isin rose after the Elamites ended the Kassite dynasty.', '埃兰人终结加喜特王朝后伊辛第二王朝兴起。', 'probable'),
       (NBE, BAB, 'claims_succession_of', '', '', 'Nabopolassar restored the native kingship of Babylon.', '那波帕拉萨尔恢复巴比伦本土王权。', 'probable'),
       (ASY, NBE, 'merged_into', -609, '', 'The Assyrian lands were divided between Babylon and Media.', '亚述之地为巴比伦与米底所分。', 'disputed'),
       (NBE, ACH, 'merged_into', -539, '', 'Cyrus II took Babylon.', '居鲁士二世取巴比伦。', 'certain'),
       (MAN, MED, 'merged_into', -615, '', 'Mannaea passed under the Medes after the defeat at Qablinu.', '卡布利努之败后曼奈归于米底。', 'disputed'),
       (URA, MED, 'merged_into', -585, '', 'The Medes conquered Urartu.', '米底征服乌拉尔图。', 'disputed'),
       (ELP, ASY, 'merged_into', -702, '', 'Sennacherib took Marubishti and added part of Ellipi to the province of Harhar.', '西拿基立取马鲁比什提，割埃利皮之一部入哈尔哈尔省。', 'probable'),
       (MED, ACH, 'merged_into', -550, '', 'Cyrus II took Ecbatana.', '居鲁士二世取埃克巴坦那。', 'certain'),
       (ACHK, MED, 'vassal_of', -585, -553, 'Anshan under Median overlordship according to Herodotus (Cambyses I married Astyages\' daughter); no contemporary record.', '据希罗多德安善受米底宗主权（冈比西斯一世娶阿斯提阿格斯之女）；无同时代记载。', 'disputed')]
if A1:
    REL += [(MBD, ASY, 'merged_into', -710, '', 'Sargon II drove Marduk-apla-iddina II from Babylon.', '萨尔贡二世逐马尔杜克-阿普拉-伊丁纳二世出巴比伦。', 'certain'),
            (RBL, ASY, 'merged_into', -689, '', 'Sennacherib sacked Babylon.', '辛那赫里布毁巴比伦。', 'certain')]
if A2:
    REL.append((SSU, ASY, 'merged_into', -648, '', 'Ashurbanipal took Babylon.', '亚述巴尼拔取巴比伦。', 'certain'))
if A3:
    REL.append((LEL, ACH, 'merged_into', -539, '', 'Elam passed to Cyrus II.', '埃兰归居鲁士二世。', 'disputed'))
if not A5:
    REL.append((ANS, ACH, 'succeeded_by', -550, '', 'Cyrus II\'s conquest of Media is read as the foundation of the Achaemenid Empire (D5 b).', '居鲁士二世征服米底视为阿契美尼德帝国之建立（D5 b）。', 'probable'))
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ASY, 'Assyria', 'same', 'Q41137', 'Snapshots 1800–901 BCE (25.5–599.3 thousand km²); the data has c. 1735–609 BCE (date_check: Cliopatria starts 65 years earlier with Shamshi-Adad\'s realm, P01827, and continues after 900 as "Neo-Assyrian Empire")',
   '快照前1800—前901年（2.55万至59.93万平方公里）；本数据为约前1735—前609年（date_check：Cliopatria起始早65年，含沙姆希-阿达德之国即P01827，前900年后续为“Neo-Assyrian Empire”）')
CW(ASY, 'Neo-Assyrian Empire', 'contains', 'Q10914393', 'Snapshots 900–601 BCE (250.5–1,400.7 thousand km²), the part of the polity after 911 BCE; the last snapshot (615–601) runs past its end in 609',
   '快照前900—前601年（25.05万至140.07万平方公里），为本政权前911年以后之部分；末快照（前615—前601年）延至其终结（前609年）之后')
CW(ASY, 'Assyrian Egypt', 'contains', 'Q97357417', 'Snapshots 650–616 BCE (1,255.9 and 1,435.2 thousand km²) of Egypt under Assyria; Assyrian rule there lasted c. 671–656 (date_check: Cliopatria\'s years are later)',
   '快照前650—前616年（125.59万与143.52万平方公里），为亚述治下之埃及；亚述于埃及之统治约在前671—前656年（date_check：Cliopatria之年代较晚）')
CW(BAB, 'Babylonia', 'part', 'Q47690', 'Snapshots 1200–801 BCE of the composite "Babylonia" (25.2–132.6 thousand km²); none for 800–651',
   '合成实体“Babylonia”前1200—前801年快照（2.52万至13.26万平方公里）；前800—前651年无快照')
if A2:
    CW(SSU, 'Babylonia', 'part', 'Q47690', 'The snapshot 650–631 BCE of the composite "Babylonia" (133.9 thousand km²) covers the revolt', '合成实体“Babylonia”前650—前631年快照（13.39万平方公里）涵盖此次起兵')
CW(NBE, 'Neo-Babylonian Empire', 'same', 'Q624887', 'Snapshots 600–531 BCE (569.4–703.4 thousand km²); the data has 626–539 (date_check: the last snapshot runs 8 years past the end)',
   '快照前600—前531年（56.94万至70.34万平方公里）；本数据为前626—前539年（date_check：末快照延至终结后8年）')
CW(NBE, 'Babylonia', 'part', 'Q47690', 'The snapshot 615–601 BCE of the composite "Babylonia" (152.4 thousand km²)', '合成实体“Babylonia”前615—前601年快照（15.24万平方公里）')
CW(NEL, 'Elam', 'part', 'Q128904', 'The part of Cliopatria\'s "Elam" for 900–631 BCE (45.9–59.6 thousand km²); the snapshot 1000–901 (19.3) falls in the dark age', 'Cliopatria“Elam”前900—前631年部分（4.59万至5.96万平方公里）；前1000—前901年快照（1.93万）属黑暗时代')
if A3:
    CW(LEL, 'Elam', 'part', 'Q128904', 'The snapshot 615–601 BCE of Cliopatria\'s "Elam" (43.9 thousand km²)', 'Cliopatria“Elam”前615—前601年快照（4.39万平方公里）')
CW(URA, 'Kingdom of Urartu', 'same', 'Q185068', 'Snapshots 800–551 BCE (53.1–161.6 thousand km²); the data has c. 858–585 (date_check: Cliopatria starts 58 years later and ends 34 years later)',
   '快照前800—前551年（5.31万至16.16万平方公里）；本数据为约前858—前585年（date_check：Cliopatria起始晚58年，终止晚34年）')
CW(MED, 'Median Kingdom', 'same', 'Q1183338', f'Snapshots 615–551 BCE (2,062.1 and 2,243.4 thousand km²; very large); Cliopatria\'s Wikidata item differs from enwiki\'s (Q20437507); the data has c. {-MS}–550',
   f'快照前615—前551年（206.21万与224.34万平方公里，甚大）；Cliopatria之维基数据条目与英文维基不同（Q20437507）；本数据为约前{-MS}—前550年')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #14 Old Kingdom of Egypt (A C A A A B), #6 Western Qin (typical small state);
#     the Kassites, Old Babylon and the Hittite kingdom (S186, S187) for Mesopotamian great powers; small kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
CT = g('C', 'Iron and bronze working, chariots and fortification standard for the region.', '铁器与青铜冶炼、战车与筑城为本地区通行技术。')
SC = g('C', 'Palace and temple estates with dependent labour; literacy confined to scribes.', '宫廷与神庙庄园，依附劳力；识字限于书吏。')
CU = g('C', 'Temple building and royal inscriptions in the common tradition.', '神庙营建与王室铭文，属共同传统。')
GC = g('C', 'Hereditary kingship with governors.', '世袭王权，设总督。')
EC = g('C', 'Irrigated farming and herding with palace trade.', '灌溉农业、畜牧与宫廷贸易。')
SA = g('C', 'Free and dependent peasants, deportees settled on crown land.', '自由与依附之农民，被迁之民安置于王田。')
RT = {}
RT[ASY] = [
    CC(g('B', 'Tin and textile trade restored; tribute of the Zagros.', '恢复锡与织物贸易；扎格罗斯之贡赋。'), g('B', 'Threw off Mitanni and fought in the Zagros.', '摆脱米坦尼，征战扎格罗斯。'), CU, CT, g('B', 'A great king writing to Pharaoh; eponym officials.', '致书法老之大王；名年官。'), SC),
    CC(g('B', 'Tribute and booty of Hanigalbat and Babylon.', '哈尼加尔巴特与巴比伦之贡赋与战利品。'), g('A', 'Conquered Hanigalbat, beat the Hittites at Nihriya, took Babylon.', '征服哈尼加尔巴特，胜赫梯于尼赫里亚，取巴比伦。'),
       g('B', 'The Tukulti-Ninurta Epic and a new royal city.', '《图库尔蒂-尼努尔塔史诗》与新王城。'), CT, g('B', 'Provinces under governors; the Middle Assyrian laws and palace decrees.', '总督所辖诸省；中亚述法典与宫廷诏令。'), SC),
    CC(EC, g('C', 'Lost Hanigalbat\'s west; wars with Babylon.', '失哈尼加尔巴特西部；与巴比伦交战。'), CU, CT, g('C', 'Usurpations and short reigns until Ashur-dan I.', '篡位迭起，在位短暂，至亚述-丹一世。'), SC),
    CC(g('B', 'Booty of the Aramaean and Nairi wars; cedar from Lebanon.', '阿拉姆与奈里战争之战利品；黎巴嫩之雪松。'), g('A', 'Tiglath-Pileser I crossed the Euphrates 28 times and reached the Mediterranean.', '提格拉-帕拉萨尔一世二十八渡幼发拉底河，抵地中海。'),
       g('B', 'The first annals in year order; royal gardens and libraries.', '首部依年编排之年代记；王家园囿与藏书。'), CT, g('B', 'Provincial governors and a standing court.', '诸省总督与常设宫廷。'), SC),
    CC(EC, g('D', 'Lost the lands west of the Tigris to the Aramaeans.', '底格里斯河以西之地失于阿拉姆人。'), le('C', 'few inscriptions.', '铭文稀少。'), CT, le('C', 'kings known mainly from the king list.', '诸王主要见于王表。'), SC),
    CC(g('B', 'Tribute and booty from the reconquest; Kalhu\'s irrigation.', '收复失地之贡赋与战利品；卡尔胡之灌溉。'), g('A', 'Ashurnasirpal II\'s campaigns to the Mediterranean.', '亚述纳西尔帕二世征伐至地中海。'),
       g('B', 'The narrative reliefs of the North-West Palace at Kalhu.', '卡尔胡西北宫之叙事浮雕。'), g('B', 'Siege engines and cavalry.', '攻城器械与骑兵。'), g('B', 'Provinces restored under governors.', '恢复总督所辖诸省。'), SC),
    CC(g('B', 'Tribute of the Levant, Israel and Urartu\'s borders.', '黎凡特、以色列与乌拉尔图边境之贡赋。'), g('A', 'Campaigns every year; Qarqar against twelve kings.', '岁岁出征；卡尔卡尔战十二王。'),
       g('B', 'The Black Obelisk and the Balawat gates.', '黑色方尖碑与巴拉瓦特铜门。'), g('B', 'Siege engines and cavalry.', '攻城器械与骑兵。'), g('B', 'Provinces under governors; treaty with Babylon.', '总督所辖诸省；与巴比伦立约。'), SC),
    CC(EC, g('C', 'Civil war, then campaigns against Babylon and Urartu.', '内战，继而征巴比伦与乌拉尔图。'), CU, CT, g('C', 'Magnates ruled provinces almost independently.', '权臣几乎独立统治诸省。'), SC),
    CC(g('A', 'Tribute and trade of the whole Fertile Crescent; royal roads.', '整个新月沃地之贡赋与贸易；王家道路。'), g('A', 'A standing army that took Babylon, Damascus and Samaria.', '常备军取巴比伦、大马士革与撒马利亚。'),
       g('B', 'Dur-Sharrukin and the palace reliefs.', '杜尔-沙鲁金与宫殿浮雕。'), g('B', 'Siege warfare and the royal post.', '攻城战与王家驿传。'), g('A', 'Smaller provinces under appointed governors, mass deportation.', '缩小之行省由任命之总督治理，大规模迁徙人口。'), SA),
    CC(g('A', 'Nineveh rebuilt; tribute from Egypt to the Zagros.', '重建尼尼微；自埃及至扎格罗斯之贡赋。'), g('A', 'Took Judah\'s cities, destroyed Babylon, conquered Egypt.', '取犹大诸城，毁巴比伦，征服埃及。'),
       g('A', 'Sennacherib\'s palace and the Lachish reliefs.', '辛那赫里布宫与拉吉浮雕。'), g('A', 'The Jerwan aqueduct and canals to Nineveh.', '杰尔万渡槽与通尼尼微之运河。'), g('A', 'Provincial empire with succession treaties.', '行省帝国与继承誓约。'), SA),
    CC(g('A', 'The richest empire of its day until the civil war.', '内战前为当世最富之帝国。'), g('A', 'Took Thebes and Susa; won the civil war.', '取底比斯与苏萨；赢得内战。'),
       g('A', 'The library of Ashurbanipal and the lion-hunt reliefs.', '亚述巴尼拔图书馆与猎狮浮雕。'), g('B', 'Siege warfare and scholarly astronomy.', '攻城战与学术天文。'), g('A', 'Provincial empire with scholars and oaths of loyalty.', '行省帝国，学者与效忠誓约。'), SA),
    CC(g('C', 'Trade and tribute lost with Babylonia.', '随巴比伦尼亚而失其贸易与贡赋。'), g('D', 'Lost Assur, Nineveh and Harran.', '失亚述城、尼尼微与哈兰。'), CU, CT, g('D', 'Civil war and rival kings.', '内战与诸王争立。'), SA)]
RT[NBE] = [
    CC(g('B', 'Babylonia\'s agriculture and temple economy recovered.', '巴比伦尼亚之农业与神庙经济复苏。'), g('A', 'Destroyed Assyria with the Medes.', '与米底共灭亚述。'), CU, CT, g('B', 'Native kingship restored with provincial governors.', '恢复本土王权，设诸省总督。'), SC),
    CC(g('A', 'Babylon the largest city; Levantine tribute and trade.', '巴比伦为最大城市；黎凡特之贡赋与贸易。'), g('A', 'Beat Egypt at Carchemish, took Jerusalem and Tyre\'s hinterland.', '于卡尔凯美什败埃及，取耶路撒冷与推罗腹地。'),
       g('A', 'The Ishtar Gate, Etemenanki and the astronomical diaries.', '伊什塔尔门、埃特曼安吉塔庙与天文日志。'), g('B', 'Canals, walls and astronomy.', '运河、城墙与天文学。'), g('B', 'Provincial empire under appointed governors.', '任命总督治理之行省帝国。'), SC),
    CC(g('B', 'Temple estates and trade at their height.', '神庙庄园与贸易臻于鼎盛。'), g('C', 'Campaigns in Arabia; lost to Cyrus.', '征阿拉伯；败于居鲁士。'), g('B', 'Nabonidus\' restoration of ancient temples.', '那波尼德修复古老神庙。'), g('B', 'Astronomy and canals.', '天文学与运河。'), g('C', 'Three short reigns and an absent king.', '三短朝与长期离都之王。'), SC)]
RT[URA] = [
    CC(EC, g('C', 'Lost two capitals to Shalmaneser III.', '两都失于沙尔马那塞尔三世。'), le('C', 'no inscriptions of its own.', '无自身铭文。'), CT, le('C', 'little known of the government.', '政府所知甚少。'), SC),
    CC(g('B', 'Irrigation and the Menua canal.', '灌溉与梅努阿运河。'), g('B', 'Took Musasir and lands to the north.', '取穆萨西尔及北方诸地。'), g('B', 'Royal inscriptions and the cult of Haldi.', '王室铭文与哈尔迪崇拜。'),
       g('B', 'Canal engineering and fortresses.', '运河工程与要塞。'), g('B', 'Provinces under governors.', '总督所辖诸省。'), SC),
    CC(g('B', 'Tribute of the highlands; Erebuni\'s granaries.', '高原之贡赋；埃里布尼之粮仓。'), g('A', 'The largest power of the highlands, rival of Assyria.', '高原最强之国，亚述之劲敌。'), g('B', 'Urartian metalwork and temples.', '乌拉尔图金属工艺与神庙。'),
       g('B', 'Fortress cities and canals.', '要塞城与运河。'), g('B', 'Provinces under governors.', '总督所辖诸省。'), SC),
    CC(EC, g('C', 'Defeated by Tiglath-Pileser III and Sargon II.', '为提格拉-帕拉萨尔三世与萨尔贡二世所败。'), g('B', 'Bronze shields, cauldrons and the temple of Musasir.', '青铜盾、铜鼎与穆萨西尔神庙。'), g('B', 'Fortress cities and canals.', '要塞城与运河。'), GC, SC),
    CC(g('B', 'Recovery and the new fortress cities.', '复兴与新要塞城。'), g('C', 'Held off the Cimmerians.', '抵御辛梅里安人。'), g('B', 'Rusahinili and Teishebaini.', '鲁萨希尼利与泰舍拜尼。'), g('B', 'Fortress cities and canals.', '要塞城与运河。'), g('B', 'Provinces under governors.', '总督所辖诸省。'), SC),
    CC(EC, g('D', 'Overrun by Scythians and Medes.', '为斯基泰人与米底人所席卷。'), CU, CT, le('C', 'the last kings\' order is uncertain.', '末代诸王次序不明。'), SC)]
RT[MED] = ([CC(le('C', 'pastoral and farming tribes.', '游牧与农耕部落。'), le('C', 'known only from Herodotus.', '仅见于希罗多德。'), le('C', 'no records of its own.', '无自身记载。'), CT, le('C', 'a kingdom is doubted.', '王国之存在受质疑。'), SC)] if not A4 else []) + [
    CC(le('C', 'tribute of the Zagros; horses.', '扎格罗斯之贡赋；马匹。'), g('A', 'Destroyed Assyria, Mannaea and Urartu with Babylon.', '与巴比伦共灭亚述、曼奈与乌拉尔图。'), le('C', 'no records of its own.', '无自身记载。'), CT, le('C', 'a confederacy or a state is disputed.', '为联盟抑或国家有争议。'), SC),
    CC(le('C', 'tribute of the conquered lands.', '被征服地区之贡赋。'), g('B', 'Fought Lydia to a peace on the Halys.', '与吕底亚战至以哈里斯河为界议和。'), le('C', 'no records of its own.', '无自身记载。'), CT, le('C', 'Astyages\' centralising is known only from Herodotus.', '阿斯提阿格斯之集权仅见于希罗多德。'), SC)]
RT[BAB] = [
    CC(EC, g('C', 'Fought the Elamite occupiers.', '与埃兰占领者交战。'), CU, CT, GC, SC),
    CC(g('B', 'Booty of Susa; kudurru land grants.', '苏萨之战利品；界碑赐地。'), g('B', 'Defeated Elam and sacked Susa.', '败埃兰，毁苏萨。'), g('B', 'Marduk\'s statue returned; Marduk raised over the gods.', '迎回马尔杜克神像；尊马尔杜克于众神之上。'), CT, g('B', 'Royal land grants and governors.', '王家赐地与总督。'), SC),
    CC(g('C', 'Famine and Aramaean raids.', '饥荒与阿拉姆人侵扰。'), g('C', 'Lost cities to Tiglath-Pileser I.', '诸城失于提格拉-帕拉萨尔一世。'), CU, CT, GC, SC),
    CC(g('D', 'Famine; the New Year festival suspended.', '饥荒；新年庆典中断。'), g('D', 'Unable to stop Aramaean raids.', '无力阻止阿拉姆人侵扰。'), CU, CT, g('D', 'Three short dynasties in fifty years.', '五十年间三短命王朝。'), SC),
    CC(EC, g('C', 'Border wars with Assyria.', '与亚述之边界战争。'), CU, CT, GC, SC),
    CC(g('B', 'Temple estates restored at Sippar.', '恢复西巴尔之神庙庄园。'), g('C', 'Allied to Assyria; lost to Shamshi-Adad V.', '与亚述结盟；败于沙姆希-阿达德五世。'), g('B', 'The Sun-god tablet of Sippar.', '西巴尔太阳神碑。'), CT, GC, SC),
    CC(EC, g('D', 'Kings captured by Assyria.', '诸王为亚述所俘。'), CU, CT, g('D', 'Years without a king.', '数年无王。'), SC),
    CC(EC, g('C', 'Chaldean kings restored order.', '迦勒底诸王恢复秩序。'), CU, CT, GC, SC),
    CC(EC, g('C', 'Lost to Tiglath-Pileser III.', '败于提格拉-帕拉萨尔三世。'), g('B', 'The Babylonian Chronicle and astronomical records begin.', '《巴比伦编年史》与天文记录肇始。'), g('B', 'Systematic astronomy.', '系统天文学。'), GC, SC)] + ([] if A1 else [
    CC(EC, g('B', 'Held Sargon II at Der and kept Babylon twelve years.', '于德尔阻萨尔贡二世，保巴比伦十二年。'), g('B', 'Uruk\'s temples rebuilt.', '重修乌鲁克神庙。'), CT, GC, SC),
    CC(EC, g('B', 'Fought Sennacherib at Halule.', '于哈卢勒与辛那赫里布交战。'), CU, CT, GC, SC)])
MBG = CC(EC, g('B', 'Held Sargon II at Der and kept Babylon twelve years.', '于德尔阻萨尔贡二世，保巴比伦十二年。'), g('B', 'Uruk\'s temples rebuilt.', '重修乌鲁克神庙。'), CT, GC, SC)
if A1:
    RT[MBD] = [MBG]
    RT[RBL] = [CC(EC, g('B', 'Fought Sennacherib at Halule.', '于哈卢勒与辛那赫里布交战。'), CU, CT, le('C', 'two kings in five years.', '五年二王。'), SC)]
if A2:
    RT[SSU] = [CC(EC, g('C', 'A coalition defeated in a four-year war.', '联军于四年战争中失败。'), CU, CT, le('C', 'the revolt\'s government is little known.', '起兵政权所知甚少。'), SC)]
RT[NEL] = [
    CC(EC, le('C', 'troops sent to Der.', '遣军赴德尔。'), le('C', 'no inscriptions of its own.', '无自身铭文。'), CT, le('C', 'the first king named c. 760.', '约前760年始有王见名。'), SC),
    CC(EC, g('B', 'Fought Sargon II at Der.', '于德尔与萨尔贡二世交战。'), CU, CT, GC, SC),
    CC(EC, g('B', 'Captured Sennacherib\'s son; Halule.', '擒辛那赫里布之子；哈卢勒之战。'), CU, CT, GC, SC),
    CC(EC, g('B', 'Invaded Babylonia against Assyria.', '侵巴比伦尼亚以抗亚述。'), CU, CT, GC, SC),
    CC(g('D', 'Laid waste by Ashurbanipal.', '为亚述巴尼拔所蹂躏。'), g('D', 'Defeated at the Ulai and in the sack of Susa.', '败于乌莱河，苏萨被毁。'), CU, CT, g('D', 'Rival kings set up by Assyria.', '亚述所立之诸王争立。'), SC)]
if A3:
    RT[LEL] = [CC(EC, le('C', 'no wars recorded.', '无战争记载。'), CU, CT, le('C', 'kings in a tentative order.', '诸王次序未定。'), SC),
                         CC(EC, le('C', 'Atta-hamiti-Inshushinak\'s campaigns.', '阿塔-哈米提-因舒希纳克之征战。'), CU, CT, le('C', 'kings in a tentative order.', '诸王次序未定。'), SC)]
RT[MAN] = [
    CC(EC, le('C', 'raided by Assyria and Urartu.', '为亚述与乌拉尔图所侵。'), le('C', 'no records of its own.', '无自身记载。'), CT, le('C', 'one king named.', '仅一王见名。'), SC),
    CC(g('B', 'Horses and cattle traded to Assyria.', '向亚述输出马匹与牛。'), g('B', 'A regional power between Assyria and Urartu.', '介于亚述与乌拉尔图之间之地区强国。'), CU, CT, GC, SC),
    CC(g('B', 'The horse trade with Assyria.', '与亚述之马匹贸易。'), g('C', 'Defeated by Sargon II and Ashurbanipal.', '为萨尔贡二世与亚述巴尼拔所败。'), g('B', 'The Ziwiye treasure and Qalaichi\'s glazed bricks.', '齐维耶宝藏与卡莱奇之釉砖。'), CT, GC, SC),
    CC(EC, g('D', 'Defeated by Scythians and the Medes.', '为斯基泰人与米底所败。'), CU, CT, GC, SC)]
RT[ELP] = [CC(g('C', 'Trade routes and cattle.', '商路与牛。'), g('C', 'Lost to Sennacherib.', '败于西拿基立。'), le('C', 'no records of its own.', '无自身记载。'), CT, le('C', 'two kings known.', '仅知两王。'), SC)]
ANS_G = CC(EC, g('B', 'Cyrus II defeated Astyages.', '居鲁士二世败阿斯提阿格斯。'), le('C', 'a royal seal and the Cyrus Cylinder\'s genealogy.', '一枚王印与居鲁士圆筒之谱系。'), CT, le('C', 'four kings known.', '仅知四王。'), SC)
if not A5:
    RT[ANS] = [ANS_G]
RSRC = {ASY: 'enwiki;' + CDL, NBE: 'enwiki;' + CDL, URA: 'enwiki;' + WHU, MED: 'enwiki;' + ACX, BAB: 'enwiki;' + CDL, NEL: 'enwiki;' + WHE, MAN: 'enwiki;' + IMA, ELP: 'enwiki;' + HEL}
for k, v in ((MBD, CDL), (RBL, CDL), (SSU, CDL), (LEL, WHE), (ANS, ICY)):
    if k:
        RSRC[k] = 'enwiki;' + v
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = [r for r in ph_rows(pid) if r[0] not in B2_PH]
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
if A5:
    rate(ph_rows(ACH)[0][0], ANS_G, 'enwiki;' + ICY)
if A6:   # the B2 phases -09 and -10 changed length: their ratings are re-set with the same grades (Duration recomputed)
    for sid in ('P00026-09', 'P00026-10'):
        old = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
        f = {k: old[k] for k in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
        f.update({k: old[k] for k in old if k.endswith(('_why_en', '_why_zh'))})
        d.set_rating(sid, source=old.get('source') or W, rated_on=old.get('rated_on') or DATE, **f)
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED + ([ACH] if A5 else []):
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
