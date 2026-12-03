"""S244 — S3-G10-B5: the Gaelic and Norse north (standards v1.57). Re-phases the Kingdom of Scotland (P00341), Dál Riata (P00230),
the Kingdom of Strathclyde (P00205), the Kingdom of the Isles (P00343) and the Kingdom of Dublin (P00347); adds the provincial
over-kingdoms of Ulaid and Ailech–Tír Eoghain (S239 R2 a) and, from the tests, Tyrconnell (D7 a) and the Lordship of the Isles (D4 a);
records Moray, Galloway, Orkney, Airgíalla, Bréifne, the Isles before Godred Crovan, Dublin after 980 and the South Isles; checks every
legacy ruler row against the enwiki lists ("List of Scottish monarchs", "List of kings of Dál Riata", "List of kings of Strathclyde",
"List of rulers of the Kingdom of the Isles", "Kingdom of Dublin", "List of kings of Ulster", "Kings of Ailech", "List of rulers of
Tyrone", "List of rulers of Tyrconnell") and an independent list where one exists (Tacitus Historical Atlas "Kings of Scotland",
Britannica "Kings and Queens of Scotland"; the Annals of Ulster in the CELT translation and the Dictionary of Irish and National
Biography for the Irish kings, through search extracts); dated attributes, per-phase measures, events, flags, administrations (W10),
crosswalk and ratings.
PROPOSED 2026-11-20 (S244); APPLIED 2026-11-20 (Xuhui: D1–D8 a; nominal ends labelled for every span that has one). Report notes/sessions/2026-11-20-S244-G10-B5.md. Template: changes/S243_G10_B4.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Strathclyde's start: 'a' c. 450 kept (Ceretic/Coroticus of St Patrick's letter, "rex Aloo" in the Armagh chapter headings) |
     'b' c. 573 (Riderch Hael, the first king of the Rock named in a near-contemporary source, Adomnán).
  D2 Dublin under F3 (S239 R2 a: the Norse town kingdoms pass only by F3, "through its York and Isles years"): 'a' ends 980 (the battle
     of Tara; afterwards a tributary town of Mide and of Munster holding Dublin and Fingal only, recorded `filter` to 1170) |
     'b' ends 1052 as in Stage 2 (Sitric Silkbeard's Dublin and Echmarcach's Dublin with Mann counted as one F3 reading).
  D3 Scotland's start (S242 D5 a, revisited as planned): 'a' 843 kept (Kenneth MacAlpin king of the Picts and of Dál Riata; the
     Annals of Ulster call his successors "king of the Picts" until Domnall II, "rí Alban", 900: a change of style, not of state) |
     'b' c. 900 (Alba; the Kingdom of the Picts P02076 extended to 900 with Kenneth's house).
  D4 The Lordship of the Isles (S239 C078): 'a' added 1336–1493 (the MacDonald lords made their own wars and treaties: Harlaw 1411,
     Inverlochy 1431, the Treaty of Westminster–Ardtornish with Edward IV 1462) | 'b' recorded i5_v3 (vassals of the Scottish crown).
  D5 Galloway (S239 C070): 'a' recorded i5_v3 (the lords served in the kings' hosts; their wars were revolts ended by deposition or
     partition: 1160, 1174–1186, 1234) | 'b' added c. 1120–1160 (Fergus, "king of the Galwegians").
  D6 The Earldom of Orkney (S239 C051): 'a' recorded i5_v1 (earls invested, deposed and installed by the Norwegian kings: 1098,
     1195, 1231, 1379) | 'b' added c. 900–1195 (the earls' own wars in Scotland and the Isles; Thorfinn the Mighty).
  D7 Tyrconnell (S239 C074): 'a' added 1201–1603 by F3 (the Ó Domhnaill held Fermanagh, Lower Connacht and north Leitrim as tributaries
     for well over 25 years in the 15th–16th centuries) | 'b' recorded `filter`.
  D8 Bréifne (S239 C055): 'a' recorded `filter` (Tigernán Ua Ruairc's hold on Mide and Dublin was a share granted and withdrawn by the
     Ua Conchobair high-kings, not 25 years of dependants) | 'b' added c. 1128–1256 by F3.

Run from the repo root:  python changes/S244_G10_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S244')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
SCO, ISL, STR, DAL, DUB = 'P00341', 'P00343', 'P00205', 'P00230', 'P00347'
PIC, NOR, ENG, CMW, YRK, WES, MEA, UK = 'P02076', 'P00356', 'P00487', 'P01429', 'P01426', 'P00235', 'P00247', 'P00859'
TAG = ('S3-G10-B5 (S244): ', 'S3-G10-B5（S244）：')
TSC = 'tacitus_scotland'

# ------------------------------------------------------------------ sources
BRSC, NRS, CELT_AU, DIB_MDS, DNB_ON, ENC_HRO, CELT_AC = ('britannica_kings_scotland', 'nrs_webster_1755', 'celt_annals_ulster',
                                                        'dib_mac_duinnsleibe', 'dnb_oneill', 'encyclopedia_hugh_roe', 'celt_annals_connacht')
for args in [
        (BRSC, 'Encyclopaedia Britannica, "Kings and Queens of Scotland" (read through a search extract, S244)',
         'https://www.britannica.com/topic/Kings-and-Queens-of-Scotland-1856934', DATE,
         'Table of the sovereigns of Scotland from Kenneth I MacAlpin (843–858) to Anne; knowledge of the early kings until Malcolm II is slim and the dating of their reigns inexact.'),
        (NRS, 'National Records of Scotland, "Webster\'s Account of the Population of Scotland in 1755" (read through a search extract, S244)',
         'https://www.nrscotland.gov.uk/research/guides/census-records/webster\'s-census-of-1755', DATE,
         'Webster\'s total of 1,265,380 is regarded as the most credible estimate of the Scottish population before 1801.'),
        (CELT_AU, 'The Annals of Ulster, translation, CELT: Corpus of Electronic Texts, University College Cork (read through search extracts, S244)',
         'https://celt.ucc.ie/published/T100001A/index.html', DATE,
         'Year-by-year entries naming the kings of Ulaid, Ailech and Tír Eoghain and the Ó Domhnaill and Ó Néill rulers (e.g. U1177 de Courcy\'s hosting into Dál nAraidi; U1397, U1461).'),
        (DIB_MDS, 'Dictionary of Irish Biography, "Mac Duinnsléibe, Ruaidrí" (cited in and read through search extracts, S244)',
         'https://www.dib.ie/biography/mac-duinnsleibe-ruaidri-a5032', DATE,
         'Ruaidrí succeeded his brother Donn Sléibe as over-king of Ulaid (1172/1173) and was defeated by John de Courcy, who founded the Earldom of Ulster.'),
        (DNB_ON, 'Dictionary of National Biography (1885–1900), articles "O\'Neill, Owen (1380?–1456)" and "O\'Neill, Henry" (Wikisource; read through search extracts, S244)',
         'https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/O%27Neill,_Owen_(1380%3F-1456)', DATE,
         'Owen (Eoghan) O\'Neill, son of Niall Óg, chief of Cinel Eoghain; Henry (Enrí Aimhréidh, d. 1392), son of Niall Mór, son of Aedh Reamhar (d. 1364).'),
        (ENC_HRO, 'Encyclopedia.com, "O\'Donnell, Hugh Roe" (New Catholic Encyclopedia and Oxford Companion entries; read through a search extract, S244)',
         'https://www.encyclopedia.com/people/history/british-and-irish-history-biographies/hugh-roe-odonnell', DATE,
         'Ruler of the autonomous Irish state of Tír Chonaill and principal ally of Hugh O\'Neill in the war of 1594–1603; c. 1571/1572–1602.'),
        (CELT_AC, 'Annála Connacht and the Annals of Loch Cé, translations, CELT (read through search extracts, S244)', 'https://celt.ucc.ie/published/T100011/index.html', DATE,
         'Entries for the Ó Domhnaill kings, e.g. LC1485 O\'Domhnaill Aedh Ruadh\'s victory over the Foreigners and Gaeidhel of Connacht.')]:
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

# ------------------------------------------------------------------ 0. vocabulary
PL = lambda pid, lat, lon, qid, why='coordinates and QID from the English Wikipedia API (S244)': d.set_term('places', pid, lat=lat, lon=lon, wikidata=qid, source=W, reason=why)
PL('place.edinburgh', '55.9533', '-3.1892', 'Q23436')
PL('place.dunadd', '56.0846', '-5.479', 'Q233579', 'hand point on the hillfort (the API has no coordinates); QID from the English Wikipedia API (S244)')
PL('place.alt_clut', '55.936', '-4.5628', 'Q2177200', 'coordinates and QID of Dumbarton Castle on the Rock, from the English Wikipedia API (S244)')
d.set_term('places', 'place.tynwald', lat='54.2017', lon='-4.6875', source=W, reason='hand point on Tynwald Hill, St John\'s (S244)')
for pid, en, zh, nen, nzh, men, mzh, c, lat, lon, q in [
        ('place.scone', 'Scone', '斯昆', 'Inauguration place of the kings of Alba and Scotland (the Stone of Scone) and a royal centre', '阿尔巴与苏格兰诸王之即位地（斯昆石）与王家中心', 'Scone', '斯昆', 'GBR', '56.418', '-3.404', 'Q852883'),
        ('place.dunfermline', 'Dunfermline', '邓弗姆林', 'Royal residence and burial place of the Scottish kings from Malcolm III to Robert I', '自马尔科姆三世至罗伯特一世为苏格兰诸王之居所与葬地', 'Dunfermline', '邓弗姆林', 'GBR', '56.0719', '-3.4393', 'Q211950'),
        ('place.govan', 'Govan', '戈万', 'Royal and church centre of the kingdom of Strathclyde after the sack of Dumbarton (870)', '敦巴顿陷落（870年）后斯特拉斯克莱德王国之王家与教会中心', 'Govan', '戈万', 'GBR', '55.8615', '-4.3083', 'Q1414040'),
        ('place.downpatrick', 'Dún Lethglaise', '敦莱斯格拉谢', 'Seat of the Dál Fiatach kings of Ulaid', '乌拉德之达尔菲亚塔赫诸王驻地', 'Downpatrick', '唐帕特里克', 'GBR', '54.322', '-5.703', 'Q1024917'),
        ('place.grianan_ailech', 'Ailech (Grianán of Aileach)', '艾莱赫（艾莱赫石堡）', 'Royal fort of the over-kings of Ailech', '艾莱赫霸王之王家石堡', 'Burt, County Donegal', '伯特（多尼戈尔郡）', 'IRL', '55.0238', '-7.4276', 'Q239599'),
        ('place.tullyhogue', 'Tulach Óc', '图拉赫奥格', 'Inauguration place of the kings of Tír Eoghain', '蒂尔欧文诸王之即位地', 'Tullyhogue, County Tyrone', '塔利霍格（蒂龙郡）', 'GBR', '54.61', '-6.7231', 'Q2459481'),
        ('place.dungannon', 'Dungannon', '邓甘嫩', 'Seat of the Ó Néill kings of Tír Eoghain', '蒂尔欧文之奥尼尔诸王驻地', 'Dungannon', '邓甘嫩', 'GBR', '54.5', '-6.77', 'Q1025602'),
        ('place.donegal', 'Donegal', '多尼戈尔', 'Donegal Castle, seat of the Ó Domhnaill kings of Tyrconnell from 1474', '多尼戈尔城堡，1474年起为蒂尔康奈尔之奥唐奈诸王驻地', 'Donegal', '多尼戈尔', 'IRL', '54.655', '-8.111', 'Q3662597'),
        ('place.finlaggan', 'Finlaggan', '芬拉根', 'Seat of the Lords of the Isles and meeting place of the Council of the Isles, Islay', '艾莱岛上群岛领主之驻地与群岛议事会会址', 'Finlaggan, Islay', '芬拉根（艾莱岛）', 'GBR', '55.8343', '-6.173', 'Q5450440')]:
    d.add_term('places', id=pid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=c, lat=lat, lon=lon, wikidata=q, source=W)
d.add_term('languages', id='lang.middle_irish', en='Middle Irish', zh='中古爱尔兰语', parent='lang.celtic', level='language', iso639_3='mga', glottocode='midd1318',
           wikidata='Q36116', note_en='The Gaelic of Ireland and Scotland from about 900 to 1200', note_zh='约900至1200年爱尔兰与苏格兰之盖尔语', source=W)
d.add_term('languages', id='lang.scottish_gaelic', en='Scottish Gaelic', zh='苏格兰盖尔语', parent='lang.celtic', level='language', iso639_3='gla', glottocode='scot1245',
           wikidata='Q9314', note_en='The Gaelic of Scotland, the language of the kings of Alba and of the Lordship of the Isles', note_zh='苏格兰之盖尔语，阿尔巴诸王与群岛领主国之语言', source=W)
d.add_term('religions', id='rel.norse_paganism', en='Norse Paganism', zh='北欧多神教', parent='rel.germanic_paganism', level='branch', wikidata='Q121617',
           note_en='The pre-Christian religion of the Scandinavians and of the Viking settlers in Britain and Ireland', note_zh='斯堪的纳维亚人及不列颠与爱尔兰维京定居者之前基督教宗教', source=W)
d.add_term('religions', id='rel.presbyterianism', en='Presbyterian Christianity', zh='基督教（长老会）', parent='rel.protestantism', level='branch', wikidata='Q178169',
           note_en='Reformed churches governed by elders and presbyteries; the Church of Scotland from 1560, established as presbyterian in 1690', note_zh='由长老与长老会治理之归正宗教会；1560年起之苏格兰教会，1690年确立为长老制', source=W)
d.add_term('titles', id='title.lord_of_the_isles', en='Lord of the Isles', zh='群岛领主', gender='m',
           note_en='Dominus Insularum, Triath nan Eilean: the style of the MacDonald lords of Islay from John of Islay (1336) to the forfeiture of 1493',
           note_zh='Dominus Insularum（盖尔语Triath nan Eilean）：自艾莱的约翰（1336年）至1493年没收之麦克唐纳家族艾莱领主之称号', source=W)
KING, QUEEN, REGT, GUAR, LOTI = 'title.king', 'title.queen', 'title.regent', 'title.guardian', 'title.lord_of_the_isles'

# ------------------------------------------------------------------ 1. polity fields, names and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
d.set_polity(SCO, source=W, enwiki='Kingdom of Scotland', wikidata='Q230791')
d.set_polity(DAL, source=W, enwiki='Dál Riata', wikidata='Q111471')
d.set_polity(STR, source=W, enwiki='Kingdom of Strathclyde', wikidata='Q225890')
d.set_polity(ISL, source=W, enwiki='Kingdom of the Isles', wikidata='Q459188')
d.set_polity(DUB, source=W, enwiki='Kingdom of Dublin', wikidata='Q436994')
d.add_name(DAL, 'alternative', 'Dalriada', '达尔里亚达', source=W, note_en='Latinised form used in older English writing', note_zh='旧英语文献所用之拉丁化形式')
d.add_name(DUB, 'alternative', 'Dyflin', '迪夫林', source=W, note_en='The Old Norse name of the town and kingdom', note_zh='该城与王国之古诺斯语名称')
d.add_name(SCO, 'conventional', 'Kingdom of the Scots', '苏格兰人的王国', source=W,
           note_en='From the late 11th century the kings styled themselves rex Scottorum, "king of Scots"', note_zh='11世纪末起诸王自称rex Scottorum，即“苏格兰人之王”')

ST(SCO, 1, (
    'Kingdom of Scotland from Kenneth MacAlpin (Cináed mac Ailpín), king of Dál Riata, who became king of the Picts about 843 (Kenneth MacAlpin\'s '
    'conquest of Pictland, E04426): the Picts\' kingdom (P02076) and Dál Riata (P00230) end in this one. D3 a: the Annals of Ulster style Kenneth '
    'and his successors "king of the Picts" until Domnall II, the first "rí Alban" (900); the change of style did not change the kingdom, its '
    'house or its centre (Scone, Forteviot), so the start stays at 843 (S242 D5 a). Lothian was gained at Carham (1018) and Strathclyde absorbed in '
    'the 11th century; Moray\'s mormaers ruled within the kingdom and twice held its throne (X record, i1). The Isles were ceded by Norway at '
    'the Treaty of Perth (1266), Orkney and Shetland pledged in 1468–1469. The Treaty of Falaise (1174–1189) made William I the English king\'s '
    'vassal with garrisons in three castles, but his government, succession and wars stayed his own (no gap). After the Maid of Norway died '
    '(1290) Edward I chose John Balliol (1292) and deposed him (1296); the Guardians fought on in Balliol\'s name until they submitted at '
    'Strathord (February 1304). Evidence tier A.'), (
    '苏格兰王国，始于达尔里阿达国王肯尼思·麦卡尔宾（Cináed mac Ailpín）约843年成为皮克特国王（肯尼思·麦卡尔宾征服皮克特兰，E04426）：皮克特王国（P02076）'
    '与达尔里阿达（P00230）至此并入。D3 a：《阿尔斯特编年史》称肯尼思及其继承者为“皮克特国王”，至多姆纳尔二世始称“阿尔巴国王”（900年）；称号之变未改变王国、王室及其中心'
    '（斯昆、福蒂维奥特），故起始仍为843年（S242 D5 a）。卡勒姆之役（1018年）得洛锡安，11世纪并斯特拉斯克莱德；马里诸督于王国内统治，两度登王位（另录，i1）。'
    '依珀斯条约（1266年）挪威割让群岛，1468—1469年奥克尼与设得兰质押归苏格兰。法莱斯条约（1174—1189年）使威廉一世为英王封臣并于三城驻军，然其政府、继承与战争仍自主'
    '（不作中断）。挪威少女卒（1290年）后爱德华一世择立约翰·巴利奥尔（1292年）又废之（1296年）；护国者以巴利奥尔之名续战，至1304年2月于斯特拉索德降英。证据等级A。'),
   W + ';' + TSC + ';' + BRSC, sp='circa', cert='probable')
ST(SCO, 2, (
    'After a gap (1304–1306: English rule after the Guardians submitted at Strathord), Robert the Bruce, heir of the royal line through David I, '
    'was crowned at Scone (25 March 1306); the kingdom, its title and its law continued (§3.3). Bannockburn (1314) and the Treaty of '
    'Edinburgh–Northampton (1328) restored its independence; Edward Balliol, crowned in 1332 with English backing, held the south as a rival '
    'until 1356. The Stewarts followed from 1371. From 1603 James VI was also king of England and Ireland (U0008); the Covenanters governed '
    'from 1638. Ends 1651: Charles II, crowned at Scone (1 January 1651), was defeated at Worcester (3 September) and Monck took Dundee; the '
    'English Parliament declared Scotland united with the Commonwealth (Tender of Union, 1652).'), (
    '经中断（1304—1306年：护国者于斯特拉索德降英后英格兰统治）后，经大卫一世承王统之罗伯特·布鲁斯于斯昆加冕（1306年3月25日）；王国、称号与法律延续（§3.3）。'
    '班诺克本之役（1314年）与爱丁堡—北安普敦条约（1328年）恢复独立；1332年在英方支持下加冕之爱德华·巴利奥尔据南部为对立君主至1356年。1371年起为斯图亚特王朝。'
    '1603年起詹姆斯六世兼为英格兰与爱尔兰国王（U0008）；1638年起盟约派执政。1651年终：查理二世于斯昆加冕（1651年1月1日），9月3日败于伍斯特，蒙克取邓迪；'
    '英格兰议会宣布苏格兰并入共和国（联合提议，1652年）。'), W + ';' + TSC + ';' + BRSC, cert='certain')
ST(SCO, 3, (
    'After a gap (1651–1660: Cromwellian conquest and union with the Commonwealth), Charles II, crowned at Scone in 1651, was restored with the '
    'Scottish Parliament and Privy Council (§3.3: 9 years). The Convention of Estates declared James VII\'s throne forfeited and offered the '
    'crown to William and Mary with the Claim of Right (April 1689). Ends 1707: the Acts of Union created the Kingdom of Great Britain (P00859, 1 May 1707).'), (
    '经中断（1651—1660年：克伦威尔征服与并入共和国）后，1651年于斯昆加冕之查理二世复辟，苏格兰议会与枢密院随之恢复（§3.3：相隔9年）。等级会议宣布詹姆斯七世丧失王位，'
    '连同《权利主张》将王冠奉予威廉与玛丽（1689年4月）。1707年终：联合法令成立大不列颠王国（P00859，1707年5月1日）。'), W + ';' + TSC + ';' + BRSC, cert='certain')
ST(DAL, 1, (
    'Dál Riata, the Gaelic kingdom of Argyll and north-east Antrim, from Fergus Mór (traditional c. 498, his death entered c. 501 in the Annals '
    'of Tigernach; the genealogical start at the first attested ruler). Áedán mac Gabráin (574–608) is well attested by Adomnán and the '
    'annals. The kings lost their Irish lands after Mag Rath (637); the Cenél nGabráin and the Cenél Loairn alternated in the kingship. Óengus '
    'mac Fergusa of the Picts struck Dál Riata (741), and Áed Find restored it (from c. 747); in the early 9th century the Duan Albanach names '
    'kings of the Pictish house (Domnall son of Caustantín). Ends c. 843, when Kenneth MacAlpin became king of the Picts and Dál Riata and '
    'Pictland formed one kingdom (P00341). Evidence tier A.'), (
    '达尔里阿达，阿盖尔与安特里姆东北之盖尔王国，始于弗格斯·莫尔（传统年代约498年，《蒂格纳赫编年史》约501年记其卒；以首位可考统治者为谱系之始）。艾丹·麦克加布兰'
    '（574—608年）见于阿多姆南与诸编年史。马格拉斯之役（637年）后失其爱尔兰领地；加布兰支与洛恩支轮流为王。皮克特之恩古斯·麦克弗格索攻破达尔里阿达（741年），'
    '艾德·芬德复国（约747年起）；9世纪初《阿尔巴之诗》列有皮克特王室之王（考斯坦丁之子多姆纳尔）。约843年终：肯尼思·麦卡尔宾成为皮克特国王，达尔里阿达与皮克特兰合为'
    '一国（P00341）。证据等级A。'), W + ';' + TSC, sp='circa', ep='circa', cert='disputed')
ST(STR, 1, (
    'The Britons of Alt Clut (Dumbarton Rock), later Strathclyde or Cumbria. D1 a: from Ceretic Guletic, the Coroticus of St Patrick\'s letter '
    '(c. 450), whom the Armagh chapter headings of the late 7th century call "rex Aloo" (king of the Rock); Riderch Hael is named by Adomnán '
    '(c. 573–612). Its kings killed Domnall Brecc at Strathcarron (642). After the Norse of Dublin sacked Dumbarton (870) the kingdom was '
    'centred on Govan and in the 10th century reached the Eamont at Penrith; its king Owain fought at Brunanburh (937) with the Scots and '
    'the Dubliners. Owain Foel, the last attested king, fought at Carham (1018) beside Malcolm II; afterwards the kingdom was absorbed by '
    'Alba. Nominal end: 1054 (Máel Coluim, "son of the king of the Cumbrians", set up by Siward of Northumbria, may have been a later king). Evidence tier A.'), (
    '阿尔特克鲁特（敦巴顿岩）之不列颠人，后称斯特拉斯克莱德或坎布里亚。D1 a：始于凯雷蒂克·古莱蒂克，即圣帕特里克书信中之科罗提库斯（约450年），7世纪末阿马之章目称其为'
    '“岩堡之王”（rex Aloo）；里德尔赫·哈尔见于阿多姆南（约573—612年）。其王于斯特拉斯卡伦（642年）杀多姆纳尔·布雷克。都柏林北欧人攻破敦巴顿（870年）后王国以戈万为中心，'
    '10世纪南抵彭里斯之伊蒙特河；其王欧文与苏格兰人、都柏林人共战布鲁南堡（937年）。末位可考国王欧文·弗尔随马尔科姆二世战于卡勒姆（1018年）；此后王国并入阿尔巴，'
    '名义终止：1054年（诺森布里亚之西沃德所立之“坎布里亚国王之子”马厄尔·科鲁伊姆或为其后之王）。证据等级A。'), W, sp='circa', ep='circa', cert='disputed')
ST(ISL, 1, (
    'Kingdom of Mann and the Isles from Godred Crovan, an Uí Ímair dynast who had fought at Stamford Bridge (1066) and won Mann at Skyhill '
    '(1079): an external house (R2), so the earlier kings of the Isles are not its start (recorded, i4). He took Dublin (c. 1091–1094), was '
    'expelled by Muirchertach Ua Briain and died on Islay (1095); his son Lagmann may have ruled from 1095. Ends 1098: Magnus Barelegs of '
    'Norway conquered the Isles, and King Edgar recognised his rule over them.'), (
    '马恩与群岛王国，始于戈德雷德·克罗万：伊瓦尔家族之人，曾战于斯坦福桥（1066年），于斯凯希尔之战（1079年）夺取马恩：外来王室（R2），故更早之群岛诸王不作其始（另录，i4）。'
    '其据都柏林（约1091—1094年），为穆尔赫塔赫·乌阿·布里安所逐，卒于艾莱岛（1095年）；其子拉格曼或自1095年为王。1098年终：挪威赤脚王马格努斯征服群岛，埃德加王承认其统治。'), W, cert='probable')
ST(ISL, 2, (
    'After a gap (1098–1103: Magnus Barelegs and his son Sigurd ruled the Isles from Norway), Godred Crovan\'s son Lagmann returned; at the '
    'Islesmen\'s request Muirchertach Ua Briain sent his nephew Domnall mac Taidc as regent for the boy Olaf (1111–1112, soon expelled), and '
    'Olaf ruled under Norwegian overlordship (to 1153). Somerled, Olaf\'s son-in-law, took the southern isles (1156) and Mann (1158) from Godred '
    'II, who returned after Somerled\'s death at Renfrew (1164) with Mann and the northern isles; Somerled\'s sons kept the South Isles (recorded, '
    'i5_v1). Ragnvald (1187–1226) did homage to King John and to the Pope (1219). Ends 1265: Magnus Olafsson died (24 November); the Treaty of '
    'Perth (1266) gave the Isles to Scotland, and Mann was governed for the Scottish and then the English kings (administration).'), (
    '经中断（1098—1103年：赤脚王马格努斯及其子西居尔自挪威统治群岛）后，戈德雷德·克罗万之子拉格曼复位；应群岛人之请，穆尔赫塔赫·乌阿·布里安遣其侄多姆纳尔·麦克泰德'
    '为幼主奥拉夫摄政（1111—1112年，旋被逐），奥拉夫在挪威宗主权下为王（至1153年）。奥拉夫之婿萨默莱德自戈德雷德二世手中取南部诸岛（1156年）与马恩（1158年），'
    '萨默莱德于伦弗鲁战死（1164年）后戈德雷德复位，领马恩与北部诸岛；萨默莱德诸子保有南群岛（另录，i5_v1）。拉格纳尔德（1187—1226年）向约翰王与教皇称臣（1219年）。'
    '1265年终：马格努斯·奥拉夫松卒（11月24日）；珀斯条约（1266年）将群岛划归苏格兰，马恩先后由苏格兰与英格兰国王治理（非政权领土）。'), W, cert='probable')
ST(DUB, 1, (
    'Norse kingdom of Dublin from Amlaíb (Óláfr), who arrived in 853 and was joined by Ímar: "kings of the foreigners" (863), they sacked '
    'Dumbarton (870), took tribute from Pictland and Ímar died "king of the Northmen of all Ireland and Britain" (873). D2 a: the Norse town '
    'kingdoms pass only by F3 (S239 R2 a), met by this dominion over the Norse of Ireland and northern Britain. Ends 902: the kings of Brega '
    'and Leinster drove the Norse from Dublin.'), (
    '都柏林北欧王国，始于853年到来之阿姆拉伊布（Óláfr），伊马尔与之会合：二人号“外族之王”（863年），攻破敦巴顿（870年），向皮克特兰征贡，伊马尔卒时称“全爱尔兰与不列颠北人之王”'
    '（873年）。D2 a：北欧城市王国仅以F3入选（S239 R2 a），此期对爱尔兰与北不列颠北欧人之统辖合之。902年终：布雷加与伦斯特诸王将北欧人逐出都柏林。'), W, cert='probable')
ST(DUB, 2, (
    'After a gap (902–917: the Norse expelled by the kings of Brega and Leinster), Sihtric Cáech, grandson of Ímar (Uí Ímair), retook Dublin. '
    'Its kings also held York (Sihtric 921–927, Amlaíb mac Gofraid 939–941, Amlaíb Cuarán 941–944 and 949–952: P01426) and Amlaíb Cuarán was '
    'king in the Isles; they defeated the Limerick Norse (937) and dominated north Leinster: the F3 years (D2 a). Ends 980: Máel Sechnaill '
    'of Mide defeated Amlaíb Cuarán at Tara and took Dublin, freeing the Uí Néill from its tribute; afterwards Dublin was tributary to Mide and, '
    'from 1000, to Brian Bórama, its kings holding Dublin and Fingal only (recorded, `filter`). Nominal end: 1170 (the Anglo-Norman capture).'), (
    '经中断（902—917年：北欧人为布雷加与伦斯特诸王所逐）后，伊马尔之孙西赫特里克·卡厄赫（伊瓦尔家族）收复都柏林。其王兼领约克（西赫特里克921—927年，阿姆莱布·麦克戈弗赖德'
    '939—941年，阿姆莱布·夸兰941—944年与949—952年：P01426），阿姆莱布·夸兰并为群岛之王；败利默里克北欧人（937年），称雄北伦斯特：此为F3之年（D2 a）。980年终：米斯之马尔·'
    '塞赫纳尔败阿姆莱布·夸兰于塔拉并取都柏林，免除乌伊尼尔对其之贡赋；此后都柏林先后向米斯与（1000年起）布里安·博鲁纳贡，其王仅领都柏林与芬格尔（另录，`filter`）。'
    '名义终止：1170年（盎格鲁-诺曼人攻占）。'), W, cert='disputed', end=980, drop_phases=True)

# ------------------------------------------------------------------ 2. adds (S239 R2 a: Ulaid and Ailech–Tír Eoghain; D7 a Tyrconnell; D4 a the Lordship of the Isles)
def ADD(fields, spans, phases, src, why, codes='GBR'):
    base = {'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': codes, 'evidence_tier': 'A'}
    base.update(fields)
    return d.add_polity(fields=base, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
SP = lambda s, e, sp, ep, cert, src, en, zh: {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
                                             'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}

ULA = ADD({'name_en': 'Kingdom of Ulaid', 'name_zh': '乌拉德王国', 'enwiki': 'Ulaid', 'wikidata': 'Q1991460', 'founder_en': 'Muiredach Muinderg', 'founder_zh': '穆雷达赫·穆因德格'},
          [SP(450, 1177, 'circa', 'exact', 'probable', W + ';' + CELT_AU + ';' + DIB_MDS, (
              'S239 C020; R2 a. The over-kingdom of the Ulaid east of the Bann (Antrim and Down, with Louth at first): one of the five "fifths" '
              '(cóiced), its king the rí Ulad or rí in Chóicid, a provincial over-king (rí ruirech) under the law tracts, so it passes the filter '
              '(F2(a)). The kingship passed between the Dál Fiatach of Dún Lethglaise and the Dál nAraidi (the Cruthin) and once the Uí Echach '
              'Cobo. From the first kings in the annals (Forga, d. c. 465; Muiredach Muinderg, d. 489); Fiachnae mac Báetáin campaigned in '
              'Britain and Congal Cáech fell at Mag Rath (637) claiming Tara. The Cenél nEógain kings of Ailech pressed it from Faughart (735) '
              'and Cráeb Tulcha (1004) and in the 12th century chose among its princes (investiture, V1 passed). Ends 1177: John de Courcy took '
              'Dún Lethglaise (February) and defeated Ruaidrí Mac Duinn Sléibe; the earldom of Ulster replaced the kingdom, whose kings were '
              'styled "king of the Irish of Ulaid" under it. Nominal end: 1201 (Ruaidrí\'s last defeat). Evidence tier A (annal obits from the 6th century).'), (
              'S239 C020；R2 a。班恩河以东之乌拉德霸王国（安特里姆与唐，初并有劳斯）：五“分”（cóiced）之一，其王称rí Ulad或rí in Chóicid，依法典为省级霸王（rí ruirech），'
              '故通过筛选（F2(a)）。王位于敦莱斯格拉谢之达尔菲亚塔赫、达尔纳赖迪（克鲁辛人）间更替，一度归乌伊埃哈赫科博。始于编年史所载最早诸王（福尔加，约465年卒；'
              '穆雷达赫·穆因德格，489年卒）；菲亚赫奈·麦克拜坦征战不列颠，孔加尔·凯赫争塔拉王位，战死于马格拉斯（637年）。艾莱赫之欧文支诸王自福哈特之役（735年）与'
              '克雷布图尔哈之役（1004年）起相逼，12世纪于其王族中择立（属授封，合V1）。1177年终：约翰·德库西取敦莱斯格拉谢（2月）并败鲁艾德里·麦克杜因·斯莱贝；阿尔斯特伯爵领'
              '取代王国，其王于伯爵领下称“乌拉德爱尔兰人之王”。名义终止：1201年（鲁艾德里最后一次战败）。证据等级A（6世纪起有编年史卒年记载）。'))],
          [P(450, 637, 'Dál Fiatach and Dál nAraidi kings to Mag Rath', '马格拉斯之役前之达尔菲亚塔赫与达尔纳赖迪诸王',
             'Long phase: from the first kings in the annals to Mag Rath (637); Báetán mac Cairill and Fiachnae mac Báetáin claimed overlordship over the Northern Uí Néill and Dál Riata, and the annals record no earlier break.',
             '长阶段：自编年史所载最早诸王至马格拉斯之役（637年）；拜坦·麦克凯里尔与菲亚赫奈·麦克拜坦称霸北乌伊尼尔与达尔里阿达，编年史未载更早之转折。'),
           P(637, 735, 'After Mag Rath', '马格拉斯之役后',
             'From Congal Cáech\'s death at Mag Rath (637): Dál Fiatach kings in Dún Lethglaise, Bécc Bairrche and Áed Róin, until Áed Róin was killed at Faughart by Áed Allán of the Cenél nEógain (735).',
             '自孔加尔·凯赫战死马格拉斯（637年）起：敦莱斯格拉谢之达尔菲亚塔赫诸王贝克·拜尔赫与艾德·罗因，至艾德·罗因于福哈特为欧文支之艾德·阿兰所杀（735年）止。'),
           P(735, 1004, 'Ulaid between Ailech and the Norse', '艾莱赫与北欧人之间之乌拉德',
             'Long phase: from Faughart (735) the Ulaid lost Louth and Conaille to the Uí Néill; Norse settlements on Strangford and Carlingford; Dál Fiatach and Dál nAraidi kings alternated without a break until Cráeb Tulcha (1004).',
             '长阶段：自福哈特之役（735年）起乌拉德失劳斯与科奈尔于乌伊尼尔；北欧人定居斯特兰福德与卡林福德；达尔菲亚塔赫与达尔纳赖迪诸王轮替，无转折，至克雷布图尔哈之役（1004年）。'),
           P(1004, 1177, 'Ua hEochada and Mac Duinn Sléibe kings', '乌阿赫奥哈达与麦克杜因·斯莱贝诸王',
             'Long phase: from Cráeb Tulcha (1004), where the Cenél nEógain killed Eochaid mac Ardgail, the kingship passed among the Ua hEochada and their rivals without a lasting break: Niall mac Eochada (1016–1063) took Dublin\'s tribute; the Mac Duinn Sléibe kings under the Meic Lochlainn, until de Courcy\'s conquest (1177).',
             '长阶段：自克雷布图尔哈之役（1004年，欧文支杀伊奥赫德·麦克阿尔德盖尔）起，王位于乌阿赫奥哈达及其对手间传递，无持久转折：尼尔·麦克伊奥哈达（1016—1063年）收都柏林之贡；麦克洛赫兰宗主下之麦克杜因·斯莱贝诸王，至德库西征服（1177年）止。')],
          W + ';' + CELT_AU, 'Ulaid c. 450–1177 (R2 a, F2(a) provincial over-kingdom)', codes='GBR;IRL')

AIL = ADD({'name_en': 'Kingdom of Tír Eoghain', 'name_zh': '蒂尔欧文王国', 'enwiki': 'Tír Eoghain', 'wikidata': 'Q953965', 'founder_en': 'Fergal mac Máele Dúin', 'founder_zh': '费尔加尔·麦克马尔·杜因'},
          [SP(700, 1603, 'circa', 'exact', 'probable', W + ';' + CELT_AU + ';' + DNB_ON, (
              'S239 C041; R2 a. The over-kingdom of the Northern Uí Néill, Ailech, under the Cenél nEógain from Fergal mac Máele Dúin (700): after '
              'Cloítech (789) its kings were always of that kindred, and it is one polity under one house (§3.2) as it became Tír Eoghain (Tyrone) '
              'when Cenél Conaill separated (1185). Its kings alternated in the kingship of Tara (Áed Oirdnide, Niall Caille, Áed Findliath, Niall '
              'Glúndub, Domnall ua Néill) and later claimed the high-kingship (Domnall Ua Lochlainn, Muirchertach Mac Lochlainn, Brian Ó Néill, '
              '1258–1260); the Ó Néill held it alone from 1241 and, from Niall Mór (1364), styled themselves kings of Ulster. A provincial kingship '
              'kept after 1169 (F2(a)). Conn Bacach\'s surrender and regrant as Earl of Tyrone (1542) did not end it: his successors were inaugurated '
              'at Tulach Óc and made their own wars until the Nine Years\' War. Ends 1603: Hugh O\'Neill submitted at Mellifont (30 March 1603) and '
              'held Tyrone as an English earldom. Nominal end: 1607 (the Flight of the Earls). Evidence tier A.'), (
              'S239 C041；R2 a。北乌伊尼尔之霸王国艾莱赫，自费尔加尔·麦克马尔·杜因（700年）起归欧文支：克洛伊特赫之役（789年）后其王皆出此支，成为蒂尔欧文（蒂龙）'
              '（1185年科奈尔支分立）后仍为同一王室之一国（§3.2）。其王轮任塔拉王（艾德·奥尔德尼德、尼尔·凯尔、艾德·芬德里亚斯、尼尔·格伦杜布、多姆纳尔·乌阿·尼尔），'
              '后争至高王位（多姆纳尔·乌阿·洛赫兰、穆尔赫塔赫·麦克洛赫兰、布赖恩·奥尼尔，1258—1260年）；1241年起奥尼尔家族独领，自尼尔·莫尔（1364年）起自称阿尔斯特王。'
              '1169年后仍保省级王位（F2(a)）。孔·巴卡赫1542年降封为蒂龙伯爵未终结其国：继任者仍于图拉赫奥格即位并自主作战，至九年战争。1603年终：休·奥尼尔于梅利丰特降服'
              '（1603年3月30日），以英格兰伯爵领有蒂龙。名义终止：1607年（伯爵出逃）。证据等级A。'))],
          [P(700, 789, 'Cenél nEógain kings of the North', '北方之欧文支诸王',
             'From Fergal mac Máele Dúin (700): Áed Allán king of Tara, Faughart (735) against the Ulaid, until Cloítech (789), where Áed Oirdnide defeated the Cenél Conaill.',
             '自费尔加尔·麦克马尔·杜因（700年）起：艾德·阿兰为塔拉王，福哈特之役（735年）败乌拉德，至克洛伊特赫之役（789年）艾德·奥尔德尼德败科奈尔支止。'),
           P(789, 980, 'Kings of Ailech and Tara', '艾莱赫兼塔拉诸王',
             'Long phase: from Cloítech (789) the kings of Ailech alternated in the kingship of Tara with Clann Cholmáin and fought the Norse (Niall Glúndub killed at Dublin, 919); no break until the death of Domnall ua Néill (980).',
             '长阶段：自克洛伊特赫之役（789年）起艾莱赫王与科尔曼支轮任塔拉王，并与北欧人作战（尼尔·格伦杜布919年战死于都柏林）；无转折，至多姆纳尔·乌阿·尼尔卒（980年）。'),
           P(980, 1083, 'Ua Néill kings', '乌阿尼尔诸王',
             'From Domnall ua Néill\'s death (980): Áed killed at Cráeb Tulcha (1004), Flaithbertach Ua Néill\'s long reign and pilgrimage to Rome (1030), until Domnall Ua Lochlainn (1083).',
             '自多姆纳尔·乌阿·尼尔卒（980年）起：艾德战死于克雷布图尔哈（1004年），弗莱斯贝塔赫·乌阿·尼尔久任并朝圣罗马（1030年），至多姆纳尔·乌阿·洛赫兰（1083年）止。'),
           P(1083, 1185, 'Meic Lochlainn kings', '麦克洛赫兰诸王',
             'From Domnall Ua Lochlainn (1083), high-king with opposition against the Uí Briain: Muirchertach Mac Lochlainn high-king (1156–1166), the Anglo-Norman landings, until the kingdom became Tír Eoghain (1185).',
             '自多姆纳尔·乌阿·洛赫兰（1083年）起，与乌伊布里安对峙之“有对手之至高王”：穆尔赫塔赫·麦克洛赫兰为至高王（1156—1166年），盎格鲁-诺曼人登陆，至王国改称蒂尔欧文（1185年）止。'),
           P(1185, 1260, 'Tír Eoghain under the Meic Lochlainn and the Ó Néill', '麦克洛赫兰与奥尼尔家族治下之蒂尔欧文',
             'From 1185 the kingdom is Tír Eoghain: the Meic Lochlainn and Ó Néill contested it until Caim Éirge (1241); Brian Ó Néill, high-king of the Irish (1258), until his death at Down (1260).',
             '1185年起王国称蒂尔欧文：麦克洛赫兰与奥尼尔两家争位至凯姆埃尔格之役（1241年）；布赖恩·奥尼尔为爱尔兰人之至高王（1258年），至其战死于唐（1260年）止。'),
           P(1260, 1364, 'Ó Néill kings after Down', '唐之役后之奥尼尔诸王',
             'From Down (1260): Aodh Buidhe, the last styled king of Ailech, and the branch of Clann Aodha Buidhe; Domhnall Ó Néill and the Bruce invasion (1315–1318); until Aodh Reamhar\'s death (1364).',
             '自唐之役（1260年）起：末位称艾莱赫王之埃·布伊及其支系；多纳尔·奥尼尔与布鲁斯入侵（1315—1318年）；至埃·拉瓦尔卒（1364年）止。'),
           P(1364, 1542, 'Ó Néill kings of Ulster', '自称阿尔斯特王之奥尼尔诸王',
             'Long phase: from Niall Mór (1364), who revived the style king of Ulster and met Richard II (1395), the Ó Néill dominated Ulster after the earldom\'s collapse; succession feuds of the Clann Éinrí Aimhréidh, no break until the surrender and regrant (1542).',
             '长阶段：自尼尔·莫尔（1364年）起，其复称阿尔斯特王并会见理查二世（1395年），伯爵领崩溃后奥尼尔称雄阿尔斯特；恩里·艾夫雷支之继承纷争，无转折，至降封再授（1542年）。'),
           P(1542, 1603, 'Earls of Tyrone and the Nine Years\' War', '蒂龙伯爵与九年战争',
             'From Conn Bacach\'s surrender and regrant as Earl of Tyrone (1542): Shane O\'Neill\'s wars (1559–1567), Turlough Luineach, Hugh O\'Neill and the Nine Years\' War with Spanish help, until Mellifont (1603).',
             '自孔·巴卡赫降封再授为蒂龙伯爵（1542年）起：肖恩·奥尼尔之战（1559—1567年）、托尔德尔瓦赫·卢伊纳赫、休·奥尼尔与得西班牙援助之九年战争，至梅利丰特（1603年）止。')],
          W + ';' + CELT_AU, 'Ailech–Tír Eoghain c. 700–1603 (R2 a, F2(a) provincial over-kingdom)', codes='GBR;IRL')
d.add_name(AIL, 'historiographic', 'Kingdom of Ailech', '艾莱赫王国', start=700, end=1185, source=W,
           note_en='The over-kingdom of the Northern Uí Néill, named after its royal fort; In Fochla ("the North") in the earliest sources', note_zh='北乌伊尼尔之霸王国，以其王家石堡得名；最早史料称In Fochla（“北方”）')
d.add_name(AIL, 'conventional', 'Tyrone', '蒂龙', start=1185, end=1603, source=W, note_en='The English form of Tír Eoghain, "the land of Eógan"', note_zh='Tír Eoghain（“欧文之地”）之英语形式')
d.add_name(ULA, 'alternative', 'Ulster', '阿尔斯特', source=W, note_en='The province named after the Ulaid; Ulidia in Latin', note_zh='以乌拉德得名之省；拉丁语作Ulidia')

TCO = ADD({'name_en': 'Kingdom of Tyrconnell', 'name_zh': '蒂尔康奈尔王国', 'enwiki': 'Tyrconnell', 'wikidata': 'Q4274522', 'founder_en': 'Éicnechán Ó Domhnaill', 'founder_zh': '艾克内汉·奥唐奈'},
          [SP(1201, 1603, 'circa', 'exact', 'probable', W + ';' + CELT_AC + ';' + ENC_HRO, (
              'S239 C074; D7 a. Tír Chonaill, the kingdom of the Cenél Conaill in Donegal, under the Ó Domhnaill from Éicnechán (1201) after Ailech '
              'divided (1185): the Cenél Conaill kings no longer acknowledged the Cenél nEógain. F3 (D7 a): in the 15th and 16th centuries the Ó '
              'Domhnaill held Fermanagh, Lower Connacht (Sligo, Moylurg, Tirawley) and north Leitrim as tributaries for well over 25 years (Aodh '
              'Ruadh 1461–1505, Aodh Dubh 1505–1537, whose obit lists the territories paying him tribute); as a gate (S123), it counts from the '
              'kingdom\'s independence. The Anglo-Normans set up Ruaidhrí Ó Canannáin after Ballyshannon (1247–1248), a prince of the Cenél Conaill '
              'royal kin (investiture, no gap). Manus\'s submission (1541) did not end it. Ends 1603: Rory O\'Donnell submitted (December 1602) and '
              'was made Earl of Tyrconnell after Mellifont (1603). Nominal end: 1607 (the Flight of the Earls). Evidence tier A.'), (
              'S239 C074；D7 a。蒂尔康奈尔，多尼戈尔之科奈尔支王国，艾莱赫分裂（1185年）后自艾克内汉（1201年）起归奥唐奈家族：科奈尔支诸王不再奉欧文支为主。F3（D7 a）：'
              '15—16世纪奥唐奈以弗马纳、下康诺特（斯莱戈、莫伊勒格、蒂罗利）与北利特里姆为纳贡属地远逾25年（埃·鲁阿1461—1505年，埃·杜夫1505—1537年，其讣文列向其纳贡之地）；'
              '作为门槛（S123），自王国独立起计。巴利香农之役后盎格鲁-诺曼人立鲁艾德里·奥卡南南（1247—1248年），其为科奈尔支王族成员（属授封，不作中断）。马努斯降服（1541年）'
              '未终结其国。1603年终：罗里·奥唐奈降服（1602年12月），梅利丰特（1603年）后受封蒂尔康奈尔伯爵。名义终止：1607年（伯爵出逃）。证据等级A。'))],
          [P(1201, 1380, 'Early Ó Domhnaill kings', '早期奥唐奈诸王',
             'Long phase: from Éicnechán (1201): Domhnall Mór, defeat at Ballyshannon (1247), Domhnall Óg\'s overlordship over Fermanagh and Bréifne, the succession feuds of the 14th century; no break until Toirdhealbhach an Fhíona (1380).',
             '长阶段：自艾克内汉（1201年）起：多纳尔·莫尔，巴利香农之败（1247年），多纳尔·奥格称霸弗马纳与布雷夫尼，14世纪继承纷争；无转折，至托尔德尔瓦赫·安·伊纳（1380年）。'),
           P(1380, 1505, 'Ó Domhnaill overlordship in Lower Connacht', '奥唐奈称霸下康诺特',
             'From Toirdhealbhach an Fhíona (1380): tribute from Lower Connacht and Fermanagh, Niall Garbh\'s captivity in England, Aodh Ruadh\'s victories in Connacht (1485) and the building of Donegal Castle (1474), until his death (1505).',
             '自托尔德尔瓦赫·安·伊纳（1380年）起：收下康诺特与弗马纳之贡，尼尔·加尔夫被囚英格兰，埃·鲁阿于康诺特之胜（1485年）与修建多尼戈尔城堡（1474年），至其卒（1505年）止。'),
           P(1505, 1603, 'Aodh Dubh to the Nine Years\' War', '自埃·杜夫至九年战争',
             'From Aodh Dubh (1505): Manus\'s submission (1541) and deposition, Farsetmore (1567) against Shane O\'Neill, Red Hugh O\'Donnell\'s war and death in Spain (1602), until Mellifont (1603).',
             '自埃·杜夫（1505年）起：马努斯降服（1541年）与被废，法塞特莫尔之役（1567年）败肖恩·奥尼尔，红休·奥唐奈之战与其卒于西班牙（1602年），至梅利丰特（1603年）止。')],
          W + ';' + CELT_AC, 'Tyrconnell c. 1201–1603 (D7 a, F3)', codes='IRL')
d.add_name(TCO, 'alternative', 'Tír Chonaill', '科纳尔之地', source=W, note_en='The Irish name, "the land of Conall"', note_zh='爱尔兰语名，“科纳尔之地”')

LOI = ADD({'name_en': 'Lordship of the Isles', 'name_zh': '群岛领主国', 'enwiki': '', 'wikidata': '', 'founder_en': 'John of Islay', 'founder_zh': '艾莱的约翰'},
          [SP(1336, 1493, 'exact', 'exact', 'probable', W + ';' + TSC, (
              'S239 C078; D4 a. The MacDonald lordship of the Hebrides and the western seaboard, heir of Somerled\'s line through Clann Domhnaill, from '
              'John of Islay, styled Dominus Insularum in his indenture with Edward Balliol (12 September 1336) and confirmed by David II (1343). The '
              'lords held of the Scottish crown but made their own wars and treaties (V3 passed): Donald fought the regent Albany at Harlaw (1411) '
              'over the earldom of Ross, Alexander\'s men won at Inverlochy (1431), and John II made the Treaty of Westminster–Ardtornish with Edward IV '
              '(1462) for a partition of Scotland. The Council of the Isles met at Finlaggan. John lost Ross (1475) and kept the Isles as a lord of '
              'Parliament (1476). Ends 1493: James IV forfeited the lordship (John died in 1503). Nominal end: 1545 (Donald Dubh, proclaimed Lord of the Isles in the risings of 1501–1506 and 1545, died in Ireland). No `enwiki`: the article "Lord of the Isles" is about '
              'the title and its holders. Evidence tier A.'), (
              'S239 C078；D4 a。赫布里底与西海岸之麦克唐纳领主国，经唐纳德支承萨默莱德之统，始于艾莱的约翰：其与爱德华·巴利奥尔订约时（1336年9月12日）自称Dominus Insularum，'
              '大卫二世予以确认（1343年）。诸领主自苏格兰王冠受封，然自主作战缔约（合V3）：唐纳德为罗斯伯爵领与摄政奥尔巴尼战于哈洛（1411年），亚历山大之部胜于因弗洛基（1431年），'
              '约翰二世与爱德华四世订威斯敏斯特—阿德托尼什条约（1462年）谋瓜分苏格兰。群岛议事会于芬拉根集会。约翰失罗斯（1475年），以议会领主身份保有群岛（1476年）。'
              '1493年终：詹姆斯四世没收领主国（约翰卒于1503年）。名义终止：1545年（黑唐纳德于1501—1506年与1545年起事中被拥为群岛领主，卒于爱尔兰）。不设`enwiki`：条目“Lord of the Isles”记该称号及其持有者。证据等级A。'))],
          [P(1336, 1423, 'John of Islay and Donald of Harlaw', '艾莱的约翰与哈洛之唐纳德',
             'From John of Islay (1336): the MacRuairi lands gained by marriage, galley levies, Donald\'s claim to Ross and the battle of Harlaw (1411), until Donald\'s death (1423).',
             '自艾莱的约翰（1336年）起：经婚姻得麦克鲁埃里领地，桨帆船征役，唐纳德争罗斯伯爵领与哈洛之役（1411年），至唐纳德卒（1423年）止。'),
           P(1423, 1493, 'Lords of the Isles and earls of Ross', '群岛领主兼罗斯伯爵',
             'From Alexander (1423), Earl of Ross from 1437: Inverlochy (1431), the Treaty of Westminster–Ardtornish (1462), the loss of Ross (1475) and Bloody Bay (c. 1481), until the forfeiture (1493).',
             '自亚历山大（1423年，1437年起兼罗斯伯爵）起：因弗洛基之役（1431年），威斯敏斯特—阿德托尼什条约（1462年），失罗斯（1475年）与血湾之役（约1481年），至被没收（1493年）止。')],
          W + ';' + TSC, 'Lordship of the Isles 1336–1493 (D4 a)')
d.add_name(LOI, 'alternative', 'Rìgh Innse Gall', '赫布里底之王国', start=1336, end=1493, source=W,
           note_en='The Gaelic style "king of the Hebrides" used by the lords\' poets; distinct from the Norse Kingdom of the Isles (P00343)', note_zh='领主之诗人所用盖尔语称号“赫布里底之王”；有别于北欧之群岛王国（P00343）')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(SCO, [P(843, 900, 'Kings of the Picts of the house of Alpín', '阿尔宾家族之皮克特诸王',
           'From Kenneth MacAlpin\'s kingship of the Picts (c. 843): Norse raids on Dunkeld and Fortriu, Constantine I killed by the Norse (877), Giric and Eochaid, until Domnall II, the first called king of Alba, died (900).',
           '自肯尼思·麦卡尔宾为皮克特王（约843年）起：北欧人袭邓凯尔德与福特鲁，康斯坦丁一世为北欧人所杀（877年），吉里克与伊奥赫德，至首称阿尔巴王之多姆纳尔二世卒（900年）止。'),
         P(900, 1034, 'Kingdom of Alba', '阿尔巴王国',
           'From Constantine II (900): the Gaelic kingdom between the Forth and the Spey; Brunanburh (937), Edinburgh taken (c. 954–962), Lothian won at Carham (1018), until the death of Malcolm II (1034), the last male of Kenneth\'s line.',
           '自康斯坦丁二世（900年）起：福斯河与斯佩河间之盖尔王国；布鲁南堡之役（937年），取爱丁堡（约954—962年），卡勒姆之役得洛锡安（1018年），至肯尼思一系末位男嗣马尔科姆二世卒（1034年）止。'),
         P(1034, 1124, 'Houses of Dunkeld and Moray', '邓凯尔德与马里王室',
           'From Duncan I (1034): Macbeth and Lulach of Moray (1040–1058), Malcolm III and Margaret, the English-backed sons of Malcolm, the Isles ceded to Magnus Barelegs (1098), until Alexander I\'s death (1124).',
           '自邓肯一世（1034年）起：马里之麦克白与卢拉赫（1040—1058年），马尔科姆三世与玛格丽特，受英格兰扶持之马尔科姆诸子，群岛割予赤脚王马格努斯（1098年），至亚历山大一世卒（1124年）止。'),
         P(1124, 1214, 'David I to William the Lion', '自大卫一世至狮子威廉',
           'From David I (1124): feudal tenures, burghs, sheriffdoms, reformed monasteries and the royal coinage; Moray subdued at Stracathro (1130); the Treaty of Falaise (1174–1189); until William\'s death (1214).',
           '自大卫一世（1124年）起：封建土地保有、自治市、郡守、改革修院与王家铸币；斯特拉卡斯罗之役平马里（1130年）；法莱斯条约（1174—1189年）；至威廉卒（1214年）止。'),
         P(1214, 1286, 'Alexander II and Alexander III', '亚历山大二世与亚历山大三世',
           'From Alexander II (1214): the Treaty of York (1237) fixed the border; Argyll subdued; Largs (1263) and the Treaty of Perth (1266) brought the Western Isles and Mann; until Alexander III\'s death (1286).',
           '自亚历山大二世（1214年）起：约克条约（1237年）定边界；平阿盖尔；拉格斯之役（1263年）与珀斯条约（1266年）得西部群岛与马恩；至亚历山大三世卒（1286年）止。'),
         P(1286, 1304, 'Interregnum, Balliol and the Guardians', '空位、巴利奥尔与护国者',
           'From Alexander III\'s death (1286): the Maid of Norway and the Guardians, the Great Cause, John Balliol (1292–1296), the English invasion, Wallace and Stirling Bridge (1297), until the Guardians submitted at Strathord (1304).',
           '自亚历山大三世卒（1286年）起：挪威少女与护国者，王位大讼，约翰·巴利奥尔（1292—1296年），英格兰入侵，华莱士与斯特灵桥之役（1297年），至护国者于斯特拉索德降英（1304年）止。'),
         P(1306, 1371, 'Bruce kings', '布鲁斯诸王',
           'From Robert I\'s coronation (1306): Bannockburn (1314), the Declaration of Arbroath (1320), the Treaty of Edinburgh–Northampton (1328), David II\'s exile and captivity and Edward Balliol\'s rival kingship (1332–1356), until 1371.',
           '自罗伯特一世加冕（1306年）起：班诺克本之役（1314年），《阿布罗斯宣言》（1320年），爱丁堡—北安普敦条约（1328年），大卫二世流亡与被俘及爱德华·巴利奥尔之对立王权（1332—1356年），至1371年止。'),
         P(1371, 1488, 'Early Stewart kings', '早期斯图亚特诸王',
           'From Robert II (1371): the Albany governorship, James I\'s captivity in England (1406–1424) and his murder (1437), the fall of the Black Douglases (1455), Orkney and Shetland pledged (1468–1469), until Sauchieburn (1488).',
           '自罗伯特二世（1371年）起：奥尔巴尼摄政，詹姆斯一世被囚英格兰（1406—1424年）及遇刺（1437年），黑道格拉斯家族覆灭（1455年），奥克尼与设得兰质押（1468—1469年），至索奇伯恩之役（1488年）止。'),
         P(1488, 1560, 'James IV to the Reformation', '自詹姆斯四世至宗教改革',
           'From James IV (1488): the forfeiture of the Lordship of the Isles (1493), the Auld Alliance, Flodden (1513), James V, Solway Moss (1542) and the minority of Mary under Arran and Mary of Guise, until the Reformation Parliament (1560).',
           '自詹姆斯四世（1488年）起：没收群岛领主国（1493年），老同盟，弗洛登之役（1513年），詹姆斯五世，索尔韦沼泽之役（1542年）与阿伦、吉斯的玛丽摄政下之玛丽幼年，至宗教改革议会（1560年）止。'),
         P(1560, 1603, 'Reformation kingdom', '宗教改革后之王国',
           'From the Reformation Parliament (1560): Mary\'s personal rule and abdication (1567), the regents Moray, Lennox, Mar and Morton, James VI\'s government and the presbyterian church, until the Union of the Crowns (1603).',
           '自宗教改革议会（1560年）起：玛丽亲政与退位（1567年），摄政莫里、伦诺克斯、马尔与莫顿，詹姆斯六世之政府与长老会教会，至王冠联合（1603年）止。'),
         P(1603, 1651, 'Union of the Crowns', '王冠联合',
           'From James VI\'s accession in England (1603): government by the Privy Council for an absent king; the National Covenant (1638), the Bishops\' Wars (1639–1640) and the Covenanter regime, until Worcester (1651).',
           '自詹姆斯六世兼承英格兰王位（1603年）起：枢密院代远在之君主治理；《民族盟约》（1638年），主教战争（1639—1640年）与盟约派政权，至伍斯特之役（1651年）止。'),
         P(1660, 1689, 'Restoration', '王政复辟',
           'From the Restoration (1660): bishops restored, the Covenanters suppressed (Bothwell Bridge, 1679), James VII\'s Catholic policy, until the Revolution (1689).',
           '自王政复辟（1660年）起：恢复主教制，镇压盟约派（博斯韦尔桥之役，1679年），詹姆斯七世之天主教政策，至光荣革命（1689年）止。'),
         P(1689, 1707, 'Revolution settlement to the Union', '自光荣革命体制至合并',
           'From the Claim of Right (1689): the presbyterian Church of Scotland (1690), Glencoe (1692), the famine of the 1690s and the Darien scheme (1698–1700), until the Acts of Union (1707).',
           '自《权利主张》（1689年）起：长老制苏格兰教会（1690年），格伦科屠杀（1692年），1690年代饥荒与达里恩计划（1698—1700年），至联合法令（1707年）止。')],
   W + ';' + TSC)
rp(DAL, [P(498, 637, 'Kings to Mag Rath', '马格拉斯之役前诸王',
           'From Fergus Mór (c. 498): Columba\'s monastery at Iona (563), Áedán mac Gabráin\'s wars in Britain and Ireland and the convention of Druim Cett (575), until Mag Rath (637).',
           '自弗格斯·莫尔（约498年）起：科伦巴建爱奥那修道院（563年），艾丹·麦克加布兰征战不列颠与爱尔兰及德鲁姆凯特会议（575年），至马格拉斯之役（637年）止。'),
         P(637, 741, 'Cenél nGabráin and Cenél Loairn', '加布兰支与洛恩支',
           'From Mag Rath (637), after which the Irish lands were lost: kings of the two kindreds alternate, Selbach of the Cenél Loairn (700–723), until Óengus mac Fergusa\'s conquest (741).',
           '自马格拉斯之役（637年，此后失爱尔兰领地）起：两支诸王轮替，洛恩支之塞尔巴赫（700—723年），至恩古斯·麦克弗格索征服（741年）止。'),
         P(741, 843, 'Áed Find to Kenneth MacAlpin', '自艾德·芬德至肯尼思·麦卡尔宾',
           'From Óengus\'s conquest (741): Áed Find\'s restoration and his war in Fortriu (768), Norse raids on Iona (from 795), kings of the Pictish house in the king-lists, until Kenneth MacAlpin (843).',
           '自恩古斯征服（741年）起：艾德·芬德复国及其征福特鲁（768年），北欧人袭爱奥那（795年起），王表中之皮克特王室诸王，至肯尼思·麦卡尔宾（843年）止。')], W + ';' + TSC)
rp(STR, [P(450, 642, 'Kings of Alt Clut', '阿尔特克鲁特诸王',
           'Long phase: from Coroticus (c. 450) and Riderch Hael (c. 573–612); the sources (Patrick, Adomnán, the Welsh genealogies) show no turning point before Strathcarron (642).',
           '长阶段：自科罗提库斯（约450年）与里德尔赫·哈尔（约573—612年）起；史料（帕特里克、阿多姆南、威尔士谱系）未见斯特拉斯卡伦之役（642年）前之转折。'),
         P(642, 870, 'Alt Clut from Strathcarron', '斯特拉斯卡伦之役后之阿尔特克鲁特',
           'Long phase: from Strathcarron (642): Bili son of Elphin and his son Bridei, king of the Picts; the Northumbrian–Pictish siege of Dumbarton (756); the annals are too thin for a further boundary until the sack of Dumbarton (870).',
           '长阶段：自斯特拉斯卡伦之役（642年）起：埃尔芬之子比利及其子、皮克特王布里代；诺森布里亚与皮克特合围敦巴顿（756年）；编年史过简，至敦巴顿陷落（870年）前无可分之界。'),
         P(870, 1018, 'Kingdom of Strathclyde (Cumbria)', '斯特拉斯克莱德（坎布里亚）王国',
           'From the sack of Dumbarton (870): the kingdom centred on Govan and grew south to the Eamont; Brunanburh (937), Edmund\'s harrying (945), until Carham (1018).',
           '自敦巴顿陷落（870年）起：王国以戈万为中心并南扩至伊蒙特河；布鲁南堡之役（937年），埃德蒙劫掠（945年），至卡勒姆之役（1018年）止。')], W)
rp(ISL, [P(1079, 1098, 'Godred Crovan', '戈德雷德·克罗万',
           'From Godred Crovan\'s conquest of Mann (1079): his rule in Dublin (c. 1091–1094), his death on Islay (1095) and Lagmann, until Magnus Barelegs (1098).',
           '自戈德雷德·克罗万征服马恩（1079年）起：其统治都柏林（约1091—1094年），卒于艾莱岛（1095年）与拉格曼，至赤脚王马格努斯（1098年）止。'),
         P(1103, 1164, 'Crovan kings under Norwegian overlordship', '挪威宗主下之克罗万诸王',
           'From Lagmann\'s return (1103): Domnall mac Taidc\'s regency, Olaf\'s long reign and Rushen Abbey (1134), Godred II and Somerled\'s seizure of the kingdom (1156–1164), until Somerled\'s death at Renfrew (1164).',
           '自拉格曼复位（1103年）起：多姆纳尔·麦克泰德摄政，奥拉夫久任与鲁申修道院（1134年），戈德雷德二世与萨默莱德夺国（1156—1164年），至萨默莱德战死于伦弗鲁（1164年）止。'),
         P(1164, 1265, 'Kingdom of Mann and the North Isles', '马恩与北群岛王国',
           'From Godred II\'s return (1164), with the South Isles held by Somerled\'s sons: Ragnvald\'s homage to England and the papacy (1219), the war of Ragnvald and Olaf the Black, Haakon IV\'s expedition (1263), until Magnus Olafsson\'s death (1265).',
           '自戈德雷德二世复位（1164年，南群岛归萨默莱德诸子）起：拉格纳尔德向英格兰与教廷称臣（1219年），拉格纳尔德与黑王奥拉夫之战，哈康四世远征（1263年），至马格努斯·奥拉夫松卒（1265年）止。')], W)
rp(DUB, [P(853, 902, 'Amlaíb, Ímar and their sons', '阿姆莱布、伊马尔及其子',
           'From Amlaíb\'s arrival (853): the longphort kings of the foreigners, the sack of Dumbarton (870), the sons of Ímar, until the expulsion of 902.',
           '自阿姆莱布到来（853年）起：长船营地之外族诸王，攻破敦巴顿（870年），伊马尔诸子，至902年被逐止。'),
         P(917, 952, 'Dublin and York', '都柏林与约克',
           'From Sihtric Cáech\'s return (917): the Uí Ímair kings in Dublin and York, Niall Glúndub killed before Dublin (919), Brunanburh (937), the Limerick Norse defeated (937), until Amlaíb Cuarán\'s last return to Dublin (952).',
           '自西赫特里克·卡厄赫复归（917年）起：伊瓦尔家族诸王兼领都柏林与约克，尼尔·格伦杜布战死都柏林城下（919年），布鲁南堡之役（937年），败利默里克北欧人（937年），至阿姆莱布·夸兰最后返都柏林（952年）止。'),
         P(952, 980, 'Amlaíb Cuarán', '阿姆莱布·夸兰',
           'From Amlaíb Cuarán\'s second reign in Dublin (952): king also in the Isles, dominant in north Leinster, until his defeat at Tara (980).',
           '自阿姆莱布·夸兰第二次于都柏林为王（952年）起：兼为群岛之王，称雄北伦斯特，至其败于塔拉（980年）止。')], W)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked against the enwiki lists and, where one exists, an independent list)
LEGACY = [SCO, DAL, STR, ISL, DUB]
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
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, REG, RIV, EFF = 'monarch', 'regent', 'rival_claimant', 'effective_ruler'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
def DEL(rid, why):
    assert rid in LEG_RIDS and rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
C, PR, DI = 'certain', 'probable', 'disputed'
CI = {'sp': 'circa'}
CE = {'sp': 'circa', 'ep': 'circa'}

LSC = ('enwiki "List of Scottish monarchs"', '英文维基“苏格兰君主列表”')
SSC = W + ';' + TSC + ';' + BRSC
RUN(SCO, [
    ('R006213', None, None, 843, 858, KING, MON, PR, 'king of the Picts from c. 843 (rex Pictorum in the Annals of Ulster); died 13 February 858', '约843年起为皮克特王（《阿尔斯特编年史》称rex Pictorum）；858年2月13日卒', 'Kenneth MacAlpin', '肯尼思·麦卡尔宾', CI),
    ('R006214', None, None, 858, 862, KING, MON, PR, 'brother of Kenneth I; died 13 April 862', '肯尼思一世之弟；862年4月13日卒'),
    ('R006215', None, None, 862, 877, KING, MON, PR, 'son of Kenneth I; killed fighting the Norse (877)', '肯尼思一世之子；与北欧人作战阵亡（877年）'),
    ('R006216', None, None, 877, 878, KING, MON, PR, 'killed by his successor Giric (878)', '为继任者吉里克所杀（878年）'),
    ('R006217', None, None, 878, 889, KING, MON, DI, 'reigned with Eochaid (the Chronicle of the Kings of Alba); expelled 889', '与伊奥赫德共治（《阿尔巴诸王编年史》）；889年被逐'),
    ('R006218', None, None, 878, 889, KING, MON, DI, 'son of Rhun of Strathclyde and a daughter of Kenneth I; named only in some king-lists, beside Giric', '斯特拉斯克莱德之伦与肯尼思一世之女所生；仅见于部分王表，与吉里克并列'),
    ('R006219', None, None, 889, 900, KING, MON, PR, 'the first called rí Alban, king of Alba, in his obit (Annals of Ulster, 900)', '其讣文首称rí Alban即阿尔巴王（《阿尔斯特编年史》，900年）'),
    ('R006220', None, None, 900, 943, KING, MON, PR, 'fought at Brunanburh (937); abdicated to the monastery of St Andrews (943)', '战于布鲁南堡（937年）；退位入圣安德鲁斯修道院（943年）'),
    ('R006221', None, None, 943, 954, KING, MON, PR, 'killed in Moray (954)', '于马里被杀（954年）'),
    ('R006222', None, None, 954, 962, KING, MON, PR, 'Edinburgh taken in his reign', '其在位时取爱丁堡'),
    ('R006223', None, None, 962, 967, KING, MON, PR, 'expelled and killed (966 or 967)', '被逐并被杀（966或967年）'),
    ('R006224', None, None, 967, 971, KING, MON, PR, 'killed by Rhydderch son of Dyfnwal of Strathclyde (971)', '为斯特拉斯克莱德迪夫恩瓦尔之子里德尔赫所杀（971年）'),
    ('R006225', None, None, 971, 995, KING, MON, PR, 'killed at Fettercairn (995)', '于费特凯恩被杀（995年）'),
    (None, 'Amlaíb', '阿姆莱布', 973, 977, KING, RIV, DI, 'son of Indulf; called king of Alba in the Annals of Tigernach when Kenneth II killed him (977): a rival king', '因德尔夫之子；肯尼思二世杀之时（977年）《蒂格纳赫编年史》称其为阿尔巴王：对立君主', 'Amlaíb mac Ilduilb', '阿姆莱布·麦克伊尔杜伊尔布', CI),
    ('R006226', None, None, 995, 997, KING, MON, PR, '', ''),
    ('R006227', None, None, 997, 1005, KING, MON, PR, 'killed at Monzievaird (25 March 1005)', '于蒙齐瓦尔德被杀（1005年3月25日）'),
    ('R006228', None, None, 1005, 1034, KING, MON, C, 'won Lothian at Carham (1018); died 25 November 1034', '卡勒姆之役得洛锡安（1018年）；1034年11月25日卒'),
    ('R006229', None, None, 1034, 1040, KING, MON, C, 'killed by Macbeth (14 August 1040)', '为麦克白所杀（1040年8月14日）'),
    ('R006230', None, None, 1040, 1057, KING, MON, C, 'mormaer of Moray; killed at Lumphanan (15 August 1057)', '马里督；于伦法南被杀（1057年8月15日）'),
    ('R006231', None, None, 1057, 1058, KING, MON, C, 'killed 17 March 1058', '1058年3月17日被杀'),
    ('R006232', None, None, 1058, 1093, KING, MON, C, 'killed at Alnwick (13 November 1093)', '于阿尼克被杀（1093年11月13日）', 'Malcolm Canmore', '大头马尔科姆'),
    ('R006233', None, None, 1093, 1097, KING, MON, C, 'deposed by Duncan II (May–November 1094) and restored, with Edmund as co-ruler; deposed by Edgar (1097)', '为邓肯二世所废（1094年5—11月）后复位，与埃德蒙共治；为埃德加所废（1097年）'),
    ('R006234', None, None, 1094, 1094, KING, MON, C, 'May–12 November 1094, with an English army', '1094年5月—11月12日，借英格兰军队'),
    ('R006235', None, None, 1097, 1107, KING, MON, C, 'installed with English help; recognised Magnus Barelegs\' rule in the Isles (1098)', '借英格兰之助即位；承认赤脚王马格努斯对群岛之统治（1098年）'),
    ('R006236', None, None, 1107, 1124, KING, MON, C, 'died 23 April 1124', '1124年4月23日卒'),
    ('R006237', None, None, 1124, 1153, KING, MON, C, 'died 24 May 1153', '1153年5月24日卒'),
    ('R006238', None, None, 1153, 1165, KING, MON, C, 'subdued Fergus of Galloway (1160)', '平加洛韦之弗格斯（1160年）'),
    ('R006239', None, None, 1165, 1214, KING, MON, C, 'the Lion; captured at Alnwick (1174), Henry II\'s vassal under the Treaty of Falaise until the Quitclaim of Canterbury (1189)', '狮子王；于阿尼克被俘（1174年），依法莱斯条约为亨利二世之封臣，至坎特伯雷放弃书（1189年）'),
    ('R006240', None, None, 1214, 1249, KING, MON, C, '', ''),
    ('R006241', None, None, 1249, 1286, KING, MON, C, 'died at Kinghorn (19 March 1286)', '卒于金霍恩（1286年3月19日）'),
    ('R006242', None, None, 1286, 1290, QUEEN, MON, C, 'the Maid of Norway, never crowned; six Guardians governed (a collective body, not entered); died in Orkney (September 1290)', '挪威少女，未加冕；由六名护国者执政（集体机构，不录）；卒于奥克尼（1290年9月）', 'Maid of Norway', '挪威少女'),
    ('R006243', None, None, 1292, 1296, KING, MON, C, 'chosen by Edward I in the Great Cause (17 November 1292); deposed 10 July 1296', '王位大讼中为爱德华一世所择（1292年11月17日）；1296年7月10日被废'),
    ('R023925', None, None, 1297, 1298, GUAR, REG, C, 'Guardian after Stirling Bridge (with Andrew Moray, d. 1297) until Falkirk (1298)', '斯特灵桥之役后为护国者（与安德鲁·莫里，1297年卒），至福尔柯克之役（1298年）'),
    ('R023926', None, None, 1298, 1300, GUAR, REG, C, 'joint Guardian with John Comyn (and Bishop Lamberton from 1299)', '与约翰·科明共任护国者（1299年起兰伯顿主教加入）'),
    ('R023927', None, None, 1298, 1304, GUAR, REG, C, 'Guardian in King John\'s name; submitted at Strathord (February 1304)', '以约翰王之名为护国者；于斯特拉索德降英（1304年2月）'),
    ('R023928', None, None, 1301, 1304, GUAR, REG, C, 'sole Guardian in King John\'s name (1301–1302), then in exile', '以约翰王之名独任护国者（1301—1302年），后流亡'),
    ('R006244', None, None, 1306, 1329, KING, MON, C, 'crowned at Scone 25 March 1306; died 7 June 1329', '1306年3月25日于斯昆加冕；1329年6月7日卒', 'Robert the Bruce', '罗伯特·布鲁斯'),
    (None, 'Thomas Randolph', '托马斯·伦道夫', 1329, 1332, GUAR, REG, C, 'Guardian for the boy David II until his death (20 July 1332)', '为幼主大卫二世之护国者，至其卒（1332年7月20日）', 'Earl of Moray', '莫里伯爵'),
    ('R006245', None, None, 1329, 1371, KING, MON, C, 'in France 1334–1341; captive in England after Neville\'s Cross (1346–1357)', '1334—1341年在法国；内维尔十字之役后被囚英格兰（1346—1357年）'),
    (None, 'Edward Balliol', '爱德华·巴利奥尔', 1332, 1356, KING, RIV, C, 'crowned at Scone (24 September 1332) after Dupplin Moor; with Edward III held southern Scotland; resigned his claim to Edward III (January 1356)', '杜普林沼泽之役后于斯昆加冕（1332年9月24日）；与爱德华三世据苏格兰南部；1356年1月将王位主张让予爱德华三世', CI),
    (None, 'Robert the Steward', '宫相罗伯特', 1346, 1357, GUAR, REG, C, 'Guardian during David II\'s captivity; later Robert II', '大卫二世被囚期间为护国者；后为罗伯特二世'),
    ('R006246', None, None, 1371, 1390, KING, MON, C, '', ''),
    ('R006247', None, None, 1390, 1406, KING, MON, C, 'born John Stewart; his brother Albany governed for much of the reign', '本名约翰·斯图亚特；其弟奥尔巴尼长期执政'),
    (None, 'Robert Stewart', '罗伯特·斯图亚特', 1406, 1420, REGT, REG, C, 'Governor of the realm during James I\'s captivity, until his death (3 September 1420)', '詹姆斯一世被囚期间为王国总督，至其卒（1420年9月3日）', 'Duke of Albany', '奥尔巴尼公爵'),
    ('R006248', None, None, 1406, 1437, KING, MON, C, 'captive in England until 1424; murdered at Perth (21 February 1437)', '至1424年被囚英格兰；于珀斯遇刺（1437年2月21日）'),
    (None, 'Murdoch Stewart', '默多克·斯图亚特', 1420, 1424, REGT, REG, C, 'Governor after his father until James I\'s return; executed 1425', '继其父任总督至詹姆斯一世归国；1425年被处决', 'Duke of Albany', '奥尔巴尼公爵'),
    ('R006249', None, None, 1437, 1460, KING, MON, C, 'killed at the siege of Roxburgh (3 August 1460)', '于罗克斯堡围城中殒命（1460年8月3日）'),
    ('R006250', None, None, 1460, 1488, KING, MON, C, 'killed after Sauchieburn (11 June 1488)', '索奇伯恩之役后被杀（1488年6月11日）'),
    ('R006251', None, None, 1488, 1513, KING, MON, C, 'killed at Flodden (9 September 1513)', '战死于弗洛登（1513年9月9日）'),
    (None, 'John Stewart', '约翰·斯图亚特', 1515, 1524, REGT, REG, C, 'Governor for the boy James V (from May 1515), mostly in France after 1517', '为幼主詹姆斯五世之总督（1515年5月起），1517年后多在法国', 'Duke of Albany', '奥尔巴尼公爵'),
    ('R006252', None, None, 1513, 1542, KING, MON, C, 'died at Falkland after Solway Moss (14 December 1542)', '索尔韦沼泽之役后卒于福克兰（1542年12月14日）'),
    ('R006253', None, None, 1542, 1567, QUEEN, MON, C, 'queen from six days old; in France 1548–1561; forced to abdicate (24 July 1567)', '出生六日即位；1548—1561年在法国；被迫退位（1567年7月24日）', 'Mary, Queen of Scots', '苏格兰女王玛丽'),
    (None, 'James Hamilton', '詹姆斯·汉密尔顿', 1543, 1554, REGT, REG, C, 'Governor for the infant Mary (January 1543 – April 1554)', '为襁褓中之玛丽任总督（1543年1月—1554年4月）', 'Earl of Arran', '阿伦伯爵'),
    (None, 'Mary of Guise', '吉斯的玛丽', 1554, 1560, REGT, REG, C, 'queen mother; regent from 12 April 1554 until her death (11 June 1560)', '太后；1554年4月12日起摄政，至其卒（1560年6月11日）'),
    ('R006254', None, None, 1567, 1625, KING, MON, C, 'king of England and Ireland from 24 March 1603 (U0008)', '1603年3月24日起兼英格兰与爱尔兰国王（U0008）'),
    (None, 'James Stewart', '詹姆斯·斯图亚特', 1567, 1570, REGT, REG, C, 'regent for the boy James VI until his assassination (23 January 1570)', '为幼主詹姆斯六世摄政，至其遇刺（1570年1月23日）', 'Earl of Moray', '莫里伯爵'),
    (None, 'Matthew Stewart', '马修·斯图亚特', 1570, 1571, REGT, REG, C, 'regent from July 1570 until killed at Stirling (4 September 1571)', '1570年7月起摄政，至于斯特灵被杀（1571年9月4日）', 'Earl of Lennox', '伦诺克斯伯爵'),
    (None, 'John Erskine', '约翰·厄斯金', 1571, 1572, REGT, REG, C, 'regent from September 1571 until his death (28 October 1572)', '1571年9月起摄政，至其卒（1572年10月28日）', 'Earl of Mar', '马尔伯爵'),
    (None, 'James Douglas', '詹姆斯·道格拉斯', 1572, 1578, REGT, REG, C, 'regent from November 1572 until he resigned (March 1578); executed 1581', '1572年11月起摄政，至辞职（1578年3月）；1581年被处决', 'Earl of Morton', '莫顿伯爵'),
    ('R006255', None, None, 1625, 1649, KING, MON, C, 'executed in London (30 January 1649)', '于伦敦被处决（1649年1月30日）'),
    ('R006256', None, None, 1649, 1651, KING, MON, C, 'proclaimed in Edinburgh (5 February 1649); crowned at Scone (1 January 1651); defeated at Worcester (3 September 1651)', '于爱丁堡被宣布为王（1649年2月5日）；于斯昆加冕（1651年1月1日）；败于伍斯特（1651年9月3日）'),
    ('R023959', None, None, 1660, 1685, KING, MON, C, 'restored May 1660; died 6 February 1685', '1660年5月复辟；1685年2月6日卒'),
    ('R006257', None, None, 1685, 1689, KING, MON, C, 'fled in December 1688; the Convention of Estates declared the throne forfeited (4 April 1689)', '1688年12月出逃；等级会议宣布其丧失王位（1689年4月4日）'),
    ('R006258', None, None, 1689, 1694, QUEEN, MON, C, 'proclaimed with William on 11 April 1689; died 28 December 1694', '1689年4月11日与威廉同被宣布为君主；1694年12月28日卒'),
    ('R006259', None, None, 1689, 1702, KING, MON, C, 'William of Orange; died 8 March 1702', '奥兰治的威廉；1702年3月8日卒', 'William III of England', '英格兰威廉三世'),
    ('R006260', None, None, 1702, 1707, QUEEN, MON, C, 'queen of Great Britain from 1 May 1707', '1707年5月1日起为大不列颠女王'),
], SSC, LSC)

LDR = ('enwiki "List of kings of Dál Riata"', '英文维基“达尔里阿达国王列表”')
RUN(DAL, [
    ('R004380', None, None, 498, 501, KING, MON, DI, 'traditional; the Annals of Tigernach enter the death of Mac Nisse Mór c. 501, perhaps the real figure behind Fergus', '传统所载；《蒂格纳赫编年史》约501年记马克尼斯·莫尔之卒，或即弗格斯之原型', CE),
    ('R004381', None, None, 501, 507, KING, MON, PR, 'death of Domangart of Kintyre in the Annals of Inisfallen (c. 507)', '《因尼斯法伦编年史》记金泰尔之多曼加特之卒（约507年）'),
    ('R004382', None, None, 507, 538, KING, MON, PR, 'said to have reigned 35 years; the enwiki table gives 507–542', '传在位35年；英文维基表作507—542年'),
    ('R004383', None, None, 538, 558, KING, MON, PR, 'the enwiki table gives 542–560', '英文维基表作542—560年'),
    ('R004384', None, None, 558, 574, KING, MON, PR, 'said to have given Iona to Columba', '传以爱奥那岛予科伦巴'),
    ('R004385', None, None, 574, 608, KING, MON, C, 'ordained by Columba (Adomnán); defeated at Degsastan (603); died c. 606–609', '由科伦巴按立（阿多姆南）；败于德格萨斯坦（603年）；约606—609年卒'),
    ('R004386', None, None, 608, 629, KING, MON, PR, '', ''),
    ('R004387', None, None, 629, 629, KING, MON, PR, 'co-ruler with Eochaid Buide; killed at Fid Eóin by Congal Cáech', '与伊奥赫德·布伊德共治；于菲德欧因为孔加尔·凯赫所杀'),
    ('R004388', None, None, 629, 642, KING, MON, C, 'defeated at Mag Rath (637); killed at Strathcarron (642)', '败于马格拉斯（637年）；战死于斯特拉斯卡伦（642年）'),
    ('R004389', None, None, 642, 650, KING, MON, DI, 'king after his father according to the Duan Albanach, presumably jointly', '据《阿尔巴之诗》继其父为王，或为共治'),
    ('R004390', None, None, 650, 654, KING, MON, PR, '', ''),
    ('R004391', None, None, 650, 660, KING, MON, PR, '', ''),
    ('R004392', None, None, 660, 673, KING, MON, PR, '', ''),
    ('R004393', None, None, 673, 688, KING, MON, PR, '', ''),
    ('R004394', None, None, 688, 696, KING, MON, PR, '', ''),
    ('R004395', None, None, 696, 697, KING, MON, PR, 'chief of the Cenél Loairn and briefly king', '洛恩支首领，曾短暂为王'),
    ('R004396', None, None, 697, 697, KING, MON, DI, 'in the Duan Albanach only', '仅见于《阿尔巴之诗》'),
    ('R004397', None, None, 697, 698, KING, MON, PR, 'deposed c. 698; killed fighting his brother Selbach (719)', '约698年被废；与其弟塞尔巴赫作战阵亡（719年）'),
    ('R004398', None, None, 698, 700, KING, MON, DI, 'perhaps a king of Dál nAraidi rather than Dál Riata', '或为达尔纳赖迪而非达尔里阿达之王'),
    ('R004399', None, None, 700, 723, KING, MON, PR, 'abdicated in favour of Dúngal and entered religion (died 730)', '让位于邓加尔并出家（730年卒）'),
    ('R004400', None, None, 723, 726, KING, MON, PR, 'deposed as king of Dál Riata (726)', '被废去达尔里阿达王位（726年）'),
    ('R004401', None, None, 726, 733, KING, MON, PR, 'took clerical status (731), died 733', '入教士之列（731年），733年卒'),
    (None, 'Alpín mac Echdach', '阿尔宾·麦克埃赫达赫', 731, 733, KING, MON, DI, 'in the Duan Albanach and the Synchronisms of Flann; the 8th-century Alpín', '见于《阿尔巴之诗》与弗兰《同步纪年》；8世纪之阿尔宾'),
    ('R004402', None, None, 728, 741, KING, MON, DI, 'in the Scottish Latin chronicles; perhaps the "Owen, king of the Picts" of Welsh sources (736 or 741)', '见于苏格兰拉丁编年史；或即威尔士史料中之“皮克特王欧文”（736或741年）', CE),
    ('R004403', None, None, 741, 744, KING, MON, DI, 'chief of the Cenél Loairn; the Tacitus atlas gives 733–736', '洛恩支首领；塔西佗地图集作733—736年', CE),
    ('R004404', None, None, 744, 747, KING, MON, DI, 'known from some Scottish chronicles', '见于部分苏格兰编年史', CE),
    ('R004405', None, None, 747, 778, KING, MON, PR, 'fought the Picts in Fortriu (768); died 778', '征战福特鲁之皮克特人（768年）；778年卒', CI),
    ('R004406', None, None, 778, 781, KING, MON, PR, 'brother of Áed Find; obit in the Annals of Ulster (781)', '艾德·芬德之弟；《阿尔斯特编年史》记其卒（781年）'),
    ('R004407', None, None, 781, 792, KING, MON, DI, 'obit as king of Dál Riata in the Annals of Ulster (792); not in the Duan Albanach', '《阿尔斯特编年史》记其以达尔里阿达王卒（792年）；不见于《阿尔巴之诗》', CI),
    (None, 'Conall mac Taidg', '科纳尔·麦克泰德', 805, 807, KING, MON, DI, 'killed in Kintyre by Conall mac Áedáin (Annals of Ulster, 807); presumed the first of two Conalls of the Duan Albanach', '于金泰尔为科纳尔·麦克艾丹所杀（《阿尔斯特编年史》，807年）；推为《阿尔巴之诗》两科纳尔之首', CI),
    (None, 'Conall mac Áedáin', '科纳尔·麦克艾丹', 807, 811, KING, MON, DI, 'reigned four years according to the Duan Albanach; dates approximate', '据《阿尔巴之诗》在位四年；年代约略', CE),
    (None, 'Domnall mac Caustantín', '多姆纳尔·麦克考斯坦丁', 811, 835, KING, MON, DI, 'son of the Pictish king Caustantín mac Fergusa; 24 years in the Duan Albanach; dates approximate', '皮克特王考斯坦丁·麦克弗格索之子；《阿尔巴之诗》载在位24年；年代约略', CE),
    ('R004408', None, None, 831, 834, KING, MON, DI, 'known from 10th-century pedigrees as father of Kenneth MacAlpin; the later chronicles place his death in Galloway (834), the enwiki table c. 841–843', '据10世纪谱系为肯尼思·麦卡尔宾之父；后世编年史记其卒于加洛韦（834年），英文维基表作约841—843年', CE),
    ('R004409', None, None, 835, 839, KING, MON, PR, 'killed with the Pictish king Eóganán fighting the Norse (839)', '与皮克特王欧加南同战北欧人阵亡（839年）', CI),
    ('R004410', None, None, 841, 843, KING, MON, PR, 'king of Dál Riata, then of the Picts (c. 843)', '先为达尔里阿达王，后为皮克特王（约843年）', 'Cináed mac Ailpín', '肯尼思·麦卡尔宾（盖尔语）', CE),
], W + ';' + TSC, LDR)

LST = ('enwiki "List of kings of Strathclyde"', '英文维基“斯特拉斯克莱德国王列表”')
RUN(STR, [
    ('R004024', None, None, 450, 450, KING, MON, DI, 'Coroticus of St Patrick\'s letter; called rex Aloo in the Armagh chapter headings (late 7th century); reign dates unknown', '圣帕特里克书信中之科罗提库斯；7世纪末阿马之章目称rex Aloo；在位年不详', 'Coroticus', '科罗提库斯', CE),
    ('R004034', None, None, 559, 573, KING, MON, DI, 'named by Adomnán as father of Riderch; his kingship is not attested', '阿多姆南称其为里德尔赫之父；其为王未见记载', CE),
    ('R004035', None, None, 573, 612, KING, MON, PR, 'Roderc son of Tothail, reigning "on the Rock of Clyde" (Adomnán); death date unreliable', '托塞尔之子罗德克，“在克莱德岩”为王（阿多姆南）；卒年不可靠', CE),
    ('R004036', None, None, 612, 621, KING, MON, DI, 'genealogy only', '仅见于谱系', CE),
    ('R004037', None, None, 621, 633, KING, MON, DI, 'genealogy only; perhaps a ghost', '仅见于谱系；或为虚构', CE),
    ('R004038', None, None, 633, 645, KING, MON, DI, 'probably the Hoan of the Annals of Ulster who killed Domnall Brecc at Strathcarron (642); his link with Alt Clut is uncertain', '或即《阿尔斯特编年史》中于斯特拉斯卡伦杀多姆纳尔·布雷克之霍安（642年）；其与阿尔特克鲁特之关系不确定', CE),
    ('R004039', None, None, 645, 658, KING, MON, PR, '"Gureit, king of Alo Cluathe", obit in the Annals of Ulster (658)', '“阿洛克卢阿斯王古雷特”，《阿尔斯特编年史》记其卒（658年）', CI),
    ('R004040', None, None, 682, 682, KING, MON, DI, 'genealogy only; died 682', '仅见于谱系；682年卒', {'sp': 'floruit'}),
    ('R004041', None, None, 693, 693, KING, MON, DI, 'genealogy only; died 693', '仅见于谱系；693年卒', {'sp': 'floruit'}),
    ('R004042', None, None, 693, 694, KING, MON, PR, 'Domnall mac Auin, king of Alt Clut (Annals of Tigernach and Ulster)', '多姆纳尔·麦克奥因，阿尔特克鲁特王（《蒂格纳赫编年史》与《阿尔斯特编年史》）'),
    ('R004043', None, None, 694, 722, KING, MON, PR, 'Bili mac Elphine, king of Alt Clut (died 722)', '比利·麦克埃尔芬，阿尔特克鲁特王（722年卒）'),
    ('R004044', None, None, 722, 750, KING, MON, PR, 'Taudar mac Bile (Annals of Tigernach); the enwiki list gives 722–752', '陶达尔·麦克比莱（《蒂格纳赫编年史》）；英文维基列表作722—752年'),
    ('R004045', None, None, 754, 760, KING, MON, DI, 'Dunnagual son of Teudubr in the Annales Cambriae (c. 760); probably king at Alt Clut', '《坎布里亚编年史》中之托杜布尔之子邓纳瓜尔（约760年）；或为阿尔特克鲁特王', CE),
    ('R004046', None, None, 760, 780, KING, MON, DI, 'genealogy only, perhaps supplied to fill a gap', '仅见于谱系，或为补缺而设', CE),
    ('R004047', None, None, 780, 798, KING, MON, DI, 'genealogy only, perhaps supplied to fill a gap', '仅见于谱系，或为补缺而设', CE),
    ('R004048', None, None, 798, 816, KING, MON, DI, 'genealogy only', '仅见于谱系', CE),
    ('R004049', None, None, 816, 816, KING, MON, DI, 'genealogy only', '仅见于谱系', {'sp': 'floruit'}),
    ('R004050', None, None, 859, 859, KING, MON, DI, 'genealogy only', '仅见于谱系', {'sp': 'floruit'}),
    ('R004051', None, None, 872, 872, KING, MON, PR, 'killed at the instigation of Constantine I (872): the last king of Alt Clut or the first of Strathclyde', '因康斯坦丁一世唆使被杀（872年）：阿尔特克鲁特末王或斯特拉斯克莱德首王', {'sp': 'floruit'}),
    (None, 'Rhun ab Arthgal', '伦·阿布阿思加尔', 872, 878, KING, MON, DI, 'son of Arthgal, married to a daughter of Kenneth I; father of Eochaid', '阿思加尔之子，娶肯尼思一世之女；伊奥赫德之父', CE),
    ('R004052', None, None, 908, 915, KING, MON, PR, 'died between 908 and 915', '卒于908至915年间', CE),
    ('R004053', None, None, 934, 937, KING, MON, PR, 'Owain of Strathclyde; attacked by Æthelstan (934) and his ally at Brunanburh (937)', '斯特拉斯克莱德之欧文；遭埃塞尔斯坦攻击（934年），布鲁南堡之役之盟友（937年）', {'sp': 'floruit', 'ep': 'floruit'}),
    ('R004054', None, None, 945, 975, KING, MON, PR, 'harried by Edmund (945); died on pilgrimage to Rome (975)', '遭埃德蒙劫掠（945年）；赴罗马朝圣途中卒（975年）', CE),
    (None, 'Rhydderch ap Dyfnwal', '里德尔赫·阿普迪夫恩瓦尔', 971, 971, KING, MON, DI, 'killed Cuilén, king of Alba (971); a possible king', '杀阿尔巴王库伦（971年）；或曾为王', {'sp': 'floruit'}),
    ('R004055', None, None, 975, 997, KING, MON, PR, 'son of Dyfnwal; died 997', '迪夫恩瓦尔之子；997年卒', CI),
    ('R004056', None, None, 1015, 1015, KING, MON, DI, 'killed 1015; a possible king', '1015年被杀；或曾为王', {'sp': 'floruit'}),
    ('R004057', None, None, 1018, 1018, KING, MON, PR, 'king of the Cumbrians at Carham (1018); the last recorded king', '卡勒姆之役中之坎布里亚王（1018年）；末位有记载之王', {'sp': 'floruit'}),
], W, LST)

LIS = ('enwiki "List of rulers of the Kingdom of the Isles"', '英文维基“群岛王国统治者列表”')
RUN(ISL, [
    ('R006283', None, None, 1079, 1095, KING, MON, C, 'won Mann at Skyhill (1079); king of Dublin c. 1091–1094; died on Islay (1095)', '斯凯希尔之战取马恩（1079年）；约1091—1094年兼都柏林王；卒于艾莱岛（1095年）', 'Gofraid Crobán', '戈弗赖德·克罗班'),
    ('R023930', None, None, 1103, 1110, KING, MON, PR, 'eldest son of Godred Crovan; possibly also 1095–1098; abdicated on crusade', '戈德雷德·克罗万长子；或亦于1095—1098年为王；让位赴十字军'),
    (None, 'Domnall mac Taidc', '多姆纳尔·麦克泰德', 1111, 1112, REGT, REG, PR, 'sent by his uncle Muirchertach Ua Briain at the Islesmen\'s request as regent for the boy Olaf; expelled for his tyranny', '应群岛人之请，其叔穆尔赫塔赫·乌阿·布里安遣其为幼主奥拉夫摄政；以暴虐被逐'),
    ('R006285', None, None, 1112, 1153, KING, MON, C, 'Olaf the Red; founded Rushen Abbey (1134); killed by his nephews (29 June 1153)', '红王奥拉夫；建鲁申修道院（1134年）；为其侄所杀（1153年6月29日）', 'Olaf the Red', '红王奥拉夫'),
    ('R006286', None, None, 1153, 1187, KING, MON, C, 'Godred the Black; expelled by Somerled (1158), in Norway until Somerled\'s death, restored 1164; died 10 November 1187', '黑王戈德雷德；为萨默莱德所逐（1158年），在挪威至萨默莱德卒，1164年复位；1187年11月10日卒', 'Godred the Black', '黑王戈德雷德'),
    (None, 'Somerled', '萨默莱德', 1156, 1164, KING, RIV, C, 'lord of Argyll, Olaf\'s son-in-law; took the southern isles after a sea battle (1156) and Mann (1158); killed at Renfrew (1164)', '阿盖尔领主，奥拉夫之婿；海战后取南部诸岛（1156年），又取马恩（1158年）；战死于伦弗鲁（1164年）', 'Somairle mac Gilla Brigte', '萨迈尔·麦克吉拉·布里格特'),
    ('R006287', None, None, 1187, 1226, KING, MON, C, 'did homage to King John (1205) and to the Pope (1219); deposed by Olaf the Black (1226), killed 1229', '向约翰王（1205年）与教皇（1219年）称臣；为黑王奥拉夫所废（1226年），1229年被杀', 'Rögnvaldr Guðrøðarson', '罗格瓦尔德·古德罗达松'),
    ('R006288', None, None, 1226, 1237, KING, MON, C, 'half-brother of Ragnvald; invested by Haakon IV', '拉格纳尔德之异母弟；受哈康四世册封'),
    ('R006289', None, None, 1237, 1248, KING, MON, C, 'confirmed by Haakon IV; drowned on his way home from Norway (1248)', '受哈康四世确认；自挪威归途中溺亡（1248年）'),
    ('R006290', None, None, 1249, 1250, KING, MON, PR, 'seized the throne after Ragnvald Olafsson was killed (May 1249, a reign of weeks, not entered); summoned to Norway and deposed by Haakon IV (1250)', '拉格纳尔德·奥拉夫松被杀（1249年5月，在位数周，不录）后夺位；被召至挪威并为哈康四世所废（1250年）'),
    ('R006291', None, None, 1252, 1265, KING, MON, C, 'invested by Haakon IV (1254); joined his expedition (1263), submitted to Alexander III (1264); died 24 November 1265', '受哈康四世册封（1254年）；随其远征（1263年），臣服亚历山大三世（1264年）；1265年11月24日卒'),
], W, LIS)

LDB = ('enwiki "Kingdom of Dublin" (list of kings)', '英文维基“都柏林王国”（国王列表）')
RUN(DUB, [
    ('R006342', None, None, 853, 871, KING, MON, PR, 'co-king; "king of the foreigners" (863); left for Norway (871)', '共治王；“外族之王”（863年）；赴挪威（871年）', 'Óláfr', '奥拉夫', CI),
    ('R006343', None, None, 857, 873, KING, MON, PR, 'co-king; died "king of the Northmen of all Ireland and Britain" (873)', '共治王；卒时称“全爱尔兰与不列颠北人之王”（873年）', 'Ívarr', '伊瓦尔', CI),
    ('R006344', None, None, 863, 867, KING, MON, PR, 'co-king, killed by his kinsmen (867)', '共治王，为其族人所杀（867年）', CI),
    (None, 'Bárid mac Ímair', '巴里德·麦克伊马尔', 873, 881, KING, MON, DI, 'probable co-king; "head of the Northmen" at his death (881)', '或为共治王；卒时称“北人之首”（881年）', 'Bárðr Ívarsson', '巴尔德·伊瓦尔松'),
    ('R006345', None, None, 881, 888, KING, MON, PR, 'killed by his kinsman (888)', '为其族人所杀（888年）'),
    ('R006346', None, None, 888, 896, KING, MON, PR, 'disputed by Sigfrid Jarl (893); killed 896', '遭西格弗里德伯爵争位（893年）；896年被杀'),
    (None, 'Ímar ua Ímair', '伊马尔·乌阿·伊马尔', 896, 902, KING, MON, DI, 'grandson of Ímar; driven from Dublin by the Irish (902); killed in Fortriu (904)', '伊马尔之孙；为爱尔兰人逐出都柏林（902年）；于福特鲁被杀（904年）', CI),
    ('R006347', None, None, 917, 921, KING, MON, C, 'retook Dublin, defeated Niall Glúndub (919); king of York 921–927', '收复都柏林，败尼尔·格伦杜布（919年）；921—927年为约克王'),
    ('R006348', None, None, 921, 934, KING, MON, C, 'grandson of Ímar; briefly at York (927)', '伊马尔之孙；曾短暂据约克（927年）'),
    ('R006349', None, None, 934, 941, KING, MON, C, 'defeated the Limerick Norse (937), fought at Brunanburh (937), king of York 939–941 (personal union)', '败利默里克北欧人（937年），战于布鲁南堡（937年），939—941年兼约克王（君合国）'),
    ('R006350', None, None, 941, 945, KING, MON, C, 'expelled by his kinsman Amlaíb Cuarán (945)', '为其族人阿姆莱布·夸兰所逐（945年）'),
    ('R006351', None, None, 945, 947, KING, MON, C, 'first reign in Dublin; previously king of York (941–944)', '第一次于都柏林为王；此前为约克王（941—944年）'),
    ('R006352', None, None, 947, 948, KING, MON, C, 'restored; killed by Congalach of Brega (948)', '复位；为布雷加之孔加拉赫所杀（948年）'),
    ('R006353', None, None, 948, 951, KING, MON, C, 'died of plague (951)', '死于瘟疫（951年）'),
    ('R006354', None, None, 952, 980, KING, MON, C, 'second reign; king also in the Isles; defeated at Tara (980) and retired to Iona, where he died (981)', '第二次在位；兼为群岛之王；败于塔拉（980年），退隐爱奥那并卒于此（981年）'),
], W, LDB)
for rid in ('R006355', 'R006356', 'R006357', 'R006358', 'R006359'):
    DEL(rid, 'D2 a: Dublin is counted only while it passed F3 (to the battle of Tara, 980); its later kings (Glúniairn, Sitric Silkbeard, Echmarcach, Ímar mac Arailt) ruled a tributary town, recorded with the exclusion row')
assert USED == LEG_RIDS, sorted(LEG_RIDS - USED)

# ---- the adds' kings (lists from enwiki; independent checks in the CELT annals, the DIB and DNB where they reach)
def NEW(pid, rows, src, lst, title=KING):
    for x in rows:
        en, zh, s, e, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        ro = kw.pop('role', MON); ti = kw.pop('title', title)
        R(pid, None, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=kw.pop('src', src), lst=lst,
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
LUL = ('enwiki "List of kings of Ulster"', '英文维基“阿尔斯特国王列表”')
NEW(ULA, [
    ('Forga mac Dalláin', '福尔加·麦克达兰', 450, 465, DI, 'first king in the list; died c. 465', '列表首王；约465年卒', CE),
    ('Muiredach Muinderg', '穆雷达赫·穆因德格', 465, 489, PR, 'obit 489', '489年卒', CI),
    ('Eochaid mac Muiredaig Muinderg', '伊奥赫德·麦克穆雷达·穆因德格', 489, 509, PR, '', ''),
    ('Cairell mac Muiredaig Muinderg', '凯雷尔·麦克穆雷达·穆因德格', 509, 532, PR, '', ''),
    ('Eochaid mac Condlai', '伊奥赫德·麦克孔德莱', 532, 553, PR, 'of the Dál nAraidi', '出自达尔纳赖迪'),
    ('Fergnae mac Óengusso Ibdaig', '费尔格奈·麦克恩古索·伊布代', 553, 557, PR, '', ''),
    ('Demmán mac Cairill', '德曼·麦克凯里尔', 557, 572, PR, '', ''),
    ('Báetán mac Cairill', '拜坦·麦克凯里尔', 572, 581, PR, 'claimed overlordship of the Northern Uí Néill and Dál Riata and Mann', '称霸北乌伊尼尔、达尔里阿达与马恩'),
    ('Áed Dub mac Suibni', '艾德·杜布·麦克苏布尼', 581, 588, PR, 'of the Dál nAraidi; died 588', '出自达尔纳赖迪；588年卒', CI),
    ('Fiachnae mac Báetáin', '菲亚赫奈·麦克拜坦', 588, 626, PR, 'Fiachnae Lurgan of the Dál nAraidi; campaigned in Britain (Bamburgh, 623)', '达尔纳赖迪之菲亚赫奈·卢尔甘；征战不列颠（班堡，623年）'),
    ('Fiachnae mac Demmáin', '菲亚赫奈·麦克德曼', 626, 627, PR, '', ''),
    ('Congal Cáech', '孔加尔·凯赫', 627, 637, PR, 'killed at Mag Rath (637) claiming the kingship of Tara', '争塔拉王位，战死于马格拉斯（637年）', 'Congal mac Scandail', '孔加尔·麦克斯坎代尔'),
    ('Dúnchad mac Fiachnai', '邓哈德·麦克菲亚赫奈', 637, 644, PR, 'died c. 644', '约644年卒', {'ep': 'circa'}),
    ('Máel Cobo mac Fiachnai', '马尔·科博·麦克菲亚赫奈', 644, 647, PR, '', ''),
    ('Blathmac mac Máele Cobo', '布拉斯马克·麦克马莱·科博', 647, 670, PR, '', ''),
    ('Congal Cennfota mac Dúnchada', '孔加尔·肯福塔·麦克邓哈达', 670, 674, PR, '', ''),
    ('Fergus mac Áedáin', '弗格斯·麦克艾丹', 674, 692, PR, '', ''),
    ('Bécc Bairrche mac Blathmaic', '贝克·拜尔赫·麦克布拉斯迈克', 692, 707, PR, 'abdicated (707)', '退位（707年）'),
    ('Cú Chuarán mac Dúngail Eilni', '库·胡阿兰·麦克邓盖尔·埃尔尼', 707, 708, PR, '', ''),
    ('Áed Róin', '艾德·罗因', 708, 735, PR, 'killed at Faughart by Áed Allán (735)', '于福哈特为艾德·阿兰所杀（735年）', 'Áed Róin mac Bécce Bairrche', '艾德·罗因·麦克贝凯·拜尔赫'),
    ('Cathussach mac Ailello', '卡苏萨赫·麦克艾列罗', 735, 749, PR, '', ''),
    ('Bressal mac Áedo Róin', '布雷萨尔·麦克艾多·罗因', 749, 750, PR, '', ''),
    ('Fiachnae mac Áedo Róin', '菲亚赫奈·麦克艾多·罗因', 750, 789, PR, '', ''),
    ('Tommaltach mac Indrechtaig', '托马尔塔赫·麦克因德雷赫塔', 789, 790, PR, '', ''),
    ('Eochaid mac Fiachnai', '伊奥赫德·麦克菲亚赫奈', 790, 810, PR, '', ''),
    ('Cairell mac Fiachnai', '凯雷尔·麦克菲亚赫奈', 810, 819, PR, '', ''),
    ('Máel Bressail mac Ailillo', '马尔·布雷萨伊尔·麦克艾利洛', 819, 825, PR, '', ''),
    ('Muiredach mac Eochada', '穆雷达赫·麦克伊奥哈达', 825, 839, PR, '', ''),
    ('Matudán mac Muiredaig', '马图丹·麦克穆雷达', 839, 857, PR, '', ''),
    ('Lethlobar mac Loingsig', '莱斯洛巴尔·麦克洛因西', 857, 873, PR, 'of the Dál nAraidi', '出自达尔纳赖迪'),
    ('Cathalán mac Indrechtaig', '卡萨兰·麦克因德雷赫塔', 857, 871, PR, 'co-king', '共治王'),
    ('Ainbíth mac Áedo', '安比斯·麦克艾多', 873, 882, PR, '', ''),
    ('Eochocán mac Áedo', '伊奥霍坎·麦克艾多', 882, 883, PR, '', ''),
    ('Airemón mac Áedo', '艾雷蒙·麦克艾多', 882, 886, PR, '', ''),
    ('Fiachnae mac Ainbítha', '菲亚赫奈·麦克安比萨', 886, 886, PR, '', ''),
    ('Bécc mac Airemóin', '贝克·麦克艾雷蒙', 886, 893, PR, '', ''),
    ('Muiredach mac Eochocáin', '穆雷达赫·麦克伊奥霍坎', 893, 895, PR, '', ''),
    ('Máel Mocheirge mac Indrechtaig', '马尔·莫赫尔格·麦克因德雷赫塔', 893, 896, PR, '', ''),
    ('Aitíth mac Laigni', '艾提斯·麦克莱格尼', 896, 898, PR, '', ''),
    ('Cenn Étig mac Lethlobair', '肯·埃提·麦克莱斯洛拜尔', 896, 900, PR, '', ''),
    ('Áed mac Eochocáin', '艾德·麦克伊奥霍坎', 898, 919, PR, 'killed beside Niall Glúndub at Dublin (919)', '与尼尔·格伦杜布同战死于都柏林（919年）'),
    ('Dubgall mac Áeda', '杜布加尔·麦克艾达', 919, 925, PR, '', ''),
    ('Loingsech mac Cinn Étig', '洛因塞赫·麦克肯·埃提', 925, 932, PR, '', ''),
    ('Eochaid mac Conaill', '伊奥赫德·麦克科奈尔', 932, 937, PR, '', ''),
    ('Matudán mac Áeda', '马图丹·麦克艾达', 937, 950, PR, '', ''),
    ('Ardgal mac Matudáin', '阿尔德加尔·麦克马图丹', 950, 970, PR, '', ''),
    ('Niall mac Áeda', '尼尔·麦克艾达', 970, 971, PR, '', ''),
    ('Áed mac Loingsig', '艾德·麦克洛因西', 971, 972, PR, '', ''),
    ('Eochaid mac Ardgail', '伊奥赫德·麦克阿尔德盖尔', 972, 1004, PR, 'killed at Cráeb Tulcha (1004)', '战死于克雷布图尔哈（1004年）'),
    ('Gilla Comgaill mac Ardgail', '吉拉·孔盖尔·麦克阿尔德盖尔', 1004, 1005, PR, '', ''),
    ('Máel Ruanaid mac Ardgail', '马尔·鲁阿奈德·麦克阿尔德盖尔', 1005, 1007, PR, '', ''),
    ('Matudán mac Domnaill', '马图丹·麦克多姆奈尔', 1007, 1007, PR, 'one of the kings of 1007', '1007年诸王之一'),
    ('Dub Tuinne mac Eochada', '杜布·图伊纳·麦克伊奥哈达', 1007, 1007, PR, '"In Torc"; one of the kings of 1007', '号“野猪”；1007年诸王之一'),
    ('Domnall mac Duib Thuinne', '多姆纳尔·麦克杜布·图伊纳', 1007, 1007, PR, 'one of the kings of 1007', '1007年诸王之一'),
    ('Muiredach mac Matudáin', '穆雷达赫·麦克马图丹', 1007, 1008, PR, '', ''),
    ('Niall mac Duib Thuinne', '尼尔·麦克杜布·图伊纳', 1007, 1016, PR, '', ''),
    ('Niall mac Eochada', '尼尔·麦克伊奥哈达', 1016, 1063, PR, 'took the tribute of Dublin (1052)', '收都柏林之贡（1052年）'),
    ('Eochaid mac Néill meic Eochada', '伊奥赫德·麦克尼尔·麦克伊奥哈达', 1062, 1062, DI, 'co-king with his father; died 1062', '与其父共治；1062年卒', {'sp': 'floruit'}),
    ('Donnchad Ua Mathgamna', '唐纳哈德·乌阿·马斯加姆纳', 1063, 1065, PR, '', ''),
    ('Cú Ulad Ua Flaithrí', '库·乌拉德·乌阿·弗莱斯里', 1065, 1071, PR, '', ''),
    ('Lochlainn Ua Máel Ruanaid', '洛赫兰·乌阿·马尔·鲁阿奈德', 1071, 1071, PR, '', ''),
    ('Donn Sléibe mac Eochada', '唐·斯莱贝·麦克伊奥哈达', 1071, 1078, PR, 'first reign; eponym of the Mac Duinn Sléibe', '第一次在位；麦克杜因·斯莱贝家族之得名祖'),
    ('Áed Meranach Ua hEochada', '艾德·梅拉纳赫·乌阿·赫奥哈达', 1078, 1080, PR, '', ''),
    ('Goll na Gorta Ua Mathgamna', '戈尔·纳·戈尔塔·乌阿·马斯加姆纳', 1080, 1081, PR, '', ''),
    ('Donn Sléibe mac Eochada', '唐·斯莱贝·麦克伊奥哈达', 1081, 1091, PR, 'second reign', '第二次在位'),
    ('Donnchad mac Duinn Sléibe', '唐纳哈德·麦克杜因·斯莱贝', 1091, 1095, PR, 'first reign', '第一次在位'),
    ('Eochaid mac Duinn Sléibe', '伊奥赫德·麦克杜因·斯莱贝', 1095, 1099, PR, 'first reign', '第一次在位'),
    ('Donnchad mac Duinn Sléibe', '唐纳哈德·麦克杜因·斯莱贝', 1099, 1099, PR, 'second reign', '第二次在位'),
    ('Eochaid mac Duinn Sléibe', '伊奥赫德·麦克杜因·斯莱贝', 1099, 1108, PR, 'second reign', '第二次在位'),
    ('Donnchad mac Duinn Sléibe', '唐纳哈德·麦克杜因·斯莱贝', 1108, 1113, PR, 'third reign', '第三次在位'),
    ('Áed mac Duinn Sléibe', '艾德·麦克杜因·斯莱贝', 1113, 1127, PR, '', ''),
    ('Eochaid Ua Mathgamna', '伊奥赫德·乌阿·马斯加姆纳', 1113, 1127, PR, 'rival king', '对立之王'),
    ('Ragnall Ua hEochada', '拉格纳尔·乌阿·赫奥哈达', 1127, 1131, PR, '', ''),
    ('Cú Ulad Mac Duinn Sléibe', '库·乌拉德·麦克杜因·斯莱贝', 1131, 1157, PR, '', '', 'Cú Ulad mac Conchobair Chisenaig', '库·乌拉德·麦克孔霍拜尔·基塞奈'),
    ('Áed mac Con Ulad Mac Duinn Sléibe', '艾德·麦克孔·乌拉德·麦克杜因·斯莱贝', 1157, 1158, PR, '', ''),
    ('Eochaid mac Con Ulad Mac Duinn Sléibe', '伊奥赫德·麦克孔·乌拉德·麦克杜因·斯莱贝', 1158, 1166, PR, 'seized and blinded by Muirchertach Mac Lochlainn (1166)', '为穆尔赫塔赫·麦克洛赫兰所擒并刺瞎（1166年）'),
    ('Magnus mac Con Ulad Mac Duinn Sléibe', '马格努斯·麦克孔·乌拉德·麦克杜因·斯莱贝', 1166, 1171, PR, '', ''),
    ('Donn Sléibe mac Con Ulad Mac Duinn Sléibe', '唐·斯莱贝·麦克孔·乌拉德·麦克杜因·斯莱贝', 1171, 1172, PR, '', ''),
    ('Ruaidrí mac Con Ulad Mac Duinn Sléibe', '鲁艾德里·麦克孔·乌拉德·麦克杜因·斯莱贝', 1172, 1177, C, 'succeeded his brother (1172/1173); defeated by John de Courcy (1177) and king of the Irish of Ulaid under the earldom until 1201', '继其兄（1172/1173年）；为约翰·德库西所败（1177年），伯爵领下为乌拉德爱尔兰人之王至1201年', 'Rory MacDonlevy', '罗里·麦克唐利维', {'src': W + ';' + DIB_MDS + ';' + CELT_AU}),
], W + ';' + CELT_AU, LUL)
LAI = ('enwiki "Kings of Ailech" (to 1185) and "List of rulers of Tyrone" (from 1185)', '英文维基“艾莱赫国王”（至1185年）与“蒂龙统治者列表”（1185年起）')
NEW(AIL, [
    ('Fergal mac Máele Dúin', '费尔加尔·麦克马莱·杜因', 700, 722, PR, 'king of Tara from 710; killed at Allen (11 December 722)', '710年起为塔拉王；战死于艾伦（722年12月11日）', CI),
    ('Áed Allán', '艾德·阿兰', 722, 743, PR, 'king of Tara; won at Faughart (735)', '塔拉王；胜于福哈特（735年）', 'Áed Allán mac Fergaile', '艾德·阿兰·麦克费尔盖尔'),
    ('Niall Frossach', '尼尔·弗罗萨赫', 743, 770, PR, 'king of Tara from 763; abdicated (770), died at Iona (778)', '763年起为塔拉王；退位（770年），卒于爱奥那（778年）'),
    ('Máel Dúin mac Áedo Alláin', '马尔·杜因·麦克艾多·阿兰', 770, 788, PR, '', ''),
    ('Áed Oirdnide', '艾德·奥尔德尼德', 788, 819, PR, 'won at Cloítech (789); king of Tara from 797', '胜于克洛伊特赫（789年）；797年起为塔拉王', 'Áed Oirdnide mac Néill', '艾德·奥尔德尼德·麦克尼尔'),
    ('Murchad mac Máele Dúin', '穆尔哈德·麦克马莱·杜因', 819, 823, PR, '', ''),
    ('Niall Caille', '尼尔·凯尔', 823, 846, PR, 'king of Tara from 833; drowned in the Callan (846)', '833年起为塔拉王；溺于卡兰河（846年）', 'Niall Caille mac Áeda', '尼尔·凯尔·麦克艾达'),
    ('Máel Dúin mac Áeda', '马尔·杜因·麦克艾达', 846, 867, PR, '', ''),
    ('Áed Findliath', '艾德·芬德里亚斯', 855, 879, PR, 'king of Tara from 862; died 20 November 879', '862年起为塔拉王；879年11月20日卒', 'Áed Findliath mac Néill', '艾德·芬德里亚斯·麦克尼尔', CI),
    ('Murchad mac Máele Dúin', '穆尔哈德·麦克马莱·杜因', 879, 887, PR, 'a second king of the name', '同名之第二王'),
    ('Flaithbertach mac Murchado', '弗莱斯贝塔赫·麦克穆尔哈多', 887, 896, PR, '', ''),
    ('Domnall mac Áeda', '多姆纳尔·麦克艾达', 887, 915, PR, 'retired to religion; died 915', '出家；915年卒'),
    ('Niall Glúndub', '尼尔·格伦杜布', 896, 919, PR, 'king of Tara from 916; killed attacking Dublin (15 September 919)', '916年起为塔拉王；攻都柏林战死（919年9月15日）', 'Niall Glúndub mac Áeda', '尼尔·格伦杜布·麦克艾达'),
    ('Flaithbertach mac Domnaill', '弗莱斯贝塔赫·麦克多姆奈尔', 916, 919, PR, '', ''),
    ('Fergal mac Domnaill', '费尔加尔·麦克多姆奈尔', 919, 938, PR, '', ''),
    ('Muirchertach mac Néill', '穆尔赫塔赫·麦克尼尔', 938, 943, PR, 'of the Leather Cloaks; his circuit of Ireland (941); killed by the Norse (26 February 943)', '号“皮斗篷”；巡行爱尔兰（941年）；为北欧人所杀（943年2月26日）'),
    ('Domnall ua Néill', '多姆纳尔·乌阿·尼尔', 943, 980, PR, 'king of Tara from 956; died 980', '956年起为塔拉王；980年卒', 'Domnall mac Muirchertaig', '多姆纳尔·麦克穆尔赫塔'),
    ('Flaithbertach mac Muirchertaig', '弗莱斯贝塔赫·麦克穆尔赫塔', 943, 943, DI, 'claimant in 943', '943年之争位者', {'role': RIV}),
    ('Ruaidrí ua Canannáin', '鲁艾德里·乌阿·卡南南', 943, 956, PR, 'of the Cenél Conaill, a rival king of Ailech; killed by the Norse (950) according to some annals', '出自科奈尔支，艾莱赫对立之王；据部分编年史950年为北欧人所杀', {'role': RIV}),
    ('Flaithbertach mac Conchobair', '弗莱斯贝塔赫·麦克孔霍拜尔', 956, 962, DI, 'joint king with his brothers', '与诸兄弟共治'),
    ('Tadg mac Conchobair', '塔德·麦克孔霍拜尔', 956, 962, DI, 'joint king', '共治王'),
    ('Conn mac Conchobair', '孔·麦克孔霍拜尔', 956, 962, DI, 'joint king', '共治王'),
    ('Murchad Glúnillar mac Flaithbertaig', '穆尔哈德·格伦伊拉尔·麦克弗莱斯贝泰', 962, 972, PR, '', ''),
    ('Fergal mac Domnaill meic Conaing', '费尔加尔·麦克多姆奈尔·麦克科宁', 980, 989, PR, 'still styled king of Ailech in his obit (1000)', '其讣文（1000年）仍称艾莱赫王'),
    ('Áed mac Domnaill Ua Néill', '艾德·麦克多姆奈尔·乌阿·尼尔', 989, 1004, PR, 'killed at Cráeb Tulcha (1004)', '战死于克雷布图尔哈（1004年）'),
    ('Flaithbertach Ua Néill', '弗莱斯贝塔赫·乌阿·尼尔', 1004, 1031, PR, 'first reign; pilgrimage to Rome (1030)', '第一次在位；朝圣罗马（1030年）'),
    ('Áed mac Flaithbertaig Ua Néill', '艾德·麦克弗莱斯贝泰·乌阿·尼尔', 1031, 1033, PR, '', ''),
    ('Flaithbertach Ua Néill', '弗莱斯贝塔赫·乌阿·尼尔', 1033, 1036, PR, 'second reign', '第二次在位'),
    ('Niall mac Máel Sechnaill', '尼尔·麦克马尔·塞赫奈尔', 1036, 1061, PR, '', ''),
    ('Ardgar mac Lochlainn', '阿尔德加尔·麦克洛赫兰', 1061, 1064, PR, '', ''),
    ('Áed Ua hUalgairg', '艾德·乌阿·胡阿尔盖尔格', 1064, 1067, PR, '', ''),
    ('Domnall mac Néill', '多姆纳尔·麦克尼尔', 1067, 1068, PR, '', ''),
    ('Áed mac Néill', '艾德·麦克尼尔', 1068, 1083, PR, '', ''),
    ('Donnchad mac Néill', '唐纳哈德·麦克尼尔', 1083, 1083, PR, '', ''),
    ('Domnall Ua Lochlainn', '多姆纳尔·乌阿·洛赫兰', 1083, 1121, PR, 'high-king with opposition against Muirchertach Ua Briain; died 9 February 1121', '与穆尔赫塔赫·乌阿·布里安对峙之“有对手之至高王”；1121年2月9日卒'),
    ('Conchobar mac Domnaill', '孔霍巴尔·麦克多姆奈尔', 1121, 1128, PR, 'first reign', '第一次在位'),
    ('Magnus Ua Lochlainn', '马格努斯·乌阿·洛赫兰', 1128, 1129, PR, '', ''),
    ('Conchobar mac Domnaill', '孔霍巴尔·麦克多姆奈尔', 1129, 1136, PR, 'second reign', '第二次在位'),
    ('Domnall Mac Lochlainn', '多姆纳尔·麦克洛赫兰', 1136, 1136, PR, '', ''),
    ('Muirchertach Mac Lochlainn', '穆尔赫塔赫·麦克洛赫兰', 1136, 1143, PR, 'first reign', '第一次在位'),
    ('Domnall Ua Gairmledaig', '多姆纳尔·乌阿·盖尔姆莱代', 1143, 1145, PR, '', ''),
    ('Muirchertach Mac Lochlainn', '穆尔赫塔赫·麦克洛赫兰', 1145, 1166, PR, 'second reign; high-king (1156–1166); killed 1166', '第二次在位；至高王（1156—1166年）；1166年被杀'),
    ('Conchobar mac Muirchertaig Mac Lochlainn', '孔霍巴尔·麦克穆尔赫塔·麦克洛赫兰', 1166, 1167, PR, '', ''),
    ('Niall Mac Lochlainn', '尼尔·麦克洛赫兰', 1167, 1176, PR, 'shared the kingdom with Áed in Macáem Tóinlesc', '与艾德·因·马凯姆·托因莱斯克分治'),
    ('Áed in Macáem Tóinlesc Ua Néill', '艾德·因·马凯姆·托因莱斯克·乌阿·尼尔', 1167, 1177, PR, 'killed by Máel Sechlainn Mac Lochlainn (1177)', '为马尔·塞赫兰·麦克洛赫兰所杀（1177年）'),
    ('Máel Sechlainn mac Muirchertaig Mac Lochlainn', '马尔·塞赫兰·麦克穆尔赫塔·麦克洛赫兰', 1177, 1185, PR, '', ''),
    ('Domhnall mac Aodha Mac Lochlainn', '多纳尔·麦克埃阿·麦克洛赫兰', 1185, 1186, PR, 'first reign; from 1185 king of Tír Eoghain', '第一次在位；1185年起为蒂尔欧文王'),
    ('Ruaidhrí Ó Flaithbheartaigh', '鲁艾德里·奥弗莱斯贝尔泰', 1186, 1187, PR, '', ''),
    ('Domhnall mac Aodha Mac Lochlainn', '多纳尔·麦克埃阿·麦克洛赫兰', 1187, 1188, PR, 'second reign', '第二次在位'),
    ('Muirchertach mac Muirchertaig Mac Lochlainn', '穆尔赫塔赫·麦克穆尔赫塔·麦克洛赫兰', 1188, 1196, PR, '', ''),
    ('Flaithbertach Ua Máel Doraid', '弗莱斯贝塔赫·乌阿·马尔·多赖德', 1196, 1197, PR, 'king of Cenél Conaill, also king of Ailech', '科奈尔支之王，兼艾莱赫王'),
    ('Aodh Méith Ó Néill', '埃·梅斯·奥尼尔', 1196, 1201, PR, 'first reign; the first Ó Néill king', '第一次在位；奥尼尔家族首王'),
    ('Conchobhar Beag Mac Lochlainn', '孔霍瓦尔·贝格·麦克洛赫兰', 1201, 1201, PR, '', ''),
    ('Aodh Méith Ó Néill', '埃·梅斯·奥尼尔', 1201, 1230, PR, 'second reign', '第二次在位'),
    ('Niall Ruadh Ó Néill', '尼尔·鲁阿·奥尼尔', 1230, 1230, PR, '', ''),
    ('Domhnall mac Muirchertaigh Mac Lochlainn', '多纳尔·麦克穆尔赫塔·麦克洛赫兰', 1230, 1232, PR, 'first reign', '第一次在位'),
    ('Domhnall Óg Ó Néill', '多纳尔·奥格·奥尼尔', 1232, 1235, PR, '', ''),
    ('Domhnall mac Muirchertaigh Mac Lochlainn', '多纳尔·麦克穆尔赫塔·麦克洛赫兰', 1235, 1238, PR, 'second reign', '第二次在位'),
    ('Brian Ó Néill', '布赖恩·奥尼尔', 1238, 1239, PR, 'first reign', '第一次在位', 'Brian Chatha an Dúna', '布赖恩·哈萨·安·杜纳'),
    ('Domhnall mac Muirchertaigh Mac Lochlainn', '多纳尔·麦克穆尔赫塔·麦克洛赫兰', 1239, 1241, PR, 'third reign; killed at Caim Éirge (1241), the last Mac Lochlainn king', '第三次在位；战死于凯姆埃尔格（1241年），末位麦克洛赫兰王'),
    ('Brian Ó Néill', '布赖恩·奥尼尔', 1241, 1260, PR, 'second reign; high-king of the Irish (1258); killed at Down (14 May 1260)', '第二次在位；爱尔兰人之至高王（1258年）；战死于唐（1260年5月14日）', 'Brian Chatha an Dúna', '布赖恩·哈萨·安·杜纳'),
    ('Aodh Buidhe Ó Néill', '埃·布伊·奥尼尔', 1260, 1261, PR, 'first reign', '第一次在位', 'Hugh Boy O\'Neill', '休·博伊·奥尼尔'),
    ('Niall Culanach Ó Néill', '尼尔·库拉纳赫·奥尼尔', 1261, 1263, PR, 'first reign', '第一次在位'),
    ('Aodh Buidhe Ó Néill', '埃·布伊·奥尼尔', 1263, 1283, PR, 'second reign; the last styled king of Ailech (died 1283)', '第二次在位；末位称艾莱赫王者（1283年卒）', 'Hugh Boy O\'Neill', '休·博伊·奥尼尔'),
    ('Domhnall Ó Néill', '多纳尔·奥尼尔', 1283, 1286, PR, 'first reign', '第一次在位'),
    ('Niall Culanach Ó Néill', '尼尔·库拉纳赫·奥尼尔', 1286, 1290, PR, 'second reign', '第二次在位'),
    ('Domhnall Ó Néill', '多纳尔·奥尼尔', 1290, 1291, PR, 'second reign', '第二次在位'),
    ('Brian mac Aodha Bhuidhe Ó Néill', '布赖恩·麦克埃·布伊·奥尼尔', 1291, 1295, PR, '', ''),
    ('Domhnall Ó Néill', '多纳尔·奥尼尔', 1295, 1325, PR, 'third reign; invited Edward Bruce (1315)', '第三次在位；邀爱德华·布鲁斯入爱尔兰（1315年）'),
    ('Énrí Ó Néill', '恩里·奥尼尔', 1325, 1345, DI, 'contested the kingship with Aodh Reamhar (died 1347)', '与埃·拉瓦尔争位（1347年卒）', {'role': RIV}),
    ('Aodh Reamhar Ó Néill', '埃·拉瓦尔·奥尼尔', 1325, 1364, PR, 'contested to 1345; died 1364', '至1345年有争位者；1364年卒', {'src': W + ';' + CELT_AU + ';' + DNB_ON}),
    ('Niall Mór Ó Néill', '尼尔·莫尔·奥尼尔', 1364, 1397, PR, 'revived the style king of Ulster; met Richard II (1395); died 1397', '复称阿尔斯特王；会见理查二世（1395年）；1397年卒', {'src': W + ';' + CELT_AU + ';' + DNB_ON}),
    ('Niall Óg Ó Néill', '尼尔·奥格·奥尼尔', 1397, 1402, PR, '', ''),
    ('Brian Óg Ó Néill', '布赖恩·奥格·奥尼尔', 1402, 1403, PR, '', ''),
    ('Domhnall mac Éinrí Aimhréidh Ó Néill', '多纳尔·麦克恩里·艾夫雷·奥尼尔', 1404, 1410, PR, 'first reign', '第一次在位'),
    ('Eoghan Ó Néill', '欧文·奥尼尔', 1410, 1414, PR, 'first reign', '第一次在位', {'src': W + ';' + DNB_ON}),
    ('Domhnall mac Éinrí Aimhréidh Ó Néill', '多纳尔·麦克恩里·艾夫雷·奥尼尔', 1414, 1419, PR, 'second reign', '第二次在位'),
    ('Eoghan Ó Néill', '欧文·奥尼尔', 1419, 1421, PR, 'second reign', '第二次在位', {'src': W + ';' + DNB_ON}),
    ('Domhnall mac Éinrí Aimhréidh Ó Néill', '多纳尔·麦克恩里·艾夫雷·奥尼尔', 1421, 1432, PR, 'third reign', '第三次在位'),
    ('Eoghan Ó Néill', '欧文·奥尼尔', 1432, 1455, PR, 'third reign; deposed by his son (1455), died 1456', '第三次在位；为其子所废（1455年），1456年卒', {'src': W + ';' + DNB_ON}),
    ('Éinrí mac Eoghain Ó Néill', '恩里·麦克欧文·奥尼尔', 1455, 1483, PR, 'inaugurated in 1455', '1455年即位', {'src': W + ';' + DNB_ON}),
    ('Conn Mór Ó Néill', '孔·莫尔·奥尼尔', 1483, 1493, PR, 'killed 8 January 1493', '1493年1月8日被杀'),
    ('Éinrí Óg Ó Néill', '恩里·奥格·奥尼尔', 1493, 1498, PR, 'killed 21 August 1498', '1498年8月21日被杀'),
    ('Domhnall Clárach Ó Néill', '多纳尔·克拉拉赫·奥尼尔', 1498, 1509, PR, 'died 6 August 1509', '1509年8月6日卒'),
    ('Art mac Aodha Ó Néill', '阿特·麦克埃·奥尼尔', 1509, 1513, PR, '', ''),
    ('Art Óg Ó Néill', '阿特·奥格·奥尼尔', 1513, 1519, PR, '', ''),
    ('Conn Bacach Ó Néill', '孔·巴卡赫·奥尼尔', 1519, 1559, PR, 'surrendered and was regranted Tyrone as Earl of Tyrone (1542); deposed by his son Shane (1558), died 16 July 1559', '降封再授为蒂龙伯爵（1542年）；为其子肖恩所废（1558年），1559年7月16日卒', 'Conn O\'Neill, 1st Earl of Tyrone', '第一代蒂龙伯爵孔·奥尼尔'),
    ('Seán Ó Néill', '肖恩·奥尼尔', 1559, 1567, PR, 'defeated at Farsetmore (1567) and killed by the MacDonnells at Cushendun (2 June 1567)', '败于法塞特莫尔（1567年），于库申敦为麦克唐奈家族所杀（1567年6月2日）', 'Shane O\'Neill', '肖恩·奥尼尔'),
    ('Toirdhealbhach Luineach Ó Néill', '托尔德尔瓦赫·卢伊纳赫·奥尼尔', 1567, 1593, PR, 'yielded to Hugh O\'Neill for an annuity (1593)', '受年金让位于休·奥尼尔（1593年）', 'Turlough Luineach O\'Neill', '特洛·卢伊纳赫·奥尼尔'),
    ('Aodh Mór Ó Néill', '埃·莫尔·奥尼尔', 1593, 1603, C, 'Earl of Tyrone; led the Nine Years\' War; submitted at Mellifont (30 March 1603); left Ireland in the Flight of the Earls (1607), died in Rome (1616)', '蒂龙伯爵；领导九年战争；于梅利丰特降服（1603年3月30日）；随伯爵出逃离爱尔兰（1607年），卒于罗马（1616年）', 'Hugh O\'Neill', '休·奥尼尔'),
], W + ';' + CELT_AU, LAI)
LTC = ('enwiki "List of rulers of Tyrconnell"', '英文维基“蒂尔康奈尔统治者列表”')
NEW(TCO, [
    ('Éicnechán Ó Domhnaill', '艾克内汉·奥唐奈', 1201, 1207, PR, 'the first Ó Domhnaill king; killed 1207', '奥唐奈家族首王；1207年被杀', 'Éicnechán mac Dálaigh', '艾克内汉·麦克达莱', CI),
    ('Domhnall Mór Ó Domhnaill', '多纳尔·莫尔·奥唐奈', 1207, 1241, PR, '', ''),
    ('Maol Seachlainn Ó Domhnaill', '马尔·塞赫兰·奥唐奈', 1241, 1247, PR, 'killed at Ballyshannon by Maurice FitzGerald (1247), who set up Ruaidhrí Ó Canannáin (1247–1248, not entered)', '于巴利香农为莫里斯·菲茨杰拉德所杀（1247年），后者立鲁艾德里·奥卡南南（1247—1248年，不录）'),
    ('Gofraidh Ó Domhnaill', '戈弗里·奥唐奈', 1248, 1257, PR, 'died of wounds (1257)', '伤重而卒（1257年）'),
    ('Domhnall Óg Ó Domhnaill', '多纳尔·奥格·奥唐奈', 1257, 1281, PR, 'fostered in Scotland; overlord of Fermanagh and Bréifne', '于苏格兰寄养；为弗马纳与布雷夫尼之宗主'),
    ('Aodh Ó Domhnaill', '埃·奥唐奈', 1281, 1290, PR, 'first reign; deposed by his brother', '第一次在位；为其弟所废'),
    ('Toirdhealbhach Ó Domhnaill', '托尔德尔瓦赫·奥唐奈', 1290, 1303, PR, 'killed 1303', '1303年被杀'),
    ('Aodh Ó Domhnaill', '埃·奥唐奈', 1303, 1333, PR, 'second reign; died 1333', '第二次在位；1333年卒'),
    ('Conchobhar Ó Domhnaill', '孔霍瓦尔·奥唐奈', 1333, 1342, PR, '', ''),
    ('Niall Ó Domhnaill', '尼尔·奥唐奈', 1342, 1348, PR, '', ''),
    ('Aonghus Ó Domhnaill', '恩古斯·奥唐奈', 1348, 1352, PR, '', ''),
    ('Feidhlimidh Ó Domhnaill', '费利米·奥唐奈', 1352, 1356, PR, '', ''),
    ('Seaán Ó Domhnaill', '肖恩·奥唐奈', 1356, 1380, PR, '', ''),
    ('Toirdhealbhach an Fhíona Ó Domhnaill', '托尔德尔瓦赫·安·伊纳·奥唐奈', 1380, 1422, PR, '"of the Wine"; abdicated to Assaroe (1422)', '号“酒”；退位入阿萨罗修道院（1422年）', 'Turlough of the Wine', '酒之托尔德尔瓦赫'),
    ('Niall Garbh Ó Domhnaill', '尼尔·加尔夫·奥唐奈', 1422, 1439, PR, 'captured (1434) and died a prisoner on the Isle of Man (1439)', '被俘（1434年），卒于马恩岛囚所（1439年）'),
    ('Neachtain Ó Domhnaill', '内赫坦·奥唐奈', 1439, 1452, PR, 'killed 16 May 1452; contested succession until 1461', '1452年5月16日被杀；其后争位至1461年'),
    ('Aodh Ruadh Ó Domhnaill', '埃·鲁阿·奥唐奈', 1461, 1505, PR, 'built Donegal Castle (1474); died 11 July 1505', '建多尼戈尔城堡（1474年）；1505年7月11日卒', 'Hugh Roe O\'Donnell', '红休·奥唐奈', {'src': W + ';' + CELT_AC}),
    ('Aodh Dubh Ó Domhnaill', '埃·杜夫·奥唐奈', 1505, 1537, PR, 'his obit lists the lordships of Lower Connacht, Fermanagh and the Route paying him tribute; died 5 July 1537', '其讣文列下康诺特、弗马纳与鲁特诸领向其纳贡；1537年7月5日卒', 'Hugh Duff O\'Donnell', '黑休·奥唐奈'),
    ('Maghnus Ó Domhnaill', '马努斯·奥唐奈', 1537, 1555, PR, 'submitted to Henry VIII (1541); deposed and imprisoned by his son Calbhach (1555)', '向亨利八世降服（1541年）；为其子卡尔瓦赫所废并囚（1555年）', 'Manus O\'Donnell', '马努斯·奥唐奈'),
    ('Calbhach Ó Domhnaill', '卡尔瓦赫·奥唐奈', 1555, 1566, PR, 'captured by Shane O\'Neill (1561–1564); died 26 October 1566', '为肖恩·奥尼尔所擒（1561—1564年）；1566年10月26日卒', 'Calvagh O\'Donnell', '卡尔瓦·奥唐奈'),
    ('Aodh mac Maghnusa Ó Domhnaill', '埃·麦克马努萨·奥唐奈', 1566, 1592, PR, 'won at Farsetmore (1567); abdicated for his son (3 May 1592)', '胜于法塞特莫尔（1567年）；让位于其子（1592年5月3日）', 'Hugh McManus O\'Donnell', '休·麦克马努斯·奥唐奈'),
    ('Aodh Ruadh Ó Domhnaill', '埃·鲁阿·奥唐奈', 1592, 1602, C, 'Red Hugh, inaugurated at Kilmacrenan (May 1592); led the confederacy with Hugh O\'Neill; died in Simancas (10 September 1602)', '红休，于基尔麦克雷南即位（1592年5月）；与休·奥尼尔共领同盟；卒于西曼卡斯（1602年9月10日）', 'Red Hugh O\'Donnell', '红休·奥唐奈', {'src': W + ';' + ENC_HRO}),
    ('Ruaidhrí Ó Domhnaill', '鲁艾德里·奥唐奈', 1602, 1603, PR, 'submitted to Mountjoy (December 1602); created Earl of Tyrconnell (September 1603); left in the Flight of the Earls (1607)', '向芒乔伊降服（1602年12月）；受封蒂尔康奈尔伯爵（1603年9月）；随伯爵出逃（1607年）', 'Rory O\'Donnell', '罗里·奥唐奈'),
], W + ';' + CELT_AC, LTC)
LLI = ('enwiki "Lord of the Isles"', '英文维基“群岛领主”')
NEW(LOI, [
    ('John of Islay', '艾莱的约翰', 1336, 1386, PR, 'styled Dominus Insularum in his indenture with Edward Balliol (12 September 1336); confirmed by David II (1343); married Robert II\'s daughter', '与爱德华·巴利奥尔订约时自称群岛领主（1336年9月12日）；大卫二世确认（1343年）；娶罗伯特二世之女', 'Eòin Mac Dòmhnaill', '约翰·麦克唐纳'),
    ('Donald of Islay', '艾莱的唐纳德', 1386, 1423, PR, 'fought the regent Albany at Harlaw (24 July 1411) over Ross', '为罗斯与摄政奥尔巴尼战于哈洛（1411年7月24日）', 'Dòmhnall Mac Dòmhnaill', '唐纳德·麦克唐纳'),
    ('Alexander of Islay', '艾莱的亚历山大', 1423, 1449, PR, 'Earl of Ross from 1437; imprisoned by James I (1428–1431), his kinsmen won at Inverlochy (1431)', '1437年起为罗斯伯爵；为詹姆斯一世所囚（1428—1431年），其族人胜于因弗洛基（1431年）', 'Alasdair Mac Dòmhnaill', '亚历山大·麦克唐纳'),
    ('John of Islay, Earl of Ross', '罗斯伯爵艾莱的约翰', 1449, 1493, PR, 'made the Treaty of Westminster–Ardtornish with Edward IV (1462); lost Ross (1475); forfeited by James IV (1493), died 1503', '与爱德华四世订威斯敏斯特—阿德托尼什条约（1462年）；失罗斯（1475年）；为詹姆斯四世没收（1493年），1503年卒', 'Eòin Mac Dòmhnaill II', '约翰二世·麦克唐纳'),
], W + ';' + TSC, LLI, title=LOTI)

# ------------------------------------------------------------------ 4b. personal union: Dublin and York under Amlaíb mac Gofraid
UN = d.add_union('Dublin and York under Amlaíb mac Gofraid', '阿姆莱布·麦克戈弗赖德治下之都柏林与约克',
                 [(DUB, 939, 941), (YRK, 939, 941)], source=W,
                 note_en='Amlaíb mac Gofraid, king of Dublin from 934, took York after Æthelstan\'s death (939) and held both until his death (941).',
                 note_zh='934年起为都柏林王之阿姆莱布·麦克戈弗赖德于埃塞尔斯坦卒（939年）后取约克，兼领两地至其卒（941年）。')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W, pct='', pyr=''):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else (int(sps[-1]['end']) if sps[-1]['end'] else 9999)
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, share_pct=pct, share_year=pyr).items() if v}
    parts = []
    for x in sps:
        a_, b_ = max(lo, int(x['start'])), min(hi, int(x['end']) if x['end'] else 9999)
        if a_ < b_ or (a_ == b_ and lo == hi):
            parts.append((a_, b_))
    best = max(parts, key=lambda q: q[1] - q[0])
    for a_, b_ in parts:
        d.add_attribute(pid, attr, val, role, start=a_, end='' if b_ == 9999 else b_, is_primary=primary if (a_, b_) == best else F, source=src, **kw)
CATH, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
GAEL, OIR, MIR, IRI = 'eth.gael', 'lang.old_irish', 'lang.middle_irish', 'lang.irish'
# Scotland
A(SCO, GT, 'gov.mon', '', N_, 1124, F, 'Gaelic kingship: the crown passed between branches of Kenneth\'s house; mormaers ruled the provinces', '盖尔王权：王位于肯尼思王室各支间传递；诸督治理各省', cert='certain')
A(SCO, GT, 'gov.mon.feudal', '', 1124, 1603, T, 'Feudal monarchy from David I: tenants-in-chief, sheriffs, burghs and, from the 14th century, Parliament', '大卫一世起之封建君主制：直属封臣、郡守、自治市，14世纪起有议会', cert='certain')
A(SCO, GT, 'gov.mon', '', 1603, 1689, F, 'Monarchy of an absent king governing through the Privy Council; the Covenanter regime (1638–1651)', '远在之君主经枢密院治理之君主制；盟约派政权（1638—1651年）', cert='certain')
A(SCO, GT, 'gov.mon.constitutional', '', 1689, N_, F, 'Constitutional monarchy under the Claim of Right (1689)', '依《权利主张》（1689年）之君主立宪制', cert='certain')
A(SCO, REL, CATH, OFF, N_, 1560, T, 'Catholic Christianity; St Andrews archbishopric from 1472', '基督教（天主教）；1472年起圣安德鲁斯为大主教区', cert='certain')
A(SCO, REL, 'rel.protestantism', OFF, 1560, 1690, F, 'The Reformed Church of Scotland (1560); bishops restored 1610–1638 and 1661–1689', '苏格兰归正教会（1560年）；1610—1638年与1661—1689年恢复主教制', cert='certain')
A(SCO, REL, 'rel.presbyterianism', OFF, 1690, N_, F, 'The Church of Scotland established as presbyterian (1690)', '苏格兰教会确立为长老制（1690年）', cert='certain')
A(SCO, LANG, 'lang.scottish_gaelic', OFF, N_, 1124, F, 'Gaelic, the language of the kings of Alba and their court', '盖尔语，阿尔巴诸王及其宫廷之语言')
A(SCO, LANG, 'lang.latin', OFF, 1124, 1390, F, 'Latin, the language of charters and records', '拉丁语，特许状与档案之语言', cert='certain')
A(SCO, LANG, 'lang.scots', OFF, 1390, N_, T, 'Scots, the language of the acts of Parliament from the 1390s and of government', '苏格兰语，1390年代起议会法令与政府之语言', cert='certain')
A(SCO, ETH, GAEL, 'ruling', N_, 1124, F, 'The Gaelic house of Kenneth MacAlpin and the House of Moray', '肯尼思·麦卡尔宾之盖尔王室与马里王室', cert='certain')
A(SCO, ETH, 'eth.scot', 'ruling', 1124, N_, T, 'The Scottish kings: Dunkeld, Balliol, Bruce and Stewart', '苏格兰诸王：邓凯尔德、巴利奥尔、布鲁斯与斯图亚特', cert='certain')
A(SCO, CAP, 'place.forteviot', 'seat', N_, 900, F, 'Forteviot, the royal centre of the 9th-century kings', '福蒂维奥特，9世纪诸王之王家中心')
A(SCO, CAP, 'place.scone', 'seat', 900, 1124, F, 'Scone, where the kings were inaugurated', '斯昆，诸王即位之地')
A(SCO, CAP, 'place.dunfermline', 'seat', 1124, 1437, F, 'Dunfermline and the itinerant court (Perth, Stirling, Edinburgh)', '邓弗姆林与巡行宫廷（珀斯、斯特灵、爱丁堡）')
A(SCO, CAP, 'place.edinburgh', 'seat', 1437, N_, T, 'Edinburgh, the capital from the mid-15th century', '爱丁堡，15世纪中叶起为首都', cert='certain')
# Dál Riata
A(DAL, GT, 'gov.mon', '', N_, N_, T, 'Kingship of the Cenél nGabráin and Cenél Loairn kindreds', '加布兰支与洛恩支之王权', cert='certain')
A(DAL, REL, CATH, OFF, N_, N_, T, 'Christianity; Columba\'s Iona (563) the church of the kings', '基督教；科伦巴之爱奥那（563年）为诸王之教会', cert='certain')
A(DAL, LANG, OIR, OFF, N_, N_, T, 'Old Irish', '古爱尔兰语', cert='certain')
A(DAL, ETH, GAEL, 'ruling', N_, N_, T, 'Gaels', '盖尔人', cert='certain')
A(DAL, CAP, 'place.dunadd', 'seat', N_, N_, T, 'Dunadd, the royal fort in Kilmartin Glen', '敦纳德，基尔马丁谷之王家山堡')
# Strathclyde
A(STR, GT, 'gov.mon', '', N_, N_, T, 'Kingship of the Britons of Alt Clut', '阿尔特克鲁特不列颠人之王权', cert='certain')
A(STR, REL, CATH, OFF, N_, N_, T, 'Christianity (St Kentigern\'s church at Glasgow; Govan)', '基督教（格拉斯哥之圣肯蒂根教会；戈万）', cert='certain')
A(STR, LANG, 'lang.cumbric', OFF, N_, N_, T, 'Cumbric, a Brittonic language', '坎伯兰语，布立吞语之一', cert='certain')
A(STR, ETH, 'eth.celtic_briton', 'ruling', N_, N_, T, 'Britons', '不列颠人', cert='certain')
A(STR, CAP, 'place.alt_clut', 'seat', N_, 870, T, 'Alt Clut, the fortress on Dumbarton Rock', '阿尔特克鲁特，敦巴顿岩上之要塞', cert='certain')
A(STR, CAP, 'place.govan', 'seat', 870, N_, F, 'Govan, after the sack of Dumbarton', '戈万，敦巴顿陷落之后')
# The Isles
A(ISL, GT, 'gov.mon', '', N_, N_, T, 'Kingship of the Crovan dynasty under Norwegian overlordship; the Tynwald assembly', '挪威宗主下克罗万王朝之王权；廷瓦尔德议会', cert='certain')
A(ISL, REL, CATH, OFF, N_, N_, T, 'Catholic Christianity; the diocese of Sodor and Man under Trondheim (1154)', '基督教（天主教）；索多与马恩教区隶特隆赫姆（1154年）', cert='certain')
A(ISL, LANG, 'lang.old_norse', OFF, N_, N_, T, 'Old Norse; Gaelic widely spoken', '古诺斯语；盖尔语通行', cert='certain')
A(ISL, ETH, 'eth.norse_gael', 'ruling', N_, N_, T, 'Norse-Gaels', '诺斯-盖尔人', cert='certain')
A(ISL, CAP, 'place.tynwald', 'seat', N_, N_, T, 'Mann: Tynwald and the castles of Peel and Rushen', '马恩：廷瓦尔德与皮尔、鲁申城堡')
# Dublin
A(DUB, GT, 'gov.mon', '', N_, N_, T, 'Kingship of the Uí Ímair, often shared by co-kings', '伊瓦尔家族之王权，常由共治王分享', cert='certain')
A(DUB, REL, 'rel.norse_paganism', OFF, N_, 943, T, 'Norse paganism', '北欧多神教', cert='probable')
A(DUB, REL, CATH, OFF, 943, N_, F, 'Christianity from Amlaíb Cuarán\'s baptism (943)', '自阿姆莱布·夸兰受洗（943年）起为基督教', cert='probable')
A(DUB, LANG, 'lang.old_norse', OFF, N_, N_, T, 'Old Norse; Irish increasingly spoken', '古诺斯语；爱尔兰语日益通行', cert='certain')
A(DUB, ETH, 'eth.norse_gael', 'ruling', N_, N_, T, 'Norse and Norse-Gaels (Uí Ímair)', '北欧人与诺斯-盖尔人（伊瓦尔家族）', cert='certain')
A(DUB, CAP, 'place.dublin', 'seat', N_, N_, T, 'Dublin (Dyflin)', '都柏林', cert='certain')
# Ulaid
A(ULA, GT, 'gov.mon', '', N_, N_, T, 'Provincial over-kingship passed between the Dál Fiatach and the Dál nAraidi', '省级霸王权，于达尔菲亚塔赫与达尔纳赖迪间传递', cert='certain')
A(ULA, REL, CATH, OFF, N_, N_, T, 'Christianity; Bangor and Downpatrick (St Patrick\'s burial)', '基督教；班戈与唐帕特里克（圣帕特里克葬地）', cert='certain')
A(ULA, LANG, OIR, OFF, N_, 900, T, 'Old Irish', '古爱尔兰语', cert='certain')
A(ULA, LANG, MIR, OFF, 900, N_, F, 'Middle Irish', '中古爱尔兰语', cert='certain')
A(ULA, ETH, GAEL, 'ruling', N_, N_, T, 'The Ulaid and the Cruthin (Dál nAraidi)', '乌拉德人与克鲁辛人（达尔纳赖迪）', cert='certain')
A(ULA, CAP, 'place.downpatrick', 'seat', N_, N_, T, 'Dún Lethglaise (Downpatrick), seat of the Dál Fiatach', '敦莱斯格拉谢（唐帕特里克），达尔菲亚塔赫之驻地')
# Ailech–Tír Eoghain
A(AIL, GT, 'gov.mon', '', N_, N_, T, 'Provincial over-kingship of the Cenél nEógain; the kings inaugurated at Tulach Óc', '欧文支之省级霸王权；诸王于图拉赫奥格即位', cert='certain')
A(AIL, REL, CATH, OFF, N_, N_, T, 'Catholic Christianity; Armagh, the primatial see, under their protection', '基督教（天主教）；首席主教座阿马受其保护', cert='certain')
A(AIL, LANG, OIR, OFF, N_, 900, F, 'Old Irish', '古爱尔兰语', cert='certain')
A(AIL, LANG, MIR, OFF, 900, 1200, F, 'Middle Irish', '中古爱尔兰语', cert='certain')
A(AIL, LANG, IRI, OFF, 1200, N_, T, 'Early Modern Irish, the language of the bardic schools', '早期现代爱尔兰语，诗人学校之语言', cert='certain')
A(AIL, ETH, GAEL, 'ruling', N_, N_, T, 'The Cenél nEógain: Meic Lochlainn and Ó Néill', '欧文支：麦克洛赫兰与奥尼尔', cert='certain')
A(AIL, CAP, 'place.grianan_ailech', 'seat', N_, 1083, T, 'Ailech, the stone fort on Greenan Mountain', '艾莱赫，格里南山之石堡')
A(AIL, CAP, 'place.tullyhogue', 'secondary', 1083, N_, F, 'Tulach Óc, the inauguration place', '图拉赫奥格，即位之地')
A(AIL, CAP, 'place.dungannon', 'seat', 1364, N_, F, 'Dungannon, the Ó Néill castle', '邓甘嫩，奥尼尔城堡')
# Tyrconnell
A(TCO, GT, 'gov.mon', '', N_, N_, T, 'Kingship of the Ó Domhnaill, inaugurated at Kilmacrenan', '奥唐奈之王权，于基尔麦克雷南即位', cert='certain')
A(TCO, REL, CATH, OFF, N_, N_, T, 'Catholic Christianity', '基督教（天主教）', cert='certain')
A(TCO, LANG, IRI, OFF, N_, N_, T, 'Early Modern Irish', '早期现代爱尔兰语', cert='certain')
A(TCO, ETH, GAEL, 'ruling', N_, N_, T, 'The Cenél Conaill (Ó Domhnaill)', '科奈尔支（奥唐奈）', cert='certain')
A(TCO, CAP, 'place.donegal', 'seat', 1474, N_, T, 'Donegal Castle, built by Aodh Ruadh (1474)', '多尼戈尔城堡，埃·鲁阿所建（1474年）', cert='certain')
# Lordship of the Isles
A(LOI, GT, 'gov.mon', '', N_, N_, T, 'Hereditary lordship with the Council of the Isles; held of the Scottish crown', '设群岛议事会之世袭领主制；自苏格兰王冠受封', cert='certain')
A(LOI, REL, CATH, OFF, N_, N_, T, 'Catholic Christianity; Iona and Oronsay', '基督教（天主教）；爱奥那与奥伦赛', cert='certain')
A(LOI, LANG, 'lang.scottish_gaelic', OFF, N_, N_, T, 'Gaelic, the language of the lordship\'s charters and poets', '盖尔语，领主国特许状与诗人之语言', cert='certain')
A(LOI, ETH, GAEL, 'ruling', N_, N_, T, 'Clann Domhnaill (MacDonald)', '唐纳德支（麦克唐纳）', cert='certain')
A(LOI, CAP, 'place.finlaggan', 'seat', N_, N_, T, 'Finlaggan, Islay', '芬拉根，艾莱岛', cert='certain')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
ALL = [SCO, DAL, STR, ISL, DUB, ULA, AIL, TCO, LOI]
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
GA = lambda name, yrs, a, xe='', xz='': (f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + xe, f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + xz)
EA = lambda a, en, zh: (f'Area: about {a:g} thousand km² ({en}); estimate.', f'面积：约{a:g}千平方公里（{zh}）；估计。')
EP = lambda yr, v, en, zh: (f'Population: about {v} million in {yr} ({en}); rough estimate.', f'人口：{yr}年约{v}百万（{zh}）；粗略估计。')
WS = W + ';' + NRS
MEAS = {
    SCO: [M(41.7, 900, 'gis', CLIO, 'probable', *GA('Kingdom of Alba', '900–959', 41.7), 0.2, 900, 'estimate', W, 'disputed', *EP(900, '0.2', 'Pictland and Argyll north of the Forth; no written basis', '福斯河以北之皮克特兰与阿盖尔；无文献依据')),
          M(49.0, 1000, 'gis', CLIO, 'probable', *GA('Kingdom of Alba', '980–1033', 49.0), 0.25, 1000, 'estimate', W, 'disputed', *EP(1000, '0.25', 'Alba with Lothian; no written basis', '阿尔巴连同洛锡安；无文献依据')),
          M(58.5, 1080, 'gis', CLIO, 'probable', *GA('Kingdom of Alba', '1072–1098', 58.5, ' With Strathclyde and Lothian.', '含斯特拉斯克莱德与洛锡安。'), 0.3, 1100, 'estimate', W, 'disputed', *EP(1100, '0.3', 'interpolated towards the high-medieval figures', '向中世纪盛期数字内插')),
          M(59.5, 1150, 'gis', CLIO, 'probable', *GA('Kingdom of Alba', '1099–1235', 59.5), 0.4, 1200, 'estimate', W, 'disputed', *EP(1200, '0.4', 'growth with the burghs; no written basis', '随自治市增长；无文献依据')),
          M(64.9, 1250, 'gis', CLIO, 'probable', *GA('Kingdom of Alba', '1236–1271', 64.9, ' The Western Isles and Mann added in 1266.', '1266年并入西部群岛与马恩。'), 0.5, 1286, 'estimate', W, 'disputed', *EP(1286, '0.5', 'before the Black Death; estimates range widely', '黑死病前；各家估计差距甚大')),
          M(85.3, 1290, 'gis', CLIO, 'probable', *GA('Kingdom of Alba', '1285–1293', 85.3), 0.52, 1290, 'estimate', W, 'disputed', *EP(1290, '0.52', 'as at 1286', '同1286年')),
          M(86.1, 1320, 'gis', CLIO, 'probable', *GA('Kingdom of Scotland', '1314–1474', 86.1), 0.45, 1350, 'estimate', W, 'disputed', *EP(1350, '0.45', 'after the Black Death (1349–1350)', '黑死病（1349—1350年）后')),
          M(86.1, 1450, 'gis', CLIO, 'probable', *GA('Kingdom of Scotland', '1314–1474', 86.1), 0.48, 1450, 'estimate', W, 'disputed', *EP(1450, '0.48', 'below the 0.5 million of 1500 in the enwiki table', '低于英文维基表中1500年之50万')),
          M(88.9, 1500, 'gis', CLIO, 'probable', *GA('Kingdom of Scotland', '1475–1551', 88.9, ' With Orkney and Shetland.', '含奥克尼与设得兰。'), 0.5, 1500, 'published', W, 'probable', 'Population: about 0.5 million in 1500 (enwiki "Demographics of Scotland").', '人口：1500年约50万（英文维基“苏格兰人口”）。'),
          M(91.9, 1575, 'gis', CLIO, 'probable', *GA('Kingdom of Scotland', '1556–1578', 91.9), 0.8, 1600, 'published', W, 'probable', 'Population: about 0.8 million in 1600 (enwiki "Demographics of Scotland").', '人口：1600年约80万（英文维基“苏格兰人口”）。'),
          M(92.4, 1605, 'gis', CLIO, 'probable', *GA('Kingdom of Scotland', '1602–1608', 92.4, ' The last snapshot before the union composite.', '联合合成实体前之末次快照。'), 0.95, 1640, 'estimate', W, 'disputed', *EP(1640, '0.95', 'between the 0.8 million of 1600 and the hearth-tax figure of 1691', '介于1600年之80万与1691年炉灶税数字之间')),
          M(92.4, 1670, 'derived', CLIO, 'probable', 'Area: as the last Cliopatria snapshot (1602–1608), 92.4 thousand km²; no change of territory.', '面积：同Cliopatria末次快照（1602—1608年），92.4千平方公里；领土无变化。',
            1.23, 1680, 'derived', W, 'probable', 'Population: about 1.23 million before the famine of the 1690s (1,234,575 by the hearth-tax reckoning of 1691).', '人口：1690年代饥荒前约123万（1691年炉灶税推算为1,234,575人）。'),
          M(92.4, 1700, 'derived', CLIO, 'probable', 'Area: as the last Cliopatria snapshot (1602–1608), 92.4 thousand km².', '面积：同Cliopatria末次快照（1602—1608年），92.4千平方公里。',
            1.0, 1707, 'published', WS, 'probable', 'Population: about 1.0 million in 1707 after the famine (enwiki table); Webster counted 1,265,380 in 1755.', '人口：饥荒后1707年约100万（英文维基表）；1755年韦伯斯特计得1,265,380人。')],
    DAL: [M(15.8, 560, 'gis', CLIO, 'probable', *GA('Dál Riata', '540–586', 15.8, ' Argyll with the Irish lands.', '阿盖尔连同爱尔兰领地。'), 0.04, 600, 'estimate', W, 'disputed', *EP(600, '0.04', 'Argyll and north-east Antrim; the Senchus Fer nAlban counts houses for levies', '阿盖尔与安特里姆东北；《苏格兰人之史》按户计征')),
          M(14.7, 700, 'gis', CLIO, 'probable', *GA('Dál Riata', '644–749', 14.7, ' Argyll after the loss of the Irish lands.', '失爱尔兰领地后之阿盖尔。'), 0.035, 700, 'estimate', W, 'disputed', *EP(700, '0.035', 'Argyll only', '仅阿盖尔')),
          M(15.0, 800, 'estimate', W, 'disputed', *EA(15.0, 'Argyll; the Cliopatria polygon of 750–839 (59.7) includes Pictish lands', '阿盖尔；Cliopatria之750—839年多边形（59.7）含皮克特领地'), 0.035, 800, 'estimate', W, 'disputed', *EP(800, '0.035', 'as before; Norse raids', '同前；北欧人劫掠'))],
    STR: [M(9.5, 600, 'estimate', W, 'disputed', *EA(9.5, 'the Clyde valley and Lennox', '克莱德河谷与伦诺克斯，旧值'), 0.04, 600, 'estimate', W, 'disputed', *EP(600, '0.04', 'no written basis', '无文献依据')),
          M(11.5, 700, 'gis', CLIO, 'probable', *GA('Strathclyde', '647–749', 11.5), 0.055, 750, 'estimate', W, 'disputed', *EP(750, '0.055', 'no written basis', '无文献依据')),
          M(15.0, 950, 'estimate', W, 'disputed', *EA(15.0, 'from Loch Lomond to the Eamont at its 10th-century height; the Cliopatria polygon (9.4) leaves out Cumbria', '10世纪盛时自洛蒙德湖至伊蒙特河；Cliopatria多边形（9.4）不含坎布里亚'), 0.075, 950, 'estimate', W, 'disputed', *EP(950, '0.075', 'with Cumbria', '含坎布里亚'))],
    ISL: [M(12.2, 1090, 'gis', CLIO, 'probable', *GA('Kingdom of the Isles', '1085–1093', 12.2), 0.03, 1090, 'estimate', W, 'disputed', *EP(1090, '0.03', 'Mann and the Hebrides', '马恩与赫布里底')),
          M(14.6, 1130, 'gis', CLIO, 'probable', *GA('Kingdom of the Isles', '1094–1168', 14.6), 0.04, 1130, 'estimate', W, 'disputed', *EP(1130, '0.04', 'Mann and the Hebrides', '马恩与赫布里底')),
          M(6.0, 1200, 'gis', CLIO, 'probable', *GA('Kingdom of Mann', '1177–1259', 6.0, ' Mann, Lewis and Skye.', '马恩、刘易斯与斯凯。'), 0.025, 1200, 'estimate', W, 'disputed', *EP(1200, '0.025', 'Mann and the northern isles', '马恩与北部诸岛'))],
    DUB: [M(2.0, 870, 'estimate', W, 'disputed', *EA(2.0, 'Dublin and its hinterland (the legacy figure)', '都柏林及其腹地（旧值）'), 0.008, 870, 'estimate', W, 'disputed', *EP(870, '0.008', 'the longphort and its hinterland', '长船营地及其腹地')),
          M(2.5, 930, 'estimate', W, 'disputed', *EA(2.5, 'Dublin and Fingal to Wicklow; York counted to P01426', '都柏林与芬格尔至威克洛；约克计入P01426'), 0.012, 930, 'estimate', W, 'disputed', *EP(930, '0.012', 'the town and Fingal', '城镇与芬格尔')),
          M(2.6, 970, 'estimate', W, 'disputed', *EA(2.6, 'Dublin and Fingal to Wicklow and Leixlip', '都柏林与芬格尔至威克洛与利克斯利普'), 0.015, 970, 'estimate', W, 'disputed', *EP(970, '0.015', 'the town and Fingal', '城镇与芬格尔'))],
    ULA: [M(9.0, 550, 'estimate', W, 'disputed', *EA(9.0, 'Antrim, Down and north Louth east of the Bann', '班恩河以东之安特里姆、唐与北劳斯'), 0.06, 550, 'estimate', W, 'disputed', *EP(550, '0.06', 'no written basis', '无文献依据')),
          M(7.6, 700, 'estimate', W, 'disputed', *EA(7.6, 'Antrim and Down', '安特里姆与唐'), 0.05, 700, 'estimate', W, 'disputed', *EP(700, '0.05', 'no written basis', '无文献依据')),
          M(6.5, 900, 'estimate', W, 'disputed', *EA(6.5, 'Antrim and Down after the loss of Conaille', '失科奈尔后之安特里姆与唐'), 0.055, 900, 'estimate', W, 'disputed', *EP(900, '0.055', 'no written basis', '无文献依据')),
          M(6.1, 1100, 'estimate', W, 'disputed', *EA(6.1, 'Down and south Antrim', '唐与南安特里姆'), 0.06, 1100, 'estimate', W, 'disputed', *EP(1100, '0.06', 'no written basis', '无文献依据'))],
    AIL: [M(10.5, 750, 'estimate', W, 'disputed', *EA(10.5, 'Inishowen, Tyrone and Derry', '伊尼什欧文、蒂龙与德里'), 0.07, 750, 'estimate', W, 'disputed', *EP(750, '0.07', 'no written basis', '无文献依据')),
          M(13.0, 900, 'estimate', W, 'disputed', *EA(13.0, 'the Cenél nEógain lands with Cenél Conaill under the over-king', '欧文支领地连同霸王治下之科奈尔支'), 0.09, 900, 'estimate', W, 'disputed', *EP(900, '0.09', 'no written basis', '无文献依据')),
          M(13.4, 1030, 'estimate', W, 'disputed', *EA(13.4, 'with Inishowen and Derry', '含伊尼什欧文与德里'), 0.1, 1030, 'estimate', W, 'disputed', *EP(1030, '0.1', 'no written basis', '无文献依据')),
          M(14.5, 1150, 'estimate', W, 'disputed', *EA(14.5, 'with the lands taken in Airgíalla', '含取自艾尔吉阿拉之地'), 0.11, 1150, 'estimate', W, 'disputed', *EP(1150, '0.11', 'no written basis', '无文献依据')),
          M(8.0, 1220, 'estimate', W, 'disputed', *EA(8.0, 'Tír Eoghain without Tír Chonaill', '不含蒂尔康奈尔之蒂尔欧文'), 0.075, 1220, 'estimate', W, 'disputed', *EP(1220, '0.075', 'no written basis', '无文献依据')),
          M(8.5, 1300, 'estimate', W, 'disputed', *EA(8.5, 'Tyrone, Armagh and south Derry', '蒂龙、阿马与南德里'), 0.08, 1300, 'estimate', W, 'disputed', *EP(1300, '0.08', 'no written basis', '无文献依据')),
          M(11.5, 1450, 'estimate', W, 'disputed', *EA(11.5, 'Tyrone with Armagh and Derry after the earldom\'s collapse', '伯爵领崩溃后之蒂龙连同阿马与德里'), 0.1, 1450, 'estimate', W, 'disputed', *EP(1450, '0.1', 'no written basis', '无文献依据')),
          M(12.6, 1580, 'estimate', W, 'disputed', *EA(12.6, 'Tyrone, Armagh and Coleraine', '蒂龙、阿马与科尔雷恩'), 0.12, 1590, 'estimate', W, 'disputed', *EP(1590, '0.12', 'Ireland was about 1 million in 1600; Tyrone a large lordship', '1600年爱尔兰约100万；蒂龙为大领'))],
    TCO: [M(5.4, 1300, 'estimate', W, 'disputed', *EA(5.4, 'Donegal without Inishowen', '不含伊尼什欧文之多尼戈尔'), 0.04, 1300, 'estimate', W, 'disputed', *EP(1300, '0.04', 'no written basis', '无文献依据')),
          M(5.9, 1450, 'estimate', W, 'disputed', *EA(5.9, 'Donegal; tributary lordships not counted (§7.1)', '多尼戈尔；纳贡领地不计（§7.1）'), 0.05, 1450, 'estimate', W, 'disputed', *EP(1450, '0.05', 'no written basis', '无文献依据')),
          M(6.5, 1560, 'estimate', W, 'disputed', *EA(6.5, 'Donegal with Inishowen', '多尼戈尔连同伊尼什欧文'), 0.065, 1590, 'estimate', W, 'disputed', *EP(1590, '0.065', 'no written basis', '无文献依据'))],
    LOI: [M(11.0, 1380, 'estimate', W, 'disputed', *EA(11.0, 'Islay, Kintyre, Lochaber, Garmoran and the Outer Isles', '艾莱、金泰尔、洛哈伯、加莫兰与外群岛'), 0.04, 1380, 'estimate', W, 'disputed', *EP(1380, '0.04', 'no written basis', '无文献依据')),
          M(19.0, 1450, 'estimate', W, 'disputed', *EA(19.0, 'the Isles with the earldom of Ross (to 1475)', '群岛连同罗斯伯爵领（至1475年）'), 0.07, 1450, 'estimate', W, 'disputed', *EP(1450, '0.07', 'no written basis', '无文献依据'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= (e if e < 9000 else 2026), (sid, s, e, v[6])
        assert s <= int(v[1]) <= (e if e < 9000 else 2026), (sid, s, e, v[1])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. events (§4a): phase boundaries explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        for x in rows:
            if x['marks'] != marks:
                d._note('set_event_link', f'{eid};{pid}', f'marks {x["marks"] or "∅"} -> {marks}', W); x['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_ = 'phase'
mark('E00010', SCO, PH_)                                        # Glorious Revolution (1688–1689): the 1689 boundary
mark('E04426', DAL, 'end')                                      # Kenneth MacAlpin's conquest of Pictland (843–848)
EVS = [
    ('Battle of Mag Rath', '马格拉斯之役', 'evt.battle', 637, 637, [(DAL, 'party', PH_), (ULA, 'party', '')],
     'Domnall mac Áedo, king of Tara, defeated Congal Cáech of the Ulaid and his ally Domnall Brecc of Dál Riata at Mag Rath (Moira, County Down); Congal was killed and Dál Riata lost its Irish lands.',
     '塔拉王多姆纳尔·麦克艾多于马格拉斯（唐郡莫伊拉）败乌拉德之孔加尔·凯赫及其盟友达尔里阿达之多姆纳尔·布雷克；孔加尔阵亡，达尔里阿达失其爱尔兰领地。', {'certainty': 'probable'}),
    ('Battle of Strathcarron', '斯特拉斯卡伦之役', 'evt.battle', 642, 642, [(STR, 'party', PH_), (DAL, 'party', '')],
     'The Britons under Owain (Hoan) killed Domnall Brecc, king of Dál Riata, at Strathcarron (Annals of Ulster).',
     '欧文（霍安）所率之不列颠人于斯特拉斯卡伦杀达尔里阿达王多姆纳尔·布雷克（《阿尔斯特编年史》）。', {'certainty': 'probable'}),
    ('Battle of Faughart (735)', '福哈特之役（735年）', 'evt.battle', 735, 735, [(ULA, 'party', PH_), (AIL, 'party', '')],
     'Áed Allán of the Cenél nEógain killed Áed Róin, king of the Ulaid, at Faughart near Dundalk; the Ulaid lost the lands south of the Newry river.',
     '欧文支之艾德·阿兰于邓多克附近之福哈特杀乌拉德王艾德·罗因；乌拉德失纽里河以南之地。', {'certainty': 'probable'}),
    ('Óengus mac Fergusa\'s conquest of Dál Riata', '恩古斯·麦克弗格索征服达尔里阿达', 'evt.invasion', 741, 741, [(DAL, 'affected', ''), (PIC, 'party', '')],
     'The "smiting of Dál Riata" by Óengus, king of the Picts (Annals of Ulster, 741), after his capture of Dunadd (736).',
     '皮克特王恩古斯继攻取敦纳德（736年）后“击破达尔里阿达”（《阿尔斯特编年史》，741年）。', {'certainty': 'probable'}),
    ('Battle of Clóiteach', '克洛伊特赫之役', 'evt.battle', 789, 789, [(AIL, 'party', PH_)],
     'Áed Oirdnide of the Cenél nEógain defeated Domnall mac Áeda Muindeirg of the Cenél Conaill; afterwards the kings of Ailech were always of the Cenél nEógain.',
     '欧文支之艾德·奥尔德尼德败科奈尔支之多姆纳尔·麦克艾达·穆因德格；此后艾莱赫王皆出欧文支。', {'certainty': 'probable'}),
    ('Siege of Dumbarton', '敦巴顿之围', 'evt.siege', 870, 870, [(STR, 'party', PH_), (DUB, 'party', '')],
     'Amlaíb and Ímar, kings of Dublin, took Dumbarton Rock after a four-month siege and carried off its people; the kingdom moved its centre to Govan.',
     '都柏林王阿姆莱布与伊马尔围城四月后攻取敦巴顿岩并掳其民；王国中心迁至戈万。'),
    ('Battle of Brunanburh', '布鲁南堡之役', 'evt.battle', 937, 937, [(WES, 'party', ''), (DUB, 'party', ''), (SCO, 'party', ''), (STR, 'party', '')],
     'Æthelstan defeated Amlaíb mac Gofraid of Dublin, Constantine II of Alba and Owain of Strathclyde.',
     '埃塞尔斯坦败都柏林之阿姆莱布·麦克戈弗赖德、阿尔巴之康斯坦丁二世与斯特拉斯克莱德之欧文。'),
    ('Battle of Tara (980)', '塔拉之役（980年）', 'evt.battle', 980, 980, [(DUB, 'party', 'end'), (MEA, 'party', '')],
     'Máel Sechnaill mac Domnaill of Mide defeated the Norse of Dublin and the Isles under Amlaíb Cuarán\'s son Ragnall, took Dublin and freed the Uí Néill from its tribute; Amlaíb retired to Iona.',
     '米斯之马尔·塞赫纳尔·麦克多姆奈尔败阿姆莱布·夸兰之子拉格纳尔所率都柏林与群岛北欧人，取都柏林，免除乌伊尼尔之贡；阿姆莱布退隐爱奥那。'),
    ('Battle of Cráeb Tulcha', '克雷布图尔哈之役', 'evt.battle', 1004, 1004, [(ULA, 'party', PH_), (AIL, 'party', '')],
     'The Cenél nEógain defeated the Ulaid at Cráeb Tulcha; Eochaid mac Ardgail, king of the Ulaid, and Áed mac Domnaill, king of Ailech, were both killed.',
     '欧文支于克雷布图尔哈败乌拉德；乌拉德王伊奥赫德·麦克阿尔德盖尔与艾莱赫王艾德·麦克多姆奈尔俱亡。', {'certainty': 'probable'}),
    ('Battle of Carham', '卡勒姆之役', 'evt.battle', 1018, 1018, [(SCO, 'party', ''), (STR, 'party', 'end')],
     'Malcolm II of Scotland and Owain Foel of Strathclyde defeated the Northumbrians under Uhtred or Eadwulf of Bamburgh; Lothian passed to the Scots.',
     '苏格兰之马尔科姆二世与斯特拉斯克莱德之欧文·弗尔败班堡之乌特雷德或埃德伍尔夫所率诺森布里亚人；洛锡安归苏格兰。', {'certainty': 'probable'}),
    ('Battle of Renfrew', '伦弗鲁之役', 'evt.battle', 1164, 1164, [(ISL, 'party', PH_), (SCO, 'party', '')],
     'Somerled, ruler of Argyll and the Isles, was killed invading Scotland; Godred II returned to Mann and Somerled\'s sons kept the southern isles.',
     '阿盖尔与群岛之统治者萨默莱德入侵苏格兰时战死；戈德雷德二世返马恩，萨默莱德诸子保有南部诸岛。'),
    ('John de Courcy\'s conquest of Ulaid', '约翰·德库西征服乌拉德', 'evt.invasion', 1177, 1177, [(ULA, 'affected', 'end'), (ENG, 'party', '')],
     'John de Courcy took Dún Lethglaise (February 1177) and defeated Ruaidrí Mac Duinn Sléibe; he built Carrickfergus and Dundrum and founded the earldom of Ulster.',
     '约翰·德库西取敦莱斯格拉谢（1177年2月）并败鲁艾德里·麦克杜因·斯莱贝；其筑卡里克弗格斯与邓德拉姆，建阿尔斯特伯爵领。'),
    ('Battle of Down', '唐之役', 'evt.battle', 1260, 1260, [(AIL, 'party', PH_), (ENG, 'party', '')],
     'Brian Ó Néill, high-king of the Irish, and Áed Ua Conchobair were defeated near Downpatrick by the English of Ulster; Brian was killed (14 May 1260).',
     '爱尔兰人之至高王布赖恩·奥尼尔与艾德·乌阿·孔霍拜尔于唐帕特里克附近为阿尔斯特英格兰人所败；布赖恩阵亡（1260年5月14日）。'),
    ('Battle of Largs', '拉格斯之役', 'evt.battle', 1263, 1263, [(SCO, 'party', ''), (NOR, 'party', ''), (ISL, 'party', '')],
     'Alexander III\'s army met Haakon IV\'s expedition on the Firth of Clyde (2 October 1263); the storm-damaged fleet withdrew and the Isles were ceded at Perth (1266).',
     '亚历山大三世之军于克莱德湾迎击哈康四世远征（1263年10月2日）；遭风暴重创之舰队撤退，群岛于珀斯割让（1266年）。'),
    ('Wars of Scottish Independence', '苏格兰独立战争', 'evt.war', 1296, 1357, [(SCO, 'party', ''), (ENG, 'party', '')],
     'The English attempts to rule Scotland, from Edward I\'s invasion (1296) to the Treaty of Berwick (1357) that released David II.',
     '英格兰欲统治苏格兰之战争，自爱德华一世入侵（1296年）至释放大卫二世之贝里克条约（1357年）。'),
    ('Treaty of Edinburgh–Northampton', '爱丁堡—北安普敦条约', 'evt.treaty', 1328, 1328, [(SCO, 'party', ''), (ENG, 'party', '')],
     'England recognised Scotland as fully independent and Robert I as its king (signed 17 March, ratified 1 May 1328).',
     '英格兰承认苏格兰完全独立及罗伯特一世为其王（3月17日签订，1328年5月1日批准）。'),
    ('Battle of Harlaw', '哈洛之役', 'evt.battle', 1411, 1411, [(LOI, 'party', ''), (SCO, 'party', '')],
     'Donald, Lord of the Isles, fought the forces of the regent Albany under the Earl of Mar near Inverurie (24 July 1411) over the earldom of Ross.',
     '群岛领主唐纳德为罗斯伯爵领于因弗鲁里附近与摄政奥尔巴尼麾下马尔伯爵之军交战（1411年7月24日）。'),
    ('Treaty of Westminster–Ardtornish', '威斯敏斯特—阿德托尼什条约', 'evt.treaty', 1462, 1462, [(LOI, 'party', ''), (ENG, 'party', '')],
     'John of Islay, Lord of the Isles, and Edward IV agreed (13 February 1462) that a conquered Scotland north of the Forth would be divided between the Lord of the Isles and the Earl of Douglas.',
     '群岛领主艾莱的约翰与爱德华四世约定（1462年2月13日）：若征服苏格兰，福斯河以北由群岛领主与道格拉斯伯爵瓜分。'),
    ('Surrender and regrant of Tyrone', '蒂龙之降封再授', 'evt.treaty', 1542, 1542, [(AIL, 'party', PH_), (ENG, 'party', '')],
     'Conn Bacach Ó Néill submitted to Henry VIII at Greenwich and received Tyrone back as Earl of Tyrone (1 October 1542).',
     '孔·巴卡赫·奥尼尔于格林尼治向亨利八世降服，受还蒂龙为蒂龙伯爵（1542年10月1日）。'),
    ('Scottish Reformation Parliament', '苏格兰宗教改革议会', 'evt.religious', 1560, 1560, [(SCO, 'party', PH_)],
     'The Parliament of August 1560 abolished papal jurisdiction, forbade the Mass and adopted the Scots Confession.',
     '1560年8月之议会废除教皇管辖权，禁止弥撒，采纳《苏格兰信纲》。'),
    ('Battle of Farsetmore', '法塞特莫尔之役', 'evt.battle', 1567, 1567, [(TCO, 'party', ''), (AIL, 'party', '')],
     'Aodh Ó Domhnaill defeated Shane O\'Neill near Letterkenny (8 May 1567), ending the Ó Néill claim to rule Tyrconnell.',
     '埃·奥唐奈于莱特肯尼附近败肖恩·奥尼尔（1567年5月8日），终结奥尼尔对蒂尔康奈尔之统治主张。'),
    ('Nine Years\' War (Ireland)', '九年战争（爱尔兰）', 'evt.war', 1593, 1603, [(AIL, 'party', ''), (TCO, 'party', ''), (ENG, 'party', '')],
     'The confederacy of Hugh O\'Neill and Red Hugh O\'Donnell, with Spanish help (Kinsale, 1601), against the English crown, ended at Mellifont (30 March 1603).',
     '休·奥尼尔与红休·奥唐奈之同盟得西班牙援助（金赛尔，1601年），对抗英格兰王权，终于梅利丰特（1603年3月30日）。'),
    ('Treaty of Mellifont', '梅利丰特条约', 'evt.treaty', 1603, 1603, [(AIL, 'party', 'end'), (TCO, 'party', 'end'), (ENG, 'party', '')],
     'Hugh O\'Neill submitted to Lord Mountjoy (30 March 1603) and was pardoned and confirmed as Earl of Tyrone; Rory O\'Donnell was made Earl of Tyrconnell.',
     '休·奥尼尔向芒乔伊勋爵降服（1603年3月30日），获赦并确认为蒂龙伯爵；罗里·奥唐奈受封蒂尔康奈尔伯爵。'),
    ('Union of the Crowns', '王冠联合', 'evt.succession', 1603, 1603, [(SCO, 'party', ''), (ENG, 'party', '')],
     'James VI of Scotland succeeded Elizabeth I as king of England and Ireland (24 March 1603); the kingdoms kept their own parliaments (U0008).',
     '苏格兰之詹姆斯六世继伊丽莎白一世为英格兰与爱尔兰国王（1603年3月24日）；各王国保留本国议会（U0008）。'),
    ('Bishops\' Wars', '主教战争', 'evt.war', 1639, 1640, [(SCO, 'party', ''), (ENG, 'party', '')],
     'Charles I\'s two campaigns against the Covenanters, who occupied Newcastle (1640); the Treaty of Ripon followed.',
     '查理一世对盟约派之两次征讨，盟约派占纽卡斯尔（1640年）；随后订立里彭条约。'),
    ('Battle of Worcester', '伍斯特之役', 'evt.battle', 1651, 1651, [(SCO, 'party', 'end'), (CMW, 'party', '')],
     'Cromwell defeated Charles II\'s Scottish army (3 September 1651); Scotland was occupied and united with the Commonwealth.',
     '克伦威尔败查理二世之苏格兰军（1651年9月3日）；苏格兰被占领并并入共和国。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 8. flags (§7c): Scotland only; the Gaelic and Norse kingdoms have no attested flag
FOTW_SC = 'fotw_scotland'
d.add_source(FOTW_SC, 'Flags of the World, "Royal Banner of Scotland" and "Scotland (United Kingdom)" (crwflags.com; read through search extracts, S244)', 'https://crwflags.com/FOTW/FLAGS/gb-sc-rb.html', DATE,
             'The royal arms of Scotland, a red lion rampant within a double tressure flory-counter-flory on gold; the saltire as the flag of Scotland and its history.')
FB = 'Royal Banner of Scotland.svg'
for s, e in ((1222, 1304), (1306, 1542)):
    d.add_flag(SCO, start=s, end=e, commons_file=FB, evidence='depicted', source=W + ';' + FOTW_SC, name_en='Royal Banner (Lion Rampant)', name_zh='王家旗（立狮旗）',
               certainty='probable', note_en='The banner of the royal arms, a red lion rampant on gold, first shown on Alexander II\'s seal (1222), the double tressure added under Alexander III; the medieval principal banner (§7c D1), checked against Flags of the World.',
               note_zh='王家纹章旗，金底红色立狮，最早见于亚历山大二世之印（1222年），亚历山大三世时加双重花边；中世纪之主要旗帜（§7c D1），经世界旗帜网核对。')
for s, e in ((1542, 1651), (1660, 1707)):
    d.add_flag(SCO, start=s, end=e, commons_file='Flag of Scotland.svg', evidence='attested', source=W + ';' + FOTW_SC, name_en='Saltire', name_zh='圣安德鲁十字旗',
               certainty='probable', note_en='The white saltire on blue, St Andrew\'s Cross: a field sign from 1385, a naval flag by 1507 and first shown as the banner of the kingdom in Sir David Lyndsay\'s armorial (1542).',
               note_zh='蓝底白色斜十字，即圣安德鲁十字：1385年起为战场标识，1507年已为舰旗，1542年首见于戴维·林赛爵士之纹章录为王国旗帜。')

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
def ADM(**kw):
    AD.append(d.add_administration(source=W, **kw))
ADM(name_en='Earldom of Orkney', name_zh='奥克尼伯国', type='protectorate', start=900, end=1472, start_precision='circa', admin_polity_ids=NOR,
    present_day_codes='GBR', wikidata='Q4148098', certainty='probable',
    note_en='Orkney, Shetland and at times Caithness and Sutherland under Norse earls who held them of the Norwegian kings (recorded, D6 a, i5_v1); the kings installed and deposed earls (1098, 1195, 1231, 1379), kept Shetland directly after 1195 and pledged the islands to Scotland (1468–1469); annexed by Scotland in 1472. Caithness was held of the Scottish kings.',
    note_zh='奥克尼、设得兰及时而凯斯内斯与萨瑟兰，由自挪威国王受封之北欧伯爵治理（另录，D6 a，i5_v1）；国王册立与废黜伯爵（1098、1195、1231、1379年），1195年后直辖设得兰，1468—1469年将诸岛质押予苏格兰；1472年并入苏格兰。凯斯内斯则自苏格兰国王受封。')
ADM(name_en='Kingdom of the South Isles (Clann Somairle)', name_zh='南群岛王国（萨默莱德支）', type='protectorate', start=1164, end=1266, admin_polity_ids=NOR,
    present_day_codes='GBR', certainty='probable',
    note_en='The southern Hebrides, Argyll\'s islands and Kintyre held by Somerled\'s sons and grandsons (MacDougall, MacRuairi, MacDonald) as kings of the Suðreyjar under Norwegian overlordship, contested by the Scottish kings; Haakon IV installed Uspak (1230) and made Ewen of Argyll king (1248) (recorded, i5_v1). Ceded to Scotland at Perth (1266).',
    note_zh='南赫布里底、阿盖尔诸岛与金泰尔，由萨默莱德之子孙（麦克杜格尔、麦克鲁埃里、麦克唐纳）以南群岛之王身份在挪威宗主下领有，苏格兰国王与之争夺；哈康四世立乌斯帕克（1230年）并封阿盖尔之尤恩为王（1248年）（另录，i5_v1）。依珀斯条约（1266年）割予苏格兰。')
ADM(name_en='Isle of Man (Lordship of Mann)', name_zh='马恩岛（马恩领地）', type='protectorate', start=1266, admin_polity_ids=f'{SCO};{ENG};{UK}',
    present_day_codes='IMN', wikidata='Q9676', certainty='probable',
    note_en='Mann after the Treaty of Perth (1266): governed by bailiffs of the Scottish kings, seized by Edward I (1290) and contested until 1333; then held of the English crown by the lords of Mann (Montagu, Scrope, the Stanleys from 1405, the Dukes of Atholl) with the Tynwald and its own laws, revested in the Crown (1765); a Crown dependency whose defence and foreign relations the Crown conducts (I2 T1, S239 C077). Counted to Scotland (1266–1333), England (1333–1707) and the United Kingdom (from 1707).',
    note_zh='珀斯条约（1266年）后之马恩：由苏格兰国王之执行官治理，1290年为爱德华一世所夺，争夺至1333年；此后由马恩领主（蒙塔古、斯克罗普、1405年起斯坦利家族、阿瑟尔公爵）自英格兰王冠受封，保有廷瓦尔德与本地法律，1765年收归王室；王室属地，防务与外交由王室负责（I2 T1，S239 C077）。计入苏格兰（1266—1333年）、英格兰（1333—1707年）与联合王国（1707年起）。')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SCO, 'Kingdom of Alba', 'same', 'Q1991742', 'Snapshots 900–1293 (41.7 to 85.3 thousand km²) (date_check: ours from 843, D3 a)', '快照900—1293年（41.7至85.3千平方公里）（date_check：本库自843年起，D3 a）')
CW(SCO, 'Kingdom of Scotland', 'same', 'Q230791', 'Snapshots 1294–1608 (86.1 to 92.4 thousand km²; none for 1305–1313 or after 1608, the union composite) (date_check: ours to 1707)',
   '快照1294—1608年（86.1至92.4千平方公里；1305—1313年及1608年后无，后者为联合合成实体）（date_check：本库至1707年）')
CW(DAL, 'Dál Riata', 'same', 'Q111471', 'Snapshots 540–899 (14.7 to 59.7 thousand km²; 750–839 drawn with Pictish lands) (date_check: ours c. 498–843)', '快照540—899年（14.7至59.7千平方公里；750—839年含皮克特领地）（date_check：本库约498—843年）')
CW(STR, 'Strathclyde', 'same', 'Q124661', 'Snapshots 644–1033 (9.4 to 11.5 thousand km²; Cumbria south of the Solway not drawn) (date_check: ours c. 450–1018, D1 a)', '快照644—1033年（9.4至11.5千平方公里；索尔韦湾以南之坎布里亚未绘）（date_check：本库约450—1018年，D1 a）')
CW(ISL, 'Kingdom of the Isles', 'same', 'Q459188', 'Snapshots 1085–1176 (6.0 to 14.6 thousand km²)', '快照1085—1176年（6.0至14.6千平方公里）')
CW(ISL, 'Kingdom of Mann', 'same', 'Q459188', 'Snapshots 1177–1271 (6.0 thousand km²) (date_check: ours to 1265; Mann an administration from 1266)', '快照1177—1271年（6.0千平方公里）（date_check：本库至1265年；1266年起马恩为非政权领土）')

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, source=kw.pop('source', W), **kw))
X(name_en='Airgíalla (Oriel) and the MacMahon lordship', name_zh='艾尔吉阿拉（奥里尔）与麦克马洪领地', start=500, end=1590, start_precision='circa', end_precision='exact', outcome='filter', related_polity_id=AIL,
  reason_en=('Tested (S239 C028): a confederation of nine minor kingdoms under an over-king paying "nominal suzerainty", usually tributary to Ailech; from 735 '
             'under the dominance of the Cenél nEógain. Its kings were not provincial over-kings (rí ruirech) and held no other kingdoms as dependants for 25 '
             'years: below the filter of the Irish kingdoms (R2 a, F2(a) and F3). The later MacMahon lordship of Oriel (to the composition of 1590) likewise.'),
  reason_zh=('经检验（S239 C028）：九小王国之联盟，奉一霸王为“名义宗主”，通常向艾莱赫纳贡；735年起受欧文支支配。其王非省级霸王（rí ruirech），亦未以他国为属达25年：'
             '未达爱尔兰诸王国之筛选（R2 a，F2(a)与F3）。其后之麦克马洪奥里尔领地（至1590年协议）亦然。'))
X(name_en='Earldom of Orkney', name_zh='奥克尼伯国', start=880, end=1472, start_precision='circa', end_precision='exact', outcome='i5_v1', related_polity_id=NOR,
  reason_en=('Tested (S239 C051; D6 a): Norse earls held Orkney, Shetland and Caithness of the Norwegian kings and fought their own wars in Scotland and the Isles '
             '(Sigurd the Stout, Thorfinn the Mighty); but the kings invested, deposed and installed them: Magnus Barelegs deposed Paul and Erlend and set his son '
             'Sigurd over the islands (1098), Sverre took Shetland from Harald Maddadsson (1195), Haakon IV invested the Angus line (1236) and Haakon VI Henry '
             'Sinclair (1379): an overlord\'s choice of ruler (V1). Recorded as an administration of Norway (W10); pledged to Scotland 1468–1469 and annexed 1472.'),
  reason_zh=('经检验（S239 C051；D6 a）：北欧伯爵自挪威国王受封奥克尼、设得兰与凯斯内斯，并自行征战苏格兰与群岛（壮汉西居尔、强者托尔芬）；然国王册封、废黜并册立之：'
             '赤脚王马格努斯废保罗与埃尔伦德，立其子西居尔统诸岛（1098年），斯韦雷自哈拉尔德·马达德松手中夺设得兰（1195年），哈康四世册封安格斯一系（1236年），哈康六世'
             '册封亨利·辛克莱（1379年）：宗主择定统治者（V1）。记为挪威之非政权领土（W10）；1468—1469年质押予苏格兰，1472年并入。'))
X(name_en='Province of Moray (the mormaers and kings of Moray)', name_zh='马里省（马里诸督与诸王）', start=900, end=1130, start_precision='circa', end_precision='exact', outcome='i1', related_polity_id=SCO,
  reason_en=('Tested (S239 C053): the rulers of Moray, successors of Fortriu, are styled mormaers in some sources and kings of Moray or of Alba in others; Findláech '
             'and Macbeth\'s house held the throne of Alba (Macbeth 1040–1057, Lulach 1057–1058) and are kings of Scotland in the data. Máel Snechtai and Óengus '
             'challenged the kings from Moray until Óengus fell at Stracathro (1130): claimants to Alba and provincial rulers within it, not a kingdom de facto '
             'independent of it for a defined period (I1).'),
  reason_zh=('经检验（S239 C053）：福特鲁之继承者马里之统治者，部分史料称督（mormaer），部分称马里王或阿尔巴王；芬德莱赫与麦克白一系据阿尔巴王位（麦克白1040—1057年，'
             '卢拉赫1057—1058年），本库列为苏格兰国王。马尔·斯内赫泰与恩古斯据马里与诸王相抗，至恩古斯战死斯特拉卡斯罗（1130年）：为阿尔巴之王位争夺者及其境内之省级统治者，'
             '非于某一确定时期事实独立于阿尔巴之王国（I1）。'))
X(name_en='Kingdom of Bréifne (the Ua Ruairc kings)', name_zh='布雷夫尼王国（乌阿鲁艾尔克诸王）', start=900, end=1605, start_precision='circa', end_precision='exact', outcome='filter',
  reason_en=('Tested (S239 C055; D8 a): an over-kingdom of túatha under the Ua Ruairc in the province of Connacht. Tigernán Ua Ruairc (1124–1172) took Dublin '
             'briefly and held East Mide, but as a share granted and withdrawn by the Ua Conchobair high-kings, his overlords and rivals in turn, not as dependants '
             'of Bréifne for 25 years (F3); after his death the kingdom split into West and East Bréifne (1256). Not a provincial over-kingdom (R2 a): below the filter.'),
  reason_zh=('经检验（S239 C055；D8 a）：康诺特省内乌阿鲁艾尔克治下之图阿哈霸王国。提格南·乌阿鲁艾尔克（1124—1172年）曾短暂取都柏林并领东米斯，然系乌阿孔霍拜尔至高王'
             '（时为其宗主、时为其对手）所授所夺之分地，非布雷夫尼之属地达25年（F3）；其卒后王国分为西、东布雷夫尼（1256年）。非省级霸王国（R2 a）：未达筛选。'))
X(name_en='Kingdom of the Isles before Godred Crovan (the Uí Ímair kings of the Isles)', name_zh='戈德雷德·克罗万前之群岛王国（伊瓦尔家族群岛诸王）', start=940, end=1079, start_precision='circa', end_precision='exact', outcome='i4', related_polity_id=ISL,
  reason_en=('Tested (S239 C060): the annals name kings of the Isles from the mid-10th century (Amlaíb Cuarán, Maccus and Gofraid sons of Harald, Ragnall mac Gofraid, '
             'Echmarcach), but the islands were held in turn by kings of Dublin, Uí Ímair dynasts, the earls of Orkney (Sigurd, Thorfinn) and Cnut\'s appointee Håkon: '
             'no continuous succession, seat or government can be traced ("probably not a continuous entity", enwiki) (I4). Godred Crovan\'s kingdom from 1079 is P00343.'),
  reason_zh=('经检验（S239 C060）：编年史自10世纪中叶起记有群岛之王（阿姆莱布·夸兰、哈拉尔德之子马库斯与戈弗赖德、拉格纳尔·麦克戈弗赖德、埃赫马尔卡赫），然诸岛先后为都柏林王、'
             '伊瓦尔家族成员、奥克尼伯爵（西居尔、托尔芬）与克努特所任之哈康所领：无可追溯之连续继承、驻地或政府（英文维基：“或非连续之实体”）（I4）。1079年起戈德雷德·克罗万之王国为P00343。'))
X(name_en='Kingdom of Dublin after the battle of Tara', name_zh='塔拉之役后之都柏林王国', start=980, end=1170, start_precision='exact', end_precision='exact', outcome='filter', related_polity_id=DUB,
  reason_en=('Tested (D2 a; S239 R2 a: the Norse town kingdoms pass only by F3): after Tara (980) Dublin paid tribute to Máel Sechnaill of Mide and, from 1000, to '
             'Brian Bórama; Sitric Silkbeard and his successors held Dublin and Fingal only, Echmarcach added Mann for 16 years (1036–1052), and from 1052 the kings of '
             'Leinster, Munster and Connacht installed their sons or Norse clients as kings. No 25 years of dependants or territory beyond the hinterland: `filter` '
             'until the Anglo-Norman capture (1170).'),
  reason_zh=('经检验（D2 a；S239 R2 a：北欧城市王国仅以F3入选）：塔拉之役（980年）后都柏林向米斯之马尔·塞赫纳尔、1000年起向布里安·博鲁纳贡；丝须西特里克及其继承者仅领都柏林'
             '与芬格尔，埃赫马尔卡赫另领马恩16年（1036—1052年），1052年起伦斯特、芒斯特与康诺特诸王立其子或北欧附庸为王。无25年之属地或腹地以外之领土：`filter`，至盎格鲁-诺曼人攻占（1170年）。'))
X(name_en='Lordship of Galloway (Fergus and his line)', name_zh='加洛韦领地（弗格斯及其后裔）', start=1110, end=1234, start_precision='circa', end_precision='exact', outcome='i5_v3', related_polity_id=SCO,
  reason_en=('Tested (S239 C070; D5 a): Fergus (d. 1161), "king of the Galwegians" in some charters, witnessed David I\'s charters (from 1136) and led the Galwegians in '
             'the king\'s host (the Standard, 1138); the lords paid tribute to the Scottish kings. Their wars were revolts against them, each ended by the overlord: '
             'Malcolm IV forced Fergus into Holyrood (1160); Uchtred and Gille Brigte\'s rising (1174) ended with Gille Brigte as Henry II\'s vassal and Roland '
             'installed by William (1186); Alexander II partitioned Galloway among Alan\'s heiresses (1234). A sub-ruler who made no war of his own (V3; the kingdoms '
             'of Britain reading, S239).'),
  reason_zh=('经检验（S239 C070；D5 a）：弗格斯（1161年卒），部分特许状称“加洛韦人之王”，自1136年起署大卫一世之特许状，并于王师中率加洛韦人（军旗之役，1138年）；诸领主向苏格兰国王纳贡。'
             '其战争为反叛宗主，皆由宗主终结：马尔科姆四世迫弗格斯入霍利鲁德（1160年）；乌特雷德与吉拉·布里格特之乱（1174年）以吉拉·布里格特为亨利二世封臣、威廉立罗兰（1186年）告终；'
             '亚历山大二世将加洛韦分予艾伦之女继承人（1234年）。为不自行作战之下属统治者（V3；不列颠诸王国之解读，S239）。'))
X(name_en='Kingdom of the South Isles (Clann Somairle)', name_zh='南群岛王国（萨默莱德支）', start=1164, end=1266, start_precision='exact', end_precision='exact', outcome='i5_v1', related_polity_id=NOR,
  reason_en=('Recorded (S244): after Somerled\'s death (1164) his sons Dubgall, Ragnall and Aonghus and their heirs held the southern isles, Argyll\'s islands and Kintyre '
             'as kings of the Suðreyjar under Norway, contested by the Kingdom of Mann and the Scottish kings; Haakon IV installed Uspak (Gille Escoib) as king (1230) '
             'and gave Ewen of Argyll the kingship (1248): an overlord\'s choice of ruler (V1). An administration of Norway (W10) until the Treaty of Perth (1266); the '
             'MacDonald Lordship of the Isles (from 1336) is added (D4 a).'),
  reason_zh=('记录（S244）：萨默莱德卒（1164年）后其子杜布加尔、拉格纳尔、恩古斯及其后人以南群岛之王身份在挪威宗主下领南部诸岛、阿盖尔诸岛与金泰尔，马恩王国与苏格兰国王与之争夺；'
             '哈康四世立乌斯帕克（吉勒·埃斯科布）为王（1230年），又授阿盖尔之尤恩王位（1248年）：宗主择定统治者（V1）。至珀斯条约（1266年）为挪威之非政权领土（W10）；'
             '麦克唐纳群岛领主国（1336年起）已增列（D4 a）。'))
assert XR == ['X0990', 'X0991', 'X0992', 'X0993', 'X0994', 'X0995', 'X0996', 'X0997'], XR

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the Dutch Republic 1649–1713 (rubric §5 no. 22), the Republic of Venice (no. 21), Kamakura (no. 5), Ghana (no. 26);
# England's phases of S243 for the neighbouring kingdom.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Ordinary for its time: subsistence farming, recurrent dearth and raiding.', '同时代一般水平：自给农业，时有饥荒与劫掠。')
EC = g('C', 'Pastoral and subsistence economy; cattle tribute, little coin.', '畜牧与自给经济；以牛纳贡，少有货币。')
GC = g('C', 'Kingship contested within the royal kin; kings often killed.', '王位于王族内争夺；国王常遭杀害。')
CCU = g('C', 'Monastic learning shared with its neighbours.', '与邻邦共享之修院学术。')
RT = {}
RT[SCO] = [
    CC(EC, g('C', 'Lost kings and Dunkeld to Norse raids; Constantine I killed (877).', '因北欧人劫掠失国王与邓凯尔德；康斯坦丁一世被杀（877年）。'), CCU, TC,
       g('C', 'Alternating succession between branches of Kenneth\'s house.', '肯尼思王室各支轮流继承。'), SC),
    CC(EC, g('B', 'Took Edinburgh and won Lothian at Carham (1018); defeated at Brunanburh.', '取爱丁堡，卡勒姆之役得洛锡安（1018年）；败于布鲁南堡。'), CCU, TC,
       g('C', 'Mormaers ruled provinces; four kings killed by rivals.', '诸督治理各省；四王为对手所杀。'), SC),
    CC(EC, g('C', 'Macbeth\'s and Malcolm III\'s wars; English armies installed kings.', '麦克白与马尔科姆三世之战；英格兰军队扶立国王。'),
       g('C', 'Queen Margaret\'s church reforms; Dunfermline priory.', '玛格丽特王后之教会改革；邓弗姆林修院。'), TC, GC, SC),
    CC(g('B', 'Royal burghs, the first Scottish coinage and the wool trade with Flanders.', '王家自治市，首批苏格兰铸币，与佛兰德斯之羊毛贸易。'),
       g('C', 'Defeated at the Standard (1138) and Alnwick (1174).', '败于军旗之役（1138年）与阿尼克（1174年）。'),
       g('B', 'Reformed abbeys: Melrose, Kelso, Holyrood; Romanesque churches.', '改革修院：梅尔罗斯、凯尔索、霍利鲁德；罗马式教堂。'), TC,
       g('B', 'Sheriffdoms, justiciars and feudal tenures under David I.', '大卫一世时之郡守、政法官与封建保有制。'), SC),
    CC(g('B', 'Growing burghs and overseas trade through Berwick.', '自治市增长，经贝里克之海外贸易。'),
       g('B', 'Won Largs (1263) and the Western Isles (1266).', '胜于拉格斯（1263年），得西部群岛（1266年）。'),
       g('B', 'Gothic cathedrals of Glasgow and Elgin.', '格拉斯哥与埃尔金之哥特式大教堂。'), TC,
       g('B', 'Stable royal government; border fixed by the Treaty of York (1237).', '王政稳定；约克条约定边界（1237年）。'), SC),
    CC(g('C', 'War with England from 1296; Berwick sacked.', '1296年起与英格兰交战；贝里克遭洗劫。'),
       g('C', 'Won Stirling Bridge (1297), lost Falkirk (1298); overrun.', '胜于斯特灵桥（1297年），败于福尔柯克（1298年）；国土被占。'), CCU, TC,
       g('D', 'Interregnum, a king chosen and deposed by Edward I, Guardians.', '空位，国王由爱德华一世择立又废黜，护国者执政。'),
       g('C', 'War and English occupation in the south.', '南部战乱与英格兰占领。')),
    CC(g('C', 'War damage and the Black Death; ransom of David II.', '战争破坏与黑死病；大卫二世之赎金。'),
       g('B', 'Bannockburn (1314) and the recovery of the kingdom.', '班诺克本之役（1314年）与王国光复。'),
       g('B', 'The Declaration of Arbroath (1320); Barbour\'s Brus begun.', '《阿布罗斯宣言》（1320年）；巴伯之《布鲁斯》始作。'), TC,
       g('C', 'Royal minority, exile and captivity; Edward Balliol\'s rival kingship.', '王幼、流亡与被俘；爱德华·巴利奥尔之对立王权。'),
       g('C', 'The Black Death (1349–1350) and war in the Lowlands.', '黑死病（1349—1350年）与低地战乱。')),
    CC(g('C', 'Modest trade in wool, hides and fish.', '羊毛、皮革与鱼之有限贸易。'), g('C', 'Border wars; James II killed at Roxburgh (1460).', '边境战争；詹姆斯二世殒命罗克斯堡（1460年）。'),
       g('B', 'Universities of St Andrews (1413) and Glasgow (1451); the makars.', '圣安德鲁斯（1413年）与格拉斯哥（1451年）大学；宫廷诗人。'), TC,
       g('C', 'Long minorities, a captive king and the Douglas wars.', '长期幼主、被囚之君与道格拉斯之战。'), SC),
    CC(g('C', 'Trade with France and the Low Countries; debased coinage.', '与法国及低地国家贸易；货币贬值。'), g('C', 'Defeated at Flodden (1513) and Solway Moss (1542).', '败于弗洛登（1513年）与索尔韦沼泽（1542年）。'),
       g('B', 'Renaissance court, Aberdeen university (1495) and the first press (1508).', '文艺复兴宫廷，阿伯丁大学（1495年）与首家印刷所（1508年）。'), TC,
       g('C', 'Royal minorities and regencies; the Isles forfeited (1493).', '王幼与摄政；没收群岛（1493年）。'), SC),
    CC(g('C', 'Small trading economy; church lands secularised.', '小规模贸易经济；教会土地世俗化。'), g('C', 'Civil war of the Marian party (1568–1573).', '玛丽派内战（1568—1573年）。'),
       g('B', 'The Reformation; Knox, Buchanan and the Geneva Bible.', '宗教改革；诺克斯、布坎南与日内瓦圣经。'), TC,
       g('C', 'Deposed queen, assassinated regents, then James VI\'s government.', '女王被废，摄政遇刺，后为詹姆斯六世亲政。'),
       g('C', 'Kirk sessions began poor relief and parish schooling.', '堂会始行济贫与堂区教育。')),
    CC(g('C', 'Coal and salt exports; harvest failures.', '煤与盐出口；歉收。'), g('B', 'The Covenanter army occupied Newcastle (1640) and fought in England and Ireland.', '盟约派军占纽卡斯尔（1640年），征战英格兰与爱尔兰。'),
       g('B', 'Learned Protestant culture; the universities.', '新教学术文化；诸大学。'), TC,
       g('C', 'Absentee king; Covenanter revolution (1638).', '远在之君；盟约派革命（1638年）。'), SC),
    CC(g('C', 'Recovery after occupation; Navigation Acts closed English trade.', '占领后恢复；航海法阻其英格兰贸易。'), g('C', 'Covenanter risings put down.', '平定盟约派起事。'),
       g('B', 'Royal College of Physicians (1681), Advocates Library (1682).', '皇家内科医师学会（1681年），律师图书馆（1682年）。'), TC,
       g('C', 'Government by the Privy Council and persecution.', '枢密院执政与宗教迫害。'), SC),
    CC(g('D', 'Famine of the 1690s and the Darien collapse.', '1690年代饥荒与达里恩计划之失败。'), g('C', 'Killiecrankie and the Jacobite rising (1689).', '基利克兰基之役与詹姆斯党起事（1689年）。'),
       g('B', 'Learned culture before the Enlightenment; Bank of Scotland (1695).', '启蒙前之学术文化；苏格兰银行（1695年）。'), TC,
       g('B', 'Parliament active under the Claim of Right.', '依《权利主张》议会活跃。'),
       g('D', 'The famine of the 1690s killed perhaps a tenth of the people.', '1690年代饥荒或致约十分之一人口死亡。'))]
RT[DAL] = [
    CC(EC, g('B', 'Áedán\'s wars in Britain and Ireland; fleets of the Senchus.', '艾丹征战不列颠与爱尔兰；《苏格兰人之史》所载舰队。'),
       g('B', 'Columba\'s Iona (563), a leading monastery of the Gaelic world.', '科伦巴之爱奥那（563年），盖尔世界之重要修院。'), TC, GC, SC),
    CC(EC, g('C', 'Defeated at Mag Rath (637) and Strathcarron (642).', '败于马格拉斯（637年）与斯特拉斯卡伦（642年）。'),
       g('A', 'Iona under Adomnán: the Life of Columba and the Law of the Innocents (697).', '阿多姆南治下之爱奥那：《科伦巴传》与《无辜者之法》（697年）。'), TC, GC, SC),
    CC(EC, g('C', 'Conquered by Óengus (741); Norse raids from 795.', '为恩古斯所征服（741年）；795年起北欧人劫掠。'),
       g('B', 'Iona\'s scriptorium; the Book of Kells probably begun there.', '爱奥那之缮写室；《凯尔经》或始作于此。'), TC, GC, SC)]
RT[STR] = [
    CC(EC, g('C', 'Wars with Dál Riata, the Angles and the Picts.', '与达尔里阿达、盎格鲁人与皮克特人作战。'), CCU, TC, GC, SC),
    CC(EC, g('C', 'Killed Domnall Brecc (642); besieged by Picts and Northumbrians (756).', '杀多姆纳尔·布雷克（642年）；遭皮克特与诺森布里亚合围（756年）。'), CCU, TC, GC, SC),
    CC(EC, g('C', 'Dumbarton sacked (870); expansion into Cumbria; defeat at Brunanburh.', '敦巴顿陷落（870年）；扩入坎布里亚；败于布鲁南堡。'),
       g('C', 'The Govan stones, a sculpture school of its own.', '戈万石刻，自成一派之雕刻。'), TC, GC, SC)]
RT[ISL] = [
    CC(g('C', 'Sea trade between Dublin and the Isles.', '都柏林与群岛间之海上贸易。'), g('B', 'Won Mann and Dublin with his fleet.', '以其舰队取马恩与都柏林。'), CCU, TC,
       g('C', 'A conqueror\'s kingship; ended by Norway (1098).', '征服者之王权；为挪威所终结（1098年）。'), SC),
    CC(g('C', 'Sea trade; tribute in kind.', '海上贸易；实物贡赋。'), g('B', 'Galley fleets; Somerled\'s sea victory (1156).', '桨帆船队；萨默莱德之海战胜利（1156年）。'),
       g('C', 'Rushen Abbey (1134) and the diocese of Sodor and Man.', '鲁申修道院（1134年）与索多与马恩教区。'), TC,
       g('C', 'Regency imposed from Munster; Somerled seized the kingdom.', '芒斯特强加之摄政；萨默莱德夺国。'), SC),
    CC(g('C', 'Mann\'s farming and fishing.', '马恩之农业与渔业。'), g('C', 'Wars of Ragnvald and Olaf; dependent on Norway.', '拉格纳尔德与奥拉夫之战；依赖挪威。'),
       g('B', 'The Chronicle of Mann written at Rushen.', '鲁申所撰《马恩编年史》。'), TC,
       g('C', 'Tynwald; kings deposed or confirmed by Norway.', '廷瓦尔德；国王由挪威废立或确认。'), SC)]
RT[DUB] = [
    CC(g('C', 'Raiding and slave trade from the longphort.', '自长船营地劫掠与贩奴。'), g('B', 'Sacked Dumbarton (870); dominion over the Norse of Ireland.', '攻破敦巴顿（870年）；统辖爱尔兰北欧人。'),
       g('D', 'No literary or monumental culture of its own recorded.', '未见自身之文学或纪念性文化记载。'), TC, GC, SC),
    CC(g('B', 'Dublin a leading port of the Irish Sea; silver economy.', '都柏林为爱尔兰海重要港口；白银经济。'), g('B', 'Held York at times; killed Niall Glúndub (919).', '时据约克；杀尼尔·格伦杜布（919年）。'),
       g('C', 'Norse-Gaelic urban culture; Christian from 943.', '诺斯-盖尔城市文化；943年起奉基督教。'), TC, GC, SC),
    CC(g('B', 'Dublin a leading port of the Irish Sea; silver economy.', '都柏林为爱尔兰海重要港口；白银经济。'), g('B', 'Dominant in north Leinster until Tara (980).', '称雄北伦斯特至塔拉之役（980年）。'),
       g('C', 'Norse-Gaelic urban culture; poets at Amlaíb Cuarán\'s court.', '诺斯-盖尔城市文化；阿姆莱布·夸兰宫廷之诗人。'), TC, g('C', 'One long reign, ended by defeat.', '一王久任，以战败告终。'), SC)]
RT[ULA] = [
    CC(EC, g('B', 'Báetán and Fiachnae campaigned in Britain and against the Uí Néill.', '拜坦与菲亚赫奈征战不列颠并攻乌伊尼尔。'),
       g('B', 'Bangor (558), a leading monastic school; missions of Columbanus.', '班戈（558年），重要修院学校；科伦巴努斯之传教。'), TC, GC, SC),
    CC(EC, g('C', 'Defeated at Mag Rath (637) and Faughart (735).', '败于马格拉斯（637年）与福哈特（735年）。'),
       g('B', 'The Antiphonary of Bangor (c. 690).', '《班戈交替圣歌集》（约690年）。'), TC, GC, SC),
    CC(EC, g('C', 'Lost Conaille to the Uí Néill; fought the Norse.', '失科奈尔于乌伊尼尔；抗北欧人。'), CCU, TC, GC, SC),
    CC(EC, g('C', 'Defeated at Cráeb Tulcha; subject to the Meic Lochlainn at times.', '败于克雷布图尔哈；时受麦克洛赫兰支配。'), CCU, TC,
       g('C', 'Kings set up by Ailech; rival kings.', '国王由艾莱赫扶立；对立诸王。'), SC)]
RT[AIL] = [
    CC(EC, g('B', 'Won Faughart (735) and pressed the Ulaid and Airgíalla.', '胜于福哈特（735年），进逼乌拉德与艾尔吉阿拉。'), CCU, TC,
       g('C', 'Over-kingship of the North shared with the Cenél Conaill until 789.', '至789年与科奈尔支共享北方霸权。'), SC),
    CC(EC, g('B', 'Kings of Tara and leaders against the Norse.', '塔拉之王与抗击北欧人之领袖。'),
       g('B', 'Patrons of Armagh, the primatial church.', '首席教会阿马之庇护者。'), TC,
       g('B', 'Kings of Tara in alternation; a stable over-kingdom.', '轮任塔拉王；稳定之霸王国。'), SC),
    CC(EC, g('C', 'Defeated at Cráeb Tulcha (1004); wars with Brian Bórama.', '败于克雷布图尔哈（1004年）；与布里安·博鲁之战。'), CCU, TC, GC, SC),
    CC(EC, g('B', 'Domnall and Muirchertach campaigned across Ireland as high-kings.', '多姆纳尔与穆尔赫塔赫以至高王身份征战全岛。'),
       g('B', 'Derry\'s monastic revival and church reform.', '德里修院复兴与教会改革。'), TC,
       g('B', 'High-kingship with opposition; overlordship of the north.', '有对手之至高王位；北方宗主权。'), SC),
    CC(EC, g('C', 'Feuds of the Meic Lochlainn and Ó Néill; defeat at Down (1260).', '麦克洛赫兰与奥尼尔之纷争；败于唐（1260年）。'), CCU, TC, GC, SC),
    CC(EC, g('C', 'Wars with the earldom of Ulster; the Bruce invasion.', '与阿尔斯特伯爵领之战；布鲁斯入侵。'), CCU, TC, GC, SC),
    CC(EC, g('B', 'Overran the earldom\'s lands; dominant in Ulster.', '席卷伯爵领之地；称雄阿尔斯特。'),
       g('C', 'Bardic schools and the learned families.', '诗人学校与学术世家。'), TC, GC, SC),
    CC(EC, g('B', 'Hugh O\'Neill\'s trained army won Clontibret and the Yellow Ford (1598).', '休·奥尼尔之训练军队胜于克朗蒂布雷特与黄浅滩（1598年）。'),
       g('C', 'Bardic culture; Counter-Reformation links with Spain.', '诗人文化；与西班牙之反宗教改革联系。'), TC,
       g('C', 'Succession wars and English intervention.', '继承之战与英格兰干预。'), SC)]
RT[TCO] = [
    CC(EC, g('C', 'Defeated at Ballyshannon (1247); local wars.', '败于巴利香农（1247年）；地方战争。'), CCU, TC, GC, SC),
    CC(EC, g('B', 'Tribute from Lower Connacht and Fermanagh; victory of 1485.', '收下康诺特与弗马纳之贡；1485年之胜。'),
       g('C', 'Bardic patronage; Donegal friary (1474).', '赞助诗人；多尼戈尔修道院（1474年）。'), TC, GC, SC),
    CC(EC, g('B', 'Won Farsetmore (1567); Red Hugh\'s campaigns in Connacht.', '胜于法塞特莫尔（1567年）；红休征战康诺特。'),
       g('B', 'Manus O\'Donnell\'s Life of Colum Cille (1532).', '马努斯·奥唐奈之《科伦·基勒传》（1532年）。'), TC, GC, SC)]
RT[LOI] = [
    CC(EC, g('B', 'Galley fleets; fought the regent Albany at Harlaw (1411).', '桨帆船队；与摄政奥尔巴尼战于哈洛（1411年）。'),
       g('B', 'Gaelic learned orders: the MacMhuirich poets and Beaton physicians.', '盖尔学术世家：麦克维里希诗人与比顿医家。'), TC,
       g('C', 'Council of the Isles; lordship held of the crown.', '群岛议事会；自王冠受封之领主权。'), SC),
    CC(EC, g('B', 'Inverlochy (1431); fleets of the Isles.', '因弗洛基之役（1431年）；群岛舰队。'),
       g('B', 'Gaelic charters and West Highland sculpture.', '盖尔语特许状与西高地雕刻。'), TC,
       g('C', 'Feuds within Clann Domhnaill; forfeited (1493).', '唐纳德支内部纷争；被没收（1493年）。'), SC)]
RSRC = {SCO: W + ';' + TSC + ';' + BRSC, DAL: W + ';' + TSC, STR: W, ISL: W, DUB: W, ULA: W + ';' + CELT_AU, AIL: W + ';' + CELT_AU, TCO: W + ';' + CELT_AC, LOI: W}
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

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('adds:', ULA, AIL, TCO, LOI)
print('phases:', PH)
print('records:', XR, 'administrations:', AD, 'union:', UN)
