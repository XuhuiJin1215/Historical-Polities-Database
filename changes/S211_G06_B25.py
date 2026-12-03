"""S211 — S3-G06-B25: Arabia, the Gulf and Oman, 1446–1916.
Legacy polities checked, re-phased and sourced: the Sheikhdom of Diriyah (P00721), the Qasimid State (P00813), the Ya'rubids (P00824), the Emirate of
Diriyah (P00881), the Omani Empire (P00882), Kuwait (P00888), Abu Dhabi (P00889), Bahrain (P01414), the Emirate of Najd (P00967), Jabal Shammar (P00983)
and the Kathiri sultanate (P00686, cut to its first state, D4). Added: the Kathiri State of Seiyun (D4), the Sultanate of Lahej and the Qu'aiti State (R7),
the Qawasim sheikhdom of Sharjah and Ras al-Khaimah, Ras al-Khaimah 1869–1892 (D7), Umm al-Quwain, Ajman, Dubai, the Al Aidh emirate of Asir and Qatar under
the Al Thani (D6). Tested and recorded: Uyaynah, Dahham's Riyadh, the other Najdi towns, the Aden-hinterland and Hadramawt sheikhdoms, the Mahra sultanate,
the Bani Ka'b, Abu Arish and Najran, Qasimi Lingeh, Kalba, the second Kathiri state; the later Ibadi imamate (X0722) re-tested (D8).
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S211-G06-B25.md. Template: changes/S210_G06_B24.py.
West Asia Rules (standards v1.51): R7 (a) Arabian town-emirates and the Aden-hinterland sultanates: F1 applies, F3 alone. I2: the Gulf sheikhdoms end at
their Exclusive Agreements (1880 Bahrain, 1892 the Trucial sheikhdoms; 1899 Kuwait, 1916 Qatar); a foreign choice of an outsider fails V1, foreign backing
of a prince of the house is investiture; a restoration within 25 years under the same house and title is the same polity (§3.3), a numbered state of
historiography is not (criterion 4: the Saudi states).
Batch size: 30 legacy phases and 115 legacy ruler rows; 49 phases and about 200 ruler rows after the script (slightly over W1's ~45 phases: see the report).

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Sheikhdom of Diriyah (P00721): 'a' two spans c. 1446–1696 and 1709–1744 (the Bani Khalid governors Sultan and Abdullah ibn Hamad al-Qabas held
     Diriyah 1696–1709; the Al Muqrin returned within 25 years) | 'b' one span c. 1446–1744 with the Bani Khalid years as a phase.
  D2 End of the Qasimid State (P00813): 'a' 1849 (al-Mutawakkil Muhammad accepted the Ottomans in Tihama and Sana'a and was killed; the rival imams of
     1849–1872 held no coherent state), nominal end 1872 | 'b' 1872 (the Ottoman occupation of Sana'a).
  D3 End of the Ya'rubids (P00824): 'a' 1749 (Bal'arab bin Himyar, imam in the interior from 1743, killed by Ahmad bin Said); the Omani Empire from 1744
     as before (overlap 1744–1749 in the civil war) | 'b' 1743 (the death of Sultan bin Murshid), the interior imamate in the note.
  D4 Kathiri (P00686): 'a' P00686 cut to the first Kathiri state c. 1395–1731 (arwiki list), the third state of Ghalib bin Muhsin added as the Kathiri State
     of Seiyun (c. 1848), the Al Umar bin Ja'far line at Shibam (1803–1858) recorded `defer` | 'b' P00686 kept as one polity 1395–1888 (the legacy span).
  D5 End of the Kathiri State of Seiyun: 'a' 1918 (it accepted the Qu'aiti protectorate treaty of 1888 and British arbitration) | 'b' 1888.
  D6 Qatar under the Al Thani (C241): 'a' added 1868–1916 as its own polity, linked from the State of Qatar (P01238) by `restoration_of` (as Bahrain:
     British officers in the administration from 1949) | 'b' the first span of P01238 with a dependency gap 1916–1971 (as Kuwait).
  D7 Ras al-Khaimah 1869–1892 (C219): 'a' added (Humaid bin Abdullah's sheikhdom, separate from Sharjah, signed the Exclusive Agreement itself) | 'b' a
     phase of the Qawasim sheikhdom.
  D8 The later Ibadi imamate (X0722): 'a' stays `defer` (the enwiki list of seven imams 1406–1624 rests on the Omani ministry's list; who held Nizwa when,
     and the Jabrid appointments, need Wilkinson's Imamate Tradition) | 'b' added 1406–1556 (enwiki "Fifth Imamate").

Run from the repo root:  python changes/S211_G06_B25.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S211')
SHD, QAS, YAR, DIR, OMA, KUW, ABD, BHR, NAJ, SHM, KTH = ('P00721', 'P00813', 'P00824', 'P00881', 'P00882', 'P00888', 'P00889', 'P01414', 'P00967',
                                                       'P00983', 'P00686')
LEGA = [SHD, QAS, YAR, DIR, OMA, KUW, ABD, BHR, NAJ, SHM, KTH]
DATE = '2026-11-18'
W = 'enwiki'
AR = 'arwiki'
WA = 'reg.west_asia'
OTT, BKX, NAB, EGY, UK, SAU, OMN, ZAN, QAT71, BHR71, UAE, PDRY, YEM18, ZAY, POR, AFS = (
    'P00621', 'P00846', 'P00534', 'P00924', 'P00859', 'P01050', 'P01015', 'P01014', 'P01238', 'P01235', 'P01239', 'P01215', 'P01081', 'P01945', 'P00528', 'P00879')
TAG = ('S3-G06-B25 (S211): ', 'S3-G06-B25（S211）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

BOM, BAB, LOR, QDQ, QDP, NAQ, BRQ, ZCH = ('britannica_oman_albusaid', 'britannica_arabia_albusaid', 'lorimer_gazetteer_1915', 'qdl_anglo_qatar_1916',
                                          'qdl_pelly_1868', 'ukna_qatar_ww1', 'britishempire_qatar', 'chiefacoins_kathiri')
for args in [
        (BOM, 'Encyclopaedia Britannica, "Oman: Restoration of Omani rule" and "Āl Bū Saʿīd dynasty" (read through search extracts)', 'https://www.britannica.com/place/Oman/Restoration-of-Omani-rule', DATE,
         'Search extracts: Aḥmad ibn Saʿīd, governor of Ṣuḥār, drove out the Persians and was elected imam in 1749; on Saʿīd ibn Sulṭān\'s death (1856) the Āl Bū Saʿīd dominions '
         'were divided between his sons, Oman to Thuwaynī and Zanzibar to Mājid; the Yaʿrubids had recaptured Muscat from the Portuguese in 1650.'),
        (BAB, 'Encyclopaedia Britannica, "Aḥmad ibn Saʿīd" and "history of Arabia: Omani expansion" (read through a search extract)', 'https://www.britannica.com/biography/Ahmad-ibn-Said', DATE,
         'Search extract: Aḥmad ibn Saʿīd set to liberating Oman from the Persians and became imam in 1749, founding the Āl Bū Saʿīd dynasty.'),
        (LOR, 'J. G. Lorimer, Gazetteer of the Persian Gulf, Oman and Central Arabia, vol. I, Historical (Calcutta, 1915), Qatar Digital Library pages (read through search extracts)',
         'https://qdl.qa/en/archive/81055/vdc_100023575943.0x000096', DATE,
         'Search extracts: Persian invasion and occupation of Oman 1737–1738, expulsion of the Persians 1741; "Imam Ahmad-bin-Sa\'id, 1744–83", election of the imam 1744; the Exclusive '
         'Agreement signed in March 1892 by the Trucial shaikhs, six in number through the existence of a separate shaikhdom of Ras al-Khaimah, and by the shaikh of Bahrain.'),
        (QDQ, 'Qatar Digital Library, "The Anglo-Qatar Treaty of 1916" (read through a search extract)', 'https://www.qdl.qa/node/9706', DATE,
         'Search extract: a treaty with Shaikh Abdullah of Qatar followed in November 1916 and was ratified in March 1918; Muhammad bin Thani had signed a treaty with Britain in 1868 '
         'establishing formal political relations.'),
        (QDP, 'Qatar Digital Library, "The Emergence of Qatar: Pelly\'s Role in Britain\'s 1868 Recognition of the State" (read through a search extract)', 'https://www.qdl.qa/node/338', DATE,
         'Search extract: the declarations made by Muhammad bin Thani to Lieutenant-Colonel Lewis Pelly (1868), including his tribe\'s commitment to the maritime peace treaty.'),
        (NAQ, 'The National Archives (UK), "First World War: Qatar" (read through a search extract)', 'https://www.nationalarchives.gov.uk/first-world-war__trashed/a-global-view__trashed/the-middle-east/qatar/', DATE,
         'Search extract: in 1868 Britain signed an agreement recognising Muhammad ibn Thani as ruler of Qatar; Qasim ibn Muhammad accepted Ottoman rule in 1871; in 1916 Britain signed a '
         'treaty with Abd Allah ibn Qasim Al Thani.'),
        (BRQ, 'British Empire (britishempire.co.uk), "Qatar" timeline (read through a search extract)', 'https://www.britishempire.co.uk/maproom/qatar.htm', DATE,
         'Search extract: 1783 the Al Khalifa move from Qatar to Bahrain; 1867 Mohammed Al-Thani signs treaty with British; 1871 Ottoman forces invited to Qatar; 1913 Ottoman forces leave; '
         '1916 Exclusive Agreement with the British.'),
        (ZCH, 'Chiefa Coins, "Kathiri State of Seiyun in Hadramaut" (ruler list after the coin catalogues; read through a search extract)', 'https://chiefacoins.com/Database/Countries/Kathiri_State_of_Seiyun.htm', DATE,
         'Search extract: Badr I as-Sahab ibn al-Habrali Bu Tuwairik 1395–1430; Muhammad ibn Ali c. 1430–c. 1450; Ja\'far I ibn Abdallah fl. c. 1493; the sultanate became Say\'un in 1848.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e or 2026) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the enwiki API)
for pid_, en, zh, cc, lat, lon, q, nen, nzh in [
        ('place.rustaq', 'Rustaq', '鲁斯塔格', 'OMN', '23.39083333', '57.42444444', 'Q542678', 'Seat of the Ya\'rubi imams and of Ahmad bin Said', '亚鲁比诸伊玛目与艾哈迈德·本·赛义德之驻地'),
        ('place.ras_al_khaimah', 'Ras al-Khaimah', '哈伊马角', 'ARE', '25.78861111', '55.94305556', 'Q2126436', 'Julfar\'s successor, the Qawasim seat until 1820', '朱尔法之后继，1820年前卡西米家族之驻地'),
        ('place.sharjah', 'Sharjah', '沙迦', 'ARE', '25.3575', '55.39083333', 'Q289693', 'Seat of the Qawasim sheikhs after 1820', '1820年后卡西米诸谢赫之驻地'),
        ('place.umm_al_quwain', 'Umm al-Quwain', '乌姆盖万', 'ARE', '25.55333333', '55.5475', 'Q2788830', 'Seat of the Al Mualla sheikhs', '穆阿拉家诸谢赫之驻地'),
        ('place.ajman', 'Ajman', '阿治曼', 'ARE', '25.41361111', '55.44555556', 'Q530171', 'Seat of the Al Nuaimi sheikhs', '努艾米家诸谢赫之驻地'),
        ('place.dubai', 'Dubai', '迪拜', 'ARE', '25.20472222', '55.27083333', 'Q612', 'Seat of the Al Maktoum sheikhs from 1833', '1833年起马克图姆家诸谢赫之驻地'),
        ('place.lahij', 'Lahij', '拉赫季', 'YEM', '13.05', '44.88333333', 'Q249175', 'al-Hawta, seat of the Abdali sultans', '豪塔，阿卜杜里诸苏丹之驻地'),
        ('place.shihr', 'Al-Shihr', '希赫尔', 'YEM', '14.76083333', '49.60694444', 'Q286843', 'Hadrami port, Qu\'aiti from 1867', '哈德拉毛港口，1867年起属古阿伊提'),
        ('place.mukalla', 'Mukalla', '穆卡拉', 'YEM', '14.53333333', '49.13333333', 'Q310772', 'Hadrami port, Qu\'aiti capital from 1881', '哈德拉毛港口，1881年起为古阿伊提都城'),
        ('place.shibam_hadramawt', 'Shibam (Hadramawt)', '希巴姆（哈德拉毛）', 'YEM', '15.92694444', '48.62666667', 'Q192518', 'Walled town of Wadi Hadramawt', '哈德拉毛河谷之城墙城镇'),
        ('place.shaharah', 'Shaharah', '沙哈拉', 'YEM', '16.18361111', '43.70333333', 'Q3481209', 'Mountain stronghold of al-Mansur al-Qasim and al-Mu\'ayyad Muhammad', '曼苏尔·卡西姆与穆艾亚德·穆罕默德之山寨'),
        ('place.muharraq', 'Muharraq', '穆哈拉格', 'BHR', '26.25333333', '50.60833333', 'Q270500', 'Seat of the Al Khalifa rulers of Bahrain', '巴林哈利法家统治者之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=q, source=W,
               note_en=nen, note_zh=nzh)
d.add_term('places', id='place.tarim', en='Tarim', zh='塔里姆', modern_en='Tarim', modern_zh='塔里姆', country='YEM', source=W,
           note_en='Town of Wadi Hadramawt, seat of a Kathiri sultan; no coordinates in the enwiki API', note_zh='哈德拉毛河谷城镇，卡西里一苏丹之驻地；英文维基API无坐标')
d.add_term('titles', id='title.jemadar', en='Jemadar', zh='杰马达尔', note_en='Hyderabad military rank held by the Qu\'aiti chiefs of Shihr and Mukalla until 1902, when the title became Sultan',
           note_zh='海得拉巴军阶，希赫尔与穆卡拉之古阿伊提首领所持，1902年改称苏丹', gender='m', source=W)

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

# ------------------------------------------------------------------ 1. Sheikhdom of Diriyah (P00721; D1 a: a gap 1696–1709)
SHSRC = 'enwiki;' + AR
SH1 = ('The town-emirate of the Muraydi house (the Al Muqrin and Al Watban branches) on Wadi Hanifa in Najd, kept under R7 (a) (S184). Starts c. 1446 (850 AH), when Mani\' '
       'bin Rabi\'a al-Muraydi founded Diriyah on land at Ghusayba and al-Mulaybid (Ibn Bishr; arwiki list of the emirs). His descendants annexed the lands of the Al Yazid and '
       'fought for the emirate between the Al Watban and the Al Muqrin. The first span ends c. 1696, when Idris bin Watban was killed and the emirate passed out of the house to the '
       'Bani Khalid brothers Sultan and Abdullah ibn Hamad al-Qabas (D1 a). Many emirs are known only by name (Musa bin Rabi\'a, Markhan bin Ibrahim, Muhammad bin Muqrin\'s first '
       'reign): they are not listed. Certainty disputed: the dates come from the Najdi chronicles (Ibn Bishr, Ibn Ghannam). ' + T_A[0] + 'the seventeenth century (the Najdi '
       'chronicles of al-Manqur and Ibn Lu\'bun).')
SH1z = ('穆赖迪家族（穆克林与瓦特班两支）于纳季德瓦迪哈尼法之城镇酋长国，依R7（a）保留（S184）。约1446年（伊斯兰历850年）为始：马尼·本·拉比阿·穆赖迪于古赛巴与穆莱比德之地建迪里耶'
        '（伊本·比什尔；阿拉伯文维基诸埃米尔列表）。其后裔并叶齐德家之地，瓦特班与穆克林两支争夺埃米尔位。第一段约于1696年终：伊德里斯·本·瓦特班被杀，埃米尔位落入巴尼哈立德之苏尔坦与阿卜杜拉·本·哈马德·加巴斯兄弟之手（D1 a）。'
        '诸多埃米尔仅存其名（穆萨·本·拉比阿、马尔汗·本·易卜拉欣、穆罕默德·本·穆克林之第一次在位），不列入。确定性存疑：年代出自纳季德编年史（伊本·比什尔、伊本·甘纳姆）。'
        + T_A[1] + '十七世纪（曼古尔与伊本·卢布恩之纳季德编年史）。')
SH2 = ('After a gap (1696–1709: the Bani Khalid governors Sultan and Abdullah ibn Hamad al-Qabas held Diriyah), Musa bin Rabi\'a bin Watban restored the house (1709), within 25 '
       'years and with the same title (§3.3). Saud bin Muhammad, the eponym of the Al Saud, followed (1720), then Zayd bin Markhan and, after Zayd\'s murder, Muhammad bin Saud '
       '(1727), whose accession the Saudi state now dates as its founding (Founding Day, 2022). Ends in 1744 with his pact with Muhammad ibn Abd al-Wahhab, which historiography '
       'counts as the founding of the First Saudi State (P00881; separate articles in enwiki and arwiki).')
SH2z = ('经中断（1696—1709年：巴尼哈立德之总督苏尔坦与阿卜杜拉·本·哈马德·加巴斯据迪里耶）后，穆萨·本·拉比阿·本·瓦特班复其家（1709年），未逾25年且称号相同（§3.3）。'
        '其后沙特家族之名祖沙特·本·穆罕默德继立（1720年），再为宰德·本·马尔汗，宰德被杀后为穆罕默德·本·沙特（1727年），沙特国今以其即位为建国之年（2022年定建国日）。'
        '1744年终：其与穆罕默德·本·阿卜杜勒·瓦哈卜立约，史学以之为第一沙特国（P00881）之建立（英文与阿拉伯文维基分立条目）。')
SPN(SHD, 1, SHSRC, SH1, SH1z, start=1446, end=1744, start_precision='circa', end_precision='exact', certainty='disputed')
d.add_gap(SHD, last_year=1696, resume_year=1709, source=SHSRC, reason_en='D1 a: the Bani Khalid governors al-Qabas held Diriyah',
          note_en=SH2, note_zh=SH2z)
d.set_span(SHD, 1, end_precision='circa', source=SHSRC)
d.set_span(SHD, 2, certainty='disputed', start_precision='exact', end_precision='exact', source=SHSRC)
d.set_polity(SHD, enwiki='Sheikhdom of Diriyah', wikidata='Q56885910', founder_en='Mani\' bin Rabi\'a al-Muraydi', founder_zh='马尼·本·拉比阿·穆赖迪', source=W)
rp(SHD, [P(1446, 1573, 'Mani\' and his first descendants', '马尼及其初代后裔',
           'From the founding of Diriyah (c. 1446): Rabi\'a bin Mani\', Musa bin Rabi\'a\'s seizure of power and the annexation of the Al Yazid lands, until Ibrahim bin Musa, attested in 1573.',
           '自建迪里耶（约1446年）起：拉比阿·本·马尼，穆萨·本·拉比阿夺权并并叶齐德家之地，至1573年见载之易卜拉欣·本·穆萨止。'),
         P(1573, 1696, 'The Al Watban and the Al Muqrin', '瓦特班家与穆克林家',
           'From Ibrahim bin Musa: the joint rule of Rabi\'a and Muqrin bin Markhan (fl. 1630), the feud of the two branches (Markhan bin Muqrin killed 1653), Muhammad bin Muqrin\'s raid on Sadus (1687), until Idris bin Watban\'s death (c. 1696).',
           '自易卜拉欣·本·穆萨起：拉比阿与穆克林·本·马尔汗共治（1630年见载），两支相争（马尔汗·本·穆克林1653年被杀），穆罕默德·本·穆克林袭苏杜斯（1687年），至伊德里斯·本·瓦特班卒（约1696年）止。'),
         P(1709, 1744, 'The restored emirate and Muhammad bin Saud', '复立之酋长国与穆罕默德·本·沙特',
           'From Musa bin Rabi\'a\'s restoration (1709): Saud bin Muhammad (1720), Zayd bin Markhan, Muhammad bin Saud\'s accession (1727), until the pact with Ibn Abd al-Wahhab (1744).',
           '自穆萨·本·拉比阿复立（1709年）起：沙特·本·穆罕默德（1720年），宰德·本·马尔汗，穆罕默德·本·沙特即位（1727年），至与伊本·阿卜杜勒·瓦哈卜立约（1744年）止。')],
   src=SHSRC)

# ------------------------------------------------------------------ 1b. Qasimid State (P00813; D2 a: end 1849)
QSRC = 'enwiki'
QA1 = ('The Zaydi imamate of the Qasimi branch of the Rassid house in Yemen. Starts in September 1597, when al-Mansur al-Qasim proclaimed the imamate against the Ottoman '
       'Yemen Eyalet and held the northern highlands from Shaharah; his son al-Mu\'ayyad Muhammad took Sana\'a (1628) and Zabid (1634) and expelled the Ottomans (1636), and '
       'al-Mutawakkil Isma\'il ruled from Asir to Zafar. The imamate became hereditary in the eighteenth century, lost Lahej and Aden (1728), the coast to the Wahhabis (1803) '
       'and to Muhammad Ali (1833), and changed hands often after 1835. Ends in 1849, when al-Mutawakkil Muhammad accepted the Ottomans who had retaken Tihama and was killed; '
       'rival imams then held parts of the highlands without a coherent state (D2 a). Nominal end: 1872 (the Ottoman occupation of Sana\'a). The Zaydi imamate of 897–1572 '
       '(P01945) ended 25 years earlier and is a separate article in enwiki: not continued. ' + T_A[0] + '1597 (the Ottoman reports and the Zaydi biographies).')
QA1z = ('也门拉西德家族卡西米支之栽德派伊玛目国。1597年9月为始：曼苏尔·卡西姆宣布伊玛目位，反奥斯曼也门省，据沙哈拉守北部高原；其子穆艾亚德·穆罕默德取萨那（1628年）与宰比德（1634年），逐奥斯曼人（1636年），'
        '穆塔瓦基勒·伊斯玛仪统治自阿西尔至佐法尔之地。十八世纪伊玛目位转为世袭，失拉赫季与亚丁（1728年），沿海先后失于瓦哈比派（1803年）与穆罕默德·阿里（1833年），1835年后屡易其主。'
        '1849年终：穆塔瓦基勒·穆罕默德接纳已复取帖哈麦之奥斯曼人而被杀；此后诸伊玛目分据高原各部，无统一国家（D2 a）。名义终止：1872年（奥斯曼占萨那）。'
        '897—1572年之栽德派伊玛目国（P01945）止于二十五年前，英文维基另立条目：不予延续。' + T_A[1] + '1597年（奥斯曼报告与栽德派传记）。')
SPN(QAS, 1, QSRC, QA1, QA1z, start=1597, end=1849, start_precision='exact', end_precision='exact')
d.set_polity(QAS, enwiki='Qasimid State', wikidata='Q85816686', present_day_codes='YEM;SAU;OMN', source=W)
rp(QAS, [P(1597, 1636, 'The rising against the Ottomans', '反奥斯曼之起事',
           'From al-Qasim\'s proclamation (1597): the war in the highlands, the truce of 1608, al-Mu\'ayyad Muhammad\'s capture of Sana\'a (1628) and Zabid (1634), until the Ottomans left Yemen (1636).',
           '自卡西姆宣布伊玛目位（1597年）起：高原之战，1608年之休战，穆艾亚德·穆罕默德取萨那（1628年）与宰比德（1634年），至奥斯曼人撤离也门（1636年）止。'),
         P(1636, 1681, 'The united imamate', '统一之伊玛目国',
           'From the Ottoman withdrawal (1636): al-Mutawakkil Isma\'il\'s conquests from Asir to Zafar and Hadramawt, the coffee trade of Mocha, the Mawza exile (1679), until al-Mahdi Ahmad\'s death (1681).',
           '自奥斯曼撤离（1636年）起：穆塔瓦基勒·伊斯玛仪自阿西尔至佐法尔与哈德拉毛之征服，穆哈之咖啡贸易，毛扎流放（1679年），至马赫迪·艾哈迈德卒（1681年）止。'),
         P(1681, 1775, 'The hereditary imams', '世袭诸伊玛目',
           'From al-Mu\'ayyad Muhammad II (1681): the succession struggles, al-Mahdi Muhammad at al-Mawahib, the loss of Lahej and Aden (1728), al-Mahdi Abbas, until his death (1775).',
           '自穆艾亚德·穆罕默德二世（1681年）起：继位之争，马赫迪·穆罕默德驻马瓦希卜，失拉赫季与亚丁（1728年），马赫迪·阿巴斯，至其卒（1775年）止。'),
         P(1775, 1849, 'The later imams and the loss of the coast', '后期诸伊玛目与失去沿海',
           'From al-Mansur Ali I (1775): the Wahhabi and Abu Arish wars in Tihama (1803–1818), the Egyptian occupation of the coast (1833), the imams of 1835–1849, until the Ottoman return (1849).',
           '自曼苏尔·阿里一世（1775年）起：帖哈麦之瓦哈比派与阿布阿里什之战（1803—1818年），埃及占沿海（1833年），1835—1849年诸伊玛目，至奥斯曼重返（1849年）止。')],
   src=QSRC)

# ------------------------------------------------------------------ 1c. Ya'rubids (P00824; D3 a: end 1749)
YSRC = 'enwiki;' + BOM
YA1 = ('The Ibadi imamate of the Ya\'rubi house in Oman. Starts in 1624, when Nasir bin Murshid was elected imam at Rustaq and took the Nabhani forts (P00534); Sultan bin '
       'Saif took Muscat from the Portuguese (1650; Britannica) and the Ya\'rubis took Mombasa (1698) and the Swahili coast, the start of the Omani maritime empire. The imamate, '
       'formally elective, became dynastic. The civil war between the Hinawi and Ghafiri factions from 1718 brought Nader Shah\'s Persians (1737–1738, 1742–1744). Ends in 1749, '
       'when Bal\'arab bin Himyar, imam in the interior from 1743, was killed by Ahmad bin Said, who had been ruling the coast since 1744 (P00882; D3 a). ' + T_A[0] + '1624 '
       '(Portuguese reports; Ibn Ruzayq).')
YA1z = ('阿曼亚鲁比家族之伊巴德派伊玛目国。1624年为始：纳赛尔·本·穆尔希德于鲁斯塔格被推为伊玛目，取纳卜汉诸堡（P00534）；苏丹·本·赛义夫自葡萄牙人手中取马斯喀特（1650年；《不列颠百科全书》），'
        '亚鲁比家又取蒙巴萨（1698年）与斯瓦希里海岸，开阿曼海上帝国之端。伊玛目位名义上为推举，实已世袭。1718年起希纳维与加菲里两派之内战引来纳迪尔沙之波斯军（1737—1738年、1742—1744年）。'
        '1749年终：1743年起为内地伊玛目之贝拉拉卜·本·希姆亚尔为艾哈迈德·本·赛义德所杀，后者自1744年已据沿海（P00882；D3 a）。' + T_A[1] + '1624年（葡萄牙报告；伊本·鲁宰格）。')
SPN(YAR, 1, YSRC, YA1, YA1z, start=1624, end=1749, start_precision='exact', end_precision='exact')
d.set_polity(YAR, enwiki='Ya\'rubids', wikidata='Q1752110', present_day_codes='OMN;ARE;KEN;TZA', source=W)
rp(YAR, [P(1624, 1679, 'Nasir bin Murshid and Sultan bin Saif', '纳赛尔·本·穆尔希德与苏丹·本·赛义夫',
           'From Nasir\'s election (1624): the unification of Oman, the capture of Muscat (1650), the first raids on the Portuguese in India and East Africa, until Sultan bin Saif\'s death (1679).',
           '自纳赛尔被推举（1624年）起：统一阿曼，取马斯喀特（1650年），初袭印度与东非之葡萄牙人，至苏丹·本·赛义夫卒（1679年）止。'),
         P(1679, 1719, 'The maritime empire', '海上帝国',
           'From Bil\'arab bin Sultan (1679): Jabrin, the siege of Mombasa (1696–1698), Saif bin Sultan\'s fleet and the Swahili coast, Sultan bin Saif II, until the succession war began (1719).',
           '自比拉拉卜·本·苏丹（1679年）起：贾布林，围蒙巴萨（1696—1698年），赛义夫·本·苏丹之舰队与斯瓦希里海岸，苏丹·本·赛义夫二世，至继位战争爆发（1719年）止。'),
         P(1719, 1749, 'The civil war and the Persian invasions', '内战与波斯入侵',
           'From the succession war (1719): Saif bin Sultan II\'s four reigns, Muhammad bin Nasir, Bal\'arab bin Himyar in the interior, Nader Shah\'s invasions (1737, 1742), until Bal\'arab\'s death (1749).',
           '自继位战争（1719年）起：赛义夫·本·苏丹二世四度在位，穆罕默德·本·纳赛尔，内地之贝拉拉卜·本·希姆亚尔，纳迪尔沙入侵（1737、1742年），至贝拉拉卜卒（1749年）止。')],
   src=YSRC)

# ------------------------------------------------------------------ 1d. Emirate of Diriyah (P00881)
DSRC = 'enwiki'
DI1 = ('The First Saudi State, officially the Emirate of Diriyah: the emirate of the Al Saud in alliance with the Wahhabi movement. Starts in 1744 with the pact between Muhammad '
       'bin Saud, emir of Diriyah since 1727 (P00721), and Muhammad ibn Abd al-Wahhab; historiography counts the state from the pact, the Saudi state from 1727 (Founding Day, 2022). '
       'The rulers, styled imam, took Riyadh (1773), al-Hasa (1793–1796), sacked Karbala (1802), took Mecca and Medina (1803–1805) and held most of Arabia. Ends in 1818, when Ibrahim '
       'Pasha\'s Ottoman-Egyptian army took Diriyah after a siege of several months; Abdullah bin Saud was executed at Istanbul. ' + T_A[0] + '1744 (Ibn Ghannam\'s chronicle).')
DI1z = ('第一沙特国，正式称迪里耶酋长国：沙特家族与瓦哈比运动结盟之酋长国。1744年为始：1727年起为迪里耶埃米尔之穆罕默德·本·沙特（P00721）与穆罕默德·本·阿卜杜勒·瓦哈卜立约；'
        '史学自立约计此国，沙特国则自1727年计（2022年定建国日）。称伊玛目之诸统治者取利雅得（1773年）、哈萨（1793—1796年），劫卡尔巴拉（1802年），取麦加与麦地那（1803—1805年），据阿拉伯半岛大部。'
        '1818年终：易卜拉欣帕夏之奥斯曼—埃及军围迪里耶数月后取之；阿卜杜拉·本·沙特于伊斯坦布尔被处死。' + T_A[1] + '1744年（伊本·甘纳姆编年史）。')
SPN(DIR, 1, DSRC, DI1, DI1z, start=1744, end=1818, start_precision='exact', end_precision='exact')
d.set_polity(DIR, enwiki='First Saudi state', wikidata='Q146871', present_day_codes='SAU;QAT;BHR;ARE;OMN;KWT;YEM;IRQ;JOR', source=W)
rp(DIR, [P(1744, 1773, 'The war for southern Najd', '南纳季德之战',
           'From the pact of Diriyah (1744): Uyaynah absorbed, the long war with Dahham bin Dawwas of Riyadh, Abdulaziz bin Muhammad\'s accession (1765), until the capture of Riyadh (1773).',
           '自迪里耶之约（1744年）起：并欧耶纳，与利雅得之达哈姆·本·达瓦斯长期交战，阿卜杜勒阿齐兹·本·穆罕默德即位（1765年），至取利雅得（1773年）止。'),
         P(1773, 1803, 'Najd and al-Hasa', '纳季德与哈萨',
           'From the fall of Riyadh (1773): al-Qasim and al-Kharj, the conquest of al-Hasa (1793–1796), the raids on Iraq and the sack of Karbala (1802), until Abdulaziz\'s assassination (1803).',
           '自利雅得陷落（1773年）起：卡西姆与哈尔吉，征服哈萨（1793—1796年），袭伊拉克并劫卡尔巴拉（1802年），至阿卜杜勒阿齐兹遇刺（1803年）止。'),
         P(1803, 1818, 'The Hejaz and the Ottoman–Wahhabi war', '汉志与奥斯曼—瓦哈比战争',
           'From Saud bin Abdulaziz (1803): Taif, Mecca and Medina, the Gulf coast and Oman under tribute, the Ottoman–Wahhabi war from 1811, until the fall of Diriyah (1818).',
           '自沙特·本·阿卜杜勒阿齐兹（1803年）起：塔伊夫、麦加与麦地那，海湾沿岸与阿曼纳贡，1811年起之奥斯曼—瓦哈比战争，至迪里耶陷落（1818年）止。')],
   src=DSRC)

# ------------------------------------------------------------------ 1e. Omani Empire (P00882)
OSRC = 'enwiki;' + BOM + ';' + LOR
OM1 = ('The Al Bu Said state of Oman and the Swahili coast. Starts in 1744, when Ahmad bin Said, governor of Sohar, expelled the Persians from the coast and was recognised '
       'as ruler there (Lorimer: imam 1744; Britannica: elected imam in 1749, when Bal\'arab bin Himyar died). His successors at Muscat took the style sayyid; Sultan bin Ahmad and '
       'Said bin Sultan built a maritime empire from the Gulf to Zanzibar, Pemba, Mombasa and Kilwa, and Said moved his court to Zanzibar (1840). Ends in 1856 with Said\'s death, '
       'when his dominions were divided between Thuwaini at Muscat (P01015) and Majid at Zanzibar (P01014) (an equal partition among heirs ends the parent polity). '
       + T_A[0] + '1744 (Ibn Ruzayq; the East India Company records).')
OM1z = ('阿曼与斯瓦希里海岸之布赛义德国。1744年为始：苏哈尔总督艾哈迈德·本·赛义德逐波斯人于沿海，并在当地被承认为统治者（洛里默：1744年为伊玛目；《不列颠百科全书》：1749年贝拉拉卜·本·希姆亚尔死后被推为伊玛目）。'
        '其在马斯喀特之继承者称赛义德；苏丹·本·艾哈迈德与赛义德·本·苏丹建立自海湾至桑给巴尔、奔巴、蒙巴萨与基尔瓦之海上帝国，赛义德移宫桑给巴尔（1840年）。'
        '1856年终：赛义德卒，其领地分予马斯喀特之苏韦尼（P01015）与桑给巴尔之马吉德（P01014）（诸子均分则母国终止）。' + T_A[1] + '1744年（伊本·鲁宰格；东印度公司档案）。')
SPN(OMA, 1, OSRC, OM1, OM1z, start=1744, end=1856, start_precision='exact', end_precision='exact')
d.set_polity(OMA, enwiki='Omani Empire', wikidata='Q22684779', present_day_codes='OMN;ARE;IRN;PAK;KEN;TZA;SOM;MOZ', source=W)
rp(OMA, [P(1744, 1792, 'Ahmad bin Said and the imamate', '艾哈迈德·本·赛义德与伊玛目位',
           'From the expulsion of the Persians (1744): the election at Rustaq (1749), the Hinawi–Ghafiri wars, Said bin Ahmad\'s imamate and Hamad bin Said at Muscat, until Hamad\'s death (1792).',
           '自逐波斯人（1744年）起：鲁斯塔格之推举（1749年），希纳维与加菲里之战，赛义德·本·艾哈迈德之伊玛目位与马斯喀特之哈马德·本·赛义德，至哈马德卒（1792年）止。'),
         P(1792, 1806, 'Sultan bin Ahmad', '苏丹·本·艾哈迈德',
           'From Sultan bin Ahmad\'s seizure of Muscat (1792): Gwadar and Bandar Abbas, the Company treaty (1798), the Wahhabi pressure, Badr bin Saif\'s regency, until Said bin Sultan\'s sole rule (1806).',
           '自苏丹·本·艾哈迈德取马斯喀特（1792年）起：瓜达尔与阿巴斯港，与公司之约（1798年），瓦哈比派之压迫，巴德尔·本·赛义夫摄政，至赛义德·本·苏丹独掌大权（1806年）止。'),
         P(1806, 1856, 'Said bin Sultan and Zanzibar', '赛义德·本·苏丹与桑给巴尔',
           'From Said bin Sultan\'s sole rule (1806): Mombasa taken (1837), the clove plantations of Zanzibar, the court at Zanzibar (1840), the American and French treaties, until his death (1856).',
           '自赛义德·本·苏丹独掌大权（1806年）起：取蒙巴萨（1837年），桑给巴尔之丁香种植园，移宫桑给巴尔（1840年），与美法之约，至其卒（1856年）止。')],
   src=OSRC)

# ------------------------------------------------------------------ 1f. Kuwait (P00888)
KSRC = 'enwiki'
KU1 = ('The sheikhdom of the Al Sabah of the Bani Utbah at Kuwait. Starts c. 1752, when the Utub settlers chose Sabah bin Jaber as their sheikh (official Kuwaiti sources); the '
       'town grew on pearling and the caravan and Gulf trade, fought the Bani Ka\'b at sea (Riqqa, 1783) and stayed outside the Saudi state. Abdullah II accepted the Ottoman '
       'title of qaimmaqam (1871) without Ottoman administration (a nominal suzerainty). Ends in January 1899 with the Anglo-Kuwaiti Agreement, by which Mubarak gave Britain his '
       'foreign relations (I2). ' + T_A[0] + 'c. 1756 (the Dutch and Company reports of the Gulf).')
KU1z = ('巴尼乌特巴部萨巴赫家族于科威特之酋长国。约1752年为始：乌特布移民推萨巴赫·本·贾比尔为谢赫（科威特官方说法）；其城以采珠、商队与海湾贸易兴，海上与卡阿布部交战（里卡，1783年），未入沙特国。'
        '阿卜杜拉二世接受奥斯曼之县长称号（1871年），奥斯曼并未治理（名义宗主）。1899年1月终：穆巴拉克立《英科协定》，以外交权付英国（I2）。' + T_A[1] + '约1756年（荷兰与东印度公司之海湾报告）。')
KU2 = ('After a dependency gap (1899–1961: British protection; the Al Sabah kept the internal government), independence on 19 June 1961 under Abdullah Al-Salim Al-Sabah; '
       'emirate with an elected National Assembly under the constitution of 1962 and prime ministers from the ruling house. The Iraqi occupation (2 August 1990 – 26 February '
       '1991), with the government in exile at Taif, lasted under a year and is not a gap (§3.3a).')
KU2z = ('经依附中断（1899—1961年：英国保护；萨巴赫家族保有内政）后，1961年6月19日于阿卜杜拉·萨利姆·萨巴赫治下独立；依1962年宪法为设民选国民议会之酋长国，首相出自统治家族。'
        '伊拉克占领（1990年8月2日—1991年2月26日）时政府流亡塔伊夫，不足一年，不计为中断（§3.3a）。')
SPN(KUW, 1, KSRC, KU1, KU1z, start=1752, end=1899, start_precision='circa', end_precision='exact')
d.set_span(KUW, 2, certainty='probable', source=KSRC, note_en=KU2, note_zh=KU2z)
d.set_polity(KUW, enwiki='Kuwait', wikidata='Q817', source=W)
rp(KUW, [P(1752, 1814, 'Sabah I and Abdullah I', '萨巴赫一世与阿卜杜拉一世',
           'From Sabah bin Jaber\'s election (c. 1752): the Utub settlement, the Company factory at Kuwait (1793–1795), the fight with the Bani Ka\'b (1783), until Abdullah I\'s death (1814).',
           '自萨巴赫·本·贾比尔被推举（约1752年）起：乌特布之定居，东印度公司驻科威特商馆（1793—1795年），与卡阿布部之战（1783年），至阿卜杜拉一世卒（1814年）止。'),
         P(1814, 1866, 'Jaber I and Sabah II', '贾比尔一世与萨巴赫二世',
           'From Jaber I (1814): the pearling and caravan trade, neutrality between the Saudis, the Egyptians and Britain, until Sabah II\'s death (1866).',
           '自贾比尔一世（1814年）起：采珠与商队贸易，于沙特、埃及与英国之间中立，至萨巴赫二世卒（1866年）止。'),
         P(1866, 1899, 'Between the Ottomans and Britain', '介于奥斯曼与英国之间',
           'From Abdullah II (1866): the Ottoman title of qaimmaqam (1871) and the al-Hasa expedition, Mubarak\'s seizure of power (1896), until the Anglo-Kuwaiti Agreement (1899).',
           '自阿卜杜拉二世（1866年）起：奥斯曼县长称号（1871年）与哈萨远征，穆巴拉克夺权（1896年），至《英科协定》（1899年）止。'),
         P(1961, 1990, 'The independent emirate', '独立之酋长国',
           'From independence (1961): the constitution of 1962 and the National Assembly, the oil boom and the welfare state, the Souk al-Manakh crash (1982), until the Iraqi invasion (1990).',
           '自独立（1961年）起：1962年宪法与国民议会，石油繁荣与福利国家，马纳赫市场崩盘（1982年），至伊拉克入侵（1990年）止。'),
         P(1991, 2006, 'Liberation and reconstruction', '解放与重建',
           'From the liberation (1991): the restored National Assembly (1992), reconstruction and the oil fires, women\'s suffrage (2005), until Jaber Al-Ahmad\'s death (2006).',
           '自解放（1991年）起：恢复国民议会（1992年），重建与油田大火，妇女选举权（2005年），至贾比尔·艾哈迈德卒（2006年）止。'),
         P(2006, '', 'Sabah IV to Mishal', '萨巴赫四世至米沙尔',
           'From Sabah Al-Ahmad\'s accession (2006): repeated dissolutions of the Assembly, Nawaf (2020), Mishal\'s suspension of the Assembly (2024), to the present.',
           '自萨巴赫·艾哈迈德即位（2006年）起：议会屡被解散，纳瓦夫（2020年），米沙尔中止议会（2024年），至今。')],
   src=KSRC)

# ------------------------------------------------------------------ 1g. Abu Dhabi (P00889)
ABSRC = 'enwiki;' + LOR
AB1 = ('The sheikhdom of the Al Nahyan of the Bani Yas. Starts c. 1761, when Dhiyab bin Isa, paramount sheikh of the Bani Yas of Liwa, settled Abu Dhabi island after water was '
       'found there; Shakhbut made it his seat (1793). The General Maritime Treaty (1820) and the Perpetual Maritime Truce (1853) bound the sheikhs to peace at sea but were not '
       'protectorates; the Al Bu Falasah seceded to Dubai (1833). Ends in March 1892 with the Exclusive Agreement, by which Zayed bin Khalifa gave Britain his foreign relations '
       '(I2). Nominal end: 1971 (protected sheikhdom of the Trucial States until the United Arab Emirates). ' + T_A[0] + 'c. 1761 (the Company records of the Gulf).')
AB1z = ('巴尼亚斯部纳哈扬家族之酋长国。约1761年为始：利瓦巴尼亚斯部大谢赫迪亚卜·本·伊萨于阿布扎比岛得水源后迁居其地；沙赫布特以之为驻地（1793年）。'
        '《总海事条约》（1820年）与《永久海上休战》（1853年）约束诸谢赫海上休战，然非保护国；布法拉萨家分离至迪拜（1833年）。1892年3月终：扎耶德·本·哈利法立《排他协定》，以外交权付英国（I2）。'
        '名义终止：1971年（特鲁西尔诸国之受保护酋长国，至阿拉伯联合酋长国）。' + T_A[1] + '约1761年（东印度公司海湾档案）。')
SPN(ABD, 1, ABSRC, AB1, AB1z, start=1761, end=1892, start_precision='circa', end_precision='exact')
d.set_polity(ABD, enwiki='Emirate of Abu Dhabi', wikidata='Q187712', source=W)
rp(ABD, [P(1761, 1833, 'Dhiyab, Shakhbut and Tahnun', '迪亚卜、沙赫布特与塔赫农',
           'From the settlement of Abu Dhabi island (c. 1761): Shakhbut\'s fort and seat (1793), the Wahhabi wars, the General Maritime Treaty (1820), until Tahnun\'s murder and the Dubai secession (1833).',
           '自迁居阿布扎比岛（约1761年）起：沙赫布特之堡与驻地（1793年），瓦哈比战争，《总海事条约》（1820年），至塔赫农被杀与迪拜分离（1833年）止。'),
         P(1833, 1892, 'Khalifa, Saeed and Zayed the Great', '哈利法、赛义德与大扎耶德',
           'From the joint rule of Khalifa and Sultan (1833): the wars with Dubai and the Qawasim, the Perpetual Truce (1853), Zayed bin Khalifa\'s ascendancy over Buraimi, until the Exclusive Agreement (1892).',
           '自哈利法与苏尔坦共治（1833年）起：与迪拜及卡西米家族交战，《永久休战》（1853年），扎耶德·本·哈利法控制布赖米，至《排他协定》（1892年）止。')],
   src=ABSRC)

# ------------------------------------------------------------------ 1h. Bahrain (P01414)
BHSRC = 'enwiki;' + LOR
BH1 = ('The Al Khalifa sheikhdom of Bahrain. Starts in 1783, when the Utub of Zubarah under Ahmed bin Muhammad Al Khalifa took Bahrain from the Persian-backed Al Madhkur '
       '(the Bani Utbah invasion); the Al Khalifa held Zubarah in Qatar as well. The Omani occupation (1800–1801) lasted under two years, and Saudi suzerainty (c. 1803–1811, '
       'with a Saudi agent in 1810–1811) left the house in place: no gap. The sheikhs signed the General Maritime Treaty (1820); Pelly installed Ali bin Khalifa (1868) and Isa '
       'bin Ali (1869), princes of the house (investiture). Ends on 22 December 1880 with the first Exclusive Agreement, by which Isa bin Ali gave Britain his foreign relations '
       '(I2). Nominal end: 1971 (British protected state until independence; P01235 is not continued because the British adviser ran the administration from 1926). '
       + T_A[0] + '1783 (the Company and Persian records).')
BH1z = ('巴林之哈利法家族酋长国。1783年为始：祖巴拉之乌特布人在艾哈迈德·本·穆罕默德·哈利法率领下自波斯所扶之马兹库尔家手中取巴林（巴尼乌特巴入侵）；哈利法家兼据卡塔尔之祖巴拉。'
        '阿曼占领（1800—1801年）不足两年，沙特宗主（约1803—1811年，1810—1811年有沙特代表）未改其家：不计中断。诸谢赫签《总海事条约》（1820年）；佩利立阿里·本·哈利法（1868年）与伊萨·本·阿里（1869年），皆本家王子（属册封）。'
        '1880年12月22日终：伊萨·本·阿里立首个《排他协定》，以外交权付英国（I2）。名义终止：1971年（英国保护国至独立；P01235不予延续，因1926年起英国顾问主持行政）。' + T_A[1] + '1783年（东印度公司与波斯档案）。')
SPN(BHR, 1, BHSRC, BH1, BH1z, start=1783, end=1880, start_precision='exact', end_precision='exact')
d.set_polity(BHR, enwiki='Bahrain and its Dependencies', wikidata='Q17061755', present_day_codes='BHR;QAT', source=W)
rp(BHR, [P(1783, 1843, 'Ahmed al-Fateh and his sons', '征服者艾哈迈德及其诸子',
           'From the conquest (1783): Zubarah and Bahrain, the Omani and Saudi interventions, the General Maritime Treaty (1820), the co-rule of Abdullah bin Ahmad with his nephews, until Abdullah\'s fall (1843).',
           '自征服（1783年）起：祖巴拉与巴林，阿曼与沙特之干预，《总海事条约》（1820年），阿卜杜拉·本·艾哈迈德与诸侄共治，至阿卜杜拉倒台（1843年）止。'),
         P(1843, 1880, 'Muhammad bin Khalifa to Isa bin Ali', '穆罕默德·本·哈利法至伊萨·本·阿里',
           'From Muhammad bin Khalifa\'s sole rule (1843): the Saudi tribute (1851), the Qatari–Bahraini war (1867–1868), Pelly\'s intervention and Isa bin Ali\'s accession (1869), until the Exclusive Agreement (1880).',
           '自穆罕默德·本·哈利法独治（1843年）起：向沙特纳贡（1851年），卡塔尔—巴林战争（1867—1868年），佩利干预与伊萨·本·阿里即位（1869年），至《排他协定》（1880年）止。')],
   src=BHSRC)

# ------------------------------------------------------------------ 1i. Emirate of Najd (P00967)
NSRC = 'enwiki'
NA1 = ('The Second Saudi State, officially the Emirate of Najd. Starts in 1824, when Turki bin Abdullah, grandson of Muhammad bin Saud, drove the Ottoman-Egyptian garrison from '
       'Riyadh and made it his capital. Historiography counts it as a new state, not a continuation of the First (criterion 4; `restoration_of` P00881). Ends in December 1838, '
       'when Muhammad Ali\'s army took Faisal bin Turki captive to Egypt. ' + T_A[0] + '1824 (Ibn Bishr; the Egyptian reports).')
NA1z = ('第二沙特国，正式称纳季德酋长国。1824年为始：穆罕默德·本·沙特之孙图尔基·本·阿卜杜拉逐奥斯曼—埃及驻军于利雅得，以之为都。史学以之为新国，非第一沙特国之延续（准则4；`restoration_of` P00881）。'
        '1838年12月终：穆罕默德·阿里之军俘费萨尔·本·图尔基至埃及。' + T_A[1] + '1824年（伊本·比什尔；埃及报告）。')
NA2 = ('After a gap (1838–1841: Egyptian occupation; Khalid bin Saud installed as an Egyptian governor, V1), Abdullah bin Thunayan of the Al Thunayan branch drove out the '
       'garrison (1841) and Faisal returned from captivity (1843): the same house and title (§3.3). Faisal recognised Ottoman suzerainty and paid tribute, held al-Hasa and al-Qasim '
       'and took tribute from Bahrain and Qatar (1851). After his death (1865) his sons Abdullah and Saud fought for Riyadh. Ends in 1887, when Muhammad bin Rashid of Jabal '
       'Shammar took Riyadh and installed a Rashidi governor (V1). Nominal end: 1891 (Abdullah and then Abdul Rahman governed Riyadh for the Rashidis until the Battle of '
       'Mulayda crushed Abdul Rahman\'s revolt).')
NA2z = ('经中断（1838—1841年：埃及占领；哈立德·本·沙特被立为埃及之总督，V1）后，苏纳扬支之阿卜杜拉·本·苏纳扬逐其驻军（1841年），费萨尔自囚中归来（1843年）：同一家族与称号（§3.3）。'
        '费萨尔承认奥斯曼宗主并纳贡，据哈萨与卡西姆，并向巴林与卡塔尔征贡（1851年）。其卒（1865年）后诸子阿卜杜拉与沙特争夺利雅得。1887年终：舍迈尔山之穆罕默德·本·拉希德取利雅得，立拉希德家之总督（V1）。'
        '名义终止：1891年（阿卜杜拉与阿卜杜勒·拉赫曼相继为拉希德家治利雅得，至穆莱达之战镇压阿卜杜勒·拉赫曼之起事）。')
SPN(NAJ, 1, NSRC, NA1, NA1z, start=1824, end=1838, start_precision='exact', end_precision='exact')
d.set_span(NAJ, 2, certainty='probable', start_precision='exact', end_precision='exact', source=NSRC, note_en=NA2, note_zh=NA2z)
d.set_polity(NAJ, enwiki='Second Saudi state', wikidata='Q146862', present_day_codes='SAU;QAT;BHR;ARE', source=W)
rp(NAJ, [P(1824, 1838, 'Turki and Faisal', '图尔基与费萨尔',
           'From the recapture of Riyadh (1824): Turki\'s campaigns in Najd and al-Hasa, his murder by Mishari (1834), Faisal\'s first reign, until the Egyptian invasion (1838).',
           '自复取利雅得（1824年）起：图尔基征纳季德与哈萨，为米沙里所杀（1834年），费萨尔第一次在位，至埃及入侵（1838年）止。'),
         P(1841, 1865, 'Faisal\'s second reign', '费萨尔第二次在位',
           'From Abdullah bin Thunayan\'s rising (1841): Faisal\'s return (1843), Ottoman suzerainty, al-Hasa and al-Qasim, the Bahrain and Qatar tribute (1851), until his death (1865).',
           '自阿卜杜拉·本·苏纳扬起事（1841年）起：费萨尔归来（1843年），奥斯曼宗主，哈萨与卡西姆，巴林与卡塔尔之贡（1851年），至其卒（1865年）止。'),
         P(1865, 1887, 'The war of Faisal\'s sons', '费萨尔诸子之争',
           'From Abdullah bin Faisal\'s accession (1865): the civil war with Saud, the Ottoman occupation of al-Hasa (1871), the Rashidi advance, until the Rashidi capture of Riyadh (1887).',
           '自阿卜杜拉·本·费萨尔即位（1865年）起：与沙特之内战，奥斯曼占哈萨（1871年），拉希德家进逼，至拉希德家取利雅得（1887年）止。')],
   src=NSRC)

# ------------------------------------------------------------------ 1j. Emirate of Jabal Shammar (P00983)
JSRC = 'enwiki'
JS1 = ('The Rashidi emirate of Ha\'il. Starts in 1836, when Abdullah bin Rashid, after a revolt against Muhammad bin Ali of the same Ja\'far lineage of Shammar, took Ha\'il '
       'with the backing of Imam Faisal bin Turki, who confirmed him as emir; the emirate then passed within the house (investiture of a local house, not an outside appointee). '
       'A nominal Saudi vassal until the 1860s, it took al-Qasim, ousted the Saudis from Riyadh (1887, Mulayda 1891) and was the leading power of central Arabia, allied with the '
       'Ottomans. After Rawdat Muhanna (1906) and the family murders it declined. Ends in November 1921, when Ibn Saud took Ha\'il and Muhammad bin Talal surrendered. '
       + T_A[0] + '1836 (Ibn Bishr; the travellers Wallin and Palgrave from 1845).')
JS1z = ('哈伊勒之拉希德家族酋长国。1836年为始：阿卜杜拉·本·拉希德起兵反同出舍迈尔部贾法尔支之穆罕默德·本·阿里，在伊玛目费萨尔·本·图尔基支持下取哈伊勒，费萨尔确认其为埃米尔；此后埃米尔位于本家传承（地方家族受册封，非外派之人）。'
        '至1860年代名义上为沙特藩属，取卡西姆，逐沙特家于利雅得（1887年，1891年穆莱达），为阿拉伯中部之首强，与奥斯曼结盟。拉乌达特穆汉纳之战（1906年）与家族仇杀后衰落。'
        '1921年11月终：伊本·沙特取哈伊勒，穆罕默德·本·塔拉勒投降。' + T_A[1] + '1836年（伊本·比什尔；1845年起之旅行者瓦林与帕尔格雷夫）。')
SPN(SHM, 1, JSRC, JS1, JS1z, start=1836, end=1921, start_precision='exact', end_precision='exact')
d.set_polity(SHM, enwiki='Emirate of Jabal Shammar', wikidata='Q5362837', present_day_codes='SAU;IRQ;JOR', source=W)
rp(SHM, [P(1836, 1869, 'Abdullah and Talal', '阿卜杜拉与塔拉勒',
           'From the seizure of Ha\'il (1836): Abdullah\'s covenant on the succession, Talal\'s Barzan palace and the Iraq trade, the annexation of al-Qasim, until Bandar\'s accession (1869).',
           '自取哈伊勒（1836年）起：阿卜杜拉关于继位之盟约，塔拉勒之巴尔赞宫与伊拉克贸易，并卡西姆，至班达尔即位（1869年）止。'),
         P(1869, 1897, 'Muhammad bin Abdullah', '穆罕默德·本·阿卜杜拉',
           'From Muhammad\'s seizure of the emirate (1869): the conquest of Riyadh (1887), Mulayda (1891), the rule over most of Najd, until his death (1897).',
           '自穆罕默德夺取埃米尔位（1869年）起：征服利雅得（1887年），穆莱达（1891年），统治纳季德大部，至其卒（1897年）止。'),
         P(1897, 1921, 'The Saudi–Rashidi wars', '沙特—拉希德战争',
           'From Abdulaziz bin Mutaib (1897): Ibn Saud\'s recapture of Riyadh (1902), Rawdat Muhanna (1906), the murders of 1906–1910 and the Al Sabhan regency, Jarrab (1915), until the fall of Ha\'il (1921).',
           '自阿卜杜勒阿齐兹·本·穆泰卜（1897年）起：伊本·沙特复取利雅得（1902年），拉乌达特穆汉纳（1906年），1906—1910年之仇杀与萨卜汉家摄政，贾拉卜（1915年），至哈伊勒陷落（1921年）止。')],
   src=JSRC)

# ------------------------------------------------------------------ 2. adds (S184 C215, C220, C239, C219, C229, C234, C235, C237, C241) and the Kathiri split (D4 a)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'YEM', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]
TRU = ('One of the Trucial sheikhdoms of the Arabian coast of the Gulf. The General Maritime Treaty (1820) and the Perpetual Maritime Truce (1853) were limits, not protectorates; '
       'the polity ends in March 1892 with the Exclusive Agreement (I2), as Abu Dhabi (S184 I2). ',
       '海湾阿拉伯海岸特鲁西尔诸酋长国之一。《总海事条约》（1820年）与《永久海上休战》（1853年）为约束，非保护国；1892年3月以《排他协定》终（I2），同阿布扎比（S184 I2）。')

# --- Kathiri State of Seiyun (D4 a, D5 a): the third Kathiri state; P00686 cut to the first
SEISRC = 'enwiki;' + AR + ';' + ZCH
SE1 = ('S184 C215 (S211 D4 a). The Kathiri sultanate of the Al Abdullah branch in Wadi Hadramawt, the third Kathiri state of the arwiki list. Starts c. 1848 (1265 AH), when '
       'Ghalib bin Muhsin drove the Yafa\'i chiefs from Tarim, Seiyun and Taris (R7 F3: it held the towns of the upper wadi and their tribes, and took Shihr in 1866). Seiyun '
       'became its capital (1855/56). The Qu\'aiti took Shihr back (1867) and Mukalla (1881) and held the lower wadi. Ends in 1918, when the Kathiri accepted as binding the '
       'protectorate treaty of 1888 between the Qu\'aiti and Britain and British arbitration of their disputes (enwiki, after the Aden treaties; D5 a). Nominal end: 1967 '
       '(protected state of the Aden Protectorate until South Yemen). ' + T_A[0] + 'c. 1848 (the Aden residency records).')
SE1z = ('S184 C215（S211 D4 a）。哈德拉毛河谷阿卜杜拉支之卡西里苏丹国，阿拉伯文维基列表所称之第三卡西里国。约1848年（伊斯兰历1265年）为始：加利卜·本·穆赫辛逐亚法伊诸首领于塔里姆、赛文与塔里斯'
        '（R7 F3：据上河谷诸城及其部落，1866年取希赫尔）。赛文成为都城（1855/56年）。古阿伊提复取希赫尔（1867年）与穆卡拉（1881年），据下河谷。'
        '1918年终：卡西里接受1888年古阿伊提与英国之保护条约为有约束力，并接受英国仲裁其争端（英文维基，据亚丁条约集；D5 a）。名义终止：1967年（亚丁保护地之受保护国，至南也门）。' + T_A[1] + '约1848年（亚丁驻扎官档案）。')
SEI = add('sei', {'name_en': 'Kathiri State of Seiyun', 'name_zh': '赛文卡西里国', 'enwiki': 'Kathiri', 'wikidata': 'Q1296908', 'present_day_codes': 'YEM',
                  'founder_en': 'Ghalib bin Muhsin', 'founder_zh': '加利卜·本·穆赫辛'},
          [SP(1848, 1918, SEISRC, SE1, SE1z, sp='circa')],
          [P(1848, 1918, 'Ghalib bin Muhsin and his sons', '加利卜·本·穆赫辛及其诸子',
             'From the expulsion of the Yafa\'i (c. 1848): Seiyun the capital, the war for Shihr and Mukalla with the Qu\'aiti (1866–1881), al-Mansur at Seiyun and Muhsin at Tarim, until the 1918 agreement.',
             '自逐亚法伊（约1848年）起：以赛文为都，与古阿伊提争希赫尔与穆卡拉（1866—1881年），曼苏尔据赛文、穆赫辛据塔里姆，至1918年协定止。')],
          SEISRC, TAG[0] + 'S184 C215 (D4 a, D5 a)')
d.move_rulers(['R013862', 'R013863'], SEI, reason='D4 a: the nineteenth-century sultans belong to the Kathiri State of Seiyun', source=W)

KTSRC = 'enwiki;' + AR + ';' + ZCH
KT1 = ('The first Kathiri sultanate of Hadramawt (S211 D4 a: P00686 cut to it; the later state is the Kathiri State of Seiyun). Starts c. 1395, when Badr as-Sahab Bu Tuwairik '
       'established the Kathiri state (enwiki; arwiki dates the state from 1379 and lists the sultans from Ali bin Umar, 1411). Ali bin Umar took Zafar (1414) and the Kathiri '
       'took Shihr (1460s); Badr Abu Tuwairiq (1520–1568) ruled from Zafar to Shabwa, struck coin and used firearms with Ottoman help. Badr bin Umar called in the Zaydi imam '
       'al-Mutawakkil Isma\'il (1650s), and the sultans ruled under Qasimid suzerainty. Ends in 1731 with Ja\'far bin Umar, the last sultan of the first state, after the Yafa\'i '
       'tribesmen brought in by Badr al-Marduf (1705) had taken the towns of the wadi (Freitag). Certainty disputed: the lists disagree before 1520. ' + T_A[0] + 'the fifteenth '
       'century (the Hadrami chronicles; Shanbal).')
KT1z = ('哈德拉毛之第一卡西里苏丹国（S211 D4 a：P00686截为此国；后来之国为赛文卡西里国）。约1395年为始：巴德尔·萨哈卜·布·图瓦伊里克建卡西里国（英文维基；阿拉伯文维基作1379年建国，苏丹列表始于1411年之阿里·本·欧麦尔）。'
        '阿里·本·欧麦尔取佐法尔（1414年），卡西里取希赫尔（1460年代）；巴德尔·阿布·图瓦伊里克（1520—1568年）统治自佐法尔至舍卜沃，铸币，借奥斯曼之助用火器。巴德尔·本·欧麦尔引栽德派伊玛目穆塔瓦基勒·伊斯玛仪（1650年代），'
        '诸苏丹遂处卡西姆国宗主之下。1731年终：以第一国末代苏丹贾法尔·本·欧麦尔为止，此前马尔杜夫之巴德尔所引之亚法伊部众（1705年）已据河谷诸城（弗赖塔格）。确定性存疑：1520年前诸列表不一。' + T_A[1] + '十五世纪（哈德拉毛编年史；尚巴勒）。')
SPN(KTH, 1, KTSRC, KT1, KT1z, start=1395, end=1731, start_precision='circa', end_precision='exact', certainty='disputed')
d.set_polity(KTH, name_en='Kathiri Sultanate', name_zh='卡西里苏丹国', qualifier_en='first state', qualifier_zh='第一国', enwiki='Kathiri', wikidata='Q1296908',
             present_day_codes='YEM;OMN', founder_en='Badr as-Sahab Bu Tuwairik', founder_zh='巴德尔·萨哈卜·布·图瓦伊里克', source=W)
rp(KTH, [P(1395, 1520, 'The founding sultans', '建国诸苏丹',
           'From Badr as-Sahab (c. 1395): Ali bin Umar\'s conquest of Zafar (1414), Shihr (1460s), the rival lines at Shibam and Zafar, the Portuguese on the coast, until Badr Abu Tuwairiq (1520).',
           '自巴德尔·萨哈卜（约1395年）起：阿里·本·欧麦尔取佐法尔（1414年），希赫尔（1460年代），希巴姆与佐法尔之相争诸支，葡萄牙人至沿海，至巴德尔·阿布·图瓦伊里克（1520年）止。'),
         P(1520, 1659, 'Badr Abu Tuwairiq and his heirs', '巴德尔·阿布·图瓦伊里克及其后嗣',
           'From Badr Abu Tuwairiq (1520): the sultanate from Zafar to Shabwa, the Kathiri coinage, Umar bin Badr "the Just" at Shihr, Badr bin Umar\'s appeal to the Zaydi imam, until the Zaydi conquest (1659).',
           '自巴德尔·阿布·图瓦伊里克（1520年）起：自佐法尔至舍卜沃之苏丹国，卡西里钱币，希赫尔之“公正者”欧麦尔·本·巴德尔，巴德尔·本·欧麦尔求助于栽德派伊玛目，至栽德派征服（1659年）止。'),
         P(1659, 1731, 'Under the Zaydi imams', '栽德派伊玛目治下',
           'From the Zaydi conquest of Hadramawt (1659): the sultans under Qasimid suzerainty, Badr al-Marduf\'s Yafa\'i allies (1705), until Ja\'far bin Umar, the last sultan of the first state (1731).',
           '自栽德派征服哈德拉毛（1659年）起：卡西姆国宗主下之诸苏丹，马尔杜夫之巴德尔之亚法伊盟友（1705年），至第一国末代苏丹贾法尔·本·欧麦尔（1731年）止。')],
   src=KTSRC)

# --- Sultanate of Lahej (C220, R7 F3)
LHSRC = 'enwiki'
LH1 = ('S184 C220 (S211). The Abdali sultanate of Lahej in the Aden hinterland. Starts in 1728, when the Abdali chief al-Fadl bin Ali, the Zaydi imam\'s representative at Lahij, '
       'declared himself sultan and took Aden (independent of the imams from 1740; R7 F3: it held the port of Aden and its trade beyond its hinterland). Ends in 1839, when the '
       'British took Aden (January) and Sultan Muhsin bin al-Fadl became a stipendiary under British protection (enwiki: part of the Aden Protectorate from 1839). Nominal end: '
       '1967 (protected state until South Yemen). ' + T_A[0] + '1728 (the Zaydi chronicles; the Company records of Mocha).')
LH1z = ('S184 C220（S211）。亚丁腹地拉赫季之阿卜杜里苏丹国。1728年为始：栽德派伊玛目驻拉赫季之代表、阿卜杜里首领法德勒·本·阿里自称苏丹并取亚丁（1740年起脱离诸伊玛目而独立；R7 F3：据其腹地以外之亚丁港及其贸易）。'
        '1839年终：英国取亚丁（1月），苏丹穆赫辛·本·法德勒受英国保护领津贴（英文维基：1839年起为亚丁保护地之一部）。名义终止：1967年（受保护国，至南也门）。' + T_A[1] + '1728年（栽德派编年史；东印度公司穆哈档案）。')
LAH = add('lah', {'name_en': 'Sultanate of Lahej', 'name_zh': '拉赫季苏丹国', 'enwiki': 'Sultanate of Lahej', 'wikidata': 'Q404774',
                  'founder_en': 'al-Fadl bin Ali al-Abdali', 'founder_zh': '法德勒·本·阿里·阿卜杜里'},
          [SP(1728, 1839, LHSRC, LH1, LH1z)],
          [P(1728, 1791, 'The first Abdali sultans', '初代阿卜杜里诸苏丹',
             'From the declaration of independence and the capture of Aden (1728): full independence (1740), Abd al-Karim and Abd al-Hadi, until al-Fadl II\'s death (1791).',
             '自宣布独立并取亚丁（1728年）起：完全独立（1740年），阿卜杜勒·卡里姆与阿卜杜勒·哈迪，至法德勒二世卒（1791年）止。'),
           P(1791, 1839, 'Ahmad and Muhsin', '艾哈迈德与穆赫辛',
             'From Ahmad bin Abd al-Karim (1791): the British at Aden (1799) and Popham\'s treaty (1802), Muhsin bin al-Fadl, the Deria Dowlut affair, until the British capture of Aden (1839).',
             '自艾哈迈德·本·阿卜杜勒·卡里姆（1791年）起：英军驻亚丁（1799年）与波帕姆之约（1802年），穆赫辛·本·法德勒，“达里亚·道拉特”号事件，至英国取亚丁（1839年）止。')],
          LHSRC, TAG[0] + 'S184 C220')

# --- Qu'aiti State (C239, R7 F3)
QUSRC = 'enwiki'
QU1 = ('S184 C239 (S211). The Yafa\'i Qu\'aiti state of Shibam, Shihr and Mukalla. The sons of Umar bin Awadh al-Qu\'aiti, jemadar in the Nizam of Hyderabad\'s army, took '
       'Shibam from the Kathiri (1858); Abdullah bin Umar held it as jemadar, his brother Awadh (Nawaz Jang) took Shihr from the Kathiri (1867), and they took Mukalla and Burum '
       'from the Kasadi naqib (1881) (R7 F3: a regional power over the coast and the lower wadi). Starts in 1858; ends on 1 May 1888 with the protectorate treaty concluded with '
       'Abdullah and Awadh (I2). Nominal end: 1967 (protected state until South Yemen). ' + T_A[0] + '1858 (the Aden residency and Hyderabad records).')
QU1z = ('S184 C239（S211）。希巴姆、希赫尔与穆卡拉之亚法伊古阿伊提国。海得拉巴尼扎姆军中杰马达尔欧麦尔·本·阿瓦德·古阿伊提之诸子自卡西里取希巴姆（1858年）；阿卜杜拉·本·欧麦尔以杰马达尔身份据之，'
        '其弟阿瓦德（纳瓦兹·姜）自卡西里取希赫尔（1867年），又自卡萨迪之纳基布取穆卡拉与布鲁姆（1881年）（R7 F3：据沿海与下河谷之地区强权）。1858年为始；1888年5月1日终：与阿卜杜拉及阿瓦德立保护条约（I2）。'
        '名义终止：1967年（受保护国，至南也门）。' + T_A[1] + '1858年（亚丁驻扎官与海得拉巴档案）。')
QUA = add('qua', {'name_en': 'Qu\'aiti State', 'name_zh': '古阿伊提国', 'enwiki': 'Qu\'aiti', 'wikidata': 'Q202775',
                  'founder_en': 'Abdullah bin Umar al-Qu\'aiti', 'founder_zh': '阿卜杜拉·本·欧麦尔·古阿伊提'},
          [SP(1858, 1888, QUSRC, QU1, QU1z)],
          [P(1858, 1888, 'The jemadars of Shibam, Shihr and Mukalla', '希巴姆、希赫尔与穆卡拉之杰马达尔',
             'From the seizure of Shibam (1858): Shihr taken (1867), the war with the naqib of Mukalla and the British truces (1876–1880), Mukalla (1881), until the protectorate treaty (1888).',
             '自取希巴姆（1858年）起：取希赫尔（1867年），与穆卡拉纳基布之战及英国调停之休战（1876—1880年），穆卡拉（1881年），至保护条约（1888年）止。')],
          QUSRC, TAG[0] + 'S184 C239')

# --- The Qawasim sheikhdom of Sharjah and Ras al-Khaimah (C219)
QMSRC = 'enwiki;' + LOR
QM1 = ('S184 C219 (S211). The sheikhdom of the Al Qasimi (the Qawasim), seafaring Huwala Arabs of Julfar and Ras al-Khaimah, with Sharjah, Lingeh and Luft on the Persian '
       'shore. ' + TRU[0] + 'Starts c. 1727, when Rashid bin Matar took control of Sharjah and declared the polity independent (enwiki; the Ras al-Khaimah list dates his reign '
       'from the 1740s). A naval power, the Qawasim fought the Omanis and the Company; they acknowledged Saudi suzerainty (c. 1803–1818), when the Saudis set Husayn bin Ali, '
       'a kinsman, over Ras al-Khaimah (investiture). After the British campaigns (1809, 1819) Sultan bin Saqr signed the General Maritime Treaty (1820) and ruled from Sharjah. '
       'Ras al-Khaimah was a separate sheikhdom in 1869–1900 (D7 a). Ends in March 1892 with the Exclusive Agreement signed by Saqr bin Khalid (I2). Nominal end: 1971 '
       '(the protected sheikhdom of Sharjah). ' + T_A[0] + 'c. 1727 (the Dutch and Company reports).')
QM1z = ('S184 C219（S211）。卡西米家族（卡瓦西姆）之酋长国，为朱尔法与哈伊马角之航海哈瓦拉阿拉伯人，兼据沙迦及波斯岸之伦格与卢夫特。' + TRU[1] +
        '约1727年为始：拉希德·本·马塔尔控制沙迦并宣告独立（英文维基；哈伊马角列表作其1740年代始在位）。卡西米为海上强权，与阿曼人及东印度公司交战；奉沙特宗主（约1803—1818年），沙特立其族人侯赛因·本·阿里于哈伊马角（属册封）。'
        '英军征讨（1809、1819年）后，苏尔坦·本·萨格尔签《总海事条约》（1820年），以沙迦为治所。哈伊马角于1869—1900年另为酋长国（D7 a）。1892年3月终：萨格尔·本·哈立德签《排他协定》（I2）。'
        '名义终止：1971年（受保护之沙迦酋长国）。' + T_A[1] + '约1727年（荷兰与东印度公司报告）。')
QSM = add('qsm', {'name_en': 'Qawasim Sheikhdom', 'name_zh': '卡西米酋长国', 'enwiki': 'Emirate of Sharjah', 'wikidata': 'Q188810', 'present_day_codes': 'ARE;IRN',
                  'founder_en': 'Rashid bin Matar Al Qasimi', 'founder_zh': '拉希德·本·马塔尔·卡西米'},
          [SP(1727, 1892, QMSRC, QM1, QM1z, cert='disputed', sp='circa')],
          [P(1727, 1820, 'The Qawasim naval power', '卡西米海上强权',
             'From Rashid bin Matar (c. 1727): Ras al-Khaimah and Sharjah, Lingeh across the Gulf, Saqr bin Rashid, the Saudi suzerainty, the British campaigns (1809, 1819), until the General Maritime Treaty (1820).',
             '自拉希德·本·马塔尔（约1727年）起：哈伊马角与沙迦，海湾对岸之伦格，萨格尔·本·拉希德，沙特宗主，英军征讨（1809、1819年），至《总海事条约》（1820年）止。'),
           P(1820, 1892, 'Sultan bin Saqr and his sons', '苏尔坦·本·萨格尔及其诸子',
             'From the treaty of 1820: Sultan bin Saqr at Sharjah, the Perpetual Truce (1853), Khalid and Salim, the separation of Ras al-Khaimah (1869), Saqr bin Khalid, until the Exclusive Agreement (1892).',
             '自1820年之约起：沙迦之苏尔坦·本·萨格尔，《永久休战》（1853年），哈立德与萨利姆，哈伊马角分离（1869年），萨格尔·本·哈立德，至《排他协定》（1892年）止。')],
          QMSRC, TAG[0] + 'S184 C219')

# --- Ras al-Khaimah 1869–1892 (C219; D7 a)
RKSRC = 'enwiki;' + LOR
RK1 = ('S184 C219 (S211 D7 a). The Qasimi sheikhdom of Ras al-Khaimah under Humaid bin Abdullah, separate from Sharjah. ' + TRU[0] + 'Starts in 1869, when Humaid bin '
       'Abdullah made himself independent of his kinsmen at Sharjah; Lorimer counts the Trucial shaikhs as six in 1892 "through the existence of a separate shaikhdom of '
       'Ras-al-Khaimah", and Humaid signed the Exclusive Agreement himself (8 March 1892). Ends in 1892 (I2). Nominal end: 1900 (on Humaid\'s death Ras al-Khaimah passed back to '
       'Saqr bin Khalid of Sharjah until 1921). ' + T_A[0] + '1869 (the Residency records).')
RK1z = ('S184 C219（S211 D7 a）。胡迈德·本·阿卜杜拉治下之哈伊马角卡西米酋长国，与沙迦分立。' + TRU[1] + '1869年为始：胡迈德·本·阿卜杜拉脱离沙迦之族人而自立；'
        '洛里默称1892年特鲁西尔谢赫“因另有哈伊马角酋长国”而为六人，胡迈德亲签《排他协定》（1892年3月8日）。1892年终（I2）。名义终止：1900年（胡迈德卒，哈伊马角复归沙迦之萨格尔·本·哈立德，至1921年）。'
        + T_A[1] + '1869年（驻扎官档案）。')
RAK = add('rak', {'name_en': 'Sheikhdom of Ras al-Khaimah', 'name_zh': '哈伊马角酋长国', 'enwiki': 'Emirate of Ras Al Khaimah', 'wikidata': 'Q170024', 'present_day_codes': 'ARE',
                  'founder_en': 'Humaid bin Abdullah Al Qasimi', 'founder_zh': '胡迈德·本·阿卜杜拉·卡西米'},
          [SP(1869, 1892, RKSRC, RK1, RK1z)],
          [P(1869, 1892, 'Humaid bin Abdullah', '胡迈德·本·阿卜杜拉',
             'From the separation from Sharjah (1869): Humaid bin Abdullah\'s sheikhdom at Ras al-Khaimah, until the Exclusive Agreement (1892).',
             '自与沙迦分离（1869年）起：胡迈德·本·阿卜杜拉于哈伊马角之酋长国，至《排他协定》（1892年）止。')],
          RKSRC, TAG[0] + 'S184 C219 (D7 a)')

# --- Umm al-Quwain (C229)
UQSRC = 'enwiki'
UQ1 = ('S184 C229 (S211). The sheikhdom of the Al Mualla of the Al Ali at Umm al-Quwain. ' + TRU[0] + 'Starts in 1775, when Majid Al Mualla established it as an independent '
       'sheikhdom (enwiki; the list of rulers dates his son Rashid bin Majid from 1768). Its sheikhs signed the General Maritime Treaty (1820) and the later truces. Ends in 1892 '
       '(Ahmad bin Abdullah signed the Exclusive Agreement, 8 March 1892). Nominal end: 1971. ' + T_A[0] + '1820 (the General Maritime Treaty), within 25 years of the midpoint.')
UQ1z = ('S184 C229（S211）。阿里部穆阿拉家族于乌姆盖万之酋长国。' + TRU[1] + '1775年为始：马吉德·穆阿拉建为独立酋长国（英文维基；统治者列表作其子拉希德·本·马吉德始于1768年）。其谢赫签《总海事条约》（1820年）及其后诸休战约。'
        '1892年终（艾哈迈德·本·阿卜杜拉于1892年3月8日签《排他协定》）。名义终止：1971年。' + T_A[1] + '1820年（《总海事条约》），距中点25年内。')
UAQ = add('uaq', {'name_en': 'Sheikhdom of Umm al-Quwain', 'name_zh': '乌姆盖万酋长国', 'enwiki': 'Emirate of Umm Al Quwain', 'wikidata': 'Q175021', 'present_day_codes': 'ARE',
                  'founder_en': 'Majid Al Mualla', 'founder_zh': '马吉德·穆阿拉'},
          [SP(1775, 1892, UQSRC, UQ1, UQ1z, cert='disputed')],
          [P(1775, 1892, 'The Al Mualla sheikhs', '穆阿拉家诸谢赫',
             'From the founding (1775): Rashid bin Majid, the General Maritime Treaty (1820), Abdullah, Ali and Ahmad bin Abdullah, until the Exclusive Agreement (1892).',
             '自建立（1775年）起：拉希德·本·马吉德，《总海事条约》（1820年），阿卜杜拉、阿里与艾哈迈德·本·阿卜杜拉，至《排他协定》（1892年）止。')],
          UQSRC, TAG[0] + 'S184 C229')

# --- Ajman (C234)
AJSRC = 'enwiki'
AJ1 = ('S184 C234 (S211). The sheikhdom of the Al Nuaimi at Ajman. ' + TRU[0] + 'Starts in 1816, when Rashid bin Humaid Al Nuaimi took Ajman fort (the list of rulers); Ajman '
       'signed the General Maritime Treaty (1820) through the Qasimi sheikh and the later truces in its own name. Ends in 1892 (Humaid bin Rashid signed the Exclusive Agreement, '
       '7 March 1892). Nominal end: 1971. ' + T_A[0] + '1820 (the General Maritime Treaty).')
AJ1z = ('S184 C234（S211）。努艾米家族于阿治曼之酋长国。' + TRU[1] + '1816年为始：拉希德·本·胡迈德·努艾米取阿治曼堡（统治者列表）；阿治曼经卡西米谢赫签《总海事条约》（1820年），其后诸休战约以己名签。'
        '1892年终（胡迈德·本·拉希德于1892年3月7日签《排他协定》）。名义终止：1971年。' + T_A[1] + '1820年（《总海事条约》）。')
AJM = add('ajm', {'name_en': 'Sheikhdom of Ajman', 'name_zh': '阿治曼酋长国', 'enwiki': 'Emirate of Ajman', 'wikidata': 'Q159477', 'present_day_codes': 'ARE',
                  'founder_en': 'Rashid bin Humaid Al Nuaimi', 'founder_zh': '拉希德·本·胡迈德·努艾米'},
          [SP(1816, 1892, AJSRC, AJ1, AJ1z)],
          [P(1816, 1892, 'The Al Nuaimi sheikhs', '努艾米家诸谢赫',
             'From Rashid bin Humaid (1816): the treaties of 1820 and 1853, Humaid bin Rashid\'s two reigns, Rashid bin Humaid II, until the Exclusive Agreement (1892).',
             '自拉希德·本·胡迈德（1816年）起：1820与1853年之约，胡迈德·本·拉希德两度在位，拉希德·本·胡迈德二世，至《排他协定》（1892年）止。')],
          AJSRC, TAG[0] + 'S184 C234')

# --- Dubai (C237)
DUSRC = 'enwiki'
DU1 = ('S184 C237 (S211). The sheikhdom of the Al Maktoum of the Al Bu Falasah at Dubai. ' + TRU[0] + 'Starts on 9 July 1833, when some 800 of the Al Bu Falasah seceded '
       'from Abu Dhabi under Obeid bin Said and Maktoum bin Butti and settled at Dubai; Maktoum ruled alone from 1836. The sheikhs signed the Perpetual Maritime Truce (1853). '
       'Ends in 1892 (Rashid bin Maktoum signed the Exclusive Agreement). Nominal end: 1971. ' + T_A[0] + '1833 (the Residency records).')
DU1z = ('S184 C237（S211）。布法拉萨部马克图姆家族于迪拜之酋长国。' + TRU[1] + '1833年7月9日为始：布法拉萨部约八百人在奥贝德·本·赛义德与马克图姆·本·布蒂率领下脱离阿布扎比，定居迪拜；1836年起马克图姆独治。'
        '诸谢赫签《永久海上休战》（1853年）。1892年终（拉希德·本·马克图姆签《排他协定》）。名义终止：1971年。' + T_A[1] + '1833年（驻扎官档案）。')
DUB = add('dub', {'name_en': 'Sheikhdom of Dubai', 'name_zh': '迪拜酋长国', 'enwiki': 'Emirate of Dubai', 'wikidata': 'Q613', 'present_day_codes': 'ARE',
                  'founder_en': 'Maktoum bin Butti', 'founder_zh': '马克图姆·本·布蒂'},
          [SP(1833, 1892, DUSRC, DU1, DU1z)],
          [P(1833, 1892, 'The Al Maktoum sheikhs', '马克图姆家诸谢赫',
             'From the secession from Abu Dhabi (1833): Maktoum bin Butti, the Perpetual Truce (1853), Saeed bin Butti, Hasher bin Maktoum and Rashid bin Maktoum, until the Exclusive Agreement (1892).',
             '自脱离阿布扎比（1833年）起：马克图姆·本·布蒂，《永久休战》（1853年），赛义德·本·布蒂、哈希尔·本·马克图姆与拉希德·本·马克图姆，至《排他协定》（1892年）止。')],
          DUSRC, TAG[0] + 'S184 C237')

# --- Al Aidh emirate of Asir (C235)
ASSRC = 'arwiki'
AS1 = ('S184 C235 (S211). The emirate of the Mughayd clans of the Asir highlands, from Sa\'id bin Muslat and Ali bin Mujaththil to the Al Aidh (arwiki "إمارة آل عائض"). Starts '
       'c. 1823, when Sa\'id bin Muslat al-Mughaydi took the emirate after the fall of the Al Mutahhami and the Egyptian withdrawal; Ali bin Mujaththil (from 1826) and Ayid bin '
       'Mar\'i (from 1834) fought Muhammad Ali\'s armies and the sharif of Mecca, held Abha, Bisha and at times Tihama, Abu Arish and Mocha (1839), and Muhammad bin Ayid took '
       'Hodeidah briefly (1870). Ends in 1872, when the Ottoman expedition of Radif Pasha and Ahmed Muhtar took Asir and Muhammad bin Ayid surrendered and was killed. '
       'Certainty disputed: the dates are the AH years of the arwiki account. ' + T_A[0] + 'c. 1823 (the Egyptian campaign records).')
AS1z = ('S184 C235（S211）。阿西尔高原穆盖伊德诸氏族之酋长国，自赛义德·本·穆斯拉特与阿里·本·穆贾斯勒至阿伊德家族（阿拉伯文维基“阿伊德家族酋长国”）。约1823年为始：穆塔哈米家倒台、埃及撤军后，赛义德·本·穆斯拉特·穆盖伊迪取埃米尔位；'
        '阿里·本·穆贾斯勒（1826年起）与阿伊德·本·马尔伊（1834年起）与穆罕默德·阿里之军及麦加谢里夫交战，据艾卜哈、比沙，时据帖哈麦、阿布阿里什与穆哈（1839年），穆罕默德·本·阿伊德一度取荷台达（1870年）。'
        '1872年终：拉迪夫帕夏与艾哈迈德·穆赫塔尔之奥斯曼远征军取阿西尔，穆罕默德·本·阿伊德投降后被杀。确定性存疑：年代为阿拉伯文维基所记之伊斯兰历年。' + T_A[1] + '约1823年（埃及征战档案）。')
ASR = add('asr', {'name_en': 'Emirate of Asir', 'name_zh': '阿西尔酋长国', 'qualifier_en': 'Al Aidh', 'qualifier_zh': '阿伊德家族', 'present_day_codes': 'SAU;YEM',
                  'founder_en': 'Sa\'id bin Muslat al-Mughaydi', 'founder_zh': '赛义德·本·穆斯拉特·穆盖伊迪'},
          [SP(1823, 1872, ASSRC, AS1, AS1z, cert='disputed', sp='circa')],
          [P(1823, 1857, 'Ali bin Mujaththil and Ayid bin Mar\'i', '阿里·本·穆贾斯勒与阿伊德·本·马尔伊',
             'From Sa\'id bin Muslat (c. 1823): the wars with the Egyptians and the sharifs of Mecca, Ayid bin Mar\'i\'s conquests in Tihama, Bisha and towards Taif, until his death (1857).',
             '自赛义德·本·穆斯拉特（约1823年）起：与埃及人及麦加诸谢里夫之战，阿伊德·本·马尔伊于帖哈麦、比沙及塔伊夫方向之征服，至其卒（1857年）止。'),
           P(1857, 1872, 'Muhammad bin Ayid', '穆罕默德·本·阿伊德',
             'From Muhammad bin Ayid (1857): Abu Arish, the Ottoman campaigns from Sana\'a, Jeddah and the sea, Hodeidah (1870), until the Ottoman conquest (1872).',
             '自穆罕默德·本·阿伊德（1857年）起：阿布阿里什，奥斯曼自萨那、吉达与海上之征讨，荷台达（1870年），至奥斯曼征服（1872年）止。')],
          ASSRC, TAG[0] + 'S184 C235')

# --- Qatar under the Al Thani (C241; D6 a)
QTSRC = 'enwiki;' + QDP + ';' + QDQ + ';' + NAQ
QT1 = ('S184 C241 (S211 D6 a). The sheikhdom of the Al Thani in Qatar. Starts in September 1868, when Muhammad bin Thani signed his agreement with Lewis Pelly after the '
       'Qatari–Bahraini war, the first British recognition of Qatar apart from Bahrain (National Archives: before this Britain viewed Qatar as a Bahraini dependency). His son '
       'Jassim accepted Ottoman sovereignty and a garrison at Doha (1871) and was made qaimmaqam (investiture of the house: the Ottomans did not choose the ruler), defeated the '
       'Ottomans at al-Wajbah (1893) and kept the internal government; the garrison left in 1915. Ends on 3 November 1916 with the Anglo-Qatari treaty signed by Abdullah bin '
       'Jassim (I2; ratified 1918). Nominal end: 1971 (protected state until independence). The State of Qatar (P01238) is not its continuation (D6 a): British officers took '
       'part in the administration from 1949, as in Bahrain (P01235). ' + T_A[0] + '1868 (Pelly\'s papers).')
QT1z = ('S184 C241（S211 D6 a）。卡塔尔之阿勒萨尼家族酋长国。1868年9月为始：卡塔尔—巴林战争后穆罕默德·本·萨尼与刘易斯·佩利立约，英国首次承认卡塔尔与巴林有别（英国国家档案馆：此前英国视卡塔尔为巴林之附属）。'
        '其子贾希姆接受奥斯曼主权与多哈驻军（1871年），受封县长（册封本家：奥斯曼未择立其统治者），于瓦杰巴败奥斯曼军（1893年），保有内政；驻军于1915年撤离。1916年11月3日终：阿卜杜拉·本·贾希姆签英卡条约（I2；1918年批准）。'
        '名义终止：1971年（受保护国，至独立）。卡塔尔国（P01238）不为其延续（D6 a）：1949年起英国官员参与行政，同巴林（P01235）。' + T_A[1] + '1868年（佩利文书）。')
QTR = add('qtr', {'name_en': 'Sheikhdom of Qatar', 'name_zh': '卡塔尔酋长国', 'enwiki': 'House of Thani', 'wikidata': 'Q2502270', 'present_day_codes': 'QAT',
                  'founder_en': 'Muhammad bin Thani', 'founder_zh': '穆罕默德·本·萨尼'},
          [SP(1868, 1916, QTSRC, QT1, QT1z)],
          [P(1868, 1878, 'Muhammad bin Thani', '穆罕默德·本·萨尼',
             'From the agreement with Pelly (1868): Doha and the Qatari tribes, the Ottoman garrison invited by Jassim (1871), until Muhammad bin Thani\'s death (1878).',
             '自与佩利立约（1868年）起：多哈与卡塔尔诸部，贾希姆引入奥斯曼驻军（1871年），至穆罕默德·本·萨尼卒（1878年）止。'),
           P(1878, 1916, 'Jassim and Abdullah', '贾希姆与阿卜杜拉',
             'From Jassim\'s rule (1878): Zubarah (1878), al-Wajbah (1893), the Ottoman kaza and its withdrawal (1915), Abdullah bin Jassim (1913), until the Anglo-Qatari treaty (1916).',
             '自贾希姆主政（1878年）起：祖巴拉（1878年），瓦杰巴（1893年），奥斯曼之县及其撤离（1915年），阿卜杜拉·本·贾希姆（1913年），至英卡条约（1916年）止。')],
          QTSRC, TAG[0] + 'S184 C241 (D6 a)')
ADDS = [SEI, LAH, QUA, QSM, RAK, UAQ, AJM, DUB, ASR, QTR]

# ------------------------------------------------------------------ 2b. names
NAMES = [(DIR, 'historiographic', 'First Saudi State', '第一沙特国', '', '', 'The usual name in historiography (enwiki)', '史学通称（英文维基）'),
         (NAJ, 'historiographic', 'Second Saudi State', '第二沙特国', '', '', 'The usual name in historiography (enwiki)', '史学通称（英文维基）'),
         (SHM, 'alternative', 'Emirate of Ha\'il', '哈伊勒酋长国', '', '', 'After its capital (enwiki)', '以其都城为名（英文维基）'),
         (SHD, 'alternative', 'First Diriyah Emirate', '第一迪里耶酋长国', '', '', 'Arwiki "إمارة الدرعية الأولى"', '阿拉伯文维基“第一迪里耶酋长国”'),
         (QSM, 'alternative', 'Sheikhdom of Sharjah', '沙迦酋长国', '1820', '1892', 'After its seat from 1820', '以其1820年起之驻地为名'),
         (LAH, 'alternative', 'Abdali Sultanate', '阿卜杜里苏丹国', '', '', 'After the ruling house (enwiki)', '以统治家族为名（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED = set()
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA or r['ruler_id'] in ('R013862', 'R013863')}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if e == '' and s != '' and ep != 'floruit':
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
MO, RC, RG, HG = 'monarch', 'rival_claimant', 'regent', 'head_of_government'
X, C_, FL, D_ = 'exact', 'circa', 'floruit', 'disputed'
SUL, EMIR, SHK, IMAM, PM, JEM = 'title.sultan', 'title.emir', 'title.sheikh', 'title.imam', 'title.prime_minister', 'title.jemadar'

# --- Sheikhdom of Diriyah (P00721; arwiki list after Ibn Bishr)
LSH = ('arwiki "قائمة أمراء الدرعية قبل قيام الدولة السعودية الأولى" and enwiki "Sheikhdom of Diriyah"', '阿拉伯文维基“第一沙特国建立前迪里耶诸埃米尔列表”与英文维基“迪里耶谢赫国”')
RR(SHD, LSH, [
    ('R014334', 'Mani\' bin Rabi\'a al-Muraydi', '马尼·本·拉比阿·穆赖迪', 1446, 1454, MO, C_, C_, 'founder of Diriyah (850 AH); d. 858 or 860 AH (1454 or 1456)', '迪里耶建立者（伊斯兰历850年）；卒于伊斯兰历858或860年（1454或1456年）', D_),
    (None, 'Rabi\'a bin Mani\'', '拉比阿·本·马尼', 1454, '', MO, C_, X, 'son of Mani\'; deposed and wounded by his son Musa, fled to Uyaynah', '马尼之子；为其子穆萨所废伤，奔欧耶纳', D_),
    (None, 'Ibrahim bin Musa', '易卜拉欣·本·穆萨', 1573, 1573, MO, FL, FL, 'grandson of Rabi\'a; attested in 981 AH (1573); his father Musa and his son Markhan are undated', '拉比阿之孙；伊斯兰历981年（1573年）见载；其父穆萨与其子马尔汗无纪年'),
    (None, 'Rabi\'a bin Markhan', '拉比阿·本·马尔汗', 1630, 1630, MO, FL, FL, 'attested in 1039 AH (1630), ruling jointly with his brother Muqrin (one over Diriyah, one over Ghusayba)', '伊斯兰历1039年（1630年）见载，与其弟穆克林共治（一治迪里耶，一治古赛巴）', D_),
    (None, 'Muqrin bin Markhan', '穆克林·本·马尔汗', 1630, 1630, MO, FL, FL, 'attested in 1039 AH (1630), co-ruler with his brother Rabi\'a; ancestor of the Al Muqrin', '伊斯兰历1039年（1630年）见载，与其兄拉比阿共治；穆克林家之祖', D_),
    (None, 'Markhan bin Muqrin', '马尔汗·本·穆克林', '', 1653, MO, X, X, 'killed in 1065 AH (1653) by the sons of his uncle Rabi\'a', '伊斯兰历1065年（1653年）为其伯父拉比阿之子所杀'),
    (None, 'Watban bin Rabi\'a', '瓦特班·本·拉比阿', 1653, '', MO, X, X, 'took the emirate in 1065 AH (1653); fled to Zubair or was killed by Muhammad bin Muqrin', '伊斯兰历1065年（1653年）取埃米尔位；或奔祖拜尔，或为穆罕默德·本·穆克林所杀', D_),
    (None, 'Nasir bin Muhammad', '纳西尔·本·穆罕默德', '', 1672, MO, X, X, 'killed in 1084 AH (1672); of the Al Watban or a son of Muhammad bin Muqrin (the sources differ); Muhammad bin Muqrin\'s first reign before him is undated', '伊斯兰历1084年（1672年）被杀；出自瓦特班家抑或为穆罕默德·本·穆克林之子（诸说不一）；其前穆罕默德·本·穆克林之第一次在位无纪年', D_),
    (None, 'Muhammad bin Muqrin', '穆罕默德·本·穆克林', 1672, 1695, MO, X, X, 'second reign (1084–1106 AH); raided Sadus with Harmah (1687); grandfather of Muhammad bin Saud', '第二次在位（伊斯兰历1084—1106年）；与哈尔马人袭苏杜斯（1687年）；穆罕默德·本·沙特之祖父'),
    (None, 'Idris bin Watban', '伊德里斯·本·瓦特班', 1695, 1696, MO, X, C_, 'killed in the year after his accession; the emirate then passed to the Bani Khalid governors (D1 a)', '即位次年被杀；埃米尔位遂归巴尼哈立德之总督（D1 a）'),
    (None, 'Musa bin Rabi\'a bin Watban', '穆萨·本·拉比阿·本·瓦特班', 1709, 1720, MO, X, X, 'restored the house after the killing of Abdullah al-Qabas (1121 AH); deposed by the people of Diriyah, d. at Uyaynah 1727', '阿卜杜拉·加巴斯被杀后复其家（伊斯兰历1121年）；为迪里耶人所废，1727年卒于欧耶纳'),
    ('R014335', 'Saud bin Muhammad', '沙特·本·穆罕默德', 1720, 1725, MO, X, X, 'Saud I, eponym of the Al Saud; chosen by the people of Diriyah (arwiki 1132–1137 AH, 1719/20–1724/25)', '沙特一世，沙特家族之名祖；为迪里耶人所推（阿拉伯文维基伊斯兰历1132—1137年）'),
    ('R014336', 'Zayd bin Markhan', '宰德·本·马尔汗', 1725, 1727, MO, X, X, 'of the Al Watban; deposed by Muqrin bin Muhammad and restored (1727), then killed', '瓦特班家；为穆克林·本·穆罕默德所废，复位（1727年）后被杀'),
    (None, 'Muqrin bin Muhammad', '穆克林·本·穆罕默德', 1727, 1727, MO, X, X, 'seized the emirate from Zayd and was killed by Muhammad bin Saud and Muqrin bin Abdullah (1139 AH)', '自宰德夺埃米尔位，为穆罕默德·本·沙特与穆克林·本·阿卜杜拉所杀（伊斯兰历1139年）', D_),
    ('R014337', 'Muhammad bin Saud', '穆罕默德·本·沙特', 1727, 1744, MO, X, X, 'emir of Diriyah from 1727 (1139 AH) until the pact of 1744; continues in P00881', '1727年（伊斯兰历1139年）起为迪里耶埃米尔，至1744年立约；续见P00881')],
   SHSRC, title=EMIR)

# --- Qasimid State (P00813)
LQA = ('enwiki "Imams of Yemen" (list) and "Qasimid State"', '英文维基“也门伊玛目”（列表）与“卡西姆国”')
RR(QAS, LQA, [
    ('R015650', 'al-Mansur al-Qasim', '曼苏尔·卡西姆', 1597, 1620, MO, X, X, 'al-Qasim bin Muhammad; proclaimed the imamate in September 1597', '卡西姆·本·穆罕默德；1597年9月宣布伊玛目位'),
    ('R015651', 'al-Mu\'ayyad Muhammad', '穆艾亚德·穆罕默德', 1620, 1644, MO, X, X, 'son; took Sana\'a (1628) and Zabid (1634), expelled the Ottomans (1636)', '其子；取萨那（1628年）与宰比德（1634年），逐奥斯曼人（1636年）'),
    ('R015652', 'al-Mutawakkil Isma\'il', '穆塔瓦基勒·伊斯玛仪', 1644, 1676, MO, X, X, 'brother; ruled from Asir to Zafar', '其弟；统治自阿西尔至佐法尔之地'),
    ('R015653', 'al-Mahdi Ahmad', '马赫迪·艾哈迈德', 1676, 1681, MO, X, X, 'nephew; the Mawza exile (1679)', '其侄；毛扎流放（1679年）'),
    ('R015654', 'al-Mu\'ayyad Muhammad II', '穆艾亚德·穆罕默德二世', 1681, 1686, MO, X, X, 'son of al-Mutawakkil Isma\'il; seven contenders followed his death', '穆塔瓦基勒·伊斯玛仪之子；其卒后七人争位'),
    ('R015655', 'al-Mahdi Muhammad', '马赫迪·穆罕默德', 1687, 1718, MO, X, X, 'son of al-Mahdi Ahmad, Sahib al-Mawahib; gained power after a violent struggle (1687–1689)', '马赫迪·艾哈迈德之子，“马瓦希卜之主”；经激烈争夺得位（1687—1689年）'),
    (None, 'al-Mansur al-Husayn I', '曼苏尔·侯赛因一世', 1716, 1720, RC, X, X, 'al-Husayn bin al-Qasim, grandson of al-Mu\'ayyad Muhammad I; rival imam', '侯赛因·本·卡西姆，穆艾亚德·穆罕默德一世之孙；对立伊玛目'),
    ('R015656', 'al-Mutawakkil al-Qasim', '穆塔瓦基勒·卡西姆', 1716, 1727, MO, X, X, 'al-Qasim bin al-Hasan, grandson of al-Mahdi Ahmad', '卡西姆·本·哈桑，马赫迪·艾哈迈德之孙'),
    (None, 'an-Nasir Muhammad bin Ishaq', '纳西尔·穆罕默德·本·伊斯哈格', 1723, 1723, RC, X, X, 'grandson of al-Mahdi Ahmad; claimed the imamate in 1723, d. 1754', '马赫迪·艾哈迈德之孙；1723年称伊玛目，卒于1754年'),
    ('R015657', 'al-Mansur al-Husayn II', '曼苏尔·侯赛因二世', 1727, 1748, MO, X, X, 'son of al-Mutawakkil al-Qasim; lost Lahej and Aden', '穆塔瓦基勒·卡西姆之子；失拉赫季与亚丁'),
    ('R015658', 'al-Mahdi Abbas', '马赫迪·阿巴斯', 1748, 1775, MO, X, X, 'son', '其子'),
    ('R015659', 'al-Mansur Ali I', '曼苏尔·阿里一世', 1775, 1809, MO, X, X, 'son', '其子'),
    ('R015660', 'al-Mutawakkil Ahmad', '穆塔瓦基勒·艾哈迈德', 1809, 1816, MO, X, X, 'son', '其子'),
    ('R015661', 'al-Mahdi Abdallah', '马赫迪·阿卜杜拉', 1816, 1835, MO, X, X, 'son', '其子'),
    ('R015662', 'al-Mansur Ali II', '曼苏尔·阿里二世', 1835, 1837, MO, X, X, 'son; first reign (d. 1871)', '其子；第一次在位（卒于1871年）'),
    ('R015663', 'an-Nasir Abdallah', '纳西尔·阿卜杜拉', 1837, 1840, MO, X, X, 'Abdallah bin al-Hasan, great-grandson of al-Mahdi Abbas', '阿卜杜拉·本·哈桑，马赫迪·阿巴斯之曾孙'),
    ('R015664', 'al-Hadi Muhammad', '哈迪·穆罕默德', 1840, 1844, MO, X, X, 'son of al-Mutawakkil Ahmad', '穆塔瓦基勒·艾哈迈德之子'),
    ('R015665', 'al-Mansur Ali II', '曼苏尔·阿里二世', 1844, 1845, MO, X, X, 'second reign', '第二次在位'),
    ('R015666', 'al-Mutawakkil Muhammad', '穆塔瓦基勒·穆罕默德', 1845, 1849, MO, X, X, 'Muhammad bin Yahya, grandson of al-Mansur Ali I; accepted the Ottomans (1849) and was killed', '穆罕默德·本·叶海亚，曼苏尔·阿里一世之孙；接纳奥斯曼人（1849年）后被杀')],
   QSRC, title=IMAM)

# --- Ya'rubids (P00824; D3 a)
LYA = ('enwiki "List of rulers of Oman" (Yarubid table) and "Ya\'rubids"', '英文维基“阿曼统治者列表”（亚鲁比表）与“亚鲁比王朝”')
RR(YAR, LYA, [
    ('R015814', 'Nasir bin Murshid', '纳赛尔·本·穆尔希德', 1624, 1649, MO, X, X, 'elected imam at Rustaq (1624)', '于鲁斯塔格被推为伊玛目（1624年）'),
    ('R015815', 'Sultan bin Saif', '苏丹·本·赛义夫', 1649, 1679, MO, X, X, 'cousin; took Muscat from the Portuguese (January 1650)', '其堂弟；自葡萄牙人取马斯喀特（1650年1月）'),
    ('R015816', 'Bil\'arab bin Sultan', '比拉拉卜·本·苏丹', 1679, 1692, MO, X, X, 'son; builder of Jabrin', '其子；贾布林之建造者'),
    ('R015817', 'Saif bin Sultan', '赛义夫·本·苏丹', 1692, 1711, MO, X, X, 'brother; took Mombasa (1698)', '其弟；取蒙巴萨（1698年）'),
    ('R015818', 'Sultan bin Saif II', '苏丹·本·赛义夫二世', 1711, 1718, MO, X, X, 'son', '其子'),
    ('R015819', 'Saif bin Sultan II', '赛义夫·本·苏丹二世', 1718, 1719, MO, X, X, 'son, a minor; first reign', '其子，年幼；第一次在位'),
    ('R015820', 'Muhanna bin Sultan', '穆汉纳·本·苏丹', 1719, 1720, MO, X, X, 'elected by the ulama; killed', '为学者所推；被杀'),
    ('R015821', 'Saif bin Sultan II', '赛义夫·本·苏丹二世', 1720, 1722, MO, X, X, 'second reign', '第二次在位'),
    ('R015822', 'Ya\'arab bin Bel\'arab', '亚里卜·本·贝拉拉卜', 1722, 1722, MO, X, X, 'regent who took the imamate', '摄政而取伊玛目位'),
    ('R015823', 'Saif bin Sultan II', '赛义夫·本·苏丹二世', 1722, 1724, MO, X, X, 'third reign', '第三次在位'),
    ('R015824', 'Muhammad bin Nasir', '穆罕默德·本·纳赛尔', 1724, 1728, MO, X, X, 'Ghafiri leader, not of the dynasty, elected imam (an internal takeover; R2 internal)', '加菲里首领，非本朝之人，被推为伊玛目（内部夺权；R2内部）'),
    ('R015826', 'Saif bin Sultan II', '赛义夫·本·苏丹二世', 1728, 1742, MO, X, X, 'fourth reign, at first on the coast only; called in the Persians (1737)', '第四次在位，初仅据沿海；引波斯人（1737年）'),
    ('R015825', 'Bal\'arab bin Himyar', '贝拉拉卜·本·希姆亚尔', 1728, 1737, RC, X, X, 'imam in the interior against Saif II; first reign', '于内地与赛义夫二世对立之伊玛目；第一次在位'),
    ('R015827', 'Sultan bin Murshid', '苏丹·本·穆尔希德', 1742, 1743, MO, X, X, 'killed fighting the Persians at Sohar (1743)', '于苏哈尔与波斯人交战时被杀'),
    (None, 'Bal\'arab bin Himyar', '贝拉拉卜·本·希姆亚尔', 1743, 1749, MO, X, X, 'second reign, in the interior; killed by Ahmad bin Said (1749; D3 a)', '第二次在位，据内地；为艾哈迈德·本·赛义德所杀（1749年；D3 a）')],
   YSRC, title=IMAM)

# --- Emirate of Diriyah (P00881)
LDI = ('enwiki "First Saudi state" and "List of Saudi rulers"', '英文维基“第一沙特国”与“沙特统治者列表”')
RR(DIR, LDI, [
    ('R016385', 'Muhammad bin Saud', '穆罕默德·本·沙特', 1744, 1765, MO, X, X, 'emir and imam from the pact of 1744 (emir of Diriyah since 1727, P00721)', '1744年立约起为埃米尔与伊玛目（1727年起为迪里耶埃米尔，P00721）'),
    ('R016386', 'Abdulaziz bin Muhammad', '阿卜杜勒阿齐兹·本·穆罕默德', 1765, 1803, MO, X, X, 'son; assassinated at Diriyah (1803)', '其子；于迪里耶遇刺（1803年）'),
    ('R016387', 'Saud bin Abdulaziz', '沙特·本·阿卜杜勒阿齐兹', 1803, 1814, MO, X, X, 'son; took Mecca and Medina', '其子；取麦加与麦地那'),
    ('R016388', 'Abdullah bin Saud', '阿卜杜拉·本·沙特', 1814, 1818, MO, X, X, 'son; surrendered Diriyah (1818), executed at Istanbul', '其子；献迪里耶（1818年），于伊斯坦布尔被处死')],
   DSRC, title=EMIR)

# --- Omani Empire (P00882)
LOM = ('enwiki "List of rulers of Oman" (sultans table)', '英文维基“阿曼统治者列表”（苏丹表）')
RR(OMA, LOM, [
    ('R016389', 'Ahmad bin Said', '艾哈迈德·本·赛义德', 1744, 1783, MO, X, X, 'ruler on the coast from 1744, elected imam at Rustaq on 10 June 1749; d. 15 December 1783', '1744年起统治沿海，1749年6月10日于鲁斯塔格被推为伊玛目；1783年12月15日卒', '', IMAM),
    ('R016390', 'Said bin Ahmad', '赛义德·本·艾哈迈德', 1783, 1786, MO, X, X, 'son; imam at Rustaq, eclipsed by his son Hamad at Muscat (d. between 1790 and 1821)', '其子；鲁斯塔格之伊玛目，为马斯喀特之子哈马德所掩（卒于1790至1821年间）', '', IMAM),
    ('R016391', 'Hamad bin Said', '哈马德·本·赛义德', 1786, 1792, MO, X, X, 'son; ruled at Muscat as his father\'s wakil; d. 13 March 1792', '其子；以其父之代理人治马斯喀特；1792年3月13日卒', '', ''),
    ('R016392', 'Sultan bin Ahmad', '苏丹·本·艾哈迈德', 1792, 1804, MO, X, X, 'son of Ahmad, styled sayyid like his successors; took Muscat (18 March 1792); killed 17 November 1804', '艾哈迈德之子，与其后继者同称赛义德（尊号）；取马斯喀特（1792年3月18日）；1804年11月17日被杀', '', ''),
    ('R016393', 'Salim bin Sultan', '萨利姆·本·苏丹', 1804, 1806, MO, X, X, 'son; co-ruler with his brother Said (to 14 September 1806)', '其子；与其弟赛义德共治（至1806年9月14日）', '', ''),
    ('R016394', 'Badr bin Saif', '巴德尔·本·赛义夫', 1804, 1806, RG, X, X, 'cousin, regent for the young sons of Sultan; killed by Said (1806)', '其堂亲，为苏丹之幼子摄政；为赛义德所杀（1806年）', '', 'title.regent_shezheng'),
    ('R016395', 'Said bin Sultan', '赛义德·本·苏丹', 1804, 1856, MO, X, X, 'son of Sultan (from 20 November 1804; sole ruler from 1806); moved his court to Zanzibar (1840); d. 19 October 1856', '苏丹之子（1804年11月20日起；1806年起独治）；移宫桑给巴尔（1840年）；1856年10月19日卒', '', '')],
   OSRC, title=SUL)

# --- Kuwait (P00888)
LKU = ('enwiki "Emir of Kuwait" and "Prime Minister of Kuwait" (tables)', '英文维基“科威特埃米尔”与“科威特首相”（表）')
RR(KUW, LKU, [
    ('R016435', 'Sabah I bin Jaber', '萨巴赫一世·本·贾比尔', 1752, 1762, MO, C_, X, 'chosen by the Utub settlers (official Kuwaiti sources)', '为乌特布移民所推（科威特官方说法）', '', SHK),
    ('R016436', 'Abdullah I Al-Sabah', '阿卜杜拉一世·萨巴赫', 1762, 1814, MO, X, X, 'youngest son of Sabah I; d. 3 May 1814', '萨巴赫一世之幼子；1814年5月3日卒', '', SHK),
    ('R016437', 'Jaber I Al-Sabah', '贾比尔一世·萨巴赫', 1814, 1859, MO, X, X, 'eldest son of Abdullah I', '阿卜杜拉一世之长子', '', SHK),
    ('R016438', 'Sabah II Al-Sabah', '萨巴赫二世·萨巴赫', 1859, 1866, MO, X, X, 'eldest son of Jaber I; d. November 1866', '贾比尔一世之长子；1866年11月卒', '', SHK),
    ('R016439', 'Abdullah II Al-Sabah', '阿卜杜拉二世·萨巴赫', 1866, 1892, MO, X, X, 'eldest son of Sabah II; Ottoman qaimmaqam from 1871 (nominal)', '萨巴赫二世之长子；1871年起为奥斯曼县长（名义）', '', SHK),
    ('R016440', 'Muhammad bin Sabah Al-Sabah', '穆罕默德·本·萨巴赫', 1892, 1896, MO, X, X, 'second son of Sabah II; killed by his brother Mubarak', '萨巴赫二世次子；为其弟穆巴拉克所杀', '', SHK),
    ('R016441', 'Mubarak Al-Sabah', '穆巴拉克·萨巴赫', 1896, 1899, MO, X, X, 'the Great, son of Sabah II (from 18 May 1896); ruled until 1915 under British protection', '“大穆巴拉克”，萨巴赫二世之子（1896年5月18日起）；英国保护下统治至1915年', '', SHK),
    ('R021601', 'Abdullah Al-Salim Al-Sabah', '阿卜杜拉·萨利姆·萨巴赫', 1961, 1965, MO, X, X, 'Abdullah III, ruler since 1950; emir at independence (19 June 1961); d. 24 November 1965', '阿卜杜拉三世，1950年起为统治者；独立时为埃米尔（1961年6月19日）；1965年11月24日卒'),
    ('R021602', 'Abdullah Al-Salim Al-Sabah', '阿卜杜拉·萨利姆·萨巴赫', 1962, 1963, HG, X, X, 'prime minister 17 January 1962 – 26 January 1963', '首相，1962年1月17日—1963年1月26日', '', PM),
    ('R021603', 'Sabah Al-Salim Al-Sabah', '萨巴赫·萨利姆·萨巴赫', 1963, 1965, HG, X, X, 'prime minister 2 February 1963 – 27 November 1965', '首相，1963年2月2日—1965年11月27日', '', PM),
    ('R021604', 'Sabah Al-Salim Al-Sabah', '萨巴赫·萨利姆·萨巴赫', 1965, 1977, MO, X, X, 'Sabah III; d. 31 December 1977', '萨巴赫三世；1977年12月31日卒'),
    ('R021605', 'Jaber Al-Ahmad Al-Jaber Al-Sabah', '贾比尔·艾哈迈德·萨巴赫', 1965, 1978, HG, X, X, 'prime minister 27 November 1965 – 8 February 1978', '首相，1965年11月27日—1978年2月8日', '', PM),
    ('R021606', 'Jaber Al-Ahmad Al-Jaber Al-Sabah', '贾比尔·艾哈迈德·萨巴赫', 1977, 2006, MO, X, X, 'Jaber III (from 31 December 1977); d. 15 January 2006', '贾比尔三世（1977年12月31日起）；2006年1月15日卒'),
    ('R021607', 'Saad Al-Abdullah Al-Salim Al-Sabah (Saad Al-Salim Al-Sabah)', '萨阿德·阿卜杜拉·萨利姆·萨巴赫（萨阿德·萨利姆·萨巴赫）', 1978, 2003, HG, X, X, 'prime minister 8 February 1978 – 13 July 2003', '首相，1978年2月8日—2003年7月13日', '', PM),
    ('R021608', 'Sabah Al-Ahmad Al-Jaber Al-Sabah', '萨巴赫·艾哈迈德·萨巴赫', 2003, 2006, HG, X, X, 'prime minister 13 July 2003 – 30 January 2006', '首相，2003年7月13日—2006年1月30日', '', PM),
    ('R021609', 'Saad Al-Salim Al-Sabah', '萨阿德·萨利姆·萨巴赫', 2006, 2006, MO, X, X, 'Saad I, 15–24 January 2006; removed by the National Assembly on health grounds', '萨阿德一世，2006年1月15—24日；因健康原因为国民议会所罢'),
    ('R021610', 'Nasser Mohammed Al-Ahmed Al-Sabah', '纳赛尔·穆罕默德·萨巴赫', 2006, 2011, HG, X, X, 'prime minister 7 February 2006 – 28 November 2011', '首相，2006年2月7日—2011年11月28日', '', PM),
    ('R021611', 'Sabah Al-Ahmad Al-Jaber Al-Sabah', '萨巴赫·艾哈迈德·萨巴赫', 2006, 2020, MO, X, X, 'Sabah IV (from 29 January 2006); d. 29 September 2020', '萨巴赫四世（2006年1月29日起）；2020年9月29日卒'),
    ('R021612', 'Jaber Al-Mubarak Al-Hamad Al-Sabah', '贾比尔·穆巴拉克·萨巴赫', 2011, 2019, HG, X, X, 'prime minister 30 November 2011 – 19 November 2019', '首相，2011年11月30日—2019年11月19日', '', PM),
    ('R021613', 'Sabah Al-Khalid Al-Hamad Al-Sabah', '萨巴赫·哈立德·萨巴赫', 2019, 2022, HG, X, X, 'prime minister 19 November 2019 – 24 July 2022', '首相，2019年11月19日—2022年7月24日', '', PM),
    ('R021614', 'Nawaf Al-Ahmad Al-Jaber Al-Sabah', '纳瓦夫·艾哈迈德·萨巴赫', 2020, 2023, MO, X, X, 'Nawaf I; d. 16 December 2023', '纳瓦夫一世；2023年12月16日卒'),
    ('R021615', 'Ahmad Nawaf Al-Ahmad Al-Sabah', '艾哈迈德·纳瓦夫·萨巴赫', 2022, 2024, HG, X, X, 'prime minister 24 July 2022 – 17 January 2024', '首相，2022年7月24日—2024年1月17日', '', PM),
    ('R021616', 'Mishal Al-Ahmad Al-Jaber Al-Sabah', '米沙尔·艾哈迈德·萨巴赫', 2023, '', MO, X, X, 'Mishal I, from 16 December 2023', '米沙尔一世，2023年12月16日起'),
    ('R021617', 'Mohammad Sabah Al-Salem Al-Sabah', '穆罕默德·萨巴赫·萨利姆·萨巴赫', 2024, 2024, HG, X, X, 'prime minister 17 January – 15 May 2024', '首相，2024年1月17日—5月15日', '', PM),
    ('R021618', 'Ahmad Al-Abdullah Al-Sabah', '艾哈迈德·阿卜杜拉·萨巴赫', 2024, '', HG, X, X, 'prime minister from 15 May 2024', '首相，2024年5月15日起', '', PM)],
   KSRC, title=EMIR)

# --- Abu Dhabi (P00889)
LAB = ('enwiki "List of rulers of individual Emirates of the United Arab Emirates" (Abu Dhabi table)', '英文维基“阿联酋各酋长国统治者列表”（阿布扎比表）')
RR(ABD, LAB, [
    ('R016442', 'Dhiyab bin Isa Al Nahyan', '迪亚卜·本·伊萨·阿勒纳哈扬', 1761, 1793, MO, C_, X, 'paramount sheikh of the Bani Yas; settled Abu Dhabi island; d. 1793', '巴尼亚斯部大谢赫；迁居阿布扎比岛；卒于1793年'),
    ('R016443', 'Shakhbut bin Dhiyab Al Nahyan', '沙赫布特·本·迪亚卜·阿勒纳哈扬', 1793, 1816, MO, X, X, 'son; made Abu Dhabi his seat; the list also has him ruling jointly with Tahnun from 1818 (his death is given as 1816, contradictorily)', '其子；以阿布扎比为驻地；列表又作其1818年起与塔赫农共治（其卒年作1816年，相互矛盾）', D_),
    ('R016444', 'Muhammad bin Shakhbut Al Nahyan', '穆罕默德·本·沙赫布特·阿勒纳哈扬', 1816, 1818, MO, X, X, 'son; deposed by his brother Tahnun', '其子；为其弟塔赫农所废'),
    ('R016445', 'Tahnun bin Shakhbut Al Nahyan', '塔赫农·本·沙赫布特·阿勒纳哈扬', 1818, 1833, MO, X, X, 'son of Shakhbut, joint with his father from 1818; murdered April 1833', '沙赫布特之子，1818年起与其父共治；1833年4月被杀'),
    ('R023756', 'Khalifa bin Shakhbut', '哈利法·本·沙赫布特', 1833, 1845, MO, X, X, 'joint with his brother Sultan; d. 1845', '与其弟苏尔坦共治；卒于1845年'),
    ('R023757', 'Sultan bin Shakhbut', '苏尔坦·本·沙赫布特', 1833, 1845, MO, X, X, 'co-ruler with his brother Khalifa (to July 1845)', '与其兄哈利法共治（至1845年7月）'),
    ('R023758', 'Isa bin Khalid', '伊萨·本·哈立德', 1845, 1845, MO, X, X, 'al-Falahi, usurper (July–September 1845)', '法拉希家，篡位者（1845年7—9月）', D_),
    ('R023759', 'Dhiyab bin Isa', '迪亚卜·本·伊萨', 1845, 1845, MO, X, X, 'al-Falahi, usurper (September–December 1845)', '法拉希家，篡位者（1845年9—12月）', D_),
    ('R023760', 'Saeed bin Tahnun', '赛义德·本·塔赫农', 1845, 1855, MO, X, X, 'son of Tahnun (from December 1845)', '塔赫农之子（1845年12月起）'),
    ('R023761', 'Zayed bin Khalifa', '扎耶德·本·哈利法', 1855, 1892, MO, X, X, 'Zayed the Great, son of Khalifa; signed the Exclusive Agreement (1892) and ruled until 1909 under British protection', '大扎耶德，哈利法之子；签《排他协定》（1892年），英国保护下统治至1909年')],
   ABSRC, title=SHK)

# --- Bahrain (P01414)
LBH = ('enwiki "King of Bahrain" (list of hakims)', '英文维基“巴林国王”（哈基姆列表）')
RR(BHR, LBH, [
    ('R023762', 'Ahmed bin Muhammad Al Khalifa (Ahmed al-Fateh)', '艾哈迈德·本·穆罕默德·哈利法（征服者艾哈迈德）', 1783, 1795, MO, X, X, 'leader of the conquest of 1783; d. 18 July 1795', '1783年征服之首领；1795年7月18日卒'),
    ('R023763', 'Salman bin Ahmad', '萨勒曼·本·艾哈迈德', 1795, 1825, MO, X, X, 'son; co-ruler with his brother Abdullah', '其子；与其弟阿卜杜拉共治'),
    ('R023764', 'Abdullah bin Ahmad', '阿卜杜拉·本·艾哈迈德', 1795, 1843, MO, X, X, 'son; co-ruler with Salman, then with Khalifa and Muhammad bin Khalifa; ousted (1843)', '其子；先后与萨勒曼、哈利法及穆罕默德·本·哈利法共治；被逐（1843年）'),
    ('R023765', 'Khalifa bin Salman', '哈利法·本·萨勒曼', 1825, 1834, MO, X, X, 'son of Salman; co-ruler with Abdullah', '萨勒曼之子；与阿卜杜拉共治'),
    ('R023766', 'Muhammad bin Khalifa', '穆罕默德·本·哈利法', 1834, 1842, MO, X, X, 'son of Khalifa; first reign, co-ruler with Abdullah', '哈利法之子；第一次在位，与阿卜杜拉共治'),
    (None, 'Muhammad bin Khalifa', '穆罕默德·本·哈利法', 1843, 1868, MO, X, X, 'second reign; fled after Pelly\'s intervention (1868)', '第二次在位；佩利干预后出奔（1868年）'),
    ('R023767', 'Ali bin Khalifa', '阿里·本·哈利法', 1868, 1869, MO, X, X, 'brother; appointed hakim by Pelly (6 September 1868); killed in 1869', '其弟；为佩利立为哈基姆（1868年9月6日）；1869年被杀'),
    (None, 'Muhammad bin Khalifa', '穆罕默德·本·哈利法', 1869, 1869, MO, X, X, 'third reign (1869)', '第三次在位（1869年）', D_),
    ('R023768', 'Muhammad bin Abdullah', '穆罕默德·本·阿卜杜拉', 1869, 1869, MO, X, X, 'September – 1 December 1869; deposed and exiled to India', '1869年9月—12月1日；被废并流放印度'),
    ('R023769', 'Isa bin Ali', '伊萨·本·阿里', 1869, 1880, MO, X, X, 'son of Ali, installed by the British (1 December 1869); ruled until 1923 under British protection', '阿里之子，为英国所立（1869年12月1日）；英国保护下统治至1923年')],
   BHSRC, title=SHK)

# --- Emirate of Najd (P00967)
LNA = ('enwiki "Second Saudi state" and "List of Saudi rulers"', '英文维基“第二沙特国”与“沙特统治者列表”')
RR(NAJ, LNA, [
    ('R017343', 'Turki bin Abdullah', '图尔基·本·阿卜杜拉', 1824, 1834, MO, X, X, 'grandson of Muhammad bin Saud; murdered on the order of Mishari', '穆罕默德·本·沙特之孙；为米沙里所遣人杀害'),
    ('R017344', 'Mishari bin Abdul Rahman', '米沙里·本·阿卜杜勒·拉赫曼', 1834, 1834, MO, X, X, 'distant cousin; besieged in Riyadh and executed by Faisal', '远房堂亲；被围于利雅得，为费萨尔所处死', D_),
    ('R017345', 'Faisal bin Turki', '费萨尔·本·图尔基', 1834, 1838, MO, X, X, 'son of Turki; first reign; taken captive to Egypt (1838)', '图尔基之子；第一次在位；被俘往埃及（1838年）'),
    ('R017347', 'Abdullah bin Thunayan', '阿卜杜拉·本·苏纳扬', 1841, 1843, MO, X, X, 'of the Al Thunayan branch; drove out the Egyptian garrison and Khalid bin Saud; killed by Faisal', '苏纳扬支；逐埃及驻军与哈立德·本·沙特；为费萨尔所杀'),
    ('R017348', 'Faisal bin Turki', '费萨尔·本·图尔基', 1843, 1865, MO, X, X, 'second reign; recognised Ottoman suzerainty and paid tribute', '第二次在位；承认奥斯曼宗主并纳贡'),
    ('R017349', 'Abdullah bin Faisal', '阿卜杜拉·本·费萨尔', 1865, 1871, MO, X, X, 'son; first reign', '其子；第一次在位'),
    ('R017350', 'Saud bin Faisal', '沙特·本·费萨尔', 1871, 1871, MO, X, X, 'brother; first reign', '其弟；第一次在位'),
    ('R017351', 'Abdullah bin Faisal', '阿卜杜拉·本·费萨尔', 1871, 1873, MO, X, X, 'second reign', '第二次在位'),
    ('R017352', 'Saud bin Faisal', '沙特·本·费萨尔', 1873, 1875, MO, X, X, 'second reign; d. 1875', '第二次在位；卒于1875年'),
    ('R017353', 'Abdul Rahman bin Faisal', '阿卜杜勒·拉赫曼·本·费萨尔', 1875, 1876, MO, X, X, 'brother; first reign', '其弟；第一次在位'),
    ('R017354', 'Abdullah bin Faisal', '阿卜杜拉·本·费萨尔', 1876, 1887, MO, X, X, 'third reign, until the Rashidi capture of Riyadh; governed Riyadh for the Rashidis in 1889', '第三次在位，至拉希德家取利雅得；1889年为拉希德家治利雅得')],
   NSRC, title=EMIR)

# --- Jabal Shammar (P00983): enwiki "House of Rashid" (emirs list); the 1906–1910 dates differ from the legacy list
LJS = ('enwiki "House of Rashid" (list of emirs) and "Emirate of Jabal Shammar"', '英文维基“拉希德家族”（埃米尔列表）与“舍迈尔山酋长国”')
RR(SHM, LJS, [
    ('R017775', 'Abdullah bin Ali Al Rashid', '阿卜杜拉·本·阿里·拉希德', 1836, 1848, MO, X, X, 'took Ha\'il from Muhammad bin Ali al-Ja\'far with Imam Faisal\'s backing; fixed the succession in his line by a covenant with his brother Ubayd', '在伊玛目费萨尔支持下自穆罕默德·本·阿里·贾法尔取哈伊勒；与其弟乌拜德立约定继位于其一系'),
    ('R017776', 'Talal bin Abdullah Al Rashid', '塔拉勒·本·阿卜杜拉·拉希德', 1848, 1868, MO, X, X, 'son; completed the Barzan palace, annexed al-Qasim', '其子；建成巴尔赞宫，并卡西姆'),
    ('R017777', 'Mutaib bin Abdullah Al Rashid', '穆泰卜·本·阿卜杜拉·拉希德', 1868, 1869, MO, X, X, 'brother; shot by his nephews Bandar and Badr', '其弟；为其侄班达尔与巴德尔所射杀'),
    ('R017778', 'Bandar bin Talal Al Rashid', '班达尔·本·塔拉勒·拉希德', 1869, 1869, MO, X, X, 'son of Talal; killed by his uncle Muhammad', '塔拉勒之子；为其叔穆罕默德所杀'),
    ('R017779', 'Muhammad bin Abdullah Al Rashid', '穆罕默德·本·阿卜杜拉·拉希德', 1869, 1897, MO, X, X, 'son of Abdullah; took Riyadh (1887), won at Mulayda (1891); d. 1897', '阿卜杜拉之子；取利雅得（1887年），胜于穆莱达（1891年）；卒于1897年'),
    ('R017780', 'Abdulaziz bin Mutaib Al Rashid', '阿卜杜勒阿齐兹·本·穆泰卜·拉希德', 1897, 1906, MO, X, X, 'son of Mutaib; killed at Rawdat Muhanna (1906)', '穆泰卜之子；死于拉乌达特穆汉纳（1906年）'),
    ('R017781', 'Mutaib bin Abdulaziz Al Rashid', '穆泰卜·本·阿卜杜勒阿齐兹·拉希德', 1906, 1907, MO, X, X, 'son; killed by Sultan bin Hammud (the legacy list: 1906)', '其子；为苏尔坦·本·哈穆德所杀（旧列表：1906年）', D_),
    ('R017782', 'Sultan bin Hammud Al Rashid', '苏尔坦·本·哈穆德·拉希德', 1907, 1908, MO, X, X, 'grandson of Ubayd; killed by his brothers', '乌拜德之孙；为其兄弟所杀', D_),
    ('R017783', 'Saud bin Hammud Al Rashid', '沙特·本·哈穆德·拉希德', 1908, 1910, MO, X, X, 'grandson of Ubayd; killed by the maternal kin of Saud bin Abdulaziz (the legacy list: 1908)', '乌拜德之孙；为沙特·本·阿卜杜勒阿齐兹之母族所杀（旧列表：1908年）', D_),
    ('R017784', 'Saud bin Abdulaziz Al Rashid', '沙特·本·阿卜杜勒阿齐兹·拉希德', 1910, 1920, MO, X, X, 'made emir aged about ten, the Al Sabhan his regents; assassinated by his cousin Abdullah (1920)', '约十岁立为埃米尔，萨卜汉家摄政；为其堂兄弟阿卜杜拉所刺（1920年）', D_),
    ('R017785', 'Abdullah bin Mutaib Al Rashid', '阿卜杜拉·本·穆泰卜·拉希德', 1920, 1921, MO, X, X, 'son of Mutaib bin Abdulaziz; surrendered to Ibn Saud', '穆泰卜·本·阿卜杜勒阿齐兹之子；向伊本·沙特投降'),
    ('R017786', 'Muhammad bin Talal Al Rashid', '穆罕默德·本·塔拉勒·拉希德', 1921, 1921, MO, X, X, 'grandson of Naif bin Talal; surrendered Ha\'il (November 1921)', '纳伊夫·本·塔拉勒之孙；献哈伊勒（1921年11月）')],
   JSRC, title=EMIR)

# --- Kathiri Sultanate, first state (P00686; D4 a): arwiki list (the first Kathiri state), enwiki for the founder
LKT = ('arwiki "الدولة الكثيرية" (list of sultans) and enwiki "Kathiri"', '阿拉伯文维基“卡西里国”（苏丹列表）与英文维基“卡西里”')
RR(KTH, LKT, [
    ('R013861', 'Badr as-Sahab Bu Tuwairik', '巴德尔·萨哈卜·布·图瓦伊里克', 1395, 1430, MO, C_, C_, 'founder (enwiki: 1395 – c. 1430; Chiefa Coins the same); arwiki begins its list with Ali bin Umar (1411)', '建立者（英文维基：1395—约1430年；Chiefa Coins同）；阿拉伯文维基列表始于阿里·本·欧麦尔（1411年）', D_),
    (None, 'Ali bin Umar', '阿里·本·欧麦尔', 1411, 1422, MO, X, X, 'took Zafar (1414); ruled from Zafar to Shabwa', '取佐法尔（1414年）；统治自佐法尔至舍卜沃', D_),
    (None, 'Abdullah bin Ali', '阿卜杜拉·本·阿里', 1422, 1446, MO, X, X, 'son', '其子', D_),
    (None, 'Muhammad bin Abdullah', '穆罕默德·本·阿卜杜拉', 1446, 1451, MO, X, X, 'son', '其子', D_),
    (None, 'Badr bin Abdullah', '巴德尔·本·阿卜杜拉', 1451, 1489, MO, X, X, 'son of Abdullah bin Ali, lord of Zafar and Shibam', '阿卜杜拉·本·阿里之子，佐法尔与希巴姆之主', D_),
    (None, 'Badr bin Muhammad', '巴德尔·本·穆罕默德', 1451, 1509, RC, X, X, 'sultan of Shibam only, earlier governor of Shihr for the lord of Aden', '仅为希巴姆之苏丹，先为亚丁之主之希赫尔总督', D_),
    (None, 'Ja\'far bin Abdullah', '贾法尔·本·阿卜杜拉', 1489, 1498, MO, X, X, 'brother of Badr bin Abdullah (Chiefa Coins: fl. c. 1493)', '巴德尔·本·阿卜杜拉之弟（Chiefa Coins：约1493年见载）'),
    (None, 'Abdullah bin Ja\'far', '阿卜杜拉·本·贾法尔', 1498, 1504, MO, X, X, 'son; sultan at Shihr, resisted the Portuguese', '其子；希赫尔之苏丹，抵抗葡萄牙人'),
    (None, 'Muhammad bin Abdullah bin Ja\'far', '穆罕默德·本·阿卜杜拉·本·贾法尔', 1504, 1520, MO, X, X, 'son; sultan at Shihr', '其子；希赫尔之苏丹'),
    (None, 'Badr Abu Tuwairiq', '巴德尔·阿布·图瓦伊里克', 1520, 1568, MO, X, X, 'Badr bin Abdullah bin Ja\'far; ruled from Zafar to Shabwa, struck the Kathiri coinage; confined by his son (1568)', '巴德尔·本·阿卜杜拉·本·贾法尔；统治自佐法尔至舍卜沃，铸卡西里钱币；为其子所禁（1568年）'),
    (None, 'Ali bin Umar bin Ja\'far', '阿里·本·欧麦尔·本·贾法尔', 1533, 1573, RC, X, X, 'sultan of Shibam, a rival cousin', '希巴姆之苏丹，与其相争之堂亲', D_),
    (None, 'Abdullah bin Badr', '阿卜杜拉·本·巴德尔', 1568, 1576, MO, X, X, 'son of Badr Abu Tuwairiq; confined his father', '巴德尔·阿布·图瓦伊里克之子；禁其父'),
    (None, 'Ja\'far bin Abdullah bin Badr', '贾法尔·本·阿卜杜拉·本·巴德尔', 1577, 1582, MO, X, X, 'son; killed', '其子；被杀'),
    (None, 'Umar bin Badr', '欧麦尔·本·巴德尔', 1582, 1612, MO, X, X, 'son of Badr Abu Tuwairiq, "the Just", resident at Shihr', '巴德尔·阿布·图瓦伊里克之子，“公正者”，驻希赫尔'),
    (None, 'Abdullah bin Umar', '阿卜杜拉·本·欧麦尔', 1612, 1615, MO, X, X, 'son; abdicated and went to Mecca', '其子；退位赴麦加'),
    (None, 'Badr bin Umar', '巴德尔·本·欧麦尔', 1615, 1663, MO, X, X, 'brother; called in the Zaydi imam al-Mutawakkil Isma\'il', '其弟；引栽德派伊玛目穆塔瓦基勒·伊斯玛仪'),
    (None, 'Ali bin Abdullah bin Umar', '阿里·本·阿卜杜拉·本·欧麦尔', 1663, 1663, MO, X, X, 'ancestor of the later Kathiri branches', '后世卡西里诸支之祖', D_),
    (None, 'Muhammad al-Marduf bin Badr', '穆罕默德·马尔杜夫·本·巴德尔', 1663, 1669, MO, X, X, 'son of Badr bin Umar', '巴德尔·本·欧麦尔之子'),
    (None, 'Isa bin Badr', '伊萨·本·巴德尔', 1669, 1670, MO, X, X, 'brother', '其弟'),
    (None, 'Ali bin Badr', '阿里·本·巴德尔', 1670, 1695, MO, X, X, 'brother', '其弟'),
    (None, 'Badr bin Muhammad al-Marduf', '巴德尔·本·穆罕默德·马尔杜夫', 1695, 1703, MO, X, X, 'nephew; brought Yafa\'i allies into Hadramawt (1705, al-Bab review of Hartwig)', '其侄；引亚法伊盟友入哈德拉毛（1705年，al-Bab书评）', D_),
    (None, 'Isa bin Badr bin Ali', '伊萨·本·巴德尔·本·阿里', 1703, 1704, MO, X, X, '', ''),
    (None, 'Umar bin Ja\'far', '欧麦尔·本·贾法尔', 1704, 1708, MO, X, X, 'rebuilt the Seiyun palace (1125 AH)', '重建赛文宫（伊斯兰历1125年）'),
    (None, 'Ali bin Ja\'far', '阿里·本·贾法尔', 1708, 1714, MO, X, X, 'brother', '其弟'),
    (None, 'Ja\'far bin Umar', '贾法尔·本·欧麦尔', 1714, 1731, MO, X, X, 'the last sultan of the first Kathiri state', '第一卡西里国之末代苏丹')],
   KTSRC, title=SUL)

# --- Kathiri State of Seiyun (D4 a, D5 a): the legacy rows moved from P00686
LSE = ('arwiki "الدولة الكثيرية" (the third state) and enwiki "Kathiri" (list from 1865)', '阿拉伯文维基“卡西里国”（第三国）与英文维基“卡西里”（1865年起之列表）')
RR(SEI, LSE, [
    ('R013862', 'Ghalib bin Muhsin', '加利卜·本·穆赫辛', 1848, 1870, MO, C_, X, 'expelled the Yafa\'i from Tarim and Seiyun (1265 AH); took Shihr (1866) and lost it (1867); enwiki lists him from 1865', '逐亚法伊于塔里姆与赛文（伊斯兰历1265年）；取希赫尔（1866年），翌年失之（1867年）；英文维基作1865年起', D_),
    ('R013863', 'al-Mansur bin Ghalib', '曼苏尔·本·加利卜', 1870, 1918, MO, X, X, 'son, sultan at Seiyun; ruled until his death at Mecca (May 1929)', '其子，赛文之苏丹；统治至其卒于麦加（1929年5月）'),
    (None, 'Muhsin bin Ghalib', '穆赫辛·本·加利卜', 1870, 1918, MO, X, X, 'brother, sultan at Tarim (to 1922)', '其兄弟，塔里姆之苏丹（至1922年）', D_)],
   SEISRC, title=SUL)
assert {r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED} == set(), \
    ('unchecked legacy ruler rows left', sorted(r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED))

# --- Lahej
LLH = ('enwiki "Sultanate of Lahej" (list of Abdali sultans)', '英文维基“拉赫季苏丹国”（阿卜杜里苏丹列表）')
RR(LAH, LLH, [
    (None, 'al-Fadl I bin Ali al-Abdali', '法德勒一世·本·阿里·阿卜杜里', 1728, 1742, MO, X, X, 'al-Sallami; declared himself sultan and took Aden', '萨拉米；自称苏丹并取亚丁'),
    (None, 'Abd al-Karim I bin al-Fadl', '阿卜杜勒·卡里姆一世·本·法德勒', 1742, 1753, MO, X, X, 'son', '其子'),
    (None, 'Abd al-Hadi bin Abd al-Karim', '阿卜杜勒·哈迪·本·阿卜杜勒·卡里姆', 1753, 1775, MO, X, X, 'son', '其子'),
    (None, 'al-Fadl II bin Abd al-Karim', '法德勒二世·本·阿卜杜勒·卡里姆', 1775, 1791, MO, X, X, 'brother', '其弟'),
    (None, 'Ahmad I bin Abd al-Karim', '艾哈迈德一世·本·阿卜杜勒·卡里姆', 1791, 1827, MO, X, X, 'brother; received the British at Aden (1799) and signed Popham\'s treaty (1802)', '其弟；接待驻亚丁英军（1799年），签波帕姆之约（1802年）'),
    (None, 'Muhsin bin al-Fadl', '穆赫辛·本·法德勒', 1827, 1839, MO, X, X, 'nephew; lost Aden (January 1839); first reign to November 1839, later reigns under British protection', '其侄；失亚丁（1839年1月）；第一次在位至1839年11月，其后各次在位处英国保护之下')],
   LHSRC, title=SUL)
# --- Qu'aiti
LQU = ('enwiki "Qu\'aiti" (history after the Aden treaties)', '英文维基“古阿伊提”（据亚丁条约集之沿革）')
RR(QUA, LQU, [
    (None, 'Abdullah bin Umar al-Qu\'aiti', '阿卜杜拉·本·欧麦尔·古阿伊提', 1858, 1888, MO, C_, X, 'jemadar of Shibam and, from 1867, of Shihr; signed the protectorate treaty (1 May 1888), d. 25 November 1888', '希巴姆及1867年起希赫尔之杰马达尔；签保护条约（1888年5月1日），1888年11月25日卒', D_),
    (None, 'Awadh bin Umar al-Qu\'aiti', '阿瓦德·本·欧麦尔·古阿伊提', 1867, 1888, MO, X, X, 'Sultan Nawaz Jang, brother and co-signatory; took Shihr (April 1867); sultan from 1902, d. 1910', '纳瓦兹·姜苏丹，其弟与共同签约人；取希赫尔（1867年4月）；1902年起称苏丹，卒于1910年')],
   QUSRC, title=JEM)
# --- Qawasim
LQM = ('enwiki "List of rulers of individual Emirates of the United Arab Emirates" (Sharjah and Ras al-Khaimah tables)', '英文维基“阿联酋各酋长国统治者列表”（沙迦与哈伊马角表）')
RR(QSM, LQM, [
    (None, 'Rashid bin Matar Al Qasimi', '拉希德·本·马塔尔·卡西米', 1727, 1777, MO, C_, X, 'the Sharjah table: 1727–1777; the Ras al-Khaimah table: 174x–1777, after Rahma and Matar bin Rahma (undated)', '沙迦表：1727—1777年；哈伊马角表：174x—1777年，前有拉赫马与马塔尔·本·拉赫马（无纪年）', D_),
    (None, 'Saqr bin Rashid Al Qasimi', '萨格尔·本·拉希德·卡西米', 1777, 1803, MO, X, X, 'son', '其子'),
    (None, 'Sultan bin Saqr Al Qasimi', '苏尔坦·本·萨格尔·卡西米', 1803, 1808, MO, X, X, 'son; first rule (to 1808 at Ras al-Khaimah; the Sharjah table runs his first rule to 1840)', '其子；第一次统治（于哈伊马角至1808年；沙迦表作至1840年）', D_),
    (None, 'Husayn bin Ali Al Qasimi', '侯赛因·本·阿里·卡西米', 1808, 1814, MO, X, X, 'acting ruler at Ras al-Khaimah, set up under Saudi suzerainty', '哈伊马角之代理统治者，于沙特宗主下所立', D_, '', 'true'),
    (None, 'Hassan bin Rahma Al Qasimi', '哈桑·本·拉赫马·卡西米', 1814, 1820, MO, X, X, 'acting ruler at Ras al-Khaimah; signed the 1820 treaty as "Sheikh of Hatt and Falna, formerly of Ras al-Khaimah"', '哈伊马角之代理统治者；以“哈特与法勒纳谢赫，前哈伊马角谢赫”名义签1820年之约', D_, '', 'true'),
    (None, 'Sultan bin Saqr Al Qasimi', '苏尔坦·本·萨格尔·卡西米', 1820, 1866, MO, X, X, 'second rule, from Sharjah; claimed "all the Joasmee ports" (1823); his son Saqr usurped briefly (1840)', '第二次统治，治于沙迦；称拥“所有卡西米港口”（1823年）；其子萨格尔一度篡位（1840年）'),
    (None, 'Khalid bin Sultan Al Qasimi', '哈立德·本·苏尔坦·卡西米', 1866, 1868, MO, X, X, 'son; killed 14 April 1868', '其子；1868年4月14日被杀'),
    (None, 'Salim bin Sultan Al Qasimi', '萨利姆·本·苏尔坦·卡西米', 1868, 1883, MO, X, X, 'brother; joint with his brother Ibrahim (1869–1871); deposed March 1883', '其弟；与其弟易卜拉欣共治（1869—1871年）；1883年3月被废'),
    (None, 'Saqr bin Khalid Al Qasimi', '萨格尔·本·哈立德·卡西米', 1883, 1892, MO, X, X, 'son of Khalid; signed the Exclusive Agreement (1892) and ruled until 1914', '哈立德之子；签《排他协定》（1892年），统治至1914年')],
   QMSRC, title=SHK)
R(RAK, None, 'Humaid bin Abdullah Al Qasimi', '胡迈德·本·阿卜杜拉·卡西米', 1869, 1892, SHK, lst=('enwiki "List of rulers of individual Emirates of the United Arab Emirates" (Ras al-Khaimah table)', '英文维基“阿联酋各酋长国统治者列表”（哈伊马角表）'),
  x_en='ruler of Ras al-Khaimah 1869 – August 1900; signed the Exclusive Agreement (8 March 1892)', x_zh='1869年—1900年8月为哈伊马角统治者；签《排他协定》（1892年3月8日）', src=RKSRC)
LUQ = ('enwiki "List of rulers of individual Emirates of the United Arab Emirates" (Umm al-Quwain table)', '英文维基“阿联酋各酋长国统治者列表”（乌姆盖万表）')
RR(UAQ, LUQ, [
    (None, 'Rashid bin Majid Al Mualla', '拉希德·本·马吉德·穆阿拉', 1775, 1820, MO, C_, X, 'the table: 1768–1820; his father Majid founded the sheikhdom in 1775 (enwiki)', '列表：1768—1820年；其父马吉德于1775年建酋长国（英文维基）', D_),
    (None, 'Abdullah bin Rashid Al Mualla', '阿卜杜拉·本·拉希德·穆阿拉', 1820, 1853, MO, X, X, 'son', '其子'),
    (None, 'Ali bin Abdullah Al Mualla', '阿里·本·阿卜杜拉·穆阿拉', 1853, 1873, MO, X, X, 'son', '其子'),
    (None, 'Ahmad bin Abdullah Al Mualla', '艾哈迈德·本·阿卜杜拉·穆阿拉', 1873, 1892, MO, X, X, 'brother; signed the Exclusive Agreement (1892), ruled until 1904', '其弟；签《排他协定》（1892年），统治至1904年')],
   UQSRC, title=SHK)
LAJ = ('enwiki "List of rulers of individual Emirates of the United Arab Emirates" (Ajman table)', '英文维基“阿联酋各酋长国统治者列表”（阿治曼表）')
RR(AJM, LAJ, [
    (None, 'Rashid bin Humaid Al Nuaimi', '拉希德·本·胡迈德·努艾米', 1816, 1838, MO, X, X, 'took Ajman fort (1816)', '取阿治曼堡（1816年）'),
    (None, 'Humaid bin Rashid Al Nuaimi', '胡迈德·本·拉希德·努艾米', 1838, 1841, MO, X, X, 'son; first reign', '其子；第一次在位'),
    (None, 'Abdulaziz bin Rashid Al Nuaimi', '阿卜杜勒阿齐兹·本·拉希德·努艾米', 1841, 1848, MO, X, X, 'brother', '其弟'),
    (None, 'Humaid bin Rashid Al Nuaimi', '胡迈德·本·拉希德·努艾米', 1848, 1864, MO, X, X, 'second reign', '第二次在位'),
    (None, 'Rashid bin Humaid Al Nuaimi II', '拉希德二世·本·胡迈德·努艾米', 1864, 1891, MO, X, X, 'son', '其子'),
    (None, 'Humaid bin Rashid Al Nuaimi II', '胡迈德二世·本·拉希德·努艾米', 1891, 1892, MO, X, X, 'son; signed the Exclusive Agreement (7 March 1892), ruled until 1900', '其子；签《排他协定》（1892年3月7日），统治至1900年')],
   AJSRC, title=SHK)
LDU = ('enwiki "List of rulers of individual Emirates of the United Arab Emirates" (Dubai table)', '英文维基“阿联酋各酋长国统治者列表”（迪拜表）')
RR(DUB, LDU, [
    (None, 'Obeid bin Said bin Rashid', '奥贝德·本·赛义德·本·拉希德', 1833, 1836, MO, X, X, 'joint leader of the secession (9 July 1833); d. 1836', '分离之共同首领（1833年7月9日）；卒于1836年'),
    (None, 'Maktoum bin Butti bin Suhail', '马克图姆·本·布蒂·本·苏海勒', 1833, 1852, MO, X, X, 'joint leader from 9 July 1833, sole ruler from 1836; d. 1852', '1833年7月9日起共同首领，1836年起独治；卒于1852年'),
    (None, 'Saeed bin Butti', '赛义德·本·布蒂', 1852, 1859, MO, X, X, 'brother; d. 1859', '其弟；卒于1859年'),
    (None, 'Hasher bin Maktoum', '哈希尔·本·马克图姆', 1859, 1886, MO, X, X, 'son of Maktoum; d. 22 November 1886', '马克图姆之子；1886年11月22日卒'),
    (None, 'Rashid bin Maktoum', '拉希德·本·马克图姆', 1886, 1892, MO, X, X, 'brother; signed the Exclusive Agreement (1892), d. 7 April 1894', '其弟；签《排他协定》（1892年），1894年4月7日卒')],
   DUSRC, title=SHK)
LAS = ('arwiki "إمارة آل عائض" (list of emirs, AH dates)', '阿拉伯文维基“阿伊德家族酋长国”（埃米尔列表，伊斯兰历）')
RR(ASR, LAS, [
    (None, 'Sa\'id bin Muslat al-Mughaydi', '赛义德·本·穆斯拉特·穆盖伊迪', 1823, 1826, MO, C_, C_, 'founder of the emirate after the fall of the Al Mutahhami (1238–1242 AH)', '穆塔哈米家倒台后之酋长国建立者（伊斯兰历1238—1242年）', D_),
    (None, 'Ali bin Mujaththil al-Mughaydi', '阿里·本·穆贾斯勒·穆盖伊迪', 1826, 1834, MO, C_, X, 'emir of Asir until his death (1249 AH)', '阿西尔埃米尔，至其卒（伊斯兰历1249年）', D_),
    (None, 'Ayid bin Mar\'i al-Mughaydi', '阿伊德·本·马尔伊·穆盖伊迪', 1834, 1857, MO, X, X, 'the effective founder of the Al Aidh line (1249–1273 AH); fought the Egyptians, the sharifs and the Ottomans', '阿伊德一系之实际建立者（伊斯兰历1249—1273年）；与埃及人、诸谢里夫及奥斯曼人交战'),
    (None, 'Muhammad bin Ayid al-Mughaydi', '穆罕默德·本·阿伊德·穆盖伊迪', 1857, 1872, MO, X, X, 'son (1273–1289 AH); took Hodeidah (1870); surrendered to Radif Pasha and was killed (1872)', '其子（伊斯兰历1273—1289年）；取荷台达（1870年）；向拉迪夫帕夏投降后被杀（1872年）')],
   ASSRC, title=EMIR)
LQT = ('enwiki "Mohammed bin Thani", "Jassim bin Mohammed Al Thani" and "House of Thani"', '英文维基“穆罕默德·本·萨尼”“贾希姆·本·穆罕默德·阿勒萨尼”与“萨尼家族”')
RR(QTR, LQT, [
    (None, 'Muhammad bin Thani', '穆罕默德·本·萨尼', 1868, 1878, MO, X, X, 'signed the agreement with Pelly (12 September 1868); d. 18 December 1878, his son Jassim acting for him in his last years', '与佩利立约（1868年9月12日）；1878年12月18日卒，晚年由其子贾希姆代行'),
    (None, 'Jassim bin Muhammad Al Thani', '贾希姆·本·穆罕默德·阿勒萨尼', 1878, 1913, MO, X, X, '"the Founder"; Ottoman qaimmaqam from 1871; won at al-Wajbah (1893); d. 17 July 1913', '“建国者”；1871年起为奥斯曼县长；胜于瓦杰巴（1893年）；1913年7月17日卒'),
    (None, 'Abdullah bin Jassim Al Thani', '阿卜杜拉·本·贾希姆·阿勒萨尼', 1913, 1916, MO, X, X, 'son; signed the Anglo-Qatari treaty (3 November 1916) and ruled until 1949', '其子；签英卡条约（1916年11月3日），统治至1949年')],
   QTSRC, title=SHK)

# ------------------------------------------------------------------ 4. attributes (§7)
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'] or 2026)) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=('' if e == 2026 and not d.spans(pid)[-1]['end'] else e), is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS, THEO, TRIB, CONST = 'gov.mon.absolute', 'gov.theocracy', 'gov.confed.tribal', 'gov.mon.constitutional'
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
AR_L = [('lang.arabic', 'Arabic', '阿拉伯语')]
WAH = ('rel.sunni_islam', 'Sunni Islam (Hanbali) in the Wahhabi reform preached by Muhammad ibn Abd al-Wahhab', '穆罕默德·本·阿卜杜勒·瓦哈卜所倡瓦哈比改革下之逊尼派伊斯兰教（罕百里派）')
SUNM = ('rel.sunni_islam', 'Sunni Islam (Maliki and Hanbali) of the ruling house', '统治家族所奉之逊尼派伊斯兰教（马立克派与罕百里派）')
SHAF = ('rel.sunni_islam', 'Sunni Islam (Shafi\'i), with the Ba \'Alawi Sufi tradition', '逊尼派伊斯兰教（沙斐仪派），有巴阿拉维苏非传统')
GULF = ('Rule of the sheikh, chosen within the ruling house, over the town and its tribes', '于统治家族中择立之谢赫对城镇及其部落之统治')
S(SHD, [(TRIB, 'Rule of the emir of the Muraydi house over the town and its oasis lands', '穆赖迪家族埃米尔对城镇及其绿洲之统治', 0, 0)], [('place.diriyah', 0, 0, 'Diriyah (al-Turaif)', '迪里耶（图赖夫）')],
  [('rel.sunni_islam', 'Sunni Islam (Hanbali) of Najd', '纳季德之逊尼派伊斯兰教（罕百里派）')], AR_L, [('eth.arab', 'The Durū\' clan of the Banu Hanifa (in tradition)', '传统称出自巴努哈尼法部之杜鲁氏')])
S(QAS, [(THEO, 'Zaydi imamate of the Qasimi house, hereditary in practice from the later seventeenth century', '卡西米家族之栽德派伊玛目统治，十七世纪后期起实际世袭', 0, 0)],
  [('place.shaharah', 1597, 1628, 'Shaharah, the mountain seat of al-Qasim and al-Mu\'ayyad Muhammad', '沙哈拉，卡西姆与穆艾亚德·穆罕默德之山中驻地', 'seat', 'disputed'),
   ('place.sanaa', 1628, 1849, 'Sana\'a; the imams also resided at Dawran, al-Mawahib and Rawdah', '萨那；诸伊玛目亦驻杜兰、马瓦希卜与劳达')],
  [('rel.zaydi_islam', 'Zaydi Shia Islam of the imams and the highland tribes; Shafi\'i Sunnis in Tihama and Lower Yemen', '诸伊玛目与高原诸部所奉之栽德派；帖哈麦与下也门奉沙斐仪派逊尼')], AR_L,
  [('eth.arab', 'The Qasimi branch of the Rassid sayyids', '拉西德家族赛义德之卡西米支')])
S(YAR, [(THEO, 'Ibadi imamate, elective in form, dynastic under the Ya\'rubis', '伊巴德派伊玛目统治，形式上推举，亚鲁比时世袭', 0, 0)],
  [('place.rustaq', 1624, 1692, 'Rustaq', '鲁斯塔格'), ('place.nizwa', 1692, 1749, 'Nizwa and Rustaq; Bil\'arab built Jabrin', '奈兹瓦与鲁斯塔格；比拉拉卜建贾布林', 'seat', 'disputed')],
  [('rel.ibadi_islam', 'Ibadi Islam', '伊巴德派伊斯兰教')], AR_L, [('eth.arab', 'The Ya\'rubi house of the Azd', '阿兹德部之亚鲁比家族')])
S(DIR, [(THEO, 'Rule of the Al Saud as emirs and imams, allied with the Wahhabi scholars (the Al ash-Sheikh)', '沙特家族以埃米尔与伊玛目身份统治，与瓦哈比学者（谢赫家族）结盟', 0, 0)],
  [('place.diriyah', 0, 0, 'Diriyah', '迪里耶')], [WAH], AR_L, [('eth.arab', 'The Al Saud (Al Muqrin) of Diriyah', '迪里耶之沙特家族（穆克林家）')])
S(OMA, [(THEO, 'Ibadi imamate of Ahmad bin Said and Said bin Ahmad', '艾哈迈德·本·赛义德与赛义德·本·艾哈迈德之伊巴德派伊玛目统治', 1744, 1792),
        (ABS, 'Rule of the sayyids of Muscat without the imamate', '马斯喀特诸赛义德不称伊玛目之统治', 1792, 1856)],
  [('place.rustaq', 1744, 1784, 'Rustaq', '鲁斯塔格'), ('place.muscat', 1784, 1840, 'Muscat', '马斯喀特'), ('place.stone_town', 1840, 1856, 'Zanzibar (Stone Town), the court from 1840', '桑给巴尔（石头城），1840年起为宫廷所在')],
  [('rel.ibadi_islam', 'Ibadi Islam of the dynasty', '王朝所奉之伊巴德派伊斯兰教')], [('lang.arabic', 'Arabic', '阿拉伯语'), ('lang.swahili', 'Swahili, of the East African dominions', '斯瓦希里语，东非领地之语言', 'probable', 1806, 1856)],
  [('eth.arab', 'The Al Bu Said of the Azd', '阿兹德部之布赛义德家族')])
S(KUW, [(TRIB, GULF[0], GULF[1], 1752, 1899), (CONST, 'Emirate with the elected National Assembly of the 1962 constitution and a prime minister of the ruling house', '依1962年宪法设民选国民议会、由统治家族出任首相之酋长国', 1961, 0)],
  [('place.kuwait_city', 0, 0, 'Kuwait', '科威特城')], [SUNM], AR_L, [('eth.arab', 'The Al Sabah of the Bani Utbah', '巴尼乌特巴部之萨巴赫家族')])
S(ABD, [(TRIB, 'Rule of the Al Nahyan sheikh over the Bani Yas confederation', '纳哈扬家谢赫对巴尼亚斯部落联盟之统治', 0, 0)], [('place.abu_dhabi', 0, 0, 'Abu Dhabi (the sheikhs also at Liwa before 1793)', '阿布扎比（1793年前诸谢赫亦驻利瓦）')],
  [SUNM], AR_L, [('eth.arab', 'The Al Nahyan of the Bani Yas', '巴尼亚斯部之纳哈扬家族')])
S(BHR, [(TRIB, 'Rule of the Al Khalifa hakim and his kin over Bahrain and its tribes', '哈利法家哈基姆及其族人对巴林及其部落之统治', 0, 0)], [('place.muharraq', 0, 0, 'Muharraq', '穆哈拉格')],
  [('rel.sunni_islam', 'Sunni Islam (Maliki) of the Al Khalifa; the Baharna majority Twelver Shia', '哈利法家所奉之逊尼派伊斯兰教（马立克派）；巴哈尔纳多数奉十二伊玛目什叶派')], AR_L,
  [('eth.arab', 'The Al Khalifa of the Bani Utbah', '巴尼乌特巴部之哈利法家族')])
S(NAJ, [(THEO, 'Rule of the Al Saud as imams, with the Wahhabi scholars', '沙特家族以伊玛目身份统治，与瓦哈比学者共治', 0, 0)], [('place.riyadh', 0, 0, 'Riyadh', '利雅得')], [WAH], AR_L,
  [('eth.arab', 'The Al Saud', '沙特家族')])
S(SHM, [(TRIB, 'Rule of the Rashidi emir over the Shammar and the oasis towns', '拉希德家埃米尔对舍迈尔部与诸绿洲城镇之统治', 0, 0)], [('place.hail', 0, 0, 'Ha\'il', '哈伊勒')],
  [('rel.sunni_islam', 'Sunni Islam (Hanbali)', '逊尼派伊斯兰教（罕百里派）')], AR_L, [('eth.arab', 'The Al Rashid of the Shammar', '舍迈尔部之拉希德家族')])
S(KTH, [(TRIB, 'Rule of the Kathiri sultan with the Kathiri tribes and slave soldiers', '卡西里苏丹偕卡西里诸部与奴隶兵之统治', 0, 0)],
  [('place.seiyun', 0, 0, 'Seiyun; Shibam, Zafar and Shihr were seats of sultans of the house', '赛文；希巴姆、佐法尔与希赫尔亦为本家诸苏丹之驻地', 'seat', 'disputed')], [SHAF], AR_L,
  [('eth.arab', 'The Al Kathir', '卡西尔家族')])
S(SEI, [(TRIB, 'Rule of the Kathiri sultans of the Al Abdullah over the upper wadi', '阿卜杜拉支卡西里诸苏丹对上河谷之统治', 0, 0)], [('place.seiyun', 0, 0, 'Seiyun (from 1855/56)', '赛文（1855/56年起）'), ('place.tarim', 1870, 1918, 'Tarim, the seat of the co-ruling sultan Muhsin bin Ghalib', '塔里姆，共治苏丹穆赫辛·本·加利卜之驻地')],
  [SHAF], AR_L, [('eth.arab', 'The Al Kathir (Al Abdullah branch)', '卡西尔家族（阿卜杜拉支）')])
S(LAH, [(ABS, 'Rule of the Abdali sultan', '阿卜杜里苏丹之统治', 0, 0)], [('place.lahij', 0, 0, 'Lahij (al-Hawta)', '拉赫季（豪塔）')], [('rel.sunni_islam', 'Sunni Islam (Shafi\'i)', '逊尼派伊斯兰教（沙斐仪派）')], AR_L,
  [('eth.arab', 'The Abdali', '阿卜杜里家族')])
S(QUA, [(ABS, 'Rule of the Qu\'aiti jemadars with Yafa\'i and Hyderabadi troops', '古阿伊提杰马达尔偕亚法伊与海得拉巴部队之统治', 0, 0)],
  [('place.shibam_hadramawt', 1858, 1867, 'Shibam', '希巴姆'), ('place.shihr', 1867, 1881, 'Shihr', '希赫尔'), ('place.mukalla', 1881, 1888, 'Mukalla', '穆卡拉')], [SHAF], AR_L,
  [('eth.arab', 'The Qu\'aiti of the Yafa\'', '亚法部之古阿伊提家族')])
for pid, cap, cz, house, hz in ((QSM, None, None, 'The Al Qasimi (Qawasim)', '卡西米家族'), (RAK, 'place.ras_al_khaimah', '哈伊马角', 'The Al Qasimi', '卡西米家族'),
                                (UAQ, 'place.umm_al_quwain', '乌姆盖万', 'The Al Mualla of the Al Ali', '阿里部之穆阿拉家族'), (AJM, 'place.ajman', '阿治曼', 'The Al Nuaimi', '努艾米家族'),
                                (DUB, 'place.dubai', '迪拜', 'The Al Maktoum of the Al Bu Falasah', '布法拉萨部之马克图姆家族')):
    caps = ([('place.ras_al_khaimah', 1727, 1820, 'Ras al-Khaimah', '哈伊马角'), ('place.sharjah', 1820, 1892, 'Sharjah', '沙迦')] if pid == QSM
            else [(cap, 0, 0, cz and cap.split('.')[1].replace('_', ' ').title(), cz)])
    if pid != QSM:
        caps = [(cap, 0, 0, {'place.ras_al_khaimah': 'Ras al-Khaimah', 'place.umm_al_quwain': 'Umm al-Quwain', 'place.ajman': 'Ajman', 'place.dubai': 'Dubai'}[cap], cz)]
    S(pid, [(TRIB, GULF[0], GULF[1], 0, 0)], caps, [SUNM], AR_L, [('eth.arab', house, hz)])
S(ASR, [(TRIB, 'Rule of the Mughayd emir over the Asir highland tribes', '穆盖伊德埃米尔对阿西尔高原诸部之统治', 0, 0)], [('place.abha', 0, 0, 'Abha and al-Saqa', '艾卜哈与萨加', 'seat', 'disputed')],
  [WAH], AR_L, [('eth.arab', 'The Mughayd of the Asir tribe', '阿西尔部之穆盖伊德氏族')])
S(QTR, [(TRIB, GULF[0], GULF[1], 0, 0)], [('place.doha', 0, 0, 'Doha (al-Bidda)', '多哈（比达）')], [WAH], AR_L, [('eth.arab', 'The Al Thani of the Bani Tamim', '巴尼塔米姆部之萨尼家族')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
EPOP = ('Population: estimate (order of magnitude; travellers\' and Residency figures for the nineteenth century, modern censuses for Kuwait).',
        '人口：估计（数量级；十九世纪据旅行者与驻扎官所记，科威特据现代人口普查）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh, pm='estimate', psrc=W, pc='disputed'):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
NOP = ('(no Cliopatria polygon)', '（Cliopatria无多边形）')
MEAS = {
    SHD: [E(1, 1500, 0.005, 'Diriyah and its oasis lands on Wadi Hanifa ' + NOP[0] + '.', '瓦迪哈尼法之迪里耶及其绿洲' + NOP[1] + '。'),
          E(1.5, 1650, 0.007, 'Diriyah with Ghusayba and the former Al Yazid lands ' + NOP[0] + '.', '迪里耶兼古赛巴与旧叶齐德家之地' + NOP[1] + '。'),
          E(1.5, 1730, 0.008, 'Diriyah and its oasis ' + NOP[0] + '.', '迪里耶及其绿洲' + NOP[1] + '。')],
    QAS: [E(62, 1620, 0.8, 'the northern highlands held against the Ottomans ' + NOP[0] + '.', '与奥斯曼对峙所据之北部高原' + NOP[1] + '。'),
          G(360.7, 1665, 3, 'Qasimids', '1659–1682', 'Yemen from Asir to Zafar with Hadramawt.', '自阿西尔至佐法尔之也门兼哈德拉毛。'),
          G(165.8, 1700, 2.5, 'Qasimids', '1683–1733'), G(95.7, 1820, 2, 'Imamate of Yemen', '1815–1869', 'Probably larger than the land the imams held after 1835.', '或大于1835年后诸伊玛目实际所据之地。', 'disputed')],
    YAR: [G(87.6, 1640, 0.5, 'Yarubid dynasty', '1626–1652'), G(120.6, 1705, 0.6, 'Yarubid dynasty', '1700–1717', 'Oman only; the Swahili coast not counted.', '仅计阿曼；不计斯瓦希里海岸。'),
          G(121.5, 1730, 0.5, 'Yarubid dynasty', '1718–1740', 'Divided between rival imams.', '为对立伊玛目所分。', 'disputed')],
    DIR: [G(27.3, 1765, 0.1, 'Emirate of Diriyah', '1763–1768'), G(417.3, 1792, 0.8, 'Emirate of Diriyah', '1791–1793'),
          G(2250.5, 1807, 2.5, 'Emirate of Diriyah', '1805–1810', 'Includes the Hejaz and the tributary Gulf coast.', '含汉志与纳贡之海湾沿岸。', 'disputed')],
    OMA: [G(120.6, 1770, 0.7, 'Sultanate of Oman', '1757–1798'), G(105.6, 1801, 0.6, 'Sultanate of Oman', '1800–1802'),
          M(361.7, 1845, 'gis', CLIO, 'disputed', 1, 1845, 'Area: Cliopatria polygons "Sultanate of Oman" 1830–1855 (176.4 thousand km²) and "Omani Slave Coast" 1840–1852 (185.3 thousand km²) together.',
            '面积：Cliopatria“Sultanate of Oman”1830—1855年（176.4千平方公里）与“Omani Slave Coast”1840—1852年（185.3千平方公里）多边形之和。')],
    KUW: [G(5.5, 1780, 0.01, 'Kuwait', '1757–1804'), G(5.5, 1840, 0.02, 'Kuwait', '1820–1872'), E(6, 1885, 0.035, 'the town and its desert hinterland ' + NOP[0] + '.', '城镇及其沙漠腹地' + NOP[1] + '。'),
          M(17.4, 1980, 'gis', CLIO, 'probable', 1.37, 1980, 'Area: Cliopatria polygon "State of Kuwait" 1973–1986, 17.4 thousand km².', '面积：Cliopatria“State of Kuwait”1973—1986年多边形，17.4千平方公里。', 'census', W, 'probable'),
          M(17.4, 2000, 'gis', CLIO, 'probable', 1.9, 2000, 'Area: Cliopatria polygon "Kuwait" 1991–2023, 17.4 thousand km².', '面积：Cliopatria“Kuwait”1991—2023年多边形，17.4千平方公里。', 'census', W, 'probable'),
          M(17.4, 2020, 'gis', CLIO, 'probable', 4.3, 2020, 'Area: Cliopatria polygon "Kuwait" 1991–2023, 17.4 thousand km².', '面积：Cliopatria“Kuwait”1991—2023年多边形，17.4千平方公里。', 'census', W, 'probable')],
    ABD: [E(40, 1800, 0.02, 'Abu Dhabi island, Liwa and the Bani Yas lands ' + NOP[0] + ' (the "Trucial States" polygon is a composite).', '阿布扎比岛、利瓦与巴尼亚斯部之地' + NOP[1] + '（“Trucial States”多边形为合并图层）。'),
          E(55, 1870, 0.03, 'Abu Dhabi with Liwa, the Dhafra and part of Buraimi ' + NOP[0] + '.', '阿布扎比兼利瓦、扎夫拉与布赖米之一部' + NOP[1] + '。')],
    BHR: [G(1.6, 1790, 0.06, 'House of Khalifa', '1783–1799', 'Bahrain with Zubarah.', '巴林兼祖巴拉。'), G(0.9, 1860, 0.07, 'House of Khalifa', '1803–1889')],
    NAJ: [G(563.1, 1832, 0.5, 'Emirate of Nejd', '1830–1845'), G(1038.4, 1860, 0.8, 'Emirate of Nejd', '1856–1865', 'Includes al-Hasa and the tributary claims.', '含哈萨与纳贡之地。', 'disputed'),
          G(324.0, 1878, 0.5, 'Emirate of Nejd', '1877–1879')],
    SHM: [G(459.7, 1843, 0.15, 'Emirate of Jabal Shammar', '1842–1845', '', '', 'disputed'), G(674.8, 1895, 0.4, 'Emirate of Jabal Shammar', '1895–1904', 'Includes Riyadh and southern Najd.', '含利雅得与南纳季德。'),
          G(244.8, 1918, 0.2, 'Emirate of Jabal Shammar', '1917–1919')],
    KTH: [E(60, 1450, 0.14, 'Wadi Hadramawt with Zafar at times ' + NOP[0] + '.', '哈德拉毛河谷，时兼佐法尔' + NOP[1] + '。'),
          E(150, 1550, 0.24, 'from Zafar to Shabwa with Shihr ' + NOP[0] + '.', '自佐法尔至舍卜沃兼希赫尔' + NOP[1] + '。'),
          E(48, 1690, 0.12, 'Wadi Hadramawt and Shihr under the Zaydi imams ' + NOP[0] + '.', '栽德派伊玛目治下之哈德拉毛河谷与希赫尔' + NOP[1] + '。')],
    SEI: [E(20, 1880, 0.07, 'the upper Wadi Hadramawt round Seiyun and Tarim ' + NOP[0] + '.', '赛文与塔里姆一带之上哈德拉毛河谷' + NOP[1] + '。')],
    LAH: [E(4, 1750, 0.045, 'Lahij and Aden ' + NOP[0] + '.', '拉赫季与亚丁' + NOP[1] + '。'), E(4.5, 1820, 0.06, 'Lahij and Aden ' + NOP[0] + '.', '拉赫季与亚丁' + NOP[1] + '。')],
    QUA: [E(60, 1882, 0.11, 'Shibam, Shihr, Mukalla and the coast ' + NOP[0] + '.', '希巴姆、希赫尔、穆卡拉与沿海' + NOP[1] + '。')],
    QSM: [E(15, 1800, 0.03, 'Ras al-Khaimah, Sharjah and the Qawasim ports on both shores ' + NOP[0] + '.', '哈伊马角、沙迦及两岸之卡西米港口' + NOP[1] + '。'),
          E(11, 1860, 0.045, 'Sharjah and Ras al-Khaimah with their hinterland ' + NOP[0] + '.', '沙迦与哈伊马角及其腹地' + NOP[1] + '。')],
    RAK: [E(2.5, 1880, 0.015, 'Ras al-Khaimah and its hinterland ' + NOP[0] + '.', '哈伊马角及其腹地' + NOP[1] + '。')],
    UAQ: [E(0.8, 1850, 0.005, 'Umm al-Quwain and Falaj al-Mualla ' + NOP[0] + '.', '乌姆盖万与法拉吉穆阿拉' + NOP[1] + '。')],
    AJM: [E(0.3, 1850, 0.004, 'Ajman town and its hinterland ' + NOP[0] + '.', '阿治曼城及其腹地' + NOP[1] + '。')],
    DUB: [E(3.5, 1860, 0.01, 'Dubai and its hinterland ' + NOP[0] + '.', '迪拜及其腹地' + NOP[1] + '。')],
    ASR: [E(80, 1845, 0.3, 'the Asir highlands with Bisha and parts of Tihama ' + NOP[0] + '.', '阿西尔高原兼比沙与帖哈麦之一部' + NOP[1] + '。'),
          E(90, 1865, 0.35, 'Asir with Abu Arish and the Tihama coast ' + NOP[0] + '.', '阿西尔兼阿布阿里什与帖哈麦沿海' + NOP[1] + '。')],
    QTR: [G(13.4, 1870, 0.02, 'Qatar Dynasty', '1856–1894'), G(12.8, 1913, 0.025, 'Qatar', '1913–1914')]}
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
ev('Diriyah pact', '迪里耶之约', 'evt.treaty', 1744, 1744, [(SHD, 'affected', 'end'), (DIR, 'party', 'start')],
   'Muhammad bin Saud and Muhammad ibn Abd al-Wahhab agreed to propagate the Wahhabi reform under the political leadership of the Al Saud.', '穆罕默德·本·沙特与穆罕默德·本·阿卜杜勒·瓦哈卜约定在沙特家族政治领导下传播瓦哈比改革。',
   place_id='place.diriyah', wikidata='Q22929826')
ev('Saudi capture of Riyadh (1773)', '沙特取利雅得（1773年）', 'evt.siege', 1773, 1773, [(DIR, 'party', 'phase')],
   'Dahham bin Dawwas fled and Riyadh fell to Abdulaziz bin Muhammad after nearly 27 years of war (enwiki "Dahham ibn Dawwas").', '达哈姆·本·达瓦斯出奔，经近二十七年之战，利雅得落入阿卜杜勒阿齐兹·本·穆罕默德之手（英文维基“达哈姆·本·达瓦斯”）。', place_id='place.riyadh')
ev('Wahhabi sack of Karbala', '瓦哈比派劫掠卡尔巴拉', 'evt.mass_atrocity', 1802, 1802, [(DIR, 'party', '')],
   'Saudi forces under Saud bin Abdulaziz sacked Karbala, destroyed the shrine of Husayn and killed several thousand people (April 1802; enwiki dates the raid 1801–1802).', '沙特·本·阿卜杜勒阿齐兹率沙特军劫掠卡尔巴拉，毁侯赛因圣陵，杀数千人（1802年4月；英文维基作1801—1802年）。',
   wikidata='Q7959771')
ev('Ottoman–Wahhabi war', '奥斯曼—瓦哈比战争', 'evt.war', 1811, 1818, [(DIR, 'affected', 'end'), (EGY, 'party', ''), (OTT, 'party', '')],
   'Muhammad Ali of Egypt, on the sultan\'s orders, sent Tusun and then Ibrahim Pasha to retake the Hejaz and destroy the Saudi state.', '埃及之穆罕默德·阿里奉苏丹之命，先后遣图松与易卜拉欣帕夏收复汉志并摧毁沙特国。', wikidata='Q1809288')
ev('Battle of Al-Safra', '萨弗拉之战', 'evt.battle', 1811, 1811, [(DIR, 'party', ''), (EGY, 'party', '')],
   'Saud bin Abdulaziz\'s troops defeated Tusun Pasha\'s army in a wadi on the road to Medina (late 1811).', '沙特·本·阿卜杜勒阿齐兹之军于通往麦地那之河谷败图松帕夏之军（1811年末）。', wikidata='Q3623007')
ev('Siege of Diriyah', '迪里耶之围', 'evt.siege', 1818, 1818, [(DIR, 'affected', 'end'), (EGY, 'party', '')],
   'Ibrahim Pasha besieged Diriyah for several months until Abdullah bin Saud surrendered (September 1818); the town was razed.', '易卜拉欣帕夏围迪里耶数月，阿卜杜拉·本·沙特投降（1818年9月）；其城被夷平。', place_id='place.diriyah', wikidata='Q3656346')
ev('Turki bin Abdullah\'s recapture of Riyadh', '图尔基·本·阿卜杜拉复取利雅得', 'evt.restoration', 1824, 1824, [(NAJ, 'party', 'start')],
   'Turki bin Abdullah expelled the Ottoman-Egyptian garrison from Riyadh and made it his capital, founding the Second Saudi State.', '图尔基·本·阿卜杜拉逐奥斯曼—埃及驻军于利雅得，以之为都，建第二沙特国。', place_id='place.riyadh')
ev('Egyptian invasion of Najd (1838)', '埃及入侵纳季德（1838年）', 'evt.invasion', 1838, 1838, [(NAJ, 'affected', 'end'), (EGY, 'party', '')],
   'Muhammad Ali\'s army under Khurshid Pasha took Najd and sent Faisal bin Turki captive to Egypt; Khalid bin Saud was installed as governor.', '穆罕默德·阿里之军在胡尔希德帕夏率领下取纳季德，送费萨尔·本·图尔基为俘至埃及；立哈立德·本·沙特为总督。')
ev('Battle of Mesaimeer', '迈赛米尔之战', 'evt.battle', 1851, 1851, [(NAJ, 'party', ''), (BHR, 'party', '')],
   'Faisal bin Turki\'s forces fought the Bahrainis in Qatar (June 1851); a settlement brokered by Saeed bin Tahnun gave him tribute from Qatar.', '费萨尔·本·图尔基之军与巴林人战于卡塔尔（1851年6月）；赛义德·本·塔赫农居中调停，使其得卡塔尔之贡。', wikidata='Q125496725')
ev('Battle of Mulayda', '穆莱达之战', 'evt.battle', 1891, 1891, [(SHM, 'party', '')],
   'Muhammad bin Rashid crushed the Saudi and Qasimi forces of Abdul Rahman bin Faisal in al-Qasim (January 1891); the Al Saud went into exile in Kuwait.', '穆罕默德·本·拉希德于卡西姆击溃阿卜杜勒·拉赫曼·本·费萨尔之沙特与卡西姆联军（1891年1月）；沙特家族流亡科威特。', wikidata='Q654722')
ev('Battle of Rawdat Muhanna', '拉乌达特穆汉纳之战', 'evt.battle', 1906, 1906, [(SHM, 'party', ''), (SAU, 'party', '')],
   'Ibn Saud defeated and killed the Rashidi emir Abdulaziz bin Mutaib in al-Qasim (April 1906).', '伊本·沙特于卡西姆败并杀拉希德家埃米尔阿卜杜勒阿齐兹·本·穆泰卜（1906年4月）。', wikidata='Q3636596')
ev('Battle of Jarrab', '贾拉卜之战', 'evt.battle', 1915, 1915, [(SHM, 'party', ''), (SAU, 'party', '')],
   'The Rashidis defeated Ibn Saud north of al-Majma\'ah (January 1915); the British adviser Shakespear was killed.', '拉希德家于马杰马阿以北败伊本·沙特（1915年1月）；英国顾问莎士比亚战死。', wikidata='Q4871311')
ev('Saudi conquest of Hail', '沙特征服哈伊勒', 'evt.war', 1921, 1921, [(SHM, 'affected', 'end'), (SAU, 'party', '')],
   'Ibn Saud\'s forces besieged Ha\'il, which surrendered on 2 November 1921; Muhammad bin Talal surrendered.', '伊本·沙特之军围哈伊勒，1921年11月2日城降；穆罕默德·本·塔拉勒投降。', place_id='place.hail', wikidata='Q5162436')
ev('Proclamation of al-Mansur al-Qasim', '曼苏尔·卡西姆宣布伊玛目位', 'evt.revolt', 1597, 1597, [(QAS, 'party', 'start'), (OTT, 'party', '')],
   'Al-Qasim bin Muhammad proclaimed the Zaydi imamate against the Ottoman Yemen Eyalet (September 1597).', '卡西姆·本·穆罕默德宣布栽德派伊玛目位，反奥斯曼也门省（1597年9月）。')
ev('Expulsion of the Ottomans from Yemen', '逐奥斯曼人于也门', 'evt.war', 1628, 1636, [(QAS, 'party', 'phase'), (OTT, 'party', '')],
   'Al-Mu\'ayyad Muhammad took Sana\'a (1628), Zabid (1634) and let the last Ottoman garrison leave Mocha (1636).', '穆艾亚德·穆罕默德取萨那（1628年）、宰比德（1634年），并放最后之奥斯曼驻军自穆哈撤离（1636年）。', place_id='place.sanaa')
ev('Mawza Exile', '毛扎流放', 'evt.mass_atrocity', 1679, 1680, [(QAS, 'party', '')],
   'Imam al-Mahdi Ahmad expelled the Jews of Yemen to the arid Mawza region of Tihama, where many died.', '伊玛目马赫迪·艾哈迈德将也门犹太人驱至帖哈麦干旱之毛扎地区，多人死亡。', wikidata='Q12404940')
ev('Siege of Muscat (1650)', '马斯喀特之围（1650年）', 'evt.siege', 1650, 1650, [(YAR, 'party', ''), (POR, 'party', '')],
   'Sultan bin Saif took Muscat from the Portuguese (January 1650).', '苏丹·本·赛义夫自葡萄牙人手中取马斯喀特（1650年1月）。', place_id='place.muscat', wikidata='Q121308118')
ev('Siege of Mombasa (1696–1698)', '蒙巴萨之围（1696—1698年）', 'evt.siege', 1696, 1698, [(YAR, 'party', ''), (POR, 'party', '')],
   'The Omani fleet besieged Fort Jesus for nearly three years and took it (December 1698).', '阿曼舰队围耶稣堡近三年后取之（1698年12月）。', wikidata='Q17070460')
ev('Omani Civil War (1718–1744)', '阿曼内战（1718—1744年）', 'evt.civil_war', 1718, 1744, [(YAR, 'affected', ''), (OMA, 'party', 'start'), (AFS, 'party', '')],
   'The succession war of the Ya\'rubids between the Hinawi and Ghafiri factions, with Nader Shah\'s interventions (1737, 1742–1744), ended with Ahmad bin Said\'s rule.', '亚鲁比家希纳维与加菲里两派之继位战争，纳迪尔沙两度干预（1737年、1742—1744年），以艾哈迈德·本·赛义德掌权告终。', wikidata='Q12186263')
ev('Election of Ahmad bin Said as imam', '艾哈迈德·本·赛义德被推为伊玛目', 'evt.succession', 1749, 1749, [(OMA, 'party', ''), (YAR, 'affected', 'end')],
   'After the death of Bal\'arab bin Himyar, the Ibadi tribes elected Ahmad bin Said imam at Rustaq (9 or 10 June 1749).', '贝拉拉卜·本·希姆亚尔死后，伊巴德诸部于鲁斯塔格推艾哈迈德·本·赛义德为伊玛目（1749年6月9或10日）。', src=OSRC, place_id='place.rustaq')
ev('Bani Utbah invasion of Bahrain', '巴尼乌特巴入侵巴林', 'evt.invasion', 1783, 1783, [(BHR, 'party', 'start')],
   'The Utub of Zubarah and allied tribes took Bahrain from the Persian-backed Al Madhkur, ending Persian rule.', '祖巴拉之乌特布人与盟部自波斯所扶之马兹库尔家手中取巴林，终结波斯统治。', wikidata='Q4553250')
ev('Qatari–Bahraini War', '卡塔尔—巴林战争', 'evt.war', 1867, 1868, [(BHR, 'party', ''), (ABD, 'party', ''), (QTR, 'party', 'start')],
   'Bahrain and Abu Dhabi sacked Doha and al-Wakrah; the Qatari counter-attack and Pelly\'s intervention led to the agreement with Muhammad bin Thani (1868).', '巴林与阿布扎比洗劫多哈与沃克拉；卡塔尔反击与佩利干预促成与穆罕默德·本·萨尼之约（1868年）。', wikidata='Q7267163')
ev('Persian Gulf campaign of 1809', '1809年波斯湾战役', 'evt.invasion', 1809, 1810, [(QSM, 'affected', ''), (UK, 'party', '')],
   'A Bombay Marine and army expedition bombarded Ras al-Khaimah and burned Qawasim ships at Lingeh and Luft.', '孟买海军与陆军远征炮击哈伊马角，焚卡西米船只于伦格与卢夫特。', wikidata='Q7170213')
ev('Persian Gulf campaign of 1819', '1819年波斯湾战役', 'evt.invasion', 1819, 1820, [(QSM, 'affected', ''), (UK, 'party', '')],
   'A British expedition took Ras al-Khaimah (December 1819) and destroyed the Qawasim fleet.', '英国远征军取哈伊马角（1819年12月），毁卡西米舰队。', wikidata='Q60746515')
ev('General Maritime Treaty of 1820', '1820年总海事条约', 'evt.treaty', 1820, 1820, [(QSM, 'party', 'phase'), (ABD, 'party', ''), (BHR, 'party', ''), (AJM, 'party', ''), (UAQ, 'party', ''), (UK, 'party', '')],
   'The sheikhs of the coast and of Bahrain bound themselves to give up piracy and to fly a red flag with a white border (January–March 1820).', '海岸与巴林诸谢赫约定放弃海盗行为，悬白边红旗（1820年1—3月）。', wikidata='Q5532020')
ev('Perpetual Maritime Truce', '永久海上休战', 'evt.treaty', 1853, 1853, [(QSM, 'party', ''), (ABD, 'party', ''), (AJM, 'party', ''), (UAQ, 'party', ''), (DUB, 'party', ''), (UK, 'party', '')],
   'The Trucial sheikhs agreed to a perpetual truce at sea under British supervision (4 May 1853).', '特鲁西尔诸谢赫于英国监督下约定海上永久休战（1853年5月4日）。', wikidata='Q106726803')
ev('Exclusive Agreement (1892)', '排他协定（1892年）', 'evt.treaty', 1892, 1892, [(QSM, 'affected', 'end'), (RAK, 'affected', 'end'), (ABD, 'affected', 'end'), (AJM, 'affected', 'end'),
                                                                                 (UAQ, 'affected', 'end'), (DUB, 'affected', 'end'), (UK, 'party', '')],
   'The six Trucial sheikhs bound themselves not to deal with any power but Britain nor cede territory without its consent (5–8 March 1892).', '特鲁西尔六谢赫约定除英国外不与他国往来，非经其同意不割让领土（1892年3月5—8日）。',
   src='enwiki;' + LOR, wikidata='Q137690793')
ev('Anglo-Kuwaiti Agreement of 1899', '1899年英科协定', 'evt.treaty', 1899, 1899, [(KUW, 'affected', 'end'), (UK, 'party', '')],
   'Mubarak Al-Sabah bound himself not to receive foreign agents nor cede territory without British consent (23 January 1899).', '穆巴拉克·萨巴赫约定非经英国同意不接待外国代表、不割让领土（1899年1月23日）。', wikidata='Q12243716')
ev('Independence of Kuwait', '科威特独立', 'evt.independence', 1961, 1961, [(KUW, 'party', 'start'), (UK, 'party', '')],
   'An exchange of notes ended the agreement of 1899 (19 June 1961).', '换文终止1899年协定（1961年6月19日）。', place_id='place.kuwait_city')
ev('Iraqi invasion of Kuwait', '伊拉克入侵科威特', 'evt.invasion', 1990, 1991, [(KUW, 'affected', 'phase')],
   'Iraq occupied Kuwait (2 August 1990) until the coalition liberated it (26 February 1991); the government sat at Taif.', '伊拉克占科威特（1990年8月2日），至联军解放（1991年2月26日）；政府驻塔伊夫。', wikidata='Q856650')
ev('Battle of Al Wajbah', '瓦杰巴之战', 'evt.battle', 1893, 1893, [(QTR, 'party', ''), (OTT, 'party', '')],
   'Jassim bin Muhammad\'s forces defeated the Ottoman troops of Mehmed Hafiz Pasha near Doha (March 1893).', '贾希姆·本·穆罕默德之军于多哈附近败穆罕默德·哈菲兹帕夏之奥斯曼军（1893年3月）。', wikidata='Q20988318')
ev('British capture of Aden', '英国取亚丁', 'evt.siege', 1839, 1839, [(LAH, 'affected', 'end'), (UK, 'party', '')],
   'A Bombay force under Haines took Aden from the Sultan of Lahej (19 January 1839).', '黑恩斯率孟买军自拉赫季苏丹手中取亚丁（1839年1月19日）。', place_id='place.aden')
ev('Ottoman conquest of Asir', '奥斯曼征服阿西尔', 'evt.invasion', 1871, 1872, [(ASR, 'affected', 'end'), (OTT, 'party', '')],
   'Radif Pasha and Ahmed Muhtar Pasha took Asir; Muhammad bin Ayid surrendered and was killed.', '拉迪夫帕夏与艾哈迈德·穆赫塔尔帕夏取阿西尔；穆罕默德·本·阿伊德投降后被杀。', src=ASSRC, place_id='place.abha')
ev('Qu\'aiti capture of Mukalla', '古阿伊提取穆卡拉', 'evt.annexation', 1881, 1881, [(QUA, 'party', '')],
   'The Kasadi naqib of Mukalla surrendered to a British ship and the jemadar of Shihr was put in possession of Mukalla and its dependencies (November 1881).', '穆卡拉之卡萨迪纳基布向英舰投降，希赫尔之杰马达尔得穆卡拉及其属地（1881年11月）。', place_id='place.mukalla')

# ------------------------------------------------------------------ 7. records
def X_(en, zh, s, e, outcome, rel, ren, rzh, src=W, sp='circa', ep='circa'):
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=WA, outcome=outcome, related_polity_id=rel,
                    reason_en=ren, reason_zh=rzh, source=src)
X_('Sheikhdom of Uyaynah', '欧耶纳酋长国', 1450, 1750, 'defer', SHD,
   'Tested (S184 C205, R7 a): the Al Mu\'ammar bought Uyaynah from the Al Yazid in the fifteenth century and by the eighteenth it was the leading town of Najd (enwiki "Uyayna"), but no '
   'dated account shows it holding other towns as dependants for about 25 years (F3), and no dated list of its emirs was read (A.2): decided by the Stage 3 close (Ibn Bishr; '
   'al-Juhany, Najd before the Salafi Reform Movement)',
   '经检验（S184 C205，R7 a）：穆阿迈尔家于十五世纪自叶齐德家购得欧耶纳，至十八世纪为纳季德首镇（英文维基“欧耶纳”），然无有纪年之记载表明其以他镇为附庸约25年（F3），亦未读到其埃米尔之纪年表（A.2）：'
   '于第三阶段收尾前定之（伊本·比什尔；朱哈尼《萨拉菲改革运动前之纳季德》）', src=W)
X_('Dahham ibn Dawwas\'s Riyadh', '达哈姆·本·达瓦斯之利雅得', 1740, 1773, 'filter', DIR,
   'Recorded under R7 (a) (S184 C205): Dahham ruled the walled town of Riyadh, first as regent for the Zara\'ah house (1740–1745), then on his own until the Saudis took it (1773) '
   '(enwiki "Dahham ibn Dawwas"); he held no other towns as dependants (F3)',
   '依R7（a）记录（S184 C205）：达哈姆治有城墙之利雅得，先为扎拉阿家摄政（1740—1745年），后自主至沙特取之（1773年）（英文维基“达哈姆·本·达瓦斯”）；未以他镇为附庸（F3）', src=W, sp='exact', ep='exact')
X_('Other Najdi town-emirates (al-Kharj, Unaizah, Buraidah, Jalajil, Harmah, Majma\'ah, Shaqra, Manfuha …)', '其他纳季德城镇酋长国（哈尔吉、欧奈宰、布赖代、贾拉吉勒、哈尔马、马杰马阿、沙格拉、曼富哈……）',
   1450, 1820, 'filter', DIR,
   'Recorded under R7 (a) (S184 C201): dozens of oasis towns each under its own amir at once (F1); none held others as dependants for about 25 years (F3)',
   '依R7（a）记录（S184 C201）：同时有数十座绿洲城镇各有其埃米尔（F1）；无一以他镇为附庸约25年（F3）', src=W)
X_('Aden-hinterland and Hadramawt sultanates and sheikhdoms (Fadhli, Aqrabi, Haushabi, Alawi, Amiri, Audhali, Aulaqi, Yafa\'i, Wahidi, Beihan, Dathina, Kasadi of Mukalla …)',
   '亚丁腹地与哈德拉毛诸苏丹国与酋长国（法德里、阿格拉比、豪沙比、阿拉维、阿米里、奥扎里、奥拉基、亚法伊、瓦希迪、贝汉、达西纳、穆卡拉之卡萨迪……）', 1700, 1904, 'filter', LAH,
   'Recorded under R7 (a) (S184 C215): more than 30 tribal sultanates and sheikhdoms at once before the British protection treaties (F1); only Lahej, the Qu\'aiti and the Kathiri '
   'held other towns and tribes or rule well beyond their hinterland for about 25 years (F3)',
   '依R7（a）记录（S184 C215）：英国保护条约前同时有三十余部落苏丹国与酋长国（F1）；仅拉赫季、古阿伊提与卡西里以他镇他部为附庸或统治远超其腹地约25年（F3）', src=W)
X_('Mahra Sultanate of Qishn and Socotra', '基什恩与索科特拉之马赫拉苏丹国', 1500, 1886, 'defer', KTH,
   'Tested (S184 C206, R7 a): the Afrar sultans ruled the Mahra coast and the island of Socotra (F3: beyond their hinterland) from the sixteenth century until the British protection '
   'treaty (1886) (enwiki "Mahra Sultanate"), but no dated list of the sultans before the nineteenth century was read (A.2): decided by the Stage 3 close (the Aden treaties; '
   'Serjeant on Socotra)',
   '经检验（S184 C206，R7 a）：阿夫拉尔诸苏丹自十六世纪至英国保护条约（1886年）统治马赫拉沿海与索科特拉岛（F3：超出其腹地）（英文维基“马赫拉苏丹国”），然未读到十九世纪前诸苏丹之纪年表（A.2）：'
   '于第三阶段收尾前定之（亚丁条约集；萨金特论索科特拉）', src=W, ep='exact')
X_('Bani Ka\'b sheikhdom of Dawraq and Mohammerah', '道拉格与穆罕默拉之卡阿布部酋长国', 1690, 1837, 'defer', '',
   'Tested (S184 C214): the Ka\'b shaykhs of Khuzestan had a strong navy and fought the Ottomans, the Zands and the Company in the eighteenth century under Persian and Ottoman '
   'suzerainty, and the Emirate of Mohammerah emerged in 1812 (enwiki "Banu Ka\'b"); whether the shahs chose the shaykhs (V1) and a dated list were not read (A.2): decided by '
   'the Stage 3 close (Iranica "Kaʿb, Banu"; Perry on Karim Khan Zand)',
   '经检验（S184 C214）：胡齐斯坦之卡阿布部谢赫于十八世纪拥强大水师，于波斯与奥斯曼宗主下与奥斯曼、赞德及东印度公司交战，1812年出现穆罕默拉酋长国（英文维基“卡阿布部”）；诸沙是否择立谢赫（V1）及其纪年表未读到（A.2）：'
   '于第三阶段收尾前定之（伊朗百科“卡阿布部”；佩里论卡里姆汗·赞德）', src=W)
X_('Principality of Abu Arish and the Makrami da\'is of Najran', '阿布阿里什公国与纳季兰之马克拉米传教者', 1730, 1934, 'defer', QAS,
   'Tested (S184 C216): the Al Khayrat sharifs of Abu Arish broke from the Qasimid imams and ruled the Tihama of Asir (Hamud Abu Mismar, 1801–1818, held the coast to Mocha), and the '
   'Makrami Isma\'ili da\'is held Najran and raided Yemen and Najd; neither dated list was read (A.2), and the Ottoman and Egyptian investitures need checking (V1): decided by the '
   'Stage 3 close',
   '经检验（S184 C216）：阿布阿里什之海拉特家诸谢里夫脱离卡西姆诸伊玛目，统治阿西尔之帖哈麦（哈穆德·阿布·米斯马尔，1801—1818年，据沿海至穆哈），马克拉米伊斯玛仪派传教者据纳季兰并袭也门与纳季德；二者之纪年表皆未读到（A.2），'
   '奥斯曼与埃及之册封尚待查明（V1）：于第三阶段收尾前定之', src=W)
X_('Qasimi sheikhdom of Lingeh', '伦格之卡西米酋长国', 1760, 1887, 'defer', QSM,
   'Tested (S184 C230): a branch of the Qawasim held Bandar Lengeh on the Persian shore under Persian suzerainty from the later eighteenth century until Persia took over the port '
   '(1887); whether the shahs\' governors of Fars chose the shaykhs (V1) and a dated list were not read (A.2): decided by the Stage 3 close (Lorimer; Floor, The Persian Gulf)',
   '经检验（S184 C230）：卡西米家一支自十八世纪后期于波斯宗主下据波斯岸之伦格港，至波斯接管该港（1887年）；法尔斯总督是否择立其谢赫（V1）及其纪年表未读到（A.2）：于第三阶段收尾前定之（洛里默；弗洛尔《波斯湾》）', src=W, ep='exact')
X_('Kalba under the Qawasim', '卡西米家族治下之卡尔巴', 1871, 1903, 'i5_v1', QSM,
   'Tested (S184 C230): Kalba was held by Qasimi kinsmen appointed by the ruler of Sharjah and returned to Sharjah in 1903; it was recognised as a separate trucial state only in '
   '1936 (enwiki "Trucial States"): its rulers were the Sharjah ruler\'s choice (V1)',
   '经检验（S184 C230）：卡尔巴由沙迦统治者所任命之卡西米族人领有，1903年复归沙迦；1936年始被承认为单独之特鲁西尔国（英文维基“特鲁西尔诸国”）：其统治者由沙迦统治者择立（V1）', src=W, sp='exact', ep='exact')
X_('Second Kathiri state (the Al Umar bin Ja\'far at Shibam)', '第二卡西里国（希巴姆之欧麦尔·本·贾法尔支）', 1803, 1858, 'defer', SEI,
   'Recorded with the split of the Kathiri (S211 D4 a): the arwiki list gives a second state of the Al Umar bin Ja\'far and the Al Isa bin Badr (1803–1858), ending when the '
   'Qu\'aiti killed Sultan Mansur bin Umar at Shibam; its towns and dependants (F3 under R7) and its relation to the Yafa\'i chiefs were not read: decided by the Stage 3 close '
   '(Freitag, Indian Ocean Migrants; Boxberger)',
   '随卡西里之分立记录（S211 D4 a）：阿拉伯文维基列表载欧麦尔·本·贾法尔支与伊萨·本·巴德尔支之第二国（1803—1858年），至古阿伊提于希巴姆杀苏丹曼苏尔·本·欧麦尔止；其所据城镇与附庸（R7之F3）及其与亚法伊诸首领之关系未读到：'
   '于第三阶段收尾前定之（弗赖塔格《印度洋移民》；博克斯伯格）', src=AR, sp='exact', ep='exact')
d.set_exclusion('X0722', source='enwiki;' + AR, reason='S211 D8 a: re-tested with the Ya\'rubids, stays defer',
                reason_en='Recorded from the Nabhani list (S203 D6 a) and re-tested with the Ya\'rubids (S211 D8 a): enwiki lists seven imams 1406–1624 (Muhammad al-Fallah 1406–1435, '
                          'Abu\'l-Hasan, Umar bin al-Khattab 1451–1490, Umar al-Sharif, Muhammad bin Isma\'il 1500–1529, Barakat bin Muhammad, Abdullah bin Muhammad 1560–1624) after the Omani '
                          'ministry\'s list, and "Imamate of Oman" counts a fifth imamate 1406–1556; but who held Nizwa and the interior beside the Nabhani kings, and which imams the Jabrids '
                          'appointed (V1), were not read: decided by the Stage 3 close (Wilkinson, The Imamate Tradition of Oman; Ibn Ruzayq)',
                reason_zh='自纳卜汉列表另作记录（S203 D6 a），并随亚鲁比家重新检验（S211 D8 a）：英文维基据阿曼新闻部列表列1406—1624年七位伊玛目（穆罕默德·法拉赫1406—1435年、阿布·哈桑、欧麦尔·本·哈塔卜1451—1490年、'
                          '欧麦尔·谢里夫、穆罕默德·本·伊斯玛仪1500—1529年、巴拉卡特·本·穆罕默德、阿卜杜拉·本·穆罕默德1560—1624年），“阿曼伊玛目国”计第五伊玛目国为1406—1556年；然与纳卜汉诸王并存时何人据奈兹瓦与内地，'
                          '及何位伊玛目为贾布尔家所任命（V1），未读到：于第三阶段收尾前定之（威尔金森《阿曼伊玛目传统》；伊本·鲁宰格）')

# ------------------------------------------------------------------ 8. administrations (W10)
ADM = [
    ('Ottoman-Egyptian occupation of Najd', '奥斯曼—埃及占领纳季德', 'military_occupation', 1818, 1824, EGY, DIR, 'SAU',
     'Ibrahim Pasha\'s garrisons and governors in Najd after the fall of Diriyah, until Turki bin Abdullah retook Riyadh (P00967).', '迪里耶陷落后易卜拉欣帕夏于纳季德之驻军与总督，至图尔基·本·阿卜杜拉复取利雅得（P00967）。'),
    ('Egyptian occupation of Najd (1838–1841)', '埃及占领纳季德（1838—1841年）', 'military_occupation', 1838, 1841, EGY, NAJ, 'SAU',
     'Khurshid Pasha\'s army with Khalid bin Saud as governor, in the gap of the Second Saudi State.', '第二沙特国中断期间，胡尔希德帕夏之军驻纳季德，以哈立德·本·沙特为总督。'),
    ('British protectorate of Kuwait', '英国保护下之科威特', 'protectorate', 1899, 1961, UK, KUW, 'KWT',
     'The dependency gap of P00888: British control of foreign relations under the agreement of 1899; the Al Sabah kept the internal government.', 'P00888之依附中断：依1899年协定由英国掌外交；萨巴赫家族保有内政。'),
    ('British protected state of Bahrain', '英国保护下之巴林', 'protectorate', 1880, 1971, UK, BHR, 'BHR',
     'From the Exclusive Agreement (1880, renewed 1892); a British adviser ran the administration from 1926; until the Kingdom of Bahrain\'s independence (P01235).', '自《排他协定》（1880年，1892年续订）起；1926年起英国顾问主持行政；至巴林独立（P01235）。'),
    ('Trucial States', '特鲁西尔诸国', 'protectorate', 1892, 1971, UK, '', 'ARE',
     'The Trucial sheikhdoms (Abu Dhabi, Dubai, Sharjah, Ras al-Khaimah, Ajman, Umm al-Quwain; later Fujairah) under the Exclusive Agreement, until the United Arab Emirates (P01239).',
     '依《排他协定》之特鲁西尔诸酋长国（阿布扎比、迪拜、沙迦、哈伊马角、阿治曼、乌姆盖万，后有富查伊拉），至阿拉伯联合酋长国（P01239）。'),
    ('British protected state of Qatar', '英国保护下之卡塔尔', 'protectorate', 1916, 1971, UK, QTR, 'QAT',
     'From the Anglo-Qatari treaty (1916) until the State of Qatar\'s independence (P01238; D6 a).', '自英卡条约（1916年）至卡塔尔国独立（P01238；D6 a）。'),
    ('Aden Protectorate: Lahej', '亚丁保护地：拉赫季', 'protectorate', 1839, 1967, UK, LAH, 'YEM',
     'The Abdali sultanate under British protection after the loss of Aden, part of the Western Aden Protectorate, until South Yemen (P01215).', '失亚丁后英国保护下之阿卜杜里苏丹国，属西亚丁保护地，至南也门（P01215）。'),
    ('Aden Protectorate: the Qu\'aiti State of Shihr and Mukalla', '亚丁保护地：希赫尔与穆卡拉之古阿伊提国', 'protectorate', 1888, 1967, UK, QUA, 'YEM',
     'From the protectorate treaty of 1888, part of the Eastern Aden Protectorate, until South Yemen (P01215).', '自1888年保护条约起，属东亚丁保护地，至南也门（P01215）。'),
    ('Aden Protectorate: the Kathiri State of Seiyun', '亚丁保护地：赛文卡西里国', 'protectorate', 1918, 1967, UK, SEI, 'YEM',
     'From the agreement of 1918 (D5 a), part of the Eastern Aden Protectorate, until South Yemen (P01215).', '自1918年协定起（D5 a），属东亚丁保护地，至南也门（P01215）。')]
for en, zh, typ, s, e, adm, nat, cc, nen, nzh in ADM:
    kw = dict(start_precision='exact', end_precision='exact', present_day_codes=cc, certainty='probable', note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=adm, source=W, **kw)

# ------------------------------------------------------------------ 9. relations
REL = [(SHD, BKX, 'vassal_of', 1709, 1744, 'The Bani Khalid emirs, masters of Diriyah 1696–1709, dominated the Najdi towns until the 1740s (enwiki "Bani Khalid Emirate").', '巴尼哈立德诸埃米尔1696—1709年据迪里耶，至1740年代仍称雄纳季德诸城（英文维基“巴尼哈立德酋长国”）。', 'disputed'),
       (DIR, EGY, 'merged_into', 1818, '', 'Diriyah destroyed by Ibrahim Pasha\'s army.', '迪里耶为易卜拉欣帕夏之军所毁。', 'certain'),
       (NAJ, OTT, 'vassal_of', 1843, 1865, 'Faisal bin Turki recognised Ottoman suzerainty and paid an annual tribute.', '费萨尔·本·图尔基承认奥斯曼宗主并岁贡。', 'probable'),
       (NAJ, SHM, 'merged_into', 1887, '', 'Riyadh taken by Muhammad bin Rashid; a Rashidi governor installed.', '穆罕默德·本·拉希德取利雅得，立拉希德家总督。', 'probable'),
       (SHM, NAJ, 'vassal_of', 1836, 1838, 'Abdullah bin Rashid confirmed by Imam Faisal; nominal vassalage.', '阿卜杜拉·本·拉希德受伊玛目费萨尔确认；名义藩属。', 'probable'),
       (SHM, NAJ, 'vassal_of', 1843, 1865, 'Nominal vassal of Faisal bin Turki.', '费萨尔·本·图尔基之名义藩属。', 'disputed'),
       (SHM, SAU, 'merged_into', 1921, '', 'Ha\'il surrendered to Ibn Saud.', '哈伊勒降于伊本·沙特。', 'certain'),
       (QAS, OTT, 'split_from', 1597, '', 'Al-Qasim\'s rising against the Ottoman Yemen Eyalet.', '卡西姆起兵反奥斯曼也门省。', 'probable'),
       (QAS, OTT, 'merged_into', 1849, '', 'The Ottomans retook Tihama and the imam accepted them; the highlands followed in 1872.', '奥斯曼复取帖哈麦，伊玛目接纳之；高原于1872年随之。', 'probable'),
       (KTH, QAS, 'vassal_of', 1659, 1731, 'The Kathiri sultans under the Zaydi imams after al-Mutawakkil Isma\'il\'s conquest of Hadramawt.', '穆塔瓦基勒·伊斯玛仪征服哈德拉毛后卡西里诸苏丹处栽德派伊玛目之下。', 'disputed'),
       (SEI, KTH, 'restoration_of', '', '', 'The Al Abdullah branch revived the Kathiri sultanate more than a century after the first state (§3.3: over 25 years).', '阿卜杜拉支于第一国百余年后复兴卡西里苏丹国（§3.3：逾25年）。', 'probable'),
       (LAH, QAS, 'split_from', 1728, '', 'The Abdali chief, the imam\'s representative, declared himself sultan.', '伊玛目之代表阿卜杜里首领自称苏丹。', 'probable'),
       (YAR, AFS, 'vassal_of', 1743, 1744, 'Persian occupation of the coast; Saif bin Sultan II had called in Nader Shah.', '波斯占沿海；赛义夫·本·苏丹二世曾引纳迪尔沙。', 'disputed'),
       (KUW, OTT, 'vassal_of', 1871, 1899, 'Abdullah II and his successors held the Ottoman title of qaimmaqam without Ottoman administration.', '阿卜杜拉二世及其继任者持奥斯曼县长称号，奥斯曼并未治理。', 'disputed'),
       (BHR, DIR, 'vassal_of', 1803, 1811, 'Saudi suzerainty; a Saudi agent in Bahrain in 1810–1811.', '沙特宗主；1810—1811年沙特代表驻巴林。', 'probable'),
       (QSM, DIR, 'vassal_of', 1803, 1818, 'The Qawasim acknowledged Saudi suzerainty and paid zakat.', '卡西米家族奉沙特宗主并纳天课。', 'probable'),
       (RAK, QSM, 'split_from', 1869, '', 'Humaid bin Abdullah made himself independent of Sharjah.', '胡迈德·本·阿卜杜拉脱离沙迦自立。', 'probable'),
       (DUB, ABD, 'split_from', 1833, '', 'The Al Bu Falasah seceded from Abu Dhabi.', '布法拉萨部脱离阿布扎比。', 'certain'),
       (AJM, QSM, 'split_from', 1816, '', 'Rashid bin Humaid took Ajman fort from the Qasimi hold.', '拉希德·本·胡迈德自卡西米家手中取阿治曼堡。', 'disputed'),
       (QTR, BHR, 'split_from', 1868, '', 'Pelly\'s agreement recognised the Al Thani apart from the Al Khalifa.', '佩利之约承认萨尼家族与哈利法家族有别。', 'probable'),
       (QTR, OTT, 'vassal_of', 1871, 1913, 'Ottoman kaza of Qatar with a garrison at Doha; Jassim qaimmaqam.', '奥斯曼卡塔尔县，于多哈驻军；贾希姆为县长。', 'probable'),
       (QAT71, QTR, 'restoration_of', '', '', 'The State of Qatar under the same Al Thani house after the British protection (D6 a: not one polity, as Bahrain).', '英国保护后同一萨尼家族治下之卡塔尔国（D6 a：同巴林，不为同一政权）。', 'probable'),
       (ASR, OTT, 'merged_into', 1872, '', 'Conquered by Radif Pasha.', '为拉迪夫帕夏所征服。', 'certain')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. flags (§7c strict)
FLG = [(KUW, 1961, '', 'Flag of Kuwait.svg', 'official', 'Flag of Kuwait', '科威特国旗',
        'Green, white and red horizontal stripes with a black trapezoid at the hoist, adopted on 7 September 1961 (enwiki "Flag of Kuwait").', '绿白红三横条，旗杆侧为黑色梯形，1961年9月7日启用（英文维基“科威特国旗”）。'),
       (BHR, 1820, 1880, 'Flag of Bahrain (1820–1932).svg', 'official', 'Flag of Bahrain (1820)', '巴林旗（1820年）',
        'Red with a white border on the hoist, as the General Maritime Treaty (1820) required of the friendly Arabs (enwiki "Flag of Bahrain").', '红底，旗杆侧白边，依《总海事条约》（1820年）对友好阿拉伯人之规定（英文维基“巴林国旗”）。'),
       (QSM, 1820, 1892, 'Flag of Sharjah and Ras Al Khaimah.svg', 'official', 'Flag of the Qawasim (1820)', '卡西米旗（1820年）',
        'Red with a white border, the flag the General Maritime Treaty (1820) prescribed, kept by Sharjah and Ras al-Khaimah (enwiki "Trucial States").', '红底白边，《总海事条约》（1820年）所定之旗，沙迦与哈伊马角沿用（英文维基“特鲁西尔诸国”）。')]
for pid, s, e, f, evd, en, zh, nen, nzh in FLG:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', start_precision='exact', end_precision='exact',
               note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, checked 2026-11-18)
CW = [(DIR, 'Emirate of Diriyah', 'same', 'Q146871', 'Snapshots 1744–1819 (5.6 thousand to 2.28 million km²; largest 1811)', '快照1744—1819年（五千六百至二百二十八万平方公里；1811年最大）'),
      (NAJ, 'Emirate of Nejd', 'part', 'Q146862', 'Snapshots 1824–1925, the Second and Third Saudi States together (date_check: the data has 1824–1887; P01050 from 1902)', '快照1824—1925年，第二与第三沙特国合并（date_check：本数据为1824—1887年；P01050自1902年）'),
      (SHM, 'Emirate of Jabal Shammar', 'same', 'Q5362837', 'Snapshots 1825–1921 (date_check: the data starts in 1836)', '快照1825—1921年（date_check：本数据始于1836年）'),
      (QAS, 'Qasimids', 'same', 'Q5261548', 'Snapshots 1636–1802', '快照1636—1802年'),
      (QAS, 'Imamate of Yemen', 'part', 'Q1042069', 'Snapshots 1814–1872 (date_check: the data ends in 1849)', '快照1814—1872年（date_check：本数据止于1849年）'),
      (YAR, 'Yarubid dynasty', 'same', 'Q1752110', 'Snapshots 1626–1743', '快照1626—1743年'),
      (OMA, 'Sultanate of Oman', 'part', 'Q842', 'Snapshots 1744–1855 of a layer that runs on to the present (P01015)', '贯穿至今之图层中1744—1855年之快照（P01015）'),
      (OMA, 'Omani Slave Coast', 'part', 'Q4334533', 'The East African dominions, 1814–1855', '东非领地，1814—1855年'),
      (KUW, 'Kuwait', 'same', 'Q817', 'Snapshots 1757–1872 and 1991–2024', '快照1757—1872年与1991—2024年'),
      (KUW, 'State of Kuwait', 'part', 'Q817', 'Snapshots 1961–1989', '快照1961—1989年'),
      (BHR, 'House of Khalifa', 'same', 'Q1158126', 'Snapshots 1783–1894 (date_check: the data ends in 1880)', '快照1783—1894年（date_check：本数据止于1880年）'),
      (QTR, 'Qatar Dynasty', 'same', 'Q846', 'Snapshots 1820–1904 (date_check: the data starts in 1868)', '快照1820—1904年（date_check：本数据始于1868年）'),
      (QTR, 'Qatar', 'part', 'Q846', 'Snapshots 1913–1915', '快照1913—1915年'),
      (ABD, 'Trucial States', 'part', 'Q1852345', 'A composite of the Trucial sheikhdoms, 1820–1894', '特鲁西尔诸酋长国之合并图层，1820—1894年'),
      (QSM, 'Trucial States', 'part', 'Q1852345', 'A composite of the Trucial sheikhdoms, 1820–1894', '特鲁西尔诸酋长国之合并图层，1820—1894年')]
for pid, nm, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid, nm, relation=rel, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #11 Ottoman Empire 1451–1683, #8 Mughal Empire,
#     #6 Western Qin (typical small state); for the region the Bani Khalid (S210), the Zaydi imamate (S203) and the Safavids (S209).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in regional wars and raids.', '于地区战事与袭掠中自保。')
CU = g('C', 'Ordinary output: mosques, schools and chronicles.', '一般成就：清真寺、学校与编年史。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
OAS = g('D', 'A single oasis of dates and grain.', '单一绿洲之椰枣与谷物。')
OASB = g('C', 'Oasis farming and caravan trade.', '绿洲农业与商队贸易。')
PEARL = g('C', 'Pearling, fishing and coastal trade.', '采珠、渔业与沿海贸易。')
SMALLM = g('D', 'A small tribal force; survives by alliances.', '弱小部落武装；赖结盟存续。')
VAS = g('D', 'Survives under stronger neighbours.', '依附强邻存续。')
KGV = g('C', 'Hereditary ruler with his tribal chiefs.', '世袭统治者与诸部落首领共治。')
TGV = g('D', 'Rule of a town chief over his kin and clients.', '城镇首领对其族人与依附者之统治。')
WEAK = g('D', 'Civil war, murders and short reigns.', '内战、仇杀与短暂在位。')
TRUC = CC(PEARL, SMALLM, CU, TC, KGV, SC)
RT = {}
RT[SHD] = [CC(OAS, SMALLM, CU, TC, TGV, SC), CC(OAS, SMALLM, CU, TC, WEAK, SC), CC(OAS, SMALLM, CU, TC, TGV, SC)]
RT[QAS] = [CC(g('C', 'Highland farming under war.', '战时之高原农业。'), g('B', 'Drove the Ottoman army out of Yemen.', '逐奥斯曼军出也门。'), CU, TC, g('C', 'The imam\'s call and tribal levies.', '伊玛目之号召与部落征兵。'), SC),
           CC(g('B', 'Mocha\'s coffee monopoly drew European and Indian traders.', '穆哈咖啡垄断吸引欧洲与印度商人。'), g('B', 'Conquered Yemen from Asir to Zafar.', '征服自阿西尔至佐法尔之也门。'),
              g('B', 'Zaydi scholarship and the Sana\'a mosques.', '栽德派学术与萨那诸清真寺。'), TC, g('B', 'The strongest Zaydi state with governors over the provinces.', '最强之栽德派国家，设诸省总督。'),
              g('D', 'Harsh laws on Jews; the Mawza exile.', '苛待犹太人；毛扎流放。')),
           CC(g('B', 'Coffee trade continued, then declined.', '咖啡贸易延续而后衰落。'), LOCW, g('B', 'Traditionist scholarship (al-Shawkani\'s forerunners).', '传述派学术（舒卡尼之先驱）。'), TC,
              g('C', 'Hereditary imams with a slave army and bureaucracy.', '世袭伊玛目，有奴隶军与官僚。'), SC),
           CC(g('C', 'Coffee trade lost to colonial plantations.', '咖啡贸易失于殖民地种植园。'), g('D', 'Lost the coast to the Wahhabis and Egypt.', '沿海失于瓦哈比派与埃及。'),
              g('B', 'Al-Shawkani\'s scholarship.', '舒卡尼之学术。'), TC, WEAK, SC)]
RT[YAR] = [CC(g('C', 'Falaj farming and the Muscat trade.', '法拉吉灌溉农业与马斯喀特贸易。'), g('B', 'Expelled the Portuguese from Muscat.', '逐葡萄牙人于马斯喀特。'), CU, TC,
              g('C', 'Elected imams with tribal support.', '部落支持下推举之伊玛目。'), SC),
           CC(g('B', 'Indian Ocean trade and East African ports.', '印度洋贸易与东非港口。'), g('B', 'A fleet that took Mombasa (1698).', '取蒙巴萨（1698年）之舰队。'),
              g('B', 'Jabrin castle and Ibadi scholarship.', '贾布林堡与伊巴德派学术。'), TC, KGV, SC),
           CC(g('C', 'Trade disrupted by civil war.', '贸易为内战所扰。'), g('D', 'Civil war and Persian invasions.', '内战与波斯入侵。'), CU, TC, WEAK, g('D', 'War and occupation.', '战争与占领。'))]
RT[DIR] = [CC(OASB, LOCW, g('C', 'The Wahhabi reform preached from Diriyah.', '自迪里耶传播之瓦哈比改革。'), TC, g('C', 'The emir-imam with the scholars.', '埃米尔兼伊玛目与学者共治。'), SC),
           CC(OASB, g('B', 'Conquered Najd and al-Hasa.', '征服纳季德与哈萨。'), g('B', 'Wahhabi scholarship spread across Arabia.', '瓦哈比学术传遍阿拉伯半岛。'), TC,
              g('C', 'Governors and zakat collectors in the conquered towns.', '于所征服城镇设总督与天课征收者。'), SC),
           CC(g('C', 'Zakat and pilgrimage revenues.', '天课与朝觐收入。'), g('B', 'Held most of Arabia until defeated by Egypt.', '据阿拉伯半岛大部，至败于埃及。'),
              g('C', 'Destruction of shrines and tombs.', '毁圣陵与墓。'), TC, g('C', 'Governors over Arabia from Diriyah.', '自迪里耶遣总督治阿拉伯。'), g('D', 'The sack of Karbala and forced conformity.', '劫掠卡尔巴拉与强制统一信仰。'))]
RT[OMA] = [CC(g('C', 'Muscat\'s trade recovered.', '马斯喀特贸易恢复。'), LOCW, CU, TC, KGV, SC),
           CC(g('B', 'Gwadar, Bandar Abbas and the Gulf carrying trade.', '瓜达尔、阿巴斯港与海湾转运贸易。'), LOCW, CU, TC, KGV, SC),
           CC(g('B', 'Zanzibar\'s cloves and the Indian Ocean trade.', '桑给巴尔丁香与印度洋贸易。'), g('B', 'A fleet and garrisons from the Gulf to Kilwa.', '自海湾至基尔瓦之舰队与驻军。'),
              CU, TC, KGV, g('D', 'The East African slave trade.', '东非奴隶贸易。'))]
RT[KUW] = [CC(PEARL, SMALLM, CU, TC, KGV, SC), CC(g('C', 'Pearling, boat-building and caravans.', '采珠、造船与商队。'), SMALLM, CU, TC, KGV, SC),
           CC(g('C', 'Pearling and trade.', '采珠与贸易。'), SMALLM, CU, TC, KGV, SC),
           CC(g('B', 'Oil wealth and a sovereign fund (1953 origins).', '石油财富与主权基金（源自1953年）。'), g('D', 'Small army; overrun in 1990.', '军力弱小；1990年被攻陷。'),
              g('C', 'Press and theatre lively for the Gulf.', '报刊与戏剧于海湾较活跃。'), g('B', 'Modern infrastructure and desalination.', '现代基础设施与海水淡化。'),
              g('C', 'Elected assembly, suspended 1976–1981 and 1986.', '民选议会，1976—1981与1986年被中止。'), g('B', 'Free welfare and education for citizens.', '公民享免费福利与教育。')),
           CC(g('B', 'Oil revenues rebuilt the economy.', '石油收入重建经济。'), g('D', 'Relies on the US alliance.', '依赖美国同盟。'), CU, g('B', 'Modern infrastructure.', '现代基础设施。'),
              g('C', 'Restored assembly with frequent clashes.', '恢复议会，冲突频仍。'), g('B', 'Welfare state for citizens.', '公民之福利国家。')),
           CC(g('B', 'High income from oil.', '石油高收入。'), g('D', 'A small force under US protection.', '美国保护下之小型军队。'), CU, g('B', 'Modern infrastructure.', '现代基础设施。'),
              g('C', 'Repeated dissolutions; assembly suspended 2024.', '议会屡被解散；2024年被中止。'), g('B', 'Welfare state; bidoon and migrants excluded.', '福利国家；无国籍者与移民被排除。'))]
RT[ABD] = [CC(PEARL, SMALLM, CU, TC, KGV, SC), CC(PEARL, LOCW, CU, TC, KGV, SC)]
RT[BHR] = [CC(g('C', 'Pearling and the transit trade.', '采珠与转口贸易。'), SMALLM, CU, TC, WEAK, SC), CC(g('C', 'Pearling and the Manama market.', '采珠与麦纳麦市场。'), SMALLM, CU, TC, WEAK, SC)]
RT[NAJ] = [CC(OASB, LOCW, g('C', 'Wahhabi scholarship revived at Riyadh.', '利雅得复兴瓦哈比学术。'), TC, KGV, SC),
           CC(g('C', 'Zakat from al-Hasa and tribute from the Gulf.', '哈萨之天课与海湾之贡。'), g('B', 'Held Najd and al-Hasa; tribute from Bahrain.', '据纳季德与哈萨；巴林纳贡。'), CU, TC,
              g('C', 'Governorships divided among Faisal\'s sons.', '诸省分予费萨尔诸子。'), SC),
           CC(OASB, g('D', 'Civil war; lost al-Hasa and Riyadh.', '内战；失哈萨与利雅得。'), CU, TC, WEAK, SC)]
RT[SHM] = [CC(g('C', 'Ha\'il on the pilgrim and Iraq caravan routes.', '哈伊勒位于朝觐与伊拉克商路之上。'), LOCW, CU, TC, KGV, SC),
           CC(g('C', 'Caravan trade and tribute of Najd.', '商队贸易与纳季德之贡。'), g('B', 'Defeated the Saudis at Mulayda.', '于穆莱达败沙特家族。'), CU, TC, KGV, SC),
           CC(OASB, g('C', 'Lost to Ibn Saud; won at Jarrab.', '败于伊本·沙特；胜于贾拉卜。'), CU, TC, WEAK, SC)]
RT[KTH] = [CC(g('C', 'Wadi farming and the Shihr frankincense trade.', '河谷农业与希赫尔乳香贸易。'), LOCW, CU, TC, KGV, SC),
           CC(g('C', 'Ports of Shihr and Zafar; Kathiri coinage.', '希赫尔与佐法尔之港；卡西里钱币。'), g('C', 'Firearms adopted; ruled Zafar to Shabwa.', '采用火器；据佐法尔至舍卜沃。'),
              g('B', 'Tarim\'s Ba \'Alawi scholarship flourished.', '塔里姆之巴阿拉维学术兴盛。'), TC, KGV, SC),
           CC(g('C', 'Wadi farming.', '河谷农业。'), VAS, g('B', 'Tarim\'s scholars and mosques.', '塔里姆之学者与清真寺。'), TC, WEAK, SC)]
RT[SEI] = [CC(g('C', 'Remittances from the Hadrami diaspora in Java.', '爪哇哈德拉米侨民之侨汇。'), LOCW, g('B', 'Tarim\'s religious schools.', '塔里姆之宗教学校。'), TC, KGV, SC)]
RT[LAH] = [CC(g('C', 'Aden\'s port and Lahij farming.', '亚丁港与拉赫季农业。'), LOCW, CU, TC, KGV, SC), CC(g('C', 'Aden\'s trade declining.', '亚丁贸易衰退。'), LOCW, CU, TC, KGV, SC)]
RT[QUA] = [CC(g('C', 'The ports of Shihr and Mukalla; Hyderabad money.', '希赫尔与穆卡拉之港；海得拉巴之资财。'), g('C', 'Took Shihr and Mukalla with paid troops.', '以领饷部队取希赫尔与穆卡拉。'), CU, TC, KGV, SC)]
RT[QSM] = [CC(g('C', 'Pearling and seaborne trade on both shores.', '两岸之采珠与海上贸易。'), g('B', 'A fleet that fought Oman and the Company.', '与阿曼及东印度公司交战之舰队。'), CU, TC, KGV, SC),
           CC(PEARL, SMALLM, CU, TC, KGV, SC)]
RT[RAK] = [TRUC]
RT[UAQ] = [TRUC]
RT[AJM] = [TRUC]
RT[DUB] = [CC(g('C', 'Pearling and a growing creek trade.', '采珠与日盛之溪港贸易。'), SMALLM, CU, TC, KGV, SC)]
RT[ASR] = [CC(g('C', 'Terraced farming of the highlands.', '高原梯田农业。'), g('C', 'Raided Tihama and resisted Egypt.', '袭帖哈麦，抵抗埃及。'), CU, TC, KGV, SC),
           CC(g('C', 'Terraced farming and Tihama ports.', '梯田农业与帖哈麦港口。'), g('C', 'Took Hodeidah; fell to the Ottomans.', '取荷台达；终为奥斯曼所灭。'), CU, TC, KGV, SC)]
RT[QTR] = [CC(PEARL, SMALLM, CU, TC, KGV, SC), CC(PEARL, g('C', 'Defeated the Ottomans at al-Wajbah.', '于瓦杰巴败奥斯曼军。'), CU, TC, KGV, SC)]
RSRC = {SHD: SHSRC, QAS: QSRC, YAR: YSRC, DIR: DSRC, OMA: OSRC, KUW: KSRC, ABD: ABSRC, BHR: BHSRC, NAJ: NSRC, SHM: JSRC, KTH: KTSRC, SEI: SEISRC, LAH: LHSRC, QUA: QUSRC,
        QSM: QMSRC, RAK: RKSRC, UAQ: UQSRC, AJM: AJSRC, DUB: DUSRC, ASR: ASSRC, QTR: QTSRC}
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
