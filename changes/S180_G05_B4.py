"""S180 — S3-G05-B4: the Mongol and Timurid era and Sibir, 1238–1598. PROPOSED 2026-11-16 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-16-S180-G05-B4.md. Template: changes/S179_G05_B3.py. Central and North Asia Rules R1–R7 a (standards v1.50).

Batch (S176 plan): Kart dynasty (P00586), Chagatai Khanate (P00574; to 1370 under S176 C041), Timurid Empire (P00666), Uzbek Khanate
(P00706), Khanate of Sibir (P00736; Tyumen start, C050). Adds: Sufi dynasty of Khwarazm (C043), Western Moghulistan (C044), Timurid
Samarkand (C046, R4 a). Tested: the Qarlughids (C038, D6), Kaidu's Ögedeid realm (C040, D3), the White Horde (C042, D4), the Timurid
appanages of Ferghana, Kabul and Hisar (C047, D5), Pelym and Kod (C051, R6 a: recorded), the Yenisei Kyrgyz uluses (C052: recorded).
Administrations (W10): none needed (every end and gap passes the land to a polity in the data).

Switches (recommendation first; see the report):
  D1 Kart start: 'a' 1245, Shams al-Din Muhammad's seizure of Herat, accepted by the Mongols as a native ruler (Iranica "Āl-e Kart"):
     a Mongol vassal of the house's own succession that made its own wars (Sistan; Fakhr al-Din destroyed Öljeitü's army, 1306) —
     the S30 Rus model | 'b' 1335, the death of the Ilkhan Abu Sa'id (Cliopatria from 1344); nominal start 1245.
  D2 Chagatai Khanate 1360–1363: 'a' a gap: Tughlugh Timur of Moghulistan conquered Transoxiana and left his son Ilyas Khoja as
     viceroy until the amirs drove him out (1363) and raised Adil-Sultan; the khanate of the amirs resumes 1363 | 'b' no gap: the
     Moghul conquest counted as the khanate's restoration under Tughlugh Timur (enwiki), who is stored as its khan 1360–1363.
  D3 Kaidu's Ögedeid realm (C040): 'a' one realm: Kaidu as effective ruler of the Chagatai Khanate 1271–1301 (title rule v1.10: he
     appointed the Chagatayid khans Negübei, Buqa Temür and Duwa; enwiki "de facto khan of the Chagatai Khanate") | 'b' a polity of
     its own, the Ögedeid Khanate 1271–1306 (Biran's "independent Mongol state"), with the Chagatai khans as its vassals.
  D4 White Horde (C042): 'a' a polity c. 1360–1379: the khans of the left wing at Sighnaq, independent of Sarai during the Great Troubles
     (Qara Nogai to Urus and Timur-Malik), until Toqtamysh took it and reunited the Horde | 'b' not separate: rival khans inside the
     Golden Horde (P00573, East Europe).
  D5 Timurid appanages (C047, R4 a): 'a' Ferghana (Umar Shaikh, Babur; 1469–1504), Kabul (Ulugh Beg II; 1469–1502) and Hisar
     (Sultan Mahmud; 1469–1494) each pass V1–V3 against Samarkand (own heirs, own armies, their own wars with Samarkand and
     Herat) | 'b' none: their wars with Sultan Ahmad are civil wars within the Samarkand state (title rule v1.10), so they are phases.
  D6 Qarlughids (C038): 'a' a polity 1238–1266: Saif al-Din Hasan Qarlugh broke with Delhi (1238) and held Ghazna, Kurraman and
     Banian with his own coinage, switching between the Mongols and Delhi and taking Multan (c. 1245) | 'b' recorded `i5_v3`
     (Mongol tributaries driven from Ghazna and Banian by Mongol armies).
  D7 Sufid end: 'a' 1379 (enwiki): Timur took Urgench after Yusuf Sufi's death; Sulayman Sufi ruled under Timur until his revolt with
     Toqtamysh; nominal end 1388 | 'b' 1388 (Iranica "Chorasmia ii": Sulayman crushed and Urgench razed).

Run from the repo root:  python changes/S180_G05_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S180_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S180')
DATE = '2026-11-16'
W = 'enwiki'
CA, SA, NA, EE = 'reg.central_asia', 'reg.south_asia', 'reg.north_asia', 'reg.east_europe'
KRT, CHG, TIM, UZK, SIB = 'P00586', 'P00574', 'P00666', 'P00706', 'P00736'
MONG, ILK, GHO, MOG, TRP, YAR, BUK, KAZ, YUAN, DEL, MUGH, RUS, KAZN, QQ, JAL, KHIVA, KYR = (
    'P00561', 'P00598', 'P00573', 'P00647', 'P00748', 'P00770', 'P00762', 'P00733', 'P00603', 'P00562', 'P00782', 'P00600',
    'P00716', 'P00672', 'P00638', 'P00768', 'P00296')
TAG = ('S3-G05-B4 (S180): ', 'S3-G05-B4（S180）：')
CLIO = 'cliopatria'
IR_KART, IR_CHOR, CHIR, BIRAN, FITZ, ZEN, HOW = ('iranica_al_e_kart', 'iranica_chorasmia_ii', 'chir6_timur', 'biran_qaidu',
                                                 'fitzwilliam_qarlughids', 'zenodo_qarlugh', 'historyofwar_timur')
KT0 = 1245 if A1 else 1335          # Kart start
SF1 = 1379 if A7 else 1388          # Sufid end

# ------------------------------------------------------------------ sources
for args in [
        (IR_KART, 'Encyclopaedia Iranica, "Āl-e Kart" (read through a search extract)', 'https://www.iranicaonline.org/?p=5203', DATE,
         'Read: an east Iranian dynasty (643–791/1245–1389) with its capital at Herat; around 643/1245 Shams al-Din made a sortie from Khaysar and occupied Herat, and the Mongols decided to accept him as a native local ruler like those in other provinces; he and his successor bore the title malik; after Möngke\'s accession (649/1251) he went to Mongolia and was confirmed in his possessions; he clashed with the Mongols in 656/1258 but was received by Hülegü.'),
        (IR_CHOR, 'Encyclopaedia Iranica, "Chorasmia ii. In Islamic times" (C. E. Bosworth, 1991; read through a search extract)', 'https://www.iranicaonline.org/?p=10029', DATE,
         'Read: in the later 8th/14th century there arose in Khwarazm an independent minor dynasty of Qongrat Turks, the Sufis, but Sulayman Sufi was crushed by Timur in 790/1388 and his capital, Urgench, razed.'),
        (CHIR, 'H. R. Roemer, "Timur in Iran" (Cambridge History of Iran vol. 6, 1986), PDF "Timur and His Successors in Iran" at cristoraul.org (read through search extracts)', 'https://www.cristoraul.org/ENGLISH/READINGHALL/Doors-of-Wisdom/HISTORY-OF-THE-MONGOLS/pdf/Timur-and-His-Successors-in-Iran.pdf', DATE,
         'Read: from 747/1346 Qara\'unas amirs replaced the Chaghatayid khans in Transoxiana and were the de facto rulers, each raising a shadow khan to the throne; Timur too installed puppet Chingizid khans in Samarkand, first Soyurghatmish (proclaimed 771/1370, d. 786/1384).'),
        (BIRAN, 'M. Biran, Qaidu and the Rise of the Independent Mongol State in Central Asia (Curzon, 1997), as described in its reviews and contents (read through search extracts)', 'https://www.routledge.com/products/9781138984301', DATE,
         'Read: elected at the Talas assembly (1269) and enthroned as khan (1271), Qaidu built "his own, more or less independent state" between the Golden Horde and Qubilai\'s empire, a kingdom of the house of Ögödei; his state passed to the Chaghadaids after his death (ch. 4 "The Shift into the Chaghadaids").'),
        (FITZ, 'Fitzwilliam Museum, Cambridge, terminology record "Qarlughids" (jitals of Saif Hasan Qarlugh, 1239–49, and Nasir Muhammad bin Hasan Qarlugh, from 1249; read through a search extract)', 'https://collection.beta.fitz.ms/id/terminology/term-114639', DATE,
         'Read: two jitals in the collection, one of the ruler Saif Hasan Qarlugh (1239–49), mint Nandana (uncertain), one of Nasir Muhammad bin Hasan Qarlugh (1249–), mint Multan (uncertain).'),
        (ZEN, 'Article on the Qarlugh principality of Ghazni, Kurraman and Banian after the Tabaqat-i Nasiri (zenodo.org record 2064461, PDF; read through a search extract)', 'https://zenodo.org/records/2064461/files/article.pdf', DATE,
         'Read: the principality included at first Ghazni, the Kuram valley (Kuraman) and Banu (Banian); after driving Saifu\'d-din Hasan from Banian the Mughals attacked Ghazni; Saifu\'d-din took Multan, and in 643 H. a Mughal army under Manguta followed him there and he abandoned Multan.'),
        (HOW, 'J. Rickard, historyofwar.org, "Siege of Herat, 1381" and "Siege of Urganch, Spring 1379" (2010; read through search extracts)', 'https://www.historyofwar.org/articles/siege_herat_1381.html', DATE,
         'Read: Herat was ruled by the Kart dynasty, vassals of the Il-Khans since the mid-thirteenth century, until Tamerlane\'s siege of 1381 took it; Khwarezm had been part of the Golden Horde until the start of the 1360s, when Husayn Sufi seized power; Urganch fell after a three-month siege in spring 1379.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('places', id='place.sighnaq', en='Sighnaq', zh='昔格纳黑', modern_en='Sighnaq ruins (Kyzylorda Region)', modern_zh='昔格纳黑遗址（克孜勒奥尔达州）', country='KAZ',
           source=W, note_en='Town on the middle Syr Darya, seat of the khans of the White Horde and from 1446 of Abu\'l-Khayr', note_zh='锡尔河中游之城，白帐汗国诸汗及1446年起阿布勒海尔之驻地')
d.request_wikidata('places', 'place.sighnaq', 'Sighnaq')
if A5:                              # places used only by the appanages
    d.add_term('places', id='place.andijan', en='Andijan', zh='安集延', modern_en='Andijan', modern_zh='安集延', country='UZB', lat='40.78333', lon='72.33389',
               wikidata='Q487656', source=W, note_en='Capital of the Timurid princes of Ferghana (Umar Shaikh, Babur)', note_zh='费尔干纳帖木儿王公（乌马尔·沙黑、巴布尔）之都')
    d.add_term('places', id='place.hisor', en='Hisar', zh='希萨尔', modern_en='Hisor', modern_zh='希索尔', country='TJK', source=W,
               note_en='Fortress town west of Dushanbe, seat of Sultan Mahmud Mirza', note_zh='杜尚别以西之堡城，马赫穆德·米尔扎之驻地')
    d.request_wikidata('places', 'place.hisor', 'Hisor, Tajikistan')
d.add_term('ethnic_groups', id='eth.qongrat', en='Qongrat', zh='弘吉剌', parent='eth.mongolic_peoples', level='people', source=W,
           note_en='The Onggirat (Qongrat) tribe, Mongol in origin, Turkicised in Khwarazm', note_zh='弘吉剌（翁吉剌）部，蒙古出身，于花剌子模突厥化')

# ------------------------------------------------------------------ 1. fields and names (existing polities)
d.set_polity(KRT, enwiki='Kart dynasty', wikidata='Q1734616', present_day_codes='AFG;IRN;TKM', source=W,
             founder_en='Shams al-Din Muhammad' if A1 else 'Mu\'izz al-Din Husayn', founder_zh='沙姆斯丁·穆罕默德' if A1 else '穆伊兹丁·侯赛因')
d.set_polity(CHG, enwiki='Chagatai Khanate', wikidata='Q487829', present_day_codes='CHN;KAZ;KGZ;UZB;TJK;TKM;AFG', founder_en='Alghu', founder_zh='阿鲁忽', source=W)
d.set_polity(TIM, enwiki='Timurid Empire', wikidata='Q484195', present_day_codes='UZB;IRN;AFG;TJK;TKM;KGZ;KAZ;PAK;IRQ;AZE', source=W)
d.set_polity(UZK, enwiki='Uzbek Khanate', wikidata='Q15535871', present_day_codes='KAZ;RUS;UZB', source=W)
d.set_polity(SIB, enwiki='Khanate of Sibir', wikidata='Q190513', present_day_codes='RUS;KAZ', source=W)
for pid, typ, en, zh, nen, nzh in [
        (KRT, 'alternative', 'Kartids', '卡尔特家族', 'Āl-e Kart, also read Kurt', '阿勒·卡尔特，亦读库尔特'),
        (CHG, 'alternative', 'Ulus of Chagatai', '察合台兀鲁思', 'The appanage of Chagatai\'s house in the Mongol Empire', '蒙古帝国中察合台家族之封地'),
        (TIM, 'alternative', 'Gurkani', '古列干', 'The dynasty\'s own name, from Timur\'s title gürkān, "son-in-law" (of the Chinggisids)', '王朝自称，取自帖木儿之号“古列干”（成吉思汗家族之驸马）'),
        (UZK, 'alternative', 'Abu\'l-Khayrid Khanate', '阿布勒海尔汗国', 'Also called the state of the nomadic Uzbeks (a term of Soviet historiography)', '又称游牧乌兹别克国家（苏联史学用语）'),
        (SIB, 'alternative', 'Tyumen Khanate', '秋明汗国', 'The khanate of Chimgi-Tura (Tyumen) before the Taibugids moved the capital to Isker (c. 1495; S176 C050)', '泰布加家族迁都伊斯克尔（约1495年）前之秋明（成吉-图拉）汗国（S176 C050）')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh, **({'start': '1468', 'end': '1495'} if en == 'Tyumen Khanate' else {}))

# ------------------------------------------------------------------ 2. adds
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields=fields, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Qarlughids (D6 a)
QRL = None
if A6:
    QRL = add('qarlugh', {'region_id': CA, 'region2_id': SA, 'evidence_tier': 'A', 'present_day_codes': 'AFG;PAK', 'name_en': 'Qarlughids', 'name_zh': '哈剌鲁王朝',
                          'enwiki': 'Qarlughids', 'wikidata': 'Q24884485', 'founder_en': 'Saif al-Din Hasan Qarlugh', 'founder_zh': '赛福丁·哈桑·哈剌鲁'},
              [{'start': 1238, 'end': 1266, 'certainty': 'probable', 'source': 'enwiki;' + ZEN + ';' + FITZ,
                'note_en': TAG[0] + 'S176 C038 tested (D6 a): the Qarlugh (Karluk) maliks of Ghazna, Kurraman (the Kurram valley) and Banian (Binban, Bannu), between the Mongols and the Delhi Sultanate. Saif al-Din Hasan Qarlugh, a Khwarazmian commander left in Ghazna by Jalal al-Din (1224), was named governor of Ghazni by Razia of Delhi and broke with the Sultanate in 1238. With his own jitals (Fitzwilliam), his own heir and his own wars he passes V1–V3: he switched allegiance between the Mongols and Delhi, took Multan (c. 1245) and abandoned it before a Mongol army under Mönggedü; driven from Ghazna and then Banian by the Mongols, the house kept Binban and the Salt Range under Nasir al-Din Muhammad, whose coins from Multan and the Salt Range testify to the trade between the Mongol lands and India. '
                           + 'Ends 1266: the Mongols took over the last Qarlughid lands (enwiki). Nominal start: 1224 (Hasan left in Ghazna as Jalal al-Din\'s governor). Labelled Qarlughids (the enwiki title; the house name, as Ghurid dynasty). ' + T_A[0] + 'the Tabaqat-i Nasiri (Juzjani, written 1259–1260) and the coins.',
                'note_zh': TAG[1] + 'S176 C038之检验（D6 a）：哈剌鲁（葛逻禄）诸马利克，据加兹尼、库拉曼（库拉姆河谷）与巴尼安（宾班，今班努），介于蒙古与德里苏丹国之间。扎兰丁留镇加兹尼之花剌子模将领赛福丁·哈桑·哈剌鲁（1224年），受德里之拉齐娅任为加兹尼总督，1238年脱离苏丹国。自铸吉塔尔钱（菲茨威廉博物馆）、自定继承、自主用兵，合V1—V3：其于蒙古与德里之间转换归附，约1245年取木尔坦，蒙哥都率蒙古军至而弃之；为蒙古先后逐出加兹尼与巴尼安后，其家族在纳西尔丁·穆罕默德治下据宾班与盐岭，其木尔坦与盐岭之钱币见证蒙古地区与印度之贸易。'
                           + '1266年止：蒙古兼并哈剌鲁最后之领地（英文维基）。名义起始：1224年（扎兰丁留哈桑镇加兹尼）。以“哈剌鲁王朝”为名（英文维基标题；王朝名，同古尔王朝之例）。' + T_A[1] + '《纳昔儿史话》（术兹贾尼，1259—1260年撰）与钱币。'}],
              [P(1238, 1266, 'The Qarlugh maliks between the Mongols and Delhi', '蒙古与德里之间之哈剌鲁马利克',
                 'From Hasan Qarlugh\'s break with Delhi (1238): his coinage at Ghazna and in the Salt Range, the capture and loss of Multan (c. 1245), the Mongol attacks on Banian and Ghazna, Nasir al-Din Muhammad\'s succession (1249) and his dealings with Delhi\'s governors of Multan, until the Mongols took the last lands (1266).',
                 '自哈桑·哈剌鲁脱离德里（1238年）起：于加兹尼与盐岭铸币，取而复失木尔坦（约1245年），蒙古攻巴尼安与加兹尼，纳西尔丁·穆罕默德嗣位（1249年）及其与德里之木尔坦总督之往来，至蒙古兼并其最后之领地（1266年）止。')],
              'enwiki;' + ZEN + ';' + FITZ, 'S3-G05-B4 (S180): S176 C038 tested and added (D6 a)')
    d.add_name(QRL, 'alternative', 'Qarlugh Kingdom', '哈剌鲁王国', source=W, note_en='The kingdom of Ghazna, Kurraman and Banian', note_zh='加兹尼、库拉曼与巴尼安之王国')

# --- Ögedeid Khanate (D3 b)
OGD = None
if not A3:
    OGD = add('ogedei', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KAZ;CHN;KGZ', 'name_en': 'Ögedeid Khanate', 'name_zh': '窝阔台汗国',
                         'enwiki': 'Kaidu', 'founder_en': 'Kaidu', 'founder_zh': '海都'},
              [{'start': 1271, 'end': 1306, 'certainty': 'probable', 'source': 'enwiki;' + BIRAN,
                'note_en': TAG[0] + 'S176 C040 tested (D3 b): Kaidu\'s realm of the house of Ögedei between the Golden Horde and Kublai\'s empire. Invested with Qayaliq by Möngke (1252), Kaidu refused Kublai\'s summons, defeated Baraq with the Golden Horde\'s help (1268–1269), was elected at the Talas assembly (1269) and enthroned as khan of the Ulus of Ögedei (1271); he then appointed the Chagatayid khans (Negübei 1271, Buqa Temür 1272, Duwa 1282) and with Duwa fought Kublai and Temür (Beshbaliq 1286, Karakorum 1301). After his death (1301) Duwa raised his son Chapar (1303), recognised the Yuan with him, then turned on him; ends 1306, when Chapar surrendered his lands to Duwa. Nominal end: 1310 (Chapar fled to the Yuan). Labelled Ögedeid Khanate (a historiographic name; no enwiki article of its own, so `enwiki` is "Kaidu" and no Wikidata item is set). ' + T_A[0] + 'Rashid al-Din, Wassaf and the Yuan shi.',
                'note_zh': TAG[1] + 'S176 C040之检验（D3 b）：海都之窝阔台家族国家，介于金帐汗国与忽必烈帝国之间。海都受蒙哥封海押立（1252年），拒忽必烈之召，借金帐汗国之助败八剌（1268—1269年），于怛逻斯忽里台被推举（1269年），1271年即窝阔台兀鲁思汗位；此后任命察合台系诸汗（聂古伯1271年、不花帖木儿1272年、都哇1282年），并与都哇共抗忽必烈与铁穆耳（别失八里1286年、哈剌和林1301年）。其卒（1301年）后都哇立其子察八儿（1303年），偕之归附元朝，继而攻之；1306年察八儿以其地降都哇而止。名义终止：1310年（察八儿奔元）。以“窝阔台汗国”为名（史学称谓；英文维基无专条，故enwiki作“Kaidu”，不设维基数据项）。' + T_A[1] + '拉施特、瓦萨夫与《元史》。'}],
              [P(1271, 1306, 'Kaidu and Chapar', '海都与察八儿',
                 'From Kaidu\'s enthronement after the Talas assembly (1271): the appointment of the Chagatai khans, the wars with Kublai over Almaliq and Uyghuria (Beshbaliq 1286), the raids into Mongolia (1288–1301), Kaidu\'s death (1301), Chapar\'s enthronement and the peace with the Yuan (1303–1304), until Chapar surrendered to Duwa (1306).',
                 '自怛逻斯忽里台后海都即位（1271年）起：任命察合台诸汗，与忽必烈争阿力麻里与畏兀儿地（别失八里1286年），进袭蒙古本土（1288—1301年），海都卒（1301年），察八儿即位并与元议和（1303—1304年），至察八儿降都哇（1306年）止。')],
              'enwiki;' + BIRAN, 'S3-G05-B4 (S180): S176 C040 tested and added (D3 b)')
    d.add_name(OGD, 'alternative', 'Ulus of Ögedei', '窝阔台兀鲁思', source=W, note_en='The appanage of Ögedei\'s house, reunited under Kaidu', note_zh='窝阔台家族之封地，海都时重新统一')

# --- White Horde (D4 a)
WHO = None
if A4:
    WHO = add('white_horde', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KAZ;UZB;RUS', 'name_en': 'White Horde', 'name_zh': '白帐汗国',
                              'enwiki': 'White Horde', 'wikidata': 'Q2553863', 'founder_en': 'Qara Nogai', 'founder_zh': '哈剌那海'},
              [{'start': 1360, 'end': 1379, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;' + CLIO,
                'note_en': TAG[0] + 'S176 C042 tested (D4 a): the left wing of the Jochid ulus (the former Ulus of Orda) at Sighnaq during the Great Troubles of the Golden Horde. Öz Beg had suppressed the ulus by 1330 and it was governed from Sighnaq for the khan of Sarai; as Berdi Beg lay dying (1359) the governor Tingiz-Buqa raised his own khan, Qara Nogai, who killed him and took the throne (c. 1360). The left-wing khans then kept their own succession (Tughluq-Timur, Mubarak Khwaja, who struck his own coins, Qutluq Khwaja), their own troops and their own wars, unbound by Sarai; Urus seized the throne (1368/1369), fought for Sarai (1373–1375) and against Toqtamysh and Timur. Ends c. 1379: Toqtamysh, with Timur\'s help, defeated Timur-Malik and took the left wing (1378/1379), from which he reunited the Horde (1380). Nominal start: c. 1225 (Orda\'s appanage). ' + T_A[0] + 'the Timurid and Persian chronicles and the khans\' coins.',
                'note_zh': TAG[1] + 'S176 C042之检验（D4 a）：术赤兀鲁思之左翼（原斡鲁朵兀鲁思），于金帐汗国大动乱时据昔格纳黑。月即别于1330年前已削其兀鲁思，由萨莱之汗遣官驻昔格纳黑治之；别儿迪别临终（1359年）时总督秃坚不花自立一汗哈剌那海，后者杀之而登位（约1360年）。此后左翼诸汗自定继承（秃忽鲁帖木儿、自铸钱币之木八剌火者、忽都鲁火者）、自有兵众、自主用兵，不受萨莱节制；兀鲁思于1368/1369年夺位，争夺萨莱（1373—1375年），并与脱脱迷失及帖木儿交战。约1379年止：脱脱迷失得帖木儿之助败帖木儿·灭里而取左翼（1378/1379年），并以之为基重新统一汗国（1380年）。名义起始：约1225年（斡鲁朵之封地）。' + T_A[1] + '帖木儿朝与波斯编年史及诸汗钱币。'}],
              [P(1360, 1379, 'The khans of the left wing at Sighnaq', '昔格纳黑之左翼诸汗',
                 'From Qara Nogai\'s seizure of the throne (c. 1360): the short reigns of his kinsmen, Urus\'s seizure of power (1368/1369), his attempts on Sarai (1373–1375) and his wars with Toqtamysh and Timur (1376–1377), until Toqtamysh defeated Timur-Malik (c. 1379).',
                 '自哈剌那海夺位（约1360年）起：其族人相继短暂在位，兀鲁思夺权（1368/1369年），攻萨莱（1373—1375年），与脱脱迷失及帖木儿交战（1376—1377年），至脱脱迷失败帖木儿·灭里（约1379年）止。')],
              'enwiki;' + CLIO, 'S3-G05-B4 (S180): S176 C042 tested and added (D4 a)')
    d.add_name(WHO, 'alternative', 'Left wing of the Jochid ulus', '术赤兀鲁思左翼', source=W, note_en='Ak Orda in the Turkic sources; Blue Horde in some Russian ones (the colours are confused)', note_zh='突厥史料称阿克斡耳朵；部分俄文史料称蓝帐（颜色混用）')

# --- Sufi dynasty (C043)
SUF = add('sufi', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'TKM;UZB', 'name_en': 'Sufi dynasty', 'name_zh': '苏非王朝',
                   'enwiki': 'Sufi dynasty', 'wikidata': 'Q2915981', 'founder_en': 'Husayn Sufi', 'founder_zh': '侯赛因·苏非'},
          [{'start': 1361, 'end': SF1, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;' + IR_CHOR + ';' + HOW,
            'note_en': TAG[0] + 'S176 C043: the Qongrat (Onggirat) rulers of Khwarazm at Urgench. Husayn Sufi, son of Naghday Biy, took Urgench and northern Khwarazm from the Golden Horde as its Great Troubles began (c. 1361; coins from 1364) and seized Kath and Khiva from the Chagatai lands; he refused to return them to Timur and died in the siege of Urgench (1372). His brother Yusuf Sufi ceded Kath and Khiva, raided Timur\'s lands again (1373), gave his daughter to Timur\'s son Jahangir, and died in the siege of 1379. '
                       + ('Ends 1379 (S180 D7 a; enwiki: independence c. 1361–1379): Timur took Urgench by storm and burned it; Sulayman Sufi then held Khwarazm under Timur until he rose with Toqtamysh (1387). Nominal end: 1388 (Sulayman crushed and Urgench razed, Iranica "Chorasmia ii"). '
                          if A7 else 'Ends 1388 (S180 D7 b; Iranica "Chorasmia ii"): Sulayman Sufi, who held Khwarazm after the sack of 1379, rose with Toqtamysh (1387) and was crushed by Timur, who razed Urgench. ')
                       + 'Later Sufids served the Timurids as governors to 1505. Labelled Sufi dynasty (the enwiki title; the house never took the title Khwarazmshah). ' + T_A[0] + 'the Timurid chronicles (Zafarnama) and the dynasty\'s coins.',
            'note_zh': TAG[1] + 'S176 C043：弘吉剌部之花剌子模统治者，据玉龙杰赤。纳格岱·比之子侯赛因·苏非于金帐汗国大动乱之初（约1361年；1364年起有钱币）自金帐汗国取玉龙杰赤与花剌子模北部，又夺察合台地区之柯提与希瓦；拒还于帖木儿，死于玉龙杰赤之围（1372年）。其弟优素福·苏非割让柯提与希瓦，复袭帖木儿境（1373年），以女嫁帖木儿之子只罕杰儿，死于1379年之围。'
                       + ('1379年止（S180 D7 a；英文维基：独立约1361—1379年）：帖木儿强攻玉龙杰赤而焚之；此后苏莱曼·苏非于帖木儿之下据花剌子模，至其联脱脱迷失起事（1387年）。名义终止：1388年（苏莱曼被平，玉龙杰赤被夷，伊朗百科“花剌子模二”）。'
                          if A7 else '1388年止（S180 D7 b；伊朗百科“花剌子模二”）：1379年城破后据花剌子模之苏莱曼·苏非联脱脱迷失起事（1387年），为帖木儿所平，玉龙杰赤被夷。')
                       + '其后苏非家族为帖木儿朝出任总督至1505年。以“苏非王朝”为名（英文维基标题；其家族从未称花剌子模沙）。' + T_A[1] + '帖木儿朝编年史（《胜利书》）与王朝钱币。'}],
          [P(1361, 1379, 'Husayn Sufi and Yusuf Sufi', '侯赛因·苏非与优素福·苏非',
             'From Husayn Sufi\'s seizure of Urgench (c. 1361): his coinage (1364), the capture of Kath and Khiva, Timur\'s wars of 1372 and 1373, Yusuf Sufi\'s peace and marriage alliance, until Timur took Urgench (1379).',
             '自侯赛因·苏非取玉龙杰赤（约1361年）起：铸币（1364年），夺柯提与希瓦，帖木儿之1372年与1373年之役，优素福·苏非议和联姻，至帖木儿取玉龙杰赤（1379年）止。')]
          + ([] if A7 else [P(1379, 1388, 'Sulayman Sufi', '苏莱曼·苏非',
                              'Short phase: after the sack of Urgench the dynasty held Khwarazm under Timur\'s shadow for nine years. From the fall of Urgench (1379): Sulayman Sufi\'s rule, his alliance with Toqtamysh and revolt (1387), until Timur crushed him and razed Urgench (1388).',
                              '短阶段：玉龙杰赤城破后王朝于帖木儿威压下据花剌子模九年。自玉龙杰赤失陷（1379年）起：苏莱曼·苏非之统治，联脱脱迷失起事（1387年），至帖木儿平之并夷玉龙杰赤（1388年）止。')]),
          'enwiki;' + IR_CHOR, 'S3-G05-B4 (S180): S176 C043 added')
d.add_name(SUF, 'alternative', 'Sufid Khwarazm', '苏非朝花剌子模', source=W, note_en='Khwarazm under the Sufid (Qongrat) rulers', note_zh='苏非（弘吉剌）统治下之花剌子模')

# --- Timurid Samarkand (C046, R4 a)
TSM = add('samarkand', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;TJK', 'name_en': 'Timurid Samarkand', 'name_zh': '撒马尔罕帖木儿王国',
                        'enwiki': 'Sultan Ahmed Mirza', 'founder_en': 'Sultan Ahmad Mirza', 'founder_zh': '苏丹·艾哈迈德·米尔扎'},
          [{'start': 1469, 'end': 1501, 'certainty': 'probable', 'source': 'enwiki;' + CHIR,
            'note_en': TAG[0] + 'S176 C046 (R4 a): the Timurid kingdom of Samarkand and Bukhara under Abu Sa\'id\'s sons. On Abu Sa\'id\'s death (February 1469) his eldest son Sultan Ahmad was proclaimed at Samarkand, while Husayn Bayqara took Herat (the Timurid Empire, P00666, continues there); Sultan Ahmad repelled the Qara Qoyunlu, failed to take Khorasan from Husayn and warred with his brothers in Ferghana and Hisar. After his death (1494) his brother Sultan Mahmud, then Mahmud\'s sons Baysunghur and Sultan Ali, held Samarkand against Babur of Ferghana, who took it twice (1497, 1500). Ends 1501: Muhammad Shaybani, who had taken Samarkand in 1500, defeated Babur at Sar-i Pul and retook the city (the Khanate of Bukhara, P00762). '
                       + 'Labelled Timurid Samarkand (a working label for the state of Abu Sa\'id\'s sons; no enwiki article of its own, so `enwiki` is the founder\'s article and no Wikidata item is set). ' + T_A[0] + 'the Baburnama and the Timurid chronicles (Khwandamir).',
            'note_zh': TAG[1] + 'S176 C046（R4 a）：卜撒因诸子之撒马尔罕与布哈拉帖木儿王国。卜撒因卒（1469年2月）后其长子苏丹·艾哈迈德于撒马尔罕即位，忽辛·拜哈拉取赫拉特（帖木儿帝国P00666于彼延续）；苏丹·艾哈迈德击退黑羊王朝，未能自忽辛手中夺取呼罗珊，并与其兄弟于费尔干纳与希萨尔交战。其卒（1494年）后其弟马赫穆德、继而马赫穆德之子拜松忽儿与苏丹·阿里据撒马尔罕，抵御费尔干纳之巴布尔，后者两度取之（1497、1500年）。1501年止：1500年已取撒马尔罕之穆罕默德·昔班尼于萨里普勒败巴布尔，复取其城（布哈拉汗国，P00762）。'
                       + '以“撒马尔罕帖木儿王国”为名（卜撒因诸子政权之工作名；英文维基无专条，故enwiki取创立者条目，不设维基数据项）。' + T_A[1] + '《巴布尔回忆录》与帖木儿朝编年史（洪德米尔）。'}],
          [P(1469, 1494, 'Sultan Ahmad Mirza', '苏丹·艾哈迈德·米尔扎',
             'From Sultan Ahmad\'s proclamation at Samarkand (1469): the failed march on Herat, the war with Umar Shaikh and Sultan Mahmud (1470), the defence against the Qara Qoyunlu, the war with Yunus Khan over Tashkent, the Ferghana expeditions, until his death (1494).',
             '自苏丹·艾哈迈德于撒马尔罕即位（1469年）起：进攻赫拉特未果，与乌马尔·沙黑及马赫穆德交战（1470年），抵御黑羊王朝，与羽奴思汗争塔什干，屡征费尔干纳，至其卒（1494年）止。'),
           P(1494, 1501, 'Sultan Mahmud\'s sons and Babur', '马赫穆德诸子与巴布尔',
             'Short phase: seven years of succession wars in which Samarkand changed hands five times before the Uzbek conquest. From Sultan Mahmud\'s accession (1494): Baysunghur and Sultan Ali, Babur\'s hundred days (1497–1498), Shaybani\'s capture (1500) and Babur\'s return, until Sar-i Pul and the fall of the city (1501).',
             '短阶段：七年继承战争间撒马尔罕五度易手，终为乌兹别克所征服。自马赫穆德即位（1494年）起：拜松忽儿与苏丹·阿里，巴布尔百日（1497—1498年），昔班尼取城（1500年）及巴布尔复入，至萨里普勒之战与城陷（1501年）止。')],
          'enwiki;' + CHIR, 'S3-G05-B4 (S180): S176 C046 added under R4 a')
d.add_name(TSM, 'alternative', 'Timurids of Transoxiana', '河中帖木儿王朝', source=W, note_en='The branch of Abu Sa\'id\'s sons at Samarkand and Bukhara', note_zh='卜撒因诸子于撒马尔罕与布哈拉之一支')

# --- Western Moghulistan (C044)
WMG = add('w_moghulistan', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;KAZ;KGZ', 'name_en': 'Western Moghulistan', 'name_zh': '西蒙兀儿斯坦',
                            'enwiki': 'Mahmud Khan (Moghul Khan)', 'founder_en': 'Mahmud Khan', 'founder_zh': '速檀马哈木'},
          [{'start': 1487, 'end': 1503, 'certainty': 'probable', 'source': 'enwiki',
            'note_en': TAG[0] + 'S176 C044 (carried from G01, C141): the khanate of Sultan Mahmud Khan at Tashkent. On Yunus Khan\'s death (1487) Moghulistan (P00647) divided: his eldest son Mahmud kept Tashkent and western Moghulistan while Ahmad Alaq held the east (the Turpan Khanate, P00748). Mahmud defended Tashkent against the Timurids of Samarkand and Ferghana (1488), gave lands to Muhammad Shaybani, lost to the Kazakhs, failed to take Samarkand from Baysunghur and then backed Shaybani\'s conquest of Transoxiana. Ends 1503: Shaybani turned on him, defeated and captured both brothers at Akhsi and kept Tashkent and Sayram. Nominal end: 1508 (Mahmud, wandering in the steppe of Moghulistan, killed by Shaybani near Khujand). '
                       + 'Labelled Western Moghulistan (the screening label; no enwiki article of its own, so `enwiki` is the khan\'s article and no Wikidata item is set). Cliopatria\'s "Western Moghulistan" (1519–1635) is the Yarkent Khanate, not this state. ' + T_A[0] + 'the Tarikh-i Rashidi (Mirza Haidar Dughlat, born at Tashkent in 1500) and the Baburnama.',
            'note_zh': TAG[1] + 'S176 C044（自G01 C141延续）：速檀马哈木汗据塔什干之汗国。羽奴思汗卒（1487年）后蒙兀儿斯坦（P00647）分裂：长子马哈木保有塔什干与西蒙兀儿斯坦，阿黑麻据东部（吐鲁番汗国，P00748）。马哈木抵御撒马尔罕与费尔干纳之帖木儿王公以保塔什干（1488年），授地予穆罕默德·昔班尼，败于哈萨克，未能自拜松忽儿手中夺取撒马尔罕，继而支持昔班尼征服河中。1503年止：昔班尼反戈，于阿克西败而擒其兄弟二人，留塔什干与赛兰。名义终止：1508年（马哈木流转于蒙兀儿斯坦草原，于忽毡附近为昔班尼所杀）。'
                       + '以“西蒙兀儿斯坦”为名（筛查时之工作名；英文维基无专条，故enwiki取该汗条目，不设维基数据项）。Cliopatria之“Western Moghulistan”（1519—1635年）为叶尔羌汗国，非此政权。' + T_A[1] + '《拉失德史》（米尔扎·海达尔·杜格拉特，1500年生于塔什干）与《巴布尔回忆录》。'}],
          [P(1487, 1503, 'Mahmud Khan at Tashkent', '塔什干之马哈木汗',
             'From Yunus Khan\'s death (1487): the defence of Tashkent against Sultan Ahmad and Umar Shaikh (1488), the grant to Shaybani, the war with the Kazakhs, the attempt on Samarkand (1495), the alliance with Shaybani (1500), until Akhsi (1503).',
             '自羽奴思汗卒（1487年）起：抵御苏丹·艾哈迈德与乌马尔·沙黑以保塔什干（1488年），授地予昔班尼，与哈萨克交战，图撒马尔罕（1495年），联昔班尼（1500年），至阿克西之战（1503年）止。')],
          'enwiki', 'S3-G05-B4 (S180): S176 C044 added')

# --- Timurid appanages (D5 a)
TFG = TKB = THS = None
if A5:
    APP = ('S176 C047 tested (D5 a, R4 a): ', 'S176 C047之检验（D5 a，R4 a）：')
    TFG = add('ferghana', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;KGZ;TJK', 'name_en': 'Timurid Ferghana', 'name_zh': '费尔干纳帖木儿王国',
                           'enwiki': 'Umar Shaikh Mirza II', 'founder_en': 'Umar Shaikh Mirza', 'founder_zh': '乌马尔·沙黑·米尔扎'},
              [{'start': 1469, 'end': 1504, 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki',
                'note_en': TAG[0] + APP[0] + 'the Timurid kingdom of Ferghana at Andijan and Akhsi. Abu Sa\'id gave Ferghana to his son Umar Shaikh; on his death (1469) Umar Shaikh ruled it as his own, with his own heir and army, allied with Sultan Mahmud of Hisar against Samarkand (1470), fought Sultan Ahmad and the Moghuls over Tashkent and married Yunus Khan\'s daughter. After his death (1494) his son Babur defended Ferghana against his uncles, lost Andijan to his half-brother Jahangir and the amir Tambal (1497–1498) and regained part of the valley. Ends c. 1504: Muhammad Shaybani conquered Ferghana after Akhsi (1503) and Tambal\'s death; Babur left for Kabul. Nominal start: c. 1461 (the appanage). '
                           + 'Labelled Timurid Ferghana (a working label; `enwiki` is the founder\'s article, no Wikidata item). ' + T_A[0] + 'the Baburnama.',
                'note_zh': TAG[1] + APP[1] + '据安集延与阿克西之费尔干纳帖木儿王国。卜撒因以费尔干纳授其子乌马尔·沙黑；卜撒因卒（1469年）后乌马尔·沙黑自主统治之，自定继承、自有兵众，联希萨尔之马赫穆德攻撒马尔罕（1470年），与苏丹·艾哈迈德及蒙兀儿人争塔什干，娶羽奴思汗之女。其卒（1494年）后其子巴布尔抵御诸叔以守费尔干纳，安集延失于其异母弟只罕杰儿与异密坦巴尔（1497—1498年），后复得河谷之一部。约1504年止：阿克西之战（1503年）与坦巴尔死后穆罕默德·昔班尼征服费尔干纳；巴布尔转赴喀布尔。名义起始：约1461年（封地）。'
                           + '以“费尔干纳帖木儿王国”为名（工作名；enwiki取创立者条目，不设维基数据项）。' + T_A[1] + '《巴布尔回忆录》。'}],
              [P(1469, 1504, 'Umar Shaikh and Babur', '乌马尔·沙黑与巴布尔',
                 'From Abu Sa\'id\'s death (1469): Umar Shaikh\'s alliance against Samarkand (1470), his wars over Tashkent, his Moghul marriage (1475), Babur\'s succession (1494), the loss of Andijan to Jahangir and Tambal (1497–1498), until Shaybani\'s conquest (c. 1504).',
                 '自卜撒因卒（1469年）起：乌马尔·沙黑联兵攻撒马尔罕（1470年），争塔什干之战，与蒙兀儿联姻（1475年），巴布尔嗣位（1494年），安集延失于只罕杰儿与坦巴尔（1497—1498年），至昔班尼征服（约1504年）止。')],
              'enwiki', 'S3-G05-B4 (S180): S176 C047 tested and added (D5 a)')
    TKB = add('kabul', {'region_id': CA, 'region2_id': SA, 'evidence_tier': 'A', 'present_day_codes': 'AFG', 'name_en': 'Timurid Kabul', 'name_zh': '喀布尔帖木儿王国',
                        'enwiki': 'Ulugh Beg II', 'wikidata': 'Q11953920', 'founder_en': 'Ulugh Beg Kabuli', 'founder_zh': '兀鲁伯·喀布里'},
              [{'start': 1469, 'end': 1502, 'certainty': 'probable', 'source': 'enwiki;' + CLIO,
                'note_en': TAG[0] + APP[0] + 'the Timurid kingdom of Kabul and Ghazni. Ulugh Beg Kabuli was given Kabul and Ghazni by his father Abu Sa\'id (1461), "governing first as a prince and then, after Abu Sa\'id\'s death, as an independent monarch" (enwiki); he ruled with his own court and scriptorium, his own wars with the Yusufzai and other tribes, and no overlord. Ends 1502: on his death his minor son Abdur Razaq was overthrown by a minister and Muhammad Muqim Arghun, of another house, took Kabul (R2). Nominal start: 1461 (the appanage). Nominal end: 1504 (Babur drove out Muqim; Babur\'s Kabul, 1504–1526, is counted with the Mughal Empire as its prelude, S176 C048). '
                           + 'Labelled Timurid Kabul (a working label; the Wikidata item is the ruler\'s). Cliopatria\'s "Kapisa" (1475–1506) draws this kingdom. ' + T_A[0] + 'the Baburnama and the court\'s manuscripts.',
                'note_zh': TAG[1] + APP[1] + '喀布尔与加兹尼之帖木儿王国。兀鲁伯·喀布里受其父卜撒因封喀布尔与加兹尼（1461年），“先以王子治之，卜撒因卒后为独立君主”（英文维基）；其有自己之宫廷与书坊，自与优素福扎伊等部交战，别无宗主。1502年止：其卒后幼子阿卜杜·拉扎克为大臣所废，异姓之穆罕默德·穆基姆·阿尔衮取喀布尔（R2）。名义起始：1461年（封地）。名义终止：1504年（巴布尔逐穆基姆；巴布尔之喀布尔，1504—1526年，计为莫卧儿帝国之前史，S176 C048）。'
                           + '以“喀布尔帖木儿王国”为名（工作名；维基数据项为该君主之条目）。Cliopatria之“Kapisa”（1475—1506年）即绘此国。' + T_A[1] + '《巴布尔回忆录》与宫廷抄本。'}],
              [P(1469, 1502, 'Ulugh Beg Kabuli', '兀鲁伯·喀布里',
                 'From Abu Sa\'id\'s death (1469): Ulugh Beg\'s rule at Kabul and Ghazni, his gardens and scriptorium, the coming of the Yusufzai and the massacre of their chiefs, until his death (1502).',
                 '自卜撒因卒（1469年）起：兀鲁伯统治喀布尔与加兹尼，营造园林与书坊，优素福扎伊部迁入及其首领遭屠，至其卒（1502年）止。')],
              'enwiki;' + CLIO, 'S3-G05-B4 (S180): S176 C047 tested and added (D5 a)')
    THS = add('hisar', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'TJK;UZB;AFG', 'name_en': 'Timurid Hisar', 'name_zh': '希萨尔帖木儿王国',
                        'enwiki': 'Sultan Mahmud Mirza', 'wikidata': 'Q19840388', 'founder_en': 'Sultan Mahmud Mirza', 'founder_zh': '苏丹·马赫穆德·米尔扎'},
              [{'start': 1469, 'end': 1494, 'certainty': 'probable', 'source': 'enwiki',
                'note_en': TAG[0] + APP[0] + 'the Timurid kingdom of Hisar south of the Iron Gate. After failing to hold Herat (March 1469), Sultan Mahmud, Abu Sa\'id\'s second son, was taken to Hisar by its amirs with Sultan Ahmad\'s consent (a choice within the house: investiture) and ruled it as his own: he allied with Umar Shaikh against Samarkand (1470), backed the revolt of Balkh against Husayn Bayqara (1471), took Badakhshan, Kunduz, Khuttalan and Chaghaniyan on his brother Abu Bakr\'s death (1479) and led two campaigns into Kafiristan. Ends 1494: proclaimed sultan at Samarkand on Sultan Ahmad\'s death, he joined Hisar to the Samarkand state. Nominal end: 1497 (his son Mas\'ud, left at Hisar, was blinded by the amir Khusrau Shah). '
                           + 'Labelled Timurid Hisar (a working label; the Wikidata item is the ruler\'s). ' + T_A[0] + 'the Baburnama and Khwandamir.',
                'note_zh': TAG[1] + APP[1] + '铁门以南之希萨尔帖木儿王国。卜撒因次子马赫穆德未能据守赫拉特（1469年3月）后，由希萨尔诸异密在苏丹·艾哈迈德同意下迎至希萨尔（家族内之选立：属册封），自主统治之：联乌马尔·沙黑攻撒马尔罕（1470年），支持巴尔赫反忽辛·拜哈拉（1471年），其弟阿布·伯克尔卒（1479年）后取巴达赫尚、昆都士、胡塔兰与石汗那，两征卡菲里斯坦。1494年止：苏丹·艾哈迈德卒后其于撒马尔罕即位，以希萨尔并入撒马尔罕之国。名义终止：1497年（其子马苏德留镇希萨尔，为异密胡斯劳沙所盲）。'
                           + '以“希萨尔帖木儿王国”为名（工作名；维基数据项为该君主之条目）。' + T_A[1] + '《巴布尔回忆录》与洪德米尔。'}],
              [P(1469, 1494, 'Sultan Mahmud Mirza at Hisar', '希萨尔之马赫穆德·米尔扎',
                 'From Sultan Mahmud\'s installation at Hisar (1469): the alliance against Samarkand (1470), the revolt of Balkh (1471), the acquisition of Badakhshan and Kunduz (1479), the Kafiristan campaigns, until his accession at Samarkand (1494).',
                 '自马赫穆德受迎至希萨尔（1469年）起：联兵攻撒马尔罕（1470年），巴尔赫之叛（1471年），取巴达赫尚与昆都士（1479年），征卡菲里斯坦，至其于撒马尔罕即位（1494年）止。')],
              'enwiki', 'S3-G05-B4 (S180): S176 C047 tested and added (D5 a)')

# ------------------------------------------------------------------ 3. spans of the existing polities (D1, D2; notes restated; nominal years in the standard form)
KRT_S_EN = ('Start 1245 (S180 D1 a): Shams al-Din Muhammad, of a family of Ghur related to the Ghurids, made a sortie from Khaysar and occupied Herat, and the Mongols accepted him as a native local ruler (Iranica "Āl-e Kart"); Möngke confirmed him in his possessions (1251). Under the Mongols and the Ilkhans the Karts kept their own succession, troops and wars (Sistan 1263–1264; Fakhr al-Din destroyed the army Öljeitü sent against Herat, 1306): vassals on the Rus model (S30, v1.21). '
            if A1 else 'Start 1335 (S180 D1 b): the death of the Ilkhan Abu Sa\'id, after which Mu\'izz al-Din Husayn paid tribute only to the claimant Togha Temür and ended it in 1349; before 1335 the Karts are counted as Ilkhanid vassals. Nominal start: 1245 (Shams al-Din Muhammad\'s occupation of Herat, accepted by the Mongols). ')
KRT_S_ZH = ('1245年为始（S180 D1 a）：与古尔王朝有亲之古尔家族之沙姆斯丁·穆罕默德自海萨尔出击而据赫拉特，蒙古接纳其为本土统治者（伊朗百科“阿勒·卡尔特”）；蒙哥确认其领地（1251年）。蒙古与伊儿汗治下卡尔特家族自定继承、自有兵众、自主用兵（锡斯坦1263—1264年；法赫尔丁歼完者都所遣攻赫拉特之军，1306年）：属罗斯模式之藩属（S30，v1.21）。'
            if A1 else '1335年为始（S180 D1 b）：伊儿汗不赛因卒，此后穆伊兹丁·侯赛因仅向觊觎者脱合帖木儿纳贡，1349年止贡；1335年前卡尔特家族计为伊儿汗之藩属。名义起始：1245年（沙姆斯丁·穆罕默德据赫拉特，为蒙古所接纳）。')
d.set_span(KRT, 1, start=KT0, end=1381, start_precision='', end_precision='', certainty='probable', source='enwiki;' + IR_KART + ';' + HOW + ';' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Kart maliks of Herat. ' + KRT_S_EN
                   + 'After the fall of the Ilkhanate Mu\'izz al-Din Husayn defeated the Sarbadars at Zava (1342), campaigned against the Chagatai amirs, stopped paying tribute to Togha Temür (1349) and ruled as an independent sultan; Qazaghan sacked Herat (c. 1358) but the Karts recovered. Ends 1381: Timur took Herat, dismantled its walls and carried off Ghiyath al-Din Pir Ali, who was made his vassal. Nominal end: 1389 (the Karts executed after the revolt of the maliks of Herat; Iranica dates the dynasty to 791/1389). Cliopatria\'s 1344–1384 is a date check. ' + T_A[0] + 'Sayfi Harawi\'s history of Herat and the Persian chronicles within the first half of its years.',
           note_zh=TAG[1] + '赫拉特之卡尔特马利克。' + KRT_S_ZH
                   + '伊儿汗国瓦解后穆伊兹丁·侯赛因于扎瓦败萨尔巴达尔（1342年），征讨察合台诸异密，止向脱合帖木儿纳贡（1349年）而为独立之苏丹；合赞罕焚掠赫拉特（约1358年），然卡尔特家族复国。1381年止：帖木儿取赫拉特，拆其城墙，掳吉亚斯丁·皮尔·阿里而以之为藩臣。名义终止：1389年（赫拉特诸马利克起事后卡尔特家族被处死；伊朗百科定其王朝至791/1389年）。Cliopatria之1344—1384年为date_check。' + T_A[1] + '本政权年代前半段已有赛菲·哈拉维之赫拉特史与波斯编年史。')

CHG_S1_EN = (TAG[0] + 'the Chagatai Khanate in Transoxiana, Zhetysu and the Tarim. From Alghu (1260), who ruled independently of the Great Khan during the Toluid civil war; before 1260 the ulus was an appanage whose khans the Great Khans named and deposed (V1). '
             + ('Kaidu, khan of the Ulus of Ögedei, appointed the khans from 1271 and is stored as effective ruler to his death (1301; title rule v1.10, S180 D3 a). ' if A3 else 'From 1271 to 1306 the khans were appointed by Kaidu and his son Chapar, khans of the Ögedeid Khanate (S180 D3 b): investiture by an overlord within the Chinggisid house, the khanate keeping its own army and wars (Duwa in India and Khorasan). ')
             + 'Duwa took Chapar\'s lands (1306); Kebek reformed the coinage and the administration (1321), Tarmashirin turned to Islam (1331), and the eastern tribes broke away in the 1340s. From 1346 the Qara\'unas amirs (Qazaghan, his son Abdullah, then Amir Husayn) ruled through Chagatayid figurehead khans (title rule v1.10; Roemer, CHIr 6), so the khanate continues (S176 C041); Moghulistan (P00647) broke away in the east (1347). '
             + ('Interrupted 1360: Tughlugh Timur of Moghulistan conquered Transoxiana and left his son Ilyas Khoja as viceroy (S180 D2 a).' if A2 else 'Tughlugh Timur of Moghulistan\'s conquest of Transoxiana (1360–1363) is counted as the khanate\'s restoration under him (S180 D2 b; enwiki), and he is stored as its khan. ')
             + ('' if A2 else 'Ends 1370: Timur killed Amir Husayn at Balkh and installed the Ögedeid Soyurghatmish as his own figurehead khan (the Timurid Empire). ' + T_A[0] + 'Juvaini, Rashid al-Din, Wassaf and the Yuan shi.'))
CHG_S1_ZH = (TAG[1] + '据河中、七河与塔里木之察合台汗国。自1260年阿鲁忽于托雷系内战中自立始；此前该兀鲁思为封地，其汗由大汗任免（V1）。'
             + ('窝阔台兀鲁思之汗海都自1271年起任命察合台诸汗，存为实际统治者至其卒（1301年；名号规则v1.10，S180 D3 a）。' if A3 else '1271—1306年诸汗由窝阔台汗国之汗海都及其子察八儿任命（S180 D3 b）：属成吉思汗家族内宗主之册封，汗国保有自己之军队与战争（都哇征印度与呼罗珊）。')
             + '都哇取察八儿之地（1306年）；怯别改革币制与行政（1321年），答儿麻失里皈依伊斯兰（1331年），东部诸部于1340年代分离。1346年起合赞罕系诸异密（合赞罕、其子阿卜杜拉，继而异密忽辛）以察合台系傀儡汗统治（名号规则v1.10；罗默，《剑桥伊朗史》第6卷），故汗国延续（S176 C041）；东部蒙兀儿斯坦（P00647）分离（1347年）。'
             + ('1360年中断：蒙兀儿斯坦之秃忽鲁帖木儿征服河中，留其子亦里牙思火者为总督（S180 D2 a）。' if A2 else '蒙兀儿斯坦之秃忽鲁帖木儿征服河中（1360—1363年）计为其治下汗国之恢复（S180 D2 b；英文维基），存其为汗。')
             + ('' if A2 else '1370年止：帖木儿于巴尔赫杀异密忽辛，立窝阔台系之锁咬儿哈的迷失为其傀儡汗（帖木儿帝国）。' + T_A[1] + '志费尼、拉施特、瓦萨夫与《元史》。'))
d.set_span(CHG, 1, start=1260, end=1370, start_precision='', end_precision='', certainty='probable', source='enwiki;zhwiki;' + CHIR + ';' + BIRAN, drop_phases=True,
           note_en=CHG_S1_EN, note_zh=CHG_S1_ZH)
if A2:
    d.add_gap(CHG, last_year=1360, resume_year=1363, source='enwiki;' + CHIR,
              reason_en='S180 D2 a: Tughlugh Timur of Moghulistan conquered Transoxiana (1360) and ruled it through his son Ilyas Khoja until the amirs drove the Moghuls out (1363)',
              reason_zh='S180 D2 a：蒙兀儿斯坦之秃忽鲁帖木儿征服河中（1360年），以其子亦里牙思火者治之，至诸异密逐蒙兀儿人（1363年）',
              note_en='After a gap (1361–1362: the Moghul conquest of Transoxiana), the amirs Amir Husayn and Timur defeated Ilyas Khoja and raised Adil-Sultan, then Kabil Shah, as khans of the Chagatai ulus (1363–1364); the same khanate of the Qara\'unas amirs resumes within the 25 years of §3.3. Ends 1370: Timur killed Amir Husayn at Balkh and installed the Ögedeid Soyurghatmish as his own figurehead khan (the Timurid Empire). ' + T_A[0] + 'Juvaini, Rashid al-Din, Wassaf and the Yuan shi.',
              note_zh='经中断（1361—1362年：蒙兀儿征服河中）后，异密忽辛与帖木儿败亦里牙思火者，先后立阿的勒算端、合不勒沙为察合台兀鲁思之汗（1363—1364年）；同一合赞罕系诸异密之汗国于§3.3之二十五年内恢复。1370年止：帖木儿于巴尔赫杀异密忽辛，立窝阔台系之锁咬儿哈的迷失为其傀儡汗（帖木儿帝国）。' + T_A[1] + '志费尼、拉施特、瓦萨夫与《元史》。')

d.set_span(TIM, 1, start=1370, end=1507, start_precision='', end_precision='', certainty='probable', source='enwiki;' + CHIR + ';' + CLIO,
           note_en=TAG[0] + 'the Timurid Empire of Timur and his descendants, at Samarkand and from Shah Rukh at Herat. Starts 1370: Timur, master of the western Chagatai lands after the death of Amir Husayn at Balkh, was proclaimed on 9 April 1370; he ruled as amir through Ögedeid figurehead khans (Soyurghatmish to 1384/1388, Sultan Mahmud to 1402; Roemer, CHIr 6), whom the data does not store as monarchs. He conquered Khwarazm, Khorasan (Herat 1381), Iran, Iraq and the Caucasus, broke the Golden Horde (1391, 1395), sacked Delhi (1398) and defeated the Ottomans at Ankara (1402). '
                   + 'Shah Rukh (1405–1447) won the succession war and ruled from Herat with his son Ulugh Beg at Samarkand. After the succession war of 1447–1451 Abu Sa\'id held Samarkand (1451) and Herat (1459). On his death (1469) Husayn Bayqara took Herat and the line holding Herat continues the empire (S176 R4 a: a rival branch taking the throne is an internal takeover, v1.11), while Samarkand under Abu Sa\'id\'s sons broke away (Timurid Samarkand). '
                   + 'Ends 1507: Muhammad Shaybani took Herat from Husayn\'s sons Badi al-Zaman and Muzaffar Husayn. Cliopatria\'s 1375–1528 is a date check (its later snapshots draw Badi al-Zaman\'s remnants and Babur\'s Kabul). ' + T_A[0] + 'contemporary chronicles (Nizam al-Din Shami, Sharaf al-Din Yazdi, Hafiz-i Abru), Clavijo and Ibn Arabshah.',
           note_zh=TAG[1] + '帖木儿及其后裔之帖木儿帝国，都撒马尔罕，沙哈鲁起都赫拉特。1370年为始：异密忽辛死于巴尔赫后，帖木儿成为西察合台诸地之主，1370年4月9日受推戴；其以异密之名通过窝阔台系傀儡汗统治（锁咬儿哈的迷失至1384/1388年，速檀马合木至1402年；罗默，《剑桥伊朗史》第6卷），本数据不存其为君主。其征服花剌子模、呼罗珊（赫拉特1381年）、伊朗、伊拉克与高加索，击破金帐汗国（1391、1395年），洗劫德里（1398年），于安卡拉败奥斯曼（1402年）。'
                   + '沙哈鲁（1405—1447年）赢得继承战争，以赫拉特为都，其子兀鲁伯镇撒马尔罕。1447—1451年继承战争后卜撒因据撒马尔罕（1451年）与赫拉特（1459年）。其卒（1469年）后忽辛·拜哈拉取赫拉特，据赫拉特之一系延续帝国（S176 R4 a：宗室旁支夺位属内部夺权，v1.11），卜撒因诸子之撒马尔罕则分立（撒马尔罕帖木儿王国）。'
                   + '1507年止：穆罕默德·昔班尼自忽辛之子巴迪·扎曼与穆扎法尔·侯赛因手中取赫拉特。Cliopatria之1375—1528年为date_check（其后期快照绘巴迪·扎曼之残部与巴布尔之喀布尔）。' + T_A[1] + '同时代编年史（尼扎姆丁·沙米、沙拉夫丁·雅兹迪、哈菲兹·阿卜鲁）、克拉维霍与伊本·阿拉伯沙。')

d.set_span(UZK, 1, start=1428, end=1471, start_precision='', end_precision='', certainty='probable', source='enwiki',
           note_en=TAG[0] + 'the khanate of Abu\'l-Khayr Khan and the Shaybanid (Abu\'l-Khayrid) Uzbeks. Starts 1428: released after Jumaduq\'s defeat, the young Shaybanid Abu\'l-Khayr was raised khan on the Tura river around Chimgi-Tura (Tyumen), deposed the khan of Sibir, Hajji Muhammad, and united the nomads of the Shibanid ulus; he took Urgench (1430–1431), defeated rival khans near Astrakhan, seized the towns of the middle Syr Darya and moved to Sighnaq (1446), and helped Abu Sa\'id to Samarkand (1451), who then paid him tribute. The Oirats defeated him (c. 1457) and the sultans Kerei and Janibek led many tribes away (the Kazakh Khanate, P00733). '
                   + 'Ends 1471: Abu\'l-Khayr died on campaign against the Kazakhs (1468) and his son Sheikh Haidar was killed by the rival khan Ibak (1471), whose khanate at Chimgi-Tura is the Khanate of Sibir. Nominal end: 1500 (Abu\'l-Khayr\'s grandson Muhammad Shaybani, a refugee and then a Moghul vassal, began the conquest of Transoxiana; the Khanate of Bukhara, P00762). Labelled Uzbek Khanate (the enwiki title; Kazakh historians question the term). ' + T_A[0] + 'the Tarikh-i Abu\'l-Khayr Khani and the Timurid chronicles.',
           note_zh=TAG[1] + '阿布勒海尔汗之汗国与昔班系（阿布勒海尔系）乌兹别克。1428年为始：术马都黑败亡后获释之青年昔班系王子阿布勒海尔，在成吉-图拉（秋明）一带之图拉河上被立为汗，废西伯利亚之汗哈只·穆罕默德，统一昔班兀鲁思之游牧部众；取玉龙杰赤（1430—1431年），于阿斯特拉罕附近败诸敌汗，夺锡尔河中游诸城而迁昔格纳黑（1446年），助卜撒因取撒马尔罕（1451年），后者遂向其纳贡。瓦剌败之（约1457年），克烈与贾尼别克二苏丹率众多部落离去（哈萨克汗国，P00733）。'
                   + '1471年止：阿布勒海尔征哈萨克途中卒（1468年），其子谢赫·海达尔为敌汗伊巴克所杀（1471年），后者据成吉-图拉之汗国即西伯利亚汗国。名义终止：1500年（阿布勒海尔之孙穆罕默德·昔班尼由流亡者而为蒙兀儿之藩属，始征河中；布哈拉汗国，P00762）。以“乌兹别克汗国”为名（英文维基标题；哈萨克史家质疑此称）。' + T_A[1] + '《阿布勒海尔汗史》与帖木儿朝编年史。')

d.set_span(SIB, 1, start=1468, end=1598, start_precision='', end_precision='', certainty='probable', source='enwiki;' + CLIO,
           note_en=TAG[0] + 'the khanate of Tyumen and Sibir in western Siberia (S176 C050). Starts 1468: on Abu\'l-Khayr\'s death Ibak, of a junior Shaybanid branch, made Chimgi-Tura (Tyumen) the seat of an independent khanate, killed the Taibugid Mar and Abu\'l-Khayr\'s son Sheikh Haidar, and killed Akhmat of the Great Horde (1481). Around 1495 Mar\'s grandson Muhammad, of the Taibugid house of the forest peoples, killed Ibak and moved the capital to Isker (Qashliq) on the Irtysh, while Ibak\'s kin held Tyumen for some years (stored as rival claimants); the Taibugids Yadgar and Bekbulat greeted Ivan IV after Kazan (1552) and paid a limited tribute (V2: tribute is no failure). Ibak\'s grandson Kuchum took the throne (1563), stopped the tribute (1573) and raided Perm; Yermak took Isker (1582), but Kuchum killed him (1584) and fought on with his army against the Russian forts. '
                   + 'Ends 1598: Voeikov defeated Kuchum at the Irmen on the Ob and the West Siberian tribes swore allegiance to the tsar. Nominal start: c. 1420 (Hajji Muhammad, the first khan at Chimgi-Tura; Cliopatria from 1429). Labelled Khanate of Sibir, with Tyumen Khanate as its name to c. 1495. ' + T_A[0] + 'the Siberian chronicles (Esipov, Stroganov) and Muscovite records.',
           note_zh=TAG[1] + '西西伯利亚之秋明与西伯利亚汗国（S176 C050）。1468年为始：阿布勒海尔卒后，昔班系旁支之伊巴克以成吉-图拉（秋明）为独立汗国之驻地，杀泰布加家族之马尔与阿布勒海尔之子谢赫·海达尔，又杀大帐汗阿黑麻（1481年）。约1495年马尔之孙、森林诸部之泰布加家族之穆罕默德杀伊巴克，迁都额尔齐斯河畔之伊斯克尔（卡什雷克），伊巴克之族人仍据秋明数年（存为竞争者）；泰布加家族之叶季格尔与别克布拉特于伊凡四世取喀山后致贺（1552年）并纳有限之贡（V2：纳贡不为不合）。伊巴克之孙库楚汗夺位（1563年），止贡（1573年）并袭彼尔姆；叶尔马克取伊斯克尔（1582年），然库楚汗杀之（1584年），以其军与俄国诸堡续战。'
                   + '1598年止：沃耶伊科夫于鄂毕河畔之伊尔门河败库楚汗，西西伯利亚诸部宣誓效忠沙皇。名义起始：约1420年（成吉-图拉之首位汗哈只·穆罕默德；Cliopatria自1429年起）。以“西伯利亚汗国”为名，约1495年前称秋明汗国。' + T_A[1] + '西伯利亚编年史（叶西波夫、斯特罗加诺夫）与莫斯科档案。')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(KRT, ([P(1245, 1278, 'Shams al-Din Muhammad', '沙姆斯丁·穆罕默德',
            'From the occupation of Herat (1245): the campaign into India with Sali Noyan (1246), Möngke\'s confirmation (1251), the clash with the Mongols (1258) and the visits to Hülegü and Abaqa, the conquest of Sistan (1263–1264), until his poisoning at Tabriz (1278).',
            '自据赫拉特（1245年）起：随撒里那颜入印度（1246年），蒙哥确认（1251年），与蒙古冲突（1258年）及朝见旭烈兀与阿八哈，征服锡斯坦（1263—1264年），至其于大不里士被毒杀（1278年）止。'),
          P(1278, 1329, 'Rukn al-Din, Fakhr al-Din and Ghiyath al-Din under the Ilkhans', '伊儿汗治下之鲁克丁、法赫尔丁与吉亚斯丁',
            'From Rukn al-Din\'s accession (1278): Fakhr al-Din\'s rule for his father, the surrender of Nawruz (1297), the destruction of Öljeitü\'s army at Herat (1306), Ghiyath al-Din\'s visits to the Ilkhan, the siege by the Chagatai prince Yasa\'ur (1319–1320), the execution of Amir Chupan (1327), until Ghiyath al-Din\'s death (1329).',
            '自鲁克丁即位（1278年）起：法赫尔丁代父治国，交出那兀鲁思（1297年），于赫拉特歼完者都之军（1306年），吉亚斯丁朝见伊儿汗，察合台王子牙撒兀儿围城（1319—1320年），处死异密出班（1327年），至吉亚斯丁卒（1329年）止。')] if A1 else [])
         + [P(1329 if A1 else 1335, 1370, 'Mu\'izz al-Din Husayn' if A1 else 'Independence under Mu\'izz al-Din Husayn', '穆伊兹丁·侯赛因' if A1 else '穆伊兹丁·侯赛因治下之独立',
              ('From Ghiyath al-Din\'s death (1329): the short reigns of his sons, Mu\'izz al-Din Husayn\'s accession (1332), ' if A1 else 'From the death of the Ilkhan Abu Sa\'id (1335): ')
              + 'tribute to Togha Temür, victory over the Sarbadars at Zava (1342), the end of the tribute (1349), Qazaghan\'s sack of Herat (c. 1358), until Husayn\'s death (1370).',
              ('自吉亚斯丁卒（1329年）起：其诸子短暂在位，穆伊兹丁·侯赛因即位（1332年），' if A1 else '自伊儿汗不赛因卒（1335年）起：') + '向脱合帖木儿纳贡，于扎瓦败萨尔巴达尔（1342年），止贡（1349年），合赞罕焚掠赫拉特（约1358年），至侯赛因卒（1370年）止。'),
            P(1370, 1381, 'Ghiyath al-Din Pir Ali', '吉亚斯丁·皮尔·阿里',
              'From Pir Ali\'s accession (1370): the division with his stepbrother Malik Muhammad at Sarakhs, the war with the Sarbadars and the capture of Nishapur (c. 1375), the marriage alliance with Timur (c. 1376) and his refusal to attend Timur\'s council, until Timur took Herat (1381).',
              '自皮尔·阿里即位（1370年）起：与据萨拉赫斯之异母弟马利克·穆罕默德分地，与萨尔巴达尔交战并取内沙布尔（约1375年），与帖木儿联姻（约1376年）而拒赴其会，至帖木儿取赫拉特（1381年）止。')],
   src='enwiki;' + IR_KART)
rp(CHG, [P(1260, 1271, 'Alghu and Baraq', '阿鲁忽与八剌',
           'From Alghu\'s independence (1260): his conquest of Khwarazm and Transoxiana in the Toluid civil war, Mubarak Shah, Baraq sent by Kublai (1266), the war with Kaidu and the Talas settlement (1269), Baraq\'s defeat at Herat (1270), until his death (1271).',
           '自阿鲁忽自立（1260年）起：于托雷系内战中征服花剌子模与河中，木八剌沙，忽必烈遣八剌（1266年），与海都交战及怛逻斯之约（1269年），八剌败于赫拉特（1270年），至其卒（1271年）止。'),
         P(1271, 1306, 'Kaidu\'s hegemony' if A3 else 'Under Kaidu\'s overlordship', '海都之霸权' if A3 else '海都宗主之下',
           'From Kaidu\'s enthronement after Talas (1271): Negübei and Buqa Temür, Abaqa\'s sack of Bukhara (1273), Duwa\'s appointment (1282), the war with the Yuan (Beshbaliq 1286, Karakorum 1301), Duwa\'s raids into India (Kili 1299), Kaidu\'s death (1301), the peace with the Yuan (1304), until Duwa took Chapar\'s lands (1306).',
           '自怛逻斯后海都即位（1271年）起：聂古伯与不花帖木儿，阿八哈洗劫布哈拉（1273年），任命都哇（1282年），与元交战（别失八里1286年、哈剌和林1301年），都哇入侵印度（基利之战1299年），海都卒（1301年），与元议和（1304年），至都哇取察八儿之地（1306年）止。'),
         P(1306, 1318, 'Duwa\'s sons', '都哇诸子',
           'From the end of the Ögedeid realm (1306): Duwa\'s death (1307), Könchek and Taliqu, Kebek and the kurultai that raised Esen Buqa (1309–1310), the war with the Ilkhanate and the Yuan invasion of Issyk-Kul (1315–1316), Yasa\'ur\'s revolt in Khorasan, until Esen Buqa\'s death (1318).',
           '自窝阔台国家告终（1306年）起：都哇卒（1307年），宽阇与塔里忽，怯别与推立也先不花之忽里台（1309—1310年），与伊儿汗国交战及元军入伊塞克湖（1315—1316年），牙撒兀儿于呼罗珊之叛，至也先不花卒（1318年）止。'),
         P(1318, 1334, 'Kebek and Tarmashirin', '怯别与答儿麻失里',
           'From Kebek\'s return (1318): the peace with the Ilkhans and the Yuan, his coinage reform (the kebeki dinars, 1321) and palace at Qarshi, his brothers Eljigidey and Duwa Temür, Tarmashirin\'s conversion and raid to Delhi, until the rising of the eastern tribes that overthrew him (1334).',
           '自怯别复位（1318年）起：与伊儿汗及元议和，币制改革（怯别第纳尔，1321年）与卡尔希宫殿，其兄弟燕只吉台与都来帖木儿，答儿麻失里皈依伊斯兰并袭德里，至东部诸部起事推翻之（1334年）止。'),
         P(1334, 1346, 'The last khans of the united ulus', '统一兀鲁思之末代诸汗',
           'From Buzan\'s accession (1334): Changshi and the Christian mission at Almaliq, Ali Sultan\'s persecution (1339), the split between east and west, Qazan Khan in Transoxiana, until Qazaghan killed Qazan (1346).',
           '自不赞即位（1334年）起：敞失与阿力麻里之基督教传教，阿里算端之迫害（1339年），东西分裂，合赞算端据河中，至合赞罕杀合赞（1346年）止。')]
         + ([P(1346, 1360, 'Qazaghan and the Qara\'unas amirs', '合赞罕与合剌兀纳斯诸异密',
               'From Qazaghan\'s victory over Qazan (1346): the figurehead khans Danishmandchi and Bayan Qulï, the tribute of Herat (1351), Qazaghan\'s murder (1357) and his son Abdullah\'s fall (1358), the rule of Hajji Beg and Buyan Suldus, until Tughlugh Timur\'s invasion (1360).',
               '自合赞罕败合赞（1346年）起：傀儡汗答失蛮察与拜延忽里，赫拉特纳贡（1351年），合赞罕遇刺（1357年）及其子阿卜杜拉失势（1358年），哈只·别与不颜·速勒都思当政，至秃忽鲁帖木儿入侵（1360年）止。'),
             P(1363, 1370, 'Amir Husayn and Timur', '异密忽辛与帖木儿',
               'Short phase: the khanate of the amirs restored after the Moghul conquest lasted seven years. From the expulsion of Ilyas Khoja (1363): Adil-Sultan and Kabil Shah, the Battle of the Mire (1365), the siege of Samarkand by the Moghuls, Amir Husayn\'s rule from Balkh and his break with Timur, until Timur took Balkh (1370).',
               '短阶段：蒙兀儿征服后恢复之异密汗国仅存七年。自逐亦里牙思火者（1363年）起：阿的勒算端与合不勒沙，泥沼之战（1365年），蒙兀儿围撒马尔罕，异密忽辛据巴尔赫统治及与帖木儿决裂，至帖木儿取巴尔赫（1370年）止。')] if A2 else
            [P(1346, 1358, 'Qazaghan and the Qara\'unas amirs', '合赞罕与合剌兀纳斯诸异密',
               'From Qazaghan\'s victory over Qazan (1346): the figurehead khans Danishmandchi and Bayan Qulï, the tribute of Herat (1351), Qazaghan\'s murder (1357), until his son Abdullah killed Bayan Qulï and fell (1358).',
               '自合赞罕败合赞（1346年）起：傀儡汗答失蛮察与拜延忽里，赫拉特纳贡（1351年），合赞罕遇刺（1357年），至其子阿卜杜拉杀拜延忽里而失势（1358年）止。'),
             P(1358, 1370, 'Tughlugh Timur, Amir Husayn and Timur', '秃忽鲁帖木儿、异密忽辛与帖木儿',
               'From Shah Temür\'s brief reign (1358): the anarchy of the amirs, Tughlugh Timur\'s conquest (1360–1363), the expulsion of Ilyas Khoja, Adil-Sultan and Kabil Shah, the Battle of the Mire (1365), until Timur took Balkh (1370).',
               '自铁穆尔沙短暂在位（1358年）起：诸异密混战，秃忽鲁帖木儿征服（1360—1363年），逐亦里牙思火者，阿的勒算端与合不勒沙，泥沼之战（1365年），至帖木儿取巴尔赫（1370年）止。')]),
   src='enwiki;zhwiki;' + CHIR)
rp(TIM, [P(1370, 1405, 'Timur', '帖木儿',
           'From Timur\'s proclamation at Balkh (1370): the wars with the Sufis of Khwarazm and the Moghuls, Herat (1381), the conquest of Iran and the Caucasus, the wars with Toqtamysh (Kondurcha 1391, Terek 1395), Delhi (1398), Syria and Baghdad (1400–1401), Ankara (1402), until his death on the march to China (1405).',
           '自帖木儿于巴尔赫受推戴（1370年）起：与花剌子模苏非王朝及蒙兀儿交战，取赫拉特（1381年），征服伊朗与高加索，与脱脱迷失交战（昆都尔察1391年、捷列克1395年），洗劫德里（1398年），叙利亚与巴格达（1400—1401年），安卡拉之战（1402年），至其征明途中卒（1405年）止。'),
         P(1405, 1447, 'Shah Rukh', '沙哈鲁',
           'From Timur\'s death (1405): the succession war with Khalil Sultan and Pir Muhammad, Shah Rukh at Herat and Ulugh Beg at Samarkand (1409), the campaigns against the Qara Qoyunlu (1420–1435), the embassies to the Ming, Ulugh Beg\'s observatory and Baysunghur\'s library, until Shah Rukh\'s death (1447).',
           '自帖木儿卒（1405年）起：与哈里勒·苏丹及皮儿·马黑麻之继承战争，沙哈鲁据赫拉特、兀鲁伯镇撒马尔罕（1409年），征黑羊王朝（1420—1435年），遣使明朝，兀鲁伯之天文台与拜松忽儿之书库，至沙哈鲁卒（1447年）止。'),
         P(1447, 1451, 'The succession war after Shah Rukh', '沙哈鲁身后之继承战争',
           'Short phase: the civil war of 1447–1451 is a phase under S176 R4 a. From Shah Rukh\'s death (1447): Ulugh Beg\'s reign and murder by his son Abd al-Latif (1449), Abdullah, Abu\'l-Qasim Babur at Herat, until Abu Sa\'id took Samarkand with Uzbek help (1451).',
           '短阶段：1447—1451年内战依S176 R4 a为一阶段。自沙哈鲁卒（1447年）起：兀鲁伯在位并为其子阿卜杜勒·拉提夫所杀（1449年），阿卜杜拉，阿布勒·卡西姆·巴布尔据赫拉特，至卜撒因借乌兹别克之助取撒马尔罕（1451年）止。'),
         P(1451, 1469, 'Abu Sa\'id Mirza', '卜撒因',
           'From Abu Sa\'id\'s capture of Samarkand (1451): the tribute to Abu\'l-Khayr, the support of Yunus Khan in Moghulistan, Herat (1459), the appanages of his sons (Ferghana, Kabul, Hisar), the campaign into Azerbaijan, until his capture and execution by Uzun Hasan (1469).',
           '自卜撒因取撒马尔罕（1451年）起：向阿布勒海尔纳贡，扶羽奴思汗于蒙兀儿斯坦，取赫拉特（1459年），分封诸子（费尔干纳、喀布尔、希萨尔），进军阿塞拜疆，至为乌尊·哈桑所擒杀（1469年）止。'),
         P(1469, 1507, 'Husayn Bayqara at Herat', '赫拉特之忽辛·拜哈拉',
           'From Husayn Bayqara\'s proclamation at Herat (1469): Yadgar Muhammad\'s six weeks (1470), the wars with Sultan Ahmad of Samarkand, Ali-Shir Nava\'i, Jami and Bihzad at court, the revolts of his sons, the advance of the Uzbeks, Husayn\'s death (1506), until Shaybani took Herat from his sons (1507).',
           '自忽辛·拜哈拉于赫拉特即位（1469年）起：亚迪加尔·穆罕默德六周之政（1470年），与撒马尔罕之苏丹·艾哈迈德交战，宫廷有纳瓦依、贾米与毕赫扎德，诸子叛乱，乌兹别克进逼，忽辛卒（1506年），至昔班尼自其诸子手中取赫拉特（1507年）止。')],
   src='enwiki;' + CHIR)
rp(UZK, [P(1428, 1446, 'Abu\'l-Khayr at Chimgi-Tura', '成吉-图拉之阿布勒海尔',
           'From Abu\'l-Khayr\'s election on the Tura (1428): the defeat of Hajji Muhammad of Sibir, the occupation of Urgench (1430–1431), the victories over rival khans near Astrakhan, until he took the Syr Darya towns and moved to Sighnaq (1446).',
           '自阿布勒海尔于图拉河上被推立（1428年）起：败西伯利亚之哈只·穆罕默德，占玉龙杰赤（1430—1431年），于阿斯特拉罕附近败诸敌汗，至取锡尔河诸城而迁昔格纳黑（1446年）止。'),
         P(1446, 1457, 'Abu\'l-Khayr at Sighnaq', '昔格纳黑之阿布勒海尔',
           'From the move to Sighnaq (1446): the Syr Darya towns (Uzgend, Suzak), the victory over Mustafa Khan of the left wing, the alliance with Abu Sa\'id and his tribute (1451), until the Oirat invasion (c. 1457).',
           '自迁昔格纳黑（1446年）起：锡尔河诸城（讹迹邗、苏扎克），败左翼之穆斯塔法汗，联卜撒因并受其贡（1451年），至瓦剌入侵（约1457年）止。'),
         P(1457, 1471, 'Defeat by the Oirats and the Kazakh secession', '败于瓦剌与哈萨克分离',
           'From the Oirat victory near Sighnaq (c. 1457): Kerei and Janibek\'s departure to Moghulistan, the war with the Kazakhs, Abu\'l-Khayr\'s death on campaign (1468), until Ibak killed Sheikh Haidar (1471).',
           '自瓦剌于昔格纳黑附近获胜（约1457年）起：克烈与贾尼别克迁往蒙兀儿斯坦，与哈萨克交战，阿布勒海尔卒于军中（1468年），至伊巴克杀谢赫·海达尔（1471年）止。')])
rp(SIB, [P(1468, 1495, 'Ibak Khan at Chimgi-Tura', '成吉-图拉之伊巴克汗',
           'From Ibak\'s khanate at Chimgi-Tura (1468): the killing of the Taibugid Mar and of Sheikh Haidar (1471), the Muscovite expedition of Kurbsky (1483), Ibak\'s killing of Akhmat of the Great Horde (1481) and his embassies to Moscow, until Muhammad Taibuga killed him (c. 1495).',
           '自伊巴克于成吉-图拉建汗国（1468年）起：杀泰布加家族之马尔与谢赫·海达尔（1471年），伊巴克杀大帐汗阿黑麻（1481年）并遣使莫斯科，莫斯科库尔布斯基之远征（1483年），至穆罕默德·台不花杀之（约1495年）止。'),
         P(1495, 1563, 'The Taibugids at Isker', '伊斯克尔之泰布加家族',
           'From the move to Isker (c. 1495): Muhammad\'s brief rule in Kazan (1496), the Shaybanid rivals at Tyumen, Qasim and Yadgar, the embassy to Ivan IV after Kazan (1552) and the tribute (1555), the war with Kuchum (from 1556), until Kuchum took the throne (1563).',
           '自迁都伊斯克尔（约1495年）起：穆罕默德短暂统治喀山（1496年），昔班系竞争者据秋明，卡西姆与叶季格尔，伊凡四世取喀山后遣使（1552年）并纳贡（1555年），与库楚汗交战（1556年起），至库楚汗夺位（1563年）止。'),
         P(1563, 1598, 'Kuchum Khan', '库楚汗',
           'From Kuchum\'s seizure of the throne (1563): the spread of Islam, the end of the tribute and the raids on Perm (1573), Yermak\'s expedition and the fall of Isker (1582), Yermak\'s death (1584), the Russian forts of Tobolsk (1587) and Tara (1594), until the Irmen (1598).',
           '自库楚汗夺位（1563年）起：推广伊斯兰教，止贡并袭彼尔姆（1573年），叶尔马克远征与伊斯克尔失陷（1582年），叶尔马克之死（1584年），俄国筑托博尔斯克（1587年）与塔拉（1594年）诸堡，至伊尔门河之战（1598年）止。')])

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; zhwiki and the independent sources cross-check)
B4 = [KRT, CHG, TIM, UZK, SIB]
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in B4}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else ('unknown' if s != '' and sp != 'floruit' else ''),
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
MALIK, AMIR, KHAN, KHANK, SULTAN = 'title.malik', 'title.amir', 'title.khan', 'title.khan_kehan', 'title.sultan'

# --- Karts (enwiki "Kart dynasty"; Iranica "Āl-e Kart")
LK = ('enwiki "Kart dynasty"; Iranica "Āl-e Kart"', '英文维基“卡尔特王朝”；伊朗百科“阿勒·卡尔特”')
SK = 'enwiki;' + IR_KART
DROP('R009804', 'S180: Rukn al-Din Abu Bakr, Shams al-Din\'s father, held Khaysar under the Ghurids and the Mongols; Herat was taken by his son (1245, Iranica): before the span')
if A1:
    R(KRT, 'R009805', 'Shams al-Din Muhammad', '沙姆斯丁·穆罕默德', 1245, 1278, MALIK, lst=LK, src=SK, x_en='took Herat c. 1245; confirmed by Möngke (1251); poisoned at Tabriz in January 1278', x_zh='约1245年取赫拉特；蒙哥确认（1251年）；1278年1月于大不里士被毒杀')
    R(KRT, 'R009806', 'Rukn al-Din', '鲁克丁', 1278, 1305, MALIK, lst=LK, src=SK, x_en='the first to take the title malik (enwiki; Iranica gives it to his father too); effective power with his son Fakhr al-Din; died at Khaysar 3 September 1305', x_zh='首位称马利克者（英文维基；伊朗百科谓其父已称之）；实权在其子法赫尔丁；1305年9月3日卒于海萨尔')
    R(KRT, 'R009807', 'Fakhr al-Din', '法赫尔丁', 1305, 1307, MALIK, lst=LK, src=SK, x_en='destroyed the army Öljeitü sent against Herat (1306); died 26 February 1307', x_zh='歼完者都所遣攻赫拉特之军（1306年）；1307年2月26日卒')
    R(KRT, 'R009808', 'Ghiyath al-Din', '吉亚斯丁', 1307, 1329, MALIK, lst=LK, src=SK, x_en='brother of Fakhr al-Din; withstood Yasa\'ur\'s siege (1319–1320); executed Amir Chupan at Abu Sa\'id\'s demand (1327)', x_zh='法赫尔丁之弟；抵御牙撒兀儿之围（1319—1320年）；应不赛因之求处死异密出班（1327年）')
    R(KRT, '', 'Shams al-Din Muhammad II', '沙姆斯丁·穆罕默德二世', 1329, 1330, MALIK, lst=LK, src=SK, x_en='eldest son of Ghiyath al-Din (dates from the succession of his three sons; the list gives no years)', x_zh='吉亚斯丁之长子（年代据其三子相继推定；列表未载年份）', cert='disputed')
    R(KRT, '', 'Hafiz', '哈菲兹', 1330, 1332, MALIK, lst=LK, src=SK, x_en='second son of Ghiyath al-Din (dates estimated as above)', x_zh='吉亚斯丁之次子（年代推定同上）', cert='disputed')
else:
    for rid, nm in (('R009805', 'Shams al-Din Muhammad (1245–1278)'), ('R009806', 'Rukn al-Din (1278–1305)'), ('R009807', 'Fakhr al-Din (1305–1307)'), ('R009808', 'Ghiyath al-Din (1307–1329)')):
        DROP(rid, f'S180 D1 b: {nm} ruled as an Ilkhanid vassal before the span (nominal start)')
R(KRT, 'R009809', 'Mu\'izz al-Din Husayn', '穆伊兹丁·侯赛因', 1332 if A1 else 1335, 1370, MALIK, lst=LK, src=SK,
  x_en=('acceded four years before Abu Sa\'id\'s death (1332; legacy 1329 corrected); ' if A1 else 'acceded 1332 (row clipped to the span, D1 b); ') + 'victor of Zava (1342); ruled as an independent sultan after ending the tribute to Togha Temür (1349)',
  x_zh=('不赛因卒前四年即位（1332年；旧数据1329年已改正）；' if A1 else '1332年即位（本行按D1 b截至起年）；') + '扎瓦之战胜者（1342年）；止向脱合帖木儿纳贡（1349年）后为独立之苏丹')
R(KRT, 'R009810', 'Ghiyath al-Din Pir Ali', '吉亚斯丁·皮尔·阿里', 1370, 1381, MALIK, lst=LK, src=SK, x_en='carried off to Samarkand when Timur took Herat (1381); Timur\'s vassal until the revolt of 1382; executed c. 1383 (the infobox gives 1370–1389)', x_zh='帖木儿取赫拉特时被掳至撒马尔罕（1381年）；为帖木儿藩臣至1382年之乱；约1383年被处死（信息框作1370—1389年）')

# --- Chagatai khans (enwiki "List of Chagatai khans"; zhwiki "察合台汗国" tables; Roemer, CHIr 6)
LC = ('enwiki "List of Chagatai khans"; zhwiki "察合台汗国"', '英文维基“察合台汗列表”；中文维基“察合台汗国”')
SC = 'enwiki;zhwiki'
R(CHG, 'R009509', 'Alghu', '阿鲁忽', 1260, 1266, KHANK, lst=LC, src=SC, x_en='grandson of Chagatai, sent by Ariq Böke, sided with Kublai and ruled on his own', x_zh='察合台之孙，阿里不哥所遣，后附忽必烈而自主')
R(CHG, 'R009511', 'Mubarak Shah', '木八剌沙', 1266, 1266, KHANK, lst=LC, src=SC, x_en='second reign; the first Muslim khan; deposed by Baraq', x_zh='第二次在位；首位穆斯林汗；为八剌所废')
R(CHG, 'R009512', 'Ghiyas-ud-din Baraq', '八剌', 1266, 1271, KHANK, lst=LC, src=SC, x_en='sent by Kublai; defeated at Herat (22 July 1270); died August 1271 (the list gives 1266–1270; zhwiki 1266–1271)', x_zh='忽必烈所遣；败于赫拉特（1270年7月22日）；1271年8月卒（英文列表作1266—1270年；中文维基作1266—1271年）')
R(CHG, 'R009514', 'Negübei', '聂古伯', 1271, 1272, KHANK, lst=LC, src=SC, x_en='appointed by Kaidu (1271), rebelled and fled; killed by Buqa Temür (legacy 1270 corrected)', x_zh='海都所立（1271年），叛而出奔；为不花帖木儿所杀（旧数据1270年已改正）')
R(CHG, 'R009517', 'Buqa Temür', '不花帖木儿', 1272, 1282, KHANK, lst=LC, src=SC, x_en='made khan by Kaidu; date of death uncertain (zhwiki 秃里帖木儿, 1271–1272)', x_zh='海都立为汗；卒年不确（中文维基作秃里帖木儿，1271—1272年）', cert='disputed')
R(CHG, 'R009519', 'Duwa', '都哇', 1282, 1307, KHANK, lst=LC, src=SC, x_en='son of Baraq, appointed by Kaidu (1282); took Chapar\'s lands (1306); died 1307 (zhwiki 1272–1306)', x_zh='八剌之子，海都所立（1282年）；取察八儿之地（1306年）；1307年卒（中文维基作1272—1306年）')
R(CHG, 'R009521', 'Könchek', '宽阇', 1307, 1308, KHANK, lst=LC, src=SC)
R(CHG, 'R009523', 'Taliqu', '塔里忽', 1308, 1309, KHANK, lst=LC, src=SC, x_en='brother of Buqa Temür; killed by Duwa\'s family at a banquet', x_zh='不花帖木儿之弟；于宴中为都哇家族所杀')
R(CHG, 'R009524', 'Kebek', '怯别', 1309, 1310, KHANK, lst=LC, src=SC, x_en='first reign; yielded the throne to his brother Esen Buqa at a kurultai', x_zh='第一次在位；于忽里台让位于其兄也先不花')
R(CHG, 'R009525', 'Esen Buqa I', '也先不花', 1310, 1318, KHANK, lst=LC, src=SC, x_en='zhwiki gives 1310–1320', x_zh='中文维基作1310—1320年')
R(CHG, 'R009527', 'Kebek', '怯别', 1318, 1325, KHANK, lst=LC, src=SC, x_en='second reign; the kebeki coinage reform (1321) and the palace at Qarshi (zhwiki 1320–1326)', x_zh='第二次在位；怯别币制改革（1321年）与卡尔希宫殿（中文维基作1320—1326年）')
R(CHG, 'R009529', 'Eljigidey', '燕只吉台', 1325, 1329, KHANK, lst=LC, src=SC, x_en='reigned only months according to the khanate article; the list gives 1325–1329', x_zh='汗国条目谓仅在位数月；列表作1325—1329年', cert='disputed')
R(CHG, 'R009532', 'Duwa Temür', '都来帖木儿', 1329, 1330, KHANK, lst=LC, src=SC)
R(CHG, 'R009534', 'Tarmashirin', '答儿麻失里', 1331, 1334, KHANK, lst=LC, src=SC, x_en='converted to Islam as Ala al-Din; raided Delhi; overthrown by the eastern tribes (zhwiki 1330–1334)', x_zh='皈依伊斯兰，号阿老丁；袭德里；为东部诸部所推翻（中文维基作1330—1334年）')
R(CHG, 'R009536', 'Buzan', '不赞', 1334, 1335, KHANK, lst=LC, src=SC)
R(CHG, 'R009538', 'Changshi', '敞失', 1335, 1338, KHANK, lst=LC, src=SC)
R(CHG, 'R009540', 'Yesun Temur', '也孙帖木儿', 1338, 1342, KHANK, lst=LC, src=SC, x_en='zhwiki gives 1338–1339', x_zh='中文维基作1338—1339年', cert='disputed')
R(CHG, 'R009542', 'Ali Sultan', '阿里算端', 1342, 1342, KHANK, lst=LC, src=SC, x_en='an Ögedeid; persecuted the Christians of Almaliq (1339; zhwiki 1339–1342)', x_zh='窝阔台系；迫害阿力麻里之基督徒（1339年；中文维基作1339—1342年）', cert='disputed')
R(CHG, 'R009544', 'Muhammad I ibn Pulad', '麻哈没的', 1342, 1343, KHANK, lst=LC, src=SC)
R(CHG, 'R009546', 'Qazan Khan', '合赞算端', 1343, 1346, KHANK, lst=LC, src=SC, x_en='son of Yasa\'ur; ruled Transoxiana from Qarshi; killed by Amir Qazaghan (1346)', x_zh='牙撒兀儿之子；据卡尔希统治河中；为异密合赞罕所杀（1346年）')
R(CHG, 'R009547', 'Danishmandchi', '答失蛮察', 1346, 1348, KHANK, lst=LC, src=SC, x_en='an Ögedeid figurehead khan of Qazaghan (legacy end 1346 corrected)', x_zh='合赞罕所立之窝阔台系傀儡汗（旧数据止年1346年已改正）')
R(CHG, '', 'Bayan Qulï', '拜延忽里', 1348, 1358, KHANK, lst=LC, src=SC, x_en='figurehead khan of Qazaghan and his son Abdullah, who killed him (1358)', x_zh='合赞罕及其子阿卜杜拉所立之傀儡汗，为后者所杀（1358年）')
R(CHG, '', 'Shah Temür', '铁穆尔沙', 1358, 1358, KHANK, lst=LC, src=SC, x_en='figurehead khan of Abdullah', x_zh='阿卜杜拉所立之傀儡汗')
if not A2:
    R(CHG, '', 'Tughlugh Timur', '秃忽鲁帖木儿', 1360, 1363, KHANK, lst=LC, src=SC, x_en='khan of Moghulistan (P00647), who conquered Transoxiana; counted here as khan of the restored khanate (S180 D2 b)', x_zh='蒙兀儿斯坦之汗（P00647），征服河中；此处计为恢复之汗国之汗（S180 D2 b）')
R(CHG, '', 'Adil-Sultan', '阿的勒算端', 1363, 1364, KHANK, lst=LC, src=SC, x_en='raised by the tribes after Ilyas Khoja left (1363)', x_zh='亦里牙思火者离去后诸部所立（1363年）', sp='exact')
R(CHG, '', 'Kabil Shah', '合不勒沙', 1364, 1370, KHANK, lst=LC, src=SC, x_en='figurehead khan of Amir Husayn (zhwiki 1363–1370)', x_zh='异密忽辛所立之傀儡汗（中文维基作1363—1370年）')
LE_ = ('enwiki "Chagatai Khanate", "Kaidu"; Roemer, CHIr 6', '英文维基“察合台汗国”“海都”；罗默，《剑桥伊朗史》第6卷')
if A3:
    R(CHG, '', 'Kaidu', '海都', 1271, 1301, KHANK, 'effective_ruler', lst=LE_, src='enwiki;' + BIRAN, x_en='khan of the Ulus of Ögedei, enthroned after the Talas assembly; appointed the Chagatai khans and is called their de facto khan (S180 D3 a, title rule v1.10)', x_zh='窝阔台兀鲁思之汗，怛逻斯忽里台后即位；任命察合台诸汗，被称为其实际之汗（S180 D3 a，名号规则v1.10）')
R(CHG, '', 'Qazaghan', '合赞罕', 1346, 1357, AMIR, 'effective_ruler', lst=LE_, src='enwiki;' + CHIR, x_en='Qara\'unas amir who killed Qazan Khan and ruled through figurehead khans; assassinated 1357', x_zh='合剌兀纳斯部异密，杀合赞算端而以傀儡汗统治；1357年遇刺')
R(CHG, '', 'Abdullah ibn Qazaghan', '阿卜杜拉', 1357, 1358, AMIR, 'effective_ruler', lst=LE_, src='enwiki;' + CHIR, x_en='son of Qazaghan; killed Bayan Qulï and was driven out by Hajji Beg and Buyan Suldus', x_zh='合赞罕之子；杀拜延忽里，为哈只·别与不颜·速勒都思所逐')
R(CHG, '', 'Amir Husayn', '异密忽辛', 1364, 1370, AMIR, 'effective_ruler', lst=LE_, src='enwiki;' + CHIR, x_en='grandson of Qazaghan; ruled from Balkh through Kabil Shah, at first with Timur; killed at Balkh (1370)', x_zh='合赞罕之孙；据巴尔赫以合不勒沙统治，初与帖木儿共事；于巴尔赫被杀（1370年）')

# --- Timurids (enwiki "Timurid dynasty" (rulers and family tree); Roemer, CHIr 6)
LT = ('enwiki "Timurid dynasty" (rulers and family tree)', '英文维基“帖木儿王朝”（君主表与世系）')
ST = 'enwiki;' + CHIR
R(TIM, 'R013552', 'Timur', '帖木儿', 1370, 1405, AMIR, lst=LT, src=ST, x_en='proclaimed 9 April 1370 at Balkh; ruled as amir through Ögedeid figurehead khans; died 18 February 1405', x_zh='1370年4月9日于巴尔赫受推戴；以异密之名通过窝阔台系傀儡汗统治；1405年2月18日卒')
R(TIM, 'R013553', 'Pir Muhammad', '皮儿·马黑麻', 1405, 1407, AMIR, 'rival_claimant', lst=LT, src=ST, x_en='Timur\'s designated heir, who never held Samarkand; killed 22 February 1407 (legacy role monarch corrected)', x_zh='帖木儿所定之继承人，始终未据撒马尔罕；1407年2月22日被杀（旧数据之角色“君主”已改正）')
R(TIM, 'R013554', 'Khalil Sultan', '哈里勒·苏丹', 1405, 1409, AMIR, lst=LT, src=ST, x_en='seized Samarkand against Pir Muhammad; yielded to Shah Rukh (1409)', x_zh='据撒马尔罕以抗皮儿·马黑麻；降于沙哈鲁（1409年）')
R(TIM, 'R013555', 'Shah Rukh', '沙哈鲁', 1405, 1447, AMIR, lst=LT, src=ST, x_en='ruled from Herat from 20 February 1405, sole ruler from 1409; died 13 March 1447', x_zh='1405年2月20日起据赫拉特统治，1409年起独掌；1447年3月13日卒')
R(TIM, 'R013556', 'Ulugh Beg', '兀鲁伯', 1447, 1449, AMIR, lst=LT, src=ST, x_en='murdered on the orders of his son Abd al-Latif, 27 October 1449', x_zh='1449年10月27日为其子阿卜杜勒·拉提夫所杀')
R(TIM, 'R013557', 'Abd al-Latif Mirza', '阿卜杜勒·拉提夫', 1449, 1450, AMIR, lst=LT, src=ST)
R(TIM, 'R013558', 'Abdullah Mirza', '阿卜杜拉', 1450, 1451, AMIR, lst=LT, src=ST, x_en='defeated and killed by Abu Sa\'id and Abu\'l-Khayr (1451)', x_zh='为卜撒因与阿布勒海尔所败杀（1451年）')
R(TIM, '', 'Abu\'l-Qasim Babur Mirza', '阿布勒·卡西姆·巴布尔', 1449, 1457, AMIR, 'rival_claimant', lst=LT, src=ST, x_en='son of Baysunghur, ruled Khorasan from Herat (the family tree gives 1447–1457) against the Samarkand line', x_zh='拜松忽儿之子，据赫拉特统治呼罗珊（世系表作1447—1457年），与撒马尔罕一系相抗', cert='disputed')
R(TIM, 'R013559', 'Abu Sa\'id Mirza', '卜撒因', 1451, 1469, AMIR, lst=LT, src=ST, x_en='took Samarkand (1451) and Herat (1459); executed by Uzun Hasan, 5 February 1469', x_zh='取撒马尔罕（1451年）与赫拉特（1459年）；1469年2月5日为乌尊·哈桑所杀')
R(TIM, 'R013561', 'Sultan Husayn Bayqara', '忽辛·拜哈拉', 1469, 1506, AMIR, lst=LT, src=ST, x_en='proclaimed at Herat 24 March 1469; briefly displaced by Yadgar Muhammad (1470); died May 1506', x_zh='1469年3月24日于赫拉特即位；1470年一度为亚迪加尔·穆罕默德所逐；1506年5月卒')
R(TIM, 'R013562', 'Yadgar Muhammad Mirza', '亚迪加尔·穆罕默德', 1470, 1470, AMIR, lst=LT, src=ST, x_en='held Herat for six weeks with Aq Qoyunlu support', x_zh='得白羊王朝支持据赫拉特六周')
R(TIM, 'R013568', 'Badi al-Zaman Mirza', '巴迪·扎曼', 1506, 1507, AMIR, lst=LT, src=ST, x_en='joint ruler with his brother; fled when Shaybani took Herat (1507)', x_zh='与其弟共治；昔班尼取赫拉特时出奔（1507年）')
R(TIM, 'R013569', 'Muzaffar Husayn Mirza', '穆扎法尔·侯赛因', 1506, 1507, AMIR, lst=LT, src=ST, x_en='joint ruler with Badi al-Zaman', x_zh='与巴迪·扎曼共治')
# the Samarkand line (1469–1501) moves to Timurid Samarkand (R4 a)
d.move_rulers({'R013560', 'R013563', 'R013564', 'R013565', 'R013566', 'R013567'}, TSM, reason='S180: the Samarkand line of Abu Sa\'id\'s sons is a polity of its own under S176 R4 a', source=W)
R(TSM, 'R013560', 'Sultan Ahmad Mirza', '苏丹·艾哈迈德·米尔扎', 1469, 1494, AMIR, lst=LT, src=ST, x_en='eldest son of Abu Sa\'id, proclaimed at Samarkand; died July 1494 returning from Ferghana', x_zh='卜撒因长子，于撒马尔罕即位；1494年7月自费尔干纳返途中卒')
R(TSM, 'R013563', 'Sultan Mahmud Mirza', '苏丹·马赫穆德·米尔扎', 1494, 1495, AMIR, lst=LT, src=ST, x_en='ruler of Hisar, proclaimed at Samarkand; died January 1495', x_zh='希萨尔之主，于撒马尔罕即位；1495年1月卒')
R(TSM, 'R013564', 'Baysunghur Mirza', '拜松忽儿·米尔扎', 1495, 1497, AMIR, lst=LT, src=ST, x_en='son of Sultan Mahmud; lost Samarkand to Babur (November 1497)', x_zh='马赫穆德之子；撒马尔罕失于巴布尔（1497年11月）')
R(TSM, 'R013565', 'Babur', '巴布尔', 1497, 1498, AMIR, lst=LT, src=ST, x_en='ruler of Ferghana, held Samarkand about a hundred days (1497–1498)', x_zh='费尔干纳之主，据撒马尔罕约百日（1497—1498年）')
R(TSM, 'R013566', 'Sultan Ali Mirza', '苏丹·阿里·米尔扎', 1498, 1500, AMIR, lst=LT, src=ST, x_en='son of Sultan Mahmud; surrendered Samarkand to Shaybani and was killed (1500)', x_zh='马赫穆德之子；以撒马尔罕降昔班尼而被杀（1500年）')
R(TSM, 'R013567', 'Babur', '巴布尔', 1500, 1501, AMIR, lst=LT, src=ST, x_en='retook Samarkand in autumn 1500; defeated at Sar-i Pul and besieged, he left the city (1501)', x_zh='1500年秋复取撒马尔罕；萨里普勒之败后被围，弃城而去（1501年）')

# --- Uzbek Khanate (enwiki "Uzbek Khanate", "Abu'l-Khayr Khan")
LU = ('enwiki "Uzbek Khanate", "Abu\'l-Khayr Khan"', '英文维基“乌兹别克汗国”“阿布勒海尔汗”')
R(UZK, 'R014023', 'Abu\'l-Khayr Khan', '阿布勒海尔汗', 1428, 1468, KHAN, lst=LU, x_en='raised khan on the Tura in 1428; died 1468 on campaign against the Kazakhs (some sources 1469 or 1470)', x_zh='1428年于图拉河上被立为汗；1468年征哈萨克途中卒（一说1469或1470年）')
R(UZK, 'R014024', 'Sheikh Haidar', '谢赫·海达尔', 1468, 1471, KHAN, lst=LU, x_en='eldest son of Abu\'l-Khayr (also Baruj Oghlan, if the same person); killed in battle with Ibak (1471)', x_zh='阿布勒海尔之长子（若为同一人，又称巴鲁只·斡兀阑）；与伊巴克交战阵亡（1471年）')

# --- Sibir (enwiki "List of Sibir khans", "Khanate of Sibir")
LS = ('enwiki "List of Sibir khans", "Khanate of Sibir"', '英文维基“西伯利亚汗列表”“西伯利亚汗国”')
R(SIB, 'R014549', 'Ibak Khan', '伊巴克汗', 1468, 1495, KHAN, lst=LS, x_en='of a junior Shaybanid branch; killed Akhmat of the Great Horde (1481); killed by Muhammad Taibuga (c. 1495)', x_zh='昔班系旁支；杀大帐汗阿黑麻（1481年）；为穆罕默德·台不花所杀（约1495年）', ep='circa')
R(SIB, 'R014548', 'Mar', '马尔', 1468, 1480, KHAN, 'rival_claimant', lst=LS, x_en='Taibugid beg at Chimgi-Tura, killed by Ibak "sometime between 1464 and 1480" (legacy role monarch corrected)', x_zh='成吉-图拉之泰布加家族伯克，“1464至1480年间某时”为伊巴克所杀（旧数据之角色“君主”已改正）', ep='circa', cert='disputed')
R(SIB, 'R014551', 'Muhammad Taibuga', '穆罕默德·台不花', 1495, 1502, KHAN, lst=LS, x_en='grandson of Mar; killed Ibak and moved the capital to Isker; briefly khan of Kazan (1496)', x_zh='马尔之孙；杀伊巴克并迁都伊斯克尔；短暂为喀山汗（1496年）', sp='circa')
R(SIB, 'R014550', 'Mamuq', '马穆克', 1495, 1496, KHAN, 'rival_claimant', lst=LS, x_en='Shaybanid, Ibak\'s brother, at Tyumen; khan of Kazan 1495–1496 (legacy role monarch corrected)', x_zh='昔班系，伊巴克之弟，据秋明；1495—1496年为喀山汗（旧数据之角色“君主”已改正）')
R(SIB, 'R014552', 'Abalak', '阿巴拉克', 1496, 1501, KHAN, 'rival_claimant', lst=LS, x_en='Shaybanid (Agalak in the family tree) at Tyumen (legacy role monarch corrected)', x_zh='昔班系（世系表作阿加拉克），据秋明（旧数据之角色“君主”已改正）', cert='disputed')
R(SIB, 'R014553', 'Aguish', '阿古什', 1502, 1503, KHAN, lst=LS, x_en='Taibugid, son of Abalak (Mar\'s son); the family tree gives 1502–1516', x_zh='泰布加家族，阿巴拉克（马尔之子）之子；世系表作1502—1516年', cert='disputed')
R(SIB, 'R014554', 'Kuluk Sultan', '库鲁克苏丹', 1502, 1530, KHAN, 'rival_claimant', lst=LS, x_en='Shaybanid, son of Ibak, at Tyumen (the family tree gives 1505–1510; legacy role monarch corrected)', x_zh='昔班系，伊巴克之子，据秋明（世系表作1505—1510年；旧数据之角色“君主”已改正）', cert='disputed')
R(SIB, 'R014555', 'Qasim', '卡西姆', 1504, 1530, KHAN, lst=LS, x_en='Taibugid, son of Mamuq (Muhammad); the family tree gives 1516–1530', x_zh='泰布加家族，马穆克（穆罕默德）之子；世系表作1516—1530年', cert='disputed')
R(SIB, 'R014556', 'Yadgar', '叶季格尔', 1530, 1563, KHAN, lst=LS, x_en='son of Qasim, with his brother Bekbulat as possible co-ruler; greeted Ivan IV after Kazan (1552), paid tribute; killed by Kuchum (1563)', x_zh='卡西姆之子，其弟别克布拉特或为共治者；伊凡四世取喀山后致贺（1552年）并纳贡；为库楚汗所杀（1563年）', alt_en='Yadgar bin Qasim', alt_zh='叶季格尔·本·卡西姆')
R(SIB, 'R014557', 'Kuchum Khan', '库楚汗', 1563, 1598, KHAN, lst=LS, x_en='Shaybanid, grandson of Ibak; lost Isker to Yermak (1582), killed him (1584); defeated at the Irmen (20 August 1598); died c. 1605', x_zh='昔班系，伊巴克之孙；伊斯克尔失于叶尔马克（1582年），后杀之（1584年）；败于伊尔门河（1598年8月20日）；约1605年卒')
assert USED == LEGACY, (sorted(LEGACY - USED), sorted(USED - LEGACY))

# --- rulers of the adds
if A6:
    LQ = ('enwiki "Qarlughids", "Nasir al-Din Muhammad Qarlugh"; Fitzwilliam Museum', '英文维基“哈剌鲁王朝”“纳西尔丁·穆罕默德·哈剌鲁”；菲茨威廉博物馆')
    R(QRL, '', 'Saif al-Din Hasan Qarlugh', '赛福丁·哈桑·哈剌鲁', 1238, 1249, MALIK, lst=LQ, src='enwiki;' + FITZ + ';' + ZEN, x_en='Khwarazmian commander at Ghazna; broke with Delhi (1238); coins dated 1239–1249', x_zh='驻加兹尼之花剌子模将领；脱离德里（1238年）；钱币纪年1239—1249年')
    R(QRL, '', 'Nasir al-Din Muhammad Qarlugh', '纳西尔丁·穆罕默德·哈剌鲁', 1249, 1266, MALIK, lst=LQ, src='enwiki;' + FITZ, x_en='malik of Binban and the Salt Range; his jitals in Sharada script (1249–1259) attest trade between the Mongol lands and India', x_zh='宾班与盐岭之马利克；其夏拉达文吉塔尔钱（1249—1259年）见证蒙古地区与印度之贸易')
if not A3:
    LO = ('enwiki "Kaidu", "Duwa"; Biran', '英文维基“海都”“都哇”；比兰')
    R(OGD, '', 'Kaidu', '海都', 1271, 1301, KHANK, lst=LO, src='enwiki;' + BIRAN, x_en='grandson of Ögedei; elected at Talas (1269) and enthroned (1271); died 1301 retreating from Karakorum', x_zh='窝阔台之孙；于怛逻斯被推举（1269年），1271年即位；1301年自哈剌和林撤退途中卒')
    R(OGD, '', 'Chapar', '察八儿', 1303, 1306, KHANK, lst=LO, src='enwiki;' + BIRAN, x_en='eldest son of Kaidu, raised by Duwa (1303) over Kaidu\'s choice Orus; surrendered to Duwa (1306), fled to the Yuan (1310)', x_zh='海都长子，都哇舍海都所选之斡鲁思而立之（1303年）；降都哇（1306年），奔元（1310年）')
if A4:
    LW = ('enwiki "Urus Khan", "White Horde"', '英文维基“兀鲁思”“白帐汗国”')
    R(WHO, '', 'Qara Nogai', '哈剌那海', 1360, 1363, KHAN, lst=LW, x_en='Tuqa-Timurid raised by the governor Tingiz-Buqa, whom he killed (1359/1360)', x_zh='秃花帖木儿系，为总督秃坚不花所立，后杀之（1359/1360年）', sp='circa')
    R(WHO, '', 'Tughluq-Timur', '秃忽鲁帖木儿', 1363, 1365, KHAN, lst=LW, x_en='nephew of Qara Nogai; dates approximate', x_zh='哈剌那海之侄；年代约略', ep='circa', cert='disputed')
    R(WHO, '', 'Mubarak Khwaja', '木八剌火者', 1365, 1367, KHAN, lst=LW, x_en='cousin of Qara Nogai, who struck his own coins; dates approximate', x_zh='哈剌那海之堂弟，自铸钱币；年代约略', sp='circa', ep='circa', cert='disputed')
    R(WHO, '', 'Qutluq Khwaja', '忽都鲁火者', 1367, 1368, KHAN, lst=LW, x_en='brother of Qara Nogai; overthrown by Urus (1368/1369)', x_zh='哈剌那海之弟；为兀鲁思所推翻（1368/1369年）', sp='circa', cert='disputed')
    R(WHO, '', 'Urus Khan', '兀鲁思', 1368, 1377, KHAN, lst=LW, x_en='seized the throne 1368/1369; held Sarai briefly (1373, 1374–1375); died 1377 fighting Toqtamysh and Timur; ancestor of the Kazakh khans', x_zh='1368/1369年夺位；一度据萨莱（1373年、1374—1375年）；1377年与脱脱迷失及帖木儿交战中卒；哈萨克诸汗之祖')
    R(WHO, '', 'Toqtaqiya', '脱黑脱乞牙', 1377, 1377, KHAN, lst=LW, x_en='son of Urus; reigned some weeks', x_zh='兀鲁思之子；在位数周')
    R(WHO, '', 'Timur-Malik', '帖木儿·灭里', 1377, 1379, KHAN, lst=LW, x_en='son of Urus; defeated by Toqtamysh (1378/1379)', x_zh='兀鲁思之子；为脱脱迷失所败（1378/1379年）', ep='circa')
LSF = ('enwiki "Sufi dynasty" (Rulers)', '英文维基“苏非王朝”（君主）')
R(SUF, '', 'Husayn Sufi', '侯赛因·苏非', 1361, 1372, 'title.amir', lst=LSF, src='enwiki;' + HOW, x_en='son of Naghday Biy; coins from 1364; died in the siege of Urgench (1372)', x_zh='纳格岱·比之子；1364年起有钱币；死于玉龙杰赤之围（1372年）', sp='circa')
R(SUF, '', 'Yusuf Sufi', '优素福·苏非', 1372, 1379, 'title.amir', lst=LSF, src='enwiki;' + HOW, x_en='brother of Husayn; coins of 1375/1376; died in the siege of 1379 (the list gives 1372–1379; a copy 1372–1380)', x_zh='侯赛因之弟；有1375/1376年钱币；死于1379年之围（列表作1372—1379年，一本作1372—1380年）')
if not A7:
    R(SUF, '', 'Sulayman Sufi', '苏莱曼·苏非', 1380, 1388, 'title.amir', lst=LSF, src='enwiki;' + IR_CHOR, x_en='held Khwarazm after the sack of Urgench; rose with Toqtamysh (1387); crushed by Timur (1388)', x_zh='玉龙杰赤城破后据花剌子模；联脱脱迷失起事（1387年）；为帖木儿所平（1388年）')
R(WMG, '', 'Mahmud Khan', '速檀马哈木', 1487, 1503, KHAN, lst=('enwiki "Mahmud Khan (Moghul Khan)"', '英文维基“速檀马哈木（蒙兀儿汗）”'), x_en='eldest son of Yunus Khan; khan of Tashkent 1487–1502 or 1503; captured at Akhsi (1503); killed by Shaybani near Khujand (1508)', x_zh='羽奴思汗长子；1487—1502或1503年为塔什干之汗；于阿克西被擒（1503年）；于忽毡附近为昔班尼所杀（1508年）')
if A5:
    LA = ('enwiki "Timurid dynasty" (family tree) and the princes\' articles', '英文维基“帖木儿王朝”（世系）与诸王公条目')
    R(TFG, '', 'Umar Shaikh Mirza', '乌马尔·沙黑·米尔扎', 1469, 1494, AMIR, lst=LA, x_en='fourth son of Abu Sa\'id; died when his dovecote at Akhsi collapsed, 10 June 1494', x_zh='卜撒因第四子；1494年6月10日阿克西之鸽舍坍塌而卒')
    R(TFG, '', 'Babur', '巴布尔', 1494, 1497, AMIR, lst=LA, x_en='son of Umar Shaikh, aged eleven; lost Andijan while holding Samarkand (1497–1498)', x_zh='乌马尔·沙黑之子，时年十一；据撒马尔罕时失安集延（1497—1498年）')
    R(TFG, '', 'Jahangir Mirza', '只罕杰儿·米尔扎', 1497, 1504, AMIR, lst=LA, x_en='half-brother of Babur, set up at Andijan by the amir Tambal (the family tree gives 1497–1504)', x_zh='巴布尔之异母弟，为异密坦巴尔立于安集延（世系表作1497—1504年）', cert='disputed')
    R(TKB, '', 'Ulugh Beg Kabuli', '兀鲁伯·喀布里', 1469, 1502, AMIR, lst=LA, x_en='governor of Kabul and Ghazni from 1461, independent from 1469; died 1502', x_zh='1461年起为喀布尔与加兹尼之长官，1469年起独立；1502年卒', alt_en='Ulugh Beg II', alt_zh='兀鲁伯二世')
    R(TKB, '', 'Abdur Razaq Mirza', '阿卜杜·拉扎克·米尔扎', 1502, 1502, AMIR, lst=LA, x_en='minor son of Ulugh Beg, overthrown by a minister within the year', x_zh='兀鲁伯之幼子，当年为大臣所废')
    R(THS, '', 'Sultan Mahmud Mirza', '苏丹·马赫穆德·米尔扎', 1469, 1494, AMIR, lst=LA, x_en='second son of Abu Sa\'id; ruler of Hisar, and from 1479 of Badakhshan and Kunduz; sultan at Samarkand 1494–1495', x_zh='卜撒因次子；希萨尔之主，1479年起兼领巴达赫尚与昆都士；1494—1495年为撒马尔罕之苏丹')

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in B4:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='', ep=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att_all(pid, attr, val, role, nen='', nzh='', cert='probable', src=W, primary=True):
    """One row per span (V8: the first row primary unless primary=False; V10: rows split across gaps)."""
    for i, (s, e) in enumerate(spans_of(pid)):
        att(pid, attr, val, role, s, e, 'true' if (i == 0 and primary) else 'false', nen, nzh, cert, src)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    """A dated row cut to the spans (V10)."""
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo < hi or (lo == hi and a == b):
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
ABS, FEUD, DUAL, TRIB = 'gov.mon.absolute', 'gov.mon.feudal', 'gov.mon.dual', 'gov.confed.tribal'
SUN, TENG = 'rel.sunni_islam', 'rel.tengrism'
CHT, PER, MMO = 'lang.chagatai_turkic', 'lang.persian', 'lang.middle_mongol'
TM_ETH = ('The Timurid house, of the Turkicised Mongol Barlas tribe', '帖木儿家族，出自突厥化之蒙古巴鲁剌思部')
# Karts
att_all(KRT, 'government_type', ABS, '', 'Hereditary maliks of Herat, vassals of the Mongols and Ilkhans until 1335 and then independent sultans', '赫拉特之世袭马利克，1335年前为蒙古与伊儿汗之藩属，此后为独立苏丹')
att_all(KRT, 'capital', 'place.herat', 'seat', 'Herat, which Shams al-Din rebuilt after the Mongol destruction', '赫拉特，蒙古毁城后沙姆斯丁重建之')
att_all(KRT, 'religion', SUN, 'official', 'Sunni Islam', '逊尼派伊斯兰教')
att_all(KRT, 'language', PER, 'official', 'Persian of the court and chancery (Sayfi Harawi)', '宫廷与文书所用波斯语（赛菲·哈拉维）')
att_all(KRT, 'ethnic_group', 'eth.tajik', 'ruling', 'A Tajik family of Ghur related to the Shansabanid Ghurids', '与尚萨巴尼古尔王朝有亲之古尔塔吉克家族')
# Chagatai Khanate
att_rng(CHG, 'government_type', FEUD, '', 1260, 1346, 'true', 'Chinggisid khans over the uluses and tribal emirs, with the settled lands under Mas\'ud Beg\'s house', '成吉思汗系诸汗统领诸兀鲁思与部族异密，定居地区由麻速忽伯家族治理')
att_rng(CHG, 'government_type', DUAL, '', 1346, 1370, 'false', 'Qara\'unas amirs ruling through figurehead khans (title rule v1.10)', '合剌兀纳斯诸异密以傀儡汗统治（名号规则v1.10）')
att_rng(CHG, 'capital', 'place.almaliq', 'seat', 1260, 1346, 'true', 'Almaliq in the Ili valley, the khans\' ordu; Kebek built a palace at Qarshi (Nasaf) in Transoxiana', '伊犁河谷之阿力麻里，诸汗之斡耳朵；怯别于河中之卡尔希（那黑沙不）建宫')
att_rng(CHG, 'capital', 'place.itinerant', 'seat', 1346, 1370, 'false', 'The amirs\' camps (Qazaghan at Sali Saray, Amir Husayn at Balkh)', '诸异密之营帐（合赞罕驻萨里萨莱，异密忽辛驻巴尔赫）')
att_rng(CHG, 'religion', TENG, 'official', 1260, 1331, 'true', 'The Mongol traditions of most khans (Mubarak Shah and Taliqu were Muslims)', '多数汗之蒙古传统（木八剌沙与塔里忽为穆斯林）')
att_rng(CHG, 'religion', SUN, 'official', 1331, 1370, 'false', 'Sunni Islam from Tarmashirin; the eastern tribes\' reaction (1334) did not last beyond Ali Sultan', '答儿麻失里起之逊尼派伊斯兰教；东部诸部之反动（1334年）至阿里算端时已不复存')
att_all(CHG, 'language', CHT, 'official', 'Chagatai Turkic, which named itself after the ulus; Mongol in the early decrees', '以兀鲁思为名之察合台突厥语；早期诏令用蒙古语')
att_all(CHG, 'language', PER, 'official', 'Persian of the settled administration and coins', '定居地区行政与钱币所用波斯语', primary=False)
att_all(CHG, 'ethnic_group', 'eth.mongol', 'ruling', 'The Chagatayid house and the Mongol tribes (Barlas, Jalayir, Qara\'unas), Turkicised in the 14th century', '察合台家族与蒙古诸部（巴鲁剌思、札剌亦儿、合剌兀纳斯），14世纪突厥化')
# Timurid Empire
att_all(TIM, 'government_type', ABS, '', 'Amirs and sultans of Timur\'s house with a Persian diwan and appanages held by princes', '帖木儿家族之异密与苏丹，有波斯式迪万，宗王分领封地')
att(TIM, 'capital', 'place.samarkand', 'seat', 1370, 1409, 'true', 'Samarkand, Timur\'s capital', '撒马尔罕，帖木儿之都')
att(TIM, 'capital', 'place.herat', 'seat', 1409, 1507, 'false', 'Herat, the capital from Shah Rukh\'s victory (1409); Samarkand held by Ulugh Beg and then by the Transoxanian line', '赫拉特，沙哈鲁获胜（1409年）后为都；撒马尔罕由兀鲁伯、继而由河中一系据之')
att_all(TIM, 'religion', SUN, 'official', 'Sunni Islam (Hanafi), with the Naqshbandi order influential', '逊尼派伊斯兰教（哈乃斐派），纳克什班迪教团颇具影响')
att_all(TIM, 'language', PER, 'official', 'Persian of the court, chancery and literature', '宫廷、文书与文学所用波斯语')
att_all(TIM, 'language', CHT, 'official', 'Chagatai Turkic, the army\'s language and from Nava\'i a literary language', '察合台突厥语，军中用语，纳瓦依起成为文学语言', primary=False)
att_all(TIM, 'ethnic_group', 'eth.mongol', 'ruling', *TM_ETH)
# Uzbek Khanate
att_all(UZK, 'government_type', TRIB, '', 'A Shaybanid khan over the Uzbek tribes and their begs (Manghits, Qongrats, Qiyats)', '昔班系之汗统领乌兹别克诸部及其伯克（忙吉特、弘吉剌、乞颜）')
att(UZK, 'capital', 'place.chimgi_tura', 'seat', 1428, 1446, 'true', 'Chimgi-Tura (Tyumen) on the Tura', '图拉河畔之成吉-图拉（秋明）')
att(UZK, 'capital', 'place.sighnaq', 'seat', 1446, 1471, 'false', 'Sighnaq on the Syr Darya', '锡尔河畔之昔格纳黑')
att_all(UZK, 'religion', SUN, 'official', 'Sunni Islam', '逊尼派伊斯兰教')
att_all(UZK, 'language', CHT, 'official', 'Turki (Chagatai and Kipchak Turkic); Abu\'l-Khayr\'s house had Persian works translated', '突厥语（察合台语与钦察语）；阿布勒海尔家族命人翻译波斯语著作')
att_all(UZK, 'ethnic_group', 'eth.uzbek', 'ruling', 'The Shaybanid house and the Uzbek tribes of the Jochid ulus', '昔班家族与术赤兀鲁思之乌兹别克诸部')
# Sibir
att_all(SIB, 'government_type', FEUD, '', 'A khan over mirzas of the Tatar and native tribes who led their own warriors', '汗统领鞑靼与本土诸部之米尔扎，后者各领其兵')
att(SIB, 'capital', 'place.chimgi_tura', 'seat', 1468, 1495, 'true', 'Chimgi-Tura (Tyumen)', '成吉-图拉（秋明）', ep='circa')
att(SIB, 'capital', 'place.qashliq', 'seat', 1495, 1598, 'false', 'Isker (Qashliq, Sibir) on the Irtysh, until Yermak took it (1582)', '额尔齐斯河畔之伊斯克尔（卡什雷克、西比尔），至叶尔马克取之（1582年）', sp='circa')
att_all(SIB, 'religion', SUN, 'official', 'Sunni Islam of the khans and mirzas; most subjects kept their shamanist beliefs', '诸汗与米尔扎信奉逊尼派伊斯兰教；多数臣民保持萨满信仰')
att_all(SIB, 'language', CHT, 'official', 'Chagatai Turkic of the chancery; Siberian Tatar, Khanty, Mansi and Selkup spoken', '文书用察合台突厥语；通行西伯利亚鞑靼语、汉特语、曼西语与塞尔库普语')
att_all(SIB, 'ethnic_group', 'eth.tatar', 'ruling', 'Siberian Tatars under Shaybanid and Taibugid khans', '昔班系与泰布加家族诸汗治下之西伯利亚鞑靼人')
# adds
att_all(SUF, 'government_type', ABS, '', 'Rulers of the Qongrat house at Urgench', '玉龙杰赤之弘吉剌家族统治者')
att_all(SUF, 'capital', 'place.gurganj', 'seat', 'Urgench (Gurganj)', '玉龙杰赤（古尔甘只）')
att_all(SUF, 'religion', SUN, 'official', 'Sunni Islam', '逊尼派伊斯兰教')
att_all(SUF, 'language', CHT, 'official', 'Khwarazmian Turkic (the literary language of the Golden Horde\'s Khwarazm)', '花剌子模突厥语（金帐汗国花剌子模之文学语言）')
att_all(SUF, 'ethnic_group', 'eth.qongrat', 'ruling', 'The Qongrat (Onggirat) house of Naghday Biy', '纳格岱·比之弘吉剌家族')
att_all(TSM, 'government_type', ABS, '', 'Timurid sultans of Samarkand with powerful amirs and the Naqshbandi shaykh Khoja Ahrar', '撒马尔罕之帖木儿苏丹，诸异密强盛，纳克什班迪长老和卓阿赫拉尔影响甚大')
att_all(TSM, 'capital', 'place.samarkand', 'seat', 'Samarkand', '撒马尔罕')
att_all(TSM, 'religion', SUN, 'official', 'Sunni Islam (Hanafi; Naqshbandi)', '逊尼派伊斯兰教（哈乃斐派；纳克什班迪）')
att_all(TSM, 'language', PER, 'official', 'Persian of the court and chancery', '宫廷与文书所用波斯语')
att_all(TSM, 'language', CHT, 'official', 'Chagatai Turkic', '察合台突厥语', primary=False)
att_all(TSM, 'ethnic_group', 'eth.mongol', 'ruling', *TM_ETH)
att_all(WMG, 'government_type', TRIB, '', 'A Chagatayid khan over the Moghul tribes, with the Dughlat amirs', '察合台系之汗统领蒙兀儿诸部，杜格拉特诸异密辅之')
att_all(WMG, 'capital', 'place.tashkent', 'seat', 'Tashkent, given to Yunus Khan by the Timurids', '塔什干，帖木儿王公所予羽奴思汗者')
att_all(WMG, 'religion', SUN, 'official', 'Sunni Islam', '逊尼派伊斯兰教')
att_all(WMG, 'language', CHT, 'official', 'Chagatai Turkic of the Turkicised Moghuls', '突厥化蒙兀儿人之察合台突厥语')
att_all(WMG, 'ethnic_group', 'eth.mongol', 'ruling', 'The Chagatayid house and the Moghul tribes', '察合台家族与蒙兀儿诸部')
if A6:
    att_all(QRL, 'government_type', ABS, '', 'Maliks of the Qarlugh house', '哈剌鲁家族之马利克')
    att_all(QRL, 'capital', 'place.ghazni', 'seat', 'Ghazna, and after the Mongol attacks Binban (Bannu) in the Salt Range', '加兹尼，蒙古进攻后为盐岭之宾班（班努）')
    att_all(QRL, 'religion', SUN, 'official', 'Sunni Islam', '逊尼派伊斯兰教')
    att_all(QRL, 'language', PER, 'official', 'Persian; Sharada legends on the coins of the Salt Range mint', '波斯语；盐岭铸币之夏拉达文铭文')
    att_all(QRL, 'ethnic_group', 'eth.karluk', 'ruling', 'Qarlugh (Karluk) Turks who came with the Khwarazmian armies', '随花剌子模军而来之哈剌鲁（葛逻禄）突厥人')
if not A3:
    att_all(OGD, 'government_type', TRIB, '', 'A Chinggisid khan over the Ögedeid and allied princes, with Mas\'ud Beg over the settled lands', '成吉思汗系之汗统领窝阔台系及同盟诸王，麻速忽伯治理定居地区')
    att_all(OGD, 'capital', 'place.itinerant', 'seat', 'Kaidu\'s camps between the Emil, Qayaliq and Talas', '海都于叶密立、海押立与怛逻斯之间之营帐')
    att_all(OGD, 'religion', TENG, 'official', 'The Mongol traditions', '蒙古传统')
    att_all(OGD, 'language', MMO, 'official', 'Middle Mongol', '中古蒙古语')
    att_all(OGD, 'ethnic_group', 'eth.mongol', 'ruling', 'The house of Ögedei and its Mongol troops', '窝阔台家族及其蒙古军')
if A4:
    att_all(WHO, 'government_type', TRIB, '', 'Jochid khans of the left wing over the tribes and begs of the eastern Kipchak steppe', '左翼术赤系诸汗统领钦察草原东部之部落与伯克')
    att_all(WHO, 'capital', 'place.sighnaq', 'seat', 'Sighnaq on the Syr Darya', '锡尔河畔之昔格纳黑')
    att_all(WHO, 'religion', SUN, 'official', 'Sunni Islam, adopted in the Golden Horde under Öz Beg', '逊尼派伊斯兰教，月即别时于金帐汗国确立')
    att_all(WHO, 'language', 'lang.turkic', 'official', 'Kipchak Turkic of the steppe', '草原之钦察突厥语')
    att_all(WHO, 'ethnic_group', 'eth.mongol', 'ruling', 'Jochid princes (Tuqa-Timurids) over Kipchak tribes', '术赤系王公（秃花帖木儿系）统领钦察诸部')
if A5:
    for pid, cap, cnen, cnzh, lang_ in ((TFG, 'place.andijan', 'Andijan, with Akhsi the second fortress', '安集延，阿克西为第二要塞', CHT),
                                        (TKB, 'place.kabul', 'Kabul, with Ghazni', '喀布尔，兼领加兹尼', PER),
                                        (THS, 'place.hisor', 'Hisar', '希萨尔', PER)):
        att_all(pid, 'government_type', ABS, '', 'A Timurid prince with his own amirs and court', '帖木儿王公，有自己之异密与宫廷')
        att_all(pid, 'capital', cap, 'seat', cnen, cnzh)
        att_all(pid, 'religion', SUN, 'official', 'Sunni Islam', '逊尼派伊斯兰教')
        att_all(pid, 'language', lang_, 'official', 'Chagatai Turkic (Babur\'s Turki) and Persian' if lang_ == CHT else 'Persian of the court', '察合台突厥语（巴布尔之突厥语）与波斯语' if lang_ == CHT else '宫廷所用波斯语')
        att_all(pid, 'ethnic_group', 'eth.mongol', 'ruling', *TM_ETH)

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
GIS = ('gis', CLIO, 'probable')
EST = ('estimate', W, 'disputed')
def MZ(a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    return (a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh)
def EZ(a, ay, p, py, nen, nzh):
    return MZ(a, ay, 'estimate', W, 'disputed', p, py, *EST, nen, nzh)
def GZ(a, ay, p, py, nen, nzh):
    return MZ(a, ay, *GIS, p, py, *EST, nen, nzh)
POPE = ('Population: estimate (order of magnitude).', '人口：估计（数量级）。')
CH_W = ('the western khanate only (Cliopatria\'s Chagatai Khanate after 1352 draws Moghulistan, P00647)', '仅西部汗国（Cliopatria之察合台汗国1352年后所绘为蒙兀儿斯坦，P00647）')
MEAS = {
    KRT: ([EZ(260, 1265, 1.0, 1265, 'Area: estimate for Herat, Ghur and Sistan under Shams al-Din (no Cliopatria polygon before 1344). ' + POPE[0], '面积：沙姆斯丁治下赫拉特、古尔与锡斯坦之估计（1344年前Cliopatria无多边形）。' + POPE[1]),
           EZ(300, 1306, 1.2, 1306, 'Area: estimate for Herat and its dependencies under the Ilkhans. ' + POPE[0], '面积：伊儿汗治下赫拉特及其属地之估计。' + POPE[1])] if A1 else [])
         + [GZ(474.5, 1345, 1.5, 1345, 'Area: Cliopatria polygon "Kartids" 1344–1351. ' + POPE[0], '面积：Cliopatria“Kartids”1344—1351年多边形。' + POPE[1]),
            GZ(576.5, 1376, 1.6, 1376, 'Area: Cliopatria polygon 1375–1384 (with Nishapur). ' + POPE[0], '面积：Cliopatria 1375—1384年多边形（含内沙布尔）。' + POPE[1])],
    CHG: [EZ(1500, 1265, 2.0, 1265, 'Area: estimate for Alghu\'s realm from the Ili to Transoxiana and Khwarazm (no Cliopatria polygon before 1294). ' + POPE[0], '面积：阿鲁忽自伊犁至河中与花剌子模之国之估计（1294年前Cliopatria无多边形）。' + POPE[1]),
          GZ(2460.8, 1300, 2.2, 1300, 'Area: Cliopatria polygon "Chagatai Khanate" 1294–1325' + ('' if A3 else ' (it draws Kaidu\'s Ögedeid lands with the khanate)') + '. ' + POPE[0], '面积：Cliopatria“Chagatai Khanate”1294—1325年多边形' + ('' if A3 else '（连同海都之窝阔台领地）') + '。' + POPE[1]),
          GZ(2460.8, 1310, 2.3, 1310, 'Area: Cliopatria polygon 1294–1325. ' + POPE[0], '面积：Cliopatria 1294—1325年多边形。' + POPE[1]),
          GZ(2454.5, 1330, 2.4, 1330, 'Area: Cliopatria polygon 1326–1343. ' + POPE[0], '面积：Cliopatria 1326—1343年多边形。' + POPE[1]),
          GZ(2454.0, 1345, 2.1, 1345, 'Area: Cliopatria polygon 1344–1351 (still the whole ulus, though the east was breaking away). ' + POPE[0], '面积：Cliopatria 1344—1351年多边形（仍绘整个兀鲁思，然东部已渐分离）。' + POPE[1])]
         + ([EZ(700, 1350, 1.9, 1350, 'Area: estimate for ' + CH_W[0] + '. ' + POPE[0], '面积：' + CH_W[1] + '之估计。' + POPE[1]),
             EZ(650, 1366, 1.8, 1366, 'Area: estimate for Transoxiana and Balkh under Amir Husayn. ' + POPE[0], '面积：异密忽辛治下河中与巴尔赫之估计。' + POPE[1])] if A2 else
            [EZ(700, 1350, 1.9, 1350, 'Area: estimate for ' + CH_W[0] + '. ' + POPE[0], '面积：' + CH_W[1] + '之估计。' + POPE[1]),
             EZ(680, 1362, 1.8, 1362, 'Area: estimate for Transoxiana and Balkh (Tughlugh Timur\'s Moghulistan not counted). ' + POPE[0], '面积：河中与巴尔赫之估计（不计秃忽鲁帖木儿之蒙兀儿斯坦）。' + POPE[1])]),
    TIM: [GZ(5138.5, 1404, 20, 1404, 'Area: Cliopatria polygon "Timurid Empire" 1402–1406, Timur\'s realm at its widest (vassals drawn separately). Population: estimate (order of magnitude).', '面积：Cliopatria“Timurid Empire”1402—1406年多边形，帖木儿之极盛疆域（藩属另绘）。人口：估计（数量级）。'),
          GZ(3926.4, 1420, 17, 1420, 'Area: Cliopatria polygon 1415–1439. ' + POPE[0], '面积：Cliopatria 1415—1439年多边形。' + POPE[1]),
          EZ(2300, 1450, 13, 1450, 'Area: estimate for the lands held by the contending Timurids after the loss of western Iran to the Qara Qoyunlu (Cliopatria\'s 3.71 million km² for 1450–1452 still draws it). ' + POPE[0], '面积：西伊朗失于黑羊王朝后诸帖木儿王公所据之地之估计（Cliopatria 1450—1452年之371万平方公里仍绘入之）。' + POPE[1]),
          EZ(2100, 1465, 12, 1465, 'Area: estimate for Abu Sa\'id\'s Transoxiana, Khorasan and Afghanistan (Cliopatria\'s 3.76 million km² for 1463–1474 includes western Iran). ' + POPE[0], '面积：卜撒因之河中、呼罗珊与阿富汗之估计（Cliopatria 1463—1474年之376万平方公里含西伊朗）。' + POPE[1]),
          EZ(850, 1490, 5, 1490, 'Area: estimate for Husayn Bayqara\'s Khorasan, Balkh and Khwarazm (Cliopatria\'s 1.88 million km² for 1475–1506 draws Samarkand and the appanages with Herat). ' + POPE[0], '面积：忽辛·拜哈拉之呼罗珊、巴尔赫与花剌子模之估计（Cliopatria 1475—1506年之188万平方公里连同撒马尔罕与诸封地绘入）。' + POPE[1])],
    UZK: [EZ(780, 1435, 0.5, 1435, 'Area: estimate for the steppe between the Tobol, the Ural and the Syr Darya (no Cliopatria polygon). ' + POPE[0], '面积：托博尔河、乌拉尔河与锡尔河之间草原之估计（Cliopatria无多边形）。' + POPE[1]),
          EZ(1200, 1450, 0.8, 1450, 'Area: estimate with the Syr Darya towns. ' + POPE[0], '面积：含锡尔河诸城之估计。' + POPE[1]),
          EZ(850, 1465, 0.6, 1465, 'Area: estimate after the Kazakh secession. ' + POPE[0], '面积：哈萨克分离后之估计。' + POPE[1])],
    SIB: [EZ(600, 1480, 0.2, 1480, 'Area: estimate for the Tobol, Tura and middle Irtysh basins (Cliopatria\'s 4.4 million km² polygon draws the whole forest zone to the Ob). ' + POPE[0], '面积：托博尔河、图拉河与额尔齐斯河中游流域之估计（Cliopatria 440万平方公里之多边形绘入至鄂毕河之整个森林带）。' + POPE[1]),
          EZ(700, 1530, 0.25, 1530, 'Area: estimate (Cliopatria 2.82 million km² for 1497–1555, drawn generously). ' + POPE[0], '面积：估计（Cliopatria 1497—1555年282万平方公里，绘制偏宽）。' + POPE[1]),
          EZ(750, 1575, 0.3, 1575, 'Area: estimate under Kuchum, with the Baraba steppe (Cliopatria 2.82 million km² for 1556–1581). ' + POPE[0], '面积：库楚汗治下含巴拉巴草原之估计（Cliopatria 1556—1581年282万平方公里）。' + POPE[1])],
    SUF: [EZ(140, 1370, 0.9, 1370, 'Area: estimate for Khwarazm with Kath and Khiva (no Cliopatria polygon). ' + POPE[0], '面积：含柯提与希瓦之花剌子模之估计（Cliopatria无多边形）。' + POPE[1])]
         + ([] if A7 else [EZ(125, 1385, 0.6, 1385, 'Area: estimate for northern Khwarazm after the cession of Kath and Khiva. ' + POPE[0], '面积：割让柯提与希瓦后花剌子模北部之估计。' + POPE[1])]),
    TSM: [EZ(320, 1480, 2.0, 1480, 'Area: estimate for Samarkand, Bukhara, the Zarafshan and Kashka Darya (no separate Cliopatria polygon). ' + POPE[0], '面积：撒马尔罕、布哈拉、泽拉夫尚与卡什卡河之估计（Cliopatria无单独多边形）。' + POPE[1]),
          EZ(260, 1497, 1.8, 1497, 'Area: estimate during the succession wars. ' + POPE[0], '面积：继承战争期间之估计。' + POPE[1])],
    WMG: [EZ(220, 1495, 0.7, 1495, 'Area: estimate for Tashkent, Sayram and the western Moghul pastures (no Cliopatria polygon; its "Western Moghulistan" is the later Yarkent Khanate). ' + POPE[0], '面积：塔什干、赛兰与蒙兀儿西部牧地之估计（Cliopatria无多边形；其“Western Moghulistan”为后来之叶尔羌汗国）。' + POPE[1])]}
if A6:
    MEAS[QRL] = [EZ(60, 1245, 0.5, 1245, 'Area: estimate for Ghazna, the Kurram valley, Banian and the Salt Range (no Cliopatria polygon). ' + POPE[0], '面积：加兹尼、库拉姆河谷、巴尼安与盐岭之估计（Cliopatria无多边形）。' + POPE[1])]
if not A3:
    MEAS[OGD] = [EZ(1500, 1290, 1.0, 1290, 'Area: estimate for Kaidu\'s own lands from the Emil and Qayaliq to Talas and, after 1286, Uyghuria (Cliopatria draws them inside the Chagatai Khanate). ' + POPE[0], '面积：海都本部自叶密立、海押立至怛逻斯，1286年后兼畏兀儿地之估计（Cliopatria绘入察合台汗国）。' + POPE[1])]
if A4:
    MEAS[WHO] = [GZ(2517.5, 1370, 0.5, 1370, 'Area: Cliopatria polygon "White Horde" 1363–1374 (the steppe range from the Syr Darya to the Irtysh, larger than effective control). ' + POPE[0], '面积：Cliopatria“White Horde”1363—1374年多边形（自锡尔河至额尔齐斯河之草原范围，大于实控）。' + POPE[1])]
if A5:
    MEAS[TFG] = [EZ(70, 1480, 1.0, 1480, 'Area: estimate for the Ferghana valley and its mountain rim (no Cliopatria polygon). ' + POPE[0], '面积：费尔干纳河谷及周边山地之估计（Cliopatria无多边形）。' + POPE[1])]
    MEAS[TKB] = [GZ(116.8, 1485, 0.8, 1485, 'Area: Cliopatria polygon "Kapisa" 1475–1501 (Kabul and Ghazni). ' + POPE[0], '面积：Cliopatria“Kapisa”1475—1501年多边形（喀布尔与加兹尼）。' + POPE[1])]
    MEAS[THS] = [EZ(180, 1485, 0.9, 1485, 'Area: estimate for Hisar, Termez, Chaghaniyan, Khuttal, Kunduz and Badakhshan (no Cliopatria polygon). ' + POPE[0], '面积：希萨尔、铁尔梅兹、石汗那、胡塔兰、昆都士与巴达赫尚之估计（Cliopatria无多边形）。' + POPE[1])]
ALL = B4 + [p for p in (SUF, TSM, WMG, QRL, OGD, WHO, TFG, TKB, THS) if p]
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
OTT, OIR, AQQ = 'P00621', 'P00689', 'P00674'
def _in(pid, s, e):
    return any(not (e < int(x['start']) or s > int(x['end'] or 9999)) for x in d.spans(pid))
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid) if x['end'])
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def _links(links, s, e):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    return out
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = _links(links, s, e)
    if not any(p in ALL for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, links):
    ev_ = d.event(eid)
    s, e = int(ev_['start']), int(ev_['end'] or ev_['start'])
    for pid, role, mark in _links(links, s, e):
        d.link_event(eid, pid, role, mark, source=W)
C = dict(start_precision='circa', end_precision='circa')
EVS = [
 ev('Shams al-Din Kart\'s seizure of Herat', '沙姆斯丁·卡尔特据赫拉特', 'evt.invasion', 1245, 1245, [(KRT, 'party', 'start')],
    'Shams al-Din Muhammad made a sortie from Khaysar and occupied Herat; the Mongols accepted him as a native local ruler (Iranica).', '沙姆斯丁·穆罕默德自海萨尔出击而据赫拉特；蒙古接纳其为本土统治者（伊朗百科）。', src='enwiki;' + IR_KART, **C),
 ev('Siege of Herat (1306)', '赫拉特之围（1306年）', 'evt.siege', 1306, 1306, [(KRT, 'party', ''), (ILK, 'party', '')],
    'Öljeitü sent 10,000 men against Herat; Fakhr al-Din let them occupy the city and destroyed them, killing their commander Danishmand Bahadur.', '完者都遣万人攻赫拉特；法赫尔丁诱其入城而歼之，杀其统帅答失蛮·把阿秃儿。'),
 ev('Battle of Zava', '扎瓦之战', 'evt.battle', 1342, 1342, [(KRT, 'party', '')],
    'Mu\'izz al-Din Husayn defeated the invading Sarbadars of Sabzavar on 18 July 1342, when disunity broke their army.', '1342年7月18日穆伊兹丁·侯赛因败来犯之萨卜泽瓦尔萨尔巴达尔，其军因内讧而溃。', wikidata='Q4872805', start_month=7, start_day=18),
 ev('Siege of Herat (1381)', '赫拉特之围（1381年）', 'evt.siege', 1381, 1381, [(KRT, 'affected', 'end'), (TIM, 'party', '')],
    'Timur took Herat in April 1381, dismantled its walls, imposed a heavy tribute and carried Ghiyath al-Din Pir Ali off to Samarkand.', '1381年4月帖木儿取赫拉特，拆其城墙，课以重税，掳吉亚斯丁·皮尔·阿里至撒马尔罕。', src='enwiki;' + HOW, wikidata='Q138870767', start_month=4),
 ev('Talas settlement', '怛逻斯之约', 'evt.treaty', 1269, 1269, [(CHG, 'party', '')],
    'At a kurultai at Talas Baraq and Kaidu made peace: two thirds of Transoxiana went to Baraq, a third to Kaidu and Möngke-Temür, the towns to Mas\'ud Beg\'s administration (Rashid al-Din; Wassaf dates it c. 1267).', '八剌与海都于怛逻斯忽里台议和：河中三分之二归八剌，三分之一归海都与忙哥帖木儿，诸城归麻速忽伯治理（拉施特；瓦萨夫系于约1267年）。', src='enwiki;' + BIRAN),
 ev('Battle of Herat (1270)', '赫拉特之战（1270年）', 'evt.battle', 1270, 1270, [(CHG, 'party', ''), (ILK, 'party', '')],
    'The Ilkhan Abaqa defeated Baraq near Herat on 22 July 1270, after Kaidu\'s troops had abandoned him.', '1270年7月22日伊儿汗阿八哈于赫拉特附近败八剌，海都之军已弃之而去。', wikidata='Q132675250', start_month=7, start_day=22),
 ev('Enthronement of Kaidu', '海都即位', 'evt.congress', 1271, 1271, [(CHG, 'affected', 'phase'), (OGD, 'party', 'start')],
    'After Baraq\'s death the Chagatayid princes submitted and Kaidu was enthroned as ruler of the Ulus of Ögedei at a kurultai at Talas (August–September 1271); he named Negübei khan of the Chagatai ulus.', '八剌死后察合台诸王归附，海都于怛逻斯忽里台即窝阔台兀鲁思之位（1271年8—9月），立聂古伯为察合台兀鲁思之汗。', src='enwiki;' + BIRAN),
 ev('Abaqa\'s sack of Bukhara', '阿八哈洗劫布哈拉', 'evt.invasion', 1273, 1273, [(CHG, 'affected', ''), (ILK, 'party', '')],
    'The Ilkhan Abaqa invaded Transoxiana and sacked Bukhara, carrying off 50,000 captives (enwiki dates it 1272–1273).', '伊儿汗阿八哈入侵河中，洗劫布哈拉，掳五万人（英文维基系于1272—1273年）。', **C),
 ev('Peace among the Mongol khanates (1304)', '蒙古诸汗国之和约（1304年）', 'evt.treaty', 1304, 1304, [(CHG, 'party', ''), (OGD, 'party', ''), (YUAN, 'party', ''), (GHO, 'party', '')],
    'Duwa and Chapar recognised the Yuan emperor Temür, and the western khanates accepted the peace that ended the wars of Kaidu\'s time.', '都哇与察八儿承认元帝铁穆耳，西部诸汗国接受和约，结束海都时代之战争。', src='enwiki;' + BIRAN, **C),
 ev('Duwa\'s war with Chapar', '都哇与察八儿之战', 'evt.war', 1305, 1306, [(CHG, 'party', 'phase'), (OGD, 'party', 'end'), (YUAN, 'party', '')],
    'Duwa, with the Yuan border army under Qaishan, attacked Chapar, plundered Talas and forced him to surrender his lands (1306).', '都哇与海山所率元朝边军攻察八儿，掠怛逻斯，迫其交出领地（1306年）。', src='enwiki;' + BIRAN),
 ev('Kebek\'s coinage reform', '怯别之币制改革', 'evt.reform', 1321, 1321, [(CHG, 'party', '')],
    'Kebek introduced a unified silver coinage (the kebeki dinars and dirhams) and reorganised the administration of Transoxiana around his new palace at Qarshi.', '怯别推行统一之银币（怯别第纳尔与迪拉姆），并以卡尔希新宫为中心改组河中行政。', **C),
 ev('Rising against Tarmashirin', '反答儿麻失里之起事', 'evt.revolt', 1334, 1334, [(CHG, 'affected', 'phase')],
    'The eastern, largely non-Muslim tribes rose against the Muslim khan Tarmashirin and raised Buzan.', '东部多非穆斯林之诸部起而反对穆斯林汗答儿麻失里，拥立不赞。', **C),
 ev('Qazaghan\'s overthrow of Qazan Khan', '合赞罕推翻合赞算端', 'evt.coup', 1346, 1346, [(CHG, 'affected', 'phase')],
    'The Qara\'unas amir Qazaghan defeated and killed Qazan Khan and raised the Ögedeid Danishmandchi as figurehead khan: the beginning of the amirs\' rule (Roemer).', '合剌兀纳斯部异密合赞罕败杀合赞算端，立窝阔台系之答失蛮察为傀儡汗：诸异密统治之始（罗默）。', src='enwiki;' + CHIR),
 ev('Battle of the Mire', '泥沼之战', 'evt.battle', 1365, 1365, [(CHG, 'party', ''), (MOG, 'party', '')],
    'Ilyas Khoja of Moghulistan defeated Amir Husayn and Timur near Tashkent and besieged Samarkand, but an epidemic forced him back.', '蒙兀儿斯坦之亦里牙思火者于塔什干附近败异密忽辛与帖木儿，围撒马尔罕，因疫而退。'),
 ev('Fall of Balkh (1370)', '巴尔赫陷落（1370年）', 'evt.siege', 1370, 1370, [(CHG, 'affected', 'end'), (TIM, 'party', 'start')],
    'Timur besieged Amir Husayn in Balkh; Husayn surrendered and was killed, and Timur was proclaimed on 9 April 1370 with the Ögedeid Soyurghatmish as figurehead khan.', '帖木儿围异密忽辛于巴尔赫；忽辛投降被杀，1370年4月9日帖木儿受推戴，立窝阔台系锁咬儿哈的迷失为傀儡汗。', src='enwiki;' + CHIR),
 ev('Siege of Urgench (1372)', '玉龙杰赤之围（1372年）', 'evt.siege', 1372, 1372, [(SUF, 'affected', ''), (TIM, 'party', '')],
    'Timur overran Kath and besieged Husayn Sufi in Urgench, where Husayn died; his brother Yusuf ceded Kath and Khiva.', '帖木儿下柯提，围侯赛因·苏非于玉龙杰赤，侯赛因死于城中；其弟优素福割让柯提与希瓦。', src='enwiki;' + HOW),
 ev('Siege of Urgench (1379)', '玉龙杰赤之围（1379年）', 'evt.siege', 1379, 1379, [(SUF, 'affected', 'end' if A7 else 'phase'), (TIM, 'party', '')],
    'Timur besieged Urgench for three months; Yusuf Sufi died during the siege and the city, refusing to surrender, was stormed, sacked and burned.', '帖木儿围玉龙杰赤三月；优素福·苏非死于围中，城拒降，被攻破、洗劫并焚毁。', src='enwiki;' + HOW, wikidata='Q138863129'),
 ev('Battle of the Kondurcha River', '昆都尔察河之战', 'evt.battle', 1391, 1391, [(TIM, 'party', ''), (GHO, 'party', '')],
    'Timur defeated Toqtamysh of the Golden Horde on the Kondurcha, east of the Volga, on 18 June 1391.', '1391年6月18日帖木儿于伏尔加河以东之昆都尔察河败金帐汗国之脱脱迷失。', start_month=6, start_day=18),
 ev('Battle of the Terek River', '捷列克河之战', 'evt.battle', 1395, 1395, [(TIM, 'party', ''), (GHO, 'party', '')],
    'Timur defeated Toqtamysh on the Terek and went on to sack Sarai and Astrakhan, ruining the Golden Horde\'s trade.', '帖木儿于捷列克河败脱脱迷失，继而洗劫萨莱与阿斯特拉罕，毁金帐汗国之商贸。'),
 ev('Battle of Ankara', '安卡拉之战', 'evt.battle', 1402, 1402, [(TIM, 'party', ''), (OTT, 'party', '')],
    'Timur defeated and captured the Ottoman sultan Bayezid I near Ankara on 20 July 1402.', '1402年7月20日帖木儿于安卡拉附近败擒奥斯曼苏丹巴耶济德一世。', wikidata='Q209387', start_month=7, start_day=20),
 ev('Timurid succession war', '帖木儿身后之继承战争', 'evt.succession', 1405, 1409, [(TIM, 'party', '')],
    'Khalil Sultan seized Samarkand against Timur\'s designated heir Pir Muhammad, who was killed (1407); Shah Rukh took Samarkand (1409) and gave it to his son Ulugh Beg.', '哈里勒·苏丹据撒马尔罕以抗帖木儿所定之继承人皮儿·马黑麻，后者被杀（1407年）；沙哈鲁取撒马尔罕（1409年），授其子兀鲁伯。'),
 ev('Murder of Ulugh Beg', '兀鲁伯遇害', 'evt.assassination', 1449, 1449, [(TIM, 'affected', '')],
    'Ulugh Beg, defeated by his son Abd al-Latif, was murdered on his orders on 27 October 1449.', '兀鲁伯为其子阿卜杜勒·拉提夫所败，1449年10月27日奉其命被杀。', start_month=10, start_day=27),
 ev('Abu Sa\'id\'s capture of Samarkand', '卜撒因取撒马尔罕', 'evt.battle', 1451, 1451, [(TIM, 'party', ''), (UZK, 'party', '')],
    'With Abu\'l-Khayr\'s Uzbeks Abu Sa\'id defeated and killed Abdullah Mirza and took Samarkand, then shut the Uzbeks out of the city and bought them off with tribute.', '卜撒因借阿布勒海尔之乌兹别克军败杀阿卜杜拉，取撒马尔罕，继而闭城拒乌兹别克人，以贡赋遣之。'),
 ev('Defeat and execution of Abu Sa\'id', '卜撒因之败亡', 'evt.battle', 1469, 1469, [(TIM, 'party', 'phase'), (AQQ, 'party', '')],
    'On campaign in Azerbaijan Abu Sa\'id was defeated and captured by Uzun Hasan of the Aq Qoyunlu and executed on 5 February 1469; his realm divided between Husayn Bayqara at Herat and his sons at Samarkand.', '卜撒因征阿塞拜疆，为白羊王朝之乌尊·哈桑所败擒，1469年2月5日被处死；其国分属赫拉特之忽辛·拜哈拉与撒马尔罕之诸子。', start_month=2, start_day=5),
 ev('Shaybani\'s capture of Herat', '昔班尼取赫拉特', 'evt.siege', 1507, 1507, [(TIM, 'affected', 'end'), (BUK, 'party', '')],
    'Muhammad Shaybani defeated Husayn Bayqara\'s sons and took Herat (May 1507), ending the Timurid Empire.', '穆罕默德·昔班尼败忽辛·拜哈拉诸子而取赫拉特（1507年5月），帖木儿帝国告终。', start_month=5),
 ev('Battle of Sar-i Pul', '萨里普勒之战', 'evt.battle', 1501, 1501, [(TSM, 'affected', 'end'), (BUK, 'party', ''), (TFG, 'party', '')],
    'Muhammad Shaybani defeated Babur at Sar-i Pul near Samarkand (April 1501) and, after a siege, retook the city.', '穆罕默德·昔班尼于撒马尔罕附近之萨里普勒败巴布尔（1501年4月），围城后复取之。', start_month=4),
 ev('Babur\'s first capture of Samarkand', '巴布尔首取撒马尔罕', 'evt.siege', 1497, 1497, [(TSM, 'affected', ''), (TFG, 'party', '')],
    'Babur of Ferghana took Samarkand from Baysunghur (November 1497) and held it about a hundred days, losing Andijan meanwhile.', '费尔干纳之巴布尔自拜松忽儿手中取撒马尔罕（1497年11月），据约百日，其间失安集延。', start_month=11),
 ev('Uzbek occupation of Urgench', '乌兹别克占玉龙杰赤', 'evt.invasion', 1430, 1431, [(UZK, 'party', ''), (TIM, 'affected', '')],
    'Abu\'l-Khayr and the Manghit Vaqqas Bey occupied Urgench, the capital of Timurid Khwarazm, but withdrew in the summer of 1431.', '阿布勒海尔与忙吉特之瓦卡斯伯占帖木儿朝花剌子模之首府玉龙杰赤，1431年夏撤出。'),
 ev('Oirat invasion of the Uzbek Khanate', '瓦剌入侵乌兹别克汗国', 'evt.invasion', 1457, 1457, [(UZK, 'affected', 'phase'), (OIR, 'party', '')],
    'The Oirats defeated Abu\'l-Khayr near Sighnaq and ravaged the Syr Darya towns; Kerei and Janibek soon led many tribes away to Moghulistan.', '瓦剌于昔格纳黑附近败阿布勒海尔，蹂躏锡尔河诸城；克烈与贾尼别克随即率众多部落迁往蒙兀儿斯坦。', **C),
 ev('Death of Sheikh Haidar', '谢赫·海达尔之死', 'evt.battle', 1471, 1471, [(UZK, 'affected', 'end'), (SIB, 'party', '')],
    'Ibak of Tyumen, allied with the Kazakh and Nogai leaders, defeated and killed Abu\'l-Khayr\'s son Sheikh Haidar.', '秋明之伊巴克联哈萨克与诺盖首领，败杀阿布勒海尔之子谢赫·海达尔。', **C),
 ev('Ibak\'s killing of Akhmat', '伊巴克杀阿黑麻', 'evt.battle', 1481, 1481, [(SIB, 'party', ''), (GHO, 'affected', '')],
    'Returning from the Ugra, Akhmat Khan of the Great Horde was surprised and killed by Ibak of Tyumen and the Nogais on the Donets (January 1481).', '大帐汗阿黑麻自乌格拉河归途中，于顿涅茨河为秋明之伊巴克与诺盖人袭杀（1481年1月）。', start_month=1),
 ev('Muhammad Taibuga\'s overthrow of Ibak', '穆罕默德·台不花推翻伊巴克', 'evt.coup', 1495, 1495, [(SIB, 'affected', 'phase')],
    'Mar\'s grandson Muhammad killed Ibak in battle and moved the capital from Chimgi-Tura to Isker on the Irtysh.', '马尔之孙穆罕默德阵杀伊巴克，迁都自成吉-图拉至额尔齐斯河畔之伊斯克尔。', **C),
 ev('Kuchum\'s seizure of Sibir', '库楚汗夺取西伯利亚', 'evt.coup', 1563, 1563, [(SIB, 'affected', 'phase')],
    'After years of war (from 1556) Kuchum, Ibak\'s grandson, killed the Taibugid khans Yadgar and Bekbulat and took the throne.', '经多年交战（1556年起），伊巴克之孙库楚汗杀泰布加家族之汗叶季格尔与别克布拉特而夺位。'),
 ev('Battle of Chuvash Cape', '楚瓦什角之战', 'evt.battle', 1582, 1582, [(SIB, 'party', ''), (RUS, 'party', '')],
    'Yermak\'s Cossacks defeated Kuchum\'s forces under Mametkul on the Irtysh and entered Isker (October 1582).', '叶尔马克之哥萨克于额尔齐斯河畔败库楚汗之将马梅特库尔所部，入伊斯克尔（1582年10月）。', wikidata='Q2723462', start_month=10),
 ev('Battle of Irmen', '伊尔门河之战', 'evt.battle', 1598, 1598, [(SIB, 'affected', 'end'), (RUS, 'party', '')],
    'Andrei Voeikov\'s detachment from Tara defeated Kuchum on the Irmen, a tributary of the Ob, on 20 August 1598 and captured his family; the West Siberian tribes swore allegiance to the tsar.', '1598年8月20日自塔拉出发之安德烈·沃耶伊科夫部于鄂毕河支流伊尔门河败库楚汗，俘其家属；西西伯利亚诸部宣誓效忠沙皇。', start_month=8, start_day=20)]
if A6:
    EVS.append(ev('Qarlughid capture of Multan', '哈剌鲁取木尔坦', 'evt.siege', 1245, 1246, [(QRL, 'party', ''), (DEL, 'affected', '')],
                  'Saif al-Din Hasan Qarlugh took Multan and abandoned it when a Mongol army under Mönggedü reached the Indus (643 H.).', '赛福丁·哈桑·哈剌鲁取木尔坦，蒙哥都所率蒙古军至印度河时弃之（伊斯兰历643年）。', src='enwiki;' + ZEN, **C))
if A4:
    EVS.append(ev('Urus Khan\'s campaigns on Sarai', '兀鲁思汗进攻萨莱', 'evt.invasion', 1373, 1375, [(WHO, 'party', ''), (GHO, 'affected', '')],
                  'Urus drove out Mamai\'s khan from Sarai (1373) and took it again in 1374, losing it to Qaghan Beg in 1375.', '兀鲁思逐马麦所立之汗出萨莱（1373年），1374年再取之，1375年失于合罕·别。'))
    EVS.append(ev('Toqtamysh\'s conquest of the White Horde', '脱脱迷失征服白帐汗国', 'evt.invasion', 1378, 1379, [(WHO, 'affected', 'end'), (TIM, 'party', '')],
                  'With Timur\'s troops Toqtamysh defeated Urus\'s son Timur-Malik and took the left wing, from which he reunited the Golden Horde (1380).', '脱脱迷失得帖木儿之兵，败兀鲁思之子帖木儿·灭里而取左翼，并以之重新统一金帐汗国（1380年）。', **C))
lk('E00580', [(CHG, 'party', ''), (OGD, 'party', '')])
lk('E00608', [(CHG, 'affected', 'end' if A2 else '')])
lk('E00610', [(TIM, 'party', '')])
lk('E00655', [(WMG, 'affected', 'end'), (TFG, 'party', ''), (BUK, 'party', '')])
lk('E01951', [(TIM, 'party', '')])

# ------------------------------------------------------------------ 9. records (exclusions.csv): tested and recorded (S176 C038, C051, C052)
REC = [
    dict(name_en='Principality of Pelym', name_zh='佩雷姆公国', start=1450, end=1594, outcome='i5_v3', related_polity_id=SIB, region_id=NA, source='enwiki',
         reason_en='Mansi princes of Pelym with Konda as a fief, who raided Perm from the 1480s and long resisted Moscow; but they stood under the Khanate of Sibir, whose wars against Moscow they joined, and from 1583 faced Kod and the Muscovites until annexation (1594); no enwiki article of its own and few dated princes (R6 a, I5 V3; S176 C051; S180)',
         reason_zh='佩雷姆之曼西诸公，以孔达为封地，1480年代起袭掠彼尔姆，久抗莫斯科；然其臣属西伯利亚汗国，随之与莫斯科交战，1583年起受科达与莫斯科夹攻，至1594年被兼并；英文维基无专条，有年可考之公甚少（R6 a，I5 V3；S176 C051；S180）'),
    dict(name_en='Principality of Kod', name_zh='科达公国', start=1450, end=1643, outcome='i5_v3', related_polity_id=SIB, region_id=NA, source='enwiki',
         reason_en='Khanty princes (the Alachevs) with fortified towns on the Ob, who recognised the supremacy of the Khanate of Sibir, then of Moscow (1483), returned to Sibir and from 1583 served Russia with 300 warriors in its campaigns until annexation (1643); Prince Moldan\'s resistance (1483–1499) was crushed and its wars with Pelym and Kondia were fought within the overlords\' systems (R6 a, I5 V3; S176 C051; S180)',
         reason_zh='汉特诸公（阿拉切夫家族），于鄂毕河畔有设防城镇，先承认西伯利亚汗国之宗主权，继而臣属莫斯科（1483年），复归西伯利亚，1583年起以三百战士随俄国征战，至1643年被兼并；莫尔丹公之抵抗（1483—1499年）被平，其与佩雷姆及孔达之战皆在宗主体系之内（R6 a，I5 V3；S176 C051；S180）'),
    dict(name_en='Obdorsk, Lyapin and Konda principalities and the Piebald Horde', name_zh='奥布多尔斯克、利亚平与孔达诸公国及花斑帐', start=1450, end=1650, outcome='non_polity', related_polity_id=SIB, region_id=NA, source='enwiki',
         reason_en='Khanty, Mansi and Selkup chiefdoms and the Ket–Selkup confederation of the Piebald Horde, known almost only from Russian yasak records, without one paramount prince over several districts for about 25 years (R6 a: non_polity; S176 C051; S180)',
         reason_zh='汉特、曼西与塞尔库普诸酋邦及花斑帐（凯特—塞尔库普联盟），几仅见于俄国实物税册，无一位约二十五年间统领数区之最高首领（R6 a：非政权；S176 C051；S180）'),
    dict(name_en='Yenisei Kyrgyz uluses (Altysar, Yezer, Tuba, Altyr)', name_zh='叶尼塞吉尔吉斯诸兀鲁思（阿尔特萨尔、叶泽尔、图瓦、阿尔特尔）', start=1600, end=1703, outcome='i5_v3', related_polity_id=KYR, region_id=NA, source='enwiki',
         reason_en='The four Kyrgyz uluses of the Minusinsk basin in the 17th century, vassals in turn of the Altan Khans and the Dzungars, in whose wars they fought, until the Dzungars removed most of the Kyrgyz (1703) (R6 a, I5 V3; S176 C052; S180)',
         reason_zh='17世纪米努辛斯克盆地之吉尔吉斯四兀鲁思，先后为阿勒坦汗与准噶尔之藩属，随其征战，至1703年准噶尔迁走大部吉尔吉斯人（R6 a，I5 V3；S176 C052；S180）')]
if not A6:
    REC.append(dict(name_en='Qarlughids of Ghazni and Kurraman', name_zh='加兹尼与库拉曼之哈剌鲁王朝', start=1238, end=1266, outcome='i5_v3', related_polity_id=DEL, region_id=CA, source='enwiki;' + ZEN,
                    reason_en='Qarlugh maliks of Ghazna, Kurraman and Banian with their own coins, but tributaries of the Mongols, whose armies drove them from Ghazna, Banian and Multan, and suitors of Delhi; their switches of allegiance were a buffer\'s survival, not war on their own account (D6 b, I5 V3; S176 C038; S180)',
                    reason_zh='加兹尼、库拉曼与巴尼安之哈剌鲁马利克，自铸钱币，然为蒙古之纳贡者，蒙古军先后将其逐出加兹尼、巴尼安与木尔坦，又求附于德里；其转换归附乃缓冲者之自存，非自主之战争（D6 b，I5 V3；S176 C038；S180）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **{k: v for k, v in r.items()})

# ------------------------------------------------------------------ 10. administrations (W10): none — every end and gap passes the land to a polity in the data
#   Karts 1381 → Timurid Empire; Chagatai Khanate 1360 → Moghulistan (gap, D2 a), 1370 → Timurid Empire; Timurid Empire 1507 → Khanate of
#   Bukhara; Uzbek Khanate 1471 → Khanate of Sibir and the Kazakh Khanate; Sibir 1598 → Russian Empire (Tsardom); Sufis → Timurid Empire;
#   Timurid Samarkand 1501, Western Moghulistan 1503, Ferghana 1504 → Khanate of Bukhara; Hisar 1494 → Timurid Samarkand; Kabul 1502–1504
#   under Muqim Arghun and then Babur (the Mughal Empire's nominal start, S176 C048: no foreign administration); Qarlughids 1266 → the
#   Mongol khanates; White Horde 1379 → Golden Horde; Ögedeid Khanate 1306 → Chagatai Khanate.

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(KRT, 'Kartids', 'same', 'Q1734616', f'Snapshots 1344–1384 (475–577 thousand km²); the data has {KT0}–1381 (date_check)', f'快照1344—1384年（47.5万至57.7万平方公里）；本数据作{KT0}—1381年（date_check）')
CW(CHG, 'Chagatai Khanate', 'same', 'Q487829', 'Snapshots 1294–1351 (2.45–2.46 million km²) are this khanate; those of 1352–1462 draw Moghulistan (P00647, part); the data has 1260–1370 (date_check)', '快照1294—1351年（245万至246万平方公里）即本汗国；1352—1462年者所绘为蒙兀儿斯坦（P00647，part）；本数据作1260—1370年（date_check）')
CW(CHG, '(Allegiance of Chagatai Khanate to Yuan Dynasty)', 'composite', 'Q487829', 'Composite of the khanate with the Yuan, 1294–1374 (the nominal allegiance after the peace of 1304)', '汗国与元朝之复合实体，1294—1374年（1304年和约后之名义归附）')
CW(TIM, 'Timurid Empire', 'same', 'Q484195', 'Snapshots 1375–1528 (0.12–5.14 million km²); the data has 1370–1507 (date_check: the later snapshots draw Badi al-Zaman\'s remnants and Babur\'s Kabul; those of 1475–1506 include Timurid Samarkand and the appanages)', '快照1375—1528年（12万至514万平方公里）；本数据作1370—1507年（date_check：后期快照绘巴迪·扎曼残部与巴布尔之喀布尔；1475—1506年者含撒马尔罕帖木儿王国与诸封地）')
for nm in ('(Allegiance of Jalayirid Sultanate to Timurid Empire)', '(Vassalage of Kingdom of Georgia to Timurid Empire)', '(Vassalage of Qara Qoyunlu to Timurid Empire)'):
    CW(TIM, nm, 'composite', 'Q484195', 'A Cliopatria grouping of the empire with a vassal; the Timurid member is this polity', 'Cliopatria将帝国与一藩属之归组；帖木儿一方即本政权')
CW(SIB, 'Khanate of Sibir', 'same', 'Q190513', 'Snapshots 1429–1587 (2.41–4.41 million km², the whole forest zone); the data has 1468–1598 (date_check: Cliopatria counts the khans of Tyumen from 1429 and ends at Yermak\'s years)', '快照1429—1587年（241万至441万平方公里，整个森林带）；本数据作1468—1598年（date_check：Cliopatria自1429年计秋明诸汗，止于叶尔马克之时）')
if A4:
    CW(WHO, 'White Horde', 'same', 'Q2553863', 'Snapshots 1363–1384 (2.52 million km²); the data has c. 1360–1379 (date_check: after 1379 the left wing was Toqtamysh\'s base inside the reunited Horde)', '快照1363—1384年（252万平方公里）；本数据作约1360—1379年（date_check：1379年后左翼为重新统一之汗国内脱脱迷失之根据地）')
else:
    CW(GHO, 'White Horde', 'part', 'Q2553863', 'Snapshots 1363–1384: the left wing of the Jochid ulus, counted inside the Golden Horde (S180 D4 b)', '快照1363—1384年：术赤兀鲁思左翼，计入金帐汗国（S180 D4 b）')
if A5:
    CW(TKB, 'Kapisa', 'same', 'Q28336424', 'Snapshots 1475–1506 (117 thousand km²): Ulugh Beg Kabuli\'s Kabul; the data has 1469–1502 (date_check; the 1502–1506 snapshot draws Muqim\'s and Babur\'s Kabul)', '快照1475—1506年（11.7万平方公里）：兀鲁伯·喀布里之喀布尔；本数据作1469—1502年（date_check；1502—1506年快照绘穆基姆与巴布尔之喀布尔）')
else:
    CW(TIM, 'Kapisa', 'part', 'Q28336424', 'Snapshots 1475–1506: Ulugh Beg Kabuli\'s Kabul, counted as an appanage (S180 D5 b)', '快照1475—1506年：兀鲁伯·喀布里之喀布尔，计为封地（S180 D5 b）')
CW(TRP, 'Eastern Chagatai Khanate', 'part', 'Q1191125', 'Snapshots 1492–1511 (285–303 thousand km²): Ahmad Alaq\'s eastern khanate and his sons (S176 C045); the data has the Turpan Khanate 1487–1570', '快照1492—1511年（28.5万至30.3万平方公里）：阿黑麻之东部汗国及其诸子（S176 C045）；本数据之吐鲁番汗国作1487—1570年')
CW(YAR, 'Western Moghulistan', 'part', 'Q1191125', 'Snapshots 1519–1635 (140–285 thousand km²): the Yarkent Khanate\'s lands, not Mahmud Khan\'s Tashkent (S176 C044 checked in S180)', '快照1519—1635年（14万至28.5万平方公里）：叶尔羌汗国之地，非马哈木汗之塔什干（S176 C044，S180核对）')
CW(MOG, 'East Turkestan', 'part', 'Q840601', 'Snapshots 1463–1474 (1.08 million km²): Moghulistan under Esen Buqa II\'s successors and Yunus Khan (the "East Turkestan" date check carried from G01, S176 C045; its Wikidata item is the region)', '快照1463—1474年（108万平方公里）：也先不花二世之后继与羽奴思汗时之蒙兀儿斯坦（G01延续之“East Turkestan” date_check，S176 C045；其维基数据项为地区）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #13 Mongol Empire (1227–1260),
#     #8 Mughal Empire (1557–1707), #10 Abbasid Caliphate (810–861), #12 Rouran (steppe), #6 Western Qin (typical small state).
#     One S grade proposed: the Timurid Empire's Military under Timur (1370–1405), against the Mongol anchor (flagged for review).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
ORD = le('C', 'ordinary for the region and time.', '本地区当时一般水平。')
STD = le('C', 'standard technology of the time.', '当时通行技术。')
NOMAD_T = g('C', 'Mounted archery of the steppe with oasis crafts.', '草原骑射兼绿洲工艺。')
OASIS_T = g('C', 'Canal irrigation, brick building and minting of the oases.', '绿洲之渠道灌溉、砖砌建筑与铸币。')
RT = {}
RT[KRT] = ([CC(le('C', 'Herat rebuilt after the Mongol destruction.', '蒙古毁城后重建之赫拉特。'), g('C', 'Served Mongol campaigns; subdued Sistan (1263–1264).', '随蒙古征战；平锡斯坦（1263—1264年）。'), ORD, STD,
               g('C', 'A malik ruling by Mongol favour; poisoned by the Ilkhan.', '凭蒙古恩宠统治之马利克；为伊儿汗所毒杀。'), ORD),
            CC(g('C', 'Herat recovering as a market of Khorasan.', '赫拉特复为呼罗珊之市场。'), g('C', 'Destroyed Öljeitü\'s army (1306); withstood Yasa\'ur (1319–1320).', '歼完者都之军（1306年）；抵御牙撒兀儿（1319—1320年）。'), ORD, STD,
               g('C', 'Family rule under Ilkhanid confirmation; quarrels among brothers.', '伊儿汗确认下之家族统治；兄弟相争。'), ORD)] if A1 else []) + [
           CC(g('B', 'Commercial vitality of Herat at the Kartid peak.', '卡尔特极盛时赫拉特商业繁荣。'), g('B', 'Beat the Sarbadars at Zava (1342); campaigns against the Chagatai amirs.', '于扎瓦败萨尔巴达尔（1342年）；征讨察合台诸异密。'),
              g('C', 'Persian letters of Herat (Sayfi Harawi); the Friday mosque restored.', '赫拉特之波斯文学（赛菲·哈拉维）；重修聚礼清真寺。'), STD,
              g('B', 'Stable rule of one malik for forty years; tribute ended 1349.', '一位马利克稳定统治四十年；1349年止贡。'), ORD),
           CC(le('C', 'Herat\'s trade under threat.', '赫拉特之商贸受威胁。'), g('D', 'Herat fell to Timur without a battle (1381).', '赫拉特未经一战而陷于帖木儿（1381年）。'), ORD, STD,
              g('C', 'Lands split with a stepbrother; nobles courted Timur.', '与异母弟分地；贵族暗通帖木儿。'), ORD)]
RT[CHG] = [CC(le('C', 'Transoxiana ravaged; Mas\'ud Beg kept the towns\' revenues.', '河中遭蹂躏；麻速忽伯维持诸城财赋。'), g('B', 'Alghu took Khwarazm and Transoxiana; Baraq fought the Ilkhans.', '阿鲁忽取花剌子模与河中；八剌与伊儿汗交战。'), ORD, NOMAD_T,
              g('C', 'Khans made and unmade amid the Toluid war.', '托雷系内战中诸汗旋立旋废。'), ORD),
           CC(g('B', 'Mas\'ud Beg\'s silver coinage and the recovery of the towns.', '麻速忽伯之银币与诸城之复苏。'), g('A', 'Kaidu and Duwa fought the Yuan from Almaliq to Karakorum and raided India.', '海都与都哇与元交战自阿力麻里至哈剌和林，并袭印度。'),
              ORD, NOMAD_T, g('C', 'Khans appointed by Kaidu; rule through princes and tribes.', '诸汗由海都任命；借宗王与部落统治。'), ORD),
           CC(g('B', 'Trade restored after the peace of 1304.', '1304年和约后商贸恢复。'), g('B', 'Took Chapar\'s lands; wars with the Ilkhans and raids into India.', '取察八儿之地；与伊儿汗交战并袭印度。'), ORD, NOMAD_T,
              g('C', 'Succession by kurultai and banquet murders.', '以忽里台与宴中弑杀定继承。'), ORD),
           CC(g('B', 'Kebek\'s unified silver coinage (1321).', '怯别之统一银币（1321年）。'), g('B', 'Tarmashirin raided as far as Delhi.', '答儿麻失里袭掠远至德里。'),
              g('C', 'Conversion of the khans to Islam; Qarshi palace.', '诸汗皈依伊斯兰；卡尔希宫。'), NOMAD_T, g('B', 'Kebek\'s administrative districts (tümens) in Transoxiana.', '怯别于河中设行政区（土绵）。'), ORD),
           CC(le('C', 'trade disrupted by civil strife.', '商贸为内乱所扰。'), g('C', 'No expansion; tribes fight each other.', '无扩张；诸部相攻。'), ORD, NOMAD_T,
              g('D', 'Eight khans in twelve years; east and west split.', '十二年间八汗；东西分裂。'), ORD)]
RT[CHG] += ([CC(le('C', 'Transoxian agriculture and towns.', '河中之农业与城镇。'), g('C', 'Made Herat tributary (1351); raids on Khwarazm.', '令赫拉特纳贡（1351年）；袭花剌子模。'), ORD, OASIS_T,
                g('C', 'Amirs rule through figurehead khans.', '诸异密以傀儡汗统治。'), ORD),
             CC(le('C', 'towns besieged and taxed by rival amirs.', '诸城为相争之异密所围所征。'), g('D', 'Defeated by the Moghuls at the Mire (1365).', '于泥沼之战败于蒙兀儿（1365年）。'), ORD, OASIS_T,
                g('D', 'Rival amirs Husayn and Timur contend for power.', '异密忽辛与帖木儿争权。'), ORD)] if A2 else
            [CC(le('C', 'Transoxian agriculture and towns.', '河中之农业与城镇。'), g('C', 'Made Herat tributary (1351); raids on Khwarazm.', '令赫拉特纳贡（1351年）；袭花剌子模。'), ORD, OASIS_T,
                g('C', 'Amirs rule through figurehead khans.', '诸异密以傀儡汗统治。'), ORD),
             CC(le('C', 'towns ruined by invasions and rival amirs.', '诸城毁于入侵与相争之异密。'), g('D', 'Overrun by the Moghuls (1360); defeated at the Mire (1365).', '为蒙兀儿所蹂躏（1360年）；败于泥沼之战（1365年）。'), ORD, OASIS_T,
                g('D', 'Anarchy of the amirs and foreign conquest.', '诸异密混战与外族征服。'), ORD)])
RT[TIM] = [CC(g('A', 'Samarkand enriched by tribute and deported craftsmen; caravan routes secured.', '撒马尔罕因贡赋与迁入之工匠而富庶；商路畅通。'),
              g('S', 'Defeated the Golden Horde, Delhi, the Mamluks and the Ottomans; campaigns from Anatolia to India.', '败金帐汗国、德里、马穆鲁克与奥斯曼；征战自安纳托利亚至印度。'),
              g('A', 'Bibi Khanym, Shah-i Zinda, Ak Saray: an architecture copied across the Persianate world.', '比比哈努姆、沙赫静达、白宫：为波斯文化圈所效仿之建筑。'),
              g('B', 'Monumental tiled domes and siege engineering on a grand scale.', '宏伟之琉璃穹顶与大规模攻城工程。'),
              g('B', 'Yasa and sharia under one conqueror; appanages for princes.', '一位征服者治下之札撒与沙里亚；宗王分领封地。'),
              g('C', 'Massacres and ruin in conquered lands offset the capital\'s wealth.', '被征服地区之屠戮与残破抵消都城之富庶。')),
           CC(g('A', 'Herat and Samarkand at the centre of the overland trade; embassies with the Ming.', '赫拉特与撒马尔罕居陆路贸易中心；与明朝互使。'),
              g('B', 'Campaigns against the Qara Qoyunlu kept western Iran tributary.', '征黑羊王朝使西伊朗纳贡。'),
              g('A', 'The Timurid Renaissance: Baysunghur\'s Shahnameh, Herat painting, Ulugh Beg\'s madrasa.', '帖木儿文艺复兴：拜松忽儿《列王纪》、赫拉特绘画、兀鲁伯经学院。'),
              g('B', 'Ulugh Beg\'s observatory and star catalogue (Zij-i Sultani).', '兀鲁伯天文台与星表（《苏丹历数书》）。'),
              g('B', 'Shah Rukh\'s Persian bureaucracy and sharia; princes in appanages.', '沙哈鲁之波斯官僚与沙里亚；宗王分镇。'),
              g('B', 'Gawhar Shad\'s and the princes\' endowments in Herat and Samarkand.', '高哈尔·沙德与诸王于赫拉特和撒马尔罕之捐建。')),
           CC(g('B', 'Trade continued in Samarkand and Herat.', '撒马尔罕与赫拉特之商贸延续。'), g('C', 'Princes fought each other; the Uzbeks raided.', '诸王相攻；乌兹别克进袭。'),
              g('B', 'Ulugh Beg\'s court of astronomers until his murder.', '兀鲁伯之天文学者宫廷，至其遇害。'), g('B', 'The Samarkand observatory still at work.', '撒马尔罕天文台仍在运作。'),
              g('D', 'Patricide and civil war among the princes.', '弑父与诸王内战。'), ORD),
           CC(g('B', 'Transoxiana and Khorasan reunited; Naqshbandi estates prospered.', '河中与呼罗珊重归统一；纳克什班迪地产兴盛。'), g('B', 'Reunited the realm; later defeated by Uzun Hasan.', '重新统一疆域；终败于乌尊·哈桑。'),
              g('B', 'Khoja Ahrar\'s Naqshbandi order; Herat\'s workshops.', '和卓阿赫拉尔之纳克什班迪教团；赫拉特之工坊。'), STD,
              g('B', 'Abu Sa\'id restored central rule with his sons in appanages.', '卜撒因恢复集权，诸子分领封地。'), ORD),
           CC(g('B', 'Herat a rich market and centre of crafts.', '赫拉特为富庶之市场与手工业中心。'), g('C', 'Held Khorasan against Samarkand; fell to the Uzbeks.', '据呼罗珊以抗撒马尔罕；终亡于乌兹别克。'),
              g('A', 'Nava\'i, Jami and Bihzad shaped Persian and Turkic letters and painting.', '纳瓦依、贾米与毕赫扎德影响波斯与突厥文学及绘画。'), STD,
              g('B', 'Long reign with Nava\'i\'s administration; sons\' revolts.', '在位长久，纳瓦依主政；诸子叛乱。'),
              g('B', 'Nava\'i\'s endowed madrasas, hospitals and baths.', '纳瓦依捐建之经学院、医院与浴室。'))]
RT[UZK] = [CC(le('C', 'pastoral economy of the Tura and Tobol.', '图拉河与托博尔河之游牧经济。'), g('B', 'Took Urgench (1430–1431); beat rival khans near Astrakhan.', '取玉龙杰赤（1430—1431年）；于阿斯特拉罕附近败诸敌汗。'),
              le('C', 'Persian works translated into Turkic at court.', '宫廷将波斯著作译为突厥语。'), NOMAD_T, g('C', 'A khan over tribal begs.', '统领部落伯克之汗。'), ORD),
           CC(g('C', 'Syr Darya towns added to the pastoral economy.', '锡尔河诸城并入游牧经济。'), g('B', 'Master of the eastern steppe; Abu Sa\'id paid tribute.', '东部草原之主；卜撒因纳贡。'),
              ORD, NOMAD_T, g('C', 'A khan over tribal begs from Sighnaq.', '据昔格纳黑统领部落伯克之汗。'), ORD),
           CC(le('C', 'pastoral economy disrupted by war.', '游牧经济为战争所扰。'), g('D', 'Defeated by the Oirats; tribes left with Kerei and Janibek.', '败于瓦剌；诸部随克烈与贾尼别克离去。'), ORD, NOMAD_T,
              g('D', 'Tribes defect; the khan\'s son killed by a rival.', '诸部离叛；汗子为敌所杀。'), ORD)]
RT[SIB] = [CC(le('C', 'fur and forest trade with Kazan and Bukhara.', '与喀山及布哈拉之毛皮与林产贸易。'), g('C', 'Ibak killed Akhmat of the Great Horde (1481).', '伊巴克杀大帐汗阿黑麻（1481年）。'), ORD, STD,
              g('C', 'A khan over mirzas who led their own warriors.', '统领各领其兵之米尔扎之汗。'), ORD),
           CC(le('C', 'fur trade; tribute to Moscow from 1555.', '毛皮贸易；1555年起向莫斯科纳贡。'), g('C', 'Held its own between Shaybanid rivals and Moscow.', '于昔班系敌手与莫斯科之间自保。'), ORD, STD,
              g('C', 'Taibugid khans contested by the Shaybanids.', '泰布加家族诸汗受昔班系挑战。'), ORD),
           CC(le('C', 'fur trade and tribute of the forest peoples.', '毛皮贸易与森林诸族之贡赋。'), g('D', 'Lost Isker to a Cossack band (1582); overrun by Russian forts.', '伊斯克尔失于一支哥萨克（1582年）；为俄国诸堡所逼。'),
              g('C', 'Islam spread among the Tatars under Kuchum.', '库楚汗时伊斯兰教传布于鞑靼人。'), STD, g('C', 'Mirzas defected after 1582.', '1582年后诸米尔扎离叛。'), ORD)]
RT[SUF] = [CC(g('B', 'Urgench a rich trade city between the Horde and Transoxiana.', '玉龙杰赤为汗国与河中之间之富庶商城。'), g('C', 'Seized Kath and Khiva; lost them to Timur.', '夺柯提与希瓦；复失于帖木儿。'),
              g('C', 'Khwarazmian Turkic letters; the Sufid mausoleum (1370).', '花剌子模突厥文学；苏非王朝陵墓（1370年）。'), OASIS_T, g('C', 'Rule of one Qongrat family.', '一弘吉剌家族之统治。'), ORD)] + (
          [] if A7 else [CC(le('C', 'Urgench burned in 1379.', '玉龙杰赤1379年被焚。'), g('D', 'Crushed by Timur (1388).', '为帖木儿所平（1388年）。'), ORD, OASIS_T,
                             g('C', 'A ruler under Timur\'s shadow.', '帖木儿威压下之统治者。'), g('D', 'Urgench razed and its irrigation ruined.', '玉龙杰赤被夷，灌溉被毁。'))])
RT[TSM] = [CC(g('B', 'Samarkand and Bukhara on the caravan routes.', '撒马尔罕与布哈拉居商路要冲。'), g('C', 'Repelled the Qara Qoyunlu; failed against Herat.', '击退黑羊王朝；攻赫拉特未果。'),
              g('C', 'Samarkand\'s madrasas and Khoja Ahrar\'s circle.', '撒马尔罕之经学院与和卓阿赫拉尔之门。'), OASIS_T, g('C', 'Amirs and the Naqshbandi shaykh dominate the sultan.', '诸异密与纳克什班迪长老左右苏丹。'), ORD),
           CC(le('C', 'Samarkand besieged repeatedly.', '撒马尔罕屡遭围攻。'), g('D', 'The city changed hands five times; taken by the Uzbeks.', '城五度易手；为乌兹别克所取。'), ORD, OASIS_T,
              g('D', 'Princes and amirs fight over the throne.', '诸王与异密争夺王位。'), ORD)]
RT[WMG] = [CC(le('C', 'Tashkent\'s trade and the Moghul pastures.', '塔什干之商贸与蒙兀儿牧地。'), g('C', 'Held Tashkent against the Timurids; lost to the Kazakhs and Shaybani.', '保塔什干以抗帖木儿王公；败于哈萨克与昔班尼。'), ORD, NOMAD_T,
              g('C', 'A khan with the Dughlat amirs.', '汗与杜格拉特诸异密。'), ORD)]
if A6:
    RT[QRL] = [CC(g('B', 'Trade intermediary between the Mongol lands and India; abundant coinage.', '蒙古地区与印度之贸易中介；钱币丰富。'), g('C', 'Took and lost Multan; driven from Ghazna by the Mongols.', '取而复失木尔坦；为蒙古逐出加兹尼。'),
                  ORD, STD, g('C', 'Maliks of one house balancing two powers.', '一家族之马利克周旋于两强之间。'), ORD)]
if not A3:
    RT[OGD] = [CC(g('B', 'Mas\'ud Beg\'s coinage and the Silk Road towns.', '麻速忽伯之钱币与丝路诸城。'), g('A', 'Fought the Yuan from Almaliq to Karakorum for thirty years.', '与元交战自阿力麻里至哈剌和林三十年。'),
                  ORD, NOMAD_T, g('C', 'Rule through Chinggisid princes and appointed khans.', '借成吉思汗系宗王与所立诸汗统治。'), ORD)]
if A4:
    RT[WHO] = [CC(le('C', 'pastoral economy of the eastern Kipchak steppe.', '钦察草原东部之游牧经济。'), g('B', 'Urus took Sarai twice and fought Toqtamysh and Timur.', '兀鲁思两取萨莱，并与脱脱迷失及帖木儿交战。'), ORD, NOMAD_T,
                  g('C', 'Short reigns and murders among the khans.', '诸汗在位短暂，相互弑杀。'), ORD)]
if A5:
    RT[TFG] = [CC(le('C', 'farming of the Ferghana valley.', '费尔干纳河谷之农业。'), g('C', 'Wars with Samarkand and the Moghuls over Tashkent.', '与撒马尔罕及蒙兀儿争塔什干。'), ORD, OASIS_T,
                  g('C', 'A prince and his amirs; Tambal\'s usurpation.', '王公及其异密；坦巴尔篡权。'), ORD)]
    RT[TKB] = [CC(le('C', 'Kabul\'s trade between Khorasan and India.', '喀布尔居呼罗珊与印度之间之商贸。'), g('C', 'Held Kabul and Ghazni against the tribes.', '据喀布尔与加兹尼以御诸部。'),
                  g('B', 'Kabul a cultural centre: royal scriptorium and gardens.', '喀布尔为文化中心：王家书坊与园林。'), STD, g('C', 'One prince\'s long personal rule.', '一位王公长期之个人统治。'), ORD)]
    RT[THS] = [CC(le('C', 'farming and trade of the upper Oxus valleys.', '阿姆河上游河谷之农业与商贸。'), g('C', 'Took Badakhshan and Kunduz; raids into Kafiristan.', '取巴达赫尚与昆都士；进袭卡菲里斯坦。'), ORD, STD,
                  g('C', 'A prince ruling through the amirs of Hisar.', '借希萨尔诸异密统治之王公。'), ORD)]
RSRC = {KRT: 'enwiki;' + IR_KART, CHG: 'enwiki;' + CHIR, TIM: 'enwiki;' + CHIR, UZK: 'enwiki', SIB: 'enwiki', SUF: 'enwiki;' + IR_CHOR, TSM: 'enwiki;' + CHIR, WMG: 'enwiki'}
for p, s_ in ((QRL, 'enwiki;' + ZEN), (OGD, 'enwiki;' + BIRAN), (WHO, 'enwiki;' + CLIO), (TFG, 'enwiki'), (TKB, 'enwiki;' + CLIO), (THS, 'enwiki')):
    if p:
        RSRC[p] = s_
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
