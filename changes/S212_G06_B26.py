"""S212 — S3-G06-B26: Arabia, Türkiye, Iran and the Caucasus, 1856–present.
Legacy polities checked, re-phased and sourced: the Sultanate of Oman (P01015), the Kingdom of Saudi Arabia (P01050), the Idrisid Emirate of Asir (P01053),
the Sheikdom of Upper Asir (P01066), the Azerbaijan Democratic Republic (P01070), the First Republic of Armenia (P01071), the Democratic Republic of Georgia
(P01072), the Kingdom of Yemen (P01081), the Government of the Grand National Assembly (P01415), the Republic of Türkiye (P01089), the Imperial State of Iran
(P01094) and the Kingdom of Iraq (P01100). The Sharifate of Mecca (P01067, in the plan) was treated in B18 (S203 D2). Added: the Imamate of Oman 1913–1955 (D2).
Tested and recorded: the Sheikhdom of Mohammerah (C242), the Persian Socialist Soviet Republic (C250), the Kingdom of Kurdistan (C252, D4), the Republic of Ararat (C256).
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S212-G06-B26.md. Template: changes/S211_G06_B25.py.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Saudi Arabia under the Treaty of Darin (P01050): 'a' a dependency gap 1915–1927 (art. III barred Ibn Saud from any correspondence, agreement or treaty with a
     foreign power: T1, as the Gulf Exclusive Agreements; ended by the Treaty of Jeddah, 20 May 1927) | 'b' no gap (Darin read as a limit; one span from 1902).
  D2 Imamate of Oman 1913–1955 (C243): 'a' added (the elected imams governed the interior with their own walis, courts, forces and revenue; the Treaty of Seeb
     barred the sultan from its internal affairs) | 'b' recorded i1 (autonomy within the sultanate, whose sovereignty Seeb recognised).
  D3 Government of the Grand National Assembly (P01415): 'a' kept apart from the Republic of Türkiye (an assembly government formally loyal to the sultan-caliph
     until November 1922; the republic of 1923 created the presidency; separate articles) | 'b' merged into P01089 as one polity from 1920.
  D4 Kingdom of Kurdistan (C252): 'a' recorded defer (Sulaymaniyah November 1922 – July 1924 with a British reoccupation in 1923 whose length was not read) |
     'b' added 1922–1924.
  D5 Start of the Kingdom of Yemen (P01081): 'a' 1918 (Ottoman withdrawal), nominal start 1911 (Treaty of Daan) | 'b' 1911.

Run from the repo root:  python changes/S212_G06_B26.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S212')
OMN, SAU, IDR, UAS, ADR, ARM, GEO, YEM, GNA, TUR, IRN, IRQ = ('P01015', 'P01050', 'P01053', 'P01066', 'P01070', 'P01071', 'P01072', 'P01081', 'P01415',
                                                             'P01089', 'P01094', 'P01100')
LEGA = [OMN, SAU, IDR, UAS, ADR, ARM, GEO, YEM, GNA, TUR, IRN, IRQ]
DATE = '2026-11-18'
W = 'enwiki'
WA = 'reg.west_asia'
OTT, UK, USSR, RSFSR, QAJ, HEJ, ASR_AIDH, YAR_, IRQ_R, IRN_R, YAR, OMA_E, JOR, EGY_K, GRC, CYP, SHM = (
    'P00621', 'P00859', 'P01087', 'P01068', 'P00903', 'P01067', 'P01995', 'P01188', 'P01155', 'P01275', 'P01188', 'P00882', 'P01119', 'P01086', 'P00979',
    'P01171', 'P00983')
TAG = ('S3-G06-B26 (S212): ', 'S3-G06-B26（S212）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

DARIN, QAS, QOM, ESIB, QKH, UYEM, UIRQ, BGNA, YEN, ARCH, BPAH, HIRQ, JAM, RYOM, CSSA = (
    'qdl_darin_treaty_1915', 'qdl_aitchison_asir_1926', 'qdl_britain_oman_1750', 'encyclopedia_com_sib', 'qdl_khazal', 'uca_dadm_north_yemen', 'uca_dadm_iraq',
    'britannica_gna', 'yenen_proclamation_republic', 'archontology_turkey_polity', 'britannica_pahlavi', 'history_com_iraq_1932', 'jamnews_1918_republics',
    'royalark_oman', 'countrystudies_saudi')
for args in [
        (DARIN, 'Qatar Digital Library, India Office Records: text of the treaty between the British Government and Bin Saud, 26 December 1915 (File 2182/1913 Pt 5 and "Memorandum on British Commitments to Bin Saud"; read through search extracts)',
         'https://www.qdl.qa/en/archive/81055/vdc_100023666293.0x000010', DATE,
         'Search extracts: art. III: "Bin Saud hereby agrees and promises to refrain from entering into any correspondence, agreement or Treaty with any Foreign Nation or Power"; art. IV: '
         'no cession, sale, mortgage or concession without British consent; signed 26 December 1915 (18 Safar 1334), ratified 1916.'),
        (QAS, 'Qatar Digital Library, File 3939/1926 Pt 3 "Revision of Aitchison\'s Treaties: Aden and Arabia Sections" and the Foreign Office files on Asir (read through search extracts)',
         'https://www.qdl.qa/en/archive/81055/vdc_100074465384.0x000081', DATE,
         'Search extracts: a treaty of friendship with Saiyid Mohammed bin Ali (1915); "In 1923 Saiyid Mohammed bin Ali died. The Idrisi tribes elected his eldest son, Ali"; the agreement of 21 '
         'October 1926 establishing the suzerainty of Ibn Saud over Asir, whose article 6 reserved the administration to Sayyid al-Hasan; the administration and finances handed to Ibn Saud in October 1930.'),
        (QOM, 'Qatar Digital Library, "A Close Relationship: Britain and Oman since 1750" (read through search extracts)', 'https://www.qdl.qa/en/close-relationship-britain-and-oman-1750', DATE,
         'Search extracts: following the siege of Muscat (1913–20), the British-brokered Treaty of Sib (1920) recognised the Imamate as the de facto authority in the interior of Oman; the Muscat '
         'and Oman Field Force occupied Nizwa in December 1955.'),
        (ESIB, 'Encyclopedia.com (Encyclopedia of the Modern Middle East and North Africa), "Sib, Treaty of (1920)" (read through a search extract)',
         'https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/sib-treaty-1920', DATE,
         'Search extract: a British-mediated undertaking signed 25 September 1920 by the rival sultanate and imamate governments in Oman; ending seven years of warfare, it recognised both regimes\' '
         'mutual autonomy and initiated a peace lasting until 1955.'),
        (QKH, 'Qatar Digital Library, "The Shaikh who Lost his Shaikhdom: Khaz\'al al-Ka\'bi of Mohammerah" and File 29/6 "British Relations with Khazal" (read through search extracts)',
         'https://www.qdl.qa/en/shaikh-who-lost-his-shaikhdom-khaz%E2%80%99al-al-ka%E2%80%98b%C4%AB-mohammerah', DATE,
         'Search extracts: the centralising government in Tehran could not tolerate Mohammerah\'s relative independence; after an unsuccessful uprising Khaz\'al was detained by Reza Khan in April 1925.'),
        (UYEM, 'University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Kingdom of Yemen/Yemen Arab Republic/North Yemen (1918–1990)" (read through a search extract)',
         'https://uca.edu/politicalscience/dadm-project/middle-eastnorth-africapersian-gulf-region/north', DATE,
         'Search extract: Imam Yahya declared the independence of northern Yemen from the Ottoman Empire on 30 October 1918; in 1926 he declared himself king.'),
        (UIRQ, 'University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Iraq (1932–present)" (read through a search extract)',
         'https://uca.edu/politicalscience/dadm-project/middle-eastnorth-africapersian-gulf-region/iraq-1932-present', DATE,
         'Search extract: Nuri al-Sa\'id resigned on 27 October 1932 and Naji Shawkat formed a government on 3 November 1932; Rashid Ali Gaylani from 20 March 1933; Jamil al-Madfa\'i from 9 November 1933; '
         'the Arab Union of Jordan and Iraq agreed on 14 February 1958.'),
        (BGNA, 'Encyclopaedia Britannica, "Grand National Assembly" and "Turkey: History" (read through search extracts)', 'https://www.britannica.com/topic/Grand-National-Assembly-Turkish-history', DATE,
         'Search extracts: Mustafa Kemal convened the Grand National Assembly in Ankara on 23 April 1920; the Assembly abolished the sultanate on 1 November 1922; when the republic was proclaimed on '
         '29 October 1923, İsmet became prime minister.'),
        (YEN, 'Alp Yenen, "The Proclamation of the Republic" (Leiden University Scholarly Publications; read through a search extract)', 'https://scholarlypublications.universiteitleiden.nl/access/item%3A3656136/view', DATE,
         'Search extract: the Assembly was founded on 23 April 1920 as a revolutionary parliament with legislative and executive powers; in content the proclamation of 29 October 1923 was not a '
         'foundational document but a series of amendments to the Law on the Fundamental Order (Teşkilât-ı Esasiye Kanunu).'),
        (ARCH, 'Archontology.org, "Turkey: Polity Style 1921–2025" (read through a search extract)', 'https://archontology.org/nations/turkey/01_polity.php', DATE,
         'Search extract: 23 April 1920 the Grand National Assembly is constituted at Ankara; 29 October 1923 Turkey is proclaimed a republic under art. 1 of the amended Fundamental Laws of 1921.'),
        (BPAH, 'Encyclopaedia Britannica, "Pahlavi dynasty" and "How did Reza Shah Pahlavi come to power?" (read through search extracts)', 'https://www.britannica.com/topic/Pahlavi-dynasty', DATE,
         'Search extracts: in 1925 the Majles deposed the absentee monarch and a constituent assembly elected Reza Khan as shah, vesting sovereignty in the Pahlavi dynasty (Reza Shah 1925–41, '
         'Mohammad Reza 1941–79).'),
        (HIRQ, 'HISTORY.com, "Iraq wins independence" (read through a search extract)', 'https://www.history.com/this-day-in-history/october-3/iraq-wins-independence', DATE,
         'Search extract: a Hashemite monarchy was organised under British protection in 1921, and on 3 October 1932 the kingdom of Iraq was granted independence with its admission to the League of Nations.'),
        (JAM, 'JAMnews, "What Azerbaijan, Armenia and Georgia did in 1918 when they became independent republics" (read through a search extract)', 'https://jam-news.net/what-azerbaijan-armenia-and-georgia-did-100-years-ago-when-they-became-independent-republics/', DATE,
         'Search extract: the Georgian Democratic Republic was declared on 26 May 1918 and the Azerbaijan Democratic Republic and the Republic of Armenia on 28 May 1918; the Azerbaijani republic lasted '
         'until 28 April 1920, when the 11th Red Army took Baku; the Armenian republic lasted to December 1920.'),
        (RYOM, 'RoyalArk, "Oman: the Al Bu Said dynasty" genealogy pages (read through a search extract)', 'https://www.royalark.net/Oman/oman9.htm', DATE,
         'Search extract: Sayyid Tariq bin Taimur, liaison officer in the Jebel Akhdar War 1957–1959, in exile 1962–1970, Prime Minister 1970–1971; Sultan Taimur bin Faisal of Muscat and Oman.'),
        (CSSA, 'Library of Congress Country Studies, "Saudi Arabia: The Reigns of Saud and Faisal" (read through a search extract)', 'https://countrystudies.us/saudi-arabia/11.htm', DATE,
         'Search extract: during the times he had acted as prime minister for Saud, Faisal strengthened the Council of Ministers and in 1954 created the ministries of commerce and industry and of health.')]:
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

# ------------------------------------------------------------------ 1. Sultanate of Oman (P01015)
OSRC = 'enwiki;' + QOM
OM1 = ('The sultanate of the Al Bu Said at Muscat after the partition of Said bin Sultan\'s realm. Starts on his death (19 October 1856): Thuwaini took Muscat and Oman and Majid '
       'Zanzibar (an equal partition among heirs, which ends the Omani Empire, P00882; Canning Award 1861). The interior tribes made Azzan bin Qais imam at Muscat (1868–1871); Turki bin Said '
       'restored the line of Said bin Sultan. The bond of 1891 barred only the cession of territory to powers other than Britain: a limit, not I2 T1 (standards §2 I2 names Oman 1891), and the '
       'sultans kept their own administration and treaties (the Anglo-French declaration of 1862, the treaty of 1951), although British loans, advisers and officers grew. The interior rose '
       'under an elected imam in 1913 and kept its own government under the Treaty of Seeb (1920) until 1955: the Imamate of Oman (D2 a), not a gap, since the sultan held Muscat and the coast. '
       'Said bin Taimur ruled from Salalah after 1958 and was deposed by his son Qaboos (23 July 1970), who renamed the state the Sultanate of Oman. ' + T_A[0] + '1856 (the Bombay Government\'s '
       'and the Residency\'s records of the succession).')
OM1z = ('赛义德·本·苏丹之领土分治后，布赛义德家族于马斯喀特之苏丹国。其卒（1856年10月19日）为始：苏韦尼得马斯喀特与阿曼，马吉德得桑给巴尔（诸继承人均分，阿曼帝国P00882随之终结；1861年坎宁裁决）。'
        '内陆诸部于马斯喀特立阿赞·本·盖斯为伊玛目（1868—1871年）；图尔基·本·赛义德复赛义德·本·苏丹一系。1891年之约仅禁止向英国以外列强割让领土：属约束，非I2 T1（标准§2 I2明列阿曼1891年），'
        '诸苏丹保有自身行政与缔约（1862年英法宣言，1951年条约），惟英国贷款、顾问与军官日增。内陆于1913年在推举之伊玛目下起事，依《锡卜条约》（1920年）自治至1955年：即阿曼伊玛目国（D2 a），'
        '因苏丹仍据马斯喀特与沿海，不构成中断。赛义德·本·泰穆尔1958年后驻萨拉拉，1970年7月23日为其子卡布斯所废，后者改国号为阿曼苏丹国。' + T_A[1] + '1856年（孟买政府与驻扎官署之继位记录）。')
SPN(OMN, 1, OSRC, OM1, OM1z, start=1856, end='', start_precision='exact', end_precision='')
d.set_polity(OMN, enwiki='Oman', wikidata='Q842', founder_en='Thuwaini bin Said', founder_zh='苏韦尼·本·赛义德', source=W)
rp(OMN, [P(1856, 1871, 'From the partition to Azzan bin Qais', '自分治至阿赞·本·盖斯',
           'From the partition of 1856: Thuwaini\'s murder (1866), Salim bin Thuwaini, the imamate of Azzan bin Qais at Muscat (1868–1871), until Turki bin Said\'s victory (1871).',
           '自1856年分治起：苏韦尼被杀（1866年），萨利姆·本·苏韦尼，阿赞·本·盖斯于马斯喀特称伊玛目（1868—1871年），至图尔基·本·赛义德获胜（1871年）止。'),
         P(1871, 1913, 'Turki and Faisal', '图尔基与费萨尔',
           'From Turki bin Said\'s restoration (1871): the interior revolts, the bond of 1891, the French coaling-station affair (1898–1899), until Faisal bin Turki\'s death (1913).',
           '自图尔基·本·赛义德复位（1871年）起：内陆屡叛，1891年之约，法国加煤站事件（1898—1899年），至费萨尔·本·图尔基卒（1913年）止。'),
         P(1913, 1932, 'Taimur bin Faisal and the imamate revolt', '泰穆尔·本·费萨尔与伊玛目之乱',
           'From Taimur\'s accession (1913): the interior\'s rising under Imam Salim, the Indian Army garrison at Muscat, the Treaty of Seeb (1920), British financial advisers, until his abdication (1932).',
           '自泰穆尔即位（1913年）起：内陆于伊玛目萨利姆下起事，印度军驻马斯喀特，《锡卜条约》（1920年），英国财政顾问，至其退位（1932年）止。'),
         P(1932, 1970, 'Said bin Taimur', '赛义德·本·泰穆尔',
           'From Said bin Taimur\'s accession (1932): the debts paid off, the reoccupation of the interior (1955) and the Jebel Akhdar War, the court at Salalah, oil exports (1967), the Dhofar rebellion, until his deposition (1970).',
           '自赛义德·本·泰穆尔即位（1932年）起：清偿债务，收复内陆（1955年）与绿山战争，驻萨拉拉，石油出口（1967年），佐法尔叛乱，至被废（1970年）止。'),
         P(1970, 2020, 'Qaboos bin Said', '卡布斯·本·赛义德',
           'From the coup of 23 July 1970: the renamed Sultanate of Oman, the end of the Dhofar war (1976), schools, roads and ministries, the Basic Statute (1996), until Qaboos\'s death (2020).',
           '自1970年7月23日政变起：更名阿曼苏丹国，佐法尔战争结束（1976年），兴学校、道路与部会，《国家基本法》（1996年），至卡布斯卒（2020年）止。'),
         P(2020, '', 'Haitham bin Tariq', '海赛姆·本·塔里克',
           'From Haitham\'s accession (11 January 2020): the amended Basic Statute with a crown prince (2021), fiscal reform, to the present.',
           '自海赛姆即位（2020年1月11日）起：修订《国家基本法》并设王储（2021年），财政改革，至今。')], src=OSRC)

# ------------------------------------------------------------------ 1b. Kingdom of Saudi Arabia (P01050; D1 a: a dependency gap 1915–1927)
SSRC = 'enwiki;' + DARIN
SA1 = ('The Third Saudi State of the Al Saud. Starts on 13–15 January 1902, when Abdulaziz bin Abdul Rahman (Ibn Saud) retook Riyadh from the Rashidi governor; as Emir of Riyadh he won '
       'al-Qasim (1904–1906) and took al-Hasa from the Ottomans (1913). The first span ends with the Treaty of Darin (26 December 1915): by art. III Ibn Saud bound himself to "refrain from '
       'entering into any correspondence, agreement or Treaty with any Foreign Nation or Power", and Britain recognised his lands as under its protection (D1 a: T1, as the Gulf '
       'Exclusive Agreements, standards §2 I2). Within 25 years of the Second Saudi State (P00967) under the same house, but historiography numbers it as the Third Saudi State (§3.3 '
       'criterion 4; `restoration_of`). ' + T_A[0] + '1902 (the British Residency and Ottoman reports of the capture of Riyadh).')
SA1z = ('沙特家族之第三沙特国。1902年1月13—15日为始：阿卜杜勒阿齐兹·本·阿卜杜·拉赫曼（伊本·沙特）自拉希德家总督手中收复利雅得；以利雅得埃米尔之身份取卡西姆（1904—1906年），自奥斯曼取哈萨（1913年）。'
        '第一段以《达林条约》（1915年12月26日）终：其第三条规定伊本·沙特“不与任何外国或强国通信、订约或缔结条约”，英国承认其领土受其保护（D1 a：T1，同海湾诸排他协定，标准§2 I2）。'
        '去第二沙特国（P00967）未逾25年且同一家族，然史学编为第三沙特国（§3.3第4项；restoration_of）。' + T_A[1] + '1902年（英国驻扎官与奥斯曼关于收复利雅得之报告）。')
SA2 = ('After a dependency gap (1915–1927: the Treaty of Darin gave Britain the decision of Ibn Saud\'s foreign relations; he kept his government, conquered Ha\'il (1921) and the Hejaz '
       '(1924–1925) and was proclaimed King of the Hejaz on 8 January 1926), the Treaty of Jeddah (20 May 1927) recognised the independence and sovereignty of the King of the Hejaz and of Nejd '
       'and its Dependencies and superseded Darin. The same house and ruler resumed (§3.3a dependency gap). The realms were united as the Kingdom of Saudi Arabia on 23 September 1932 '
       '(renaming within the state, R1 v1.7); the Council of Ministers dates from 1953, the Basic Law from 1992. Mohammed bin Salman has been prime minister since 2022.')
SA2z = ('经依附中断（1915—1927年：《达林条约》使其外交由英国决定；伊本·沙特保有其政府，取哈伊勒（1921年）与汉志（1924—1925年），1926年1月8日称汉志国王）后，《吉达条约》（1927年5月20日）承认汉志与内志及其属地国王之'
        '独立与主权，并取代《达林条约》。同一家族与统治者复为独立（§3.3a依附中断）。1932年9月23日诸领合为沙特阿拉伯王国（国内更名，R1 v1.7）；1953年设内阁，1992年颁《基本法》。'
        '穆罕默德·本·萨勒曼2022年起任首相。')
SPN(SAU, 1, SSRC, SA1, SA1z, start=1902, end='', start_precision='exact', end_precision='')
d.add_gap(SAU, last_year=1915, resume_year=1927, source=SSRC, reason_en='D1 a: the Treaty of Darin (T1) to the Treaty of Jeddah', note_en=SA2, note_zh=SA2z)
d.set_span(SAU, 1, end_precision='exact', certainty='probable', source=SSRC)
d.set_span(SAU, 2, start_precision='exact', certainty='probable', source='enwiki')
d.set_polity(SAU, enwiki='Saudi Arabia', wikidata='Q851', founder_en='Abdulaziz bin Abdul Rahman Al Saud', founder_zh='阿卜杜勒阿齐兹·本·阿卜杜·拉赫曼·阿勒沙特', source=W)
rp(SAU, [P(1902, 1913, 'Emirate of Riyadh', '利雅得酋长国',
           'From the recapture of Riyadh (1902): the war with Ibn Rashid, al-Qasim, Rawdat Muhanna (1906), the first Ikhwan settlements, until the conquest of al-Hasa (1913).',
           '自收复利雅得（1902年）起：与伊本·拉希德之战，卡西姆，拉乌达特穆汉纳（1906年），首批伊赫万定居点，至征服哈萨（1913年）止。'),
         P(1913, 1915, 'Emirate of Nejd and Hasa', '内志与哈萨酋长国',
           'From the conquest of al-Hasa (1913): the Ottoman convention of 1914, Jarrab (January 1915), until the Treaty of Darin (December 1915).',
           '自征服哈萨（1913年）起：1914年与奥斯曼之协定，贾拉卜之战（1915年1月），至《达林条约》（1915年12月）止。'),
         P(1927, 1953, 'Abdulaziz\'s kingdom', '阿卜杜勒阿齐兹之王国',
           'From the Treaty of Jeddah (1927): the Ikhwan revolt (1927–1930), the Kingdom of Saudi Arabia (1932), the Saudi–Yemeni war (1934), oil at Dammam (1938), until Abdulaziz\'s death (1953).',
           '自《吉达条约》（1927年）起：伊赫万叛乱（1927—1930年），沙特阿拉伯王国（1932年），沙特—也门战争（1934年），达曼出油（1938年），至阿卜杜勒阿齐兹卒（1953年）止。'),
         P(1953, 1964, 'Reign of Saud', '沙特国王时期',
           'From Saud\'s accession (1953): the Council of Ministers, Faisal\'s premierships (1954–1960, 1962–1964), the rivalry with Nasser, until Saud\'s deposition (1964).',
           '自沙特即位（1953年）起：内阁，费萨尔两度任首相（1954—1960年、1962—1964年），与纳赛尔相争，至沙特被废（1964年）止。'),
         P(1964, 1975, 'Reign of Faisal', '费萨尔国王时期',
           'From Faisal\'s accession (1964): the first development plans, the Yemen civil war, the oil embargo (1973), until Faisal\'s assassination (1975).',
           '自费萨尔即位（1964年）起：首批发展计划，也门内战，石油禁运（1973年），至费萨尔遇刺（1975年）止。'),
         P(1975, 2005, 'Khalid and Fahd', '哈立德与法赫德',
           'From Khalid\'s accession (1975): the oil boom, the Grand Mosque seizure (1979), Fahd (1982), the Gulf War (1990–1991), the Basic Law (1992), until Fahd\'s death (2005).',
           '自哈立德即位（1975年）起：石油繁荣，禁寺围困事件（1979年），法赫德（1982年），海湾战争（1990—1991年），《基本法》（1992年），至法赫德卒（2005年）止。'),
         P(2005, 2015, 'Reign of Abdullah', '阿卜杜拉国王时期',
           'From Abdullah\'s accession (2005): the first municipal elections, the Allegiance Council (2006), the Arab Spring, until his death (2015).',
           '自阿卜杜拉即位（2005年）起：首次市政选举，效忠委员会（2006年），阿拉伯之春，至其卒（2015年）止。'),
         P(2015, '', 'Reign of Salman', '萨勒曼国王时期',
           'From Salman\'s accession (2015): the war in Yemen, Vision 2030 (2016), Mohammed bin Salman as crown prince (2017) and prime minister (2022), to the present.',
           '自萨勒曼即位（2015年）起：也门战争，“2030愿景”（2016年），穆罕默德·本·萨勒曼任王储（2017年）与首相（2022年），至今。')], src=SSRC)

# ------------------------------------------------------------------ 1c. Idrisid Emirate of Asir (P01053)
ISRC = 'enwiki;' + QAS
ID1 = ('The emirate of the Idrisi sayyids in Tihamat Asir, with its capital at Sabya. Starts in 1907, when Muhammad ibn Ali al-Idrisi, grandson of the founder of the Idrisiyya order, '
       'won the allegiance of the Tihama tribes against the Ottomans (proclaimed imam in December 1908); the Ottomans made him qaimmaqam (1910, al-Hafa\'ir) without ruling his tribes. '
       'His treaty of friendship with Britain (April 1915) was an alliance, not a protectorate (I2 T1 limits); he took the Farasan Islands, al-Luhayyah (1919) and Hodeidah (1921). After '
       'his death (March 1923; enwiki\'s article gives 1920 in one place, the QDL treaty file 1923) his son Ali and his brother al-Hasan fought over the succession while Yemen took Hodeidah '
       '(1925). Ends with the Treaty of Mecca (21 October 1926), by which al-Hasan placed his territories under Ibn Saud\'s protection and foreign relations (I2 T1). Nominal end: 1930 (al-Hasan '
       'handed the administration and finances to Ibn Saud, October 1930; annexed under the Treaty of Taif, 1934). ' + T_A[0] + '1909 (Ottoman and British reports of the Idrisi rising).')
ID1z = ('伊德里斯家族赛义德于提哈迈阿西尔之酋长国，都萨卜亚。1907年为始：伊德里西教团创立者之孙穆罕默德·本·阿里·伊德里西得提哈迈诸部效忠以抗奥斯曼（1908年12月称伊玛目）；奥斯曼授其县长之职（1910年，哈法伊尔），未能统治其部众。'
        '其与英国之友好条约（1915年4月）为同盟，非保护国（I2 T1之约束）；取法拉桑群岛、卢海亚（1919年）与荷台达（1921年）。其卒（1923年3月；英文维基条目一处作1920年，卡塔尔数字图书馆条约档案作1923年）后，其子阿里与其弟哈桑争位，'
        '也门取荷台达（1925年）。以《麦加条约》（1926年10月21日）终：哈桑将其领土置于伊本·沙特保护之下，外交归之（I2 T1）。名义终止：1930年（1930年10月哈桑将行政与财政交予伊本·沙特；1934年依《塔伊夫条约》被兼并）。'
        + T_A[1] + '1909年（奥斯曼与英国关于伊德里斯起事之报告）。')
SPN(IDR, 1, ISRC, ID1, ID1z, start=1907, end=1926, start_precision='circa', end_precision='exact')
d.set_polity(IDR, enwiki='Emirate of Asir', wikidata='Q1656908', founder_en='Muhammad ibn Ali al-Idrisi', founder_zh='穆罕默德·本·阿里·伊德里西', source=W)
rp(IDR, [P(1907, 1926, 'The Idrisi emirate', '伊德里斯酋长国',
           'From the Idrisi rising (1907): the war with the Ottomans, the British alliance (1915), Hodeidah (1921–1925), the succession war after Muhammad\'s death (1923), until the Treaty of Mecca (1926).',
           '自伊德里斯起事（1907年）起：与奥斯曼之战，与英国结盟（1915年），据荷台达（1921—1925年），穆罕默德卒（1923年）后之继位之争，至《麦加条约》（1926年）止。')], src=ISRC)

# ------------------------------------------------------------------ 1d. Sheikdom of Upper Asir (P01066)
UASRC = 'enwiki'
UA1 = ('The sheikhdom of Hasan bin Ali al-Aidh at Abha in the Asir highlands. Starts in August 1916, when al-Aidh, Ottoman governor of Abha since 1911 and a descendant of the Al Aidh emirs '
       '(P01995, 1823–1872), made Upper Asir independent as Ottoman rule collapsed, probably with Hejazi help. A restoration of the house after 44 years, beyond the 25-year limit: a new polity '
       'linked by `restoration_of` (§3.3). The Idrisi obtained his adherence in March 1919 (a vassalage that ended when the Idrisi envoy was expelled in December 1919). Ends in 1920, when Saudi '
       'troops under Faisal bin Abdulaziz defeated al-Aidh near Abha (April–May 1920) and Ibn Saud and the Idrisi partitioned the highland tribes. ' + T_A[0] + '1916 (the Arab Bureau reports).')
UA1z = ('哈桑·本·阿里·阿伊德于阿西尔高原艾卜哈之酋长国。1916年8月为始：阿伊德自1911年为奥斯曼之艾卜哈总督，乃阿伊德家族诸埃米尔（P01995，1823—1872年）之后裔，趁奥斯曼统治崩溃宣布上阿西尔独立，或得汉志之助。'
        '本家相隔44年复立，逾25年之限：为新政权，以restoration_of相连（§3.3）。1919年3月伊德里斯得其归附（1919年12月伊德里斯使者被逐，附庸关系遂止）。1920年终：费萨尔·本·阿卜杜勒阿齐兹率沙特军于艾卜哈附近败阿伊德（1920年4—5月），'
        '伊本·沙特与伊德里斯瓜分高原诸部。' + T_A[1] + '1916年（阿拉伯局报告）。')
SPN(UAS, 1, UASRC, UA1, UA1z, start=1916, end=1920, start_precision='exact', end_precision='exact')
d.set_polity(UAS, enwiki='Sheikdom of Upper Asir', wikidata='Q138327013', founder_en='Hasan bin Ali al-Aidh', founder_zh='哈桑·本·阿里·阿伊德', source=W)
rp(UAS, [P(1916, 1920, 'Hasan bin Ali al-Aidh', '哈桑·本·阿里·阿伊德',
           'From the independence of Upper Asir (1916): the adherence to the Idrisi (1919), the battles of Murtaza and Muhail (1920), until the Saudi conquest of Abha (1920).',
           '自上阿西尔独立（1916年）起：归附伊德里斯（1919年），穆尔塔扎与穆哈伊勒之战（1920年），至沙特取艾卜哈（1920年）止。')], src=UASRC)

# ------------------------------------------------------------------ 1e. The Caucasian republics (P01070, P01071, P01072)
CSRC = 'enwiki;' + JAM
AD1 = ('The Azerbaijan Democratic Republic, proclaimed by the Azerbaijani National Council at Tiflis on 28 May 1918 after the Transcaucasian Federation dissolved (C247, i3). Seated at Ganja '
       'until Ottoman and Azerbaijani troops took Baku (September 1918); the British commander at Baku (November 1918 – August 1919) recognised its government, which kept its administration and '
       'foreign relations (troops present by agreement are not I2 T2). A parliament opened on 7 December 1918 and gave women the vote. Ends on 28 April 1920, when the 11th Red Army took Baku and '
       'an Azerbaijan Soviet Socialist Republic was proclaimed. ' + T_A[0] + '1918 (the National Charter of 28 May 1918).')
AD1z = ('阿塞拜疆民主共和国，外高加索联邦解体（C247，i3）后，1918年5月28日由阿塞拜疆国民议会于梯弗里斯宣布成立。初驻甘贾，至奥斯曼与阿塞拜疆军取巴库（1918年9月）；驻巴库之英国指挥官（1918年11月—1919年8月）承认其政府，'
        '其仍保有行政与外交（依约驻军不构成I2 T2）。1918年12月7日开议会，予妇女投票权。1920年4月28日终：第十一红军取巴库，宣布成立阿塞拜疆苏维埃社会主义共和国。' + T_A[1] + '1918年（1918年5月28日之《国民宪章》）。')
SPN(ADR, 1, CSRC, AD1, AD1z, start=1918, end=1920, start_precision='exact', end_precision='exact')
d.set_polity(ADR, enwiki='Azerbaijan Democratic Republic', wikidata='Q206411', founder_en='Mammad Amin Rasulzade', founder_zh='穆罕默德·阿明·拉苏尔扎德', source=W)
rp(ADR, [P(1918, 1920, 'The parliamentary republic', '议会共和国',
           'From the declaration of independence (28 May 1918): the Battle of Baku, the parliament of December 1918, the war with Armenia over Karabakh and Zangezur, until the Red Army\'s capture of Baku (April 1920).',
           '自宣布独立（1918年5月28日）起：巴库之战，1918年12月之议会，与亚美尼亚争卡拉巴赫与赞格祖尔之战，至红军取巴库（1920年4月）止。')], src=CSRC)
AR1 = ('The First Republic of Armenia, whose National Council declared itself the supreme authority of the Armenian provinces on 30 May 1918 (retroactive to 28 May). It survived the Ottoman '
       'offensive (Sardarabad, May 1918) and the Treaty of Batum, took Kars (1919) and proclaimed the united Armenia (28 May 1919); the Treaty of Sèvres (1920) was never applied. Ends on 2 '
       'December 1920, when, after the Turkish invasion and a Soviet ultimatum, the government handed power to a Soviet regime (Alexandropol, 3 December). The February Uprising (February–April '
       '1921) held Yerevan for under a year (§3.3a: no second span). ' + T_A[0] + '1918 (the National Council\'s declaration).')
AR1z = ('亚美尼亚第一共和国，其国民议会于1918年5月30日（溯及5月28日）宣布为亚美尼亚诸省之最高权力。经受奥斯曼攻势（萨尔达拉巴德，1918年5月）与《巴统条约》，取卡尔斯（1919年），宣布统一之亚美尼亚（1919年5月28日）；'
        '《色佛尔条约》（1920年）未得施行。1920年12月2日终：土耳其入侵与苏俄最后通牒之后，政府将权力交予苏维埃政权（亚历山德罗波尔，12月3日）。二月起义（1921年2—4月）据埃里温不足一年（§3.3a：不设第二段）。'
        + T_A[1] + '1918年（国民议会之宣言）。')
SPN(ARM, 1, CSRC, AR1, AR1z, start=1918, end=1920, start_precision='exact', end_precision='exact')
d.set_polity(ARM, enwiki='First Republic of Armenia', wikidata='Q139670', source=W)
rp(ARM, [P(1918, 1920, 'The First Republic', '第一共和国',
           'From independence (May 1918): Sardarabad, the refugee and famine crisis, Kars and the Act of United Armenia (1919), the wars with Georgia, Azerbaijan and Turkey, until the Soviet takeover (December 1920).',
           '自独立（1918年5月）起：萨尔达拉巴德，难民与饥荒，卡尔斯与《统一亚美尼亚法》（1919年），与格鲁吉亚、阿塞拜疆及土耳其之战，至苏维埃接管（1920年12月）止。')], src=CSRC)
GE1 = ('The Democratic Republic of Georgia, declared by the Georgian National Council on 26 May 1918. The German troops of the Poti agreement (May–December 1918) and the British garrison of '
       'Batumi were present by agreement (not I2 T2); the Social Democratic government of Noe Zhordania kept its own administration, army and diplomacy (the Treaty of Moscow with Soviet Russia, '
       '7 May 1920). A Constituent Assembly was elected in February 1919 and adopted a constitution (February 1921). Ends in March 1921, when the Red Army took Tbilisi (25 February) and the '
       'government left Batumi for exile (18 March). ' + T_A[0] + '1918 (the Act of Independence).')
GE1z = ('格鲁吉亚民主共和国，1918年5月26日由格鲁吉亚国民议会宣布成立。依波季协定驻扎之德军（1918年5—12月）与巴统之英国驻军皆为依约驻军（非I2 T2）；诺伊·若尔丹尼亚之社会民主党政府保有自身行政、军队与外交'
        '（1920年5月7日与苏俄之《莫斯科条约》）。1919年2月选出立宪会议，通过宪法（1921年2月）。1921年3月终：红军取第比利斯（2月25日），政府自巴统流亡（3月18日）。' + T_A[1] + '1918年（《独立法令》）。')
SPN(GEO, 1, CSRC, GE1, GE1z, start=1918, end=1921, start_precision='exact', end_precision='exact')
d.set_polity(GEO, enwiki='Democratic Republic of Georgia', wikidata='Q245160', founder_en='Noe Zhordania', founder_zh='诺伊·若尔丹尼亚', source=W)
rp(GEO, [P(1918, 1921, 'The Menshevik republic', '孟什维克共和国',
           'From independence (26 May 1918): the German and British presence, the war with Armenia (1918), the Constituent Assembly (1919), the Treaty of Moscow (1920), until the Red Army invasion (1921).',
           '自独立（1918年5月26日）起：德军与英军之驻扎，与亚美尼亚之战（1918年），立宪会议（1919年），《莫斯科条约》（1920年），至红军入侵（1921年）止。')], src=CSRC)

# ------------------------------------------------------------------ 1f. Kingdom of Yemen (P01081; D5 a: start 1918)
YSRC = 'enwiki;' + UYEM
YE1 = ('The Zaydi imamate-kingdom of the Hamid al-Din, a branch of the Qasimi house. Starts on 30 October 1918, when Imam Yahya, imam since 1904, declared Yemen independent on the Ottoman '
       'withdrawal after Mudros and entered Sana\'a (November 1918). Nominal start: 1911 (the Treaty of Daan gave Yahya the Zaydi highland districts, their courts and qadis under Ottoman '
       'sovereignty, a subsidy and an Ottoman governor at Sana\'a: autonomy, not I1; D5 a). Yahya took the title of king (1926) and gained recognition from Italy (1926) and the Soviet Union '
       '(1928); he lost Asir and Najran to Ibn Saud (Taif, 1934). A member of the United Arab States with the UAR (1958–1961), a confederation without common government. After the revolution of '
       '26 September 1962 the royalist government of Muhammad al-Badr held the northern highlands through the civil war (territory held, not a gap, §3.3a, as the Southern Ming) until the '
       'settlement of 1970. A restoration of the Qasimid imamate after more than 25 years (`restoration_of` P00813). ' + T_A[0] + '1918 (the imam\'s correspondence with Aden and the Ottoman reports).')
YE1z = ('卡西米家族旁支哈米德丁家族之栽德派伊玛目王国。1918年10月30日为始：自1904年为伊玛目之叶海亚于穆德洛斯停战后奥斯曼撤军之际宣布也门独立，入萨那（1918年11月）。'
        '名义起始：1911年（《达安条约》授叶海亚栽德派高原诸县及其法院与法官，然仍在奥斯曼主权之下，领其津贴，萨那有奥斯曼总督：属自治，不合I1；D5 a）。叶海亚称王（1926年），得意大利（1926年）与苏联（1928年）承认；'
        '失阿西尔与纳季兰于伊本·沙特（塔伊夫，1934年）。1958—1961年与阿拉伯联合共和国同属阿拉伯合众国，为无共同政府之邦联。1962年9月26日革命后，穆罕默德·巴德尔之保皇政府于内战中据有北部高原'
        '（据有领土，不构成中断，§3.3a，同南明），至1970年和解。卡西姆伊玛目国相隔逾25年之复立（restoration_of P00813）。' + T_A[1] + '1918年（伊玛目与亚丁之通信及奥斯曼报告）。')
SPN(YEM, 1, YSRC, YE1, YE1z, start=1918, end=1970, start_precision='exact', end_precision='exact', certainty='disputed')
d.set_polity(YEM, enwiki='Kingdom of Yemen', wikidata='Q580188', founder_en='Yahya Muhammad Hamid ed-Din', founder_zh='叶海亚·穆罕默德·哈米德丁', source=W)
rp(YEM, [P(1918, 1948, 'Reign of Imam Yahya', '伊玛目叶海亚时期',
           'From independence (1918): the conquest of Tihama and Hodeidah (1925), the royal title (1926), the wars with the Idrisi, Aden and Saudi Arabia (1934), isolation, until Yahya\'s assassination in the al-Waziri coup (1948).',
           '自独立（1918年）起：征服帖哈麦与荷台达（1925年），称王（1926年），与伊德里斯、亚丁及沙特之战（1934年），闭关，至叶海亚于瓦齐里政变中遇刺（1948年）止。'),
         P(1948, 1962, 'Reign of Imam Ahmad', '伊玛目艾哈迈德时期',
           'From the suppression of the al-Waziri coup (1948): the court at Taiz, the coup of 1955, the United Arab States (1958–1961), until Ahmad\'s death and the revolution of September 1962.',
           '自平定瓦齐里政变（1948年）起：驻塔伊兹，1955年政变，阿拉伯合众国（1958—1961年），至艾哈迈德卒与1962年9月革命止。'),
         P(1962, 1970, 'The royalist imamate in the civil war', '内战中之保皇伊玛目国',
           'From the revolution of 26 September 1962: Muhammad al-Badr\'s royalist government in the northern highlands, Saudi support against the Egyptian army, until the settlement of 1970.',
           '自1962年9月26日革命起：穆罕默德·巴德尔之保皇政府据北部高原，沙特助之以抗埃及军，至1970年和解止。')], src=YSRC)

# ------------------------------------------------------------------ 1g. Government of the Grand National Assembly (P01415; D3 a: kept apart)
GSRC = 'enwiki;' + BGNA + ';' + ARCH
GN1 = ('The government of the Grand National Assembly at Ankara (the "Ankara Government"), styled the State of Turkey in the Law on the Fundamental Order (20 January 1921). Starts on 23 April 1920, '
       'when the deputies who escaped the Allied occupation of Istanbul opened the Assembly at Ankara; its cabinet of acting ministers (vekil) was formed on 3 May 1920. It declared the Istanbul '
       'government unable to govern while professing loyalty to the sultan-caliph, fought the War of Independence against Greece, Armenia, France and the Istanbul forces, signed the treaties of '
       'Moscow, Kars and Ankara (1921), abolished the sultanate (1 November 1922) and signed the Treaty of Lausanne (24 July 1923). Ends with the proclamation of the republic (29 October 1923), '
       'which created the presidency and the republican form by amending the law of 1921 (D3 a: R1, monarchy to republic; separate articles in enwiki). ' + T_A[0] + '1920 (the Assembly\'s proceedings).')
GN1z = ('安卡拉之大国民议会政府（“安卡拉政府”），1921年1月20日《基本组织法》称“土耳其国”。1920年4月23日为始：逃脱协约国占领伊斯坦布尔之议员于安卡拉开议会；1920年5月3日组成代理部长（vekil）内阁。'
        '其宣称伊斯坦布尔政府无力治国而仍自称忠于苏丹兼哈里发，进行独立战争以抗希腊、亚美尼亚、法国与伊斯坦布尔之军，签订莫斯科、卡尔斯与安卡拉诸约（1921年），废苏丹制（1922年11月1日），签订《洛桑条约》（1923年7月24日）。'
        '以宣布共和（1923年10月29日）终：修订1921年之法而设总统、定共和政体（D3 a：R1，君主制转共和制；英文维基分立条目）。' + T_A[1] + '1920年（议会议事录）。')
SPN(GNA, 1, GSRC, GN1, GN1z, start=1920, end=1923, start_precision='exact', end_precision='exact')
d.set_polity(GNA, enwiki='Government of the Grand National Assembly', wikidata='Q2949827', founder_en='Mustafa Kemal', founder_zh='穆斯塔法·凯末尔', source=W)
rp(GNA, [P(1920, 1923, 'War of Independence', '独立战争',
           'From the opening of the Assembly (23 April 1920): the war with Armenia (1920), Sakarya (1921) and the Great Offensive (1922), the abolition of the sultanate (1922), Lausanne, until the proclamation of the republic (1923).',
           '自议会开幕（1920年4月23日）起：与亚美尼亚之战（1920年），萨卡里亚（1921年）与大攻势（1922年），废苏丹制（1922年），洛桑，至宣布共和（1923年）止。')], src=GSRC)

# ------------------------------------------------------------------ 1h. Republic of Türkiye (P01089)
TSRC = 'enwiki;' + BGNA
TU1 = ('The Republic of Türkiye, proclaimed by the Grand National Assembly on 29 October 1923 with Mustafa Kemal as president and Ankara as capital. The caliphate was abolished (1924), the '
       'constitutions of 1924, 1961 and 1982 followed, the single-party regime of the Republican People\'s Party lasted until the multi-party elections of 1946 and 1950, and the army took power '
       'in 1960–1961 and 1980–1983 (with the memorandum of 1971): coups, juntas and new constitutions are phases of the same republic (v1.9). Hatay joined in 1939. The referendum of 2017 '
       'introduced the presidential system (2018). The official English name became "Türkiye" at the United Nations in 2022. ' + T_A[0] + '1923 (the law proclaiming the republic).')
TU1z = ('土耳其共和国，1923年10月29日由大国民议会宣布成立，穆斯塔法·凯末尔为总统，以安卡拉为都。废哈里发制（1924年），相继有1924、1961与1982年宪法，共和人民党一党统治延至1946与1950年之多党选举，'
        '军队于1960—1961年与1980—1983年掌权（1971年有备忘录）：政变、军政府与新宪法皆为同一共和国之阶段（v1.9）。1939年并入哈塔伊。2017年公投定总统制（2018年施行）。2022年联合国英文正式名称改为“Türkiye”。'
        + T_A[1] + '1923年（宣布共和之法）。')
SPN(TUR, 1, TSRC, TU1, TU1z, start=1923, end='', start_precision='exact', end_precision='')
d.set_polity(TUR, enwiki='Turkey', wikidata='Q43', founder_en='Mustafa Kemal Atatürk', founder_zh='穆斯塔法·凯末尔·阿塔图尔克', source=W)
rp(TUR, [P(1923, 1938, 'Atatürk\'s single-party republic', '阿塔图尔克之一党共和国',
           'From the proclamation of the republic (1923): the abolition of the caliphate (1924), the Sheikh Said rebellion (1925), the alphabet and legal reforms, the Republican People\'s Party alone in power, until Atatürk\'s death (1938).',
           '自宣布共和（1923年）起：废哈里发制（1924年），谢赫赛义德叛乱（1925年），文字与法律改革，共和人民党独掌政权，至阿塔图尔克卒（1938年）止。'),
         P(1938, 1950, 'The İnönü years', '伊诺努时期',
           'From İnönü\'s election (1938): Hatay (1939), neutrality in the Second World War, the multi-party system (1946), until the Democrat Party\'s victory (1950).',
           '自伊诺努当选（1938年）起：哈塔伊（1939年），二战中立，多党制（1946年），至民主党胜选（1950年）止。'),
         P(1950, 1960, 'The Democrat Party decade', '民主党十年',
           'From the elections of May 1950: Menderes\'s governments, the Korean War and NATO membership (1952), Marshall aid and growth, the Istanbul pogrom (1955), until the coup of 27 May 1960.',
           '自1950年5月选举起：门德列斯政府，朝鲜战争与加入北约（1952年），马歇尔援助与增长，伊斯坦布尔骚乱（1955年），至1960年5月27日政变止。'),
         P(1960, 1961, 'The National Unity Committee', '民族团结委员会',
           'From the coup of 27 May 1960: military rule under Cemal Gürsel, the trials at Yassıada and the execution of Menderes, the constitution of 1961, until the elected assembly met (October 1961).',
           '自1960年5月27日政变起：杰马尔·居尔塞尔之军政府，亚瑟岛审判与门德列斯被处决，1961年宪法，至民选议会召开（1961年10月）止。'),
         P(1961, 1980, 'The Second Republic', '第二共和',
           'From the constitution of 1961: coalition governments, the memorandum of 1971, the Cyprus intervention (1974), political violence, until the coup of 12 September 1980.',
           '自1961年宪法起：联合政府，1971年备忘录，塞浦路斯干预（1974年），政治暴力，至1980年9月12日政变止。'),
         P(1980, 1983, 'The National Security Council', '国家安全委员会',
           'From the coup of 12 September 1980: Kenan Evren\'s junta, the constitution of 1982, until the elections of November 1983.',
           '自1980年9月12日政变起：凯南·埃夫伦之军政府，1982年宪法，至1983年11月选举止。'),
         P(1983, 2002, 'The Özal era and the 1990s', '厄扎尔时代与1990年代',
           'From the elections of 1983: Özal\'s liberalisation, the PKK insurgency, the customs union with the EU (1996), the memorandum of 1997, the crises of 1999–2001, until the elections of 2002.',
           '自1983年选举起：厄扎尔之自由化，库尔德工人党叛乱，与欧盟之关税同盟（1996年），1997年备忘录，1999—2001年危机，至2002年选举止。'),
         P(2002, 2018, 'The AKP governments', '正义与发展党政府',
           'From the elections of November 2002: the Justice and Development Party governments, EU accession talks (2005), the referendums of 2007 and 2010, the coup attempt (2016), until the presidential system took effect (2018).',
           '自2002年11月选举起：正义与发展党政府，入欧谈判（2005年），2007与2010年公投，未遂政变（2016年），至总统制施行（2018年）止。'),
         P(2018, '', 'The presidential system', '总统制',
           'From the presidential election of June 2018 under the constitution as amended in 2017: the executive presidency, the operations in Syria, the earthquakes of 2023, to the present.',
           '自依2017年修宪于2018年6月举行总统选举起：行政总统制，叙利亚境内之军事行动，2023年地震，至今。')], src=TSRC)

# ------------------------------------------------------------------ 1i. Imperial State of Iran (P01094)
RSRC = 'enwiki;' + BPAH
IR1 = ('The Pahlavi state. Starts in December 1925, when the Majles deposed the Qajars (31 October) and a constituent assembly vested the crown in Reza Khan and his heirs (12–15 December 1925; '
       'crowned 25 April 1926): a new house by the Majles\' vote after a coup-made strongman, counted as a new polity as the earlier Iranian dynasties (R2). Styled the Imperial State of Persia, '
       'from 1935 of Iran. The Anglo-Soviet invasion (25 August 1941) forced Reza Shah to abdicate in favour of his son; the shah\'s government continued under the occupation to 1946 (§3.3a: not a '
       'gap; T2 not met, as the occupiers did not choose the ruler). The coup of 19 August 1953 restored the shah\'s authority over Mosaddegh. Ends with the revolution (11 February 1979). '
       + T_A[0] + '1925 (the constituent assembly\'s act).')
IR1z = ('巴列维国家。1925年12月为始：议会废卡扎尔王朝（10月31日），立宪会议将王位授予礼萨汗及其后嗣（1925年12月12—15日；1926年4月25日加冕）：政变所立之强人经议会表决而建新家族，依伊朗前代诸朝之例计为新政权（R2）。'
        '称“波斯帝国”，1935年起称“伊朗帝国”。英苏入侵（1941年8月25日）迫礼萨沙让位于其子；沙阿政府于占领下延续至1946年（§3.3a：不构成中断；不合T2，因占领者未择立君主）。1953年8月19日政变恢复沙阿对摩萨台之权威。'
        '以革命（1979年2月11日）终。' + T_A[1] + '1925年（立宪会议之决议）。')
SPN(IRN, 1, RSRC, IR1, IR1z, start=1925, end=1979, start_precision='exact', end_precision='exact')
d.set_polity(IRN, enwiki='Pahlavi Iran', wikidata='Q107258515', founder_en='Reza Shah Pahlavi', founder_zh='礼萨·沙阿·巴列维', source=W)
rp(IRN, [P(1925, 1941, 'Reign of Reza Shah', '礼萨沙时期',
           'From the accession of Reza Shah (1925): the army and the tribes subdued, the Trans-Iranian Railway, the name Iran (1935), the unveiling decree (1936), until the Anglo-Soviet invasion (1941).',
           '自礼萨沙即位（1925年）起：建军与平定诸部，跨伊朗铁路，国名定为伊朗（1935年），禁面纱令（1936年），至英苏入侵（1941年）止。'),
         P(1941, 1953, 'Occupation and the oil nationalisation', '占领与石油国有化',
           'From the Anglo-Soviet invasion (1941): Mohammad Reza Shah, the Azerbaijan crisis (1946), the oil nationalisation (1951) and Mosaddegh\'s premierships, until the coup of August 1953.',
           '自英苏入侵（1941年）起：穆罕默德·礼萨沙，阿塞拜疆危机（1946年），石油国有化（1951年）与摩萨台出任首相，至1953年8月政变止。'),
         P(1953, 1963, 'From the coup to the White Revolution', '自政变至白色革命',
           'From the coup of 19 August 1953: the oil consortium (1954), the Baghdad Pact (1955), SAVAK (1957), until the referendum on the White Revolution (January 1963).',
           '自1953年8月19日政变起：石油财团（1954年），巴格达条约（1955年），萨瓦克（1957年），至白色革命公投（1963年1月）止。'),
         P(1963, 1979, 'The White Revolution', '白色革命',
           'From the White Revolution (1963): land reform and the literacy corps, the coronation (1967), the oil boom and the Rastakhiz single party (1975), until the revolution (1978–1979).',
           '自白色革命（1963年）起：土地改革与扫盲队，加冕（1967年），石油繁荣与复兴党一党制（1975年），至革命（1978—1979年）止。')], src=RSRC)

# ------------------------------------------------------------------ 1j. Kingdom of Iraq (P01100)
QSRC = 'enwiki;' + HIRQ + ';' + UIRQ
IQ1 = ('The Hashemite Kingdom of Iraq. Starts on 3 October 1932, when the British Mandate ended with Iraq\'s admission to the League of Nations; Faisal I had been king under the mandate since 23 '
       'August 1921 (the Anglo-Iraqi treaty of 1930, with British bases and an alliance, is a limit, not I2). Nominal start: 1921 (Faisal I\'s accession under the mandate). Coups of 1936 and 1941 '
       'changed governments within the monarchy. The British campaign of May 1941 against Rashid Ali\'s government restored the regent Abd al-Ilah, who formed an Iraqi cabinet within days: an '
       'intervention that brought back the kingdom\'s own government, not a gap (§3.3a). The Arab Federation with Jordan (February–July 1958) left both kingdoms their own governments. Ends with '
       'the revolution of 14 July 1958. ' + T_A[0] + '1932 (the League of Nations records).')
IQ1z = ('伊拉克哈希姆王国。1932年10月3日为始：伊拉克获准加入国际联盟，英国委任统治终止；费萨尔一世自1921年8月23日起于委任统治下为王（1930年英伊条约设英国基地与同盟，属约束，非I2）。名义起始：1921年（费萨尔一世于委任统治下即位）。'
        '1936与1941年之政变皆为君主国内之政府更迭。1941年5月英国征讨拉希德·阿里政府，恢复摄政阿卜杜勒-伊拉，其数日内组成伊拉克内阁：此干预恢复王国本身之政府，不构成中断（§3.3a）。与约旦之阿拉伯联邦（1958年2—7月）使两王国仍各有政府。'
        '以1958年7月14日革命终。' + T_A[1] + '1932年（国际联盟记录）。')
SPN(IRQ, 1, QSRC, IQ1, IQ1z, start=1932, end=1958, start_precision='exact', end_precision='exact')
d.set_polity(IRQ, enwiki='Kingdom of Iraq', wikidata='Q149805', founder_en='Faisal I', founder_zh='费萨尔一世', source=W)
rp(IRQ, [P(1932, 1941, 'Faisal I, Ghazi and the coups', '费萨尔一世、加齐与诸政变',
           'From independence (1932): the Simele massacre (1933), Ghazi (1933), the Bakr Sidqi coup (1936), the regency for Faisal II (1939), until the Anglo-Iraqi War (1941).',
           '自独立（1932年）起：西梅勒屠杀（1933年），加齐（1933年），巴克尔·西德基政变（1936年），为费萨尔二世摄政（1939年），至英伊战争（1941年）止。'),
         P(1941, 1958, 'The regency and Faisal II', '摄政与费萨尔二世',
           'From the restoration of the regent (1941): Nuri al-Said\'s governments, the Portsmouth treaty riots (1948), the Development Board (1950), Faisal II\'s majority (1953), the Baghdad Pact (1955), the Arab Federation, until the revolution of July 1958.',
           '自摄政复位（1941年）起：努里·赛义德历届政府，朴次茅斯条约骚乱（1948年），发展委员会（1950年），费萨尔二世成年（1953年），巴格达条约（1955年），阿拉伯联邦，至1958年7月革命止。')], src=QSRC)

# ------------------------------------------------------------------ 2. add: Imamate of Oman 1913–1955 (C243; D2 a)
IMSRC = 'enwiki;' + QOM + ';' + ESIB
IM1 = ('S184 C243 (S212 D2 a). The Ibadi imamate of the interior of Oman. Starts in 1913, when an assembly led by the scholar Abdullah bin Humaid al-Salimi elected Salim bin Rashid '
       'al-Kharusi imam and the tribes of the interior took Nizwa and besieged Muscat, held by Indian Army troops (1913–1920). After Salim\'s murder (July 1920) and the election of '
       'Muhammad bin Abdullah al-Khalili, the Treaty of Seeb (25 September 1920), mediated by the British political agent, bound the sultan not to interfere in the internal affairs of the '
       'Omanis; the QDL account calls it the recognition of the imamate as the de facto authority in the interior, and the Encyclopedia of the Modern Middle East the mutual autonomy of the two '
       'regimes. The imams governed from Nizwa through their walis and qadis, levied zakat and the tribal forces and made war on the sultan (D2 a: I1; the sultan\'s recognised sovereignty is '
       'nominal, §2 I1). Ends in December 1955, when the sultan\'s Muscat and Oman Field Force occupied Nizwa after the election of Ghalib bin Ali (1954). Nominal end: 1959 (the Jebel Akhdar '
       'War, after which the imam went into exile). ' + T_A[0] + '1913 (the British Residency reports of the rising and the imam\'s letters).')
IM1z = ('S184 C243（S212 D2 a）。阿曼内陆之伊巴德派伊玛目国。1913年为始：学者阿卜杜拉·本·胡迈德·萨利米主持之会议推萨利姆·本·拉希德·哈鲁西为伊玛目，内陆诸部取奈兹瓦，围印度军所守之马斯喀特（1913—1920年）。'
        '萨利姆被杀（1920年7月）、穆罕默德·本·阿卜杜拉·哈利利当选后，英国政治代表居间之《锡卜条约》（1920年9月25日）约定苏丹不干预阿曼人之内部事务；卡塔尔数字图书馆称之为承认伊玛目国为内陆之实际权力，'
        '《现代中东百科》称之为两政权之相互自治。诸伊玛目驻奈兹瓦，以其瓦利与法官治理，征天课与部落兵，并与苏丹交战（D2 a：I1；苏丹所获承认之主权属名义，§2 I1）。'
        '1955年12月终：加利卜·本·阿里当选（1954年）后，苏丹之马斯喀特与阿曼野战军占奈兹瓦。名义终止：1959年（绿山战争，此后伊玛目流亡）。' + T_A[1] + '1913年（英国驻扎官关于起事之报告与伊玛目书信）。')
IMA = d.add_polity(fields={'name_en': 'Imamate of Oman', 'name_zh': '阿曼伊玛目国', 'qualifier_en': '1913–1955', 'qualifier_zh': '1913—1955年', 'region_id': WA, 'evidence_tier': 'A',
                           'present_day_codes': 'OMN', 'enwiki': 'Imamate of Oman', 'wikidata': 'Q2342282', 'founder_en': 'Salim bin Rashid al-Kharusi', 'founder_zh': '萨利姆·本·拉希德·哈鲁西'},
                   spans=[SP(1913, 1955, IMSRC, IM1, IM1z)],
                   phases=[P(1913, 1955, 'The imamate of the interior', '内陆伊玛目国',
                             'From Salim bin Rashid\'s election (1913): the siege of Muscat, the Treaty of Seeb (1920), al-Khalili\'s long imamate at Nizwa, Ghalib\'s election (1954), until the occupation of Nizwa (1955).',
                             '自萨利姆·本·拉希德当选（1913年）起：围马斯喀特，《锡卜条约》（1920年），哈利利驻奈兹瓦之长期在位，加利卜当选（1954年），至奈兹瓦被占（1955年）止。')],
                   ratings={}, source=IMSRC, reason_en=TAG[0] + 'S184 C243 (D2 a)')
ADDS = [IMA]

# ------------------------------------------------------------------ 2b. names
NAMES = [(IRN, 'official', 'Imperial State of Persia', '波斯帝国', '1925', '1935', 'Official name until the decree of 1935 (enwiki "Pahlavi Iran")', '1935年法令前之正式名称（英文维基“巴列维伊朗”）'),
         (IRN, 'official', 'Imperial State of Iran', '伊朗帝国', '1935', '1979', 'From the decree of 21 March 1935 (enwiki)', '自1935年3月21日法令起（英文维基）'),
         (IRN, 'historiographic', 'Pahlavi Iran', '巴列维王朝伊朗', '', '', 'The usual name in historiography (enwiki)', '史学通称（英文维基）'),
         (YEM, 'official', 'Mutawakkilite Kingdom of Yemen', '也门穆塔瓦基利亚王国', '1926', '1970', 'After Yahya\'s royal title (1926; enwiki)', '以叶海亚称王（1926年）为准（英文维基）'),
         (GNA, 'official', 'State of Turkey', '土耳其国', '1921', '1923', 'The Law on the Fundamental Order of 20 January 1921 (enwiki)', '1921年1月20日《基本组织法》（英文维基）'),
         (GNA, 'alternative', 'Ankara Government', '安卡拉政府', '', '', 'The common name (enwiki)', '通称（英文维基）'),
         (TUR, 'official', 'Republic of Turkey', '土耳其共和国', '1923', '2022', 'The English official name until 2022', '2022年前之英文正式名称'),
         (TUR, 'official', 'Republic of Türkiye', '土耳其共和国', '2022', '', 'English official name registered at the United Nations in 2022 (enwiki "Turkey")', '2022年于联合国登记之英文正式名称（英文维基“土耳其”）'),
         (IRQ, 'alternative', 'Hashemite Kingdom of Iraq', '伊拉克哈希姆王国', '', '', 'After the ruling house (enwiki)', '以统治家族为名（英文维基）'),
         (ADR, 'alternative', 'Azerbaijan People\'s Republic', '阿塞拜疆人民共和国', '', '', 'Translation of Azərbaycan Xalq Cümhuriyyəti (enwiki)', '“Azərbaycan Xalq Cümhuriyyəti”之译名（英文维基）'),
         (ARM, 'official', 'Republic of Armenia', '亚美尼亚共和国', '', '', 'The official name at the time (enwiki)', '当时之正式名称（英文维基）'),
         (IDR, 'alternative', 'Idrisid Emirate of Asir', '阿西尔伊德里斯酋长国', '', '', 'After the ruling house (enwiki)', '以统治家族为名（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if e == '' and s != '' and ep not in ('floruit', ''):
        pass
    ae = az = ''
    m = re.match(r'^(.*?) \((.*)\)$', en)
    if m:
        en, ae = m.group(1), m.group(2)
        mz = re.match(r'^(.*?)（(.*)）$', zh)
        assert mz, (en, zh)
        zh, az = mz.group(1), mz.group(2)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=(ep if e != '' else ''),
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
MO, RG, HG, HS = 'monarch', 'regent', 'head_of_government', 'head_of_state'
X, C_ = 'exact', 'circa'
SUL, EMIR, SHK, IMAM, PM, KING, PRES, REG = 'title.sultan', 'title.emir', 'title.sheikh', 'title.imam', 'title.prime_minister', 'title.king', 'title.president', 'title.regent'

# --- Oman
LOM = ('enwiki "List of rulers of Oman" (tables and the heads of government)', '英文维基“阿曼统治者列表”（表及政府首脑）')
RR(OMN, LOM, [
    ('R018580', 'Thuwaini bin Said', '苏韦尼·本·赛义德', 1856, 1866, MO, X, X, 'son of Said bin Sultan, from 19 October 1856; murdered 11 February 1866', '赛义德·本·苏丹之子，1856年10月19日起；1866年2月11日被杀'),
    ('R018581', 'Salim bin Thuwaini', '萨利姆·本·苏韦尼', 1866, 1868, MO, X, X, 'son; deposed 3 October 1868', '其子；1868年10月3日被废'),
    ('R018582', 'Azzan bin Qais', '阿赞·本·盖斯', 1868, 1871, MO, X, X, 'imam at Muscat, a great-great-grandson of Ahmad bin Said; killed 30 January 1871 (an internal takeover)', '于马斯喀特称伊玛目，艾哈迈德·本·赛义德之玄孙；1871年1月30日被杀（内部夺权）', '', IMAM),
    ('R018583', 'Turki bin Said', '图尔基·本·赛义德', 1871, 1888, MO, X, X, 'son of Said bin Sultan; d. 4 June 1888', '赛义德·本·苏丹之子；1888年6月4日卒'),
    ('R018584', 'Faisal bin Turki', '费萨尔·本·图尔基', 1888, 1913, MO, X, X, 'son; d. 5 October 1913', '其子；1913年10月5日卒'),
    ('R023770', 'Taimur bin Faisal', '泰穆尔·本·费萨尔', 1913, 1932, MO, X, X, 'son; abdicated 10 February 1932', '其子；1932年2月10日退位'),
    ('R023771', 'Said bin Taimur', '赛义德·本·泰穆尔', 1932, 1970, MO, X, X, 'son; ruled from Salalah after 1958; deposed 23 July 1970', '其子；1958年后驻萨拉拉；1970年7月23日被废'),
    ('R022053', 'Qaboos bin Said', '卡布斯·本·赛义德', 1970, 2020, MO, X, X, 'son, from 23 July 1970; also prime minister from 1972; d. 10 January 2020', '其子，1970年7月23日起；1972年起兼首相；2020年1月10日卒'),
    (None, 'Tariq bin Taimur', '塔里克·本·泰穆尔', 1970, 1972, HG, X, X, 'uncle of Qaboos, first prime minister, 14 August 1970 – 2 January 1972 (RoyalArk gives 1970–1971)', '卡布斯之叔，首任首相，1970年8月14日—1972年1月2日（RoyalArk作1970—1971年）', 'disputed', PM),
    ('R022054', 'Haitham bin Tariq', '海赛姆·本·塔里克', 2020, '', MO, X, X, 'son of Tariq bin Taimur, from 11 January 2020; also prime minister', '塔里克·本·泰穆尔之子，2020年1月11日起；兼首相')],
   OSRC + ';' + RYOM, title=SUL)

# --- Saudi Arabia (D1 a: no rows in the dependency gap)
LSA = ('enwiki "Third Saudi state", "King of Saudi Arabia" and "Prime Minister of Saudi Arabia" (table)', '英文维基“第三沙特国”“沙特阿拉伯国王”与“沙特阿拉伯首相”（表）')
d.delete_ruler('R020033', reason='D1 a: Sultan of Nejd 1921–1926 falls inside the dependency gap 1915–1927 (rulers during a gap are not listed, §3.3a)', source=SSRC)
RR(SAU, LSA, [
    ('R019435', 'Abdulaziz bin Abdul Rahman Al Saud (Ibn Saud)', '阿卜杜勒阿齐兹·本·阿卜杜·拉赫曼·阿勒沙特（伊本·沙特）', 1902, 1913, MO, X, X, 'Emir of Riyadh from the recapture of Riyadh (January 1902)', '自收复利雅得（1902年1月）起为利雅得埃米尔'),
    ('R019740', 'Abdulaziz bin Abdul Rahman Al Saud (Ibn Saud)', '阿卜杜勒阿齐兹·本·阿卜杜·拉赫曼·阿勒沙特（伊本·沙特）', 1913, 1915, MO, X, X, 'Emir of Nejd and Hasa, until the Treaty of Darin (26 December 1915); Sultan of Nejd 1921, King of the Hejaz 1926 within the dependency gap', '内志与哈萨埃米尔，至《达林条约》（1915年12月26日）止；依附中断期间1921年称内志苏丹、1926年称汉志国王'),
    ('R020298', 'Abdulaziz bin Abdul Rahman Al Saud (Ibn Saud)', '阿卜杜勒阿齐兹·本·阿卜杜·拉赫曼·阿勒沙特（伊本·沙特）', 1927, 1932, MO, X, X, 'King of the Hejaz and of Nejd and its Dependencies from the Treaty of Jeddah (20 May 1927)', '自《吉达条约》（1927年5月20日）起为汉志与内志及其属地国王', '', KING),
    ('R020385', 'Abdulaziz bin Abdul Rahman Al Saud (Ibn Saud)', '阿卜杜勒阿齐兹·本·阿卜杜·拉赫曼·阿勒沙特（伊本·沙特）', 1932, 1953, MO, X, X, 'King of Saudi Arabia from 23 September 1932; d. 9 November 1953', '1932年9月23日起为沙特阿拉伯国王；1953年11月9日卒', '', KING),
    ('R020386', 'Saud bin Abdulaziz', '沙特·本·阿卜杜勒阿齐兹', 1953, 1964, MO, X, X, 'son, from 9 November 1953; also prime minister 1953–1954 and 1960–1962; deposed 2 November 1964', '其子，1953年11月9日起；1953—1954年与1960—1962年兼首相；1964年11月2日被废', '', KING),
    (None, 'Faisal bin Abdulaziz', '费萨尔·本·阿卜杜勒阿齐兹', 1954, 1960, HG, X, X, 'crown prince, prime minister 16 August 1954 – 21 December 1960', '王储，首相，1954年8月16日—1960年12月21日', '', PM),
    (None, 'Faisal bin Abdulaziz', '费萨尔·本·阿卜杜勒阿齐兹', 1962, 1964, HG, X, X, 'crown prince, prime minister from 31 October 1962; king from 2 November 1964, keeping the premiership', '王储，1962年10月31日起任首相；1964年11月2日即位，仍兼首相', '', PM),
    ('R020387', 'Faisal bin Abdulaziz', '费萨尔·本·阿卜杜勒阿齐兹', 1964, 1975, MO, X, X, 'from 2 November 1964; assassinated 25 March 1975', '1964年11月2日起；1975年3月25日遇刺', '', KING),
    ('R020388', 'Khalid bin Abdulaziz', '哈立德·本·阿卜杜勒阿齐兹', 1975, 1982, MO, X, X, 'from 25 March 1975; d. 13 June 1982', '1975年3月25日起；1982年6月13日卒', '', KING),
    ('R020389', 'Fahd bin Abdulaziz', '法赫德·本·阿卜杜勒阿齐兹', 1982, 2005, MO, X, X, 'from 13 June 1982; d. 1 August 2005', '1982年6月13日起；2005年8月1日卒', '', KING),
    ('R020390', 'Abdullah bin Abdulaziz', '阿卜杜拉·本·阿卜杜勒阿齐兹', 2005, 2015, MO, X, X, 'from 1 August 2005; d. 23 January 2015', '2005年8月1日起；2015年1月23日卒', '', KING),
    ('R020391', 'Salman bin Abdulaziz', '萨勒曼·本·阿卜杜勒阿齐兹', 2015, '', MO, X, X, 'from 23 January 2015', '2015年1月23日起', '', KING),
    (None, 'Mohammed bin Salman', '穆罕默德·本·萨勒曼', 2022, '', HG, X, X, 'crown prince, prime minister from 27 September 2022', '王储，2022年9月27日起任首相', '', PM)],
   SSRC + ';' + CSSA, title=EMIR)

# --- Asir and Upper Asir
LID = ('enwiki "Emirate of Asir" (infobox and text) and "Timeline of the Emirate of Asir"', '英文维基“阿西尔酋长国”（信息框与正文）与“阿西尔酋长国年表”')
RR(IDR, LID, [
    ('R019510', 'Muhammad ibn Ali al-Idrisi', '穆罕默德·本·阿里·伊德里西', 1907, 1923, MO, C_, X, 'founder; imam from December 1908; d. March 1923 (QDL; his own enwiki article gives 24 March 1924)', '建国者；1908年12月起称伊玛目；1923年3月卒（卡塔尔数字图书馆；其英文维基条目作1924年3月24日）', 'disputed'),
    ('R019511', 'Ali bin Muhammad al-Idrisi', '阿里·本·穆罕默德·伊德里西', 1923, 1926, MO, X, X, 'son, elected by the Idrisi tribes at about 16; displaced by his uncle (early 1926) and given asylum by Ibn Saud', '其子，约十六岁时为伊德里斯诸部所推；为其叔所逐（1926年初），受伊本·沙特庇护'),
    ('R019512', 'Al-Hasan bin Ali al-Idrisi', '哈桑·本·阿里·伊德里西', 1926, 1926, MO, X, X, 'uncle; signed the Treaty of Mecca (21 October 1926) and ruled under Saudi protection until 1930', '其叔；签《麦加条约》（1926年10月21日），于沙特保护下统治至1930年')],
   ISRC, title=EMIR)
RR(UAS, ('enwiki "Sheikdom of Upper Asir"', '英文维基“上阿西尔谢赫国”'), [
    ('R019757', 'Hasan bin Ali al-Aidh', '哈桑·本·阿里·阿伊德', 1916, 1920, MO, X, X, 'Ottoman governor of Abha from 1911; independent from August 1916; defeated by the Saudis 1920', '1911年起为奥斯曼艾卜哈总督；1916年8月起独立；1920年为沙特所败')],
   UASRC, title=SHK)

# --- Caucasian republics
LAZ = ('enwiki "Azerbaijan Democratic Republic", "Prime Minister of Azerbaijan" (table) and "Speaker of the National Assembly of Azerbaijan"', '英文维基“阿塞拜疆民主共和国”“阿塞拜疆总理”（表）与“阿塞拜疆国民议会议长”')
RR(ADR, LAZ, [
    ('R019847', 'Mammad Amin Rasulzade', '穆罕默德·阿明·拉苏尔扎德', 1918, 1918, HS, X, X, 'chairman of the National Council, 27 May – 7 December 1918', '国民议会主席，1918年5月27日—12月7日', '', 'title.chairman_of_the_national_council'),
    ('R019848', 'Fatali Khan Khoyski', '法塔利汗·霍伊斯基', 1918, 1919, HG, X, X, 'prime minister from 28 May 1918; three cabinets', '1918年5月28日起任总理；三届内阁', '', PM),
    ('R019849', 'Alimardan bey Topchubashov', '阿利马尔丹·托普丘巴绍夫', 1918, 1920, HS, X, X, 'chairman of the parliament, 7 December 1918 – 27 April 1920 (in Paris at the peace conference from 1919)', '议会主席，1918年12月7日—1920年4月27日（1919年起在巴黎和会）', '', 'title.chairman_of_parliament'),
    ('R019850', 'Nasib bey Yusifbeyli', '纳西布·优素福贝利', 1919, 1920, HG, X, X, 'prime minister until 30 March 1920 (an acting premier for the last 29 days is not listed)', '总理，至1920年3月30日（最后29日之代理总理不列）', '', PM)],
   CSRC, title=PM)
LAM = ('enwiki "First Republic of Armenia" and "President of the National Assembly of Armenia" (table)', '英文维基“亚美尼亚第一共和国”与“亚美尼亚国民议会议长”（表）')
RR(ARM, LAM, [
    ('R019851', 'Serop Zakaryan', '谢罗普·扎卡良', 1918, 1918, HS, X, X, 'chairman of the National Council, 30 June – 1 August 1918', '国民议会主席，1918年6月30日—8月1日', '', 'title.chairman_of_parliament'),
    ('R019852', 'Avetik Sahakyan', '阿韦蒂克·萨哈良', 1918, 1919, HS, X, X, 'chairman of the parliament, 1 August 1918 – 1 August 1919', '议会主席，1918年8月1日—1919年8月1日', '', 'title.chairman_of_parliament'),
    ('R019853', 'Hovhannes Kajaznuni', '霍夫汉内斯·卡贾兹努尼', 1918, 1919, HG, X, X, 'first prime minister, sent from Tiflis with Khatisian (May 1918)', '首任总理，与哈蒂相同自梯弗里斯派来（1918年5月）', '', PM),
    ('R019854', 'Avetis Aharonian', '阿韦蒂斯·阿哈罗尼扬', 1919, 1920, HS, X, X, 'chairman of the parliament, 1 August 1919 – 4 November 1920', '议会主席，1919年8月1日—1920年11月4日', '', 'title.chairman_of_parliament'),
    ('R019855', 'Alexander Khatisyan', '亚历山大·哈蒂相', 1919, 1920, HG, X, X, 'prime minister; his cabinet resigned 5 May 1920', '总理；其内阁于1920年5月5日辞职', '', PM),
    ('R019856', 'Hovhannes Kajaznuni', '霍夫汉内斯·卡贾兹努尼', 1920, 1920, HS, X, X, 'chairman of the parliament, 4 November – 2 December 1920', '议会主席，1920年11月4日—12月2日', '', 'title.chairman_of_parliament'),
    ('R019857', 'Hamo Ohanjanyan', '哈莫·奥汉贾尼扬', 1920, 1920, HG, X, X, 'prime minister of an all-Dashnak cabinet from 5 May 1920', '1920年5月5日起任全达什纳克内阁之总理', '', PM),
    ('R019858', 'Simon Vratsian', '西蒙·弗拉茨扬', 1920, 1920, HG, X, X, 'prime minister, November – 2 December 1920', '总理，1920年11月—12月2日', '', PM)],
   CSRC, title=PM)
LGE = ('enwiki "Democratic Republic of Georgia" and "Prime Minister of Georgia" (table)', '英文维基“格鲁吉亚民主共和国”与“格鲁吉亚总理”（表）')
RR(GEO, LGE, [
    ('R019859', 'Noe Ramishvili', '诺伊·拉米什维利', 1918, 1918, HG, X, X, 'chairman of the government, 26 May – 24 June 1918', '政府主席，1918年5月26日—6月24日', '', PM),
    ('R019860', 'Nikolay Chkheidze', '尼古拉·奇赫泽', 1918, 1921, HS, X, X, 'chairman of the National Council and of the Constituent Assembly', '国民议会与立宪会议主席', '', 'title.president_of_parliament'),
    ('R019861', 'Noe Zhordania', '诺伊·若尔丹尼亚', 1918, 1921, HG, X, X, 'chairman of the government, 24 June 1918 – 18 March 1921', '政府主席，1918年6月24日—1921年3月18日', '', PM)],
   CSRC, title=PM)

# --- Yemen
LYE = ('enwiki "Kingdom of Yemen" (infobox) and "Al-Waziri coup"', '英文维基“也门王国”（信息框）与“瓦齐里政变”')
RR(YEM, LYE, [
    ('R019997', 'Yahya Muhammad Hamid ed-Din', '叶海亚·穆罕默德·哈米德丁', 1918, 1948, MO, X, X, 'imam from 4 June 1904; king from 30 October 1918 (royal title 1926); assassinated 17 February 1948', '1904年6月4日起为伊玛目；1918年10月30日起为王（1926年称王号）；1948年2月17日遇刺'),
    (None, 'Abdullah bin Ahmad al-Wazir', '阿卜杜拉·本·艾哈迈德·瓦齐里', 1948, 1948, MO, X, X, 'proclaimed imam at Sana\'a after the murder of Yahya (February 1948); deposed and executed when Ahmad retook Sana\'a (March 1948)', '叶海亚遇害后于萨那称伊玛目（1948年2月）；艾哈迈德收复萨那时被废并处决（1948年3月）', 'disputed'),
    ('R019998', 'Ahmad bin Yahya', '艾哈迈德·本·叶海亚', 1948, 1962, MO, X, X, 'son; d. 19 September 1962', '其子；1962年9月19日卒'),
    ('R019999', 'Muhammad al-Badr', '穆罕默德·巴德尔', 1962, 1970, MO, X, X, 'son; deposed in Sana\'a 26 September 1962; led the royalist government until 1970', '其子；1962年9月26日于萨那被废；领导保皇政府至1970年')],
   YSRC, title=KING)

# --- Grand National Assembly and Türkiye
LGN = ('enwiki "Government of the Grand National Assembly" (infobox) and "List of prime ministers of Turkey" (table)', '英文维基“大国民议会政府”（信息框）与“土耳其总理列表”（表）')
RR(GNA, LGN, [
    ('R023772', 'Mustafa Kemal (Atatürk)', '穆斯塔法·凯末尔（阿塔图尔克）', 1920, 1923, HS, X, X, 'president of the Grand National Assembly from its opening (April 1920) to the republic (29 October 1923)', '大国民议会议长，自其开幕（1920年4月）至共和（1923年10月29日）', '', 'title.president_of_parliament'),
    ('R023773', 'Mustafa Kemal', '穆斯塔法·凯末尔', 1920, 1921, HG, X, X, 'head of the executive ministers, 3 May 1920 – 24 January 1921', '执行部长会议主席，1920年5月3日—1921年1月24日'),
    ('R023774', 'Fevzi Çakmak', '费夫齐·恰克马克', 1921, 1922, HG, X, X, '24 January 1921 – 9 July 1922', '1921年1月24日—1922年7月9日'),
    ('R023775', 'Rauf Orbay', '劳夫·奥尔拜', 1922, 1923, HG, X, X, '12 July 1922 – 4 August 1923', '1922年7月12日—1923年8月4日'),
    ('R023776', 'Fethi Okyar', '费特希·奥克亚尔', 1923, 1923, HG, X, X, '14 August – 27 October 1923', '1923年8月14日—10月27日')],
   GSRC, title=PM)
LTU = ('enwiki "List of presidents of Turkey" and "List of prime ministers of Turkey" (tables)', '英文维基“土耳其总统列表”与“土耳其总理列表”（表）')
NUC, NSC = 'title.chairman_of_the_national_unity_committee', 'title.chairman_of_the_national_security_council'
RR(TUR, LTU, [
    ('R020133', 'Mustafa Kemal Atatürk', '穆斯塔法·凯末尔·阿塔图尔克', 1923, 1938, HS, X, X, '29 October 1923 – 10 November 1938 (d. in office)', '1923年10月29日—1938年11月10日（卒于任上）', '', PRES),
    ('R020132', 'İsmet İnönü', '伊斯梅特·伊诺努', 1923, 1924, HG, X, X, '30 October 1923 – 22 November 1924', '1923年10月30日—1924年11月22日'),
    ('R020134', 'Fethi Okyar', '费特希·奥克亚尔', 1924, 1925, HG, X, X, '22 November 1924 – 6 March 1925', '1924年11月22日—1925年3月6日'),
    ('R020135', 'İsmet İnönü', '伊斯梅特·伊诺努', 1925, 1937, HG, X, X, '6 March 1925 – 1 November 1937', '1925年3月6日—1937年11月1日'),
    ('R020136', 'Celâl Bayar', '杰拉勒·拜亚尔', 1937, 1939, HG, X, X, '1 November 1937 – 25 January 1939', '1937年11月1日—1939年1月25日'),
    ('R020137', 'İsmet İnönü', '伊斯梅特·伊诺努', 1938, 1950, HS, X, X, '11 November 1938 – 22 May 1950', '1938年11月11日—1950年5月22日', '', PRES),
    ('R020138', 'Refik Saydam', '雷菲克·赛达姆', 1939, 1942, HG, X, X, '25 January 1939 – 8 July 1942 (d. in office)', '1939年1月25日—1942年7月8日（卒于任上）'),
    ('R020139', 'Şükrü Saracoğlu', '许克吕·萨拉若卢', 1942, 1946, HG, X, X, '8 July 1942 – 7 August 1946', '1942年7月8日—1946年8月7日'),
    ('R020140', 'Recep Peker', '雷杰普·佩克尔', 1946, 1947, HG, X, X, '7 August 1946 – 9 September 1947', '1946年8月7日—1947年9月9日'),
    ('R020141', 'Hasan Saka', '哈桑·萨卡', 1947, 1949, HG, X, X, '9 September 1947 – 16 January 1949', '1947年9月9日—1949年1月16日'),
    ('R020142', 'Şemsettin Günaltay', '谢姆塞丁·居纳尔泰', 1949, 1950, HG, X, X, '16 January 1949 – 22 May 1950', '1949年1月16日—1950年5月22日'),
    ('R020143', 'Celâl Bayar', '杰拉勒·拜亚尔', 1950, 1960, HS, X, X, '22 May 1950 – 27 May 1960 (deposed)', '1950年5月22日—1960年5月27日（被废）', '', PRES),
    ('R020144', 'Adnan Menderes', '阿德南·曼德列斯', 1950, 1960, HG, X, X, '22 May 1950 – 27 May 1960 (deposed; executed 1961)', '1950年5月22日—1960年5月27日（被废；1961年被处决）'),
    ('R020145', 'Cemal Gürsel', '杰马尔·居尔塞尔', 1960, 1961, HS, X, X, 'chairman of the National Unity Committee, 27 May 1960 – 26 October 1961', '民族团结委员会主席，1960年5月27日—1961年10月26日', '', NUC),
    ('R020146', 'Cemal Gürsel', '杰马尔·居尔塞尔', 1960, 1961, HG, X, X, '27 May 1960 – 27 October 1961', '1960年5月27日—1961年10月27日'),
    ('R020147', 'İsmet İnönü', '伊斯梅特·伊诺努', 1961, 1965, HG, X, X, '27 October 1961 – 20 February 1965', '1961年10月27日—1965年2月20日'),
    ('R020148', 'Cemal Gürsel', '杰马尔·居尔塞尔', 1961, 1966, HS, X, X, '26 October 1961 – 28 March 1966 (incapacitated from February 1966)', '1961年10月26日—1966年3月28日（1966年2月起失能）', '', PRES),
    ('R020149', 'Suat Hayri Ürgüplü', '苏阿特·海里·于尔居普吕', 1965, 1965, HG, X, X, '20 February – 27 October 1965', '1965年2月20日—10月27日'),
    ('R020150', 'Süleyman Demirel', '苏莱曼·德米雷尔', 1965, 1971, HG, X, X, '27 October 1965 – 26 March 1971 (resigned after the memorandum of 12 March)', '1965年10月27日—1971年3月26日（3月12日备忘录后辞职）'),
    ('R020151', 'İbrahim Şevki Atasagun', '易卜拉欣·谢夫基·阿塔萨贡', 1966, 1966, HS, X, X, 'acting president as chairman of the Senate, 2 February – 28 March 1966', '以参议院议长代理总统，1966年2月2日—3月28日', '', PRES, 'true'),
    ('R020152', 'Cevdet Sunay', '杰夫代特·苏奈', 1966, 1973, HS, X, X, '28 March 1966 – 28 March 1973 (the acting president Tekin Arıburun, 9 days, is not listed)', '1966年3月28日—1973年3月28日（代理总统特金·阿勒布伦9日不列）', '', PRES),
    ('R020153', 'Nihat Erim', '尼哈特·埃里姆', 1971, 1972, HG, X, X, '26 March 1971 – 17 April 1972', '1971年3月26日—1972年4月17日'),
    ('R020154', 'Ferit Melen', '费里特·梅伦', 1972, 1973, HG, X, X, '17 April 1972 – 15 April 1973', '1972年4月17日—1973年4月15日'),
    ('R020155', 'Naim Talu', '纳伊姆·塔卢', 1973, 1974, HG, X, X, '15 April 1973 – 25 January 1974', '1973年4月15日—1974年1月25日'),
    ('R020156', 'Fahri Korutürk', '法赫里·科鲁蒂尔克', 1973, 1980, HS, X, X, '6 April 1973 – 6 April 1980', '1973年4月6日—1980年4月6日', '', PRES),
    ('R020157', 'Bülent Ecevit', '比伦特·埃杰维特', 1974, 1974, HG, X, X, '25 January – 17 November 1974', '1974年1月25日—11月17日'),
    ('R020158', 'Sadi Irmak', '萨迪·厄尔马克', 1974, 1975, HG, X, X, '17 November 1974 – 31 March 1975', '1974年11月17日—1975年3月31日'),
    ('R020159', 'Süleyman Demirel', '苏莱曼·德米雷尔', 1975, 1977, HG, X, X, '31 March 1975 – 21 June 1977', '1975年3月31日—1977年6月21日'),
    ('R020160', 'Bülent Ecevit', '比伦特·埃杰维特', 1977, 1977, HG, X, X, '21 June – 21 July 1977', '1977年6月21日—7月21日'),
    ('R020161', 'Süleyman Demirel', '苏莱曼·德米雷尔', 1977, 1978, HG, X, X, '21 July 1977 – 5 January 1978', '1977年7月21日—1978年1月5日'),
    ('R020162', 'Bülent Ecevit', '比伦特·埃杰维特', 1978, 1979, HG, X, X, '5 January 1978 – 12 November 1979', '1978年1月5日—1979年11月12日'),
    ('R020163', 'Süleyman Demirel', '苏莱曼·德米雷尔', 1979, 1980, HG, X, X, '12 November 1979 – 12 September 1980 (deposed)', '1979年11月12日—1980年9月12日（被废）'),
    ('R020164', 'İhsan Sabri Çağlayangil', '伊赫桑·萨布里·恰拉扬吉尔', 1980, 1980, HS, X, X, 'acting president as chairman of the Senate, 6 April – 12 September 1980 (deposed)', '以参议院议长代理总统，1980年4月6日—9月12日（被废）', '', PRES, 'true'),
    ('R020165', 'Kenan Evren', '凯南·埃夫伦', 1980, 1982, HS, X, X, 'chairman of the National Security Council, 12 September 1980 – 9 November 1982', '国家安全委员会主席，1980年9月12日—1982年11月9日', '', NSC),
    ('R020166', 'Bülend Ulusu', '比伦德·乌卢苏', 1980, 1983, HG, X, X, '21 September 1980 – 13 December 1983', '1980年9月21日—1983年12月13日'),
    ('R020167', 'Kenan Evren', '凯南·埃夫伦', 1982, 1989, HS, X, X, '9 November 1982 – 9 November 1989', '1982年11月9日—1989年11月9日', '', PRES),
    ('R020168', 'Turgut Özal', '图尔古特·厄扎尔', 1983, 1989, HG, X, X, '13 December 1983 – 9 November 1989', '1983年12月13日—1989年11月9日'),
    ('R020169', 'Yıldırım Akbulut', '耶尔德勒姆·阿克布卢特', 1989, 1991, HG, X, X, '9 November 1989 – 23 June 1991', '1989年11月9日—1991年6月23日'),
    ('R020170', 'Turgut Özal', '图尔古特·厄扎尔', 1989, 1993, HS, X, X, '9 November 1989 – 17 April 1993 (d. in office; the acting president Hüsamettin Cindoruk, 29 days, is not listed)', '1989年11月9日—1993年4月17日（卒于任上；代理总统胡萨姆丁·金多鲁克29日不列）', '', PRES),
    ('R020171', 'Mesut Yılmaz', '梅苏特·耶尔马兹', 1991, 1991, HG, X, X, '23 June – 20 November 1991', '1991年6月23日—11月20日'),
    ('R020172', 'Süleyman Demirel', '苏莱曼·德米雷尔', 1991, 1993, HG, X, X, '20 November 1991 – 16 May 1993', '1991年11月20日—1993年5月16日'),
    (None, 'Erdal İnönü', '埃尔达尔·伊诺努', 1993, 1993, HG, X, X, 'acting prime minister, 16 May – 25 June 1993', '代理总理，1993年5月16日—6月25日', '', PM, 'true'),
    ('R020173', 'Tansu Çiller', '坦苏·奇莱尔', 1993, 1996, HG, X, X, '25 June 1993 – 6 March 1996', '1993年6月25日—1996年3月6日'),
    ('R020174', 'Süleyman Demirel', '苏莱曼·德米雷尔', 1993, 2000, HS, X, X, '16 May 1993 – 16 May 2000', '1993年5月16日—2000年5月16日', '', PRES),
    ('R020175', 'Mesut Yılmaz', '梅苏特·耶尔马兹', 1996, 1996, HG, X, X, '6 March – 28 June 1996', '1996年3月6日—6月28日'),
    ('R020176', 'Necmettin Erbakan', '内吉梅丁·埃尔巴坎', 1996, 1997, HG, X, X, '28 June 1996 – 30 June 1997', '1996年6月28日—1997年6月30日'),
    ('R020177', 'Mesut Yılmaz', '梅苏特·耶尔马兹', 1997, 1999, HG, X, X, '30 June 1997 – 11 January 1999', '1997年6月30日—1999年1月11日'),
    ('R020178', 'Bülent Ecevit', '比伦特·埃杰维特', 1999, 2002, HG, X, X, '11 January 1999 – 18 November 2002', '1999年1月11日—2002年11月18日'),
    ('R020179', 'Ahmet Necdet Sezer', '艾哈迈德·内吉代特·塞泽尔', 2000, 2007, HS, X, X, '16 May 2000 – 28 August 2007', '2000年5月16日—2007年8月28日', '', PRES),
    ('R020180', 'Abdullah Gül', '阿卜杜拉·居尔', 2002, 2003, HG, X, X, '18 November 2002 – 14 March 2003', '2002年11月18日—2003年3月14日'),
    ('R020181', 'Recep Tayyip Erdoğan', '雷杰普·塔伊普·埃尔多安', 2003, 2014, HG, X, X, '14 March 2003 – 29 August 2014', '2003年3月14日—2014年8月29日'),
    ('R020182', 'Abdullah Gül', '阿卜杜拉·居尔', 2007, 2014, HS, X, X, '28 August 2007 – 28 August 2014', '2007年8月28日—2014年8月28日', '', PRES),
    ('R020183', 'Ahmet Davutoğlu', '艾哈迈德·达武特奥卢', 2014, 2016, HG, X, X, '29 August 2014 – 24 May 2016', '2014年8月29日—2016年5月24日'),
    ('R020184', 'Recep Tayyip Erdoğan', '雷杰普·塔伊普·埃尔多安', 2014, '', HS, X, X, 'from 28 August 2014; head of state and government under the presidential system from 9 July 2018', '2014年8月28日起；2018年7月9日起依总统制兼国家元首与政府首脑', '', PRES),
    ('R020185', 'Binali Yıldırım', '比纳利·耶尔德勒姆', 2016, 2018, HG, X, X, '24 May 2016 – 9 July 2018, when the office was abolished', '2016年5月24日—2018年7月9日，此职随之废除')],
   TSRC, title=PM)

# --- Iran
LIR = ('enwiki "List of prime ministers of Iran" (table, Imperial State of Iran) and "Pahlavi Iran"', '英文维基“伊朗首相列表”（表，伊朗帝国部分）与“巴列维伊朗”')
SH_, SHH = 'title.shah_shaa', 'title.shahanshah'
RR(IRN, LIR, [
    ('R020258', 'Reza Shah Pahlavi', '礼萨·沙阿·巴列维', 1925, 1941, MO, X, X, 'shah from 15 December 1925 (crowned 25 April 1926); abdicated 16 September 1941', '1925年12月15日起为沙（1926年4月25日加冕）；1941年9月16日退位', '', SH_),
    ('R020257', 'Mohammad Ali Foroughi', '穆罕默德·阿里·富鲁吉', 1925, 1926, HG, X, X, 'acting prime minister, 12 December 1925 – 13 June 1926', '代理首相，1925年12月12日—1926年6月13日', '', PM, 'true'),
    ('R020259', 'Mostowfi ol-Mamalek', '穆斯托菲·马马莱克', 1926, 1927, HG, X, X, '13 June 1926 – 2 June 1927', '1926年6月13日—1927年6月2日'),
    ('R020260', 'Mehdi Qoli Hedayat (Mokhber ol-Saltaneh)', '迈赫迪·戈利·赫达亚特（莫赫贝尔·萨尔塔内）', 1927, 1933, HG, X, X, '2 June 1927 – 18 September 1933', '1927年6月2日—1933年9月18日'),
    ('R020261', 'Mohammad Ali Foroughi', '穆罕默德·阿里·富鲁吉', 1933, 1935, HG, X, X, '18 September 1933 – 3 December 1935', '1933年9月18日—1935年12月3日'),
    ('R020262', 'Mahmoud Djam', '马哈茂德·贾姆', 1935, 1939, HG, X, X, '3 December 1935 – 26 October 1939', '1935年12月3日—1939年10月26日'),
    ('R020263', 'Ahmad Matin-Daftari', '艾哈迈德·马廷-达夫塔里', 1939, 1940, HG, X, X, '26 October 1939 – 26 June 1940', '1939年10月26日—1940年6月26日'),
    ('R020264', 'Ali Mansur', '阿里·曼苏尔', 1940, 1941, HG, X, X, '26 June 1940 – 27 August 1941', '1940年6月26日—1941年8月27日'),
    ('R020265', 'Mohammad Ali Foroughi', '穆罕默德·阿里·富鲁吉', 1941, 1942, HG, X, X, '27 August 1941 – 9 March 1942', '1941年8月27日—1942年3月9日'),
    ('R020266', 'Mohammad Reza Pahlavi', '穆罕默德·礼萨·巴列维', 1941, 1967, MO, X, X, 'shah from 16 September 1941', '1941年9月16日起为沙', '', SH_),
    ('R020267', 'Ali Soheili', '阿里·苏海利', 1942, 1942, HG, X, X, '9 March – 9 August 1942', '1942年3月9日—8月9日'),
    ('R020268', 'Ahmad Qavam', '艾哈迈德·卡瓦姆', 1942, 1943, HG, X, X, '9 August 1942 – 15 February 1943', '1942年8月9日—1943年2月15日'),
    ('R020269', 'Ali Soheili', '阿里·苏海利', 1943, 1944, HG, X, X, '15 February 1943 – 6 April 1944', '1943年2月15日—1944年4月6日'),
    ('R020270', 'Mohammad Sa\'ed', '穆罕默德·萨埃德', 1944, 1944, HG, X, X, '6 April – 25 November 1944', '1944年4月6日—11月25日'),
    ('R020271', 'Morteza-Qoli Bayat', '穆尔塔扎-戈利·巴亚特', 1944, 1945, HG, X, X, '25 November 1944 – 13 May 1945', '1944年11月25日—1945年5月13日'),
    ('R020272', 'Ebrahim Hakimi', '易卜拉欣·哈基米', 1945, 1945, HG, X, X, '13 May – 6 June 1945', '1945年5月13日—6月6日'),
    ('R020273', 'Mohsen Sadr', '穆赫辛·萨德尔', 1945, 1945, HG, X, X, '6 June – 30 October 1945', '1945年6月6日—10月30日'),
    ('R020274', 'Ebrahim Hakimi', '易卜拉欣·哈基米', 1945, 1946, HG, X, X, '30 October 1945 – 28 January 1946', '1945年10月30日—1946年1月28日'),
    ('R020275', 'Ahmad Qavam', '艾哈迈德·卡瓦姆', 1946, 1947, HG, X, X, '28 January 1946 – 18 December 1947', '1946年1月28日—1947年12月18日'),
    ('R020276', 'Ebrahim Hakimi', '易卜拉欣·哈基米', 1947, 1948, HG, X, X, '29 December 1947 – 13 June 1948', '1947年12月29日—1948年6月13日'),
    ('R020277', 'Abdolhossein Hazhir', '阿卜杜勒侯赛因·哈齐尔', 1948, 1948, HG, X, X, '13 June – 9 November 1948', '1948年6月13日—11月9日'),
    ('R020278', 'Mohammad Sa\'ed', '穆罕默德·萨埃德', 1948, 1950, HG, X, X, '9 November 1948 – 23 March 1950', '1948年11月9日—1950年3月23日'),
    ('R020279', 'Ali Mansur', '阿里·曼苏尔', 1950, 1950, HG, X, X, '23 March – 26 June 1950', '1950年3月23日—6月26日'),
    ('R020280', 'Ali Razmara', '阿里·拉兹马拉', 1950, 1951, HG, X, X, '26 June 1950 – 7 March 1951 (assassinated)', '1950年6月26日—1951年3月7日（遇刺）'),
    ('R020281', 'Hossein Ala\'', '侯赛因·阿拉', 1951, 1951, HG, X, X, '12 March – 27 April 1951', '1951年3月12日—4月27日'),
    ('R020282', 'Mohammad Mosaddegh', '穆罕默德·摩萨台', 1951, 1952, HG, X, X, '28 April 1951 – 17 July 1952', '1951年4月28日—1952年7月17日'),
    ('R020283', 'Ahmad Qavam', '艾哈迈德·卡瓦姆', 1952, 1952, HG, X, X, '17–22 July 1952', '1952年7月17—22日'),
    ('R020284', 'Mohammad Mosaddegh', '穆罕默德·摩萨台', 1952, 1953, HG, X, X, '22 July 1952 – 19 August 1953 (deposed)', '1952年7月22日—1953年8月19日（被废）'),
    ('R020285', 'Fazlollah Zahedi', '法兹洛拉·扎赫迪', 1953, 1955, HG, X, X, '19 August 1953 – 7 April 1955', '1953年8月19日—1955年4月7日'),
    ('R020286', 'Hossein Ala\'', '侯赛因·阿拉', 1955, 1957, HG, X, X, '7 April 1955 – 3 April 1957', '1955年4月7日—1957年4月3日'),
    ('R020287', 'Manouchehr Eghbal', '曼努切赫尔·埃格巴尔', 1957, 1960, HG, X, X, '3 April 1957 – 31 August 1960', '1957年4月3日—1960年8月31日'),
    ('R020288', 'Jafar Sharif-Emami', '贾法尔·谢里夫-埃马米', 1960, 1961, HG, X, X, '31 August 1960 – 5 May 1961', '1960年8月31日—1961年5月5日'),
    ('R020289', 'Ali Amini', '阿里·阿米尼', 1961, 1962, HG, X, X, '5 May 1961 – 19 July 1962', '1961年5月5日—1962年7月19日'),
    ('R020290', 'Asadollah Alam', '阿萨杜拉·阿拉姆', 1962, 1964, HG, X, X, '19 July 1962 – 7 March 1964', '1962年7月19日—1964年3月7日'),
    ('R020291', 'Hassan Ali Mansur', '哈桑·阿里·曼苏尔', 1964, 1965, HG, X, X, '7 March 1964 – 26 January 1965 (assassinated)', '1964年3月7日—1965年1月26日（遇刺）'),
    ('R020292', 'Amir-Abbas Hoveyda', '阿米尔-阿巴斯·胡韦达', 1965, 1977, HG, X, X, '26 January 1965 – 7 August 1977', '1965年1月26日—1977年8月7日'),
    ('R020293', 'Mohammad Reza Pahlavi', '穆罕默德·礼萨·巴列维', 1967, 1979, MO, X, X, 'shahanshah from his coronation (26 October 1967); left Iran 16 January 1979', '自加冕（1967年10月26日）起称沙汗沙；1979年1月16日出国', '', SHH),
    ('R020294', 'Jamshid Amouzegar', '贾姆希德·阿穆泽加尔', 1977, 1978, HG, X, X, '7 August 1977 – 27 August 1978', '1977年8月7日—1978年8月27日'),
    ('R020295', 'Jafar Sharif-Emami', '贾法尔·谢里夫-埃马米', 1978, 1978, HG, X, X, '27 August – 6 November 1978', '1978年8月27日—11月6日'),
    ('R020296', 'Gholam Reza Azhari', '戈拉姆-礼萨·阿兹哈里', 1978, 1979, HG, X, X, '6 November 1978 – 4 January 1979', '1978年11月6日—1979年1月4日'),
    ('R020297', 'Shapour Bakhtiar', '沙普尔·巴赫蒂亚尔', 1979, 1979, HG, X, X, '4 January – 11 February 1979', '1979年1月4日—2月11日')],
   RSRC, title=PM)

# --- Iraq
LIQ = ('enwiki "List of prime ministers of Iraq" (table), "List of kings of Iraq" and "Regent of Iraq"', '英文维基“伊拉克总理列表”（表）“伊拉克国王列表”与“伊拉克摄政”')
RR(IRQ, LIQ, [
    ('R020347', 'Faisal I', '费萨尔一世', 1932, 1933, MO, X, X, 'king from 23 August 1921 under the mandate; d. 8 September 1933', '1921年8月23日起于委任统治下为王；1933年9月8日卒', '', KING),
    (None, 'Nuri al-Said', '努里·赛义德', 1932, 1932, HG, X, X, 'prime minister since 23 March 1930, until 3 November 1932 (resigned 27 October)', '1930年3月23日起任总理，至1932年11月3日（10月27日辞职）'),
    ('R020348', 'Naji Shawkat', '纳吉·肖卡特', 1932, 1933, HG, X, X, '3 November 1932 – 20 March 1933', '1932年11月3日—1933年3月20日'),
    ('R020349', 'Rashid Ali al-Gaylani', '拉希德·阿里·盖拉尼', 1933, 1933, HG, X, X, '20 March – 9 November 1933', '1933年3月20日—11月9日'),
    ('R020350', 'Jamil al-Midfai', '贾米勒·迈德法伊', 1933, 1934, HG, X, X, '9 November 1933 – 27 August 1934', '1933年11月9日—1934年8月27日'),
    ('R020351', 'Ghazi', '加齐', 1933, 1939, MO, X, X, 'son, from 8 September 1933; d. 4 April 1939', '其子，1933年9月8日起；1939年4月4日卒', '', KING),
    ('R020352', 'Ali Jawdat al-Ayyubi', '阿里·焦达特·阿尤比', 1934, 1935, HG, X, X, '27 August 1934 – 4 March 1935', '1934年8月27日—1935年3月4日'),
    ('R020353', 'Jamil al-Midfai', '贾米勒·迈德法伊', 1935, 1935, HG, X, X, '4–17 March 1935', '1935年3月4—17日'),
    ('R020354', 'Yasin al-Hashimi', '亚辛·哈希米', 1935, 1936, HG, X, X, '17 March 1935 – 30 October 1936 (deposed in the Bakr Sidqi coup)', '1935年3月17日—1936年10月30日（于巴克尔·西德基政变中被废）'),
    ('R020355', 'Hikmat Sulayman', '希克马特·苏莱曼', 1936, 1937, HG, X, X, '30 October 1936 – 17 August 1937', '1936年10月30日—1937年8月17日'),
    ('R020356', 'Jamil al-Midfai', '贾米勒·迈德法伊', 1937, 1938, HG, X, X, '17 August 1937 – 25 December 1938', '1937年8月17日—1938年12月25日'),
    ('R020357', 'Nuri al-Said', '努里·赛义德', 1938, 1940, HG, X, X, '25 December 1938 – 31 March 1940', '1938年12月25日—1940年3月31日'),
    ('R020358', 'Faisal II', '费萨尔二世', 1939, 1958, MO, X, X, 'son, from 4 April 1939 (regency to 2 May 1953); killed 14 July 1958', '其子，1939年4月4日起（摄政至1953年5月2日）；1958年7月14日被杀', '', KING),
    (None, 'Abd al-Ilah', '阿卜杜勒-伊拉', 1939, 1941, RG, X, X, 'crown prince, regent 4 April 1939 – 1 April 1941 (deposed by Rashid Ali\'s coup)', '王储，摄政，1939年4月4日—1941年4月1日（为拉希德·阿里政变所废）', '', REG),
    ('R020359', 'Rashid Ali al-Gaylani', '拉希德·阿里·盖拉尼', 1940, 1941, HG, X, X, '31 March 1940 – 3 February 1941', '1940年3月31日—1941年2月3日'),
    ('R020360', 'Taha al-Hashimi', '塔哈·哈希米', 1941, 1941, HG, X, X, '3 February – 13 April 1941 (deposed)', '1941年2月3日—4月13日（被废）'),
    (None, 'Sharaf bin Rajeh', '谢拉夫·本·拉吉赫', 1941, 1941, RG, X, X, 'regent named by Rashid Ali\'s government, 1 April – 1 June 1941 (fled)', '拉希德·阿里政府所立之摄政，1941年4月1日—6月1日（出逃）', '', REG),
    ('R020361', 'Rashid Ali al-Gaylani', '拉希德·阿里·盖拉尼', 1941, 1941, HG, X, X, '13 April – 30 May 1941 (Government of National Defence; deposed)', '1941年4月13日—5月30日（国防政府；被废）'),
    ('R020362', 'Jamil al-Midfai', '贾米勒·迈德法伊', 1941, 1941, HG, X, X, '4 June – 10 October 1941', '1941年6月4日—10月10日'),
    (None, 'Abd al-Ilah', '阿卜杜勒-伊拉', 1941, 1953, RG, X, X, 'regent again, 1 June 1941 – 2 May 1953', '再任摄政，1941年6月1日—1953年5月2日', '', REG),
    ('R020363', 'Nuri al-Said', '努里·赛义德', 1941, 1944, HG, X, X, '10 October 1941 – 4 June 1944', '1941年10月10日—1944年6月4日'),
    ('R020364', 'Hamdi al-Pachachi', '哈姆迪·帕恰奇', 1944, 1946, HG, X, X, '4 June 1944 – 23 February 1946', '1944年6月4日—1946年2月23日'),
    ('R020365', 'Tawfiq al-Suwaidi', '陶菲克·苏韦迪', 1946, 1946, HG, X, X, '23 February – 1 June 1946', '1946年2月23日—6月1日'),
    ('R020366', 'Arshad al-Umari', '阿尔沙德·乌马里', 1946, 1946, HG, X, X, '1 June – 21 November 1946', '1946年6月1日—11月21日'),
    ('R020367', 'Nuri al-Said', '努里·赛义德', 1946, 1947, HG, X, X, '21 November 1946 – 29 March 1947', '1946年11月21日—1947年3月29日'),
    ('R020368', 'Salih Jabr', '萨利赫·贾布尔', 1947, 1948, HG, X, X, '29 March 1947 – 29 January 1948', '1947年3月29日—1948年1月29日'),
    ('R020369', 'Muhammad al-Sadr', '穆罕默德·萨德尔', 1948, 1948, HG, X, X, '29 January – 26 June 1948', '1948年1月29日—6月26日'),
    ('R020370', 'Muzahim al-Pachachi', '穆扎希姆·帕恰奇', 1948, 1949, HG, X, X, '26 June 1948 – 6 January 1949', '1948年6月26日—1949年1月6日'),
    ('R020371', 'Nuri al-Said', '努里·赛义德', 1949, 1949, HG, X, X, '6 January – 10 December 1949', '1949年1月6日—12月10日'),
    ('R020372', 'Ali Jawdat al-Ayyubi', '阿里·焦达特·阿尤比', 1949, 1950, HG, X, X, '10 December 1949 – 5 February 1950', '1949年12月10日—1950年2月5日'),
    ('R020373', 'Tawfiq al-Suwaidi', '陶菲克·苏韦迪', 1950, 1950, HG, X, X, '5 February – 15 September 1950', '1950年2月5日—9月15日'),
    ('R020374', 'Nuri al-Said', '努里·赛义德', 1950, 1952, HG, X, X, '15 September 1950 – 12 July 1952', '1950年9月15日—1952年7月12日'),
    ('R020375', 'Mustafa Mahmud al-Umari', '穆斯塔法·马哈茂德·乌马里', 1952, 1952, HG, X, X, '12 July – 23 November 1952', '1952年7月12日—11月23日'),
    ('R020376', 'Nureddin Mahmud', '努尔丁·马哈茂德', 1952, 1953, HG, X, X, '23 November 1952 – 29 January 1953', '1952年11月23日—1953年1月29日'),
    ('R020377', 'Jamil al-Midfai', '贾米勒·迈德法伊', 1953, 1953, HG, X, X, '29 January – 17 September 1953', '1953年1月29日—9月17日'),
    ('R020378', 'Muhammad Fadhel al-Jamali', '穆罕默德·法德勒·贾马利', 1953, 1954, HG, X, X, '17 September 1953 – 29 April 1954', '1953年9月17日—1954年4月29日'),
    ('R020379', 'Arshad al-Umari', '阿尔沙德·乌马里', 1954, 1954, HG, X, X, '29 April – 4 August 1954', '1954年4月29日—8月4日'),
    ('R020380', 'Nuri al-Said', '努里·赛义德', 1954, 1957, HG, X, X, '4 August 1954 – 20 June 1957', '1954年8月4日—1957年6月20日'),
    ('R020381', 'Ali Jawdat al-Ayyubi', '阿里·焦达特·阿尤比', 1957, 1957, HG, X, X, '20 June – 15 December 1957', '1957年6月20日—12月15日'),
    ('R020382', 'Abdul-Wahab Mirjan', '阿卜杜勒-瓦哈卜·米尔詹', 1957, 1958, HG, X, X, '15 December 1957 – 3 March 1958', '1957年12月15日—1958年3月3日'),
    ('R020383', 'Nuri al-Said', '努里·赛义德', 1958, 1958, HG, X, X, '3 March – 18 May 1958 (then prime minister of the Arab Federation)', '1958年3月3日—5月18日（后任阿拉伯联邦总理）'),
    ('R020384', 'Ahmad Mukhtar Baban', '艾哈迈德·穆赫塔尔·巴班', 1958, 1958, HG, X, X, '18 May – 14 July 1958 (deposed)', '1958年5月18日—7月14日（被废）')],
   QSRC, title=PM)

# --- Imamate of Oman (add)
RR(IMA, ('enwiki "Imamate of Oman", "Treaty of Seeb", "Salim bin Rashid al-Kharusi" and "Ghalib bin Ali"', '英文维基“阿曼伊玛目国”“锡卜条约”“萨利姆·本·拉希德·哈鲁西”与“加利卜·本·阿里”'), [
    (None, 'Salim bin Rashid al-Kharusi', '萨利姆·本·拉希德·哈鲁西', 1913, 1920, MO, X, X, 'elected imam 1913; assassinated July 1920', '1913年被推为伊玛目；1920年7月遇刺'),
    (None, 'Muhammad bin Abdullah al-Khalili', '穆罕默德·本·阿卜杜拉·哈利利', 1920, 1954, MO, X, X, 'elected 1920; d. 3 May 1954', '1920年当选；1954年5月3日卒'),
    (None, 'Ghalib bin Ali al-Hinai', '加利卜·本·阿里·希奈', 1954, 1955, MO, X, X, 'elected 1954; Nizwa occupied December 1955; led the revolt of 1957–1959 from exile and the Jebel Akhdar', '1954年当选；1955年12月奈兹瓦被占；1957—1959年自流亡地与绿山领导起事')],
   IMSRC, title=IMAM)

# ------------------------------------------------------------------ 4. attributes (§7)
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'] or 2026)) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='exact', ep='exact'):
    open_end = (e == 2026 and not d.spans(pid)[-1]['end'])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=('' if open_end else ep)).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=('' if open_end else e), is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS, THEO, TRIB, CONST, PARL, PRESR, MIL, PARTY, PROV = ('gov.mon.absolute', 'gov.theocracy', 'gov.confed.tribal', 'gov.mon.constitutional', 'gov.rep.parliamentary',
                                                         'gov.rep.presidential', 'gov.military', 'gov.party', 'gov.provisional')
def S(pid, govs, caps, rel, lang, eth):
    """rel/lang/eth rows: (value, en, zh[, cert[, start, end[, role]]])"""
    s_, e_ = whole(pid)
    for i, g_ in enumerate(govs):
        att_rng(pid, 'government_type', g_[0], '', g_[3] or s_, g_[4] or e_, 'true' if i == 0 else 'false', g_[1], g_[2])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role0 in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4] or s_, r[5] or e_) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, r[6] if len(r) > 6 else role0, a, b, 'true' if i == 0 else 'false', en, zh, (r[3] if len(r) > 3 and r[3] else 'probable'))
AR_L = [('lang.arabic', 'Arabic', '阿拉伯语')]
AR_E = lambda en, zh: [('eth.arab', en, zh)]
S(OMN, [(ABS, 'Rule of the Al Bu Said sultan, advised by British agents and officers; the Basic Statute (1996) codified the monarchy', '布赛义德家族苏丹之统治，有英国代表与军官为顾问；《国家基本法》（1996年）成文化君主制', 0, 0)],
  [('place.muscat', 0, 0, 'Muscat; Said bin Taimur resided at Salalah from 1958', '马斯喀特；赛义德·本·泰穆尔1958年起驻萨拉拉')],
  [('rel.ibadi_islam', 'Ibadi Islam of the dynasty', '王朝所奉之伊巴德派伊斯兰教')], AR_L, AR_E('The Al Bu Said of the Azd', '阿兹德部之布赛义德家族'))
S(SAU, [(ABS, 'Absolute monarchy of the Al Saud with the Wahhabi scholars; a Council of Ministers from 1953 and the Basic Law of 1992', '沙特家族与瓦哈比学者之绝对君主制；1953年设内阁，1992年颁《基本法》', 0, 0)],
  [('place.riyadh', 0, 0, 'Riyadh; the foreign ministry and embassies were at Jeddah until the 1980s', '利雅得；外交部与各国使馆至1980年代仍在吉达')],
  [('rel.sunni_islam', 'Sunni Islam (Hanbali) in the Wahhabi tradition', '瓦哈比传统之逊尼派伊斯兰教（罕百里派）')], AR_L, AR_E('The Al Saud', '沙特家族'))
S(IDR, [(THEO, 'Rule of the Idrisi sayyid as imam and emir over the Tihama tribes', '伊德里斯家族赛义德以伊玛目兼埃米尔统治提哈迈诸部', 0, 0)], [('place.sabya', 0, 0, 'Sabya', '萨卜亚')],
  [('rel.sunni_islam', 'Sunni Islam with the Idrisiyya Sufi order of the ruling house', '逊尼派伊斯兰教，统治家族奉伊德里西苏非教团')], AR_L, AR_E('The Idrisi sayyids', '伊德里斯家族诸赛义德'))
S(UAS, [(TRIB, 'Rule of the Al Aidh sheikh over the Asir highland tribes', '阿伊德家族谢赫对阿西尔高原诸部之统治', 0, 0)], [('place.abha', 0, 0, 'Abha', '艾卜哈')],
  [('rel.sunni_islam', 'Sunni Islam', '逊尼派伊斯兰教')], AR_L, AR_E('The Al Aidh of the Asir tribe', '阿西尔部之阿伊德家族'))
S(ADR, [(PARL, 'Parliamentary republic with the National Council (1918) and a parliament (from December 1918)', '设国民议会（1918年）与议会（1918年12月起）之议会共和国', 0, 0)],
  [('place.ganja', 1918, 1918, 'Ganja, until Baku was taken (September 1918)', '甘贾，至取巴库（1918年9月）'), ('place.baku', 1918, 1920, 'Baku', '巴库')],
  [('rel.shia_islam', 'A secular republic; Shia Islam the majority religion', '世俗共和国；什叶派伊斯兰教为多数宗教', '', 0, 0, 'majority')],
  [('lang.azerbaijani', 'Azerbaijani, the state language from 1918', '阿塞拜疆语，1918年起为国语')], [('eth.azerbaijani', 'Azerbaijanis', '阿塞拜疆人')])
S(ARM, [(PARL, 'Parliamentary republic of the Armenian National Council and parliament, governed by the Dashnaktsutyun', '亚美尼亚国民议会与议会之议会共和国，由达什纳克党执政', 0, 0)], [('place.yerevan', 0, 0, 'Yerevan', '埃里温')],
  [('rel.oriental_orthodoxy', 'The Armenian Apostolic Church of the majority (no state religion)', '多数民众所奉之亚美尼亚使徒教会（未定国教）', '', 0, 0, 'majority')],
  [('lang.armenian', 'Armenian', '亚美尼亚语')], [('eth.armenian', 'Armenians', '亚美尼亚人')])
S(GEO, [(PARL, 'Parliamentary republic: the National Council, then the Constituent Assembly (1919) and the constitution of 1921', '议会共和国：国民议会，后为立宪会议（1919年）与1921年宪法', 0, 0)], [('place.tiflis', 0, 0, 'Tiflis (Tbilisi)', '梯弗里斯（第比利斯）')],
  [('rel.eastern_orthodoxy', 'The Georgian Orthodox Church of the majority; church and state separated', '多数民众所奉之格鲁吉亚东正教会；政教分离', '', 0, 0, 'majority')],
  [('lang.georgian', 'Georgian', '格鲁吉亚语')], [('eth.georgian', 'Georgians', '格鲁吉亚人')])
S(YEM, [(THEO, 'Zaydi imamate-kingdom of the Hamid al-Din: the imam as king, with his sons as governors', '哈米德丁家族之栽德派伊玛目王国：伊玛目即国王，诸子为总督', 0, 0)],
  [('place.sanaa', 1918, 1948, 'Sana\'a', '萨那'), ('place.taiz', 1948, 1962, 'Taiz, the court of Imam Ahmad', '塔伊兹，伊玛目艾哈迈德之宫廷')],
  [('rel.zaydi_islam', 'Zaydi Shia Islam of the imams; Shafi\'i Sunnis in Tihama and Lower Yemen', '诸伊玛目所奉之栽德派；帖哈麦与下也门奉沙斐仪派逊尼')], AR_L, AR_E('The Hamid al-Din sayyids (Qasimi branch)', '哈米德丁家族赛义德（卡西米支）'))
S(GNA, [(PROV, 'Government of the Grand National Assembly: the Assembly held legislative and executive power through its acting ministers', '大国民议会政府：议会通过其代理部长兼掌立法与行政', 0, 0)], [('place.ankara', 0, 0, 'Ankara', '安卡拉')],
  [('rel.sunni_islam', 'Sunni Islam, the religion of the state under the law of 1921', '逊尼派伊斯兰教，依1921年法为国教')], [('lang.ottoman_turkish', 'Ottoman Turkish', '奥斯曼土耳其语')],
  [('eth.turkish', 'Turks', '土耳其人')])
S(TUR, [(PARTY, 'Single-party republic of the Republican People\'s Party; multi-party elections from 1946', '共和人民党一党共和国；1946年起多党选举', 1923, 1950),
        (PARL, 'Parliamentary republic (constitution of 1924)', '议会共和国（1924年宪法）', 1950, 1960),
        (MIL, 'Military rule of the National Unity Committee', '民族团结委员会之军政', 1960, 1961),
        (PARL, 'Parliamentary republic (constitution of 1961)', '议会共和国（1961年宪法）', 1961, 1980),
        (MIL, 'Military rule of the National Security Council', '国家安全委员会之军政', 1980, 1983),
        (PARL, 'Parliamentary republic (constitution of 1982)', '议会共和国（1982年宪法）', 1983, 2018),
        (PRESR, 'Presidential republic under the constitution as amended in 2017', '依2017年修宪之总统制共和国', 2018, 0)],
  [('place.ankara', 0, 0, 'Ankara', '安卡拉')],
  [('rel.sunni_islam', 'Islam the religion of the state until the amendment of 1928', '伊斯兰教为国教，至1928年修宪', '', 1923, 1928),
   ('rel.sunni_islam', 'A secular republic from 1928 (laiklik in the constitution from 1937); Sunni Islam the majority religion', '1928年起为世俗共和国（1937年世俗主义入宪）；逊尼派伊斯兰教为多数宗教', '', 1928, 0, 'majority')],
  [('lang.ottoman_turkish', 'Ottoman Turkish in the Arabic script', '阿拉伯字母之奥斯曼土耳其语', '', 1923, 1928),
   ('lang.turkish', 'Turkish in the Latin alphabet from November 1928', '1928年11月起之拉丁字母土耳其语', '', 1928, 0)],
  [('eth.turkish', 'Turks', '土耳其人')])
S(IRN, [(CONST, 'Constitutional monarchy under the constitution of 1906–1907, with the shahs\' personal rule', '依1906—1907年宪法之君主立宪制，沙阿实行个人统治', 0, 0)], [('place.tehran', 0, 0, 'Tehran', '德黑兰')],
  [('rel.twelver_islam', 'Twelver Shia Islam, the official religion under the constitution', '十二伊玛目什叶派，宪法所定国教')], [('lang.persian', 'Persian', '波斯语')], [('eth.persian', 'The Pahlavi house (Mazandarani origin)', '巴列维家族（马赞达兰出身）')])
S(IRQ, [(CONST, 'Constitutional monarchy under the Organic Law of 1925', '依1925年《组织法》之君主立宪制', 0, 0)], [('place.baghdad', 0, 0, 'Baghdad', '巴格达')],
  [('rel.islam', 'Islam the religion of the state (Organic Law, art. 13); Shia majority, Sunni ruling elite', '伊斯兰教为国教（《组织法》第13条）；什叶派居多，统治精英为逊尼派')], AR_L,
  AR_E('The Hashemites of the Hejaz', '汉志之哈希姆家族'))
S(IMA, [(THEO, 'Elective Ibadi imamate with walis and qadis', '设瓦利与法官之推举伊巴德派伊玛目统治', 0, 0)], [('place.nizwa', 0, 0, 'Nizwa', '奈兹瓦')],
  [('rel.ibadi_islam', 'Ibadi Islam', '伊巴德派伊斯兰教')], AR_L, AR_E('The Ibadi tribes of the interior (Hinawi and Ghafiri)', '内陆伊巴德派诸部（希纳维与加菲里）'))

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, (aen + ' ' + pen).strip(), azh + pzh)
def GA(name, yrs, a, ay, extra=('', ''), cert='probable'):
    return (a, ay, 'gis', CLIO, cert, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + extra[0] if extra[0] else ''),
            f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + extra[1])
def EA(a, ay, en, zh):
    return (a, ay, 'estimate', W, 'disputed', f'Area: estimate (order of magnitude): {en}', f'面积：估计（数量级）：{zh}')
def EP(p, py, en, zh):
    return (p, py, 'estimate', W, 'disputed', f'Population: estimate (order of magnitude): {en}', f'人口：估计（数量级）：{zh}')
def CP(p, py, page, kind='census'):
    lab = {'census': ('census', '普查'), 'un': ('UN estimate', '联合国估计')}[kind]
    return (p, py, 'census' if kind == 'census' else 'published', W, 'probable', f'Population: {lab[0]} {py}, {p:g} million (enwiki "{page}").',
            f'人口：{py}年{lab[1]}，{p:g}百万（英文维基“{page}”）。')
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
NOP = ('(no Cliopatria polygon)', '（Cliopatria无多边形）')
DT, DI, DS, DO, DY = 'Demographics of Turkey', 'Demographics of Iran', 'Demographics of Saudi Arabia', 'Demographics of Oman', 'Demographics of Yemen'
MEAS = {
    OMN: [MM(GA('Sultanate of Oman', '1856–1869', 79.4, 1860), EP(0.35, 1860, 'the coast and the interior towns.', '沿海与内陆城镇。')),
          MM(GA('Sultanate of Oman', '1880–1897', 192.1, 1890), EP(0.4, 1890, 'the coast and the interior towns.', '沿海与内陆城镇。')),
          MM(GA('Sultanate of Muscat and Oman', '1916–1919', 34.0, 1918, ('Muscat and the coast during the imamate\'s revolt.', '伊玛目起事期间之马斯喀特与沿海。')), EP(0.2, 1918, 'Muscat, the Batinah and Sur.', '马斯喀特、巴提奈与苏尔。')),
          MM(GA('Sultanate of Muscat and Oman', '1946', 307.8, 1946, ('Includes the interior that the imamate held until 1955.', '含伊玛目国据有至1955年之内陆。'), 'disputed'), CP(0.557, 1960, DO, 'un')),
          MM(GA('Sultanate of Oman', '1973–2023', 314.1, 2003), CP(2.34, 2003, DO)),
          MM(GA('Sultanate of Oman', '2024', 314.1, 2024), CP(5.27, 2024, DO))],
    SAU: [MM(GA('Emirate of Nejd', '1905–1912', 375.5, 1910), EP(0.5, 1910, 'southern Najd and al-Qasim.', '南纳季德与卡西姆。')),
          MM(GA('Emirate of Nejd', '1913–1915', 453.6, 1914), EP(0.8, 1914, 'Najd and al-Hasa.', '纳季德与哈萨。')),
          MM(GA('Kingdom of Saudi Arabia', '1936–1942', 1915.2, 1940), CP(3.09, 1950, DS, 'un')),
          MM(GA('Kingdom of Saudi Arabia', '1960–1966', 1915.4, 1960), CP(4.166, 1960, DS, 'un')),
          MM(GA('Kingdom of Saudi Arabia', '1969–1972', 1923.4, 1970), EP(5.8, 1970, 'between the UN series of 1960 and the census of 1974.', '介于1960年联合国序列与1974年普查之间。')),
          MM(GA('Kingdom of Saudi Arabia', '1991–2023', 1929.2, 1992), EP(16.9, 1992, 'the census of 1992 as commonly cited (not read in this batch).', '1992年普查之通行数字（本批次未读）。')),
          MM(GA('Kingdom of Saudi Arabia', '1991–2023', 1929.2, 2011), CP(25.09, 2011, DS)),
          MM(GA('Kingdom of Saudi Arabia', '2024', 1929.2, 2024), CP(32.18, 2022, DS))],
    IDR: [MM(GA('Asir', '1917–1921', 95.6, 1920, ('May include the Asir highlands, which the Idrisi held only as overlord.', '或含伊德里斯仅为宗主之阿西尔高原。'), 'disputed'), EP(0.4, 1920, 'Tihamat Asir and the Farasan Islands.', '提哈迈阿西尔与法拉桑群岛。'))],
    UAS: [MM(EA(17, 1918, 'Abha and the highland tribes ' + NOP[0] + '.', '艾卜哈与高原诸部' + NOP[1] + '。'), EP(0.12, 1918, 'the Asir highlands round Abha.', '艾卜哈一带之阿西尔高原。'))],
    ADR: [MM(GA('Azerbaijan Democratic Republic', '1918', 87.5, 1918), EP(2.9, 1918, 'the governorates of Baku and Elisabethpol (enwiki infobox: 2,861,862 in 1917).', '巴库与伊丽莎白波尔二省（英文维基信息框：1917年2,861,862人）。'))],
    ARM: [MM(GA('Armenia', '1919', 40.9, 1919), EP(1.0, 1919, 'including refugees from the Ottoman provinces.', '含来自奥斯曼诸省之难民。'))],
    GEO: [MM(GA('Georgia', '1919', 72.9, 1919, ('enwiki gives 107,600 km² for 1919 with the claimed districts.', '英文维基作1919年107,600平方公里，含所主张之地区。')),
             (2.5, 1919, 'published', W, 'probable', 'Population: 2.5 million in 1919 (enwiki infobox).', '人口：1919年2.5百万（英文维基信息框）。'))],
    YEM: [MM(GA('North Yemen', '1919–1925', 181.4, 1925), EP(3.0, 1925, 'the northern highlands and Tihama.', '北部高原与帖哈麦。')),
          MM(GA('North Yemen', '1936–1986', 151.1, 1955), EP(3.8, 1950, 'about four-fifths of the UN figure for all Yemen (4.71 million in 1950, enwiki "' + DY + '").', '约为联合国全也门数字之五分之四（1950年4.71百万，英文维基“也门人口”）。')),
          MM(EA(42, 1965, 'the northern and eastern highlands held by the royalists ' + NOP[0] + '.', '保皇派所据之北部与东部高原' + NOP[1] + '。'), EP(1.25, 1965, 'the royalist-held highlands.', '保皇派所据高原。'))],
    GNA: [MM(EA(620, 1921, 'Anatolia held by the Ankara government, without the Greek, French and Allied zones ' + NOP[0] + '.', '安卡拉政府所据之安纳托利亚，不含希腊、法国与协约国占领区' + NOP[1] + '。'),
             EP(12, 1921, 'Anatolia outside the occupied zones.', '占领区以外之安纳托利亚。'))],
    TUR: [MM(GA('Republic of Turkey', '1924–1935', 763.3, 1935), CP(16.158, 1935, DT)), MM(GA('Republic of Turkey', '1945', 768.3, 1945), CP(18.79, 1945, DT)),
          MM(GA('Republic of Turkey', '1949–2005', 768.2, 1955), CP(24.065, 1955, DT)), MM(GA('Republic of Turkey', '1949–2005', 768.2, 1960), CP(27.755, 1960, DT)),
          MM(GA('Republic of Turkey', '1949–2005', 768.2, 1970), CP(35.605, 1970, DT)), MM(GA('Republic of Turkey', '1949–2005', 768.2, 1980), CP(44.737, 1980, DT)),
          MM(GA('Republic of Turkey', '1949–2005', 768.2, 1990), CP(56.473, 1990, DT)), MM(GA('Republic of Turkey', '2006–2013', 768.0, 2010), CP(73.723, 2010, DT)),
          MM(GA('Republic of Turkey', '2014–2023', 767.6, 2020), CP(83.614, 2020, DT))],
    IRN: [MM(GA('Pahlavi Dynasty', '1932–1935', 1624.3, 1935), EP(13, 1935, 'before the first census (1956).', '首次普查（1956年）之前。')),
          MM(GA('Pahlavi Dynasty', '1947–1975', 1624.3, 1950), CP(16.833, 1950, DI, 'un')),
          MM(GA('Pahlavi Dynasty', '1947–1975', 1624.3, 1956), CP(18.955, 1956, DI)),
          MM(GA('Pahlavi Dynasty', '1976–1978', 1624.3, 1976), CP(33.709, 1976, DI))],
    IRQ: [MM(GA('Kingdom of Iraq', '1932–1935', 434.1, 1935), EP(3.5, 1935, 'before the census of 1947.', '1947年普查之前。')),
          MM(GA('Kingdom of Iraq', '1947–1955', 434.1, 1950), EP(5.2, 1950, 'between the censuses of 1947 and 1957 as commonly cited (4.8 and 6.3 million; not read in this batch).', '介于1947与1957年普查之通行数字之间（4.8与6.3百万；本批次未读）。'))],
    IMA: [MM(GA('Imamate of Oman', '1913–1918', 103.9, 1918), EP(0.2, 1918, 'the interior oases of Nizwa, Rustaq, Ibri and the Sharqiyah.', '奈兹瓦、鲁斯塔格、伊卜里与东部省之内陆绿洲。'))]}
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
ev('Battle of Riyadh (1902)', '利雅得之战（1902年）', 'evt.restoration', 1902, 1902, [(SAU, 'party', 'start')],
   'Abdulaziz bin Abdul Rahman and about forty men took the Masmak fort and killed the Rashidi governor Ajlan (13–15 January 1902).', '阿卜杜勒阿齐兹·本·阿卜杜·拉赫曼率约四十人取马斯马克堡，杀拉希德家总督阿杰兰（1902年1月13—15日）。',
   place_id='place.riyadh', wikidata='Q2943187')
ev('Saudi conquest of al-Hasa', '沙特征服哈萨', 'evt.annexation', 1913, 1913, [(SAU, 'party', 'phase'), (OTT, 'affected', '')],
   'Ibn Saud took Hofuf and expelled the Ottoman garrison from al-Hasa (May 1913).', '伊本·沙特取胡富夫，逐奥斯曼驻军于哈萨（1913年5月）。', wikidata='Q16692266')
ev('Treaty of Darin', '达林条约', 'evt.treaty', 1915, 1915, [(SAU, 'affected', 'end'), (UK, 'party', '')],
   'Ibn Saud and Percy Cox signed the treaty on Tarut island (26 December 1915): British protection and recognition, and no dealings with other powers (art. III).', '伊本·沙特与珀西·考克斯于塔鲁特岛签约（1915年12月26日）：英国之保护与承认，不与他国往来（第三条）。',
   src='enwiki;' + DARIN, wikidata='Q7837031')
ev('Treaty of Jeddah (1927)', '吉达条约（1927年）', 'evt.treaty', 1927, 1927, [(SAU, 'party', 'start'), (UK, 'party', '')],
   'Britain recognised the independence of the King of the Hejaz and of Nejd; the treaty superseded that of Darin (20 May 1927).', '英国承认汉志与内志国王之独立；条约取代《达林条约》（1927年5月20日）。', wikidata='Q17035545')
ev('Ikhwan revolt', '伊赫万叛乱', 'evt.revolt', 1927, 1930, [(SAU, 'party', '')],
   'The Ikhwan leaders Faisal al-Duwaish and Sultan bin Bajad rose against Ibn Saud; defeated at Sabilla (March 1929).', '伊赫万首领费萨尔·杜韦什与苏尔坦·本·巴贾德起兵反伊本·沙特；败于萨比拉（1929年3月）。', wikidata='Q3938020')
ev('Saudi–Yemeni war (1934)', '沙特—也门战争（1934年）', 'evt.war', 1934, 1934, [(SAU, 'party', ''), (YEM, 'party', '')],
   'Saudi armies under Saud and Faisal advanced into Yemen and took Hodeidah; the Treaty of Taif (May–June 1934) left Asir, Jizan and Najran to Saudi Arabia.', '沙特与费萨尔所率沙特军入也门，取荷台达；《塔伊夫条约》（1934年5—6月）将阿西尔、吉赞与纳季兰归沙特。', wikidata='Q1367731')
ev('Grand Mosque seizure', '禁寺围困事件', 'evt.revolt', 1979, 1979, [(SAU, 'party', '')],
   'Juhayman al-Otaybi\'s followers held the Masjid al-Haram in Mecca for two weeks (November–December 1979).', '朱海曼·奥泰比之追随者占麦加禁寺两周（1979年11—12月）。', place_id='place.mecca', wikidata='Q829839')
ev('Gulf War', '海湾战争', 'evt.war', 1990, 1991, [(SAU, 'party', '')],
   'The coalition based in Saudi Arabia expelled Iraq from Kuwait (August 1990 – February 1991).', '驻沙特之联军将伊拉克逐出科威特（1990年8月—1991年2月）。', wikidata='Q37643')
ev('Basic Law of Saudi Arabia', '沙特阿拉伯基本法', 'evt.constitution', 1992, 1992, [(SAU, 'party', '')],
   'King Fahd decreed the Basic Law of Governance (1 March 1992).', '法赫德国王颁布《治理基本法》（1992年3月1日）。', wikidata='Q2616122')
ev('Muscat rebellion', '马斯喀特叛乱', 'evt.revolt', 1913, 1920, [(IMA, 'party', 'start'), (OMN, 'party', '')],
   'The tribes of the interior under Imam Salim bin Rashid took Nizwa and threatened Muscat, defended by Indian Army troops.', '内陆诸部在伊玛目萨利姆·本·拉希德率领下取奈兹瓦，威胁印度军所守之马斯喀特。', wikidata='Q78161737')
ev('Treaty of Seeb', '锡卜条约', 'evt.treaty', 1920, 1920, [(IMA, 'party', ''), (OMN, 'party', '')],
   'The sultan\'s government and the Omanis of the interior settled their war through the British political agent (25 September 1920).', '苏丹政府与内陆阿曼人经英国政治代表居间了结战事（1920年9月25日）。', src='enwiki;' + ESIB, wikidata='Q7837228')
ev('Jebel Akhdar War', '绿山战争', 'evt.war', 1954, 1959, [(IMA, 'affected', 'end'), (OMN, 'party', ''), (UK, 'party', '')],
   'The sultan\'s forces occupied Fahud (1954) and Nizwa (December 1955); the revolt of Talib bin Ali on the Jebel Akhdar was crushed with British forces (1959).', '苏丹之军占法胡德（1954年）与奈兹瓦（1955年12月）；塔利卜·本·阿里于绿山之起事在英军协助下被平定（1959年）。', wikidata='Q6172500')
ev('Dhofar rebellion', '佐法尔叛乱', 'evt.civil_war', 1962, 1976, [(OMN, 'party', '')],
   'A rising in Dhofar, Marxist after 1968, was defeated with British, Iranian and Jordanian help.', '佐法尔起事，1968年后转为马克思主义，在英国、伊朗与约旦协助下被平定。', wikidata='Q2363565')
ev('1970 Omani coup d\'état', '1970年阿曼政变', 'evt.coup', 1970, 1970, [(OMN, 'party', 'phase')],
   'Qaboos bin Said deposed his father at Salalah with British support (23 July 1970).', '卡布斯·本·赛义德在英国支持下于萨拉拉废其父（1970年7月23日）。', wikidata='Q48815086')
ev('Basic Statute of Oman', '阿曼国家基本法', 'evt.constitution', 1996, 1996, [(OMN, 'party', '')],
   'Sultan Qaboos decreed the Basic Statute of the State (6 November 1996).', '卡布斯苏丹颁布《国家基本法》（1996年11月6日）。', wikidata='Q4867007')
ev('Turkish War of Independence', '土耳其独立战争', 'evt.war', 1919, 1923, [(GNA, 'party', ''), (GRC, 'party', ''), (ARM, 'party', '')],
   'The national movement fought Greece, Armenia, France and the Istanbul government; the Greek army was defeated in the Great Offensive (August–September 1922).', '民族运动与希腊、亚美尼亚、法国及伊斯坦布尔政府交战；希腊军于大攻势（1922年8—9月）中败北。', wikidata='Q234738')
ev('Treaty of Lausanne', '洛桑条约', 'evt.treaty', 1923, 1923, [(GNA, 'party', ''), (UK, 'party', '')],
   'The Ankara government and the Allies signed the peace (24 July 1923), recognising Turkey\'s borders.', '安卡拉政府与协约国签订和约（1923年7月24日），承认土耳其疆界。', wikidata='Q193258')
ev('Abolition of the Caliphate', '废除哈里发制', 'evt.reform', 1924, 1924, [(TUR, 'party', '')],
   'The Grand National Assembly abolished the caliphate and exiled the Ottoman dynasty (3 March 1924).', '大国民议会废哈里发制并放逐奥斯曼皇室（1924年3月3日）。', wikidata='Q2821698')
ev('1960 Turkish coup d\'état', '1960年土耳其政变', 'evt.coup', 1960, 1960, [(TUR, 'party', '')],
   'Army officers overthrew the Democrat Party government (27 May 1960).', '军官推翻民主党政府（1960年5月27日）。', wikidata='Q1859259')
ev('1971 Turkish military memorandum', '1971年土耳其军方备忘录', 'evt.coup', 1971, 1971, [(TUR, 'party', '')],
   'The chiefs of staff forced Demirel\'s government to resign (12 March 1971).', '总参谋部迫使德米雷尔政府辞职（1971年3月12日）。', wikidata='Q931943')
ev('Turkish invasion of Cyprus', '土耳其入侵塞浦路斯', 'evt.invasion', 1974, 1974, [(TUR, 'party', ''), (CYP, 'affected', '')],
   'Turkish forces landed after the Greek-backed coup in Cyprus and took the north of the island (July–August 1974).', '塞浦路斯希腊支持之政变后土耳其军登陆，取该岛北部（1974年7—8月）。', wikidata='Q1050999')
ev('1980 Turkish coup d\'état', '1980年土耳其政变', 'evt.coup', 1980, 1980, [(TUR, 'party', '')],
   'The armed forces under Kenan Evren took power (12 September 1980).', '凯南·埃夫伦领导之军队掌权（1980年9月12日）。', wikidata='Q1758028')
ev('2002 Turkish general election', '2002年土耳其大选', 'evt.election', 2002, 2002, [(TUR, 'party', 'phase')],
   'The Justice and Development Party won a parliamentary majority (3 November 2002).', '正义与发展党赢得议会多数（2002年11月3日）。', wikidata='Q1858615')
ev('2016 Turkish coup attempt', '2016年土耳其未遂政变', 'evt.coup', 2016, 2016, [(TUR, 'party', '')],
   'A faction of the armed forces failed to overthrow the government (15–16 July 2016).', '军队一派推翻政府未遂（2016年7月15—16日）。', wikidata='Q25906338')
ev('2017 Turkish constitutional referendum', '2017年土耳其修宪公投', 'evt.election', 2017, 2017, [(TUR, 'party', '')],
   'Voters approved the amendments introducing the executive presidency (16 April 2017).', '选民通过设立行政总统制之修正案（2017年4月16日）。', wikidata='Q28062036')
ev('Anglo-Soviet invasion of Iran', '英苏入侵伊朗', 'evt.invasion', 1941, 1941, [(IRN, 'affected', 'phase'), (UK, 'party', ''), (USSR, 'party', '')],
   'British and Soviet forces invaded Iran (25 August 1941); Reza Shah abdicated in favour of his son (16 September).', '英苏军队入侵伊朗（1941年8月25日）；礼萨沙让位于其子（9月16日）。', wikidata='Q541369')
ev('Abadan Crisis', '阿巴丹危机', 'evt.economic_crisis', 1951, 1954, [(IRN, 'party', ''), (UK, 'party', '')],
   'Iran nationalised the Anglo-Iranian Oil Company (1951); Britain blockaded Iranian oil until the consortium agreement (1954).', '伊朗将英伊石油公司国有化（1951年）；英国封锁伊朗石油至财团协议（1954年）。', wikidata='Q304454')
ev('1953 Iranian coup d\'état', '1953年伊朗政变', 'evt.coup', 1953, 1953, [(IRN, 'party', 'phase'), (UK, 'party', '')],
   'Royalist officers with American and British backing overthrew Mosaddegh and installed Zahedi (19 August 1953).', '保皇派军官在英美支持下推翻摩萨台，立扎赫迪（1953年8月19日）。', wikidata='Q593774')
ev('White Revolution', '白色革命', 'evt.reform', 1963, 1963, [(IRN, 'party', 'phase')],
   'A referendum approved the shah\'s programme of land reform, women\'s suffrage and the literacy corps (26 January 1963).', '公投通过沙阿之土地改革、妇女选举权与扫盲队方案（1963年1月26日）。', wikidata='Q1068139')
ev('Iranian revolution', '伊朗革命', 'evt.revolution', 1978, 1979, [(IRN, 'affected', 'end'), (IRN_R, 'party', '')],
   'Mass protests drove the shah into exile (16 January 1979); the army declared neutrality and the monarchy fell (11 February 1979).', '大规模抗议迫沙阿流亡（1979年1月16日）；军队宣布中立，君主制倾覆（1979年2月11日）。', wikidata='Q126065')
ev('Simele massacre', '西梅勒屠杀', 'evt.mass_atrocity', 1933, 1933, [(IRQ, 'party', '')],
   'The Iraqi army killed Assyrian villagers in Simele and the Dohuk region (August 1933).', '伊拉克军于西梅勒与杜胡克一带屠杀亚述村民（1933年8月）。', wikidata='Q1481878')
ev('1936 Iraqi coup d\'état', '1936年伊拉克政变', 'evt.coup', 1936, 1936, [(IRQ, 'party', '')],
   'General Bakr Sidqi overthrew Yasin al-Hashimi\'s government (29 October 1936), the first coup in the modern Arab world.', '巴克尔·西德基将军推翻亚辛·哈希米政府（1936年10月29日），为现代阿拉伯世界首次政变。', wikidata='Q4563801')
ev('Anglo-Iraqi War', '英伊战争', 'evt.war', 1941, 1941, [(IRQ, 'party', 'phase'), (UK, 'party', '')],
   'British forces defeated Rashid Ali\'s government (May 1941) and restored the regent Abd al-Ilah.', '英军击败拉希德·阿里政府（1941年5月），恢复摄政阿卜杜勒-伊拉。', wikidata='Q696848')
ev('Baghdad Pact', '巴格达条约', 'evt.treaty', 1955, 1955, [(IRQ, 'party', ''), (TUR, 'party', ''), (IRN, 'party', ''), (UK, 'party', '')],
   'Iraq and Turkey signed a pact (24 February 1955) joined by Britain, Pakistan and Iran.', '伊拉克与土耳其签约（1955年2月24日），英国、巴基斯坦与伊朗加入。', wikidata='Q379850')
ev('Arab Federation', '阿拉伯联邦', 'evt.unification', 1958, 1958, [(IRQ, 'party', ''), (JOR, 'party', '')],
   'Iraq and Jordan formed a federation under Faisal II (14 February 1958), dissolved after the Iraqi revolution (July–August 1958).', '伊拉克与约旦组成以费萨尔二世为首之联邦（1958年2月14日），伊拉克革命后解散（1958年7—8月）。', src='enwiki;' + UIRQ, wikidata='Q146713')
ev('14 July Revolution', '7月14日革命', 'evt.revolution', 1958, 1958, [(IRQ, 'affected', 'end'), (IRQ_R, 'party', 'start')],
   'Officers under Abd al-Karim Qasim overthrew the monarchy; Faisal II and Abd al-Ilah were killed (14 July 1958).', '阿卜杜勒-卡里姆·卡西姆领导之军官推翻君主制；费萨尔二世与阿卜杜勒-伊拉被杀（1958年7月14日）。', place_id='place.baghdad', wikidata='Q2988530')
ev('Al-Waziri coup', '瓦齐里政变', 'evt.coup', 1948, 1948, [(YEM, 'party', 'phase')],
   'Imam Yahya was assassinated and Abdullah al-Wazir proclaimed imam (17 February 1948); Ahmad bin Yahya retook Sana\'a with the northern tribes (March 1948).', '伊玛目叶海亚遇刺，阿卜杜拉·瓦齐里称伊玛目（1948年2月17日）；艾哈迈德·本·叶海亚率北方诸部收复萨那（1948年3月）。', wikidata='Q8046810')
ev('North Yemen civil war', '北也门内战', 'evt.civil_war', 1962, 1970, [(YEM, 'affected', 'end'), (YAR_, 'party', 'start')],
   'The officers\' revolution of 26 September 1962 proclaimed the Yemen Arab Republic; royalists backed by Saudi Arabia fought republicans backed by Egypt until the settlement of 1970.', '1962年9月26日军官革命宣布成立阿拉伯也门共和国；沙特支持之保皇派与埃及支持之共和派交战，至1970年和解。', wikidata='Q521199')
ev('Armenian–Azerbaijani war (1918–1920)', '亚美尼亚—阿塞拜疆战争（1918—1920年）', 'evt.war', 1918, 1920, [(ADR, 'party', ''), (ARM, 'party', '')],
   'The two republics fought over Karabakh, Zangezur and Nakhchivan.', '两共和国争夺卡拉巴赫、赞格祖尔与纳希切万。', wikidata='Q2015687')
ev('Armeno-Georgian War', '亚美尼亚—格鲁吉亚战争', 'evt.war', 1918, 1918, [(ARM, 'party', ''), (GEO, 'party', '')],
   'A border war over Lori and Akhalkalaki (December 1918), ended by British mediation.', '争夺洛里与阿哈尔卡拉基之边界战争（1918年12月），经英国调停结束。', wikidata='Q1859103')
ev('Battle of Baku', '巴库之战', 'evt.battle', 1918, 1918, [(ADR, 'party', ''), (OTT, 'party', '')],
   'The Ottoman Army of Islam and Azerbaijani forces took Baku from the Centrocaspian Dictatorship and the British (15 September 1918).', '奥斯曼伊斯兰军与阿塞拜疆军自中里海独裁政府与英军手中取巴库（1918年9月15日）。', place_id='place.baku', wikidata='Q2568851')
ev('Soviet invasion of Azerbaijan', '红军入侵阿塞拜疆', 'evt.invasion', 1920, 1920, [(ADR, 'affected', 'end'), (RSFSR, 'party', '')],
   'The 11th Red Army entered Baku (28 April 1920).', '第十一红军进入巴库（1920年4月28日）。', wikidata='Q4075910')
ev('Turkish invasion of Armenia', '土耳其入侵亚美尼亚', 'evt.invasion', 1920, 1920, [(ARM, 'affected', ''), (GNA, 'party', '')],
   'Kâzım Karabekir\'s army took Kars and Alexandropol (September–November 1920); the Treaty of Alexandropol confined Armenia to the Yerevan province.', '卡泽姆·卡拉贝基尔之军取卡尔斯与亚历山德罗波尔（1920年9—11月）；《亚历山德罗波尔条约》将亚美尼亚限于埃里温省。', wikidata='Q957586')
ev('Soviet invasion of Georgia', '红军入侵格鲁吉亚', 'evt.invasion', 1921, 1921, [(GEO, 'affected', 'end'), (RSFSR, 'party', '')],
   'The Red Army invaded Georgia (February 1921) and took Tbilisi (25 February); the government went into exile (March).', '红军入侵格鲁吉亚（1921年2月），取第比利斯（2月25日）；政府流亡（3月）。', wikidata='Q60963')
ev('Treaty of Mecca (1926)', '麦加条约（1926年）', 'evt.treaty', 1926, 1926, [(IDR, 'affected', 'end'), (SAU, 'party', '')],
   'Al-Hasan al-Idrisi placed his territories under Ibn Saud\'s suzerainty and foreign relations, keeping the internal administration (21 October 1926).', '哈桑·伊德里西将其领土置于伊本·沙特宗主与外交之下，保留内政（1926年10月21日）。', src='enwiki;' + QAS)

# ------------------------------------------------------------------ 7. records
def X_(en, zh, s, e, outcome, rel, ren, rzh, src=W, sp='exact', ep='exact'):
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=WA, outcome=outcome, related_polity_id=rel,
                    reason_en=ren, reason_zh=rzh, source=src)
X_('Sheikhdom of Mohammerah (Khaz\'al)', '穆罕默拉酋长国（哈扎勒）', 1897, 1925, 'i1', IRN,
   'Tested (S184 C242): Khaz\'al ruled Mohammerah and Arabistan as sheikh of the Ka\'b from 1897 with British assurances (1902–1914) and great autonomy, but under Persian sovereignty: '
   'his house held the province\'s governorship by the shah\'s firman, Persia\'s customs administration worked at Mohammerah, and his own efforts to win British recognition of his independence '
   'failed; Reza Khan detained him in April 1925 (QDL). A Persian provincial lord, not de facto independent in foreign relations (I1)',
   '经检验（S184 C242）：哈扎勒自1897年以卡阿布部谢赫之身份统治穆罕默拉与阿拉比斯坦，得英国保证（1902—1914年），甚为自主，然在波斯主权之下：其家族凭沙之敕令领该省总督，波斯海关于穆罕默拉办事，'
   '其谋求英国承认其独立之努力亦未成；1925年4月为礼萨汗所拘（卡塔尔数字图书馆）。为波斯地方领主，对外关系上非事实独立（I1）', src='enwiki;' + QKH, sp='exact', ep='exact')
X_('Persian Socialist Soviet Republic (Gilan)', '波斯社会主义苏维埃共和国（吉兰）', 1920, 1921, 'i2_t3', IRN,
   'Tested (S184 C250): proclaimed at Rasht by Mirza Kuchik Khan\'s Jangalis with the Red Army\'s help after the Soviet landing at Anzali (May–June 1920); within weeks the Communist Party of '
   'Persia replaced Kuchik Khan\'s government in a coup under the influence of the Soviet commissar (July 1920), and the republic ended when the Soviets withdrew under the treaty of 1921 '
   '(September 1921). The patron re-made its government by a coup it directed within months (T3, standards §2 I2, S176 R5 reading)',
   '经检验（S184 C250）：苏俄于安扎利登陆（1920年5—6月）后，库切克汗之丛林派在红军协助下于拉什特宣布成立；数周内伊朗共产党在苏维埃政委影响下以政变取代库切克汗政府（1920年7月），'
   '苏俄依1921年条约撤军后共和国终结（1921年9月）。扶植者于数月内以其主导之政变改造其政府（T3，标准§2 I2，S176 R5之解读）', src=W)
X_('Kingdom of Kurdistan', '库尔德斯坦王国', 1922, 1924, 'defer', IRQ,
   'Tested (S184 C252; S212 D4 a): Sheikh Mahmud Barzanji, appointed governor of Sulaymaniyah by the British (September 1922), proclaimed himself king (November 1922) with a cabinet, army and '
   'newspaper, and held Sulaymaniyah until the Assyrian Levies took it (July 1924); enwiki dates the kingdom variously (September 1921 – July 1925, September 1922 – July 1924). Whether the '
   'British reoccupation of Sulaymaniyah in 1923 broke his control for more than a few weeks, and so whether he held a defined territory for about a year (I3), was not read: decided by the '
   'Stage 3 close (Eskander, Britain\'s Policy towards the Kurdish Question 1915–1923, LSE thesis; Edmonds, Kurds, Turks and Arabs)',
   '经检验（S184 C252；S212 D4 a）：谢赫马哈茂德·巴尔赞吉为英国任命为苏莱曼尼亚总督（1922年9月），自立为王（1922年11月），设内阁、军队与报刊，据苏莱曼尼亚至亚述征募兵取之（1924年7月）；英文维基所载年代不一'
   '（1921年9月—1925年7月；1922年9月—1924年7月）。1923年英国再占苏莱曼尼亚是否使其控制中断逾数周，从而其是否据有确定领土约一年（I3），未读到：于第三阶段收尾前定之'
   '（埃斯坎德尔《英国对库尔德问题之政策1915—1923》，伦敦政经学院论文；埃德蒙兹《库尔德人、土耳其人与阿拉伯人》）', src=W, sp='exact', ep='exact')
X_('Republic of Ararat', '亚拉拉特共和国', 1927, 1931, 'i3', TUR,
   'Tested (S184 C256): the Xoybûn committee proclaimed Kurdish independence during the Ararat rebellion (October 1927 or 1928) with Kurd Ava near Mount Ararat as provisional capital; '
   'Ihsan Nuri led the fighters and Ibrahim Heski a civil administration, and the districts joined in 1930 were held for weeks before the Turkish army crushed the revolt (September 1931). '
   'An insurgency in the mountain refuges, not a defined territory held by its government for about a year (I3)',
   '经检验（S184 C256）：霍伊本委员会于亚拉拉特起义期间宣布库尔德独立（1927或1928年10月），以亚拉拉特山附近之库尔德阿瓦为临时首都；伊赫桑·努里统兵，易卜拉欣·赫斯基主民政，1930年所并诸区仅据数周，'
   '土耳其军即平定起事（1931年9月）。为据山区之叛乱，非其政府据有确定领土约一年（I3）', src=W, sp='exact', ep='exact')

# ------------------------------------------------------------------ 8. administrations (W10)
ADM = [
    ('British protectorate of Nejd', '英国保护下之内志', 'protectorate', 1915, 1927, UK, SAU, 'SAU',
     'The dependency gap of P01050 (D1 a): the Treaty of Darin gave Britain the decision of Ibn Saud\'s foreign relations; he kept his government and conquered Ha\'il and the Hejaz, until the Treaty of Jeddah.',
     'P01050之依附中断（D1 a）：《达林条约》使其外交由英国决定；伊本·沙特保有其政府并取哈伊勒与汉志，至《吉达条约》止。'),
    ('British Mandate for Mesopotamia', '英国美索不达米亚委任统治地', 'mandate', 1920, 1932, UK, IRQ, 'IRQ',
     'The mandate (the San Remo award of 1920) with the Kingdom of Iraq under Faisal I from 1921, until independence (3 October 1932).', '委任统治（1920年圣雷莫会议所授），1921年起有费萨尔一世之伊拉克王国，至独立（1932年10月3日）止。'),
    ('Saudi protectorate of Asir', '沙特保护下之阿西尔', 'protectorate', 1926, 1930, SAU, IDR, 'SAU',
     'From the Treaty of Mecca (1926), with al-Hasan al-Idrisi keeping the internal administration, until he handed it to Ibn Saud (October 1930).', '自《麦加条约》（1926年）起，哈桑·伊德里西保留内政，至其交予伊本·沙特（1930年10月）止。')]
for en, zh, typ, s, e, adm, nat, cc, nen, nzh in ADM:
    d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=adm, source=W, start_precision='exact', end_precision='exact',
                         present_day_codes=cc, certainty='probable', note_en=nen, note_zh=nzh, native_polity_id=nat)

# ------------------------------------------------------------------ 9. relations
REL = [(IMA, OMN, 'split_from', 1913, '', 'The interior rose against the sultan under an elected imam.', '内陆于推举之伊玛目下起兵反苏丹。', 'probable'),
       (IMA, OMN, 'merged_into', 1955, '', 'Nizwa occupied by the sultan\'s forces.', '奈兹瓦为苏丹之军所占。', 'probable'),
       (UAS, ASR_AIDH, 'restoration_of', '', '', 'Hasan bin Ali al-Aidh restored his house\'s rule at Abha after 44 years (§3.3).', '哈桑·本·阿里·阿伊德相隔44年于艾卜哈复其家族之统治（§3.3）。', 'probable'),
       (UAS, IDR, 'vassal_of', 1919, 1919, 'The Idrisi obtained the adherence of Upper Asir (March–December 1919).', '伊德里斯得上阿西尔归附（1919年3—12月）。', 'probable'),
       (UAS, SAU, 'merged_into', '', '', 'Abha taken by the Saudis (1920, within the dependency gap of P01050: no year, V10); the highland tribes divided with the Idrisi.', '沙特取艾卜哈（1920年，在P01050依附中断内：不填年份，V10）；高原诸部与伊德里斯分之。', 'probable'),
       (UAS, OTT, 'split_from', 1916, '', 'The Ottoman governor of Abha made Upper Asir independent.', '奥斯曼之艾卜哈总督宣布上阿西尔独立。', 'probable'),
       (IDR, OTT, 'split_from', 1907, '', 'The Idrisi rising in the Sanjak of Asir.', '伊德里斯于阿西尔旗起事。', 'probable'),
       (IDR, SAU, 'merged_into', '', '', 'Saudi protectorate by the Treaty of Mecca (1926, within the dependency gap of P01050: no year, V10); annexed 1930–1934.', '依《麦加条约》（1926年，在P01050依附中断内：不填年份，V10）为沙特保护国；1930—1934年被兼并。', 'probable'),
       (YEM, OTT, 'split_from', 1918, '', 'Independence on the Ottoman withdrawal from the Yemen vilayet.', '奥斯曼撤出也门省时独立。', 'probable'),
       (YEM, YAR_, 'succeeded_by', 1970, '', 'The royalists accepted the settlement with the Yemen Arab Republic.', '保皇派接受与阿拉伯也门共和国之和解。', 'probable'),
       (ADR, RSFSR, 'merged_into', 1920, '', 'The Azerbaijan SSR proclaimed under the Red Army.', '红军下宣布成立阿塞拜疆苏维埃社会主义共和国。', 'probable'),
       (GEO, RSFSR, 'merged_into', 1921, '', 'The Georgian SSR proclaimed under the Red Army.', '红军下宣布成立格鲁吉亚苏维埃社会主义共和国。', 'probable'),
       (ARM, RSFSR, 'merged_into', 1920, '', 'Power handed to the Armenian Soviet regime under the Soviet ultimatum.', '苏俄最后通牒下权力移交亚美尼亚苏维埃政权。', 'probable'),
       (OMN, OMA_E, 'split_from', 1856, '', 'The partition of Said bin Sultan\'s realm.', '赛义德·本·苏丹领土之分治。', 'certain')]
for a, b, t, s, e, nen, nzh, cert in REL:
    d.add_relation(a, b, t, start=s, end=e, certainty=cert, source=W, note_en=nen, note_zh=nzh)


# --- relations and names that fall in the dependency gap of P01050 (V10: no year across a gap)
for r in d.t['relations']:
    if r['to_id'] == SAU and r['from_id'] in (SHM, HEJ) and r['type'] in ('merged_into', 'succeeded_by') and r['start'] in ('1921', '1925'):
        d._note('set_relation', f"{r['from_id']};{r['to_id']};{r['type']}", f"start {r['start']} -> ∅ (inside the dependency gap 1915–1927 of P01050, V10; D1 a)", W)
        r['start'] = ''; r['source'] = W
d._touch('relations')
NM = {('official', 'Emirate of Nejd and Hasa'): ('1913', '1915'), ('official', 'Kingdom of Hejaz and Nejd and its Dependencies'): ('1927', '1932'),
      ('historiographic', 'Third Saudi State'): ('', '')}
for r in list(d.t['polity_names']):
    if r['polity_id'] != SAU:
        continue
    k = (r['name_type'], r['name_en'])
    if k == ('official', 'Sultanate of Nejd and its Dependencies'):
        d._note('delete_row', SAU, 'polity_names: Sultanate of Nejd and its Dependencies 1921–1926 (inside the dependency gap, D1 a; the title is in the note of R019740)', W)
        d.t['polity_names'].remove(r)
    elif k in NM and (r['start'], r['end']) != NM[k]:
        d._note('set_name', SAU, f"{r['name_en']}: {r['start']}–{r['end']} -> {NM[k][0]}–{NM[k][1]} (D1 a: the dependency gap)", W)
        r['start'], r['end'] = NM[k]; r['source'] = W
d._touch('polity_names')

# ------------------------------------------------------------------ 10. flags (§7c strict)
FLG = [(GNA, 1920, 1923, 'Flag of the Ottoman Empire (1844–1922).svg', 'attested', 'Red flag with the crescent and star', '红底星月旗',
        'The national movement kept the red flag with a white crescent and star of 1844 (enwiki "Flag of Turkey": the Ottoman flag, standardised in 1936).', '民族运动沿用1844年之白色星月红旗（英文维基“土耳其国旗”：奥斯曼旗，1936年规范）。'),
       (TUR, 1923, 1936, 'Flag of the Ottoman Empire (1844–1922).svg', 'attested', 'Red flag with the crescent and star', '红底星月旗',
        'The republic used the flag of 1844 until the Turkish Flag Law fixed its proportions and colour (enwiki "Flag of Turkey").', '共和国沿用1844年之旗，至《土耳其国旗法》规定其比例与颜色（英文维基“土耳其国旗”）。'),
       (TUR, 1936, '', 'Flag of Turkey.svg', 'official', 'Flag of Türkiye', '土耳其国旗',
        'Red with a white crescent and star, standardised by the Turkish Flag Law of 29 May 1936 (enwiki "Flag of Turkey").', '红底白色星月，1936年5月29日《土耳其国旗法》规范（英文维基“土耳其国旗”）。'),
       (ADR, 1918, 1920, 'Flag of Azerbaijan.svg', 'official', 'Flag of the Azerbaijan Democratic Republic', '阿塞拜疆民主共和国国旗',
        'Blue, red and green with a white crescent and eight-pointed star, adopted on 9 November 1918 (enwiki "Flag of Azerbaijan").', '蓝红绿三色，饰白色新月与八角星，1918年11月9日启用（英文维基“阿塞拜疆国旗”）。'),
       (ARM, 1918, 1920, 'Flag of Armenia (1918–1922).svg', 'official', 'Flag of the Republic of Armenia (1918)', '亚美尼亚共和国国旗（1918年）',
        'Red, blue and orange in the ratio 2:3, voted on 1 August 1918 (enwiki "Flag of Armenia").', '红蓝橙三色，比例2:3，1918年8月1日表决通过（英文维基“亚美尼亚国旗”）。'),
       (GEO, 1918, 1921, 'Flag of Georgia (1918–1921).svg', 'official', 'Flag of the Democratic Republic of Georgia', '格鲁吉亚民主共和国国旗',
        'Dark red with black and white bands in the canton, Iakob Nikoladze\'s design chosen in a contest (enwiki "Flag of Georgia").', '暗红底，左上角黑白条纹，为雅各布·尼科拉泽于征稿中获选之设计（英文维基“格鲁吉亚国旗”）。'),
       (YEM, 1927, 1970, 'Flag of the Mutawakkilite Kingdom of Yemen.svg', 'official', 'Flag of the Kingdom of Yemen', '也门王国国旗',
        'Red with a white sabre and five stars, replacing the shahada flag in 1927 and kept by the royalists to 1970 (enwiki "Flag of the Kingdom of Yemen").', '红底白色弯刀与五星，1927年取代清真言旗，保皇派沿用至1970年（英文维基“也门王国国旗”）。'),
       (IRQ, 1932, 1958, 'Flag of Iraq (1924–1959).svg', 'official', 'Flag of the Kingdom of Iraq', '伊拉克王国国旗',
        'Black, white and green with a red trapezoid bearing two white seven-pointed stars, the kingdom\'s flag (enwiki "Flag of Iraq").', '黑白绿三色，旗杆侧红色梯形饰二白色七角星，王国国旗（英文维基“伊拉克国旗”）。'),
       (IRN, 1933, 1964, 'State flag of Iran (1933–1964).svg', 'official', 'State flag of Iran (1933)', '伊朗国旗（1933年）',
        'Green, white and red with the lion and sun, the colours darkened and the emblem redrawn in 1933 (enwiki "Flag of Iran").', '绿白红三色饰狮子与太阳，1933年加深颜色并重绘徽章（英文维基“伊朗国旗”）。'),
       (IRN, 1964, 1979, 'State flag of Iran (1964–1980).svg', 'official', 'State flag of Iran (1964)', '伊朗国旗（1964年）',
        'The same design in the ratio 4:7 from 1964 (enwiki "Flag of Iran").', '1964年起比例改为4:7之同一设计（英文维基“伊朗国旗”）。'),
       (SAU, 1973, '', 'Flag of Saudi Arabia.svg', 'official', 'Flag of Saudi Arabia', '沙特阿拉伯国旗',
        'Green with the shahada and a sword, standardised on 15 March 1973 (enwiki "Flag of Saudi Arabia").', '绿底饰清真言与宝剑，1973年3月15日规范（英文维基“沙特阿拉伯国旗”）。'),
       (OMN, 1970, 1995, 'Flag of Oman (1970–1995).svg', 'official', 'Flag of Oman (1970)', '阿曼国旗（1970年）',
        'Red with white and green bands and the national emblem, adopted by royal decree on 17 December 1970 (enwiki "Flag of Oman").', '红底加白绿条纹并饰国徽，1970年12月17日以王室法令启用（英文维基“阿曼国旗”）。'),
       (OMN, 2004, '', 'Flag of Oman.svg', 'official', 'Flag of Oman (2004)', '阿曼国旗（2004年）',
        'The proportions changed to 4:7 by royal decree of 22 May 2004 (enwiki "Flag of Oman"; the 1:2 version of 1995–2004 has no Commons file checked).', '2004年5月22日王室法令改比例为4:7（英文维基“阿曼国旗”；1995—2004年1:2版本未核Commons文件）。')]
for pid, s, e, f, evd, en, zh, nen, nzh in FLG:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', start_precision='exact', end_precision=('exact' if e != '' else ''),
               note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, checked 2026-11-18)
CW = [(OMN, 'Sultanate of Oman', 'part', 'Q842', 'Snapshots 1856–1899 and 1973–2024 of a layer that starts in 1744 (P00882)', '自1744年起之图层中1856—1899年与1973—2024年之快照（P00882）'),
      (OMN, 'Sultanate of Muscat and Oman', 'same', 'Q157734', 'Snapshots 1900–1946', '快照1900—1946年'),
      (IMA, 'Imamate of Oman', 'same', 'Q2342282', 'Snapshots 1913–1919 (date_check: the data runs to 1955)', '快照1913—1919年（date_check：本数据至1955年）'),
      (SAU, 'Emirate of Nejd', 'part', 'Q146862', 'Snapshots 1905–1915 (the rest of the layer is P00967 and the dependency gap)', '快照1905—1915年（图层其余为P00967与依附中断）'),
      (SAU, 'Kingdom of Hejaz and Nejd', 'part', 'Q1756546', 'Snapshots 1926–1935', '快照1926—1935年'),
      (SAU, 'Kingdom of Saudi Arabia', 'part', 'Q851', 'Snapshots 1936–2024', '快照1936—2024年'),
      (IDR, 'Asir', 'same', 'Q15728206', 'Snapshots 1917–1923 (date_check: the data has 1907–1926)', '快照1917—1923年（date_check：本数据为1907—1926年）'),
      (ADR, 'Azerbaijan Democratic Republic', 'same', 'Q227', 'Snapshots 1918–1919 (wikidata of the modern state)', '快照1918—1919年（维基数据为现代国家）'),
      (ARM, 'Armenia', 'same', 'Q399', 'Snapshots 1918–1919 (wikidata of the modern state)', '快照1918—1919年（维基数据为现代国家）'),
      (GEO, 'Georgia', 'part', 'Q4962', 'Snapshots 1918–1921 of a layer that also carries the modern state', '亦含现代国家之图层中1918—1921年之快照'),
      (YEM, 'North Yemen', 'part', 'Q1998401', 'Snapshots 1919–1970 of a layer that runs to 1989 (the Yemen Arab Republic)', '至1989年图层中1919—1970年之快照（阿拉伯也门共和国）'),
      (TUR, 'Republic of Turkey', 'same', 'Q43', 'Snapshots 1924–2024', '快照1924—2024年'),
      (IRN, 'Pahlavi Dynasty', 'same', 'Q207991', 'Snapshots 1924–1978 (1942–1945 smaller: the occupied north excluded)', '快照1924—1978年（1942—1945年较小：不含被占之北部）'),
      (IRQ, 'Kingdom of Iraq', 'same', 'Q149805', 'Snapshots 1932–1957', '快照1932—1957年')]
for pid, nm, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid, nm, relation=rel, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #11 Ottoman Empire 1451–1683, #24 USSR 1946–1964,
#     #26 Republic of Ghana 1993– (typical current state), #6 Western Qin (typical small state); for the region the Qajars (S209), the Ottoman phases of 1839–1922 (S210) and Kuwait (S211).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
CU = g('C', 'Ordinary output: mosques, schools and chronicles.', '一般成就：清真寺、学校与编年史。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
KGV = g('C', 'Hereditary ruler with his tribal chiefs and kin.', '世袭统治者与诸部落首领及族人共治。')
WEAK = g('D', 'Civil war, murders and short reigns.', '内战、仇杀与短暂在位。')
OIL = g('B', 'Oil revenues fund a high income per head.', '石油收入支撑高人均收入。')
RT = {}
RT[OMN] = [CC(g('C', 'Muscat\'s trade shrank after the loss of Zanzibar.', '失桑给巴尔后马斯喀特贸易萎缩。'), g('D', 'Lost Muscat to the interior tribes (1868).', '马斯喀特失于内陆诸部（1868年）。'), CU, TC, WEAK, SC),
           CC(g('C', 'Dates, fish and the Gulf trade; the Zanzibar subsidy.', '椰枣、渔业与海湾贸易；桑给巴尔津贴。'), g('D', 'Relied on British ships against the interior (1895).', '赖英舰抵御内陆（1895年）。'), CU, TC, KGV, SC),
           CC(g('D', 'Debts and British loans; trade cut off from the interior.', '负债与英国贷款；与内陆贸易断绝。'), g('D', 'Indian Army troops defended Muscat.', '印度军守卫马斯喀特。'), CU, TC,
              g('D', 'The interior lost to the imamate.', '内陆失于伊玛目国。'), SC),
           CC(g('C', 'Debts paid off; oil exports from 1967.', '清偿债务；1967年起出口石油。'), g('C', 'Retook the interior with British help.', '在英国协助下收复内陆。'), CU,
              g('D', 'Isolation: few roads, schools or hospitals.', '闭关：道路、学校与医院甚少。'), g('C', 'Personal rule of the sultan from Salalah.', '苏丹驻萨拉拉之个人统治。'),
              g('D', 'Three schools in the country in 1970.', '1970年全国仅三所学校。')),
           CC(OIL, g('C', 'Won the Dhofar war with foreign help.', '在外援下赢得佐法尔战争。'), CU, TC, g('B', 'Ministries and the Basic Statute (1996) under the sultan.', '苏丹之下设部会与《国家基本法》（1996年）。'),
              g('B', 'Schools and clinics built nationwide; high HDI.', '全国兴建学校与诊所；人类发展指数高。')),
           CC(OIL, g('C', 'A small professional army.', '小型职业军队。'), CU, TC, g('B', 'Ministries under the sultan; a designated heir (2021).', '苏丹之下设部会；设王储（2021年）。'), g('B', 'High HDI; free schooling and health care.', '人类发展指数高；免费教育与医疗。'))]
RT[SAU] = [CC(g('C', 'Oasis farming and caravan trade.', '绿洲农业与商队贸易。'), g('B', 'Defeated the Rashidis and won al-Qasim.', '败拉希德家，取卡西姆。'), CU, TC, KGV, SC),
           CC(g('C', 'Oasis farming and the al-Hasa ports.', '绿洲农业与哈萨港口。'), g('B', 'Took al-Hasa from the Ottomans.', '自奥斯曼取哈萨。'), CU, TC, KGV, SC),
           CC(g('C', 'Pilgrimage dues, then oil royalties from 1938.', '朝觐收入，1938年起有石油租金。'), g('B', 'Crushed the Ikhwan; defeated Yemen (1934).', '平定伊赫万；败也门（1934年）。'),
              g('B', 'Custodian of Mecca and Medina; Wahhabi scholarship.', '麦加与麦地那之护持者；瓦哈比学术。'), TC, g('C', 'The king\'s personal rule through his sons and viceroys.', '国王经诸子与副王之个人统治。'), SC),
           CC(OIL, g('C', 'A small army; the National Guard.', '小型军队；国民卫队。'), g('B', 'Custodian of the holy cities; the Muslim World League (1962).', '圣城之护持者；伊斯兰世界联盟（1962年）。'), TC,
              g('C', 'Ministries under a contested king and his brother.', '受争议之国王与其弟之下之部会。'), SC),
           CC(g('B', 'Oil wealth; the embargo of 1973 set world prices.', '石油财富；1973年禁运左右世界油价。'), g('C', 'A small army with Western arms.', '装备西方武器之小型军队。'),
              g('B', 'The holy cities and the Islamic conference (1969).', '圣城与伊斯兰会议（1969年）。'), TC, g('B', 'Development plans and a growing bureaucracy.', '发展计划与日增之官僚。'), g('C', 'Schools for girls from 1960; oil-funded services.', '1960年起设女校；石油资助之公共服务。')),
           CC(OIL, g('C', 'Relied on US forces in 1990–1991.', '1990—1991年赖美军。'), g('B', 'Funds mosques and schools across the Muslim world.', '资助穆斯林世界之清真寺与学校。'), TC,
              g('B', 'Bureaucratic monarchy under the Basic Law (1992).', '《基本法》（1992年）下之官僚君主制。'), g('B', 'Free health care and education for citizens.', '公民享免费医疗与教育。')),
           CC(OIL, g('C', 'A large arsenal but limited combat record.', '军备庞大而实战有限。'), g('B', 'The holy cities and religious institutions.', '圣城与宗教机构。'), TC,
              g('B', 'The Allegiance Council regulates the succession.', '效忠委员会规范继承。'), g('B', 'High HDI for citizens.', '公民人类发展指数高。')),
           CC(g('B', 'Oil wealth and Vision 2030 diversification.', '石油财富与“2030愿景”多元化。'), g('C', 'War in Yemen without a decisive result.', '也门战争无决定性结果。'),
              g('B', 'The holy cities; new cultural and sports industries.', '圣城；新兴文化与体育产业。'), TC, g('B', 'Centralised bureaucracy under the crown prince.', '王储之下之集权官僚。'), g('B', 'High HDI for citizens.', '公民人类发展指数高。'))]
RT[IDR] = [CC(g('C', 'Tihama farming and the Red Sea ports.', '帖哈麦农业与红海港口。'), g('C', 'Fought the Ottomans and Yemen; lost Hodeidah.', '与奥斯曼及也门交战；失荷台达。'),
              g('C', 'The Idrisiyya order\'s teaching.', '伊德里西教团之教义。'), TC, KGV, SC)]
RT[UAS] = [CC(g('C', 'Terraced farming of the highlands.', '高原梯田农业。'), g('D', 'Overrun by the Saudis and the Idrisi.', '为沙特与伊德里斯所灭。'), CU, TC, KGV, SC)]
RT[ADR] = [CC(g('B', 'Baku\'s oil industry, the largest of the region.', '巴库石油工业，地区之最。'), g('D', 'Depended on Ottoman and British troops; overrun in 1920.', '赖奥斯曼与英国军队；1920年被攻陷。'),
              g('B', 'Baku State University (1919) and the press.', '巴库国立大学（1919年）与报刊。'), TC, g('C', 'Short-lived coalition cabinets.', '短命之联合内阁。'), g('C', 'Women\'s suffrage (1918) amid war.', '战乱中之妇女选举权（1918年）。'))]
RT[ARM] = [CC(g('D', 'Famine, refugees and blockade.', '饥荒、难民与封锁。'), g('C', 'Held at Sardarabad; lost the war of 1920.', '守住萨尔达拉巴德；1920年战败。'), CU, TC,
              g('C', 'A Dashnak government with weak administration.', '行政薄弱之达什纳克党政府。'), g('D', 'Famine and epidemics killed a large share of the people.', '饥荒与瘟疫致大量人口死亡。'))]
RT[GEO] = [CC(g('C', 'Farming and the Batumi transit trade.', '农业与巴统转口贸易。'), g('C', 'Held its borders until the Red Army invasion.', '守住边界至红军入侵。'),
              g('B', 'Tbilisi State University (1918).', '第比利斯国立大学（1918年）。'), TC, g('B', 'Elected assembly, constitution and land reform.', '民选议会、宪法与土地改革。'), SC)]
RT[YEM] = [CC(g('C', 'Highland farming and coffee.', '高原农业与咖啡。'), g('C', 'Took Tihama; lost to Saudi Arabia (1934).', '取帖哈麦；败于沙特（1934年）。'), CU,
              g('D', 'Deliberate isolation; almost no modern technology.', '刻意闭关；几无现代技术。'), g('C', 'The imam\'s personal rule with his sons as governors.', '伊玛目之个人统治，诸子为总督。'), SC),
           CC(g('C', 'Farming; first foreign aid and roads.', '农业；首批外援与道路。'), g('C', 'Held the highlands against rebels.', '于高原压制叛乱。'), CU, g('D', 'Little modern technology.', '现代技术甚少。'),
              g('C', 'Personal rule; coups of 1948 and 1955.', '个人统治；1948与1955年政变。'), SC),
           CC(g('D', 'War economy of the highlands.', '高原之战时经济。'), g('C', 'Royalist tribes held out against the Egyptian army.', '保皇诸部抵挡埃及军。'), CU, g('D', 'Little modern technology.', '现代技术甚少。'),
              g('D', 'A government of tribal alliances in the mountains.', '山中部落联盟之政府。'), g('D', 'War and bombing in the highlands.', '高原之战争与轰炸。'))]
RT[GNA] = [CC(g('D', 'War economy in a ruined Anatolia.', '残破安纳托利亚之战时经济。'), g('B', 'Defeated Greece, Armenia and France.', '败希腊、亚美尼亚与法国。'), CU, TC,
              g('B', 'Assembly government with a regular army and taxes.', '设常备军与税收之议会政府。'), g('D', 'War, deportations and refugees.', '战争、驱逐与难民。'))]
RT[TUR] = [CC(g('C', 'Recovery under statism; little industry.', '国家主义下之恢复；工业甚少。'), g('C', 'Put down the Kurdish revolts.', '平定库尔德叛乱。'),
              g('B', 'Alphabet, law and secular reforms copied in Iran and Afghanistan.', '文字、法律与世俗改革为伊朗与阿富汗效仿。'), TC, g('B', 'Single-party state under a strongman.', '强人之下之一党国家。'), SC),
           CC(g('C', 'Wartime controls and shortages.', '战时管制与短缺。'), g('C', 'Neutral in the Second World War.', '二战中立。'), g('B', 'Village Institutes and the arts.', '乡村学院与艺术。'), TC,
              g('B', 'Bureaucratic state; peaceful transfer of power (1950).', '官僚国家；和平移交政权（1950年）。'), SC),
           CC(g('B', 'Marshall aid, roads and farm growth.', '马歇尔援助、道路与农业增长。'), g('B', 'NATO\'s second-largest army; fought in Korea.', '北约第二大军队；参战朝鲜。'), g('B', 'Modern Turkish literature and press.', '现代土耳其文学与报刊。'), TC,
              g('B', 'Elected governments; growing pressure on the opposition.', '民选政府；对反对派压力日增。'), SC),
           CC(g('C', 'Austerity after the 1958 crisis.', '1958年危机后之紧缩。'), g('B', 'A large NATO army.', '北约大军。'), g('B', 'Modern Turkish literature and press.', '现代土耳其文学与报刊。'), TC,
              g('C', 'Military junta.', '军政府。'), SC),
           CC(g('B', 'Planned industrialisation and migrant remittances.', '计划工业化与侨汇。'), g('B', 'Took northern Cyprus (1974).', '取北塞浦路斯（1974年）。'), g('B', 'Literature and cinema.', '文学与电影。'), TC,
              g('C', 'Unstable coalitions and political violence.', '联合政府不稳与政治暴力。'), SC),
           CC(g('C', 'Stabilisation after the crisis of 1979.', '1979年危机后之稳定。'), g('B', 'A large NATO army.', '北约大军。'), g('B', 'Literature and cinema.', '文学与电影。'), TC, g('C', 'Military junta.', '军政府。'), SC),
           CC(g('B', 'Export-led growth and the EU customs union.', '出口导向增长与欧盟关税同盟。'), g('B', 'A large army; the PKK insurgency.', '大军；库尔德工人党叛乱。'), g('B', 'Literature, music and television.', '文学、音乐与电视。'), TC,
              g('B', 'Elected governments under military tutelage.', '军方监护下之民选政府。'), g('B', 'Rising literacy and life expectancy.', '识字率与预期寿命上升。')),
           CC(g('B', 'Upper-middle income; manufacturing and construction.', '中高收入；制造业与建筑业。'), g('B', 'A large army and a growing defence industry.', '大军与日增之国防工业。'), g('B', 'Television series exported across the region.', '电视剧出口全地区。'),
              g('B', 'Drones and a defence industry of regional importance.', '无人机与具地区意义之国防工业。'), g('B', 'Elected governments; the coup attempt of 2016.', '民选政府；2016年未遂政变。'), g('B', 'Universal health insurance; high HDI.', '全民医保；人类发展指数高。')),
           CC(g('B', 'Upper-middle income with high inflation.', '中高收入，通胀高。'), g('B', 'Operations in Syria, Iraq and Libya; drone exports.', '于叙利亚、伊拉克与利比亚之行动；无人机出口。'), g('B', 'Television series exported across the region.', '电视剧出口全地区。'),
              g('B', 'Drones and a defence industry of regional importance.', '无人机与具地区意义之国防工业。'), g('B', 'Executive presidency over a large bureaucracy.', '统辖庞大官僚之行政总统制。'), g('B', 'Universal health insurance; high HDI.', '全民医保；人类发展指数高。'))]
RT[IRN] = [CC(g('B', 'The Trans-Iranian Railway and state factories.', '跨伊朗铁路与国营工厂。'), g('B', 'A national army that subdued the tribes.', '平定诸部之国家军队。'), g('B', 'Persian revival: Ferdowsi millennium, academies.', '波斯复兴：菲尔多西千年纪念，学院。'), TC,
              g('B', 'Centralised bureaucracy under a strongman.', '强人之下之集权官僚。'), SC),
           CC(g('C', 'Occupation, inflation and the oil dispute.', '占领、通胀与石油纠纷。'), g('D', 'Overrun in 1941; occupied to 1946.', '1941年被攻陷；被占至1946年。'), g('B', 'Persian literature and the press.', '波斯文学与报刊。'), TC,
              g('C', 'Short-lived cabinets and a weak shah.', '短命内阁与弱势沙阿。'), SC),
           CC(g('B', 'Oil revenues from the consortium.', '石油财团之收入。'), g('C', 'Rebuilt army with US aid.', '借美援重建军队。'), g('B', 'Persian literature and arts.', '波斯文学与艺术。'), TC,
              g('B', 'The shah\'s bureaucracy and SAVAK.', '沙阿之官僚与萨瓦克。'), SC),
           CC(g('B', 'Rapid growth and the oil boom.', '高速增长与石油繁荣。'), g('B', 'The strongest military in the Gulf.', '海湾最强之军队。'), g('B', 'Cinema, literature and the Shiraz festival.', '电影、文学与设拉子艺术节。'), TC,
              g('B', 'Large bureaucracy under the shah\'s personal rule.', '沙阿个人统治下之庞大官僚。'), g('B', 'Literacy corps and land reform.', '扫盲队与土地改革。'))]
RT[IRQ] = [CC(g('C', 'Farming and early oil revenues.', '农业与早期石油收入。'), g('C', 'An army that made coups.', '屡行政变之军队。'), g('C', 'Baghdad press and schools.', '巴格达报刊与学校。'), TC,
              g('C', 'Coups of 1936 and 1941; tribal unrest.', '1936与1941年政变；部落动荡。'), SC),
           CC(g('B', 'Oil revenues and the Development Board.', '石油收入与发展委员会。'), g('C', 'Lost the war of 1948 with Israel.', '1948年对以色列战争失利。'), g('B', 'Free-verse poetry and the Baghdad art groups.', '自由体诗与巴格达艺术团体。'), TC,
              g('C', 'Narrow parliamentary oligarchy round the palace.', '以王室为中心之狭隘议会寡头。'), SC)]
RT[IMA] = [CC(g('C', 'Falaj farming of the interior oases.', '内陆绿洲之法拉吉灌溉农业。'), g('C', 'Held the interior against the sultan.', '于内陆与苏丹相持。'), g('C', 'Ibadi scholarship of al-Salimi.', '萨利米之伊巴德派学术。'), TC,
              g('C', 'Elected imams with walis and tribal chiefs.', '推举之伊玛目与瓦利及部落首领共治。'), SC)]
RSRC = {OMN: OSRC, SAU: SSRC, IDR: ISRC, UAS: UASRC, ADR: CSRC, ARM: CSRC, GEO: CSRC, YEM: YSRC, GNA: GSRC, TUR: TSRC, IRN: RSRC, IRQ: QSRC, IMA: IMSRC}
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
