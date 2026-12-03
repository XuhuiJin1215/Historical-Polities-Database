"""S182 — S3-G05-B6: Afghanistan and the northern khanates, 1709–1973. PROPOSED 2026-11-16 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-16-S182-G05-B6.md. Template: changes/S181_G05_B5.py. Central and North Asia Rules R1–R7 a (standards v1.50).

Batch (S176 plan): Hotak dynasty (P00862), Durrani Empire (P00883), Maimana Khanate (P00884), Afghanistan under the Barakzai
(P00965; the Saqqawist months of 1929 as a phase, C081). Adds (S176 C059–C064, C075; R3 a): Sadozai Sultanate of Herat,
Principality of Kandahar, Kunduz Khanate, Emirate of Badakhshan, Darvaz, and under the defaults Herat State (D1) and the
Shahrisabz beylik (D5). Tested and recorded: Khulm, Balkh and Akhcha, Andkhoy–Shibirghan–Sar-e Pol, the Pamir mirdoms
(Shughnan, Roshan, Wakhan), Karategin, the Hisar, Kulob and Ura-Tyube beyliks. Herat after the Sadozai (C076) is a phase of
Herat (an internal takeover by the vizier, v1.11). Administrations (W10): the British occupation of 1839–1842 (Kabul and
Kandahar), the British protectorate of Afghanistan 1879–1919, and under D2 a Persian Herat 1856–1863.

Switches (recommendation first; see the report):
  D1 Durrani end and Herat: 'a' the Durrani Empire ends 1818 (R3: Mahmud Shah lost Kabul and Kandahar and fled to Herat,
     and historiography treats Herat as a state of its own, enwiki "Herat State", Iranica "Afghanistan x": the Sadozay
     period 1747–1818); nominal end 1842; Herat State a new polity from 1818 | 'b' the Durrani Empire continues at Herat
     (the reigning shah lost his capital but kept territory, §3.3a), Herat's later years as its phases.
  D2 Herat's end: 'a' 1856, the Persian capture of Herat (25 October 1856); Sultan Ahmad Khan, a Barakzai outsider placed by
     Persia (1857), fails V1; nominal end 1863 | 'b' 1863: Sultan Ahmad Khan's rule as Herat's own until Dost Mohammad took
     the city (27 May 1863).
  D3 Maimana end: 'a' 1876, the Afghan annexation (March 1876); the khans restored in 1880–1888 ruled under Kabul without
     external action (V3); nominal end 1892 | 'b' 1892 (the legacy end), with a gap 1876–1880.
  D4 Badakhshan 1829–1836: 'a' a gap: Murad Beg of Kunduz conquered Badakhshan (1829); the Yarid mirs returned when his
     power broke (1836) | 'b' no gap: a dependency of Kunduz kept inside the span.
  D5 Shahrisabz: 'a' a polity 1747–1870 (the Keneges begs of Shahrisabz and Kitab), with gaps 1751–1753 and 1858–1860 under
     Bukharan conquest | 'b' recorded `defer` (only four begs can be named from readable sources).

Run from the repo root:  python changes/S182_G05_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S182_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S182')
DATE = '2026-11-16'
W = 'enwiki'
CA = 'reg.central_asia'
HOT, DUR, MAI, AFG = 'P00862', 'P00883', 'P00884', 'P00965'
SAF, AFS, QAJ, UK, SIKH, MUG, BKH, EMB, KOK, RUS = ('P00761', 'P00879', 'P00903', 'P00859', 'P00911', 'P00782', 'P00762',
                                                    'P00901', 'P00863', 'P00600')
TAG = ('S3-G05-B6 (S182): ', 'S3-G05-B6（S182）：')
CLIO = 'cliopatria'
RU, ZH = 'ruwiki', 'zhwiki'
IR_AF, IR_KAM, IR_HER, IR_DOST, IR_DAR, IR_FLAG, FOTW_AF, ARCH, BRIT_FL = (
    'iranica_afghanistan_x', 'iranica_kamran', 'iranica_herat_iv', 'iranica_dost_mohammad', 'iranica_darvaz',
    'iranica_flags_ii', 'fotw_afghanistan', 'archontology_afghanistan', 'britannica_flag_afghanistan')
HER_END = 1856 if A2 else 1863
MAI_END = 1876 if A3 else 1892

# ------------------------------------------------------------------ sources
for args in [
        (IR_AF, 'Encyclopaedia Iranica, "Afghanistan x. Political History" (read through search extracts)', 'https://www.iranicaonline.org/articles/afghanistan-x-political-history', DATE,
         'Read: the year 1160/1747 marks the definitive appearance of an Afghan political entity independent of the Safavid and Mughal empires; Timur Shah died 7 Shawwal 1207/18 May 1793, after which anarchy and palace revolutions lasted nearly half a century; Mahmud regained Kabul at Nimla (1224/1809); after Fath Khan\'s assassination (1233/1818) the shah retreated to Herat (1235/1819), and Kamran governed western Afghanistan from Mahmud\'s death (1245/1829) until his assassination (1258/1842); the related entry divides the period into the Sadozay period 1747–1818 and the Mohammadzay rulers 1826–1929.'),
        (IR_KAM, 'C. Noelle-Karimi, "Kāmrān b. Shah Maḥmud", Encyclopaedia Iranica (2010; read through search extracts)', 'https://www.iranicaonline.org/articles/kamran-b-shah-mahmud', DATE,
         'Read: Kamran, Sadozay ruler of Herat (r. 1826–42); in 1818 Shah Mahmud fled to Herat, which became the last Sadozay enclave until Kamran\'s death in 1842; with Dost Mohammad\'s seizure of Kabul in 1826 the former Sadozay empire broke up into a number of principalities; Kamran became undisputed ruler of Herat in 1826; Mohammad Shah Qajar besieged Herat from 21 November 1837 to 9 September 1838.'),
        (IR_HER, 'Encyclopaedia Iranica, "Herat iv. Islamic period" (read through search extracts)', 'https://www.iranicaonline.org/?p=3422', DATE,
         'Read: Tahmasp-qoli Khan (Nadir) recaptured Herat in 1728 and reinstated the Abdali chief Allah-Yar Khan as governor; after 1818 the Sadozai princes Mahmud and Kamran took refuge in Herat and sought autonomy between Kabul and Tehran.'),
        (IR_DOST, 'Encyclopaedia Iranica, "Dōst Moḥammad Khan" (read through search extracts)', 'https://iranicaonline.org/articles/dost-mohammad-khan', DATE,
         'Read: Dost Mohammad took effective control of Kabul in 1242/1826; three of his sons ruled as amirs: Sher Ali (1863–65, 1868–79), Mohammad Afzal (1866–67), Mohammad Azam (1867–68).'),
        (IR_DAR, 'J.-H. Grevemeyer, "Darvāz", Encyclopaedia Iranica (read through the web-fetch tool)', 'https://iranicaonline.org/articles/darvaz', DATE,
         'Read: around the middle of the 17th century the Uzbeks were driven out and an independent dynasty with the title shah-e Darvaz was established, at the same time as the Yarids took Badakhshan (1067/1657); Badakhshan was its main rival (the wars over Rag); Shughnan and Roshan were generally subject to Badakhshan; Darvaz was annexed to the Russian vassal state of Bukhara at the time of the Russian conquest (given as 1290/1873); partition 1310/1893 and 1313/1895.'),
        (IR_FLAG, 'Encyclopaedia Iranica, "Flags ii. Of Afghanistan" (read through a search extract)', 'https://www.iranicaonline.org/articles/flags-ii', DATE,
         'Read: on 2 September 1928 the loya jerga approved a new national flag of three vertical stripes of black, red and green with a new coat of arms; the black recalled the national flag used in the Third Anglo-Afghan War (1919).'),
        (FOTW_AF, 'Flags of the World, "Historical Flags (Afghanistan)" (read through a search extract)', 'https://crwflags.com/fotw/flags/af_his.html', DATE,
         'Read: 1901–1919 black field with a central white emblem of mosque, flags and wreath; 1919–1928 the same with an eight-pointed sunburst; September 1928 – January 1929 vertical black, red, green; January–October 1929 similar to 1919–1928.'),
        (ARCH, 'archontology.org, "Afghanistan: Rulers 1747–1843" and "Regional Rulers (Herat) 1842–1863" (read through search extracts)', 'https://archontology.org/nations/afghanistan/00_1747_1843_s.php', DATE,
         'Read: Mahmud Shah 1809–1828/29 (from 1818 mostly reduced to Herat), Ali Shah 1818, Ayyub Shah 1818–1822/23, Kamran Shah 1828/29–1842, Shuja al-Mulk 8 May 1839 – 6 April 1842, Fath Jang April–October 1842, Shahpur October 1842 – April 1843; Herat: wazir Yar Muhammad Khan to June 1851, Said Muhammad Khan June 1851 – September 1855, shahzada Muhammad Yusuf September 1855 – 28 April 1856, Isa Khan 28 April – 25 October 1856.'),
        (BRIT_FL, 'W. Smith, "Flag of Afghanistan", Encyclopaedia Britannica (read through a search extract)', 'https://www.britannica.com/topic/flag-of-Afghanistan', DATE,
         'Read: Amanullah chose a tricolour of black, red and green; when Mohammad Nader Shah came to the throne the tricolour was resurrected and continued in use from 1929 to 1973.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('titles', id='title.mir_pamir', en='Mir', zh='米尔', gender='m', source=W,
           note_en='Ruler of Badakhshan, Darvaz or a Pamir principality (Persian mīr, "prince")', note_zh='巴达赫尚、达尔瓦兹或帕米尔诸公国之统治者（波斯语mīr，“君长”）')
d.add_term('titles', id='title.wazir', en='Vizier', zh='维齐尔', gender='n', source=W,
           note_en='Chief minister (Persian wazīr); at Herat 1829–1856 the vizier held the state', note_zh='首席大臣（波斯语wazīr）；1829—1856年赫拉特之维齐尔执掌国政')
d.add_term('titles', id='title.sardar', en='Sardar', zh='萨达尔', gender='m', source=W,
           note_en='Afghan prince or chief (Persian sardār), the title of the Barakzai brothers', note_zh='阿富汗王公或首领（波斯语sardār），巴拉克扎伊诸兄弟之称号')
d.add_term('titles', id='title.shahzada', en='Shahzada', zh='沙赫札达', gender='m', source=W,
           note_en='Prince of the royal house (Persian shāhzāda)', note_zh='王室亲王（波斯语shāhzāda）')
d.add_term('places', id='place.fayzabad_badakhshan', en='Fayzabad', zh='费扎巴德（巴达赫尚）', source=W, lat='37.1175', lon='70.57972',
           note_en='Seat of the Yarid mirs of Badakhshan, named after the shrine of the Prophet\'s cloak (coordinates from enwiki)', note_zh='巴达赫尚亚里德诸米尔之驻地，因先知斗篷圣祠得名（坐标取自英文维基）',
           modern_en='Fayzabad, Badakhshan', modern_zh='费扎巴德', country='AFG', wikidata='Q156558')
d.add_term('places', id='place.qalai_khumb', en='Qal\'ai Khumb', zh='卡莱洪布', source=W, lat='38.46639', lon='70.79667',
           note_en='Capital of the shahs of Darvaz on the Panj (coordinates from enwiki)', note_zh='喷赤河畔达尔瓦兹诸沙之都（坐标取自英文维基）',
           modern_en='Kalaikhum', modern_zh='卡莱洪布', country='TJK', wikidata='Q2995628')

# ------------------------------------------------------------------ 1. fields and names (existing polities)
d.set_polity(HOT, enwiki='Hotak dynasty', wikidata='Q627449', present_day_codes='AFG;IRN;PAK', source=W)
d.set_polity(DUR, enwiki='Durrani Empire', wikidata='Q467627', present_day_codes='AFG;PAK;IRN;IND;TKM', source=W)
d.set_polity(MAI, enwiki='Maimana Khanate', wikidata='Q21660310', present_day_codes='AFG', founder_en='Hajji Bi Ming', founder_zh='哈吉·比·明', source=W)
d.set_polity(AFG, enwiki='Emirate of Afghanistan', wikidata='Q1335260', present_day_codes='AFG;PAK', source=W)
for pid, typ, en, zh, nen, nzh, s_, e_ in [
        (HOT, 'alternative', 'Hotaki Empire', '霍塔克帝国', 'The Ghilji state of Kandahar, which ruled Persia 1722–1729', '坎大哈吉尔扎伊人之国，1722—1729年统治波斯', '', ''),
        (DUR, 'alternative', 'Sadozai Kingdom', '萨多扎伊王国', 'The kingdom of Ahmad Shah\'s Sadozai house; also called the Afghan Empire', '艾哈迈德沙之萨多扎伊王室之王国；亦称阿富汗帝国', '', ''),
        (AFG, 'historiographic', 'Principality of Kabul', '喀布尔公国', 'Dost Mohammad\'s Kabul before he took the title amir (1834)', '多斯特·穆罕默德称埃米尔（1834年）前之喀布尔', '1826', '1834'),
        (AFG, 'historiographic', 'Emirate of Kabul', '喀布尔埃米尔国', 'The emirate before the conquest of Kandahar (1855)', '征服坎大哈（1855年）前之埃米尔国', '1834', '1839'),
        (AFG, 'historiographic', 'Emirate of Kabul', '喀布尔埃米尔国', 'The emirate before the conquest of Kandahar (1855)', '征服坎大哈（1855年）前之埃米尔国', '1842', '1855')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh, **({'start': s_, 'end': e_} if s_ else {}))

# ------------------------------------------------------------------ 2. adds (S176 C059–C064, C075; R3 a)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields=fields, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

SDZ = add('sadozai', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'AFG', 'name_en': 'Sadozai Sultanate of Herat', 'name_zh': '赫拉特萨多扎伊苏丹国',
                      'enwiki': 'Sadozai Sultanate of Herat', 'wikidata': 'Q108695612', 'founder_en': 'Abd Allah Khan Sadozai', 'founder_zh': '阿卜杜拉汗·萨多扎伊'},
          [{'start': 1716, 'end': 1732, 'certainty': 'probable', 'source': 'enwiki;' + IR_HER,
            'note_en': TAG[0] + 'S176 C059: the Abdali state of Herat under the Sadozai chiefs. Starts 1716: the Abdali Afghans under Abd Allah Khan and his son Asad Allah Khan, with Zaman Khan, took Herat and expelled the Safavid governor; they fought the Hotaki of Kandahar (Asad Allah fell at Dilaram, 1719/1720) and the Safavid armies, and the Sadozai sultans followed one another in quick succession (enwiki list of seven sultans). Nadir (Tahmasp-qoli Khan) defeated the Abdalis in 1729 and reinstated Allah Yar Khan as governor (Iranica "Herat iv"; the choice of a prince of the house, read as investiture); the Abdalis rose again under Zulfiqar Khan (1730). '
                       + 'Ends 1732: after a siege of ten months Nadir took Herat (February 1732) and moved the Abdalis to Khorasan; the land passed to the Safavid and Afsharid state. ' + T_A[0] + 'the Safavid and Afsharid chronicles (Mirza Mahdi Astarabadi).',
            'note_zh': TAG[1] + 'S176 C059：萨多扎伊首领治下之阿卜达里赫拉特国。1716年为始：阿卜杜拉汗及其子阿萨杜拉汗与扎曼汗率阿卜达里阿富汗人攻取赫拉特，逐萨非总督；其与坎大哈之霍塔克人（阿萨杜拉于1719/1720年战死于迪拉拉姆）及萨非军交战，萨多扎伊诸苏丹更迭频繁（英文维基载七位苏丹）。纳迪尔（塔赫玛斯普-库里汗）1729年败阿卜达里，复立阿拉亚尔汗为总督（伊朗百科“赫拉特iv”；所择为王室之人，视为册封）；1730年阿卜达里在祖勒菲卡尔汗率领下复起。'
                       + '1732年止：围城十月后纳迪尔取赫拉特（1732年2月），迁阿卜达里人于呼罗珊；其地归萨非—阿夫沙尔国家。' + T_A[1] + '萨非与阿夫沙尔编年史（米尔扎·马赫迪·阿斯塔拉巴迪）。'}],
          [P(1716, 1732, 'The Sadozai sultans of Herat', '赫拉特萨多扎伊诸苏丹',
             'From the capture of Herat (1716): the wars with the Hotaki of Kandahar and the Safavids, the succession of seven Sadozai sultans, Nadir\'s victory and Allah Yar\'s governorship (1729), the revolt of Zulfiqar Khan (1730), until Nadir took Herat (1732).',
             '自攻取赫拉特（1716年）起：与坎大哈霍塔克人及萨非交战，七位萨多扎伊苏丹相继，纳迪尔之胜与阿拉亚尔之总督任期（1729年），祖勒菲卡尔汗之叛（1730年），至纳迪尔取赫拉特（1732年）止。')],
          'enwiki;' + IR_HER, 'S3-G05-B6 (S182): S176 C059 added')
d.add_name(SDZ, 'alternative', 'Abdali Herat', '阿卜达里赫拉特', source=W, note_en='The Abdali (later Durrani) tribal state at Herat', note_zh='赫拉特之阿卜达里（后称杜兰尼）部落国家')

KAN = add('kandahar', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'AFG;PAK', 'name_en': 'Principality of Kandahar', 'name_zh': '坎大哈公国',
                       'enwiki': 'Principality of Kandahar', 'wikidata': 'Q28669042', 'founder_en': 'Sher Dil Khan', 'founder_zh': '希尔·迪勒汗'},
          [{'start': 1818, 'end': 1839, 'certainty': 'probable', 'source': 'enwiki;' + IR_KAM,
            'note_en': TAG[0] + 'S176 C075: the principality of the Dil brothers, Barakzai half-brothers of Dost Mohammad Khan. Starts 1818: after Kamran had Fath Khan blinded and killed, Sher Dil Khan seized Kandahar (August 1818) and the brothers held it, with Sibi, Pishin and the Helmand, as their own state, which Sindh and Baluchistan paid tribute to until 1826 (enwiki; Iranica "Kāmrān": the former Sadozai empire broke up into principalities). Interrupted 1839: the army of the Indus took Kandahar (April 1839) and restored Shah Shuja; the brothers fled to Persia.',
            'note_zh': TAG[1] + 'S176 C075：迪勒诸兄弟（多斯特·穆罕默德汗之巴拉克扎伊异母兄弟）之公国。1818年为始：卡姆兰刺瞎并杀害法特赫汗后，希尔·迪勒汗夺取坎大哈（1818年8月），诸兄弟以之及锡比、皮欣与赫尔曼德为己国，信德与俾路支斯坦向其纳贡至1826年（英文维基；伊朗百科“卡姆兰”：萨多扎伊旧帝国分裂为诸公国）。1839年中断：印度河军取坎大哈（1839年4月），复立沙·舒贾；诸兄弟逃往波斯。'},
           {'start': 1842, 'end': 1856, 'certainty': 'probable', 'source': 'enwiki',
            'note_en': 'After a gap (1839–1842: the British occupation and Shah Shuja\'s restoration, First Anglo-Afghan War), Kohan Dil Khan, Mehr Dil Khan and Rahim Dil Khan returned from exile in Kerman and re-established the principality (1842): the same house within the 25 years of §3.3. Kohan Dil extended his influence into Sistan against Yar Mohammad of Herat. Ends 1856: after Kohan Dil\'s death (1855) Rahim Dil Khan and Kohan Dil\'s sons fought over the succession, and Dost Mohammad Khan took Kandahar (September 1856). ' + T_A[0] + 'the accounts of Masson, Rawlinson and the Siraj al-tawarikh.',
            'note_zh': '经中断（1839—1842年：英国占领与沙·舒贾复位，第一次英阿战争）后，科汉·迪勒汗、梅赫尔·迪勒汗与拉希姆·迪勒汗自克尔曼流亡地归来，重建公国（1842年）：同一王室，在§3.3之二十五年内。科汉·迪勒向锡斯坦扩张，与赫拉特之亚尔·穆罕默德相争。1856年止：科汉·迪勒卒（1855年）后拉希姆·迪勒汗与科汉·迪勒诸子争位，多斯特·穆罕默德汗取坎大哈（1856年9月）。' + T_A[1] + '马森、罗林森之记述与《历史之灯》。'}],
          [P(1818, 1839, 'Sher Dil, Pur Dil and Kohan Dil', '希尔·迪勒、普尔·迪勒与科汉·迪勒',
             'From Sher Dil\'s seizure of Kandahar (1818): the tribute of Sindh and Baluchistan, Sher Dil\'s death (1826), the rule of the four brothers under Pur Dil and Kohan Dil, until the British army took Kandahar (1839).',
             '自希尔·迪勒夺取坎大哈（1818年）起：信德与俾路支斯坦之贡纳，希尔·迪勒卒（1826年），普尔·迪勒与科汉·迪勒治下四兄弟之统治，至英军取坎大哈（1839年）止。'),
           P(1842, 1856, 'The restored principality', '复建之公国',
             'From the brothers\' return (1842): Kohan Dil\'s expansion into Sistan and the rivalry with Herat, his death (1855) and the succession war, until Dost Mohammad took Kandahar (1856).',
             '自诸兄弟归来（1842年）起：科汉·迪勒向锡斯坦扩张及与赫拉特之争，其卒（1855年）与继承之战，至多斯特·穆罕默德取坎大哈（1856年）止。')],
          'enwiki;' + IR_KAM, 'S3-G05-B6 (S182): S176 C075 added')
d.add_name(KAN, 'alternative', 'Kandahar Sardars', '坎大哈诸萨达尔', source=W, note_en='The Dil brothers\' rule, called the rule of the Kandahar sardars', note_zh='迪勒诸兄弟之统治，称坎大哈诸萨达尔之治')

KUN = add('kunduz', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'AFG;TJK', 'name_en': 'Kunduz Khanate', 'name_zh': '昆都士汗国',
                     'enwiki': 'Kunduz Khanate', 'wikidata': 'Q15956918', 'founder_en': 'Qubad Khan', 'founder_zh': '库巴德汗'},
          [{'start': 1785, 'end': 1859, 'certainty': 'probable', 'source': 'enwiki;' + RU,
            'note_en': TAG[0] + 'S176 C060 (R3 a): the khanate of the Qataghan Uzbeks at Kunduz. Starts 1785: Qubad Khan, chief of the Qataghan, who had invaded Badakhshan and killed Mir Sultan Shah (1775), declared Kunduz independent while Timur Shah Durrani was occupied in Sindh and the Punjab (ruwiki "Кундузское ханство", after the Uzbek national encyclopaedia). Muhammad Murad Beg (from 1815) made it the leading power between the Hindu Kush and the Oxus: he conquered Badakhshan (1829), held Khulm and the Pamir mirdoms as dependants and took Kulob, Kurgan-Tyube and Kabadiyan north of the river (1832); he was defeated by Dost Mohammad in the Afghan Turkestan campaign (1838–1839), and his death (dated 1838 to 1846) ended Kunduz\'s supremacy. '
                       + 'Ends 1859: Dost Mohammad\'s forces conquered Kunduz; the later khans (Sultan Murad from 1865) ruled under Kabul. Nominal end: 1888 (Abdur Rahman abolished the khanate). ' + T_A[0] + 'Lord\'s memoir on the Uzbek state of Kunduz (1839), Burnes and Wood.',
            'note_zh': TAG[1] + 'S176 C060（R3 a）：昆都士卡塔甘乌兹别克之汗国。1785年为始：曾侵入巴达赫尚并杀米尔·苏丹沙（1775年）之卡塔甘首领库巴德汗，趁帖木儿沙·杜兰尼用兵信德与旁遮普之际宣布昆都士独立（俄文维基“昆都士汗国”，据乌兹别克民族百科）。穆罕默德·穆拉德伯克（1815年起）使之成为兴都库什与阿姆河之间之首强：征服巴达赫尚（1829年），以胡勒姆与帕米尔诸米尔国为附庸，并取河北之库洛布、库尔干秋别与卡巴迪扬（1832年）；其于阿富汗突厥斯坦之役（1838—1839年）败于多斯特·穆罕默德，其卒（系年自1838至1846年不等）终结昆都士之霸权。'
                       + '1859年止：多斯特·穆罕默德之军征服昆都士；其后诸汗（1865年起之苏丹·穆拉德）处喀布尔之下。名义终止：1888年（阿卜杜拉赫曼废除汗国）。' + T_A[1] + '洛德之昆都士乌兹别克国备忘录（1839年）、伯恩斯与伍德之记述。'}],
          [P(1785, 1815, 'Qubad Khan', '库巴德汗',
             'From Qubad Khan\'s independence (1785): the Qataghan wars in Badakhshan and with the Durrani governors of Balkh, until Murad Beg\'s accession (1815).',
             '自库巴德汗独立（1785年）起：卡塔甘人于巴达赫尚之战及与杜兰尼巴尔赫总督之战，至穆拉德伯克即位（1815年）止。'),
           P(1815, 1842, 'Murad Beg', '穆拉德伯克',
             'From Murad Beg\'s accession (1815): the conquest of Badakhshan (1829), the dependence of Khulm and the Pamir mirs, the campaigns north of the Oxus (1832), the defeat by Dost Mohammad (1838–1839), until Murad Beg\'s death (1842 in ruwiki).',
             '自穆拉德伯克即位（1815年）起：征服巴达赫尚（1829年），胡勒姆与帕米尔诸米尔之依附，河北之役（1832年），败于多斯特·穆罕默德（1838—1839年），至穆拉德伯克卒（俄文维基作1842年）止。'),
           P(1842, 1859, 'Rustam Beg and Mir Ataliq', '鲁斯塔姆伯克与米尔·阿塔利克',
             'From Murad Beg\'s death (1842): the loss of Kabadiyan and the trans-Oxus lands, Rustam Beg and Mir Ataliq, the Afghan conquest of Balkh (1849–1850), until Dost Mohammad took Kunduz (1859).',
             '自穆拉德伯克卒（1842年）起：失卡巴迪扬与河北诸地，鲁斯塔姆伯克与米尔·阿塔利克，阿富汗征服巴尔赫（1849—1850年），至多斯特·穆罕默德取昆都士（1859年）止。')],
          'enwiki;' + RU, 'S3-G05-B6 (S182): S176 C060 added')
d.add_name(KUN, 'alternative', 'Qataghan', '卡塔甘', source=W, note_en='After the ruling Qataghan Uzbek tribe; also Khanate of Qunduz', note_zh='得名于统治之卡塔甘乌兹别克部；亦称昆都士汗国')

BAD_S1_EN = (TAG[0] + 'S176 C061 (R3 a): the emirate of the Yarid mirs of Badakhshan at Fayzabad. Starts 1657: after the Mughal campaign in Balkh and Badakhshan (1646–1647) and a rising against the Qataghan Uzbeks, Mir Yar Beg, a Naqshbandi figure from Bukhara, was chosen mir and obtained recognition from Subhan Quli Khan of Bukhara; he founded Fayzabad around the shrine of the Prophet\'s cloak (enwiki "Emirate of Badakhshan"; Iranica "Darvāz" dates the Yarids from 1067/1657). His division of the land among his sons (1708) led to civil war until Ziya al-Din prevailed (1718); Mirza Nubat paid tribute to Nadir Shah (1740–1747, V2); Mir Sultan Shah invaded Chitral (1751) and fought Darvaz and Shughnan. Ahmad Shah Durrani carried off the cloak (1768), and Qubad Khan of Kunduz invaded and killed Sultan Shah (1775); the mirs of the next decades are poorly recorded (enwiki list: Bahadur Shah, Aqsaqal Bahadur), and Mir Muhammad Shah ruled from 1792. '
             + ('Interrupted 1829: Murad Beg of Kunduz conquered Badakhshan and deported much of its population.' if A4 else
                'Murad Beg of Kunduz conquered Badakhshan (1829) and held it until his defeat by Dost Mohammad (1836); counted as a dependency of Kunduz inside the span (S182 D4 b). Mir Shah (Zaman al-Din) ruled from 1844; Jahandar Shah became a tributary of Kabul (from 1859, V2), and Sher Ali\'s generals installed princes of the house (Mizrab Shah, Mahmud Shah: investiture). Ends 1873: the governor of Afghan Turkestan deposed Mahmud Shah and appointed an Afghan governor; the eastern Pamir (Shughnan, Roshan, Darvaz) went to Bukhara. ' + T_A[0] + 'the Tarikh-i Badakhshan of Mulla Muhammad Sangin and the accounts of Wood and the Mirza.'))
BAD_S1_ZH = (TAG[1] + 'S176 C061（R3 a）：费扎巴德之巴达赫尚亚里德诸米尔之埃米尔国。1657年为始：莫卧儿征巴尔赫与巴达赫尚（1646—1647年）及反卡塔甘乌兹别克之起事后，来自布哈拉之纳克什班迪人物米尔·亚尔伯克被推为米尔，获布哈拉之苏布汉·库里汗承认；其于先知斗篷圣祠周围建费扎巴德（英文维基“巴达赫尚埃米尔国”；伊朗百科“达尔瓦兹”系亚里德王朝于1067/1657年）。其于1708年分地诸子，致内战至齐亚丁胜出（1718年）；米尔扎·努巴特向纳迪尔沙纳贡（1740—1747年，V2）；米尔·苏丹沙侵吉德拉尔（1751年），与达尔瓦兹及舒格南交战。艾哈迈德沙·杜兰尼夺走斗篷（1768年），昆都士之库巴德汗入侵并杀苏丹沙（1775年）；其后数十年之米尔记载甚少（英文维基表：巴哈杜尔沙、阿克萨卡尔·巴哈杜尔），1792年起米尔·穆罕默德沙在位。'
             + ('1829年中断：昆都士之穆拉德伯克征服巴达赫尚，迁徙其大部人口。' if A4 else
                '昆都士之穆拉德伯克征服巴达赫尚（1829年），据之至为多斯特·穆罕默德所败（1836年）；计为段内对昆都士之依附（S182 D4 b）。1844年起米尔沙（扎曼丁）在位；贾汉达尔沙成为喀布尔之纳贡者（1859年起，V2），希尔·阿里诸将立王室之人（米兹拉布沙、马哈茂德沙：册封）。1873年止：阿富汗突厥斯坦总督废马哈茂德沙，委任阿富汗总督；帕米尔东部（舒格南、罗尚、达尔瓦兹）归布哈拉。' + T_A[1] + '毛拉穆罕默德·桑金《巴达赫尚史》与伍德及米尔扎之记述。'))
BAD_S2 = ('After a gap (1829–1836: the conquest by Murad Beg of Kunduz, who ruled Badakhshan through his own men and deported much of its population), the Yarid house returned under Mir Yar Beg when Murad Beg lost control after Dost Mohammad\'s invasion (1836; enwiki), within the 25 years of §3.3. Mir Shah (Zaman al-Din) ruled from 1844; Jahandar Shah became a tributary of Kabul (from 1859, V2), and Sher Ali\'s generals installed princes of the house (Mizrab Shah, Mahmud Shah: investiture). Ends 1873: the governor of Afghan Turkestan deposed Mahmud Shah and appointed an Afghan governor; the eastern Pamir (Shughnan, Roshan, Darvaz) went to Bukhara. ' + T_A[0] + 'the Tarikh-i Badakhshan of Mulla Muhammad Sangin and the accounts of Wood and the Mirza.',
          '经中断（1829—1836年：昆都士之穆拉德伯克征服，以其部属治巴达赫尚并迁徙其大部人口）后，多斯特·穆罕默德入侵致穆拉德伯克失控（1836年；英文维基），亚里德王室于米尔·亚尔伯克时复归，在§3.3之二十五年内。1844年起米尔沙（扎曼丁）在位；贾汉达尔沙成为喀布尔之纳贡者（1859年起，V2），希尔·阿里诸将立王室之人（米兹拉布沙、马哈茂德沙：册封）。1873年止：阿富汗突厥斯坦总督废马哈茂德沙，委任阿富汗总督；帕米尔东部（舒格南、罗尚、达尔瓦兹）归布哈拉。' + T_A[1] + '毛拉穆罕默德·桑金《巴达赫尚史》与伍德及米尔扎之记述。')
BAD_SPANS = ([{'start': 1657, 'end': 1829, 'certainty': 'probable', 'source': 'enwiki;' + IR_DAR, 'note_en': BAD_S1_EN, 'note_zh': BAD_S1_ZH},
              {'start': 1836, 'end': 1873, 'certainty': 'probable', 'source': 'enwiki', 'note_en': BAD_S2[0], 'note_zh': BAD_S2[1]}] if A4 else
             [{'start': 1657, 'end': 1873, 'certainty': 'probable', 'source': 'enwiki;' + IR_DAR, 'note_en': BAD_S1_EN, 'note_zh': BAD_S1_ZH}])
BAD_PH = [P(1657, 1718, 'Mir Yar Beg and his sons', '米尔·亚尔伯克及其诸子',
            'From Mir Yar Beg\'s election (1657): the founding of Fayzabad and the shrine of the cloak, the division among his sons (1708) and their civil war, until Ziya al-Din prevailed (1718).',
            '自米尔·亚尔伯克被推立（1657年）起：建费扎巴德与斗篷圣祠，分地诸子（1708年）及其内战，至齐亚丁胜出（1718年）止。'),
          P(1718, 1768, 'Ziya al-Din to Sultan Shah', '齐亚丁至苏丹沙',
            'From Ziya al-Din\'s victory (1718): the tribute to Nadir Shah (1740–1747), Mir Sultan Shah\'s wars with Darvaz and Shughnan and his invasion of Chitral (1751), until Ahmad Shah Durrani\'s invasion (1768).',
            '自齐亚丁胜出（1718年）起：向纳迪尔沙纳贡（1740—1747年），米尔·苏丹沙与达尔瓦兹及舒格南之战及其侵吉德拉尔（1751年），至艾哈迈德沙·杜兰尼入侵（1768年）止。'),
          P(1768, 1829 if A4 else 1836, 'The Qataghan wars and Mir Muhammad Shah', '卡塔甘战争与米尔·穆罕默德沙',
            ('From the Durrani invasion (1768): Qubad Khan\'s invasions and Sultan Shah\'s death (1775), the obscure mirs, Mir Muhammad Shah (1792–1821), until Murad Beg\'s conquest (1829).' if A4 else
             'From the Durrani invasion (1768): Qubad Khan\'s invasions and Sultan Shah\'s death (1775), the obscure mirs, Mir Muhammad Shah (1792–1821), Murad Beg\'s conquest (1829), until the Yarids returned (1836).'),
            ('自杜兰尼入侵（1768年）起：库巴德汗入侵与苏丹沙卒（1775年），记载不详之诸米尔，米尔·穆罕默德沙（1792—1821年），至穆拉德伯克征服（1829年）止。' if A4 else
             '自杜兰尼入侵（1768年）起：库巴德汗入侵与苏丹沙卒（1775年），记载不详之诸米尔，米尔·穆罕默德沙（1792—1821年），穆拉德伯克征服（1829年），至亚里德王室复归（1836年）止。')),
          P(1836, 1873, 'The restored Yarids', '复归之亚里德王室',
            'From the Yarids\' return (1836): Mir Shah (1844–1864), Jahandar Shah\'s tribute to Kabul (from 1859) and his seizure of Kunduz (1866–1867), the princes installed by Sher Ali\'s generals, until the Afghan annexation (1873).',
            '自亚里德王室复归（1836年）起：米尔沙（1844—1864年），贾汉达尔沙向喀布尔纳贡（1859年起）及其据昆都士（1866—1867年），希尔·阿里诸将所立之王子，至阿富汗兼并（1873年）止。')]
BAD = add('badakhshan', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'AFG;TJK', 'name_en': 'Emirate of Badakhshan', 'name_zh': '巴达赫尚埃米尔国',
                         'enwiki': 'Emirate of Badakhshan', 'wikidata': 'Q140611335', 'founder_en': 'Mir Yar Beg', 'founder_zh': '米尔·亚尔伯克'},
          BAD_SPANS, BAD_PH, 'enwiki;' + IR_DAR, 'S3-G05-B6 (S182): S176 C061 added')
d.add_name(BAD, 'historiographic', 'Yarid dynasty', '亚里德王朝', source=W, note_en='The mirs of Badakhshan of the house of Yar Beg', note_zh='亚尔伯克家族之巴达赫尚诸米尔')

DAR = add('darvaz', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'TJK;AFG', 'name_en': 'Darvaz', 'name_zh': '达尔瓦兹',
                     'enwiki': 'Darvaz (region)', 'wikidata': 'Q2669453', 'founder_en': 'Shah Qirghiz', 'founder_zh': '沙·吉尔吉兹'},
          [{'start': 1638, 'end': 1878, 'certainty': 'probable', 'source': 'enwiki;' + RU + ';' + IR_DAR,
            'note_en': TAG[0] + 'S176 C062 (R3 a): the principality of the shahs of Darvaz at Qal\'ai Khumb on both banks of the Panj. Starts 1638: according to Barthold the Uzbeks conquered Darvaz and executed Shah Gharib, after which Shah Qirghiz ruled as an independent shah (1638–1668); Iranica dates the expulsion of the Uzbeks and the dynasty of the shah-e Darvaz to the middle of the 17th century, and other sources place Shah Qirghiz\'s new capital at Qal\'ai Khumb in 1606–1607. Under Shah Qirghiz Wakhan, Karategin, Roshan, Shughnan and Wakhsh were tributary; Darvaz fought Badakhshan over Rag (1749 victory at Gharjvin under the confederation of Shah Gharibullah\'s sons), held off Murad Beg of Kunduz (1830s), paid tribute to Kokand for a time after Madali Khan\'s campaign (1839, V2), and under Isma\'il Shah (1845–1863) held Karategin and Shughnan as protectorates with Kulob and Hisar as tributaries (enwiki, ruwiki). '
                       + 'Ends 1878: after Shah Siraj al-Din refused tribute, the Emir of Bukhara invaded (December 1877) and absorbed Darvaz by the spring of 1878 (enwiki, ruwiki; Iranica gives 1290/1873 for the annexation to Bukhara). ' + T_A[0] + 'the Tarikh-i Badakhshan and the reports of Russian officers (Grevemeyer, Kislyakov).',
            'note_zh': TAG[1] + 'S176 C062（R3 a）：喷赤河两岸、以卡莱洪布为都之达尔瓦兹诸沙之公国。1638年为始：据巴托尔德，乌兹别克征服达尔瓦兹并处死沙·加里卜，其后沙·吉尔吉兹为独立之沙（1638—1668年）；伊朗百科将逐乌兹别克与“达尔瓦兹之沙”王朝之建立系于17世纪中叶，另有史料将沙·吉尔吉兹于卡莱洪布建新都系于1606—1607年。沙·吉尔吉兹时瓦罕、喀拉特金、罗尚、舒格南与瓦赫什为其藩属；达尔瓦兹与巴达赫尚争拉格（1749年沙·加里布拉诸子之联合统治时胜于加尔吉温），抵御昆都士之穆拉德伯克（1830年代），马达里汗之役（1839年）后一度向浩罕纳贡（V2），伊斯玛仪沙时（1845—1863年）以喀拉特金与舒格南为保护地、库洛布与希萨尔为纳贡者（英文维基、俄文维基）。'
                       + '1878年止：沙·西拉杰丁拒绝纳贡，布哈拉埃米尔入侵（1877年12月），至1878年春并吞达尔瓦兹（英文维基、俄文维基；伊朗百科系并入布哈拉于1290/1873年）。' + T_A[1] + '《巴达赫尚史》与俄国军官之报告（格雷夫迈尔、基斯利亚科夫）。'}],
          [P(1638, 1734, 'Shah Qirghiz and Mahmud Shah', '沙·吉尔吉兹与马哈茂德沙',
             'From Shah Qirghiz\'s independence (1638): his suzerainty over Wakhan, Karategin, Roshan and Shughnan, the rise of the Yarids in Badakhshan (1657), and Mahmud Shah\'s long reign, during which Wakhan and Shughnan-Roshan broke away, his death (1729) and an unrecorded interval, until the accession recorded for Muhammad Khan Shah (1734).',
             '自沙·吉尔吉兹独立（1638年）起：其对瓦罕、喀拉特金、罗尚与舒格南之宗主权，巴达赫尚亚里德王朝之兴起（1657年），及马哈茂德沙之长期统治（其间瓦罕与舒格南—罗尚脱离），其卒（1729年）及无记载之间隔，至所载穆罕默德汗沙即位（1734年）止。'),
           P(1734, 1845, 'The confederation of the shahs', '诸沙之联合统治',
             'From Muhammad Khan Shah\'s accession (1734): the confederation of Shah Gharibullah\'s sons and the victory over Badakhshan at Gharjvin (1749), the later shahs, the union with Karategin (1820s–1830s), the wars with Murad Beg and the Kokandi tribute (1839), until Isma\'il Shah\'s accession (1845).',
             '自穆罕默德汗沙即位（1734年）起：沙·加里布拉诸子之联合统治与加尔吉温之胜巴达赫尚（1749年），其后诸沙，与喀拉特金合一（1820—1830年代），与穆拉德伯克之战及向浩罕纳贡（1839年），至伊斯玛仪沙即位（1845年）止。'),
           P(1845, 1878, 'Isma\'il Shah and the last shahs', '伊斯玛仪沙与末代诸沙',
             'From Isma\'il Shah\'s accession (1845): the protectorates over Karategin and Shughnan and the tribute of Kulob and Hisar, the Bukharan conquest of Karategin (1876–1877), until Bukhara absorbed Darvaz (1878).',
             '自伊斯玛仪沙即位（1845年）起：对喀拉特金与舒格南之保护及库洛布、希萨尔之纳贡，布哈拉征服喀拉特金（1876—1877年），至布哈拉并吞达尔瓦兹（1878年）止。')],
          'enwiki;' + RU + ';' + IR_DAR, 'S3-G05-B6 (S182): S176 C062 added')
d.add_name(DAR, 'alternative', 'Darvaz Khanate', '达尔瓦兹汗国', source=W, note_en='Also called the shahdom (ruwiki "Дарвазское шахство") or mirdom of Darvaz', note_zh='亦称达尔瓦兹沙国（俄文维基）或米尔国')

HER = None
if A1:
    HER_S_EN = (TAG[0] + 'S182 D1 a (R3): the state of Herat after the break-up of the Durrani Empire, one of the three Afghan principalities with Kabul and Kandahar (enwiki "Herat State"; Iranica "Kāmrān": the former Sadozai empire broke up into a number of principalities). Starts 1818: Fath Khan Barakzai took Herat from the governor Firuz al-Din (April 1818; under Shah Mahmud the city had been held by a royal governor since 1801, so no earlier start); Kamran had him blinded and killed, and when the Barakzai brothers took Kabul and Kandahar Shah Mahmud and Kamran withdrew to Herat (late 1818), which became the last Sadozai enclave. Kamran became undisputed ruler in 1826 and held Herat against the Qajar siege of 1837–1838; his vizier Yar Mohammad Khan Alakozai, effective ruler from 1829, deposed and strangled him (1842) and ruled in his own name, a minister\'s takeover of the existing state (internal, v1.11: no separate state article covers the Alakozai years). Herat paid tribute to Persia at times (1807, 1811, Yar Mohammad\'s alignment with Tehran), with no failure of V1–V3. '
                + ('Ends 1856: after Yar Mohammad\'s son Sa\'id Mohammad was deposed by the Sadozai prince Mohammad Yusuf (1855), who called in Persia, the Persians besieged Herat and took it (25 October 1856). Persia evacuated the city under the Treaty of Paris (1857) but placed the Barakzai Sultan Ahmad Khan on its throne, who minted coins in the Shah\'s name and paid tribute: a foreign choice of an outsider (V1). Nominal end: 1863 (Dost Mohammad took Herat, 27 May 1863). ' if A2 else
                   'Ends 1863 (S182 D2 b): after the Persian capture of Herat (October 1856) and the Treaty of Paris (1857), Sultan Ahmad Khan ruled Herat, counted as the state\'s own ruler; Dost Mohammad took Herat after a siege of ten months (27 May 1863). ')
                + T_A[0] + 'the Herati and Qajar chronicles and the reports of Pottinger and Rawlinson.')
    HER_S_ZH = (TAG[1] + 'S182 D1 a（R3）：杜兰尼帝国瓦解后之赫拉特国，与喀布尔、坎大哈并为三阿富汗公国（英文维基“赫拉特国”；伊朗百科“卡姆兰”：萨多扎伊旧帝国分裂为诸公国）。1818年为始：巴拉克扎伊之法特赫汗自总督菲鲁兹丁手中取赫拉特（1818年4月；马哈茂德沙时该城自1801年起由王室总督镇守，故不早于此），卡姆兰刺瞎并杀之，巴拉克扎伊诸兄弟取喀布尔与坎大哈后，马哈茂德沙与卡姆兰退据赫拉特（1818年末），是为萨多扎伊最后之据点。卡姆兰1826年成为无可争议之统治者，于1837—1838年卡扎尔围城中守住赫拉特；1829年起实掌国政之维齐尔亚尔·穆罕默德汗·阿拉科扎伊废黜并缢杀之（1842年），以己名统治，系大臣夺取现存国家（内部，v1.11：阿拉科扎伊时期无单独之国家条目）。赫拉特时向波斯纳贡（1807年、1811年，亚尔·穆罕默德亲德黑兰），不致不合V1—V3。'
                + ('1856年止：亚尔·穆罕默德之子赛义德·穆罕默德为萨多扎伊王子穆罕默德·优素福所废（1855年），后者引波斯为援，波斯围攻并攻取赫拉特（1856年10月25日）。波斯依《巴黎条约》（1857年）撤离，然立巴拉克扎伊之苏丹·艾哈迈德汗为主，后者以沙之名铸币并纳贡：属外国择立之外人（V1）。名义终止：1863年（多斯特·穆罕默德取赫拉特，1863年5月27日）。' if A2 else
                   '1863年止（S182 D2 b）：波斯攻取赫拉特（1856年10月）及《巴黎条约》（1857年）后，苏丹·艾哈迈德汗统治赫拉特，计为该国自己之君主；多斯特·穆罕默德围城十月后取赫拉特（1863年5月27日）。')
                + T_A[1] + '赫拉特与卡扎尔编年史及波廷格、罗林森之报告。')
    HER_PH = [P(1818, 1842, 'Mahmud Shah and Kamran at Herat', '赫拉特之马哈茂德沙与卡姆兰',
                'From the withdrawal to Herat (1818): Mahmud\'s and Kamran\'s rivalry until Kamran prevailed (1826), Yar Mohammad\'s vizierate (from 1829), the Qajar siege (1837–1838) and the British mission of Pottinger, until Kamran\'s murder (1842).',
                '自退据赫拉特（1818年）起：马哈茂德与卡姆兰之争至卡姆兰胜出（1826年），亚尔·穆罕默德任维齐尔（1829年起），卡扎尔围城（1837—1838年）与波廷格之英国使团，至卡姆兰遇害（1842年）止。'),
              P(1842, 1851, 'Yar Mohammad Khan', '亚尔·穆罕默德汗',
                'Short phase: the change of ruling house is a mandatory boundary. From Kamran\'s murder (1842): Yar Mohammad\'s conquest of the Aimaq lands (1842–1847), his campaigns against the Chahar Wilayat (1847, 1849–1850) and Lash-Juwain, until his death (1851).',
                '短阶段：统治家族更替为必要界线。自卡姆兰遇害（1842年）起：亚尔·穆罕默德征服艾马克诸地（1842—1847年），征四州（1847年、1849—1850年）与拉什—朱韦恩，至其卒（1851年）止。')]
    HER_PH += ([P(1851, 1856, 'Sa\'id Mohammad and the Persian war', '赛义德·穆罕默德与波斯战争',
                  'Short phase: the polity\'s final years after its founder-vizier. From Yar Mohammad\'s death (1851): Sa\'id Mohammad, the Sadozai Mohammad Yusuf (1855), the Persian siege, until the fall of Herat (1856).',
                  '短阶段：开创之维齐尔身后之末年。自亚尔·穆罕默德卒（1851年）起：赛义德·穆罕默德，萨多扎伊之穆罕默德·优素福（1855年），波斯围城，至赫拉特陷落（1856年）止。')] if A2 else
               [P(1851, 1857, 'Sa\'id Mohammad and the Persian war', '赛义德·穆罕默德与波斯战争',
                  'Short phase: ends at the Persian evacuation. From Yar Mohammad\'s death (1851): Sa\'id Mohammad, the Sadozai Mohammad Yusuf (1855), the Persian siege and capture (1856), until the Treaty of Paris (1857).',
                  '短阶段：止于波斯撤离。自亚尔·穆罕默德卒（1851年）起：赛义德·穆罕默德，萨多扎伊之穆罕默德·优素福（1855年），波斯围城与攻取（1856年），至《巴黎条约》（1857年）止。'),
                P(1857, 1863, 'Sultan Ahmad Khan', '苏丹·艾哈迈德汗',
                  'Short phase: the change of ruling house is a mandatory boundary. From Sultan Ahmad Khan\'s installation (1857): his coins in the Shah\'s name, the seizure of Farah (1862), Dost Mohammad\'s siege, until the fall of Herat (1863).',
                  '短阶段：统治家族更替为必要界线。自苏丹·艾哈迈德汗就位（1857年）起：以沙之名铸币，夺取法拉（1862年），多斯特·穆罕默德围城，至赫拉特陷落（1863年）止。')])
    HER = add('herat', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'AFG', 'name_en': 'Herat State', 'name_zh': '赫拉特国',
                        'enwiki': 'Herat State', 'wikidata': 'Q21662997', 'founder_en': 'Mahmud Shah Durrani', 'founder_zh': '马哈茂德沙·杜兰尼'},
              [{'start': 1818, 'end': HER_END, 'certainty': 'probable', 'source': 'enwiki;' + IR_KAM + ';' + ARCH, 'note_en': HER_S_EN, 'note_zh': HER_S_ZH}],
              HER_PH, 'enwiki;' + IR_KAM + ';' + ARCH, 'S3-G05-B6 (S182): D1 a, Herat State added (S176 C076 tested as its phase)')
    d.add_name(HER, 'alternative', 'Emirate of Herat', '赫拉特埃米尔国', source=W, note_en='Also Principality of Herat', note_zh='亦称赫拉特公国')

SHZ = None
if A5:
    SHZ = add('shahrisabz', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB', 'name_en': 'Shahrisabz Beylik', 'name_zh': '沙赫里萨布兹伯克国',
                             'enwiki': 'Shahrisabz', 'founder_en': 'Alim Bi Keneges', 'founder_zh': '阿利姆·比·克内格斯'},
              [{'start': 1747, 'end': 1751, 'certainty': 'disputed', 'source': 'enwiki;' + RU,
                'note_en': TAG[0] + 'S176 C064 (R3 a; S182 D5 a): the beylik of the Keneges Uzbeks in the Shahrisabz and Kitab oasis of the Kashka Darya. Starts 1747: the Keneges, the ruling tribe of Shahrisabz since the revolt of Ibrahim Biy (1722) and allied by marriage to Kokand, refused the Manghit ataliqs who took power in Bukhara on Nadir Shah\'s death (Alim Bi b. Ibrahim Bi, ruler of Shahrisabz, died 1752). Interrupted 1751: Muhammad Rahim of Bukhara subdued Shahrisabz in three campaigns (ruwiki).',
                'note_zh': TAG[1] + 'S176 C064（R3 a；S182 D5 a）：卡什卡河沙赫里萨布兹与基塔布绿洲克内格斯乌兹别克之伯克国。1747年为始：自伊卜拉欣·比起事（1722年）起即为沙赫里萨布兹统治部落、与浩罕联姻之克内格斯部，拒奉纳迪尔沙卒后于布哈拉掌权之曼格特诸阿塔利克（沙赫里萨布兹之主阿利姆·比·伊卜拉欣·比卒于1752年）。1751年中断：布哈拉之穆罕默德·拉希姆三度出征，降服沙赫里萨布兹（俄文维基）。'},
               {'start': 1753, 'end': 1858, 'certainty': 'disputed', 'source': 'enwiki;' + RU,
                'note_en': 'After a gap (1751–1753: Muhammad Rahim\'s conquest), the Keneges took the city back "a couple of years" later (ruwiki) and the begs of Shahrisabz and Kitab stayed independent of Bukhara for a century; the chroniclers count about thirty Bukharan campaigns against them, and in the 1820s Dauab, Kitab, Yakkabag and other forts obeyed the beg of Shahrisabz. Interrupted 1858: Emir Nasrullah took Shahrisabz after a long war.',
                'note_zh': '经中断（1751—1753年：穆罕默德·拉希姆之征服）后，克内格斯部“数年后”收复其城（俄文维基），沙赫里萨布兹与基塔布诸伯克百年间不受布哈拉节制；史家计布哈拉对之用兵约三十次，1820年代杜阿布、基塔布、雅卡巴格等堡均奉沙赫里萨布兹之伯克。1858年中断：埃米尔纳斯鲁拉经长期战争取沙赫里萨布兹。'},
               {'start': 1860, 'end': 1870, 'certainty': 'probable', 'source': 'enwiki;' + RU,
                'note_en': 'After a gap (1858–1860: Nasrullah\'s conquest and his governor), the people expelled the Bukharan governor and restored the Keneges begs (1860); Jura Beg at Kitab and Baba Beg at Shahr pursued their own policy, besieged the Russian garrison of Samarkand (June 1868) and raided Russian Turkestan. Ends 1870: Abramov stormed Kitab (14 August 1870), the begs fled to Kokand and were handed over to Russia, and the oasis was given to Bukhara (enwiki "Shahrisabz": the Russians helped the Bukharan emir conquer the city). ' + T_A[0] + 'the Bukharan chronicles and the Russian accounts (Kun, 1880).',
                'note_zh': '经中断（1858—1860年：纳斯鲁拉之征服与其总督）后，民众逐布哈拉总督，恢复克内格斯诸伯克（1860年）；基塔布之朱拉伯克与沙赫尔之巴巴伯克自行其政，围攻撒马尔罕俄国守军（1868年6月）并袭扰俄属突厥斯坦。1870年止：阿布拉莫夫攻破基塔布（1870年8月14日），诸伯克逃往浩罕后被交与俄国，绿洲划归布哈拉（英文维基“沙赫里萨布兹”：俄国助布哈拉埃米尔征服该城）。' + T_A[1] + '布哈拉编年史与俄国记述（库恩，1880年）。'}],
              [P(1747, 1751, 'Alim Bi', '阿利姆·比',
                 'Short phase: the first span, ended by conquest. From the Keneges\' refusal of the Manghits (1747) until Muhammad Rahim\'s conquest (1751).',
                 '短阶段：首段，止于被征服。自克内格斯部拒奉曼格特（1747年）至穆罕默德·拉希姆之征服（1751年）止。'),
               P(1753, 1858, 'The Keneges begs', '克内格斯诸伯克',
                 'From the Keneges\' return (1753): the century of independence and the Bukharan campaigns, the beg\'s rule over Kitab, Yakkabag and the forts of the oasis, until Nasrullah\'s conquest (1858).',
                 '自克内格斯部复归（1753年）起：百年独立与布哈拉之屡次征伐，伯克统领基塔布、雅卡巴格与绿洲诸堡，至纳斯鲁拉之征服（1858年）止。'),
               P(1860, 1870, 'Jura Beg and Baba Beg', '朱拉伯克与巴巴伯克',
                 'From the restoration (1860): Jura Beg at Kitab and Baba Beg at Shahr, the war with Emir Muzaffar, the attack on Samarkand (1868), until Abramov stormed Kitab (1870).',
                 '自复国（1860年）起：基塔布之朱拉伯克与沙赫尔之巴巴伯克，与埃米尔穆扎法尔之战，攻撒马尔罕（1868年），至阿布拉莫夫攻破基塔布（1870年）止。')],
              'enwiki;' + RU, 'S3-G05-B6 (S182): S176 C064 tested and added (D5 a)')
    d.add_name(SHZ, 'alternative', 'Kitab', '基塔布', source=W, note_en='The second town of the oasis, seat of Jura Beg', note_zh='绿洲之第二城，朱拉伯克之驻地')

# ------------------------------------------------------------------ 3. spans of the existing polities (D1–D3; nominal years in the standard form)
d.set_span(HOT, 1, start=1709, end=1738, start_precision='', end_precision='', certainty='probable', source='enwiki;zhwiki;' + CLIO, drop_phases=True,
           note_en=TAG[0] + 'the Ghilji state of the Hotak house at Kandahar. Starts 1709: Mirwais Hotak, the deposed kalantar of Kandahar, killed the Safavid governor Gurgin Khan (21 April 1709) and expelled the Georgian garrison; he defeated Kaikhosro Khan\'s army (1711) and held the province of Kandahar. His son Mahmud killed his uncle Abdul Aziz (1717), took Kerman (1720), defeated the Safavid army at Gulnabad (8 March 1722) and received Shah Sultan Husayn\'s abdication at Isfahan (23 October 1722); for seven years the Hotaks ruled most of Persia from Isfahan while Kandahar stayed theirs (enwiki). Ashraf took the throne in a palace coup (1725) and lost Persia to Nadir at Damghan (1729); the Hotak state shrank to Kandahar under Mahmud\'s brother Hussain. '
                   + 'Ends 1738: Nadir Shah took Kandahar after a long siege (24 March 1738) and built Naderabad beside it. ' + T_A[0] + 'the Safavid and Afsharid chronicles and the reports of the Dutch and English companies.',
           note_zh=TAG[1] + '坎大哈霍塔克家族之吉尔扎伊人国家。1709年为始：被罢黜之坎大哈卡兰塔尔米尔维斯·霍塔克杀萨非总督古尔金汗（1709年4月21日），逐格鲁吉亚驻军；其败凯霍斯劳汗之军（1711年），据坎大哈省。其子马哈茂德杀叔父阿卜杜勒·阿齐兹（1717年），取克尔曼（1720年），于古尔纳巴德败萨非军（1722年3月8日），于伊斯法罕受沙·苏丹·侯赛因之逊位（1722年10月23日）；七年间霍塔克人自伊斯法罕统治波斯大部，坎大哈仍归其所有（英文维基）。阿什拉夫以宫廷政变即位（1725年），于达姆甘败于纳迪尔而失波斯（1729年）；霍塔克国缩至马哈茂德之弟侯赛因治下之坎大哈。'
                   + '1738年止：纳迪尔沙久围之后取坎大哈（1738年3月24日），于其旁建纳德拉巴德。' + T_A[1] + '萨非与阿夫沙尔编年史及荷、英公司之报告。')

DUR_S_EN = (TAG[0] + 'the kingdom of Ahmad Shah and the Sadozai shahs. Starts 1747: on Nadir Shah\'s murder Ahmad Khan Abdali, commander of his Afghan contingent, was chosen king by the tribal chiefs near Kandahar (October 1747; Iranica "Afghanistan x": the definitive appearance of an Afghan political entity independent of the Safavid and Mughal empires) and took the name Durrani; he took Kabul, Ghazni and Peshawar, made Shahrukh Afshar of Mashhad his vassal, invaded India eight times, sacked Delhi (1757) and defeated the Marathas at Panipat (1761). Timur Shah moved the capital to Kabul (1776) with Peshawar as winter capital; after his death (May 1793) his sons Zaman, Mahmud and Shuja fought for the throne while the Sikhs took the Punjab. '
            + ('Ends 1818 (S182 D1 a; R3): Mahmud\'s son Kamran blinded and killed the vizier Fath Khan Barakzai (1818), whose brothers seized Kabul and Kandahar; Mahmud withdrew to Herat, which became a state of its own (Herat State), and the Barakzai sardars set up Ali Shah and Ayub Shah as their figureheads at Kabul (1818–1823). Iranica treats 1747–1818 as the Sadozai period. Nominal end: 1842 (Kamran, the last Sadozai ruler of Herat, murdered; Shah Shuja, restored at Kabul by the British in 1839, was killed in the same year). ' if A1 else
               'From 1818 (S182 D1 b) the reigning shah Mahmud held only Herat, having lost Kabul and Kandahar to the Barakzai sardars, who set up Ali Shah and Ayub Shah as rival figureheads at Kabul (1818–1823); losing the capital while holding territory is not a gap (§3.3a). Kamran became undisputed ruler of Herat (1826) and was deposed and strangled by his vizier Yar Mohammad Khan Alakozai (1842), who ruled in his own name (an internal takeover, v1.11, S176 C076). '
               + ('Ends 1856: the Persians took Herat (25 October 1856) and later placed the Barakzai Sultan Ahmad Khan on its throne (V1). Nominal end: 1863 (Dost Mohammad took Herat). ' if A2 else
                  'Ends 1863: after the Persian capture (1856) Sultan Ahmad Khan ruled Herat (S182 D2 b) until Dost Mohammad took the city (27 May 1863). '))
            + T_A[0] + 'the Tarikh-i Ahmad Shahi of Mahmud al-Husaini and the accounts of Elphinstone and Forster.')
DUR_S_ZH = (TAG[1] + '艾哈迈德沙与萨多扎伊诸沙之王国。1747年为始：纳迪尔沙遇刺，其阿富汗部队统帅艾哈迈德汗·阿卜达里于坎大哈附近被诸部首领推为王（1747年10月；伊朗百科“阿富汗x”：独立于萨非与莫卧儿两帝国之阿富汗政治实体之确定出现），改号杜兰尼；其取喀布尔、加兹尼与白沙瓦，以马什哈德之沙赫鲁赫·阿夫沙尔为藩臣，八次入侵印度，洗劫德里（1757年），于帕尼帕特败马拉塔（1761年）。帖木儿沙迁都喀布尔（1776年），以白沙瓦为冬都；其卒（1793年5月）后诸子扎曼、马哈茂德与舒贾争位，锡克人取旁遮普。'
            + ('1818年止（S182 D1 a；R3）：马哈茂德之子卡姆兰刺瞎并杀维齐尔巴拉克扎伊之法特赫汗（1818年），其诸弟夺取喀布尔与坎大哈；马哈茂德退据赫拉特，后者自成一国（赫拉特国），巴拉克扎伊诸萨达尔于喀布尔立阿里沙与阿尤布沙为傀儡（1818—1823年）。伊朗百科以1747—1818年为萨多扎伊时期。名义终止：1842年（赫拉特末代萨多扎伊统治者卡姆兰遇害；1839年由英国复立于喀布尔之沙·舒贾亦于同年被杀）。' if A1 else
               '1818年起（S182 D1 b）在位之沙马哈茂德失喀布尔与坎大哈于巴拉克扎伊诸萨达尔，仅保赫拉特，后者于喀布尔立阿里沙与阿尤布沙为对立之傀儡（1818—1823年）；失都城而保有领土不为中断（§3.3a）。卡姆兰1826年成为赫拉特无可争议之统治者，1842年为其维齐尔亚尔·穆罕默德汗·阿拉科扎伊废黜缢杀，后者以己名统治（内部夺取，v1.11，S176 C076）。'
               + ('1856年止：波斯取赫拉特（1856年10月25日），其后立巴拉克扎伊之苏丹·艾哈迈德汗为主（V1）。名义终止：1863年（多斯特·穆罕默德取赫拉特）。' if A2 else
                  '1863年止：波斯攻取（1856年）后苏丹·艾哈迈德汗统治赫拉特（S182 D2 b），至多斯特·穆罕默德取城（1863年5月27日）止。'))
            + T_A[1] + '马哈茂德·侯赛尼《艾哈迈德沙史》与埃尔芬斯通、福斯特之记述。')
d.set_span(DUR, 1, start=1747, end=1818 if A1 else HER_END, start_precision='', end_precision='', certainty='probable',
           source='enwiki;zhwiki;' + IR_AF + ';' + IR_KAM + ';' + CLIO, drop_phases=True, note_en=DUR_S_EN, note_zh=DUR_S_ZH)

MAI_S1_EN = (TAG[0] + 'the khanate of the Ming Uzbeks at Maimana, the strongest of the four Chahar Wilayat khanates. Starts 1747: the Ming had been governors of Maimana since 1621; on Nadir Shah\'s death Hajji Bi Ming ruled as an independent khan (enwiki; Lee\'s list gives Hajji Bi 1731–1772), accepting Ahmad Shah\'s suzerainty and fighting in his wars (tribute and troops, V2). Sar-i Pul seceded after Ahmad Quli Khan\'s death (1814), the Aimaq tribes of the Murghab broke away by 1845, and Maimana held out against Yar Mohammad of Herat (1847, the siege of 1849–1850) and between Bukhara and Kabul, whose sovereignty over the Chahar Wilayat the Anglo-Russian agreement of 1873 recognised. '
             + ('Ends 1876 (S182 D3 a): Maimana rose against Afghanistan (1875) and was taken and sacked; from March 1876 Kabul appointed governors. The khans restored in 1879–1888 (Muhammad Husain, Dilawar Khan) ruled within Afghanistan\'s borders under the amir, without external action of their own (V3). Nominal end: 1892 (Abdur Rahman annexed the khanate). ' if A3 else
                'Interrupted 1876: after the rising of 1875 Maimana was taken and sacked, and Kabul appointed governors (March 1876 – February 1879, and again May – November 1879).')
             + T_A[0] + 'Lee, The "Ancient Supremacy" (1996), as cited in enwiki, and the accounts of Ferrier and the Afghan Boundary Commission (1885–1888).')
MAI_S1_ZH = (TAG[1] + '迈马纳明格部乌兹别克之汗国，四州诸汗国中最强者。1747年为始：明格部自1621年起任迈马纳总督；纳迪尔沙卒后哈吉·比·明成为独立之汗（英文维基；李氏表作哈吉·比1731—1772年），奉艾哈迈德沙为宗主并随其征战（纳贡与出兵，V2）。艾哈迈德·库里汗卒（1814年）后萨里普勒脱离，穆尔加布之艾马克诸部于1845年前离去，迈马纳抵御赫拉特之亚尔·穆罕默德（1847年，1849—1850年之围）并周旋于布哈拉与喀布尔之间，1873年英俄协定承认后者对四州之主权。'
             + ('1876年止（S182 D3 a）：迈马纳起而反抗阿富汗（1875年），城破遭洗劫；1876年3月起喀布尔委派总督。1879—1888年复立之诸汗（穆罕默德·侯赛因、迪拉瓦尔汗）在阿富汗疆域内奉埃米尔，无自主之对外行动（V3）。名义终止：1892年（阿卜杜拉赫曼兼并汗国）。' if A3 else
                '1876年中断：1875年起事后迈马纳城破遭洗劫，喀布尔委派总督（1876年3月—1879年2月，及1879年5—11月）。')
             + T_A[1] + '李氏《古老的霸权》（1996年，英文维基所引）与费里耶及阿富汗边界委员会（1885—1888年）之记述。')
d.set_span(MAI, 1, start=1747, end=MAI_END, start_precision='', end_precision='', certainty='probable', source='enwiki', drop_phases=True,
           note_en=MAI_S1_EN, note_zh=MAI_S1_ZH)
if not A3:
    d.add_gap(MAI, last_year=1876, resume_year=1880, source='enwiki',
              reason_en='S182 D3 b: Afghan governors at Maimana (1876–1879, with Muhammad Husain\'s three months in 1879) and the civil war of 1879–1880',
              reason_zh='S182 D3 b：阿富汗总督治迈马纳（1876—1879年，其间1879年穆罕默德·侯赛因据位三月）及1879—1880年内战',
              note_en='After a gap (1876–1880: Afghan governors and the civil war between Dilawar Khan and Muhammad Husain Khan), Dilawar Khan won the throne (February 1880); the Ming khans ruled under Abdur Rahman (S182 D3 b), Maimana being under Herat during Ishaq Khan\'s revolt (1888). Ends 1892: Abdur Rahman annexed the khanate. ' + T_A[0] + 'Lee (1996) as cited in enwiki and the reports of the Afghan Boundary Commission.',
              note_zh='经中断（1876—1880年：阿富汗总督及迪拉瓦尔汗与穆罕默德·侯赛因汗之内战）后，迪拉瓦尔汗得位（1880年2月）；明格诸汗在阿卜杜拉赫曼之下统治（S182 D3 b），伊沙克汗叛乱时（1888年）迈马纳归赫拉特。1892年止：阿卜杜拉赫曼兼并汗国。' + T_A[1] + '李氏（1996年，英文维基所引）与阿富汗边界委员会之报告。')

d.set_span(AFG, 1, certainty='probable', source='enwiki;' + IR_DOST + ';' + CLIO,
           note_en=TAG[0] + 'the Barakzai (Mohammadzai) emirate and kingdom. Starts 1826: after the civil war that followed Fath Khan\'s murder (1818), Dost Mohammad Khan defeated his brothers and nephew and took effective control of Kabul (1826; Iranica "Dōst Moḥammad Khan"); he took the title amir (1834) and defeated the Sikhs at Jamrud (1837). Interrupted 1839: the army of the Indus took Kabul (August 1839) and restored Shah Shuja; Dost Mohammad surrendered (1840) and was taken to India.',
           note_zh=TAG[1] + '巴拉克扎伊（穆罕默德扎伊）之埃米尔国与王国。1826年为始：法特赫汗遇害（1818年）后之内战中，多斯特·穆罕默德汗败其诸兄与侄，实际控制喀布尔（1826年；伊朗百科“多斯特·穆罕默德汗”）；其称埃米尔（1834年），于贾姆鲁德败锡克（1837年）。1839年中断：印度河军取喀布尔（1839年8月），复立沙·舒贾；多斯特·穆罕默德投降（1840年）后被送往印度。')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(HOT, [P(1709, 1717, 'Mirwais and Abdul Aziz at Kandahar', '坎大哈之米尔维斯与阿卜杜勒·阿齐兹',
           'Short phase: the founding years at Kandahar before Mahmud\'s war on Persia. From Mirwais\'s revolt (1709): the defeat of Kaikhosro Khan (1711), Mirwais\'s death (1715) and Abdul Aziz\'s rule, until Mahmud killed him (1717).',
           '短阶段：马哈茂德征波斯前坎大哈之建国年代。自米尔维斯起事（1709年）起：败凯霍斯劳汗（1711年），米尔维斯卒（1715年）与阿卜杜勒·阿齐兹之统治，至马哈茂德杀之（1717年）止。'),
         P(1717, 1722, 'Mahmud\'s war on Persia', '马哈茂德征波斯',
           'Short phase: ends at the conquest of the Safavid capital. From Mahmud\'s seizure of power (1717): the defeat of the Abdalis, the capture of Kerman (1720), Gulnabad and the siege of Isfahan, until Shah Sultan Husayn\'s abdication (1722).',
           '短阶段：止于攻取萨非都城。自马哈茂德夺权（1717年）起：败阿卜达里，取克尔曼（1720年），古尔纳巴德之战与围伊斯法罕，至沙·苏丹·侯赛因逊位（1722年）止。'),
         P(1722, 1729, 'The Hotak shahs at Isfahan', '伊斯法罕之霍塔克诸沙',
           'Short phase: the years of rule over Persia. From the fall of Isfahan (1722): the Ottoman and Russian invasions of Persia, Ashraf\'s palace coup (1725) and the treaty of Hamadan (1727), until Nadir\'s victory at Damghan (1729).',
           '短阶段：统治波斯之年代。自伊斯法罕陷落（1722年）起：奥斯曼与俄国入侵波斯，阿什拉夫之宫廷政变（1725年）与哈马丹条约（1727年），至纳迪尔于达姆甘之胜（1729年）止。'),
         P(1729, 1738, 'Hussain at Kandahar', '坎大哈之侯赛因',
           'Short phase: the remnant state after the loss of Persia. From Damghan (1729): Ashraf\'s flight and death (1730), Hussain\'s rule over Kandahar and its raids into Kerman, until Nadir took Kandahar (1738).',
           '短阶段：失波斯后之残余国家。自达姆甘（1729年）起：阿什拉夫出逃与身死（1730年），侯赛因统治坎大哈并袭掠克尔曼，至纳迪尔取坎大哈（1738年）止。')],
   src='enwiki;zhwiki')
DUR_PH = [P(1747, 1772, 'Ahmad Shah', '艾哈迈德沙',
            'From Ahmad Shah\'s election (1747): the conquest of Kabul, Peshawar, Kashmir and Khorasan, eight invasions of India, the sack of Delhi (1757) and Panipat (1761), the wars with the Sikhs, until his death (1772).',
            '自艾哈迈德沙被推立（1747年）起：征服喀布尔、白沙瓦、克什米尔与呼罗珊，八次入侵印度，洗劫德里（1757年）与帕尼帕特之战（1761年），与锡克交战，至其卒（1772年）止。'),
          P(1772, 1793, 'Timur Shah', '帖木儿沙',
            'From Timur Shah\'s accession (1772): the move of the capital to Kabul (1776), the loss of the eastern Punjab to the Sikhs, the defence of Multan and Kashmir, until his death (1793).',
            '自帖木儿沙即位（1772年）起：迁都喀布尔（1776年），失旁遮普东部于锡克，保木尔坦与克什米尔，至其卒（1793年）止。'),
          P(1793, 1818, 'The wars of Timur\'s sons', '帖木儿诸子之战',
            'From Timur Shah\'s death (1793): Zaman Shah\'s reign and blinding (1801), the alternating reigns of Mahmud and Shuja, Nimla (1809), the loss of Kashmir and Multan to the Sikhs, until Fath Khan\'s murder (1818).',
            '自帖木儿沙卒（1793年）起：扎曼沙之统治与被刺瞎（1801年），马哈茂德与舒贾交替在位，尼姆拉之战（1809年），失克什米尔与木尔坦于锡克，至法特赫汗遇害（1818年）止。')]
if not A1:
    DUR_PH += [P(1818, 1842, 'The Sadozai shahs at Herat', '赫拉特之萨多扎伊诸沙',
                 'From the withdrawal to Herat (1818): Mahmud and Kamran, the Barakzai figureheads at Kabul (to 1823), Yar Mohammad\'s vizierate (from 1829), the Qajar siege (1837–1838), until Kamran\'s murder (1842).',
                 '自退据赫拉特（1818年）起：马哈茂德与卡姆兰，巴拉克扎伊于喀布尔所立之傀儡（至1823年），亚尔·穆罕默德任维齐尔（1829年起），卡扎尔围城（1837—1838年），至卡姆兰遇害（1842年）止。'),
               P(1842, 1851, 'Yar Mohammad Khan', '亚尔·穆罕默德汗',
                 'Short phase: the change of ruling house is a mandatory boundary. From Kamran\'s murder (1842): the conquest of the Aimaq lands, the campaigns against the Chahar Wilayat (1847, 1849–1850), until Yar Mohammad\'s death (1851).',
                 '短阶段：统治家族更替为必要界线。自卡姆兰遇害（1842年）起：征服艾马克诸地，征四州（1847年、1849—1850年），至亚尔·穆罕默德卒（1851年）止。')]
    DUR_PH += ([P(1851, 1856, 'Sa\'id Mohammad and the Persian war', '赛义德·穆罕默德与波斯战争',
                  'Short phase: the final years. From Yar Mohammad\'s death (1851): Sa\'id Mohammad, the Sadozai Mohammad Yusuf (1855), the Persian siege, until the fall of Herat (1856).',
                  '短阶段：末年。自亚尔·穆罕默德卒（1851年）起：赛义德·穆罕默德，萨多扎伊之穆罕默德·优素福（1855年），波斯围城，至赫拉特陷落（1856年）止。')] if A2 else
               [P(1851, 1857, 'Sa\'id Mohammad and the Persian war', '赛义德·穆罕默德与波斯战争',
                  'Short phase: ends at the Persian evacuation. From Yar Mohammad\'s death (1851): Sa\'id Mohammad, Mohammad Yusuf (1855), the Persian siege and capture (1856), until the Treaty of Paris (1857).',
                  '短阶段：止于波斯撤离。自亚尔·穆罕默德卒（1851年）起：赛义德·穆罕默德，穆罕默德·优素福（1855年），波斯围城与攻取（1856年），至《巴黎条约》（1857年）止。'),
                P(1857, 1863, 'Sultan Ahmad Khan', '苏丹·艾哈迈德汗',
                  'Short phase: the change of ruling house is a mandatory boundary. From Sultan Ahmad Khan\'s installation (1857) until Dost Mohammad took Herat (1863).',
                  '短阶段：统治家族更替为必要界线。自苏丹·艾哈迈德汗就位（1857年）至多斯特·穆罕默德取赫拉特（1863年）止。')])
rp(DUR, DUR_PH, src='enwiki;' + IR_AF)
MAI_PH = [P(1747, 1795, 'Hajji Bi and Jan Khan', '哈吉·比与詹汗',
            'From Hajji Bi\'s independence (1747): the khanate under Durrani suzerainty, Hajji Bi\'s service in Ahmad Shah\'s wars and Jan Khan\'s reign, until Jan Khan\'s death (1795).',
            '自哈吉·比独立（1747年）起：杜兰尼宗主下之汗国，哈吉·比随艾哈迈德沙征战与詹汗之统治，至詹汗卒（1795年）止。'),
          P(1795, 1845, 'Muhammad Rahim to Mizrab Khan', '穆罕默德·拉希姆至米兹拉布汗',
            'From Muhammad Rahim\'s accession (1795): Ahmad Quli Khan, the secession of Sar-i Pul (1814), the Persian regency (1830), Mizrab Khan\'s wars in the Chahar Wilayat, until his death (1845).',
            '自穆罕默德·拉希姆即位（1795年）起：艾哈迈德·库里汗，萨里普勒脱离（1814年），波斯摄政（1830年），米兹拉布汗于四州之战，至其卒（1845年）止。'),
          P(1845, 1876, 'Hukumat Khan and Muhammad Husain Khan', '胡库马特汗与穆罕默德·侯赛因汗',
            'From Mizrab Khan\'s death (1845): the rivalry of Hukumat Khan and Sher Muhammad Khan, Yar Mohammad\'s invasions (1847, 1849–1850), Muhammad Husain Khan (from 1862), the rising against Afghanistan, until the Afghan conquest (1876).',
            '自米兹拉布汗卒（1845年）起：胡库马特汗与希尔·穆罕默德汗之争，亚尔·穆罕默德之入侵（1847年、1849—1850年），穆罕默德·侯赛因汗（1862年起），反阿富汗之起事，至阿富汗征服（1876年）止。')]
if not A3:
    MAI_PH.append(P(1880, 1892, 'Dilawar Khan and the last khans', '迪拉瓦尔汗与末代诸汗',
                    'From Dilawar Khan\'s victory (1880): the khanate under Abdur Rahman, Muhammad Husain Khan\'s return (1884), Ishaq Khan\'s revolt (1888), until the annexation (1892).',
                    '自迪拉瓦尔汗得胜（1880年）起：阿卜杜拉赫曼治下之汗国，穆罕默德·侯赛因汗复位（1884年），伊沙克汗之叛（1888年），至兼并（1892年）止。'))
rp(MAI, MAI_PH, src='enwiki')
rp(AFG, [P(1826, 1839, 'Dost Mohammad at Kabul', '喀布尔之多斯特·穆罕默德',
           'From Dost Mohammad\'s seizure of Kabul (1826): the title amir (1834), Jamrud (1837), the British and Persian missions, until the British invasion (1839).',
           '自多斯特·穆罕默德据喀布尔（1826年）起：称埃米尔（1834年），贾姆鲁德之战（1837年），英国与波斯使团，至英国入侵（1839年）止。'),
         P(1842, 1863, 'Dost Mohammad\'s reunification', '多斯特·穆罕默德之重新统一',
           'From the British withdrawal (1842): Akbar Khan and Dost Mohammad\'s return (1843), the conquest of Balkh (1849–1850), the treaties with Britain (1855, 1857), Kandahar (1856), Kunduz (1859), until Herat fell (1863).',
           '自英军撤离（1842年）起：阿克巴尔汗与多斯特·穆罕默德复位（1843年），征服巴尔赫（1849—1850年），与英国订约（1855年、1857年），坎大哈（1856年），昆都士（1859年），至赫拉特陷落（1863年）止。'),
         P(1863, 1879, 'Sher Ali Khan', '希尔·阿里汗',
           'From Dost Mohammad\'s death (1863): the civil war of Sher Ali, Afzal and Azam (1863–1868), Sher Ali\'s army and administrative reforms, the annexation of Badakhshan (1873) and Maimana (1876), the Second Anglo-Afghan War, until the Treaty of Gandamak (1879).',
           '自多斯特·穆罕默德卒（1863年）起：希尔·阿里、阿夫扎尔与阿扎姆之内战（1863—1868年），希尔·阿里之军政改革，兼并巴达赫尚（1873年）与迈马纳（1876年），第二次英阿战争，至《甘达马克条约》（1879年）止。'),
         P(1919, 1929, 'Amanullah Khan', '阿曼努拉汗',
           'From independence (1919): the Treaty of Rawalpindi, the constitution of 1923, the title king (1926), the reforms after Amanullah\'s European tour (1928), the rebellion, until his abdication (January 1929).',
           '自独立（1919年）起：《拉瓦尔品第条约》，1923年宪法，称国王（1926年），阿曼努拉欧洲之行后之改革（1928年），叛乱，至其退位（1929年1月）止。'),
         P(1929, 1929, 'The Saqqawist months', '萨卡维时期',
           'Short phase: a usurper\'s months in the capital (S176 C081, v1.11). From Inayatullah\'s three-day reign and Habibullah Kalakani\'s capture of Kabul (17 January 1929) until Nadir Khan took Kabul (13 October 1929).',
           '短阶段：篡位者据都城数月（S176 C081，v1.11）。自伊纳亚图拉三日之治与哈比布拉·卡拉卡尼取喀布尔（1929年1月17日）至纳迪尔汗取喀布尔（1929年10月13日）止。'),
         P(1929, 1933, 'Nadir Shah', '纳迪尔沙',
           'Short phase: Nadir Shah\'s reign, ended by his assassination. From his capture of Kabul and accession (1929): the restoration of order, the constitution of 1931 and the reversal of Amanullah\'s reforms, until his assassination (1933).',
           '短阶段：纳迪尔沙之统治，止于其遇刺。自其取喀布尔与即位（1929年）起：恢复秩序，1931年宪法与废止阿曼努拉之改革，至其遇刺（1933年）止。'),
         P(1933, 1964, 'Zahir Shah under his uncles and Daoud', '叔父与达乌德辅政下之查希尔沙',
           'From Zahir Shah\'s accession (1933): the premierships of his uncles Mohammad Hashim Khan (to 1946) and Shah Mahmud Khan (the liberal parliament, 1949–1952), neutrality in the Second World War, the Pashtunistan dispute and Daoud\'s Soviet-aided development plans (1953–1963), until the constitution of 1964.',
           '自查希尔沙即位（1933年）起：其叔父穆罕默德·哈希姆汗（至1946年）与沙·马哈茂德汗（自由派议会，1949—1952年）相继任首相，二战中立，普什图尼斯坦争端与达乌德借苏援之发展计划（1953—1963年），至1964年宪法止。'),
         P(1964, 1973, 'The constitutional decade', '宪政十年',
           'Short phase: ends with the monarchy. From the constitution of 1964 (the "New Democracy"): elected parliaments (1965, 1969) and five prime ministers, the drought and famine of 1971–1972, until Daoud\'s coup (1973).',
           '短阶段：止于君主制终结。自1964年宪法（“新民主”）起：选举产生之议会（1965年、1969年）与五任首相，1971—1972年旱灾与饥荒，至达乌德政变（1973年）止。')],
   src='enwiki;' + IR_DOST)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; zhwiki tables; ruwiki; Iranica and archontology where readable)
B6 = [HOT, DUR, MAI, AFG]
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in B6}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting=False):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else ('unknown' if s != '' else ''),
             is_acting='true' if acting else 'false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
EMIR, SHAH, KHAN, KING, PM, SULTAN, BEG, MIR, WAZIR, SARDAR, SHZDA, ATALIQ, BIY = (
    'title.emir', 'title.shah', 'title.khan', 'title.king', 'title.prime_minister_shouxiang', 'title.sultan', 'title.beg',
    'title.mir_pamir', 'title.wazir', 'title.sardar', 'title.shahzada', 'title.ataliq', 'title.biy')

# --- Hotak dynasty (enwiki "Hotak dynasty" list; zhwiki "漢達基王朝"; enwiki "List of heads of state of Afghanistan")
LH = ('enwiki "Hotak dynasty" (rulers), "List of heads of state of Afghanistan"; zhwiki "漢達基王朝"', '英文维基“霍塔克王朝”（君主）、“阿富汗国家元首列表”；中文维基“汉达基王朝”')
SH = 'enwiki;zhwiki'
R(HOT, 'R016196', 'Mirwais Hotak', '米尔维斯·霍塔克', 1709, 1715, EMIR, lst=LH, src=SH, x_en='kalantar of Kandahar; killed Gurgin Khan, 21 April 1709; styled vakil and "national leader" (woles mashar), he refused a royal title; died November 1715', x_zh='坎大哈卡兰塔尔；1709年4月21日杀古尔金汗；称瓦基勒与“民族领袖”，拒受王号；1715年11月卒')
R(HOT, 'R016197', 'Abdul Aziz Hotak', '阿卜杜勒·阿齐兹·霍塔克', 1715, 1717, EMIR, lst=LH, src=SH, x_en='brother of Mirwais; killed by his nephew Mahmud after about eighteen months', x_zh='米尔维斯之弟；约十八个月后为其侄马哈茂德所杀')
R(HOT, 'R016198', 'Mahmud Hotak', '马哈茂德·霍塔克', 1717, 1725, SHAH, lst=LH, src=SH, x_en='son of Mirwais; emir of Kandahar, shah of Persia from Sultan Husayn\'s abdication (23 October 1722); died 22 April 1725', x_zh='米尔维斯之子；坎大哈埃米尔，苏丹·侯赛因逊位（1722年10月23日）起为波斯之沙；1725年4月22日卒')
R(HOT, 'R016199', 'Ashraf Hotak', '阿什拉夫·霍塔克', 1725, 1729, SHAH, lst=LH, src=SH, x_en='nephew of Mirwais (son of Abdul Aziz); shah at Isfahan after a palace coup; defeated at Damghan (October 1729), killed 1730 (the heads-of-state list ends his reign 1730)', x_zh='米尔维斯之侄（阿卜杜勒·阿齐兹之子）；宫廷政变后为伊斯法罕之沙；1729年10月败于达姆甘，1730年被杀（国家元首列表作1730年止）')
R(HOT, 'R016200', 'Hussain Hotak', '侯赛因·霍塔克', 1729, 1738, EMIR, lst=LH, src=SH, x_en='son of Mirwais; ruler of Kandahar, deposed by Nadir Shah at the fall of Kandahar (24 March 1738); the legacy row began in 1725, when he held Kandahar under his brother and Ashraf', x_zh='米尔维斯之子；坎大哈之主，坎大哈陷落（1738年3月24日）时为纳迪尔沙所废；旧数据自1725年起计，时其于其兄及阿什拉夫之下据坎大哈')

# --- Durrani Empire (enwiki "Durrani Empire" and "List of heads of state of Afghanistan"; zhwiki "杜兰尼帝国"; Iranica; archontology)
LD = ('enwiki "Durrani Empire" (rulers), "List of heads of state of Afghanistan"; zhwiki "杜兰尼帝国"; archontology', '英文维基“杜兰尼帝国”（君主）、“阿富汗国家元首列表”；中文维基“杜兰尼帝国”；archontology')
SD = 'enwiki;zhwiki;' + ARCH
R(DUR, 'R016396', 'Ahmad Shah Durrani', '艾哈迈德沙·杜兰尼', 1747, 1772, SHAH, lst=LD, src=SD + ';' + IR_AF, x_en='son of Muhammad Zaman Khan Abdali; chosen king near Kandahar (October 1747; enwiki lists June–July 1747); died 1772 (16 October in the enwiki Durrani table, 4 June in the heads-of-state list)', x_zh='穆罕默德·扎曼汗·阿卜达里之子；1747年10月于坎大哈附近被推为王（英文维基列为1747年6—7月）；1772年卒（英文维基杜兰尼表作10月16日，国家元首列表作6月4日）')
R(DUR, '', 'Sulaiman Mirza', '苏莱曼·米尔扎', 1772, 1772, SHAH, 'rival_claimant', lst=('enwiki "Durrani Empire" (rulers)', '英文维基“杜兰尼帝国”（君主）'), x_en='son of Ahmad Shah, proclaimed at Kandahar by the vizier Shah Wali Khan (October–November 1772); submitted to Timur Shah', x_zh='艾哈迈德沙之子，维齐尔沙·瓦利汗于坎大哈拥立（1772年10—11月）；降于帖木儿沙', cert='disputed')
R(DUR, 'R016397', 'Timur Shah Durrani', '帖木儿沙·杜兰尼', 1772, 1793, SHAH, lst=LD, src=SD + ';' + IR_AF, x_en='son of Ahmad Shah; moved the capital to Kabul (1776); died 18 or 20 May 1793 (Iranica 18 May)', x_zh='艾哈迈德沙之子；迁都喀布尔（1776年）；1793年5月18日或20日卒（伊朗百科作5月18日）')
R(DUR, '', 'Humayun Mirza', '胡马雍·米尔扎', 1793, 1795, SHAH, 'rival_claimant', lst=('enwiki "Durrani Empire" (rulers); archontology', '英文维基“杜兰尼帝国”（君主）；archontology'), src='enwiki;' + ARCH, x_en='son of Timur Shah, governor of Kandahar; proclaimed himself shah against Zaman Shah (1793–1795), blinded', x_zh='帖木儿沙之子，坎大哈总督；与扎曼沙争位自称沙（1793—1795年），被刺瞎', cert='disputed')
R(DUR, 'R016398', 'Zaman Shah Durrani', '扎曼沙·杜兰尼', 1793, 1801, SHAH, lst=LD, src=SD, x_en='son of Timur Shah; crowned 23 May 1793; deposed and blinded by Mahmud, 25 July 1801 (zhwiki 1800)', x_zh='帖木儿沙之子；1793年5月23日加冕；1801年7月25日为马哈茂德所废并刺瞎（中文维基作1800年）')
R(DUR, 'R016399', 'Mahmud Shah Durrani', '马哈茂德沙·杜兰尼', 1801, 1803, SHAH, lst=LD, src=SD, x_en='first reign; son of Timur Shah; deposed by Shuja, 13 July 1803', x_zh='首次在位；帖木儿沙之子；1803年7月13日为舒贾所废')
R(DUR, 'R016400', 'Shuja Shah Durrani', '舒贾沙·杜兰尼', 1803, 1809, SHAH, lst=LD, src=SD, x_en='first reign; son of Timur Shah; defeated by Mahmud at Nimla and deposed, 3 May 1809', x_zh='首次在位；帖木儿沙之子；于尼姆拉败于马哈茂德而被废，1809年5月3日')
R(DUR, 'R016401', 'Mahmud Shah Durrani', '马哈茂德沙·杜兰尼', 1809, 1818 if A1 else 1826, SHAH, lst=LD, src=SD + ';' + IR_KAM,
  x_en='second reign; Fath Khan Barakzai his vizier; ' + ('expelled from Kabul and Kandahar after Fath Khan\'s murder (1818), ruled on at Herat (Herat State, D1 a); died 18 April 1829' if A1 else 'from 1818 at Herat only (D1 b); Kamran undisputed ruler from 1826 (Iranica); died 18 April 1829'),
  x_zh='第二次在位；以巴拉克扎伊之法特赫汗为维齐尔；' + ('法特赫汗遇害（1818年）后被逐出喀布尔与坎大哈，续统治赫拉特（赫拉特国，D1 a）；1829年4月18日卒' if A1 else '1818年起仅保赫拉特（D1 b）；1826年起卡姆兰为无可争议之统治者（伊朗百科）；1829年4月18日卒'))
R(DUR, 'R016402', 'Ali Shah Durrani', '阿里沙·杜兰尼', 1818, 1818 if A1 else 1819, SHAH, 'rival_claimant', lst=LD, src=SD, x_en='son of Timur Shah; set up at Kabul by the Barakzai sardars as their figurehead (September–December 1818; zhwiki and the heads-of-state list to 1819); strangled by his brothers', x_zh='帖木儿沙之子；巴拉克扎伊诸萨达尔立于喀布尔之傀儡（1818年9—12月；中文维基与国家元首列表作至1819年）；为其兄弟缢杀', cert='disputed')
if A1:
    DROP('R016403', 'S182 D1 a: Ayub Shah (1819–1823), the Barakzai sardars\' figurehead at Kabul, reigned after the Durrani Empire\'s end (1818); named in the span note (nominal years)')
else:
    R(DUR, 'R016403', 'Ayub Shah Durrani', '阿尤布沙·杜兰尼', 1819, 1823, SHAH, 'rival_claimant', lst=LD, src=SD, x_en='son of Timur Shah; the Barakzai sardars\' figurehead at Kabul under Muhammad Azim Khan; deposed by Sultan Mohammad Khan (1823)', x_zh='帖木儿沙之子；穆罕默德·阿齐姆汗治下巴拉克扎伊诸萨达尔于喀布尔之傀儡；1823年为苏丹·穆罕默德汗所废', cert='disputed')
for rid, nm in (('R016404', 'Shah Shuja (1839–1842)'), ('R016405', 'Fateh Jang (1842)'), ('R016406', 'Shahpur Shah (1842)')):
    DROP(rid, f'S182: {nm} reigned at Kabul under the British occupation of 1839–1842 or in its aftermath (Shah Shuja restored by the army of the Indus: an occupation, I2; administration row "British occupation of Afghanistan"); outside the Durrani spans')
# Kamran and the later rulers of Herat (Herat State under D1 a; phases of the Durrani Empire under D1 b)
HP = HER if A1 else DUR
LHR = ('enwiki "Herat State" (rulers); Iranica "Kāmrān b. Shah Maḥmud"; archontology (Herat)', '英文维基“赫拉特国”（君主）；伊朗百科“卡姆兰·本·沙·马哈茂德”；archontology（赫拉特）')
SHR = 'enwiki;' + IR_KAM + ';' + ARCH
if A1:
    d.move_rulers(['R023529'], HER, reason='S182 D1 a: Kamran ruled Herat State', source=W)
    R(HER, '', 'Mahmud Shah Durrani', '马哈茂德沙·杜兰尼', 1818, 1826, SHAH, lst=LHR, src=SHR, x_en='the deposed Durrani shah at Herat from late 1818; contested by his son Kamran, who prevailed in 1826 (Iranica; enwiki "Herat State": the real ruler was Kamran); died 18 April 1829', x_zh='1818年末起居赫拉特之被废杜兰尼沙；其子卡姆兰与之相争，1826年胜出（伊朗百科；英文维基“赫拉特国”：实际统治者为卡姆兰）；1829年4月18日卒')
R(HP, 'R023529', 'Kamran Shah Durrani', '卡姆兰沙·杜兰尼', 1826, 1842, SHAH, lst=LHR, src=SHR, x_en='son of Mahmud Shah; undisputed ruler of Herat from 1826 (Iranica r. 1826–42; enwiki and archontology from 1829); held Herat against the Qajar siege (1837–1838); deposed and strangled by his vizier Yar Mohammad (March 1842)', x_zh='马哈茂德沙之子；1826年起为赫拉特无可争议之统治者（伊朗百科在位1826—1842年；英文维基与archontology自1829年）；于卡扎尔围城（1837—1838年）中守住赫拉特；1842年3月为维齐尔亚尔·穆罕默德所废并缢杀')
R(HP, '', 'Yar Mohammad Khan Alakozai', '亚尔·穆罕默德汗·阿拉科扎伊', 1829, 1842, WAZIR, 'effective_ruler', lst=LHR, src=SHR, x_en='vizier of Herat from 1829 and de facto ruler beside Kamran (enwiki "Herat State")', x_zh='1829年起为赫拉特维齐尔，与卡姆兰并立之实际统治者（英文维基“赫拉特国”）')
R(HP, '', 'Yar Mohammad Khan Alakozai', '亚尔·穆罕默德汗·阿拉科扎伊', 1842, 1851, WAZIR, 'head_of_state', lst=LHR, src=SHR, alt_en='Zahir al-Dawla', alt_zh='扎希尔·达乌拉', x_en='ruled Herat in his own name after deposing Kamran (March 1842), without a shah enthroned; conquered the Aimaq lands and invaded the Chahar Wilayat; received the title Zahir al-Dawla from Nasir al-Din Shah; died 11 June 1851', x_zh='废卡姆兰（1842年3月）后以己名统治赫拉特，未立沙；征服艾马克诸地，侵四州；获纳赛尔丁沙赐号扎希尔·达乌拉；1851年6月11日卒')
R(HP, '', 'Sa\'id Mohammad Khan Alakozai', '赛义德·穆罕默德汗·阿拉科扎伊', 1851, 1855, WAZIR, 'head_of_state', lst=LHR, src=SHR, x_en='son of Yar Mohammad; ruled from 23 June 1851; deposed by Mohammad Yusuf, 15 September 1855', x_zh='亚尔·穆罕默德之子；1851年6月23日起统治；1855年9月15日为穆罕默德·优素福所废')
R(HP, '', 'Mohammad Yusuf Sadozai', '穆罕默德·优素福·萨多扎伊', 1855, 1856, SHZDA, lst=LHR, src=SHR, x_en='son of Malik Qasim, a Sadozai prince; called in Persian help; handed over to the Persians by his vizier, 28 April 1856, and killed', x_zh='萨多扎伊王子马利克·卡西姆之子；引波斯为援；1856年4月28日为其维齐尔交与波斯人，被杀')
R(HP, '', '\'Isa Khan Bardurrani', '伊萨汗·巴尔杜兰尼', 1856, 1856, WAZIR, 'effective_ruler', lst=LHR, src=SHR, x_en='vizier; deposed Mohammad Yusuf by agreement with the Persians, who went on with the siege until Herat fell (25 October 1856)', x_zh='维齐尔；与波斯人约定废穆罕默德·优素福，波斯人续围至赫拉特陷落（1856年10月25日）')
if not A2:
    R(HP, '', 'Sultan Ahmad Khan', '苏丹·艾哈迈德汗', 1857, 1863, SARDAR, lst=LHR, src=SHR, x_en='Barakzai, nephew and son-in-law of Dost Mohammad; placed on the throne of Herat by Persia (1857), minted coins in the Shah\'s name; died 6 March 1863 (D2 b)', x_zh='巴拉克扎伊人，多斯特·穆罕默德之侄兼婿；1857年由波斯立为赫拉特之主，以沙之名铸币；1863年3月6日卒（D2 b）')
    R(HP, '', 'Shah Nawaz Khan', '沙·纳瓦兹汗', 1863, 1863, SARDAR, lst=LHR, src=SHR, x_en='son of Sultan Ahmad Khan; ruled from 6 March 1863 until Herat fell to Dost Mohammad (27 May 1863)', x_zh='苏丹·艾哈迈德汗之子；1863年3月6日起统治，至赫拉特陷于多斯特·穆罕默德（1863年5月27日）止')

# --- Maimana Khanate (enwiki "Maimana Khanate", the list after J. L. Lee)
LM = ('enwiki "Maimana Khanate" (rulers after Lee, The "Ancient Supremacy", 1996)', '英文维基“迈马纳汗国”（据李氏《古老的霸权》1996年之君主表）')
R(MAI, 'R016407', 'Hajji Bi Ming', '哈吉·比·明', 1747, 1772, KHAN, lst=LM, x_en='first independent ruler (enwiki); Lee\'s list dates him 1731–1772, when the Ming were governors under Nadir', x_zh='首位独立之统治者（英文维基）；李氏表系于1731—1772年，时明格部为纳迪尔治下之总督')
R(MAI, '', 'Jan Khan', '詹汗', 1772, 1795, KHAN, lst=LM, x_en='briefly succeeded (1795) by his eldest son, not named', x_zh='1795年其长子短暂继位，名不详')
R(MAI, '', 'Muhammad Rahim Khan', '穆罕默德·拉希姆汗', 1795, 1804, KHAN, lst=LM)
R(MAI, 'R016408', 'Ahmad Quli Khan', '艾哈迈德·库里汗', 1804, 1814, KHAN, lst=LM, alt_en='Ataliq Ahmad Quli Khan', alt_zh='阿塔利克艾哈迈德·库里汗', x_en='"Ahmad Khan" in the legacy row; Sar-i Pul seceded after his death (1814)', x_zh='旧数据作“艾哈迈德汗”；其卒（1814年）后萨里普勒脱离')
R(MAI, '', 'Ali Yar Khan', '阿里·亚尔汗', 1814, 1830, KHAN, lst=LM, x_en='followed (1830) by an unnamed Persian regent who was deposed', x_zh='1830年继之以一名不详之波斯摄政，后被废')
R(MAI, '', 'Abd al-Mu\'min Khan', '阿卜杜勒·穆明汗', 1830, 1831, KHAN, lst=LM)
R(MAI, 'R016409', 'Mizrab Khan', '米兹拉布汗', 1831, 1845, KHAN, lst=LM, x_en='fought the war of 1844 in the Chahar Wilayat; poisoned by one of his wives (early 1845)', x_zh='于四州打1844年之战；1845年初为其一妻所毒杀')
R(MAI, '', 'Hukumat Khan', '胡库马特汗', 1845, 1862, KHAN, lst=LM, x_en='son of Mizrab Khan; shared power with his brother Sher Muhammad Khan to 1848; held Maimana against Yar Mohammad\'s siege (1849–1850)', x_zh='米兹拉布汗之子；至1848年与其弟希尔·穆罕默德汗分权；抵御亚尔·穆罕默德之围（1849—1850年）')
R(MAI, '', 'Sher Muhammad Khan', '希尔·穆罕默德汗', 1845, 1848, KHAN, lst=LM, x_en='son of Mizrab Khan, co-ruler with Hukumat Khan; given Maimana by Yar Mohammad\'s settlement (1845)', x_zh='米兹拉布汗之子，与胡库马特汗共治；亚尔·穆罕默德之调停使其得迈马纳（1845年）', cert='disputed')
R(MAI, 'R016411', 'Muhammad Husain Khan', '穆罕默德·侯赛因汗', 1862, 1876, KHAN, lst=LM, x_en='son of Mizrab Khan; ruled until the Afghan annexation (March 1876); restored February–May 1879 and 1884–1888 (the legacy row had 1884–1888)', x_zh='米兹拉布汗之子；统治至阿富汗兼并（1876年3月）；1879年2—5月及1884—1888年复位（旧数据作1884—1888年）')
if A3:
    DROP('R016410', 'S182 D3 a: Dilawar Khan (1880–1884) ruled under the Afghan amir after the khanate\'s end (1876); named in the span note')
else:
    R(MAI, 'R016410', 'Dilawar Khan', '迪拉瓦尔汗', 1880, 1884, KHAN, lst=LM, x_en='won the civil war of 1879–1880; ruled February 1880 – 21 May 1884 (D3 b)', x_zh='于1879—1880年内战中胜出；1880年2月—1884年5月21日在位（D3 b）')
    R(MAI, '', 'Muhammad Husain Khan', '穆罕默德·侯赛因汗', 1884, 1888, KHAN, lst=LM, x_en='second reign from 21 May 1884; Maimana under Herat during Ishaq Khan\'s revolt (1888) (D3 b)', x_zh='1884年5月21日起第二次在位；伊沙克汗叛乱时（1888年）迈马纳归赫拉特（D3 b）')
    R(MAI, '', 'Muhammad Sharif Khan', '穆罕默德·谢里夫汗', 1889, 1892, KHAN, lst=LM, x_en='the last khan, until the annexation (1892) (D3 b)', x_zh='末代之汗，至兼并（1892年）（D3 b）')

# --- Afghanistan (enwiki "List of heads of state of Afghanistan", "Prime Minister of Afghanistan"; zhwiki "阿富汗酋长国"; Iranica)
LA = ('enwiki "List of heads of state of Afghanistan"; zhwiki "阿富汗酋长国"', '英文维基“阿富汗国家元首列表”；中文维基“阿富汗酋长国”')
SA = 'enwiki;zhwiki'
LP = ('enwiki "Prime Minister of Afghanistan" (list)', '英文维基“阿富汗首相”（列表）')
R(AFG, 'R017322', 'Dost Mohammad Khan', '多斯特·穆罕默德汗', 1826, 1839, EMIR, lst=LA, src=SA + ';' + IR_DOST, x_en='first reign; son of Payenda Khan; took Kabul in the summer of 1826 (Iranica), styled amir from 1834; deposed by the British invasion (6 August 1839)', x_zh='首次在位；帕因达汗之子；1826年夏取喀布尔（伊朗百科），1834年起称埃米尔；1839年8月6日因英国入侵被废')
R(AFG, 'R023530', 'Wazir Akbar Khan', '瓦齐尔·阿克巴尔汗', 1842, 1843, SARDAR, 'effective_ruler', lst=LA, src=SA, x_en='son of Dost Mohammad; led the rising against the British and held Kabul from May 1842 until his father\'s return (1843)', x_zh='多斯特·穆罕默德之子；领导反英起义，1842年5月起据喀布尔至其父归来（1843年）')
R(AFG, 'R017323', 'Dost Mohammad Khan', '多斯特·穆罕默德汗', 1843, 1863, EMIR, lst=LA, src=SA + ';' + IR_DOST, x_en='second reign; reunited Balkh (1849–1850), Kandahar (1856), Kunduz (1859) and Herat (1863); died 9 June 1863', x_zh='第二次在位；重新统一巴尔赫（1849—1850年）、坎大哈（1856年）、昆都士（1859年）与赫拉特（1863年）；1863年6月9日卒')
R(AFG, 'R017324', 'Sher Ali Khan', '希尔·阿里汗', 1863, 1866, EMIR, lst=LA, src=SA + ';' + IR_DOST, x_en='first reign; son of Dost Mohammad; driven from Kabul (May 1866; Iranica 1863–65)', x_zh='首次在位；多斯特·穆罕默德之子；1866年5月被逐出喀布尔（伊朗百科作1863—1865年）')
R(AFG, 'R017325', 'Mohammad Afzal Khan', '穆罕默德·阿夫扎尔汗', 1866, 1867, EMIR, lst=LA, src=SA + ';' + IR_DOST, x_en='son of Dost Mohammad; died 7 October 1867', x_zh='多斯特·穆罕默德之子；1867年10月7日卒')
R(AFG, 'R017326', 'Mohammad Azam Khan', '穆罕默德·阿扎姆汗', 1867, 1868, EMIR, lst=LA, src=SA + ';' + IR_DOST, x_en='son of Dost Mohammad; expelled by Sher Ali (August 1868)', x_zh='多斯特·穆罕默德之子；1868年8月为希尔·阿里所逐')
R(AFG, 'R017327', 'Sher Ali Khan', '希尔·阿里汗', 1868, 1879, EMIR, lst=LA, src=SA + ';' + IR_DOST, x_en='second reign from 9 September 1868; fled before the British invasion and died at Mazar-i Sharif, 21 February 1879', x_zh='1868年9月9日起第二次在位；英国入侵前出走，1879年2月21日卒于马扎里沙里夫')
R(AFG, 'R017328', 'Mohammad Yaqub Khan', '穆罕默德·亚库布汗', 1879, 1879, EMIR, lst=LA, src=SA, x_en='son of Sher Ali; signed the Treaty of Gandamak (26 May 1879), which ends the span; deposed during the British occupation (12 October 1879)', x_zh='希尔·阿里之子；签订《甘达马克条约》（1879年5月26日，本段止于此）；英国占领期间被废（1879年10月12日）')
R(AFG, 'R017332', 'Amanullah Khan', '阿曼努拉汗', 1919, 1926, EMIR, lst=LA, src=SA, x_en='son of Habibullah Khan; amir from 28 February 1919 (after his uncle Nasrullah\'s eight days, before independence); won independence by the Treaty of Rawalpindi (8 August 1919)', x_zh='哈比布拉汗之子；1919年2月28日起为埃米尔（继其叔纳斯鲁拉之八日，在独立之前）；以《拉瓦尔品第条约》（1919年8月8日）获独立')
R(AFG, 'R020299', 'Amanullah Khan', '阿曼努拉汗', 1926, 1929, KING, lst=LA, src=SA, x_en='took the title king (padshah) on 9 June 1926; abdicated 14 January 1929', x_zh='1926年6月9日改称国王（帕迪沙）；1929年1月14日退位')
R(AFG, '', 'Inayatullah Khan', '伊纳亚图拉汗', 1929, 1929, KING, lst=LA, src=SA, x_en='elder brother of Amanullah; king for three days (14–17 January 1929) before surrendering Kabul to Habibullah Kalakani', x_zh='阿曼努拉之兄；为王三日（1929年1月14—17日），后将喀布尔交与哈比布拉·卡拉卡尼')
R(AFG, 'R020301', 'Habibullah Kalakani', '哈比布拉·卡拉卡尼', 1929, 1929, EMIR, 'effective_ruler', lst=LA, src=SA, alt_en='Bacha-ye Saqao', alt_zh='巴恰·萨考', x_en='the Saqqawist leader; held Kabul from 17 January 1929 and styled himself amir (and king) until Nadir Khan took Kabul (13 October 1929); executed 3 November 1929; a usurper\'s months in the capital, a phase (S176 C081, v1.11), hence effective ruler', x_zh='萨卡维首领；1929年1月17日起据喀布尔，自称埃米尔（及国王），至纳迪尔汗取喀布尔（1929年10月13日）止；1929年11月3日被处决；篡位者据都城数月，为一阶段（S176 C081，v1.11），故作实际统治者')
R(AFG, '', 'Ali Ahmad Khan', '阿里·艾哈迈德汗', 1929, 1929, KING, 'rival_claimant', lst=LA, src=SA, x_en='grandson of Dost Mohammad through his mother; proclaimed king at Jalalabad against Kalakani (17 January – 9 February 1929); executed 11 July 1929', x_zh='多斯特·穆罕默德之外孙；于贾拉拉巴德自立为王以抗卡拉卡尼（1929年1月17日—2月9日）；1929年7月11日被处决', cert='disputed')
R(AFG, 'R020303', 'Mohammad Nadir Shah', '穆罕默德·纳迪尔沙', 1929, 1933, KING, lst=LA, src=SA, x_en='great-grandson of Sultan Mohammad Khan (the Musahiban branch of the Barakzai house); king from 15 October 1929; assassinated 8 November 1933', x_zh='苏丹·穆罕默德汗之曾孙（巴拉克扎伊王室穆萨希班支）；1929年10月15日起为王；1933年11月8日遇刺')
R(AFG, 'R020305', 'Mohammad Zahir Shah', '穆罕默德·查希尔沙', 1933, 1973, KING, lst=LA, src=SA, x_en='son of Nadir Shah; deposed by his cousin Mohammad Daoud Khan\'s coup (17 July 1973)', x_zh='纳迪尔沙之子；1973年7月17日为其堂兄穆罕默德·达乌德汗之政变所废')
R(AFG, 'R020300', 'Shir Ahmad', '希尔·艾哈迈德', 1927, 1929, PM, 'head_of_government', lst=LP, x_en='prime minister from 25 October 1927; deposed January 1929', x_zh='1927年10月25日起任首相；1929年1月被废')
R(AFG, 'R020302', 'Shir Giyan', '希尔·吉扬', 1929, 1929, PM, 'head_of_government', lst=LP, alt_en='Shayr Jan', alt_zh='谢尔·扬', x_en='Kalakani\'s minister of court, listed as prime minister of the Saqqawist emirate (January – November 1929; enwiki marks the entry dubious)', x_zh='卡拉卡尼之宫廷大臣，列为萨卡维酋长国首相（1929年1—11月；英文维基标为存疑）', cert='disputed')
R(AFG, 'R020304', 'Mohammad Hashim Khan', '穆罕默德·哈希姆汗', 1929, 1946, PM, 'head_of_government', lst=LP, x_en='brother of Nadir Shah; prime minister 1 November 1929 – 9 May 1946', x_zh='纳迪尔沙之弟；1929年11月1日—1946年5月9日任首相')
R(AFG, 'R020306', 'Shah Mahmud Khan', '沙·马哈茂德汗', 1946, 1953, PM, 'head_of_government', lst=LP, x_en='brother of Nadir Shah; to 7 September 1953', x_zh='纳迪尔沙之弟；至1953年9月7日')
R(AFG, 'R020307', 'Mohammad Daoud Khan', '穆罕默德·达乌德汗', 1953, 1963, PM, 'head_of_government', lst=LP, x_en='cousin of Zahir Shah; 7 September 1953 – 10 March 1963', x_zh='查希尔沙之堂兄；1953年9月7日—1963年3月10日')
R(AFG, 'R020308', 'Mohammad Yusuf', '穆罕默德·优素福', 1963, 1965, PM, 'head_of_government', lst=LP, x_en='10 March 1963 – 2 November 1965', x_zh='1963年3月10日—1965年11月2日')
R(AFG, 'R020309', 'Mohammad Hashim Maiwandwal', '穆罕默德·哈希姆·迈旺达尔', 1965, 1967, PM, 'head_of_government', lst=LP, x_en='2 November 1965 – 11 October 1967', x_zh='1965年11月2日—1967年10月11日')
R(AFG, '', 'Abdullah Yaqta', '阿卜杜拉·亚克塔', 1967, 1967, PM, 'head_of_government', lst=LP, acting=True, x_en='acting prime minister, 11 October – 1 November 1967', x_zh='代理首相，1967年10月11日—11月1日')
R(AFG, 'R020310', 'Mohammad Nur Ahmad Etemadi', '穆罕默德·努尔·艾哈迈德·伊泰马迪', 1967, 1971, PM, 'head_of_government', lst=LP, x_en='1 November 1967 – 9 June 1971', x_zh='1967年11月1日—1971年6月9日')
R(AFG, 'R020311', 'Abdul Zahir', '阿卜杜勒·扎希尔', 1971, 1972, PM, 'head_of_government', lst=LP, x_en='9 June 1971 – 12 November 1972', x_zh='1971年6月9日—1972年11月12日')
R(AFG, 'R020312', 'Mohammad Musa Shafiq', '穆罕默德·穆萨·沙菲克', 1972, 1973, PM, 'head_of_government', lst=LP, x_en='12 November 1972 – 17 July 1973; deposed in the coup', x_zh='1972年11月12日—1973年7月17日；于政变中被废')
assert USED == LEGACY, (sorted(LEGACY - USED), sorted(USED - LEGACY))

# --- new polities
LS = ('enwiki "Sadozai Sultanate of Herat" (list of the sultans)', '英文维基“赫拉特萨多扎伊苏丹国”（苏丹列表）')
R(SDZ, '', 'Asad Allah Khan', '阿萨杜拉汗', 1716, 1719, KHAN, 'effective_ruler', lst=LS, ep='circa', x_en='son of Abd Allah Khan; led the Abdalis who took Herat (1716) with Zaman Khan; killed fighting the Hotaki at Dilaram (1719 or 1720)', x_zh='阿卜杜拉汗之子；与扎曼汗率阿卜达里人攻取赫拉特（1716年）；与霍塔克人战于迪拉拉姆阵亡（1719或1720年）', cert='disputed')
R(SDZ, '', 'Abd Allah Khan', '阿卜杜拉汗', 1717, 1721, SULTAN, lst=LS)
R(SDZ, '', 'Mohammad Zaman Khan', '穆罕默德·扎曼汗', 1721, 1721, SULTAN, lst=LS, x_en='father of Ahmad Shah Durrani', x_zh='艾哈迈德沙·杜兰尼之父')
R(SDZ, '', 'Shah Qasim Khan', '沙·卡西姆汗', 1721, 1722, SULTAN, lst=LS)
R(SDZ, '', 'Muqarrab Khan', '穆卡拉布汗', 1722, 1722, SULTAN, lst=LS, x_en='brother of Abd Allah Khan', x_zh='阿卜杜拉汗之弟')
R(SDZ, '', 'Shah Muhammad Khan', '沙·穆罕默德汗', 1722, 1724, SULTAN, lst=LS, x_en='son of Abd Allah Khan', x_zh='阿卜杜拉汗之子')
R(SDZ, '', 'Zulfiqar Khan', '祖勒菲卡尔汗', 1725, 1731, SULTAN, lst=LS, x_en='son of Muhammad Zaman Khan; rival of Allah Yar Khan; led the revolt of 1730 against Nadir', x_zh='穆罕默德·扎曼汗之子；阿拉亚尔汗之对手；领导1730年反纳迪尔之叛')
R(SDZ, '', 'Allah Yar Khan', '阿拉亚尔汗', 1725, 1732, SULTAN, lst=LS, src='enwiki;' + IR_HER, x_en='son of Abd Allah Khan; reinstated as governor by Nadir (1728/1729, Iranica); joined the revolt and surrendered Herat (1732)', x_zh='阿卜杜拉汗之子；纳迪尔复立为总督（1728/1729年，伊朗百科）；参与叛乱后献赫拉特（1732年）')
LK = ('enwiki "Principality of Kandahar" (list of princes)', '英文维基“坎大哈公国”（王公列表）')
R(KAN, '', 'Sher Dil Khan', '希尔·迪勒汗', 1818, 1826, SARDAR, lst=LK, x_en='Barakzai, brother of Fath Khan; seized Kandahar (August 1818); died 9 August 1826', x_zh='巴拉克扎伊人，法特赫汗之弟；夺取坎大哈（1818年8月）；1826年8月9日卒')
R(KAN, '', 'Pur Dil Khan', '普尔·迪勒汗', 1826, 1830, SARDAR, lst=LK, x_en='elder brother of Sher Dil; died 22 June 1830', x_zh='希尔·迪勒之兄；1830年6月22日卒')
R(KAN, '', 'Kohan Dil Khan', '科汉·迪勒汗', 1830, 1839, SARDAR, lst=LK, x_en='first reign, to the British capture of Kandahar (8 May 1839)', x_zh='首次在位，至英军取坎大哈（1839年5月8日）')
R(KAN, '', 'Kohan Dil Khan', '科汉·迪勒汗', 1842, 1855, SARDAR, lst=LK, x_en='second reign from 9 August 1842; died 21 August 1855', x_zh='1842年8月9日起第二次在位；1855年8月21日卒')
R(KAN, '', 'Rahim Dil Khan', '拉希姆·迪勒汗', 1855, 1856, SARDAR, lst=LK, x_en='brother of Kohan Dil; contested by Kohan Dil\'s son Mohammad Sadiq Khan; overthrown by Dost Mohammad (September 1856)', x_zh='科汉·迪勒之弟；科汉·迪勒之子穆罕默德·萨迪克汗与之相争；1856年9月为多斯特·穆罕默德所推翻')
LKU = ('ruwiki "Кундузское ханство" (rulers); enwiki "Muhammad Murad Beg"', '俄文维基“昆都士汗国”（统治者）；英文维基“穆罕默德·穆拉德伯克”')
R(KUN, '', 'Qubad Khan', '库巴德汗', 1785, 1815, KHAN, lst=LKU, src=RU, x_en='Qataghan chief from Andijan; ruwiki 1768–1815 (the invasions of Badakhshan from 1768); declared Kunduz independent (1785)', x_zh='出身安集延之卡塔甘首领；俄文维基作1768—1815年（1768年起侵巴达赫尚）；宣布昆都士独立（1785年）', cert='disputed')
R(KUN, '', 'Muhammad Murad Beg', '穆罕默德·穆拉德伯克', 1815, 1842, KHAN, lst=LKU, src='enwiki;' + RU, alt_en='Mir Murad Beg', alt_zh='米尔·穆拉德伯克', x_en='conquered Badakhshan and the lands north of the Oxus; defeated by Dost Mohammad (1838–1839); his death is dated from 1838 to 1846 (ruwiki 1842)', x_zh='征服巴达赫尚与阿姆河以北诸地；败于多斯特·穆罕默德（1838—1839年）；卒年系于1838至1846年不等（俄文维基作1842年）', cert='disputed')
R(KUN, '', 'Rustam Beg', '鲁斯塔姆伯克', 1842, 1850, BEG, lst=LKU, src=RU, x_en='son of Murad Beg', x_zh='穆拉德伯克之子', cert='disputed')
R(KUN, '', 'Mir Ataliq', '米尔·阿塔利克', 1850, 1859, ATALIQ, lst=LKU, src=RU, x_en='brother of Rustam Beg; ruwiki to 1865 (under Kabul after the conquest of 1859)', x_zh='鲁斯塔姆伯克之兄弟；俄文维基作至1865年（1859年征服后处喀布尔之下）', cert='disputed')
LB = ('enwiki "List of mirs of Badakhshan", "Emirate of Badakhshan"', '英文维基“巴达赫尚米尔列表”“巴达赫尚埃米尔国”')
R(BAD, '', 'Mir Yar Beg Sahibzada', '米尔·亚尔伯克·萨希卜扎达', 1657, 1708, MIR, lst=LB, x_en='divided Badakhshan among his sons at his death (1708)', x_zh='卒时（1708年）分巴达赫尚于诸子')
R(BAD, '', 'Sulaiman Beg I', '苏莱曼伯克一世', 1708, 1713, MIR, lst=LB)
R(BAD, '', 'Yusuf Ali Khan', '优素福·阿里汗', 1713, 1718, MIR, lst=LB)
R(BAD, '', 'Ziya al-Din', '齐亚丁', 1718, 1737, MIR, lst=LB, x_en='emerged victorious from the civil war of Yar Beg\'s sons (1718)', x_zh='于亚尔伯克诸子内战中胜出（1718年）')
R(BAD, '', 'Mir Padshah', '米尔·帕迪沙', 1737, '', MIR, lst=LB, sp='floruit', x_en='reign undated (17??), between Ziya al-Din and Sultan Shah', x_zh='在位年代不详（17??），介于齐亚丁与苏丹沙之间', cert='disputed')
R(BAD, '', 'Mirza Nubat', '米尔扎·努巴特', 1740, 1747, MIR, lst=('enwiki "Emirate of Badakhshan"', '英文维基“巴达赫尚埃米尔国”'), sp='floruit', x_en='tributary to Nadir Shah (1740–1747), declared independence on his death; not in the list', x_zh='向纳迪尔沙纳贡（1740—1747年），其卒后宣布独立；列表不载', cert='disputed')
R(BAD, '', 'Sultan Shah I', '苏丹沙一世', 1748, 1768, MIR, lst=LB, x_en='invaded Chitral (1751); submitted to Ahmad Shah (1768); executed by Qubad Khan of Kunduz (1775)', x_zh='侵吉德拉尔（1751年）；降于艾哈迈德沙（1768年）；为昆都士之库巴德汗处死（1775年）')
R(BAD, '', 'Mir Muhammad Shah', '米尔·穆罕默德沙', 1792, 1821, MIR, lst=LB, x_en='son of Mir Sultan Shah; the mirs between 1768 and 1792 (Bahadur Shah, Aqsaqal Bahadur) are undated in the list', x_zh='米尔·苏丹沙之子；1768至1792年间之诸米尔（巴哈杜尔沙、阿克萨卡尔·巴哈杜尔）列表未系年')
R(BAD, '', 'Mir Yar Beg', '米尔·亚尔伯克', 1821, 1829, MIR, lst=LB, sp='circa', x_en='"182?" in the list (after Sultan Shah II); defeated by Murad Beg of Kunduz (1829)', x_zh='列表作“182?”（继苏丹沙二世）；为昆都士之穆拉德伯克所败（1829年）', cert='disputed')
R(BAD, '', 'Mir Yar Beg', '米尔·亚尔伯克', 1836, 1844, MIR, lst=('enwiki "Emirate of Badakhshan"', '英文维基“巴达赫尚埃米尔国”'), x_en='restored when Murad Beg lost control (1836)' + ('' if A4 else '; counted inside the span (D4 b)'), x_zh='穆拉德伯克失控时复位（1836年）' + ('' if A4 else '；计于段内（D4 b）'), cert='disputed')
R(BAD, '', 'Mir Shah', '米尔沙', 1844, 1864, MIR, lst=LB, alt_en='Zaman al-Din Shah', alt_zh='扎曼丁沙')
R(BAD, '', 'Jahandar Shah', '贾汉达尔沙', 1864, 1869, MIR, lst=LB, x_en='ally of Muhammad Afzal Khan; tributary of Kabul; held Kunduz in 1866–1867; ousted by Sher Ali\'s general Faiz Muhammad (1869), who installed his nephew Mizrab Shah for less than a year', x_zh='穆罕默德·阿夫扎尔汗之盟友；喀布尔之纳贡者；1866—1867年据昆都士；1869年为希尔·阿里之将法伊兹·穆罕默德所逐，后者立其侄米兹拉布沙，不足一年')
R(BAD, '', 'Mahmud Shah', '马哈茂德沙', 1869, 1873, MIR, lst=LB, x_en='cousin of Mizrab Shah, established with Sher Ali\'s aid; the last mir, deposed by the governor of Afghan Turkestan (1873)', x_zh='米兹拉布沙之堂兄弟，借希尔·阿里之助立；末代米尔，1873年为阿富汗突厥斯坦总督所废')
LDV = ('enwiki "Darvaz (region)" (infobox list of mirs and text); ruwiki "Дарвазское шахство"', '英文维基“达尔瓦兹（地区）”（信息框米尔列表与正文）；俄文维基“达尔瓦兹沙国”')
SDV = 'enwiki;' + RU
R(DAR, '', 'Shah Qirghiz', '沙·吉尔吉兹', 1638, 1668, SHAH, lst=LDV, src=SDV, x_en='independent after the Uzbeks executed his brother Shah Gharib (1638, Barthold); other sources date his new capital at Qal\'ai Khumb to 1606–1607', x_zh='乌兹别克处死其兄沙·加里卜后独立（1638年，巴托尔德）；另有史料将其于卡莱洪布之新都系于1606—1607年', cert='disputed')
R(DAR, '', 'Mahmud Shah', '马哈茂德沙', 1668, 1729, SHAH, lst=LDV, src=SDV, x_en='a reign of about sixty years, during which Wakhan and Shughnan-Roshan broke away', x_zh='在位约六十年，其间瓦罕与舒格南—罗尚脱离', cert='disputed')
R(DAR, '', 'Muhammad Khan Shah', '穆罕默德汗沙', 1734, 1761, SHAH, lst=LDV, src='enwiki', x_en='queried in the infobox; the text speaks of a confederation of Shah Gharibullah\'s sons (Tughma Shah, Mansur Khan, Aziz Khan, Shahrukh Mirza, Sa\'adat Shah, Sultan Mahmud) in the 1740s–1760s, who defeated Badakhshan at Gharjvin (1749)', x_zh='信息框标为存疑；正文称1740—1760年代为沙·加里布拉诸子（图格马沙、曼苏尔汗、阿齐兹汗、沙赫鲁赫·米尔扎、萨阿达特沙、苏丹·马哈茂德）之联合统治，1749年于加尔吉温败巴达赫尚', cert='disputed')
R(DAR, '', 'Mizrab Shah', '米兹拉布沙', 1762, 1778, SHAH, lst=LDV, src='enwiki', cert='disputed')
R(DAR, '', 'Shah-i Darvaz I', '沙伊·达尔瓦兹一世', 1778, 1788, SHAH, lst=LDV, src='enwiki', cert='disputed')
R(DAR, '', 'Mansur Khan', '曼苏尔汗', 1788, 1797, SHAH, lst=LDV, src='enwiki', cert='disputed')
R(DAR, '', 'Shah Turk Khan', '沙·图尔克汗', 1797, 1802, SHAH, lst=LDV, src='enwiki', alt_en='Shah Turkan', alt_zh='沙·图尔坎', cert='disputed')
R(DAR, '', 'Sultan Mahmud', '苏丹·马哈茂德', 1839, '', SHAH, lst=LDV, src=SDV, sp='floruit', x_en='forced to pay tribute by Madali Khan of Kokand (1839)', x_zh='为浩罕之马达里汗所迫纳贡（1839年）', cert='disputed')
R(DAR, '', 'Isma\'il Shah', '伊斯玛仪沙', 1845, 1863, SHAH, lst=LDV, src=SDV, x_en='held Karategin and Shughnan as protectorates, Kulob and Hisar as tributaries', x_zh='以喀拉特金与舒格南为保护地，以库洛布与希萨尔为纳贡者')
R(DAR, '', 'Shah-i Darvaz II', '沙伊·达尔瓦兹二世', 1864, 1868, SHAH, lst=LDV, src='enwiki', cert='disputed')
R(DAR, '', 'Shah Siraj al-Din', '沙·西拉杰丁', '', 1878, SHAH, lst=LDV, src=SDV, x_en='the last shah; refused tribute to Bukhara, deposed at the Bukharan conquest (1877–1878) and confined until Muzaffar\'s death', x_zh='末代之沙；拒向布哈拉纳贡，布哈拉征服（1877—1878年）时被废，幽禁至穆扎法尔卒')
if A5:
    LSZ = ('ruwiki "Шахрисабзское бекство", "Джурабек"; enwiki "Shahrisabz"', '俄文维基“沙赫里萨布兹伯克国”“朱拉伯克”；英文维基“沙赫里萨布兹”')
    R(SHZ, '', 'Alim Bi', '阿利姆·比', 1747, 1751, BIY, lst=('search extract of a local history of Bukhara and its dependencies (austriaca.at): "Alim Bi b. Ibrahim Bi Kinakas, ruler of Shahr-i Sabz (d. 1752)"', '布哈拉及其属地地方史之检索摘录（austriaca.at）：“阿利姆·比·伊卜拉欣·比·克内格斯，沙赫里萨布兹之主（卒于1752年）”'), src='enwiki;' + RU,
      sp='circa', x_en='son of Ibrahim Biy Keneges (fl. 1722); died 1752 (the row ends at the Bukharan conquest)', x_zh='伊卜拉欣·比·克内格斯（活跃于1722年）之子；1752年卒（此行止于布哈拉之征服）', cert='disputed')
    R(SHZ, '', 'Jura Beg', '朱拉伯克', 1860, 1870, BEG, lst=LSZ, src=RU, sp='circa', alt_en='Jurabek', alt_zh='朱拉别克', x_en='Keneges beg of Kitab from his youth; fled to Kokand after the fall of Kitab (1870) and later served Russia as a major-general', x_zh='克内格斯部人，少年即为基塔布之伯克；基塔布陷落（1870年）后逃往浩罕，后任俄军少将')
    R(SHZ, '', 'Baba Beg', '巴巴伯克', 1860, 1870, BEG, lst=LSZ, src=RU, sp='circa', x_en='beg of Shahr (Shahrisabz), the last ruler; entered Russian service and died at Tashkent (1898)', x_zh='沙赫尔（沙赫里萨布兹）之伯克，末代统治者；入俄国服役，1898年卒于塔什干')

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in B6:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att_all(pid, attr, val, role, nen='', nzh='', cert='probable', src=W, primary=True):
    for i, (s, e) in enumerate(spans_of(pid)):
        att(pid, attr, val, role, s, e, 'true' if (i == 0 and primary) else 'false', nen, nzh, cert, src)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo < hi or (lo == hi and a == b):
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
ABS, CON = 'gov.mon.absolute', 'gov.mon.constitutional'
SUN, PER, PAS, UZB, TJK = 'rel.sunni_islam', 'lang.persian', 'lang.pashto', 'lang.uzbek', 'lang.tajik'
PER_CH = ('Persian of the court, chancery and coinage', '宫廷、文书与钱币所用波斯语')
# Hotak
att_all(HOT, 'government_type', ABS, '', 'Hotak chiefs of the Ghilji ruling with the tribal council (jirga); shahs of Persia at Isfahan 1722–1729', '吉尔扎伊霍塔克首领与部落议事会（支尔格）共治；1722—1729年为伊斯法罕之波斯沙')
att(HOT, 'capital', 'place.kandahar', 'seat', 1709, 1738, 'true', 'Kandahar', '坎大哈')
att(HOT, 'capital', 'place.isfahan', 'seat', 1722, 1729, 'false', 'Isfahan, the seat of Mahmud and Ashraf as shahs of Persia', '伊斯法罕，马哈茂德与阿什拉夫为波斯沙时之驻地')
att_all(HOT, 'religion', SUN, 'official', 'Sunni Islam (Hanafi); the Hotaks persecuted the Shia of Isfahan', '逊尼派伊斯兰教（哈乃斐派）；霍塔克人迫害伊斯法罕之什叶派')
att_all(HOT, 'language', PER, 'official', *PER_CH)
att_all(HOT, 'language', PAS, 'predominant', 'Pashto of the Ghilji tribes', '吉尔扎伊诸部之普什图语', primary=False)
att_all(HOT, 'ethnic_group', 'eth.pashtun', 'ruling', 'The Hotak clan of the Ghilji Pashtuns', '吉尔扎伊普什图人之霍塔克氏族')
# Durrani
att_all(DUR, 'government_type', ABS, '', 'Sadozai shahs with the council of Durrani chiefs and the Qizilbash guard', '萨多扎伊诸沙，杜兰尼诸首领议事会与奇兹尔巴什卫队辅之')
att(DUR, 'capital', 'place.kandahar', 'seat', 1747, 1776, 'true', 'Kandahar (Ahmad Shahi)', '坎大哈（艾哈迈德沙希城）')
att_rng(DUR, 'capital', 'place.kabul', 'seat', 1776, 1818, 'false', 'Kabul, with Peshawar as winter capital, from Timur Shah (1776)', '喀布尔，帖木儿沙起（1776年）以白沙瓦为冬都')
if not A1:
    att_rng(DUR, 'capital', 'place.herat', 'seat', 1818, HER_END, 'false', 'Herat, the last Sadozai seat (D1 b)', '赫拉特，萨多扎伊最后之驻地（D1 b）')
att_all(DUR, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(DUR, 'language', PER, 'official', *PER_CH)
att_all(DUR, 'language', PAS, 'predominant', 'Pashto of the Durrani tribes and of Ahmad Shah\'s poetry', '杜兰尼诸部及艾哈迈德沙诗作之普什图语', primary=False)
att_all(DUR, 'ethnic_group', 'eth.pashtun', 'ruling', 'The Sadozai house of the Durrani (Abdali) Pashtuns', '杜兰尼（阿卜达里）普什图人之萨多扎伊家族')
# Herat State (D1 a), Sadozai Herat, Kandahar
if A1:
    att_all(HER, 'government_type', ABS, '', 'Sadozai shahs, then the Alakozai viziers ruling in their own name (1842–1855)', '萨多扎伊诸沙，其后阿拉科扎伊维齐尔以己名统治（1842—1855年）')
    att_all(HER, 'capital', 'place.herat', 'seat', 'Herat', '赫拉特')
    att_all(HER, 'religion', SUN, 'official', 'Sunni Islam (Hanafi), with Shia Persian-speaking townsmen', '逊尼派伊斯兰教（哈乃斐派），城中有操波斯语之什叶派')
    att_all(HER, 'language', PER, 'official', *PER_CH)
    att_all(HER, 'ethnic_group', 'eth.pashtun', 'ruling', 'The Sadozai and then the Alakozai Durrani Pashtuns over a Persian-speaking population', '萨多扎伊、继而阿拉科扎伊杜兰尼普什图人统治操波斯语之居民')
for pid, cap, cn, gov in ((SDZ, 'place.herat', ('Herat', '赫拉特'), ('Sadozai chiefs of the Abdali ruling as sultans with the tribal leaders', '阿卜达里萨多扎伊首领以苏丹之号与部落首领共治')),
                          (KAN, 'place.kandahar', ('Kandahar', '坎大哈'), ('The Dil brothers sharing the principality, the eldest as prince of Kandahar', '迪勒诸兄弟分治公国，长者为坎大哈王公'))):
    att_all(pid, 'government_type', ABS, '', *gov)
    att_all(pid, 'capital', cap, 'seat', *cn)
    att_all(pid, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
    att_all(pid, 'language', PER, 'official', *PER_CH)
    att_all(pid, 'language', PAS, 'predominant', 'Pashto of the Durrani tribes', '杜兰尼诸部之普什图语', primary=False)
    att_all(pid, 'ethnic_group', 'eth.pashtun', 'ruling', 'Durrani Pashtuns (Sadozai, Barakzai)', '杜兰尼普什图人（萨多扎伊、巴拉克扎伊）')
# Maimana, Kunduz, Shahrisabz (Uzbek khanates)
for pid, cap, cn, gov, eth in ((MAI, 'place.maymana', ('Maimana', '迈马纳'), ('Ming khans with the Uzbek begs; tributary to the Durranis, Bukhara or Kabul at times', '明格诸汗与乌兹别克诸伯克；时向杜兰尼、布哈拉或喀布尔纳贡'), ('The Ming tribe of the Uzbeks, with Aimaq and Turkmen subjects', '乌兹别克明格部，兼艾马克与土库曼臣民')),
                               (KUN, 'place.kunduz', ('Kunduz', '昆都士'), ('Qataghan khans and begs with a tribal army; Murad Beg held dependent mirs and begs', '卡塔甘诸汗与伯克统部落军；穆拉德伯克辖附庸诸米尔与伯克'), ('The Qataghan Uzbeks over Tajik subjects', '卡塔甘乌兹别克统治塔吉克臣民'))) + (
                              ((SHZ, 'place.kesh', ('Shahrisabz (Shahr) and Kitab', '沙赫里萨布兹（沙赫尔）与基塔布'), ('Keneges begs of Shahr and Kitab, often two brothers or kinsmen ruling together', '沙赫尔与基塔布之克内格斯诸伯克，常由兄弟或族人共治'), ('The Keneges tribe of the Uzbeks', '乌兹别克克内格斯部')),) if A5 else ()):
    att_all(pid, 'government_type', ABS, '', *gov)
    att_all(pid, 'capital', cap, 'seat', *cn)
    att_all(pid, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
    att_all(pid, 'language', PER, 'official', 'Persian of the chancery', '文书所用波斯语')
    att_all(pid, 'language', UZB, 'predominant', 'Uzbek (Turki) of the ruling tribe', '统治部落之乌兹别克语（突厥语）', primary=False)
    att_all(pid, 'ethnic_group', 'eth.uzbek', 'ruling', *eth)
# Badakhshan, Darvaz (Pamir principalities)
att_all(BAD, 'government_type', ABS, '', 'Yarid mirs ruling the central valleys directly and the mountain principalities (Ishkashim, Zebak, Wakhan, Shughnan) through their own mirs', '亚里德诸米尔直辖中部诸河谷，借当地米尔间接统治山地诸公国（伊什卡希姆、泽巴克、瓦罕、舒格南）')
att_all(BAD, 'capital', 'place.fayzabad_badakhshan', 'seat', 'Fayzabad, founded around the shrine of the cloak', '围绕斗篷圣祠所建之费扎巴德')
att_all(BAD, 'religion', SUN, 'official', 'Sunni Islam of the mirs; Ismaili Pamiri subjects in the mountains', '诸米尔奉逊尼派伊斯兰教；山地帕米尔臣民奉伊斯玛仪派')
att_all(BAD, 'language', PER, 'official', 'Persian (Tajik)', '波斯语（塔吉克语）')
att_all(BAD, 'ethnic_group', 'eth.tajik', 'majority', 'Tajik and Pamiri population (enwiki "Emirate of Badakhshan")', '塔吉克与帕米尔居民（英文维基“巴达赫尚埃米尔国”）')
att_all(DAR, 'government_type', ABS, '', 'Shahs (mirs) of one house, at times a confederation of brothers, ruling through patronage and the amlakdar estate-holders', '同一家族之诸沙（米尔），时为兄弟联合统治，借恩庇与阿姆拉克达尔领地持有者治理')
att_all(DAR, 'capital', 'place.qalai_khumb', 'seat', 'Qal\'ai Khumb on the Panj', '喷赤河畔之卡莱洪布')
att_all(DAR, 'religion', SUN, 'official', 'Sunni Islam (Hanafi)', '逊尼派伊斯兰教（哈乃斐派）')
att_all(DAR, 'language', TJK, 'official', 'Tajik Persian', '塔吉克波斯语')
att_all(DAR, 'ethnic_group', 'eth.tajik', 'ruling', 'Tajik shahs claiming descent from Alexander', '自称亚历山大后裔之塔吉克诸沙')
# Afghanistan
att_rng(AFG, 'government_type', ABS, '', 1826, 1964, 'true', 'Barakzai amirs and kings; the constitutions of 1923 and 1931 kept power with the monarch and the royal family', '巴拉克扎伊诸埃米尔与国王；1923年与1931年宪法仍将权力归于君主与王室')
att_rng(AFG, 'government_type', CON, '', 1964, 1973, 'false', 'The constitution of 1964: an elected parliament and a prime minister from outside the royal family', '1964年宪法：民选议会与王室以外之首相')
att_all(AFG, 'capital', 'place.kabul', 'seat', 'Kabul', '喀布尔')
att_all(AFG, 'religion', SUN, 'official', 'Sunni Islam (Hanafi), the religion of the state in the constitutions of 1923, 1931 and 1964', '逊尼派伊斯兰教（哈乃斐派），1923年、1931年与1964年宪法所定之国教')
att_all(AFG, 'language', PER, 'official', 'Persian (Dari), the language of the court and administration', '波斯语（达里语），宫廷与行政语言')
att_rng(AFG, 'language', PAS, 'official', 1936, 1973, 'false', 'Pashto, declared a national language (1936) and an official language with Dari in the constitution of 1964', '普什图语，1936年定为国语，1964年宪法与达里语并为官方语言')
att_all(AFG, 'ethnic_group', 'eth.pashtun', 'ruling', 'The Mohammadzai Barakzai house of the Durrani Pashtuns', '杜兰尼普什图人之穆罕默德扎伊巴拉克扎伊家族')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 9999)))]
POPE = ('Population: estimate (order of magnitude).', '人口：估计（数量级）。')
def EZ(a, ay, p, py, nen, nzh):
    return (a, ay, 'estimate', W, 'disputed', p, py, 'estimate', W, 'disputed', nen, nzh)
def GZ(a, ay, p, py, nen, nzh, pcert='disputed', psrc=W):
    return (a, ay, 'gis', CLIO, 'probable', p, py, 'estimate', psrc, pcert, nen, nzh)
MEAS = {
    HOT: [GZ(149.4, 1715, 1.0, 1715, 'Area: Cliopatria polygon "Hotaki Dynasty" 1713–1717 (the province of Kandahar). ' + POPE[0], '面积：Cliopatria“Hotaki Dynasty”1713—1717年多边形（坎大哈省）。' + POPE[1]),
          GZ(552.6, 1720, 1.6, 1720, 'Area: Cliopatria polygon 1718–1720 (with Sistan and Kerman). ' + POPE[0], '面积：Cliopatria 1718—1720年多边形（含锡斯坦与克尔曼）。' + POPE[1]),
          GZ(1918.4, 1728, 5.0, 1728, 'Area: Cliopatria polygon 1727–1733 (most of Persia; the Hotak hold outside Isfahan, Kerman and Fars was weaker). ' + POPE[0], '面积：Cliopatria 1727—1733年多边形（波斯大部；伊斯法罕、克尔曼与法尔斯以外之霍塔克控制较弱）。' + POPE[1]),
          GZ(552.5, 1735, 1.5, 1735, 'Area: Cliopatria polygon 1734–1737 (Kandahar with Sistan and the Ghilji lands). ' + POPE[0], '面积：Cliopatria 1734—1737年多边形（坎大哈及锡斯坦与吉尔扎伊诸地）。' + POPE[1])],
    DUR: [GZ(2195.4, 1765, 9.0, 1765, 'Area: Cliopatria polygon "Durrani Empire" 1763–1768 (with Khorasan, Kashmir, Sindh and the Punjab). ' + POPE[0], '面积：Cliopatria“Durrani Empire”1763—1768年多边形（含呼罗珊、克什米尔、信德与旁遮普）。' + POPE[1]),
          GZ(1793.7, 1780, 8.0, 1780, 'Area: Cliopatria polygon 1772–1787. ' + POPE[0], '面积：Cliopatria 1772—1787年多边形。' + POPE[1]),
          GZ(1575.5, 1810, 6.5, 1810, 'Area: Cliopatria polygon 1800–1802 and 1811–1819 (the claims in Sindh and Kashmir were slipping). ' + POPE[0], '面积：Cliopatria 1800—1802年与1811—1819年多边形（于信德与克什米尔之控制日渐丧失）。' + POPE[1])]
         + ([] if A1 else [EZ(125, 1830, 0.5, 1830, 'Area: estimate for Herat and Farah (D1 b). ' + POPE[0], '面积：赫拉特与法拉之估计（D1 b）。' + POPE[1]),
                           EZ(185, 1846, 0.6, 1846, 'Area: estimate for Herat with the Aimaq lands and Lash-Juwain (D1 b). ' + POPE[0], '面积：赫拉特及艾马克诸地与拉什—朱韦恩之估计（D1 b）。' + POPE[1])]
            + ([EZ(130, 1853, 0.48, 1853, 'Area: estimate for Herat after Yar Mohammad (D1 b). ' + POPE[0], '面积：亚尔·穆罕默德身后赫拉特之估计（D1 b）。' + POPE[1])] if A2 else
               [EZ(130, 1853, 0.48, 1853, 'Area: estimate for Herat after Yar Mohammad (D1 b). ' + POPE[0], '面积：亚尔·穆罕默德身后赫拉特之估计（D1 b）。' + POPE[1]),
                EZ(115, 1860, 0.45, 1860, 'Area: estimate for Herat under Sultan Ahmad Khan (D1 b, D2 b). ' + POPE[0], '面积：苏丹·艾哈迈德汗治下赫拉特之估计（D1 b、D2 b）。' + POPE[1])])),
    MAI: [EZ(26, 1770, 0.3, 1770, 'Area: estimate for Maimana with Sar-i Pul, Gurziwan and the Murghab Aimaq (no Cliopatria polygon; legacy 20 thousand km²). ' + POPE[0], '面积：迈马纳及萨里普勒、古尔齐万与穆尔加布艾马克之估计（Cliopatria无多边形；旧数据2万平方公里）。' + POPE[1]),
          EZ(21, 1820, 0.25, 1820, 'Area: estimate after the secession of Sar-i Pul (1814). ' + POPE[0], '面积：萨里普勒脱离（1814年）后之估计。' + POPE[1]),
          EZ(17, 1860, 0.22, 1860, 'Area: estimate after the loss of the Murghab Aimaq (enwiki: eight districts by 1888). ' + POPE[0], '面积：失穆尔加布艾马克后之估计（英文维基：1888年时辖八区）。' + POPE[1])]
         + ([] if A3 else [EZ(14, 1885, 0.2, 1885, 'Area: estimate for the reduced khanate (Daulatabad, Darzab and Gurziwan lost) (D3 b). ' + POPE[0], '面积：缩减后汗国之估计（失道拉塔巴德、达尔扎卜与古尔齐万）（D3 b）。' + POPE[1])]),
    AFG: [EZ(250, 1830, 2.0, 1830, 'Area: estimate for Kabul, Ghazni, Jalalabad and the Kohistan (Cliopatria\'s "Emirate of Afghanistan" 1828–1829 draws 884 thousand km², the whole country, while Herat and Kandahar were separate states). ' + POPE[0], '面积：喀布尔、加兹尼、贾拉拉巴德与科希斯坦之估计（Cliopatria“Emirate of Afghanistan”1828—1829年绘为88.4万平方公里，即全国，然赫拉特与坎大哈时为别国）。' + POPE[1]),
          EZ(450, 1852, 3.5, 1852, 'Area: estimate with Balkh and Afghan Turkestan (1849–1850) before Kandahar and Herat (Cliopatria 666 thousand km²). ' + POPE[0], '面积：含巴尔赫与阿富汗突厥斯坦（1849—1850年）、未含坎大哈与赫拉特之估计（Cliopatria 66.6万平方公里）。' + POPE[1]),
          GZ(665.8, 1870, 4.0, 1870, 'Area: Cliopatria polygon "Emirate of Afghanistan" 1857–1872 (the reunited country). ' + POPE[0], '面积：Cliopatria“Emirate of Afghanistan”1857—1872年多边形（统一后之国家）。' + POPE[1]),
          GZ(644.0, 1925, 6.5, 1925, 'Area: Cliopatria polygon 1924–1925. ' + POPE[0], '面积：Cliopatria 1924—1925年多边形。' + POPE[1]),
          EZ(250, 1929, 2.5, 1929, 'Area: estimate for the provinces the Saqqawists held (Kabul, the Kohistan and the north; never Farah or Maimana, enwiki). ' + POPE[0], '面积：萨卡维所控诸省之估计（喀布尔、科希斯坦与北部；从未及法拉与迈马纳，英文维基）。' + POPE[1]),
          GZ(644.0, 1931, 6.8, 1931, 'Area: Cliopatria polygon "Kingdom of Afghanistan" 1927–1939. ' + POPE[0], '面积：Cliopatria“Kingdom of Afghanistan”1927—1939年多边形。' + POPE[1]),
          GZ(644.0, 1950, 8.2, 1950, 'Area: Cliopatria polygon 1948–1968. Population: estimate (UN estimates about 8 million for 1950).', '面积：Cliopatria 1948—1968年多边形。人口：估计（联合国估计1950年约800万）。'),
          GZ(644.0, 1970, 11.0, 1970, 'Area: Cliopatria polygon 1969–1972. Population: estimate (UN estimate about 11 million for 1970).', '面积：Cliopatria 1969—1972年多边形。人口：估计（联合国估计1970年约1100万）。')],
    SDZ: [EZ(62, 1720, 0.4, 1720, 'Area: estimate for Herat, Farah and the Hari Rud valley (no Cliopatria polygon). ' + POPE[0], '面积：赫拉特、法拉与哈里河谷之估计（Cliopatria无多边形）。' + POPE[1])],
    KAN: [EZ(180, 1825, 0.6, 1825, 'Area: estimate for Kandahar, the Helmand, Uruzgan, Pishin and Sibi (no Cliopatria polygon after 1827). ' + POPE[0], '面积：坎大哈、赫尔曼德、乌鲁兹甘、皮欣与锡比之估计（1827年后Cliopatria无多边形）。' + POPE[1]),
          EZ(160, 1848, 0.55, 1848, 'Area: estimate for Kandahar with the Sistan marches. ' + POPE[0], '面积：坎大哈及锡斯坦边地之估计。' + POPE[1])],
    KUN: [EZ(38, 1800, 0.3, 1800, 'Area: estimate for Kunduz, Baghlan and Khanabad (no Cliopatria polygon). ' + POPE[0], '面积：昆都士、巴格兰与汗阿巴德之估计（Cliopatria无多边形）。' + POPE[1]),
          EZ(125, 1832, 0.6, 1832, 'Area: estimate with Badakhshan, Khulm and the lands north of the Oxus under Murad Beg. ' + POPE[0], '面积：穆拉德伯克治下含巴达赫尚、胡勒姆与阿姆河以北诸地之估计。' + POPE[1]),
          EZ(35, 1850, 0.28, 1850, 'Area: estimate for the reduced khanate. ' + POPE[0], '面积：缩减后汗国之估计。' + POPE[1])],
    BAD: [EZ(41, 1690, 0.3, 1690, 'Area: estimate for the central valleys of Badakhshan (no Cliopatria polygon). ' + POPE[0], '面积：巴达赫尚中部诸河谷之估计（Cliopatria无多边形）。' + POPE[1]),
          EZ(46, 1750, 0.35, 1750, 'Area: estimate with the dependent mountain principalities. ' + POPE[0], '面积：含附庸山地诸公国之估计。' + POPE[1]),
          EZ(36, 1800, 0.25, 1800, 'Area: estimate after the Qataghan invasions. ' + POPE[0], '面积：卡塔甘入侵后之估计。' + POPE[1]),
          EZ(43, 1850, 0.3, 1850, 'Area: estimate for the restored emirate with Rustaq and Jurm. ' + POPE[0], '面积：复归之埃米尔国含鲁斯塔克与朱尔姆之估计。' + POPE[1])],
    DAR: [EZ(16, 1650, 0.06, 1650, 'Area: estimate for Darvaz on both banks of the Panj (no Cliopatria polygon). ' + POPE[0], '面积：喷赤河两岸达尔瓦兹之估计（Cliopatria无多边形）。' + POPE[1]),
          EZ(13, 1780, 0.05, 1780, 'Area: estimate. ' + POPE[0], '面积：估计。' + POPE[1]),
          EZ(14, 1855, 0.07, 1855, 'Area: estimate without the protectorates of Karategin and Shughnan. ' + POPE[0], '面积：不计喀拉特金与舒格南保护地之估计。' + POPE[1])]}
if A1:
    MEAS[HER] = [EZ(125, 1830, 0.5, 1830, 'Area: estimate for Herat and Farah (Cliopatria\'s "Durrani Empire" polygon of 1822–1827 still covers the whole country). ' + POPE[0], '面积：赫拉特与法拉之估计（Cliopatria“Durrani Empire”1822—1827年多边形仍覆盖全国）。' + POPE[1]),
                 EZ(185, 1846, 0.6, 1846, 'Area: estimate for Herat with the Aimaq lands and Lash-Juwain under Yar Mohammad. ' + POPE[0], '面积：亚尔·穆罕默德治下赫拉特及艾马克诸地与拉什—朱韦恩之估计。' + POPE[1])]
    MEAS[HER] += ([EZ(130, 1853, 0.48, 1853, 'Area: estimate for Herat after Yar Mohammad. ' + POPE[0], '面积：亚尔·穆罕默德身后赫拉特之估计。' + POPE[1])] if A2 else
                  [EZ(130, 1853, 0.48, 1853, 'Area: estimate for Herat after Yar Mohammad. ' + POPE[0], '面积：亚尔·穆罕默德身后赫拉特之估计。' + POPE[1]),
                   EZ(115, 1860, 0.45, 1860, 'Area: estimate for Herat under Sultan Ahmad Khan (D2 b). ' + POPE[0], '面积：苏丹·艾哈迈德汗治下赫拉特之估计（D2 b）。' + POPE[1])])
if A5:
    MEAS[SHZ] = [EZ(5.5, 1750, 0.12, 1750, 'Area: estimate for the Shahrisabz–Kitab oasis (no Cliopatria polygon). ' + POPE[0], '面积：沙赫里萨布兹—基塔布绿洲之估计（Cliopatria无多边形）。' + POPE[1]),
                 EZ(7, 1820, 0.18, 1820, 'Area: estimate with Yakkabag and the forts of the upper Kashka Darya. ' + POPE[0], '面积：含雅卡巴格与卡什卡河上游诸堡之估计。' + POPE[1]),
                 EZ(6.2, 1865, 0.2, 1865, 'Area: estimate. ' + POPE[0], '面积：估计。' + POPE[1])]
ALL = B6 + [p for p in (SDZ, KAN, KUN, BAD, DAR, HER, SHZ) if p]
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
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
def _links(links, s, e):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    return out
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = _links(links, s, e)
    if not any(p in ALL for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, links):
    ev_ = d.event(eid)
    s, e = int(ev_['start']), int(ev_['end'] or ev_['start'])
    for pid, role, mark in _links(links, s, e):
        d.link_event(eid, pid, role, mark, source=W)
C = dict(start_precision='circa', end_precision='circa')
EVS = [
 ev('Mirwais Hotak\'s revolt at Kandahar', '米尔维斯·霍塔克于坎大哈起事', 'evt.revolt', 1709, 1709, [(HOT, 'party', 'start'), (SAF, 'affected', '')],
    'Mirwais Hotak and his followers killed the Safavid governor Gurgin Khan on 21 April 1709 and expelled the Georgian garrison from Kandahar.', '1709年4月21日米尔维斯·霍塔克及其部众杀萨非总督古尔金汗，逐格鲁吉亚驻军出坎大哈。', src='enwiki;zhwiki', start_month=4, start_day=21),
 ev('Abdali capture of Herat (1716)', '阿卜达里攻取赫拉特（1716年）', 'evt.revolt', 1716, 1716, [(SDZ, 'party', 'start'), (SAF, 'affected', '')],
    'The Abdali Afghans under Asad Allah Khan and Zaman Khan took Herat and expelled the Safavid forces.', '阿萨杜拉汗与扎曼汗所率阿卜达里阿富汗人攻取赫拉特，逐萨非军。'),
 ev('Battle of Gulnabad', '古尔纳巴德之战', 'evt.battle', 1722, 1722, [(HOT, 'party', 'phase'), (SAF, 'party', '')],
    'Mahmud Hotak\'s Afghans routed the Safavid army near Gulnabad on 8 March 1722 and went on to besiege Isfahan.', '1722年3月8日马哈茂德·霍塔克之阿富汗军于古尔纳巴德附近击溃萨非军，随即围攻伊斯法罕。', start_month=3, start_day=8),
 ev('Siege of Isfahan (1722)', '伊斯法罕之围（1722年）', 'evt.siege', 1722, 1722, [(HOT, 'party', 'phase'), (SAF, 'affected', '')],
    'After a siege of about six months the starving city surrendered and Shah Sultan Husayn abdicated in favour of Mahmud (23 October 1722).', '围城约六月后饥饿之城投降，沙·苏丹·侯赛因逊位于马哈茂德（1722年10月23日）。', start_month=10, start_day=23),
 ev('Battle of Damghan (1729)', '达姆甘之战（1729年）', 'evt.battle', 1729, 1729, [(HOT, 'affected', 'phase'), (SAF, 'party', '')],
    'Nadir, fighting for Tahmasp II, defeated Ashraf Hotak near Damghan (October 1729) and drove the Afghans from Persia.', '为塔赫玛斯普二世作战之纳迪尔于达姆甘附近败阿什拉夫·霍塔克（1729年10月），逐阿富汗人出波斯。', start_month=10),
 ev('Siege of Herat (1731–1732)', '赫拉特之围（1731—1732年）', 'evt.siege', 1731, 1732, [(SDZ, 'affected', 'end'), (SAF, 'party', '')],
    'Nadir besieged the rebellious Abdalis in Herat for ten months; Allah Yar Khan surrendered the city (February 1732).', '纳迪尔围攻据赫拉特叛乱之阿卜达里十月；阿拉亚尔汗献城（1732年2月）。'),
 ev('Siege of Kandahar (1737–1738)', '坎大哈之围（1737—1738年）', 'evt.siege', 1737, 1738, [(HOT, 'affected', 'end'), (AFS, 'party', '')],
    'Nadir Shah besieged Hussain Hotak in Kandahar for about a year and took the city (24 March 1738), with Abdali troops in his army.', '纳迪尔沙围侯赛因·霍塔克于坎大哈约一年，取其城（1738年3月24日），其军中有阿卜达里部队。'),
 ev('Election of Ahmad Shah Durrani', '艾哈迈德沙·杜兰尼被推立', 'evt.congress', 1747, 1747, [(DUR, 'party', 'start')],
    'After Nadir Shah\'s murder the Abdali chiefs, meeting near Kandahar, chose Ahmad Khan as king; he took the title Durr-i Durran (October 1747).', '纳迪尔沙遇刺后阿卜达里诸首领会于坎大哈附近，推艾哈迈德汗为王；其号“珍珠中之珍珠”（1747年10月）。', src='enwiki;' + IR_AF, start_month=10),
 ev('Durrani invasion of Badakhshan (1768)', '杜兰尼入侵巴达赫尚（1768年）', 'evt.invasion', 1768, 1768, [(BAD, 'affected', 'phase'), (DUR, 'party', '')],
    'Ahmad Shah\'s army forced Mir Sultan Shah to submit and carried the Prophet\'s cloak from Fayzabad to Kandahar.', '艾哈迈德沙之军迫米尔·苏丹沙臣服，将先知斗篷自费扎巴德运往坎大哈。'),
 ev('Battle of Nimla', '尼姆拉之战', 'evt.battle', 1809, 1809, [(DUR, 'party', '')],
    'Mahmud and Fath Khan defeated Shah Shuja at Nimla (1809), restoring Mahmud to the throne of Kabul.', '马哈茂德与法特赫汗于尼姆拉败沙·舒贾（1809年），马哈茂德复登喀布尔王位。', src='enwiki;' + IR_AF),
 ev('Murder of Fath Khan Barakzai', '巴拉克扎伊之法特赫汗遇害', 'evt.assassination', 1818, 1818, [(DUR, 'affected', 'end' if A1 else 'phase'), (HER, 'party', 'start'), (KAN, 'affected', 'start')],
    'Prince Kamran blinded and later killed the vizier Fath Khan after his capture of Herat; Fath Khan\'s brothers rose, took Kabul and Kandahar, and the Sadozai shahs withdrew to Herat.', '卡姆兰王子于法特赫汗取赫拉特后刺瞎并杀害这位维齐尔；其诸弟起兵取喀布尔与坎大哈，萨多扎伊诸沙退据赫拉特。', src='enwiki;' + IR_AF + ';' + IR_DOST),
 ev('Battle of Jamrud', '贾姆鲁德之战', 'evt.battle', 1837, 1837, [(AFG, 'party', ''), (SIKH, 'party', '')],
    'Dost Mohammad\'s army under Akbar Khan fought the Sikhs at Jamrud (30 April 1837); the Sikh general Hari Singh Nalwa was killed but the fort held.', '多斯特·穆罕默德之军由阿克巴尔汗统率于贾姆鲁德与锡克交战（1837年4月30日）；锡克将领哈里·辛格·纳尔瓦阵亡，然要塞未失。', start_month=4, start_day=30),
 ev('Siege of Herat (1837–1838)', '赫拉特之围（1837—1838年）', 'evt.siege', 1837, 1838, [(HER if A1 else DUR, 'party', ''), (QAJ, 'party', '')],
    'Mohammad Shah Qajar besieged Herat from 21 November 1837 to 9 September 1838; Kamran and the townspeople held out with Eldred Pottinger\'s help until British pressure made the Persians withdraw.', '穆罕默德沙·卡扎尔自1837年11月21日至1838年9月9日围攻赫拉特；卡姆兰与城民在埃尔德雷德·波廷格协助下坚守，至英国施压迫波斯撤军。', src='enwiki;' + IR_KAM, start_month=11, start_day=21),
 ev('First Anglo-Afghan War', '第一次英阿战争', 'evt.war', 1838, 1842, [(AFG, 'affected', 'end'), (KAN, 'affected', 'end'), (UK, 'party', '')],
    'The army of the Indus took Kandahar and Kabul (1839) and restored Shah Shuja; the rising of 1841 destroyed the British army in the retreat from Kabul (January 1842), and after a punitive campaign the British withdrew (late 1842).', '印度河军取坎大哈与喀布尔（1839年），复立沙·舒贾；1841年起义使英军于撤离喀布尔途中覆没（1842年1月），惩罚性战役后英军撤离（1842年末）。', src='enwiki;' + IR_DOST),
 ev('Conquest of Kandahar (1855–1856)', '征服坎大哈（1855—1856年）', 'evt.invasion', 1855, 1856, [(KAN, 'affected', 'end'), (AFG, 'party', '')],
    'Exploiting the succession war after Kohan Dil Khan\'s death, Dost Mohammad marched on Kandahar and took it (September 1856).', '多斯特·穆罕默德利用科汉·迪勒汗卒后之继承之战进军坎大哈，取之（1856年9月）。'),
 ev('Persian capture of Herat (1856)', '波斯攻取赫拉特（1856年）', 'evt.siege', 1856, 1856, [(HER if A1 else DUR, 'affected', 'end' if A2 else ''), (QAJ, 'party', '')],
    'Called in by Mohammad Yusuf, the Persians besieged Herat and took it on 25 October 1856, provoking the Anglo-Persian War.', '应穆罕默德·优素福之请，波斯围攻赫拉特，于1856年10月25日攻取，引发英波战争。', src='enwiki;' + ARCH, start_month=10, start_day=25),
 ev('Anglo-Persian War', '英波战争', 'evt.war', 1856, 1857, [(QAJ, 'party', ''), (UK, 'party', ''), (HER if A1 else DUR, 'affected', '')],
    'Britain declared war on Persia over Herat (November 1856); by the Treaty of Paris (March 1857) Persia gave up its claims and evacuated Herat.', '英国因赫拉特对波斯宣战（1856年11月）；依《巴黎条约》（1857年3月）波斯放弃主张并撤出赫拉特。'),
 ev('Afghan conquest of Kunduz', '阿富汗征服昆都士', 'evt.invasion', 1859, 1859, [(KUN, 'affected', 'end'), (AFG, 'party', '')],
    'The forces of Dost Mohammad, under his son Muhammad Afzal Khan, governor of Afghan Turkestan, conquered the khanate of Kunduz.', '多斯特·穆罕默德之军在其子、阿富汗突厥斯坦总督穆罕默德·阿夫扎尔汗率领下征服昆都士汗国。', src='enwiki;' + RU),
 ev('Siege of Herat (1862–1863)', '赫拉特之围（1862—1863年）', 'evt.siege', 1862, 1863, [(AFG, 'party', 'phase'), (HER if A1 else DUR, 'affected', '' if A2 else 'end')],
    'After Sultan Ahmad Khan took Farah, Dost Mohammad besieged Herat (28 July 1862) and took it on 27 May 1863, dying there a few days later.', '苏丹·艾哈迈德汗取法拉后，多斯特·穆罕默德围攻赫拉特（1862年7月28日），1863年5月27日取之，数日后卒于该地。', start_month=7, start_day=28),
 ev('Murad Beg\'s conquest of Badakhshan', '穆拉德伯克征服巴达赫尚', 'evt.invasion', 1829, 1829, [(BAD, 'affected', 'end' if A4 else ''), (KUN, 'party', '')],
    'Muhammad Murad Beg of Kunduz defeated Mir Yar Beg, conquered Badakhshan and deported much of its population to the Kunduz marshes.', '昆都士之穆罕默德·穆拉德伯克败米尔·亚尔伯克，征服巴达赫尚，迁其大部人口于昆都士沼泽地带。'),
 ev('Afghan annexation of Badakhshan', '阿富汗兼并巴达赫尚', 'evt.annexation', 1873, 1873, [(BAD, 'affected', 'end'), (AFG, 'party', '')],
    'The governor of Afghan Turkestan, Naib Muhammad Alam Khan, deposed Mahmud Shah and appointed Hafizullah Khan governor of Badakhshan.', '阿富汗突厥斯坦总督纳伊卜·穆罕默德·阿拉姆汗废马哈茂德沙，委任哈菲祖拉汗为巴达赫尚总督。'),
 ev('Siege of Maimana (1849–1850)', '迈马纳之围（1849—1850年）', 'evt.siege', 1849, 1850, [(MAI, 'party', ''), (HER if A1 else DUR, 'party', '')],
    'Yar Mohammad Khan besieged Maimana for eleven months after Hukumat Khan refused tribute, and withdrew in defeat (September 1850).', '胡库马特汗拒绝纳贡后，亚尔·穆罕默德汗围迈马纳十一月，败退（1850年9月）。'),
 ev('Afghan conquest of Maimana (1876)', '阿富汗征服迈马纳（1876年）', 'evt.invasion', 1875, 1876, [(MAI, 'affected', 'end'), (AFG, 'party', '')],
    'Sher Ali\'s forces crushed the rebellion of Maimana and sacked the city; Afghan governors were appointed from March 1876.', '希尔·阿里之军平定迈马纳之叛并洗劫其城；1876年3月起委派阿富汗总督。'),
 ev('Treaty of Gandamak', '甘达马克条约', 'evt.treaty', 1879, 1879, [(AFG, 'affected', 'end'), (UK, 'party', '')],
    'Yaqub Khan signed the treaty on 26 May 1879: Britain took control of Afghanistan\'s foreign relations and frontier districts in return for a subsidy (S62: the start of the dependency gap).', '亚库布汗于1879年5月26日签约：英国掌控阿富汗外交与边境诸区以换取津贴（S62：依附中断之始）。', wikidata='Q1192965', start_month=5, start_day=26),
 ev('Treaty of Rawalpindi', '拉瓦尔品第条约', 'evt.treaty', 1919, 1919, [(AFG, 'party', 'start'), (UK, 'party', '')],
    'After the Third Anglo-Afghan War the treaty of 8 August 1919 ended the British control of Afghanistan\'s foreign relations.', '第三次英阿战争后，1919年8月8日之条约终结英国对阿富汗外交之控制。', wikidata='Q1069604', start_month=8, start_day=8),
 ev('Afghan Civil War (1928–1929)', '阿富汗内战（1928—1929年）', 'evt.civil_war', 1928, 1929, [(AFG, 'affected', 'phase')],
    'The Shinwari rising and the Saqqawist revolt overthrew Amanullah\'s reforms; Habibullah Kalakani took Kabul (17 January 1929) and Nadir Khan retook it (13 October 1929).', '辛瓦里起事与萨卡维叛乱推翻阿曼努拉之改革；哈比布拉·卡拉卡尼取喀布尔（1929年1月17日），纳迪尔汗收复之（1929年10月13日）。', wikidata='Q1636446'),
 ev('Constitution of 1964', '1964年宪法', 'evt.constitution', 1964, 1964, [(AFG, 'party', 'phase')],
    'The Loya Jirga adopted a constitution (signed 1 October 1964) that created an elected parliament and barred members of the royal family from the government.', '大支尔格通过宪法（1964年10月1日签署），设民选议会并禁止王室成员任政府职务。', start_month=10, start_day=1),
 ev('1973 Afghan coup d\'état', '1973年阿富汗政变', 'evt.coup', 1973, 1973, [(AFG, 'affected', 'end')],
    'Mohammad Daoud Khan seized power on 17 July 1973 while Zahir Shah was abroad, abolished the monarchy and proclaimed the Republic of Afghanistan.', '1973年7月17日查希尔沙出国期间穆罕默德·达乌德汗夺权，废除君主制，宣布成立阿富汗共和国。', wikidata='Q2309962', start_month=7, start_day=17),
 ev('Kokandi campaign against Karategin and Darvaz (1839)', '浩罕征喀拉特金与达尔瓦兹（1839年）', 'evt.invasion', 1839, 1839, [(DAR, 'affected', ''), (KOK, 'party', '')],
    'Madali Khan of Kokand conquered Karategin and Darvaz and forced Sultan Mahmud to pay tribute; Darvaz soon regained its independence.', '浩罕之马达里汗征服喀拉特金与达尔瓦兹，迫苏丹·马哈茂德纳贡；达尔瓦兹旋复独立。', src='enwiki;' + RU),
 ev('Bukharan conquest of Darvaz', '布哈拉征服达尔瓦兹', 'evt.invasion', 1877, 1878, [(DAR, 'affected', 'end'), (EMB, 'party', '')],
    'After Shah Siraj al-Din refused tribute, Bukharan troops invaded Darvaz (December 1877) and occupied it by the spring of 1878.', '沙·西拉杰丁拒绝纳贡后，布哈拉军入侵达尔瓦兹（1877年12月），至1878年春占领之。', src='enwiki;' + RU)]
if A5:
    EVS += [ev('Bukharan conquest of Shahrisabz (1751)', '布哈拉征服沙赫里萨布兹（1751年）', 'evt.invasion', 1751, 1751, [(SHZ, 'affected', 'end'), (BKH, 'party', '')],
               'Muhammad Rahim of Bukhara subdued Shahrisabz after three campaigns; the Keneges recovered the city a couple of years later.', '布哈拉之穆罕默德·拉希姆三度出征后降服沙赫里萨布兹；克内格斯部数年后收复其城。', src=RU, **C),
            ev('Nasrullah\'s conquest of Shahrisabz', '纳斯鲁拉征服沙赫里萨布兹', 'evt.invasion', 1858, 1858, [(SHZ, 'affected', 'end'), (EMB, 'party', '')],
               'After a long war Emir Nasrullah took Shahrisabz (1858); the population expelled his governor in 1860.', '经长期战争埃米尔纳斯鲁拉取沙赫里萨布兹（1858年）；1860年民众逐其总督。', src=RU),
            ev('Capture of Kitab (1870)', '攻取基塔布（1870年）', 'evt.siege', 1870, 1870, [(SHZ, 'affected', 'end'), (RUS, 'party', '')],
               'General Abramov stormed Kitab on 14 August 1870; Jura Beg and Baba Beg fled to Kokand, were handed over to Russia, and the oasis was given to Bukhara.', '阿布拉莫夫将军于1870年8月14日攻破基塔布；朱拉伯克与巴巴伯克逃往浩罕后被交与俄国，绿洲划归布哈拉。', src='enwiki;' + RU, start_month=8, start_day=14)]
lk('E02364', [(DUR, 'party', '')])

# ------------------------------------------------------------------ 9. records (exclusions.csv): tested and recorded (S176 C063, C065–C069)
REC = [dict(name_en='Khulm (Tashkurgan) under Kilich Ali Beg and his sons', name_zh='基利奇·阿里伯克及其诸子治下之胡勒姆（塔什库尔干）', start=1786, end=1850, outcome='defer', region_id=CA, related_polity_id=KUN, source='enwiki;' + RU,
            reason_en='Kilich Ali Beg made Khulm the strongest of the eastern khanates (c. 1786–1817, holding Balkh and Aibak; "the independent town of Khulm" in Meyendorff), but no dated ruler list after him can be read: his sons held Khulm as dependants of Murad Beg of Kunduz in the 1820s–1830s (V3 then fails) and Mir Wali until the Afghan conquest (1850); deferred until a list (Lee 1996) can be read (S176 C065; S182)',
            reason_zh='基利奇·阿里伯克使胡勒姆成为东部诸汗国中最强者（约1786—1817年，据巴尔赫与艾巴克；迈恩多夫称“独立之胡勒姆城”），然其后之统治者无可读之系年列表：其诸子于1820—1830年代为昆都士穆拉德伯克之附庸（时V3不合），米尔·瓦利至阿富汗征服（1850年）；待可读列表（李氏1996年）再议（S176 C065；S182）'),
       dict(name_en='Balkh and Akhcha khanates', name_zh='巴尔赫与阿克恰汗国', start=1747, end=1850, outcome='i5_v1', region_id=CA, related_polity_id=DUR, source='enwiki',
            reason_en='Balkh was ruled by Durrani governors after 1751 and, after the Durrani collapse, by khans set up or recognised by Bukhara and dominated by Khulm and Kunduz; Akhcha was a minor Uzbek khanate within the same system; the Afghans recovered both in 1849–1850 and 1855 (enwiki "Afghan Turkestan"; S176 C066; S182)',
            reason_zh='巴尔赫1751年后由杜兰尼总督治理，杜兰尼瓦解后由布哈拉所立或承认之汗统治，并受胡勒姆与昆都士支配；阿克恰为同一体系内之小乌兹别克汗国；阿富汗于1849—1850年与1855年收复二者（英文维基“阿富汗突厥斯坦”；S176 C066；S182）'),
       dict(name_en='Andkhoy, Shibirghan and Sar-e Pol khanates', name_zh='安德胡伊、希比尔甘与萨尔普勒汗国', start=1747, end=1875, outcome='defer', region_id=CA, related_polity_id=MAI, source='enwiki',
            reason_en='The Afshar khanate of Andkhoy and the Uzbek khanates of Shibirghan and Sar-i Pul (which seceded from Maimana in 1814) fought their own wars (1844–1845) between Bukhara, Herat and Kabul until the Afghan conquests of 1855–1875, but no continuous ruler list can be read (only Ghazanfar Khan and Sufi Khan of Andkhoy and Rustam Khan of Shibirghan are named, enwiki "Maimana Khanate"); deferred (S176 C067; S182)',
            reason_zh='安德胡伊之阿夫沙尔汗国与希比尔甘、萨里普勒（1814年脱离迈马纳）之乌兹别克汗国于布哈拉、赫拉特与喀布尔之间自行用兵（1844—1845年），至阿富汗1855—1875年之征服止，然无可读之连续统治者列表（英文维基“迈马纳汗国”仅载安德胡伊之加赞法尔汗与苏菲汗及希比尔甘之鲁斯塔姆汗）；暂缓（S176 C067；S182）'),
       dict(name_en='Shughnan, Roshan and Wakhan mirdoms', name_zh='舒格南、罗尚与瓦罕诸米尔国', start=1700, end=1895, outcome='i5_v3', region_id=CA, related_polity_id=BAD, source='enwiki;' + IR_DAR,
            reason_en='The Pamir mirdoms were "generally subject to Badakhshan" (Iranica "Darvāz"); Wakhan was "for the most part" a tributary of Badakhshan, its mir appointed by Murad Beg of Kunduz in 1838–1842 (enwiki "Wakhan Mirdom"), and Shughnan was a protectorate of Darvaz under Isma\'il Shah; they were divided between Afghanistan and Bukhara by the Pamir agreement (1895) (S176 C068; S182)',
            reason_zh='帕米尔诸米尔国“一般臣属巴达赫尚”（伊朗百科“达尔瓦兹”）；瓦罕“大体上”为巴达赫尚之纳贡者，1838—1842年其米尔由昆都士之穆拉德伯克委任（英文维基“瓦罕米尔国”），舒格南于伊斯玛仪沙时为达尔瓦兹之保护地；1895年帕米尔协定将其分属阿富汗与布哈拉（S176 C068；S182）'),
       dict(name_en='Karategin', name_zh='喀拉特金', start=1700, end=1877, outcome='i5_v3', region_id=CA, related_polity_id=DAR, source='enwiki;' + RU,
            reason_en='The shahs of Karategin (Garm) in the Rasht valley were "independent until 1868" with Kokand\'s claims ineffective (enwiki), but ruwiki calls Karategin a semi-independent shahdom subject to the mirs of Darvaz, with which it was united in the 1820s–1830s and which held it as a protectorate under Isma\'il Shah (1845–1863); no ruler list before Muhammad Rahim (1860s–1876) can be read; Bukhara annexed it (1876–1877) (S176 C063; S182)',
            reason_zh='拉什特河谷喀拉特金（加尔姆）诸沙“至1868年独立”，浩罕之主张无效（英文维基），然俄文维基称喀拉特金为臣属达尔瓦兹诸米尔之半独立沙国，1820—1830年代与之合一，伊斯玛仪沙时（1845—1863年）为其保护地；穆罕默德·拉希姆（1860年代—1876年）以前之统治者无可读列表；布哈拉于1876—1877年兼并之（S176 C063；S182）'),
       dict(name_en='Hisar, Kulob and Ura-Tyube beyliks', name_zh='希萨尔、库洛布与乌拉秋别伯克国', start=1750, end=1870, outcome='defer', region_id=CA, related_polity_id=EMB, source=RU,
            reason_en='Uzbek begs often independent of Bukhara and Kokand (Ura-Tyube disputed between them), but Kulob and Kurgan-Tyube were taken by Murad Beg of Kunduz (1832) and Kulob and Hisar paid tribute to Darvaz under Isma\'il Shah (ruwiki), and no dated ruler lists can be read; deferred (S176 C069; S182)',
            reason_zh='乌兹别克诸伯克常不受布哈拉与浩罕节制（乌拉秋别为二者所争），然库洛布与库尔干秋别为昆都士之穆拉德伯克所取（1832年），伊斯玛仪沙时库洛布与希萨尔向达尔瓦兹纳贡（俄文维基），且无可读之系年统治者列表；暂缓（S176 C069；S182）')]
if not A5:
    REC.append(dict(name_en='Shahrisabz beylik (the Keneges)', name_zh='沙赫里萨布兹伯克国（克内格斯）', start=1747, end=1870, outcome='defer', region_id=CA, related_polity_id=EMB, source='enwiki;' + RU,
                    reason_en='The Keneges begs of Shahrisabz and Kitab resisted Bukhara for most of 1747–1870 (Bukharan conquests 1751 and 1858; Abramov took Kitab in 1870), but only four begs can be named from readable sources (Ibrahim Biy, Alim Bi, Jura Beg, Baba Beg); deferred (S182 D5 b; S176 C064)',
                    reason_zh='沙赫里萨布兹与基塔布之克内格斯诸伯克于1747—1870年大部时间抵抗布哈拉（布哈拉1751年与1858年征服；1870年阿布拉莫夫取基塔布），然可读史料仅能举出四位伯克（伊卜拉欣·比、阿利姆·比、朱拉伯克、巴巴伯克）；暂缓（S182 D5 b；S176 C064）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **{k: v for k, v in r.items()})

# ------------------------------------------------------------------ 10. administrations (W10)
AD = lambda **kw: d.add_administration(**kw)
AD(name_en='British occupation of Afghanistan (1839–1842)', name_zh='英国占领阿富汗（1839—1842年）', type='military_occupation', start=1839, end=1842, admin_polity_ids=UK, native_polity_id=AFG, present_day_codes='AFG',
   certainty='certain', source='enwiki;' + ARCH, note_en='Kabul and eastern Afghanistan under the army of the Indus, which restored Shah Shuja (enthroned 7 August 1839; murdered 5 April 1842); his sons Fateh Jang and Shahpur reigned briefly in 1842 (archontology to April 1843); the British withdrew after the Kabul retreat and the punitive campaign (late 1842). Gap of P00965 (S182).',
   note_zh='印度河军治下之喀布尔与阿富汗东部，复立沙·舒贾（1839年8月7日即位，1842年4月5日遇害）；其子法提赫·让格与沙赫普尔于1842年短暂在位（archontology作至1843年4月）；喀布尔撤退与惩罚性战役后英军撤离（1842年末）。P00965之中断（S182）。')
AD(name_en='British occupation of Kandahar (1839–1842)', name_zh='英国占领坎大哈（1839—1842年）', type='military_occupation', start=1839, end=1842, admin_polity_ids=UK, native_polity_id=KAN, present_day_codes='AFG',
   certainty='certain', source='enwiki', note_en='Kandahar under the British garrison and Shah Shuja\'s governors from April 1839 until the evacuation (1842); the Dil brothers in exile in Persia. Gap of the Principality of Kandahar (S182).',
   note_zh='1839年4月起至撤离（1842年）英国驻军与沙·舒贾所委总督治下之坎大哈；迪勒诸兄弟流亡波斯。坎大哈公国之中断（S182）。')
AD(name_en='British protectorate over Afghanistan (1879–1919)', name_zh='英国保护下之阿富汗（1879—1919年）', type='protectorate', start=1879, end=1919, admin_polity_ids=UK, native_polity_id=AFG, present_day_codes='AFG',
   certainty='probable', source='enwiki', note_en='From the Treaty of Gandamak (1879) the amirs Abdur Rahman (from 1880) and Habibullah conducted foreign relations through Britain in return for a subsidy, while governing at home; Britain dealt with Russia over the Panjdeh crisis (1885), the Pamirs (1895) and the Durand Line (1893), until the Treaty of Rawalpindi (1919). Dependency gap of P00965 (S62, S182).',
   note_zh='自《甘达马克条约》（1879年）起，埃米尔阿卜杜拉赫曼（1880年起）与哈比布拉经由英国处理外交以换取津贴，内政自理；英国就彭狄危机（1885年）、帕米尔（1895年）与杜兰线（1893年）与俄国交涉，至《拉瓦尔品第条约》（1919年）止。P00965之依附中断（S62、S182）。')
if A2:
    HN = HER if A1 else DUR
    AD(name_en='Persian occupation of Herat (1856–1857)', name_zh='波斯占领赫拉特（1856—1857年）', type='military_occupation', start=1856, end=1857, admin_polity_ids=QAJ, present_day_codes='AFG',
       certainty='probable', source='enwiki', note_en='Herat after its capture by Persia (25 October 1856) until the evacuation under the Treaty of Paris (1857) (S182 D2 a).',
       note_zh='波斯攻取赫拉特（1856年10月25日）后至依《巴黎条约》撤离（1857年）（S182 D2 a）。')
    AD(name_en='Herat under Sultan Ahmad Khan (1857–1863)', name_zh='苏丹·艾哈迈德汗治下之赫拉特（1857—1863年）', type='client_state', start=1857, end=1863, admin_polity_ids=QAJ, present_day_codes='AFG',
       certainty='probable', source='enwiki', note_en='The Barakzai Sultan Ahmad Khan placed on the throne of Herat by Persia, minting coins in the Shah\'s name and paying tribute, then his son Shah Nawaz Khan, until Dost Mohammad took Herat (27 May 1863) (S182 D2 a: a foreign choice of an outsider, V1).',
       note_zh='波斯所立之巴拉克扎伊人苏丹·艾哈迈德汗据赫拉特，以沙之名铸币并纳贡，继以其子沙·纳瓦兹汗，至多斯特·穆罕默德取赫拉特（1863年5月27日）（S182 D2 a：外国择立之外人，V1）。')

# ------------------------------------------------------------------ 10b. relations: the Durrani successor states (Xuhui, 2026-11-16: label the Durrani–Herat line clearly)
if A1:
    d.add_relation(HER, DUR, 'split_from', start=1818, certainty='probable', source='enwiki;' + IR_KAM + ';' + IR_AF,
                   note_en='Durrani Empire → Herat State (1818): the Sadozai line of the Durrani Empire continued at Herat. When the Barakzai took Kabul and Kandahar, Shah Mahmud and Kamran withdrew to Herat, the last Sadozai enclave (to 1842). Herat State is the Durrani house\'s successor fragment, split off under R3 (S182 D1 a); it is not in the "Afghanistan" lineage (L0023), whose line runs Durrani Empire → Barakzai Afghanistan (1826).',
                   note_zh='杜兰尼帝国→赫拉特国（1818年）：杜兰尼帝国之萨多扎伊王统延续于赫拉特。巴拉克扎伊人取喀布尔与坎大哈后，马哈茂德沙与卡姆兰退据赫拉特，为萨多扎伊最后之据点（至1842年）。赫拉特国为杜兰尼王室之继承残部，依R3分立（S182 D1 a）；不属“阿富汗”谱系（L0023），该谱系为杜兰尼帝国→巴拉克扎伊阿富汗（1826年）。')
d.add_relation(KAN, DUR, 'split_from', start=1818, certainty='probable', source='enwiki',
               note_en='Durrani Empire → Principality of Kandahar (1818): founded by Sher Dil Khan as a breakaway from the Durrani Empire after Fath Khan\'s murder (enwiki); one of the three Durrani successor principalities with Kabul and Herat.',
               note_zh='杜兰尼帝国→坎大哈公国（1818年）：法特赫汗遇害后希尔·迪勒汗自杜兰尼帝国分立而建（英文维基）；与喀布尔、赫拉特并为杜兰尼三继承公国之一。')
d.add_relation(KAN, AFG, 'merged_into', start=1856, certainty='probable', source='enwiki', note_en='Dost Mohammad took Kandahar (September 1856).', note_zh='多斯特·穆罕默德取坎大哈（1856年9月）。')
if A1:
    d.add_relation(HER, AFG, 'merged_into', start='' if A2 else 1863, certainty='probable', source='enwiki',
                   note_en='Dost Mohammad took Herat (27 May 1863)' + (', after the Persian years 1856–1863 (administrations).' if A2 else '.'),
                   note_zh='多斯特·穆罕默德取赫拉特（1863年5月27日）' + ('，此前为1856—1863年波斯时期（见属地表）。' if A2 else '。'))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16) and flags
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(HOT, 'Hotaki Dynasty', 'same', 'Q627449', 'Snapshots 1709–1737 (5 to 1,918 thousand km², Persia included 1721–1733); the data has 1709–1738 (date_check: Kandahar fell in March 1738)', '快照1709—1737年（0.5万至191.8万平方公里，1721—1733年含波斯）；本数据作1709—1738年（date_check：坎大哈于1738年3月陷落）')
CW(DUR, 'Durrani Empire', 'same', 'Q467627', 'Snapshots 1748–1827 (0.05–2.20 million km²); the data has 1747–' + ('1818 (date_check: Cliopatria continues the polygon over Herat, Kandahar and Kabul to 1827)' if A1 else f'{HER_END} (date_check: the Herat years after 1827 are not drawn)'),
   '快照1748—1827年（5万至220万平方公里）；本数据作1747—' + ('1818年（date_check：Cliopatria将该多边形延续至1827年，覆盖赫拉特、坎大哈与喀布尔）' if A1 else f'{HER_END}年（date_check：1827年后之赫拉特时期未绘）'))
if A1:
    CW(HER, 'Durrani Empire', 'part', 'Q467627', 'Herat is part of the Cliopatria "Durrani Empire" polygon of 1820–1827; no polygon for Herat after 1827', '赫拉特为Cliopatria“Durrani Empire”1820—1827年多边形之一部分；1827年后赫拉特无多边形')
CW(KAN, 'Durrani Empire', 'part', 'Q467627', 'Kandahar is part of the Cliopatria "Durrani Empire" polygon of 1820–1827; no polygon for the principality after 1827', '坎大哈为Cliopatria“Durrani Empire”1820—1827年多边形之一部分；1827年后该公国无多边形')
CW(AFG, 'Emirate of Afghanistan', 'same', 'Q1335260', 'Snapshots 1828–1925 (0.64–0.88 million km²; the polygons of 1828–1855 draw the whole country, Herat and Kandahar included); the data has 1826–1839, 1842–1879 and 1919– (date_check: the dependency gap 1879–1919 is drawn)', '快照1828—1925年（64万至88万平方公里；1828—1855年多边形绘及全国，含赫拉特与坎大哈）；本数据作1826—1839年、1842—1879年与1919年起（date_check：1879—1919年依附中断亦绘入）')
CW(AFG, 'Kingdom of Afghanistan', 'same', 'Q1138904', 'Snapshots 1926–1972 (0.64 million km²); the data continues the polity to 1973 (the kingdom is a phase of the Barakzai polity, v1.7)', '快照1926—1972年（64万平方公里）；本数据将本政权延续至1973年（王国为巴拉克扎伊政权之一阶段，v1.7）')
FL = [(1919, 1921, 'Flag of Afghanistan (1919-1928).svg', 'Flag of the Emirate of Afghanistan (1919–1921)', '阿富汗埃米尔国旗（1919—1921年）',
       'Black field with the white emblem of mosque, flags and wreath surrounded by an eight-pointed sunburst (FOTW 1919–1928); the black national flag of the war of independence (Iranica "Flags ii").', '黑底，白色清真寺、旗帜与花环徽章外绕八角光芒（FOTW 1919—1928年）；独立战争之黑色国旗（伊朗百科“旗帜ii”）。'),
      (1921, 1926, 'Flag of Afghanistan (1921-1928).svg', 'Flag of the Emirate of Afghanistan (1921–1926)', '阿富汗埃米尔国旗（1921—1926年）',
       'The same black flag with the mosque emblem in an oval (enwiki "Flag of Afghanistan", fourth flag).', '同样之黑旗，清真寺徽章置于椭圆内（英文维基“阿富汗国旗”，第四面旗）。'),
      (1926, 1928, 'Flag of Afghanistan (1926–1928).svg', 'Flag of the Kingdom of Afghanistan (1926–1928)', '阿富汗王国旗（1926—1928年）',
       'Black flag with the modernised royal arms adopted when Amanullah took the title king (enwiki).', '阿曼努拉称王时采用之黑旗，饰以更新之王室纹章（英文维基）。'),
      (1928, 1929, 'Flag of Afghanistan (1928).svg', 'Flag of the Kingdom of Afghanistan (1928–1929)', '阿富汗王国旗（1928—1929年）',
       'The vertical black, red and green tricolour with the emblem of mountains, sun and wheat sheaves, approved by the loya jirga on 2 September 1928 (Iranica "Flags ii"; FOTW). The flags of the Saqqawist months of 1929 are uncertain (FOTW: similar to 1919–1928) and not stored.', '1928年9月2日大支尔格通过之黑、红、绿竖三色旗，饰以山峦、旭日与麦穗徽章（伊朗百科“旗帜ii”；FOTW）。1929年萨卡维时期之旗不确定（FOTW：类似1919—1928年之旗），不予存录。'),
      (1929, 1931, 'Flag of Afghanistan (1929–1931).svg', 'Flag of the Kingdom of Afghanistan (1929–1931)', '阿富汗王国旗（1929—1931年）',
       'Nadir Shah restored the black, red and green tricolour (Britannica), with the octagram emblem of Amanullah\'s first flag (globalsecurity.org).', '纳迪尔沙恢复黑、红、绿三色旗（大英百科），饰以阿曼努拉首面旗之八角星徽（globalsecurity.org）。'),
      (1931, 1973, 'Flag of Afghanistan (1931–1973).svg', 'Flag of the Kingdom of Afghanistan (1931–1973)', '阿富汗王国旗（1931—1973年）',
       'The tricolour with the enlarged emblem without rays, used from 27 March 1931 under Nadir Shah and Zahir Shah until the end of the monarchy (Britannica: the tricolour continued in use from 1929 to 1973).', '饰以去光芒之放大徽章之三色旗，1931年3月27日起于纳迪尔沙与查希尔沙时使用，至君主制终结（大英百科：三色旗自1929年沿用至1973年）。')]
for s_, e_, f_, nen_, nzh_, xen, xzh in FL:
    d.add_flag(AFG, start=s_, end=e_, commons_file=f_, evidence='official', source='enwiki;' + FOTW_AF + ';' + IR_FLAG + ';' + BRIT_FL, certainty='probable',
               name_en=nen_, name_zh=nzh_, note_en=xen, note_zh=xzh)

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #8 Mughal Empire (1557–1707), #11 Ottoman Empire,
#     #12 Rouran, #6 Western Qin (typical small state). No S grade; one A (the Durrani Military under Ahmad Shah).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE_ = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE_[0] + en, LE_[1] + zh)
ORD = le('C', 'ordinary for the region and time.', '本地区当时一般水平。')
GUN_T = g('C', 'Matchlocks, swivel guns on camels and some cannon.', '火绳枪、驼载回旋炮与少量火炮。')
MOUNT_T = le('C', 'terraced valley farming and fortified villages.', '河谷梯田农业与设防村落。')
OASIS_T = g('C', 'Canal irrigation and brick fortresses of the oases.', '绿洲之渠道灌溉与砖砌要塞。')
MOD_T = g('C', 'Rifles and artillery bought abroad; little industry.', '外购步枪与火炮；工业甚少。')
TRADE_C = g('C', 'Caravan trade between India, Persia and Bukhara.', '印度、波斯与布哈拉间之商队贸易。')
RT = {}
RT[HOT] = [CC(TRADE_C, g('B', 'Defeated two Safavid armies (1711).', '两败萨非之军（1711年）。'), ORD, GUN_T, g('C', 'A tribal chief ruling through the jirga.', '借支尔格统治之部落首领。'), ORD),
           CC(TRADE_C, g('B', 'Took Kerman; won at Gulnabad (1722).', '取克尔曼；胜于古尔纳巴德（1722年）。'), ORD, GUN_T, g('D', 'Mahmud killed his uncle to take power.', '马哈茂德杀叔夺权。'), ORD),
           CC(g('D', 'Isfahan starved and sacked; trade collapsed.', '伊斯法罕饥荒遭劫；贸易崩溃。'), g('C', 'Held Isfahan; lost ground to Ottomans and Russians.', '据伊斯法罕；为奥斯曼与俄国所削。'), ORD, GUN_T, g('D', 'A small Afghan garrison over a hostile Persia.', '少数阿富汗驻军统治敌对之波斯。'), g('D', 'Massacres of Safavid princes and scholars.', '屠杀萨非王子与学者。')),
           CC(TRADE_C, g('C', 'Raids on Kerman; held Kandahar for a year.', '袭掠克尔曼；守坎大哈一年。'), ORD, GUN_T, g('C', 'Hussain ruled Kandahar with the Ghilji chiefs.', '侯赛因与吉尔扎伊首领治坎大哈。'), ORD)]
RT[DUR] = [CC(g('B', 'Plunder of India and the Punjab revenues.', '劫掠印度与旁遮普之岁入。'), g('A', 'Sacked Delhi (1757); crushed the Marathas at Panipat (1761).', '洗劫德里（1757年）；于帕尼帕特大败马拉塔（1761年）。'), g('B', 'Ahmad Shah\'s Pashto poetry; court patronage.', '艾哈迈德沙之普什图语诗作；宫廷赞助。'), GUN_T, g('B', 'Royal council of Durrani chiefs; tribal fiefs for service.', '杜兰尼首领之御前会议；以封地酬劳部落兵役。'), ORD),
           CC(g('B', 'Revenues from Kashmir, Multan and Sindh.', '克什米尔、木尔坦与信德之岁入。'), g('C', 'Defended Multan; lost the Punjab to the Sikhs.', '保木尔坦；失旁遮普于锡克。'), g('B', 'Kabul court; Timur Shah\'s Persian poetry.', '喀布尔宫廷；帖木儿沙之波斯语诗作。'), GUN_T, g('B', 'Qizilbash guard and court officials against the chiefs.', '以奇兹尔巴什卫队与朝官制衡诸首领。'), ORD),
           CC(le('C', 'revenues lost with the provinces.', '岁入随诸省丧失。'), g('C', 'Civil wars; Kashmir and Multan lost to the Sikhs.', '内战；失克什米尔与木尔坦于锡克。'), ORD, GUN_T, g('D', 'Rival shahs; real power with the vizier Fath Khan.', '诸沙争立；实权在维齐尔法特赫汗。'), g('D', 'Blindings and civil war among the princes.', '诸王子相互刺瞎与内战。'))]
HER_RT = [CC(g('C', 'Herat\'s caravan and carpet trade.', '赫拉特之商队与地毯贸易。'), g('B', 'Withstood the Qajar siege of 1837–1838.', '抵御1837—1838年卡扎尔围城。'), ORD, OASIS_T, g('D', 'Shah and son in rivalry; the vizier held power.', '父子争权；维齐尔掌权。'), g('D', 'Slave raiding and famine during the siege.', '掠奴与围城中之饥荒。')),
          CC(g('C', 'Recovery of Herat\'s agriculture and trade.', '赫拉特农业与贸易之复苏。'), g('C', 'Conquered the Aimaq; failed before Maimana.', '征服艾马克；顿挫于迈马纳城下。'), ORD, OASIS_T, g('C', 'Yar Mohammad\'s military reforms with Persian help.', '亚尔·穆罕默德借波斯之助改革军制。'), ORD)]
HER_RT += ([CC(le('C', 'trade disrupted by siege.', '贸易为围城所扰。'), g('D', 'Herat fell to Persia (1856).', '赫拉特陷于波斯（1856年）。'), ORD, OASIS_T, g('D', 'Coups among viziers and princes.', '维齐尔与王子之间之政变。'), ORD)] if A2 else
           [CC(le('C', 'trade disrupted by siege.', '贸易为围城所扰。'), g('D', 'Herat fell to Persia (1856).', '赫拉特陷于波斯（1856年）。'), ORD, OASIS_T, g('D', 'Coups among viziers and princes.', '维齐尔与王子之间之政变。'), ORD),
            CC(le('C', 'Herat\'s trade under Persian protection.', '波斯保护下之赫拉特贸易。'), g('C', 'Took Farah (1862); fell to Dost Mohammad (1863).', '取法拉（1862年）；亡于多斯特·穆罕默德（1863年）。'), ORD, OASIS_T, g('C', 'A Barakzai prince ruling under Persian protection.', '受波斯保护之巴拉克扎伊王公。'), ORD)])
if A1:
    RT[HER] = HER_RT
else:
    RT[DUR] += HER_RT
RT[MAI] = [CC(le('C', 'agriculture and horse breeding.', '农业与养马。'), g('C', 'Served in Ahmad Shah\'s armies.', '随艾哈迈德沙之军征战。'), ORD, OASIS_T, g('C', 'Ming khans with the Uzbek begs.', '明格诸汗与乌兹别克诸伯克。'), ORD),
           CC(le('C', 'agriculture and the slave trade.', '农业与奴隶贸易。'), g('C', 'Wars among the Chahar Wilayat khanates.', '四州诸汗国间之战。'), ORD, OASIS_T, g('D', 'Secession of Sar-i Pul; a Persian regency (1830).', '萨里普勒脱离；波斯摄政（1830年）。'), ORD),
           CC(le('C', 'agriculture and the slave trade.', '农业与奴隶贸易。'), g('C', 'Held out against Herat\'s siege (1849–1850).', '抵御赫拉特之围（1849—1850年）。'), ORD, OASIS_T, g('D', 'Brothers in rivalry; caught between Bukhara and Kabul.', '兄弟相争；夹于布哈拉与喀布尔之间。'), ORD)]
if not A3:
    RT[MAI].append(CC(le('C', 'agriculture.', '农业。'), le('C', 'no wars of its own after 1880.', '1880年后无自主之战。'), ORD, OASIS_T, g('D', 'Khans under the amir\'s control.', '诸汗受埃米尔控制。'), ORD))
RT[AFG] = [CC(TRADE_C, g('B', 'Defeated the Sikhs at Jamrud (1837).', '于贾姆鲁德败锡克（1837年）。'), ORD, GUN_T, g('C', 'Dost Mohammad ruled Kabul through his kinsmen.', '多斯特·穆罕默德借族人治喀布尔。'), ORD),
           CC(TRADE_C, g('B', 'Reconquered Balkh, Kandahar, Kunduz and Herat.', '收复巴尔赫、坎大哈、昆都士与赫拉特。'), ORD, GUN_T, g('B', 'Reunified the country with sons as governors.', '以诸子为总督重新统一国家。'), ORD),
           CC(g('C', 'Sher Ali\'s postal service and first newspaper.', '希尔·阿里之邮政与首份报纸。'), g('C', 'Civil war (1863–1868); defeated by Britain (1878–1879).', '内战（1863—1868年）；败于英国（1878—1879年）。'), ORD, MOD_T, g('B', 'Sher Ali\'s cabinet and a standing army.', '希尔·阿里之内阁与常备军。'), ORD),
           CC(g('C', 'Customs reform and new roads.', '关税改革与新筑道路。'), g('C', 'Won independence in the war of 1919.', '于1919年战争中赢得独立。'), g('B', 'Schools for girls, newspapers and the Pashto movement.', '女子学校、报刊与普什图语运动。'), MOD_T, g('B', 'First constitution (1923) and reforming ministries.', '首部宪法（1923年）与改革部会。'), g('C', 'Reforms in dress, women\'s rights and law, provoking revolt.', '服饰、妇女权利与法律之改革，激起叛乱。')),
           CC(g('D', 'Taxes abolished; the treasury looted.', '废除赋税；国库遭掠。'), g('C', 'Held Kabul for nine months.', '据喀布尔九月。'), g('D', 'Schools closed by the Saqqawists.', '萨卡维关闭学校。'), MOD_T, g('D', 'A rebel regime never controlling the whole country.', '从未控制全国之叛乱政权。'), g('D', 'Looting and reprisals in Kabul.', '喀布尔之劫掠与报复。')),
           CC(le('C', 'recovery after the civil war.', '内战后之复苏。'), g('C', 'Put down the Saqqawists and tribal revolts.', '平定萨卡维与部落叛乱。'), ORD, MOD_T, g('C', 'Royal rule under the constitution of 1931.', '1931年宪法下之王权统治。'), g('C', 'Amanullah\'s social reforms reversed.', '废止阿曼努拉之社会改革。')),
           CC(g('C', 'National Bank (1934), Helmand project, Soviet and American aid.', '国家银行（1934年）、赫尔曼德工程、苏美援助。'), g('C', 'Neutral in the war; Pashtunistan border clashes.', '大战中立；普什图尼斯坦边境冲突。'), g('C', 'Kabul University (1946), Pashto academy, Radio Kabul.', '喀布尔大学（1946年）、普什图语学会、喀布尔电台。'), MOD_T, g('C', 'Musahiban family premiers; Daoud\'s centralised state.', '穆萨希班家族首相；达乌德之集权国家。'), g('C', 'Voluntary unveiling of women (1959).', '妇女自愿去面纱（1959年）。')),
           CC(g('D', 'Drought and famine (1971–1972).', '旱灾与饥荒（1971—1972年）。'), le('C', 'no wars.', '无战事。'), g('C', 'Free press and student politics in Kabul.', '喀布尔之言论自由与学生政治。'), MOD_T, g('C', 'Elected parliament but no legal parties; five cabinets.', '民选议会而无合法政党；五届内阁。'), g('C', 'Women voted and sat in parliament.', '妇女投票并任议员。'))]
RT[SDZ] = [CC(le('C', 'Herat\'s agriculture under war.', '战争中之赫拉特农业。'), g('C', 'Fought the Hotaki and the Safavid armies.', '与霍塔克及萨非军交战。'), ORD, GUN_T, g('D', 'Seven sultans in sixteen years.', '十六年间七位苏丹。'), ORD)]
RT[KAN] = [CC(TRADE_C, g('C', 'Tribute from Sindh and Baluchistan until 1826.', '至1826年受信德与俾路支斯坦之贡。'), ORD, GUN_T, g('D', 'Four brothers sharing and disputing the state.', '四兄弟分治而争。'), g('D', 'Notorious for brutal punishments.', '以酷刑著称。')),
           CC(TRADE_C, g('C', 'Expansion into Sistan; rivalry with Herat.', '向锡斯坦扩张；与赫拉特相争。'), ORD, GUN_T, g('D', 'Succession war on Kohan Dil\'s death.', '科汉·迪勒卒后之继承之战。'), g('D', 'Flaying and live burial as punishments.', '剥皮与活埋等刑罚。'))]
RT[KUN] = [CC(le('C', 'agriculture of the Kunduz valley.', '昆都士河谷农业。'), g('C', 'Qataghan raids into Badakhshan.', '卡塔甘人袭掠巴达赫尚。'), ORD, OASIS_T, g('C', 'A tribal khan and his begs.', '部落之汗及其伯克。'), ORD),
           CC(g('C', 'Slave trade and tolls on the Kabul–Bukhara road.', '奴隶贸易与喀布尔—布哈拉商道之通行税。'), g('B', 'Conquered Badakhshan and lands beyond the Oxus.', '征服巴达赫尚与阿姆河外诸地。'), ORD, OASIS_T, g('C', 'Murad Beg ruled through dependent mirs.', '穆拉德伯克借附庸诸米尔统治。'), g('D', 'Mass deportations from Badakhshan; slave raids.', '自巴达赫尚大规模迁徙人口；掠奴。')),
           CC(le('C', 'agriculture and the slave trade.', '农业与奴隶贸易。'), g('D', 'Lost the trans-Oxus lands; conquered by Kabul.', '失阿姆河外诸地；为喀布尔所征服。'), ORD, OASIS_T, g('D', 'Weak heirs of Murad Beg.', '穆拉德伯克之孱弱后嗣。'), ORD)]
LAPIS = g('C', 'Lapis lazuli and ruby mines; slave trade.', '青金石与红宝石矿；奴隶贸易。')
RT[BAD] = [CC(LAPIS, le('C', 'local wars with the Qataghan.', '与卡塔甘之地方战争。'), g('C', 'The shrine of the cloak at Fayzabad.', '费扎巴德之斗篷圣祠。'), MOUNT_T, g('D', 'The land divided among Yar Beg\'s sons (1708).', '亚尔伯克分地诸子（1708年）。'), ORD),
           CC(LAPIS, g('C', 'Invaded Chitral (1751); fought Darvaz.', '侵吉德拉尔（1751年）；与达尔瓦兹交战。'), ORD, MOUNT_T, g('C', 'Mirs over dependent mountain principalities.', '统领附庸山地诸公国之米尔。'), g('D', 'Thousands of Chitralis enslaved.', '数千吉德拉尔人被奴役。')),
           CC(LAPIS, g('D', 'Overrun by the Durranis and the Qataghan.', '为杜兰尼与卡塔甘所蹂躏。'), ORD, MOUNT_T, g('D', 'Obscure and short-lived mirs.', '记载不详且短命之诸米尔。'), ORD),
           CC(LAPIS, le('C', 'held Kunduz briefly (1866–1867).', '一度据昆都士（1866—1867年）。'), ORD, MOUNT_T, g('C', 'Mirs tributary to Kabul.', '向喀布尔纳贡之米尔。'), ORD)]
RT[DAR] = [CC(le('C', 'mountain farming and gold washing.', '山地农业与淘金。'), g('C', 'Held Wakhan, Roshan and Shughnan as tributaries.', '以瓦罕、罗尚与舒格南为藩属。'), ORD, MOUNT_T, g('C', 'Shahs ruling through patronage.', '借恩庇统治之诸沙。'), ORD),
           CC(le('C', 'mountain farming.', '山地农业。'), g('C', 'Beat Badakhshan at Gharjvin (1749); repelled Murad Beg.', '于加尔吉温败巴达赫尚（1749年）；击退穆拉德伯克。'), ORD, MOUNT_T, g('C', 'A confederation of brother shahs.', '兄弟诸沙之联合统治。'), ORD),
           CC(le('C', 'mountain farming.', '山地农业。'), g('C', 'Protectorates over Karategin and Shughnan.', '保护喀拉特金与舒格南。'), ORD, MOUNT_T, g('C', 'Isma\'il Shah\'s tributaries Kulob and Hisar.', '伊斯玛仪沙之纳贡者库洛布与希萨尔。'), ORD)]
if A5:
    RT[SHZ] = [CC(le('C', 'oasis agriculture.', '绿洲农业。'), le('C', 'resisted Bukhara for four years.', '抵抗布哈拉四年。'), ORD, OASIS_T, g('C', 'Keneges begs of one family.', '同一家族之克内格斯诸伯克。'), ORD),
               CC(le('C', 'oasis agriculture and crafts.', '绿洲农业与手工业。'), g('C', 'Withstood about thirty Bukharan campaigns.', '抵御约三十次布哈拉征伐。'), ORD, OASIS_T, le('C', 'begs ruling the oasis forts.', '统领绿洲诸堡之伯克。'), ORD),
               CC(le('C', 'oasis agriculture.', '绿洲农业。'), g('C', 'Besieged Samarkand (1868); fell to Abramov.', '围攻撒马尔罕（1868年）；败于阿布拉莫夫。'), ORD, OASIS_T, g('C', 'Two begs ruling Shahr and Kitab.', '二伯克分治沙赫尔与基塔布。'), ORD)]
RSRC = {HOT: 'enwiki;zhwiki', DUR: 'enwiki;' + IR_AF, MAI: 'enwiki', AFG: 'enwiki;' + IR_DOST, SDZ: 'enwiki;' + IR_HER, KAN: 'enwiki',
        KUN: 'enwiki;' + RU, BAD: 'enwiki', DAR: 'enwiki;' + IR_DAR}
if A1:
    RSRC[HER] = 'enwiki;' + IR_KAM
if A5:
    RSRC[SHZ] = 'enwiki;' + RU
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
