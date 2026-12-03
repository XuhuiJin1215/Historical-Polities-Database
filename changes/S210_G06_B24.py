"""S210 — S3-G06-B24: the Ottoman Empire (c. 1299–1922); the Kurdish emirates (R5) and the Ottoman provincial houses (R6); Khaza'il and Bani Khalid.
The Ottoman Empire (P00621) re-phased with dated attributes around the rubric anchor phase P00621-02 (1451–1683, kept with its anchor grades);
the Kingdom of Khaza'il (P00818) cut to its documented kingdom (1604–1641); the Bani Khalid Emirate (P00846) checked and re-phased; added: the
Emirate of Bahdinan (C196, R5), the Baban Emirate and the Soran Emirate (C213, R5 F3), Mamluk Iraq (C228, R6) and Zahir al-Umar's Galilee (C221, R6);
Hakkari and Bohtan (C196), the other Kurdish emirates (C190), the Ma'n and Shihab emirs (C208), the Muntafiq (C209), the Afrasiyab pashas of
Basra (C211), the Jalilis, the Azms and Jazzar (C218), Khaza'il after 1641 and the Bani Khalid restoration of 1818–1830 tested and recorded.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S210-G06-B24.md. Template: changes/S209_G06_B23.py.
West Asia Rules R1–R8 (standards v1.51): R5 (a) the Sharafnama's first two parts plus F3; R6 (a) a province passes I5 while its governorship
passed within a house or household by its own process for about 25 years, the Porte confirming the household's choice, with its own army,
revenue and wars. A foreign choice of an outsider fails V1; foreign backing of a prince of the house is investiture; a restoration within 25
years is the same polity; a rubric anchor phase keeps its ID and anchor grades when re-phased (S195).
Batch size: 7 legacy phases and 55 legacy ruler rows; 30 phases and about 140 ruler rows after the script (within W1).

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Ottoman heads of government (P00621): 'a' the grand viziers only in the constitutional years (1876–1878, 1908–1922; A.3), 23 rows |
     'b' none (the sultan alone).
  D2 Hakkari and Bohtan (C196, R5): 'a' recorded `defer` — both are in the Sharafnama's second part (confirmed), but no dated list covers the
     16th–18th centuries (Hakkari: "thirteen emirs within a century"; Bohtan: rulers dated 1335–1469 and 1821–1847 only) | 'b' added with
     the dated rows only (Hakkari c. 1384–1849, Bohtan c. 1336–1847), certainty disputed.
  D3 Bahdinan (C196, R5): 'a' added c. 1445–1833 from the arwiki list of its emirs (hukam.net, AH dates; checked against enwiki for 1726–1833),
     the Soran conquest (1833) the end, nominal end 1842 | 'b' recorded `defer` as Hakkari and Bohtan.
  D4 Mamluk Iraq (C228, R6): 'a' 1749–1776 and 1780–1831 — the Porte's outside appointees of 1776–1780 fail V1 | 'b' one span 1749–1831.
  D5 Kingdom of Khaza'il (P00818): 'a' cut to 1604–1641 (Nasir bin Muhanna, "king" in 1604 after Longrigg, and Muhanna ibn Ali, khan of the
     Middle Euphrates under Abbas I, to the Ottoman reconquest); the later risings and sheikhs recorded `defer` | 'b' removed (ID retired,
     everything recorded) | 'c' kept 1604–1921.
  D6 Baban (C213, R5 F3): 'a' c. 1649–1850 from the enwiki list (no ruler known 1703–1721) | 'b' from 1721 (the list continuous), 1649 the
     traditional (nominal) start.
  D7 The Afrasiyab pashas of Basra (C211, R6): 'a' recorded `defer` (probably passes R6 a: three generations 1596–1668 with their own army and
     wars; no dated list read) | 'b' added 1596–1668.
  D8 Bani Khalid (P00846): 'a' c. 1669–1796, the Ottoman-Egyptian restoration of the Al Uray'ir (1818–1830) recorded `defer` | 'b' a second
     span 1818–1830 (a restoration within 25 years).

Run from the repo root:  python changes/S210_G06_B24.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S210')
OTT, KHZ, BKH = ('P00621', 'P00818', 'P00846')
LEGA = [OTT, KHZ, BKH]
DATE = '2026-11-18'
W = 'enwiki'
AR = 'arwiki'
RU = 'ruwiki'
WA = 'reg.west_asia'
SAF, ILK, TIM, AQQ, DIR, GNA, BYZ, RUS = ('P00761', 'P00598', 'P00666', 'P00674', 'P00881', 'P01415', 'P00176', 'P00600')
TAG = ('S3-G06-B24 (S210): ', 'S3-G06-B24（S210）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

BOT, ZAK, ZBH, BRI, HDK, EBZ, WSI, LNG, FOT = ('britannica_ottoman_empire', 'zcks_aykac_kurdish_status', 'zcks_behdinan_1842', 'britannica_iraq_mamluks',
                                             'hdk_baban', 'ebsco_zahir_galilee', 'worldstatesmen_iraq', 'longrigg_1925', 'fotw_turkey')
for args in [
        (BOT, 'Encyclopaedia Britannica, "Ottoman Empire" (article and summary; read through search extracts)', 'https://www.britannica.com/place/Ottoman-Empire', DATE,
         'Search extracts: Osman I, a Turkmen chief, founded the dynasty and the empire about 1300; the Ottoman period ended in 1922, when the sultanate was abolished.'),
        (ZAK, 'Y. Aykaç and G. A. Aykaç, "Kürt Mirliklerinde Statü, İdari Yapı ve Kurumlar" (Zakho Center for Kurdish Studies, conference volume, pp. 285–310; read with the web-fetch tool)',
         'https://zcks.uoz.edu.krd/wp-content/uploads/67co7.pdf', DATE,
         'Read: the Sharafnama\'s second class, houses that struck coin and had the khutba read in their names without claiming sultanate, comprises Erdelan, Şenbo (Hakkari), Behdinan, '
         'Azizan (Bohtan) and Melikan (Hasankeyf) (Bitlisi 2016, p. 131).'),
        (ZBH, 'Zakho Center for Kurdish Studies, conference paper on the Behdinan emirate (Turkish; read through a search extract)', 'https://zcks.uoz.edu.krd/wp-content/uploads/73co7.pdf', DATE,
         'Search extract: Behdinan\'s seat was Imadiye (Amadiya), between Cizre, Hakkari, Şemdinan and Soran; the Ottoman state ended the Imadiye emirate\'s status in 1842 and made it an ordinary sanjak.'),
        (BRI, 'Encyclopaedia Britannica, "Iraq": the Ottoman and Mamluk periods (read through search extracts)', 'https://www.britannica.com/place/Iraq/The-16th-century-conquest-of-Iraq-and-the-regime-imposed-by-Suleyman-I', DATE,
         'Search extracts: Hasan Paşa (1704–24), sent from Istanbul, and his son Ahmed (1724–47) established a Georgian mamluk household; by 1750 Süleyman Abū Layla had reentered Baghdad '
         'and been recognized as the first Mamluk pasha of Iraq; the Mamluk pashas were never so independent of the sultan as sometimes made to appear.'),
        (HDK, 'M. M. Gunter, Historical Dictionary of the Kurds, entry "Baban" (read through a search extract of a dictionary copy)', 'https://slovaronline.com/browse/2d10a640-7052-3e2b-b140-1fd8ea103e0d/baban', DATE,
         'Search extract: the emirate played an important role in what is now northern Iraq from roughly 1550 until its final demise in 1850; Ardalan was its longtime rival; Abdullah Pasha, '
         'the last Baban mir, was deposed in 1850.'),
        (EBZ, 'EBSCO Research Starters, "Zāhir al-ʿUmar\'s Stronghold in Galilee" (read through a search extract)', 'https://www.ebsco.com/research-starters/history/zahir-al-umars-stronghold-galilee', DATE,
         'Search extract: Zāhir al-ʿUmar (d. 1775), a Galilean tax farmer and military leader, seized and fortified Acre; with the Ottomans facing Russia, they could not defeat him and reconquer Acre.'),
        (WSI, 'B. Cahoon, WorldStatesmen.org, "Iraq" (read through a search extract)', 'https://www.worldstatesmen.org/Iraq.htm', DATE,
         'Search extract: 1750 – June 1831 a semi-independent Mameluke dynasty governed the pashaliks.'),
        (LNG, 'S. H. Longrigg, Four Centuries of Modern Iraq (Oxford, 1925) (read through the quotation in enwiki "Kingdom of Khaza\'il" and the table of contents)',
         'https://www.electricscotland.com/HISTORY/Four-Centuries-Of-Modern-Iraq.pdf', DATE,
         'Quoted: Mir Nasir, or Nasir bin Muhanna, was in 1604 the "king" of the more southerly of the two desert principalities, from Najaf to Fallujah, Karbala the centre of his dirah.'),
        (FOT, 'Flags of the World, "Turkey" (fotw/flags/tr.html; read through search extracts)', 'https://fotw.info/flags/tr.html', DATE,
         'Search extracts: the flag in use since 1844, officially adopted 29 May 1936; the five-pointed star dates from about 1844; the Law of 1936 adopted the 1844 Ottoman flag without alteration.')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the enwiki API)
for pid_, en, zh, cc, lat, lon, q, nen, nzh in [
        ('place.sogut', 'Söğüt', '瑟于特', 'TUR', '40.01861111', '30.18138889', 'Q768506', 'Seat of Ertuğrul and Osman I in Bithynia (tradition)', '传统所称埃尔图鲁尔与奥斯曼一世于比提尼亚之驻地'),
        ('place.bursa', 'Bursa', '布尔萨', 'TUR', '40.19722222', '29.06222222', 'Q40738', 'Prusa, taken by Orhan (1326); the first Ottoman capital', '普鲁萨，奥尔汗取之（1326年）；奥斯曼首个都城'),
        ('place.edirne', 'Edirne', '埃迪尔内', 'TUR', '41.67694444', '26.55555556', 'Q43387', 'Adrianople, Ottoman capital from the 1360s to 1453', '亚得里亚堡，1360年代至1453年为奥斯曼都城'),
        ('place.amadiya', 'Amadiya', '阿马迪耶', 'IRQ', '37.0925', '43.48722222', 'Q460736', 'Amedi, seat of the emirs of Bahdinan', '阿梅迪，巴赫迪南诸埃米尔之驻地'),
        ('place.sulaymaniyah', 'Sulaymaniyah', '苏莱曼尼亚', 'IRQ', '35.55722222', '45.43555556', 'Q191204', 'Founded by Ibrahim Pasha Baban (1784) as the Baban capital', '巴班之易卜拉欣帕夏所建（1784年），为巴班都城'),
        ('place.rawanduz', 'Rawanduz', '拉万杜兹', 'IRQ', '36.61194444', '44.52472222', 'Q579438', 'Seat of Mir Muhammad of Soran', '索兰之米尔·穆罕默德之驻地'),
        ('place.tiberias', 'Tiberias', '提比里亚', 'ISR', '32.79444444', '35.53333333', 'Q151920', 'Zahir al-Umar\'s first seat (1730)', '查希尔·欧麦尔最初之驻地（1730年）'),
        ('place.karbala', 'Karbala', '卡尔巴拉', 'IRQ', '32.61666667', '44.03333333', 'Q199909', 'Shrine city; centre of Nasir bin Muhanna\'s domain (1604)', '圣城；纳西尔·本·穆汉纳领地之中心（1604年）'),
        ('place.samawah', 'Samawah', '萨马沃', 'IRQ', '31.31666667', '45.28333333', 'Q750679', 'Headquarters of Muhanna ibn Ali, khan of the Middle Euphrates', '幼发拉底河中游之汗穆汉纳·本·阿里之驻地'),
        ('place.mubarraz', 'Al-Mubarraz', '穆巴拉兹', 'SAU', '25.38333333', '49.6', 'Q794958', 'Capital of Barrak ibn Ghurayr and the Bani Khalid emirs in al-Hasa', '巴拉克·本·古莱伊尔与巴尼哈立德诸埃米尔于哈萨之都城')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=q, source=W,
               note_en=nen, note_zh=nzh)
d.add_term('places', id='place.qala_chwalan', en='Qala Chwalan', zh='卡拉丘兰', modern_en='Qala Chwalan', modern_zh='卡拉丘兰', country='IRQ', source=W,
           note_en='Seat of the Baban princes before Sulaymaniyah (1784); no coordinates in the enwiki API', note_zh='苏莱曼尼亚（1784年）之前巴班诸亲王之驻地；英文维基API无坐标')
d.add_term('religions', id='rel.yazidism', en='Yazidism', zh='雅兹迪教', parent='rel.iranian_religions', level='tradition', source=W,
           note_en='The monotheistic religion of the Yazidis of northern Mesopotamia', note_zh='北美索不达米亚雅兹迪人之一神宗教')
d.add_term('titles', id='title.grand_vizier', en='Grand Vizier', zh='大维齐尔', note_en='Sadrazam, head of the Ottoman government; styled Prime Minister (başvekil) in 1878 and 1879–1882',
           note_zh='萨德拉扎姆，奥斯曼政府首脑；1878年与1879—1882年称首相（巴什韦基勒）', gender='n', source=W)
d.add_term('titles', id='title.mir_kurdish', en='Mir', zh='米尔', note_en='Kurdish ruling prince (Kurdish and Persian mīr, from amīr), the style of the Kurdish emirs of the Ottoman–Safavid borderland',
           note_zh='库尔德统治亲王（库尔德语与波斯语mīr，源自amīr），奥斯曼与萨非边地库尔德诸埃米尔之称', gender='m', source=W)

def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEGA:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='polity-level legacy row; every phase graded under rubric v2.1', source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 1. Ottoman Empire (P00621; the anchor phase P00621-02 kept)
OSRC = 'enwiki;' + BOT
O1 = ('The Ottoman state of the house of Osman, from a frontier beylik of Bithynia to an empire over the Balkans, Anatolia, the Arab lands and North Africa. Starts c. 1299, '
      'when Osman, a Turkmen chief on the Byzantine frontier near Söğüt, made himself an independent bey as Seljuk power in Anatolia dissolved (Britannica: founded about 1300); '
      'his victory at Bapheus (1302) is his first dated act. Capitals Bursa (1326), Edirne (1360s) and Constantinople (1453). The Interregnum (1402–1413) after Ankara is a civil '
      'war among Bayezid I\'s sons, who held the land and kept the dynasty, not a gap; the princes acknowledged Timur until 1405. Constitutional monarchy in 1876–1878 and '
      '1908–1922. Ends in 1922, when the Grand National Assembly at Ankara abolished the sultanate (1 November 1922; P01415) and Mehmed VI left Istanbul (17 November). '
      'Nominal end: 1924 (Abdulmejid II as caliph only under the Grand National Assembly, 1922–1924). ' + T_A[0] + '1302 (George Pachymeres on the battle of Bapheus).')
O1z = ('奥斯曼家族之奥斯曼国，自比提尼亚边疆之贝伊国发展为统治巴尔干、安纳托利亚、阿拉伯地区与北非之帝国。约1299年为始：瑟于特附近拜占庭边疆之突厥曼首领奥斯曼，于安纳托利亚塞尔柱势力瓦解之际自立为贝伊'
       '（《不列颠百科全书》：约1300年建立）；巴菲乌斯之战（1302年）为其首个有纪年之事。都布尔萨（1326年）、埃迪尔内（1360年代）与君士坦丁堡（1453年）。安卡拉之后之空位期（1402—1413年）'
       '为巴耶济德一世诸子之内战，诸王子仍据其地、保其王朝，非中断；诸王子至1405年奉帖木儿。1876—1878年与1908—1922年为君主立宪。1922年终：安卡拉之大国民议会废苏丹制（1922年11月1日；P01415），'
       '穆罕默德六世离伊斯坦布尔（11月17日）。名义终止：1924年（1922—1924年阿卜杜勒迈吉德二世于大国民议会之下仅为哈里发）。' + T_A[1] + '1302年（乔治·帕奇梅雷斯记巴菲乌斯之战）。')
SPN(OTT, 1, OSRC, O1, O1z, start=1299, end=1922, start_precision='circa', end_precision='exact')
d.set_polity(OTT, enwiki='Ottoman Empire', wikidata='Q12560',
             present_day_codes='TUR;GRC;BGR;SRB;MKD;ALB;BIH;MNE;HRV;HUN;ROU;MDA;UKR;GEO;ARM;AZE;CYP;SYR;LBN;ISR;PSE;JOR;IRQ;KWT;SAU;QAT;YEM;EGY;LBY;TUN;DZA', source=W)
rp(OTT, [P(1299, 1362, 'Osman and Orhan', '奥斯曼与奥尔汗',
           'From Osman\'s frontier beylik (c. 1299): Bapheus (1302), Bursa (1326), Nicaea (1331) and Nicomedia (1337), Karasi annexed (1345), Gallipoli (1354), until Orhan\'s death (1362).',
           '自奥斯曼之边疆贝伊国（约1299年）起：巴菲乌斯（1302年），布尔萨（1326年），尼西亚（1331年）与尼科米底亚（1337年），并卡拉西（1345年），加里波利（1354年），至奥尔汗卒（1362年）止。'),
         P(1362, 1402, 'Murad I and Bayezid I', '穆拉德一世与巴耶济德一世',
           'From Murad I\'s accession (1362): Edirne, the devshirme and the Janissaries, Kosovo (1389), Bayezid\'s Anatolian annexations, Nicopolis (1396), until Ankara (1402).',
           '自穆拉德一世即位（1362年）起：埃迪尔内，德夫希尔梅与耶尼切里，科索沃（1389年），巴耶济德吞并安纳托利亚，尼科波利斯（1396年），至安卡拉之战（1402年）止。'),
         P(1402, 1413, 'The Interregnum', '空位期',
           'From Bayezid\'s capture at Ankara (1402): Timur\'s suzerainty, the war of İsa, Süleyman, Musa and Mehmed, until Mehmed\'s victory at Çamurlu (1413).',
           '自巴耶济德于安卡拉被擒（1402年）起：帖木儿之宗主，伊萨、苏莱曼、穆萨与穆罕默德之战，至穆罕默德于恰穆尔卢获胜（1413年）止。'),
         P(1413, 1451, 'Mehmed I and Murad II', '穆罕默德一世与穆拉德二世',
           'From the reunification (1413): the beyliks recovered, Mustafa\'s revolt, Thessalonica (1430), Varna (1444) and Kosovo (1448), until Murad II\'s death (1451).',
           '自重新统一（1413年）起：收复诸贝伊国，穆斯塔法之叛，塞萨洛尼基（1430年），瓦尔纳（1444年）与科索沃（1448年），至穆拉德二世卒（1451年）止。'),
         P(1451, 1683, 'From Constantinople to Vienna', '从君士坦丁堡到维也纳',
           'Long phase: rubric anchor #11 (kept with its grades, S195 rule); from Mehmed II\'s second reign (1451): Constantinople (1453), Selim I\'s conquest of Syria and Egypt (1516–1517), Suleiman\'s Hungary and Baghdad, the Köprülü recovery, until the second siege of Vienna (1683).',
           '长阶段：评分锚定#11（依S195规则保留其评级）；自穆罕默德二世第二次在位（1451年）起：君士坦丁堡（1453年），塞利姆一世征服叙利亚与埃及（1516—1517年），苏莱曼之匈牙利与巴格达，柯普吕律之复兴，至第二次围维也纳（1683年）止。'),
         P(1683, 1703, 'The Holy League war', '神圣同盟战争',
           'From the defeat at Vienna (1683): the loss of Hungary, Mehmed IV\'s deposition (1687), Zenta (1697) and the Treaty of Karlowitz (1699), until the Edirne event (1703).',
           '自维也纳之败（1683年）起：失匈牙利，穆罕默德四世被废（1687年），森塔（1697年）与卡尔洛夫奇条约（1699年），至埃迪尔内事件（1703年）止。'),
         P(1703, 1789, 'Ahmed III to Abdul Hamid I', '艾哈迈德三世至阿卜杜勒哈米德一世',
           'From Ahmed III\'s accession (1703): the Pruth (1711), Passarowitz (1718), the Tulip Period and the first printing press (1727), Belgrade (1739), the Russian wars and Küçük Kaynarca (1774), until Abdul Hamid I\'s death (1789).',
           '自艾哈迈德三世即位（1703年）起：普鲁特河（1711年），帕萨罗维茨（1718年），郁金香时代与首部印刷机（1727年），贝尔格莱德（1739年），对俄诸战与库楚克开纳吉（1774年），至阿卜杜勒哈米德一世卒（1789年）止。'),
         P(1789, 1839, 'Selim III and Mahmud II', '塞利姆三世与马哈茂德二世',
           'From Selim III\'s accession (1789): the Nizam-ı Cedid, the Serbian and Greek revolts, the abolition of the Janissaries (1826), Navarino (1827), Muhammad Ali\'s wars, until Mahmud II\'s death (1839).',
           '自塞利姆三世即位（1789年）起：新秩序军，塞尔维亚与希腊之起义，废耶尼切里（1826年），纳瓦里诺（1827年），穆罕默德·阿里之战，至马哈茂德二世卒（1839年）止。'),
         P(1839, 1876, 'The Tanzimat', '坦齐马特',
           'From the Edict of Gülhane (1839): the reforms of Reşid, Âli and Fuad Pashas, the Crimean War and the Reform Edict (1856), the Lebanese settlement (1861), the default of 1875, until the constitution (1876).',
           '自居尔哈内诏书（1839年）起：雷希德、阿里与福阿德诸帕夏之改革，克里米亚战争与改革诏书（1856年），黎巴嫩之安排（1861年），1875年违约，至颁行宪法（1876年）止。'),
         P(1876, 1878, 'The First Constitutional Era', '第一宪政时期',
           'From the constitution (23 December 1876) and the first parliament: the Russo-Turkish War, until Abdul Hamid II prorogued the parliament (14 February 1878).',
           '自宪法（1876年12月23日）与首届议会起：俄土战争，至阿卜杜勒哈米德二世休会议会（1878年2月14日）止。'),
         P(1878, 1908, 'The Hamidian autocracy', '哈米德专制',
           'From the prorogation (1878): Berlin (1878), the Public Debt Administration (1881), the Hejaz Railway, the Hamidian massacres (1894–1896), until the Young Turk Revolution (1908).',
           '自议会休会（1878年）起：柏林会议（1878年），国债管理局（1881年），汉志铁路，哈米德屠杀（1894—1896年），至青年土耳其革命（1908年）止。'),
         P(1908, 1918, 'The Second Constitutional Era', '第二宪政时期',
           'From the restored constitution (1908): the counter-coup of 1909, the Italian and Balkan wars, the Unionist coup (1913), the First World War and the Armenian genocide, until the Armistice of Mudros (1918).',
           '自恢复宪法（1908年）起：1909年反政变，意土与巴尔干战争，联合派政变（1913年），第一次世界大战与亚美尼亚种族灭绝，至穆兹罗斯停战（1918年）止。'),
         P(1918, 1922, 'Armistice and dissolution', '停战与解体',
           'From Mudros (1918): the Allied occupation of Istanbul, the Treaty of Sèvres (1920) and the nationalist war from Ankara, until the abolition of the sultanate (1922).',
           '自穆兹罗斯（1918年）起：协约国占领伊斯坦布尔，色佛尔条约（1920年）与安卡拉之民族主义战争，至废除苏丹制（1922年）止。')],
   src=OSRC)
assert 'P00621-02' in PH[OTT], PH[OTT]
assert next(p for p in d.phases(OTT) if p['phase_id'] == 'P00621-02')['start'] == '1451'

# ------------------------------------------------------------------ 1b. Kingdom of Khaza'il (P00818; D5 a: cut to 1604–1641)
KSRC = 'enwiki;' + LNG
K1 = ('The desert principality of the Khaza\'il (Banu Khuza\'a) shaykhs on the Middle Euphrates. Starts in 1604, when Nasir bin Muhanna was "king" of the land from Najaf to '
      'Fallujah, Karbala the centre of his range, levying tolls on the road from Baghdad, after the Janissaries had been withdrawn for the Persian war (Longrigg, quoted in '
      'enwiki). Shah Abbas I, master of Iraq from 1623, made Muhanna ibn Ali khan of the Middle Euphrates from Hit to Nasiriyah, with Samawah as his seat (prince of the '
      'house: investiture). Ends in 1641, three years after Murad IV retook Baghdad, when Darwish Muhammad Pasha\'s army crushed the tribe and Muhanna fled to Persia (D5 a). '
      'The later risings (Qurna 1653, the revolt of 1657, Salman\'s war of 1700–1702) and the nineteenth-century shaykhs had no continuous dated rulers and are recorded apart. '
      'Certainty disputed: the principality is known mainly from Longrigg and the travellers. ' + T_A[0] + '1604 (Teixeira and Longrigg\'s Ottoman sources).')
K1z = ('幼发拉底河中游哈扎伊勒（胡扎阿）诸谢赫之沙漠公国。1604年为始：耶尼切里因波斯之战撤离后，纳西尔·本·穆汉纳为纳杰夫至费卢杰之地之“王”，以卡尔巴拉为其游牧之中心，征巴格达道路之通行税'
       '（朗里格，英文维基引）。阿拔斯一世1623年起据伊拉克，封穆汉纳·本·阿里为希特至纳西里耶之幼发拉底河中游之汗，驻萨马沃（本家王子，属册封）。1641年终：穆拉德四世复取巴格达三年后，'
       '达尔维什·穆罕默德帕夏之军击溃该部，穆汉纳奔波斯（D5 a）。其后之起事（1653年古尔奈、1657年之叛、1700—1702年萨勒曼之战）与十九世纪诸谢赫无连续纪年之统治者，另行记录。'
       '确定性存疑：该公国主要见于朗里格与旅行者。' + T_A[1] + '1604年（特谢拉与朗里格所据奥斯曼史料）。')
SPN(KHZ, 1, KSRC, K1, K1z, start=1604, end=1641, start_precision='exact', end_precision='exact', certainty='disputed')
d.set_polity(KHZ, enwiki='Kingdom of Khaza\'il', wikidata='Q132853243', founder_en='Nasir bin Muhanna', founder_zh='纳西尔·本·穆汉纳', source=W)
rp(KHZ, [P(1604, 1641, 'Nasir bin Muhanna and Muhanna ibn Ali', '纳西尔·本·穆汉纳与穆汉纳·本·阿里',
           'From Nasir bin Muhanna\'s kingdom (1604): the tolls on the Baghdad road, the Safavid conquest of Iraq (1623) and Muhanna\'s khanate of the Middle Euphrates, the Ottoman reconquest of Baghdad (1638), until the crushing of the tribe (1641).',
           '自纳西尔·本·穆汉纳之王国（1604年）起：巴格达道路之通行税，萨非征服伊拉克（1623年）与穆汉纳之幼发拉底河中游汗国，奥斯曼收复巴格达（1638年），至该部被击溃（1641年）止。')],
   src=KSRC)

# ------------------------------------------------------------------ 1c. Bani Khalid Emirate (P00846; D8 a: to 1796)
BSRC = W
B1 = ('The emirate of the Al Humaid (Al Uray\'ir) chiefs of the Bani Khalid tribe in al-Hasa and al-Qatif. Starts c. 1669, when Barrak ibn Ghurayr rose against the Ottoman '
      'garrison of the Lahsa Eyalet, expelled it (1670) and made al-Mubarraz his capital; the Ottomans gave the shaykhs titles and salaries, but the tribe never submitted '
      '(enwiki "Lahsa Eyalet"). The emirs dominated eastern Arabia and the Najdi towns, fought the Saudis from 1763 and lost al-Hasa to them. Ends in 1796, when the First '
      'Saudi State defeated Barak bin Abdul Mohsen (P00881); enwiki also dates the deposition of the Al Uray\'ir to 1789 and 1793. Nominal end: 1830 (members of the Al '
      'Uray\'ir reinstated in al-Hasa by the Ottoman-Egyptian army in 1818, recorded apart; D8 a). ' + T_A[0] + 'c. 1669 (the Ottoman documents of the Lahsa Eyalet; Ibn Agil).')
B1z = ('巴尼哈立德部胡麦德家（乌赖伊尔家）诸首领于哈萨与盖蒂夫之酋长国。约1669年为始：巴拉克·本·古莱伊尔起兵反哈萨省之奥斯曼驻军，逐之（1670年），以穆巴拉兹为都；奥斯曼授诸谢赫官衔与俸禄，然该部始终不服'
       '（英文维基“哈萨省”）。诸埃米尔称雄东阿拉伯与纳季德诸城，1763年起与沙特交战，终失哈萨。1796年终：第一沙特国败巴拉克·本·阿卜杜勒·穆赫辛（P00881）；英文维基亦作乌赖伊尔家1789年与1793年被废。'
       '名义终止：1830年（1818年奥斯曼—埃及军复立乌赖伊尔家成员于哈萨，另行记录；D8 a）。' + T_A[1] + '约1669年（哈萨省奥斯曼文书；伊本·阿吉勒）。')
SPN(BKH, 1, BSRC, B1, B1z, start=1669, end=1796, start_precision='circa', end_precision='exact')
d.set_polity(BKH, enwiki='Bani Khalid Emirate', wikidata='Q56376885', present_day_codes='SAU;KWT;QAT;BHR', source=W)
rp(BKH, [P(1669, 1722, 'Barrak ibn Ghurayr and his sons', '巴拉克·本·古莱伊尔及其诸子',
           'From the rising against the Ottomans (c. 1669): al-Mubarraz the capital, Muhammad bin Ghurair and Sa\'dun bin Muhammad, the hold over the Najdi towns, until Sa\'dun\'s death (1722).',
           '自起兵反奥斯曼（约1669年）起：以穆巴拉兹为都，穆罕默德·本·古莱尔与萨敦·本·穆罕默德，控制纳季德诸城，至萨敦卒（1722年）止。'),
         P(1722, 1774, 'Ali, Sulayman and Urayar', '阿里、苏莱曼与乌赖亚尔',
           'From Ali bin Muhammad (1722): Sulayman\'s order to Uyayna to expel Ibn Abd al-Wahhab (1744), Urayar\'s campaigns against Diriyah (1758, 1774), until Urayar\'s death (1774).',
           '自阿里·本·穆罕默德（1722年）起：苏莱曼令欧耶纳逐伊本·阿卜杜勒·瓦哈卜（1744年），乌赖亚尔攻迪里耶（1758、1774年），至乌赖亚尔卒（1774年）止。'),
         P(1774, 1796, 'The sons of Urayar and the Saudi conquest', '乌赖亚尔诸子与沙特征服',
           'From Urayar\'s death (1774): the feuds of his sons Bateen, Dajeen, Sa\'dun, Duwaihis and Zaid, the Saudi raids on al-Hasa, until Barak bin Abdul Mohsen\'s defeat (1796).',
           '自乌赖亚尔卒（1774年）起：其子巴廷、达金、萨敦、杜韦希斯与扎伊德之争，沙特袭哈萨，至巴拉克·本·阿卜杜勒·穆赫辛之败（1796年）止。')],
   src=BSRC)

# ------------------------------------------------------------------ 2. adds (S184 C196, C213, C228, C221)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'IRQ', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]
KE = ('One of the Kurdish emirates of the Ottoman–Safavid borderland (S184 R5 a: the Sharafnama\'s first two parts plus F3). ', '奥斯曼与萨非边地库尔德诸酋长国之一（S184 R5 a：《谢雷夫书》前两部加F3）。')

# --- Emirate of Bahdinan (C196, R5; D3 a)
BASRC = 'enwiki;' + AR + ';' + ZAK + ';' + ZBH
BA1 = ('S184 C196 (S210 D3 a). The emirate of the Abbasid-descended emirs of Bahdinan at Amadiya, between the Mosul plain and the Great Zab, with Duhok, Zakho, Akre and the '
       'Zebari lands (enwiki). ' + KE[0] + 'The Sharafnama places Behdinan in its second part, among the houses that struck coin and had the khutba read in their own names '
       '(Aykaç after Bitlisi). Starts c. 1445 with Baha al-Din, the eponym, the first emir whose reign the arwiki list (after hukam.net) dates plausibly (849–865 AH); the '
       'founding traditions give 1367 or 1376 and the list\'s earlier names (Khalil from 734 AH, Mujalli 742–849 AH) rest on later genealogies (D3 a). Clients of the Aq '
       'Qoyunlu and the Safavids (Hasan, 1500s), then Ottoman vassals from Husayn\'s reign, choosing the emir within the house; Ardalan held Amadiya for a time in the early '
       '1600s. At its height under Bahram Pasha (1726–1767). Ends in 1833, when Mir Muhammad of Soran took Akre and Amadiya and deposed Muhammad Said Pasha (P01984); the emirs '
       'restored after the Ottoman defeat of Soran (1836) ruled under the governors of Mosul. Nominal end: 1842 (the Ottoman state ended the emirate\'s status and made Amadiya '
       'an ordinary sanjak). Certainty disputed: the ruler list is a late compilation in AH years. ' + T_A[0] + 'the fifteenth century (the Sharafnama\'s account from Shah Rukh\'s time).')
BA1z = ('S184 C196（S210 D3 a）。自称阿拔斯后裔之巴赫迪南诸埃米尔以阿马迪耶为中心之酋长国，位于摩苏尔平原与大扎卜河之间，辖杜霍克、扎胡、阿克雷与泽巴里之地（英文维基）。' + KE[1] +
        '《谢雷夫书》列贝赫迪南于第二部，为以己名铸币并宣读呼图白诸家之一（艾卡奇据比特利西）。约1445年为始：以同名始祖巴哈丁为首，乃阿拉伯文维基列表（据hukam.net）在位年代可信之首位埃米尔（伊斯兰历849—865年）；'
        '建国传说作1367或1376年，列表更早之名（伊斯兰历734年起之哈利勒、742—849年之穆贾利）出自后世谱牒（D3 a）。先为白羊王朝与萨非之附庸（哈桑，1500年代），侯赛因在位起为奥斯曼藩属，于本家中择立埃米尔；'
        '十七世纪初阿尔达兰一度据阿马迪耶。巴赫拉姆帕夏（1726—1767年）时最盛。1833年终：索兰之米尔·穆罕默德取阿克雷与阿马迪耶，废穆罕默德·赛义德帕夏（P01984）；奥斯曼败索兰（1836年）后复立之诸埃米尔受摩苏尔总督节制。'
        '名义终止：1842年（奥斯曼国终止该酋长国之地位，以阿马迪耶为普通桑贾克）。确定性存疑：统治者列表为伊斯兰历纪年之晚出汇编。' + T_A[1] + '十五世纪（《谢雷夫书》自沙哈鲁时代起之记述）。')
BAH = add('bah', {'name_en': 'Emirate of Bahdinan', 'name_zh': '巴赫迪南酋长国', 'enwiki': 'Bahdinan', 'wikidata': 'Q799040', 'present_day_codes': 'IRQ;TUR',
                  'founder_en': 'Baha al-Din', 'founder_zh': '巴哈丁'},
          [SP(1445, 1833, BASRC, BA1, BA1z, cert='disputed', sp='circa')],
          [P(1445, 1533, 'Baha al-Din to Hasan', '巴哈丁至哈桑',
             'From Baha al-Din (c. 1445): the emirs under the Qara Qoyunlu and the Aq Qoyunlu, Hasan\'s clientship of Ismail I and the conquest of Duhok and the Sindi lands, until Hasan\'s death (1533).',
             '自巴哈丁（约1445年）起：黑羊与白羊王朝治下之诸埃米尔，哈桑附庸伊斯玛仪一世并取杜霍克与辛迪之地，至哈桑卒（1533年）止。'),
           P(1533, 1726, 'Ottoman vassals from Husayn to Zubayr', '侯赛因至祖拜尔之奥斯曼藩属',
             'From Husayn the Saint (1533): Suleiman\'s suzerainty, Qubad\'s murder and Saydi Khan\'s restoration with Ottoman help, the Ardalan occupation of Amadiya, the obscure seventeenth century, until Bahram\'s accession (1726).',
             '自“圣者”侯赛因（1533年）起：苏莱曼之宗主，古巴德被杀与赛迪汗借奥斯曼之助复位，阿尔达兰据阿马迪耶，晦暗之十七世纪，至巴赫拉姆即位（1726年）止。'),
           P(1726, 1833, 'Bahram the Great and his heirs', '大巴赫拉姆及其后嗣',
             'From Bahram Pasha (1726): the peak of the emirate, Ismail Pasha and his brothers at Zakho and Akre, Qubad\'s fall to the Muzuri (1804), Adil and Zubayr under the Jalilis of Mosul, until the Soran conquest (1833).',
             '自巴赫拉姆帕夏（1726年）起：酋长国之鼎盛，伊斯玛仪帕夏及其据扎胡与阿克雷之诸弟，古巴德为穆祖里部所推翻（1804年），摩苏尔贾利利家节制下之阿迪勒与祖拜尔，至索兰征服（1833年）止。')],
          BASRC, TAG[0] + 'S184 C196 (D3 a)')

# --- Baban Emirate (C213, R5 F3; D6 a)
BBSRC = 'enwiki;' + RU + ';' + HDK
BB1 = ('S184 C213 (S210 D6 a). The emirate of the Baban princes of the Shahrizor plain, from Qala Chwalan and, from 1784, Sulaymaniyah, holding Koy and Harir at times '
       '(F3: a regional power beyond its valley, the rival of Ardalan, Soran and the Mamluk pashas). ' + KE[0] + 'Starts c. 1649 with Faqi Ahmad, the first dated prince of '
       'the enwiki and ruwiki lists (the founder Pir Budaq is undated, 16th century); Claudius Rich dates the Ottoman recognition of the house\'s hereditary right to 1678. No '
       'prince is known for 1703–1721. The pashas of Baghdad and the shahs installed and removed princes of the house by turns (investiture). Ends in 1850, when the Ottomans '
       'deposed Abdullah Pasha, the last Baban mir, after the defeat of Ahmad Pasha near Koy Sanjaq (1847) (Historical Dictionary of the Kurds). Certainty disputed: there is '
       'no consensus on the dynasty\'s chronology (enwiki). ' + T_A[0] + 'c. 1649 (the Ottoman registers of Shahrizor; Rich).')
BB1z = ('S184 C213（S210 D6 a）。舍赫里佐尔平原巴班诸亲王之酋长国，先驻卡拉丘兰，1784年起驻苏莱曼尼亚，时兼据科伊与哈里尔（F3：越出其河谷之地区强权，与阿尔达兰、索兰及马穆鲁克诸帕夏相争）。' + KE[1] +
        '约1649年为始：以英俄文维基列表首位有纪年之亲王法基·艾哈迈德为首（创始者皮尔·布达克无纪年，十六世纪）；克劳迪乌斯·里奇作奥斯曼承认其家世袭权于1678年。1703—1721年无可考之亲王。'
        '巴格达帕夏与诸沙轮流废立本家亲王（属册封）。1850年终：艾哈迈德帕夏于科伊桑贾克附近战败（1847年）后，奥斯曼废末代巴班米尔阿卜杜拉帕夏（《库尔德人历史辞典》）。确定性存疑：其王朝年代尚无定论（英文维基）。'
        + T_A[1] + '约1649年（舍赫里佐尔之奥斯曼册籍；里奇）。')
BAB = add('bab', {'name_en': 'Baban Emirate', 'name_zh': '巴班酋长国', 'enwiki': 'Baban', 'wikidata': 'Q797579', 'present_day_codes': 'IRQ;IRN',
                  'founder_en': 'Faqi Ahmad', 'founder_zh': '法基·艾哈迈德'},
          [SP(1649, 1850, BBSRC, BB1, BB1z, cert='disputed', sp='circa')],
          [P(1649, 1784, 'The princes at Qala Chwalan', '卡拉丘兰之诸亲王',
             'From Faqi Ahmad (c. 1649): the Ottoman recognition (1678), the wars of the 1720s–1740s for the Ottomans against Iran, Sulaiman Pasha\'s raids into Ardalan, until the founding of Sulaymaniyah (1784).',
             '自法基·艾哈迈德（约1649年）起：奥斯曼之承认（1678年），1720—1740年代为奥斯曼对伊朗作战，苏莱曼帕夏袭阿尔达兰，至建苏莱曼尼亚（1784年）止。'),
           P(1784, 1850, 'The pashas of Sulaymaniyah', '苏莱曼尼亚之诸帕夏',
             'From the new capital (1784): Abdulrahman Pasha\'s war with Baghdad (1806–1810), the Persian invasion (1818), Rich\'s visit (1820), the loss of Koy and Harir to Soran (1822–1823), until Abdullah Pasha\'s deposition (1850).',
             '自新都（1784年）起：阿卜杜勒拉赫曼帕夏与巴格达之战（1806—1810年），波斯入侵（1818年），里奇来访（1820年），科伊与哈里尔失于索兰（1822—1823年），至阿卜杜拉帕夏被废（1850年）止。')],
          BBSRC, TAG[0] + 'S184 C213 (D6 a)')

# --- Soran Emirate (C213, R5 F3)
SOSRC = W
SO1 = ('S184 C213 (S210). The Soran Emirate of Mir Muhammad of Rawanduz, the "blind prince" (Mir-i Kor). ' + KE[0] + 'The older Soran emirate of the Sharafnama (third part) is '
       'undated before 1514 and was broken by the Ottomans in 1535; it counts only under F3, for its revival. Starts in 1813, when Mir Muhammad took the princedom from his father '
       'Mustafa Beg; he took Harir (1822), Koy, Altun Kupri and Erbil (1823) and Akre and Ranya (1824) from the Babans, built a citadel and a gun foundry at Rawanduz, raised a '
       'paid army of 30,000–50,000 musketeers and took Amadiya (1833), Zakho and the lands of Bohtan and Hakkari (F3: a regional power). Ends in 1836, when the Ottoman army '
       'under Reşid Mehmed Pasha forced him to submit; he went to Istanbul and disappeared on his way home (1837/38), and the Ottomans set up his brother Rasul as their governor. '
       + T_A[0] + '1813 (the reports of the Baghdad residency; Rich).')
SO1z = ('S184 C213（S210）。拉万杜兹之米尔·穆罕默德（“盲亲王”米尔·科尔）之索兰酋长国。' + KE[1] + '《谢雷夫书》（第三部）所载旧索兰酋长国1514年前无纪年，1535年为奥斯曼所破；仅因其复兴而依F3计入。'
        '1813年为始：米尔·穆罕默德受其父穆斯塔法·贝格让位；自巴班取哈里尔（1822年）、科伊、阿勒通库普里与埃尔比勒（1823年）、阿克雷与拉尼亚（1824年），于拉万杜兹筑城与铸炮，'
        '募三至五万领饷火枪兵，取阿马迪耶（1833年）、扎胡及博赫坦与哈卡里之地（F3：地区强权）。1836年终：雷希德·穆罕默德帕夏之奥斯曼军迫其臣服；其赴伊斯坦布尔，归途中失踪（1837/38年），奥斯曼立其弟拉苏勒为总督。'
        + T_A[1] + '1813年（巴格达驻扎官报告；里奇）。')
SOR = add('sor', {'name_en': 'Soran Emirate', 'name_zh': '索兰酋长国', 'enwiki': 'Soran Emirate', 'wikidata': 'Q1557298',
                  'founder_en': 'Mir Muhammad of Rawanduz', 'founder_zh': '拉万杜兹之米尔·穆罕默德'},
          [SP(1813, 1836, SOSRC, SO1, SO1z)],
          [P(1813, 1836, 'Mir Muhammad of Rawanduz', '拉万杜兹之米尔·穆罕默德',
             'From Mir Muhammad\'s accession (1813): the conquests from the Babans (1822–1824), the Rawanduz arsenal, the Yazidi massacres (1832), Amadiya (1833) and the hold over Bohtan, the defeat at Lezan (1834), until his submission (1836).',
             '自米尔·穆罕默德即位（1813年）起：取巴班之地（1822—1824年），拉万杜兹兵工厂，屠杀雅兹迪人（1832年），阿马迪耶（1833年）与控制博赫坦，莱赞之败（1834年），至其臣服（1836年）止。')],
          SOSRC, TAG[0] + 'S184 C213')

# --- Mamluk Iraq (C228, R6; D4 a: a gap 1776–1780)
MSRC = 'enwiki;' + BRI + ';' + WSI
MI1 = ('S184 C228 (S210 D4 a). The pashalik of Baghdad, with Basra and Shahrizor, under the Georgian mamluk household founded by Hasan Pasha (1704–1723) and his son Ahmad Pasha '
       '(1723–1747), governors sent from Istanbul (Britannica). Under R6 (a) it counts from 1749, when Ahmad\'s son-in-law Sulayman Abu Layla, governor of Basra, marched on Baghdad '
       'with the Georgian guard, ousted the governor the sultan had sent and was recognised as the first Mamluk pasha (by 1750, Britannica): from then the household chose its '
       'pashas and the Porte confirmed them, with its own army, revenue and wars (the Muntafiq, the Kurds, Persia). The first span ends in 1776, when the Porte replaced Omar '
       'Pasha with outsiders while Sadiq Khan Zand held Basra (V1). Certainty disputed: Britannica stresses that the pashas were never as independent of the sultan as has '
       'been made to appear. ' + T_A[0] + '1749 (the Ottoman chronicles of Baghdad; Longrigg).')
MI1z = ('S184 C228（S210 D4 a）。巴格达帕夏辖区兼巴士拉与舍赫里佐尔，受哈桑帕夏（1704—1723年）及其子艾哈迈德帕夏（1723—1747年）所建格鲁吉亚马穆鲁克家族统治，二人为伊斯坦布尔所派总督（《不列颠百科全书》）。'
        '依R6（a）自1749年计：艾哈迈德之婿、巴士拉总督苏莱曼·阿布·莱拉率格鲁吉亚卫队进军巴格达，逐苏丹所派总督，被承认为首任马穆鲁克帕夏（至1750年，《不列颠百科全书》）：此后由该家族自择帕夏，'
        '奥斯曼朝廷予以确认，自有军队、财政与战事（蒙塔菲克、库尔德人、波斯）。第一段于1776年终：赞德之萨迪克汗据巴士拉时，奥斯曼朝廷以外人代奥马尔帕夏（V1）。'
        '确定性存疑：《不列颠百科全书》强调诸帕夏从未如人所称那般独立于苏丹。' + T_A[1] + '1749年（巴格达奥斯曼编年史；朗里格）。')
MI2 = ('After a gap (1776–1780: the Porte\'s appointees Mustafa, Abdullah and Hasan Pasha; Basra under Zand occupation until 1779), Sulayman the Great, Omar\'s mamluk, returned '
       'from Shiraz and took Baghdad, Basra and Shahrizor (1780), restoring the household\'s rule (a restoration within 25 years). Mahmud II\'s troops killed Sulayman the Little '
       '(1810) but the household kept the pashalik; Dawud Pasha ousted Said Pasha (1816) and the Porte reluctantly recognised him. Ends in 1831, when Ali Rıza Pasha\'s army took '
       'Baghdad after a ten-week blockade and Dawud surrendered (WorldStatesmen: the semi-independent Mamluk dynasty to June 1831).')
MI2z = ('经中断（1776—1780年：奥斯曼朝廷所派之穆斯塔法、阿卜杜拉与哈桑帕夏；巴士拉为赞德所据至1779年）后，奥马尔之马穆鲁克大苏莱曼自设拉子归，取巴格达、巴士拉与舍赫里佐尔（1780年），恢复该家族之统治（25年内之复国）。'
        '马哈茂德二世之军杀小苏莱曼（1810年），然该家族仍保其帕夏辖区；达乌德帕夏逐赛义德帕夏（1816年），奥斯曼朝廷勉强承认之。1831年终：阿里·勒扎帕夏之军围巴格达十周后取之，达乌德投降'
        '（WorldStatesmen：半独立之马穆鲁克王朝至1831年6月）。')
MAM = add('mam', {'name_en': 'Mamluk Iraq', 'name_zh': '马穆鲁克伊拉克', 'enwiki': 'Mamluk dynasty of Iraq', 'wikidata': 'Q6745731', 'present_day_codes': 'IRQ;KWT;IRN',
                  'founder_en': 'Sulayman Abu Layla Pasha', 'founder_zh': '苏莱曼·阿布·莱拉帕夏'},
          [SP(1749, 1776, MSRC, MI1, MI1z, cert='disputed'), SP(1780, 1831, MSRC, MI2, MI2z, tag=False)],
          [P(1749, 1776, 'Sulayman Abu Layla and Omar Pasha', '苏莱曼·阿布·莱拉与奥马尔帕夏',
             'From the seizure of Baghdad (1749): the Muntafiq checked, the East India Company agency at Basra (1763), Omar Pasha\'s wars with the Kurds and the Persians, until Omar\'s dismissal (1776).',
             '自夺取巴格达（1749年）起：遏制蒙塔菲克，东印度公司巴士拉代理处（1763年），奥马尔帕夏与库尔德人及波斯人之战，至奥马尔被免（1776年）止。'),
           P(1780, 1802, 'Sulayman the Great', '大苏莱曼',
             'From Sulayman\'s return (1780): the Georgian mamluks imported, the Janissaries curbed, the British resident at Baghdad (1798), the Wahhabi sack of Karbala (1801), until his death (1802).',
             '自苏莱曼归来（1780年）起：输入格鲁吉亚马穆鲁克，抑制耶尼切里，英国驻巴格达代表（1798年），瓦哈比派劫卡尔巴拉（1801年），至其卒（1802年）止。'),
           P(1802, 1831, 'Ali Pasha to Dawud Pasha', '阿里帕夏至达乌德帕夏',
             'From the struggle after Sulayman\'s death (1802): Ali Pasha\'s campaigns, Sulayman the Little killed by the sultan\'s troops (1810), Dawud Pasha\'s reforms and the Persian war (1821–1823), until the Ottoman reconquest (1831).',
             '自苏莱曼卒后之争（1802年）起：阿里帕夏之征战，小苏莱曼为苏丹之军所杀（1810年），达乌德帕夏之改革与对波斯之战（1821—1823年），至奥斯曼收复（1831年）止。')],
          MSRC, TAG[0] + 'S184 C228 (D4 a)')

# --- Zahir al-Umar's Galilee (C221, R6)
ZSRC = 'enwiki;' + EBZ
ZA1 = ('S184 C221 (S210). The domain of Zahir al-Umar, paramount shaykh of the Zayadina, in northern Palestine. Formally a multazim (tax farmer) of the governors of Sidon, he '
       'held his towns by his own forces, made war on the governors of Damascus and allied with Ali Bey of Egypt and the Russian fleet (R6 a: own army, revenue and wars; the '
       'Ottomans could not dislodge him, EBSCO). Starts in 1730, when he took Tiberias; by c. 1740 he held Safed and Nazareth, withstood Sulayman Pasha al-Azm\'s sieges '
       '(1742–1743), made Acre his capital (1750) and the centre of the cotton trade, took Haifa, won at Lake Hula and took Jaffa and Sidon (1771), and in 1774 was recognised as '
       'governor of Sidon and most of Palestine. Ends in 1775, when the Ottoman fleet blockaded Acre and he was killed (21 or 22 August 1775); Jazzar Pasha became governor. '
       + T_A[0] + '1730 (the French consular reports of Sidon).')
ZA1z = ('S184 C221（S210）。宰亚迪纳家族大谢赫查希尔·欧麦尔于巴勒斯坦北部之领地。其名义上为西顿总督之包税人，然以己兵据诸城，与大马士革总督交战，联埃及之阿里·贝伊与俄国舰队'
        '（R6 a：自有军队、财政与战事；奥斯曼无法逐之，EBSCO）。1730年为始：其取提比里亚；约1740年据萨费德与拿撒勒，挫苏莱曼帕夏·阿兹姆之围（1742—1743年），以阿卡为都（1750年）并为棉花贸易中心，取海法，'
        '胜于胡拉湖并取雅法与西顿（1771年），1774年被承认为西顿与巴勒斯坦大部之总督。1775年终：奥斯曼舰队封锁阿卡，其被杀（1775年8月21或22日）；杰扎尔帕夏为总督。' + T_A[1] + '1730年（西顿法国领事报告）。')
ZAH = add('zah', {'name_en': 'Sheikhdom of Zahir al-Umar', 'name_zh': '查希尔·欧麦尔酋长国', 'enwiki': 'Daher al-Umar', 'wikidata': 'Q1207512', 'present_day_codes': 'ISR;PSE;LBN',
                  'founder_en': 'Zahir al-Umar', 'founder_zh': '查希尔·欧麦尔'},
          [SP(1730, 1775, ZSRC, ZA1, ZA1z)],
          [P(1730, 1750, 'Tiberias and the Galilee', '提比里亚与加利利',
             'From the seizure of Tiberias (1730): Safed, Nazareth and Deir Hanna, the sieges of 1742–1743 by the governor of Damascus, the cotton monopoly, until the move to Acre (1750).',
             '自取提比里亚（1730年）起：萨费德、拿撒勒与代尔哈纳，1742—1743年大马士革总督之围，棉花专卖，至迁阿卡（1750年）止。'),
           P(1750, 1775, 'Acre', '阿卡',
             'From the capital at Acre (1750): Haifa rebuilt, the alliance with Ali Bey and the Russians, Lake Hula, Jaffa and Sidon (1771), the governorship of 1774, until his death at Acre (1775).',
             '自以阿卡为都（1750年）起：重建海法，与阿里·贝伊及俄国人结盟，胡拉湖、雅法与西顿（1771年），1774年之总督职，至其死于阿卡（1775年）止。')],
          ZSRC, TAG[0] + 'S184 C221')
ADDS = [BAH, BAB, SOR, MAM, ZAH]

# ------------------------------------------------------------------ 2b. names
NAMES = [(OTT, 'alternative', 'Sublime Ottoman State', '崇高奥斯曼国', '', '', 'Devlet-i Aliyye-yi Osmaniyye, the state\'s own style (enwiki)', '国家自称（英文维基）'),
         (BAH, 'alternative', 'Emirate of Amadiya', '阿马迪耶酋长国', '', '', 'After its capital (Ottoman usage, İmadiye)', '以其都城为名（奥斯曼用法，伊马迪耶）'),
         (MAM, 'alternative', 'Mamluk pashalik of Baghdad', '巴格达马穆鲁克帕夏辖区', '', '', 'The Ottoman province under the mamluk pashas (enwiki)', '马穆鲁克诸帕夏治下之奥斯曼行省（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED = set()
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    ae = az = ''
    m = re.match(r'^(.*?) \((.*)\)$', en)
    if m:
        en, ae = m.group(1), m.group(2)
        mz = re.match(r'^(.*?)（(.*)）$', zh)
        assert mz, (en, zh)
        zh, az = mz.group(1), mz.group(2)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting=acting, alt_name_en=ae, alt_name_zh=az,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def RR(pid, lst, rows, src, cert='probable', title='title.emir'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title[, acting]]])"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 and r[11] else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz,
          src=src, acting=(r[12] if len(r) > 12 else 'false'))
MO, RC, RG, EF, HG = 'monarch', 'rival_claimant', 'regent', 'effective_ruler', 'head_of_government'
X, C_ = 'exact', 'circa'
SUL, BEY, GV, REGN, PASHA, MIR, EMIR, SHK, KHAN = ('title.sultan', 'title.bey', 'title.grand_vizier', 'title.regent_shezheng', 'title.pasha', 'title.mir_kurdish',
                                                   'title.emir', 'title.sheikh', 'title.khan')

# --- Ottoman Empire (P00621)
LO = ('enwiki "List of sultans of the Ottoman Empire" and the sultans\' articles', '英文维基“奥斯曼帝国苏丹列表”及诸苏丹条目')
RR(OTT, LO, [
    ('R012997', 'Osman I', '奥斯曼一世', 1299, 1324, MO, C_, C_, 'bey of the frontier principality, c. 1299 – c. 1324 (some date his death 1326); first dated act the victory at Bapheus (1302)', '边疆公国之贝伊，约1299—约1324年（一说卒于1326年）；首个有纪年之事为巴菲乌斯之胜（1302年）', '', BEY),
    ('R012998', 'Orhan', '奥尔汗', 1324, 1362, MO, C_, X, 'son of Osman I; took Bursa (1326); an inscription of 1337 styles him sultan; d. March 1362', '奥斯曼一世之子；取布尔萨（1326年）；1337年铭文称其为苏丹；卒于1362年3月', '', BEY),
    ('R012999', 'Murad I', '穆拉德一世', 1362, 1389, MO, X, X, 'son of Orhan, the first to take the title of sultan; killed at Kosovo (15 June 1389)', '奥尔汗之子，首称苏丹；死于科索沃（1389年6月15日）'),
    ('R013000', 'Bayezid I', '巴耶济德一世', 1389, 1402, MO, X, X, 'son of Murad I; captured by Timur at Ankara (20 July 1402), d. 1403', '穆拉德一世之子；于安卡拉为帖木儿所擒（1402年7月20日），卒于1403年'),
    (None, 'Süleyman Çelebi', '苏莱曼切莱比', 1402, 1411, MO, X, X, 'eldest surviving son of Bayezid I, ruled the Balkans from Edirne, recognised by Byzantium and Venice (20 July 1402 – 17 February 1411); the list counts the Interregnum princes as claimants', '巴耶济德一世在世长子，自埃迪尔内统治巴尔干，获拜占庭与威尼斯承认（1402年7月20日—1411年2月17日）；列表以空位期诸王子为争位者', 'disputed'),
    (None, 'İsa Çelebi', '伊萨切莱比', 1402, 1403, RC, X, X, 'son of Bayezid I, held Bursa; defeated by Mehmed (March/May 1403)', '巴耶济德一世之子，据布尔萨；为穆罕默德所败（1403年3/5月）'),
    (None, 'Mehmed Çelebi', '穆罕默德切莱比', 1403, 1413, RC, X, X, 'son of Bayezid I, held Amasya and from 1403 Bursa in Anatolia until his victory over Musa (5 July 1413)', '巴耶济德一世之子，据阿马西亚，1403年起据安纳托利亚之布尔萨，至胜穆萨（1413年7月5日）', 'disputed'),
    (None, 'Musa Çelebi', '穆萨切莱比', 1411, 1413, MO, X, X, 'son of Bayezid I, took Edirne from Süleyman (18 February 1411); killed after Çamurlu (5 July 1413)', '巴耶济德一世之子，自苏莱曼手中取埃迪尔内（1411年2月18日）；恰穆尔卢后被杀（1413年7月5日）', 'disputed'),
    ('R013001', 'Mehmed I', '穆罕默德一世', 1413, 1421, MO, X, X, 'sole sultan from 5 July 1413; d. 26 May 1421', '1413年7月5日起为唯一苏丹；卒于1421年5月26日'),
    ('R013002', 'Murad II', '穆拉德二世', 1421, 1444, MO, X, X, 'son of Mehmed I; abdicated in favour of his son (August 1444)', '穆罕默德一世之子；让位于其子（1444年8月）'),
    ('R013003', 'Mehmed II', '穆罕默德二世', 1444, 1446, MO, X, X, 'first reign, as a boy, August 1444 – September 1446', '首次在位，时尚年幼，1444年8月—1446年9月'),
    ('R013004', 'Murad II', '穆拉德二世', 1446, 1451, MO, X, X, 'restored by the Janissaries and the court (September 1446); d. 3 February 1451', '为耶尼切里与宫廷复立（1446年9月）；卒于1451年2月3日'),
    ('R013005', 'Mehmed II', '穆罕默德二世', 1451, 1481, MO, X, X, 'second reign; took Constantinople (29 May 1453); d. 3 May 1481', '第二次在位；取君士坦丁堡（1453年5月29日）；卒于1481年5月3日'),
    ('R013006', 'Bayezid II', '巴耶济德二世', 1481, 1512, MO, X, X, 'son of Mehmed II (19 May 1481); his brother Cem claimed the throne at Bursa (May–June 1481); abdicated 25 April 1512', '穆罕默德二世之子（1481年5月19日）；其弟杰姆于布尔萨争位（1481年5—6月）；1512年4月25日让位'),
    ('R013007', 'Selim I', '塞利姆一世', 1512, 1520, MO, X, X, 'son of Bayezid II; conquered Syria and Egypt (1516–1517); d. 21 September 1520', '巴耶济德二世之子；征服叙利亚与埃及（1516—1517年）；卒于1520年9月21日'),
    ('R013008', 'Suleiman I', '苏莱曼一世', 1520, 1566, MO, X, X, 'the Magnificent (Kanuni); d. at Szigetvár (6 September 1566)', '“大帝”（立法者）；卒于锡盖特堡（1566年9月6日）'),
    ('R013009', 'Selim II', '塞利姆二世', 1566, 1574, MO, X, X, 'son of Suleiman I; d. 15 December 1574', '苏莱曼一世之子；卒于1574年12月15日'),
    ('R013010', 'Murad III', '穆拉德三世', 1574, 1595, MO, X, X, 'son of Selim II; d. 16 January 1595', '塞利姆二世之子；卒于1595年1月16日'),
    ('R013011', 'Mehmed III', '穆罕默德三世', 1595, 1603, MO, X, X, 'son of Murad III; d. 22 December 1603', '穆拉德三世之子；卒于1603年12月22日'),
    ('R013012', 'Ahmed I', '艾哈迈德一世', 1603, 1617, MO, X, X, 'son of Mehmed III; d. 22 November 1617', '穆罕默德三世之子；卒于1617年11月22日'),
    ('R013013', 'Mustafa I', '穆斯塔法一世', 1617, 1618, MO, X, X, 'brother of Ahmed I; deposed 26 February 1618', '艾哈迈德一世之弟；1618年2月26日被废'),
    ('R013014', 'Osman II', '奥斯曼二世', 1618, 1622, MO, X, X, 'son of Ahmed I; deposed and murdered by the Janissaries (May 1622)', '艾哈迈德一世之子；为耶尼切里所废并杀（1622年5月）'),
    ('R013015', 'Mustafa I', '穆斯塔法一世', 1622, 1623, MO, X, X, 'restored 20 May 1622; deposed 10 September 1623', '1622年5月20日复位；1623年9月10日被废'),
    ('R013016', 'Murad IV', '穆拉德四世', 1623, 1640, MO, X, X, 'son of Ahmed I, aged eleven; retook Baghdad (1638); d. 8 February 1640', '艾哈迈德一世之子，即位时十一岁；收复巴格达（1638年）；卒于1640年2月8日'),
    ('R013017', 'Ibrahim', '易卜拉欣', 1640, 1648, MO, X, X, 'son of Ahmed I; deposed and executed (August 1648)', '艾哈迈德一世之子；被废并处死（1648年8月）'),
    ('R013018', 'Mehmed IV', '穆罕默德四世', 1648, 1687, MO, X, X, 'son of Ibrahim, aged six; the Köprülü viziers from 1656; deposed 8 November 1687', '易卜拉欣之子，即位时六岁；1656年起柯普吕律家任维齐尔；1687年11月8日被废'),
    ('R013019', 'Suleiman II', '苏莱曼二世', 1687, 1691, MO, X, X, 'son of Ibrahim; d. 22 June 1691', '易卜拉欣之子；卒于1691年6月22日'),
    ('R013020', 'Ahmed II', '艾哈迈德二世', 1691, 1695, MO, X, X, 'son of Ibrahim; d. 6 February 1695', '易卜拉欣之子；卒于1695年2月6日'),
    ('R013021', 'Mustafa II', '穆斯塔法二世', 1695, 1703, MO, X, X, 'son of Mehmed IV; deposed in the Edirne event (22 August 1703)', '穆罕默德四世之子；于埃迪尔内事件中被废（1703年8月22日）'),
    ('R013022', 'Ahmed III', '艾哈迈德三世', 1703, 1730, MO, X, X, 'son of Mehmed IV; deposed in the Patrona Halil revolt (1 October 1730)', '穆罕默德四世之子；于帕特罗纳·哈利勒之乱中被废（1730年10月1日）'),
    ('R013023', 'Mahmud I', '马哈茂德一世', 1730, 1754, MO, X, X, 'son of Mustafa II; d. 13 December 1754', '穆斯塔法二世之子；卒于1754年12月13日'),
    ('R013024', 'Osman III', '奥斯曼三世', 1754, 1757, MO, X, X, 'son of Mustafa II; d. 30 October 1757', '穆斯塔法二世之子；卒于1757年10月30日'),
    ('R013025', 'Mustafa III', '穆斯塔法三世', 1757, 1774, MO, X, X, 'son of Ahmed III; d. 21 January 1774', '艾哈迈德三世之子；卒于1774年1月21日'),
    ('R013026', 'Abdul Hamid I', '阿卜杜勒哈米德一世', 1774, 1789, MO, X, X, 'son of Ahmed III; d. 7 April 1789', '艾哈迈德三世之子；卒于1789年4月7日'),
    ('R013027', 'Selim III', '塞利姆三世', 1789, 1807, MO, X, X, 'son of Mustafa III; deposed by the Janissaries (29 May 1807), killed 1808', '穆斯塔法三世之子；为耶尼切里所废（1807年5月29日），1808年被杀'),
    ('R013028', 'Mustafa IV', '穆斯塔法四世', 1807, 1808, MO, X, X, 'son of Abdul Hamid I; deposed by Alemdar Mustafa Pasha (28 July 1808)', '阿卜杜勒哈米德一世之子；为阿莱姆达尔·穆斯塔法帕夏所废（1808年7月28日）'),
    ('R013029', 'Mahmud II', '马哈茂德二世', 1808, 1839, MO, X, X, 'son of Abdul Hamid I; abolished the Janissaries (1826); d. 1 July 1839', '阿卜杜勒哈米德一世之子；废耶尼切里（1826年）；卒于1839年7月1日'),
    ('R013030', 'Abdul Mejid I', '阿卜杜勒迈吉德一世', 1839, 1861, MO, X, X, 'son of Mahmud II; d. 25 June 1861', '马哈茂德二世之子；卒于1861年6月25日'),
    ('R013031', 'Abdul Aziz', '阿卜杜勒阿齐兹', 1861, 1876, MO, X, X, 'son of Mahmud II; deposed 30 May 1876', '马哈茂德二世之子；1876年5月30日被废'),
    ('R013032', 'Murad V', '穆拉德五世', 1876, 1876, MO, X, X, 'son of Abdul Mejid I; deposed as insane (31 August 1876)', '阿卜杜勒迈吉德一世之子；以精神失常被废（1876年8月31日）'),
    ('R013033', 'Abdul Hamid II', '阿卜杜勒哈米德二世', 1876, 1909, MO, X, X, 'son of Abdul Mejid I; granted the constitution (1876), suspended it (1878), restored it (1908); deposed 27 April 1909', '阿卜杜勒迈吉德一世之子；颁宪（1876年），停宪（1878年），复宪（1908年）；1909年4月27日被废'),
    ('R013034', 'Mehmed V', '穆罕默德五世', 1909, 1918, MO, X, X, 'Reşad, son of Abdul Mejid I; d. 3 July 1918', '雷沙德，阿卜杜勒迈吉德一世之子；卒于1918年7月3日'),
    ('R013035', 'Mehmed VI', '穆罕默德六世', 1918, 1922, MO, X, X, 'Vahideddin, son of Abdul Mejid I; the sultanate abolished 1 November 1922; left Istanbul 17 November 1922', '瓦希德丁，阿卜杜勒迈吉德一世之子；1922年11月1日苏丹制被废；1922年11月17日离伊斯坦布尔'),
    (None, 'Kösem Sultan', '柯塞姆苏丹', 1623, 1632, RG, X, X, 'valide sultan, regent (naib-i saltanat) for her son Murad IV until he took power (1632)', '太后，为其子穆拉德四世摄政，至其亲政（1632年）', '', REGN),
    (None, 'Kösem Sultan', '柯塞姆苏丹', 1648, 1651, RG, X, X, 'grandmother of Mehmed IV, regent again until her murder (2 September 1651)', '穆罕默德四世之祖母，再度摄政至遇害（1651年9月2日）', '', REGN),
    (None, 'Turhan Sultan', '图尔汗苏丹', 1651, 1656, RG, X, X, 'valide sultan, mother of Mehmed IV, regent until Köprülü Mehmed Pasha\'s appointment (1656)', '太后，穆罕默德四世之母，摄政至柯普吕律·穆罕默德帕夏受任（1656年）', 'disputed', REGN)],
   OSRC, title=SUL)
# heads of government under the constitution (A.3; D1 a): 1876–1878 and 1908–1922
LGV = ('enwiki "List of Ottoman grand viziers"', '英文维基“奥斯曼大维齐尔列表”')
GVS = [('Midhat Pasha', '米德哈特帕夏', 1876, 1877, '19 December 1876 – 5 February 1877; author of the constitution, dismissed and exiled', '1876年12月19日—1877年2月5日；宪法起草者，被免并流放'),
       ('İbrahim Edhem Pasha', '易卜拉欣·埃德海姆帕夏', 1877, 1878, '5 February 1877 – 11 January 1878', '1877年2月5日—1878年1月11日'),
       ('Ahmed Hamdi Pasha', '艾哈迈德·哈姆迪帕夏', 1878, 1878, '11 January – 4 February 1878', '1878年1月11日—2月4日'),
       ('Ahmed Vefik Pasha', '艾哈迈德·韦菲克帕夏', 1878, 1878, 'prime minister from 4 February 1878 (to 18 April); the parliament prorogued on 14 February', '1878年2月4日起任首相（至4月18日）；议会于2月14日休会'),
       ('Mehmed Said Pasha', '穆罕默德·赛义德帕夏', 1908, 1908, 'Küçük Said, 22 July – 6 August 1908, his seventh term', '小赛义德，1908年7月22日—8月6日，第七任'),
       ('Kâmil Pasha', '卡米勒帕夏', 1908, 1909, 'Kıbrıslı Mehmed Kâmil, 5 August 1908 – 14 February 1909', '塞浦路斯人穆罕默德·卡米勒，1908年8月5日—1909年2月14日'),
       ('Hüseyin Hilmi Pasha', '侯赛因·希勒米帕夏', 1909, 1909, '14 February – 14 April 1909, deposed in the counter-coup', '1909年2月14日—4月14日，于反政变中去职'),
       ('Ahmed Tevfik Pasha', '艾哈迈德·特夫菲克帕夏', 1909, 1909, '14 April – 5 May 1909', '1909年4月14日—5月5日'),
       ('Hüseyin Hilmi Pasha', '侯赛因·希勒米帕夏', 1909, 1910, '5 May 1909 – 12 January 1910', '1909年5月5日—1910年1月12日'),
       ('İbrahim Hakkı Pasha', '易卜拉欣·哈克帕夏', 1910, 1911, '12 January 1910 – 30 September 1911', '1910年1月12日—1911年9月30日'),
       ('Mehmed Said Pasha', '穆罕默德·赛义德帕夏', 1911, 1912, '30 September 1911 – 22 July 1912, his eighth and ninth terms', '1911年9月30日—1912年7月22日，第八、九任'),
       ('Ahmed Muhtar Pasha', '艾哈迈德·穆赫塔尔帕夏', 1912, 1912, 'Gazi Ahmed Muhtar, 22 July – 29 October 1912', '加齐·艾哈迈德·穆赫塔尔，1912年7月22日—10月29日'),
       ('Kâmil Pasha', '卡米勒帕夏', 1912, 1913, '29 October 1912 – 23 January 1913, overthrown by the raid on the Sublime Porte', '1912年10月29日—1913年1月23日，为突袭高门所推翻'),
       ('Mahmud Şevket Pasha', '马哈茂德·谢夫凯特帕夏', 1913, 1913, '23 January – 11 June 1913, assassinated', '1913年1月23日—6月11日，遇刺'),
       ('Said Halim Pasha', '赛义德·哈利姆帕夏', 1913, 1917, '12 June 1913 – 3 February 1917', '1913年6月12日—1917年2月3日'),
       ('Talât Pasha', '塔拉特帕夏', 1917, 1918, 'Mehmed Talât, 4 February 1917 – 8 October 1918', '穆罕默德·塔拉特，1917年2月4日—1918年10月8日'),
       ('Ahmed İzzet Pasha', '艾哈迈德·伊泽特帕夏', 1918, 1918, '14 October – 11 November 1918; signed the armistice', '1918年10月14日—11月11日；签停战协定'),
       ('Ahmed Tevfik Pasha', '艾哈迈德·特夫菲克帕夏', 1918, 1919, '11 November 1918 – 3 March 1919', '1918年11月11日—1919年3月3日'),
       ('Damat Ferid Pasha', '达马特·费里德帕夏', 1919, 1919, '4 March – 30 September 1919', '1919年3月4日—9月30日'),
       ('Ali Rıza Pasha', '阿里·勒扎帕夏', 1919, 1920, '2 October 1919 – 3 March 1920', '1919年10月2日—1920年3月3日'),
       ('Salih Hulusi Pasha', '萨利赫·胡卢西帕夏', 1920, 1920, '8 March – 2 April 1920', '1920年3月8日—4月2日'),
       ('Damat Ferid Pasha', '达马特·费里德帕夏', 1920, 1920, '5 April – 21 October 1920; his government signed Sèvres', '1920年4月5日—10月21日；其政府签色佛尔条约'),
       ('Ahmed Tevfik Pasha', '艾哈迈德·特夫菲克帕夏', 1920, 1922, '21 October 1920 – 4 November 1922, the last grand vizier', '1920年10月21日—1922年11月4日，末任大维齐尔')]
for en, zh, s, e, xe, xz in GVS:
    R(OTT, None, en, zh, s, e, GV, HG, lst=LGV, x_en=xe, x_zh=xz, src=W)

# --- Khaza'il (P00818; D5 a): rows after 1641 deleted
LKZ = ('enwiki "Kingdom of Khaza\'il" (after Longrigg)', '英文维基“哈扎伊勒王国”（据朗里格）')
RR(KHZ, LKZ, [
    ('R015724', 'Nasir bin Muhanna', '纳西尔·本·穆汉纳', 1604, 1622, MO, X, C_, 'Mir Nasir, "king" from Najaf to Fallujah in 1604 (Longrigg); end of rule undated', '米尔·纳西尔，1604年为纳杰夫至费卢杰之“王”（朗里格）；统治终止年代不详', 'disputed'),
    ('R015725', 'Muhanna ibn Ali', '穆汉纳·本·阿里', 1622, 1641, MO, C_, X, 'appointed khan of the Middle Euphrates by Abbas I; fled to Persia after the Ottoman campaign (1641), given Zeydan by Shah Safi', '阿拔斯一世封为幼发拉底河中游之汗；奥斯曼征讨后奔波斯（1641年），萨菲沙授以泽丹', 'disputed', KHAN)],
   KSRC)
for rid in ('R015726', 'R015727'):
    d.delete_ruler(rid, reason='D5 a: outside the span 1604–1641; Salman\'s war (1700–1702) and the nineteenth-century shaykhs recorded with the later Khaza\'il (record)', source=KSRC); USED.add(rid)

# --- Bani Khalid (P00846)
LBK = ('enwiki "Bani Khalid Emirate" (list of emirs, after Ibn Agil)', '英文维基“巴尼哈立德酋长国”（埃米尔列表，据伊本·阿吉勒）')
RR(BKH, LBK, [
    ('R016050', 'Barrak ibn Ghurayr', '巴拉克·本·古莱伊尔', 1669, 1682, MO, C_, X, 'of the Al Humaid; expelled the Ottomans (1670), capital al-Mubarraz', '胡麦德家；逐奥斯曼人（1670年），都穆巴拉兹'),
    ('R016051', 'Muhammad bin Ghurair', '穆罕默德·本·古莱尔', 1682, 1691, MO, X, X, 'brother of Barrak', '巴拉克之弟'),
    ('R016052', 'Sa\'dun bin Muhammad', '萨敦·本·穆罕默德', 1691, 1722, MO, X, X, 'son of Muhammad', '穆罕默德之子'),
    ('R016053', 'Ali bin Muhammad', '阿里·本·穆罕默德', 1722, 1736, MO, X, X, 'brother of Sa\'dun', '萨敦之弟'),
    ('R016054', 'Sulayman bin Muhammad', '苏莱曼·本·穆罕默德', 1736, 1752, MO, X, X, 'brother of Ali; ordered Uyayna to expel Ibn Abd al-Wahhab', '阿里之弟；令欧耶纳逐伊本·阿卜杜勒·瓦哈卜'),
    ('R016055', 'Urayar bin Dajeen', '乌赖亚尔·本·达金', 1752, 1774, MO, X, X, 'grandson of Sa\'dun; d. 1774 campaigning against Diriyah', '萨敦之孙；1774年征迪里耶时卒'),
    ('R016056', 'Bateen bin Urayar', '巴廷·本·乌赖亚尔', 1774, 1775, MO, X, X, 'son of Urayar', '乌赖亚尔之子'),
    ('R016057', 'Dajeen bin Urayar', '达金·本·乌赖亚尔', 1775, 1775, MO, X, X, 'son of Urayar', '乌赖亚尔之子'),
    ('R016058', 'Sa\'dun bin Urayar', '萨敦·本·乌赖亚尔', 1775, 1786, MO, X, X, 'son of Urayar; deposed by his brothers', '乌赖亚尔之子；为诸弟所废'),
    ('R016059', 'Duwaihis bin Urayar', '杜韦希斯·本·乌赖亚尔', 1786, 1793, MO, X, X, 'son of Urayar; an older version of the list gives Abdul Mohsen bin Sardah 1786–1791 and Zaid 1789–1793', '乌赖亚尔之子；列表旧版作阿卜杜勒·穆赫辛·本·萨尔达1786—1791年、扎伊德1789—1793年', 'disputed'),
    ('R016060', 'Zaid bin Urayar', '扎伊德·本·乌赖亚尔', 1793, 1794, MO, X, X, 'son of Urayar; deposed when the Saudis took al-Hasa', '乌赖亚尔之子；沙特取哈萨时被废', 'disputed'),
    ('R016061', 'Barak bin Abdul Mohsen', '巴拉克·本·阿卜杜勒·穆赫辛', 1794, 1796, MO, X, X, 'of the Al Sardah branch of the Al Humaid, set up as emir under the Saudis (the list: 1793–1796), revolted and was defeated (1796)', '胡麦德家萨尔达支，于沙特之下立为埃米尔（列表：1793—1796年），后叛而败（1796年）', 'disputed')],
   BSRC)
assert {r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED} == set(), \
    ('unchecked legacy ruler rows left', sorted(r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED))

# --- Bahdinan (D3 a): arwiki list (AH years converted; reigns before 1726 as given), enwiki for 1726–1833
LBA = ('arwiki "بهدينان" (list of the emirs after hukam.net, AH years converted) and enwiki "Bahdinan"', '阿拉伯文维基“بهدينان”（诸埃米尔列表，据hukam.net，伊斯兰历换算）与英文维基“巴赫迪南”')
BAHR = [
    ('Baha al-Din', '巴哈丁', 1445, 1460, 'Baha al-Din b. Khalil, the eponym (849–865 AH)', '巴哈丁·本·哈利勒，同名始祖（伊斯兰历849—865年）', MIR),
    ('Zayn al-Din', '宰因丁', 1460, 1466, 'son of Baha al-Din (865–871 AH)', '巴哈丁之子（伊斯兰历865—871年）', MIR),
    ('Nur al-Din', '努尔丁', 1466, 1479, 'son of Baha al-Din (871–884 AH)', '巴哈丁之子（伊斯兰历871—884年）', MIR),
    ('Muhammad', '穆罕默德', 1479, 1488, 'son of Baha al-Din (884–894 AH)', '巴哈丁之子（伊斯兰历884—894年）', MIR),
    ('Sayf al-Din', '赛福丁', 1488, 1495, 'son of Muhammad (894–901 AH)', '穆罕默德之子（伊斯兰历894—901年）', MIR),
    ('Baha al-Din II', '巴哈丁二世', 1495, 1500, 'son of Muhammad (901–906 AH)', '穆罕默德之子（伊斯兰历901—906年）', MIR),
    ('Hasan', '哈桑', 1500, 1533, 'son of Sayf al-Din; client of Ismail I, took Duhok and the Sindi lands (906–940 AH)', '赛福丁之子；伊斯玛仪一世之附庸，取杜霍克与辛迪之地（伊斯兰历906—940年）', MIR),
    ('Husayn', '侯赛因', 1533, 1576, 'al-Wali, son of Hasan; client of Suleiman I (940–984 AH)', '“圣者”，哈桑之子；苏莱曼一世之附庸（伊斯兰历940—984年）', MIR),
    ('Qubad I', '古巴德一世', 1576, 1576, 'son of Husayn, killed by the Muzuri (984 AH)', '侯赛因之子，为穆祖里部所杀（伊斯兰历984年）', MIR),
    ('Sulayman', '苏莱曼', 1576, 1576, 'son of Mubarak b. Sayf al-Din (984 AH)', '赛福丁之孙、穆巴拉克之子（伊斯兰历984年）', MIR),
    ('Bayram', '巴伊拉姆', 1576, 1585, 'son of Husayn (984–993 AH)', '侯赛因之子（伊斯兰历984—993年）', MIR),
    ('Saydi Khan', '赛迪汗', 1585, 1629, 'son of Qubad I, reinstalled with Ottoman help (993–1039 AH)', '古巴德一世之子，借奥斯曼之助复位（伊斯兰历993—1039年）', MIR),
    ('Yusuf I', '优素福一世', 1629, 1631, 'son of Bayram (1039–1041 AH)', '巴伊拉姆之子（伊斯兰历1039—1041年）', MIR),
    ('Said I', '赛义德一世', 1631, 1631, 'son of Saydi (1041 AH)', '赛迪之子（伊斯兰历1041年）', MIR),
    ('Yusuf II', '优素福二世', 1631, 1638, 'son of Said I (1041–1048 AH)', '赛义德一世之子（伊斯兰历1041—1048年）', MIR),
    ('Qubad II', '古巴德二世', 1638, 1640, 'son of Said I (1048–1050 AH)', '赛义德一世之子（伊斯兰历1048—1050年）', MIR),
    ('Murad I', '穆拉德一世', 1640, 1661, 'son of Yusuf I (1050–1072 AH)', '优素福一世之子（伊斯兰历1050—1072年）', MIR),
    ('Qubad III', '古巴德三世', 1661, 1679, 'son of Said I (1072–1090 AH)', '赛义德一世之子（伊斯兰历1072—1090年）', MIR),
    ('Bahram I', '巴赫拉姆一世', 1679, 1682, 'son of Yusuf II (1090–1093 AH)', '优素福二世之子（伊斯兰历1090—1093年）', MIR),
    ('Said II', '赛义德二世', 1682, 1699, 'son of Yusuf II (1093–1111 AH)', '优素福二世之子（伊斯兰历1093—1111年）', MIR),
    ('Uthman', '奥斯曼', 1699, 1700, 'son of Yusuf II (1111–1112 AH)', '优素福二世之子（伊斯兰历1111—1112年）', MIR),
    ('Qubad IV', '古巴德四世', 1700, 1701, 'son of Said II (1112–1113 AH)', '赛义德二世之子（伊斯兰历1112—1113年）', MIR),
    ('Zubayr I', '祖拜尔一世', 1701, 1726, 'son of Said II; the list ends his reign in 1126 AH (1714), enwiki has Bahram from 1726', '赛义德二世之子；列表作伊斯兰历1126年（1714年）终，英文维基作巴赫拉姆1726年起', MIR, 'disputed'),
    ('Bahram Pasha', '巴赫拉姆帕夏', 1726, 1767, 'the Great, son of Zubayr I; the emirate at its peak (enwiki; the list: 1126–1182 AH, 1714–1768)', '“大巴赫拉姆”，祖拜尔一世之子；酋长国之鼎盛（英文维基；列表：伊斯兰历1126—1182年，1714—1768年）', PASHA),
    ('Ismail Pasha', '伊斯玛仪帕夏', 1767, 1797, 'son of Bahram; fought his brothers at Zakho and Akre (enwiki)', '巴赫拉姆之子；与据扎胡与阿克雷之诸弟交战（英文维基）', PASHA),
    ('Muhammad Tayyar Pasha', '穆罕默德·塔亚尔帕夏', 1797, 1799, 'son of Ismail (1213–1214 AH)', '伊斯玛仪之子（伊斯兰历1213—1214年）', PASHA),
    ('Murad Khan', '穆拉德汗', 1799, 1803, 'son of Ismail (1214–1218 AH); deposed by his cousin Qubad with the Baban pasha\'s help (enwiki)', '伊斯玛仪之子（伊斯兰历1214—1218年）；为其堂兄弟古巴德借巴班帕夏之助所废（英文维基）', PASHA),
    ('Qubad Pasha', '古巴德帕夏', 1803, 1804, 'son of Husayn b. Bahram; overthrown by the Muzuri (1804, enwiki)', '巴赫拉姆之孙、侯赛因之子；为穆祖里部所推翻（1804年，英文维基）', PASHA),
    ('Ahmad Pasha', '艾哈迈德帕夏', 1804, 1804, 'brother of Qubad (1219 AH)', '古巴德之弟（伊斯兰历1219年）', PASHA),
    ('Adil Pasha', '阿迪勒帕夏', 1804, 1808, 'son of Ismail, affirmed by the Jalili pasha of Mosul; d. 1808 (enwiki)', '伊斯玛仪之子，获摩苏尔贾利利家帕夏确认；卒于1808年（英文维基）', PASHA),
    ('Zubayr Pasha', '祖拜尔帕夏', 1808, 1824, 'brother of Adil (enwiki; the list 1222–1240 AH)', '阿迪勒之弟（英文维基；列表伊斯兰历1222—1240年）', PASHA),
    ('Muhammad Said Pasha', '穆罕默德·赛义德帕夏', 1824, 1833, 'son of Muhammad Tayyar; deposed by Mir Muhammad of Soran (1833); the list continues with Musa (1834–1839) and Ismail II (1839–1842) under Mosul', '穆罕默德·塔亚尔之子；为索兰之米尔·穆罕默德所废（1833年）；列表续以摩苏尔节制下之穆萨（1834—1839年）与伊斯玛仪二世（1839—1842年）', PASHA)]
for i, r in enumerate(BAHR):
    en, zh, s, e, xe, xz, ti = r[:7]
    cert = r[7] if len(r) > 7 else ('disputed' if s < 1726 else 'probable')
    R(BAH, None, en, zh, s, e, ti, MO, sp=(C_ if i == 0 else X), ep=X, cert=cert, lst=LBA, x_en=xe, x_zh=xz, src=BASRC)

# --- Baban (D6 a): enwiki and ruwiki lists
LBB = ('enwiki "Baban" (list of emirs) and ruwiki "Бабан (княжество)"', '英文维基“巴班”（埃米尔列表）与俄文维基“Бабан (княжество)”')
BABR = [('Faqi Ahmad', '法基·艾哈迈德', 1649, 1670, 'Ahmad Faqih of Pishdar, the founder in tradition; the earlier Pir Budaq and Baba Sulaiman are undated', '皮什达尔之艾哈迈德·法基赫，传统所称创始者；更早之皮尔·布达克与巴巴·苏莱曼无纪年', 'title.beg', 'disputed'),
        ('Sulaiman Baba', '苏莱曼·巴巴', 1670, 1703, 'Sulaiman Beg; the Ottoman recognition of the hereditary right (1678, Rich)', '苏莱曼·贝格；奥斯曼承认其世袭权（1678年，里奇）', 'title.beg', 'disputed'),
        ('Khana Muhammad Pasha', '哈纳·穆罕默德帕夏', 1721, 1731, 'the list has no prince for 1703–1721', '列表1703—1721年无亲王', PASHA, 'disputed'),
        ('Khalid Pasha', '哈立德帕夏', 1732, 1742, 'Nawaub Khalid Pasha (list)', '纳瓦卜·哈立德帕夏（列表）', PASHA, ''),
        ('Salim Pasha', '萨利姆帕夏', 1742, 1754, 'Nawaub Salim Pasha (list)', '纳瓦卜·萨利姆帕夏（列表）', PASHA, ''),
        ('Sulaiman Pasha', '苏莱曼帕夏', 1754, 1765, 'Nawaub Sulaiman Pasha (list)', '纳瓦卜·苏莱曼帕夏（列表）', PASHA, ''),
        ('Muhammad Pasha', '穆罕默德帕夏', 1765, 1775, 'list', '列表', PASHA, ''),
        ('Abdullah Pasha', '阿卜杜拉帕夏', 1775, 1777, 'list', '列表', PASHA, ''),
        ('Ahmad Pasha', '艾哈迈德帕夏', 1777, 1780, 'list', '列表', PASHA, ''),
        ('Mahmud Pasha', '马哈茂德帕夏', 1780, 1782, 'list', '列表', PASHA, ''),
        ('Ibrahim Pasha', '易卜拉欣帕夏', 1782, 1803, 'built Sulaymaniyah (1784), named after his grandfather Sulaiman; d. 1806', '建苏莱曼尼亚（1784年），以其祖父苏莱曼命名；卒于1806年', PASHA, ''),
        ('Abdulrahman Pasha', '阿卜杜勒拉赫曼帕夏', 1803, 1813, 'marched on Baghdad with 10,000 men (1810)', '率万人进军巴格达（1810年）', PASHA, ''),
        ('Mahmud Pasha', '马哈茂德帕夏', 1813, 1834, 'son of Abdulrahman; host of Claudius Rich (1820)', '阿卜杜勒拉赫曼之子；接待克劳迪乌斯·里奇（1820年）', PASHA, ''),
        ('Sulaiman Pasha', '苏莱曼帕夏', 1834, 1838, 'son of Abdulrahman', '阿卜杜勒拉赫曼之子', PASHA, ''),
        ('Ahmad Pasha', '艾哈迈德帕夏', 1838, 1847, 'son of Sulaiman; defeated near Koy Sanjaq (1847)', '苏莱曼之子；于科伊桑贾克附近战败（1847年）', PASHA, ''),
        ('Abdullah Pasha', '阿卜杜拉帕夏', 1847, 1850, 'the last Baban mir, deposed in 1850 (Historical Dictionary of the Kurds)', '末代巴班米尔，1850年被废（《库尔德人历史辞典》）', PASHA, '')]
for i, (en, zh, s, e, xe, xz, ti, ce) in enumerate(BABR):
    R(BAB, None, en, zh, s, e, ti, MO, sp=(C_ if i == 0 else X), cert=(ce or 'probable'), lst=LBB, x_en=xe, x_zh=xz, src=BBSRC)

# --- Soran
R(SOR, None, 'Mir Muhammad', '米尔·穆罕默德', 1813, 1836, MIR, MO, lst=('enwiki "Soran Emirate", "Mir Muhammad of Rawanduz"', '英文维基“索兰酋长国”“拉万杜兹之米尔·穆罕默德”'),
  x_en='Mir-i Kor, son of Mustafa Beg; styled Muhammad Pasha; submitted to Reşid Mehmed Pasha (1836) and disappeared on his way back from Istanbul (1837/38)',
  x_zh='米尔·科尔，穆斯塔法·贝格之子；称穆罕默德帕夏；向雷希德·穆罕默德帕夏臣服（1836年），自伊斯坦布尔归途中失踪（1837/38年）', src=SOSRC)

# --- Mamluk Iraq (D4 a)
LMI = ('enwiki "Mamluk dynasty of Iraq", "List of Ottoman governors of Baghdad" and ruwiki "Мамлюкское правление в Ираке"', '英文维基“伊拉克马穆鲁克王朝”“奥斯曼巴格达总督列表”与俄文维基“Мамлюкское правление в Ираке”')
RR(MAM, LMI, [
    (None, 'Sulayman Abu Layla Pasha', '苏莱曼·阿布·莱拉帕夏', 1749, 1762, MO, X, X, 'son-in-law of Ahmad Pasha, governor of Basra; recognised as pasha of Baghdad by 1750', '艾哈迈德帕夏之婿，巴士拉总督；至1750年被承认为巴格达帕夏'),
    (None, 'Omar Pasha', '奥马尔帕夏', 1762, 1776, MO, X, X, 'son-in-law of Ahmad Pasha; replaced by the Porte with an outsider (1776)', '艾哈迈德帕夏之婿；为奥斯曼朝廷以外人代之（1776年）'),
    (None, 'Sulayman the Great', '大苏莱曼', 1780, 1802, MO, X, X, 'Büyük Süleyman, mamluk of Omar; returned from captivity at Shiraz (1779) and took the three pashaliks (1780); d. 1802', '大苏莱曼，奥马尔之马穆鲁克；自设拉子之囚归来（1779年），取三帕夏辖区（1780年）；卒于1802年'),
    (None, 'Ali Pasha', '阿里帕夏', 1802, 1807, MO, X, X, 'the kahya, won the struggle after Sulayman\'s death; assassinated (1807)', '总管，于苏莱曼卒后之争中胜出；遇刺（1807年）'),
    (None, 'Sulayman the Little', '小苏莱曼', 1807, 1810, MO, X, X, 'nephew of Ali, son of Sulayman the Great; deposed and killed by the sultan\'s troops (1810)', '阿里之侄，大苏莱曼之子；为苏丹之军所废并杀（1810年）'),
    (None, 'Abdullah Pasha', '阿卜杜拉帕夏', 1810, 1813, MO, X, X, 'Tütüncü Abdullah, a mamluk of the household, pasha after Sulayman the Little (not in the enwiki list, which leaves 1810–1813 empty)', '烟草商阿卜杜拉，家族之马穆鲁克，继小苏莱曼为帕夏（英文维基列表1810—1813年空缺）', 'disputed'),
    (None, 'Said Pasha', '赛义德帕夏', 1813, 1816, MO, X, X, 'son of Sulayman the Great (ruwiki 1812–1817)', '大苏莱曼之子（俄文维基1812—1817年）'),
    (None, 'Dawud Pasha', '达乌德帕夏', 1816, 1831, MO, X, X, 'son-in-law of Sulayman the Little; the Porte reluctantly recognised him; surrendered to Ali Rıza Pasha (1831), d. at Medina 1851', '小苏莱曼之婿；奥斯曼朝廷勉强承认之；向阿里·勒扎帕夏投降（1831年），1851年卒于麦地那')],
   MSRC, title=PASHA)

# --- Zahir al-Umar
R(ZAH, None, 'Zahir al-Umar', '查希尔·欧麦尔', 1730, 1775, SHK, MO, lst=('enwiki "Daher al-Umar"', '英文维基“查希尔·欧麦尔”'),
  x_en='paramount shaykh of the Zayadina (b. 1689/90); "Shaykh of Acre, Emir of Nazareth, Tiberias and Safed and Shaykh of all Galilee" (1768); killed at Acre (21 or 22 August 1775)',
  x_zh='宰亚迪纳家族大谢赫（生于1689/90年）；“阿卡谢赫，拿撒勒、提比里亚与萨费德埃米尔，全加利利谢赫”（1768年）；死于阿卡（1775年8月21或22日）', src=ZSRC)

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
def S(pid, govs, caps, rel, lang, eth):
    s_, e_ = whole(pid)
    for i, g_ in enumerate(govs):
        att_rng(pid, 'government_type', g_[0], '', g_[3] or s_, g_[4] or e_, 'true' if i == 0 else 'false', g_[1], g_[2])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4], r[5]) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, role, a, b, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
SUN = ('rel.sunni_islam', 'Sunni Islam (Hanafi), the religion of the dynasty; the sultans claimed the caliphate from 1517', '逊尼派伊斯兰教（哈乃斐派），王朝之宗教；1517年起诸苏丹称哈里发')
S(OTT, [(ABS, 'Rule of the bey and, from Murad I, the sultan, through the household, the Janissaries, the timar holders and the grand vizier', '贝伊及穆拉德一世起之苏丹，经内廷、耶尼切里、蒂马尔持有者与大维齐尔统治', 1299, 1876),
        ('gov.mon.constitutional', 'The constitution of 1876 with the General Assembly and the grand vizier\'s cabinet', '1876年宪法，有大议会与大维齐尔内阁', 1876, 1878),
        (ABS, 'Abdul Hamid II\'s personal rule with the constitution suspended', '宪法停止下阿卜杜勒哈米德二世之亲政', 1878, 1908),
        ('gov.mon.constitutional', 'The restored constitution (1908, amended 1909) with the parliament and responsible cabinets; Unionist dominance from 1913', '恢复之宪法（1908年，1909年修订），有议会与责任内阁；1913年起联合派主导', 1908, 1922)],
  [('place.sogut', 1299, 1326, 'Söğüt (tradition)', '瑟于特（传统）', 'seat', 'disputed'), ('place.bursa', 1326, 1365, 'Bursa', '布尔萨'),
   ('place.edirne', 1365, 1453, 'Edirne (Adrianople), from the 1360s', '埃迪尔内（亚得里亚堡），1360年代起', 'seat', 'disputed'), ('place.constantinople', 1453, 1922, 'Constantinople (Istanbul)', '君士坦丁堡（伊斯坦布尔）')],
  [SUN], [('lang.ottoman_turkish', 'Ottoman Turkish, of the court, chancery and army', '奥斯曼土耳其语，宫廷、文书与军队之语言')],
  [('eth.turkish', 'The house of Osman, of the Kayı Oghuz in tradition', '奥斯曼家族，传统称出自乌古斯卡伊部')])
S(KHZ, [('gov.confed.tribal', 'Rule of the Khaza\'il shaykhs over their tribes and the Middle Euphrates villages', '哈扎伊勒诸谢赫对其部落与幼发拉底河中游诸村之统治', 0, 0)],
  [('place.karbala', 1604, 1622, 'Karbala, the centre of Nasir\'s range', '卡尔巴拉，纳西尔游牧之中心', 'seat', 'disputed'), ('place.samawah', 1622, 1641, 'Samawah, Muhanna\'s headquarters', '萨马沃，穆汉纳之驻地')],
  [('rel.shia_islam', 'Twelver Shiism of the tribe', '该部所奉之十二伊玛目什叶派')], [('lang.arabic', 'Arabic', '阿拉伯语')], [('eth.arab', 'The Khaza\'il (Banu Khuza\'a)', '哈扎伊勒部（胡扎阿部）')])
d.delete_term('places', 'place.al_diwaniyah', reason='left unused after the Khaza\'il capitals were dated (Karbala, Samawah; V12)', source=W)
S(BKH, [('gov.confed.tribal', 'Rule of the Al Humaid emirs over the Bani Khalid and the oases of al-Hasa and al-Qatif', '胡麦德家诸埃米尔对巴尼哈立德部与哈萨、盖蒂夫诸绿洲之统治', 0, 0)],
  [('place.mubarraz', 0, 0, 'Al-Mubarraz in al-Hasa', '哈萨之穆巴拉兹')],
  [('rel.sunni_islam', 'Sunni Islam of the Al Humaid; many settled subjects of al-Hasa were Shia', '胡麦德家奉逊尼派；哈萨定居臣民多奉什叶派')], [('lang.arabic', 'Arabic', '阿拉伯语')],
  [('eth.arab', 'The Bani Khalid (Al Humaid)', '巴尼哈立德部（胡麦德家）')])
KG = ('Hereditary rule of the emir, chosen within the house, over the Kurdish tribes, under Ottoman (and at times Safavid) suzerainty', '于本家中择立之埃米尔对库尔德诸部之世袭统治，属奥斯曼（时属萨非）宗主')
KSU = ('rel.sunni_islam', 'Sunni Islam (Shafi\'i) of the emirs', '诸埃米尔所奉之逊尼派伊斯兰教（沙斐仪派）')
S(BAH, [(ABS, KG[0], KG[1], 0, 0)], [('place.amadiya', 0, 0, 'Amadiya', '阿马迪耶')], [KSU, ('rel.yazidism', 'Yazidism of many subjects (the dynasty\'s Yazidi origin in tradition)', '众多臣民所奉之雅兹迪教（传统称王朝出自雅兹迪）', 'disputed')],
  [('lang.kurdish', 'Kurdish (Kurmanji, the Bahdini dialect)', '库尔德语（库尔曼吉语巴赫迪尼方言）'), ('lang.persian', 'Persian, of the chancery', '波斯语，文书之语言')],
  [('eth.kurdish', 'The emirs of Amadiya, of Abbasid descent in their own tradition', '阿马迪耶诸埃米尔，自称阿拔斯后裔')])
S(BAB, [(ABS, KG[0], KG[1], 0, 0)], [('place.qala_chwalan', 1649, 1784, 'Qala Chwalan', '卡拉丘兰'), ('place.sulaymaniyah', 1784, 1850, 'Sulaymaniyah', '苏莱曼尼亚')], [KSU],
  [('lang.kurdish', 'Kurdish (Sorani, fostered as a literary language)', '库尔德语（索拉尼语，被扶植为文学语言）')], [('eth.kurdish', 'The Baban house', '巴班家族')])
S(SOR, [(ABS, 'Personal rule of the mir with a paid tribal army, under nominal Ottoman suzerainty', '米尔以领饷部落军行个人统治，名义上属奥斯曼宗主', 0, 0)], [('place.rawanduz', 0, 0, 'Rawanduz', '拉万杜兹')], [KSU],
  [('lang.kurdish', 'Kurdish (Sorani)', '库尔德语（索拉尼语）')], [('eth.kurdish', 'The Soran house of Rawanduz', '拉万杜兹之索兰家族')])
S(MAM, [(ABS, 'Rule of the pasha chosen by the Georgian mamluk household and confirmed by the Porte', '由格鲁吉亚马穆鲁克家族择立、奥斯曼朝廷确认之帕夏统治', 0, 0)], [('place.baghdad', 0, 0, 'Baghdad', '巴格达')],
  [('rel.sunni_islam', 'Sunni Islam (Hanafi) of the pashas; Shia majority in the south', '诸帕夏所奉之逊尼派伊斯兰教（哈乃斐派）；南部什叶派居多')],
  [('lang.ottoman_turkish', 'Ottoman Turkish, of the administration', '奥斯曼土耳其语，行政之语言'), ('lang.arabic', 'Arabic, of the subjects', '阿拉伯语，臣民之语言')],
  [('eth.georgian', 'The Georgian (and Circassian) mamluks', '格鲁吉亚（与切尔克斯）马穆鲁克')])
S(ZAH, [(ABS, 'Rule of the paramount shaykh with his sons and his Maghribi and Bedouin troops, as tax farmer of the governors of Sidon', '大谢赫偕其诸子与马格里布及贝都因部队，以西顿总督包税人之身份统治', 0, 0)],
  [('place.tiberias', 1730, 1750, 'Tiberias', '提比里亚'), ('place.acre', 1750, 1775, 'Acre', '阿卡')], [('rel.sunni_islam', 'Sunni Islam of the Zayadina; Christian and Jewish settlers welcomed', '宰亚迪纳家族奉逊尼派；欢迎基督徒与犹太移民')],
  [('lang.arabic', 'Arabic', '阿拉伯语')], [('eth.arab', 'The Zayadina, of Bedouin origin', '宰亚迪纳家族，出自贝都因')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; the Ottoman lands had perhaps 20–30 million people in the sixteenth to nineteenth centuries; Iraq about one million about 1800; the '
        'emirates from travellers\' figures).',
        '人口：估计（数量级；十六至十九世纪奥斯曼之地或有二千至三千万人；约1800年伊拉克约一百万人；诸酋长国据旅行者所记）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
NOP = ('(no Cliopatria polygon)', '（Cliopatria无多边形）')
MEAS = {
    OTT: [G(30.6, 1340, 0.4, 'Ottoman Empire', '1333–1343'), G(403.2, 1398, 3, 'Ottoman Empire', '1395–1401'), G(421.6, 1410, 2.8, 'Ottoman Empire', '1407–1414', 'The whole land of the contending princes.', '诸争位王子所据之全部土地。'),
          G(562.3, 1445, 4, 'Ottoman Empire', '1440–1449'), G(4254.5, 1590, 25, 'Ottoman Empire', '1588–1594', 'The rubric\'s anchor line uses 5.2 million km² (1683, enwiki); both are band A.', '评分细则锚定条目用五百二十万平方公里（1683年，英文维基）；二者皆为A档。'),
          G(3510.3, 1690, 24, 'Ottoman Empire', '1687–1690'), G(2878.4, 1755, 24.5, 'Ottoman Empire', '1752–1756'), G(2177.5, 1815, 23.5, 'Ottoman Empire', '1815–1819'),
          G(2106.9, 1860, 30, 'Ottoman Empire', '1859–1865', 'Egypt and the Danubian principalities not counted.', '不计埃及与多瑙河诸公国。', 'disputed'), G(2302.8, 1877, 29, 'Ottoman Empire', '1877–1879'),
          G(2181.5, 1895, 22, 'Ottoman Empire', '1895–1899'), G(1929.8, 1914, 21, 'Ottoman Empire', '1913–1914'), G(650.3, 1920, 13, 'Ottoman Empire', '1920–1921', 'Probably larger than the land the Istanbul government held.', '或大于伊斯坦布尔政府实际所据之地。', 'disputed')],
    KHZ: [E(30, 1625, 0.11, 'the Middle Euphrates from Hit to Nasiriyah and its desert margins ' + NOP[0] + '.', '希特至纳西里耶之幼发拉底河中游及其沙漠边缘' + NOP[1] + '。')],
    BKH: [E(50, 1700, 0.13, 'al-Hasa, al-Qatif and the desert of eastern Arabia ' + NOP[0] + '.', '哈萨、盖蒂夫与东阿拉伯沙漠' + NOP[1] + '。'),
          E(60, 1750, 0.16, 'al-Hasa and al-Qatif with influence over the Najdi towns ' + NOP[0] + '.', '哈萨与盖蒂夫，并影响纳季德诸城' + NOP[1] + '。'),
          E(40, 1785, 0.11, 'al-Hasa and al-Qatif under Saudi pressure ' + NOP[0] + '.', '沙特压迫下之哈萨与盖蒂夫' + NOP[1] + '。')],
    BAH: [E(9, 1490, 0.065, 'Amadiya, Duhok and Akre ' + NOP[0] + '.', '阿马迪耶、杜霍克与阿克雷' + NOP[1] + '。'),
          E(11, 1600, 0.085, 'Amadiya with Duhok, Zakho, Akre and the Zebari lands ' + NOP[0] + '.', '阿马迪耶兼杜霍克、扎胡、阿克雷与泽巴里之地' + NOP[1] + '。'),
          E(10.5, 1760, 0.1, 'Bahdinan at its height under Bahram Pasha ' + NOP[0] + '.', '巴赫拉姆帕夏时鼎盛之巴赫迪南' + NOP[1] + '。')],
    BAB: [E(12.5, 1740, 0.095, 'the Shahrizor plain with Koy and Harir at times ' + NOP[0] + '.', '舍赫里佐尔平原，时兼科伊与哈里尔' + NOP[1] + '。'),
          E(14, 1810, 0.13, 'Sulaymaniyah and the Shahrizor, before the losses to Soran ' + NOP[0] + '.', '苏莱曼尼亚与舍赫里佐尔，失地于索兰之前' + NOP[1] + '。')],
    SOR: [E(25, 1833, 0.28, 'Rawanduz with Erbil, Koy, Ranya, Akre and Amadiya at the height (1833) ' + NOP[0] + '.', '鼎盛时（1833年）之拉万杜兹兼埃尔比勒、科伊、拉尼亚、阿克雷与阿马迪耶' + NOP[1] + '。')],
    MAM: [E(300, 1760, 0.95, 'the pashaliks of Baghdad, Basra and Shahrizor (Iraq without Mosul) ' + NOP[0] + '.', '巴格达、巴士拉与舍赫里佐尔帕夏辖区（不含摩苏尔之伊拉克）' + NOP[1] + '。'),
          E(310, 1795, 1, 'the three pashaliks under Sulayman the Great ' + NOP[0] + '.', '大苏莱曼治下之三帕夏辖区' + NOP[1] + '。'),
          E(310, 1820, 1.1, 'the three pashaliks under Dawud Pasha ' + NOP[0] + '.', '达乌德帕夏治下之三帕夏辖区' + NOP[1] + '。')],
    ZAH: [E(3.5, 1740, 0.045, 'eastern and central Galilee round Tiberias, Safed and Nazareth ' + NOP[0] + '.', '提比里亚、萨费德与拿撒勒一带之东部与中部加利利' + NOP[1] + '。'),
          E(8, 1771, 0.13, 'the Galilee and the coast from Haifa to Sidon, Jaffa briefly ' + NOP[0] + '.', '加利利及海法至西顿之海岸，一度兼雅法' + NOP[1] + '。')]}
GRADED = LEGA + ADDS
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

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
ev('Battle of Bapheus', '巴菲乌斯之战', 'evt.battle', 1302, 1302, [(OTT, 'party', ''), (BYZ, 'party', '')],
   'Osman defeated a Byzantine force near Nicomedia (27 July 1302), the first dated event of Ottoman history (Pachymeres).', '奥斯曼于尼科米底亚附近败拜占庭军（1302年7月27日），为奥斯曼史首个有纪年之事件（帕奇梅雷斯）。', wikidata='Q1509619')
ev('Siege of Bursa', '布尔萨之围', 'evt.siege', 1317, 1326, [(OTT, 'party', ''), (BYZ, 'party', '')],
   'After a long blockade the Byzantine city of Prusa surrendered to Orhan (6 April 1326) and became the first Ottoman capital.', '经长期封锁，拜占庭之普鲁萨城降于奥尔汗（1326年4月6日），成为奥斯曼首个都城。', place_id='place.bursa', wikidata='Q1099263')
ev('Battle of Kosovo (1389)', '科索沃战役（1389年）', 'evt.battle', 1389, 1389, [(OTT, 'party', '')],
   'Murad I fought the Serbian army of Prince Lazar on the field of Kosovo (15 June 1389); both rulers were killed and Bayezid I succeeded.', '穆拉德一世于科索沃平原与拉扎尔大公之塞尔维亚军交战（1389年6月15日）；两位统治者皆死，巴耶济德一世继位。', wikidata='Q179288')
ev('Battle of Nicopolis', '尼科波利斯之战', 'evt.battle', 1396, 1396, [(OTT, 'party', '')],
   'Bayezid I destroyed the crusading army of Sigismund of Hungary at Nicopolis on the Danube (25 September 1396).', '巴耶济德一世于多瑙河畔尼科波利斯歼灭匈牙利西吉斯蒙德之十字军（1396年9月25日）。', wikidata='Q212220')
ev('Battle of Çamurlu', '恰穆尔卢之战', 'evt.battle', 1413, 1413, [(OTT, 'party', 'phase')],
   'Mehmed Çelebi defeated and killed his brother Musa (5 July 1413), ending the Interregnum and reuniting the Ottoman lands.', '穆罕默德切莱比败杀其兄弟穆萨（1413年7月5日），结束空位期，重新统一奥斯曼之地。', wikidata='Q4817327')
ev('Battle of Varna', '瓦尔纳之战', 'evt.battle', 1444, 1444, [(OTT, 'party', '')],
   'Murad II, recalled from retirement, defeated the crusade of Władysław III of Poland and Hungary, who was killed (10 November 1444).', '穆拉德二世复出，败波兰与匈牙利国王瓦迪斯瓦夫三世之十字军，后者战死（1444年11月10日）。', wikidata='Q32832')
ev('Fall of Constantinople', '君士坦丁堡陷落', 'evt.siege', 1453, 1453, [(OTT, 'party', ''), (BYZ, 'affected', 'end')],
   'Mehmed II took Constantinople after a siege of fifty-three days (29 May 1453); Constantine XI fell and the city became the Ottoman capital.', '穆罕默德二世围城五十三日后取君士坦丁堡（1453年5月29日）；君士坦丁十一世战死，该城成为奥斯曼都城。', place_id='place.constantinople', wikidata='Q160077')
ev('Ottoman conquest of the Mamluk Sultanate', '奥斯曼征服马穆鲁克苏丹国', 'evt.invasion', 1516, 1517, [(OTT, 'party', ''), ('P00590', 'affected', 'end')],
   'Selim I defeated the Mamluks at Marj Dabiq (1516) and Ridaniya (1517), took Cairo and annexed Syria, Egypt and the Hejaz.', '塞利姆一世于达比克草原（1516年）与里达尼亚（1517年）败马穆鲁克，取开罗，并叙利亚、埃及与汉志。', wikidata='Q4338038')
ev('Battle of Mohács', '莫哈奇战役', 'evt.battle', 1526, 1526, [(OTT, 'party', '')],
   'Suleiman I destroyed the Hungarian army at Mohács (29 August 1526); Louis II was killed and Hungary was partitioned.', '苏莱曼一世于莫哈奇歼灭匈牙利军（1526年8月29日）；路易二世战死，匈牙利遭瓜分。', wikidata='Q178510')
ev('Battle of Lepanto', '勒班陀海战', 'evt.battle', 1571, 1571, [(OTT, 'party', ''), ('P00297', 'party', '')],
   'The fleet of the Holy League destroyed the Ottoman fleet in the Gulf of Patras (7 October 1571).', '神圣同盟舰队于帕特雷湾歼灭奥斯曼舰队（1571年10月7日）。', wikidata='Q165425')
ev('Battle of Vienna (1683)', '维也纳之战（1683年）', 'evt.battle', 1683, 1683, [(OTT, 'party', 'phase')],
   'The relief army under Jan III Sobieski routed Kara Mustafa Pasha\'s besieging army (12 September 1683), opening the war of the Holy League.', '扬三世·索别斯基所率援军击溃卡拉·穆斯塔法帕夏之围城军（1683年9月12日），揭开神圣同盟战争。', wikidata='Q200855')
ev('Treaty of Karlowitz', '卡尔洛夫奇条约', 'evt.treaty', 1699, 1699, [(OTT, 'party', ''), ('P00297', 'party', '')],
   'The Ottomans ceded most of Hungary and Transylvania to the Habsburgs, Podolia to Poland and the Morea to Venice (26 January 1699).', '奥斯曼割匈牙利大部与特兰西瓦尼亚予哈布斯堡，波多利亚予波兰，摩里亚予威尼斯（1699年1月26日）。', wikidata='Q192303')
ev('Treaty of Küçük Kaynarca', '库楚克开纳吉条约', 'evt.treaty', 1774, 1774, [(OTT, 'party', ''), (RUS, 'party', ''), ('P00718', 'affected', '')],
   'After the war of 1768–1774 the Ottomans recognised the Crimean Khanate\'s independence and gave Russia Black Sea ports and a protecting role for Orthodox subjects (21 July 1774).', '1768—1774年战后奥斯曼承认克里米亚汗国独立，予俄国黑海港口与东正教臣民之保护地位（1774年7月21日）。', wikidata='Q123227')
ev('Auspicious Incident', '吉祥事件', 'evt.reform', 1826, 1826, [(OTT, 'affected', '')],
   'Mahmud II crushed the mutinous Janissaries in Istanbul and abolished the corps (15 June 1826).', '马哈茂德二世于伊斯坦布尔镇压哗变之耶尼切里并废除该军团（1826年6月15日）。', place_id='place.constantinople', wikidata='Q2665576')
ev('Edict of Gülhane', '居尔哈内诏书', 'evt.reform', 1839, 1839, [(OTT, 'affected', 'phase')],
   'The decree read at the Rose Pavilion (3 November 1839) promised security of life and property, regular taxation and conscription, opening the Tanzimat.', '于玫瑰亭宣读之诏书（1839年11月3日）许诺生命财产安全、规范税收与征兵，开启坦齐马特。', place_id='place.constantinople', wikidata='Q1332014')
ev('Ottoman constitution of 1876', '1876年奥斯曼宪法', 'evt.constitution', 1876, 1876, [(OTT, 'affected', 'phase')],
   'Abdul Hamid II promulgated the constitution drafted under Midhat Pasha (23 December 1876); he prorogued the parliament on 14 February 1878.', '阿卜杜勒哈米德二世颁布米德哈特帕夏主持起草之宪法（1876年12月23日）；1878年2月14日休会议会。', wikidata='Q1318452')
ev('Young Turk Revolution', '青年土耳其革命', 'evt.revolution', 1908, 1908, [(OTT, 'affected', 'phase')],
   'The Committee of Union and Progress and the Third Army in Macedonia forced Abdul Hamid II to restore the constitution (24 July 1908).', '联合与进步委员会及马其顿之第三军迫阿卜杜勒哈米德二世恢复宪法（1908年7月24日）。', wikidata='Q4298662')
ev('Raid on the Sublime Porte', '突袭高门', 'evt.coup', 1913, 1913, [(OTT, 'affected', '')],
   'Enver Bey and the Unionists stormed the Porte, killed the war minister Nazım Pasha and forced Kâmil Pasha to resign (23 January 1913).', '恩维尔贝伊与联合派突袭高门，杀陆军大臣纳齐姆帕夏，迫卡米勒帕夏辞职（1913年1月23日）。', place_id='place.constantinople', wikidata='Q4559693')
ev('Armistice of Mudros', '穆兹罗斯停战协定', 'evt.treaty', 1918, 1918, [(OTT, 'affected', 'phase')],
   'The Ottoman Empire surrendered to the Allies aboard HMS Agamemnon at Mudros (30 October 1918).', '奥斯曼帝国于穆兹罗斯港英舰阿伽门农号上向协约国投降（1918年10月30日）。', wikidata='Q328499')
ev('Abolition of the Ottoman sultanate', '废除奥斯曼苏丹制', 'evt.succession', 1922, 1922, [(OTT, 'affected', 'end'), (GNA, 'party', '')],
   'The Grand National Assembly at Ankara abolished the sultanate (1 November 1922); Mehmed VI left Istanbul on a British warship (17 November).', '安卡拉大国民议会废除苏丹制（1922年11月1日）；穆罕默德六世乘英国军舰离伊斯坦布尔（11月17日）。', src='enwiki;' + BOT, wikidata='Q3809270')
ev('Sulayman Abu Layla takes Baghdad', '苏莱曼·阿布·莱拉取巴格达', 'evt.coup', 1749, 1749, [(MAM, 'party', 'start'), (OTT, 'affected', '')],
   'Sulayman Abu Layla, governor of Basra, marched on Baghdad with the Georgian guard and ousted the governor the sultan had sent; the Porte recognised him by 1750.', '巴士拉总督苏莱曼·阿布·莱拉率格鲁吉亚卫队进军巴格达，逐苏丹所派总督；奥斯曼朝廷至1750年承认之。', src=MSRC, place_id='place.baghdad')
ev('Siege of Basra (1775–1776)', '巴士拉之围（1775—1776年）', 'evt.siege', 1775, 1776, [(MAM, 'affected', 'end'), ('P00886', 'party', '')],
   'Sadiq Khan Zand took Basra after a long siege defended by Sulayman Aga (April 1776); the Porte replaced Omar Pasha with an outsider.', '赞德之萨迪克汗久围后取巴士拉，守将为苏莱曼阿迦（1776年4月）；奥斯曼朝廷以外人代奥马尔帕夏。', wikidata='Q141376638')
ev('Ottoman reconquest of Baghdad (1831)', '奥斯曼收复巴格达（1831年）', 'evt.siege', 1831, 1831, [(MAM, 'affected', 'end'), (OTT, 'party', '')],
   'Ali Rıza Pasha\'s army took Baghdad after a ten-week blockade amid flood and plague (September 1831); Dawud Pasha surrendered and direct Ottoman rule began.', '阿里·勒扎帕夏之军于洪水与瘟疫中围巴格达十周后取之（1831年9月）；达乌德帕夏投降，奥斯曼直接统治开始。', src=MSRC, place_id='place.baghdad')
ev('Zahir al-Umar\'s campaign of 1771', '查希尔·欧麦尔1771年之役', 'evt.war', 1771, 1771, [(ZAH, 'party', '')],
   'With Ali Bey\'s Egyptian army Zahir defeated the governor of Damascus at Lake Hula and occupied Jaffa and Sidon (1771).', '查希尔偕阿里·贝伊之埃及军于胡拉湖败大马士革总督，据雅法与西顿（1771年）。', src=ZSRC)
ev('Siege of Acre (1775)', '阿卡之围（1775年）', 'evt.siege', 1775, 1775, [(ZAH, 'affected', 'end'), (OTT, 'party', '')],
   'Freed from the Russian war, the Ottoman fleet blockaded Acre; Zahir al-Umar was killed outside the walls (21 or 22 August 1775).', '对俄战争结束后，奥斯曼舰队封锁阿卡；查希尔·欧麦尔被杀于城外（1775年8月21或22日）。', src=ZSRC, place_id='place.acre')
ev('Soran conquest of Bahdinan', '索兰征服巴赫迪南', 'evt.invasion', 1833, 1833, [(SOR, 'party', ''), (BAH, 'affected', 'end')],
   'Mir Muhammad of Rawanduz took Akre and Amadiya, deposed Muhammad Said Pasha of Bahdinan and went on to take Zakho (1833).', '拉万杜兹之米尔·穆罕默德取阿克雷与阿马迪耶，废巴赫迪南之穆罕默德·赛义德帕夏，继取扎胡（1833年）。', src='enwiki;' + ZBH, place_id='place.amadiya')
ev('Ottoman campaign against Soran', '奥斯曼征讨索兰', 'evt.invasion', 1834, 1836, [(SOR, 'affected', 'end'), (OTT, 'party', '')],
   'After a first expedition (1834), Reşid Mehmed Pasha\'s army, with the governors of Baghdad and Mosul, forced Mir Muhammad to submit (1836).', '首次远征（1834年）后，雷希德·穆罕默德帕夏之军会同巴格达与摩苏尔总督迫米尔·穆罕默德臣服（1836年）。', place_id='place.rawanduz')
ev('Bani Khalid expel the Ottomans from al-Hasa', '巴尼哈立德逐奥斯曼人出哈萨', 'evt.revolt', 1670, 1670, [(BKH, 'party', ''), (OTT, 'affected', '')],
   'Barrak ibn Ghurayr drove the Ottoman garrison out of the towns of al-Hasa (1670), ending the Lahsa Eyalet.', '巴拉克·本·古莱伊尔逐奥斯曼驻军出哈萨诸城（1670年），哈萨省告终。', place_id='place.al_ahsa')
ev('Saudi conquest of al-Hasa', '沙特征服哈萨', 'evt.invasion', 1793, 1796, [(BKH, 'affected', 'end'), (DIR, 'party', '')],
   'After repeated campaigns the Emirate of Diriyah took al-Hasa (1793) and crushed Barak bin Abdul Mohsen\'s revolt (1796).', '迪里耶酋长国屡次征讨后取哈萨（1793年），镇压巴拉克·本·阿卜杜勒·穆赫辛之叛（1796年）。', place_id='place.al_ahsa', certainty='disputed')
ev('Ottoman campaign against the Khaza\'il (1641)', '奥斯曼征讨哈扎伊勒（1641年）', 'evt.invasion', 1641, 1641, [(KHZ, 'affected', 'end'), (OTT, 'party', '')],
   'Darwish Muhammad Pasha\'s general Ali Agha crushed the Khaza\'il after months of fighting; Muhanna fled to Persia.', '达尔维什·穆罕默德帕夏之将阿里阿迦苦战数月后击溃哈扎伊勒；穆汉纳奔波斯。', src=KSRC, certainty='disputed')

# ------------------------------------------------------------------ 7. records
def X_(en, zh, s, e, outcome, rel, ren, rzh, src=W, sp='circa', ep='circa'):
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=WA, outcome=outcome, related_polity_id=rel,
                    reason_en=ren, reason_zh=rzh, source=src)
X_('Emirate of Hakkari', '哈卡里酋长国', 1384, 1849, 'defer', OTT,
   'Tested (S184 C196, R5; S210 D2 a): the Sharafnama places the Şenbo house of Hakkari in its second part (Aykaç after Bitlisi), but the emirs are dated only for Izz al-Din Shir '
   '(by 1384–1423) and Izz al-Din Shir II (killed 1491); in the sixteenth to eighteenth centuries the house split into rival fiefs and "thirteen emirs were crowned within a '
   'century" (enwiki "Hakkâri dynasty"); no dated list was read (A.2). Decided by the Stage 3 close with a dated list (the Yüzüncü Yıl study "Emirate of Hakkari (1130–1849)"; '
   'the Ottoman registers of the Van eyalet)',
   '经检验（S184 C196，R5；S210 D2 a）：《谢雷夫书》列哈卡里之申博家于第二部（艾卡奇据比特利西），然诸埃米尔仅伊兹丁·希尔（至迟1384—1423年）与伊兹丁·希尔二世（1491年被杀）有纪年；'
   '十六至十八世纪其家分裂为相争之诸封地，“一世纪内十三位埃米尔加冕”（英文维基“哈卡里王朝”）；未读到纪年表（A.2）。以有纪年之列表（凡城百年大学研究“哈卡里酋长国（1130—1849年）”；凡城省之奥斯曼册籍）于第三阶段收尾前定之',
   src='enwiki;' + ZAK, sp='circa', ep='exact')
X_('Emirate of Bohtan', '博赫坦酋长国', 1336, 1847, 'defer', OTT,
   'Tested (S184 C196, R5; S210 D2 a): the Azizan mirs of Jazira (Cizre) are in the Sharafnama\'s second part (Aykaç after Bitlisi) and held the city from 1336/37; enwiki dates '
   'the mirs 1335–1469 and Bedirkhan Beg (1821–1847) only, trwiki has no list; a hükümet sanjak under the Ottomans from 1514. No dated list covers 1469–1821 (A.2): decided by '
   'the Stage 3 close (TDV İslâm Ansiklopedisi "Cizre"; the Ottoman ruus registers, Dehqan and Genç 2019)',
   '经检验（S184 C196，R5；S210 D2 a）：杰济拉（吉兹雷）之阿齐赞诸米尔见于《谢雷夫书》第二部（艾卡奇据比特利西），1336/37年起据其城；英文维基仅载1335—1469年诸米尔与贝迪尔汗·贝格（1821—1847年），'
   '土耳其文维基无列表；1514年起为奥斯曼之自治桑贾克。1469—1821年无纪年表（A.2）：于第三阶段收尾前定之（《伊斯兰百科全书》（TDV）“吉兹雷”；奥斯曼任命册籍，德甘与根奇2019年）',
   src='enwiki;' + ZAK, sp='circa', ep='exact')
X_('Other Kurdish emirates (Bitlis, Mukriyan, Mahmudi, Pinyanish, Palu, Çemişgezek, Eğil, Kilis, Bradost, Sheikhan, Pazooka, Zirqan, Şirvan, Bingöl, Donboli, Suleyman, Ezdikhan)',
   '其他库尔德酋长国（比特利斯、穆克里扬、马哈茂迪、平亚尼什、帕卢、切米什盖泽克、埃吉尔、基利斯、布拉多斯特、谢汗、帕祖卡、齐尔甘、希尔万、宾格尔、东博利、苏莱曼、埃兹迪汗）',
   1300, 1850, 'filter', OTT,
   'Recorded under R5 (a) (S184 C190; S210): the houses of the Sharafnama\'s third and fourth parts and the other hereditary Kurdish governors, more than about thirty at once (F1); '
   'Bitlis (the Sharafnama\'s own house, its fourth part) and Mukriyan were tested by F3 and held no territory or other emirates beyond their own districts for long, so '
   'they fall below the filter with the rest',
   '依R5（a）记录（S184 C190；S210）：《谢雷夫书》第三、四部诸家及其他库尔德世袭总督，同时逾约三十家（F1）；比特利斯（《谢雷夫书》作者本家，第四部）与穆克里扬经F3检验，未长期领有其本区以外之土地或他酋长国，与其余同未达筛选',
   src='enwiki;' + ZAK)
X_('Ma\'n and Shihab emirates of Mount Lebanon', '黎巴嫩山之马恩与希哈卜埃米尔国', 1516, 1842, 'i5_v1', OTT,
   'Tested (S184 C208; S210 R6 a): the Druze Ma\'n emirs (Fakhr al-Din II, 1591–1633) and the Shihab emirs (1697–1842) held the Shuf and Kisrawan as tax farms (iltizam) of the '
   'governors of Sidon and Tripoli, who confirmed, deposed and replaced them (Bashir II was removed and restored several times by Jazzar Pasha and his successors); a sub-provincial '
   'tax farm is not a province under R6 (a) and the governors chose among rival emirs (V1)',
   '经检验（S184 C208；S210 R6 a）：德鲁兹之马恩家埃米尔（法赫尔丁二世，1591—1633年）与希哈卜家埃米尔（1697—1842年）以包税之形式领有舒夫与基斯拉旺，为西顿与的黎波里总督所确认、废黜与更替'
   '（巴希尔二世屡为杰扎尔帕夏及其继任者所废立）；省以下之包税地依R6（a）不为行省，且总督于相争之埃米尔中择立（V1）', src=W, sp='exact', ep='exact')
X_('Muntafiq confederation (Al Sa\'dun)', '蒙塔菲克部落联盟（萨敦家族）', 1530, 1871, 'defer', OTT,
   'Tested (S184 C209; S210): the Al Sa\'dun shaykhs of the lower Euphrates led the Muntafiq tribes and fought the pashas of Baghdad and Basra, who installed and removed shaykhs '
   'of the house (investiture), until Midhat Pasha made the Muntafiq a sanjak (1871); no dated list of the shaykhs was read (A.2): decided by the Stage 3 close (Longrigg; '
   'Nieuwenhuis 1982)',
   '经检验（S184 C209；S210）：幼发拉底河下游萨敦家族诸谢赫统领蒙塔菲克诸部，与巴格达及巴士拉帕夏交战，诸帕夏废立本家谢赫（属册封），至米德哈特帕夏以蒙塔菲克为桑贾克（1871年）；未读到诸谢赫之纪年表（A.2）：'
   '于第三阶段收尾前定之（朗里格；纽文赫伊斯1982年）', src=W, ep='exact')
X_('Afrasiyab pashas of Basra', '巴士拉之阿夫拉西亚卜家帕夏', 1596, 1668, 'defer', OTT,
   'Tested (S184 C211; S210 D7 a, R6 a): Afrasiyab bought the governorship of Basra (1596) and his son Ali Pasha and grandson Husayn Pasha held it with their own army, revenue and '
   'wars against the pashas of Baghdad until the Ottoman expedition of 1668; three generations within the house probably pass R6 (a), but no dated list was read (A.2): '
   'decided by the Stage 3 close (Longrigg; Matthee on Basra)',
   '经检验（S184 C211；S210 D7 a，R6 a）：阿夫拉西亚卜购得巴士拉总督职（1596年），其子阿里帕夏与其孙侯赛因帕夏以己之军队、财政领之，并与巴格达帕夏交战，至1668年奥斯曼远征；本家三代或符合R6（a），'
   '然未读到纪年表（A.2）：于第三阶段收尾前定之（朗里格；马蒂论巴士拉）', src=W, sp='exact', ep='exact')
X_('Jalilis of Mosul, the Azms of Damascus and Jazzar Pasha\'s Acre', '摩苏尔之贾利利家族、大马士革之阿兹姆家族与杰扎尔帕夏之阿卡', 1726, 1834, 'i5_v1', OTT,
   'Tested (S184 C218; S210 R6 a): the Jalilis governed Mosul for long stretches between 1726 and 1834 but the Porte rotated them with outside governors; the Azms held Damascus, '
   'Sidon and Tripoli by Ottoman appointment and were moved between provinces; Jazzar Pasha (Acre, 1775–1804) was an appointee with no household succession (enwiki "Jalili '
   'dynasty"): the governorship did not pass within the house by its own process (V1)',
   '经检验（S184 C218；S210 R6 a）：贾利利家族于1726—1834年间长期治摩苏尔，然奥斯曼朝廷以外来总督与之轮替；阿兹姆家族经奥斯曼任命领大马士革、西顿与的黎波里，并于诸省间调任；'
   '杰扎尔帕夏（阿卡，1775—1804年）为受任者，无家族继承（英文维基“贾利利家族”）：总督职未于本家依其自身程序传承（V1）', src=W, sp='exact', ep='exact')
X_('Khaza\'il shaykhs of the Middle Euphrates after 1641', '1641年后幼发拉底河中游之哈扎伊勒诸谢赫', 1641, 1921, 'defer', KHZ,
   'Recorded with the cut of the Kingdom of Khaza\'il to 1604–1641 (S210 D5 a): the Khaza\'il rose again (Qurna 1653, 1657, Salman\'s war of 1700–1702 with 10,000 men, crushed at '
   'Diyab in December 1701) and their shaykhs held the Middle Euphrates marshes as tribal chiefs and tax farmers of the pashas of Baghdad until the nineteenth century '
   '(enwiki); the legacy rows (Salman 1700–1721, Sharmahi 1850–1921) are not a continuous dated list (A.2): decided by the Stage 3 close (Longrigg; F. Husain on the Khaza\'il)',
   '随哈扎伊勒王国截为1604—1641年而记录（S210 D5 a）：哈扎伊勒再起（1653年古尔奈、1657年、1700—1702年萨勒曼率万人之战，1701年12月败于迪亚卜），其谢赫以部落首领与巴格达帕夏包税人身份据幼发拉底河中游沼泽至十九世纪'
   '（英文维基）；旧有行（萨勒曼1700—1721年、沙尔马希1850—1921年）非连续纪年表（A.2）：于第三阶段收尾前定之（朗里格；F. 侯赛因论哈扎伊勒）', src=KSRC, sp='exact', ep='exact')
X_('Bani Khalid restoration in al-Hasa (1818–1830)', '哈萨之巴尼哈立德复辟（1818—1830年）', 1818, 1830, 'defer', BKH,
   'Recorded (S210 D8 a): after the Ottoman-Egyptian army destroyed Diriyah (1818), members of the Al Uray\'ir were reinstated in al-Hasa and al-Qatif until the Mutayr, the Ajman '
   'and the Saudis defeated them (1823, 1830) (enwiki); a restoration within 25 years would be a second span of P00846, but whether the reinstated chiefs kept their own '
   'succession under Ibrahim Pasha\'s garrisons (V1) and who ruled when was not read (A.2): decided by the Stage 3 close',
   '记录（S210 D8 a）：奥斯曼—埃及军毁迪里耶（1818年）后，乌赖伊尔家成员复立于哈萨与盖蒂夫，至穆泰尔、阿杰曼与沙特败之（1823、1830年）（英文维基）；25年内之复国应为P00846之第二段，'
   '然复立之首领于易卜拉欣帕夏驻军下是否自有继承（V1）及何人何时在位未读到（A.2）：于第三阶段收尾前定之', src=W, sp='exact', ep='exact')

# ------------------------------------------------------------------ 8. administrations (W10): none — the land of every polity treated passed to a polity in the data
#     (the Ottoman Empire, the Grand National Assembly, the Emirate of Diriyah, the Soran Emirate) or was already Ottoman.

# ------------------------------------------------------------------ 9. relations
REL = [(OTT, ILK, 'vassal_of', 1299, 1335, 'Nominal Ilkhanid overlordship over the western beyliks until Abu Sa\'id\'s death (enwiki "Anatolian beyliks").', '至不赛因卒，伊儿汗国对西部诸贝伊国之名义宗主（英文维基“安纳托利亚诸贝伊国”）。', 'disputed'),
       (OTT, TIM, 'vassal_of', 1402, 1405, 'Bayezid\'s sons acknowledged Timur after Ankara until his death.', '安卡拉之后巴耶济德诸子奉帖木儿，至其卒。', 'probable'),
       (KHZ, SAF, 'vassal_of', 1623, 1638, 'Muhanna ibn Ali khan of the Middle Euphrates under Abbas I and Safi while the Safavids held Baghdad.', '萨非据巴格达期间，穆汉纳·本·阿里为阿拔斯一世与萨菲治下之幼发拉底河中游之汗。', 'probable'),
       (KHZ, OTT, 'merged_into', 1641, '', 'Crushed by the pasha of Baghdad\'s army.', '为巴格达帕夏之军所击溃。', 'probable'),
       (BKH, OTT, 'split_from', 1669, '', 'The Bani Khalid expelled the garrison of the Lahsa Eyalet.', '巴尼哈立德逐哈萨省驻军。', 'probable'),
       (BKH, DIR, 'merged_into', 1796, '', 'Al-Hasa taken by the First Saudi State.', '哈萨为第一沙特国所取。', 'probable'),
       (BAH, AQQ, 'vassal_of', 1468, 1500, 'The emirs under the Aq Qoyunlu (enwiki "Bahdinan").', '白羊王朝治下之诸埃米尔（英文维基“巴赫迪南”）。', 'disputed'),
       (BAH, SAF, 'vassal_of', 1501, 1533, 'Hasan a client of Ismail I.', '哈桑为伊斯玛仪一世之附庸。', 'probable'),
       (BAH, OTT, 'vassal_of', 1533, 1833, 'Ottoman vassals from Husayn\'s reign; the emir chosen within the house and confirmed by the sultan.', '侯赛因在位起为奥斯曼藩属；埃米尔于本家中择立，由苏丹确认。', 'probable'),
       (BAH, SOR, 'merged_into', 1833, '', 'Conquered by Mir Muhammad of Soran; the restored emirs (1836–1842) under the governors of Mosul.', '为索兰之米尔·穆罕默德所征服；复立之诸埃米尔（1836—1842年）受摩苏尔总督节制。', 'probable'),
       (BAB, OTT, 'vassal_of', 1649, 1850, 'Ottoman vassals, the princes installed and removed by the pashas of Baghdad from within the house.', '奥斯曼藩属，诸亲王由巴格达帕夏于本家中废立。', 'probable'),
       (BAB, OTT, 'merged_into', 1850, '', 'Abdullah Pasha deposed; Shahrizor under Ottoman governors.', '阿卜杜拉帕夏被废；舍赫里佐尔归奥斯曼总督。', 'probable'),
       (SOR, OTT, 'vassal_of', 1813, 1836, 'Nominal Ottoman suzerainty.', '名义上属奥斯曼宗主。', 'probable'),
       (SOR, OTT, 'merged_into', 1836, '', 'Mir Muhammad submitted to Reşid Mehmed Pasha.', '米尔·穆罕默德向雷希德·穆罕默德帕夏臣服。', 'probable'),
       (MAM, OTT, 'split_from', 1749, '', 'The Georgian mamluk household took the pashalik from the sultan\'s appointee.', '格鲁吉亚马穆鲁克家族自苏丹所派之人手中夺取帕夏辖区。', 'probable'),
       (MAM, OTT, 'vassal_of', 1749, 1776, 'Pashas confirmed by the Porte; tribute and the sultan\'s name in the khutba.', '帕夏由奥斯曼朝廷确认；纳贡，呼图白中宣苏丹之名。', 'probable'),
       (MAM, OTT, 'vassal_of', 1780, 1831, 'Pashas confirmed by the Porte.', '帕夏由奥斯曼朝廷确认。', 'probable'),
       (MAM, OTT, 'merged_into', 1831, '', 'Ali Rıza Pasha\'s reconquest of Baghdad.', '阿里·勒扎帕夏收复巴格达。', 'certain'),
       (ZAH, OTT, 'split_from', 1730, '', 'A tax farmer of the governors of Sidon who made himself master of the Galilee.', '西顿总督之包税人，自据加利利。', 'probable'),
       (ZAH, OTT, 'vassal_of', 1730, 1775, 'Nominal Ottoman suzerainty: tax farms and, in 1774, the governorship of Sidon.', '名义上属奥斯曼宗主：包税地，1774年获西顿总督职。', 'probable'),
       (ZAH, OTT, 'merged_into', 1775, '', 'Acre taken by the Ottoman fleet; Jazzar Pasha governor.', '奥斯曼舰队取阿卡；杰扎尔帕夏为总督。', 'certain')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. flags (§7c strict): the Ottoman national flag of 1844; the others checked, none recorded
d.add_flag(OTT, start=1844, end=1922, commons_file='Flag of the Ottoman Empire (1844–1922).svg', evidence='official', source='enwiki;' + FOT,
           name_en='Flag of the Ottoman Empire', name_zh='奥斯曼帝国国旗', certainty='probable', start_precision='exact', end_precision='exact',
           note_en='Red field with a white crescent and five-pointed star, adopted as the national flag in 1844 under the Tanzimat (enwiki "Flags of the Ottoman Empire"; FOTW: the flag in use since 1844). The naval red flag of 1793 is an ensign and not recorded.',
           note_zh='红底饰白色新月与五角星，1844年坦齐马特时期定为国旗（英文维基“奥斯曼帝国旗帜”；FOTW：1844年起使用）。1793年之红色海军旗为船旗，不录。')

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, checked 2026-11-18)
d.set_crosswalk(OTT, 'Ottoman Empire', relation='same', wikidata='Q12560', source=CLIO,
                note_en='Snapshots 1305–1923 (12.6 thousand to 4.26 million km²; largest 1588–1608) (date_check: the data has c. 1299–1922)',
                note_zh='快照1305—1923年（一万二千六百至四百二十六万平方公里；1588—1608年最大）（date_check：本数据为约1299—1922年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #11 Ottoman Empire 1451–1683 (P00621-02, kept
#     verbatim), #10 Abbasid Caliphate, #8 Mughal Empire, #6 Western Qin (typical small state); for the region the Safavids and Qajars (S209).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in regional wars and raids.', '于地区战事与袭掠中自保。')
CU = g('C', 'Ordinary output: mosques, madrasas and chronicles.', '一般成就：清真寺、经学院与编年史。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
AGR = g('C', 'Farming, herding and caravan or river trade.', '农业、畜牧与商队或河运贸易。')
VAS = g('D', 'Survives under stronger neighbours.', '依附强邻存续。')
KGV = g('C', 'Hereditary emir with his tribal chiefs.', '埃米尔与诸部落首领之世袭统治。')
WEAK = g('D', 'Civil war, coups and short reigns.', '内战、政变与短暂在位。')
RT = {}
RT[OTT] = [CC(g('C', 'Frontier raiding economy; Bursa\'s silk market from 1326.', '边疆袭掠经济；1326年起布尔萨丝绸市场。'), g('B', 'Bapheus, Bursa, Nicaea and the crossing to Gallipoli (1354).', '巴菲乌斯、布尔萨、尼西亚与渡海至加里波利（1354年）。'),
              CU, TC, g('B', 'Orhan\'s coinage, the first medreses and timar grants.', '奥尔汗之钱币、首批经学院与蒂马尔封授。'), SC),
           CC(g('B', 'Balkan conquests and the Bursa trade.', '巴尔干征服与布尔萨贸易。'), g('A', 'Kosovo (1389) and Nicopolis (1396); the Janissary corps.', '科索沃（1389年）与尼科波利斯（1396年）；耶尼切里军团。'), CU, TC,
              g('B', 'Devshirme, timar and the beylerbeyi provinces.', '德夫希尔梅、蒂马尔与贝勒贝伊诸省。'), SC),
           CC(g('C', 'Trade disrupted by the civil war.', '贸易为内战所扰。'), g('D', 'Four princes at war after Ankara.', '安卡拉之后四王子交战。'), CU, TC, WEAK, g('D', 'Şeyh Bedreddin\'s revolt; devastated provinces.', '谢赫贝德雷丁之乱；诸省残破。')),
           CC(g('B', 'Recovery of the beyliks and Balkan trade.', '收复诸贝伊国与巴尔干贸易。'), g('A', 'Varna (1444) and Kosovo (1448) won.', '赢得瓦尔纳（1444年）与科索沃（1448年）。'),
              g('B', 'The Edirne mosques and early Ottoman histories.', '埃迪尔内诸清真寺与早期奥斯曼史书。'), g('B', 'Gunpowder artillery adopted for sieges.', '攻城采用火药火炮。'),
              g('B', 'The Porte\'s administration rebuilt under Murad II.', '穆拉德二世重建朝廷行政。'), SC),
           CC(g('A', 'Controlled the Levant and Black Sea trade routes; a large integrated market under the timar system.', '掌控黎凡特与黑海商路；蒂马尔制度下整合大市场。'),
              g('S', 'Janissary and gunpowder armies besieged Vienna and fought in Europe, Asia and Africa.', '耶尼切里与火器军团兵临维也纳，转战欧亚非三洲。'),
              g('A', 'Ottoman architecture (Sinan) and law shaped the Balkans, Anatolia and the Arab lands.', '锡南建筑与奥斯曼法深刻影响巴尔干、安纳托利亚与阿拉伯地区。'),
              g('B', 'Large-scale artillery and engineering, mostly adapted from European and Persian techniques.', '大型火炮与工程，多改造自欧洲与波斯技术。'),
              g('A', 'Devshirme-trained administration and Suleiman\'s kanun codes; fratricidal succession counts against.', '德夫希尔梅培养官僚、苏莱曼法典；手足相残式继承为减分项。'),
              g('B', 'Imaret soup kitchens and waqf foundations in cities; peasants heavily taxed.', '城市有伊玛雷特施粥所与瓦克夫；农民赋税沉重。')),
           CC(g('B', 'War taxation strained a still large economy.', '战时税赋重压尚大之经济。'), g('C', 'Lost Hungary; Zenta (1697); held Belgrade in 1690.', '失匈牙利；森塔（1697年）；1690年保贝尔格莱德。'),
              g('B', 'Court poetry and Evliya Çelebi\'s travels.', '宫廷诗歌与艾弗里亚·切莱比游记。'), TC, g('B', 'Fazıl Mustafa and Amcazade Hüseyin Köprülü\'s reforms.', '法泽尔·穆斯塔法与阿姆贾扎德·侯赛因·柯普吕律之改革。'), SC),
           CC(g('B', 'Tulip Period commerce and tax-farm finance.', '郁金香时代之商业与包税财政。'), g('C', 'Won at the Pruth (1711); lost to Russia (1774).', '普鲁特河获胜（1711年）；败于俄国（1774年）。'),
              g('B', 'Tulip Period architecture and Müteferrika\'s press (1727).', '郁金香时代建筑与穆特费里卡印刷所（1727年）。'), TC, g('C', 'Provincial ayan notables gained power.', '地方阿扬显贵坐大。'), SC),
           CC(g('C', 'Trade lost to European merchants; currency debasement.', '贸易失于欧洲商人；货币贬值。'), g('C', 'Lost Greece and Navarino; the new army from 1826.', '失希腊与纳瓦里诺；1826年起新军。'),
              g('B', 'Reform schools and the first official gazette (1831).', '改革学校与首份官报（1831年）。'), g('C', 'European drill and arms adopted late.', '较晚采用欧式操典与武器。'),
              g('B', 'Mahmud II crushed the Janissaries and the ayans.', '马哈茂德二世铲除耶尼切里与阿扬。'), SC),
           CC(g('B', 'Free trade, railways and foreign loans.', '自由贸易、铁路与外债。'), g('B', 'On the winning side in the Crimean War.', '克里米亚战争中站在胜方。'), g('B', 'Press, theatre and Tanzimat literature.', '报刊、戏剧与坦齐马特文学。'),
              g('B', 'Telegraph (1855) and steamships.', '电报（1855年）与汽船。'), g('B', 'Tanzimat codes, councils and vilayet law (1864).', '坦齐马特法典、议事会与省法（1864年）。'), g('B', 'Legal equality proclaimed (1856).', '宣布法律平等（1856年）。')),
           CC(g('D', 'Default of 1875 and war ruin.', '1875年违约与战争破坏。'), g('D', 'Lost the Russo-Turkish War; Russians near Istanbul.', '俄土战争失败；俄军逼近伊斯坦布尔。'), g('B', 'The constitutional press.', '立宪派报刊。'),
              g('B', 'Telegraph and rail network.', '电报与铁路网。'), g('B', 'First constitution and elected parliament.', '首部宪法与民选议会。'), g('C', 'Refugees and massacres in the Balkans.', '巴尔干难民与屠杀。')),
           CC(g('C', 'Public Debt Administration controlled revenues.', '国债管理局控制财政收入。'), g('C', 'Won the war of 1897 against Greece.', '1897年胜希腊。'), g('B', 'Schools and universities expanded.', '学校与大学扩充。'),
              g('B', 'Hejaz and Baghdad railways begun.', '汉志与巴格达铁路开工。'), g('C', 'Police-state autocracy with censorship.', '审查下之警察国家专制。'), g('D', 'Hamidian massacres of Armenians (1894–1896).', '哈米德屠杀亚美尼亚人（1894—1896年）。')),
           CC(g('C', 'War economy and deportations.', '战时经济与驱逐。'), g('C', 'Lost the Balkan wars; held Gallipoli.', '巴尔干战争失败；守住加里波利。'), g('B', 'Turkish nationalist literature and press.', '土耳其民族主义文学与报刊。'),
              g('B', 'Modern army with German advisers.', '德国顾问协助之现代军队。'), g('C', 'Parliament under Unionist dominance after 1913.', '1913年后议会受联合派主导。'), g('D', 'The Armenian genocide.', '亚美尼亚种族灭绝。')),
           CC(g('D', 'Occupation and collapse of revenues.', '占领与财政崩溃。'), g('D', 'Army disarmed under the armistice.', '停战下军队被解除武装。'), CU, TC, g('D', 'Istanbul government under Allied occupation.', '协约国占领下之伊斯坦布尔政府。'),
              g('D', 'War, refugees and famine.', '战争、难民与饥荒。'))]
RT[KHZ] = [CC(g('C', 'Tolls on the Baghdad road; marsh farming.', '巴格达道路通行税；沼泽农业。'), LOCW, CU, TC, g('C', 'Tribal shaykhs; khan under Abbas I.', '部落谢赫；阿拔斯一世所封之汗。'), SC)]
RT[BKH] = [CC(g('C', 'Date oases and the Gulf trade of al-Qatif.', '椰枣绿洲与盖蒂夫之海湾贸易。'), g('B', 'Expelled the Ottoman garrison (1670).', '逐奥斯曼驻军（1670年）。'), CU, TC, KGV, SC),
           CC(g('C', 'Al-Hasa\'s oases and caravan trade.', '哈萨绿洲与商队贸易。'), g('C', 'Raided Najd; failed before Diriyah.', '袭掠纳季德；败于迪里耶城下。'), CU, TC, KGV, SC),
           CC(AGR, g('D', 'Lost al-Hasa to the Saudis.', '哈萨失于沙特。'), CU, TC, WEAK, SC)]
RT[BAH] = [CC(AGR, LOCW, CU, TC, KGV, SC),
           CC(AGR, VAS, CU, TC, g('C', 'Emirs chosen within the house under Ottoman confirmation.', '于本家中择立、经奥斯曼确认之埃米尔。'), SC),
           CC(AGR, LOCW, g('C', 'The Qubehan school and library at Amadiya.', '阿马迪耶之古贝罕学校与图书馆。'), TC, KGV, SC)]
RT[BAB] = [CC(AGR, LOCW, CU, TC, KGV, SC),
           CC(g('C', 'Sulaymaniyah\'s new bazaar.', '苏莱曼尼亚新市场。'), LOCW, g('B', 'Sorani poetry at the Baban court (Nali, Salim).', '巴班宫廷之索拉尼诗歌（纳利、萨利姆）。'), TC, KGV, SC)]
RT[SOR] = [CC(AGR, g('B', 'A paid army of musketeers took Erbil and Amadiya.', '领饷火枪军取埃尔比勒与阿马迪耶。'), CU, g('C', 'A gun foundry at Rawanduz.', '拉万杜兹铸炮厂。'), g('C', 'Personal rule of the mir.', '米尔之个人统治。'),
              g('D', 'Massacres of the Yazidis (1832).', '屠杀雅兹迪人（1832年）。'))]
RT[MAM] = [CC(g('C', 'Basra trade; the Company agency (1763).', '巴士拉贸易；公司代理处（1763年）。'), LOCW, CU, TC, g('B', 'A self-perpetuating mamluk household administration.', '自我延续之马穆鲁克家族行政。'), SC),
           CC(g('B', 'Commerce with Europe; a British resident (1798).', '与欧洲通商；英国驻扎官（1798年）。'), LOCW, CU, TC, g('B', 'Sulayman curbed the Janissaries and factions.', '苏莱曼抑制耶尼切里与诸派系。'), SC),
           CC(g('C', 'Canals cleared, but plague and floods.', '疏浚运河，然有瘟疫与洪水。'), g('C', 'Repelled Wahhabi raids; fought Persia (1821–1823).', '击退瓦哈比袭扰；与波斯交战（1821—1823年）。'),
              g('C', 'Iraq\'s first press under Dawud.', '达乌德时伊拉克首家印刷所。'), TC, g('B', 'Dawud\'s reformed administration and army.', '达乌德改革之行政与军队。'), g('D', 'The plague and famine of 1831.', '1831年之瘟疫与饥荒。'))]
RT[ZAH] = [CC(g('C', 'Cotton farming round Tiberias.', '提比里亚一带之棉花种植。'), LOCW, CU, TC, g('C', 'A shaykh\'s family rule through tax farms.', '谢赫家族经包税地统治。'), SC),
           CC(g('B', 'Monopoly of the cotton trade with the French at Acre.', '于阿卡垄断与法国人之棉花贸易。'), g('B', 'Won at Lake Hula; took Jaffa and Sidon (1771).', '胜于胡拉湖；取雅法与西顿（1771年）。'), CU, TC,
              g('C', 'Personal rule shared with rebellious sons.', '与叛逆诸子分享之个人统治。'), g('B', 'Order, light taxes and welcome to settlers.', '秩序、轻税与欢迎移民。'))]
RSRC = {OTT: OSRC, KHZ: KSRC, BKH: BSRC, BAH: BASRC, BAB: BBSRC, SOR: SOSRC, MAM: MSRC, ZAH: ZSRC}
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
an = next(r for r in d.t['ratings'] if r['scope_id'] == 'P00621-02')
assert [an[k] for k in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')] == ['A', 'S', 'A', 'B', 'A', 'B'], an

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
