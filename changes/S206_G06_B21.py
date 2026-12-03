"""S206 — S3-G06-B21: Iran 1100–1596. The Muzaffarids, Injuids, Chobanids, the Afrasiyabids of Amol and of Firuzkuh, the Kar-Kiya and Hormuz
re-phased; the Sarbadars (C194), the Mar'ashis (C197), the Baduspanids with the Kujur and Nur branches (C126), the Eshaqvand dynasty (C198),
the Musha'sha' (C200), the khanate of Togha Temür and Amir Vali's Astarabad (C193) added; the Jani Qurbani and the earlier ustandars of Ruyan
recorded `defer`; Kish (X0721) re-tested; Cliopatria's "Hashemite Arab Federation" crosswalked to the Jalayirids.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S206-G06-B21.md. Template: changes/S205_G06_B20.py.
West Asia Rules R1–R8 (standards v1.51). Vassals keeping their own succession and wars: S30 / v1.21 (the Rus model); an overlord's choice of a
prince of the house is investiture (S128, S176 R5); an equal partition among heirs ends the parent polity; a restoration after more than 25 years
is a new polity. The Ilkhanate ends in 1335 (S202), so the puppet khans of the amirs are not polities.
Batch size: 15 legacy phases and 43 legacy ruler rows; 46 phases and about 190 ruler rows after the script (W1 guide about 45 and 200).

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Hormuz (P00480): 'a' c. 1100–1515 (Iranica, Floor: the dynasty from about 1100), nominal end 1622 | 'b' the legacy 1050–1515.
  D2 Sarbadars (C194): 'a' added 1337–1381 (submission of Ali Mu'ayyad to Timur, then his governor), nominal end 1386 | 'b' to 1386 (Bosworth).
  D3 Mar'ashis (C197): 'a' added 1359–1393 and 1404–1584 (the last Mar'ashi ruler murdered 1584), nominal end 1596 | 'b' to 1596 (enwiki).
  D4 Baduspanids (C126): 'a' the united line c. 1108–1453 (gaps 1186–1205, 1381–1390, 1394–1405) and the Kujur (1453–1596) and Nur (1453–1594)
     branches as two polities (equal partition), the earlier ustandars `defer` | 'b' one polity c. 1108–1596 (Kujur as the main line).
  D5 Eshaqvand (C198): 'a' added c. 1365–1536, 1544–1550, 1558–1592 (gaps when the shah gave Biya-pas to outsiders) | 'b' one span 1365–1592.
  D6 Musha'sha' (C200): 'a' added 1441–1508 (Huwayza taken; Safavid conquest), nominal start 1436, nominal end 1924 | 'b' to 1514 (Bosworth).
  D7 Khorasan and Gurgan (C193): 'a' the khanate of Togha Temür (1336–1353) and Amir Vali's Astarabad (1356–1384) added, the Jani Qurbani
     `defer` | 'b' all three recorded (`defer`).
  D8 Afrasiyabids of Firuzkuh (P01410): 'a' from 1403 (Kiya Husayn I pardoned and confirmed), Iskandar-i Shaykhi's Amol (1393–1403) a Timurid
     governorship (V3), nominal start 1393 | 'b' from 1393 (Timur's choice of a prince of the house, investiture).

Run from the repo root:  python changes/S206_G06_B21.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S206')
MUZ, INJ, CHB, AFR, KK, FIR, HOR = ('P00629', 'P00635', 'P00642', 'P00652', 'P00667', 'P01410', 'P00480')
LEGA = [MUZ, INJ, CHB, AFR, KK, FIR, HOR]
DATE = '2026-11-18'
W = 'enwiki'
FA = 'fawiki'
DE = 'dewiki'
WA = 'reg.west_asia'
ILK, TIM, SAF, GH, POR, BAV, BAV2, JAL, KRT, AQ, QQ = ('P00598', 'P00666', 'P00761', 'P00573', 'P00528', 'P00282', 'P01406', 'P00638', 'P00586', 'P00674', 'P00672')
TAG = ('S3-G06-B21 (S206): ', 'S3-G06-B21（S206）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

EREN = 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/'
IRA = 'https://www.iranicaonline.org/articles/'
BW = 'C. E. Bosworth, The New Islamic Dynasties (1996), '
NMUZ, NINJ, NSAR, NBAD, NMUS, NILK = ('bosworth_nid_muzaffarid', 'bosworth_nid_inju', 'bosworth_nid_sarbadar', 'bosworth_nid_baduspanid',
                                      'bosworth_nid_mushasha', 'bosworth_nid_ilkhanid')
IMOZ, IINJ, ICHB, IBAD, IKIA, IHOR = ('iranica_mozaffarids', 'iranica_inju', 'iranica_chobanids', 'iranica_baduspanids', 'iranica_kia', 'iranica_hormuz_ii')
for args in [
        (NMUZ, BW + 'no. 140 "The Muẓaffarids" (read from an online copy)', EREN + '141.php', DATE,
         'Page text read: 713–95/1314–93, southern and western Persia; Muhammad b. Muzaffar 713/1314 (d. 765/1363), Shah-i Shuja 759/1358, Shah Mahmud 765/1364 '
         '(d. 776/1375), Shah-i Shuja again 767/1366, Zayn al-Abidin 786/1384, Shah Mansur 793–5/1391–3, Timurid conquest 795/1393; the Muzaffarids patrons of '
         'Hafiz and Adud al-Din Iji.'),
        (NINJ, BW + 'no. 141 "The Inju\'ids" (read from an online copy)', EREN + '142.php', DATE,
         'Page text read: c. 725–54/c. 1325–53, Fars; Mahmud Shah Inju c. 1325, Mas\'ud Shah 736/1336 contested until 739/1338 by Kay Khusraw, Muhammad 739/1339 '
         '(k. 740/1340), Abu Ishaq 743–54/1343–53 (k. 758/1357), Muzaffarid occupation of Shiraz 754/1353.'),
        (NSAR, BW + 'no. 143 "The Sarbadārids" (read from an online copy)', EREN + '144.php', DATE,
         'Page text read: 737–88/1337–86, western Khurasan; Abd al-Razzaq 737/1337 (printed 1332), Mas\'ud 738/1338, Muhammad Ay Temür 743/1343 (k. 747/1346), '
         'Ali Chishumi 748/1347, Yahya Karawi 752/1351 (k. 759/1357), Khwaja Ali b. Mu\'ayyad 763/1362, Rukn al-Din 778/1376, Khwaja Ali again 781–8/1379–86; '
         'division among Timurid commanders 788/1386; Smith (1970) on the confused chronology.'),
        (NBAD, BW + 'no. 100 "The Bādūspānids" (read from an online copy)', EREN + '101.php', DATE,
         'Page text read: c. 493 to the tenth century/c. 1100 to the sixteenth century, Ruyan and Rustamdar; Nasr b. Shahriwash ruling in 502/1109 ... Iskandar b. '
         'Ziyar 734/1334, Shah Ghazi 761/1360, Qubad 781/1379 (d. 783/1381), Mar\'ashi rule 783–92/1381–90, Tus 792/1390 (d. 796/1394), Timurid occupation, Kayumarth '
         'c. 802/c. 1400, division 857/1453; Kujur and Nur lines to 1590s; unconnected with the preceding ustandars; based on Madelung (EIr).'),
        (NMUS, BW + 'no. 147 "The Musha\'sha\'ids" (read from an online copy)', EREN + '148.php', DATE,
         'Page text read: 839–1342/1435–1924, Arabistan; Sayyid Muhammad b. Falah 839/1435 (d. 870/1466), Sultan Ali his deputy 857–61/1453–7, Sultan Muhsin '
         '870/1466 (d. 905/1500 or c. 914/1508), Falah b. Muhsin (d. 920/1514), Badran 920/1514 ...; independent in the fifteenth century, reduced to submission '
         'when Shah Ismail extended his power into Khuzistan in 920/1514; thereafter walis of the Persian shahs.'),
        (NILK, BW + 'no. 133 "The Il Khānids" (read from an online copy)', EREN + '134.php', DATE,
         'Page text read: 654–754/1256–1353; after Abu Sa\'id (736/1335) Arpa Ke\'ün, Musa, Muhammad; Togha(y) Temür 739–54/1338–53 in control of western Khurasan '
         'and Gurgan, Luqman sporadic claimant 754–90/1353–88; rival khans nominated by the Jalayirid and Chobanid amirs 738–54/1338–53.'),
        (IMOZ, 'P. Wing, "Mozaffarids", Encyclopaedia Iranica (2014; read in full)', IRA + 'mozaffarids/', DATE,
         'Read in full: Mubariz al-Din governor of Yazd 718–736/1318–1335; coins for Taghay Temür (739/1338–9) and Solayman Khan (741/1340–1); Kerman 1340; Shiraz '
         '754/1353; Abbasid investiture and coins in his own name 755/1354; Isfahan 757/1356; Tabriz 760/1359; blinded Ramadan 760/1359; Timur\'s grants 1387; '
         'Shah Mansur killed and the family executed 23 May 1393.'),
        (IINJ, 'J. W. Limbert, "Inju dynasty", Encyclopaedia Iranica (2012; read through the page text)', IRA + 'inju/', DATE,
         'Read: the Inju governors of Fars from Öljaitü; Sharaf al-Din Mahmud Shah executed by Arpa (1336); his sons\' strife; Abu Ishaq; the Injuid school of painting.'),
        (ICHB, 'C. Melville and A. Zaryab, "Chobanids", Encyclopaedia Iranica (1991; read through the page text)', IRA + 'chobanids/', DATE,
         'Read: the Chobanids ruled Azerbaijan, Arran and parts of Anatolia, Mesopotamia and west central Persia from Abu Sa\'id\'s death (30 November 1335) until '
         'Malek Ashraf\'s death (758/1357), first maintaining the fiction of Hülegüid vassalage, then effectively independent.'),
        (IBAD, 'W. Madelung, "Baduspanids", Encyclopaedia Iranica (1988; read in full)', IRA + 'baduspanids/', DATE,
         'Read in full: the earlier ustandars of Ruyan (4th/10th century coins) not in the later pedigree, the name confined to the later dynasty; Nasr b. Shahrivash on '
         'coins of 502/1108–9 and 504/1110–11 under Muhammad Tapar; vassals of the Bavandids; Hazarasp expelled c. 581/1185 and Ruyan given to Hezabr al-Din Khurshid; '
         'Zarrin-Kamar installed by Shah-Ardashir; Mar\'ashi occupation from 782–3/1380–1; Tus 792/1390; Kayumarth from 807/1405 (d. 857/1453); Jahanshah\'s division '
         'of the crown land; the Kujur and Nur lines to 1004/1596 (or 1006/1598) and 1002/1594.'),
        (IKIA, 'Y. Goto, "Kiā or Kār Kiā", Encyclopaedia Iranica (2022; read in full)', IRA + 'kia-kar-kia/', DATE,
         'Read in full: the Kia came to power in Biya-pish in the second half of the 770s/1370s with Mar\'ashi help; Qazvin 781–88/1379–86; Ali Kia killed 791/1389; '
         'Amir Sayyed Mohammad 797–833/1394–1430, Naser 833–51/1430–48, Soltan-Mohammad 851–83/1448–78, Soltan-Ali 883–910/1478–1505, Soltan-Hasan 910–11/1505–6, '
         'Soltan-Ahmad Khan 911–40/1506–33, Khan Ahmad Khan ca. 941–1000/1537–92 (imprisoned 976–86/1568–78); annexation 1000/1592.'),
        (IHOR, 'W. M. Floor, "Hormuz ii. Islamic period", Encyclopaedia Iranica (2004; read in full)', IRA + 'hormuz-ii/', DATE,
         'Read in full: from about 1100 Hormuz the seat of a petty dynasty probably from Oman, vassals of the atabegs of Fars or of Kerman; Qays taken 1228/1229; Ayaz '
         'took power 1296 and moved to Jarun; Tahmtan took Qays and Bahrain (1320); Albuquerque made Jarun tributary (1507) and established Portuguese rule (1515); the '
         'princes remained nominally in power to 1622.'),
        (FA, 'Persian Wikipedia (fa.wikipedia.org), articles read through the API', 'https://fa.wikipedia.org/', DATE,
         'Read (S206): مرعشیان (the Mar\'ashi rulers by period, with Hijri dates), ملوک هرمز, پادوسبانیان, کیاییان, اسحاقوندان.'),
        (DE, 'German Wikipedia (de.wikipedia.org), articles read through the API', 'https://de.wikipedia.org/', DATE,
         'Read (S206): Ormus (Reich), with its list of the old and new kings of Hormuz after Aubin (1953) and Vosoughi (2009).'),
        ('couto_hormuz_1475', 'D. Couto, "The Gulf: a cosmopolitan mobile society – Hormuz, 1475–1515" (read through a search extract)',
         'https://www.researchgate.net/publication/359601389_3_The_Gulf_A_Cosmopolitan_Mobile_Society_-_Hormuz_1475-1515_CE', DATE,
         'Search extract read: Salghur Shah (1475–1505), son of Turanshah II (1436–70/1), came to the throne after a bloody internecine war.')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; hand points where it has none)
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in [
        ('place.sabzevar', 'Sabzevar', '萨卜泽瓦尔', 'Sabzevar', '萨卜泽瓦尔', '36.2125', '57.67638889', 'Q765553', 'Capital of the Sarbadars', '萨尔巴达尔之都'),
        ('place.semnan', 'Semnan', '塞姆南', 'Semnan', '塞姆南', '35.58111111', '53.38333333', 'Q203045', 'Amir Vali\'s base c. 1366–1374', '约1366—1374年埃米尔瓦里之据点'),
        ('place.kojur', 'Kojur', '库朱尔', 'Kojur', '库朱尔', '36.387', '51.722', 'Q16893556',
         'Capital of the Baduspanids from 1346 (Kaju refounded) and of the Kujur branch; hand point (the enwiki API has no coordinates)', '1346年起巴杜斯潘王朝之都（重建卡朱），后为库朱尔支系之都；手定坐标（英文维基API无坐标）'),
        ('place.nur_baladeh', 'Nur (Baladeh)', '努尔（巴拉代）', 'Baladeh', '巴拉代', '36.20055556', '51.80944444', 'Q2633258',
         'The castle of Nur, seat of Kayumarth I (c. 1400) and of the Nur branch of the Baduspanids; Baladeh is the district town', '努尔堡，凯尤马尔斯一世（约1400年）与巴杜斯潘王朝努尔支系之驻地；巴拉代为其地区之镇'),
        ('place.fuman', 'Fuman', '福曼', 'Fuman', '福曼', '37.224', '49.312', 'Q1080363',
         'Seat of the Eshaqvand dynasty to 1572; hand point (the enwiki API has no coordinates)', '伊斯哈格王朝之驻地，至1572年；手定坐标（英文维基API无坐标）'),
        ('place.rasht', 'Rasht', '拉什特', 'Rasht', '拉什特', '37.27444444', '49.58888889', 'Q178373', 'Capital of western Gilan from 1572', '1572年起吉兰西部之都'),
        ('place.hoveyzeh', 'Huwayza', '胡韦扎', 'Hoveyzeh', '霍韦伊泽', '31.46055556', '48.07805556', 'Q888725', 'Seat of the Musha\'sha\' from 1441', '1441年起穆沙沙阿王朝之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IRN', lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
d.set_term('places', 'place.hormuz', lat='27.0675', lon='56.46', wikidata='Q695265', note_en='The kingdom\'s capital: Old Hormuz on the mainland near Minab until 1301, then the island of Jarun (New Hormuz; the point)',
           note_zh='王国之都：1301年前为米纳卜附近大陆上之旧霍尔木兹，其后为哲朗岛（新霍尔木兹；坐标所在）', source=W, reason='coordinates and QID of Hormuz Island (enwiki API)')
d.set_term('places', 'place.gorgan', note_en='Medieval Astarabad (modern Gorgan); seat of Togha Temür\'s governors and of Amir Vali', note_zh='中世纪之阿斯塔拉巴德（今戈尔甘）；脱合帖木儿之总督与埃米尔瓦里之驻地',
           source=W, reason='identify the place as Astarabad')
d.add_term('titles', id='title.sayyid', en='Sayyid', zh='赛义德', gender='m', source=W,
           note_en='Descendant of the Prophet, the style of the sayyid dynasties of the Caspian and Khuzestan (Mar\'ashis, Kar-Kiya, Musha\'sha\')', note_zh='先知之后裔，里海沿岸与胡齐斯坦诸赛义德王朝（马拉什、卡尔-基亚、穆沙沙阿）之称号')
d.add_term('titles', id='title.ustandar', en='Ustandar', zh='乌斯坦达尔', gender='m', source=W,
           note_en='Local title of the rulers of Ruyan (whence Rustamdar); kept untranslated (A.4)', note_zh='鲁扬统治者之地方称号（鲁斯塔姆达尔之名由此而来）；保留原称（A.4）')

def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 1. fields, spans and re-phasing of the existing polities
# Muzaffarids (P00629)
MZ1 = ('The Muzaffarids, a family of Khurasanian Arab origin settled at Maybud near Yazd, in Yazd, Kerman, Fars and Persian Iraq, with their capital at '
       'Shiraz from 1353. Mubariz al-Din Muhammad was the Ilkhanid governor of Yazd from 1318/19 to 1335 (Iranica). Starts in 1335, with Abu Sa\'id\'s death: '
       'his later acknowledgements were nominal (coins for Togha Temür 1338–39 and for the Chobanids\' puppet Suleiman Khan 1340–41). He took Kerman (1340), '
       'Shiraz (1353) and Isfahan (1356), swore allegiance to the Abbasid caliph of Cairo and coined in his own name (1354), and held Tabriz briefly (1359) '
       'before his sons blinded him. Shah Shuja\'s court at Shiraz was the setting of Hafiz. Timur\'s first campaign (1387) left the princes their provinces '
       'as his grantees (investiture). Ends in 1393, when Shah Mansur fell in battle against Timur near Shiraz and the family was executed at Qumisha '
       '(23 May 1393). Nominal start: 1319 (Mubariz al-Din governor of Yazd; Bosworth dates the line from his father\'s death, 1314). '
       + T_A[0] + '1335 (Mahmud Kutubi; the Mawahib-i ilahi; coins).')
MZ1z = ('莫扎法尔王朝，出自呼罗珊阿拉伯人、定居亚兹德附近迈博德之家族，据亚兹德、克尔曼、法尔斯与波斯伊拉克，1353年起都设拉子。穆巴里兹丁·穆罕默德1318/19至1335年为伊儿汗之亚兹德总督（《伊朗百科全书》）。'
        '1335年不赛因卒为始：其后所奉皆属名义（1338—39年为脱合帖木儿、1340—41年为丘拜尼家之傀儡苏莱曼汗铸币）。其取克尔曼（1340年）、设拉子（1353年）与伊斯法罕（1356年），'
        '奉开罗阿拔斯哈里发并以己名铸币（1354年），一度据大不里士（1359年），旋为诸子所刺瞎。沙·舒贾之设拉子宫廷为哈菲兹之舞台。帖木儿初征（1387年）令诸王子以受封者保有其省（属册封）。'
        '1393年终：沙·曼苏尔于设拉子附近战死于帖木儿，全族于库米沙被处死（1393年5月23日）。名义起始：1319年（穆巴里兹丁任亚兹德总督；博斯沃思自其父卒年1314年起计）。'
        + T_A[1] + '1335年（马哈茂德·库图比；《神恩》；钱币）。')
SPN(MUZ, 1, 'enwiki;' + NMUZ + ';' + IMOZ, MZ1, MZ1z, start=1335, end=1393, start_precision='exact', end_precision='exact')
d.set_polity(MUZ, name_en='Muzaffarid dynasty', enwiki='Muzaffarids (Iran)', wikidata='Q877670', present_day_codes='IRN', founder_en='Mubariz al-Din Muhammad', founder_zh='穆巴里兹丁·穆罕默德', source=W)
rp(MUZ, [P(1335, 1353, 'Mubariz al-Din at Yazd and Kerman', '穆巴里兹丁据亚兹德与克尔曼',
           'From Abu Sa\'id\'s death (1335): Yazd, coins for Togha Temür and Suleiman Khan, Kerman (1340), the war with the Injuids, until Shiraz (1353).',
           '自不赛因卒（1335年）起：亚兹德，为脱合帖木儿与苏莱曼汗铸币，克尔曼（1340年），与因朱家之战，至取设拉子（1353年）止。'),
         P(1353, 1359, 'Mubariz al-Din\'s conquests', '穆巴里兹丁之征服',
           'From the conquest of Shiraz (1353): the Abbasid investiture (1354), Shabankara (1355), Isfahan (1356), Tabriz (1359), until his sons blinded him (1359).',
           '自取设拉子（1353年）起：阿拔斯册封（1354年），沙班卡拉（1355年），伊斯法罕（1356年），大不里士（1359年），至为诸子所刺瞎（1359年）止。'),
         P(1359, 1384, 'Shah Shuja', '沙·舒贾',
           'From Shah Shuja\'s accession (1359): the war of the brothers, Shah Mahmud in Shiraz with Jalayirid help (1364–1366), Hafiz, Tabriz (1375), until his death (1384).',
           '自沙·舒贾即位（1359年）起：兄弟之战，沙·马哈茂德借札剌亦儿之助据设拉子（1364—1366年），哈菲兹，大不里士（1375年），至其卒（1384年）止。'),
         P(1384, 1393, 'The princes under Timur', '帖木儿治下之诸王子',
           'From Zayn al-Abidin\'s accession (1384): Timur\'s sack of Isfahan and his grants (1387), Shah Mansur\'s wars with his kinsmen, until the battle of Shiraz (1393).',
           '自宰因·阿比丁即位（1384年）起：帖木儿屠伊斯法罕及其分封（1387年），沙·曼苏尔与宗人之战，至设拉子之战（1393年）止。')], src='enwiki;' + NMUZ)

# Injuids (P00635)
IN1 = ('The Injuids, Persian governors of the Ilkhanid crown estates (injü) in Fars from 1303/04, at Shiraz and later Isfahan. Sharaf al-Din Mahmud Shah '
       'made himself virtually independent under Abu Sa\'id (Bosworth: c. 1325) and was executed by Arpa Ke\'ün. Starts in 1336, when his son Kai-Khusrau '
       'held Shiraz on his own after Arpa\'s fall (Bosworth: Mas\'ud Shah 736/1336); the brothers fought for Fars and the Chobanid Pir Husayn held Shiraz '
       '(1340–1342) while giving Isfahan to Abu Ishaq, a prince of the house (investiture). Abu Ishaq retook Shiraz (1343) and was the first post-Ilkhanid ruler '
       'to coin in his own name; the Injuid school of painting flourished at his court. Ends in 1356, when the Muzaffarids took Isfahan after Shiraz (1353); '
       'Abu Ishaq was executed in 1357 (Iranica: Isfahan 757/1356). Nominal start: 1325 (Bosworth). ' + T_A[0] + '1336 (Shabankarai; coins).')
IN1z = ('因朱家，1303/04年起管理伊儿汗于法尔斯之御产（injü）之波斯总督，据设拉子，后据伊斯法罕。沙拉夫丁·马哈茂德·沙于不赛因时几近独立（博斯沃思：约1325年），为阿儿巴·克温所杀。'
        '1336年为始：阿儿巴败亡后其子凯·霍斯劳自据设拉子（博斯沃思：伊历736年／1336年马苏德·沙）；兄弟争法尔斯，丘拜尼家之皮尔·侯赛因据设拉子（1340—1342年），而以伊斯法罕授本家王子阿布·伊斯哈格（属册封）。'
        '阿布·伊斯哈格收复设拉子（1343年），为后伊儿汗诸主中首以己名铸币者；因朱画派盛于其宫廷。1356年终：莫扎法尔家继设拉子（1353年）后取伊斯法罕；阿布·伊斯哈格1357年被处死（《伊朗百科全书》：伊斯法罕伊历757年／1356年）。'
        '名义起始：1325年（博斯沃思）。' + T_A[1] + '1336年（沙班卡拉伊；钱币）。')
SPN(INJ, 1, 'enwiki;' + NINJ + ';' + IMOZ, IN1, IN1z, start=1336, end=1356, start_precision='exact', end_precision='exact')
d.set_polity(INJ, enwiki='Injuids', wikidata='Q1067513', present_day_codes='IRN', founder_en='Sharaf al-Din Mahmud Shah', founder_zh='沙拉夫丁·马哈茂德·沙', source=W)
rp(INJ, [P(1336, 1343, 'The sons of Mahmud Shah', '马哈茂德·沙诸子',
           'From Kai-Khusrau\'s hold on Shiraz (1336): Mas\'ud Shah and Shams al-Din, the Chobanid Pir Husayn in Shiraz (1340–1342), until Abu Ishaq took Shiraz (1343).',
           '自凯·霍斯劳据设拉子（1336年）起：马苏德·沙与沙姆斯丁，丘拜尼家之皮尔·侯赛因据设拉子（1340—1342年），至阿布·伊斯哈格取设拉子（1343年）止。'),
         P(1343, 1356, 'Abu Ishaq', '阿布·伊斯哈格',
           'From Abu Ishaq\'s conquest of Shiraz (1343): his coins and court, the siege of Yazd (1350–1351), the loss of Shiraz (1353), until the fall of Isfahan (1356).',
           '自阿布·伊斯哈格取设拉子（1343年）起：其钱币与宫廷，围亚兹德（1350—1351年），失设拉子（1353年），至伊斯法罕陷落（1356年）止。')], src='enwiki;' + NINJ)
d.unlink_event('E03265', INJ, reason='The Injuid span now starts in 1336 (Kai-Khusrau\'s hold on Shiraz after Arpa\'s fall); Abu Sa\'id\'s death (1335) is outside it (V33)', source=W)

# Chobanids (P00642)
CB1 = ('The Chobanids, descendants of the Suldus amir Choban, regent of the Ilkhanate until 1327, in Azerbaijan, Arran and west central Persia, with their '
       'capital at Tabriz. Starts in 1338, when Hasan Kucek, Choban\'s grandson, defeated the Jalayirids and took Tabriz (July 1338) and raised Sati Beg and '
       'then Suleiman Khan as khans: the puppets were nominal (the Ilkhanate ends in 1335, S202), and the Chobanids were effectively independent (Iranica). '
       'After Hasan Kucek\'s murder (December 1343) his brother Malek Ashraf eliminated his uncles and ruled through Anushirvan Khan; he failed before Baghdad '
       '(1347) and Shiraz (1350). Ends in 1357, when Jani Beg of the Golden Horde took Tabriz and executed Malek Ashraf. ' + T_A[0] + '1338 (Hafiz-i Abru; coins).')
CB1z = ('丘拜尼家，至1327年任伊儿汗摄政之速勒都思部异密出班之后裔，据阿塞拜疆、阿兰与波斯中西部，都大不里士。1338年为始：出班之孙小哈桑败札剌亦儿家取大不里士（1338年7月），先后立撒迪别与苏莱曼汗为汗：'
        '傀儡属名义（伊儿汗国终于1335年，S202），丘拜尼家实已独立（《伊朗百科全书》）。小哈桑遇害（1343年12月）后其弟马利克·阿什拉夫除诸叔，以阿努希尔万汗为号统治；攻巴格达（1347年）与设拉子（1350年）皆不克。'
        '1357年终：金帐汗国之札尼别取大不里士，处死马利克·阿什拉夫。' + T_A[1] + '1338年（哈菲兹·阿布鲁；钱币）。')
SPN(CHB, 1, 'enwiki;' + ICHB, CB1, CB1z, start=1338, end=1357)
d.set_polity(CHB, enwiki='Chobanids', wikidata='Q1089675', present_day_codes='IRN;AZE', founder_en='Hasan Kucek', founder_zh='小哈桑', source=W)
rp(CHB, [P(1338, 1343, 'Hasan Kucek', '小哈桑',
           'From the capture of Tabriz (1338): Sati Beg and Suleiman Khan, the wars with the Jalayirids and Togha Temür, Pir Husayn in Fars, until his murder (1343).',
           '自取大不里士（1338年）起：撒迪别与苏莱曼汗，与札剌亦儿家及脱合帖木儿之战，皮尔·侯赛因据法尔斯，至其遇害（1343年）止。'),
         P(1343, 1357, 'Malek Ashraf', '马利克·阿什拉夫',
           'From Hasan Kucek\'s death (1343): the struggle with his uncles, Anushirvan Khan, Karanbük (1343), Baghdad (1347), Shiraz (1350), until Jani Beg\'s conquest (1357).',
           '自小哈桑卒（1343年）起：与诸叔之争，阿努希尔万汗，卡兰比克（1343年），巴格达（1347年），设拉子（1350年），至札尼别之征服（1357年）止。')], src='enwiki;' + ICHB)

# Afrasiyabids of Amol (P00652)
AF1 = ('The Afrasiyab (Chulabi) dynasty at Amol in eastern Mazandaran. Starts in 1349, when two sons of Kiya Afrasiyab, commander and brother-in-law of the '
       'Bavandid Hasan II, murdered Hasan (17 April 1349) and Afrasiyab took Amol and perhaps Sari; the nobles of Mazandaran held his rule a usurpation. Ends in '
       '1359, when the sayyid Mir-i Buzurg defeated and killed him and three of his sons near Amol (Iranica "Baduspanids": 760/1359). His son Iskandar-i Shaykhi '
       'governed Amol for Timur 1393–1403 and his grandson founded the line of Firuzkuh (P01410). ' + T_A[0] + '1349 (Awliya-Allah Amuli, Tarikh-i Ruyan).')
AF1z = ('阿莫勒之阿弗拉西亚布（丘拉比）王朝，据马赞德兰东部。1349年为始：巴万德家哈桑二世之统帅兼姻兄基亚·阿弗拉西亚布之二子杀哈桑（1349年4月17日），阿弗拉西亚布取阿莫勒，或兼萨里；马赞德兰贵族视之为篡位。'
        '1359年终：赛义德米尔-伊·布祖尔格于阿莫勒附近败杀之及其三子（《伊朗百科全书》“巴杜斯潘王朝”：伊历760年／1359年）。其子伊斯坎达尔·谢赫1393—1403年为帖木儿治阿莫勒，其孙开菲鲁兹库赫一系（P01410）。'
        + T_A[1] + '1349年（阿夫利亚-阿拉·阿莫利《鲁扬史》）。')
SPN(AFR, 1, 'enwiki;' + IBAD, AF1, AF1z, start=1349, end=1359)
d.set_polity(AFR, qualifier_en='Amol', qualifier_zh='阿莫勒', enwiki='Afrasiyab dynasty', wikidata='Q4896318', present_day_codes='IRN', founder_en='Kiya Afrasiyab', founder_zh='基亚·阿弗拉西亚布', source=W)
rp(AFR, [P(1349, 1359, 'Kiya Afrasiyab at Amol', '基亚·阿弗拉西亚布据阿莫勒',
           'From the murder of Hasan II (1349): the hostility of the Mazandaran nobles and the Baduspanids, Mir-i Buzurg\'s dervishes, until the battle near Amol (1359).',
           '自哈桑二世遇害（1349年）起：马赞德兰贵族与巴杜斯潘家之敌意，米尔-伊·布祖尔格之苦修者，至阿莫勒附近之战（1359年）止。')], src=W)

# Afrasiyabids of Firuzkuh (P01410; D8 a)
FI1 = ('The Afrasiyabid line of Firuzkuh, in the Alborz between Mazandaran and Ray. Kiya Afrasiyab\'s son Iskandar-i Shaykhi governed Amol for Timur (1393–1403), '
       'joined his campaigns in Iraq, Shirvan and Anatolia and rebelled from Firuzkuh: a Timurid governorship, not a restoration (V3; D8 a). Starts in 1403, when '
       'his son Kiya Husayn I surrendered Firuzkuh and was pardoned and confirmed by Timur (a restoration after more than 25 years, so a polity of its own). '
       'Under Shah Rukh and the Turkmens the house held Firuzkuh and Damavand; Kiya Husayn II took Ray and Semnan as the Aq Qoyunlu broke up and defeated the '
       'Timurid governor of Astarabad. Ends in 1504, when Shah Ismail took Gol-e Khan and Firuzkuh and captured Kiya Husayn II at Osta. Nominal start: 1393 '
       '(Iskandar-i Shaykhi governor of Amol). ' + T_A[0] + '1403 (Sharaf al-Din Ali Yazdi, Zafarnama).')
FI1z = ('菲鲁兹库赫之阿弗拉西亚布一系，据马赞德兰与赖伊之间之厄尔布尔士山。基亚·阿弗拉西亚布之子伊斯坎达尔·谢赫为帖木儿治阿莫勒（1393—1403年），随其征伊拉克、希尔万与安纳托利亚，后据菲鲁兹库赫叛：'
        '属帖木儿之总督任，非复国（V3；D8 a）。1403年为始：其子基亚·侯赛因一世献菲鲁兹库赫，获帖木儿赦免与确认（复国距前已逾25年，故另为一政权）。沙哈鲁与突厥曼人治下此家据菲鲁兹库赫与达马万德；'
        '白羊王朝瓦解时基亚·侯赛因二世取赖伊与塞姆南，败帖木儿家之阿斯塔拉巴德总督。1504年终：伊斯玛仪沙取古勒汗与菲鲁兹库赫，于奥斯塔擒基亚·侯赛因二世。名义起始：1393年（伊斯坎达尔·谢赫任阿莫勒总督）。'
        + T_A[1] + '1403年（沙拉夫丁·阿里·亚兹迪《胜利之书》）。')
SPN(FIR, 1, 'enwiki', FI1, FI1z, start=1403, end=1504, start_precision='exact', end_precision='exact')
d.set_polity(FIR, qualifier_en='Firuzkuh', qualifier_zh='菲鲁兹库赫', enwiki='Afrasiyab dynasty', present_day_codes='IRN', founder_en='Kiya Husayn I', founder_zh='基亚·侯赛因一世', source=W)
rp(FIR, [P(1403, 1475, 'Kiya Husayn I at Firuzkuh', '基亚·侯赛因一世据菲鲁兹库赫',
           'From Kiya Husayn I\'s submission to Timur (1403): Firuzkuh and Damavand under Shah Rukh and the Qara Qoyunlu, until Luhrasp is recorded (c. 1475).',
           '自基亚·侯赛因一世降帖木儿（1403年）起：沙哈鲁与黑羊王朝治下据菲鲁兹库赫与达马万德，至卢赫拉斯普见于记载（约1475年）止。'),
         P(1475, 1504, 'Luhrasp and Kiya Husayn II', '卢赫拉斯普与基亚·侯赛因二世',
           'From Luhrasp (c. 1475): Kiya Husayn II\'s conquest of Ray and Semnan, the war with the Timurid governor of Astarabad, until Shah Ismail\'s conquest (1504).',
           '自卢赫拉斯普（约1475年）起：基亚·侯赛因二世取赖伊与塞姆南，与帖木儿家阿斯塔拉巴德总督之战，至伊斯玛仪沙之征服（1504年）止。')], src=W)

# Kar-Kiya (P00667)
KK1 = ('The Kar-Kiya (Kia), a Zaydi sayyid family of eastern Gilan (Biya-pish), with their capital at Lahijan and Ranekuh. Starts c. 1376, when Ali Kiya, '
       'exiled twice to Mazandaran, returned with Mar\'ashi help and took power in Biya-pish (Iranica: the second half of the 770s/1370s; the legacy start was '
       '1370); the Zaydis recognised him as imam. He held Qazvin (1379–1386) and fell at the battle of Rasht (1389). Timur left the Kia in place against tribute '
       '(1404). Under Uzun Hasan the Kia were entrusted with both parts of Gilan (1476); Shah Ismail spent his youth at Lahijan (1494–1499), and in the Safavid '
       'period the Kia were a semi-independent buffer state with their own succession and wars, though Khan Ahmad Khan was held prisoner for ten years '
       '(1568–1578). Ends in 1592, when Shah Abbas I sent Farhad Khan Qaramanlu into Gilan and Khan Ahmad Khan fled to the Ottomans. '
       + T_A[0] + '1376 (Zahir al-Din Mar\'ashi, Tarikh-i Gilan va Daylamistan).')
KK1z = ('卡尔-基亚（基亚）家，吉兰东部（比亚皮什）之栽德派赛义德家族，都拉希詹与拉内库赫。约1376年为始：两度流亡马赞德兰之阿里·基亚借马拉什家之助返而掌比亚皮什（《伊朗百科全书》：伊历770年代后半／1370年代；旧数据始于1370年）；'
        '栽德派奉之为伊玛目。其据加兹温（1379—1386年），战殁于拉什特之战（1389年）。帖木儿令基亚家纳贡而保其位（1404年）。乌宗·哈桑委基亚家统辖吉兰两部（1476年）；伊斯玛仪沙少年寓于拉希詹（1494—1499年），'
        '萨法维时基亚家为自有继承与战事之半独立缓冲国，然汗·艾哈迈德汗曾被囚十年（1568—1578年）。1592年终：阿拔斯一世遣法尔哈德汗·卡拉曼卢入吉兰，汗·艾哈迈德汗奔奥斯曼。'
        + T_A[1] + '1376年（扎希尔丁·马拉什《吉兰与德莱木史》）。')
SPN(KK, 1, 'enwiki;' + IKIA, KK1, KK1z, start=1376, end=1592, start_precision='circa', end_precision='exact')
d.set_polity(KK, enwiki='Kar-Kiya dynasty', wikidata='Q5964522', present_day_codes='IRN', founder_en='Ali Kiya', founder_zh='阿里·基亚', source=W)
rp(KK, [P(1376, 1389, 'Ali Kiya', '阿里·基亚',
          'From Ali Kiya\'s seizure of Biya-pish (c. 1376): Lahijan and Ranekuh, Lasht-e Nesha, Deylaman and Qazvin (1379–1386), until the battle of Rasht (1389).',
          '自阿里·基亚取比亚皮什（约1376年）起：拉希詹与拉内库赫，拉什特-讷沙，德莱曼与加兹温（1379—1386年），至拉什特之战（1389年）止。'),
        P(1389, 1430, 'Hadi Kiya and Amir Sayyed Mohammad', '哈迪·基亚与埃米尔赛义德·穆罕默德',
          'From Hadi Kiya\'s succession (1389): the second generation, tribute to Timur (1404), Deylamestan brought under Zaydi rule, until Naser\'s accession (1430).',
          '自哈迪·基亚继位（1389年）起：第二代，向帖木儿纳贡（1404年），德莱木斯坦归栽德派统治，至纳赛尔即位（1430年）止。'),
        P(1430, 1505, 'Naser, Soltan-Mohammad and Soltan-Ali', '纳赛尔、苏丹-穆罕默德与苏丹-阿里',
          'From Naser\'s accession (1430): Soltan-Mohammad\'s paramountcy in the Caspian provinces, both parts of Gilan under Uzun Hasan (1476), Ismail at Lahijan (1494–1499), until Soltan-Ali\'s deposition (1505).',
          '自纳赛尔即位（1430年）起：苏丹-穆罕默德称雄里海诸省，乌宗·哈桑时统辖吉兰两部（1476年），伊斯玛仪居拉希詹（1494—1499年），至苏丹-阿里被废（1505年）止。'),
        P(1505, 1592, 'Under the Safavids', '萨法维治下',
          'From Soltan-Hasan\'s coup (1505): Soltan-Ahmad Khan, Khan Ahmad Khan\'s minority and his imprisonment (1568–1578), until Shah Abbas\'s conquest of Gilan (1592).',
          '自苏丹-哈桑政变（1505年）起：苏丹-艾哈迈德汗，汗·艾哈迈德汗年幼与被囚（1568—1578年），至阿拔斯沙征服吉兰（1592年）止。')], src='enwiki;' + IKIA)

# Hormuz (P00480; D1 a)
HO1 = ('The kingdom of Hormuz, ruled by a family probably from Oman, at Old Hormuz on the mainland near Minab and from 1301 on the island of Jarun, controlling '
       'the strait and the Gulf trade. Starts c. 1100, when the line of Muhammad Deramku is first recorded as the petty dynasty of Hormuz (Iranica, Floor: "from '
       'about 1100"; D1 a; the legacy start was 1050); the old kings were vassals of the Seljuks of Kerman and of the Salghurid atabegs of Fars with their own '
       'succession and wars (Kish taken in 1229). Mahmud Qalhati (from 1249) began the new line and moved the kingdom\'s weight to Oman and the Gulf; the ghulam '
       'Ayaz took power (1296) and moved the city to Jarun; Qutb al-Din Tahmtan took Kish and Bahrain (c. 1320). Under the Muzaffarids, the Timurids and the '
       'Turkmens Hormuz paid tribute and stayed the great emporium of the Gulf (Ibn Battuta; Abd al-Razzaq Samarqandi 1442; Zheng He\'s fleets). Albuquerque made '
       'Hormuz a Portuguese tributary (September 1507). Ends in 1515, when he returned, built the fortress and placed the kings under the Portuguese captain '
       '(V3). Nominal end: 1622 (the Anglo-Persian capture of Hormuz). ' + T_A[0] + '1229 (Ibn al-Athir and the Persian chronicles on the conquest of Kish).')
HO1z = ('忽里模子（霍尔木兹）王国，统治家族或出自阿曼，先都米纳卜附近大陆之旧霍尔木兹，1301年起都哲朗岛，控扼海峡与海湾贸易。约1100年为始：穆罕默德·德拉姆库一系首见为霍尔木兹之小王朝（《伊朗百科全书》，弗洛尔：“约自1100年”；'
        'D1 a；旧数据始于1050年）；旧王为克尔曼塞尔柱与法尔斯萨鲁尔阿塔伯克之附庸，自有继承与战事（1229年取基什）。马哈茂德·卡尔哈提（1249年起）开新王一系，重心移向阿曼与海湾；古拉姆阿亚兹掌权（1296年），迁城于哲朗；'
        '库特卜丁·塔哈姆坦取基什与巴林（约1320年）。莫扎法尔、帖木儿与突厥曼诸朝时霍尔木兹纳贡而仍为海湾之大商埠（伊本·白图泰；阿卜杜·拉扎克·撒马尔罕迪1442年；郑和船队）。阿尔布开克使霍尔木兹为葡萄牙纳贡国（1507年9月）。'
        '1515年终：其复至，筑要塞，置诸王于葡萄牙司令官之下（V3）。名义终止：1622年（英波联军取霍尔木兹）。' + T_A[1] + '1229年（伊本·艾西尔与波斯编年史记取基什）。')
SPN(HOR, 1, 'enwiki;' + IHOR + ';' + DE, HO1, HO1z, start=1100, end=1515, start_precision='circa', end_precision='exact')
d.set_polity(HOR, enwiki='Kingdom of Hormuz', wikidata='Q2478280', present_day_codes='IRN;OMN;BHR;ARE', founder_en='Muhammad Deramku', founder_zh='穆罕默德·德拉姆库', source=W)
rp(HOR, [P(1100, 1249, 'The old kings', '旧王',
           'From the first record of the Deramku line (c. 1100): vassals of Kerman and Fars, Isa Jashu and Lashkari, the conquest of Kish (1229), until Mahmud Qalhati (1249).',
           '自德拉姆库一系首见（约1100年）起：克尔曼与法尔斯之附庸，伊萨·贾舒与拉什卡里，取基什（1229年），至马哈茂德·卡尔哈提（1249年）止。'),
         P(1249, 1296, 'Mahmud Qalhati and his sons', '马哈茂德·卡尔哈提及其诸子',
           'From Mahmud Qalhati\'s accession (1249): Qalhat and the Omani coast, Marco Polo\'s visits (1272, 1293), the fratricidal wars of his sons, until Ayaz (1296).',
           '自马哈茂德·卡尔哈提即位（1249年）起：卡尔哈特与阿曼海岸，马可·波罗来访（1272年、1293年），诸子相残，至阿亚兹（1296年）止。'),
         P(1296, 1346, 'Ayaz, New Hormuz and Tahmtan', '阿亚兹、新霍尔木兹与塔哈姆坦',
           'From Ayaz\'s seizure of power (1296): the move to Jarun (1301), Gurdan Shah, Tahmtan\'s conquest of Kish and Bahrain, Ibn Battuta\'s visit, until Tahmtan\'s death (1346).',
           '自阿亚兹掌权（1296年）起：迁哲朗（1301年），古尔丹·沙，塔哈姆坦取基什与巴林，伊本·白图泰来访，至塔哈姆坦卒（1346年）止。'),
         P(1346, 1436, 'Turan Shah I to Bahman Shah II', '图兰·沙一世至巴赫曼·沙二世',
           'From Turan Shah I\'s accession (1346): tribute to the Muzaffarids and Timurids, the Timurid raids on Mughistan, the Ming treasure fleets (1414–1433), until Turan Shah II (1436).',
           '自图兰·沙一世即位（1346年）起：向莫扎法尔与帖木儿家纳贡，帖木儿家袭穆吉斯坦，明朝宝船队（1414—1433年），至图兰·沙二世（1436年）止。'),
         P(1436, 1515, 'Turan Shah II, Salghur Shah and the Portuguese', '图兰·沙二世、萨尔古尔·沙与葡萄牙人',
           'From Turan Shah II\'s accession (1436): Abd al-Razzaq\'s visit (1442), Salghur Shah after a war of succession (1475), Albuquerque\'s first attack (1507), until Portuguese rule (1515).',
           '自图兰·沙二世即位（1436年）起：阿卜杜·拉扎克来访（1442年），继承战后之萨尔古尔·沙（1475年），阿尔布开克初攻（1507年），至葡萄牙统治（1515年）止。')], src='enwiki;' + IHOR)

# ------------------------------------------------------------------ 2. adds (S184 C126, C193, C194, C197, C198, C200; chronological by start)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'IRN', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]

# --- Baduspanids, the united line (S184 C126; D4 a)
BSRC = 'enwiki;' + IBAD + ';' + NBAD
BA_EN = ('S184 C126 (S206 D4 a). The Baduspanids, ustandars and later kings of Ruyan and Rustamdar in the western Caspian highlands, with their seat at Kaju, '
         'refounded as Kojur in 1346. The pedigree back to Baduspan, son of Gil Gavbara (enwiki: from 665), is "entirely fictitious" in its earlier part, and the '
         'ustandars of the 10th century do not appear in it (Madelung, Iranica; Bosworth: "unconnected"; recorded `defer`). Starts c. 1108, when Nasr b. Shahrivash '
         'is first recorded on coins of Ruyan acknowledging the Seljuk Muhammad Tapar (Madelung; Bosworth 502/1109); the ustandars were vassals of the Seljuks and '
         'of the Bavandids with their own succession and wars (the Rus model). The first span ends c. 1186, when the Bavandid Shah-Ardashir expelled Hazarasp and '
         'gave Ruyan to his officer Hezabr al-Din Khurshid (c. 581/1185). Nominal start: 665 (the legendary Baduspan I). ' + T_A[0] + '1108 (coins of Nasr b. Shahrivash).')
BA_ZH = ('S184 C126（S206 D4 a）。巴杜斯潘王朝，里海西部山地鲁扬与鲁斯塔姆达尔之乌斯坦达尔，后称王，驻卡朱，1346年重建为库朱尔。其上溯至吉勒·加夫巴拉之子巴杜斯潘之世系（英文维基：自665年）前段“全属虚构”，'
         '10世纪之乌斯坦达尔亦不在其中（马德隆，《伊朗百科全书》；博斯沃思：“无关”；记为defer）。约1108年为始：纳斯尔·本·沙赫里瓦什首见于奉塞尔柱穆罕默德·塔帕尔之鲁扬钱币（马德隆；博斯沃思：伊历502年／1109年）；'
         '诸乌斯坦达尔为塞尔柱与巴万德家之附庸，自有继承与战事（罗斯模式）。第一段约于1186年终：巴万德家沙-阿尔达希尔逐哈扎拉斯普，以鲁扬授其部将赫扎布尔丁·霍尔希德（约伊历581年／1185年）。'
         '名义起始：665年（传说之巴杜斯潘一世）。' + T_A[1] + '1108年（纳斯尔·本·沙赫里瓦什之钱币）。')
BA2 = ('After a gap (1186–1205: Ruyan under the Bavandid appointee Hezabr al-Din Khurshid; the revolt for Bisutun b. Namavar c. 1200 failed), Shah-Ardashir installed '
       'Zarrin-Kamar, grandson of Kay Ka\'us (before 1206; enwiki 1209). Under the Mongols the ustandars held Ruyan with their own succession (Shahragim\'s revolt and '
       'submission); Nasir al-Din Shahriyar refused contact with the Ilkhanid court; after Abu Sa\'id\'s death Jalal al-Dawla Iskandar ruled from Qazvin to Semnan, '
       'executed the Sarbadar Mas\'ud (1344) and founded Kojur (1346). The second span ends in 1381, when the Mar\'ashi Fakhr al-Din killed Qubad at Laktor and '
       'occupied Kojur (Bosworth 783/1381).')
BA2z = ('经中断（1186—1205年：鲁扬在巴万德家所任之赫扎布尔丁·霍尔希德治下；约1200年拥立比苏屯·本·纳马瓦尔之叛未成）后，沙-阿尔达希尔立凯·卡乌斯之孙扎林-卡马尔（1206年前；英文维基作1209年）。'
        '蒙古时诸乌斯坦达尔据鲁扬，自有继承（沙赫拉吉姆之叛与降）；纳西尔丁·沙赫里亚尔拒与伊儿汗宫廷往来；不赛因卒后贾拉勒·道莱·伊斯坎达尔统治自加兹温至塞姆南之地，处死萨尔巴达尔之马苏德（1344年），建库朱尔（1346年）。'
        '第二段于1381年终：马拉什家之法赫鲁丁于拉克托尔杀库巴德，占库朱尔（博斯沃思：伊历783年／1381年）。')
BA3 = ('After a gap (1381–1390: Mar\'ashi rule in Ruyan), the Mar\'ashis set up Sa\'d al-Dawla Tus against Timur and Iskandar-i Shaykhi (1390); Tus joined Timur '
       '(1392) and was murdered by his nephew (1394). The third span ends in 1394.')
BA3z = ('经中断（1381—1390年：马拉什家治鲁扬）后，马拉什家立萨德·道莱·图斯以抗帖木儿与伊斯坎达尔·谢赫（1390年）；图斯投帖木儿（1392年），为其侄所杀（1394年）。第三段于1394年终。')
BA4 = ('After a gap (1394–1405: Timurid occupation; Timur\'s men held most of Rustamdar from 1399/1400, Kayumarth only the castle of Nur and then exile at Shiraz), '
       'Kayumarth b. Bisutun killed the Timurid commander of Nur and recovered Rustamdar (1405); Shah Rukh confirmed him (investiture). He turned Twelver Shi\'i, '
       'fought the Kia of Gilan, Elyas Khwaja of Qom and the Mar\'ashis, and was restored by Shah Rukh after his defeat of 1429. Ends in 1453 with his death: '
       'Jahanshah ordered the crown land divided equally between his sons Iskandar (Kujur) and Ka\'us (Nur), and the house never reunited (an equal partition '
       'among heirs ends the parent polity; D4 a).')
BA4z = ('经中断（1394—1405年：帖木儿家占领；1399/1400年起帖木儿之人据鲁斯塔姆达尔大部，凯尤马尔斯仅保努尔堡，后流寓设拉子）后，凯尤马尔斯·本·比苏屯杀帖木儿家努尔守将，收复鲁斯塔姆达尔（1405年）；沙哈鲁确认之（属册封）。'
        '其改宗十二伊玛目派，与吉兰之基亚家、库姆之埃利亚斯·霍贾及马拉什家交战，1429年败后由沙哈鲁复其位。1453年其卒而终：贾汗·沙令其御产由其子伊斯坎达尔（库朱尔）与卡乌斯（努尔）均分，此家遂不复统一（继承人均分即终结母政权；D4 a）。')
BAD = add('bad', {'name_en': 'Baduspanid dynasty', 'name_zh': '巴杜斯潘王朝', 'enwiki': 'Baduspanids', 'wikidata': 'Q6395203', 'founder_en': 'Nasr b. Shahrivash', 'founder_zh': '纳斯尔·本·沙赫里瓦什'},
          [SP(1108, 1186, BSRC, BA_EN, BA_ZH, cert='probable', sp='circa', ep='circa'),
           SP(1205, 1381, BSRC, BA2, BA2z, cert='disputed', sp='circa', ep='exact', tag=False),
           SP(1390, 1394, BSRC, BA3, BA3z, cert='probable', tag=False),
           SP(1405, 1453, BSRC, BA4, BA4z, cert='probable', tag=False)],
          [P(1108, 1186, 'Ustandars under the Seljuks and Bavandids', '塞尔柱与巴万德家治下之乌斯坦达尔',
             'From Nasr b. Shahrivash\'s coins (c. 1108): Shahrivash and the Bavandid Shah Ghazi Rustam, Kay Ka\'us against the Nizaris, until Hazarasp\'s expulsion (c. 1186).',
             '自纳斯尔·本·沙赫里瓦什之钱币（约1108年）起：沙赫里瓦什与巴万德家沙·加齐·鲁斯塔姆，凯·卡乌斯抗尼扎里派，至哈扎拉斯普被逐（约1186年）止。'),
           P(1205, 1334, 'Zarrin-Kamar to Ziyar', '扎林-卡马尔至齐亚尔',
             'From Zarrin-Kamar\'s installation (c. 1205): Bisutun\'s war in Gilan, Namavar, Shahragim under the Mongols, Shahriyar\'s campaigns in Daylam, until Iskandar\'s accession (1334).',
             '自扎林-卡马尔受立（约1205年）起：比苏屯征吉兰，纳马瓦尔，蒙古治下之沙赫拉吉姆，沙赫里亚尔征德莱木，至伊斯坎达尔即位（1334年）止。'),
           P(1334, 1381, 'Jalal al-Dawla Iskandar and Kojur', '贾拉勒·道莱·伊斯坎达尔与库朱尔',
             'From Iskandar\'s accession (1334): expansion to Qazvin and Semnan, the Sarbadar Mas\'ud executed (1344), Kojur founded (1346), Shah Ghazi and Qubad, until the Mar\'ashi conquest (1381).',
             '自伊斯坎达尔即位（1334年）起：扩至加兹温与塞姆南，处死萨尔巴达尔之马苏德（1344年），建库朱尔（1346年），沙·加齐与库巴德，至马拉什家征服（1381年）止。'),
           P(1390, 1394, 'Sa\'d al-Dawla Tus', '萨德·道莱·图斯',
             'From Tus\'s installation by the Mar\'ashis (1390): his defection to Timur (1392) and the conquest of Mazandaran (1393), until his murder (1394).',
             '自马拉什家立图斯（1390年）起：其投帖木儿（1392年）与马赞德兰之征服（1393年），至其遇害（1394年）止。'),
           P(1405, 1453, 'Kayumarth I', '凯尤马尔斯一世',
             'From Kayumarth\'s recovery of Rustamdar (1405): Shah Rukh\'s favour, Twelver Shi\'ism, wars with the Kia, Qom and the Mar\'ashis, until his death (1453).',
             '自凯尤马尔斯收复鲁斯塔姆达尔（1405年）起：沙哈鲁之恩宠，十二伊玛目派，与基亚家、库姆及马拉什家之战，至其卒（1453年）止。')],
          BSRC, TAG[0] + 'S184 C126 (D4 a)')

# --- Khanate of Togha Temür (S184 C193; D7 a)
TT_EN = ('S184 C193 (S206 D7 a). The khanate of Togha Temür, a descendant of Chinggis Khan\'s brother Qasar and chief of the Chete nomads between Astarabad and '
         'Kalpush, in Gurgan and western Khorasan. Starts in 1336, when the governor of Khurasan proclaimed him khan a few months after Abu Sa\'id\'s death and the '
         'princes of the east coined in his name (enwiki); he failed in the west (Soltaniyeh, 1337; the Chobanid and Jalayirid alliances of 1339–1340) but ruled '
         'Gurgan, western Khurasan and, through the Bavandid Hasan II, Mazandaran, with the Jani Qurbani of Arghun Shah as his main support and the Karts as '
         'tributaries until 1349 (Bosworth: 739–54/1338–53 "in control of western Khurasan and Gurgan"). He is not a puppet of the amirs, so his realm is a '
         'polity of its own and not the Ilkhanate (which ends in 1335, S202). Ends in 1353, when the Sarbadar Yahya Karavi murdered him in his camp near '
         'Astarabad (November or December 1353). ' + T_A[0] + '1336 (coins in his name).')
TT_ZH = ('S184 C193（S206 D7 a）。脱合帖木儿汗国。脱合帖木儿为成吉思汗之弟合撒儿之后裔，阿斯塔拉巴德与卡尔普什间切特游牧部之首领，据戈尔甘与呼罗珊西部。1336年为始：不赛因卒后数月，呼罗珊总督立之为汗，东方诸侯以其名铸币（英文维基）；'
         '其西进失利（苏丹尼耶，1337年；1339—1340年与丘拜尼家及札剌亦儿家之盟），然统治戈尔甘、呼罗珊西部，并经巴万德家哈桑二世据马赞德兰，以阿尔浑沙之札尼·库尔班尼部为主要支柱，卡尔特家纳贡至1349年'
         '（博斯沃思：伊历739—754年／1338—1353年“控制呼罗珊西部与戈尔甘”）。其非诸异密之傀儡，故其国另为一政权，非伊儿汗国（伊儿汗国终于1335年，S202）。'
         '1353年终：萨尔巴达尔之叶海亚·卡拉维于阿斯塔拉巴德附近之营帐杀之（1353年11月或12月）。' + T_A[1] + '1336年（以其名所铸钱币）。')
TTK = add('tt', {'name_en': 'Khanate of Togha Temür', 'name_zh': '脱合帖木儿汗国', 'enwiki': 'Togha Temür', 'wikidata': 'Q3180937', 'founder_en': 'Togha Temür', 'founder_zh': '脱合帖木儿'},
          [SP(1336, 1353, 'enwiki;' + NILK, TT_EN, TT_ZH, cert='probable', sp='circa', ep='exact')],
          [P(1336, 1353, 'Togha Temür in Gurgan and Khurasan', '脱合帖木儿据戈尔甘与呼罗珊',
             'From his proclamation (1336): the western campaigns (1337, 1339), the Sarbadar revolt and the loss of Gurgan (1340–1344), the recovery after 1344, until his murder (1353).',
             '自其称汗（1336年）起：西征（1337年、1339年），萨尔巴达尔之叛与失戈尔甘（1340—1344年），1344年后之恢复，至其遇害（1353年）止。')],
          'enwiki;' + NILK, TAG[0] + 'S184 C193 (D7 a)')

# --- Sarbadars (S184 C194; D2 a)
SA_EN = ('S184 C194 (S206 D2 a). The Sarbadars of Sabzevar (Bayhaq) in western Khurasan, a state of secular leaders and Shi\'i dervishes without a dynasty, the '
         'leadership going to the strongest. Starts in 1337, when Abd al-Razzaq, who had killed an official of Togha Temür\'s governor at Bashtin, took Sabzevar '
         'and coined as amir (Bosworth 737/1337, printed "1332"; enwiki). Mas\'ud made peace with Togha Temür (nominal; coins in his name), shared power with the '
         'dervish Hasan Juri, took Nishapur, Jajarm, Damghan, Simnan and Gurgan (1340–1342), lost at Zava (1342) and fell in Mazandaran (1344); Yahya Karavi killed '
         'Togha Temür (1353); Khwaja Ali Mu\'ayyad (from 1362) made Twelver Shi\'ism the state religion. Ends in 1381, when Ali Mu\'ayyad, besieged by Amir Vali, '
         'submitted to Timur at Nishapur and was confirmed as his governor of Sabzevar, joining his campaigns (V3; D2 a). Nominal end: 1386 (Ali Mu\'ayyad\'s death '
         'and the division of the lands among Timurid commanders; Bosworth). ' + T_A[0] + '1337 (coins of Abd al-Razzaq).')
SA_ZH = ('S184 C194（S206 D2 a）。呼罗珊西部萨卜泽瓦尔（拜哈克）之萨尔巴达尔，世俗首领与什叶派苦修者之政权，无王朝，强者为首。1337年为始：于巴什廷杀脱合帖木儿总督属官之阿卜杜·拉扎克取萨卜泽瓦尔，以埃米尔铸币'
         '（博斯沃思：伊历737年／1337年，印作“1332”；英文维基）。马苏德与脱合帖木儿议和（属名义；以其名铸币），与苦修者哈桑·朱里分权，取内沙布尔、贾杰尔姆、达姆甘、塞姆南与戈尔甘（1340—1342年），败于扎瓦（1342年），'
         '殁于马赞德兰（1344年）；叶海亚·卡拉维杀脱合帖木儿（1353年）；霍贾·阿里·穆阿亚德（1362年起）立十二伊玛目派为国教。1381年终：为埃米尔瓦里所围之阿里·穆阿亚德于内沙布尔降帖木儿，受任为萨卜泽瓦尔总督，随其出征（V3；D2 a）。'
         '名义终止：1386年（阿里·穆阿亚德卒，其地分属帖木儿诸将；博斯沃思）。' + T_A[1] + '1337年（阿卜杜·拉扎克之钱币）。')
SAR = add('sar', {'name_en': 'Sarbadars', 'name_zh': '萨尔巴达尔', 'enwiki': 'Sarbadars', 'wikidata': 'Q1931074', 'founder_en': 'Abd al-Razzaq', 'founder_zh': '阿卜杜·拉扎克'},
          [SP(1337, 1381, 'enwiki;' + NSAR, SA_EN, SA_ZH, cert='probable')],
          [P(1337, 1344, 'Abd al-Razzaq, Mas\'ud and Hasan Juri', '阿卜杜·拉扎克、马苏德与哈桑·朱里',
             'From the rising at Sabzevar (1337): Mas\'ud and the dervish Hasan Juri, the defeat of the Jani Qurbani and Togha Temür (1340), Zava (1342), until Mas\'ud\'s death in Mazandaran (1344).',
             '自萨卜泽瓦尔起事（1337年）起：马苏德与苦修者哈桑·朱里，败札尼·库尔班尼部与脱合帖木儿（1340年），扎瓦（1342年），至马苏德殁于马赞德兰（1344年）止。'),
           P(1344, 1362, 'Contested leadership', '首领之争',
             'From Ay Temür\'s accession (1344): Shams al-Din Ali\'s reforms, Yahya Karavi\'s murder of Togha Temür (1353), Haydar Qassab and Hasan Damghani, until Ali Mu\'ayyad took Sabzevar (1362).',
             '自艾·帖木儿继立（1344年）起：沙姆斯丁·阿里之改革，叶海亚·卡拉维杀脱合帖木儿（1353年），海达尔·卡萨卜与哈桑·达姆加尼，至阿里·穆阿亚德取萨卜泽瓦尔（1362年）止。'),
           P(1362, 1381, 'Khwaja Ali Mu\'ayyad', '霍贾·阿里·穆阿亚德',
             'From Ali Mu\'ayyad\'s seizure of Sabzevar (1362): Twelver Shi\'ism, the wars with the Karts, Rukn al-Din\'s dervish regime (1376–1379), until his submission to Timur (1381).',
             '自阿里·穆阿亚德取萨卜泽瓦尔（1362年）起：十二伊玛目派，与卡尔特家之战，鲁肯丁之苦修者政权（1376—1379年），至其降帖木儿（1381年）止。')],
          'enwiki;' + NSAR, TAG[0] + 'S184 C194 (D2 a)')

# --- Amir Vali's Astarabad (S184 C193; D7 a)
AV_EN = ('S184 C193 (S206 D7 a). The emirate of Amir Vali, son of Togha Temür\'s governor of Astarabad Shaykh Ali Hindu, in Astarabad, Bistam, Damghan and Semnan. '
         'Starts in 1356, when he took Astarabad from the Sarbadars after raiding from Mazandaran in the name of Togha Temür\'s son Luqman, whom he then sent away '
         'to rule in his own name (enwiki "Amir Vali"; the date of his first conquest is uncertain). He lost Astarabad to Ali Mu\'ayyad c. 1366 but kept his realm '
         'from Semnan, fought the Jalayirid Uways near Ray, retook Astarabad by 1374 and besieged Sabzevar (1380, 1381). Ends in 1384, when Timur invaded Gurgan '
         'and Amir Vali fled to the Jalayirids; Timur gave Astarabad to Luqman as his vassal. ' + T_A[0] + '1356 (Hafiz-i Abru; Abd al-Razzaq Samarqandi).')
AV_ZH = ('S184 C193（S206 D7 a）。埃米尔瓦里之国。埃米尔瓦里为脱合帖木儿之阿斯塔拉巴德总督谢赫·阿里·欣杜之子，据阿斯塔拉巴德、比斯塔姆、达姆甘与塞姆南。1356年为始：其以脱合帖木儿之子鲁格曼之名自马赞德兰袭扰，'
         '自萨尔巴达尔手中取阿斯塔拉巴德，随即遣走鲁格曼，以己名统治（英文维基“埃米尔瓦里”；其初次取城之年不确）。约1366年失阿斯塔拉巴德于阿里·穆阿亚德，然据塞姆南保其国，于赖伊附近与札剌亦儿家乌维斯交战，'
         '1374年前收复阿斯塔拉巴德，围萨卜泽瓦尔（1380年、1381年）。1384年终：帖木儿入戈尔甘，埃米尔瓦里奔札剌亦儿家；帖木儿以阿斯塔拉巴德授鲁格曼为其附庸。' + T_A[1] + '1356年（哈菲兹·阿布鲁；阿卜杜·拉扎克·撒马尔罕迪）。')
AVA = add('av', {'name_en': 'Emirate of Astarabad', 'name_zh': '阿斯塔拉巴德埃米尔国', 'qualifier_en': 'Amir Vali', 'qualifier_zh': '埃米尔瓦里',
                 'enwiki': 'Amir Vali', 'wikidata': 'Q793834', 'founder_en': 'Amir Vali', 'founder_zh': '埃米尔瓦里'},
          [SP(1356, 1384, W, AV_EN, AV_ZH, cert='disputed', sp='circa', ep='exact')],
          [P(1356, 1384, 'Amir Vali', '埃米尔瓦里',
             'From the capture of Astarabad (c. 1356): Bistam and Damghan, the loss of Astarabad and Semnan (c. 1366–1374), the sieges of Sabzevar, until Timur\'s conquest of Gurgan (1384).',
             '自取阿斯塔拉巴德（约1356年）起：比斯塔姆与达姆甘，失阿斯塔拉巴德而据塞姆南（约1366—1374年），围萨卜泽瓦尔，至帖木儿征服戈尔甘（1384年）止。')],
          W, TAG[0] + 'S184 C193 (D7 a)')

# --- Mar'ashis (S184 C197; D3 a)
MSRC = 'enwiki;' + FA + ';' + IBAD
MA_EN = ('S184 C197 (S206 D3 a). The Mar\'ashis, a Twelver Shi\'i sayyid family of Mazandaran, founders of a dervish order, with their capitals at Sari and Amol. '
         'Starts in 1359, when the followers of Qavam al-Din (Mir-i Buzurg) defeated and killed Kiya Afrasiyab near Amol (Iranica "Baduspanids": 760/1359); he '
         'took Sari from the Jalali family and gave Sari to Kamal al-Din and Amol to Rida al-Din (1362), keeping the spiritual lead until his death (1379; fawiki '
         '784/1382). The sayyids took Rustamdar (1381), Qazvin for a time and Astarabad, and helped the Kia into Gilan. The first span ends in 1393, when Timur '
         'conquered Mazandaran and deported the sayyids to Transoxiana. ' + T_A[0] + '1359 (Zahir al-Din Mar\'ashi, Tarikh-i Tabaristan).')
MA_ZH = ('S184 C197（S206 D3 a）。马拉什家，马赞德兰之十二伊玛目派赛义德家族，一苦修教团之创立者，都萨里与阿莫勒。1359年为始：卡瓦姆丁（米尔-伊·布祖尔格）之信徒于阿莫勒附近败杀基亚·阿弗拉西亚布（《伊朗百科全书》“巴杜斯潘王朝”：伊历760年／1359年）；'
         '其自贾拉利家取萨里，以萨里授卡马勒丁、阿莫勒授里达丁（1362年），自保精神领袖之位至卒（1379年；波斯文维基作伊历784年／1382年）。诸赛义德取鲁斯塔姆达尔（1381年），一度据加兹温，并取阿斯塔拉巴德，助基亚家入吉兰。'
         '第一段于1393年终：帖木儿征服马赞德兰，徙诸赛义德于河中。' + T_A[1] + '1359年（扎希尔丁·马拉什《塔巴里斯坦史》）。')
MA2 = ('After a gap (1393–1404: the sayyids in exile; Iskandar-i Shaykhi held Amol and Jamshid Qarin Ghuri Sari for Timur), Timur gave Amol to Sayyid Ali, son of '
       'Kamal al-Din, after Iskandar\'s death (1403/04), and Shah Rukh let the exiles return (1406): a prince of the house chosen by the overlord (investiture). '
       'The Sari line, recognised by Shah Rukh, the Qara Qoyunlu and the Aq Qoyunlu, led the house against the rival line of Amol; Aqa Rustam Ruzafzun, the '
       'Mar\'ashis\' commander, killed Mir Kamal al-Din II and ruled in his own name under the Uzbek Shibani Khan (1507–1511), while Mir Ali held Amol (an internal '
       'takeover, a phase); Shah Ismail granted Mazandaran to Mir Ali (1514), and the later sayyids ruled as Safavid vassals with their own succession, the shahs '
       'confirming or appointing princes of the house. Ends in 1584, when Mir Husayn Khan, the last Mar\'ashi ruler, was murdered; Malek Muhammad of Kujur then '
       'overran Mazandaran (Madelung). Nominal end: 1596 (Farhad Khan\'s occupation of Mazandaran for Shah Abbas I; enwiki).')
MA2z = ('经中断（1393—1404年：诸赛义德流亡；伊斯坎达尔·谢赫与贾姆希德·卡林·古里为帖木儿据阿莫勒与萨里）后，伊斯坎达尔死后帖木儿以阿莫勒授卡马勒丁之子赛义德·阿里（1403/04年），沙哈鲁许流亡者归（1406年）：'
        '宗主于本家择立王子（属册封）。萨里一系受沙哈鲁、黑羊与白羊王朝承认，领全家以抗阿莫勒一系；马拉什家统帅阿加·鲁斯塔姆·鲁扎夫宗杀米尔·卡马勒丁二世，于乌兹别克昔班尼汗宗主下以己名统治（1507—1511年），'
        '而米尔·阿里据阿莫勒（内部夺权，作一阶段）；伊斯玛仪沙以马赞德兰授米尔·阿里（1514年），其后诸赛义德为萨法维附庸，自有继承，诸沙确认或择立本家王子。1584年终：末代马拉什统治者米尔·侯赛因汗遇害；'
        '其后库朱尔之马利克·穆罕默德蹂躏马赞德兰（马德隆）。名义终止：1596年（法尔哈德汗为阿拔斯一世占马赞德兰；英文维基）。')
MAR = add('mar', {'name_en': 'Mar\'ashi dynasty', 'name_zh': '马拉什王朝', 'enwiki': 'Mar\'ashis', 'wikidata': 'Q117208', 'founder_en': 'Mir-i Buzurg', 'founder_zh': '米尔-伊·布祖尔格'},
          [SP(1359, 1393, MSRC, MA_EN, MA_ZH, cert='probable'),
           SP(1404, 1584, MSRC, MA2, MA2z, cert='probable', sp='circa', ep='exact', tag=False)],
          [P(1359, 1393, 'Mir-i Buzurg and Kamal al-Din', '米尔-伊·布祖尔格与卡马勒丁',
             'From the victory near Amol (1359): Sari taken from the Jalalis, Kamal al-Din at Sari (1362), Rustamdar (1381), Qazvin and Astarabad, until Timur\'s conquest (1393).',
             '自阿莫勒附近之胜（1359年）起：自贾拉利家取萨里，卡马勒丁据萨里（1362年），鲁斯塔姆达尔（1381年），加兹温与阿斯塔拉巴德，至帖木儿征服（1393年）止。'),
           P(1404, 1452, 'Restoration under Shah Rukh', '沙哈鲁治下之复国',
             'From Sayyid Ali\'s return to Amol (c. 1404): the Sari and Amol lines, Murtaza and Muhammad under Shah Rukh, until Abd al-Karim I\'s accession (1452).',
             '自赛义德·阿里归阿莫勒（约1404年）起：萨里与阿莫勒两系，沙哈鲁治下之穆尔塔扎与穆罕默德，至阿卜杜·卡里姆一世即位（1452年）止。'),
           P(1452, 1504, 'Under the Turkmens', '突厥曼诸朝治下',
             'From Abd al-Karim I\'s accession (1452): Abdallah, the war of Zayn al-Abidin and Abd al-Karim II under Uzun Hasan, Mir Shams al-Din, until his death (c. 1504).',
             '自阿卜杜·卡里姆一世即位（1452年）起：阿卜杜拉，乌宗·哈桑治下宰因·阿比丁与阿卜杜·卡里姆二世之争，米尔·沙姆斯丁，至其卒（约1504年）止。'),
           P(1504, 1584, 'Ruzafzun and the Safavid shahs', '鲁扎夫宗与萨法维诸沙',
             'From Mir Kamal al-Din II\'s accession (c. 1504): Aqa Rustam Ruzafzun\'s usurpation (1507–1511), Mir Ali and the later sayyids as Safavid vassals, until Mir Husayn Khan\'s murder (1584).',
             '自米尔·卡马勒丁二世继位（约1504年）起：阿加·鲁斯塔姆·鲁扎夫宗篡位（1507—1511年），米尔·阿里与后来诸赛义德为萨法维附庸，至米尔·侯赛因汗遇害（1584年）止。')],
          MSRC, TAG[0] + 'S184 C197 (D3 a)')

# --- Eshaqvand dynasty (S184 C198; D5 a)
ESRC = 'enwiki;' + IKIA
IS_EN = ('S184 C198 (S206 D5 a). The Eshaqvand (Ishaqid) dynasty, Shafi\'i Sunni amirs of Fuman in western Gilan (Biya-pas), rivals of the Kar-Kiya of Biya-pish. '
         'Starts c. 1365, when Amira Dubbaj is first recorded as ruler of Fuman, Masuleh and Tulam on the arrival of the Kia (766/1364–65; enwiki); he shared in the '
         'defeat of the Kia at Rasht (1389). The house paid tribute to Timur (1403–1405), took Rasht from the Tijaspis (1460), was subordinated by Uzun Hasan to the '
         'Kia (1476), sacked Lahijan (1507) and defied Shah Ismail. The first span ends in 1536, when Amira Dubbaj (Muzaffar Sultan), who had joined Suleiman the '
         'Magnificent, was burnt alive at Tabriz and Rasht fell to the ruler of Kuhdum. ' + T_A[0] + '1365 (Zahir al-Din Mar\'ashi, Tarikh-i Gilan va Daylamistan).')
IS_ZH = ('S184 C198（S206 D5 a）。伊斯哈格王朝（伊斯哈格万德家），吉兰西部（比亚帕斯）福曼之沙斐仪派逊尼埃米尔，比亚皮什卡尔-基亚家之对手。约1365年为始：基亚家到来时（伊历766年／1364—65年）阿米拉·杜巴吉首见为福曼、马苏莱与图拉姆之主（英文维基）；'
         '其参与拉什特之败基亚家（1389年）。此家向帖木儿纳贡（1403—1405年），自蒂贾斯皮家取拉什特（1460年），为乌宗·哈桑置于基亚家之下（1476年），劫拉希詹（1507年），抗伊斯玛仪沙。第一段于1536年终：'
         '投苏莱曼大帝之阿米拉·杜巴吉（穆扎法尔·苏丹）于大不里士被焚，拉什特为库赫杜姆之主所得。' + T_A[1] + '1365年（扎希尔丁·马拉什《吉兰与德莱木史》）。')
IS2 = ('After a gap (1536–1544: Rasht under Sultan Muhammad of Kuhdum; Shah Tahmasp gave Biya-pas to the infant Khan Ahmad Khan of Biya-pish, 1538), the people '
       'invited Amira Shahrukh, a kinsman of the house, to rule Fuman (1543–44). The second span ends c. 1550, when the shah had him burnt at Tabriz.')
IS2z = ('经中断（1536—1544年：拉什特在库赫杜姆之苏丹·穆罕默德治下；塔赫玛斯普沙以比亚帕斯授比亚皮什之幼主汗·艾哈迈德汗，1538年）后，民众迎本家宗人阿米拉·沙赫鲁赫治福曼（1543—44年）。第二段约于1550年终：沙于大不里士焚之。')
IS3 = ('After a gap (1550–1558: anarchy in Fuman), Shah Tahmasp appointed Sultan Mahmud, son of Muzaffar Sultan, with Khan Ahmad Khan as his guardian (1558; '
       'investiture); after Mahmud\'s death the shah gave western Gilan to his son Jamshid Khan, who moved the capital to Rasht (1572–73). Mirza Kamran of Kuhdum\'s '
       'coup (1581) lasted under a year before the shah restored Muhammad Amin Khan; his brother Ibrahim Khan held Fuman. Ends in 1592, when Shah Abbas I '
       'annexed Gilan.')
IS3z = ('经中断（1550—1558年：福曼无主而乱）后，塔赫玛斯普沙立穆扎法尔·苏丹之子苏丹·马哈茂德，以汗·艾哈迈德汗为其监护（1558年；属册封）；马哈茂德死后沙以吉兰西部授其子贾姆希德汗，后者迁都拉什特（1572—73年）。'
        '库赫杜姆之米尔扎·卡姆兰政变（1581年）不足一年，沙即复立穆罕默德·阿明汗；其弟易卜拉欣汗据福曼。1592年终：阿拔斯一世吞并吉兰。')
ISH = add('ish', {'name_en': 'Eshaqvand dynasty', 'name_zh': '伊斯哈格王朝', 'enwiki': 'Eshaqvand dynasty', 'wikidata': 'Q5686050', 'founder_en': 'Amira Dubbaj', 'founder_zh': '阿米拉·杜巴吉'},
          [SP(1365, 1536, ESRC, IS_EN, IS_ZH, cert='probable', sp='circa', ep='exact'),
           SP(1544, 1550, ESRC, IS2, IS2z, cert='probable', sp='circa', ep='circa', tag=False),
           SP(1558, 1592, ESRC, IS3, IS3z, cert='probable', tag=False)],
          [P(1365, 1460, 'Amira Dubbaj and Ala al-Din at Fuman', '福曼之阿米拉·杜巴吉与阿拉丁',
             'From Amira Dubbaj\'s first record (c. 1365): the battle of Rasht (1389), tribute to Timur, the succession of Ala al-Din and Dubbaj II, until the conquest of Rasht (1460).',
             '自阿米拉·杜巴吉首见（约1365年）起：拉什特之战（1389年），向帖木儿纳贡，阿拉丁与杜巴吉二世之继承，至取拉什特（1460年）止。'),
           P(1460, 1501, 'Fuman and Rasht', '福曼与拉什特',
             'From the conquest of Rasht (1460): Uzun Hasan\'s settlement (1476), Amira Ishaq, Ismail\'s stay at Rasht (1494), the victory over the Kia (1501), until Ishaq\'s death (1501).',
             '自取拉什特（1460年）起：乌宗·哈桑之安排（1476年），阿米拉·伊斯哈格，伊斯玛仪寓拉什特（1494年），败基亚家（1501年），至伊斯哈格卒（1501年）止。'),
           P(1501, 1536, 'Hesam al-Din and Muzaffar Sultan', '赫萨姆丁与穆扎法尔·苏丹',
             'From Hesam al-Din\'s accession (1501): the sack of Lahijan (1507), defiance of Shah Ismail, Muzaffar Sultan and the Ottomans (1534), until his execution (1536).',
             '自赫萨姆丁即位（1501年）起：劫拉希詹（1507年），抗伊斯玛仪沙，穆扎法尔·苏丹与奥斯曼（1534年），至其被处死（1536年）止。'),
           P(1544, 1550, 'Amira Shahrukh', '阿米拉·沙赫鲁赫',
             'From Shahrukh\'s invitation to Fuman (c. 1544): seven peaceful years, until his execution at Tabriz (c. 1550).',
             '自沙赫鲁赫受迎治福曼（约1544年）起：七年安宁，至其于大不里士被处死（约1550年）止。'),
           P(1558, 1592, 'Sultan Mahmud and Jamshid Khan', '苏丹·马哈茂德与贾姆希德汗',
             'From Sultan Mahmud\'s appointment (1558): Jamshid Khan and the move to Rasht (1572–73), the coup of 1581, Muhammad Amin and Ibrahim Khan, until the Safavid annexation (1592).',
             '自苏丹·马哈茂德受立（1558年）起：贾姆希德汗与迁都拉什特（1572—73年），1581年政变，穆罕默德·阿明与易卜拉欣汗，至萨法维吞并（1592年）止。')],
          ESRC, TAG[0] + 'S184 C198 (D5 a)')

# --- Musha'sha' (S184 C200; D6 a)
MUSRC = 'enwiki;' + NMUS
MU_EN = ('S184 C200 (S206 D6 a). The Musha\'sha\', the following of Sayyid Muhammad b. Falah, who proclaimed himself the representative (hijab) of the Hidden Imam '
         '(Bosworth: 839/1435), among the Arab tribes of the marshes of lower Iraq and Khuzestan, with their seat at Huwayza. Starts in 1441, when they took '
         'Huwayza (enwiki) after five years as a tribal movement; Ibn Falah and his son Sultan Ali raided Wasit, Basra and Najaf. Independent of the Qara Qoyunlu '
         'and Aq Qoyunlu. Ends in 1508, when Shah Ismail\'s army killed the leading members of the family at Huwayza (enwiki; D6 a); the family survived as walis '
         'of Arabistan under the Safavids and Qajars, appointed and confirmed by the shahs (Bosworth: reduced to submission by 920/1514). Nominal start: 1436 (Ibn '
         'Falah\'s preaching among the tribes). Nominal end: 1924 (the last wali, under Reza Khan). ' + T_A[0] + '1441 (Ibn Falah\'s Kalam al-Mahdi; the Persian chronicles).')
MU_ZH = ('S184 C200（S206 D6 a）。穆沙沙阿派，赛义德穆罕默德·本·法拉赫之追随者。其自称隐遁伊玛目之代表（帷幕）（博斯沃思：伊历839年／1435年），在下伊拉克与胡齐斯坦沼泽之阿拉伯诸部中，驻胡韦扎。1441年为始：'
         '以部落运动经五年后取胡韦扎（英文维基）；伊本·法拉赫与其子苏丹·阿里袭瓦西特、巴士拉与纳杰夫。不属黑羊与白羊王朝。1508年终：伊斯玛仪沙之军于胡韦扎杀其家族要员（英文维基；D6 a）；'
         '此家存为萨法维与恺加时阿拉比斯坦之瓦利，由诸沙任命与确认（博斯沃思：伊历920年／1514年前降服）。名义起始：1436年（伊本·法拉赫于诸部中传教）。名义终止：1924年（末代瓦利，在礼萨汗治下）。'
         + T_A[1] + '1441年（伊本·法拉赫《马赫迪之言》；波斯编年史）。')
MUS = add('mus', {'name_en': 'Musha\'sha\'', 'name_zh': '穆沙沙阿王朝', 'enwiki': 'Musha\'sha\'', 'wikidata': 'Q3774944', 'present_day_codes': 'IRN;IRQ',
                  'founder_en': 'Muhammad b. Falah', 'founder_zh': '穆罕默德·本·法拉赫'},
          [SP(1441, 1508, MUSRC, MU_EN, MU_ZH, cert='probable')],
          [P(1441, 1466, 'Muhammad b. Falah', '穆罕默德·本·法拉赫',
             'From the capture of Huwayza (1441): the Mahdist movement, the attempts on Basra and Wasit (1454), Sultan Ali\'s raids (1453–1457), until Ibn Falah\'s death (1466).',
             '自取胡韦扎（1441年）起：马赫迪运动，图巴士拉与瓦西特（1454年），苏丹·阿里之袭掠（1453—1457年），至伊本·法拉赫卒（1466年）止。'),
           P(1466, 1508, 'Sultan Muhsin and his sons', '苏丹·穆赫辛及其诸子',
             'From Sultan Muhsin\'s accession (1466): the heyday of Huwayza, the family\'s divisions, until Shah Ismail\'s conquest (1508).',
             '自苏丹·穆赫辛即位（1466年）起：胡韦扎之盛期，家族分裂，至伊斯玛仪沙之征服（1508年）止。')],
          MUSRC, TAG[0] + 'S184 C200 (D6 a)')

# --- Baduspanids of Kujur and of Nur (S184 C126; D4 a)
BR = ('The {} branch of the Baduspanids, from the equal division of Kayumarth I\'s crown land ordered by Jahanshah between his sons Iskandar (Kujur and Natel) and '
      'Ka\'us (Nur and Lavasan) (1453–1456). Starts in 1453 with Kayumarth\'s death (an equal partition among heirs ends the parent polity; D4 a). The branches '
      'fought each other, the Kia of Gilan held a protectorate over Rustamdar, and the Qara Qoyunlu, Aq Qoyunlu and Safavids confirmed both lines (investiture); '
      'the kings of Kujur claimed the title malek al-moluk. {}')
BRz = ('巴杜斯潘王朝之{}支系，出自贾汗·沙令凯尤马尔斯一世之御产由其子伊斯坎达尔（库朱尔与纳特尔）与卡乌斯（努尔与拉瓦桑）均分（1453—1456年）。1453年凯尤马尔斯卒为始（继承人均分即终结母政权；D4 a）。'
       '两支相攻，吉兰之基亚家保护鲁斯塔姆达尔，黑羊、白羊与萨法维诸朝皆确认两系（属册封）；库朱尔诸王自称众王之王。{}')
KU_E = ('Malek Sultan Muhammad seized Nur and much of Mazandaran (c. 1586). Ends in 1596, when Shah Abbas I had Malek Jahangir killed after the siege of Kojur '
        '(22 Jumada I 1004/23 January 1596; another account dates the siege 1006/1598) (Madelung). ' + T_A[0] + '1473 (Iskandar\'s firman of 17 October 1473).')
KU_Z = ('马利克·苏丹·穆罕默德取努尔与马赞德兰大部（约1586年）。1596年终：阿拔斯一世于围库朱尔后杀马利克·贾汉吉尔（伊历1004年主马达·敖外鲁月22日／1596年1月23日；另说围城在伊历1006年／1598年）（马德隆）。'
        + T_A[1] + '1473年（伊斯坎达尔1473年10月17日之敕令）。')
NU_E = ('Kujur\'s Malek Sultan Muhammad seized Nur and killed Sultan Aziz with his family (c. 1586). Ends in 1594, when Malek Jahangir b. Aziz came to the court of '
        'Shah Abbas I and surrendered his possessions (Madelung: 1002/1593–94). ' + T_A[0] + '1467 (Zahir al-Din Mar\'ashi on Jahangir\'s journey to Tabriz).')
NU_Z = ('库朱尔之马利克·苏丹·穆罕默德取努尔，杀苏丹·阿齐兹及其家人（约1586年）。1594年终：马利克·贾汉吉尔·本·阿齐兹赴阿拔斯一世之廷，献其领地（马德隆：伊历1002年／1593—94年）。'
        + T_A[1] + '1467年（扎希尔丁·马拉什记贾汉吉尔赴大不里士）。')
KUJ = add('kuj', {'name_en': 'Baduspanid dynasty', 'name_zh': '巴杜斯潘王朝', 'qualifier_en': 'Kujur', 'qualifier_zh': '库朱尔', 'enwiki': 'Baduspanids', 'founder_en': 'Iskandar b. Kayumarth', 'founder_zh': '伊斯坎达尔·本·凯尤马尔斯'},
          [SP(1453, 1596, 'enwiki;' + IBAD, 'S184 C126 (S206 D4 a). ' + BR.format('Kujur', KU_E), 'S184 C126（S206 D4 a）。' + BRz.format('库朱尔', KU_Z), cert='probable')],
          [P(1453, 1509, 'Iskandar, Taj al-Dawla and Ashraf', '伊斯坎达尔、塔吉·道莱与阿什拉夫',
             'From the division (1453): the feud with Nur, the Kia\'s backing, Uzun Hasan\'s settlement, the Nur offensive (1504), until Ka\'us imprisoned his father (1509).',
             '自分治（1453年）起：与努尔之争，基亚家之支持，乌宗·哈桑之安排，努尔之攻势（1504年），至卡乌斯囚其父（1509年）止。'),
           P(1509, 1596, 'Ka\'us and his successors under the Safavids', '萨法维治下之卡乌斯及其继者',
             'From Ka\'us\'s accession (1509): Kayumarth and Jahangir, Sultan Muhammad\'s Nuqtawi heresy and conquests (1584–1590), until the fall of Kojur (1596).',
             '自卡乌斯即位（1509年）起：凯尤马尔斯与贾汉吉尔，苏丹·穆罕默德之努克塔维异端与征伐（1584—1590年），至库朱尔陷落（1596年）止。')],
          'enwiki;' + IBAD, TAG[0] + 'S184 C126 (D4 a)')
NUR = add('nur', {'name_en': 'Baduspanid dynasty', 'name_zh': '巴杜斯潘王朝', 'qualifier_en': 'Nur', 'qualifier_zh': '努尔', 'enwiki': 'Baduspanids', 'founder_en': 'Ka\'us b. Kayumarth', 'founder_zh': '卡乌斯·本·凯尤马尔斯'},
          [SP(1453, 1594, 'enwiki;' + IBAD, 'S184 C126 (S206 D4 a). ' + BR.format('Nur', NU_E), 'S184 C126（S206 D4 a）。' + BRz.format('努尔', NU_Z), cert='probable')],
          [P(1453, 1507, 'Ka\'us, Jahangir and Bisutun', '卡乌斯、贾汉吉尔与比苏屯',
             'From the division (1453): Ka\'us and the Mar\'ashis, Jahangir\'s wars with Gilan (1496–1498), Bisutun\'s offensive against Kujur, until his murder (1507).',
             '自分治（1453年）起：卡乌斯与马拉什家，贾汉吉尔与吉兰之战（1496—1498年），比苏屯攻库朱尔，至其遇害（1507年）止。'),
           P(1507, 1594, 'Bahman and his successors under the Safavids', '萨法维治下之巴赫曼及其继者',
             'From Bahman\'s accession (1507): the treaty with Gilan, Mar\'ashi marriages, Kayumarth and Sultan Aziz, the seizure of Nur by Kujur (c. 1586), until Jahangir\'s surrender (1594).',
             '自巴赫曼即位（1507年）起：与吉兰之约，与马拉什家联姻，凯尤马尔斯与苏丹·阿齐兹，库朱尔取努尔（约1586年），至贾汉吉尔投降（1594年）止。')],
          'enwiki;' + IBAD, TAG[0] + 'S184 C126 (D4 a)')

# ------------------------------------------------------------------ 2b. names
NAMES = [(MUZ, 'alternative', 'Al-e Mozaffar', '穆扎法尔家', 'The Persian dynastic name (Iranica)', '波斯语王朝名（《伊朗百科全书》）'),
         (INJ, 'alternative', 'House of Inju', '因朱家', 'After the injü, the crown estates they administered (enwiki)', '依其所管之御产injü得名（英文维基）'),
         (CHB, 'alternative', 'Chupanids', '出班家', 'After the amir Choban (enwiki)', '依异密出班之名（英文维基）'),
         (KK, 'alternative', 'Kiya\'ids', '基亚家', 'The Kia dynasty (Iranica)', '基亚王朝（《伊朗百科全书》）'),
         (HOR, 'alternative', 'Ormus', '奥尔穆斯', 'The Portuguese and older English form (enwiki)', '葡萄牙语与旧英语之写法（英文维基）'),
         (SAR, 'alternative', 'Sarbedaran', '萨尔贝达兰', 'Persian plural (enwiki)', '波斯语复数形式（英文维基）'),
         (MAR, 'alternative', 'Marashiyan', '马拉什扬', 'Persian plural (enwiki)', '波斯语复数形式（英文维基）'),
         (BAD, 'alternative', 'Paduspanids', '帕杜斯潘王朝', 'Variant spelling (enwiki)', '异写（英文维基）'),
         (ISH, 'alternative', 'Ishaqids', '伊斯哈格家', 'The dynastic name in the screening (S184 C198)', '筛选所用之王朝名（S184 C198）'),
         (MUS, 'alternative', 'Musha\'sha\'iyyah', '穆沙沙伊叶', 'The Arabic name of the movement (enwiki)', '运动之阿拉伯语名（英文维基）')]
for pid, typ, en, zh, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS (every row against enwiki and Bosworth or Iranica; fawiki and dewiki where they have lists; zhwiki has no dated lists)
USED = set()
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en='', alt_name_zh='',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def RR(pid, lst, rows, src, cert='probable', title='title.amir'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title]])"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 and r[11] else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz, src=src)
MO, RC, RG, EF = 'monarch', 'rival_claimant', 'regent', 'effective_ruler'
X, C_, FL = 'exact', 'circa', 'floruit'
AMI, SHA, KHN, SAY, UST, MAL, KNG, SHK, RUL = ('title.amir', 'title.shah_shaa', 'title.khan', 'title.sayyid', 'title.ustandar', 'title.malik', 'title.king', 'title.sheikh', 'title.ruler')
L2 = lambda a, b, a2, b2: (f'enwiki "{a}"; {b}', f'英文维基“{a}”；{b2}')

# --- Muzaffarids
RR(MUZ, L2('Muzaffarids (Iran)', 'Bosworth; Iranica "Mozaffarids"', '', '博斯沃思；《伊朗百科全书》“莫扎法尔家”'), [
    ('R013101', 'Mubariz al-Din Muhammad', '穆巴里兹丁·穆罕默德', 1335, 1359, MO, X, X, 'governor of Yazd from 1318/19; ruled on his own from Abu Sa\'id\'s death; blinded by his sons Ramadan 760/1359 (Iranica; enwiki and Bosworth 1358); d. 1363', '1318/19年起为亚兹德总督；不赛因卒后自主；伊历760年斋月／1359年为诸子所刺瞎（《伊朗百科全书》；英文维基与博斯沃思作1358年）；卒于1363年', '', AMI),
    ('R013103', 'Shah Shuja', '沙·舒贾', 1359, 1364, MO, X, X, 'son of Mubariz al-Din, first reign; driven from Shiraz by his brother (Bosworth 765/1364)', '穆巴里兹丁之子，第一次在位；为其弟逐出设拉子（博斯沃思：伊历765年／1364年）', '', SHA),
    ('R013102', 'Shah Mahmud', '沙·马哈茂德', 1364, 1366, MO, X, X, 'brother of Shah Shuja, governor of Isfahan from 1359; held Shiraz with Jalayirid help 1364–1366; d. 1375', '沙·舒贾之弟，1359年起为伊斯法罕总督；借札剌亦儿之助据设拉子1364—1366年；卒于1375年', '', SHA),
    (None, 'Shah Shuja', '沙·舒贾', 1366, 1384, MO, X, X, 'second reign, recalled by the notables of Shiraz (Bosworth 767/1366); patron of Hafiz; d. 1384', '第二次在位，为设拉子显贵召回（博斯沃思：伊历767年／1366年）；哈菲兹之恩主；卒于1384年', '', SHA),
    ('R013104', 'Zayn al-Abidin', '宰因·阿比丁', 1384, 1387, MO, X, X, 'son of Shah Shuja; imprisoned by Shah Mansur on his way to Timur (1387), blinded 1391, sent to Samarqand', '沙·舒贾之子；赴帖木儿途中为沙·曼苏尔所囚（1387年），1391年被刺瞎，送撒马尔罕', '', SHA),
    ('R013106', 'Sultan Ahmad', '苏丹艾哈迈德', 1384, 1393, MO, X, X, '\'Imad al-Din, brother of Shah Shuja, governor of Kerman from 1384, confirmed by Timur (1387); executed 1393', '伊马德丁，沙·舒贾之弟，1384年起为克尔曼总督，帖木儿确认（1387年）；1393年被处死', '', SHA),
    ('R013105', 'Shah Yahya', '沙·叶海亚', 1387, 1391, MO, X, X, 'son of Shah Muzaffar; given Shiraz by Timur (1387), expelled by his brother Shah Mansur; executed 1393', '沙·穆扎法尔之子；帖木儿以设拉子授之（1387年），为其弟沙·曼苏尔所逐；1393年被处死', '', SHA),
    (None, 'Abu Ishaq', '阿布·伊斯哈格', 1387, 1393, MO, X, X, 'son of Uways b. Zayn al-Abidin; given Sirjan by Timur (1387); executed 1393 (Iranica)', '宰因·阿比丁之子乌维斯之子；帖木儿以锡尔詹授之（1387年）；1393年被处死（《伊朗百科全书》）', 'disputed', SHA),
    ('R013107', 'Shah Mansur', '沙·曼苏尔', 1391, 1393, MO, X, X, 'son of Shah Muzaffar; master of Shiraz and Isfahan; killed fighting Timur near Shiraz (Bosworth 793–5/1391–3)', '沙·穆扎法尔之子；据设拉子与伊斯法罕；于设拉子附近战死于帖木儿（博斯沃思：伊历793—795年／1391—1393年）', '', SHA)],
   'enwiki;' + NMUZ + ';' + IMOZ)

# --- Injuids
RR(INJ, L2('Injuids', 'Bosworth', '', '博斯沃思'), [
    ('R013140', 'Ghiyath al-Din Kai-Khusrau', '吉亚斯丁·凯·霍斯劳', 1336, 1339, MO, X, X, 'son of Mahmud Shah; held Shiraz after his father\'s execution; d. 1338/39', '马哈茂德·沙之子；其父被处死后据设拉子；卒于1338/39年'),
    ('R013141', 'Jalal al-Din Mas\'ud Shah', '贾拉勒丁·马苏德·沙', 1336, 1342, MO, X, X, 'his brother, contested by Kai-Khusrau until 1338/39 (Bosworth 736/1336); fled to Luristan (1340); killed by Yaghi Basti (1342)', '其弟，至1338/39年与凯·霍斯劳相争（博斯沃思：伊历736年／1336年）；奔卢里斯坦（1340年）；为亚吉·巴斯提所杀（1342年）'),
    ('R013142', 'Shams al-Din Muhammad', '沙姆斯丁·穆罕默德', 1339, 1340, RC, X, X, 'brother, with the Chobanid Pir Husayn against Mas\'ud; killed by Pir Husayn (Bosworth 739–40/1339–40)', '其兄弟，与丘拜尼家皮尔·侯赛因共抗马苏德；为皮尔·侯赛因所杀（博斯沃思：伊历739—740年／1339—1340年）'),
    ('R013143', 'Jamal al-Din Abu Ishaq', '贾马勒丁·阿布·伊斯哈格', 1343, 1356, MO, X, X, 'brother; held Isfahan from Pir Husayn, took Shiraz March 1343; lost Shiraz (1353) and Isfahan (1356); executed 1357', '其兄弟；受皮尔·侯赛因之伊斯法罕，1343年3月取设拉子；失设拉子（1353年）与伊斯法罕（1356年）；1357年被处死')],
   'enwiki;' + NINJ, title='title.amir_aimier')

# --- Chobanids
RR(CHB, L2('Chobanids', 'Iranica "Chobanids"', '', '《伊朗百科全书》“丘拜尼家”'), [
    ('R013242', 'Hasan Kucek', '小哈桑', 1338, 1343, MO, X, X, 'grandson of Choban; took Tabriz (1338), ruled through Sati Beg and Suleiman Khan; murdered by his wife (December 1343)', '出班之孙；取大不里士（1338年），以撒迪别与苏莱曼汗为号；为其妻所杀（1343年12月）'),
    ('R013243', 'Malek Ashraf', '马利克·阿什拉夫', 1343, 1357, MO, X, X, 'brother of Hasan Kucek; in control by the end of 1344 after eliminating his uncles; ruled through Anushirvan Khan; executed by Jani Beg (1357)', '小哈桑之弟；除诸叔后1344年末掌权；以阿努希尔万汗为号；为札尼别所杀（1357年）')],
   'enwiki;' + ICHB)

# --- Afrasiyabids
RR(AFR, L2('Afrasiyab dynasty', 'Iranica "Baduspanids"', '', '《伊朗百科全书》“巴杜斯潘王朝”'), [
    ('R013315', 'Kiya Afrasiyab', '基亚·阿弗拉西亚布', 1349, 1359, MO, X, X, 'commander of the Bavandid Hasan II; killed with three sons by Mir-i Buzurg\'s followers (760/1359)', '巴万德家哈桑二世之统帅；与三子为米尔-伊·布祖尔格之众所杀（伊历760年／1359年）')],
   'enwiki;' + IBAD, title=RUL)
RR(FIR, L2('Afrasiyab dynasty', '"Iskandar-i Shaykhi"', '', '“伊斯坎达尔·谢赫”'), [
    ('R013317', 'Kiya Husayn I', '基亚·侯赛因一世', 1403, '', MO, X, X, 'son of Iskandar-i Shaykhi; surrendered Firuzkuh and was confirmed by Timur (1403/04); end of reign unknown', '伊斯坎达尔·谢赫之子；献菲鲁兹库赫，获帖木儿确认（1403/04年）；在位终年不详'),
    ('R013318', 'Luhrasp', '卢赫拉斯普', 1475, '', MO, C_, X, 'son of Kiya Husayn I; ruling around 1475 (enwiki)', '基亚·侯赛因一世之子；约1475年在位（英文维基）', 'disputed'),
    ('R013319', 'Kiya Husayn II', '基亚·侯赛因二世', '', 1504, MO, X, X, 'grandson of Kiya Husayn I; took Ray and Semnan; captured by Shah Ismail at Osta and took his own life (1504)', '基亚·侯赛因一世之孙；取赖伊与塞姆南；于奥斯塔为伊斯玛仪沙所擒，自尽（1504年）')],
   'enwiki', title=RUL)

# --- Kar-Kiya
RR(KK, L2('Kar-Kiya dynasty', 'Iranica "Kiā or Kār Kiā"', '', '《伊朗百科全书》“基亚或卡尔-基亚”'), [
    ('R013570', 'Sayyed Ali Kiya', '赛义德阿里·基亚', 1376, 1389, MO, C_, X, 'son of Amir Kiya; took Biya-pish in the later 1370s; killed at the battle of Rasht (791/1389)', '埃米尔·基亚之子；1370年代后期取比亚皮什；战殁于拉什特之战（伊历791年／1389年）'),
    ('R013571', 'Sayyed Hadi Kiya', '赛义德哈迪·基亚', 1389, 1394, MO, X, X, 'brother of Ali Kiya, ruler of Tonekabon; ousted from Lahijan by his nephews', '阿里·基亚之弟，托内卡本之主；为诸侄逐出拉希詹'),
    ('R013572', 'Amir Sayyed Mohammad', '埃米尔赛义德·穆罕默德', 1394, 1430, MO, X, X, 'son of Mahdi Kiya, at Ranekuh; ended Ali Kiya\'s line and took Deylamestan (Iranica 797–833/1394–1430)', '马赫迪·基亚之子，驻拉内库赫；终结阿里·基亚一系，取德莱木斯坦（《伊朗百科全书》：伊历797—833年／1394—1430年）'),
    ('R013573', 'Sayyed Razi Kiya', '赛义德拉齐·基亚', 1396, 1426, RC, X, X, 'at Lahijan beside Amir Sayyed Mohammad (enwiki; coins); Iranica names Husayn, son of Ali Kiya, at Lahijan', '与埃米尔赛义德·穆罕默德并立于拉希詹（英文维基；钱币）；《伊朗百科全书》以阿里·基亚之子侯赛因据拉希詹', 'disputed'),
    ('R013574', 'Sayyed Hosayn Kiya', '赛义德侯赛因·基亚', 1426, 1430, RC, X, X, 'at Lahijan; his resistance suppressed by Amir Sayyed Mohammad (Iranica, undated)', '据拉希詹；其抵抗为埃米尔赛义德·穆罕默德所平（《伊朗百科全书》，无年代）', 'disputed'),
    ('R013575', 'Sayyed Naser Kiya', '赛义德纳赛尔·基亚', 1430, 1448, MO, X, X, 'son of Amir Sayyed Mohammad, whom he deposed; expelled his brother Ahmad (1441–42)', '埃米尔赛义德·穆罕默德之子，废其父；逐其弟艾哈迈德（1441—42年）'),
    ('R013576', 'Soltan-Mohammad Kiya', '苏丹-穆罕默德·基亚', 1448, 1478, MO, X, X, 'son of Naser; entrusted with both parts of Gilan by Uzun Hasan', '纳赛尔之子；乌宗·哈桑委以吉兰两部'),
    ('R013577', 'Soltan-Ali Mirza', '苏丹-阿里·米尔扎', 1478, 1505, MO, X, X, 'son of Soltan-Mohammad; sheltered Ismail (1494–1499); deposed by his brother (910/1505)', '苏丹-穆罕默德之子；庇护伊斯玛仪（1494—1499年）；为其弟所废（伊历910年／1505年）'),
    ('R013578', 'Soltan-Hasan', '苏丹-哈桑', 1505, 1506, MO, X, X, 'brother of Soltan-Ali; both murdered in the counter-coup', '苏丹-阿里之弟；二人皆死于反政变'),
    ('R013579', 'Soltan-Ahmad Khan', '苏丹-艾哈迈德汗', 1506, 1533, MO, X, X, 'son of Soltan-Hasan, from Shah Ismail\'s court; recognised by the Safavids (1510)', '苏丹-哈桑之子，来自伊斯玛仪沙之廷；为萨法维承认（1510年）', '', KHN),
    ('R013580', 'Soltan-Kiya Ali', '苏丹-基亚·阿里', 1533, 1534, MO, X, X, 'son of Soltan-Ahmad Khan (Iranica ca. 940–41/1533–34)', '苏丹-艾哈迈德汗之子（《伊朗百科全书》：约伊历940—941年／1533—1534年）'),
    ('R013581', 'Soltan-Hasan Kiya', '苏丹-哈桑·基亚', 1534, 1538, MO, X, X, 'brother of Soltan-Kiya Ali (Iranica 941–ca. 44/1534–38)', '苏丹-基亚·阿里之弟（《伊朗百科全书》：伊历941—约944年／1534—1538年）'),
    ('R013582', 'Khan Ahmad Khan', '汗·艾哈迈德汗', 1538, 1592, MO, X, X, 'son of Soltan-Hasan, enthroned as an infant; imprisoned by the Safavids 1568–1578; fled to the Ottomans (1592)', '苏丹-哈桑之子，幼年即位；1568—1578年为萨法维所囚；奔奥斯曼（1592年）', '', KHN)],
   'enwiki;' + IKIA, title=SAY)

# --- Hormuz (the old kings without any date are named in the notes)
RR(HOR, ('dewiki "Ormus (Reich)" (list after Aubin); Iranica "Hormuz ii"', '德文维基“奥尔穆斯（王国）”（依奥班之列表）；《伊朗百科全书》“霍尔木兹之二”'), [
    (None, 'Isa Jashu', '伊萨·贾舒', '', 1150, MO, X, X, 'son of Sulayman, grandson of Muhammad Deramku (whose and Sulayman\'s dates are unknown); d. 1150', '苏莱曼之子，穆罕默德·德拉姆库之孙（二人年代不详）；卒于1150年', 'disputed'),
    (None, 'Lashkari', '拉什卡里', '', 1189, MO, X, X, 'son of Isa; d. 1189; then Kay Qubad, Isa and Mahmud (undated)', '伊萨之子；卒于1189年；其后为凯·库巴德、伊萨与马哈茂德（年代不详）', 'disputed'),
    (None, 'Taj al-Din Shahanshah', '塔吉丁·沙汉沙', '', 1202, MO, X, X, 'son of Mahmud; paid tribute to Malik Dinar of Kerman; d. 1202', '马哈茂德之子；向克尔曼之马利克·第纳尔纳贡；卒于1202年', 'disputed'),
    (None, 'Sayf al-Din Abu Nasr', '赛福丁·阿布·纳斯尔', 1229, 1229, MO, FL, FL, 'son of Kay Qubad; took Kish for the Salghurids (8 May 1229); later killed by the atabeg Abu Bakr', '凯·库巴德之子；为萨鲁尔家取基什（1229年5月8日）；后为阿塔伯克阿布·伯克尔所杀', 'disputed'),
    (None, 'Shihab al-Din Mahmud', '什哈卜丁·马哈茂德', '', 1247, MO, X, C_, 'son of Isa, installed by Abu Bakr; poisoned by his wife Bibi Nasir al-Din and Mahmud Qalhati', '伊萨之子，阿布·伯克尔所立；为其妻比比·纳西尔丁与马哈茂德·卡尔哈提所毒杀', 'disputed'),
    ('R007967', 'Rukn al-Din Mahmud Qalhati', '鲁肯丁·马哈茂德·卡尔哈提', 1249, 1286, MO, C_, X, 'founder of the new kings with Bibi Nasir al-Din; fled to Kish and Qalhat after his revolt against the Mongols; d. 1286 (dewiki list 1242–1277)', '与比比·纳西尔丁共开新王一系；叛蒙古后奔基什与卡尔哈特；卒于1286年（德文维基列表作1242—1277年）'),
    ('R007968', 'Sayf al-Din Nusrat', '赛福丁·努斯拉特', 1286, 1291, MO, C_, X, 'son of Mahmud Qalhati, raised with Kerman\'s help; killed his brothers; killed by Mas\'ud and Turkan Shah (1291) (dewiki list 1277–1290)', '马哈茂德·卡尔哈提之子，借克尔曼之助即位；杀诸弟；为马苏德与图尔坎·沙所杀（1291年）（德文维基列表作1277—1290年）', 'disputed'),
    ('R007969', 'Taj al-Din Mas\'ud', '塔吉丁·马苏德', 1291, 1296, MO, X, X, 'brother of Nusrat; expelled by Ayaz to Kerman (dewiki list 1290–1293; Iranica: Ayaz from 1296)', '努斯拉特之弟；为阿亚兹逐往克尔曼（德文维基列表作1290—1293年；《伊朗百科全书》：阿亚兹1296年起）', 'disputed'),
    ('R007970', 'Baha al-Din Ayaz', '巴哈丁·阿亚兹', 1296, 1311, MO, X, X, 'a ghulam of Nusrat; took the government with help from Fars (1296) and moved to Jarun (1301); retired to Qalhat (1311) (Iranica)', '努斯拉特之古拉姆；借法尔斯之助掌政（1296年），迁哲朗（1301年）；退居卡尔哈特（1311年）（《伊朗百科全书》）'),
    ('R007971', 'Izz al-Din Gurdan Shah', '伊兹丁·古尔丹·沙', 1311, 1317, MO, X, X, 'grandson of Shihab al-Din Mahmud, restoring the old house; captive at Kish for a time', '什哈卜丁·马哈茂德之孙，复旧王一系；一度被囚基什'),
    (None, 'Bahram Shah', '巴赫拉姆·沙', 1317, 1317, MO, X, X, 'son of Gurdan Shah; deposed and killed by his brother-in-law Shihab al-Din Yusuf', '古尔丹·沙之子；为其姻兄弟什哈卜丁·优素福所废杀', 'disputed'),
    ('R007972', 'Shihab al-Din Yusuf', '什哈卜丁·优素福', 1317, 1319, MO, X, X, 'husband of Gurdan Shah\'s daughter; overthrown by Tahmtan with help from Fars (1318/19)', '古尔丹·沙之婿；为塔哈姆坦借法尔斯之助所推翻（1318/19年）'),
    ('R007973', 'Qutb al-Din Tahmtan II', '库特卜丁·塔哈姆坦二世', 1319, 1345, MO, X, X, 'son of Gurdan Shah; took Kish and Bahrain; deposed by his brother (1345), restored a year later, d. 1346', '古尔丹·沙之子；取基什与巴林；为其弟所废（1345年），一年后复位，卒于1346年'),
    ('R007974', 'Nizam al-Din Kay Qubad', '尼扎姆丁·凯·库巴德', 1345, 1346, MO, X, X, 'brother of Tahmtan; usurper while Tahmtan was on the mainland', '塔哈姆坦之弟；趁塔哈姆坦在大陆时篡位'),
    ('R007975', 'Turan Shah I', '图兰·沙一世', 1346, 1377, MO, X, X, 'Yusuf, son of Tahmtan; kept the Muzaffarids at a distance by tribute', '优素福，塔哈姆坦之子；以纳贡使莫扎法尔家不来侵'),
    ('R007976', 'Bahman Shah', '巴赫曼·沙', 1377, 1389, MO, X, X, 'son of Turan Shah I', '图兰·沙一世之子'),
    ('R007977', 'Muhammad Shah I', '穆罕默德·沙一世', 1389, 1400, MO, X, X, 'son of Bahman Shah; resisted the Timurid princes in Mughistan', '巴赫曼·沙之子；于穆吉斯坦抵御帖木儿诸王子'),
    (None, 'Bahman Shah II', '巴赫曼·沙二世', 1400, 1436, MO, C_, C_, 'son of Muhammad Shah; patron of learning (dewiki, undated)', '穆罕默德·沙之子；学术之恩主（德文维基，无年代）', 'disputed'),
    (None, 'Fakhr al-Din Turan Shah II', '法赫鲁丁·图兰·沙二世', 1436, 1471, MO, X, C_, 'son of Firuz Shah b. Muhammad Shah; poet and author of the lost Shahnama-yi Turanshahi (Couto: 1436–1470/71)', '穆罕默德·沙之子菲鲁兹·沙之子；诗人，已佚《图兰沙王书》之作者（库托：1436—1470/71年）'),
    (None, 'Shahweis Shengel Shah', '沙维斯·申格尔·沙', 1471, 1475, MO, C_, X, 'son of Turan Shah II; won the first round of the succession war', '图兰·沙二世之子；继承之战初胜', 'disputed'),
    (None, 'Salghur Shah', '萨尔古尔·沙', 1475, 1505, MO, X, X, 'son of Turan Shah II, governor of Qalhat; deposed his brother (Couto: 1475–1505)', '图兰·沙二世之子，卡尔哈特总督；废其兄（库托：1475—1505年）'),
    (None, 'Turan Shah III', '图兰·沙三世', 1505, 1505, MO, X, X, 'son of Salghur Shah; ruled less than a year', '萨尔古尔·沙之子；在位不足一年', 'disputed'),
    ('R007978', 'Sayf al-Din Abu Nasr Shah', '赛福丁·阿布·纳斯尔·沙', 1505, 1512, MO, X, X, 'son of Shahweis; Portuguese tributary from 1507; poisoned by Rais Nur al-Din (1512)', '沙维斯之子；1507年起为葡萄牙纳贡者；为赖斯·努尔丁所毒杀（1512年）'),
    ('R007979', 'Turan Shah IV', '图兰·沙四世', 1512, 1515, MO, X, X, 'son of Shahweis, installed young by Rais Nur al-Din; under the Portuguese captain from 1515 and king to 1521/22', '沙维斯之子，幼年为赖斯·努尔丁所立；1515年起在葡萄牙司令官之下，为王至1521/22年')],
   'enwiki;' + DE + ';' + IHOR, title=KNG)

# --- Baduspanids (united line)
RR(BAD, ('Iranica "Baduspanids" (Madelung); Bosworth; enwiki "Baduspanids"', '《伊朗百科全书》“巴杜斯潘王朝”（马德隆）；博斯沃思；英文维基“巴杜斯潘王朝”'), [
    (None, 'Nasr b. Shahrivash', '纳斯尔·本·沙赫里瓦什', 1108, 1111, MO, FL, FL, 'Nasir al-Dawla Sharaf al-Din, on coins of 502/1108–09 and 504/1110–11 acknowledging Muhammad Tapar', '纳西尔·道莱·沙拉夫丁，见于伊历502年／1108—09年与504年／1110—11年奉穆罕默德·塔帕尔之钱币'),
    (None, 'Shahrivash b. Hazarasp', '沙赫里瓦什·本·哈扎拉斯普', '', 1168, MO, X, C_, 'vassal of the Bavandids, recorded c. 1140; d. about 553/1168', '巴万德家之附庸，约1140年见于记载；约伊历553年／1168年卒'),
    (None, 'Kay Ka\'us b. Hazarasp', '凯·卡乌斯·本·哈扎拉斯普', 1168, 1184, MO, C_, C_, 'his brother; led the war against the Nizaris; d. about 580/1184', '其弟；领抗尼扎里派之战；约伊历580年／1184年卒'),
    (None, 'Hazarasp b. Shahrivash', '哈扎拉斯普·本·沙赫里瓦什', 1184, 1186, MO, C_, C_, 'nephew of Kay Ka\'us; expelled by Shah-Ardashir (c. 581/1185) and murdered in prison', '凯·卡乌斯之侄；为沙-阿尔达希尔所逐（约伊历581年／1185年），死于狱中'),
    (None, 'Zarrin-Kamar b. Justan', '扎林-卡马尔·本·朱斯坦', 1205, 1213, MO, C_, X, 'grandson of Kay Ka\'us, installed by Shah-Ardashir; d. 610/1213 (enwiki 1209–1213)', '凯·卡乌斯之孙，沙-阿尔达希尔所立；卒于伊历610年／1213年（英文维基作1209—1213年）', 'disputed'),
    (None, 'Bisutun b. Zarrin-Kamar', '比苏屯·本·扎林-卡马尔', 1213, 1223, MO, X, X, 'campaigned against the rulers of Gilan; d. 620/1223', '征吉兰诸主；卒于伊历620年／1223年'),
    (None, 'Fakhr al-Dawla Namavar', '法赫尔·道莱·纳马瓦尔', 1223, 1242, MO, X, X, 'son of Bisutun; served the Khwarazmshah Jalal al-Din; d. 640/1242–43 (Maraashi\'s 666/1267–68 too late)', '比苏屯之子；曾事花剌子模沙扎兰丁；卒于伊历640年／1242—43年（马拉什之伊历666年过晚）'),
    (None, 'Husam al-Dawla Ardashir', '胡萨姆·道莱·阿尔达希尔', 1242, 1242, MO, X, X, 'eldest son of Namavar, in Daylaman; d. 640/1242–43', '纳马瓦尔长子，据德莱曼；卒于伊历640年／1242—43年'),
    (None, 'Iskandar b. Namavar', '伊斯坎达尔·本·纳马瓦尔', 1242, '', RC, X, X, 'his brother, reigning in Natel in Ruyan', '其弟，据鲁扬之纳特尔', 'disputed'),
    (None, 'Shahragim b. Namavar', '沙赫拉吉姆·本·纳马瓦尔', 1242, 1273, MO, X, X, 'brother; joined the siege of Gerdkuh; revolted against the Mongols and submitted; d. 671/1272–73', '其兄弟；参与围吉尔德库赫；叛蒙古而复降；卒于伊历671年／1272—73年'),
    (None, 'Fakhr al-Dawla Namavar Shah Ghazi', '法赫尔·道莱·纳马瓦尔·沙·加齐', 1273, 1302, MO, X, X, 'son of Shahragim; d. 701/1301–02', '沙赫拉吉姆之子；卒于伊历701年／1301—02年'),
    (None, 'Kay Khusraw b. Shahragim', '凯·霍斯劳·本·沙赫拉吉姆', 1302, 1312, MO, X, X, 'his brother; d. 712/1312–13', '其弟；卒于伊历712年／1312—13年'),
    (None, 'Shams al-Muluk Muhammad', '沙姆斯·穆卢克·穆罕默德', 1312, 1317, MO, X, X, 'son of Kay Khusraw; founder of mosques and khanqahs; d. 717/1317', '凯·霍斯劳之子；建诸清真寺与道堂；卒于伊历717年／1317年'),
    (None, 'Nasir al-Din Shahriyar', '纳西尔丁·沙赫里亚尔', 1317, 1325, MO, X, X, 'his brother; built Korkhu, campaigned in Eshkevar; murdered 725/1325', '其弟；建科尔胡，征埃什凯瓦尔；伊历725年／1325年遇害'),
    (None, 'Taj al-Dawla Ziyar', '塔吉·道莱·齐亚尔', 1325, 1334, MO, X, X, 'son of Kay Khusraw; d. 734/1333–34', '凯·霍斯劳之子；卒于伊历734年／1333—34年'),
    (None, 'Jalal al-Dawla Iskandar', '贾拉勒·道莱·伊斯坎达尔', 1334, 1360, MO, X, X, 'son of Ziyar; ruled from Qazvin to Semnan; founded Kojur (1346); d. 761/1360', '齐亚尔之子；统治自加兹温至塞姆南；建库朱尔（1346年）；卒于伊历761年／1360年'),
    (None, 'Fakhr al-Dawla Shah Ghazi', '法赫尔·道莱·沙·加齐', 1360, 1379, MO, X, X, 'his brother; d. 781/1379', '其弟；卒于伊历781年／1379年'),
    (None, 'Adud al-Dawla Qubad', '阿杜德·道莱·库巴德', 1379, 1381, MO, X, X, 'son of Shah Ghazi; killed by the Mar\'ashis at Laktor (783/1381)', '沙·加齐之子；于拉克托尔为马拉什家所杀（伊历783年／1381年）'),
    (None, 'Sa\'d al-Dawla Tus', '萨德·道莱·图斯', 1390, 1394, MO, X, X, 'son of Ziyar, set up by the Mar\'ashis (792/1390); joined Timur; murdered by his nephew (796/1394)', '齐亚尔之子，马拉什家所立（伊历792年／1390年）；投帖木儿；为其侄所杀（伊历796年／1394年）'),
    (None, 'Kayumarth I', '凯尤马尔斯一世', 1405, 1453, MO, X, X, 'son of Bisutun b. Gustahm; held only the castle of Nur under Timur; recovered Rustamdar (807/1405); d. 857/1453', '比苏屯·本·古斯塔姆之子；帖木儿时仅保努尔堡；收复鲁斯塔姆达尔（伊历807年／1405年）；卒于伊历857年／1453年', '', MAL)],
   BSRC, title=UST)
RR(KUJ, ('Iranica "Baduspanids" (Madelung); Bosworth', '《伊朗百科全书》“巴杜斯潘王朝”（马德隆）；博斯沃思'), [
    (None, 'Iskandar b. Kayumarth', '伊斯坎达尔·本·凯尤马尔斯', 1453, 1476, MO, X, X, 'backed by the Kia and invested by Jahanshah; d. 881/1476', '得基亚家支持，受贾汉·沙册封；卒于伊历881年／1476年'),
    (None, 'Taj al-Dawla b. Iskandar', '塔吉·道莱·本·伊斯坎达尔', 1476, 1492, MO, X, X, 'obeyed the Aq Qoyunlu Ya\'qub (1487) (Madelung 881–97/1476–92)', '奉白羊王朝叶尔孤白（1487年）（马德隆：伊历881—897年／1476—1492年）'),
    (None, 'Ashraf b. Taj al-Dawla', '阿什拉夫·本·塔吉·道莱', 1492, 1509, MO, X, X, 'besieged by Bisutun of Nur; imprisoned by his son (915/1509); d. 921/1515', '为努尔之比苏屯所围；为其子所囚（伊历915年／1509年）；卒于伊历921年／1515年'),
    (None, 'Ka\'us b. Ashraf', '卡乌斯·本·阿什拉夫', 1509, 1543, MO, X, X, 'visited Shah Ismail (1523); perhaps poisoned by his son (950/1543)', '朝伊斯玛仪沙（1523年）；或为其子所毒（伊历950年／1543年）'),
    (None, 'Kayumarth b. Ka\'us', '凯尤马尔斯·本·卡乌斯', 1543, 1556, MO, X, X, 'raised against his uncle Bisutun b. Ashraf by the people (Madelung 950–63/1543–56)', '民众拥立以抗其叔比苏屯·本·阿什拉夫（马德隆：伊历950—963年／1543—1556年）'),
    (None, 'Jahangir b. Ka\'us', '贾汉吉尔·本·卡乌斯', 1556, 1568, MO, X, X, 'his brother; Larijan became independent under Bahman b. Kayumarth (Madelung 963–75/1556–68)', '其弟；拉里詹于巴赫曼·本·凯尤马尔斯治下自立（马德隆：伊历963—975年／1556—1568年）'),
    (None, 'Sultan Muhammad b. Jahangir', '苏丹·穆罕默德·本·贾汉吉尔', 1568, 1590, MO, X, X, 'Nuqtawi heretic; seized Nur and much of Mazandaran (Madelung 975–98/1568–90)', '努克塔维派异端；取努尔与马赞德兰大部（马德隆：伊历975—998年／1568—1590年）'),
    (None, 'Jahangir b. Muhammad', '贾汉吉尔·本·穆罕默德', 1590, 1596, MO, X, X, 'boon companion of Shah Abbas; killed after the siege of Kojur (23 January 1596; or 1598)', '阿拔斯沙之酒友；围库朱尔后被杀（1596年1月23日；或1598年）')],
   'enwiki;' + IBAD + ';' + NBAD, title=MAL)
RR(NUR, ('Iranica "Baduspanids" (Madelung); Bosworth', '《伊朗百科全书》“巴杜斯潘王朝”（马德隆）；博斯沃思'), [
    (None, 'Ka\'us b. Kayumarth', '卡乌斯·本·凯尤马尔斯', 1453, 1467, MO, X, X, 'eldest surviving son of Kayumarth; held Nur and Lavasan; d. 871/1467', '凯尤马尔斯在世之长子；据努尔与拉瓦桑；卒于伊历871年／1467年'),
    (None, 'Jahangir b. Ka\'us', '贾汉吉尔·本·卡乌斯', 1467, 1499, MO, X, X, 'confirmed by Jahanshah at Tabriz; besieged by Mirza Ali of Gilan (1496–1498) (Madelung 871–904/1467–99)', '于大不里士受贾汉·沙确认；为吉兰之米尔扎·阿里所围（1496—1498年）（马德隆：伊历871—904年／1467—1499年）'),
    (None, 'Bisutun b. Jahangir', '比苏屯·本·贾汉吉尔', 1499, 1507, MO, X, X, 'killed his brother Ka\'us; murdered by one of his wives (Madelung 904–13/1499–1507)', '杀其兄卡乌斯；为其一妻所杀（马德隆：伊历904—913年／1499—1507年）'),
    (None, 'Bahman b. Bisutun', '巴赫曼·本·比苏屯', 1507, 1550, MO, X, X, 'married a sister of Soltan-Ahmad Khan of Gilan (Madelung 913–57/1507–50)', '娶吉兰之苏丹-艾哈迈德汗之妹（马德隆：伊历913—957年／1507—1550年）'),
    (None, 'Kayumarth b. Bahman', '凯尤马尔斯·本·巴赫曼', 1550, 1576, MO, X, C_, 'visited the court of Shah Tahmasp; d. after 984/1576', '屡朝塔赫玛斯普沙之廷；卒于伊历984年／1576年后'),
    (None, 'Sultan Aziz b. Kayumarth', '苏丹·阿齐兹·本·凯尤马尔斯', 1576, 1586, MO, C_, C_, 'killed with five sons by Sultan Muhammad of Kujur (c. 994/1586)', '与五子为库朱尔之苏丹·穆罕默德所杀（约伊历994年／1586年）'),
    (None, 'Jahangir b. Aziz', '贾汉吉尔·本·阿齐兹', 1586, 1594, MO, C_, X, 'surrendered his possessions to Shah Abbas (1002/1593–94) and was given an estate near Saveh', '献其领地于阿拔斯沙（伊历1002年／1593—94年），受萨韦附近之庄园', 'disputed')],
   'enwiki;' + IBAD + ';' + NBAD, title=MAL)

# --- Togha Temür, Amir Vali
RR(TTK, L2('Togha Temür', 'Bosworth', '', '博斯沃思'), [
    (None, 'Togha Temür', '脱合帖木儿', 1336, 1353, MO, C_, X, 'proclaimed khan in Khurasan a few months after Abu Sa\'id\'s death (Bosworth 739/1338); murdered by the Sarbadars (late 1353)', '不赛因卒后数月于呼罗珊称汗（博斯沃思：伊历739年／1338年）；为萨尔巴达尔所杀（1353年末）')],
   'enwiki;' + NILK, title=KHN)
RR(AVA, L2('Amir Vali', '', '', ''), [
    (None, 'Amir Vali', '埃米尔瓦里', 1356, 1384, MO, C_, X, 'son of Shaykh Ali Hindu; took Astarabad (c. 1356); fled to the Jalayirids before Timur (1384); killed in a revolt (1386)', '谢赫·阿里·欣杜之子；取阿斯塔拉巴德（约1356年）；帖木儿来时奔札剌亦儿家（1384年）；起兵被杀（1386年）', 'disputed')],
   W, title=AMI)

# --- Sarbadars (leaders without a dynasty: role effective ruler; the chronology after 1351 is confused in the sources, Smith 1970)
RR(SAR, ('Bosworth; enwiki "Sarbadars"', '博斯沃思；英文维基“萨尔巴达尔”'), [
    (None, 'Abd al-Razzaq', '阿卜杜·拉扎克', 1337, 1338, EF, X, X, 'raised the revolt and coined as amir (Bosworth 737/1337); killed by his brother', '起事并以埃米尔铸币（博斯沃思：伊历737年／1337年）；为其弟所杀'),
    (None, 'Wajih al-Din Mas\'ud', '瓦吉赫丁·马苏德', 1338, 1344, EF, X, X, 'brother of Abd al-Razzaq; captured and executed in Rustamdar (1344) (Bosworth gives Ay Temür from 743/1343)', '阿卜杜·拉扎克之弟；于鲁斯塔姆达尔被擒杀（1344年）（博斯沃思以艾·帖木儿始于伊历743年／1343年）'),
    (None, 'Hasan Juri', '哈桑·朱里', 1340, 1342, EF, C_, X, 'dervish shaykh proclaimed joint ruler by Mas\'ud; killed at Zava (1342)', '苦修者谢赫，马苏德立为共治者；殁于扎瓦（1342年）', 'disputed', SHK),
    (None, 'Muhammad Ay Temür', '穆罕默德·艾·帖木儿', 1344, 1346, EF, X, X, 'Mas\'ud\'s commander; killed 747/1346', '马苏德之部将；伊历747年／1346年被杀'),
    (None, 'Kulu Isfandiyar', '库卢·伊斯凡迪亚尔', 1346, 1347, EF, X, X, 'commander (enwiki list)', '部将（英文维基列表）', 'disputed'),
    (None, 'Shams al-Din Ali', '沙姆斯丁·阿里', 1347, 1352, EF, X, C_, 'Khwaja Taj al-Din Ali Chishumi, dervish; reformed the finances; murdered by Haydar Qassab (Bosworth 748/1347)', '霍贾·塔吉丁·阿里·奇舒米，苦修者；整顿财政；为海达尔·卡萨卜所杀（博斯沃思：伊历748年／1347年）'),
    (None, 'Yahya Karavi', '叶海亚·卡拉维', 1352, 1356, EF, C_, C_, 'killed Togha Temür (1353); murdered (Bosworth 752–9/1351–7)', '杀脱合帖木儿（1353年）；遇害（博斯沃思：伊历752—759年／1351—1357年）'),
    (None, 'Zahir al-Din Karavi', '扎希尔丁·卡拉维', 1356, 1357, EF, C_, C_, 'nephew of Yahya, installed and removed by Haydar Qassab', '叶海亚之侄，海达尔·卡萨卜所立所废', 'disputed'),
    (None, 'Haydar Qassab', '海达尔·卡萨卜', 1357, 1358, EF, C_, C_, 'murderer of Shams al-Din Ali; stabbed by an assassin', '杀沙姆斯丁·阿里者；遇刺身亡', 'disputed'),
    (None, 'Lutf Allah', '卢特夫拉', 1358, 1361, EF, C_, C_, 'son of Mas\'ud; overthrown by Hasan Damghani', '马苏德之子；为哈桑·达姆加尼所推翻', 'disputed'),
    (None, 'Hasan Damghani', '哈桑·达姆加尼', 1361, 1362, EF, C_, X, 'destroyed Darvish Aziz\'s Mahdist state at Mashhad; killed by his men when Ali Mu\'ayyad took Sabzevar', '灭达尔维什·阿齐兹于马什哈德之马赫迪政权；阿里·穆阿亚德取萨卜泽瓦尔后为其部下所杀', 'disputed'),
    (None, 'Khwaja Ali Mu\'ayyad', '霍贾·阿里·穆阿亚德', 1362, 1376, EF, X, C_, 'first reign (Bosworth 763/1362); made Twelver Shi\'ism the state religion; driven out by Rukn al-Din', '第一次在位（博斯沃思：伊历763年／1362年）；立十二伊玛目派为国教；为鲁肯丁所逐'),
    (None, 'Rukn al-Din', '鲁肯丁', 1376, 1379, EF, C_, C_, 'dervish of Darvish Aziz\'s order, backed by Shah Shuja (Bosworth 778/1376)', '达尔维什·阿齐兹教团之苦修者，得沙·舒贾支持（博斯沃思：伊历778年／1376年）', '', SHK),
    (None, 'Khwaja Ali Mu\'ayyad', '霍贾·阿里·穆阿亚德', 1379, 1381, EF, C_, X, 'second reign, restored by Amir Vali (Bosworth 781/1379); submitted to Timur (1381) and governed Sabzevar for him to his death (1386)', '第二次在位，由埃米尔瓦里复立（博斯沃思：伊历781年／1379年）；降帖木儿（1381年），为其治萨卜泽瓦尔至卒（1386年）')],
   'enwiki;' + NSAR, title=AMI)

# --- Mar'ashis
RR(MAR, ('fawiki "مرعشیان"; enwiki "Mir-i Buzurg"; Iranica "Baduspanids"', '波斯文维基“马拉什家”；英文维基“米尔-伊·布祖尔格”；《伊朗百科全书》“巴杜斯潘王朝”'), [
    (None, 'Mir-i Buzurg', '米尔-伊·布祖尔格', 1359, 1362, MO, X, X, 'Qavam al-Din, founder; gave the government to his sons (1362) and kept the spiritual lead; d. 1379 (fawiki Muharram 784/1382)', '卡瓦姆丁，创立者；以政事付诸子（1362年），自保精神领袖；卒于1379年（波斯文维基：伊历784年穆哈兰月／1382年）'),
    (None, 'Kamal al-Din I', '卡马勒丁一世', 1362, 1393, MO, X, X, 'son of Mir-i Buzurg, at Sari, head of the house; deported by Timur, d. at Kashgar', '米尔-伊·布祖尔格之子，据萨里，为一家之首；为帖木儿所徙，卒于喀什噶尔'),
    (None, 'Sayyid Ali Sari', '赛义德·阿里·萨里', 1404, 1417, MO, C_, X, 'son of Kamal al-Din; given Amol by Timur (1403/04), at Sari from 1406; d. 820/1417', '卡马勒丁之子；帖木儿以阿莫勒授之（1403/04年），1406年起据萨里；卒于伊历820年／1417年'),
    (None, 'Sayyid Ali Amuli', '赛义德·阿里·阿莫利', 1409, 1421, RC, C_, X, 'of the Amol line; held Amol with his nephew\'s consent; expelled 824/1421', '阿莫勒一系；经其侄同意据阿莫勒；伊历824年／1421年被逐', 'disputed'),
    (None, 'Murtaza', '穆尔塔扎', 1417, 1433, MO, X, X, 'son of Ali Sari; Shah Rukh confirmed him; d. 4 Safar 837/20 September 1433', '阿里·萨里之子；沙哈鲁确认之；卒于伊历837年色法尔月4日／1433年9月20日'),
    (None, 'Muhammad', '穆罕默德', 1433, 1452, MO, X, X, 'son of Murtaza; fought the Amol line with the Timurid Amir Hindu; d. 856/1452', '穆尔塔扎之子；借帖木儿家之埃米尔欣杜与阿莫勒一系交战；卒于伊历856年／1452年'),
    (None, 'Abd al-Karim I', '阿卜杜·卡里姆一世', 1452, 1460, MO, X, X, 'son of Muhammad, from Jahanshah\'s camp; d. 5 Rabi I 865/19 December 1460', '穆罕默德之子，来自贾汉·沙之营；卒于伊历865年剌比阿·敖外鲁月5日／1460年12月19日'),
    (None, 'Abdallah', '阿卜杜拉', 1460, '', MO, X, X, 'son of Abd al-Karim I, raised young; the Ruzafzun family powerful in his reign', '阿卜杜·卡里姆一世之子，幼年即位；其时鲁扎夫宗家势盛'),
    (None, 'Zayn al-Abidin', '宰因·阿比丁', '', 1489, MO, X, C_, 'claimed Mazandaran after Abdallah\'s death; fought Abd al-Karim II until about 894/1489', '阿卜杜拉死后自称马赞德兰之主；与阿卜杜·卡里姆二世交战至约伊历894年／1489年', 'disputed'),
    (None, 'Abd al-Karim II', '阿卜杜·卡里姆二世', 1469, 1489, RC, C_, C_, 'son of Abdallah, placed at Sari by Uzun Hasan; rival of Zayn al-Abidin and Mir Shams al-Din', '阿卜杜拉之子，乌宗·哈桑立于萨里；宰因·阿比丁与米尔·沙姆斯丁之对手', 'disputed'),
    (None, 'Mir Shams al-Din', '米尔·沙姆斯丁', 1489, 1504, MO, C_, C_, 'brother of Zayn al-Abidin; visited Shah Ismail (906/1500); d. about three years before 912/1507', '宰因·阿比丁之弟；朝伊斯玛仪沙（伊历906年／1500年）；约卒于伊历912年／1507年前三年'),
    (None, 'Mir Kamal al-Din II', '米尔·卡马勒丁二世', 1504, 1507, MO, C_, X, 'son of Mir Shams al-Din; executed by Aqa Rustam Ruzafzun (912/1507)', '米尔·沙姆斯丁之子；为阿加·鲁斯塔姆·鲁扎夫宗所杀（伊历912年／1507年）'),
    (None, 'Aqa Rustam Ruzafzun', '阿加·鲁斯塔姆·鲁扎夫宗', 1507, 1511, EF, X, C_, 'the Mar\'ashis\' commander; ruled Sari in his own name under Shibani Khan; d. after Shibani\'s fall (1510/11)', '马拉什家之统帅；于昔班尼汗宗主下以己名据萨里；昔班尼败亡后卒（1510/11年）', '', RUL),
    (None, 'Mir Ali', '米尔·阿里', 1514, 1521, MO, X, X, 'ruler of Amol; granted all Mazandaran by Shah Ismail after Chaldiran (920/1514); d. 927/1521', '阿莫勒之主；查尔迪兰之战后伊斯玛仪沙授以全马赞德兰（伊历920年／1514年）；卒于伊历927年／1521年'),
    (None, 'Abd al-Karim II', '阿卜杜·卡里姆二世', 1521, 1526, MO, X, X, 'second time, over all Mazandaran; d. 932/1526', '第二次，统全马赞德兰；卒于伊历932年／1526年'),
    (None, 'Mir Shahi', '米尔·沙希', 1526, 1531, MO, X, C_, 'son of Abd al-Karim II; defeated by Aqa Muhammad Ruzafzun and killed at Damavand', '阿卜杜·卡里姆二世之子；为阿加·穆罕默德·鲁扎夫宗所败，于达马万德被杀', 'disputed'),
    (None, 'Mir Abdallah', '米尔·阿卜杜拉', 1533, 1561, MO, C_, X, 'Khan Kuchak, son of Mir Sultan Mahmud; father of Khayr al-Nisa Begum; murdered by Mir Sultan Murad (968/1561)', '小汗，米尔·苏丹·马哈茂德之子；海尔·尼萨贝古姆之父；为米尔·苏丹·穆拉德所杀（伊历968年／1561年）'),
    (None, 'Mir Sultan Murad Khan', '米尔·苏丹·穆拉德汗', 1561, 1575, MO, X, X, 'confirmed by Shah Tahmasp; d. 983/1575', '塔赫玛斯普沙确认之；卒于伊历983年／1575年'),
    (None, 'Mirza Khan', '米尔扎汗', 1575, 1580, MO, X, C_, 'Mir Sultan Mahmud, son of Murad; besieged at Firuzjah and killed on the way to Qazvin (about 988/1580)', '米尔·苏丹·马哈茂德，穆拉德之子；被围于菲鲁兹贾堡，赴加兹温途中被杀（约伊历988年／1580年）'),
    (None, 'Mir Ali Khan', '米尔·阿里汗', 1578, 1581, MO, X, X, 'son of Qavam al-Din, cousin of Khayr al-Nisa Begum, appointed to Mazandaran by the Safavid court (Madelung 985–89/1577–81)', '卡瓦姆丁之子，海尔·尼萨贝古姆之表兄弟，萨法维朝廷任以马赞德兰（马德隆：伊历985—989年／1577—1581年）'),
    (None, 'Mir Husayn Khan', '米尔·侯赛因汗', 1581, 1584, MO, C_, X, 'son of Hasan Mar\'ashi, appointed by Shah Muhammad; murdered by allies of Bahman of Larijan (992/1584)', '哈桑·马拉什之子，沙·穆罕默德所任；为拉里詹之巴赫曼之党所杀（伊历992年／1584年）')],
   MSRC, title=SAY)

# --- Eshaqvand
RR(ISH, ('enwiki "Eshaqvand dynasty"', '英文维基“伊斯哈格王朝”'), [
    (None, 'Amira Dubbaj I', '阿米拉·杜巴吉一世', 1365, 1410, MO, FL, C_, 'ruler of Fuman, Masuleh and Tulam by 766/1364–65; at the battle of Rasht (1389); d. about 1409–10', '伊历766年／1364—65年已为福曼、马苏莱与图拉姆之主；参与拉什特之战（1389年）；约1409—10年卒'),
    (None, 'Ala al-Din I', '阿拉丁一世', 1410, 1434, MO, C_, C_, 'son of Amira Dubbaj I', '阿米拉·杜巴吉一世之子'),
    (None, 'Amira Dubbaj II', '阿米拉·杜巴吉二世', 1434, 1441, MO, C_, C_, 'son of Ala al-Din I; his son Ala al-Din died 1440–41 after meddling in Biya-pish', '阿拉丁一世之子；其子阿拉丁干预比亚皮什后卒于1440—41年', 'disputed'),
    (None, 'Amira Ala al-Din II', '阿米拉·阿拉丁二世', 1441, 1476, MO, C_, X, 'took Rasht for Amira Muhammad Tijaspi and then for himself (1460); d. 1476', '为阿米拉·穆罕默德·蒂贾斯皮取拉什特，后自据之（1460年）；卒于1476年'),
    (None, 'Husam al-Din', '胡萨姆丁', 1457, 1459, RC, C_, X, 'cousin of Ala al-Din II, held Fuman for two years until May 1459', '阿拉丁二世之堂兄弟，据福曼两年至1459年5月', 'disputed'),
    (None, 'Amira Dubbaj b. Husam al-Din', '阿米拉·杜巴吉·本·胡萨姆丁', 1476, 1478, MO, X, C_, 'chosen by the people when Ala al-Din\'s son declined', '阿拉丁之子辞位后为民众所推'),
    (None, 'Amira Ishaq', '阿米拉·伊斯哈格', 1478, 1501, MO, C_, X, 'seized power with the help of Soltan-Mohammad Kiya (1477–78); defeated the Kia (1501); d. 1501', '借苏丹-穆罕默德·基亚之助夺权（1477—78年）；败基亚家（1501年）；卒于1501年'),
    (None, 'Amira Ala al-Din III', '阿米拉·阿拉丁三世', 1501, 1501, MO, X, X, 'nephew of Ishaq; murdered in a plot of the commander Abbas', '伊斯哈格之侄；死于统帅阿拔斯之谋', 'disputed'),
    (None, 'Amira Hesam al-Din', '阿米拉·赫萨姆丁', 1501, 1516, MO, X, X, 'brother of Ala al-Din III, son-in-law of Abbas; sacked Lahijan (1507); d. 1516', '阿拉丁三世之弟，阿拔斯之婿；劫拉希詹（1507年）；卒于1516年'),
    (None, 'Amira Dubbaj III', '阿米拉·杜巴吉三世', 1516, 1536, MO, X, X, 'styled Muzaffar Sultan (1519), son of Hesam al-Din; Shah Ismail\'s son-in-law (1520); joined Suleiman at Khoy (1534); burnt at Tabriz (1535–36)', '号穆扎法尔·苏丹（1519年），赫萨姆丁之子；伊斯玛仪沙之婿（1520年）；于霍伊投苏莱曼（1534年）；于大不里士被焚（1535—36年）'),
    (None, 'Amira Shahrukh', '阿米拉·沙赫鲁赫', 1544, 1550, MO, C_, C_, 'a kinsman invited by the people of Fuman (1543–44); burnt at Tabriz after seven years', '民众所迎之宗人（1543—44年）；七年后于大不里士被焚'),
    (None, 'Sultan Mahmud', '苏丹·马哈茂德', 1558, 1560, MO, X, C_, 'son of Muzaffar Sultan, appointed by Shah Tahmasp with Khan Ahmad Khan as guardian (1558); poisoned at Shiraz', '穆扎法尔·苏丹之子，塔赫玛斯普沙所立，汗·艾哈迈德汗为其监护（1558年）；于设拉子被毒', 'disputed', 'title.sultan'),
    (None, 'Jamshid Khan', '贾姆希德汗', 1565, 1581, MO, C_, X, 'son of Sultan Mahmud, appointed at ten by Shah Tahmasp; moved the capital to Rasht (1572–73); removed in a coup (1581)', '苏丹·马哈茂德之子，十岁时为塔赫玛斯普沙所立；迁都拉什特（1572—73年）；1581年政变被废', 'disputed', KHN),
    (None, 'Muhammad Amin Khan', '穆罕默德·阿明汗', 1581, 1591, MO, X, X, 'son of Jamshid Khan, restored by the shah\'s Ustajlu amirs; seized by Khan Ahmad Khan and died at Ganja', '贾姆希德汗之子，沙之乌斯塔吉卢诸埃米尔复立之；为汗·艾哈迈德汗所掳，卒于占贾', '', KHN),
    (None, 'Ibrahim Khan', '易卜拉欣汗', 1581, 1592, RC, X, X, 'his brother, at Fuman under his guardian Ali Beg Sultan', '其弟，在监护人阿里·贝格·苏丹下据福曼', '', KHN)],
   ESRC, title=AMI)

# --- Musha'sha'
RR(MUS, ('Bosworth; enwiki "Musha\'sha\'"', '博斯沃思；英文维基“穆沙沙阿王朝”'), [
    (None, 'Muhammad b. Falah', '穆罕默德·本·法拉赫', 1441, 1453, MO, X, X, 'first period (Bosworth from 839/1435); took Huwayza (1441)', '第一时期（博斯沃思：自伊历839年／1435年）；取胡韦扎（1441年）'),
    (None, 'Sultan Ali', '苏丹·阿里', 1453, 1457, EF, X, X, 'son of Ibn Falah, ruling as his father\'s deputy (Bosworth 857–61/1453–7); raided Najaf', '伊本·法拉赫之子，以其父副手统治（博斯沃思：伊历857—861年／1453—1457年）；袭纳杰夫'),
    (None, 'Muhammad b. Falah', '穆罕默德·本·法拉赫', 1457, 1466, MO, X, X, 'second period; d. 870/1466', '第二时期；卒于伊历870年／1466年'),
    (None, 'Sultan Muhsin', '苏丹·穆赫辛', 1466, 1500, MO, X, C_, 'son of Ibn Falah; d. 905/1500 or c. 914/1508 (Bosworth)', '伊本·法拉赫之子；卒于伊历905年／1500年或约914年／1508年（博斯沃思）', 'disputed'),
    (None, 'Falah b. Muhsin', '法拉赫·本·穆赫辛', 1500, 1508, MO, C_, X, 'son of Muhsin; the family\'s independence ended by Shah Ismail (1508); d. 920/1514', '穆赫辛之子；伊斯玛仪沙终结此家之独立（1508年）；卒于伊历920年／1514年', 'disputed')],
   MUSRC, title=SAY)
assert {r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED} == set(), 'unchecked legacy ruler rows left'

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
def S(pid, gov, caps, rel, lang, eth, govtype=ABS, gcert='probable'):
    s_, e_ = whole(pid)
    att_rng(pid, 'government_type', govtype, '', s_, e_, 'true', gov[0], gov[1], gcert)
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4], r[5]) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, role, a, b, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
SUN = ('rel.sunni_islam', 'Sunni Islam, with Sufi orders', '逊尼派伊斯兰教，有苏菲教团')
TWS = ('rel.twelver_islam', 'Twelver Shi\'i Islam', '十二伊玛目派伊斯兰教')
PRS = ('lang.persian', 'Persian, of the chancery, coins and literature', '波斯语，文书、钱币与文学之语言')
ARB = ('lang.arabic', 'Arabic, of law and religion', '阿拉伯语，法律与宗教之语言')
MZN = ('lang.mazanderani', 'Mazandarani (Tabari), the spoken language', '马赞德兰语（塔巴里语），口语')
GLK = ('lang.gilaki', 'Gilaki, the spoken language', '吉拉基语，口语')
MON = ('lang.middle_mongol', 'Mongolian, in documents beside Persian', '蒙古语，与波斯语并用于文书')
HER = ('Hereditary rule of the ruler\'s house with its amirs', '君主家族与诸埃米尔之世袭统治')
SAYG = ('Hereditary rule of a sayyid family, heads of a religious community', '赛义德家族之世袭统治，兼为宗教社群之首')
S(MUZ, ('Rule of the Muzaffarid princes, from 1354 as walis of the Abbasid caliph, with Persian viziers and Mongol tribes', '莫扎法尔诸王子之统治，1354年起为阿拔斯哈里发之瓦利，有波斯维齐尔与蒙古诸部'),
  [('place.yazd', 1335, 1340, 'Yazd', '亚兹德'), ('place.kerman', 1340, 1353, 'Kerman', '克尔曼'), ('place.shiraz', 1353, 0, 'Shiraz', '设拉子')],
  [SUN], [PRS, ARB], [('eth.persian', 'The Muzaffarid house, of Khurasanian Arab descent and thoroughly Persianised', '莫扎法尔家族，出自呼罗珊阿拉伯人而已全然波斯化')])
S(INJ, ('Rule of the Inju brothers, former governors of the crown estates', '因朱兄弟之统治，原为御产总督'),
  [('place.shiraz', 0, 1353, 'Shiraz', '设拉子'), ('place.isfahan', 1353, 0, 'Isfahan', '伊斯法罕')], [SUN], [PRS, ARB],
  [('eth.persian', 'The Inju family, claiming descent from Abd-Allah Ansari of Herat', '因朱家族，自称出自赫拉特之阿卜杜拉·安萨里')])
S(CHB, ('Rule of the Chobanid amirs through puppet khans, with Mongol and Turkish emirs', '丘拜尼家诸异密以傀儡诸汗统治，有蒙古与突厥诸埃米尔'),
  [('place.tabriz', 0, 0, 'Tabriz', '大不里士')], [SUN], [PRS, MON], [('eth.mongol', 'The Chobanid house, of the Suldus tribe', '丘拜尼家族，出自速勒都思部')])
S(AFR, ('Rule of the Chulabi ispahbad over Amol', '丘拉比伊斯帕赫巴德对阿莫勒之统治'), [('place.amol', 0, 0, 'Amol', '阿莫勒')], [TWS], [MZN, PRS],
  [('eth.mazandrani', 'The Chulabi (Chalavi) family of Amol', '阿莫勒之丘拉比（查拉维）家族')])
S(FIR, ('Hereditary rule of the Afrasiyabid house from its Alborz castles', '阿弗拉西亚布家族据厄尔布尔士诸堡之世袭统治'), [('place.firuzkuh', 0, 0, 'Firuzkuh', '菲鲁兹库赫')], [TWS], [MZN, PRS],
  [('eth.mazandrani', 'The Chulabi family of Amol', '阿莫勒之丘拉比家族')])
S(KK, SAYG, [('place.lahijan', 0, 0, 'Lahijan, with Ranekuh', '拉希詹，兼拉内库赫')],
  [('rel.zaydi_islam', 'Zaydi Islam; the Kia were imams of the Zaydis of Gilan', '栽德派伊斯兰教；基亚家为吉兰栽德派之伊玛目', 'probable', 1376, 1505),
   ('rel.twelver_islam', 'Twelver Shi\'i Islam under the Safavids', '萨法维时之十二伊玛目派伊斯兰教', 'probable', 1506, 1592)],
  [PRS, GLK], [('eth.gilak', 'The Kia family of Biya-pish', '比亚皮什之基亚家族')])
S(HOR, ('Rule of the king of Hormuz with powerful viziers and a merchant court', '霍尔木兹国王与权臣维齐尔及商贾宫廷之统治'),
  [('place.hormuz', 0, 0, 'Old Hormuz near Minab, from 1301 the island of Jarun', '米纳卜附近之旧霍尔木兹，1301年起为哲朗岛')], [SUN], [PRS, ARB],
  [('eth.arab', 'The ruling house, of Arab (probably Omani) origin; the administration largely Persian', '统治家族出自阿拉伯人（或出自阿曼）；行政多为波斯人')])
S(BAD, ('Hereditary rule of the ustandar over the highland lords of Ruyan', '乌斯坦达尔对鲁扬山地诸领主之世袭统治'), [('place.kojur', 0, 0, 'Kaju, refounded as Kojur (1346); Kayumarth at Nur', '卡朱，1346年重建为库朱尔；凯尤马尔斯驻努尔')],
  [('rel.zaydi_islam', 'Zaydi Islam (Ibn Isfandiyar on Kay Ka\'us)', '栽德派伊斯兰教（伊本·伊斯凡迪亚尔记凯·卡乌斯）', 'probable', 1108, 1404),
   ('rel.twelver_islam', 'Twelver Shi\'i Islam, adopted by Kayumarth I', '凯尤马尔斯一世所奉之十二伊玛目派伊斯兰教', 'probable', 1405, 1453)],
  [PRS, MZN], [('eth.mazandrani', 'The Baduspanid house of Ruyan', '鲁扬之巴杜斯潘家族')])
for pid_, cap in ((KUJ, ('place.kojur', 0, 0, 'Kojur', '库朱尔')), (NUR, ('place.nur_baladeh', 0, 0, 'The castle of Nur', '努尔堡'))):
    S(pid_, ('Hereditary rule of the malik over his share of Rustamdar', '马利克对其所得鲁斯塔姆达尔之世袭统治'), [cap], [TWS], [PRS, MZN],
      [('eth.mazandrani', 'The Baduspanid house of Ruyan', '鲁扬之巴杜斯潘家族')])
S(TTK, ('Rule of a Chinggisid khan over the Chete and allied tribes and the princes of the east', '成吉思汗系之汗对切特及诸盟部与东方诸侯之统治'),
  [('place.gorgan', 0, 0, 'Astarabad and the camps of Gurgan', '阿斯塔拉巴德与戈尔甘之营帐', 'seat', 'disputed')], [SUN], [PRS, MON],
  [('eth.mongol', 'Togha Temür, of the house of Qasar, and the Chete nomads', '合撒儿家之脱合帖木儿与切特游牧部')])
S(SAR, ('Rule of the Sarbadar leaders, secular commanders and dervish shaykhs in turn, without a dynasty ("an oligarchy or a republic", enwiki)', '萨尔巴达尔首领之统治，世俗统帅与苦修者谢赫交替，无王朝（英文维基：“寡头或共和”）'),
  [('place.sabzevar', 0, 0, 'Sabzevar', '萨卜泽瓦尔')],
  [('rel.shia_islam', 'Shi\'i dervishes and Sunni notables; Twelver Shi\'ism the state religion under Ali Mu\'ayyad (from 1362)', '什叶派苦修者与逊尼派显贵；阿里·穆阿亚德时（1362年起）以十二伊玛目派为国教', 'disputed')],
  [PRS], [('eth.persian', 'The Sabzevari gentry, dervishes and guilds', '萨卜泽瓦尔之士绅、苦修者与行会')], govtype='gov.rep.oligarchic', gcert='disputed')
S(AVA, HER, [('place.gorgan', 0, 0, 'Astarabad', '阿斯塔拉巴德'), ('place.semnan', 1366, 1374, 'Semnan while Astarabad was lost', '失阿斯塔拉巴德时之塞姆南', 'secondary', 'disputed')],
  [('rel.shia_islam', 'Shi\'i Islam, declared to win the Shi\'is of Mazandaran (for a time Sunni)', '什叶派伊斯兰教，宣奉以争取马赞德兰之什叶派（一度改奉逊尼）', 'disputed')], [PRS], [])
S(MAR, SAYG, [('place.sari', 0, 0, 'Sari', '萨里'), ('place.amol', 0, 0, 'Amol, seat of the rival line', '阿莫勒，对立一系之驻地', 'secondary', 'probable')], [TWS], [PRS, MZN],
  [('eth.mazandrani', 'The Mar\'ashi sayyids of Mazandaran', '马赞德兰之马拉什赛义德')])
S(ISH, HER, [('place.fuman', 0, 1572, 'Fuman', '福曼'), ('place.rasht', 1572, 0, 'Rasht (from 1572–73)', '拉什特（1572—73年起）')],
  [('rel.sunni_islam', 'Sunni Islam (Shafi\'i)', '逊尼派伊斯兰教（沙斐仪派）')], [PRS, GLK], [('eth.gilak', 'The Eshaqvand house of Fuman', '福曼之伊斯哈格家族')])
S(MUS, ('Rule of the Mahdist sayyid over the Arab tribes of the marshes', '马赫迪派赛义德对沼泽阿拉伯诸部之统治'), [('place.hoveyzeh', 0, 0, 'Huwayza', '胡韦扎')],
  [('rel.shia_islam', 'Extremist (ghulat) Shi\'ism of Ibn Falah\'s Kalam al-Mahdi', '伊本·法拉赫《马赫迪之言》之极端（古拉特）什叶派')], [ARB, PRS],
  [('eth.arab', 'The Musha\'sha\' sayyids and the Arab tribes of the marshes', '穆沙沙阿赛义德与沼泽阿拉伯诸部')], govtype='gov.theocracy')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; about 5–7 people per km² on the Iranian plateau, 15–30 in Gilan and Mazandaran).', '人口：估计（数量级；伊朗高原约每平方公里五至七人，吉兰与马赞德兰十五至三十人）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
NOP = ('(no Cliopatria polygon)', '（Cliopatria无多边形）')
MEAS = {
    MUZ: [G(283.6, 1345, 1.4, 'Muzaffarids', '1344–1362', 'Yazd and Kerman with their deserts.', '亚兹德与克尔曼及其荒漠。'),
          E(395, 1357, 2.37, 'Yazd, Kerman, Fars and Isfahan after 1353.', '1353年后之亚兹德、克尔曼、法尔斯与伊斯法罕。'),
          G(369.5, 1370, 2.1, 'Muzaffarids', '1363–1374'), G(271, 1388, 1.6, 'Muzaffarids', '1385–1394')],
    INJ: [E(120, 1340, 0.74, 'Fars round Shiraz with Isfahan.', '设拉子周边之法尔斯兼伊斯法罕。'),
          G(85.8, 1348, 0.83, 'Injuids', '1344–1351', 'The polygon leaves Shiraz outside; probably too small.', '此多边形未含设拉子，或偏小。', 'disputed')],
    CHB: [E(185, 1340, 1.18, 'Azerbaijan, Arran and part of Persian Iraq ' + NOP[0] + ' for 1338–1343).', '阿塞拜疆、阿兰与波斯伊拉克一部' + NOP[1] + '。'),
          G(207.6, 1350, 1.3, 'Chobanids', '1344–1351')],
    AFR: [E(7.6, 1355, 0.142, 'Amol and its district ' + NOP[0] + '.', '阿莫勒及其地区' + NOP[1] + '。')],
    FIR: [E(10.5, 1440, 0.083, 'Firuzkuh and Damavand ' + NOP[0] + '.', '菲鲁兹库赫与达马万德' + NOP[1] + '。'),
          E(32, 1495, 0.21, 'Firuzkuh, Damavand, western Mazandaran, Ray and Semnan under Kiya Husayn II.', '基亚·侯赛因二世时之菲鲁兹库赫、达马万德、马赞德兰西部、赖伊与塞姆南。')],
    KK: [E(14, 1382, 0.26, 'Biya-pish with Deylaman and Qazvin (1379–1386) ' + NOP[0] + '.', '比亚皮什兼德莱曼与加兹温（1379—1386年）' + NOP[1] + '。'),
         E(9.5, 1410, 0.215, 'Biya-pish and Deylamestan.', '比亚皮什与德莱木斯坦。'), E(10.5, 1480, 0.275, 'Biya-pish and Deylamestan, with suzerainty over Biya-pas.', '比亚皮什与德莱木斯坦，兼宗主比亚帕斯。'),
         E(10, 1550, 0.305, 'Biya-pish.', '比亚皮什。')],
    HOR: [E(16, 1200, 0.095, 'Mughistan and Minab with Qalhat ' + NOP[0] + '.', '穆吉斯坦与米纳卜兼卡尔哈特' + NOP[1] + '。'),
          E(24, 1270, 0.145, 'the coasts of Mughistan and Oman.', '穆吉斯坦与阿曼之海岸。'),
          E(42, 1330, 0.24, 'the islands, Bahrain and Qatif and the coasts of Fars and Oman.', '诸岛、巴林与卡提夫及法尔斯与阿曼之海岸。'),
          E(52, 1400, 0.29, 'the islands and both coasts of the strait with Bahrain.', '诸岛与海峡两岸兼巴林。'),
          E(46, 1480, 0.31, 'the islands and both coasts of the strait; Bahrain lost (1439).', '诸岛与海峡两岸；巴林已失（1439年）。')],
    BAD: [E(5.5, 1150, 0.058, 'Ruyan ' + NOP[0] + '.', '鲁扬' + NOP[1] + '。'), E(6.5, 1270, 0.068, 'Ruyan and Daylaman.', '鲁扬与德莱曼。'),
          E(16, 1345, 0.155, 'Rustamdar with the southern Alborz from Qazvin to Semnan.', '鲁斯塔姆达尔兼加兹温至塞姆南之厄尔布尔士南麓。'),
          E(5.2, 1392, 0.056, 'Rustamdar.', '鲁斯塔姆达尔。'), E(9.2, 1430, 0.097, 'Rustamdar with Taleqan.', '鲁斯塔姆达尔兼塔莱甘。')],
    KUJ: [E(4.2, 1470, 0.046, 'Kojur and Natel ' + NOP[0] + '.', '库朱尔与纳特尔' + NOP[1] + '。'), E(4.4, 1550, 0.052, 'Kojur and Natel.', '库朱尔与纳特尔。')],
    NUR: [E(3.2, 1480, 0.036, 'Nur and Lavasan ' + NOP[0] + '.', '努尔与拉瓦桑' + NOP[1] + '。'), E(3.4, 1550, 0.041, 'Nur, Natelrostaq and Lavasan.', '努尔、纳特尔鲁斯塔格与拉瓦桑。')],
    TTK: [E(155, 1345, 0.82, 'Gurgan and western Khurasan ' + NOP[0] + '.', '戈尔甘与呼罗珊西部' + NOP[1] + '。')],
    SAR: [E(85, 1342, 0.52, 'Sabzevar, Nishapur, Jajarm, Damghan and Gurgan at Mas\'ud\'s height; Cliopatria\'s polygon of 419 thousand km² (1344–1394) takes in Togha Temür\'s and the Caspian lands.', '马苏德极盛时之萨卜泽瓦尔、内沙布尔、贾杰尔姆、达姆甘与戈尔甘；Cliopatria之四十一万九千平方公里多边形（1344—1394年）含脱合帖木儿与里海诸地。'),
          E(38, 1355, 0.29, 'the Sabzevar district with Nishapur and Juvain.', '萨卜泽瓦尔地区兼内沙布尔与朱瓦因。'),
          E(62, 1370, 0.41, 'western Khurasan from Sabzevar to Nishapur and Esfarayen.', '自萨卜泽瓦尔至内沙布尔与伊斯法拉因之呼罗珊西部。')],
    AVA: [E(27, 1375, 0.187, 'Astarabad, Bistam, Damghan and Semnan ' + NOP[0] + '.', '阿斯塔拉巴德、比斯塔姆、达姆甘与塞姆南' + NOP[1] + '。')],
    MAR: [E(31, 1385, 0.46, 'Mazandaran with Rustamdar (from 1381) ' + NOP[0] + '.', '马赞德兰兼鲁斯塔姆达尔（1381年起）' + NOP[1] + '。'),
          E(18.5, 1430, 0.31, 'Sari and Amol with their districts.', '萨里与阿莫勒及其地区。'), E(20.5, 1480, 0.335, 'eastern and central Mazandaran.', '马赞德兰东部与中部。'),
          E(21, 1540, 0.37, 'Mazandaran.', '马赞德兰。')],
    ISH: [E(4.3, 1400, 0.105, 'Fuman, Masuleh and Tulam ' + NOP[0] + '.', '福曼、马苏莱与图拉姆' + NOP[1] + '。'), E(6.2, 1480, 0.152, 'Fuman and Rasht.', '福曼与拉什特。'),
          E(6.6, 1520, 0.163, 'Biya-pas with Kuchisfahan.', '比亚帕斯兼库奇斯法罕。'), E(5.1, 1547, 0.122, 'Fuman.', '福曼。'), E(6.3, 1575, 0.172, 'Biya-pas.', '比亚帕斯。')],
    MUS: [E(19, 1450, 0.118, 'Huwayza and the marshes of lower Iraq and Khuzestan ' + NOP[0] + '.', '胡韦扎与下伊拉克及胡齐斯坦之沼泽' + NOP[1] + '。'),
          E(24.5, 1490, 0.147, 'western Khuzestan.', '胡齐斯坦西部。')]}
GRADED = LEGA + [BAD, TTK, SAR, AVA, MAR, ISH, MUS, KUJ, NUR]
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
ev('Conquest of Kish by Hormuz', '霍尔木兹取基什', 'evt.invasion', 1229, 1229, [(HOR, 'party', '')],
   'Sayf al-Din Abu Nasr of Hormuz took the island of Kish for the Salghurid atabegs (8 May 1229) and killed its ruler, ending the Banu Qaysar.', '霍尔木兹之赛福丁·阿布·纳斯尔为萨鲁尔家阿塔伯克取基什岛（1229年5月8日），杀其主，终结凯萨尔家。', src='enwiki;' + IHOR + ';' + DE)
ev('Sarbadar rising at Sabzevar', '萨卜泽瓦尔萨尔巴达尔起事', 'evt.revolt', 1337, 1337, [(SAR, 'party', 'start'), (TTK, 'affected', '')],
   'Abd al-Razzaq, who had killed an official of Togha Temür\'s governor at Bashtin, took Sabzevar in the summer of 1337.', '于巴什廷杀脱合帖木儿总督属官之阿卜杜·拉扎克于1337年夏取萨卜泽瓦尔。', src='enwiki;' + NSAR, place_id='place.sabzevar')
d.link_event('E02591', SAR, 'party', '', note_en='The Sarbadars under Mas\'ud and Hasan Juri were beaten; Hasan Juri was killed.', note_zh='马苏德与哈桑·朱里所率萨尔巴达尔败，哈桑·朱里被杀。', source=W)
ev('Sarbadar defeat in Mazandaran', '萨尔巴达尔败于马赞德兰', 'evt.battle', 1344, 1344, [(SAR, 'affected', 'phase'), (TTK, 'party', ''), (BAV2, 'party', ''), (BAD, 'party', '')],
   'Mas\'ud\'s army was trapped between Sari and Amol by the Bavandid Hasan II; Mas\'ud was captured and executed by the ustandar Iskandar (1344).', '马苏德之军于萨里与阿莫勒间为巴万德家哈桑二世所围；马苏德被擒，为乌斯坦达尔伊斯坎达尔所杀（1344年）。', src='enwiki;' + IBAD)
ev('Murder of Togha Temür', '脱合帖木儿遇害', 'evt.assassination', 1353, 1353, [(TTK, 'affected', 'end'), (SAR, 'party', '')],
   'Yahya Karavi and his men killed Togha Temür and his courtiers in his camp near Astarabad (November or December 1353) and slaughtered his troops.', '叶海亚·卡拉维率众于阿斯塔拉巴德附近营帐杀脱合帖木儿及其廷臣（1353年11月或12月），屠其军。', src='enwiki;' + NILK)
ev('Muzaffarid conquest of Shiraz', '莫扎法尔取设拉子', 'evt.siege', 1353, 1353, [(MUZ, 'party', 'phase'), (INJ, 'affected', '')],
   'After defeating Abu Ishaq, Mubariz al-Din besieged Shiraz; a quarter chief opened his gate to Shah Shuja and the city fell (754/1353).', '败阿布·伊斯哈格后穆巴里兹丁围设拉子；一街区首领为沙·舒贾开门，城陷（伊历754年／1353年）。', src='enwiki;' + NMUZ + ';' + IMOZ, place_id='place.shiraz')
ev('Muzaffarid conquest of Isfahan', '莫扎法尔取伊斯法罕', 'evt.siege', 1356, 1356, [(INJ, 'affected', 'end'), (MUZ, 'party', '')],
   'The castellan of Tabarak submitted to the Muzaffarid army; Abu Ishaq was captured and executed at Shiraz (1357).', '塔巴拉克守将降莫扎法尔军；阿布·伊斯哈格被擒，于设拉子被处死（1357年）。', src=IMOZ, place_id='place.isfahan')
ev('Golden Horde conquest of Tabriz', '金帐汗国取大不里士', 'evt.invasion', 1357, 1357, [(CHB, 'affected', 'end'), (GH, 'party', '')],
   'Jani Beg invaded Azerbaijan, took Tabriz and executed Malek Ashraf; his son Berdi Beg soon returned to the steppe.', '札尼别侵阿塞拜疆，取大不里士，处死马利克·阿什拉夫；其子别儿迪别旋返草原。', src='enwiki;' + ICHB + ';' + IMOZ, place_id='place.tabriz')
ev('Battle near Amol (1359)', '阿莫勒附近之战（1359年）', 'evt.battle', 1359, 1359, [(AFR, 'affected', 'end'), (MAR, 'party', 'start')],
   'The followers of Mir-i Buzurg defeated Kiya Afrasiyab, who fell with three of his sons; the sayyids took Amol.', '米尔-伊·布祖尔格之众败基亚·阿弗拉西亚布，后者与三子战死；诸赛义德取阿莫勒。', src='enwiki;' + IBAD, place_id='place.amol')
ev('Battle of Laktor', '拉克托尔之战', 'evt.battle', 1381, 1381, [(BAD, 'affected', 'end'), (MAR, 'party', '')],
   'Qubad of Rustamdar was killed in battle with the Mar\'ashi Fakhr al-Din, who took Kojur and the castles of Rustamdar (783/1381).', '鲁斯塔姆达尔之库巴德与马拉什家法赫鲁丁交战被杀，后者取库朱尔与鲁斯塔姆达尔诸堡（伊历783年／1381年）。', src=IBAD + ';' + FA)
ev('Submission of the Sarbadars to Timur', '萨尔巴达尔降帖木儿', 'evt.treaty', 1381, 1381, [(SAR, 'affected', 'end'), (TIM, 'party', '')],
   'Besieged by Amir Vali, Ali Mu\'ayyad submitted to Timur at Nishapur and was confirmed as his governor of Sabzevar.', '为埃米尔瓦里所围之阿里·穆阿亚德于内沙布尔降帖木儿，受任为萨卜泽瓦尔总督。', src='enwiki;' + NSAR, place_id='place.nishapur')
ev('Timur\'s conquest of Astarabad', '帖木儿取阿斯塔拉巴德', 'evt.invasion', 1384, 1384, [(AVA, 'affected', 'end'), (TIM, 'party', '')],
   'Timur invaded Gurgan; Amir Vali fled to the Jalayirids and Astarabad was given to Luqman, son of Togha Temür, as Timur\'s vassal.', '帖木儿入戈尔甘；埃米尔瓦里奔札剌亦儿家，阿斯塔拉巴德授脱合帖木儿之子鲁格曼为帖木儿附庸。', place_id='place.gorgan')
ev('Battle of Rasht (1389)', '拉什特之战（1389年）', 'evt.battle', 1389, 1389, [(KK, 'affected', 'phase'), (ISH, 'party', '')],
   'The amirs of Biya-pas, Amira Dubbaj of Fuman among them, defeated the Kia; Ali Kiya and two of his brothers fell (August–September 1389).', '比亚帕斯诸埃米尔（福曼之阿米拉·杜巴吉在内）败基亚家；阿里·基亚与其二弟战死（1389年8—9月）。', src='enwiki;' + IKIA, place_id='place.rasht')
ev('Timur\'s conquest of Mazandaran', '帖木儿征服马赞德兰', 'evt.invasion', 1392, 1393, [(MAR, 'affected', 'end'), (TIM, 'party', '')],
   'Timur took the Mar\'ashi castles and deported the sayyids to Transoxiana; Iskandar-i Shaykhi received Amol (795/1393).', '帖木儿取马拉什诸堡，徙诸赛义德于河中；伊斯坎达尔·谢赫受阿莫勒（伊历795年／1393年）。', src='enwiki;' + IBAD + ';' + IKIA)
ev('Battle of Shiraz (1393)', '设拉子之战（1393年）', 'evt.battle', 1393, 1393, [(MUZ, 'affected', 'end'), (TIM, 'party', '')],
   'Shah Mansur, his army thinned by desertion, attacked Timur\'s army near Shiraz and was killed; the Muzaffarid princes were executed at Qumisha (23 May 1393).', '军多逃散之沙·曼苏尔于设拉子附近袭帖木儿军而战死；莫扎法尔诸王子于库米沙被处死（1393年5月23日）。', src='enwiki;' + IMOZ, place_id='place.shiraz')
ev('Submission of Kiya Husayn I', '基亚·侯赛因一世之降', 'evt.treaty', 1403, 1403, [(FIR, 'party', 'start'), (TIM, 'party', '')],
   'After Iskandar-i Shaykhi\'s revolt and death, his son Kiya Husayn I surrendered Firuzkuh to Timur and was pardoned and confirmed.', '伊斯坎达尔·谢赫叛而死后，其子基亚·侯赛因一世以菲鲁兹库赫降帖木儿，获赦免与确认。', place_id='place.firuzkuh')
ev('Kayumarth\'s recovery of Rustamdar', '凯尤马尔斯收复鲁斯塔姆达尔', 'evt.restoration', 1405, 1405, [(BAD, 'party', 'start')],
   'After Timur\'s death Kayumarth escaped from arrest, killed the Timurid commander of Nur and took Rustamdar with the help of its people.', '帖木儿卒后凯尤马尔斯脱拘，杀帖木儿家努尔守将，借民众之助取鲁斯塔姆达尔。', src=IBAD, place_id='place.nur_baladeh')
ev('Musha\'sha\' capture of Huwayza', '穆沙沙阿取胡韦扎', 'evt.siege', 1441, 1441, [(MUS, 'party', 'start')],
   'The followers of Muhammad b. Falah took Huwayza in Khuzestan, which became their seat.', '穆罕默德·本·法拉赫之众取胡齐斯坦之胡韦扎，遂为其驻地。', place_id='place.hoveyzeh')
ev('Division of Rustamdar', '鲁斯塔姆达尔之分治', 'evt.partition', 1453, 1456, [(BAD, 'affected', 'end'), (KUJ, 'party', 'start'), (NUR, 'party', 'start')],
   'After Kayumarth I\'s death his sons fought for the succession; Jahanshah ordered the crown land divided equally, Iskandar keeping Kujur and Ka\'us Nur.', '凯尤马尔斯一世卒后诸子争位；贾汉·沙令御产均分，伊斯坎达尔保库朱尔，卡乌斯保努尔。', src=IBAD)
ev('Eshaqvand conquest of Rasht', '伊斯哈格家取拉什特', 'evt.annexation', 1460, 1460, [(ISH, 'party', 'phase')],
   'Amira Ala al-Din of Fuman put Amira Muhammad Tijaspi to death and took Rasht permanently.', '福曼之阿米拉·阿拉丁处死阿米拉·穆罕默德·蒂贾斯皮，永据拉什特。', place_id='place.rasht')
ev('Shah Ismail\'s conquest of Firuzkuh', '伊斯玛仪沙取菲鲁兹库赫', 'evt.siege', 1504, 1504, [(FIR, 'affected', 'end'), (SAF, 'party', '')],
   'Shah Ismail took Gol-e Khan and Firuzkuh and besieged Kiya Husayn II at Osta; he was captured and took his own life.', '伊斯玛仪沙取古勒汗与菲鲁兹库赫，围基亚·侯赛因二世于奥斯塔；后者被擒而自尽。', place_id='place.firuzkuh')
ev('Portuguese attack on Hormuz (1507)', '葡萄牙攻霍尔木兹（1507年）', 'evt.siege', 1507, 1507, [(HOR, 'affected', ''), (POR, 'party', '')],
   'Afonso de Albuquerque defeated the Hormuzi fleet and made the city a Portuguese tributary paying 15,000 ashrafis a year (September 1507).', '阿方索·德·阿尔布开克败霍尔木兹舰队，使其城为岁纳一万五千阿什拉菲之葡萄牙纳贡国（1507年9月）。', src='enwiki;' + IHOR, place_id='place.hormuz')
ev('Safavid conquest of Huwayza', '萨法维取胡韦扎', 'evt.invasion', 1508, 1508, [(MUS, 'affected', 'end'), (SAF, 'party', '')],
   'Shah Ismail\'s Qizilbash army killed the leading members of the Musha\'sha\' family in battle at Huwayza; the survivors served the Safavids as walis.', '伊斯玛仪沙之红头军于胡韦扎战杀穆沙沙阿家族要员；余众为萨法维之瓦利。', place_id='place.hoveyzeh')
ev('Portuguese establishment at Hormuz', '葡萄牙据霍尔木兹', 'evt.annexation', 1515, 1515, [(HOR, 'affected', 'end'), (POR, 'party', '')],
   'Albuquerque returned (March 1515), built the fortress and placed the king and his vizier under the Portuguese captain; the kings stayed vassals of the Estado da India to 1622.', '阿尔布开克复至（1515年3月），筑要塞，置国王与维齐尔于葡萄牙司令官之下；诸王为葡属印度之附庸至1622年。', src='enwiki;' + IHOR, place_id='place.hormuz')
ev('Murder of Mir Husayn Khan', '米尔·侯赛因汗遇害', 'evt.assassination', 1584, 1584, [(MAR, 'affected', 'end')],
   'The last Mar\'ashi ruler of Mazandaran, appointed by Shah Muhammad, was murdered by allies of Bahman of Larijan; Malek Muhammad of Kujur then overran Mazandaran.', '沙·穆罕默德所任之末代马拉什之马赞德兰统治者为拉里詹之巴赫曼之党所杀；库朱尔之马利克·穆罕默德遂蹂躏马赞德兰。', src=IBAD)
ev('Safavid conquest of Gilan', '萨法维征服吉兰', 'evt.annexation', 1592, 1592, [(KK, 'affected', 'end'), (ISH, 'affected', 'end'), (SAF, 'party', '')],
   'Shah Abbas I sent Farhad Khan Qaramanlu into Gilan; Khan Ahmad Khan fled to the Ottomans and Gilan became crown land.', '阿拔斯一世遣法尔哈德汗·卡拉曼卢入吉兰；汗·艾哈迈德汗奔奥斯曼，吉兰改为王室领地。', src='enwiki;' + IKIA)
ev('Surrender of Nur', '努尔之降', 'evt.annexation', 1594, 1594, [(NUR, 'affected', 'end'), (SAF, 'party', '')],
   'Malek Jahangir b. Aziz came to Shah Abbas I and surrendered his possessions; he was given an estate near Saveh.', '马利克·贾汉吉尔·本·阿齐兹赴阿拔斯一世之廷献其领地，受萨韦附近之庄园。', src=IBAD)
ev('Siege of Kojur', '库朱尔之围', 'evt.siege', 1595, 1596, [(KUJ, 'affected', 'end'), (SAF, 'party', '')],
   'Malek Jahangir held out at Kojur, escaped and was captured; Shah Abbas had him killed (23 January 1596; another account dates the siege 1598).', '马利克·贾汉吉尔据守库朱尔，出逃被擒；阿拔斯沙杀之（1596年1月23日；另说围城在1598年）。', src=IBAD, place_id='place.kojur', certainty='disputed')

# ------------------------------------------------------------------ 7. records (C126 earlier ustandars; C193 Jani Qurbani; X0721 Kish re-tested)
d.add_exclusion(name_en='Ustandars of Ruyan before the Baduspanids', name_zh='巴杜斯潘王朝之前之鲁扬乌斯坦达尔', start=900, end=1000, start_precision='century', end_precision='century',
                region_id=WA, outcome='defer',
                reason_en='Tested (S184 C126; S206 D4 a): ustandars ruling Ruyan are known from 10th-century coins (al-Ostandariya), but they do not appear in the pedigree of '
                          'the 12th-century rulers and no dated succession was read; the line back to Baduspan (665) is "entirely fictitious" in its earlier part and '
                          'partly made of Qarinid ispahbads of Lafur (Madelung, Iranica "Baduspanids"; Bosworth: "unconnected"); decided by the Stage 3 close with '
                          'Iranica "Ruyan" and Stern, "The coinage of Amul" (1967)',
                reason_zh='经检验（S184 C126；S206 D4 a）：10世纪钱币见有治鲁扬之乌斯坦达尔（乌斯坦达尔国），然不在12世纪统治者之世系中，亦未读到有纪年之继承序列；上溯至巴杜斯潘（665年）之世系前段“全属虚构”，'
                          '部分为拉富尔之卡林家伊斯帕赫巴德（马德隆，《伊朗百科全书》“巴杜斯潘王朝”；博斯沃思：“无关”）；以《伊朗百科全书》“鲁扬”与斯特恩《阿莫勒之钱币》（1967年）于第三阶段收尾前定之',
                source=IBAD + ';' + NBAD)
d.add_exclusion(name_en='Jani Qurbani of Tus (Arghun Shah\'s line)', name_zh='图斯之札尼·库尔班尼部（阿尔浑沙一系）', start=1337, end=1381, start_precision='circa', end_precision='circa',
                region_id=WA, outcome='defer',
                reason_en='Tested (S184 C193; S206 D7 a): the Ja\'un-i Qurban under Arghun Shah (d. 1345/46), Togha Temür\'s strongest supporter, held Nishapur and Tus; '
                          'Muhammad Beg allied with the Sarbadars; the tribe submitted to Timur (c. 1381) and revolted under Hajji Beg at Tus (1389) (enwiki "Togha '
                          'Temür", "Sarbadars"): their own wars are recorded, but no dated ruler list after Arghun Shah and an unclear tie to Togha Temür; decided by the '
                          'Stage 3 close with Iranica "Jāʾūn-e Qorbān"',
                reason_zh='经检验（S184 C193；S206 D7 a）：阿尔浑沙（卒于1345/46年）所领之札温·库尔班部，脱合帖木儿最有力之支持者，据内沙布尔与图斯；穆罕默德·贝格联萨尔巴达尔；此部降帖木儿（约1381年），'
                          '1389年于图斯随哈吉·贝格叛（英文维基“脱合帖木儿”“萨尔巴达尔”）：其自行征战有载，然阿尔浑沙之后无纪年之统治者表，与脱合帖木儿之关系亦不明；以《伊朗百科全书》“札温·库尔班”于第三阶段收尾前定之',
                source=W)
d.set_exclusion('X0721', source=IHOR + ';' + DE + ';iranica_kish',
                reason_en=d.exclusion('X0721')['reason_en'] + '. Re-tested with Hormuz (S206): Iranica "Kish" (Potts) and "Hormuz ii" (Floor) and dewiki "Ormus (Reich)" '
                          'name the malik Jamshid, Neyn (Na\'im) and Malik Sultan (killed 1229) but still give no dated succession; stays `defer`',
                reason_zh=d.exclusion('X0721')['reason_zh'] + '。随霍尔木兹重验（S206）：《伊朗百科全书》“基什”（波茨）与“霍尔木兹之二”（弗洛尔）及德文维基“奥尔穆斯（王国）”记马利克贾姆希德、奈恩（纳伊姆）与马利克苏丹（1229年被杀），'
                          '然仍无纪年之继承序列；仍为defer', reason='re-tested with Hormuz (S206)')

# ------------------------------------------------------------------ 8. administrations (W10): none — the Caspian and Gulf principalities became Safavid provinces or crown land,
#     and Portuguese Hormuz after 1515 is the kingdom under a Portuguese captain (nominal years), not a separate territory.

# ------------------------------------------------------------------ 9. relations
d.delete_relation(FIR, AFR, 'restoration_of', reason='re-added with a note on the 44-year interval (D8 a)', source=W)
REL = [(ILK, MUZ, 'succeeded_by', '', '', 'Mubariz al-Din, Ilkhanid governor of Yazd, ruled on his own after Abu Sa\'id\'s death.', '伊儿汗之亚兹德总督穆巴里兹丁于不赛因卒后自主。', 'probable'),
       (ILK, INJ, 'succeeded_by', '', '', 'The Inju governors of Fars held Shiraz after the Ilkhanate.', '因朱家法尔斯总督于伊儿汗国之后据设拉子。', 'probable'),
       (ILK, CHB, 'succeeded_by', '', '', 'The Chobanids took Tabriz and ruled through puppet khans.', '丘拜尼家取大不里士，以傀儡诸汗统治。', 'probable'),
       (ILK, TTK, 'succeeded_by', '', '', 'Togha Temür was proclaimed khan in Khurasan after Abu Sa\'id\'s death.', '不赛因卒后脱合帖木儿于呼罗珊称汗。', 'probable'),
       (MUZ, TIM, 'vassal_of', 1387, 1393, 'Timur left the princes their provinces as his grantees.', '帖木儿令诸王子以受封者保有其省。', 'probable'),
       (INJ, MUZ, 'merged_into', 1356, '', 'The Muzaffarids took Shiraz and Isfahan.', '莫扎法尔家取设拉子与伊斯法罕。', 'certain'),
       (CHB, GH, 'merged_into', 1357, '', 'Jani Beg took Tabriz.', '札尼别取大不里士。', 'probable'),
       (AFR, MAR, 'succeeded_by', 1359, '', 'Mir-i Buzurg took Amol.', '米尔-伊·布祖尔格取阿莫勒。', 'certain'),
       (FIR, AFR, 'restoration_of', '', '', 'Kiya Afrasiyab\'s house, restored at Firuzkuh 44 years after its fall (a new polity).', '基亚·阿弗拉西亚布之家，亡后四十四年于菲鲁兹库赫复兴（另为一政权）。', 'probable'),
       (FIR, TIM, 'vassal_of', 1403, 1447, 'Confirmed by Timur; under Shah Rukh.', '帖木儿确认；在沙哈鲁之下。', 'probable'),
       (FIR, SAF, 'merged_into', 1504, '', 'Shah Ismail took Firuzkuh.', '伊斯玛仪沙取菲鲁兹库赫。', 'certain'),
       (KK, TIM, 'vassal_of', 1404, 1405, 'Tribute to Timur.', '向帖木儿纳贡。', 'probable'),
       (KK, AQ, 'vassal_of', 1469, 1490, 'Tribute in silk to Uzun Hasan and Ya\'qub.', '向乌宗·哈桑与叶尔孤白纳丝贡。', 'probable'),
       (KK, SAF, 'vassal_of', 1501, 1592, 'A semi-independent Safavid vassal.', '萨法维之半独立附庸。', 'probable'),
       (KK, SAF, 'merged_into', 1592, '', 'Farhad Khan\'s expedition.', '法尔哈德汗之征。', 'certain'),
       (HOR, ILK, 'vassal_of', 1260, 1335, 'Tributary through the rulers of Fars and Kerman.', '经法尔斯与克尔曼统治者向伊儿汗纳贡。', 'disputed'),
       (HOR, POR, 'vassal_of', 1507, 1515, 'Tributary to Portugal (15,000 ashrafis a year).', '为葡萄牙纳贡国（岁一万五千阿什拉菲）。', 'certain'),
       (BAD, BAV, 'vassal_of', 1140, 1186, 'Ustandars of Ruyan as vassals of the Bavandid kings.', '鲁扬之乌斯坦达尔为巴万德诸王之附庸。', 'probable'),
       (BAD, TIM, 'vassal_of', 1405, 1447, 'Kayumarth confirmed and protected by Shah Rukh.', '凯尤马尔斯受沙哈鲁确认与庇护。', 'probable'),
       (KUJ, BAD, 'split_from', 1453, '', 'Iskandar\'s share of the divided crown land.', '伊斯坎达尔所得之均分御产。', 'certain'),
       (NUR, BAD, 'split_from', 1453, '', 'Ka\'us\'s share of the divided crown land.', '卡乌斯所得之均分御产。', 'certain'),
       (KUJ, SAF, 'merged_into', 1596, '', 'Shah Abbas I took Kojur.', '阿拔斯一世取库朱尔。', 'probable'),
       (NUR, SAF, 'merged_into', 1594, '', 'Jahangir surrendered Nur to Shah Abbas I.', '贾汉吉尔以努尔降阿拔斯一世。', 'probable'),
       (SAR, TTK, 'vassal_of', 1338, 1340, 'Mas\'ud acknowledged Togha Temür and paid taxes (nominal).', '马苏德奉脱合帖木儿并纳税（属名义）。', 'disputed'),
       (SAR, TIM, 'merged_into', 1381, '', 'Ali Mu\'ayyad submitted to Timur and governed Sabzevar for him.', '阿里·穆阿亚德降帖木儿，为其治萨卜泽瓦尔。', 'certain'),
       (TTK, SAR, 'succeeded_by', 1353, '', 'The Sarbadars took most of Togha Temür\'s lands.', '萨尔巴达尔取脱合帖木儿之大部分领地。', 'probable'),
       (AVA, TIM, 'merged_into', 1384, '', 'Timur took Astarabad.', '帖木儿取阿斯塔拉巴德。', 'certain'),
       (MAR, TIM, 'vassal_of', 1404, 1447, 'Restored by Timur and Shah Rukh.', '帖木儿与沙哈鲁复之。', 'probable'),
       (MAR, SAF, 'vassal_of', 1503, 1584, 'The later sayyids as Safavid vassals.', '后来诸赛义德为萨法维附庸。', 'probable'),
       (ISH, SAF, 'vassal_of', 1501, 1592, 'Rulers of Biya-pas under the Safavids, often in revolt.', '萨法维治下之比亚帕斯统治者，屡叛。', 'probable'),
       (ISH, SAF, 'merged_into', 1592, '', 'Farhad Khan\'s expedition.', '法尔哈德汗之征。', 'certain'),
       (MUS, SAF, 'merged_into', 1508, '', 'Shah Ismail\'s conquest; walis afterwards.', '伊斯玛仪沙征服；其后为瓦利。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags (§7c strict): none
CW = [(MUZ, 'Muzaffarids', 'same', 'Q877670', 'Snapshots 1344–1394 (271–370 thousand km²) (date_check: the data has 1335–1393)', '快照1344—1394年（二十七万一千至三十七万平方公里）（date_check：本数据为1335—1393年）'),
      (INJ, 'Injuids', 'same', 'Q1067513', 'Snapshots 1344–1362 (86 thousand km²; Shiraz outside the polygon) (date_check: the data ends in 1356)', '快照1344—1362年（八万六千平方公里；设拉子在多边形外）（date_check：本数据终于1356年）'),
      (CHB, 'Chobanids', 'same', 'Q1089675', 'Snapshots 1344–1362 (208 thousand km²) (date_check: the data ends in 1357)', '快照1344—1362年（二十万八千平方公里）（date_check：本数据终于1357年）'),
      (SAR, 'Sarbadars', 'same', 'Q1931074', 'Snapshots 1344–1394 (398–419 thousand km²; the polygon takes in Gurgan and Mazandaran, probably too large) (date_check: the data has 1337–1381)',
       '快照1344—1394年（三十九万八千至四十一万九千平方公里；多边形含戈尔甘与马赞德兰，或偏大）（date_check：本数据为1337—1381年）'),
      (JAL, 'Hashemite Arab Federation', 'same', '', 'Cliopatria\'s "Hashemite Arab Federation" (1415–1439, 224 thousand km², linked to the Wikipedia article "Arab Iraq") '
       'covers central and lower Iraq and western Khuzestan and lies 79% inside the Jalayirid polygon of 1395–1401: the late Jalayirid princes of lower Iraq under Shah '
       'Rukh, not the Arab Federation of 1958 (S184 C199 corrected) (date_check: the data ends the Jalayirids in 1431)',
       'Cliopatria之“Hashemite Arab Federation”（1415—1439年，二十二万四千平方公里，链接维基百科“阿拉伯伊拉克”条）覆盖伊拉克中部与下部及胡齐斯坦西部，79%在1395—1401年札剌亦儿多边形之内：'
       '即沙哈鲁宗主下下伊拉克之札剌亦儿末代诸王子，非1958年之阿拉伯联邦（更正S184 C199）（date_check：本数据札剌亦儿终于1431年）')]
for pid, nm, rel_, q, en, zh in CW:
    d.set_crosswalk(pid, nm, relation=rel_, wikidata=q, source=CLIO, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region the Ilkhanate and the atabeg states (S202), the Jalayirids and Qoyunlu (S205), the Timurids (S180).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in local wars and raids.', '于地方战事与袭掠中自保。')
CU = g('C', 'Ordinary output: mosques, madrasas and tombs.', '一般成就：清真寺、经学院与陵墓。')
GC = g('C', 'Rule through the ruler\'s house and its amirs.', '经君主家族与诸埃米尔统治。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
SILK = g('C', 'Rice, silk and the Caspian trade.', '稻米、丝绸与里海贸易。')
VAS = g('D', 'Survives under stronger neighbours.', '依附强邻存续。')
WEAK = g('D', 'Contested successions and short reigns.', '继承争夺，在位短暂。')
SMALL = g('D', 'A small district and a few castles.', '小区域与少数城堡。')
SAYC = g('C', 'Sayyid authority over a religious community.', '赛义德对宗教社群之权威。')
RT = {}
RT[MUZ] = [CC(AGR, g('C', 'Took Kerman and fought the Injuids for Fars.', '取克尔曼，与因朱家争法尔斯。'), CU, TC, GC, SC),
           CC(g('C', 'Fars, Kerman and Isfahan under one rule.', '法尔斯、克尔曼与伊斯法罕同归一统。'), g('B', 'Conquered Fars, Isfahan and briefly Tabriz.', '征服法尔斯、伊斯法罕，一度取大不里士。'),
              g('C', 'The Friday mosque of Kerman (1349).', '克尔曼聚礼清真寺（1349年）。'), TC, GC, SC),
           CC(g('C', 'Shiraz and Yazd prosperous; Yazd\'s building boom.', '设拉子与亚兹德繁荣；亚兹德大兴土木。'), LOCW,
              g('B', 'Hafiz and the Shiraz court; Iji and Shiraz painting.', '哈菲兹与设拉子宫廷；伊吉与设拉子画坊。'), TC, WEAK, SC),
           CC(AGR, VAS, g('C', 'Late Shiraz painting and Yazd mosques.', '晚期设拉子画坊与亚兹德清真寺。'), TC, WEAK, SC)]
RT[INJ] = [CC(AGR, LOCW, CU, TC, WEAK, SC),
           CC(AGR, LOCW, g('B', 'The Injuid school of Shiraz painting; illustrated Shahnamas.', '设拉子因朱画派；插图本《列王纪》。'), TC, GC, SC)]
RT[CHB] = [CC(AGR, g('C', 'Beat the Jalayirids and took Tabriz.', '败札剌亦儿家，取大不里士。'), CU, TC, GC, SC),
           CC(AGR, g('C', 'Failed before Baghdad and Shiraz; fell to the Golden Horde.', '攻巴格达与设拉子不克；亡于金帐汗国。'), CU, TC, g('D', 'Malek Ashraf\'s cruel and arbitrary rule.', '马利克·阿什拉夫之残暴专断。'), SC)]
RT[AFR] = [CC(SILK, LOCW, CU, TC, g('D', 'Rule held a usurpation by the nobles.', '为贵族视为篡位之统治。'), SC)]
RT[FIR] = [CC(SMALL, VAS, CU, TC, GC, SC), CC(AGR, g('C', 'Took Ray and Semnan; resisted Shah Ismail.', '取赖伊与塞姆南；抗伊斯玛仪沙。'), CU, TC, GC, SC)]
RT[KK] = [CC(SILK, g('C', 'Took Qazvin and Deylaman; fell at Rasht.', '取加兹温与德莱曼；败于拉什特。'), CU, TC, SAYC, SC),
          CC(SILK, LOCW, g('C', 'The Chahar Padshahan mausoleum at Lahijan.', '拉希詹四帝陵。'), TC, SAYC, SC),
          CC(g('C', 'Gilan silk paid as tribute to the Turkmens.', '吉兰丝绸纳贡于突厥曼诸朝。'), LOCW, g('C', 'The "Big Head" Shahnama of 1493–94.', '1493—94年之“大头”《列王纪》。'), TC, SAYC, SC),
          CC(SILK, VAS, CU, TC, GC, SC)]
EMP = g('B', 'The great emporium of the Gulf and the India trade.', '海湾与印度贸易之大商埠。')
RT[HOR] = [CC(g('C', 'Old Hormuz, the port of Kerman and Sistan.', '旧霍尔木兹，克尔曼与锡斯坦之港。'), LOCW, CU, TC, GC, SC),
           CC(g('C', 'Qalhat and the Omani coast; Polo\'s Hormuz.', '卡尔哈特与阿曼海岸；马可·波罗所见之霍尔木兹。'), LOCW, CU, TC, WEAK, SC),
           CC(EMP, g('C', 'Took Kish and Bahrain with its fleet.', '以舰队取基什与巴林。'), CU, g('C', 'Cisterns and the island city of Jarun.', '水窖与哲朗岛城。'), GC, SC),
           CC(EMP, VAS, CU, TC, GC, SC),
           CC(EMP, g('D', 'Defeated by Albuquerque\'s fleet (1507).', '为阿尔布开克舰队所败（1507年）。'), g('C', 'Turan Shah II\'s schools and his Shahnama.', '图兰·沙二世之学校与其《王书》。'), TC, WEAK, SC)]
RT[BAD] = [CC(SMALL, LOCW, CU, TC, GC, SC), CC(SMALL, LOCW, CU, TC, GC, SC),
           CC(AGR, g('C', 'Spread from Qazvin to Semnan; beat the Sarbadars (1344).', '扩至加兹温至塞姆南；败萨尔巴达尔（1344年）。'), g('C', 'Kojur founded and settled (1346).', '建库朱尔并移民（1346年）。'), TC, GC, SC),
           CC(SMALL, VAS, CU, TC, WEAK, SC), CC(SMALL, LOCW, CU, TC, GC, SC)]
RT[KUJ] = [CC(SMALL, VAS, CU, TC, WEAK, SC), CC(SMALL, VAS, CU, TC, GC, SC)]
RT[NUR] = [CC(SMALL, VAS, CU, TC, WEAK, SC), CC(SMALL, VAS, CU, TC, WEAK, SC)]
RT[TTK] = [CC(AGR, g('C', 'A Chinggisid claimant beaten in the west and by the Sarbadars.', '成吉思汗系之争位者，西征失利，又败于萨尔巴达尔。'), CU, TC,
              g('C', 'A khan over tribes and tributary princes.', '统辖诸部与纳贡诸侯之汗。'), SC)]
RT[SAR] = [CC(AGR, g('C', 'Beat Togha Temür; lost at Zava (1342).', '败脱合帖木儿；败于扎瓦（1342年）。'), CU, TC,
              g('C', 'Leaders chosen by force or the dervish party; coins and taxes kept.', '首领凭武力或苦修者党推举；铸币与赋税照常。'), SC),
           CC(AGR, LOCW, CU, TC, g('D', 'Eight leaders in eighteen years, most murdered.', '十八年间八易首领，多遇害。'), SC),
           CC(AGR, LOCW, g('C', 'Twelver Shi\'ism adopted as the state faith.', '立十二伊玛目派为国教。'), TC, GC, SC)]
RT[AVA] = [CC(AGR, LOCW, CU, TC, GC, SC)]
RT[MAR] = [CC(SILK, g('C', 'Took Sari, Rustamdar and Astarabad.', '取萨里、鲁斯塔姆达尔与阿斯塔拉巴德。'), g('C', 'The Mir-i Buzurg shrine at Amol.', '阿莫勒之米尔-伊·布祖尔格圣祠。'), TC, SAYC, SC),
           CC(SILK, VAS, CU, TC, WEAK, SC), CC(SILK, VAS, g('C', 'Zahir al-Din Mar\'ashi\'s histories of Tabaristan and Gilan.', '扎希尔丁·马拉什之塔巴里斯坦与吉兰史。'), TC, WEAK, SC),
           CC(SILK, VAS, CU, TC, WEAK, SC)]
RT[ISH] = [CC(SILK, LOCW, CU, TC, GC, SC), CC(SILK, LOCW, CU, TC, GC, SC),
           CC(SILK, g('C', 'Sacked Lahijan (1507); defied Shah Ismail.', '劫拉希詹（1507年）；抗伊斯玛仪沙。'), CU, TC, GC, SC),
           CC(SMALL, VAS, CU, TC, GC, SC), CC(SILK, VAS, CU, TC, WEAK, SC)]
RT[MUS] = [CC(AGR, g('C', 'Raided Wasit, Basra and Najaf.', '袭瓦西特、巴士拉与纳杰夫。'), g('C', 'Ibn Falah\'s Kalam al-Mahdi.', '伊本·法拉赫《马赫迪之言》。'), TC, SAYC, SC),
           CC(AGR, LOCW, CU, TC, SAYC, SC)]
RSRC = {MUZ: 'enwiki;' + NMUZ + ';' + IMOZ, INJ: 'enwiki;' + NINJ, CHB: 'enwiki;' + ICHB, AFR: 'enwiki;' + IBAD, FIR: 'enwiki', KK: 'enwiki;' + IKIA,
        HOR: 'enwiki;' + IHOR, BAD: BSRC, KUJ: 'enwiki;' + IBAD, NUR: 'enwiki;' + IBAD, TTK: 'enwiki;' + NILK, SAR: 'enwiki;' + NSAR, AVA: 'enwiki',
        MAR: MSRC, ISH: ESRC, MUS: MUSRC}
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
