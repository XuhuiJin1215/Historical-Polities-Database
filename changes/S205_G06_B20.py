"""S205 — S3-G06-B20: eastern Anatolia, Iraq and Azerbaijan, 1336–1516. The Eretnids, Kadi Burhan al-Din's state, Erzincan, the Dulkadirids,
the Ramadanids, the Jalayirids, the Qara Qoyunlu and the Aq Qoyunlu re-phased; the beyliks of Hacıemir (Chalybia) and Taceddin (Limnia) (S184
C192, C195) and the Sutayids (C191) added; the Kubadoğulları and Bafra (C188) recorded `defer`.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S205-G06-B20.md. Template: changes/S204_G06_B19.py.
West Asia Rules R1–R8 (standards v1.51). Vassals keeping their own succession and wars: S30 / v1.21 (the Rus model); an overlord's choice of a
prince of the house is investiture (S128, S176 R5); an internal takeover is a phase unless historiography treats it as a distinct state (R2 v1.11).
The Ilkhanate ends in 1335 in the data (S202), so the post-Ilkhanid amirs' puppet khans are not polities.
Batch size: 21 legacy phases and 70 legacy ruler rows; with the adds 33 phases and about 95 ruler rows (W1 guide about 45 and 200).

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Eretnids (P00637): 'a' from 1336 (Bosworth: Hasan Buzurg's confirmation of Eretna is investiture; his later acknowledgements nominal),
     nominal start 1335 | 'b' from 1343 (Karanbük and the khutba in Eretna's name; enwiki's "independence").
  D2 Kadi Burhan al-Din (P01409): 'a' a polity of its own 1381–1398 (Bosworth's own dynasty; Yücel's "devlet") | 'b' a phase of the Eretnids
     (an internal takeover by the vizier and regent, R2 v1.11).
  D3 Erzincan (P00650): 'a' to 1410 (Mutahharten's grandsons until Qara Yusuf's siege; Hafiz-i Abru) | 'b' the legacy end 1403.
  D4 Ramadanids (P00687): 'a' c. 1378–1516 (Ibrahim I lord of Adana; Mamluk na'ibs from the house = investiture; Ottoman suzerainty 1516),
     nominal start 1352, nominal end 1608 | 'b' the legacy c. 1397–1517.
  D5 Qara Qoyunlu (P00672): 'a' from c. 1351 (Bayram Khwaja at Erciş and Mosul; the Jalayirid vassalage 1366/1374–1382 a phase) | 'b' the legacy 1374.
  D6 Aq Qoyunlu (P00674): 'a' from c. 1396 (Qara Osman de facto head; Bosworth), nominal start 1378 | 'b' the legacy 1378.
  D7 Canik beyliks (C192, C195, C188): 'a' Hacıemir c. 1313–1427 and Taceddin c. 1348–1398, 1402–1428 added; the Kubadoğulları and Bafra
     `defer` | 'b' all four `defer`.
  D8 Sutayids (C191): 'a' added 1336–1351 (Hajji Taghay's line in Diyar Bakr, Mosul and Akhlat) | 'b' recorded `i5_v1` (Ilkhanid governors and
     then adherents of the Chobanid and Jalayirid khans).

Run from the repo root:  python changes/S205_G06_B20.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S205')
ERE, DUL, ERZ, KBD, RAM, JAL, QQ, AQ = ('P00637', 'P00641', 'P00650', 'P01409', 'P00687', 'P00638', 'P00672', 'P00674')
LEGA = [ERE, DUL, ERZ, KBD, RAM, JAL, QQ, AQ]
DATE = '2026-11-18'
W = 'enwiki'
RU = 'ruwiki'
WA = 'reg.west_asia'
OTT, ILK, MAM, TIM, TRE, CHB, GEO, SAF, MAR, HKF = ('P00621', 'P00598', 'P00590', 'P00666', 'P00560', 'P00642', 'P00445', 'P00761', 'P01933', 'P01940')
TAG = ('S3-G06-B20 (S205): ', 'S3-G06-B20（S205）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

EREN = 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/'
NERE, NKBD, NTAC, NRAM, NDUL, NJAL, NQQ, NAQ = ('bosworth_nid_eretna', 'bosworth_nid_qadi_burhan', 'bosworth_nid_taj_al_din', 'bosworth_nid_ramadan',
                                                'bosworth_nid_dulghadir', 'bosworth_nid_jalayir', 'bosworth_nid_qara_qoyunlu', 'bosworth_nid_aq_qoyunlu')
NSUT = 'dergipark_sutay'
BW = 'C. E. Bosworth, The New Islamic Dynasties (1996), '
for args in [
        (NERE, BW + 'no. 125 "The Eretna Oghullarï" (read from an online copy)', EREN + '126.php', DATE,
         'Page text read: 736–82/1336–80, north-eastern Anatolia; Eretna b. Ja\'far 736/1336, Muhammad I 753/1352, Ali 767/1366, Muhammad II Chelebi 782/1380, '
         'then Qadi Burhan al-Din; Eretna a commander of Uyghur origin in the service of the Chobanids and the last Il Khanids, his principality from Ankara '
         'and Samsun to Erzincan, capital Sivas then Kayseri, under the protection of the Mamluks.'),
        (NKBD, BW + 'no. 126 "The Qāḍī Burhān al-Dīn Oghullarï" (read from an online copy)', EREN + '127.php', DATE,
         'Page text read: 783–800/1381–98; Ahmad, Qadi Burhan al-Din 783/1381 (printed "1391"), Ali Zayn al-Abidin 800/1398, Ottoman annexation 800/1398; '
         'an Oghuz family of Kayseri, vizier and atabeg of the last Eretnids; killed by the Aq Qoyunlu; the notables of Sivas handed the city to Bayezid I. '
         'Bibliography: Yaşar Yücel, Kadı Burhaneddin ve devleti (1344–1398), Ankara 1970.'),
        (NTAC, BW + 'no. 127 "The Tāj al-Dīn Oghullarï" (read from an online copy)', EREN + '128.php', DATE,
         'Page text read: c. 749–831/c. 1348–1428, Canik; Taj al-Din b. Doghan Shah c. 1348, Mahmud 789–800/1387–98 in Niksar (d. 826/1423), Alp Arslan '
         '796/1394 in part of the Niksar district, Ottoman annexation 800/1398, restored 805–31/1402–28, definitive annexation 831/1428; marriage alliance '
         'with Trebizond; attacked by Qadi Burhan al-Din; Taj al-Din\'s grandsons restored by Timur.'),
        (NRAM, BW + 'no. 128 "The Ramaḍān Oghullarï" (read from an online copy)', EREN + '129.php', DATE,
         'Page text read: c. 780–1017/c. 1378–1608, Cilicia; Ramadan Beg mentioned 754/1353, Ibrahim I by 780/1378, Ahmad 785/1383, Ibrahim II 819/1416, '
         'Hamza 821/1418, Muhammad I 832/1429, Eylük d. 843/1439, Dündar in 861/1457, Umar, Khalil 885/1480, Mahmud 916/1510, Ottoman suzerainty imposed '
         '922/1516, then Selim, Qubadh, Piri Muhammad and others as Ottoman governors until 1017/1608; a buffer state, generally pro-Mamluk.'),
        (NDUL, BW + 'no. 129 "The Dulghadïr Oghullarï or Dhu \'l-Qadrids" (read from an online copy)', EREN + '130.php', DATE,
         'Page text read: 738–928/1337–1521, south-eastern Anatolia (Maraş and Elbistan); Qaraja 738/1337, Khalil 754/1353, Sha\'ban Suli 788/1386, '
         'Muhammad 800/1398, Sulayman 846/1442, Malik Arslan 858/1454, Shah Budaq 870/1465, Shah Suwar 871/1466, Shah Budaq again 877/1472, Bozqurd '
         'Ala al-Dawla 884/1479, Ali 921–8/1515–21, Ottoman annexation 928/1521; at times vassals of the Mamluks; Istanbul and Cairo backed rival candidates.'),
        (NJAL, BW + 'no. 142 "The Jalāyirids" (read from an online copy)', EREN + '143.php', DATE,
         'Page text read: 740–835/1340–1432; Hasan-i Buzurg 740/1340 (nominal Il Khanid rulers until 747/1346), Uways I 757/1356, Husayn I 776/1374, '
         'Sultan Ahmad 784/1382 (k. 813/1410), Bayazid 784–5/1382–3 in Kurdistan, Shah Walad 813/1410, Mahmud 814/1411 under Tandu Khatun, Uways II 814/1411, '
         'Muhammad 824/1421, Mahmud again 824/1421, Husayn II 828–35/1425–32; Qara Qoyunlu conquest of southern Iraq 835/1432; the last princes vassals of '
         'the Timurid Shah Rukh at Wasit, Basra and Shushtar.'),
        (NQQ, BW + 'no. 145 "The Qara Qoyunlu" (read from an online copy)', EREN + '146.php', DATE,
         'Page text read: 752–874/1351–1469; Bayram Khoja 752/1351, vassal of the Jalayirids; Qara Muhammad 782/1380, independent of the Jalayirids after '
         '784/1382; Qara Yusuf c. 792/c. 1390; Timur 802/1400; Qara Yusuf again 809/1406 (d. 823/1420); Pir Budaq 814–21/1411–18 under his father\'s regency; '
         'Iskandar 823–41/1420–38; Abu Sa\'id 832–3/1429–30 Timurid vassal; Ispan 836/1433 in Iraq; Jahan Shah 837/1434 (Timurid vassal to 853/1449); '
         'Hasan Ali 872/1467; Abu Yusuf 873–4/1469 in Fars; Aq Qoyunlu conquest 874/1469.'),
        (NAQ, BW + 'no. 146 "The Aq Qoyunlu" (read from an online copy)', EREN + '147.php', DATE,
         'Page text read: 798–914/1396–1508; Qutlugh c. 761/c. 1360; Ahmad 791/1389 nominal head until 805/1403; Qara Yoluq Uthman 805/1403, de facto head '
         'since 798/1396; Ali 839/1435; Hamza 841/1438; Jahangir 848/1444; Qilich Arslan 855–6/1451–2; Uzun Hasan 861/1457; Khalil 882/1478; Ya\'qub '
         '883/1478; Baysonqur 896/1490; Rustam 898/1493; Ahmad Gövde 902/1497; Alwand 903/1497 (to 908/1502, d. 910/1504); Muhammadi 903–5/1497–1500; '
         'Murad 905–14/1500–8; Zayn al-Abidin 910–14/1504–8 in Diyar Bakr; Safawid conquest 914/1508.'),
        (NSUT, 'An article in a Turkish journal on Amir Sutay and his descendants (dergipark.org.tr; read through a search extract)',
         'https://dergipark.org.tr/en/download/article-file/1812354', DATE,
         'Search extract read: Amir Sutay (d. 1332), probably of the Sunit, governor of Diyar Bakr appointed from the capital; his sons did not come to power '
         'at first, then took part in the struggle for domination; keywords Ilkhanids, Amir Sutay, Sunit, Baranbay.')]:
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
        ('place.kayseri', 'Kayseri', '开塞利', 'Kayseri', '开塞利', 'TUR', '38.7225', '35.4875', 'Q48338',
         'Capital of the Eretnids under Muhammad I and Ali', '埃雷特纳家穆罕默德一世与阿里时之都'),
        ('place.ordu', 'Ordu (Eskipazar)', '奥尔杜（埃斯基帕扎尔）', 'Ordu', '奥尔杜', 'TUR', '40.98333333', '37.88333333', 'Q184539',
         'Seat of the Hacıemir beys from the 1380s at Eskipazar, south of the modern town', '1380年代起哈吉埃米尔诸贝伊驻于今城南之埃斯基帕扎尔')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)

d.add_term('places', id='place.maras', en='Maraş', zh='马拉什', modern_en='Kahramanmaraş', modern_zh='卡赫拉曼马拉什', country='TUR', lat='37.5833', lon='36.9333', source=W,
           note_en='With Elbistan the centre of the Dulkadirids; the same city as place.marqas (Gurgum\'s capital), which carries its Wikidata item Q134703',
           note_zh='与埃尔比斯坦同为杜勒卡迪尔家之中心；与place.marqas（古尔古姆之都）同城，后者已载其维基数据项Q134703')

def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 1. fields, spans and re-phasing of the existing polities
# Eretnids (P00637; D1 a)
ER1 = ('The Eretnids, the house of Eretna, an Ilkhanid officer of Uyghur origin, in central and eastern Anatolia, with their capital at Sivas and then '
       'Kayseri. Starts in 1336 (Bosworth: 736/1336): after Abu Sa\'id\'s death (1335) Eretna, deputy of the Ilkhanid governor Hasan Buzurg, already held '
       'Anatolia; Hasan Buzurg confirmed him as governor and left for the east (1336), and Eretna\'s later acknowledgements were nominal (the Mamluks, who '
       'named him their na\'ib; coins for the Chobanid khan Süleyman, 1339–1341): confirmation of a lord already in power is investiture (I5 V1; D1 a). '
       'He struck coins as sultan from 1341 and after his victory over the Chobanids at Karanbük (1343) had the khutba read in his name (enwiki: '
       'independence 1343); his realm reached from Konya and Ankara to Erzurum. After his death (1352) the emirs gained autonomy (Amasya, Tokat, Sivas, '
       'Erzincan). Ends in 1381, when Kadi Burhan al-Din, vizier and regent of the child Muhammad II Chelebi, took the title of sultan at Sivas (January '
       '1381): his state is a polity of its own (P01409; D2 a). Nominal start: 1335 (Abu Sa\'id\'s death; the legacy and enwiki date). '
       + T_A[0] + '1339 (coins struck by Eretna; Ibn Battuta\'s Rihla).')
ER1z = ('埃雷特纳家，伊儿汗国回鹘裔将领埃雷特纳之家族，据安纳托利亚中部与东部，都锡瓦斯，后都开塞利。1336年为始（博斯沃思：伊历736年／1336年）：不赛因卒（1335年）后，伊儿汗总督哈桑·布祖尔格之副手埃雷特纳'
        '已据安纳托利亚；哈桑·布祖尔格确认其为总督而东去（1336年），其后埃雷特纳所奉宗主皆属名义（马穆鲁克授以纳伊卜之号；1339—1341年为丘拜尼家之可汗苏莱曼铸币）：确认已在位之领主属册封（I5 V1；D1 a）。'
        '1341年起以苏丹名义铸币，1343年于卡兰比克败丘拜尼家后以己名诵呼图白（英文维基：1343年独立）；其疆域自科尼亚、安卡拉至埃尔祖鲁姆。其卒（1352年）后诸埃米尔各自为政（阿马西亚、托卡特、锡瓦斯、埃尔津詹）。'
        '1381年终：维齐尔兼幼主穆罕默德二世·切莱比之摄政卡迪·布尔汉丁于锡瓦斯称苏丹（1381年1月），其国另为一政权（P01409；D2 a）。名义起始：1335年（不赛因卒；旧数据与英文维基之年）。'
        + T_A[1] + '1339年（埃雷特纳所铸钱币；伊本·白图泰《游记》）。')
SPN(ERE, 1, 'enwiki;' + NERE, ER1, ER1z, start=1336, end=1381, start_precision='exact', end_precision='exact')
d.set_polity(ERE, enwiki='Eretnid dynasty', wikidata='Q583057', present_day_codes='TUR', founder_en='Eretna', founder_zh='埃雷特纳', source=W)
rp(ERE, [P(1336, 1343, 'Eretna as governor of Anatolia', '总督埃雷特纳',
           'From Hasan Buzurg\'s confirmation of Eretna (1336): the Mamluk and Chobanid acknowledgements, the loss of Darende to Qaraja, coins as sultan (1341), until Karanbük (1343).',
           '自哈桑·布祖尔格确认埃雷特纳（1336年）起：奉马穆鲁克与丘拜尼家，失达伦德于卡拉贾，以苏丹名义铸币（1341年），至卡兰比克之战（1343年）止。'),
         P(1343, 1365, 'The sultanate of Eretna and Muhammad I', '埃雷特纳与穆罕默德一世之苏丹国',
           'From the victory at Karanbük (1343): Eretna\'s sultanate from Konya to Erzurum, Muhammad I, Jafar\'s usurpation (1354–1355), the loss of Ankara (1361), until Muhammad I\'s murder (1365).',
           '自卡兰比克之胜（1343年）起：埃雷特纳自科尼亚至埃尔祖鲁姆之苏丹国，穆罕默德一世，贾法尔篡位（1354—1355年），失安卡拉（1361年），至穆罕默德一世遇害（1365年）止。'),
         P(1365, 1381, 'Ali and the emirs', '阿里与诸埃米尔',
           'From Ali\'s enthronement by the emirs (1365): Amasya, Tokat and Erzincan on their own, the Karamanid capture of Kayseri (1375), Kadi Burhan al-Din as vizier (1378), until his usurpation (1381).',
           '自诸埃米尔立阿里（1365年）起：阿马西亚、托卡特与埃尔津詹自立，卡拉曼家取开塞利（1375年），卡迪·布尔汉丁为维齐尔（1378年），至其篡位（1381年）止。')], src='enwiki;' + NERE)

# Kadi Burhan al-Din (P01409; D2 a)
KB1 = ('The state of Kadi Burhan al-Din (Ahmad), judge of Kayseri from an Oghuz family, vizier and atabeg of the last Eretnids, who deposed the child '
       'Muhammad II Chelebi and took the title of sultan at Sivas in January 1381 (Bosworth: 783/1381). An internal takeover is a phase unless '
       'historiography treats the new regime as a distinct state (R2 v1.11); Bosworth gives it its own dynasty and Yücel (1970) treats it as a state of '
       'its own, so it stays separate (D2 a). He fought the Ottomans, the Karamanids, Mutahharten of Erzincan, the Mamluks and the Aq Qoyunlu, held '
       'Kayseri, Tokat and Amasya\'s neighbourhood at times, and was a poet and jurist (his Turkish and Persian divan; Astarabadi\'s Bazm u Razm, written at '
       'his court). Ends in 1398, when Qara Yuluk Osman of the Aq Qoyunlu killed him (July); his son Ali Zayn al-Abidin ruled for weeks and the notables '
       'of Sivas handed the city to Bayezid I (Bosworth: Ottoman annexation 800/1398). ' + T_A[0] + '1381 (Astarabadi, Bazm u Razm).')
KB1z = ('卡迪·布尔汉丁（艾哈迈德）之国。卡迪·布尔汉丁出自开塞利之乌古斯家族，为开塞利法官，末代埃雷特纳家之维齐尔兼阿塔伯克，1381年1月废幼主穆罕默德二世·切莱比，于锡瓦斯称苏丹（博斯沃思：伊历783年／1381年）。'
        '内部夺权本作阶段，除非史学视新政权为独立国家（R2 v1.11）；博斯沃思为之另立一朝，于杰尔（1970年）视之为独立国家，故仍另作一政权（D2 a）。其与奥斯曼、卡拉曼家、埃尔津詹之穆塔哈尔滕、马穆鲁克及白羊王朝交战，'
        '时据开塞利、托卡特及阿马西亚一带，兼为诗人与法学家（有突厥语与波斯语诗集；阿斯塔拉巴迪于其宫廷撰《宴与战》）。1398年终：白羊王朝之卡拉·尤鲁克·奥斯曼杀之（7月）；其子阿里·宰因·阿比丁在位数周，'
        '锡瓦斯显贵以城献巴耶济德一世（博斯沃思：伊历800年／1398年奥斯曼吞并）。' + T_A[1] + '1381年（阿斯塔拉巴迪《宴与战》）。')
SPN(KBD, 1, 'enwiki;' + NKBD, KB1, KB1z, start=1381, end=1398)
d.set_polity(KBD, enwiki='Kadi Burhan al-Din', wikidata='Q1392586', present_day_codes='TUR', source=W)
rp(KBD, [P(1381, 1398, 'Sultan Burhan al-Din at Sivas', '锡瓦斯之苏丹布尔汉丁',
           'From the usurpation (1381): wars with Mutahharten (1381–1385), the Ottomans, the Mamluks and the Karamanids, Timur\'s first campaigns, until his death at the hands of the Aq Qoyunlu (1398).',
           '自篡位（1381年）起：与穆塔哈尔滕（1381—1385年）、奥斯曼、马穆鲁克及卡拉曼家交战，帖木儿初次西征，至其死于白羊王朝之手（1398年）止。')], src='enwiki;' + NKBD)

# Erzincan (P00650; D3 a)
EZ1 = ('The emirate of Erzincan in eastern Anatolia, with the emirs of Erzurum, Bayburt and Karahisar as its dependants at times. Starts c. 1348, when '
       'Ahi Ayna, an ahi who had bought the town from his predecessor, is first recorded as its lord under Eretnid suzerainty (Panaretos: the attack on '
       'Trebizond of June 1348); he and Pir Husayn kept their own succession and made their own wars (Georgia 1361; Bayburt 1362) while coins were '
       'struck in the Eretnids\' names (1359, 1366): nominal suzerainty (I5). Mutahharten, Eretna\'s nephew, declared his sovereignty with coins and '
       'khutba (1379), fought Kadi Burhan al-Din until their peace of 1385 and acknowledged Timur (from 1387); Bayezid I held him captive for a short '
       'time (1401). Ends in 1410, when Qara Yusuf took Erzincan from Mutahharten\'s grandson Shaykh Hasan after a 45-day siege (Hafiz-i Abru; D3 a). '
       'The legacy end, 1403, is Mutahharten\'s death. ' + T_A[0] + '1348 (Panaretos, Chronicle of Trebizond).')
EZ1z = ('东安纳托利亚之埃尔津詹酋长国，时以埃尔祖鲁姆、拜布尔特与卡拉希萨尔之埃米尔为附庸。约1348年为始：自前任购得此城之阿希·艾纳首见为埃雷特纳宗主下之领主（帕纳雷托斯：1348年6月攻特拉比松）；'
        '其与皮尔·侯赛因自有继承、自行征战（1361年格鲁吉亚；1362年拜布尔特），而钱币以埃雷特纳家之名铸造（1359年、1366年）：宗主属名义（I5）。埃雷特纳之侄穆塔哈尔滕以铸币与呼图白宣示主权（1379年），'
        '与卡迪·布尔汉丁交战至1385年议和，1387年起奉帖木儿；巴耶济德一世曾短暂俘之（1401年）。1410年终：卡拉·优素福围城四十五日，自穆塔哈尔滕之孙谢赫·哈桑手中取埃尔津詹（哈菲兹·阿布鲁；D3 a）。'
        '旧数据之终年1403年为穆塔哈尔滕卒年。' + T_A[1] + '1348年（帕纳雷托斯《特拉比松编年史》）。')
SPN(ERZ, 1, 'enwiki', EZ1, EZ1z, start=1348, end=1410, start_precision='circa', end_precision='exact')
d.set_polity(ERZ, enwiki='Emirate of Erzincan', wikidata='Q1254667', present_day_codes='TUR', founder_en='Ahi Ayna', founder_zh='阿希·艾纳', source=W)
rp(ERZ, [P(1348, 1379, 'Ahi Ayna and Pir Husayn', '阿希·艾纳与皮尔·侯赛因',
           'From Ahi Ayna\'s first record (c. 1348): the siege of Trebizond, the Georgian campaign (1361), Pir Husayn\'s seizure of Bayburt (1362), until his death (1379).',
           '自阿希·艾纳首见（约1348年）起：围特拉比松，征格鲁吉亚（1361年），皮尔·侯赛因取拜布尔特（1362年），至其卒（1379年）止。'),
         P(1379, 1410, 'Mutahharten and his grandsons', '穆塔哈尔滕及其诸孙',
           'From Mutahharten\'s declaration of sovereignty (1379): the war with Kadi Burhan al-Din, Timur\'s suzerainty, Bayezid I\'s raid (1401), the grandsons, until Qara Yusuf\'s conquest (1410).',
           '自穆塔哈尔滕宣示主权（1379年）起：与卡迪·布尔汉丁之战，奉帖木儿，巴耶济德一世来袭（1401年），诸孙，至卡拉·优素福征服（1410年）止。')], src='enwiki')

# Dulkadir (P00641)
DU1 = ('The Dulkadirids (Dhu\'l-Qadrids), a Turkmen house of the Bozok tribes in the Taurus and the upper Euphrates, with their centres at Elbistan and '
       'Maraş. Starts in 1337, when Zayn al-Din Qaraja took Elbistan and was made na\'ib (governor) by the Mamluk sultan an-Nasir Muhammad (Bosworth: '
       '738/1337; enwiki). The Mamluks and later the Ottomans backed rival princes of the house (Shah Budak against Shah Suwar) and executed rebels '
       '(Qaraja, 1353), but the succession stayed in the house and the beys made their own wars (Shah Suwar\'s war with the Mamluks, 1468–1472): '
       'investiture (I5 V1, S30). Ends in 1515, when Selim I defeated and killed Ala al-Dawla at Turnadağ and installed Ali, son of Shah Suwar, as an '
       'Ottoman sanjak-bey: a prince of the house, but one who made war only on Ottoman orders (I5 V3). Nominal end: 1522 (Ali\'s execution and direct '
       'Ottoman rule; Bosworth: annexation 928/1521). ' + T_A[0] + '1337 (the Mamluk chronicles on Qaraja\'s appointment).')
DU1z = ('杜勒卡迪尔家（祖勒卡德尔家），托罗斯山与幼发拉底河上游博佐克诸部之突厥曼家族，以埃尔比斯坦与马拉什为中心。1337年为始：宰因丁·卡拉贾取埃尔比斯坦，受马穆鲁克苏丹纳赛尔·穆罕默德任为纳伊卜（总督）'
        '（博斯沃思：伊历738年／1337年；英文维基）。马穆鲁克与其后之奥斯曼扶植宗室中之对立者（沙·布达克与沙·苏瓦尔），并诛叛者（卡拉贾，1353年），然继承始终在本家，诸贝伊自行征战（沙·苏瓦尔与马穆鲁克之战，1468—1472年）：'
        '属册封（I5 V1，S30）。1515年终：塞利姆一世于图尔纳达格败杀阿拉·道拉，立沙·苏瓦尔之子阿里为奥斯曼桑贾克贝伊；阿里虽为宗室，惟奉奥斯曼之命征战（I5 V3）。'
        '名义终止：1522年（阿里被处死，奥斯曼直辖；博斯沃思：伊历928年／1521年吞并）。' + T_A[1] + '1337年（马穆鲁克编年史记卡拉贾之任命）。')
SPN(DUL, 1, 'enwiki;' + NDUL, DU1, DU1z, start=1337, end=1515)
d.set_polity(DUL, enwiki='Beylik of Dulkadir', wikidata='Q1264808', present_day_codes='TUR', founder_en='Zayn al-Din Qaraja', founder_zh='宰因丁·卡拉贾', source=W)
rp(DUL, [P(1337, 1399, 'Qaraja, Khalil and Sha\'ban Suli', '卡拉贾、哈利勒与沙班·苏利',
           'From Qaraja\'s appointment (1337): Darende and Malatya, Qaraja\'s revolt and execution (1353), Khalil\'s wars with the Mamluks (1381), Sha\'ban Suli, until Mehmed\'s accession (1399).',
           '自卡拉贾受任（1337年）起：达伦德与马拉蒂亚，卡拉贾叛而被诛（1353年），哈利勒与马穆鲁克之战（1381年），沙班·苏利，至穆罕默德即位（1399年）止。'),
         P(1399, 1454, 'Nasir al-Din Mehmed and Süleyman', '纳西尔丁·穆罕默德与苏莱曼',
           'From Mehmed\'s accession (1399): Timur\'s invasion, Kayseri won and lost, marriages with the Ottoman house, until Süleyman\'s death (1454).',
           '自穆罕默德即位（1399年）起：帖木儿入侵，开塞利得而复失，与奥斯曼家联姻，至苏莱曼卒（1454年）止。'),
         P(1454, 1480, 'Between Cairo and Istanbul', '介于开罗与伊斯坦布尔之间',
           'From Malik Arslan\'s accession (1454): Shah Budak and Shah Suwar as the candidates of Cairo and Istanbul, Shah Suwar\'s war with the Mamluks (1468–1472), until Ala al-Dawla\'s accession (1480).',
           '自马利克·阿尔斯兰即位（1454年）起：沙·布达克与沙·苏瓦尔分为开罗与伊斯坦布尔所扶，沙·苏瓦尔与马穆鲁克之战（1468—1472年），至阿拉·道拉即位（1480年）止。'),
         P(1480, 1515, 'Ala al-Dawla', '阿拉·道拉',
           'From Ala al-Dawla\'s accession (1480): the Ottoman–Mamluk war (1485–1491), wars with the Safavids (1507), until Turnadağ (1515).',
           '自阿拉·道拉即位（1480年）起：奥斯曼—马穆鲁克之战（1485—1491年），与萨法维家交战（1507年），至图尔纳达格之战（1515年）止。')], src='enwiki;' + NDUL)

# Ramadanids (P00687; D4 a)
RA1 = ('The Ramadanids, a Turkmen house of the Yüreğir (Üçok Oghuz) in Cilicia, with their capital at Adana, a buffer between the Mamluks and the '
       'Ottomans. Ramadan Beg was made emir of the Turkmens by the Mamluk sultan (1352). Starts c. 1378, when his son Ibrahim I is first recorded as '
       'lord of Adana (Bosworth: by 780/1378), the Mamluks having taken Adana (1359) and ended Armenian Cilicia (1375) with the Turkmens\' help; the '
       'Mamluks kept their own garrisons at Tarsus, Ayas and Sis. The beys held the office of na\'ib of Adana under Mamluk confirmation, rose against '
       'the Mamluks with the Dulkadirids and Karamanids (Ibrahim I was executed in 1383, Ibrahim II in 1427) and made their own wars (Ahmad took Tarsus '
       'from Karaman, 1415); the office passed within the house: investiture (I5 V1, the Rus model of S30; D4 a). The legacy span (1397–1517) dated '
       'their "de facto independence" from c. 1397. Ends in 1516, when Selim I imposed Ottoman suzerainty on his way to Syria and the later beys governed '
       'Adana as Ottoman sanjak-beys (I5 V3; Bosworth: 922/1516). Nominal start: 1352 (Ramadan Beg made emir of the Turkmens). Nominal end: 1608 '
       '(Adana made an eyalet under governors from Istanbul). ' + T_A[0] + '1378 (the Mamluk sources on Ibrahim at Adana).')
RA1z = ('拉马丹家，奇里乞亚之于雷吉尔部（乌古斯三箭支）突厥曼家族，都阿达纳，为马穆鲁克与奥斯曼间之缓冲。拉马丹贝伊受马穆鲁克苏丹任为突厥曼人之埃米尔（1352年）。约1378年为始：其子易卜拉欣一世首见为阿达纳之主'
        '（博斯沃思：伊历780年／1378年前），此前马穆鲁克借突厥曼人之助取阿达纳（1359年）并终结奇里乞亚亚美尼亚（1375年）；马穆鲁克于塔尔苏斯、阿亚斯与西斯自置驻军。诸贝伊经马穆鲁克确认任阿达纳纳伊卜，'
        '曾与杜勒卡迪尔家及卡拉曼家共叛马穆鲁克（易卜拉欣一世1383年、易卜拉欣二世1427年被处死），亦自行征战（艾哈迈德1415年自卡拉曼取塔尔苏斯）；其职在本家相传：属册封（I5 V1，S30之罗斯模式；D4 a）。'
        '旧数据（1397—1517年）以约1397年为其“事实独立”之始。1516年终：塞利姆一世赴叙利亚途中加以奥斯曼宗主权，其后诸贝伊为奥斯曼桑贾克贝伊治阿达纳（I5 V3；博斯沃思：伊历922年／1516年）。'
        '名义起始：1352年（拉马丹贝伊受任为突厥曼人之埃米尔）。名义终止：1608年（阿达纳改为行省，总督由伊斯坦布尔委派）。' + T_A[1] + '1378年（马穆鲁克史料记易卜拉欣据阿达纳）。')
SPN(RAM, 1, 'enwiki;' + NRAM + ';' + RU, RA1, RA1z, start=1378, end=1516, start_precision='circa', end_precision='exact')
d.set_polity(RAM, enwiki='Ramadanid Emirate', wikidata='Q2261321', present_day_codes='TUR', founder_en='Ramadan Beg', founder_zh='拉马丹贝伊', source=W)
rp(RAM, [P(1378, 1417, 'Ibrahim I and Ahmad', '易卜拉欣一世与艾哈迈德',
           'From Ibrahim I\'s first record at Adana (c. 1378): the victory over the Mamluks at the Syrian Gates (1379), Ibrahim\'s execution (1383), Ahmad as na\'ib of Adana, Tarsus taken from Karaman (1415), until Ahmad\'s death (1417).',
           '自易卜拉欣一世首见于阿达纳（约1378年）起：于叙利亚门败马穆鲁克（1379年），易卜拉欣被处死（1383年），艾哈迈德任阿达纳纳伊卜，自卡拉曼取塔尔苏斯（1415年），至艾哈迈德卒（1417年）止。'),
         P(1417, 1480, 'The Mamluk na\'ibs of Adana', '马穆鲁克之阿达纳纳伊卜',
           'From Ibrahim II\'s accession (c. 1417): his revolt with Karaman and execution (1427), Mehmed, Eylük\'s death against the Varsak (1440), Dündar, Shah Suwar\'s war, until Khalil\'s accession (1480).',
           '自易卜拉欣二世即位（约1417年）起：其与卡拉曼共叛而被诛（1427年），穆罕默德，埃伊吕克战殁于瓦尔萨克人（1440年），东达尔，沙·苏瓦尔之战，至哈利勒即位（1480年）止。'),
         P(1480, 1516, 'Khalil and Mahmud between Mamluks and Ottomans', '介于马穆鲁克与奥斯曼间之哈利勒与马哈茂德',
           'From Khalil\'s accession (1480): Ottoman Adana (1485), the Ottoman–Mamluk war (1485–1491), Mahmud and Selim, until Selim I imposed Ottoman suzerainty (1516).',
           '自哈利勒即位（1480年）起：奥斯曼取阿达纳（1485年），奥斯曼—马穆鲁克之战（1485—1491年），马哈茂德与塞利姆，至塞利姆一世加以奥斯曼宗主权（1516年）止。')], src='enwiki;' + NRAM)

# Jalayirids (P00638)
JA1 = ('The Jalayirids, a Mongol house of the Jalayir tribe, successors to the Ilkhans in Iraq and Azerbaijan, with their capitals at Baghdad and Tabriz. '
       'Starts in 1336, when Hasan Buzurg, Ilkhanid governor of Anatolia, defeated the Oirat Ali Padshah (July 1336) and raised the Hülegüid Muhammad '
       'Khan at Tabriz (enwiki: 1336–1356; Iranica); he ruled through puppet khans (Bosworth: until 747/1346), the Ilkhanate having ended in 1335 (S202), '
       'and kept Baghdad after the Chobanids drove him from Azerbaijan (1338) (Bosworth dates the line from 740/1340). Shaykh Uways ruled in his own name, '
       'took Tabriz (1360) and was overlord of the Muzaffarids and the Shirvanshahs. Timur took Baghdad in 1393; Ahmad returned in 1394 with Mamluk help '
       '(a break of under a year). The first span ends in 1401, when Timur stormed Baghdad after Ahmad\'s flight. Nominal start: 1335 (Abu Sa\'id\'s death; '
       'the legacy date). ' + T_A[0] + '1336 (coins struck for Hasan Buzurg\'s khans; Hafiz-i Abru).')
JA1z = ('札剌亦儿家，蒙古札剌亦儿部之家族，继伊儿汗据伊拉克与阿塞拜疆，以巴格达与大不里士为都。1336年为始：伊儿汗之安纳托利亚总督哈桑·布祖尔格败瓦剌之阿里·帕迪沙（1336年7月），于大不里士立旭烈兀后裔穆罕默德汗'
        '（英文维基：1336—1356年；《伊朗百科全书》）；其以傀儡诸汗为号（博斯沃思：至伊历747年／1346年），时伊儿汗国已于1335年终（S202），丘拜尼家逐之出阿塞拜疆（1338年）后仍据巴格达（博斯沃思自伊历740年／1340年起计）。'
        '谢赫·乌维斯以己名统治，取大不里士（1360年），为穆扎法尔家与希尔万沙之宗主。帖木儿1393年取巴格达；艾哈迈德1394年借马穆鲁克之助复归（中断不足一年）。第一段于1401年终：艾哈迈德出奔后帖木儿攻破巴格达。'
        '名义起始：1335年（不赛因卒；旧数据之年）。' + T_A[1] + '1336年（为哈桑·布祖尔格所立诸汗所铸钱币；哈菲兹·阿布鲁）。')
JA2 = ('After a gap (1401–1405: Timurid rule in Baghdad; Ahmad in exile and in Mamluk prison, with a brief return in 1402), Ahmad, released after Timur\'s '
       'death, retook Baghdad (late 1405) and held Tabriz 1406–1410; Qara Yusuf killed him (1410) and took Baghdad (1411). His kinsmen held Hilla, Wasit, '
       'Basra and Shushtar as vassals of the Timurid Shah Rukh, with their own succession. Ends in 1431, when Husayn II was killed after the Qara Qoyunlu '
       'prince Ispan took Hilla (9 November 1431; Bosworth: 835/1432).')
JA2z = ('经中断（1401—1405年：帖木儿家据巴格达；艾哈迈德流亡并囚于马穆鲁克，1402年曾短暂复归）后，帖木儿卒而艾哈迈德获释，收复巴格达（1405年末），1406—1410年据大不里士；卡拉·优素福杀之（1410年）并取巴格达（1411年）。'
        '其宗人为帖木儿家沙哈鲁之附庸据希拉、瓦西特、巴士拉与舒什塔尔，自有继承。1431年终：黑羊王朝王子伊斯潘取希拉后侯赛因二世被杀（1431年11月9日；博斯沃思：伊历835年／1432年）。')
SPN(JAL, 1, 'enwiki;' + NJAL, JA1, JA1z, start=1336, end=1401)
SPN(JAL, 2, 'enwiki;' + NJAL, JA2, JA2z, tag=False, start=1405, end=1431)
d.set_polity(JAL, enwiki='Jalayirid Sultanate', wikidata='Q866716', present_day_codes='IRQ;IRN;AZE', founder_en='Hasan Buzurg', founder_zh='哈桑·布祖尔格', source=W)
rp(JAL, [P(1336, 1356, 'Hasan Buzurg and the puppet khans', '哈桑·布祖尔格与傀儡诸汗',
           'From Hasan Buzurg\'s victory over Ali Padshah (1336): the puppet khans, Tabriz lost to the Chobanids (1338), Baghdad and the Oirats of Diyar Bakr, until his death (1356).',
           '自哈桑·布祖尔格败阿里·帕迪沙（1336年）起：傀儡诸汗，大不里士失于丘拜尼家（1338年），巴格达与迪亚巴克尔之瓦剌，至其卒（1356年）止。'),
         P(1356, 1382, 'Shaykh Uways and Husayn I', '谢赫·乌维斯与侯赛因一世',
           'From Uways\'s accession (1356): Tabriz taken (1360), Shiraz (1364), the battle of Muş (1366), the Shirvanshahs as vassals, the Jalayirid school of painting, Husayn I, until his murder (1382).',
           '自乌维斯即位（1356年）起：取大不里士（1360年），设拉子（1364年），穆什之战（1366年），希尔万沙为附庸，札剌亦儿画派，侯赛因一世，至其遇害（1382年）止。'),
         P(1382, 1401, 'Sultan Ahmad and Timur', '苏丹艾哈迈德与帖木儿',
           'From Ahmad\'s accession (1382): Bayazid\'s rival rule, Tabriz lost to Toqtamish and Timur (1385–1386), Timur\'s capture of Baghdad (1393) and Ahmad\'s return (1394), until Timur stormed Baghdad (1401).',
           '自艾哈迈德即位（1382年）起：巴亚济德之对立统治，大不里士失于脱脱迷失与帖木儿（1385—1386年），帖木儿取巴格达（1393年）与艾哈迈德复归（1394年），至帖木儿攻破巴格达（1401年）止。'),
         P(1405, 1431, 'Restoration and the remnant in lower Iraq', '复国与下伊拉克之残部',
           'From Ahmad\'s return to Baghdad (1405): Tabriz (1406–1410), Ahmad\'s death (1410), the loss of Baghdad (1411), the princes in Hilla, Wasit and Shushtar under Shah Rukh, until Husayn II\'s death (1431).',
           '自艾哈迈德复归巴格达（1405年）起：大不里士（1406—1410年），艾哈迈德卒（1410年），失巴格达（1411年），沙哈鲁宗主下据希拉、瓦西特与舒什塔尔之诸王子，至侯赛因二世死（1431年）止。')], src='enwiki;' + NJAL)

# Qara Qoyunlu (P00672; D5 a)
QQ1 = ('The Qara Qoyunlu (Black Sheep), a Turkmen confederation led by the Baharlu clan of the Yıva Oghuz, wintering round Mosul and summering north of '
       'Lake Van. Starts c. 1351, when Bayram Khwaja, in the service of the Turkmen warlord Husayn Beg, displaced him after the murder of the Sutayid Pir '
       'Muhammad and held Erciş and, through his brother, Mosul (Bosworth: 752/1351; enwiki "Bayram Khwaja"; D5 a). Shaykh Uways defeated him at Muş '
       '(1366) and Husayn I made the confederation a Jalayirid vassal (1374); the house kept its own succession and wars (Qara Muhammad\'s attack on Mardin '
       'and the Artuqid submission, 1384): vassalage (I5). Qara Muhammad broke with the Jalayirids (1382). The first span ends in 1400, when Timur defeated '
       'Qara Yusuf, who fled to the Ottomans and to Syria. Nominal start: 1374 (the legacy date: Bayram Khwaja\'s conquests and the Jalayirid vassalage). '
       + T_A[0] + '1366 (the Jalayirid chronicle of Abu Bakr al-Qutbi al-Ahri on the battle of Muş).')
QQ1z = ('黑羊王朝（卡拉·科雍卢），乌古斯伊瓦部巴哈尔卢氏所领之突厥曼部落联盟，冬居摩苏尔一带，夏居凡湖以北。约1351年为始：突厥曼军阀侯赛因贝伊之部属拜拉姆·霍贾于苏台家之皮尔·穆罕默德遇害后取而代之，'
        '据埃尔吉什，并由其弟据摩苏尔（博斯沃思：伊历752年／1351年；英文维基“拜拉姆·霍贾”；D5 a）。谢赫·乌维斯败之于穆什（1366年），侯赛因一世使此联盟为札剌亦儿附庸（1374年）；此家自有继承、自行征战'
        '（卡拉·穆罕默德攻马尔丁，阿尔图格家降附，1384年）：属附庸（I5）。卡拉·穆罕默德与札剌亦儿家决裂（1382年）。第一段于1400年终：帖木儿败卡拉·优素福，后者投奥斯曼并奔叙利亚。'
        '名义起始：1374年（旧数据之年：拜拉姆·霍贾之征服与札剌亦儿附庸）。' + T_A[1] + '1366年（札剌亦儿家阿布·伯克尔·库特比·阿赫里之史书记穆什之战）。')
QQ2 = ('After a gap (1400–1405: Timur\'s conquest; Qara Yusuf in exile and in Mamluk prison), Qara Yusuf, released after Timur\'s death, recovered Van (1405) '
       'and Tabriz (1406), killed Ahmad Jalayir (1410) and took Baghdad (1411). Under Iskandar the Timurid Shah Rukh invaded three times (1420–1421, 1429, '
       '1434–1435) and set up Iskandar\'s brother Jahan Shah as his vassal (1436–1447): a prince of the house chosen by the overlord, investiture (I5 V1). '
       'Jahan Shah took the titles of sultan and khan after Shah Rukh\'s death (1447) and conquered Iraq, Fars and Kerman. Ends in 1469, when Uzun Hasan of '
       'the Aq Qoyunlu, who had killed Jahan Shah at Chapakchur (1467), defeated Hasan Ali, who took his own life; Abu Yusuf held Fars for a few months '
       '(Bosworth: 874/1469; the legacy end is 1468).')
QQ2z = ('经中断（1400—1405年：帖木儿征服；卡拉·优素福流亡并囚于马穆鲁克）后，帖木儿卒而卡拉·优素福获释，收复凡城（1405年）与大不里士（1406年），杀艾哈迈德·札剌亦儿（1410年）并取巴格达（1411年）。'
        '伊斯坎达尔时帖木儿家沙哈鲁三度来侵（1420—1421年、1429年、1434—1435年），立其弟贾汗·沙为附庸（1436—1447年）：宗主于本家中择立，属册封（I5 V1）。沙哈鲁卒（1447年）后贾汗·沙称苏丹与可汗，'
        '征服伊拉克、法尔斯与克尔曼。1469年终：曾于查帕克丘尔杀贾汗·沙（1467年）之白羊王朝乌宗·哈桑败哈桑·阿里，后者自尽；阿布·优素福据法尔斯数月（博斯沃思：伊历874年／1469年；旧数据终于1468年）。')
SPN(QQ, 1, 'enwiki;' + NQQ, QQ1, QQ1z, start=1351, end=1400, start_precision='circa', end_precision='exact')
SPN(QQ, 2, 'enwiki;' + NQQ, QQ2, QQ2z, tag=False, start=1405, end=1469)
d.set_polity(QQ, enwiki='Qara Qoyunlu', wikidata='Q324470', present_day_codes='IRN;IRQ;AZE;TUR;ARM', founder_en='Bayram Khwaja', founder_zh='拜拉姆·霍贾', source=W)
rp(QQ, [P(1351, 1382, 'Bayram Khwaja and the Jalayirid vassalage', '拜拉姆·霍贾与札剌亦儿附庸',
          'From Bayram Khwaja\'s seizure of power (c. 1351): Mosul and Erciş, the defeat at Muş (1366), the conquests of 1374 and the Jalayirid vassalage, Qara Muhammad, until the break with the Jalayirids (1382).',
          '自拜拉姆·霍贾夺权（约1351年）起：摩苏尔与埃尔吉什，穆什之败（1366年），1374年之征服与札剌亦儿附庸，卡拉·穆罕默德，至与札剌亦儿家决裂（1382年）止。'),
        P(1382, 1400, 'Qara Muhammad and Qara Yusuf', '卡拉·穆罕默德与卡拉·优素福',
          'From the break with the Jalayirids (1382): Mardin\'s submission (1384), Qara Yusuf\'s accession (1389), resistance to Timur, until Timur\'s victory (1400).',
          '自与札剌亦儿家决裂（1382年）起：马尔丁降附（1384年），卡拉·优素福即位（1389年），抗帖木儿，至帖木儿获胜（1400年）止。'),
        P(1405, 1420, 'Qara Yusuf\'s conquests', '卡拉·优素福之征服',
          'From Qara Yusuf\'s return (1405): Nakhchivan (1406) and Sardrud (1408), Ahmad Jalayir\'s death (1410), Baghdad (1411), Mardin, Armenia and Georgia, until his death (1420).',
          '自卡拉·优素福复归（1405年）起：纳希切万（1406年）与萨尔德鲁德（1408年），艾哈迈德·札剌亦儿之死（1410年），巴格达（1411年），马尔丁、亚美尼亚与格鲁吉亚，至其卒（1420年）止。'),
        P(1420, 1447, 'Iskandar and Timurid suzerainty', '伊斯坎达尔与帖木儿家宗主',
          'From Qara Yusuf\'s death (1420): Shah Rukh\'s three campaigns, Iskandar\'s wars, Jahan Shah as Timurid vassal (1436), until Shah Rukh\'s death (1447).',
          '自卡拉·优素福卒（1420年）起：沙哈鲁三度出征，伊斯坎达尔之战，贾汗·沙为帖木儿家附庸（1436年），至沙哈鲁卒（1447年）止。'),
        P(1447, 1469, 'Jahan Shah\'s empire', '贾汗·沙之帝国',
          'From Shah Rukh\'s death (1447): Jahan Shah as sultan and khan, Iraq, Fars and Kerman, Herat (1458), the Blue Mosque of Tabriz, until the Aq Qoyunlu conquest (1469).',
          '自沙哈鲁卒（1447年）起：贾汗·沙称苏丹与可汗，伊拉克、法尔斯与克尔曼，赫拉特（1458年），大不里士蓝色清真寺，至白羊王朝征服（1469年）止。')], src='enwiki;' + NQQ)

# Aq Qoyunlu (P00674; D6 a)
AQ1 = ('The Aq Qoyunlu (White Sheep), a Turkmen confederation led by the Bayandur clan, centred on Diyarbakır and later ruling eastern Anatolia, Azerbaijan, '
       'Iraq and western Iran from Tabriz. Tur Ali Beg raided Trebizond in the 1340s and the house intermarried with the Grand Komnenoi. Starts c. 1396, '
       'when Qara Yuluk Osman became the de facto head of the confederation (Bosworth: 798/1396; his brother Ahmad nominal head until 1403); Kadi Burhan '
       'al-Din had granted the Aq Qoyunlu the country round Bayburt (1395), and Qara Osman broke with him and killed him (1398) (D6 a). He fought for Timur '
       'at Ankara and received Diyar Bakr (1402); the house kept its own succession under Timurid suzerainty. Uzun Hasan destroyed the Qara Qoyunlu (1467–1469) '
       'and the Timurid Abu Sa\'id (1469) but was beaten by the Ottomans at Otlukbeli (1473). After Ya\'qub (d. 1490) the princes fought over the succession; '
       'the division of 1500 between Alvand and Murad lasted under a year before Shah Ismail defeated Alvand at Sharur (1501): a phase, not a partition. '
       'Ends in 1508, when the Safavids took Baghdad and Murad fled to the Ottomans (Bosworth: 914/1508). Nominal start: 1378 (the legacy and enwiki date). '
       + T_A[0] + '1396 (Astarabadi, Bazm u Razm, on Qara Osman).')
AQ1z = ('白羊王朝（阿克·科雍卢），巴扬杜尔氏所领之突厥曼部落联盟，以迪亚巴克尔为中心，后自大不里士统治东安纳托利亚、阿塞拜疆、伊拉克与伊朗西部。图尔·阿里贝伊1340年代袭特拉比松，此家与大科穆宁家联姻。'
        '约1396年为始：卡拉·尤鲁克·奥斯曼为联盟之实际首领（博斯沃思：伊历798年／1396年；其兄艾哈迈德名义为首至1403年）；卡迪·布尔汉丁曾以拜布尔特一带授白羊部（1395年），卡拉·奥斯曼与之决裂并杀之（1398年）（D6 a）。'
        '其为帖木儿战于安卡拉，受封迪亚巴克尔（1402年）；此家于帖木儿家宗主下自有继承。乌宗·哈桑灭黑羊王朝（1467—1469年）并败杀帖木儿家之卜撒因（1469年），然于奥特卢克贝利败于奥斯曼（1473年）。'
        '叶尔孤白（卒于1490年）后诸王子争位；1500年阿尔万德与穆拉德之分治不足一年，即有伊斯玛仪沙于沙鲁尔败阿尔万德（1501年）：作一阶段，非分割。1508年终：萨法维家取巴格达，穆拉德奔奥斯曼（博斯沃思：伊历914年／1508年）。'
        '名义起始：1378年（旧数据与英文维基之年）。' + T_A[1] + '1396年（阿斯塔拉巴迪《宴与战》记卡拉·奥斯曼）。')
SPN(AQ, 1, 'enwiki;' + NAQ, AQ1, AQ1z, start=1396, end=1508, start_precision='circa', end_precision='exact')
d.set_polity(AQ, enwiki='Aq Qoyunlu', wikidata='Q555994', present_day_codes='TUR;IRN;IRQ;AZE;ARM', founder_en='Qara Yuluk Osman', founder_zh='卡拉·尤鲁克·奥斯曼', source=W)
rp(AQ, [P(1396, 1435, 'Qara Osman', '卡拉·奥斯曼',
          'From Qara Osman\'s leadership (c. 1396): the killing of Kadi Burhan al-Din (1398), Ankara and the grant of Diyar Bakr (1402), wars with the Qara Qoyunlu, until his death (1435).',
          '自卡拉·奥斯曼为首（约1396年）起：杀卡迪·布尔汉丁（1398年），安卡拉之战与受封迪亚巴克尔（1402年），与黑羊王朝交战，至其卒（1435年）止。'),
        P(1435, 1457, 'The succession wars', '继承之战',
          'From Qara Osman\'s death (1435): Ali, Hamza and Jahangir against their kinsmen, Qılıç Arslan in eastern Anatolia, Uzun Hasan\'s rise, until he took Amid (1457).',
          '自卡拉·奥斯曼卒（1435年）起：阿里、哈姆扎与贾汗吉尔与宗人相争，吉利奇·阿尔斯兰据东安纳托利亚，乌宗·哈桑崛起，至其取阿米德（1457年）止。'),
        P(1457, 1478, 'Uzun Hasan', '乌宗·哈桑',
          'From Uzun Hasan\'s rule at Amid (1457): Hisn Kayfa, Chapakchur (1467), the Qara Qoyunlu lands and Tabriz, Abu Sa\'id\'s defeat (1469), Venice, Otlukbeli (1473), until his death (1478).',
          '自乌宗·哈桑据阿米德（1457年）起：希斯恩凯法，查帕克丘尔（1467年），黑羊王朝之地与大不里士，败卜撒因（1469年），威尼斯，奥特卢克贝利（1473年），至其卒（1478年）止。'),
        P(1478, 1490, 'Ya\'qub', '叶尔孤白',
          'From Ya\'qub\'s victory over Khalil (1478): the court of Tabriz, the defeat of Shaykh Haydar (1488), until his death (1490).',
          '自叶尔孤白败哈利勒（1478年）起：大不里士宫廷，败谢赫·海达尔（1488年），至其卒（1490年）止。'),
        P(1490, 1508, 'Fragmentation and the Safavid conquest', '分裂与萨法维征服',
          'From Ya\'qub\'s death (1490): Baysunghur, Rustam, Ahmad Gövde, the division of 1500, Sharur (1501), Murad in Fars and Iraq, until the Safavids took Baghdad (1508).',
          '自叶尔孤白卒（1490年）起：拜宋豁儿，鲁斯塔姆，艾哈迈德·格夫代，1500年之分治，沙鲁尔之战（1501年），穆拉德据法尔斯与伊拉克，至萨法维家取巴格达（1508年）止。')], src='enwiki;' + NAQ)

# ------------------------------------------------------------------ 2. adds (S184 C191, C192, C195; chronological by start)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'TUR', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]

# --- Beylik of Hacıemir (Emirate of Chalybia) (S184 C192; D7 a)
HA_EN = ('S184 C192 (S205 D7 a). The beylik of the Hacıemiroğulları (Bayramoğulları), Çepni Turkmens in the Pontic mountains west of Trebizond, called '
         'the emirate of Chalybia by the Greeks; its first seat was Kale near Mesudiye, later Eskipazar by Ordu. Starts c. 1313, when Bayram Beg, who had '
         'taken the castle of Milas (Mesudiye), is first recorded raiding the empire of Trebizond (Panaretos); enwiki dates its independence to the '
         'Ilkhanid civil war of 1335–1336. The beys made their own wars and marriages with the Grand Komnenoi (Hacı Emir married Theodora, sister of '
         'Alexios III, 1358), and no source makes them anyone\'s vassal before 1386 (ruwiki, after Shukurov). Süleyman allied with Kadi Burhan al-Din '
         '(1386), took Giresun (1396) and accepted Ottoman suzerainty (1398), a tributary keeping his throne (a phase, as Candar in S204 D2 a). After the '
         'battle of Ankara Hacı Emir II (Clavijo\'s "Arzamir", with 10,000 horsemen, tributary to Timur, 1404) ruled on his own. Ends c. 1427, when the '
         'Ottomans annexed the beylik (enwiki; perhaps through Yörgüç Pasha of Amasya). Nominal start: 1301 (Bayram\'s capture of Milas, by Turkish '
         'tradition; the Çepni chief Kuştoğan was taken by Alexios II at Kerasous that year). ' + T_A[0] + '1313 (Panaretos, Chronicle of Trebizond).')
HA_ZH = ('S184 C192（S205 D7 a）。哈吉埃米尔家（拜拉姆家）之侯国，特拉比松以西本都山中之切普尼突厥曼人，希腊人称为哈利比亚酋长国；初驻梅苏迪耶附近之卡莱，后驻奥尔杜旁之埃斯基帕扎尔。约1313年为始：'
         '已取米拉斯（梅苏迪耶）堡之拜拉姆贝伊首见于袭特拉比松帝国（帕纳雷托斯）；英文维基以1335—1336年伊儿汗内战为其独立之年。诸贝伊自行征战，与大科穆宁家联姻（1358年哈吉·埃米尔娶阿历克塞三世之妹狄奥多拉），'
         '1386年前无史料称其为任何人之附庸（俄文维基，据舒库罗夫）。苏莱曼与卡迪·布尔汉丁结盟（1386年），取吉雷松（1396年），奉奥斯曼宗主（1398年），为保有其位之纳贡者（作一阶段，同S204 D2 a之詹达尔）。'
         '安卡拉之战后哈吉·埃米尔二世（克拉维霍所记之“阿尔扎米尔”，拥骑兵一万，向帖木儿纳贡，1404年）自立。约1427年奥斯曼吞其国而终（英文维基；或由阿马西亚之约尔居奇帕夏为之）。'
         '名义起始：1301年（据土耳其传统拜拉姆取米拉斯；是年切普尼首领库什托安于克拉苏斯为阿历克塞二世所擒）。' + T_A[1] + '1313年（帕纳雷托斯《特拉比松编年史》）。')
HAC = add('hac', {'name_en': 'Beylik of Hacıemir', 'name_zh': '哈吉埃米尔侯国', 'enwiki': 'Emirate of Chalybia', 'wikidata': 'Q24901388',
                  'founder_en': 'Bayram Beg', 'founder_zh': '拜拉姆贝伊'},
          [SP(1313, 1427, 'enwiki;' + RU, HA_EN, HA_ZH, cert='probable', sp='circa', ep='circa')],
          [P(1313, 1386, 'Bayram Beg and Hacı Emir', '拜拉姆贝伊与哈吉·埃米尔',
             'From Bayram\'s first raid on Trebizond (c. 1313): Fatsa and Ünye (1347), the siege of Trebizond (1348), Hacı Emir\'s Trapezuntine marriage (1358), the war with his son, until Süleyman took power (1386).',
             '自拜拉姆首袭特拉比松（约1313年）起：法特萨与云耶（1347年），围特拉比松（1348年），哈吉·埃米尔与特拉比松联姻（1358年），父子之战，至苏莱曼掌权（1386年）止。'),
           P(1386, 1402, 'Süleyman, Kadi Burhan al-Din and the Ottomans', '苏莱曼、卡迪·布尔汉丁与奥斯曼',
             'From Süleyman\'s victory (1386): Taceddin\'s death, the capital moved to Ordu, Giresun (1396), Ottoman suzerainty (1398), until the battle of Ankara (1402).',
             '自苏莱曼获胜（1386年）起：塔杰丁战死，迁都奥尔杜，取吉雷松（1396年），奉奥斯曼宗主（1398年），至安卡拉之战（1402年）止。'),
           P(1402, 1427, 'Hacı Emir II', '哈吉·埃米尔二世',
             'From the battle of Ankara (1402): Clavijo\'s "Arzamir" tributary to Timur, the Ottoman civil war, until the Ottoman annexation (c. 1427).',
             '自安卡拉之战（1402年）起：克拉维霍所记向帖木儿纳贡之“阿尔扎米尔”，奥斯曼内战，至奥斯曼吞并（约1427年）止。')],
          'enwiki;' + RU, TAG[0] + 'S184 C192 (D7 a)')

# --- Beylik of Taceddin (Emirate of Limnia) (S184 C192, C195; D7 a)
TA_EN = ('S184 C192, C195 (S205 D7 a). The beylik of the Taceddinoğulları at Niksar in the Canik country, reaching the Black Sea at Limnia (the Iris delta), '
         'called the emirate of Limnia by the Greeks. Starts c. 1348, when Taceddin succeeded his father Doğan Şah (Bosworth: c. 749/1348); Panaretos records '
         'him from 1362. Taceddin married Eudokia, daughter of Alexios III of Trebizond (1379), fought Kadi Burhan al-Din, who sacked Niksar, and fell '
         'attacking Süleyman of Hacıemir (24 October 1386). His son Mahmud recovered part of the lands, acknowledged Kadi Burhan al-Din while encouraging '
         'Bayezid I against him, and lost the west to his brother Alp Arslan (1393–1394). The first span ends in 1398, when Mahmud entered Ottoman service '
         'after Kadi Burhan al-Din\'s death (Bosworth: Ottoman annexation 800/1398). ' + T_A[0] + '1362 (Panaretos, Chronicle of Trebizond).')
TA_ZH = ('S184 C192、C195（S205 D7 a）。尼克萨尔之塔杰丁家侯国，在贾尼克地区，于利姆尼亚（伊里斯河三角洲）抵黑海，希腊人称为利姆尼亚酋长国。约1348年为始：塔杰丁继其父多安·沙（博斯沃思：约伊历749年／1348年）；'
         '帕纳雷托斯自1362年起记之。塔杰丁娶特拉比松阿历克塞三世之女欧多基娅（1379年），与劫掠尼克萨尔之卡迪·布尔汉丁交战，攻哈吉埃米尔之苏莱曼时战死（1386年10月24日）。其子马哈茂德收复部分领地，'
         '奉卡迪·布尔汉丁而阴诱巴耶济德一世攻之，西部为其弟阿尔普·阿尔斯兰所夺（1393—1394年）。第一段于1398年终：卡迪·布尔汉丁死后马哈茂德入奥斯曼效力（博斯沃思：伊历800年／1398年奥斯曼吞并）。'
         + T_A[1] + '1362年（帕纳雷托斯《特拉比松编年史》）。')
TAC = add('tac', {'name_en': 'Beylik of Taceddin', 'name_zh': '塔杰丁侯国', 'enwiki': 'Emirate of Limnia', 'wikidata': 'Q4449685',
                  'founder_en': 'Taceddin', 'founder_zh': '塔杰丁'},
          [SP(1348, 1398, 'enwiki;' + NTAC + ';' + RU, TA_EN, TA_ZH, cert='probable', sp='circa', ep='exact'),
           SP(1402, 1428, 'enwiki;' + NTAC + ';' + RU,
              'After a gap (1398–1402: Ottoman rule), Mahmud ruled again after the battle of Ankara as an ally of the Ottoman prince Mehmed (Bosworth: '
              'Taceddin\'s grandsons restored by Timur, 805/1402); the Kubadoğlu Cüneyd held part of Canik for a time. Mahmud fell fighting for the pretender '
              'Küçük Mustafa (1423); Hüsameddin Hasan, son of Alp Arslan, held Niksar and Samsun until he surrendered to Yörgüç Pasha (1428) (Bosworth: '
              'definitive annexation 831/1428). The sources for this span are few and disagree on its rulers (disputed).',
              '经中断（1398—1402年：奥斯曼统治）后，安卡拉之战后马哈茂德以奥斯曼王子穆罕默德之盟友复治（博斯沃思：伊历805年／1402年帖木儿复立塔杰丁诸孙）；库巴德家之居奈德一度据贾尼克一部。'
              '马哈茂德为僭位者小穆斯塔法战死（1423年）；阿尔普·阿尔斯兰之子胡萨梅丁·哈桑据尼克萨尔与萨姆松，至降于约尔居奇帕夏（1428年）（博斯沃思：伊历831年／1428年最终吞并）。此段史料稀少，统治者之说不一（有争议）。',
              cert='disputed', tag=False)],
          [P(1348, 1398, 'Taceddin and Mahmud', '塔杰丁与马哈茂德',
             'From Taceddin\'s succession (c. 1348): Limnia and the Trapezuntine marriage (1379), Kadi Burhan al-Din\'s sack of Niksar, Taceddin\'s death (1386), Mahmud and Alp Arslan, until Mahmud entered Ottoman service (1398).',
             '自塔杰丁继位（约1348年）起：利姆尼亚与特拉比松联姻（1379年），卡迪·布尔汉丁劫尼克萨尔，塔杰丁战死（1386年），马哈茂德与阿尔普·阿尔斯兰，至马哈茂德入奥斯曼效力（1398年）止。'),
           P(1402, 1428, 'Mahmud and Hasan restored', '马哈茂德与哈桑复治',
             'From the battle of Ankara (1402): Mahmud with the Ottoman prince Mehmed, Cüneyd Kubadoğlu, Mahmud\'s death (1423), Hasan, until the surrender to Yörgüç Pasha (1428).',
             '自安卡拉之战（1402年）起：马哈茂德助奥斯曼王子穆罕默德，库巴德家之居奈德，马哈茂德战死（1423年），哈桑，至降于约尔居奇帕夏（1428年）止。')],
          'enwiki;' + NTAC, TAG[0] + 'S184 C192, C195 (D7 a)')

# --- Sutayid dynasty (S184 C191; D8 a)
SU_EN = ('S184 C191 (S205 D8 a). The Sutayids, descendants of the Mongol amir Sutay (probably of the Sunud), Ilkhanid governor of Diyar Bakr appointed by '
         'Öljaitü (1312–1332). After Sutay\'s death the Ilkhan gave Diyar Bakr to the Oirat Ali Padshah; starts in 1336, when after Ali Padshah\'s fall (July 1336) '
         'Sutay\'s son Hajji Taghay took Diyar Bakr, Mosul and Akhlat and founded a dynastic rule there (enwiki "Ali Padshah", "Sutayids"), allied with the '
         'Jalayirids against the Oirats; like the Jalayirids and the Eretnids the house acknowledged the khans of the post-Ilkhanid amirs only nominally (the '
         'Ilkhanate ends in 1335, S202). Ibrahimshah killed his uncle (1343) and shifted his allegiance between the Chobanid khans; on his death (1350) the '
         'Iraqi lands were lost, and his cousin Pir Muhammad, who retook Mosul, was murdered by his officer Husayn b. Taybugha (1351), whom Bayram Khwaja of '
         'the Qara Qoyunlu displaced. Ends in 1351. Nominal start: 1312 (Sutay made governor of Diyar Bakr). ' + T_A[0] + '1336 (the Persian and Mamluk '
         'chronicles of the post-Ilkhanid wars).')
SU_ZH = ('S184 C191（S205 D8 a）。苏台家，蒙古异密苏台（或出自雪你惕部）之后裔；苏台为完者都所任之伊儿汗迪亚巴克尔总督（1312—1332年）。苏台卒后伊儿汗以迪亚巴克尔授瓦剌之阿里·帕迪沙；1336年为始：阿里·帕迪沙败亡（1336年7月）后，'
         '苏台之子哈吉·塔海据迪亚巴克尔、摩苏尔与阿赫拉特，建世袭统治（英文维基“阿里·帕迪沙”“苏台家”），联札剌亦儿家抗瓦剌；与札剌亦儿家及埃雷特纳家同，其奉后伊儿汗诸异密之可汗仅属名义（伊儿汗国终于1335年，S202）。'
         '易卜拉欣沙杀其叔（1343年），于丘拜尼家诸汗间改换所奉；其卒（1350年）后失伊拉克之地，其堂弟皮尔·穆罕默德收复摩苏尔，为部将侯赛因·本·泰布加所杀（1351年），后者又为黑羊王朝之拜拉姆·霍贾所取代。'
         '1351年终。名义起始：1312年（苏台任迪亚巴克尔总督）。' + T_A[1] + '1336年（后伊儿汗诸战之波斯与马穆鲁克编年史）。')
SUT = add('sut', {'name_en': 'Sutayid dynasty', 'name_zh': '苏台王朝', 'enwiki': 'Sutayids', 'wikidata': 'Q6572965', 'present_day_codes': 'TUR;IRQ',
                  'founder_en': 'Hajji Taghay', 'founder_zh': '哈吉·塔海'},
          [SP(1336, 1351, 'enwiki;' + NSUT, SU_EN, SU_ZH, cert='disputed', sp='exact', ep='exact')],
          [P(1336, 1351, 'Hajji Taghay, Ibrahimshah and Pir Muhammad', '哈吉·塔海、易卜拉欣沙与皮尔·穆罕默德',
             'From Hajji Taghay\'s seizure of Diyar Bakr (1336): the wars with the Oirats, Ibrahimshah\'s usurpation (1343) and the Chobanid khans, until Pir Muhammad\'s murder (1351).',
             '自哈吉·塔海据迪亚巴克尔（1336年）起：与瓦剌之战，易卜拉欣沙篡位（1343年）与丘拜尼家诸汗，至皮尔·穆罕默德遇害（1351年）止。')],
          'enwiki;' + NSUT, TAG[0] + 'S184 C191 (D8 a)')

# ------------------------------------------------------------------ 2b. names
NAMES = [(ERE, 'alternative', 'Eretnaoğulları', '埃雷特纳奥卢拉勒', '', '', 'The dynastic name (enwiki; Turkish Eretna Beyliği)', '王朝名（英文维基；土耳其语作埃雷特纳侯国）'),
         (KBD, 'alternative', 'Kadı Burhaneddin Devleti', '卡迪·布尔汉丁国', '', '', 'The Turkish name of the state (Yücel 1970)', '土耳其语之国名（于杰尔1970年）'),
         (DUL, 'alternative', 'Dhu\'l-Qadrids', '祖勒卡德尔家', '', '', 'The Arabic form of the dynastic name (Bosworth)', '王朝名之阿拉伯语形式（博斯沃思）'),
         (DUL, 'alternative', 'Dulkadiroğulları', '杜勒卡迪尔奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (RAM, 'alternative', 'Ramazanoğulları', '拉马赞奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (JAL, 'alternative', 'Ilkanids', '伊勒卡家', '', '', 'After Hasan Buzurg\'s ancestor Ilka Noyan (enwiki)', '依哈桑·布祖尔格之祖伊勒卡那颜之名（英文维基）'),
         (QQ, 'alternative', 'Black Sheep Turkomans', '黑羊突厥曼', '', '', 'The translated name (enwiki)', '译名（英文维基）'),
         (AQ, 'alternative', 'White Sheep Turkomans', '白羊突厥曼', '', '', 'The translated name (enwiki)', '译名（英文维基）'),
         (AQ, 'alternative', 'Bayandurids', '巴扬杜尔家', '', '', 'After the ruling Bayandur clan (Turkish sources: Bayındırlu)', '依统治之巴扬杜尔氏之名（突厥语史料作巴因杜尔卢）'),
         (HAC, 'alternative', 'Emirate of Chalybia', '哈利比亚酋长国', '', '', 'The Greek name in the Trapezuntine sources (enwiki title)', '特拉比松史料之希腊语称谓（英文维基条目名）'),
         (HAC, 'alternative', 'Bayramoğulları', '拜拉姆奥卢拉勒', '', '', 'The dynastic name after Bayram Beg (enwiki)', '依拜拉姆贝伊之名之王朝名（英文维基）'),
         (TAC, 'alternative', 'Emirate of Limnia', '利姆尼亚酋长国', '', '', 'The Greek name in the Trapezuntine sources (enwiki title)', '特拉比松史料之希腊语称谓（英文维基条目名）'),
         (TAC, 'alternative', 'Taceddinoğulları', '塔杰丁奥卢拉勒', '', '', 'The dynastic name (enwiki)', '王朝名（英文维基）'),
         (SUT, 'alternative', 'Sutayids', '苏台家', '', '', 'enwiki title; Turkish Sutaylılar', '英文维基条目名；土耳其语作苏泰勒拉尔')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS (every row against enwiki, Bosworth and, where it has lists, ruwiki; zhwiki has no dated lists)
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
def RR(pid, lst, rows, src, cert='probable', title='title.bey'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title]])"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz, src=src)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W)
MO, RC, RG = 'monarch', 'rival_claimant', 'regent'
X, C_ = 'exact', 'circa'
BL = lambda art: (f'enwiki "{art}"; Bosworth', f'英文维基“{art}”；博斯沃思')
SUL, AMI, EMI = 'title.sultan', 'title.amir', 'title.emir'

# --- Eretnids (D1 a)
RR(ERE, BL('Eretnid dynasty'), [
    ('R013152', 'Ala al-Din Eretna', '阿拉丁·埃雷特纳', 1336, 1352, MO, X, X, 'governor of Anatolia from 1336, sultan in his coins from 1341 and in the khutba from 1343 (Bosworth 736/1336; enwiki 1335); d. 1352', '1336年起为安纳托利亚总督，1341年起钱币称苏丹，1343年起呼图白称苏丹（博斯沃思：伊历736年／1336年；英文维基作1335年）；卒于1352年'),
    ('R013153', 'Ghiyath al-Din Muhammad I', '吉亚斯丁·穆罕默德一世', 1352, 1354, MO, X, X, 'son of Eretna, first reign; deposed by the emirs (Bosworth 753/1352)', '埃雷特纳之子，第一次在位；为诸埃米尔所废（博斯沃思：伊历753年／1352年）'),
    ('R013154', 'Izz al-Din Jafar', '伊兹丁·贾法尔', 1354, 1355, MO, X, X, 'half-brother of Muhammad I, killed at Yalnızgöz (1355); not in Bosworth\'s list', '穆罕默德一世之异母兄，战殁于亚尔讷兹格兹（1355年）；博斯沃思表中无其名', 'disputed'),
    ('R013155', 'Ghiyath al-Din Muhammad I', '吉亚斯丁·穆罕默德一世', 1355, 1365, MO, X, X, 'second reign; murdered by his emirs at Kayseri (October 1365)', '第二次在位；于开塞利为诸埃米尔所杀（1365年10月）'),
    ('R013156', 'Ala al-Din Ali', '阿拉丁·阿里', 1365, 1380, MO, X, X, 'son of Muhammad I, enthroned at 13 by the emirs; d. of plague (August 1380) (Bosworth 767/1366)', '穆罕默德一世之子，十三岁为诸埃米尔所立；死于瘟疫（1380年8月）（博斯沃思：伊历767年／1366年）'),
    ('R013157', 'Muhammad II Chelebi', '穆罕默德二世·切莱比', 1380, 1381, MO, X, X, 'son of Ali, a child under the regency of Kadi Burhan al-Din, deposed by January 1381 (Bosworth 782/1380)', '阿里之子，幼主，卡迪·布尔汉丁摄政，1381年1月前被废（博斯沃思：伊历782年／1380年）')],
   'enwiki;' + NERE, title=SUL)

# --- Kadi Burhan al-Din (D2 a)
RR(KBD, BL('Kadi Burhan al-Din'), [
    ('R023746', 'Kadi Burhan al-Din', '卡迪·布尔汉丁', 1381, 1398, MO, X, X, 'Ahmad b. Muhammad, sultan at Sivas from January 1381; killed by Qara Yuluk Osman (July 1398) (Bosworth 783–800/1381–98)', '艾哈迈德·本·穆罕默德，1381年1月起于锡瓦斯为苏丹；为卡拉·尤鲁克·奥斯曼所杀（1398年7月）（博斯沃思：伊历783—800年／1381—1398年）'),
    (None, 'Ala al-Din Ali Zayn al-Abidin', '阿拉丁·阿里·宰因·阿比丁', 1398, 1398, MO, X, X, 'son of Kadi Burhan al-Din, for some weeks before the notables of Sivas handed the city to Bayezid I (Bosworth 800/1398)', '卡迪·布尔汉丁之子，在位数周，后锡瓦斯显贵以城献巴耶济德一世（博斯沃思：伊历800年／1398年）')],
   'enwiki;' + NKBD, title=SUL)

# --- Erzincan (D3 a)
RR(ERZ, ('enwiki "Emirate of Erzincan"', '英文维基“埃尔津詹酋长国”'), [
    ('R013312', 'Ahi Ayna', '阿希·艾纳', 1348, 1362, MO, C_, X, 'Ghiyath al-Din; first recorded June 1348 (Panaretos); d. 2–3 July 1362', '吉亚斯丁；首见于1348年6月（帕纳雷托斯）；卒于1362年7月2—3日'),
    ('R013313', 'Pir Husayn', '皮尔·侯赛因', 1362, 1379, MO, X, X, 'Taj al-Din Shaykh Husayn, lord of Karahisar, probably Ahi Ayna\'s son; arrived 8 June 1362', '塔吉丁·谢赫·侯赛因，卡拉希萨尔之主，或为阿希·艾纳之子；1362年6月8日至'),
    ('R013314', 'Mutahharten', '穆塔哈尔滕', 1379, 1403, MO, X, X, 'Eretna\'s nephew; declared his sovereignty (1379); Timur\'s vassal from 1387; d. late 1403', '埃雷特纳之侄；宣示主权（1379年）；1387年起为帖木儿附庸；卒于1403年末'),
    (None, 'Shaykh Hasan', '谢赫·哈桑', '', 1410, MO, X, X, 'grandson of Mutahharten, surrendered Erzincan to Qara Yusuf after a 45-day siege (1410; Hafiz-i Abru); Clavijo names a grandson Shaykh Ali (1404), Shukurov a Yar Ali (1403–1410)', '穆塔哈尔滕之孙，围城四十五日后以埃尔津詹降卡拉·优素福（1410年；哈菲兹·阿布鲁）；克拉维霍记一孙名谢赫·阿里（1404年），舒库罗夫记亚尔·阿里（1403—1410年）', 'disputed')],
   'enwiki', title=EMI)

# --- Dulkadir
RR(DUL, BL('Beylik of Dulkadir'), [
    ('R013230', 'Zayn al-Din Qaraja', '宰因丁·卡拉贾', 1337, 1353, MO, X, X, 'al-Malik al-Zahir; Mamluk na\'ib from 1337; handed over by the Eretnids and executed in Cairo (1353) (Bosworth 738/1337)', '马利克·扎希尔；1337年起为马穆鲁克之纳伊卜；为埃雷特纳家所交出，于开罗被处死（1353年）（博斯沃思：伊历738年／1337年）'),
    ('R013231', 'Ghars al-Din Khalil', '加尔斯丁·哈利勒', 1353, 1386, MO, X, X, 'son of Qaraja, recognised by the Mamluks (1355); killed in 1386 (Bosworth 754/1353)', '卡拉贾之子，马穆鲁克承认之（1355年）；1386年遇害（博斯沃思：伊历754年／1353年）'),
    ('R013232', 'Sha\'ban Suli', '沙班·苏利', 1386, 1398, MO, X, X, 'son of Qaraja (Bosworth 788/1386); murdered 1398', '卡拉贾之子（博斯沃思：伊历788年／1386年）；1398年遇害'),
    ('R013233', 'Sadaqa', '萨达卡', 1398, 1399, MO, X, X, 'son of Sha\'ban Suli (enwiki); not in Bosworth\'s list', '沙班·苏利之子（英文维基）；博斯沃思表中无其名', 'disputed'),
    ('R013234', 'Nasir al-Din Mehmed', '纳西尔丁·穆罕默德', 1399, 1442, MO, X, X, 'son of Khalil (Bosworth 800/1398)', '哈利勒之子（博斯沃思：伊历800年／1398年）'),
    ('R013235', 'Süleyman', '苏莱曼', 1442, 1454, MO, X, X, 'son of Mehmed (Bosworth 846/1442)', '穆罕默德之子（博斯沃思：伊历846年／1442年）'),
    ('R013236', 'Malik Arslan', '马利克·阿尔斯兰', 1454, 1465, MO, X, X, 'son of Süleyman (Bosworth 858/1454); murdered', '苏莱曼之子（博斯沃思：伊历858年／1454年）；遇害'),
    ('R013237', 'Shah Budak', '沙·布达克', 1465, 1466, MO, X, X, 'son of Süleyman, first reign, the Mamluks\' candidate (Bosworth 870/1465)', '苏莱曼之子，第一次在位，马穆鲁克所扶（博斯沃思：伊历870年／1465年）'),
    ('R013238', 'Shah Suwar', '沙·苏瓦尔', 1466, 1472, MO, X, X, 'son of Süleyman, the Ottomans\' candidate; fought the Mamluks, captured and executed in Cairo (1472) (Bosworth 871/1466)', '苏莱曼之子，奥斯曼所扶；与马穆鲁克交战，被擒，于开罗被处死（1472年）（博斯沃思：伊历871年／1466年）'),
    ('R013239', 'Shah Budak', '沙·布达克', 1472, 1480, MO, X, X, 'second reign (Bosworth 877/1472–884/1479)', '第二次在位（博斯沃思：伊历877年／1472年至884年／1479年）'),
    ('R013240', 'Ala al-Dawla Bozkurt', '阿拉·道拉·博兹库尔特', 1480, 1515, MO, X, X, 'son of Süleyman; killed at Turnadağ (June 1515) (Bosworth 884/1479)', '苏莱曼之子；战殁于图尔纳达格（1515年6月）（博斯沃思：伊历884年／1479年）')],
   'enwiki;' + NDUL)

# --- Ramadanids (D4 a)
DEL('R013874', 'Mahmud\'s second reign (1516–1517) lies after the end in 1516 (D4 a), under Ottoman suzerainty; named in the span note')
RR(RAM, ('enwiki "Ramadanid Emirate"; Bosworth; ruwiki "Рамазаногуллары"', '英文维基“拉马丹酋长国”；博斯沃思；俄文维基“拉马赞奥卢拉勒”'), [
    (None, 'Sarim al-Din Ibrahim I', '萨里姆丁·易卜拉欣一世', 1378, 1383, MO, C_, X, 'son of Ramadan Beg; lord of Adana by 780/1378 (Bosworth); executed by the Mamluks after his revolt with Karaman (1383) (ruwiki)', '拉马丹贝伊之子；伊历780年／1378年前为阿达纳之主（博斯沃思）；与卡拉曼共叛后为马穆鲁克所处死（1383年）（俄文维基）'),
    ('R013864', 'Shihab al-Din Ahmad', '希哈布丁·艾哈迈德', 1383, 1416, MO, X, X, 'brother of Ibrahim I, na\'ib of Adana; took Tarsus (1415) (Bosworth 785/1383; ruwiki d. 1417)', '易卜拉欣一世之弟，阿达纳纳伊卜；取塔尔苏斯（1415年）（博斯沃思：伊历785年／1383年；俄文维基作卒于1417年）'),
    ('R013865', 'Sarim al-Din Ibrahim II', '萨里姆丁·易卜拉欣二世', 1416, 1418, MO, X, X, 'son of Ahmad (Bosworth 819/1416); ruwiki has him to 1426, deposed by Hamza and executed in Cairo (January 1427)', '艾哈迈德之子（博斯沃思：伊历819年／1416年）；俄文维基作在位至1426年，为哈姆扎所废，于开罗被处死（1427年1月）', 'disputed'),
    ('R013866', 'Izz al-Din Hamza', '伊兹丁·哈姆扎', 1418, 1426, MO, X, X, 'son of Ahmad, the Mamluks\' ally against Ibrahim II (Bosworth 821/1418); killed 1426 (ruwiki)', '艾哈迈德之子，马穆鲁克之盟友，与易卜拉欣二世相争（博斯沃思：伊历821年／1418年）；1426年被杀（俄文维基）', 'disputed'),
    ('R013867', 'Mehmed I', '穆罕默德一世', 1427, 1435, MO, X, C_, 'son of Ahmad, given the office in January 1427 (ruwiki); Bosworth 832/1429; recorded in 1435', '艾哈迈德之子，1427年1月受其职（俄文维基）；博斯沃思作伊历832年／1429年；1435年仍见记载'),
    ('R013868', 'Eylük', '埃伊吕克', 1435, 1440, MO, C_, X, 'killed fighting the Varsak (30 March 1440) (Bosworth d. 843/1439)', '与瓦尔萨克人交战时阵亡（1440年3月30日）（博斯沃思：卒于伊历843年／1439年）'),
    ('R013869', 'Dündar', '东达尔', 1440, 1470, MO, C_, C_, 'brother of Eylük; ruling in 861/1457 (Bosworth); with Hasan and Ghazi named after him in the 1460s (ruwiki)', '埃伊吕克之弟；伊历861年／1457年在位（博斯沃思）；1460年代其后尚有哈桑与加齐之名（俄文维基）', 'disputed'),
    ('R013870', 'Umar', '欧麦尔', 1470, 1485, MO, C_, X, 'son of Ibrahim II; his brother Davud held Adana until killed at Urfa (1480); captured by the Ottomans (1485) (ruwiki)', '易卜拉欣二世之子；其弟达武德据阿达纳至战殁于乌尔法（1480年）；为奥斯曼所擒（1485年）（俄文维基）', 'disputed'),
    ('R013871', 'Ghiyath al-Din Khalil', '吉亚斯丁·哈利勒', 1480, 1510, MO, X, X, 'son of Davud (Bosworth 885/1480; enwiki 1485)', '达武德之子（博斯沃思：伊历885年／1480年；英文维基作1485年）'),
    ('R013872', 'Mahmud', '马哈茂德', 1510, 1514, MO, X, X, 'son of Davud (Bosworth 916/1510); first reign; his second reign (1516–1517) was under Ottoman suzerainty', '达武德之子（博斯沃思：伊历916年／1510年）；第一次在位；其第二次在位（1516—1517年）在奥斯曼宗主之下'),
    ('R013873', 'Selim', '塞利姆', 1514, 1516, MO, X, X, 'son of Umar (enwiki 1514–1516); Bosworth places him after the Ottoman suzerainty (922/1516)', '欧麦尔之子（英文维基：1514—1516年）；博斯沃思列于奥斯曼宗主之后（伊历922年／1516年）', 'disputed')],
   'enwiki;' + NRAM + ';' + RU)

# --- Jalayirids
RR(JAL, BL('Jalayirid Sultanate'), [
    ('R013158', 'Hasan Buzurg', '哈桑·布祖尔格', 1336, 1356, MO, X, X, 'Taj al-Din Shaykh Hasan, ruling through puppet khans (to 1346, Bosworth); d. July 1356 (enwiki 1336–1356; Bosworth 740/1340)', '塔吉丁·谢赫·哈桑，以傀儡诸汗为号（至1346年，博斯沃思）；卒于1356年7月（英文维基：1336—1356年；博斯沃思：伊历740年／1340年）', '', AMI),
    ('R013159', 'Shaykh Uways', '谢赫·乌维斯', 1356, 1374, MO, X, X, 'son of Hasan Buzurg (Bosworth 757/1356)', '哈桑·布祖尔格之子（博斯沃思：伊历757年／1356年）'),
    (None, 'Shaykh Hasan', '谢赫·哈桑', 1374, 1374, MO, X, X, 'son of Uways, killed by the emirs within months (enwiki); not in Bosworth\'s list', '乌维斯之子，数月内为诸埃米尔所杀（英文维基）；博斯沃思表中无其名', 'disputed'),
    ('R013160', 'Husayn I', '侯赛因一世', 1374, 1382, MO, X, X, 'Jalal al-Din, son of Uways; murdered by his brother Ahmad (Bosworth 776/1374)', '贾拉勒丁，乌维斯之子；为其弟艾哈迈德所杀（博斯沃思：伊历776年／1374年）'),
    ('R013161', 'Sultan Ahmad', '苏丹艾哈迈德', 1382, 1401, MO, X, X, 'Ghiyath al-Din, son of Uways, first reign, to Timur\'s capture of Baghdad (Bosworth 784/1382)', '吉亚斯丁，乌维斯之子，第一次在位，至帖木儿取巴格达（博斯沃思：伊历784年／1382年）'),
    (None, 'Bayazid', '巴亚济德', 1382, 1384, RC, X, X, 'son of Uways, rival ruler at Soltaniyeh and in Kurdistan (Bosworth 784–5/1382–3; enwiki 1382–1384)', '乌维斯之子，据苏丹尼耶与库尔德斯坦之对立统治者（博斯沃思：伊历784—785年／1382—1383年；英文维基：1382—1384年）'),
    ('R023745', 'Sultan Ahmad', '苏丹艾哈迈德', 1405, 1410, MO, X, X, 'second reign, after Timur\'s death; killed by Qara Yusuf (1410) (Bosworth k. 813/1410)', '第二次在位，帖木儿卒后；为卡拉·优素福所杀（1410年）（博斯沃思：伊历813年／1410年被杀）'),
    ('R013162', 'Shah Walad', '沙·瓦拉德', 1410, 1411, MO, X, X, 'son of Ali, son of Uways (Bosworth 813/1410)', '乌维斯之孙、阿里之子（博斯沃思：伊历813年／1410年）'),
    ('R013164', 'Tandu Khatun', '坦都·哈敦', 1411, 1419, RG, X, X, 'widow of Shah Walad, regent for her sons (Bosworth: Mahmud "under the tutelage of Tandu Khatun")', '沙·瓦拉德之遗孀，为其诸子摄政（博斯沃思：马哈茂德“在坦都·哈敦监护下”）'),
    ('R013163', 'Mahmud', '马哈茂德', 1411, 1415, MO, X, X, 'son of Shah Walad, first reign (Bosworth 814/1411; enwiki 1411–1415)', '沙·瓦拉德之子，第一次在位（博斯沃思：伊历814年／1411年；英文维基：1411—1415年）'),
    ('R013165', 'Uways II', '乌维斯二世', 1415, 1421, MO, X, X, 'son of Shah Walad (enwiki 1415–1421; Bosworth from 814/1411)', '沙·瓦拉德之子（英文维基：1415—1421年；博斯沃思作伊历814年／1411年起）'),
    ('R013166', 'Muhammad', '穆罕默德', 1421, 1422, MO, X, X, 'son of Shah Walad (Bosworth 824/1421; enwiki table 1421–1422; enwiki text: expelled from Shushtar 1423, d. July 1424)', '沙·瓦拉德之子（博斯沃思：伊历824年／1421年；英文维基表作1421—1422年；英文维基正文：1423年被逐出舒什塔尔，1424年7月卒）', 'disputed'),
    ('R013167', 'Mahmud', '马哈茂德', 1422, 1424, MO, X, X, 'second reign (Bosworth 824/1421; enwiki "Mahmud II" 1422–1424)', '第二次在位（博斯沃思：伊历824年／1421年；英文维基作“马哈茂德二世”1422—1424年）', 'disputed'),
    ('R013168', 'Husayn II', '侯赛因二世', 1424, 1431, MO, X, X, 'son of Ala al-Dawla, son of Ahmad; killed 9 November 1431 after Ispan took Hilla (Bosworth 828–35/1425–32)', '艾哈迈德之孙、阿拉·道拉之子；伊斯潘取希拉后于1431年11月9日被杀（博斯沃思：伊历828—835年／1425—1432年）')],
   'enwiki;' + NJAL, title=SUL)

# --- Qara Qoyunlu (D5 a)
RR(QQ, BL('Qara Qoyunlu'), [
    ('R013597', 'Bayram Khwaja', '拜拉姆·霍贾', 1351, 1380, MO, C_, X, 'son of Qara Mansur; seized power c. 1351, a Jalayirid vassal from 1374; d. 1380 (Bosworth 752/1351; enwiki "Bayram Khwaja")', '卡拉·曼苏尔之子；约1351年夺权，1374年起为札剌亦儿附庸；卒于1380年（博斯沃思：伊历752年／1351年；英文维基“拜拉姆·霍贾”）', '', 'title.bey'),
    ('R013598', 'Qara Muhammad', '卡拉·穆罕默德', 1380, 1389, MO, X, X, 'nephew of Bayram Khwaja, independent of the Jalayirids after 1382; killed 1389 (Bosworth 782/1380)', '拜拉姆·霍贾之侄，1382年后脱离札剌亦儿家；1389年被杀（博斯沃思：伊历782年／1380年）', '', 'title.bey'),
    ('R013599', 'Qara Yusuf', '卡拉·优素福', 1389, 1400, MO, C_, X, 'Abu Nasr, son of Qara Muhammad, first reign, to Timur\'s victory (Bosworth c. 792/c. 1390)', '阿布·纳斯尔，卡拉·穆罕默德之子，第一次在位，至帖木儿获胜（博斯沃思：约伊历792年／约1390年）', '', 'title.bey'),
    ('R013600', 'Qara Yusuf', '卡拉·优素福', 1405, 1420, MO, X, X, 'second reign; d. December 1420 (Bosworth 809/1406–823/1420)', '第二次在位；卒于1420年12月（博斯沃思：伊历809年／1406年至823年／1420年）'),
    ('R013601', 'Pir Budaq', '皮尔·布达克', 1411, 1418, MO, X, X, 'son of Qara Yusuf, sultan in name in Azerbaijan under his father\'s regency (Bosworth 814–21/1411–18)', '卡拉·优素福之子，于阿塞拜疆名义为苏丹，其父摄政（博斯沃思：伊历814—821年／1411—1418年）'),
    ('R013602', 'Iskandar', '伊斯坎达尔', 1420, 1429, MO, X, X, 'son of Qara Yusuf, first reign, driven out by Shah Rukh (1429) (Bosworth 823/1420)', '卡拉·优素福之子，第一次在位，为沙哈鲁所逐（1429年）（博斯沃思：伊历823年／1420年）'),
    ('R013603', 'Abu Sa\'id', '阿布·赛义德', 1429, 1430, MO, X, X, 'son of Qara Yusuf, set up by Shah Rukh as Timurid vassal in Azerbaijan; killed by Iskandar (Bosworth 832–3/1429–30)', '卡拉·优素福之子，沙哈鲁立为阿塞拜疆之帖木儿家附庸；为伊斯坎达尔所杀（博斯沃思：伊历832—833年／1429—1430年）'),
    ('R013604', 'Iskandar', '伊斯坎达尔', 1430, 1436, MO, X, X, 'second reign, until Shah Rukh set up Jahan Shah (1436); fought on until killed in 1438 (Bosworth k. 841/1438)', '第二次在位，至沙哈鲁立贾汗·沙（1436年）；此后续战至1438年被杀（博斯沃思：伊历841年被杀）'),
    ('R013605', 'Jahan Shah', '贾汗·沙', 1436, 1467, MO, X, X, 'son of Qara Yusuf, Timurid vassal to 1447 (crowned 19 April 1438), then sultan and khan; killed at Chapakchur (1467) (Bosworth 837/1434, 843/1439)', '卡拉·优素福之子，至1447年为帖木儿家附庸（1438年4月19日加冕），后称苏丹与可汗；战殁于查帕克丘尔（1467年）（博斯沃思：伊历837年／1434年，843年／1439年）'),
    ('R013606', 'Hasan Ali', '哈桑·阿里', 1467, 1469, MO, X, X, 'son of Jahan Shah; defeated by Uzun Hasan, took his own life (Bosworth 872/1467–873/1469)', '贾汗·沙之子；为乌宗·哈桑所败，自尽（博斯沃思：伊历872年／1467年至873年／1469年）'),
    ('R013607', 'Abu Yusuf', '阿布·优素福', 1469, 1469, MO, X, X, 'son of Jahan Shah, ruler in Fars only (Bosworth 873–4/1469); legacy "Mirza Yusuf"', '贾汗·沙之子，仅据法尔斯（博斯沃思：伊历873—874年／1469年）；旧数据作“米尔扎·优素福”')],
   'enwiki;' + NQQ, title=SUL)

# --- Aq Qoyunlu (D6 a)
RR(AQ, BL('Aq Qoyunlu'), [
    (None, 'Ahmad', '艾哈迈德', '', 1403, MO, X, X, 'son of Qutlugh, nominal head of the confederation from 791/1389 until 805/1403 (Bosworth)', '库特鲁格之子，伊历791年／1389年至805年／1403年为联盟名义首领（博斯沃思）', 'disputed'),
    ('R013618', 'Qara Yuluk Osman', '卡拉·尤鲁克·奥斯曼', 1396, 1435, MO, C_, X, 'Fakhr al-Din, son of Qutlugh, de facto head from 798/1396, head from 805/1403 (Bosworth; enwiki 1378–1435)', '法赫鲁丁，库特鲁格之子，伊历798年／1396年起为实际首领，805年／1403年起为首领（博斯沃思；英文维基作1378—1435年）'),
    ('R013619', 'Ali', '阿里', 1435, 1438, MO, X, X, 'Jalal al-Din, son of Qara Osman, in dispute with his brothers (Bosworth 839/1435)', '贾拉勒丁，卡拉·奥斯曼之子，与诸弟相争（博斯沃思：伊历839年／1435年）'),
    ('R013620', 'Hamza', '哈姆扎', 1438, 1444, MO, X, X, 'Nur al-Din, son of Qara Osman (Bosworth 841/1438)', '努尔丁，卡拉·奥斯曼之子（博斯沃思：伊历841年／1438年）'),
    ('R013621', 'Jahangir', '贾汗吉尔', 1444, 1457, MO, X, X, 'Mu\'izz al-Din, son of Ali (Bosworth 848/1444)', '穆伊兹丁，阿里之子（博斯沃思：伊历848年／1444年）'),
    ('R013622', 'Qılıç Arslan', '吉利奇·阿尔斯兰', 1451, 1452, RC, X, X, 'son of Ahmad, in eastern Anatolia (Bosworth 855–6/1451–2); legacy 1452–1457', '艾哈迈德之子，据东安纳托利亚（博斯沃思：伊历855—856年／1451—1452年）；旧数据作1452—1457年'),
    ('R013623', 'Uzun Hasan', '乌宗·哈桑', 1457, 1478, MO, X, X, 'Abu\'l-Nasr, son of Ali; held Amid from 1453, sole ruler 1457 (Bosworth 861/1457); d. January 1478', '阿布·纳斯尔，阿里之子；1453年起据阿米德，1457年独揽（博斯沃思：伊历861年／1457年）；卒于1478年1月', '', SUL),
    ('R013624', 'Sultan Khalil', '苏丹哈利勒', 1478, 1478, MO, X, X, 'son of Uzun Hasan, defeated at Khoy (July 1478) (Bosworth 882/1478)', '乌宗·哈桑之子，于霍伊败死（1478年7月）（博斯沃思：伊历882年／1478年）', '', SUL),
    ('R013625', 'Ya\'qub', '叶尔孤白', 1478, 1490, MO, X, X, 'son of Uzun Hasan (Bosworth 883/1478)', '乌宗·哈桑之子（博斯沃思：伊历883年／1478年）', '', SUL),
    ('R013626', 'Baysunghur', '拜宋豁儿', 1490, 1493, MO, X, X, 'son of Ya\'qub (Bosworth 896/1490)', '叶尔孤白之子（博斯沃思：伊历896年／1490年）', '', SUL),
    (None, 'Masih Mirza', '马西赫·米尔扎', 1490, 1491, RC, X, X, 'son of Uzun Hasan, rival of Baysunghur, killed 896/1491 (Bosworth)', '乌宗·哈桑之子，拜宋豁儿之对立者，伊历896年／1491年被杀（博斯沃思）'),
    ('R013627', 'Rustam', '鲁斯塔姆', 1493, 1497, MO, X, X, 'son of Maqsud, son of Uzun Hasan (Bosworth 898/1493)', '乌宗·哈桑之孙、马克苏德之子（博斯沃思：伊历898年／1493年）', '', SUL),
    ('R013628', 'Ahmad Gövde', '艾哈迈德·格夫代', 1497, 1497, MO, X, X, 'son of Ughurlu Muhammad (Bosworth 902/1497)', '乌胡尔卢·穆罕默德之子（博斯沃思：伊历902年／1497年）', '', SUL),
    ('R013629', 'Qasim', '卡西姆', 1497, 1501, RC, X, X, 'legacy row (enwiki lists a Qasim Beg 1497–1501 in Diyar Bakr); not in Bosworth\'s list', '旧数据行（英文维基列卡西姆贝伊1497—1501年据迪亚巴克尔）；博斯沃思表中无其名', 'disputed'),
    ('R013630', 'Alvand', '阿尔万德', 1497, 1504, MO, X, X, 'son of Yusuf, son of Uzun Hasan, in Diyar Bakr and then Azerbaijan until 908/1502; defeated at Sharur (1501); d. 1504 (Bosworth)', '乌宗·哈桑之孙、优素福之子，据迪亚巴克尔后据阿塞拜疆至伊历908年／1502年；败于沙鲁尔（1501年）；卒于1504年（博斯沃思）', '', SUL),
    (None, 'Muhammadi', '穆罕默迪', 1497, 1500, MO, X, X, 'son of Yusuf, in Iraq and southern Persia; killed 905/1500 (Bosworth)', '优素福之子，据伊拉克与波斯南部；伊历905年／1500年被杀（博斯沃思）', '', SUL),
    ('R013631', 'Sultan Murad', '苏丹穆拉德', 1497, 1508, MO, X, X, 'son of Ya\'qub, in Fars, Iraq-i Ajam and Kerman (Bosworth 905–14/1500–8; enwiki from 1497); fled to the Ottomans, d. 1514', '叶尔孤白之子，据法尔斯、波斯伊拉克与克尔曼（博斯沃思：伊历905—914年／1500—1508年；英文维基作1497年起）；奔奥斯曼，卒于1514年', '', SUL),
    (None, 'Zayn al-Abidin', '宰因·阿比丁', 1504, 1508, MO, X, X, 'son of Ahmad Gövde, in Diyar Bakr (Bosworth 910–14/1504–8)', '艾哈迈德·格夫代之子，据迪亚巴克尔（博斯沃思：伊历910—914年／1504—1508年）', '', SUL)],
   'enwiki;' + NAQ)

# --- Hacıemir (D7 a)
RR(HAC, ('enwiki "Emirate of Chalybia"; ruwiki "Хаджимирогуллары"', '英文维基“哈利比亚酋长国”；俄文维基“哈吉米尔奥卢拉勒”'), [
    (None, 'Bayram Beg', '拜拉姆贝伊', 1313, 1357, MO, C_, C_, 'first recorded 1313 (Panaretos); alive 19 December 1356, his son ruling by 13 November 1357 (ruwiki); Canik list 1313–1331', '首见于1313年（帕纳雷托斯）；1356年12月19日尚在，1357年11月13日前其子已在位（俄文维基）；贾尼克诸侯表作1313—1331年', 'disputed'),
    (None, 'Hacı Emir Ibrahim', '哈吉·埃米尔·易卜拉欣', 1357, 1386, MO, C_, X, 'son of Bayram; married Theodora of Trebizond (1358); lost the beylik to his son (1386)', '拜拉姆之子；娶特拉比松之狄奥多拉（1358年）；为其子所夺（1386年）'),
    (None, 'Süleyman', '苏莱曼', 1386, 1398, MO, X, C_, 'son of Hacı Emir; killed Taceddin (1386), took Giresun (1396), accepted Ottoman suzerainty (1398); death unknown', '哈吉·埃米尔之子；杀塔杰丁（1386年），取吉雷松（1396年），奉奥斯曼宗主（1398年）；卒年不详'),
    (None, 'Hacı Emir II', '哈吉·埃米尔二世', 1398, 1427, MO, C_, C_, 'brother of Süleyman; Clavijo\'s "Arzamir" (1404), tributary to Timur', '苏莱曼之弟；克拉维霍所记之“阿尔扎米尔”（1404年），向帖木儿纳贡', 'disputed')],
   'enwiki;' + RU)

# --- Taceddin (D7 a)
RR(TAC, ('Bosworth; enwiki "Emirate of Limnia"; ruwiki "Таджеддиногуллары"', '博斯沃思；英文维基“利姆尼亚酋长国”；俄文维基“塔杰丁奥卢拉勒”'), [
    (None, 'Taceddin', '塔杰丁', 1348, 1386, MO, C_, X, 'son of Doğan Şah (Bosworth c. 749/1348); recorded from 1362 (Panaretos); killed 24 October 1386', '多安·沙之子（博斯沃思：约伊历749年／1348年）；1362年起见于记载（帕纳雷托斯）；1386年10月24日阵亡'),
    (None, 'Mahmud Çelebi', '马哈茂德·切莱比', 1386, 1398, MO, X, X, 'son of Taceddin, first reign, to his Ottoman service (Bosworth 789–800/1387–98)', '塔杰丁之子，第一次在位，至入奥斯曼效力（博斯沃思：伊历789—800年／1387—1398年）'),
    (None, 'Alp Arslan', '阿尔普·阿尔斯兰', 1393, 1394, RC, X, X, 'brother of Mahmud, in part of the Niksar district; executed by Kadi Burhan al-Din (1394) (Bosworth 796/1394)', '马哈茂德之弟，据尼克萨尔地区之一部；为卡迪·布尔汉丁所杀（1394年）（博斯沃思：伊历796年／1394年）', 'disputed'),
    (None, 'Mahmud Çelebi', '马哈茂德·切莱比', 1402, 1423, MO, X, X, 'second reign after Ankara; killed fighting for Küçük Mustafa (1423) (enwiki; Bosworth d. 826/1423)', '安卡拉之战后第二次在位；为小穆斯塔法作战阵亡（1423年）（英文维基；博斯沃思：卒于伊历826年／1423年）', 'disputed'),
    (None, 'Hüsameddin Hasan', '胡萨梅丁·哈桑', 1423, 1428, MO, X, X, 'son of Alp Arslan; surrendered to Yörgüç Pasha (1428) (ruwiki: held Canik from the 1410s; Canik list 1423–1425)', '阿尔普·阿尔斯兰之子；降于约尔居奇帕夏（1428年）（俄文维基：1410年代起据贾尼克；贾尼克诸侯表作1423—1425年）', 'disputed')],
   'enwiki;' + NTAC + ';' + RU)

# --- Sutayids (D8 a)
RR(SUT, ('enwiki "Sutayids"', '英文维基“苏台家”'), [
    (None, 'Hajji Taghay', '哈吉·塔海', 1336, 1343, MO, X, X, 'son of Sutay; took Diyar Bakr after Ali Padshah\'s fall (1336); killed by his nephew (1343) (the list gives 1332–1343)', '苏台之子；阿里·帕迪沙败亡后据迪亚巴克尔（1336年）；为其侄所杀（1343年）（列表作1332—1343年）'),
    (None, 'Ibrahimshah', '易卜拉欣沙', 1343, 1350, MO, X, X, 'nephew of Hajji Taghay, Chobanid-backed; d. 1350 of a stroke', '哈吉·塔海之侄，得丘拜尼家支持；1350年中风而卒'),
    (None, 'Pir Muhammad', '皮尔·穆罕默德', 1350, 1351, MO, X, X, 'cousin of Ibrahimshah; retook Mosul; murdered by Husayn b. Taybugha (1351)', '易卜拉欣沙之堂弟；收复摩苏尔；为侯赛因·本·泰布加所杀（1351年）')],
   'enwiki', cert='disputed', title=AMI)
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
SUN = ('rel.sunni_islam', 'Sunni Islam (Hanafi), with dervish orders', '逊尼派伊斯兰教（哈奈斐派），有苏菲教团')
TRK = ('lang.ottoman_turkish', 'Old Anatolian Turkish, of the court poets', '古安纳托利亚突厥语，宫廷诗人之语言')
PRS = ('lang.persian', 'Persian, of the chancery, inscriptions and court letters', '波斯语，文书、铭文与宫廷文学之语言')
ARB = ('lang.arabic', 'Arabic, of the law and of correspondence with the Mamluks', '阿拉伯语，法律及与马穆鲁克往来文书之语言')
AZE = ('lang.azerbaijani', 'Azerbaijani Turkish, of the court poetry', '阿塞拜疆突厥语，宫廷诗歌之语言')
TKM = lambda en, zh, c='probable': ('eth.turkoman', en, zh, c)
BEY = ('Hereditary rule of the bey with his kinsmen and the Turkmen tribes', '贝伊与其宗族及突厥曼诸部之世袭统治')
S(ERE, ('Hereditary rule of the sultan with Mongol and Turkmen emirs and mamluk officers', '苏丹与蒙古、突厥曼诸埃米尔及马穆鲁克军官之世袭统治'),
  [('place.sivas', 0, 1352, 'Sivas', '锡瓦斯'), ('place.kayseri', 1352, 0, 'Kayseri', '开塞利', 'seat', 'probable')],
  [SUN], [PRS, TRK, ARB], [('eth.uyghur', 'The Eretnid house, of Uyghur origin', '埃雷特纳家族，出自回鹘', 'probable')])
S(KBD, ('Rule of the sultan with the Turkmen and Mongol emirs of Sivas', '苏丹与锡瓦斯之突厥曼及蒙古诸埃米尔共治'), [('place.sivas', 0, 0, 'Sivas', '锡瓦斯')],
  [SUN], [PRS, TRK, ARB], [('eth.oghuz_turk', 'The house of Kadi Burhan al-Din, an Oghuz (Salur) family of Kayseri', '卡迪·布尔汉丁家族，开塞利之乌古斯（萨鲁尔）家族', 'probable')])
S(ERZ, ('Rule of the emir over Erzincan and its dependent emirs', '埃米尔对埃尔津詹及其附属诸埃米尔之统治'), [('place.erzincan', 0, 0, 'Erzincan', '埃尔津詹')],
  [SUN], [PRS, TRK], [])
S(DUL, BEY, [('place.elbistan', 0, 0, 'Elbistan', '埃尔比斯坦'), ('place.maras', 0, 0, 'Maraş', '马拉什', 'secondary', 'probable')],
  [SUN], [TRK, ARB], [TKM('The Dulkadirid house, of the Bozok (Bayat) Turkmens', '杜勒卡迪尔家族，博佐克（巴亚特）突厥曼人')])
S(RAM, BEY, [('place.adana', 0, 0, 'Adana', '阿达纳')], [SUN], [TRK, ARB], [TKM('The Ramadanid house, of the Yüreğir Turkmens', '拉马丹家族，于雷吉尔突厥曼人')])
S(JAL, ('Rule of the Jalayirid sultan (from 1356 in his own name) with Mongol and Turkmen emirs and a Persian chancery', '札剌亦儿苏丹（1356年起以己名统治）与蒙古、突厥曼诸埃米尔及波斯文书机构之统治'),
  [('place.baghdad', 0, 1411, 'Baghdad', '巴格达'), ('place.tabriz', 1360, 1385, 'Tabriz (1360–1385)', '大不里士（1360—1385年）', 'secondary', 'probable'),
   ('place.tabriz', 1406, 1410, 'Tabriz under Ahmad (1406–1410)', '艾哈迈德据大不里士（1406—1410年）', 'secondary', 'probable'),
   ('place.hillah', 1411, 1431, 'Hilla and Wasit after the loss of Baghdad', '失巴格达后之希拉与瓦西特', 'seat', 'probable')],
  [SUN], [PRS, ('lang.middle_mongol', 'Mongolian, in documents beside Persian', '蒙古语，与波斯语并用于文书', 'probable'), ARB],
  [('eth.mongol', 'The Jalayir house, a Mongol tribe of Hülegü\'s following, largely Turkish-speaking', '札剌亦儿家族，随旭烈兀西来之蒙古部族，多操突厥语', 'probable')])
S(QQ, ('Rule of the bey (from 1447 sultan and khan) of the Baharlu over a Turkmen tribal confederation', '巴哈尔卢氏之贝伊（1447年起称苏丹与可汗）对突厥曼部落联盟之统治'),
  [('place.van', 0, 1400, 'Erciş and Van, with winter quarters round Mosul', '埃尔吉什与凡城，冬营在摩苏尔一带'), ('place.tabriz', 1406, 0, 'Tabriz', '大不里士', 'seat', 'probable')],
  [('rel.shia_islam', 'Islam, with Shii names and coin legends under some rulers (Bosworth: no firm Shii allegiance)', '伊斯兰教，部分统治者名号与钱文带什叶派色彩（博斯沃思：无确切什叶派归属）', 'disputed')],
  [PRS, AZE], [TKM('The Qara Qoyunlu house, of the Baharlu clan of the Yıva Oghuz', '黑羊王朝家族，出自乌古斯伊瓦部巴哈尔卢氏')])
S(AQ, ('Rule of the bey (from Uzun Hasan sultan and padishah) of the Bayandur over a Turkmen tribal confederation', '巴扬杜尔氏之贝伊（乌宗·哈桑起称苏丹与帕迪沙）对突厥曼部落联盟之统治'),
  [('place.amid', 0, 1469, 'Amid (Diyarbakır)', '阿米德（迪亚巴克尔）'), ('place.tabriz', 1469, 1501, 'Tabriz', '大不里士', 'seat', 'probable'),
   ('place.shiraz', 1501, 1503, 'Shiraz under Sultan Murad', '苏丹穆拉德据设拉子', 'seat', 'probable'), ('place.baghdad', 1503, 0, 'Baghdad under Sultan Murad', '苏丹穆拉德据巴格达', 'seat', 'disputed')],
  [SUN], [PRS, AZE], [TKM('The Aq Qoyunlu house, of the Bayandur clan', '白羊王朝家族，出自巴扬杜尔氏')])
S(HAC, BEY, [('place.ordu', 0, 0, 'Kale by Mesudiye, then Eskipazar by Ordu (from the 1380s)', '梅苏迪耶旁之卡莱，1380年代起为奥尔杜旁之埃斯基帕扎尔')],
  [SUN], [TRK], [TKM('The Hacıemir house, of the Çepni Turkmens', '哈吉埃米尔家族，切普尼突厥曼人')])
S(TAC, BEY, [('place.niksar', 0, 0, 'Niksar', '尼克萨尔')], [SUN], [TRK], [TKM('The Taceddin house, probably of the Çepni Turkmens', '塔杰丁家族，或出自切普尼突厥曼人', 'disputed')])
S(SUT, ('Hereditary rule of the amir with Mongol troops in Diyar Bakr and Mosul', '异密率蒙古军据迪亚巴克尔与摩苏尔之世袭统治'),
  [('place.amid', 0, 0, 'Diyarbakır (Amid), with Mosul and Akhlat', '迪亚巴克尔（阿米德），兼摩苏尔与阿赫拉特', 'seat', 'disputed')],
  [('rel.sunni_islam', 'Islam (Hajji Taghay is reported to have been a Christian)', '伊斯兰教（据载哈吉·塔海为基督徒）', 'disputed')], [PRS],
  [('eth.mongol', 'The Sutayid house, Mongols probably of the Sunud', '苏台家族，蒙古人，或出自雪你惕部', 'probable')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; about 8–10 people per km² in Anatolia, 5–7 in Iraq, Azerbaijan and Iran).', '人口：估计（数量级；安纳托利亚约每平方公里八至十人，伊拉克、阿塞拜疆与伊朗约五至七人）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
MEAS = {
    ERE: [E(90, 1340, 0.8, 'central Anatolia from Kayseri and Sivas to Ankara (no Cliopatria polygon).', '自开塞利、锡瓦斯至安卡拉之安纳托利亚中部（Cliopatria无多边形）。'),
          E(120, 1350, 1.05, 'Konya and Ankara to Erzurum at Eretna\'s height.', '埃雷特纳极盛时自科尼亚、安卡拉至埃尔祖鲁姆。'),
          E(50, 1370, 0.46, 'Kayseri, Sivas and their districts; Amasya, Tokat and Erzincan on their own.', '开塞利、锡瓦斯及其地区；阿马西亚、托卡特与埃尔津詹自立。')],
    KBD: [E(55, 1390, 0.52, 'Sivas, Kayseri and Tokat (no Cliopatria polygon).', '锡瓦斯、开塞利与托卡特（Cliopatria无多边形）。')],
    ERZ: [E(25, 1360, 0.23, 'Erzincan and Kemah, with dependent emirs at Erzurum and Bayburt (no Cliopatria polygon).', '埃尔津詹与凯马赫，兼附属之埃尔祖鲁姆与拜布尔特诸埃米尔（Cliopatria无多边形）。'),
          E(20, 1390, 0.16, 'Erzincan and its district.', '埃尔津詹及其地区。')],
    DUL: [G(30.3, 1360, 0.27, 'Beylik of Dulkadir', '1344–1374'), G(30.4, 1420, 0.29, 'Beylik of Dulkadir', '1407–1439'),
          G(30.4, 1465, 0.3, 'Beylik of Dulkadir', '1463–1511'), G(30.4, 1500, 0.32, 'Beylik of Dulkadir', '1463–1511')],
    RAM: [G(24, 1390, 0.22, 'Ramadanid Emirate', '1385–1401'), G(24, 1430, 0.23, 'Ramadanid Emirate', '1402–1449'), G(24.5, 1490, 0.26, 'Ramadanid Emirate', '1468–1511')],
    JAL: [G(503.9, 1350, 2.5, 'Jalayirid Sultanate', '1344–1362', 'Iraq with Diyar Bakr; probably too large for Hasan Buzurg\'s Iraq.', '伊拉克兼迪亚巴克尔；就哈桑·布祖尔格之伊拉克而言或偏大。', 'disputed'),
          G(711.8, 1370, 4.0, 'Jalayirid Sultanate', '1363–1374'), G(491.3, 1385, 2.4, 'Jalayirid Sultanate', '1375–1394'),
          E(150, 1408, 1.05, 'Baghdad and Azerbaijan under Ahmad (1405–1410), then lower Iraq and Khuzestan.', '艾哈迈德据巴格达与阿塞拜疆（1405—1410年），其后为下伊拉克与胡齐斯坦。')],
    QQ: [E(80, 1370, 0.5, 'the country between Mosul and Lake Van (Cliopatria\'s 339 thousand km² for 1375–1384 takes in Azerbaijan).', '摩苏尔至凡湖之间（Cliopatria 1375—1384年之三十三万九千平方公里含阿塞拜疆）。'),
         G(294.1, 1390, 1.7, 'Qara Qoyunlu', '1385–1394'), G(440.3, 1418, 2.6, 'Qara Qoyunlu', '1415–1439'), G(440.3, 1430, 2.4, 'Qara Qoyunlu', '1415–1439'),
         G(516.6, 1455, 3.5, 'Qara Qoyunlu', '1440–1462')],
    AQ: [G(77.5, 1420, 0.62, 'Aq Qoyunlu', '1415–1439'), G(233.3, 1445, 1.5, 'Aq Qoyunlu', '1440–1452'), G(697.8, 1470, 4.0, 'Aq Qoyunlu', '1468–1474'),
         G(1701.5, 1480, 7.0, 'Aq Qoyunlu', '1475–1501', 'Uzun Hasan\'s and Ya\'qub\'s empire from Diyar Bakr to Kerman and the Gulf.', '乌宗·哈桑与叶尔孤白之帝国，自迪亚巴克尔至克尔曼与海湾。'),
         G(1542.6, 1503, 5.5, 'Aq Qoyunlu', '1502–1506', 'The polygon still draws the lands lost to Shah Ismail; probably too large.', '此多边形仍含已失于伊斯玛仪沙之地，或偏大。', 'disputed')],
    HAC: [E(4, 1340, 0.038, 'the hills round Mesudiye to the coast at Fatsa and Ünye (no Cliopatria polygon).', '梅苏迪耶周边山地至法特萨与云耶海岸（Cliopatria无多边形）。'),
          E(6, 1395, 0.065, 'Ordu and Giresun with the hinterland.', '奥尔杜与吉雷松及其腹地。'), E(6, 1410, 0.057, 'Ordu and Giresun with the hinterland.', '奥尔杜与吉雷松及其腹地。')],
    TAC: [E(6, 1370, 0.062, 'Niksar and the Lycus valley to Limnia (12,000 soldiers in 1386).', '尼克萨尔与吕科斯河谷至利姆尼亚（1386年有兵一万二千）。'),
          E(4, 1410, 0.042, 'Niksar and part of Canik.', '尼克萨尔与贾尼克一部。')],
    SUT: [E(60, 1340, 0.41, 'Diyar Bakr with Mosul and Akhlat (no Cliopatria polygon).', '迪亚巴克尔兼摩苏尔与阿赫拉特（Cliopatria无多边形）。')]}
GRADED = LEGA + [HAC, TAC, SUT]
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
d.unlink_event('E03265', JAL, reason='The Jalayirid span now starts in 1336 (Hasan Buzurg\'s victory over Ali Padshah); Abu Sa\'id\'s death (1335) is its nominal start (V33)', source=W)
ev('Battle of Karanbük', '卡兰比克之战', 'evt.battle', 1343, 1343, [(ERE, 'party', 'phase'), (CHB, 'party', '')],
   'Eretna defeated the Chobanid army under the khan Süleyman between Sivas and Erzincan (September–October 1343) and then had the khutba read in his own name.',
   '埃雷特纳于锡瓦斯与埃尔津詹之间败可汗苏莱曼所率之丘拜尼军（1343年9—10月），其后以己名诵呼图白。', src='enwiki;' + NERE)
ev('Hajji Taghay takes Diyar Bakr', '哈吉·塔海据迪亚巴克尔', 'evt.invasion', 1336, 1336, [(SUT, 'party', 'start')],
   'After the fall of the Oirat Ali Padshah, Sutay\'s son Hajji Taghay took Diyar Bakr, Mosul and Akhlat.', '瓦剌之阿里·帕迪沙败亡后，苏台之子哈吉·塔海据迪亚巴克尔、摩苏尔与阿赫拉特。', certainty='disputed')
ev('Bayram Khwaja takes power', '拜拉姆·霍贾夺权', 'evt.coup', 1351, 1351, [(QQ, 'party', 'start'), (SUT, 'affected', 'end')],
   'Husayn b. Taybugha murdered the Sutayid Pir Muhammad and was in turn displaced by Bayram Khwaja, who took Mosul and Erciş.',
   '侯赛因·本·泰布加杀苏台家之皮尔·穆罕默德，旋为拜拉姆·霍贾所取代，后者据摩苏尔与埃尔吉什。', src='enwiki;' + NQQ, start_precision='circa', end_precision='circa', certainty='disputed')
ev('Jalayirid conquest of Tabriz', '札剌亦儿家取大不里士', 'evt.invasion', 1360, 1360, [(JAL, 'party', '')],
   'After the Golden Horde withdrew from Azerbaijan and a Muzaffarid occupation of four months, Shaykh Uways took Tabriz and made it his capital beside Baghdad.',
   '金帐汗国撤出阿塞拜疆并经穆扎法尔家占领四月后，谢赫·乌维斯取大不里士，与巴格达并为都城。', src='enwiki;' + NJAL, place_id='place.tabriz')
ev('Battle of Muş', '穆什之战', 'evt.battle', 1366, 1366, [(JAL, 'party', ''), (QQ, 'affected', '')],
   'Shaykh Uways defeated the Qara Qoyunlu under Bayram Khwaja near Muş after Bayram\'s siege of Mardin.', '拜拉姆·霍贾围马尔丁后，谢赫·乌维斯于穆什附近败黑羊部。', src='enwiki;' + NQQ)
ev('Turkmen victory at the Syrian Gates', '突厥曼人于叙利亚门之胜', 'evt.battle', 1379, 1379, [(RAM, 'party', ''), (DUL, 'party', ''), (MAM, 'party', '')],
   'Ibrahim I of the Ramadanids and Khalil of Dulkadir ambushed a Mamluk army under the na\'ib of Aleppo between the sea and the mountains and took him prisoner.',
   '拉马丹家之易卜拉欣一世与杜勒卡迪尔之哈利勒于海山之间伏击阿勒颇纳伊卜所率之马穆鲁克军，并俘之。', src=RU, certainty='disputed')
ev('Kadi Burhan al-Din takes the sultanate', '卡迪·布尔汉丁称苏丹', 'evt.coup', 1381, 1381, [(ERE, 'affected', 'end'), (KBD, 'party', 'start')],
   'The vizier and regent Kadi Burhan al-Din deposed the child Muhammad II Chelebi and proclaimed himself sultan at Sivas (January 1381).',
   '维齐尔兼摄政卡迪·布尔汉丁废幼主穆罕默德二世·切莱比，于锡瓦斯自立为苏丹（1381年1月）。', src='enwiki;' + NKBD, place_id='place.sivas')
ev('Battle of Taceddin and Süleyman', '塔杰丁与苏莱曼之战', 'evt.battle', 1386, 1386, [(TAC, 'affected', ''), (HAC, 'party', 'phase')],
   'Taceddin attacked Süleyman of Hacıemir with about 12,000 horsemen and fell in battle (24 October 1386); Kadi Burhan al-Din then took Niksar.',
   '塔杰丁率骑兵约一万二千攻哈吉埃米尔之苏莱曼，战死（1386年10月24日）；卡迪·布尔汉丁随即取尼克萨尔。', src=RU)
ev('Timur\'s capture of Baghdad (1393)', '帖木儿取巴格达（1393年）', 'evt.siege', 1393, 1393, [(JAL, 'affected', ''), (TIM, 'party', '')],
   'Timur took Baghdad after Ahmad Jalayir fled to the Mamluks; Ahmad returned with Mamluk help in 1394.', '艾哈迈德·札剌亦儿奔马穆鲁克后帖木儿取巴格达；1394年艾哈迈德借马穆鲁克之助复归。',
   src='enwiki;' + NJAL, place_id='place.baghdad', wikidata='Q110425583')
ev('Death of Kadi Burhan al-Din and the fall of Sivas', '卡迪·布尔汉丁之死与锡瓦斯陷落', 'evt.annexation', 1398, 1398,
   [(KBD, 'affected', 'end'), (AQ, 'party', ''), (OTT, 'party', ''), (TAC, 'affected', 'end')],
   'Qara Yuluk Osman of the Aq Qoyunlu killed Kadi Burhan al-Din (July 1398); the notables of Sivas handed the city to Bayezid I, and the Canik lords entered Ottoman service.',
   '白羊王朝之卡拉·尤鲁克·奥斯曼杀卡迪·布尔汉丁（1398年7月）；锡瓦斯显贵以城献巴耶济德一世，贾尼克诸领主入奥斯曼效力。', src='enwiki;' + NKBD, place_id='place.sivas')
ev('Timur\'s defeat of Qara Yusuf', '帖木儿败卡拉·优素福', 'evt.invasion', 1400, 1400, [(QQ, 'affected', 'end'), (TIM, 'party', '')],
   'Timur\'s army defeated the Qara Qoyunlu; Qara Yusuf fled to Bayezid I and then to Mamluk Syria.', '帖木儿军败黑羊部；卡拉·优素福奔巴耶济德一世，后奔马穆鲁克之叙利亚。', src='enwiki;' + NQQ)
ev('Siege of Baghdad (1401)', '巴格达之围（1401年）', 'evt.siege', 1401, 1401, [(JAL, 'affected', 'end'), (TIM, 'party', '')],
   'Timur besieged Baghdad for forty days, stormed it and massacred its people; Ahmad Jalayir had fled to the Ottomans.', '帖木儿围巴格达四十日，破城屠戮；艾哈迈德·札剌亦儿已奔奥斯曼。',
   src='enwiki;' + NJAL, place_id='place.baghdad', wikidata='Q110425949')
ev('Battle of Nakhchivan (1406)', '纳希切万之战（1406年）', 'evt.battle', 1406, 1406, [(QQ, 'party', ''), (TIM, 'party', '')],
   'Qara Yusuf defeated the Timurid Abu Bakr, son of Miran Shah (14 October 1406), and took back Tabriz.', '卡拉·优素福败米兰沙之子、帖木儿家之阿布·伯克尔（1406年10月14日），收复大不里士。',
   src='enwiki;' + NQQ, place_id='place.nakhchivan', wikidata='Q4871847')
ev('Death of Sultan Ahmad Jalayir', '苏丹艾哈迈德·札剌亦儿之死', 'evt.battle', 1410, 1410, [(JAL, 'affected', ''), (QQ, 'party', '')],
   'Qara Yusuf defeated Ahmad Jalayir near Tabriz and had him killed; Shah Walad succeeded at Baghdad.', '卡拉·优素福于大不里士附近败艾哈迈德·札剌亦儿并杀之；沙·瓦拉德于巴格达继立。', src='enwiki;' + NJAL)
ev('Qara Yusuf takes Erzincan', '卡拉·优素福取埃尔津詹', 'evt.siege', 1410, 1410, [(ERZ, 'affected', 'end'), (QQ, 'party', '')],
   'After a siege of 45 days Mutahharten\'s grandson Shaykh Hasan surrendered Erzincan; Qara Yusuf appointed Pir Umar its governor.', '围城四十五日后穆塔哈尔滕之孙谢赫·哈桑以埃尔津詹降；卡拉·优素福任皮尔·欧麦尔为总督。',
   place_id='place.erzincan', certainty='disputed')
ev('Qara Qoyunlu capture of Baghdad', '黑羊王朝取巴格达', 'evt.siege', 1411, 1411, [(JAL, 'affected', ''), (QQ, 'party', '')],
   'The Qara Qoyunlu took Baghdad from Shah Walad\'s heirs; the Jalayirid princes withdrew to Hilla, Wasit and Shushtar.', '黑羊王朝自沙·瓦拉德之嗣手中取巴格达；札剌亦儿诸王子退据希拉、瓦西特与舒什塔尔。',
   src='enwiki;' + NJAL, place_id='place.baghdad')
ev('Shah Rukh\'s campaigns against the Qara Qoyunlu', '沙哈鲁征讨黑羊王朝', 'evt.invasion', 1420, 1435, [(QQ, 'affected', ''), (TIM, 'party', '')],
   'Shah Rukh invaded Azerbaijan three times (1420–1421, 1429, 1434–1435), defeating Iskandar and setting up his brother Jahan Shah as a Timurid vassal.',
   '沙哈鲁三度入侵阿塞拜疆（1420—1421年、1429年、1434—1435年），败伊斯坎达尔，立其弟贾汗·沙为帖木儿家附庸。', src='enwiki;' + NQQ)
ev('Fall of Hilla and death of Husayn II', '希拉陷落与侯赛因二世之死', 'evt.siege', 1431, 1431, [(JAL, 'affected', 'end'), (QQ, 'party', '')],
   'The Qara Qoyunlu prince Ispan, invited by Husayn II\'s emirs, took Hilla (October 1431); Husayn was pursued and killed on 9 November 1431.',
   '黑羊王朝王子伊斯潘应侯赛因二世诸埃米尔之邀取希拉（1431年10月）；侯赛因遭追击，于1431年11月9日被杀。', src='enwiki;' + NJAL, place_id='place.hillah')
ev('Battle of Chapakchur', '查帕克丘尔之战', 'evt.battle', 1467, 1467, [(QQ, 'affected', ''), (AQ, 'party', '')],
   'Uzun Hasan surprised and killed Jahan Shah in eastern Anatolia (November 1467), breaking the Qara Qoyunlu.', '乌宗·哈桑于东安纳托利亚突袭并杀贾汗·沙（1467年11月），黑羊王朝由是崩溃。',
   src='enwiki;' + NAQ, wikidata='Q4870710')
ev('Shah Suwar\'s war with the Mamluks', '沙·苏瓦尔与马穆鲁克之战', 'evt.war', 1468, 1472, [(DUL, 'party', ''), (MAM, 'party', ''), (RAM, 'affected', '')],
   'Shah Suwar of Dulkadir, backed by the Ottomans, defeated Mamluk armies (1468), took Adana, Tarsus and Sis from the Ramadanids, and was captured and executed in Cairo (1472).',
   '奥斯曼所扶之杜勒卡迪尔沙·苏瓦尔败马穆鲁克诸军（1468年），自拉马丹家取阿达纳、塔尔苏斯与西斯，后被擒，于开罗被处死（1472年）。', src='enwiki;' + RU)
ev('Aq Qoyunlu conquest of the Qara Qoyunlu', '白羊王朝征服黑羊王朝', 'evt.invasion', 1468, 1469, [(QQ, 'affected', 'end'), (AQ, 'party', '')],
   'Uzun Hasan defeated Hasan Ali, who took his own life, and occupied Azerbaijan and Iraq; Abu Yusuf\'s hold on Fars ended in 1469.', '乌宗·哈桑败哈桑·阿里，后者自尽，遂据阿塞拜疆与伊拉克；阿布·优素福据法尔斯至1469年而终。', src='enwiki;' + NQQ)
ev('Battle of Otlukbeli', '奥特卢克贝利之战', 'evt.battle', 1473, 1473, [(AQ, 'affected', ''), (OTT, 'party', '')],
   'Mehmed II\'s army, with its artillery and firearms, defeated Uzun Hasan near Tercan (11 August 1473).', '穆罕默德二世之军以火炮与火器于特尔詹附近败乌宗·哈桑（1473年8月11日）。',
   src='enwiki;' + NAQ, wikidata='Q2007212')
ev('Battle of Sharur', '沙鲁尔之战', 'evt.battle', 1501, 1501, [(AQ, 'affected', ''), (SAF, 'party', 'start')],
   'Shah Ismail defeated Alvand of the Aq Qoyunlu at Sharur near Nakhchivan and entered Tabriz, where he proclaimed himself shah.', '伊斯玛仪沙于纳希切万附近之沙鲁尔败白羊王朝之阿尔万德，入大不里士称沙。',
   src='enwiki;' + NAQ, wikidata='Q12849799')
ev('Safavid conquest of Baghdad (1508)', '萨法维取巴格达（1508年）', 'evt.invasion', 1508, 1508, [(AQ, 'affected', 'end'), (SAF, 'party', '')],
   'Shah Ismail took Baghdad; Sultan Murad, the last Aq Qoyunlu ruler, fled to the Ottomans.', '伊斯玛仪沙取巴格达；末代白羊君主苏丹穆拉德奔奥斯曼。', src='enwiki;' + NAQ, place_id='place.baghdad')
ev('Battle of Turnadağ', '图尔纳达格之战', 'evt.battle', 1515, 1515, [(DUL, 'affected', 'end'), (OTT, 'party', '')],
   'Selim I\'s army under Hadım Sinan Pasha defeated and killed Ala al-Dawla (June 1515); Ali, son of Shah Suwar, was installed as an Ottoman sanjak-bey.',
   '塞利姆一世之军由哈德姆·锡南帕夏统率，败杀阿拉·道拉（1515年6月）；沙·苏瓦尔之子阿里被立为奥斯曼桑贾克贝伊。', src='enwiki;' + NDUL, wikidata='Q6065626')
ev('Ottoman suzerainty over the Ramadanids', '奥斯曼加宗主权于拉马丹家', 'evt.annexation', 1516, 1516, [(RAM, 'affected', 'end'), (OTT, 'party', '')],
   'On his way to Syria Selim I brought the Ramadanids into submission; the later beys governed Adana as Ottoman sanjak-beys until 1608.', '塞利姆一世赴叙利亚途中迫拉马丹家降附；其后诸贝伊为奥斯曼桑贾克贝伊治阿达纳至1608年。',
   src='enwiki;' + NRAM, place_id='place.adana')
ev('Ottoman annexation of the Canik beyliks', '奥斯曼吞并贾尼克诸侯国', 'evt.annexation', 1427, 1428, [(HAC, 'affected', 'end'), (TAC, 'affected', 'end'), (OTT, 'party', '')],
   'Murad II\'s governor of Amasya, Yörgüç Pasha, ended the last Canik beyliks; Hüsameddin Hasan of the Taceddinids surrendered (1428).', '穆拉德二世之阿马西亚总督约尔居奇帕夏终结末代贾尼克诸侯国；塔杰丁家之胡萨梅丁·哈桑投降（1428年）。',
   src='enwiki;' + NTAC, start_precision='circa', end_precision='', certainty='disputed')
d.link_event('E02608', AQ, 'party', '', note_en='Qara Osman fought for Timur and received Diyar Bakr.', note_zh='卡拉·奥斯曼为帖木儿而战，受封迪亚巴克尔。', source=W)
d.link_event('E02608', ERZ, 'party', '', note_en='Mutahharten joined Timur\'s campaign.', note_zh='穆塔哈尔滕随帖木儿出征。', source=W)
d.link_event('E02608', TAC, 'affected', 'start', note_en='Mahmud ruled again after the battle.', note_zh='战后马哈茂德复治。', source=W)
d.link_event('E02608', HAC, 'affected', 'phase', note_en='Hacı Emir II ruled on his own after the battle.', note_zh='战后哈吉·埃米尔二世自立。', source=W)

# ------------------------------------------------------------------ 7. records (C188 remainder: the Kubadoğulları and Bafra, D7 a)
d.add_exclusion(name_en='Kubadoğulları (Beylik of Samsun and Ladik)', name_zh='库巴德家（萨姆松与拉迪克侯国）', start=1318, end=1422, start_precision='circa', end_precision='exact',
                region_id=WA, outcome='defer',
                reason_en='Tested (S184 C188; S205 D7 a): the line of Taceddin Altunbaş, a grandson of the Seljuk Kaykaus II, held Ladik, Kavak and later Samsun after 1318; '
                          'Keykubad and Ali are undated, Ali was subject to the Kutlushah emirs of Amasya, Cüneyd held Samsun as an Ottoman vassal (1398) and on his own '
                          'after Ankara until c. 1419, and Hüseyin held it briefly in 1422 (enwiki "Kubadoğulları Beylik", ruwiki "Бейлики Джаник"): no dated ruler list '
                          'before 1398 and uncertain V1–V3; decided by the Stage 3 close with TDV "Kubadoğulları"',
                reason_zh='经检验（S184 C188；S205 D7 a）：塞尔柱凯考斯二世之孙塔杰丁·阿尔滕巴什一系1318年后据拉迪克、卡瓦克，后据萨姆松；凯库巴德与阿里年代不详，阿里臣属阿马西亚之库特卢沙家，'
                          '居奈德为奥斯曼附庸据萨姆松（1398年），安卡拉之战后自立至约1419年，侯赛因1422年短暂据之（英文维基“库巴德侯国”，俄文维基“贾尼克诸侯国”）：1398年前无纪年之统治者表，'
                          'V1—V3不明；以伊斯兰百科全书（TDV）“库巴德家”条于第三阶段收尾前定之', source=W + ';' + RU)
d.add_exclusion(name_en='Beylik of Bafra', name_zh='巴夫拉侯国', start=1330, end=1420, start_precision='circa', end_precision='circa',
                region_id=WA, outcome='defer',
                reason_en='Tested (S184 C188; S204, S205 D7 a): a Canik beylik round Bafra, under the Candarids after 1322; al-Umari names its emir Murad Bey and the '
                          'tomb of Emirza Bey (inscription of 1381) shows a local house, about 1,000 soldiers (Astarabadi); its beys submitted to Bayezid I (1393), '
                          'Cüneyd Kubadoğlu and the Candarid Hızır held Bafra after Ankara, and it passed to the Ottomans in 1419/20 (ruwiki "Бейлик Бафры"; enwiki '
                          'gives 1460): no ruler list or dates; decided by the Stage 3 close',
                reason_zh='经检验（S184 C188；S204、S205 D7 a）：巴夫拉一带之贾尼克侯国，1322年后在詹达尔家之下；乌马里记其埃米尔名穆拉德贝伊，埃米尔扎贝伊之墓（1381年铭文）见有本地家族，'
                          '约有兵一千（阿斯塔拉巴迪）；其诸贝伊降巴耶济德一世（1393年），安卡拉之战后库巴德家之居奈德与詹达尔家之希德尔据巴夫拉，1419/20年归奥斯曼（俄文维基“巴夫拉侯国”；英文维基作1460年）：'
                          '无统治者表与年代；于第三阶段收尾前定之', source=W + ';' + RU)

# ------------------------------------------------------------------ 8. administrations (W10): none — the beyliks and emirates became Ottoman sanjaks
#     (Dulkadir, Adana, Sivas, Canik) or Safavid and Ottoman provinces, parts of polities in the data; the Mamluk garrisons in Cilicia are Mamluk territory.

# ------------------------------------------------------------------ 9. relations
d.delete_relation(ILK, JAL, 'succeeded_by', 1335, reason='re-added without a year: the Ilkhanate ends in 1335 and the Jalayirid span starts in 1336 (V10)', source=W)
REL = [(ILK, JAL, 'succeeded_by', '', '', 'The Jalayirids, ruling through puppet khans, held Iraq and later Azerbaijan.', '以傀儡诸汗统治之札剌亦儿家据伊拉克，后据阿塞拜疆。', 'probable'),
       (ILK, ERE, 'succeeded_by', '', '', 'Eretna, the Ilkhanid governor\'s deputy, held Anatolia after Abu Sa\'id\'s death.', '伊儿汗总督之副手埃雷特纳于不赛因卒后据安纳托利亚。', 'probable'),
       (ERE, JAL, 'vassal_of', 1336, 1338, 'Hasan Buzurg confirmed Eretna as governor of Anatolia.', '哈桑·布祖尔格确认埃雷特纳为安纳托利亚总督。', 'disputed'),
       (ERE, MAM, 'vassal_of', 1339, 1352, 'Eretna sought Mamluk protection as their na\'ib; nominal.', '埃雷特纳求马穆鲁克庇护，为其纳伊卜；属名义。', 'disputed'),
       (KBD, OTT, 'merged_into', 1398, '', 'The notables of Sivas handed the city to Bayezid I.', '锡瓦斯显贵以城献巴耶济德一世。', 'certain'),
       (ERZ, ERE, 'vassal_of', 1348, 1379, 'Ahi Ayna and Pir Husayn under Eretnid suzerainty.', '阿希·艾纳与皮尔·侯赛因在埃雷特纳宗主之下。', 'probable'),
       (ERZ, TIM, 'vassal_of', 1387, 1403, 'Mutahharten acknowledged Timur.', '穆塔哈尔滕奉帖木儿。', 'probable'),
       (ERZ, QQ, 'merged_into', 1410, '', 'Qara Yusuf took Erzincan.', '卡拉·优素福取埃尔津詹。', 'probable'),
       (DUL, MAM, 'vassal_of', 1337, 1515, 'Mamluk na\'ibs at times; the Mamluks backed rival princes.', '时为马穆鲁克之纳伊卜；马穆鲁克扶植宗室中之对立者。', 'probable'),
       (DUL, OTT, 'merged_into', 1515, '', 'Selim I installed Ali as an Ottoman sanjak-bey.', '塞利姆一世立阿里为奥斯曼桑贾克贝伊。', 'certain'),
       (RAM, MAM, 'vassal_of', 1378, 1516, 'Na\'ibs of Adana under Mamluk confirmation.', '经马穆鲁克确认之阿达纳纳伊卜。', 'probable'),
       (RAM, OTT, 'merged_into', 1516, '', 'Selim I imposed Ottoman suzerainty; the beys became sanjak-beys.', '塞利姆一世加以奥斯曼宗主权；诸贝伊为桑贾克贝伊。', 'certain'),
       (JAL, TIM, 'vassal_of', 1411, 1431, 'The princes in lower Iraq as vassals of Shah Rukh.', '下伊拉克诸王子为沙哈鲁之附庸。', 'probable'),
       (JAL, QQ, 'merged_into', 1431, '', 'The Qara Qoyunlu took Hilla.', '黑羊王朝取希拉。', 'probable'),
       (QQ, JAL, 'vassal_of', 1374, 1382, 'Bayram Khwaja and Qara Muhammad as Jalayirid vassals.', '拜拉姆·霍贾与卡拉·穆罕默德为札剌亦儿附庸。', 'probable'),
       (QQ, TIM, 'vassal_of', 1436, 1447, 'Jahan Shah as Shah Rukh\'s vassal.', '贾汗·沙为沙哈鲁之附庸。', 'certain'),
       (AQ, TIM, 'vassal_of', 1402, 1447, 'Diyar Bakr granted by Timur; the house under Timurid suzerainty.', '帖木儿授以迪亚巴克尔；此家在帖木儿家宗主之下。', 'probable'),
       (AQ, SAF, 'merged_into', 1508, '', 'Shah Ismail took Baghdad.', '伊斯玛仪沙取巴格达。', 'certain'),
       (HAC, OTT, 'vassal_of', 1398, 1402, 'Süleyman accepted Ottoman suzerainty.', '苏莱曼奉奥斯曼宗主。', 'probable'),
       (HAC, TIM, 'vassal_of', 1402, 1405, 'Hacı Emir II tributary to Timur (Clavijo).', '哈吉·埃米尔二世向帖木儿纳贡（克拉维霍）。', 'probable'),
       (HAC, OTT, 'merged_into', 1427, '', 'The Ottomans annexed the beylik.', '奥斯曼吞其国。', 'probable'),
       (TAC, KBD, 'vassal_of', 1386, 1394, 'Mahmud acknowledged Kadi Burhan al-Din.', '马哈茂德奉卡迪·布尔汉丁。', 'disputed'),
       (TAC, OTT, 'merged_into', 1428, '', 'Hasan surrendered to Yörgüç Pasha.', '哈桑降于约尔居奇帕夏。', 'probable'),
       (SUT, QQ, 'succeeded_by', 1351, '', 'Bayram Khwaja took Mosul and Erciş after the Sutayids.', '苏台家之后拜拉姆·霍贾据摩苏尔与埃尔吉什。', 'disputed')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags (§7c strict): none
CW = [(JAL, 'Jalayirid Sultanate', 'same', 'Q866716', 'Snapshots 1344–1401 (238–712 thousand km²) (date_check: the data has 1336–1401 and 1405–1431)', '快照1344—1401年（二十三万八千至七十一万二千平方公里）（date_check：本数据为1336—1401年与1405—1431年）'),
      (DUL, 'Beylik of Dulkadir', 'same', 'Q1264808', 'Snapshots 1344–1515 (30 thousand km²)', '快照1344—1515年（三万平方公里）'),
      (QQ, 'Qara Qoyunlu', 'same', 'Q324470', 'Snapshots 1375–1467 (20–517 thousand km²; 1407–1414 an artefact of 20 thousand) (date_check: the data has c. 1351–1400 and 1405–1469)', '快照1375—1467年（二万至五十一万七千平方公里；1407—1414年之二万平方公里为误差）（date_check：本数据为约1351—1400年与1405—1469年）'),
      (RAM, 'Ramadanid Emirate', 'same', 'Q2261321', 'Snapshots 1385–1515 (24 thousand km²) (date_check: the data has c. 1378–1516)', '快照1385—1515年（二万四千平方公里）（date_check：本数据为约1378—1516年）'),
      (AQ, 'Aq Qoyunlu', 'same', 'Q555994', 'Snapshots 1407–1511 (57–1,702 thousand km²) (date_check: the data has c. 1396–1508)', '快照1407—1511年（五万七千至一百七十万平方公里）（date_check：本数据为约1396—1508年）')]
for pid, nm, rel_, q, en, zh in CW:
    d.set_crosswalk(pid, nm, relation=rel_, wikidata=q, source=CLIO, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region the Ilkhanate and the atabeg states (S202), the western beyliks (S204), the Timurids (S180).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in local wars and raids.', '于地方战事与袭掠中自保。')
CU = g('C', 'Ordinary output: mosques, madrasas and tombs.', '一般成就：清真寺、经学院与陵墓。')
GC = g('C', 'Rule through the ruler\'s house and the tribal emirs.', '经君主家族与部落诸埃米尔统治。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
TRANS = g('C', 'Caravan trade between Tabriz, Anatolia and Syria.', '大不里士、安纳托利亚与叙利亚间之商队贸易。')
VAS = g('D', 'Survives under stronger neighbours.', '依附强邻存续。')
WEAK = g('D', 'Emirs act on their own; short or contested reigns.', '诸埃米尔各自为政；在位短暂或争位。')
SMALL = g('D', 'A small district and a few towns.', '小区域与少数城镇。')
DEC = g('D', 'Lost core lands to Timur and the Turkmens.', '核心之地失于帖木儿与突厥曼人。')
RT = {}
RT[ERE] = [CC(AGR, LOCW, CU, TC, GC, SC),
           CC(TRANS, g('C', 'Beat the Chobanid army at Karanbük (1343).', '于卡兰比克败丘拜尼军（1343年）。'), CU, TC, GC, SC),
           CC(AGR, LOCW, CU, TC, WEAK, SC)]
RT[KBD] = [CC(AGR, g('C', 'Held off Ottomans, Karamanids, Mamluks and Turkmens for 17 years.', '十七年间抵御奥斯曼、卡拉曼、马穆鲁克与突厥曼人。'),
              g('C', 'The sultan\'s own Turkish and Persian divan; Astarabadi\'s Bazm u Razm.', '苏丹自撰之突厥语与波斯语诗集；阿斯塔拉巴迪《宴与战》。'), TC, GC, SC)]
RT[ERZ] = [CC(g('C', 'Erzincan textiles sold as far as Italy; copper mines.', '埃尔津詹之织物远销意大利；铜矿。'), LOCW, CU, TC, GC, SC),
           CC(AGR, VAS, g('C', 'Manuscripts and the Tarikh-i Chingiz Khan written at Erzincan.', '埃尔津詹之抄本与《成吉思汗史》。'), TC, GC, SC)]
RT[DUL] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, WEAK, SC),
           CC(AGR, g('C', 'Ala al-Dawla fought the Safavids and kept a buffer state to 1515.', '阿拉·道拉与萨法维交战，保缓冲国至1515年。'), CU, TC, GC, SC)]
RT[RAM] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, GC, SC),
           CC(g('C', 'The Cilician plain and the port of Ayas.', '奇里乞亚平原与阿亚斯港。'), VAS, g('C', 'The Ulu Mosque of Adana (1513).', '阿达纳大清真寺（1513年）。'), TC, GC, SC)]
RT[JAL] = [CC(TRANS, LOCW, CU, TC, GC, SC),
           CC(g('B', 'Baghdad and Tabriz on the long-distance routes; Uways revived trade with the Italians.', '巴格达与大不里士居长途商路；乌维斯复兴与意大利人之贸易。'),
              g('B', 'Took Tabriz, Shiraz and Tiflis; overlord of the Shirvanshahs.', '取大不里士、设拉子与第比利斯；为希尔万沙之宗主。'),
              g('B', 'The Jalayirid school of painting, a source of later Persian painting.', '札剌亦儿画派，后世波斯细密画之源。'), TC, GC, SC),
           CC(TRANS, DEC, g('B', 'Baghdad painting: the Khamsa of Nizami (1386–1388).', '巴格达画坊：尼扎米《五卷诗》（1386—1388年）。'), TC, WEAK, SC),
           CC(AGR, VAS, CU, TC, WEAK, SC)]
RT[QQ] = [CC(AGR, LOCW, CU, TC, GC, SC),
          CC(AGR, g('C', 'Resisted Timur; took Mardin\'s submission.', '抗帖木儿；使马尔丁降附。'), CU, TC, GC, SC),
          CC(TRANS, g('B', 'Beat the Timurids at Nakhchivan and Sardrud; took Baghdad and Erzincan.', '于纳希切万与萨尔德鲁德败帖木儿家；取巴格达与埃尔津詹。'), CU, TC, GC, SC),
          CC(TRANS, g('D', 'Defeated three times by Shah Rukh.', '三度为沙哈鲁所败。'), CU, TC, WEAK, SC),
          CC(g('B', 'Tabriz, Baghdad and Fars under one rule; trade to the Gulf.', '大不里士、巴格达与法尔斯同归一统；商路通海湾。'),
             g('B', 'Conquered Iraq, Fars and Kerman; held Herat briefly (1458).', '征服伊拉克、法尔斯与克尔曼；一度据赫拉特（1458年）。'),
             g('B', 'The Blue Mosque of Tabriz; Jahan Shah\'s Turkish and Persian poetry.', '大不里士蓝色清真寺；贾汗·沙之突厥语与波斯语诗。'), TC, GC, SC)]
RT[AQ] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, WEAK, SC),
          CC(g('B', 'Tabriz, the Gulf trade and the Venetian connection.', '大不里士、海湾贸易与威尼斯之联系。'),
             g('B', 'Destroyed the Qara Qoyunlu and the Timurid Abu Sa\'id; lost to Ottoman guns.', '灭黑羊王朝，败帖木儿家卜撒因；不敌奥斯曼火器。'),
             g('B', 'Abu Bakr Tihrani\'s Kitab-i Diyarbakriyya; Tabriz painting.', '阿布·伯克尔·提赫拉尼《迪亚巴克尔史》；大不里士画坊。'), TC,
             g('B', 'Uzun Hasan\'s qanun-names, kept by the Ottomans in eastern Anatolia.', '乌宗·哈桑之法典，奥斯曼于东安纳托利亚沿用之。'), SC),
          CC(TRANS, g('C', 'Defeated Shaykh Haydar and the Safavid order (1488).', '败谢赫·海达尔与萨法维教团（1488年）。'),
             g('B', 'The Tabriz court of Ya\'qub: Turkman painting and Persian letters.', '叶尔孤白之大不里士宫廷：土库曼画风与波斯文学。'), TC, GC, SC),
          CC(AGR, DEC, CU, TC, WEAK, SC)]
RT[HAC] = [CC(SMALL, LOCW, CU, TC, GC, SC), CC(SMALL, LOCW, CU, TC, GC, SC), CC(SMALL, VAS, CU, TC, GC, SC)]
RT[TAC] = [CC(SMALL, LOCW, CU, TC, GC, SC), CC(SMALL, VAS, CU, TC, WEAK, SC)]
RT[SUT] = [CC(AGR, LOCW, g('C', 'Limited evidence; no buildings or works attributed to the house.', '证据有限；无可归于此家之建筑或著作。'), TC, WEAK, SC)]
RSRC = {ERE: 'enwiki;' + NERE, KBD: 'enwiki;' + NKBD, ERZ: 'enwiki', DUL: 'enwiki;' + NDUL, RAM: 'enwiki;' + NRAM, JAL: 'enwiki;' + NJAL,
        QQ: 'enwiki;' + NQQ, AQ: 'enwiki;' + NAQ, HAC: 'enwiki;' + RU, TAC: 'enwiki;' + NTAC, SUT: 'enwiki;' + NSUT}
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
