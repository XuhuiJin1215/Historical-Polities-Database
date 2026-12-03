"""S164 — S3-G04-B11: Vijayanagara and the Deccan sultanates, 1325–1687. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S164-G04-B11.md. Template: changes/S163_G04_B10b.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the Madurai Sultanate (P00636), the Vijayanagara Empire (P00640), the Bahmani Sultanate (P00648), the Khandesh Sultanate
(P00676), the Berar (P00749), Ahmadnagar (P00750), Bijapur (P00751), Bidar (P00753) and Golconda (P00775) sultanates and the
Gajapati Empire (P00713); adds: the Reddi Kingdom (Kondavidu), the Musunuri Nayakas and the Recherla Nayakas (S151 C101–C103),
with the Rajahmundry Reddi kingdom (D7) and the kingdom of Khurda (D10 b); tests and records: the Vijayanagara amaranayakas (C104),
Baglana (C131), Jawhar (C132), Khurda (C175, D10) and the Garhjat states (C176). Carried from S159: the Gajapati start (1435).

Switches (recommendation first; see the report):
  D1 Bahmani Sultanate, start: 'a' 1347 (Hasan Gangu crowned at Daulatabad on 3 August 1347 after routing the besieging army;
     "Nominal start: 1345", Ismail Mukh's proclamation) | 'b' 1345 (Ismail Mukh proclaimed sultan by the rebel amirs).
  D2 Vijayanagara Empire, start: 'a' 1346 (R1 a: the Sangama brothers held the Hoysala north until Ballala III's death (1343) and
     Ballala IV's fall (c. 1346); the Sringeri grant of 1346 names Harihara lord of the land between the seas; "Nominal start:
     1336") | 'b' 1336 (the traditional foundation).
  D3 Bidar Sultanate / end of the Bahmanis: 'a' Bahmani to 1527, Bidar from 1527 (Kalimullah's flight left Amir Barid
     independent; the Barid regency 1492–1527 recorded as effective rulers of the Bahmani state) | 'b' Bahmani to 1542, Bidar from
     1542 (title rule v1.10: Ali Barid took the royal title in 1542).
  D4 Golconda Sultanate, start: 'a' 1518 (Mahmud Shah Bahmani's death; enwiki 7 December 1518) | 'b' 1512 (CHI III and EB 1911).
  D5 Khandesh Sultanate: 'a' dependency gap 1591–1597 (R2 a: Raja Ali Khan accepted Akbar's suzerainty and a mansab of 5000 and
     died fighting on the Mughal side; Bahadur Shah refused service and fought Akbar, 1599–1601) | 'b' no gap.
  D6 Gajapati Empire, end: 'a' 1568 (Govinda Vidyadhara's Bhoi house (1541) and Mukunda Deva (1560) took the throne from inside the
     state: v1.11, phases; the Karrani conquest of 1568) | 'b' 1541 (legacy: the Suryavamsa line ends).
  D7 Rajahmundry Reddi kingdom: 'a' add as a polity, c. 1402–1448 (Kataya Vema's eastern kingdom, separate from Kondavidu after
     Peda Komati Vema's seizure, to the Gajapati conquest) | 'b' record (a branch and province of the Kondavidu kingdom, subject to
     Vijayanagara from 1423).
  D8 Musunuri Nayakas, start: 'a' c. 1330 (Prolaya Nayaka's Vilasa grant at Rekapalle) | 'b' 1336 (Kapaya Nayaka took Warangal).
  D9 Recherla Nayakas, end: 'a' 1435 (Bahmani capture of Warangal and Rachakonda; enwiki/Talbot; CHI: Warangal annexed by 1435) |
     'b' 1475 (the fall of Devarakonda).
  D10 Khurda (S151 C175): 'a' record i5_v3 (R2 a: Ramachandra Deva held Khurda from the Mughal settlement of 1592 as a subordinate
     king; the years 1717–1804 carried to B16 as a test) | 'b' add the kingdom of Khurda, 1568–1592.

Run from the repo root:  python changes/S164_G04_B11.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10')
SW = {k: os.environ.get(f'S164_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8, A9, A10 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S164')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
MAD, VIJ, BAH, KHA, BER, AHM, BIJ, BID, GOL, GAJ = ('P00636', 'P00640', 'P00648', 'P00676', 'P00749', 'P00750', 'P00751', 'P00753',
                                                    'P00775', 'P00713')
LEGACY = [MAD, VIJ, BAH, KHA, BER, AHM, BIJ, BID, GOL, GAJ]
DEL, MUG, BEN, KAR, GUJ, MAL, HOY, SAM, EGA, KAK, POR, MDN, MYS, KEL, GIN, TAN, JAF = (
    'P00562', 'P00782', 'P00656', 'P01377', 'P00683', 'P00695', 'P00417', 'P01707', 'P00494', 'P00540', 'P00528', 'P00786',
    'P00690', 'P00756', 'P00765', 'P00789', 'P00565')
TAG = ('S3-G04-B11 (S164): ', 'S3-G04-B11（S164）：')
BAH_S = 1347 if A1 else 1345
VIJ_S = 1346 if A2 else 1336
BAH_E = 1527 if A3 else 1542
BID_S = BAH_E
GOL_S = 1518 if A4 else 1512
GAJ_E = 1568 if A6 else 1541
MUS_S = 1330 if A8 else 1336
REC_E = 1435 if A9 else 1475

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
CR = 'https://www.cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/Turks-and-Afghans/'
for args in [
        ('chi3_deccan', 'W. Haig (ed.), The Cambridge History of India, vol. 3: Turks and Afghans (1928), ch. XV "The kingdom of the Deccan, 1347–1490", ch. XVI "The decline and fall of the kingdom of the Deccan" and ch. XVII "The five kingdoms of the Deccan, 1527–1599" (read at cristoraul.org)',
         CR + '16-HISTORY-OF-INDIA-THE-DECLINE-AND-FALL-OF-THE-KINGDOM-OF-THE-DECCAN.html', DATE,
         'Read: Ismail Mukh resigned the throne to Bahman, who died on 11 February 1358; Kapaya ("Kanhayya") made peace by ceding Golconda and the turquoise throne, on which Muhammad I sat on 21 March 1365; Ahmad Shah took Warangal at the end of 1424 and was settled at Bidar in 1429; Mahmud Gawan was executed on 5 April 1481; in 1490 Ahmad Nizam-ul-Mulk, Yusuf Adil Khan and Fathullah Imad-ul-Mulk became independent sovereigns; Sultan Quli Qutb-ul-Mulk assumed independence in Telingana in 1512; Mahmud Shah died on 7 December 1518; Kalimullah fled from Bidar (1527), leaving Amir Barid free to assert his independence; Ali Barid Shah succeeded in 1542; Tufal Khan was captured in April 1574 and Berar annexed to Ahmadnagar; in February 1577 Raja Ali Khan of Khandesh paid the tribute he had withheld; Talikota (5 January 1565 in this account)'),
        ('chi3_south', 'W. Haig (ed.), The Cambridge History of India, vol. 3: Turks and Afghans (1928), ch. XVIII "Hindu states in southern India, A.D. 1000–1565" (read at cristoraul.org)',
         CR + '18-HISTORY-OF-INDIA-HINDU-STATES-IN-SOUTHERN-INDIA.html', DATE,
         'Read: Harihara and Bukka were Hoysala officers; 1336 is the traditional date of the foundation; Vira Ballala III was taken prisoner and put to death in 1342; Virupaksha Ballala was anointed at Hampi about 1340 and perhaps fell a few years later; 1346 the last known date of Harihara; the Muslim kingdom of Madura destroyed in 1377; by 1435 Warangal had been annexed by the Bahmanis; Kapilendra (Kapilesvaradeva) acceded in 1435; Narasa deposed Virupaksha in 1487 ("the first usurpation"); Vira Narasimha deposed the Saluva Narasimha II after 1505; Krishna Raya acceded in 1509; the battle at Kembhavi (Raichur) 19 May 1520; the Aravidu brothers held power from 1542'),
        ('eb1911_vijayanagar', 'Encyclopaedia Britannica, 11th ed. (1911), "Vijayanagar" (read at en.wikisource)', EB + 'Vijayanagar', DATE,
         'Read: the kingdom lasted from about 1336 to 1565; founded by the brothers Harihara and Bukka; at its widest it stretched from sea to sea, from Masulipatam to Goa; warfare across the Raichur doab almost unceasing; two or three dynasties; downfall at Talikota (1565), the city sacked; the Raya fled to Penukonda and later to Chandragiri'),
        ('eb1911_deccan', 'Encyclopaedia Britannica, 11th ed. (1911), "Deccan" (history section) (read at en.wikisource)', EB + 'Deccan', DATE,
         'Read: the Bahmani dynasty established in 1347; its frontier advanced to Golconda in 1373, to Warangal in 1421 and to the Bay of Bengal in 1472; its dominions divided into Golconda, Bijapur, Ahmednagar, Bidar and Berar; Berar annexed by Ahmednagar in 1572, Bidar absorbed by Bijapur in 1609; Ahmednagar incorporated in the Mogul empire in 1598, Bijapur in 1686 and Golconda in 1688'),
        ('eb1911_bijapur', 'Encyclopaedia Britannica, 11th ed. (1911), "Bijapur" (read at en.wikisource)', EB + 'Bijapur', DATE,
         'Read: in 1489 Yusuf Adil Shah established himself as an independent sultan at Bijapur; Ali Adil Shah I (1557–1579) completed the fort (1566) and the great mosque; the Gol Gumbaz (1626–1656) and the Ibrahim Rauza (c. 1620); the rise of Sivaji under Muhammad Adil Shah; Aurangzeb took Bijapur in 1686'),
        ('eb1911_golconda', 'Encyclopaedia Britannica, 11th ed. (1911), "Golconda" (read at en.wikisource)', EB + 'Golconda', DATE,
         'Read: the capital of a large and powerful kingdom ruled by the Kutb Shahi dynasty, founded in 1512 by a Turkoman adventurer on the downfall of the Bahmani dynasty; subdued by Aurangzeb in 1687 and annexed to the Delhi empire; the diamonds of the Kutb Shahi dominions'),
        ('eb1911_ahmednagar', 'Encyclopaedia Britannica, 11th ed. (1911), "Ahmednagar" (read at en.wikisource)', EB + 'Ahmednagar', DATE,
         'Read: the town founded in 1494 by Ahmad Nizam Shah, who established a new monarchy which lasted till its overthrow by Shah Jahan in 1636'),
        ('eb1911_berar', 'Encyclopaedia Britannica, 11th ed. (1911), "Berar" (read at en.wikisource)', EB + 'Berar', DATE,
         'Read: in 1490 Imad-ul-Mulk, governor of Gawil, proclaimed his independence and annexed Mahur; he died in 1504; his descendants held the sultanate until Tufal Khan deposed Burhan Imad Shah (1561 in this account) and assumed the kingship; Murtaza Nizam Shah invaded Berar (1572 in this account) and annexed it'),
        ('eb1911_burhanpur', 'Encyclopaedia Britannica, 11th ed. (1911), "Burhanpur" (read at en.wikisource)', EB + 'Burhanpur', DATE,
         'Read: founded in 1400 by a prince of the Faruqi dynasty of Khandesh, whose successors held it for 200 years until the kingdom was annexed to the empire of Akbar; the Jama Masjid built by Ali Khan in 1588; famous for muslins, silks and brocades'),
        ('eb1911_gulbarga', 'Encyclopaedia Britannica, 11th ed. (1911), "Gulbarga" (read at en.wikisource)', EB + 'Gulbarga', DATE,
         'Read: made the capital of the Bahmani kings when they established their independence in 1347, and remained such until 1422; the great mosque entirely covered in'),
        ('eb1911_orissa', 'Encyclopaedia Britannica, 11th ed. (1911), "Orissa" (history section) (read at en.wikisource)', EB + 'Orissa', DATE,
         'Read: the early history in the temple archives largely mythical; Vishnu took the place of Siva in the royal worship; the Gajapati line extinguished in 1532–1534 (this account), and in 1578, after half a century of war, Orissa became a province of the Mogul empire; the tributary states (Garhjats), the most important Mayurbhanj, Keonjhar, Dhenkanal, Baud and Nayagarh'),
        ('eb1911_rajahmundry', 'Encyclopaedia Britannica, 11th ed. (1911), "Rajahmundry" (read at en.wikisource)', EB + 'Rajahmundry', DATE,
         'Read: in 1470 it was wrested from Orissa by the Mahommedans, retaken by Krishna Raja early in the 16th century, and held under Hindu rule until 1572, when it yielded to the Moslems of the Deccan'),
        ('telangana360_recherla', '"Recherla Padmanayaka dynasty" and "Hanumakonda history", Telangana360 (local history pages compiled from the inscriptions; read through the web fetch tool and search extracts)', 'https://telangana360.com/2016/09/recherla-padmanayaka-dynasty.html', DATE,
         'Read: lists of the Rachakonda and Devarakonda rulers with conflicting dates (Anapota Nayaka from 1361, the Ainavolu inscription of 19 July 1369; Singama Nayaka II from 1383/1384; Mada Nayaka from 1421; Singama Nayaka III from 1430; the Bahmanis took Rachakonda and Warangal by 1433; Devarakonda fell about 1475); a secondary compilation, used only with certainty disputed')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places)
for pid_, lat, lon, qid, men, mzh, nen, nzh in [
        ('place.ahmadnagar', '19.08', '74.73', 'Q223517', 'Ahilyanagar (Ahmednagar)', '阿希利亚讷格尔（艾哈迈德讷格尔）', 'Capital of the Nizam Shahs, founded by Ahmad Nizam Shah in 1494', '尼扎姆沙王朝之都，1494年艾哈迈德·尼扎姆沙所建'),
        ('place.bidar', '17.912', '77.52', 'Q461922', 'Bidar', '比德尔', 'Bahmani capital from Ahmad Shah I (1429) and seat of the Barid Shahs', '自艾哈迈德沙一世（1429年）起之巴赫曼尼都城，后为巴里德沙王朝驻地'),
        ('place.bijapur', '16.83', '75.71', 'Q3636023', 'Vijayapura (Karnataka)', '维贾亚普拉（卡纳塔克）', 'Capital of the Adil Shahs (Bijapur)', '阿迪尔沙王朝之都（比贾布尔）'),
        ('place.burhanpur', '21.311', '76.229', 'Q593193', 'Burhanpur', '布尔汉布尔', 'Capital of the Faruqi sultans of Khandesh, founded by Nasir Khan (1399/1400)', '坎德什法鲁基苏丹之都，纳西尔汗所建（1399/1400年）'),
        ('place.hyderabad', '17.362', '78.475', 'Q1361', 'Hyderabad', '海得拉巴', 'Founded by Muhammad Quli Qutb Shah (1591) beside Golconda', '穆罕默德·库利·库特卜沙所建（1591年），在戈尔康达旁'),
        ('place.vijayanagara', '15.334', '76.462', 'Q26732', 'Hampi', '亨比', 'The capital of the Vijayanagara kings on the Tungabhadra, sacked after Talikota (1565)', '通加巴德拉河畔之毗奢耶那伽罗都城，塔利科塔之战后遭洗劫（1565年）'),
        ('place.rajamahendravaram', '17.009', '81.778', 'Q1639492', 'Rajahmundry', '拉贾蒙德里', 'Capital of the later Eastern Chalukyas and of the Reddi kings of Rajahmundry', '后期东遮娄其与拉贾蒙德里雷迪诸王之都')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, modern_en=men, modern_zh=mzh, note_en=nen, note_zh=nzh, source=W,
               reason='coordinates and QID from the English Wikipedia API (S164)')
d.set_term('places', 'place.golconda', lat='17.383', lon='78.401', wikidata='Q4141623', modern_en='Golconda (Hyderabad)', modern_zh='戈尔康达（海得拉巴）',
           note_en='Fortress capital of the Qutb Shahs (hand point; the enwiki article gives no coordinates)', note_zh='库特卜沙王朝之要塞都城（手定坐标；英文维基未给坐标）', source=W, reason='QID from the English Wikipedia API, hand point (S164)')
d.recode_term('places', 'place.ellichpur', 'place.achalapura', reason='duplicate place: Ellichpur (Achalpur) is the same town as Acalapura (S164)', source=W)
d.set_term('places', 'place.achalapura', note_en='Acalapura (Ellichpur, Achalpur): probable early seat of Dantidurga; capital of the Imad Shahs of Berar', note_zh='阿遮罗补罗（埃利奇普尔、阿恰尔普尔）：檀提杜伽早期可能之驻地；贝拉尔伊马德沙王朝之都', source=W, reason='merged with Ellichpur (S164)')
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in [
        ('place.gulbarga', 'Gulbarga (Ahsanabad)', '古尔伯加（阿赫桑纳巴德）', 'Kalaburagi', '卡拉布拉吉', '17.329', '76.825', 'Q37112', 'First Bahmani capital (Ahsanabad), 1347–1429', '首个巴赫曼尼都城（阿赫桑纳巴德），1347—1429年'),
        ('place.vellore', 'Vellore', '韦洛尔', 'Vellore', '韦洛尔', '12.9165', '79.1325', 'Q300577', 'Fortress and seat of the later Aravidu kings (from Venkata II)', '后期阿拉维杜诸王之要塞与驻地（自文卡塔二世起）'),
        ('place.anegondi', 'Anegondi', '阿内贡迪', 'Anegundi', '阿内贡迪', '15.3527', '76.4919', 'Q2223823', 'First seat of the Sangama brothers on the north bank of the Tungabhadra', '桑伽马兄弟于通加巴德拉河北岸之首个驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
for pid_, en, zh, men, mzh, lat, lon, nen, nzh in [
        ('place.penukonda', 'Penukonda', '佩努孔达', 'Penukonda', '佩努孔达', '14.083', '77.596', 'Capital of the Aravidu kings after Talikota (hand point)', '塔利科塔之战后阿拉维杜诸王之都（手定坐标）'),
        ('place.chandragiri', 'Chandragiri', '钱德拉吉里', 'Chandragiri', '钱德拉吉里', '13.586', '79.317', 'Seat of the last Aravidu kings (hand point)', '末代阿拉维杜诸王之驻地（手定坐标）'),
        ('place.thalner', 'Thalner', '塔尔纳', 'Thalner', '塔尔纳', '21.25', '74.97', 'First seat of Malik Raja Faruqi on the Tapti (hand point)', '马利克·拉贾·法鲁基于达布蒂河之首个驻地（手定坐标）'),
        ('place.junnar', 'Junnar', '琼纳尔', 'Junnar', '琼纳尔', '19.208', '73.875', 'First seat of Ahmad Nizam Shah (Shivneri fort), and of Malik Ambar (hand point)', '艾哈迈德·尼扎姆沙之首个驻地（希夫内里堡），亦为马利克·安巴尔驻地（手定坐标）'),
        ('place.khadki', 'Khadki (Fatehnagar)', '卡德基（法特讷格尔）', 'Chhatrapati Sambhajinagar (Aurangabad)', '奥兰加巴德', '19.877', '75.343', 'Capital built by Malik Ambar (1610), later Aurangabad (hand point)', '马利克·安巴尔所建之都（1610年），后称奥兰加巴德（手定坐标）'),
        ('place.addanki', 'Addanki', '阿丹基', 'Addanki', '阿丹基', '15.81', '79.973', 'First capital of the Reddi kings (hand point)', '雷迪诸王之首个都城（手定坐标）'),
        ('place.kondavidu', 'Kondavidu', '孔达维杜', 'Kondaveedu Fort', '孔达维杜堡', '16.256', '80.264', 'Hill-fort capital of the Reddi kings from Anavota Reddi (hand point)', '自阿那沃塔·雷迪起雷迪诸王之山堡都城（手定坐标）'),
        ('place.rachakonda', 'Rachakonda', '拉查孔达', 'Rachakonda Fort', '拉查孔达堡', '17.12', '78.84', 'Fortress capital of the Recherla Nayakas (hand point)', '雷切尔拉纳亚卡之要塞都城（手定坐标）'),
        ('place.rekapalle', 'Rekapalle', '雷卡帕莱', 'Rekhapalli', '雷卡帕利', '17.55', '81.33', 'Seat of Prolaya Nayaka in the Sabari valley near Bhadrachalam (hand point)', '普罗拉亚·纳亚卡于跋陀罗恰拉姆附近萨巴里河谷之驻地（手定坐标）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon)
# ------------------------------------------------------------------ 1. names and polity fields
for pid, wiki, qid, f_en, f_zh, src in [
        (MAD, 'Madurai Sultanate', 'Q630910', 'Jalal al-Din Ahsan Shah', '贾拉勒丁·阿赫桑沙', 'enwiki;chi3_south'),
        (VIJ, 'Vijayanagara Empire', 'Q167639', 'Harihara I', '诃里诃罗一世', 'enwiki;chi3_south;eb1911_vijayanagar'),
        (BAH, 'Bahmani Sultanate', 'Q374521', 'Ala al-Din Bahman Shah (Hasan Gangu)' if A1 else 'Ismail Mukh (Nasir al-Din Ismail Shah)', '阿拉丁·巴赫曼沙（哈桑·甘古）' if A1 else '伊斯梅尔·穆赫（纳西尔丁·伊斯梅尔沙）', 'enwiki;chi3_deccan;eb1911_deccan'),
        (KHA, 'Farooqui dynasty', 'Q5436526', 'Malik Raja Faruqi', '马利克·拉贾·法鲁基', 'enwiki;chi3_deccan;eb1911_burhanpur'),
        (BER, 'Berar Sultanate', 'Q818666', 'Fathullah Imad-ul-Mulk', '法图拉·伊马德·穆尔克', 'enwiki;chi3_deccan;eb1911_berar'),
        (AHM, 'Ahmadnagar Sultanate', 'Q400998', 'Ahmad Nizam Shah I', '艾哈迈德·尼扎姆沙一世', 'enwiki;chi3_deccan;eb1911_ahmednagar'),
        (BIJ, 'Bijapur Sultanate', 'Q83821', 'Yusuf Adil Shah', '优素福·阿迪尔沙', 'enwiki;chi3_deccan;eb1911_bijapur'),
        (BID, 'Bidar Sultanate', 'Q669317', 'Amir Barid I' if A3 else 'Ali Barid Shah I', '阿米尔·巴里德一世' if A3 else '阿里·巴里德沙一世', 'enwiki;chi3_deccan'),
        (GOL, 'Golconda Sultanate', 'Q1148042', 'Sultan Quli Qutb-ul-Mulk', '苏丹·库里·库特卜·穆尔克', 'enwiki;chi3_deccan;eb1911_golconda'),
        (GAJ, 'Gajapati Empire', 'Q79655', 'Kapilendra Deva', '迦毗楞陀罗提婆', 'enwiki;chi3_south;eb1911_orissa')]:
    d.set_polity(pid, enwiki=wiki, wikidata=qid, present_day_codes='IND', founder_en=f_en, founder_zh=f_zh, source=src)
for pid, ty, en, zh, s, e, nen, nzh in [
        (MAD, 'alternative', "Ma'bar Sultanate", '马巴尔苏丹国', '', '', "The name in the Muslim chronicles (Ma'bar, the Coromandel coast)", '穆斯林编年史中之称（马巴尔，即科罗曼德尔海岸）'),
        (VIJ, 'alternative', 'Karnata Empire', '卡纳塔帝国', '', '', 'Karnata Rajya, the name in contemporary inscriptions and literature', '卡纳塔王国，同时代铭文与文学之称'),
        (VIJ, 'alternative', 'Kingdom of Narsinga', '纳辛加王国', 1485, 1646, 'The Portuguese name, from Saluva Narasimha', '葡萄牙人之称，源于萨卢瓦·那罗僧诃'),
        (BAH, 'alternative', 'Bahmani Kingdom', '巴赫曼尼王国', '', '', 'Also the kingdom of the Deccan in the Persian chronicles', '波斯编年史亦称德干王国'),
        (KHA, 'alternative', 'Faruqi dynasty', '法鲁基王朝', '', '', 'The dynasty of the Khandesh sultans (Farooqui, Faruqi)', '坎德什苏丹之王朝（法鲁基）'),
        (BIJ, 'alternative', 'Adil Shahi dynasty', '阿迪尔沙王朝', '', '', 'The dynasty of the Bijapur sultans', '比贾布尔苏丹之王朝'),
        (AHM, 'alternative', 'Nizam Shahi dynasty', '尼扎姆沙王朝', '', '', 'The dynasty of the Ahmadnagar sultans', '艾哈迈德讷格尔苏丹之王朝'),
        (GOL, 'alternative', 'Qutb Shahi dynasty', '库特卜沙王朝', '', '', 'The dynasty of the Golconda sultans', '戈尔康达苏丹之王朝'),
        (BER, 'alternative', 'Imad Shahi dynasty', '伊马德沙王朝', '', '', 'The dynasty of the Berar sultans', '贝拉尔苏丹之王朝'),
        (BID, 'alternative', 'Barid Shahi dynasty', '巴里德沙王朝', '', '', 'The dynasty of the Bidar sultans', '比德尔苏丹之王朝'),
        (GAJ, 'alternative', 'Suryavamsa Gajapatis', '苏利耶旺沙象王', '', 1541, 'The Suryavamsi kings of Odisha from Kapilendra', '自迦毗楞陀罗起奥里萨之苏利耶旺沙诸王')]:
    d.add_name(pid, ty, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

if A2:  # the historiographic name of the Sangama house follows the span start (no edit_ops call for names: edited in place and logged)
    for r_ in d.t['polity_names']:
        if r_['polity_id'] == VIJ and r_['name_en'] == 'Sangama dynasty' and r_['start'] == '1336':
            r_['start'] = str(VIJ_S); d._touch('polity_names')
            d._note('set_name', VIJ, 'Sangama dynasty: start 1336 -> 1346 (S164 D2 a)', W)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='', ep='exact', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
# Madurai Sultanate
sspan(MAD, 1335, 1378, 'enwiki;chi3_south',
      "the sultanate of Ma'bar at Madurai, counted from 1335, when Jalal al-Din Ahsan Shah, the Delhi governor of Ma'bar, declared his independence and struck coins in his own name while Muhammad bin Tughluq's army was stricken by plague (Firishta dates the revolt to 1340; the coins fix 1335), through the Damghani sultans, the defeat and killing of the Hoysala Vira Ballala III at Kannanur (1343), the years 1345–1356 without coinage (not stored as a gap: no other power is known to have held Madurai, and the next sultans continued the state), and the revival under Adil Shah, Mubarak Shah and Sikandar Shah, to the Vijayanagara conquest: Kumara Kampana took Madurai and restored Srirangam (1370–1371), and Sikandar Shah, the last sultan, was killed in battle in 1378, when Vijayanagara formally annexed the land (CHI III: destroyed in 1377). "
      + TIER('A', 'the coins of Jalal al-Din Ahsan Shah (from 1335) and Ibn Battuta, who visited the court of Ghiyas al-Din Damghani (1344).', '贾拉勒丁·阿赫桑沙之钱币（1335年起）及曾访吉亚斯丁·达姆加尼宫廷之伊本·白图泰（1344年）。')[0],
      '马杜赖之马巴尔苏丹国，自1335年起计，时德里派驻马巴尔之总督贾拉勒丁·阿赫桑沙乘穆罕默德·本·图格鲁克之军遭疫，宣布独立并以己名铸币（菲里什塔系其叛于1340年；钱币定为1335年），经达姆加尼诸苏丹，于卡纳努尔击败并杀曷萨拉王维拉·巴拉拉三世（1343年），1345—1356年无钱币之年（不作中断：未知他国曾据马杜赖，其后诸苏丹延续此国），及阿迪尔沙、穆巴拉克沙与西坎达尔沙之复兴，至毗奢耶那伽罗征服——鸠摩罗·甘帕那取马杜赖并修复斯里兰甘（1370—1371年），末代苏丹西坎达尔沙于1378年战死，毗奢耶那伽罗正式兼并其地（《剑桥印度史》第三卷：1377年灭亡）——止。'
      + TIER('A', '', '贾拉勒丁·阿赫桑沙之钱币（1335年起）及曾访吉亚斯丁·达姆加尼宫廷之伊本·白图泰（1344年）。')[1], ep='exact')
# Vijayanagara Empire
VIT = TIER('A', 'the Kannada and Sanskrit inscriptions of the Sangama brothers (Harihara at Gooty, 1339; the Sringeri grant of 1346) and the accounts of Nicolò de\' Conti, Abdur Razzaq, Domingo Paes and Fernão Nunes.', '桑伽马兄弟之卡纳达语与梵语铭文（诃里诃罗于古蒂，1339年；1346年斯林格里施地文书）及尼科洛·德·孔蒂、阿卜杜·拉扎克、多明戈·派斯与费尔南·努内斯之记述。')
VI1 = ('through the Sangama kings, Bukka I\'s conquest of the Madurai Sultanate (1370–1378) and the wars with the Bahmanis over the Raichur doab, Deva Raya II, the usurpations of the Saluva (1485) and Tuluva (1505) generals from inside the state (R2 v1.11: phases), Krishnadevaraya\'s victories at Raichur (1520) and in Kalinga, the regency of Aliya Rama Raya, the defeat at Talikota and the sack of the city (1565), Tirumala\'s Aravidu line at Penukonda (title 1570) and Chandragiri, and the civil war after Venkata II (1614–1617), to the loss of Vellore and Chandragiri to Bijapur and Golconda, when Sriranga III fled (1646); he lived on as a fugitive to 1678. EB 1911 ends the kingdom at 1565; the Aravidu kings ruled the same state (title rule v1.10). ',
       '经桑伽马诸王，布卡一世征服马杜赖苏丹国（1370—1378年）及与巴赫曼尼争赖丘尔河间地之战，提婆罗阇二世，萨卢瓦（1485年）与图卢瓦（1505年）将领自国内篡位（R2 v1.11：属阶段），克里希纳提婆罗阇于赖丘尔（1520年）与羯陵伽之胜，阿利耶·罗摩罗阇摄政，塔利科塔之败与都城被掠（1565年），提卢摩罗之阿拉维杜世系于佩努孔达（1570年称王）与钱德拉吉里，及文卡塔二世后之内战（1614—1617年），至韦洛尔与钱德拉吉里失于比贾布尔与戈尔康达、室利朗伽三世出逃（1646年）止；其以流亡者身份存至1678年。《大英百科全书》1911年版以1565年为王国之终；阿拉维杜诸王统治同一国家（称号规则v1.10）。')
if A2:
    sspan(VIJ, 1346, 1646, 'enwiki;chi3_south;eb1911_vijayanagar',
          'the empire of the Sangama brothers Harihara and Bukka, Hoysala officers who held the northern Hoysala lands from Anegondi and Gooty and fortified Barkur, counted from 1346 (S164 D2 a; R1 a), when, after Vira Ballala III had been killed by the Madurai Sultanate (1343) and his son Virupaksha Ballala had fallen (c. 1346), the Sringeri grant celebrated Harihara as lord of the whole land between the eastern and western seas with his capital at Vidyanagara; ' + VI1[0] + 'Nominal start: 1336 (the traditional foundation, 18 April 1336, from later inscriptions). ' + VIT[0],
          '桑伽马兄弟诃里诃罗与布卡之帝国——二人为曷萨拉官员，自阿内贡迪与古蒂掌曷萨拉北境并筑巴尔库尔堡——自1346年起计（S164 D2 a；R1 a），时维拉·巴拉拉三世为马杜赖苏丹国所杀（1343年），其子毗卢波乞叉·巴拉拉亦殁（约1346年），斯林格里施地文书颂诃里诃罗为东西两海之间全境之主，都毗底耶那伽罗；' + VI1[1] + '名义起始：1336年（传统建国年，1336年4月18日，出自后世铭文）。' + VIT[1], sp='circa')
else:
    sspan(VIJ, 1336, 1646, 'enwiki;chi3_south;eb1911_vijayanagar',
          'the empire of the Sangama brothers Harihara and Bukka, counted from the traditional foundation on 18 April 1336 (S164 D2 b; the date comes from later inscriptions, and the brothers held the northern Hoysala lands while Ballala III lived, to 1343), ' + VI1[0] + VIT[0],
          '桑伽马兄弟诃里诃罗与布卡之帝国，自1336年4月18日传统建国起计（S164 D2 b；此日期出自后世铭文，兄弟二人于巴拉拉三世在世时（至1343年）掌曷萨拉北境），' + VI1[1] + VIT[1])
# Bahmani Sultanate
BAT = TIER('A', 'the Bahmani coins struck at Hasanabad (Gulbarga) and the contemporary history of Isami (Futuh al-Salatin, 1350).', '于哈桑纳巴德（古尔伯加）所铸之巴赫曼尼钱币及伊萨米之同时代史书（《诸苏丹之征服》，1350年）。')
BA1 = ('through the capital at Gulbarga, the wars with Kapaya Nayaka, who ceded Golconda and the turquoise throne (1365), and with Vijayanagara over the Raichur doab, Taghalchin\'s coup (1397), Firuz Shah, Ahmad Shah\'s conquest of Warangal (1424) and move to Bidar (1429), the regency and conquests of Mahmud Gawan, who carried the frontier to the Bay of Bengal (1472) and Goa, his execution (1481), the independence of the provinces of Ahmadnagar, Bijapur and Berar (1490) and of Golconda, and the Barid regency at Bidar (Qasim Barid from 1492, Amir Barid from 1504), with Mahmud Shah and four puppet kings, ',
       '经都古尔伯加，与卡帕亚·纳亚卡之战——其割戈尔康达并献绿松石宝座（1365年）——及与毗奢耶那伽罗争赖丘尔河间地之战，塔加尔钦之政变（1397年），菲鲁兹沙，艾哈迈德沙征服瓦朗加尔（1424年）并迁都比德尔（1429年），马哈茂德·加万摄政与征伐——其拓疆至孟加拉湾（1472年）与果阿——及其被处死（1481年），艾哈迈德讷格尔、比贾布尔与贝拉尔诸省独立（1490年）及戈尔康达独立，并比德尔之巴里德摄政（1492年起卡西姆·巴里德，1504年起阿米尔·巴里德），历马哈茂德沙及四名傀儡君主，')
BAE = (('to the flight of the last king, Kalimullah, from Bidar to Bijapur and Ahmadnagar (1527), after which Amir Barid ruled Bidar as an independent prince (S164 D3 a; CHI III: "free to assert openly that independence which he had long enjoyed in fact"). ',
        '至末代君主卡利姆乌拉自比德尔出奔比贾布尔与艾哈迈德讷格尔（1527年）止，此后阿米尔·巴里德以独立君主身份统治比德尔（S164 D3 a；《剑桥印度史》第三卷：“得以公开宣示其久已实际享有之独立”）。') if A3 else
       ('to 1542, when Ali Barid, son of Amir Barid, took the royal title of Shah at Bidar (S164 D3 b; title rule v1.10: the years of Amir Barid after Kalimullah\'s flight in 1527 are counted to the Bahmani state, which had no king in Bidar after the flight). Nominal end: 1527 (Kalimullah\'s flight). ',
        '至1542年阿米尔·巴里德之子阿里·巴里德于比德尔称沙止（S164 D3 b；称号规则v1.10：1527年卡利姆乌拉出奔后阿米尔·巴里德之年计入巴赫曼尼国家，出奔后比德尔已无君主）。名义终止：1527年（卡利姆乌拉出奔）。'))
if A1:
    sspan(BAH, 1347, BAH_E, 'enwiki;chi3_deccan;eb1911_deccan;eb1911_gulbarga',
          'the sultanate of the Deccan founded by the rebel amirs against Muhammad bin Tughluq, counted from 3 August 1347, when Hasan Gangu (Zafar Khan), after routing the imperial army besieging Daulatabad, was crowned as Ala al-Din Bahman Shah (S164 D1 a; EB 1911: independence established in 1347), ' + BA1[0] + BAE[0] + 'Nominal start: 1345 (the rebel amirs proclaimed Ismail Mukh sultan at Daulatabad; he resigned the throne to Hasan Gangu in 1347). ' + BAT[0],
          '德干诸将反穆罕默德·本·图格鲁克所建之德干苏丹国，自1347年8月3日起计，时哈桑·甘古（扎法尔汗）击溃围攻道拉塔巴德之帝国军后加冕为阿拉丁·巴赫曼沙（S164 D1 a；《大英百科全书》1911年版：1347年确立独立），' + BA1[1] + BAE[1] + '名义起始：1345年（叛将于道拉塔巴德拥立伊斯梅尔·穆赫为苏丹；1347年其让位于哈桑·甘古）。' + BAT[1], sp='exact')
else:
    sspan(BAH, 1345, BAH_E, 'enwiki;chi3_deccan;eb1911_deccan;eb1911_gulbarga',
          'the sultanate of the Deccan founded by the rebel amirs against Muhammad bin Tughluq, counted from 1345, when they proclaimed Ismail Mukh sultan (Nasir al-Din Ismail Shah) at Daulatabad (S164 D1 b), through his resignation of the throne to Hasan Gangu, crowned as Ala al-Din Bahman Shah on 3 August 1347 after he routed the imperial army besieging Daulatabad, ' + BA1[0] + BAE[0] + BAT[0],
          '德干诸将反穆罕默德·本·图格鲁克所建之德干苏丹国，自1345年起计，时诸将于道拉塔巴德拥立伊斯梅尔·穆赫为苏丹（纳西尔丁·伊斯梅尔沙）（S164 D1 b），经其让位于哈桑·甘古——后者击溃围攻道拉塔巴德之帝国军，1347年8月3日加冕为阿拉丁·巴赫曼沙——' + BA1[1] + BAE[1] + BAT[1], sp='circa')
# Khandesh Sultanate
KHT = TIER('A', 'the coins of Nasir Khan and the Gujarat and Bahmani chronicles (Firishta, from the late 14th century).', '纳西尔汗之钱币及古吉拉特与巴赫曼尼编年史（菲里什塔，14世纪末起）。')
KH1 = ('the sultanate of the Faruqi dynasty in the Tapti valley, counted from 1382, when Malik Raja, who had held Thalner and Karanda as a fief of Firuz Shah Tughluq since 1370, began to rule as an independent prince (CHI III: Khandesh founded in 1382), through Nasir Khan\'s capture of Asirgarh and foundation of Burhanpur (1399/1400), the wars and fealty to Gujarat (tribute: V2), Mahmud Begada\'s installation of Adil Khan III of the house (1509: investiture), the help to Baz Bahadur of Malwa against Akbar (1561–1562) and Akbar\'s punitive expedition, after which Raja Ali Khan paid the tribute he had withheld (1577), ',
       '达布蒂河谷之法鲁基王朝苏丹国，自1382年起计，时自1370年起以菲鲁兹沙·图格鲁克封地据塔尔纳与卡兰达之马利克·拉贾开始以独立君主身份统治（《剑桥印度史》第三卷：坎德什建于1382年），经纳西尔汗取阿西尔格尔并建布尔汉布尔（1399/1400年），与古吉拉特之战及效忠（纳贡：V2），马哈茂德·贝加达立本家之阿迪尔汗三世（1509年：属授封），援助马尔瓦之巴兹·巴哈杜尔抗阿克巴（1561—1562年）及阿克巴之讨伐——此后拉贾·阿里汗补缴所欠贡赋（1577年），')
if A5:
    sspan(KHA, 1382, 1601, 'enwiki;chi3_deccan;eb1911_burhanpur',  # full end first; the gap cuts it at 1591 (S158 lesson)
          KH1[0] + 'to 1591, when Raja Ali Khan accepted Akbar\'s suzerainty at Faizi\'s embassy and was given a Mughal mansab of 5000 (S164 D5 a; R2 a: a dependency gap; he married a daughter to Prince Salim and died at Sonpet, 5 February 1597, fighting on the Mughal side against Ahmadnagar). ' + KHT[0],
          KH1[1] + '至1591年拉贾·阿里汗于法伊兹出使时接受阿克巴之宗主权并受莫卧儿五千级曼萨布止（S164 D5 a；R2 a：依附中断；其以女嫁萨利姆王子，并于1597年2月5日在松佩特为莫卧儿一方与艾哈迈德讷格尔作战而死）。' + KHT[1], ep='exact')
    d.add_gap(KHA, last_year=1591, resume_year=1597, source='enwiki;chi3_deccan', reason_en='dependency gap: Raja Ali Khan a Mughal mansabdar (R2 a; S164 D5 a)')
    d.set_span(KHA, 2, start=1597, end=1601, start_precision='', end_precision='exact', certainty='disputed', source='enwiki;chi3_deccan;eb1911_burhanpur',
               note_en='After a dependency gap (1591–1597: Raja Ali Khan held Khandesh as a Mughal mansabdar), his son Qadir Khan took the title Bahadur Shah, refused to serve in person or to meet Prince Daniyal (1599), and held Asirgarh against Akbar, who occupied Burhanpur (April 1599): the house again made war on its own account (R2 a), until Bahadur Shah surrendered (10 December 1600) and Asirgarh fell (17 January 1601); Khandesh became a Mughal subah.',
               note_zh='经依附中断（1591—1597年：拉贾·阿里汗以莫卧儿曼萨布达尔身份据坎德什）后，其子卡迪尔汗称巴哈杜尔沙，拒亲身服役亦拒见达尼亚尔王子（1599年），据阿西尔格尔抗阿克巴——后者占布尔汉布尔（1599年4月）：本家再度自主作战（R2 a）——至巴哈杜尔沙投降（1600年12月10日）、阿西尔格尔陷落（1601年1月17日）止；坎德什成为莫卧儿之一省。')
else:
    sspan(KHA, 1382, 1601, 'enwiki;chi3_deccan;eb1911_burhanpur',
          KH1[0] + 'Raja Ali Khan\'s acceptance of Akbar\'s suzerainty and a mansab (1591), which did not end the sultanate (S164 D5 b: tribute and alliance; his son Bahadur Shah refused service), to Akbar\'s conquest: Burhanpur was occupied (1599), Bahadur Shah surrendered (10 December 1600) and Asirgarh fell (17 January 1601). ' + KHT[0],
          KH1[1] + '拉贾·阿里汗接受阿克巴宗主权与曼萨布（1591年）——不终结苏丹国（S164 D5 b：属纳贡与同盟；其子巴哈杜尔沙拒绝服役）——至阿克巴征服：布尔汉布尔被占（1599年），巴哈杜尔沙投降（1600年12月10日），阿西尔格尔陷落（1601年1月17日）止。' + KHT[1])
# Berar Sultanate
sspan(BER, 1490, 1574, 'enwiki;chi3_deccan;eb1911_berar',
      'the sultanate of the Imad Shahi dynasty, counted from 1490, when Fathullah Imad-ul-Mulk, the Bahmani governor of Gawil, proclaimed his independence with the governors of Ahmadnagar and Bijapur (CHI III) and annexed Mahur, through the capital at Ellichpur and the forts of Gawilgarh and Narnala, Aladdin Imad Shah\'s alliance with Gujarat against Ahmadnagar and the joining of Darya Imad Shah with Bijapur, to the usurpation of the regent Tufal Khan, who deposed Burhan Imad Shah (1568; EB 1911: 1561), and the invasion of Murtaza Nizam Shah of Ahmadnagar, who took Narnala and Tufal Khan (April 1574, CHI III; EB 1911: 1572) and annexed Berar. '
      + TIER('A', 'the Bahmani and Deccan chronicles (Firishta) and the Imad Shahi buildings and inscriptions at Ellichpur and Gawilgarh.', '巴赫曼尼与德干编年史（菲里什塔）及埃利奇普尔与加维尔加尔之伊马德沙建筑与铭文。')[0],
      '伊马德沙王朝之苏丹国，自1490年起计，时巴赫曼尼加维尔总督法图拉·伊马德·穆尔克与艾哈迈德讷格尔及比贾布尔总督一同宣布独立（《剑桥印度史》第三卷），并兼并马胡尔，经都埃利奇普尔与加维尔加尔、纳尔纳拉二堡，阿拉丁·伊马德沙联古吉拉特抗艾哈迈德讷格尔，达里亚·伊马德沙附比贾布尔，至摄政图法尔汗篡位、废布尔汉·伊马德沙（1568年；《大英百科全书》1911年版作1561年），艾哈迈德讷格尔之穆尔塔扎·尼扎姆沙入侵，取纳尔纳拉、擒图法尔汗（1574年4月，《剑桥印度史》第三卷；《大英百科全书》1911年版作1572年）并兼并贝拉尔止。'
      + TIER('A', '', '巴赫曼尼与德干编年史（菲里什塔）及埃利奇普尔与加维尔加尔之伊马德沙建筑与铭文。')[1])
# Ahmadnagar Sultanate
sspan(AHM, 1490, 1636, 'enwiki;chi3_deccan;eb1911_ahmednagar',
      'the sultanate of the Nizam Shahi dynasty, counted from 28 May 1490, when Malik Ahmad, governor of Junnar, defeated the Bahmani army and declared his independence (CHI III: with the governors of Bijapur and Berar, "independent sovereigns" from that date), through the new capital at Ahmadnagar (1494), the conquest of Daulatabad (1499), Burhan I\'s Shia court, Hussain I\'s part in the victory of Talikota (1565), Murtaza I\'s annexation of Berar (1574) and repulse of the Mughals (1586), the succession struggles and Chand Bibi\'s defence of Ahmadnagar, the Mughal capture of the capital and of Bahadur Nizam Shah (1600), after which Malik Ambar and the Nizam Shahi officers proclaimed Murtaza II at Paranda in the same year (the same house: no gap), Malik Ambar\'s regency from Junnar and Khadki and his victory at Bhatvadi (1624), and the surrender of Daulatabad by Fath Khan with Hussain III (1633), after which Shahji, with Bijapur\'s support, set up the infant Murtaza III of the house (investiture), to Shahji\'s surrender to Aurangzeb and the partition of the sultanate between the Mughals and Bijapur (1636; EB 1911: overthrown by Shah Jahan in 1636). '
      + TIER('A', 'the Nizam Shahi chronicles (the Burhan-i Ma\'athir, the Tarif-i Husain Shahi of c. 1565) and the Portuguese records.', '尼扎姆沙王朝之编年史（《布尔汉功业记》、约1565年之《侯赛因沙颂》）及葡萄牙记载。')[0],
      '尼扎姆沙王朝之苏丹国，自1490年5月28日起计，时琼纳尔总督马利克·艾哈迈德击败巴赫曼尼军并宣布独立（《剑桥印度史》第三卷：与比贾布尔及贝拉尔总督自是年起为“独立君主”），经新都艾哈迈德讷格尔（1494年），取道拉塔巴德（1499年），布尔汉一世之什叶派宫廷，侯赛因一世参与塔利科塔之胜（1565年），穆尔塔扎一世兼并贝拉尔（1574年）并击退莫卧儿（1586年），继承之争与昌德·比比守艾哈迈德讷格尔，莫卧儿攻陷都城并擒巴哈杜尔·尼扎姆沙（1600年）——同年马利克·安巴尔与尼扎姆沙诸官于帕兰达拥立穆尔塔扎二世（同一王室：不设中断）——马利克·安巴尔自琼纳尔与卡德基摄政及其于巴特瓦迪之胜（1624年），法特汗以侯赛因三世献道拉塔巴德（1633年）——此后沙赫吉得比贾布尔支持立本家幼主穆尔塔扎三世（属授封）——至沙赫吉降奥朗则布、苏丹国为莫卧儿与比贾布尔所分（1636年；《大英百科全书》1911年版：1636年为沙贾汗所灭）止。'
      + TIER('A', '', '尼扎姆沙王朝之编年史（《布尔汉功业记》、约1565年之《侯赛因沙颂》）及葡萄牙记载。')[1], sp='exact')
# Bijapur Sultanate
sspan(BIJ, 1490, 1686, 'enwiki;chi3_deccan;eb1911_bijapur',
      'the sultanate of the Adil Shahi dynasty, counted from 1490, when Yusuf Adil Khan, governor of Bijapur, made himself an independent sultan with the governors of Ahmadnagar and Berar (CHI III; EB 1911: 1489), through the Shia proclamation (1503), the loss of Goa to the Portuguese (1510), the defeat at Raichur (1520), the victory of Talikota (1565) and the conquests of the Raichur doab and the Karnatak, Ibrahim II\'s court and the conquest of Bidar (1619), the Deed of Submission to Shah Jahan (1636: tribute and the khutba, not a failure under R2 a), the southern conquests to Tanjore, the revolt of Shivaji and the murder of Afzal Khan (1659), to Aurangzeb\'s siege and capture of Bijapur (12 September 1686). '
      + TIER('A', 'the Adil Shahi chronicles (Firishta wrote at the court of Ibrahim II) and the Portuguese records of Goa (from 1510).', '阿迪尔沙王朝之编年史（菲里什塔著书于易卜拉欣二世宫廷）及葡萄牙果阿记载（1510年起）。')[0],
      '阿迪尔沙王朝之苏丹国，自1490年起计，时比贾布尔总督优素福·阿迪尔汗与艾哈迈德讷格尔及贝拉尔总督一同自立为独立苏丹（《剑桥印度史》第三卷；《大英百科全书》1911年版作1489年），经宣布什叶派（1503年），果阿失于葡萄牙（1510年），赖丘尔之败（1520年），塔利科塔之胜（1565年）及征服赖丘尔河间地与卡纳塔克，易卜拉欣二世之宫廷与征服比德尔（1619年），向沙贾汗递交臣服书（1636年：纳贡并以皇帝之名诵呼图白，依R2 a不构成丧失资格），南征至坦贾武尔，希瓦吉起事与阿夫扎尔汗被杀（1659年），至奥朗则布围攻并攻取比贾布尔（1686年9月12日）止。'
      + TIER('A', '', '阿迪尔沙王朝之编年史（菲里什塔著书于易卜拉欣二世宫廷）及葡萄牙果阿记载（1510年起）。')[1])
# Bidar Sultanate
BDT = TIER('A', 'the Deccan chronicles (Firishta) and the Barid Shahi tombs and inscriptions at Bidar.', '德干编年史（菲里什塔）及比德尔之巴里德沙陵墓与铭文。')
BD1 = ('Ali Barid Shah\'s part in the alliance of Talikota (1565), the succession of Ibrahim, Qasim II, Ali II, Amir II and Mirza Ali, and the war with the Mughals under Malik Ambar (1616), to the conquest of Bidar by Ibrahim Adil Shah II of Bijapur (1619; EB 1911: 1609), when Amir Barid III and his sons were taken to Bijapur. ',
       '阿里·巴里德沙参与塔利科塔同盟（1565年），易卜拉欣、卡西姆二世、阿里二世、阿米尔二世与米尔扎·阿里之相继，及随马利克·安巴尔与莫卧儿之战（1616年），至比贾布尔之易卜拉欣·阿迪尔沙二世征服比德尔（1619年；《大英百科全书》1911年版作1609年）、阿米尔·巴里德三世父子被押往比贾布尔止。')
if A3:
    sspan(BID, 1527, 1619, 'enwiki;chi3_deccan;eb1911_deccan',
          'the sultanate of the Barid Shahi dynasty at Bidar, counted from 1527, when the flight of the last Bahmani king, Kalimullah, left Amir Barid, the regent, ruling Bidar as an independent prince without a royal title (S164 D3 a; the Barid regency of 1492–1527 belongs to the Bahmani state, the title rule v1.10 not applying once the old house had gone), through Ali Barid\'s assumption of the title Shah (1542), ' + BD1[0] + 'Nominal start: 1492 (Qasim Barid took control of the Bahmani government). ' + BDT[0],
          '比德尔巴里德沙王朝之苏丹国，自1527年起计，时末代巴赫曼尼君主卡利姆乌拉出奔，摄政阿米尔·巴里德遂以无王号之独立君主身份统治比德尔（S164 D3 a；1492—1527年之巴里德摄政属巴赫曼尼国家，旧王室既去，称号规则v1.10不适用），经阿里·巴里德称沙（1542年），' + BD1[1] + '名义起始：1492年（卡西姆·巴里德掌控巴赫曼尼政府）。' + BDT[1], sp='exact')
else:
    sspan(BID, 1542, 1619, 'enwiki;chi3_deccan;eb1911_deccan',
          'the sultanate of the Barid Shahi dynasty at Bidar, counted from 1542, when Ali Barid, son of the regent Amir Barid, took the royal title of Shah (S164 D3 b; title rule v1.10), through ' + BD1[0] + 'Nominal start: 1492 (Qasim Barid took control of the Bahmani government; Amir Barid ruled Bidar without a king from 1527). ' + BDT[0],
          '比德尔巴里德沙王朝之苏丹国，自1542年起计，时摄政阿米尔·巴里德之子阿里·巴里德称沙（S164 D3 b；称号规则v1.10），经' + BD1[1] + '名义起始：1492年（卡西姆·巴里德掌控巴赫曼尼政府；1527年起阿米尔·巴里德无君而治比德尔）。' + BDT[1])
# Golconda Sultanate
GOT = TIER('A', 'the Qutb Shahi chronicles (the Tarikh-i Muhammad Qutb Shah) and the Telugu and Persian farmans and the European factory records of Masulipatam (from the early 17th century).', '库特卜沙王朝之编年史（《穆罕默德·库特卜沙史》）、泰卢固语与波斯语敕令及默苏利珀德姆欧洲商馆记录（17世纪初起）。')
GO1 = ('through Quli\'s wars in Telingana and against the Gajapatis and Vijayanagara, his murder by Jamshid (1543), Ibrahim\'s accession (1550) and the victory of Talikota (1565), the foundation of Hyderabad (1591), the diamond trade of Masulipatam, the Deed of Submission to Shah Jahan (1636: tribute, not a failure under R2 a) and the regency of Madanna and Akkanna, to Aurangzeb\'s siege of Golconda, which fell by treachery on 22 September 1687 (EB 1911: subdued in 1687), when Abul Hasan was imprisoned at Daulatabad. ',
       '经库里征战泰伦加纳并抗象王与毗奢耶那伽罗，其为贾姆希德所弑（1543年），易卜拉欣即位（1550年）与塔利科塔之胜（1565年），建海得拉巴（1591年），默苏利珀德姆之钻石贸易，向沙贾汗递交臣服书（1636年：纳贡，依R2 a不构成丧失资格）及马丹纳与阿卡纳执政，至奥朗则布围攻戈尔康达、该城于1687年9月22日因内应陷落（《大英百科全书》1911年版：1687年被征服）、阿布·哈桑被囚于道拉塔巴德止。')
if A4:
    sspan(GOL, 1518, 1687, 'enwiki;chi3_deccan;eb1911_golconda',
          'the sultanate of the Qutb Shahi dynasty, counted from 7 December 1518, the death of Mahmud Shah Bahmani, after which Sultan Quli Qutb-ul-Mulk, governor of Telingana, ruled Golconda on his own (S164 D4 a; he never took a royal title), ' + GO1[0] + 'Nominal start: 1512 (CHI III and EB 1911: Quli assumed independence in Telingana). ' + GOT[0],
          '库特卜沙王朝之苏丹国，自1518年12月7日马哈茂德沙·巴赫曼尼卒起计，此后泰伦加纳总督苏丹·库里·库特卜·穆尔克自主统治戈尔康达（S164 D4 a；其从未称王），' + GO1[1] + '名义起始：1512年（《剑桥印度史》第三卷与《大英百科全书》1911年版：库里于泰伦加纳自立）。' + GOT[1], sp='exact')
else:
    sspan(GOL, 1512, 1687, 'enwiki;chi3_deccan;eb1911_golconda',
          'the sultanate of the Qutb Shahi dynasty, counted from 1512, when Sultan Quli Qutb-ul-Mulk, governor of Telingana, assumed independence (S164 D4 b; CHI III and EB 1911; enwiki dates the sultanate from 1518), ' + GO1[0] + GOT[0],
          '库特卜沙王朝之苏丹国，自1512年泰伦加纳总督苏丹·库里·库特卜·穆尔克自立起计（S164 D4 b；《剑桥印度史》第三卷与《大英百科全书》1911年版；英文维基自1518年起计），' + GO1[1] + GOT[1])
# Gajapati Empire
GJT = TIER('A', 'the inscriptions of Kapilendra (the Lingaraja temple order, the Gopinathapur and Anantavaram records) and the Madala Panji, with the Bahmani and Vijayanagara chronicles.', '迦毗楞陀罗之铭文（林伽罗阇神庙敕令、戈皮纳塔布尔与阿南塔瓦拉姆诸铭文）与《马达拉潘吉》，及巴赫曼尼与毗奢耶那伽罗编年史。')
GJ1 = ('the Suryavamsa empire of Odisha, counted from 29 June 1435, when Kapilendra, a minister of the Eastern Ganga Bhanudeva IV, was crowned at Bhubaneswar while the king was at war in the south (Madala Panji; CHI III: accession 1435; the Eastern Ganga span ends in 1435, S159), through his conquests from the lower Ganges to the Kaveri, the conquest of Rajahmundry and Kondavidu (1448–1454), the civil war of Hamvira and Purushottama (1467–1472), Purushottama\'s recovery of the Godavari–Krishna doab, Prataparudra\'s wars with Krishnadevaraya, who took Udayagiri, Kondavidu and Kalinga (1513–1519), ',
       '奥里萨之苏利耶旺沙帝国，自1435年6月29日起计，时东恒伽王婆奴提婆四世之大臣迦毗楞陀罗趁王南征于布巴内斯瓦尔加冕（《马达拉潘吉》；《剑桥印度史》第三卷：1435年即位；东恒伽时段止于1435年，S159），经其自恒河下游至高韦里河之征服，取拉贾蒙德里与孔达维杜（1448—1454年），哈姆维拉与补卢沙郁多摩之内战（1467—1472年），补卢沙郁多摩收复戈达瓦里—克里希纳河间地，钵罗多波楼陀罗与克里希纳提婆罗阇之战——后者取乌达亚吉里、孔达维杜与羯陵伽（1513—1519年）——')
if A6:
    sspan(GAJ, 1435, 1568, 'enwiki;chi3_south;eb1911_orissa',
          GJ1[0] + 'the murder of Prataparudra\'s sons by the minister Govinda Vidyadhara, whose Bhoi house took the throne at Cuttack (1541), and the seizure of the throne by Mukunda Deva (1560), both from inside the state (S164 D6 a; R2 v1.11: internal takeovers, phases), to the invasion of Sulaiman Karrani\'s Bengal army under Kalapahad, when Mukunda Deva was killed at Gohiritikiri (1568). EB 1911 dates the end of the old line to 1532–1534 and the Mughal province to 1578. ' + GJT[0],
          GJ1[1] + '大臣戈文达·维迪亚达拉弑钵罗多波楼陀罗诸子、其博伊家族于克塔克登位（1541年），穆昆达·提婆夺位（1560年）——二者皆出自国内（S164 D6 a；R2 v1.11：国内掌权，属阶段）——至苏莱曼·卡拉尼之孟加拉军在卡拉帕哈德率领下入侵、穆昆达·提婆战死于戈希里提基里（1568年）止。《大英百科全书》1911年版系旧王统之终于1532—1534年、莫卧儿行省于1578年。' + GJT[1], sp='exact')
else:
    sspan(GAJ, 1435, 1541, 'enwiki;chi3_south;eb1911_orissa',
          GJ1[0] + 'to the murder of Prataparudra\'s sons Kalua and Kakharua by the minister Govinda Vidyadhara, who took the throne at Cuttack (1541; S164 D6 b: the end of the Suryavamsa line, as in the legacy data; the Bhoi and Chalukya kings of 1541–1568 are not entered). ' + GJT[0],
          GJ1[1] + '至大臣戈文达·维迪亚达拉弑钵罗多波楼陀罗之子迦卢阿与迦佉卢阿、于克塔克登位（1541年；S164 D6 b：苏利耶旺沙王统之终，同旧数据；1541—1568年之博伊与遮娄其诸王不录）止。' + GJT[1], sp='exact')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B11 (S164): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
# Reddi Kingdom (Kondavidu)
RDT = TIER('A', 'the Sanskrit and Telugu grants of Prolaya Vema Reddi (from c. 1325) and the court poetry of Errana, written for him.', '普罗拉亚·维马·雷迪之梵语与泰卢固语施地文书（约1325年起）及为其所作之埃拉纳宫廷诗。')
RED = ADD('RED', 'Reddi Kingdom', '雷迪王国', 'IND', 'enwiki;chi3_south', 'Reddi Kingdom', 'Q5102103', ('Prolaya Vema Reddi', '普罗拉亚·维马·雷迪'),
          [SP(1325, 1424, 'enwiki',
              'the kingdom of the Panta Reddi house in coastal Andhra, counted from c. 1325, when Prolaya Vema Reddi, a former Kakatiya warrior, established his own rule at Addanki after the Tughluq conquest of Warangal and helped drive the Delhi garrisons from the coast, through Anavota Reddi\'s move to the hill fort of Kondavidu, the wars with the Recherla Nayakas and their Bahmani allies and with Vijayanagara, Kumaragiri\'s conquest of the coast to Simhachalam, made the eastern province of Rajahmundry under Kataya Vema (1395), and Peda Komati Vema\'s seizure of the throne (1402), to Vijayanagara\'s conquest of Kondavidu under Deva Raya II (1424), after the defeat of Racha Vema. ' + ('The Rajahmundry branch is a separate polity from c. 1402 (S164 D7 a). ' if A7 else 'The Rajahmundry branch, subject to Vijayanagara from 1423 and conquered by the Gajapatis in 1448, is recorded (S164 D7 b). ') + RDT[0],
              '沿海安得拉潘塔·雷迪家族之王国，自约1325年起计，时前卡卡提亚武士普罗拉亚·维马·雷迪于图格鲁克征服瓦朗加尔后在阿丹基自立，并助逐德里驻军出沿海，经阿那沃塔·雷迪迁都孔达维杜山堡，与雷切尔拉纳亚卡及其巴赫曼尼盟友、与毗奢耶那伽罗之战，鸠摩罗吉里征服沿海至辛哈恰拉姆、设拉贾蒙德里东部辖区由卡塔亚·维马治理（1395年），及佩达·科马提·维马夺位（1402年），至提婆罗阇二世时毗奢耶那伽罗于拉查·维马败后征服孔达维杜（1424年）止。' + ('拉贾蒙德里支系自约1402年起另作一政权（S164 D7 a）。' if A7 else '拉贾蒙德里支系1423年起臣属毗奢耶那伽罗，1448年为象王所征服，作记录处理（S164 D7 b）。') + RDT[1], cert='disputed', sp='circa', ep='exact')],
          [P(1325, 1364, 'Prolaya Vema and Anavota', '普罗拉亚·维马与阿那沃塔', 'From Prolaya Vema Reddi\'s rule at Addanki (c. 1325): the expulsion of the Delhi garrisons, Errana\'s Telugu poetry and Anavota\'s capital at Kondavidu, until the accession of Anavema (1364).',
             '自普罗拉亚·维马·雷迪据阿丹基（约1325年）起：逐德里驻军，埃拉纳之泰卢固诗，阿那沃塔都孔达维杜，至阿那维马即位（1364年）止。'),
           P(1364, 1402, 'Anavema and Kumaragiri', '阿那维马与鸠摩罗吉里', 'From the accession of Anavema (1364): the wars with the Recherlas and Vijayanagara, Kumaragiri\'s conquest of the coast to Simhachalam and the eastern province of Rajahmundry (1395), until Peda Komati Vema seized the throne (1402).',
             '自阿那维马即位（1364年）起：与雷切尔拉及毗奢耶那伽罗之战，鸠摩罗吉里征服沿海至辛哈恰拉姆并设拉贾蒙德里东部辖区（1395年），至佩达·科马提·维马夺位（1402年）止。'),
           P(1402, 1424, 'Peda Komati Vema and Racha Vema', '佩达·科马提·维马与拉查·维马', 'From Peda Komati Vema\'s seizure of Kondavidu (1402): Srinatha at court, the alliance with the Bahmanis, the defeat at Pangal (1419) and Racha Vema\'s unpopular rule, until the Vijayanagara conquest (1424).',
             '自佩达·科马提·维马取孔达维杜（1402年）起：诗人室利那陀在宫廷，与巴赫曼尼结盟，潘加尔之败（1419年）及拉查·维马不得人心之治，至毗奢耶那伽罗征服（1424年）止。')],
          reason='added (S151 C101)')
RAJ = None
if A7:
    RAJ = ADD('RAJ', 'Rajahmundry Reddi kingdom', '拉贾蒙德里雷迪王国', 'IND', 'enwiki;eb1911_rajahmundry', 'Reddi Kingdom', '', ('Kataya Vema Reddi', '卡塔亚·维马·雷迪'),
              [SP(1402, 1448, 'enwiki;eb1911_rajahmundry',
                  'the eastern kingdom of the Reddis at Rajamahendravaram, counted from c. 1402, when Kataya Vema, brother-in-law of Kumaragiri, who had held the eastern province since 1395, refused the authority of Peda Komati Vema after his seizure of Kondavidu (S164 D7 a), through the wars with Kondavidu and with the Eruva chief Annadeva Choda, in which Kataya Vema was killed (1414), the regency of Allada Reddi for Kumaragiri, the alliance with Vijayanagara at Pangal (1419) and Virabhadra Reddi\'s rule under Vijayanagara overlordship (from 1423: alliance and tribute, V2), to Kapilendra Gajapati\'s conquest of Rajahmundry (1448). ' + TIER('A', 'the grants of Kataya Vema and Allada Reddi and the poetry of Srinatha, who served the Rajahmundry court.', '卡塔亚·维马与阿拉达·雷迪之施地文书及曾仕拉贾蒙德里宫廷之室利那陀之诗。')[0],
                  '雷迪家族于罗阇摩亨陀罗伐罗姆之东部王国，自约1402年起计，时自1395年起掌东部辖区之鸠摩罗吉里妻兄卡塔亚·维马于佩达·科马提·维马取孔达维杜后拒其号令（S164 D7 a），经与孔达维杜及埃鲁瓦首领安纳提婆·朱罗之战——卡塔亚·维马战死（1414年）——阿拉达·雷迪为鸠摩罗吉里摄政，潘加尔之役与毗奢耶那伽罗结盟（1419年），及毗罗跋陀罗·雷迪在毗奢耶那伽罗宗主下之治（1423年起：同盟与纳贡，V2），至迦毗楞陀罗象王征服拉贾蒙德里（1448年）止。' + TIER('A', '', '卡塔亚·维马与阿拉达·雷迪之施地文书及曾仕拉贾蒙德里宫廷之室利那陀之诗。')[1], cert='disputed', sp='circa', ep='circa')],
              [P(1402, 1423, 'Kataya Vema and Allada Reddi', '卡塔亚·维马与阿拉达·雷迪', 'From Kataya Vema\'s break with Kondavidu (c. 1402): the wars with Peda Komati Vema and Annadeva Choda, Kataya Vema\'s death (1414) and Allada Reddi\'s regency, until Virabhadra\'s accession (1423).',
                 '自卡塔亚·维马与孔达维杜决裂（约1402年）起：与佩达·科马提·维马及安纳提婆·朱罗之战，卡塔亚·维马之死（1414年）及阿拉达·雷迪摄政，至毗罗跋陀罗即位（1423年）止。'),
               P(1423, 1448, 'Virabhadra Reddi', '毗罗跋陀罗·雷迪', 'From Virabhadra Reddi\'s accession under Vijayanagara overlordship (1423): the wars with the Gajapatis and the Bahmanis, until Kapilendra\'s conquest of Rajahmundry (1448).',
                 '自毗罗跋陀罗·雷迪在毗奢耶那伽罗宗主下即位（1423年）起：与象王及巴赫曼尼之战，至迦毗楞陀罗征服拉贾蒙德里（1448年）止。')],
              reason='added (S164 D7 a; part of S151 C101)')
# Musunuri Nayakas
MST = TIER('A', 'the Vilasa grant of Prolaya Nayaka (1330) and Firishta\'s account of Kapaya ("Krishn Naig") and the Bahmanis.', '普罗拉亚·纳亚卡之维拉萨施地文书（1330年）及菲里什塔关于卡帕亚（“克里希纳·奈格”）与巴赫曼尼之记述。')
MS1 = ('through Kapaya Nayaka\'s capture of Warangal from the Tughluq governor Malik Maqbul (1336) with Hoysala help, his title "Sultan of the Andhra country", the help given to the Deccan rebels and the wars with the Bahmanis, to whom he ceded Golconda and the turquoise throne (1365: tribute, V2), to the battle of Bhimavaram, where the Recherla Nayakas, allied with the Bahmanis, killed him (1368). ',
       '经卡帕亚·纳亚卡借曷萨拉之助自图格鲁克总督马利克·马克布尔手中夺取瓦朗加尔（1336年），其“安得拉国苏丹”之号，援助德干叛将及与巴赫曼尼之战——向其割戈尔康达并献绿松石宝座（1365年：纳贡，V2）——至比马瓦拉姆之战，雷切尔拉纳亚卡联巴赫曼尼杀之（1368年）止。')
MUS = ADD('MUS', 'Musunuri Nayakas', '穆苏努里纳亚卡', 'IND', 'enwiki;chi3_deccan', 'Musunuri Nayakas', 'Q6943543', ('Prolaya Nayaka' if A8 else 'Kapaya Nayaka', '普罗拉亚·纳亚卡' if A8 else '卡帕亚·纳亚卡'),
          [SP(MUS_S, 1368, 'enwiki;chi3_deccan',
              ('the kingdom of the Musunuri chiefs, counted from c. 1330, when Prolaya Nayaka, ruling from Rekapalle in the Sabari valley, issued the Vilasa grant near Pithapuram as restorer of order after the Tughluq conquest (S164 D8 a), ' if A8 else
               'the kingdom of the Musunuri chiefs, counted from 1336, when Kapaya Nayaka, successor of his cousin Prolaya Nayaka (who had ruled from Rekapalle since c. 1330), took Warangal (S164 D8 b), ') + MS1[0] + ('' if A8 else 'Nominal start: 1330 (Prolaya Nayaka\'s Vilasa grant). ') + MST[0],
              ('穆苏努里首领之王国，自约1330年起计，时据萨巴里河谷雷卡帕莱之普罗拉亚·纳亚卡于皮塔普拉姆附近颁维拉萨施地文书，以图格鲁克征服后之秩序重建者自居（S164 D8 a），' if A8 else
               '穆苏努里首领之王国，自1336年起计，时继其堂兄普罗拉亚·纳亚卡（约1330年起据雷卡帕莱）之卡帕亚·纳亚卡取瓦朗加尔（S164 D8 b），') + MS1[1] + ('' if A8 else '名义起始：1330年（普罗拉亚·纳亚卡之维拉萨施地文书）。') + MST[1], cert='disputed', sp='circa', ep='exact')],
          [P(MUS_S, 1368, 'Prolaya and Kapaya Nayaka' if A8 else 'Kapaya Nayaka at Warangal', '普罗拉亚与卡帕亚·纳亚卡' if A8 else '卡帕亚·纳亚卡于瓦朗加尔',
             'The whole polity: ' + ('Prolaya Nayaka at Rekapalle (c. 1330) and ' if A8 else '') + 'Kapaya Nayaka at Warangal (1336), the Bahmani wars and the cession of Golconda (1365), until his death at Bhimavaram (1368).',
             '政权全期：' + ('普罗拉亚·纳亚卡据雷卡帕莱（约1330年）及' if A8 else '') + '卡帕亚·纳亚卡据瓦朗加尔（1336年），巴赫曼尼之战与割让戈尔康达（1365年），至其殁于比马瓦拉姆（1368年）止。')],
          reason='added (S151 C102)')
# Recherla Nayakas
RCT = TIER('A', 'Anapota Nayaka\'s Ainavolu inscription (1369) and the Sanskrit works of Singabhupala (Sarvajna Singama).', '阿那波塔·纳亚卡之艾纳沃卢铭文（1369年）及辛加布帕拉（萨尔瓦吉尼亚·辛加马）之梵文著作。')
REC = ADD('REC', 'Recherla Nayakas', '雷切尔拉纳亚卡', 'IND', 'enwiki;telangana360_recherla', 'Recherla Nayakas', 'Q24944828', ('Anapota Nayaka', '阿那波塔·纳亚卡'),
          [SP(1368, REC_E, 'enwiki;chi3_south;telangana360_recherla',
              'the kingdom of the Recherla chiefs of Rachakonda and Devarakonda in Telangana, counted from 1368, when Anapota and Mada Nayaka, allied with the Bahmanis, killed Kapaya Nayaka at Bhimavaram and took Warangal and the Telangana country (their family had held Amanagallu as chiefs; the screening start of 1368 kept), through the tribute to the Bahmanis under the terms of 1364 (V2), the wars with the Reddis of Kondavidu, the change of side to Vijayanagara and the victory at Pangal (1419), ' + ('to the Bahmani attacks of the 1420s, in which Ahmad Shah took Warangal (1424) and Rachakonda by 1435 (S164 D9 a; CHI III: Warangal annexed by 1435); the later Recherla chiefs of Devarakonda were small rulers and Gajapati tributaries (to c. 1475). ' if A9 else
              'the Bahmani capture of Warangal (1424) and Rachakonda (by 1435), and the Devarakonda line under Gajapati overlordship (from c. 1462), to the fall of Devarakonda to the Bahmanis (c. 1475; S164 D9 b). ') + RCT[0],
              '泰伦加纳拉查孔达与德瓦拉孔达雷切尔拉首领之王国，自1368年起计，时阿那波塔与马达·纳亚卡联巴赫曼尼于比马瓦拉姆杀卡帕亚·纳亚卡，取瓦朗加尔与泰伦加纳（其家族原为阿马纳加卢首领；沿用筛查之1368年起始），经依1364年条款向巴赫曼尼纳贡（V2），与孔达维杜雷迪之战，转附毗奢耶那伽罗与潘加尔之胜（1419年），' + ('至1420年代巴赫曼尼之攻势——艾哈迈德沙取瓦朗加尔（1424年），至1435年取拉查孔达——止（S164 D9 a；《剑桥印度史》第三卷：瓦朗加尔至1435年已被兼并）；其后德瓦拉孔达之雷切尔拉首领为小君主与象王属臣（至约1475年）。' if A9 else
              '巴赫曼尼取瓦朗加尔（1424年）与拉查孔达（至1435年），德瓦拉孔达一系在象王宗主下（约1462年起），至德瓦拉孔达陷于巴赫曼尼（约1475年；S164 D9 b）止。') + RCT[1], cert='disputed', ep='circa')],
          [P(1368, 1421, 'Anapota I to Anapota II', '阿那波塔一世至阿那波塔二世', 'From the victory of Bhimavaram (1368): Anapota Nayaka at Rachakonda and Mada Nayaka at Devarakonda, Sarvajna Singama\'s court and the wars with the Reddis, until Mada Nayaka\'s accession (1421).',
             '自比马瓦拉姆之胜（1368年）起：阿那波塔·纳亚卡据拉查孔达、马达·纳亚卡据德瓦拉孔达，萨尔瓦吉尼亚·辛加马之宫廷与雷迪之战，至马达·纳亚卡即位（1421年）止。'),
           P(1421, 1435, 'Bahmani conquest' if A9 else 'Mada Nayaka and Singama III', '巴赫曼尼征服' if A9 else '马达·纳亚卡与辛加马三世',
             'From Mada Nayaka\'s accession (1421): the Bahmani attacks after the change of alliance, the fall of Warangal (1424), ' + ('until the loss of Rachakonda (by 1435).' if A9 else 'until the loss of Rachakonda (by 1435).'),
             '自马达·纳亚卡即位（1421年）起：转换同盟后巴赫曼尼之攻势，瓦朗加尔陷落（1424年），至失拉查孔达（至1435年）止。')]
          + ([] if A9 else [P(1435, 1475, 'Devarakonda line', '德瓦拉孔达一系', 'From the loss of Rachakonda (1435): the Devarakonda rulers, Gajapati overlordship from about 1462, until the fall of Devarakonda (c. 1475).',
                              '自失拉查孔达（1435年）起：德瓦拉孔达诸君，约1462年起在象王宗主下，至德瓦拉孔达陷落（约1475年）止。')]),
          reason='added (S151 C103)')
KHU = None
if not A10:
    KHU = ADD('KHU', 'Kingdom of Khurda', '库尔达王国', 'IND', 'enwiki;eb1911_orissa', 'Bhoi dynasty', 'Q105563983', ('Ramachandra Deva I', '罗摩旃陀罗提婆一世'),
              [SP(1568, 1592, 'enwiki;eb1911_orissa',
                  'the kingdom of Ramachandra Deva, son of Danai Vidyadhara of the Bhoi house, at Khurda south of the Mahanadi, counted from 1568, when Mukunda Deva\'s defeat left Odisha to the Karrani Afghans and he set up his own rule with Puri and the Jagannath temple (S164 D10 b), through the wars with the Afghans, the reinstallation of the images at Puri (1575) and his alliance with Akbar against the Afghans, to the settlement of 1592, by which Man Singh granted him Khurda as a subordinate king of the Mughals (R2 a). ' + TIER('A', 'the Madala Panji and the Mughal records of the settlement of 1592 (Akbarnama).', '《马达拉潘吉》及1592年安置之莫卧儿记载（《阿克巴本纪》）。')[0],
                  '博伊家族达奈·维迪亚达拉之子罗摩旃陀罗提婆于默哈讷迪河以南库尔达所建之王国，自1568年起计，时穆昆达·提婆败亡，奥里萨归卡拉尼阿富汗人，其据普里与贾甘纳特神庙自立（S164 D10 b），经与阿富汗人之战，于普里重奉神像（1575年）及联阿克巴抗阿富汗人，至1592年安置——曼·辛格授其库尔达为莫卧儿之附属君主（R2 a）——止。' + TIER('A', '', '《马达拉潘吉》及1592年安置之莫卧儿记载（《阿克巴本纪》）。')[1], cert='disputed', sp='circa', ep='exact')],
              [P(1568, 1592, 'Ramachandra Deva I', '罗摩旃陀罗提婆一世', 'The whole polity: Ramachandra Deva\'s rule at Khurda and Puri from the fall of Mukunda Deva (1568), the wars with the Afghans and the alliance with Akbar, until the Mughal settlement (1592).',
                 '政权全期：自穆昆达·提婆败亡（1568年）起罗摩旃陀罗提婆据库尔达与普里之治，与阿富汗人之战及联阿克巴，至莫卧儿安置（1592年）止。')],
              reason='added (S151 C175, S164 D10 b)')
ADD_IDS = [v for v in ADDS.values() if v]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
T_STD = g('C', 'Standard arms, forts and tank irrigation of the Deccan.', '德干通行之兵器、城堡与蓄水池灌溉。')
T_GUN = g('B', 'Gunpowder artillery, great forts and Persianate engineering.', '火药火炮、大型城堡与波斯式工程。')
AGR = g('C', 'Agrarian revenue with local markets and some coastal trade.', '农业税收，兼地方市场与部分沿海贸易。')
KG = g('C', 'Kings ruling through kin, chiefs and military followers.', '国王依靠亲族、首领与军事扈从统治。')
IQ = g('B', 'Standing revenue offices and provinces under governors, but power leaned on nobles.', '常设税务机构与总督辖省，然权力依赖贵族。')
SC = g('C', 'Ordinary for the time: recurrent famine, rigid strata.', '同时代一般水平：时有饥荒，阶层固化。')
POPN = ('Population: estimate from an assumed density over the stored area (order of magnitude; disputed).', '人口：按所存面积与假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, pn=POPN):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + pn[0], '面积：' + nzh + '（推算；数量级）。' + pn[1])
def JG(a, y, cname, yrs, p, xen='', xzh=''):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed',
            f'Area: Cliopatria ({cname}) polygon {yrs} CE, {a} thousand km².' + (' ' + xen if xen else '') + ' ' + POPN[0],
            f'面积：Cliopatria（{cname}）{yrs}年多边形，{a}千平方公里。' + xzh + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SHORT_H = ('Short phase: a change of ruling house (Ph2 b). ', '短阶段：统治家族更替（Ph2 b）。')

# --- Madurai Sultanate (no Cliopatria polygon)
SPEC[MAD] = [
    X3(1335, 1340, 'Ahsan Shahi sultans', '阿赫桑沙诸苏丹', SHORT_H[0] + 'From Jalal al-Din Ahsan Shah\'s declaration of independence (1335): the defeat of the Tughluq army (1337) and his murder (1339 or 1340), until Ghiyas al-Din Damghani killed Qutb al-Din Firuz (1340).',
       SHORT_H[1] + '自贾拉勒丁·阿赫桑沙宣布独立（1335年）起：击败图格鲁克军（1337年）及其遇刺（1339或1340年），至吉亚斯丁·达姆加尼杀古特卜丁·菲鲁兹（1340年）止。',
       J(42, 1337, 'Madurai, Tiruchirappalli and parts of South Arcot', '马杜赖、蒂鲁吉拉帕利与南阿尔果德之一部', 1.26),
       CC(AGR, g('C', 'Defeated the Tughluq army sent against it (1337).', '击败图格鲁克派来之军（1337年）。'), ORD, T_STD, g('C', 'A governor\'s army state; the founder murdered by his nobles.', '总督军事政权；开国者为部下所弑。'), SC)),
    X3(1340, 1356, 'Damghani sultans', '达姆加尼诸苏丹', 'From Ghiyas al-Din Damghani\'s accession (1340): the killing of Vira Ballala III at Kannanur (1343), Ibn Battuta\'s visit and the plague, Nasir al-Din\'s purges and the years without coinage (1345–1356), until Shams al-Din Adil Shah (1356).',
       '自吉亚斯丁·达姆加尼即位（1340年）起：于卡纳努尔杀维拉·巴拉拉三世（1343年），伊本·白图泰来访与瘟疫，纳西尔丁之清洗及无钱币之年（1345—1356年），至沙姆斯丁·阿迪尔沙（1356年）止。',
       J(45, 1344, 'the Madurai country to the Kaveri, with Hoysala outposts after 1343', '至高韦里河之马杜赖地区，1343年后并曷萨拉前哨', 1.2),
       CC(g('D', 'Plague, impalements and devastation of the countryside (Ibn Battuta).', '瘟疫、刺刑与乡村荒废（伊本·白图泰）。'), g('C', 'Killed the Hoysala king (1343), then decline.', '杀曷萨拉王（1343年），随即衰落。'), ORD, T_STD,
          g('D', 'Murders and purges; no coinage 1345–1356.', '弑杀与清洗；1345—1356年无钱币。'), g('D', 'Epidemic and mass killings of villagers.', '瘟疫与对村民之大规模杀戮。'))),
    X3(1356, 1378, 'Adil Shah to Sikandar Shah', '阿迪尔沙至西坎达尔沙', 'From Shams al-Din Adil Shah (1356): the revival of the coinage, Mubarak Shah and Sikandar Shah, Kumara Kampana\'s conquest of Madurai (1370–1371), until Sikandar Shah was killed (1378).',
       '自沙姆斯丁·阿迪尔沙（1356年）起：钱币复铸，穆巴拉克沙与西坎达尔沙，鸠摩罗·甘帕那征服马杜赖（1370—1371年），至西坎达尔沙被杀（1378年）止。',
       J(30, 1365, 'the Madurai country, shrinking under Vijayanagara attack', '马杜赖地区，在毗奢耶那伽罗进攻下缩小', 0.84),
       CC(AGR, g('D', 'Overrun by Kumara Kampana; capital lost (1371).', '为鸠摩罗·甘帕那所侵夺；失都城（1371年）。'), ORD, T_STD, g('C', 'Coinage restored under three sultans.', '三位苏丹时恢复铸币。'), SC))]

# --- Vijayanagara Empire (Cliopatria "Vijayanagara Empire", snapshots 1344–1571)
VG = 'Vijayanagara Empire'
VP = []
VP.append(X3(VIJ_S, 1377, 'Harihara I and Bukka I', '诃里诃罗一世与布卡一世',
             ('From the Sangama brothers\' rule over the Hoysala lands (1346): ' if A2 else 'From the traditional foundation (1336): ') + 'the capital at Vijayanagara, the defeat of the Sambuvarayas and of the Madurai Sultanate by Kumara Kampana and the Bahmani wars, until the death of Bukka I (1377).',
             ('自桑伽马兄弟统治曷萨拉故地（1346年）起：' if A2 else '自传统建国（1336年）起：') + '都毗奢耶那伽罗，鸠摩罗·甘帕那败桑布瓦拉亚与马杜赖苏丹国，及巴赫曼尼之战，至布卡一世卒（1377年）止。',
             JG(364.608, 1360, VG, '1352–1374', 8.4),
             CC(g('B', 'Agrarian expansion by tanks and forest clearing; temple towns grew.', '以蓄水池与垦林拓展农业；神庙城镇兴起。'), g('B', 'Took the Hoysala lands and destroyed the Madurai Sultanate.', '取曷萨拉故地，灭马杜赖苏丹国。'),
                g('B', 'Sringeri patronage and Sanskrit learning (Vidyaranya, Sayana).', '护持斯林格里与梵学（维迪亚兰尼亚、萨亚那）。'), T_STD, g('B', 'Provinces held by the royal brothers; nayaka assignments.', '诸省由王族兄弟掌管；纳亚卡授地。'), SC)))
VP.append(X3(1377, 1424, 'Harihara II to Deva Raya I', '诃里诃罗二世至提婆罗阇一世', 'From the accession of Harihara II (1377): the annexation of Madurai, the conquests beyond the Krishna, the wars and tribute with Firuz Shah Bahmani (1398–1419) and the succession quarrels of 1404–1424, until Deva Raya II\'s accession (1424).',
             '自诃里诃罗二世即位（1377年）起：兼并马杜赖，越克里希纳河之征服，与菲鲁兹沙·巴赫曼尼之战与纳贡（1398—1419年）及1404—1424年之继承纷争，至提婆罗阇二世即位（1424年）止。',
             JG(395.114, 1400, VG, '1375–1449', 11.5),
             CC(g('B', 'Large irrigation works; the capital among the largest cities of India.', '大型灌溉工程；都城为印度最大城市之一。'), g('B', 'Held the south but paid tribute after defeats by Firuz Shah.', '控制南方，然败于菲鲁兹沙后纳贡。'),
                g('B', 'Kannada, Telugu and Sanskrit court literature.', '卡纳达语、泰卢固语与梵语宫廷文学。'), T_STD, IQ, SC)))
VP.append(X3(1424, 1485, 'Deva Raya II to Praudha Raya', '提婆罗阇二世至钵罗陀罗阇', 'From the accession of Deva Raya II (1424): the Muslim cavalry and archers in his army, the expeditions to Kerala and Sri Lanka, the visit of Abdur Razzaq (1443), and the losses to the Gajapatis and the Bahmanis under Mallikarjuna and Virupaksha II, until Saluva Narasimha\'s coup (1485).',
             '自提婆罗阇二世即位（1424年）起：军中穆斯林骑兵与弓手，远征喀拉拉与斯里兰卡，阿卜杜·拉扎克来访（1443年），及摩里迦尔周那与毗卢波乞叉二世时失地于象王与巴赫曼尼，至萨卢瓦·那罗僧诃政变（1485年）止。',
             JG(567.573, 1460, VG, '1450–1474', 18.2),
             CC(g('A', 'A great trading capital admired by Abdur Razzaq and Conti; ports on both coasts.', '阿卜杜·拉扎克与孔蒂所称之大商都；两岸皆有港口。'), g('B', 'Dominant in the south under Deva Raya II, then losses to the Gajapatis.', '提婆罗阇二世时称雄南方，后失地于象王。'),
                g('B', 'Telugu poetry (Srinatha) and temple building.', '泰卢固诗（室利那陀）与神庙营建。'), g('C', 'Adopted Muslim cavalry and archery; standard arms.', '采用穆斯林骑兵与射术；通行兵器。'), IQ, g('B', 'Prosperous capital and core; famine and war at the margins.', '都城与核心区富庶；边缘地区饥荒与战乱。'))))
VP.append(X3(1485, 1505, 'Saluva kings', '萨卢瓦诸王', 'From Saluva Narasimha\'s coup (1485): the recovery of the coast from the Gajapatis and the Bahmanis, the regency of Tuluva Narasa Nayaka for Narasimha II (1491–1503) and Vira Narasimha\'s murder of the Saluva king, until the Tuluva accession (1505).',
             '自萨卢瓦·那罗僧诃政变（1485年）起：自象王与巴赫曼尼手中收复沿海，图卢瓦·那罗沙·纳亚卡为那罗僧诃二世摄政（1491—1503年）及维拉·那罗僧诃弑萨卢瓦王，至图卢瓦即位（1505年）止。',
             JG(538.902, 1490, VG, '1475–1491', 17.2),
             CC(g('B', 'Prosperous capital and Portuguese horse trade.', '都城富庶，与葡萄牙之马匹贸易。'), g('B', 'Recovered lands from the Gajapatis and Bahmanis.', '自象王与巴赫曼尼收复失地。'), g('B', 'Court patronage continued.', '宫廷护持延续。'), T_STD,
                g('C', 'Generals ruling through boy kings; usurpations.', '将领借幼主统治；篡位频仍。'), SC)))
VP.append(X3(1505, 1529, 'Vira Narasimha and Krishnadevaraya', '维拉·那罗僧诃与克里希纳提婆罗阇', 'From the Tuluva accession (1505): Krishnadevaraya\'s coronation (1509), the victories over Bijapur at Raichur (1520) and over the Gajapatis in Kalinga (1513–1519), the visits of Paes and Nunes, until his death (1529).',
             '自图卢瓦即位（1505年）起：克里希纳提婆罗阇加冕（1509年），于赖丘尔胜比贾布尔（1520年），于羯陵伽胜象王（1513—1519年），派斯与努内斯来访，至其卒（1529年）止。',
             JG(535.733, 1515, VG, '1507–1518', 18.7),
             CC(g('A', 'A world-class city and market; the Goa horse trade and diamond mines.', '世界级城市与市场；果阿马匹贸易与钻石矿。'), g('A', 'Dominated the peninsula: Raichur (1520) and the Kalinga campaign.', '称雄半岛：赖丘尔（1520年）与羯陵伽之役。'),
                g('A', 'Golden age of Telugu letters (Amuktamalyada); temple art spread across the south.', '泰卢固文学黄金时代（《阿穆克塔马利亚达》）；神庙艺术遍布南方。'), g('B', 'Great tanks, aqueducts and fortifications of the capital.', '都城之大型蓄水池、引水渠与城防。'),
                g('B', 'Effective king, but nayakas held wide autonomy (nayankara).', '君主得力，然纳亚卡享有广泛自主（纳扬卡拉制）。'), g('B', 'Prosperous towns and core described by Paes; famine elsewhere.', '派斯所述城镇与核心区富庶；他处有饥荒。'))))
VP.append(X3(1529, 1565, 'Achyuta and Sadasiva', '阿遮多与萨陀湿婆', 'From the accession of Achyuta Deva Raya (1529): the southern campaign (1532), the civil war of 1542–1543, the regency of Aliya Rama Raya and his interventions among the sultanates, until the defeat at Talikota (1565).',
             '自阿遮多提婆罗阇即位（1529年）起：南征（1532年），1542—1543年内战，阿利耶·罗摩罗阇摄政及其干预诸苏丹国，至塔利科塔之败（1565年）止。',
             JG(356.99, 1530, VG, '1529–1533', 12.5),
             CC(g('A', 'The capital still a leading market of Asia.', '都城仍为亚洲重要市场。'), g('B', 'Pressed the sultanates until crushed at Talikota.', '压制诸苏丹国，至塔利科塔大败。'), g('A', 'Telugu and Kannada letters and temple art.', '泰卢固语与卡纳达语文学及神庙艺术。'),
                g('B', 'Large works continued; outdated artillery.', '大型工程延续；火炮落后。'), g('B', 'A regent ruling through a captive king; civil war 1542–1543.', '摄政借被拘禁之君统治；1542—1543年内战。'), g('B', 'Prosperous capital and core.', '都城与核心区富庶。'))))
VP.append(X3(1565, 1570, 'After Talikota', '塔利科塔之后', SHORT_H[0] + 'From the defeat at Talikota and the sack of the capital (1565): Tirumala\'s regency for Sadasiva at Penukonda, until he took the crown and founded the Aravidu line (1570).',
             SHORT_H[1] + '自塔利科塔之败与都城被掠（1565年）起：提卢摩罗于佩努孔达为萨陀湿婆摄政，至其加冕、肇建阿拉维杜世系（1570年）止。',
             JG(338.405, 1566, VG, '1564–1571', 11.8, 'The snapshot does not show the losses after Talikota.', '快照未反映塔利科塔后之失地。'),
             CC(g('C', 'The capital destroyed; trade and revenue collapsed (CHI III, EB 1911).', '都城被毁；贸易与税收崩溃（《剑桥印度史》第三卷、《大英百科全书》1911年版）。'), g('D', 'Army routed and capital sacked (1565).', '军队溃败，都城被掠（1565年）。'), g('B', 'Court culture carried to Penukonda.', '宫廷文化迁至佩努孔达。'), T_STD,
                g('C', 'Regency at a new capital; nayakas drifting away.', '新都摄政；纳亚卡渐行渐远。'), g('C', 'Flight of the capital\'s people.', '都城居民流散。'))))
VP.append(X3(1570, 1614, 'Aravidu kings at Penukonda', '佩努孔达之阿拉维杜诸王', 'From Tirumala\'s coronation (1570): the division of the realm among his sons, Sriranga I\'s wars with Golconda and Bijapur, and Venkata II at Chandragiri and Vellore, until his death (1614).',
             '自提卢摩罗加冕（1570年）起：其诸子分治，室利朗伽一世与戈尔康达及比贾布尔之战，文卡塔二世都钱德拉吉里与韦洛尔，至其卒（1614年）止。',
             J(200, 1600, 'the Penukonda–Chandragiri kingdom without the Nayak kingdoms of Madurai, Tanjore and Gingee', '佩努孔达—钱德拉吉里王国，不含马杜赖、坦贾武尔与金吉之纳亚克王国', 6.6),
             CC(g('B', 'Revived towns and Portuguese and Dutch trade under Venkata II.', '文卡塔二世时城镇复兴，与葡萄牙及荷兰贸易。'), g('C', 'Held off the sultanates without expansion.', '抵御诸苏丹国而无扩张。'), g('B', 'Telugu and Sanskrit patronage at Chandragiri.', '钱德拉吉里之泰卢固语与梵语护持。'), T_STD,
                g('C', 'Nayakas of Madurai, Tanjore and Gingee independent in practice.', '马杜赖、坦贾武尔与金吉之纳亚卡实际独立。'), SC)))
VP.append(X3(1614, 1646, 'Civil war and fall', '内战与覆亡', 'From the death of Venkata II (1614): the murder of Sriranga II, the war of succession and the battle of Toppur (1616), Rama Deva Raya and Venkata III, until Sriranga III lost Vellore and fled (1646).',
             '自文卡塔二世卒（1614年）起：室利朗伽二世被弑，继承战争与托普尔之战（1616年），罗摩提婆罗阇与文卡塔三世，至室利朗伽三世失韦洛尔出逃（1646年）止。',
             J(90, 1630, 'the Chandragiri–Vellore country', '钱德拉吉里—韦洛尔地区', 2.7),
             CC(g('C', 'Revenue lost to rebellious nayakas.', '税收为叛乱之纳亚卡所夺。'), g('D', 'Lost Vellore and Chandragiri to Bijapur and Golconda.', '韦洛尔与钱德拉吉里失于比贾布尔与戈尔康达。'), ORD, T_STD,
                g('D', 'Civil war; the king murdered and the realm divided.', '内战；君主被弑，国土分裂。'), SC)))
SPEC[VIJ] = VP

# --- Bahmani Sultanate (Cliopatria "Bahmani Sultanate" 1352–1491; the Barid rump from the Cliopatria "Bidar Sultanate" polygons)
BG = 'Bahmani Sultanate'
SPEC[BAH] = [
    X3(BAH_S, 1397, 'Bahman Shah to Muhammad II', '巴赫曼沙至穆罕默德二世', ('From the coronation of Bahman Shah (1347): ' if A1 else 'From Ismail Mukh\'s proclamation (1345) and Bahman Shah\'s coronation (1347): ') + 'the capital at Gulbarga, the wars with Kapaya Nayaka and Vijayanagara and the cession of Golconda (1365), and the peaceful reign of Muhammad II, until his death (1397).',
       ('自巴赫曼沙加冕（1347年）起：' if A1 else '自伊斯梅尔·穆赫称王（1345年）与巴赫曼沙加冕（1347年）起：') + '都古尔伯加，与卡帕亚·纳亚卡及毗奢耶那伽罗之战与割让戈尔康达（1365年），及穆罕默德二世之安定统治，至其卒（1397年）止。',
       JG(470.821, 1360, BG, '1352–1374', 8.5),
       CC(g('B', 'New Deccan coinage and revenue from the doab and Telingana.', '新德干钱币，赖丘尔河间地与泰伦加纳之税收。'), g('B', 'Defeated Warangal and fought Vijayanagara to a standstill.', '击败瓦朗加尔，与毗奢耶那伽罗相持。'), g('B', 'Gulbarga mosque and Persianate court.', '古尔伯加清真寺与波斯式宫廷。'), T_STD,
          g('B', 'Four tarafs under governors; Muhammad I\'s administration.', '设四省，由总督治理；穆罕默德一世之行政。'), SC)),
    X3(1397, 1422, 'Taghalchin\'s coup and Firuz Shah', '塔加尔钦政变与菲鲁兹沙', 'From the death of Muhammad II (1397): Taghalchin\'s coup and the puppet Shams al-Din, Firuz Shah\'s victories over Vijayanagara (1398, 1406) and defeat (1417), until his abdication (1422).',
       '自穆罕默德二世卒（1397年）起：塔加尔钦政变与傀儡沙姆斯丁，菲鲁兹沙胜毗奢耶那伽罗（1398、1406年）及败北（1417年），至其退位（1422年）止。',
       JG(439.315, 1410, BG, '1375–1449', 8.1),
       CC(g('B', 'Prosperous court; trade through Chaul and Dabhol.', '宫廷富庶；经焦尔与达布霍尔之贸易。'), g('B', 'Exacted tribute from Vijayanagara (1407).', '迫毗奢耶那伽罗纳贡（1407年）。'), g('B', 'Dakhni literature begins; Gesudaraz at court.', '德干乌尔都语文学肇始；盖苏达拉兹在朝。'), T_STD, IQ, SC)),
    X3(1422, 1463, 'Ahmad Shah to Nizam Shah', '艾哈迈德沙至尼扎姆沙', 'From the accession of Ahmad Shah I (1422): the conquest of Warangal (1424), the move to Bidar (1429), the wars with Malwa, Gujarat and Vijayanagara, the Deccani–foreigner strife and the minority of Nizam Shah, until Muhammad III\'s accession (1463).',
       '自艾哈迈德沙一世即位（1422年）起：征服瓦朗加尔（1424年），迁都比德尔（1429年），与马尔瓦、古吉拉特及毗奢耶那伽罗之战，德干人与外来者之争及尼扎姆沙幼年，至穆罕默德三世即位（1463年）止。',
       JG(439.315, 1430, BG, '1375–1449', 8.7, 'The snapshot does not add Warangal (1424).', '快照未计入瓦朗加尔（1424年）。'),
       CC(g('B', 'Bidar a major Deccan capital with crafts (bidri ware).', '比德尔为德干大都，手工业发达（比德里器）。'), g('B', 'Took Warangal and besieged Vijayanagara.', '取瓦朗加尔，围攻毗奢耶那伽罗。'), g('B', 'Bidar fort, tombs and Persian poets.', '比德尔堡、陵墓与波斯诗人。'), T_STD,
          g('B', 'Bureaucracy split by the Deccani–foreigner feud.', '官僚因德干人与外来者之争而分裂。'), SC)),
    X3(1463, 1490, 'Mahmud Gawan and Mahmud Shah', '马哈茂德·加万与马哈茂德沙', 'From Muhammad III\'s accession (1463): Mahmud Gawan\'s regency, reforms and conquests to Goa and the eastern coast (1472), his execution (1481) and the first years of Mahmud Shah, until the provinces declared their independence (1490).',
       '自穆罕默德三世即位（1463年）起：马哈茂德·加万摄政、改革与征服至果阿及东海岸（1472年），其被处死（1481年）及马哈茂德沙初年，至诸省宣布独立（1490年）止。',
       JG(404.606, 1478, BG, '1475–1486', 8.3, 'Peak of the phase (1472) is the sea-to-sea kingdom.', '本阶段鼎盛（1472年）为两海之间之王国。'),
       CC(g('B', 'Coastal trade through Goa and Dabhol; the Gawan madrasa.', '经果阿与达布霍尔之沿海贸易；加万经学院。'), g('B', 'Conquered Goa and the Andhra coast.', '征服果阿与安得拉沿海。'), g('B', 'Mahmud Gawan Madrasa, a centre of learning.', '马哈茂德·加万经学院，学术中心。'), T_STD,
          g('B', 'Gawan\'s eight provinces and audits, undone after 1481.', '加万设八省并稽核，1481年后废弛。'), SC)),
    X3(1490, 1518, 'Barid regency', '巴里德摄政', 'From the independence of Ahmadnagar, Bijapur and Berar (1490): the rump state at Bidar under Qasim Barid (from 1492) and Amir Barid (from 1504) in the name of Mahmud Shah, the annual jihad against Vijayanagara (1501), until Mahmud Shah\'s death (1518).',
       '自艾哈迈德讷格尔、比贾布尔与贝拉尔独立（1490年）起：比德尔残余国家由卡西姆·巴里德（1492年起）与阿米尔·巴里德（1504年起）以马哈茂德沙之名统治，对毗奢耶那伽罗之年度圣战（1501年），至马哈茂德沙卒（1518年）止。',
       JG(63.693, 1500, 'Bidar Sultanate', '1492–1518', 1.5, 'The rump under the Barid regents.', '巴里德摄政下之残余领土。'),
       CC(AGR, g('D', 'Lost the provinces; ruinous jihad campaigns.', '失诸省；圣战征伐耗尽国力。'), g('B', 'Bidar court culture continued.', '比德尔宫廷文化延续。'), T_STD, g('C', 'A puppet king under the Barid regents.', '巴里德摄政下之傀儡君主。'), SC)),
    X3(1518, BAH_E, 'Last Bahmani kings' if A3 else 'Last kings and Amir Barid', '末代巴赫曼尼君主' if A3 else '末代君主与阿米尔·巴里德', 'From the death of Mahmud Shah (1518): Ahmad, Ala al-Din, Waliullah and Kalimullah under Amir Barid, ' + ('until Kalimullah fled from Bidar (1527).' if A3 else 'Kalimullah\'s flight (1527) and Amir Barid\'s rule without a king, until Ali Barid took the title Shah (1542).'),
       '自马哈茂德沙卒（1518年）起：艾哈迈德、阿拉丁、瓦利乌拉与卡利姆乌拉在阿米尔·巴里德之下，' + ('至卡利姆乌拉出奔比德尔（1527年）止。' if A3 else '卡利姆乌拉出奔（1527年）及阿米尔·巴里德无君而治，至阿里·巴里德称沙（1542年）止。'),
       JG(32.23, 1525, 'Bidar Sultanate', '1521–1546', 0.75, 'The rump under Amir Barid.', '阿米尔·巴里德下之残余领土。'),
       CC(AGR, g('D', 'Bidar sacked by Bijapur (1529 in the next reign\'s wars).' if not A3 else 'Squeezed by the successor sultanates.', '比德尔遭比贾布尔洗劫（1529年）。' if not A3 else '为诸继承苏丹国所挤压。'), ORD, T_STD, g('D', 'Puppet kings deposed and murdered.', '傀儡君主屡遭废弑。'), SC))]

# --- Khandesh Sultanate (no Cliopatria polygon)
KP = [
    X3(1382, 1437, 'Malik Raja and Nasir Khan', '马利克·拉贾与纳西尔汗', 'From Malik Raja\'s independent rule at Thalner (1382): the war with Gujarat over Sultanpur and Nandurbar, Nasir Khan\'s capture of Asirgarh and foundation of Burhanpur (1399/1400) and his defeat by the Bahmanis at Laling, until his death (1437).',
       '自马利克·拉贾于塔尔纳独立统治（1382年）起：与古吉拉特争苏尔坦布尔与南杜尔巴尔，纳西尔汗取阿西尔格尔并建布尔汉布尔（1399/1400年）及于拉林败于巴赫曼尼，至其卒（1437年）止。',
       J(24, 1420, 'the Tapti valley of Khandesh with Asirgarh and Burhanpur', '坎德什之达布蒂河谷，并阿西尔格尔与布尔汉布尔', 0.6),
       CC(AGR, g('C', 'Held its own between Gujarat, Malwa and the Bahmanis.', '于古吉拉特、马尔瓦与巴赫曼尼之间自保。'), ORD, T_STD, KG, SC)),
    X3(1437, 1501, 'Adil Khan I to Adil Khan II', '阿迪尔汗一世至阿迪尔汗二世', 'From the accession of Miran Adil Khan I (1437): the fealty to Gujarat, Adil Khan II\'s conquests in Gondwana and Jharkhand and his revolt against Gujarat (1498), until his death (1501).',
       '自米兰·阿迪尔汗一世即位（1437年）起：效忠古吉拉特，阿迪尔汗二世征服冈德瓦纳与贾坎德及其反抗古吉拉特（1498年），至其卒（1501年）止。',
       J(27, 1480, 'Khandesh, with tribute from the Gond rajas', '坎德什，并收冈德诸罗阇之贡', 0.7),
       CC(g('B', 'Burhanpur a growing centre of textiles and trade.', '布尔汉布尔成为纺织与贸易之新兴中心。'), g('C', 'Raided Gondwana; yielded to Gujarat (1498).', '侵扰冈德瓦纳；屈服于古吉拉特（1498年）。'), ORD, T_STD, KG, SC)),
    X3(1501, 1520, 'Daud Khan to Adil Khan III', '达乌德汗至阿迪尔汗三世', 'From the accession of Daud Khan (1501): the Ahmadnagar invasion, the murder of Ghazni Khan (1508), the contest of Alam Khan and Adil Khan III, settled by Mahmud Begada (1509), until Adil Khan III\'s death (1520).',
       '自达乌德汗即位（1501年）起：艾哈迈德讷格尔入侵，加兹尼汗被弑（1508年），阿拉姆汗与阿迪尔汗三世之争由马哈茂德·贝加达裁定（1509年），至阿迪尔汗三世卒（1520年）止。',
       J(26, 1510, 'Khandesh', '坎德什', 0.68),
       CC(g('B', 'Burhanpur textiles and the Surat–Deccan route.', '布尔汉布尔纺织与苏拉特—德干商路。'), g('D', 'Invaded by Ahmadnagar; saved by Malwa and Gujarat.', '遭艾哈迈德讷格尔入侵；赖马尔瓦与古吉拉特得救。'), ORD, T_STD,
          g('D', 'A sultan poisoned by his minister; succession settled by Gujarat.', '苏丹为大臣所毒杀；继承由古吉拉特裁定。'), SC)),
    X3(1520, 1576, 'Muhammad I to Muhammad II', '穆罕默德一世至穆罕默德二世', 'From the accession of Miran Muhammad Shah I (1520): the campaigns with Bahadur Shah of Gujarat, his claim to the throne of Gujarat (1535), Mubarak Khan II and the war with the Mughals over Baz Bahadur (1561–1562), until Muhammad II\'s death (1576).',
       '自米兰·穆罕默德沙一世即位（1520年）起：随古吉拉特巴哈杜尔沙出征，其争古吉拉特王位（1535年），穆巴拉克汗二世及为巴兹·巴哈杜尔与莫卧儿之战（1561—1562年），至穆罕默德二世卒（1576年）止。',
       J(30, 1560, 'Khandesh with Sultanpur and Nandurbar', '坎德什并苏尔坦布尔与南杜尔巴尔', 0.82),
       CC(g('B', 'Burhanpur muslins and brocades exported widely.', '布尔汉布尔细布与织锦广泛外销。'), g('C', 'Fought Gujarat and the Mughals with mixed success.', '与古吉拉特及莫卧儿交战，互有胜负。'), ORD, T_STD, KG, SC))]
if A5:
    KP.append(X3(1576, 1591, 'Raja Ali Khan', '拉贾·阿里汗', 'From Raja Ali Khan\'s seizure of the throne (1576): Akbar\'s expedition and the tribute (1577), the alliance with Ahmadnagar against the Mughals (1586) and the Jama Masjid of Burhanpur (1588), until his acceptance of Akbar\'s suzerainty and a mansab (1591).',
                 '自拉贾·阿里汗夺位（1576年）起：阿克巴远征与纳贡（1577年），联艾哈迈德讷格尔抗莫卧儿（1586年）及布尔汉布尔聚礼清真寺（1588年），至其接受阿克巴宗主权与曼萨布（1591年）止。',
                 J(29, 1585, 'Khandesh', '坎德什', 0.78),
                 CC(g('B', 'Burhanpur at its height as a textile city.', '布尔汉布尔纺织业鼎盛。'), g('C', 'Repulsed a Mughal force with Ahmadnagar (1586).', '联艾哈迈德讷格尔击退莫卧儿军（1586年）。'), g('B', 'Jama Masjid of Burhanpur (1588).', '布尔汉布尔聚礼清真寺（1588年）。'), T_STD, KG, SC)))
    KP.append(X3(1597, 1601, 'Bahadur Shah', '巴哈杜尔沙', 'Short phase: the span after a dependency gap (Ph2 c). After the gap: from Bahadur Shah\'s accession (1597): his refusal of Mughal service, Akbar\'s occupation of Burhanpur (1599) and the siege of Asirgarh, until its fall (1601).',
                 '短阶段：依附中断后之新时段（Ph2 c）。中断之后：自巴哈杜尔沙即位（1597年）起：拒绝为莫卧儿服役，阿克巴占布尔汉布尔（1599年）与围攻阿西尔格尔，至其陷落（1601年）止。',
                 J(25, 1598, 'Khandesh before the Mughal occupation of Burhanpur', '莫卧儿占布尔汉布尔前之坎德什', 0.66),
                 CC(AGR, g('D', 'Capital occupied and fortress besieged by Akbar.', '都城被占，要塞遭阿克巴围攻。'), ORD, T_STD, KG, SC)))
else:
    KP.append(X3(1576, 1601, 'Raja Ali Khan and Bahadur Shah', '拉贾·阿里汗与巴哈杜尔沙', 'From Raja Ali Khan\'s seizure of the throne (1576): Akbar\'s expedition and the tribute (1577), the Mughal mansab (1591), Bahadur Shah\'s refusal of service and the siege of Asirgarh, until its fall (1601).',
                 '自拉贾·阿里汗夺位（1576年）起：阿克巴远征与纳贡（1577年），莫卧儿曼萨布（1591年），巴哈杜尔沙拒绝服役与阿西尔格尔之围，至其陷落（1601年）止。',
                 J(29, 1585, 'Khandesh', '坎德什', 0.78),
                 CC(g('B', 'Burhanpur at its height as a textile city.', '布尔汉布尔纺织业鼎盛。'), g('C', 'Fought with and then for the Mughals; conquered 1601.', '先抗后助莫卧儿；1601年被征服。'), g('B', 'Jama Masjid of Burhanpur (1588).', '布尔汉布尔聚礼清真寺（1588年）。'), T_STD, KG, SC)))
SPEC[KHA] = KP

# --- Berar Sultanate (Cliopatria "Berar Sultanate" 1492–1578)
SPEC[BER] = [
    X3(1490, 1529, 'Fathullah and Aladdin Imad Shah', '法图拉与阿拉丁·伊马德沙', 'From Fathullah Imad-ul-Mulk\'s proclamation of independence (1490): the annexation of Mahur, the capital at Ellichpur and Aladdin\'s alliance with Gujarat against Ahmadnagar, until Darya Imad Shah\'s accession (1529).',
       '自法图拉·伊马德·穆尔克宣布独立（1490年）起：兼并马胡尔，都埃利奇普尔，阿拉丁联古吉拉特抗艾哈迈德讷格尔，至达里亚·伊马德沙即位（1529年）止。',
       JG(80.056, 1500, 'Berar Sultanate', '1492–1518', 1.6),
       CC(AGR, g('C', 'Defended Berar with Gujarat\'s help.', '借古吉拉特之助保卫贝拉尔。'), ORD, T_STD, IQ, SC)),
    X3(1529, 1568, 'Darya and Burhan Imad Shah', '达里亚与布尔汉·伊马德沙', 'From Darya Imad Shah\'s accession (1529): the alliance with Bijapur against Ahmadnagar and the minority of Burhan Imad Shah under the regent Tufal Khan, until Tufal Khan took power (1568).',
       '自达里亚·伊马德沙即位（1529年）起：联比贾布尔抗艾哈迈德讷格尔，布尔汉·伊马德沙幼年由摄政图法尔汗辅政，至图法尔汗掌权（1568年）止。',
       JG(79.447, 1545, 'Berar Sultanate', '1519–1563', 1.55),
       CC(AGR, g('C', 'Held Berar but lost wars with Ahmadnagar.', '守住贝拉尔，然败于艾哈迈德讷格尔。'), ORD, T_STD, IQ, SC)),
    X3(1568, 1574, 'Tufal Khan', '图法尔汗', SHORT_H[0] + 'From Tufal Khan\'s usurpation (1568; EB 1911: 1561): his help to Khandesh and Malwa against the Mughals, until Murtaza Nizam Shah took Narnala and annexed Berar (1574).',
       SHORT_H[1] + '自图法尔汗篡位（1568年；《大英百科全书》1911年版作1561年）起：援坎德什与马尔瓦抗莫卧儿，至穆尔塔扎·尼扎姆沙取纳尔纳拉并兼并贝拉尔（1574年）止。',
       JG(79.255, 1572, 'Berar Sultanate', '1572–1578', 1.5),
       CC(AGR, g('D', 'Conquered by Ahmadnagar after a long siege.', '久围之后为艾哈迈德讷格尔所征服。'), ORD, T_STD, g('C', 'A usurping regent holding the deposed king.', '篡权摄政囚禁废王。'), SC))]

# --- Ahmadnagar Sultanate (Cliopatria "Ahmadnagar Sultanate" 1492–1652)
AG = 'Ahmadnagar Sultanate'
SPEC[AHM] = [
    X3(1490, 1553, 'Ahmad Nizam Shah and Burhan I', '艾哈迈德·尼扎姆沙与布尔汉一世', 'From the declaration of independence (1490): the capital at Ahmadnagar (1494), Daulatabad (1499), Burhan I\'s Shia court and his wars with Bijapur over Sholapur, until his death (1553).',
       '自宣布独立（1490年）起：都艾哈迈德讷格尔（1494年），取道拉塔巴德（1499年），布尔汉一世之什叶派宫廷及与比贾布尔争索拉布尔之战，至其卒（1553年）止。',
       JG(75.385, 1550, AG, '1547–1551', 1.9),
       CC(AGR, g('C', 'Long wars with Bijapur and Berar, gaining Sholapur.', '与比贾布尔及贝拉尔久战，得索拉布尔。'), g('B', 'Persianate court; the Farah Bakhsh gardens began.', '波斯式宫廷；法拉·巴赫什园始建。'), T_GUN, IQ, SC)),
    X3(1553, 1588, 'Hussain I and Murtaza I', '侯赛因一世与穆尔塔扎一世', 'From Hussain I\'s accession (1553): the victory of Talikota (1565), Murtaza I\'s annexation of Berar (1574) and repulse of the Mughals (1586), until his murder (1588).',
       '自侯赛因一世即位（1553年）起：塔利科塔之胜（1565年），穆尔塔扎一世兼并贝拉尔（1574年）并击退莫卧儿（1586年），至其被弑（1588年）止。',
       JG(152.721, 1580, AG, '1579–1599', 3.8),
       CC(g('B', 'Ahmadnagar compared to Cairo and Baghdad; Chaul trade.', '艾哈迈德讷格尔可比开罗与巴格达；焦尔贸易。'), g('B', 'Led the victory at Talikota and annexed Berar.', '主导塔利科塔之胜并兼并贝拉尔。'),
          g('B', 'The earliest Deccani painting (Tarif-i Husain Shahi).', '最早之德干绘画（《侯赛因沙颂》）。'), T_GUN, IQ, SC)),
    X3(1588, 1600, 'Succession wars and Chand Bibi', '继承战争与昌德·比比', 'From Murtaza I\'s murder (1588): Hussain II, the Mahdavi regime of Jamal Khan, Burhan II, Chand Bibi\'s defence of Ahmadnagar against Prince Murad (1595–1596) and the cession of Berar, until the Mughals took the capital (1600).',
       '自穆尔塔扎一世被弑（1588年）起：侯赛因二世，贾马尔汗之马赫迪派政权，布尔汉二世，昌德·比比抗穆拉德王子守艾哈迈德讷格尔（1595—1596年）及割让贝拉尔，至莫卧儿取都城（1600年）止。',
       JG(152.721, 1590, AG, '1579–1599', 3.7),
       CC(AGR, g('C', 'Held the capital once, then lost Berar and Ahmadnagar.', '一度守住都城，后失贝拉尔与艾哈迈德讷格尔。'), ORD, T_GUN, g('D', 'Kings murdered and deposed; factional civil war.', '君主屡遭弑废；派系内战。'), SC)),
    X3(1600, 1626, 'Malik Ambar\'s regency', '马利克·安巴尔摄政', 'From the fall of Ahmadnagar (1600): Murtaza II proclaimed at Paranda, Malik Ambar\'s regency, revenue settlement and guerrilla war, the capital at Khadki (1610) and the victory at Bhatvadi (1624), until his death (1626).',
       '自艾哈迈德讷格尔陷落（1600年）起：穆尔塔扎二世于帕兰达被拥立，马利克·安巴尔摄政、田赋整理与游击战，都卡德基（1610年）及巴特瓦迪之胜（1624年），至其卒（1626年）止。',
       JG(56.199, 1610, AG, '1600–1618', 1.4),
       CC(g('B', 'Malik Ambar\'s revenue settlement, ended tax farming.', '马利克·安巴尔之田赋整理，废包税。'), g('B', 'Held off the Mughals; defeated them and Bijapur at Bhatvadi (1624).', '抵御莫卧儿；于巴特瓦迪击败莫卧儿与比贾布尔（1624年）。'), ORD, T_GUN,
          g('B', 'Effective regent administration under a figurehead king.', '名义君主下之高效摄政行政。'), SC)),
    X3(1626, 1636, 'Fath Khan and Shahji', '法特汗与沙赫吉', 'From Malik Ambar\'s death (1626): Fath Khan\'s regency and murder of Burhan III, the surrender of Daulatabad (1633), Shahji\'s regency for Murtaza III with Bijapur\'s help, until the partition of 1636.',
       '自马利克·安巴尔卒（1626年）起：法特汗摄政并弑布尔汉三世，献道拉塔巴德（1633年），沙赫吉借比贾布尔之助为穆尔塔扎三世摄政，至1636年瓜分止。',
       JG(56.587, 1630, AG, '1619–1639', 1.35),
       CC(g('D', 'War and the Deccan famine of 1630–1632.', '战争与1630—1632年德干大饥荒。'), g('D', 'Lost Daulatabad and the remaining forts to the Mughals.', '道拉塔巴德与余堡失于莫卧儿。'), ORD, T_STD, g('D', 'Regents murdering and surrendering kings.', '摄政弑君、献君。'), g('D', 'The great famine of 1630–1632.', '1630—1632年大饥荒。')))]

# --- Bijapur Sultanate (Cliopatria "Bijapur Sultanate" 1492–1686)
BJG = 'Bijapur Sultanate'
SPEC[BIJ] = [
    X3(1490, 1535, 'Yusuf, Ismail and Mallu Adil Shah', '优素福、伊斯梅尔与马卢·阿迪尔沙', 'From Yusuf Adil Khan\'s independence (1490): the Shia proclamation (1503), the loss of Goa (1510), the defeat at Raichur (1520) and the sack of Bidar (1529), until the deposition of Mallu (1535).',
       '自优素福·阿迪尔汗独立（1490年）起：宣布什叶派（1503年），失果阿（1510年），赖丘尔之败（1520年）及洗劫比德尔（1529年），至马卢被废（1535年）止。',
       JG(151.46, 1530, BJG, '1521–1546', 3.6),
       CC(AGR, g('C', 'Lost Goa and Raichur; took Gulbarga and sacked Bidar.', '失果阿与赖丘尔；取古尔伯加并洗劫比德尔。'), g('B', 'Persianate Shia court at Bijapur.', '比贾布尔之波斯式什叶派宫廷。'), T_GUN, IQ, SC)),
    X3(1535, 1580, 'Ibrahim I and Ali I', '易卜拉欣一世与阿里一世', 'From Ibrahim I\'s accession (1535): the wars with Ahmadnagar, Ali I\'s alliance against Vijayanagara and the victory of Talikota (1565), the new walls and mosque, and the conquests in the Karnatak, until Ali I\'s death (1580).',
       '自易卜拉欣一世即位（1535年）起：与艾哈迈德讷格尔之战，阿里一世结盟抗毗奢耶那伽罗与塔利科塔之胜（1565年），新城墙与大清真寺，及卡纳塔克之征服，至阿里一世卒（1580年）止。',
       JG(246.939, 1575, BJG, '1572–1618', 5.9),
       CC(g('B', 'Bijapur grew rich after Talikota; Konkan trade.', '塔利科塔后比贾布尔致富；康坎贸易。'), g('B', 'Shared the victory of Talikota; conquered the Karnatak.', '分享塔利科塔之胜；征服卡纳塔克。'), g('B', 'Jama Masjid and city walls of Bijapur.', '比贾布尔聚礼清真寺与城墙。'), T_GUN, IQ, SC)),
    X3(1580, 1627, 'Ibrahim Adil Shah II', '易卜拉欣·阿迪尔沙二世', 'From the accession of Ibrahim II (1580): the regencies of Kamal Khan and Dilawar Khan, his court of music and poetry (Kitab-i Nauras), Firishta\'s history, Nauraspur, the conquest of Bidar (1619) and the Ibrahim Rauza, until his death (1627).',
       '自易卜拉欣二世即位（1580年）起：卡马尔汗与迪拉瓦尔汗摄政，其音乐与诗歌之宫廷（《九味之书》），菲里什塔之史，瑙拉斯布尔，征服比德尔（1619年）与易卜拉欣陵，至其卒（1627年）止。',
       JG(278.56, 1620, BJG, '1619–1639', 6.7),
       CC(g('B', 'Bijapur among the most prosperous cities of India.', '比贾布尔为印度最富庶城市之一。'), g('B', 'Annexed Bidar; held off the Mughals with Malik Ambar.', '兼并比德尔；与马利克·安巴尔共抗莫卧儿。'),
          g('A', 'Ibrahim Rauza, Firishta and a syncretic music and painting school widely admired.', '易卜拉欣陵、菲里什塔及广受推崇之融合式音乐与绘画流派。'), T_GUN, IQ, g('B', 'Prosperous capital; famine in the countryside.', '都城富庶；乡村有饥荒。'))),
    X3(1627, 1656, 'Muhammad Adil Shah', '穆罕默德·阿迪尔沙', 'From Muhammad Adil Shah\'s accession (1627): Shah Jahan\'s siege (1631), the Deed of Submission (1636) and the share of Ahmadnagar, the southern conquests to Tanjore and the Gol Gumbaz, until his death (1656).',
       '自穆罕默德·阿迪尔沙即位（1627年）起：沙贾汗围城（1631年），递交臣服书（1636年）并分得艾哈迈德讷格尔之地，南征至坦贾武尔与圆顶陵，至其卒（1656年）止。',
       JG(396.483, 1655, BJG, '1653–1658', 8.7),
       CC(g('B', 'Peak revenue from the Karnatak conquests.', '征服卡纳塔克带来税收高峰。'), g('B', 'Conquered the southern Nayak lands after the Mughal peace.', '与莫卧儿议和后征服南方纳亚克之地。'),
          g('A', 'The Gol Gumbaz and the Deccani painting school.', '圆顶陵与德干绘画流派。'), T_GUN, IQ, SC)),
    X3(1656, 1686, 'Ali II and Sikandar Adil Shah', '阿里二世与西坎达尔·阿迪尔沙', 'From Ali Adil Shah II\'s accession (1656): Aurangzeb\'s invasion (1657), Shivaji\'s revolt and the killing of Afzal Khan (1659), the regencies of Sikandar\'s minority and the Maratha kingdom (1674), until Aurangzeb took Bijapur (1686).',
       '自阿里·阿迪尔沙二世即位（1656年）起：奥朗则布入侵（1657年），希瓦吉起事与阿夫扎尔汗被杀（1659年），西坎达尔幼年之摄政与马拉塔王国（1674年），至奥朗则布取比贾布尔（1686年）止。',
       JG(367.783, 1660, BJG, '1659–1661', 8.2),
       CC(g('C', 'Revenue lost to the Marathas and the Mughals.', '税收为马拉塔与莫卧儿所夺。'), g('D', 'Lost Bidar, the Konkan and finally the capital.', '失比德尔、康坎，终失都城。'), g('B', 'Building and painting continued.', '营建与绘画延续。'), T_GUN,
          g('D', 'Regency feuds, rebel nobles and civil war.', '摄政之争、贵族叛乱与内战。'), SC))]

# --- Bidar Sultanate (Cliopatria "Bidar Sultanate" 1492–1618)
BDG = 'Bidar Sultanate'
BDP = []
if A3:
    BDP.append(X3(1527, 1542, 'Amir Barid', '阿米尔·巴里德', 'From Kalimullah\'s flight (1527): Amir Barid\'s rule without a royal title, the loss of Bidar to Bijapur (1529) and its return, until his death (1542).',
                  '自卡利姆乌拉出奔（1527年）起：阿米尔·巴里德无王号之治，比德尔失于比贾布尔（1529年）后复得，至其卒（1542年）止。',
                  JG(32.23, 1535, BDG, '1521–1546', 0.8),
                  CC(AGR, g('D', 'Capital taken by Bijapur (1529), ceded forts for its return.', '都城为比贾布尔所取（1529年），割堡以赎回。'), ORD, T_STD, KG, SC)))
BDP.append(X3(1542, 1580, 'Ali Barid Shah I', '阿里·巴里德沙一世', 'From Ali Barid\'s assumption of the royal title (1542): the wars among the sultanates, his imprisonment by Bijapur and the alliance of Talikota (1565), until his death (1580).',
              '自阿里·巴里德称王（1542年）起：诸苏丹国间之战，其为比贾布尔所囚及塔利科塔同盟（1565年），至其卒（1580年）止。',
              JG(32.23, 1560, BDG, '1552–1578', 0.85),
              CC(AGR, g('C', 'A buffer state in the wars of its neighbours; joined at Talikota.', '邻国战争中之缓冲国；参与塔利科塔之战。'), g('B', 'Barid Shahi tombs and Bidar architecture.', '巴里德沙陵墓与比德尔建筑。'), T_STD, KG, SC)))
BDP.append(X3(1580, 1619, 'Later Barid Shahs', '后期巴里德诸沙', 'From the accession of Ibrahim Barid Shah (1580): the succession of five kings by deposition, the war with the Mughals under Malik Ambar (1616), until the Bijapur conquest (1619).',
              '自易卜拉欣·巴里德沙即位（1580年）起：五王以废立相继，随马利克·安巴尔与莫卧儿之战（1616年），至比贾布尔征服（1619年）止。',
              JG(32.009, 1600, BDG, '1579–1611', 0.8),
              CC(AGR, g('D', 'Under Bijapur control from 1580; annexed 1619.', '1580年起受比贾布尔控制；1619年被兼并。'), ORD, T_STD, g('D', 'Kings deposed by kinsmen in turn.', '诸王相继为族人所废。'), SC)))
SPEC[BID] = BDP

# --- Golconda Sultanate (Cliopatria "Golconda Sultanate" 1519–1686)
GG = 'Golconda Sultanate'
SPEC[GOL] = [
    X3(GOL_S, 1550, 'Quli, Jamshid and Subhan', '库里、贾姆希德与苏班', ('From the death of Mahmud Shah Bahmani (1518): ' if A4 else 'From Quli Qutb-ul-Mulk\'s assumption of independence (1512): ') + 'the conquests in Telingana and from the Gajapatis, Quli\'s murder by Jamshid (1543) and the civil war after Jamshid\'s death, until Ibrahim\'s accession (1550).',
       ('自马哈茂德沙·巴赫曼尼卒（1518年）起：' if A4 else '自库里·库特卜·穆尔克自立（1512年）起：') + '征服泰伦加纳及象王之地，库里为贾姆希德所弑（1543年）及贾姆希德卒后之内战，至易卜拉欣即位（1550年）止。',
       JG(104.088, 1540, GG, '1521–1571', 2.6),
       CC(AGR, g('B', 'Conquered Telingana and the Gajapati lands to the coast.', '征服泰伦加纳与象王之地直至沿海。'), g('B', 'Persianate Shia court at Golconda.', '戈尔康达之波斯式什叶派宫廷。'), T_GUN, IQ, SC)),
    X3(1550, 1580, 'Ibrahim Qutb Shah', '易卜拉欣·库特卜沙', 'From Ibrahim\'s accession (1550): the victory of Talikota (1565), the conquest of Rajahmundry (1572) and the Telugu poets at court, until his death (1580).',
       '自易卜拉欣即位（1550年）起：塔利科塔之胜（1565年），征服拉贾蒙德里（1572年）及宫廷之泰卢固诗人，至其卒（1580年）止。',
       JG(114.003, 1575, GG, '1572–1611', 3.45),
       CC(g('B', 'Diamond mines and Godavari–Krishna textiles.', '钻石矿与戈达瓦里—克里希纳纺织。'), g('B', 'Shared Talikota; conquered Rajahmundry (1572).', '分享塔利科塔之胜；征服拉贾蒙德里（1572年）。'), g('B', 'Patronage of Telugu poets.', '护持泰卢固诗人。'), T_GUN, IQ, SC)),
    X3(1580, 1626, 'Muhammad Quli and Sultan Muhammad', '穆罕默德·库利与苏丹·穆罕默德', 'From Muhammad Quli\'s accession (1580): the foundation of Hyderabad and the Charminar (1591), Telugu edicts beside Persian, the Dutch and English factories at Masulipatnam, until Sultan Muhammad\'s death (1626).',
       '自穆罕默德·库利即位（1580年）起：建海得拉巴与查米纳尔（1591年），泰卢固语敕令与波斯语并行，荷兰与英国于默苏利珀德姆设商馆，至苏丹·穆罕默德卒（1626年）止。',
       JG(169.244, 1615, GG, '1612–1639', 4.8),
       CC(g('A', 'World centre of the diamond trade; Masulipatnam textiles exported to Asia and Europe.', '世界钻石贸易中心；默苏利珀德姆纺织品销往亚洲与欧洲。'), g('C', 'Held its own against Bijapur and the Mughals.', '与比贾布尔及莫卧儿相持自保。'),
          g('B', 'Charminar, Hyderabad and Dakhni poetry of Muhammad Quli.', '查米纳尔、海得拉巴及穆罕默德·库利之德干语诗。'), T_GUN, IQ, g('B', 'Prosperous Hyderabad; famine elsewhere.', '海得拉巴富庶；他处有饥荒。'))),
    X3(1626, 1672, 'Abdullah Qutb Shah', '阿卜杜拉·库特卜沙', 'From Abdullah\'s accession (1626): the Deed of Submission to Shah Jahan (1636), the conquests in the Carnatic under Mir Jumla, Aurangzeb\'s attack on Hyderabad (1656), until Abdullah\'s death (1672).',
       '自阿卜杜拉即位（1626年）起：向沙贾汗递交臣服书（1636年），米尔·朱木拉征卡纳蒂克，奥朗则布攻海得拉巴（1656年），至阿卜杜拉卒（1672年）止。',
       JG(203.522, 1650, GG, '1640–1658', 5.7),
       CC(g('A', 'Peak of the diamond and textile trade (1620s–1630s).', '钻石与纺织贸易鼎盛（1620—1630年代）。'), g('C', 'Conquests in the Carnatic, but submitted to the Mughals.', '征服卡纳蒂克，然臣服莫卧儿。'), g('B', 'Qutb Shahi tombs and Telugu letters.', '库特卜沙陵墓与泰卢固文学。'), T_GUN, IQ, SC)),
    X3(1672, 1687, 'Abul Hasan Qutb Shah', '阿布·哈桑·库特卜沙', 'From Abul Hasan\'s accession (1672): the ministry of Madanna and Akkanna, the alliance with Shivaji (1677), until Aurangzeb\'s siege and capture of Golconda (1687).',
       '自阿布·哈桑即位（1672年）起：马丹纳与阿卡纳执政，与希瓦吉结盟（1677年），至奥朗则布围攻并攻取戈尔康达（1687年）止。',
       JG(189.89, 1680, GG, '1677–1682', 5.3),
       CC(g('B', 'Diamond trade continued under Madanna.', '马丹纳时钻石贸易延续。'), g('D', 'Conquered by the Mughals (1687).', '为莫卧儿所征服（1687年）。'), g('B', 'Telugu devotional poetry (Ramadasu).', '泰卢固虔信诗（拉马达苏）。'), T_GUN,
          g('B', 'Brahmin ministers ran an effective revenue system.', '婆罗门大臣主持有效之税收制度。'), SC))]

# --- Gajapati Empire (no Cliopatria polygon)
GP = [
    X3(1435, 1467, 'Kapilendra Deva', '迦毗楞陀罗提婆', 'From Kapilendra\'s coronation (1435): the suppression of the rebel vassals (by 1440), the wars with Jaunpur, Bengal and the Bahmanis and the conquest of the coast from the Ganges to the Kaveri, until his death (1466–1467).',
       '自迦毗楞陀罗加冕（1435年）起：平定叛乱藩属（至1440年），与江布尔、孟加拉及巴赫曼尼之战，征服自恒河至高韦里河之沿海，至其卒（1466—1467年）止。',
       J(240, 1460, 'Odisha with the coast from the lower Ganges to the Kaveri', '奥里萨并自恒河下游至高韦里河之沿海', 6.1),
       CC(g('B', 'Reduced taxes; temple economy of Puri and coastal trade.', '减税；普里神庙经济与沿海贸易。'), g('A', 'Campaigns from Bengal to Tiruchirappalli; took Rajahmundry and Kondavidu.', '自孟加拉至蒂鲁吉拉帕利征战；取拉贾蒙德里与孔达维杜。'),
          g('B', 'Odia literature (Sarala Das) and the Jagannath cult.', '奥里亚文学（萨拉拉·达斯）与贾甘纳特崇拜。'), T_STD, g('B', 'Military state with feudatories bound to supply troops.', '军事国家，藩属须提供兵员。'), SC)),
    X3(1467, 1497, 'Purushottama Deva', '补卢沙郁多摩提婆', 'From Purushottama\'s succession (1467): the civil war with Hamvira, backed by the Bahmanis (to 1472), the recovery of the Godavari–Krishna doab after Muhammad III\'s death, until Purushottama\'s death (1497).',
       '自补卢沙郁多摩继位（1467年）起：与巴赫曼尼支持之哈姆维拉之内战（至1472年），穆罕默德三世卒后收复戈达瓦里—克里希纳河间地，至补卢沙郁多摩卒（1497年）止。',
       J(190, 1490, 'Odisha and the coast to the Krishna', '奥里萨及至克里希纳河之沿海', 4.75),
       CC(g('B', 'Temple economy and coastal trade.', '神庙经济与沿海贸易。'), g('B', 'Won the civil war and recovered the doab.', '赢得内战并收复河间地。'), g('B', 'Jagannath temple patronage and Odia poetry.', '护持贾甘纳特神庙与奥里亚诗。'), T_STD,
          g('B', 'Feudal military state; succession contested.', '封建军事国家；继承有争。'), SC)),
    X3(1497, 1541, 'Prataparudra Deva', '钵罗多波楼陀罗提婆', 'From Prataparudra\'s accession (1497): Chaitanya at Puri, the losses to Krishnadevaraya (1513–1519) and to Golconda, ' + ('until Govinda Vidyadhara murdered his sons and took the throne (1541).' if A6 else 'and his sons Kalua and Kakharua, until Govinda Vidyadhara murdered them (1541).'),
       '自钵罗多波楼陀罗即位（1497年）起：柴坦尼亚在普里，失地于克里希纳提婆罗阇（1513—1519年）与戈尔康达，' + ('至戈文达·维迪亚达拉弑其诸子夺位（1541年）止。' if A6 else '及其子迦卢阿与迦佉卢阿，至戈文达·维迪亚达拉弑之（1541年）止。'),
       J(160, 1505, 'Odisha and the coast to the Godavari', '奥里萨及至戈达瓦里河之沿海', 4.1),
       CC(g('B', 'Prosperous temple towns; trade at the ports.', '神庙城镇富庶；港口贸易。'), g('C', 'Lost the south to Vijayanagara and Golconda.', '南方失于毗奢耶那伽罗与戈尔康达。'),
          g('A', 'Chaitanya\'s Gaudiya Vaishnavism spread from Puri across eastern India.', '柴坦尼亚之高迪亚毗湿奴派自普里传遍东印度。'), T_STD, g('B', 'Feudal state; the king withdrew into devotion.', '封建国家；君主潜心宗教。'), SC))]
if A6:
    GP.append(X3(1541, 1560, 'Bhoi kings', '博伊诸王', 'From Govinda Vidyadhara\'s seizure of the throne (1541): his wars with Golconda and the rebel provinces, Chakrapratapa, Narasimha Jena and Raghuram Chhotaray, until Mukunda Deva took the throne (1560).',
                 '自戈文达·维迪亚达拉夺位（1541年）起：其与戈尔康达及叛乱诸省之战，查克拉普拉塔帕、那罗僧诃·杰纳与拉古拉姆·乔塔赖，至穆昆达·提婆夺位（1560年）止。',
                 J(130, 1550, 'Odisha from the Ganges delta to the Godavari, with rebellious provinces', '自恒河三角洲至戈达瓦里河之奥里萨，诸省叛乱', 3.5),
                 CC(AGR, g('C', 'Defended Odisha against Golconda and Bengal.', '抵御戈尔康达与孟加拉保卫奥里萨。'), ORD, T_STD, g('D', 'Regicide and parricide; a puppet king.', '弑君与弑父；傀儡君主。'), SC)))
    GP.append(X3(1560, 1568, 'Mukunda Deva', '穆昆达·提婆', SHORT_H[0] + 'From Mukunda Deva\'s seizure of the throne (1560): the alliance with Akbar, the repulse of Bengal (1560) and the forts at Raibania, until the Karrani invasion and his death at Gohiritikiri (1568).',
                 SHORT_H[1] + '自穆昆达·提婆夺位（1560年）起：与阿克巴结盟，击退孟加拉（1560年）及筑莱巴尼亚诸堡，至卡拉尼入侵、其殁于戈希里提基里（1568年）止。',
                 J(125, 1565, 'Odisha from the Ganges delta to the Godavari', '自恒河三角洲至戈达瓦里河之奥里萨', 3.4),
                 CC(AGR, g('D', 'Overrun by the Karrani army under Kalapahad (1568).', '为卡拉帕哈德所率卡拉尼军攻陷（1568年）。'), ORD, T_STD, g('C', 'Usurper king facing a rebel feudatory.', '篡位之王面对叛乱藩属。'), SC)))
SPEC[GAJ] = GP

for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {
    RED: [(J(45, 1350, 'coastal Andhra between the Krishna and the Godavari with Addanki, Kondavidu and Srisailam', '克里希纳河与戈达瓦里河之间之沿海安得拉，并阿丹基、孔达维杜与斯里赛拉姆', 1.35),
           CC(g('B', 'Customs lifted; Motupalli sea trade flourished.', '免关税；莫图帕利海上贸易繁荣。'), g('C', 'Drove out the Delhi garrisons; held the coast.', '逐德里驻军；守住沿海。'), g('B', 'Errana completed the Telugu Mahabharata at court.', '埃拉纳于宫廷完成泰卢固语《摩诃婆罗多》。'), T_STD, KG, SC)),
          (J(70, 1395, 'coastal Andhra from the Krishna to Simhachalam', '自克里希纳河至辛哈恰拉姆之沿海安得拉', 2.15),
           CC(g('B', 'Prosperous ports and temple towns.', '港口与神庙城镇富庶。'), g('B', 'Conquered the coast to Simhachalam.', '征服沿海至辛哈恰拉姆。'), g('B', 'Kumaragiri\'s court; Sanskrit and Telugu letters.', '鸠摩罗吉里之宫廷；梵语与泰卢固语文学。'), T_STD, KG, SC)),
          (J(40, 1410, 'the Kondavidu kingdom south of the Krishna', '克里希纳河以南之孔达维杜王国', 1.22),
           CC(AGR, g('C', 'Lost at Pangal (1419) and fell to Vijayanagara (1424).', '潘加尔败北（1419年），后亡于毗奢耶那伽罗（1424年）。'), g('B', 'Srinatha, the great Telugu poet, at Peda Komati Vema\'s court.', '泰卢固大诗人室利那陀在佩达·科马提·维马宫廷。'), T_STD, KG, g('C', 'Heavy taxes under Racha Vema.', '拉查·维马时赋税沉重。')))],
    MUS: [(J(60, 1350, 'eastern Telangana from Warangal with the Godavari hills', '以瓦朗加尔为中心之泰伦加纳东部及戈达瓦里山地', 1.27),
           CC(AGR, g('C', 'Took Warangal (1336) but lost Golconda to the Bahmanis.', '取瓦朗加尔（1336年），然失戈尔康达于巴赫曼尼。'), ORD, T_STD, g('C', 'A confederacy of nayakas around Kapaya.', '以卡帕亚为首之纳亚卡联盟。'), SC))],
    REC: [(J(45, 1400, 'Telangana from Rachakonda and Devarakonda to Warangal', '自拉查孔达与德瓦拉孔达至瓦朗加尔之泰伦加纳', 0.95),
           CC(AGR, g('C', 'Defeated Kapaya and the Reddis; won at Pangal (1419).', '败卡帕亚与雷迪；潘加尔获胜（1419年）。'), g('B', 'Sarvajna Singama\'s Sanskrit works on poetics and drama.', '萨尔瓦吉尼亚·辛加马之梵语诗学与戏剧著作。'), T_STD, KG, SC)),
          (J(40, 1425, 'Telangana around Rachakonda and Devarakonda', '拉查孔达与德瓦拉孔达周围之泰伦加纳', 0.82),
           CC(AGR, g('D', 'Lost Warangal and Rachakonda to the Bahmanis.', '瓦朗加尔与拉查孔达失于巴赫曼尼。'), ORD, T_STD, KG, SC))]
          + ([] if A9 else [(J(15, 1450, 'the Devarakonda country', '德瓦拉孔达地区', 0.3), CC(AGR, g('D', 'A small Gajapati tributary, conquered c. 1475.', '象王之小属国，约1475年被征服。'), ORD, T_STD, KG, SC))])}
if RAJ:
    ADDSPEC[RAJ] = [(J(25, 1410, 'the Godavari delta and the coast to Simhachalam', '戈达瓦里三角洲与至辛哈恰拉姆之沿海', 0.78),
                     CC(AGR, g('C', 'Fought Kondavidu and the Eruva chiefs; Kataya Vema killed (1414).', '与孔达维杜及埃鲁瓦首领交战；卡塔亚·维马战死（1414年）。'), g('B', 'Kataya Vema\'s Sanskrit commentaries; Srinatha at court.', '卡塔亚·维马之梵语注疏；室利那陀在朝。'), T_STD, KG, SC)),
                    (J(22, 1435, 'the Godavari delta around Rajahmundry', '拉贾蒙德里周围之戈达瓦里三角洲', 0.7),
                     CC(AGR, g('C', 'Held the delta with Vijayanagara\'s help until 1448.', '借毗奢耶那伽罗之助守三角洲至1448年。'), ORD, T_STD, KG, SC))]
if KHU:
    ADDSPEC[KHU] = [(J(20, 1580, 'Khurda and Puri, from the Mahanadi to Khimidi', '库尔达与普里，自默哈讷迪河至基米迪', 0.6),
                     CC(AGR, g('C', 'Fought the Afghans with Mughal help.', '借莫卧儿之助抗阿富汗人。'), g('B', 'Restored the Jagannath cult at Puri.', '于普里恢复贾甘纳特崇拜。'), T_STD, KG, SC))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=W if v[3] == W else 'enwiki;cliopatria')
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(int(x['ruler_id'][1:]) for x in d.t['rulers'])
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S164)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
SUL, SHAH, RAJA, MRJ, MRD, GJP, NAY, RUL, RGT = ('title.sultan', 'title.shah', 'title.raja', 'title.maharaja', 'title.maharajadhiraja', 'title.gajapati',
                                                 'title.nayak', 'title.ruler', 'title.regent_shezheng')
EFF = 'effective_ruler'

# Madurai Sultanate (enwiki "Madurai Sultanate", list of sultans; coins)
LMD = ('enwiki "Madurai Sultanate"', '英文维基“马杜赖苏丹国”')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R013144', 'Jalal al-Din Ahsan Shah', '贾拉勒丁·阿赫桑沙', 1335, 1339, 'Jalaluddin Ahsan Khan; declared independence; murdered by his nobles (1339 or 1340)', '贾拉鲁丁·阿赫桑汗；宣布独立；为部下所弑（1339或1340年）', 'Jalaluddin Ahsan Khan'),
        ('R013145', 'Ala al-Din Udauji Shah', '阿拉丁·乌道吉沙', 1339, 1339, '', '', ''),
        ('R013146', 'Qutb al-Din Firuz Shah', '古特卜丁·菲鲁兹沙', 1339, 1340, 'son-in-law of Udauji; killed within forty days', '乌道吉之婿；四十日内被杀', ''),
        ('R013147', 'Ghiyas al-Din Muhammad Damghani', '吉亚斯丁·穆罕默德·达姆加尼', 1340, 1344, 'killed Vira Ballala III (1343); host of Ibn Battuta', '杀维拉·巴拉拉三世（1343年）；款待伊本·白图泰', ''),
        ('R013148', 'Nasir al-Din Mahmud Damghan Shah', '纳西尔丁·马哈茂德·达姆甘沙', 1344, 1345, 'nephew of Ghiyas al-Din; killed after purges (end disputed; no coins 1345–1356)', '吉亚斯丁之侄；清洗后被杀（终年有争议；1345—1356年无钱币）', 'Nadir-ud-Din Mahmud Damghani'),
        ('R013149', 'Shams al-Din Adil Shah', '沙姆斯丁·阿迪尔沙', 1356, 1358, 'coins from 1358', '钱币始于1358年', ''),
        ('R013150', 'Fakhr al-Din Mubarak Shah', '法赫鲁丁·穆巴拉克沙', 1358, 1368, '', '', ''),
        ('R013151', 'Ala al-Din Sikandar Shah', '阿拉丁·西坎达尔沙', 1368, 1378, 'killed in battle by the Vijayanagara forces (1378)', '为毗奢耶那伽罗军战死（1378年）', '')]:
    R(MAD, rid, en, zh, s, e, SUL, lst=LMD, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh if ae else '', cert='disputed' if rid in ('R013148', 'R013149') else 'probable')

# Vijayanagara Empire (enwiki "List of Vijayanagara emperors")
LVJ = ('enwiki "List of Vijayanagara emperors"', '英文维基“毗奢耶那伽罗皇帝列表”')
R(VIJ, 'R013201', 'Harihara I', '诃里诃罗一世', VIJ_S, 1355, MRD, lst=LVJ, sp='circa' if A2 else 'exact', x_en='founder; reigned from 18 April 1336 by tradition' + ('; counted from 1346 here (S164 D2 a)' if A2 else '') + '; died 20 November 1355', x_zh='开国者；传统上自1336年4月18日在位' + ('；此处自1346年起计（S164 D2 a）' if A2 else '') + '；1355年11月20日卒', src='enwiki;chi3_south')
for rid, en, zh, s, e, xe, xz, ce in [
        ('R013202', 'Bukka Raya I', '布卡罗阇一世', 1356, 1377, 'conquered the Madurai Sultanate through Kumara Kampana', '经鸠摩罗·甘帕那征服马杜赖苏丹国', 'probable'),
        ('R013203', 'Harihara II', '诃里诃罗二世', 1377, 1404, '', '', 'probable'),
        ('R013204', 'Virupaksha Raya', '毗卢波乞叉罗阇', 1404, 1405, '', '', 'probable'),
        ('R013205', 'Bukka Raya II', '布卡罗阇二世', 1405, 1406, 'some lists from 27 July 1404', '或作自1404年7月27日', 'disputed'),
        ('R013206', 'Deva Raya I', '提婆罗阇一世', 1406, 1422, 'to 25 February 1423 in some lists', '或作至1423年2月25日', 'probable'),
        ('R013207', 'Ramachandra Raya', '罗摩旃陀罗罗阇', 1422, 1422, '1423 in some lists', '或作1423年', 'disputed'),
        ('R013208', 'Vira Vijaya Bukka Raya', '毗罗毗阇耶布卡罗阇', 1422, 1424, '', '', 'disputed'),
        ('R013209', 'Deva Raya II', '提婆罗阇二世', 1424, 1446, 'from 10 February 1423 in some lists; died 24 May 1446', '或作自1423年2月10日；1446年5月24日卒', 'probable'),
        ('R013210', 'Mallikarjuna Raya', '摩里迦尔周那罗阇', 1446, 1465, '', '', 'probable'),
        ('R013211', 'Virupaksha Raya II', '毗卢波乞叉罗阇二世', 1465, 1485, 'deposed 1485 (CHI III: 1487)', '1485年被废（《剑桥印度史》第三卷作1487年）', 'probable'),
        ('R013212', 'Praudha Raya', '钵罗陀罗阇', 1485, 1485, '', '', 'probable')]:
    R(VIJ, rid, en, zh, s, e, MRD, lst=LVJ, x_en=xe, x_zh=xz, cert=ce)
for rid, en, zh, s, e, ti, ro, xe, xz, ae in [
        ('R013213', 'Saluva Narasimha Deva Raya', '萨卢瓦·那罗僧诃提婆罗阇', 1485, 1491, MRD, 'monarch', 'general of the Sangamas; seized the throne (the first usurpation)', '桑伽马之将领；夺位（首次篡位）', ''),
        ('R013214', 'Thimma Bhupala', '提摩婆波罗', 1491, 1491, MRD, 'monarch', 'son of Saluva Narasimha; murdered', '萨卢瓦·那罗僧诃之子；遇害', ''),
        ('R013216', 'Narasimha Raya II', '那罗僧诃罗阇二世', 1491, 1505, MRD, 'monarch', 'Immadi Narasimha; killed by Vira Narasimha', '伊马迪·那罗僧诃；为维拉·那罗僧诃所杀', 'Immadi Narasimha'),
        ('R013215', 'Tuluva Narasa Nayaka', '图卢瓦·那罗沙·纳亚卡', 1491, 1503, MRD, EFF, 'regent for the Saluva princes; died 1503 (CHI III: 1505)', '萨卢瓦王子之摄政；1503年卒（《剑桥印度史》第三卷作1505年）', ''),
        ('R013217', 'Vira Narasimha Raya', '维拉·那罗僧诃罗阇', 1505, 1509, MRD, 'monarch', 'son of Narasa Nayaka; regent from 1503, king from 1505 (Tuluva dynasty)', '那罗沙·纳亚卡之子；1503年起摄政，1505年称王（图卢瓦王朝）', 'Viranarasimha Raya'),
        ('R013218', 'Krishnadevaraya', '克里希纳提婆罗阇', 1509, 1529, MRD, 'monarch', 'acceded 26 July 1509; Raichur (1520); died 17 October 1529', '1509年7月26日即位；赖丘尔之战（1520年）；1529年10月17日卒', 'Krishna Deva Raya'),
        ('R013219', 'Achyuta Deva Raya', '阿遮多提婆罗阇', 1529, 1542, MRD, 'monarch', '', '', ''),
        ('R013220', 'Venkata I', '文卡塔一世', 1542, 1543, MRD, 'monarch', 'boy king, killed by his regent Salakaraju Tirumala (January 1543)', '幼主，为摄政萨拉卡拉朱·提卢摩罗所杀（1543年1月）', '')]:
    R(VIJ, rid, en, zh, s, e, ti, ro, lst=LVJ, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh if ae else '', src='enwiki;chi3_south')
R(VIJ, None, 'Salakaraju Tirumala', '萨拉卡拉朱·提卢摩罗', 1542, 1543, MRD, 'monarch', lst=LVJ, cert='disputed', x_en='regent for Venkata I, crowned himself and called in Bijapur; killed by Rama Raya at the Tungabhadra (1543)', x_zh='文卡塔一世之摄政，自立为王并引比贾布尔入援；为罗摩罗阇败杀于通加巴德拉河（1543年）')
R(VIJ, 'R013222', 'Sadasiva Raya', '萨陀湿婆罗阇', 1543, 1570, MRD, lst=LVJ, x_en='placed on the throne by Rama Raya after the civil war (1543; 1542 in the list); a captive king', x_zh='内战后由罗摩罗阇立为王（1543年；列表作1542年）；被拘禁之君')
R(VIJ, 'R013221', 'Aliya Rama Raya', '阿利耶·罗摩罗阇', 1543, 1565, MRD, EFF, lst=LVJ, x_en='son-in-law of Krishnadevaraya, de facto ruler; beheaded at Talikota (23 January 1565)', x_zh='克里希纳提婆罗阇之婿，实际统治者；于塔利科塔被斩（1565年1月23日）', alt_en='Rama Raya', alt_zh='罗摩罗阇')
R(VIJ, None, 'Tirumala Deva Raya', '提卢摩罗提婆罗阇', 1565, 1570, MRD, EFF, lst=LVJ, x_en='brother of Rama Raya; regent for Sadasiva at Penukonda before taking the crown', x_zh='罗摩罗阇之弟；称王前于佩努孔达为萨陀湿婆摄政')
for rid, en, zh, s, e, xe, xz, ce in [
        ('R013223', 'Tirumala Deva Raya', '提卢摩罗提婆罗阇', 1570, 1572, 'crowned c. 1570 (Aravidu dynasty); abdicated 1572', '约1570年加冕（阿拉维杜王朝）；1572年退位', 'probable'),
        ('R013224', 'Sriranga I', '室利朗伽一世', 1572, 1586, '', '', 'probable'),
        ('R013225', 'Venkata II', '文卡塔二世', 1586, 1614, 'ruled from Chandragiri and Vellore; died mid-October 1614', '自钱德拉吉里与韦洛尔统治；1614年10月中卒', 'probable'),
        ('R013226', 'Sriranga II', '室利朗伽二世', 1614, 1615, 'murdered by Jagga Raya (February 1615)', '为贾加·罗阇所弑（1615年2月）', 'probable'),
        ('R013227', 'Rama Deva Raya', '罗摩提婆罗阇', 1617, 1632, 'raised by Yachama Nayaka; Toppur (1616) settled the civil war', '亚恰马·纳亚卡所立；托普尔之战（1616年）结束内战', 'probable'),
        ('R013228', 'Venkata III', '文卡塔三世', 1632, 1642, '', '', 'probable'),
        ('R013229', 'Sriranga III', '室利朗伽三世', 1642, 1646, 'lost Vellore and fled (1646); a fugitive until 1678', '失韦洛尔出逃（1646年）；流亡至1678年', 'probable')]:
    R(VIJ, rid, en, zh, s, e, MRD, lst=LVJ, x_en=xe, x_zh=xz, cert=ce)

# Bahmani Sultanate (enwiki "Bahmani Sultanate", list; CHI III ch. XV–XVI)
LBA = ('enwiki "Bahmani Sultanate"', '英文维基“巴赫曼尼苏丹国”')
if not A1:
    R(BAH, None, 'Nasir al-Din Ismail Shah', '纳西尔丁·伊斯梅尔沙', 1345, 1347, SUL, lst=LBA, sp='circa', cert='disputed', src='enwiki;chi3_deccan',
      x_en='Ismail Mukh, proclaimed by the rebel amirs at Daulatabad; resigned in favour of Hasan Gangu', x_zh='伊斯梅尔·穆赫，叛将于道拉塔巴德所立；让位于哈桑·甘古', alt_en='Ismail Mukh', alt_zh='伊斯梅尔·穆赫')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R013292', 'Ala al-Din Bahman Shah', '阿拉丁·巴赫曼沙', 1347, 1358, 'Hasan Gangu (Zafar Khan); crowned 3 August 1347; died 11 February 1358', '哈桑·甘古（扎法尔汗）；1347年8月3日加冕；1358年2月11日卒', 'Hasan Gangu'),
        ('R013293', 'Muhammad Shah I', '穆罕默德沙一世', 1358, 1375, 'sat on the turquoise throne (21 March 1365)', '登绿松石宝座（1365年3月21日）', ''),
        ('R013294', 'Mujahid Shah', '穆贾希德沙', 1375, 1378, 'murdered', '遇刺', ''),
        ('R013295', 'Daud Shah', '达乌德沙', 1378, 1378, 'murdered', '遇刺', ''),
        ('R013296', 'Muhammad Shah II', '穆罕默德沙二世', 1378, 1397, '', '', ''),
        ('R013297', 'Ghiyas al-Din Shah', '吉亚斯丁沙', 1397, 1397, 'blinded and deposed by Taghalchin', '为塔加尔钦所刺瞎并废黜', ''),
        ('R013298', 'Shams al-Din Shah', '沙姆斯丁沙', 1397, 1397, 'puppet of Taghalchin; deposed and blinded', '塔加尔钦之傀儡；被废并刺瞎', ''),
        ('R013299', 'Taj al-Din Firuz Shah', '塔吉丁·菲鲁兹沙', 1397, 1422, 'acceded 24 November 1397; abdicated in favour of his brother', '1397年11月24日即位；让位于其弟', 'Feroze Shah'),
        ('R013300', 'Ahmad Shah I Wali', '艾哈迈德沙一世·瓦利', 1422, 1436, 'took Warangal (1424); moved to Bidar (1429)', '取瓦朗加尔（1424年）；迁都比德尔（1429年）', ''),
        ('R013301', 'Ala al-Din Ahmad Shah II', '阿拉丁·艾哈迈德沙二世', 1436, 1458, '', '', ''),
        ('R013302', 'Humayun Shah', '胡马雍沙', 1458, 1461, '', '', ''),
        ('R013303', 'Nizam Shah', '尼扎姆沙', 1461, 1463, 'boy king under the queen mother and Mahmud Gawan', '幼主，由太后与马哈茂德·加万辅政', ''),
        ('R013304', 'Muhammad Shah III Lashkari', '穆罕默德沙三世·拉什卡里', 1463, 1482, 'executed Mahmud Gawan (5 April 1481)', '处死马哈茂德·加万（1481年4月5日）', ''),
        ('R013305', 'Mahmud Shah', '马哈茂德沙', 1482, 1518, 'the provinces became independent (1490); under the Barid regents; died 7 December 1518', '诸省独立（1490年）；受巴里德摄政控制；1518年12月7日卒', 'Mahmood Shah Bahmani II'),
        ('R013306', 'Ahmad Shah III', '艾哈迈德沙三世', 1518, 1520, 'puppet of Amir Barid (CHI III: died 1521)', '阿米尔·巴里德之傀儡（《剑桥印度史》第三卷：1521年卒）', ''),
        ('R013307', 'Ala al-Din Shah', '阿拉丁沙', 1520, 1522, 'deposed and killed after a plot against Amir Barid', '谋诛阿米尔·巴里德失败，被废并被杀', ''),
        ('R013308', 'Waliullah Shah', '瓦利乌拉沙', 1522, 1525, 'deposed and killed', '被废并被杀', ''),
        ('R013309', 'Kalimullah Shah', '卡利姆乌拉沙', 1525, 1527, 'fled from Bidar to Bijapur and Ahmadnagar (1527), where he died', '自比德尔出奔比贾布尔与艾哈迈德讷格尔（1527年），卒于彼', 'Kaleemullah Shah')]:
    R(BAH, rid, en, zh, s, e, SUL, lst=LBA, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh if ae else '', src='enwiki;chi3_deccan')
LBD = ('enwiki "Bidar Sultanate"', '英文维基“比德尔苏丹国”')
R(BAH, 'R014728', 'Qasim Barid I', '卡西姆·巴里德一世', 1492, 1504, RUL, EFF, lst=LBD, src='enwiki;chi3_deccan', x_en='mir jumla of Mahmud Shah, de facto ruler of the Bahmani state; died 1504', x_zh='马哈茂德沙之首相，巴赫曼尼国家之实际统治者；1504年卒')
R(BAH, 'R014729', 'Amir Barid I', '阿米尔·巴里德一世', 1504, 1527 if A3 else 1542, RUL, EFF, lst=LBD, src='enwiki;chi3_deccan',
  x_en='regent ruling through four puppet kings' + ('; ruled Bidar as an independent prince after 1527 (separate row)' if A3 else '; ruled without a king after Kalimullah\'s flight (1527); died 1542'), x_zh='借四名傀儡君主统治之摄政' + ('；1527年后以独立君主身份统治比德尔（另列一行）' if A3 else '；卡利姆乌拉出奔后无君而治（1527年）；1542年卒'), alt_en='Amir Ali Barid', alt_zh='阿米尔·阿里·巴里德')

# Khandesh Sultanate (enwiki "Farooqui dynasty")
LKH = ('enwiki "Farooqui dynasty"', '英文维基“法鲁基王朝”')
for rid, en, zh, s, e, xe, xz, ce in [
        ('R013659', 'Malik Raja', '马利克·拉贾', 1382, 1399, 'Malik Ahmad; died 19 April 1399', '马利克·艾哈迈德；1399年4月19日卒', 'probable'),
        ('R013660', 'Nasir Khan', '纳西尔汗', 1399, 1437, 'took Asirgarh and founded Burhanpur; died 18 September 1437', '取阿西尔格尔并建布尔汉布尔；1437年9月18日卒', 'probable'),
        ('R013661', 'Miran Adil Khan I', '米兰·阿迪尔汗一世', 1437, 1441, 'murdered 30 April 1441', '1441年4月30日遇刺', 'probable'),
        ('R013662', 'Miran Mubarak Khan I', '米兰·穆巴拉克汗一世', 1441, 1457, '', '', 'probable'),
        ('R013663', 'Miran Adil Khan II', '米兰·阿迪尔汗二世', 1457, 1501, 'died 28 September 1501 (Firishta: 1503)', '1501年9月28日卒（菲里什塔作1503年）', 'probable'),
        ('R013664', 'Daud Khan', '达乌德汗', 1501, 1508, '', '', 'probable'),
        ('R013665', 'Ghazni Khan', '加兹尼汗', 1508, 1508, 'poisoned after ten days', '十日后被毒杀', 'probable'),
        ('R013666', 'Alam Khan', '阿拉姆汗', 1508, 1509, 'raised by the nobles with Ahmadnagar and Berar; displaced by Gujarat\'s candidate', '贵族借艾哈迈德讷格尔与贝拉尔之助所立；为古吉拉特所立之人取代', 'disputed'),
        ('R013667', 'Miran Adil Khan III', '米兰·阿迪尔汗三世', 1509, 1520, 'installed by Mahmud Begada (1 April 1509), a prince of the house', '马哈茂德·贝加达所立（1509年4月1日），本家王子', 'probable'),
        ('R013668', 'Miran Muhammad Shah I', '米兰·穆罕默德沙一世', 1520, 1535, 'claimed the throne of Gujarat; died 4 May 1535; his son Raja was deposed by Mubarak', '争古吉拉特王位；1535年5月4日卒；其子拉贾为穆巴拉克所废', 'probable'),
        ('R013669', 'Miran Mubarak Khan II', '米兰·穆巴拉克汗二世', 1537, 1566, 'died 24 December 1566', '1566年12月24日卒', 'probable'),
        ('R013670', 'Miran Muhammad Shah II', '米兰·穆罕默德沙二世', 1566, 1576, '', '', 'probable'),
        ('R013671', 'Hasan Khan', '哈桑汗', 1576, 1576, 'minor, deposed by his uncle', '幼主，为其叔所废', 'probable')]:
    R(KHA, rid, en, zh, s, e, SUL, lst=LKH, x_en=xe, x_zh=xz, cert=ce, src='enwiki;chi3_deccan')
R(KHA, 'R013672', 'Raja Ali Khan', '拉贾·阿里汗', 1576, 1591 if A5 else 1597, SUL, lst=LKH, src='enwiki;chi3_deccan;eb1911_burhanpur',
  x_en='Miran Adil Shah IV; ' + ('a Mughal mansabdar from 1591 (dependency gap, R2 a); killed at Sonpet 5 February 1597' if A5 else 'accepted a Mughal mansab (1591); killed at Sonpet 5 February 1597'),
  x_zh='米兰·阿迪尔沙四世；' + ('1591年起为莫卧儿曼萨布达尔（依附中断，R2 a）；1597年2月5日于松佩特战死' if A5 else '接受莫卧儿曼萨布（1591年）；1597年2月5日于松佩特战死'), alt_en='Miran Adil Shah IV', alt_zh='米兰·阿迪尔沙四世')
R(KHA, 'R013673', 'Bahadur Shah', '巴哈杜尔沙', 1597, 1601, SUL, lst=LKH, src='enwiki;chi3_deccan', x_en='Qadir Khan; surrendered to Akbar (10 December 1600); Asirgarh fell 17 January 1601; died 1624', x_zh='卡迪尔汗；向阿克巴投降（1600年12月10日）；阿西尔格尔1601年1月17日陷落；1624年卒', alt_en='Qadir Khan', alt_zh='卡迪尔汗')

# Berar Sultanate (enwiki "Berar Sultanate")
LBE = ('enwiki "Berar Sultanate"', '英文维基“贝拉尔苏丹国”')
for rid, en, zh, s, e, ro, xe, xz in [
        ('R014678', 'Fathullah Imad-ul-Mulk', '法图拉·伊马德·穆尔克', 1490, 1504, 'monarch', 'a Kanarese Hindu by birth; proclaimed independence 1490', '生为卡纳达印度教徒；1490年宣布独立'),
        ('R014679', 'Ala al-Din Imad Shah', '阿拉丁·伊马德沙', 1504, 1529, 'monarch', '', ''),
        ('R014680', 'Darya Imad Shah', '达里亚·伊马德沙', 1529, 1562, 'monarch', '', ''),
        ('R014681', 'Burhan Imad Shah', '布尔汉·伊马德沙', 1562, 1568, 'monarch', 'deposed by his regent Tufal Khan (1568; EB 1911: 1561); killed in 1574', '为摄政图法尔汗所废（1568年；《大英百科全书》1911年版作1561年）；1574年被杀'),
        ('R014682', 'Tufal Khan', '图法尔汗', 1568, 1574, 'monarch', 'regent who usurped the rule (EB 1911: assumed the kingship); captured April 1574 and killed', '篡权之摄政（《大英百科全书》1911年版：自立为王）；1574年4月被擒处死')]:
    R(BER, rid, en, zh, s, e, SUL, ro, lst=LBE, x_en=xe, x_zh=xz, src='enwiki;eb1911_berar', alt_en='Aladdin Imad Shah' if rid == 'R014679' else ('Tufail Khan' if rid == 'R014682' else ''),
      alt_zh=zh if rid in ('R014679', 'R014682') else '', cert='disputed' if rid in ('R014681', 'R014682') else 'probable')

# Ahmadnagar Sultanate (enwiki "Ahmadnagar Sultanate")
LAH = ('enwiki "Ahmadnagar Sultanate"', '英文维基“艾哈迈德讷格尔苏丹国”')
for rid, en, zh, s, e, ro, xe, xz, ce in [
        ('R014683', 'Ahmad Nizam Shah I', '艾哈迈德·尼扎姆沙一世', 1490, 1510, 'monarch', 'declared independence 28 May 1490; founded Ahmadnagar (1494)', '1490年5月28日宣布独立；建艾哈迈德讷格尔（1494年）', 'probable'),
        ('R014684', 'Burhan Nizam Shah I', '布尔汉·尼扎姆沙一世', 1510, 1553, 'monarch', 'acceded aged seven; Shia convert', '七岁即位；改宗什叶派', 'probable'),
        ('R014685', 'Hussain Nizam Shah I', '侯赛因·尼扎姆沙一世', 1553, 1565, 'monarch', 'beheaded Rama Raya at Talikota', '于塔利科塔斩罗摩罗阇', 'probable'),
        ('R014686', 'Murtaza Nizam Shah I', '穆尔塔扎·尼扎姆沙一世', 1565, 1588, 'monarch', 'annexed Berar (1574); murdered by his son', '兼并贝拉尔（1574年）；为其子所弑', 'probable'),
        ('R014687', 'Hussain Nizam Shah II', '侯赛因·尼扎姆沙二世', 1588, 1589, 'monarch', 'Miran Hussain; deposed and killed', '米兰·侯赛因；被废并被杀', 'probable'),
        ('R014688', 'Ismail Nizam Shah', '伊斯梅尔·尼扎姆沙', 1589, 1591, 'monarch', 'raised by Jamal Khan; deposed by his father', '贾马尔汗所立；为其父所废', 'probable'),
        ('R014689', 'Burhan Nizam Shah II', '布尔汉·尼扎姆沙二世', 1591, 1595, 'monarch', '', '', 'probable'),
        ('R014690', 'Bahadur Nizam Shah', '巴哈杜尔·尼扎姆沙', 1596, 1600, 'monarch', 'infant king under Chand Bibi; captured by the Mughals (1600) and sent to Gwalior', '昌德·比比辅政之幼主；为莫卧儿所俘（1600年）并押往瓜廖尔', 'probable'),
        ('R014691', 'Ahmad Nizam Shah II', '艾哈迈德·尼扎姆沙二世', 1596, 1596, 'rival_claimant', 'rival claimant raised by a faction (Miyan Manju) during the Mughal siege', '莫卧儿围城时一派（米扬·曼朱）所立之对立君主', 'disputed'),
        ('R014692', 'Murtaza Nizam Shah II', '穆尔塔扎·尼扎姆沙二世', 1600, 1610, 'monarch', 'proclaimed at Paranda by Malik Ambar (1600); deposed 1610', '马利克·安巴尔于帕兰达拥立（1600年）；1610年被废', 'probable'),
        ('R014693', 'Burhan Nizam Shah III', '布尔汉·尼扎姆沙三世', 1610, 1631, 'monarch', 'murdered by Fath Khan', '为法特汗所弑', 'probable'),
        ('R014694', 'Hussain Nizam Shah III', '侯赛因·尼扎姆沙三世', 1631, 1633, 'monarch', 'surrendered with Daulatabad (1633) and imprisoned at Gwalior', '随道拉塔巴德投降（1633年），囚于瓜廖尔', 'probable'),
        ('R014695', 'Murtaza Nizam Shah III', '穆尔塔扎·尼扎姆沙三世', 1633, 1636, 'monarch', 'infant set up by Shahji with Bijapur\'s support', '沙赫吉借比贾布尔支持所立之幼主', 'probable')]:
    R(AHM, rid, en, zh, s, e, SUL, ro, lst=LAH, x_en=xe, x_zh=xz, cert=ce, src='enwiki;chi3_deccan')
R(AHM, None, 'Ibrahim Nizam Shah', '易卜拉欣·尼扎姆沙', 1595, 1595, SUL, lst=LAH, src='enwiki;chi3_deccan', cert='disputed', x_en='son of Burhan II; killed in battle with Bijapur after four months', x_zh='布尔汉二世之子；四个月后与比贾布尔交战阵亡')
R(AHM, None, 'Chand Bibi', '昌德·比比', 1596, 1599, RGT, 'regent', lst=LAH, src='enwiki;chi3_deccan', x_en='regent for Bahadur; defended Ahmadnagar (1595–1596); killed 1599 (1600 in some accounts)', x_zh='巴哈杜尔之摄政；守艾哈迈德讷格尔（1595—1596年）；1599年被杀（或作1600年）')
R(AHM, None, 'Malik Ambar', '马利克·安巴尔', 1600, 1626, RGT, EFF, lst=LAH, src='enwiki;chi3_deccan', x_en='Abyssinian peshwa and vakil-us-saltanat; de facto ruler; died May 1626', x_zh='阿比西尼亚裔首相（瓦基勒）；实际统治者；1626年5月卒')
R(AHM, None, 'Fath Khan', '法特汗', 1626, 1633, RGT, EFF, lst=LAH, src='enwiki;chi3_deccan', x_en='son of Malik Ambar; surrendered Daulatabad (1633)', x_zh='马利克·安巴尔之子；献道拉塔巴德（1633年）')
R(AHM, None, 'Shahji Bhonsle', '沙赫吉·蓬斯尔', 1633, 1636, RGT, 'regent', lst=LAH, src='enwiki;chi3_deccan', x_en='Maratha jagirdar and regent for Murtaza III; surrendered to Aurangzeb (1636)', x_zh='马拉塔领主，穆尔塔扎三世之摄政；降于奥朗则布（1636年）', alt_en='Shahaji', alt_zh='沙哈吉')

# Bijapur Sultanate (enwiki "Bijapur Sultanate")
LBJ = ('enwiki "Bijapur Sultanate"', '英文维基“比贾布尔苏丹国”')
for rid, en, zh, s, e, xe, xz in [
        ('R014696', 'Yusuf Adil Shah', '优素福·阿迪尔沙', 1490, 1510, 'independent at Bijapur 1490 (EB 1911: 1489); died 1510', '1490年于比贾布尔独立（《大英百科全书》1911年版作1489年）；1510年卒'),
        ('R014697', 'Ismail Adil Shah', '伊斯梅尔·阿迪尔沙', 1510, 1534, '', ''),
        ('R014698', 'Mallu Adil Shah', '马卢·阿迪尔沙', 1534, 1535, 'blinded and deposed', '被刺瞎并废黜'),
        ('R014699', 'Ibrahim Adil Shah I', '易卜拉欣·阿迪尔沙一世', 1535, 1558, '', ''),
        ('R014700', 'Ali Adil Shah I', '阿里·阿迪尔沙一世', 1558, 1580, 'died 9 April 1580', '1580年4月9日卒'),
        ('R014701', 'Ibrahim Adil Shah II', '易卜拉欣·阿迪尔沙二世', 1580, 1627, 'acceded aged nine; conquered Bidar (1619)', '九岁即位；征服比德尔（1619年）'),
        ('R014702', 'Muhammad Adil Shah', '穆罕默德·阿迪尔沙', 1627, 1656, 'Deed of Submission (1636); the Gol Gumbaz', '递交臣服书（1636年）；圆顶陵', ),
        ('R014703', 'Ali Adil Shah II', '阿里·阿迪尔沙二世', 1656, 1672, '', ''),
        ('R014704', 'Sikandar Adil Shah', '西坎达尔·阿迪尔沙', 1672, 1686, 'surrendered to Aurangzeb (12 September 1686)', '降于奥朗则布（1686年9月12日）')]:
    R(BIJ, rid, en, zh, s, e, SUL, lst=LBJ, x_en=xe, x_zh=xz, src='enwiki;chi3_deccan;eb1911_bijapur', alt_en='Mohammed Adil Shah' if rid == 'R014702' else '', alt_zh=zh if rid == 'R014702' else '')

# Bidar Sultanate (enwiki "Bidar Sultanate")
if A3:
    R(BID, None, 'Amir Barid I', '阿米尔·巴里德一世', 1527, 1542, RUL, EFF, lst=LBD, src='enwiki;chi3_deccan', x_en='ruled Bidar after Kalimullah\'s flight without a royal title; died 1542', x_zh='卡利姆乌拉出奔后无王号统治比德尔；1542年卒', alt_en='Amir Ali Barid', alt_zh='阿米尔·阿里·巴里德')
for rid, en, zh, s, e, xe, xz in [
        ('R014730', 'Ali Barid Shah I', '阿里·巴里德沙一世', 1542, 1580, 'first to take the royal title (1542); died 1580 (CHI III: 1579)', '首位称王者（1542年）；1580年卒（《剑桥印度史》第三卷作1579年）'),
        ('R014731', 'Ibrahim Barid Shah', '易卜拉欣·巴里德沙', 1580, 1587, '', ''),
        ('R014732', 'Qasim Barid Shah II', '卡西姆·巴里德沙二世', 1587, 1591, '', ''),
        ('R014733', 'Ali Barid Shah II', '阿里·巴里德沙二世', 1591, 1591, 'infant, dethroned by Amir Barid II', '幼主，为阿米尔·巴里德二世所废'),
        ('R014734', 'Amir Barid Shah II', '阿米尔·巴里德沙二世', 1591, 1601, 'overthrown by Mirza Ali Barid', '为米尔扎·阿里·巴里德所推翻'),
        ('R014735', 'Mirza Ali Barid Shah III', '米尔扎·阿里·巴里德沙三世', 1601, 1609, '', ''),
        ('R014736', 'Amir Barid Shah III', '阿米尔·巴里德沙三世', 1609, 1619, 'defeated by Ibrahim Adil Shah II and taken to Bijapur (1619)', '为易卜拉欣·阿迪尔沙二世所败并押往比贾布尔（1619年）')]:
    R(BID, rid, en, zh, s, e, SUL, lst=LBD, x_en=xe, x_zh=xz, src='enwiki;chi3_deccan')

# Golconda Sultanate (enwiki "Golconda Sultanate", list of rulers)
LGO = ('enwiki "Golconda Sultanate"', '英文维基“戈尔康达苏丹国”')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R015135', 'Sultan Quli Qutb-ul-Mulk', '苏丹·库里·库特卜·穆尔克', GOL_S, 1543, ('independent from 7 December 1518' if A4 else 'independent from 1512 (CHI III, EB 1911)') + '; took no royal title; murdered by Jamshid (2/3 September 1543)', ('1518年12月7日起独立' if A4 else '1512年起独立（《剑桥印度史》第三卷、《大英百科全书》1911年版）') + '；未称王；为贾姆希德所弑（1543年9月2/3日）', 'Quli Qutb Shah'),
        ('R015136', 'Jamsheed Quli Qutb Shah', '贾姆希德·库利·库特卜沙', 1543, 1550, 'died 22 January 1550', '1550年1月22日卒', ''),
        ('R015137', 'Subhan Quli Qutb Shah', '苏班·库利·库特卜沙', 1550, 1550, 'infant, deposed by his uncle Ibrahim (28 October 1550 in CHI III)', '幼主，为其叔易卜拉欣所废（《剑桥印度史》第三卷作1550年10月28日）', ''),
        ('R015138', 'Ibrahim Quli Qutb Shah', '易卜拉欣·库利·库特卜沙', 1550, 1580, 'died 5 June 1580', '1580年6月5日卒', ''),
        ('R015139', 'Muhammad Quli Qutb Shah', '穆罕默德·库利·库特卜沙', 1580, 1612, 'founded Hyderabad (1591)', '建海得拉巴（1591年）', ''),
        ('R015140', 'Sultan Muhammad Qutb Shah', '苏丹·穆罕默德·库特卜沙', 1612, 1626, '', '', ''),
        ('R015141', 'Abdullah Qutb Shah', '阿卜杜拉·库特卜沙', 1626, 1672, 'Deed of Submission (1636); died 21 April 1672', '递交臣服书（1636年）；1672年4月21日卒', ''),
        ('R015142', 'Abul Hasan Qutb Shah', '阿布·哈桑·库特卜沙', 1672, 1687, 'Tana Shah; imprisoned at Daulatabad after the fall of Golconda (22 September 1687)', '塔纳沙；戈尔康达陷落（1687年9月22日）后囚于道拉塔巴德', 'Tana Shah')]:
    R(GOL, rid, en, zh, s, e, SUL, lst=LGO, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=('库里·库特卜沙' if rid == 'R015135' else ('塔纳沙' if ae else '')), src='enwiki;chi3_deccan')

# Gajapati Empire (enwiki "Gajapati Empire" and "Bhoi dynasty")
LGJ = ('enwiki "Gajapati Empire"', '英文维基“象王帝国”')
for rid, en, zh, s, e, xe, xz in [
        ('R014185', 'Kapilendra Deva', '迦毗楞陀罗提婆', 1435, 1466, 'crowned 29 June 1435 (seized power 1434); died 25 November 1466', '1435年6月29日加冕（1434年夺权）；1466年11月25日卒'),
        ('R014186', 'Purushottama Deva', '补卢沙郁多摩提婆', 1467, 1497, 'chosen by his father; fought his brother Hamvira', '父命所立；与其兄哈姆维拉交战'),
        ('R014187', 'Prataparudra Deva', '钵罗多波楼陀罗提婆', 1497, 1540, 'patron of Chaitanya', '柴坦尼亚之护持者'),
        ('R014188', 'Kalua Deva', '迦卢阿提婆', 1540, 1541, 'murdered by Govinda Vidyadhara', '为戈文达·维迪亚达拉所弑'),
        ('R014189', 'Kakharua Deva', '迦佉卢阿提婆', 1541, 1541, 'murdered by Govinda Vidyadhara', '为戈文达·维迪亚达拉所弑')]:
    R(GAJ, rid, en, zh, s, e, GJP, lst=LGJ, x_en=xe, x_zh=xz, src='enwiki;chi3_south')
R(GAJ, None, 'Hamvira Deva', '哈姆维拉提婆', 1467, 1472, GJP, 'rival_claimant', lst=('enwiki "Kapilendra Deva"; "East Godavari district"', '英文维基“迦毗楞陀罗提婆”“东戈达瓦里县”'), sp='circa', ep='circa', cert='disputed',
  x_en='elder son of Kapilendra; held the throne for a time with Bahmani help', x_zh='迦毗楞陀罗之长子；借巴赫曼尼之助一度据位')
if A6:
    LBH = ('enwiki "Bhoi dynasty"; "Mukunda Deva"', '英文维基“博伊王朝”“穆昆达·提婆”')
    for en, zh, s, e, xe, xz in [
            ('Govinda Vidyadhara', '戈文达·维迪亚达拉', 1541, 1548, 'minister who murdered Prataparudra\'s sons; founder of the Bhoi house', '弑钵罗多波楼陀罗诸子之大臣；博伊家族之祖'),
            ('Chakrapratapa', '查克拉普拉塔帕', 1548, 1557, 'killed by his son', '为其子所杀'),
            ('Narasimha Ray Jena', '那罗僧诃·赖·杰纳', 1557, 1558, 'killed by Mukunda Deva', '为穆昆达·提婆所杀'),
            ('Raghuram Ray Chhotaray', '拉古拉姆·赖·乔塔赖', 1558, 1560, 'puppet of Mukunda Deva, who killed him', '穆昆达·提婆之傀儡，后为其所杀'),
            ('Mukunda Deva', '穆昆达·提婆', 1560, 1568, 'Telinga Mukunda Harichandana (1559 in some lists); killed at Gohiritikiri (1568)', '特林加·穆昆达·哈里昌达纳（或作1559年）；殁于戈希里提基里（1568年）')]:
        R(GAJ, None, en, zh, s, e, GJP, lst=LBH, x_en=xe, x_zh=xz, cert='probable' if en != 'Mukunda Deva' else 'disputed', alt_en='Mukunda Harichandana' if en == 'Mukunda Deva' else '', alt_zh='穆昆达·哈里昌达纳' if en == 'Mukunda Deva' else '')

# Adds
LRD = ('enwiki "Reddi Kingdom" (list of kings, after Durga Prasad 1988)', '英文维基“雷迪王国”（王表，据杜尔迦·普拉萨德1988年）')
for en, zh, s, e, xe, xz, sp in [
        ('Prolaya Vema Reddi', '普罗拉亚·维马·雷迪', 1325, 1353, 'founder at Addanki; patron of Errana', '于阿丹基开国；埃拉纳之护持者', 'circa'),
        ('Anavota Reddi', '阿那沃塔·雷迪', 1353, 1364, 'moved the capital to Kondavidu; lifted customs duties', '迁都孔达维杜；免关税', 'exact'),
        ('Anavema Reddi', '阿那维马·雷迪', 1364, 1386, '', '', 'exact'),
        ('Kumaragiri Reddi', '鸠摩罗吉里·雷迪', 1386, 1402, 'conquered the coast to Simhachalam; author of works on dance', '征服沿海至辛哈恰拉姆；著有舞蹈论著', 'exact'),
        ('Peda Komati Vema Reddi', '佩达·科马提·维马·雷迪', 1402, 1420, 'seized the throne; patron of Srinatha', '夺位；室利那陀之护持者', 'exact'),
        ('Racha Vema Reddi', '拉查·维马·雷迪', 1420, 1424, 'defeated by Vijayanagara (1424)', '为毗奢耶那伽罗所败（1424年）', 'exact')]:
    R(RED, None, en, zh, s, e, RAJA, lst=LRD, sp=sp, cert='disputed')
if RAJ:
    LRJ = ('enwiki "Reddi Kingdom"; "East Godavari district"', '英文维基“雷迪王国”“东戈达瓦里县”')
    R(RAJ, None, 'Kataya Vema Reddi', '卡塔亚·维马·雷迪', 1402, 1414, RAJA, lst=LRJ, sp='circa', cert='disputed', x_en='governor of the eastern province from 1395; killed in battle with Annadeva Choda', x_zh='1395年起治东部辖区；与安纳提婆·朱罗交战阵亡')
    R(RAJ, None, 'Kumaragiri Reddi', '鸠摩罗吉里·雷迪', 1414, '', RAJA, lst=LRJ, cert='disputed', x_en='son of Kataya Vema, under Allada Reddi\'s regency; died young', x_zh='卡塔亚·维马之子，由阿拉达·雷迪摄政；早卒')
    R(RAJ, None, 'Allada Reddi', '阿拉达·雷迪', 1414, 1423, RAJA, EFF, lst=LRJ, cert='disputed', x_en='regent and then ruler (died 1420 in some accounts)', x_zh='摄政，后为统治者（或作1420年卒）')
    R(RAJ, None, 'Virabhadra Reddi', '毗罗跋陀罗·雷迪', 1423, 1448, RAJA, lst=LRJ, cert='disputed', ep='circa', x_en='son of Allada; under Vijayanagara overlordship from 1423; lost Rajahmundry to Kapilendra (1448)', x_zh='阿拉达之子；1423年起在毗奢耶那伽罗宗主下；拉贾蒙德里失于迦毗楞陀罗（1448年）', alt_en='Veerabhadra Reddi', alt_zh='毗罗跋陀罗·雷迪')
LMS = ('enwiki "Musunuri Nayakas"', '英文维基“穆苏努里纳亚卡”')
if A8:
    R(MUS, None, 'Prolaya Nayaka', '普罗拉亚·纳亚卡', 1330, 1333, NAY, lst=LMS, sp='floruit', cert='disputed', x_en='Vilasa grant (1330); ruled from Rekapalle', x_zh='维拉萨施地文书（1330年）；据雷卡帕莱')
R(MUS, None, 'Kapaya Nayaka', '卡帕亚·纳亚卡', 1333 if A8 else 1336, 1368, NAY, lst=LMS, src='enwiki;chi3_deccan', x_en='took Warangal (1336); styled Andhra Suratrana; killed at Bhimavaram (1368)', x_zh='取瓦朗加尔（1336年）；号安得拉苏丹；殁于比马瓦拉姆（1368年）', alt_en='Krishna Nayaka', alt_zh='克里希纳·纳亚卡')
LRC = ('Telangana360 (inscription-based lists); enwiki "Recherla Nayakas"', 'Telangana360（据铭文之王表）；英文维基“雷切尔拉纳亚卡”')
for en, zh, s, e, xe, xz, ae in [
        ('Anapota Nayaka I', '阿那波塔·纳亚卡一世', 1368, 1384, 'killed Kapaya Nayaka at Bhimavaram; Ainavolu inscription (19 July 1369)', '于比马瓦拉姆杀卡帕亚·纳亚卡；艾纳沃卢铭文（1369年7月19日）', ''),
        ('Singama Nayaka II', '辛加马·纳亚卡二世', 1384, 1399, 'Sarvajna Singabhupala, author on poetics (to 1425 in another list)', '萨尔瓦吉尼亚·辛加布帕拉，诗学著者（另一王表作至1425年）', 'Sarvajna Singabhupala'),
        ('Anapota Nayaka II', '阿那波塔·纳亚卡二世', 1399, 1421, '', '', ''),
        ('Mada Nayaka II', '马达·纳亚卡二世', 1421, 1430, 'brother of Anapota II', '阿那波塔二世之弟', ''),
        ('Singama Nayaka III', '辛加马·纳亚卡三世', 1430, 1435 if A9 else 1450, 'lost Rachakonda to the Bahmanis' + ('' if A9 else '; later at Devarakonda'), '拉查孔达失于巴赫曼尼' + ('' if A9 else '；后据德瓦拉孔达'), '')]:
    R(REC, None, en, zh, s, e, NAY, lst=LRC, src='enwiki;telangana360_recherla', cert='disputed', x_en=xe, x_zh=xz, alt_en=ae, alt_zh='萨尔瓦吉尼亚·辛加布帕拉' if ae else '')
if not A9:
    for en, zh, s, e, ae, az in [('Mada Nayaka III', '马达·纳亚卡三世', 1450, 1470, 'Damarasa', '达马拉萨'), ('Vira Anapota Nayaka', '维拉·阿那波塔·纳亚卡', 1470, 1475, '', '')]:
        R(REC, None, en, zh, s, e, NAY, lst=LRC, src='enwiki;telangana360_recherla', cert='disputed', ep='circa', x_en='Devarakonda line', x_zh='德瓦拉孔达一系', alt_en=ae, alt_zh=az)
if KHU:
    R(KHU, None, 'Ramachandra Deva I', '罗摩旃陀罗提婆一世', 1568, 1592, GJP, lst=('enwiki "Ramachandra Deva I"', '英文维基“罗摩旃陀罗提婆一世”'), cert='disputed',
      x_en='reigned to 1607 (1600 in some lists) as a Mughal subordinate after 1592', x_zh='1592年后以莫卧儿附属身份在位至1607年（或作1600年）')
for pid in BATCH:
    left = [r['ruler_id'] for r in d.rulers(pid) if r['ruler_id'] not in USED and int(r['ruler_id'][1:]) <= MAXR]
    assert not left, (pid, left)

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end']))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        d.add_attribute(pid, attr, val, role, start=a, end=b, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ABS = 'gov.mon.absolute'
HIN, SUN, SHI = 'rel.hinduism', 'rel.sunni_islam', 'rel.shia_islam'
PER, KAN, TEL, SKT, ODI, MAR = 'lang.persian', 'lang.kannada', 'lang.telugu', 'lang.sanskrit', 'lang.odia', 'lang.marathi'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', gnote[0], gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh)
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(eths):
        att(pid, 'ethnic_group', val, 'ruling', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
SULN = ('Hereditary sultans', '世袭苏丹')
basic(MAD, [('place.madurai', None, None, 'Madurai', '马杜赖')], [(SUN, None, None, 'Sunni Islam of the sultans', '诸苏丹之逊尼派伊斯兰教', 'probable')],
      [(PER, None, None, 'Persian coin legends and court', '波斯文钱币铭文与宫廷', 'probable')], [('eth.indo_aryan', None, None, 'the Hindustani-speaking Muslim elite from northern India', '来自北印度、操印度斯坦语之穆斯林上层', 'disputed')], gnote=('Sultans, several by murder of their predecessor', '苏丹，数人弑前任而立'))
basic(VIJ, [('place.anegondi', None, 1356, 'Anegondi, the first seat of the Sangama brothers', '阿内贡迪，桑伽马兄弟之首个驻地'), ('place.vijayanagara', 1356, 1565, 'Vijayanagara (Hampi), from Bukka I', '毗奢耶那伽罗（亨比），自布卡一世起'),
            ('place.penukonda', 1565, 1592, 'Penukonda, after Talikota', '佩努孔达，塔利科塔之战后'), ('place.chandragiri', 1592, 1604, 'Chandragiri, from Venkata II', '钱德拉吉里，自文卡塔二世起'), ('place.vellore', 1604, None, 'Vellore, from Venkata II', '韦洛尔，自文卡塔二世起')],
      [(HIN, None, None, 'Hindu kings patronising Shaiva and Vaishnava temples and the Sringeri matha', '护持湿婆派与毗湿奴派神庙及斯林格里寺之印度教诸王', 'probable')],
      [(KAN, None, None, 'Kannada inscriptions and court', '卡纳达语铭文与宫廷', 'probable'), (TEL, None, None, 'Telugu, the main court literature from the 15th century', '泰卢固语，15世纪起为主要宫廷文学语言', 'probable'), (SKT, None, None, 'Sanskrit grants and court learning', '梵语施地文书与宫廷学术', 'probable')],
      [('eth.kannadiga', None, 1485, 'the Sangama house', '桑伽马家族', 'disputed'), ('eth.telugu', 1570, None, 'the Aravidu house', '阿拉维杜家族', 'probable')], gnote=('Hereditary kings (Raya) with provincial nayakas', '世袭国王（罗耶），设省级纳亚卡'))
basic(BAH, [('place.gulbarga', None, 1429, 'Gulbarga (Ahsanabad)', '古尔伯加（阿赫桑纳巴德）'), ('place.bidar', 1429, None, 'Bidar, from Ahmad Shah I', '比德尔，自艾哈迈德沙一世起')],
      [(SUN, None, None, 'Sunni Islam; Ahmad Shah I inclined to Shiism', '逊尼派伊斯兰教；艾哈迈德沙一世倾向什叶派', 'probable')],
      [(PER, None, None, 'Persian, the language of the court and the chronicles', '波斯语，宫廷与编年史之语言', 'probable')],
      [('eth.turkic', None, None, 'the Bahmani house (Afghan or Turkic origin) with Deccani and foreign nobles', '巴赫曼尼家族（阿富汗或突厥出身）与德干及外来贵族', 'disputed')], gnote=SULN)
basic(KHA, [('place.thalner', None, 1399, 'Thalner', '塔尔纳'), ('place.burhanpur', 1399, None, 'Burhanpur, with the fortress of Asirgarh', '布尔汉布尔，并阿西尔格尔要塞')],
      [(SUN, None, None, 'Sunni Islam', '逊尼派伊斯兰教', 'probable')], [(PER, None, None, 'Persian', '波斯语', 'probable')],
      [('eth.arab', None, None, 'the Faruqi house, claiming descent from the caliph Umar', '自称哈里发欧麦尔后裔之法鲁基家族', 'disputed')], gnote=SULN)
basic(BER, [('place.achalapura', None, None, 'Ellichpur, with the forts of Gawilgarh and Narnala', '埃利奇普尔，并加维尔加尔与纳尔纳拉二堡')],
      [(SUN, None, None, 'Sunni Islam', '逊尼派伊斯兰教', 'probable')], [(PER, None, None, 'Persian', '波斯语', 'probable')],
      [('eth.kannadiga', None, None, 'the Imad Shahi house, of Kanarese Hindu origin', '伊马德沙家族，出身卡纳达印度教徒', 'disputed')], gnote=SULN)
basic(AHM, [('place.junnar', None, 1494, 'Junnar (Shivneri)', '琼纳尔（希夫内里）'), ('place.ahmadnagar', 1494, 1600, 'Ahmadnagar, from 1494', '艾哈迈德讷格尔，1494年起'),
            ('place.junnar', 1600, 1610, 'Paranda and Junnar under Malik Ambar', '马利克·安巴尔时之帕兰达与琼纳尔'), ('place.khadki', 1610, None, 'Khadki, built by Malik Ambar (1610), and Daulatabad', '卡德基，马利克·安巴尔所建（1610年），及道拉塔巴德')],
      [(SUN, None, 1510, 'Sunni Islam under Ahmad Nizam Shah', '艾哈迈德·尼扎姆沙时为逊尼派', 'probable'), (SHI, 1510, None, 'Shia Islam from Burhan I (the Mahdavi interlude of 1589–1591 aside)', '自布尔汉一世起为什叶派（1589—1591年马赫迪派插曲除外）', 'probable')],
      [(PER, None, None, 'Persian', '波斯语', 'probable'), (MAR, None, None, 'Marathi in revenue administration', '马拉地语用于税务行政', 'probable')],
      [('eth.marathi', None, None, 'the Nizam Shahi house, of Marathi Brahmin origin', '尼扎姆沙家族，出身马拉地婆罗门', 'disputed')], gnote=SULN)
basic(BIJ, [('place.bijapur', None, None, 'Bijapur', '比贾布尔')],
      [(SUN, None, None, 'Sunni and Shia Islam in turn (Shia 1503–1534 and under Ali I)', '逊尼派与什叶派交替（1503—1534年及阿里一世时为什叶派）', 'disputed')],
      [(PER, None, None, 'Persian, with Marathi and Kannada in revenue records', '波斯语，税务记录兼用马拉地语与卡纳达语', 'probable')],
      [('eth.turkic', None, None, 'the Adil Shahi house (Turkoman or Georgian origin, disputed)', '阿迪尔沙家族（突厥曼或格鲁吉亚出身，有争议）', 'disputed')], gnote=SULN)
basic(BID, [('place.bidar', None, None, 'Bidar', '比德尔')], [(SUN, None, None, 'Islam (Sunni and Shia nobles)', '伊斯兰教（逊尼与什叶贵族）', 'disputed')],
      [(PER, None, None, 'Persian', '波斯语', 'probable')], [('eth.turkic', None, None, 'the Barid house, of Turkic origin', '巴里德家族，突厥出身', 'probable')], gnote=SULN)
basic(GOL, [('place.golconda', None, 1591, 'Golconda', '戈尔康达'), ('place.hyderabad', 1591, None, 'Hyderabad, founded 1591, with the Golconda fortress', '海得拉巴，1591年建，并戈尔康达要塞')],
      [(SHI, None, None, 'Shia Islam', '什叶派伊斯兰教', 'probable')],
      [(PER, None, None, 'Persian, the sole court language to about 1600', '波斯语，约1600年前为唯一宫廷语言', 'probable'), (TEL, 1600, None, 'Telugu edicts and court language in the 17th century', '17世纪之泰卢固语敕令与宫廷语言', 'probable')],
      [('eth.turkoman', None, None, 'the Qutb Shahi house (Qara Qoyunlu Turkomans)', '库特卜沙家族（黑羊突厥曼）', 'probable')], gnote=SULN)
basic(GAJ, [('place.kataka', None, None, 'Kataka (Cuttack)', '克塔克')], [(HIN, None, None, 'Vaishnava kings, servants of Jagannath', '毗湿奴派诸王，自居贾甘纳特之仆', 'probable')],
      [(ODI, None, None, 'Odia', '奥里亚语', 'probable'), (SKT, None, None, 'Sanskrit inscriptions', '梵语铭文', 'probable')], [('eth.odia', None, None, 'the Suryavamsa and later Bhoi houses', '苏利耶旺沙及其后之博伊家族', 'probable')], gnote=('Hereditary kings (Gajapati) with feudatories', '世袭国王（象王），设藩属'))
basic(RED, [('place.addanki', None, 1353, 'Addanki', '阿丹基'), ('place.kondavidu', 1353, None, 'Kondavidu, from Anavota', '孔达维杜，自阿那沃塔起')],
      [(HIN, None, None, 'Shaiva kings; grants to Srisailam and Ahobilam', '湿婆派诸王；施予斯里赛拉姆与阿霍比拉姆', 'probable')],
      [(TEL, None, None, 'Telugu', '泰卢固语', 'probable'), (SKT, None, None, 'Sanskrit', '梵语', 'probable')], [('eth.telugu', None, None, 'the Panta Reddi house', '潘塔·雷迪家族', 'probable')])
if RAJ:
    basic(RAJ, [('place.rajamahendravaram', None, None, 'Rajamahendravaram', '罗阇摩亨陀罗伐罗姆')], [(HIN, None, None, 'Hindu kings', '印度教诸王', 'probable')],
          [(TEL, None, None, 'Telugu', '泰卢固语', 'probable')], [('eth.telugu', None, None, 'the Reddi house of Rajahmundry', '拉贾蒙德里雷迪家族', 'probable')])
basic(MUS, ([('place.rekapalle', None, 1336, 'Rekapalle', '雷卡帕莱')] if A8 else []) + [('place.orugallu', 1336, None, 'Warangal (Orugallu)', '瓦朗加尔（奥鲁加路）')],
      [(HIN, None, None, 'Shaiva chiefs', '湿婆派首领', 'probable')], [(TEL, None, None, 'Telugu', '泰卢固语', 'probable')], [('eth.telugu', None, None, 'the Musunuri chiefs', '穆苏努里首领', 'probable')], gnote=('Hereditary chiefs (nayakas)', '世袭首领（纳亚卡）'))
basic(REC, [('place.rachakonda', None, None, 'Rachakonda, with Devarakonda for the junior line', '拉查孔达，幼支据德瓦拉孔达')],
      [(HIN, None, None, 'Hindu chiefs', '印度教首领', 'probable')], [(TEL, None, None, 'Telugu', '泰卢固语', 'probable'), (SKT, None, None, 'Sanskrit court works', '梵语宫廷著作', 'probable')],
      [('eth.telugu', None, None, 'the Recherla chiefs (later called Velamas)', '雷切尔拉首领（后称维拉马）', 'probable')], gnote=('Hereditary chiefs (nayakas)', '世袭首领（纳亚卡）'))
if KHU:
    basic(KHU, [], [(HIN, None, None, 'Vaishnava, guardians of the Jagannath temple', '毗湿奴派，贾甘纳特神庙之守护者', 'probable')], [(ODI, None, None, 'Odia', '奥里亚语', 'probable')], [('eth.odia', None, None, 'the Bhoi house', '博伊家族', 'probable')])

# ------------------------------------------------------------------ 7. events (§4a)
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
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not any(p['polity_id'] == pid for p in d.t['polities']) or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
E = EVS.append
EX = dict(start_precision='exact', end_precision='exact')
# existing events checked: E01945 (revolt of Ma'bar), E01946 (Bahmani foundation), E01897 (Kapilendra's seizure), E01892 (Kampana and the Sambuvarayas)
if not A1:
    d.link_event('E01946', BAH, 'party', '', source='enwiki;chi3_deccan')
    E(ev('Proclamation of Ismail Mukh', '伊斯梅尔·穆赫称王', 'evt.revolt', 1345, 1345, [(BAH, 'party', 'start'), (DEL, 'affected', '')],
         'The rebel amirs of the Deccan placed Ismail Mukh on the throne of Daulatabad as Nasir al-Din Ismail Shah against Muhammad bin Tughluq.', '德干叛将拥伊斯梅尔·穆赫于道拉塔巴德称王，号纳西尔丁·伊斯梅尔沙，以抗穆罕默德·本·图格鲁克。', src='enwiki;chi3_deccan'))
# Madurai and Vijayanagara
E(ev('Battle of Kannanur', '卡纳努尔之战', 'evt.battle', 1343, 1343, [(MAD, 'party', ''), (HOY, 'party', '')],
     'Ghiyas al-Din Damghani captured the Hoysala king Vira Ballala III at the siege of Kannanur Koppam, killed him and displayed his stuffed body on the walls of Madurai.', '吉亚斯丁·达姆加尼于围攻卡纳努尔·科帕姆时俘曷萨拉王维拉·巴拉拉三世，杀之，并以其尸悬于马杜赖城墙。', src='enwiki;chi3_south', certainty='probable', start_precision='circa', end_precision='circa'))
E(ev('Kumara Kampana\'s conquest of Madurai', '鸠摩罗·甘帕那征服马杜赖', 'evt.invasion', 1370, 1378, [(VIJ, 'party', ''), (MAD, 'affected', 'end')],
     'Bukka I\'s son Kumara Kampana took Madurai and restored the Srirangam temple (1371), as told in Gangadevi\'s Madhura Vijayam; the last sultan, Sikandar Shah, was killed in 1378 and Vijayanagara annexed the land.', '布卡一世之子鸠摩罗·甘帕那取马杜赖并修复斯里兰甘神庙（1371年），事见甘伽提毗之《马杜赖之胜》；末代苏丹西坎达尔沙于1378年被杀，毗奢耶那伽罗兼并其地。', src='enwiki;chi3_south', start_precision='circa', end_precision='exact'))
E(ev('Bahmani–Vijayanagara war of 1366', '1366年巴赫曼尼—毗奢耶那伽罗战争', 'evt.war', 1366, 1367, [(BAH, 'party', ''), (VIJ, 'party', '')],
     'Muhammad Shah I and Bukka I fought for the Raichur doab in the first of the Bahmani–Vijayanagara wars, with great slaughter on both sides (Firishta).', '穆罕默德沙一世与布卡一世争赖丘尔河间地，此为巴赫曼尼—毗奢耶那伽罗诸战之首，双方杀戮甚重（菲里什塔）。', src='enwiki;eb1911_vijayanagar'))
E(ev('Saluva coup', '萨卢瓦政变', 'evt.coup', 1485, 1485, [(VIJ, 'party', 'phase')],
     'The general Saluva Narasimha deposed the last Sangama kings and took the throne of Vijayanagara (CHI III: 1487), "the first usurpation".', '将领萨卢瓦·那罗僧诃废末代桑伽马诸王，登毗奢耶那伽罗之位（《剑桥印度史》第三卷作1487年），“首次篡位”。', src='enwiki;chi3_south', certainty='probable'))
E(ev('Tuluva coup', '图卢瓦政变', 'evt.coup', 1505, 1505, [(VIJ, 'party', 'phase')],
     'Vira Narasimha, son of the regent Narasa Nayaka, had the Saluva king Narasimha II killed and took the throne, founding the Tuluva dynasty.', '摄政那罗沙·纳亚卡之子维拉·那罗僧诃使人杀萨卢瓦王那罗僧诃二世而登位，肇建图卢瓦王朝。', src='enwiki;chi3_south'))
E(ev('Krishnadevaraya\'s Kalinga campaign', '克里希纳提婆罗阇之羯陵伽战役', 'evt.war', 1513, 1519, [(VIJ, 'party', ''), (GAJ, 'party', '')],
     'Krishnadevaraya took Udayagiri (1513), Kondavidu (1515) and the Andhra coast from the Gajapati Prataparudra, who made peace and gave his daughter in marriage, receiving back the land north of the Krishna.', '克里希纳提婆罗阇自象王钵罗多波楼陀罗手中取乌达亚吉里（1513年）、孔达维杜（1515年）与安得拉沿海，后者议和并嫁女，收回克里希纳河以北之地。', src='enwiki;chi3_south'))
E(ev('Battle of Raichur', '赖丘尔之战', 'evt.battle', 1520, 1520, [(VIJ, 'party', ''), (BIJ, 'party', '')],
     'Krishnadevaraya routed Ismail Adil Shah at Raichur (19 May 1520 in CHI III) and took the fort, the greatest Vijayanagara victory over the sultanates.', '克里希纳提婆罗阇于赖丘尔大败伊斯梅尔·阿迪尔沙（《剑桥印度史》第三卷作1520年5月19日）并取其堡，为毗奢耶那伽罗胜诸苏丹国之最。', src='enwiki;chi3_south', start_month=5, start_day=19, **EX))
E(ev('Vijayanagara civil war', '毗奢耶那伽罗内战', 'evt.civil_war', 1542, 1543, [(VIJ, 'party', ''), (BIJ, 'party', '')],
     'After Achyuta Deva Raya\'s death the regent Salakaraju Tirumala killed the boy king Venkata I and called in the sultan of Bijapur; Rama Raya defeated and killed him at the Tungabhadra and enthroned Sadasiva.', '阿遮多提婆罗阇卒后，摄政萨拉卡拉朱·提卢摩罗杀幼主文卡塔一世并引比贾布尔苏丹入援；罗摩罗阇于通加巴德拉河败杀之，立萨陀湿婆。', src='enwiki'))
E(ev('Battle of Talikota', '塔利科塔之战', 'evt.battle', 1565, 1565, [(VIJ, 'party', 'phase'), (AHM, 'party', ''), (BIJ, 'party', ''), (GOL, 'party', ''), (BID, 'party', '')],
     'The allied sultans of Ahmadnagar, Bijapur, Golconda and Bidar defeated the Vijayanagara army near Talikota; Rama Raya was captured and beheaded and the capital was sacked for months (23 January 1565; CHI III: 5 January).', '艾哈迈德讷格尔、比贾布尔、戈尔康达与比德尔诸苏丹联军于塔利科塔附近击败毗奢耶那伽罗军；罗摩罗阇被俘斩首，都城遭数月洗劫（1565年1月23日；《剑桥印度史》第三卷作1月5日）。', src='enwiki;chi3_deccan;eb1911_vijayanagar', certainty='certain', start_month=1, start_day=23, **EX))
E(ev('Battle of Toppur', '托普尔之战', 'evt.battle', 1616, 1616, [(VIJ, 'party', '')],
     'In the succession war after Venkata II, Yachama Nayaka defeated Jagga Raya and the Nayak of Madurai and set Rama Deva Raya on the throne (1616 or 1617).', '文卡塔二世后之继承战争中，亚恰马·纳亚卡败贾加·罗阇与马杜赖纳亚克，立罗摩提婆罗阇（1616或1617年）。', src='enwiki'))
E(ev('Fall of Vellore', '韦洛尔陷落', 'evt.siege', 1646, 1646, [(VIJ, 'affected', 'end'), (BIJ, 'party', ''), (GOL, 'party', '')],
     'Bijapur and Golconda took Vellore and Chandragiri; Sriranga III fled and the Vijayanagara state ended, its lands divided between the two sultanates.', '比贾布尔与戈尔康达取韦洛尔与钱德拉吉里；室利朗伽三世出逃，毗奢耶那伽罗国家终结，其地为两苏丹国所分。', src='enwiki'))
# Bahmani
E(ev('Bahmani–Musunuri peace of 1365', '1365年巴赫曼尼—穆苏努里和约', 'evt.treaty', 1364, 1365, [(BAH, 'party', ''), (MUS, 'party', '')],
     'Kapaya Nayaka made peace with Muhammad Shah I by paying an indemnity, ceding Golconda and giving up the turquoise throne of Warangal, on which the sultan sat on 21 March 1365.', '卡帕亚·纳亚卡与穆罕默德沙一世议和，赔款、割戈尔康达并献瓦朗加尔之绿松石宝座，苏丹于1365年3月21日登之。', src='enwiki;chi3_deccan'))
E(ev('Battle of Bhimavaram', '比马瓦拉姆之战', 'evt.battle', 1368, 1368, [(REC, 'party', 'start'), (MUS, 'affected', 'end'), (BAH, 'party', '')],
     'The Recherla chiefs Anapota and Mada Nayaka, allied with the Bahmanis, defeated and killed Kapaya Nayaka near Warangal and took control of Telangana.', '雷切尔拉首领阿那波塔与马达·纳亚卡联巴赫曼尼于瓦朗加尔附近败杀卡帕亚·纳亚卡，掌控泰伦加纳。', src='enwiki'))
E(ev('Taghalchin\'s coup', '塔加尔钦政变', 'evt.coup', 1397, 1397, [(BAH, 'party', 'phase')],
     'The Turkic slave Taghalchin blinded and imprisoned Ghiyas al-Din and ruled through the puppet Shams al-Din until Firuz and Ahmad killed him and Firuz took the throne (November 1397).', '突厥奴隶塔加尔钦刺瞎并囚禁吉亚斯丁，借傀儡沙姆斯丁执政，至菲鲁兹与艾哈迈德杀之、菲鲁兹登位（1397年11月）。', src='enwiki;chi3_deccan'))
E(ev('Bahmani conquest of Warangal', '巴赫曼尼征服瓦朗加尔', 'evt.invasion', 1424, 1435, [(BAH, 'party', ''), (REC, 'affected', 'end')],
     'Ahmad Shah I took Warangal at the end of 1424 (CHI III; EB 1911: 1421) and the Bahmanis captured Rachakonda by 1435, ending the Recherla hold on Telangana.', '艾哈迈德沙一世于1424年末取瓦朗加尔（《剑桥印度史》第三卷；《大英百科全书》1911年版作1421年），巴赫曼尼至1435年取拉查孔达，终结雷切尔拉对泰伦加纳之控制。', src='enwiki;chi3_deccan;eb1911_deccan'))
E(ev('Execution of Mahmud Gawan', '马哈茂德·加万被处死', 'evt.assassination', 1481, 1481, [(BAH, 'affected', '')],
     'Muhammad Shah III, deceived by a forged letter to the king of Orissa, ordered the execution of his minister Mahmud Gawan (5 April 1481), after which the nobles\' factions broke the kingdom apart.', '穆罕默德沙三世为伪造之致奥里萨王书信所欺，下令处死大臣马哈茂德·加万（1481年4月5日），此后贵族派系使王国分崩离析。', src='enwiki;chi3_deccan', start_month=4, start_day=5, certainty='certain', **EX))
E(ev('Independence of the Bahmani provinces', '巴赫曼尼诸省独立', 'evt.independence', 1490, 1490, [(BAH, 'affected', 'phase'), (AHM, 'party', 'start'), (BIJ, 'party', 'start'), (BER, 'party', 'start')],
     'After Malik Ahmad defeated the Bahmani army (28 May 1490), he, Yusuf Adil Khan and Fathullah Imad-ul-Mulk assumed royal titles and became independent sovereigns at Ahmadnagar, Bijapur and Berar (CHI III).', '马利克·艾哈迈德击败巴赫曼尼军（1490年5月28日）后，与优素福·阿迪尔汗及法图拉·伊马德·穆尔克各称王号，于艾哈迈德讷格尔、比贾布尔与贝拉尔成为独立君主（《剑桥印度史》第三卷）。', src='enwiki;chi3_deccan;eb1911_berar'))
E(ev('Flight of Kalimullah', '卡利姆乌拉出奔', 'evt.succession', 1527, 1527, [(BAH, 'affected', 'end' if A3 else ''), (BID, 'party', 'start' if A3 else '')],
     'The last Bahmani king, Kalimullah, fled from Bidar to Bijapur and then Ahmadnagar, leaving Amir Barid free to rule Bidar openly as an independent prince.', '末代巴赫曼尼君主卡利姆乌拉自比德尔出奔比贾布尔，再至艾哈迈德讷格尔，阿米尔·巴里德遂得以独立君主身份公开统治比德尔。', src='enwiki;chi3_deccan', certainty='probable'))
if not A3:
    E(ev('Ali Barid\'s assumption of the royal title', '阿里·巴里德称王', 'evt.succession', 1542, 1542, [(BAH, 'affected', 'end'), (BID, 'party', 'start')],
         'Ali Barid, succeeding his father Amir Barid at Bidar, took the royal title of Shah, the first of the Barids to do so.', '阿里·巴里德于比德尔继其父阿米尔·巴里德之位，称沙，为巴里德家族首位称王者。', src='enwiki;chi3_deccan'))
# Khandesh and Berar
E(ev('Independence of Khandesh', '坎德什独立', 'evt.independence', 1382, 1382, [(KHA, 'party', 'start'), (DEL, 'affected', '')],
     'Malik Raja Faruqi, holder of Thalner and Karanda as a fief of Firuz Shah Tughluq, began to rule Khandesh as an independent prince.', '以菲鲁兹沙·图格鲁克封地据塔尔纳与卡兰达之马利克·拉贾·法鲁基开始以独立君主身份统治坎德什。', src='enwiki;chi3_deccan'))
E(ev('Gujarat\'s settlement of the Khandesh succession', '古吉拉特裁定坎德什继承', 'evt.invasion', 1508, 1509, [(GUJ, 'party', ''), (KHA, 'affected', 'phase'), (AHM, 'party', '')],
     'After the murder of Ghazni Khan, Mahmud Begada of Gujarat marched to Thalner against Alam Khan, the candidate of Ahmadnagar and Berar, and installed Adil Khan III of the Faruqi house (1 April 1509).', '加兹尼汗遇弑后，古吉拉特之马哈茂德·贝加达进军塔尔纳，驱逐艾哈迈德讷格尔与贝拉尔所立之阿拉姆汗，立法鲁基本家之阿迪尔汗三世（1509年4月1日）。', src='enwiki'))
E(ev('Akbar\'s expedition to Khandesh', '阿克巴远征坎德什', 'evt.invasion', 1577, 1577, [(MUG, 'party', ''), (KHA, 'affected', '')],
     'An imperial force sent to punish Raja Ali Khan for withholding tribute withdrew when he paid it (February 1577; CHI III).', '为惩拉贾·阿里汗欠贡而遣之帝国军，于其补缴后撤回（1577年2月；《剑桥印度史》第三卷）。', src='enwiki;chi3_deccan'))
if A5:
    E(ev('Khandesh\'s submission to Akbar', '坎德什臣服阿克巴', 'evt.treaty', 1591, 1591, [(KHA, 'party', 'end'), (MUG, 'party', '')],
         'At Faizi\'s embassy Raja Ali Khan accepted Akbar\'s suzerainty; he was given a mansab of 5000 and later died fighting on the Mughal side at Sonpet (1597).', '法伊兹出使时拉贾·阿里汗接受阿克巴之宗主权；受五千级曼萨布，后于松佩特为莫卧儿一方作战而死（1597年）。', src='enwiki', certainty='disputed'))
E(ev('Siege of Asirgarh', '阿西尔格尔之围', 'evt.siege', 1599, 1601, [(MUG, 'party', ''), (KHA, 'affected', 'end')],
     'Akbar occupied Burhanpur (April 1599) and besieged Asirgarh; Bahadur Shah surrendered (10 December 1600) and the fortress fell on 17 January 1601, when Khandesh became a Mughal subah.', '阿克巴占布尔汉布尔（1599年4月）并围阿西尔格尔；巴哈杜尔沙投降（1600年12月10日），要塞于1601年1月17日陷落，坎德什成为莫卧儿之一省。', src='enwiki;eb1911_burhanpur', certainty='certain', **EX))
E(ev('Ahmadnagar conquest of Berar', '艾哈迈德讷格尔征服贝拉尔', 'evt.annexation', 1572, 1574, [(AHM, 'party', ''), (BER, 'affected', 'end')],
     'Murtaza Nizam Shah invaded Berar against the usurper Tufal Khan, besieged Narnala, captured Tufal Khan (April 1574) and put him, his son and the deposed Burhan Imad Shah to death.', '穆尔塔扎·尼扎姆沙入侵贝拉尔讨伐篡位者图法尔汗，围纳尔纳拉，擒图法尔汗（1574年4月），并处死其父子及被废之布尔汉·伊马德沙。', src='enwiki;chi3_deccan;eb1911_berar'))
# Ahmadnagar, Bijapur, Bidar, Golconda
E(ev('Siege of Ahmednagar', '艾哈迈德讷格尔之围', 'evt.siege', 1595, 1596, [(MUG, 'party', ''), (AHM, 'affected', '')],
     'Chand Bibi defended Ahmadnagar against Prince Murad and bought peace by ceding Berar to the Mughals.', '昌德·比比抗穆拉德王子守艾哈迈德讷格尔，以割贝拉尔予莫卧儿换取和平。', src='enwiki;chi3_deccan;eb1911_berar'))
E(ev('Mughal capture of Ahmednagar', '莫卧儿攻陷艾哈迈德讷格尔', 'evt.siege', 1600, 1600, [(MUG, 'party', ''), (AHM, 'affected', 'phase')],
     'After Chand Bibi\'s death the Mughals under Prince Daniyal took Ahmadnagar and sent Bahadur Nizam Shah to Gwalior; Malik Ambar proclaimed Murtaza II at Paranda.', '昌德·比比死后，达尼亚尔王子所率莫卧儿军取艾哈迈德讷格尔，押巴哈杜尔·尼扎姆沙往瓜廖尔；马利克·安巴尔于帕兰达拥立穆尔塔扎二世。', src='enwiki;chi3_deccan'))
E(ev('Battle of Bhatvadi', '巴特瓦迪之战', 'evt.battle', 1624, 1624, [(AHM, 'party', ''), (MUG, 'party', ''), (BIJ, 'party', '')],
     'Malik Ambar defeated the combined Mughal and Bijapur armies at Bhatvadi near Ahmadnagar.', '马利克·安巴尔于艾哈迈德讷格尔附近之巴特瓦迪击败莫卧儿与比贾布尔联军。', src='enwiki'))
E(ev('Siege of Daulatabad (1633)', '道拉塔巴德之围（1633年）', 'evt.siege', 1633, 1633, [(MUG, 'party', ''), (AHM, 'affected', '')],
     'Fath Khan surrendered Daulatabad to the Mughals with the young Hussain Nizam Shah III, who was imprisoned at Gwalior.', '法特汗以幼主侯赛因·尼扎姆沙三世献道拉塔巴德予莫卧儿，后者被囚于瓜廖尔。', src='enwiki'))
E(ev('Mughal settlement of the Deccan (1636)', '莫卧儿之德干安置（1636年）', 'evt.treaty', 1636, 1636, [(MUG, 'party', ''), (AHM, 'affected', 'end'), (BIJ, 'party', ''), (GOL, 'party', '')],
     'Shah Jahan forced Shahji to surrender and divided the Ahmadnagar sultanate with Bijapur; Bijapur and Golconda signed Deeds of Submission, paying tribute and reading the khutba in the emperor\'s name.', '沙贾汗迫沙赫吉投降，与比贾布尔瓜分艾哈迈德讷格尔苏丹国；比贾布尔与戈尔康达递交臣服书，纳贡并以皇帝之名诵呼图白。', src='enwiki;eb1911_ahmednagar'))
E(ev('Portuguese conquest of Goa', '葡萄牙征服果阿', 'evt.siege', 1510, 1510, [(POR, 'party', ''), (BIJ, 'affected', '')],
     'Afonso de Albuquerque took Goa from Bijapur (March 1510), lost it to Ismail Adil Shah in May and retook it in November.', '阿方索·德·阿尔布克尔克自比贾布尔手中取果阿（1510年3月），5月失于伊斯梅尔·阿迪尔沙，11月复取。', src='enwiki;chi3_deccan', certainty='certain', **EX))
E(ev('Bijapur conquest of Bidar', '比贾布尔征服比德尔', 'evt.annexation', 1619, 1619, [(BIJ, 'party', ''), (BID, 'affected', 'end')],
     'Ibrahim Adil Shah II defeated Amir Barid III and annexed Bidar (EB 1911: 1609); the Barid king and his sons were kept under surveillance at Bijapur.', '易卜拉欣·阿迪尔沙二世败阿米尔·巴里德三世并兼并比德尔（《大英百科全书》1911年版作1609年）；巴里德王父子被软禁于比贾布尔。', src='enwiki;eb1911_deccan'))
E(ev('Battle of Pratapgad', '普拉塔普加德之战', 'evt.battle', 1659, 1659, [(BIJ, 'party', '')],
     'Shivaji killed the Bijapur general Afzal Khan at Pratapgad and routed his army, establishing the Maratha revolt.', '希瓦吉于普拉塔普加德杀比贾布尔将领阿夫扎尔汗并击溃其军，马拉塔起事由此确立。', src='enwiki;eb1911_bijapur', certainty='certain', **EX))
E(ev('Siege of Bijapur', '比贾布尔之围', 'evt.siege', 1685, 1686, [(MUG, 'party', ''), (BIJ, 'affected', 'end')],
     'Aurangzeb\'s armies besieged Bijapur for fifteen months until Sikandar Adil Shah surrendered (12 September 1686) and the sultanate was annexed.', '奥朗则布之军围比贾布尔十五个月，至西坎达尔·阿迪尔沙投降（1686年9月12日），苏丹国被兼并。', src='enwiki;eb1911_bijapur', certainty='certain', **EX))
E(ev('Siege of Golconda', '戈尔康达之围', 'evt.siege', 1687, 1687, [(MUG, 'party', ''), (GOL, 'affected', 'end')],
     'After an eight-month siege Golconda fell to Aurangzeb by treachery (22 September 1687); Abul Hasan was imprisoned and the kingdom became the Mughal Hyderabad Subah.', '围城八月后，戈尔康达因内应陷于奥朗则布（1687年9月22日）；阿布·哈桑被囚，王国成为莫卧儿之海得拉巴省。', src='enwiki;eb1911_golconda', certainty='certain', **EX))
# Gajapati and the Andhra kingdoms
E(ev('Kapilendra\'s conquest of Rajahmundry', '迦毗楞陀罗征服拉贾蒙德里', 'evt.invasion', 1448, 1448, [(GAJ, 'party', ''), (RAJ, 'affected', 'end'), (VIJ, 'affected', '')],
     'Kapilendra Gajapati took Rajahmundry from the Reddis and Vijayanagara, then Kondavidu (1454), extending his rule down the Andhra coast.', '迦毗楞陀罗象王自雷迪与毗奢耶那伽罗手中取拉贾蒙德里，继取孔达维杜（1454年），统治沿安得拉海岸南延。', src='enwiki'))
E(ev('Gajapati war of succession', '象王继承战争', 'evt.civil_war', 1467, 1472, [(GAJ, 'party', ''), (BAH, 'party', '')],
     'After Kapilendra chose his youngest son Purushottama, the elder Hamvira took the throne with Bahmani help, until Purushottama overthrew him.', '迦毗楞陀罗择幼子补卢沙郁多摩为嗣，长子哈姆维拉借巴赫曼尼之助登位，后为补卢沙郁多摩所推翻。', src='enwiki', certainty='disputed'))
if A6:
    E(ev('Govinda Vidyadhara\'s usurpation', '戈文达·维迪亚达拉篡位', 'evt.coup', 1541, 1541, [(GAJ, 'party', 'phase')],
         'The minister Govinda Vidyadhara murdered Prataparudra\'s sons Kalua and Kakharua and took the throne at Cuttack, founding the Bhoi line.', '大臣戈文达·维迪亚达拉弑钵罗多波楼陀罗之子迦卢阿与迦佉卢阿，于克塔克登位，肇建博伊王统。', src='enwiki'))
    E(ev('Mukunda Deva\'s seizure of the throne', '穆昆达·提婆夺位', 'evt.coup', 1559, 1560, [(GAJ, 'party', 'phase')],
         'Mukunda Deva, a minister of Telugu origin, killed the Bhoi king Narasimha Ray Jena, ruled through the puppet Raghuram Chhotaray and then killed him and crowned himself.', '泰卢固出身之大臣穆昆达·提婆杀博伊王那罗僧诃·赖·杰纳，借傀儡拉古拉姆·乔塔赖执政，旋杀之而自立。', src='enwiki'))
    E(ev('Karrani conquest of Odisha', '卡拉尼征服奥里萨', 'evt.invasion', 1568, 1568, [(KAR, 'party', ''), (GAJ, 'affected', 'end'), (KHU, 'party', 'start')],
         'Sulaiman Karrani\'s Bengal army under Kalapahad invaded Odisha and sacked its temples; Mukunda Deva was killed fighting the rebel feudatory Ramachandra Bhanja at Gohiritikiri, and Odisha passed to the Afghans.', '苏莱曼·卡拉尼之孟加拉军在卡拉帕哈德率领下入侵奥里萨并掠其神庙；穆昆达·提婆于戈希里提基里与叛乱藩属罗摩旃陀罗·班贾交战阵亡，奥里萨归阿富汗人。', src='enwiki'))
E(ev('Battle of Pangal', '潘加尔之战', 'evt.battle', 1419, 1419, [(VIJ, 'party', ''), (REC, 'party', ''), (RAJ, 'party', ''), (BAH, 'party', ''), (RED, 'party', '')],
     'Vijayanagara, the Recherla Nayakas and the Reddis of Rajahmundry defeated Firuz Shah Bahmani and the Kondavidu Reddis at the fort of Pangal.', '毗奢耶那伽罗、雷切尔拉纳亚卡与拉贾蒙德里雷迪于潘加尔堡击败菲鲁兹沙·巴赫曼尼与孔达维杜雷迪。', src='enwiki'))
E(ev('Vijayanagara conquest of Kondavidu', '毗奢耶那伽罗征服孔达维杜', 'evt.annexation', 1424, 1424, [(VIJ, 'party', ''), (RED, 'affected', 'end')],
     'Deva Raya II defeated Racha Vema Reddi and annexed the Kondavidu kingdom.', '提婆罗阇二世败拉查·维马·雷迪并兼并孔达维杜王国。', src='enwiki'))
E(ev('Musunuri capture of Warangal', '穆苏努里夺取瓦朗加尔', 'evt.revolt', 1336, 1336, [(MUS, 'party', 'start' if not A8 else ''), (DEL, 'affected', ''), (HOY, 'party', '')],
     'Kapaya Nayaka, at the head of the Telugu chiefs and with Hoysala troops, drove the Tughluq governor Malik Maqbul from Warangal.', '卡帕亚·纳亚卡率泰卢固诸首领并得曷萨拉兵，逐图格鲁克总督马利克·马克布尔出瓦朗加尔。', src='enwiki;chi3_deccan'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Vijayanagara amaranayakas (Pemmasani, Kalahasti and others)', '毗奢耶那伽罗之阿马拉纳亚卡（佩马萨尼、卡拉哈斯蒂等）', 1350, 1646, 'i5_v1', VIJ,
   'Military chiefs who held territory (amaram) from the Vijayanagara king under the nayankara system and supplied troops; the king appointed and moved them, so their houses fail I5 V1 while the empire lasted; those that later acted alone (the Nayaks of Madurai, Tanjore, Gingee, Keladi, Chitradurga) are or will be tested as polities of their own (S151 C104, recorded in S164)',
   '依纳扬卡拉制自毗奢耶那伽罗王领有土地（阿马拉姆）并提供兵员之军事首领；国王任免调动之，故帝国存续期间其家族不符I5 V1；其后自主行事者（马杜赖、坦贾武尔、金吉、凯拉迪、奇特拉杜尔加之纳亚克）已或将另作政权检验（S151 C104，S164记录）', src='enwiki;chi3_south')
XC('Baglana (Rathore chiefs)', '巴格拉纳（拉托尔酋长）', 1310, 1637, 'i5_v3', GUJ,
   'A hill principality on the Surat–Burhanpur route whose Baharji chiefs paid tribute in turn to Khandesh (from 1370), Gujarat (from the late 14th century), the Bahmanis and Ahmadnagar, served their overlords and sought one overlord against another; no war or treaty of their own is recorded beyond these appeals, until Aurangzeb annexed the land for Shah Jahan (1637) (I5 V3) (S151 C131 test, recorded in S164)',
   '苏拉特—布尔汉布尔商路上之山地公国，其巴哈尔吉酋长先后向坎德什（1370年起）、古吉拉特（14世纪末起）、巴赫曼尼与艾哈迈德讷格尔纳贡，为宗主服役并借一宗主抗另一宗主；除此求援外无自主战和之记载，至奥朗则布为沙贾汗兼并其地（1637年）（I5 V3）（S151 C131检验，S164记录）', src='enwiki;chi3_deccan')
XC('Jawhar (Koli kingdom)', '贾瓦尔（科利王国）', 1343, 1742, 'i4', None,
   'A Koli principality of the north Konkan hills whose foundation (Jayaba Mukne, 1306), recognition by Muhammad bin Tughluq (1343, the start of its own era) and early rulers are known from the family\'s traditions; the contemporary records begin with its tribute to the Portuguese and its dealings with Shivaji (1664), and from 1742 the Marathas took its districts (I4 for the early centuries; a later screen is not needed: it was a tributary state thereafter) (S151 C132 test, recorded in S164)',
   '北康坎山区之科利公国，其建立（贾亚巴·穆克内，1306年）、受穆罕默德·本·图格鲁克承认（1343年，其纪元之始）及早期诸王仅见于家族传说；同时代记载始于其向葡萄牙纳贡及与希瓦吉之往来（1664年），1742年起马拉塔逐步夺其诸县（早期数世纪属I4；此后为纳贡国，不需再筛）（S151 C132检验，S164记录）')
XC('Garhjat states of Odisha (Mayurbhanj, Keonjhar, Dhenkanal, Patna, Sonepur, Kalahandi and others)', '奥里萨加尔贾特诸邦（马尤巴尼、科恩贾尔、登卡纳尔、帕特纳、索讷布尔、加拉汉迪等）', 1400, 1803, 'i5_v3', GAJ,
   'About 26 hill chiefdoms that were feudatories of the Gajapatis, bound to supply troops, then tributary zamindars of Khurda and the Mughals (seven of them listed under Ramachandra Deva in 1592) and of the Marathas; tested singly, none is recorded with wars or treaties of its own for a lasting period before the British (I5 V3; under the F1 threshold) (S151 C176 test, recorded in S164)',
   '约26个山地酋邦，先为象王之藩属并须提供兵员，后为库尔达与莫卧儿（1592年其中七家列于罗摩旃陀罗提婆之下）及马拉塔之纳贡地主；逐一检验，英国以前均无持续之自主战和记载（I5 V3；低于F1阈值）（S151 C176检验，S164记录）', src='enwiki;eb1911_orissa')
if A10:
    XC('Kingdom of Khurda', '库尔达王国', 1568, 1804, 'i5_v3', GAJ,
       'Ramachandra Deva of the Bhoi house set up his rule at Khurda and Puri after Mukunda Deva\'s fall (1568), allied with Akbar against the Afghans and in the settlement of 1592 was granted Qila Khurda by Man Singh as a subordinate king of the Mughals (R2 a: I5 V3), with 31 subordinate zamindars; the years before 1592 were under Afghan pressure and are not counted (S164 D10 a). The kingdom\'s independence from the Mughal governors (c. 1717) until Maratha vassalage (1741) and the British conquest (1803–1804) is carried to B16 as a test (S151 C175 test, recorded in S164)',
       '博伊家族之罗摩旃陀罗提婆于穆昆达·提婆败亡（1568年）后据库尔达与普里自立，联阿克巴抗阿富汗人，1592年安置时由曼·辛格授以库尔达堡，为莫卧儿之附属君主（R2 a：I5 V3），辖31家附属地主；1592年以前处阿富汗人压力之下，不计（S164 D10 a）。王国自约1717年脱离莫卧儿总督至马拉塔附庸（1741年）及英国征服（1803—1804年）之年代移至B16检验（S151 C175检验，S164记录）', src='enwiki;eb1911_orissa')
if not A7:
    XC('Rajahmundry Reddi kingdom', '拉贾蒙德里雷迪王国', 1395, 1448, 'i5_v3', ADDS['RED'],
       'The eastern province of the Reddi kingdom, given to Kataya Vema by Kumaragiri (1395); his line held it apart from Kondavidu after 1402 and, from 1423, under Vijayanagara overlordship, until Kapilendra Gajapati took Rajahmundry (1448); counted as a branch of the Kondavidu kingdom and a Vijayanagara dependency rather than a separate state (S164 D7 b)',
       '雷迪王国之东部辖区，鸠摩罗吉里授予卡塔亚·维马（1395年）；1402年后其世系与孔达维杜分立，1423年起在毗奢耶那伽罗宗主下，至迦毗楞陀罗象王取拉贾蒙德里（1448年）止；作为孔达维杜王国之支系与毗奢耶那伽罗之属地，不另立为国（S164 D7 b）', src='enwiki;eb1911_rajahmundry')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s164_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10): the land of every batch polity passed to a polity in the data, except the Khandesh dependency gap
if A5:
    d.add_administration(name_en='Khandesh under the Mughals', name_zh='莫卧儿治下之坎德什', type='protectorate', start=1591, end=1597, admin_polity_ids=MUG, native_polity_id=KHA, present_day_codes='IND',
                         certainty='disputed', source='enwiki;chi3_deccan',
                         note_en='The dependency gap of the Khandesh Sultanate (P00676): Raja Ali Khan accepted Akbar\'s suzerainty (1591), held a mansab of 5000 and served in the Mughal war against Ahmadnagar until his death at Sonpet (1597; S164 D5 a, R2 a).',
                         note_zh='坎德什苏丹国（P00676）之依附中断：拉贾·阿里汗接受阿克巴宗主权（1591年），受五千级曼萨布，参与莫卧儿对艾哈迈德讷格尔之战，至其于松佩特战死（1597年；S164 D5 a，R2 a）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
for pid, name, qid, nen, nzh in [
        (VIJ, 'Vijayanagara Empire', 'Q167639', f'Snapshots 1344–1571 (218.7–567.6 thousand km²; peak 1450–1474); this polity {VIJ_S}–1646, the Aravidu years after 1571 not covered (date_check)', f'快照1344—1571年（21.87—56.76万平方公里；1450—1474年最大）；本政权{VIJ_S}—1646年，1571年后之阿拉维杜年代未涵盖（date_check）'),
        (BAH, 'Bahmani Sultanate', 'Q374521', f'Snapshots 1352–1491 (374.9–470.8 thousand km²); this polity {BAH_S}–{BAH_E}, the Barid rump after 1490 under the Cliopatria "Bidar Sultanate" (date_check)', f'快照1352—1491年（37.49—47.08万平方公里）；本政权{BAH_S}—{BAH_E}年，1490年后之巴里德残余见于Cliopatria“比德尔苏丹国”（date_check）'),
        (AHM, 'Ahmadnagar Sultanate', 'Q400998', 'Snapshots 1492–1652 (56.2–152.7 thousand km²); this polity 1490–1636 (date_check: Cliopatria runs to 1652)', '快照1492—1652年（5.62—15.27万平方公里）；本政权1490—1636年（date_check：Cliopatria延至1652年）'),
        (BER, 'Berar Sultanate', 'Q818666', 'Snapshots 1492–1578 (79.3–80.1 thousand km²); this polity 1490–1574 (date_check)', '快照1492—1578年（7.93—8.01万平方公里）；本政权1490—1574年（date_check）'),
        (BIJ, 'Bijapur Sultanate', 'Q83821', 'Snapshots 1492–1686 (39.6–396.5 thousand km²; the 1670–1686 snapshots, under 40 thousand km², omit the southern conquests)', '快照1492—1686年（3.96—39.65万平方公里；1670—1686年快照不足4万平方公里，未含南方征服地）'),
        (BID, 'Bidar Sultanate', 'Q669317', f'Snapshots 1492–1618 (26.3–63.7 thousand km²); this polity {BID_S}–1619, the 1492–{BID_S} snapshots used for the Bahmani rump (date_check)', f'快照1492—1618年（2.63—6.37万平方公里）；本政权{BID_S}—1619年，1492—{BID_S}年快照用于巴赫曼尼残余（date_check）'),
        (GOL, 'Golconda Sultanate', 'Q1148042', f'Snapshots 1519–1686 (52.4–203.5 thousand km²); this polity {GOL_S}–1687 (date_check)', f'快照1519—1686年（5.24—20.35万平方公里）；本政权{GOL_S}—1687年（date_check）')]:
    d.set_crosswalk(pid, name, relation='same', wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #8 Mughal Empire
RSRC = {MAD: 'enwiki;chi3_south', VIJ: 'enwiki;chi3_south;eb1911_vijayanagar', BAH: 'enwiki;chi3_deccan;eb1911_deccan', KHA: 'enwiki;chi3_deccan;eb1911_burhanpur',
        BER: 'enwiki;eb1911_berar', AHM: 'enwiki;chi3_deccan', BIJ: 'enwiki;eb1911_bijapur', BID: 'enwiki;chi3_deccan', GOL: 'enwiki;eb1911_golconda',
        GAJ: 'enwiki;chi3_south', RED: 'enwiki', MUS: 'enwiki;chi3_deccan', REC: 'enwiki;telangana360_recherla'}
if RAJ:
    RSRC[RAJ] = 'enwiki;eb1911_rajahmundry'
if KHU:
    RSRC[KHU] = 'enwiki'
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in BATCH:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in BATCH:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S164 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
