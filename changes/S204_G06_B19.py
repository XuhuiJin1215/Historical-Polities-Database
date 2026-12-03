"""S204 — S3-G06-B19: the western Anatolian beyliks, c. 1256–1475. Karaman, Menteşe, Eshref, Candar, Karasi, Germiyan, Hamid, Aydın
and Teke re-phased; the beyliks of Saruhan (S184 C189), Pervâne (C186), Sahib Ata (C185), Lâdik (C183) and Çoban (C179) added; the Ahis of
Ankara (C187) and the beys of Alanya (C188) tested and recorded; Tanrıbermiş recorded `defer`; Bafra moved to B20 with the Canik beyliks.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S204-G06-B19.md. Template: changes/S203_G06_B18.py.
West Asia Rules R1–R8 (standards v1.51). Vassals keeping their own succession and wars: S30 / v1.21 (the Rus model); a foreign power's choice of a
prince of the house is investiture (S128, S176 R5); a restoration after more than 25 years is a new polity unless self-government continued.
The Sultanate of Rum ends in 1277 in the data (S199), so the beyliks' overlord from 1277 to 1335 is the Ilkhanate (P00598).
Batch size: 28 legacy phases and 73 legacy ruler rows; with the adds 44 phases and about 105 ruler rows (W1 guide about 45 and 200).

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Karaman (P00591): 'a' c. 1256–1475 (Karaman Bey to Pir Ahmed's fall; Bosworth), gap 1398–1402, nominal end 1483 (Kasım as an
     Ottoman vassal) | 'b' the legacy 1250–1487 (Nure Sofi to Mahmud).
  D2 Candar 1392–1402 (P00614): 'a' one span: Isfendiyar kept Sinop with his own fleet as an Ottoman tributary after Bayezid I took
     Kastamonu (a phase) | 'b' a gap 1393–1402 (Bosworth's "Ottoman annexation").
  D3 Beylik of Çoban (C179): 'a' c. 1280–1309, from Yülük Arslan, the first lord known to act on his own (Çoban and Alp Yürek as Seljuk
     march governors, nominal start c. 1211) | 'b' c. 1211–1309.
  D4 Beylik of Lâdik (C183): 'a' c. 1305–c. 1368, the line of Inanj Bey; Muhammad Beg and Ali Beg (1261–1278) recorded `defer` (the gap
     before Inanj is over 25 years) | 'b' one polity 1261–1368 with a gap 1278–1305.
  D5 Ahis of Ankara (C187): 'a' recorded `i1` (the brotherhood governed the town under the Ilkhanid governors and the Eretnids, with no ruler,
     army or wars of its own recorded) | 'b' added c. 1290–1354 as a town republic (Cliopatria "Ahi Republic").
  D6 Beys of Alanya (C188): 'a' recorded `i5_v1` (governors for the Karamanids; the Mamluks bought the town in 1427) | 'b' added 1293–1471.

Run from the repo root:  python changes/S204_G06_B19.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S204')
KAR, MEN, ESH, CAN, KRS, GER, HAM, AYD, TEK = ('P00591', 'P00599', 'P00607', 'P00614', 'P00617', 'P00622', 'P00624', 'P00625', 'P00632')
LEGA = [KAR, MEN, ESH, CAN, KRS, GER, HAM, AYD, TEK]
DATE = '2026-11-18'
W = 'enwiki'
WA = 'reg.west_asia'
OTT, ILK, MAM, CYP, ERE = 'P00621', 'P00598', 'P00590', 'P00548', 'P00637'
TAG = ('S3-G06-B19 (S204): ', 'S3-G06-B19（S204）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

EREN = 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/'
NKRS, NSAR, NAYD, NMEN, NINJ, NGER, NSAH, NHAM, NALA, NESH, NCAN, NPER, NCHO, NKAR = (
    'bosworth_nid_karasi', 'bosworth_nid_saruhan', 'bosworth_nid_aydin', 'bosworth_nid_menteshe', 'bosworth_nid_inanj', 'bosworth_nid_germiyan',
    'bosworth_nid_sahib_ata', 'bosworth_nid_hamid_teke', 'bosworth_nid_alanya', 'bosworth_nid_eshref', 'bosworth_nid_jandar', 'bosworth_nid_parwana',
    'bosworth_nid_choban', 'bosworth_nid_karaman')
BW = 'C. E. Bosworth, The New Islamic Dynasties (1996), '
for args in [
        (NKRS, BW + 'no. 111 "The Qarasï (Karasï) Oghullarï" (read from an online copy)', EREN + '112.php', DATE,
         'Page text read: c. 696–c. 761/c. 1297–c. 1360; Qarasi Beg b. Qalem Beg; Ajlan b. Qarasi d. c. 735/c. 1335; c. 730/c. 1330 Demir Khan in '
         'Balıkesir and Yakhshi Khan in Bergama; c. 747/c. 1346 Ottoman annexation; Sulayman b. Demir Khan in Troy and Çanakkale in 758/1357; the '
         'Danishmendid descent almost certainly legendary.'),
        (NSAR, BW + 'no. 112 "The Ṣarukhān Oghullarï" (read from an online copy)', EREN + '113.php', DATE,
         'Page text read: c. 713–813/c. 1313–1410; Sarukhan Beg (Manisa c. 1313, d. after 1348), Ilyas c. 1348, Ishaq by 1357 (d. c. 1388), Khidr '
         'Shah c. 1388–1390, Ottoman annexation 792/1390, Orkhan 805/1402, Khidr Shah again after 1404–1410, definitive annexation 813/1410.'),
        (NAYD, BW + 'no. 113 "The Aydïn Oghullarï" (read from an online copy)', EREN + '114.php', DATE,
         'Page text read: 708–829/1308–1426; Muhammad Beg 1308, Umur I 1334, Khidr 1348, Isa c. 1360–1390, Ottoman annexation 792/1390, Umur II '
         '805/1403, Junayd 808–29/1405–26; Muhammad had been a Germiyanid commander; Umur took Smyrna; restored by Timur.'),
        (NMEN, BW + 'no. 114 "The Menteshe Oghullarï" (read from an online copy)', EREN + '115.php', DATE,
         'Page text read: late 13th century to 847/1424; Menteshe Beg c. 1280, Mas\'ud by 1296 (Qaraman b. Menteshe at Finike), Orkhan c. 1319, '
         'Ibrahim c. 1344, division among his sons c. 1360 (Musa d. by 1375, Muhammad, Ahmad d. 1391), Ottoman annexation 793/1391, Ilyas 805/1402, '
         '824–7/1421–4 his sons, definitive annexation 827/1424; the family emerges into history only towards the end of the 13th century.'),
        (NINJ, BW + 'no. 115 "The Inanj Oghullarï" (read from an online copy)', EREN + '116.php', DATE,
         'Page text read: 659–769/1261–1369 at Denizli; Muhammad Beg 1261 (k. 1262), Ali Beg 1262 (k. 1278), occupation by the Sahib Ata and Germiyan '
         'houses 675/1277, Inanj Beg b. Ali ruling in 714/1314 (d. after 734/1334), Murad Arslan c. 1335, Ishaq by 1360–by 1369, then the Germiyanids; '
         'Ladik granted to Inanj as the Germiyanids\' kinsman.'),
        (NGER, BW + 'no. 116 "The Germiyan Oghullarï" (read from an online copy)', EREN + '117.php', DATE,
         'Page text read: by 699–832/by 1299–1428; Ya\'qub I by 1299, Muhammad Chakhshadan after 1327, Sulayman Shah by 1363, Ya\'qub II 789–92/1387–90, '
         'Ottoman annexation 1390, second reign 805/1402, Karamanid occupation 814/1411, third reign 816–32/1413–28 as an Ottoman vassal; Ya\'qub I '
         'suzerain of neighbouring amirs with Byzantium as his tributary.'),
        (NSAH, BW + 'no. 117 "The Ṣāḥib Atā Oghullarï" (read from an online copy)', EREN + '118.php', DATE,
         'Page text read: c. 670–c. 742/c. 1271–c. 1341 at Afyon Karahisar; Muhammad b. Hasan after 1277, Ahmad b. Muhammad 686–c. 742/1287–c. 1341; '
         'annexed by the Germiyanids c. 1341; the vizier Fakhr al-Din Ali Sahib Ata d. 1288; latterly under Germiyanid protection.'),
        (NHAM, BW + 'no. 118 "The Ḥamīd Oghullarï and the Tekke Oghullarï" (read from an online copy)', EREN + '119.php', DATE,
         'Page text read: Hamid at Eğridir: Dündar c. 1301, occupation by Temür Tash 724–8/1324–7, Khidr 1327, Ishaq 1328, Mustafa by 1344, Ilyas, '
         'Husayn c. 776–93/c. 1374–91, Ottoman annexation 793/1391; Tekke at Antalya: Yunus 721/1321, Mahmud d. 724/1324, Khidr 727/1327, Muhammad '
         'by 774/1372 (d. after 1378), Uthman Chelebi first reign to c. 793/1391, second reign 805–26/1402–23, killed by the Ottomans 826/1423.'),
        (NALA, BW + 'no. 119 "The Beys of Alanya" (read from an online copy)', EREN + '120.php', DATE,
         'Page text read: 692–876/1293–1471; Mahmud, governor for the Qaramanids 1293; Yusuf, governor 1330–1337; Sawchi, Qaraman b. Sawchi; Mamluk '
         'occupation 830/1427; Lutfi ruling in 848/1444; Qilich Arslan c. 1461–1471; Ottoman annexation 876/1471; once held by the kings of Cyprus.'),
        (NESH, BW + 'no. 120 "The Ashraf (Eshref) Oghullarï" (read from an online copy)', EREN + '121.php', DATE,
         'Page text read: ?–726/?–1326 at Beyşehir; Sulayman I regent in Konya 684/1285 (d. 702/1302), Muhammad 1302, Sulayman II 720–6/1320–6; '
         'Il Khanid annexation 1326 (Temür Tash killed the last ruler); the lands divided between Hamid and Karaman.'),
        (NCAN, BW + 'no. 121 "The Jāndār Oghullarï or Isfandiyār Oghullarï" (read from an online copy)', EREN + '122.php', DATE,
         'Page text read: 691–866/1292–1462; Yaman 1292, Sulayman I c. 1308, Ibrahim c. 1340, Adil 1345, Bayazid Kötörüm c. 1361 (after 1384 in Sinop), '
         'Sulayman II 786/1384 in Kastamonu, Isfandiyar 787/1385 in Sinop, Ottoman annexation 795/1393, Isfandiyar again 805/1402, Ibrahim 1440, '
         'Isma\'il 1443, Qizil Ahmad 865–6/1461–2, annexation 866/1462.'),
        (NPER, BW + 'no. 122 "The Parwāna Oghullarï" (read from an online copy)', EREN + '123.php', DATE,
         'Page text read: 676–722/1277–1322 at Sinop; Muhammad b. Sulayman 1277, Mas\'ud 696/1297, Ghazi Chelebi 700–22/1301–22; annexed by the '
         'Jandar Oghullari after his death without a male heir.'),
        (NCHO, BW + 'no. 123 "The Chobān Oghullarï" (read from an online copy)', EREN + '124.php', DATE,
         'Page text read: c. 624–c. 708/c. 1227–c. 1309 at Kastamonu; Choban by c. 1227 (governor probably from 1211), Alp Yürük, Yülük Arslan before '
         '679/1280, Mahmud 691–c. 709/1292–c. 1309; annexed by the Jandar Oghullari; sporadic and limited authority under Seljuk and Il Khanid suzerainty.'),
        (NKAR, BW + 'no. 124 "The Qaramān Oghullarï or Qaramānids" (read from an online copy)', EREN + '125.php', DATE,
         'Page text read: c. 654–880/c. 1256–1475; Qaraman c. 1256, Muhammad I 1261, Güneri 1278, Mahmud 1300, Yakhshi 1307, Ibrahim I c. 1317 (vassal '
         'of the Mamluks), Ahmad 1344–9, Shams al-Din by 1349, Sulayman 1352, Ala al-Din 1361–98, Ottoman annexation 1398, Muhammad II 1402, Ali 1419, '
         'Muhammad II 1421, Ali 1423, Ibrahim II 1424, 1464, Pir Ahmad 1465–75, definitive annexation 1475; Qasim an Ottoman vassal until 888/1483.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.larende', 'Larende', '拉伦德', 'Karaman', '卡拉曼', 'TUR', '37.18194444', '33.21805556', 'Q262579',
         'First seat of the Karamanids, granted to Karaman Bey (c. 1260); renamed after them', '卡拉曼家最初之驻地，约1260年授予卡拉曼贝伊；后以其名改称'),
        ('place.manisa', 'Manisa (Magnesia)', '马尼萨（马格尼西亚）', 'Manisa', '马尼萨', 'TUR', '38.61444444', '27.42916667', 'Q147089',
         'Seat of the Sarukhanids from c. 1313', '约1313年起萨鲁汗家之驻地'),
        ('place.afyonkarahisar', 'Karahisar-i Sahib', '萨希卜卡拉希萨尔', 'Afyonkarahisar', '阿菲永卡拉希萨尔', 'TUR', '38.75777778', '30.53861111', 'Q166824',
         'Seat of the Sahib Ata house (Karahisar of the Sahib)', '萨希卜·阿塔家族之驻地（“萨希卜之黑堡”）'),
        ('place.denizli', 'Ladik (Denizli)', '拉迪克（代尼兹利）', 'Denizli', '代尼兹利', 'TUR', '37.78333333', '29.09638889', 'Q170967',
         'Ladik (Laodicea), replaced in the 14th century by nearby Toñuzlu/Denizli; seat of the Inanj beys', '拉迪克（劳迪西亚），14世纪为附近之托努兹卢／代尼兹利所取代；伊南奇诸贝伊之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
d.add_term('places', id='place.birgi', en='Birgi (Pyrgion)', zh='比尔吉（皮尔吉翁）', modern_en='Birgi, Ödemiş', modern_zh='厄代米什之比尔吉', country='TUR', source=W,
           note_en='First seat of the Aydinid beys (hand entry; the enwiki API gives no coordinates)', note_zh='艾丁诸贝伊最初之驻地（手录；英文维基API无坐标）')

def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 1. fields, spans and re-phasing of the existing polities
# Karaman (P00591; D1 a)
KA1 = ('The Karamanids, a Turkmen house (of the Afshar or Salur, by different accounts) whose ancestor Nure Sufi was a Sufi shaykh; the strongest of '
       'the Anatolian beyliks beside the Ottomans. Starts c. 1256, when Karaman Bey held the mountains of the western Taurus round Ermenek and Mut as a '
       'rebellious vassal of the Seljuk sultan Kılıç Arslan IV, who granted him Larende and Ermenek (c. 1260) (Bosworth: c. 654/1256); the house kept '
       'its own succession and made its own wars against the Seljuks, the Mongols and Cilicia (Mehmed I took Konya in 1277 for the pretender Jimri). '
       'Under Ibrahim I it acknowledged the Mamluks; it held Konya from the 1310s and was the Ottomans\' chief rival. The first span ends in 1398, when '
       'Bayezid I defeated and executed Alaeddin Ali and annexed the beylik. Nure Sufi (legacy first ruler, 1250) was the founder\'s father, not a ruler. '
       + T_A[0] + 'c. 1261 (Ibn Bibi on Karaman Bey and the grant of Larende).')
KA1z = ('卡拉曼家，突厥曼家族（或谓出自阿夫沙尔部，或谓萨鲁尔部），其祖努雷·苏菲为苏菲派谢赫；除奥斯曼外安纳托利亚诸侯国中最强者。约1256年卡拉曼贝伊据西托罗斯山之埃尔梅内克与穆特一带，'
        '为塞尔柱苏丹基利杰·阿尔斯兰四世之桀骜附庸，后者以拉伦德与埃尔梅内克授之（约1260年），以此为始（博斯沃思：约伊历654年／1256年）；此家自有继承，自行与塞尔柱、蒙古及奇里乞亚交战'
        '（穆罕默德一世1277年为僭位者吉姆里取科尼亚）。易卜拉欣一世时奉马穆鲁克；1310年代起据科尼亚，为奥斯曼之主要对手。第一段于1398年终：巴耶济德一世败杀阿拉丁·阿里并吞其国。'
        '努雷·苏菲（旧数据首位统治者，1250年）为创立者之父，非统治者。' + T_A[1] + '约1261年（伊本·比比记卡拉曼贝伊及授予拉伦德事）。')
SPN(KAR, 1, 'enwiki;' + NKAR, KA1, KA1z, start=1256, end=1398, start_precision='circa', end_precision='exact')
SPN(KAR, 2, 'enwiki;' + NKAR, 'After a gap (1398–1402: the Ottoman annexation), Timur restored Mehmed II after the battle of Ankara (1402). Mehmed II and his '
    'brother Ali alternated (1419–1424); Ibrahim II (1424–1464) allied with Venice, the Aq Qoyunlu and the Mamluks against the Ottomans; after his death '
    'his sons fought over the succession and Mehmed II of the Ottomans annexed Konya (1468). Ends in 1475, when Gedik Ahmed Pasha took the last '
    'fortresses of Pir Ahmed (Bosworth: definitive annexation 880/1475). Nominal end: 1483 (Kasım, Pir Ahmed\'s brother, held İçel as an Ottoman '
    'vassal until his death; Bosworth); the legacy end 1487 is the revolt of Turgutoğlu Mahmud.',
    '经中断（1398—1402年：奥斯曼吞并）后，安卡拉之战（1402年）后帖木儿复立穆罕默德二世。穆罕默德二世与其弟阿里迭相在位（1419—1424年）；易卜拉欣二世（1424—1464年）联威尼斯、白羊王朝与马穆鲁克抗奥斯曼；'
    '其卒后诸子争位，奥斯曼之穆罕默德二世吞科尼亚（1468年）。1475年盖迪克·艾哈迈德帕夏取皮尔·艾哈迈德最后诸堡而终（博斯沃思：伊历880年／1475年最终吞并）。'
    '名义终止：1483年（皮尔·艾哈迈德之弟卡瑟姆为奥斯曼附庸据伊切尔至卒；博斯沃思）；旧数据之终年1487年为图尔古特奥卢·马哈茂德之叛。',
    tag=False, start=1402, end=1475, end_precision='exact')
d.set_polity(KAR, enwiki='Karamanids', wikidata='Q1469100', present_day_codes='TUR', founder_en='Karaman Bey', founder_zh='卡拉曼贝伊', source=W)
rp(KAR, [P(1256, 1307, 'Karaman Bey and his sons', '卡拉曼贝伊及其诸子',
           'From Karaman Bey\'s lordship in the Taurus (c. 1256): the grant of Larende, the attack on Konya (1261), Mehmed I and Jimri at Konya (1277), Güneri and Mahmud, until Mahmud\'s death (1307).',
           '自卡拉曼贝伊据托罗斯山（约1256年）起：受封拉伦德，攻科尼亚（1261年），穆罕默德一世与吉姆里据科尼亚（1277年），居内里与马哈茂德，至马哈茂德卒（1307年）止。'),
         P(1307, 1361, 'Konya and the Mamluk alliance', '科尼亚与马穆鲁克同盟',
           'From Yakhshi\'s accession (1307): Konya won and lost against the Ilkhanid governors, Ibrahim I as a Mamluk vassal with princes of the house in the towns, until Süleyman\'s death (1361).',
           '自亚赫希即位（1307年）起：科尼亚得而复失于伊儿汗总督，易卜拉欣一世为马穆鲁克附庸、诸城由宗室分治，至苏莱曼卒（1361年）止。'),
         P(1361, 1398, 'Alaeddin Ali against the Ottomans', '阿拉丁·阿里抗奥斯曼',
           'From Alaeddin Ali\'s accession (1361): his marriage to Murad I\'s daughter, Beyşehir, the battle of Frenkyazısı (1386), until Bayezid I annexed the beylik (1398).',
           '自阿拉丁·阿里即位（1361年）起：娶穆拉德一世之女，贝伊谢希尔，弗伦克亚泽之战（1386年），至巴耶济德一世吞其国（1398年）止。'),
         P(1402, 1424, 'Restoration under Mehmed II and Ali', '穆罕默德二世与阿里之复国',
           'From Timur\'s restoration (1402): Mehmed II\'s raid on Bursa, his captivity, the Mamluk war over Tarsus, Ali\'s two reigns, until Ibrahim II\'s accession (1424).',
           '自帖木儿复立（1402年）起：穆罕默德二世袭布尔萨，被俘，与马穆鲁克争塔尔苏斯，阿里两度在位，至易卜拉欣二世即位（1424年）止。'),
         P(1424, 1475, 'Ibrahim II and the Ottoman conquest', '易卜拉欣二世与奥斯曼征服',
           'From Ibrahim II\'s accession (1424): the wars of 1437 and 1443, the alliances with Venice and the Aq Qoyunlu, the succession war, the loss of Konya (1468), until Pir Ahmed\'s fall (1475).',
           '自易卜拉欣二世即位（1424年）起：1437年与1443年之战，联威尼斯与白羊王朝，继承之战，失科尼亚（1468年），至皮尔·艾哈迈德败亡（1475年）止。')], src='enwiki;' + NKAR)

# Menteşe (P00599)
ME1 = ('The Menteşe beylik of Caria (Muğla), a Turkmen house whose founder\'s father may have been the Seljuk "commander of the coasts". Starts c. 1280, '
       'when Menteşe Bey held the coast and hinterland round Milas and Peçin as a frontier lord under the Ilkhanid regime (Bosworth: c. 679/1280; the family '
       'emerges into history only at the end of the 13th century); the legacy start 1261 is Ottoman tradition. A maritime emirate at war with the Hospitallers '
       'of Rhodes and Venetian Crete. About 1360 Ibrahim\'s sons Musa, Mehmed and Ahmed divided the beylik. The first span ends in 1391, when Bayezid I annexed it. '
       + T_A[0] + 'c. 1290 (Pachymeres on Menteşe\'s raids).')
ME1z = ('卡里亚（穆拉）之门泰谢侯国，突厥曼家族，其创立者之父或为塞尔柱之“沿海长官”。约1280年门泰谢贝伊于伊儿汗体制下据米拉斯与佩钦一带沿海及腹地，以此为始'
        '（博斯沃思：约伊历679年／1280年；此家至13世纪末始见于史）；旧数据之起年1261年出自奥斯曼传统。为海上酋长国，与罗得岛医院骑士团及威尼斯之克里特交战。约1360年易卜拉欣诸子穆萨、穆罕默德与艾哈迈德分治其国。'
        '第一段于1391年终：巴耶济德一世吞之。' + T_A[1] + '约1290年（帕基梅雷斯记门泰谢之劫掠）。')
SPN(MEN, 1, 'enwiki;' + NMEN, ME1, ME1z, start=1280, end=1391, start_precision='circa', end_precision='exact')
SPN(MEN, 2, 'enwiki;' + NMEN, 'After a gap (1391–1402: the Ottoman annexation), Timur restored Ilyas, grandson of Ibrahim (1402); he later acknowledged the '
    'Ottoman sultan Mehmed I. Ends in 1424, when Murad II annexed the beylik after Ilyas\'s sons had ruled for three years (Bosworth).',
    '经中断（1391—1402年：奥斯曼吞并）后，帖木儿复立易卜拉欣之孙伊利亚斯（1402年）；其后奉奥斯曼苏丹穆罕默德一世。1424年伊利亚斯诸子在位三年后穆拉德二世吞其国而终（博斯沃思）。',
    tag=False, start=1402, end=1424)
d.set_polity(MEN, enwiki='Menteshe', wikidata='Q1400572', present_day_codes='TUR', founder_en='Menteşe Bey', founder_zh='门泰谢贝伊', source=W)
rp(MEN, [P(1280, 1319, 'Menteşe and Mesud', '门泰谢与梅苏德',
           'From Menteşe Bey\'s lordship in Caria (c. 1280): the conquest of the coast, raids on Rhodes, Mesud and his brother Karaman at Finike, until Orhan\'s accession (c. 1319).',
           '自门泰谢贝伊据卡里亚（约1280年）起：征服沿海，袭罗得岛，梅苏德及其弟卡拉曼据菲尼凯，至奥尔汉即位（约1319年）止。'),
         P(1319, 1360, 'Orhan and Ibrahim', '奥尔汉与易卜拉欣',
           'From Orhan\'s accession (c. 1319): the maritime emirate, the struggle over Smyrna, trade with Crete, until the division among Ibrahim\'s sons (c. 1360).',
           '自奥尔汉即位（约1319年）起：海上酋长国，争夺士麦那，与克里特贸易，至易卜拉欣诸子分治（约1360年）止。'),
         P(1360, 1391, 'The divided beylik', '分治之侯国',
           'From the division (c. 1360): Musa, Mehmed and Ahmed in their towns, the treaties with Venice, until Bayezid I annexed the beylik (1391).',
           '自分治（约1360年）起：穆萨、穆罕默德与艾哈迈德各据其城，与威尼斯立约，至巴耶济德一世吞其国（1391年）止。'),
         P(1402, 1424, 'Ilyas and his sons', '伊利亚斯及其诸子',
           'From Timur\'s restoration (1402): Ilyas under Ottoman suzerainty, his sons, until Murad II annexed the beylik (1424).',
           '自帖木儿复立（1402年）起：奥斯曼宗主下之伊利亚斯，其诸子，至穆拉德二世吞其国（1424年）止。')], src='enwiki;' + NMEN)

# Eshref (P00607)
ES1 = ('The Eshrefids, a beylik of Pisidia centred on Beyşehir. Starts c. 1280, when Süleyman, son of Eshref, a Seljuk commander, built up a principality '
       'round Beyşehir in the decay of the sultans of Konya (enwiki; Bosworth: regent in Konya in 684/1285); his successors added Akşehir and Bolvadin. '
       'Ends in 1326, when the Ilkhanid governor of Anatolia Timurtash took Beyşehir and killed Süleyman II; the lands passed to Hamid and Karaman after '
       'Timurtash\'s flight (1327). ' + T_A[0] + '1285 (Aksarayi on Süleyman as regent in Konya).')
ES1z = ('埃什列夫家，以贝伊谢希尔为中心之皮西迪亚侯国。约1280年塞尔柱将领埃什列夫之子苏莱曼于科尼亚诸苏丹衰微之际在贝伊谢希尔一带建立侯国，以此为始（英文维基；博斯沃思：伊历684年／1285年为科尼亚摄政）；'
        '其继承者又取阿克谢希尔与博尔瓦丁。1326年伊儿汗之安纳托利亚总督帖木儿塔什取贝伊谢希尔、杀苏莱曼二世而终；帖木儿塔什出奔（1327年）后其地归哈米德与卡拉曼。' + T_A[1] + '1285年（阿克萨赖伊记苏莱曼为科尼亚摄政）。')
SPN(ESH, 1, 'enwiki;' + NESH, ES1, ES1z, start=1280, end=1326, start_precision='circa', end_precision='exact')
d.set_polity(ESH, enwiki='Eshrefids', wikidata='Q1386189', present_day_codes='TUR', founder_en='Süleyman I (son of Eshref)', founder_zh='苏莱曼一世（埃什列夫之子）', source=W)
rp(ESH, [P(1280, 1302, 'Süleyman I', '苏莱曼一世',
           'From Süleyman\'s principality at Beyşehir (c. 1280): his regency in Konya (1285), the Eşrefoğlu Mosque, until his death (1302).',
           '自苏莱曼据贝伊谢希尔（约1280年）起：摄政科尼亚（1285年），埃什列夫奥卢清真寺，至其卒（1302年）止。'),
         P(1302, 1326, 'Mehmed and Süleyman II', '穆罕默德与苏莱曼二世',
           'From Mehmed\'s accession (1302): Akşehir and Bolvadin, Süleyman II, until Timurtash killed him (1326).',
           '自穆罕默德即位（1302年）起：阿克谢希尔与博尔瓦丁，苏莱曼二世，至帖木儿塔什杀之（1326年）止。')], src='enwiki;' + NESH)

# Candar (P00614; D2 a)
CA1 = ('The Candarids (Isfendiyarids), a beylik of Paphlagonia centred on Kastamonu and later Sinop. Starts c. 1292, when Şemseddin Yaman Candar, a '
       'commander rewarded by the Ilkhans, took Kastamonu after the death of the Chobanid Yülük Arslan (Bosworth: 691/1292); his son Süleyman I retook it '
       'from the Chobanid Mahmud (c. 1309) and inherited Sinop from the Pervâne house (1322). After the mid-14th century the beys threw off Ilkhanid '
       'suzerainty. In 1392 Bayezid I took Kastamonu and killed Süleyman II; his brother Isfendiyar kept Sinop with his fleet as an Ottoman tributary until '
       'Timur restored him to Kastamonu (1402) (D2 a: a phase; Bosworth treats it as an annexation, 795/1393). Ends in 1461, when Mehmed II took Sinop '
       'from Kızıl Ahmed and Ismail on his way to Trebizond (Bosworth: 866/1462). ' + T_A[0] + '1333 (Ibn Battuta at Kastamonu; al-Umari).')
CA1z = ('詹达尔家（伊斯芬迪亚尔家），以卡斯塔莫努、后以锡诺普为中心之帕夫拉戈尼亚侯国。约1292年受伊儿汗赏赐之将领谢姆塞丁·亚曼·詹达尔于乔班家之尤吕克·阿尔斯兰卒后取卡斯塔莫努，以此为始（博斯沃思：伊历691年／1292年）；'
        '其子苏莱曼一世自乔班家之马哈茂德手中复取之（约1309年），并自佩尔瓦内家继得锡诺普（1322年）。14世纪中叶后诸贝伊摆脱伊儿汗宗主。1392年巴耶济德一世取卡斯塔莫努、杀苏莱曼二世；'
        '其弟伊斯芬迪亚尔以其舰队保有锡诺普，为奥斯曼纳贡者，至帖木儿复其于卡斯塔莫努（1402年）（D2 a：作一阶段；博斯沃思视为吞并，伊历795年／1393年）。'
        '1461年穆罕默德二世赴特拉比松途中自克孜勒·艾哈迈德与伊斯玛仪手中取锡诺普而终（博斯沃思：伊历866年／1462年）。' + T_A[1] + '1333年（伊本·白图泰在卡斯塔莫努；乌马里）。')
SPN(CAN, 1, 'enwiki;' + NCAN, CA1, CA1z, start=1292, end=1461, start_precision='circa', end_precision='exact')
d.set_polity(CAN, enwiki='Candar dynasty', wikidata='Q2096678', present_day_codes='TUR', founder_en='Şemseddin Yaman Candar', founder_zh='谢姆塞丁·亚曼·詹达尔', source=W)
rp(CAN, [P(1292, 1339, 'Kastamonu under the Ilkhans', '伊儿汗治下之卡斯塔莫努',
           'From Yaman Candar\'s seizure of Kastamonu (c. 1292): the Chobanid rival, Süleyman I, the inheritance of Sinop (1322), until Süleyman I\'s death (c. 1339).',
           '自亚曼·詹达尔取卡斯塔莫努（约1292年）起：乔班家之争，苏莱曼一世，继得锡诺普（1322年），至苏莱曼一世卒（约1339年）止。'),
         P(1339, 1385, 'Ibrahim, Adil and Kötürüm Bayezid', '易卜拉欣、阿迪勒与残疾者巴耶济德',
           'From the succession struggle of c. 1339: independence from the Ilkhans, Adil, Bayezid against the Ottomans, until Isfendiyar took Sinop (1385).',
           '自约1339年继承之争起：脱离伊儿汗而独立，阿迪勒，巴耶济德抗奥斯曼，至伊斯芬迪亚尔取锡诺普（1385年）止。'),
         P(1385, 1402, 'Isfendiyar at Sinop', '伊斯芬迪亚尔据锡诺普',
           'From Isfendiyar\'s rule at Sinop (1385): Süleyman II at Kastamonu, the Ottoman conquest of Kastamonu (1392), Sinop as an Ottoman tributary, until the battle of Ankara (1402).',
           '自伊斯芬迪亚尔据锡诺普（1385年）起：苏莱曼二世据卡斯塔莫努，奥斯曼取卡斯塔莫努（1392年），锡诺普为奥斯曼纳贡者，至安卡拉之战（1402年）止。'),
         P(1402, 1461, 'Restoration and the last beys', '复国与末代诸贝伊',
           'From Timur\'s restoration (1402): Isfendiyar in Kastamonu and Sinop, the cession of lands to the Ottomans, Ibrahim II and Ismail, until the fall of Sinop (1461).',
           '自帖木儿复立（1402年）起：伊斯芬迪亚尔据卡斯塔莫努与锡诺普，割地予奥斯曼，易卜拉欣二世与伊斯玛仪，至锡诺普陷落（1461年）止。')], src='enwiki;' + NCAN)

# Karasi (P00617)
KR1 = ('The Karasids, a beylik of Mysia centred on Balıkesir and Bergama, a naval power on the Dardanelles and the Sea of Marmara. Starts c. 1297, when '
       'Karasi Bey, son of Kalam, held the country round Balıkesir as a march lord of the Seljuk Mesud II and claimed independence (Bosworth: c. 696/1297; '
       'the Danishmendid descent is almost certainly legendary). After Karasi (d. before 1328) Demir Khan at Balıkesir and Yakhshi Khan at Bergama ruled '
       'two parts. Ends c. 1346, when Orhan annexed the beylik after a succession dispute among Ajlan\'s sons (Aşıkpaşazade: 1335; the Chronological List '
       'of 1421: 1348/49; Bosworth: c. 747/1346). ' + T_A[0] + '1328 (Gregoras and Kantakouzenos on Demir Khan\'s treaty with Andronikos III).')
KR1z = ('卡拉斯家，以巴勒克埃西尔与贝尔加马为中心之密西亚侯国，达达尼尔海峡与马尔马拉海之海上势力。约1297年卡拉姆之子卡拉西贝伊为塞尔柱梅苏德二世之边疆领主据巴勒克埃西尔一带并自立，以此为始'
        '（博斯沃思：约伊历696年／1297年；达尼什曼德后裔之说几可断为传说）。卡拉西（卒于1328年前）后，德米尔汗据巴勒克埃西尔、亚赫希汗据贝尔加马，分治两部。约1346年阿吉兰诸子争位，奥尔汗吞其国而终'
        '（阿舍克帕夏扎德：1335年；1421年编年表：1348/49年；博斯沃思：约伊历747年／1346年）。' + T_A[1] + '1328年（格里高拉斯与坎塔库泽努斯记德米尔汗与安德罗尼卡三世之约）。')
SPN(KRS, 1, 'enwiki;' + NKRS, KR1, KR1z, start=1297, end=1346, start_precision='circa', end_precision='circa')
d.set_polity(KRS, enwiki='Karasids', wikidata='Q941887', present_day_codes='TUR', founder_en='Karasi Bey', founder_zh='卡拉西贝伊', source=W)
rp(KRS, [P(1297, 1328, 'Karasi Bey', '卡拉西贝伊',
           'From Karasi\'s lordship round Balıkesir (c. 1297): the Catalan wars, the expansion into Lesser Mysia, until his death (before 1328).',
           '自卡拉西据巴勒克埃西尔一带（约1297年）起：加泰罗尼亚佣兵之战，扩至小密西亚，至其卒（1328年前）止。'),
         P(1328, 1346, 'Demir Khan and Yakhshi Khan', '德米尔汗与亚赫希汗',
           'From the division of c. 1328: the treaty with Andronikos III, Ibn Battuta\'s visit (1333), the Byzantine civil war, until the Ottoman annexation (c. 1346).',
           '自约1328年分治起：与安德罗尼卡三世立约，伊本·白图泰来访（1333年），拜占庭内战，至奥斯曼吞并（约1346年）止。')], src='enwiki;' + NKRS)

# Germiyan (P00622)
GE1 = ('The Germiyanids, a Turkish tribe first found in Seljuk service at Malatya, who founded the beylik of Kütahya in western Anatolia. Starts c. 1300, '
       'when Yakub I held Kütahya as a vassal of the Seljuks and the Ilkhans and, as the sultanate decayed, made the largest Turkish principality of the '
       'west, suzerain of neighbouring amirs with the Byzantine emperor as tributary (al-Umari; Bosworth: by 699/1299). Süleyman Shah gave much of the '
       'realm, Kütahya included, as the dowry of his daughter Devletşah Hatun to the Ottoman prince Bayezid. The first span ends in 1390, when Bayezid I '
       'imprisoned Yakub II and annexed the rest. ' + T_A[0] + '1307 (a coin naming the Khan-i Germiyan; al-Umari).')
GE1z = ('盖尔米扬家，突厥部落，初见于马拉蒂亚之塞尔柱军中，后于安纳托利亚西部建屈塔希亚侯国。约1300年雅库布一世为塞尔柱与伊儿汗之附庸据屈塔希亚，苏丹国衰微之际成西部最大之突厥侯国，'
        '为邻近诸埃米尔之宗主，拜占庭皇帝亦向其纳贡（乌马里；博斯沃思：伊历699年／1299年前），以此为始。苏莱曼沙以国土大部（含屈塔希亚）为其女德芙莱特沙之嫁妆予奥斯曼王子巴耶济德。'
        '第一段于1390年终：巴耶济德一世囚雅库布二世并吞其余地。' + T_A[1] + '1307年（铭“盖尔米扬汗”之钱币；乌马里）。')
SPN(GER, 1, 'enwiki;' + NGER, GE1, GE1z, start=1300, end=1390, start_precision='circa', end_precision='exact')
SPN(GER, 2, 'enwiki;' + NGER, 'After a gap (1390–1402: the Ottoman annexation), Yakub II, escaped to Timur, was restored after the battle of Ankara (1402) '
    'until Mehmed II of Karaman took Kütahya (1411).', '经中断（1390—1402年：奥斯曼吞并）后，投奔帖木儿之雅库布二世于安卡拉之战（1402年）后复位，至卡拉曼之穆罕默德二世取屈塔希亚（1411年）止。',
    tag=False, start=1402, end=1411)
SPN(GER, 3, 'enwiki;' + NGER, 'After a gap (1411–1413: the Karamanid occupation), the Ottoman sultan Mehmed I restored Yakub II, who ruled as an Ottoman vassal '
    '(Bosworth: 816–32/1413–28). Ends in 1429, when Yakub II died without a male heir, having left Germiyan to Murad II in his will.',
    '经中断（1411—1413年：卡拉曼占领）后，奥斯曼苏丹穆罕默德一世复立雅库布二世，为奥斯曼附庸（博斯沃思：伊历816—832年／1413—1428年）。1429年雅库布二世卒、无男嗣，以遗嘱将盖尔米扬留予穆拉德二世而终。',
    tag=False, start=1413, end=1429)
d.set_polity(GER, enwiki='Germiyanids', wikidata='Q1324889', present_day_codes='TUR', founder_en='Yakub I', founder_zh='雅库布一世', source=W)
rp(GER, [P(1300, 1340, 'Yakub I\'s hegemony', '雅库布一世之霸权',
           'From Yakub I\'s lordship at Kütahya (c. 1300): the conquests in the Menderes and Gediz valleys, the Byzantine tribute, Timurtash\'s threat (1327), until his last letters (1340).',
           '自雅库布一世据屈塔希亚（约1300年）起：征服门德雷斯与盖迪兹河谷，拜占庭之贡，帖木儿塔什之威胁（1327年），至其最后之书信（1340年）止。'),
         P(1340, 1390, 'Mehmed Chakhshadan and Süleyman Shah', '穆罕默德·恰赫沙丹与苏莱曼沙',
           'From Mehmed\'s accession (c. 1340): the loss of the coast to the maritime beyliks, the Ottoman marriage and dowry, Yakub II, until the Ottoman annexation (1390).',
           '自穆罕默德即位（约1340年）起：沿海失于诸海上侯国，与奥斯曼联姻及嫁妆，雅库布二世，至奥斯曼吞并（1390年）止。'),
         P(1402, 1411, 'Yakub II restored by Timur', '帖木儿复立雅库布二世',
           'From Timur\'s restoration (1402): Yakub II in the Ottoman civil war, until Karaman took Kütahya (1411).',
           '自帖木儿复立（1402年）起：奥斯曼内战中之雅库布二世，至卡拉曼取屈塔希亚（1411年）止。'),
         P(1413, 1429, 'Yakub II as an Ottoman vassal', '奥斯曼附庸雅库布二世',
           'From Mehmed I\'s restoration (1413): Yakub II under Ottoman suzerainty, his will, until his death (1429).',
           '自穆罕默德一世复立（1413年）起：奥斯曼宗主下之雅库布二世，其遗嘱，至其卒（1429年）止。')], src='enwiki;' + NGER)

# Hamid (P00624)
HA1 = ('The Hamidids, a beylik of Pisidia centred on Eğirdir, descended from Ilyas son of Hamid, a Seljuk frontier commander. Starts c. 1301, when Felek '
       'al-Din Dündar held Eğirdir and the lake country (Bosworth: c. 700/1301); his brother Yunus founded the Teke line at Antalya (P00632). The first span '
       'ends in 1324, when the Ilkhanid governor Timurtash killed Dündar and occupied Hamid. ' + T_A[0] + 'c. 1301 (Dündar\'s building inscriptions at '
       'Eğirdir; Aksarayi).')
HA1z = ('哈米德家，以埃尔迪尔为中心之皮西迪亚侯国，出自塞尔柱边将哈米德之子伊利亚斯。约1301年费莱克丁·顿达尔据埃尔迪尔与湖区，以此为始（博斯沃思：约伊历700年／1301年）；其弟尤努斯于安塔利亚建泰凯一系（P00632）。'
        '第一段于1324年终：伊儿汗总督帖木儿塔什杀顿达尔并占哈米德。' + T_A[1] + '约1301年（顿达尔于埃尔迪尔之建筑铭文；阿克萨赖伊）。')
SPN(HAM, 1, 'enwiki;' + NHAM, HA1, HA1z, start=1301, end=1324, start_precision='circa', end_precision='exact')
SPN(HAM, 2, 'enwiki;' + NHAM, 'After a gap (1324–1327: the occupation by Timurtash, Ilkhanid governor of Anatolia), Dündar\'s son Khidr returned when Timurtash '
    'fled to Egypt (1327). Husayn sold part of his lands, Beyşehir and Akşehir among them, to Murad I (c. 1374–1381). Ends in 1391, when Bayezid I annexed '
    'the rest (Bosworth: c. 793/1391).', '经中断（1324—1327年：伊儿汗安纳托利亚总督帖木儿塔什占领）后，帖木儿塔什逃往埃及时顿达尔之子希德尔复归（1327年）。侯赛因将部分领地（含贝伊谢希尔与阿克谢希尔）售予穆拉德一世'
    '（约1374—1381年）。1391年巴耶济德一世吞其余地而终（博斯沃思：约伊历793年／1391年）。', tag=False, start=1327, end=1391)
d.set_polity(HAM, enwiki='Hamidids', wikidata='Q2410637', present_day_codes='TUR', founder_en='Felek al-Din Dündar', founder_zh='费莱克丁·顿达尔', source=W)
rp(HAM, [P(1301, 1324, 'Dündar', '顿达尔',
           'From Dündar\'s lordship at Eğirdir (c. 1301): the lake country and the Teke line at Antalya, until Timurtash killed him (1324).',
           '自顿达尔据埃尔迪尔（约1301年）起：湖区与安塔利亚之泰凯一系，至帖木儿塔什杀之（1324年）止。'),
         P(1327, 1374, 'Ishak and Mustafa', '伊沙克与穆斯塔法',
           'From Khidr\'s return (1327): Ishak, Mustafa and Ilyas, the share of the Eshrefid lands, until Husayn\'s accession (c. 1374).',
           '自希德尔复归（1327年）起：伊沙克、穆斯塔法与伊利亚斯，分得埃什列夫故地，至侯赛因即位（约1374年）止。'),
         P(1374, 1391, 'Husayn and the sales to Murad I', '侯赛因与售地予穆拉德一世',
           'From Husayn\'s accession (c. 1374): the sale of towns to Murad I, until Bayezid I annexed the beylik (1391).',
           '自侯赛因即位（约1374年）起：售诸城予穆拉德一世，至巴耶济德一世吞其国（1391年）止。')], src='enwiki;' + NHAM)

# Aydın (P00625)
AY1 = ('The Aydinids, a beylik of the lower Menderes and Smyrna, founded by a commander of the Germiyanids. Starts in 1308, when Mehmed Bey (Mubariz al-Din) '
       'took Birgi and the Kaystros valley from the Byzantines and made himself lord (Bosworth: 708/1308). His son Umur took Smyrna and made the beylik the '
       'chief naval power against the Latins in the Aegean until the crusade that took the harbour castle (1344) and his death there (1348). The first span ends '
       'in 1390, when Bayezid I annexed it. ' + T_A[0] + '1333 (Ibn Battuta at Birgi and Ayasluğ; Kantakouzenos on Umur).')
AY1z = ('艾丁家，下门德雷斯与士麦那之侯国，由盖尔米扬家之将领所建。1308年穆罕默德贝伊（穆巴里兹丁）自拜占庭手中取比尔吉与凯斯特河谷而自立，以此为始（博斯沃思：伊历708年／1308年）。'
        '其子乌穆尔取士麦那，使此国成爱琴海上抗拉丁人之首要海上势力，至十字军取港堡（1344年）、乌穆尔死于彼处（1348年）。第一段于1390年终：巴耶济德一世吞之。' + T_A[1] + '1333年（伊本·白图泰在比尔吉与艾亚斯鲁格；坎塔库泽努斯记乌穆尔）。')
SPN(AYD, 1, 'enwiki;' + NAYD, AY1, AY1z, start=1308, end=1390)
SPN(AYD, 2, 'enwiki;' + NAYD, 'After a gap (1390–1402: the Ottoman annexation), Timur restored Isa\'s son Musa (1402); Junayd, a grandson of Mehmed Bey, held the '
    'beylik from 1405 and backed the Ottoman pretender Düzme Mustafa. Ends in 1426, when Murad II defeated and killed Junayd and annexed Aydın (Bosworth: 829/1426).',
    '经中断（1390—1402年：奥斯曼吞并）后，帖木儿复立伊萨之子穆萨（1402年）；穆罕默德贝伊之孙居奈德1405年起据此国，支持奥斯曼僭位者杜兹梅·穆斯塔法。1426年穆拉德二世败杀居奈德并吞艾丁而终（博斯沃思：伊历829年／1426年）。',
    tag=False, start=1402, end=1426)
d.set_polity(AYD, enwiki='Aydinids', wikidata='Q717112', present_day_codes='TUR', founder_en='Mehmed Bey (Mubariz al-Din)', founder_zh='穆罕默德贝伊（穆巴里兹丁）', source=W)
rp(AYD, [P(1308, 1334, 'Mehmed Bey', '穆罕默德贝伊',
           'From Mehmed Bey\'s conquest of Birgi (1308): Ephesus and the upper town of Smyrna, the division of the realm among his sons, until his death (1334).',
           '自穆罕默德贝伊取比尔吉（1308年）起：以弗所与士麦那上城，分国予诸子，至其卒（1334年）止。'),
         P(1334, 1348, 'Umur Bey\'s naval wars', '乌穆尔贝伊之海战',
           'From Umur\'s accession (1334): raids in the Aegean and the Balkans, alliance with Kantakouzenos, the crusade and the loss of the harbour castle of Smyrna (1344), until his death (1348).',
           '自乌穆尔即位（1334年）起：袭掠爱琴海与巴尔干，与坎塔库泽努斯结盟，十字军及失士麦那港堡（1344年），至其卒（1348年）止。'),
         P(1348, 1390, 'Khidr and Isa', '希德尔与伊萨',
           'From Khidr\'s accession (1348): the treaty with the Latin league, Isa at Ayasluğ, until the Ottoman annexation (1390).',
           '自希德尔即位（1348年）起：与拉丁同盟立约，伊萨据艾亚斯鲁格，至奥斯曼吞并（1390年）止。'),
         P(1402, 1426, 'Restoration and Junayd', '复国与居奈德',
           'From Timur\'s restoration (1402): Musa and Umur II, Junayd in the Ottoman civil wars, until Murad II annexed the beylik (1426).',
           '自帖木儿复立（1402年）起：穆萨与乌穆尔二世，奥斯曼内战中之居奈德，至穆拉德二世吞其国（1426年）止。')], src='enwiki;' + NAYD)

# Teke (P00632): the Timurtash interruption 1324–1327 added as a gap, as in Hamid
d.add_gap(TEK, last_year=1324, resume_year=1327, source='enwiki;' + NHAM, reason_en='Timurtash, Ilkhanid governor of Anatolia, killed Mahmud and took Antalya (1324); Khidr returned in 1327 (Bosworth).',
          reason_zh='伊儿汗安纳托利亚总督帖木儿塔什杀马哈茂德并取安塔利亚（1324年）；希德尔于1327年复归（博斯沃思）。')
TE1 = ('The Teke beylik of Pamphylia and Lycia centred on Antalya, a branch of the Hamidids (P00624). Starts in 1321, when Yunus, son of Ilyas son of Hamid, '
       'established himself at Antalya (Bosworth: 721/1321). The first span ends in 1324, when the Ilkhanid governor Timurtash killed Yunus\'s son Mahmud and '
       'took Antalya. ' + T_A[0] + '1333 (Ibn Battuta at Antalya under Khidr).')
TE1z = ('以安塔利亚为中心之潘菲利亚与吕基亚之泰凯侯国，哈米德家（P00624）之支系。1321年哈米德之孙、伊利亚斯之子尤努斯立足安塔利亚，以此为始（博斯沃思：伊历721年／1321年）。'
        '第一段于1324年终：伊儿汗总督帖木儿塔什杀尤努斯之子马哈茂德并取安塔利亚。' + T_A[1] + '1333年（伊本·白图泰在希德尔治下之安塔利亚）。')
SPN(TEK, 1, 'enwiki;' + NHAM, TE1, TE1z, start=1321, end=1324)
SPN(TEK, 2, 'enwiki;' + NHAM, 'After a gap (1324–1327: Timurtash\'s occupation of Antalya), Yunus\'s son Khidr returned (1327). Peter I of Cyprus held Antalya from '
    '1361 to 1373, the beys holding the hinterland. Ends c. 1391, when Bayezid I annexed the beylik (Bosworth: c. 793/1391).',
    '经中断（1324—1327年：帖木儿塔什占领安塔利亚）后，尤努斯之子希德尔复归（1327年）。塞浦路斯之彼得一世1361—1373年据安塔利亚，诸贝伊据其腹地。约1391年巴耶济德一世吞其国而终（博斯沃思：约伊历793年／1391年）。',
    tag=False, start=1327, end=1391, end_precision='circa')
SPN(TEK, 3, 'enwiki;' + NHAM, 'After a gap (1391–1402: the Ottoman annexation), Timur restored Osman Çelebi (1402). Ends in 1423, when the Ottomans defeated and '
    'killed him (Bosworth: 826/1423).', '经中断（1391—1402年：奥斯曼吞并）后，帖木儿复立奥斯曼·切莱比（1402年）。1423年奥斯曼人败杀之而终（博斯沃思：伊历826年／1423年）。',
    tag=False, start=1402, end=1423)
d.set_polity(TEK, enwiki='Beylik of Teke', wikidata='Q373988', present_day_codes='TUR', founder_en='Yunus (son of Ilyas)', founder_zh='尤努斯（伊利亚斯之子）', source=W)
rp(TEK, [P(1321, 1324, 'Yunus and Mahmud', '尤努斯与马哈茂德',
           'From Yunus\'s establishment at Antalya (1321): Mahmud, until Timurtash killed him (1324).',
           '自尤努斯立足安塔利亚（1321年）起：马哈茂德，至帖木儿塔什杀之（1324年）止。'),
         P(1327, 1361, 'Khidr at Antalya', '希德尔据安塔利亚',
           'From Khidr\'s return (1327): Ibn Battuta\'s visit, Antalya\'s trade, until Peter I of Cyprus took the city (1361).',
           '自希德尔复归（1327年）起：伊本·白图泰来访，安塔利亚之贸易，至塞浦路斯之彼得一世取其城（1361年）止。'),
         P(1361, 1391, 'Cypriot Antalya and the Ottoman annexation', '塞浦路斯据安塔利亚与奥斯曼吞并',
           'From the Cypriot capture of Antalya (1361): the beys in the hinterland, the recovery (1373), Mehmed and Osman Çelebi, until the Ottoman annexation (c. 1391).',
           '自塞浦路斯取安塔利亚（1361年）起：诸贝伊据腹地，收复（1373年），穆罕默德与奥斯曼·切莱比，至奥斯曼吞并（约1391年）止。'),
         P(1402, 1423, 'Osman Çelebi restored', '奥斯曼·切莱比复位',
           'From Timur\'s restoration (1402): Osman Çelebi against the Ottomans, until his death (1423).',
           '自帖木儿复立（1402年）起：奥斯曼·切莱比抗奥斯曼，至其卒（1423年）止。')], src='enwiki;' + NHAM)

# ------------------------------------------------------------------ 2. adds (S184 C189, C186, C185, C183, C179; chronological by start)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'TUR', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]

# --- Beylik of Sahib Ata (S184 C185)
SA_EN = ('S184 C185. The beylik of the Sahib Ata house at Karahisar (Afyonkarahisar), between Germiyan and Hamid. Starts c. 1275, when the sons of the '
         'Seljuk vizier Fakhr al-Din Ali, called Sahib Ata (d. 1288), held Karahisar and other march towns (Kütahya, Akşehir, Ladik) as their own (enwiki; '
         'Bosworth: c. 670/1271); the house kept its own succession under the Ilkhanid regime and later under Germiyanid protection. Ends c. 1341, when the '
         'Germiyanids took Karahisar after Ahmed\'s death. ' + T_A[0] + 'c. 1275 (Aksarayi; the family\'s endowment deeds and inscriptions at Karahisar).')
SA_ZH = ('S184 C185。萨希卜·阿塔家族据卡拉希萨尔（阿菲永卡拉希萨尔）之侯国，介于盖尔米扬与哈米德之间。约1275年塞尔柱维齐尔法赫鲁丁·阿里（号萨希卜·阿塔，卒于1288年）诸子据卡拉希萨尔及其他边城'
         '（屈塔希亚、阿克谢希尔、拉迪克）为己有，以此为始（英文维基；博斯沃思：约伊历670年／1271年）；此家于伊儿汗体制下、后于盖尔米扬保护下自有继承。约1341年艾哈迈德卒后盖尔米扬家取卡拉希萨尔而终。'
         + T_A[1] + '约1275年（阿克萨赖伊；该家族于卡拉希萨尔之瓦克夫文书与铭文）。')
SAH = add('sah', {'name_en': 'Beylik of Sahib Ata', 'name_zh': '萨希卜·阿塔侯国', 'enwiki': 'Sahib Ataids', 'wikidata': 'Q2501069',
                  'founder_en': 'Taceddin Hüseyin and Nusreddin Hasan', 'founder_zh': '塔杰丁·侯赛因与努斯雷丁·哈桑'},
          [SP(1275, 1341, 'enwiki;' + NSAH, SA_EN, SA_ZH, cert='probable', sp='circa', ep='circa')],
          [P(1275, 1287, 'The vizier\'s sons', '维齐尔诸子',
             'From the sons\' lordship at Karahisar (c. 1275): Hüseyin and Hasan, Mehmed, until Ahmed\'s accession (1287).',
             '自诸子据卡拉希萨尔（约1275年）起：侯赛因与哈桑，穆罕默德，至艾哈迈德即位（1287年）止。'),
           P(1287, 1341, 'Ahmed under Germiyanid protection', '盖尔米扬保护下之艾哈迈德',
             'From Ahmed\'s accession (1287): the vizier\'s death (1288), Karahisar between Germiyan and Hamid, until the Germiyanid annexation (c. 1341).',
             '自艾哈迈德即位（1287年）起：维齐尔卒（1288年），介于盖尔米扬与哈米德间之卡拉希萨尔，至盖尔米扬吞并（约1341年）止。')],
          'enwiki;' + NSAH, TAG[0] + 'S184 C185')

# --- Beylik of Pervâne (S184 C186)
PE_EN = ('S184 C186. The beylik of the descendants of the pervane Mu\'in al-Din Süleyman at Sinop on the Black Sea. Starts in 1277, when, after the pervane\'s '
         'execution by the Ilkhan Abaqa, his son Mehmed held Sinop and the family\'s domains round Tokat (Bosworth: 676/1277). Gazi Çelebi made Sinop a naval '
         'power, raiding the Genoese in the Crimea and the empire of Trebizond. Ends in 1322, when Gazi Çelebi died without a male heir and Sinop passed to the '
         'Candarids (P00614). ' + T_A[0] + '1277 (Aksarayi; Ibn Bibi).')
PE_ZH = ('S184 C186。佩尔瓦内（侍从长）穆伊努丁·苏莱曼之后裔据黑海之锡诺普所建之侯国。1277年佩尔瓦内为伊儿汗阿八哈处死后，其子穆罕默德据锡诺普及家族在托卡特一带之领地，以此为始（博斯沃思：伊历676年／1277年）。'
         '加齐·切莱比使锡诺普成为海上势力，袭克里米亚之热那亚人与特拉比松帝国。1322年加齐·切莱比卒、无男嗣，锡诺普归詹达尔家（P00614）而终。' + T_A[1] + '1277年（阿克萨赖伊；伊本·比比）。')
PER = add('per', {'name_en': 'Beylik of Pervâne', 'name_zh': '佩尔瓦内侯国', 'enwiki': 'Pervâneoğlu', 'wikidata': 'Q2713047',
                  'founder_en': 'Mehmed (Mu\'in al-Din)', 'founder_zh': '穆罕默德（穆伊努丁）'},
          [SP(1277, 1322, 'enwiki;' + NPER, PE_EN, PE_ZH)],
          [P(1277, 1300, 'Mehmed and Mesud', '穆罕默德与梅苏德',
             'From Mehmed\'s rule at Sinop (1277): Sinop and Tokat under the Ilkhans, Mesud, until Gazi Çelebi\'s accession (1300).',
             '自穆罕默德据锡诺普（1277年）起：伊儿汗治下之锡诺普与托卡特，梅苏德，至加齐·切莱比即位（1300年）止。'),
           P(1300, 1322, 'Gazi Çelebi\'s naval raids', '加齐·切莱比之海上袭掠',
             'From Gazi Çelebi\'s accession (1300): raids on Genoese Caffa and Trebizond, until his death without a male heir (1322).',
             '自加齐·切莱比即位（1300年）起：袭热那亚之卡法与特拉比松，至其无男嗣而卒（1322年）止。')],
          'enwiki;' + NPER, TAG[0] + 'S184 C186')

# --- Beylik of Çoban (S184 C179; D3 a)
CH_EN = ('S184 C179 (S204 D3 a). The Chobanid beylik of Kastamonu, a house of the Kayı Oghuz. Hüsameddin Çoban, a Seljuk commander, was governor of Kastamonu '
         'probably from 1211 and led the sultan\'s expedition to Sudak in the Crimea (c. 1225); his son Alp Yürek held the town under the Seljuks and the '
         'Mongols. Starts c. 1280 with Yülük (Yavlak) Arslan (Bosworth: before 679/1280), the first lord known to act on his own: he raided Byzantine '
         'Paphlagonia and rose against the Ilkhanid–Seljuk regime, falling in battle before Kastamonu (1292); the region was given to Yaman Candar, but '
         'Yülük Arslan\'s son Mahmud drove him out. Nominal start: c. 1211 (Çoban\'s governorship of Kastamonu). Ends c. 1309, when Süleyman, son of Yaman '
         'Candar, took Kastamonu (Bosworth: c. 709/1309). ' + T_A[0] + 'c. 1290 (Pachymeres; Aksarayi).')
CH_ZH = ('S184 C179（S204 D3 a）。卡斯塔莫努之乔班侯国，出自乌古斯之卡伊部。塞尔柱将领胡萨梅丁·乔班或自1211年起为卡斯塔莫努总督，并率苏丹之军远征克里米亚之苏达克（约1225年）；其子阿尔普·于雷克于塞尔柱与蒙古治下据此城。'
         '约1280年尤吕克（亚夫拉克）·阿尔斯兰为始（博斯沃思：伊历679年／1280年前），为首位可知自行其事之领主：袭拜占庭之帕夫拉戈尼亚，起兵反伊儿汗—塞尔柱政权，于卡斯塔莫努城下战死（1292年）；'
         '其地授予亚曼·詹达尔，然尤吕克·阿尔斯兰之子马哈茂德逐之。名义起始：约1211年（乔班任卡斯塔莫努总督）。约1309年亚曼·詹达尔之子苏莱曼取卡斯塔莫努而终（博斯沃思：约伊历709年／1309年）。'
         + T_A[1] + '约1290年（帕基梅雷斯；阿克萨赖伊）。')
CHO = add('cho', {'name_en': 'Beylik of Çoban', 'name_zh': '乔班侯国', 'qualifier_en': 'Kastamonu', 'qualifier_zh': '卡斯塔莫努', 'enwiki': 'Chobanids (beylik)',
                  'wikidata': 'Q2661668', 'founder_en': 'Hüsameddin Çoban', 'founder_zh': '胡萨梅丁·乔班'},
          [SP(1280, 1309, 'enwiki;' + NCHO, CH_EN, CH_ZH, cert='disputed', sp='circa', ep='circa')],
          [P(1280, 1292, 'Yülük Arslan', '尤吕克·阿尔斯兰',
             'From Yülük Arslan\'s lordship (c. 1280): raids into Byzantine Paphlagonia, the revolt, until he fell before Kastamonu (1292).',
             '自尤吕克·阿尔斯兰为领主（约1280年）起：袭拜占庭帕夫拉戈尼亚，起兵，至其战死于卡斯塔莫努城下（1292年）止。'),
           P(1292, 1309, 'Mahmud', '马哈茂德',
             'From Mahmud\'s succession (1292): the expulsion of Yaman Candar, raids on Byzantium, until Süleyman Candar took Kastamonu (c. 1309).',
             '自马哈茂德继位（1292年）起：逐亚曼·詹达尔，袭拜占庭，至苏莱曼·詹达尔取卡斯塔莫努（约1309年）止。')],
          'enwiki;' + NCHO, TAG[0] + 'S184 C179 (D3 a)')

# --- Beylik of Lâdik (S184 C183; D4 a)
LA_EN = ('S184 C183 (S204 D4 a). The beylik of Ladik (Laodicea, later Denizli), a frontier town between Menteşe and Germiyan, held by the line of Inanj Bey '
         '(the İnançoğulları). Earlier Turkmen lords held Ladik from 1261, Muhammad Beg (killed 1262) and Ali Beg (killed 1278), until the Sahib Ata and '
         'Germiyan houses occupied it (1277–1278); they are recorded separately (`defer`), the gap before Inanj being over 25 years. Starts c. 1305, when '
         'the Germiyanids granted Ladik to their kinsman Inanj Bey, son of Ali (enwiki: 1305; Bosworth: ruling in 714/1314); his house kept its own '
         'succession under Germiyanid suzerainty. Ends c. 1368, when the Germiyanids took Ladik back after Ishak Bey (Bosworth: by 769/1369). '
         + T_A[0] + '1333 (Ibn Battuta at Ladik under Inanj Bey).')
LA_ZH = ('S184 C183（S204 D4 a）。拉迪克（劳迪西亚，后称代尼兹利）侯国，门泰谢与盖尔米扬间之边城，由伊南奇贝伊一系（伊南奇家）据有。1261年起有较早之突厥曼领主据拉迪克，即穆罕默德贝伊（1262年遇害）与阿里贝伊（1278年遇害），'
         '至萨希卜·阿塔与盖尔米扬两家占之（1277—1278年）；因伊南奇之前中断逾二十五年，另作记录（defer）。约1305年盖尔米扬家以拉迪克授予其亲族、阿里之子伊南奇贝伊，以此为始（英文维基：1305年；博斯沃思：伊历714年／1314年在位）；'
         '此家于盖尔米扬宗主下自有继承。约1368年伊沙克贝伊之后盖尔米扬家收回拉迪克而终（博斯沃思：伊历769年／1369年前）。' + T_A[1] + '1333年（伊本·白图泰在伊南奇贝伊治下之拉迪克）。')
LAD = add('lad', {'name_en': 'Beylik of Lâdik', 'name_zh': '拉迪克侯国', 'enwiki': 'Beylik of Lâdik', 'wikidata': 'Q717451',
                  'founder_en': 'Inanj Bey', 'founder_zh': '伊南奇贝伊'},
          [SP(1305, 1368, 'enwiki;' + NINJ, LA_EN, LA_ZH, cert='probable', sp='circa', ep='circa')],
          [P(1305, 1335, 'Inanj Bey', '伊南奇贝伊',
             'From the grant of Ladik to Inanj Bey (c. 1305): Ibn Battuta\'s visit (1333), until his death (c. 1335).',
             '自以拉迪克授予伊南奇贝伊（约1305年）起：伊本·白图泰来访（1333年），至其卒（约1335年）止。'),
           P(1335, 1368, 'Murad Arslan and Ishak', '穆拉德·阿尔斯兰与伊沙克',
             'From Murad Arslan\'s accession (c. 1335): Ishak, until the Germiyanids took Ladik back (c. 1368).',
             '自穆拉德·阿尔斯兰即位（约1335年）起：伊沙克，至盖尔米扬家收回拉迪克（约1368年）止。')],
          'enwiki;' + NINJ, TAG[0] + 'S184 C183 (D4 a)')

# --- Beylik of Saruhan (S184 C189)
SR_EN = ('S184 C189. The Sarukhanid beylik of Lydia, centred on Manisa in the Gediz (Hermus) valley, founded by an emir of the Germiyanids. Starts c. 1313, '
         'when Saruhan Bey took Manisa (Magnesia) from the Byzantines (Bosworth: c. 713/1313); with the Aydinids the beylik was a naval power in the Aegean, '
         'at war with the Genoese and the dukes of Naxos. The first span ends in 1390, when Bayezid I annexed it. ' + T_A[0] + '1333 (Ibn Battuta at Manisa '
         'under Saruhan; Kantakouzenos).')
SR_ZH = ('S184 C189。吕底亚之萨鲁汗侯国，以盖迪兹（赫尔穆斯）河谷之马尼萨为中心，由盖尔米扬家之埃米尔所建。约1313年萨鲁汗贝伊自拜占庭手中取马尼萨（马格尼西亚），以此为始（博斯沃思：约伊历713年／1313年）；'
         '与艾丁家同为爱琴海上之海上势力，与热那亚人及纳克索斯诸公交战。第一段于1390年终：巴耶济德一世吞之。' + T_A[1] + '1333年（伊本·白图泰在萨鲁汗治下之马尼萨；坎塔库泽努斯）。')
SAR = add('sar', {'name_en': 'Beylik of Saruhan', 'name_zh': '萨鲁汗侯国', 'enwiki': 'Sarukhanids', 'wikidata': 'Q1968654',
                  'founder_en': 'Saruhan Bey', 'founder_zh': '萨鲁汗贝伊'},
          [SP(1313, 1390, 'enwiki;' + NSAR, SR_EN, SR_ZH, cert='probable', sp='circa'),
           SP(1402, 1410, 'enwiki;' + NSAR, 'After a gap (1390–1402: the Ottoman annexation), Timur restored Orhan, son of Ishak (1402); Khidr Shah returned after '
              '1404. Ends in 1410, when the Ottomans killed Khidr Shah and annexed the beylik (Bosworth: 813/1410; enwiki: 1412); Manisa became the seat of an '
              'Ottoman prince.', '经中断（1390—1402年：奥斯曼吞并）后，帖木儿复立伊沙克之子奥尔汗（1402年）；1404年后希德尔沙复归。1410年奥斯曼人杀希德尔沙并吞其国而终'
              '（博斯沃思：伊历813年／1410年；英文维基：1412年）；马尼萨后为奥斯曼王子之驻地。', tag=False)],
          [P(1313, 1348, 'Saruhan Bey\'s naval emirate', '萨鲁汗贝伊之海上酋长国',
             'From Saruhan\'s conquest of Manisa (c. 1313): fleets against the Genoese and Naxos, alliance with Kantakouzenos, until his death (c. 1348).',
             '自萨鲁汗取马尼萨（约1313年）起：舰队攻热那亚与纳克索斯，与坎塔库泽努斯结盟，至其卒（约1348年）止。'),
           P(1348, 1390, 'Ilyas and Ishak', '伊利亚斯与伊沙克',
             'From Ilyas\'s accession (c. 1348): Ishak\'s Great Mosque of Manisa (1374), the common border with the Ottomans, Khidr Shah, until Bayezid I\'s annexation (1390).',
             '自伊利亚斯即位（约1348年）起：伊沙克建马尼萨大清真寺（1374年），与奥斯曼接壤，希德尔沙，至巴耶济德一世吞并（1390年）止。'),
           P(1402, 1410, 'Orhan and Khidr Shah restored', '奥尔汗与希德尔沙复位',
             'From Timur\'s restoration (1402): Orhan and Khidr Shah in the Ottoman civil war, until the Ottoman annexation (1410).',
             '自帖木儿复立（1402年）起：奥斯曼内战中之奥尔汗与希德尔沙，至奥斯曼吞并（1410年）止。')],
          'enwiki;' + NSAR, TAG[0] + 'S184 C189')

# ------------------------------------------------------------------ 2b. names
NAMES = [(KAR, 'alternative', 'Karamanids', '卡拉曼家', '', '', 'enwiki title; Turkish Karamanoğulları', '英文维基条目名；土耳其语作卡拉曼奥卢拉勒'),
         (KAR, 'historiographic', 'Grand Caraman', '大卡拉曼', '', '', 'The Italian name of the Karamanid ruler in the 15th century (Bosworth)', '15世纪意大利人对卡拉曼君主之称（博斯沃思）'),
         (MEN, 'alternative', 'Menteşeoğulları', '门泰谢奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (ESH, 'alternative', 'Eşrefoğulları', '埃什列夫奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (CAN, 'alternative', 'Isfendiyarids', '伊斯芬迪亚尔家', '', '', 'After Isfendiyar Bey (1385–1440) (Bosworth)', '依伊斯芬迪亚尔贝伊（1385—1440年）之名（博斯沃思）'),
         (CAN, 'alternative', 'Candaroğulları', '詹达尔奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (KRS, 'alternative', 'Karesioğulları', '卡雷西奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (GER, 'alternative', 'Germiyanoğulları', '盖尔米扬奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (HAM, 'alternative', 'Hamidoğulları', '哈米德奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (AYD, 'alternative', 'Aydınoğulları', '艾丁奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (TEK, 'alternative', 'Tekeoğulları', '泰凯奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (SAR, 'alternative', 'Sarukhanids', '萨鲁汗家', '', '', 'enwiki title; Turkish Saruhanoğulları', '英文维基条目名；土耳其语作萨鲁汗奥卢拉勒'),
         (PER, 'alternative', 'Pervâneoğulları', '佩尔瓦内奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (PER, 'alternative', 'Beylik of Sinop', '锡诺普侯国', '', '', 'enwiki', '英文维基'),
         (SAH, 'alternative', 'Sahib Ataids', '萨希卜·阿塔家', '', '', 'enwiki title; Turkish Sâhipataoğulları', '英文维基条目名；土耳其语作萨希帕塔奥卢拉勒'),
         (LAD, 'alternative', 'İnançoğulları', '伊南奇奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (CHO, 'alternative', 'Chobanids', '乔班家', '', '', 'enwiki; Turkish Çobanoğulları', '英文维基；土耳其语作乔班奥卢拉勒')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS (every row against enwiki and Bosworth's list; zhwiki has no dated lists for the beyliks)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.bey', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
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
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def RR(pid, lst, rows, src, cert='probable'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert])"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, 'title.bey', ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 else cert), lst=lst, x_en=xe, x_zh=xz, src=src)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W)
MO, RC = 'monarch', 'rival_claimant'
X, C_ = 'exact', 'circa'
BL = lambda art: (f'enwiki "{art}"; Bosworth', f'英文维基“{art}”；博斯沃思')

# --- Karaman (D1 a)
DEL('R009880', 'Nure Sufi, the founder\'s father, a Sufi shaykh, was not a ruler (Bosworth; enwiki "Karamanids" text); named in the span note')
DEL('R009888', 'merged into R009886: Bosworth gives Ibrahim I one reign c. 1317–1344/49, with other princes of the house governing towns')
DEL('R009894', 'Mehmed II "1398" falls in the Ottoman annexation (1398–1402); his reign from 1402 is R009895')
DEL('R009902', 'Pir Ahmed\'s second row (1475–1483) lies after the end in 1475 (D1 a); Bosworth ends his reign in 1475')
DEL('R009903', 'Turgutoğlu Mahmud (1483–1487) led a revolt after the end (D1 a); named in the span note')
RR(KAR, BL('Karamanids'), [
    ('R009881', 'Karaman Bey', '卡拉曼贝伊', 1256, 1261, MO, C_, X, 'Kerimeddin Karaman; Bosworth c. 654/1256–660/1261; enwiki to 1263', '凯里梅丁·卡拉曼；博斯沃思约伊历654年／1256年至660年／1261年；英文维基作至1263年'),
    ('R009882', 'Mehmed I', '穆罕默德一世', 1261, 1278, MO, X, X, 'Shams al-Din; took Konya for Jimri (1277), executed 1278 (Bosworth)', '谢姆斯丁；为吉姆里取科尼亚（1277年），1278年被处死（博斯沃思）'),
    ('R009883', 'Güneri', '居内里', 1278, 1300, MO, X, X, 'son of Karaman, with his brother Mahmud as subordinate ruler (Bosworth 677/1278)', '卡拉曼之子，其弟马哈茂德为副（博斯沃思：伊历677年／1278年）'),
    ('R009884', 'Mahmud', '马哈茂德', 1300, 1307, MO, X, X, 'Badr al-Din; Bosworth 699–707/1300–1307; enwiki to 1311', '巴德尔丁；博斯沃思：伊历699—707年／1300—1307年；英文维基作至1311年'),
    (None, 'Yakhshi', '亚赫希', 1307, 1317, MO, X, C_, 'son of Mahmud (Bosworth 707/1307–c. 717/1317); enwiki "Yahshi Khan" 1311–1312', '马哈茂德之子（博斯沃思：伊历707年／1307年至约717年／1317年）；英文维基作“亚赫希汗”1311—1312年', 'disputed'),
    ('R009885', 'Musa', '穆萨', 1312, 1318, RC, X, X, 'Haci Sufi Musa: enwiki lists him as bey 1312–1318; Bosworth names only Yakhshi and Ibrahim I as heads of the house', '哈吉·苏菲·穆萨：英文维基列为1312—1318年之贝伊；博斯沃思仅列亚赫希与易卜拉欣一世为家长', 'disputed'),
    ('R009886', 'Ibrahim I', '易卜拉欣一世', 1317, 1344, MO, C_, C_, 'Badr al-Din; vassal of the Mamluks, other princes governing towns (Bosworth); enwiki two reigns 1318–1332, 1340–1349', '巴德尔丁；马穆鲁克之附庸，诸城由宗室分治（博斯沃思）；英文维基作两度在位1318—1332年、1340—1349年'),
    ('R009887', 'Halil', '哈利勒', 1332, 1340, RC, X, X, 'brother of Ibrahim I; enwiki lists him as bey 1332–1340; one of the princes governing towns in Bosworth', '易卜拉欣一世之弟；英文维基列为1332—1340年之贝伊；博斯沃思所谓分治诸城之宗室之一', 'disputed'),
    ('R009889', 'Ahmed', '艾哈迈德', 1344, 1349, MO, C_, X, 'Fakhr al-Din, son of Ibrahim I; between 745/1344 and 750/1349 (Bosworth)', '法赫鲁丁，易卜拉欣一世之子；伊历745年／1344年至750年／1349年间（博斯沃思）'),
    ('R009890', 'Şemseddin', '谢姆斯丁', 1349, 1352, MO, X, X, 'son of Ibrahim I (Bosworth by 750/1349)', '易卜拉欣一世之子（博斯沃思：伊历750年／1349年前）'),
    ('R009891', 'Musa', '穆萨', 1352, 1356, RC, X, X, 'second rule in enwiki (1352–1356); Bosworth has Süleyman from 1352', '英文维基所载第二次在位（1352—1356年）；博斯沃思作1352年起为苏莱曼', 'disputed'),
    ('R009892', 'Süleyman', '苏莱曼', 1352, 1361, MO, X, X, 'son of Halil (Bosworth 753/1352); enwiki 1356–1361', '哈利勒之子（博斯沃思：伊历753年／1352年）；英文维基作1356—1361年'),
    ('R009893', 'Alaeddin Ali', '阿拉丁·阿里', 1361, 1398, MO, X, X, 'son of Halil; executed by Bayezid I (Bosworth 762–800/1361–98)', '哈利勒之子；为巴耶济德一世所杀（博斯沃思：伊历762—800年／1361—1398年）'),
    ('R009895', 'Mehmed II', '穆罕默德二世', 1402, 1419, MO, X, X, 'first reign, restored by Timur (Bosworth 804/1402, 822/1419)', '第一次在位，帖木儿所立（博斯沃思：伊历804年／1402年，822年／1419年）'),
    ('R009896', 'Ali', '阿里', 1419, 1421, MO, X, X, 'Bengi Ali, first reign (Bosworth 822/1419); enwiki 1420–1421', '本吉·阿里，第一次在位（博斯沃思：伊历822年／1419年）；英文维基作1420—1421年'),
    ('R009897', 'Mehmed II', '穆罕默德二世', 1421, 1423, MO, X, X, 'second reign (Bosworth 824/1421)', '第二次在位（博斯沃思：伊历824年／1421年）'),
    (None, 'Ali', '阿里', 1423, 1424, MO, X, X, 'Bengi Ali, second reign (Bosworth 826/1423)', '本吉·阿里，第二次在位（博斯沃思：伊历826年／1423年）'),
    ('R009898', 'Ibrahim II', '易卜拉欣二世', 1424, 1464, MO, X, X, 'Taj al-Din (Bosworth 827/1424, 869/1464); enwiki from 1423', '塔吉丁（博斯沃思：伊历827年／1424年，869年／1464年）；英文维基作1423年起'),
    ('R009899', 'Ishak', '伊沙克', 1464, 1465, MO, X, X, 'son of Ibrahim II, supported by the Aq Qoyunlu', '易卜拉欣二世之子，得白羊王朝支持'),
    ('R009900', 'Pir Ahmed', '皮尔·艾哈迈德', 1465, 1475, MO, X, X, 'son of Ibrahim II, with Ottoman backing at first (Bosworth 870–80/1465–75)', '易卜拉欣二世之子，初得奥斯曼支持（博斯沃思：伊历870—880年／1465—1475年）'),
    ('R009901', 'Kasım', '卡瑟姆', 1466, 1475, RC, X, X, 'brother of Pir Ahmed, rival with Mamluk and Aq Qoyunlu support; an Ottoman vassal in İçel to his death in 1483 (Bosworth); enwiki 1466–1483', '皮尔·艾哈迈德之弟，得马穆鲁克与白羊王朝支持之对立者；其后为奥斯曼附庸据伊切尔至1483年卒（博斯沃思）；英文维基作1466—1483年', 'disputed')],
   'enwiki;' + NKAR)

# --- Menteşe
RR(MEN, BL('Menteshe'), [
    ('R009948', 'Menteşe Bey', '门泰谢贝伊', 1280, 1296, MO, C_, C_, 'Bosworth c. 679/1280 to by 695/1296; enwiki 1261–1282', '博斯沃思：约伊历679年／1280年至695年／1296年前；英文维基作1261—1282年', 'disputed'),
    ('R009949', 'Mesud', '梅苏德', 1296, 1319, MO, C_, C_, 'son of Menteşe; his brother Karaman held Finike (Bosworth); enwiki 1282–1319', '门泰谢之子；其弟卡拉曼据菲尼凯（博斯沃思）；英文维基作1282—1319年'),
    ('R009950', 'Orhan', '奥尔汉', 1319, 1344, MO, C_, C_, 'Shuja al-Din, son of Mesud (Bosworth c. 719/1319, c. 745/1344); enwiki 1320–1341', '舒贾丁，梅苏德之子（博斯沃思：约伊历719年／1319年，约745年／1344年）；英文维基作1320—1341年'),
    ('R009951', 'Ibrahim', '易卜拉欣', 1344, 1360, MO, C_, C_, 'son of Orhan (Bosworth c. 745/1344, c. 761/1360); enwiki 1341–1359', '奥尔汉之子（博斯沃思：约伊历745年／1344年，约761年／1360年）；英文维基作1341—1359年'),
    ('R009952', 'Musa', '穆萨', 1360, 1375, MO, C_, C_, 'son of Ibrahim, co-ruler of the divided beylik, d. by 777/1375 (Bosworth)', '易卜拉欣之子，分治之侯国之共治者，卒于伊历777年／1375年前（博斯沃思）'),
    ('R009953', 'Mehmed', '穆罕默德', 1360, 1391, MO, C_, C_, 'son of Ibrahim, co-ruler (Bosworth); father of Ilyas; enwiki "Gıyaseddin Mehmed" 1359–1390', '易卜拉欣之子，共治者（博斯沃思）；伊利亚斯之父；英文维基作“吉亚塞丁·穆罕默德”1359—1390年', 'disputed'),
    ('R009954', 'Ahmed', '艾哈迈德', 1360, 1391, MO, C_, X, 'Taj al-Din, son of Ibrahim, co-ruler, d. 793/1391 (Bosworth)', '塔吉丁，易卜拉欣之子，共治者，卒于伊历793年／1391年（博斯沃思）'),
    ('R009955', 'Ilyas', '伊利亚斯', 1402, 1421, MO, X, X, 'Muzaffar al-Din, son of Mehmed, restored by Timur; his sons ruled 1421–1424 (Bosworth); enwiki to 1424', '穆扎法尔丁，穆罕默德之子，帖木儿所立；其诸子1421—1424年在位（博斯沃思）；英文维基作至1424年')],
   'enwiki;' + NMEN)

# --- Eshref
RR(ESH, BL('Eshrefids'), [
    ('R010236', 'Süleyman I', '苏莱曼一世', 1280, 1302, MO, C_, X, 'Sayf al-Din, son of Eshref; regent in Konya 684/1285, d. 702/1302 (Bosworth)', '赛福丁，埃什列夫之子；伊历684年／1285年为科尼亚摄政，卒于702年／1302年（博斯沃思）'),
    ('R010237', 'Mehmed', '穆罕默德', 1302, 1320, MO, X, X, 'Mubariz al-Din (Bosworth 702/1302)', '穆巴里兹丁（博斯沃思：伊历702年／1302年）'),
    ('R010238', 'Süleyman II', '苏莱曼二世', 1320, 1326, MO, X, X, 'killed by Timurtash at Beyşehir (Bosworth 720–6/1320–6)', '于贝伊谢希尔为帖木儿塔什所杀（博斯沃思：伊历720—726年／1320—1326年）')],
   'enwiki;' + NESH)

# --- Candar (D2 a)
RR(CAN, BL('Candar dynasty'), [
    ('R010291', 'Şemseddin Yaman Candar', '谢姆塞丁·亚曼·詹达尔', 1292, 1309, MO, C_, C_, 'Bosworth 691/1292 to c. 708/1308; enwiki c. 1291–1309', '博斯沃思：伊历691年／1292年至约708年／1308年；英文维基作约1291—1309年'),
    ('R010292', 'Süleyman I', '苏莱曼一世', 1309, 1339, MO, C_, C_, 'Shuja al-Din, son of Yaman; took Kastamonu from the Chobanids and inherited Sinop (1322)', '舒贾丁，亚曼之子；自乔班家取卡斯塔莫努并继得锡诺普（1322年）'),
    ('R010293', 'Ibrahim I', '易卜拉欣一世', 1339, 1345, MO, C_, X, 'Ghiyath al-Din, son of Süleyman I, after a struggle with his brother Ali (enwiki; Bosworth c. 740/1340)', '吉亚塞丁，苏莱曼一世之子，与其弟阿里相争后即位（英文维基；博斯沃思：约伊历740年／1340年）'),
    ('R010294', 'Adil', '阿迪勒', 1345, 1361, MO, X, C_, 'son of Yakub son of Yaman (Bosworth 746/1345, c. 762/1361); enwiki 1346–1361', '亚曼之孙、雅库布之子（博斯沃思：伊历746年／1345年，约762年／1361年）；英文维基作1346—1361年'),
    ('R010295', 'Kötürüm Bayezid', '残疾者巴耶济德', 1361, 1385, MO, C_, X, 'Jalal al-Din; from 1384 at Sinop only (Bosworth); enwiki 1361–1383', '杰拉勒丁；1384年起仅据锡诺普（博斯沃思）；英文维基作1361—1383年'),
    ('R010296', 'Süleyman II', '苏莱曼二世', 1384, 1392, MO, X, X, 'son of Bayezid, ruler in Kastamonu (Bosworth 786/1384) until Bayezid I took the town and killed him; enwiki 1384–1385', '巴耶济德之子，据卡斯塔莫努（博斯沃思：伊历786年／1384年），至巴耶济德一世取城杀之；英文维基作1384—1385年', 'disputed'),
    ('R010297', 'Isfendiyar', '伊斯芬迪亚尔', 1385, 1440, MO, X, X, 'Mubariz al-Din, son of Bayezid; at Sinop from 1385, an Ottoman tributary 1392–1402, restored to Kastamonu by Timur (Bosworth)', '穆巴里兹丁，巴耶济德之子；1385年起据锡诺普，1392—1402年为奥斯曼纳贡者，帖木儿复其于卡斯塔莫努（博斯沃思）'),
    ('R010298', 'Ibrahim II', '易卜拉欣二世', 1440, 1443, MO, X, X, 'Taj al-Din, son of Isfendiyar', '塔吉丁，伊斯芬迪亚尔之子'),
    ('R010299', 'Ismail', '伊斯玛仪', 1443, 1461, MO, X, X, 'Kamal al-Din, son of Ibrahim II; surrendered Sinop to Mehmed II', '凯末尔丁，易卜拉欣二世之子；以锡诺普降穆罕默德二世'),
    ('R010300', 'Kızıl Ahmed', '克孜勒·艾哈迈德', 1461, 1461, MO, X, X, 'son of Ibrahim II, installed by Mehmed II against Ismail; enwiki three months; Bosworth 865–6/1461–2', '易卜拉欣二世之子，穆罕默德二世立之以抗伊斯玛仪；英文维基作三个月；博斯沃思：伊历865—866年／1461—1462年', 'disputed')],
   'enwiki;' + NCAN)

# --- Karasi
RR(KRS, BL('Karasids'), [
    ('R012972', 'Karasi Bey', '卡拉西贝伊', 1297, 1328, MO, C_, C_, 'son of Kalam; died before 1328 (enwiki)', '卡拉姆之子；卒于1328年前（英文维基）', 'disputed'),
    ('R012973', 'Demir Khan', '德米尔汗', 1328, 1335, MO, C_, C_, 'at Balıkesir; treaty with Andronikos III (1328), met Ibn Battuta (1333); Bosworth c. 730/1330', '据巴勒克埃西尔；与安德罗尼卡三世立约（1328年），见伊本·白图泰（1333年）；博斯沃思作约伊历730年／1330年', 'disputed'),
    ('R012974', 'Yakhshi Khan', '亚赫希汗', 1328, 1341, MO, C_, C_, 'at Bergama, beside Demir Khan (Bosworth); named in the Byzantine sources to 1341', '据贝尔加马，与德米尔汗并立（博斯沃思）；拜占庭史料记至1341年', 'disputed'),
    (None, 'Ajlan Bey', '阿吉兰贝伊', '', 1335, MO, 'unknown', C_, 'son of Karasi in Aşıkpaşazade, d. c. 735/1335 (Bosworth); his sons\' dispute let Orhan in', '阿舍克帕夏扎德称其为卡拉西之子，约伊历735年／1335年卒（博斯沃思）；其诸子之争使奥尔汗得入', 'disputed')],
   'enwiki;' + NKRS)

# --- Germiyan
RR(GER, BL('Germiyanids'), [
    ('R013036', 'Yakub I', '雅库布一世', 1300, 1340, MO, C_, C_, 'son of Karim al-Din Ali Shir; by 699/1299 (Bosworth); his last letters to the Mamluks 1340 (enwiki)', '凯里梅丁·阿里·希尔之子；伊历699年／1299年前（博斯沃思）；其致马穆鲁克之最后书信在1340年（英文维基）'),
    ('R013037', 'Mehmed Chakhshadan', '穆罕默德·恰赫沙丹', 1340, 1361, MO, C_, C_, 'son of Yakub I (Bosworth after 727/1327)', '雅库布一世之子（博斯沃思：伊历727年／1327年后）'),
    ('R013038', 'Süleyman Shah', '苏莱曼沙', 1361, 1387, MO, C_, X, 'son of Mehmed; gave his daughter and Kütahya as dowry to Bayezid (Bosworth by 764/1363)', '穆罕默德之子；以其女及屈塔希亚为嫁妆予巴耶济德（博斯沃思：伊历764年／1363年前）'),
    ('R013039', 'Yakub II', '雅库布二世', 1387, 1390, MO, X, X, 'first reign; imprisoned by Bayezid I (Bosworth 789–92/1387–90)', '第一次在位；为巴耶济德一世所囚（博斯沃思：伊历789—792年／1387—1390年）'),
    ('R013040', 'Yakub II', '雅库布二世', 1402, 1411, MO, X, X, 'second reign, restored by Timur', '第二次在位，帖木儿所立'),
    ('R013041', 'Yakub II', '雅库布二世', 1413, 1429, MO, X, X, 'third reign, as an Ottoman vassal (Bosworth 816–32/1413–28); died 1429 (enwiki)', '第三次在位，为奥斯曼附庸（博斯沃思：伊历816—832年／1413—1428年）；1429年卒（英文维基）')],
   'enwiki;' + NGER)

# --- Hamid
RR(HAM, BL('Hamidids'), [
    ('R013049', 'Felek al-Din Dündar', '费莱克丁·顿达尔', 1301, 1324, MO, C_, X, 'son of Ilyas son of Hamid; killed by Timurtash', '哈米德之孙、伊利亚斯之子；为帖木儿塔什所杀'),
    ('R013050', 'Khidr', '希德尔', 1327, 1328, MO, X, X, 'son of Dündar (Bosworth 728/1327)', '顿达尔之子（博斯沃思：伊历728年／1327年）'),
    ('R013051', 'Najm al-Din Ishak', '纳吉姆丁·伊沙克', 1328, 1344, MO, X, C_, 'son of Dündar', '顿达尔之子'),
    ('R013052', 'Muzaffar al-Din Mustafa', '穆扎法尔丁·穆斯塔法', 1344, '', MO, C_, 'unknown', 'grandson of Dündar (Bosworth by 745/1344); end of reign unknown', '顿达尔之孙（博斯沃思：伊历745年／1344年前）；终年不详'),
    ('R013053', 'Husam al-Din Ilyas', '胡萨姆丁·伊利亚斯', '', 1374, MO, 'unknown', C_, 'son of Mustafa; start unknown (Bosworth "?")', '穆斯塔法之子；始年不详（博斯沃思作“？”）'),
    ('R013054', 'Kamal al-Din Husayn', '凯末尔丁·侯赛因', 1374, 1391, MO, C_, C_, 'son of Ilyas; sold towns to Murad I (Bosworth c. 776–93/1374–91)', '伊利亚斯之子；售诸城予穆拉德一世（博斯沃思：约伊历776—793年／1374—1391年）')],
   'enwiki;' + NHAM)

# --- Aydın
RR(AYD, BL('Aydinids'), [
    ('R013055', 'Mehmed Bey', '穆罕默德贝伊', 1308, 1334, MO, X, X, 'Mubariz al-Din Gazi, formerly a Germiyanid commander', '穆巴里兹丁·加齐，原为盖尔米扬家将领', 'probable'),
    ('R013056', 'Umur Bey', '乌穆尔贝伊', 1334, 1348, MO, X, X, 'Baha al-Din Gazi, son of Mehmed; killed at Smyrna', '巴哈丁·加齐，穆罕默德之子；战死于士麦那'),
    ('R013057', 'Khidr', '希德尔', 1348, 1360, MO, X, C_, 'son of Mehmed (Bosworth 749/1348)', '穆罕默德之子（博斯沃思：伊历749年／1348年）'),
    ('R013058', 'Isa', '伊萨', 1360, 1390, MO, C_, X, 'son of Mehmed (Bosworth c. 761–92/1360–90)', '穆罕默德之子（博斯沃思：约伊历761—792年／1360—1390年）'),
    ('R013059', 'Musa', '穆萨', 1402, 1403, MO, X, X, 'son of Isa, restored by Timur (enwiki; not in Bosworth\'s list)', '伊萨之子，帖木儿所立（英文维基；博斯沃思之列表未载）', 'disputed'),
    ('R013060', 'Umur II', '乌穆尔二世', 1403, 1405, MO, X, X, 'son of Isa (Bosworth 805/1403)', '伊萨之子（博斯沃思：伊历805年／1403年）'),
    ('R013061', 'Junayd', '居奈德', 1405, 1426, MO, X, X, 'son of Ibrahim Bahadur son of Mehmed; killed by Murad II (Bosworth 808–29/1405–26)', '穆罕默德之孙、易卜拉欣·巴哈杜尔之子；为穆拉德二世所杀（博斯沃思：伊历808—829年／1405—1426年）')],
   'enwiki;' + NAYD)

# --- Teke
RR(TEK, BL('Beylik of Teke'), [
    ('R013124', 'Yunus', '尤努斯', 1321, '', MO, X, 'unknown', 'son of Ilyas son of Hamid (Bosworth 721/1321); end unknown', '哈米德之孙、伊利亚斯之子（博斯沃思：伊历721年／1321年）；终年不详'),
    ('R013125', 'Mahmud', '马哈茂德', '', 1324, MO, 'unknown', X, 'son of Yunus, killed by Timurtash (Bosworth d. 724/1324)', '尤努斯之子，为帖木儿塔什所杀（博斯沃思：卒于伊历724年／1324年）'),
    ('R013126', 'Khidr', '希德尔', 1327, '', MO, X, 'unknown', 'Sinan al-Din, son of Yunus (Bosworth 727/1327); end unknown', '锡南丁，尤努斯之子（博斯沃思：伊历727年／1327年）；终年不详'),
    (None, 'Dadı Bey', '达德贝伊', '', 1372, MO, 'unknown', C_, 'in enwiki only (to c. 1372); not in Bosworth\'s list', '仅见于英文维基（至约1372年）；博斯沃思之列表未载', 'disputed'),
    ('R013127', 'Mehmed', '穆罕默德', 1372, 1378, MO, C_, C_, 'Mubariz al-Din, son of Mahmud; by 774/1372, d. after 779/1378 (Bosworth)', '穆巴里兹丁，马哈茂德之子；伊历774年／1372年前在位，卒于779年／1378年后（博斯沃思）'),
    ('R013128', 'Osman Çelebi', '奥斯曼·切莱比', 1378, 1391, MO, C_, C_, 'son of Mehmed, first reign (start "?" in Bosworth)', '穆罕默德之子，第一次在位（博斯沃思始年作“？”）', 'disputed'),
    ('R013129', 'Osman Çelebi', '奥斯曼·切莱比', 1402, 1423, MO, X, X, 'second reign, restored by Timur; killed by the Ottomans (Bosworth 805–26/1402–23)', '第二次在位，帖木儿所立；为奥斯曼人所杀（博斯沃思：伊历805—826年／1402—1423年）')],
   'enwiki;' + NHAM)

# --- Saruhan
RR(SAR, BL('Sarukhanids'), [
    (None, 'Saruhan Bey', '萨鲁汗贝伊', 1313, 1348, MO, C_, C_, 'son of Alpagi; d. after 749/1348 (Bosworth); enwiki 1313–1346', '阿尔帕吉之子；卒于伊历749年／1348年后（博斯沃思）；英文维基作1313—1346年'),
    (None, 'Ilyas', '伊利亚斯', 1348, 1357, MO, C_, C_, 'Fakhr al-Din, son of Saruhan (Bosworth c. 749/1348, Ishaq by 758/1357); enwiki 1346–1362', '法赫鲁丁，萨鲁汗之子（博斯沃思：约伊历749年／1348年，伊沙克于758年／1357年前继立）；英文维基作1346—1362年', 'disputed'),
    (None, 'Ishak', '伊沙克', 1357, 1388, MO, C_, C_, 'Muzaffar al-Din, son of Ilyas; built the Great Mosque of Manisa (1374); enwiki 1362–1388', '穆扎法尔丁，伊利亚斯之子；建马尼萨大清真寺（1374年）；英文维基作1362—1388年'),
    (None, 'Khidr Shah', '希德尔沙', 1388, 1390, MO, C_, X, 'son of Ishak, first reign (Bosworth c. 790–2/1388–90)', '伊沙克之子，第一次在位（博斯沃思：约伊历790—792年／1388—1390年）'),
    (None, 'Orhan', '奥尔汗', 1402, 1404, MO, X, C_, 'son of Ishak, restored by Timur (Bosworth 805/1402)', '伊沙克之子，帖木儿所立（博斯沃思：伊历805年／1402年）'),
    (None, 'Khidr Shah', '希德尔沙', 1404, 1410, MO, C_, X, 'second reign, killed by the Ottomans (Bosworth after 807–13/1404–10; enwiki to 1410, Orhan again to 1412)', '第二次在位，为奥斯曼人所杀（博斯沃思：伊历807—813年／1404—1410年后；英文维基作至1410年，奥尔汗复位至1412年）')],
   'enwiki;' + NSAR)

# --- Pervâne
RR(PER, BL('Pervâneoğlu'), [
    (None, 'Mehmed', '穆罕默德', 1277, 1297, MO, X, X, 'Mu\'in al-Din, son of the pervane Süleyman (Bosworth 676/1277)', '穆伊努丁，佩尔瓦内苏莱曼之子（博斯沃思：伊历676年／1277年）'),
    (None, 'Mesud', '梅苏德', 1297, 1300, MO, X, X, 'Muhadhdhib al-Din, son of Mehmed (Bosworth 696/1297)', '穆哈兹兹卜丁，穆罕默德之子（博斯沃思：伊历696年／1297年）'),
    (None, 'Gazi Çelebi', '加齐·切莱比', 1300, 1322, MO, X, X, 'son of Mesud; died without a male heir (Bosworth 700–22/1301–22)', '梅苏德之子；无男嗣而卒（博斯沃思：伊历700—722年／1301—1322年）')],
   'enwiki;' + NPER)

# --- Sahib Ata
RR(SAH, BL('Sahib Ataids'), [
    (None, 'Taceddin Hüseyin', '塔杰丁·侯赛因', 1275, 1277, MO, C_, X, 'son of the vizier Sahib Ata, co-ruler with his brother Hasan (enwiki)', '维齐尔萨希卜·阿塔之子，与其弟哈桑共治（英文维基）', 'disputed'),
    (None, 'Nusreddin Hasan', '努斯雷丁·哈桑', 1275, 1277, MO, C_, X, 'son of the vizier Sahib Ata, co-ruler (enwiki)', '维齐尔萨希卜·阿塔之子，共治者（英文维基）', 'disputed'),
    (None, 'Şemseddin Mehmed', '谢姆塞丁·穆罕默德', 1277, 1287, MO, X, X, 'son of Hasan (Bosworth after 676/1277)', '哈桑之子（博斯沃思：伊历676年／1277年后）'),
    (None, 'Nusreddin Ahmed', '努斯雷丁·艾哈迈德', 1287, 1341, MO, X, C_, 'son of Mehmed (Bosworth 686–c. 742/1287–c. 1341)', '穆罕默德之子（博斯沃思：伊历686年至约742年／1287年至约1341年）')],
   'enwiki;' + NSAH)

# --- Lâdik (D4 a)
RR(LAD, BL('Beylik of Lâdik'), [
    (None, 'Inanj Bey', '伊南奇贝伊', 1305, 1335, MO, C_, C_, 'Shuja al-Din, son of Ali Beg; ruling in 714/1314, d. after 734/1334 (Bosworth); enwiki 1305–1335', '舒贾丁，阿里贝伊之子；伊历714年／1314年在位，卒于734年／1334年后（博斯沃思）；英文维基作1305—1335年'),
    (None, 'Murad Arslan', '穆拉德·阿尔斯兰', 1335, 1362, MO, C_, C_, 'son of Inanj (Bosworth c. 735/1335); enwiki 1335–1362', '伊南奇之子（博斯沃思：约伊历735年／1335年）；英文维基作1335—1362年'),
    (None, 'Ishak Bey', '伊沙克贝伊', 1362, 1368, MO, C_, C_, 'son of Murad Arslan (Bosworth by 1360–by 1369); enwiki 1362–1368', '穆拉德·阿尔斯兰之子（博斯沃思：1360年前至1369年前）；英文维基作1362—1368年')],
   'enwiki;' + NINJ)

# --- Çoban (D3 a)
RR(CHO, BL('Chobanids (beylik)'), [
    (None, 'Yülük Arslan', '尤吕克·阿尔斯兰', 1280, 1292, MO, C_, X, 'Muzaffar al-Din, son of Alp Yürek (Bosworth before 679/1280; enwiki "Yavlak Arslan" 1280–1292); fell before Kastamonu', '穆扎法尔丁，阿尔普·于雷克之子（博斯沃思：伊历679年／1280年前；英文维基作“亚夫拉克·阿尔斯兰”1280—1292年）；战死于卡斯塔莫努城下', 'disputed', ),
    (None, 'Mahmud', '马哈茂德', 1292, 1309, MO, X, C_, 'Nasir al-Din, son of Yülük Arslan (Bosworth 691–c. 709/1292–c. 1309)', '纳西尔丁，尤吕克·阿尔斯兰之子（博斯沃思：伊历691年至约709年／1292年至约1309年）')],
   'enwiki;' + NCHO)
assert {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA and r['source'] == ''} == set(), 'unchecked legacy ruler rows left'

# ------------------------------------------------------------------ 4. attributes (§7)
for pid in LEGA:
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
def S(pid, gov, caps, rel, lang, eth):
    s_, e_ = whole(pid)
    att_rng(pid, 'government_type', ABS, '', s_, e_, 'true', gov[0], gov[1])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            att_rng(pid, attr, v, role, s_, e_, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
SUN = ('rel.sunni_islam', 'Sunni Islam (Hanafi), with dervish orders at court', '逊尼派伊斯兰教（哈奈斐派），宫廷有苏菲教团')
TRK = ('lang.ottoman_turkish', 'Old Anatolian Turkish, of the court poets and the first Turkish prose', '古安纳托利亚突厥语，宫廷诗人与最早突厥语散文之语言')
PRS = ('lang.persian', 'Persian, of the chancery and inscriptions', '波斯语，文书与铭文之语言', 'probable')
TKM = lambda en, zh, c='probable': ('eth.turkoman', en, zh, c)
BEY = ('Hereditary rule of the bey with his kinsmen and the Turkmen march warriors', '贝伊与其宗族及突厥曼边疆战士之世袭统治')
S(KAR, ('Hereditary rule of the Karamanid bey (sultan in his own usage) with princes of the house in the towns', '卡拉曼贝伊（自称苏丹）之世袭统治，宗室分治诸城'),
  [('place.larende', 0, 0, 'Larende (Karaman)', '拉伦德（卡拉曼）'), ('place.konya', 1320, 1468, 'Konya, held from the 1310s (lost at times)', '科尼亚，1310年代起据有（时有失守）', 'secondary', 'probable')],
  [SUN], [TRK, PRS], [TKM('The Karamanid house, Turkmen of the Afshar or Salur', '卡拉曼家族，阿夫沙尔或萨鲁尔部之突厥曼人', 'disputed')])
S(MEN, BEY, [('place.milas', 0, 0, 'Milas and Peçin', '米拉斯与佩钦')], [SUN], [TRK, PRS], [TKM('The Menteşe house', '门泰谢家族')])
S(ESH, BEY, [('place.beysehir', 0, 0, 'Beyşehir', '贝伊谢希尔')], [SUN], [PRS, TRK], [TKM('The Eshrefid house', '埃什列夫家族')])
S(CAN, BEY, [('place.kastamonu', 0, 1392, 'Kastamonu', '卡斯塔莫努'), ('place.sinope', 1385, 1461, 'Sinop (the seat of Isfendiyar from 1385)', '锡诺普（1385年起伊斯芬迪亚尔之驻地）', 'seat', 'probable'),
             ('place.kastamonu', 1402, 1461, 'Kastamonu, restored by Timur', '卡斯塔莫努，帖木儿所复', 'secondary', 'probable')],
  [SUN], [TRK, PRS], [TKM('The Candarid house', '詹达尔家族')])
S(KRS, BEY, [('place.balkesir', 0, 0, 'Balıkesir', '巴勒克埃西尔'), ('place.pergamon', 1328, 1346, 'Bergama, seat of Yakhshi Khan', '贝尔加马，亚赫希汗之驻地', 'secondary', 'probable')],
  [SUN], [TRK], [TKM('The Karasid house', '卡拉斯家族')])
S(GER, BEY, [('place.kutahya', 0, 0, 'Kütahya', '屈塔希亚')], [SUN], [TRK, PRS], [TKM('The Germiyan tribe and house (said by later Ottoman writers to be of Tatar origin)', '盖尔米扬部及其家族（后世奥斯曼史家称出自鞑靼）', 'disputed')])
S(HAM, BEY, [('place.egirdir', 0, 0, 'Eğirdir', '埃尔迪尔')], [SUN], [PRS, TRK], [TKM('The Hamidid house', '哈米德家族')])
S(AYD, BEY, [('place.birgi', 0, 1348, 'Birgi', '比尔吉'), ('place.ayaslug', 1348, 0, 'Ayasluğ (Ephesus)', '艾亚斯鲁格（以弗所）', 'seat', 'probable')],
  [SUN], [TRK, PRS], [TKM('The Aydinid house', '艾丁家族')])
S(TEK, BEY, [('place.antalya', 0, 0, 'Antalya (in Cypriot hands 1361–1373)', '安塔利亚（1361—1373年属塞浦路斯）')], [SUN], [TRK, PRS], [TKM('The Hamidid house of Teke', '泰凯之哈米德家族')])
S(SAR, BEY, [('place.manisa', 0, 0, 'Manisa', '马尼萨')], [SUN], [TRK, PRS], [TKM('The Sarukhanid house (of Oghuz or Kipchak origin)', '萨鲁汗家族（出自乌古斯或钦察）', 'disputed')])
S(PER, ('Hereditary rule of the pervane\'s descendants over Sinop and their domains', '佩尔瓦内后裔对锡诺普及其领地之世袭统治'), [('place.sinope', 0, 0, 'Sinop', '锡诺普')],
  [SUN], [PRS, TRK], [('eth.persian', 'The Pervâne house, of Persian (Daylami) origin', '佩尔瓦内家族，出自波斯（德莱木）', 'probable')])
S(SAH, ('Hereditary rule of the vizier\'s descendants over Karahisar', '维齐尔后裔对卡拉希萨尔之世袭统治'), [('place.afyonkarahisar', 0, 0, 'Karahisar-i Sahib', '萨希卜卡拉希萨尔')],
  [SUN], [PRS, TRK], [])
S(LAD, BEY, [('place.denizli', 0, 0, 'Ladik (Denizli)', '拉迪克（代尼兹利）')], [SUN], [TRK], [TKM('The Inanj house, kinsmen of the Germiyanids', '伊南奇家族，盖尔米扬家之亲族')])
S(CHO, BEY, [('place.kastamonu', 0, 0, 'Kastamonu', '卡斯塔莫努')], [SUN], [PRS, TRK], [TKM('The Chobanid house of the Kayı Oghuz', '乌古斯卡伊部之乔班家族')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; about 8–10 people per km², as for the other beyliks).', '人口：估计（数量级；约每平方公里八至十人，与其他诸侯国同）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
MEAS = {
    KAR: [G(27.7, 1305, 0.24, 'Beylik of Karaman', '1305–1313', 'The Taurus lands before Konya.', '取科尼亚前之托罗斯山地。'),
          G(99.4, 1340, 0.82, 'Beylik of Karaman', '1333–1343'), G(100.3, 1370, 0.86, 'Beylik of Karaman', '1363–1384'),
          G(99.8, 1404, 0.78, 'Beylik of Karaman', '1402–1406'), G(100.2, 1440, 0.91, 'Beylik of Karaman', '1429–1462')],
    MEN: [E(12, 1300, 0.104, 'Caria round Milas (Cliopatria "Beylik of Menteshe": 5.9 thousand km², the Milas district only).', '米拉斯周边之卡里亚（Cliopatria“门泰谢侯国”五千九百平方公里，仅米拉斯一带）。'),
          E(20, 1340, 0.183, 'Caria from Milas to Finike.', '自米拉斯至菲尼凯之卡里亚。'), E(18, 1370, 0.163, 'Caria, divided among three brothers.', '三兄弟分治之卡里亚。'),
          E(15, 1410, 0.142, 'Caria under Ilyas.', '伊利亚斯治下之卡里亚。')],
    ESH: [G(13.3, 1300, 0.12, 'Eshrefids', '1305–1313', 'The first snapshot (1305) used for the late 1290s.', '以首个快照（1305年）代表1290年代末。'), G(13.2, 1320, 0.13, 'Eshrefids', '1314–1325')],
    CAN: [E(27, 1320, 0.24, 'Kastamonu and Eflani (Cliopatria "Kastamonu" 20 thousand km² and "Beylik of Isfendiyar" 7.2 thousand km², 1314–1332).', '卡斯塔莫努与埃夫拉尼（Cliopatria“卡斯塔莫努”二万平方公里与“伊斯芬迪亚尔侯国”七千二百平方公里，1314—1332年）。'),
          G(48.8, 1350, 0.45, 'Beylik of Isfendiyar', '1344–1362'), E(30, 1395, 0.27, 'Sinop and the coast after the loss of Kastamonu (Cliopatria 49 thousand km² throughout).', '失卡斯塔莫努后之锡诺普与沿海（Cliopatria全程四万九千平方公里）。'),
          G(49.1, 1404, 0.41, 'Beylik of Isfendiyar', '1402–1406')],
    KRS: [G(17.6, 1310, 0.15, 'Beylik of Karasi', '1305–1313'), G(30.2, 1335, 0.26, 'Beylik of Karasi', '1333–1343')],
    GER: [G(33.9, 1335, 0.38, 'Germiyanids', '1333–1343'),
          E(45, 1365, 0.42, 'Kütahya and Phrygia (Cliopatria\'s 212 thousand km² for 1344–1374 takes in the neighbouring beyliks).', '屈塔希亚与弗里吉亚（Cliopatria 1344—1374年之二十一万二千平方公里含邻近诸侯国）。'),
          E(35, 1405, 0.33, 'Kütahya and its district (Cliopatria 91 thousand km² for 1407–1414, too large).', '屈塔希亚及其地区（Cliopatria 1407—1414年九万一千平方公里，偏大）。'),
          E(30, 1420, 0.29, 'Kütahya and its district under Ottoman suzerainty.', '奥斯曼宗主下之屈塔希亚及其地区。')],
    HAM: [G(57.6, 1310, 0.4, 'Beylik of Hamid', '1305–1325', 'The polygon includes the Teke lands round Antalya.', '此多边形含安塔利亚周边之泰凯领地。'),
          G(19.7, 1340, 0.17, 'Beylik of Hamid', '1333–1343'), E(12, 1380, 0.112, 'Eğirdir and the lakes after the sales to Murad I.', '售地予穆拉德一世后之埃尔迪尔与湖区。')],
    AYD: [E(15, 1320, 0.146, 'the Kaystros valley and Ephesus (Cliopatria "Beylik of Aydin": 8 thousand km², too small).', '凯斯特河谷与以弗所（Cliopatria“艾丁侯国”八千平方公里，偏小）。'),
          E(25, 1340, 0.243, 'the lower Menderes, Ephesus and Smyrna.', '下门德雷斯、以弗所与士麦那。'), E(20, 1360, 0.194, 'the lower Menderes and Ephesus.', '下门德雷斯与以弗所。'),
          E(18, 1410, 0.168, 'Aydın under Junayd.', '居奈德治下之艾丁。')],
    TEK: [E(25, 1322, 0.208, 'Antalya and its hinterland (before Cliopatria\'s first snapshot, 1326).', '安塔利亚及其腹地（早于Cliopatria首个快照1326年）。'),
          G(30.8, 1330, 0.25, 'Beylik of Teke', '1326–1332'), G(29.6, 1365, 0.22, 'Beylik of Teke', '1363–1374', 'Antalya in Cypriot hands.', '安塔利亚在塞浦路斯之手。'),
          G(30.7, 1410, 0.23, 'Beylik of Teke', '1375–1421')],
    SAR: [G(14.4, 1320, 0.2, 'Beylik of Saruhan', '1314–1325'), G(14.6, 1350, 0.22, 'Beylik of Saruhan', '1344–1406'), G(14.6, 1407, 0.19, 'Beylik of Saruhan', '1407–1414')],
    PER: [E(10, 1290, 0.083, 'Sinop and the domains round Tokat.', '锡诺普及托卡特一带之领地。'), G(13.6, 1310, 0.1, 'Beylik of Sinop', '1305–1325')],
    SAH: [E(6, 1280, 0.058, 'Karahisar with Kütahya and Akşehir.', '卡拉希萨尔兼屈塔希亚与阿克谢希尔。'), E(4, 1300, 0.04, 'Karahisar and its district.', '卡拉希萨尔及其地区。')],
    LAD: [E(5, 1320, 0.048, 'Ladik and the Lycus valley.', '拉迪克与吕科斯河谷。'), E(6, 1350, 0.054, 'Ladik and the Lycus valley.', '拉迪克与吕科斯河谷。')],
    CHO: [E(15, 1285, 0.124, 'Kastamonu and its march.', '卡斯塔莫努及其边区。'), E(12, 1300, 0.097, 'Kastamonu and its march.', '卡斯塔莫努及其边区。')]}
GRADED = LEGA + [SAH, PER, CHO, LAD, SAR]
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

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
ev('Karamanid capture of Konya', '卡拉曼家取科尼亚', 'evt.invasion', 1277, 1277, [(KAR, 'party', '')],
   'Mehmed I of Karaman took Konya (May 1277) and enthroned the pretender Jimri; the Ilkhanid and Seljuk army drove them out and Mehmed was killed (1278).',
   '卡拉曼之穆罕默德一世取科尼亚（1277年5月），立僭位者吉姆里；伊儿汗与塞尔柱军逐之，穆罕默德遇害（1278年）。', src='enwiki;' + NKAR, place_id='place.konya')
ev('Yaman Candar takes Kastamonu', '亚曼·詹达尔取卡斯塔莫努', 'evt.invasion', 1292, 1292, [(CAN, 'party', 'start'), (CHO, 'affected', 'phase')],
   'After Yülük Arslan fell in battle before Kastamonu, the Ilkhanid–Seljuk regime gave the region to Şemseddin Yaman Candar.', '尤吕克·阿尔斯兰战死于卡斯塔莫努城下后，伊儿汗—塞尔柱政权以其地授予谢姆塞丁·亚曼·詹达尔。',
   src='enwiki;' + NCAN, place_id='place.kastamonu', certainty='disputed')
ev('Candarid conquest of Kastamonu', '詹达尔家取卡斯塔莫努', 'evt.invasion', 1309, 1309, [(CAN, 'party', ''), (CHO, 'affected', 'end')],
   'Süleyman, son of Yaman Candar, took Kastamonu from the Chobanid Mahmud.', '亚曼·詹达尔之子苏莱曼自乔班家之马哈茂德手中取卡斯塔莫努。', src='enwiki;' + NCHO, place_id='place.kastamonu',
   start_precision='circa', end_precision='circa')
ev('Timurtash\'s campaign against the beyliks', '帖木儿塔什征讨诸侯国', 'evt.invasion', 1324, 1326, [(HAM, 'affected', 'end'), (TEK, 'affected', 'end'), (ESH, 'affected', 'end'), (ILK, 'party', '')],
   'The Ilkhanid governor of Anatolia, Timurtash son of Chupan, killed Dündar of Hamid and Mahmud of Teke (1324) and Süleyman II of Eshref (1326); he fled to Egypt in 1327.',
   '伊儿汗之安纳托利亚总督、出班之子帖木儿塔什杀哈米德之顿达尔与泰凯之马哈茂德（1324年）及埃什列夫之苏莱曼二世（1326年）；1327年逃往埃及。', src='enwiki;' + NHAM)
ev('Smyrniote crusade', '士麦那十字军', 'evt.siege', 1344, 1344, [(AYD, 'affected', '')],
   'A league of the Pope, Venice, Cyprus and the Hospitallers took the harbour castle of Smyrna from Umur Bey (October 1344); Umur was killed attacking it (1348).',
   '教皇、威尼斯、塞浦路斯与医院骑士团之同盟自乌穆尔贝伊手中取士麦那港堡（1344年10月）；乌穆尔攻之战死（1348年）。', src='enwiki;' + NAYD, place_id='place.smyrna')
ev('Ottoman annexation of Karasi', '奥斯曼吞并卡拉斯', 'evt.annexation', 1345, 1346, [(KRS, 'affected', 'end'), (OTT, 'party', '')],
   'Orhan took Balıkesir and Bergama during a succession dispute among Ajlan\'s sons; the dates in the sources range from 1335 to 1348/49.', '奥尔汗乘阿吉兰诸子争位之际取巴勒克埃西尔与贝尔加马；史料所载年份自1335年至1348/49年不等。',
   src='enwiki;' + NKRS, start_precision='circa', end_precision='circa', certainty='disputed')
ev('Cypriot capture of Antalya', '塞浦路斯取安塔利亚', 'evt.siege', 1361, 1361, [(TEK, 'affected', 'phase'), (CYP, 'party', '')],
   'Peter I of Cyprus took Antalya from the bey of Teke (August 1361); the Cypriots held it until 1373.', '塞浦路斯之彼得一世自泰凯贝伊手中取安塔利亚（1361年8月）；塞浦路斯人据之至1373年。', place_id='place.antalya')
ev('Battle of Frenkyazısı', '弗伦克亚泽之战', 'evt.battle', 1386, 1386, [(KAR, 'affected', ''), (OTT, 'party', '')],
   'Murad I defeated Alaeddin Ali of Karaman near Konya; peace was made through Alaeddin\'s wife Nefise, Murad\'s daughter.', '穆拉德一世于科尼亚附近败卡拉曼之阿拉丁·阿里；经阿拉丁之妻、穆拉德之女奈菲塞议和。', src='enwiki;' + NKAR)
ev('Bayezid I\'s annexation of the western beyliks', '巴耶济德一世吞并西部诸侯国', 'evt.annexation', 1390, 1391,
   [(GER, 'affected', 'end'), (AYD, 'affected', 'end'), (SAR, 'affected', 'end'), (MEN, 'affected', 'end'), (HAM, 'affected', 'end'), (TEK, 'affected', 'end'), (OTT, 'party', '')],
   'In two campaigns Bayezid I annexed Germiyan, Aydın, Saruhan, Menteşe, Hamid and Teke; their beys fled to Karaman, Kastamonu or Timur.', '巴耶济德一世两度出兵，吞盖尔米扬、艾丁、萨鲁汗、门泰谢、哈米德与泰凯；诸贝伊逃往卡拉曼、卡斯塔莫努或投帖木儿。',
   src='enwiki;' + NGER)
ev('Ottoman conquest of Kastamonu', '奥斯曼取卡斯塔莫努', 'evt.invasion', 1392, 1392, [(CAN, 'affected', ''), (OTT, 'party', '')],
   'Bayezid I took Kastamonu and killed Süleyman II; Isfendiyar held Sinop as a tributary.', '巴耶济德一世取卡斯塔莫努、杀苏莱曼二世；伊斯芬迪亚尔以纳贡据锡诺普。', src='enwiki;' + NCAN, place_id='place.kastamonu', certainty='disputed')
ev('Ottoman annexation of Karaman (1398)', '奥斯曼吞并卡拉曼（1398年）', 'evt.invasion', 1397, 1398, [(KAR, 'affected', 'end'), (OTT, 'party', '')],
   'Bayezid I took Konya and executed Alaeddin Ali.', '巴耶济德一世取科尼亚、处死阿拉丁·阿里。', src='enwiki;' + NKAR, place_id='place.konya')
ev('Karamanid occupation of Kütahya', '卡拉曼占领屈塔希亚', 'evt.invasion', 1411, 1411, [(GER, 'affected', 'end'), (KAR, 'party', '')],
   'Mehmed II of Karaman took Kütahya and held Yakub II captive until the Ottoman sultan Mehmed I restored him.', '卡拉曼之穆罕默德二世取屈塔希亚并囚雅库布二世，至奥斯曼苏丹穆罕默德一世复立之。', src='enwiki;' + NGER, place_id='place.kutahya')
ev('Death of Osman Çelebi of Teke', '泰凯之奥斯曼·切莱比之死', 'evt.invasion', 1423, 1423, [(TEK, 'affected', 'end'), (OTT, 'party', '')],
   'The Ottomans defeated and killed Osman Çelebi and annexed Teke.', '奥斯曼人败杀奥斯曼·切莱比并吞泰凯。', src='enwiki;' + NHAM)
ev('Ottoman annexation of Menteşe', '奥斯曼吞并门泰谢', 'evt.annexation', 1424, 1424, [(MEN, 'affected', 'end'), (OTT, 'party', '')],
   'Murad II annexed Menteşe after the sons of Ilyas had ruled for three years.', '伊利亚斯诸子在位三年后穆拉德二世吞门泰谢。', src='enwiki;' + NMEN)
ev('Murad II\'s conquest of Aydın', '穆拉德二世征服艾丁', 'evt.invasion', 1425, 1426, [(AYD, 'affected', 'end'), (OTT, 'party', '')],
   'Murad II defeated Junayd, who had backed the pretender Düzme Mustafa, had him killed and annexed Aydın.', '穆拉德二世败支持僭位者杜兹梅·穆斯塔法之居奈德，杀之并吞艾丁。', src='enwiki;' + NAYD)
ev('Bequest of Germiyan', '盖尔米扬之遗赠', 'evt.annexation', 1429, 1429, [(GER, 'affected', 'end'), (OTT, 'party', '')],
   'Yakub II died without a male heir, having left Germiyan to Murad II, who annexed it.', '雅库布二世无男嗣而卒，遗嘱将盖尔米扬留予穆拉德二世，后者并之。', src='enwiki;' + NGER, place_id='place.kutahya')
ev('Ottoman conquest of Sinop', '奥斯曼取锡诺普', 'evt.siege', 1461, 1461, [(CAN, 'affected', 'end'), (OTT, 'party', '')],
   'On his way to Trebizond Mehmed II received the surrender of Sinop from Ismail Bey, ending the Candarid beylik.', '穆罕默德二世赴特拉比松途中受伊斯玛仪贝伊献锡诺普之降，詹达尔侯国终。', src='enwiki;' + NCAN, place_id='place.sinope')
ev('Ottoman conquest of Karaman', '奥斯曼征服卡拉曼', 'evt.invasion', 1468, 1475, [(KAR, 'affected', 'end'), (OTT, 'party', '')],
   'Mehmed II annexed Konya (1468); Gedik Ahmed Pasha took the last Karamanid fortresses on the coast and in the Taurus (1474–1475).', '穆罕默德二世吞科尼亚（1468年）；盖迪克·艾哈迈德帕夏取卡拉曼在沿海与托罗斯山之最后诸堡（1474—1475年）。', src='enwiki;' + NKAR)
for pid in (KAR, MEN, GER, AYD, TEK, SAR):
    d.link_event('E02608', pid, 'affected', 'start', note_en='Timur restored the beylik after the battle.', note_zh='战后帖木儿复其国。', source=W)
d.link_event('E02608', CAN, 'affected', 'phase', note_en='Timur restored Isfendiyar to Kastamonu.', note_zh='帖木儿复伊斯芬迪亚尔于卡斯塔莫努。', source=W)

# ------------------------------------------------------------------ 7. records (C187 Ahis, D5; C188 Alanya, D6; Tanrıbermiş; the first lords of Ladik, D4)
d.add_exclusion(name_en='Ahis of Ankara (the "Ahi Republic")', name_zh='安卡拉之阿希（“阿希共和国”）', start=1290, end=1362, start_precision='circa', end_precision='exact',
                region_id=WA, outcome='i1',
                reason_en='Tested (S184 C187; S204 D5 a): the Ahi brotherhood of craftsmen and its shaykhs ran the affairs of Ankara between the Ilkhanid governors and the '
                          'Ottomans (Orhan 1354, Murad I 1362), but no ruler, army, revenue or wars of its own are recorded, and the town lay within the lands of the Eretnids '
                          'after 1335 (enwiki "Ahis"; Cliopatria "Ahi Republic"): municipal self-government, not a state (I1)',
                reason_zh='经检验（S184 C187；S204 D5 a）：工匠之阿希兄弟会及其谢赫于伊儿汗总督与奥斯曼（1354年奥尔汗，1362年穆拉德一世）之间主持安卡拉事务，然无记载其自有之统治者、军队、财政或战事，'
                          '且1335年后此城在埃雷特纳家领地之内（英文维基“阿希”；Cliopatria“阿希共和国”）：为城市自治而非国家（I1）', source=W)
d.add_exclusion(name_en='Beys of Alanya (Alaiye)', name_zh='阿兰亚（阿莱耶）诸贝伊', start=1293, end=1471, start_precision='exact', end_precision='exact',
                region_id=WA, outcome='i5_v1', related_polity_id=KAR,
                reason_en='Tested (S184 C188; S204 D6 a): Alanya was held by governors for the Karamanids from 1293 (Mahmud; Yusuf 1330–1337; Bosworth: "governor for the '
                          'Qaramanids", at times amir al-sawahil); in 1427 the Karamanid Ibrahim II sold the town to the Mamluk sultan Barsbay, who held it; later beys of '
                          'Seljuk descent (Lutfi, Kılıç Arslan) held it under the stronger neighbours until the Ottoman conquest (1471): appointees and dependants of an overlord (V1)',
                reason_zh='经检验（S184 C188；S204 D6 a）：1293年起阿兰亚由卡拉曼家之总督据有（马哈茂德；尤素福1330—1337年；博斯沃思：“卡拉曼家之总督”，时称沿海长官）；1427年卡拉曼之易卜拉欣二世将此城售予马穆鲁克苏丹巴尔斯拜，'
                          '后者据之；其后塞尔柱后裔之贝伊（卢特菲、基利杰·阿尔斯兰）依附强邻据之，至奥斯曼征服（1471年）：宗主之委任者与附庸（V1）', source=W + ';' + NALA)
d.add_exclusion(name_en='Beylik of Tanrıbermiş', name_zh='坦勒贝尔米什侯国', start=1074, end=1098, start_precision='circa', end_precision='circa',
                region_id=WA, outcome='defer',
                reason_en='Tested (S184 C188): a ghazi lord holding Philadelphia and Ephesus until John Doukas recovered them (1097–1098) (enwiki "Beylik of Tanrıbermiş", a stub); '
                          'one ruler, his start (1074) unsourced and his relation to Çaka of Smyrna (P01931) and the sultan of Nicaea unclear; decided by the Stage 3 close with '
                          'Anna Komnene\'s account (Alexiad XI.5)',
                reason_zh='经检验（S184 C188）：据非拉铁非与以弗所之加齐领主，至约翰·杜卡斯收复之（1097—1098年）（英文维基“坦勒贝尔米什侯国”，小作品）；仅一统治者，其始年（1074年）无出处，'
                          '与士麦那之查卡（P01931）及尼西亚苏丹之关系不明；以安娜·科穆宁娜之记述（《阿莱克修斯传》第十一卷第五章）于第三阶段收尾前定之', source=W)
d.add_exclusion(name_en='Lords of Ladik before Inanj (Muhammad Beg and Ali Beg)', name_zh='伊南奇以前之拉迪克领主（穆罕默德贝伊与阿里贝伊）', start=1261, end=1278,
                start_precision='exact', end_precision='exact', region_id=WA, outcome='defer', related_polity_id=LAD,
                reason_en='Recorded from the Lâdik test (S204 D4 a): the Turkmen lord Muhammad Beg held Ladik from 1261 (killed 1262) and Ali Beg until he was killed (1278) after '
                          'the Sahib Ata and Germiyan houses occupied it (1277); Inanj Bey, son of Ali, is first found ruling in 1314 (Bosworth; enwiki dates Ali to 1305), so '
                          'whether this is one polity with the Inanj beylik depends on the date of Inanj\'s grant; decided by the Stage 3 close',
                reason_zh='自拉迪克之检验另作记录（S204 D4 a）：突厥曼领主穆罕默德贝伊1261年起据拉迪克（1262年遇害），阿里贝伊据之至萨希卜·阿塔与盖尔米扬两家占之（1277年）后遇害（1278年）；'
                          '阿里之子伊南奇贝伊始见于1314年在位（博斯沃思；英文维基作阿里至1305年），故是否与伊南奇侯国为一政权取决于伊南奇受封之年；于第三阶段收尾前定之', source=W + ';' + NINJ)

# ------------------------------------------------------------------ 8. administrations (W10): none — the beyliks became Ottoman sanjaks (Karasi, Saruhan, Aydın,
#     Menteşe, Teke, Hamid, Germiyan, Kastamonu, the Karaman eyalet), parts of a polity in the data.

# ------------------------------------------------------------------ 9. relations
REL = [(KAR, MAM, 'vassal_of', 1317, 1344, 'Ibrahim I acknowledged the Mamluk sultans.', '易卜拉欣一世奉马穆鲁克苏丹。', 'probable'),
       (KAR, OTT, 'merged_into', 1475, '', 'Gedik Ahmed Pasha took the last fortresses.', '盖迪克·艾哈迈德帕夏取最后诸堡。', 'certain'),
       (MEN, ILK, 'vassal_of', 1280, 1335, 'Frontier lords under the Ilkhanid regime.', '伊儿汗体制下之边疆领主。', 'disputed'),
       (MEN, OTT, 'vassal_of', 1414, 1421, 'Ilyas acknowledged Mehmed I.', '伊利亚斯奉穆罕默德一世。', 'probable'),
       (MEN, OTT, 'merged_into', 1424, '', 'Murad II annexed Menteşe.', '穆拉德二世吞门泰谢。', 'certain'),
       (ESH, ILK, 'merged_into', 1326, '', 'Timurtash took Beyşehir.', '帖木儿塔什取贝伊谢希尔。', 'certain'),
       (CAN, ILK, 'vassal_of', 1292, 1335, 'Held Kastamonu under the aegis of the Ilkhans.', '在伊儿汗庇护下据卡斯塔莫努。', 'probable'),
       (CAN, OTT, 'vassal_of', 1392, 1402, 'Isfendiyar held Sinop as an Ottoman tributary (D2 a).', '伊斯芬迪亚尔以奥斯曼纳贡者身份据锡诺普（D2 a）。', 'disputed'),
       (CAN, OTT, 'merged_into', 1461, '', 'Mehmed II took Sinop.', '穆罕默德二世取锡诺普。', 'certain'),
       (KRS, OTT, 'merged_into', 1346, '', 'Orhan annexed Karasi.', '奥尔汗吞卡拉斯。', 'probable'),
       (GER, ILK, 'vassal_of', 1300, 1335, 'Vassals of the Seljuks and the Ilkhans.', '塞尔柱与伊儿汗之附庸。', 'probable'),
       (GER, OTT, 'vassal_of', 1413, 1429, 'Yakub II as an Ottoman vassal.', '雅库布二世为奥斯曼附庸。', 'certain'),
       (GER, OTT, 'merged_into', 1429, '', 'Yakub II\'s bequest to Murad II.', '雅库布二世遗赠穆拉德二世。', 'certain'),
       (HAM, OTT, 'merged_into', 1391, '', 'Bayezid I annexed Hamid.', '巴耶济德一世吞哈米德。', 'certain'),
       (AYD, GER, 'split_from', 1308, '', 'Mehmed Bey had been a Germiyanid commander.', '穆罕默德贝伊原为盖尔米扬家将领。', 'probable'),
       (AYD, OTT, 'merged_into', 1426, '', 'Murad II annexed Aydın.', '穆拉德二世吞艾丁。', 'certain'),
       (TEK, HAM, 'split_from', 1321, '', 'Yunus, brother of Dündar, at Antalya.', '顿达尔之弟尤努斯据安塔利亚。', 'probable'),
       (TEK, OTT, 'merged_into', 1423, '', 'The Ottomans killed Osman Çelebi.', '奥斯曼人杀奥斯曼·切莱比。', 'certain'),
       (SAR, GER, 'split_from', 1313, '', 'Saruhan had been an emir of the Germiyanids.', '萨鲁汗原为盖尔米扬家之埃米尔。', 'disputed'),
       (SAR, OTT, 'merged_into', 1410, '', 'The Ottomans killed Khidr Shah.', '奥斯曼人杀希德尔沙。', 'probable'),
       (PER, ILK, 'vassal_of', 1277, 1322, 'Held Sinop under the Ilkhans.', '在伊儿汗治下据锡诺普。', 'probable'),
       (PER, CAN, 'merged_into', 1322, '', 'Sinop passed to the Candarids.', '锡诺普归詹达尔家。', 'certain'),
       (SAH, GER, 'vassal_of', 1300, 1341, 'Under Germiyanid protection.', '在盖尔米扬保护下。', 'disputed'),
       (SAH, GER, 'merged_into', 1341, '', 'The Germiyanids took Karahisar.', '盖尔米扬家取卡拉希萨尔。', 'probable'),
       (LAD, GER, 'vassal_of', 1305, 1368, 'Granted by the Germiyanids to their kinsman Inanj.', '盖尔米扬家授予其亲族伊南奇。', 'probable'),
       (LAD, GER, 'merged_into', 1368, '', 'The Germiyanids took Ladik back.', '盖尔米扬家收回拉迪克。', 'probable'),
       (CHO, ILK, 'vassal_of', 1280, 1309, 'Under Seljuk and Ilkhanid suzerainty.', '在塞尔柱与伊儿汗宗主之下。', 'probable'),
       (CHO, CAN, 'merged_into', 1309, '', 'Süleyman Candar took Kastamonu.', '苏莱曼·詹达尔取卡斯塔莫努。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags (§7c strict): none
CW = [(KAR, 'Beylik of Karaman', 'same', 'Q1469100', 'Snapshots 1305–1467 (28–100 thousand km²) (date_check: the data has c. 1256–1475 with a gap 1398–1402)', '快照1305—1467年（二万八千至十万平方公里）（date_check：本数据为约1256—1475年，1398—1402年中断）'),
      (MEN, 'Beylik of Menteshe', 'same', 'Q1400572', 'Snapshots 1305–1414 (5.9 thousand km², the Milas district only)', '快照1305—1414年（五千九百平方公里，仅米拉斯一带）'),
      (ESH, 'Eshrefids', 'same', 'Q1386189', 'Snapshots 1305–1325 (13 thousand km²)', '快照1305—1325年（一万三千平方公里）'),
      (CAN, 'Beylik of Isfendiyar', 'same', 'Q2096678', 'Snapshots 1305–1462 (7–49 thousand km²)', '快照1305—1462年（七千至四万九千平方公里）'),
      (CAN, 'Kastamonu', 'part', 'Q155915', 'Snapshots 1305–1343 (20–34 thousand km²): the Candarid lands round Kastamonu drawn apart (the QID is the town)', '快照1305—1343年（二万至三万四千平方公里）：卡斯塔莫努周边之詹达尔领地另绘（QID为城市）'),
      (KRS, 'Beylik of Karasi', 'same', 'Q941887', 'Snapshots 1305–1343 (18–30 thousand km²)', '快照1305—1343年（一万八千至三万平方公里）'),
      (GER, 'Germiyanids', 'same', 'Q1324889', 'Snapshots 1305–1439 (5–218 thousand km²; the 1344–1374 polygons take in the neighbouring beyliks) (date_check: the data ends 1429)', '快照1305—1439年（五千至二十一万八千平方公里；1344—1374年多边形含邻近诸侯国）（date_check：本数据终于1429年）'),
      (HAM, 'Beylik of Hamid', 'same', 'Q2410637', 'Snapshots 1305–1343 (20–58 thousand km²; the first includes Teke) (date_check: the data ends 1391)', '快照1305—1343年（二万至五万八千平方公里；首个含泰凯）（date_check：本数据终于1391年）'),
      (AYD, 'Beylik of Aydin', 'same', 'Q717112', 'Snapshots 1305–1428 (8 thousand km²)', '快照1305—1428年（八千平方公里）'),
      (TEK, 'Beylik of Teke', 'same', 'Q373988', 'Snapshots 1326–1428 (30–31 thousand km²)', '快照1326—1428年（三万至三万一千平方公里）'),
      (SAR, 'Beylik of Saruhan', 'same', 'Q1968654', 'Snapshots 1314–1414 (14–15 thousand km²); the S184 screen had matched it to Karaman', '快照1314—1414年（一万四千至一万五千平方公里）；S184筛查误配卡拉曼'),
      (PER, 'Beylik of Sinop', 'same', 'Q2096678', 'Snapshots 1305–1332 (13.6 thousand km²); Cliopatria gives the Candarid QID, but the polygon is the Pervâne beylik to 1322; the S184 screen had matched it to Karasi', '快照1305—1332年（一万三千六百平方公里）；Cliopatria给出詹达尔之QID，然多边形为至1322年之佩尔瓦内侯国；S184筛查误配卡拉斯')]
for pid, nm, rel_, q, en, zh in CW:
    d.set_crosswalk(pid, nm, relation=rel_, wikidata=q, source=CLIO, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region the Sultanate of Rum and the Danishmendids (S199), the Artuqid branches (S200), the atabeg states (S202).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in local wars and frontier raids.', '于地方战事与边疆袭掠中自保。')
CU = g('C', 'Ordinary output: mosques, madrasas and court poets.', '一般成就：清真寺、经学院与宫廷诗人。')
GC = g('C', 'Rule through the bey\'s house and the march warriors.', '经贝伊家族与边疆战士统治。')
SC = g('C', 'Ordinary for late medieval Anatolia.', '中世纪晚期安纳托利亚之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
PORT = g('C', 'Aegean ports and trade with the Italians.', '爱琴海诸港与意大利人之贸易。')
VAS = g('D', 'Survives under a stronger neighbour.', '依附强邻存续。')
WEAK = g('D', 'A divided house and short reigns.', '家族分裂，在位短暂。')
SMALL = g('D', 'A small district and a few towns.', '小区域与少数城镇。')
NAV = g('C', 'Fleets raiding the Aegean and the Latin islands.', '舰队袭掠爱琴海与拉丁诸岛。')
RT = {}
RT[KAR] = [CC(AGR, LOCW, CU, TC, GC, SC),
           CC(AGR, LOCW, CU, TC, g('C', 'Princes of the house govern the towns under Ibrahim I.', '易卜拉欣一世时宗室分治诸城。'), SC),
           CC(g('C', 'Konya, Larende and the Mediterranean ports.', '科尼亚、拉伦德与地中海诸港。'), g('B', 'The Ottomans\' chief rival; 25,000 horsemen in al-Umari.', '奥斯曼之主要对手；乌马里称有骑兵二万五千。'),
              g('B', 'Larende and Konya as centres of building and letters.', '拉伦德与科尼亚为营建与文学中心。'), TC, GC, SC),
           CC(AGR, LOCW, CU, TC, WEAK, SC),
           CC(g('C', 'Konya, Larende and the Mediterranean ports.', '科尼亚、拉伦德与地中海诸港。'), g('B', 'Wars with the Ottomans and Mamluks; courted by Venice.', '与奥斯曼、马穆鲁克交战；威尼斯求盟。'),
              g('B', 'The Ibrahim Bey imaret and Karamanid architecture.', '易卜拉欣贝伊施舍院与卡拉曼建筑。'), TC, GC, SC)]
RT[MEN] = [CC(PORT, NAV, CU, TC, GC, SC), CC(PORT, NAV, CU, TC, GC, SC), CC(PORT, LOCW, CU, TC, WEAK, SC), CC(PORT, VAS, CU, TC, GC, SC)]
RT[ESH] = [CC(AGR, LOCW, g('C', 'The Eşrefoğlu Mosque at Beyşehir.', '贝伊谢希尔之埃什列夫奥卢清真寺。'), TC, GC, SC), CC(AGR, LOCW, CU, TC, GC, SC)]
RT[CAN] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(g('C', 'Sinop\'s port and Black Sea trade.', '锡诺普港与黑海贸易。'), LOCW, CU, TC, GC, SC),
           CC(g('C', 'Sinop\'s port and Black Sea trade.', '锡诺普港与黑海贸易。'), VAS, CU, TC, GC, SC),
           CC(g('C', 'Sinop\'s port and the copper of Küre.', '锡诺普港与屈雷之铜。'), LOCW, CU, TC, GC, SC)]
RT[KRS] = [CC(AGR, NAV, CU, TC, GC, SC), CC(AGR, NAV, CU, TC, WEAK, SC)]
RT[GER] = [CC(g('B', 'Trade routes of the Menderes basin; Byzantine tribute.', '门德雷斯盆地之商路；拜占庭之贡。'), g('B', 'Suzerain of the western beys (al-Umari).', '西部诸贝伊之宗主（乌马里）。'), CU, TC, GC, SC),
           CC(AGR, LOCW, g('B', 'Court poets at Kütahya (Şeyhoğlu, Ahmedi).', '屈塔希亚之宫廷诗人（谢赫奥卢、艾哈迈迪）。'), TC, GC, SC),
           CC(AGR, VAS, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, GC, SC)]
RT[HAM] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, GC, SC)]
RT[AYD] = [CC(AGR, LOCW, CU, TC, GC, SC),
           CC(PORT, g('B', 'Umur\'s fleets: the leading Turkish naval power of the Aegean.', '乌穆尔之舰队：爱琴海首要突厥海上势力。'), g('C', 'The Düsturname epic of Umur.', '乌穆尔之史诗《敕令书》。'), TC, GC, SC),
           CC(PORT, LOCW, g('C', 'The İsa Bey Mosque at Ayasluğ.', '艾亚斯鲁格之伊萨贝伊清真寺。'), TC, GC, SC), CC(PORT, LOCW, CU, TC, GC, SC)]
RT[TEK] = [CC(PORT, LOCW, CU, TC, GC, SC), CC(g('C', 'Antalya\'s port and Mediterranean trade.', '安塔利亚港与地中海贸易。'), LOCW, CU, TC, GC, SC),
           CC(AGR, g('D', 'Lost Antalya to Cyprus for twelve years.', '失安塔利亚于塞浦路斯十二年。'), CU, TC, GC, SC), CC(g('C', 'Antalya\'s port and Mediterranean trade.', '安塔利亚港与地中海贸易。'), LOCW, CU, TC, GC, SC)]
RT[SAR] = [CC(PORT, NAV, CU, TC, GC, SC), CC(PORT, LOCW, g('C', 'The Great Mosque of Manisa (1374).', '马尼萨大清真寺（1374年）。'), TC, GC, SC), CC(AGR, VAS, CU, TC, GC, SC)]
RT[PER] = [CC(PORT, LOCW, CU, TC, GC, SC), CC(PORT, NAV, CU, TC, GC, SC)]
RT[SAH] = [CC(AGR, VAS, g('C', 'The vizier\'s foundations at Karahisar and Konya.', '维齐尔于卡拉希萨尔与科尼亚之建置。'), TC, GC, SC), CC(SMALL, VAS, CU, TC, GC, SC)]
RT[LAD] = [CC(SMALL, VAS, CU, TC, GC, SC), CC(SMALL, VAS, CU, TC, GC, SC)]
RT[CHO] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, GC, SC)]
RSRC = {KAR: 'enwiki;' + NKAR, MEN: 'enwiki;' + NMEN, ESH: 'enwiki;' + NESH, CAN: 'enwiki;' + NCAN, KRS: 'enwiki;' + NKRS, GER: 'enwiki;' + NGER,
        HAM: 'enwiki;' + NHAM, AYD: 'enwiki;' + NAYD, TEK: 'enwiki;' + NHAM, SAR: 'enwiki;' + NSAR, PER: 'enwiki;' + NPER, SAH: 'enwiki;' + NSAH,
        LAD: 'enwiki;' + NINJ, CHO: 'enwiki;' + NCHO}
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

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
