"""S209 — S3-G06-B23: Safavid, Afsharid, Zand and Qajar Iran (1501–1925); the Caucasian khanates; Ardalan.
The Safavid (P00761), Afsharid (P00879), Zand (P00886) and Qajar (P00903) polities re-phased with dated attributes; nine Caucasian khanates
added (C223: Erivan, Karabakh, Ganja, Shaki, Shirvan, Quba, Baku, Talysh, Nakhchivan) and two contenders of 1747–1763 (C226/C224: Azad Khan's
Azerbaijan, Fath-Ali Khan Afshar's Urmia); Ardalan (C196, R5), the Qara Bayat amirdom (C225), the khanates of Iranian Azerbaijan (C224), Javad
and Salyan, and the Kazakh, Shamshadil and Borchaly sultanates (C223) tested and recorded.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S209-G06-B23.md. Template: changes/S208_G06_B22b.py.
West Asia Rules R1–R8 (standards v1.51). Vassals keeping their own succession and wars: S30 / v1.21 (the Rus model); a foreign choice of an
outsider fails V1, foreign backing of a prince of the house is investiture; a restoration after more than 25 years is a new polity; titles do not
change a polity (v1.10); figurehead sovereigns beside an effective ruler as in S181 (Bukhara's Manghit ataliqs); khanates end at their own treaty
accepting Russian suzerainty (I2, as Imereti, Mingrelia and Guria in S208).
Batch size: 10 legacy phases and 31 legacy ruler rows; 36 phases and about 180 ruler rows after the script (within W1).

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Safavid Iran 1722–1729 (P00761): 'a' one span 1501–1736 — Tahmasp II, proclaimed at Qazvin (10 November 1722), kept a court, an army and
     the Safavid coinage in the north until Nader restored him at Isfahan (1729) | 'b' a gap 1722–1729 (the Hotaks at Isfahan, P00862).
  D2 Zand Iran (P00886): 'a' from 1750 — the regime of the Safavid figurehead Ismail III, enthroned at Isfahan on 29 June 1750 by Ali Mardan Khan
     Bakhtiari and Karim Khan (Iranica, Perry), with Ali Mardan (1750–1751) and Karim Khan (1751–1779) as effective rulers (S181 model) |
     'b' from 1751 with Karim Khan as the ruling vakil (role monarch) and Ismail III only in the notes.
  D3 Afsharid end (P00879): 'a' 1796 — Agha Mohammad Khan took Mashhad and Shahrokh died; Nader Mirza's return (1797–1803) was as a Qajar
     governor (he submitted in 1798) | 'b' a second span 1797–1803 under Nader Mirza.
  D4 Qajar Iran start (P00903): 'a' a first span c. 1747–1759 under Mohammad Hasan Khan Qajar at Astarabad (sovereign, coins in his name at
     Isfahan and Tabriz), a gap 1759–1779, and from 1779 when Agha Mohammad Khan escaped Shiraz and took Mazandaran (Iranica: r. 1779–97);
     a restoration within 25 years is the same polity | 'b' from 1779 only (Mohammad Hasan Khan's state recorded) | 'c' from 1789 (enthronement).
  D5 The contenders of 1752–1763: 'a' Azad Khan's Azerbaijan (1752–1757) and Fath-Ali Khan Afshar's Urmia (1759–1763) added | 'b' recorded.
  D6 Khanate ends: 'a' each khanate's own submission to Russia (I2): Ganja 1804 (stormed), Karabakh and Shaki 1805 (Kurekchay and the Shaki
     treaty), Shirvan 1806 (6 January), Baku and Quba 1806 (conquest), Talysh 1802 (protectorate); nominal ends to the abolitions (1819–1828) |
     'b' to the abolitions (Karabakh 1822, Shaki 1819, Shirvan 1820, Talysh 1828).
  D7 Erivan: 'a' 1755–1795 and 1797–1805 — the khans before 1755 were installed by Heraclius II and Azad Khan, Agha Mohammad replaced Mohammad
     Khan with his own brother (1795–1797), and from 1805 the shahs appointed outside governors (V1) | 'b' one span 1747–1805.
  D8 Ardalan (C196, R5): 'a' recorded `defer` — the Safavid valis of Kurdistan were often outsiders appointed by the shahs (1540, 1568, 1576,
     1682–1688, 1702–1711; fails V1 in those years) and no dated wali list for 1747–1867 was read | 'b' added c. 1750–1867 from the walis Iranica
     names (Khosrow Khan 1754–1789, Aman-Allah Khan 1799–1824), certainty disputed.

Run from the repo root:  python changes/S209_G06_B23.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S209')
SAF, AFS, ZND, QAJ = ('P00761', 'P00879', 'P00886', 'P00903')
LEGA = [SAF, AFS, ZND, QAJ]
DATE = '2026-11-18'
W = 'enwiki'
RU = 'ruwiki'
WA = 'reg.west_asia'
OTT, RUS, HOT, DUR, KK, KAK, GEO, PAH = ('P00621', 'P00600', 'P00862', 'P00883', 'P00890', 'P01411', 'P00445', 'P01094')
TAG = ('S3-G06-B23 (S209): ', 'S3-G06-B23（S209）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

IZ, IAF, IGA, BSH, BAM, UPH, IBA, SNU = ('iranica_zand_dynasty', 'iranica_afsharids', 'iranica_ganja', 'bournoutian_sheki_1819', 'britannica_agha_mohammad',
                                        'uph_safavid_1722', 'iranica_bani_ardalan', 'snuac_ardalan_sharafnama')
for args in [
        (IZ, 'Encyclopaedia Iranica, "Zand dynasty" (J. R. Perry; read through search extracts)', 'https://iranicaonline.org/articles/zand-dynasty', DATE,
         'Search extracts: the dynasty ruled Persia except Khorasan 1751–94 until the founding of the Qajar dynasty by Āqā Moḥammad Khan (r. 1779–97); Karim Khan with ʿAli-Mardān '
         'Khan captured Isfahan in 1750 and installed the Safavid puppet Esmāʿil III (r. 1750–65, d. 1773).'),
        (IAF, 'Encyclopaedia Iranica, "Afsharids" (E. Tucker; read through a search extract)', 'https://www.iranicaonline.org/?p=1324', DATE,
         'Search extract: after the fall of Isfahan (1722) Ṭahmāsb, son of Solṭān Ḥosayn, escaped to Qazvin and was proclaimed Shah Ṭahmāsb II; the Moghan assembly proclaimed Nāder (1736).'),
        (IGA, 'Encyclopaedia Iranica, "Ganja" (read through a search extract)', 'https://www.iranicaonline.org/?p=2793', DATE,
         'Search extract: Tsitsianov captured the citadel of Ganja on 15 January 1804; Jawād Khan Qājār Ziādlu was killed.'),
        (BSH, 'G. A. Bournoutian, The 1819 Russian Survey of the Khanate of Sheki (Mazda Publishers; read through the publisher\'s overview)',
         'https://mazdapublishers.com/book/the-1819-russian-survey-of-the-khanate-of-sheki', DATE,
         'Overview: on 26 May 1805 Ebrahim Khan of Karabagh signed a treaty swearing loyalty to the Russian emperor; on 6 January 1806 Mostafa Khan of Shirvan submitted.'),
        (BAM, 'Encyclopaedia Britannica, "Āghā Moḥammad Khān" (read through a search extract)', 'https://www.britannica.com/biography/Agha-Mohammad-Khan', DATE,
         'Search extract: by 1786, when Tehran was made the capital, he was the dominant political figure in northern Iran.'),
        (UPH, 'Historia i Świat (Siedlce University), article on Safavid Iran and Russia 1722–1735 (read through a search extract)',
         'https://czasopisma.uph.edu.pl/historiaswiat/article/download/4062/3735/10187', DATE,
         'Search extract: Tahmasp II proclaimed himself shah in November 1722 with the support of 800 Qajars; for the next seven years (1722–1729) the Safavids retained power in the '
         'northern parts of the country and did not recognise the Russian (1723) or Russo-Ottoman (1724) treaties.'),
        (IBA, 'Encyclopaedia Iranica, "Banī Ardalān" (P. Oberling, 1988)', 'https://www.iranicaonline.org/?p=6681', DATE,
         'Read with the web-fetch tool: Bābā Ardalān (undated), Tīmūr Khan (under Ṭahmāsb I), Khan Aḥmad Khan (sent by ʿAbbās I, 1615), Sobḥānverdī Khan (wālī under Nāder), '
         'Ḵosrow Khan (1754–89), Amān-Allāh Khan (1799–1824); the province lost its autonomy in 1284/1867–68, when Nāṣer-al-Dīn Shah appointed Farhād Mīrzā governor.'),
        (SNU, 'Seoul National University Asia Center, journal article on the Ardalan family and its strongholds (Korean; read through a search extract)',
         'https://snuac.snu.ac.kr/2015_snuac/wp-content/uploads/2024/05/07_자유주제_최남섭_3교.pdf', DATE,
         'Search extract: the Sharafnama (1597) lists the Ardalan house as the first of the autonomous houses that held the khutba and struck coin in the ruler\'s name without '
         'becoming a sultanate (Bitlīsī 1998, p. 82).')]:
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
        ('place.qazvin', 'Qazvin', '加兹温', 'IRN', '36.28861111', '50.00694444', 'Q181578', 'Safavid capital 1555–1598; Tahmasp II proclaimed there (1722)', '1555—1598年萨非都城；塔赫马斯普二世于此称沙（1722年）'),
        ('place.urmia', 'Urmia', '乌尔米耶', 'IRN', '37.54388889', '45.06472222', 'Q179665', 'Seat of the Afshar khans of Urmia and of Azad Khan', '乌尔米耶阿夫沙尔诸汗与阿扎德汗之驻地'),
        ('place.shusha', 'Shusha', '舒沙', 'AZE', '39.75833333', '46.74833333', 'Q158903', 'Panahabad, the fortress capital of the khans of Karabakh from the 1750s', '帕纳哈巴德，1750年代起卡拉巴赫诸汗之要塞都城'),
        ('place.quba', 'Quba', '库巴', 'AZE', '41.35972222', '48.5125', 'Q647982', 'Seat of the khans of Quba', '库巴诸汗之驻地'),
        ('place.lankaran', 'Lankaran', '连科兰', 'AZE', '38.75361111', '48.85111111', 'Q228811', 'Seat of the khans of Talysh', '塔雷什诸汗之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=q, source=W,
               note_en=nen, note_zh=nzh)
for pid_, lat, lon, q, nen, nzh in [
        ('place.mashhad', '36.32638889', '59.54333333', 'Q121157', 'Capital of Nader Shah and the Afsharids', '纳迪尔沙与阿夫沙尔王朝之都城'),
        ('place.tehran', '35.6889', '51.3897', 'Q3616', 'Capital of the Qajars from 1786', '1786年起卡扎尔王朝之都城'),
        ('place.yerevan', '40.17777778', '44.51277778', 'Q1953', 'Erivan, seat of the khans and sardars of Erivan', '埃里温，埃里温诸汗与总督之驻地'),
        ('place.shaki', '41.19194444', '47.17055556', 'Q234783', 'Shaki (Nukha from 1772), seat of the khans of Shaki', '舍基（1772年起努哈），舍基诸汗之驻地')]:
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=q, source=W, note_en=nen, note_zh=nzh, reason='coordinates and QID (enwiki API)')
d.add_term('ethnic_groups', id='eth.talysh', en='Talysh', zh='塔雷什', parent='eth.iranian_peoples', level='people', wikidata='Q1361998', source=W)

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

# ------------------------------------------------------------------ 1. Safavid Iran (P00761; D1 a: one span to 1736)
SSRC = 'enwiki;' + IAF + ';' + UPH
S1 = ('The Guarded Domains of Iran under the Safavid shahs, sheikhs of the Safavid order of Ardabil, with the Qizilbash Turkoman tribes as their army. Starts in 1501, '
      'when Ismail, having beaten the Aq Qoyunlu at Sharur, entered Tabriz and was crowned shah, proclaiming Twelver Shiism the religion of the state. Capitals Tabriz, '
      'Qazvin (1555) and Isfahan (1598). Isfahan fell to Mahmud Hotak on 23 October 1722 (P00862), but Tahmasp II, proclaimed shah at Qazvin on 10 November 1722, kept a '
      'court, an army, the coinage and foreign recognition in the north (Mazandaran, Astarabad, Khorasan) until Nader restored him at Isfahan in 1729 (D1 a: one span). '
      'Nader deposed Tahmasp (1732) and ruled as regent for the infant Abbas III. Ends in 1736, when the assembly on the Mughan plain proclaimed Nader shah (8 March 1736; '
      'P00879). ' + T_A[0] + '1501 (the Safavid chronicles; coins of Ismail I).')
S1z = ('萨非诸沙治下之“伊朗保守王国”，萨非王室出自阿尔达比勒之萨非教团，以红头（齐兹尔巴什）突厥曼诸部为军。1501年为始：伊斯玛仪于沙鲁尔败白羊王朝，入大不里士称沙，宣布十二伊玛目什叶派为国教。'
       '都大不里士、加兹温（1555年）与伊斯法罕（1598年）。1722年10月23日伊斯法罕陷于马哈茂德·霍塔克（P00862），然塔赫马斯普二世1722年11月10日于加兹温称沙，于北方（马赞德兰、阿斯塔拉巴德、呼罗珊）'
       '保有宫廷、军队、钱币与外国承认，至1729年纳迪尔复其位于伊斯法罕（D1 a：一段）。纳迪尔1732年废塔赫马斯普，为幼主阿拔斯三世摄政。1736年终：穆甘草原大会推纳迪尔为沙（1736年3月8日；P00879）。'
       + T_A[1] + '1501年（萨非编年史；伊斯玛仪一世钱币）。')
SPN(SAF, 1, SSRC, S1, S1z, start=1501, end=1736, start_precision='exact', end_precision='exact')
d.set_polity(SAF, enwiki='Safavid Iran', wikidata='Q18234383', present_day_codes='IRN;AZE;ARM;GEO;IRQ;AFG', source=W)
rp(SAF, [P(1501, 1524, 'Ismail I', '伊斯玛仪一世',
           'From the coronation at Tabriz (1501): the conquest of Iran and Iraq, the war with the Uzbeks (Merv, 1510), Chaldiran (1514), until Ismail\'s death (1524).',
           '自大不里士加冕（1501年）起：征服伊朗与伊拉克，与乌兹别克之战（梅尔夫，1510年），查尔迪兰（1514年），至伊斯玛仪卒（1524年）止。'),
         P(1524, 1576, 'Tahmasp I', '塔赫马斯普一世',
           'From Tahmasp I\'s accession (1524): the Qizilbash regency, the Ottoman invasions, Amasya (1555), the move to Qazvin and the Georgian wars, until his death (1576).',
           '自塔赫马斯普一世即位（1524年）起：红头摄政，奥斯曼入侵，阿马西亚（1555年），迁都加兹温与格鲁吉亚之战，至其卒（1576年）止。'),
         P(1576, 1587, 'Ismail II and Mohammad Khodabanda', '伊斯玛仪二世与穆罕默德·霍达班达',
           'From Ismail II\'s accession (1576): the purge of the princes, the Qizilbash civil war, the Ottoman conquest of the Caucasus and Tabriz (1578–1585) and the Uzbek raids, until Abbas I\'s accession (1587).',
           '自伊斯玛仪二世即位（1576年）起：清洗诸王子，红头内战，奥斯曼征高加索与大不里士（1578—1585年），乌兹别克袭扰，至阿拔斯一世即位（1587年）止。'),
         P(1587, 1629, 'Abbas I', '阿拔斯一世',
           'From Abbas I\'s accession (1587): the ghulam army, Isfahan the capital (1598), the reconquest of Tabriz (1603), Hormuz (1622) and Baghdad (1623), the silk trade, until his death (1629).',
           '自阿拔斯一世即位（1587年）起：古拉姆军，伊斯法罕为都（1598年），收复大不里士（1603年），霍尔木兹（1622年）与巴格达（1623年），丝绸贸易，至其卒（1629年）止。'),
         P(1629, 1666, 'Safi and Abbas II', '萨菲与阿拔斯二世',
           'From Safi\'s accession (1629): the loss of Baghdad and the Treaty of Zuhab (1639), Kandahar retaken (1648), Abbas II\'s court, until his death (1666).',
           '自萨菲即位（1629年）起：失巴格达与佐哈布条约（1639年），收复坎大哈（1648年），阿拔斯二世之宫廷，至其卒（1666年）止。'),
         P(1666, 1722, 'Suleiman I and Soltan Hoseyn', '苏莱曼一世与苏丹·侯赛因',
           'From Suleiman I\'s accession (1666): the long peace, court rule by the harem and eunuchs, the Baluch and Afghan revolts (Kandahar 1709), until the fall of Isfahan (1722).',
           '自苏莱曼一世即位（1666年）起：长期和平，后宫与宦官主政，俾路支与阿富汗之叛（坎大哈1709年），至伊斯法罕陷落（1722年）止。'),
         P(1722, 1732, 'Tahmasp II', '塔赫马斯普二世',
           'From the fall of Isfahan (1722): Tahmasp II in the north, the Russian and Ottoman invasions, Nader\'s rise (1726), Damghan and the recovery of Isfahan (1729), until Nader deposed him (1732).',
           '自伊斯法罕陷落（1722年）起：塔赫马斯普二世据北方，俄国与奥斯曼入侵，纳迪尔崛起（1726年），达姆甘与收复伊斯法罕（1729年），至纳迪尔废之（1732年）止。'),
         P(1732, 1736, 'Abbas III under Nader', '纳迪尔辅政下之阿拔斯三世',
           'From Tahmasp II\'s deposition (1732): Nader as regent for the infant Abbas III, the Ottoman war and the recovery of the Caucasus (1735), until the Mughan assembly (1736).',
           '自塔赫马斯普二世被废（1732年）起：纳迪尔为幼主阿拔斯三世摄政，与奥斯曼之战与收复高加索（1735年），至穆甘大会（1736年）止。')],
   src=SSRC)

# ------------------------------------------------------------------ 1b. Afsharid Iran (P00879; D3 a: ends 1796)
ASRC = 'enwiki;' + IAF
A1 = ('The Guarded Domains of Iran under Nader Shah of the Afshar tribe and his heirs, with its capital at Mashhad. Starts in 1736, when the assembly on the Mughan plain '
      'proclaimed Nader shah (8 March 1736) in place of the Safavid Abbas III, whose regent he had been; Nader took Kandahar (1738), sacked Delhi (1739), forced Bukhara and '
      'Khiva to submit (1740) and fought the Ottomans and the Lezgins. After his murder (20 June 1747) Adel Shah, Ebrahim and Shahrokh fought for the throne, and from 1750 '
      'Shahrokh ruled only western Khorasan from Mashhad, a vassal of Ahmad Shah Durrani from 1751 (P00883). Ends in 1796, when Agha Mohammad Khan Qajar took Mashhad and '
      'Shahrokh died of the tortures inflicted to reveal Nader\'s treasure (D3 a: his son Nader Mirza, back in Mashhad from 1797, submitted to Fath-Ali Shah in 1798 and was '
      'executed in 1803). ' + T_A[0] + '1736 (the Jahangosha-ye Naderi; coins of Nader Shah).')
A1z = ('阿夫沙尔部纳迪尔沙及其后嗣治下之“伊朗保守王国”，都马什哈德。1736年为始：穆甘草原大会推纳迪尔为沙（1736年3月8日），代其所辅之萨非阿拔斯三世；纳迪尔取坎大哈（1738年），劫德里（1739年），'
       '迫布哈拉与希瓦臣服（1740年），与奥斯曼及列兹金人交战。其遇刺（1747年6月20日）后阿德尔沙、易卜拉欣与沙哈鲁争位，1750年起沙哈鲁仅自马什哈德治西呼罗珊，1751年起为艾哈迈德沙·杜兰尼之附庸（P00883）。'
       '1796年终：阿迦·穆罕默德汗·卡扎尔取马什哈德，沙哈鲁因被拷问纳迪尔宝藏而死（D3 a：其子纳迪尔·米尔扎1797年起返马什哈德，1798年降法特赫-阿里沙，1803年被处死）。'
       + T_A[1] + '1736年（《纳迪尔征服世界史》；纳迪尔沙钱币）。')
SPN(AFS, 1, ASRC, A1, A1z, start=1736, end=1796, start_precision='exact', end_precision='exact')
d.set_polity(AFS, enwiki='Afsharid Iran', wikidata='Q63149558', present_day_codes='IRN;AFG;AZE;ARM;GEO;TKM', source=W)
rp(AFS, [P(1736, 1747, 'Nader Shah', '纳迪尔沙',
           'From the Mughan assembly (1736): Kandahar (1738), Karnal and Delhi (1739), Bukhara and Khiva (1740), the Dagestan and Ottoman wars, the revolts against his taxes, until his murder (1747).',
           '自穆甘大会（1736年）起：坎大哈（1738年），卡尔纳尔与德里（1739年），布哈拉与希瓦（1740年），达吉斯坦与奥斯曼之战，抗其苛税之诸叛，至其遇刺（1747年）止。'),
         P(1747, 1750, 'The war of succession', '继位之战',
           'From Nader\'s murder (1747): Adel Shah, Ebrahim\'s rising, Shahrokh\'s enthronement at Mashhad (1748), the Safavid Suleiman II (1750), until Shahrokh\'s restoration (1750).',
           '自纳迪尔遇刺（1747年）起：阿德尔沙，易卜拉欣起兵，沙哈鲁于马什哈德即位（1748年），萨非之苏莱曼二世（1750年），至沙哈鲁复位（1750年）止。'),
         P(1750, 1796, 'Shahrokh\'s Khorasan', '沙哈鲁之呼罗珊',
           'From Shahrokh\'s restoration (1750): the blind shah at Mashhad, the Durrani sieges and suzerainty (1751–1754), the feuds of his sons Nasrollah and Nader Mirza, until the Qajar capture of Mashhad (1796).',
           '自沙哈鲁复位（1750年）起：马什哈德之盲沙，杜兰尼之围城与宗主（1751—1754年），其子纳斯鲁拉与纳迪尔·米尔扎之争，至卡扎尔取马什哈德（1796年）止。')],
   src=ASRC)

# ------------------------------------------------------------------ 1c. Zand Iran (P00886; D2 a: from 1750, the figurehead model)
ZSRC = 'enwiki;' + IZ
Z1 = ('Western and southern Iran under the Zand chiefs of the Lak tribe, ruling in the name of the Safavid figurehead Ismail III. Starts in 1750, when Ali Mardan Khan '
      'Bakhtiari and Karim Khan Zand took Isfahan and enthroned the Safavid prince Abu Turab as Ismail III (29 June 1750; Iranica: Karim Khan with Ali Mardan captured '
      'Isfahan in 1750 and installed the puppet); Karim defeated Ali Mardan (1751) and ruled as vakil (deputy), beating the other contenders, Azad Khan (1757), Mohammad '
      'Hasan Khan Qajar (1759) and Fath-Ali Khan Afshar (1763), and made Shiraz his capital. Ismail III, kept at Abadeh, died in 1773 and the throne was left empty (D2 a; the '
      'title does not change the polity, v1.10). After Karim\'s death (1779) his kinsmen fought each other. Ends in 1794, when Agha Mohammad Khan took Kerman and captured '
      'Lotf Ali Khan (November 1794). ' + T_A[0] + '1750 (coins of Ismail III; Golestaneh and Musavi Nami).')
Z1z = ('拉克部赞德诸首领以萨非傀儡伊斯玛仪三世之名统治之伊朗西部与南部。1750年为始：阿里·马尔丹汗·巴赫蒂亚里与卡里姆汗·赞德取伊斯法罕，立萨非王子阿布·图拉卜为伊斯玛仪三世（1750年6月29日；'
       '《伊朗百科全书》：卡里姆汗偕阿里·马尔丹1750年取伊斯法罕，立傀儡）；卡里姆1751年败阿里·马尔丹，以瓦基勒（摄政）身份统治，先后击败阿扎德汗（1757年）、穆罕默德·哈桑汗·卡扎尔（1759年）与'
       '法特赫-阿里汗·阿夫沙尔（1763年），以设拉子为都。伊斯玛仪三世幽居阿巴德，1773年卒，王位遂虚（D2 a；称号不改变政权，v1.10）。卡里姆卒（1779年）后其族人互斗。1794年终：阿迦·穆罕默德汗取克尔曼，'
       '擒卢特夫·阿里汗（1794年11月）。' + T_A[1] + '1750年（伊斯玛仪三世钱币；戈列斯塔内与穆萨维·纳米）。')
SPN(ZND, 1, ZSRC, Z1, Z1z, start=1750, end=1794, start_precision='exact', end_precision='exact')
d.set_polity(ZND, enwiki='Zand dynasty', wikidata='Q97629053', present_day_codes='IRN;IRQ', source=W)
rp(ZND, [P(1750, 1763, 'The contest for western Iran', '争夺伊朗西部',
           'From Ismail III\'s enthronement (1750): Ali Mardan\'s fall (1751), the wars with Azad Khan, Mohammad Hasan Khan Qajar and Fath-Ali Khan Afshar, until the surrender of Urmia (1763).',
           '自伊斯玛仪三世即位（1750年）起：阿里·马尔丹之败（1751年），与阿扎德汗、穆罕默德·哈桑汗·卡扎尔及法特赫-阿里汗·阿夫沙尔之战，至乌尔米耶投降（1763年）止。'),
         P(1763, 1779, 'Karim Khan the Vakil at Shiraz', '设拉子之瓦基勒卡里姆汗',
           'From Urmia (1763): the capital at Shiraz, the khans of the Caucasus and Kurdistan as tributaries, the East India Company at Bushehr, Basra taken (1776), until Karim\'s death (1779).',
           '自乌尔米耶（1763年）起：都设拉子，高加索与库尔德斯坦诸汗纳贡，东印度公司驻布什尔，取巴士拉（1776年），至卡里姆卒（1779年）止。'),
         P(1779, 1794, 'The Zand succession wars', '赞德继位之战',
           'From Karim\'s death (1779): Zaki Khan, Sadeq, Ali-Morad, Jafar and Lotf Ali Khan, the loss of the north to Agha Mohammad Khan, Shiraz lost (1792), until Kerman (1794).',
           '自卡里姆卒（1779年）起：扎基汗、萨迪克、阿里·穆拉德、贾法尔与卢特夫·阿里汗，北方失于阿迦·穆罕默德汗，失设拉子（1792年），至克尔曼（1794年）止。')],
   src=ZSRC)

# ------------------------------------------------------------------ 1d. Qajar Iran (P00903; D4 a: c. 1747–1759, gap, from 1779)
QSRC = 'enwiki;' + IZ + ';' + BAM
Q1 = ('The Guarded Domains of Iran under the Qajar chiefs of the Qoyunlu branch of Astarabad. Starts c. 1747, when Mohammad Hasan Khan Qajar seized Astarabad on Nader '
      'Shah\'s death; he held Astarabad, Mazandaran and Gilan, defeated Azad Khan (1757), took Tabriz and Isfahan and struck gold coins in his own name there, but fell at '
      'Astarabad against the Zand army (1759). Certainty disputed: his state is counted as the first span of the Qajar polity (D4 a; a restoration within 25 years). '
      + T_A[0] + 'c. 1747 (coins of Mohammad Hasan Khan; Golestaneh).')
Q1z = ('阿斯塔拉巴德卡扎尔部科云卢支诸首领治下之“伊朗保守王国”。约1747年为始：纳迪尔沙卒，穆罕默德·哈桑汗·卡扎尔据阿斯塔拉巴德；其据阿斯塔拉巴德、马赞德兰与吉兰，败阿扎德汗（1757年），取大不里士与伊斯法罕，'
       '于其地以己名铸金币，1759年于阿斯塔拉巴德败亡于赞德军。确定性存疑：其国计为卡扎尔政权之第一段（D4 a；25年内之复国）。' + T_A[1] + '约1747年（穆罕默德·哈桑汗钱币；戈列斯塔内）。')
Q2 = ('After a gap (1759–1779: Astarabad under Zand governors; Mohammad Hasan\'s sons hostages at Shiraz), Agha Mohammad Khan, his eldest son, escaped from Shiraz on Karim '
      'Khan\'s death (1779) and took Mazandaran and Astarabad (Iranica: Āqā Moḥammad Khan, r. 1779–97); he made Tehran his capital (1786), was enthroned (1789), destroyed '
      'the Zands (1794), took Mashhad and was crowned (1796). His heirs lost the Caucasus to Russia (Gulistan 1813, Turkmenchay 1828) and, after the Constitutional '
      'Revolution (1906), ruled as constitutional monarchs. Ends in 1925, when the Majlis deposed Ahmad Shah and the dynasty (31 October 1925; P01094).')
Q2z = ('经中断（1759—1779年：阿斯塔拉巴德归赞德总督；穆罕默德·哈桑诸子为质于设拉子）后，其长子阿迦·穆罕默德汗于卡里姆汗卒时（1779年）自设拉子逃归，据马赞德兰与阿斯塔拉巴德（《伊朗百科全书》：阿迦·穆罕默德汗，'
       '1779—1797年在位）；其以德黑兰为都（1786年），即位（1789年），灭赞德（1794年），取马什哈德并加冕（1796年）。其后嗣失高加索于俄国（古利斯坦1813年、土库曼恰伊1828年），立宪革命（1906年）后为立宪君主。'
       '1925年终：议会废艾哈迈德沙及其王朝（1925年10月31日；P01094）。')
SPN(QAJ, 1, QSRC, Q1, Q1z, start=1747, end=1925, start_precision='circa', end_precision='exact', certainty='disputed')
d.add_gap(QAJ, last_year=1759, resume_year=1779, source=QSRC, reason_en='D4 a: Mohammad Hasan Khan killed (1759); Agha Mohammad Khan escaped Shiraz (1779)', note_en=Q2, note_zh=Q2z)
d.set_span(QAJ, 2, certainty='probable', source=QSRC)
d.set_polity(QAJ, enwiki='Qajar Iran', wikidata='Q63158027', founder_en='Mohammad Hasan Khan Qajar', founder_zh='穆罕默德·哈桑汗·卡扎尔', present_day_codes='IRN;AZE;ARM', source=W)
rp(QAJ, [P(1747, 1759, 'Mohammad Hasan Khan', '穆罕默德·哈桑汗',
           'From the seizure of Astarabad (c. 1747): Karim Khan\'s siege repelled (1751), Azad Khan defeated (1757), Tabriz and Isfahan taken, the march on Shiraz, until his death at Astarabad (1759).',
           '自据阿斯塔拉巴德（约1747年）起：击退卡里姆汗之围（1751年），败阿扎德汗（1757年），取大不里士与伊斯法罕，进军设拉子，至其死于阿斯塔拉巴德（1759年）止。'),
         P(1779, 1797, 'Agha Mohammad Khan', '阿迦·穆罕默德汗',
           'From the escape from Shiraz (1779): Mazandaran and Gilan, Tehran the capital (1786), the enthronement (1789), Kerman (1794), Tiflis (1795), Mashhad and the coronation (1796), until his murder at Shusha (1797).',
           '自逃离设拉子（1779年）起：马赞德兰与吉兰，德黑兰为都（1786年），即位（1789年），克尔曼（1794年），第比利斯（1795年），马什哈德与加冕（1796年），至其遇刺于舒沙（1797年）止。'),
         P(1797, 1834, 'Fath-Ali Shah', '法特赫-阿里沙',
           'From Fath-Ali Shah\'s accession (1797): the Russo-Persian wars, Gulistan (1813) and Turkmenchay (1828), Abbas Mirza\'s new army, the Ottoman war (1821–1823), until his death (1834).',
           '自法特赫-阿里沙即位（1797年）起：俄波战争，古利斯坦（1813年）与土库曼恰伊（1828年），阿拔斯·米尔扎之新军，与奥斯曼之战（1821—1823年），至其卒（1834年）止。'),
         P(1834, 1848, 'Mohammad Shah', '穆罕默德沙',
           'From Mohammad Shah\'s accession (1834): Haji Mirza Aqasi\'s government, the siege of Herat (1837–1838) and the British pressure, the Bab\'s movement, until his death (1848).',
           '自穆罕默德沙即位（1834年）起：哈吉·米尔扎·阿加西主政，围赫拉特（1837—1838年）与英国施压，巴布运动，至其卒（1848年）止。'),
         P(1848, 1896, 'Naser al-Din Shah', '纳赛尔丁沙',
           'From Naser al-Din Shah\'s accession (1848): Amir Kabir\'s reforms and the Dar ol-Fonun, Herat and the Anglo-Persian War (1856–1857), the telegraph, the famine of 1870–1872, the Tobacco Protest (1891), until his assassination (1896).',
           '自纳赛尔丁沙即位（1848年）起：阿米尔·卡比尔之改革与综合技术学院，赫拉特与英波战争（1856—1857年），电报，1870—1872年饥荒，烟草抗议（1891年），至其遇刺（1896年）止。'),
         P(1896, 1906, 'Mozaffar ad-Din Shah', '穆扎法尔丁沙',
           'From Mozaffar ad-Din Shah\'s accession (1896): the Russian loans and the D\'Arcy concession (1901), until the Constitutional Revolution forced the shah to grant a Majlis (1906).',
           '自穆扎法尔丁沙即位（1896年）起：俄国贷款与达西特许权（1901年），至立宪革命迫沙开设议会（1906年）止。'),
         P(1906, 1908, 'The first constitutional period', '第一立宪时期',
           'From the constitutional decree and the first Majlis (1906): the Fundamental Law (30 December 1906) and its Supplement (1907), the Anglo-Russian Convention (1907), until Mohammad Ali Shah\'s coup (1908).',
           '自立宪诏令与第一届议会（1906年）起：《基本法》（1906年12月30日）及其补编（1907年），英俄协约（1907年），至穆罕默德·阿里沙之政变（1908年）止。'),
         P(1908, 1909, 'The Lesser Autocracy', '小专制',
           'From the bombardment of the Majlis (23 June 1908): the siege of Tabriz and the constitutionalist risings, until the fall of Tehran and the shah\'s deposition (1909).',
           '自炮轰议会（1908年6月23日）起：围大不里士与立宪派起义，至德黑兰陷落、沙被废（1909年）止。'),
         P(1909, 1925, 'Ahmad Shah', '艾哈迈德沙',
           'From the restoration of the constitution (1909): the regencies, the Shuster mission and the Russian ultimatum (1911), the occupation and famine of the First World War, the coup of 1921, Reza Khan\'s premiership, until the deposition (1925).',
           '自恢复宪政（1909年）起：摄政，舒斯特使团与俄国最后通牒（1911年），一战之占领与饥荒，1921年政变，礼萨汗任首相，至王朝被废（1925年）止。')],
   src=QSRC)

# ------------------------------------------------------------------ 2. adds (S184 C223, C224, C226)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'AZE', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]
KH = ('After Nader Shah\'s murder (1747) the khans of the South Caucasus ruled their khanates by hereditary right, coined in the name of the shah or of Karim Khan, made '
      'war and alliances on their own account and paid tribute to whoever was strongest (Heraclius II of Georgia, Karim Khan Zand, Agha Mohammad Khan), keeping their '
      'own succession under nominal Iranian suzerainty (the Rus model; S184 C223: each tested singly, khans installed by the shah fail V1). ')
KHz = ('纳迪尔沙遇刺（1747年）后，南高加索诸汗世袭统治其汗国，以沙或卡里姆汗之名铸币，自行征战结盟，向最强者纳贡（格鲁吉亚之埃雷克勒二世、卡里姆汗·赞德、阿迦·穆罕默德汗），'
       '于名义上之伊朗宗主权下自有继承（罗斯模式；S184 C223：逐一检验，由沙所立之汗不符V1）。')
KSRC = 'enwiki;' + RU
KSRC2 = 'enwiki;' + RU + ';' + BSH

# --- Erivan Khanate (D7 a: 1755–1795, 1797–1805)
ER1 = ('S184 C223 (S209 D7 a). The Erivan Khanate (Chokhur-e Sa\'d) round Erivan, the Ararat plain and Lake Sevan (about 19,500 km²). ' + KH +
       'Starts in 1755, when Hasan Ali Khan Qajar came to power for the third time and the office became hereditary in his family for half a century; between 1747 and 1755 '
       'the khans were set up and removed by Heraclius II (Abdullah Khan, 1750–1752) and Azad Khan (Khalil Khan, 1752–1755) (enwiki). Tributary to the Georgian kings, '
       'nominally under Karim Khan. The first span ends in 1795, when Agha Mohammad Khan arrested Mohammad Khan and put his own brother Ali Qoli Khan in his place (V1). '
       + T_A[0] + '1755 (Abraham of Crete and the Armenian sources; coins of Erivan).')
ER1z = ('S184 C223（S209 D7 a）。埃里温、阿拉拉特平原与塞凡湖一带之埃里温汗国（乔胡尔萨德；约一万九千五百平方公里）。' + KHz +
        '1755年为始：哈桑·阿里汗·卡扎尔第三次掌权，汗位此后半个世纪世袭于其家；1747—1755年间诸汗由埃雷克勒二世（阿卜杜拉汗，1750—1752年）与阿扎德汗（哈利勒汗，1752—1755年）废立（英文维基）。'
        '向格鲁吉亚诸王纳贡，名义上属卡里姆汗。第一段于1795年终：阿迦·穆罕默德汗拘穆罕默德汗，以其弟阿里·库利汗代之（V1）。' + T_A[1] + '1755年（克里特之亚伯拉罕与亚美尼亚史料；埃里温钱币）。')
ER2 = ('After a gap (1795–1797: Ali Qoli Khan Qajar, Agha Mohammad Khan\'s brother, as governor), Fath-Ali Shah reinstated Mohammad Khan (1797; a prince of the house, '
       'investiture), who sought Russian protection and resisted Tsitsianov\'s siege (1804) with the crown prince\'s army. Ends in 1805, when the shah replaced him with '
       'Mehdi Qoli Khan Qajar; from 1807 the sardar Hossein Khan governed Erivan as an Iranian province until the Russian conquest (1827) (V1).')
ER2z = ('经中断（1795—1797年：阿迦·穆罕默德汗之弟阿里·库利汗·卡扎尔为总督）后，法特赫-阿里沙复立穆罕默德汗（1797年；本家王子，属册封），其求俄国保护，并借太子之军抵御齐齐阿诺夫之围（1804年）。'
        '1805年终：沙以迈赫迪·库利汗·卡扎尔代之；1807年起总督侯赛因汗以伊朗行省治埃里温，至俄国征服（1827年）（V1）。')
ERI = add('eri', {'name_en': 'Erivan Khanate', 'name_zh': '埃里温汗国', 'enwiki': 'Erivan Khanate', 'wikidata': 'Q210198', 'present_day_codes': 'ARM;TUR;AZE',
                  'founder_en': 'Hasan Ali Khan Qajar', 'founder_zh': '哈桑·阿里汗·卡扎尔'},
          [SP(1755, 1795, KSRC, ER1, ER1z), SP(1797, 1805, KSRC, ER2, ER2z, tag=False)],
          [P(1755, 1795, 'Hasan Ali Khan to Mohammad Khan', '哈桑·阿里汗至穆罕默德汗',
             'From Hasan Ali Khan\'s third accession (1755): the Lezgin raids, Hoseyn Ali Khan\'s tribute to Heraclius II, the Georgian campaigns (1765, 1769, 1779), contacts with Russia after Georgievsk (1783), until Agha Mohammad Khan\'s campaign (1795).',
             '自哈桑·阿里汗第三次即位（1755年）起：列兹金人袭扰，侯赛因·阿里汗向埃雷克勒二世纳贡，格鲁吉亚之征（1765、1769、1779年），格奥尔吉耶夫斯克（1783年）后与俄国接触，至阿迦·穆罕默德汗之征（1795年）止。'),
           P(1797, 1805, 'Mohammad Khan restored', '穆罕默德汗复位',
             'From Mohammad Khan\'s reinstatement (1797): the Russo-Persian war and Tsitsianov\'s siege of Erivan (1804), until the shah replaced him (1805).',
             '自穆罕默德汗复位（1797年）起：俄波战争与齐齐阿诺夫围埃里温（1804年），至沙以他人代之（1805年）止。')],
          KSRC, TAG[0] + 'S184 C223 (D7 a)')

# --- Karabakh Khanate (D6 a: ends 1805)
KA1 = ('S184 C223 (S209 D6 a). The Karabakh Khanate of the Javanshir khans, between the Kura and the Aras, with the fortress capital of Panahabad (Shusha) from the 1750s and '
       'the five Armenian melikdoms of the highlands under it. ' + KH + 'Starts in 1747, when the Javanshir chief Panah Ali seized most of Karabakh on Nader Shah\'s death '
       '(Adel Shah confirmed him as khan in 1748). Ibrahim Khalil Khan held Shusha against Agha Mohammad Khan (1795) and, after the shah\'s murder there (1797), married his '
       'daughter to Fath-Ali Shah. Ends in 1805, when Ibrahim Khalil Khan accepted Russian suzerainty by the Treaty of Kurekchay (14/26 May 1805), giving up his external '
       'affairs for a yearly tribute (I2). Nominal end: 1822 (Mehdi Qoli Khan fled to Iran and the khanate was abolished). ' + T_A[0] + '1747 (Mirza Jamal Javanshir\'s '
       'and Mirza Adigozal Bey\'s histories; coins of Panahabad).')
KA1z = ('S184 C223（S209 D6 a）。库拉河与阿拉斯河之间贾万希尔家之卡拉巴赫汗国，1750年代起以帕纳哈巴德（舒沙）要塞为都，山区五个亚美尼亚梅利克领地属之。' + KHz +
        '1747年为始：纳迪尔沙卒，贾万希尔首领帕纳赫·阿里据卡拉巴赫大部（1748年阿德尔沙封其为汗）。易卜拉欣·哈利勒汗守舒沙抗阿迦·穆罕默德汗（1795年），沙于该地遇刺（1797年）后，以其女嫁法特赫-阿里沙。'
        '1805年终：易卜拉欣·哈利勒汗以库雷克柴条约（1805年5月14/26日）接受俄国宗主权，以岁贡交出对外事务（I2）。名义终止：1822年（迈赫迪·库利汗出奔伊朗，汗国被废）。'
        + T_A[1] + '1747年（米尔扎·贾迈勒·贾万希尔与米尔扎·阿迪戈扎尔·贝伊之史书；帕纳哈巴德钱币）。')
KAR = add('kar', {'name_en': 'Karabakh Khanate', 'name_zh': '卡拉巴赫汗国', 'enwiki': 'Karabakh Khanate', 'wikidata': 'Q1636212', 'present_day_codes': 'AZE;ARM',
                  'founder_en': 'Panah Ali Khan', 'founder_zh': '帕纳赫·阿里汗'},
          [SP(1747, 1805, KSRC2, KA1, KA1z)],
          [P(1747, 1805, 'Panah Ali Khan and Ibrahim Khalil Khan', '帕纳赫·阿里汗与易卜拉欣·哈利勒汗',
             'From Panah Ali\'s seizure of Karabakh (1747): Shusha founded, the melikdoms subdued, Fath-Ali Khan Afshar\'s siege (1761), Karim Khan\'s suzerainty, the Ganja condominium (1781–1784), Shusha besieged (1795) and taken (1797), until Kurekchay (1805).',
             '自帕纳赫·阿里据卡拉巴赫（1747年）起：建舒沙，降服诸梅利克，法特赫-阿里汗·阿夫沙尔之围（1761年），卡里姆汗之宗主，共管占贾（1781—1784年），舒沙被围（1795年）与陷落（1797年），至库雷克柴（1805年）止。')],
          KSRC2, TAG[0] + 'S184 C223 (D6 a)')

# --- Ganja Khanate
GA1 = ('S184 C223 (S209). The Ganja Khanate of the Ziyadoghlu Qajars round Ganja, former Safavid beglerbegis of Karabakh. ' + KH + 'Starts in 1747, when Shahverdi Khan '
       'Ziyadoghlu took Ganja with the help of Teimuraz II and Heraclius II on Nader Shah\'s death; tributary by turns to Karabakh and Georgia, he acknowledged Karim Khan (1762). '
       'Ibrahim Khalil Khan of Karabakh and Heraclius II held Ganja jointly in 1781–1784. Javad Khan submitted to Agha Mohammad Khan (1795). Ends in 1804, when Tsitsianov '
       'stormed the citadel (15 January 1804) and Javad Khan fell; Russia annexed the khanate (Iranica "Ganja"). ' + T_A[0] + '1747 (coins of Ganja; the Georgian and '
       'Karabakh chronicles).')
GA1z = ('S184 C223（S209）。占贾一带齐亚德奥卢卡扎尔家之占贾汗国，其家曾为萨非之卡拉巴赫贝格勒贝格。' + KHz +
        '1747年为始：纳迪尔沙卒，沙赫韦尔迪汗·齐亚德奥卢借泰穆拉兹二世与埃雷克勒二世之助取占贾；其轮流向卡拉巴赫与格鲁吉亚纳贡，1762年奉卡里姆汗。1781—1784年卡拉巴赫之易卜拉欣·哈利勒汗与埃雷克勒二世共据占贾。'
        '贾瓦德汗1795年降阿迦·穆罕默德汗。1804年终：齐齐阿诺夫攻克内城（1804年1月15日），贾瓦德汗战死；俄国并其汗国（《伊朗百科全书》“占贾”）。' + T_A[1] + '1747年（占贾钱币；格鲁吉亚与卡拉巴赫编年史）。')
GAN = add('gan', {'name_en': 'Ganja Khanate', 'name_zh': '占贾汗国', 'enwiki': 'Ganja Khanate', 'wikidata': 'Q1740536',
                  'founder_en': 'Shahverdi Khan', 'founder_zh': '沙赫韦尔迪汗'},
          [SP(1747, 1804, 'enwiki;' + RU + ';' + IGA, GA1, GA1z)],
          [P(1747, 1804, 'Shahverdi Khan to Javad Khan', '沙赫韦尔迪汗至贾瓦德汗',
             'From Shahverdi Khan\'s seizure of Ganja (1747): tribute to Karabakh and Georgia, Karim Khan\'s suzerainty (1762), the Karabakh–Georgian condominium (1781–1784), Javad Khan\'s reign, until the Russian storming (1804).',
             '自沙赫韦尔迪汗取占贾（1747年）起：向卡拉巴赫与格鲁吉亚纳贡，卡里姆汗之宗主（1762年），卡拉巴赫与格鲁吉亚共管（1781—1784年），贾瓦德汗在位，至俄军攻克（1804年）止。')],
          'enwiki;' + RU + ';' + IGA, TAG[0] + 'S184 C223')

# --- Shaki Khanate (D6 a: ends 1805)
SH1 = ('S184 C223 (S209 D6 a). The Shaki Khanate round Shaki (Nukha from 1772) on the southern slopes of the Greater Caucasus. ' + KH + 'Starts in 1747: Haji Chalabi Khan, '
       'a local notable who had led the revolt of 1743 against Nader Shah\'s deputies (ruwiki counts him khan 1743–1746 and from 1747; Nader\'s punitive campaigns '
       'interrupted his rule), made himself independent on Nader\'s death, allied with the Lezgins and beat Heraclius II and Teimuraz II (1752). His descendants fought '
       'each other and their neighbours. Ends in 1805, when Salim Khan accepted Russian suzerainty by treaty (21 May 1805, I2); Gudovich soon gave the khanate to Jafar '
       'Qoli Khan Donboli, a Russian appointee. Nominal end: 1819 (the khanate abolished on Ismail Khan\'s death). ' + T_A[0] + '1747 (Haji Seyid Abdulhamid\'s history '
       'of the khans; coins of Shaki).')
SH1z = ('S184 C223（S209 D6 a）。大高加索南坡舍基（1772年起努哈）一带之舍基汗国。' + KHz +
        '1747年为始：曾领导1743年反纳迪尔沙代理人之起事的本地显要哈吉·切莱比汗（俄文维基以其1743—1746年及1747年起为汗；纳迪尔之讨伐中断其统治）于纳迪尔卒后自立，联列兹金人，败埃雷克勒二世与泰穆拉兹二世（1752年）。'
        '其子孙内斗并与邻邦相攻。1805年终：塞利姆汗以条约接受俄国宗主权（1805年5月21日，I2）；古多维奇旋以俄国所立之贾法尔·库利汗·东博利领其汗国。名义终止：1819年（伊斯玛仪汗卒，汗国被废）。'
        + T_A[1] + '1747年（哈吉·赛义德·阿卜杜勒哈米德之诸汗史；舍基钱币）。')
SHA = add('sha', {'name_en': 'Shaki Khanate', 'name_zh': '舍基汗国', 'enwiki': 'Shaki Khanate', 'wikidata': 'Q1703449',
                  'founder_en': 'Haji Chalabi Khan', 'founder_zh': '哈吉·切莱比汗'},
          [SP(1747, 1805, KSRC2, SH1, SH1z)],
          [P(1747, 1805, 'Haji Chalabi Khan and his descendants', '哈吉·切莱比汗及其子孙',
             'From Haji Chalabi\'s independence (1747): the victory over the Georgian kings (1752), the Kazikumukh seizure (1759), Muhammad Husayn Khan\'s long reign and the move to Nukha (1772), Shirvan partitioned with Quba (1768), the brothers\' feuds, until the Russian treaty (1805).',
             '自哈吉·切莱比自立（1747年）起：败格鲁吉亚诸王（1752年），加济库穆赫之据（1759年），穆罕默德·侯赛因汗久在位与迁努哈（1772年），与库巴瓜分希尔万（1768年），诸兄弟之争，至与俄国订约（1805年）止。')],
          KSRC2, TAG[0] + 'S184 C223 (D6 a)')

# --- Shirvan Khanate (D6 a: ends 1806; a gap 1768–1774)
SV1 = ('S184 C223 (S209 D6 a). The Shirvan Khanate (Shamakhy khanate) round Old and New Shamakhi (Akhsu). ' + KH + 'Starts c. 1748, when Hajji Mohammad Ali Khan, of a '
       'local family, established himself at New Shamakhi (ruwiki 1748; the enwiki infobox dates the khanate from 1761). Aghasi Khan and Mohammad Said Khan, his kinsmen, '
       'won the title of khan from Karim Khan. The first span ends in 1768, when Fath-Ali Khan of Quba and Hosein Khan of Shaki took Old Shamakhi, imprisoned Mohammad '
       'Said, blinded Aghasi and divided Shirvan between them. Certainty disputed: the khans\' dates differ between enwiki and ruwiki. ' + T_A[0] + 'c. 1748 (coins of '
       'Shamakhi; Bakikhanov).')
SV1z = ('S184 C223（S209 D6 a）。旧沙马基与新沙马基（阿克苏）一带之希尔万汗国（沙马基汗国）。' + KHz +
        '约1748年为始：本地家族之哈吉·穆罕默德·阿里汗立足新沙马基（俄文维基1748年；英文维基信息框以1761年为汗国之始）。其族人阿加西汗与穆罕默德·赛义德汗得卡里姆汗授汗号。第一段于1768年终：库巴之法特赫-阿里汗与舍基之侯赛因汗取旧沙马基，'
        '囚穆罕默德·赛义德，刺瞎阿加西，瓜分希尔万。确定性存疑：英俄文维基所记诸汗年代不同。' + T_A[1] + '约1748年（沙马基钱币；巴基汉诺夫）。')
SV2 = ('After a gap (1768–1774: Shirvan divided between Quba and Shaki, with governors appointed by Fath-Ali Khan), Aghasi Khan, though blind, restored his family\'s rule '
       '(1774); Fath-Ali Khan of Quba held Shirvan again in 1785–1789. Mostafa Khan, son of Aghasi, ruled from 1792. Ends in 1806, when Mostafa Khan, after negotiating for an '
       'enlarged Shirvan, swore allegiance to the Russian emperor (6 January 1806; I2); he repudiated it after Tsitsianov\'s death and paid tribute to Russia from 1806. '
       'Nominal end: 1820 (Mostafa Khan fled to Iran and Yermolov annexed the khanate).')
SV2z = ('经中断（1768—1774年：希尔万由库巴与舍基瓜分，法特赫-阿里汗委派总督）后，阿加西汗虽盲仍复其家之统治（1774年）；库巴之法特赫-阿里汗1785—1789年再据希尔万。阿加西之子穆斯塔法汗1792年起统治。'
        '1806年终：穆斯塔法汗为求扩大之希尔万与俄交涉后，向俄国皇帝宣誓效忠（1806年1月6日；I2）；齐齐阿诺夫死后背约，1806年起向俄国纳贡。名义终止：1820年（穆斯塔法汗出奔伊朗，叶尔莫洛夫并其汗国）。')
SHI = add('shi', {'name_en': 'Shirvan Khanate', 'name_zh': '希尔万汗国', 'enwiki': 'Shirvan Khanate', 'wikidata': 'Q965466',
                  'founder_en': 'Hajji Mohammad Ali Khan', 'founder_zh': '哈吉·穆罕默德·阿里汗'},
          [SP(1748, 1768, KSRC2, SV1, SV1z, cert='disputed', sp='circa'), SP(1774, 1806, KSRC2, SV2, SV2z, tag=False)],
          [P(1748, 1768, 'Hajji Mohammad Ali Khan and Aghasi Khan', '哈吉·穆罕默德·阿里汗与阿加西汗',
             'From the khanate at New Shamakhi (c. 1748): the Kazikumukh usurpation (1760–1762), Aghasi Khan and Mohammad Said Khan, until the partition by Quba and Shaki (1768).',
             '自新沙马基之汗国（约1748年）起：加济库穆赫之篡（1760—1762年），阿加西汗与穆罕默德·赛义德汗，至库巴与舍基瓜分（1768年）止。'),
           P(1774, 1806, 'Aghasi Khan\'s restoration and Mostafa Khan', '阿加西汗复国与穆斯塔法汗',
             'From Aghasi Khan\'s restoration (1774): Fath-Ali Khan of Quba\'s second hold (1785–1789), Askar and Qasim Khan, Mostafa Khan from 1792, Agha Mohammad Khan\'s campaigns, until the oath to Russia (1806).',
             '自阿加西汗复国（1774年）起：库巴之法特赫-阿里汗再据（1785—1789年），阿斯卡尔汗与卡西姆汗，1792年起穆斯塔法汗，阿迦·穆罕默德汗之征，至向俄国宣誓（1806年）止。')],
          KSRC2, TAG[0] + 'S184 C223 (D6 a)')

# --- Quba Khanate
QU1 = ('S184 C223 (S209). The Quba Khanate on the Caspian coast between the Samur and the Baku peninsula, of a family of local khans with Lezgin or Qaytaq roots. ' + KH +
       'Starts in 1747, when Hossein-Ali Khan, khan of Quba under Nader Shah, kept the khanate on Nader\'s death and took Salyan (1755). Fath-Ali Khan (1758–1789) made it the '
       'strongest power of the eastern Caucasus: he took Derbent (1759), Baku (1768) and half of Shirvan, and held Shirvan again in 1785–1789. Ends in 1806, when the Russians '
       'took Derbent, Baku and Quba and Shaykh Ali Khan fled to the mountains (the khanate was abolished in 1816). ' + T_A[0] + '1747 (Bakikhanov\'s Gulistan-i Iram; '
       'coins of Derbent and Quba).')
QU1z = ('S184 C223（S209）。里海沿岸萨穆尔河与巴库半岛之间之库巴汗国，汗族出自本地，或有列兹金或凯塔格渊源。' + KHz +
        '1747年为始：纳迪尔沙治下之库巴汗侯赛因-阿里汗于纳迪尔卒后保其汗国，取萨利扬（1755年）。法特赫-阿里汗（1758—1789年）使之成为东高加索最强之国：取杰尔宾特（1759年）、巴库（1768年）与半个希尔万，1785—1789年再据希尔万。'
        '1806年终：俄军取杰尔宾特、巴库与库巴，谢赫·阿里汗遁入山区（汗国1816年被废）。' + T_A[1] + '1747年（巴基汉诺夫《伊拉姆花园》；杰尔宾特与库巴钱币）。')
QUB = add('qub', {'name_en': 'Quba Khanate', 'name_zh': '库巴汗国', 'enwiki': 'Quba Khanate', 'wikidata': 'Q1740542', 'present_day_codes': 'AZE;RUS',
                  'founder_en': 'Hossein-Ali Khan', 'founder_zh': '侯赛因-阿里汗'},
          [SP(1747, 1806, KSRC, QU1, QU1z)],
          [P(1747, 1806, 'Hossein-Ali Khan to Shaykh Ali Khan', '侯赛因-阿里汗至谢赫·阿里汗',
             'From Hossein-Ali Khan (1747): Salyan (1755), Fath-Ali Khan\'s conquests of Derbent (1759), Baku (1768) and Shirvan, his defeat at Gavdushan (1774), Ahmad and Shaykh Ali Khan, until the Russian conquest (1806).',
             '自侯赛因-阿里汗（1747年）起：萨利扬（1755年），法特赫-阿里汗征杰尔宾特（1759年）、巴库（1768年）与希尔万，其败于加夫杜尚（1774年），艾哈迈德汗与谢赫·阿里汗，至俄国征服（1806年）止。')],
          KSRC, TAG[0] + 'S184 C223')

# --- Baku Khanate
BA1 = ('S184 C223 (S209). The Baku Khanate of the city of Baku and the Absheron peninsula. ' + KH + 'Starts in 1747, when Mirza Muhammad Khan I, governor of Baku under '
       'Nader Shah (from 1735), kept the city on Nader\'s death (ruwiki counts him khan from 1748). Fath-Ali Khan of Quba took Baku in 1768 and his brother Abd Allah Beg '
       'held it to 1772; the khans afterwards were Quba\'s vassals until 1789 and then paid tribute to the Qajars. Ends in 1806: Husayn Quli Khan had Tsitsianov murdered at '
       'the gates (8 February 1806) and fled when the Russians took Baku (October 1806; annexation confirmed at Gulistan, 1813). ' + T_A[0] + '1747 (coins of Baku; '
       'Bakikhanov).')
BA1z = ('S184 C223（S209）。巴库城与阿普歇伦半岛之巴库汗国。' + KHz +
        '1747年为始：纳迪尔沙治下之巴库总督（1735年起）米尔扎·穆罕默德汗一世于纳迪尔卒后保其城（俄文维基以其1748年起为汗）。库巴之法特赫-阿里汗1768年取巴库，其弟阿卜杜拉·贝格据之至1772年；此后诸汗为库巴附庸至1789年，'
        '后向卡扎尔纳贡。1806年终：侯赛因·库利汗于城门刺杀齐齐阿诺夫（1806年2月8日），俄军取巴库时出奔（1806年10月；古利斯坦1813年确认并入）。' + T_A[1] + '1747年（巴库钱币；巴基汉诺夫）。')
BAK = add('bak', {'name_en': 'Baku Khanate', 'name_zh': '巴库汗国', 'enwiki': 'Baku Khanate', 'wikidata': 'Q1740533',
                  'founder_en': 'Mirza Muhammad Khan I', 'founder_zh': '米尔扎·穆罕默德汗一世'},
          [SP(1747, 1806, KSRC, BA1, BA1z)],
          [P(1747, 1806, 'Mirza Muhammad Khan I to Husayn Quli Khan', '米尔扎·穆罕默德汗一世至侯赛因·库利汗',
             'From Mirza Muhammad Khan I (1747): the Quba conquest (1768) and suzerainty, Malik Muhammad Khan and his sons, Agha Mohammad Khan\'s campaigns, the Russian attacks (1796, 1806), until the flight of Husayn Quli Khan (1806).',
             '自米尔扎·穆罕默德汗一世（1747年）起：库巴征服（1768年）与宗主，马利克·穆罕默德汗及其诸子，阿迦·穆罕默德汗之征，俄国之攻（1796、1806年），至侯赛因·库利汗出奔（1806年）止。')],
          KSRC, TAG[0] + 'S184 C223')

# --- Talysh Khanate (D6 a: ends 1802)
TA1 = ('S184 C223 (S209 D6 a). The Talysh Khanate on the south-west coast of the Caspian, with its capital at Lankaran, of a family of Talysh sayyids. ' + KH + 'Starts in '
       '1747, when Jamal al-Din (Qara Khan), son of Seyyed Abbas of Ardabil, made himself khan on Nader Shah\'s death. Quba and Agha Mohammad Khan forced his son Mir-Mostafa '
       'Khan to submit, and he asked Russia for protection. Ends in 1802, when the khanate became a Russian protectorate (I2; enwiki "Khanates of the Caucasus"); Iranian '
       'troops took Lankaran in 1809, Russia took it back (1812) and kept the northern half at Gulistan (1813). Nominal end: 1828 (the khanate dissolved after Turkmenchay). '
       'Certainty disputed: studies of the khanate are few (enwiki). ' + T_A[0] + '1747 (the Akhbarnama of the Talysh khans; Russian archival reports).')
TA1z = ('S184 C223（S209 D6 a）。里海西南岸之塔雷什汗国，都连科兰，汗族为塔雷什之赛义德家族。' + KHz +
        '1747年为始：阿尔达比勒之赛义德·阿拔斯之子贾迈勒丁（卡拉汗）于纳迪尔沙卒后自立为汗。库巴与阿迦·穆罕默德汗迫其子米尔-穆斯塔法汗臣服，其求俄国保护。1802年终：汗国成为俄国保护国（I2；英文维基“高加索诸汗国”）；'
        '伊朗军1809年取连科兰，俄国1812年复取之，古利斯坦（1813年）得其北半。名义终止：1828年（土库曼恰伊后汗国解散）。确定性存疑：关于该汗国之研究甚少（英文维基）。' + T_A[1] + '1747年（塔雷什诸汗之《消息书》；俄国档案报告）。')
TAL = add('tal', {'name_en': 'Talysh Khanate', 'name_zh': '塔雷什汗国', 'enwiki': 'Talysh Khanate', 'wikidata': 'Q1546773', 'present_day_codes': 'AZE;IRN',
                  'founder_en': 'Jamal al-Din Khan', 'founder_zh': '贾迈勒丁汗'},
          [SP(1747, 1802, KSRC, TA1, TA1z, cert='disputed')],
          [P(1747, 1802, 'Qara Khan and Mir-Mostafa Khan', '卡拉汗与米尔-穆斯塔法汗',
             'From Qara Khan\'s accession (1747): the Quba overlordship (1760s–1780s), Mir-Mostafa Khan from 1787, the submission to Agha Mohammad Khan (1795), until the Russian protectorate (1802).',
             '自卡拉汗即位（1747年）起：库巴之宗主（1760—1780年代），1787年起米尔-穆斯塔法汗，降阿迦·穆罕默德汗（1795年），至成为俄国保护国（1802年）止。')],
          KSRC, TAG[0] + 'S184 C223 (D6 a)')

# --- Nakhchivan Khanate
NA1 = ('S184 C223 (S209). The Nakhchivan Khanate of the Kangarlu khans round Nakhchivan, Ordubad and the upper Arpa valley. ' + KH + 'Starts in 1747, when Heydar Qoli '
       'Khan Kangarlu made himself khan on Nader Shah\'s death. The Kangarlu khans followed one another rapidly, often installed by the khans of Erivan or Karabakh or by the '
       'shahs from within the house (investiture). Agha Mohammad Khan had Kalb-Ali Khan blinded (1796); Fath-Ali Shah reinstated him (1797). Ends in 1809, when the crown '
       'prince Abbas Mirza annexed Nakhchivan, sent Kalb-Ali to Erivan and ruled through deputies; the Kangarlu governors served Iran until Ehsan Khan opened Abbasabad to '
       'the Russians (1827). Certainty disputed: the khans\' succession after 1781 differs between ruwiki and enwiki. ' + T_A[0] + '1747 (coins of Nakhchivan; Bournoutian).')
NA1z = ('S184 C223（S209）。纳希切万、奥尔杜巴德与阿尔帕河上游一带坎格尔卢家之纳希切万汗国。' + KHz +
        '1747年为始：海达尔·库利汗·坎格尔卢于纳迪尔沙卒后自立为汗。坎格尔卢诸汗更迭频繁，常由埃里温或卡拉巴赫诸汗或诸沙自本家中拥立（属册封）。阿迦·穆罕默德汗刺瞎卡尔布-阿里汗（1796年）；法特赫-阿里沙复立之（1797年）。'
        '1809年终：太子阿拔斯·米尔扎并纳希切万，遣卡尔布-阿里赴埃里温，以代理人治之；坎格尔卢诸总督为伊朗效力，至埃赫桑汗向俄军献阿巴斯阿巴德（1827年）。确定性存疑：1781年后诸汗之继承俄英文维基所记不同。'
        + T_A[1] + '1747年（纳希切万钱币；布尔努蒂安）。')
NAK = add('nak', {'name_en': 'Nakhchivan Khanate', 'name_zh': '纳希切万汗国', 'enwiki': 'Nakhchivan Khanate', 'wikidata': 'Q1634940', 'present_day_codes': 'AZE;ARM',
                  'founder_en': 'Heydar Qoli Khan', 'founder_zh': '海达尔·库利汗'},
          [SP(1747, 1809, KSRC, NA1, NA1z, cert='disputed')],
          [P(1747, 1809, 'The Kangarlu khans', '坎格尔卢诸汗',
             'From Heydar Qoli Khan (1747): the rapid succession of the Kangarlu khans under Erivan, Karabakh and Karim Khan, Kalb-Ali Khan\'s contacts with Russia, his blinding (1796) and reinstatement (1797), the Russian occupation (1808), until Abbas Mirza\'s annexation (1809).',
             '自海达尔·库利汗（1747年）起：坎格尔卢诸汗于埃里温、卡拉巴赫与卡里姆汗之下频繁更迭，卡尔布-阿里汗与俄接触，其被刺瞎（1796年）与复位（1797年），俄军占领（1808年），至阿拔斯·米尔扎并之（1809年）止。')],
          KSRC, TAG[0] + 'S184 C223')

# --- Azad Khan's Azerbaijan (C226; D5 a)
AZ1 = ('S184 C226 (S209 D5 a). The domain of Azad Khan, a Pashtun (Ghilji) commander of Nader Shah, in Azerbaijan with Urmia as his base. Starts in 1752, when, through '
       'alliances with Kurdish and Turkic chiefs, he controlled all the land between Ardabil and Urmia (enwiki); he installed khans at Erivan, raided across the Aras, took '
       'the central Zagros (1753), attacked Karim Khan at Qomesheh and briefly occupied Shiraz (1754), and fought the Qajars. Ends in 1757, when Mohammad Hasan Khan Qajar took Tabriz and Urmia '
       '(Urmia surrendered in June 1757) and Azad fled to Baghdad and Georgia; he later lived at Karim Khan\'s court (d. 1781). ' + T_A[0] + '1752 (the Zand and Georgian '
       'chronicles; Perry).')
AZ1z = ('S184 C226（S209 D5 a）。纳迪尔沙之普什图（吉尔扎伊）将领阿扎德汗以乌尔米耶为基地之阿塞拜疆领地。1752年为始：其结库尔德与突厥诸首领，控制阿尔达比勒至乌尔米耶之地（英文维基）；立埃里温之汗，越阿拉斯河袭掠，'
        '取扎格罗斯中部（1753年），于库米谢攻卡里姆汗并一度据设拉子（1754年），与卡扎尔交战。1757年终：穆罕默德·哈桑汗·卡扎尔取大不里士与乌尔米耶（乌尔米耶1757年6月降），阿扎德奔巴格达与格鲁吉亚；后居卡里姆汗宫廷（卒于1781年）。'
        + T_A[1] + '1752年（赞德与格鲁吉亚编年史；佩里）。')
AZA = add('aza', {'name_en': 'Khanate of Azad Khan', 'name_zh': '阿扎德汗汗国', 'enwiki': 'Azad Khan Afghan', 'wikidata': 'Q13461303', 'present_day_codes': 'IRN',
                  'founder_en': 'Azad Khan Afghan', 'founder_zh': '阿扎德汗·阿富汗'},
          [SP(1752, 1757, 'enwiki;' + IZ, AZ1, AZ1z)],
          [P(1752, 1757, 'Azad Khan', '阿扎德汗',
             'From the control of Azerbaijan (1752): Kirk-Bulagh against Heraclius II (1752), the Zagros (1753), Shiraz briefly held (1754), the pursuit of the Qajars to the Caspian (1756), until the loss of Tabriz and Urmia to the Qajars (1757).',
             '自控制阿塞拜疆（1752年）起：基尔克布拉格抗埃雷克勒二世（1752年），扎格罗斯（1753年），一度据设拉子（1754年），追卡扎尔至里海（1756年），至大不里士与乌尔米耶失于卡扎尔（1757年）止。')],
          'enwiki;' + IZ, TAG[0] + 'S184 C226 (D5 a)')

# --- Fath-Ali Khan Afshar's Urmia (C224; D5 a)
UR1 = ('S184 C224 (S209 D5 a). The Urmia Khanate of Fath-Ali Khan Afshar, chief of the Afshars of Urmia, one of the four contenders for Iran in 1751–1763. Azad Khan\'s ally, '
       'he joined the Qajars when Urmia surrendered (1757). Starts in 1759, when, on Mohammad Hasan Khan\'s death, he made himself master of Azerbaijan from Urmia, held '
       'Tabriz against Karim Khan\'s first invasion (1760) and besieged Shusha (1761), taking Ibrahim Khalil Khan as a hostage. Ends in 1763, when Karim Khan took Urmia after a long siege and '
       'captured him (February 1763); he was executed in July 1764. The later Afshar khans of Urmia were governors of the Zand and Qajar shahs (recorded with the khanates '
       'of Iranian Azerbaijan). ' + T_A[0] + '1759 (the Zand chronicles; Perry).')
UR1z = ('S184 C224（S209 D5 a）。乌尔米耶阿夫沙尔部首领法特赫-阿里汗·阿夫沙尔之乌尔米耶汗国，为1751—1763年争夺伊朗之四雄之一。其本为阿扎德汗之盟友，乌尔米耶降时（1757年）归卡扎尔。'
        '1759年为始：穆罕默德·哈桑汗卒，其自乌尔米耶控制阿塞拜疆，守大不里士挫卡里姆汗之首次入侵（1760年），围舒沙（1761年），取易卜拉欣·哈利勒汗为质。1763年终：卡里姆汗久围后取乌尔米耶，擒之（1763年2月）；1764年7月被处死。'
        '其后乌尔米耶之阿夫沙尔诸汗为赞德与卡扎尔诸沙之总督（与伊朗阿塞拜疆诸汗国同记）。' + T_A[1] + '1759年（赞德编年史；佩里）。')
URM = add('urm', {'name_en': 'Urmia Khanate', 'name_zh': '乌尔米耶汗国', 'qualifier_en': 'Fath-Ali Khan Afshar', 'qualifier_zh': '法特赫-阿里汗·阿夫沙尔',
                  'enwiki': 'Fath-Ali Khan Afshar', 'wikidata': 'Q12839748', 'present_day_codes': 'IRN',
                  'founder_en': 'Fath-Ali Khan Afshar', 'founder_zh': '法特赫-阿里汗·阿夫沙尔'},
          [SP(1759, 1763, 'enwiki;' + IZ, UR1, UR1z)],
          [P(1759, 1763, 'Fath-Ali Khan Afshar', '法特赫-阿里汗·阿夫沙尔',
             'From Mohammad Hasan Khan\'s death (1759): the mastery of Azerbaijan, Karim Khan\'s invasion repelled (1760), the siege of Shusha (1761), Qara Chaman (1762), until Urmia fell to Karim Khan (1763).',
             '自穆罕默德·哈桑汗卒（1759年）起：控制阿塞拜疆，挫卡里姆汗之入侵（1760年），围舒沙（1761年），卡拉恰曼（1762年），至乌尔米耶陷于卡里姆汗（1763年）止。')],
          'enwiki;' + IZ, TAG[0] + 'S184 C224 (D5 a)')
KHANATES = [ERI, KAR, GAN, SHA, SHI, QUB, BAK, TAL, NAK]
ADDS = KHANATES + [AZA, URM]

# ------------------------------------------------------------------ 2b. names
NAMES = [(QAJ, 'alternative', 'Sublime State of Persia', '波斯崇高国', '1906', '1925', 'The constitutional style (Dowlat-e Aliyye-ye Iran; enwiki list of prime ministers)', '立宪时期之称（崇高伊朗国；英文维基首相列表）'),
         (ERI, 'alternative', 'Chokhur-e Sa\'d', '乔胡尔萨德', '', '', 'The Safavid name of the province (enwiki)', '萨非时期之省名（英文维基）'),
         (SHI, 'alternative', 'Shamakhy Khanate', '沙马基汗国', '', '', 'After its capital (enwiki)', '以其都城为名（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS (every row against the enwiki lists and the rulers' articles, and the ruwiki lists for the khanates;
#     disagreements noted, *disputed* where the sources differ by more than a year)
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
    if m:                                    # "Suleiman I (Safi II)": the other name goes to alt_name (V20: no brackets in names)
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
def RR(pid, lst, rows, src, cert='probable', title='title.khan'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title[, acting]]])"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 and r[11] else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz,
          src=src, acting=(r[12] if len(r) > 12 else 'false'))
MO, RC, RG, EF, HG = 'monarch', 'rival_claimant', 'regent', 'effective_ruler', 'head_of_government'
X, C_ = 'exact', 'circa'
SHA_, SHAH, KHAN, VAK, REG, PM = ('title.shah_shaa', 'title.shah', 'title.khan', 'title.vakil_ol_raaya', 'title.regent', 'title.prime_minister')
LP = ('enwiki "List of monarchs of Persia" and the shahs\' articles', '英文维基“波斯君主列表”及诸沙条目')

# --- Safavid Iran (P00761)
RR(SAF, LP, [
    ('R014868', 'Ismail I', '伊斯玛仪一世', 1501, 1524, MO, X, X, 'crowned at Tabriz after Sharur (1501; the list gives 11 May 1502 for the coronation in some accounts); d. 23 May 1524', '沙鲁尔之后于大不里士加冕（1501年；列表据一说作1502年5月11日）；卒于1524年5月23日'),
    ('R014869', 'Tahmasp I', '塔赫马斯普一世', 1524, 1576, MO, X, X, 'son of Ismail I, aged ten at his accession, under Qizilbash regents until 1533; d. 22 August 1576', '伊斯玛仪一世之子，即位时十岁，1533年前由红头诸将辅政；卒于1576年8月22日'),
    ('R014870', 'Ismail II', '伊斯玛仪二世', 1576, 1577, MO, X, X, 'son of Tahmasp I; d. 24 November 1577 (the list: to 11 February 1578, his brother\'s accession)', '塔赫马斯普一世之子；卒于1577年11月24日（列表作至1578年2月11日其兄即位）'),
    ('R014871', 'Mohammad Khodabanda', '穆罕默德·霍达班达', 1578, 1587, MO, X, X, 'son of Tahmasp I, half-blind; deposed by his son Abbas (1587)', '塔赫马斯普一世之子，半盲；为其子阿拔斯所废（1587年）'),
    ('R014872', 'Abbas I', '阿拔斯一世', 1587, 1629, MO, X, X, 'son of Mohammad Khodabanda; entered Qazvin and took the throne (1587; the list gives 2 December 1587); d. 21 January 1629', '穆罕默德·霍达班达之子；入加兹温即位（1587年；列表作1587年12月2日）；卒于1629年1月21日'),
    ('R014873', 'Safi', '萨菲', 1629, 1642, MO, X, X, 'grandson of Abbas I; d. 12 May 1642', '阿拔斯一世之孙；卒于1642年5月12日'),
    ('R014874', 'Abbas II', '阿拔斯二世', 1642, 1666, MO, X, X, 'son of Safi; d. 25/26 September 1666 (the list: 1667)', '萨菲之子；卒于1666年9月25/26日（列表作1667年）'),
    ('R014875', 'Suleiman I (Safi II)', '苏莱曼一世（萨菲二世）', 1666, 1694, MO, X, X, 'son of Abbas II, crowned as Safi II (1666) and again as Suleiman (1668); d. 29 July 1694', '阿拔斯二世之子，以萨菲二世之名加冕（1666年），复以苏莱曼之名再加冕（1668年）；卒于1694年7月29日'),
    ('R014876', 'Soltan Hoseyn', '苏丹·侯赛因', 1694, 1722, MO, X, X, 'son of Suleiman I; abdicated to Mahmud Hotak at Isfahan (23 October 1722); executed 1727', '苏莱曼一世之子；于伊斯法罕让位于马哈茂德·霍塔克（1722年10月23日）；1727年被杀'),
    ('R014877', 'Tahmasp II', '塔赫马斯普二世', 1722, 1732, MO, X, X, 'son of Soltan Hoseyn; proclaimed at Qazvin (10 November 1722), restored at Isfahan by Nader (1729), deposed by him (1732); killed at Sabzevar 1739/40', '苏丹·侯赛因之子；于加兹温称沙（1722年11月10日），1729年由纳迪尔复位于伊斯法罕，1732年为其所废；1739/40年被杀于萨卜泽瓦尔'),
    ('R014878', 'Abbas III', '阿拔斯三世', 1732, 1736, MO, X, X, 'infant son of Tahmasp II, nominal shah under Nader\'s regency (7 September 1732 – 8 March 1736)', '塔赫马斯普二世之幼子，纳迪尔摄政下之名义沙（1732年9月7日—1736年3月8日）'),
    (None, 'Nader', '纳迪尔', 1732, 1736, EF, X, X, 'Tahmasp-qoli Khan, commander of Tahmasp II from 1726; regent (vakil al-dowla) for Abbas III after deposing Tahmasp, the real ruler until he took the throne (P00879)', '塔赫马斯普-库利汗，1726年起为塔赫马斯普二世之统帅；废塔赫马斯普后为阿拔斯三世之摄政，为实际统治者，至其登位（P00879）', '', 'title.regent')],
   SSRC, title=SHA_)

# --- Afsharid Iran (P00879)
RR(AFS, LP, [
    ('R016374', 'Nader Shah', '纳迪尔沙', 1736, 1747, MO, X, X, 'proclaimed at the Mughan assembly (8 March 1736); murdered at Quchan (20 June 1747)', '于穆甘大会称沙（1736年3月8日）；遇刺于古昌（1747年6月20日）'),
    ('R016375', 'Adel Shah', '阿德尔沙', 1747, 1748, MO, X, X, 'Ali-qoli Khan, nephew of Nader; deposed and blinded by his brother Ebrahim (September 1748)', '阿里-库利汗，纳迪尔之侄；为其弟易卜拉欣所废并刺瞎（1748年9月）'),
    ('R016376', 'Ebrahim', '易卜拉欣', 1748, 1749, RC, X, X, 'brother of Adel Shah, proclaimed shah at Tabriz (8 December 1748) against Shahrokh, who held Mashhad, the capital; defeated and killed (1749)', '阿德尔沙之弟，于大不里士称沙（1748年12月8日），与据都城马什哈德之沙哈鲁对立；兵败被杀（1749年）'),
    ('R016377', 'Shahrokh', '沙哈鲁', 1748, 1750, MO, X, X, 'grandson of Nader and, through his mother, of Soltan Hoseyn; installed at Mashhad by the tribal chiefs (1 October 1748), deposed and blinded (14 January 1750)', '纳迪尔之孙，母系为苏丹·侯赛因之外孙；部落首领立于马什哈德（1748年10月1日），被废并刺瞎（1750年1月14日）'),
    (None, 'Suleiman II', '苏莱曼二世', 1750, 1750, MO, X, X, 'Mir Sayyed Mohammad, a Safavid grandson of Suleiman I through his mother, raised at Mashhad in Shahrokh\'s place (January–March 1750) and deposed by Yusuf Ali Khan Jalayir', '米尔·赛义德·穆罕默德，母系为苏莱曼一世之孙，于马什哈德代沙哈鲁而立（1750年1—3月），为优素福·阿里汗·贾拉耶尔所废'),
    ('R016378', 'Shahrokh', '沙哈鲁', 1750, 1796, MO, X, X, 'restored, blind (20 March 1750); ruled western Khorasan under Durrani suzerainty; died of the tortures inflicted by Agha Mohammad Khan (1796)', '复位，已盲（1750年3月20日）；于杜兰尼宗主下治西呼罗珊；因阿迦·穆罕默德汗之拷问而死（1796年）')],
   ASRC, title=SHAH)

# --- Zand Iran (P00886; D2 a)
LZ = ('enwiki "List of monarchs of Persia", "Zand dynasty" and the rulers\' articles; Iranica "Zand dynasty"', '英文维基“波斯君主列表”“赞德王朝”及诸统治者条目；《伊朗百科全书》“赞德王朝”')
RR(ZND, LZ, [
    (None, 'Ismail III', '伊斯玛仪三世', 1750, 1773, MO, X, X, 'Abu Turab, grandson of Soltan Hoseyn through his mother, enthroned at Isfahan (29 June 1750) as a figurehead; captive of Mohammad Hasan Khan Qajar 1751–1759, then held at Abadeh until his death (1773; Iranica gives his reign as 1750–65)', '阿布·图拉卜，母系为苏丹·侯赛因之外孙，于伊斯法罕立为傀儡（1750年6月29日）；1751—1759年为穆罕默德·哈桑汗·卡扎尔所俘，后幽居阿巴德至卒（1773年；《伊朗百科全书》作在位1750—1765年）', 'disputed', SHA_),
    (None, 'Ali Mardan Khan Bakhtiari', '阿里·马尔丹汗·巴赫蒂亚里', 1750, 1751, EF, X, X, 'chief of the Chahar Lang Bakhtiari; vakil-e dowlat at Isfahan with Ismail III as figurehead until Karim Khan defeated him (1751); murdered 1754', '查哈尔朗巴赫蒂亚里首领；以伊斯玛仪三世为傀儡于伊斯法罕任国家摄政，至卡里姆汗败之（1751年）；1754年遇害', '', 'title.regent'),
    ('R016416', 'Karim Khan', '卡里姆汗', 1751, 1779, EF, X, X, 'Zand chief of the Laks; ruled as vakil, refusing the title of shah; after Ismail III\'s death (1773) the throne was left empty; d. 1 March 1779', '拉克部赞德首领；以瓦基勒身份统治，拒称沙；伊斯玛仪三世卒（1773年）后王位虚悬；卒于1779年3月1日', '', VAK),
    (None, 'Zaki Khan', '扎基汗', 1779, 1779, EF, X, X, 'half-brother of Karim Khan; held power in the name of his nephews from 2 March until his murder (6 June 1779)', '卡里姆汗之异母弟；自3月2日以其诸侄之名掌权，至遇刺（1779年6月6日）'),
    ('R016417', 'Mohammad-Ali Khan', '穆罕默德-阿里汗', 1779, 1779, MO, X, X, 'son of Karim Khan, co-ruler with his brother Abol-Fath under Zaki Khan (2 March – 19 June 1779)', '卡里姆汗之子，于扎基汗之下与其弟阿布勒法特赫共治（1779年3月2日—6月19日）'),
    ('R016418', 'Abol-Fath Khan', '阿布勒法特赫汗', 1779, 1779, MO, X, X, 'son of Karim Khan; deposed by his uncle Sadeq (22 August 1779)', '卡里姆汗之子；为其叔萨迪克所废（1779年8月22日）'),
    ('R016419', 'Sadeq Khan', '萨迪克汗', 1779, 1781, MO, X, X, 'brother of Karim Khan; overthrown by Ali-Morad Khan (14 March 1781)', '卡里姆汗之弟；为阿里-穆拉德汗所推翻（1781年3月14日）'),
    ('R016420', 'Ali-Morad Khan', '阿里-穆拉德汗', 1781, 1785, MO, X, X, 'of the Hazara branch of the Zand; ruled from Isfahan; d. 10 January 1785', '赞德家哈扎拉支；驻伊斯法罕；卒于1785年1月10日'),
    ('R016421', 'Jafar Khan', '贾法尔汗', 1785, 1789, MO, X, X, 'son of Sadeq Khan; poisoned at Shiraz (23 January 1789)', '萨迪克汗之子；于设拉子被毒杀（1789年1月23日）'),
    ('R016422', 'Sayed Morad Khan', '赛义德·穆拉德汗', 1789, 1789, MO, X, X, 'cousin of Ali-Morad Khan, seized Shiraz on Jafar\'s death (23 January – 7 May 1789)', '阿里-穆拉德汗之堂弟，贾法尔死时据设拉子（1789年1月23日—5月7日）'),
    ('R016423', 'Lotf Ali Khan', '卢特夫·阿里汗', 1789, 1794, MO, X, X, 'son of Jafar Khan; lost Shiraz (1792), captured at Bam after the fall of Kerman (November 1794) and killed', '贾法尔汗之子；失设拉子（1792年），克尔曼陷落后于巴姆被擒（1794年11月），遇害')],
   ZSRC, title=KHAN)

# --- Qajar Iran (P00903; D4 a)
LQ = ('enwiki "List of monarchs of Persia", "Qajar Iran" and the rulers\' articles', '英文维基“波斯君主列表”“卡扎尔伊朗”及诸统治者条目')
RR(QAJ, LQ, [
    (None, 'Mohammad Hasan Khan Qajar', '穆罕默德·哈桑汗·卡扎尔', 1747, 1759, MO, C_, X, 'chief of the Qoyunlu Qajars, son of Fath-Ali Khan Qajar; seized Astarabad on Nader\'s death, struck gold coins at Isfahan and Tabriz; killed at Astarabad (1759)', '卡扎尔部科云卢支首领，法特赫-阿里汗·卡扎尔之子；纳迪尔卒后据阿斯塔拉巴德，于伊斯法罕与大不里士铸金币；死于阿斯塔拉巴德（1759年）', 'disputed'),
    (None, 'Agha Mohammad Khan', '阿迦·穆罕默德汗', 1779, 1789, MO, X, X, 'eldest son of Mohammad Hasan Khan; escaped from Shiraz on Karim Khan\'s death (1779), took Mazandaran and made Tehran his capital (1786); styled khan until his enthronement', '穆罕默德·哈桑汗之长子；卡里姆汗卒时逃离设拉子（1779年），据马赞德兰，以德黑兰为都（1786年）；即位前称汗'),
    ('R016652', 'Agha Mohammad Shah', '阿迦·穆罕默德沙', 1789, 1797, MO, X, X, 'enthroned as shah (1789), crowned shahanshah (March 1796); murdered at Shusha (17 June 1797)', '即位为沙（1789年），加冕为沙汉沙（1796年3月）；遇刺于舒沙（1797年6月17日）', '', SHAH),
    ('R016653', 'Fath-Ali Shah', '法特赫-阿里沙', 1797, 1834, MO, X, X, 'Baba Khan, nephew of Agha Mohammad Khan; d. 23 October 1834', '巴巴汗，阿迦·穆罕默德汗之侄；卒于1834年10月23日', '', SHAH),
    ('R016654', 'Mohammad Shah', '穆罕默德沙', 1834, 1848, MO, X, X, 'grandson of Fath-Ali Shah, son of Abbas Mirza; d. 5 September 1848', '法特赫-阿里沙之孙，阿拔斯·米尔扎之子；卒于1848年9月5日', '', SHAH),
    ('R016655', 'Naser al-Din Shah', '纳赛尔丁沙', 1848, 1896, MO, X, X, 'son of Mohammad Shah; assassinated (1 May 1896)', '穆罕默德沙之子；遇刺（1896年5月1日）', '', SHAH),
    ('R016656', 'Mozaffar ad-Din Shah', '穆扎法尔丁沙', 1896, 1907, MO, X, X, 'son of Naser al-Din Shah; signed the constitution (1906); d. 3 January 1907', '纳赛尔丁沙之子；签署宪法（1906年）；卒于1907年1月3日', '', SHAH),
    ('R016657', 'Mohammad Ali Shah', '穆罕默德·阿里沙', 1907, 1909, MO, X, X, 'son of Mozaffar ad-Din Shah; bombarded the Majlis (1908); deposed by the constitutionalists (16 July 1909)', '穆扎法尔丁沙之子；炮轰议会（1908年）；为立宪派所废（1909年7月16日）', '', SHAH),
    ('R016658', 'Ahmad Shah', '艾哈迈德沙', 1909, 1925, MO, X, X, 'son of Mohammad Ali Shah, aged eleven at his accession, crowned 1914; deposed by the Majlis (31 October 1925) while abroad', '穆罕默德·阿里沙之子，即位时十一岁，1914年加冕；在国外时为议会所废（1925年10月31日）', '', SHAH),
    (None, 'Azod al-Molk', '阿佐德·莫尔克', 1909, 1910, RG, X, X, 'Ali Reza Khan Qajar, head of the Qajar tribe; regent for Ahmad Shah until his death (September 1910)', '阿里·礼萨汗·卡扎尔，卡扎尔部首领；为艾哈迈德沙摄政至卒（1910年9月）', '', REG),
    (None, 'Naser ol-Molk', '纳赛尔·莫尔克', 1910, 1914, RG, X, X, 'Abolqasem Khan Qaragozlu, regent until Ahmad Shah came of age and was crowned (July 1914)', '阿布勒卡西姆汗·卡拉戈兹卢，摄政至艾哈迈德沙成年加冕（1914年7月）', '', REG)],
   QSRC, title=KHAN)
# heads of government under the constitution (A.3: constitutional monarchy = monarch + head of government); 1908–1909 (the Lesser Autocracy) has no rows
LPM = ('enwiki "List of prime ministers of Iran"', '英文维基“伊朗首相列表”')
PMS = [('Soltan-Ali Vazir-e Afkham', '苏尔坦-阿里·瓦齐尔·阿夫哈姆', 1907, 1907, 'acting, 21 March – 29 April 1907', '代理，1907年3月21日—4月29日', 'true'),
       ('Ali-Asghar Khan Atabak', '阿里-阿斯加尔汗·阿塔巴克', 1907, 1907, 'Amin al-Soltan; 4 May – 31 August 1907, assassinated', '阿明·苏尔坦；1907年5月4日—8月31日，遇刺', 'false'),
       ('Ahmad Moshir al-Saltaneh', '艾哈迈德·穆希尔·萨尔塔内', 1907, 1907, '16 September – 27 October 1907 (his second term, June 1908 – April 1909, fell in the Lesser Autocracy)', '1907年9月16日—10月27日（其第二任1908年6月—1909年4月在小专制时期）', 'false'),
       ('Abolqasem Naser ol-Molk', '阿布勒卡西姆·纳赛尔·莫尔克', 1907, 1907, '27 October – 21 December 1907', '1907年10月27日—12月21日', 'false'),
       ('Hossein-Qoli Nezam al-Saltaneh Mafi', '侯赛因-库利·内扎姆·萨尔塔内·马菲', 1907, 1908, '21 December 1907 – 21 May 1908', '1907年12月21日—1908年5月21日', 'false'),
       ('Mohammad Vali Khan Tonekaboni', '穆罕默德·瓦利汗·托内卡博尼', 1909, 1910, 'Sepahdar; 30 September 1909 – 25 July 1910', '塞帕赫达尔；1909年9月30日—1910年7月25日', 'false'),
       ('Mostowfi ol-Mamalek', '穆斯塔菲·马马莱克', 1910, 1911, 'Hasan Mostowfi; 25 July 1910 – 12 March 1911', '哈桑·穆斯塔菲；1910年7月25日—1911年3月12日', 'false'),
       ('Mohammad Vali Khan Tonekaboni', '穆罕默德·瓦利汗·托内卡博尼', 1911, 1911, '12 March – 26 July 1911', '1911年3月12日—7月26日', 'false'),
       ('Najaf-Qoli Khan Bakhtiari', '纳杰夫-库利汗·巴赫蒂亚里', 1911, 1913, 'Samsam al-Saltaneh; 26 July 1911 – January 1913', '萨姆萨姆·萨尔塔内；1911年7月26日—1913年1月', 'false'),
       ('Mohammad-Ali Ala ol-Saltaneh', '穆罕默德-阿里·阿拉·萨尔塔内', 1913, 1913, '18 January – 16 August 1913', '1913年1月18日—8月16日', 'false'),
       ('Mostowfi ol-Mamalek', '穆斯塔菲·马马莱克', 1913, 1915, '17 August 1913 – 14 March 1915', '1913年8月17日—1915年3月14日', 'false'),
       ('Hassan Pirnia', '哈桑·皮尔尼亚', 1915, 1915, 'Moshir al-Dowleh; 14 March – 1 May 1915', '穆希尔·多莱；1915年3月14日—5月1日', 'false'),
       ('Abdol Majid Mirza', '阿卜杜勒·马吉德·米尔扎', 1915, 1915, 'Eyn al-Dowleh; 1 May – 18 August 1915', '埃因·多莱；1915年5月1日—8月18日', 'false'),
       ('Mostowfi ol-Mamalek', '穆斯塔菲·马马莱克', 1915, 1915, '18 August – 24 December 1915', '1915年8月18日—12月24日', 'false'),
       ('Abdol-Hossein Mirza Farmanfarma', '阿卜杜勒-侯赛因·米尔扎·法尔曼法尔马', 1915, 1916, '24 December 1915 – 29 February 1916', '1915年12月24日—1916年2月29日', 'false'),
       ('Mohammad Vali Khan Tonekaboni', '穆罕默德·瓦利汗·托内卡博尼', 1916, 1916, '5 March – 29 August 1916', '1916年3月5日—8月29日', 'false'),
       ('Vosugh od-Dowleh', '沃苏格·多莱', 1916, 1917, 'Hasan Vosugh; 29 August 1916 – 5 June 1917', '哈桑·沃苏格；1916年8月29日—1917年6月5日', 'false'),
       ('Mohammad-Ali Ala ol-Saltaneh', '穆罕默德-阿里·阿拉·萨尔塔内', 1917, 1917, '5 June – 21 November 1917', '1917年6月5日—11月21日', 'false'),
       ('Abdol Majid Mirza', '阿卜杜勒·马吉德·米尔扎', 1917, 1918, '21 November 1917 – 16 January 1918', '1917年11月21日—1918年1月16日', 'false'),
       ('Mostowfi ol-Mamalek', '穆斯塔菲·马马莱克', 1918, 1918, '16 January – 1 May 1918', '1918年1月16日—5月1日', 'false'),
       ('Najaf-Qoli Khan Bakhtiari', '纳杰夫-库利汗·巴赫蒂亚里', 1918, 1918, '1 May – 8 August 1918', '1918年5月1日—8月8日', 'false'),
       ('Vosugh od-Dowleh', '沃苏格·多莱', 1918, 1920, '8 August 1918 – 3 July 1920; the Anglo-Persian Agreement (1919)', '1918年8月8日—1920年7月3日；英波协定（1919年）', 'false'),
       ('Hassan Pirnia', '哈桑·皮尔尼亚', 1920, 1920, '3 July – 27 October 1920', '1920年7月3日—10月27日', 'false'),
       ('Fathollah Khan Akbar', '法特赫拉汗·阿克巴尔', 1920, 1921, 'Sepahdar-e Rashti; 27 October 1920 – 22 February 1921, overthrown by the coup', '塞帕赫达尔·拉什提；1920年10月27日—1921年2月22日，为政变所推翻', 'false'),
       ('Zia ol-Din Tabatabaee', '齐亚丁·塔巴塔巴伊', 1921, 1921, '24 February – 4 June 1921, after the coup with Reza Khan', '1921年2月24日—6月4日，与礼萨汗政变之后', 'false'),
       ('Qavam os-Saltaneh', '卡瓦姆·萨尔塔内', 1921, 1922, 'Ahmad Qavam; 4 June 1921 – 21 January 1922', '艾哈迈德·卡瓦姆；1921年6月4日—1922年1月21日', 'false'),
       ('Hassan Pirnia', '哈桑·皮尔尼亚', 1922, 1922, '21 January – 22 June 1922', '1922年1月21日—6月22日', 'false'),
       ('Qavam os-Saltaneh', '卡瓦姆·萨尔塔内', 1922, 1923, '22 June 1922 – 15 February 1923', '1922年6月22日—1923年2月15日', 'false'),
       ('Mostowfi ol-Mamalek', '穆斯塔菲·马马莱克', 1923, 1923, '15 February – 15 June 1923', '1923年2月15日—6月15日', 'false'),
       ('Hassan Pirnia', '哈桑·皮尔尼亚', 1923, 1923, '15 June – 26 October 1923', '1923年6月15日—10月26日', 'false'),
       ('Reza Khan', '礼萨汗', 1923, 1925, 'Sardar Sepah, minister of war from 1921; prime minister from 26 October 1923; head of the provisional government after the deposition and shah from 12 December 1925 (P01094)', '萨达尔·塞帕赫，1921年起任陆军大臣；1923年10月26日起任首相；王朝被废后领临时政府，1925年12月12日起为沙（P01094）', 'false')]
for en, zh, s, e, xe, xz, act in PMS:
    R(QAJ, None, en, zh, s, e, PM, HG, lst=LPM, x_en=xe, x_zh=xz, src=W, acting=act)

# --- the khanates (enwiki lists and ruwiki lists; reigns ending after the khanate's end are cut to it and noted)
def LK(enart, ruart):
    return (f'enwiki "{enart}"; ruwiki "{ruart}"', f'英文维基“{enart}”；俄文维基“{ruart}”')
RR(ERI, LK('Erivan Khanate', 'Эриванское ханство'), [
    (None, 'Hasan Ali Khan Qajar', '哈桑·阿里汗·卡扎尔', 1755, 1759, MO, X, C_, 'khan for the third time (1755) after short spells in 1750 and 1752; succeeded by his brother c. 1759–60 (ruwiki 1755–1759)', '1750与1752年短暂在任后第三次为汗（1755年）；约1759—1760年由其弟继位（俄文维基1755—1759年）'),
    (None, 'Hoseyn Ali Khan', '侯赛因·阿里汗', 1759, 1783, MO, C_, X, 'brother of Hasan Ali; tributary to Heraclius II; d. 1783 (enwiki list 1762–83)', '哈桑·阿里之弟；向埃雷克勒二世纳贡；卒于1783年（英文维基列表作1762—1783年）', 'disputed'),
    (None, 'Gholam Ali Khan', '古拉姆·阿里汗', 1783, 1784, MO, X, X, 'son of Hasan Ali; assassinated soon after his accession', '哈桑·阿里之子；即位不久遇刺'),
    (None, 'Mohammad Khan Qajar', '穆罕默德汗·卡扎尔', 1784, 1795, MO, X, X, 'younger brother of Gholam Ali; arrested by Agha Mohammad Khan (1795)', '古拉姆·阿里之弟；为阿迦·穆罕默德汗所拘（1795年）'),
    (None, 'Mohammad Khan Qajar', '穆罕默德汗·卡扎尔', 1797, 1805, MO, X, X, 'reinstated by Fath-Ali Shah (1797); replaced by Mehdi Qoli Khan (1805; ruwiki 1805/1806)', '法特赫-阿里沙复立之（1797年）；为迈赫迪·库利汗所代（1805年；俄文维基1805/1806年）')],
   KSRC)
RR(KAR, LK('Karabakh Khanate', 'Карабахское ханство'), [
    (None, 'Panah Ali Khan', '帕纳赫·阿里汗', 1747, 1759, MO, X, C_, 'Javanshir chief; seized Karabakh on Nader\'s death, confirmed khan by Adel Shah (1748); built Shusha; taken to Shiraz by Karim Khan and died there (1759 or 1763)', '贾万希尔首领；纳迪尔卒后据卡拉巴赫，1748年阿德尔沙封为汗；建舒沙；为卡里姆汗带往设拉子，卒于其地（1759或1763年）', 'disputed'),
    (None, 'Ibrahim Khalil Khan', '易卜拉欣·哈利勒汗', 1759, 1805, MO, C_, X, 'son of Panah Ali Khan; khan from 1759 or 1763 to his death (1806), signed Kurekchay (1805); succeeded by his son Mehdi Qoli Khan (1806–1822) under Russia', '帕纳赫·阿里汗之子；自1759或1763年为汗至卒（1806年），签库雷克柴条约（1805年）；其子迈赫迪·库利汗于俄国下继位（1806—1822年）', 'disputed')],
   KSRC2)
RR(GAN, LK('Ganja Khanate', 'Гянджинское ханство'), [
    (None, 'Shahverdi Khan', '沙赫韦尔迪汗', 1747, 1761, MO, X, X, 'of the Ziyadoghlu Qajars; took Ganja with Georgian help (ruwiki 1747–1760)', '齐亚德奥卢卡扎尔家；借格鲁吉亚之助取占贾（俄文维基1747—1760年）'),
    (None, 'Muhammad Hasan Khan', '穆罕默德·哈桑汗', 1761, 1781, MO, X, X, 'son of Shahverdi Khan, installed with Georgian help (ruwiki 1760–1782)', '沙赫韦尔迪汗之子，借格鲁吉亚之助即位（俄文维基1760—1782年）'),
    (None, 'Ibrahim Khalil Khan', '易卜拉欣·哈利勒汗', 1781, 1784, MO, X, X, 'khan of Karabakh, holding Ganja jointly with Heraclius II (ruwiki 1782–1784)', '卡拉巴赫汗，与埃雷克勒二世共据占贾（俄文维基1782—1784年）'),
    (None, 'Hajji Beg', '哈吉·贝格', 1784, 1786, MO, X, X, 'kinsman of Shahverdi Khan, rose against the Georgians (ruwiki has Muhammad Hasan Khan restored in 1784)', '沙赫韦尔迪汗之族人，起兵抗格鲁吉亚人（俄文维基作1784年穆罕默德·哈桑汗复位）', 'disputed'),
    (None, 'Rahim Khan', '拉希姆汗', 1786, 1786, MO, X, X, 'son of Shahverdi Khan, soon dethroned (ruwiki 1785–1786)', '沙赫韦尔迪汗之子，旋被废（俄文维基1785—1786年）'),
    (None, 'Javad Khan', '贾瓦德汗', 1786, 1804, MO, X, X, 'son of Shahverdi Khan; fell defending the citadel (3/15 January 1804)', '沙赫韦尔迪汗之子；守内城战死（1804年1月3/15日）')],
   'enwiki;' + RU + ';' + IGA)
RR(SHA, LK('Shaki Khanate', 'Шекинское ханство'), [
    (None, 'Haji Chalabi Khan', '哈吉·切莱比汗', 1747, 1755, MO, X, X, 'leader of the revolt of 1743 (ruwiki: khan 1743–1746 and 1747–1755); d. 1755', '1743年起事之领袖（俄文维基：1743—1746与1747—1755年为汗）；卒于1755年'),
    (None, 'Agha Kishi Khan', '阿迦·基希汗', 1755, 1759, MO, X, X, 'second son of Haji Chalabi; killed when Mohammad Khan of Kazikumukh seized Shaki (1759)', '哈吉·切莱比次子；加济库穆赫之穆罕默德汗据舍基时被杀（1759年）'),
    (None, 'Muhammad Husayn Khan Mushtaq', '穆罕默德·侯赛因汗·穆什塔格', 1759, 1780, MO, X, X, 'grandson of Haji Chalabi; moved the capital to Nukha (1772)', '哈吉·切莱比之孙；迁都努哈（1772年）'),
    (None, 'Haji Abdulqadir Khan', '哈吉·阿卜杜勒卡迪尔汗', 1780, 1783, MO, X, X, 'fourth son of Haji Chalabi; killed his nephew Muhammad Husayn', '哈吉·切莱比第四子；杀其侄穆罕默德·侯赛因'),
    (None, 'Muhammad Hasan Khan', '穆罕默德·哈桑汗', 1783, 1795, MO, X, X, 'eldest son of Muhammad Husayn Khan; deposed by his brother Salim', '穆罕默德·侯赛因汗之长子；为其弟塞利姆所废'),
    (None, 'Salim Khan', '塞利姆汗', 1795, 1797, MO, X, X, 'third son of Muhammad Husayn Khan', '穆罕默德·侯赛因汗第三子'),
    (None, 'Muhammad Hasan Khan', '穆罕默德·哈桑汗', 1797, 1802, MO, X, X, 'restored (ruwiki: to 1805)', '复位（俄文维基：至1805年）', 'disputed'),
    (None, 'Salim Khan', '塞利姆汗', 1802, 1805, MO, X, X, 'restored; accepted Russian suzerainty (May 1805), revolted and fled (1806)', '复位；接受俄国宗主权（1805年5月），后叛而出奔（1806年）', 'disputed')],
   KSRC2)
RR(SHI, LK('Shirvan Khanate', 'Ширванское ханство'), [
    (None, 'Hajji Mohammad Ali Khan', '哈吉·穆罕默德·阿里汗', 1748, 1763, MO, C_, X, 'founder at New Shamakhi; displaced by Mohammad Khan of Kazikumukh in 1760–1762 (ruwiki 1748–1760, 1762–1765; enwiki list 1761–1763)', '新沙马基之创立者；1760—1762年为加济库穆赫之穆罕默德汗所逐（俄文维基1748—1760、1762—1765年；英文维基列表1761—1763年）', 'disputed'),
    (None, 'Aghasi Khan', '阿加西汗', 1763, 1768, MO, X, X, 'kinsman of Hajji Mohammad Ali, khan with Mohammad Said Khan by Karim Khan\'s grant; blinded by Hosein Khan of Shaki (1768; ruwiki 1765–1768)', '哈吉·穆罕默德·阿里之族人，得卡里姆汗授与穆罕默德·赛义德汗同为汗；为舍基之侯赛因汗刺瞎（1768年；俄文维基1765—1768年）', 'disputed'),
    (None, 'Mohammad Said Khan', '穆罕默德·赛义德汗', 1763, 1768, MO, X, X, 'brother and co-ruler of Aghasi; imprisoned by Fath-Ali Khan of Quba (1768)', '阿加西之兄弟兼共治者；为库巴之法特赫-阿里汗所囚（1768年）', 'disputed'),
    (None, 'Aghasi Khan', '阿加西汗', 1774, 1782, MO, X, X, 'restored though blind (enwiki list 1774–1782 with Mohammad Said; ruwiki 1778–1786, killed 1786)', '虽盲复位（英文维基列表1774—1782年与穆罕默德·赛义德同；俄文维基1778—1786年，1786年被杀）', 'disputed'),
    (None, 'Muhammad Riza Khan', '穆罕默德·礼萨汗', 1782, 1785, MO, X, X, 'enwiki list', '英文维基列表', 'disputed'),
    (None, 'Fath-Ali Khan', '法特赫-阿里汗', 1785, 1789, MO, X, X, 'khan of Quba, holding Shirvan (enwiki list; ruwiki has him overlord 1773–1786)', '库巴汗，据希尔万（英文维基列表；俄文维基以其1773—1786年为宗主）', 'disputed'),
    (None, 'Askar Khan', '阿斯卡尔汗', 1789, 1789, MO, X, X, 'enwiki list (ruwiki 1786–1789)', '英文维基列表（俄文维基1786—1789年）', 'disputed'),
    (None, 'Qasim Khan', '卡西姆汗', 1789, 1792, MO, X, X, 'enwiki list', '英文维基列表'),
    (None, 'Mostafa Khan', '穆斯塔法汗', 1792, 1806, MO, X, X, 'son of Aghasi Khan; swore allegiance to Russia (6 January 1806); fled to Iran (1820)', '阿加西汗之子；向俄国宣誓效忠（1806年1月6日）；出奔伊朗（1820年）')],
   KSRC2)
RR(QUB, LK('Quba Khanate', 'Кубинское ханство'), [
    (None, 'Hossein-Ali Khan', '侯赛因-阿里汗', 1747, 1758, MO, X, X, 'khan under Nader Shah (ruwiki from 1734); took Salyan (1755)', '纳迪尔沙治下之汗（俄文维基1734年起）；取萨利扬（1755年）'),
    (None, 'Fath-Ali Khan', '法特赫-阿里汗', 1758, 1789, MO, X, X, 'son of Hossein-Ali; took Derbent, Baku and Shirvan; d. 1789', '侯赛因-阿里之子；取杰尔宾特、巴库与希尔万；卒于1789年'),
    (None, 'Ahmad Khan', '艾哈迈德汗', 1789, 1791, MO, X, X, 'son of Fath-Ali Khan', '法特赫-阿里汗之子'),
    (None, 'Shaykh Ali Khan', '谢赫·阿里汗', 1791, 1806, MO, X, X, 'brother of Ahmad Khan; fled to Dagestan when the Russians took Quba (1806)', '艾哈迈德汗之弟；俄军取库巴时奔达吉斯坦（1806年）')],
   KSRC)
RR(BAK, LK('Baku Khanate', 'Бакинское ханство'), [
    (None, 'Mirza Muhammad Khan I', '米尔扎·穆罕默德汗一世', 1747, 1768, MO, X, X, 'son of Dargah Quli Khan; governor of Baku from 1735 (enwiki), khan 1748–1767 (ruwiki)', '达尔加赫·库利汗之子；1735年起为巴库总督（英文维基），1748—1767年为汗（俄文维基）'),
    (None, 'Fath-Ali Khan', '法特赫-阿里汗', 1768, 1770, MO, X, X, 'khan of Quba, captured Baku (enwiki; not in the ruwiki list)', '库巴汗，取巴库（英文维基；俄文维基列表无）', 'disputed'),
    (None, 'Abd Allah Beg', '阿卜杜拉·贝格', 1770, 1772, MO, X, X, 'brother of Fath-Ali Khan, to whom he ceded Baku (enwiki)', '法特赫-阿里汗之弟，受让巴库（英文维基）', 'disputed'),
    (None, 'Malik Muhammad Khan', '马利克·穆罕默德汗', 1772, 1783, MO, X, X, 'son of Mirza Muhammad Khan I (ruwiki 1767–1784)', '米尔扎·穆罕默德汗一世之子（俄文维基1767—1784年）'),
    (None, 'Mirza Muhammad Khan II', '米尔扎·穆罕默德汗二世', 1783, 1791, MO, X, X, 'son of Malik Muhammad Khan', '马利克·穆罕默德汗之子'),
    (None, 'Muhammad Quli Khan', '穆罕默德·库利汗', 1791, 1792, MO, X, X, 'deposed Mirza Muhammad Khan II', '废米尔扎·穆罕默德汗二世'),
    (None, 'Husayn Quli Khan', '侯赛因·库利汗', 1792, 1797, MO, X, X, 'grandson of Mirza Muhammad Khan I', '米尔扎·穆罕默德汗一世之孙'),
    (None, 'Mirza Muhammad Khan II', '米尔扎·穆罕默德汗二世', 1797, 1801, MO, X, X, 'regained Baku from Husayn Quli (enwiki; ruwiki has Husayn Quli 1792–1806 throughout)', '自侯赛因·库利手中复得巴库（英文维基；俄文维基作侯赛因·库利1792—1806年一直在位）', 'disputed'),
    (None, 'Husayn Quli Khan', '侯赛因·库利汗', 1801, 1806, MO, X, X, 'regained Baku; had Tsitsianov killed (8 February 1806) and fled (October 1806)', '复得巴库；刺杀齐齐阿诺夫（1806年2月8日），出奔（1806年10月）')],
   KSRC)
RR(TAL, LK('Talysh Khanate', 'Талышское ханство'), [
    (None, 'Jamal al-Din Khan', '贾迈勒丁汗', 1747, 1787, MO, X, X, 'Qara Khan, son of Seyyed Abbas; d. June/July 1787 (ruwiki 1747–1786)', '卡拉汗，赛义德·阿拔斯之子；卒于1787年6/7月（俄文维基1747—1786年）'),
    (None, 'Mir-Mostafa Khan', '米尔-穆斯塔法汗', 1787, 1802, MO, X, X, 'son of Jamal al-Din; under Russian protection from 1802, khan until his death (7 August 1814)', '贾迈勒丁之子；1802年起受俄国保护，为汗至卒（1814年8月7日）')],
   KSRC, cert='disputed')
RR(NAK, LK('Nakhchivan Khanate', 'Нахичеванское ханство'), [
    (None, 'Heydar Qoli Khan', '海达尔·库利汗', 1747, 1764, MO, X, X, 'Kangarlu, founder of the khanate', '坎格尔卢家，汗国创立者'),
    (None, 'Hajji Khan', '哈吉汗', 1764, 1769, MO, X, X, 'Kangarlu (ruwiki)', '坎格尔卢家（俄文维基）'),
    (None, 'Rahim Khan', '拉希姆汗', 1769, 1770, MO, X, X, 'Kangarlu (ruwiki)', '坎格尔卢家（俄文维基）'),
    (None, 'Ali Qoli Khan', '阿里·库利汗', 1770, 1773, MO, X, X, 'Kangarlu (ruwiki)', '坎格尔卢家（俄文维基）'),
    (None, 'Vali Qoli Khan', '瓦利·库利汗', 1773, 1781, MO, X, X, 'Kangarlu (ruwiki)', '坎格尔卢家（俄文维基）'),
    (None, 'Abbas Qoli Khan', '阿拔斯·库利汗', 1781, 1783, MO, X, X, 'Kangarlu, first of six spells (ruwiki)', '坎格尔卢家，六度在位之首（俄文维基）'),
    (None, 'Jafar Qoli Khan', '贾法尔·库利汗', 1783, 1787, MO, X, X, 'Kangarlu (ruwiki)', '坎格尔卢家（俄文维基）'),
    (None, 'Abbas Qoli Khan', '阿拔斯·库利汗', 1787, 1787, MO, X, X, 'second spell (ruwiki)', '第二次（俄文维基）'),
    (None, 'Kalb-Ali Khan', '卡尔布-阿里汗', 1787, 1797, MO, X, X, 'Kangarlu; sought contact with Russia, seized and blinded at Tehran by Agha Mohammad Khan (1796; ruwiki to 1797)', '坎格尔卢家；与俄接触，为阿迦·穆罕默德汗擒至德黑兰刺瞎（1796年；俄文维基至1797年）'),
    (None, 'Abbas Qoli Khan', '阿拔斯·库利汗', 1797, 1801, MO, X, X, 'third spell (ruwiki); enwiki has Kalb-Ali reinstated by Fath-Ali Shah in 1797', '第三次（俄文维基）；英文维基作1797年法特赫-阿里沙复立卡尔布-阿里', 'disputed'),
    (None, 'Kalb-Ali Khan', '卡尔布-阿里汗', 1801, 1804, MO, X, X, 'second spell (ruwiki)', '第二次（俄文维基）', 'disputed'),
    (None, 'Abbas Qoli Khan', '阿拔斯·库利汗', 1804, 1804, MO, X, X, 'fourth spell (ruwiki)', '第四次（俄文维基）', 'disputed'),
    (None, 'Kalb-Ali Khan', '卡尔布-阿里汗', 1804, 1807, MO, X, X, 'third spell (ruwiki)', '第三次（俄文维基）', 'disputed'),
    (None, 'Abbas Qoli Khan', '阿拔斯·库利汗', 1807, 1808, MO, X, X, 'fifth spell (ruwiki)', '第五次（俄文维基）', 'disputed'),
    (None, 'Kalb-Ali Khan', '卡尔布-阿里汗', 1808, 1808, MO, X, X, 'fourth spell, during the Russian occupation (ruwiki)', '第四次，俄军占领时（俄文维基）', 'disputed'),
    (None, 'Karim Khan', '卡里姆汗', 1808, 1809, MO, X, X, 'Kangarlu, first spell (ruwiki); Abbas Mirza annexed the khanate (1809)', '坎格尔卢家，首次（俄文维基）；阿拔斯·米尔扎并其汗国（1809年）', 'disputed')],
   KSRC)
R(AZA, None, 'Azad Khan', '阿扎德汗', 1752, 1757, KHAN, MO, lst=('enwiki "Azad Khan Afghan"', '英文维基“阿扎德汗·阿富汗”'),
  x_en='Ghilji Pashtun, son of Sulaiman Khan, a commander of Nader Shah; also styled Azad Shah; fled to Baghdad (1757), later at Karim Khan\'s court; d. 1781', x_zh='吉尔扎伊普什图人，苏莱曼汗之子，纳迪尔沙之将；亦称阿扎德沙；1757年奔巴格达，后居卡里姆汗宫廷；卒于1781年', src='enwiki;' + IZ)
R(URM, None, 'Fath-Ali Khan Afshar', '法特赫-阿里汗·阿夫沙尔', 1759, 1763, KHAN, MO, lst=('enwiki "Fath-Ali Khan Afshar"', '英文维基“法特赫-阿里汗·阿夫沙尔”'),
  x_en='chief of the Afshars of Urmia; captured by Karim Khan (February 1763), executed July 1764', x_zh='乌尔米耶阿夫沙尔部首领；为卡里姆汗所擒（1763年2月），1764年7月被处死', src='enwiki;' + IZ)
assert {r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED} == set(), \
    ('unchecked legacy ruler rows left', sorted(r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED))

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
    for i, g_ in enumerate(govs):                 # (type, en, zh, start, end)
        att_rng(pid, 'government_type', g_[0], '', g_[3] or s_, g_[4] or e_, 'true' if i == 0 else 'false', g_[1], g_[2])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4], r[5]) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, role, a, b, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
TW = ('rel.twelver_islam', 'Twelver Shiism, the religion of the state', '十二伊玛目什叶派，国教')
PE = ('lang.persian', 'Persian, of the court, chancery and literature', '波斯语，宫廷、文书与文学之语言')
AZT = ('lang.azerbaijani', 'Azerbaijani Turkic, spoken at court and in the army', '阿塞拜疆突厥语，宫廷与军中所用')
SHAHG = ('Autocratic rule of the shah through the court, the provincial governors and the tribal chiefs', '沙经宫廷、诸省总督与部落首领之专制统治')
S(SAF, [(ABS, 'Autocratic rule of the shah, with the Qizilbash amirs and, from Abbas I, the ghulams', '沙之专制统治，辅以红头诸将，阿拔斯一世起辅以古拉姆', 1501, 1732),
        ('gov.mon.dual', 'Nader as regent and real ruler beside the infant Abbas III', '纳迪尔为摄政与实际统治者，与幼主阿拔斯三世并立', 1732, 1736)],
  [('place.tabriz', 1501, 1555, 'Tabriz', '大不里士'), ('place.qazvin', 1555, 1598, 'Qazvin', '加兹温'), ('place.isfahan', 1598, 1722, 'Isfahan', '伊斯法罕'),
   ('place.qazvin', 1722, 1729, 'Qazvin and Tahmasp II\'s moving court in the north', '加兹温与塔赫马斯普二世在北方之行在', 'seat', 'disputed'), ('place.isfahan', 1729, 1736, 'Isfahan', '伊斯法罕')],
  [TW], [PE, AZT], [('eth.persian', 'The Safavid house, of Iranian (possibly Kurdish) origin and Turkic speech', '萨非家族，出自伊朗（或库尔德）而操突厥语', 'disputed')])
S(AFS, [(ABS, SHAHG[0], SHAHG[1], 1736, 1796)], [('place.mashhad', 0, 0, 'Mashhad', '马什哈德')], [TW, ('rel.sunni_islam', 'Nader\'s attempt to have the Ja\'fari school accepted as a fifth Sunni school (1736–1747)', '纳迪尔欲以贾法里派为逊尼第五学派（1736—1747年）', 'disputed', 1736, 1747)],
  [PE, AZT], [('eth.turkoman', 'The Afshar tribe (Qereqlu branch)', '阿夫沙尔部（克雷克卢支）')])
S(ZND, [('gov.mon.dual', 'The vakil ruling for the figurehead Ismail III; the throne left empty after 1773', '瓦基勒为傀儡伊斯玛仪三世统治；1773年后王位虚悬', 1750, 1779),
        (ABS, 'Rule of the Zand khans', '赞德诸汗之统治', 1779, 1794)],
  [('place.isfahan', 1750, 1762, 'Isfahan', '伊斯法罕'), ('place.shiraz', 1762, 1794, 'Shiraz', '设拉子')], [TW], [PE], [('eth.lur', 'The Zand clan of the Laks', '拉克部赞德氏族')])
S(QAJ, [(ABS, SHAHG[0], SHAHG[1], 1747, 1906), ('gov.mon.constitutional', 'The Fundamental Law (1906) and its Supplement (1907), with the Majlis and a cabinet', '《基本法》（1906年）及其补编（1907年），有议会与内阁', 1906, 1908),
        (ABS, 'Mohammad Ali Shah\'s rule after the bombardment of the Majlis', '炮轰议会后穆罕默德·阿里沙之统治', 1908, 1909),
        ('gov.mon.constitutional', 'The restored constitution: regents, the Majlis and responsible cabinets', '恢复之宪政：摄政、议会与责任内阁', 1909, 1925)],
  [('place.gorgan', 1747, 1786, 'Astarabad (Gorgan), the Qajar seat', '阿斯塔拉巴德（戈尔甘），卡扎尔之驻地'), ('place.tehran', 1786, 1925, 'Tehran', '德黑兰')],
  [TW], [PE], [('eth.turkoman', 'The Qajar tribe (Qoyunlu branch)', '卡扎尔部（科云卢支）')])
KG = ('Hereditary rule of the khan with his council of begs, under nominal Iranian suzerainty', '汗与诸伯克议事会之世袭统治，名义上属伊朗宗主')
KPE = ('lang.persian', 'Persian, of the chancery and coinage', '波斯语，文书与钱币之语言')
KAZ = ('lang.azerbaijani', 'Azerbaijani Turkic, the spoken language of the khans', '阿塞拜疆突厥语，诸汗之口语')
KTW = ('rel.twelver_islam', 'Twelver Shiism of the khans', '诸汗所奉之十二伊玛目什叶派')
MUS = ('rel.islam', 'Islam of the khans (Shia and Sunni subjects)', '诸汗所奉之伊斯兰教（臣民分什叶与逊尼）')
KAE = lambda en, zh: [('eth.azerbaijani', en, zh)]
for pid, cap, rel, eth in [
        (ERI, ('place.yerevan', 0, 0, 'Erivan', '埃里温'), KTW, KAE('The Qajar khans of Erivan', '埃里温之卡扎尔诸汗')),
        (KAR, ('place.shusha', 0, 0, 'Shusha (Panahabad), from the 1750s; earlier Bayat and Shahbulag', '舒沙（帕纳哈巴德），1750年代起；此前为巴亚特与沙赫布拉格'), KTW, KAE('The Javanshir khans', '贾万希尔诸汗')),
        (GAN, ('place.ganja', 0, 0, 'Ganja', '占贾'), KTW, KAE('The Ziyadoghlu Qajars', '齐亚德奥卢卡扎尔家')),
        (SHA, ('place.shaki', 0, 0, 'Shaki, Nukha from 1772', '舍基，1772年起努哈'), MUS, KAE('The house of Haji Chalabi', '哈吉·切莱比家族')),
        (SHI, ('place.shamakhi', 0, 0, 'New Shamakhi (Akhsu) and Old Shamakhi', '新沙马基（阿克苏）与旧沙马基'), MUS, KAE('The family of Hajji Mohammad Ali and Aghasi Khan', '哈吉·穆罕默德·阿里与阿加西汗之家族')),
        (QUB, ('place.quba', 0, 0, 'Quba; Derbent also held from 1759', '库巴；1759年起兼据杰尔宾特'), MUS, KAE('The khans of Quba (Lezgin or Qaytaq origins disputed)', '库巴诸汗（列兹金或凯塔格渊源存疑）')),
        (BAK, ('place.baku', 0, 0, 'Baku', '巴库'), KTW, KAE('The house of Dargah Quli Khan', '达尔加赫·库利汗家族')),
        (TAL, ('place.lankaran', 0, 0, 'Lankaran', '连科兰'), KTW, [('eth.talysh', 'The Talysh sayyid house of Seyyed Abbas', '赛义德·阿拔斯之塔雷什赛义德家族')]),
        (NAK, ('place.nakhchivan', 0, 0, 'Nakhchivan', '纳希切万'), KTW, KAE('The Kangarlu khans', '坎格尔卢诸汗'))]:
    S(pid, [(ABS, KG[0], KG[1], 0, 0)], [cap], [rel], [KPE, KAZ], eth)
S(AZA, [(ABS, 'Rule of a military chief through allied Kurdish and Turkic chiefs', '军事首领经结盟之库尔德与突厥诸首领统治', 0, 0)], [('place.urmia', 0, 0, 'Urmia (and Tabriz)', '乌尔米耶（与大不里士）', 'seat', 'disputed')],
  [('rel.sunni_islam', 'Sunni Islam of Azad Khan; Twelver Shiism of most subjects', '阿扎德汗奉逊尼派；臣民多奉十二伊玛目什叶派')], [PE], [('eth.pashtun', 'Azad Khan, a Ghilji Pashtun', '阿扎德汗，吉尔扎伊普什图人')])
S(URM, [(ABS, 'Rule of the Afshar chief of Urmia over Azerbaijan', '乌尔米耶阿夫沙尔首领对阿塞拜疆之统治', 0, 0)], [('place.urmia', 0, 0, 'Urmia', '乌尔米耶')], [TW], [PE, AZT],
  [('eth.turkoman', 'The Afshars of Urmia', '乌尔米耶之阿夫沙尔部')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; Iran had perhaps 5–10 million people between 1500 and 1900, falling after the wars of 1722–1747 and the famines of '
        '1870–1872 and 1917–1919; the khanates from the Russian surveys of the 1820s).',
        '人口：估计（数量级；1500—1900年伊朗或有五百万至一千万人，1722—1747年战乱与1870—1872、1917—1919年饥荒后减少；诸汗国据1820年代俄国调查）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
NOP = ('(no Cliopatria polygon of its own; the composite "Khanates of the Caucasus" is 88 thousand km²)', '（Cliopatria无单独多边形；复合之“高加索诸汗国”为八万八千平方公里）')
MEAS = {
    SAF: [G(2846.3, 1515, 5, 'Safavid Dynasty', '1512–1515'), G(2581.7, 1560, 6, 'Safavid Dynasty', '1556–1578'), G(2581.7, 1585, 5.5, 'Safavid Dynasty', '1579–1587', 'Before the Ottoman gains of 1578–1590 are shown.', '尚未计1578—1590年奥斯曼所得。', 'disputed'),
          G(2599.4, 1620, 8, 'Safavid Dynasty', '1612–1625'), G(2617.5, 1650, 9, 'Safavid Dynasty', '1648–1705'), G(2617.5, 1690, 9.5, 'Safavid Dynasty', '1648–1705'),
          G(1372.7, 1725, 7, 'Safavid Dynasty', '1721–1726', 'Probably includes land held by the Hotaks, Ottomans and Russians.', '或含霍塔克、奥斯曼与俄国所据之地。', 'disputed'),
          G(1594.9, 1735, 6, 'Afsharid Iran', '1734–1737', 'Nader\'s realm under the infant Abbas III.', '幼主阿拔斯三世下纳迪尔之疆域。')],
    AFS: [G(3458.9, 1745, 6, 'Afsharid Iran', '1744–1747'), G(1748.6, 1749, 5, 'Afsharid Iran', '1748–1751', 'Probably too large for the war of succession.', '于继位之战期间或偏大。', 'disputed'),
          E(150, 1770, 0.75, 'western Khorasan round Mashhad (Cliopatria\'s "Afsharid Iran" 1752–1756 is 926.7 thousand km², much larger than the land Shahrokh held).', '马什哈德周围之西呼罗珊（Cliopatria“阿夫沙尔伊朗”1752—1756年为九十二万六千七百平方公里，远大于沙哈鲁所据）。')],
    ZND: [G(1585.7, 1760, 4.5, 'Zand Dynasty', '1757–1761', 'Includes land of the other contenders.', '含其他争雄者之地。', 'disputed'), G(1585.6, 1770, 5, 'Zand Dynasty', '1763–1775'), G(899.5, 1789, 4, 'Zand Dynasty', '1788–1790')],
    QAJ: [E(120, 1755, 0.55, 'Astarabad, Mazandaran and Gilan, with Azerbaijan and Isfahan briefly (no Cliopatria polygon before 1788).', '阿斯塔拉巴德、马赞德兰与吉兰，短暂兼有阿塞拜疆与伊斯法罕（1788年前Cliopatria无多边形）。'),
          G(964.6, 1792, 5, 'Qajar Dynasty', '1791–1793'), G(1673.9, 1815, 6, 'Qajar Dynasty', '1811–1821'), G(1621.7, 1840, 7, 'Qajar Dynasty', '1828–1855'),
          G(1624.5, 1875, 7.5, 'Qajar Dynasty', '1873–1879'), G(1624.4, 1900, 9.5, 'Qajar Dynasty', '1898–1914'), G(1624.4, 1907, 10, 'Qajar Dynasty', '1898–1914'),
          G(1624.4, 1909, 10.2, 'Qajar Dynasty', '1898–1914'), G(1624.3, 1922, 11, 'Qajar Dynasty', '1922–1923')],
    ERI: [E(19.5, 1780, 0.09, 'the Erivan Khanate, about 19,500 km² (enwiki) ' + NOP[0] + '.', '埃里温汗国，约一万九千五百平方公里（英文维基）' + NOP[1] + '。'),
          E(19.5, 1800, 0.11, 'the Erivan Khanate ' + NOP[0] + '.', '埃里温汗国' + NOP[1] + '。')],
    KAR: [E(18, 1780, 0.11, 'Karabakh between the Kura and the Aras with the melikdoms ' + NOP[0] + '.', '库拉河与阿拉斯河之间之卡拉巴赫兼诸梅利克领地' + NOP[1] + '。')],
    GAN: [E(7, 1780, 0.04, 'Ganja and its districts ' + NOP[0] + '.', '占贾及其诸区' + NOP[1] + '。')],
    SHA: [E(8, 1780, 0.085, 'Shaki on the Alazani and the southern slopes of the Caucasus ' + NOP[0] + '.', '阿拉赞河与高加索南坡之舍基' + NOP[1] + '。')],
    SHI: [E(11.5, 1760, 0.11, 'Shirvan round Shamakhi ' + NOP[0] + '.', '沙马基一带之希尔万' + NOP[1] + '。'), E(11.5, 1795, 0.095, 'Shirvan round Shamakhi ' + NOP[0] + '.', '沙马基一带之希尔万' + NOP[1] + '。')],
    QUB: [E(9, 1775, 0.07, 'Quba with Derbent and Salyan ' + NOP[0] + '.', '库巴兼杰尔宾特与萨利扬' + NOP[1] + '。')],
    BAK: [E(2.2, 1780, 0.012, 'Baku and the Absheron peninsula ' + NOP[0] + '.', '巴库与阿普歇伦半岛' + NOP[1] + '。')],
    TAL: [E(5.4, 1780, 0.045, 'Talysh between the Caspian and the Talysh mountains ' + NOP[0] + '.', '里海与塔雷什山之间之塔雷什' + NOP[1] + '。')],
    NAK: [E(7.5, 1780, 0.035, 'Nakhchivan, Ordubad and the upper Arpa ' + NOP[0] + '.', '纳希切万、奥尔杜巴德与阿尔帕河上游' + NOP[1] + '。')],
    AZA: [E(120, 1755, 0.9, 'Azerbaijan between Ardabil and Urmia with parts of Kurdistan (no Cliopatria polygon).', '阿尔达比勒至乌尔米耶之阿塞拜疆兼库尔德斯坦一部（Cliopatria无多边形）。')],
    URM: [E(90, 1761, 0.75, 'Azerbaijan held from Urmia and Tabriz (no Cliopatria polygon).', '自乌尔米耶与大不里士所控之阿塞拜疆（Cliopatria无多边形）。')]}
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
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 6. events (§4a): links to existing events, then new events
# the Safavid links to Gulnabad, the siege of Isfahan and Damghan (E02666–E02668) already exist (G05).
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
ev('Battle of Chaldiran', '查尔迪兰战役', 'evt.battle', 1514, 1514, [(SAF, 'party', ''), (OTT, 'party', '')],
   'Selim I\'s Ottoman army, with artillery and Janissaries, defeated Ismail I (23 August 1514) and briefly took Tabriz.', '塞利姆一世之奥斯曼军以火炮与耶尼切里败伊斯玛仪一世（1514年8月23日），一度取大不里士。', wikidata='Q745110')
ev('Treaty of Zuhab', '佐哈布条约', 'evt.treaty', 1639, 1639, [(SAF, 'party', ''), (OTT, 'party', '')],
   'Safavid Iran and the Ottomans ended the war of 1623–1639: Baghdad and Mesopotamia went to the Ottomans, Erivan and the eastern Caucasus stayed Persian (17 May 1639).', '萨非伊朗与奥斯曼结束1623—1639年之战：巴格达与美索不达米亚归奥斯曼，埃里温与东高加索归波斯（1639年5月17日）。', wikidata='Q2060524')
ev('Nader proclaimed shah on the Mughan plain', '纳迪尔于穆甘草原称沙', 'evt.succession', 1736, 1736, [(SAF, 'affected', 'end'), (AFS, 'party', 'start')],
   'An assembly of notables summoned by Nader to the Mughan plain proclaimed him shah in place of the infant Abbas III (8 March 1736).', '纳迪尔召集显贵于穆甘草原，推其为沙以代幼主阿拔斯三世（1736年3月8日）。', src='enwiki;' + IAF)
ev('Assassination of Nader Shah', '纳迪尔沙遇刺', 'evt.assassination', 1747, 1747,
   [(AFS, 'affected', 'phase'), (QAJ, 'affected', 'start'), (KAR, 'affected', 'start'), (GAN, 'affected', 'start'), (SHA, 'affected', 'start'), (QUB, 'affected', 'start'),
    (BAK, 'affected', 'start'), (TAL, 'affected', 'start'), (NAK, 'affected', 'start')],
   'Afshar and Qajar officers murdered Nader Shah in his camp at Quchan (20 June 1747); his empire broke up into the Afsharid, Durrani and Zand realms and the khanates.', '阿夫沙尔与卡扎尔军官刺杀纳迪尔沙于古昌营中（1747年6月20日）；其帝国裂为阿夫沙尔、杜兰尼与赞德诸国及诸汗国。', place_id='place.mashhad')
ev('Ismail III enthroned at Isfahan', '伊斯玛仪三世于伊斯法罕即位', 'evt.restoration', 1750, 1750, [(ZND, 'party', 'start'), (AFS, 'affected', '')],
   'Ali Mardan Khan Bakhtiari and Karim Khan Zand took Isfahan and enthroned the Safavid prince Abu Turab as the figurehead Shah Ismail III (29 June 1750).', '阿里·马尔丹汗·巴赫蒂亚里与卡里姆汗·赞德取伊斯法罕，立萨非王子阿布·图拉卜为傀儡沙伊斯玛仪三世（1750年6月29日）。', src='enwiki;' + IZ, place_id='place.isfahan')
ev('Qajar conquest of Azerbaijan (1757)', '卡扎尔征阿塞拜疆（1757年）', 'evt.invasion', 1757, 1757, [(QAJ, 'party', ''), (AZA, 'affected', 'end')],
   'Mohammad Hasan Khan Qajar took Tabriz and Urmia (June 1757); Azad Khan fled to Baghdad.', '穆罕默德·哈桑汗·卡扎尔取大不里士与乌尔米耶（1757年6月）；阿扎德汗奔巴格达。', place_id='place.urmia')
ev('Battle of Astarabad (1759)', '阿斯塔拉巴德之战（1759年）', 'evt.battle', 1759, 1759, [(QAJ, 'affected', 'end'), (ZND, 'party', ''), (URM, 'affected', 'start')],
   'Deserted by his followers, Mohammad Hasan Khan Qajar was defeated by a Zand army and killed near Astarabad (1759).', '为部众所弃，穆罕默德·哈桑汗·卡扎尔于阿斯塔拉巴德附近败于赞德军并被杀（1759年）。', place_id='place.gorgan')
ev('Siege of Urmia (1762–1763)', '乌尔米耶之围（1762—1763年）', 'evt.siege', 1762, 1763, [(ZND, 'party', 'phase'), (URM, 'affected', 'end')],
   'After beating Fath-Ali Khan Afshar at Qara Chaman (1762), Karim Khan besieged Urmia, which surrendered in February 1763.', '卡里姆汗于卡拉恰曼败法特赫-阿里汗·阿夫沙尔（1762年）后围乌尔米耶，1763年2月城降。', place_id='place.urmia')
ev('Shirvan partitioned by Quba and Shaki (1768)', '库巴与舍基瓜分希尔万（1768年）', 'evt.partition', 1768, 1768, [(SHI, 'affected', 'end'), (QUB, 'party', ''), (SHA, 'party', '')],
   'Fath-Ali Khan of Quba and Hosein Khan of Shaki took Old Shamakhi, imprisoned Mohammad Said Khan, blinded Aghasi Khan and divided Shirvan.', '库巴之法特赫-阿里汗与舍基之侯赛因汗取旧沙马基，囚穆罕默德·赛义德汗，刺瞎阿加西汗，瓜分希尔万。', place_id='place.shamakhi', certainty='disputed')
ev('Siege of Kerman (1794)', '克尔曼之围（1794年）', 'evt.siege', 1794, 1794, [(ZND, 'affected', 'end'), (QAJ, 'party', '')],
   'Agha Mohammad Khan took Kerman after a long siege (October 1794), blinded thousands of its men, and captured Lotf Ali Khan at Bam.', '阿迦·穆罕默德汗久围后取克尔曼（1794年10月），刺瞎城中男子数千，于巴姆擒卢特夫·阿里汗。')
ev('Agha Mohammad Khan\'s Caucasian campaign (1795)', '阿迦·穆罕默德汗之高加索之征（1795年）', 'evt.invasion', 1795, 1795,
   [(QAJ, 'party', ''), (ERI, 'affected', 'end'), (KAR, 'affected', ''), (GAN, 'affected', ''), (NAK, 'affected', ''), (SHA, 'affected', ''), (SHI, 'affected', ''), (TAL, 'affected', '')],
   'Agha Mohammad Khan received the submission of the khans north of the Aras, besieged Shusha, removed Mohammad Khan of Erivan and sacked Tiflis after Krtsanisi (September 1795).', '阿迦·穆罕默德汗受阿拉斯河以北诸汗之降，围舒沙，免埃里温之穆罕默德汗，克尔齐西尼之后劫第比利斯（1795年9月）。')
ev('Agha Mohammad Khan takes Mashhad (1796)', '阿迦·穆罕默德汗取马什哈德（1796年）', 'evt.invasion', 1796, 1796, [(AFS, 'affected', 'end'), (QAJ, 'party', '')],
   'Agha Mohammad Khan entered Mashhad, deposed the blind Shahrokh and had him tortured to reveal Nader\'s jewels; Shahrokh died of his injuries at Damghan.', '阿迦·穆罕默德汗入马什哈德，废盲沙沙哈鲁，拷问其纳迪尔珠宝所在；沙哈鲁伤重死于达姆甘。', place_id='place.mashhad')
ev('Talysh under Russian protection (1802)', '塔雷什受俄国保护（1802年）', 'evt.treaty', 1802, 1802, [(TAL, 'affected', 'end'), (RUS, 'party', '')],
   'Mir-Mostafa Khan of Talysh, threatened by Iran, placed his khanate under Russian protection.', '塔雷什之米尔-穆斯塔法汗为伊朗所逼，置其汗国于俄国保护之下。', certainty='disputed')
ev('Siege of Ganja (1804)', '占贾之围（1804年）', 'evt.siege', 1803, 1804, [(GAN, 'affected', 'end'), (RUS, 'party', '')],
   'Tsitsianov besieged Ganja from December 1803 and stormed the citadel (3/15 January 1804); Javad Khan was killed and the khanate annexed.', '齐齐阿诺夫自1803年12月围占贾，攻克内城（1804年1月3/15日）；贾瓦德汗被杀，汗国被并。', src='enwiki;' + IGA, place_id='place.ganja', wikidata='Q3687987')
ev('Treaty of Kurekchay', '库雷克柴条约', 'evt.treaty', 1805, 1805, [(KAR, 'affected', 'end'), (RUS, 'party', '')],
   'Ibrahim Khalil Khan of Karabakh accepted Russian suzerainty (14/26 May 1805), giving up his external relations for a yearly tribute and a Russian garrison at Shusha.', '卡拉巴赫之易卜拉欣·哈利勒汗接受俄国宗主权（1805年5月14/26日），以岁贡与舒沙之俄国驻军交出对外关系。', src='enwiki;' + BSH, wikidata='Q7837110')
ev('Shaki under Russian protection (1805)', '舍基受俄国保护（1805年）', 'evt.treaty', 1805, 1805, [(SHA, 'affected', 'end'), (RUS, 'party', '')],
   'Salim Khan of Shaki accepted Russian suzerainty on terms like those of Kurekchay (May 1805).', '舍基之塞利姆汗以类于库雷克柴之条件接受俄国宗主权（1805年5月）。', certainty='disputed')
ev('Shirvan submits to Russia (1806)', '希尔万降俄（1806年）', 'evt.treaty', 1806, 1806, [(SHI, 'affected', 'end'), (RUS, 'party', '')],
   'Mostafa Khan of Shirvan swore allegiance to the Russian emperor and renounced Persian vassalage (27 December 1805 / 6 January 1806).', '希尔万之穆斯塔法汗向俄国皇帝宣誓效忠，弃波斯藩属（1805年12月27日／1806年1月6日）。', src='enwiki;' + BSH)
ev('Russian conquest of Baku, Derbent and Quba (1806)', '俄国征服巴库、杰尔宾特与库巴（1806年）', 'evt.invasion', 1806, 1806, [(BAK, 'affected', 'end'), (QUB, 'affected', 'end'), (RUS, 'party', '')],
   'After Tsitsianov\'s murder at Baku (8 February 1806), Russian forces took Derbent and Baku (October 1806) and Quba; Husayn Quli Khan and Shaykh Ali Khan fled.', '齐齐阿诺夫于巴库遇刺（1806年2月8日）后，俄军取杰尔宾特与巴库（1806年10月）及库巴；侯赛因·库利汗与谢赫·阿里汗出奔。', place_id='place.baku')
ev('Abbas Mirza annexes Nakhchivan (1809)', '阿拔斯·米尔扎并纳希切万（1809年）', 'evt.annexation', 1809, 1809, [(NAK, 'affected', 'end'), (QAJ, 'party', '')],
   'Crown prince Abbas Mirza annexed the Nakhchivan Khanate, sent Kalb-Ali Khan to Erivan and governed through his sons as deputies.', '太子阿拔斯·米尔扎并纳希切万汗国，遣卡尔布-阿里汗赴埃里温，以其诸子为代理人治之。', certainty='disputed')
ev('Treaty of Gulistan', '古利斯坦条约', 'evt.treaty', 1813, 1813, [(QAJ, 'party', ''), (RUS, 'party', '')],
   'Iran ceded Dagestan, eastern Georgia and the khanates of Ganja, Karabakh, Shaki, Shirvan, Quba, Baku, Derbent and northern Talysh to Russia (24 October 1813).', '伊朗割达吉斯坦、东格鲁吉亚及占贾、卡拉巴赫、舍基、希尔万、库巴、巴库、杰尔宾特诸汗国与北塔雷什予俄国（1813年10月24日）。', wikidata='Q926447')
ev('Treaty of Turkmenchay', '土库曼恰伊条约', 'evt.treaty', 1828, 1828, [(QAJ, 'party', ''), (RUS, 'party', '')],
   'After the war of 1826–1828 Iran ceded the Erivan and Nakhchivan khanates and paid an indemnity; the Aras became the border (22 February 1828).', '1826—1828年战后伊朗割埃里温与纳希切万汗国并赔款；以阿拉斯河为界（1828年2月22日）。', wikidata='Q875512')
ev('Persian Constitutional Revolution', '波斯立宪革命', 'evt.revolution', 1905, 1911, [(QAJ, 'affected', 'phase')],
   'Protests and the bast at the British legation forced Mozaffar ad-Din Shah to grant a constitution (5 August 1906) and the first Majlis; the struggle with Mohammad Ali Shah lasted until 1909 and the Russian ultimatum closed the second Majlis (1911).', '抗议与英国公使馆之避难迫穆扎法尔丁沙颁宪（1906年8月5日），开第一届议会；与穆罕默德·阿里沙之争延至1909年，俄国最后通牒关闭第二届议会（1911年）。', wikidata='Q1368440')
ev('Bombardment of the Majlis (1908)', '炮轰议会（1908年）', 'evt.coup', 1908, 1908, [(QAJ, 'affected', 'phase')],
   'Mohammad Ali Shah had the Persian Cossack Brigade under Liakhov shell the Majlis (23 June 1908) and abolished the constitution.', '穆罕默德·阿里沙令利亚霍夫所率波斯哥萨克旅炮轰议会（1908年6月23日），废宪法。', place_id='place.tehran')
ev('Constitutionalist capture of Tehran (1909)', '立宪派攻取德黑兰（1909年）', 'evt.revolution', 1909, 1909, [(QAJ, 'affected', 'phase')],
   'Bakhtiari and Gilani constitutionalist forces took Tehran (13 July 1909), deposed Mohammad Ali Shah and restored the constitution under the boy Ahmad Shah.', '巴赫蒂亚里与吉兰立宪派军取德黑兰（1909年7月13日），废穆罕默德·阿里沙，于幼主艾哈迈德沙下恢复宪法。', place_id='place.tehran')
ev('Persian coup of 1921', '1921年波斯政变', 'evt.coup', 1921, 1921, [(QAJ, 'affected', '')],
   'Reza Khan\'s Cossack Brigade and Zia ol-Din Tabatabaee seized Tehran (21 February 1921); Reza Khan became minister of war and in 1923 prime minister.', '礼萨汗之哥萨克旅与齐亚丁·塔巴塔巴伊夺取德黑兰（1921年2月21日）；礼萨汗任陆军大臣，1923年任首相。', place_id='place.tehran')
ev('Deposition of the Qajar dynasty', '卡扎尔王朝被废', 'evt.succession', 1925, 1925, [(QAJ, 'affected', 'end'), (PAH, 'party', 'start')],
   'The Majlis deposed Ahmad Shah and the Qajar dynasty (31 October 1925); the constituent assembly made Reza Khan shah (12 December 1925).', '议会废艾哈迈德沙与卡扎尔王朝（1925年10月31日）；制宪会议立礼萨汗为沙（1925年12月12日）。', place_id='place.tehran')

# ------------------------------------------------------------------ 7. records
d.add_exclusion(name_en='Ardalan', name_zh='阿尔达兰', start=1508, end=1867, start_precision='exact', end_precision='exact', region_id=WA, outcome='defer', related_polity_id=SAF,
                reason_en='Tested (S184 C196, R5; S209 D8 a): the Sharafnama lists the Ardalan house first among the houses with khutba and coin in their own name (SNU article '
                          'after Bitlisi), but the Safavid province of Kurdistan was held by the Ardalan valis only most of the time: the shahs appointed outsiders in 1540, '
                          '1568, 1576, 1682–1688 and 1702–1711 (enwiki "Safavid Kurdistan" after Floor 2008), a foreign choice of an outsider failing V1; before 1508 the house '
                          'has no dated ruler (Baba Ardalan, 14th century). After 1747 the walis (Khosrow Khan 1754–1789, Aman-Allah Khan 1799–1824) ruled under Karim Khan, who '
                          'did not always confirm the heirs, and the Qajars until 1867–68 (Iranica "Banī Ardalān"): decided by the Stage 3 close with a dated wali list for '
                          '1747–1867 (Mastura Ardalan\'s Tarikh-e Ardalan; Atmaca 2021)',
                reason_zh='经检验（S184 C196，R5；S209 D8 a）：《谢雷夫书》列阿尔达兰家为以己名宣读呼图白并铸币诸家之首（首尔大学论文据比特利西），然萨非之库尔德斯坦省仅于多数时期由阿尔达兰家瓦利领有：'
                          '诸沙于1540、1568、1576、1682—1688与1702—1711年委任外人（英文维基“萨非库尔德斯坦”据弗洛尔2008年），外国择立外人不符V1；1508年前该家无在位年代可考之统治者（巴巴·阿尔达兰，十四世纪）。'
                          '1747年后诸瓦利（霍斯罗汗1754—1789年、阿曼-安拉汗1799—1824年）于卡里姆汗（不尽确认其继承人）与卡扎尔之下统治至1867—1868年（《伊朗百科全书》“巴尼·阿尔达兰”）：'
                          '以1747—1867年有纪年之瓦利表（马斯图拉·阿尔达兰《阿尔达兰史》；阿特马贾2021年）于第三阶段收尾前定之',
                source='enwiki;' + IBA + ';' + SNU)
d.add_exclusion(name_en='Qara Bayat amirdom of Nishapur', name_zh='尼沙布尔之卡拉巴亚特埃米尔国', start=1747, end=1800, start_precision='exact', end_precision='exact', region_id=WA,
                outcome='defer', related_polity_id=AFS,
                reason_en='Tested (S184 C225, handed over from G05): the Bayat khans of Nishapur kept their own succession and wars after 1747 (Ahmad Khan, Abbas Qoli Khan, Ali Qoli '
                          'Khan, Jafar Qoli Khan), withstood Ahmad Shah Durrani (1751) and submitted to him (1755), until the Qajar conquest (1800) (enwiki "Qara Bayat Amirdom"); '
                          'the reigns after Abbas Qoli Khan are undated (A.2): decided by the Stage 3 close with a dated list (Iranica "Bayat", "Nishapur")',
                reason_zh='经检验（S184 C225，自G05移交）：尼沙布尔之巴亚特诸汗1747年后自有继承与战事（艾哈迈德汗、阿拔斯·库利汗、阿里·库利汗、贾法尔·库利汗），抵御艾哈迈德沙·杜兰尼（1751年），1755年降之，'
                          '至卡扎尔征服（1800年）（英文维基“卡拉巴亚特埃米尔国”）；阿拔斯·库利汗以后之在位年代不详（A.2）：以有纪年之列表（《伊朗百科全书》“巴亚特”“尼沙布尔”）于第三阶段收尾前定之',
                source=W)
d.add_exclusion(name_en='Khanates of Iranian Azerbaijan (Tabriz, Khoy, Maku, Maragheh, Marand, Sarab, Ardabil, Qaradagh, Khalkhal)', name_zh='伊朗阿塞拜疆诸汗国（大不里士、霍伊、马库、马拉盖、马兰德、萨拉卜、阿尔达比勒、卡拉达格、哈勒哈勒）',
                start=1747, end=1830, start_precision='exact', end_precision='circa', region_id=WA, outcome='i5_v1', related_polity_id=QAJ,
                reason_en='Tested (S184 C224): south of the Aras the khans were tribal chiefs or governors confirmed and replaced by the contenders of 1747–1763, Karim Khan and the '
                          'Qajars, who subdued Sarab, Ardabil and Qaradagh in 1791 and gave Khoy and Tabriz to the Donboli Hosayn Qoli Khan as governor (enwiki "Agha Mohammad Khan '
                          'Qajar"); Fath-Ali Khan Afshar\'s Urmia (1759–1763) is added apart (D5)',
                reason_zh='经检验（S184 C224）：阿拉斯河以南诸汗为部落首领或总督，由1747—1763年诸争雄者、卡里姆汗与卡扎尔确认与撤换，卡扎尔1791年降服萨拉卜、阿尔达比勒与卡拉达格，以霍伊与大不里士授东博利家侯赛因·库利汗为总督'
                          '（英文维基“阿迦·穆罕默德汗·卡扎尔”）；法特赫-阿里汗·阿夫沙尔之乌尔米耶（1759—1763年）另行增录（D5）',
                source=W)
d.add_exclusion(name_en='Javad Khanate and Salyan Sultanate', name_zh='贾瓦德汗国与萨利扬苏丹国', start=1747, end=1805, start_precision='circa', end_precision='exact', region_id=WA,
                outcome='defer', related_polity_id=QUB,
                reason_en='Tested (S184 C223): the Javad khanate on the lower Kura and the Salyan sultanate on the coast depended on Quba from the 1750s–1760s and later on Shirvan '
                          '(enwiki "Javad Khanate"; Quba took Salyan in 1755); no dated list of their khans or sultans was read (A.2): decided by the Stage 3 close',
                reason_zh='经检验（S184 C223）：库拉河下游之贾瓦德汗国与沿海之萨利扬苏丹国自1750—1760年代起依附库巴，后依附希尔万（英文维基“贾瓦德汗国”；库巴1755年取萨利扬）；未读到其汗或苏丹之纪年表（A.2）：于第三阶段收尾前定之',
                source=W)
d.add_exclusion(name_en='Kazakh, Shamshadil and Borchaly sultanates', name_zh='卡扎赫、沙姆沙季尔与博尔恰雷诸苏丹国', start=1747, end=1801, start_precision='circa', end_precision='exact', region_id=WA,
                outcome='defer', related_polity_id=KK,
                reason_en='Tested (S184 C223): the Turkic sultanates of Kazakh, Shamshadil and Borchaly lay within the Georgian kings\' sphere after 1747 and passed to Russia with '
                          'Kartli-Kakheti (1801); whether their sultans kept their own succession (V1) could not be decided without a dated list (A.2): decided by the Stage 3 close',
                reason_zh='经检验（S184 C223）：卡扎赫、沙姆沙季尔与博尔恰雷诸突厥苏丹国1747年后在格鲁吉亚诸王势力范围内，1801年随卡尔特利-卡赫季归俄；无纪年表无法判断其苏丹是否自有继承（V1）（A.2）：于第三阶段收尾前定之',
                source=W)

# ------------------------------------------------------------------ 8. administrations (W10): none — the Ottoman, Russian and Hotak occupations of 1722–1736 were conquests by
#     polities in the data, and Iran's Caucasian provinces after 1805 were provinces of the shahs.

# ------------------------------------------------------------------ 9. relations and unions
REL = [(AFS, DUR, 'vassal_of', 1751, 1772, 'Shahrokh\'s Khorasan under Ahmad Shah Durrani after the sieges of Mashhad (Iranica, enwiki "Durrani Empire").', '马什哈德之围后沙哈鲁之呼罗珊臣属艾哈迈德沙·杜兰尼（《伊朗百科全书》、英文维基“杜兰尼帝国”）。', 'probable'),
       (AZA, AFS, 'split_from', 1752, '', 'One of Nader Shah\'s commanders establishing himself in Azerbaijan.', '纳迪尔沙之将领立足阿塞拜疆。', 'probable'),
       (URM, QAJ, 'split_from', 1759, '', 'Fath-Ali Khan Afshar, an ally of the Qajars from 1757, made himself independent on Mohammad Hasan Khan\'s death.', '1757年起为卡扎尔盟友之法特赫-阿里汗·阿夫沙尔于穆罕默德·哈桑汗卒后自立。', 'probable'),
       (ERI, KAK, 'vassal_of', 1755, 1762, 'Tribute to Heraclius II of Kakheti (enwiki).', '向卡赫季之埃雷克勒二世纳贡（英文维基）。', 'probable'),
       (ERI, KK, 'vassal_of', 1762, 1783, 'Tribute to Heraclius II of Kartli-Kakheti, often withheld.', '向卡尔特利-卡赫季之埃雷克勒二世纳贡，常拖欠。', 'probable'),
       (GAN, KK, 'vassal_of', 1762, 1783, 'Tribute to the Georgian king by turns with Karabakh.', '与卡拉巴赫轮流向格鲁吉亚王纳贡。', 'disputed'),
       (BAK, QUB, 'vassal_of', 1772, 1789, 'The khans of Baku under Fath-Ali Khan of Quba.', '巴库诸汗臣属库巴之法特赫-阿里汗。', 'probable'),
       (TAL, QUB, 'vassal_of', 1768, 1789, 'Quba\'s overlordship (enwiki "Javad Khanate", "Talysh Khanate").', '库巴之宗主（英文维基“贾瓦德汗国”“塔雷什汗国”）。', 'disputed')]
for k in KHANATES:
    s_ = spans_of(k)[0][0]
    REL.append((k, ZND, 'vassal_of', max(1763, s_), min(1779, spans_of(k)[-1][1]), 'Karim Khan\'s suzerainty: hostages and coins in his name (enwiki).', '卡里姆汗之宗主：质子与以其名铸币（英文维基）。', 'probable'))
for k, a in [(ERI, 1797), (KAR, 1797), (GAN, 1795), (SHA, 1797), (SHI, 1797), (BAK, 1797), (NAK, 1797), (TAL, 1795)]:
    e_ = spans_of(k)[-1][1]
    if a < e_:
        REL.append((k, QAJ, 'vassal_of', a, e_, 'Under Fath-Ali Shah\'s suzerainty (Agha Mohammad Khan\'s submission of 1795).', '于法特赫-阿里沙宗主之下（1795年阿迦·穆罕默德汗之降服）。', 'probable'))
for k in [ERI, KAR, GAN, SHA, SHI, QUB, BAK, TAL, NAK]:
    if spans_of(k)[0][0] == 1747:
        REL.append((k, AFS, 'split_from', 1747, '', 'Independent on Nader Shah\'s death.', '纳迪尔沙卒后自立。', 'probable'))
REL.append((SHI, AFS, 'split_from', 1748, '', 'Independent after Nader Shah\'s death.', '纳迪尔沙卒后自立。', 'probable'))
REL.append((ERI, AFS, 'split_from', 1755, '', 'The Afsharid province of Erivan; the hereditary khans from 1755.', '阿夫沙尔之埃里温省；1755年起世袭之汗。', 'probable'))
REL.append((ZND, AFS, 'split_from', 1750, '', 'The western contenders after Nader Shah\'s death.', '纳迪尔沙卒后之西部争雄者。', 'probable'))
d.delete_relation(ZND, QAJ, 'succeeded_by', '1794', reason='D4 a: the Qajar polity starts c. 1747, before the Zands; the Qajar conquest is recorded as merged_into', source=W)
REL += [(ZND, QAJ, 'merged_into', 1794, '', 'Agha Mohammad Khan took Kerman and captured Lotf Ali Khan.', '阿迦·穆罕默德汗取克尔曼，擒卢特夫·阿里汗。', 'certain'),
        (AFS, QAJ, 'merged_into', 1796, '', 'Agha Mohammad Khan took Mashhad.', '阿迦·穆罕默德汗取马什哈德。', 'certain'),
        (AZA, QAJ, 'merged_into', 1757, '', 'Mohammad Hasan Khan took Tabriz and Urmia.', '穆罕默德·哈桑汗取大不里士与乌尔米耶。', 'probable'),
        (URM, ZND, 'merged_into', 1763, '', 'Karim Khan took Urmia.', '卡里姆汗取乌尔米耶。', 'certain'),
        (ERI, QAJ, 'merged_into', 1805, '', 'Governed by the shah\'s appointees from 1805.', '1805年起由沙所委之人治理。', 'probable'),
        (NAK, QAJ, 'merged_into', 1809, '', 'Annexed by Abbas Mirza.', '为阿拔斯·米尔扎所并。', 'disputed')]
for k in [KAR, GAN, SHA, SHI, QUB, BAK, TAL]:
    REL.append((k, RUS, 'merged_into', spans_of(k)[-1][1], '', 'Russian conquest or protectorate (I2).', '俄国征服或保护（I2）。', 'probable'))
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)
for nm, nz, mem, nen, nzh in [
        ('Karabakh and Ganja under Ibrahim Khalil Khan', '易卜拉欣·哈利勒汗治下之卡拉巴赫与占贾', [(KAR, 1781, 1784), (GAN, 1781, 1784)],
         'Ibrahim Khalil Khan of Karabakh held Ganja jointly with Heraclius II until Hajji Beg\'s rising; each khanate kept its own khans.', '卡拉巴赫之易卜拉欣·哈利勒汗与埃雷克勒二世共据占贾，至哈吉·贝格起事；二汗国各有其汗。'),
        ('Quba and Baku under Fath-Ali Khan', '法特赫-阿里汗治下之库巴与巴库', [(QUB, 1768, 1770), (BAK, 1768, 1770)],
         'Fath-Ali Khan of Quba took Baku and held it until he ceded it to his brother Abd Allah Beg.', '库巴之法特赫-阿里汗取巴库，据之至让与其弟阿卜杜拉·贝格。'),
        ('Quba and Shirvan under Fath-Ali Khan', '法特赫-阿里汗治下之库巴与希尔万', [(QUB, 1785, 1789), (SHI, 1785, 1789)],
         'Fath-Ali Khan of Quba held Shirvan again until his death (enwiki list of the khans of Shirvan).', '库巴之法特赫-阿里汗再据希尔万至卒（英文维基希尔万诸汗列表）。')]:
    d.add_union(nm, nz, mem, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. flags (§7c strict): Persia's flag defined by law (Supplementary Fundamental Law, 7 October 1907, art. 5);
#     the Safavid lion-and-sun flag (enwiki infobox, 1576–1732) left as a candidate for the G06 close
SFL = 'boroumand_supplementary_law_1907'
d.add_source(SFL, 'The Supplementary Fundamental Laws of Persia, 7 October 1907 (English translation, Abdorrahman Boroumand Center; read through a search extract)',
             'https://www.iranrights.org/library/document/205', DATE, 'Art. 5: the official colours of the Persian flag are green, white and red, with the emblem of the Lion and the Sun.')
d.add_flag(QAJ, start=1907, end=1925, commons_file='State flag of Persia (1907–1933).svg', evidence='official', source='enwiki;' + SFL,
           name_en='Flag of Persia', name_zh='波斯国旗', certainty='probable', start_precision='exact', end_precision='exact',
           note_en='Green, white and red tricolour with the lion and sun, fixed by article 5 of the Supplementary Fundamental Law (7 October 1907); the state version with the crowned lion and sun (enwiki infobox).',
           note_zh='绿白红三色旗饰狮与太阳，由《补充基本法》第五条确立（1907年10月7日）；国家旗为加冕之狮与太阳（英文维基信息框）。')

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, checked 2026-11-18)
CW = [(SAF, 'Safavid Dynasty', 'same', 'Q161205', 'Snapshots 1502–1737 (1.37–2.85 million km²; 1727–1737 artefacts of 0.1–0.3 thousand km²); Cliopatria\'s item is the dynasty (enwiki Q18234383) (date_check: the data has 1501–1736)',
       '快照1502—1737年（一百三十七万至二百八十五万平方公里；1727—1737年为0.1—0.3千平方公里之误差）；Cliopatria条目为王朝（英文维基Q18234383）（date_check：本数据为1501—1736年）'),
      (AFS, 'Afsharid Iran', 'same', 'Q63149558', 'Snapshots 1734–1756 (0.93–3.46 million km²) (date_check: the data has 1736–1796; the 1734–1737 snapshots belong to the Safavid regency)',
       '快照1734—1756年（九十三万至三百四十六万平方公里）（date_check：本数据为1736—1796年；1734—1737年快照属萨非摄政时期）'),
      (ZND, 'Zand Dynasty', 'same', 'Q97629053', 'Snapshots 1748–1793 (0.57–1.59 million km²) (date_check: the data has 1750–1794)', '快照1748—1793年（五十七万至一百五十九万平方公里）（date_check：本数据为1750—1794年）'),
      (QAJ, 'Qajar Dynasty', 'same', 'Q189326', 'Snapshots 1788–1923 (0.58–1.78 million km²); Cliopatria\'s item is the dynasty (enwiki Q63158027) (date_check: the data has c. 1747–1759 and 1779–1925)',
       '快照1788—1923年（五十八万至一百七十八万平方公里）；Cliopatria条目为王朝（英文维基Q63158027）（date_check：本数据为约1747—1759与1779—1925年）')]
for k in KHANATES:
    CW.append((k, 'Khanates of the Caucasus', 'part', 'Q406684', 'One of the khanates inside Cliopatria\'s composite "Khanates of the Caucasus" (snapshots 1748–1796, 88 thousand km²; 194 in 1788–1790)', 'Cliopatria合成实体“Khanates of the Caucasus”内之汗国之一（快照1748—1796年，八万八千平方公里；1788—1790年为十九万四千）'))
for pid, nm, rel_, q, en, zh in CW:
    d.set_crosswalk(pid, nm, relation=rel_, wikidata=q, source=CLIO, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region the Mughal Empire (P00782), the Durrani Empire (P00883) and the Georgian kingdoms (S207, S208).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in regional wars and raids.', '于地区战事与袭掠中自保。')
CU = g('C', 'Ordinary output: mosques, chronicles and poetry.', '一般成就：清真寺、编年史与诗歌。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
AGR = g('C', 'Farming, herding, silk and caravan trade.', '农业、畜牧、丝绸与商队贸易。')
VAS = g('D', 'Survives under stronger neighbours.', '依附强邻存续。')
KHG = g('C', 'Hereditary khan with his begs.', '汗与诸伯克之世袭统治。')
WEAK = g('D', 'Civil war, coups and short reigns.', '内战、政变与短暂在位。')
WAR = g('D', 'Devastated by war and exactions.', '为战事与苛敛所破坏。')
RT = {}
RT[SAF] = [CC(g('B', 'Revived Tabriz trade; taxed a large realm.', '复兴大不里士贸易；征一大国之税。'), g('A', 'Conquered Iran and Iraq in ten years; lost Chaldiran.', '十年间征服伊朗与伊拉克；败于查尔迪兰。'),
              g('B', 'The Tabriz school of painting.', '大不里士画派。'), g('C', 'Lacked the Ottoman guns at Chaldiran.', '查尔迪兰时缺奥斯曼之火炮。'), g('B', 'A new Shiite state under the Qizilbash.', '红头辅佐下之新什叶国家。'),
              g('C', 'Forced conversion; Qizilbash dominance.', '强迫改宗；红头专横。')),
           CC(g('B', 'Silk exports; a stable fisc.', '丝绸出口；财政稳定。'), g('B', 'Held off four Ottoman invasions.', '抵御奥斯曼四次入侵。'), g('A', 'The Shahnameh of Tahmasp; the royal ateliers.', '《塔赫马斯普列王纪》；王家画坊。'), TC,
              g('B', 'Tamed the Qizilbash; Amasya (1555).', '驯服红头；阿马西亚（1555年）。'), SC),
           CC(g('C', 'Trade cut by war and invasion.', '贸易为战事与入侵所断。'), g('D', 'Lost the Caucasus and Tabriz to the Ottomans.', '失高加索与大不里士于奥斯曼。'), g('B', 'The Qazvin court still productive.', '加兹温宫廷仍有所成。'), TC, WEAK,
              g('D', 'Qizilbash civil war.', '红头内战。')),
           CC(g('A', 'Royal silk monopoly; Isfahan a world market.', '王室丝绸专卖；伊斯法罕为世界市场。'), g('A', 'Ghulam army; retook Tabriz, Hormuz and Baghdad.', '古拉姆军；收复大不里士、霍尔木兹与巴格达。'),
              g('A', 'Isfahan\'s Naqsh-e Jahan square and mosques.', '伊斯法罕之世界图景广场与清真寺。'), g('B', 'Musketeers and artillery corps adopted.', '采用火枪兵与炮兵。'),
              g('A', 'Centralised crown provinces and ghulam governors.', '集中之王室省份与古拉姆总督。'), g('B', 'Order restored; Armenians settled at New Julfa.', '恢复秩序；亚美尼亚人安置于新朱尔法。')),
           CC(g('A', 'Silk trade with the Dutch and English companies.', '与荷英公司之丝绸贸易。'), g('B', 'Lost Baghdad; retook Kandahar (1648).', '失巴格达；收复坎大哈（1648年）。'), g('A', 'The School of Isfahan in philosophy.', '伊斯法罕哲学学派。'),
              TC, g('B', 'Stable court government.', '宫廷政府稳定。'), g('B', 'Long peace after Zuhab.', '佐哈布后之长期和平。')),
           CC(g('B', 'Prosperous until the late decline.', '晚期衰落前尚富庶。'), g('C', 'Army neglected; lost Kandahar (1709).', '军备废弛；失坎大哈（1709年）。'), g('B', 'Majlisi\'s scholarship; Chahar Bagh.', '马吉利西之学术；四庭园。'), TC,
              g('C', 'Harem and eunuch rule.', '后宫与宦官主政。'), g('C', 'Persecution of Sunnis and Zoroastrians.', '迫害逊尼派与琐罗亚斯德教徒。')),
           CC(WAR, g('D', 'Lost the west, north and Isfahan.', '失西部、北部与伊斯法罕。'), g('C', 'Little but coinage and chronicles.', '仅有钱币与编年史。'), TC, WEAK, WAR),
           CC(g('C', 'Recovery under heavy war taxes.', '重征军税下之恢复。'), g('A', 'Nader expelled the Afghans, Ottomans and Russians.', '纳迪尔逐阿富汗人、奥斯曼人与俄国人。'), CU, TC,
              g('B', 'Nader\'s regency restored central rule.', '纳迪尔摄政恢复中央统治。'), g('C', 'Order restored at a high cost.', '以高昂代价恢复秩序。'))]
RT[AFS] = [CC(g('C', 'Plunder of Delhi offset by ruinous taxes.', '劫德里之财抵不过苛税之害。'), g('A', 'Karnal, Delhi, Bukhara, Khiva and Baghdad sieges.', '卡尔纳尔、德里、布哈拉、希瓦与巴格达之围。'),
              g('C', 'Few works beyond the Naderi histories.', '除纳迪尔诸史外著作甚少。'), g('B', 'Artillery train and a Caspian and Gulf navy.', '炮兵辎重与里海及海湾海军。'),
              g('C', 'Personal rule by terror in the last years.', '晚年以恐怖行个人统治。'), g('D', 'Exactions, blindings and revolts.', '苛敛、刺瞎与叛乱。')),
           CC(WAR, g('D', 'The army broke up among the claimants.', '军队于诸争位者间瓦解。'), CU, TC, WEAK, WAR),
           CC(g('C', 'Mashhad\'s shrine and Khorasan farming.', '马什哈德圣陵与呼罗珊农业。'), VAS, CU, TC, g('D', 'A blind shah amid tribal chiefs.', '诸部落首领间之盲沙。'), SC)]
RT[ZND] = [CC(g('C', 'Recovery from forty years of war.', '自四十年战乱中恢复。'), g('B', 'Beat Azad Khan, the Qajars and Fath-Ali Khan.', '败阿扎德汗、卡扎尔与法特赫-阿里汗。'), CU, TC,
              g('C', 'Tribal coalition rule in a figurehead\'s name.', '以傀儡之名行部落联盟统治。'), SC),
           CC(g('B', 'Shiraz bazaar; peace and the Gulf trade.', '设拉子市场；和平与海湾贸易。'), g('C', 'Took Basra (1776); held the west.', '取巴士拉（1776年）；保西部。'), g('B', 'The Vakil complex at Shiraz.', '设拉子之瓦基勒建筑群。'), TC,
              g('B', 'Moderate, orderly rule by the vakil.', '瓦基勒温和有序之统治。'), g('B', 'A remembered age of security.', '为人所怀之安定时代。')),
           CC(g('C', 'Trade disrupted by civil war.', '贸易为内战所扰。'), g('C', 'Lotf Ali Khan\'s campaigns.', '卢特夫·阿里汗之征战。'), CU, TC, WEAK, g('D', 'Kerman\'s destruction ended the dynasty.', '克尔曼之毁结束王朝。'))]
RT[QAJ] = [CC(AGR, g('B', 'Beat Azad Khan; took Tabriz and Isfahan.', '败阿扎德汗；取大不里士与伊斯法罕。'), CU, TC, g('C', 'Tribal rule from Astarabad.', '自阿斯塔拉巴德行部落统治。'), SC),
           CC(g('C', 'Recovery after the civil wars.', '内战后之恢复。'), g('A', 'Reunified Iran; Kerman and Tiflis sacked.', '重统伊朗；劫克尔曼与第比利斯。'), CU, TC, g('C', 'Personal rule from Tehran.', '自德黑兰行个人统治。'),
              g('D', 'Mass blindings at Kerman.', '克尔曼大规模刺瞎。')),
           CC(g('B', 'Trade with Russia and Britain grows.', '与俄英贸易增长。'), g('C', 'Lost the Caucasus wars to Russia.', '俄波战争失高加索。'), g('B', 'The Qajar court painting.', '卡扎尔宫廷绘画。'),
              g('C', 'Abbas Mirza\'s Nizam-e Jadid army.', '阿拔斯·米尔扎之新式军队。'), g('B', 'Princes as governors under a strong shah.', '强君之下以诸王子为总督。'), SC),
           CC(AGR, g('C', 'Failed before Herat (1838).', '败于赫拉特城下（1838年）。'), CU, TC, g('C', 'Aqasi\'s weak government.', '阿加西之软弱政府。'), SC),
           CC(g('B', 'Telegraph, trade concessions and cash crops.', '电报、贸易特许与经济作物。'), g('C', 'Lost the Anglo-Persian War (1857).', '英波战争失利（1857年）。'), g('B', 'Dar ol-Fonun; the Takyeh Dowlat.', '综合技术学院；国家剧场。'),
              g('C', 'Telegraph and print arrived; little industry.', '电报与印刷传入；工业甚少。'), g('B', 'Amir Kabir\'s reforms; a long stable reign.', '阿米尔·卡比尔之改革；长期稳定之统治。'), g('C', 'The famine of 1870–1872.', '1870—1872年饥荒。')),
           CC(g('C', 'Foreign loans and concessions.', '外债与特许权。'), g('D', 'Army of little value; Cossack Brigade.', '军队几无用处；哥萨克旅。'), CU, TC, g('D', 'Court extravagance and debt.', '宫廷奢靡与债务。'), SC),
           CC(g('C', 'Customs and finances in disorder.', '关税与财政混乱。'), g('D', 'No national army.', '无国家军队。'), g('B', 'Newspapers and the constitutional press.', '报刊与立宪出版。'), TC,
              g('C', 'The first Majlis and cabinets.', '第一届议会与内阁。'), g('B', 'Popular participation in the revolution.', '民众参与革命。')),
           CC(g('C', 'Finances in disorder.', '财政混乱。'), g('D', 'Civil war; Tabriz besieged.', '内战；大不里士被围。'), CU, TC, WEAK, g('D', 'Repression of the constitutionalists.', '镇压立宪派。')),
           CC(g('D', 'War, occupation and the famine of 1917–1919.', '战争、占领与1917—1919年饥荒。'), g('D', 'Neutral land occupied by three armies.', '中立之地为三国军队占领。'), CU, TC,
              g('D', 'Short-lived cabinets under foreign pressure.', '外国压力下之短命内阁。'), g('D', 'Famine and epidemics killed many.', '饥荒与疫病致多人死亡。'))]
KH6 = CC(AGR, LOCW, CU, TC, KHG, SC)
KHV = CC(AGR, VAS, CU, TC, KHG, SC)
RT[ERI] = [KHV, CC(AGR, g('C', 'Held off Tsitsianov\'s siege (1804).', '挫齐齐阿诺夫之围（1804年）。'), CU, TC, KHG, SC)]
RT[KAR] = [CC(AGR, g('C', 'Shusha held against Agha Mohammad Khan (1795).', '守舒沙抗阿迦·穆罕默德汗（1795年）。'), CU, TC, KHG, SC)]
RT[GAN] = [KHV]
RT[SHA] = [CC(g('C', 'Silk and the Shaki caravanserais.', '丝绸与舍基商队客栈。'), g('C', 'Beat the Georgian kings (1752).', '败格鲁吉亚诸王（1752年）。'), CU, TC, KHG, SC)]
RT[SHI] = [KHV, KHV]
RT[QUB] = [CC(g('C', 'Derbent\'s Caspian trade.', '杰尔宾特之里海贸易。'), g('C', 'Fath-Ali Khan dominates the eastern Caucasus.', '法特赫-阿里汗称雄东高加索。'), CU, TC, KHG, SC)]
RT[BAK] = [CC(g('C', 'Oil and salt of Absheron.', '阿普歇伦之石油与盐。'), VAS, CU, TC, KHG, SC)]
RT[TAL] = [KHV]
RT[NAK] = [CC(AGR, VAS, CU, TC, g('D', 'Khans installed and removed by neighbours.', '诸汗为邻邦所废立。'), SC)]
RT[AZA] = [CC(AGR, g('C', 'Raids and campaigns from Azerbaijan to Fars.', '自阿塞拜疆至法尔斯之袭掠与征战。'), g('D', 'Little written output.', '书面成就甚少。'), TC, g('D', 'A warlord\'s shifting alliances.', '军阀多变之联盟。'), WAR)]
RT[URM] = [CC(AGR, LOCW, g('D', 'Little written output.', '书面成就甚少。'), TC, g('D', 'A warlord\'s shifting alliances.', '军阀多变之联盟。'), SC)]
RSRC = {SAF: SSRC, AFS: ASRC, ZND: ZSRC, QAJ: QSRC, ERI: KSRC, KAR: KSRC2, GAN: 'enwiki;' + RU + ';' + IGA, SHA: KSRC2, SHI: KSRC2, QUB: KSRC, BAK: KSRC, TAL: KSRC, NAK: KSRC,
        AZA: 'enwiki;' + IZ, URM: 'enwiki;' + IZ}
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
