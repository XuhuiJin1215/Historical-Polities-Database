"""S203 — S3-G06-B18: Yemen, the Hejaz and eastern Arabia, 897–1925. The Najahids, Sulayhids, Zurayids, Rasulids and Tahirids of Yemen,
the Uyunids, Usfurids, Jarwanids and Jabrids of eastern Arabia, the Nabhanis of Oman re-phased; the Zaydi imamate of Yemen (S184 C136), the
Sulaymanids (C149), the Hamdanids of Yemen (C161), the Mahdids (C174) and the Sharifate of Medina (C164, tested) added; the Sharifate of
Mecca (C142) built on the Kingdom of Hejaz (P01067) as one polity 967–1925; Kish (C163) and the later Ibadi imamate of Oman recorded `defer`.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S203-G06-B18.md. Template: changes/S202_G06_B17.py.
West Asia Rules R1–R8 (standards v1.51). Vassals keeping their own succession and wars: S30 / v1.21 (the Rus model); a foreign power's choice of a
prince of the house is investiture (S128, S176 R5); a restoration after more than 25 years is a new polity unless self-government continued.
Batch size: 57 phases and about 270 ruler rows researched (W1 guide about 45 and 200): kept whole by Xuhui's choice (2026-11-18).

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Zaydi imamate (C136): 'a' one polity 897–1572 (the interregna 1067–1138 and 1171–1187 kept: Bosworth names Zaydi leaders in the first,
     the sharifian lords kept their fortresses) | 'b' two polities, 897–1067 and 1138–1572.
  D2 Sharifate of Mecca (C142) and the Kingdom of Hejaz (P01067): 'a' one polity 967–1925 on P01067 (the kingdom of 1916 a phase: same house,
     ruler, seat and land; gaps 1222–1232 and 1241–1250 under Ayyubid and Rasulid governors) | 'b' a new polity 967–1916, P01067 kept 1916–1925.
  D3 Sharifate of Medina (C164, test): 'a' added c. 940–1408 (to the Meccan sharif's vice-sultanate) | 'b' recorded i5_v1.
  D4 Eastern Arabia: 'a' Uyunids 1076–1238, Usfurids c. 1223–c. 1392, Jarwanids c. 1392–1417, Jabrids 1417–1526 (the Uyunid and Jabrid lists
     of arwiki; Kurnaz 2024 on the Jarwanids) | 'b' the legacy and enwiki years (Uyunids to 1253, Usfurids 1253–1392, Jarwanids 1310–1417, Jabrids to 1524).
  D5 End of the Tahirids (P00727): 'a' 1538 (the princes in Aden and the highland fortresses after 1517) | 'b' 1517, nominal end 1538.
  D6 The Nabhani list (P00534): 'a' the six Ibadi imams of the legacy list removed and the later imamate (1406–1624) recorded `defer` for B25 |
     'b' the imams kept in P00534 as rival claimants.

Run from the repo root:  python changes/S203_G06_B18.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S203')
NAJ, SUL, UYU, ZUR, NAB, RAS, USF, JAR, JAB, TAH, MEC = (
    'P00460', 'P00476', 'P00491', 'P00495', 'P00534', 'P00577', 'P00596', 'P00626', 'P00703', 'P00727', 'P01067')
LEGA = [NAJ, SUL, UYU, ZUR, NAB, RAS, USF, JAR, JAB, TAH, MEC]
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA}
DATE = '2026-11-18'
W = 'enwiki'
AR = 'arwiki'
WA = 'reg.west_asia'
FAT, ABB, ABB2, SEL, AYY, MAM, OTT, QAR, ZIY, YUF, HOR, SALG, POR, YAR, QAS, SAU, ILK, BUY, EGY, DIR, KAT, OMI1 = (
    'P00385', 'P00313', 'P01402', 'P00471', 'P00541', 'P00590', 'P00621', 'P00370', 'P00330', 'P01900', 'P00480', 'P00531', 'P00528',
    'P00824', 'P00813', 'P01050', 'P00598', 'P00406', 'P00924', 'P00881', 'P00686', 'P01899')
TAG = ('S3-G06-B18 (S203): ', 'S3-G06-B18（S203）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

NRAS, NNAJ, NSUL, NZUR, NHAM, NMAH, NRASU, NTAH, NCAR, KURN, IKISH, BHASH = (
    'bosworth_nid_rassids', 'bosworth_nid_najahids', 'bosworth_nid_sulayhids', 'bosworth_nid_zurayids', 'bosworth_nid_hamdanids_yemen',
    'bosworth_nid_mahdids', 'bosworth_nid_rasulids', 'bosworth_nid_tahirids', 'bosworth_nid_carmathians', 'kurnaz_jarwanids', 'iranica_kish',
    'britannica_hashimite')
EREN = 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/'
d.add_source(AR, 'Arabic Wikipedia (ar.wikipedia.org), articles read through the API', 'https://ar.wikipedia.org/', DATE,
             'Read (S203): الدولة العيونية (with its dated list of the Uyunid emirs by branch), الدولة العصفورية, الإمارة الجروانية, الدولة الجبرية '
             '(with its dated list of the Jabrid rulers), أسرة بني نبهان (list of Nabhani kings from Kashf al-ghumma).')
for args in [
        (NRAS, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Zaydi Imams" (Rassids) (read through a summary of a copy)', EREN + '42.php', DATE,
         'Read through a summary of the page: the imams from al-Hadi (284/897), al-Murtada (298/911), al-Nasir (301/913), Yahya b. Ahmad (322/934), '
         'Yusuf al-Mansur al-Da\'i (358/968), al-Qasim al-Iyani (389/998), al-Husayn al-Mahdi (401/1010), Ja\'far b. al-Qasim (413/1022), Abu Hashim '
         'al-Hasan (426/1035), Abu\'l-Fath al-Daylami (437/1045), Hamza b. Abi Hashim (d. 458/1066), al-Fadil b. Ja\'far (458/1067), Muhammad b. Ja\'far '
         '(d. 478/1085), Yahya b. Muhammad Abu Talib (511/1117), Ali b. Zayd (531/1137), Ahmad b. Sulayman al-Mutawakkil (532/1138), Abdallah b. Hamza '
         '(583/1187), the rivals of 614/1217, Ahmad b. al-Husayn (646-56/1248-58); no clear sequence until the Qasimids; the Ottomans entered San\'a '
         'in 954/1547 and made Yemen a province.'),
        (NNAJ, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Najahids" (read through a summary of a copy)', EREN + '45.php', DATE,
         'Read through a summary of the page: 412-553/1022-1158 at Zabid; Najah 412/1022; Sulayhid occupation c. 452/c. 1060; Sa\'id al-Ahwal 473/1081; '
         'Sulayhid revanche 475/1083; Sa\'id again 479/1086; Jayyash 482/1089; Fatik I c. 500/c. 1107; al-Mansur 503/1109 (a Sulayhid vassal); Fatik II '
         '518/1124; Fatik III 531/1137; the Mahdids entered Zabid in 554/1159.'),
        (NSUL, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Sulayhids" (read through a summary of a copy)', EREN + '46.php', DATE,
         'Read through a summary of the page: 439-532/1047-1138, San\'a and later Dhu Jibla; Ali al-Sulayhi 439/1047; al-Mukarram 459/1067 or 473/1080; '
         'Arwa to 532/1138; nominal vassals of the Fatimids; the Zuray\'ids inherited power after Arwa\'s death.'),
        (NZUR, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Zuray\'ids" (read through a summary of a copy)', EREN + '47.php', DATE,
         'Read through a summary of the page: 473-571/1080-1175 at Aden; al-Abbas and al-Mas\'ud joint vassals of the Sulayhids; al-Mas\'ud and Zuray\' '
         '477/1084; rivalry of the two branches 504-32/1110-38; Saba\' b. Abi\'l-Su\'ud sole ruler c. 532/1138 (d. 533/1139); Ali b. Saba\' 533/1139; '
         'Muhammad b. Saba\' 534/1140; Imran c. 548/1153 (d. 561/1166); Abyssinian viziers for Imran\'s sons; Ayyubid conquest of Aden 571/1175.'),
        (NHAM, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Hamdanids of Yemen" (read through a summary of a copy)', EREN + '48.php', DATE,
         'Read through a summary of the page: 492-570/1099-1174 at San\'a; three lines: Hatim b. al-Ghashim 492/1099, Abdallah 502/1109, Ma\'n 504-10/1111-16; '
         'Hisham b. al-Qubayb 510/1116, al-Humas 518/1124, Hatim b. al-Humas 527-33/1132-9; Hatim b. Ahmad 533/1139, Ali b. Hatim 556-70/1161-74; '
         'the Ayyubids entered San\'a in 570/1174.'),
        (NMAH, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Mahdids" (read through a summary of a copy)', EREN + '49.php', DATE,
         'Read through a summary of the page: 554-69/1159-74 at Zabid; Ali b. Mahdi (da\'wa from 531/1137, Zabid 554/1159); Mahdi b. Ali 554/1159; '
         'Abd al-Nabi 559-69/1163-74, executed 571/1176; Ayyubid capture of Zabid 569/1174.'),
        (NRASU, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Rasulids" (read through a summary of a copy)', EREN + '50.php', DATE,
         'Read through a summary of the page: 626-858/1229-1454; Umar I left as deputy when the last Ayyubid left in 626/1229; thirteen sultans to '
         'al-Muzaffar Yusuf II (845-58/1442-54) with rival claimants after 846/1442; the amir of Aden surrendered the city to the Tahirids (858/1454).'),
        (NTAH, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Tahirids" (read through a summary of a copy)', EREN + '51.php', DATE,
         'Read through a summary of the page: 858-923/1454-1517 at al-Miqrana and Juban; Amir I and Ali jointly, Ali sole ruler 864/1460, Abd al-Wahhab '
         '883/1478, Amir II 894-923/1489-1517; Mamluk conquest 923/1517; five princes in highland fortresses 924-45/1518-38, the last, Amir b. Da\'ud, '
         'executed by Süleyman Pasha in 945/1538.'),
        (NCAR, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Carmathians" (read through a summary of a copy)', EREN + '41.php', DATE,
         'Read through a summary of the page: the Carmathian state of al-Ahsa ended in 470/1078 with the conquest by the Uyunid family with a '
         'Seljuk-Abbasid army.'),
        (KURN, 'Y. Kurnaz, "İbn Hacer el-Askalânî\'nin Cervânîler Emîrliği hakkındaki rivayetine ve bu rivayet eksenli anlatıma tenkitler", '
               'research article (2024) (read through a summary of the PDF)', 'https://dergipark.org.tr/en/download/article-file/3707476', DATE,
         'Read through a summary: rejects Ibn Hajar\'s date (705/1305) for the Jarwanid seizure of Qatif; the emirate arose in the last quarter of the '
         '8th/14th century, the Jarwanids overthrowing the Usfurids c. 775-790/1375-1388; rulers Jarwan, Nasir b. Jarwan, Ibrahim b. Nasir; Evāl and '
         'Qatif under Hormuz governors; the Jabrid Sayf b. Zamil killed Ibrahim b. Nasir (dated by the author c. 840/1437).'),
        (IKISH, 'Encyclopaedia Iranica, "Kish" and "Kish Island" (read through search extracts)', 'https://www.iranicaonline.org/?p=45187', DATE,
         'Read through search extracts: Kish rose around the middle of the 11th century under a line of rulers (amirs, maleks or khans); the king of '
         'Kish attacked Aden in 1135 (Goitein); a malek named Jamshid built a palace; in 1229 Kish was conquered by the ruler of Hormuz.'),
        (BHASH, 'Encyclopaedia Britannica, "Hashimite" (read through search extracts)', 'https://www.britannica.com/topic/Hashimite', DATE,
         'Read through search extracts: the Hasanid sharifs established themselves as hereditary emirs of Mecca, the role continuing under Ottoman rule; '
         'Husayn ibn Ali was emir of Mecca and king of Hejaz from 1916 to 1924.')]:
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
        ('place.jibla', 'Dhu Jibla', '吉卜拉', 'Jibla', '吉卜拉', 'YEM', '13.91666667', '44.15', 'Q1010816',
         'Capital of the Sulayhid queen Arwa (from c. 1087)', '苏莱希女王阿尔瓦之都（约1087年起）'),
        ('place.saada', "Sa'da", '萨达', "Sa'dah", '萨达', 'YEM', '16.94', '43.75916667', 'Q991395',
         'Seat of the Zaydi imams from al-Hadi ila\'l-Haqq (897)', '自哈迪（897年）起栽德派伊玛目之驻地'),
        ('place.taiz', 'Taizz', '塔伊兹', 'Taiz', '塔伊兹', 'YEM', '13.57888889', '44.02194444', 'Q466216',
         'Seat of the Rasulid sultans with Zabid', '拉苏勒诸苏丹与宰比德并为驻地'),
        ('place.al_ahsa', 'al-Ahsa (Hajar)', '哈萨（哈杰尔）', 'Al-Ahsa Oasis', '哈萨绿洲', 'SAU', '25.42944444', '49.62194444', 'Q311341',
         'Oasis capital of the Qarmatians and of the Uyunid, Usfurid and Jabrid emirs', '卡尔马特派及乌尤尼、乌斯富尔、贾布尔诸埃米尔之绿洲都城'),
        ('place.juban', 'Juban', '朱班', 'Juban District', '朱班县', 'YEM', '13.96666667', '44.91666667', 'Q4117516',
         'Home and summer seat of the Tahirid sultans, with al-Miqrana', '塔希尔诸苏丹之故里与夏季驻地，与米格拉纳并称'),
        ('place.jizan', 'Jazan (al-Mikhlaf al-Sulaymani)', '吉赞（苏莱曼区）', 'Jizan', '吉赞', 'SAU', '16.88916667', '42.56111111', 'Q27660',
         'Centre of the Sulaymanid sharifs in the northern Tihama', '帖哈麦北部苏莱曼谢里夫之中心'),
        ('place.thula', 'Thula', '图拉', 'Thula', '图拉', 'YEM', '15.57361111', '43.90138889', 'Q880159',
         'Mountain stronghold of several Zaydi imams (al-Mahdi Ahmad 1248, al-Mutahhar after 1547)', '多位栽德派伊玛目之山堡（马赫迪·艾哈迈德1248年，1547年后之穆塔哈尔）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
d.add_term('titles', id='title.sharif', en='Sharif', zh='谢里夫', gender='m', source=W,
           note_en='Sharif and emir of Mecca or Medina, a descendant of the Prophet chosen from the house (Grand Sharif in Western usage)',
           note_zh='麦加或麦地那之谢里夫兼埃米尔，出自本家之先知后裔（西方称大谢里夫）')
d.add_term('religions', id='rel.twelver_islam', en='Twelver Shia Islam', zh='伊斯兰教（十二伊玛目派）', parent='rel.shia_islam', level='branch', source=W,
           note_en='The Twelver (Imami) school of Shia Islam', note_zh='什叶派之十二伊玛目派（伊玛目派）')
d.add_term('ethnic_groups', id='eth.habesha', en='Habesha (Abyssinian)', zh='哈贝沙（阿比西尼亚人）', parent='eth.semitic_peoples', level='people', source=W,
           note_en='Abyssinians of the Ethiopian highlands; in Yemen the military slaves and freedmen (Najahids, viziers)', note_zh='埃塞俄比亚高原之阿比西尼亚人；在也门指军奴与释奴（纳贾赫朝、诸维齐尔）')

def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 1. fields, spans and re-phasing of the existing polities
# Najahids (P00460): three spans kept (the Sulayhid occupations 1060–1081 and 1083–1086, each under 25 years)
NA1 = ('The Najahids, a dynasty of Abyssinian (Habashi) freedmen of the Ziyadids ruling the Tihama of Yemen from Zabid. Starts in 1022, when '
       'the vizier Najah killed his rival Nafis after the murder of the last Ziyadid child-king and made himself ruler of Zabid, recognised by the '
       'Abbasid caliph al-Qadir and striking coins in his own name (Bosworth: 412/1022). The first span ends in 1060, when Najah died (poisoned, by '
       'Umara\'s account at the Sulayhid Ali\'s instigation) and the Sulayhids took Zabid; his sons fled to the Dahlak islands. ' + T_A[0] + '1022 '
       '(the Najahid coins; Umara al-Yamani, Tarikh al-Yaman).')
NA1z = ('纳贾赫朝，齐亚德朝之阿比西尼亚（哈巴什）释奴所建之王朝，以宰比德为都统治也门帖哈麦。1022年维齐尔纳贾赫于齐亚德末代幼主遇弑后杀其对手纳菲斯，自立为宰比德之主，'
        '得阿拔斯哈里发卡迪尔承认，以己名铸币，以此为始（博斯沃思：伊历412年／1022年）。第一段于1060年终：时纳贾赫卒（据欧马拉之说系苏莱希之阿里指使毒杀），苏莱希朝取宰比德；'
        '其诸子逃往达赫拉克群岛。' + T_A[1] + '1022年（纳贾赫朝钱币；欧马拉·也门尼《也门史》）。')
SPN(NAJ, 1, 'enwiki;' + NNAJ, NA1, NA1z, start=1022, end=1060, start_precision='exact', end_precision='circa')
SPN(NAJ, 2, 'enwiki;' + NNAJ, 'After a gap (1060–1081: the Sulayhid occupation of Zabid), Sa\'id al-Ahwal, son of Najah, retook Zabid (Bosworth: 473/1081) '
    'until the Sulayhid revanche of 1083.', '经中断（1060—1081年：苏莱希朝占领宰比德）后，纳贾赫之子赛义德·阿赫瓦勒复取宰比德（博斯沃思：伊历473年／1081年），至1083年苏莱希朝反攻止。',
    tag=False, start=1081, end=1083)
SPN(NAJ, 3, 'enwiki;' + NNAJ, 'After a gap (1083–1086: the Sulayhid reconquest), Sa\'id returned (Bosworth: 479/1086) and his brother Jayyash, back from '
    'India with Oghuz troops, ruled from 1089; al-Mansur (1109–1124) ruled as a Sulayhid vassal; from 1124 the viziers (Surur al-Fatiki, 1135–1156) '
    'held power for the last Fatiks. Ends in 1158, when Fatik III, deposed in return for the Zaydi imam al-Mutawakkil Ahmad\'s help against the '
    'Mahdids, was killed; the Mahdids entered Zabid in 1159 (Bosworth).',
    '经中断（1083—1086年：苏莱希朝复取）后，赛义德复归（博斯沃思：伊历479年／1086年），其弟贾亚什率乌古斯军自印度归来，1089年起统治；曼苏尔（1109—1124年）为苏莱希朝附庸；'
    '1124年起诸维齐尔（苏鲁尔·法提基，1135—1156年）为末代诸法提克掌权。1158年法提克三世为换取栽德派伊玛目穆塔瓦基勒·艾哈迈德助抗马赫迪朝而被废并遇害而终；马赫迪朝于1159年入宰比德（博斯沃思）。',
    tag=False, start=1086, end=1158)
d.set_polity(NAJ, enwiki='Najahid dynasty', wikidata='Q1411866', present_day_codes='YEM', founder_en='Najah', founder_zh='纳贾赫', source=W)
rp(NAJ, [P(1022, 1060, 'Najah', '纳贾赫',
           'From Najah\'s seizure of Zabid (1022): Abbasid recognition, the Tihama and the coins, the rise of the Sulayhids, until his death (1060).',
           '自纳贾赫夺取宰比德（1022年）起：阿拔斯之承认，帖哈麦与钱币，苏莱希朝之兴，至其卒（1060年）止。'),
         P(1081, 1083, 'Sa\'id al-Ahwal\'s return', '赛义德·阿赫瓦勒之复归',
           'From Sa\'id\'s return to Zabid (1081): the ambush of the Sulayhids, Asma\'s captivity, until the Sulayhid revanche (1083).',
           '自赛义德复归宰比德（1081年）起：伏击苏莱希朝，阿斯玛被俘，至苏莱希朝反攻（1083年）止。'),
         P(1086, 1124, 'Jayyash and his sons', '贾亚什及其诸子',
           'From Sa\'id\'s second return (1086): Jayyash\'s reign with Oghuz troops, the succession disputes of Fatik I\'s sons, al-Mansur as a Sulayhid vassal, until his murder (1124).',
           '自赛义德再度复归（1086年）起：贾亚什率乌古斯军统治，法提克一世诸子之争，曼苏尔为苏莱希朝附庸，至其遇害（1124年）止。'),
         P(1124, 1158, 'The viziers\' regime', '维齐尔掌政',
           'From Fatik II\'s accession (1124): the viziers and the queen Alam, Surur al-Fatiki, the Mahdid wars, until Fatik III was killed (1158).',
           '自法提克二世即位（1124年）起：诸维齐尔与王后阿拉姆，苏鲁尔·法提基，马赫迪战事，至法提克三世遇害（1158年）止。')], src='enwiki;' + NNAJ)

# Sulayhids (P00476)
SU_EN = ('The Sulayhids, an Ismaili dynasty of the Hamdan tribe acting for the Fatimid imam, who ruled most of Yemen from San\'a and later Dhu Jibla. '
         'Starts in 1047, when the da\'i Ali b. Muhammad al-Sulayhi rose in arms on the mountain of Masar in Haraz (Bosworth: 439/1047); he took '
         'Zabid (1060), San\'a (1063) and Aden\'s tribute and for a time appointed the emirs of Mecca. After his murder by the Najahids (1067, or 1081) '
         'his son al-Mukarram Ahmad recovered much of the land; from 1086 queen Arwa ruled from Dhu Jibla, recognised by the Fatimids as their '
         'hujja in Yemen, with the da\'i Saba\' b. Ahmad and later commanders. Ends in 1138 with Arwa\'s death, the line extinct; the Zurayids '
         'and the Hamdanids took its lands. ' + T_A[0] + '1047 (Umara; the Fatimid sijillat to the Sulayhids).')
SU_ZH = ('苏莱希朝，出自哈姆丹部之伊斯玛仪派王朝，代法蒂玛伊玛目统治也门大部，都萨那，后都吉卜拉。1047年宣教师阿里·本·穆罕默德·苏莱希于哈拉兹之马萨尔山起兵，以此为始'
         '（博斯沃思：伊历439年／1047年）；其取宰比德（1060年）、萨那（1063年），受亚丁之贡，一度任命麦加埃米尔。其为纳贾赫家所杀后（1067年，或1081年），子穆卡拉姆·艾哈迈德收复大部领土；'
         '1086年起女王阿尔瓦自吉卜拉统治，法蒂玛王朝承认其为也门之“证”，有宣教师萨巴·本·艾哈迈德及其后诸将辅之。1138年阿尔瓦卒、家系断绝而终；祖赖伊朝与哈姆丹朝分其地。'
         + T_A[1] + '1047年（欧马拉；法蒂玛王朝致苏莱希朝之诏书）。')
d.set_polity(SUL, enwiki='Sulayhid dynasty', wikidata='Q2364248', present_day_codes='YEM;SAU', founder_en='Ali al-Sulayhi', founder_zh='阿里·苏莱希', source=W)
SPN(SUL, 1, 'enwiki;' + NSUL, SU_EN, SU_ZH, start=1047, end=1138, start_precision='exact', end_precision='exact', certainty='certain')
rp(SUL, [P(1047, 1067, 'Ali al-Sulayhi', '阿里·苏莱希',
           'From the rising in Haraz (1047): the conquest of the highlands, Zabid (1060), San\'a (1063), the Hejaz and Aden\'s tribute, until Ali\'s murder (1067).',
           '自哈拉兹起兵（1047年）起：征服高地，宰比德（1060年），萨那（1063年），汉志与亚丁之贡，至阿里遇害（1067年）止。'),
         P(1067, 1086, 'Al-Mukarram Ahmad', '穆卡拉姆·艾哈迈德',
           'From al-Mukarram\'s succession (1067): the rescue of Asma, the war with the Najahids, the Zurayids installed at Aden (1083), until he handed power to Arwa (1086).',
           '自穆卡拉姆继位（1067年）起：营救阿斯玛，与纳贾赫家之战，于亚丁立祖赖伊家（1083年），至其将权力交予阿尔瓦（1086年）止。'),
         P(1086, 1138, 'Queen Arwa at Dhu Jibla', '吉卜拉之女王阿尔瓦',
           'From Arwa\'s rule (1086): Dhu Jibla as capital, Saba\' b. Ahmad and al-Mufaddal, the loss of San\'a (1099), the Tayyibi schism (1130s), until her death (1138).',
           '自阿尔瓦统治（1086年）起：以吉卜拉为都，萨巴·本·艾哈迈德与穆法达勒，失萨那（1099年），塔伊布派分裂（1130年代），至其卒（1138年）止。')], src='enwiki;' + NSUL)

# Zurayids (P00495)
ZU_EN = ('The Zurayids (Banu\'l-Karam), a Hamdani Ismaili family ruling Aden and later the southern highlands. Starts in 1083, when the Sulayhid '
         'al-Mukarram, having expelled the Banu Ma\'n, installed the brothers al-Abbas and al-Mas\'ud b. al-Karam as joint rulers of Aden paying '
         'tribute (enwiki; Bosworth 1080); the house kept the city by its own succession (a patron-founded state counts from its foundation, S128). '
         'From about 1110 the two branches stopped the tribute and fought each other until Saba\' b. Abi\'l-Su\'ud took sole rule (1138); his son '
         'Muhammad bought the Sulayhid fortresses (Dhu Jibla, al-Ta\'kar) and the Fatimids made him their da\'i. After Imran\'s death (1166) the '
         'viziers Jawhar and Yasir b. Bilal governed for his sons. Ends in 1174, when the Ayyubid Turan-Shah took Aden (22 June 1174; Bosworth 1175). '
         + T_A[0] + '1083 (Umara, who knew the last princes; the Zurayid coins of Aden).')
ZU_ZH = ('祖赖伊朝（卡拉姆家），哈姆丹系伊斯玛仪派家族，统治亚丁，后及南部高地。1083年苏莱希之穆卡拉姆逐马恩家后，立卡拉姆之子阿巴斯与马苏德兄弟共治亚丁并纳贡，以此为始'
         '（英文维基；博斯沃思作1080年）；此家以自身继承据有该城（保护者所立之国自其建立起算，S128）。约1110年起两支停贡并相攻，至萨巴·本·阿比·苏乌德独掌（1138年）；'
         '其子穆罕默德购得苏莱希诸堡（吉卜拉、塔卡尔），法蒂玛王朝以之为宣教师。伊姆兰卒（1166年）后维齐尔焦海尔与亚西尔·本·比拉勒为其诸子执政。'
         '1174年阿尤布朝之图兰沙取亚丁而终（1174年6月22日；博斯沃思作1175年）。' + T_A[1] + '1083年（欧马拉，与末代诸王相识；亚丁之祖赖伊钱币）。')
d.set_polity(ZUR, enwiki='Zurayid dynasty', wikidata='Q230385', present_day_codes='YEM', founder_en='Al-Abbas and al-Mas\'ud ibn al-Karam', founder_zh='阿巴斯与马苏德（卡拉姆之子）', source=W)
SPN(ZUR, 1, 'enwiki;' + NZUR, ZU_EN, ZU_ZH, start=1083, end=1174, start_precision='exact', end_precision='exact')
rp(ZUR, [P(1083, 1110, 'The joint rulers of Aden', '亚丁之共治者',
           'From the installation of the brothers (1083): the tribute to the Sulayhids, Zuray\' and al-Mas\'ud, until both fell at the siege of Zabid (1110).',
           '自兄弟受立（1083年）起：向苏莱希朝纳贡，祖赖伊与马苏德，至二人皆殁于宰比德之围（1110年）止。'),
         P(1110, 1153, 'The rival branches and Saba\'', '对立两支与萨巴',
           'From the end of the tribute (1110): the war of the two branches, Saba\'s victory (1138), Muhammad b. Saba\' and the Sulayhid fortresses, until his death (1153).',
           '自停贡（1110年）起：两支之战，萨巴之胜（1138年），穆罕默德·本·萨巴与苏莱希诸堡，至其卒（1153年）止。'),
         P(1153, 1174, 'Imran and the viziers', '伊姆兰与诸维齐尔',
           'From Imran\'s accession (1153): the Mahdid siege of Aden (1164), the viziers for Imran\'s sons, the alliance with the Hamdanids, until the Ayyubids took Aden (1174).',
           '自伊姆兰即位（1153年）起：马赫迪朝围亚丁（1164年），诸维齐尔为伊姆兰诸子执政，与哈姆丹朝结盟，至阿尤布朝取亚丁（1174年）止。')], src='enwiki;' + NZUR)

# Rasulids (P00577)
RA_EN = ('The Rasulid sultanate of Yemen, a house of Oghuz origin claiming Ghassanid descent, ruling the Tihama and the southern highlands from '
         'Zabid and Taizz. Starts in 1229, when the last Ayyubid of Yemen, al-Mas\'ud, left for Syria and entrusted the country to his officer Umar '
         'b. Ali b. Rasul (Bosworth: 626/1229); no Ayyubid returned, and Umar ruled on his own, taking the title of sultan with the caliph\'s diploma '
         '(1235). The house held Mecca at times, Dhofar through a branch, and Aden\'s Red Sea trade; its sultans were patrons of learning (the '
         'Rasulid Hexaglot). Ends in 1454, when after the slave-soldier revolts and rival claimants the Tahirids took Aden and the last sultan, '
         'al-Mas\'ud Abu\'l-Qasim, withdrew to Mecca. ' + T_A[0] + '1229 (al-Khazraji, al-Uqud al-lu\'lu\'iyya; Rasulid coins).')
RA_ZH = ('也门拉苏勒苏丹国，乌古斯出身而自称加萨尼后裔之家族，自宰比德与塔伊兹统治帖哈麦与南部高地。1229年也门末代阿尤布君主马苏德赴叙利亚，将国事托付其将领欧麦尔·本·阿里·本·拉苏勒，以此为始'
         '（博斯沃思：伊历626年／1229年）；阿尤布家无人归来，欧麦尔自主统治，并持哈里发诏书称苏丹（1235年）。此家时据麦加，以支系据佐法尔，掌亚丁之红海贸易；诸苏丹奖掖学术（《拉苏勒六语词典》）。'
         '经军奴叛乱与对立继承者之争，1454年塔希尔家取亚丁、末代苏丹马苏德·阿布·卡西姆退往麦加而终。' + T_A[1] + '1229年（哈兹拉吉《珍珠项链》；拉苏勒钱币）。')
d.set_polity(RAS, enwiki='Rasulid dynasty', wikidata='Q2132267', present_day_codes='YEM;OMN;SAU', founder_en='Umar ibn Ali ibn Rasul', founder_zh='欧麦尔·本·阿里·本·拉苏勒', source=W)
SPN(RAS, 1, 'enwiki;' + NRASU, RA_EN, RA_ZH, start=1229, end=1454, start_precision='exact', end_precision='exact', certainty='certain')
rp(RAS, [P(1229, 1295, 'Umar I and al-Muzaffar Yusuf', '欧麦尔一世与穆扎法尔·优素福',
           'From Umar\'s rule as the Ayyubids\' deputy (1229): the sultanate (1235), Mecca, al-Muzaffar\'s long reign and Dhofar (1278), until his death (1295).',
           '自欧麦尔为阿尤布家代理统治（1229年）起：称苏丹（1235年），麦加，穆扎法尔之长治与佐法尔（1278年），至其卒（1295年）止。'),
         P(1295, 1363, 'Al-Mu\'ayyad Dawud and al-Mujahid Ali', '穆艾亚德·达乌德与穆贾希德·阿里',
           'From al-Ashraf Umar II (1295): al-Mu\'ayyad\'s reign, the Zaydi gains (San\'a 1324), al-Mujahid\'s captivity in Egypt (1351), until his death (1363).',
           '自阿什拉夫·欧麦尔二世（1295年）起：穆艾亚德之治，栽德派之进展（萨那1324年），穆贾希德被囚埃及（1351年），至其卒（1363年）止。'),
         P(1363, 1424, 'Al-Afdal, al-Ashraf Isma\'il and al-Nasir Ahmad', '阿夫达勒、阿什拉夫·伊斯玛仪与纳西尔·艾哈迈德',
           'From al-Afdal\'s accession (1363): al-Ashraf Isma\'il I, the Ming embassies under al-Nasir Ahmad, until his death (1424).',
           '自阿夫达勒即位（1363年）起：阿什拉夫·伊斯玛仪一世，纳西尔·艾哈迈德时之明朝使节，至其卒（1424年）止。'),
         P(1424, 1454, 'The last sultans', '末代诸苏丹',
           'From al-Mansur Abdallah (1424): short reigns, the plague, the slave-soldier revolts and rival claimants, until the Tahirids took Aden (1454).',
           '自曼苏尔·阿卜杜拉（1424年）起：短暂之统治，瘟疫，军奴叛乱与对立继承者，至塔希尔家取亚丁（1454年）止。')], src='enwiki;' + NRASU)

# Tahirids (P00727; D5 a)
TA_EN = ('The Tahirid sultanate of Yemen, a local Sunni family from Juban and al-Miqrana that succeeded the Rasulids in the Tihama and the south. '
         'Starts in 1454, when the brothers Amir and Ali b. Tahir took Aden and the last Rasulid withdrew to Mecca (Bosworth: 858/1454). The sultans '
         'ruled from al-Miqrana, Juban and Zabid, took San\'a from the Zaydis (1461, 1504) and fought off the Portuguese at Aden (1513). In 1517 the '
         'Mamluk fleet of Husayn al-Kurdi, with the Zaydi imam and the Sulaymani sharif, defeated and beheaded Amir II and occupied the Tihama and the '
         'highlands; Aden held out under the Tahirid governor Murjan, and five princes ruled Aden, Lahij and highland fortresses against the Mamluks '
         'of Zabid and the Zaydi imam. Ends in 1538, when the Ottoman admiral Süleyman Pasha seized Aden and hanged the last prince, Amir b. Da\'ud '
         '(3 August 1538; Bosworth: 945/1538) (S203 D5 a). ' + T_A[0] + '1454 (Ibn al-Dayba\'; the Tahirid inscriptions of Rada\' and Juban).')
TA_ZH = ('也门塔希尔苏丹国，出自朱班与米格拉纳之当地逊尼派家族，于帖哈麦与南方继拉苏勒朝。1454年阿米尔与阿里（塔希尔之子）兄弟取亚丁、末代拉苏勒君主退往麦加，以此为始'
         '（博斯沃思：伊历858年／1454年）。诸苏丹自米格拉纳、朱班与宰比德统治，自栽德派手中取萨那（1461年、1504年），于亚丁击退葡萄牙人（1513年）。1517年侯赛因·库尔迪之马穆鲁克舰队'
         '联合栽德派伊玛目与苏莱曼谢里夫，败阿米尔二世并斩之，占领帖哈麦与高地；亚丁在塔希尔总督穆尔詹之下坚守，五位王子统治亚丁、拉赫季与高地诸堡，抗宰比德之马穆鲁克与栽德派伊玛目。'
         '1538年奥斯曼海军将领苏莱曼帕夏夺亚丁、绞杀末代王子阿米尔·本·达乌德而终（1538年8月3日；博斯沃思：伊历945年／1538年）（S203 D5 a）。'
         + T_A[1] + '1454年（伊本·代巴；拉达与朱班之塔希尔铭文）。')
d.set_polity(TAH, enwiki='Tahirid Sultanate', wikidata='Q2342941', present_day_codes='YEM', founder_en='Amir and Ali ibn Tahir', founder_zh='阿米尔与阿里（塔希尔之子）', source=W)
SPN(TAH, 1, 'enwiki;' + NTAH, TA_EN, TA_ZH, start=1454, end=1538, start_precision='exact', end_precision='exact')
rp(TAH, [P(1454, 1489, 'The first sultans', '前期诸苏丹',
           'From the capture of Aden (1454): Amir I and Ali, the wars with the Zaydis (San\'a 1461), Abd al-Wahhab, until his death (1489).',
           '自取亚丁（1454年）起：阿米尔一世与阿里，与栽德派之战（萨那1461年），阿卜杜勒-瓦哈布，至其卒（1489年）止。'),
         P(1489, 1517, 'Amir II', '阿米尔二世',
           'From Amir II\'s accession (1489): San\'a (1504), the Portuguese at Aden (1513), the refusal to supply the Mamluk fleet, until his death in battle (1517).',
           '自阿米尔二世即位（1489年）起：萨那（1504年），葡萄牙人攻亚丁（1513年），拒供马穆鲁克舰队，至其战殁（1517年）止。'),
         P(1517, 1538, 'Aden and the fortresses', '亚丁与诸堡',
           'From the Mamluk conquest (1517): the princes at Aden, Lahij and the highland fortresses, the Zaydi advance (Taizz 1534), until Süleyman Pasha took Aden (1538).',
           '自马穆鲁克征服（1517年）起：亚丁、拉赫季与高地诸堡之王子，栽德派之推进（塔伊兹1534年），至苏莱曼帕夏取亚丁（1538年）止。')], src='enwiki;' + NTAH)

# Nabhanis of Oman (P00534; D6 a)
NB_EN = ('The Nabhanis (Banu Nabhan), an Azdi (Atik) house that ruled interior Oman as hereditary kings (muluk), reducing the Ibadi imamate to a '
         'symbolic office, with their seats at Bahla, Nizwa and Maqniyat. Starts in 1154, when Muhammad al-Fallah had taken control (enwiki; the '
         'Omani sources date the dynasty\'s rise to the mid-6th/12th century, al-Qasimi 1154–1622). Little is dated before the 13th century (Kashf '
         'al-ghumma: Umar b. Nabhan against Ibn al-Daya\'s invasion, 674/1276); the coast passed to Hormuz. From 1406 elected Ibadi imams held Nizwa '
         'and the interior at times (recorded for B25, S203 D6 a), the kings keeping Bahla, Maqniyat and Jebel Akhdar with their own wars against the '
         'imams, the Jabrids and the Banu Hina\'a. Ends in 1624, when the ulama elected Nasir b. Murshid al-Ya\'rubi, who took Bahla and the Nabhani '
         'forts (Nabhan b. Fallah had been driven from Maqniyat in 1617). The dates are poorly documented and the chronologies differ (Al-Salimi 2002; '
         '*disputed*). ' + T_A[0] + 'the 13th century (Kashf al-ghumma).')
NB_ZH = ('纳卜汉朝（纳卜汉家），阿兹德（阿蒂克）系家族，以世袭国王（穆鲁克）之号统治阿曼内地，使伊巴德派伊玛目沦为虚位，驻拜赫拉、奈兹瓦与马格尼亚特。以1154年为始：时穆罕默德·法拉赫已掌控全局'
         '（英文维基；阿曼史料定此朝兴起于伊历6世纪中叶，卡西米作1154—1622年）。13世纪前少有纪年（《忧解集》：欧麦尔·本·纳卜汉抗伊本·达亚之入侵，伊历674年／1276年）；沿海归霍尔木兹。'
         '1406年起民选伊巴德派伊玛目时据奈兹瓦与内地（另作记录待B25，S203 D6 a），诸王保拜赫拉、马格尼亚特与绿山，与伊玛目、贾布尔家及希纳家征战。'
         '1624年众学者推举纳赛尔·本·穆尔希德·亚鲁比，其取拜赫拉与纳卜汉诸堡而终（纳卜汉·本·法拉赫已于1617年被逐出马格尼亚特）。年代记载稀少，诸年表相异（萨利米2002年；存疑）。'
         + T_A[1] + '13世纪（《忧解集》）。')
d.set_polity(NAB, enwiki='Nabhani dynasty', wikidata='Q11938308', present_day_codes='OMN', founder_en='Muhammad al-Fallah', founder_zh='穆罕默德·法拉赫', source=W)
SPN(NAB, 1, 'enwiki;' + AR, NB_EN, NB_ZH, start=1154, end=1624, start_precision='circa', end_precision='exact', certainty='disputed')
rp(NAB, [P(1154, 1406, 'The kings of interior Oman', '阿曼内地之诸王',
           'From the kings\' rise (c. 1154): Bahla and Nizwa, the invasions from Fars and Hormuz (1276), the coast under Hormuz, until the imamate\'s revival (1406).',
           '自诸王兴起（约1154年）起：拜赫拉与奈兹瓦，法尔斯与霍尔木兹之入侵（1276年），沿海归霍尔木兹，至伊玛目复兴（1406年）止。'),
         P(1406, 1507, 'Kings and imams', '诸王与伊玛目',
           'From the imamate\'s revival (1406): the kings at Bahla and Maqniyat beside the imams of Nizwa, the Jabrid interventions (1487), until the Portuguese took Muscat (1507).',
           '自伊玛目复兴（1406年）起：拜赫拉与马格尼亚特之诸王与奈兹瓦之伊玛目并立，贾布尔家之干预（1487年），至葡萄牙人取马斯喀特（1507年）止。'),
         P(1507, 1624, 'The last Nabhani kings', '末代纳卜汉诸王',
           'From the Portuguese conquest of the coast (1507): Sultan b. al-Muhsin, Sulayman b. Muzaffar, the family wars over Bahla and Maqniyat, until the Ya\'rubi imam took their forts (1624).',
           '自葡萄牙征服沿海（1507年）起：苏丹·本·穆赫辛，苏莱曼·本·穆扎法尔，家族争夺拜赫拉与马格尼亚特之战，至亚鲁比伊玛目取其诸堡（1624年）止。')], src='enwiki;' + AR)

# Uyunids (P00491; D4 a)
UY_EN = ('The Uyunid emirate of eastern Arabia (al-Ahsa, Qatif and Awal), an Arab house of the Abd al-Qays from al-Uyun. Starts in 1076, when Abdullah '
         'b. Ali al-Uyuni, with a Seljuk army under Artuk, beat the Qarmatians and the Banu Amir at al-Rahlin and entered al-Ahsa (Bosworth: the end '
         'of the Carmathian state 470/1078); he took Qatif and Awal from the Banu Ayyash (1077) and ruled under Abbasid and Seljuk recognition. After '
         'Muhammad b. al-Fadl\'s death (1143) the house split into rival lines at al-Ahsa and Qatif, reunited by Shukr b. Mansur (1184–1202) and '
         'Muhammad b. Ahmad, whom the caliph al-Nasir charged with the pilgrim road; after 1208 it split again, the Usfurids took al-Ahsa (c. 1223) '
         'and Qatif (c. 1232), and the Salghurid atabeg Abu Bakr took Awal. Ends in 1238 (636 AH), when the last emir of Awal, Muhammad b. Muhammad, '
         'was killed by the Salghurids (arwiki; enwiki infobox 1076–1238) (S203 D4 a). ' + T_A[0] + '1076 (Ibn al-Muqarrab\'s diwan and its commentary; '
         'Uyunid coins).')
UY_ZH = ('东阿拉伯（哈萨、卡提夫与阿瓦勒）之乌尤尼酋长国，出自乌尤恩之阿卜杜·盖斯部阿拉伯家族。1076年阿卜杜拉·本·阿里·乌尤尼得阿尔图克所率塞尔柱军之助，于拉赫林败卡尔马特派与阿米尔部而入哈萨，以此为始'
         '（博斯沃思：卡尔马特国终于伊历470年／1078年）；其自阿亚什家手中取卡提夫与阿瓦勒（1077年），在阿拔斯与塞尔柱承认下统治。穆罕默德·本·法德勒卒（1143年）后此家分裂为哈萨与卡提夫两支相争，'
         '由舒克尔·本·曼苏尔（1184—1202年）与穆罕默德·本·艾哈迈德重归统一，哈里发纳西尔委后者守护朝觐之路；1208年后再度分裂，乌斯富尔家取哈萨（约1223年）与卡提夫（约1232年），萨鲁尔阿塔贝格阿布·伯克尔取阿瓦勒。'
         '1238年（伊历636年）阿瓦勒末代埃米尔穆罕默德·本·穆罕默德为萨鲁尔家所杀而终（阿拉伯文维基；英文维基信息框1076—1238年）（S203 D4 a）。'
         + T_A[1] + '1076年（伊本·穆格拉卜之诗集及其注；乌尤尼钱币）。')
d.set_polity(UYU, enwiki='Uyunid Emirate', wikidata='Q12229205', present_day_codes='SAU;BHR;QAT;KWT', founder_en='Abdullah ibn Ali al-Uyuni', founder_zh='阿卜杜拉·本·阿里·乌尤尼', source=W)
SPN(UYU, 1, 'enwiki;' + AR + ';' + NCAR, UY_EN, UY_ZH, start=1076, end=1238, start_precision='exact', end_precision='exact', certainty='disputed')
rp(UYU, [P(1076, 1143, 'Abdullah b. Ali and his successors', '阿卜杜拉·本·阿里及其继者',
           'From the fall of the Qarmatians (1076): Qatif and Awal (1077), the Seljuk threat (1081), al-Fadl and Muhammad b. al-Fadl, until Muhammad\'s death (1143).',
           '自卡尔马特派覆亡（1076年）起：卡提夫与阿瓦勒（1077年），塞尔柱之威胁（1081年），法德勒与穆罕默德·本·法德勒，至穆罕默德卒（1143年）止。'),
         P(1143, 1184, 'The divided emirate', '分裂之酋长国',
           'From Muhammad b. al-Fadl\'s death (1143): the rival emirs of al-Ahsa and Qatif and their wars, until Shukr b. Mansur reunited the house (1184).',
           '自穆罕默德·本·法德勒卒（1143年）起：哈萨与卡提夫对立诸埃米尔及其战事，至舒克尔·本·曼苏尔重新统一（1184年）止。'),
         P(1184, 1208, 'The reunited emirate', '重归统一之酋长国',
           'From Shukr b. Mansur\'s reunion (1184): Muhammad b. Ahmad, the guard of the pilgrim road for the caliph, the expansion to Najd, until his murder (1208).',
           '自舒克尔·本·曼苏尔重新统一（1184年）起：穆罕默德·本·艾哈迈德，为哈里发守护朝觐之路，扩至纳季德，至其遇害（1208年）止。'),
         P(1208, 1238, 'The fall of the Uyunids', '乌尤尼朝之衰亡',
           'From the second division (1208): the Banu Amir and the Usfurids at al-Ahsa (c. 1223) and Qatif, the Salghurid invasion (1235), until Awal fell (1238).',
           '自再度分裂（1208年）起：阿米尔部与乌斯富尔家取哈萨（约1223年）与卡提夫，萨鲁尔入侵（1235年），至阿瓦勒陷落（1238年）止。')], src='enwiki;' + AR)

# Usfurids (P00596; D4 a)
US_EN = ('The Usfurid emirate of eastern Arabia, ruled by the Usfur clan of the Banu Uqayl (Banu Amir), at first allies of the Qarmatians and the Uyunids. '
         'Starts c. 1223 (620 AH), when Usfur b. Rashid took al-Ahsa from the weakened Uyunids, paying Kish the dues the Uyunids had paid; he added '
         'Qatif c. 1232 and the Salghurids handed Awal to the house after the 1230s (arwiki; enwiki 1253 after Ibn Sa\'id\'s date for their rule) '
         '(S203 D4 a). The emirs sent embassies to the Mamluk sultan Baybars and kept the desert and Yamama, while Qatif and Awal passed under the '
         'Tibi governors of Fars and later Hormuz (Kurnaz: Hormuz appointed governors there; Qutb al-Din Tahamtan took Qatif). Ends c. 1392, when the '
         'Jarwanids replaced the Usfurids at al-Ahsa (arwiki 795/1392; Kurnaz: between 775 and 790 AH); Usfurid shaykhs remained at Qatif. The '
         'ruler list is fragmentary (*disputed*). ' + T_A[0] + 'the 13th century (Ibn Sa\'id; Ibn al-Muqarrab\'s commentary).')
US_ZH = ('东阿拉伯之乌斯富尔酋长国，由乌凯勒部（阿米尔部）之乌斯富尔家统治，初为卡尔马特派与乌尤尼家之盟友。约1223年（伊历620年）乌斯富尔·本·拉希德自衰落之乌尤尼家手中取哈萨，'
         '并向基什交纳乌尤尼家昔日所交之款，以此为始；约1232年增卡提夫，1230年代后萨鲁尔家将阿瓦勒交予此家（阿拉伯文维基；英文维基依伊本·赛义德所记其统治之年作1253年）（S203 D4 a）。'
         '诸埃米尔遣使马穆鲁克苏丹拜巴尔斯，据有沙漠与叶麻麦，而卡提夫与阿瓦勒先后归法尔斯之提比家总督与霍尔木兹（库尔纳兹：霍尔木兹于该地任命总督；忽都不丁·塔哈姆坦取卡提夫）。'
         '约1392年贾尔万家于哈萨取代乌斯富尔家而终（阿拉伯文维基作伊历795年／1392年；库尔纳兹：伊历775至790年间）；乌斯富尔诸谢赫仍居卡提夫。统治者名单残缺（存疑）。'
         + T_A[1] + '13世纪（伊本·赛义德；伊本·穆格拉卜诗注）。')
d.set_polity(USF, enwiki='Usfurids', wikidata='Q3818611', present_day_codes='SAU;BHR;QAT', founder_en='Usfur ibn Rashid', founder_zh='乌斯富尔·本·拉希德', source=W)
SPN(USF, 1, 'enwiki;' + AR + ';' + KURN, US_EN, US_ZH, start=1223, end=1392, start_precision='circa', end_precision='circa', certainty='disputed')
rp(USF, [P(1223, 1320, 'Usfur b. Rashid and his house', '乌斯富尔·本·拉希德及其家',
           'From the taking of al-Ahsa (c. 1223): Qatif (c. 1232), Awal from the Salghurids, the embassy to Baybars (1259), until Hormuz took Qatif and Awal (c. 1320).',
           '自取哈萨（约1223年）起：卡提夫（约1232年），自萨鲁尔家得阿瓦勒，遣使拜巴尔斯（1259年），至霍尔木兹取卡提夫与阿瓦勒（约1320年）止。'),
         P(1320, 1392, 'The emirate under Hormuz', '霍尔木兹宗主下之酋长国',
           'From Hormuz\'s conquest of the coast (c. 1320): the sons of Mani\' b. Usfur, Shaykh Majid at Qatif, the raid on Basra (1354), until the Jarwanids took al-Ahsa (c. 1392).',
           '自霍尔木兹征服沿海（约1320年）起：马尼·本·乌斯富尔诸子，卡提夫之谢赫马吉德，袭巴士拉（1354年），至贾尔万家取哈萨（约1392年）止。')], src='enwiki;' + AR)

# Jarwanids (P00626; D4 a)
JR_EN = ('The Jarwanid emirate of eastern Arabia, a house of the Bani Malik (of disputed Uqayli or Abd al-Qays descent), Twelver Shi\'is, ruling al-Ahsa '
         'and Qatif under the suzerainty of Hormuz. Starts c. 1392 (795 AH), when Jarwan b. Nasir took al-Ahsa from the Usfurids (arwiki; Kurnaz dates '
         'the emirate to the last quarter of the 8th/14th century and rejects Ibn Hajar\'s 705/1305; the legacy 1310 rested on that date) (S203 D4 a). '
         'Ends in 1417 (820 AH), when the Jabrid Sayf b. Zamil took al-Ahsa and killed Ibrahim b. Nasir (arwiki; Kurnaz c. 840/1437). The rulers\' '
         'dates are uncertain (*disputed*). ' + T_A[0] + 'the late 14th century (Ibn Hajar, Inba\' al-ghumr; Ibn Battuta on the Shi\'is of al-Ahsa).')
JR_ZH = ('东阿拉伯之贾尔万酋长国，出自马利克部（其属乌凯勒或阿卜杜·盖斯有争议）之十二伊玛目派家族，在霍尔木兹宗主下统治哈萨与卡提夫。约1392年（伊历795年）贾尔万·本·纳赛尔自乌斯富尔家手中取哈萨，以此为始'
         '（阿拉伯文维基；库尔纳兹定此国于伊历8世纪末四分之一并驳伊本·哈杰尔之伊历705年／1305年；旧数据之1310年即本于此）（S203 D4 a）。'
         '1417年（伊历820年）贾布尔家之赛夫·本·扎米勒取哈萨并杀易卜拉欣·本·纳赛尔而终（阿拉伯文维基；库尔纳兹作约伊历840年／1437年）。统治者年代不确（存疑）。'
         + T_A[1] + '14世纪末（伊本·哈杰尔《生平汇览》；伊本·白图泰记哈萨之什叶派）。')
d.set_polity(JAR, enwiki='Jarwanid dynasty', wikidata='Q13639109', present_day_codes='SAU;BHR', founder_en='Jarwan ibn Nasir', founder_zh='贾尔万·本·纳赛尔', source=W)
SPN(JAR, 1, 'enwiki;' + AR + ';' + KURN, JR_EN, JR_ZH, start=1392, end=1417, start_precision='circa', end_precision='exact', certainty='disputed')
rp(JAR, [P(1392, 1417, 'The Jarwanid emirs', '贾尔万诸埃米尔',
           'From the taking of al-Ahsa (c. 1392): Jarwan, Nasir and Ibrahim, Twelver judges and Hormuz\'s governors on the coast, until the Jabrids took al-Ahsa (1417).',
           '自取哈萨（约1392年）起：贾尔万、纳赛尔与易卜拉欣，十二伊玛目派法官与沿海之霍尔木兹总督，至贾布尔家取哈萨（1417年）止。')], src='enwiki;' + AR)

# Jabrids (P00703; D4 a)
JB_EN = ('The Jabrid sultanate of eastern Arabia, a Bedouin house of the Banu Uqayl (Banu Amir), Maliki Sunnis, ruling from al-Ahsa. Starts in 1417 '
         '(820 AH), when Sayf b. Zamil took al-Ahsa from the Jarwanids and his father Zamil b. Husayn made it his seat (arwiki); they took Qatif (1439) '
         'and Awal from Hormuz. Ajwad b. Zamil (1470–1497), "king of al-Ahsa and Qatif and leader of the people of Najd" (al-Sakhawi), made the house '
         'a regional power in Najd, the Gulf and Oman, where it backed the Ibadi imams against the Nabhanis. Muqrin b. Zamil fell fighting the '
         'Portuguese at Bahrain (20 July 1521), and Bahrain and Qatif passed to Hormuz and the Portuguese. Ends in 1526 (932 AH), when Rashid b. '
         'Mughamis of the Muntafiq took al-Ahsa after five short reigns (arwiki; the legacy 1524 was the last ruler\'s accession in another count) '
         '(S203 D4 a). ' + T_A[0] + '1417 (al-Sakhawi, al-Daw\' al-lami\'; Ibn Fahd).')
JB_ZH = ('东阿拉伯之贾布尔苏丹国，出自乌凯勒部（阿米尔部）之贝都因家族，马立克派逊尼派，都哈萨。1417年（伊历820年）赛夫·本·扎米勒自贾尔万家手中取哈萨，其父扎米勒·本·侯赛因以之为驻地，以此为始'
         '（阿拉伯文维基）；其自霍尔木兹手中取卡提夫（1439年）与阿瓦勒。艾杰沃德·本·扎米勒（1470—1497年）“哈萨与卡提夫之王、纳季德人之首领”（萨哈维），使此家成为纳季德、海湾与阿曼之地区强权，'
         '于阿曼助伊巴德派伊玛目抗纳卜汉家。穆格林·本·扎米勒抗葡萄牙人战殁于巴林（1521年7月20日），巴林与卡提夫归霍尔木兹与葡萄牙人。'
         '经五位短暂统治者后，1526年（伊历932年）蒙塔菲克部之拉希德·本·穆加米斯取哈萨而终（阿拉伯文维基；旧数据之1524年为另一计法中末代统治者之即位年）（S203 D4 a）。'
         + T_A[1] + '1417年（萨哈维《光辉之光》；伊本·法赫德）。')
d.set_polity(JAB, enwiki='Jabrids', wikidata='Q4116181', present_day_codes='SAU;BHR;QAT;OMN', founder_en='Zamil ibn Husayn', founder_zh='扎米勒·本·侯赛因', source=W)
SPN(JAB, 1, 'enwiki;' + AR, JB_EN, JB_ZH, start=1417, end=1526, start_precision='exact', end_precision='exact')
rp(JAB, [P(1417, 1470, 'Zamil and Sayf', '扎米勒与赛夫',
           'From the taking of al-Ahsa (1417): the wars in Najd, Qatif and Awal from Hormuz (1439), Sayf b. Zamil, until Ajwad\'s accession (1470).',
           '自取哈萨（1417年）起：纳季德之战，自霍尔木兹取卡提夫与阿瓦勒（1439年），赛夫·本·扎米勒，至艾杰沃德即位（1470年）止。'),
         P(1470, 1521, 'Ajwad b. Zamil and his heirs', '艾杰沃德·本·扎米勒及其后嗣',
           'From Ajwad\'s accession (1470): the expeditions to Oman and Najd, the imams of 1487 and 1500, Muhammad b. Ajwad, until Muqrin fell at Bahrain (1521).',
           '自艾杰沃德即位（1470年）起：远征阿曼与纳季德，1487年与1500年之伊玛目，穆罕默德·本·艾杰沃德，至穆格林战殁于巴林（1521年）止。'),
         P(1521, 1526, 'The fall of the Jabrids', '贾布尔家之衰亡',
           'From Muqrin\'s death (1521): five sultans in five years, the loss of Bahrain and Qatif, until the Muntafiq took al-Ahsa (1526).',
           '自穆格林之死（1521年）起：五年五位苏丹，失巴林与卡提夫，至蒙塔菲克部取哈萨（1526年）止。')], src='enwiki;' + AR)

# Sharifate of Mecca and Kingdom of Hejaz (P01067; S184 C142; D2 a)
ME_EN = ('S184 C142 (S203 D2 a). The Sharifate (Emirate) of Mecca, ruled by Hasanid sharifs chosen from the ruling house, holding Mecca, Jeddah and '
         'at times Medina, Yanbu and the Hejaz, under the suzerainty of the Fatimids, Ayyubids, Rasulids, Mamluks and Ottomans in turn. Starts c. 967, '
         'when the Hasanid Ja\'far b. Muhammad took Mecca (al-Fasi: 356–358/967–969; the date is uncertain). The Musawids, the Sulaymanid interlude '
         '(1058–1063) and the Hawashim (from 1063, installed by the Sulayhid Ali from among the sharifs) were followed by Qatada b. Idris (1201), whose '
         'descendants held the emirate until 1925. Overlords chose and confirmed emirs from the house, which is investiture (S128); the sharifs kept '
         'their Bedouin forces, made war on Medina, the Yemenis and Najd and dealt with the Mamluks and the Porte on their own account. The first span '
         'ends in 1222, when the Ayyubid of Yemen al-Mas\'ud took Mecca and ruled it by his governors. ' + T_A[0] + 'c. 967 (Ibn Hazm; the khutba for '
         'the Fatimids, 969).')
ME_ZH = ('S184 C142（S203 D2 a）。麦加谢里夫国（埃米尔国），由自统治家族中推选之哈桑系谢里夫统治，据麦加、吉达，时及麦地那、延布与汉志，先后在法蒂玛、阿尤布、拉苏勒、马穆鲁克与奥斯曼宗主之下。'
         '约967年哈桑系之贾法尔·本·穆罕默德取麦加，以此为始（法西：伊历356—358年／967—969年；年代不确）。穆萨系、苏莱曼家插曲（1058—1063年）与哈瓦希姆家（1063年起，由苏莱希之阿里自诸谢里夫中立之）之后，'
         '为盖塔达·本·伊德里斯（1201年），其后裔据此埃米尔位至1925年。宗主自此家中选立并确认埃米尔，属册封（S128）；诸谢里夫保有其贝都因武力，自行与麦地那、也门人及纳季德交战，并与马穆鲁克及奥斯曼朝廷交涉。'
         '第一段于1222年终：时也门阿尤布君主马苏德取麦加，以其总督治之。' + T_A[1] + '约967年（伊本·哈兹姆；为法蒂玛朝诵呼图白，969年）。')
d.set_polity(MEC, name_en='Sharifate of Mecca', name_zh='麦加谢里夫国', enwiki='Sharifate of Mecca', wikidata='Q4121369', present_day_codes='SAU',
             founder_en='Ja\'far ibn Muhammad al-Hasani', founder_zh='贾法尔·本·穆罕默德·哈萨尼', region_id=WA, evidence_tier='A', source=W)
SPN(MEC, 1, 'enwiki;' + BHASH, ME_EN, ME_ZH, start=967, end=1925, start_precision='circa', end_precision='exact')
d.add_gap(MEC, last_year=1222, resume_year=1232, source='enwiki', reason_en='Ayyubid governors of Yemen held Mecca (1222–1232)')
d.add_gap(MEC, last_year=1241, resume_year=1250, source='enwiki', reason_en='Rasulid governors (Ibn al-Musayyib) held Mecca (1241–1250)')
SPN(MEC, 2, 'enwiki', 'After a gap (1222–1232: Ayyubid governors of Yemen in Mecca), Rajih b. Qatada took Mecca with a Rasulid army (1232) and held it '
    'several times against the Egyptian Ayyubids under Rasulid suzerainty, until the Rasulid governors took over (1241).',
    '经中断（1222—1232年：也门阿尤布总督治麦加）后，拉吉赫·本·盖塔达借拉苏勒军取麦加（1232年），在拉苏勒宗主下数度据之以抗埃及阿尤布家，至拉苏勒总督接管（1241年）止。',
    tag=False, start=1232, end=1241, start_precision='exact', end_precision='circa')
SPN(MEC, 3, 'enwiki;' + BHASH, 'After a gap (1241–1250: Rasulid governors in Mecca), Abu Sa\'d al-Hasan took Mecca from the Yemeni emir Ibn al-Musayyib '
    '(February 1250); Abu Numayy I made the Qatadids the lasting house under the Mamluks, whose sultans chose among the sharifs (vice-sultans of '
    'the Hejaz from 1408). Barakat II recognised Selim I (1517) and the Ottoman sultans invested emirs proposed by the house, sharing the '
    'province with their governors of Jeddah and, after the Wahhabi occupation (1803–1813) and Muhammad Ali\'s Egyptian administration '
    '(1813–1840), of the vilayet of Hejaz. Husayn b. Ali (emir from 1908) proclaimed the Arab Revolt (10 June 1916) and was recognised by the '
    'Allies as King of the Hejaz: the same house, ruler, seat and land, so the kingdom is a phase (S203 D2 a; the labels never decide a split). '
    'Ends in 1925, when King Ali surrendered Jeddah to Ibn Saud (19–23 December 1925).',
    '经中断（1241—1250年：拉苏勒总督治麦加）后，阿布·赛义德·哈桑自也门埃米尔伊本·穆萨伊卜手中取麦加（1250年2月）；阿布·努麦伊一世使盖塔达家成为马穆鲁克治下之长久统治家族，诸苏丹于谢里夫中择立（1408年起为汉志副苏丹）。'
    '巴拉卡特二世承认塞利姆一世（1517年），奥斯曼诸苏丹册封此家推举之埃米尔，与其吉达总督共治该省，瓦哈比占领（1803—1813年）与穆罕默德·阿里之埃及治理（1813—1840年）后则与汉志省总督共治。'
    '侯赛因·本·阿里（1908年起为埃米尔）宣布阿拉伯起义（1916年6月10日），协约国承认其为汉志国王：同一家族、统治者、驻地与土地，故王国为一阶段（S203 D2 a；名号不决定分合）。'
    '1925年阿里国王向伊本·沙特交出吉达而终（1925年12月19—23日）。',
    tag=False, start=1250, end=1925, start_precision='exact', end_precision='exact')
rp(MEC, [P(967, 1063, 'The Musawid emirs', '穆萨系诸埃米尔',
           'From Ja\'far b. Muhammad\'s capture of Mecca (c. 967): the Fatimid khutba (969), Abu\'l-Futuh\'s anti-caliphate (1010), Shukr, the Sulaymanid interlude, until the Sulayhid Ali installed Abu Hashim (1063).',
           '自贾法尔·本·穆罕默德取麦加（约967年）起：为法蒂玛朝诵呼图白（969年），阿布·富图赫之对立哈里发（1010年），舒克尔，苏莱曼家插曲，至苏莱希之阿里立阿布·哈希姆（1063年）止。'),
         P(1063, 1201, 'The Hawashim', '哈瓦希姆家',
           'From Abu Hashim\'s installation (1063): the khutba between the Fatimids and the Abbasids, Qasim, Fulayta, Hashim, Isa, the rivalry of Mukaththir and Da\'ud, until Qatada took Mecca (1201).',
           '自阿布·哈希姆受立（1063年）起：呼图白在法蒂玛与阿拔斯之间，卡西姆、富莱塔、哈希姆、伊萨，穆卡斯希尔与达乌德之争，至盖塔达取麦加（1201年）止。'),
         P(1201, 1222, 'Qatada b. Idris', '盖塔达·本·伊德里斯',
           'From Qatada\'s seizure of Mecca (1201): the war with Medina, Ayyubid recognition, Hasan b. Qatada\'s parricide (1220), until al-Mas\'ud took Mecca (1222).',
           '自盖塔达夺取麦加（1201年）起：与麦地那之战，阿尤布之承认，哈桑·本·盖塔达弑父（1220年），至马苏德取麦加（1222年）止。'),
         P(1232, 1241, 'Rajih b. Qatada', '拉吉赫·本·盖塔达',
           'From Rajih\'s return with a Rasulid army (1232): the contest with the Egyptian Ayyubids, until the Rasulid governors (1241).',
           '自拉吉赫率拉苏勒军复归（1232年）起：与埃及阿尤布家相争，至拉苏勒总督（1241年）止。'),
         P(1250, 1301, 'Abu Numayy I', '阿布·努麦伊一世',
           'From Abu Sa\'d\'s capture of Mecca (1250): Abu Numayy and Idris, the Rasulid and Husaynid incursions, the khutba for Baybars (1269), until Abu Numayy\'s death (1301).',
           '自阿布·赛义德取麦加（1250年）起：阿布·努麦伊与伊德里斯，拉苏勒与侯赛因系之入侵，为拜巴尔斯诵呼图白（1269年），至阿布·努麦伊卒（1301年）止。'),
         P(1301, 1425, 'The sons and grandsons of Abu Numayy', '阿布·努麦伊之子孙',
           'From Abu Numayy\'s death (1301): Rumaythah and his brothers, Ajlan and Thaqabah, Ahmad b. Ajlan, Hasan b. Ajlan as vice-sultan of the Hejaz (1408), until Barakat I took over (1425).',
           '自阿布·努麦伊卒（1301年）起：鲁迈萨及其兄弟，阿杰兰与萨盖拜，艾哈迈德·本·阿杰兰，哈桑·本·阿杰兰为汉志副苏丹（1408年），至巴拉卡特一世接掌（1425年）止。'),
         P(1425, 1517, 'Barakat I and his line', '巴拉卡特一世一系',
           'From Barakat I (1425): the Mamluk garrison and tribute, Muhammad b. Barakat over the whole Hejaz, Barakat II and his brothers, until the Ottoman conquest of Egypt (1517).',
           '自巴拉卡特一世（1425年）起：马穆鲁克驻军与贡赋，穆罕默德·本·巴拉卡特统辖全汉志，巴拉卡特二世及其兄弟，至奥斯曼征服埃及（1517年）止。'),
         P(1517, 1630, 'Abu Numayy II and his sons', '阿布·努麦伊二世及其诸子',
           'From the recognition of Selim I (1517): Abu Numayy II, Hasan b. Abi Numayy, Idris and Muhsin, until the Ottoman governors\' interventions of 1628–1630.',
           '自承认塞利姆一世（1517年）起：阿布·努麦伊二世，哈桑·本·阿比·努麦伊，伊德里斯与穆赫辛，至1628—1630年奥斯曼总督之干预止。'),
         P(1630, 1788, 'The Dhawu Zayd and their rivals', '宰德家及其对手',
           'From Abdallah b. Hasan\'s election (1630): Zayd b. Muhsin, Sa\'d b. Zayd, the frequent depositions by the governors, Musa\'id and Surur, until Surur\'s death (1788).',
           '自阿卜杜拉·本·哈桑当选（1630年）起：宰德·本·穆赫辛，赛义德·本·宰德，总督之频繁废立，穆萨伊德与苏鲁尔，至苏鲁尔卒（1788年）止。'),
         P(1788, 1840, 'Ghalib, the Wahhabis and Muhammad Ali', '加利卜、瓦哈比派与穆罕默德·阿里',
           'From Ghalib\'s accession (1788): the Saudi occupation (1803–1813), Muhammad Ali\'s deposition of Ghalib, Yahya b. Surur and Muhammad b. Awn, until the Egyptians left the Hejaz (1840).',
           '自加利卜即位（1788年）起：沙特占领（1803—1813年），穆罕默德·阿里废加利卜，叶海亚·本·苏鲁尔与穆罕默德·本·奥恩，至埃及人撤出汉志（1840年）止。'),
         P(1840, 1916, 'The emirs and the vilayet of Hejaz', '诸埃米尔与汉志省',
           'From the Ottoman return (1840): the Awn and Zayd clans in turn beside the Ottoman governors, Awn al-Rafiq, Husayn b. Ali\'s appointment (1908), until the Arab Revolt (1916).',
           '自奥斯曼复归（1840年）起：奥恩家与宰德家与奥斯曼总督并立交替，奥恩·拉菲克，侯赛因·本·阿里受任（1908年），至阿拉伯起义（1916年）止。'),
         P(1916, 1925, 'Kingdom of Hejaz', '汉志王国',
           'From the Arab Revolt (June 1916): Husayn as King of the Hejaz, the caliphate claim (1924), Ali\'s brief reign, until the Saudi conquest (December 1925).',
           '自阿拉伯起义（1916年6月）起：侯赛因为汉志国王，称哈里发（1924年），阿里之短暂统治，至沙特征服（1925年12月）止。')], src='enwiki;' + BHASH)

# ------------------------------------------------------------------ 2. adds (S184 C136, C149, C161, C174; C164 tested; chronological)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Zaydi imamate of Yemen (S184 C136; D1 a)
ZY_EN = ('S184 C136 (S203 D1 a). The Zaydi imamate of Yemen (the Rassid imams), the state of the Zaydi community of the northern highlands under '
         'imams of the Prophet\'s house, elected or proclaimed by their call (da\'wa), with Sa\'da as their traditional seat. Starts in 897, when the '
         'Hasanid al-Hadi ila\'l-Haqq Yahya was invited by the tribes and established himself at Sa\'da (Bosworth: 284/897; his coins from 910/11). '
         'The imamate was often contested by rival imams and lost the cities to the Yu\'firids, Sulayhids, Hamdanids, Ayyubids and Rasulids; after '
         'Hamza\'s death (1067) no imam was proclaimed until al-Mutawakkil Ahmad b. Sulayman (1138), but Bosworth names Zaydi leaders of the sharifian '
         'houses for the interval (al-Fadil b. Ja\'far, Muhammad b. Ja\'far, Abu Talib Yahya, Ali b. Zayd) and the Zaydi lords kept Sa\'da and their '
         'fortresses, so the polity continues (the 25-year rule needs a break in self-government); the interval 1171–1187 is treated the same way. '
         'From the end of the 13th century the imams regained San\'a (1324) and from 1506 al-Mutawakkil Yahya Sharaf al-Din built a realm over most '
         'of Yemen, taking Taizz, Lahij and Aden\'s hinterland. Ends in 1572 with the death of his son al-Mutahhar: the Ottomans took San\'a (1547), '
         'made al-Mutahhar a sancakbey of the north-west (1552), and after his rising Sinan Pasha reduced him (1569–1570); his sons and nephew held '
         'fiefs from the Porte (Kawkaban). The counter-imam an-Nasir al-Hasan (1579–1585, captured) held only Shahara; the Qasimid State (P00813, from '
         '1597) is a new polity. ' + T_A[0] + '897 (the Sirat al-Hadi; al-Hadi\'s coins of Sa\'da).')
ZY_ZH = ('S184 C136（S203 D1 a）。也门栽德派伊玛目国（拉斯系伊玛目），北部高地栽德派社群之国，由先知家族之伊玛目统治，伊玛目经推举或以其“号召”（达瓦）自立，以萨达为传统驻地。'
         '897年哈桑系之哈迪·伊拉·哈克·叶海亚应诸部之邀立足萨达，以此为始（博斯沃思：伊历284年／897年；其钱币见于910/11年）。伊玛目位常有对立伊玛目相争，城市屡失于尤菲尔、苏莱希、哈姆丹、阿尤布与拉苏勒诸朝；'
         '哈姆扎卒（1067年）后至穆塔瓦基勒·艾哈迈德·本·苏莱曼（1138年）无伊玛目宣立，然博斯沃思列出其间谢里夫诸家之栽德派领袖（法迪勒·本·贾法尔、穆罕默德·本·贾法尔、阿布·塔利布·叶海亚、阿里·本·宰德），'
         '栽德派诸领主保有萨达及其堡垒，故此国延续（二十五年之规则须自治中断）；1171—1187年之间断同此处理。13世纪末起诸伊玛目收复萨那（1324年），1506年起穆塔瓦基勒·叶海亚·谢拉夫丁建立统辖也门大部之国，取塔伊兹、拉赫季与亚丁腹地。'
         '1572年其子穆塔哈尔卒而终：奥斯曼人取萨那（1547年），以穆塔哈尔为西北之桑贾克贝伊（1552年），其起事后思南帕夏平之（1569—1570年）；其诸子与侄自奥斯曼朝廷领受封地（考卡班）。'
         '对立伊玛目纳西尔·哈桑（1579—1585年，被擒）仅据沙哈拉；卡西姆国（P00813，1597年起）为新政权。' + T_A[1] + '897年（《哈迪传》；哈迪之萨达钱币）。')
ZYD = add('zyd', {'name_en': 'Zaydi imamate of Yemen', 'name_zh': '也门栽德派伊玛目国', 'present_day_codes': 'YEM;SAU', 'enwiki': 'Rassid dynasty',
                  'wikidata': 'Q5261548', 'founder_en': "Al-Hadi ila'l-Haqq Yahya", 'founder_zh': '哈迪·伊拉·哈克·叶海亚'},
          [SP(897, 1572, 'enwiki;' + NRAS, ZY_EN, ZY_ZH, cert='probable', ep='exact')],
          [P(897, 1002, 'Al-Hadi and his sons', '哈迪及其诸子',
             'From al-Hadi\'s arrival at Sa\'da (897): the wars with the Yu\'firids and the Qarmatians, an-Nasir Ahmad, the rival sons, ad-Da\'i Yusuf, until al-Qasim al-Iyani\'s short realm (1002).',
             '自哈迪抵萨达（897年）起：与尤菲尔家及卡尔马特派之战，纳西尔·艾哈迈德，诸子相争，达伊·优素福，至卡西姆·伊亚尼之短暂统治（1002年）止。'),
           P(1002, 1067, 'Rival imams and the Sulayhid advance', '对立伊玛目与苏莱希朝之推进',
             'From ad-Da\'i Yusuf\'s return (1002): al-Mahdi al-Husayn, the emir Ja\'far at Sa\'da, Abu Hashim, Abu\'l-Fath ad-Daylami, until Hamza fell against the Sulayhids (1067).',
             '自达伊·优素福复归（1002年）起：马赫迪·侯赛因，萨达之埃米尔贾法尔，阿布·哈希姆，阿布·法特赫·德莱米，至哈姆扎败殁于苏莱希朝（1067年）止。'),
           P(1067, 1138, 'The sharifian leaders without an imam', '无伊玛目之谢里夫领袖时期',
             'From Hamza\'s death (1067): the Zaydi leaders named by Bosworth under Sulayhid and Hamdanid dominance, until al-Mutawakkil Ahmad\'s proclamation (1138).',
             '自哈姆扎卒（1067年）起：苏莱希与哈姆丹称霸下博斯沃思所列之栽德派领袖，至穆塔瓦基勒·艾哈迈德宣立（1138年）止。'),
           P(1138, 1217, 'Al-Mutawakkil Ahmad and al-Mansur Abdallah', '穆塔瓦基勒·艾哈迈德与曼苏尔·阿卜杜拉',
             'From al-Mutawakkil Ahmad\'s proclamation (1138): Najran, Sa\'da and San\'a (1150), the interval after 1171, al-Mansur Abdallah against the Ayyubids, until his death (1217).',
             '自穆塔瓦基勒·艾哈迈德宣立（1138年）起：纳季兰、萨达与萨那（1150年），1171年后之间断，曼苏尔·阿卜杜拉抗阿尤布家，至其卒（1217年）止。'),
           P(1217, 1298, 'The imams against the Rasulids', '诸伊玛目抗拉苏勒朝',
             'From the divided succession of 1217: al-Mahdi Ahmad b. al-Husayn (San\'a 1250), the low ebb under al-Muzaffar Yusuf, al-Mutawakkil al-Mutahhar, until his death (1298).',
             '自1217年继承分裂起：马赫迪·艾哈迈德·本·侯赛因（萨那1250年），穆扎法尔·优素福时之低潮，穆塔瓦基勒·穆塔哈尔，至其卒（1298年）止。'),
           P(1298, 1391, 'The revival of the imamate', '伊玛目国之复兴',
             'From al-Mahdi Muhammad (1298): the victory over the Rasulids (1311), San\'a (1324), al-Mu\'ayyad Yahya, al-Mahdi Ali and an-Nasir Muhammad, until his death (1391).',
             '自马赫迪·穆罕默德（1298年）起：胜拉苏勒朝（1311年），萨那（1324年），穆艾亚德·叶海亚、马赫迪·阿里与纳西尔·穆罕默德，至其卒（1391年）止。'),
           P(1391, 1474, 'Al-Mansur Ali and his rivals', '曼苏尔·阿里及其对手',
             'From al-Mansur Ali\'s accession (1391): the counter-imams, the plague (1436), al-Mansur an-Nasir and al-Mutawakkil al-Mutahhar, the Tahirid wars, until al-Mutahhar\'s death (1474).',
             '自曼苏尔·阿里即位（1391年）起：对立伊玛目，瘟疫（1436年），曼苏尔·纳西尔与穆塔瓦基勒·穆塔哈尔，塔希尔战事，至穆塔哈尔卒（1474年）止。'),
           P(1474, 1572, 'Sharaf al-Din, al-Mutahhar and the Ottomans', '谢拉夫丁、穆塔哈尔与奥斯曼人',
             'From the four imams of 1474: al-Mu\'ayyad Muhammad at San\'a, Sharaf al-Din\'s realm (from 1506), the Ottoman conquest (1547), al-Mutahhar\'s rising, until his death (1572).',
             '自1474年四伊玛目起：萨那之穆艾亚德·穆罕默德，谢拉夫丁之国（1506年起），奥斯曼征服（1547年），穆塔哈尔起事，至其卒（1572年）止。')],
          'enwiki;' + NRAS, TAG[0] + 'S184 C136 (D1 a)')

# --- Sulaymanids of the Tihama (S184 C149)
SL_EN = ('S184 C149. The Sulaymanids, Hasanid sharifs who held the northern Tihama (al-Mikhlaf al-Sulaymani, around Jazan) after losing Mecca. '
         'Starts c. 1069, when Hamza b. Wahhas, driven from Mecca after the Sulayhid Ali installed the Hawashim (1063 or 1069), established the '
         'family as amirs in the northern lowland (enwiki); they paid the Najahids of Zabid 60,000 dinars a year and took part in Yemen\'s wars on '
         'their own account (Yahya b. Hamza for Jayyash, 1077; Ghanim b. Yahya against the Najahid vizier Surur, c. 1132). Ends in 1164, when the '
         'Mahdid Abd al-Nabi killed Wahhas b. Ghanim and took their lands (Umara through enwiki). Nominal end: 1174 (Wahhas\'s brother Qasim joined '
         'Turan-Shah; local Sulaymanid lords served the Ayyubids). The chronology is poorly established (*disputed*). ' + T_A[0] + 'the 1070s (Umara).')
SL_ZH = ('S184 C149。苏莱曼家，失麦加后据帖哈麦北部（苏莱曼区，吉赞一带）之哈桑系谢里夫。约1069年哈姆扎·本·瓦哈斯于苏莱希之阿里立哈瓦希姆家（1063年或1069年）后被逐出麦加，'
         '使其家族成为北部低地之埃米尔，以此为始（英文维基）；其每年向宰比德之纳贾赫家纳六万第纳尔，并自行参与也门诸战（叶海亚·本·哈姆扎助贾亚什，1077年；加尼姆·本·叶海亚攻纳贾赫维齐尔苏鲁尔，约1132年）。'
         '1164年马赫迪家之阿卜杜·纳比杀瓦哈斯·本·加尼姆并取其地而终（欧马拉，经英文维基）。名义终止：1174年（瓦哈斯之弟卡西姆投图兰沙；苏莱曼家地方领主仕于阿尤布家）。年代未能确立（存疑）。'
         + T_A[1] + '1070年代（欧马拉）。')
SLM = add('slm', {'name_en': 'Sulaymanids', 'name_zh': '苏莱曼家', 'qualifier_en': 'Tihama', 'qualifier_zh': '帖哈麦', 'present_day_codes': 'SAU;YEM',
                  'enwiki': 'Sulaymanids', 'wikidata': 'Q2364309', 'founder_en': 'Hamza ibn Wahhas', 'founder_zh': '哈姆扎·本·瓦哈斯'},
          [SP(1069, 1164, 'enwiki', SL_EN, SL_ZH, cert='disputed', sp='circa', ep='exact')],
          [P(1069, 1164, 'The sharifs of the northern Tihama', '帖哈麦北部之谢里夫',
             'From Hamza b. Wahhas\'s settlement (c. 1069): tribute to Zabid, Yahya and Ghanim in the Najahid wars, until Wahhas fell against the Mahdids (1164).',
             '自哈姆扎·本·瓦哈斯立足（约1069年）起：向宰比德纳贡，叶海亚与加尼姆参与纳贾赫战事，至瓦哈斯败殁于马赫迪家（1164年）止。')],
          'enwiki', TAG[0] + 'S184 C149')

# --- Hamdanids of Yemen (S184 C161)
HM_EN = ('S184 C161. The Hamdanid sultans of San\'a, three successive lines of the Hamdan tribe, Fatimid (Hafizi) Ismailis. Starts in 1099, when the '
         'tribal chief Hatim b. al-Ghashim took San\'a after the Sulayhid da\'i Saba\' b. Ahmad\'s death and took the title of sultan (Bosworth: '
         '492/1099). The first line ended when the tribes deposed Ma\'n (1116); the Banu\'l-Qubayb followed; from 1139 Hatim b. Ahmad (Hamid al-Dawla) '
         'defended San\'a against the Zaydi imam al-Mutawakkil Ahmad, and his son Ali (al-Wahid) beat the Mahdids with the Zurayids (1173). Ends in '
         '1174, when the Ayyubid Turan-Shah took San\'a (August 1174). Nominal end: 1197 (Ali held out in his fortresses and at times in San\'a until he submitted to the Zaydi imam). '
         + T_A[0] + '1099 (Umara; Ibn Abd al-Majid).')
HM_ZH = ('S184 C161。萨那之哈姆丹苏丹，哈姆丹部相继三系，法蒂玛（哈菲兹派）伊斯玛仪派。1099年部落首领哈蒂姆·本·加希姆于苏莱希宣教师萨巴·本·艾哈迈德卒后取萨那并称苏丹，以此为始'
         '（博斯沃思：伊历492年／1099年）。第一系于诸部废马恩（1116年）而终；继为古巴伊卜家；1139年起哈蒂姆·本·艾哈迈德（哈米德·道莱）守萨那以抗栽德派伊玛目穆塔瓦基勒·艾哈迈德，'
         '其子阿里（瓦希德）与祖赖伊家共败马赫迪家（1173年）。1174年阿尤布朝之图兰沙取萨那而终（1174年8月）；名义终止：1197年（阿里据其诸堡，时据萨那，至其归附栽德派伊玛目）。'
         + T_A[1] + '1099年（欧马拉；伊本·阿卜杜·马吉德）。')
HMD = add('hmd', {'name_en': 'Hamdanid sultans of Yemen', 'name_zh': '也门哈姆丹苏丹国', 'present_day_codes': 'YEM', 'enwiki': 'Hamdanids (Yemen)',
                  'wikidata': 'Q1573264', 'founder_en': 'Hatim ibn al-Ghashim', 'founder_zh': '哈蒂姆·本·加希姆'},
          [SP(1099, 1174, 'enwiki;' + NHAM, HM_EN, HM_ZH, cert='probable', ep='exact')],
          [P(1099, 1139, 'The first two lines', '前两系',
             'From Hatim b. al-Ghashim\'s seizure of San\'a (1099): Abdallah and Ma\'n, the Banu\'l-Qubayb, tribal discord, until Hatim b. Ahmad\'s rise (1139).',
             '自哈蒂姆·本·加希姆夺取萨那（1099年）起：阿卜杜拉与马恩，古巴伊卜家，部落纷争，至哈蒂姆·本·艾哈迈德兴起（1139年）止。'),
           P(1139, 1174, 'Hamid al-Dawla Hatim and Ali', '哈米德·道莱·哈蒂姆与阿里',
             'From Hatim b. Ahmad\'s rise (1139): the Zaydi attack (1150), Ali b. Hatim, the victory over the Mahdids (1173), until the Ayyubids took San\'a (1174).',
             '自哈蒂姆·本·艾哈迈德兴起（1139年）起：栽德派之攻（1150年），阿里·本·哈蒂姆，胜马赫迪家（1173年），至阿尤布朝取萨那（1174年）止。')],
          'enwiki;' + NHAM, TAG[0] + 'S184 C161')

# --- Mahdids (S184 C174)
MH_EN = ('S184 C174. The Mahdids, the state of Ali b. Mahdi al-Himyari\'s movement in the Tihama, Hanafi in law but holding sinners to be '
         'unbelievers (called Kharijite by their enemies). Ali preached from 1137 and fought the Najahids from 1143; starts in 1159, when he entered '
         'Zabid after the fall of the Najahids (Bosworth: 554/1159). His sons Mahdi and Abd al-Nabi annexed the Sulaymanid lands (1164), took Taizz '
         'and Ibb and besieged Aden, until the Zurayids and Hamdanids beat them (1173). Ends in 1174, when the Ayyubid Turan-Shah took Zabid (13 May '
         '1174) and captured Abd al-Nabi; he and his brother Ahmad were executed (1176) after a plot to restore their rule. ' + T_A[0] + '1159 (Umara, '
         'Tarikh al-Yaman).')
MH_ZH = ('S184 C174。马赫迪家，阿里·本·马赫迪·希木叶里于帖哈麦所建运动之国，法律上从哈奈斐派而视罪人为不信者（为敌人称为哈瓦利吉派）。阿里自1137年传教，1143年起与纳贾赫家交战；'
         '1159年其于纳贾赫家覆亡后入宰比德，以此为始（博斯沃思：伊历554年／1159年）。其子马赫迪与阿卜杜·纳比吞并苏莱曼家之地（1164年），取塔伊兹与伊卜并围亚丁，至祖赖伊家与哈姆丹家败之（1173年）。'
         '1174年阿尤布朝之图兰沙取宰比德（1174年5月13日）并擒阿卜杜·纳比而终；其与其弟艾哈迈德因谋复国而被处死（1176年）。' + T_A[1] + '1159年（欧马拉《也门史》）。')
MHD = add('mhd', {'name_en': 'Mahdids', 'name_zh': '马赫迪家', 'qualifier_en': 'Yemen', 'qualifier_zh': '也门', 'present_day_codes': 'YEM', 'enwiki': 'Mahdids',
                  'wikidata': 'Q1884830', 'founder_en': 'Ali ibn Mahdi', 'founder_zh': '阿里·本·马赫迪'},
          [SP(1159, 1174, 'enwiki;' + NMAH, MH_EN, MH_ZH, cert='probable', ep='exact')],
          [P(1159, 1174, 'Ali b. Mahdi and his sons', '阿里·本·马赫迪及其诸子',
             'From the taking of Zabid (1159): Mahdi and Abd al-Nabi, the conquest of the Sulaymanids, Taizz and Ibb (1164), the siege of Aden, until the Ayyubids took Zabid (1174).',
             '自取宰比德（1159年）起：马赫迪与阿卜杜·纳比，征服苏莱曼家、塔伊兹与伊卜（1164年），围亚丁，至阿尤布朝取宰比德（1174年）止。')],
          'enwiki;' + NMAH, TAG[0] + 'S184 C174')

# --- Sharifate of Medina (S184 C164, tested; D3 a)
MD_EN = ('S184 C164 (tested; S203 D3 a). The Sharifate (Emirate) of Medina, held by Husaynid sharifs of the Banu Muhanna, usually Twelver Shi\'is, '
         'under the suzerainty of the Ikhshidids, Fatimids, Ayyubids and Mamluks; a small city-state beside its rival Mecca, which often tried to annex '
         'it. Starts c. 940, when the Husaynid Ubayd Allah b. Tahir seized power in Medina in unknown circumstances (enwiki); the Meccan emirs took '
         'the city at times (c. 1000, 1039–1061, 1063–1094). Qasim b. Muhanna (c. 1170s–1190s) was Saladin\'s confidant; his successors fought '
         'Qatada of Mecca (Wadi al-Safra, 1216), and Jammaz b. Shihah held Mecca briefly (1271, 1288). From the 14th century the Mamluks confirmed '
         'emirs from the family, who visited Cairo to secure their office (investiture). Ends in 1408, when the Mamluks made the sharif of Mecca, '
         'Hasan b. Ajlan, vice-sultan of the Hejaz with authority over Medina, whose emirs thereafter needed his consent and paid for their office '
         '(enwiki: "subordinated to the Sharif of Mecca"). The 11th–12th-century succession is unclear (*disputed*). ' + T_A[0] + 'c. 940 (al-Fasi; '
         'Ibn Khaldun).')
MD_ZH = ('S184 C164（经检验；S203 D3 a）。麦地那谢里夫国（埃米尔国），由侯赛因系谢里夫之穆汉纳家统治，多奉十二伊玛目派，先后在伊赫希德、法蒂玛、阿尤布与马穆鲁克宗主之下；'
         '与其对手麦加相邻之小城邦，麦加常欲兼并之。约940年侯赛因系之乌拜杜拉·本·塔希尔以不明之情形夺取麦地那之权，以此为始（英文维基）；麦加埃米尔数度据此城（约1000年、1039—1061年、1063—1094年）。'
         '卡西姆·本·穆汉纳（约1170年代至1190年代）为萨拉丁之心腹；其继者与麦加之盖塔达交战（萨夫拉谷，1216年），贾马兹·本·希哈赫一度据麦加（1271年、1288年）。'
         '14世纪起马穆鲁克自此家确认埃米尔，埃米尔赴开罗求任（册封）。1408年马穆鲁克以麦加谢里夫哈桑·本·阿杰兰为汉志副苏丹并辖麦地那，此后麦地那埃米尔须得其认可并为其职纳款，以此为终'
         '（英文维基：“隶属于麦加谢里夫”）。11至12世纪之继承不明（存疑）。' + T_A[1] + '约940年（法西；伊本·赫勒敦）。')
MED = add('med', {'name_en': 'Sharifate of Medina', 'name_zh': '麦地那谢里夫国', 'present_day_codes': 'SAU', 'enwiki': 'Sharifate of Medina',
                  'wikidata': 'Q122206321', 'founder_en': 'Ubayd Allah ibn Tahir', 'founder_zh': '乌拜杜拉·本·塔希尔'},
          [SP(940, 1408, 'enwiki', MD_EN, MD_ZH, cert='disputed', sp='circa', ep='exact')],
          [P(940, 1176, 'The early Banu Muhanna', '早期穆汉纳家',
             'From Ubayd Allah\'s seizure of power (c. 940): the Fatimid khutba (969), Tahir b. Muslim, the Meccan occupations, the obscure 12th century, until Qasim b. Muhanna\'s day in Mecca (1176).',
             '自乌拜杜拉夺权（约940年）起：为法蒂玛朝诵呼图白（969年），塔希尔·本·穆斯林，麦加之占领，晦暗之12世纪，至卡西姆·本·穆汉纳入主麦加三日（1176年）止。'),
           P(1176, 1259, 'Qasim b. Muhanna and Shihah', '卡西姆·本·穆汉纳与希哈赫',
             'From Qasim b. Muhanna\'s brief rule in Mecca (1176): Saladin\'s friendship, the wars with Qatada of Mecca, Shihah b. Hashim, until Munif\'s death (1259).',
             '自卡西姆·本·穆汉纳短暂统治麦加（1176年）起：萨拉丁之友谊，与麦加之盖塔达交战，希哈赫·本·哈希姆，至穆尼夫卒（1259年）止。'),
           P(1259, 1408, 'The emirs under the Mamluks', '马穆鲁克治下之诸埃米尔',
             'From Jammaz b. Shihah\'s sole rule (1259): the Mamluk confirmations, the quarrels of Jammaz\'s descendants, the ousting of 1350–1358, until the Meccan vice-sultanate (1408).',
             '自贾马兹·本·希哈赫独掌（1259年）起：马穆鲁克之确认，贾马兹后裔之争，1350—1358年之被逐，至麦加副苏丹之设（1408年）止。')],
          'enwiki', TAG[0] + 'S184 C164 (D3 a)')

# ------------------------------------------------------------------ 2b. names
NAMES = [(ZYD, 'alternative', 'Rassid dynasty', '拉斯王朝', '', '', 'Western name for the medieval imams after al-Qasim al-Rassi (enwiki)', '西方对中世纪诸伊玛目之称，源自卡西姆·拉西（英文维基）'),
         (ZYD, 'alternative', 'Imamate of Yemen', '也门伊玛目国', '', '', 'Common name (enwiki "Imams of Yemen")', '通称（英文维基“也门伊玛目”）'),
         (MEC, 'official', 'Kingdom of Hejaz', '汉志王国', '1916', '1925', 'Husayn\'s kingdom, recognised by the Allies (1916)', '侯赛因之王国，协约国承认（1916年）'),
         (MEC, 'alternative', 'Emirate of Mecca', '麦加埃米尔国', '', '', 'The Arabic usage: the emir of Mecca (enwiki)', '阿拉伯语用法：麦加埃米尔（英文维基）'),
         (MEC, 'historiographic', 'Grand Sherifate', '大谢里夫国', '', '', 'Western name after the Grand Sherif', '西方依“大谢里夫”之称'),
         (MED, 'alternative', 'Emirate of Medina', '麦地那埃米尔国', '', '', 'enwiki', '英文维基'),
         (HMD, 'alternative', 'Hatimids', '哈蒂姆家', '', '', 'After the Banu Hatim (enwiki)', '依哈蒂姆家（英文维基）'),
         (ZUR, 'alternative', 'Banu\'l-Karam', '卡拉姆家', '', '', 'The family name (Bosworth)', '家名（博斯沃思）'),
         (UYU, 'alternative', 'Uyunid dynasty', '乌尤尼王朝', '', '', 'enwiki', '英文维基'),
         (USF, 'alternative', 'Al Usfur', '乌斯富尔家', '', '', 'The family name (enwiki)', '家名（英文维基）'),
         (JAB, 'alternative', 'Banu Jabr', '贾布尔家', '', '', 'The family name (enwiki)', '家名（英文维基）'),
         (NAB, 'alternative', 'Al Nabhan', '纳卜汉家', '', '', 'The family name (enwiki)', '家名（英文维基）'),
         (RAS, 'alternative', 'Banu Rasul', '拉苏勒家', '', '', 'The family name (enwiki)', '家名（英文维基）'),
         (TAH, 'alternative', 'Banu Tahir', '塔希尔家', '', '', 'The family name (enwiki)', '家名（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.emir', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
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
    """rows: (rid, en, zh, s, e, title, role, sp, ep, x_en, x_zh[, cert])"""
    for r in rows:
        rid, en, zh, s, e, tt, ro, sp, ep, xe, xz = r[:11]
        R(pid, rid, en, zh, s, e, tt, ro, sp=sp, ep=ep, cert=(r[11] if len(r) > 11 else cert), lst=lst, x_en=xe, x_zh=xz, src=src)
EM, AM, IM, SU, ML, QN, KG, SH, SHK, WZ, DA = ('title.emir', 'title.amir', 'title.imam', 'title.sultan', 'title.malik', 'title.queen', 'title.king',
                                               'title.sharif', 'title.sheikh', 'title.wazir', 'title.dai')
MO, RC, RG = 'monarch', 'rival_claimant', 'regent'
X, C_ = 'exact', 'circa'

# --- Najahids (Bosworth no. "The Najahids"; enwiki list differs slightly)
RR(NAJ, ('enwiki "Najahid dynasty"; Bosworth', '英文维基“纳贾赫王朝”；博斯沃思'), [
    ('R007714', 'Al-Mu\'ayyad Najah', '穆艾亚德·纳贾赫', 1022, 1060, ML, MO, X, C_, 'styled king in the khutba; recognised by the caliph al-Qadir; poisoned c. 1060 (enwiki to 1062)', '呼图白中称王；得哈里发卡迪尔承认；约1060年被毒杀（英文维基作至1062年）'),
    ('R007715', 'Sa\'id al-Ahwal', '赛义德·阿赫瓦勒', 1081, 1083, ML, MO, X, X, 'son of Najah; first restoration (Bosworth 473/1081)', '纳贾赫之子；第一次复辟（博斯沃思：伊历473年／1081年）'),
    ('R007716', 'Sa\'id al-Ahwal', '赛义德·阿赫瓦勒', 1086, 1089, ML, MO, X, X, 'second restoration (Bosworth 479/1086); killed by al-Mukarram\'s forces', '第二次复辟（博斯沃思：伊历479年／1086年）；为穆卡拉姆之军所杀'),
    ('R007717', 'Abu\'l-Tami Jayyash', '阿布·塔米·贾亚什', 1089, 1107, ML, MO, X, C_, 'son of Najah; returned from India with Oghuz troops (Bosworth 482/1089)', '纳贾赫之子；率乌古斯军自印度归来（博斯沃思：伊历482年／1089年）'),
    (None, 'Fatik I', '法提克一世', 1107, 1109, ML, MO, C_, X, 'son of Jayyash; disputed succession with his brothers (Bosworth c. 500/1107)', '贾亚什之子；与诸兄弟争位（博斯沃思：约伊历500年／1107年）'),
    ('R007718', 'Al-Mansur ibn Fatik', '曼苏尔·本·法提克', 1109, 1124, ML, MO, X, X, 'installed with Sulayhid backing and ruled as their vassal (Bosworth 503–518/1109–1124)', '借苏莱希之助受立，为其附庸（博斯沃思：伊历503—518年／1109—1124年）'),
    ('R007719', 'Fatik II', '法提克二世', 1124, 1137, ML, MO, X, X, 'son of al-Mansur; killed by the slave Iqbal (1137)', '曼苏尔之子；为奴隶伊克巴勒所杀（1137年）'),
    ('R007720', 'Fatik III', '法提克三世', 1137, 1158, ML, MO, X, X, 'cousin of Fatik II; power with the viziers; deposed and killed (1158)', '法提克二世之堂弟；权在诸维齐尔；被废并遇害（1158年）'),
    (None, 'Surur al-Fatiki', '苏鲁尔·法提基', 1135, 1156, WZ, RG, C_, X, 'Abyssinian vizier holding power for the Fatiks; murdered by a Mahdid envoy (1156)', '为诸法提克掌权之阿比西尼亚维齐尔；为马赫迪家使者所刺（1156年）')],
   'enwiki;' + NNAJ)

# --- Sulayhids
RR(SUL, ('enwiki "Sulayhid dynasty"; Bosworth', '英文维基“苏莱希王朝”；博斯沃思'), [
    ('R007952', 'Ali al-Sulayhi', '阿里·苏莱希', 1047, 1067, DA, MO, X, X, 'da\'i of the Fatimids; killed by Sa\'id b. Najah on the way to Mecca (1067; some sources 1081)', '法蒂玛朝宣教师；赴麦加途中为赛义德·本·纳贾赫所杀（1067年；或作1081年）', 'disputed'),
    ('R007953', 'Al-Mukarram Ahmad', '穆卡拉姆·艾哈迈德', 1067, 1086, SU, MO, X, X, 'son of Ali; handed government to his wife Arwa (1086), d. 1091', '阿里之子；将政事交予其妻阿尔瓦（1086年），1091年卒'),
    ('R007954', 'Arwa al-Sulayhi', '阿尔瓦·苏莱希', 1086, 1138, QN, MO, X, X, 'al-Sayyida al-Hurra; ruled from Dhu Jibla; the Fatimids\' hujja in Yemen', '自由夫人；自吉卜拉统治；法蒂玛朝在也门之“证”'),
    (None, 'Saba\' ibn Ahmad', '萨巴·本·艾哈迈德', 1091, 1098, AM, RG, C_, X, 'Sulayhid da\'i who formally married Arwa and led her armies; d. 1098', '形式上娶阿尔瓦并统其军之苏莱希宣教师；1098年卒')],
   'enwiki;' + NSUL)

# --- Zurayids
RR(ZUR, ('enwiki "Zurayid dynasty"; Bosworth', '英文维基“祖赖伊王朝”；博斯沃思'), [
    ('R008196', 'Al-Abbas ibn al-Karam', '阿巴斯·本·卡拉姆', 1083, 1084, EM, MO, X, X, 'joint ruler of Aden for the Sulayhids (inland trade, at al-Ta\'kar)', '为苏莱希朝共治亚丁（内陆贸易，驻塔卡尔）'),
    ('R008197', 'Al-Mas\'ud ibn al-Karam', '马苏德·本·卡拉姆', 1083, 1110, EM, MO, X, X, 'joint ruler (shipping, at the castle al-Khadra); killed at the siege of Zabid (1110)', '共治者（航运，驻赫德拉堡）；殁于宰比德之围（1110年）'),
    ('R008198', 'Zuray\' ibn al-Abbas', '祖赖伊·本·阿巴斯', 1084, 1110, EM, MO, X, X, 'joint ruler with his uncle; killed at the siege of Zabid (1110)', '与其叔共治；殁于宰比德之围（1110年）'),
    (None, 'Abu\'l-Su\'ud ibn Zuray\'', '阿布·苏乌德·本·祖赖伊', 1110, '', EM, MO, X, X, 'the al-Abbas branch; stopped the tribute to Arwa', '阿巴斯一支；停止向阿尔瓦纳贡'),
    (None, 'Abu\'l-Gharat ibn al-Mas\'ud', '阿布·加拉特·本·马苏德', 1110, '', EM, RC, X, X, 'the al-Mas\'ud branch, rival of the al-Abbas branch at Aden', '马苏德一支，与阿巴斯一支争亚丁'),
    (None, 'Saba\' ibn Abi\'l-Su\'ud', '萨巴·本·阿比·苏乌德', '', 1139, EM, MO, X, X, 'beat the rival branch (1138) and ruled Aden alone; d. 1139', '败对立一支（1138年）而独掌亚丁；1139年卒'),
    (None, 'Ali ibn Muhammad ibn Abi\'l-Gharat', '阿里·本·穆罕默德·本·阿比·加拉特', '', 1150, EM, RC, X, X, 'the last of the al-Mas\'ud branch, driven from Aden (1138) and killed at Za\'za\' (1150)', '马苏德一支末代，被逐出亚丁（1138年），殁于扎扎（1150年）'),
    (None, 'Ali al-A\'azz ibn Saba\'', '阿里·阿阿兹·本·萨巴', 1139, 1140, EM, MO, X, X, 'son of Saba\' (Bosworth 533/1139)', '萨巴之子（博斯沃思：伊历533年／1139年）'),
    (None, 'Muhammad ibn Saba\'', '穆罕默德·本·萨巴', 1140, 1153, EM, MO, X, C_, 'bought the Sulayhid fortresses, married the last Sulayhid princess; Fatimid da\'i', '购苏莱希诸堡，娶末代苏莱希公主；法蒂玛朝宣教师'),
    ('R008199', 'Imran ibn Muhammad', '伊姆兰·本·穆罕默德', 1153, 1166, EM, MO, C_, X, 'praised by Umara; d. 1166 leaving three young sons', '为欧马拉所称道；1166年卒，遗三幼子'),
    (None, 'Muhammad ibn Imran', '穆罕默德·本·伊姆兰', 1166, 1174, EM, MO, X, X, 'minor son of Imran under the viziers', '伊姆兰之幼子，在诸维齐尔之下'),
    (None, 'Yasir ibn Bilal', '亚西尔·本·比拉勒', 1166, 1174, WZ, RG, X, X, 'vizier for Imran\'s sons; executed by Turan-Shah (1175)', '为伊姆兰诸子执政之维齐尔；为图兰沙所杀（1175年）')],
   'enwiki;' + NZUR)

# --- Rasulids (enwiki list after Bosworth)
RR(RAS, ('enwiki "Rasulid dynasty" (list after Bosworth)', '英文维基“拉苏勒王朝”（依博斯沃思之列表）'), [
    ('R009614', 'Al-Mansur Umar I', '曼苏尔·欧麦尔一世', 1229, 1249, SU, MO, X, X, 'Nur al-Din; the Ayyubids\' deputy from 1229, sultan with the caliph\'s diploma (1235); murdered 1249', '努尔丁；1229年起为阿尤布家代理，持哈里发诏书称苏丹（1235年）；1249年遇害'),
    ('R009615', 'Al-Muzaffar Yusuf I', '穆扎法尔·优素福一世', 1249, 1295, SU, MO, X, X, 'Shams al-Din; reigned 46 years', '沙姆斯丁；在位四十六年'),
    ('R009616', 'Al-Ashraf Umar II', '阿什拉夫·欧麦尔二世', 1295, 1296, SU, MO, X, X, 'son of Yusuf I; scholar-sultan', '优素福一世之子；学者苏丹'),
    ('R009617', 'Al-Mu\'ayyad Dawud', '穆艾亚德·达乌德', 1296, 1321, SU, MO, X, X, 'son of Yusuf I', '优素福一世之子'),
    ('R009618', 'Al-Mujahid Ali', '穆贾希德·阿里', 1321, 1363, SU, MO, X, X, 'son of Dawud; captive in Egypt (1351)', '达乌德之子；被囚埃及（1351年）'),
    ('R009619', 'Al-Afdal al-Abbas', '阿夫达勒·阿巴斯', 1363, 1377, SU, MO, X, X, 'son of Ali', '阿里之子'),
    ('R009620', 'Al-Ashraf Isma\'il I', '阿什拉夫·伊斯玛仪一世', 1377, 1400, SU, MO, X, X, 'son of al-Abbas', '阿巴斯之子'),
    ('R009621', 'Al-Nasir Ahmad', '纳西尔·艾哈迈德', 1400, 1424, SU, MO, X, X, 'son of Isma\'il I; received the Ming embassies', '伊斯玛仪一世之子；接待明朝使节'),
    ('R009622', 'Al-Mansur Abdallah', '曼苏尔·阿卜杜拉', 1424, 1427, SU, MO, X, X, 'son of Ahmad', '艾哈迈德之子'),
    ('R009623', 'Al-Ashraf Isma\'il II', '阿什拉夫·伊斯玛仪二世', 1427, 1428, SU, MO, X, X, 'son of Abdallah', '阿卜杜拉之子'),
    ('R009624', 'Al-Zahir Yahya', '扎希尔·叶海亚', 1428, 1439, SU, MO, X, X, 'son of Isma\'il II', '伊斯玛仪二世之子'),
    ('R009625', 'Al-Ashraf Isma\'il III', '阿什拉夫·伊斯玛仪三世', 1439, 1442, SU, MO, X, X, 'son of Yahya', '叶海亚之子'),
    ('R009626', 'Al-Muzaffar Yusuf II', '穆扎法尔·优素福二世', 1442, 1454, SU, MO, X, X, 'son of Umar b. Yahya; contested by rival claimants (Bosworth 845–58/1442–54)', '欧麦尔·本·叶海亚之子；有对立继承者相争（博斯沃思：伊历845—858年／1442—1454年）'),
    (None, 'Al-Mas\'ud Abu\'l-Qasim', '马苏德·阿布·卡西姆', 1443, 1454, SU, RC, C_, X, 'rival sultan, called the last sultan; gave up the throne and withdrew to Mecca (1454)', '对立苏丹，被称为末代苏丹；让位并退往麦加（1454年）', 'disputed')],
   'enwiki;' + NRASU)

# --- Tahirids (enwiki; Bosworth)
RR(TAH, ('enwiki "Tahirid Sultanate"; Bosworth', '英文维基“塔希尔苏丹国”；博斯沃思'), [
    ('R014393', 'Al-Zafir Amir I', '扎菲尔·阿米尔一世', 1454, 1460, SU, MO, X, X, 'took Aden with his brother Ali (1454); left the royal prerogatives to Ali (1460); killed 1466', '与其弟阿里取亚丁（1454年）；将君权让予阿里（1460年）；1466年战殁'),
    ('R014394', 'Al-Mujahid Ali', '穆贾希德·阿里', 1460, 1478, SU, MO, X, X, 'son of Tahir; sole ruler from 1460 (Bosworth 864/1460)', '塔希尔之子；1460年起独掌（博斯沃思：伊历864年／1460年）'),
    ('R014395', 'Al-Mansur Abd al-Wahhab', '曼苏尔·阿卜杜勒-瓦哈布', 1478, 1489, SU, MO, X, X, 'son of Dawud b. Tahir (Bosworth 883/1478)', '达乌德·本·塔希尔之子（博斯沃思：伊历883年／1478年）'),
    ('R014396', 'Al-Zafir Amir II', '扎菲尔·阿米尔二世', 1489, 1517, SU, MO, X, X, 'son of Abd al-Wahhab; beheaded near San\'a by the Mamluks (15 May 1517)', '阿卜杜勒-瓦哈布之子；于萨那附近为马穆鲁克所斩（1517年5月15日）'),
    (None, 'Ahmad ibn Amir', '艾哈迈德·本·阿米尔', 1517, 1518, SU, MO, X, X, 'son of Amir II; leader against the Mamluks', '阿米尔二世之子；抗马穆鲁克之领袖'),
    (None, 'Amir ibn Abd al-Malik', '阿米尔·本·阿卜杜勒-马利克', 1518, 1519, SU, MO, X, X, 'grandson of Dawud b. Tahir', '达乌德·本·塔希尔之孙'),
    (None, 'Ahmad ibn Muhammad', '艾哈迈德·本·穆罕默德', 1519, 1520, SU, MO, X, X, 'grandson of Amir I', '阿米尔一世之孙'),
    (None, 'Abd al-Malik ibn Muhammad', '阿卜杜勒-马利克·本·穆罕默德', 1520, 1527, SU, MO, X, X, 'grandson of Dawud b. Tahir', '达乌德·本·塔希尔之孙'),
    (None, 'Amir ibn Dawud', '阿米尔·本·达乌德', 1527, 1538, SU, MO, X, X, 'last prince, at Aden; hanged by Süleyman Pasha (3 August 1538)', '末代王子，据亚丁；为苏莱曼帕夏绞杀（1538年8月3日）')],
   'enwiki;' + NTAH)

# --- Nabhanis (D6 a): the six Ibadi imams of the legacy list leave the polity; the kings dated in Kashf al-ghumma (arwiki) are entered
for rid in ('R009025', 'R009026', 'R009027', 'R009028', 'R009029', 'R009030'):
    d.delete_ruler(rid, reason='an Ibadi imam of Oman, not a Nabhani king (enwiki text; Ibn Ruzayq): the later imamate is recorded for B25 (S203 D6 a)', source=W + ';' + AR)
    DROP.add(rid)
RR(NAB, ('arwiki "أسرة بني نبهان" (Kashf al-ghumma); enwiki "Nabhani dynasty"', '阿拉伯文维基“纳卜汉家族”（《忧解集》）；英文维基“纳卜汉王朝”'), [
    ('R009024', 'Muhammad al-Fallah', '穆罕默德·法拉赫', 1154, 1176, ML, MO, C_, C_, 'rose c. 1151 and held power by 1154; lived until 1176 (enwiki text; its table\'s 1406–1435 is an error)', '约1151年崛起，1154年已掌权；1176年仍在世（英文维基正文；其表中1406—1435年有误）', 'disputed'),
    (None, 'Umar ibn Nabhan', '欧麦尔·本·纳卜汉', '', 1276, ML, MO, X, C_, 'resisted Ibn al-Daya\'s siege of Bahla; died 674/1275-76', '抗伊本·达亚围拜赫拉；伊历674年／1275—76年卒', 'disputed'),
    (None, 'Kahlan ibn Umar', '卡赫兰·本·欧麦尔', 1276, '', ML, MO, C_, X, 'reigned during the raid of the "sons of the ra\'is" (675/1277)', '“首领之子”劫掠时在位（伊历675年／1277年）', 'disputed'),
    (None, 'Sultan ibn al-Muhsin', '苏丹·本·穆赫辛', '', 1565, ML, MO, X, X, 'took Nizwa (964/1557); died 12 Rabi II 973/1565', '取奈兹瓦（伊历964年／1557年）；伊历973年4月12日／1565年卒', 'disputed'),
    (None, 'Muzaffar ibn Sultan', '穆扎法尔·本·苏丹', 1565, 1568, ML, MO, X, X, 'eldest son of Sultan; died Muharram 976/1568', '苏丹之长子；伊历976年1月／1568年卒', 'disputed'),
    (None, 'Fallah ibn al-Muhsin', '法拉赫·本·穆赫辛', 1568, 1575, ML, MO, C_, C_, 'took Bahla; reigned seven years; built Maqniyat\'s castle', '取拜赫拉；在位七年；筑马格尼亚特之堡', 'disputed'),
    (None, 'Sulayman ibn Muzaffar', '苏莱曼·本·穆扎法尔', '', 1610, ML, MO, X, X, 'king at twelve; poet; beat the Persians at Sohar; died 1019/1610', '十二岁即位；诗人；败波斯人于苏哈尔；伊历1019年／1610年卒', 'disputed'),
    (None, 'Nabhan ibn Fallah', '纳卜汉·本·法拉赫', '', 1617, ML, MO, X, X, 'held Maqniyat and Yanqul; driven out 12 Safar 1026/1617', '据马格尼亚特与扬古勒；伊历1026年2月12日／1617年被逐', 'disputed')],
   'enwiki;' + AR, cert='disputed')

# --- Uyunids (arwiki list by branch; enwiki "Uyunid Emirate")
LUY = ('arwiki "الدولة العيونية" (list of emirs); enwiki "Uyunid Emirate"', '阿拉伯文维基“乌尤尼王朝”（诸埃米尔列表）；英文维基“乌尤尼酋长国”')
RR(UYU, LUY, [
    ('R008147', 'Abdullah ibn Ali al-Uyuni', '阿卜杜拉·本·阿里·乌尤尼', 1076, 1126, EM, MO, X, X, 'took al-Ahsa from the Qarmatians with Seljuk help (469/1076)', '借塞尔柱之助自卡尔马特派手中取哈萨（伊历469年／1076年）'),
    ('R008148', 'Muhammad ibn al-Fadl', '穆罕默德·本·法德勒', 1126, 1143, EM, MO, X, X, 'grandson of Abdullah; moved the capital to Qatif; killed by his uncles (1143); the legacy row named his father al-Fadl, who died in 1126', '阿卜杜拉之孙；迁都卡提夫；为其诸叔所杀（1143年）；旧行误作其父法德勒（卒于1126年）'),
    (None, 'Ali ibn Abdullah', '阿里·本·阿卜杜拉', 1143, '', EM, MO, X, X, 'emir at al-Ahsa after the split', '分裂后之哈萨埃米尔'),
    (None, 'Shukr ibn Ali', '舒克尔·本·阿里', '', 1160, EM, MO, X, X, 'emir at al-Ahsa', '哈萨埃米尔'),
    (None, 'Muhammad ibn Mansur', '穆罕默德·本·曼苏尔', 1160, 1184, EM, MO, X, X, 'emir at al-Ahsa', '哈萨埃米尔'),
    (None, 'Ghurayr ibn al-Fadl', '古赖尔·本·法德勒', 1143, 1144, EM, RC, X, X, 'ruled Qatif after his brother\'s death', '其兄卒后统治卡提夫'),
    (None, 'Al-Hasan ibn Abdullah', '哈桑·本·阿卜杜拉', 1144, 1154, EM, RC, X, X, 'ruled Awal and Qatif', '统治阿瓦勒与卡提夫'),
    (None, 'Ghurayr ibn Mansur', '古赖尔·本·曼苏尔', 1154, 1160, EM, RC, X, X, 'ruled Qatif', '统治卡提夫'),
    (None, 'Hajras ibn Muhammad', '哈杰拉斯·本·穆罕默德', 1160, 1161, EM, RC, X, X, 'ruled Qatif', '统治卡提夫'),
    (None, 'Shukr ibn al-Hasan', '舒克尔·本·哈桑', 1161, 1179, EM, RC, X, X, 'ruled Qatif', '统治卡提夫'),
    (None, 'Al-Zir ibn al-Hasan', '齐尔·本·哈桑', 1179, 1181, EM, RC, X, X, 'ruled Qatif (after his brother Ali, 1179)', '统治卡提夫（继其兄阿里，1179年）'),
    (None, 'Al-Hasan ibn Shukr', '哈桑·本·舒克尔', 1181, 1184, EM, RC, X, X, 'ruled Qatif; killed by Abdullah b. Mansur (1184)', '统治卡提夫；为阿卜杜拉·本·曼苏尔所杀（1184年）'),
    (None, 'Shukr ibn Mansur', '舒克尔·本·曼苏尔', 1184, 1202, EM, MO, X, X, 'reunited al-Ahsa, Qatif and Awal', '重新统一哈萨、卡提夫与阿瓦勒'),
    ('R008149', 'Muhammad ibn Ahmad', '穆罕默德·本·艾哈迈德', 1202, 1208, EM, MO, X, X, 'Ibn Abi\'l-Husayn; guarded the pilgrim road for the caliph al-Nasir; murdered 605/1208 (enwiki: united Qatif and al-Ahsa 587–605/1191–1208)', '伊本·阿比·侯赛因；为哈里发纳西尔守朝觐之路；伊历605年／1208年遇害（英文维基：伊历587—605年／1191—1208年统一卡提夫与哈萨）'),
    (None, 'Muhammad ibn Majid', '穆罕默德·本·马吉德', 1208, 1218, EM, MO, X, X, 'emir at al-Ahsa after the second split', '再度分裂后之哈萨埃米尔'),
    (None, 'Mas\'ud ibn Muhammad', '马苏德·本·穆罕默德', 1218, '', EM, MO, X, X, 'emir at al-Ahsa until the Usfurids took it', '哈萨埃米尔，至乌斯富尔家取之'),
    (None, 'Ghurayr ibn al-Hasan', '古赖尔·本·哈桑', 1208, 1209, EM, RC, X, X, 'ruled Qatif and Awal', '统治卡提夫与阿瓦勒'),
    (None, 'Al-Fadl ibn Muhammad', '法德勒·本·穆罕默德', 1209, 1219, EM, RC, X, X, 'ruled Qatif and Awal; paid dues to Kish', '统治卡提夫与阿瓦勒；向基什纳款'),
    (None, 'Muqaddam ibn Majid', '穆加达姆·本·马吉德', 1219, 1223, EM, RC, X, X, 'ruled Qatif and Awal', '统治卡提夫与阿瓦勒'),
    ('R008151', 'Muhammad ibn Mas\'ud', '穆罕默德·本·马苏德', 1226, 1229, EM, MO, X, X, 'ruled Qatif (arwiki 623–626/1226–1229); the enwiki infobox names him the last emir (1238)', '统治卡提夫（阿拉伯文维基：伊历623—626年／1226—1229年）；英文维基信息框称其为末代埃米尔（1238年）'),
    (None, 'Mansur ibn Ali', '曼苏尔·本·阿里', 1229, 1233, EM, MO, X, X, 'ruled Qatif, then Awal', '统治卡提夫，后统治阿瓦勒'),
    (None, 'Muhammad ibn Muhammad', '穆罕默德·本·穆罕默德', 1230, 1238, EM, MO, X, X, 'left Qatif for Awal (1232); killed by the Salghurid atabeg Abu Bakr (636/1238)', '离卡提夫赴阿瓦勒（1232年）；为萨鲁尔阿塔贝格阿布·伯克尔所杀（伊历636年／1238年）')],
   'enwiki;' + AR, cert='disputed')
row_ = row('R008150')
d.delete_ruler('R008150', reason='"Ahmad ibn Muhammad 1202–1208" is not in the arwiki list or the enwiki text (Muhammad b. Ahmad ruled then): a garbled legacy row', source=W + ';' + AR)
DROP.add('R008150')

# --- Usfurids (no list; the rulers named in arwiki and Kurnaz)
RR(USF, ('arwiki "الدولة العصفورية"; Kurnaz 2024', '阿拉伯文维基“乌斯富尔王朝”；库尔纳兹2024年'), [
    (None, 'Usfur ibn Rashid', '乌斯富尔·本·拉希德', 1223, '', EM, MO, C_, X, 'founder; took al-Ahsa (c. 620/1223) and Qatif (c. 630/1232)', '创立者；取哈萨（约伊历620年／1223年）与卡提夫（约伊历630年／1232年）'),
    (None, 'Majid al-Usfuri', '马吉德·乌斯富里', 1347, '', SHK, MO, C_, X, 'shaykh at Qatif in the struggles with Hormuz\'s princes (after 748/1347); handed Awal\'s leaders to Turanshah of Hormuz', '与霍尔木兹诸王子相争时之卡提夫谢赫（伊历748年／1347年后）；将阿瓦勒首领交予霍尔木兹之图兰沙')],
   'enwiki;' + AR + ';' + KURN, cert='disputed')

# --- Jarwanids (Kurnaz 2024 after Ibn Hajar)
RR(JAR, ('Kurnaz 2024 (after Ibn Hajar); arwiki "الإمارة الجروانية"', '库尔纳兹2024年（据伊本·哈杰尔）；阿拉伯文维基“贾尔万酋长国”'), [
    (None, 'Jarwan ibn Nasir', '贾尔万·本·纳赛尔', 1392, '', EM, MO, C_, X, 'founder; took al-Ahsa from the Usfurids', '创立者；自乌斯富尔家手中取哈萨'),
    (None, 'Nasir ibn Jarwan', '纳赛尔·本·贾尔万', '', 1417, EM, MO, X, C_, 'son of Jarwan', '贾尔万之子'),
    (None, 'Ibrahim ibn Nasir', '易卜拉欣·本·纳赛尔', '', 1417, EM, MO, X, X, 'still ruling in 820/1417 (Ibn Hajar); killed by Sayf b. Zamil', '伊历820年／1417年仍在位（伊本·哈杰尔）；为赛夫·本·扎米勒所杀')],
   'enwiki;' + AR + ';' + KURN, cert='disputed')

# --- Jabrids (arwiki list)
RR(JAB, ('arwiki "الدولة الجبرية" (list of rulers)', '阿拉伯文维基“贾布尔王朝”（统治者列表）'), [
    ('R014018', 'Zamil ibn Husayn', '扎米勒·本·侯赛因', 1417, 1465, SHK, MO, X, X, 'shaykh at al-Ahsa (820–870/1417–1465)', '哈萨之谢赫（伊历820—870年／1417—1465年）'),
    (None, 'Sayf ibn Zamil', '赛夫·本·扎米勒', 1465, 1470, EM, MO, X, X, 'took al-Ahsa from the Jarwanids (1417) and Qatif (1439)', '自贾尔万家手中取哈萨（1417年）与卡提夫（1439年）'),
    ('R014019', 'Ajwad ibn Zamil', '艾杰沃德·本·扎米勒', 1470, 1497, SU, MO, X, X, '"king of al-Ahsa and Qatif" (al-Sakhawi); d. 1496/97', '“哈萨与卡提夫之王”（萨哈维）；1496/97年卒'),
    (None, 'Muhammad ibn Ajwad', '穆罕默德·本·艾杰沃德', 1497, 1511, SU, MO, X, X, 'son of Ajwad', '艾杰沃德之子'),
    (None, 'Salih ibn Sayf', '萨利赫·本·赛夫', 1511, 1516, SU, MO, X, X, 'grandson of Zamil', '扎米勒之孙'),
    ('R014020', 'Muqrin ibn Zamil', '穆格林·本·扎米勒', 1516, 1521, SU, MO, X, X, 'fell against the Portuguese at Bahrain (20 July 1521)', '抗葡萄牙人战殁于巴林（1521年7月20日）'),
    (None, 'Ali ibn Ajwad', '阿里·本·艾杰沃德', 1521, 1521, SU, MO, X, X, 'brief reign (927/1521)', '短暂统治（伊历927年／1521年）'),
    (None, 'Nasir ibn Muhammad', '纳赛尔·本·穆罕默德', 1521, 1524, SU, MO, X, X, 'grandson of Ajwad', '艾杰沃德之孙'),
    (None, 'Qatan ibn Ali', '盖坦·本·阿里', 1524, 1525, SU, MO, X, X, 'of the line of Hilal b. Zamil', '出自希拉勒·本·扎米勒一系'),
    (None, 'Ali ibn Qatan', '阿里·本·盖坦', 1525, 1525, SU, MO, X, X, 'brief reign (931/1525)', '短暂统治（伊历931年／1525年）'),
    ('R014021', 'Ghusayb ibn Zamil', '古赛卜·本·扎米勒', 1525, 1526, SU, MO, X, X, 'last ruler at al-Ahsa, taken by the Muntafiq (932/1526)', '哈萨末代统治者，此地为蒙塔菲克部所取（伊历932年／1526年）')],
   'enwiki;' + AR)

# --- Zaydi imamate (enwiki "Imams of Yemen" and the imams' articles; Bosworth for the interregnum leaders)
LZ = ('enwiki "Imams of Yemen" and the imams\' articles; Bosworth', '英文维基“也门伊玛目”及诸伊玛目条目；博斯沃思')
RR(ZYD, LZ, [
    (None, "Al-Hadi ila'l-Haqq Yahya", '哈迪·伊拉·哈克·叶海亚', 897, 911, IM, MO, X, X, 'founder; d. 18 August 911 at Sa\'da', '创立者；911年8月18日卒于萨达'),
    (None, 'Al-Murtada Muhammad', '穆尔塔达·穆罕默德', 911, 912, IM, MO, X, X, 'son of al-Hadi; abdicated 912, d. 922', '哈迪之子；912年退位，922年卒'),
    (None, 'An-Nasir Ahmad', '纳西尔·艾哈迈德', 913, 934, IM, MO, X, X, 'son of al-Hadi; fought the Fatimid partisans; d. 5 June 934', '哈迪之子；与法蒂玛派交战；934年6月5日卒'),
    (None, 'Al-Muntakhab al-Hasan', '蒙塔哈卜·哈桑', 934, 936, IM, RC, X, X, 'son of an-Nasir, not counted by the later Zaydi lists', '纳西尔之子，后世栽德派名录不计'),
    (None, 'Al-Mukhtar al-Qasim', '穆赫塔尔·卡西姆', 936, 956, IM, RC, X, X, 'son of an-Nasir, at Sa\'da; took San\'a and was murdered (956)', '纳西尔之子，据萨达；取萨那后遇害（956年）'),
    (None, 'Al-Mansur Yahya', '曼苏尔·叶海亚', 934, 976, IM, MO, X, X, 'son of an-Nasir, counted as imam 934–976', '纳西尔之子，计为934—976年之伊玛目'),
    (None, "Ad-Da'i Yusuf", '达伊·优素福', 977, 999, IM, MO, X, X, 'son of al-Mansur Yahya; prince in San\'a (978); Bosworth dates his imamate from 358/968', '曼苏尔·叶海亚之子；萨那之君（978年）；博斯沃思以伊历358年／968年为其始'),
    (None, "Al-Mansur al-Qasim al-Iyani", '曼苏尔·卡西姆·伊亚尼', 999, 1002, IM, MO, X, X, 'from Tarj; ruled Sa\'da and the highland; d. 1003', '出自塔尔吉；统治萨达与高地；1003年卒'),
    (None, "Ad-Da'i Yusuf", '达伊·优素福', 1002, 1012, IM, MO, X, X, 'second term, contested by al-Mahdi al-Husayn; d. 12 September 1012', '第二任，与马赫迪·侯赛因相争；1012年9月12日卒'),
    (None, 'Al-Mahdi al-Husayn', '马赫迪·侯赛因', 1003, 1013, IM, RC, X, X, 'son of al-Qasim al-Iyani; sole ruler from 1012; killed near Dhu Bin (1013)', '卡西姆·伊亚尼之子；1012年起独掌；殁于杜宾附近（1013年）'),
    (None, "Ja'far ibn al-Qasim", '贾法尔·本·卡西姆', 1013, 1027, AM, MO, C_, C_, 'brother of al-Mahdi al-Husayn, emir of Sa\'da for periods; Bosworth lists him from 413/1022', '马赫迪·侯赛因之弟，时为萨达埃米尔；博斯沃思列其自伊历413年／1022年', 'disputed'),
    (None, "Al-Mu'id li-Din Allah", '穆伊德·李·丁·安拉', 1027, 1030, IM, MO, X, X, 'pretender of obscure origin; held San\'a; killed 1030', '出身不明之自立者；据萨那；1030年遇害'),
    (None, 'Abu Hashim al-Hasan', '阿布·哈希姆·哈桑', 1031, 1040, IM, MO, X, X, 'held San\'a 1031–1037, then Sa\'da; d. 1040', '1031—1037年据萨那，后据萨达；1040年卒'),
    (None, "Abu'l-Fath an-Nasir ad-Daylami", '阿布·法特赫·纳西尔·德莱米', 1040, 1053, IM, MO, C_, X, 'came from Daylam (c. 1038); took Sa\'da and San\'a (1046); killed at Najd al-Jah (1053)', '来自德莱木（约1038年）；取萨达与萨那（1046年）；殁于纳季德贾赫（1053年）'),
    (None, 'Al-Muhtasib al-Mujahid Hamza', '穆赫塔西卜·穆贾希德·哈姆扎', 1060, 1067, IM, MO, X, X, 'son of Abu Hashim; imam muhtasib; killed by the Sulayhids (2 November 1067; Bosworth d. 458/1066)', '阿布·哈希姆之子；护教伊玛目；为苏莱希朝所杀（1067年11月2日；博斯沃思作伊历458年／1066年卒）'),
    (None, "Al-Fadil ibn Ja'far", '法迪勒·本·贾法尔', 1067, '', AM, MO, X, X, 'listed by Bosworth among the Zaydi leaders (458/1067); not counted as imam by the Zaydi lists', '博斯沃思列为栽德派领袖（伊历458年／1067年）；栽德派名录不计为伊玛目', 'disputed'),
    (None, "Muhammad ibn Ja'far", '穆罕默德·本·贾法尔', '', 1085, AM, MO, X, X, 'listed by Bosworth (d. 478/1085)', '博斯沃思列之（伊历478年／1085年卒）', 'disputed'),
    (None, 'Abu Talib Yahya ibn Muhammad', '阿布·塔利布·叶海亚·本·穆罕默德', 1117, '', AM, MO, X, X, 'listed by Bosworth (511/1117)', '博斯沃思列之（伊历511年／1117年）', 'disputed'),
    (None, 'Ali ibn Zayd', '阿里·本·宰德', 1137, 1138, AM, MO, X, X, 'listed by Bosworth (531/1137)', '博斯沃思列之（伊历531年／1137年）', 'disputed'),
    (None, 'Al-Mutawakkil Ahmad ibn Sulayman', '穆塔瓦基勒·艾哈迈德·本·苏莱曼', 1138, 1171, IM, MO, X, X, 'revived the imamate at Sa\'da, Najran and Jawf; attacked San\'a (1150)', '于萨达、纳季兰与焦夫复兴伊玛目位；攻萨那（1150年）'),
    (None, 'Al-Mansur Abdallah', '曼苏尔·阿卜杜拉', 1187, 1217, IM, MO, X, X, 'of the Hamzite sharifs; proclaimed 1187, renewed 1197; fought the Ayyubids', '出自哈姆扎系谢里夫；1187年宣立，1197年再宣；抗阿尤布家'),
    (None, 'Al-Hadi Yahya ibn Muhsin', '哈迪·叶海亚·本·穆赫辛', 1217, 1239, IM, MO, X, X, 'Najm al-Din; accepted at Sa\'da', '纳吉姆丁；为萨达所奉'),
    (None, 'An-Nasir Muhammad ibn Abdallah', '纳西尔·穆罕默德·本·阿卜杜拉', 1217, 1226, IM, RC, X, X, 'son of al-Mansur Abdallah, imam muhtasib in the south; d. 1226', '曼苏尔·阿卜杜拉之子，南方之护教伊玛目；1226年卒'),
    (None, 'Al-Mahdi Ahmad ibn al-Husayn', '马赫迪·艾哈迈德·本·侯赛因', 1248, 1258, IM, MO, X, X, 'proclaimed at Thula; took Sa\'da and San\'a (1250); killed at Shuwaba (1258)', '于图拉宣立；取萨达与萨那（1250年）；殁于舒瓦巴（1258年）'),
    (None, 'Al-Hasan ibn Wahhas', '哈桑·本·瓦哈斯', 1258, 1260, IM, MO, X, X, 'Hamzite; d. 1285', '哈姆扎系；1285年卒'),
    (None, 'Yahya ibn Muhammad as-Siraji', '叶海亚·本·穆罕默德·西拉吉', 1261, 1262, IM, MO, X, X, 'blinded by the Rasulid governor of San\'a (1262)', '为萨那之拉苏勒总督刺瞎（1262年）'),
    (None, 'Al-Mansur al-Hasan', '曼苏尔·哈桑', 1262, 1271, IM, MO, X, X, 'held Sa\'da against the Rasulids; d. 1271', '据萨达以抗拉苏勒朝；1271年卒'),
    (None, 'Al-Mahdi Ibrahim', '马赫迪·易卜拉欣', 1272, 1276, IM, MO, X, X, 'captured by the Rasulid sultan (1276); d. in captivity 1284', '为拉苏勒苏丹所擒（1276年）；1284年卒于囚中'),
    (None, 'Al-Mutawakkil al-Mutahhar ibn Yahya', '穆塔瓦基勒·穆塔哈尔·本·叶海亚', 1276, 1298, IM, MO, X, X, 'fought al-Muzaffar Yusuf; d. 23 June 1298', '与穆扎法尔·优素福交战；1298年6月23日卒'),
    (None, 'Al-Mahdi Muhammad ibn al-Mutahhar', '马赫迪·穆罕默德·本·穆塔哈尔', 1298, 1328, IM, MO, X, X, 'counted from 1298 or 1301; beat the Rasulids (1311)', '自1298年或1301年计；败拉苏勒朝（1311年）'),
    (None, "Al-Mu'ayyad Yahya ibn Hamza", '穆艾亚德·叶海亚·本·哈姆扎', 1328, 1346, IM, MO, X, X, 'held San\'a; scholar (al-Intisar)', '据萨那；学者（《胜利》）'),
    (None, 'An-Nasir Ali ibn Salah', '纳西尔·阿里·本·萨拉赫', 1328, 1329, IM, RC, X, X, 'rival claimant at As Sudah', '于苏达之对立伊玛目'),
    (None, 'Ahmad ibn Ali al-Fathi', '艾哈迈德·本·阿里·法西', 1329, 1349, IM, RC, X, X, 'ad-Da\'i; rival claimant in Sufian', '达伊；苏菲扬之对立伊玛目'),
    (None, 'Al-Wathiq al-Mutahhar', '瓦西格·穆塔哈尔', 1349, 1349, IM, MO, X, X, 'briefly succeeded and seized San\'a; stepped down', '短暂继位并夺萨那；旋即让位'),
    (None, 'Al-Mahdi Ali ibn Muhammad', '马赫迪·阿里·本·穆罕默德', 1349, 1372, IM, MO, X, X, 'from Thula; Sa\'da and Dhamar', '出自图拉；据萨达与扎马尔'),
    (None, 'An-Nasir Muhammad Salah al-Din', '纳西尔·穆罕默德·萨拉赫丁', 1372, 1391, IM, MO, X, X, 'son of al-Mahdi Ali; took San\'a; d. 2 November 1391', '马赫迪·阿里之子；取萨那；1391年11月2日卒'),
    (None, 'Al-Mansur Ali ibn Salah al-Din', '曼苏尔·阿里·本·萨拉赫丁', 1391, 1436, IM, MO, X, X, 'd. of the plague (14 February 1436)', '死于瘟疫（1436年2月14日）'),
    (None, 'Al-Mahdi Ahmad ibn Yahya', '马赫迪·艾哈迈德·本·叶海亚', 1391, 1392, IM, RC, X, X, 'Ibn al-Murtada, the encyclopedist; imprisoned 1392', '伊本·穆尔塔达，百科学者；1392年被囚'),
    (None, 'Al-Hadi Ali ibn al-Mu\'ayyad', '哈迪·阿里·本·穆艾亚德', 1393, 1432, IM, RC, X, X, 'counter-imam in the north', '北方之对立伊玛目'),
    (None, 'Al-Mansur an-Nasir', '曼苏尔·纳西尔', 1436, 1462, IM, MO, X, X, 'dominant claimant after 1436; d. in prison at Kawkaban (1462)', '1436年后占优之伊玛目；1462年卒于考卡班狱中'),
    (None, 'Al-Mahdi Salah al-Din', '马赫迪·萨拉赫丁', 1436, 1445, IM, RC, X, X, 'd. in al-Mansur an-Nasir\'s prison (1445)', '卒于曼苏尔·纳西尔之狱（1445年）'),
    (None, 'Al-Mutawakkil al-Mutahhar ibn Muhammad', '穆塔瓦基勒·穆塔哈尔·本·穆罕默德', 1436, 1474, IM, RC, X, X, 'rival from 1436; held San\'a until the Tahirids took it (1462); d. at Dhamar 1474', '1436年起之对立伊玛目；据萨那至塔希尔家取之（1462年）；1474年卒于扎马尔'),
    (None, "Al-Mu'ayyad Muhammad", '穆艾亚德·穆罕默德', 1462, 1503, IM, MO, X, X, 'son of al-Mansur an-Nasir; lord of San\'a from 1464; d. 25 February 1503', '曼苏尔·纳西尔之子；1464年起为萨那之主；1503年2月25日卒'),
    (None, 'An-Nasir Muhammad ibn Yusuf', '纳西尔·穆罕默德·本·优素福', 1474, 1488, IM, RC, X, X, 'proclaimed at Thula', '于图拉宣立'),
    (None, 'Al-Hadi Izz al-Din', '哈迪·伊兹丁', 1474, 1495, IM, RC, X, X, 'accepted at Sa\'da', '为萨达所奉'),
    (None, 'Al-Mansur Muhammad al-Washali', '曼苏尔·穆罕默德·瓦沙利', 1475, 1504, IM, RC, X, X, 'captured and poisoned by the Tahirid Amir II (1504)', '为塔希尔之阿米尔二世所擒并毒杀（1504年）'),
    (None, 'An-Nasir al-Hasan ibn Izz al-Din', '纳西尔·哈桑·本·伊兹丁', 1495, 1523, IM, RC, X, X, 'limited authority in the north', '于北方权力有限'),
    (None, 'Al-Mutawakkil Yahya Sharaf al-Din', '穆塔瓦基勒·叶海亚·谢拉夫丁', 1506, 1547, IM, MO, X, X, 'took San\'a (1517), Taizz (1534); power passed to al-Mutahhar (1547); imam until his death (1555)', '取萨那（1517年）、塔伊兹（1534年）；1547年权归穆塔哈尔；至其卒（1555年）仍为伊玛目'),
    (None, 'Al-Mutahhar ibn Yahya Sharaf al-Din', '穆塔哈尔·本·叶海亚·谢拉夫丁', 1547, 1572, IM, MO, X, X, 'Ottoman sancakbey (1552); led the rising of 1566; truce with Sinan Pasha; d. 9 November 1572', '奥斯曼桑贾克贝伊（1552年）；领导1566年起事；与思南帕夏停战；1572年11月9日卒')],
   'enwiki;' + NRAS)

# --- Sulaymanids
RR(SLM, ('enwiki "Sulaymanids"', '英文维基“苏莱曼家”'), [
    (None, 'Hamza ibn Wahhas', '哈姆扎·本·瓦哈斯', 1069, 1093, AM, MO, C_, X, 'held Mecca 1058–1062 (enwiki "Hamzah ibn Wahas"); driven out, settled in the Mikhlaf; d. 486/1093', '1058—1062年据麦加（英文维基“哈姆扎·本·瓦哈斯”）；被逐，居于苏莱曼区；伊历486年／1093年卒'),
    (None, 'Ghanim ibn Yahya', '加尼姆·本·叶海亚', 1117, '', AM, MO, C_, X, 'grandson of Hamza; intervened among the Zaydis (1117) and at Zabid (c. 1132)', '哈姆扎之孙；干预栽德派（1117年）与宰比德（约1132年）'),
    (None, 'Wahhas ibn Ghanim', '瓦哈斯·本·加尼姆', '', 1164, AM, MO, X, X, 'fell in battle against Abd al-Nabi (1164)', '与阿卜杜·纳比交战殁（1164年）')],
   'enwiki', cert='disputed')

# --- Hamdanids of Yemen (Bosworth; enwiki)
RR(HMD, ('enwiki "Hamdanids (Yemen)"; Bosworth', '英文维基“哈姆丹家（也门）”；博斯沃思'), [
    (None, 'Hatim ibn al-Ghashim al-Mughallasi', '哈蒂姆·本·加希姆·穆加拉西', 1099, 1109, SU, MO, X, X, 'took San\'a after Saba\' b. Ahmad\'s death; title sultan', '萨巴·本·艾哈迈德卒后取萨那；称苏丹'),
    (None, 'Abdallah ibn Hatim', '阿卜杜拉·本·哈蒂姆', 1109, 1111, SU, MO, X, X, 'poisoned 1111', '1111年被毒杀'),
    (None, "Ma'n ibn Hatim", '马恩·本·哈蒂姆', 1111, 1116, SU, MO, X, X, 'deposed by the qadi Ahmad b. Imran (1116)', '为法官艾哈迈德·本·伊姆兰所废（1116年）'),
    (None, 'Hisham ibn al-Qubayb', '希沙姆·本·古巴伊卜', 1116, 1124, SU, MO, X, X, 'the Banu\'l-Qubayb line', '古巴伊卜一系'),
    (None, 'Al-Humas ibn al-Qubayb', '胡马斯·本·古巴伊卜', 1124, 1132, SU, MO, X, X, 'brother of Hisham', '希沙姆之弟'),
    (None, 'Hatim ibn al-Humas', '哈蒂姆·本·胡马斯', 1132, 1139, SU, MO, X, X, 'his sons quarrelled after his death', '其卒后诸子相争'),
    (None, 'Hamid al-Dawla Hatim ibn Ahmad', '哈米德·道莱·哈蒂姆·本·艾哈迈德', 1139, 1161, SU, MO, X, X, 'raised by the Hamdani horsemen; held San\'a against the Zaydi imam', '为哈姆丹骑兵所立；守萨那以抗栽德派伊玛目'),
    (None, 'Al-Wahid Ali ibn Hatim', '瓦希德·阿里·本·哈蒂姆', 1161, 1174, SU, MO, X, X, 'beat the Mahdids (1173); fled before Turan-Shah (1174); submitted to the Zaydi imam (1197)', '败马赫迪家（1173年）；于图兰沙前出走（1174年）；归附栽德派伊玛目（1197年）')],
   'enwiki;' + NHAM)

# --- Mahdids (Bosworth; enwiki)
RR(MHD, ('enwiki "Mahdids"; Bosworth', '英文维基“马赫迪家”；博斯沃思'), [
    (None, 'Ali ibn Mahdi', '阿里·本·马赫迪', 1159, 1159, EM, MO, X, X, 'preached from 1137; entered Zabid and died the same year', '1137年起传教；入宰比德，同年卒'),
    (None, 'Mahdi ibn Ali', '马赫迪·本·阿里', 1159, 1163, EM, MO, X, X, 'perhaps jointly with Abd al-Nabi; d. 1163', '或与阿卜杜·纳比共治；1163年卒'),
    (None, 'Abd al-Nabi ibn Ali', '阿卜杜·纳比·本·阿里', 1163, 1174, EM, MO, X, X, 'taken at Zabid (1174); executed (1176)', '于宰比德被擒（1174年）；被处死（1176年）')],
   'enwiki;' + NMAH)

# --- Sharifate of Mecca (enwiki "Sharif of Mecca" list and the emirs' articles; one row per emir and reign group, with interruptions noted)
LM = ('enwiki "Sharif of Mecca" (list) and the emirs\' articles', '英文维基“麦加谢里夫”（列表）及诸埃米尔条目')
WI = 'with interruptions'
RR(MEC, LM, [
    (None, "Ja'far ibn Muhammad al-Hasani", '贾法尔·本·穆罕默德·哈萨尼', 967, 980, SH, MO, C_, C_, 'first Musawid emir; took Mecca 356–358/967–969 (al-Fasi); the khutba for the Fatimids (969)', '穆萨系首位埃米尔；伊历356—358年／967—969年取麦加（法西）；为法蒂玛朝诵呼图白（969年）', 'disputed'),
    (None, "Isa ibn Ja'far", '伊萨·本·贾法尔', 980, 994, SH, MO, C_, X, 'emir in 366/976-77 (Ibn Khaldun); d. 384/994-95', '伊历366年／976—77年为埃米尔（伊本·赫勒敦）；伊历384年／994—95年卒'),
    (None, "Abu'l-Futuh al-Hasan ibn Ja'far", '阿布·富图赫·哈桑·本·贾法尔', 994, 1012, SH, MO, X, X, 'proclaimed anti-caliph at Ramla (1010); returned to Fatimid allegiance', '于拉姆拉被拥为对立哈里发（1010年）；复归法蒂玛朝'),
    (None, 'Abu Tayyib Dawud ibn Abd al-Rahman', '阿布·塔伊卜·达乌德·本·阿卜杜·拉赫曼', 1012, 1039, SH, MO, X, X, 'Sulaymani sharif (enwiki article); the Musawid articles keep Abu\'l-Futuh and Shukr in office (*disputed*)', '苏莱曼系谢里夫（英文维基条目）；穆萨系诸条目则谓阿布·富图赫与舒克尔在位（存疑）', 'disputed'),
    (None, "Shukr ibn Abi'l-Futuh", '舒克尔·本·阿比·富图赫', 1039, 1061, SH, MO, X, X, 'last Musawid; also took Medina; d. Ramadan 453/1061', '穆萨系末代；亦取麦地那；伊历453年9月／1061年卒'),
    (None, 'Hamza ibn Wahhas', '哈姆扎·本·瓦哈斯', 1061, 1063, SH, MO, X, X, 'Sulaymani sharif who held Mecca from 451/1058 (enwiki) until the Sulayhid Ali\'s intervention', '苏莱曼系谢里夫，自伊历451年／1058年据麦加（英文维基），至苏莱希之阿里干预'),
    (None, "Abu Hashim Muhammad ibn Ja'far", '阿布·哈希姆·穆罕默德·本·贾法尔', 1063, 1094, SH, MO, X, X, 'first of the Hawashim, appointed by Ali al-Sulayhi; khutba for the Abbasids 1071–1075', '哈瓦希姆家首位，由阿里·苏莱希任命；1071—1075年为阿拔斯朝诵呼图白'),
    (None, 'Qasim ibn Abi Hashim', '卡西姆·本·阿比·哈希姆', 1094, 1124, SH, MO, X, X, 'd. 517 or 518/1123-24', '伊历517或518年／1123—24年卒'),
    (None, 'Fulayta ibn Qasim', '富莱塔·本·卡西姆', 1124, 1133, SH, MO, X, X, 'd. Sha\'ban 527/1133', '伊历527年8月／1133年卒'),
    (None, 'Hashim ibn Fulayta', '哈希姆·本·富莱塔', 1133, 1155, SH, MO, X, X, 'd. 549/1155', '伊历549年／1155年卒'),
    (None, 'Qasim ibn Hashim', '卡西姆·本·哈希姆', 1155, 1161, SH, MO, X, X, 'briefly again in 1162', '1162年短暂复位'),
    (None, 'Isa ibn Fulayta', '伊萨·本·富莱塔', 1161, 1175, SH, MO, X, X, 'd. 5 March 1175', '1175年3月5日卒'),
    (None, "Da'ud ibn Isa", '达乌德·本·伊萨', 1175, 1192, SH, MO, X, X, 'at least three times in rivalry with his brother Mukaththir; d. 1193', '与其兄弟穆卡斯希尔相争，至少三度在位；1193年卒'),
    (None, 'Mukaththir ibn Isa', '穆卡斯希尔·本·伊萨', 1176, 1201, SH, RC, X, X, 'last of the Hawashim, emir at least three times ' + WI + '; deposed by Qatada', '哈瓦希姆家末代，至少三度为埃米尔；为盖塔达所废'),
    (None, 'Qatada ibn Idris', '盖塔达·本·伊德里斯', 1201, 1220, SH, MO, X, X, 'founder of the Banu Qatada; recognised by the Ayyubids; d. 1220 or 1221', '盖塔达家之创立者；得阿尤布家承认；1220或1221年卒'),
    (None, 'Hasan ibn Qatada', '哈桑·本·盖塔达', 1220, 1222, SH, MO, X, X, 'deposed by the Ayyubid al-Mas\'ud of Yemen (1222)', '为也门阿尤布君主马苏德所废（1222年）'),
    (None, 'Rajih ibn Qatada', '拉吉赫·本·盖塔达', 1232, 1241, SH, MO, X, X, 'several times under Rasulid suzerainty; briefly again in 1254', '在拉苏勒宗主下数度在位；1254年短暂复位'),
    (None, "Abu Sa'd al-Hasan ibn Ali", '阿布·赛义德·哈桑·本·阿里', 1250, 1253, SH, MO, X, X, 'took Mecca from the Rasulid governor (February 1250); killed by Jammaz b. Hasan (1253)', '自拉苏勒总督手中取麦加（1250年2月）；为贾马兹·本·哈桑所杀（1253年）'),
    (None, 'Idris ibn Qatada', '伊德里斯·本·盖塔达', 1254, 1270, SH, MO, X, X, 'co-emir with his grandnephew Abu Numayy, ' + WI, '与其侄孙阿布·努麦伊共为埃米尔，有间断'),
    (None, 'Abu Numayy I', '阿布·努麦伊一世', 1250, 1301, SH, MO, X, X, 'Muhammad b. Abi Sa\'d; ' + WI + ' (Jammaz b. Shihah of Medina held Mecca 1271 and 1288); khutba for Baybars (1269)', '穆罕默德·本·阿比·赛义德；有间断（麦地那之贾马兹·本·希哈赫于1271与1288年据麦加）；为拜巴尔斯诵呼图白（1269年）'),
    (None, 'Humaydah ibn Abi Numayy', '胡迈达·本·阿比·努麦伊', 1301, 1318, SH, MO, X, X, 'four times, with Rumaythah; killed 1320', '四度在位，与鲁迈萨共治；1320年遇害'),
    (None, 'Rumaythah ibn Abi Numayy', '鲁迈萨·本·阿比·努麦伊', 1301, 1345, SH, MO, X, X, 'seven times between 1301 and 1345', '1301至1345年间七度在位'),
    (None, "Abu'l-Ghayth ibn Abi Numayy", '阿布·盖斯·本·阿比·努麦伊', 1302, 1314, SH, MO, X, X, 'installed by the Mamluk emir Baybars al-Jashnakir (1302–1305), again 1314', '为马穆鲁克埃米尔拜巴尔斯·贾什纳基尔所立（1302—1305年），1314年复位'),
    (None, 'Utayfah ibn Abi Numayy', '欧泰法·本·阿比·努麦伊', 1302, 1337, SH, MO, X, X, '1302–1305, 1319–1331 and briefly in the 1330s; d. in Egypt 1342-43', '1302—1305年、1319—1331年及1330年代短暂在位；1342—43年卒于埃及'),
    (None, 'Ajlan ibn Rumaythah', '阿杰兰·本·鲁迈萨', 1345, 1372, SH, MO, X, X, 'appointed by the Mamluk sultan (15 October 1345); ' + WI, '由马穆鲁克苏丹任命（1345年10月15日）；有间断'),
    (None, 'Thaqabah ibn Rumaythah', '萨盖拜·本·鲁迈萨', 1344, 1361, SH, MO, X, X, 'six times between 1344 and 1361', '1344至1361年间六度在位'),
    (None, 'Ahmad ibn Ajlan', '艾哈迈德·本·阿杰兰', 1361, 1386, SH, MO, X, X, 'co-emir with his father, then alone', '与其父共为埃米尔，后独掌'),
    (None, 'Muhammad ibn Ahmad ibn Ajlan', '穆罕默德·本·艾哈迈德·本·阿杰兰', 1386, 1386, SH, MO, X, X, 'co-emir from 1378/79, alone for a few months in 1386', '1378/79年起共为埃米尔，1386年独掌数月'),
    (None, 'Inan ibn Mughamis', '伊南·本·穆加米斯', 1386, '', SH, MO, X, X, 'emir twice, with his cousins as co-emirs; d. in Egypt 1402', '两度为埃米尔，其堂兄弟为共治者；1402年卒于埃及'),
    (None, 'Ali ibn Ajlan', '阿里·本·阿杰兰', 1387, 1395, SH, MO, X, X, 'killed 28 July 1395', '1395年7月28日遇害'),
    (None, 'Muhammad ibn Ajlan', '穆罕默德·本·阿杰兰', 1395, 1396, SH, MO, X, X, 'under Sultan Barquq', '在苏丹拜尔古格之下'),
    (None, 'Hasan ibn Ajlan', '哈桑·本·阿杰兰', 1396, 1425, SH, MO, X, X, WI + '; first vice-sultan of the Hejaz (1408–1416); d. 1426', '有间断；首任汉志副苏丹（1408—1416年）；1426年卒'),
    (None, 'Ali ibn Inan', '阿里·本·伊南', 1423, 1425, SH, RC, X, X, 'appointed against Hasan b. Ajlan\'s sons', '受任以抗哈桑·本·阿杰兰诸子'),
    (None, 'Barakat ibn Hasan', '巴拉卡特·本·哈桑', 1425, 1455, SH, MO, X, X, 'Barakat I; co-emir with his father from 1408; ' + WI + ' (his brothers Ali 1441–1443 and Abu\'l-Qasim 1443–1447); d. 4 August 1455', '巴拉卡特一世；1408年起与其父共为埃米尔；有间断（其兄弟阿里1441—1443年、阿布·卡西姆1443—1447年）；1455年8月4日卒'),
    (None, "Abu'l-Qasim ibn Hasan", '阿布·卡西姆·本·哈桑', 1443, 1447, SH, RC, X, X, 'appointed in place of his brother Ali (February 1443), twice', '受任代其兄弟阿里（1443年2月），两度在位'),
    (None, 'Muhammad ibn Barakat', '穆罕默德·本·巴拉卡特', 1455, 1497, SH, MO, X, X, 'his authority extended over the whole Hejaz; d. 9 September 1497', '其权及于全汉志；1497年9月9日卒'),
    (None, 'Barakat ibn Muhammad', '巴拉卡特·本·穆罕默德', 1497, 1525, SH, MO, X, X, 'Barakat II; co-regent from 1473; ' + WI + ' by his brothers; recognised Selim I (1517)', '巴拉卡特二世；1473年起为共治者；为其兄弟所间断；承认塞利姆一世（1517年）'),
    (None, 'Abu Numayy II', '阿布·努麦伊二世', 1512, 1566, SH, MO, X, X, 'co-ruler with his father (1512–1525) and with his sons; abdicated 1566, d. 1584', '与其父（1512—1525年）及其诸子共治；1566年退位，1584年卒'),
    (None, 'Hasan ibn Abi Numayy', '哈桑·本·阿比·努麦伊', 1566, 1601, SH, MO, X, X, 'co-ruler from 1554; d. November 1601', '1554年起为共治者；1601年11月卒'),
    (None, 'Abd al-Muttalib ibn Hasan', '阿卜杜勒-穆塔利卜·本·哈桑', 1601, 1601, SH, MO, X, X, 'reigned less than a year', '在位不足一年'),
    (None, 'Abu Talib ibn Hasan', '阿布·塔利卜·本·哈桑', 1601, 1603, SH, MO, X, X, 'd. November 1603', '1603年11月卒'),
    (None, 'Idris ibn Hasan', '伊德里斯·本·哈桑', 1603, 1624, SH, MO, X, X, 'elected by the ashraf with Fuhayd and Muhsin as co-rulers; deposed 16 October 1624', '为诸谢里夫推举，富海德与穆赫辛为共治者；1624年10月16日被废'),
    (None, 'Muhsin ibn Husayn', '穆赫辛·本·侯赛因', 1624, 1628, SH, MO, X, X, 'co-ruler from 1603; displaced by the Ottoman governor\'s candidate (1628)', '1603年起为共治者；为奥斯曼总督之人选所取代（1628年）'),
    (None, 'Ahmad ibn Abd al-Muttalib', '艾哈迈德·本·阿卜杜勒-穆塔利卜', 1628, 1629, SH, MO, X, X, 'proclaimed at Jeddah by Kurji Ahmad Pasha', '由库尔吉·艾哈迈德帕夏于吉达宣立'),
    (None, "Mas'ud ibn Idris", '马苏德·本·伊德里斯', 1629, 1630, SH, MO, X, X, 'installed by Kansuh Pasha, governor of Yemen', '由也门总督坎苏赫帕夏所立'),
    (None, 'Abdallah ibn Hasan', '阿卜杜拉·本·哈桑', 1630, 1631, SH, MO, X, X, 'elected by the ashraf (3 December 1630)', '为诸谢里夫推举（1630年12月3日）'),
    (None, 'Muhammad ibn Abdallah', '穆罕默德·本·阿卜杜拉', 1631, 1632, SH, MO, X, X, 'with Zayd b. Muhsin; killed by the rebels of Kor Mahmud', '与宰德·本·穆赫辛共治；为科尔·马哈茂德之叛军所杀'),
    (None, 'Nami ibn Abd al-Muttalib', '纳米·本·阿卜杜勒-穆塔利卜', 1632, 1632, SH, RC, X, X, 'with Abd al-Aziz b. Idris, allied with the rebel commander Kor Mahmud', '与阿卜杜勒-阿齐兹·本·伊德里斯共治，与叛将科尔·马哈茂德结盟'),
    (None, 'Zayd ibn Muhsin', '宰德·本·穆赫辛', 1631, 1666, SH, MO, X, X, '29 August 1631 – 17 March 1632 and 24 June 1632 – 6 July 1666; ancestor of the Dhawu Zayd', '1631年8月29日至1632年3月17日及1632年6月24日至1666年7月6日；宰德家之祖'),
    (None, "Sa'd ibn Zayd", '赛义德·本·宰德', 1666, 1704, SH, MO, X, X, '1666–1672, 1692–1694, 1694–1702 and briefly in 1704', '1666—1672年、1692—1694年、1694—1702年及1704年短暂在位'),
    (None, 'Ahmad ibn Zayd', '艾哈迈德·本·宰德', 1669, 1688, SH, MO, X, X, 'co-ruler with Sa\'d (1669–1672), emir 1684–1688', '与赛义德共治（1669—1672年），1684—1688年为埃米尔'),
    (None, 'Barakat ibn Muhammad ibn Ibrahim', '巴拉卡特·本·穆罕默德·本·易卜拉欣', 1672, 1682, SH, MO, X, X, 'of the Dhawu Barakat', '出自巴拉卡特家'),
    (None, "Sa'id ibn Barakat", '赛义德·本·巴拉卡特', 1682, 1683, SH, MO, X, X, '', ''),
    (None, 'Ahmad ibn Ghalib', '艾哈迈德·本·加利卜', 1688, 1690, SH, MO, X, X, '', ''),
    (None, 'Muhsin ibn Husayn ibn Zayd', '穆赫辛·本·侯赛因·本·宰德', 1690, 1691, SH, MO, X, X, '', ''),
    (None, "Sa'id ibn Sa'd", '赛义德·本·赛义德', 1691, 1717, SH, MO, X, X, 'several reigns (1691, 1705, 1711–1717)', '数度在位（1691年、1705年、1711—1717年）'),
    (None, 'Abd al-Karim ibn Muhammad', '阿卜杜勒-卡里姆·本·穆罕默德', 1704, 1711, SH, MO, X, X, '1704–1705 and 1705–1711', '1704—1705年及1705—1711年'),
    (None, "Abdallah ibn Sa'id", '阿卜杜拉·本·赛义德', 1717, 1731, SH, MO, X, X, '1717–1718 and 1725–1731', '1717—1718年及1725—1731年'),
    (None, 'Yahya ibn Barakat', '叶海亚·本·巴拉卡特', 1718, 1725, SH, MO, X, X, '1718–1720 and 1723–1725', '1718—1720年及1723—1725年'),
    (None, 'Mubarak ibn Ahmad', '穆巴拉克·本·艾哈迈德', 1720, 1723, SH, MO, X, X, '', ''),
    (None, "Mas'ud ibn Sa'id", '马苏德·本·赛义德', 1732, 1752, SH, MO, X, X, '', ''),
    (None, "Musa'id ibn Sa'id", '穆萨伊德·本·赛义德', 1752, 1770, SH, MO, X, X, '1752–1759 and 1760–1770; d. 23 May 1770', '1752—1759年及1760—1770年；1770年5月23日卒'),
    (None, "Ahmad ibn Sa'id", '艾哈迈德·本·赛义德', 1770, 1773, SH, MO, X, X, '', ''),
    (None, "Surur ibn Musa'id", '苏鲁尔·本·穆萨伊德', 1773, 1788, SH, MO, X, X, 'proclaimed himself against his uncle (6 February 1773); d. January 1788', '自立以抗其叔（1773年2月6日）；1788年1月卒'),
    (None, "Ghalib ibn Musa'id", '加利卜·本·穆萨伊德', 1788, 1813, SH, MO, X, X, 'Saudi vassal after 1803; deposed by Muhammad Ali (1813)', '1803年后为沙特附庸；为穆罕默德·阿里所废（1813年）'),
    (None, 'Yahya ibn Surur', '叶海亚·本·苏鲁尔', 1813, 1827, SH, MO, X, X, 'appointed by Muhammad Ali Pasha', '由穆罕默德·阿里帕夏任命'),
    (None, 'Abd al-Muttalib ibn Ghalib', '阿卜杜勒-穆塔利卜·本·加利卜', 1827, 1881, SH, MO, X, X, 'three times: 1827, 1851–1856, 1880–1881', '三度在位：1827年、1851—1856年、1880—1881年'),
    (None, "Muhammad ibn Abd al-Mu'in ibn Awn", '穆罕默德·本·阿卜杜勒-穆因·本·奥恩', 1827, 1858, SH, MO, X, X, '1827–1851 (placed by Muhammad Ali) and 1856–1858; founder of the Dhawu Awn', '1827—1851年（由穆罕默德·阿里所立）及1856—1858年；奥恩家之祖'),
    (None, 'Abdallah Pasha ibn Muhammad', '阿卜杜拉帕夏·本·穆罕默德', 1858, 1877, SH, MO, X, X, '', ''),
    (None, 'Husayn ibn Muhammad', '侯赛因·本·穆罕默德', 1877, 1880, SH, MO, X, X, '', ''),
    (None, 'Abd al-Ilah Pasha', '阿卜杜勒-伊拉帕夏', 1881, 1882, SH, MO, X, X, 'reappointed in 1908 but died before reaching Mecca', '1908年复受任命，未抵麦加即卒'),
    (None, 'Awn al-Rafiq Pasha', '奥恩·拉菲克帕夏', 1882, 1905, SH, MO, X, X, 'd. 17 July 1905', '1905年7月17日卒'),
    (None, 'Ali Pasha ibn Abdallah', '阿里帕夏·本·阿卜杜拉', 1905, 1908, SH, MO, X, X, 'deposed after the Young Turk Revolution', '青年土耳其革命后被废'),
    (None, 'Husayn ibn Ali', '侯赛因·本·阿里', 1908, 1916, SH, MO, X, X, 'appointed by Abdul Hamid II (November 1908); proclaimed the Arab Revolt (10 June 1916)', '由阿卜杜勒-哈米德二世任命（1908年11月）；宣布阿拉伯起义（1916年6月10日）'),
    ('R019758', 'Husayn ibn Ali', '侯赛因·本·阿里', 1916, 1924, KG, MO, X, X, 'King of the Hejaz; claimed the caliphate (1924); abdicated 3 October 1924', '汉志国王；称哈里发（1924年）；1924年10月3日退位', 'certain'),
    ('R019759', 'Ali ibn Husayn', '阿里·本·侯赛因', 1924, 1925, KG, MO, X, X, 'King of the Hejaz and Grand Sharif; surrendered Jeddah (December 1925)', '汉志国王兼大谢里夫；交出吉达（1925年12月）', 'certain')],
   'enwiki;' + BHASH)

# --- Sharifate of Medina (enwiki "Sharifate of Medina", list of emirs; dated entries only)
RR(MED, ('enwiki "Sharifate of Medina" (list of emirs)', '英文维基“麦地那谢里夫国”（埃米尔列表）'), [
    (None, 'Ubayd Allah ibn Tahir', '乌拜杜拉·本·塔希尔', 940, '', SH, MO, C_, X, 'seized power c. 940', '约940年夺权', 'disputed'),
    (None, 'Tahir ibn Muslim', '塔希尔·本·穆斯林', 976, 992, SH, MO, X, X, 'returned from Egypt; died in office', '自埃及归来；卒于任上'),
    (None, 'Al-Hasan ibn Tahir', '哈桑·本·塔希尔', 992, 1007, SH, MO, X, X, 'deposed in a coup', '被政变所废'),
    (None, "Da'ud ibn al-Qasim", '达乌德·本·卡西姆', 1007, '', SH, MO, X, X, '', ''),
    (None, "Muhanna ibn Da'ud", '穆汉纳·本·达乌德', '', 1018, SH, MO, X, X, 'eponym of the Banu Muhanna; died in office 1017/18', '穆汉纳家之名祖；1017/18年卒于任上'),
    (None, 'Hashim ibn al-Hasan', '哈希姆·本·哈桑', 1037, '', SH, MO, X, X, '', ''),
    (None, 'Al-Husayn ibn Muhanna', '侯赛因·本·穆汉纳', 1077, '', SH, MO, C_, X, 'fl. 1076/77', '1076/77年在任'),
    (None, 'Mansur ibn Umara', '曼苏尔·本·欧马拉', '', 1104, SH, MO, X, X, 'died in office 1103/04', '1103/04年卒于任上'),
    (None, 'Qasim ibn Muhanna', '卡西姆·本·穆汉纳', 1175, 1195, SH, MO, C_, C_, 'c. 1170/80 – 1190/1200; Saladin\'s confidant; briefly sharif of Mecca (1176)', '约1170/80至1190/1200年；萨拉丁之心腹；一度为麦加谢里夫（1176年）', 'disputed'),
    (None, 'Salim ibn Qasim', '萨利姆·本·卡西姆', 1195, 1215, SH, MO, C_, X, 'fought Qatada of Mecca with Ayyubid help', '借阿尤布之助与麦加之盖塔达交战'),
    (None, 'Qasim ibn Jammaz', '卡西姆·本·贾马兹', 1215, 1227, SH, MO, X, X, 'won at Wadi al-Safra (1216); assassinated', '胜于萨夫拉谷（1216年）；遇刺'),
    (None, 'Shihah ibn Hashim', '希哈赫·本·哈希姆', 1227, 1249, SH, MO, X, X, 'peaceful reign close to Ayyubid Egypt; assassinated', '与阿尤布埃及亲近之太平统治；遇刺'),
    (None, 'Isa ibn Shihah', '伊萨·本·希哈赫', 1249, 1252, SH, MO, X, X, 'deposed in a coup', '被政变所废'),
    (None, 'Munif ibn Shihah', '穆尼夫·本·希哈赫', 1252, 1259, SH, MO, X, X, 'with his brother Jammaz as co-emir; died in office', '与其弟贾马兹共为埃米尔；卒于任上'),
    (None, 'Jammaz ibn Shihah', '贾马兹·本·希哈赫', 1259, 1301, SH, MO, X, C_, 'co-emir from 1251/52; held Mecca briefly (1271, 1288); abdicated 1300/01 or 1302/03', '1251/52年起为共治者；一度据麦加（1271年、1288年）；1300/01或1302/03年退位'),
    (None, 'Mansur ibn Jammaz', '曼苏尔·本·贾马兹', 1301, 1325, SH, MO, C_, X, 'confirmed from Cairo against his brothers; assassinated', '得开罗确认以抗其兄弟；遇刺'),
    (None, 'Kubaysh ibn Mansur', '库拜什·本·曼苏尔', 1325, 1328, SH, MO, X, X, 'Badr al-Din; assassinated', '巴德尔丁；遇刺'),
    (None, 'Tufayl ibn Mansur', '图费勒·本·曼苏尔', 1328, 1350, SH, MO, X, X, '1328–1336 and 1343–1350; deposed', '1328—1336年及1343—1350年；被废'),
    (None, "Wudayy ibn Jammaz", '乌达伊·本·贾马兹', 1336, 1343, SH, MO, X, X, 'usurper in 1316/17 and 1326/27, sole emir 1336–1343', '1316/17年与1326/27年篡位，1336—1343年独掌'),
    (None, "Sa'd ibn Thabit", '赛义德·本·萨比特', 1350, 1351, SH, MO, X, X, 'died of battle wounds', '因战伤卒'),
    (None, 'Fadl ibn Qasim', '法德勒·本·卡西姆', 1351, 1354, SH, MO, X, X, 'died in office', '卒于任上'),
    (None, "Mani' ibn Ali", '马尼·本·阿里', 1354, 1358, SH, MO, X, X, 'deposed 1357/58', '1357/58年被废'),
    (None, "Atiyya ibn Mansur", '阿提亚·本·曼苏尔', 1359, 1382, SH, MO, X, X, '1359–1371/72 and 1381–1382', '1359—1371/72年及1381—1382年'),
    (None, "Hiba ibn Jammaz", '希巴·本·贾马兹', 1372, 1381, SH, MO, X, X, 'deposed', '被废'),
    (None, "Jammaz ibn Hiba", '贾马兹·本·希巴', 1382, 1387, SH, MO, X, X, '1382–1387 and again 1402–1409', '1382—1387年，1402—1409年复位'),
    (None, "Thabit ibn Nu'ayr", '萨比特·本·努艾尔', 1387, 1402, SH, MO, X, X, 'reappointed in 1408 but died before the decree arrived', '1408年复受任命，诏书未至即卒'),
    (None, "Ajlan ibn Nu'ayr", '阿杰兰·本·努艾尔', 1408, 1408, SH, MO, X, X, 'emir several times 1408–1426 under the Meccan vice-sultan', '1408—1426年间在麦加副苏丹之下数度为埃米尔')],
   'enwiki', cert='probable')

left = sorted(LEG_R - USED - DROP)
assert not left, left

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
ABS, THEO = 'gov.mon.absolute', 'gov.theocracy'
def S(pid, gov, caps, rel, lang, eth, gov_t=ABS):
    s_, e_ = whole(pid)
    att_rng(pid, 'government_type', gov_t, '', s_, e_, 'true', gov[0], gov[1])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            att_rng(pid, attr, v, role, s_, e_, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
SU_ = ('rel.sunni_islam', 'Sunni Islam', '逊尼派伊斯兰教')
ISM = ('rel.ismaili_islam', 'Ismaili Islam of the Fatimid da\'wa', '法蒂玛宣教之伊斯玛仪派')
ZAY = ('rel.zaydi_islam', 'Zaydi Shia Islam', '什叶派之栽德派')
TWE = ('rel.twelver_islam', 'Twelver Shia Islam', '什叶派之十二伊玛目派')
IBA = ('rel.ibadi_islam', 'Ibadi Islam', '伊巴德派')
ARA = ('lang.classical_arabic', 'Arabic, of the court, law and chronicles', '阿拉伯语，宫廷、律法与史书之语言')
ARAB = lambda en, zh, c='probable': ('eth.arab', en, zh, c)
HOUSE = ('Hereditary rule of the dynasty with its slave soldiers and tribal allies', '王朝与其军奴及部落盟友之世袭统治')
EMIR = ('Hereditary emirate of the ruling house over the oasis towns and the tribes', '统治家族对绿洲城镇与部落之世袭酋长统治')
SHAR = ('Rule of a sharif chosen from the house and confirmed by the overlord', '自本家推选、经宗主确认之谢里夫统治')
S(NAJ, HOUSE, [('place.zabid', 0, 0, 'Zabid', '宰比德')], [SU_], [ARA], [('eth.habesha', 'The Abyssinian freedmen of the Najahid house and their viziers', '纳贾赫家族及其诸维齐尔之阿比西尼亚释奴')])
S(SUL, ('Rule of the Sulayhid house as da\'is of the Fatimid imam', '苏莱希家族以法蒂玛伊玛目宣教师身份之统治'),
  [('place.sanaa', 0, 1087, 'San\'a', '萨那'), ('place.jibla', 1087, 0, 'Dhu Jibla', '吉卜拉')], [ISM], [ARA], [ARAB('The Sulayhid house of the Hamdan tribe', '哈姆丹部之苏莱希家族')])
S(ZUR, HOUSE, [('place.aden', 0, 0, 'Aden', '亚丁')], [ISM], [ARA], [ARAB('The Zurayid house of the Banu Yam (Hamdan)', '哈姆丹系亚姆部之祖赖伊家族')])
S(RAS, ('Sultanate of the Rasulid house with its bureaucracy and Turkish and Kurdish troops', '拉苏勒家族之苏丹国，有官僚体系与突厥、库尔德军队'),
  [('place.zabid', 0, 0, 'Zabid, the winter capital', '宰比德，冬都'), ('place.taiz', 0, 0, 'Taizz, the highland capital', '塔伊兹，高地之都', 'secondary', 'probable')],
  [SU_], [ARA], [('eth.turkoman', 'The Rasulid house, of Oghuz (Menjik) origin, claiming Ghassanid descent', '乌古斯（门吉克）出身而自称加萨尼后裔之拉苏勒家族', 'disputed')])
S(TAH, HOUSE, [('place.juban', 0, 0, 'Juban and al-Miqrana', '朱班与米格拉纳'), ('place.zabid', 0, 1517, 'Zabid, the winter capital', '宰比德，冬都', 'secondary', 'probable'),
               ('place.aden', 1517, 0, 'Aden after 1517', '1517年后之亚丁', 'seat', 'probable')],
  [SU_], [ARA], [ARAB('The Tahirid house, a local Himyari clan of Juban', '朱班之希木叶尔系地方家族塔希尔家')])
S(NAB, ('Hereditary kingship of the Nabhani house beside the Ibadi imams', '纳卜汉家族之世袭王权，与伊巴德派伊玛目并立'), [('place.bahla', 0, 0, 'Bahla', '拜赫拉'), ('place.nizwa', 0, 1406, 'Nizwa', '奈兹瓦', 'secondary', 'disputed')],
  [IBA], [ARA], [ARAB('The Nabhani house of the Azd (Atik)', '阿兹德（阿蒂克）系之纳卜汉家族')])
S(UYU, EMIR, [('place.al_ahsa', 0, 0, 'al-Ahsa', '哈萨'), ('place.qatif', 1126, 1143, 'Qatif under Muhammad b. al-Fadl', '穆罕默德·本·法德勒时之卡提夫', 'secondary', 'probable')],
  [('rel.shia_islam', 'Shia Islam (coins; the commentary on Ibn al-Muqarrab); a Sunni reading exists', '什叶派（钱币；伊本·穆格拉卜诗注）；亦有逊尼派之说', 'disputed')], [ARA],
  [ARAB('The Uyunid house of the Abd al-Qays', '阿卜杜·盖斯部之乌尤尼家族')])
S(USF, EMIR, [('place.al_ahsa', 0, 0, 'al-Ahsa', '哈萨'), ('place.qatif', 1232, 1320, 'Qatif', '卡提夫', 'secondary', 'disputed')],
  [('rel.shia_islam', 'Shia Islam of the Usfurid house (enwiki)', '乌斯富尔家族之什叶派（英文维基）', 'disputed')], [ARA], [ARAB('The Usfur clan of the Banu Uqayl', '乌凯勒部之乌斯富尔氏')])
S(JAR, EMIR, [('place.al_ahsa', 0, 0, 'al-Ahsa', '哈萨')], [TWE], [ARA], [ARAB('The Jarwanid house of the Bani Malik', '马利克部之贾尔万家族')])
S(JAB, ('Hereditary sultanate of the Jabrid house over the oases and the Bedouin of eastern Arabia', '贾布尔家族对东阿拉伯绿洲与贝都因人之世袭苏丹统治'),
  [('place.al_ahsa', 0, 0, 'al-Ahsa', '哈萨')], [('rel.sunni_islam', 'Sunni Islam of the Maliki school', '马立克派逊尼派伊斯兰教')], [ARA],
  [ARAB('The Jabrid house of the Banu Uqayl', '乌凯勒部之贾布尔家族')])
S(MEC, SHAR, [('place.mecca', 0, 0, 'Mecca', '麦加')], [], [ARA], [ARAB('The Hasanid sharifs of the Banu Hashim', '哈希姆家之哈桑系谢里夫')])
att_rng(MEC, 'religion', 'rel.zaydi_islam', 'official', 967, 1500, 'true', 'Zaydi Shia Islam of the Hasanid sharifs until their conversion in the late Mamluk period', '马穆鲁克晚期改宗前哈桑系谢里夫之栽德派', cert='disputed')
att(MEC, 'religion', 'rel.sunni_islam', 'official', 1500, 1925, 'false', 'Sunni (Shafi\'i) Islam of the sharifs from the late Mamluk or early Ottoman period', '马穆鲁克晚期或奥斯曼初期起诸谢里夫之逊尼派（沙斐仪派）', cert='probable', sp='circa', ep='exact')
att(MEC, 'government_type', 'gov.mon.absolute', '', 1916, 1925, 'false', 'Kingdom of the Hejaz under Husayn and Ali', '侯赛因与阿里治下之汉志王国', sp='exact', ep='exact')
S(ZYD, ('Rule of Zaydi imams of the Prophet\'s house, proclaimed by their call (da\'wa) and accepted by the tribes', '先知家族之栽德派伊玛目以其号召宣立、为诸部所奉之统治'),
  [('place.saada', 0, 0, 'Sa\'da', '萨达'), ('place.sanaa', 1324, 1547, 'San\'a (held from 1324, lost at times)', '萨那（1324年起据有，时有失守）', 'secondary', 'probable'),
   ('place.thula', 1547, 1572, 'Thula, al-Mutahhar\'s stronghold', '图拉，穆塔哈尔之堡', 'secondary', 'probable')],
  [ZAY], [ARA], [ARAB('The Hasanid (Rassid) sayyids and the Hamdan and Khawlan tribes', '哈桑系（拉斯系）赛义德与哈姆丹、豪兰诸部')], gov_t=THEO)
S(SLM, ('Hereditary rule of the Sulaymani sharifs over the tribes of the northern Tihama', '苏莱曼系谢里夫对帖哈麦北部诸部之世袭统治'), [('place.jizan', 0, 0, 'al-Mikhlaf al-Sulaymani (Jazan)', '苏莱曼区（吉赞）', 'seat', 'disputed')],
  [('rel.zaydi_islam', 'Zaydi Shia Islam of the Hasanid sharifs', '哈桑系谢里夫之栽德派', 'disputed')], [ARA], [ARAB('The Sulaymani sharifs (Hasanids)', '苏莱曼系谢里夫（哈桑系）')])
S(HMD, ('Rule of the Hamdani sultans of San\'a with the tribal chiefs', '萨那之哈姆丹苏丹与部落首领之统治'), [('place.sanaa', 0, 0, 'San\'a', '萨那')],
  [('rel.ismaili_islam', 'Hafizi Ismaili Islam', '哈菲兹派伊斯玛仪派')], [ARA], [ARAB('The Hamdan tribe', '哈姆丹部')])
S(MHD, ('Rule of Ali b. Mahdi\'s house over his sectarian community', '阿里·本·马赫迪家族对其教派社群之统治'), [('place.zabid', 0, 0, 'Zabid', '宰比德')],
  [('rel.sunni_islam', 'Hanafi Sunni in law, holding grave sinners to be unbelievers (called Kharijite by its enemies)', '法律上从哈奈斐派，视大罪者为不信者（敌人称之为哈瓦利吉派）', 'disputed')], [ARA],
  [ARAB('The Mahdid house, claiming Himyarite descent', '自称希木叶尔后裔之马赫迪家族')])
S(MED, SHAR, [('place.medina', 0, 0, 'Medina', '麦地那')], [TWE], [ARA], [ARAB('The Husaynid sharifs of the Banu Muhanna', '穆汉纳家之侯赛因系谢里夫')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
TIH = ('the Tihama around Zabid (Cliopatria\'s "Najahid Dynasty" polygon, 81–215 thousand km², takes in much of the highlands).', '宰比德周边之帖哈麦（Cliopatria“纳贾赫王朝”多边形八万至二十一万平方公里，含高地大部）。')
MEAS = {
    NAJ: [E(40, 1040, 0.418, *TIH), E(25, 1082, 0.262, *TIH), E(35, 1100, 0.376, *TIH), E(30, 1140, 0.335, *TIH)],
    SUL: [E(150, 1063, 1.558, 'most of Yemen after the conquests of 1060–1063 (Cliopatria "Sulayhid Dynasty" 1056–1065: 75 thousand km²).', '1060—1063年征服后之也门大部（Cliopatria“苏莱希王朝”1056—1065年：七万五千平方公里）。'),
          E(85, 1080, 1.04, 'the highlands from San\'a to Dhu Jibla.', '萨那至吉卜拉之高地。'), E(90, 1110, 0.988, 'the southern highlands around Dhu Jibla.', '吉卜拉周边之南部高地。')],
    ZUR: [G(3.31, 1100, 0.065, 'Zurayid dynasty', '1085–1168', 'Aden and its hinterland.', '亚丁及其腹地。'), E(24, 1140, 0.262, 'Aden, Lahij and Abyan.', '亚丁、拉赫季与阿比扬。'),
          E(42, 1160, 0.418, 'Aden with the former Sulayhid fortresses.', '亚丁兼前苏莱希诸堡。')],
    RAS: [G(377.9, 1260, 2.077, 'Rasulid Dynasty', '1236–1452'), G(377.9, 1320, 2.181, 'Rasulid Dynasty', '1236–1452'),
          G(377.9, 1400, 1.973, 'Rasulid Dynasty', '1236–1452'), E(200, 1440, 1.558, 'the Tihama and the south (the Cliopatria polygon is unchanged to 1458).', '帖哈麦与南方（Cliopatria多边形至1458年未变）。')],
    TAH: [G(377.9, 1470, 1.662, 'Tahirid Sultanate', '1459–1511'), G(377.9, 1505, 1.766, 'Tahirid Sultanate', '1459–1511'),
          E(10, 1525, 0.107, 'Aden, Lahij and highland fortresses.', '亚丁、拉赫季与高地诸堡。')],
    NAB: [E(60, 1300, 0.262, 'interior Oman.', '阿曼内地。'), E(40, 1450, 0.21, 'Bahla, Maqniyat and the Jebel Akhdar.', '拜赫拉、马格尼亚特与绿山。'),
          E(35, 1560, 0.231, 'Bahla, Maqniyat and the Jebel Akhdar.', '拜赫拉、马格尼亚特与绿山。')],
    UYU: [G(73.5, 1100, 0.21, 'Uyunid Emirate', '1072–1168'), G(73.69, 1170, 0.19, 'Uyunid Emirate', '1169–1226'),
          G(73.69, 1200, 0.231, 'Uyunid Emirate', '1169–1226'), E(30, 1225, 0.127, 'Qatif and Awal after the loss of al-Ahsa.', '失哈萨后之卡提夫与阿瓦勒。')],
    USF: [G(73.76, 1270, 0.21, 'Bahrani Dynasty', '1260–1439', 'The polygon covers the Usfurids, Jarwanids and Jabrids.', '此多边形涵盖乌斯富尔、贾尔万与贾布尔三家。'),
          E(50, 1350, 0.19, 'al-Ahsa and the desert, the coast under Hormuz.', '哈萨与沙漠，沿海归霍尔木兹。')],
    JAR: [E(45, 1400, 0.179, 'al-Ahsa and Qatif under Hormuz (Cliopatria "Bahrani Dynasty" 74 thousand km²).', '霍尔木兹宗主下之哈萨与卡提夫（Cliopatria“巴林王朝”七万四千平方公里）。')],
    JAB: [G(70.61, 1450, 0.21, 'Bahrani Dynasty', '1440–1467'), G(69.71, 1500, 0.262, 'Bahrani Dynasty', '1475–1518'),
          E(40, 1523, 0.159, 'al-Ahsa without Bahrain and Qatif.', '失巴林与卡提夫之哈萨。')],
    ZYD: [E(30, 950, 0.314, 'Sa\'da, Najran and the northern highlands.', '萨达、纳季兰与北部高地。'), E(25, 1030, 0.293, 'Sa\'da and the northern highlands, San\'a at times.', '萨达与北部高地，时及萨那。'),
          E(15, 1100, 0.21, 'the Zaydi lords\' fortresses around Sa\'da.', '萨达周边栽德派领主之堡垒。'), E(45, 1170, 0.418, 'Sa\'da, Najran, Jawf and the northern highlands.', '萨达、纳季兰、焦夫与北部高地。'),
          E(30, 1260, 0.366, 'the northern highlands.', '北部高地。'), E(60, 1350, 0.625, 'the northern highlands with San\'a and Dhamar.', '北部高地兼萨那与扎马尔。'),
          E(55, 1430, 0.573, 'the northern highlands, divided among claimants.', '北部高地，为诸伊玛目所分。'), E(90, 1530, 0.833, 'most of Yemen under Sharaf al-Din before the Ottoman conquest.', '奥斯曼征服前谢拉夫丁治下之也门大部。')],
    SLM: [E(15, 1120, 0.107, 'the northern Tihama around Jazan.', '吉赞周边之帖哈麦北部。')],
    HMD: [E(13, 1110, 0.21, 'San\'a and its district.', '萨那及其地区。'), E(20, 1160, 0.262, 'San\'a and the northern highlands of Hamdan.', '萨那与哈姆丹之北部高地。')],
    MHD: [E(38, 1165, 0.418, 'the Tihama with Taizz and Ibb.', '帖哈麦兼塔伊兹与伊卜。')],
    MEC: [E(15, 1000, 0.034, 'Mecca and its hinterland.', '麦加及其腹地。'), E(18, 1130, 0.039, 'Mecca and its hinterland.', '麦加及其腹地。'),
          E(25, 1210, 0.044, 'Mecca, the coast and the Bedouin of the Hejaz.', '麦加、沿海与汉志贝都因人。'), E(15, 1235, 0.034, 'Mecca.', '麦加。'),
          E(30, 1270, 0.055, 'Mecca and its hinterland.', '麦加及其腹地。'), E(40, 1360, 0.065, 'Mecca, Jeddah and the Hejaz Bedouin.', '麦加、吉达与汉志贝都因人。'),
          E(80, 1470, 0.086, 'the Hejaz with Medina under the vice-sultanate.', '副苏丹治下兼麦地那之汉志。'), E(85, 1570, 0.107, 'the Hejaz.', '汉志。'),
          E(86, 1700, 0.127, 'the Hejaz.', '汉志。'), E(88, 1810, 0.159, 'the Hejaz.', '汉志。'), E(120, 1880, 0.21, 'the Hejaz from al-Ula to al-Lith.', '自欧拉至利斯之汉志。'),
          G(434.1, 1919, 0.884, 'Kingdom of Hejaz', '1919', 'Peak polygon; 74 thousand km² in 1916, 215 thousand km² in 1924–1925.', '峰值多边形；1916年七万四千平方公里，1924—1925年二十一万五千平方公里。')],
    MED: [E(5, 1000, 0.024, 'Medina and its environs.', '麦地那及其周边。'), E(6, 1200, 0.029, 'Medina and its environs.', '麦地那及其周边。'), E(6, 1350, 0.034, 'Medina and its environs.', '麦地那及其周边。')]}
GRADED = LEGA + [ZYD, SLM, HMD, MHD, MED]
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
ev('Arrival of al-Hadi at Sa\'da', '哈迪抵萨达', 'evt.religious', 897, 897, [(ZYD, 'party', 'start')],
   'Al-Hadi ila\'l-Haqq Yahya, invited by the tribes of the northern highlands, settled at Sa\'da and founded the Zaydi imamate.', '哈迪·伊拉·哈克·叶海亚应北部高地诸部之邀定居萨达，建立栽德派伊玛目国。', src='enwiki;' + NRAS, place_id='place.saada')
ev('Najah\'s seizure of Zabid', '纳贾赫夺取宰比德', 'evt.revolt', 1022, 1022, [(NAJ, 'party', 'start')],
   'Najah killed the vizier Nafis, who had murdered the last Ziyadid child-king, and took Zabid.', '纳贾赫杀弑齐亚德末代幼主之维齐尔纳菲斯，取宰比德。', src='enwiki;' + NNAJ, place_id='place.zabid')
ev('Rising of Ali al-Sulayhi', '阿里·苏莱希起兵', 'evt.revolt', 1047, 1047, [(SUL, 'party', 'start')],
   'The Fatimid da\'i Ali al-Sulayhi rose in arms on Mount Masar in Haraz.', '法蒂玛宣教师阿里·苏莱希于哈拉兹之马萨尔山起兵。', src='enwiki;' + NSUL)
ev('Sulayhid capture of Mecca', '苏莱希朝取麦加', 'evt.invasion', 1063, 1063, [(SUL, 'party', ''), (MEC, 'affected', 'phase')],
   'Ali al-Sulayhi performed the hajj, restored order in Mecca and installed the Hasanid Abu Hashim as emir.', '阿里·苏莱希朝觐，平定麦加，立哈桑系之阿布·哈希姆为埃米尔。', place_id='place.mecca')
ev('Assassination of Ali al-Sulayhi', '阿里·苏莱希遇刺', 'evt.assassination', 1067, 1067, [(SUL, 'affected', 'phase'), (NAJ, 'party', '')],
   'Sa\'id b. Najah ambushed and killed Ali al-Sulayhi on the way to Mecca and took Queen Asma captive (1067; some sources 1081).', '赛义德·本·纳贾赫于赴麦加途中伏杀阿里·苏莱希并俘王后阿斯玛（1067年；或作1081年）。', certainty='disputed')
ev('Fall of the Qarmatians of al-Ahsa', '哈萨卡尔马特派覆亡', 'evt.battle', 1076, 1076, [(UYU, 'party', 'start'), (QAR, 'affected', ''), (SEL, 'party', '')],
   'Abdullah b. Ali al-Uyuni with a Seljuk force beat the Qarmatians and the Banu Amir at al-Rahlin and entered al-Ahsa.', '阿卜杜拉·本·阿里·乌尤尼率塞尔柱军于拉赫林败卡尔马特派与阿米尔部，入哈萨。', src='enwiki;' + NCAR, place_id='place.al_ahsa')
ev('Installation of the Zurayids at Aden', '祖赖伊家受立于亚丁', 'evt.succession', 1083, 1083, [(ZUR, 'party', 'start'), (SUL, 'party', '')],
   'Al-Mukarram expelled the Banu Ma\'n and installed the brothers al-Abbas and al-Mas\'ud as tributary rulers of Aden.', '穆卡拉姆逐马恩家，立阿巴斯与马苏德兄弟为纳贡之亚丁统治者。', place_id='place.aden')
ev('Hatim b. al-Ghashim\'s seizure of San\'a', '哈蒂姆·本·加希姆夺取萨那', 'evt.revolt', 1099, 1099, [(HMD, 'party', 'start'), (SUL, 'affected', '')],
   'After Saba\' b. Ahmad\'s death the Hamdan chief Hatim took San\'a and the title of sultan.', '萨巴·本·艾哈迈德卒后，哈姆丹首领哈蒂姆取萨那并称苏丹。', src='enwiki;' + NHAM, place_id='place.sanaa')
ev('Death of Queen Arwa', '女王阿尔瓦之死', 'evt.succession', 1138, 1138, [(SUL, 'affected', 'end'), (ZUR, 'party', ''), (ZYD, 'party', 'phase')],
   'Arwa died at Dhu Jibla, ending the Sulayhids; the Zurayids took their fortresses and the Zaydis proclaimed al-Mutawakkil Ahmad.', '阿尔瓦卒于吉卜拉，苏莱希朝告终；祖赖伊家取其诸堡，栽德派宣立穆塔瓦基勒·艾哈迈德。', place_id='place.jibla')
ev('Mahdid capture of Zabid', '马赫迪家取宰比德', 'evt.siege', 1159, 1159, [(MHD, 'party', 'start')],
   'After the last Najahid was killed, Ali b. Mahdi entered Zabid.', '末代纳贾赫君主遇害后，阿里·本·马赫迪入宰比德。', src='enwiki;' + NMAH, place_id='place.zabid')
ev('Mahdid conquest of the Sulaymanids', '马赫迪家征服苏莱曼家', 'evt.invasion', 1164, 1164, [(MHD, 'party', ''), (SLM, 'affected', 'end')],
   'Abd al-Nabi killed the Sulaymanid Wahhas b. Ghanim and annexed the northern Tihama.', '阿卜杜·纳比杀苏莱曼家之瓦哈斯·本·加尼姆，并吞帖哈麦北部。', certainty='disputed')
ev('Ayyubid conquest of Yemen', '阿尤布征服也门', 'evt.invasion', 1174, 1174, [(AYY, 'party', ''), (MHD, 'affected', 'end'), (HMD, 'affected', 'end'), (ZUR, 'affected', 'end')],
   'Turan-Shah took Zabid (13 May), Aden (22 June) and San\'a (August 1174), ending the Mahdids, Zurayids and Hamdanids.', '图兰沙取宰比德（5月13日）、亚丁（6月22日）与萨那（1174年8月），马赫迪、祖赖伊与哈姆丹三家告终。', certainty='certain')
ev('Qatada\'s seizure of Mecca', '盖塔达夺取麦加', 'evt.revolt', 1201, 1201, [(MEC, 'party', 'phase')],
   'Qatada b. Idris of Yanbu deposed Mukaththir and took Mecca, founding the Qatadid line.', '延布之盖塔达·本·伊德里斯废穆卡斯希尔、取麦加，开盖塔达一系。', place_id='place.mecca')
ev('Battle of Wadi al-Safra', '萨夫拉谷之战', 'evt.battle', 1216, 1216, [(MED, 'party', ''), (MEC, 'party', '')],
   'Qasim b. Jammaz of Medina defeated the Meccans under Qatada.', '麦地那之卡西姆·本·贾马兹败盖塔达之麦加军。', certainty='disputed')
ev('Rasulid succession in Yemen', '拉苏勒朝于也门继立', 'evt.succession', 1229, 1229, [(RAS, 'party', 'start'), (AYY, 'affected', '')],
   'The Ayyubid al-Mas\'ud left Yemen for Syria, entrusting it to Umar b. Ali b. Rasul, who ruled on his own.', '阿尤布君主马苏德离也门赴叙利亚，托付欧麦尔·本·阿里·本·拉苏勒，后者自主统治。', src='enwiki;' + NRASU, certainty='certain')
ev('Salghurid conquest of Awal', '萨鲁尔取阿瓦勒', 'evt.invasion', 1238, 1238, [(SALG, 'party', ''), (UYU, 'affected', 'end')],
   'The Salghurid atabeg Abu Bakr took Awal and killed the last Uyunid emir, Muhammad b. Muhammad.', '萨鲁尔阿塔贝格阿布·伯克尔取阿瓦勒，杀末代乌尤尼埃米尔穆罕默德·本·穆罕默德。', certainty='disputed')
ev('Zaydi victory over the Rasulids (1311)', '栽德派胜拉苏勒朝（1311年）', 'evt.battle', 1311, 1311, [(ZYD, 'party', ''), (RAS, 'affected', '')],
   'Al-Mahdi Muhammad\'s Zaydis crushed the troops of the Rasulid sultan al-Mu\'ayyad Dawud (26 December 1311).', '马赫迪·穆罕默德之栽德军大败拉苏勒苏丹穆艾亚德·达乌德之军（1311年12月26日）。')
ev('Vice-sultanate of the Hejaz', '汉志副苏丹之设', 'evt.annexation', 1408, 1408, [(MAM, 'party', ''), (MEC, 'party', ''), (MED, 'affected', 'end')],
   'The Mamluks made the sharif of Mecca, Hasan b. Ajlan, vice-sultan of the Hejaz with authority over Medina.', '马穆鲁克以麦加谢里夫哈桑·本·阿杰兰为汉志副苏丹，并辖麦地那。')
ev('Jabrid capture of al-Ahsa', '贾布尔家取哈萨', 'evt.invasion', 1417, 1417, [(JAB, 'party', 'start'), (JAR, 'affected', 'end')],
   'Sayf b. Zamil took al-Ahsa and killed the Jarwanid Ibrahim b. Nasir (arwiki; Kurnaz dates it c. 1437).', '赛夫·本·扎米勒取哈萨，杀贾尔万家之易卜拉欣·本·纳赛尔（阿拉伯文维基；库尔纳兹作约1437年）。', src='enwiki;' + AR + ';' + KURN, certainty='disputed', place_id='place.al_ahsa')
ev('Tahirid capture of Aden', '塔希尔家取亚丁', 'evt.siege', 1454, 1454, [(TAH, 'party', 'start'), (RAS, 'affected', 'end')],
   'Amir and Ali b. Tahir took Aden; the last Rasulid, al-Mas\'ud Abu\'l-Qasim, withdrew to Mecca.', '阿米尔与阿里（塔希尔之子）取亚丁；末代拉苏勒君主马苏德·阿布·卡西姆退往麦加。', src='enwiki;' + NTAH, place_id='place.aden')
ev('Mamluk conquest of the Tahirids', '马穆鲁克征服塔希尔朝', 'evt.invasion', 1517, 1517, [(MAM, 'party', ''), (TAH, 'affected', 'phase'), (ZYD, 'party', '')],
   'Husayn al-Kurdi\'s Mamluk force, with firearms and the Zaydi imam\'s help, defeated Amir II, who was beheaded near San\'a (15 May 1517).', '侯赛因·库尔迪之马穆鲁克军持火器、得栽德派伊玛目之助，败阿米尔二世，后者于萨那附近被斩（1517年5月15日）。', src='enwiki;' + NTAH)
ev('Barakat II\'s submission to Selim I', '巴拉卡特二世归附塞利姆一世', 'evt.treaty', 1517, 1517, [(MEC, 'party', 'phase'), (OTT, 'party', '')],
   'Barakat II sent his son Abu Numayy with the keys of the holy cities to Selim I at Cairo and was confirmed as emir.', '巴拉卡特二世遣其子阿布·努麦伊携圣城钥匙赴开罗见塞利姆一世，获确认为埃米尔。')
ev('Portuguese conquest of Bahrain (1521)', '葡萄牙征服巴林（1521年）', 'evt.battle', 1521, 1521, [(POR, 'party', ''), (JAB, 'affected', 'phase')],
   'A Portuguese-Hormuzi force took Bahrain; the Jabrid sultan Muqrin b. Zamil was mortally wounded (20 July 1521).', '葡萄牙与霍尔木兹联军取巴林；贾布尔苏丹穆格林·本·扎米勒伤重而死（1521年7月20日）。')
ev('Muntafiq conquest of al-Ahsa', '蒙塔菲克部取哈萨', 'evt.invasion', 1526, 1526, [(JAB, 'affected', 'end')],
   'Rashid b. Mughamis of the Muntafiq took al-Ahsa from the last Jabrid, Ghusayb b. Zamil.', '蒙塔菲克部之拉希德·本·穆加米斯自末代贾布尔君主古赛卜·本·扎米勒手中取哈萨。', src='enwiki;' + AR, place_id='place.al_ahsa', certainty='disputed')
ev('Süleyman Pasha at Aden', '苏莱曼帕夏于亚丁', 'evt.annexation', 1538, 1538, [(OTT, 'party', ''), (TAH, 'affected', 'end')],
   'The Ottoman admiral Süleyman Pasha seized Aden and hanged the Tahirid Amir b. Da\'ud and his grandees (3 August 1538).', '奥斯曼海军将领苏莱曼帕夏夺亚丁，绞杀塔希尔家之阿米尔·本·达乌德及其显贵（1538年8月3日）。', src='enwiki;' + NTAH, place_id='place.aden', certainty='certain')
ev('Ottoman capture of San\'a (1547)', '奥斯曼取萨那（1547年）', 'evt.siege', 1547, 1547, [(OTT, 'party', ''), (ZYD, 'affected', '')],
   'Özdemir Pasha took San\'a (23 August 1547); al-Mutahhar withdrew to Thula.', '厄兹代米尔帕夏取萨那（1547年8月23日）；穆塔哈尔退守图拉。', src='enwiki;' + NRAS, place_id='place.sanaa')
ev('Zaydi rising of 1566', '1566年栽德派起事', 'evt.revolt', 1566, 1570, [(ZYD, 'party', ''), (OTT, 'affected', '')],
   'Al-Mutahhar led a rising that reduced the Ottomans to a coastal enclave by 1568; Sinan Pasha pushed him back (1569–1570).', '穆塔哈尔领导起事，至1568年将奥斯曼人压缩于沿海一隅；思南帕夏击退之（1569—1570年）。')
ev('Death of al-Mutahhar', '穆塔哈尔之死', 'evt.succession', 1572, 1572, [(ZYD, 'affected', 'end'), (OTT, 'party', '')],
   'Al-Mutahhar died at Thula (9 November 1572); his sons and nephew became Ottoman fief-holders.', '穆塔哈尔卒于图拉（1572年11月9日）；其诸子与侄成为奥斯曼封地持有者。', place_id='place.thula')
ev('Ya\'rubi conquest of Bahla', '亚鲁比取拜赫拉', 'evt.invasion', 1624, 1624, [(NAB, 'affected', 'end'), (YAR, 'party', 'start')],
   'The imam Nasir b. Murshid took Bahla and the Nabhani forts.', '伊玛目纳赛尔·本·穆尔希德取拜赫拉与纳卜汉诸堡。', place_id='place.bahla', certainty='disputed')
ev('Saudi occupation of Mecca', '沙特占领麦加', 'evt.invasion', 1803, 1803, [(DIR, 'party', ''), (MEC, 'affected', '')],
   'The Saudi-Wahhabi army took Mecca; Sharif Ghalib fled to Jeddah and returned as a Saudi vassal.', '沙特-瓦哈比军取麦加；谢里夫加利卜逃往吉达，后以沙特附庸身份归来。', place_id='place.mecca')
ev('Arab Revolt', '阿拉伯起义', 'evt.revolt', 1916, 1918, [(MEC, 'party', 'phase'), (OTT, 'affected', '')],
   'Sharif Husayn proclaimed the revolt against the Ottomans (10 June 1916) and was recognised by the Allies as King of the Hejaz.', '谢里夫侯赛因宣布反奥斯曼起义（1916年6月10日），协约国承认其为汉志国王。', certainty='certain')
ev('Saudi conquest of the Hejaz', '沙特征服汉志', 'evt.invasion', 1924, 1925, [(SAU, 'party', ''), (MEC, 'affected', 'end')],
   'Ibn Saud\'s Ikhwan took Mecca (1924) and Medina; King Ali surrendered Jeddah (December 1925).', '伊本·沙特之伊赫万取麦加（1924年）与麦地那；阿里国王交出吉达（1925年12月）。', certainty='certain')

ev('Revival of the Ibadi imamate in Oman', '阿曼伊巴德派伊玛目之复兴', 'evt.restoration', 1406, 1406, [(NAB, 'affected', 'phase')],
   'After the death of the imam Hubaysh b. Muhammad (1406) the Ibadi ulama again elected imams, who held Nizwa beside the Nabhani kings (Sirhan b. Sa\'id through enwiki).', '伊玛目胡拜什·本·穆罕默德卒（1406年）后，伊巴德派学者复推举伊玛目，后者与纳卜汉诸王并据奈兹瓦（经英文维基引西尔罕·本·赛义德）。', certainty='disputed')
ev('Portuguese capture of Muscat', '葡萄牙取马斯喀特', 'evt.invasion', 1507, 1507, [(POR, 'party', ''), (NAB, 'affected', 'phase')],
   'Afonso de Albuquerque took Muscat and the Omani coast, then a dependency of Hormuz.', '阿方索·德·阿尔布克尔克取马斯喀特与阿曼沿海，时为霍尔木兹之属地。')
ev('Death of al-Mutawakkil al-Mutahhar', '穆塔瓦基勒·穆塔哈尔之死', 'evt.succession', 1474, 1474, [(ZYD, 'affected', 'phase')],
   'The imam al-Mutawakkil al-Mutahhar died at Dhamar; three claimants proclaimed their call beside al-Mu\'ayyad Muhammad of San\'a.', '伊玛目穆塔瓦基勒·穆塔哈尔卒于扎马尔；三人宣其号召，与萨那之穆艾亚德·穆罕默德并立。')
ev('Tashtakin\'s intervention at Mecca', '塔什提金干预麦加', 'evt.succession', 1176, 1176, [(MEC, 'affected', ''), (MED, 'party', 'phase')],
   'The Iraqi amir al-hajj deposed Mukaththir and gave Mecca to Qasim b. Muhanna of Medina, who handed it to Da\'ud after three days.', '伊拉克朝觐长官废穆卡斯希尔，以麦加授麦地那之卡西姆·本·穆汉纳，后者三日后交予达乌德。', place_id='place.mecca')

# ------------------------------------------------------------------ 7. records
d.add_exclusion(name_en='Kish (the island emirate of the Banu Qaysar)', name_zh='基什（凯萨尔家之岛国）', start=1050, end=1229, start_precision='circa', end_precision='exact',
                region_id=WA, outcome='defer',
                reason_en='Tested (S184 C163): a line of island rulers with their own fleet (the attack on Aden, 1135; Iranica "Kish") until Hormuz took the island (1229), '
                          'but no dated succession was read (only the malik Jamshid, undated); Khalifeh\'s article on the Banu Qaysar kings (Geniza documents) would settle it',
                reason_zh='经检验（S184 C163）：有自身舰队之岛国统治者一系（攻亚丁，1135年；伊朗百科全书“基什”），至霍尔木兹取此岛（1229年），然未读到有纪年之继承序列（仅无年代之马利克贾姆希德）；'
                          '哈利法关于凯萨尔诸王（格尼扎文书）之论文可定之', source=IKISH)
d.add_exclusion(name_en='Ibadi imamate of Oman (the imams of Nizwa, 1406–1624)', name_zh='阿曼伊巴德派伊玛目国（奈兹瓦诸伊玛目，1406—1624年）', start=1406, end=1624,
                start_precision='circa', end_precision='exact', region_id=WA, outcome='defer', related_polity_id=NAB,
                reason_en='Recorded from the Nabhani list (S203 D6 a): the imams of 1406 (al-Hubaishi), Abu\'l-Hasan, Umar b. al-Khattab (1480s), Umar al-Sharif, Muhammad b. Isma\'il '
                          '(1500–1529), Barakat b. Muhammad and Abdallah b. Muhammad held Nizwa and the interior at times beside the Nabhani kings; tested in B25 with the Ya\'rubids (I1, V1: '
                          'the Jabrids appointed some of them)',
                reason_zh='自纳卜汉列表另作记录（S203 D6 a）：1406年（胡拜希）、阿布·哈桑、欧麦尔·本·哈塔卜（1480年代）、欧麦尔·谢里夫、穆罕默德·本·伊斯玛仪（1500—1529年）、巴拉卡特·本·穆罕默德与阿卜杜拉·本·穆罕默德诸伊玛目'
                          '时与纳卜汉诸王并据奈兹瓦与内地；于B25与亚鲁比家一并检验（I1、V1：其中数人由贾布尔家任命）', source=W + ';' + AR)
d.add_exclusion(name_en='Emirs of Medina under the Meccan vice-sultans (1408–c. 1550)', name_zh='麦加副苏丹治下之麦地那埃米尔（1408—约1550年）', start=1408, end=1550,
                start_precision='exact', end_precision='circa', region_id=WA, outcome='i5_v1', related_polity_id=MED,
                reason_en='After 1408 the Mamluk sultans appointed and removed the emirs of Medina, who paid for office and needed the consent of the Meccan vice-sultan, and a Mamluk '
                          'garrison was sent each year (enwiki "Sharifate of Medina"): governors of an overlord (V1); the Sharifate of Medina ends in 1408 (S203 D3 a)',
                reason_zh='1408年后马穆鲁克苏丹任免麦地那埃米尔，后者为职位纳款并须得麦加副苏丹认可，且每年派驻马穆鲁克守军（英文维基“麦地那谢里夫国”）：宗主之总督（V1）；麦地那谢里夫国终于1408年（S203 D3 a）', source=W)

# ------------------------------------------------------------------ 8. administrations (W10): none — the Ayyubid, Mamluk and Ottoman provinces of Yemen and the Hejaz are parts
#     of polities in the data; eastern Arabia after 1526 passed to the Ottomans (Lahsa eyalet) and the Banu Khalid (B25).

# ------------------------------------------------------------------ 9. relations
for r in [x for x in d.t['relations'] if x['from_id'] == MEC and x['to_id'] == SAU]:
    pass
REL = [(ZYD, YUF, '', 0, 0, '', '', ''),
       (NAJ, SUL, 'vassal_of', 1109, 1124, 'Al-Mansur ruled as a Sulayhid vassal.', '曼苏尔为苏莱希朝附庸。', 'probable'),
       (SUL, FAT, 'vassal_of', 1047, 1138, 'Da\'is and nominal vassals of the Fatimid imam.', '法蒂玛伊玛目之宣教师与名义附庸。', 'certain'),
       (ZUR, SUL, 'vassal_of', 1083, 1110, 'Tributaries of the Sulayhids.', '苏莱希朝之纳贡者。', 'probable'),
       (ZUR, AYY, 'merged_into', 1174, '', 'Turan-Shah took Aden.', '图兰沙取亚丁。', 'certain'),
       (HMD, AYY, 'merged_into', 1174, '', 'Turan-Shah took San\'a.', '图兰沙取萨那。', 'certain'),
       (MHD, AYY, 'merged_into', 1174, '', 'Turan-Shah took Zabid.', '图兰沙取宰比德。', 'certain'),
       (MHD, NAJ, '', 0, 0, '', '', ''),
       (SLM, NAJ, 'vassal_of', 1069, 1158, 'Paid the Najahids 60,000 dinars a year.', '每年向纳贾赫家纳六万第纳尔。', 'disputed'),
       (SLM, MHD, 'merged_into', 1164, '', 'Abd al-Nabi annexed their lands.', '阿卜杜·纳比并吞其地。', 'disputed'),
       (NAJ, MHD, 'succeeded_by', 1159, '', 'The Mahdids entered Zabid (1159).', '马赫迪家入宰比德（1159年）。', 'probable'),
       (RAS, AYY, 'vassal_of', 1229, 1235, 'Umar acknowledged the Ayyubids until the caliph\'s diploma.', '欧麦尔奉阿尤布家，至得哈里发诏书。', 'probable'),
       (RAS, TAH, 'succeeded_by', 1454, '', 'The Tahirids took Aden.', '塔希尔家取亚丁。', 'certain'),
       (TAH, MAM, 'merged_into', 1517, '', 'The Mamluks took the Tihama and the highlands; Aden held out to 1538.', '马穆鲁克取帖哈麦与高地；亚丁坚守至1538年。', 'probable'),
       (TAH, OTT, 'merged_into', 1538, '', 'Süleyman Pasha took Aden.', '苏莱曼帕夏取亚丁。', 'certain'),
       (ZYD, AYY, '', 0, 0, '', '', ''),
       (ZYD, OTT, 'vassal_of', 1552, 1566, 'Al-Mutahhar as Ottoman sancakbey of the north-west.', '穆塔哈尔为西北之奥斯曼桑贾克贝伊。', 'probable'),
       (ZYD, OTT, 'merged_into', 1572, '', 'After al-Mutahhar\'s death the highlands were Ottoman (fiefs at Kawkaban).', '穆塔哈尔卒后高地归奥斯曼（考卡班为封地）。', 'probable'),
       (UYU, SEL, 'vassal_of', 1081, 1157, 'Acknowledged the Abbasids and the Seljuks.', '奉阿拔斯与塞尔柱。', 'probable'),
       (UYU, SALG, 'merged_into', 1238, '', 'Abu Bakr took Awal.', '阿布·伯克尔取阿瓦勒。', 'disputed'),
       (USF, HOR, 'vassal_of', 1320, 1392, 'Hormuz held Qatif and Awal and received the emirs\' allegiance.', '霍尔木兹据卡提夫与阿瓦勒并受诸埃米尔之效忠。', 'disputed'),
       (USF, JAR, 'succeeded_by', 1392, '', 'The Jarwanids took al-Ahsa.', '贾尔万家取哈萨。', 'disputed'),
       (JAR, HOR, 'vassal_of', 1392, 1417, 'Under the suzerainty of Hormuz.', '在霍尔木兹宗主之下。', 'disputed'),
       (JAB, HOR, '', 0, 0, '', '', ''),
       (MEC, FAT, 'vassal_of', 969, 1171, 'The khutba for the Fatimids (with Abbasid interludes, 1071–1075 and after).', '为法蒂玛朝诵呼图白（间有阿拔斯插曲，1071—1075年及其后）。', 'probable'),
       (MEC, AYY, 'vassal_of', 1201, 1222, 'Qatada recognised by the Ayyubid sultan.', '盖塔达得阿尤布苏丹承认。', 'probable'),
       (MEC, RAS, 'vassal_of', 1232, 1241, 'Rajih under Rasulid suzerainty.', '拉吉赫在拉苏勒宗主之下。', 'probable'),
       (MEC, MAM, 'vassal_of', 1269, 1517, 'Emirs confirmed by the Mamluk sultans (khutba for Baybars from 1269).', '诸埃米尔受马穆鲁克苏丹确认（1269年起为拜巴尔斯诵呼图白）。', 'probable'),
       (MEC, OTT, 'vassal_of', 1517, 1916, 'Emirs invested by the Ottoman sultans.', '诸埃米尔受奥斯曼苏丹册封。', 'certain'),
       (MEC, DIR, 'vassal_of', 1803, 1813, 'Ghalib as a Saudi vassal.', '加利卜为沙特附庸。', 'probable'),
       (MEC, EGY, 'vassal_of', 1813, 1840, 'Muhammad Ali\'s administration of the Hejaz.', '穆罕默德·阿里治理汉志。', 'probable'),
       (MED, FAT, 'vassal_of', 969, 1171, 'The khutba for the Fatimids.', '为法蒂玛朝诵呼图白。', 'probable'),
       (MED, AYY, 'vassal_of', 1171, 1250, 'Close to Ayyubid Egypt (Qasim b. Muhanna, Shihah).', '与阿尤布埃及亲近（卡西姆·本·穆汉纳，希哈赫）。', 'probable'),
       (MED, MAM, 'vassal_of', 1260, 1408, 'Emirs confirmed from Cairo.', '诸埃米尔得开罗确认。', 'probable'),
       (MED, MAM, 'merged_into', 1408, '', 'Medina under the Meccan vice-sultan and Mamluk appointees.', '麦地那归麦加副苏丹与马穆鲁克委任者。', 'probable'),
       (NAB, YAR, 'succeeded_by', 1624, '', 'Nasir b. Murshid took the Nabhani forts.', '纳赛尔·本·穆尔希德取纳卜汉诸堡。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    if not typ:
        continue
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)
d.add_relation(JAB, HOR, 'split_from', start=1439, certainty='disputed', source=W + ';' + AR,
               note_en='The Jabrids took Qatif and Awal from Hormuz (1439).', note_zh='贾布尔家自霍尔木兹手中取卡提夫与阿瓦勒（1439年）。')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags (§7c strict)
CW = [(NAJ, 'Najahid Dynasty', 'same', 'Q1411866', 'Snapshots 1066–1168 (81–215 thousand km²; the polygon takes in much of the highlands) (date_check: the data has 1022–1158 with gaps)', '快照1066—1168年（八万一千至二十一万五千平方公里；多边形含高地大部）（date_check：本数据为1022—1158年，有间断）'),
      (SUL, 'Sulayhid Dynasty', 'same', 'Q2364248', 'Snapshot 1056–1065 (75 thousand km²) (date_check: the data has 1047–1138)', '快照1056—1065年（七万五千平方公里）（date_check：本数据为1047—1138年）'),
      (UYU, 'Uyunid Emirate', 'same', 'Q1448688', 'Snapshots 1072–1235 (73–74 thousand km²)', '快照1072—1235年（七万三千至七万四千平方公里）'),
      (ZUR, 'Zurayid dynasty', 'same', 'Q230385', 'Snapshots 1085–1176 (3.3 thousand km², Aden only)', '快照1085—1176年（三千三百平方公里，仅亚丁）'),
      (NAB, 'Nabhani Dynasty', 'same', 'Q11938308', 'One snapshot 1169–1176 (213 thousand km², a Yemeni polygon) (date_check: the data has 1154–1624)', '仅一快照1169—1176年（二十一万三千平方公里，为也门多边形）（date_check：本数据为1154—1624年）'),
      (RAS, 'Rasulid Dynasty', 'same', 'Q2132267', 'Snapshots 1236–1458 (378 thousand km²)', '快照1236—1458年（三十七万八千平方公里）'),
      (TAH, 'Tahirid Sultanate', 'same', 'Q373981', 'Snapshots 1459–1515 (378 thousand km²) (date_check: the data has 1454–1538)', '快照1459—1515年（三十七万八千平方公里）（date_check：本数据为1454—1538年）'),
      (USF, 'Bahrani Dynasty', 'part', 'Q311341', 'Composite of the Usfurids, Jarwanids and Jabrids, 1260–1520 (74 thousand km²); the S184 screen had matched it to P01409', '乌斯富尔、贾尔万与贾布尔三家之合并体，1260—1520年（七万四千平方公里）；S184筛查误配P01409'),
      (JAR, 'Bahrani Dynasty', 'part', 'Q311341', 'Composite of the Usfurids, Jarwanids and Jabrids, 1260–1520', '乌斯富尔、贾尔万与贾布尔三家之合并体，1260—1520年'),
      (JAB, 'Bahrani Dynasty', 'part', 'Q311341', 'Composite of the Usfurids, Jarwanids and Jabrids, 1260–1520', '乌斯富尔、贾尔万与贾布尔三家之合并体，1260—1520年'),
      (MEC, 'Kingdom of Hejaz', 'contains', 'Q956357', 'Snapshots 1916–1925 (74–434 thousand km²): the last phase of the Sharifate (S203 D2 a)', '快照1916—1925年（七万四千至四十三万四千平方公里）：谢里夫国之最后阶段（S203 D2 a）')]
for pid, nm, rel_, q, en, zh in CW:
    d.set_crosswalk(pid, nm, relation=rel_, wikidata=q, source=CLIO, note_en=en, note_zh=zh)
d.add_flag(MEC, start=1917, end=1920, commons_file='Flag of Hejaz (1917).svg', evidence='attested', source=W, certainty='probable',
           name_en='Flag of the Arab Revolt', name_zh='阿拉伯起义旗',
           note_en='Black, green and white with a red triangle, designed by Mark Sykes and flown by the Hejazi forces (enwiki "Flag of the Arab Revolt")',
           note_zh='黑、绿、白三色带红三角，马克·赛克斯设计，汉志军所用（英文维基“阿拉伯起义旗”）')
d.add_flag(MEC, start=1920, end=1925, commons_file='Flag of Hejaz 1920.svg', evidence='attested', source=W, certainty='probable',
           name_en='Flag of the Kingdom of Hejaz', name_zh='汉志王国旗',
           note_en='The 1920 rearrangement of the Arab Revolt flag shown in the enwiki infobox for 1920–1925', note_zh='英文维基信息框所示1920—1925年之阿拉伯起义旗改版')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region the Ziyadids and Yu'firids (S195), the Ayyubid branches (S201), the atabeg states (S202).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in local wars.', '于地方战事中自保。')
CU = g('C', 'Ordinary output in the Arabic Islamic tradition.', '阿拉伯伊斯兰传统中之一般成就。')
GC = g('C', 'Rule through the house, its slave troops and tribal allies.', '经家族、军奴与部落盟友统治。')
SC = g('C', 'Ordinary for medieval Arabia.', '中世纪阿拉伯之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
VAS = g('D', 'Survives by tribute and a stronger patron.', '依纳贡与强援存续。')
WEAK = g('D', 'Rival claimants and short reigns.', '对立继承者与短暂统治。')
TRB = g('D', 'Bedouin herding and small oases.', '贝都因游牧与小绿洲。')
OAS = g('C', 'Date oases, pearling and the Gulf trade.', '椰枣绿洲、采珠与海湾贸易。')
HAJ = g('C', 'The pilgrimage, Egyptian grain and subsidies.', '朝觐、埃及粮食与补贴。')
HOLY = g('B', 'The Holy City\'s learning, the haram and its scholars.', '圣城之学术、禁寺与诸学者。')
IMAMS = g('C', 'Imams proclaimed by their call, accepted by the tribes.', '伊玛目以号召宣立，为诸部所奉。')
DIV = g('D', 'Rival imams divide the community.', '对立伊玛目分裂社群。')
ZSCH = g('B', 'Zaydi scholarship and law (al-Hadi\'s works).', '栽德派学术与律法（哈迪之著作）。')
SHG = g('C', 'A sharif chosen from the house and confirmed by the overlord.', '自本家推选、经宗主确认之谢里夫。')
RT = {}
RT[NAJ] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, WEAK, SC), CC(AGR, LOCW, CU, TC, GC, SC),
           CC(AGR, LOCW, CU, TC, g('D', 'Viziers and a queen rule for weak kings.', '诸维齐尔与王后代弱主执政。'), SC)]
RT[SUL] = [CC(AGR, g('B', 'Conquered most of Yemen and entered Mecca.', '征服也门大部并入麦加。'), CU, TC, g('C', 'Da\'is ruling for the Fatimid imam.', '代法蒂玛伊玛目统治之宣教师。'), SC),
           CC(AGR, LOCW, CU, TC, GC, SC),
           CC(AGR, LOCW, g('B', 'Arwa\'s patronage and the Ismaili learning of Dhu Jibla.', '阿尔瓦之赞助与吉卜拉之伊斯玛仪学术。'), TC, g('C', 'A queen ruling through her commanders.', '女王经其将领统治。'), SC)]
RT[ZUR] = [CC(g('B', 'Aden\'s port and the Indian Ocean trade.', '亚丁港与印度洋贸易。'), VAS, CU, TC, GC, SC),
           CC(g('B', 'Aden\'s port and the Indian Ocean trade.', '亚丁港与印度洋贸易。'), LOCW, CU, TC, WEAK, SC),
           CC(g('B', 'Aden\'s trade with Egypt, India and China.', '亚丁与埃及、印度、中国之贸易。'), LOCW, CU, TC, GC, SC)]
RT[RAS] = [CC(g('B', 'Aden\'s Red Sea transit trade and palm cultivation.', '亚丁红海转口贸易与椰枣种植。'), g('B', 'Beat the Zaydis and held Mecca at times.', '败栽德派，时据麦加。'),
              g('B', 'Royal scholarship at Zabid and Taizz.', '宰比德与塔伊兹之宫廷学术。'), TC, g('B', 'A centralised fisc with walis in every city.', '各城设瓦利之集中财政。'), SC),
           CC(g('B', 'Aden\'s trade; taxes on averaged harvests.', '亚丁之贸易；按多年平均收成课税。'), LOCW, g('B', 'The Rasulid Hexaglot and the agricultural treatises.', '《拉苏勒六语词典》与农书。'), TC,
              g('B', 'An extensive bureaucracy over the Tihama and the south.', '统辖帖哈麦与南方之庞大官僚。'), SC),
           CC(g('B', 'Ming embassies and Aden\'s trade.', '明朝使节与亚丁之贸易。'), LOCW, g('B', 'Zabid as a centre of learning.', '宰比德为学术中心。'), TC, GC, SC),
           CC(g('C', 'Trade bypassing Aden for Jeddah.', '贸易绕过亚丁改走吉达。'), g('D', 'Slave-soldier revolts.', '军奴叛乱。'), CU, TC, WEAK, g('D', 'Plague and disorder.', '瘟疫与动乱。'))]
RT[TAH] = [CC(AGR, LOCW, CU, TC, GC, SC),
           CC(AGR, g('C', 'Took San\'a; beat off the Portuguese at Aden.', '取萨那；于亚丁击退葡萄牙人。'), g('B', 'The Amiriyya madrasas of Rada\' and Juban.', '拉达与朱班之阿米尔经学院。'), TC, GC, SC),
           CC(g('D', 'Aden and a few fortresses.', '亚丁与少数堡垒。'), g('D', 'Defeated by the Mamluks and the Zaydis.', '为马穆鲁克与栽德派所败。'), CU, TC, WEAK, SC)]
RT[NAB] = [CC(g('C', 'Oases, falaj irrigation and the frankincense road.', '绿洲、法拉吉灌溉与乳香之路。'), LOCW, CU, TC, GC, SC),
           CC(AGR, LOCW, CU, g('C', 'Bahla\'s fort and the aflaj.', '拜赫拉堡与诸法拉吉。'), WEAK, SC),
           CC(AGR, g('D', 'Family wars over Bahla and Maqniyat.', '争夺拜赫拉与马格尼亚特之家族战争。'), g('C', 'Sulayman b. Muzaffar\'s poetry.', '苏莱曼·本·穆扎法尔之诗。'), TC, WEAK, SC)]
RT[UYU] = [CC(OAS, LOCW, CU, TC, GC, SC), CC(OAS, LOCW, CU, TC, WEAK, SC), CC(OAS, g('C', 'Raids into Najd; guard of the pilgrim road.', '袭纳季德；守朝觐之路。'), g('C', 'Ibn al-Muqarrab\'s poetry.', '伊本·穆格拉卜之诗。'), TC, GC, SC),
           CC(OAS, g('D', 'Lost al-Ahsa and Awal.', '失哈萨与阿瓦勒。'), CU, TC, WEAK, SC)]
RT[USF] = [CC(OAS, LOCW, CU, TC, GC, SC), CC(OAS, VAS, CU, TC, WEAK, SC)]
RT[JAR] = [CC(OAS, VAS, CU, TC, GC, SC)]
RT[JAB] = [CC(OAS, LOCW, CU, TC, GC, SC),
           CC(g('B', 'The Gulf trade, Bahrain and expeditions to Oman.', '海湾贸易、巴林与远征阿曼。'), g('B', 'Campaigns in Najd, Oman and the Gulf.', '征战纳季德、阿曼与海湾。'),
              g('C', 'Maliki schools and the first Nabati poetry.', '马立克派学校与最早之纳巴提诗。'), TC, GC, SC),
           CC(OAS, g('D', 'Lost Bahrain and al-Ahsa.', '失巴林与哈萨。'), CU, TC, WEAK, SC)]
RT[ZYD] = [CC(AGR, LOCW, ZSCH, TC, IMAMS, SC), CC(AGR, LOCW, CU, TC, DIV, SC), CC(TRB, VAS, CU, TC, g('D', 'No imam; sharifian lords in their fortresses.', '无伊玛目；谢里夫领主据其堡垒。'), SC),
           CC(AGR, LOCW, g('B', 'Al-Mansur Abdallah\'s learning and the Mutarrifiyya debate.', '曼苏尔·阿卜杜拉之学术与穆塔里菲派之辩。'), TC, IMAMS, SC),
           CC(AGR, g('D', 'Pressed hard by the Rasulids.', '为拉苏勒朝所迫。'), CU, TC, DIV, SC),
           CC(AGR, g('B', 'Beat the Rasulids (1311) and took San\'a.', '败拉苏勒朝（1311年）并取萨那。'), g('B', 'Al-Mu\'ayyad Yahya\'s al-Intisar and Zaydi law.', '穆艾亚德·叶海亚之《胜利》与栽德律法。'), TC, IMAMS, SC),
           CC(AGR, LOCW, g('B', 'Ibn al-Murtada\'s Kitab al-Azhar.', '伊本·穆尔塔达之《花集》。'), TC, DIV, SC),
           CC(AGR, g('C', 'Took Taizz and Lahij; resisted the Ottomans.', '取塔伊兹与拉赫季；抗奥斯曼人。'), CU, TC, IMAMS, SC)]
RT[SLM] = [CC(AGR, VAS, CU, TC, GC, SC)]
RT[HMD] = [CC(AGR, LOCW, CU, TC, WEAK, SC), CC(AGR, g('C', 'Held San\'a; beat the Mahdids.', '守萨那；败马赫迪家。'), CU, TC, GC, SC)]
RT[MHD] = [CC(AGR, g('C', 'Conquered the Tihama; beaten before Aden.', '征服帖哈麦；败于亚丁城下。'), CU, TC, g('C', 'A sectarian community ruled by Ali\'s sons.', '阿里诸子所统之教派社群。'), SC)]
RT[MEC] = [CC(HAJ, LOCW, CU, TC, SHG, SC), CC(HAJ, LOCW, CU, TC, SHG, SC), CC(HAJ, LOCW, CU, TC, SHG, SC), CC(HAJ, VAS, CU, TC, WEAK, SC),
           CC(HAJ, LOCW, CU, TC, SHG, SC), CC(HAJ, LOCW, HOLY, TC, WEAK, SC), CC(g('C', 'Jeddah\'s customs and the pilgrimage.', '吉达关税与朝觐。'), LOCW, HOLY, TC, SHG, SC),
           CC(g('C', 'Jeddah\'s customs and the pilgrimage.', '吉达关税与朝觐。'), LOCW, HOLY, TC, SHG, SC), CC(HAJ, LOCW, HOLY, TC, WEAK, SC),
           CC(HAJ, g('D', 'Taken by the Saudis and the Egyptians.', '为沙特人与埃及人所取。'), CU, TC, WEAK, SC), CC(HAJ, LOCW, HOLY, TC, g('C', 'Emirs beside the Ottoman governors.', '诸埃米尔与奥斯曼总督并立。'), SC),
           CC(g('D', 'British subsidies and a pilgrimage cut by war.', '英国补贴与因战事锐减之朝觐。'), g('C', 'The Arab Revolt with British support; lost to the Ikhwan.', '英国支持下之阿拉伯起义；败于伊赫万。'), CU, TC,
              g('C', 'A kingdom with ministries on the old sharifian base.', '在旧谢里夫基础上设部之王国。'), SC)]
RT[MED] = [CC(HAJ, LOCW, CU, TC, SHG, SC), CC(HAJ, LOCW, CU, TC, SHG, SC), CC(HAJ, VAS, CU, TC, WEAK, SC)]
RSRC = {NAJ: 'enwiki;' + NNAJ, SUL: 'enwiki;' + NSUL, ZUR: 'enwiki;' + NZUR, RAS: 'enwiki;' + NRASU, TAH: 'enwiki;' + NTAH, NAB: 'enwiki;' + AR, UYU: 'enwiki;' + AR,
        USF: 'enwiki;' + AR, JAR: 'enwiki;' + KURN, JAB: 'enwiki;' + AR, ZYD: 'enwiki;' + NRAS, SLM: 'enwiki', HMD: 'enwiki;' + NHAM, MHD: 'enwiki;' + NMAH,
        MEC: 'enwiki;' + BHASH, MED: 'enwiki'}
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

d.save()
