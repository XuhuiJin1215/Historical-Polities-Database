"""S222 — S3-G07-B5: the Golden Horde and its successors, 1260–1777 (East Europe, fifth batch).
Legacy polities checked, re-phased and sourced: the Golden Horde (P00573), the Khanate of Kazan (P00716), the Crimean Khanate (P00718), the Khanate of
Astrakhan (P00734), the Nogai Horde (P00744), the Kalmyk Khanate (P00827).
Add (S217 screening): the Principality of Theodoro (C055).
Tests: the Lesser Nogai Horde (C075, D6). Names: the Blue Horde (C046) and Mamai's horde (C056) are parts of P00573.
Recorded: the Lesser Nogai Horde and the western Nogai hordes (i5_v3).
PROPOSED 2026-11-19 (S222). Report notes/sessions/2026-11-19-S222-G07-B5.md. Template: changes/S221_G07_B4.py.
East Europe Rules R1–R6 a (standards v1.52); none decides this batch. Standards I5 (v1.21): an overlord's choice among members of the ruling house is
investiture (Crimea); an outsider or an appointed office fails V1 (Kalmyk 1724).

W11 (revised S199): this script carries the a outcomes only; a chosen b or c is written and tested at application.
Decisions (see the report):
  D1 Astrakhan's start: 'a' 1502 (Hajji Tarkhan a seat and appanage of the Great Horde until the Crimean destruction of the Horde; Nominal start: 1466)
     | 'b' 1466 (Mahmud's and Qasim I's khanate, as the enwiki list).
  D2 Kazan 1532–1535: 'a' a dependency gap (Vasily III gave the Kazan nobles Jan Ali of Kasimov, who recognised Russian suzerainty, as in 1518–1521)
     | 'b' no gap (the Kazan nobility asked for him and ruled through Bulat Shirin; Jan Ali's row kept).
  D3 Crimea's end: 'a' 1777 (Russian troops installed Şahin Giray against the elected Devlet IV and kept him against revolts: I2 T2; Nominal end: 1783)
     | 'b' 1771 (the Russian occupation and the election of Sahib II under Russian pressure) | 'c' 1783 (the annexation).
  D4 Nogai Horde's end: 'a' 1634 (the Kalmyk defeat; Kanay the last biy) | 'b' 1619 (Ishterek's death; the Horde fell apart).
  D5 Theodoro's start: 'a' c. 1403 (Alexios I; Nominal start: c. 1362, the Khuitani inscription) | 'b' c. 1362 (with the 14th-century lords of Mangup).
  D6 Lesser Nogai Horde (C075): 'a' i5_v3 (the Kazyev ulus and the western hordes under Crimean and Ottoman suzerainty, with no succession or wars of
     their own apart from the khan's) | 'b' a polity 1557–1577 (Kazy Mirza's own ulus).

Run from the repo root:  python changes/S222_G07_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S222')
DATE = '2026-11-19'
W = 'enwiki'
R_ = 'ruwiki'
WR = 'enwiki;ruwiki'
RW = 'ruwiki;enwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
GH, KAZ, CRI, AST, NOG, KAL = 'P00573', 'P00716', 'P00718', 'P00734', 'P00744', 'P00827'
LEG = [GH, KAZ, CRI, AST, NOG, KAL]
MON, LIT, MOS, OTT, TIM, WHI, UZB, SIB, KZK, POL, PLC, GEN, TRE, MOL, DZU, CHE = (
    'P00561', 'P00584', 'P00600', 'P00621', 'P00666', 'P01789', 'P00706', 'P00736', 'P00733', 'P00430', 'P00804', 'P00502', 'P00560', 'P00646',
    'P00828', 'P00463')
TAG = ('S3-G07-B5 (S222): ', 'S3-G07-B5（S222）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

(HF_GH, HF_KAZ, HF_CRI, HF_AST, IRA_GH, EORH_AST, QAL_AST, ENC_KAZ, RUS_KAZ, PPU_CRI, TRE_KAN, KIO_NOG, KIG_AYU, GER_THE, RUE_MAN,
 GSE_MAN) = ('historyfiles_golden_horde', 'historyfiles_kazan', 'historyfiles_crimea', 'historyfiles_astrakhan', 'iranica_golden_horde',
             'eorh_astrakhan_khanate', 'qalam_astrakhan', 'encyclopedia_com_kazan', 'rusmania_kazan', 'ppu_crimea_annexation',
             'trepavlov_kanay_2022', 'kio_nogai_kanay_2022', 'kigiran_ayuka_khan_title', 'gertsen_theodoro', 'ruev_mangup_1475', 'gse_mangup')
for args in [
        (HF_GH, 'The History Files, "Far East Kingdoms: Golden Horde" (king list; read at historyfiles.co.uk)', 'https://www.historyfiles.co.uk/KingListsFarEast/AsiaMongolsGoldenHorde.htm', DATE,
         'Read through the web fetch tool: the khans from Toqtamish (1380–1395), Temur Qutlugh (1395–1399, with Edigu as vizier 1395–1419), Shadi Beg (1399–1407), Pulad '
         '(1407–1410), Temur (1410–1411), Jalal ad-Din (1411–1412), Karim Berdi (1412–1414), Kebek (1414), Chokra (1414–1417), Jabbar Berdi (1417–1419), the rivals of '
         '1419–1422 (Ulugh Muhammad, Dawlat Berdi, Dervish, Qadir Berdi, Hajji Muhammad), Baraq (1422–1427), Sayyid Ahmad I (c. 1433–1435), Kuchuk Muhammad '
         '(c. 1435–1459), Mahmud (1459–1465) and Ahmad (c. 1465–1466 on the page); no list before 1380 or after Ahmad.'),
        (HF_KAZ, 'The History Files, "Far East Kingdoms: Khans of Kazan" (king list; read at historyfiles.co.uk)', 'https://www.historyfiles.co.uk/KingListsFarEast/AsiaMongolsKazan.htm', DATE,
         'Read through the web fetch tool: Ulugh Muhammad 1437–1445, Mahmud 1445–1462, Khalil 1462–1467, Ibrahim 1467–1479, Ilham 1479–1484 and 1485–1487, Muhammad '
         'Amin 1484–1485, 1487–1495 and 1502–1518, Mamuq 1495–1496, Abd al-Latif 1496–1502, Shah Ali 1519–1521, Safa Giray 1524–1531 and 1533–1546, Jan Ali 1531–1533 '
         '(khan of Kasimov), Safa Giray 1546, Ötemish 1549–1551, Shah Ali 1551–1552, Yadigar Muhammad 1552.'),
        (HF_CRI, 'The History Files, "European Kingdoms: Crimean Khanate" (king list; read at historyfiles.co.uk)', 'https://www.historyfiles.co.uk/KingListsEurope/EasternCrimeanKhanate.htm', DATE,
         'Read through the web fetch tool: the khans from Hajji Giray I (1449–1456, 1456–1466) and Haydar (1456) to Dawlat Giray IV (1775–1777), Shahin Giray (1777–1782, '
         '1783–1787) and Bahadur II (1782–1783), with Nur Dawlat 1466–1467, 1474–1475 and 1476–1478, Mengli Giray 1467–1474, 1475–1476 and 1478–1514, Muhammad Giray I '
         '1515–1522, Maqsud 1771–1772 and Sahib II 1772–1775.'),
        (HF_AST, 'The History Files, "Far East Kingdoms: Khans of Astrakhan" (king list; read at historyfiles.co.uk)', 'https://www.historyfiles.co.uk/KingListsFarEast/AsiaMongolsAstrakhan.htm', DATE,
         'Read through the web fetch tool: Mahmud 1465–1466, Qasim I 1466–1490, Abd al-Karim 1490–1504, Qasim II 1504–1532, Aq Kubek 1532–1534 and 1541–1544, Abd '
         'al-Rahman 1534–1538, Shaykh Haydar 1538–1541, Yamghurchi 1544–1554, Dervish Ali 1554–1557; the page notes that the khanate "may not have been independent at all '
         'until the 1502 fall of the Great Horde".'),
        (IRA_GH, 'P. Jackson, "Golden Horde", Encyclopaedia Iranica (15 December 2001; read through the web fetch tool)', 'https://www.iranicaonline.org/?p=2785', DATE,
         'The khanate of the descendants of Jochi: Berke 1257–1267, Özbeg 1312–1341, Janibeg 1342–1358; Berdibeg murdered in 1359, after which the Horde slid into a long '
         'civil war of rival khans; Toqtamish, aided by Timur, united the Golden and White Hordes about 1378; the Horde broke up into smaller states in the 15th century.'),
        (EORH_AST, 'Encyclopedia of Russian History, "Astrakhan, Khanate of" (encyclopedia.com; read through a search extract)', 'https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/astrakhan-khanate', DATE,
         'Search extract: traditionally the khanate is dated to the mid-1400s (certainly by 1466); a recent study argues that it was formed only after 1502: from the 1450s '
         'to the 1470s Astrakhan was one of the centres of the Great Horde and, not earlier than the 1480s, its capital, until the Horde\'s collapse at the hands of the '
         'Crimean Khanate in 1502, after which it remained the Horde\'s political heir as the Astrakhan Khanate.'),
        (QAL_AST, 'qalam.global, "The story of a forgotten kingdom" (on the Khanate of Astrakhan; read through a search extract)', 'https://qalam.global/en/articles/the-story-of-a-forgotten-kingdom-en/amp', DATE,
         'Search extract: Hajji Tarkhan most likely appeared in the 1450s–1470s as part of the Great Horde\'s yurt, and only from 1502, with the defeat of the Great Horde '
         'by Meñli I Giray, can one speak of an independent state.'),
        (ENC_KAZ, 'encyclopedia.com, "Kazan" (historical entry; read through a search extract)', 'https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/kazan', DATE,
         'Search extract: Ulu Muhammed, ousted from the Qipchaq Khanate in 1437, defeated the last ruler of the principality of Kazan to establish a khanate by 1445.'),
        (RUS_KAZ, 'Rusmania, "History of Kazan" (read through a search extract)', 'https://rusmania.com/volga/republic-of-tatarstan/kazan/history', DATE,
         'Search extract: Kazan was conquered in 1437 or 1438 by Ulugh Muhammad; after Muhammad Amin\'s death the 11-year-old Shah Ali of Kasimov, completely controlled by '
         'Moscow, was deposed by the nobles in 1521; Jan Ali arrived in 1530/1531 and ruled the khanate under the domination of his Moscow protectors.'),
        (PPU_CRI, 'Verkhovna Rada of Ukraine with the Ukrainian Institute of National Memory, material on the annexation of the Crimean Khanate (ppu.gov.ua; read through search extracts)', 'https://ppu.gov.ua/en/?p=60009', DATE,
         'Search extracts: in July 1771 Dolgorukov\'s army entered the Crimea and enthroned Sahib Giray, with his brother Şahin as kalga, and Russian troops occupied the '
         'Crimea; despite the obligation to withdraw, the troops present since 1771 stayed; Şahin Giray, a Russian protégé, ruled with Russian troops suppressing the '
         'uprisings against him, the last in 1782; Catherine II\'s manifesto of 19 April 1783 liquidated the khanate.'),
        (TRE_KAN, 'S. Z. Akhmadullin and V. V. Trepavlov, "The end of Nogay statehood. Biy Kanay\'s prison messages", Novoe Proshloe / The New Past 2022 no. 1, pp. 246–258 (read through a search extract)',
         'https://newpast.sfedu.ru/en/archive/history-of-kazan-1-2022/the-end-of-nogay-statehood-biy-kanay-s-prison-messages/', DATE,
         'Search extract: two messages of 1637 of Kanay, biy (ruler) of the Great Nogai Horde, written in prison at Astrakhan, published as documents of the end of Nogai statehood.'),
        (KIO_NOG, 'Article on a Crimean khan\'s message to the Nogais, Krymskoe istoricheskoe obozrenie (September 2022; doaj.org; read through a search extract)', 'https://doaj.org/article/b4c385693b7b4f6faa27fa35759c7c08', DATE,
         'Search extract: strife among the Nogai nobles, Kalmyk attacks on the former Nogai pastures beyond the Volga and oppression by the Russian governors of Astrakhan '
         'drove the Nogais to move away; the khan wrote to the mirzas, not to the nominal ruler of the Horde, biy Kanay, who had lost his remaining authority in the 1630s.'),
        (KIG_AYU, 'Article on Kalmyk–Tibetan relations at the turn of the 17th and 18th centuries, Oriental Studies (kigiran.elpub.ru; read through a search extract)', 'https://kigiran.elpub.ru/jour/article/download/148/149', DATE,
         'Search extract: the title of khan with its signet was granted to the Kalmyk ruler Ayuka (Ayushi) by the Tibetan Buddhist clergy acting for the 6th Dalai Lama.'),
        (GER_THE, 'A. G. Gertsen, "Theodoro Principality: from Alpha to Omega" (Crimean collection, armk.info; read through a search extract)', 'https://www.armk.info/assets/images/gallery/3574/sovremennye-problemy-izucheniya-istorii-knyazhestva-feodoro-polemicheskie-zametki.pdf', DATE,
         'Search extract (English summary): after a half-year siege the Ottomans seized Mangup, the capital of Theodoro, in December 1475, and the principality ceased to exist.'),
        (RUE_MAN, 'V. L. Ruev, "Results of the archaeological study of the Ottoman siege of Mangup in 1475", Izvestiya of Irkutsk State University, series Geoarchaeology 26 (2018), pp. 99–107 (read through a search extract)',
         'https://izvestiageoarh.isu.ru/en/article/file?id=221', DATE,
         'Search extract: fifty years of excavation at Mangup under A. G. Gertsen gave material evidence of the siege and storming of the capital of the principality of '
         'Theodoro by the Ottoman Turks in 1475.'),
        (GSE_MAN, 'Great Soviet Encyclopedia, "Мангуп" and "Феодоро" (booksite.ru; read through search extracts)', 'https://booksite.ru/FullText/1/001/008/073/355.htm', DATE,
         'Search extracts: Mangup, the early medieval Doros, was in the 12th–15th centuries Theodoro, the centre of the principality of that name; in 1475 Theodoro was '
         'sacked by the Turks and made a Turkish kadılık.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(),
               note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API, 2026-11-19)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.mangup', 'Mangup (Theodoro)', '曼古普（狄奥多罗）', 'Mangup, Crimea', '克里米亚曼古普', 'UKR', '44.594', '33.808', 'Q988400',
         'Doros, the fortress-city of Theodoro, capital of the principality (Crimea: Ukraine, occupied by Russia)', '多罗斯，狄奥多罗之要塞城市，公国之都（克里米亚：乌克兰领土，为俄罗斯占领）'),
        ('place.chufut_kale', 'Qırq Yer', '克尔克耶尔', 'Chufut-Kale, Crimea', '克里米亚丘福特卡莱', 'UKR', '44.741', '33.924', 'Q1017178',
         'Qırq Yer (Chufut-Kale) and Salaçıq below it, the seat of the first Crimean khans before Bakhchysarai', '克尔克耶尔（丘福特卡莱）及其下之萨拉奇克，巴赫奇萨赖之前早期克里米亚诸汗之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W,
               note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid, why in (('place.kazan', '55.796', '49.109', 'Q900', 'coordinates and QID from the English Wikipedia API (S222)'),
                                 ('place.bakhchysarai', '44.753', '33.861', 'Q158604', 'coordinates and QID from the English Wikipedia API (S222)'),
                                 ('place.saray_juk', '47.5', '51.733', 'Q2996387', 'coordinates and QID from the English Wikipedia API (S222)'),
                                 ('place.xacitarxan', '46.35', '48.035', 'Q3927', 'the modern city\'s coordinates and QID from the English Wikipedia API; the khanate\'s town lay about 12 km to the north (S222)'),
                                 ('place.sarai', '48.55', '45.67', 'Q477152', 'hand point near Tsarev for New Sarai (the enwiki API gives no coordinates); QID of the enwiki article "Sarai (city)" (S222)')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason=why)
d.set_term('places', 'place.sarai', note_en='Sarai Batu (Old Sarai, at Selitrennoye) and Sarai al-Jadid (New Sarai, near Tsarev, from the 1330s), the capitals of the Golden Horde',
           note_zh='拔都萨莱（旧萨莱，在谢利特连诺耶）与新萨莱（察列夫附近，1330年代起），金帐汗国之都', source=W, reason='note (S222)')
d.add_term('languages', id='lang.cuman', en='Cuman (Kipchak)', zh='库曼语（钦察语）', parent='lang.turkic', level='language', iso639_3='qwm', glottocode='cuma1241',
           wikidata='Q36789', note_en='The Kipchak Turkic language of the Pontic steppe (the Codex Cumanicus), the spoken and later chancery language of the Golden Horde',
           note_zh='黑海草原之钦察突厥语（《库曼语汇编》），金帐汗国之通用语及后期文书语言', source=W)

# ------------------------------------------------------------------ 1. add: the Principality of Theodoro (C055; D5 a)
TH_EN = ('S217 C055. The Orthodox principality of Mangup (Doros, Theodoro) in south-western Crimea and, from the 1420s, the coast from Kalamita to Alushta, whose lords styled '
         'themselves "Lord of the City of Theodoro and the Maritime Region" (αὐθέντης πόλεως Θεοδωροῦς καὶ παραθαλασσίας). Starts c. 1403 with Alexios I, of a new house whose origin is '
         'unknown (the Gabras descent is a hypothesis that modern historians reject), after Timur\'s army had sacked Mangup (1395): he rebuilt the city and its palace '
         '(inscriptions of 1425–1427), married his daughter to David of Trebizond (1426), allied with Venice and fought Genoese Caffa for the coast (1423, 1433–1441) '
         '(enwiki; ruwiki; D5 a). Nominal start: c. 1362 (the building inscription of Khuitani on the walls of Mangup, which first names Theodoro; the "Demetrios" of Blue '
         'Waters and the dominus de lo Teodoro of 1381 are known only as lords under the Horde, whose Crimean administration held Mangup to 1395, and some historians '
         '(Myts) deny a state there before the 15th century). It paid tribute to the Horde and then to the Crimean khans (I5: tribute alone does not end a polity), made its own '
         'treaties with Caffa and married into the houses of Trebizond and Moldavia (Maria of Mangup and Stephen the Great, 1472). Ends in 1475: after taking Caffa (6 June) '
         'Gedik Ahmed Pasha besieged Mangup, which surrendered in December after six months; Prince Alexander was taken to Constantinople and executed, and the land became an '
         'Ottoman kadılık (enwiki; Gertsen; Ruev; Great Soviet Encyclopedia). '
         + T_A[0] + '1423 (Genoese documents of Caffa on Alexios\' war; his inscriptions of 1425–1427).')
TH_ZH = ('S217 C055。克里米亚西南部曼古普（多罗斯、狄奥多罗）之东正教公国，1420年代起兼有自卡拉米塔至阿卢什塔之沿岸，其君主自称“狄奥多罗城及沿海地区之领主”。约1403年以阿列克修斯一世为始：'
         '其家族出身不明（加布拉斯家族后裔之说为假说，今史家不取），帖木儿军攻破曼古普（1395年）后，彼重建城市及宫殿（1425—1427年铭文），嫁女于特拉布宗之大卫（1426年），与威尼斯结盟，'
         '并与热那亚之卡法争夺沿岸（1423年，1433—1441年）（英文维基；俄文维基；D5 a）。名义起始：约1362年（曼古普城墙上之胡伊塔尼建筑铭文，首见“狄奥多罗”之名；蓝水之战之“德米特里”与1381年'
         '之“狄奥多罗领主”仅知为金帐汗国治下之领主，其克里米亚行政机构据曼古普至1395年，部分史家（梅茨）否认15世纪前该地存在国家）。先后向金帐汗国与克里米亚汗纳贡（I5：纳贡本身不终止政权），'
         '自与卡法订约，并与特拉布宗及摩尔多瓦王室联姻（曼古普的玛丽亚与斯特凡大公，1472年）。1475年终：格迪克·艾哈迈德帕夏攻取卡法（6月6日）后围曼古普，围城六月，12月城降；'
         '亚历山大公被押至君士坦丁堡处死，其地成为奥斯曼之卡迪辖区（英文维基；格尔岑；鲁耶夫；《苏联大百科全书》）。' + T_A[1] + '1423年（卡法热那亚文书所载阿列克修斯之战；其1425—1427年铭文）。')
THE = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'UKR', 'name_en': 'Principality of Theodoro', 'name_zh': '狄奥多罗公国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Principality of Theodoro', 'wikidata': 'Q874954',
                           'founder_en': 'Alexios I of Theodoro', 'founder_zh': '狄奥多罗的阿列克修斯一世'},
                   spans=[SP(1403, 1475, WR + ';' + GER_THE + ';' + RUE_MAN + ';' + GSE_MAN, TH_EN, TH_ZH, cert='disputed', sp='circa', ep='exact')],
                   phases=[P(1403, 1447, 'Alexios I and the war with Caffa', '阿列克修斯一世与对卡法之战',
                             'From Alexios\' rule (c. 1403): the rebuilding of Mangup, the coast won from Genoa, the wars of 1423 and 1433–1441 and the alliance with Trebizond, until his death (1444–1447).',
                             '自阿列克修斯统治（约1403年）起：重建曼古普，自热那亚夺得沿岸，1423年与1433—1441年之战及与特拉布宗之同盟，至其卒（1444—1447年）止。'),
                           P(1447, 1475, 'Olubei, Isaac and Alexander', '奥卢贝伊、伊萨克与亚历山大',
                             'From Olubei\'s accession (c. 1447): peace with Caffa, the Moldavian marriage (1472), Isaac\'s Ottoman leaning and Alexander\'s coup, until the Ottoman conquest (1475).',
                             '自奥卢贝伊即位（约1447年）起：与卡法和好，摩尔多瓦之联姻（1472年），伊萨克之亲奥斯曼与亚历山大之政变，至奥斯曼征服（1475年）止。')],
                   ratings={}, source=WR + ';' + GER_THE, reason_en=TAG[0] + 'S217 C055 (D5 a: from c. 1403)')
ADDS = [THE]

# ------------------------------------------------------------------ 2. legacy polities: fields, spans and re-phasing
# --- Golden Horde (P00573)
d.set_polity(GH, enwiki='Golden Horde', wikidata='Q79965', present_day_codes='RUS;UKR;KAZ;UZB;TKM;MDA;BGR;ROU', founder_en='Berke', founder_zh='别儿哥', source=W)
GH_EN = ('The ulus of Jochi on the Pontic–Caspian steppe, with its capital at Sarai on the lower Volga, overlord of the Rus\' principalities through the khan\'s patent (yarlyk) '
         'and tribute. Starts in 1260, when the Toluid civil war after Möngke\'s death (1259) left Berke a sovereign khan, as the Chagatai Khanate and the Ilkhanate (S54 D9). '
         'Nominal start: 1242 (Batu\'s return from Europe and the founding of Sarai; from 1225 the ulus of Jochi within the Mongol Empire). The western wing (the Batuid "Blue '
         'Horde" of some historians) is this polity; the eastern wing ruled from Sighnaq was its province until it broke away as the White Horde in the Great Troubles '
         '(P01789, 1360–1379). Under Toqta and Öz Beg the khanate turned Muslim (1313) and was at its height; after the murder of Berdi Beg (1359) rival khans fought for '
         'Sarai while the beglerbeg Mamai ruled the west through his own khans (to 1380: Blue Waters 1362, Kulikovo 1380). Tokhtamysh of the eastern wing reunited the '
         'Horde (1378–1380) and sacked Moscow (1382) but was ruined by Timur (1391, 1395); the beglerbeg Edigu then ruled through khans of his choice (1396–1411, 1414–1419). '
         'In the civil wars after 1419 Kazan (1438) and Crimea (1441) broke away and the rump under Küchük Muhammad and his sons became the "Great Horde" (Ulug Orda), which '
         'lost Rus\' at the Ugra (1480). Ends in 1502, when the Crimean khan Meñli Giray destroyed Sheikh Ahmad\'s horde on the Sula and took Sarai (June 1502) '
         '(enwiki; ruwiki; Iranica). ' + T_A[0] + '1260s (the khans\' yarlyks and coins, the Rus\' chronicles and the Mamluk embassies).')
GH_ZH = ('黑海—里海草原上之术赤兀鲁思，都于伏尔加河下游之萨莱，以汗之敕令（札儿里黑）与贡赋为罗斯诸公国之宗主。1260年为始：蒙哥卒（1259年）后托雷系内战使别儿哥成为自主之汗，同察合台汗国与伊儿汗国'
         '（S54 D9）。名义起始：1242年（拔都自欧洲西归并建萨莱；1225年起术赤兀鲁思属蒙古帝国）。西翼（部分史家所称拔都系“蓝帐”）即本政权；东翼以昔格纳黑为治所，为其行省，至大动乱中方分立为白帐'
         '（P01789，1360—1379年）。脱脱与月即别时期汗国改宗伊斯兰教（1313年），臻于鼎盛；别儿迪别克遇刺（1359年）后诸汗争夺萨莱，而别克列别克马麦以自立之汗统治西部（至1380年：蓝水之战1362年，'
         '库利科沃之战1380年）。东翼之脱脱迷失重新统一汗国（1378—1380年），攻破莫斯科（1382年），然为帖木儿所败（1391、1395年）；此后别克列别克也迪古以自择之汗统治（1396—1411年、1414—1419年）。'
         '1419年后之内战中，喀山（1438年）与克里米亚（1441年）分立，小穆罕默德及其诸子治下之残余成为“大帐汗国”（兀鲁思大帐），于乌格拉河失罗斯（1480年）。1502年终：克里米亚汗明里·格来于苏拉河'
         '击破谢赫·阿合马之帐，取萨莱（1502年6月）（英文维基；俄文维基；《伊朗百科全书》）。' + T_A[1] + '1260年代（诸汗之敕令与钱币、罗斯编年史与马穆鲁克使节记载）。')
SPN(GH, 1, WR + ';' + IRA_GH + ';' + HF_GH, GH_EN, GH_ZH, start=1260, end=1502, start_precision='exact', end_precision='exact', certainty='probable')
rp(GH, [P(1260, 1299, 'Berke, Möngke Temür and Nogai', '别儿哥、蒙哥帖木儿与那海',
          'From sovereignty (1260): the war with Hülegü, the yarlyks for the Rus\' princes, Nogai\'s power in the west and the raids on Poland and Hungary, until Toqta\'s victory over Nogai (1299).',
          '自独立（1260年）起：与旭烈兀之战，授罗斯王公以敕令，那海称雄于西部，劫掠波兰与匈牙利，至脱脱击败那海（1299年）止。'),
        P(1299, 1341, 'Toqta and Öz Beg', '脱脱与月即别',
          'From Nogai\'s defeat (1299): the peace among the khanates (1304), Öz Beg\'s Islamisation (1313), New Sarai and the Tver rising (1327), until Öz Beg\'s death (1341).',
          '自那海败亡（1299年）起：诸汗国之和约（1304年），月即别推行伊斯兰化（1313年），新萨莱与特维尔起义（1327年），至月即别卒（1341年）止。'),
        P(1341, 1359, 'Jani Beg and the Black Death', '扎尼别克与黑死病',
          'From Tini Beg and Jani Beg (1341–1342): the siege of Caffa and the Black Death (1346), the conquest of Tabriz (1357), until the murder of Berdi Beg (1359).',
          '自廷尼别克与扎尼别克（1341—1342年）起：围卡法与黑死病（1346年），征服大不里士（1357年），至别儿迪别克遇刺（1359年）止。'),
        P(1359, 1380, 'The Great Troubles and Mamai', '大动乱与马麦',
          'From Berdi Beg\'s murder (1359): rival khans at Sarai, Mamai\'s khans in the west, the loss of Kiev at Blue Waters (1362), until Kulikovo and Tokhtamysh (1380).',
          '自别儿迪别克遇刺（1359年）起：诸汗争夺萨莱，马麦之汗据西部，蓝水之战失基辅（1362年），至库利科沃之战与脱脱迷失（1380年）止。'),
        P(1380, 1395, 'Tokhtamysh', '脱脱迷失',
          'From Tokhtamysh\'s reunion of the Horde (1380): the sack of Moscow (1382), the war with Timur, the Kondurcha (1391), until the Terek (1395).',
          '自脱脱迷失重新统一汗国（1380年）起：攻破莫斯科（1382年），与帖木儿之战，昆都尔察河之战（1391年），至捷列克河之战（1395年）止。'),
        P(1395, 1419, 'Edigu', '也迪古',
          'From Timur\'s sack of Sarai (1395): Edigu\'s khans, the victory on the Vorskla (1399), the siege of Moscow (1408) and the sons of Tokhtamysh, until Edigu\'s death (1419).',
          '自帖木儿攻破萨莱（1395年）起：也迪古所立诸汗，沃尔斯克拉河之胜（1399年），围莫斯科（1408年）与脱脱迷失诸子，至也迪古卒（1419年）止。'),
        P(1419, 1459, 'Civil wars and the secessions', '内战与诸汗国分立',
          'From Edigu\'s death (1419): Ulugh Muhammad, Baraq and Küchük Muhammad, the founding of Kazan (1438) and Crimea (1441), until Küchük Muhammad\'s death (1459).',
          '自也迪古卒（1419年）起：兀鲁黑·穆罕默德、巴剌与小穆罕默德，喀山（1438年）与克里米亚（1441年）之创立，至小穆罕默德卒（1459年）止。'),
        P(1459, 1502, 'The Great Horde', '大帐汗国',
          'From the sons of Küchük Muhammad (1459): Mahmud and Ahmad, the Crimean wars, the Great Stand on the Ugra (1480), Ahmad\'s death (1481), until the Crimean destruction of the horde (1502).',
          '自小穆罕默德诸子（1459年）起：马哈木与阿合马，对克里米亚诸战，乌格拉河对峙（1480年），阿合马卒（1481年），至克里米亚灭其帐（1502年）止。')],
   src=WR + ';' + IRA_GH)

# --- Khanate of Kazan (P00716; D2 a: dependency gap 1532–1535)
d.set_polity(KAZ, enwiki='Khanate of Kazan', wikidata='Q186537', present_day_codes='RUS', founder_en='Ulugh Muhammad', founder_zh='兀鲁黑·穆罕默德', source=W)
KA1_EN = ('The Tatar khanate on the middle Volga and the lower Kama, heir to the Bulgar ulus of the Golden Horde, ruled by Chinggisid khans with the karachi beys and the '
          'divan. Starts in 1438, when Ulugh Muhammad, driven from the Golden Horde, defeated the Muscovites at Belyov (1437) and took Kazan; some historians date the khanate '
          'from his son Mahmud\'s seizure of the city (1445) (enwiki; ruwiki; encyclopedia.com). Ulugh Muhammad captured Vasily II at Suzdal (1445). Ivan III\'s campaigns '
          '(1467–1469, 1478) and the succession quarrel of Ibrahim\'s sons, in which Moscow put Muhammad Amin on the throne for a year (1484–1485), led to the conquest of 1487. '
          'Ends in 1487: Ivan III took Kazan (9 July), deported Ilham and installed Muhammad Amin as his client; until 1521 the khanate was in effect a Muscovite protectorate '
          '(I2 T1; enwiki; History Files). ' + T_A[0] + '1438–1445 (the Russian chronicles on Ulugh Muhammad at Belyov, Kazan and Suzdal).')
KA1_ZH = ('伏尔加河中游与卡马河下游之鞑靼汗国，承金帐汗国之保加尔兀鲁思，由成吉思汗系之汗偕卡拉齐诸伯克与迪万统治。1438年为始：是年被逐出金帐汗国之兀鲁黑·穆罕默德于别廖夫击败莫斯科军（1437年）'
          '并取喀山；部分史家以其子马哈茂德夺取该城（1445年）为汗国之始（英文维基；俄文维基；encyclopedia.com）。兀鲁黑·穆罕默德于苏兹达尔俘瓦西里二世（1445年）。伊凡三世之征伐（1467—1469年、'
          '1478年）及易卜拉欣诸子之继位之争（其间莫斯科立穆罕默德·阿明为汗一年，1484—1485年）导致1487年之征服。1487年终：伊凡三世攻取喀山（7月9日），流放伊勒哈姆，立穆罕默德·阿明为附庸；'
          '至1521年汗国实为莫斯科之保护国（I2 T1；英文维基；History Files）。' + T_A[1] + '1438—1445年（罗斯编年史所载兀鲁黑·穆罕默德于别廖夫、喀山与苏兹达尔之事）。')
KA2_EN = ('After a dependency gap (1487–1505: Ivan III and Vasily III named and removed the khans — Muhammad Amin, Abd al-Latif, Muhammad Amin again — while the Kazan beys kept '
          'the administration; the Siberian Mamuq\'s coup of 1495–1496 lasted under a year), Muhammad Amin broke with Moscow (1505), massacred the Russian merchants at the '
          'Kazan fair and defeated Vasily III\'s army at Arsk (1506). Ends in 1518 at his death: Vasily III installed the twelve-year-old Shah Ali of Kasimov, of a house '
          'outside Kazan\'s, with a Muscovite governor beside him (I2 T2; I5 V1: an outsider; enwiki; ruwiki; Rusmania).')
KA2_ZH = ('经依附中断（1487—1505年：伊凡三世与瓦西里三世立废诸汗——穆罕默德·阿明、阿卜杜勒·拉蒂夫、再立穆罕默德·阿明——喀山诸伯克仍掌行政；西伯利亚之马穆克于1495—1496年之政变不足一年）后，'
          '穆罕默德·阿明与莫斯科决裂（1505年），于喀山集市屠杀俄商，并于阿尔斯克击败瓦西里三世之军（1506年）。1518年其卒而终：瓦西里三世立十二岁之卡西莫夫的沙阿·阿里为汗，其家族非喀山汗室，'
          '旁有莫斯科之督军（I2 T2；I5 V1：外来者；英文维基；俄文维基；Rusmania）。')
KA3_EN = ('After a dependency gap (1518–1521: Shah Ali, installed by Vasily III, ruled with a Muscovite governor until the nobles deposed him), the Kazan nobility invited Sahib '
          'Giray of Crimea (1521) (§3.2: a house invited by the state\'s own nobility), who joined his brother Mehmed Giray\'s raid on Moscow (1521); Safa Giray followed (1525) '
          'and resisted the Muscovite campaigns of 1524 and 1530. Ends in 1532: a faction of the nobles under Bulat Shirin and the princess Gowharshad deposed Safa Giray, and '
          'Vasily III gave them Jan Ali of Kasimov, Shah Ali\'s brother, who recognised Russian suzerainty and ruled under his Moscow protectors (D2 a: as in 1518; enwiki "List '
          'of Kazan khans"; Rusmania).')
KA3_ZH = ('经依附中断（1518—1521年：瓦西里三世所立之沙阿·阿里偕莫斯科督军统治，至贵族将其废黜）后，喀山贵族迎立克里米亚之萨希卜·格来（1521年）（§3.2：本国贵族迎立之家族），其随兄长穆罕默德·格来'
          '袭击莫斯科（1521年）；萨法·格来继之（1525年），抵御莫斯科1524年与1530年之征伐。1532年终：布拉特·希林与公主高哈尔沙德一派贵族废黜萨法·格来，瓦西里三世予以卡西莫夫的扎恩·阿里——沙阿·阿里之弟'
          '——为汗，其承认俄国之宗主权，在莫斯科庇护者控制下统治（D2 a：同1518年；英文维基“喀山汗列表”；Rusmania）。')
KA4_EN = ('After a dependency gap (1532–1535: Jan Ali, given by Vasily III, ruled under Moscow\'s suzerainty with Bulat Shirin; D2 a), the nobles deposed him (25 September 1535) '
          'and recalled Safa Giray (§3.3: the same house returns), who made war on Muscovy with Crimea and the Nogais. Shah Ali\'s later reigns, backed by Muscovite armies, '
          'lasted a month (1546) and seven months (1551–1552), under a year each (§3.3a); the regency of Söyembikä for the infant Utamesh Giray (1549–1551) ended when the '
          'nobles handed both to Moscow. Ends in 1552: after the founding of Sviyazhsk (1551) and a siege of six weeks Ivan IV took Kazan by storm (2 October 1552) and '
          'captured Yadegar Muhammad, whom the rebel nobles had invited from the Nogais (enwiki; ruwiki).')
KA4_ZH = ('经依附中断（1532—1535年：瓦西里三世所予之扎恩·阿里在莫斯科宗主权下偕布拉特·希林统治；D2 a）后，贵族将其废黜（1535年9月25日），召回萨法·格来（§3.3：同一家族复归），后者联合克里米亚'
          '与诺盖人与莫斯科交战。沙阿·阿里此后在莫斯科军队支持下之两度在位，一为一月（1546年），一为七月（1551—1552年），均不足一年（§3.3a）；苏云别克为幼主乌塔梅什·格来摄政（1549—1551年），'
          '至贵族将二人交予莫斯科而止。1552年终：斯维亚日斯克建城（1551年）后，伊凡四世经六周之围强攻取喀山（1552年10月2日），俘叛贵族自诺盖迎立之亚德加尔·穆罕默德（英文维基；俄文维基）。')
SPN(KAZ, 1, WR + ';' + ENC_KAZ + ';' + HF_KAZ, KA1_EN, KA1_ZH, start=1438, end=1487, start_precision='circa', end_precision='exact', certainty='probable')
SPN(KAZ, 2, WR + ';' + HF_KAZ + ';' + RUS_KAZ, KA2_EN, KA2_ZH, tag=False, start=1505, end=1518, start_precision='exact', end_precision='exact', certainty='probable')
SPN(KAZ, 3, WR + ';' + HF_KAZ + ';' + RUS_KAZ, KA3_EN, KA3_ZH, tag=False, start=1521, end=1552, start_precision='exact', end_precision='exact', certainty='probable')
d.add_gap(KAZ, last_year=1532, resume_year=1535, source=W + ';' + RUS_KAZ, reason_en='D2 a: Jan Ali, given by Vasily III, under Russian suzerainty',
          reason_zh='D2 a：瓦西里三世所予之扎恩·阿里，处俄国宗主权下', note_en=KA4_EN, note_zh=KA4_ZH)
d.set_span(KAZ, 3, end_precision='exact', source=W + ';' + HF_KAZ + ';' + RUS_KAZ)
d.set_span(KAZ, 4, start_precision='exact', end_precision='exact', certainty='probable', source=WR + ';' + HF_KAZ)
rp(KAZ, [P(1438, 1467, 'Ulugh Muhammad and Mahmud', '兀鲁黑·穆罕默德与马哈茂德',
           'From the taking of Kazan (1438): the siege of Moscow (1439), the capture of Vasily II at Suzdal (1445), Mahmud\'s long reign and Khalil, until Ibrahim\'s accession (1467).',
           '自取喀山（1438年）起：围莫斯科（1439年），于苏兹达尔俘瓦西里二世（1445年），马哈茂德之长期统治与哈利勒，至易卜拉欣即位（1467年）止。'),
         P(1467, 1487, 'Ibrahim and Ilham', '易卜拉欣与伊勒哈姆',
           'From Ibrahim\'s accession (1467): the Muscovite wars (1467–1469, 1478), the quarrel of his sons and Muhammad Amin\'s first reign (1484–1485), until Ivan III\'s conquest (1487).',
           '自易卜拉欣即位（1467年）起：对莫斯科诸战（1467—1469、1478年），其诸子之争与穆罕默德·阿明之首次在位（1484—1485年），至伊凡三世征服（1487年）止。'),
         P(1505, 1518, 'Muhammad Amin\'s revolt', '穆罕默德·阿明之叛',
           'From the break with Moscow (1505): the massacre of the Russian merchants, the victory at Arsk (1506), the peace of 1508, until Muhammad Amin\'s death (1518).',
           '自与莫斯科决裂（1505年）起：屠杀俄商，阿尔斯克之胜（1506年），1508年之和约，至穆罕默德·阿明卒（1518年）止。'),
         P(1521, 1532, 'Sahib and Safa Giray', '萨希卜·格来与萨法·格来',
           'From Sahib Giray\'s invitation (1521): the raid on Moscow with Crimea (1521), Safa Giray (1525) and the Muscovite campaigns of 1524 and 1530, until his deposition (1532).',
           '自迎立萨希卜·格来（1521年）起：联合克里米亚袭击莫斯科（1521年），萨法·格来（1525年）与莫斯科1524年及1530年之征伐，至其被废（1532年）止。'),
         P(1535, 1552, 'Safa Giray and the fall of Kazan', '萨法·格来与喀山之陷落',
           'From Safa Giray\'s return (1535): the wars with Muscovy, Shah Ali\'s brief reigns, Söyembikä\'s regency (1549–1551), until Ivan IV\'s conquest (1552).',
           '自萨法·格来复位（1535年）起：对莫斯科诸战，沙阿·阿里之短暂在位，苏云别克摄政（1549—1551年），至伊凡四世征服（1552年）止。')],
   src=WR + ';' + HF_KAZ)

# --- Crimean Khanate (P00718; D3 a: to 1777)
d.set_polity(CRI, enwiki='Crimean Khanate', wikidata='Q160440', present_day_codes='UKR;RUS;MDA', founder_en='Hacı I Giray', founder_zh='哈吉一世·格来', source=W)
CR_EN = ('The khanate of the Giray house in the Crimea and the steppe north of the Black Sea, ruled by the khan with the kalga, the nureddin, the four karachi beys and the '
         'divan, over the Crimean Tatars and the Nogai hordes of the steppe. Starts in 1441, when Hacı Giray, backed by Lithuania, established himself in the Crimea against the '
         'Golden Horde (enwiki; ruwiki; History Files dates his reign from 1449). From 1475 an Ottoman vassal: after the conquest of Caffa the sultans confirmed, deposed and '
         'replaced the khans, always from the Giray house, and the Porte held the southern coast directly; under I5 (v1.21) an overlord\'s choice among members of the ruling '
         'house is investiture, and the khans kept their own army, revenue and wars (the destruction of the Great Horde 1502, the burning of Moscow 1571, the Cossack wars). '
         'The interlude of Janibek, put in by the Great Horde\'s khan Ahmad (1476–1477), lasted under a year. Russia invaded in 1736–1738 and occupied the peninsula in 1771, '
         'when the beys elected Sahib II under Russian pressure and allied with Russia at Karasubazar (1772); the Treaty of Küçük Kaynarca (1774) made the khanate independent '
         'of the Porte. Ends in 1777: Russian troops brought Şahin Giray into the Crimea (January 1777), drove out the elected Devlet IV and kept Şahin on the throne against '
         'the risings of 1777–1778 and 1782 (D3 a: I2 T2, a foreign army replacing the government and holding its ruler in office; enwiki; ppu.gov.ua). Nominal end: 1783 '
         '(Catherine II\'s manifesto of 19 April annexing the khanate). ' + T_A[0] + '1441–1449 (Hacı Giray\'s coins and the Lithuanian and Genoese records).')
CR_ZH = ('格来家族统治克里米亚及黑海以北草原之汗国，汗偕卡尔加、努尔丁、四卡拉齐伯克与迪万统治克里米亚鞑靼人及草原诺盖诸帐。1441年为始：是年哈吉·格来在立陶宛支持下对抗金帐汗国而立足于克里米亚'
         '（英文维基；俄文维基；History Files作其在位始于1449年）。1475年起为奥斯曼藩属：攻取卡法后，苏丹确认、废黜并更换诸汗，皆出自格来家族，南岸由高门直辖；依I5（v1.21），宗主于统治家族成员中'
         '之择立属授职，诸汗仍保有自身之军队、财政与战争（1502年灭大帐汗国，1571年焚莫斯科，对哥萨克诸战）。大帐汗阿合马所立之贾尼别克（1476—1477年）不足一年。俄国于1736—1738年入侵，1771年占领半岛，'
         '诸伯克于俄国压力下选立萨希卜二世，并于卡拉苏巴扎尔与俄国结盟（1772年）；库楚克开纳吉和约（1774年）使汗国脱离高门独立。1777年终：俄军护送沙欣·格来入克里米亚（1777年1月），逐走所选之德夫列特四世，'
         '并镇压1777—1778年与1782年之起事以维持沙欣在位（D3 a：I2 T2，外国军队更替政府并维持其君主；英文维基；ppu.gov.ua）。名义终止：1783年（4月19日叶卡捷琳娜二世吞并汗国之诏书）。'
         + T_A[1] + '1441—1449年（哈吉·格来之钱币与立陶宛及热那亚之记载）。')
SPN(CRI, 1, WR + ';' + HF_CRI + ';' + PPU_CRI, CR_EN, CR_ZH, start=1441, end=1777, start_precision='circa', end_precision='exact', certainty='probable')
rp(CRI, [P(1441, 1475, 'Hacı Giray and the founding', '哈吉·格来与创立',
           'From Hacı Giray\'s rule (1441): the wars with the Great Horde, his alliance with Lithuania and the succession quarrels of his sons, until the Ottoman conquest of Caffa (1475).',
           '自哈吉·格来统治（1441年）起：对大帐汗国诸战，与立陶宛之同盟及其诸子之继位之争，至奥斯曼攻取卡法（1475年）止。'),
         P(1475, 1523, 'Meñli Giray and Mehmed Giray', '明里·格来与穆罕默德·格来',
           'From Ottoman suzerainty (1475): Meñli Giray\'s alliance with Moscow, the destruction of the Great Horde (1502), Mehmed Giray\'s raid on Moscow (1521), until his death at Astrakhan (1523).',
           '自奥斯曼宗主权（1475年）起：明里·格来与莫斯科结盟，灭大帐汗国（1502年），穆罕默德·格来袭击莫斯科（1521年），至其卒于阿斯特拉罕（1523年）止。'),
         P(1523, 1584, 'Sahib Giray and Devlet Giray', '萨希卜·格来与德夫列特·格来',
           'From the succession crisis (1523): Sahib Giray\'s reforms and Bakhchysarai, the burning of Moscow (1571) and Molodi (1572), until Mehmed II\'s death (1584).',
           '自继位危机（1523年）起：萨希卜·格来之改革与巴赫奇萨赖，焚莫斯科（1571年）与莫洛季之战（1572年），至穆罕默德二世卒（1584年）止。'),
         P(1584, 1648, 'Gazi Giray and Canibek Giray', '加齐·格来与贾尼别克·格来',
           'From İslâm II (1584): the Hungarian campaigns of Gazi II, the struggle of Mehmed III and Şahin with the Porte (1624–1628), Canibek Giray, until the Cossack alliance (1648).',
           '自伊斯兰二世（1584年）起：加齐二世之匈牙利诸役，穆罕默德三世与沙欣对抗高门（1624—1628年），贾尼别克·格来，至与哥萨克结盟（1648年）止。'),
         P(1648, 1699, 'The Cossack wars', '哥萨克诸战',
           'From the alliance with Khmelnytsky (1648): Zhovti Vody, Berestechko (1651), the wars with Poland and Russia, Selim I Giray\'s reigns, until the Peace of Karlowitz (1699).',
           '自与赫梅利尼茨基结盟（1648年）起：黄水之战，别列斯捷奇科之战（1651年），与波兰及俄国诸战，塞利姆一世·格来之数度在位，至卡尔洛维茨和约（1699年）止。'),
         P(1699, 1774, 'Under Russian pressure', '俄国压力之下',
           'From Karlowitz (1699): the Pruth (1711), the Russian invasions of 1736–1738, the Russian conquest of the Crimea (1771) and the Karasubazar treaty, until Küçük Kaynarca (1774).',
           '自卡尔洛维茨（1699年）起：普鲁特河之战（1711年），俄国1736—1738年之入侵，俄国征服克里米亚（1771年）与卡拉苏巴扎尔条约，至库楚克开纳吉和约（1774年）止。'),
         P(1774, 1777, 'Independence', '独立',
           'From Küçük Kaynarca (1774): the independent khanate under Sahib II and the elected Devlet IV, until Russian troops installed Şahin Giray (1777).',
           '自库楚克开纳吉和约（1774年）起：萨希卜二世与所选之德夫列特四世治下之独立汗国，至俄军扶立沙欣·格来（1777年）止。')],
   src=WR + ';' + HF_CRI)

# --- Khanate of Astrakhan (P00734; D1 a: from 1502)
d.set_polity(AST, enwiki='Astrakhan Khanate', wikidata='Q210163', present_day_codes='RUS', founder_en='Abdal-Karim Khan', founder_zh='阿卜杜勒-卡里姆汗', source=W)
AS_EN = ('The Tatar khanate of Hajji Tarkhan (Xacitarxan) on the Volga delta, the smallest of the Golden Horde\'s successors, of the Tuqa-Timurid house of the Great Horde\'s khans. '
         'Starts in 1502, when the Crimean destruction of the Great Horde left Abd al-Karim at Hajji Tarkhan as its heir (D1 a). Nominal start: 1466 (Mahmud, the Great Horde\'s '
         'former khan, wrote to the sultan claiming the land as his patrimony; from the 1450s Hajji Tarkhan was a seat of the Great Horde\'s khans and from the 1480s its capital, '
         'and Qasim I served in Ahmad\'s army at the Ugra in 1480: Zaitsev; the Encyclopedia of Russian History; enwiki, ruwiki and the History Files say that it was not fully '
         'separate before 1502). Under Qasim II and his successors it fought and allied with Crimea and the Nogais (Mehmed Giray took the city in 1523, Sahib Giray in 1549) and '
         'treated with Moscow. Ends in 1554: after Yamghurchi\'s turn to Crimea, a Russian army took Hajji Tarkhan and installed Dervish Ali, a prince of the house, as its '
         'tributary client (the Astrakhan treaty of 1554), with Russian troops beside him (I2 T2: a foreign army replacing the government; enwiki; ruwiki). Nominal end: 1556 '
         '(Dervish Ali fled to Azov and Russian voivodes took the city on 2 June). ' + T_A[0] + '1502 (the Crimean and Muscovite diplomatic records on the Great Horde\'s end).')
AS_ZH = ('伏尔加河三角洲哈吉塔尔汗之鞑靼汗国，金帐汗国诸继承国中最小者，汗属大帐汗国诸汗之秃花帖木儿系。1502年为始：是年克里米亚灭大帐汗国，留哈吉塔尔汗之阿卜杜勒-卡里姆为其继承者（D1 a）。'
         '名义起始：1466年（大帐汗国前汗马哈木致书苏丹，称其地为世袭领地；自1450年代哈吉塔尔汗为大帐汗国诸汗驻地之一，1480年代起为其都城，卡西姆一世于1480年随阿合马军至乌格拉河：扎伊采夫；'
         '《俄国史百科全书》；英文维基、俄文维基与History Files皆称1502年前其未完全分立）。卡西姆二世及其后继者与克里米亚及诺盖人时战时盟（穆罕默德·格来1523年、萨希卜·格来1549年取其城），'
         '并与莫斯科交涉。1554年终：亚姆古尔奇转投克里米亚后，俄军攻取哈吉塔尔汗，立本家族之德尔维什·阿里为纳贡之附庸（1554年阿斯特拉罕条约），旁有俄军（I2 T2：外国军队更替政府；英文维基；俄文维基）。'
         '名义终止：1556年（德尔维什·阿里奔亚速，6月2日俄国督军取其城）。' + T_A[1] + '1502年（克里米亚与莫斯科关于大帐汗国终结之外交记载）。')
SPN(AST, 1, WR + ';' + EORH_AST + ';' + QAL_AST + ';' + HF_AST, AS_EN, AS_ZH, start=1502, end=1554, start_precision='exact', end_precision='exact', certainty='disputed')
rp(AST, [P(1502, 1532, 'Abd al-Karim and Qasim II', '阿卜杜勒-卡里姆与卡西姆二世',
           'From the end of the Great Horde (1502): Qasim II, the Nogai alliance against Crimea, Mehmed Giray\'s capture of the city and his death (1523), until Qasim II\'s death (1532).',
           '自大帐汗国终结（1502年）起：卡西姆二世，联合诺盖抗克里米亚，穆罕默德·格来取其城及其卒（1523年），至卡西姆二世卒（1532年）止。'),
         P(1532, 1554, 'Rival khans and the Russian conquest', '诸汗相争与俄国征服',
           'From Aq Kubek (1532): the contested khans Abd al-Rahman, Sheikh Haydar and Yamghurchi, Sahib Giray\'s capture of the city (1549), until the Russian conquest (1554).',
           '自阿克·库贝克（1532年）起：阿卜杜勒-拉赫曼、谢赫·海达尔与亚姆古尔奇诸汗相争，萨希卜·格来取其城（1549年），至俄国征服（1554年）止。')],
   src=WR + ';' + HF_AST)

# --- Nogai Horde (P00744; D4 a: to 1634)
d.set_polity(NOG, enwiki='Nogai Horde', wikidata='Q631210', present_day_codes='KAZ;RUS', founder_en='Abbas', founder_zh='阿巴斯', source=W)
NO_EN = ('The Manghit yurt of the descendants of Edigu between the Volga and the Emba, ruled by a biy with the nureddin and the keikuvat over the mirzas\' uluses, with its seat '
         'at Saray-Jük on the Yaik. Starts c. 1480, when Waqqas\'s sons ruled the yurt on their own: Abbas was biy, Temir took part in the Ugra campaign (1480) and Musa and '
         'Yamghurchi with the Shaybanid Ibak killed the Great Horde\'s khan Ahmad (1481) (ruwiki after Trepavlov; enwiki). Nominal start: 1440s (the Manghit yurt under Waqqas, '
         'beglerbeg of Abu\'l-Khayr\'s Uzbek khanate, P00706, until 1468). The biys raised and deposed khans in Tyumen and Kazan (1495–1496), fought the Kazakhs (who took '
         'Saray-Jük c. 1519–1522, while the Nogai mirzas held the Volga steppe: not a gap, §3.3a) and killed the Crimean khan Mehmed Giray at Astrakhan (1523). In 1557 biy Ismail '
         'swore allegiance to Ivan IV and Kazy Mirza led the Lesser Nogai Horde away to the Kuban (recorded i5_v3, D6 a). In 1600 the Nogai mirzas asked Boris Godunov to name '
         'Ishterek biy and he was raised at Astrakhan: a prince of the house chosen by the overlord, investiture under I5 (v1.21); Ishterek still made his own treaties with '
         'Moscow, the Porte, Poland and Persia. After his death (1619) the Horde fell apart, and the Kalmyks drove the Great Nogais from the Volga steppe (1628–1634). Ends in '
         '1634, when the Kalmyks routed the Great Nogai Horde and the last biy Kanay, who had lost his authority, was taken to Astrakhan (D4 a; Trepavlov 2022; Krymskoe '
         'istoricheskoe obozrenie 2022). ' + T_A[0] + '1480s (the Muscovite embassy books on the Nogai biys).')
NO_ZH = ('也迪古后裔之曼吉特兀鲁思，居伏尔加河与恩巴河之间，由比伊偕努尔丁与凯库瓦特统辖诸米尔扎之兀鲁思，驻于亚伊克河畔之萨莱楚克。约1480年为始：是年瓦卡斯诸子自主统治该兀鲁思：阿巴斯为比伊，'
         '帖木儿参与乌格拉之役（1480年），穆萨与亚姆古尔奇偕昔班系之伊巴克杀大帐汗阿合马（1481年）（俄文维基据特列帕夫洛夫；英文维基）。名义起始：1440年代（瓦卡斯为阿布海尔乌兹别克汗国之别克列别克'
         '时之曼吉特兀鲁思，P00706，至1468年）。诸比伊于秋明与喀山立废诸汗（1495—1496年），与哈萨克交战（哈萨克约1519—1522年取萨莱楚克，诺盖诸米尔扎据伏尔加草原：非中断，§3.3a），并于阿斯特拉罕'
         '杀克里米亚汗穆罕默德·格来（1523年）。1557年比伊伊斯迈尔向伊凡四世宣誓效忠，卡济米尔扎率小诺盖帐迁往库班（记为i5_v3，D6 a）。1600年诺盖诸米尔扎请鲍里斯·戈杜诺夫立伊什捷列克为比伊，'
         '其于阿斯特拉罕即位：宗主于本家族中择立，依I5（v1.21）属授职；伊什捷列克仍自与莫斯科、高门、波兰与波斯订约。其卒（1619年）后汗国瓦解，卡尔梅克人将大诺盖逐出伏尔加草原（1628—1634年）。'
         '1634年终：是年卡尔梅克人击溃大诺盖帐，已失权威之末代比伊卡纳伊被押至阿斯特拉罕（D4 a；特列帕夫洛夫2022；《克里米亚历史评论》2022）。' + T_A[1] + '1480年代（莫斯科使节档册所载诺盖诸比伊）。')
SPN(NOG, 1, WR + ';' + TRE_KAN + ';' + KIO_NOG, NO_EN, NO_ZH, start=1480, end=1634, start_precision='circa', end_precision='circa', certainty='disputed')
rp(NOG, [P(1480, 1521, 'Musa and the sons of Waqqas', '穆萨与瓦卡斯诸子',
           'From the Manghit beys\' own rule (c. 1480): Ahmad\'s killing (1481), the Siberian and Kazan khans of their choice, the Kazakh war, until the flight across the Volga (1521).',
           '自曼吉特诸伯克自主统治（约1480年）起：杀阿合马（1481年），所立之西伯利亚与喀山诸汗，对哈萨克之战，至渡伏尔加河西奔（1521年）止。'),
         P(1521, 1557, 'Sheikh-Mamai, Yusuf and Ismail', '谢赫·马迈、优素福与伊斯迈尔',
           'From the return west of the Volga (1521): the killing of Mehmed Giray (1523), the recovery of Saray-Jük, the famine and plague of the 1550s, until Ismail\'s oath to Moscow and the split (1557).',
           '自西渡伏尔加河（1521年）起：杀穆罕默德·格来（1523年），收复萨莱楚克，1550年代之饥荒与瘟疫，至伊斯迈尔向莫斯科宣誓与分裂（1557年）止。'),
         P(1557, 1600, 'The Great Nogai Horde', '大诺盖帐',
           'From the split (1557): Ismail\'s alliance with Moscow, the Kazakh wars (1568–1569), the Cossacks\' destruction of Saray-Jük (1581), Urus and his successors, until Ishterek (1600).',
           '自分裂（1557年）起：伊斯迈尔与莫斯科之同盟，对哈萨克之战（1568—1569年），哥萨克毁萨莱楚克（1581年），乌鲁斯及其后继者，至伊什捷列克（1600年）止。'),
         P(1600, 1634, 'Ishterek and the Kalmyk conquest', '伊什捷列克与卡尔梅克之征服',
           'From Ishterek\'s accession at Astrakhan (1600): the Time of Troubles raids, the treaty of 1618, the disintegration after 1619 and the Kalmyk attacks, until the Kalmyk victory (1634).',
           '自伊什捷列克于阿斯特拉罕即位（1600年）起：混乱时期之劫掠，1618年之和约，1619年后之瓦解与卡尔梅克之进攻，至卡尔梅克获胜（1634年）止。')],
   src=WR + ';' + TRE_KAN)

# --- Kalmyk Khanate (P00827)
d.set_polity(KAL, enwiki='Kalmyk Khanate', wikidata='Q4210248', present_day_codes='RUS;KAZ', founder_en='Kho Orluk', founder_zh='和鄂尔勒克', source=W)
KL_EN = ('The Oirat (Torghut) khanate on the lower Volga, whose taishis and, from 1690, khans ruled the Torghut, Dörbet and Khoshut uluses with the zargo court under the '
         'Mongol–Oirat Code (1640). Starts c. 1630, when the Torghut taishi Kho Orluk led his people from the Emba to the Volga and drove the Great Nogai Horde from the steppe '
         '(enwiki; ruwiki: the Great Russian Encyclopedia dates the khanate\'s formation to 1630–1650, other historians to the 1650s–1680s or to 1690). The taishis swore '
         'treaties of allegiance (shert\') to the tsar from 1655, an allegiance the sources call nominal: they governed themselves and made their own wars and treaties with the '
         'Crimea, the Kazakhs, the Nogais, Persia and the Qing. Ayuka received the title of khan from the Dalai Lama (1690) and led the khanate at its height. Ends in 1724: after '
         'Ayuka\'s death the governor of Astrakhan installed Tseren Donduk as viceroy, and the Russian government thereafter appointed the viceroys and khans (I5 V1: an appointed '
         'office; standards I5 v1.21). Nominal end: 1771 (Russian-appointed viceroys and khans — Donduk Ombo, Donduk Dashi, Ubashi — and a council imposed in 1762; after Ubashi '
         'led most Kalmyks east towards Dzungaria in 1771, Catherine II abolished the khanate). ' + T_A[0] + '1630s (the Russian records of the Torghut taishis on the Volga).')
KL_ZH = ('伏尔加河下游之卫拉特（土尔扈特）汗国，其台吉（1690年起为汗）依《蒙古—卫拉特法典》（1640年）以扎尔固法庭统辖土尔扈特、杜尔伯特与和硕特诸兀鲁思。约1630年为始：是年土尔扈特台吉和鄂尔勒克率部'
         '自恩巴河迁至伏尔加河，并将大诺盖帐逐出草原（英文维基；俄文维基：《俄罗斯大百科全书》定汗国形成于1630—1650年，他家或定于1650—1680年代或1690年）。诸台吉自1655年起向沙皇立誓（舍尔特），'
         '史料称之为名义上之效忠：其自治，并自与克里米亚、哈萨克、诺盖、波斯及清朝交战订约。阿玉奇受达赖喇嘛汗号（1690年），汗国臻于鼎盛。1724年终：阿玉奇卒后阿斯特拉罕总督立策凌敦多布为代理汗，'
         '此后俄国政府任命代理汗与汗（I5 V1：任命之职；标准I5 v1.21）。名义终止：1771年（俄国任命之代理汗与汗——敦多克鄂木布、敦多克达什、渥巴锡——及1762年强设之议事会；渥巴锡于1771年率多数卡尔梅克人'
         '东返准噶尔后，叶卡捷琳娜二世废除该汗国）。' + T_A[1] + '1630年代（俄国关于伏尔加河土尔扈特台吉之记载）。')
SPN(KAL, 1, WR + ';' + KIG_AYU, KL_EN, KL_ZH, start=1630, end=1724, start_precision='circa', end_precision='exact', certainty='probable')
rp(KAL, [P(1630, 1661, 'Kho Orluk and Shukhur Daichin', '和鄂尔勒克与书库尔岱青',
           'From the migration to the Volga (c. 1630): the expulsion of the Nogais (1634), Kho Orluk\'s death in Kabarda (1644), Daichin\'s oath to the tsar (1655), until his death (1661).',
           '自迁至伏尔加河（约1630年）起：驱逐诺盖人（1634年），和鄂尔勒克卒于卡巴尔达（1644年），岱青向沙皇立誓（1655年），至其卒（1661年）止。'),
         P(1661, 1690, 'Monchak and Ayuka the taishi', '朋楚克与台吉阿玉奇',
           'From Monchak (1661): the war with the Crimea, Ayuka\'s rise as taishi (1669), his campaigns against the Kazakhs and the Mangyshlak Turkmens, until the khan title (1690).',
           '自朋楚克（1661年）起：与克里米亚之战，阿玉奇继为台吉（1669年），其征哈萨克与曼格什拉克土库曼，至受汗号（1690年）止。'),
         P(1690, 1724, 'Ayuka Khan', '阿玉奇汗',
           'From the Dalai Lama\'s grant of the title (1690): Azov (1696), the Kuban expedition (1711), relations with the Qing (Tulišen\'s embassy, 1714), until Ayuka\'s death (1724).',
           '自达赖喇嘛授汗号（1690年）起：亚速之役（1696年），库班远征（1711年），与清朝之交往（图理琛出使，1714年），至阿玉奇卒（1724年）止。')],
   src=WR + ';' + KIG_AYU)

# ------------------------------------------------------------------ 2b. names
NAMES = [(GH, 'alternative', 'Blue Horde', '蓝帐汗国', '1260', '1380', W, 'The western (Batuid) wing in some historians\' usage, after the Russian and Timurid colour names (S217 C046: part of this polity)', '部分史家对西翼（拔都系）之称，源自俄文与帖木儿系之颜色称谓（S217 C046：本政权之一部）'),
         (GH, 'alternative', 'Ulug Ulus', '大兀鲁思', '', '', W, 'The "Great State" of the khans\' own documents (enwiki infobox)', '诸汗文书中之“大国”（英文维基信息框）'),
         (AST, 'alternative', 'Khanate of Hajji Tarkhan', '哈吉塔尔汗汗国', '', '', R_, 'After its capital Xacitarxan (ruwiki)', '以其都城哈吉塔尔汗为名（俄文维基）'),
         (NOG, 'alternative', 'Manghit Yurt', '曼吉特兀鲁思', '', '', R_, 'The name in the sources (Mangyt yurty; ruwiki)', '史料中之称（俄文维基）'),
         (KAL, 'alternative', 'Torghut Khanate', '土尔扈特汗国', '', '', R_, 'After its ruling tribe (ruwiki)', '以其统治部落为名（俄文维基）'),
         (THE, 'official', 'Lordship of the City of Theodoro and the Maritime Region', '狄奥多罗城及沿海地区领主国', '1420', '1475', W, 'The style of the lords from the 1420s (Αὐθεντία πόλεως Θεοδωροῦς καὶ παραθαλασσίας; enwiki)', '1420年代起领主之称号（英文维基）'),
         (THE, 'alternative', 'Gothia', '哥特亚', '', '', W, 'The Byzantine and Genoese name of the region (Gothia, Captainship of Gothia; enwiki)', '拜占庭与热那亚对该地区之称（英文维基）')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src); DROP.add(rid)
EX = dict(sp='exact', ep='exact')
KH, KT, AM, BI, TS, LO, RG = 'title.khan', 'title.khatun', 'title.amir', 'title.biy', 'title.taishi', 'title.lord_lingzhu', 'title.regent_shezheng'

# --- Golden Horde (enwiki "List of khans of the Golden Horde" and the khans' articles; ruwiki "Список правителей Золотой Орды"; History Files from 1380; Iranica)
LG = ('enwiki "List of khans of the Golden Horde"; ruwiki "Список правителей Золотой Орды"', '英文维基“金帐汗国可汗列表”；俄文维基“金帐汗国统治者列表”')
LGH = ('enwiki "List of khans of the Golden Horde"; ruwiki "Список правителей Золотой Орды"; History Files', '英文维基“金帐汗国可汗列表”；俄文维基“金帐汗国统治者列表”；History Files')
GS, GSH, GSI = WR, WR + ';' + HF_GH, WR + ';' + IRA_GH
for rid, en, zh, s, e, kw, cert, xe, xz, src, lst, alt in [
        ('R009444', 'Berke', '别儿哥', 1260, 1266, dict(sp='exact', ep='circa'), 'probable', 'khan from 1257 under the great khan (Iranica 1257–1267); sovereign from 1260', '1257年起在大汗之下为汗（《伊朗百科全书》作1257—1267年）；1260年起自主', GSI, LG, ''),
        ('R009445', 'Möngke Temür', '蒙哥帖木儿', 1266, 1280, {}, 'probable', 'grandson of Batu; ruwiki 1266–1282 (died 1282)', '拔都之孙；俄文维基作1266—1282年（卒于1282年）', GS, LG, ''),
        ('R009446', 'Töde Möngke', '脱脱蒙哥', 1280, 1287, {}, 'probable', 'brother of Möngke Temür; ruwiki from 1282; deposed by the princes\' junta (1287)', '蒙哥帖木儿之弟；俄文维基作1282年起；为诸王所废（1287年）', GS, LG, ''),
        ('R009447', 'Töle Buqa', '秃剌不花', 1287, 1291, {}, 'probable', 'grandson of Batu, raised by four princes; killed by Toqta with Nogai\'s help (1291)', '拔都之曾孙，为四王所立；为脱脱借那海之力所杀（1291年）', GS, LG, 'Talabuga'),
        ('R009448', 'Toqta', '脱脱', 1291, 1312, {}, 'probable', 'son of Möngke Temür; defeated Nogai (1299–1300); died 1312', '蒙哥帖木儿之子；击败那海（1299—1300年）；卒于1312年', GS, LG, ''),
        ('R009449', 'Öz Beg', '月即别', 1313, 1341, {}, 'probable', 'Muhammad Özbeg, who made Islam the state religion (Iranica 1312–1341)', '穆罕默德·月即别，以伊斯兰教为国教（《伊朗百科全书》作1312—1341年）', GSI, LG, 'Muhammad Uzbeg Khan'),
        ('R009450', 'Tini Beg', '迪尼别', 1341, 1342, {}, 'probable', 'son of Öz Beg; killed by his brother Jani Beg', '月即别之子；为其弟扎尼别所杀', GS, LG, ''),
        ('R009451', 'Jani Beg', '扎尼别', 1342, 1357, {}, 'probable', 'besieged Caffa (1346) and took Tabriz (1357) (Iranica 1342–1358)', '围卡法（1346年），取大不里士（1357年）（《伊朗百科全书》作1342—1358年）', GSI, LG, ''),
        ('R009452', 'Berdi Beg', '别儿迪别', 1357, 1359, dict(sp='circa', ep='exact'), 'probable', 'son of Jani Beg; murdered in 1359, the last khan of Batu\'s line (Iranica)', '扎尼别之子；1359年遇刺，拔都系末代之汗（《伊朗百科全书》）', GSI, LG, ''),
        ('R009453', 'Qulpa', '忽勒巴', 1359, 1360, {}, 'probable', 'August 1359 – January 1360 (ruwiki); the Great Troubles begin', '1359年8月—1360年1月（俄文维基）；大动乱开始', GS, LG, ''),
        ('R009454', 'Nawruz Beg', '纳兀鲁思别', 1360, 1360, {}, 'probable', 'January–June 1360 (ruwiki)', '1360年1—6月（俄文维基）', GS, LG, ''),
        ('R009455', 'Khidr', '希兹尔', 1360, 1361, {}, 'probable', 'of the line of Orda (the eastern wing); June 1360 – August 1361 (ruwiki)', '斡儿答系（东翼）；1360年6月—1361年8月（俄文维基）', GS, LG, 'Khiḍr Khan'),
        ('R009456', 'Timur Khwaja', '帖木儿火者', 1361, 1361, {}, 'probable', 'son of Khidr; August–September 1361 (ruwiki)', '希兹尔之子；1361年8—9月（俄文维基）', GS, LG, ''),
        ('R009457', 'Ordu Malik', '斡儿朵马力克', 1361, 1361, {}, 'probable', 'September–October 1361 (ruwiki)', '1361年9—10月（俄文维基）', GS, LG, ''),
        ('R009458', 'Kildi Beg', '怯勒迪别', 1361, 1362, {}, 'disputed', 'a claimant to Batu\'s line; October 1361 – September 1362 (ruwiki)', '自称拔都后裔；1361年10月—1362年9月（俄文维基）', GS, LG, ''),
        ('R009461', 'Abdallah', '阿卜杜拉', 1361, 1370, {}, 'disputed', 'Mamai\'s khan in the west (enwiki "Abdallāh"); held Sarai in 1362, 1367–1368 and 1369 (enwiki list); ruwiki 1367–1370 only', '马麦于西部所立之汗（英文维基“阿卜杜拉”）；1362年、1367—1368年与1369年据萨莱（英文维基列表）；俄文维基仅作1367—1370年', GS, LG, ''),
        ('R009459', 'Murad', '穆拉德', 1362, 1362, {}, 'disputed', 'of the line of Orda, at Sarai; ruwiki September 1362 – autumn 1364', '斡儿答系，据萨莱；俄文维基作1362年9月—1364年秋', GS, LG, ''),
        ('R009460', 'Khayr Pulad', '海尔不剌', 1362, 1364, {}, 'disputed', 'Mir Pulad, a Shibanid, at Sarai; ruwiki autumn 1364 – September 1365', '米尔不剌，昔班系，据萨莱；俄文维基作1364年秋—1365年9月', GS, LG, 'Mir Pulad'),
        ('R009462', 'Aziz Shaykh', '阿齐兹谢赫', 1364, 1367, {}, 'probable', 'at Sarai; ruwiki 1365–1367', '据萨莱；俄文维基作1365—1367年', GS, LG, ''),
        ('R009463', 'Uljai Timur', '完者帖木儿', 1368, 1368, {}, 'disputed', 'at Sarai (enwiki list; not in ruwiki)', '据萨莱（英文维基列表；俄文维基未载）', GS, LG, ''),
        ('R009464', 'Hasan Beg', '哈散别', 1368, 1369, {}, 'probable', 'at Sarai', '据萨莱', GS, LG, ''),
        ('R009465', 'Tulun Beg Khanum', '秃伦别哈屯', 1370, 1371, {}, 'disputed', 'daughter of Berdi Beg, a stopgap ruler appointed by Mamai (enwiki "Tulun Beg Khanum"); not in ruwiki', '别儿迪别之女，马麦所立之过渡统治者（英文维基“秃伦别哈屯”）；俄文维基未载', GS, LG, ''),
        ('R009466', 'Muhammad-Sultan', '穆罕默德苏丹', 1371, 1379, {}, 'disputed', 'Mamai\'s khan (Muhammad Bulak; enwiki article 1370–1379); held Sarai in 1371–1373 and 1374–1375 (enwiki list; ruwiki 1370–1372 and 1375)', '马麦所立之汗（穆罕默德·布拉克；英文维基条目作1370—1379年）；1371—1373年与1374—1375年据萨莱（英文维基列表；俄文维基作1370—1372年与1375年）', GS, LG, 'Muhammad Bulak'),
        ('R009468', 'Urus Khan', '兀鲁思汗', 1373, 1375, {}, 'disputed', 'khan of the White Horde (P01789), who held Sarai in 1373 and 1374–1375; ruwiki 1372–1374 and 1375', '白帐之汗（P01789），1373年与1374—1375年据萨莱；俄文维基作1372—1374年与1375年', GS, LG, ''),
        ('R009467', 'Hajji Cherkes', '哈只切尔克斯', 1373, 1374, {}, 'probable', 'ruler of Astrakhan who held Sarai; ruwiki 1374–1375', '阿斯特拉罕之统治者，据萨莱；俄文维基作1374—1375年', GS, LG, ''),
        ('R009469', 'Il Beg', '伊勒别', 1374, 1374, {}, 'disputed', 'at Sarai (enwiki list; not in ruwiki)', '据萨莱（英文维基列表；俄文维基未载）', GS, LG, ''),
        ('R009470', 'Qaghan Beg', '合罕别', 1375, 1377, {}, 'probable', 'Aibek Khan, at Sarai', '艾别汗，据萨莱', GS, LG, 'Aibek Khan'),
        ('R009471', 'Arab Shah', '阿剌卜沙', 1377, 1380, {}, 'probable', 'Arab Shah Muzaffar, at Sarai; raided Nizhny Novgorod (1377, the Pyana)', '阿剌卜沙·穆扎法尔，据萨莱；袭击下诺夫哥罗德（1377年，皮亚纳河）', GS, LG, '')]:
    R(GH, rid, en, zh, s, e, KH, **kw, cert=cert, src=src, lst=lst, x_en=xe, x_zh=xz, alt_en=alt, alt_zh={'Talabuga': '塔剌不花', 'Muhammad Uzbeg Khan': '穆罕默德·月即别汗', 'Khiḍr Khan': '希兹尔汗', 'Mir Pulad': '米尔不剌', 'Muhammad Bulak': '穆罕默德·布拉克', 'Aibek Khan': '艾别汗'}.get(alt, ''))
R(GH, None, 'Tulak', '秃剌', 1379, 1380, KH, cert='disputed', src=GS, lst=LG, x_en='Mamai\'s last khan (enwiki "Tulak", Mamat-Sultan of the Russian sources), killed with Mamai\'s cause (1380)', x_zh='马麦所立末代之汗（英文维基“秃剌”，俄国史料之马马特苏丹），随马麦败亡（1380年）')
d.set_ruler('R009465', title_id=KT, source=GS, reason='a woman ruler: title.khatun (A.4)')
for rid, en, zh, s, e, cert, xe, xz, alt, altz in [
        ('R009472', 'Tokhtamysh', '脱脱迷失', 1380, 1395, 'probable', 'of the eastern wing; khan of the White Horde from 1379, master of Sarai from 1380 (Iranica: united the hordes c. 1378); routed by Timur on the Terek (1395)', '东翼出身；1379年起为白帐之汗，1380年起据萨莱（《伊朗百科全书》：约1378年统一诸帐）；于捷列克河为帖木儿所败（1395年）', '', ''),
        ('R009473', 'Quyurchuq', '忽余儿出黑', 1395, 1397, 'disputed', 'son of Urus, set up by Timur; History Files calls him a lesser khan subject to Timur', '兀鲁思之子，帖木儿所立；History Files称其为附属帖木儿之小汗', '', ''),
        ('R009474', 'Timur Qutluq', '帖木儿忽都鲁', 1397, 1399, 'probable', 'khan in alliance with Edigu (enwiki); History Files 1395–1399', '与也迪古结盟之汗（英文维基）；History Files作1395—1399年', '', ''),
        ('R009475', 'Shadi Beg', '沙迪别', 1399, 1407, 'probable', 'brother of Timur Qutluq; removed by Edigu', '帖木儿忽都鲁之弟；为也迪古所废', '', ''),
        ('R009476', 'Pulad', '不剌', 1407, 1409, 'probable', 'first reign; Edigu\'s khan', '第一次在位；也迪古所立之汗', 'Pulad Khan', '不剌汗'),
        ('R009477', 'Karim Berdi', '克里木别儿迪', 1409, 1409, 'probable', 'son of Tokhtamysh; first reign', '脱脱迷失之子；第一次在位', '', ''),
        ('R009478', 'Pulad', '不剌', 1409, 1410, 'probable', 'second reign', '第二次在位', 'Pulad Khan', '不剌汗'),
        ('R009479', 'Timur Khan', '帖木儿汗', 1410, 1411, 'probable', 'son of Timur Qutluq; broke with Edigu (1411)', '帖木儿忽都鲁之子；与也迪古决裂（1411年）', '', ''),
        ('R009480', 'Jalal ad-Din', '札剌勒丁', 1411, 1412, 'probable', 'son of Tokhtamysh, the "Green Sultan" of Grunwald; killed by his brother', '脱脱迷失之子，格伦瓦尔德之战之“绿苏丹”；为其弟所杀', '', ''),
        ('R009481', 'Karim Berdi', '克里木别儿迪', 1412, 1413, 'probable', 'second reign; History Files 1412–1414', '第二次在位；History Files作1412—1414年', '', ''),
        ('R009482', 'Kebek', '怯别', 1413, 1414, 'probable', 'son of Tokhtamysh; History Files 1414', '脱脱迷失之子；History Files作1414年', '', ''),
        ('R009483', 'Jabbar Berdi', '札巴儿别儿迪', 1414, 1415, 'probable', 'son of Tokhtamysh; first reign', '脱脱迷失之子；第一次在位', '', ''),
        ('R009484', 'Chekre', '切克烈', 1415, 1416, 'probable', 'Edigu\'s khan; History Files 1414–1417; ruwiki 1414–1416', '也迪古所立之汗；History Files作1414—1417年；俄文维基作1414—1416年', 'Chokra', '乔克拉'),
        ('R009485', 'Darwish', '达尔维什', 1417, 1419, 'probable', 'Edigu\'s puppet khan', '也迪古之傀儡汗', '', ''),
        ('R009486', 'Qadir Berdi', '合迪儿别儿迪', 1419, 1419, 'probable', 'son of Tokhtamysh; killed in the battle in which Edigu died (1419)', '脱脱迷失之子；死于也迪古阵亡之战（1419年）', '', ''),
        ('R009487', 'Hajji Muhammad', '哈只穆罕默德', 1419, 1419, 'probable', 'puppet of Edigu\'s sons', '也迪古诸子之傀儡', '', ''),
        ('R009488', 'Ulugh Muhammad', '兀鲁黑穆罕默德', 1419, 1421, 'probable', 'first reign, contested by Dawlat Berdi; ruwiki 1419–1423; History Files 1419–1422', '第一次在位，与道剌特别儿迪相争；俄文维基作1419—1423年；History Files作1419—1422年', '', ''),
        ('R009490', 'Baraq', '八剌', 1421, 1427, 'probable', 'grandson of Urus, son of Quyurchuq; ruwiki 1423–1426 and 1427–1428', '兀鲁思之孙，忽余儿出黑之子；俄文维基作1423—1426年与1427—1428年', 'Barak Khan', '八剌汗'),
        ('R009491', 'Ulugh Muhammad', '兀鲁黑穆罕默德', 1427, 1433, 'probable', 'second reign; ruwiki to 1432; left for Kazan (1437–1438)', '第二次在位；俄文维基作至1432年；后往喀山（1437—1438年）', '', ''),
        ('R009493', 'Sayyid Ahmad I', '赛亦德阿合马一世', 1433, 1435, 'disputed', 'backed by Lithuania (History Files); not in ruwiki\'s list, which has Küchük Muhammad from 1432; ruled the western steppe until captured by the Lithuanians (1455)', '得立陶宛支持（History Files）；俄文维基列表未载，作小穆罕默德1432年起；统治西部草原至为立陶宛人所俘（1455年）', '', ''),
        ('R009494', 'Küchük Muhammad', '小穆罕默德', 1435, 1459, 'probable', 'grandson of Timur Qutluq; ruwiki 1432–1459', '帖木儿忽都鲁之孙；俄文维基作1432—1459年', '', ''),
        ('R009495', 'Mahmud', '马哈木', 1459, 1465, 'probable', 'son of Küchük Muhammad; withdrew to Hajji Tarkhan (1465)', '小穆罕默德之子；退居哈吉塔尔汗（1465年）', 'Mahmud bin Küchük', '马哈木·本·小'),
        ('R009496', 'Ahmad', '阿合马', 1465, 1481, 'probable', 'brother of Mahmud; the Great Stand on the Ugra (1480); killed by Ibak and the Nogais (6 January 1481)', '马哈木之弟；乌格拉河对峙（1480年）；为伊巴克与诺盖人所杀（1481年1月6日）', 'Akhmat', '阿合马特'),
        ('R009497', 'Sheikh Ahmad', '谢赫阿合马', 1481, 1502, 'probable', 'son of Ahmad, ruling at first with his brothers Murtaza and Sayyid Ahmad II; defeated by Meñli Giray (1502), died a prisoner in Lithuania', '阿合马之子，初与其兄弟穆尔塔扎及赛亦德阿合马二世共治；为明里·格来所败（1502年），死于立陶宛囚中', '', '')]:
    kw = dict(sp='circa', ep='exact') if rid == 'R009496' else {}
    R(GH, rid, en, zh, s, e, KH, **kw, cert=cert, src=GSH, lst=LGH, x_en=xe, x_zh=xz, alt_en=alt, alt_zh=altz)
R(GH, None, 'Karim Berdi', '克里木别儿迪', 1414, 1414, KH, src=GSH, lst=LGH, x_en='third reign (enwiki list)', x_zh='第三次在位（英文维基列表）')
R(GH, None, 'Jabbar Berdi', '札巴儿别儿迪', 1416, 1417, KH, src=GSH, lst=LGH, x_en='second reign; History Files 1417–1419', x_zh='第二次在位；History Files作1417—1419年')
R(GH, 'R009489', 'Dawlat Berdi', '道剌特别儿迪', 1419, 1421, KH, role='rival_claimant', cert='probable', src=GSH, lst=LGH, x_en='rival of Ulugh Muhammad (enwiki list; History Files)', x_zh='兀鲁黑穆罕默德之对手（英文维基列表；History Files）')
R(GH, 'R009492', 'Dawlat Berdi', '道剌特别儿迪', 1428, 1432, KH, role='rival_claimant', cert='disputed', src=GSH, lst=LGH, x_en='restored as a rival (History Files: from 1427, assassinated); a claimant in the Crimea', x_zh='复为对手（History Files：1427年起，遇刺）；据克里米亚之争位者')
R(GH, None, 'Mamai', '马麦', 1361, 1380, AM, role='effective_ruler', cert='probable', src=WR + ';' + IRA_GH, lst=('enwiki "Mamai", "Great Troubles"; ruwiki', '英文维基“马麦”“大动乱”；俄文维基'),
  x_en='beglerbeg of the Kiyat clan, not a Chinggisid, who ruled the west through his own khans (Abdallah, Tulun Beg, Muhammad-Sultan, Tulak) from 1361; defeated at Kulikovo (1380) and by Tokhtamysh', x_zh='乞颜部之别克列别克，非成吉思汗后裔，1361年起以自立之汗（阿卜杜拉、秃伦别、穆罕默德苏丹、秃剌）统治西部；败于库利科沃（1380年）及脱脱迷失')
R(GH, None, 'Edigu', '也迪古', 1396, 1411, AM, role='effective_ruler', cert='probable', src=WR + ';' + HF_GH, lst=('enwiki "Edigu"; ruwiki "Ногайская Орда"; History Files', '英文维基“也迪古”；俄文维基“诺盖汗国”；History Files'),
  x_en='Manghit beglerbeg who for fifteen years (1396–1411) ruled the Horde through khans of his choice (ruwiki); History Files: vizier 1395–1419', x_zh='曼吉特部之别克列别克，十五年间（1396—1411年）以自择之汗统治汗国（俄文维基）；History Files：1395—1419年为维齐尔')
R(GH, None, 'Edigu', '也迪古', 1414, 1419, AM, role='effective_ruler', cert='probable', src=WR + ';' + HF_GH, lst=('enwiki "Edigu"; ruwiki "Ногайская Орда"; History Files', '英文维基“也迪古”；俄文维基“诺盖汗国”；History Files'),
  x_en='beglerbeg again under Chekre and Darwish after expelling Kebek (1414) until his death in battle (1419)', x_zh='逐走怯别（1414年）后复为切克烈与达尔维什之别克列别克，至战死（1419年）')

# --- Khanate of Kazan (enwiki "List of Kazan khans"; ruwiki "Список казанских ханов"; History Files; D2 a)
LK = ('enwiki "List of Kazan khans"; ruwiki "Список казанских ханов"; History Files', '英文维基“喀山汗列表”；俄文维基“喀山汗列表”；History Files')
KS = WR + ';' + HF_KAZ
for rid, en, zh, s, e, kw, cert, xe, xz, alt, altz in [
        ('R014203', 'Ulugh Muhammad', '兀鲁黑·穆罕默德', 1438, 1445, dict(sp='circa', ep='exact'), 'probable', 'former khan of the Golden Horde; enwiki 1438–1446; ruwiki: only the Kazan History calls him khan of Kazan; killed (1445), possibly by his son', '金帐汗国前汗；英文维基作1438—1446年；俄文维基：仅《喀山史》称其为喀山汗；被杀（1445年），或为其子所弑', '', ''),
        ('R014204', 'Mahmud', '马哈茂德', 1445, 1466, EX, 'probable', 'son of Ulugh Muhammad, who seized Kazan from its prince Alim-bek; History Files 1445–1462', '兀鲁黑·穆罕默德之子，自其王公阿利姆伯克手中夺取喀山；History Files作1445—1462年', 'Mahmudek', '马哈穆捷克'),
        ('R014205', 'Khalil', '哈利勒', 1466, 1467, EX, 'probable', 'son of Mahmud; History Files 1462–1467', '马哈茂德之子；History Files作1462—1467年', '', ''),
        ('R014206', 'Ibrahim', '易卜拉欣', 1467, 1479, EX, 'probable', 'son of Mahmud; married Khalil\'s widow Nur Sultan', '马哈茂德之子；娶哈利勒之遗孀努尔苏丹', '', ''),
        ('R014207', 'Ilham', '伊勒哈姆', 1479, 1484, EX, 'probable', 'son of Ibrahim; first reign', '易卜拉欣之子；第一次在位', 'Ali', '阿里'),
        ('R014208', 'Muhammad Amin', '穆罕默德·阿明', 1484, 1485, EX, 'probable', 'first reign, put on the throne by a Muscovite army and driven out by the Kazan nobles (under a year)', '第一次在位，为莫斯科军所立，旋为喀山贵族所逐（不足一年）', '', ''),
        ('R014209', 'Ilham', '伊勒哈姆', 1485, 1487, EX, 'probable', 'second reign; deposed and deported by Ivan III (1487)', '第二次在位；为伊凡三世所废并流放（1487年）', 'Ali', '阿里'),
        ('R014213', 'Muhammad Amin', '穆罕默德·阿明', 1505, 1518, EX, 'probable', 'third reign from 1502 (Moscow\'s client), independent from his break with Moscow (1505) to his death (1518); a poet', '第三次在位始于1502年（莫斯科之附庸），自与莫斯科决裂（1505年）至其卒（1518年）为独立；诗人', '', ''),
        ('R014215', 'Sahib I Giray', '萨希卜一世·格来', 1521, 1525, EX, 'probable', 'Crimean prince invited by the Kazan nobles; ruwiki 1521–1525; History Files has Shah Ali to 1524; later khan of Crimea (1532–1551)', '喀山贵族迎立之克里米亚王子；俄文维基作1521—1525年；History Files作沙阿·阿里至1524年；后为克里米亚汗（1532—1551年）', '', ''),
        ('R014216', 'Safa Giray', '萨法·格来', 1525, 1532, EX, 'probable', 'nephew of Sahib; first reign; deposed by the nobles (1532); History Files 1524–1531', '萨希卜之侄；第一次在位；为贵族所废（1532年）；History Files作1524—1531年', '', ''),
        ('R014218', 'Safa Giray', '萨法·格来', 1535, 1546, EX, 'probable', 'second reign, recalled by the nobles who deposed Jan Ali', '第二次在位，为废黜扎恩·阿里之贵族所召回', '', ''),
        ('R014219', 'Shah-Ali', '沙阿·阿里', 1546, 1546, EX, 'probable', 'second reign, put in by a Muscovite army for about a month (§3.3a: under a year)', '第二次在位，为莫斯科军所立约一月（§3.3a：不足一年）', '', ''),
        ('R014220', 'Safa Giray', '萨法·格来', 1546, 1549, EX, 'probable', 'third reign, restored with Nogai help; died 1549', '第三次在位，借诺盖之助复位；卒于1549年', '', ''),
        ('R014221', 'Utamesh Giray', '乌塔梅什·格来', 1549, 1551, EX, 'probable', 'infant son of Safa Giray; handed to Moscow with his mother (1551); the Porte named Devlet Giray as rival (enwiki list)', '萨法·格来之幼子；与其母同被交予莫斯科（1551年）；高门另立德夫列特·格来为对手（英文维基列表）', '', ''),
        ('R014223', 'Shah-Ali', '沙阿·阿里', 1551, 1552, EX, 'probable', 'third reign, installed by Moscow after Sviyazhsk, about seven months (§3.3a: under a year); driven out (March 1552)', '第三次在位，斯维亚日斯克建城后由莫斯科所立，约七月（§3.3a：不足一年）；被逐（1552年3月）', '', ''),
        ('R014224', 'Yadegar Muhammad', '亚德加尔·穆罕默德', 1552, 1552, EX, 'probable', 'Astrakhan prince invited from the Nogais by the rebel nobles; captured at the fall of Kazan (2 October 1552)', '叛贵族自诺盖迎立之阿斯特拉罕王子；喀山陷落时被俘（1552年10月2日）', '', '')]:
    R(KAZ, rid, en, zh, s, e, KH, **kw, cert=cert, src=KS, lst=LK, x_en=xe, x_zh=xz, alt_en=alt, alt_zh=altz)
R(KAZ, 'R014222', 'Söyembikä', '苏云别克', 1549, 1551, RG, role='regent', **EX, src=KS, lst=LK, x_en='daughter of the Nogai biy Yusuf, widow of Safa Giray, regent for her son Utamesh', x_zh='诺盖比伊优素福之女，萨法·格来之遗孀，为其子乌塔梅什摄政')
DEL('R014217', 'Jan Ali (1532–1535) falls in the dependency gap (D2 a: given by Vasily III, under Russian suzerainty; standards §3.3a: rulers during the gap are not listed)', src=W + ';' + RUS_KAZ)

# --- Crimean Khanate (enwiki "List of Crimean khans"; ruwiki "Список крымских ханов"; History Files; checked 2026-11-19)
LC = ('enwiki "List of Crimean khans"; ruwiki "Список крымских ханов"; History Files', '英文维基“克里米亚汗列表”；俄文维基“克里米亚汗列表”；History Files')
CS = WR + ';' + HF_CRI
CNOTE = {'R014247': ('first reign; History Files from 1449; ruwiki has one reign 1441–1466', '第一次在位；History Files作1449年起；俄文维基作一次在位1441—1466年', 'disputed'),
         'R014248': ('a son of Hacı Giray; ruwiki places a Haydar in 1475 instead', '哈吉·格来之子；俄文维基将海达尔置于1475年', 'disputed'),
         'R014249': ('second reign', '第二次在位', 'probable'),
         'R014250': ('first reign; ruwiki 1466 and 1466–1468 (two reigns around Meñli\'s first)', '第一次在位；俄文维基作1466年与1466—1468年（明里首次在位前后两次）', 'probable'),
         'R014251': ('first reign; ruwiki 1468–1475 (his second)', '第一次在位；俄文维基作1468—1475年（其第二次）', 'probable'),
         'R014252': ('second reign; ruwiki 1475–1478', '第二次在位；俄文维基作1475—1478年', 'disputed'),
         'R014253': ('second reign; captured by the Ottomans at Caffa (1475) and released as their vassal', '第二次在位；于卡法为奥斯曼所俘（1475年），后作为其藩属获释', 'probable'),
         'R014254': ('third reign; the Great Horde\'s Janibek held the Crimea in 1476–1477 (ruwiki 1477; under a year)', '第三次在位；大帐汗国之贾尼别克于1476—1477年据克里米亚（俄文维基作1477年；不足一年）', 'probable'),
         'R014255': ('third reign; destroyed the Great Horde (1502); ruwiki to 1515', '第三次在位；灭大帐汗国（1502年）；俄文维基作至1515年', 'probable'),
         'R014256': ('raided Moscow (1521); killed by the Nogais at Astrakhan (1523); ruwiki and History Files from 1515', '袭击莫斯科（1521年）；于阿斯特拉罕为诺盖人所杀（1523年）；俄文维基与History Files作1515年起', 'probable'),
         'R014257': ('killed (1524)', '被杀（1524年）', 'probable'),
         'R014258': ('the Porte\'s choice; ruwiki 1523–1532', '高门所择；俄文维基作1523—1532年', 'probable'),
         'R014259': ('ruwiki has him in 1524, parallel to Saadet I', '俄文维基作1524年，与萨阿代特一世并立', 'disputed'),
         'R014260': ('former khan of Kazan; founded Bakhchysarai; killed (1551); ruwiki to 1550', '前喀山汗；建巴赫奇萨赖；被杀（1551年）；俄文维基作至1550年', 'probable'),
         'R014261': ('burned Moscow (1571), defeated at Molodi (1572); died of plague (1577); ruwiki from 1550', '焚莫斯科（1571年），败于莫洛季（1572年）；死于瘟疫（1577年）；俄文维基作1550年起', 'probable'),
         'R014270': ('first reign', '第一次在位', 'probable'),
         'R014271': ('revolted against the Porte with his brother Şahin (1624–1628); History Files splits his reign at Canibek\'s brief return (1624)', '与其弟沙欣反抗高门（1624—1628年）；History Files以贾尼别克短暂复位（1624年）分其在位', 'probable'),
         'R014272': ('second reign', '第二次在位', 'probable'),
         'R014276': ('allied with Khmelnytsky (1648)', '与赫梅利尼茨基结盟（1648年）', 'probable'),
         'R014279': ('Hacı Selim Giray; first of four reigns', '哈吉·塞利姆·格来；四次在位之第一次', 'probable'),
         'R014310': ('elected by the beys under Russian occupation (1771); deposed (1775)', '俄国占领下由诸伯克所选（1771年）；被废（1775年）', 'probable'),
         'R014311': ('second reign, elected after independence; driven out by Russian troops bringing Şahin Giray (1777)', '第二次在位，独立后所选；为护送沙欣·格来之俄军所逐（1777年）', 'probable')}
for x in sorted(d.rulers(CRI), key=lambda r: (int(r['start']), int(r['end']))):
    rid = x['ruler_id']
    xe, xz, cert = CNOTE.get(rid, ('', '', 'probable'))
    sp = 'circa' if rid == 'R014247' else 'exact'
    R(CRI, rid, x['name_en'], x['name_zh'], int(x['start']), int(x['end']), KH, sp=sp, ep='exact', cert=cert, src=CS, lst=LC, x_en=xe, x_zh=xz)

# --- Khanate of Astrakhan (enwiki "List of Astrakhan khans"; ruwiki "Астраханское ханство"; History Files; D1 a)
LA = ('enwiki "List of Astrakhan khans"; History Files', '英文维基“阿斯特拉罕汗列表”；History Files')
AS = W + ';' + HF_AST
for rid in ('R014519', 'R014520'):
    DEL(rid, 'before the khanate\'s start in 1502 (D1 a: Hajji Tarkhan a seat of the Great Horde under Mahmud and Qasim I; standards A.7)', src=W + ';' + EORH_AST)
for rid, en, zh, s, e, xe, xz, cert in [
        ('R014521', 'Abdal-Karim', '阿卜杜勒-卡里姆', 1502, 1504, 'khan from 1490 (enwiki; History Files) under the Great Horde; Frank 1502–1514; Zaitsev: a puppet of the Nogai biy Yamghurchi', '1490年起于大帐汗国下为汗（英文维基；History Files）；弗兰克作1502—1514年；扎伊采夫：诺盖比伊亚姆古尔奇之傀儡', 'disputed'),
        ('R014522', 'Qasim II', '卡西姆二世', 1504, 1532, 'son of Sayyid Ahmad II of the Great Horde', '大帐汗国赛亦德阿合马二世之子', 'probable'),
        ('R014523', 'Aq Kubek', '阿克·库贝克', 1532, 1534, 'first reign', '第一次在位', 'probable'),
        ('R014524', 'Abdur-Rahman', '阿卜杜尔-拉赫曼', 1534, 1538, '', '', 'probable'),
        ('R014525', 'Sheikh Haydar', '谢赫·海达尔', 1538, 1541, '', '', 'probable'),
        ('R014526', 'Aq Kubek', '阿克·库贝克', 1541, 1544, 'second reign', '第二次在位', 'probable'),
        ('R014527', 'Yamghurchi', '亚姆古尔奇', 1544, 1554, 'nominal submission to Moscow (1551), then allied with Crimea and the Nogais; fled before the Russian army (1554)', '名义上臣服莫斯科（1551年），后与克里米亚及诺盖结盟；俄军至而出奔（1554年）', 'probable')]:
    R(AST, rid, en, zh, s, e, KH, cert=cert, src=AS, lst=LA, x_en=xe, x_zh=xz)

# --- Nogai Horde (ruwiki "Ногайская Орда" and "Ногайский бий" after Trepavlov; enwiki "Nogai Horde" genealogy; D4 a)
LN = ('ruwiki "Ногайская Орда", "Ногайский бий" (after Trepavlov); enwiki "Nogai Horde"', '俄文维基“诺盖汗国”“诺盖比伊”（据特列帕夫洛夫）；英文维基“诺盖汗国”')
NS = RW + ';' + TRE_KAN
for rid, en, zh, s, e, cert, xe, xz, alt, altz in [
        ('R014627', 'Abbas', '阿巴斯', 1480, 1491, 'disputed', 'son of Waqqas; enwiki genealogy 1473–1491; not in ruwiki\'s list, which begins with Musa', '瓦卡斯之子；英文维基世系作1473—1491年；俄文维基列表未载，始于穆萨', '', ''),
        ('R014628', 'Musa', '穆萨', 1491, 1502, 'probable', 'son of Waqqas; with Ibak killed Ahmad (1481); died 1502', '瓦卡斯之子；偕伊巴克杀阿合马（1481年）；卒于1502年', '', ''),
        ('R014629', 'Yamghurchi', '亚姆古尔奇', 1502, 1504, 'probable', 'son of Waqqas (legacy 1502–1508)', '瓦卡斯之子（既有数据作1502—1508年）', '', ''),
        ('R014630', 'Shaykh-Muhammad', '谢赫·穆罕默德', 1508, 1510, 'disputed', 'son of Musa; first tenure, contested with Alchagir (enwiki genealogy); legacy "Sheikh-Mamay 1508–1521"', '穆萨之子；第一次在任，与阿尔查吉尔相争（英文维基世系）；既有数据作“谢赫·马迈1508—1521年”', '', ''),
        ('R014631', 'Yangish', '扬吉什', 1521, 1524, 'disputed', 'son of Musa (enwiki genealogy); Agish in the legacy list', '穆萨之子（英文维基世系）；既有列表作阿吉什', 'Agish', '阿吉什'),
        ('R014632', 'Shaykh-Mamay', '谢赫·马迈', 1541, 1549, 'probable', 'son of Musa; enwiki genealogy 1537–1549, ruwiki 1540s–1549; killed the Crimean khan (1523) as a mirza', '穆萨之子；英文维基世系作1537—1549年，俄文维基作1540年代—1549年；任米尔扎时杀克里米亚汗（1523年）', 'Mamay', '马迈'),
        ('R014633', 'Yusuf', '优素福', 1549, 1555, 'probable', 'son of Musa; anti-Muscovite; killed by Ismail\'s party (1555); ruwiki 1549–1554/1555', '穆萨之子；反莫斯科；为伊斯迈尔一派所杀（1555年）；俄文维基作1549—1554/1555年', '', ''),
        ('R014634', 'Ismail', '伊斯迈尔', 1555, 1563, 'probable', 'son of Musa; helped Moscow take Astrakhan (1554) and swore allegiance to Ivan IV (1557)', '穆萨之子；助莫斯科取阿斯特拉罕（1554年），向伊凡四世宣誓效忠（1557年）', '', ''),
        ('R014635', 'Din-Ahmad', '丁·艾哈迈德', 1563, 1578, 'probable', 'son of Ismail; legacy "Tin Ahmad 1564–1579"', '伊斯迈尔之子；既有数据作“廷·阿哈迈德1564—1579年”', 'Tin Ahmad', '廷·阿哈迈德'),
        ('R014636', 'Urus', '乌鲁斯', 1578, 1590, 'probable', 'son of Ismail; raided Muscovy with the Crimeans (1580–1581); killed by the Lesser Nogais (1590)', '伊斯迈尔之子；联合克里米亚劫掠莫斯科（1580—1581年）；为小诺盖所杀（1590年）', '', ''),
        ('R014637', 'Uraz-Muhammad', '乌拉兹·穆罕默德', 1590, 1598, 'probable', 'son of Din-Ahmad; legacy "Ur-Mamed 1590–1597"', '丁·艾哈迈德之子；既有数据作“乌尔·马迈德1590—1597年”', '', ''),
        ('R014638', 'Din-Muhammad', '丁·穆罕默德', 1598, 1600, 'probable', 'son of Din-Ahmad; legacy "Tin-Mamed 1597–1600"', '丁·艾哈迈德之子；既有数据作“廷·马迈德1597—1600年”', '', ''),
        ('R014639', 'Ishterek', '伊什捷列克', 1600, 1619, 'probable', 'son of Din-Ahmad, raised biy at Astrakhan at the mirzas\' request to Boris Godunov (1600); treated with the Porte, Poland and Persia; died 1619', '丁·艾哈迈德之子，应诸米尔扎向鲍里斯·戈杜诺夫之请于阿斯特拉罕立为比伊（1600年）；与高门、波兰及波斯交涉；卒于1619年', 'Isterek', '伊斯捷列克'),
        ('R014640', 'Kanay', '卡纳伊', 1622, 1634, 'probable', 'son of Din-Beg, the last biy; lost his authority in the 1630s and was held at Astrakhan (letters of 1637)', '丁伯克之子，末代比伊；1630年代失其权威，被拘于阿斯特拉罕（1637年书信）', '', '')]:
    R(NOG, rid, en, zh, s, e, BI, cert=cert, src=NS, lst=LN, x_en=xe, x_zh=xz, alt_en=alt, alt_zh=altz)
for en, zh, s, e, cert, xe, xz in [
        ('Hasan', '哈桑', 1504, 1508, 'probable', 'son of Waqqas (ruwiki; enwiki genealogy)', '瓦卡斯之子（俄文维基；英文维基世系）'),
        ('Alchagir', '阿尔查吉尔', 1508, 1516, 'disputed', 'son of Musa, rival of Shaykh-Muhammad (enwiki genealogy); ruwiki without dates', '穆萨之子，谢赫·穆罕默德之对手（英文维基世系）；俄文维基无年份'),
        ('Shaykh-Muhammad', '谢赫·穆罕默德', 1516, 1519, 'disputed', 'second tenure (enwiki genealogy); the Kazakh invasion (1519)', '第二次在任（英文维基世系）；哈萨克入侵（1519年）'),
        ('Sayyid-Ahmad', '赛义德·艾哈迈德', 1524, 1541, 'disputed', 'son of Musa; enwiki genealogy 1524–1541; ruwiki from the early 1530s to about 1540', '穆萨之子；英文维基世系作1524—1541年；俄文维基作1530年代初至约1540年'),
        ('Karakel-Muhammad', '卡拉克尔·穆罕默德', 1619, 1622, 'disputed', 'son of Uraz-Muhammad; ruwiki 1619–1622/1631; not in enwiki', '乌拉兹·穆罕默德之子；俄文维基作1619—1622/1631年；英文维基未载')]:
    R(NOG, None, en, zh, s, e, BI, cert=cert, src=NS, lst=LN, x_en=xe, x_zh=xz)

# --- Kalmyk Khanate (ruwiki "Калмыцкое ханство"; enwiki "Kalmyk Khanate", "Ayuka Khan")
LKL = ('ruwiki "Калмыцкое ханство"; enwiki "Kalmyk Khanate", "Ayuka Khan"', '俄文维基“卡尔梅克汗国”；英文维基“卡尔梅克汗国”“阿玉奇汗”')
KLS = RW + ';' + KIG_AYU
R(KAL, 'R015843', 'Kho Orluk', '和鄂尔勒克', 1630, 1644, TS, sp='circa', ep='exact', src=RW, lst=LKL, x_en='chief taishi of the Torghuts, who led the migration to the Volga; enwiki infobox 1633–1644; killed in Kabarda (1644)', x_zh='土尔扈特首席台吉，率部迁至伏尔加河；英文维基信息框作1633—1644年；战死于卡巴尔达（1644年）')
R(KAL, 'R015844', 'Shukhur Daichin', '书库尔岱青', 1644, 1661, TS, **EX, src=RW, lst=LKL, x_en='son of Kho Orluk; swore the first treaty of allegiance to the tsar (1655)', x_zh='和鄂尔勒克之子；首次向沙皇立誓（1655年）')
R(KAL, 'R015845', 'Monchak', '朋楚克', 1661, 1669, TS, cert='disputed', src=RW, lst=LKL, x_en='Puntsuk, son of Daichin; ruwiki 1661–1669; enwiki ("Ayuka Khan") to 1672', x_zh='朋楚克，岱青之子；俄文维基作1661—1669年；英文维基（“阿玉奇汗”）作至1672年', alt_en='Puntsuk', alt_zh='朋素克')
R(KAL, None, 'Ayuka', '阿玉奇', 1669, 1690, TS, cert='disputed', src=RW, lst=LKL, x_en='son of Monchak, chief taishi; enwiki from 1672', x_zh='朋楚克之子，首席台吉；英文维基作1672年起')
R(KAL, 'R015846', 'Ayuka Khan', '阿玉奇汗', 1690, 1724, KH, **EX, src=KLS, lst=LKL, x_en='khan by the Dalai Lama\'s grant of the title and seal (1690); his son Chakdor-Jab co-ruled from 1714; died 1724', x_zh='受达赖喇嘛授汗号与印（1690年）；其子查克都尔扎布1714年起共治；卒于1724年')

# --- Theodoro (enwiki "Principality of Theodoro"; ruwiki "Правители княжества Феодоро")
LT = ('enwiki "Principality of Theodoro"; ruwiki "Правители княжества Феодоро"', '英文维基“狄奥多罗公国”；俄文维基“狄奥多罗公国统治者”')
TS_ = WR + ';' + GER_THE
R(THE, None, 'Alexios I', '阿列克修斯一世', 1403, 1447, LO, cert='disputed', src=TS_, lst=LT, x_en='"most historians" date his arrival at Mangup to about 1403 (ruwiki); enwiki: on the throne by 1410/1411 at the latest; died 1444–1445 or 1447 (Spiridonov: 1455); his son John may never have reigned', x_zh='“多数史家”定其至曼古普约在1403年（俄文维基）；英文维基：最迟于1410/1411年在位；卒于1444—1445年或1447年（斯皮里多诺夫：1455年）；其子约翰或未曾在位')
R(THE, None, 'Olubei', '奥卢贝伊', 1447, 1458, LO, cert='disputed', src=TS_, lst=LT, x_en='son of Alexios I; enwiki c. 1447–c. 1458; ruwiki c. 1455–1465', x_zh='阿列克修斯一世之子；英文维基作约1447—约1458年；俄文维基作约1455—1465年')
R(THE, None, 'Isaac', '伊萨克', 1458, 1475, LO, cert='disputed', src=TS_, lst=LT, x_en='first named in 1465, possibly reigning from c. 1458; overthrown by Alexander with Moldavian help (1475)', x_zh='1465年始见于记载，或自约1458年在位；为得摩尔多瓦之助之亚历山大所推翻（1475年）', alt_en='Saichus', alt_zh='赛库斯')
R(THE, None, 'Alexander', '亚历山大', 1475, 1475, LO, **EX, src=TS_, lst=LT, x_en='son of Olubei; defended Mangup in the Ottoman siege and was executed in Constantinople', x_zh='奥卢贝伊之子；于奥斯曼围城中守曼古普，被处死于君士坦丁堡')

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)
d.set_term('titles', 'title.taishi', note_en='Mongol tayishi, from the Chinese Grand Preceptor: the title of the Oirat leaders (Toghon, Esen), of the Kalmyk chief taishis before 1690 and of other great chiefs',
           note_zh='蒙古语“太师”，源自汉语官名：瓦剌首领（脱欢、也先）、1690年前卡尔梅克首席台吉及其他大首领之称号', source=W, reason='scope note (S222)')

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
T, F = 'true', 'false'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s or a), min(b, e or b)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else F, nen, nzh, cert, src)
            first = False
# Golden Horde (government type changes only at phase starts, V24)
A(GH, 'government_type', 'gov.mon.feudal', '', 0, 1359, T, 'Jochid khans over the princes\' uluses, the darughas and the Rus\' vassal princes holding the khan\'s yarlyk', '术赤系诸汗统辖诸王兀鲁思、达鲁花赤及持汗敕令之罗斯附庸王公', src=WR)
A(GH, 'government_type', 'gov.mon.dual', '', 1359, 1380, F, 'The Great Troubles: the beglerbeg Mamai ruled the west through khans of his choice (from 1361) while rival khans held Sarai', '大动乱：别克列别克马麦以自择之汗统治西部（1361年起），诸对立之汗据萨莱', src=WR)
A(GH, 'government_type', 'gov.mon.feudal', '', 1380, 1395, F, 'Tokhtamysh\'s restored khanate', '脱脱迷失恢复之汗国', src=W)
A(GH, 'government_type', 'gov.mon.dual', '', 1395, 1419, F, 'The beglerbeg Edigu ruled through khans of his choice (1396–1411, 1414–1419)', '别克列别克也迪古以自择之汗统治（1396—1411年、1414—1419年）', src=WR)
A(GH, 'government_type', 'gov.mon.feudal', '', 1419, 0, F, 'Rival Jochid khans, then the Great Horde\'s khans with the Manghit beglerbeg and the four karachi beys', '诸术赤系之汗相争，后为大帐汗偕曼吉特别克列别克与四卡拉齐伯克', src=R_)
A(GH, 'religion', 'rel.tengrism', 'official', 0, 1313, F, 'The Mongol khans\' traditional religion, with Berke and Töde Möngke Muslim and all faiths tolerated', '蒙古诸汗之传统宗教；别儿哥与脱脱蒙哥为穆斯林，各教并容', cert='disputed', src=W)
A(GH, 'religion', 'rel.sunni_islam', 'official', 1313, 0, T, 'Sunni Islam, the state religion from Öz Beg\'s accession (1313)', '逊尼派伊斯兰教，月即别即位（1313年）起为国教', src=WR + ';' + IRA_GH)
A(GH, 'language', 'lang.middle_mongol', 'official', 0, 0, F, 'Mongol, the language of the yarlyks with Turkic translations (Grigor\'ev)', '蒙古语，诸敕令之语言，附突厥语译本（格里戈里耶夫）', src=W)
A(GH, 'language', 'lang.cuman', 'official', 0, 0, T, 'Kipchak Turkic, the spoken language and from the 14th century the chancery language', '钦察突厥语，通用语，14世纪起为文书语言', src=W)
A(GH, 'ethnic_group', 'eth.mongol', 'ruling', 0, 0, T, 'The Jochid house and the Mongol clans (Manghit, Kiyat, Qongrat), Turkicised over the 14th century', '术赤家族与蒙古诸氏族（曼吉特、乞颜、弘吉剌），14世纪中突厥化', src=WR)
A(GH, 'ethnic_group', 'eth.tatar', 'majority', 0, 0, F, 'The Kipchak Turkic nomads and the Volga and Crimean towns (the "Tatars" of the sources)', '钦察突厥游牧民及伏尔加与克里米亚诸城（史料所称“鞑靼”）', cert='disputed', src=W)
A(GH, 'capital', 'place.sarai', 'seat', 0, 0, T, 'Sarai: Old Sarai (Sarai Batu) and, from the 1330s, New Sarai; Hajji Tarkhan was the Great Horde\'s capital from the 1480s (EoRH)', '萨莱：旧萨莱（拔都萨莱），1330年代起新萨莱；1480年代起哈吉塔尔汗为大帐汗国之都（《俄国史百科全书》）', src=WR)
# Kazan
A(KAZ, 'government_type', 'gov.mon.feudal', '', 0, 0, T, 'Chinggisid khans with the four karachi beys (Shirin, Barin, Argyn, Kipchak) and the divan; the nobles often chose the khan', '成吉思汗系之汗偕四卡拉齐伯克（希林、巴林、阿尔贡、钦察）与迪万；汗常由贵族推立', src=WR)
A(KAZ, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Sunni Islam (Hanafi), the state religion; the Chuvash, Mari and Udmurt kept their own faiths', '逊尼派伊斯兰教（哈乃斐派），国教；楚瓦什、马里与乌德穆尔特人保有本族信仰', src=W)
A(KAZ, 'language', 'lang.chagatai_turkic', 'official', 0, 0, T, 'The literary Turki of the Volga (Old Tatar), close to Chagatai, of the khans\' charters and poets', '伏尔加之书面突厥语（古鞑靼语），近于察合台语，为诸汗敕书与诗人所用', cert='disputed', src=W)
A(KAZ, 'ethnic_group', 'eth.tatar', 'ruling', 0, 0, T, 'The Tatar (Bulgar and Kipchak) nobility and the khans\' court', '鞑靼（保加尔与钦察）贵族及汗廷', src=W)
A(KAZ, 'capital', 'place.kazan', 'seat', 0, 0, T, 'Kazan', '喀山', src=WR)
# Crimea
A(CRI, 'government_type', 'gov.mon.feudal', '', 0, 0, T, 'Giray khans with the kalga, the nureddin, the four karachi beys (Şirin, Barın, Arğın, Qıpçaq) and the divan; from 1475 confirmed by the Porte', '格来家族之汗偕卡尔加、努尔丁、四卡拉齐伯克（希林、巴林、阿尔贡、钦察）与迪万；1475年起经高门确认', src=WR)
A(CRI, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）', src=W)
A(CRI, 'language', 'lang.crimean_tatar', 'official', 0, 0, T, 'Crimean Tatar, with Ottoman Turkish in the chancery from the 16th century', '克里米亚鞑靼语，16世纪起文书兼用奥斯曼土耳其语', src=W)
A(CRI, 'ethnic_group', 'eth.crimean_tatar', 'ruling', 0, 0, T, 'Crimean Tatars', '克里米亚鞑靼人', src=W)
A(CRI, 'ethnic_group', 'eth.nogai', 'major', 0, 0, F, 'The Nogai hordes of the steppe north of the Crimea (Budjak, Yedisan, Jamboyluk, Yedichkul)', '克里米亚以北草原之诺盖诸帐（布贾克、叶迪桑、詹博伊卢克、叶迪奇库尔）', cert='disputed', src=W)
A(CRI, 'capital', 'place.chufut_kale', 'seat', 0, 1532, F, 'Qırq Yer and Salaçıq, the seat of Hacı Giray and Meñli Giray', '克尔克耶尔与萨拉奇克，哈吉·格来与明里·格来之驻地', cert='disputed', src=W)
A(CRI, 'capital', 'place.bakhchysarai', 'seat', 1532, 0, T, 'Bakhchysarai, founded by Sahib Giray (1532)', '巴赫奇萨赖，萨希卜·格来所建（1532年）', src=WR)
# Astrakhan
A(AST, 'government_type', 'gov.mon.feudal', '', 0, 0, T, 'Tuqa-Timurid khans with the beys and mirzas', '秃花帖木儿系之汗偕诸伯克与米尔扎', src=WR)
A(AST, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Sunni Islam', '逊尼派伊斯兰教', src=W)
A(AST, 'language', 'lang.chagatai_turkic', 'official', 0, 0, T, 'The literary Turki of the khanate (Old Tatar)', '汗国之书面突厥语（古鞑靼语）', cert='disputed', src=R_)
A(AST, 'ethnic_group', 'eth.tatar', 'ruling', 0, 0, T, 'Astrakhan Tatars', '阿斯特拉罕鞑靼人', src=WR)
A(AST, 'ethnic_group', 'eth.nogai', 'major', 0, 0, F, 'Nogais of the steppe west of the Volga', '伏尔加河以西草原之诺盖人', cert='disputed', src=W)
A(AST, 'capital', 'place.xacitarxan', 'seat', 0, 0, T, 'Hajji Tarkhan (Xacitarxan), on the right bank of the Volga about 12 km north of modern Astrakhan', '哈吉塔尔汗，在伏尔加河右岸，今阿斯特拉罕以北约12公里', src=WR)
# Nogai
A(NOG, 'government_type', 'gov.confed.tribal', '', 0, 0, T, 'The biy of the Edigu house with the nureddin and the keikuvat over the self-governing uluses of the mirzas', '也迪古家族之比伊偕努尔丁与凯库瓦特统辖诸米尔扎自治之兀鲁思', src=WR)
A(NOG, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Sunni Islam (Hanafi), without centralised religious institutions', '逊尼派伊斯兰教（哈乃斐派），无集中之宗教机构', src=WR)
A(NOG, 'language', 'lang.nogai', 'official', 0, 0, T, 'Nogai (Kipchak Turkic)', '诺盖语（钦察突厥语）', src=W)
A(NOG, 'ethnic_group', 'eth.nogai', 'ruling', 0, 0, T, 'Nogais (the Manghit and allied tribes)', '诺盖人（曼吉特及其盟部）', src=WR)
A(NOG, 'capital', 'place.saray_juk', 'seat', 0, 1581, T, 'Saray-Jük on the Yaik, the biys\' winter seat until the Cossacks destroyed it (1581)', '亚伊克河畔之萨莱楚克，比伊之冬营，至哥萨克毁之（1581年）', src=WR)
# Kalmyk
A(KAL, 'government_type', 'gov.confed.tribal', '', 0, 0, T, 'The chief taishi (khan from 1690) of the Torghut house over the noyons\' uluses, with the zargo court under the Mongol–Oirat Code', '土尔扈特家族之首席台吉（1690年起为汗）统辖诸诺颜之兀鲁思，依《蒙古—卫拉特法典》设扎尔固法庭', src=WR)
A(KAL, 'religion', 'rel.vajrayana_buddhism', 'official', 0, 0, T, 'Tibetan Buddhism (Gelug and Karma Kagyu)', '藏传佛教（格鲁派与噶玛噶举派）', src=WR)
A(KAL, 'language', 'lang.oirat', 'official', 0, 0, T, 'Oirat (Kalmyk), written in the Clear Script', '卫拉特语（卡尔梅克语），以托忒文书写', src=WR)
A(KAL, 'ethnic_group', 'eth.oirats', 'ruling', 0, 0, T, 'Oirats (Torghuts, Dörbets, Khoshuts), called Kalmyks by their neighbours', '卫拉特人（土尔扈特、杜尔伯特、和硕特），邻族称之为卡尔梅克', src=WR)
# Theodoro
A(THE, 'government_type', 'gov.mon.absolute', '', 0, 0, T, 'Hereditary lords (authentes) of Theodoro', '狄奥多罗之世袭领主', src=WR)
A(THE, 'religion', 'rel.eastern_orthodoxy', 'official', 0, 0, T, 'Eastern Orthodoxy (the metropolis of Gothia)', '东正教（哥特亚都主教区）', src=W)
A(THE, 'language', 'lang.ancient_greek', 'official', 0, 0, T, 'Medieval Greek, the language of the inscriptions and the court; Crimean Gothic and Kipchak were also spoken', '中古希腊语，铭文与宫廷之语言；亦通行克里米亚哥特语与钦察语', src=W)
A(THE, 'ethnic_group', 'eth.greek', 'ruling', 0, 0, T, 'Greek-speaking lords and townsmen; the house\'s origin is disputed (Greek, Armenian or Circassian), and the population included Goths and Alans', '说希腊语之领主与市民；家族出身有争议（希腊、亚美尼亚或切尔克斯），居民含哥特人与阿兰人', cert='disputed', src=WR)
A(THE, 'capital', 'place.mangup', 'seat', 0, 0, T, 'Mangup (Doros, Theodoro)', '曼古普（多罗斯，狄奥多罗）', src=WR)
d.delete_term('places', 'place.pokrovskaya', reason='left unused: the Kalmyk khans had no fixed capital in 1630–1724 (their residence moved with the uluses; enwiki infobox: Ayuka\'s residence from 1697) (V12) (S222)', source=W)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh, psrc=W, pen=EPOP[0], pzh=EPOP[1]):
    return (a, ay, am, asrc, ac, p, py, 'estimate', psrc, 'disputed', aen + ' ' + pen, azh + pzh)
def E(a, ay, p, aen, azh, src=W, **kw):
    return M(a, ay, 'estimate', src, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh, **kw)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable', **kw):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh, **kw)
KPOP = ('Population: estimate (the enwiki infobox gives 450,000 in the mid-16th century).', '人口：估计（英文维基信息框作16世纪中叶45万）。')
MEAS = {
    GH: [G(4934, 1295, 5, 'Golden Horde', '1294–1304', 'With the eastern wing.', '含东翼。'),
         G(4925.7, 1320, 6, 'Golden Horde', '1314–1325'),
         G(4906.1, 1348, 5.5, 'Golden Horde', '1344–1351', '', '', pen='Population: estimate (order of magnitude; the Black Death struck the Horde in 1346).', pzh='人口：估计（数量级；1346年黑死病袭汗国）。'),
         G(1828.7, 1370, 3.5, 'Blue Horde', '1363–1374', 'The western wing; the White Horde (P01789) is apart.', '西翼；白帐（P01789）另计。'),
         G(4416.2, 1390, 4.5, 'Golden Horde', '1385–1394'),
         G(1529, 1410, 2.5, 'Golden Horde', '1402–1430', 'After Timur\'s sack of Sarai (1395).', '帖木儿攻破萨莱（1395年）后。'),
         G(1407.2, 1445, 2, 'Golden Horde', '1440–1449'),
         G(550.5, 1480, 0.6, 'Golden Horde', '1468–1501', 'The Great Horde.', '大帐汗国。')],
    KAZ: [G(170.7, 1445, 0.35, 'Khanate of Kazan', '1440–1449', pen=KPOP[0], pzh=KPOP[1]),
          G(170.7, 1475, 0.4, 'Khanate of Kazan', '1450–1491', pen=KPOP[0], pzh=KPOP[1]),
          G(172.5, 1510, 0.42, 'Khanate of Kazan', '1502–1546', pen=KPOP[0], pzh=KPOP[1]),
          G(172.5, 1525, 0.44, 'Khanate of Kazan', '1502–1546', pen=KPOP[0], pzh=KPOP[1]),
          G(172.5, 1548, 0.45, 'Khanate of Kazan', '1547–1551', pen=KPOP[0], pzh=KPOP[1])],
    CRI: [G(222.8, 1460, 0.3, 'Crimean Khanate', '1450–1467'),
          G(136.9, 1510, 0.4, 'Crimean Khanate', '1507–1551', 'Cliopatria draws the Nogai steppe apart from the khanate after 1467.', 'Cliopatria于1467年后将诺盖草原另绘。'),
          G(136.8, 1560, 0.45, 'Crimean Khanate', '1552–1571'),
          G(59.3, 1620, 0.5, 'Crimean Khanate', '1595–1647', 'The peninsula and its approaches only; the Nogai hordes under the khan are drawn apart (§7b: vassal steppe not counted).', '仅半岛及其外围；汗治下之诺盖诸帐另绘（§7b：附庸草原不计）。'),
          G(59.1, 1675, 0.55, 'Crimean Khanate', '1673–1682'),
          G(59.2, 1720, 0.45, 'Crimean Khanate', '1687–1737'),
          G(123.4, 1776, 0.4, 'Crimean Khanate', '1775–1780')],
    AST: [G(162.6, 1515, 0.05, 'Astrakhan Khanate', '1502–1555', '', '', pen='Population: estimate (ruwiki gives 15,000–20,000 Astrakhan Tatars and Nogais).', pzh='人口：估计（俄文维基作阿斯特拉罕鞑靼人与诺盖人1.5—2万）。'),
          G(162.6, 1545, 0.04, 'Astrakhan Khanate', '1502–1555', '', '', pen='Population: estimate (ruwiki gives 15,000–20,000 Astrakhan Tatars and Nogais).', pzh='人口：估计（俄文维基作阿斯特拉罕鞑靼人与诺盖人1.5—2万）。')],
    NOG: [G(704.3, 1490, 0.5, 'Nogai Horde', '1468–1501'),
          G(439.5, 1540, 0.45, 'Nogai Horde', '1521–1555'),
          G(438.3, 1560, 0.3, 'Nogai Horde', '1556–1563', 'The Great Nogai Horde; the Lesser Horde is drawn as "Small Horde" (from 1564).', '大诺盖帐；小诺盖帐另绘为“Small Horde”（1564年起）。'),
          E(250, 1615, 0.08, 'the Great Nogais between the Volga and the Yaik before the Kalmyk conquest (no Cliopatria polygon after 1563).', '卡尔梅克征服前伏尔加河与亚伊克河之间之大诺盖（1563年后无Cliopatria多边形）。',
            pen='Population: estimate (ruwiki: no more than 80,000 Nogais beyond the Volga when the Kalmyks came).', pzh='人口：估计（俄文维基：卡尔梅克人到来时伏尔加河以东诺盖人不超过8万）。')],
    KAL: [G(163, 1645, 0.15, 'Kalmyk Khanate', '1636–1737'),
          G(163, 1675, 0.2, 'Kalmyk Khanate', '1636–1737'),
          G(163, 1710, 0.27, 'Kalmyk Khanate', '1636–1737')],
    THE: [G(0.7, 1425, 0.03, 'Principality of Theodoro', '1375–1467', 'With the coast from the 1420s the principality was larger than the polygon.', '1420年代起兼有沿岸，公国大于此多边形。', cert='disputed'),
          G(0.7, 1460, 0.035, 'Principality of Theodoro', '1375–1467', '', '', cert='disputed')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
GRADED = LEG + ADDS
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Toqta\'s war with Nogai', '脱脱与那海之战', 'evt.civil_war', 1297, 1299, [(GH, 'party', 'phase')],
     'Toqta broke with the kingmaker Nogai, lost at the Don (1297) and destroyed him at Kukanlyk (1299); Nogai was killed and his sons\' realm in the west was taken over (1300–1301).', '脱脱与拥立者那海决裂，败于顿河（1297年），于库坎雷克歼之（1299年）；那海被杀，其诸子于西部之领地被收（1300—1301年）。', {}),
    ('Islamisation under Öz Beg Khan', '月即别汗推行伊斯兰化', 'evt.conversion', 1313, 1313, [(GH, 'party', '')],
     'Öz Beg, a Muslim, made Islam the state religion at his accession and purged the princes who resisted (1313).', '穆斯林月即别即位时以伊斯兰教为国教，并清洗抗拒之诸王（1313年）。', dict(source='enwiki;' + IRA_GH)),
    ('Succession of Tini Beg and Jani Beg', '迪尼别与扎尼别之继位', 'evt.succession', 1341, 1342, [(GH, 'party', 'phase')],
     'After Öz Beg\'s death his son Tini Beg reigned briefly and was killed by his brother Jani Beg (1342).', '月即别卒后其子迪尼别短暂在位，为其弟扎尼别所杀（1342年）。', {}),
    ('Siege of Caffa (1346)', '卡法之围（1346年）', 'evt.siege', 1346, 1346, [(GH, 'party', ''), (GEN, 'party', '')],
     'Jani Beg\'s army besieged Genoese Caffa and withdrew when plague broke out among it; the Black Death spread from the Crimea to the Mediterranean.', '扎尼别之军围热那亚之卡法，军中瘟疫爆发而退；黑死病自克里米亚传至地中海。', {}),
    ('Murder of Berdi Beg', '别儿迪别遇刺', 'evt.assassination', 1359, 1359, [(GH, 'party', 'phase')],
     'Berdi Beg was murdered in 1359, the last khan of Batu\'s line; the Great Troubles followed (Iranica).', '别儿迪别于1359年遇刺，为拔都系末代之汗；大动乱随之而起（《伊朗百科全书》）。', dict(source='enwiki;' + IRA_GH)),
    ('Battle of Blue Waters', '蓝水之战', 'evt.battle', 1362, 1362, [(GH, 'party', ''), (LIT, 'party', '')],
     'Algirdas of Lithuania defeated three Tatar princes of the Horde\'s western lands on the Syniukha (1362 or 1363) and took Kiev and Podolia.', '立陶宛的阿尔吉尔达斯于锡纽哈河击败汗国西部之三名鞑靼王公（1362或1363年），取基辅与波多利亚。', dict(certainty='disputed')),
    ('Battle of Kulikovo', '库利科沃之战', 'evt.battle', 1380, 1380, [(GH, 'party', 'phase'), (MOS, 'party', '')],
     'Dmitry Donskoy defeated Mamai on Kulikovo Field (8 September 1380); Tokhtamysh then overthrew Mamai and reunited the Horde.', '德米特里·顿斯科伊于库利科沃原野击败马麦（1380年9月8日）；脱脱迷失旋推翻马麦，重新统一汗国。', {}),
    ('Siege of Moscow (1382)', '莫斯科之围（1382年）', 'evt.siege', 1382, 1382, [(GH, 'party', ''), (MOS, 'party', '')],
     'Tokhtamysh took and burned Moscow (26 August 1382) and restored the Horde\'s tribute over the Rus\' princes.', '脱脱迷失攻取并焚毁莫斯科（1382年8月26日），恢复汗国对罗斯诸王公之贡赋。', {}),
    ('Siege of Moscow (1408)', '莫斯科之围（1408年）', 'evt.siege', 1408, 1408, [(GH, 'party', ''), (MOS, 'party', '')],
     'Edigu ravaged the Muscovite lands and besieged Moscow (December 1408) until he was recalled by a revolt in the Horde.', '也迪古蹂躏莫斯科诸地并围莫斯科（1408年12月），至汗国内乱召之返。', {}),
    ('Edigu\'s war with the sons of Tokhtamysh', '也迪古与脱脱迷失诸子之战', 'evt.civil_war', 1419, 1419, [(GH, 'party', 'phase')],
     'Edigu was killed in 1419 fighting Tokhtamysh\'s son Qadir Berdi, who also fell; the khans of the next decades contended without a dominant beglerbeg.', '也迪古于1419年与脱脱迷失之子合迪儿别儿迪交战而死，后者亦阵亡；此后数十年诸汗相争，无专权之别克列别克。', {}),
    ('Ulugh Muhammad\'s seizure of Kazan', '兀鲁黑·穆罕默德夺取喀山', 'evt.invasion', 1438, 1438, [(KAZ, 'party', 'start'), (GH, 'affected', '')],
     'Driven from the Golden Horde, Ulugh Muhammad defeated the Muscovites at Belyov (1437) and established himself at Kazan (1438).', '被逐出金帐汗国之兀鲁黑·穆罕默德于别廖夫击败莫斯科军（1437年），立足于喀山（1438年）。', dict(source='enwiki;ruwiki;' + RUS_KAZ)),
    ('Hacı Giray\'s establishment in the Crimea', '哈吉·格来立足于克里米亚', 'evt.independence', 1441, 1441, [(CRI, 'party', 'start'), (GH, 'affected', '')],
     'With Lithuanian support Hacı Giray made himself khan in the Crimea, independent of the Golden Horde (1441).', '哈吉·格来在立陶宛支持下自立为克里米亚汗，脱离金帐汗国（1441年）。', dict(source='enwiki;ruwiki', certainty='disputed')),
    ('Battle of Suzdal (1445)', '苏兹达尔之战（1445年）', 'evt.battle', 1445, 1445, [(KAZ, 'party', ''), (MOS, 'party', '')],
     'Ulugh Muhammad\'s sons defeated and captured Vasily II near Suzdal (7 July 1445), who was released for a heavy ransom.', '兀鲁黑·穆罕默德诸子于苏兹达尔附近击败并俘获瓦西里二世（1445年7月7日），后者以重金赎回。', {}),
    ('Succession of Küchük Muhammad\'s sons', '小穆罕默德诸子之继位', 'evt.succession', 1459, 1459, [(GH, 'party', 'phase')],
     'At Küchük Muhammad\'s death (1459) his young sons Mahmud and Ahmad succeeded and contended for the Great Horde.', '小穆罕默德卒（1459年），其幼子马哈木与阿合马继位，争夺大帐汗国。', dict(source='ruwiki')),
    ('Russo-Kazan War (1467–1469)', '俄国—喀山战争（1467—1469年）', 'evt.war', 1467, 1469, [(KAZ, 'party', 'phase'), (MOS, 'party', '')],
     'Ivan III backed the claim of Qasim of Kasimov against Ibrahim and then attacked Kazan; the war ended in a peace that returned Russian captives (1469).', '伊凡三世支持卡西莫夫的卡西姆对抗易卜拉欣，继而进攻喀山；战争以归还俄国俘虏之和约告终（1469年）。', {}),
    ('Ottoman conquest of Caffa and Mangup', '奥斯曼征服卡法与曼古普', 'evt.invasion', 1475, 1475, [(CRI, 'affected', 'phase'), (THE, 'party', 'end'), (OTT, 'party', ''), (GEN, 'affected', '')],
     'Gedik Ahmed Pasha took Caffa (6 June 1475) and, after a six-month siege, Mangup (December); the Crimean khan became an Ottoman vassal and the south coast an Ottoman sanjak.', '格迪克·艾哈迈德帕夏取卡法（1475年6月6日），围城六月后取曼古普（12月）；克里米亚汗成为奥斯曼藩属，南岸成为奥斯曼之桑贾克。', dict(source='enwiki;' + GER_THE + ';' + RUE_MAN)),
    ('Great Stand on the Ugra River', '乌格拉河对峙', 'evt.invasion', 1480, 1480, [(GH, 'party', ''), (MOS, 'party', ''), (NOG, 'party', 'start')],
     'Ahmad Khan\'s campaign against Ivan III ended in a standoff on the Ugra and his withdrawal (November 1480), with the Nogai Temir in his army; the end of the Horde\'s overlordship over Muscovy.', '阿合马汗征伊凡三世，于乌格拉河对峙后撤退（1480年11月），诺盖之帖木儿在其军中；汗国对莫斯科之宗主权终结。', {}),
    ('Muscovite capture of Kazan (1487)', '莫斯科攻取喀山（1487年）', 'evt.invasion', 1487, 1487, [(KAZ, 'party', 'end'), (MOS, 'party', '')],
     'Ivan III\'s army took Kazan (9 July 1487), deported Ilham and installed Muhammad Amin as Moscow\'s client.', '伊凡三世之军攻取喀山（1487年7月9日），流放伊勒哈姆，立穆罕默德·阿明为莫斯科之附庸。', {}),
    ('Crimean destruction of the Great Horde', '克里米亚灭大帐汗国', 'evt.invasion', 1502, 1502, [(GH, 'party', 'end'), (CRI, 'party', ''), (AST, 'affected', 'start')],
     'Meñli Giray defeated Sheikh Ahmad near the mouth of the Sula and took Sarai (June 1502), styling himself khan of the Great Horde; Hajji Tarkhan remained as the Horde\'s heir.', '明里·格来于苏拉河口附近击败谢赫·阿合马，取萨莱（1502年6月），自称大帐汗国之汗；哈吉塔尔汗遗为汗国之继承者。', dict(source='enwiki;ruwiki;' + EORH_AST)),
    ('Kazan revolt of 1505', '1505年喀山起事', 'evt.revolt', 1505, 1505, [(KAZ, 'party', 'start'), (MOS, 'affected', '')],
     'Muhammad Amin broke with Moscow, had the Russian merchants at the Kazan fair killed or captured and attacked Nizhny Novgorod (1505).', '穆罕默德·阿明与莫斯科决裂，于喀山集市杀俘俄商，并攻下诺夫哥罗德（1505年）。', {}),
    ('Battle of Arsk Field', '阿尔斯克原野之战', 'evt.battle', 1506, 1506, [(KAZ, 'party', ''), (MOS, 'party', '')],
     'The Kazan army destroyed Vasily III\'s besieging force before Kazan (May–June 1506).', '喀山军于城下歼灭瓦西里三世之围城部队（1506年5—6月）。', {}),
    ('Shah Ali\'s installation in Kazan (1518)', '沙阿·阿里于喀山即位（1518年）', 'evt.succession', 1518, 1518, [(KAZ, 'party', 'end'), (MOS, 'party', '')],
     'On Muhammad Amin\'s death Vasily III placed Shah Ali of Kasimov on the throne of Kazan with a Muscovite governor (1518–1519).', '穆罕默德·阿明卒，瓦西里三世立卡西莫夫的沙阿·阿里为喀山汗，并设莫斯科督军（1518—1519年）。', dict(source='enwiki;ruwiki;' + RUS_KAZ)),
    ('Crimean–Kazan raid on Moscow (1521)', '克里米亚—喀山袭击莫斯科（1521年）', 'evt.invasion', 1521, 1521, [(CRI, 'party', ''), (KAZ, 'party', 'start'), (MOS, 'party', '')],
     'Mehmed Giray of Crimea and his brother Sahib Giray, newly enthroned at Kazan, invaded Muscovy and reached the outskirts of Moscow (July 1521).', '克里米亚之穆罕默德·格来与新立于喀山之其弟萨希卜·格来入侵莫斯科公国，兵至莫斯科郊外（1521年7月）。', {}),
    ('Battle of Astrakhan (1523)', '阿斯特拉罕之战（1523年）', 'evt.battle', 1523, 1523, [(CRI, 'party', 'phase'), (NOG, 'party', ''), (AST, 'affected', '')],
     'After taking Hajji Tarkhan Mehmed Giray was surprised and killed with his son by the Nogai mirzas, who then ravaged the Crimea.', '穆罕默德·格来取哈吉塔尔汗后，为诺盖诸米尔扎突袭，与其子同被杀，诺盖人继而蹂躏克里米亚。', {}),
    ('Deposition of Safa Giray (1532)', '萨法·格来被废（1532年）', 'evt.coup', 1532, 1532, [(KAZ, 'party', 'end'), (MOS, 'affected', '')],
     'A faction of the Kazan nobles under Bulat Shirin and the princess Gowharshad deposed Safa Giray and received Jan Ali of Kasimov from Vasily III.', '布拉特·希林与公主高哈尔沙德一派喀山贵族废黜萨法·格来，自瓦西里三世处迎来卡西莫夫的扎恩·阿里。', dict(source='enwiki;ruwiki;' + RUS_KAZ)),
    ('Kazan coup of 1535', '1535年喀山政变', 'evt.coup', 1535, 1535, [(KAZ, 'party', 'start')],
     'The Kazan nobles overthrew Jan Ali (25 September 1535) and recalled Safa Giray, beginning a new war with Muscovy.', '喀山贵族推翻扎恩·阿里（1535年9月25日），召回萨法·格来，与莫斯科重开战端。', dict(source='enwiki;ruwiki')),
    ('Siege of Kazan (1552)', '喀山之围（1552年）', 'evt.siege', 1552, 1552, [(KAZ, 'party', 'end'), (MOS, 'party', '')],
     'Ivan IV besieged Kazan from August and took it by storm after mining the walls (2 October 1552).', '伊凡四世自8月围喀山，坑道炸城后强攻取之（1552年10月2日）。', {}),
    ('Russian capture of Astrakhan (1554)', '俄国攻取阿斯特拉罕（1554年）', 'evt.invasion', 1554, 1554, [(AST, 'party', 'end'), (MOS, 'party', ''), (NOG, 'party', '')],
     'A Russian army with Ismail\'s Nogais took Hajji Tarkhan (July 1554), drove out Yamghurchi and installed Dervish Ali as a tributary khan; the city was annexed in 1556.', '俄军偕伊斯迈尔之诺盖人取哈吉塔尔汗（1554年7月），逐亚姆古尔奇，立德尔维什·阿里为纳贡之汗；1556年并其城。', dict(source='enwiki;ruwiki')),
    ('Split of the Nogai Horde', '诺盖汗国之分裂', 'evt.partition', 1557, 1557, [(NOG, 'party', 'phase')],
     'After biy Ismail\'s oath to Ivan IV, Kazy Mirza led his ulus west to the Kuban and the Azov steppe as the Lesser Nogai Horde under Crimean suzerainty.', '比伊伊斯迈尔向伊凡四世宣誓后，卡济米尔扎率其兀鲁思西迁库班与亚速草原，成为处克里米亚宗主权下之小诺盖帐。', dict(source='ruwiki;enwiki')),
    ('Astrakhan expedition of 1569', '1569年阿斯特拉罕远征', 'evt.invasion', 1569, 1569, [(CRI, 'party', ''), (OTT, 'party', ''), (MOS, 'affected', '')],
     'An Ottoman army with Devlet Giray\'s Crimeans and the Lesser Nogais failed to take Astrakhan or dig a Don–Volga canal.', '奥斯曼军偕德夫列特·格来之克里米亚人与小诺盖未能攻取阿斯特拉罕，亦未能开凿顿河—伏尔加运河。', {}),
    ('Burning of Moscow (1571)', '焚毁莫斯科（1571年）', 'evt.invasion', 1571, 1571, [(CRI, 'party', ''), (NOG, 'party', ''), (MOS, 'party', '')],
     'Devlet Giray\'s Crimean and Nogai army burned Moscow outside the Kremlin (24 May 1571).', '德夫列特·格来之克里米亚与诺盖军焚毁克里姆林宫以外之莫斯科（1571年5月24日）。', {}),
    ('Battle of Molodi', '莫洛季之战', 'evt.battle', 1572, 1572, [(CRI, 'party', ''), (MOS, 'party', '')],
     'The Russian army under Vorotynsky defeated Devlet Giray\'s invasion south of Moscow (July–August 1572).', '沃罗特因斯基统率之俄军于莫斯科以南击败德夫列特·格来之入侵（1572年7—8月）。', {}),
    ('Ishterek\'s installation at Astrakhan', '伊什捷列克于阿斯特拉罕即位', 'evt.succession', 1600, 1600, [(NOG, 'party', 'phase'), (MOS, 'party', '')],
     'At the Nogai mirzas\' request Boris Godunov named Ishterek biy, and he was raised at Astrakhan (1600); his rivals began a civil war.', '应诺盖诸米尔扎之请，鲍里斯·戈杜诺夫立伊什捷列克为比伊，于阿斯特拉罕即位（1600年）；其对手遂起内战。', dict(source='ruwiki;enwiki')),
    ('Kalmyk migration to the Volga', '卡尔梅克迁至伏尔加河', 'evt.invasion', 1630, 1630, [(KAL, 'party', 'start'), (NOG, 'affected', '')],
     'Kho Orluk\'s Torghuts crossed the Emba and the Yaik and occupied the Nogai pastures between the Yaik and the Volga (1628–1630).', '和鄂尔勒克之土尔扈特人渡恩巴河与亚伊克河，占据亚伊克河与伏尔加河之间之诺盖牧地（1628—1630年）。', dict(start_precision='circa')),
    ('Kalmyk defeat of the Great Nogai Horde', '卡尔梅克击溃大诺盖帐', 'evt.invasion', 1634, 1634, [(NOG, 'party', 'end'), (KAL, 'party', '')],
     'The Kalmyks routed the Great Nogais, whose remnants crossed to the right bank of the Volga and joined the Lesser Horde (1632–1634).', '卡尔梅克人击溃大诺盖，其残部渡至伏尔加河右岸并入小诺盖帐（1632—1634年）。', dict(source='ruwiki;' + TRE_KAN)),
    ('Battle of Zhovti Vody', '黄水之战', 'evt.battle', 1648, 1648, [(CRI, 'party', 'phase'), (PLC, 'party', '')],
     'Khmelnytsky\'s Cossacks with Tugay Bey\'s Crimean Tatars destroyed the Polish vanguard (May 1648), the start of the Cossack–Crimean alliance.', '赫梅利尼茨基之哥萨克偕图盖伯克之克里米亚鞑靼人歼灭波兰前锋（1648年5月），哥萨克与克里米亚之同盟由此而始。', {}),
    ('Russian invasion of the Crimea (1736)', '俄国入侵克里米亚（1736年）', 'evt.invasion', 1736, 1736, [(CRI, 'party', ''), (MOS, 'party', '')],
     'Münnich stormed Perekop and burned Bakhchysarai (1736); Lacy\'s campaigns followed in 1737–1738.', '米尼赫攻破彼列科普，焚巴赫奇萨赖（1736年）；拉西继之于1737—1738年出征。', {}),
    ('Russian conquest of the Crimea (1771)', '俄国征服克里米亚（1771年）', 'evt.invasion', 1771, 1771, [(CRI, 'party', ''), (MOS, 'party', '')],
     'Dolgorukov\'s army took Perekop and occupied the Crimea (June–July 1771); under its pressure the beys elected Sahib II and allied with Russia at Karasubazar (1772).', '多尔戈鲁科夫之军取彼列科普，占领克里米亚（1771年6—7月）；诸伯克于其压力下选立萨希卜二世，并于卡拉苏巴扎尔与俄国结盟（1772年）。', dict(source='enwiki;' + PPU_CRI)),
    ('Russian installation of Şahin Giray', '俄国扶立沙欣·格来', 'evt.invasion', 1777, 1777, [(CRI, 'party', 'end'), (MOS, 'party', '')],
     'Russian troops brought Şahin Giray across the Kerch Strait (January 1777), drove out Devlet IV and suppressed the revolt against Şahin (1777–1778).', '俄军护送沙欣·格来渡刻赤海峡（1777年1月），逐走德夫列特四世，并镇压反沙欣之起事（1777—1778年）。', dict(source='enwiki;' + PPU_CRI)),
    ('Death of Ayuka Khan', '阿玉奇汗之死', 'evt.succession', 1724, 1724, [(KAL, 'party', 'end'), (MOS, 'party', '')],
     'After Ayuka\'s death the governor of Astrakhan, Volynsky, installed Tseren Donduk as viceroy, setting aside the Kalmyk succession (1724).', '阿玉奇卒后，阿斯特拉罕总督沃伦斯基立策凌敦多布为代理汗，搁置卡尔梅克之继承（1724年）。', {}),
    ('Theodoro–Genoese war (1433–1441)', '狄奥多罗—热那亚战争（1433—1441年）', 'evt.war', 1433, 1441, [(THE, 'party', ''), (GEN, 'party', '')],
     'Alexios backed a Greek rising in Cembalo (1433); the Genoese retook it (1434) but were destroyed by the Tatars, and the war over the coast ended with Theodoro holding Kalamita.', '阿列克修斯支持琴巴洛之希腊人起事（1433年）；热那亚人收复之（1434年），然为鞑靼人所歼，沿岸之争以狄奥多罗保有卡拉米塔告终。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E00578', GH, 'party', 'start', source=W)
d.link_event('E03447', CRI, 'affected', 'phase', source=W)
d.link_event('E02619', NOG, 'party', '', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
d.add_exclusion(region_id=EE, start_precision='circa', end_precision='circa', name_en='Lesser Nogai Horde (Kazyev ulus) and the western Nogai hordes',
                name_zh='小诺盖帐（卡济兀鲁思）与西部诺盖诸帐', start=1557, end=1783, outcome='i5_v3', related_polity_id=CRI, source='ruwiki;enwiki;' + CLIO,
                reason_en='Tested (S217 C075; D6 a): Kazy Mirza\'s ulus, which left the Great Nogai Horde for the Kuban and the Azov steppe in 1557, and the hordes it gave rise to '
                          '(Budjak from the 1620s; Yedisan, Jamboyluk and Yedichkul, settled north of the Black Sea by the Ottomans in 1728) stood under the suzerainty of the Crimean khan and '
                          'the Porte (ruwiki "Малые Ногаи", after Trepavlov): they had no succession of their own after Kazy\'s death (1577), their mirzas served in the khan\'s and the '
                          'sultan\'s campaigns (Astrakhan 1569, Moscow 1571–1572) and their feuds with the Great Nogais and the Kalmyks were not a state\'s own wars; they accepted Russian '
                          'protection in 1770 and swore allegiance to Russia in 1783. Cliopatria\'s "Small Horde" (1564–1737) carries the Nogai Horde\'s QID. Under D6 b Kazy\'s ulus is '
                          'added for 1557–1577 (S222)',
                reason_zh='经检验（S217 C075；D6 a）：卡济米尔扎之兀鲁思于1557年离大诺盖帐迁往库班与亚速草原，及由之所生诸帐（1620年代起之布贾克；1728年奥斯曼迁至黑海以北之叶迪桑、詹博伊卢克与叶迪奇库尔）'
                          '皆处克里米亚汗与高门之宗主权下（俄文维基“小诺盖”，据特列帕夫洛夫）：卡济卒（1577年）后无自身之继承，诸米尔扎从汗与苏丹出征（1569年阿斯特拉罕，1571—1572年莫斯科），'
                          '其与大诺盖及卡尔梅克之争斗非国家自身之战争；1770年接受俄国保护，1783年宣誓效忠俄国。Cliopatria之“Small Horde”（1564—1737年）用诺盖汗国之QID。依D6 b则卡济之兀鲁思作为1557—1577年之政权增补（S222）')

# ------------------------------------------------------------------ 8. administrations (W10): dependency gaps and the years after each end
for s, e, en, zh, nen, nzh in [(1487, 1505, 'Kazan under Muscovite protection (1487–1505)', '莫斯科保护下之喀山（1487—1505年）',
                                'Ivan III and Vasily III named and removed the khans while the Kazan beys kept the administration (the dependency gap of P00716).', '伊凡三世与瓦西里三世立废诸汗，喀山诸伯克仍掌行政（P00716之依附中断）。'),
                               (1518, 1521, 'Kazan under Muscovite protection (1518–1521)', '莫斯科保护下之喀山（1518—1521年）',
                                'Shah Ali of Kasimov, installed by Vasily III, with a Muscovite governor (the dependency gap of P00716).', '瓦西里三世所立之卡西莫夫的沙阿·阿里，旁有莫斯科督军（P00716之依附中断）。'),
                               (1532, 1535, 'Kazan under Muscovite protection (1532–1535)', '莫斯科保护下之喀山（1532—1535年）',
                                'Jan Ali of Kasimov, given by Vasily III, under Russian suzerainty (the dependency gap of P00716; D2 a).', '瓦西里三世所予之卡西莫夫的扎恩·阿里，处俄国宗主权下（P00716之依附中断；D2 a）。')]:
    d.add_administration(name_en=en, name_zh=zh, type='protectorate', start=s, end=e, admin_polity_ids=MOS, native_polity_id=KAZ, present_day_codes='RUS',
                         certainty='probable', source=W + ';' + RUS_KAZ, note_en=nen, note_zh=nzh)
d.add_administration(name_en='Astrakhan under Dervish Ali, Russia\'s client (1554–1556)', name_zh='俄国附庸德尔维什·阿里治下之阿斯特拉罕（1554—1556年）', type='client_state',
                     start=1554, end=1556, admin_polity_ids=MOS, present_day_codes='RUS', certainty='probable', source=WR,
                     note_en='The tributary khan installed by the Russian army; annexed in 1556 when he fled to Azov.', note_zh='俄军所立之纳贡之汗；1556年其奔亚速，遂被吞并。')
d.add_administration(name_en='Crimean Khanate under Russian control (1777–1783)', name_zh='俄国控制下之克里米亚汗国（1777—1783年）', type='client_state',
                     start=1777, end=1783, admin_polity_ids=MOS, present_day_codes='UKR', certainty='probable', source=W + ';' + PPU_CRI,
                     note_en='Şahin Giray, installed and kept in power by Russian troops; annexed by Catherine II\'s manifesto of 19 April 1783 (D3 a).', note_zh='俄军扶立并维持之沙欣·格来；1783年4月19日叶卡捷琳娜二世诏书吞并（D3 a）。')
d.add_administration(name_en='Kalmyk Khanate under Russian appointees (1724–1771)', name_zh='俄国任命者治下之卡尔梅克汗国（1724—1771年）', type='client_state',
                     start=1724, end=1771, admin_polity_ids=MOS, present_day_codes='RUS', certainty='probable', source=WR,
                     note_en='Viceroys and khans appointed by the Russian government (Tseren Donduk, Donduk Ombo, Donduk Dashi, Ubashi) until the exodus of 1771 and the abolition of the khanate.', note_zh='俄国政府任命之代理汗与汗（策凌敦多布、敦多克鄂木布、敦多克达什、渥巴锡），至1771年东迁与汗国之废除。')

# ------------------------------------------------------------------ 9. relations
d.delete_relation(AST, GH, 'split_from', '1466', reason='the khanate starts in 1502 (D1 a)', source=W + ';' + EORH_AST)
REL = [(AST, GH, 'split_from', 1502, '', 'Hajji Tarkhan, a seat of the Great Horde\'s khans, remained as its heir when the Crimeans destroyed the Horde (D1 a).', '大帐汗国诸汗驻地之一哈吉塔尔汗，于克里米亚灭汗国时遗为其继承者（D1 a）。', 'disputed'),
       (THE, GH, 'vassal_of', 1403, 1441, 'Tribute to the Horde\'s khans (enwiki: "paying an annual tribute as vassals").', '向金帐汗国诸汗纳贡（英文维基：“作为附庸每年纳贡”）。', 'disputed'),
       (THE, CRI, 'vassal_of', 1441, 1475, 'Tribute to the Crimean khans; Hacı Giray\'s representative may have placed Olubei on the throne (ruwiki).', '向克里米亚诸汗纳贡；哈吉·格来之代表或曾扶立奥卢贝伊（俄文维基）。', 'disputed'),
       (THE, OTT, 'merged_into', 1475, '', 'Conquered by Gedik Ahmed Pasha; Mangup became an Ottoman kadılık.', '为格迪克·艾哈迈德帕夏所征服；曼古普成为奥斯曼之卡迪辖区。', 'probable'),
       (NOG, MOS, 'vassal_of', 1600, 1634, 'From Ishterek the biys were raised at Astrakhan with the tsar\'s assent, a choice within the house (investiture, I5).', '自伊什捷列克起诸比伊经沙皇同意于阿斯特拉罕即位，属家族内之择立（授职，I5）。', 'disputed')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(GH, 'Golden Horde', 'same', 'Q79965', 'Snapshots 1294–1501 (4,934 down to 550.5 thousand km²) and 1547–1695 (later steppe polygons under this name); the data has 1260–1502 (date_check: start 34 years late; the polygons after 1501 are not the Horde)',
   '快照1294—1501年（4,934降至550.5千平方公里）及1547—1695年（此名下之后期草原多边形）；本数据为1260—1502年（date_check：起始晚34年；1501年后之多边形非本汗国）')
CW(GH, 'Blue Horde', 'part', 'Q644979', 'The western wing, snapshots 1363–1449 (1,828.7 thousand km² to 1401, then 18.9); part of this polity (S217 C046)', '西翼，快照1363—1449年（至1401年为1,828.7千平方公里，后为18.9）；本政权之一部（S217 C046）')
CW(GH, '(Allegiance of Golden Horde to Yuan Dynasty)', 'composite', '', 'Composite of the Golden Horde and the Yuan, snapshots 1294–1362', '金帐汗国与元朝之组合，快照1294—1362年')
CW(GH, '(Alliance between Golden Horde and Timurid Empire)', 'composite', '', 'Composite of the Golden Horde and the Timurid Empire (P00666), snapshots 1385–1401', '金帐汗国与帖木儿帝国（P00666）之组合，快照1385—1401年')
CW(KAZ, 'Khanate of Kazan', 'same', 'Q186537', 'Snapshots 1440–1551 (170.2–172.5 thousand km²); the data has 1438–1487, 1505–1518, 1521–1532 and 1535–1552 (the dependency gaps are drawn)', '快照1440—1551年（170.2至172.5千平方公里）；本数据为1438—1487、1505—1518、1521—1532与1535—1552年（依附中断期间仍绘）')
CW(CRI, 'Crimean Khanate', 'same', 'Q160440', 'Snapshots 1450–1782 (222.8 down to 58.9 thousand km² and 123.4 after 1774); the data has 1441–1777 (D3 a; date_check: Cliopatria ends at the annexation)', '快照1450—1782年（222.8降至58.9千平方公里，1774年后为123.4）；本数据为1441—1777年（D3 a；date_check：Cliopatria止于吞并）')
CW(AST, 'Astrakhan Khanate', 'same', 'Q210163', 'Snapshots 1468–1555 (160.9–162.6 thousand km²) and 1642–1768 (a later polygon under this name); the data has 1502–1554 (D1 a; date_check)', '快照1468—1555年（160.9至162.6千平方公里）及1642—1768年（此名下之后期多边形）；本数据为1502—1554年（D1 a；date_check）')
CW(NOG, 'Nogai Horde', 'same', 'Q631210', 'Snapshots 1450–1563 (704.4 down to 438.3 thousand km²); the data has c. 1480–1634 (date_check: Cliopatria starts 30 years earlier and ends 71 years earlier)', '快照1450—1563年（704.4降至438.3千平方公里）；本数据为约1480—1634年（date_check：Cliopatria始于早30年，止于早71年）')
CW(KAL, 'Kalmyk Khanate', 'same', 'Q4210248', 'Snapshots 1632–1771 (58.3, then 163.0–175.3 thousand km²); the data has c. 1630–1724 (date_check: Cliopatria runs to the exodus of 1771, the nominal end)', '快照1632—1771年（58.3，后为163.0至175.3千平方公里）；本数据为约1630—1724年（date_check：Cliopatria延至1771年东迁，即名义终止）')
CW(THE, 'Principality of Theodoro', 'same', 'Q874954', 'Snapshots 1333–1474 (1.3 then 0.7 thousand km²); the data has c. 1403–1475 (D5 a; date_check: Cliopatria starts 70 years earlier)', '快照1333—1474年（1.3后为0.7千平方公里）；本数据为约1403—1475年（D5 a；date_check：Cliopatria早70年起始）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #20 Roman Empire
#     for the upper bound; the Mongol successor khanates (Chagatai, Ilkhanate, White Horde: G05–G06) and the Rus' principalities and Lithuania (S218–S221) for the regional scale.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
NS_ = g('C', 'No public provision beyond customary nomad obligations.', '除游牧习惯义务外无公共保障。')
WQ = g('C', 'Waqf charity only.', '仅有瓦合甫之慈善。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
RT = {}
RT[GH] = [CC(g('B', 'Tribute from Rus\'; Sarai and the Volga trade.', '罗斯之贡赋；萨莱与伏尔加贸易。'), g('A', 'Held the Ilkhans at the Caucasus; raids on Poland and Hungary.', '于高加索阻遏伊儿汗；劫掠波兰与匈牙利。'), g('B', 'Berke\'s Islam; Mamluk embassies.', '别儿哥之伊斯兰教；马穆鲁克使节。'), TC,
              g('B', 'Yarlyk system, censuses and darughas over Rus\'.', '对罗斯之敕令制度、户口调查与达鲁花赤。'), NS_),
          CC(g('A', 'Peak of the Silk Road trade through Sarai, Urgench and Caffa; silver dirhams.', '经萨莱、玉龙杰赤与卡法之丝路贸易鼎盛；银迪尔汗。'), g('B', 'Defeated Nogai; wars with the Ilkhanate.', '击败那海；与伊儿汗国交战。'), g('B', 'Islamisation; New Sarai\'s mosques and madrasas.', '伊斯兰化；新萨莱之清真寺与经学院。'), TC,
              g('B', 'Öz Beg\'s centralised rule over Rus\' and the uluses.', '月即别对罗斯与诸兀鲁思之集权统治。'), WQ),
          CC(g('B', 'Trade hit by the Black Death (1346).', '贸易受黑死病（1346年）打击。'), g('B', 'Took Tabriz (1357).', '取大不里士（1357年）。'), g('B', 'Golden Horde architecture and coinage.', '金帐汗国之建筑与铸币。'), TC,
              g('B', 'Stable yarlyk system to 1357.', '至1357年敕令制度稳定。'), WQ),
          CC(g('C', 'Trade disrupted by the civil wars.', '贸易为内战所扰。'), g('C', 'Lost Kiev at Blue Waters (1362); defeat at Kulikovo (1380).', '于蓝水之战失基辅（1362年）；败于库利科沃（1380年）。'), OC, TC,
              g('D', 'Over twenty khans in twenty years; Mamai\'s puppets.', '二十年间二十余汗；马麦之傀儡。'), WQ),
          CC(g('B', 'Tribute restored after 1382.', '1382年后贡赋恢复。'), g('B', 'Sacked Moscow (1382); crushed by Timur (1391, 1395).', '攻破莫斯科（1382年）；为帖木儿所败（1391、1395年）。'), OC, TC,
              g('B', 'Reunited the wings under one khan.', '两翼复统于一汗。'), WQ),
          CC(g('C', 'Sarai sacked by Timur (1395).', '萨莱为帖木儿所破（1395年）。'), g('B', 'The Vorskla (1399); siege of Moscow (1408).', '沃尔斯克拉河之战（1399年）；围莫斯科（1408年）。'), OC, TC,
              g('C', 'Edigu\'s khans; constant coups.', '也迪古所立诸汗；政变不断。'), WQ),
          CC(g('C', 'Declining tribute and trade.', '贡赋与贸易衰退。'), g('C', 'Civil wars; Kazan and Crimea broke away.', '内战；喀山与克里米亚分立。'), OC, TC,
              g('D', 'Rival khans; secessions.', '诸汗相争；诸国分立。'), WQ),
          CC(g('C', 'Nomadic economy; tribute from Moscow ended.', '游牧经济；莫斯科之贡赋终止。'), g('C', 'The Ugra (1480); wars with Crimea lost.', '乌格拉河对峙（1480年）；对克里米亚诸战失利。'), OC, TC,
              g('C', 'Khan with beglerbeg and karachi beys.', '汗偕别克列别克与卡拉齐伯克。'), NS_)]
RT[KAZ] = [CC(g('B', 'Volga trade and the Kazan fair.', '伏尔加贸易与喀山集市。'), g('B', 'Captured Vasily II at Suzdal (1445).', '于苏兹达尔俘瓦西里二世（1445年）。'), OC, TC,
               g('B', 'Khans with the karachi beys and divan.', '汗偕卡拉齐伯克与迪万。'), WQ),
           CC(g('B', 'Volga trade; Bulgar farming.', '伏尔加贸易；保加尔农业。'), g('C', 'Lost the war of 1487.', '1487年之战失利。'), OC, TC,
              g('C', 'Succession strife; Moscow\'s interventions.', '继位之争；莫斯科之干预。'), WQ),
           CC(g('B', 'Kazan fair and the Volga trade.', '喀山集市与伏尔加贸易。'), g('B', 'Victory at Arsk Field (1506).', '阿尔斯克原野之胜（1506年）。'), g('B', 'Muhammad Amin\'s poetry.', '穆罕默德·阿明之诗作。'), TC,
              g('C', 'Khan with the beys.', '汗偕诸伯克。'), WQ),
           CC(g('B', 'Volga trade.', '伏尔加贸易。'), g('B', 'Raid on Moscow with Crimea (1521).', '联合克里米亚袭击莫斯科（1521年）。'), OC, TC,
              g('C', 'Factional nobility.', '贵族派系林立。'), WQ),
           CC(g('B', 'Trade and crafts; jewellery.', '贸易与手工业；珠宝。'), g('C', 'Fell to Ivan IV (1552).', '为伊凡四世所陷（1552年）。'), g('B', 'Kul Sharif\'s madrasa; Muhammadyar\'s poems.', '库尔·谢里夫之经学院；穆罕默迪亚尔之诗作。'), TC,
              g('C', 'Pro-Moscow and pro-Crimean factions.', '亲莫斯科与亲克里米亚两派。'), WQ)]
RT[CRI] = [CC(g('C', 'Pastoralism and the Caffa trade.', '畜牧与卡法贸易。'), g('B', 'Held off the Great Horde.', '抵御大帐汗国。'), OC, TC,
               g('B', 'Khan with the four karachi beys.', '汗偕四卡拉齐伯克。'), WQ),
           CC(g('B', 'Slave trade through Caffa; raids.', '经卡法之奴隶贸易；劫掠。'), g('B', 'Destroyed the Great Horde (1502).', '灭大帐汗国（1502年）。'), OC, TC,
              g('B', 'Meñli Giray\'s administration.', '明里·格来之行政。'), WQ),
           CC(g('B', 'Slave trade and tribute from Moscow and Poland.', '奴隶贸易及莫斯科与波兰之贡赋。'), g('A', 'Burned Moscow (1571); Ottoman campaigns.', '焚莫斯科（1571年）；随奥斯曼出征。'), g('B', 'Bakhchysarai palace and mosques.', '巴赫奇萨赖宫与清真寺。'), TC,
              g('B', 'Sahib Giray\'s reforms and divan.', '萨希卜·格来之改革与迪万。'), WQ),
           CC(g('B', 'Raids and the Caffa slave market.', '劫掠与卡法奴隶市场。'), g('B', 'Hungarian campaigns; raids on Poland.', '匈牙利诸役；劫掠波兰。'), g('B', 'Court poetry (Gazi II).', '宫廷诗歌（加齐二世）。'), TC,
              g('C', 'Khans deposed by the Porte.', '诸汗为高门所废。'), WQ),
           CC(g('B', 'Slave trade at its height.', '奴隶贸易鼎盛。'), g('B', 'Zhovti Vody, Berestechko, Chyhyryn.', '黄水、别列斯捷奇科、奇吉林。'), OC, TC,
              g('C', 'Rapid turnover of khans.', '诸汗更替频繁。'), WQ),
           CC(g('C', 'Raids curtailed; Russian invasions.', '劫掠受抑；俄国入侵。'), g('C', 'Bakhchysarai burned (1736); conquered (1771).', '巴赫奇萨赖被焚（1736年）；被征服（1771年）。'), OC, TC,
              g('C', 'Khans replaced by the Porte.', '诸汗为高门所换。'), WQ),
           CC(g('C', 'War damage; emigration.', '战争破坏；人口外迁。'), g('D', 'Russian troops in the khanate.', '俄军驻于汗国。'), OC, TC,
              g('D', 'Contested khans; Russian pressure.', '诸汗相争；俄国施压。'), WQ)]
RT[AST] = [CC(g('B', 'Volga delta trade and the slave market.', '伏尔加三角洲贸易与奴隶市场。'), g('C', 'Relied on the Nogais against Crimea.', '依诺盖抗克里米亚。'), OC, TC,
               le('C', 'khan under Nogai influence.', '汗受诺盖左右。'), WQ),
           CC(g('C', 'Trade; the city taken twice.', '贸易；城市两度被取。'), g('D', 'Taken by Crimea (1549) and Russia (1554).', '为克里米亚（1549年）与俄国（1554年）所取。'), OC, TC,
              g('D', 'Rival khans.', '诸汗相争。'), WQ)]
RT[NOG] = [CC(g('C', 'Nomadic herding and the horse trade.', '游牧与马匹贸易。'), g('B', 'Killed Ahmad Khan (1481); kingmakers in Tyumen and Kazan.', '杀阿合马汗（1481年）；于秋明与喀山拥立诸汗。'), le('C', 'oral epic (Edige).', '口传史诗（《也迪古》）。'), TC,
               g('C', 'Biy with nureddin over mirzas.', '比伊偕努尔丁统辖诸米尔扎。'), NS_),
           CC(g('C', 'Horse trade with Moscow and Bukhara.', '与莫斯科及布哈拉之马匹贸易。'), g('B', 'Killed the Crimean khan (1523); recovered Saray-Jük.', '杀克里米亚汗（1523年）；收复萨莱楚克。'), OC, TC,
              g('C', 'Biy, nureddin and keikuvat.', '比伊、努尔丁与凯库瓦特。'), NS_),
           CC(g('C', 'Horses sold to Moscow.', '向莫斯科售马。'), g('C', 'Kazakh and Lesser Nogai wars.', '对哈萨克与小诺盖之战。'), OC, TC,
              g('C', 'Biys allied with Moscow.', '诸比伊与莫斯科结盟。'), NS_),
           CC(g('D', 'Famine, raids and loss of pastures.', '饥荒、劫掠与失牧地。'), g('D', 'Routed by the Kalmyks (1634).', '为卡尔梅克所败（1634年）。'), OC, TC,
              g('D', 'Civil war; the biy lost authority.', '内战；比伊失其权威。'), NS_)]
RT[KAL] = [CC(g('C', 'Pastoralism; trade at Astrakhan.', '畜牧；于阿斯特拉罕贸易。'), g('B', 'Drove the Nogais from the Volga steppe.', '将诺盖人逐出伏尔加草原。'), OC, TC,
               g('C', 'Taishis over the uluses.', '诸台吉统辖兀鲁思。'), NS_),
           CC(g('C', 'Trade with the Russian towns.', '与俄国城镇贸易。'), g('B', 'Campaigns against the Crimea and the Kazakhs.', '征克里米亚与哈萨克。'), OC, TC,
              g('C', 'Ayuka\'s consolidation.', '阿玉奇之整合。'), NS_),
           CC(g('B', 'Free trade with Russia, the Qing and Persia.', '与俄国、清朝及波斯之自由贸易。'), g('B', 'Cavalry for Russia; the Kuban expedition (1711).', '为俄国提供骑兵；库班远征（1711年）。'), g('B', 'Buddhist monasteries and the Clear Script.', '佛寺与托忒文。'), TC,
              g('B', 'Ayuka\'s khanate and zargo.', '阿玉奇之汗国与扎尔固。'), NS_)]
RT[THE] = [CC(g('B', 'Wine, ports and the coast trade.', '葡萄酒、港口与沿岸贸易。'), g('C', 'Wars with Genoese Caffa.', '与热那亚卡法交战。'), g('B', 'Mangup palace and basilica; Greek inscriptions.', '曼古普宫殿与巴西利卡；希腊文铭文。'), TC,
               g('C', 'Lord and archons.', '领主与执政官。'), g('C', 'Church charity only.', '仅有教会之慈善。')),
           CC(g('C', 'Trade under Ottoman pressure.', '奥斯曼压力下之贸易。'), g('C', 'Fell after a six-month siege (1475).', '围城六月后陷落（1475年）。'), OC, TC,
              g('C', 'Princely feuds.', '公室纷争。'), g('C', 'Church charity only.', '仅有教会之慈善。'))]
RSRC = {GH: WR + ';' + IRA_GH, KAZ: WR + ';' + HF_KAZ, CRI: WR + ';' + HF_CRI, AST: WR + ';' + EORH_AST, NOG: WR + ';' + TRE_KAN, KAL: WR + ';' + KIG_AYU, THE: WR + ';' + GER_THE}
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
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
