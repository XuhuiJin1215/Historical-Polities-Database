"""S161 — S3-G04-B9: the Delhi Sultanate, Sindh, Multan and Kashmir, 1003–1593. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S161-G04-B9.md. Template: changes/S160_G04_B8.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the Delhi Sultanate (P00562), the Soomras (P00465), the Sammas (P00654), the Langah Sultanate of Multan (P00720), the
Khanzadas of Mewat (P00671), the Jaunpur Sultanate (P00682), the Kashmir Sultanate (P01381), the Arghuns (P00776) and the
Lohara dynasty (P01376); adds: the Tomaras of Gwalior and (D4 a) the Tarkhans. Records: the Gakhar chiefs of the Salt Range
(C120) and the Dardic Sultanate of Swat (C119). Administrations (W10): (D8 a) Kashmir under Mirza Haidar Dughlat, 1540–1551.

Switches (recommendation first; see the report):
  D1 Lohara dynasty, 1320–1323 (Rinchan): 'a' a phase (Rinchan, a Ladakhi noble in the king's service, seized the existing
     state; the Lohara house returned in 1323: internal takeovers, R2 v1.11) | 'b' a gap, as in the legacy data.
  D2 Jaunpur, start: 'a' 1394 (Malik Sarwar, made governor in 1394, declared his independence: Saeed 1965) | 'b' 1399 (Mubarak
     Shah's coins and khutba in his own name).
  D3 Jaunpur, end: 'a' 1494 (Husain Shah held Bihar as sultan until Sikandar Lodi beat him near Benares; Saeed 1965) | 'b' 1479
     (Bahlul Lodi's capture of Jaunpur).
  D4 Tarkhans (S151 C122): 'a' a new polity 1554–1593 (a new house elected by the nobles, Sindh divided with Bhakkar) | 'b' a
     phase of the Arghun polity (a senior branch of the same Arghun clan, the same state at Thatta).
  D5 Khanzadas of Mewat, start: 'a' 1398 (independent from Timur's invasion; Firuz Shah's grant of 1372 is a fief) | 'b' 1372.
  D6 Soomras, start: 'a' c. 1053 (Sind a nominal Ghaznavid province 1010–1053; the Sumras established in Lower Sind in 1053:
     CHI III) | 'b' c. 1026 (enwiki, after Mahmud's campaign).
  D7 Multan, 1438–1440: 'a' one sultanate of Multan from 1438 (Shaikh Yusuf Qureshi, chosen by the city, then his father-in-law
     Sahra Langah) | 'b' from 1440, the Qureshi interlude as the nominal start.
  D8 Kashmir, 1540–1551: 'a' a gap, with an administration row (Mirza Haidar Dughlat governed as Humayun's vassal) | 'b' no gap:
     Mirza Haidar as effective ruler beside the Shah Mir sultan Nazuk Shah (gov.mon.dual).

Run from the repo root:  python changes/S161_G04_B9.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S161_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S161')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
DEL, SOO, SAM, LAN, MWT, JAU, KAS, ARG, LOH = ('P00562', 'P00465', 'P00654', 'P00720', 'P00671', 'P00682', 'P01381', 'P00776', 'P01376')
LEGACY = [DEL, SOO, SAM, LAN, MWT, JAU, KAS, ARG, LOH]
GHU, GHA, MON, CHG, MEW, HOY, PAN, KAK, MAD, BAH, BEN, TIM, MUG, MAL, UTP, YAR, GUJ, SEU, KMP, EGA = (
    'P00323', 'P00433', 'P00561', 'P00574', 'P00255', 'P00417', 'P01371', 'P00540', 'P00636', 'P00648', 'P00656', 'P00666',
    'P00782', 'P00695', 'P00349', 'P00770', 'P00683', 'P00546', 'P01705', 'P00494')
TAG = ('S3-G04-B9 (S161): ', 'S3-G04-B9（S161）：')
JA_S = 1394 if A2 else 1399
JA_E = 1494 if A3 else 1479
MW_S = 1398 if A5 else 1372
SO_S = 1053 if A6 else 1026
LA_S = 1438 if A7 else 1440

# ------------------------------------------------------------------ sources
for args in [
        ('chi3_sind', 'W. Haig (ed.), The Cambridge History of India, vol. 3: Turks and Afghans (1928), ch. XIX "Sind and Multan" (read at cristoraul.org)', 'https://cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/Turks-and-Afghans/19-HISTORY-OF-INDIA-SIND-AND-MULTAN.html', DATE,
         'Read: Sind a nominal province of Ghazni from 1010 to 1053, when the Sumras, a native Rajput tribe of Lower Sind, established themselves there; the Sammas rose about 1336, paid tribute to Muhammad Tughluq and were compelled by Firuz to return to allegiance, then ruled as independent sovereigns; Shaikh Yusuf Quraishi chosen ruler of Multan in 1438, deposed by Sahra Langah in 1440, who died in 1456; Husain I died 31 August 1502; Mahmud poisoned in 1527; Multan fell to Shah Husain Arghun in 1528; Shah Beg conquered Sind in 1521; Shah Husain died 1556; Mirza Isa Tarkhan elected by the nobles; Akbar\'s conquest of lower Sind 1591; Jani Beg and Ghazi Beg Mughal governors'),
        ('chi3_kashmir', 'W. Haig (ed.), The Cambridge History of India, vol. 3: Turks and Afghans (1928), ch. XII "The Kingdom of Kashmir" (read at cristoraul.org)', 'https://cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/Turks-and-Afghans/12-HISTORY-OF-INDIA-THE-KINGDOM-OF-KASHMIR.html', DATE,
         'Read: Rinchan, a Tibetan in the service of the king, overthrew him, accepted Islam and made Shah Mir his minister; Udayana Deva returned and married Kota Devi; Shah Mir took the throne as Shams al-Din (dated 1346 in this older chronology; 1339 in Jonaraja as read by Hasan); Zain al-Abidin; Mirza Haidar Dughlat entered Srinagar on 22 November 1540 after promising Humayun to govern Kashmir as his vassal and was killed in 1551; Ghazi Khan Chak dethroned Habib Shah in 1561; Akbar\'s forces took Kashmir in 1586 and Yaqub submitted on 8 August 1589'),
        ('chi3_native', 'W. Haig (ed.), The Cambridge History of India, vol. 3: Turks and Afghans (1928), ch. XX "The native states of northern India from A.D. 1000 to 1526" (read at cristoraul.org)', 'https://cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/Turks-and-Afghans/20-HISTORY-OF-INDIA-THE-NATIVE-STATES-OF-NORTHERN-INDIA_AD-1000-1526.html', DATE,
         'Read: Gwalior taken by the Tomar Har Singh when the kingdom of Delhi fell to pieces after Timur\'s invasion; defended against Mallu in 1402 and 1403; Sayyid expeditions for tribute in 1416, 1427 and 1432; Hushang Shah of Malwa\'s siege of 1423; Man Singh (1486–1517); Ibrahim Lodi took Gwalior in 1518; Bahadur Nahar of Mewat, one of the most powerful chiefs near Delhi at the time of Timur\'s invasion'),
        ('saeed_jaunpur', 'M. M. Saeed, The Sultanate of Jaunpur, PhD thesis, SOAS University of London (1965), abstract (eprints.soas.ac.uk/28513)', 'https://eprints.soas.ac.uk/28513', DATE,
         'Read through a search extract of the abstract: Malik Sarwar was appointed governor of Zafarabad and Jaunpur in 1394, where he declared his independence and ruled up to 1399; Ibrahim Shah ruled 1401–1440; Husain Shah ruled in Jaunpur from 1458 to 1483 and in Bihar from 1483 to 1495 and died in 1505 at Colgong'),
        ('asi20_cunningham', 'A. Cunningham (dir.), Archaeological Survey of India, Report of a tour in Eastern Rajputana, vol. 20 (read through a search extract)', 'https://cdn.exoticindia.com/book/details/asi-report-of-tour-in-eastern-rajputana-volume-xx-azb504/', DATE,
         'Read through a search extract: the Muslim Meos "remained virtually independent from the time of Timur\'s invasion until the conquest of Northern India by Babar"; Bahadur Khan Nahar, founder of the Khanzada dynasty of Mewat, secured the favour of Timur'),
        ('britannica_sumra', 'Encyclopaedia Britannica, "Sumra family" (read through a search extract)', 'https://www.britannica.com/topic/Sumra-family', DATE,
         'Read through a search extract: the dynasty under which Lower Sindh appears to have gained its independence in the 11th century; given an Arab pedigree by its chroniclers but probably of Rajput origin'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places, titles)
for tid, lat, lon, qid, title in [('place.samanagar', '24.7461', '67.9244', 'Q27212', 'Thatta'), ('place.jaunpur', '25.73', '82.68', 'Q1025475', 'Jaunpur, Uttar Pradesh'),
                                  ('place.alwar', '27.55', '76.636', 'Q2722762', 'Alwar'), ('place.thari', '24.6572', '68.8406', 'Q2625289', 'Badin')]:
    d.set_term('places', tid, lat=lat, lon=lon, wikidata=qid, source=W, reason=f'coordinates and QID from the English Wikipedia API ({title}; S161)')
d.set_term('places', 'place.bukkur', lat='27.7061', lon='68.8483', source=W, reason='hand point at Sukkur for the Bukkur island fort (the enwiki article "Bukkur" has no coordinates; S161)')
d.set_term('places', 'place.srinagar', note_en='Pravarapura-Srinagara, seat of the Karkota kings before Parihāsapura and of the Lohara kings and the sultans of Kashmir',
           note_zh='钵罗婆罗补罗—室利那揭罗，卡尔科塔诸王迁都波利诃娑补罗前之驻地，亦为洛哈拉诸王与克什米尔苏丹之都', source=W, reason='the same city served the Lohara kings and the sultans (S161)')
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.gopachala', 'Gopācala', '瞿波遮罗', 'Gwalior Fort', '瓜廖尔堡', 'IND', '26.2303', '78.1689', 'Q2487545', 'The hill fort of Gwalior, capital of the Tomara rajas', '瓜廖尔山堡，托马拉诸罗阇之都'),
        ('place.agra', 'Agra', '阿格拉', 'Agra', '阿格拉', 'IND', '27.18', '78.02', 'Q42941', 'Founded as a capital by Sikandar Lodi (1504–1506)', '西坎达尔·洛迪所建之都（1504—1506年）'),
        ('place.kotla_mewat', 'Kotla', '科特拉', 'Kotla (Nuh district)', '科特拉（努赫县）', 'IND', '27.9989', '76.9448', 'Q105393829', 'Fort of Bahadur Nahar by the Kotla lake, the first seat of the Khanzadas of Mewat', '巴哈杜尔·纳哈尔于科特拉湖畔之堡，米瓦特汗扎达之初驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
d.add_term('titles', id='title.rayat_i_ala', en='Rayat-i-Ala', zh='高旗', gender='m', source=W,
           note_en='"Exalted standards": the style of Khizr Khan, who ruled Delhi as the Timurids\' deputy without the title of sultan (1414–1421)',
           note_zh='意为“崇高之旗”：赫兹尔汗以帖木儿王朝代理人身份统治德里而不称苏丹时之称号（1414—1421年）')
d.add_term('titles', id='title.mirza', en='Mirza', zh='米尔扎', gender='m', source=W, note_en='Persian princely title (from amīrzāda), used by the Arghun and Tarkhan rulers of Sindh', note_zh='波斯王子称号（源自amīrzāda），信德之阿鲁浑与塔尔汗统治者所用')

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(DEL, enwiki='Delhi Sultanate', wikidata='Q229411', present_day_codes='IND;PAK;BGD', source=W)
d.set_polity(SOO, enwiki='Soomra dynasty', wikidata='Q3042057', founder_en='Bhūngar I' if A6 else 'Sūmar', founder_zh='布恩伽尔一世' if A6 else '苏马尔',
             evidence_tier='B', present_day_codes='PAK', source='enwiki;chi3_sind;britannica_sumra')
d.set_polity(SAM, enwiki='Samma dynasty', wikidata='Q27260', founder_en='Jām Unar', founder_zh='贾姆·乌纳尔', present_day_codes='PAK', source=W)
d.set_polity(LAN, enwiki='Langah Sultanate', wikidata='Q110608382', founder_en='Shaikh Yūsuf Qureshī' if A7 else 'Sahra Langāh (Quṭb al-Dīn Maḥmūd)',
             founder_zh='谢赫·优素福·古莱氏' if A7 else '萨赫拉·朗迦（古特卜丁·马哈茂德）', present_day_codes='PAK', source='enwiki;chi3_sind')
d.set_polity(MWT, enwiki='Khanzadas of Mewat', wikidata='Q48999255', founder_en='Bahādur Nāhar (Nāhar Khān)', founder_zh='巴哈杜尔·纳哈尔（纳哈尔汗）', present_day_codes='IND', source=W)
d.set_polity(JAU, enwiki='Jaunpur Sultanate', wikidata='Q167134', founder_en='Malik Sarwar' if A2 else 'Mubārak Shāh', founder_zh='马利克·萨尔瓦尔' if A2 else '穆巴拉克沙',
             present_day_codes='IND', source='enwiki;saeed_jaunpur')
d.set_polity(KAS, enwiki='Kashmir Sultanate', wikidata='Q123027565', present_day_codes='IND;PAK', source=W)
d.set_polity(ARG, enwiki='Arghun dynasty', wikidata='Q4789547', founder_en='Shāh Beg Arghūn', founder_zh='沙·贝格·阿鲁浑', present_day_codes='PAK', source=W)
d.set_polity(LOH, enwiki='Lohara dynasty', wikidata='Q1315339', founder_en='Saṃgrāmarāja', founder_zh='僧伽罗摩罗阇', present_day_codes='IND;PAK', source=W)
for pid, en, zh, s, e, nen, nzh in [
        (SOO, 'Sumra dynasty', '苏姆拉王朝', '', '', 'Also spelled Soomro or Sumra', '亦拼作Soomro或Sumra'),
        (SAM, 'Sammas of Sindh', '信德的萨马', '', '', 'The Jams of Sindh at Thatta', '塔塔之信德诸贾姆'),
        (LAN, 'Sultanate of Multan', '木尔坦苏丹国', '', '', 'The independent kingdom of Multan, ruled by the Langah house from 1440', '木尔坦独立王国，1440年起由朗迦家族统治'),
        (MWT, 'Mewat State', '米瓦特邦', '', '', 'The kingdom of the Khanzada walis of Mewat', '米瓦特汗扎达诸瓦利之王国'),
        (JAU, 'Sharqi dynasty', '沙尔基王朝', '', '', 'The "Eastern" sultans of Jaunpur', '江布尔之“东方”苏丹'),
        (LOH, 'Second Lohara dynasty', '第二洛哈拉王朝', 1101, 1172, 'The side branch of Uccala and Sussala', '乌恰拉与苏萨拉之旁支'),
        (LOH, 'Vuppadeva dynasty', '武帕提婆王朝', 1172, 1320, 'The kings from Vuppadeva to Suhadeva, after the end of the Lohara line', '洛哈拉一系终结后自武帕提婆至苏哈提婆诸王')]:
    d.add_name(pid, 'alternative', en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='', ep='', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
# Delhi Sultanate
sspan(DEL, 1206, 1526, 'enwiki;chi3_native',
      'one sultanate across the Mamluk (1206), Khalji (1290), Tughlaq (1320), Sayyid (1414) and Lodi (1451) dynasties, each of which took power from inside the state (R2 v1.11, S25). Qutb al-Din Aibak, the Ghurid governor of the Indian conquests, assumed power at Lahore on the death of Muhammad of Ghor (1206); Iltutmish made Delhi the capital; the sultanate reached its greatest extent under Alauddin Khalji and Muhammad bin Tughluq, lost the Deccan and Bengal in the 1330s–1350s, was sacked by Timur (1398) and reduced to Delhi and the Punjab, and ended with Ibrahim Lodi\'s defeat and death at Panipat (1526). Timur\'s sack (December 1398) is not a gap: Delhi had a government of its own within the year (§3.3a). Khizr Khan (1414–1421) ruled as the Timurids\' deputy (Rayat-i-Ala) and had the khutba read for Shah Rukh, a nominal suzerainty that does not disqualify (I1). ' + TIER('A', 'first contemporary record the Tabaqat-i Nasiri of Minhaj al-Siraj (1260) and the coins of Iltutmish.', '最早同时代记载为明哈吉之《纳西尔史话》（1260年）与伊勒图特米什之钱币。')[0],
      '一个苏丹国，历马穆鲁克（1206年）、卡尔吉（1290年）、图格鲁克（1320年）、赛义德（1414年）与洛迪（1451年）诸王朝，皆自国内掌权（R2 v1.11，S25）。古尔印度征服地之总督库特布丁·艾伊拜克于古尔之穆罕默德死时在拉合尔掌权（1206年）；伊勒图特米什以德里为都；苏丹国于阿拉丁·卡尔吉与穆罕默德·本·图格鲁克时疆域最广，1330—1350年代失德干与孟加拉，遭帖木儿劫掠（1398年）后缩至德里与旁遮普，至易卜拉欣·洛迪于帕尼帕特战败身死（1526年）而终。帖木儿之劫掠（1398年12月）不计为中断：德里一年内即有本国政府（§3.3a）。赫兹尔汗（1414—1421年）以帖木儿王朝代理人（高旗）身份统治，呼图白为沙哈鲁诵读，属名义宗主，不影响资格（I1）。' + TIER('A', '', '最早同时代记载为明哈吉之《纳西尔史话》（1260年）与伊勒图特米什之钱币。')[1], ep='')
# Soomras
SOT = TIER('B', 'the first contemporary record of a Soomra ruler is the submission of the lord of Debal to Iltutmish (1228) in the Tabaqat-i Nasiri, after the midpoint of the span; the earlier kings are known from later chronicles (the history of Sind in this period is "fragmentary and obscure": CHI III).',
           '最早同时代记载之苏姆拉统治者为《纳西尔史话》所载德巴尔之主降伊勒图特米什（1228年），已过本政权年代之中点；更早诸王见于后世编年（此期信德史“零碎而晦暗”：《剑桥印度史》第3卷）。')
SOB = ('through the Ghurid conquest of Debal (1182) and the submission to Iltutmish (1228), after which the Soomra kings paid tribute to Delhi while keeping their own house and army, to the rise of the Sammas, seen in rebellion by Ibn Battuta (1333), and their seizure of Thatta (1351). Nominal end: 1440 (a Soomra line held Umarkot until 1440)',
       '经古尔攻取德巴尔（1182年）与降伊勒图特米什（1228年）——此后苏姆拉诸王向德里纳贡而仍保有本家与军队——至萨马之兴起（伊本·白图泰1333年见其叛乱）与萨马取塔塔（1351年）止。名义终止：1440年（苏姆拉一支据乌默尔果德至1440年）')
if A6:
    sspan(SOO, 1053, 1351, 'enwiki;chi3_sind;britannica_sumra',
          'the Soomra kingdom of Lower Sindh, counted from c. 1053 (S161 D6 a), when the Sumras, a native tribe of Lower Sind, established themselves after Sind had been a nominal province of Ghazni since Mahmud\'s conquest (1010–1053: CHI III), ' + SOB[0] + '. Nominal start: c. 1026 (the fall of the Habbarids after Mahmud of Ghazni\'s campaign, the date of the enwiki list). ' + SOT[0],
          '下信德之苏姆拉王国，自约1053年起计（S161 D6 a），时下信德土著部族苏姆拉自立——此前自马哈茂德征服起信德为伽色尼名义行省（1010—1053年：《剑桥印度史》第3卷）——' + SOB[1] + '。名义起始：约1026年（伽色尼之马哈茂德出征后哈巴里覆亡，英文维基王表所用年份）。' + SOT[1], cert='disputed', sp='circa', ep='circa')
else:
    sspan(SOO, 1026, 1351, 'enwiki;britannica_sumra',
          'the Soomra kingdom of Lower Sindh, counted from c. 1026 (S161 D6 b), when the Soomras rose in the vacuum left by the fall of the Habbarids after Mahmud of Ghazni\'s campaign (enwiki), ' + SOB[0] + '. ' + SOT[0],
          '下信德之苏姆拉王国，自约1026年起计（S161 D6 b），时伽色尼之马哈茂德出征后哈巴里覆亡，苏姆拉乘虚而起（英文维基），' + SOB[1] + '。' + SOT[1], cert='disputed', sp='circa', ep='circa')
# Sammas
sspan(SAM, 1351, 1524, 'enwiki;chi3_sind',
      'the Samma kingdom of Sindh with its capital at Samanagar (Thatta), counted from 1351, when Jam Unar, after the Samma rising against the Soomras and Delhi, declared his independence at the death of Muhammad bin Tughluq in Sindh, through Firuz Shah Tughluq\'s sieges of Thatta (1365–1367), after which the Jams paid tribute to Delhi while their own house kept the throne (Firuz set up Banbhina\'s brother: investiture, not a gap), the full independence after Firuz\'s death and Timur\'s invasion (CHI III), and the long reign of Jam Nizam al-Din (Nindo), to Shah Beg Arghun\'s conquest (1520–1521) and the flight of Jam Firuz to Gujarat (1524). Nominal start: c. 1336 (the Sammas took Thatta from the Soomras "about 1336": CHI III; Ibn Battuta saw them in rebellion in 1333). ' + TIER('A', 'first contemporary record Ibn Battuta\'s account of the Samma rising (1333) and the Tughluq chronicles of Firuz\'s Sindh campaign.', '最早同时代记载为伊本·白图泰所记萨马之起事（1333年）及图格鲁克编年所载菲鲁兹之信德之役。')[0],
      '信德之萨马王国，都萨马纳格尔（塔塔），自1351年起计，时萨马起而反抗苏姆拉与德里之后，贾姆·乌纳尔于穆罕默德·本·图格鲁克死于信德之际宣布独立，经菲鲁兹·沙·图格鲁克围塔塔（1365—1367年）——此后诸贾姆向德里纳贡而王位仍在本家（菲鲁兹立班比纳之弟：属授封，不计为中断）——菲鲁兹死及帖木儿入侵后完全独立（《剑桥印度史》第3卷），及贾姆·尼扎姆丁（宁多）之长期统治，至沙·贝格·阿鲁浑之征服（1520—1521年）与贾姆·菲鲁兹逃往古吉拉特（1524年）止。名义起始：约1336年（萨马“约1336年”自苏姆拉手中取塔塔：《剑桥印度史》第3卷；伊本·白图泰1333年见其叛乱）。' + TIER('A', '', '最早同时代记载为伊本·白图泰所记萨马之起事（1333年）及图格鲁克编年所载菲鲁兹之信德之役。')[1], ep='circa')
# Multan
LAT = TIER('A', 'first contemporary record the Tarikh-i Mubarak Shahi of Yahya Sirhindi (c. 1434) on the independence of Multan, and the Delhi chronicles of the Langah wars.', '最早同时代记载为叶海亚·锡尔欣迪之《穆巴拉克沙史》（约1434年）所记木尔坦之独立及德里编年所载朗迦之战。')
LAB = ('through the reign of Husain I (1456–1502), who annexed Shorkot and Karor, repulsed the Delhi armies of Tatar Khan and Barbak Shah and settled Baloch tribes in the Derajat, and Mahmud, who lost Shorkot to Daulat Khan Lodi, to the siege of Multan by Shah Husain Arghun and its fall (1528: CHI III). Nominal end: 1530 (Langar Khan expelled the Arghun governor and submitted to Kamran Mirza)',
       '经侯赛因一世（1456—1502年）——兼并肖尔果德与卡罗尔，击退德里鞑靼汗与巴尔巴克沙之军，安置俾路支部族于德拉贾特——及失肖尔果德于道拉特汗·洛迪之马哈茂德，至沙·侯赛因·阿鲁浑围木尔坦而城陷（1528年：《剑桥印度史》第3卷）止。名义终止：1530年（兰加尔汗逐阿鲁浑总督，归附卡姆兰·米尔扎）')
if A7:
    sspan(LAN, 1438, 1528, 'enwiki;chi3_sind',
          'the independent sultanate of Multan, counted from 1438 (S161 D7 a), when the city, free of Delhi since Timur\'s invasion, chose Shaikh Yusuf Qureshi of the house of Bahauddin Zakariya as its ruler; in 1440 his father-in-law Sahra, chief of the Langah, seized the city by stratagem and reigned as Sultan Qutb al-Din (a change of house inside the state, R2 v1.11), ' + LAB[0] + '. ' + LAT[0],
          '木尔坦独立苏丹国，自1438年起计（S161 D7 a），时自帖木儿入侵起即脱离德里之木尔坦城推举巴哈丁·扎卡里亚家族之谢赫·优素福·古莱氏为统治者；1440年其岳父、朗迦首领萨赫拉以计取城，称苏丹古特卜丁（国内之易姓，R2 v1.11），' + LAB[1] + '。' + LAT[1], cert='probable', ep='')
else:
    sspan(LAN, 1440, 1528, 'enwiki;chi3_sind',
          'the Langah sultanate of Multan, counted from 1440 (S161 D7 b), when Sahra, chief of the Langah, deposed Shaikh Yusuf Qureshi by stratagem and reigned as Sultan Qutb al-Din (CHI III; enwiki gives 1445), ' + LAB[0] + '. Nominal start: 1438 (Multan, free of Delhi since Timur\'s invasion, chose Shaikh Yusuf Qureshi as its ruler). ' + LAT[0],
          '木尔坦之朗迦苏丹国，自1440年起计（S161 D7 b），时朗迦首领萨赫拉以计废谢赫·优素福·古莱氏，称苏丹古特卜丁（《剑桥印度史》第3卷；英文维基作1445年），' + LAB[1] + '。名义起始：1438年（自帖木儿入侵起即脱离德里之木尔坦推举谢赫·优素福·古莱氏为统治者）。' + LAT[1], cert='probable', ep='')
# Mewat
MWB = ('through the Sayyid expeditions for tribute (1421–1432), the wars of Jalal Khan and Ahmad Khan with Delhi and Ahmad Khan\'s submission to Bahlul Lodi, to Hasan Khan Mewati, who styled himself Shah-e-Mewat, allied with Rana Sanga against Babur and was killed at Khanwa (1527), after which Mewat became part of the Mughal Empire',
       '经赛义德诸苏丹征贡之役（1421—1432年），贾拉尔汗与艾哈迈德汗与德里之战及艾哈迈德汗归附巴赫鲁尔·洛迪，至自称米瓦特沙、联合拉纳·桑伽抗巴布尔而战死于坎瓦（1527年）之哈桑汗·梅瓦提止，此后米瓦特并入莫卧儿帝国')
MWT_T = TIER('A', 'first contemporary record Timur\'s account of his embassy to Bahadur Nahar at Kotla (1398) and Yahya Sirhindi\'s Tarikh-i Mubarak Shahi.', '最早同时代记载为帖木儿所记遣使科特拉之巴哈杜尔·纳哈尔（1398年）及叶海亚·锡尔欣迪之《穆巴拉克沙史》。')
if A5:
    sspan(MWT, 1398, 1527, 'enwiki;chi3_native;asi20_cunningham',
          'the Khanzada kingdom of Mewat, counted from 1398 (S161 D5 a), when Bahadur Nahar of Kotla, one of the most powerful chiefs near Delhi, dealt with Timur on his own account and the Meos "remained virtually independent from the time of Timur\'s invasion until the conquest of Northern India by Babar" (ASI 20), ' + MWB[0] + '. Nominal start: 1372 (Firuz Shah Tughluq\'s grant of the lordship of Mewat to Nahar Khan, a fief of the sultanate). ' + MWT_T[0],
          '米瓦特之汗扎达王国，自1398年起计（S161 D5 a），时德里附近最强首领之一、科特拉之巴哈杜尔·纳哈尔自与帖木儿交涉，梅奥人“自帖木儿入侵至巴布尔征服北印度事实上独立”（《印度考古调查报告》第20卷），' + MWB[1] + '。名义起始：1372年（菲鲁兹·沙·图格鲁克以米瓦特领主之位授纳哈尔汗，为苏丹国之封地）。' + MWT_T[1], cert='disputed', ep='')
else:
    sspan(MWT, 1372, 1527, 'enwiki;chi3_native',
          'the Khanzada kingdom of Mewat, counted from 1372 (S161 D5 b), when Firuz Shah Tughluq granted the lordship of Mewat to Nahar Khan, who founded a hereditary house that acted on its own account after Timur\'s invasion, ' + MWB[0] + '. ' + MWT_T[0],
          '米瓦特之汗扎达王国，自1372年起计（S161 D5 b），时菲鲁兹·沙·图格鲁克以米瓦特领主之位授纳哈尔汗，其所建世袭家族于帖木儿入侵后自主行事，' + MWB[1] + '。' + MWT_T[1], cert='disputed', ep='')
# Jaunpur
JAB = ('through Ibrahim Shah (1402–1440), who extended his rule from Kannauj to Bihar, threatened Bengal and made Jaunpur a centre of Islamic learning and of the Sharqi style, Mahmud Shah\'s siege of Delhi (1452) and the long wars of Husain Shah with Bahlul Lodi',
       '经伊卜拉欣沙（1402—1440年）——统治自曲女城伸至比哈尔，威胁孟加拉，使江布尔成为伊斯兰学术与沙尔基风格之中心——马哈茂德沙围德里（1452年）及侯赛因沙与巴赫鲁尔·洛迪之长期战争')
JAT = TIER('A', 'first contemporary record the coins of Mubarak Shah (1399) and the Tarikh-i Mubarak Shahi of Yahya Sirhindi.', '最早同时代记载为穆巴拉克沙之钱币（1399年）及叶海亚·锡尔欣迪之《穆巴拉克沙史》。')
JA_START = (('the Sharqi sultanate of Jaunpur, counted from 1394 (S161 D2 a), when Malik Sarwar, the wazir of the Tughluq sultans, was made governor of Jaunpur with the title Malik al-Sharq and declared his independence (Saeed 1965), extending his rule over Kara, Awadh and Bihar and receiving tribute from the Rai of Jajnagar and the ruler of Lakhnauti; his adopted son Mubarak Shah struck coins in his own name (1399), ',
             '江布尔之沙尔基苏丹国，自1394年起计（S161 D2 a），时图格鲁克诸苏丹之瓦齐尔马利克·萨尔瓦尔受封江布尔总督，号东方之主，宣布独立（萨伊德1965年），统治扩及卡拉、阿瓦德与比哈尔，受贾杰纳加尔罗阇与勒克瑙蒂统治者之贡；其养子穆巴拉克沙以己名铸钱（1399年），', '', '')
            if A2 else
            ('the Sharqi sultanate of Jaunpur, counted from 1399 (S161 D2 b), when Mubarak Shah, the adopted son of the governor Malik Sarwar, had the khutba read and coins struck in his own name, ',
             '江布尔之沙尔基苏丹国，自1399年起计（S161 D2 b），时总督马利克·萨尔瓦尔之养子穆巴拉克沙以己名诵读呼图白并铸钱，',
             'Nominal start: 1394 (Malik Sarwar made governor of Jaunpur with the title Malik al-Sharq; he acted for himself after Timur\'s invasion). ', '名义起始：1394年（马利克·萨尔瓦尔受封江布尔总督，号东方之主；帖木儿入侵后自主行事）。'))
JA_END = (('; Bahlul Lodi took Jaunpur (1479), and Husain Shah held Bihar as sultan until Sikandar Lodi defeated him near Benares (1494; S161 D3 a). Nominal end: 1505 (Husain Shah died at Kahalgaon under the protection of the sultan of Bengal)',
           '；巴赫鲁尔·洛迪取江布尔（1479年），侯赛因沙仍以苏丹据比哈尔，至西坎达尔·洛迪于贝拿勒斯附近败之（1494年；S161 D3 a）止。名义终止：1505年（侯赛因沙卒于孟加拉苏丹庇护下之卡哈尔冈）')
          if A3 else
          ('; to Bahlul Lodi\'s capture of Jaunpur (1479; S161 D3 b). Nominal end: 1494 (Husain Shah held part of Bihar until Sikandar Lodi defeated him near Benares; he died at Kahalgaon in 1505)',
           '；至巴赫鲁尔·洛迪取江布尔（1479年；S161 D3 b）止。名义终止：1494年（侯赛因沙据比哈尔一部，至西坎达尔·洛迪于贝拿勒斯附近败之；1505年卒于卡哈尔冈）'))
sspan(JAU, JA_S, JA_E, 'enwiki;saeed_jaunpur', JA_START[0] + JAB[0] + JA_END[0] + '. ' + JA_START[2] + JAT[0],
      JA_START[1] + JAB[1] + JA_END[1] + '。' + JA_START[3] + JAT[1], cert='probable', ep='circa' if A3 else '')
# Kashmir Sultanate
KAB = ('the Kashmir Sultanate, from Shah Mir, a minister who seized the throne from Queen Kota Rani (1339), through the conquests of Shihab al-Din, the reign of Sikandar, the long reign of Zain al-Abidin (1418–1470) and the civil wars of his successors',
       '克什米尔苏丹国，自夺女王科塔·拉尼之位之大臣沙米尔（1339年）起，经希哈卜丁之征服、西坎达尔之治、扎因-乌尔-阿比丁之长期统治（1418—1470年）及其继承者之内战')
KAE = ('the Chak nobles, who dethroned the last Shah Mir sultan Habib Shah (1561, an internal takeover, R2 v1.11), Mubarak Baihaqi\'s brief rule (1579) and Yusuf Shah\'s surrender to the army of Akbar (1586). Nominal end: 1589 (Yaqub Shah Chak resisted until he submitted to Akbar)',
       '查克贵族废沙米尔末代苏丹哈比卜沙（1561年，国内夺权，R2 v1.11），穆巴拉克·拜哈奇之短暂统治（1579年），及优素福沙降于阿克巴之军（1586年）。名义终止：1589年（叶尔孤白沙·查克抵抗至降于阿克巴）')
KAT = TIER('A', 'first contemporary record the Rajatarangini of Jonaraja (written 1411–1459).', '最早同时代记载为乔纳罗阇之《王河》（作于1411—1459年）。')
if A8:
    sspan(KAS, 1339, 1540, 'enwiki;chi3_kashmir', KAB[0] + ', to Mirza Haidar Dughlat\'s occupation of Srinagar (22 November 1540). The dates follow Jonaraja (CHI III gives 1346 for Shah Mir in an older reckoning). ' + KAT[0],
          KAB[1] + '，至米尔扎·海达尔·杜格拉特占领斯利那加（1540年11月22日）止。年份从乔纳罗阇（《剑桥印度史》第3卷按旧推算作沙米尔1346年）。' + KAT[1], cert='probable', ep='exact')
    d.set_span(KAS, 2, start=1551, end=1586, start_precision='', end_precision='', certainty='probable', source='enwiki;chi3_kashmir',
               note_en='After a gap (1540–1551: Mirza Haidar Dughlat governed Kashmir as the vassal of the Mughal Humayun, with the khutba and coins in Humayun\'s name and the Shah Mir Nazuk Shah as a figurehead), the Kashmiri nobles rose and Mirza Haidar was killed (1551); the Shah Mir sultans returned as the nominees of the nobles, then ' + KAE[0] + '. The years of Mirza Haidar are an administration of the Mughal Empire (S161 D8 a).',
               note_zh='经中断（1540—1551年：米尔扎·海达尔·杜格拉特以莫卧儿胡马雍藩臣身份治理克什米尔，呼图白与钱币用胡马雍之名，以沙米尔家之纳祖克沙为傀儡）后，克什米尔贵族起事，米尔扎·海达尔被杀（1551年）；沙米尔诸苏丹以贵族所立者复位，继而' + KAE[1] + '。米尔扎·海达尔诸年为莫卧儿帝国之管辖地（S161 D8 a）。')
else:
    d.set_span(KAS, 1, end=1551, source='enwiki;chi3_kashmir')
    d.join_spans(KAS, source=W, reason='Mirza Haidar ruled through the Shah Mir sultan Nazuk Shah (S161 D8 b)')
    sspan(KAS, 1339, 1586, 'enwiki;chi3_kashmir', KAB[0] + '; Mirza Haidar Dughlat, who had promised Humayun to govern Kashmir as his vassal, ruled as effective ruler beside the Shah Mir sultan Nazuk Shah (1540–1551; S161 D8 b: the title rule, R2 v1.10, keeps the polity while a sultan of the house reigns), then ' + KAE[0] + '. The dates follow Jonaraja (CHI III gives 1346 for Shah Mir). ' + KAT[0],
          KAB[1] + '；曾许胡马雍以藩臣身份治理克什米尔之米尔扎·海达尔·杜格拉特在沙米尔家苏丹纳祖克沙之侧为实际统治者（1540—1551年；S161 D8 b：本家苏丹在位，按称号规则R2 v1.10政权延续），继而' + KAE[1] + '。年份从乔纳罗阇（《剑桥印度史》第3卷作沙米尔1346年）。' + KAT[1], cert='probable', ep='')
# Arghuns
ARB = ('the Arghun kingdom of Sindh, from Shah Beg Arghun, son of the Timurid governor of Kandahar Dhu\'l-Nun Beg, who conquered Sindh from Jam Firuz (1520–1521) and made Bukkur his capital as Babur pressed Kandahar, through Shah Husain, who had the khutba read in Babur\'s name (a nominal suzerainty, I1), took Multan from the Langahs (1528) and kept Humayun out of Sindh (1541–1543)',
       '信德之阿鲁浑王国，自坎大哈帖木儿总督祖农·贝格之子沙·贝格·阿鲁浑起——其于巴布尔进逼坎大哈之际自贾姆·菲鲁兹手中征服信德（1520—1521年），以巴库尔为都——经以巴布尔之名诵读呼图白（名义宗主，I1）、自朗迦取木尔坦（1528年）并拒胡马雍于信德之外（1541—1543年）之沙·侯赛因')
ART = TIER('A', 'first contemporary record Babur\'s memoirs (Baburnama) and the coins of Shah Husain.', '最早同时代记载为巴布尔回忆录（《巴布尔纳玛》）及沙·侯赛因之钱币。')
ARN = ('Nominal start: c. 1479 (Dhu\'l-Nun Beg Arghun, Timurid governor of Kandahar, expanded on his own; Kandahar was lost to Babur in 1522). ', '名义起始：约1479年（坎大哈帖木儿总督祖农·贝格·阿鲁浑自行扩张；坎大哈1522年失于巴布尔）。')
TARB = ('Mirza Muhammad Isa Tarkhan, of the senior branch of the Arghun clan, elected by the nobles of Sindh as Shah Husain sank into illness (1554), who held lower Sindh at Thatta after a civil war while Sultan Mahmud kept upper Sindh at Bukkur, through Muhammad Baqi and Jani Beg, to the Mughal conquest under Abd al-Rahim Khan-i-Khanan (1591–1593). Nominal end: 1612 (Jani Beg and his son Ghazi Beg governed Sindh as Mughal governors)',
        '阿鲁浑氏长房之米尔扎·穆罕默德·伊萨·塔尔汗，于沙·侯赛因病重时为信德贵族所推举（1554年），内战后据塔塔之下信德，苏丹马哈茂德则据巴库尔之上信德，经穆罕默德·巴基与贾尼·贝格，至阿卜杜勒·拉希姆汗汗之莫卧儿征服（1591—1593年）止。名义终止：1612年（贾尼·贝格及其子加齐·贝格以莫卧儿总督身份治理信德）')
if A4:
    sspan(ARG, 1520, 1554, 'enwiki;chi3_sind', ARB[0] + ', to the election of Mirza Isa Tarkhan by the nobles (1554). The Tarkhans are stored as a separate polity (S161 D4 a). ' + ARN[0] + 'Nominal end: 1556 (Shah Husain died in the part of Sindh left to him). ' + ART[0],
          ARB[1] + '，至贵族推举米尔扎·伊萨·塔尔汗（1554年）止。塔尔汗另立为政权（S161 D4 a）。' + ARN[1] + '名义终止：1556年（沙·侯赛因卒于其所余之信德一部）。' + ART[1], cert='probable', sp='', ep='')
else:
    sspan(ARG, 1520, 1593, 'enwiki;chi3_sind', ARB[0] + '; then ' + TARB[0] + '. The Tarkhan accession is a takeover by a branch of the Arghun clan inside the state and is stored as a phase (S161 D4 b, R2 v1.11). ' + ARN[0] + ART[0],
          ARB[1] + '；继而' + TARB[1] + '。塔尔汗即位为阿鲁浑氏一支于国内之夺权，记为阶段（S161 D4 b，R2 v1.11）。' + ARN[1] + ART[1], cert='probable', sp='', ep='')
    d.add_name(ARG, 'alternative', 'Tarkhan dynasty', '塔尔汗王朝', start=1554, end=1593, source=W, note_en='The Tarkhan branch on the throne of Thatta, 1554–1593 (S161 D4 b)', note_zh='塔尔汗支系据塔塔王位，1554—1593年（S161 D4 b）')
# Lohara
LOB = ('the kingdom of Kashmir under the Lohara house, from Samgramaraja, adopted heir of Queen Didda (1003), who repelled Mahmud of Ghazni, through the troubled reigns of Ananta and Kalasha, Harsha (1089–1101), the second Lohara line of Uccala, Sussala and Jayasimha (1101–1172), and the Vuppadeva kings (from 1172), elected after Vantideva and weakened by the damaras and Mongol inroads, to Suhadeva, who fled from the invasion of the Qara\'unas under Zulju (1320)',
       '洛哈拉家族治下之克什米尔王国，自迪达女王之养子嗣君僧伽罗摩罗阇（1003年）起——其击退伽色尼之马哈茂德——经阿难多与迦拉沙之多难之治、曷利沙（1089—1101年）、乌恰拉、苏萨拉与阇耶僧诃之第二洛哈拉一系（1101—1172年）及万提提婆之后推举之武帕提婆诸王（1172年起，为达马拉豪强与蒙古侵扰所削弱），至因左勒朱所率哈剌兀纳斯入侵而出逃之苏哈提婆（1320年）')
LOT = TIER('A', 'first contemporary record the Rajatarangini of Kalhana (1148–1149) for the first Lohara kings, with their coins.', '最早同时代记载为迦尔诃纳之《王河》（1148—1149年）所载洛哈拉早期诸王，并其钱币。')
if A1:
    d.set_span(LOH, 1, end=1323, source='enwiki;chi3_kashmir')
    d.join_spans(LOH, source=W, reason='Rinchan\'s rule stored as a phase (S161 D1 a)')
    sspan(LOH, 1003, 1339, 'enwiki;chi3_kashmir', LOB[0] + '; Rinchan, a Ladakhi noble in the king\'s service, killed the commander Ramacandra, took the throne (1320), married Kota Rani and became Sultan Sadr al-Din (an internal takeover, R2 v1.11: S161 D1 a); on his death Udayanadeva, brother of Suhadeva, was recalled (1323), and Queen Kota Rani reigned after him until the minister Shah Mir seized the throne (1339). ' + LOT[0],
          LOB[1] + '；国王麾下之拉达克贵族仁钦杀统帅罗摩旃陀罗，夺位（1320年），娶科塔·拉尼，成为苏丹萨德尔丁（国内夺权，R2 v1.11：S161 D1 a）；其死后苏哈提婆之弟乌达亚纳提婆被召回（1323年），其后科塔·拉尼女王在位，至大臣沙米尔夺位（1339年）止。' + LOT[1], cert='probable', ep='')
else:
    sspan(LOH, 1003, 1320, 'enwiki', LOB[0] + '. Rinchan\'s seizure of the throne (1320–1323) is a gap (S161 D1 b). ' + LOT[0], LOB[1] + '。仁钦夺位（1320—1323年）计为中断（S161 D1 b）。' + LOT[1], cert='probable', ep='')
    d.set_span(LOH, 2, start=1323, end=1339, start_precision='', end_precision='', certainty='probable', source='enwiki;chi3_kashmir',
               note_en='After a gap (1320–1323: Rinchan, a Ladakhi noble, seized the throne and became Sultan Sadr al-Din), Udayanadeva of the Lohara house, brother of Suhadeva, was recalled after Rinchan\'s death (1323) and married Queen Kota Rani, who reigned after him until the minister Shah Mir seized the throne (1339; S161 D1 b).',
               note_zh='经中断（1320—1323年：拉达克贵族仁钦夺位，成为苏丹萨德尔丁）后，仁钦死后洛哈拉家族之乌达亚纳提婆（苏哈提婆之弟）被召回（1323年），娶科塔·拉尼女王，其后女王在位，至大臣沙米尔夺位（1339年）止（S161 D1 b）。')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, tier='A', reason='added', cert='disputed', sp='circa', ep='circa'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B9 (S161): ' + reason)
    ADDS[key] = pid
    return pid
GWA = ADD('GWA', 'Tomaras of Gwalior', '瓜廖尔的托马拉王朝', 1394, 1518, 'IND', 'enwiki;chi3_native', 'Tomaras of Gwalior', 'Q48724793', ('Vīrasiṃhadeva', '维罗僧诃提婆'),
          'the Tomara kingdom of Gopacala (Gwalior), counted from c. 1394 (R1 a), when Virasimha, a Tughluq feudatory to whom the sultan had granted the fort, seized it from its governor and claimed a victory over the Muslims (Gangola-tal inscription, June 1394), and held it against the sultan\'s expedition (the Delhi chroniclers date the seizure to the confusion of Timur\'s invasion, 1398; CHI III), through the defence against Mallu Iqbal (1402–1403), the Sayyid tribute expeditions and Hushang Shah\'s siege (1423), the court of Dungarendra and Kirtisimha, the support for Jaunpur against Bahlul Lodi and the reign of Man Singh (1486–1516), who held the fort against Sikandar Lodi, to Vikramaditya\'s surrender of Gwalior to Ibrahim Lodi (1518: CHI III; some give 1523). Nominal start: c. 1375 (Virasimha as a Tughluq feudatory at Aisah). Nominal end: 1526 (Vikramaditya, then a Lodi noble with the fief of Shamsabad, died at Panipat). ' + TIER('A', 'first contemporary record the Gangola-tal inscription of Virasimha (1394) and the Virasimhavaloka written at his court.', '最早同时代记载为维罗僧诃之甘戈拉池铭文（1394年）及其宫廷所撰《维罗僧诃观》。')[0],
          '瞿波遮罗（瓜廖尔）之托马拉王国，自约1394年起计（R1 a），时受苏丹赐堡之图格鲁克藩臣维罗僧诃自其总督手中夺堡，自称胜穆斯林（甘戈拉池铭文，1394年6月），并抵御苏丹之讨伐（德里编年系其夺堡于帖木儿入侵之乱，1398年；《剑桥印度史》第3卷），经抵御马卢·伊克巴尔（1402—1403年）、赛义德征贡之役与胡尚沙之围（1423年）、栋伽连陀罗与吉帝僧诃之宫廷、支持江布尔抗巴赫鲁尔·洛迪及曼·辛格之治（1486—1516年，据堡抗西坎达尔·洛迪），至超日王以瓜廖尔降于易卜拉欣·洛迪（1518年：《剑桥印度史》第3卷；或作1523年）止。名义起始：约1375年（维罗僧诃为艾萨之图格鲁克藩臣）。名义终止：1526年（超日王时为洛迪贵族，领沙姆萨巴德，战死于帕尼帕特）。' + TIER('A', '', '最早同时代记载为维罗僧诃之甘戈拉池铭文（1394年）及其宫廷所撰《维罗僧诃观》。')[1],
          [P(1394, 1486, 'Virasimha to Kalyanamalla', '维罗僧诃至迦利耶那摩罗', 'From Virasimha\'s seizure of the fort (c. 1394): the defence against Mallu Iqbal and Hushang Shah, the Sayyid tribute expeditions, the Jain carvings of the fort under Dungarendra and Kirtisimha, and the alliance with Jaunpur, until the accession of Man Singh (1486).',
             '自维罗僧诃夺堡（约1394年）起：抵御马卢·伊克巴尔与胡尚沙，赛义德征贡之役，栋伽连陀罗与吉帝僧诃时堡中之耆那摩崖造像，及与江布尔之联盟，至曼·辛格即位（1486年）止。'),
           P(1486, 1518, 'Man Singh and Vikramaditya', '曼·辛格与超日王', 'From the accession of Man Singh (1486), who bought peace from Bahlul Lodi: the Man Mandir palace and the Gwalior school of dhrupad, Sikandar Lodi\'s campaigns (1501–1508), until Ibrahim Lodi\'s capture of Gwalior (1518).',
             '自向巴赫鲁尔·洛迪纳款求和之曼·辛格即位（1486年）起：曼宫与瓜廖尔德鲁帕德乐派，西坎达尔·洛迪之征伐（1501—1508年），至易卜拉欣·洛迪取瓜廖尔（1518年）止。')],
          reason='added (S151 C117)')
TAR = None
if A4:
    TAR = ADD('TAR', 'Tarkhan dynasty', '塔尔汗王朝', 1554, 1593, 'PAK', 'enwiki;chi3_sind', 'Tarkhan dynasty', 'Q2910509', ('Mīrzā Muḥammad ʿĪsā Tarkhān', '米尔扎·穆罕默德·伊萨·塔尔汗'),
              'the Tarkhan kingdom of lower Sindh with its capital at Thatta, counted from 1554 (S161 D4 a), when ' + TARB[0] + '. A new house that seized the Arghun state in a civil war and divided Sindh with Bukkur. ' + TIER('A', 'first contemporary record the coins of the Tatta mint and the Akbarnama.', '最早同时代记载为塔塔造币厂之钱币与《阿克巴纳玛》。')[0],
              '以塔塔为都之下信德塔尔汗王国，自1554年起计（S161 D4 a），时' + TARB[1] + '。此新家族于内战中夺取阿鲁浑之国，并与巴库尔分治信德。' + TIER('A', '', '最早同时代记载为塔塔造币厂之钱币与《阿克巴纳玛》。')[1],
              [P(1554, 1593, 'Tarkhan mirzas of Thatta', '塔塔之塔尔汗诸米尔扎', 'The whole polity: from the election of Mirza Isa Tarkhan (1554): the civil war with Shah Husain and Sultan Mahmud of Bukkur, the Portuguese sack of Thatta (1555), the reigns of Muhammad Baqi and Jani Beg, until the Mughal conquest (1591–1593).',
                 '政权全期：自米尔扎·伊萨·塔尔汗被推举（1554年）起：与沙·侯赛因及巴库尔之苏丹马哈茂德之内战，葡萄牙劫掠塔塔（1555年），穆罕默德·巴基与贾尼·贝格之治，至莫卧儿征服（1591—1593年）止。')],
              reason='added (S151 C122, S161 D4 a)', cert='probable', sp='', ep='')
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
ORD_LE = le('C', 'ordinary for the region.', '本地区一般水平。')
T_STD = g('C', 'Standard arms, building and irrigation of the region.', '本地区通行之兵器、营造与灌溉。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
AGR = g('C', 'Agrarian economy with local exchange.', '农业经济，地方交换。')
AGR_LE = le('C', 'agrarian kingdom.', '农业王国。')
IQTA = g('B', 'Iqta assignments, revenue officials and a standing cash-paid army, but power leaned on the sultan.', '伊克塔授地、税务官员与常备饷军，然权力系于苏丹。')
KG = le('C', 'hereditary rulers with chiefs and kin.', '世袭统治者，依靠首领与宗族。')
FAC = g('C', 'Rule through nobles and factions; succession often fought over.', '依靠贵族与派系统治；继承常起争端。')
DCULT = g('C', 'Persian court culture of ordinary output.', '一般水平之波斯宫廷文化。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
POPA = ('Population: estimate from an assumed density over the stored area (order of magnitude; disputed).', '人口：按所存面积与假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, pn=POPN):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + pn[0], '面积：' + nzh + '（推算；数量级）。' + pn[1])
def G(a, y, snap, p, ent, extra=('', ''), pn=POPN):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: Cliopatria {ent} polygon {snap}, {a} thousand km².{extra[0]} ' + pn[0], f'面积：Cliopatria {ent} {snap}多边形，{a}千平方公里。{extra[1]}' + pn[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
DS = '(Delhi Sultanate)'

# --- Delhi Sultanate
SPEC[DEL] = [
    X3(1206, 1211, 'Qutb al-Din Aibak and Aram Shah', '库特布丁·艾伊拜克与阿拉姆沙',
       'Short phase: a ruling house of its own (Ph2 b). From Aibak\'s assumption of power at Lahore on the death of Muhammad of Ghor (1206): the rivalry with Yildiz and Qabacha, Aibak\'s death at polo (1210) and Aram Shah\'s brief reign, until Iltutmish took Delhi (1211).',
       '短阶段：自成一家（Ph2 b）。自古尔之穆罕默德死时艾伊拜克于拉合尔掌权（1206年）起：与伊尔迪兹及卡巴恰之争，艾伊拜克坠马而卒（1210年）及阿拉姆沙之短暂在位，至伊勒图特米什取德里（1211年）止。',
       G(391, 1210, '1210–1215 CE', 8.5, DS, pn=POPA),
       CC(AGR, g('B', 'Held the Ghurid conquests from Lahore to Bengal against Yildiz and Qabacha.', '据古尔所征之地，自拉合尔至孟加拉，抗伊尔迪兹与卡巴恰。'), g('B', 'Quwwat al-Islam mosque and the first storey of the Qutb Minar.', '库瓦特伊斯兰清真寺与顾特卜塔首层。'), T_STD, FAC, ORD)),
    X3(1211, 1236, 'Reign of Iltutmish', '伊勒图特米什时期',
       'From the accession of Iltutmish (1211): Delhi as the capital, the defeat of Yildiz (1216) and Qabacha (1228), the tanka and jital coinage, the iqta system and the caliph\'s investiture (1229), until his death (1236).',
       '自伊勒图特米什即位（1211年）起：以德里为都，败伊尔迪兹（1216年）与卡巴恰（1228年），坦卡与吉塔尔货币，伊克塔制度及哈里发之册封（1229年），至其卒（1236年）止。',
       G(579, 1230, '1227–1235 CE', 13, DS, pn=POPA),
       CC(g('B', 'Silver tanka and copper jital became the standard coinage of north India.', '银坦卡与铜吉塔尔成为北印度通行货币。'), g('B', 'Defeated Yildiz and Qabacha and recovered Bengal; kept out of the Mongol wars.', '败伊尔迪兹与卡巴恰，收复孟加拉；避免卷入蒙古战争。'),
          g('B', 'Completed the Qutb Minar; Delhi a refuge for scholars fleeing the Mongols.', '建成顾特卜塔；德里成为逃避蒙古之学者避难所。'), T_STD, IQTA, ORD)),
    X3(1236, 1266, 'Successors of Iltutmish', '伊勒图特米什之继承者',
       'From the death of Iltutmish (1236): Raziya and the sultans set up and deposed by the Turkish nobles (the Forty), the Mongol sack of Lahore (1241) and Balban\'s regency under Nasir al-Din Mahmud, until Balban\'s accession (1266).',
       '自伊勒图特米什卒（1236年）起：拉齐娅及突厥贵族（“四十人”）所立所废诸苏丹，蒙古劫拉合尔（1241年），及纳西尔丁·马哈茂德时巴尔班之摄政，至巴尔班即位（1266年）止。',
       G(1338, 1255, '1250–1259 CE', 24, DS, pn=POPA),
       CC(AGR, g('C', 'Lost Lahore to the Mongols (1241) and fought rebellious governors.', '失拉合尔于蒙古（1241年），与叛乱总督交战。'), DCULT, T_STD, g('C', 'Sultans made and unmade by the Turkish nobles (the Forty).', '苏丹由突厥贵族（“四十人”）废立。'), ORD)),
    X3(1266, 1290, 'Balban and his successors', '巴尔班及其继承者',
       'From Balban\'s accession (1266): the breaking of the Forty, the defence of the north-west against the Mongols and the suppression of the Mewatis and of Tughril in Bengal, until the Khalji seizure of power (1290).',
       '自巴尔班即位（1266年）起：摧毁“四十人”，西北抗御蒙古，镇压梅瓦提人与孟加拉之图格里勒，至卡尔吉夺权（1290年）止。',
       G(1345, 1280, '1260–1293 CE', 25, DS, pn=POPA),
       CC(AGR, g('B', 'Balban held the Mongols on the Beas, crushed the Mewatis and Tughril of Bengal.', '巴尔班于比亚斯河阻蒙古，平梅瓦提人与孟加拉之图格里勒。'), DCULT, T_STD,
          g('B', 'Balban\'s court ritual, spies (barids) and a reorganised army broke the nobles.', '巴尔班之宫廷礼仪、密探（巴里德）与整编军队压制贵族。'), ORD)),
    X3(1290, 1296, 'Reign of Jalal al-Din Khalji', '贾拉勒丁·卡尔吉时期',
       'Short phase: a ruling house of its own (Ph2 b). From the Khalji seizure of power (1290): Jalal al-Din\'s conciliatory rule and the Mongol settlers at Delhi, until his murder by his nephew Alauddin (1296).',
       '短阶段：自成一家（Ph2 b）。自卡尔吉夺权（1290年）起：贾拉勒丁之怀柔统治与德里之蒙古移民，至其为侄阿拉丁所杀（1296年）止。',
       G(840, 1295, '1294–1304 CE', 17, DS, (' Bengal had broken away under Bughra Khan (1287).', '孟加拉已于布格拉汗时脱离（1287年）。'), pn=POPA),
       CC(AGR, g('C', 'Repulsed a Mongol raid (1292); Alauddin\'s raid on Devagiri (1296) was his own.', '击退蒙古一次袭掠（1292年）；阿拉丁袭德瓦吉里（1296年）系其自主所为。'), DCULT, T_STD, FAC, ORD)),
    X3(1296, 1320, 'Alauddin Khalji and his sons', '阿拉丁·卡尔吉及其诸子',
       'From the accession of Alauddin (1296): the defeat of the Mongol invasions, the conquest of Gujarat, Ranthambore, Chittor and Malwa, the market and revenue reforms, Malik Kafur\'s campaigns to Devagiri, Warangal, Dvarasamudra and Madurai, and the reign of Qutb al-Din Mubarak, until Khusrau Khan\'s usurpation (1320).',
       '自阿拉丁即位（1296年）起：击败蒙古入侵，征服古吉拉特、伦滕波尔、奇托尔与摩腊婆，市场与田赋改革，马利克·卡富尔远征德瓦吉里、瓦朗加尔、德瓦拉萨穆德拉与马杜赖，及古特卜丁·穆巴拉克之治，至库斯劳汗篡位（1320年）止。',
       G(1702, 1318, '1314–1325 CE', 34, DS, pn=POPA),
       CC(g('B', 'Price controls, grain stores and the land-revenue survey at half the produce.', '物价管制、粮仓及按半收成之田赋丈量。'),
          g('A', 'Beat repeated Mongol invasions (Kili 1299) and sent Malik Kafur to Madurai (1311).', '屡败蒙古入侵（1299年基利之战），遣马利克·卡富尔远征马杜赖（1311年）。'),
          g('B', 'Amir Khusrau\'s poetry and the Alai Darwaza.', '阿米尔·库斯劳之诗与阿莱门。'), T_STD,
          g('B', 'Cash-paid standing army, revenue survey and spies, but succession by murder.', '饷银常备军、田赋丈量与密探，然继承凭弑杀。'), ORD)),
    X3(1320, 1351, 'Ghiyath al-Din and Muhammad bin Tughluq', '吉亚斯丁与穆罕默德·本·图格鲁克',
       'From Ghazi Malik\'s defeat of Khusrau Khan (1320): the annexation of Warangal (1323) and Ma\'bar, the transfer of the capital to Daulatabad (1327), the token currency, the famine and the revolts that lost Ma\'bar (1335), Bengal and the Deccan (1347), until Muhammad\'s death in Sindh (1351).',
       '自加齐·马利克败库斯劳汗（1320年）起：兼并瓦朗加尔（1323年）与马巴尔，迁都道拉塔巴德（1327年），代币铜钱，饥荒与叛乱失马巴尔（1335年）、孟加拉与德干（1347年），至穆罕默德卒于信德（1351年）止。',
       G(2450, 1335, '1333–1343 CE', 45, DS, pn=POPA),
       CC(g('B', 'Token copper currency (1329–1332) and a large agrarian surplus, though famine struck the Doab.', '代币铜钱（1329—1332年）与丰厚农业剩余，然河间地遭饥荒。'),
          g('A', 'Annexed Warangal and Ma\'bar and ruled from Multan to Madurai.', '兼并瓦朗加尔与马巴尔，统治自木尔坦至马杜赖。'),
          g('B', 'Ibn Battuta at court; Tughlaqabad and Daulatabad.', '伊本·白图泰在朝；图格鲁卡巴德与道拉塔巴德。'), T_STD,
          g('B', 'Provincial governors and iqtas over the subcontinent, but repeated revolts.', '总督与伊克塔遍及次大陆，然叛乱频仍。'),
          g('C', 'The Doab famine of the 1330s; relief loans came late.', '1330年代河间地饥荒；赈贷迟至。'))),
    X3(1351, 1388, 'Reign of Firuz Shah Tughluq', '菲鲁兹·沙·图格鲁克时期',
       'From the accession of Firuz Shah (1351): the failed campaigns against Bengal and Thatta, the invasion of Odisha, the Western Yamuna canal and the new towns, hereditary iqtas and the jizya on Brahmans, until his death (1388).',
       '自菲鲁兹沙即位（1351年）起：征孟加拉与塔塔未果，入侵奥里萨，西亚穆纳运河与新城，世袭伊克塔与向婆罗门征吉兹亚，至其卒（1388年）止。',
       G(437, 1360, '1352–1374 CE', 14, DS, (' The polygon leaves out Gujarat and Malwa, held by governors until 1391–1401; with them the area stays below 1 million km².', '多边形未含至1391—1401年仍由总督治理之古吉拉特与摩腊婆；计入后面积仍不足100万平方公里。'), pn=POPA),
       CC(g('B', 'Canals from the Yamuna and Sutlej, new towns and orchards.', '引亚穆纳河与萨特莱杰河之运河，新城与果园。'), g('C', 'Failed sieges of Ekdala in Bengal and of Thatta.', '围孟加拉埃克达拉与塔塔皆未果。'),
          g('B', 'Madrasas of Firuzabad and Hauz Khas; Ashokan pillars raised in Delhi.', '菲鲁扎巴德与豪兹卡斯之经学院；阿育王石柱移立德里。'), g('B', 'Canal engineering and the moving of the Ashokan pillars.', '运河工程与阿育王石柱之迁移。'),
          g('B', 'Stable rule with a regular bureaucracy, though iqtas became hereditary.', '统治稳定，官僚有序，然伊克塔世袭化。'),
          g('B', 'Hospital (Dar al-Shifa), employment bureau and marriage aid in Delhi.', '德里之医院（治愈之家）、职业局与婚嫁资助。'))),
    X3(1388, 1398, 'Later Tughluqs', '后期图格鲁克',
       'From the death of Firuz Shah (1388): the succession wars of his grandsons and sons, and from 1394 two rival sultans in Delhi and Firuzabad, while Gujarat, Malwa and Jaunpur fell away, until Timur\'s invasion (1398).',
       '自菲鲁兹沙卒（1388年）起：其诸孙与诸子之继承战争，1394年起德里与菲鲁扎巴德两苏丹并立，古吉拉特、摩腊婆与江布尔相继离去，至帖木儿入侵（1398年）止。',
       G(436, 1390, '1385–1394 CE', 13.5, DS, pn=POPA),
       CC(AGR, g('C', 'Wars between rival sultans; provinces lost to their governors.', '对立苏丹相攻；诸省落入总督之手。'), DCULT, T_STD, g('D', 'Two rival sultans at once (1394–1398) and chronic factional war.', '两苏丹并立（1394—1398年），派系战争不断。'), ORD)),
    X3(1398, 1414, 'From Timur\'s sack of Delhi', '帖木儿劫掠德里以后',
       'From Timur\'s sack of Delhi (December 1398): the rule of Mallu Iqbal in the name of Mahmud Shah, the loss of the remaining provinces and Daulat Khan Lodi\'s brief rule (1412–1414), until Khizr Khan took Delhi (1414).',
       '自帖木儿劫掠德里（1398年12月）起：马卢·伊克巴尔以马哈茂德沙之名统治，所余诸省尽失及道拉特汗·洛迪之短暂统治（1412—1414年），至赫兹尔汗取德里（1414年）止。',
       G(190, 1404, '1402–1406 CE', 5.5, DS, pn=POPA),
       CC(g('D', 'Delhi sacked and depopulated by Timur; famine and plague followed.', '德里遭帖木儿劫掠而人口锐减；继以饥荒与疫病。'), g('D', 'Could not defend Delhi; reduced to the city and the Doab.', '无力保卫德里；缩至京城与河间地。'), DCULT, T_STD,
          g('D', 'A nominal sultan beside the regent Mallu Iqbal; provinces gone.', '名义苏丹与摄政马卢·伊克巴尔并存；诸省尽失。'), g('D', 'Massacre of Delhi\'s people (1398), then famine.', '德里居民遭屠（1398年），继以饥荒。'))),
    X3(1414, 1451, 'Sayyid dynasty', '赛义德王朝',
       'From Khizr Khan\'s capture of Delhi (1414): the Sayyid rulers as Timurid deputies and then sultans, the tribute expeditions to Mewat, Gwalior and Katehr and the wars with Jasrat Khokhar and Malwa, until Alam Shah ceded Delhi to Bahlul Lodi (1451).',
       '自赫兹尔汗取德里（1414年）起：赛义德诸王先为帖木儿王朝代理人、后称苏丹，征米瓦特、瓜廖尔与卡泰尔之贡，与贾斯拉特·霍卡尔及摩腊婆交战，至阿拉姆沙让德里于巴赫鲁尔·洛迪（1451年）止。',
       J(200, 1420, 'Delhi, the Doab and the Punjab with Lahore, Dipalpur and Multan held by Khizr Khan (Cliopatria\'s 89 thousand km² leaves out the Punjab)', '赫兹尔汗所据之德里、河间地与旁遮普（拉合尔、迪帕尔布尔、木尔坦）（Cliopatria 8.9万平方公里未含旁遮普）', 6.5, POPA),
       CC(AGR, g('C', 'Annual tribute expeditions; beat back Hushang Shah (1423).', '年年征贡；击退胡尚沙（1423年）。'), DCULT, T_STD, FAC, ORD)),
    X3(1451, 1489, 'Reign of Bahlul Lodi', '巴赫鲁尔·洛迪时期',
       'From the accession of Bahlul Lodi (1451): the Afghan nobles, the long wars with Jaunpur and Bahlul\'s conquest of it (1479), until his death (1489).',
       '自巴赫鲁尔·洛迪即位（1451年）起：阿富汗贵族，与江布尔之长期战争及巴赫鲁尔征服之（1479年），至其卒（1489年）止。',
       G(340, 1484, '1482–1486 CE', 12.5, DS, pn=POPA),
       CC(AGR, g('B', 'Defeated and annexed the Jaunpur Sultanate.', '击败并兼并江布尔苏丹国。'), DCULT, T_STD, g('C', 'Rule through Afghan clan chiefs as peers of the sultan.', '依靠与苏丹平起平坐之阿富汗氏族首领统治。'), ORD)),
    X3(1489, 1517, 'Reign of Sikandar Lodi', '西坎达尔·洛迪时期',
       'From the accession of Sikandar Lodi (1489): the conquest of Bihar (1494), the campaigns against Gwalior and the foundation of Agra as a capital (1504–1506), until his death (1517).',
       '自西坎达尔·洛迪即位（1489年）起：征服比哈尔（1494年），征瓜廖尔，建阿格拉为都（1504—1506年），至其卒（1517年）止。',
       G(442, 1505, '1497–1518 CE', 14.5, DS, pn=POPA),
       CC(g('B', 'Measured land survey with the gaz-i Sikandari; trade revived.', '以西坎达尔尺丈量土地；商业复苏。'), g('B', 'Took Bihar from the Sharqis and pressed Gwalior and Dholpur.', '自沙尔基取比哈尔，进逼瓜廖尔与托尔布尔。'),
          g('B', 'Persian learning at court; the Lodi tombs of Delhi.', '宫廷之波斯学术；德里之洛迪陵墓。'), T_STD, g('B', 'Audited accounts and a strong central court over the Afghan nobles.', '审计账目，强有力之中央宫廷驾驭阿富汗贵族。'), ORD)),
    X3(1517, 1526, 'Reign of Ibrahim Lodi', '易卜拉欣·洛迪时期',
       'From the accession of Ibrahim Lodi (1517): the revolt of Jalal Khan, the capture of Gwalior (1518), the defeat by Rana Sanga and the revolt of the Afghan nobles, until his defeat and death at Panipat (1526).',
       '自易卜拉欣·洛迪即位（1517年）起：贾拉勒汗之叛，取瓜廖尔（1518年），败于拉纳·桑伽及阿富汗贵族之叛，至其于帕尼帕特战败身死（1526年）止。',
       G(441.7, 1518, '1497–1518 CE', 14, DS, pn=POPA),
       CC(AGR, g('C', 'Took Gwalior but lost to Rana Sanga and then to Babur.', '取瓜廖尔，然先败于拉纳·桑伽，终败于巴布尔。'), DCULT, T_STD, g('C', 'Revolts of the Afghan nobles against the sultan\'s claims.', '阿富汗贵族反抗苏丹之集权。'), ORD))]

# --- Soomras
SO1 = ('From the rise of the Soomras in Lower Sindh (c. 1053): ' if A6 else 'From the rise of the Soomras after the fall of the Habbarids (c. 1026): ',
       '自苏姆拉于下信德兴起（约1053年）起：' if A6 else '自哈巴里覆亡后苏姆拉兴起（约1026年）起：')
SPEC[SOO] = [
    X3(SO_S, 1182, 'Early Soomra kings', '早期苏姆拉诸王',
       SO1[0] + 'kings known from later chronicles, with Ismaili links to the Fatimids, beside Ghaznavid and Ghurid holdings in upper Sindh, until the Ghurid conquest of Debal (1182).',
       SO1[1] + '诸王见于后世编年，与法蒂玛王朝有伊斯玛仪派联系，上信德则有伽色尼与古尔之领地，至古尔攻取德巴尔（1182年）止。',
       J(62, 1100, 'Lower Sindh', '下信德', 1.0), CC(AGR_LE, le('C', 'held Lower Sindh beside the Ghaznavids.', '与伽色尼并存而据下信德。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD_LE)),
    X3(1182, 1228, 'From the Ghurid conquest of Debal', '古尔攻取德巴尔以后',
       'From Muhammad of Ghor\'s capture of Debal (1182): the Soomra kings beside the Ghurid governors and Qabacha at Multan and Uch, until Iltutmish\'s conquest of Multan and Uch and the submission of the lord of Debal (1228).',
       '自古尔之穆罕默德取德巴尔（1182年）起：苏姆拉诸王与古尔诸总督及木尔坦、乌奇之卡巴恰并存，至伊勒图特米什征服木尔坦与乌奇、德巴尔之主归降（1228年）止。',
       J(55, 1200, 'Lower Sindh without Debal for a time', '下信德（一度不含德巴尔）', 0.9), CC(AGR_LE, le('C', 'lost Debal to the Ghurids.', '失德巴尔于古尔。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD_LE)),
    X3(1228, 1351, 'Soomra kings as tributaries of Delhi', '向德里纳贡之苏姆拉诸王',
       'From the submission to Iltutmish (1228): the Soomra kings paying tribute to Delhi while keeping their own house and army, the Samma rising (1333) and Muhammad bin Tughluq\'s campaign in Sindh, until the Sammas took Thatta (1351).',
       '自降伊勒图特米什（1228年）起：苏姆拉诸王向德里纳贡而仍保有本家与军队，萨马起事（1333年）及穆罕默德·本·图格鲁克之信德之役，至萨马取塔塔（1351年）止。',
       J(70, 1300, 'Lower Sindh with the Thar fringe', '下信德连同塔尔沙漠边缘', 1.15), CC(AGR_LE, le('C', 'a tributary that kept its own army until the Samma rising.', '保有本军之纳贡者，至萨马起事止。'), le('C', 'the Dodo–Chanesar ballads belong to this time.', '多多与查内萨尔之歌谣属此时期。'), T_LE, KG, ORD_LE))]
# --- Sammas
SPEC[SAM] = [
    X3(1351, 1367, 'Jam Unar and Jam Banbhina', '贾姆·乌纳尔与贾姆·班比纳',
       'From Jam Unar\'s independence at the death of Muhammad bin Tughluq (1351): the Samma kingdom at Thatta, until Firuz Shah\'s sieges forced Banbhina to submit (1367).',
       '自穆罕默德·本·图格鲁克死时贾姆·乌纳尔独立（1351年）起：塔塔之萨马王国，至菲鲁兹沙之围迫班比纳归降（1367年）止。',
       G(123.2, 1355, '1352–1520 CE', 2.0, 'Sind-Samma Dynasty'), CC(AGR, g('B', 'Twice withstood Firuz Shah\'s sieges of Thatta (1365–1367).', '两度抵御菲鲁兹沙围塔塔（1365—1367年）。'), DCULT, T_STD, KG, ORD)),
    X3(1367, 1461, 'From the submission to Firuz Shah', '降菲鲁兹沙以后',
       'From Banbhina\'s surrender to Firuz Shah (1367): the Jams as tributaries of Delhi until Firuz\'s death and Timur\'s invasion, then independent, the conflicts with Gujarat and the succession disputes of the house, until the accession of Jam Nizam al-Din (1461).',
       '自班比纳降菲鲁兹沙（1367年）起：诸贾姆向德里纳贡，至菲鲁兹死与帖木儿入侵后独立，与古吉拉特之冲突及本家继承之争，至贾姆·尼扎姆丁即位（1461年）止。',
       G(123.2, 1420, '1352–1520 CE', 2.2, 'Sind-Samma Dynasty'), CC(AGR, g('C', 'Defended Sindh against Baloch revolts and Gujarat.', '抵御俾路支之叛与古吉拉特，保卫信德。'), DCULT, T_STD, KG, ORD)),
    X3(1461, 1524, 'Jam Nizam al-Din to Jam Firuz', '贾姆·尼扎姆丁至贾姆·菲鲁兹',
       'From the accession of Jam Nizam al-Din (Nindo, 1461): the long reign at Thatta and the Makli tombs, the defeat of the Arghuns at Jalwakhir, until Shah Beg Arghun\'s conquest and the flight of Jam Firuz to Gujarat (1520–1524).',
       '自贾姆·尼扎姆丁（宁多，1461年）即位起：于塔塔之长期统治与马克利陵墓，于贾尔瓦基尔败阿鲁浑，至沙·贝格·阿鲁浑之征服与贾姆·菲鲁兹逃往古吉拉特（1520—1524年）止。',
       G(123.2, 1490, '1352–1520 CE', 2.4, 'Sind-Samma Dynasty'),
       CC(g('B', 'Thatta a port and textile centre trading with Gujarat and Hormuz.', '塔塔为港口与纺织中心，与古吉拉特及霍尔木兹通商。'), g('C', 'Beat the Arghuns at Jalwakhir, then fell to Shah Beg.', '于贾尔瓦基尔败阿鲁浑，终亡于沙·贝格。'),
          g('B', 'The Samma tombs of the Makli necropolis.', '马克利墓地之萨马陵墓。'), T_STD, KG, ORD))]
# --- Multan
SPEC[LAN] = ([X3(1438, 1440, 'Shaikh Yusuf Qureshi', '谢赫·优素福·古莱氏',
                 'Short phase: a ruling house of its own (Ph2 b). From the choice of Shaikh Yusuf Qureshi as ruler of Multan (1438), until his father-in-law Sahra Langah seized the city (1440).',
                 '短阶段：自成一家（Ph2 b）。自谢赫·优素福·古莱氏被推举为木尔坦统治者（1438年）起，至其岳父萨赫拉·朗迦夺城（1440年）止。',
                 J(31, 1439, 'Multan and its district', '木尔坦及其辖区', 0.6), CC(AGR_LE, le('C', 'a city regime without recorded wars.', '无战事记载之城邦政权。'), le('C', 'the shrine of Bahauddin Zakariya.', '巴哈丁·扎卡里亚圣陵。'), T_LE, KG, ORD_LE))] if A7 else []) + [
    X3(1440, 1502, 'Sahra Langah and Husain I', '萨赫拉·朗迦与侯赛因一世',
       'From Sahra Langah\'s seizure of Multan (1440): Sultan Qutb al-Din and the reign of Husain I, who annexed Shorkot and Karor, repulsed the armies of Delhi and settled Baloch tribes, until his death (1502).',
       '自萨赫拉·朗迦夺木尔坦（1440年）起：苏丹古特卜丁及侯赛因一世之治——兼并肖尔果德与卡罗尔，击退德里之军，安置俾路支部族——至其卒（1502年）止。',
       J(60, 1480, 'Multan, Uch and the lower Doab with Shorkot and the Derajat', '木尔坦、乌奇与下河间地，连同肖尔果德与德拉贾特', 1.25),
       CC(g('B', 'Multan the caravan hub between Kandahar and Delhi; Multani merchants abroad.', '木尔坦为坎大哈至德里之商队枢纽；木尔坦商人远赴异域。'), g('B', 'Husain I repulsed the Delhi armies of Tatar Khan and Barbak Shah.', '侯赛因一世击退德里鞑靼汗与巴尔巴克沙之军。'), le('C', 'Langah-period mausolea at Uch.', '乌奇之朗迦时期陵墓。'), T_LE, KG, ORD_LE)),
    X3(1502, 1528, 'Mahmud and Husain II', '马哈茂德与侯赛因二世',
       'From the accession of Mahmud (1502): the loss of Shorkot to Daulat Khan Lodi and the revolt of the vizier, until the Arghun siege and capture of Multan (1528).',
       '自马哈茂德即位（1502年）起：失肖尔果德于道拉特汗·洛迪及瓦齐尔之叛，至阿鲁浑围攻并攻取木尔坦（1528年）止。',
       J(50, 1510, 'Multan and Uch without Shorkot', '木尔坦与乌奇（不含肖尔果德）', 1.05), CC(AGR_LE, g('C', 'Lost Shorkot and fell to the Arghuns after a long siege.', '失肖尔果德，久围后亡于阿鲁浑。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD_LE))]
# --- Mewat
SPEC[MWT] = [
    X3(MW_S, 1451, 'Bahadur Nahar to Jalal Khan', '巴哈杜尔·纳哈尔至贾拉尔汗',
       ('From Timur\'s invasion (1398), when Bahadur Nahar dealt with Timur on his own: ' if A5 else 'From Firuz Shah\'s grant of Mewat to Nahar Khan (1372): ') + 'the Khanzada walis at Kotla and Tijara, the Sayyid tribute expeditions and the revolts of Jalal Khan, until the accession of Bahlul Lodi (1451).',
       ('自帖木儿入侵、巴哈杜尔·纳哈尔自与帖木儿交涉（1398年）起：' if A5 else '自菲鲁兹沙以米瓦特授纳哈尔汗（1372年）起：') + '科特拉与蒂贾拉之汗扎达诸瓦利，赛义德征贡之役与贾拉尔汗之叛，至巴赫鲁尔·洛迪即位（1451年）止。',
       J(18, 1420, 'Mewat between Delhi, Alwar and the Yamuna', '德里、阿尔瓦尔与亚穆纳河之间之米瓦特', 0.5), CC(AGR_LE, g('C', 'Raided the Doab and resisted the Sayyid tribute expeditions.', '袭掠河间地，抵抗赛义德征贡之役。'), le('C', 'little recorded.', '记载甚少。'), T_LE, KG, ORD_LE)),
    X3(1451, 1527, 'Ahmad Khan to Hasan Khan Mewati', '艾哈迈德汗至哈桑汗·梅瓦提',
       'From the accession of Bahlul Lodi (1451), to whom Ahmad Khan submitted: the walis at Tijara and Alwar, Hasan Khan\'s title Shah-e-Mewat (1505) and his alliance with Rana Sanga, until his death at Khanwa (1527).',
       '自巴赫鲁尔·洛迪即位（1451年）、艾哈迈德汗归附起：蒂贾拉与阿尔瓦尔之诸瓦利，哈桑汗称米瓦特沙（1505年）及其与拉纳·桑伽结盟，至其战死于坎瓦（1527年）止。',
       J(16, 1500, 'Mewat around Tijara and Alwar', '蒂贾拉与阿尔瓦尔一带之米瓦特', 0.42), CC(AGR_LE, g('C', 'Hasan Khan brought 12,000 horse to Khanwa.', '哈桑汗率一万二千骑赴坎瓦。'), le('C', 'tombs at Alwar and Tijara.', '阿尔瓦尔与蒂贾拉之陵墓。'), T_LE, KG, ORD_LE))]
# --- Jaunpur
SPEC[JAU] = [
    X3(JA_S, 1440, 'Malik Sarwar to Ibrahim Shah' if A2 else 'Mubarak Shah and Ibrahim Shah', '马利克·萨尔瓦尔至伊卜拉欣沙' if A2 else '穆巴拉克沙与伊卜拉欣沙',
       ('From Malik Sarwar\'s independence at Jaunpur (1394): ' if A2 else 'From Mubarak Shah\'s coinage in his own name (1399): ') + 'the rule over Awadh, Kara and Bihar, Ibrahim Shah\'s wars with Delhi and Bengal, the Atala mosque and the colleges of Jaunpur, until his death (1440).',
       ('自马利克·萨尔瓦尔于江布尔独立（1394年）起：' if A2 else '自穆巴拉克沙以己名铸钱（1399年）起：') + '统治阿瓦德、卡拉与比哈尔，伊卜拉欣沙与德里及孟加拉之战，阿塔拉清真寺与江布尔诸经学院，至其卒（1440年）止。',
       G(159.3, 1420, '1395–1474 CE', 7.0, 'Jaunpur Sultanate'),
       CC(g('B', 'A rich Ganges plain with textile towns and a strong silver coinage.', '富庶之恒河平原，纺织城镇与坚挺银币。'), g('B', 'Held Delhi\'s attacks off and pressed Bengal under Ibrahim Shah.', '伊卜拉欣沙时拒德里之攻并进逼孟加拉。'),
          g('A', 'The Sharqi style (Atala mosque) and Jaunpur\'s colleges, the "Shiraz of India".', '沙尔基风格（阿塔拉清真寺）与江布尔诸经学院，号“印度之设拉子”。'), T_STD, g('B', 'Revenue officials and iqtas on the Delhi model; orderly succession.', '仿德里之税官与伊克塔；继承有序。'), ORD)),
    X3(1440, 1479, 'Mahmud Shah to Husain Shah', '马哈茂德沙至侯赛因沙',
       'From the accession of Mahmud Shah (1440): the siege of Delhi (1452), the defeat by Kapilendra of Odisha and the long wars of Husain Shah with Bahlul Lodi, until Bahlul took Jaunpur (1479).',
       '自马哈茂德沙即位（1440年）起：围德里（1452年），败于奥里萨之迦比连陀罗，及侯赛因沙与巴赫鲁尔·洛迪之长期战争，至巴赫鲁尔取江布尔（1479年）止。',
       G(159.3, 1460, '1395–1474 CE', 7.3, 'Jaunpur Sultanate'),
       CC(AGR, g('B', 'Besieged Delhi (1452) and fought the Lodis for a generation.', '围德里（1452年），与洛迪鏖战一代。'), g('B', 'Lal Darwaza and Jama Masjid of Jaunpur completed.', '江布尔之红门清真寺与聚礼清真寺落成。'), T_STD, g('C', 'Fratricide (1458) and nobles changing sides to Delhi.', '兄弟相残（1458年），贵族倒向德里。'), ORD))] + ([
    X3(1479, 1494, 'Husain Shah in Bihar', '比哈尔之侯赛因沙',
       'From Bahlul Lodi\'s capture of Jaunpur (1479): Husain Shah as sultan in Bihar with brief returns to Jaunpur, until Sikandar Lodi defeated him near Benares (1494).',
       '自巴赫鲁尔·洛迪取江布尔（1479年）起：侯赛因沙以苏丹据比哈尔，间或重返江布尔，至西坎达尔·洛迪于贝拿勒斯附近败之（1494年）止。',
       J(46, 1485, 'south Bihar and the country around Chunar', '南比哈尔与丘纳尔一带', 2.0), CC(AGR, g('C', 'Retook Jaunpur briefly but lost again.', '一度收复江布尔，旋又失之。'), DCULT, T_STD, FAC, ORD))] if A3 else [])
# --- Kashmir Sultanate
KS = 'Kashmiri Sultanate'
SPEC[KAS] = [
    X3(1339, 1389, 'Shah Mir to Qutb al-Din', '沙米尔至古特卜丁',
       'From Shah Mir\'s seizure of the throne (1339): the Kashmiri era, the conquests of Shihab al-Din in Pakhli, Swat, Jammu and Ladakh, and Sayyid Ali Hamadani\'s mission, until the accession of Sikandar (1389).',
       '自沙米尔夺位（1339年）起：克什米尔纪元，希哈卜丁征服帕赫利、斯瓦特、查谟与拉达克，及赛义德·阿里·哈马达尼之传教，至西坎达尔即位（1389年）止。',
       G(201.7, 1350, '1344–1351 CE', 1.4, KS),
       CC(AGR, g('B', 'Shihab al-Din subdued Pakhli, Swat, Jammu and Ladakh.', '希哈卜丁征服帕赫利、斯瓦特、查谟与拉达克。'), le('C', 'Sanskrit and the first Persian at court.', '宫廷用梵语并始用波斯语。'), T_STD, KG, ORD)),
    X3(1389, 1418, 'Sikandar and Ali Shah', '西坎达尔与阿里沙',
       'From the accession of Sikandar (1389): the Islamisation of the state under Suha Bhatta, the destruction of temples and the exile of many Brahmans, until Ali Shah\'s abdication (1418).',
       '自西坎达尔即位（1389年）起：苏哈·跋吒主持下国家伊斯兰化，毁庙及大批婆罗门流亡，至阿里沙退位（1418年）止。',
       G(152.0, 1400, '1375–1401 CE', 1.5, KS),
       CC(AGR, g('C', 'Held the valley; Timur passed by on its borders.', '保有河谷；帖木儿过其边境。'), g('B', 'Mosques and khanqahs of Srinagar; Persian learning grew.', '斯利那加之清真寺与道堂；波斯学术兴起。'), T_STD, KG,
          g('C', 'Brahmans persecuted and exiled.', '婆罗门遭迫害与流放。'))),
    X3(1418, 1470, 'Reign of Zain al-Abidin', '扎因-乌尔-阿比丁时期',
       'From the accession of Zain al-Abidin (1418): the recall of the Brahmans and the end of the jizya, canals and new towns, Persian translations of the Mahabharata and Rajatarangini and new crafts, until his death (1470).',
       '自扎因-乌尔-阿比丁即位（1418年）起：召回婆罗门，废除吉兹亚，开渠建城，将《摩诃婆罗多》与《王河》译为波斯文，引入新工艺，至其卒（1470年）止。',
       G(152.2, 1440, '1407–1452 CE', 1.6, KS),
       CC(g('B', 'New crafts (paper, shawls, papier-mâché) and canals.', '新工艺（造纸、披肩、纸浆漆器）与水渠。'), g('C', 'Held the valley and its hill dependencies.', '保有河谷及其山区属地。'),
          g('A', 'Persian translations of the Mahabharata and Rajatarangini; Jonaraja and Srivara.', '《摩诃婆罗多》与《王河》之波斯文译本；乔纳罗阇与室利伐罗。'), g('B', 'Canals and the new crafts brought from Central Asia.', '水渠及自中亚引入之新工艺。'),
          g('B', 'Stable rule with a Persian chancery; tolerance restored.', '统治稳定，设波斯文书衙署；恢复宽容。'), g('B', 'Relief in famine, tax remissions and the return of the Brahmans.', '饥年赈济，蠲免赋税，婆罗门回归。'))),
    X3(1470, 1540, 'Later Shah Mir sultans', '后期沙米尔诸苏丹',
       'From the death of Zain al-Abidin (1470): the wars between his heirs and the factions of the Chaks, Magres and Rainas, the alternating reigns of Muhammad Shah and Fath Shah and the Kashgari invasion of 1533, until Mirza Haidar Dughlat occupied Srinagar (1540).',
       '自扎因-乌尔-阿比丁卒（1470年）起：其诸子与查克、马格雷、赖纳诸派系之战，穆罕默德沙与法特赫沙交替在位，及1533年喀什噶尔入侵，至米尔扎·海达尔·杜格拉特占领斯利那加（1540年）止。',
       G(152.3, 1530, '1529–1539 CE', 1.45, KS),
       CC(AGR, g('C', 'Factional war; the Kashgaris were bought off (1533).', '派系相攻；以赎金退喀什噶尔军（1533年）。'), g('B', 'Nurbakhshi and Rishi movements; Persian chronicles.', '努尔巴赫什派与里希运动；波斯文编年。'), T_STD,
          g('D', 'Sultans set up and deposed by noble factions again and again.', '苏丹屡为贵族派系所废立。'), ORD))]
if not A8:
    SPEC[KAS].append(X3(1540, 1551, 'Mirza Haidar Dughlat', '米尔扎·海达尔·杜格拉特',
       'From Mirza Haidar\'s occupation of Srinagar (1540): his rule as effective ruler beside the sultan Nazuk Shah, in the name of Humayun, and the writing of the Tarikh-i Rashidi, until the Kashmiri revolt and his death (1551).',
       '自米尔扎·海达尔占领斯利那加（1540年）起：其以胡马雍之名，在苏丹纳祖克沙之侧为实际统治者，并撰《拉失德史》，至克什米尔人起事而其身死（1551年）止。',
       G(152.31, 1545, '1540–1555 CE', 1.25, KS),
       CC(AGR, g('C', 'Took Kishtwar and Rajauri but fell to a Kashmiri revolt.', '取基什特瓦尔与拉焦里，终亡于克什米尔人之叛。'), g('B', 'The Tarikh-i Rashidi written in Kashmir.', '《拉失德史》撰于克什米尔。'), T_STD, g('C', 'A foreign general ruling through a figurehead sultan.', '外来将领借傀儡苏丹统治。'), ORD)))
SPEC[KAS] += [
    X3(1551, 1561, 'Shah Mir sultans restored', '沙米尔诸苏丹复位' if A8 else '沙米尔诸苏丹',
       ('After the gap: ' if A8 else '') + 'from the Kashmiri revolt against Mirza Haidar (1551): Nazuk Shah, Ibrahim Shah II, Ismail Shah and Habib Shah as the nominees of the Chak and Magre nobles, until Ghazi Khan Chak dethroned Habib Shah (1561).',
       ('中断之后：' if A8 else '') + '自克什米尔人反抗米尔扎·海达尔（1551年）起：纳祖克沙、伊卜拉欣沙二世、伊斯玛仪沙与哈比卜沙为查克与马格雷贵族所立，至加齐汗·查克废哈比卜沙（1561年）止。',
       G(152.4, 1558, '1556–1581 CE', 1.3, KS),
       CC(AGR, g('C', 'Repulsed a Mughal attempt (1554) amid noble wars.', '贵族混战中击退莫卧儿一次进犯（1554年）。'), DCULT, T_STD, g('D', 'Puppet sultans of rival noble houses.', '对立贵族家族之傀儡苏丹。'), ORD)),
    X3(1561, 1586, 'Chak dynasty', '查克王朝',
       'From Ghazi Shah Chak\'s accession (1561): the Chak sultans, Shia patrons, Mubarak Baihaqi\'s brief rule (1579) and Yusuf Shah\'s dealings with Akbar, until the Mughal conquest (1586).',
       '自加齐沙·查克即位（1561年）起：查克诸苏丹（什叶派赞助者），穆巴拉克·拜哈奇之短暂统治（1579年），及优素福沙与阿克巴之交涉，至莫卧儿征服（1586年）止。',
       G(152.42, 1584, '1582–1587 CE', 1.35, KS),
       CC(AGR, g('C', 'Beat a Mughal invasion (1561) but lost the valley to Akbar.', '击退莫卧儿一次入侵（1561年），终失河谷于阿克巴。'), g('B', 'Habba Khatun\'s Kashmiri songs at Yusuf Shah\'s court.', '优素福沙宫廷中哈巴·哈通之克什米尔语歌。'), T_STD, FAC, ORD))]
# --- Arghuns
SPEC[ARG] = [
    X3(1520, 1554, 'Shah Beg and Shah Husain', '沙·贝格与沙·侯赛因',
       'From Shah Beg\'s conquest of Sindh from the Sammas (1520): Bukkur as capital, Shah Husain\'s khutba for Babur, the capture of Multan (1528) and Humayun\'s stay in Sindh (1541–1543), until the election of Mirza Isa Tarkhan (1554).',
       '自沙·贝格自萨马手中征服信德（1520年）起：以巴库尔为都，沙·侯赛因为巴布尔诵呼图白，取木尔坦（1528年）及胡马雍滞留信德（1541—1543年），至米尔扎·伊萨·塔尔汗被推举（1554年）止。',
       J(150, 1530, 'the whole of Sindh with Sehwan and Bukkur, and Multan in 1528', '全信德（含塞赫万与巴库尔），1528年并有木尔坦', 2.6),
       CC(AGR, g('B', 'Conquered Sindh and took Multan after a long siege.', '征服信德，久围后取木尔坦。'), g('C', 'Persian histories and the Makli tombs.', '波斯文史书与马克利陵墓。'), T_STD, g('C', 'Clan rule; in his last years Shah Husain left affairs to slaves.', '氏族统治；沙·侯赛因晚年委政于奴仆。'), ORD))]
TAR_PH = X3(1554, 1593, 'Tarkhan mirzas of Thatta', '塔塔之塔尔汗诸米尔扎',
            'From the election of Mirza Isa Tarkhan (1554): the civil war with Shah Husain and Sultan Mahmud of Bukkur, the Portuguese sack of Thatta (1555), the reigns of Muhammad Baqi and Jani Beg, until the Mughal conquest (1591–1593).',
            '自米尔扎·伊萨·塔尔汗被推举（1554年）起：与沙·侯赛因及巴库尔之苏丹马哈茂德之内战，葡萄牙劫掠塔塔（1555年），穆罕默德·巴基与贾尼·贝格之治，至莫卧儿征服（1591—1593年）止。',
            J(70, 1570, 'lower Sindh around Thatta, Sehwan and the delta', '塔塔、塞赫万与三角洲一带之下信德', 1.55),
            CC(g('B', 'Thatta, the port of the Indus, traded with Hormuz and the Portuguese.', '印度河港口塔塔与霍尔木兹及葡萄牙通商。'), g('C', 'Lost Thatta\'s defence to the Portuguese (1555) and fell to Akbar.', '塔塔为葡萄牙所劫（1555年），终亡于阿克巴。'), g('B', 'Tarkhan tombs of the Makli necropolis.', '马克利墓地之塔尔汗陵墓。'), T_STD, KG, ORD))
if not A4:
    SPEC[ARG].append(TAR_PH)
# --- Lohara
LH = 'Lohara Dynasty'
SPEC[LOH] = [
    X3(1003, 1101, 'Samgramaraja to Harsha', '僧伽罗摩罗阇至曷利沙',
       'From the accession of Samgramaraja (1003): the repulse of Mahmud of Ghazni at Lohkot (1015), the rule of Ananta and Queen Suryamati, Kalasha\'s reunion with Lohara and the reign of Harsha, until Harsha was killed in the revolt of Uccala (1101).',
       '自僧伽罗摩罗阇即位（1003年）起：于罗诃科特击退伽色尼之马哈茂德（1015年），阿难多与苏利耶摩提王后之治，迦拉沙重合洛哈拉，及曷利沙之治，至曷利沙死于乌恰拉之叛（1101年）止。',
       G(221.7, 1070, '1066–1146 CE', 1.5, LH),
       CC(g('B', 'Harsha\'s gold and silver coinage; Kashmir\'s trade with the Punjab.', '曷利沙之金银币；克什米尔与旁遮普之贸易。'), g('B', 'Twice repelled Mahmud of Ghazni from the valley (1015, 1021).', '两度击退伽色尼之马哈茂德（1015、1021年）。'),
          g('B', 'Kashmir Shaivism (Abhinavagupta, Kshemendra) and the court of Harsha.', '克什米尔湿婆派（新护、安主）与曷利沙之宫廷。'), T_STD, g('C', 'Ministers and queens ruling for weak kings; damaras rising.', '大臣与王后代弱主执政；达马拉豪强兴起。'), ORD)),
    X3(1101, 1172, 'Second Lohara dynasty', '第二洛哈拉王朝',
       'From the accession of Uccala (1101): the wars with the damaras, the reigns of Sussala and the pretender Bhikshacara, and Jayasimha, under whom Kalhana wrote the Rajatarangini (1148–1149), until the end of the Lohara line with Vantideva (1172).',
       '自乌恰拉即位（1101年）起：与达马拉之战，苏萨拉与僭主比克沙遮罗之治，及阇耶僧诃——迦尔诃纳于其时撰《王河》（1148—1149年）——至洛哈拉一系终于万提提婆（1172年）止。',
       G(225.8, 1160, '1152–1176 CE', 1.45, LH),
       CC(AGR, g('C', 'Civil wars with the damaras and pretenders.', '与达马拉及僭主之内战。'), g('A', 'Kalhana\'s Rajatarangini, the model of Kashmiri historiography.', '迦尔诃纳之《王河》，克什米尔史学之典范。'), T_STD, g('D', 'Chronic revolts of the damaras; kings murdered and deposed.', '达马拉叛乱不断；诸王遭弑废。'), ORD)),
    X3(1172, 1320, 'Vuppadeva dynasty', '武帕提婆王朝',
       'From the election of Vuppadeva (1172): kings dominated by their nobles, the Mongol inroads after 1235 and the shrinking of the kingdom, until the invasion of Zulju and the flight of Suhadeva (1320).',
       '自武帕提婆被推举（1172年）起：诸王受制于贵族，1235年后蒙古侵扰，王国日蹙，至左勒朱入侵与苏哈提婆出逃（1320年）止。',
       G(226.7, 1250, '1250–1259 CE', 1.4, LH),
       CC(AGR_LE, g('D', 'Mongol inroads and Zulju\'s invasion went unopposed.', '蒙古侵扰与左勒朱入侵无所抵御。'), le('C', 'Jonaraja\'s later account only.', '仅见乔纳罗阇之后世记载。'), T_LE, g('D', 'Kings driven out by their officials; a shrinking realm.', '诸王为官员所逐；疆域日蹙。'), ORD_LE))]
if A1:
    SPEC[LOH].append(X3(1320, 1323, 'Reign of Rinchan', '仁钦时期',
       'Short phase: a ruling house of its own (Ph2 b). From Rinchan\'s seizure of the throne after Zulju\'s invasion (1320): his conversion to Islam as Sultan Sadr al-Din, until his death (1323).',
       '短阶段：自成一家（Ph2 b）。自左勒朱入侵后仁钦夺位（1320年）起：其改宗伊斯兰教称苏丹萨德尔丁，至其卒（1323年）止。',
       G(201.65, 1320, '1294–1325 CE', 1.1, 'Kashmir'), CC(AGR_LE, le('C', 'beat the Lavanyas after Zulju\'s raid.', '左勒朱袭掠后败拉瓦尼亚人。'), le('C', 'first mosque of Srinagar (Bulbul Shah).', '斯利那加首座清真寺（布尔布尔沙）。'), T_LE, KG, ORD_LE)))
SPEC[LOH].append(X3(1323, 1339, 'Udayanadeva and Kota Rani', '乌达亚纳提婆与科塔·拉尼',
    ('After the gap: ' if not A1 else '') + 'From the recall of Udayanadeva (1323): his reign with Queen Kota Rani, a Mongol raid, and Kota Rani\'s own reign, until the minister Shah Mir seized the throne (1339).',
    ('中断之后：' if not A1 else '') + '自乌达亚纳提婆被召回（1323年）起：其与科塔·拉尼女王共治，蒙古一次袭掠，及科塔·拉尼亲政，至大臣沙米尔夺位（1339年）止。',
    G(201.7, 1330, '1326–1343 CE', 1.2, 'Kashmir'), CC(AGR_LE, le('C', 'Udayanadeva fled a Mongol raid that Kota Rani repelled.', '乌达亚纳提婆逃避蒙古袭掠，科塔·拉尼击退之。'), le('C', 'little recorded.', '记载甚少。'), T_LE, FAC, ORD_LE)))

for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {
    GWA: [(J(25, 1430, 'Gwalior and the Chambal country with Dholpur and Mandrayal', '瓜廖尔与昌巴尔一带，连同托尔布尔与曼德拉亚尔', 0.68),
           CC(AGR, g('B', 'Held Gwalior against Mallu Iqbal, Hushang Shah and the Sayyids.', '据瓜廖尔抗马卢·伊克巴尔、胡尚沙与赛义德诸王。'), g('B', 'Jain rock carvings of the fort and Raidhu\'s Apabhramsha works.', '堡中耆那摩崖造像与赖杜之阿波布朗舍语作品。'), T_STD, KG, ORD)),
          (J(30, 1500, 'Gwalior with Narwar as a dependency until 1508', '瓜廖尔，至1508年并有属地纳尔瓦尔', 0.8),
           CC(AGR, g('B', 'Man Singh held the fort against Sikandar Lodi (1505–1506).', '曼·辛格据堡抗西坎达尔·洛迪（1505—1506年）。'), g('A', 'Man Singh\'s Manakutuhala and the Gwalior dhrupad shaped north Indian music.', '曼·辛格之《曼氏乐论》与瓜廖尔德鲁帕德塑造北印度音乐。'), g('B', 'The Man Mandir palace with its glazed tilework.', '饰釉砖之曼宫。'), KG, ORD))]}
if TAR:
    ADDSPEC[TAR] = [(TAR_PH[1], TAR_PH[2])]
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
                      note_en=v[10], note_zh=v[11], source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S161)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
SUL, SULF, JAM, WALI, KING, QUEEN, SHAH, MIRZA, RAJA, MALIK, AMIR = ('title.sultan', 'title.sultana', 'title.jam', 'title.wali', 'title.king', 'title.queen',
                                                                    'title.shah_shaa', 'title.mirza', 'title.raja', 'title.malik', 'title.amir')

# Delhi Sultanate (enwiki "List of sultans of Delhi")
LD = ('enwiki "List of sultans of Delhi"', '英文维基“德里苏丹列表”')
for rid, en, zh, s, e, title, role, xe, xz, ae in [
        ('R009345', 'Quṭb al-Dīn Aybak', '库特布丁·艾伊拜克', 1206, 1210, SUL, 'monarch', 'Ghurid governor; assumed power at Lahore 25 June 1206', '古尔总督；1206年6月25日于拉合尔掌权', 'Qutb ud-Din Aibak'),
        ('R009346', 'Ārām Shāh', '阿拉姆沙', 1210, 1211, SUL, 'monarch', 'possibly a son of Aibak; defeated by Iltutmish', '或为艾伊拜克之子；为伊勒图特米什所败', 'Aram Shah'),
        ('R009347', 'Shams al-Dīn Iltutmish', '沙姆斯丁·伊勒图特米什', 1211, 1236, SUL, 'monarch', 'slave and son-in-law of Aibak; invested by the caliph (1229)', '艾伊拜克之奴与婿；受哈里发册封（1229年）', 'Iltutmish'),
        ('R009348', 'Rukn al-Dīn Fīrūz', '鲁克努丁·菲鲁兹', 1236, 1236, SUL, 'monarch', 'deposed and killed by the nobles', '为贵族所废杀', 'Rukn ud-Din Firuz'),
        ('R009349', 'Raḍiyya', '拉齐娅', 1236, 1240, SULF, 'monarch', 'daughter of Iltutmish; overthrown by the nobles', '伊勒图特米什之女；为贵族所推翻', 'Razia Sultana'),
        ('R009350', 'Muʿizz al-Dīn Bahrām', '穆伊兹丁·巴赫拉姆', 1240, 1242, SUL, 'monarch', '', '', 'Muiz ud-Din Bahram'),
        ('R009351', 'ʿAlāʾ al-Dīn Masʿūd', '阿拉丁·马苏德', 1242, 1246, SUL, 'monarch', '', '', 'Ala ud-Din Masud'),
        ('R009352', 'Nāṣir al-Dīn Maḥmūd', '纳西尔丁·马哈茂德', 1246, 1266, SUL, 'monarch', 'Balban as naib (regent) held power', '巴尔班以摄政（纳伊布）掌权', 'Nasiruddin Mahmud'),
        ('R009353', 'Ghiyāth al-Dīn Balban', '吉亚斯丁·巴尔班', 1266, 1287, SUL, 'monarch', 'slave of Iltutmish; a house of his own', '伊勒图特米什之奴；自成一家', 'Balban'),
        ('R009354', 'Muʿizz al-Dīn Kayqubād', '穆伊兹丁·凯库巴德', 1287, 1290, SUL, 'monarch', 'grandson of Balban', '巴尔班之孙', 'Qaiqabad'),
        ('R009355', 'Shams al-Dīn Kayūmarth', '沙姆斯丁·凯尤马尔斯', 1290, 1290, SUL, 'monarch', 'infant son of Kayqubad, killed in the Khalji seizure of power', '凯库巴德之幼子，卡尔吉夺权时被杀', 'Kayumars'),
        ('R010272', 'Jalāl al-Dīn Fīrūz Khaljī', '贾拉勒丁·菲鲁兹·卡尔吉', 1290, 1296, SUL, 'monarch', 'murdered by his nephew Alauddin', '为其侄阿拉丁所杀', 'Jalal ud-Din Khalji'),
        (None, 'Rukn al-Dīn Ibrāhīm', '鲁克努丁·易卜拉欣', 1296, 1296, SUL, 'monarch', 'young son of Jalal al-Din, titular ruler under his mother for four months', '贾拉勒丁之幼子，在其母摄政下名义在位四个月', 'Ruknuddin Ibrahim'),
        ('R010273', 'ʿAlāʾ al-Dīn Muḥammad Khaljī', '阿拉丁·穆罕默德·卡尔吉', 1296, 1316, SUL, 'monarch', 'Alauddin Khalji', '阿拉丁·卡尔吉', 'Alauddin Khalji'),
        ('R010274', 'Shihāb al-Dīn ʿUmar', '希哈卜丁·欧麦尔', 1316, 1316, SUL, 'monarch', 'child figurehead of Malik Kafur', '马利克·卡富尔所立之幼主', 'Shihabuddin Omar'),
        ('R010275', 'Quṭb al-Dīn Mubārak Shāh', '古特卜丁·穆巴拉克沙', 1316, 1320, SUL, 'monarch', 'assassinated by Khusrau Khan', '为库斯劳汗所刺杀', 'Qutbuddin Mubarak Shah'),
        ('R010276', 'Nāṣir al-Dīn Khusraw', '纳西尔丁·库斯劳', 1320, 1320, SUL, 'monarch', 'Khusrau Khan, a court favourite of no dynasty; ruled July–September 1320', '库斯劳汗，宠臣，非王族；在位1320年7—9月', 'Khusrau Khan'),
        ('R013115', 'Ghiyāth al-Dīn Tughluq', '吉亚斯丁·图格鲁克', 1320, 1325, SUL, 'monarch', 'Ghazi Malik, governor of Dipalpur', '加齐·马利克，迪帕尔布尔总督', 'Ghiyath al-Din Tughluq'),
        ('R013116', 'Muḥammad bin Tughluq', '穆罕默德·本·图格鲁克', 1325, 1351, SUL, 'monarch', 'died near Thatta on campaign (20 March 1351)', '出征中卒于塔塔附近（1351年3月20日）', 'Muhammad bin Tughluq'),
        ('R013117', 'Fīrūz Shāh Tughluq', '菲鲁兹·沙·图格鲁克', 1351, 1388, SUL, 'monarch', '', '', 'Firuz Shah Tughlaq'),
        ('R013118', 'Ghiyāth al-Dīn Tughluq II', '吉亚斯丁·图格鲁克二世', 1388, 1389, SUL, 'monarch', 'killed in a palace coup', '死于宫廷政变', 'Tughluq Khan'),
        ('R013119', 'Abū Bakr Shāh', '阿布·巴克尔沙', 1389, 1390, SUL, 'monarch', 'deposed by his uncle', '为其叔所废', 'Abu Bakr Shah'),
        ('R013120', 'Nāṣir al-Dīn Muḥammad Shāh', '纳西尔丁·穆罕默德沙', 1390, 1394, SUL, 'monarch', 'son of Firuz Shah', '菲鲁兹沙之子', 'Muhammad Shah III'),
        ('R013121', 'ʿAlāʾ al-Dīn Sikandar Shāh', '阿拉丁·西坎达尔沙', 1394, 1394, SUL, 'monarch', 'reigned about six weeks', '在位约六周', 'Sikandar Shah I'),
        ('R013123', 'Nāṣir al-Dīn Maḥmūd Shāh', '纳西尔丁·马哈茂德沙', 1394, 1413, SUL, 'monarch', 'fled before Timur (1398); Mallu Iqbal ruled in his name until 1405', '帖木儿至时出逃（1398年）；马卢·伊克巴尔以其名统治至1405年', 'Mahmud Shah Tughluq'),
        ('R013122', 'Nāṣir al-Dīn Nuṣrat Shāh', '纳西尔丁·努斯拉特沙', 1394, 1398, SUL, 'rival_claimant', 'rival sultan at Firuzabad', '菲鲁扎巴德之对立苏丹', 'Nusrat Shah'),
        (None, 'Dawlat Khān Lodī', '道拉特汗·洛迪', 1413, 1414, MALIK, 'monarch', 'chosen by the nobles after Mahmud Shah\'s death; did not take the title of sultan', '马哈茂德沙死后为贵族所推，未称苏丹', 'Daulat Khan Lodi'),
        ('R013977', 'Khiḍr Khān', '赫兹尔汗', 1414, 1421, 'title.rayat_i_ala', 'monarch', 'Timurid deputy of Multan; ruled Delhi as Rayat-i-Ala, the khutba read for Shah Rukh', '帖木儿王朝之木尔坦代理人；以高旗之号统治德里，呼图白为沙哈鲁诵读', 'Khizr Khan'),
        ('R013978', 'Muʿizz al-Dīn Mubārak Shāh', '穆伊兹丁·穆巴拉克沙', 1421, 1434, SUL, 'monarch', 'took the royal title; assassinated', '始称王号；遇刺', 'Mubarak Shah'),
        ('R013979', 'Muḥammad Shāh', '穆罕默德沙', 1434, 1445, SUL, 'monarch', 'grandson of Khizr Khan', '赫兹尔汗之孙', 'Muhammad Shah IV'),
        ('R013980', 'ʿAlāʾ al-Dīn ʿĀlam Shāh', '阿拉丁·阿拉姆沙', 1445, 1451, SUL, 'monarch', 'ceded Delhi to Bahlul Lodi and retired to Badaun', '让德里于巴赫鲁尔·洛迪，退居巴达云', 'Ala-ud-Din Shah'),
        ('R014361', 'Bahlūl Lodī', '巴赫鲁尔·洛迪', 1451, 1489, SUL, 'monarch', 'Afghan governor of Sirhind', '锡尔欣德之阿富汗总督', 'Bahlul Khan Lodi'),
        ('R014362', 'Sikandar Lodī', '西坎达尔·洛迪', 1489, 1517, SUL, 'monarch', 'founded Agra as a capital', '建阿格拉为都', 'Sikandar Khan Lodi'),
        ('R014363', 'Ibrāhīm Lodī', '易卜拉欣·洛迪', 1517, 1526, SUL, 'monarch', 'killed at Panipat (21 April 1526)', '战死于帕尼帕特（1526年4月21日）', 'Ibrahim Khan Lodi')]:
    R(DEL, rid, en, zh, s, e, title, role, lst=LD, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Soomras (enwiki list, a chronicle list: tier B)
LSO = ('enwiki "Soomra dynasty" (chronicle list; dates disputed)', '英文维基“苏姆拉王朝”（编年王表；年代有争议）')
SOR = [('R007804', 'Bhūngar I', '布恩伽尔一世', 1053, 1068, ''), ('R007805', 'Dodo I', '多多一世', 1068, 1092, ''), ('R007807', 'Sanghār', '桑伽尔', 1092, 1107, ''),
       ('R007808', 'Khafīf II', '哈菲夫二世', 1107, 1142, ''), ('R007809', 'ʿUmar I', '欧麦尔一世', 1142, 1181, ''), ('R007810', 'Dodo II', '多多二世', 1181, 1195, ''),
       ('R007811', 'Bhūngar II', '布恩伽尔二世', 1195, 1226, ''), ('R007812', 'Chanesar', '查内萨尔', 1226, 1228, 'perhaps the lord of Debal who submitted to Iltutmish (1228)'),
       ('R007813', 'Ganhwar', '甘瓦尔', 1228, 1236, ''), ('R007814', 'Chanesar', '查内萨尔', 1236, 1237, 'second reign'), ('R007815', 'Ganhwar', '甘瓦尔', 1237, 1241, 'second reign'),
       ('R007816', 'Muḥammad Tūr', '穆罕默德·图尔', 1241, 1256, ''), ('R007817', 'Ganhwar II', '甘瓦尔二世', 1256, 1259, ''), ('R007818', 'Dodo III', '多多三世', 1259, 1273, ''),
       ('R007819', 'Tāʾī', '泰伊', 1273, 1283, ''), ('R007820', 'Chanesar II', '查内萨尔二世', 1283, 1300, ''), ('R007821', 'Bhūngar III', '布恩伽尔三世', 1300, 1315, ''),
       ('R007822', 'Khafīf III', '哈菲夫三世', 1315, 1333, ''), ('R007823', 'Dodo IV', '多多四世', 1333, 1336, ''), ('R007824', 'ʿUmar II', '欧麦尔二世', 1336, 1337, ''),
       ('R007825', 'Bhūngar IV', '布恩伽尔四世', 1337, 1341, ''), ('R007826', 'Hamīr II', '哈米尔二世', 1341, 1351, 'last Soomra king of Thatta')]
ZXZ = {'perhaps the lord of Debal who submitted to Iltutmish (1228)': '或即降伊勒图特米什之德巴尔之主（1228年）', 'second reign': '第二次在位', 'last Soomra king of Thatta': '塔塔之末代苏姆拉王'}
if A6:
    DROP('R007803', 'founder Soomar (1026–1053) before the polity\'s start under D6 a (the Sumras established in Lower Sind in 1053, CHI III; named in the span note; S161)')
else:
    R(SOO, 'R007803', 'Sūmar', '苏马尔', 1026, 1053, AMIR, sp='circa', ep='circa', cert='disputed', lst=LSO, src='enwiki;britannica_sumra', x_en='eponymous founder', x_zh='同名开国者', alt_en='Soomar', alt_zh='苏马尔')
for rid, en, zh, s, e, xe in SOR:
    R(SOO, rid, en, zh, s, e, AMIR, sp='circa', ep='circa', cert='disputed', lst=LSO, x_en=xe, x_zh=ZXZ.get(xe, ''))
R(SOO, 'R007806', 'Zaynab Tārī', '宰纳布·塔里', 1092, 1098, 'title.regent_shezheng', 'regent', sp='circa', ep='circa', cert='disputed', lst=LSO, x_en='regent for Sanghar', x_zh='为桑伽尔摄政')

# Sammas (enwiki list after M. H. Syed's reconstruction; CHI III dates Nizam al-Din from 1439)
LSA = ('enwiki "Samma dynasty" (chronology after M. H. Syed)', '英文维基“萨马王朝”（年代据M. H. 赛义德）')
for rid, en, zh, s, e, ae, xe, xz in [
        ('R013326', 'Jām Unar', '贾姆·乌纳尔', 1351, 1352, 'Feroz-ud-Din Unar I', 'declared independence from Delhi', '宣布脱离德里独立'),
        ('R013327', 'Jām Banbhīna', '贾姆·班比纳', 1352, 1367, 'Sadr-ud-Din Banbinah I', 'surrendered to Firuz Shah and was taken to Delhi', '降菲鲁兹沙，被押往德里'),
        ('R013328', 'Jām Tamāchī', '贾姆·塔马奇', 1367, 1371, 'Rukn-ud-Din Tamachi', 'first reign', '第一次在位'),
        ('R013329', 'Jām Togāchī', '贾姆·托加奇', 1368, 1370, 'Khair-ud-Din Togachi', 'co-ruler (diarchy)', '共治'),
        ('R013330', 'Jām Jūna I', '贾姆·朱纳一世', 1371, 1389, 'Ala-ud-Din Juna I', 'brother of Banbhina, set up with Firuz Shah\'s backing (investiture)', '班比纳之弟，借菲鲁兹沙之支持即位（授封）'),
        ('R013331', 'Jām Tamāchī', '贾姆·塔马奇', 1389, 1392, 'Rukn-ud-Din Tamachi', 'second reign', '第二次在位'),
        ('R013332', 'Jām Ṣalāḥ al-Dīn', '贾姆·萨拉赫丁', 1392, 1404, 'Unar II', 'Unar II', '乌纳尔二世'),
        ('R013333', 'Jām Niẓām al-Dīn I', '贾姆·尼扎姆丁一世', 1404, 1406, 'Jam Nizam', '', ''),
        ('R013334', 'Jām ʿAlī Shēr', '贾姆·阿里·谢尔', 1406, 1412, 'Ali Sher', 'murdered by his cousins', '为其堂兄弟所杀'),
        ('R013335', 'Jām Karan', '贾姆·卡兰', 1412, 1412, 'Karan', '', ''),
        ('R013336', 'Jām Sikandar I', '贾姆·西坎达尔一世', 1412, 1413, 'Sadr-ud-Din Sikandar I', '', ''),
        ('R013337', 'Jām Fatḥ Khān', '贾姆·法特赫汗', 1413, 1428, 'Nasir-ud-Din Fath', 'Pir Muhammad took Multan and Uch in his time', '其时皮尔·穆罕默德取木尔坦与乌奇'),
        ('R013338', 'Jām Tughluq', '贾姆·图格鲁克', 1428, 1442, 'Juna II', 'Juna II', '朱纳二世'),
        ('R013339', 'Jām Mubārak', '贾姆·穆巴拉克', 1442, 1442, 'Mubarak Khan', 'a usurper for three days', '篡位三日'),
        ('R013340', 'Jām Sikandar II', '贾姆·西坎达尔二世', 1442, 1444, 'Sikandar II', '', ''),
        ('R013341', 'Jām Rāydhan', '贾姆·赖丹', 1444, 1453, 'Raidhan', '', ''),
        ('R013342', 'Jām Sanjar', '贾姆·桑贾尔', 1453, 1461, 'Sadr-ud-Din Sanjar', '', ''),
        ('R013343', 'Jām Niẓām al-Dīn II', '贾姆·尼扎姆丁二世', 1461, 1508, 'Jam Nindo', 'Nindo; CHI III dates his accession to 1439', '宁多；《剑桥印度史》第3卷系其即位于1439年'),
        ('R013344', 'Jām Fīrūz', '贾姆·菲鲁兹', 1508, 1524, 'Nasir-ud-Din Feroz', 'driven out by Shah Beg Arghun; fled to Gujarat', '为沙·贝格·阿鲁浑所逐，逃往古吉拉特')]:
    R(SAM, rid, en, zh, s, e, JAM, sp='circa', ep='circa', cert='disputed', lst=LSA, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;chi3_sind' if rid == 'R013343' else W)

# Multan (CHI III chronology; enwiki gives 1445 and 1469)
LLA = ('CHI III; enwiki "Langah Sultanate"', '《剑桥印度史》第3卷；英文维基“朗迦苏丹国”')
if A7:
    R(LAN, None, 'Shaikh Yūsuf Qureshī', '谢赫·优素福·古莱氏', 1438, 1440, 'title.sheikh', lst=LLA, src='enwiki;chi3_sind', x_en='descendant of Bahauddin Zakariya, chosen by the people of Multan; banished to Delhi', x_zh='巴哈丁·扎卡里亚之后裔，木尔坦民众所推；被逐往德里', alt_en='Sheikh Yousaf Qureshi', alt_zh='谢赫·优素福·古莱氏')
for rid, en, zh, s, e, sp_, ep_, xe, xz, ae in [
        ('R014327', 'Quṭb al-Dīn Maḥmūd', '古特卜丁·马哈茂德', 1440, 1456, 'exact', 'exact', 'Rai Sahra Langah; CHI III (enwiki 1445–1469)', '赖·萨赫拉·朗迦；《剑桥印度史》第3卷（英文维基作1445—1469年）', 'Rai Sahra Langah'),
        ('R014328', 'Ḥusayn I', '侯赛因一世', 1456, 1498, 'exact', 'circa', 'abdicated for his son Firuz', '让位于其子菲鲁兹', 'Husain Langah'),
        ('R014329', 'Fīrūz', '菲鲁兹', 1498, 1499, 'circa', 'circa', 'poisoned', '被毒杀', 'Feroz Khan Langah'),
        ('R014330', 'Ḥusayn I', '侯赛因一世', 1499, 1502, 'circa', 'exact', 'second reign; died 31 August 1502', '第二次在位；卒于1502年8月31日', 'Husain Langah'),
        ('R014331', 'Maḥmūd', '马哈茂德', 1502, 1527, 'exact', 'exact', 'Budha Khan, grandson of Husain I; poisoned during the Arghun invasion (CHI III; enwiki 1525)', '布达汗，侯赛因一世之孙；阿鲁浑入侵时被毒杀（《剑桥印度史》第3卷；英文维基作1525年）', 'Mahmud Shah Langah II'),
        ('R014332', 'Ḥusayn II', '侯赛因二世', 1527, 1528, 'exact', 'exact', 'infant son of Mahmud, proclaimed by the army; Multan fell to the Arghuns (1528)', '马哈茂德之幼子，军队所立；木尔坦陷于阿鲁浑（1528年）', 'Husseyn Langah II')]:
    R(LAN, rid, en, zh, s, e, SUL, sp=sp_, ep=ep_, lst=LLA, src='enwiki;chi3_sind', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
DROP('R014333', 'Lashkar (1527–1530) is not in the ruler lists read (enwiki, CHI III); after the Arghun capture of 1528 Multan was held by an Arghun governor and then by Langar Khan for Kamran Mirza (S161)')

# Mewat (enwiki list of the walis; family tradition, dates disputed)
LMW = ('enwiki "Khanzadas of Mewat" (list of walis)', '英文维基“米瓦特的汗扎达”（瓦利列表）')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R013588', 'Bahādur Nāhar', '巴哈杜尔·纳哈尔', MW_S, 1402, 'Nahar Khan, formerly Sonpar Pal; wali by Firuz Shah\'s grant from 1372' if A5 else 'Nahar Khan, formerly Sonpar Pal', '纳哈尔汗，原名索恩帕尔·帕尔；1372年起受菲鲁兹沙封为瓦利' if A5 else '纳哈尔汗，原名索恩帕尔·帕尔', 'Raja Nahar Khan'),
        ('R013589', 'Bahādur Khān', '巴哈杜尔汗', 1402, 1412, 'founded Bahadurpur (1406)', '建巴哈杜尔布尔（1406年）', 'Khanzada Bahadur Khan'),
        ('R013590', 'Aqlīm Khān', '阿克利姆汗', 1412, 1417, '', '', 'Akleem Khan'),
        ('R013591', 'Fīrūz Khān', '菲鲁兹汗', 1417, 1422, 'founded Ferozepur Jhirka (1419)', '建菲罗兹布尔吉尔卡（1419年）', 'Feroz Khan'),
        ('R013592', 'Jalāl Khān', '贾拉尔汗', 1422, 1443, 'revolted against Mubarak Shah (1425)', '反抗穆巴拉克沙（1425年）', 'Jallu'),
        ('R013593', 'Aḥmad Khān', '艾哈迈德汗', 1443, 1468, 'submitted to Bahlul Lodi', '归附巴赫鲁尔·洛迪', 'Ahmad Khan'),
        ('R013594', 'Zakariyā Khān', '扎卡里亚汗', 1468, 1485, '', '', 'Zakaria Khan'),
        ('R013595', 'ʿAlāwal Khān', '阿拉瓦尔汗', 1485, 1504, 'took the Bala Qila of Alwar', '取阿尔瓦尔之巴拉堡', 'Alawal Khan'),
        ('R013596', 'Ḥasan Khān Mewātī', '哈桑汗·梅瓦提', 1504, 1527, 'styled Shah-e-Mewat (1505); killed at Khanwa', '号米瓦特沙（1505年）；战死于坎瓦', 'Hasan Khan Mewati')]:
    R(MWT, rid, en, zh, s, e, WALI, sp='circa', ep='exact' if e == 1527 else 'circa', cert='disputed', lst=LMW, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Jaunpur (enwiki list; Saeed 1965)
LJA = ('enwiki "Jaunpur Sultanate"; Saeed (1965)', '英文维基“江布尔苏丹国”；萨伊德（1965年）')
if A2:
    R(JAU, 'R013815', 'Malik Sarwar', '马利克·萨尔瓦尔', 1394, 1399, MALIK, lst=LJA, src='enwiki;saeed_jaunpur', x_en='Khwaja-i-Jahan, Malik al-Sharq, Atabak-i Azam; declared his independence', x_zh='世界之主、东方之主、大阿塔伯克；宣布独立', alt_en='Malik-us-Sharq', alt_zh='东方之主')
else:
    DROP('R013815', 'Malik Sarwar (1394–1399), governor of Jaunpur before the polity\'s start under D2 b (named in the span note as the nominal start; S161)')
for rid, en, zh, s, e, ep_, xe, xz, ae in [
        ('R013816', 'Mubārak Shāh', '穆巴拉克沙', 1399, 1402, 'exact', 'Malik Qaranfal, adopted son of Malik Sarwar; first coins and khutba in his own name', '马利克·卡兰法尔，马利克·萨尔瓦尔之养子；首以己名铸钱、诵呼图白', 'Malik Qaranfal'),
        ('R013817', 'Shams al-Dīn Ibrāhīm Shāh', '沙姆斯丁·伊卜拉欣沙', 1402, 1440, 'exact', 'younger brother of Mubarak Shah', '穆巴拉克沙之弟', 'Ibrahim Shah Sharqi'),
        ('R013818', 'Nāṣir al-Dīn Maḥmūd Shāh', '纳西尔丁·马哈茂德沙', 1440, 1457, 'exact', 'besieged Delhi (1452)', '围德里（1452年）', 'Mahmud Shah Sharqi'),
        ('R013819', 'Muḥammad Shāh', '穆罕默德沙', 1457, 1458, 'exact', 'Bhikhan; killed by his brother Husain\'s army', '比坎；为其弟侯赛因之军所杀', 'Bhikhan'),
        ('R013820', 'Ḥusayn Shāh', '侯赛因沙', 1458, JA_E, 'circa' if A3 else 'exact', 'lost Jaunpur (1479), held Bihar until 1494, died at Kahalgaon (1505)' if A3 else 'lost Jaunpur (1479); held Bihar until 1494 and died at Kahalgaon (1505)', '失江布尔（1479年），据比哈尔至1494年，卒于卡哈尔冈（1505年）', 'Hussain Shah Sharqi')]:
    R(JAU, rid, en, zh, s, e, SUL, ep=ep_, lst=LJA, src='enwiki;saeed_jaunpur', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Kashmir Sultanate (enwiki "List of monarchs of Kashmir", after Jonaraja; CHI III has an older chronology)
LKS = ('enwiki "List of monarchs of Kashmir"', '英文维基“克什米尔君主列表”')
KSR = [('R023624', 'Shams al-Dīn Shāh Mīr', '沙姆斯丁·沙米尔', 1339, 1342, SUL, 'Shah Mir; seized the throne from Kota Rani (4 July 1339)', '沙米尔；自科塔·拉尼手中夺位（1339年7月4日）', 'Shams-ud-Din Shah Mir'),
       (None, 'Jamshīd', '贾姆希德', 1342, 1343, SUL, 'usurped by his brother', '为其弟所篡', 'Jamshid Shah'),
       (None, 'ʿAlāʾ al-Dīn ʿAlī Shēr', '阿拉丁·阿里·谢尔', 1343, 1354, SUL, '', '', 'Alau\'d-Din Shah'),
       (None, 'Shihāb al-Dīn', '希哈卜丁', 1354, 1373, SUL, 'conquered Pakhli, Swat and Ladakh', '征服帕赫利、斯瓦特与拉达克', 'Shihabu\'d-Din Shah'),
       (None, 'Quṭb al-Dīn', '古特卜丁', 1373, 1389, SUL, 'Hindal', '欣达尔', 'Qutbu\'d-Din Shah'),
       ('R023625', 'Sikandar', '西坎达尔', 1389, 1413, SUL, 'Butshikan ("idol-breaker")', '“毁像者”', 'Sikandar Butshikan'),
       (None, 'ʿAlī Shāh', '阿里沙', 1413, 1418, SUL, 'first reign; abdicated', '第一次在位；退位', 'Ali Shah'),
       (None, 'Zayn al-ʿĀbidīn', '扎因-乌尔-阿比丁', 1418, 1419, SUL, 'first reign', '第一次在位', 'Zain-ul-Abidin'),
       (None, 'ʿAlī Shāh', '阿里沙', 1419, 1420, SUL, 'second reign', '第二次在位', 'Ali Shah'),
       ('R023626', 'Zayn al-ʿĀbidīn', '扎因-乌尔-阿比丁', 1420, 1470, SUL, 'second reign; Budshah ("great king")', '第二次在位；号“大王”', 'Zain-ul-Abidin'),
       (None, 'Ḥaydar Shāh', '海达尔沙', 1470, 1472, SUL, 'Haji Khan', '哈吉汗', 'Haider Shah'),
       (None, 'Ḥasan Shāh', '哈桑沙', 1472, 1484, SUL, '', '', 'Hasan Shah'),
       (None, 'Muḥammad Shāh', '穆罕默德沙', 1484, 1486, SUL, 'first of five reigns', '五次在位之第一次', 'Muhammad Shah'),
       (None, 'Fatḥ Shāh', '法特赫沙', 1486, 1493, SUL, 'first of three reigns', '三次在位之第一次', 'Fateh Shah'),
       (None, 'Muḥammad Shāh', '穆罕默德沙', 1493, 1505, SUL, 'second reign', '第二次在位', 'Muhammad Shah'),
       (None, 'Fatḥ Shāh', '法特赫沙', 1505, 1514, SUL, 'second reign', '第二次在位', 'Fateh Shah'),
       (None, 'Muḥammad Shāh', '穆罕默德沙', 1514, 1515, SUL, 'third reign', '第三次在位', 'Muhammad Shah'),
       (None, 'Fatḥ Shāh', '法特赫沙', 1515, 1517, SUL, 'third reign', '第三次在位', 'Fateh Shah'),
       (None, 'Muḥammad Shāh', '穆罕默德沙', 1517, 1528, SUL, 'fourth reign', '第四次在位', 'Muhammad Shah'),
       (None, 'Ibrāhīm Shāh', '伊卜拉欣沙', 1528, 1528, SUL, 'first reign', '第一次在位', 'Ibrahim Shah'),
       (None, 'Nāzuk Shāh', '纳祖克沙', 1528, 1530, SUL, 'Nadir Shah; first reign', '纳迪尔沙；第一次在位', 'Nazuk Shah'),
       (None, 'Muḥammad Shāh', '穆罕默德沙', 1530, 1537, SUL, 'fifth reign', '第五次在位', 'Muhammad Shah'),
       (None, 'Shams al-Dīn II', '沙姆斯丁二世', 1537, 1540, SUL, '', '', 'Shamsu\'d-Din Shah II'),
       (None, 'Ismāʿīl Shāh', '伊斯玛仪沙', 1540, 1540, SUL, 'first reign', '第一次在位', 'Ismail Shah')]
for rid, en, zh, s, e, title, xe, xz, ae in KSR:
    R(KAS, rid, en, zh, s, e, title, lst=LKS, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
if A8:
    R(KAS, None, 'Nāzuk Shāh', '纳祖克沙', 1551, 1552, SUL, sp='exact', lst=LKS, x_en='second reign, as Mirza Haidar\'s figurehead from December 1540; the row starts at the end of the gap (1551)', x_zh='第二次在位，1540年12月起为米尔扎·海达尔之傀儡；本行自中断结束（1551年）起', alt_en='Nazuk Shah', alt_zh='纳祖克沙')
else:
    R(KAS, None, 'Nāzuk Shāh', '纳祖克沙', 1540, 1552, SUL, lst=LKS, x_en='second reign, as Mirza Haidar\'s figurehead', x_zh='第二次在位，为米尔扎·海达尔之傀儡', alt_en='Nazuk Shah', alt_zh='纳祖克沙')
    R(KAS, None, 'Mīrzā Muḥammad Ḥaydar Dughlāt', '米尔扎·穆罕默德·海达尔·杜格拉特', 1540, 1551, 'title.mirza', 'effective_ruler', src='enwiki;chi3_kashmir', lst=('CHI III; enwiki "Muhammad Haidar Dughlat"', '《剑桥印度史》第3卷；英文维基“穆罕默德·海达尔·杜格拉特”'),
      x_en='entered Srinagar 22 November 1540 as Humayun\'s vassal; killed in a revolt (1551)', x_zh='1540年11月22日以胡马雍藩臣身份入斯利那加；死于叛乱（1551年）', alt_en='Mirza Haidar Dughlat', alt_zh='米尔扎·海达尔·杜格拉特')
for rid, en, zh, s, e, xe, xz, ae in [
        (None, 'Ibrāhīm Shāh', '伊卜拉欣沙', 1552, 1555, 'second reign', '第二次在位', 'Ibrahim Shah'),
        (None, 'Ismāʿīl Shāh', '伊斯玛仪沙', 1555, 1557, 'second reign', '第二次在位', 'Ismail Shah'),
        ('R023627', 'Ḥabīb Shāh', '哈比卜沙', 1557, 1561, 'last Shah Mir sultan; dethroned by Ghazi Khan Chak', '沙米尔末代苏丹；为加齐汗·查克所废', 'Habib Shah'),
        ('R023628', 'Ghāzī Shāh Chak', '加齐沙·查克', 1561, 1563, 'Muhammad Humayun; abdicated', '穆罕默德·胡马雍；退位', 'Ghazi Shah Chak'),
        (None, 'Ḥusayn Shāh Chak', '侯赛因沙·查克', 1563, 1570, 'Nasir al-Din', '纳西尔丁', 'Husain Shah Chak'),
        (None, 'ʿAlī Shāh Chak', '阿里沙·查克', 1570, 1578, 'Zahir al-Din Muhammad Ali', '扎希尔丁·穆罕默德·阿里', 'Ali Shah Chak'),
        (None, 'Yūsuf Shāh Chak', '优素福沙·查克', 1578, 1579, 'first reign', '第一次在位', 'Yousuf Shah Chak'),
        (None, 'Mubārak Bayhaqī', '穆巴拉克·拜哈奇', 1579, 1579, 'a Baihaqi Sayyid who overthrew Yusuf Shah', '推翻优素福沙之拜哈奇赛义德', 'Mubarak Baihaqi'),
        (None, 'Lohar Chak', '洛哈尔·查克', 1579, 1580, 'Lohar Ghazi', '洛哈尔·加齐', 'Lohar Khan Chak'),
        ('R023629', 'Yūsuf Shāh Chak', '优素福沙·查克', 1580, 1586, 'second reign, restored with Mughal help; surrendered to Akbar\'s army (14 February 1586)', '第二次在位，借莫卧儿之助复位；降于阿克巴之军（1586年2月14日）', 'Yousuf Shah Chak'),
        (None, 'Yaʿqūb Shāh Chak', '叶尔孤白沙·查克', 1586, 1586, 'resisted the Mughals until his submission on 8 August 1589; the row ends with the polity (1586)', '抵抗莫卧儿至1589年8月8日归降；本行止于政权终结（1586年）', 'Yakub Shah Chak')]:
    R(KAS, rid, en, zh, s, e, SUL, lst=LKS, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, src='enwiki;chi3_kashmir' if s >= 1586 else W)

# Arghuns and Tarkhans (enwiki; CHI III)
LAR = ('enwiki "Arghun dynasty"; CHI III', '英文维基“阿鲁浑王朝”；《剑桥印度史》第3卷')
R(ARG, 'R015143', 'Shāh Beg Arghūn', '沙·贝格·阿鲁浑', 1520, 1524, SHAH, lst=LAR, src='enwiki;chi3_sind', x_en='Shah Shuja Beg; conquered Sindh (21 December 1520; CHI III gives 1521)', x_zh='沙·舒贾·贝格；征服信德（1520年12月21日；《剑桥印度史》第3卷作1521年）', alt_en='Shuja Beg Arghun', alt_zh='舒贾·贝格·阿鲁浑')
R(ARG, 'R015144', 'Shāh Ḥusayn Arghūn', '沙·侯赛因·阿鲁浑', 1524, 1554, SHAH, lst=LAR, src='enwiki;chi3_sind', x_en='set aside by the nobles (1554); died 1556', x_zh='为贵族所废（1554年）；卒于1556年', alt_en='Husayn Beg Arghun', alt_zh='侯赛因·贝格·阿鲁浑')
LTA = ('enwiki "Tarkhan dynasty"; CHI III', '英文维基“塔尔汗王朝”；《剑桥印度史》第3卷')
TPID = TAR if A4 else ARG
for en, zh, s, e, ep_, xe, xz, ae in [('Mīrzā Muḥammad ʿĪsā Tarkhān', '米尔扎·穆罕默德·伊萨·塔尔汗', 1554, 1567, 'exact', 'elected by the nobles; held all Sindh from Shah Husain\'s death (1556) except Bukkur', '为贵族所推举；自沙·侯赛因卒（1556年）起据除巴库尔外之信德', 'Isa Beg Tarkhan'),
                                      ('Mīrzā Muḥammad Bāqī Tarkhān', '米尔扎·穆罕默德·巴基·塔尔汗', 1567, 1585, 'exact', 'lost upper Sindh to Sultan Mahmud of Bukkur', '失上信德于巴库尔之苏丹马哈茂德', 'Muhammad Baqi Tarkhan'),
                                      ('Mīrzā Jānī Beg Tarkhān', '米尔扎·贾尼·贝格·塔尔汗', 1585, 1593, 'exact', 'surrendered to Abd al-Rahim Khan-i-Khanan; Mughal governor of Sindh until 1599', '降于阿卜杜勒·拉希姆汗汗；任莫卧儿信德总督至1599年', 'Jani Beg Tarkhan')]:
    R(TPID, None, en, zh, s, e, MIRZA, ep=ep_, lst=LTA, src='enwiki;chi3_sind', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Lohara (enwiki "Lohara dynasty" and "List of monarchs of Kashmir", after Stein's Rajatarangini)
LLO = ('enwiki "Lohara dynasty"; "List of monarchs of Kashmir"', '英文维基“洛哈拉王朝”；“克什米尔君主列表”')
for rid, en, zh, s, e, title, xe, xz, ae in [
        ('R023607', 'Saṃgrāmarāja', '僧伽罗摩罗阇', 1003, 1028, KING, 'adopted heir of Didda (8 August 1003); repelled Mahmud of Ghazni', '迪达之养子嗣君（1003年8月8日）；击退伽色尼之马哈茂德', 'Sangramaraja'),
        (None, 'Harirāja', '诃利罗阇', 1028, 1028, KING, 'reigned 22 days', '在位二十二日', 'Hariraja'),
        ('R023608', 'Ananta', '阿难多', 1028, 1063, KING, 'abdicated for Kalasha but kept power until 1076', '让位于迦拉沙而掌权至1076年', 'Ananta-deva'),
        ('R023609', 'Kalaśa', '迦拉沙', 1063, 1089, KING, 'died 12 November 1089', '卒于1089年11月12日', 'Kalasha'),
        (None, 'Utkarṣa', '乌特卡尔沙', 1089, 1089, KING, 'king of Lohara; deposed after 22 days', '洛哈拉王；二十二日后被废', 'Utkarsha'),
        ('R023610', 'Harṣa', '曷利沙', 1089, 1101, KING, 'killed in the revolt of Uccala (31 August 1101)', '死于乌恰拉之叛（1101年8月31日）', 'Harsha'),
        ('R023611', 'Uccala', '乌恰拉', 1101, 1111, KING, 'second Lohara line; murdered (8 December 1111)', '第二洛哈拉一系；遇弑（1111年12月8日）', 'Uchchala'),
        (None, 'Raḍḍa', '拉达', 1111, 1111, KING, 'a conspirator, one day', '谋弑者，一日', 'Radda'),
        (None, 'Salhaṇa', '萨尔哈纳', 1111, 1112, KING, 'puppet of Gargacandra', '加尔伽旃陀罗之傀儡', 'Salhana'),
        ('R023612', 'Sussala', '苏萨拉', 1112, 1120, KING, 'first reign', '第一次在位', 'Sussala'),
        (None, 'Bhikṣācara', '比克沙遮罗', 1120, 1121, KING, 'grandson of Harsha, set up by the damaras', '曷利沙之孙，达马拉所立', 'Bhiksacara'),
        (None, 'Sussala', '苏萨拉', 1121, 1128, KING, 'second reign', '第二次在位', 'Sussala'),
        ('R023613', 'Jayasiṃha', '阇耶僧诃', 1128, 1155, KING, 'Kalhana wrote the Rajatarangini in his reign', '迦尔诃纳于其在位时撰《王河》', 'Jayasimha'),
        (None, 'Paramāṇuka', '波罗摩努迦', 1155, 1165, KING, '', '', 'Paramanuka'),
        (None, 'Vantideva', '万提提婆', 1165, 1172, KING, 'often described as the last Lohara king', '常被视为洛哈拉末王', 'Vantideva'),
        (None, 'Vuppadeva', '武帕提婆', 1172, 1181, KING, 'elected by the people; founder of a new line', '民众推举；新一系之祖', 'Vuppadeva'),
        (None, 'Jassaka', '贾萨迦', 1181, 1199, KING, 'brother of Vuppadeva', '武帕提婆之弟', 'Jassaka'),
        (None, 'Jagadeva', '阇伽提婆', 1199, 1213, KING, 'poisoned', '被毒杀', 'Jagadeva'),
        (None, 'Rājadeva', '罗阇提婆', 1213, 1235, KING, '', '', 'Rajadeva'),
        (None, 'Saṃgrāmadeva', '僧伽罗摩提婆', 1235, 1252, KING, 'driven out and killed', '被逐而死', 'Samgramadeva'),
        (None, 'Rāmadeva', '罗摩提婆', 1252, 1273, KING, 'son of Rajadeva (enwiki "Lohara dynasty"; the list gives Samgramadeva to 1273)', '罗阇提婆之子（英文维基“洛哈拉王朝”；王表作僧伽罗摩提婆至1273年）', 'Ramadeva'),
        (None, 'Lakṣmaṇadeva', '罗什曼那提婆', 1273, 1286, KING, 'adopted heir of Ramadeva', '罗摩提婆之养子嗣君', 'Laksmandadeva'),
        (None, 'Siṃhadeva', '僧诃提婆', 1286, 1301, KING, '', '', 'Simhadeva'),
        ('R023614', 'Sūhadeva', '苏哈提婆', 1301, 1320, KING, 'fled from Zulju\'s invasion to Kishtwar', '因左勒朱入侵逃往基什特瓦尔', 'Suhadeva')]:
    R(LOH, rid, en, zh, s, e, title, lst=LLO, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh, sp='exact' if s <= 1128 else 'circa', ep='exact' if e <= 1128 else 'circa')
if A1:
    R(LOH, None, 'Rinchan', '仁钦', 1320, 1323, SUL, src='enwiki;chi3_kashmir', lst=('enwiki "List of monarchs of Kashmir"; CHI III', '英文维基“克什米尔君主列表”；《剑桥印度史》第3卷'),
      x_en='Sultan Sadr al-Din; a Ladakhi noble in the king\'s service (13 November 1320 – 1323)', x_zh='苏丹萨德尔丁；国王麾下之拉达克贵族（1320年11月13日—1323年）', alt_en='Sadr-ud-Din Shah', alt_zh='萨德尔丁沙')
R(LOH, 'R023643', 'Udayanadeva', '乌达亚纳提婆', 1323, 1338, KING, lst=LLO, x_en='brother of Suhadeva, recalled from Swat; husband of Kota Rani', x_zh='苏哈提婆之弟，自斯瓦特召回；科塔·拉尼之夫', alt_en='Udayana Deva', alt_zh='乌达亚纳提婆')
R(LOH, 'R023644', 'Koṭā Rānī', '科塔·拉尼', 1338, 1339, QUEEN, lst=LLO, x_en='overthrown by the minister Shah Mir', x_zh='为大臣沙米尔所推翻', alt_en='Kota Rani', alt_zh='科塔·拉尼')

# Tomaras of Gwalior (enwiki table; CHI III)
LGW = ('enwiki "Tomaras of Gwalior"', '英文维基“瓜廖尔的托马拉王朝”')
for en, zh, s, e, sp_, ep_, xe, xz, ae in [
        ('Vīrasiṃhadeva', '维罗僧诃提婆', 1394, 1400, 'circa', 'circa', 'seized Gwalior fort (1394); a Tughluq feudatory from c. 1375', '夺瓜廖尔堡（1394年）；约1375年起为图格鲁克藩臣', 'Bir Singh Deo'),
        ('Uddharaṇadeva', '乌达罗那提婆', 1400, 1402, 'circa', 'circa', 'attested as ruler in June 1401', '1401年6月见于记载为统治者', 'Uddharan Dev'),
        ('Vīramadeva', '维罗摩提婆', 1402, 1423, 'circa', 'circa', 'held Gwalior against Mallu Iqbal (1402–1403)', '据瓜廖尔抗马卢·伊克巴尔（1402—1403年）', 'Biram Deo'),
        ('Gaṇapatideva', '迦那钵底提婆', 1423, 1425, 'exact', 'exact', '', '', 'Ganpati Dev'),
        ('Ḍuṅgarendradeva', '栋伽连陀罗提婆', 1425, 1459, 'exact', 'exact', 'alias Dungara-simha; patron of the Jain carvings of the fort', '又名栋伽罗僧诃；堡中耆那造像之赞助者', 'Dungar Singh'),
        ('Kīrtisiṃhadeva', '吉帝僧诃提婆', 1459, 1479, 'exact', 'exact', 'supported Jaunpur against Bahlul Lodi', '支持江布尔抗巴赫鲁尔·洛迪', 'Kirti Singh'),
        ('Kalyāṇamalla', '迦利耶那摩罗', 1479, 1486, 'exact', 'exact', '', '', 'Kalyanmal'),
        ('Mānasiṃha', '曼·辛格', 1486, 1516, 'exact', 'exact', 'Man Singh Tomar; died July 1516', '曼·辛格·托马尔；卒于1516年7月', 'Man Singh'),
        ('Vikramāditya', '超日王', 1516, 1518, 'exact', 'circa', 'surrendered Gwalior to Ibrahim Lodi (1518: CHI III; enwiki to 1523); killed at Panipat (1526)', '以瓜廖尔降易卜拉欣·洛迪（1518年：《剑桥印度史》第3卷；英文维基至1523年）；战死于帕尼帕特（1526年）', 'Vikramajit')]:
    R(GWA, None, en, zh, s, e, RAJA, sp=sp_, ep=ep_, cert='probable', lst=LGW, src='enwiki;chi3_native', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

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
ABS, DUAL = 'gov.mon.absolute', 'gov.mon.dual'
SUN, SHI, ISM, HIN, JAIN = 'rel.sunni_islam', 'rel.shia_islam', 'rel.ismaili_islam', 'rel.hinduism', 'rel.jainism'
PER, SKT, SND, KSH, HND = 'lang.persian', 'lang.sanskrit', 'lang.sindhi', 'lang.kashmiri', 'lang.hindi'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary sultans', '世袭苏丹'), govs=None):
    s0, e0 = span_all(pid)
    for i, (gv, a, b, nen, nzh) in enumerate(govs or [(ABS, None, None, gnote[0], gnote[1])]):
        att(pid, 'government_type', gv, '', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh)
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed' if i else 'probable')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(eths):
        att(pid, 'ethnic_group', val, 'ruling', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
L_PER = (PER, None, None, 'Persian chancery and court', '波斯文书衙署与宫廷', 'probable')
R_SUN = (SUN, None, None, 'Sunni (Hanafi) sultans', '逊尼派（哈乃斐派）苏丹', 'probable')
basic(DEL, [('place.lahore', 1206, 1210, 'Lahore, Aibak\'s seat', '拉合尔，艾伊拜克之驻地'), ('place.delhi', 1210, 1526, 'Delhi (Mehrauli, Siri, Tughlaqabad, Firuzabad)', '德里（梅赫劳利、西里、图格鲁卡巴德、菲鲁扎巴德）'),
            ('place.devagiri', 1327, 1335, 'Daulatabad (Devagiri), second capital of Muhammad bin Tughluq', '道拉塔巴德（德瓦吉里），穆罕默德·本·图格鲁克之第二都城'), ('place.agra', 1506, 1526, 'Agra, Sikandar Lodi\'s capital', '阿格拉，西坎达尔·洛迪之都')],
      [R_SUN], [L_PER], [('eth.turkic', 1206, 1414, 'Turkic slave-soldier and Turko-Afghan houses (Mamluk, Khalji, Tughlaq)', '突厥奴隶军人与突厥—阿富汗家族（马穆鲁克、卡尔吉、图格鲁克）', 'probable'),
                         ('eth.punjabi', 1414, 1451, 'Sayyids from Multan', '来自木尔坦之赛义德', 'disputed'), ('eth.pashtun', 1451, 1526, 'Lodi Afghans', '洛迪阿富汗人', 'probable')])
basic(SOO, [('place.thari', None, None, 'Thari (Badin district); also given as Muhammad Tur', '塔里（伯丁县）；亦作穆罕默德·图尔', )],
      [(ISM, None, None, 'Ismaili links with the Fatimids (Qarmatians to Arab travellers)', '与法蒂玛王朝有伊斯玛仪派联系（阿拉伯旅行者称之为卡尔马特派）', 'disputed')],
      [(SND, None, None, 'Sindhi', '信德语', 'disputed')], [('eth.sindhi', None, None, 'a local tribe of Lower Sindh', '下信德之土著部族', 'probable')], gnote=('Hereditary kings (amirs)', '世袭国王（埃米尔）'))
basic(SAM, [('place.samanagar', None, None, 'Samanagar (Thatta)', '萨马纳格尔（塔塔）')], [(SUN, None, None, 'Sunni Jams, followers of the Suhrawardi saints', '逊尼派诸贾姆，追随苏赫拉瓦迪派圣徒', 'probable')],
      [L_PER, (SND, None, None, 'Sindhi', '信德语', 'disputed')], [('eth.sindhi', None, None, 'the Samma tribe', '萨马部族', 'probable')], gnote=('Hereditary Jams', '世袭贾姆'))
basic(LAN, [('place.multan', None, None, 'Multan', '木尔坦')], [R_SUN], [L_PER],
      [('eth.punjabi', None, None, 'the Langah tribe (Baloch, Jat or Rajput in different accounts)', '朗迦部族（诸说为俾路支、贾特或拉其普特）', 'disputed')])
basic(MWT, [('place.kotla_mewat', None, 1412, 'Kotla, Bahadur Nahar\'s fort', '科特拉，巴哈杜尔·纳哈尔之堡'), ('place.alwar', 1412, None, 'Tijara and Alwar', '蒂贾拉与阿尔瓦尔')], [R_SUN],
      [(PER, None, None, 'Persian', '波斯语', 'disputed'), ('lang.mewati', None, None, 'Mewati', '米瓦特语', 'disputed')], [('eth.mewati', None, None, 'Khanzadas, converted Jadon Rajputs of the Meo country', '汗扎达，梅奥地区改宗之贾敦拉其普特', 'probable')],
      gnote=('Hereditary walis', '世袭瓦利'))
basic(JAU, [('place.jaunpur', None, None, 'Jaunpur', '江布尔')], [R_SUN], [L_PER], [('eth.indo_aryan', None, None, 'a house of slave origin (Malik Sarwar and his adopted sons)', '奴隶出身之家族（马利克·萨尔瓦尔及其养子）', 'disputed')])
basic(KAS, [('place.srinagar', None, None, 'Srinagar', '斯利那加')],
      [R_SUN, (SHI, 1561, 1586, 'the Chak sultans were Shia', '查克诸苏丹为什叶派', 'probable')],
      [(SKT, 1339, 1420, 'Sanskrit, with Persian beside it', '梵语，兼用波斯语', 'probable'), (PER, 1420, None, 'Persian made the court language by Zain al-Abidin', '扎因-乌尔-阿比丁定波斯语为宫廷语言', 'probable')],
      [('eth.kashmiri', None, None, 'the Shah Mir house (of Swat or Kashmiri origin) and the Chak nobles', '沙米尔家族（出自斯瓦特或克什米尔）与查克贵族', 'disputed')],
      govs=None if A8 else [(ABS, 1339, 1540, 'Hereditary sultans', '世袭苏丹'), (DUAL, 1540, 1551, 'Mirza Haidar Dughlat as effective ruler beside the sultan', '米尔扎·海达尔·杜格拉特在苏丹之侧为实际统治者'), (ABS, 1551, 1586, 'Hereditary sultans', '世袭苏丹')])
basic(ARG, [('place.bukkur', None, None, 'Bukkur; Thatta under the Tarkhans' if not A4 else 'Bukkur', '巴库尔；塔尔汗时为塔塔' if not A4 else '巴库尔')] + ([('place.samanagar', 1554, 1593, 'Thatta, the Tarkhan capital', '塔塔，塔尔汗之都')] if not A4 else []),
      [R_SUN], [L_PER], [('eth.mongol', None, None, 'Turko-Mongol Arghun clan', '突厥—蒙古阿鲁浑氏', 'probable')], gnote=('Hereditary rulers (shah, mirza)', '世袭统治者（沙、米尔扎）'))
if TAR:
    basic(TAR, [('place.samanagar', None, None, 'Thatta', '塔塔')], [R_SUN], [L_PER], [('eth.mongol', None, None, 'the Tarkhan branch of the Arghun clan', '阿鲁浑氏之塔尔汗支', 'probable')], gnote=('Hereditary mirzas', '世袭米尔扎'))
basic(LOH, [('place.srinagar', None, None, 'Srinagar', '斯利那加')], [(HIN, None, None, 'Shaiva kings', '湿婆派诸王', 'probable')] + ([(SUN, 1320, 1323, 'Rinchan converted to Islam', '仁钦改宗伊斯兰教', 'probable')] if A1 else []),
      [(SKT, None, None, 'Sanskrit court and chronicles', '梵语宫廷与编年', 'probable')], [('eth.kashmiri', None, None, 'the Lohara house, of the Khasa chiefs of Loharkot', '洛哈拉家族，出自罗诃科特之卡沙首领', 'disputed')], gnote=('Hereditary kings', '世袭国王'))
basic(GWA, [('place.gopachala', None, None, 'Gwalior fort', '瓜廖尔堡')], [(HIN, None, None, 'Hindu kings, patrons of Jain monks', '印度教诸王，赞助耆那僧人', 'probable')],
      [(SKT, None, None, 'Sanskrit inscriptions', '梵语铭文', 'probable'), (HND, 1486, None, 'Man Singh\'s songs in Hindi (Braj)', '曼·辛格之印地语（布拉吉语）歌', 'probable')],
      [('eth.indo_aryan', None, None, 'Tomara Rajputs', '托马拉拉其普特', 'probable')], gnote=('Hereditary rajas', '世袭罗阇'))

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
def link_old(eid, pid, role, mark=''):
    e_ = d.event(eid); s, e = int(e_['start']), int(e_['end'] or e_['start'])
    if not _in(pid, s, e):
        return
    d.link_event(eid, pid, role, mark if (mark and _ok_mark(pid, mark, s, e)) else '', source=W)
EVS = []
E = EVS.append
EX = dict(start_precision='exact', end_precision='exact')
# Delhi Sultanate
E(ev('Qutb al-Din Aibak\'s assumption of power at Lahore', '库特布丁·艾伊拜克于拉合尔掌权', 'evt.independence', 1206, 1206, [(DEL, 'party', 'start'), (GHU, 'affected', '')],
     'On the assassination of Muhammad of Ghor, his slave general Qutb al-Din Aibak, governor of the Indian conquests, assumed power at Lahore (25 June 1206); the Ghurid sultan Ghiyath al-Din Mahmud later sent him a letter of manumission.', '古尔之穆罕默德遇刺后，其奴隶将领、印度征服地总督库特布丁·艾伊拜克于拉合尔掌权（1206年6月25日）；古尔苏丹吉亚斯丁·马哈茂德后遣使送其释奴书。', start_month=6, start_day=25, **EX))
E(ev('Battle of Tarain (1216)', '塔拉因之战（1216年）', 'evt.battle', 1216, 1216, [(DEL, 'party', '')],
     'Iltutmish defeated Taj al-Din Yildiz, the Ghurid lord of Ghazni who had occupied Lahore, near Tarain; Yildiz was captured and put to death.', '伊勒图特米什于塔拉因附近败占据拉合尔之加兹尼古尔领主塔吉丁·伊尔迪兹；伊尔迪兹被俘处死。'))
E(ev('Iltutmish\'s conquest of Multan and Uch', '伊勒图特米什征服木尔坦与乌奇', 'evt.invasion', 1228, 1228, [(DEL, 'party', ''), (SOO, 'affected', 'phase')],
     'Iltutmish besieged Uch and took Multan from Nasir al-Din Qabacha, who drowned in the Indus; the lord of Debal in Lower Sindh submitted and was allowed to keep his lands.', '伊勒图特米什围乌奇，自纳西尔丁·卡巴恰手中取木尔坦，卡巴恰溺死于印度河；下信德德巴尔之主归降，获准保有其地。'))
E(ev('Mongol sack of Lahore', '蒙古劫掠拉合尔', 'evt.invasion', 1241, 1241, [(MON, 'party', ''), (DEL, 'affected', '')],
     'A Mongol army under Tair Bahadur took and sacked Lahore, which the Delhi garrison could not hold.', '塔亦儿·拔都所率蒙古军攻陷并劫掠拉合尔，德里守军不能守。', certainty='certain'))
E(ev('Khalji revolution', '卡尔吉革命', 'evt.coup', 1290, 1290, [(DEL, 'party', 'phase')],
     'Jalal al-Din Firuz Khalji, commander of the army, killed the infant Kayumars and his guardians and took the throne, ending the Mamluk (Balbani) line.', '军队统帅贾拉勒丁·菲鲁兹·卡尔吉杀幼主凯尤马尔斯及其监护者而登位，马穆鲁克（巴尔班）一系遂终。', certainty='certain'))
E(ev('Battle of Kili', '基利之战', 'evt.battle', 1299, 1299, [(DEL, 'party', ''), (CHG, 'party', '')],
     'Alauddin Khalji met the Chagatai army of Qutlugh Khwaja at Kili near Delhi; Zafar Khan fell, but the Mongols withdrew.', '阿拉丁·卡尔吉于德里附近之基利迎战忽都鲁·火者所率察合台军；扎法尔汗战死，蒙古军撤退。', certainty='certain'))
E(ev('Siege of Chittorgarh (1303)', '奇托尔加尔之围（1303年）', 'evt.siege', 1303, 1303, [(DEL, 'party', ''), (MEW, 'affected', '')],
     'Alauddin Khalji took Chittor after an eight-month siege; Ratnasimha was defeated and the fort given to Khizr Khan.', '阿拉丁·卡尔吉围奇托尔八月而克之；拉特纳辛哈战败，堡授赫兹尔汗。', certainty='certain'))
E(ev('Malik Kafur\'s southern campaign', '马利克·卡富尔之南征', 'evt.invasion', 1310, 1311, [(DEL, 'party', ''), (HOY, 'affected', ''), (PAN, 'affected', '')],
     'Malik Kafur forced the Hoysala Ballala III to submit at Dvarasamudra and raided the Pandya country as far as Madurai, returning with great booty.', '马利克·卡富尔迫曷萨拉之巴拉拉三世于德瓦拉萨穆德拉归附，袭掠潘地亚国远至马杜赖，满载而归。', certainty='certain'))
E(ev('Accession of Ghiyath al-Din Tughluq', '吉亚斯丁·图格鲁克夺位', 'evt.coup', 1320, 1320, [(DEL, 'party', 'phase')],
     'Ghazi Malik, governor of Dipalpur, defeated and killed the usurper Khusrau Khan and was raised to the throne as Ghiyath al-Din Tughluq (September 1320).', '迪帕尔布尔总督加齐·马利克败杀篡位者库斯劳汗，被拥立为吉亚斯丁·图格鲁克（1320年9月）。', certainty='certain'))
E(ev('Delhi conquest of Warangal', '德里攻取瓦朗加尔', 'evt.siege', 1323, 1323, [(DEL, 'party', ''), (KAK, 'affected', 'end')],
     'Ulugh Khan (Muhammad bin Tughluq) took Warangal at the second attempt; Prataparudra was captured and Telangana annexed.', '乌卢格汗（穆罕默德·本·图格鲁克）再攻而取瓦朗加尔；普拉塔帕鲁德拉被俘，泰伦加纳被兼并。', certainty='certain'))
E(ev('Revolt of Ma\'bar', '马巴尔之叛', 'evt.independence', 1335, 1335, [(MAD, 'party', 'start'), (DEL, 'affected', '')],
     'Jalal al-Din Ahsan Shah, governor of Ma\'bar, declared his independence at Madurai while Muhammad bin Tughluq\'s army was struck by plague on the march south.', '马巴尔总督贾拉勒丁·阿赫桑沙于马杜赖宣布独立，穆罕默德·本·图格鲁克南下之军染疫。', certainty='certain'))
E(ev('Foundation of the Bahmani Sultanate', '巴赫曼尼苏丹国之建立', 'evt.revolt', 1347, 1347, [(BAH, 'party', 'start'), (DEL, 'affected', '')],
     'The amirs of the Deccan revolted against Muhammad bin Tughluq and proclaimed Hasan Gangu as Ala al-Din Bahman Shah at Daulatabad.', '德干诸埃米尔反抗穆罕默德·本·图格鲁克，于道拉塔巴德拥立哈桑·甘古为阿拉丁·巴赫曼沙。', certainty='certain'))
E(ev('Muhammad bin Tughluq\'s campaign in Sindh', '穆罕默德·本·图格鲁克之信德之役', 'evt.war', 1350, 1351, [(DEL, 'party', 'phase'), (SOO, 'affected', 'end'), (SAM, 'party', 'start')],
     'Muhammad bin Tughluq marched into Sindh in pursuit of the rebel Taghi, who had found refuge with the Sammas, and died near Thatta (20 March 1351); the army withdrew under Firuz Shah, and the Sammas held Thatta.', '穆罕默德·本·图格鲁克入信德追剿投奔萨马之叛将塔吉，卒于塔塔附近（1351年3月20日）；军队奉菲鲁兹沙撤回，萨马据塔塔。', certainty='certain'))
E(ev('Firuz Shah\'s Bengal campaigns', '菲鲁兹沙之孟加拉之役', 'evt.invasion', 1353, 1359, [(DEL, 'party', ''), (BEN, 'affected', '')],
     'Firuz Shah twice invaded Bengal and besieged Ekdala (1353–1354, 1358–1359) but withdrew without conquering it, leaving Bengal independent.', '菲鲁兹沙两度入侵孟加拉，围埃克达拉（1353—1354、1358—1359年），未克而退，孟加拉遂独立。', certainty='certain'))
E(ev('Firuz Shah\'s sieges of Thatta', '菲鲁兹沙围塔塔', 'evt.siege', 1365, 1367, [(DEL, 'party', ''), (SAM, 'affected', 'phase')],
     'Firuz Shah besieged Thatta, withdrew to Gujarat after heavy losses, returned with reinforcements and obtained the surrender of Jam Banbhina, who was taken to Delhi while his brother ruled Sindh as a tributary.', '菲鲁兹沙围塔塔，损失惨重退往古吉拉特，增援后复来，迫贾姆·班比纳投降，班比纳被押往德里，其弟以纳贡者身份治信德。', certainty='certain', src='enwiki;chi3_sind'))
E(ev('Tughluq civil war of 1394–1398', '1394—1398年图格鲁克内战', 'evt.civil_war', 1394, 1398, [(DEL, 'party', '')],
     'Two sultans, Nasir al-Din Mahmud Shah at Delhi and Nusrat Shah at Firuzabad, fought for the throne while Gujarat, Malwa and Jaunpur fell away from the sultanate.', '纳西尔丁·马哈茂德沙据德里、努斯拉特沙据菲鲁扎巴德，相争王位，古吉拉特、摩腊婆与江布尔相继脱离苏丹国。', certainty='certain'))
E(ev('Timur\'s sack of Delhi', '帖木儿劫掠德里', 'evt.invasion', 1398, 1398, [(TIM, 'party', ''), (DEL, 'affected', 'phase'), (MWT, 'party', 'start')],
     'Timur defeated Mahmud Shah and Mallu Iqbal outside Delhi (17 December 1398) and sacked the city, massacring much of its population; Bahadur Nahar of Mewat sent him an embassy with gifts and was left in possession of his country.', '帖木儿于德里城外败马哈茂德沙与马卢·伊克巴尔（1398年12月17日），劫掠全城，屠杀大批居民；米瓦特之巴哈杜尔·纳哈尔遣使献礼，得保其地。',
     certainty='certain', start_month=12, start_day=17, src='enwiki;chi3_native', **EX))
E(ev('Khizr Khan\'s capture of Delhi', '赫兹尔汗取德里', 'evt.invasion', 1414, 1414, [(DEL, 'party', 'phase')],
     'Khizr Khan, Timur\'s deputy at Multan, took Delhi from Daulat Khan Lodi (28 May 1414) and ruled as Rayat-i-Ala in the name of the Timurids.', '帖木儿之木尔坦代理人赫兹尔汗自道拉特汗·洛迪手中取德里（1414年5月28日），以帖木儿王朝之名称高旗而治。', certainty='certain', start_month=5, start_day=28, **EX))
E(ev('Lodi–Sharqi wars', '洛迪—沙尔基战争', 'evt.war', 1452, 1479, [(DEL, 'party', ''), (JAU, 'party', ''), (GWA, 'party', '')],
     'Mahmud Shah of Jaunpur besieged Delhi (1452), and for a generation the Lodis and the Sharqis fought over the Doab; the Tomaras of Gwalior supported Jaunpur.', '江布尔之马哈茂德沙围德里（1452年），洛迪与沙尔基争夺河间地凡一代；瓜廖尔之托马拉支持江布尔。', certainty='certain'))
E(ev('Bahlul Lodi\'s conquest of Jaunpur', '巴赫鲁尔·洛迪征服江布尔', 'evt.invasion', 1479, 1479, [(DEL, 'party', ''), (JAU, 'affected', 'phase' if A3 else 'end')],
     'After defeating Husain Shah on the Rahab, Bahlul Lodi took Jaunpur and appointed Mubarak Khan there; Husain Shah withdrew to Bihar.', '巴赫鲁尔·洛迪于拉哈布河败侯赛因沙后取江布尔，任穆巴拉克汗镇之；侯赛因沙退往比哈尔。', certainty='certain', src='enwiki;saeed_jaunpur'))
E(ev('Sikandar Lodi\'s conquest of Bihar', '西坎达尔·洛迪征服比哈尔', 'evt.battle', 1494, 1494, [(DEL, 'party', ''), (JAU, 'affected', 'end')],
     'Sikandar Lodi defeated Husain Shah Sharqi near Benares and took south Bihar; Husain Shah fled to the sultan of Bengal, who gave him Kahalgaon.', '西坎达尔·洛迪于贝拿勒斯附近败侯赛因沙·沙尔基，取南比哈尔；侯赛因沙投孟加拉苏丹，受卡哈尔冈之地。', src='enwiki;saeed_jaunpur'))
E(ev('Sikandar Lodi\'s Gwalior campaigns', '西坎达尔·洛迪征瓜廖尔', 'evt.siege', 1505, 1506, [(DEL, 'party', ''), (GWA, 'affected', '')],
     'Sikandar Lodi ravaged the country round Gwalior from September 1505 to May 1506 but could not take the fort, and Man Singh ambushed his army at Jatwar on its return.', '西坎达尔·洛迪自1505年9月至1506年5月蹂躏瓜廖尔四周而不能克其堡，曼·辛格于其回师时在贾特瓦尔设伏。', src='enwiki;chi3_native'))
E(ev('Battle of Khatoli', '卡托利之战', 'evt.battle', 1517, 1518, [(MEW, 'party', ''), (DEL, 'affected', '')],
     'Rana Sanga of Mewar defeated the army of Ibrahim Lodi at Khatoli near Kota.', '梅瓦尔之拉纳·桑伽于科塔附近之卡托利败易卜拉欣·洛迪之军。'))
E(ev('Ibrahim Lodi\'s capture of Gwalior', '易卜拉欣·洛迪取瓜廖尔', 'evt.siege', 1518, 1518, [(DEL, 'party', ''), (GWA, 'affected', 'end')],
     'An army of Ibrahim Lodi under Azam Humayun Sarwani besieged Gwalior, where the rebel Jalal Khan had taken refuge; Vikramaditya surrendered the fort and received Shamsabad as a fief.', '易卜拉欣·洛迪遣阿扎姆·胡马雍·萨尔瓦尼围叛王贾拉勒汗避难之瓜廖尔；超日王献堡，受沙姆萨巴德为封地。', certainty='disputed', src='enwiki;chi3_native'))
E(ev('First Battle of Panipat', '第一次帕尼帕特之战', 'evt.battle', 1526, 1526, [(MUG, 'party', ''), (DEL, 'affected', 'end')],
     'Babur defeated and killed Ibrahim Lodi at Panipat (21 April 1526) with field guns and mounted archers, and took Delhi and Agra.', '巴布尔以野战炮与骑射手于帕尼帕特败杀易卜拉欣·洛迪（1526年4月21日），取德里与阿格拉。', certainty='certain', start_month=4, start_day=21, **EX))
for eid_ in ('E01862', 'E01863', 'E01866', 'E01896'):
    link_old(eid_, DEL, 'party')
# Soomras and Sammas
E(ev('Rise of the Soomras in Lower Sindh', '苏姆拉兴起于下信德', 'evt.independence', SO_S, SO_S, [(SOO, 'party', 'start')],
     ('The Sumras, a native tribe of Lower Sind, established themselves there in the reign of the Ghaznavid Farrukhzad, ending the nominal Ghaznavid province of 1010–1053 (CHI III).' if A6 else
      'After Mahmud of Ghazni\'s campaign through Sindh (1025–1026) ended the Habbarid emirate, the Soomras established themselves in Lower Sindh (enwiki).'),
     ('信德土著部族苏姆拉于伽色尼之法鲁赫扎德在位时自立于下信德，结束1010—1053年之伽色尼名义行省（《剑桥印度史》第3卷）。' if A6 else
      '伽色尼之马哈茂德经略信德（1025—1026年）终结哈巴里埃米尔国后，苏姆拉自立于下信德（英文维基）。'), src='enwiki;chi3_sind' if A6 else W, certainty='disputed'))
E(ev('Ghurid conquest of Debal', '古尔攻取德巴尔', 'evt.invasion', 1182, 1182, [(GHU, 'party', ''), (SOO, 'affected', 'phase')],
     'Muhammad of Ghor marched to Debal and subdued the coastal country of Sindh.', '古尔之穆罕默德进军德巴尔，平定信德沿海之地。', certainty='disputed'))
E(ev('Samma rising of 1333', '1333年萨马起事', 'evt.revolt', 1333, 1336, [(SOO, 'affected', '')],
     'Ibn Battuta found the Sammas in rebellion under Jam Unar in 1333; they took Thatta from the Soomras about 1336 (CHI III), while the last Soomra sought the protection of Muhammad bin Tughluq.', '伊本·白图泰1333年见萨马在贾姆·乌纳尔率领下叛乱；约1336年萨马自苏姆拉手中取塔塔（《剑桥印度史》第3卷），末代苏姆拉求庇于穆罕默德·本·图格鲁克。', src='enwiki;chi3_sind', certainty='disputed'))
E(ev('Battle of Jalwakhir', '贾尔瓦基尔之战', 'evt.battle', 1485, 1490, [(SAM, 'party', '')],
     'Darya Khan, the Samma general, defeated the Arghuns of Kandahar at Jalwakhir near the Bolan Pass and recovered Sibi.', '萨马将领达里亚汗于波伦山口附近之贾尔瓦基尔败坎大哈之阿鲁浑，收复锡比。', certainty='disputed'))
E(ev('Shah Beg Arghun\'s conquest of Sindh', '沙·贝格·阿鲁浑征服信德', 'evt.invasion', 1520, 1524, [(ARG, 'party', 'start'), (SAM, 'affected', 'end')],
     'Shah Beg Arghun defeated the army of Jam Firuz and sacked Thatta (1520); after a short partition Jam Firuz broke the agreement, was defeated again and fled to Gujarat.', '沙·贝格·阿鲁浑败贾姆·菲鲁兹之军，劫掠塔塔（1520年）；短暂分治后贾姆·菲鲁兹背约，再败，逃往古吉拉特。', src='enwiki;chi3_sind'))
# Multan
E(ev('Independence of Multan', '木尔坦之独立', 'evt.independence', 1438, 1438, [(LAN, 'party', 'start')],
     'The people of Multan, free of Delhi since Timur\'s invasion, chose Shaikh Yusuf Qureshi, a descendant of Bahauddin Zakariya, as their ruler.', '自帖木儿入侵即脱离德里之木尔坦民众推举巴哈丁·扎卡里亚之后裔谢赫·优素福·古莱氏为统治者。', src='enwiki;chi3_sind'))
E(ev('Sahra Langah\'s seizure of Multan', '萨赫拉·朗迦夺木尔坦', 'evt.coup', 1440, 1440, [(LAN, 'party', 'phase' if A7 else 'start')],
     'Sahra, chief of the Langah and father-in-law of Shaikh Yusuf, entered Multan by night with his tribesmen, sent Shaikh Yusuf to Delhi and proclaimed himself Sultan Qutb al-Din.', '朗迦首领、谢赫·优素福之岳父萨赫拉率族人夜入木尔坦，遣谢赫·优素福往德里，自立为苏丹古特卜丁。', src='enwiki;chi3_sind'))
E(ev('Husain Langah\'s wars with Delhi', '侯赛因·朗迦与德里之战', 'evt.war', 1470, 1488, [(LAN, 'party', ''), (DEL, 'party', '')],
     'Husain I repulsed the Delhi armies sent under Tatar Khan and Barbak Shah to restore Shaikh Yusuf, and later made peace with the Lodis.', '侯赛因一世击退德里遣鞑靼汗与巴尔巴克沙所率欲复立谢赫·优素福之军，后与洛迪议和。', certainty='disputed'))
E(ev('Arghun siege of Multan', '阿鲁浑围木尔坦', 'evt.siege', 1527, 1528, [(ARG, 'party', ''), (LAN, 'affected', 'end')],
     'Shah Husain Arghun besieged Multan for more than a year, probably at Babur\'s instigation; Mahmud Langah was poisoned and the city fell (1528), its people killed or carried off.', '沙·侯赛因·阿鲁浑或受巴布尔唆使围木尔坦逾一年；马哈茂德·朗迦被毒杀，城陷（1528年），居民或被杀或被掳。', certainty='certain', src='enwiki;chi3_sind'))
# Mewat
E(ev('Sayyid expeditions against Mewat', '赛义德征米瓦特', 'evt.war', 1421, 1432, [(DEL, 'party', ''), (MWT, 'affected', '')],
     'The Sayyid sultans Khizr Khan and Mubarak Shah led repeated expeditions into Mewat to collect tribute; Jalal Khan and Abdul Qadir revolted (1425) and Qaddu was killed.', '赛义德诸苏丹赫兹尔汗与穆巴拉克沙屡征米瓦特以索贡；贾拉尔汗与阿卜杜勒·卡迪尔叛乱（1425年），卡杜被杀。', certainty='disputed'))
E(ev('Ahmad Khan\'s submission to Bahlul Lodi', '艾哈迈德汗归附巴赫鲁尔·洛迪', 'evt.treaty', 1451, 1452, [(MWT, 'party', 'phase'), (DEL, 'party', '')],
     'Ahmad Khan of Mewat submitted to the new sultan Bahlul Lodi and gave up seven parganas, keeping the rest of Mewat under his own rule.', '米瓦特之艾哈迈德汗归附新苏丹巴赫鲁尔·洛迪，割让七个帕尔加纳，其余米瓦特仍自治之。', certainty='disputed'))
E(ev('Battle of Khanwa', '坎瓦之战', 'evt.battle', 1527, 1527, [(MUG, 'party', ''), (MEW, 'party', ''), (MWT, 'party', 'end')],
     'Babur defeated Rana Sanga\'s confederacy at Khanwa (16 March 1527); Hasan Khan Mewati, who had joined the Rana, was killed, and Mewat passed to the Mughals.', '巴布尔于坎瓦败拉纳·桑伽之联军（1527年3月16日）；加入拉纳之哈桑汗·梅瓦提战死，米瓦特归莫卧儿。', certainty='certain', start_month=3, start_day=16, **EX))
# Jaunpur
E(ev('Independence of Jaunpur', '江布尔之独立', 'evt.independence', 1394, 1399, [(JAU, 'party', 'start'), (DEL, 'affected', '')],
     'Malik Sarwar, made governor of Jaunpur with the title Malik al-Sharq (1394), acted as an independent ruler; his adopted son Mubarak Shah took the royal title and struck coins (1399).', '受封江布尔总督、号东方之主之马利克·萨尔瓦尔（1394年）自主为政；其养子穆巴拉克沙称王号并铸钱（1399年）。', src='enwiki;saeed_jaunpur'))
E(ev('Ibrahim Shah\'s invasion of Bengal', '伊卜拉欣沙入侵孟加拉', 'evt.invasion', 1414, 1415, [(JAU, 'party', ''), (BEN, 'affected', '')],
     'At the call of the saint Nur Qutb Alam, Ibrahim Shah Sharqi marched against Raja Ganesha of Bengal, who made his son Jadu a Muslim and ruler to avert the invasion.', '应圣徒努尔·库特卜·阿拉姆之召，伊卜拉欣沙·沙尔基进攻孟加拉之罗阇伽内沙，后者令其子贾杜改宗为君以免兵祸。', certainty='disputed'))
# Kashmir
E(ev('Shah Mir\'s seizure of the throne', '沙米尔夺位', 'evt.coup', 1339, 1339, [(KAS, 'party', 'start'), (LOH, 'affected', 'end')],
     'Shah Mir, a minister passed over by Queen Kota Rani, killed her chief minister Bhatta Bhikshana, forced her to marry him, then imprisoned her and took the throne as Shams al-Din (4 July 1339).', '为科塔·拉尼女王所冷落之大臣沙米尔杀其首辅跋吒·比克沙那，迫其成婚，继而囚之，以沙姆斯丁之号登位（1339年7月4日）。', certainty='certain', start_month=7, start_day=4, **EX))
E(ev('Shihab al-Din\'s conquests', '希哈卜丁之征服', 'evt.war', 1360, 1370, [(KAS, 'party', '')],
     'Shihab al-Din and his commander Malik Candra subdued Pakhli, Swat, Jammu, Kishtwar and Chamba and defeated the Baltis and Ladakhis.', '希哈卜丁及其统帅马利克·旃陀罗平帕赫利、斯瓦特、查谟、基什特瓦尔与昌巴，败巴尔蒂人与拉达克人。', certainty='disputed'))
E(ev('Succession war of Ali Shah and Zain al-Abidin', '阿里沙与扎因-乌尔-阿比丁之继承战争', 'evt.civil_war', 1419, 1420, [(KAS, 'party', '')],
     'Ali Shah, returning with the help of the Raja of Jammu, regained the throne from his brother Zain al-Abidin, who recovered it with the help of Jasrat Khokhar (July 1420).', '阿里沙借查谟罗阇之助归来，自其弟扎因-乌尔-阿比丁手中复得王位，后者借贾斯拉特·霍卡尔之助收复（1420年7月）。'))
link_old('E00658', KAS, 'affected')
E(ev('Mirza Haidar Dughlat\'s conquest of Kashmir', '米尔扎·海达尔·杜格拉特征服克什米尔', 'evt.invasion', 1540, 1540, [(KAS, 'affected', 'end' if A8 else 'phase'), (MUG, 'party', '')],
     'Mirza Haidar Dughlat, with troops from Kamran and Humayun and invited by Kashmiri nobles, entered Srinagar unopposed (22 November 1540) and set up Nazuk Shah as sultan, ruling Kashmir as Humayun\'s vassal.', '米尔扎·海达尔·杜格拉特率卡姆兰与胡马雍之兵，应克什米尔贵族之邀，兵不血刃入斯利那加（1540年11月22日），立纳祖克沙为苏丹，以胡马雍藩臣身份治克什米尔。',
     certainty='certain', start_month=11, start_day=22, src='enwiki;chi3_kashmir', **EX))
E(ev('Kashmiri revolt against Mirza Haidar', '克什米尔人反抗米尔扎·海达尔', 'evt.revolt', 1551, 1551, [(KAS, 'party', 'start' if A8 else 'phase')],
     'The Kashmiri officers rose against Mirza Haidar, who was killed in a night attack, and the Shah Mir sultans returned under the protection of the nobles.', '克什米尔军官起事反抗米尔扎·海达尔，后者于夜袭中被杀，沙米尔诸苏丹在贵族庇护下复位。', certainty='certain', src='enwiki;chi3_kashmir'))
E(ev('Chak seizure of the throne', '查克夺位', 'evt.coup', 1561, 1561, [(KAS, 'party', 'phase')],
     'Ghazi Khan Chak deposed Habib Shah, the last of the Shah Mir sultans, and took the throne as Ghazi Shah.', '加齐汗·查克废沙米尔末代苏丹哈比卜沙，以加齐沙之号登位。', certainty='certain', src='enwiki;chi3_kashmir'))
E(ev('Mughal conquest of Kashmir', '莫卧儿征服克什米尔', 'evt.invasion', 1586, 1589, [(MUG, 'party', ''), (KAS, 'affected', 'end')],
     'Akbar\'s army under Raja Bhagwan Das and Qasim Khan entered Kashmir; Yusuf Shah surrendered (February 1586), and his son Yaqub Shah resisted until his submission on 8 August 1589.', '阿克巴之军由罗阇巴格万·达斯与卡西姆汗率领入克什米尔；优素福沙投降（1586年2月），其子叶尔孤白沙抵抗至1589年8月8日归降。', certainty='certain', src='enwiki;chi3_kashmir'))
# Lohara
E(ev('Mahmud of Ghazni\'s siege of Lohkot', '伽色尼之马哈茂德围罗诃科特', 'evt.siege', 1015, 1015, [(GHA, 'party', ''), (LOH, 'party', '')],
     'Mahmud of Ghazni besieged the fortress of Lohkot (Loharkot), the stronghold of the Lohara house, but withdrew after heavy losses; a second attempt (1021) also failed.', '伽色尼之马哈茂德围洛哈拉家族之要塞罗诃科特，损失惨重而退；第二次（1021年）亦未果。', certainty='certain'))
E(ev('Revolt of Uccala', '乌恰拉之叛', 'evt.revolt', 1100, 1101, [(LOH, 'party', 'phase')],
     'Uccala and Sussala, of a side branch of the Lohara house, rose with the damaras against Harsha, who was deserted and killed (31 August 1101).', '洛哈拉家族旁支之乌恰拉与苏萨拉联合达马拉起兵反曷利沙，曷利沙众叛亲离而被杀（1101年8月31日）。', certainty='certain'))
E(ev('Election of Vuppadeva', '武帕提婆被推举', 'evt.succession', 1172, 1172, [(LOH, 'party', 'phase')],
     'After Vantideva, the last king of the Lohara line, Vuppadeva was raised to the throne, apparently by election, and founded a new line.', '洛哈拉一系末王万提提婆之后，武帕提婆似经推举而登位，开创新一系。', certainty='disputed'))
E(ev('Zulju\'s invasion of Kashmir', '左勒朱入侵克什米尔', 'evt.invasion', 1320, 1320, [(LOH, 'affected', 'phase' if A1 else 'end')],
     'A Mongol commander, Zulju, entered Kashmir with an army of Qara\'unas, laid it waste and left with the loot; King Suhadeva fled to Kishtwar, and the commander Ramacandra and the Ladakhi noble Rinchan contended for power.', '蒙古统帅左勒朱率哈剌兀纳斯军入克什米尔，蹂躏之后携掠而去；苏哈提婆王逃往基什特瓦尔，统帅罗摩旃陀罗与拉达克贵族仁钦争权。', certainty='certain', src='enwiki;chi3_kashmir'))
E(ev('Restoration of Udayanadeva', '乌达亚纳提婆复位', 'evt.restoration', 1323, 1323, [(LOH, 'party', 'phase' if A1 else 'start')],
     'After Rinchan\'s death, Kota Rani and the nobles, Shah Mir among them, recalled Suhadeva\'s brother Udayanadeva from Swat as king.', '仁钦死后，科塔·拉尼与沙米尔等贵族自斯瓦特召回苏哈提婆之弟乌达亚纳提婆为王。', certainty='certain', src='enwiki;chi3_kashmir'))
# Arghuns and Tarkhans
E(ev('Humayun in Sindh', '胡马雍在信德', 'evt.war', 1541, 1543, [(ARG, 'party', ''), (MUG, 'party', '')],
     'Humayun, driven out by Sher Shah, sought help from Shah Husain Arghun, then tried to take Sindh; Shah Husain held him to a stalemate and Humayun left for Kandahar (1543).', '为舍尔沙所逐之胡马雍求助于沙·侯赛因·阿鲁浑，继而欲取信德；沙·侯赛因与之相持，胡马雍终往坎大哈（1543年）。', src='enwiki;chi3_sind'))
E(ev('Tarkhan civil war', '塔尔汗内战', 'evt.civil_war', 1554, 1556, [(ARG, 'affected', 'phase' if not A4 else 'end'), (ADDS.get('TAR'), 'party', 'start')],
     'The nobles of Sindh elected Mirza Isa Tarkhan as Shah Husain sank into illness; Shah Husain and Sultan Mahmud of Bukkur fought him, then ceded much of Sindh, and Isa held the rest from Shah Husain\'s death (1556).', '沙·侯赛因病重，信德贵族推举米尔扎·伊萨·塔尔汗；沙·侯赛因与巴库尔之苏丹马哈茂德与之交战，后割让信德大部，伊萨于沙·侯赛因卒（1556年）后据其余。', src='enwiki;chi3_sind'))
E(ev('Portuguese sack of Thatta', '葡萄牙劫掠塔塔', 'evt.invasion', 1555, 1555, [(ADDS.get('TAR') or ARG, 'affected', '')],
     'A Portuguese force from Bassein under Pedro Barreto Rolim, called in by Isa Tarkhan and then refused payment, sacked Thatta and killed several thousand people.', '应伊萨·塔尔汗之召而后遭拒付之巴赛因葡萄牙军由佩德罗·巴雷托·罗林率领，劫掠塔塔，杀数千人。'))
E(ev('Mughal conquest of lower Sindh', '莫卧儿征服下信德', 'evt.invasion', 1591, 1593, [(MUG, 'party', ''), (ADDS.get('TAR') or ARG, 'affected', 'end')],
     'Akbar sent Abd al-Rahim Khan-i-Khanan against Jani Beg Tarkhan, who was defeated in two engagements and surrendered Thatta and Sehwan; he was taken to Akbar and later restored to Sindh as governor.', '阿克巴遣阿卜杜勒·拉希姆汗汗攻贾尼·贝格·塔尔汗，后者两战皆败，献塔塔与塞赫万；被押见阿克巴，后复以总督身份治信德。', certainty='certain', src='enwiki;chi3_sind'))
# Tomaras of Gwalior
E(ev('Virasimha\'s seizure of Gwalior', '维罗僧诃夺取瓜廖尔', 'evt.siege', 1394, 1394, [(GWA, 'party', 'start'), (DEL, 'affected', '')],
     'Virasimha, granted the fort by the sultan but refused it by the governor, seized it by a stratagem at a feast; the Gangola-tal inscription (June 1394) records his victory over the Muslims, and Mahmud Shah\'s expedition against him turned back.', '受苏丹赐堡而为总督所拒之维罗僧诃于宴间以计夺堡；甘戈拉池铭文（1394年6月）记其胜穆斯林，马哈茂德沙之讨伐中途折返。', certainty='disputed', src='enwiki;chi3_native'))
E(ev('Mallu Iqbal\'s sieges of Gwalior', '马卢·伊克巴尔围瓜廖尔', 'evt.siege', 1402, 1403, [(DEL, 'party', ''), (GWA, 'affected', '')],
     'Mallu Iqbal Khan besieged Gwalior in 1402 and 1403 to restore Delhi\'s authority, ravaging the country, but the Tomaras held the fort.', '马卢·伊克巴尔汗为恢复德里之权威于1402与1403年围瓜廖尔，蹂躏四乡，托马拉坚守其堡。', src='enwiki;chi3_native'))
E(ev('Hushang Shah\'s siege of Gwalior', '胡尚沙围瓜廖尔', 'evt.siege', 1423, 1423, [(MAL, 'party', ''), (GWA, 'affected', ''), (DEL, 'party', '')],
     'Hushang Shah of Malwa besieged Gwalior and lifted the siege when the Sayyid sultan Mubarak Shah marched to its relief.', '摩腊婆之胡尚沙围瓜廖尔，赛义德苏丹穆巴拉克沙赴援，遂解围。', src='enwiki;chi3_native'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Gakhar chiefs of the Salt Range (Pothohar)', '盐岭加卡尔首领（波托哈尔）', 1000, 1765, 'i5_v3', MUG,
   'The Gakhar chiefs of the Pothohar plateau fought the neighbouring Janjua, Khokhar and Bhatti clans for the Salt Range; they appear as allies or tributaries of the Delhi sultans, and from 1525, when Hati Khan submitted to Babur and was given the title of Sultan, as Mughal vassals (Sarang Khan, Adam Khan, Kamal Khan), whose succession the emperors decided (I5 V1/V3, R2 a). No independent state with a defined territory is attested before 1525 (S151 C120 test, recorded in S161)',
   '波托哈尔高原之加卡尔首领与邻近之詹朱阿、霍卡尔、巴蒂诸氏族争夺盐岭；其先为德里诸苏丹之盟友或纳贡者，1525年哈蒂汗降巴布尔受苏丹之号后为莫卧儿藩属（萨朗汗、阿丹汗、卡迈勒汗），继承由皇帝决定（I5 V1/V3，R2 a）。1525年以前未见有明确疆域之独立国家（S151 C120检验，S161记录）')
XC('Sultanate of Swat (Dardic, Manglawar)', '斯瓦特苏丹国（达尔德，曼格拉瓦尔）', 1190, 1519, 'i4', KAS,
   'A Dardic kingdom centred on Manglawar in Swat, conquered by the Yusufzai under Malik Ahmad Khan (1510–1518); enwiki names only its last ruler, Sultan Awes Jahangiri, and no dated succession of rulers or contemporary record of the state was found (I4) (S151 C119 test, recorded in S161)',
   '以斯瓦特之曼格拉瓦尔为中心之达尔德王国，为马利克·艾哈迈德汗所率优素福扎伊人征服（1510—1518年）；英文维基仅载末王苏丹阿韦斯·贾汉吉里，未见可断代之王统或同时代记载（I4）（S151 C119检验，S161记录）')

# ------------------------------------------------------------------ 9. flags (§7c, strict)
d.add_flag(DEL, start=1320, end=1414, commons_file='Delhi Sultanate Flag.svg', evidence='depicted', certainty='disputed', source=W,
           name_en='Flag of the Delhi Sultanate (Catalan Atlas)', name_zh='德里苏丹国旗（加泰罗尼亚地图集）',
           note_en='A grey (originally silver) flag with a black vertical stripe, shown over Delhi in the Catalan Atlas (c. 1375) and identified by Kadoi (2010) as the flag of the Delhi Sultanate (as quoted in enwiki); dated to the Tughlaq dynasty, under which the atlas was made. The black Abbasid and red Ghurid banners carried with the army are military colours and not recorded.',
           note_zh='灰色（原为银色）旗，中有一道黑色竖条，见于加泰罗尼亚地图集（约1375年）德里上方，门井由佳（2010年）考为德里苏丹国之旗（据英文维基所引）；系于地图集绘制时之图格鲁克王朝。随军之阿拔斯黑旗与古尔红旗属军旗，不录。')

# ------------------------------------------------------------------ 10. administrations (W10)
if A8:
    d.add_administration(name_en='Kashmir under Mirza Haidar Dughlat', name_zh='米尔扎·海达尔·杜格拉特治下之克什米尔', type='military_occupation', start=1540, end=1551,
                         admin_polity_ids=MUG, native_polity_id=KAS, present_day_codes='IND;PAK', certainty='disputed', source='enwiki;chi3_kashmir',
                         note_en='Mirza Haidar Dughlat took Srinagar (22 November 1540) after promising Humayun to govern Kashmir as his vassal, read the khutba and struck coins in Humayun\'s name and kept the Shah Mir Nazuk Shah as a figurehead, until the Kashmiri revolt in which he was killed (1551). Humayun was then in exile, so the administration counts to the Mughal Empire only in name (S161 D8 a).',
                         note_zh='米尔扎·海达尔·杜格拉特许胡马雍以藩臣身份治理克什米尔后取斯利那加（1540年11月22日），以胡马雍之名诵呼图白、铸钱，以沙米尔家之纳祖克沙为傀儡，至克什米尔人起事而其被杀（1551年）止。胡马雍时在流亡，故此管辖仅名义上属莫卧儿帝国（S161 D8 a）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(DEL, '(Delhi Sultanate)', 'composite', 'Q229411', 'Snapshots 1210–1528 (89–2,450 thousand km²; the composite of the five dynasty entities); this polity is 1206–1526 (date_check)', '快照1210—1528年（8.9万至245万平方公里；五个王朝实体之复合）；本政权为1206—1526年（date_check）')
for nm, qid, yrs in [('Mamluk Dynasty', 'Q847420', '1210–1293'), ('Khalji Dynasty', 'Q919071', '1294–1325'), ('Tughlaq Dynasty', 'Q1124402', '1326–1414'), ('Sayyid Dynasty', 'Q1331421', '1415–1452'), ('Lodi Dynasty', 'Q11709', '1453–1528')]:
    CW(DEL, nm, 'part', qid, f'Snapshots {yrs}: a dynasty phase of this polity (date_check)', f'快照{yrs}年：本政权之一个王朝阶段（date_check）')
CW(SAM, 'Sind-Samma Dynasty', 'same', 'Q27260', 'Snapshots 1344–1525 (123 thousand km²); this polity is 1351–1524 (date_check)', '快照1344—1525年（12.3万平方公里）；本政权为1351—1524年（date_check）')
CW(JAU, 'Jaunpur Sultanate', 'same', 'Q167134', f'Snapshots 1395–1481 (159 thousand km²); this polity is {JA_S}–{JA_E} (date_check)', f'快照1395—1481年（15.9万平方公里）；本政权为{JA_S}—{JA_E}年（date_check）')
CW(KAS, 'Kashmiri Sultanate', 'same', 'Q123027565', 'Snapshots 1344–1587 (152–202 thousand km²); this polity is 1339–1586' + (' with a gap 1540–1551' if A8 else '') + ' (date_check)', '快照1344—1587年（15.2万至20.2万平方公里）；本政权为1339—1586年' + ('，1540—1551年为中断' if A8 else '') + '（date_check）')
CW(LOH, 'Lohara Dynasty', 'same', 'Q1315339', 'Snapshots 1003–1259 (175–227 thousand km²); this polity is 1003–1339 (date_check)', '快照1003—1259年（17.5万至22.7万平方公里）；本政权为1003—1339年（date_check）')
CW(LOH, 'Kashmir', 'part', 'Q43100', 'The 1294–1343 snapshots (202 thousand km²) cover the last years of this polity (date_check)', '1294—1343年之快照（20.2万平方公里）覆盖本政权末年（date_check）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #8 Mughal Empire
RSRC = {DEL: 'enwiki;chi3_native', SOO: 'enwiki;chi3_sind', SAM: 'enwiki;chi3_sind', LAN: 'enwiki;chi3_sind', MWT: 'enwiki;asi20_cunningham', JAU: 'enwiki;saeed_jaunpur',
        KAS: 'enwiki;chi3_kashmir', ARG: 'enwiki;chi3_sind', LOH: 'enwiki', GWA: 'enwiki;chi3_native'}
if TAR:
    RSRC[TAR] = 'enwiki;chi3_sind'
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
print('S161 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
