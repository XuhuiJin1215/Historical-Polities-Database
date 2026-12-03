"""S245 — S3-G10-B6: Ireland's south and centre to 1603 (standards v1.57). Re-phases the Kingdom of Munster (P00198), the Kingdom
of Leinster (P00199), the Kingdom of Meath (Mide, P00247), Thomond (P00510) and the Kingdom of Desmond (P00511); adds the provincial
over-kingdom of Connacht (S239 R2 a); records Osraige (D3 a), Confederate Ireland (D4 a) and the lesser Irish kingdoms and lordships
(S239 C029); checks every legacy ruler row against the enwiki lists ("List of kings of Munster", "List of kings of Leinster", "List of
kings of Meath" with "Kings of Uisnech", "List of monarchs of Thomond", "List of monarchs of Desmond", "List of kings of Connacht") and,
where they reach, the annals in the CELT translations (Ulster, Tigernach, the Four Masters, Connacht) and the Dictionary of Irish and
National Biography (through search extracts); dated attributes, per-phase measures, events and ratings.
PROPOSED 2026-11-20 (S245). Report notes/sessions/2026-11-20-S245-G10-B6.md. Template: changes/S244_G10_B5.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Connacht's end: 'a' 1384 (on Ruaidrí mac Toirdelbaig's death "two lords were set up in Connacht", O Conchobair Donn and O Conchobair
     Ruad: a division of the kingship between heirs, which ends the parent polity; nominal end 1474, Feidlim Geancach, the last king
     recognised by both) | 'b' 1235 (Richard de Burgh's conquest of the province, as Ulaid ends at de Courcy's conquest, 1177).
  D2 Leinster's end: 'a' 1550 kept (Cathaoir mac Airt renounced the title of Mac Murchada at Dublin, 4 November 1550, after the
     surrender and regrant of 1543; nominal end 1603) | 'b' 1603 (the kings chosen in rebellion, Criomthann 1557–1582 and Domhnall
     Spáinneach 1595–1603, counted as reigning; the span ends with the Nine Years' War).
  D3 Osraige (S239 C021): 'a' recorded `filter` (a buffer kingdom between Munster and Leinster; Cerball mac Dúnlainge harried Leinster
     for decades but never held it, Donnchad mac Gilla Pátraic was king of Leinster for six years, 1033–1039: no 25 years of dependants,
     F3) | 'b' added c. 842–1103 by F3 (Cerball's dominance over Leinster from the 840s to 888 counted as dependants).
  D4 Confederate Ireland (S239 C093): 'a' recorded `i1` (a rival government that kept the order of the Kingdom of Ireland under Charles
     I and "never claimed to be an independent government"; S217 R3 a: governments that keep the existing state's name and order are
     phases of it, and the Kingdom of Ireland is itself recorded, X0972) | 'b' added 1642–1649 (its own assembly, constitution, courts,
     mint, armies and envoys over a frontier fixed by the Cessation of 1643: I3 under the v1.57 note).

Run from the repo root:  python changes/S245_G10_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S245')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
MUN, LEI, MEA, THO, DES = 'P00198', 'P00199', 'P00247', 'P00510', 'P00511'
ENG, CMW, BRE_X, AIL, DUB, ULA = 'P00487', 'P01429', 'X0993', 'P02079', 'P00347', 'P02078'
TAG = ('S3-G10-B6 (S245): ', 'S3-G10-B6（S245）：')

# ------------------------------------------------------------------ sources
CELT_AU, CELT_AC = 'celt_annals_ulster', 'celt_annals_connacht'          # added in S244
AFM, ATIG, DIB_MCM, NLI_CLA, DNB_KAV, HI_KIL, HI_LACY = ('celt_annals_four_masters', 'celt_annals_tigernach', 'dib_maccarthy_mor',
                                                         'nli_clancare_patent', 'dnb_kavanagh_cahir', 'historyireland_kilkenny',
                                                         'historyireland_de_lacy')
for args in [
        (AFM, 'Annals of the Four Masters (Annála Ríoghachta Éireann), translation by J. O\'Donovan, CELT: Corpus of Electronic Texts, University College Cork (read through search extracts, S245)',
         'https://celt.ucc.ie/published/T100005D/index.html', DATE,
         'Year-by-year entries for the kings of Connacht, Munster and Leinster, e.g. M1384.1 on the O\'Conor kings and the setting up of two lords in Connacht after Ruaidrí\'s death; M1375.2 Roscommon and Ballintober.'),
        (ATIG, 'The Annals of Tigernach, CELT: Corpus of Electronic Texts, University College Cork (read through a search extract, S245)',
         'https://celt.ucc.ie/published/T100002A/index.html', DATE,
         'Entry for the battle of Áth Senaig (738), naming Áed mac Colggen and Bran Becc mac Murchada as the two kings of Laigin who fell there.'),
        (DIB_MCM, 'Dictionary of Irish Biography, T. Clavin, "MacCarthy Mór, Donal" (October 2009; cited in and read through search extracts, S245)',
         'https://www.dib.ie/biography/maccarthy-mor-donal-a5138', DATE,
         'Donal MacCarthy Mór, knighted 1558, created Earl of Clancare and Baron Valentia on 24 June 1565; joined James fitz Maurice\'s rising and renounced the earldom (1569); died 1596.'),
        (NLI_CLA, 'National Library of Ireland, Sources database, MS UR 020060: "Queen Elizabeth\'s patent, in Latin, creating Donald McCarthy More, Earl of Clancare and Baron Valentia with McCarthy\'s oath of allegiance, June 24, 1565" (read through a search extract, S245)',
         'https://sources.nli.ie/Record/MS_UR_020060', DATE, 'The patent and oath of allegiance of 24 June 1565 (British Museum, Cotton MS Titus B. XIII).'),
        (DNB_KAV, 'Dictionary of National Biography (1885–1900), "Kavanagh, Cahir Mac Art" (Wikisource; read through search extracts, S245)',
         'https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Kavanagh,_Cahir_Mac_Art', DATE,
         'Lord of St Molyns, baron of Ballyann (d. 1554); in 1550 he surprised Ferns, and at a great council in Dublin on 4 November publicly renounced his title of Mac Murrough.'),
        (HI_KIL, 'History Ireland, "The Confederation of Kilkenny" (historyireland.com; read through a search extract, S245)', 'https://historyireland.com/?p=37316', DATE,
         'The Confederates\' seal "Pro Deo, rege et patria Hibernia unanimis"; Irish Catholic national identity compatible with loyalty to the crown; Charles I king of Ireland by an act of the Irish parliament.'),
        (HI_LACY, 'History Ireland, "\'Relentlessly striving for more\': Hugh de Lacy in Ireland" (historyireland.com; read through a search extract, S245)',
         'https://www.historyireland.com/relentlessly-striving-for-more-hugh-de-lacy-in-ireland/', DATE,
         'Henry II\'s speculative grant of Meath to Hugh de Lacy (1172); the Uí Máel Sechlainn kings had been superseded as rulers of Meath by Tigernán Ua Ruairc of Bréifne.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    n = abs((int(e) if e != '' else 2026) - int(s))
    if n < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    gap = en.startswith(('After a gap', 'After a dependency gap'))
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=('' if gap else TAG[0]) + en,
               note_zh=('' if gap else TAG[1]) + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20)
PL = lambda pid, lat, lon, qid, why='coordinates and QID from the English Wikipedia API (S245)': d.set_term('places', pid, lat=lat, lon=lon, wikidata=qid, source=W, reason=why)
PL('place.ferns', '52.59', '-6.4969', 'Q2096277')
PL('place.tara', '53.5775', '-6.6119', 'Q543155', 'coordinates and QID of the Hill of Tara from the English Wikipedia API (S245)')
PL('place.cork', '51.8972', '-8.47', 'Q36647')
PL('place.killarney', '52.0588', '-9.5072', 'Q623382')
d.set_term('places', 'place.clonroad', lat='52.85', lon='-8.98', source=W, reason='hand point at Clonroad, Ennis (the API has no coordinates for Clonroad) (S245)')
for pid, en, zh, nen, nzh, men, mzh, c, lat, lon, q in [
        ('place.cashel', 'Cashel', '卡舍尔', 'The Rock of Cashel, royal seat of the Eóganacht kings of Munster; given to the church in 1101', '卡舍尔岩，芒斯特之埃奥加纳赫特诸王之王座；1101年献予教会',
         'Rock of Cashel, County Tipperary', '卡舍尔岩（蒂珀雷里郡）', 'IRL', '52.52', '-7.89', 'Q1255597'),
        ('place.limerick', 'Limerick', '利默里克', 'Norse town taken by the Dál gCais; capital of the Ua Briain kings of Munster (from c. 1100)', '为达尔盖斯所取之北欧城镇；乌阿布里安诸王之芒斯特都城（约1100年起）',
         'Limerick', '利默里克', 'IRL', '52.6653', '-8.6238', 'Q133315'),
        ('place.dun_ailinne', 'Dún Ailinne', '敦艾林内', 'Royal site of the kings of Leinster (Knockaulin, County Kildare)', '伦斯特诸王之王家遗址（基尔代尔郡诺考林）',
         'Knockaulin, County Kildare', '诺考林（基尔代尔郡）', 'IRL', '53.115', '-6.775', 'Q524928'),
        ('place.uisnech', 'Uisnech', '乌斯内赫', 'The Hill of Uisneach, royal centre of the Clann Cholmáin kings of Mide', '乌斯内赫山，米德之科尔曼家族诸王之王家中心',
         'Hill of Uisneach, County Westmeath', '乌斯内赫山（韦斯特米斯郡）', 'IRL', '53.4886', '-7.5603', 'Q1292728'),
        ('place.rathcroghan', 'Cruachan', '克鲁阿汉', 'Rathcroghan, the royal site and inauguration place of the kings of Connacht', '拉斯克罗汉，康诺特诸王之王家遗址与即位地',
         'Rathcroghan, County Roscommon', '拉斯克罗汉（罗斯康芒郡）', 'IRL', '53.802', '-8.304', 'Q1009358'),
        ('place.tuam', 'Tuam', '蒂厄姆', 'Seat of Tairrdelbach Ua Conchobair and the archbishopric of Connacht (1152)', '泰尔德尔巴赫·乌阿孔霍拜尔之驻地与康诺特大主教座（1152年）',
         'Tuam', '蒂厄姆', 'IRL', '53.515', '-8.851', 'Q996691'),
        ('place.roscommon', 'Roscommon', '罗斯康芒', 'Centre of the King\'s Cantreds held by the Ó Conchobair kings after 1235', '1235年后奥孔霍拜尔诸王所领“国王五坎特雷德”之中心',
         'Roscommon', '罗斯康芒', 'IRL', '53.6333', '-8.1833', 'Q677631')]:
    d.add_term('places', id=pid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=c, lat=lat, lon=lon, wikidata=q, source=W)
KING = 'title.king'

# ------------------------------------------------------------------ 1. polity fields, names and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
d.set_polity(MUN, source=W, enwiki='Kingdom of Munster', wikidata='Q20973653')
d.set_polity(LEI, source=W, enwiki='Kingdom of Leinster', wikidata='Q4671762')
d.set_polity(MEA, source=W, enwiki='Kingdom of Meath', wikidata='Q2089487')
d.set_polity(THO, source=W, enwiki='Thomond', wikidata='Q1688151')
d.set_polity(DES, source=W, enwiki='Kingdom of Desmond', wikidata='Q904346')
d.add_name(MEA, 'alternative', 'Kingdom of Mide', '米德王国', source=W, note_en='Mide, "middle", the Irish name of the kingdom', note_zh='米德（Mide，意为“中部”），王国之爱尔兰语名')
d.add_name(THO, 'alternative', 'Kingdom of Thomond', '托蒙德王国', source=W, note_en='Tuadmumu, "North Munster"', note_zh='图阿德穆穆（Tuadmumu），意为“北芒斯特”')
d.add_name(DES, 'alternative', 'MacCarthy Mór kingdom', '大麦卡锡王国', source=W, note_en='Deasmhumhain, "South Munster", ruled by the MacCarthy Mór', note_zh='德斯沃安（Deasmhumhain），意为“南芒斯特”，由大麦卡锡统治')

ST(MUN, 1, (
    'The over-kingdom of Munster (Mumu), one of the provincial over-kingdoms (rí ruirech) of the law tracts (S239 R2 a). From Óengus mac Nad '
    'Froích, the first Christian king of Munster in the annals (c. 453); the earlier Eóganacht kings (Corc mac Luigthig, Nad Froích) are '
    'genealogical. Verifiable over-kings of all or most of Munster appear only from the early 7th century, so the 5th- and 6th-century kings '
    'are kings of Cashel in the first place (certainty disputed for the start). The kingship rotated among the Eóganacht branches until the Dál gCais '
    '(Mathgamain, 970; Brian Bóruma, 978–1014) and the Ua Briain, three of whom were high kings. Ends 1118: Toirdelbach Ua Conchobair divided '
    'Munster between the sons of Diarmait Ua Briain (Thomond, P00510) and Tadhg Mac Carthaigh (Desmond, P00511) by the Treaty of Glanmire; '
    'Cormac Mac Carthaigh\'s kingship of Munster (1127–1138) and the Ua Briain claims to 1194 are reigns in those kingdoms. Evidence tier A.'), (
    '芒斯特（穆穆）霸王国，法典所载省级霸王国（rí ruirech）之一（S239 R2 a）。始于编年史所载芒斯特首位基督徒国王奥恩古斯·麦克纳德弗罗伊赫（约453年）；更早之埃奥加纳赫特诸王'
    '（科尔克·麦克卢格塔赫、纳德弗罗伊赫）属谱系。可证统治芒斯特全境或大部之霸王始见于7世纪初，故5、6世纪诸王首先为卡舍尔之王（起始存疑）。王位于埃奥加纳赫特各支间轮替，'
    '至达尔盖斯（马斯加文，970年；布赖恩·博鲁，978—1014年）与乌阿布里安家族，其中三人为至高王。1118年终：泰尔德尔巴赫·乌阿孔霍拜尔依格兰迈尔条约将芒斯特分予迪亚尔米特·'
    '乌阿布里安诸子（托蒙德，P00510）与塔格·麦卡锡（德斯蒙德，P00511）；科马克·麦卡锡之芒斯特王位（1127—1138年）与乌阿布里安家族至1194年之主张属此二国之统治。证据等级A。'),
   W + ';' + CELT_AU, sp='circa', cert='probable')
ST(LEI, 1, (
    'The over-kingdom of the Laigin (S239 R2 a). From Crimthann mac Énnai of the Uí Cheinnselaig (d. 483); the earlier kings of the Book of '
    'Leinster are legendary. After the battle of Áth Senaig (738) the kingship rotated among the three Uí Dúnlainge septs of north Leinster for three '
    'centuries; Diarmait mac Máel na mBó (1042) brought it back to the Uí Cheinnselaig. Diarmait Mac Murchada, expelled in 1166, brought in the '
    'Anglo-Normans (1169–1171) and Strongbow held most of Leinster after him; the Mac Murchada Caomhánach kept a kingship in the hills of Carlow, '
    'Wexford and Wicklow with their own succession, forces and wars (Art Óg against Richard II, 1394–1399; I5), poorly recorded 1175–1282. D2 a, ends '
    '1550: after the clan\'s submission (1538) and the surrender and regrant of 1543 Cathaoir mac Airt, who had taken the title of Mac Murchada, '
    'publicly renounced it at a great council in Dublin (4 November 1550) and was made baron of Ballyann (1554), as Thomond (1543) and Desmond (1565) '
    'ended. Nominal end: 1603 (Domhnall Spáinneach, the last king chosen, in rebellion from 1595, submitted after the Nine Years\' War). Evidence tier A.'), (
    '拉金霸王国（S239 R2 a）。始于乌伊肯塞莱之克里蒙·麦克恩纳伊（483年卒）；《伦斯特书》中更早诸王属传说。阿特塞奈之役（738年）后王位于北伦斯特乌伊邓兰格三支间轮替三百年；'
    '迪亚尔米特·麦克马尔·纳·莫（1042年）使王位复归乌伊肯塞莱。1166年被逐之迪亚尔米特·麦克穆尔哈达引入盎格鲁-诺曼人（1169—1171年），其后斯特朗博据伦斯特大部；麦克穆尔哈达·'
    '卡瓦纳家族于卡洛、韦克斯福德与威克洛山地保持王位，自有继承、兵力与战争（小阿尔特抗理查二世，1394—1399年；I5），1175—1282年记载稀少。D2 a，1550年终：家族归顺（1538年）'
    '及1543年交出再授之后，曾取“麦克穆尔哈达”称号之卡希尔·麦克阿尔特于都柏林大会公开放弃此号（1550年11月4日），受封巴利安男爵（1554年），与托蒙德（1543年）、德斯蒙德'
    '（1565年）之终结同例。名义终止：1603年（末位所立之王多姆纳尔·斯帕因尼克，1595年起叛，九年战争后归顺）。证据等级A。'),
   W + ';' + DNB_KAV + ';' + ATIG, sp='circa', cert='probable')
ST(MEA, 1, (
    'Mide, the over-kingdom of the Southern Uí Néill in the middle of Ireland (S239 R2 a), ruled from Uisnech by the Clann Cholmáin. From Diarmait '
    'mac Cerbaill (king of Tara, d. c. 565) and his sons, the eponyms of the Clann Cholmáin (c. 550); the earlier kings of Uisnech of the Book of '
    'Leinster list (Conall Cremthainne, d. 480; Ardgal, d. 520; Maine, d. 538) rest on retrospective annal entries and are not entered. Its kings '
    'alternated with the Northern Uí Néill in the kingship of Tara (Máel Sechnaill I, Flann Sinna, Máel Sechnaill Mór). In the 11th and 12th '
    'centuries Mide was overrun and partitioned by the provincial kings and the Ua Ruairc of Bréifne. Ends 1172: Henry II granted Meath to Hugh '
    'de Lacy (March 1172), who killed Tigernán Ua Ruairc, then its effective ruler, at the Hill of Ward; the Ua Máel Sechlainn kept only West Mide. '
    'Nominal end: 1184 (Art Ua Máel Sechlainn, king of West Mide, killed). Evidence tier A.'), (
    '米德，爱尔兰中部南方乌伊尼尔之霸王国（S239 R2 a），由科尔曼家族自乌斯内赫统治。始于迪亚尔米特·麦克凯尔维尔（塔拉王，约565年卒）及其诸子，即科尔曼家族之名祖（约550年）；'
    '《伦斯特书》王表中更早之乌斯内赫诸王（科纳尔·克里姆坦，480年卒；阿德加尔，520年卒；梅恩，538年卒）仅见于追记之编年史条目，不予录入。其王与北方乌伊尼尔轮流为塔拉王'
    '（马尔·赛赫纳尔一世、弗兰·西纳、大马尔·赛赫纳尔）。11、12世纪米德屡为诸省之王与布雷夫尼之乌阿鲁艾尔克所侵占与分割。1172年终：亨利二世以米斯封休·德莱西（1172年3月），'
    '德莱西于沃德山杀当时之实际统治者提格南·乌阿鲁艾尔克；乌阿马尔·赛赫兰家族仅保西米德。名义终止：1184年（西米德王阿尔特·乌阿马尔·赛赫兰被杀）。证据等级A。'),
   W + ';' + HI_LACY + ';' + CELT_AU, sp='circa', cert='probable')
ST(THO, 1, (
    'Thomond (Tuadmumu), the Ua Briain kingdom of North Munster from the Treaty of Glanmire (1118), which divided Munster with Desmond; after 1118 '
    'the kings of Thomond and Desmond held the provincial rank of Munster between them (S239 R2 a). Its kings kept their own succession, forces and '
    'wars under the English lordship (I5): they defeated the de Clares at Dysert O\'Dea (1318) and confined the colony to Bunratty. Ends 1543: '
    'Murchadh Carrach Ó Briain, king from 1539 (1540 in his own article), surrendered the kingship to Henry VIII at Greenwich (1 July 1543) and was '
    'created Earl of Thomond and Baron Inchiquin (surrender and regrant). Evidence tier A.'), (
    '托蒙德（图阿德穆穆），乌阿布里安家族之北芒斯特王国，始于格兰迈尔条约（1118年）与德斯蒙德分割芒斯特；1118年后托蒙德与德斯蒙德诸王共享芒斯特之省级地位（S239 R2 a）。'
    '英格兰领主权下其国王仍保有自身继承、兵力与战争（I5）：于迪塞特奥迪败德克莱尔家族（1318年），使殖民者局促于邦拉蒂。1543年终：1539年（其本人条目作1540年）起为王之'
    '穆尔哈德·卡拉赫·奥布莱恩于格林尼治向亨利八世交出王位（1543年7月1日），受封托蒙德伯爵与英奇昆男爵（交出再授）。证据等级A。'),
   W + ';' + AFM, cert='certain')
ST(DES, 1, (
    'The MacCarthy Mór kingdom of South Munster (Deasmhumhain) from the Treaty of Glanmire (1118); with Thomond it held the provincial rank of Munster '
    '(S239 R2 a). After the Anglo-Norman settlement it shrank to Kerry and west Cork, but its kings kept their own succession, forces and wars '
    '(I5): Fínghin Mac Carthaigh defeated the Geraldines at Callann (1261). Ends 1565: Domhnall Mac Carthaigh Mór surrendered the kingship and was '
    'created Earl of Clancare and Baron Valentia by Elizabeth I (24 June 1565; surrender and regrant, as Thomond in 1543). Nominal end: 1596 (Domhnall\'s '
    'death; he had resumed the style of MacCarthy Mór in the rising of 1569). Evidence tier A.'), (
    '大麦卡锡家族之南芒斯特王国（德斯沃安），始于格兰迈尔条约（1118年）；与托蒙德共享芒斯特之省级地位（S239 R2 a）。盎格鲁-诺曼人定居后退缩至凯里与科克西部，但其国王仍保有'
    '自身继承、兵力与战争（I5）：芬根·麦卡锡于卡兰败杰拉尔丁家族（1261年）。1565年终：多纳尔·大麦卡锡交出王位，伊丽莎白一世封之为克兰卡尔伯爵与瓦伦西亚男爵（1565年6月24日；'
    '交出再授，同1543年之托蒙德）。名义终止：1596年（多纳尔卒；1569年起事时曾复称大麦卡锡）。证据等级A。'),
   W + ';' + DIB_MCM + ';' + NLI_CLA, cert='certain')

# ------------------------------------------------------------------ 2. add (S239 R2 a): the provincial over-kingdom of Connacht
def ADD(fields, spans, phases, src, why, codes='IRL'):
    base = {'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': codes, 'evidence_tier': 'A'}
    base.update(fields)
    return d.add_polity(fields=base, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
SP = lambda s, e, sp, ep, cert, src, en, zh: {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
                                             'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
CON_PH = [
    P(482, 622, 'Uí Fiachrach and Uí Briúin kings', '乌伊菲亚赫拉赫与乌伊布柳因诸王',
      'From Dauí Tenga Umai (c. 482): the kingship passed between the Uí Fiachrach and the Uí Briúin; Eógan Bél fell at Sligo (542), Áed mac Echach and Uatu mac Áedo, until Rogallach mac Uatach (622).',
      '自道伊·滕加·乌麦（约482年）起：王位于乌伊菲亚赫拉赫与乌伊布柳因间传递；欧根·贝尔战死于斯莱戈（542年），艾德·麦克埃哈赫与乌阿图·麦克艾多，至罗加拉赫·麦克乌阿塔赫（622年）止。'),
    P(622, 696, 'Rogallach and the kings of Aidne', '罗加拉赫与艾德内诸王',
      'From Rogallach mac Uatach (622), ancestor of the later Uí Briúin kings: Guaire Aidne of the Uí Fiachrach Aidne, celebrated for his generosity, Cenn Fáelad of the Uí Briúin Seóla, until Muiredach Muillethan (696).',
      '自后世乌伊布柳因诸王之祖罗加拉赫·麦克乌阿塔赫（622年）起：以慷慨著称之乌伊菲亚赫拉赫·艾德内之瓜伊雷·艾德内，乌伊布柳因·塞奥拉之肯·法埃拉德，至穆雷达赫·穆伊莱桑（696年）止。'),
    P(696, 796, 'Síl Muiredaig, Síl Cellaig and Síl Cathail', '穆雷达赫、塞拉赫与卡萨尔三支',
      'From Muiredach Muillethan (696): the kingship rotated among the branches of the Uí Briúin Aí, with Uí Fiachrach Muaidhe kings between them, until Muirgius mac Tommaltaig (796).',
      '自穆雷达赫·穆伊莱桑（696年）起：王位于乌伊布柳因·艾各支间轮替，间有乌伊菲亚赫拉赫·穆艾德之王，至穆尔吉乌斯·麦克托马尔泰（796年）止。'),
    P(796, 872, 'Síl Muiredaig ascendancy', '穆雷达赫支之优势',
      'From Muirgius mac Tommaltaig (796): the Síl Muiredaig secured the kingship; Norse raids on the western coasts and Lough Ree, until Conchobar mac Taidg Mór (872).',
      '自穆尔吉乌斯·麦克托马尔泰（796年）起：穆雷达赫支确立王位；北欧人袭西岸与里湖，至孔霍巴尔·麦克泰德·莫尔（872年）止。'),
    P(872, 967, 'Conchobar mac Taidg and his sons', '孔霍巴尔·麦克泰德及其诸子',
      'From Conchobar mac Taidg Mór (872), from whom the Ua Conchobair took their name: his sons and grandson held the kingship until Fergal Ua Ruairc of Bréifne (956–967) interrupted it, until Conchobar mac Taidg (967).',
      '自乌阿孔霍拜尔家族得名之孔霍巴尔·麦克泰德·莫尔（872年）起：其子孙相继为王，至布雷夫尼之弗加尔·乌阿鲁艾尔克（956—967年）中断之，至孔霍巴尔·麦克泰德（967年）止。'),
    P(967, 1106, 'Ua Conchobair and Ua Ruairc kings', '乌阿孔霍拜尔与乌阿鲁艾尔克诸王',
      'From Conchobar mac Taidg (967): the Ua Conchobair kings contested the province with the Ua Ruairc and the Ua Flaithbertaig; Áed in Gai Bernaig, Ruaidrí na Saide Buide, until Tairrdelbach Ua Conchobair (1106).',
      '自孔霍巴尔·麦克泰德（967年）起：乌阿孔霍拜尔诸王与乌阿鲁艾尔克、乌阿弗莱瑟泰争夺本省；缺口矛之艾德，黄猎犬之鲁艾德里，至泰尔德尔巴赫·乌阿孔霍拜尔（1106年）止。'),
    P(1106, 1186, 'Ua Conchobair high kings', '乌阿孔霍拜尔至高王',
      'From Tairrdelbach Ua Conchobair (1106): high king of Ireland, he partitioned Munster (1118) and Mide and built bridges and castles on the Shannon; Ruaidrí, the last high king (1166), submitted to Henry II by the Treaty of Windsor (1175), until his deposition (1186).',
      '自泰尔德尔巴赫·乌阿孔霍拜尔（1106年）起：其为爱尔兰至高王，分割芒斯特（1118年）与米德，于香农河上筑桥建堡；末代至高王鲁艾德里（1166年）依温莎条约向亨利二世称臣（1175年），至其被废（1186年）止。'),
    P(1186, 1235, 'Cathal Crobderg and the Anglo-Norman advance', '红手卡萨尔与盎格鲁-诺曼人之推进',
      'From Conchobar Máenmaige (1186): Cathal Carragh and Cathal Crobderg fought for the kingship with Anglo-Norman allies; King John granted Connacht to Richard de Burgh (1227), until his conquest of the province (1235).',
      '自孔霍巴尔·马恩迈耶（1186年）起：卡拉赫之卡萨尔与红手卡萨尔各借盎格鲁-诺曼盟友争夺王位；约翰王以康诺特授理查·德伯格（1227年），至其征服本省（1235年）止。'),
    P(1235, 1316, 'Kings of the King\'s Cantreds', '国王五坎特雷德之王',
      'From Richard de Burgh\'s conquest (1235): the Ó Conchobair kings held the King\'s Five Cantreds of north Roscommon and fought the colonists (Áed na nGall\'s victory at Áth an Chip, 1270), until the second battle of Athenry (1316).',
      '自理查·德伯格征服（1235年）起：奥孔霍拜尔诸王领罗斯康芒北部之国王五坎特雷德并与殖民者交战（外族之艾德胜于阿斯安基普，1270年），至第二次阿森赖之役（1316年）止。'),
    P(1316, 1384, 'Last kings of all Connacht', '统领全康诺特之末代诸王',
      'From the second battle of Athenry (1316), where Feidlim Ó Conchobair fell with Bruce\'s Irish allies: rival kings of the Ó Conchobair branches, Toirdelbach\'s long reign, Ruaidrí mac Toirdelbaig, until his death (1384) and the division of the kingship.',
      '自第二次阿森赖之役（1316年，费德利姆·奥孔霍拜尔与布鲁斯之爱尔兰盟友同战殁）起：奥孔霍拜尔各支之对立诸王，托尔德尔巴赫之长期统治，鲁艾德里·麦克托尔德尔拜，至其卒（1384年）及王位分立止。')]
CON = ADD({'name_en': 'Kingdom of Connacht', 'name_zh': '康诺特王国', 'enwiki': '', 'wikidata': '', 'founder_en': 'Dauí Tenga Umai', 'founder_zh': '道伊·滕加·乌麦'},
          [SP(482, 1384, 'circa', 'exact', 'probable', W + ';' + AFM + ';' + CELT_AC, (
              'S239 C023; R2 a. The over-kingdom of the Connachta west of the Shannon, one of the five "fifths" (cóiced), its king a provincial '
              'over-king (rí ruirech) under the law tracts, so it passes the filter (F2(a)). From Dauí Tenga Umai of the Uí Briúin (c. 482–500), the '
              'first king after Ailill Molt (d. 482), who is remembered chiefly as king of Tara; the earlier kings of the list (Amalgaid, Nath Í) are '
              'legendary. The kingship passed between the Uí Fiachrach and the branches of the Uí Briúin, then from Conchobar mac Taidg Mór (d. 882) '
              'to the Ua Conchobair, contested by the Ua Ruairc of Bréifne (recorded, X0993); Tairrdelbach and Ruaidrí Ua Conchobair were high '
              'kings. Richard de Burgh conquered the province (1235), but the Ó Conchobair kings held the King\'s Five Cantreds of north Roscommon '
              'with their own succession, forces and wars (I5; Áth an Chip, 1270; Athenry, 1316). D1 a, ends 1384: on Ruaidrí mac Toirdelbaig\'s '
              'death "two lords were set up in Connacht", Ó Conchobair Donn and Ó Conchobair Ruad, dividing the kingship and its lands between them '
              '(the division between heirs that ends a parent polity); their lordships are recorded (`filter`). Nominal end: 1474 (Feidlim '
              'Geancach, the last king recognised by both branches). No `enwiki` or QID: "Kingdom of Connacht" redirects to the king list and '
              '"Connacht" is the province. Evidence tier A.'), (
              'S239 C023；R2 a。香农河以西之康纳赫塔霸王国：五“分”（cóiced）之一，其王依法典为省级霸王（rí ruirech），故通过筛选（F2(a)）。始于乌伊布柳因之道伊·滕加·乌麦'
              '（约482—500年），即主要以塔拉王见称之艾利尔·莫尔特（482年卒）之后首王；王表中更早诸王（阿马尔盖德、纳斯·伊）属传说。王位于乌伊菲亚赫拉赫与乌伊布柳因各支间传递，'
              '自孔霍巴尔·麦克泰德·莫尔（882年卒）起归乌阿孔霍拜尔家族，与布雷夫尼之乌阿鲁艾尔克相争（另录，X0993）；泰尔德尔巴赫与鲁艾德里·乌阿孔霍拜尔为至高王。理查·德伯格'
              '征服本省（1235年），然奥孔霍拜尔诸王仍领罗斯康芒北部之国王五坎特雷德，自有继承、兵力与战争（I5；阿斯安基普，1270年；阿森赖，1316年）。D1 a，1384年终：鲁艾德里·'
              '麦克托尔德尔拜卒后“康诺特立二主”，即奥孔霍拜尔·多恩与奥孔霍拜尔·鲁阿德，分其王位与领地（继承人之分割终结母政权）；二领地另录（`filter`）。名义终止：1474年'
              '（两支共认之末王费德利姆·根卡赫）。无`enwiki`与QID：“Kingdom of Connacht”重定向至王表，“Connacht”为省份条目。证据等级A。'))],
          CON_PH, W + ';' + AFM + ';' + CELT_AC, 'Kingdom of Connacht c. 482–1384 (R2 a; D1 a)')
d.add_name(CON, 'alternative', 'Connaught', '康诺特', source=W, note_en='The older English spelling', note_zh='较旧之英语拼法')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(MUN, [P(453, 627, 'Eóganacht kings of Cashel', '卡舍尔之埃奥加纳赫特诸王',
           'Long phase: from Óengus mac Nad Froích (c. 453): the kingship of Cashel passed among the Eóganacht Chaisil, Glendamnach, Áine and Raithlind; the annals give little more than obits before Faílbe Flann (627).',
           '长阶段：自奥恩古斯·麦克纳德弗罗伊赫（约453年）起：卡舍尔王位于埃奥加纳赫特之卡希尔、格伦达姆纳赫、艾内与拉斯林各支间传递；法伊尔贝·弗兰（627年）之前编年史几乎仅记卒年。'),
         P(627, 721, 'Over-kings of Munster from Faílbe Flann', '自法伊尔贝·弗兰起之芒斯特霸王',
           'From Faílbe Flann (627), the first Eóganacht king to project power beyond Munster: Máenach, Cathal Cú-cen-máthair and Finguine, Cormac mac Ailello, until Cathal mac Finguine (721).',
           '自首位向芒斯特以外施展势力之埃奥加纳赫特国王法伊尔贝·弗兰（627年）起：迈纳赫、无母之犬卡萨尔与芬吉内，科马克·麦克艾莱罗，至卡萨尔·麦克芬吉内（721年）止。'),
         P(721, 847, 'Cathal mac Finguine to Feidlimid mac Crimthainn', '自卡萨尔·麦克芬吉内至费德利米德·麦克克里蒙',
           'From Cathal mac Finguine (721), who contested the high kingship with the Uí Néill (Terryglass, 737): the Áine and Glendamnach kings, Feidlimid mac Crimthainn\'s raids on Clonmacnoise and Mide, until his death (847).',
           '自与乌伊尼尔争夺至高王位之卡萨尔·麦克芬吉内（721年；特里格拉斯，737年）起：艾内与格伦达姆纳赫诸王，费德利米德·麦克克里蒙袭克朗麦克诺伊斯与米德，至其卒（847年）止。'),
         P(847, 970, 'Viking age and the later Eóganacht kings', '维京时代与晚期埃奥加纳赫特诸王',
           'From Ólchobar mac Cináeda (847): Norse towns at Limerick and Waterford, Osraige lost to Leinster\'s side (859), Cormac mac Cuilennáin killed at Belach Mugna (908), Cellachán Caisil, until Mathgamain of the Dál gCais (970).',
           '自奥尔霍巴尔·麦克基纳达（847年）起：利默里克与沃特福德之北欧城镇，奥斯雷吉脱离（859年），科马克·麦克库伊莱南战死于贝拉赫穆格纳（908年），卡舍尔之凯拉汉，至达尔盖斯之马斯加文（970年）止。'),
         P(970, 1014, 'Mathgamain and Brian Bóruma', '马斯加文与布赖恩·博鲁',
           'From Mathgamain mac Cennétig (970): the Dál gCais took Cashel and Limerick; Brian Bóruma, king of Munster from 978 and high king from 1002, until his death at Clontarf (1014).',
           '自马斯加文·麦克肯内蒂格（970年）起：达尔盖斯取卡舍尔与利默里克；布赖恩·博鲁978年起为芒斯特王，1002年起为至高王，至其战殁于克朗塔夫（1014年）止。'),
         P(1014, 1118, 'Ua Briain kings of Munster', '乌阿布里安家族之芒斯特诸王',
           'From Clontarf (1014): Dúngal of the Eóganacht, then Brian\'s son Donnchad and the Ua Briain high kings Toirdelbach and Muirchertach, who gave Cashel to the church (1101), until the Treaty of Glanmire (1118).',
           '自克朗塔夫之役（1014年）起：埃奥加纳赫特之邓加尔，继以布赖恩之子顿哈德及乌阿布里安至高王托尔德尔巴赫与穆尔赫塔赫（1101年以卡舍尔献予教会），至格兰迈尔条约（1118年）止。')],
   W + ';' + CELT_AU)
rp(LEI, [P(446, 595, 'Kings of the Laigin', '拉金诸王',
           'From Crimthann mac Énnai (c. 446): the kingship passed among the Uí Cheinnselaig, Uí Garrchon, Uí Dúnlainge and Uí Máil while the Uí Néill took the plains of Mide, until Brandub mac Echach (595).',
           '自克里蒙·麦克恩纳伊（约446年）起：王位于乌伊肯塞莱、乌伊加尔洪、乌伊邓兰格与乌伊马伊尔间传递，乌伊尼尔则取米德平原，至布兰杜布·麦克埃哈赫（595年）止。'),
         P(595, 738, 'Brandub to the battle of Áth Senaig', '自布兰杜布至阿特塞奈之役',
           'From Brandub mac Echach (595), victor over the high king at Dún Bolg (598): Uí Máil and Uí Dúnlainge kings, the victory over the Uí Néill at Almain (722), until Áth Senaig (738).',
           '自于敦博尔格（598年）败至高王之布兰杜布·麦克埃哈赫（595年）起：乌伊马伊尔与乌伊邓兰格诸王，阿尔曼之役胜乌伊尼尔（722年），至阿特塞奈之役（738年）止。'),
         P(738, 885, 'Uí Dúnlainge rotation', '乌伊邓兰格轮替',
           'From Áth Senaig (738): the kingship rotated among the Uí Fáeláin, Uí Muiredaig and Uí Dúnchada; Norse Dublin founded (841) and Cerball of Osraige\'s pressure on Leinster, until Cerball mac Muirecáin (885).',
           '自阿特塞奈之役（738年）起：王位于乌伊法伊兰、乌伊穆雷代与乌伊邓哈达间轮替；北欧人建都柏林（841年），奥斯雷吉之凯尔瓦尔施压伦斯特，至凯尔瓦尔·麦克穆雷坎（885年）止。'),
         P(885, 1014, 'Uí Dúnlainge kings to Clontarf', '至克朗塔夫之役之乌伊邓兰格诸王',
           'From Cerball mac Muirecáin (885): the kings allied with and against Norse Dublin and Brian Bóruma (Glenmama, 999), until Máel Mórda fell at Clontarf (1014).',
           '自凯尔瓦尔·麦克穆雷坎（885年）起：诸王时而联合、时而对抗北欧都柏林与布赖恩·博鲁（格伦马马，999年），至马尔·莫尔达战殁于克朗塔夫（1014年）止。'),
         P(1014, 1042, 'Last Uí Dúnlainge kings', '末代乌伊邓兰格诸王',
           'From Clontarf (1014): Uí Muiredaig and Uí Fáeláin kings, Donnchad mac Gilla Pátraic of Osraige (1033–1039), until Diarmait mac Máel na mBó (1042).',
           '自克朗塔夫之役（1014年）起：乌伊穆雷代与乌伊法伊兰诸王，奥斯雷吉之顿哈德·麦克吉拉帕特里克（1033—1039年），至迪亚尔米特·麦克马尔·纳·莫（1042年）止。'),
         P(1042, 1171, 'Uí Cheinnselaig kings', '乌伊肯塞莱诸王',
           'From Diarmait mac Máel na mBó (1042), who took Dublin (1052) and claimed the high kingship: his descendants, Diarmait Mac Murchada\'s expulsion (1166) and return with the Anglo-Normans (1169–1171), until his death (1171).',
           '自取都柏林（1052年）并争至高王位之迪亚尔米特·麦克马尔·纳·莫（1042年）起：其后裔，迪亚尔米特·麦克穆尔哈达被逐（1166年）及偕盎格鲁-诺曼人复归（1169—1171年），至其卒（1171年）止。'),
         P(1171, 1282, 'Mac Murchada kings under the lordship', '领主权下之麦克穆尔哈达诸王',
           'From Diarmait\'s death (1171): Strongbow and the Marshals held Leinster; Domhnall Caomhánach and his descendants kept a kingship in the south-east, poorly recorded, until Muiris mac Muirchertaig (1282).',
           '自迪亚尔米特卒（1171年）起：斯特朗博与马歇尔家族据伦斯特；卡瓦纳之多纳尔及其后裔于东南保持王位，记载稀少，至穆伊里斯·麦克穆尔赫塔赫（1282年）止。'),
         P(1282, 1375, 'Revival of the Leinster kingship', '伦斯特王位之复兴',
           'From Muiris mac Muirchertaig (1282): the kings recovered land in Carlow and Wexford and took black rent from the colony; Art Mór, until Art Óg (1375).',
           '自穆伊里斯·麦克穆尔赫塔赫（1282年）起：诸王于卡洛与韦克斯福德收复土地，向殖民地征收“黑租”；大阿尔特，至小阿尔特（1375年）止。'),
         P(1375, 1478, 'Art Óg and Donnchadh', '小阿尔特与顿哈德',
           'From Art Óg Mac Murchadha Caomhánach (1375): his wars against Richard II\'s expeditions (1394–1395, 1399) and the Pale; his son Donnchadh\'s long reign, until 1478.',
           '自小阿尔特·麦克穆尔哈达·卡瓦纳（1375年）起：其抗击理查二世之远征（1394—1395、1399年）与佩尔区之战；其子顿哈德久任，至1478年止。'),
         P(1478, 1550, 'Last kings of Leinster', '伦斯特末代诸王',
           'From Muircheartach mac Donnchadh (1478): short reigns under Kildare\'s ascendancy, the submission of 1538 and the surrender and regrant (1543), until Cathaoir mac Airt renounced the title (1550).',
           '自穆尔赫塔赫·麦克顿哈德（1478年）起：基尔代尔家族优势下之短促统治，1538年归顺与交出再授（1543年），至卡希尔·麦克阿尔特放弃称号（1550年）止。')],
   W + ';' + ATIG + ';' + DNB_KAV)
rp(MEA, [P(550, 743, 'Early kings of Uisnech', '早期乌斯内赫诸王',
           'Long phase: from Diarmait mac Cerbaill and his sons (c. 550): the Clann Cholmáin kings at Uisnech, known mainly from obits and the Book of Leinster list; no turning point in the sources before Domnall Midi (743).',
           '长阶段：自迪亚尔米特·麦克凯尔维尔及其诸子（约550年）起：乌斯内赫之科尔曼家族诸王，主要见于卒年记载与《伦斯特书》王表；史料中至多姆纳尔·米迪（743年）前无转折。'),
         P(743, 862, 'Clann Cholmáin kings of Tara', '科尔曼家族之塔拉诸王',
           'From Domnall Midi (743), the first Clann Cholmáin king of Tara: Donnchad Midi, Máel Ruanaid and Máel Sechnaill I, who fought the Norse and took the hostages of Munster, until his death (862).',
           '自科尔曼家族首位塔拉王多姆纳尔·米迪（743年）起：顿哈德·米迪，马尔·鲁阿纳德与抗击北欧人、取芒斯特人质之马尔·赛赫纳尔一世，至其卒（862年）止。'),
         P(862, 944, 'Flann Sinna and Donnchad Donn', '弗兰·西纳与顿哈德·顿',
           'From Lorcán mac Cathail (862): Flann Sinna, king of Tara, who defeated Munster at Belach Mugna (908) and built the Cross of the Scriptures at Clonmacnoise; Donnchad Donn, until his death (944).',
           '自洛尔坎·麦克卡萨尔（862年）起：塔拉王弗兰·西纳于贝拉赫穆格纳败芒斯特（908年）并于克朗麦克诺伊斯立经文十字架；顿哈德·顿，至其卒（944年）止。'),
         P(944, 1022, 'From Óengus to Máel Sechnaill Mór', '自恩古斯至大马尔·赛赫纳尔',
           'From Óengus mac Donnchada (944): short reigns, then Máel Sechnaill Mór, who took Dublin after Tara (980), yielded the high kingship to Brian (1002) and resumed it after Clontarf, until his death (1022).',
           '自恩古斯·麦克顿哈达（944年）起：短促诸王，继以大马尔·赛赫纳尔：塔拉之役（980年）后取都柏林，让至高王位于布赖恩（1002年），克朗塔夫之役后复位，至其卒（1022年）止。'),
         P(1022, 1172, 'Ua Máel Sechlainn kings', '乌阿马尔·赛赫兰诸王',
           'Long phase: from Máel Sechnaill Got (1022): Mide overrun and partitioned by the provincial kings (1094, 1105, 1144, 1150), Murchad\'s long reign, Tigernán Ua Ruairc\'s hold, until Hugh de Lacy\'s grant (1172).',
           '长阶段：自马尔·赛赫纳尔·戈特（1022年）起：米德屡为诸省之王侵占与分割（1094、1105、1144、1150年），穆尔哈德久任，提格南·乌阿鲁艾尔克据之，至休·德莱西受封（1172年）止。')],
   W + ';' + HI_LACY)
rp(THO, [P(1118, 1194, 'Ua Briain kings of North Munster', '乌阿布里安家族之北芒斯特诸王',
           'From the Treaty of Glanmire (1118): Conchobar and Toirdelbach Ua Briain, defeated by Leinster and Connacht at Móin Mhór (1151); Domnall Mór, who submitted to Henry II (1171) and founded Limerick\'s cathedral, until his death (1194).',
           '自格兰迈尔条约（1118年）起：孔霍巴尔与托尔德尔巴赫·乌阿布里安，于莫因沃尔为伦斯特与康诺特所败（1151年）；向亨利二世称臣（1171年）并建利默里克主教座堂之大多纳尔，至其卒（1194年）止。'),
         P(1194, 1317, 'Succession wars and the de Clares', '继承之战与德克莱尔家族',
           'From Muircheartach Dall (1194): Limerick lost to the colonists, the Clann Tadhg and Clann Briain Ruadh at war, Thomas de Clare\'s grant of Thomond (1276) and the Caithréim Thoirdhealbhaigh wars, until Muircheartach (1317).',
           '自盲眼穆尔赫塔赫（1194年）起：利默里克失于殖民者，塔格支与鲁阿德布赖恩支交战，托马斯·德克莱尔受封托蒙德（1276年）及《托尔德尔巴赫之胜》所记诸战，至穆尔赫塔赫（1317年）止。'),
         P(1317, 1459, 'Clann Tadhg kings after Dysert O\'Dea', '迪塞特奥迪之役后之塔格支诸王',
           'From Muircheartach (1317): the de Clares destroyed at Dysert O\'Dea (1318) and Bunratty abandoned; Brian Sreamhach, Conchobhar and the sons of Brian, until Tadhg an Chomhaid (1459).',
           '自穆尔赫塔赫（1317年）起：德克莱尔家族覆没于迪塞特奥迪（1318年），弃邦拉蒂；斯雷瓦赫之布赖恩、科诺霍瓦尔与布赖恩诸子，至塔格·安·霍瓦伊德（1459年）止。'),
         P(1459, 1543, 'Late kings to the surrender', '至交出王位之晚期诸王',
           'From Tadhg an Chomhaid (1459), who raided across the Shannon into Ormond and Leinster: Conchobhar na Srona and Toirdhealbhach Donn, the bridge at O\'Brien\'s Bridge, until the surrender of 1543.',
           '自越香农河袭奥蒙德与伦斯特之塔格·安·霍瓦伊德（1459年）起：大鼻科诺霍瓦尔与褐发托尔德赫尔瓦赫，奥布莱恩桥之桥，至1543年交出王位止。')],
   W + ';' + AFM)
rp(DES, [P(1118, 1185, 'Mac Carthaigh kings of South Munster', '麦卡锡家族之南芒斯特诸王',
           'From the Treaty of Glanmire (1118): Tadhg and Cormac Mac Carthaigh, king of Munster (1127–1138) and builder of Cormac\'s Chapel at Cashel; Diarmait Mór, who submitted to Henry II (1171), until his death (1185).',
           '自格兰迈尔条约（1118年）起：塔格与科马克·麦卡锡（1127—1138年为芒斯特王，建卡舍尔科马克礼拜堂）；向亨利二世称臣（1171年）之大迪亚尔马特，至其卒（1185年）止。'),
         P(1185, 1262, 'Desmond under Anglo-Norman pressure', '盎格鲁-诺曼压力下之德斯蒙德',
           'From Domnall Mór (1185): Cork and the Lee valley lost to the colonists and the kings pushed into Kerry and west Cork; Fínghin\'s victory over the Geraldines at Callann (1261), until Domnall Ruad (1262).',
           '自大多纳尔（1185年）起：科克与利河谷失于殖民者，诸王退入凯里与科克西部；芬根于卡兰胜杰拉尔丁家族（1261年），至红多纳尔（1262年）止。'),
         P(1262, 1390, 'MacCarthy Mór in Kerry and west Cork', '凯里与科克西部之大麦卡锡',
           'From Domnall Ruad (1262): the MacCarthy Mór ruled from the Lakes of Killarney beside the earls of Desmond; the MacCarthy Reagh of Carbery and the MacCarthy of Muskerry became lords of their own, until Tadhg na Mainistreach (1390).',
           '自红多纳尔（1262年）起：大麦卡锡于基拉尼湖区统治，与德斯蒙德伯爵并立；卡伯里之红麦卡锡与马斯克里之麦卡锡自成领主，至修院之塔格（1390年）止。'),
         P(1390, 1508, 'Tadhg na Mainistreach to Domnall', '自修院之塔格至多纳尔',
           'From Tadhg na Mainistreach (1390): the abbey of Muckross founded, the kings under the shadow of the Geraldine earls of Desmond, until Cormac Ladhrach and Tadhg na Leamhna disputed the kingship (1508).',
           '自修院之塔格（1390年）起：建马克罗斯修道院，诸王处杰拉尔丁德斯蒙德伯爵之荫蔽下，至科马克·拉赫拉赫与塔格·纳·廖纳争夺王位（1508年）止。'),
         P(1508, 1565, 'Last kings of Desmond', '德斯蒙德末代诸王',
           'From Cormac Ladhrach (1508): Domhnall an Druiminin and Domhnall Mac Carthaigh, knighted (1558), until his creation as Earl of Clancare (1565).',
           '自科马克·拉赫拉赫（1508年）起：多纳尔·安·德鲁伊明宁与受封骑士（1558年）之多纳尔·麦卡锡，至其受封克兰卡尔伯爵（1565年）止。')],
   W + ';' + DIB_MCM)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked against the enwiki lists and, where they reach, the annals)
LEGACY = [MUN, LEI, MEA, THO, DES]
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in LEGACY for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='certain', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    if ep is None:
        ep = 'exact' if e != '' else ''
    if s == '':
        sp = ''
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, RIV = 'monarch', 'rival_claimant'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, s, e, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        ro = kw.pop('role', MON)
        R(pid, rid, kw.pop('en', None), kw.pop('zh', None), s, e, KING, ro, cert=cert, x_en=xe, x_zh=xz, src=kw.pop('src', src), lst=lst,
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
def NEW(pid, rows, src, lst):
    for x in rows:
        en, zh, s, e, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        ro = kw.pop('role', MON)
        R(pid, None, en, zh, s, e, KING, ro, cert=cert, x_en=xe, x_zh=xz, src=kw.pop('src', src), lst=lst,
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C, PR, DI = 'certain', 'probable', 'disputed'
CI = {'sp': 'circa'}
CE = {'sp': 'circa', 'ep': 'circa'}
OB = ('obit in the annals', '编年史记其卒年')

# ---- Munster: all 54 legacy rows match "List of kings of Munster" (wikitext tables by kindred); two corrected
LMU = ('enwiki "List of kings of Munster"', '英文维基“芒斯特国王列表”')
SMU = W + ';' + CELT_AU
RUN(MUN, [
    ('R003860', 453, 489, PR, 'Eóganacht Chaisil; the first Christian king of Munster in the annals; obit 489 (Battle of Cell Osnadh)', '卡希尔支；编年史所载芒斯特首位基督徒国王；489年卒（凯尔奥斯纳德之役）', CI),
    ('R003861', 489, 500, PR, 'son of Óengus', '奥恩古斯之子'),
    ('R003862', 500, 522, PR, 'Eóganacht Glendamnach; son of Óengus', '格伦达姆纳赫支；奥恩古斯之子'),
    ('R003863', 522, 542, PR, '', ''),
    ('R003864', 542, 577, PR, '', ''),
    ('R003865', 577, 582, PR, 'Eóganacht Airthir Cliach', '艾尔希尔克利阿赫支'),
    ('R003866', 577, 596, DI, 'a possible king only (the list marks him "possible")', '仅为可能之王（列表注“possible”）'),
    ('R003867', 582, 588, PR, 'Eóganacht Raithlind', '拉斯林支'),
    ('R003868', 596, 601, PR, 'Eóganacht Áine; joint king with his brother Garbán', '艾内支；与其兄弟加尔班共治'),
    ('R003869', 596, 601, PR, 'joint king with his brother Amalgaid', '与其兄弟阿马尔盖德共治'),
    ('R003870', 601, 618, PR, 'Eóganacht Chaisil (Cenél Fíngin)', '卡希尔支（芬根支）'),
    ('R003871', 618, 618, DI, 'Eóganacht Locha Léin', '莱恩湖支'),
    ('R003872', 618, 627, PR, '', ''),
    ('R003873', 627, 639, PR, 'Clann Faílbe, ancestors of the Mac Carthaigh', '法伊尔贝支，麦卡锡家族之祖'),
    ('R003874', 639, 641, PR, '', ''),
    ('R003875', 641, 661, PR, '', ''),
    ('R003876', 661, 665, PR, '', ''),
    ('R003877', 665, 678, PR, '', ''),
    ('R003878', 678, 696, PR, '', ''),
    ('R003879', 696, 701, PR, '', ''),
    ('R003880', 701, 712, PR, '', ''),
    ('R003881', 712, 721, PR, '', ''),
    ('R003882', 721, 742, C, 'contested the high kingship with the Uí Néill; obit 742', '与乌伊尼尔争夺至高王位；742年卒'),
    ('R003883', 742, 769, PR, '', ''),
    ('R003884', 769, 786, PR, '', ''),
    ('R003885', 786, 805, PR, '', ''),
    ('R003886', 805, 820, PR, '', ''),
    ('R003887', 820, 847, C, 'died 28 August 847', '847年8月28日卒'),
    ('R003888', 847, 851, PR, '', ''),
    ('R003889', 851, 853, PR, '', ''),
    ('R003890', 853, 859, PR, '', ''),
    ('R003891', 859, 872, PR, '', ''),
    ('R003892', 872, 888, PR, '', ''),
    ('R003893', 888, 895, PR, '', ''),
    ('R003894', 895, 902, PR, '', ''),
    ('R003895', 902, 908, C, 'bishop-king; killed at Belach Mugna (908)', '主教兼国王；战死于贝拉赫穆格纳（908年）'),
    ('R003896', 908, 944, PR, 'of the Múscraige; abbot of Inis Cathaig', '属穆斯克赖耶；伊尼斯卡赫修道院长'),
    ('R003897', 944, 944, DI, 'the end of his reign is not known (the list gives "944–")', '其统治终年不详（列表作“944—”）'),
    ('R003898', 935, 954, PR, 'corrected: the list gives only his death (954); first recorded attacking Clonmacnoise (936)', '已更正：列表仅记其卒（954年）；首见于攻克朗麦克诺伊斯（936年）', CI),
    ('R003899', 954, 957, PR, '', ''),
    ('R003900', 957, 959, PR, 'Eóganacht Raithlind', '拉斯林支'),
    ('R003901', 959, 961, PR, '', ''),
    ('R003902', 959, 963, PR, 'son of Cellachán Caisil', '卡舍尔之凯拉汉之子'),
    ('R003903', 959, 970, PR, 'Eóganacht Raithlind; first reign', '拉斯林支；首次在位'),
    ('R003904', 970, 976, C, 'Dál gCais; took Cashel; killed 976', '达尔盖斯；取卡舍尔；976年被杀'),
    ('R003905', 976, 978, PR, 'second reign; killed by Brian at Belach Lechta (978)', '第二次在位；于贝拉赫莱赫塔为布赖恩所杀（978年）'),
    ('R003906', 978, 1014, C, 'high king from 1002; killed at Clontarf, 23 April 1014', '1002年起为至高王；1014年4月23日战殁于克朗塔夫', 'Brian Boru', '布赖恩·博鲁'),
    ('R003907', 1014, 1025, PR, 'Eóganacht Chaisil', '卡希尔支'),
    ('R003908', 1025, 1063, C, 'son of Brian; deposed 1063, died in Rome 1064', '布赖恩之子；1063年被废，1064年卒于罗马'),
    ('R003909', 1063, 1086, C, 'high king (with opposition)', '至高王（有对抗）'),
    ('R003910', 1086, 1114, C, 'high king (with opposition); deposed by his brother Diarmait when ill (1114)', '至高王（有对抗）；病时为其弟迪亚尔米特所废（1114年）'),
    ('R003911', 1114, 1118, C, 'died at Cork (1118)', '卒于科克（1118年）'),
    ('R003912', 1118, 1118, PR, 'son of Murchad mac Donnchada; killed at Glanmire', '穆尔哈德·麦克顿哈达之子；战死于格兰迈尔'),
    ('R003913', 1118, 1118, PR, 'restored in 1118 after the partition; died 1119 (reign continued in Thomond)', '1118年分割后复位；1119年卒（其后统治属托蒙德）')],
    SMU, LMU)

# ---- Leinster: 68 legacy rows; 21 added from "List of kings of Leinster" and the annals; Diarmait Mac Murchada's two reigns as two rows
LLE = ('enwiki "List of kings of Leinster"', '英文维基“伦斯特国王列表”')
SLE = W + ';' + CELT_AU
RUN(LEI, [
    ('R003914', 446, 483, PR, 'Uí Cheinnselaig; obit 483', '乌伊肯塞莱；483年卒', CI),
    ('R003915', 483, 485, PR, 'Uí Garrchon', '乌伊加尔洪'),
    ('R003916', 485, 495, PR, '', ''),
    ('R003917', 495, 527, PR, 'Uí Dúnlainge', '乌伊邓兰格'),
    ('R003918', 527, 535, PR, '', ''),
    ('R003919', 535, 546, PR, '', ''),
    ('R003920', 546, 576, PR, '', ''),
    ('R003921', 576, 592, PR, 'the list gives his death as 639, after his reign', '列表记其卒于639年，在退位之后'),
    ('R003922', 592, 595, PR, 'Uí Máil', '乌伊马伊尔'),
    ('R003923', 595, 605, C, 'defeated the high king Áed mac Ainmuirech at Dún Bolg (598)', '于敦博尔格败至高王艾德·麦克艾因穆雷赫（598年）'),
    ('R003924', 605, 624, PR, '', ''),
    ('R003925', 624, 633, PR, '', ''),
    ('R003926', 633, 656, PR, 'first reign', '首次在位'),
    ('R003927', 656, 656, DI, '', ''),
    ('R003928', 656, 666, PR, 'second reign', '第二次在位'),
    ('R003929', 666, 680, PR, '', ''),
    ('R003930', 680, 693, PR, '', ''),
    ('R003931', 693, 715, PR, '', ''),
    ('R003932', 715, 727, C, 'victor over the Uí Néill at Almain (722)', '于阿尔曼胜乌伊尼尔（722年）'),
    ('R003933', 727, 728, PR, '', ''),
    ('R003934', 728, 738, PR, 'Uí Fáeláin', '乌伊法伊兰'),
    ('R003935', 738, 760, PR, 'Uí Muiredaig', '乌伊穆雷代'),
    ('R003936', 760, 776, PR, 'Uí Dúnchada', '乌伊邓哈达'),
    ('R003937', 776, 785, PR, '', ''),
    ('R003938', 785, 795, PR, '', ''),
    ('R003939', 795, 808, PR, '', ''),
    ('R003940', 808, 818, PR, '', ''),
    ('R003941', 818, 829, PR, '', ''),
    ('R003942', 829, 834, PR, '', ''),
    ('R003943', 834, 838, PR, '', ''),
    ('R003944', 838, 851, PR, '', ''),
    ('R003945', 851, 854, PR, '', ''),
    ('R003946', 854, 862, PR, '', ''),
    ('R003947', 862, 863, PR, '', ''),
    ('R003948', 863, 869, PR, '', ''),
    ('R003949', 869, 871, PR, 'killed by the Norse of Dublin (871)', '为都柏林北欧人所杀（871年）'),
    ('R003950', 871, 884, PR, '', ''),
    ('R003951', 884, 885, PR, '', ''),
    ('R003952', 885, 909, PR, '', ''),
    ('R003953', 909, 917, PR, '', ''),
    ('R003954', 917, 942, PR, '', ''),
    ('R003955', 942, 943, PR, '', ''),
    ('R003956', 943, 947, PR, '', ''),
    ('R003957', 947, 958, PR, '', ''),
    ('R003958', 958, 966, PR, '', ''),
    ('R003959', 966, 972, PR, '', ''),
    ('R003960', 972, 978, PR, '', ''),
    ('R003961', 978, 984, PR, '', ''),
    ('R003962', 984, 1003, PR, '', ''),
    ('R003963', 1003, 1014, C, 'killed at Clontarf (1014)', '战殁于克朗塔夫（1014年）'),
    ('R003964', 1018, 1024, PR, '', ''),
    ('R003965', 1024, 1033, PR, '', ''),
    ('R003966', 1033, 1039, C, 'king of Osraige, king of Leinster 1033–1039 (Annals of Tigernach: "champion of Ireland")', '奥斯雷吉王，1033—1039年为伦斯特王（《蒂格纳赫编年史》称“爱尔兰之勇士”）'),
    ('R003967', 1039, 1042, PR, '', ''),
    ('R003968', 1042, 1072, C, 'Uí Cheinnselaig; took Dublin (1052); his son Murchad (d. 1070) ruled Dublin and acted as king in Leinster; died 7 February 1072', '乌伊肯塞莱；取都柏林（1052年）；其子穆尔哈德（1070年卒）统都柏林并于伦斯特行王事；1072年2月7日卒'),
    ('R003969', 1075, 1089, PR, '', ''),
    ('R003970', 1126, 1166, C, 'first reign; expelled by Ruaidrí Ua Conchobair and Tigernán Ua Ruairc (1166)', '首次在位；为鲁艾德里·乌阿孔霍拜尔与提格南·乌阿鲁艾尔克所逐（1166年）'),
    ('R003971', 1171, 1175, PR, 'son of Diarmait; recognised by the Anglo-Normans as king of the Irish of Leinster', '迪亚尔米特之子；盎格鲁-诺曼人承认其为伦斯特爱尔兰人之王'),
    ('R003972', 1282, 1314, PR, '', ''),
    ('R003973', 1354, 1362, PR, 'Art Mór; the list repeats him in 1369–1375 in error', '大阿尔特；列表误于1369—1375年重列'),
    ('R003974', 1375, 1417, C, 'fought Richard II\'s expeditions (1394–1395, 1399)', '抗理查二世之远征（1394—1395、1399年）'),
    ('R003975', 1417, 1478, PR, '', ''),
    ('R003976', 1478, 1512, PR, '', ''),
    ('R003977', 1512, 1517, PR, '', ''),
    ('R003978', 1517, 1523, PR, '', ''),
    ('R003979', 1523, 1531, PR, '', ''),
    ('R003980', 1531, 1547, PR, '', ''),
    ('R023989', 1547, 1550, PR, 'took the title of Mac Murchada; renounced it at Dublin, 4 November 1550 (not in the list; DNB "Kavanagh, Cahir Mac Art")', '取“麦克穆尔哈达”称号；1550年11月4日于都柏林放弃（列表未载；《国家传记词典》“卡瓦纳，卡希尔·麦克阿尔特”）', {'src': W + ';' + DNB_KAV})],
    SLE, LLE)
NEW(LEI, [
    ('Bran Becc mac Murchada', '布兰·贝克·麦克穆尔哈达', 738, 738, PR, 'Uí Dúnlainge; fell at Áth Senaig (738)', '乌伊邓兰格；战殁于阿特塞奈（738年）', {'src': SLE + ';' + ATIG}),
    ('Áed mac Colggen', '艾德·麦克科尔根', 738, 738, PR, 'Uí Cheinnselaig; probably the main king in 738; fell at Áth Senaig', '乌伊肯塞莱；738年或为主王；战殁于阿特塞奈', {'src': SLE + ';' + ATIG}),
    ('Dúnlaing mac Túathail', '邓兰·麦克图阿萨尔', 1014, 1014, PR, 'Uí Muiredaig', '乌伊穆雷代'),
    ('Donncuan mac Dúnlainge', '顿库安·麦克邓兰格', 1014, 1016, PR, '', ''),
    ('Bran mac Máel Mórda', '布兰·麦克马尔·莫尔达', 1016, 1018, PR, 'Uí Fáeláin; blinded and deposed (1018)', '乌伊法伊兰；遭刺瞎并被废（1018年）'),
    ('Domnall mac Murchada', '多姆纳尔·麦克穆尔哈达', 1072, 1075, PR, 'grandson of Diarmait mac Máel na mBó', '迪亚尔米特·麦克马尔·纳·莫之孙'),
    ('Énna mac Diarmata', '恩纳·麦克迪亚尔马塔', 1089, 1092, PR, '', ''),
    ('Diarmait mac Énna', '迪亚尔米特·麦克恩纳', 1092, 1098, PR, '', ''),
    ('Donnchad mac Murchada', '顿哈德·麦克穆尔哈达', 1098, 1115, PR, 'killed by the Norse of Dublin (1115)', '为都柏林北欧人所杀（1115年）'),
    ('Conchobar mac Congalaig Ua Conchobair', '孔霍巴尔·麦克孔加莱·乌阿孔霍拜尔', 1115, 1115, DI, 'of the Uí Failge', '属乌伊法尔吉'),
    ('Diarmait mac Énna meic Murchada', '迪亚尔米特·麦克恩纳·麦克穆尔哈达', 1115, 1117, PR, '', ''),
    ('Énna mac Donnchada meic Murchada', '恩纳·麦克顿哈达·麦克穆尔哈达', 1117, 1126, PR, 'brother of Diarmait Mac Murchada', '迪亚尔米特·麦克穆尔哈达之兄'),
    ('Diarmait Mac Murchada', '迪亚尔米特·麦克穆尔哈达', 1169, 1171, C, 'second reign, restored with Strongbow\'s Anglo-Normans; died at Ferns (1171)', '第二次在位，借斯特朗博之盎格鲁-诺曼人复位；卒于芬斯（1171年）'),
    ('Muirchertach mac Domhnaill Óig Mac Murchada Caomhánach', '穆尔赫塔赫·麦克小多纳尔·麦克穆尔哈达·卡姆哈纳赫', '', 1282, PR, 'killed at Arklow with his brother Art (1282); the start of his reign is not known', '与其兄弟阿尔特同被杀于阿克洛（1282年）；其统治始年不详'),
    ('Art mac Domhnaill Óig Mac Murchada Caomhánach', '阿尔特·麦克小多纳尔·麦克穆尔哈达·卡姆哈纳赫', 1314, 1323, PR, '', ''),
    ('Domhnall mac Airt Mac Murchada Caomhánach', '多纳尔·麦克阿尔特·麦克穆尔哈达·卡姆哈纳赫', 1323, 1338, PR, '', ''),
    ('Domhnall mac Domhnaill Mac Murchada Caomhánach', '多纳尔·麦克多纳尔·麦克穆尔哈达·卡姆哈纳赫', 1338, 1347, PR, '', ''),
    ('Muirchertach mac Muiris Mac Murchada Caomhánach', '穆尔赫塔赫·麦克穆伊里斯·麦克穆尔哈达·卡姆哈纳赫', 1347, 1354, PR, 'executed by the English (1354)', '为英格兰人处死（1354年）'),
    ('Diarmait Mac Murchada Caomhánach', '迪亚尔米特·麦克穆尔哈达·卡姆哈纳赫', 1362, 1369, PR, '', ''),
    ('Donnchadh mac Muirchertaigh Mac Murchada Caomhánach', '顿哈德·麦克穆尔赫泰·麦克穆尔哈达·卡姆哈纳赫', 1369, 1375, PR, '', ''),
    ('Domhnall Riabhach Mac Murchadha Caomhánach', '多纳尔·里亚瓦赫·麦克穆尔哈达·卡姆哈纳赫', 1478, 1478, DI, 'the list gives 1478; other genealogies put his death in 1476', '列表作1478年；他种谱系记其卒于1476年')],
    SLE, LLE)

# ---- Mide: 16 legacy rows; 39 added ("List of kings of Meath"; the kings before 743 from "Kings of Uisnech")
LME = ('enwiki "List of kings of Meath"', '英文维基“米斯国王列表”')
LUI = ('enwiki "Kings of Uisnech"', '英文维基“乌斯内赫诸王”')
SME = W + ';' + CELT_AU
NEW(MEA, [
    ('Diarmait mac Cerbaill', '迪亚尔米特·麦克凯尔维尔', 550, 565, PR, 'king of Tara from c. 544 and king of Uisnech; died c. 565', '约544年起为塔拉王并为乌斯内赫王；约565年卒', CE),
    ('Colmán Bec mac Diarmato', '科尔曼·贝格·麦克迪亚尔马托', 565, 587, DI, 'son of Diarmait; his brother Colmán Már (d. 555/558), eponym of the Clann Cholmáin, is known only from his death and is not entered', '迪亚尔米特之子；其兄科尔曼家族名祖大科尔曼（555/558年卒）仅知其卒，不予录入', CI),
    ('Suibne mac Colmáin', '苏伊布内·麦克科尔曼', 587, 600, DI, OB[0] + ' 600', OB[1] + '600年', CI),
    ('Fergus mac Colmáin', '弗古斯·麦克科尔曼', 600, 618, DI, OB[0] + ' 618', OB[1] + '618年', CI),
    ('Óengus mac Colmáin', '恩古斯·麦克科尔曼', 618, 621, DI, OB[0] + ' 621', OB[1] + '621年', CI),
    ('Conall Guthbinn mac Suibni', '科纳尔·古斯宾·麦克苏伊布尼', 621, 635, DI, OB[0] + ' 635', OB[1] + '635年', CI),
    ('Máel Dóid mac Suibni', '马尔·多伊德·麦克苏伊布尼', 635, 653, DI, OB[0] + ' 653', OB[1] + '653年', CI),
    ('Diarmait Dian mac Airmetaig Cáech', '迪亚尔米特·迪安·麦克艾尔梅泰·凯赫', 653, 689, DI, OB[0] + ' 689; the start of his reign is not known', OB[1] + '689年；其统治始年不详', CI),
    ('Murchad Midi', '穆尔哈德·米迪', 689, 715, PR, 'also chief king of the Uí Néill; ' + OB[0] + ' 715', '亦为乌伊尼尔之主王；' + OB[1] + '715年', CI)],
    SME, LUI)
RUN(MEA, [
    ('R004576', 743, 763, C, 'king of Tara from 743; died 763', '743年起为塔拉王；763年卒'),
    ('R004577', 766, 797, PR, 'king of Tara', '塔拉王'),
    ('R004578', 797, 799, PR, '', ''),
    ('R004579', 799, 802, PR, '', ''),
    ('R004580', 802, 803, PR, '', ''),
    ('R004581', 803, 833, PR, '', ''),
    ('R004582', 833, 843, PR, '', ''),
    ('R004583', 845, 862, C, 'king of Tara; died 862', '塔拉王；862年卒'),
    ('R004584', 862, 864, PR, 'blinded (864)', '遭刺瞎（864年）'),
    ('R004585', 864, 877, PR, '', ''),
    ('R004586', 877, 916, C, 'king of Tara; victor at Belach Mugna (908)', '塔拉王；贝拉赫穆格纳之役胜者（908年）'),
    ('R004587', 919, 944, C, 'king of Tara', '塔拉王'),
    ('R004588', 975, 1022, C, 'king of Tara 980–1002 and 1014–1022; 975 or 976 in the list', '980—1002年与1014—1022年为塔拉王；列表作975或976年'),
    ('R004589', 1030, 1073, PR, '', ''),
    ('R004590', 1106, 1153, PR, 'deposed and restored several times by the provincial kings', '屡为诸省之王所废而复立'),
    ('R004591', 1160, 1169, PR, 'his fourth reign (the list: 1127–1130, 1155–1156, 1157–1158, 1160–1169); killed 1169', '其第四次在位（列表：1127—1130、1155—1156、1157—1158、1160—1169年）；1169年被杀')],
    SME, LME)
NEW(MEA, [
    ('Fallomon mac Con Congalt', '法洛蒙·麦克孔·孔加尔特', '', 766, PR, 'killed 766; the start of his reign is not known', '766年被杀；其统治始年不详'),
    ('Fland mac Maele Ruanaid', '弗兰·麦克马莱·鲁阿纳德', 843, 845, PR, '', ''),
    ('Conchobar mac Flainn', '孔霍巴尔·麦克弗拉恩', 916, 919, PR, 'son of Flann Sinna', '弗兰·西纳之子'),
    ('Óengus mac Donnchada', '恩古斯·麦克顿哈达', 944, 946, PR, '945/946 in the list', '列表作945/946年'),
    ('Donnchad mac Domnaill', '顿哈德·麦克多姆纳尔', 946, 950, PR, '', ''),
    ('Fergal Got mac Óengusa', '弗加尔·戈特·麦克恩古萨', 950, 950, DI, 'c. 950', '约950年', CE),
    ('Áed mac Máele Ruanaid', '艾德·麦克马莱·鲁阿纳德', 950, 951, PR, '', '', CI),
    ('Domnall mac Donnchada', '多姆纳尔·麦克顿哈达', 951, 952, PR, '', ''),
    ('Carlus mac Cuinn', '卡卢斯·麦克昆', 952, 960, PR, '', ''),
    ('Donnchad Finn mac Áeda', '顿哈德·芬·麦克艾达', 960, 974, PR, '', ''),
    ('Muirchertach mac Máel Sechnaill', '穆尔赫塔赫·麦克马尔·赛赫纳尔', 974, 976, DI, '"Kings of Uisnech" makes him a son of Congalach Cnogba of Brega', '“乌斯内赫诸王”以其为布雷加之孔加拉赫·克诺格巴之子', {'ep': 'circa'}),
    ('Máel Sechnaill Got', '马尔·赛赫纳尔·戈特', 1022, 1025, PR, '', ''),
    ('Róen mac Muirchertaig', '罗恩·麦克穆尔赫泰', 1025, 1027, PR, '', ''),
    ('Domnall Got', '多姆纳尔·戈特', 1027, 1030, PR, '', ''),
    ('Murchad mac Flainn Ua Mael Sechlainn', '穆尔哈德·麦克弗拉恩·乌阿马尔·赛赫兰', 1073, 1073, DI, '"Kings of Uisnech" gives his death as 1076', '“乌斯内赫诸王”记其卒于1076年'),
    ('Máel Sechnaill Bán Ua Mael Sechlainn', '马尔·赛赫纳尔·班·乌阿马尔·赛赫兰', 1073, 1087, PR, '', ''),
    ('Domnall mac Flainn Ua Mael Sechlainn', '多姆纳尔·麦克弗拉恩·乌阿马尔·赛赫兰', 1087, 1094, PR, '', ''),
    ('Donnchad mac Murchada Ua Mael Sechlainn', '顿哈德·麦克穆尔哈达·乌阿马尔·赛赫兰', 1094, 1105, PR, 'king of one half of Mide after its partition (1094); deposed 1105', '米德分割（1094年）后为其半部之王；1105年被废'),
    ('Conchobar mac Máel Sechlainn Ua Mael Sechlainn', '孔霍巴尔·麦克马尔·赛赫兰·乌阿马尔·赛赫兰', 1094, 1105, PR, 'king of the other half of Mide (1094–1105)', '米德另一半部之王（1094—1105年）'),
    ('Muirchertach mac Domnaill Ua Mael Sechlainn', '穆尔赫塔赫·麦克多姆纳尔·乌阿马尔·赛赫兰', 1105, 1106, PR, '', ''),
    ('Máel Sechlainn mac Domnaill Ua Mael Sechlainn', '马尔·赛赫兰·麦克多姆纳尔·乌阿马尔·赛赫兰', 1115, 1115, DI, 'set up in Murchad\'s place for part of 1115', '1115年间曾取代穆尔哈德'),
    ('Domnall mac Murchada Ua Mael Sechlainn', '多姆纳尔·麦克穆尔哈达·乌阿马尔·赛赫兰', 1127, 1127, DI, '', ''),
    ('Diarmait mac Domnaill Ua Mael Sechlainn', '迪亚尔米特·麦克多姆纳尔·乌阿马尔·赛赫兰', 1127, 1130, PR, 'first reign', '首次在位'),
    ('Conchobar Ua Conchobair', '孔霍巴尔·乌阿孔霍拜尔', 1143, 1144, PR, 'son of Tairrdelbach Ua Conchobair of Connacht, set over Mide by his father; killed 1144', '康诺特之泰尔德尔巴赫·乌阿孔霍拜尔之子，由其父立为米德王；1144年被杀'),
    ('Máel Sechlainn mac Murchada Ua Mael Sechlainn', '马尔·赛赫兰·麦克穆尔哈达·乌阿马尔·赛赫兰', 1152, 1155, PR, '', ''),
    ('Donnchad mac Domnaill Ua Mael Sechlainn', '顿哈德·麦克多姆纳尔·乌阿马尔·赛赫兰', 1155, 1155, PR, 'first reign', '首次在位'),
    ('Diarmait mac Domnaill Ua Mael Sechlainn', '迪亚尔米特·麦克多姆纳尔·乌阿马尔·赛赫兰', 1155, 1156, PR, 'second reign', '第二次在位'),
    ('Donnchad mac Domnaill Ua Mael Sechlainn', '顿哈德·麦克多姆纳尔·乌阿马尔·赛赫兰', 1156, 1157, PR, 'second reign', '第二次在位'),
    ('Diarmait mac Domnaill Ua Mael Sechlainn', '迪亚尔米特·麦克多姆纳尔·乌阿马尔·赛赫兰', 1157, 1158, PR, 'third reign', '第三次在位'),
    ('Donnchad mac Domnaill Ua Mael Sechlainn', '顿哈德·麦克多姆纳尔·乌阿马尔·赛赫兰', 1158, 1160, PR, 'third reign', '第三次在位')],
    SME, LME)

# ---- Thomond: 29 legacy rows; Brian Ruadh's two reigns as two rows; three rival claimants added
LTH = ('enwiki "List of monarchs of Thomond"', '英文维基“托蒙德君主列表”')
STH = W + ';' + AFM
RUN(THO, [
    ('R008501', 1118, 1142, C, 'son of Diarmait Ua Briain; king from the Treaty of Glanmire', '迪亚尔米特·乌阿布里安之子；自格兰迈尔条约起为王'),
    ('R008502', 1142, 1167, PR, 'deposed by Toirdelbach Ua Conchobair in favour of his brother Tadhg Glae for part of 1151–1153', '1151—1153年间一度为托尔德尔巴赫·乌阿孔霍拜尔所废，改立其兄弟塔格·格莱'),
    ('R008503', 1167, 1168, PR, '', ''),
    ('R008504', 1168, 1194, C, 'submitted to Henry II (1171); died 1194', '向亨利二世称臣（1171年）；1194年卒'),
    ('R008505', 1194, 1198, PR, 'first reign', '首次在位'),
    ('R008506', 1198, 1203, PR, '', ''),
    ('R008507', 1203, 1210, PR, 'second reign', '第二次在位'),
    ('R008508', 1210, 1242, PR, 'moved the royal seat to Clonroad', '迁王座于克隆罗德'),
    ('R008509', 1242, 1268, PR, '', ''),
    ('R008510', 1268, 1276, PR, 'first reign; expelled by Toirdhealbhach Mór (1276)', '首次在位；为大托尔德赫尔瓦赫所逐（1276年）'),
    ('R008511', 1276, 1306, PR, 'Clann Tadhg', '塔格支'),
    ('R008512', 1306, 1311, PR, '', ''),
    ('R008513', 1311, 1313, PR, 'Clann Briain Ruadh', '鲁阿德布赖恩支'),
    ('R008514', 1313, 1317, PR, '', ''),
    ('R008515', 1317, 1343, C, 'victor at Dysert O\'Dea (1318)', '迪塞特奥迪之役胜者（1318年）'),
    ('R008516', 1343, 1350, PR, 'Clann Briain Ruadh', '鲁阿德布赖恩支'),
    ('R008517', 1350, 1360, PR, '', ''),
    ('R008518', 1360, 1369, PR, '', ''),
    ('R008519', 1369, 1400, PR, '', ''),
    ('R008520', 1400, 1426, PR, '', ''),
    ('R008521', 1426, 1438, PR, '', ''),
    ('R008522', 1438, 1444, PR, '', ''),
    ('R008523', 1444, 1459, PR, '', ''),
    ('R008524', 1459, 1466, PR, '', ''),
    ('R008525', 1466, 1496, PR, '', ''),
    ('R008526', 1496, 1498, PR, '', ''),
    ('R008527', 1498, 1528, PR, '', ''),
    ('R008528', 1528, 1539, PR, '', ''),
    ('R008529', 1539, 1543, C, 'king from 1539 (1540 in his own article); surrendered the kingship to Henry VIII at Greenwich, 1 July 1543, and was created Earl of Thomond', '1539年（其本人条目作1540年）起为王；1543年7月1日于格林尼治向亨利八世交出王位，受封托蒙德伯爵')],
    STH, LTH)
NEW(THO, [
    ('Brian Ruadh Ó Briain', '布莱恩·鲁阿赫·奥布莱恩', 1277, 1277, PR, 'second reign; killed by Thomas de Clare (1277)', '第二次在位；为托马斯·德克莱尔所杀（1277年）'),
    ('Donnchadh mac Briain Ruaidh Ó Briain', '多纳哈·麦克布莱恩·鲁阿赫·奥布莱恩', 1277, 1284, PR, 'claimant against Toirdhealbhach Mór, with de Clare\'s backing', '得德克莱尔支持与大托尔德赫尔瓦赫相争之主张者', {'role': RIV}),
    ('Toirdhealbhach Maol Ó Briain', '托尔德赫尔瓦赫·马厄尔·奥布莱恩', 1375, 1398, PR, 'claimant against Brian Sreamhach', '与斯雷瓦赫之布赖恩相争之主张者', {'role': RIV}),
    ('Donnchadh mac Mathghamhna Ó Briain', '多纳哈·麦克马赫万·奥布莱恩', 1459, 1461, PR, 'claimant against Tadhg an Chomhaid', '与塔格·安·霍瓦伊德相争之主张者', {'role': RIV})],
    STH, LTH)

# ---- Desmond: 26 legacy rows; one rival claimant added
LDE = ('enwiki "List of monarchs of Desmond"', '英文维基“德斯蒙德君主列表”')
SDE = W + ';' + AFM
RUN(DES, [
    ('R008530', 1118, 1123, C, 'son of Muiredach mac Carthaig; king from the Treaty of Glanmire', '穆雷达赫·麦卡锡之子；自格兰迈尔条约起为王'),
    ('R008531', 1123, 1127, PR, 'first reign', '首次在位'),
    ('R008532', 1127, 1127, DI, 'first reign', '首次在位'),
    ('R008533', 1127, 1138, C, 'second reign; king of Munster, builder of Cormac\'s Chapel at Cashel; killed 1138', '第二次在位；芒斯特王，卡舍尔科马克礼拜堂之建造者；1138年被杀'),
    ('R008534', 1138, 1143, PR, 'second reign', '第二次在位'),
    ('R008535', 1143, 1185, C, 'submitted to Henry II (1171); killed 1185', '向亨利二世称臣（1171年）；1185年被杀'),
    ('R008536', 1185, 1206, PR, '', ''),
    ('R008537', 1206, 1207, PR, '', ''),
    ('R008538', 1207, 1229, PR, '', ''),
    ('R008539', 1229, 1247, PR, '', ''),
    ('R008540', 1247, 1251, PR, '', ''),
    ('R008541', 1251, 1261, C, 'defeated the Geraldines at Callann (1261) and was killed later that year', '于卡兰败杰拉尔丁家族（1261年），同年被杀'),
    ('R008542', 1261, 1262, PR, '', ''),
    ('R008543', 1262, 1302, PR, '', ''),
    ('R008544', 1302, 1306, PR, '', ''),
    ('R008545', 1306, 1310, PR, '', ''),
    ('R008546', 1310, 1326, PR, '', ''),
    ('R008547', 1326, 1359, PR, '', ''),
    ('R008548', 1359, 1390, PR, '', ''),
    ('R008549', 1390, 1428, PR, '', ''),
    ('R008550', 1428, 1469, PR, '', ''),
    ('R008551', 1469, 1503, PR, '', ''),
    ('R008552', 1503, 1508, PR, '', ''),
    ('R008553', 1508, 1516, PR, 'disputed the kingship with Tadhg na Leamhna (1508–1514)', '与塔格·纳·廖纳争夺王位（1508—1514年）'),
    ('R008554', 1516, 1558, PR, '', ''),
    ('R008555', 1558, 1565, C, 'knighted 1558; created Earl of Clancare, 24 June 1565; resumed the style of MacCarthy Mór in 1569; died 1596', '1558年受封骑士；1565年6月24日受封克兰卡尔伯爵；1569年复称大麦卡锡；1596年卒', {'src': SDE + ';' + DIB_MCM + ';' + NLI_CLA})],
    SDE, LDE)
NEW(DES, [
    ('Tadhg na Leamhna Mac Carthaigh', '塔格·纳·廖纳·麦卡锡', 1508, 1514, PR, 'son of Domnall; disputed the kingship with his uncle Cormac Ladhrach', '多纳尔之子；与其叔科马克·拉赫拉赫争夺王位', {'role': RIV})],
    SDE, LDE)
assert USED == LEG_RIDS, sorted(LEG_RIDS - USED)

# ---- Connacht (add): 77 rows from "List of kings of Connacht"; the annals (Four Masters, Connacht) where the extracts reach
LCO = ('enwiki "List of kings of Connacht"', '英文维基“康诺特国王列表”')
SCO_ = W + ';' + AFM + ';' + CELT_AC
UF, UB = 'Uí Fiachrach', 'Uí Briúin'
NEW(CON, [
    ('Dauí Tenga Umai', '道伊·滕加·乌麦', 482, 500, DI, 'Uí Briúin; the first king after Ailill Molt (d. 482); semi-legendary', '乌伊布柳因；艾利尔·莫尔特（482年卒）之后首王；半传说', CI),
    ('Eógan Bél', '欧根·贝尔', 500, 542, PR, 'Uí Fiachrach; killed at Sligo (542)', '乌伊菲亚赫拉赫；战死于斯莱戈（542年）'),
    ('Ailill Inbanda', '艾利尔·因班达', 542, 549, PR, '', ''),
    ('Echu Tirmcharna', '埃胡·蒂尔姆哈尔纳', 549, 556, PR, 'Uí Briúin', '乌伊布柳因'),
    ('Áed mac Echach', '艾德·麦克埃哈赫', 556, 575, PR, '', ''),
    ('Uatu mac Áedo', '乌阿图·麦克艾多', 575, 600, PR, '', ''),
    ('Colmán mac Cobthaig', '科尔曼·麦克科夫泰', 600, 622, PR, 'Uí Fiachrach Aidne', '乌伊菲亚赫拉赫·艾德内'),
    ('Rogallach mac Uatach', '罗加拉赫·麦克乌阿塔赫', 622, 649, PR, 'Uí Briúin', '乌伊布柳因'),
    ('Loingsech mac Colmáin', '林塞赫·麦克科尔曼', 649, 655, PR, 'Uí Fiachrach Aidne', '乌伊菲亚赫拉赫·艾德内'),
    ('Guaire Aidne mac Colmáin', '瓜伊雷·艾德内·麦克科尔曼', 655, 663, PR, 'famed for generosity in the sagas', '以慷慨见称于传说'),
    ('Cenn Fáelad mac Colgan', '肯·法埃拉德·麦克科尔甘', 663, 682, PR, 'Uí Briúin Seóla', '乌伊布柳因·塞奥拉'),
    ('Dúnchad Muirisci', '邓哈德·穆伊里斯基', 682, 683, PR, 'Uí Fiachrach Muaidhe', '乌伊菲亚赫拉赫·穆艾德'),
    ('Fergal Aidne mac Artgaile', '弗加尔·艾德内·麦克阿尔特盖莱', 683, 696, PR, 'Uí Fiachrach Aidne', '乌伊菲亚赫拉赫·艾德内'),
    ('Muiredach Muillethan', '穆雷达赫·穆伊莱桑', 696, 702, PR, 'Síl Muiredaig, ancestor of the Ua Conchobair', '穆雷达赫支，乌阿孔霍拜尔家族之祖'),
    ('Cellach mac Rogallaig', '凯拉赫·麦克罗加拉伊', 702, 705, PR, 'Síl Cellaig', '塞拉赫支'),
    ('Indrechtach mac Dúnchado', '因德雷赫塔赫·麦克邓哈多', 705, 707, PR, 'Uí Fiachrach Muaidhe', '乌伊菲亚赫拉赫·穆艾德'),
    ('Indrechtach mac Muiredaig', '因德雷赫塔赫·麦克穆雷代', 707, 723, PR, 'Síl Muiredaig', '穆雷达赫支'),
    ('Domnall mac Cellaig', '多姆纳尔·麦克凯拉伊', 723, 728, PR, 'Síl Cellaig', '塞拉赫支'),
    ('Cathal mac Muiredaig', '卡萨尔·麦克穆雷代', 728, 735, PR, 'Síl Cathail', '卡萨尔支'),
    ('Áed Balb mac Indrechtaig', '艾德·巴尔布·麦克因德雷赫泰', 735, 742, PR, 'Síl Muiredaig', '穆雷达赫支'),
    ('Forggus mac Cellaig', '福尔古斯·麦克凯拉伊', 742, 756, PR, 'Síl Cellaig', '塞拉赫支'),
    ('Ailill Medraige mac Indrechtaig', '艾利尔·梅德拉耶·麦克因德雷赫泰', 756, 764, PR, 'Uí Fiachrach Muaidhe', '乌伊菲亚赫拉赫·穆艾德'),
    ('Dub-Indrecht mac Cathail', '杜布-因德雷赫特·麦克卡萨尔', 764, 768, PR, 'Síl Cathail', '卡萨尔支'),
    ('Donn Cothaid mac Cathail', '顿·科塔德·麦克卡萨尔', 768, 773, PR, 'Uí Fiachrach Muaidhe', '乌伊菲亚赫拉赫·穆艾德'),
    ('Flaithrí mac Domnaill', '弗莱斯里·麦克多姆纳尔', 773, 777, PR, 'Síl Cellaig', '塞拉赫支'),
    ('Artgal mac Cathail', '阿尔特加尔·麦克卡萨尔', 777, 782, PR, 'Síl Cathail; went on pilgrimage to Iona (782)', '卡萨尔支；赴爱奥那朝圣（782年）'),
    ('Tipraite mac Taidg', '蒂普赖特·麦克泰德', 782, 786, PR, 'Síl Muiredaig', '穆雷达赫支'),
    ('Cináed mac Artgail', '基纳德·麦克阿尔特盖尔', 786, 792, PR, 'Síl Cathail', '卡萨尔支'),
    ('Colla mac Fergusso', '科拉·麦克弗古索', 792, 796, PR, 'Síl Cellaig', '塞拉赫支'),
    ('Muirgius mac Tommaltaig', '穆尔吉乌斯·麦克托马尔泰', 796, 815, PR, 'Síl Muiredaig', '穆雷达赫支'),
    ('Diarmait mac Tommaltaig', '迪亚尔米特·麦克托马尔泰', 815, 833, PR, '', ''),
    ('Cathal mac Muirgiussa', '卡萨尔·麦克穆尔吉乌萨', 833, 839, PR, '', ''),
    ('Murchad mac Áedo', '穆尔哈德·麦克艾多', 839, 840, PR, 'Síl Cathail', '卡萨尔支'),
    ('Fergus mac Fothaid', '弗古斯·麦克福塔德', 840, 843, PR, 'Síl Cathail', '卡萨尔支'),
    ('Finsnechta mac Tommaltaig', '芬斯内赫塔·麦克托马尔泰', 843, 848, PR, 'Síl Muiredaig', '穆雷达赫支'),
    ('Mugron mac Máel Cothaid', '穆格龙·麦克马尔·科塔德', 848, 872, PR, 'Síl Cathail', '卡萨尔支'),
    ('Conchobar mac Taidg Mór', '孔霍巴尔·麦克泰德·莫尔', 872, 882, PR, 'Síl Muiredaig; eponym of the Ua Conchobair; obit 882', '穆雷达赫支；乌阿孔霍拜尔家族之名祖；882年卒'),
    ('Áed mac Conchobair', '艾德·麦克孔霍拜尔', 882, 888, PR, '', ''),
    ('Tadg mac Conchobair', '泰德·麦克孔霍拜尔', 888, 900, PR, '', ''),
    ('Cathal mac Conchobair', '卡萨尔·麦克孔霍拜尔', 900, 925, PR, '', ''),
    ('Tadg mac Cathail', '泰德·麦克卡萨尔', 925, 956, PR, '', ''),
    ('Fergal Ua Ruairc', '弗加尔·乌阿鲁艾尔克', 956, 967, PR, 'of Bréifne (Ua Ruairc)', '布雷夫尼之乌阿鲁艾尔克家族'),
    ('Conchobar mac Taidg', '孔霍巴尔·麦克泰德', 967, 973, PR, 'Ua Conchobair', '乌阿孔霍拜尔'),
    ('Cathal mac Taidg', '卡萨尔·麦克泰德', 973, 973, DI, '', ''),
    ('Cathal mac Conchobair mac Taidg', '卡萨尔·麦克孔霍拜尔·麦克泰德', 973, 1010, PR, '', ''),
    ('Tadg in Eich Gil', '泰德·因·埃赫·吉尔', 1010, 1030, PR, '"Tadg of the white steed"', '“白马之泰德”'),
    ('Art Uallach Ua Ruairc', '阿尔特·乌阿拉赫·乌阿鲁艾尔克', 1030, 1046, PR, 'Ua Ruairc', '乌阿鲁艾尔克'),
    ('Áed in Gai Bernaig', '艾德·因·盖·贝尔奈', 1046, 1067, PR, '"Áed of the gapped spear"; Ua Conchobair', '“缺口矛之艾德”；乌阿孔霍拜尔'),
    ('Áed Ua Ruairc', '艾德·乌阿鲁艾尔克', 1067, 1087, PR, 'Ua Ruairc', '乌阿鲁艾尔克'),
    ('Ruaidrí na Saide Buide', '鲁艾德里·纳·赛德·布伊德', 1087, 1092, PR, '"Ruaidrí of the yellow hound"; blinded (1092)', '“黄猎犬之鲁艾德里”；遭刺瞎（1092年）'),
    ('Flaithbertach Ua Flaithbertaig', '弗莱斯贝尔塔赫·乌阿弗莱斯贝尔泰', 1092, 1095, PR, 'Ua Flaithbertaig of Iar Connacht', '西康诺特之乌阿弗莱斯贝尔泰家族'),
    ('Tadg mac Ruaidrí Ua Conchobair', '泰德·麦克鲁艾德里·乌阿孔霍拜尔', 1092, 1097, PR, '', ''),
    ('Domnall Ua Ruairc', '多姆纳尔·乌阿鲁艾尔克', 1097, 1102, PR, 'Ua Ruairc', '乌阿鲁艾尔克'),
    ('Domnall Ua Conchobair', '多姆纳尔·乌阿孔霍拜尔', 1102, 1106, PR, 'deposed by his brother Tairrdelbach (1106)', '为其弟泰尔德尔巴赫所废（1106年）'),
    ('Tairrdelbach Ua Conchobair', '泰尔德尔巴赫·乌阿孔霍拜尔', 1106, 1156, C, 'high king of Ireland (with opposition); partitioned Munster (1118); died 1156', '爱尔兰至高王（有对抗）；分割芒斯特（1118年）；1156年卒', 'Turlough Mór O\'Conor', '大特洛·奥康纳'),
    ('Ruaidrí Ua Conchobair', '鲁艾德里·乌阿孔霍拜尔', 1156, 1186, C, 'high king from 1166, the last; Treaty of Windsor (1175); deposed 1186, died 1198', '1166年起为至高王，亦为末代；温莎条约（1175年）；1186年被废，1198年卒', 'Rory O\'Conor', '罗里·奥康纳'),
    ('Conchobar Máenmaige Ua Conchobair', '孔霍巴尔·马恩迈耶·乌阿孔霍拜尔', 1186, 1189, PR, 'son of Ruaidrí; killed 1189', '鲁艾德里之子；1189年被杀'),
    ('Cathal Carragh Ua Conchobair', '卡萨尔·卡拉赫·乌阿孔霍拜尔', 1190, 1202, PR, 'contested the kingship with Cathal Crobderg; killed 1202', '与红手卡萨尔争夺王位；1202年被杀'),
    ('Cathal Crobderg Ua Conchobair', '卡萨尔·克罗布德尔格·乌阿孔霍拜尔', 1202, 1224, C, 'son of Tairrdelbach; died 1224', '泰尔德尔巴赫之子；1224年卒', 'Cathal the Red-handed', '红手卡萨尔'),
    ('Áed mac Cathail Chrobdeirg Ua Conchobair', '艾德·麦克卡萨尔·克罗布德尔格·乌阿孔霍拜尔', 1224, 1228, PR, 'killed 1228', '1228年被杀'),
    ('Áed mac Ruaidrí Ua Conchobair', '艾德·麦克鲁艾德里·乌阿孔霍拜尔', 1228, 1233, PR, 'killed 1233', '1233年被杀'),
    ('Feidlim mac Cathail Chrobdeirg Ua Conchobair', '费德利姆·麦克卡萨尔·克罗布德尔格·乌阿孔霍拜尔', 1233, 1265, PR, 'king when de Burgh conquered the province (1235); held the King\'s Cantreds of Henry III; died 1265', '德伯格征服本省时为王（1235年）；自亨利三世受领国王坎特雷德；1265年卒'),
    ('Áed na nGall Ó Conchobair', '艾德·纳·恩加尔·奥孔霍拜尔', 1265, 1274, PR, 'son of Feidlim, joint king from 1258; defeated the colonists at Áth an Chip (1270); died 3 May 1274', '费德利姆之子，1258年起共治；于阿斯安基普败殖民者（1270年）；1274年5月3日卒', 'Áed mac Feidlimid', '艾德·麦克费德利米德', {'src': SCO_}),
    ('Áed Muimnech Ó Conchobair', '艾德·穆伊姆内赫·奥孔霍拜尔', 1274, 1280, DI, 'the Annals of Connacht name three kings who died in 1274 (Áed na nGall, Eógan mac Ruaidrí and Áed son of Cathal Dall); the list gives Áed Muimnech 1274–1280', '《康诺特编年史》载1274年卒三王（外族之艾德、欧根·麦克鲁艾德里与盲者卡萨尔之子艾德）；列表作艾德·穆伊姆内赫1274—1280年'),
    ('Cathal mac Conchobair Ruaid Ó Conchobair', '卡萨尔·麦克孔霍拜尔·鲁艾德·奥孔霍拜尔', 1280, 1288, PR, 'Clann Muircheartaigh; first reign', '穆尔赫塔赫支；首次在位'),
    ('Maghnus mac Conchobair Ruaid Ó Conchobair', '马格努斯·麦克孔霍拜尔·鲁艾德·奥孔霍拜尔', 1288, 1293, PR, '', ''),
    ('Cathal mac Conchobair Ruaid Ó Conchobair', '卡萨尔·麦克孔霍拜尔·鲁艾德·奥孔霍拜尔', 1293, 1293, DI, 'second reign', '第二次在位'),
    ('Áed mac Eógain Ó Conchobair', '艾德·麦克欧根·奥孔霍拜尔', 1293, 1309, PR, '', ''),
    ('Ruaidrí mac Cathail Ó Conchobair', '鲁艾德里·麦克卡萨尔·奥孔霍拜尔', 1309, 1310, PR, 'Clann Muircheartaigh', '穆尔赫塔赫支'),
    ('Feidlim mac Áeda Ó Conchobair', '费德利姆·麦克艾达·奥孔霍拜尔', 1310, 1316, PR, 'inaugurated in the ancient form (1310); joined Edward Bruce and fell at Athenry (10 August 1316)', '以古礼即位（1310年）；投爱德华·布鲁斯，战殁于阿森赖（1316年8月10日）'),
    ('Ruaidrí na bhFeadh Ó Conchobair', '鲁艾德里·纳·维阿德·奥孔霍拜尔', 1316, 1317, DI, 'a claimant from 1315 with Bruce\'s support', '1315年起得布鲁斯支持之主张者'),
    ('Toirdelbach mac Áeda Ó Conchobair', '托尔德尔巴赫·麦克艾达·奥孔霍拜尔', 1317, 1318, PR, 'first reign; overthrown 1318', '首次在位；1318年被推翻'),
    ('Cathal mac Domnaill Ó Conchobair', '卡萨尔·麦克多姆纳尔·奥孔霍拜尔', 1318, 1324, PR, 'of Sligo; killed 1324', '斯莱戈支；1324年被杀'),
    ('Áed mac Toirdelbaig Ó Conchobair', '艾德·麦克托尔德尔拜·奥孔霍拜尔', 1324, 1324, DI, 'briefly king in 1324; died 1345', '1324年短暂为王；1345年卒'),
    ('Toirdelbach mac Áeda Ó Conchobair', '托尔德尔巴赫·麦克艾达·奥孔霍拜尔', 1324, 1342, DI, 'second reign; deposed in 1342 for Áed son of Áed Breifnech (Four Masters, M1342); the list carries him to 1350', '第二次在位；1342年被废，改立布雷夫尼之艾德之子艾德（《四大师编年史》1342年）；列表记至1350年'),
    ('Áed mac Áeda Breifnig Ó Conchobair', '艾德·麦克艾达·布雷夫尼·奥孔霍拜尔', 1342, 1350, PR, 'inaugurated by the Connachtmen and Mac William Burke (1342)', '由康诺特人与麦克威廉·伯克立为王（1342年）'),
    ('Ruaidrí mac Toirdelbaig Ó Conchobair', '鲁艾德里·麦克托尔德尔拜·奥孔霍拜尔', 1368, 1384, PR, '"sixteen years and a quarter" king of all Connacht (Four Masters); died of plague, November 1384, after which two lords were set up. The kings of 1350–1368 are not in the list and are not entered', '为全康诺特之王“十六年又一季”（《四大师编年史》）；1384年11月死于瘟疫，其后立二主。1350—1368年诸王列表未载，不予录入')],
    SCO_, LCO)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else int(sps[-1]['end'])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=lo, end=hi, is_primary=primary, source=src, **kw)
CATH, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
GAEL, OIR, MIR, IRI = 'eth.gael', 'lang.old_irish', 'lang.middle_irish', 'lang.irish'
def COMMON(pid, gt_en, gt_zh, rel_en, rel_zh, eth_en, eth_zh, langs):
    A(pid, GT, 'gov.mon', '', N_, N_, T, gt_en, gt_zh, cert='certain')
    A(pid, REL, CATH, OFF, N_, N_, T, rel_en, rel_zh, cert='certain')
    A(pid, ETH, GAEL, 'ruling', N_, N_, T, eth_en, eth_zh, cert='certain')
    for val, s, e, prim, en, zh in langs:
        A(pid, LANG, val, OFF, s, e, prim, en, zh, cert='certain')
L_O = (OIR, N_, 900, T, 'Old Irish', '古爱尔兰语')
L_OF = (OIR, N_, 900, F, 'Old Irish', '古爱尔兰语')
L_M = lambda e, p: (MIR, 900, e, p, 'Middle Irish', '中古爱尔兰语')
L_MS = lambda s, p: (MIR, s, 1200, p, 'Middle Irish', '中古爱尔兰语')
L_I = lambda p: (IRI, 1200, N_, p, 'Early Modern Irish, the language of the bardic schools', '早期现代爱尔兰语，诗人学校之语言')
COMMON(MUN, 'Provincial over-kingship rotating among the Eóganacht branches, then held by the Dál gCais (Ua Briain)', '于埃奥加纳赫特各支间轮替之省级霸王权，后归达尔盖斯（乌阿布里安）',
       'Christianity; Emly, Lismore and Cashel (archbishopric 1111)', '基督教；埃姆利、利斯莫尔与卡舍尔（1111年为大主教座）', 'The Eóganachta and the Dál gCais', '埃奥加纳赫特与达尔盖斯',
       [L_O, L_M(N_, F)])
A(MUN, CAP, 'place.cashel', 'seat', N_, 1101, T, 'The Rock of Cashel, until given to the church (1101)', '卡舍尔岩，至献予教会（1101年）', cert='certain')
A(MUN, CAP, 'place.limerick', 'seat', 1101, N_, F, 'Limerick and Kincora, seats of the Ua Briain', '利默里克与金科拉，乌阿布里安家族之驻地')
COMMON(LEI, 'Provincial over-kingship of the Laigin; rotation among the Uí Dúnlainge septs (738–1042), then the Mac Murchada', '拉金之省级霸王权；乌伊邓兰格各支轮替（738—1042年），后归麦克穆尔哈达家族',
       'Catholic Christianity; Kildare, Glendalough and Ferns', '基督教（天主教）；基尔代尔、格伦达洛与芬斯', 'The Laigin: Uí Cheinnselaig, Uí Dúnlainge and the Mac Murchada Caomhánach', '拉金人：乌伊肯塞莱、乌伊邓兰格与麦克穆尔哈达·卡姆哈纳赫',
       [L_O, L_M(1200, F), L_I(F)])
A(LEI, CAP, 'place.dun_ailinne', 'seat', N_, 1042, T, 'Dún Ailinne, the royal site of the Laigin; the Uí Dúnlainge kings at Naas', '敦艾林内，拉金之王家遗址；乌伊邓兰格诸王驻纳斯')
A(LEI, CAP, 'place.ferns', 'seat', 1042, N_, F, 'Ferns, seat of the Uí Cheinnselaig and Mac Murchada kings', '芬斯，乌伊肯塞莱与麦克穆尔哈达诸王之驻地', cert='certain')
COMMON(MEA, 'Over-kingship of the Clann Cholmáin, alternating with the Northern Uí Néill in the kingship of Tara', '科尔曼家族之霸王权，与北方乌伊尼尔轮流为塔拉王',
       'Christianity; Clonard, Durrow and Clonmacnoise', '基督教；克洛纳德、杜罗与克朗麦克诺伊斯', 'The Southern Uí Néill (Clann Cholmáin, Ua Máel Sechlainn)', '南方乌伊尼尔（科尔曼家族，乌阿马尔·赛赫兰）',
       [L_O, L_M(N_, F)])
A(MEA, CAP, 'place.uisnech', 'seat', N_, N_, T, 'Uisnech and the crannog of Lough Ennell (Dún na Sciath)', '乌斯内赫与恩内尔湖之湖居（敦纳斯基亚）')
A(MEA, CAP, 'place.tara', 'secondary', 743, 1022, F, 'Tara, the ceremonial seat of the kings of Tara', '塔拉，塔拉诸王之礼仪中心')
COMMON(THO, 'Kingship of the Ua Briain (Ó Briain), with tanistry', '乌阿布里安（奥布莱恩）家族之王权，行坦尼斯特制',
       'Catholic Christianity; Killaloe and Limerick', '基督教（天主教）；基拉卢与利默里克', 'The Dál gCais (Ó Briain)', '达尔盖斯（奥布莱恩）',
       [L_MS(N_, F), L_I(T)])
A(THO, CAP, 'place.limerick', 'seat', N_, 1194, F, 'Limerick, until lost to the colonists', '利默里克，至失于殖民者')
A(THO, CAP, 'place.clonroad', 'seat', 1194, N_, T, 'Clonroad (Ennis), the royal seat from Donnchadh Cairbreach', '克隆罗德（恩尼斯），自卡尔布雷赫之多纳哈起之王座')
COMMON(DES, 'Kingship of the MacCarthy Mór', '大麦卡锡家族之王权',
       'Catholic Christianity; Cork, Ardfert and Muckross', '基督教（天主教）；科克、阿德弗特与马克罗斯', 'The Eóganacht Chaisil (Mac Carthaigh)', '卡希尔之埃奥加纳赫特（麦卡锡）',
       [L_MS(N_, F), L_I(T)])
A(DES, CAP, 'place.cork', 'seat', N_, 1177, F, 'Cork, until Henry II\'s grant to the colonists (1177)', '科克，至亨利二世授予殖民者（1177年）')
A(DES, CAP, 'place.killarney', 'seat', 1177, N_, T, 'The Lakes of Killarney (Pallis and Ballycarbery), the MacCarthy Mór seats', '基拉尼湖区（帕利斯与巴利卡伯里），大麦卡锡之驻地')
COMMON(CON, 'Provincial over-kingship passed between the Uí Fiachrach, the Uí Briúin branches and the Ua Conchobair', '于乌伊菲亚赫拉赫、乌伊布柳因各支与乌阿孔霍拜尔间传递之省级霸王权',
       'Catholic Christianity; Tuam (archbishopric 1152), Cong and Clonmacnoise', '基督教（天主教）；蒂厄姆（1152年为大主教座）、康与克朗麦克诺伊斯', 'The Connachta (Uí Briúin, Ua Conchobair)', '康纳赫塔（乌伊布柳因，乌阿孔霍拜尔）',
       [L_O, L_M(1200, F), L_I(F)])
A(CON, CAP, 'place.rathcroghan', 'seat', N_, 1106, T, 'Cruachan (Rathcroghan), the royal site', '克鲁阿汉（拉斯克罗汉），王家遗址')
A(CON, CAP, 'place.tuam', 'seat', 1106, 1235, F, 'Tuam, seat of Tairrdelbach and Ruaidrí Ua Conchobair', '蒂厄姆，泰尔德尔巴赫与鲁艾德里·乌阿孔霍拜尔之驻地')
A(CON, CAP, 'place.roscommon', 'seat', 1235, N_, F, 'Roscommon and Ballintober in the King\'s Cantreds', '国王坎特雷德内之罗斯康芒与巴林托伯')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
ALL = [MUN, LEI, MEA, THO, DES, CON]
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
EA = lambda a, en, zh: (f'Area: about {a:g} thousand km² ({en}); estimate.', f'面积：约{a:g}千平方公里（{zh}）；估计。')
EP = lambda yr, v, en, zh: (f'Population: about {v} million in {yr} ({en}); rough estimate.', f'人口：{yr}年约{v}百万（{zh}）；粗略估计。')
IRL_EN, IRL_ZH = 'share of an island of perhaps 0.5–1 million; no written basis', '全岛或50万至100万人中之份额；无文献依据'
def M(a, ay, aen, azh, p, py, pen=IRL_EN, pzh=IRL_ZH):
    ae, az = EA(a, aen, azh)
    pe, pz = EP(py, f'{p:g}', pen, pzh)
    return (a, ay, 'estimate', W, 'disputed', p, py, 'estimate', W, 'disputed', ae + ' ' + pe, az + pz)
MEAS = {
    MUN: [M(22, 550, 'Munster west of Osraige under the kings of Cashel', '奥斯雷吉以西、卡舍尔诸王治下之芒斯特', 0.152, 600),
          M(24, 680, 'the province of Munster with the Déisi and Uí Fidgenti', '芒斯特省，含德西与乌伊菲德根蒂', 0.163, 680),
          M(24, 800, 'the province of Munster', '芒斯特省', 0.171, 800),
          M(22, 900, 'Munster without Osraige (lost 859) and the Norse towns', '不含奥斯雷吉（859年失）与北欧城镇之芒斯特', 0.184, 900),
          M(24, 1000, 'Munster with Limerick and Waterford', '芒斯特连同利默里克与沃特福德', 0.205, 1000),
          M(24, 1100, 'the province of Munster under the Ua Briain', '乌阿布里安治下之芒斯特省', 0.235, 1100)],
    LEI: [M(14, 500, 'north and south Laigin from the Liffey to the Slaney; Osraige apart', '自利菲河至斯莱尼河之南北拉金；不含奥斯雷吉', 0.104, 500),
          M(14, 650, 'north and south Laigin', '南北拉金', 0.108, 650),
          M(13, 800, 'Leinster without the lands taken by the Uí Néill', '不含乌伊尼尔所取之地之伦斯特', 0.113, 800),
          M(13, 950, 'Leinster; Dublin apart', '伦斯特；不含都柏林', 0.117, 950),
          M(13, 1030, 'Leinster', '伦斯特', 0.124, 1030),
          M(14, 1100, 'Leinster with Dublin and Wexford under its kings', '伦斯特，其王兼领都柏林与韦克斯福德', 0.138, 1100),
          M(3, 1250, 'the hill country of north Wexford and Carlow held by the Mac Murchada', '麦克穆尔哈达所据北韦克斯福德与卡洛之山地', 0.032, 1250, 'a small Gaelic lordship; no written basis', '小型盖尔领地；无文献依据'),
          M(4, 1330, 'with lands recovered in Carlow', '连同于卡洛收复之地', 0.036, 1330, 'a small Gaelic lordship; no written basis', '小型盖尔领地；无文献依据'),
          M(5, 1420, 'Art Óg\'s lordship in Carlow, Wexford and Wicklow', '小阿尔特于卡洛、韦克斯福德与威克洛之领地', 0.043, 1420, 'a small Gaelic lordship; no written basis', '小型盖尔领地；无文献依据'),
          M(4, 1500, 'north Wexford and Carlow', '北韦克斯福德与卡洛', 0.041, 1500, 'a small Gaelic lordship; no written basis', '小型盖尔领地；无文献依据')],
    MEA: [M(7.5, 650, 'Westmeath, north Offaly, south Longford and west Meath', '韦斯特米斯、北奥法利、南朗福德与西米斯', 0.052, 650),
          M(8, 800, 'Mide with its subject túatha', '米德及其属下图阿哈', 0.058, 800),
          M(8, 900, 'Mide', '米德', 0.064, 900),
          M(8, 990, 'Mide', '米德', 0.068, 990),
          M(6, 1100, 'Mide after the partitions; East Mide often lost', '屡经分割后之米德；东米德常失', 0.071, 1100)],
    THO: [M(8, 1150, 'Clare, west Limerick and north Tipperary', '克莱尔、西利默里克与北蒂珀雷里', 0.072, 1150),
          M(5, 1250, 'Clare and the lands west of the Shannon', '克莱尔与香农河以西之地', 0.047, 1250),
          M(3.5, 1400, 'Clare (the later county)', '克莱尔（后之郡）', 0.034, 1400),
          M(3.5, 1500, 'Clare', '克莱尔', 0.039, 1500)],
    DES: [M(10, 1150, 'Cork and Kerry', '科克与凯里', 0.084, 1150),
          M(7, 1220, 'Kerry and west Cork after the loss of Cork', '失科克后之凯里与科克西部', 0.062, 1220),
          M(5, 1330, 'Kerry and west Cork, without the MacCarthy Reagh and Muskerry lordships', '凯里与科克西部，不含红麦卡锡与马斯克里领地', 0.041, 1330),
          M(5, 1450, 'Kerry and west Cork', '凯里与科克西部', 0.044, 1450),
          M(5, 1540, 'Kerry and west Cork', '凯里与科克西部', 0.046, 1540)],
    CON: [M(15, 550, 'Connacht west of the Shannon; Bréifne apart', '香农河以西之康诺特；不含布雷夫尼', 0.082, 550),
          M(15, 650, 'Connacht', '康诺特', 0.091, 650),
          M(15, 750, 'Connacht', '康诺特', 0.097, 750),
          M(15, 850, 'Connacht', '康诺特', 0.101, 850),
          M(15, 900, 'Connacht', '康诺特', 0.106, 900),
          M(15, 1050, 'Connacht', '康诺特', 0.118, 1050),
          M(16, 1150, 'Connacht with the Ua Conchobair lands east of the Shannon', '康诺特连同乌阿孔霍拜尔于香农河以东之地', 0.137, 1150),
          M(15, 1200, 'Connacht', '康诺特', 0.147, 1200),
          M(2.5, 1280, 'the King\'s Five Cantreds of north Roscommon', '罗斯康芒北部之国王五坎特雷德', 0.026, 1280, 'a small Gaelic lordship; no written basis', '小型盖尔领地；无文献依据'),
          M(2.5, 1350, 'the King\'s Cantreds', '国王坎特雷德', 0.021, 1350, 'after the Black Death; no written basis', '黑死病之后；无文献依据')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. events (§4a): phase boundaries and ends explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_ = 'phase'
for pid, role in ((LEI, 'party'), (MEA, 'affected'), (THO, 'affected'), (DES, 'affected'), (CON, 'affected')):
    d.link_event('E04434', pid, role, '', source=W)                     # Anglo-Norman invasion of Ireland (1169–1171)
EVS = [
    ('Battle of Áth Senaig', '阿特塞奈之役', 'evt.battle', 738, 738, [(LEI, 'party', PH_)],
     'Áed Allán of the Cenél nEógain defeated the Laigin at Áth Senaig (Ballyshannon, County Kildare); Áed mac Colggen and Bran Becc, "two kings of Laigin", fell; the Uí Dúnlainge then held the kingship for three centuries.',
     '欧文支之艾德·阿兰于阿特塞奈（基尔代尔郡巴利香农）败拉金人；“拉金二王”艾德·麦克科尔根与布兰·贝克阵亡；此后乌伊邓兰格据王位三百年。', {'source': W + ';' + CELT_AU + ';' + ATIG}),
    ('Battle of Belach Mugna', '贝拉赫穆格纳之役', 'evt.battle', 908, 908, [(MUN, 'party', ''), (MEA, 'party', ''), (LEI, 'party', '')],
     'Flann Sinna of Mide and Cerball mac Muirecáin of Leinster defeated and killed Cormac mac Cuilennáin, king-bishop of Cashel, near Leighlinbridge.',
     '米德之弗兰·西纳与伦斯特之凯尔瓦尔·麦克穆雷坎于莱林桥附近败杀卡舍尔之主教兼国王科马克·麦克库伊莱南。', {'source': W + ';' + CELT_AU}),
    ('Battle of Clontarf', '克朗塔夫之役', 'evt.battle', 1014, 1014, [(MUN, 'party', PH_), (LEI, 'party', PH_)],
     'Brian Bóruma\'s army defeated Máel Mórda of Leinster and the Norse of Dublin and the Isles (23 April 1014); Brian and Máel Mórda were killed.',
     '布赖恩·博鲁之军败伦斯特之马尔·莫尔达与都柏林及群岛之北欧人（1014年4月23日）；布赖恩与马尔·莫尔达皆阵亡。', {'wikidata': 'Q868027', 'start_month': '4', 'start_day': '23'}),
    ('Treaty of Glanmire', '格兰迈尔条约', 'evt.partition', 1118, 1118, [(MUN, 'affected', 'end'), (THO, 'party', 'start'), (DES, 'party', 'start'), (CON, 'party', '')],
     'Tairrdelbach Ua Conchobair, king of Connacht, invaded Munster and divided it between the sons of Diarmait Ua Briain (Thomond) and Tadhg Mac Carthaigh (Desmond).',
     '康诺特王泰尔德尔巴赫·乌阿孔霍拜尔入侵芒斯特，分其地予迪亚尔米特·乌阿布里安诸子（托蒙德）与塔格·麦卡锡（德斯蒙德）。', {'source': W + ';' + CELT_AU}),
    ('Hugh de Lacy\'s grant of Meath', '休·德莱西受封米斯', 'evt.annexation', 1172, 1172, [(MEA, 'affected', 'end')],
     'Henry II granted Meath to Hugh de Lacy for the service of fifty knights (March 1172); de Lacy killed Tigernán Ua Ruairc at a parley on the Hill of Ward and took the kingdom.',
     '亨利二世以五十骑士之役封米斯予休·德莱西（1172年3月）；德莱西于沃德山会谈时杀提格南·乌阿鲁艾尔克，取其王国。', {'source': W + ';' + HI_LACY}),
    ('Richard de Burgh\'s conquest of Connacht', '理查·德伯格征服康诺特', 'evt.invasion', 1235, 1235, [(CON, 'affected', PH_)],
     'Richard de Burgh, granted Connacht by Henry III (1227), conquered the province with the justiciar\'s army; Feidlim Ó Conchobair kept the King\'s Five Cantreds of the crown.',
     '获亨利三世授予康诺特（1227年）之理查·德伯格借政法官之军征服本省；费德利姆·奥孔霍拜尔自王室保有国王五坎特雷德。', {'source': W + ';' + CELT_AC}),
    ('Battle of Callann', '卡兰之役', 'evt.battle', 1261, 1261, [(DES, 'party', '')],
     'Fínghin Mac Carthaigh defeated the Geraldines (John fitz Thomas) at Callann near Kenmare and destroyed the colonists\' castles in Desmond.',
     '芬根·麦卡锡于肯梅尔附近之卡兰败杰拉尔丁家族（约翰·菲茨托马斯），摧毁殖民者于德斯蒙德之城堡。', {'wikidata': 'Q4870614'}),
    ('Second Battle of Athenry', '第二次阿森赖之役', 'evt.battle', 1316, 1316, [(CON, 'party', '')],
     'William de Burgh and Richard de Bermingham defeated Feidlim Ó Conchobair, who had joined Edward Bruce, at Athenry (10 August 1316); Feidlim was killed.',
     '威廉·德伯格与理查·德伯明翰于阿森赖败投爱德华·布鲁斯之费德利姆·奥孔霍拜尔（1316年8月10日）；费德利姆阵亡。', {'wikidata': 'Q4141460', 'start_month': '8', 'start_day': '10'}),
    ('Battle of Dysert O\'Dea', '迪塞特奥迪之役', 'evt.battle', 1318, 1318, [(THO, 'party', '')],
     'Muircheartach Ó Briain\'s allies destroyed Richard de Clare\'s army (10 May 1318); de Clare was killed and the colonists abandoned Bunratty.',
     '穆尔赫塔赫·奥布莱恩之盟军歼灭理查·德克莱尔之军（1318年5月10日）；德克莱尔阵亡，殖民者弃邦拉蒂。', {'wikidata': 'Q4870943', 'start_month': '5', 'start_day': '10'}),
    ('Division of the kingship of Connacht', '康诺特王位之分立', 'evt.partition', 1384, 1384, [(CON, 'affected', 'end')],
     'On Ruaidrí mac Toirdelbaig\'s death "two lords were set up in Connacht": Toirdelbach Óg (Ó Conchobair Donn), inaugurated by O\'Kelly and the Clann Rickard, and Toirdelbach Ruad (Ó Conchobair Ruad).',
     '鲁艾德里·麦克托尔德尔拜卒后“康诺特立二主”：由奥凯利与克兰里卡德所立之小托尔德尔巴赫（奥孔霍拜尔·多恩）与红托尔德尔巴赫（奥孔霍拜尔·鲁阿德）。', {'source': W + ';' + AFM}),
    ('Surrender and regrant of Thomond', '托蒙德之交出再授', 'evt.treaty', 1543, 1543, [(THO, 'party', 'end'), (ENG, 'party', '')],
     'Murchadh Ó Briain surrendered the kingship of Thomond to Henry VIII at Greenwich (1 July 1543) and was created Earl of Thomond and Baron Inchiquin.',
     '穆尔哈德·奥布莱恩于格林尼治向亨利八世交出托蒙德王位（1543年7月1日），受封托蒙德伯爵与英奇昆男爵。', {'start_month': '7', 'start_day': '1'}),
    ('Renunciation of the title of Mac Murchada', '放弃麦克穆尔哈达称号', 'evt.treaty', 1550, 1550, [(LEI, 'party', 'end'), (ENG, 'party', '')],
     'Cathaoir mac Airt Caomhánach, after surprising Ferns, publicly renounced the title of Mac Murchada at a great council in Dublin (4 November 1550).',
     '卡希尔·麦克阿尔特·卡瓦纳奇袭芬斯后，于都柏林大会公开放弃“麦克穆尔哈达”称号（1550年11月4日）。', {'source': W + ';' + DNB_KAV, 'start_month': '11', 'start_day': '4'}),
    ('Creation of the Earldom of Clancare', '克兰卡尔伯爵领之册封', 'evt.treaty', 1565, 1565, [(DES, 'party', 'end'), (ENG, 'party', '')],
     'Elizabeth I created Domhnall MacCarthy Mór Earl of Clancare and Baron Valentia at Westminster (24 June 1565), on his surrender of the kingship and oath of allegiance.',
     '伊丽莎白一世于威斯敏斯特封多纳尔·大麦卡锡为克兰卡尔伯爵与瓦伦西亚男爵（1565年6月24日），以其交出王位并宣誓效忠。', {'source': W + ';' + DIB_MCM + ';' + NLI_CLA, 'start_month': '6', 'start_day': '24'})]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 8. flags (§7c): none; the Gaelic kingdoms have no attested flag (notes in s245_flag_check.py)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21): no layer for the Gaelic Irish kingdoms ("Earldom of Desmond" is the i1 earldom, X0966)

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, source=kw.pop('source', W), **kw))
X(name_en='Kingdom of Osraige (Ossory; the Mac Giolla Phádraig kings)', name_zh='奥斯雷吉王国（奥索里；麦克吉拉帕特里克诸王）', start=574, end=1194, start_precision='circa', end_precision='exact',
  outcome='filter', related_polity_id=LEI, source=W + ';' + CELT_AU,
  reason_en=('Tested (S239 C021; D3 a): a buffer kingdom between Munster and Leinster under the Dál Birn, from Colmán Mór (d. 574) to the Anglo-Norman '
             'conquest; nominally part of Munster until 859. Not a provincial over-kingdom (R2 a), so it passes only by F3 (dependants for about 25 years): '
             'Cerball mac Dúnlainge (842–888) harried Leinster for decades and kept its kings weak but "was unable to install himself as king of Leinster"; '
             'Donnchad mac Gilla Pátraic held the kingship of Leinster for six years (1033–1039). The kingdom fragmented after 1103 and the later lords of '
             'Upper Ossory (to 1541) were minor. `filter`.'),
  reason_zh=('经检验（S239 C021；D3 a）：达尔比恩治下介于芒斯特与伦斯特之间之缓冲王国，自大科尔曼（574年卒）至盎格鲁-诺曼征服；859年前名义上属芒斯特。非省级霸王国（R2 a），'
             '仅能以F3入选（以他国为属约25年）：凯尔瓦尔·麦克邓兰格（842—888年）侵扰伦斯特数十年、使其王衰弱，然“未能自立为伦斯特王”；顿哈德·麦克吉拉帕特里克据伦斯特王位六年'
             '（1033—1039年）。1103年后王国分裂，其后之上奥索里领主（至1541年）势微。`filter`。'))
X(name_en='Confederate Ireland (the Irish Catholic Confederation of Kilkenny)', name_zh='同盟爱尔兰（基尔肯尼爱尔兰天主教同盟）', start=1642, end=1649, start_precision='exact', end_precision='exact',
  outcome='i1', related_polity_id=ENG, source=W + ';' + HI_KIL,
  reason_en=('Tested (S239 C093; D4 a): the Catholic lords, gentry and clergy bound by the Oath of Association set up a General Assembly and a Supreme Council '
             'at Kilkenny (1642) that governed up to two-thirds of Ireland, with armies, a mint, taxes and envoys received in France, Spain and Rome. But the '
             'Confederates swore allegiance to Charles I, governed provisionally in his name, never claimed to be an independent government (their assembly did '
             'not even call itself a parliament) and sought a settlement within his Kingdom of Ireland; they made the Cessation (1643) and the Ormond Peaces '
             '(1646, 1649) with his lord lieutenant and dissolved themselves into the royalist government (January 1649). Under S217 R3 a a government that keeps '
             'the existing state\'s name and order is a phase of that state, and the Kingdom of Ireland is itself a dependency (X0972, i1). Cliopatria\'s '
             '"Irish Catholic Confederation" (1642–1652) was matched to P01429 in the screen (wrong match).'),
  reason_zh=('经检验（S239 C093；D4 a）：受《同盟誓约》约束之天主教贵族、士绅与教士于基尔肯尼设立大会与最高议事会（1642年），治理爱尔兰至多三分之二之地，拥有军队、铸币、赋税，'
             '其使节获法国、西班牙与罗马接待。然同盟者宣誓效忠查理一世，以其名义临时治理，从未自称独立政府（其大会甚至不自称议会），并寻求于其爱尔兰王国内之和解；与其总督订立停战'
             '协定（1643年）与奥蒙德和约（1646、1649年），并解散而并入王党政府（1649年1月）。依S217 R3 a，保留既有国家名号与秩序之政府为该国之阶段，而爱尔兰王国本身为属地'
             '（X0972，i1）。Cliopatria之“Irish Catholic Confederation”（1642—1652年）于筛查中误配至P01429。'))
X(name_en='Lesser Irish kingdoms and lordships (Brega, Uí Maine, Uí Failge, Uí Fiachrach, Fir Manach, Clann Aodha Buidhe, Ormond, Clanricarde, Mac William Íochtar, the Ó Conchobair Donn and Ruad lordships, West Mide)',
  name_zh='爱尔兰其他王国与领地（布雷加、乌伊曼尼、乌伊法尔吉、乌伊菲亚赫拉赫、菲尔马纳赫、克兰德博伊、奥蒙德、克兰里卡德、下麦克威廉、奥孔霍拜尔·多恩与鲁阿德领地、西米德）',
  start=500, end=1603, start_precision='circa', end_precision='exact', outcome='filter', related_polity_id=CON,
  reason_en=('Recorded (S239 C029; R2 a): kings of the lower grades of the law tracts (rí túaithe, ruiri) and the Gaelic and Gaelicised lordships of the later '
             'Middle Ages (about 60 around 1500; F1): below the filter of the Irish kingdoms, which counts the provincial over-kings and, by F3, a king who held '
             'others as dependants for about 25 years. Includes the two Ó Conchobair lordships after the division of 1384 (D1 a), the Ua Máel Sechlainn lords '
             'of West Mide and Clonlonan after 1184, and the Burke lordships of Clanricarde and Mac William Íochtar.'),
  reason_zh=('记录（S239 C029；R2 a）：法典所载下等之王（rí túaithe、ruiri）与中世纪晚期之盖尔及盖尔化领地（约1500年约六十个；F1）：未达爱尔兰诸王国之筛选（计省级霸王及依F3'
             '以他王为属约25年者）。包括1384年分立后之两奥孔霍拜尔领地（D1 a）、1184年后西米德与克朗洛南之乌阿马尔·赛赫兰领主，以及克兰里卡德与下麦克威廉之伯克家族领地。'))
assert XR == ['X0998', 'X0999', 'X1000'], XR
d.set_exclusion(BRE_X, related_polity_id=CON, source=W, reason='Connacht added in B6 (S245); the Ua Ruairc kingdom of Bréifne lay in the province of Connacht')

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Kamakura (rubric §5 no. 5), Ghana (no. 26), the Republic of Venice (no. 21); the neighbouring Irish and Scottish
# kingdoms of S244 (Ulaid, Ailech–Tír Eoghain, Tyrconnell, Scotland) for consistency.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Ordinary for its time: subsistence farming, recurrent dearth and raiding.', '同时代一般水平：自给农业，时有饥荒与劫掠。')
EC = g('C', 'Pastoral and subsistence economy; cattle tribute, little coin.', '畜牧与自给经济；以牛纳贡，少有货币。')
GC = g('C', 'Kingship contested within the royal kin; kings often killed.', '王位于王族内争夺；国王常遭杀害。')
CCU = g('C', 'Monastic learning shared with its neighbours.', '与邻邦共享之修院学术。')
MC = g('C', 'Wars with neighbouring kingdoms; no lasting conquests.', '与邻国交战；无持久征服。')
EL = g('C', 'Pastoral economy of a Gaelic lordship; black rents and cattle raids.', '盖尔领地之畜牧经济；黑租与劫牛。')
RT = {}
RT[MUN] = [
    CC(EC, g('C', 'Wars among the Eóganacht branches and with the Corcu Loígde.', '埃奥加纳赫特各支间及与科尔库洛伊格德之战。'), CCU, TC,
       g('C', 'Rotation of the kingship of Cashel among several branches.', '卡舍尔王位于数支间轮替。'), SC),
    CC(EC, MC, g('B', 'Lismore and Cork monasteries; Munster law schools (Bretha Nemed).', '利斯莫尔与科克修院；芒斯特法学派（《贵者之判》）。'), TC, GC, SC),
    CC(EC, g('B', 'Cathal and Feidlimid raided the Uí Néill midlands and Clonmacnoise.', '卡萨尔与费德利米德袭乌伊尼尔中部与克朗麦克诺伊斯。'),
       g('B', 'The Céli Dé reform; Feidlimid an abbot-king.', '神之仆从改革运动；费德利米德为修院长兼国王。'), TC, GC, SC),
    CC(g('C', 'The Norse towns of Limerick and Waterford brought coin and trade.', '利默里克与沃特福德之北欧城镇带来货币与贸易。'),
       g('C', 'Norse raids; Cormac killed at Belach Mugna (908).', '北欧人劫掠；科马克战死于贝拉赫穆格纳（908年）。'),
       g('B', 'Cormac mac Cuilennáin\'s glossary (Sanas Cormaic).', '科马克·麦克库伊莱南之《科马克词汇》。'), TC, GC,
       g('C', 'Viking raids and slaving in the coastal districts.', '沿海地区遭维京劫掠与掳奴。')),
    CC(g('C', 'Took the Norse towns of Limerick and Dublin with their trade.', '取利默里克与都柏林等北欧城镇及其贸易。'),
       g('B', 'Brian took the hostages of every province; victor at Glenmama (999).', '布赖恩取各省人质；格伦马马之役胜者（999年）。'),
       g('B', 'Brian\'s patronage of churches and schools; Armagh\'s "emperor of the Irish" (1005).', '布赖恩资助教堂与学校；阿马称其“爱尔兰人之皇帝”（1005年）。'), TC,
       g('B', 'Brian made the kingship of Ireland a working overkingship.', '布赖恩使爱尔兰王位成为实行之霸权。'), SC),
    CC(g('C', 'Limerick and Dublin\'s trade under Ua Briain control.', '乌阿布里安控制下之利默里克与都柏林贸易。'),
       g('B', 'Toirdelbach and Muirchertach campaigned across Ireland as high kings.', '托尔德尔巴赫与穆尔赫塔赫以至高王身份征战全岛。'),
       g('B', 'Church reform: synods of Cashel (1101) and Ráith Bressail (1111).', '教会改革：卡舍尔（1101年）与拉斯布雷赛尔（1111年）宗教会议。'), TC,
       g('B', 'Ua Briain high kings; Munster the strongest province.', '乌阿布里安至高王；芒斯特为最强之省。'), SC)]
RT[LEI] = [
    CC(EC, g('C', 'Lost the midland plains to the Uí Néill.', '中部平原失于乌伊尼尔。'), CCU, TC, GC, SC),
    CC(EC, g('B', 'Victories over the high kings at Dún Bolg (598) and Almain (722).', '于敦博尔格（598年）与阿尔曼（722年）败至高王。'),
       g('B', 'Kildare (Brigit) and Glendalough among Ireland\'s chief monasteries.', '基尔代尔（布丽吉德）与格伦达洛为爱尔兰主要修院。'), TC, GC, SC),
    CC(EC, g('C', 'Defeated at Áth Senaig; pressed by Osraige and the Norse.', '败于阿特塞奈；受奥斯雷吉与北欧人压迫。'),
       g('B', 'Tallaght and the Céli Dé; Glendalough and Kildare.', '塔拉特与神之仆从运动；格伦达洛与基尔代尔。'), TC,
       g('C', 'A stable rotation of the kingship among three septs.', '王位于三支间稳定轮替。'), SC),
    CC(EC, g('C', 'Allied with Dublin; defeated at Glenmama (999) and Clontarf (1014).', '与都柏林联盟；败于格伦马马（999年）与克朗塔夫（1014年）。'), CCU, TC,
       g('C', 'Rotation among the Uí Dúnlainge septs continued.', '乌伊邓兰格各支之轮替延续。'), SC),
    CC(EC, MC, CCU, TC, g('C', 'Short reigns; an Osraige king held Leinster (1033–1039).', '统治短促；奥斯雷吉王曾据伦斯特（1033—1039年）。'), SC),
    CC(g('B', 'Control of Dublin and Wexford, Ireland\'s chief ports.', '控制爱尔兰主要港口都柏林与韦克斯福德。'),
       g('B', 'Diarmait mac Máel na mBó took Dublin and claimed the high kingship.', '迪亚尔米特·麦克马尔·纳·莫取都柏林并争至高王位。'),
       g('B', 'The Book of Leinster (c. 1160); reformed houses at Ferns and Baltinglass.', '《伦斯特书》（约1160年）；芬斯与巴尔廷格拉斯之改革修院。'), TC, GC, SC),
    CC(g('D', 'Lost the plains to the colonists; a hill-country economy.', '平原失于殖民者；山地经济。'), MC, CCU, TC,
       g('D', 'Kingship poorly recorded; heirs killed by the colonists.', '王位记载稀少；继承人为殖民者所杀。'), SC),
    CC(EL, g('B', 'Recovered Carlow lands and levied black rent on the colony.', '收复卡洛之地并向殖民地征收黑租。'), CCU, TC, GC, SC),
    CC(EL, g('B', 'Art Óg withstood Richard II\'s two expeditions (1394–1399).', '小阿尔特抵挡理查二世两次远征（1394—1399年）。'), CCU, TC,
       g('C', 'Long reigns of Art Óg and Donnchadh; tanistry.', '小阿尔特与顿哈德久任；行坦尼斯特制。'), SC),
    CC(EL, MC, CCU, TC, g('C', 'Under Kildare\'s ascendancy; submitted in 1538.', '处基尔代尔家族优势下；1538年归顺。'), SC)]
RT[MEA] = [
    CC(EC, MC, g('B', 'Clonard and Durrow monasteries; Clonmacnoise on its border.', '克洛纳德与杜罗修院；边境之克朗麦克诺伊斯。'), TC, GC, SC),
    CC(EC, g('B', 'Máel Sechnaill I defeated the Norse and took Munster\'s hostages (858).', '马尔·赛赫纳尔一世败北欧人并取芒斯特人质（858年）。'),
       g('B', 'Clonmacnoise at its height under the kings\' patronage.', '诸王资助下之克朗麦克诺伊斯鼎盛。'), TC,
       g('B', 'Clann Cholmáin kings of Tara.', '科尔曼家族之塔拉诸王。'), SC),
    CC(EC, g('B', 'Flann Sinna defeated Munster at Belach Mugna (908).', '弗兰·西纳于贝拉赫穆格纳败芒斯特（908年）。'),
       g('B', 'The Cross of the Scriptures at Clonmacnoise (c. 909).', '克朗麦克诺伊斯之经文十字架（约909年）。'), TC,
       g('B', 'Flann Sinna king of Tara for 37 years.', '弗兰·西纳为塔拉王37年。'), SC),
    CC(EC, g('B', 'Máel Sechnaill took Dublin after Tara (980).', '塔拉之役（980年）后马尔·赛赫纳尔取都柏林。'), CCU, TC,
       g('B', 'Máel Sechnaill high king 980–1002 and 1014–1022.', '马尔·赛赫纳尔980—1002年与1014—1022年为至高王。'), SC),
    CC(EC, g('D', 'Overrun and partitioned by the provincial kings.', '屡为诸省之王侵占与分割。'), CCU, TC,
       g('D', 'Kings deposed and set up by outside kings.', '国王屡为外王所废立。'), SC)]
RT[THO] = [
    CC(g('B', 'Limerick\'s port and trade.', '利默里克之港口与贸易。'), g('C', 'Defeated at Móin Mhór (1151); held Limerick.', '败于莫因沃尔（1151年）；据利默里克。'),
       g('B', 'Limerick cathedral, Holy Cross and Killaloe.', '利默里克主教座堂、圣十字与基拉卢。'), TC, GC, SC),
    CC(EL, MC, g('B', 'Caithréim Thoirdhealbhaigh, a near-contemporary war history.', '《托尔德尔巴赫之胜》，近乎同时代之战史。'), TC,
       g('D', 'Succession wars; Thomond granted to Thomas de Clare (1276).', '继承之战；托蒙德授予托马斯·德克莱尔（1276年）。'), SC),
    CC(EL, g('B', 'Destroyed the de Clares at Dysert O\'Dea (1318).', '于迪塞特奥迪歼灭德克莱尔家族（1318年）。'),
       g('B', 'Quin and Ennis friaries; the Mac Bruaideadha poets.', '奎因与恩尼斯修士会院；麦克布鲁艾德诗人世家。'), TC, GC, SC),
    CC(EL, g('B', 'Tadhg an Chomhaid raided Ormond and Leinster.', '塔格·安·霍瓦伊德袭奥蒙德与伦斯特。'), CCU, TC, GC, SC)]
RT[DES] = [
    CC(EC, MC, g('B', 'Cormac\'s Chapel at Cashel (1127–1134), Irish Romanesque.', '卡舍尔科马克礼拜堂（1127—1134年），爱尔兰罗马式建筑。'), TC, GC, SC),
    CC(g('D', 'Lost Cork and the Lee valley to the colonists.', '科克与利河谷失于殖民者。'), g('B', 'Victory over the Geraldines at Callann (1261).', '卡兰之役胜杰拉尔丁家族（1261年）。'),
       CCU, TC, GC, SC),
    CC(EL, MC, CCU, TC, g('C', 'MacCarthy Reagh and Muskerry became lords of their own.', '红麦卡锡与马斯克里自成领主。'), SC),
    CC(EL, MC, g('C', 'Muckross friary founded (1448).', '建马克罗斯修士会院（1448年）。'), TC, g('C', 'Kings under the shadow of the earls of Desmond.', '诸王处德斯蒙德伯爵之荫蔽下。'), SC),
    CC(EL, MC, CCU, TC, g('C', 'A disputed succession (1508–1514); surrender and regrant (1565).', '继承之争（1508—1514年）；交出再授（1565年）。'), SC)]
RT[CON] = [
    CC(EC, MC, CCU, TC, GC, SC),
    CC(EC, MC, g('C', 'Guaire Aidne remembered in saga; Clonfert and Cong.', '瓜伊雷·艾德内见于传说；克朗弗特与康。'), TC, GC, SC),
    CC(EC, MC, CCU, TC, g('C', 'Rotation among the Uí Briúin branches.', '王位于乌伊布柳因各支间轮替。'), SC),
    CC(EC, g('C', 'Norse raids on the coasts and Lough Ree.', '北欧人袭沿海与里湖。'), CCU, TC, GC, SC),
    CC(EC, MC, CCU, TC, g('C', 'Conchobar\'s line held the kingship but for Fergal Ua Ruairc.', '孔霍巴尔一系据王位，唯弗加尔·乌阿鲁艾尔克中断。'), SC),
    CC(EC, MC, CCU, TC, g('C', 'Ua Conchobair and Ua Ruairc contested the kingship.', '乌阿孔霍拜尔与乌阿鲁艾尔克争夺王位。'), SC),
    CC(EC, g('B', 'Tairrdelbach\'s fleets and hostings made him high king.', '泰尔德尔巴赫之舰队与远征使其成为至高王。'),
       g('B', 'The Cross of Cong (1123); Tuam made an archbishopric (1152).', '康十字架（1123年）；蒂厄姆立为大主教座（1152年）。'),
       g('B', 'Stone castles and bridges on the Shannon (1120s), the first in Ireland.', '香农河上之石堡与桥梁（1120年代），为爱尔兰最早。'),
       g('B', 'High kings who partitioned Munster and Mide.', '分割芒斯特与米德之至高王。'), SC),
    CC(EC, MC, CCU, TC, g('C', 'Kingship contested with Anglo-Norman allies.', '借盎格鲁-诺曼盟友争夺王位。'), SC),
    CC(g('D', 'Reduced to the King\'s Cantreds held of the crown for rent.', '缩至向王室纳租而领之国王坎特雷德。'),
       g('B', 'Áed na nGall defeated the colonists at Áth an Chip (1270).', '外族之艾德于阿斯安基普败殖民者（1270年）。'), CCU, TC, GC, SC),
    CC(g('D', 'A small lordship after the losses at Athenry.', '阿森赖之败后之小领地。'), g('D', 'Crushed at Athenry (1316).', '败灭于阿森赖（1316年）。'), CCU, TC,
       g('D', 'Rival kings set up by the Burkes and the septs.', '对立诸王为伯克家族与各支所立。'), SC)]
RSRC = {MUN: W + ';' + CELT_AU, LEI: W + ';' + CELT_AU, MEA: W + ';' + CELT_AU, THO: W + ';' + AFM, DES: W + ';' + AFM, CON: W + ';' + AFM + ';' + CELT_AC}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('add:', CON)
print('phases:', PH, CON, [p['phase_id'] for p in d.phases(CON)])
print('records:', XR, 'events:', EV_IDS)
