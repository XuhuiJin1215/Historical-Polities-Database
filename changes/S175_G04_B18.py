"""S175 — S3-G04-B18: the Maldives and the modern states, with the G04 (South Asia) region close. PROPOSED and APPLIED 2026-11-16 (D1–D4 a, D5 c; Xuhui).
Report notes/sessions/2026-11-16-S175-G04-B18-close.md. Template: changes/S174_G04_B17.py. South Asia Rules R1–R7 a (standards v1.49).

Batch (S151 plan): Sultanate of the Maldive Islands (P00532), Republic of Maldives (P01220), Kingdom of Bhutan (P01054), Union of India
(P01122), Pakistan (P01123), Republic of India (P01142), Islamic Republic of Pakistan (P01150), People's Republic of Bangladesh (P01236),
Federal Democratic Republic of Nepal (P01352); test: Free Dadra and Nagar Haveli (C196); records: the insurgent proclamations (C198, R6 a);
the Mujibnagar start of Bangladesh (C199); administrations (W10, C180: Portuguese, French, Danish and Dutch India; the Maldives and Bhutan).

Switches (recommendation first; see the report):
  D1 Maldives 1558–1573: 'a' a gap (the Portuguese garrison at Malé ruled for 15 years); the sultanate continues in 1573 (§3.3: the
     Hilaalee king Dom Manoel, Hassan IX, restored by treaty in absentia with the Utheemu regents; 15 years) | 'b' no gap (the Portuguese
     period is a phase, its captain Andiri Andirin stored as effective ruler for Dom Manoel).
  D2 Maldives start: 'a' c. 1121, Koimala, the first king of all the atolls in the chronicles, of the same house as Dhovemi, who converted
     in 1153 (a change of religion and title is no new polity: v1.7, v1.19) | 'b' 1153 (legacy), with Koimala as the nominal start.
  D3 Prime ministers under military and president-dominated rule (Pakistan 1977–1988 and 1999–2008, Bangladesh 1975–1991): 'a' those
     periods are military regimes (Britannica: "power effectively remained with the army"), so the subordinate prime ministers are not
     stored (A.3: junta chief + head of state) | 'b' the civilianised years (Pakistan 1985–1988 and 2002–2008, Bangladesh 1979–1982 and
     1986–1991) are parliamentary or premier-presidential and their prime ministers are kept (two phases more in each country).
  D4 Bhutan 1998–2008: 'a' constitutional monarchy from the King's devolution of executive power to the elected Council of Ministers
     (1998); the ten rotating chairmen are kept as heads of government | 'b' absolute monarchy to the constitution of 2008; the chairmen
     are deleted (A.3).
  D5 Dominion labels: 'a' Dominion of India, Dominion of Pakistan and (for consistency) Dominion of Ceylon, the conventional names
     (enwiki article titles); the official short names India, Pakistan, Ceylon kept as official names | 'b' labels kept (Union of India,
     Pakistan, Ceylon).

Run from the repo root:  python changes/S175_G04_B18.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S175_{k}', 'c' if k == 'D5' else 'a') for k in KEYS}
assert all(SW[k] in ('abc' if k == 'D5' else 'ab') for k in KEYS), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
C5 = SW['D5'] == 'c'
d = Data('.', session='S175')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
MSU, MRE, BHU, DIN, DPK, IND, PAK, BGD, NPL = ('P00532', 'P01220', 'P01054', 'P01122', 'P01123', 'P01142', 'P01150', 'P01236', 'P01352')
UK, PORT, PORTR, KNEP, DRUK, PRC, CEY, SRL, DEN = ('P00859', 'P00528', 'P01059', 'P00892', 'P00821', 'P01138', 'P01129', 'P01240', 'P00409')
DUTCH, BATAV, NETH = 'P00812', 'P00905', 'P00950'
FRANCE = ';'.join(['P00339', 'P00904', 'P00920', 'P00949', 'P00972', 'P01001', 'P01008', 'P01033', 'P01115'])
TAG = ('S3-G04-B18 (S175): ', 'S3-G04-B18（S175）：')
CLIO = 'cliopatria'
CIA = 'cia_wfb_s_asia'
BRM = 'britannica_maldives'
LOCM = 'loc_maldives'
EBM = 'eb1911_maldives'
BRB = 'britannica_bangladesh'
MS0 = 1121 if A2 else 1153

# ------------------------------------------------------------------ sources
d.add_source(CIA, 'Central Intelligence Agency, The World Factbook (South Asia): total areas India 3,287,263 km², Pakistan 796,095 km², Bangladesh 148,460 km², Nepal 147,181 km², Bhutan 38,394 km², Maldives 298 km²',
             'https://www.cia.gov/the-world-factbook/', DATE, 'Areas as published in the country profiles (figures used for every modern phase, D15).')
d.add_source(BRM, 'Encyclopaedia Britannica, "Maldives: History" (search extract read)', 'https://www.britannica.com/place/Maldives/History', DATE,
             'The Portuguese forcibly established themselves in Male from 1558 until their expulsion in 1573.')
d.add_source(LOCM, 'Library of Congress, Federal Research Division, Maldives: A Country Study (1994) (countrystudies.us/maldives/1.htm; search extract read)', 'https://countrystudies.us/maldives/1.htm', DATE,
             'Except for a brief period of Portuguese occupation from 1558–73, Maldives has remained independent; in 1558 the Portuguese established themselves, administering the islands from Goa; fifteen years later Muhammad Thakurufaan organised a popular revolt and drove them out; a British protectorate until 1953, when the sultanate was suspended and the First Republic declared under Muhammad Amin Didi; the sultanate restored in 1954.')
d.add_source(EBM, 'Encyclopaedia Britannica, 11th ed. (1911), "Maldive Islands" (read at en.wikisource)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Maldive_Islands', DATE,
             'After repeated Portuguese attempts from about 1518 and raids by the Mopla pirates, the Maldivians sent tokens of homage and claims of protection to the rulers of Ceylon (the first recorded in 1645); the hereditary sultan is tributary to the British government of Ceylon; the sultan resides at Malé; Pyrard de Laval was wrecked there in 1602 and detained five years.')
d.add_source(BRB, 'Encyclopaedia Britannica, "Bangladesh: Government and society" and "Bangladesh since independence" (search extracts read)', 'https://www.britannica.com/place/Bangladesh/Government-and-society', DATE,
             'In 1975 a military coup led to a regime of martial law, and, though the form of government that followed was a mixture of presidential and parliamentary systems, power effectively remained with the army; additional periods of martial law in the 1980s; in 1991 a parliamentary system was restored. On 24 March 1982 Ershad ejected Sattar and took over as chief martial-law administrator; in December 1983 he assumed the office of president.')
if not any(s['source_id'] == CLIO for s in d.t['sources']):
    d.add_source(CLIO, 'Cliopatria (Seshat Global History Databank), polities-only release v0.21, CC BY 4.0', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')

def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
CONTEMP = TIER('A', 'contemporary records throughout.', '全程有同时代记载。')

# ------------------------------------------------------------------ 0. vocabulary
for pid_, lat, lon, qid, title in [('place.male', '4.17528', '73.50889', 'Q9347', 'Malé'), ('place.thimphu', '27.47222', '89.63611', 'Q9270', 'Thimphu'),
                                   ('place.new_delhi', '28.6139', '77.2089', 'Q987', 'New Delhi'), ('place.karachi', '24.86', '67.01', 'Q8660', 'Karachi'),
                                   ('place.islamabad', '33.69306', '73.06389', 'Q1362', 'Islamabad'), ('place.dhaka', '23.76444', '90.38889', 'Q1354', 'Dhaka'),
                                   ('place.punakha', '27.58333', '89.85833', 'Q826112', 'Punakha')]:
    d.set_term('places', pid_, source=W, reason=f'coordinates and QID from the enwiki API ("{title}")', lat=lat, lon=lon, wikidata=qid)
d.add_term('places', id='place.rawalpindi', en='Rawalpindi', zh='拉瓦尔品第', modern_en='Rawalpindi', modern_zh='拉瓦尔品第', country='PAK', source=W,
           note_en='Interim capital of Pakistan while Islamabad was built (1959–1967)', note_zh='伊斯兰堡建设期间巴基斯坦之临时首都（1959—1967年）', lat='33.6', lon='73.03333', wikidata='Q93230')
for tid, en, zh, note_en, note_zh in [
        ('title.chief_martial_law_administrator', 'Chief Martial Law Administrator', '军法管制首席执行官', 'Head of a martial-law regime in Pakistan and Bangladesh (CMLA)', '巴基斯坦与孟加拉国军法管制政权之首脑'),
        ('title.chief_executive_shouxi', 'Chief Executive', '首席执行官', 'Pervez Musharraf\'s title as head of the Pakistani government after the coup of 1999', '1999年政变后穆沙拉夫主持巴基斯坦政府之称号'),
        ('title.chief_adviser', 'Chief Adviser', '首席顾问', 'Head of a caretaker or interim government (Bangladesh, Bhutan)', '看守或临时政府之首脑（孟加拉国、不丹）'),
        ('title.chairman_of_baksal', 'Chairman of BAKSAL', '孟加拉农工人民联盟主席', 'Leader of the single legal party of Bangladesh in 1975', '1975年孟加拉国唯一合法政党之领导人')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=note_en, note_zh=note_zh, gender='n', source=W)

# ------------------------------------------------------------------ 1. polity fields and names
d.set_polity(MSU, enwiki='Sultanate of the Maldive Islands', wikidata='Q11344632', source=W)
d.set_polity(MRE, enwiki='Maldives', wikidata='Q826', source=W)
d.set_polity(BHU, enwiki='Bhutan', wikidata='Q917', source=W)
d.set_polity(DIN, enwiki='Dominion of India', wikidata='Q1775277', source=W, **({'name_en': 'Dominion of India', 'name_zh': '印度自治领'} if A5 else {'name_en': 'India', 'name_zh': '印度'} if C5 else {}))
d.set_polity(DPK, enwiki='Dominion of Pakistan', wikidata='Q2006542', source=W, **({'name_en': 'Dominion of Pakistan', 'name_zh': '巴基斯坦自治领'} if A5 else {}))
d.set_polity(IND, enwiki='India', wikidata='Q668', source=W)
d.set_polity(PAK, enwiki='Pakistan', wikidata='Q843', source=W)
d.set_polity(BGD, enwiki='Bangladesh', wikidata='Q902', source=W)
d.set_polity(NPL, enwiki='Nepal', wikidata='Q837', source=W)
if A5:
    d.set_polity(CEY, name_en='Dominion of Ceylon', name_zh='锡兰自治领', source=W)
    d.add_name(DIN, 'alternative', 'Union of India', '印度联邦', source=W, note_en='The former label (S175 D5 a); the union of the provinces and acceding states', note_zh='原标签（S175 D5 a）；诸省与加入诸土邦之联合')
if C5:
    d.add_name(DIN, 'alternative', 'Union of India', '印度联邦', source=W, note_en='The former label (S175 D5 c); the term of the 1950 constitution, not the dominion\'s name', note_zh='原标签（S175 D5 c）；1950年宪法之用语，非自治领之名')
    d.add_name(DIN, 'conventional', 'Dominion of India', '印度自治领', source=W, note_en='The usual name in historiography and in the instruments of accession (enwiki article title)', note_zh='史学与土邦加入书之通用名（英文维基条目名）')
    d.add_name(DPK, 'conventional', 'Dominion of Pakistan', '巴基斯坦自治领', source=W, note_en='The usual name in historiography (enwiki article title)', note_zh='史学通用名（英文维基条目名）')
    d.add_name(CEY, 'conventional', 'Dominion of Ceylon', '锡兰自治领', source=W, note_en='The usual name in historiography (enwiki article title)', note_zh='史学通用名（英文维基条目名）')
d.add_name(DIN, 'official', 'India', '印度', source=W, note_en='The name of the dominion in the Indian Independence Act 1947', note_zh='《1947年印度独立法》所定自治领之名')
d.add_name(DPK, 'official', 'Pakistan', '巴基斯坦', source=W, note_en='The name of the dominion in the Indian Independence Act 1947', note_zh='《1947年印度独立法》所定自治领之名')
d.add_name(IND, 'official', 'Republic of India', '印度共和国', source=W, note_en='Under the constitution of 26 January 1950 ("India, that is Bharat")', note_zh='依1950年1月26日宪法（“印度，即婆罗多”）')
d.add_name(IND, 'alternative', 'Bharat', '婆罗多', source=W, note_en='The Hindi name in Article 1 of the constitution', note_zh='宪法第一条之印地语国名')
d.add_name(PAK, 'official', 'Islamic Republic of Pakistan', '巴基斯坦伊斯兰共和国', start=1956, end=1962, source=W, note_en='Under the constitution of 1956', note_zh='依1956年宪法')
d.add_name(PAK, 'official', 'Republic of Pakistan', '巴基斯坦共和国', start=1962, end=1963, source=W, note_en='The 1962 constitution dropped "Islamic", restored by the first amendment (1963)', note_zh='1962年宪法删去“伊斯兰”，第一修正案（1963年）恢复')
d.add_name(PAK, 'official', 'Islamic Republic of Pakistan', '巴基斯坦伊斯兰共和国', start=1963, source=W, note_en='From the first amendment (1963); kept in the constitution of 1973', note_zh='自第一修正案（1963年）起；1973年宪法沿用')
d.add_name(BGD, 'official', 'People\'s Republic of Bangladesh', '孟加拉人民共和国', source=W, note_en='From the proclamation of independence (10 April 1971)', note_zh='自独立宣言（1971年4月10日）起')
d.add_name(NPL, 'official', 'Federal Democratic Republic of Nepal', '尼泊尔联邦民主共和国', source=W, note_en='From the abolition of the monarchy (28 May 2008)', note_zh='自废除君主制（2008年5月28日）起')
d.add_name(MRE, 'official', 'Republic of Maldives', '马尔代夫共和国', source=W, note_en='From 11 November 1968', note_zh='自1968年11月11日起')
d.add_name(MRE, 'historiographic', 'Second Republic of Maldives', '马尔代夫第二共和国', source=W, note_en='After the first republic of 1953–1954 (recorded, C195)', note_zh='继1953—1954年第一共和国（已记录，C195）之后')
for s_, e_ in ([(1153, 1558), (1573, 1887)] if A1 else [(1153, 1887)]):
    d.add_name(MSU, 'official', 'Sultanate of the Maldive Islands', '马尔代夫群岛苏丹国', start=s_, end=e_, source=W, note_en='The sultan\'s style: Sultan of Land and Sea, Lord of the Twelve Thousand Islands', note_zh='苏丹称号：陆海之苏丹，一万二千岛之主')
d.add_name(MSU, 'official', 'Kingdom of the Maldive Islands', '马尔代夫群岛王国', start=1965, end=1968, source=W, note_en='Muhammad Fareed Didi took the title of King at independence (1965)', note_zh='独立时（1965年）穆罕默德·法里德·迪迪改称国王')
if A2:
    d.add_name(MSU, 'historiographic', 'Kingdom of Dheeva Maari', '迪瓦马里王国', start=1121, end=1153, source=W, note_en='The Buddhist kingdom before the conversion (chronicle name)', note_zh='改宗前之佛教王国（编年史之名）')

# ------------------------------------------------------------------ 2. spans
def snote(pid, no, src, en, zh, cert='probable', sp=None, ep=None, tag=True, **kw):
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), **kw)

MS_T = TIER('A', 'the Lōmāfānu copper plates of the 1190s and Ibn Battuta\'s account of his stay (1343–1344), within the first half of its years; the reigns are dated by the Tarikh of Hasan Taj al-Din (1725) and the Radavali chronicle.',
            '1190年代之罗马法努铜板与伊本·白图泰居留之记述（1343—1344年），在其存续期之前半；诸王年代据哈桑·塔吉丁之《编年史》（1725年）与《拉达瓦利》。')
d.set_span(MSU, 1, start=MS0, start_precision='circa' if A2 else '', source=W, drop_phases=True)
if A1:
    d.add_gap(MSU, last_year=1558, resume_year=1573, source=W + ';' + BRM, reason_en='the Portuguese occupation of Malé (S175 D1 a)', reason_zh='葡萄牙占领马累（S175 D1 a）')
MS1_EN = ('the Maldivian kingdom, counted from ' + ('c. 1121, when Koimala (Mahaabarana Adeettiya) became the first king of all the atolls in the chronicles; his nephew Dhovemi, of the same house, reigned as a Buddhist from 1141 and converted to Islam in 1153 as Sultan Muhammad al-Adil (a change of religion and title is no new polity: v1.7, v1.19; S175 D2 a)' if A2 else '1153, when King Dhovemi converted to Islam and took the title of sultan as Muhammad al-Adil (enwiki "List of Maldivian monarchs"). Nominal start: c. 1121 (Koimala, the first king of all the atolls in the chronicles, of the same house; S175 D2 b)')
          + ', through the Theemuge sultans, the Hilaalee house from 1388, Zheng He\'s visits (1411, 1430) and the Portuguese attacks from 1518, ' + ('to 1558, when a Portuguese force under Andreas Andre (Andiri Andirin) killed Sultan Ali VI and took Malé, ruling for fifteen years in the name of the baptised former sultan Hassan IX (Dom Manoel), who lived in Goa (Britannica; LOC). ' if A1 else 'the Portuguese occupation of Malé (1558–1573, under Andiri Andirin in the name of the baptised former sultan Dom Manoel; no gap under S175 D1 b), the Utheemu regents for the absent Christian kings (1573–1632), the Utheemu, Dhevvadhoo, Isdhoo, Dhiyamigili and Huraa sultans, the tokens of homage to Dutch Ceylon (from 1645, EB 1911) and the Malabar invasion (1752), to 1887, when Sultan Muhammad Mueenuddeen II accepted British protection (16 December 1887), giving up foreign relations while keeping internal self-government (I2 T1). ')
          + MS_T[0])
MS1_ZH = ('马尔代夫王国，自' + ('约1121年起计：编年史载科伊马拉（摩诃跋罗那·阿迪蒂耶）为首位统辖诸环礁之王；其外甥、同一家族之多韦米自1141年以佛教徒在位，1153年改宗伊斯兰教为苏丹穆罕默德·阿迪勒（宗教与称号之变非新政权：v1.7、v1.19；S175 D2 a）' if A2 else '1153年起计：国王多韦米改宗伊斯兰教，称苏丹穆罕默德·阿迪勒（英文维基“马尔代夫君主列表”）。名义起始：约1121年（编年史载科伊马拉为首位统辖诸环礁之王，同一家族；S175 D2 b）')
          + '；经提姆格诸苏丹、1388年起之希拉利家族、郑和来访（1411、1430年）及1518年起葡萄牙之侵袭，' + ('至1558年葡萄牙军在安德烈亚斯·安德烈（安迪里·安迪林）率领下杀苏丹阿里六世、取马累，以居于果阿之受洗前苏丹哈桑九世（多姆·马诺埃尔）之名统治十五年止（不列颠百科；美国国会图书馆）。' if A1 else '经葡萄牙占领马累（1558—1573年，安迪里·安迪林以受洗前苏丹多姆·马诺埃尔之名统治；依S175 D1 b不作中断），乌提姆摄政代不在之基督教国王（1573—1632年），乌提姆、德瓦杜、伊斯杜、迪亚米吉利与胡拉诸苏丹，向荷属锡兰称臣纳贡（1645年起，《大英百科全书》1911年版）及马拉巴尔入侵（1752年），至1887年苏丹穆罕默德·穆因丁二世接受英国保护（1887年12月16日），放弃外交而保留内政自治止（I2 T1）。')
          + MS_T[1])
snote(MSU, 1, W + ';' + BRM + ';' + LOCM, MS1_EN, MS1_ZH, cert='probable', sp='circa' if A2 else '', ep='')
if A1:
    snote(MSU, 2, W + ';' + BRM + ';' + LOCM + ';' + EBM,
          'After a gap (1558–1573: the Portuguese garrison at Malé), Muhammad Thakurufaanu of Utheemu and his brothers killed Andiri Andirin and expelled the Portuguese (1573); by a treaty with Dom Manoel, the Hilaalee king in Goa, the sultanate continued under his name with the Utheemu brothers as regents (§3.3: the same house restored in absentia, 15 years; the Utheemu regents took the sultanate for good in 1632, an internal takeover under the title rule v1.10), through the Utheemu, Dhevvadhoo, Isdhoo, Dhiyamigili and Huraa sultans, the tokens of homage to Dutch Ceylon (from 1645, EB 1911) and the Malabar invasion (1752, 17 weeks), to 1887, when Sultan Muhammad Mueenuddeen II accepted British protection (16 December 1887), giving up foreign relations while keeping internal self-government (I2 T1).',
          '经中断（1558—1573年：葡萄牙驻军据马累）后，乌提姆之穆罕默德·塔库鲁法努及其兄弟杀安迪里·安迪林、逐葡萄牙人（1573年）；依与居果阿之希拉利国王多姆·马诺埃尔之约，苏丹国以其名延续，乌提姆兄弟为摄政（§3.3：同一家族在外复位，15年；1632年乌提姆摄政正式取得苏丹位，依称号规则v1.10属内部取代）；经乌提姆、德瓦杜、伊斯杜、迪亚米吉利与胡拉诸苏丹，向荷属锡兰称臣纳贡（1645年起，《大英百科全书》1911年版）及马拉巴尔入侵（1752年，十七周），至1887年苏丹穆罕默德·穆因丁二世接受英国保护（1887年12月16日），放弃外交而保留内政自治止（I2 T1）。',
          cert='probable', sp='', ep='', tag=False)
LAST = 3 if A1 else 2
snote(MSU, LAST, W + ';' + LOCM,
      'After a dependency gap (1887–1965: British protectorate with internal self-government; the elective sultanate from 1932, the first republic of 1953–1954 and the United Suvadive Republic of 1959–1963 fell inside it, recorded under C195), the Maldives regained full independence on 26 July 1965 by the agreement signed by Prime Minister Ibrahim Nasir, under Muhammad Fareed Didi of the same Huraa house, who took the title of King; ended by the referendum of March 1968 and the proclamation of the republic (11 November 1968; R1).',
      '经依附中断（1887—1965年：英国保护国而内政自治；1932年起苏丹由选举产生，1953—1954年第一共和国与1959—1963年苏瓦迪瓦联合共和国均在其内，依C195记录）后，马尔代夫依伊卜拉欣·纳西尔总理所签协定于1965年7月26日恢复完全独立，同一胡拉家族之穆罕默德·法里德·迪迪改称国王；以1968年3月公投及宣告共和（1968年11月11日；R1）告终。',
      cert='certain', sp='', ep='', tag=False)
snote(MRE, 1, W,
      'the Republic of Maldives (Second Republic), counted from its proclamation on 11 November 1968 after the referendum of March 1968, through Ibrahim Nasir\'s and Maumoon Abdul Gayoom\'s presidencies without legal parties until 2005, the mercenary coup attempt of 1988 put down with Indian help, the tsunami of 2004 and the constitution of 2008 with multi-party presidential elections, to the present. ' + CONTEMP[0],
      '马尔代夫共和国（第二共和国），自1968年3月公投后于1968年11月11日宣告起计；经纳西尔与加尧姆两任总统时期（2005年前无合法政党），1988年雇佣军政变未遂借印度之助平定，2004年海啸，及2008年宪法与多党总统选举，至今。' + CONTEMP[1], cert='probable', sp='', ep='')
snote(BHU, 1, W + ';loc_bhutan',
      'the Kingdom of Bhutan, counted from the election of Ugyen Wangchuck as hereditary Druk Gyalpo by the assembly of lamas, officials and representatives at Punakha (17 December 1907), with British approval, to 1910, when by the Treaty of Punakha (8 January 1910) Bhutan agreed "to be guided by the advice of the British Government in regard to its external relations", while Britain undertook not to interfere in its internal administration (I2 v1.22 T1, S62). ' + CONTEMP[0],
      '不丹王国，自乌颜·旺楚克于普那卡由喇嘛、官员与代表大会推举为世袭竹巴杰波（1907年12月17日）并得英国认可起计，至1910年依《普那卡条约》（1910年1月8日）不丹同意“在对外关系上接受英国政府之指导”而英国承诺不干涉其内政止（I2 v1.22 T1，S62）。' + CONTEMP[1], cert='certain', sp='', ep='')
snote(BHU, 2, W,
      'After a dependency gap (1910–1971: external relations under British "advice" by the Treaty of Punakha, then Indian "advice" by article 2 of the Indo-Bhutan Treaty of 8 August 1949, while the Wangchuck kings governed at home; I2 v1.22 T1, §3.3a v1.9, S62), Bhutan became a member of the United Nations (21 September 1971) and conducted its own foreign relations (recognition of Bangladesh, December 1971), the same house and title (§3.3a); through the King\'s devolution of executive power to an elected Council of Ministers (1998), the treaty of 2007 that replaced the advice clause and the constitution of 2008 (parliamentary democracy, a phase, v1.4), to the present.',
      '经依附中断（1910—1971年：对外关系先依《普那卡条约》受英国“指导”，后依1949年8月8日《印不条约》第2条受印度“指导”，旺楚克诸王自理内政；I2 v1.22 T1，§3.3a v1.9，S62）后，不丹加入联合国（1971年9月21日）并自主外交（1971年12月承认孟加拉国），同一家族与称号（§3.3a）；经国王将行政权移交民选大臣会议（1998年），2007年条约取代指导条款，及2008年宪法（议会民主，阶段，v1.4），至今。',
      cert='probable', sp='', ep='', tag=False)
snote(DIN, 1, W,
      'the Dominion of India, counted from independence under the Indian Independence Act 1947 (15 August 1947), a Commonwealth realm with Governors-General and a constituent assembly, through the partition and its migrations, the accession and integration of the princely states, the war in Kashmir (1947–1948) and the annexation of Hyderabad (1948), to the republican constitution of 26 January 1950 (R1: monarchy to republic). ' + CONTEMP[0],
      '印度自治领，自依《1947年印度独立法》独立（1947年8月15日）起计：为英联邦王国，设总督与制宪会议；经分治及其迁徙，诸土邦之加入与整合，克什米尔战争（1947—1948年）与吞并海德拉巴（1948年），至1950年1月26日共和宪法止（R1：君主制改共和制）。' + CONTEMP[1], cert='probable', sp='', ep='')
snote(DPK, 1, W,
      'the Dominion of Pakistan, counted from independence under the Indian Independence Act 1947 (14 August 1947), a Commonwealth realm of two wings, West and East Pakistan, with Governors-General who dismissed governments (1953) and the constituent assembly (1954), through the war in Kashmir (1947–1948), the accession of Kalat (1948) and One Unit (1955), to the constitution of 23 March 1956, which made Pakistan an Islamic republic (R1). ' + CONTEMP[0],
      '巴基斯坦自治领，自依《1947年印度独立法》独立（1947年8月14日）起计：为东西两翼之英联邦王国，总督曾解散政府（1953年）与制宪会议（1954年）；经克什米尔战争（1947—1948年），卡拉特加入（1948年）与“一个单位”（1955年），至1956年3月23日宪法定巴基斯坦为伊斯兰共和国止（R1）。' + CONTEMP[1], cert='probable', sp='', ep='')
snote(IND, 1, W,
      'the Republic of India, counted from the constitution of 26 January 1950, through Nehru\'s premiership, the linguistic states (1956), the annexation of Goa (1961) and the war with China (1962), the wars with Pakistan (1965, 1971), the Emergency (1975–1977), the liberalisation of 1991 and the nuclear tests of 1998, to the present. ' + CONTEMP[0],
      '印度共和国，自1950年1月26日宪法起计；经尼赫鲁任总理，语言邦（1956年），吞并果阿（1961年）与中印战争（1962年），印巴战争（1965、1971年），紧急状态（1975—1977年），1991年自由化与1998年核试验，至今。' + CONTEMP[1], cert='probable', sp='', ep='')
snote(PAK, 1, W + ';' + BRB,
      'Pakistan (the Islamic Republic), counted from the constitution of 23 March 1956, through the military regimes of Ayub Khan and Yahya Khan (1958–1971), the war of 1971 and the secession of East Pakistan as Bangladesh (territorial loss, §3.2), the constitution of 1973, Zia-ul-Haq\'s military rule (1977–1988), the nuclear tests of 1998, Musharraf\'s rule (1999–2008) and the civilian governments since 2008, to the present (the republic continues through coups and constitutions, v1.9). ' + CONTEMP[0],
      '巴基斯坦（伊斯兰共和国），自1956年3月23日宪法起计；经阿尤布·汗与叶海亚·汗之军政权（1958—1971年），1971年战争与东巴基斯坦分离为孟加拉国（领土丧失，§3.2），1973年宪法，齐亚·哈克之军事统治（1977—1988年），1998年核试验，穆沙拉夫统治（1999—2008年）及2008年以来之文官政府，至今（共和国历政变与制宪而延续，v1.9）。' + CONTEMP[1], cert='certain', sp='', ep='')
snote(BGD, 1, W + ';' + BRB,
      'Bangladesh, counted from 1971: the declaration of independence (26 March 1971) and the proclamation of the Mujibnagar government (10 April 1971; C199), which held the liberated zones and directed the Mukti Bahini until the Pakistani surrender at Dhaka (16 December 1971), then the constitution of 1972, the one-party state (1975), the military regimes of Ziaur Rahman and Ershad (1975–1990; Britannica: power "effectively remained with the army"), the parliamentary system restored in 1991, Sheikh Hasina\'s rule to the uprising of 2024 and the interim government, to the present. ' + CONTEMP[0],
      '孟加拉国，自1971年起计：独立宣言（1971年3月26日）与穆吉布纳加尔政府宣告成立（1971年4月10日；C199），掌控解放区并指挥解放军，至巴基斯坦军于达卡投降（1971年12月16日）；经1972年宪法，一党制（1975年），齐亚·拉赫曼与艾尔沙德之军政权（1975—1990年；不列颠百科：权力“实际仍在军队”），1991年恢复议会制，谢赫·哈西娜统治至2024年起义及临时政府，至今。' + CONTEMP[1], cert='certain', sp='', ep='')
snote(NPL, 1, W,
      'the Federal Democratic Republic of Nepal, counted from the abolition of the monarchy by the Constituent Assembly (28 May 2008), through the failed first assembly (2008–2012), the constitution of 20 September 2015 and the federal elections of 2017 and 2022, the earthquake of 2015, the Gen Z protests of September 2025 and the election of March 2026, to the present. ' + CONTEMP[0],
      '尼泊尔联邦民主共和国，自制宪会议废除君主制（2008年5月28日）起计；经第一届制宪会议未竟（2008—2012年），2015年9月20日宪法与2017、2022年联邦选举，2015年地震，2025年9月“Z世代”抗议及2026年3月选举，至今。' + CONTEMP[1], cert='probable', sp='', ep='')

# ------------------------------------------------------------------ 3. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LIM = g('C', 'Limited evidence; ordinary for the region and time.', '证据有限；本地区当时一般水平。')
def MM(a, y, asrc, anote_en, anote_zh, p, py, pmethod, psrc, pcert, pnote_en, pnote_zh, amethod='published', acert='certain'):
    return (a, y, amethod, asrc, acert, p, py, pmethod, psrc, pcert, 'Area: ' + anote_en + ' Population: ' + pnote_en, '面积：' + anote_zh + '人口：' + pnote_zh)
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
AREA = {'IND': (3287.26, 'India 3,287,263 km² (CIA World Factbook), one figure for every phase (D15).', '印度3,287,263平方公里（CIA《世界概况》），各阶段取同一数值（D15）。'),
        'PAK': (796.1, 'Pakistan 796,095 km² (CIA World Factbook), without Azad Kashmir and Gilgit-Baltistan.', '巴基斯坦796,095平方公里（CIA《世界概况》），不含阿扎德克什米尔与吉尔吉特-巴尔蒂斯坦。'),
        'PAK2': (944.56, 'West and East Pakistan: 796,095 km² plus 148,460 km² (the CIA figures for Pakistan and Bangladesh).', '东西巴基斯坦：796,095加148,460平方公里（CIA所载巴基斯坦与孟加拉国面积）。'),
        'BGD': (148.46, 'Bangladesh 148,460 km² (CIA World Factbook), one figure for every phase (D15).', '孟加拉国148,460平方公里（CIA《世界概况》），各阶段取同一数值（D15）。'),
        'NPL': (147.18, 'Nepal 147,181 km² (CIA World Factbook).', '尼泊尔147,181平方公里（CIA《世界概况》）。'),
        'BHU': (38.39, 'Bhutan 38,394 km² (CIA World Factbook); the earlier frontier differed little (Cliopatria 40.7 thousand km²).', '不丹38,394平方公里（CIA《世界概况》）；早期边界相差无几（Cliopatria 4.07万平方公里）。'),
        'MDV': (0.298, 'the land area of the atolls, 298 km² (CIA World Factbook), one figure for every phase.', '诸环礁陆地面积298平方公里（CIA《世界概况》），各阶段取同一数值。')}
def MODM(key, p, py, pmethod, pnote_en, pnote_zh, pcert='probable', psrc=W, y=None):
    a, en, zh = AREA[key]
    return MM(a, y or py, CIA, en, zh, p, py, pmethod, psrc, pcert, pnote_en, pnote_zh)
def MEST(p, py, en, zh):
    a, aen, azh = AREA['MDV']
    return MM(a, py, CIA, aen, azh, p, py, 'estimate', W, 'disputed', en + ' (order of magnitude; disputed).', zh + '（数量级；有争议）。')
SPEC = {}

# --- the Maldivian kingdom
MS_K = X3(1121, 1153, 'Koimala and the Buddhist kingdom', '科伊马拉与佛教王国',
          'From Koimala\'s rule over all the atolls (c. 1121, chronicle date): the Theemuge house, Dhovemi\'s accession (1141), until his conversion to Islam (1153).',
          '自科伊马拉统辖诸环礁（约1121年，编年年代）起：提姆格家族，多韦米即位（1141年），至其改宗伊斯兰教（1153年）止。',
          MEST(0.03, 1140, 'about 30,000 people in the twelfth century', '12世纪约三万人'),
          CC(g('C', 'Cowrie shells and coir already exported across the Indian Ocean.', '贝币与椰壳纤维已远销印度洋各地。'), LIM, g('C', 'Buddhist stupas and monasteries in the southern atolls.', '南部诸环礁之佛塔与寺院。'), LIM, LIM, LIM))
MS_T1 = X3(1153, 1388, 'The Theemuge sultans', '提姆格诸苏丹',
           'Long phase: no turning point between the conversion and the change of house in the sources read. From ' + ('the conversion (1153)' if A2 else 'Dhovemi\'s conversion (1153)') + ': the Lōmāfānu grants, the suppression of Buddhism, Ibn Battuta as qadi (1343–1344), Sultana Khadija\'s three reigns, until the Hilaalee house (1388).',
           '长阶段：所读资料中改宗至换朝之间无转折。自' + ('改宗（1153年）' if A2 else '多韦米改宗（1153年）') + '起：罗马法努赐地铜板，压制佛教，伊本·白图泰任法官（1343—1344年），女苏丹哈迪加三度在位，至希拉利家族（1388年）止。',
           MEST(0.04, 1340, 'about 40,000 people in the fourteenth century', '14世纪约四万人'),
           CC(g('B', 'Cowries shipped to Bengal and East Africa as currency; coir rope for Arab shipping (Ibn Battuta).', '贝币运往孟加拉与东非作货币；椰索供阿拉伯船舶（伊本·白图泰）。'),
              g('D', 'No standing force; exposed to raids.', '无常备武力；易遭侵袭。'), g('C', 'Conversion to Islam; Arabic used in administration and law.', '改宗伊斯兰教；行政与法律用阿拉伯语。'), LIM,
              g('C', 'Sultans with viziers at Malé; Maliki law administered by qadis.', '马累苏丹与维齐尔；法官施行马利基派法。'), LIM))
MS_H = X3(1388, 1558, 'The Hilaalee sultans', '希拉利诸苏丹',
          'Long phase: no turning point between the change of house and the Portuguese conquest in the sources read. From Hasan I (1388): Zheng He\'s visits (1411, 1430), the Portuguese attacks from 1518 and the coir tribute, Kalu Muhammad\'s three reigns, Hassan IX\'s conversion and flight to Goa (1552), until the Portuguese took Malé (1558).',
          '长阶段：所读资料中换朝至葡萄牙征服之间无转折。自哈桑一世（1388年）起：郑和来访（1411、1430年），1518年起葡萄牙之侵袭与椰索贡赋，卡卢·穆罕默德三度在位，哈桑九世改宗并逃往果阿（1552年），至葡萄牙取马累（1558年）止。',
          MEST(0.05, 1500, 'about 50,000 people around 1500', '约1500年约五万人'),
          CC(g('B', 'Cowrie and coir trade with Bengal, Gujarat and Malacca; Chinese ships called (1411, 1430).', '与孟加拉、古吉拉特及马六甲之贝币与椰索贸易；中国船只来访（1411、1430年）。'),
             g('D', 'Sultan Abu Bakr I killed fighting the Portuguese; tribute of coir exacted.', '苏丹阿布·巴克尔一世战死于葡萄牙人；被迫贡椰索。'), ORD, LIM,
             g('C', 'Frequent depositions within the house; councils ruled in interregna.', '王室内频繁废立；空位期由会议理政。'), LIM))
MS_P = X3(1558, 1573, 'Portuguese rule at Malé', '葡萄牙据马累',
          'Short phase: the Portuguese occupation (D1 b). From the fall of Malé (1558): Andiri Andirin\'s rule in Dom Manoel\'s name, until Muhammad Thakurufaanu\'s revolt (1573).',
          '短阶段：葡萄牙占领时期（D1 b）。自马累陷落（1558年）起：安迪里·安迪林以多姆·马诺埃尔之名统治，至穆罕默德·塔库鲁法努起义（1573年）止。',
          MEST(0.052, 1565, 'about 52,000 people', '约五万二千人'),
          CC(g('D', 'Trade controlled by the Portuguese factory at Malé.', '贸易为马累葡萄牙商馆所控。'), g('D', 'A Portuguese garrison held Malé.', '葡萄牙驻军据马累。'), g('D', 'Forced conversions threatened.', '强迫改宗之威胁。'), LIM,
             g('D', 'Rule by a foreign captain.', '由外国首领统治。'), g('D', 'Oppression remembered as a time of "intolerable enormities".', '被铭记为暴虐之时期。')))
MS_U = X3(1573, 1632, 'The Utheemu regents', '乌提姆摄政',
          'From the expulsion of the Portuguese (1573): Muhammad Thakurufaanu\'s standing force, the treaty with Dom Manoel, Ibrahim Kalaafaan\'s rule and Pyrard de Laval\'s detention (1602–1607), until the regents took the sultanate for good (1632).',
          '自逐葡萄牙人（1573年）起：穆罕默德·塔库鲁法努之常备军，与多姆·马诺埃尔之约，伊卜拉欣·卡拉凡之治与皮拉尔·德拉瓦尔被拘（1602—1607年），至摄政正式取得苏丹位（1632年）止。',
          MEST(0.06, 1605, 'about 60,000 people in Pyrard\'s time', '皮拉尔时期约六万人'),
          CC(g('C', 'Cowrie and coir trade continued (Pyrard).', '贝币与椰索贸易延续（皮拉尔）。'), g('C', 'Thakurufaanu formed the first unified military body (lashkaru).', '塔库鲁法努建首支统一军队（拉什卡鲁）。'), ORD, LIM,
             g('C', 'Regents ruling for absent Christian kings in Goa.', '摄政代居果阿之基督教国王理政。'), LIM))
MS_I = X3(1632, 1752, 'The sultans from Imaduddin I', '伊马杜丁一世以降诸苏丹',
          'From Muhammad Imaduddin I\'s proclamation (1632): repulses of Portuguese expeditions, homage to Dutch Ceylon (from 1645), Ibrahim Iskandar I, the Dhevvadhoo, Isdhoo and Dhiyamigili houses and the Tarikh (1725), until the Malabar invasion (1752).',
          '自穆罕默德·伊马杜丁一世称苏丹（1632年）起：击退葡萄牙远征，向荷属锡兰称臣（1645年起），伊卜拉欣·伊斯坎达尔一世，德瓦杜、伊斯杜与迪亚米吉利诸家族及《编年史》（1725年），至马拉巴尔入侵（1752年）止。',
          MEST(0.07, 1700, 'about 70,000 people around 1700', '约1700年约七万人'),
          CC(g('C', 'Cowrie and dried fish trade through Ceylon and Malabar.', '经锡兰与马拉巴尔之贝币与鱼干贸易。'), g('C', 'Repulsed Portuguese expeditions (1630s–1650).', '击退葡萄牙远征（1630年代—1650年）。'),
             g('C', 'The Tarikh chronicle commissioned (1725); Hukuru Mosque rebuilt (1656).', '编修《编年史》（1725年）；重建胡库鲁清真寺（1656年）。'), LIM, ORD, LIM))
MS_M = X3(1752, 1887, 'From the Malabar invasion to the protectorate', '自马拉巴尔入侵至保护国',
          'From the Malabar invasion (1752): the sultan a captive at Kavaratti, Hassan Manikufaan\'s recovery of Malé, the Huraa house (1774), the Bora merchants\' disputes, until the protectorate agreement (1887).',
          '自马拉巴尔入侵（1752年）起：苏丹被囚于卡瓦拉蒂，哈桑·马尼库凡收复马累，胡拉家族（1774年），博拉商人之争，至保护协定（1887年）止。',
          MEST(0.075, 1820, 'about 75,000 people in the nineteenth century', '19世纪约七万五千人'),
          CC(g('C', 'Trade increasingly in the hands of Bora merchants from Bombay.', '贸易日益落入孟买博拉商人之手。'), g('D', 'Malé occupied for 17 weeks by the Ali Raja of Cannanore (1752).', '马累为坎努尔阿里罗阇占领十七周（1752年）。'), ORD, LIM,
             g('C', 'Regencies and a usurpation (1774); clan rivalry at court.', '摄政与篡位（1774年）；宫廷家族倾轧。'), LIM))
MS_X = X3(1965, 1968, 'The independent kingdom', '独立王国',
          'Short phase: the whole span. From independence (26 July 1965): Muhammad Fareed Didi as King, Ibrahim Nasir\'s government, UN membership (1965), until the republic (1968).',
          '短阶段：整个区间。自独立（1965年7月26日）起：穆罕默德·法里德·迪迪为国王，伊卜拉欣·纳西尔政府，加入联合国（1965年），至共和（1968年）止。',
          MEST(0.10, 1966, 'about 100,000 people', '约十万人'),
          CC(g('C', 'Fisheries and dried fish exports to Ceylon; Malé airport opened (1966).', '渔业与对锡兰之鱼干出口；马累机场启用（1966年）。'), g('D', 'No army; British base on Gan.', '无军队；甘岛英国基地。'), ORD, LIM,
             g('C', 'Prime minister ruling for a ceremonial king.', '总理代礼仪性国王执政。'), g('C', 'Women voted from 1964; modern schools in Malé.', '1964年起妇女有投票权；马累设新式学校。')))
SPEC[MSU] = ([MS_K] if A2 else []) + [MS_T1, MS_H] + ([] if A1 else [MS_P]) + [MS_U, MS_I, MS_M, MS_X]

# --- Republic of Maldives
SPEC[MRE] = [X3(1968, 1978, 'Nasir\'s presidency', '纳西尔总统时期',
                'From the republic (1968): Ibrahim Nasir\'s presidency, the first resort (1972), the British departure from Gan (1976), until he left office (1978).',
                '自共和（1968年）起：伊卜拉欣·纳西尔任总统，首家度假村（1972年），英军撤离甘岛（1976年），至其卸任（1978年）止。',
                MODM('MDV', 0.143, 1977, 'census', '142,832 (census of December 1977, the first accurate count; enwiki "History of the Maldives").', '142,832人（1977年12月普查，首次准确统计；英文维基“马尔代夫历史”）。'),
                CC(g('C', 'Mechanised fisheries and the first tourist resorts (1972).', '机动渔业与首批度假村（1972年）。'), g('D', 'No army beyond a security force.', '仅有安全部队，无军队。'), ORD, g('D', 'Little infrastructure beyond Malé.', '马累以外基础设施匮乏。'),
                   g('D', 'Authoritarian rule; the Suvadive revolt suppressed by force.', '威权统治；以武力镇压苏瓦迪瓦起事。'), g('D', 'Island poverty; the dried-fish market collapsed.', '岛民贫困；鱼干市场崩溃。'))),
             X3(1978, 2008, 'Gayoom\'s presidency', '加尧姆总统时期',
                'From Gayoom\'s election (1978): sole-candidate referendums, tourism growth, the coup attempt of 1988, the protests of 2003–2005 and legal parties (2005), the tsunami (2004), until the constitution and multi-party election of 2008.',
                '自加尧姆当选（1978年）起：单一候选人公投，旅游业增长，1988年政变未遂，2003—2005年抗议与政党合法化（2005年），海啸（2004年），至2008年宪法与多党选举止。',
                MODM('MDV', 0.299, 2006, 'census', '298,968 (census of 2006; enwiki "Demographics of the Maldives").', '298,968人（2006年普查；英文维基“马尔代夫人口”）。'),
                CC(g('B', 'Tourism made the Maldives the richest country in South Asia per head.', '旅游业使马尔代夫人均收入居南亚之首。'), g('D', 'Indian troops ended the 1988 coup attempt.', '印度军队平定1988年政变未遂。'), ORD, ORD,
                   g('D', 'No legal opposition until 2005; detentions and torture reported.', '2005年前无合法反对派；有拘押与酷刑之报道。'), g('C', 'Literacy and life expectancy rose with tourism revenue.', '识字率与预期寿命随旅游收入上升。'))),
             X3(2008, '', 'The multi-party republic', '多党共和国',
                'From the constitution of 2008: Nasheed, his resignation (2012), Yameen, Solih and Muizzu, to the present.',
                '自2008年宪法起：纳希德，其辞职（2012年），亚明、索利赫与穆伊祖，至今。',
                MODM('MDV', 0.515, 2022, 'census', '515,122 including foreign residents (census of 2022; enwiki "Maldives").', '515,122人，含外国居民（2022年普查；英文维基“马尔代夫”）。'),
                CC(g('B', 'Upper-middle income from luxury tourism; heavy external debt.', '凭高端旅游达中高收入；外债沉重。'), g('D', 'A small national defence force.', '小规模国防军。'), ORD, ORD,
                   g('C', 'Contested transfers of power (2012, 2018) but elections held.', '权力交接有争议（2012、2018年），但选举照常。'), g('B', 'Life expectancy near 80 and near-universal literacy.', '预期寿命近80岁，识字几乎普及。')))]

# --- Kingdom of Bhutan
SPEC[BHU] = [X3(1907, 1910, 'Ugyen Wangchuck', '乌颜·旺楚克',
                'Short phase: the whole first span. From the election of the first king (1907) until the Treaty of Punakha (1910).',
                '短阶段：第一区间全程。自首位国王当选（1907年）起，至《普那卡条约》（1910年）止。',
                MODM('BHU', 0.25, 1908, 'estimate', 'about 250,000 (order of magnitude; disputed).', '约二十五万人（数量级；有争议）。', pcert='disputed'),
                CC(g('D', 'Subsistence farming and barter; no currency of its own.', '自给农业与以物易物；无本国货币。'), g('D', 'Militias of the dzongs only.', '仅有诸宗堡之民兵。'), ORD, g('D', 'No roads or modern schools.', '无公路与新式学校。'),
                   g('C', 'Hereditary monarchy ended the civil wars of the penlops.', '世袭君主制终结诸本洛内战。'), g('D', 'Serfdom and corvée labour.', '农奴制与徭役。'))),
             X3(1971, 1998, 'The modernising monarchy', '推行现代化之君主制',
                'From UN membership (1971): Jigme Singye Wangchuck\'s accession (1972), Gross National Happiness, the Chukha hydropower plant (1988), the expulsion of Lhotshampa (1990–1993), until the devolution of executive power (1998).',
                '自加入联合国（1971年）起：吉美·辛格·旺楚克即位（1972年），国民幸福总值，楚卡水电站（1988年），驱逐洛昌巴人（1990—1993年），至移交行政权（1998年）止。',
                MODM('BHU', 0.45, 1985, 'estimate', 'about 450,000 (estimate; official figures of the time were higher; disputed).', '约四十五万人（估计；当时官方数字偏高；有争议）。', pcert='disputed'),
                CC(g('C', 'Hydropower exports to India from Chukha (1988).', '楚卡水电站对印度售电（1988年）。'), g('D', 'A small army trained by India.', '印度训练之小规模军队。'),
                   g('C', 'Gross National Happiness proclaimed as the aim of policy.', '宣布以国民幸福总值为施政目标。'), g('D', 'Roads and electricity only beginning.', '公路与电力方才起步。'),
                   g('C', 'Absolute monarchy with a National Assembly (from 1953).', '设国民议会（1953年起）之专制君主制。'), g('D', 'About 100,000 Lhotshampa expelled or fled (1990–1993).', '约十万洛昌巴人被逐或出逃（1990—1993年）。'))),
             X3(1998, 2008, 'Devolution and the road to the constitution', '分权与制宪之路',
                'From the devolution of executive power to the Council of Ministers (1998): Operation All Clear against Indian insurgents (2003), the abdication of Jigme Singye (2006), until the constitution and first election (2008).',
                '自行政权移交大臣会议（1998年）起：清剿印度叛军之“全面清除行动”（2003年），吉美·辛格退位（2006年），至宪法与首次选举（2008年）止。',
                MODM('BHU', 0.634, 2005, 'census', '634,982 (census of 2005).', '634,982人（2005年普查）。'),
                CC(g('C', 'Hydropower exports grew (Tala project under way).', '水电出口增长（塔拉工程在建）。'), g('C', 'Expelled Indian insurgent camps in Operation All Clear (2003).', '“全面清除行动”逐出印度叛军营地（2003年）。'), ORD, g('C', 'Television and the internet admitted (1999).', '引入电视与互联网（1999年）。'),
                   g('B', 'Executive power devolved to an elected cabinet; constitution drafted.', '行政权移交民选内阁；起草宪法。'), g('C', 'Free health care and schooling extended.', '推广免费医疗与教育。'))),
             X3(2008, '', 'The constitutional monarchy', '君主立宪',
                'From the constitution of 2008: elected governments of Jigme Thinley, Tshering Tobgay and Lotay Tshering, the Gelephu Mindfulness City project, to the present.',
                '自2008年宪法起：吉美·廷雷、次仁·托杰与洛塔·次仁之民选政府，格列普正念城计划，至今。',
                MODM('BHU', 0.727, 2017, 'census', '727,145 (census of 2017; enwiki "Demographics of Bhutan").', '727,145人（2017年普查；英文维基“不丹人口”）。'),
                CC(g('C', 'Hydropower and tourism; youth emigration.', '水电与旅游；青年外流。'), g('D', 'A small army dependent on India.', '依赖印度之小规模军队。'),
                   g('B', 'Gross National Happiness taken up by a UN resolution (2011).', '国民幸福总值为联合国决议采纳（2011年）。'), ORD,
                   g('B', 'Peaceful elections and alternations; low corruption.', '选举与轮替和平；腐败程度低。'), g('C', 'Free health care and schooling; poverty fell.', '免费医疗与教育；贫困下降。')))]

# --- India
SPEC[DIN] = [X3(1947, 1950, 'Partition and integration', '分治与整合',
                'The whole polity: from independence and partition (1947): the migrations, the accession of the princely states, the war in Kashmir and Operation Polo (1948), until the republic (1950).',
                '整个政权：自独立与分治（1947年）起：大迁徙，诸土邦之加入，克什米尔战争与“北极行动”（1948年），至共和（1950年）止。',
                MODM('IND', 356.6, 1950, 'estimate', '356.6 million (interpolated between the censuses of 1941 and 1951, 361.1 million; disputed).', '3.566亿（据1941与1951年普查内插，1951年为3.611亿；有争议）。', pcert='disputed'),
                CC(g('C', 'An agrarian economy disrupted by partition.', '分治打乱之农业经济。'), g('C', 'Held two-thirds of Kashmir (1947–1948); annexed Hyderabad (1948).', '据有克什米尔三分之二（1947—1948年）；吞并海德拉巴（1948年）。'), ORD, ORD,
                   g('B', 'Over 500 princely states integrated; the constitution drafted.', '整合五百余土邦；起草宪法。'), g('D', 'Partition killed hundreds of thousands and displaced about 15 million.', '分治致数十万人死亡、约一千五百万人流离。')))]
I_GOV = g('B', 'Regular elections and an independent judiciary under the 1950 constitution.', '1950年宪法下定期选举与司法独立。')
SPEC[IND] = [X3(1950, 1964, 'Nehru\'s republic', '尼赫鲁之共和国',
                'From the constitution of 1950: the five-year plans, the linguistic states (1956), the annexation of Goa (1961) and the war with China (1962), until Nehru\'s death (1964).',
                '自1950年宪法起：五年计划，语言邦（1956年），吞并果阿（1961年）与中印战争（1962年），至尼赫鲁去世（1964年）止。',
                MODM('IND', 439.2, 1961, 'census', '439.2 million (census of 1961).', '4.392亿（1961年普查）。'),
                CC(g('C', 'Planned mixed economy with slow growth.', '计划混合经济，增长缓慢。'), g('C', 'Took Goa (1961) but lost the war with China (1962).', '取果阿（1961年）但败于中印战争（1962年）。'),
                   g('B', 'Leadership of the Non-Aligned Movement; Satyajit Ray\'s films.', '领导不结盟运动；萨蒂亚吉特·雷之电影。'), g('B', 'IITs (from 1951) and the atomic energy programme.', '印度理工学院（1951年起）与原子能计划。'), I_GOV,
                   g('D', 'Literacy about 28% and life expectancy about 41 (1961).', '识字率约28%，预期寿命约41岁（1961年）。'))),
             X3(1964, 1977, 'Shastri, Indira Gandhi and the Emergency', '夏斯特里、英迪拉·甘地与紧急状态',
                'From Nehru\'s death (1964): the war of 1965, the Green Revolution, the war of 1971, the nuclear test (1974) and the Emergency (1975–1977), until the Janata victory (1977).',
                '自尼赫鲁去世（1964年）起：1965年战争，绿色革命，1971年战争，核试验（1974年）与紧急状态（1975—1977年），至人民党胜选（1977年）止。',
                MODM('IND', 548.2, 1971, 'census', '548.2 million (census of 1971).', '5.482亿（1971年普查）。'),
                CC(g('C', 'Green Revolution in wheat; bank nationalisation (1969).', '小麦绿色革命；银行国有化（1969年）。'), g('B', 'Decisive victory over Pakistan in 1971.', '1971年对巴基斯坦取得决定性胜利。'), ORD,
                   g('B', 'First nuclear test (1974) and first satellite (1975).', '首次核试验（1974年）与首颗卫星（1975年）。'), g('C', 'The Emergency suspended civil liberties (1975–1977).', '紧急状态中止公民自由（1975—1977年）。'),
                   g('D', 'Mass poverty; forced sterilisations in the Emergency.', '普遍贫困；紧急状态中强制绝育。'))),
             X3(1977, 1991, 'Janata, Indira and Rajiv Gandhi', '人民党、英迪拉与拉吉夫·甘地',
                'From the Janata government (1977): Indira Gandhi\'s return (1980), Operation Blue Star and her assassination (1984), Rajiv Gandhi, the peacekeeping force in Sri Lanka (1987–1990), until the crisis and reforms of 1991.',
                '自人民党政府（1977年）起：英迪拉·甘地复出（1980年），“蓝星行动”与其遇刺（1984年），拉吉夫·甘地，赴斯里兰卡维和部队（1987—1990年），至1991年危机与改革止。',
                MODM('IND', 683.3, 1981, 'census', '683.3 million (census of 1981).', '6.833亿（1981年普查）。'),
                CC(g('C', 'Growth near 5%; the balance-of-payments crisis of 1991.', '增长率近5%；1991年国际收支危机。'), g('C', 'Siachen held (1984); the peacekeeping force in Sri Lanka withdrew (1990).', '据守锡亚琴（1984年）；斯里兰卡维和部队撤回（1990年）。'), ORD,
                   g('B', 'INSAT satellites and the beginnings of the software industry.', '国家卫星系列与软件业之萌芽。'), g('C', 'Insurgencies in Punjab and Kashmir; Indira Gandhi assassinated (1984).', '旁遮普与克什米尔叛乱；英迪拉·甘地遇刺（1984年）。'),
                   g('C', 'Literacy rose to about 52% (1991).', '识字率升至约52%（1991年）。'))),
             X3(1991, 2014, 'Liberalisation and coalition governments', '自由化与联合政府',
                'From the reforms of 1991: coalition governments, the nuclear tests (1998), the Kargil war (1999), rapid growth under Manmohan Singh, until the election of 2014.',
                '自1991年改革起：联合政府，核试验（1998年），卡吉尔战争（1999年），曼莫汉·辛格时期之高速增长，至2014年选举止。',
                MODM('IND', 1028.7, 2001, 'census', '1,028.7 million (census of 2001).', '10.287亿（2001年普查）。'),
                CC(g('B', 'Liberalisation; IT services exports; growth of 6–8% a year.', '经济自由化；信息技术服务出口；年增长6%—8%。'), g('B', 'Nuclear weapons tested (1998); Kargil retaken (1999).', '核武器试验（1998年）；收复卡吉尔（1999年）。'),
                   g('B', 'Bollywood and a large diaspora spread Indian culture worldwide.', '宝莱坞与庞大侨民将印度文化传播全球。'), g('B', 'Software services and Chandrayaan-1 (2008).', '软件服务与“月船一号”（2008年）。'), I_GOV,
                   g('C', 'Rural employment guarantee (2005); poverty halved.', '农村就业保障（2005年）；贫困减半。'))),
             X3(2014, '', 'Modi\'s India', '莫迪治下之印度',
                'From the election of 2014: Narendra Modi\'s governments, demonetisation (2016), the end of Kashmir\'s special status (2019), the pandemic, the landing near the lunar south pole (2023), to the present.',
                '自2014年选举起：纳伦德拉·莫迪政府，废钞（2016年），取消克什米尔特殊地位（2019年），疫情，月球南极附近着陆（2023年），至今。',
                MODM('IND', 1429, 2023, 'estimate', '1,429 million (2023, UN estimate; no census since 2011).', '14.29亿（2023年，联合国估计；2011年后未普查）。', y=2023),
                CC(g('B', 'One of the five largest economies; the UPI digital payment system.', '跻身世界五大经济体；统一支付接口数字支付系统。'), g('A', 'Nuclear triad (2018); the third-largest military budget.', '核三位一体（2018年）；军费居世界第三。'),
                   g('B', 'Global reach of Indian film, yoga and diaspora.', '印度电影、瑜伽与侨民之全球影响。'), g('B', 'Chandrayaan-3 landed near the lunar south pole (2023).', '“月船三号”于月球南极附近着陆（2023年）。'),
                   g('B', 'Elections on a vast scale; concerns over press freedom.', '超大规模选举；新闻自由受关注。'), g('C', 'Mass sanitation and food schemes; low per-capita income.', '大规模卫生与粮食计划；人均收入低。')))]

# --- Pakistan
SPEC[DPK] = [X3(1947, 1956, 'The dominion', '自治领',
                'The whole polity: from independence (1947): Jinnah\'s death (1948), Liaquat Ali Khan\'s assassination (1951), the dismissals of 1953–1954, SEATO and CENTO, One Unit (1955), until the constitution of 1956.',
                '整个政权：自独立（1947年）起：真纳去世（1948年），利亚卡特·阿里汗遇刺（1951年），1953—1954年之解职，东南亚条约组织与中央条约组织，“一个单位”（1955年），至1956年宪法止。',
                MODM('PAK2', 75.7, 1951, 'census', '75.7 million in both wings (census of 1951).', '东西两翼共7570万（1951年普查）。'),
                CC(g('C', 'Jute and cotton exports; a Korean War boom.', '黄麻与棉花出口；朝鲜战争景气。'), g('C', 'Held a third of Kashmir; joined SEATO (1954) and CENTO (1955).', '据有克什米尔三分之一；加入东南亚条约组织（1954年）与中央条约组织（1955年）。'), ORD, ORD,
                   g('D', 'No constitution for nine years; Governors-General dismissed governments.', '九年无宪法；总督罢免政府。'), g('D', 'Millions of refugees from partition.', '分治造成数百万难民。')))]
PAK_GOV_D = g('D', 'Military rule under martial law.', '军法管制下之军事统治。')
P_56 = X3(1956, 1958, 'The parliamentary republic', '议会制共和国',
          'Short phase: the 1956 constitution, ended by the coup of 1958 (mandatory boundaries). Four prime ministers in two years under President Mirza.',
          '短阶段：1956年宪法时期，以1958年政变告终（必要分界）。米尔扎总统任内两年四任总理。',
          MODM('PAK2', 89.4, 1957, 'estimate', '89.4 million in both wings (1957, interpolated from the UN estimates for 1955 and 1960; disputed).', '东西两翼共8940万（1957年，据联合国1955与1960年估计内插；有争议）。', pcert='disputed'),
          CC(ORD, ORD, ORD, ORD, g('D', 'Four prime ministers in two years; martial law in 1958.', '两年四任总理；1958年军法管制。'), g('D', 'Low literacy and life expectancy.', '识字率与预期寿命低。')))
P_58 = X3(1958, 1971, 'Ayub Khan and Yahya Khan', '阿尤布·汗与叶海亚·汗',
          'From the coup of 1958: Ayub Khan\'s decade of development, the Indus Waters Treaty (1960), the constitution of 1962, the war of 1965, Yahya Khan\'s martial law (1969), the election of 1970 and the war of 1971, until the surrender in the east (December 1971).',
          '自1958年政变起：阿尤布·汗之“发展十年”，《印度河水条约》（1960年），1962年宪法，1965年战争，叶海亚·汗军法管制（1969年），1970年选举与1971年战争，至东部投降（1971年12月）止。',
          MODM('PAK2', 109.6, 1965, 'estimate', '109.6 million in both wings (1965, UN estimates for Pakistan and Bangladesh).', '东西两翼共1.096亿（1965年，联合国对巴基斯坦与孟加拉国之估计）。'),
          CC(g('B', 'Growth near 6% a year; Mangla and Tarbela dams begun.', '年增长近6%；动工兴建曼格拉与塔贝拉大坝。'), g('D', 'Stalemate in 1965; defeat and loss of the east in 1971.', '1965年相持；1971年战败失去东部。'), ORD, ORD, PAK_GOV_D,
             g('D', 'Inequality between the wings; the 1970 cyclone.', '两翼间不平等；1970年飓风。')))
P_71 = X3(1971, 1973, 'Bhutto\'s presidency', '布托总统时期',
          'Short phase: the interim constitution, between the defeat of 1971 and the parliamentary constitution of 1973 (mandatory boundaries). Bhutto as president and civilian martial law administrator, the Simla Agreement (1972).',
          '短阶段：1971年战败至1973年议会制宪法之间之临时宪法时期（必要分界）。布托任总统兼文职军法管制官，《西姆拉协定》（1972年）。',
          MODM('PAK', 65.3, 1972, 'census', '65.3 million (census of 1972).', '6530万（1972年普查）。'),
          CC(g('C', 'Nationalisation of industries and banks.', '工业与银行国有化。'), g('D', '93,000 soldiers prisoners of war in India.', '九万三千官兵为印度战俘。'), ORD, ORD,
             g('C', 'Civilian rule restored; the 1973 constitution agreed.', '恢复文官统治；议定1973年宪法。'), g('D', 'Low literacy and life expectancy.', '识字率与预期寿命低。')))
P_73 = X3(1973, 1977, 'Bhutto\'s premiership', '布托总理时期',
          'Short phase: the parliamentary republic under the 1973 constitution, ended by the coup of 1977 (mandatory boundaries). The nuclear programme begun, the Balochistan insurgency.',
          '短阶段：1973年宪法下之议会制共和国，以1977年政变告终（必要分界）。启动核计划，俾路支叛乱。',
          MODM('PAK', 68.1, 1975, 'estimate', '68.1 million (1975, UN estimate).', '6810万（1975年，联合国估计）。'),
          CC(ORD, g('C', 'Insurgency in Balochistan (1973–1977).', '俾路支叛乱（1973—1977年）。'), ORD, g('C', 'Nuclear weapons programme begun.', '启动核武器计划。'),
             g('C', 'Parliamentary government; opposition repressed.', '议会政府；镇压反对派。'), g('D', 'Low literacy and life expectancy.', '识字率与预期寿命低。')))
def P_ZIA(s, e, nm_en, nm_zh, note_en, note_zh, m):
    return X3(s, e, nm_en, nm_zh, note_en, note_zh, m,
              CC(g('C', 'Growth near 6%; aid and remittances.', '增长近6%；援助与侨汇。'), g('B', 'Backed the Afghan mujahideen against the Soviet army.', '支持阿富汗圣战者对抗苏军。'), ORD,
                 g('C', 'Uranium enrichment at Kahuta.', '卡胡塔铀浓缩。'), PAK_GOV_D if s == 1977 else g('D', 'Zia kept the army and could dismiss the government.', '齐亚掌军并可罢免政府。'),
                 g('D', 'Hudood ordinances; refugees from Afghanistan.', '《胡杜德法令》；阿富汗难民。')))
P_88 = X3(1988, 1999, 'The civilian governments', '文官政府',
          'From Zia\'s death (1988): Benazir Bhutto and Nawaz Sharif in turn, four governments dismissed, the nuclear tests (1998) and Kargil (1999), until the coup of 1999.',
          '自齐亚去世（1988年）起：贝娜齐尔·布托与纳瓦兹·谢里夫轮替，四届政府被罢，核试验（1998年）与卡吉尔（1999年），至1999年政变止。',
          MODM('PAK', 132.4, 1998, 'census', '132.4 million (census of 1998).', '1.324亿（1998年普查）。'),
          CC(ORD, g('C', 'Nuclear weapons tested (1998); withdrew from Kargil (1999).', '核武器试验（1998年）；自卡吉尔撤退（1999年）。'), ORD, g('B', 'Nuclear weapons and ballistic missiles tested (1998).', '核武器与弹道导弹试验（1998年）。'),
             g('C', 'Elected governments repeatedly dismissed by the president.', '民选政府屡遭总统罢免。'), g('D', 'Low literacy; sectarian violence.', '识字率低；教派暴力。')))
def P_MUSH(s, e, nm_en, nm_zh, note_en, note_zh, m):
    return X3(s, e, nm_en, nm_zh, note_en, note_zh, m,
              CC(g('C', 'Growth of 6–7% in the mid-2000s.', '2000年代中期增长6%—7%。'), g('C', 'Ally in the war in Afghanistan; insurgency in the tribal areas.', '阿富汗战争之盟友；部落地区叛乱。'), ORD, ORD,
                 PAK_GOV_D if s == 1999 else g('C', 'Elected parliament under a president who stayed army chief to 2007.', '民选议会，总统兼任陆军参谋长至2007年。'), g('D', 'The 2005 earthquake killed some 86,000.', '2005年地震约八万六千人罹难。')))
P_08 = X3(2008, '', 'Civilian governments since 2008', '2008年以来之文官政府',
          'From the election of 2008: the 18th Amendment (2010), the floods of 2010 and 2022, Imran Khan\'s fall (2022), the election of 2024, to the present.',
          '自2008年选举起：第十八修正案（2010年），2010与2022年洪灾，伊姆兰·汗下台（2022年），2024年选举，至今。',
          MODM('PAK', 240.46, 2023, 'census', '240.5 million (census of 2023; enwiki "Demographics of Pakistan").', '2.405亿（2023年普查；英文维基“巴基斯坦人口”）。'),
          CC(g('C', 'Repeated balance-of-payments crises and IMF programmes.', '屡次国际收支危机与国际货币基金组织计划。'), g('C', 'A nuclear-armed army fighting the Pakistani Taliban.', '拥核军队对抗巴基斯坦塔利班。'), ORD, ORD,
             g('C', 'Civilian transfers of power under strong military influence.', '军方影响下之文官权力交接。'), g('D', 'The floods of 2022 affected some 33 million.', '2022年洪灾波及约三千三百万人。')))
Z1 = MODM('PAK', 84.3, 1981, 'census', '84.3 million (census of 1981).', '8430万（1981年普查）。')
if A3:
    PZ = [P_ZIA(1977, 1988, 'Zia-ul-Haq', '齐亚·哈克', 'From the coup of 1977: martial law, Bhutto\'s execution (1979), the Afghan war, the non-party election (1985) and the eighth amendment, until Zia\'s death (1988).',
                '自1977年政变起：军法管制，布托被处决（1979年），阿富汗战争，无党派选举（1985年）与第八修正案，至齐亚去世（1988年）止。', Z1)]
    PM = [P_MUSH(1999, 2008, 'Musharraf', '穆沙拉夫', 'From the coup of 1999: Musharraf as chief executive and president, the war in Afghanistan, the election of 2002 under military tutelage, the earthquake (2005) and the emergency of 2007, until the election of 2008.',
                 '自1999年政变起：穆沙拉夫任首席执行官与总统，阿富汗战争，军方监护下之2002年选举，地震（2005年）与2007年紧急状态，至2008年选举止。',
                 MODM('PAK', 174.4, 2005, 'estimate', '174.4 million (2005, UN estimate).', '1.744亿（2005年，联合国估计）。'))]
else:
    PZ = [P_ZIA(1977, 1985, 'Zia-ul-Haq\'s martial law', '齐亚·哈克军法管制', 'From the coup of 1977: martial law, Bhutto\'s execution (1979) and the Afghan war, until the non-party election and the end of martial law (1985).',
                '自1977年政变起：军法管制，布托被处决（1979年）与阿富汗战争，至无党派选举与解除军法管制（1985年）止。', Z1),
          P_ZIA(1985, 1988, 'Junejo\'s government', '朱内乔政府', 'Short phase: from the election of 1985 and the eighth amendment until Zia\'s death (1988; mandatory boundaries, D3 b).',
                '短阶段：自1985年选举与第八修正案至齐亚去世（1988年；必要分界，D3 b）。', MODM('PAK', 97.1, 1985, 'estimate', '97.1 million (1985, UN estimate).', '9710万（1985年，联合国估计）。'))]
    PM = [P_MUSH(1999, 2002, 'Musharraf\'s military government', '穆沙拉夫军政府', 'Short phase: from the coup of 1999 until the election of 2002 (mandatory boundaries, D3 b).', '短阶段：自1999年政变至2002年选举（必要分界，D3 b）。',
                 MODM('PAK', 154.4, 2000, 'estimate', '154.4 million (2000, UN estimate).', '1.544亿（2000年，联合国估计）。')),
          P_MUSH(2002, 2008, 'Musharraf\'s presidency', '穆沙拉夫总统时期', 'Short phase: from the election of 2002 until the election of 2008 (mandatory boundaries, D3 b).', '短阶段：自2002年选举至2008年选举（必要分界，D3 b）。',
                 MODM('PAK', 174.4, 2005, 'estimate', '174.4 million (2005, UN estimate).', '1.744亿（2005年，联合国估计）。'))]
SPEC[PAK] = [P_56, P_58, P_71, P_73] + PZ + [P_88] + PM + [P_08]

# --- Bangladesh
B_GOVM = g('D', 'Martial law; coups and counter-coups.', '军法管制；政变迭起。')
B_71 = X3(1971, 1972, 'The Liberation War', '解放战争',
          'Short phase: the provisional government, between independence and the constitution (mandatory boundaries). From the declaration of independence (March 1971): the Mujibnagar government, the war and the Indian intervention, until the constitution and Mujib\'s return (1972).',
          '短阶段：独立至制宪之间之临时政府时期（必要分界）。自独立宣言（1971年3月）起：穆吉布纳加尔政府，战争与印度介入，至制宪与穆吉布归国（1972年）止。',
          MODM('BGD', 68.4, 1972, 'estimate', '68.4 million (1972, interpolated from the UN estimates for 1970 and 1975; disputed).', '6840万（1972年，据联合国1970与1975年估计内插；有争议）。', pcert='disputed'),
          CC(g('D', 'War devastation; ten million refugees in India.', '战争破坏；一千万难民在印度。'), g('C', 'The Mukti Bahini won with Indian intervention.', '解放军借印度介入获胜。'), ORD, g('D', 'Infrastructure destroyed in the war.', '战争中基础设施被毁。'),
             g('C', 'A provisional government directed the war from Mujibnagar and Calcutta.', '临时政府自穆吉布纳加尔与加尔各答指挥战争。'), g('D', 'Mass killings by the Pakistani army.', '巴基斯坦军队大规模屠杀。')))
B_72 = X3(1972, 1975, 'Mujib\'s parliamentary republic', '穆吉布之议会制共和国',
          'Short phase: the constitution of 1972 to the one-party system and the coup of 1975 (mandatory boundaries). Recognition, the famine of 1974, BAKSAL.',
          '短阶段：1972年宪法至1975年一党制与政变（必要分界）。获承认，1974年饥荒，农工人民联盟。',
          MODM('BGD', 71.48, 1974, 'census', '71.5 million (census of 1974; 76.4 million adjusted).', '7150万（1974年普查；校正后7640万）。'),
          CC(g('D', 'Reconstruction stalled; the famine of 1974.', '重建停滞；1974年饥荒。'), g('D', 'A new army divided by factions.', '派系分裂之新军。'), ORD, g('D', 'Little industry.', '工业薄弱。'),
             g('C', 'A parliamentary constitution, then one-party rule (1975).', '议会制宪法，继而一党统治（1975年）。'), g('D', 'Famine deaths in 1974.', '1974年饥荒死亡。')))
if A3:
    BM = [X3(1975, 1982, 'Military rule and Ziaur Rahman', '军事统治与齐亚·拉赫曼',
             'Short phase: between the coups of 1975 and 1982 (mandatory boundaries). From the assassination of Mujib (August 1975): martial law, Ziaur Rahman\'s presidency (1977), the civilianised regime of 1979, his assassination (1981), until Ershad\'s coup (1982).',
             '短阶段：1975与1982年两次政变之间（必要分界）。自穆吉布遇刺（1975年8月）起：军法管制，齐亚·拉赫曼任总统（1977年），1979年文官化政权，其遇刺（1981年），至艾尔沙德政变（1982年）止。',
             MODM('BGD', 87.12, 1981, 'census', '87.1 million (census of 1981).', '8710万（1981年普查）。'),
             CC(g('C', 'Garment industry begun; food output recovered.', '成衣业起步；粮食生产恢复。'), ORD, ORD, g('D', 'Little industry.', '工业薄弱。'), B_GOVM, g('D', 'Widespread poverty.', '贫困普遍。'))),
          X3(1982, 1991, 'Ershad', '艾尔沙德',
             'From Ershad\'s coup (1982): martial law to 1986, the presidential elections of 1986 and 1988, the floods of 1988, until the uprising of 1990 and the return of parliamentary government (1991).',
             '自艾尔沙德政变（1982年）起：军法管制至1986年，1986与1988年总统选举，1988年洪灾，至1990年起义与恢复议会政府（1991年）止。',
             MODM('BGD', 106.31, 1991, 'census', '106.3 million (census of 1991).', '1.063亿（1991年普查）。'),
             CC(g('C', 'Garment exports grew rapidly.', '成衣出口迅速增长。'), ORD, ORD, g('D', 'Little industry.', '工业薄弱。'), B_GOVM, g('D', 'The floods of 1988 covered two-thirds of the country.', '1988年洪水淹没全国三分之二。')))]
else:
    BM = [X3(1975, 1979, 'Martial law', '军法管制', 'From the assassination of Mujib (August 1975): coups, Ziaur Rahman\'s presidency (1977), until the election of 1979 (D3 b).',
             '自穆吉布遇刺（1975年8月）起：政变迭起，齐亚·拉赫曼任总统（1977年），至1979年选举止（D3 b）。',
             MODM('BGD', 82.0, 1977, 'estimate', '82.0 million (1977, interpolated between the censuses of 1974 and 1981; disputed).', '8200万（1977年，据1974与1981年普查内插；有争议）。', pcert='disputed'),
             CC(ORD, ORD, ORD, g('D', 'Little industry.', '工业薄弱。'), B_GOVM, g('D', 'Widespread poverty.', '贫困普遍。'))),
          X3(1979, 1982, 'Zia\'s civilianised regime', '齐亚之文官化政权', 'Short phase: from the election of 1979 to Ershad\'s coup (1982; mandatory boundaries, D3 b).', '短阶段：自1979年选举至艾尔沙德政变（1982年；必要分界，D3 b）。',
             MODM('BGD', 87.12, 1981, 'census', '87.1 million (census of 1981).', '8710万（1981年普查）。'),
             CC(g('C', 'Garment industry begun.', '成衣业起步。'), ORD, ORD, g('D', 'Little industry.', '工业薄弱。'), g('C', 'Elected parliament under a dominant president.', '强势总统下之民选议会。'), g('D', 'Widespread poverty.', '贫困普遍。'))),
          X3(1982, 1986, 'Ershad\'s martial law', '艾尔沙德军法管制', 'Short phase: from Ershad\'s coup (1982) to the end of martial law (1986; mandatory boundaries, D3 b).', '短阶段：自艾尔沙德政变（1982年）至解除军法管制（1986年；必要分界，D3 b）。',
             MODM('BGD', 96.0, 1984, 'estimate', '96.0 million (1984, interpolated between the censuses; disputed).', '9600万（1984年，据普查内插；有争议）。', pcert='disputed'),
             CC(g('C', 'Garment exports grew.', '成衣出口增长。'), ORD, ORD, g('D', 'Little industry.', '工业薄弱。'), B_GOVM, g('D', 'Widespread poverty.', '贫困普遍。'))),
          X3(1986, 1991, 'Ershad\'s presidency', '艾尔沙德总统时期', 'Short phase: from the elections of 1986 to the uprising and the parliamentary amendment (1991; mandatory boundaries, D3 b).', '短阶段：自1986年选举至起义与议会制修正案（1991年；必要分界，D3 b）。',
             MODM('BGD', 106.31, 1991, 'census', '106.3 million (census of 1991).', '1.063亿（1991年普查）。'),
             CC(g('C', 'Garment exports grew rapidly.', '成衣出口迅速增长。'), ORD, ORD, g('D', 'Little industry.', '工业薄弱。'), g('D', 'Disputed elections under a military president.', '军人总统下之争议选举。'), g('D', 'The floods of 1988.', '1988年洪灾。')))]
SPEC[BGD] = [B_71, B_72] + BM + [
    X3(1991, 2009, 'The parliamentary democracy', '议会民主',
       'From the parliamentary amendment (1991): Khaleda Zia and Sheikh Hasina in turn under caretaker governments, the cyclone of 1991, the army-backed caretaker government (2007–2008), until Hasina\'s return (2009).',
       '自议会制修正案（1991年）起：卡莉达·齐亚与谢赫·哈西娜在看守政府安排下轮替，1991年飓风，军方支持之看守政府（2007—2008年），至哈西娜复出（2009年）止。',
       MODM('BGD', 124.36, 2001, 'census', '124.4 million (census of 2001).', '1.244亿（2001年普查）。'),
       CC(g('C', 'Garment exports and microcredit (Grameen Bank).', '成衣出口与小额信贷（格莱珉银行）。'), ORD, ORD, ORD, g('C', 'Alternating elected governments; boycotts and hartals.', '民选政府轮替；抵制与罢市。'),
          g('C', 'Falling child mortality; the 1991 cyclone killed some 138,000.', '儿童死亡率下降；1991年飓风约十三万八千人罹难。'))),
    X3(2009, 2024, 'Sheikh Hasina\'s rule', '谢赫·哈西娜统治',
       'From Hasina\'s return (2009): the end of the caretaker system (2011), the war crimes trials, Rana Plaza (2013), the Padma Bridge (2022), disputed elections, until the uprising of July–August 2024.',
       '自哈西娜复出（2009年）起：废除看守政府制度（2011年），战争罪审判，拉纳广场（2013年），帕德玛大桥（2022年），争议选举，至2024年7—8月起义止。',
       MODM('BGD', 142.32, 2011, 'census', '142.3 million (census of 2011).', '1.423亿（2011年普查）。'),
       CC(g('B', 'Growth of 6–7% a year; the second-largest garment exporter.', '年增长6%—7%；世界第二大成衣出口国。'), ORD, ORD, ORD,
          g('D', 'Dominant-party rule; disputed elections of 2014, 2018 and 2024.', '一党独大；2014、2018与2024年选举受争议。'), g('C', 'Poverty and child mortality fell sharply.', '贫困与儿童死亡率大幅下降。'))),
    X3(2024, '', 'The interim government and after', '临时政府及其后',
       'Short phase: the latest period, from the uprising that ended Hasina\'s rule (August 2024): Yunus\'s interim government, the election of February 2026 and the BNP government, to the present.',
       '短阶段：最新时期，自终结哈西娜统治之起义（2024年8月）起：尤努斯临时政府，2026年2月选举与民族主义党政府，至今。',
       MODM('BGD', 171.5, 2024, 'estimate', '171.5 million (2024 estimate; 169.8 million adjusted census of 2022; disputed).', '1.715亿（2024年估计；2022年普查校正后1.698亿；有争议）。', pcert='disputed'),
       CC(g('C', 'Garment exports strained by unrest.', '成衣出口受动荡拖累。'), ORD, ORD, ORD, g('C', 'Interim rule, then an elected government (2026).', '临时统治，继而民选政府（2026年）。'), g('C', 'Social gains kept despite unrest.', '动荡中社会成就得以保持。')))]

# --- Nepal
SPEC[NPL] = [X3(2008, 2015, 'The first constituent assemblies', '前两届制宪会议',
                'Short phase: from the republic to its constitution (mandatory boundaries). From the abolition of the monarchy (2008): Maoist and coalition governments, the dissolution of the first assembly (2012), the second assembly (2013), the earthquake (April 2015), until the constitution (September 2015).',
                '短阶段：自共和至其宪法（必要分界）。自废除君主制（2008年）起：毛派与联合政府，第一届制宪会议解散（2012年），第二届制宪会议（2013年），地震（2015年4月），至宪法颁布（2015年9月）止。',
                MODM('NPL', 26.49, 2011, 'census', '26.5 million (census of 2011).', '2650万（2011年普查）。'),
                CC(g('D', 'One of the least developed countries; economy reliant on remittances.', '最不发达国家之一；经济依赖侨汇。'), g('D', 'Integration of Maoist fighters into the army.', '毛派武装并入军队。'), ORD, g('D', 'Little infrastructure; power cuts.', '基础设施匮乏；停电频繁。'),
                   g('D', 'Eight governments; no constitution for seven years.', '八届政府；七年无宪法。'), g('D', 'The earthquake of 2015 killed some 9,000.', '2015年地震约九千人罹难。'))),
             X3(2015, '', 'The federal republic', '联邦共和国',
                'From the constitution of 2015: the Indian blockade (2015–2016), the federal elections of 2017 and 2022, the Gen Z protests (September 2025) and the election of March 2026, to the present.',
                '自2015年宪法起：印度封锁（2015—2016年），2017与2022年联邦选举，“Z世代”抗议（2025年9月）及2026年3月选举，至今。',
                MODM('NPL', 29.16, 2021, 'census', '29.2 million (census of 2021).', '2920万（2021年普查）。'),
                CC(g('D', 'Remittances about a quarter of GDP.', '侨汇约占国内生产总值四分之一。'), g('D', 'A small army.', '小规模军队。'), ORD, g('C', 'Hydropower expansion ended load-shedding (2018).', '水电扩张终结轮流停电（2018年）。'),
                   g('C', 'Federal elections held; the 2025 protests toppled the government.', '举行联邦选举；2025年抗议推翻政府。'), g('C', 'Poverty fell; life expectancy about 70.', '贫困下降；预期寿命约70岁。')))]

BATCH = [p for p in SPEC]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
for pid, lst in SPEC.items():
    d.rephase(pid, [x[0] for x in lst], source=W, reason='S175 re-phasing (§1a)')
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in SPEC}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in SPEC}
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= max(e, 2024), (sid, v[1], v[6])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(x['ruler_id'] for x in d.t['rulers'])
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'), acting=False):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else '', is_acting='true' if acting else 'false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def VER(rid, lst, *, cert='probable', x_en='', x_zh='', src=W, acting=None, **chg):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    f = {k: r[k] for k in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role', 'alt_name_en', 'alt_name_zh')}
    f.update({k: v for k, v in chg.items() if k in f})
    return R(r['polity_id'], rid, f['name_en'], f['name_zh'], f['start'], f['end'], f['title_id'], f['role'], cert=cert, x_en=x_en, x_zh=x_zh,
             alt_en=f['alt_name_en'], alt_zh=f['alt_name_zh'], src=src, lst=lst, acting=(r['is_acting'] == 'true') if acting is None else acting,
             sp=chg.get('sp', r['start_precision'] or 'exact'), ep=chg.get('ep', r['end_precision'] or 'exact'))
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
KING, SULTAN, PM, PRES, REG = 'title.king', 'title.sultan', 'title.prime_minister', 'title.president', 'title.regent_shezheng'
CMLA, CA = 'title.chief_martial_law_administrator', 'title.chief_adviser'

# --- the Maldives
LM = ('enwiki "List of Maldivian monarchs"', '英文维基“马尔代夫君主列表”')
CHR = ('chronicle dates (Tarikh, Radavali)', '编年史年代（《编年史》《拉达瓦利》）')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == MSU], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid == 'R008922':
        VER(rid, LM, cert='disputed', end='1176', x_en='Dhovemi, sultan from his conversion (1153); the list gives his reign 1141–1176 (end corrected from 1165); some copper plates date the conversion 1193; ' + CHR[0],
            x_zh='多韦米，自改宗（1153年）起称苏丹；列表定其在位为1141—1176年（终年由1165年更正）；部分铜板作1193年改宗；' + CHR[1])
    elif rid == 'R008923':
        VER(rid, LM, cert='disputed', start='1176', x_en='start corrected from 1165 to the list\'s 1176; ' + CHR[0], x_zh='起年由1165年更正为列表之1176年；' + CHR[1])
    elif rid == 'R008984':
        if A1:
            VER(rid, LM + (), start='1573', src=W + ';' + BRM, x_en='Hassan IX, baptised in Goa (1552); king in absentia, restored by treaty with the Utheemu regents (1573; counted from the end of the gap, S175 D1 a); died 1583',
                x_zh='哈桑九世，于果阿受洗（1552年）；在外之国王，依与乌提姆摄政之约复位（1573年；自中断结束起计，S175 D1 a）；卒于1583年')
        else:
            VER(rid, LM, src=W + ';' + BRM, x_en='Hassan IX, baptised in Goa (1552); king in absentia, in whose name the Portuguese ruled Malé (1558–1573) and the Utheemu regents after the treaty of 1573; died 1583',
                x_zh='哈桑九世，于果阿受洗（1552年）；在外之国王，葡萄牙人以其名统治马累（1558—1573年），1573年之约后乌提姆摄政亦以其名；卒于1583年')
    elif rid in ('R008985', 'R008986'):
        VER(rid, LM, x_en='Christian king in Goa, in whose name the Utheemu regents ruled' + ('; de-recognised after a failed expedition to abolish the regency (1632)' if rid == 'R008986' else ''),
            x_zh='居果阿之基督教国王，乌提姆摄政以其名统治' + ('；谋废摄政之远征失败后不再获承认（1632年）' if rid == 'R008986' else ''))
    elif rid == 'R008987':
        VER(rid, LM, x_en='regent for Dom Philippe from 1620; proclaimed sultan in 1632', x_zh='1620年起为多姆·菲利普之摄政；1632年称苏丹')
    elif rid == 'R008998':
        VER(rid, LM, x_en='seized by the Ali Raja of Cannanore (1752) and held at Kavaratti until his death (1757)', x_zh='为坎努尔阿里罗阇所掳（1752年），囚于卡瓦拉蒂至卒（1757年）')
    elif rid == 'R009001':
        VER(rid, LM, alt_name_en='Muleegey Don Hassan Manikufaan', alt_name_zh='穆利盖·唐·哈桑·马尼库凡', x_en='reigned in the absence of the Dhiyamigili heir; abdicated on his return (1766)', x_zh='于迪亚米吉利继承人不在时在位；其归时退位（1766年）')
    elif rid == 'R009003':
        VER(rid, LM, x_en='seized the throne while Ghiyath al-Din was on the hajj (1774), founding the Huraa house (an internal takeover)', x_zh='趁吉亚斯丁朝觐时夺位（1774年），开创胡拉家族（内部取代）')
    elif rid == 'R009009':
        VER(rid, LM, x_en='accepted British protection on 16 December 1887 (the end of the span); abdicated 1888', x_zh='1887年12月16日接受英国保护（区间之终）；1888年退位')
    elif rid == 'R001819':
        VER(rid, LM + (), src=W + ';' + LOCM, x_en='elected sultan in 1954; took the title of King at independence (1965); deposed by the referendum of 1968', x_zh='1954年当选苏丹；独立时改称国王（1965年）；1968年公投后被废')
    else:
        VER(rid, LM, cert='disputed' if int(r['start']) < 1340 else 'probable', x_en=CHR[0] if int(r['start']) < 1340 else '', x_zh=CHR[1] if int(r['start']) < 1340 else '')
if A2:
    R(MSU, None, 'Koimala', '科伊马拉', 1121, 1141, KING, sp='circa', cert='disputed', alt_en='Mahaabarana Adeettiya', alt_zh='摩诃跋罗那·阿迪蒂耶', lst=LM,
      x_en='first king of the Theemuge house and of all the atolls; ' + CHR[0], x_zh='提姆格家族及统辖诸环礁之首王；' + CHR[1])
    R(MSU, None, 'Dhovemi', '多韦米', 1141, 1153, KING, cert='disputed', lst=LM, x_en='nephew of Koimala; reigned as a Buddhist king until his conversion (1153); ' + CHR[0], x_zh='科伊马拉之外甥；以佛教君主在位至改宗（1153年）；' + CHR[1])
REGROWS = [('Muhammad Thakurufaanu', '穆罕默德·塔库鲁法努', 1573, 1585, 'Bodu Thakurufaanu', '博杜·塔库鲁法努',
            'expelled the Portuguese (1573); co-regent for Dom Manoel and Dom João under the treaty, took the title of sultan in 1583 (national tradition counts him sultan from 1573)', '逐葡萄牙人（1573年）；依约为多姆·马诺埃尔与多姆·若昂之共同摄政，1583年称苏丹（国史自1573年起计其为苏丹）'),
           ('Ibrahim Kalaafaan', '伊卜拉欣·卡拉凡', 1585, 1609, '', '', 'son of Muhammad Thakurufaanu; de facto sultan and legally regent for the kings in Goa (Pyrard\'s "king")', '穆罕默德·塔库鲁法努之子；事实上之苏丹，法律上为果阿诸王之摄政（皮拉尔所称之“国王”）'),
           ('Hussain Faamuladeyri Kilege', '侯赛因·法穆拉德里·基莱格', 1609, 1620, '', '', 'regent for Dom Philippe', '多姆·菲利普之摄政'),
           ('Muhammad Imaduddin I', '穆罕默德·伊马杜丁一世', 1620, 1632, '', '', 'regent for Dom Philippe until proclaimed sultan (1632)', '多姆·菲利普之摄政，至称苏丹（1632年）')]
for en, zh, s, e, aen, azh, xe, xz in REGROWS:
    R(MSU, None, en, zh, s, e, REG, 'effective_ruler', cert='probable' if en != 'Hussain Faamuladeyri Kilege' else 'disputed', alt_en=aen, alt_zh=azh, lst=LM, x_en=xe, x_zh=xz)
if not A1:
    R(MSU, None, 'Andiri Andirin', '安迪里·安迪林', 1558, 1573, REG, 'effective_ruler', alt_en='Andreas Andre', alt_zh='安德烈亚斯·安德烈', lst=LM, src=W + ';' + BRM,
      x_en='Portuguese captain at Malé, regent for Dom Manoel; killed by Muhammad Thakurufaanu (1573; S175 D1 b)', x_zh='驻马累之葡萄牙首领，多姆·马诺埃尔之摄政；为穆罕默德·塔库鲁法努所杀（1573年；S175 D1 b）')
R(MSU, None, 'Hassan Manikufaan', '哈桑·马尼库凡', 1753, 1759, REG, 'effective_ruler', alt_en='Muleegey Don Hassan Manikufaan', alt_zh='穆利盖·唐·哈桑·马尼库凡', lst=LM,
  x_en='recovered Malé from the Malabars (1753); de facto regent for the captive sultan and the sultanas Amina I and II; sultan as Hasan Izz ud-din from 1759', x_zh='自马拉巴尔人手中收复马累（1753年）；为被囚苏丹及阿米娜一世、二世之事实摄政；1759年起为苏丹哈桑·伊兹丁')
R(MSU, None, 'Ibrahim Nasir', '伊卜拉欣·纳西尔', 1965, 1968, PM, 'head_of_government', lst=('enwiki "Ibrahim Nasir"', '英文维基“伊卜拉欣·纳西尔”'),
  x_en='prime minister from 1957; signed the independence agreement (1965); president of the republic from 1968', x_zh='1957年起任总理；签署独立协定（1965年）；1968年起任共和国总统')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == MRE], key=lambda x: x['ruler_id']):
    VER(r['ruler_id'], ('enwiki "List of presidents of the Maldives"', '英文维基“马尔代夫总统列表”'),
        x_en={'R021961': 'elected by the Majlis and ratified by referendum', 'R021962': 'sole candidate in six referendums; first multi-party election lost (2008)', 'R021964': 'vice-president who succeeded on Nasheed\'s resignation (7 February 2012)'}.get(r['ruler_id'], ''),
        x_zh={'R021961': '由议会选出并经公投确认', 'R021962': '六次公投之唯一候选人；首次多党选举落败（2008年）', 'R021964': '纳希德辞职（2012年2月7日）后由副总统继任'}.get(r['ruler_id'], ''))

# --- Bhutan
LB = ('enwiki "List of rulers of Bhutan"', '英文维基“不丹统治者列表”')
LBP = ('enwiki "Prime Minister of Bhutan"', '英文维基“不丹首相”')
CHAIRS = ['R019521', 'R019522', 'R019523', 'R019524', 'R019525', 'R019526', 'R019527', 'R019528', 'R019529', 'R019531']
DEL('R019513', 'Ugyen Dorji was Gongzim (chief chamberlain) under an absolute monarchy, not an effective ruler (A.3: absolute monarchy, monarch only; S175)')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == BHU and x['ruler_id'] not in USED], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid in CHAIRS:
        if A4:
            VER(rid, LBP, x_en='chairman of the Council of Ministers (Lyonchen), elected by the National Assembly and rotating yearly after the devolution of 1998 (S175 D4 a)',
                x_zh='大臣会议主席（首相），1998年分权后由国民议会选出、每年轮任（S175 D4 a）')
        else:
            DEL(rid, 'S175 D4 b: Bhutan stays an absolute monarchy until the constitution of 2008; the rotating chairmen of the Council of Ministers are not stored (A.3)')
    elif rid == 'R019514':
        VER(rid, LB, x_en='elected hereditary Druk Gyalpo at Punakha (17 December 1907); died 1926', x_zh='于普那卡被推举为世袭竹巴杰波（1907年12月17日）；卒于1926年')
    elif rid == 'R019518':
        VER(rid, LB, x_en='king from 1952; counted from UN membership (1971); died 1972', x_zh='1952年起为国王；自加入联合国（1971年）起计；卒于1972年')
    elif rid == 'R019520':
        VER(rid, LB, x_en='abdicated in favour of his son (December 2006)', x_zh='让位于其子（2006年12月）')
    else:
        VER(rid, LB if r['role'] == 'monarch' else LBP)
for en, zh, s, e in [('Sonam Tobgye', '索南·托杰', 2013, 2013), ('Tshering Wangchuk', '次仁·旺楚克', 2018, 2018), ('Chogyal Dago Rigdzin', '曲杰·达果·仁增', 2023, 2024)]:
    R(BHU, None, en, zh, s, e, CA, 'head_of_government', acting=True, lst=LBP, x_en='chief adviser of the interim government before the general election', x_zh='大选前临时政府之首席顾问')

# --- India
LPI = ('enwiki "List of presidents of India"', '英文维基“印度总统列表”')
LPMI = ('enwiki "List of prime ministers of India"', '英文维基“印度总理列表”')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == DIN], key=lambda x: x['ruler_id']):
    VER(r['ruler_id'], ('enwiki "Dominion of India"', '英文维基“印度自治领”'),
        x_en={'R020917': 'last Viceroy and first Governor-General', 'R020918': 'King of India; the title Emperor of India dropped (1948)', 'R020920': 'the only Indian Governor-General'}.get(r['ruler_id'], ''),
        x_zh={'R020917': '末代副王与首任总督', 'R020918': '印度国王；1948年去除“印度皇帝”称号', 'R020920': '唯一之印度籍总督'}.get(r['ruler_id'], ''))
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == IND], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid == 'R021229':
        VER(rid, LPI, x_en='elected president (24 August 1969); acting president earlier in 1969 (separate row)', x_zh='当选总统（1969年8月24日）；1969年早些时候任代总统（另列）')
    elif rid == 'R021227':
        VER(rid, LPMI, x_en='declared the Emergency (1975–1977); lost the election of 1977', x_zh='宣布紧急状态（1975—1977年）；1977年选举落败')
    else:
        VER(rid, LPI if r['role'] == 'head_of_state' else LPMI)
for en, zh, s, e, xe, xz in [('V. V. Giri', '瓦拉哈吉里·文卡塔·吉里', 1969, 1969, 'acting president after Zakir Husain\'s death (3 May – 20 July 1969)', '扎基尔·侯赛因去世后任代总统（1969年5月3日—7月20日）'),
                             ('Mohammad Hidayatullah', '穆罕默德·希达亚图拉', 1969, 1969, 'chief justice, acting president (20 July – 24 August 1969)', '首席大法官，代总统（1969年7月20日—8月24日）'),
                             ('B. D. Jatti', 'B·D·贾蒂', 1977, 1977, 'acting president after Fakhruddin Ali Ahmed\'s death (11 February – 25 July 1977)', '法赫鲁丁·阿里·艾哈迈德去世后任代总统（1977年2月11日—7月25日）')]:
    R(IND, None, en, zh, s, e, PRES, 'head_of_state', acting=True, lst=LPI, x_en=xe, x_zh=xz)

# --- Pakistan
LPP = ('enwiki "List of presidents of Pakistan"', '英文维基“巴基斯坦总统列表”')
LPMP = ('enwiki "List of prime ministers of Pakistan"', '英文维基“巴基斯坦总理列表”')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == DPK], key=lambda x: x['ruler_id']):
    VER(r['ruler_id'], LPMP if r['role'] == 'head_of_government' else ('enwiki "Dominion of Pakistan"', '英文维基“巴基斯坦自治领”'),
        x_en={'R020922': 'assassinated (16 October 1951)', 'R020926': 'dismissed Nazimuddin\'s government (1953) and the constituent assembly (1954)'}.get(r['ruler_id'], ''),
        x_zh={'R020922': '遇刺（1951年10月16日）', 'R020926': '罢免纳齐姆丁政府（1953年）与制宪会议（1954年）'}.get(r['ruler_id'], ''))
PAK_MIL_PM = {'R021341', 'R021350', 'R021351', 'R021352'}
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == PAK], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid == 'R021336':
        DEL(rid, 'Nurul Amin was prime minister for 13 days (7–20 December 1971) under Yahya Khan\'s martial law: under one month (A.3; S175)')
    elif rid in PAK_MIL_PM:
        if A3:
            DEL(rid, 'S175 D3 a: prime minister subordinate to a military ruler (Zia-ul-Haq 1985–1988, Musharraf 2002–2007); not stored under a military regime (A.3: junta chief + head of state)')
        else:
            VER(rid, LPMP, x_en='kept under S175 D3 b (the civilianised years counted as parliamentary)', x_zh='依S175 D3 b保留（文官化时期计作议会制）')
    elif rid == 'R021334':
        VER(rid, LPP, x_en='chief martial law administrator from 7 October 1958 and president from 27 October 1958; resigned (25 March 1969)', x_zh='1958年10月7日起任军法管制首席执行官，10月27日起任总统；辞职（1969年3月25日）')
    elif rid == 'R021335':
        VER(rid, LPP, x_en='chief martial law administrator and president; resigned after the defeat of 1971', x_zh='军法管制首席执行官兼总统；1971年战败后辞职')
    elif rid == 'R021337':
        VER(rid, LPP, x_en='president and civilian chief martial law administrator to April 1972, under the interim constitution', x_zh='临时宪法下任总统，兼文职军法管制首席执行官至1972年4月')
    elif rid == 'R021340':
        VER(rid, LPP, x_en='president from 16 September 1978; chief martial law administrator 1977–1985 (separate row); killed in an air crash (1988)', x_zh='1978年9月16日起任总统；1977—1985年任军法管制首席执行官（另列）；死于空难（1988年）')
    elif rid == 'R021344':
        VER(rid, LPMP, x_en='dismissed in April 1993 and reinstated by the Supreme Court (May 1993); Balakh Sher Mazari\'s caretaker interlude not stored', x_zh='1993年4月被罢，最高法院判复职（1993年5月）；巴拉赫·谢尔·马扎里之看守插曲不列')
    elif rid == 'R021349':
        VER(rid, LPP, x_en='president from 20 June 2001; chief executive 1999–2002 (separate row); resigned (18 August 2008)', x_zh='2001年6月20日起任总统；1999—2002年任首席执行官（另列）；辞职（2008年8月18日）')
    else:
        VER(rid, LPP if r['role'] == 'head_of_state' else LPMP)
R(PAK, None, 'Muhammad Zia-ul-Haq', '穆罕默德·齐亚·哈克', 1977, 1985, CMLA, 'effective_ruler', lst=('enwiki "Muhammad Zia-ul-Haq"', '英文维基“穆罕默德·齐亚·哈克”'),
  x_en='chief martial law administrator from the coup of 5 July 1977 until martial law was lifted (30 December 1985)', x_zh='自1977年7月5日政变起任军法管制首席执行官，至1985年12月30日解除军法管制')
R(PAK, None, 'Pervez Musharraf', '佩尔韦兹·穆沙拉夫', 1999, 2002, 'title.chief_executive_shouxi', 'effective_ruler', lst=('enwiki "Pervez Musharraf"', '英文维基“佩尔韦兹·穆沙拉夫”'),
  x_en='chief executive from the coup of 12 October 1999 to the installation of the elected prime minister (November 2002)', x_zh='自1999年10月12日政变起任首席执行官，至民选总理就任（2002年11月）')
CT = [('Ghulam Mustafa Jatoi', '古拉姆·穆斯塔法·贾托伊', 1990, 1990), ('Moeenuddin Ahmad Qureshi', '莫因丁·艾哈迈德·库雷希', 1993, 1993), ('Malik Meraj Khalid', '马利克·梅拉吉·哈利德', 1996, 1997),
      ('Mir Hazar Khan Khoso', '米尔·哈扎尔·汗·科索', 2013, 2013), ('Nasirul Mulk', '纳西尔·穆尔克', 2018, 2018), ('Anwaar ul Haq Kakar', '安瓦尔·哈克·卡卡尔', 2023, 2024)]
if not A3:
    CT.append(('Muhammad Mian Soomro', '穆罕默德·米安·苏姆罗', 2007, 2008))
for en, zh, s, e in CT:
    R(PAK, None, en, zh, s, e, PM, 'head_of_government', acting=True, lst=LPMP, x_en='caretaker prime minister before a general election', x_zh='大选前之看守总理')
for s, e, xe, xz in [(1993, 1993, 'acting president, 18 July – 14 November 1993', '代总统，1993年7月18日—11月14日'), (1997, 1998, 'acting president, 2 December 1997 – 1 January 1998', '代总统，1997年12月2日—1998年1月1日')]:
    R(PAK, None, 'Wasim Sajjad', '瓦西姆·萨贾德', s, e, PRES, 'head_of_state', acting=True, lst=LPP, x_en='chairman of the Senate; ' + xe, x_zh='参议院主席；' + xz)

# --- Bangladesh
LPB = ('enwiki "List of presidents of Bangladesh"', '英文维基“孟加拉国总统列表”')
LPMB = ('enwiki "List of prime ministers of Bangladesh"', '英文维基“孟加拉国总理列表”')
BGD_MIL_PM = {'R022080', 'R022085', 'R022086', 'R022087'}
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == BGD], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid in ('R022079', 'R022084'):
        DEL(rid, ('Mashiur Rahman, senior minister' if rid == 'R022079' else 'Ataur Rahman Khan, prime minister') + ' under martial law (A.3: military regime, junta chief + head of state; S175)')
    elif rid in BGD_MIL_PM:
        if A3:
            DEL(rid, 'S175 D3 a: prime minister subordinate to the military president (Ziaur Rahman 1979–1981, Ershad 1986–1990; Britannica: power "effectively remained with the army"); not stored (A.3)')
        else:
            VER(rid, LPMB, x_en='kept under S175 D3 b (the civilianised years counted as premier-presidential)', x_zh='依S175 D3 b保留（文官化时期计作总理总统制）')
    elif rid in ('R022091', 'R022094', 'R022099', 'R022100', 'R022105'):
        VER(rid, LPMB, title_id=CA, acting=True, src=W + (';' + BRB if rid == 'R022100' else ''),
            x_en='chief adviser of the ' + ('interim government after the uprising of 2024' if rid == 'R022105' else 'caretaker government' + (' backed by the army' if rid == 'R022100' else '')) + ' (title corrected from prime minister)',
            x_zh=('2024年起义后临时政府' if rid == 'R022105' else ('军方支持之' if rid == 'R022100' else '') + '看守政府') + '之首席顾问（称号由总理更正）')
    elif rid in ('R022069', 'R022088', 'R022097'):
        VER(rid, LPB, acting=True, x_en={'R022069': 'acting president while Mujib was a prisoner in Pakistan', 'R022088': 'acting president after Ershad\'s resignation (6 December 1990)', 'R022097': 'acting president (77 days)'}[rid],
            x_zh={'R022069': '穆吉布被囚于巴基斯坦期间之代总统', 'R022088': '艾尔沙德辞职（1990年12月6日）后之代总统', 'R022097': '代总统（77天）'}[rid])
    elif rid == 'R022104':
        VER(rid, LPB, end='2026', x_en='resigned (24 July 2026; end added)', x_zh='辞职（2026年7月24日；补终年）')
    elif rid == 'R022074':
        VER(rid, LPB, x_en='president under the one-party constitution (25 January – 15 August 1975); assassinated in the coup', x_zh='一党制宪法下之总统（1975年1月25日—8月15日）；于政变中遇害')
    elif rid == 'R022083':
        VER(rid, LPB, src=W + ';' + BRB, x_en='president from 11 December 1983; chief martial law administrator 1982–1986 (separate row); resigned (6 December 1990)', x_zh='1983年12月11日起任总统；1982—1986年任军法管制首席执行官（另列）；辞职（1990年12月6日）')
    else:
        VER(rid, LPB if r['role'] == 'head_of_state' else LPMB)
R(BGD, None, 'Sheikh Mujibur Rahman', '谢赫·穆吉布尔·拉赫曼', 1975, 1975, 'title.chairman_of_baksal', 'party_leader', lst=('enwiki "Bangladesh Krishak Sramik Awami League"', '英文维基“孟加拉农工人民联盟”'),
  x_en='chairman of the single national party (BAKSAL) from February 1975 (A.3: one-party state)', x_zh='1975年2月起任唯一全国性政党（农工人民联盟）主席（A.3：一党制国家）')
R(BGD, None, 'Ziaur Rahman', '齐亚·拉赫曼', 1976, 1979, CMLA, 'effective_ruler', lst=('enwiki "Ziaur Rahman"', '英文维基“齐亚·拉赫曼”'),
  x_en='chief martial law administrator from 29 November 1976 until martial law was lifted (1979); president from 1977', x_zh='1976年11月29日起任军法管制首席执行官，至1979年解除军法管制；1977年起任总统')
R(BGD, None, 'Hussain Muhammad Ershad', '侯赛因·穆罕默德·艾尔沙德', 1982, 1986, CMLA, 'effective_ruler', src=W + ';' + BRB, lst=('enwiki "Hussain Muhammad Ershad"', '英文维基“侯赛因·穆罕默德·艾尔沙德”'),
  x_en='chief martial law administrator from the coup of 24 March 1982 until martial law was lifted (10 November 1986)', x_zh='自1982年3月24日政变起任军法管制首席执行官，至1986年11月10日解除军法管制')
R(BGD, None, 'Mirza Fakhrul Islam Alamgir', '米尔扎·法赫鲁尔·伊斯兰·阿拉姆吉尔', 2026, '', PRES, 'head_of_state', lst=LPB,
  x_en='elected by parliament (20 August 2026) and sworn in on 21 August 2026; Hafiz Uddin Ahmad\'s 28 days as acting president not stored (under one month)', x_zh='由议会选出（2026年8月20日），8月21日宣誓就职；哈菲兹·乌丁·艾哈迈德28天之代总统任期不列（不足一月）')

# --- Nepal
LPN = ('enwiki "List of prime ministers of Nepal"', '英文维基“尼泊尔总理列表”')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == NPL], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid == 'R023442':
        VER(rid, LPN, title_id='title.chairman_of_the_council_of_ministers', acting=True, x_en='chief justice heading the interim election council of ministers (title corrected from prime minister)', x_zh='首席大法官主持临时选举部长会议（称号由总理更正）')
    elif rid == 'R023453':
        VER(rid, LPN, acting=True, x_en='interim prime minister after the Gen Z protests (12 September 2025 – 27 March 2026)', x_zh='“Z世代”抗议后之临时总理（2025年9月12日—2026年3月27日）')
    elif rid == 'R023454':
        VER(rid, LPN, x_en='sworn in on 27 March 2026 after the RSP won 182 of 275 seats', x_zh='国家独立党赢得275席中之182席后于2026年3月27日宣誓就职')
    else:
        VER(rid, ('enwiki "President of Nepal"', '英文维基“尼泊尔总统”') if r['role'] == 'head_of_state' else LPN)
R(NPL, None, 'Girija Prasad Koirala', '吉里贾·普拉萨德·柯伊拉腊', 2008, 2008, PM, 'head_of_government', lst=LPN, x_en='interim prime minister from 2007, in office at the republic\'s proclamation until 18 August 2008', x_zh='2007年起任临时总理，共和宣告时在任至2008年8月18日')
R(NPL, None, 'Girija Prasad Koirala', '吉里贾·普拉萨德·柯伊拉腊', 2008, 2008, PRES, 'head_of_state', acting=True, lst=LPN, x_en='acting head of state until the first president took office (23 July 2008)', x_zh='代行国家元首职权至首任总统就职（2008年7月23日）')
left = [x['ruler_id'] for x in d.t['rulers'] if x['polity_id'] in set(BATCH) and x['ruler_id'] <= MAXR and x['ruler_id'] not in USED]
assert not left, left

# ------------------------------------------------------------------ 5. attributes (§7)
for pid in BATCH:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
for pid, cc in [(MSU, 'MDV'), (MRE, 'MDV'), (BHU, 'BTN'), (DIN, 'IND'), (IND, 'IND'), (DPK, 'PAK;BGD'), (PAK, 'PAK;BGD'), (BGD, 'BGD'), (NPL, 'NPL')]:
    d.set_polity(pid, present_day_codes=cc, source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end'] or 2026))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
        bb = '' if (not sp_['end'] and int(e) >= 2026) else b
        d.add_attribute(pid, attr, val, role, start=a, end=bb, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'] or 2026)
def basic(pid, govs, seats, rels, langs, eths):
    s0, e0 = span_all(pid)
    for i, x in enumerate(govs):
        val, a, b, nen, nzh = x[:5]
        att(pid, 'government_type', val, '', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=x[5] if len(x) > 5 else 'probable')
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            role = x[6] if len(x) > 6 else {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
ABS, CONST, REALM, PARL, PRESR, SEMI, MIL, PARTY, PROV, PERS = ('gov.mon.absolute', 'gov.mon.constitutional', 'gov.mon.realm', 'gov.rep.parliamentary', 'gov.rep.presidential',
                                                               'gov.rep.semi_presidential', 'gov.military', 'gov.party', 'gov.provisional', 'gov.personalist')
SUN, HIN, VAJ = 'rel.sunni_islam', 'rel.hinduism', 'rel.vajrayana_buddhism'
basic(MSU, [(ABS, None, 1887, 'Sultan with viziers and a council at Malé', '马累苏丹与维齐尔及会议'), (CONST, 1965, None, 'King with a prime minister responsible to the Majlis', '国王与对议会负责之总理')],
      [('place.male', None, None, 'Malé', '马累')],
      ([('rel.buddhism', None, 1153, 'Buddhism before the conversion', '改宗前之佛教', 'disputed')] if A2 else []) + [(SUN, 1153, None, 'Sunni Islam (Maliki, later Shafi\'i law) from the conversion', '自改宗起逊尼派伊斯兰教（马利基派，后沙斐仪派）')],
      [('lang.maldivian', None, None, 'Dhivehi; Arabic in law and administration', '迪维希语；法律与行政用阿拉伯语')], [('eth.maldivian', None, None, 'Maldivian royal houses', '马尔代夫诸王室')])
basic(MRE, [(PERS, None, 2008, 'Presidents elected by the Majlis and confirmed by sole-candidate referendums; no legal parties until 2005', '总统由议会选出、经单一候选人公投确认；2005年前无合法政党', 'disputed'),
            (PRESR, 2008, None, 'Executive presidency with multi-party elections (constitution of 2008)', '多党选举之行政总统制（2008年宪法）')],
      [('place.male', None, None, 'Malé', '马累')], [(SUN, None, None, 'Sunni Islam, the state religion; citizenship limited to Muslims', '逊尼派伊斯兰教为国教；公民身份限于穆斯林')],
      [('lang.maldivian', None, None, 'Dhivehi', '迪维希语')], [('eth.maldivian', None, None, 'Maldivians, nearly the whole citizenry', '马尔代夫人，几占全体公民', 'probable', 'predominant')])
BHU_G = [(ABS, None, 1998 if A4 else 2008, 'Hereditary Druk Gyalpo; National Assembly from 1953', '世袭竹巴杰波；1953年起设国民议会'),
         (CONST, 1998 if A4 else 2008, None, ('Executive power devolved to an elected Council of Ministers (1998), then the constitution of 2008' if A4 else 'Constitution of 2008: parliamentary democracy under the king'),
          ('行政权移交民选大臣会议（1998年），继而2008年宪法' if A4 else '2008年宪法：国王下之议会民主'), 'disputed' if A4 else 'probable')]
basic(BHU, BHU_G, [('place.punakha', None, 1910, 'Punakha, the winter seat of government', '普那卡，冬季政府驻地'), ('place.thimphu', 1971, None, 'Thimphu (capital from 1955, permanent from 1961)', '廷布（1955年起为首都，1961年起常驻）')],
      [(VAJ, None, None, 'Drukpa Kagyu Buddhism, the state church', '竹巴噶举派佛教为国家教会')], [('lang.dzongkha', None, None, 'Dzongkha (national language from 1971)', '宗卡语（1971年起为国语）')],
      [('eth.ngalop', None, None, 'Ngalop Wangchuck house', '阿洛人旺楚克家族')])
basic(DIN, [(REALM, None, None, 'Commonwealth realm under the Government of India Act 1935 as adapted, with a constituent assembly', '依改订之《1935年印度政府法》之英联邦王国，设制宪会议')],
      [('place.new_delhi', None, None, 'New Delhi', '新德里')], [(HIN, None, None, 'Hindu majority, about 85% after partition; a secular state', '印度教徒占多数，分治后约85%；世俗国家', 'probable', 'predominant')],
      [('lang.english', None, None, 'English in government; Hindi adopted by the constituent assembly (1949)', '政府用英语；制宪会议通过印地语（1949年）')],
      [('eth.indo_aryan', None, None, 'Indo-Aryan peoples, about three-quarters (no single people dominant)', '印度-雅利安诸民族，约四分之三（无单一民族居主导）', 'probable', 'majority')])
basic(IND, [(PARL, None, None, 'Federal parliamentary republic; the Emergency (1975–1977) within it', '联邦议会制共和国；紧急状态（1975—1977年）在其内')],
      [('place.new_delhi', None, None, 'New Delhi', '新德里')], [(HIN, None, None, 'Hindu majority, about 80% (2011 census); a secular state', '印度教徒占多数，约80%（2011年普查）；世俗国家', 'probable', 'predominant')],
      [('lang.hindi', None, None, 'Hindi, the official language of the Union', '印地语为联邦官方语言'), ('lang.english', None, None, 'English, the associate official language', '英语为辅助官方语言')],
      [('eth.indo_aryan', None, None, 'Indo-Aryan peoples, about 78% by language (2011); no single people dominant', '印度-雅利安诸民族，按语言约78%（2011年）；无单一民族居主导', 'probable', 'majority'),
       ('eth.dravidian_peoples', None, None, 'Dravidian peoples, about 20% by language (2011)', '达罗毗荼诸民族，按语言约20%（2011年）', 'probable', 'major')])
basic(DPK, [(REALM, None, None, 'Commonwealth realm under the Government of India Act 1935 as adapted', '依改订之《1935年印度政府法》之英联邦王国')],
      [('place.karachi', None, None, 'Karachi', '卡拉奇')], [(SUN, None, None, 'Muslim majority, about 85%, mainly Sunni', '穆斯林占多数，约85%，以逊尼派为主', 'probable', 'predominant')],
      [('lang.english', None, None, 'English in government', '政府用英语'), ('lang.urdu', None, None, 'Urdu, the national language; Bengali demanded in the east (1952)', '乌尔都语为国语；东部要求孟加拉语（1952年）')],
      [('eth.bengali', None, None, 'Bengalis of East Pakistan, about 55%', '东巴基斯坦孟加拉人，约55%', 'probable', 'majority'), ('eth.punjabi', None, None, 'Punjabis, about a quarter; dominant in the army and administration', '旁遮普人，约四分之一；主导军队与行政', 'probable', 'major')])
if A3:
    PAK_G = [(PARL, None, 1958, 'Parliamentary republic under the 1956 constitution', '1956年宪法下之议会制共和国'), (MIL, 1958, 1971, 'Military rule of Ayub Khan (presidential constitution of 1962) and Yahya Khan', '阿尤布·汗（1962年总统制宪法）与叶海亚·汗之军事统治'),
             (PRESR, 1971, 1973, 'Presidential rule under the interim constitution', '临时宪法下之总统统治'), (PARL, 1973, 1977, 'Parliamentary republic under the 1973 constitution', '1973年宪法下之议会制共和国'),
             (MIL, 1977, 1988, 'Military rule of Zia-ul-Haq; martial law lifted 1985, Zia kept the army and the presidency (S175 D3 a)', '齐亚·哈克之军事统治；1985年解除军法管制，齐亚仍掌军与总统职（S175 D3 a）'),
             (PARL, 1988, 1999, 'Parliamentary republic with presidential dismissal powers', '总统有罢免权之议会制共和国'),
             (MIL, 1999, 2008, 'Rule of Pervez Musharraf, army chief until 2007 (S175 D3 a)', '佩尔韦兹·穆沙拉夫统治，任陆军参谋长至2007年（S175 D3 a）'), (PARL, 2008, None, 'Parliamentary republic (18th Amendment, 2010)', '议会制共和国（第十八修正案，2010年）')]
else:
    PAK_G = [(PARL, None, 1958, 'Parliamentary republic under the 1956 constitution', '1956年宪法下之议会制共和国'), (MIL, 1958, 1971, 'Military rule of Ayub Khan (presidential constitution of 1962) and Yahya Khan', '阿尤布·汗（1962年总统制宪法）与叶海亚·汗之军事统治'),
             (PRESR, 1971, 1973, 'Presidential rule under the interim constitution', '临时宪法下之总统统治'), (PARL, 1973, 1977, 'Parliamentary republic under the 1973 constitution', '1973年宪法下之议会制共和国'),
             (MIL, 1977, 1985, 'Martial law of Zia-ul-Haq', '齐亚·哈克之军法管制'), (PARL, 1985, 1999, 'Parliamentary republic with presidential dismissal powers (S175 D3 b)', '总统有罢免权之议会制共和国（S175 D3 b）'),
             (MIL, 1999, 2002, 'Military government of Pervez Musharraf', '佩尔韦兹·穆沙拉夫军政府'), (PARL, 2002, None, 'Parliamentary republic (under a military president to 2008; S175 D3 b)', '议会制共和国（2008年前总统为军人；S175 D3 b）')]
basic(PAK, PAK_G, [('place.karachi', None, 1959, 'Karachi', '卡拉奇'), ('place.rawalpindi', 1959, 1967, 'Rawalpindi, interim capital', '拉瓦尔品第，临时首都'), ('place.islamabad', 1967, None, 'Islamabad', '伊斯兰堡')],
      [(SUN, None, None, 'Islam the state religion (1973 constitution); Sunni majority', '伊斯兰教为国教（1973年宪法）；逊尼派占多数', 'probable', 'official')],
      [('lang.urdu', None, None, 'Urdu, the national language', '乌尔都语为国语'), ('lang.english', None, None, 'English, the official language', '英语为官方语言'), ('lang.bengali', None, 1971, 'Bengali a state language under the 1956 and 1962 constitutions', '孟加拉语依1956与1962年宪法为国家语言')],
      [('eth.bengali', None, 1971, 'Bengalis of East Pakistan, about 55%', '东巴基斯坦孟加拉人，约55%', 'probable', 'majority'), ('eth.punjabi', None, None, 'Punjabis, the largest people of West Pakistan (about 37% in 2023)', '旁遮普人，西巴基斯坦最大民族（2023年约37%）', 'probable', 'major'),
       ('eth.pashtun', 1971, None, 'Pashtuns, about 18%', '普什图人，约18%', 'probable', 'minor')])
if A3:
    BGD_G = [(PROV, None, 1972, 'Provisional government (Mujibnagar)', '临时政府（穆吉布纳加尔）'), (PARL, 1972, 1975, 'Parliamentary republic under the 1972 constitution', '1972年宪法下之议会制共和国'),
             (PARTY, 1975, 1975, 'One-party presidential state (BAKSAL), January–August 1975', '一党总统制国家（农工人民联盟），1975年1—8月'),
             (MIL, 1975, 1991, 'Military rule of Ziaur Rahman and Ershad, civilianised 1979–1982 and 1986–1990 (Britannica; S175 D3 a)', '齐亚·拉赫曼与艾尔沙德之军事统治，1979—1982与1986—1990年文官化（不列颠百科；S175 D3 a）'),
             (PARL, 1991, None, 'Parliamentary republic (12th Amendment, 1991), with caretaker and interim governments', '议会制共和国（第十二修正案，1991年），间有看守与临时政府')]
else:
    BGD_G = [(PROV, None, 1972, 'Provisional government (Mujibnagar)', '临时政府（穆吉布纳加尔）'), (PARL, 1972, 1975, 'Parliamentary republic under the 1972 constitution', '1972年宪法下之议会制共和国'),
             (PARTY, 1975, 1975, 'One-party presidential state (BAKSAL), January–August 1975', '一党总统制国家（农工人民联盟），1975年1—8月'), (MIL, 1975, 1979, 'Martial law', '军法管制'),
             (SEMI, 1979, 1982, 'Presidential system with a prime minister (S175 D3 b)', '设总理之总统制（S175 D3 b）'), (MIL, 1982, 1986, 'Martial law of Ershad', '艾尔沙德之军法管制'),
             (SEMI, 1986, 1991, 'Presidential system with a prime minister (S175 D3 b)', '设总理之总统制（S175 D3 b）'), (PARL, 1991, None, 'Parliamentary republic (12th Amendment, 1991)', '议会制共和国（第十二修正案，1991年）')]
basic(BGD, BGD_G, [('place.dhaka', None, None, 'Dhaka', '达卡')], [(SUN, None, None, 'Sunni Muslims about 90%; Islam the state religion from 1988', '逊尼派穆斯林约90%；1988年起伊斯兰教为国教', 'probable', 'predominant')],
      [('lang.bengali', None, None, 'Bengali, the state language', '孟加拉语为国语')], [('eth.bengali', None, None, 'Bengalis, about 98%', '孟加拉人，约98%', 'probable', 'predominant')])
basic(NPL, [(PARL, None, None, 'Federal parliamentary republic (interim constitution 2007, constitution of 2015)', '联邦议会制共和国（2007年临时宪法，2015年宪法）')],
      [('place.kathmandu', None, None, 'Kathmandu', '加德满都')], [(HIN, None, None, 'Hindus about 81% (2021 census); a secular state', '印度教徒约81%（2021年普查）；世俗国家', 'probable', 'predominant')],
      [('lang.nepali', None, None, 'Nepali, the official language', '尼泊尔语为官方语言')],
      [('eth.khasa', None, None, 'Khas Arya (Chhetri, Brahmin, Thakuri), about 31%; over 120 castes and peoples', '卡斯雅利安人（切特里、婆罗门、塔库里），约31%；逾120个种姓与民族', 'probable', 'major')])

# ------------------------------------------------------------------ 6. events (§4a)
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
        if any(o[0] == pid for o in out):
            continue
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'exact'); kw.setdefault('end_precision', 'exact')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, pid, role, mark):
    if not pid or not any(p['polity_id'] == pid for p in d.t['polities']):
        return
    s_, e_ = int(d.event(eid)['start']), int(d.event(eid)['end'] or d.event(eid)['start'])
    if _in(pid, s_, e_) and not any(x['event_id'] == eid and x['polity_id'] == pid for x in d.t['event_polities']):
        if mark and not _ok_mark(pid, mark, s_, e_):
            mark = ''
        d.link_event(eid, pid, role, mark, source=W)
E = lambda x: x
E(ev('Conversion of the Maldives to Islam', '马尔代夫改宗伊斯兰教', 'evt.conversion', 1153, 1153, [(MSU, 'party', 'phase' if A2 else 'start')],
     'King Dhovemi accepted Islam and took the name Sultan Muhammad al-Adil; Abu al-Barakat Yusuf al-Barbari is credited with the conversion (chronicle date; some copper plates give 1193).', '国王多韦米皈依伊斯兰教，取名苏丹穆罕默德·阿迪勒；改宗归功于阿布·巴拉卡特·优素福·巴尔巴里（编年年代；部分铜板作1193年）。', certainty='disputed'))
E(ev('Portuguese conquest of Malé', '葡萄牙征服马累', 'evt.invasion', 1558, 1558, [(PORT, 'party', ''), (MSU, 'affected', 'end' if A1 else 'phase')],
     'A Portuguese force under Andreas Andre killed Sultan Ali VI (19 May 1558) and held Malé for fifteen years in the name of the baptised Hassan IX (Britannica; LOC).', '安德烈亚斯·安德烈率葡萄牙军杀苏丹阿里六世（1558年5月19日），以受洗之哈桑九世之名据马累十五年（不列颠百科；美国国会图书馆）。', src=W + ';' + BRM, start_month=5, start_day=19))
E(ev('Expulsion of the Portuguese from the Maldives', '马尔代夫逐葡萄牙人', 'evt.revolt', 1573, 1573, [(MSU, 'party', 'start' if A1 else 'phase'), (PORT, 'affected', '')],
     'Muhammad Thakurufaanu and his brothers took Malé, killed Andiri Andirin and drove out the garrison; the day is kept as National Day (LOC).', '穆罕默德·塔库鲁法努兄弟取马累，杀安迪里·安迪林，逐走驻军；此日定为国庆（美国国会图书馆）。', src=W + ';' + LOCM))
E(ev('Malabar invasion of the Maldives (1752)', '马拉巴尔入侵马尔代夫（1752年）', 'evt.invasion', 1752, 1753, [(MSU, 'affected', 'phase')],
     'The Ali Raja of Cannanore seized Sultan Muhammad Imaduddin III and occupied Malé for 17 weeks until Hassan Manikufaan drove the Malabars out.', '坎努尔之阿里罗阇掳苏丹穆罕默德·伊马杜丁三世，占领马累十七周，至哈桑·马尼库凡逐走马拉巴尔人。'))
E(ev('Anglo-Maldivian protectorate agreement (1887)', '英马保护协定（1887年）', 'evt.treaty', 1887, 1887, [(MSU, 'affected', 'end'), (UK, 'party', '')],
     'Sultan Muhammad Mueenuddeen II signed an agreement with the Governor of Ceylon (16 December 1887): British control of foreign affairs, internal self-government kept.', '苏丹穆罕默德·穆因丁二世与锡兰总督签约（1887年12月16日）：英国掌外交，保留内政自治。', start_month=12, start_day=16))
E(ev('Independence of the Maldives', '马尔代夫独立', 'evt.independence', 1965, 1965, [(MSU, 'party', 'start'), (UK, 'party', '')],
     'Prime Minister Ibrahim Nasir and the British ambassador signed the agreement ending British responsibility for defence and external affairs (26 July 1965).', '伊卜拉欣·纳西尔总理与英国大使签署协定，终结英国对其防务与外交之责任（1965年7月26日）。', start_month=7, start_day=26))
E(ev('Proclamation of the Maldivian republic (1968)', '马尔代夫宣告共和（1968年）', 'evt.constitution', 1968, 1968, [(MSU, 'affected', 'end'), (MRE, 'party', 'start')],
     'After the referendum of March 1968 (81% for a republic) the republic was proclaimed on 11 November 1968, with Ibrahim Nasir as president.', '1968年3月公投（81%赞成共和）后，于1968年11月11日宣告共和，伊卜拉欣·纳西尔任总统。', start_month=11, start_day=11))
E(ev('1988 Maldives coup attempt', '1988年马尔代夫政变未遂', 'evt.coup', 1988, 1988, [(MRE, 'affected', ''), (IND, 'party', '')],
     'About 80 PLOTE mercenaries landed at Malé (3 November 1988); Indian paratroops and warships ended the attempt (Operation Cactus).', '约八十名泰米尔伊拉姆人民解放组织雇佣军登陆马累（1988年11月3日）；印度伞兵与军舰平息之（仙人掌行动）。', start_month=11, start_day=3))
E(ev('Constitution of the Maldives (2008)', '马尔代夫宪法（2008年）', 'evt.constitution', 2008, 2008, [(MRE, 'party', 'phase')],
     'The new constitution (August 2008) introduced multi-party presidential elections; Mohamed Nasheed defeated Gayoom in October.', '新宪法（2008年8月）实行多党总统选举；穆罕默德·纳希德于10月击败加尧姆。', start_month=8))
E(ev('2004 Indian Ocean tsunami in the Maldives', '2004年印度洋海啸（马尔代夫）', 'evt.natural_disaster', 2004, 2004, [(MRE, 'affected', '')],
     'The tsunami of 26 December 2004 flooded most islands, killing over 100 people and displacing a third of the population.', '2004年12月26日海啸淹没多数岛屿，逾百人罹难，三分之一人口流离。', start_month=12, start_day=26))
E(ev('Treaty of Punakha', '普那卡条约', 'evt.treaty', 1910, 1910, [(BHU, 'affected', 'end'), (UK, 'party', '')],
     'Bhutan agreed to be guided by British advice in its external relations, Britain not to interfere in its internal administration (8 January 1910).', '不丹同意对外关系受英国指导，英国不干涉其内政（1910年1月8日）。', start_month=1, start_day=8))
E(ev('Indo-Bhutan Treaty of 1949', '1949年印不条约', 'evt.treaty', 1949, 1949, [(DIN, 'party', '')],
     'India took over Britain\'s role: Bhutan to be guided by India\'s advice in external relations (article 2), signed at Darjeeling on 8 August 1949.', '印度接替英国之角色：不丹对外关系受印度指导（第2条），1949年8月8日签于大吉岭。', start_month=8, start_day=8))
E(ev('Admission of Bhutan to the United Nations', '不丹加入联合国', 'evt.independence', 1971, 1971, [(BHU, 'party', 'start')],
     'Bhutan became a member of the United Nations (21 September 1971) and began to conduct its own foreign relations.', '不丹加入联合国（1971年9月21日），开始自主外交。', start_month=9, start_day=21))
E(ev('Devolution of executive power in Bhutan', '不丹移交行政权', 'evt.reform', 1998, 1998, [(BHU, 'party', 'phase')],
     'King Jigme Singye Wangchuck devolved executive power to a Council of Ministers elected by the National Assembly, which could also vote no confidence in the king.', '国王吉美·辛格·旺楚克将行政权移交国民议会选出之大臣会议，议会亦可对国王投不信任票。'))
E(ev('Expulsion of the Lhotshampa', '驱逐洛昌巴人', 'evt.mass_atrocity', 1990, 1993, [(BHU, 'party', '')],
     'After the "One Nation, One People" policy and the census of 1988, about 100,000 Nepali-speaking Lhotshampa were expelled or fled to camps in Nepal.', '“一个国家，一个民族”政策与1988年人口普查后，约十万讲尼泊尔语之洛昌巴人被逐或逃往尼泊尔难民营。', certainty='probable'))
E(ev('Constitution of Bhutan (2008)', '不丹宪法（2008年）', 'evt.constitution', 2008, 2008, [(BHU, 'party', 'phase')],
     'The first constitution (18 July 2008) made Bhutan a democratic constitutional monarchy after the first general election (March 2008).', '首部宪法（2008年7月18日）在首次大选（2008年3月）后使不丹成为民主立宪君主国。', start_month=7, start_day=18))
E(ev('Independence and partition of India', '印度独立与分治', 'evt.partition', 1947, 1947, [(DIN, 'party', 'start'), (DPK, 'party', 'start'), (UK, 'party', '')],
     'The Indian Independence Act created the dominions of Pakistan (14 August) and India (15 August 1947); the partition was followed by migrations of some 15 million and mass violence.', '《印度独立法》创建巴基斯坦（8月14日）与印度（1947年8月15日）两自治领；分治后约一千五百万人迁徙，暴力横行。', start_month=8, start_day=15))
E(ev('Indo-Pakistani war of 1947–1948', '1947—1948年印巴战争', 'evt.war', 1947, 1948, [(DIN, 'party', ''), (DPK, 'party', '')],
     'War over Jammu and Kashmir after the maharaja acceded to India; the UN ceasefire (1 January 1949) left India two-thirds of the state.', '土邦王公加入印度后为查谟和克什米尔而战；联合国停火（1949年1月1日）后印度据有三分之二。'))
E(ev('Annexation of Hyderabad', '吞并海德拉巴', 'evt.annexation', 1948, 1948, [(DIN, 'party', '')],
     'The Indian army\'s "police action" (Operation Polo, 13–18 September 1948) ended the Nizam\'s rule and his standstill agreement.', '印度军队之“警察行动”（北极行动，1948年9月13—18日）终结尼扎姆之统治及其维持现状协定。', start_month=9, start_day=13))
E(ev('Constitution of India', '印度宪法', 'evt.constitution', 1950, 1950, [(DIN, 'affected', 'end'), (IND, 'party', 'start')],
     'The constitution came into force on 26 January 1950, making India a republic.', '宪法于1950年1月26日生效，印度成为共和国。', start_month=1, start_day=26))
E(ev('Death of Jawaharlal Nehru', '尼赫鲁去世', 'evt.succession', 1964, 1964, [(IND, 'affected', 'phase')],
     'Nehru died in office (27 May 1964); Lal Bahadur Shastri succeeded him as prime minister.', '尼赫鲁在任内去世（1964年5月27日）；拉尔·巴哈杜尔·夏斯特里继任总理。', start_month=5, start_day=27))
E(ev('Annexation of Goa', '吞并果阿', 'evt.annexation', 1961, 1961, [(IND, 'party', ''), (PORTR, 'affected', '')],
     'Indian forces took Goa, Daman and Diu from Portugal (Operation Vijay, 18–19 December 1961).', '印度军队自葡萄牙取果阿、达曼与第乌（胜利行动，1961年12月18—19日）。', start_month=12, start_day=18))
lk('E00780', IND, 'party', '')
E(ev('Indo-Pakistani war of 1965', '1965年印巴战争', 'evt.war', 1965, 1965, [(IND, 'party', ''), (PAK, 'party', '')],
     'War over Kashmir (August–September 1965), ended by a UN ceasefire and the Tashkent Declaration (January 1966).', '为克什米尔而战（1965年8—9月），以联合国停火与《塔什干宣言》（1966年1月）结束。'))
E(ev('Bangladesh Liberation War', '孟加拉国解放战争', 'evt.war', 1971, 1971, [(BGD, 'party', 'start'), (PAK, 'party', 'phase'), (IND, 'party', '')],
     'From the army crackdown in East Pakistan (25 March) to the Pakistani surrender at Dhaka (16 December 1971), with India at war from 3 December.', '自东巴基斯坦军队镇压（3月25日）至巴基斯坦军于达卡投降（1971年12月16日），印度自12月3日参战。', start_month=3, start_day=25))
E(ev('Simla Agreement', '西姆拉协定', 'evt.treaty', 1972, 1972, [(IND, 'party', ''), (PAK, 'party', '')],
     'Indira Gandhi and Zulfikar Ali Bhutto agreed to settle disputes bilaterally and turned the Kashmir ceasefire line into the Line of Control (2 July 1972).', '英迪拉·甘地与佐勒菲卡尔·阿里·布托同意以双边方式解决争端，克什米尔停火线改为实际控制线（1972年7月2日）。', start_month=7, start_day=2))
E(ev('The Emergency in India', '印度紧急状态', 'evt.reform', 1975, 1977, [(IND, 'party', '')],
     'Indira Gandhi\'s government ruled by decree, suspending elections and civil liberties (25 June 1975 – 21 March 1977).', '英迪拉·甘地政府以法令统治，中止选举与公民自由（1975年6月25日—1977年3月21日）。', start_month=6, start_day=25))
E(ev('1977 Indian general election', '1977年印度大选', 'evt.election', 1977, 1977, [(IND, 'party', 'phase')],
     'The Janata Party defeated Congress after the Emergency; Morarji Desai became prime minister.', '紧急状态后人民党击败国大党；莫拉尔吉·德赛任总理。'))
E(ev('Assassination of Indira Gandhi', '英迪拉·甘地遇刺', 'evt.assassination', 1984, 1984, [(IND, 'affected', '')],
     'Indira Gandhi was killed by her Sikh bodyguards (31 October 1984) after Operation Blue Star at the Golden Temple; anti-Sikh riots followed.', '金庙“蓝星行动”后英迪拉·甘地为其锡克教卫士所杀（1984年10月31日）；随后发生反锡克教徒骚乱。', start_month=10, start_day=31))
E(ev('Economic liberalisation in India', '印度经济自由化', 'evt.reform', 1991, 1991, [(IND, 'party', 'phase')],
     'After the balance-of-payments crisis, Narasimha Rao\'s government and finance minister Manmohan Singh ended the licence raj and opened the economy.', '国际收支危机后，纳拉辛哈·拉奥政府与财政部长曼莫汉·辛格废除许可证制度，开放经济。'))
E(ev('Kargil War', '卡吉尔战争', 'evt.war', 1999, 1999, [(IND, 'party', ''), (PAK, 'party', '')],
     'India drove Pakistani troops and militants from the heights of Kargil (May–July 1999).', '印度将巴基斯坦军队与武装分子逐出卡吉尔高地（1999年5—7月）。'))
E(ev('2014 Indian general election', '2014年印度大选', 'evt.election', 2014, 2014, [(IND, 'party', 'phase')],
     'The BJP won a majority alone; Narendra Modi became prime minister (26 May 2014).', '印度人民党单独过半；纳伦德拉·莫迪任总理（2014年5月26日）。', start_month=5, start_day=26))
E(ev('Constitution of Pakistan (1956)', '巴基斯坦宪法（1956年）', 'evt.constitution', 1956, 1956, [(DPK, 'affected', 'end'), (PAK, 'party', 'start')],
     'The first constitution made Pakistan an Islamic republic (23 March 1956), with Iskander Mirza as president.', '首部宪法使巴基斯坦成为伊斯兰共和国（1956年3月23日），伊斯坎德尔·米尔扎任总统。', start_month=3, start_day=23))
E(ev('1958 Pakistani military coup', '1958年巴基斯坦军事政变', 'evt.coup', 1958, 1958, [(PAK, 'party', 'phase')],
     'President Mirza abrogated the constitution and declared martial law (7 October 1958); Ayub Khan deposed him three weeks later.', '米尔扎总统废除宪法、宣布军法管制（1958年10月7日）；三周后阿尤布·汗将其推翻。', start_month=10, start_day=7))
E(ev('Constitution of Pakistan (1973)', '巴基斯坦宪法（1973年）', 'evt.constitution', 1973, 1973, [(PAK, 'party', 'phase')],
     'The parliamentary constitution came into force on 14 August 1973; Zulfikar Ali Bhutto became prime minister.', '议会制宪法于1973年8月14日生效；佐勒菲卡尔·阿里·布托任总理。', start_month=8, start_day=14))
E(ev('1977 Pakistani military coup', '1977年巴基斯坦军事政变', 'evt.coup', 1977, 1977, [(PAK, 'party', 'phase')],
     'General Zia-ul-Haq overthrew Bhutto (5 July 1977, Operation Fair Play) and imposed martial law; Bhutto was hanged in 1979.', '齐亚·哈克将军推翻布托（1977年7月5日，公平竞赛行动）并实行军法管制；布托于1979年被处绞刑。', start_month=7, start_day=5))
E(ev('Death of Zia-ul-Haq', '齐亚·哈克之死', 'evt.succession', 1988, 1988, [(PAK, 'affected', 'phase')],
     'Zia-ul-Haq died when his aircraft crashed near Bahawalpur (17 August 1988); elections in November brought Benazir Bhutto to power.', '齐亚·哈克座机于巴哈瓦尔布尔附近坠毁身亡（1988年8月17日）；11月选举贝娜齐尔·布托上台。', start_month=8, start_day=17))
E(ev('1999 Pakistani military coup', '1999年巴基斯坦军事政变', 'evt.coup', 1999, 1999, [(PAK, 'party', 'phase')],
     'General Pervez Musharraf overthrew Nawaz Sharif (12 October 1999) and became chief executive.', '佩尔韦兹·穆沙拉夫将军推翻纳瓦兹·谢里夫（1999年10月12日），出任首席执行官。', start_month=10, start_day=12))
if not A3:
    E(ev('1985 Pakistani general election', '1985年巴基斯坦大选', 'evt.election', 1985, 1985, [(PAK, 'party', 'phase')], 'Non-party elections (February 1985); Muhammad Khan Junejo became prime minister and martial law was lifted (30 December 1985).', '无党派选举（1985年2月）；穆罕默德·汗·朱内乔任总理，军法管制于1985年12月30日解除。'))
    E(ev('2002 Pakistani general election', '2002年巴基斯坦大选', 'evt.election', 2002, 2002, [(PAK, 'party', 'phase')], 'Elections under Musharraf (October 2002); Zafarullah Khan Jamali became prime minister.', '穆沙拉夫治下之选举（2002年10月）；扎法鲁拉·汗·贾马利任总理。'))
    E(ev('1979 Bangladeshi general election', '1979年孟加拉国大选', 'evt.election', 1979, 1979, [(BGD, 'party', 'phase')], 'The BNP won the election of 18 February 1979; martial law was lifted later that year.', '民族主义党赢得1979年2月18日选举；同年稍后解除军法管制。'))
    E(ev('1986 Bangladeshi elections', '1986年孟加拉国选举', 'evt.election', 1986, 1986, [(BGD, 'party', 'phase')], 'Parliamentary (May) and presidential (October) elections under Ershad; martial law lifted (10 November 1986).', '艾尔沙德治下之议会（5月）与总统（10月）选举；解除军法管制（1986年11月10日）。'))
E(ev('2005 Kashmir earthquake', '2005年克什米尔地震', 'evt.natural_disaster', 2005, 2005, [(PAK, 'affected', ''), (IND, 'affected', '')],
     'The earthquake of 8 October 2005 killed some 86,000 people, most in Pakistani-administered Kashmir.', '2005年10月8日地震约八万六千人罹难，多在巴控克什米尔。', start_month=10, start_day=8))
E(ev('2008 Pakistani general election', '2008年巴基斯坦大选', 'evt.election', 2008, 2008, [(PAK, 'party', 'phase')],
     'The PPP won the election of 18 February 2008; Musharraf resigned the presidency in August.', '人民党赢得2008年2月18日选举；穆沙拉夫于8月辞去总统职。', start_month=2, start_day=18))
E(ev('2022 Pakistan floods', '2022年巴基斯坦洪灾', 'evt.natural_disaster', 2022, 2022, [(PAK, 'affected', '')],
     'Monsoon floods covered a third of the country and affected some 33 million people (June–October 2022).', '季风洪水淹没全国三分之一，波及约三千三百万人（2022年6—10月）。'))
E(ev('Proclamation of Bangladeshi independence', '孟加拉国独立宣言', 'evt.independence', 1971, 1971, [(BGD, 'party', 'start'), (PAK, 'affected', '')],
     'Independence was declared on 26 March 1971 and proclaimed by the elected representatives at Mujibnagar (10 April 1971), where the provisional government was sworn in (17 April).', '1971年3月26日宣布独立，民选代表于穆吉布纳加尔宣告（1971年4月10日），临时政府于4月17日宣誓就职。', start_month=3, start_day=26))
E(ev('Bangladesh famine of 1974', '1974年孟加拉国饥荒', 'evt.famine', 1974, 1974, [(BGD, 'affected', '')],
     'Floods and rice shortages caused a famine that killed tens of thousands (official 27,000; other estimates far higher).', '洪水与稻米短缺引发饥荒，死亡数万（官方二万七千；他估远高于此）。', certainty='disputed'))
E(ev('Assassination of Sheikh Mujibur Rahman', '谢赫·穆吉布尔·拉赫曼遇刺', 'evt.coup', 1975, 1975, [(BGD, 'party', 'phase')],
     'Army officers killed Mujib and most of his family (15 August 1975); Khondaker Mostaq Ahmad declared martial law.', '军官杀害穆吉布及其大部分家人（1975年8月15日）；肯达卡尔·穆什塔克·艾哈迈德宣布军法管制。', start_month=8, start_day=15))
E(ev('1982 Bangladeshi coup', '1982年孟加拉国政变', 'evt.coup', 1982, 1982, [(BGD, 'party', 'phase')],
     'General Ershad ejected President Sattar and became chief martial law administrator (24 March 1982; Britannica).', '艾尔沙德将军驱逐萨塔尔总统，出任军法管制首席执行官（1982年3月24日；不列颠百科）。', src=W + ';' + BRB, start_month=3, start_day=24))
E(ev('1990 Bangladesh mass uprising', '1990年孟加拉国群众起义', 'evt.revolution', 1990, 1990, [(BGD, 'party', '')],
     'Mass protests forced Ershad to resign (6 December 1990); a caretaker government held the election of February 1991.', '大规模抗议迫使艾尔沙德辞职（1990年12月6日）；看守政府举行1991年2月选举。', start_month=12, start_day=6))
E(ev('Twelfth Amendment to the Constitution of Bangladesh', '孟加拉国宪法第十二修正案', 'evt.constitution', 1991, 1991, [(BGD, 'party', 'phase')],
     'The amendment restored the parliamentary system, confirmed by referendum (September 1991).', '修正案恢复议会制，经公投确认（1991年9月）。', start_month=9))
E(ev('1991 Bangladesh cyclone', '1991年孟加拉国飓风', 'evt.natural_disaster', 1991, 1991, [(BGD, 'affected', '')],
     'The cyclone of 29 April 1991 struck Chittagong and killed some 138,000 people.', '1991年4月29日飓风袭击吉大港，约十三万八千人罹难。', start_month=4, start_day=29))
E(ev('2008 Bangladeshi general election', '2008年孟加拉国大选', 'evt.election', 2008, 2009, [(BGD, 'party', 'phase')],
     'The Awami League won the election of 29 December 2008 held by the army-backed caretaker government; Sheikh Hasina took office in January 2009.', '人民联盟赢得军方支持之看守政府于2008年12月29日举行之选举；谢赫·哈西娜于2009年1月就职。', start_month=12, start_day=29))
E(ev('July Revolution (Bangladesh)', '七月革命（孟加拉国）', 'evt.revolution', 2024, 2024, [(BGD, 'party', 'phase')],
     'Student-led protests against job quotas grew into an uprising; Sheikh Hasina fled to India (5 August 2024) and Muhammad Yunus formed an interim government.', '学生主导之反配额抗议演变为起义；谢赫·哈西娜逃往印度（2024年8月5日），穆罕默德·尤努斯组建临时政府。', start_month=8, start_day=5))
E(ev('2026 Bangladeshi general election', '2026年孟加拉国大选', 'evt.election', 2026, 2026, [(BGD, 'party', '')],
     'The BNP won a two-thirds majority in the election of 12 February 2026; Tarique Rahman became prime minister (17 February).', '民族主义党在2026年2月12日选举中获三分之二多数；塔里克·拉赫曼任总理（2月17日）。', start_month=2, start_day=12))
lk('E02300', NPL, 'party', 'start')
E(ev('Constitution of Nepal (2015)', '尼泊尔宪法（2015年）', 'evt.constitution', 2015, 2015, [(NPL, 'party', 'phase')],
     'The second constituent assembly promulgated the federal constitution (20 September 2015), followed by Madhesi protests and an Indian border blockade.', '第二届制宪会议颁布联邦宪法（2015年9月20日），随后马德西人抗议，印度边境封锁。', start_month=9, start_day=20))
E(ev('April 2015 Nepal earthquake', '2015年4月尼泊尔地震', 'evt.natural_disaster', 2015, 2015, [(NPL, 'affected', '')],
     'The Gorkha earthquake (25 April 2015) killed nearly 9,000 people.', '廓尔喀地震（2015年4月25日）近九千人罹难。', start_month=4, start_day=25))
E(ev('2025 Nepalese Gen Z protests', '2025年尼泊尔“Z世代”抗议', 'evt.revolution', 2025, 2025, [(NPL, 'party', '')],
     'Youth-led protests against corruption and a social media ban (8–12 September 2025) left 76 dead and toppled K. P. Sharma Oli; Sushila Karki became interim prime minister.', '青年主导之反腐败与反社交媒体禁令抗议（2025年9月8—12日）致76人死亡，推翻奥利；苏希拉·卡尔基任临时总理。', start_month=9, start_day=8))
E(ev('2026 Nepalese general election', '2026年尼泊尔大选', 'evt.election', 2026, 2026, [(NPL, 'party', '')],
     'The Rastriya Swatantra Party won 182 of 275 seats (5 March 2026); Balendra Shah became prime minister (27 March).', '国家独立党赢得275席中之182席（2026年3月5日）；巴伦德拉·沙阿任总理（3月27日）。', start_month=3, start_day=5))

# ------------------------------------------------------------------ 7. records (exclusions.csv)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='', end_precision='', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Free Dadra and Nagar Haveli', '自由达德拉-纳加尔哈维利', 1954, 1961, 'i2_t1', IND,
   'Held by pro-India volunteers after the Portuguese were driven out (July–August 1954) and run by a Varishta Panchayat with Indian civil servants, under the Indian flag and anthem; it sought no recognition and acceded to India (11 August 1961). It never conducted foreign relations of its own (C196 test; I2 T1).',
   '亲印志愿者逐走葡萄牙人（1954年7—8月）后据有，由最高潘查亚特与印度公务员管理，用印度国旗与国歌；未求承认，1961年8月11日并入印度。从未自主外交（C196测试；I2 T1）。')
for nm_en, nm_zh, s, e, rel, en, zh in [
        ('Federal Government of Nagaland', '那加兰联邦政府', 1956, 1975, IND, 'The government proclaimed by the Naga National Council (1956) with an underground army; it never held a defined territory against the Indian army, and the Shillong Accord (1975) ended its first phase (C198; R6 a, I3).', '那加民族委员会宣告之政府（1956年）及其地下军队；从未在印度军队面前据有确定领土，《西隆协定》（1975年）终结其第一阶段（C198；R6 a，I3）。'),
        ('Mizo National Front\'s declaration of independence', '米佐民族阵线独立宣言', 1966, 1986, IND, 'The MNF declared Mizoram independent (1 March 1966) and briefly held Aizawl; the Indian army retook it within days and the Mizo Accord (1986) ended the insurgency (C198; R6 a, I3).', '米佐民族阵线宣布米佐拉姆独立（1966年3月1日）并短暂据艾藻尔；印度军队数日内收复，《米佐协定》（1986年）结束叛乱（C198；R6 a，I3）。'),
        ('Khalistan', '卡利斯坦', 1986, 1995, IND, 'Independence proclaimed by militants at the Golden Temple (29 April 1986) without control of territory; the insurgency in Punjab was suppressed by 1995 (C198; R6 a, I3).', '武装分子于金庙宣布独立（1986年4月29日），无领土控制；旁遮普叛乱至1995年被镇压（C198；R6 a，I3）。'),
        ('Maoist people\'s governments in Nepal', '尼泊尔毛派人民政府', 1996, 2006, KNEP, 'Local "people\'s governments" in the Maoist-held countryside during the civil war, without a proclaimed state; dissolved under the Comprehensive Peace Accord (2006) (C198; R6 a, I3).', '内战期间毛派控制之乡村之地方“人民政府”，未宣告建国；依《全面和平协定》（2006年）解散（C198；R6 a，I3）。'),
        ('Gorkhaland movement', '廓尔喀兰运动', 1986, 2017, IND, 'Agitations for a Gorkha state within India (1986–1988, 2007–2017), settled by autonomous councils; no state was proclaimed (C198; R6 a, I3).', '要求在印度境内建廓尔喀兰邦之运动（1986—1988、2007—2017年），以自治委员会解决；未宣告建国（C198；R6 a，I3）。')]:
    XC(nm_en, nm_zh, s, e, 'i3', rel, en, zh)

# ------------------------------------------------------------------ 8. relations
d.add_relation(DIN, IND, 'succeeded_by', start='1950', certainty='certain', source=W, note_en='The republican constitution', note_zh='共和宪法')
d.add_relation(DPK, PAK, 'succeeded_by', start='1956', certainty='certain', source=W, note_en='The constitution of 1956', note_zh='1956年宪法')
d.add_relation(BGD, PAK, 'split_from', start='1971', certainty='certain', source=W, note_en='The secession of East Pakistan', note_zh='东巴基斯坦分离')
if not any(r['from_id'] == KNEP and r['to_id'] == NPL for r in d.t['relations']):
    d.add_relation(KNEP, NPL, 'succeeded_by', start='2008', certainty='certain', source=W, note_en='The abolition of the monarchy', note_zh='废除君主制')
if not any(r['from_id'] == DRUK and r['to_id'] == BHU for r in d.t['relations']):
    d.add_relation(DRUK, BHU, 'succeeded_by', start='1907', certainty='certain', source=W, note_en='The election of the hereditary king', note_zh='推举世袭国王')

# ------------------------------------------------------------------ 9. flags (§7c, strict; see notes/scripts/s175_flag_check.py)
d.add_flag(MSU, start=1965, end=1968, commons_file='Flag of Maldives.svg', evidence='official', source=W, name_en='Flag of the Maldives', name_zh='马尔代夫国旗', certainty='probable',
           note_en='Adopted on 25 July 1965, when the black and white hoist was removed at independence (enwiki "Flag of the Maldives"). The earlier red flags are not dated.', note_zh='1965年7月25日独立时去掉黑白旗杆条而定（英文维基“马尔代夫国旗”）。更早之红旗无确切年代。')
d.add_flag(MRE, start=1968, commons_file='Flag of Maldives.svg', evidence='official', source=W, name_en='Flag of the Maldives', name_zh='马尔代夫国旗', certainty='certain', note_en='Kept by the republic (enwiki).', note_zh='共和国沿用（英文维基）。')
d.add_flag(BHU, start=1971, commons_file='Flag of Bhutan.svg', evidence='official', source=W, name_en='Flag of Bhutan', name_zh='不丹国旗', certainty='probable',
           note_en='The dragon flag in the form fixed by the 1969 redesign under Jigme Dorji Wangchuck (enwiki "Flag of Bhutan"); the earlier versions of 1949 and 1956 fall in the dependency gap.', note_zh='吉美·多吉·旺楚克时1969年定型之龙旗（英文维基“不丹国旗”）；1949与1956年之早期样式在依附中断期内。')
d.add_flag(DIN, start=1947, end=1950, commons_file='Flag of India.svg', evidence='official', source=W, name_en='Flag of India', name_zh='印度国旗', certainty='certain', note_en='Adopted by the Constituent Assembly on 22 July 1947 (enwiki "Flag of India").', note_zh='1947年7月22日制宪会议通过（英文维基“印度国旗”）。')
d.add_flag(IND, start=1950, commons_file='Flag of India.svg', evidence='official', source=W, name_en='Flag of India', name_zh='印度国旗', certainty='certain', note_en='Kept by the republic.', note_zh='共和国沿用。')
d.add_flag(DPK, start=1947, end=1956, commons_file='Flag of Pakistan.svg', evidence='official', source=W, name_en='Flag of Pakistan', name_zh='巴基斯坦国旗', certainty='certain', note_en='Adopted by the Constituent Assembly on 11 August 1947 (enwiki "Flag of Pakistan").', note_zh='1947年8月11日制宪会议通过（英文维基“巴基斯坦国旗”）。')
d.add_flag(PAK, start=1956, commons_file='Flag of Pakistan.svg', evidence='official', source=W, name_en='Flag of Pakistan', name_zh='巴基斯坦国旗', certainty='certain', note_en='Kept by the Islamic Republic.', note_zh='伊斯兰共和国沿用。')
d.add_flag(BGD, start=1971, end=1972, commons_file='Flag of Bangladesh (1971).svg', evidence='official', source=W, name_en='Flag of Bangladesh (1971)', name_zh='孟加拉国国旗（1971年）', certainty='probable', note_en='The war flag with a yellow map of the country in the red disc (enwiki "Flag of Bangladesh").', note_zh='红圆中有黄色国土地图之战时国旗（英文维基“孟加拉国国旗”）。')
d.add_flag(BGD, start=1972, commons_file='Flag of Bangladesh.svg', evidence='official', source=W, name_en='Flag of Bangladesh', name_zh='孟加拉国国旗', certainty='certain', note_en='Adopted on 17 January 1972 without the map (enwiki).', note_zh='1972年1月17日去掉地图后采用（英文维基）。')
d.add_flag(NPL, start=2008, commons_file='Flag of Nepal.svg', evidence='official', source=W, name_en='Flag of Nepal', name_zh='尼泊尔国旗', certainty='certain', note_en='The double-pennon flag of the 1962 constitution, kept by the republic (enwiki "Flag of Nepal").', note_zh='1962年宪法所定双三角旗，共和国沿用（英文维基“尼泊尔国旗”）。')

# ------------------------------------------------------------------ 10. administrations (W10)
ADM = [('Maldive Islands (British protectorate)', '马尔代夫群岛（英国保护国）', 'protectorate', 1887, 1965, UK, MSU, 'MDV', 'certain', W + ';' + EBM,
        'From the agreement of 16 December 1887: British control of foreign affairs through the Governor of Ceylon, internal self-government kept (the elective sultanate from 1932, the first republic 1953–1954), until independence (26 July 1965) (S175).',
        '自1887年12月16日协定起：英国经锡兰总督掌外交，内政自治（1932年起苏丹由选举产生，1953—1954年第一共和国），至独立（1965年7月26日）止（S175）。'),
       ('Bhutan under British guidance', '英国指导下之不丹', 'protectorate', 1910, 1947, UK, BHU, 'BTN', 'certain', W,
        'From the Treaty of Punakha (1910): external relations under British advice, internal administration left to the Wangchuck kings, until India\'s independence (1947) (S175).',
        '自《普那卡条约》（1910年）起：对外关系受英国指导，内政由旺楚克诸王自理，至印度独立（1947年）止（S175）。'),
       ('Bhutan under Indian guidance', '印度指导下之不丹', 'protectorate', 1947, 1971, DIN + ';' + IND, BHU, 'BTN', 'probable', W,
        'India took over Britain\'s role (formally by article 2 of the Indo-Bhutan Treaty, 8 August 1949), until Bhutan joined the United Nations (1971) (S175).',
        '印度接替英国之角色（1949年8月8日《印不条约》第2条正式规定），至不丹加入联合国（1971年）止（S175）。'),
       ('Portuguese India', '葡属印度', 'colony', 1510, 1961, PORT + ';' + PORTR, '', 'IND', 'certain', W,
        'The Estado da Índia on the Indian coast: Goa from 1510, Daman and Diu from 1535–1559, Dadra and Nagar Haveli from 1779, until Dadra and Nagar Haveli were lost (1954) and India took the rest (December 1961) (C180; S175).',
        '印度沿海之葡属印度：1510年起之果阿，1535—1559年起之第乌与达曼，1779年起之达德拉和纳加尔哈维利；至达德拉和纳加尔哈维利失去（1954年）与印度取其余（1961年12月）止（C180；S175）。'),
       ('French India', '法属印度', 'colony', 1674, 1954, FRANCE, '', 'IND', 'certain', W + ';' + CLIO,
        'The French establishments of Pondicherry (from 1674), Chandernagore, Karaikal, Mahé and Yanam, held through British occupations in the eighteenth century and the Napoleonic wars, until Chandernagore (1950) and the de facto transfer of the rest to India (1 November 1954; de jure 1962) (C180; S175).',
        '法国于本地治里（1674年起）、金德讷格尔、加里加尔、马埃与亚南之商埠，历经18世纪与拿破仑战争时期英国之占领，至金德讷格尔（1950年）及其余事实上移交印度（1954年11月1日；法律上1962年）止（C180；S175）。'),
       ('Danish India', '丹麦属印度', 'colony', 1620, 1845, DEN, '', 'IND', 'certain', W + ';' + CLIO,
        'Tranquebar (from 1620), Serampore (from 1755) and smaller Danish posts, sold to Britain in 1845 (C180; S175).', '特兰奎巴尔（1620年起）、塞兰坡（1755年起）及较小之丹麦商站，1845年售予英国（C180；S175）。'),
       ('Dutch Coromandel and Dutch Bengal', '荷属科罗曼德尔与荷属孟加拉', 'colony', 1610, 1825, DUTCH + ';' + BATAV + ';' + NETH, '', 'IND;BGD', 'probable', W,
        'The Dutch East India Company\'s factories at Pulicat (1610), Negapatnam, Chinsurah and elsewhere, returned after the Napoleonic wars and ceded to Britain under the Anglo-Dutch Treaty of 1824 (1825) (C180; S175).',
        '荷兰东印度公司于布利卡特（1610年）、讷格伯蒂讷姆、钦苏拉等地之商馆，拿破仑战争后归还，依1824年《英荷条约》割予英国（1825年）（C180；S175）。'),
       ('Free Dadra and Nagar Haveli', '自由达德拉-纳加尔哈维利', 'client_state', 1954, 1961, IND, '', 'IND', 'probable', W,
        'Run by a Varishta Panchayat with Indian civil servants from the expulsion of the Portuguese (1954) until accession to India (11 August 1961); recorded i2_t1 (C196; S175).',
        '自逐葡萄牙人（1954年）起由最高潘查亚特与印度公务员管理，至并入印度（1961年8月11日）止；记录为i2_t1（C196；S175）。')]
if A1:
    ADM.insert(0, ('Portuguese occupation of the Maldives', '葡萄牙占领马尔代夫', 'military_occupation', 1558, 1573, PORT, MSU, 'MDV', 'certain', W + ';' + BRM + ';' + LOCM,
                   'Malé held by a Portuguese garrison under Andreas Andre (Andiri Andirin), administered from Goa in the name of the baptised Hassan IX, until the revolt of Muhammad Thakurufaanu (1573) (S175 D1 a).',
                   '马累由安德烈亚斯·安德烈（安迪里·安迪林）所率葡萄牙驻军据守，以受洗之哈桑九世之名自果阿管理，至穆罕默德·塔库鲁法努起义（1573年）止（S175 D1 a）。'))
for name_en, name_zh, typ, s, e, adm, native, cc, cert, src, note_en, note_zh in ADM:
    kw = dict(native_polity_id=native) if native else {}
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes=cc, certainty=cert,
                         source=src, note_en=note_en, note_zh=note_zh, **kw)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
CW = [(DIN, 'Republic of India', 'part', 'Q668', 'Snapshots 1947–2024 (2.82–3.18 million km²); this polity 1947–1950', '快照1947—2024年（282万—318万平方公里）；本政权1947—1950年'),
      (IND, 'Republic of India', 'part', 'Q668', 'Snapshots 1947–2024; this polity from 1950', '快照1947—2024年；本政权1950年起'),
      (DPK, 'Islamic Republic of Pakistan', 'part', 'Q843', 'Snapshots 1947–2024 (938 thousand km² with East Pakistan in 1947, 876 thousand from 1972); this polity 1947–1956', '快照1947—2024年（1947年含东巴基斯坦93.8万平方公里，1972年起87.6万）；本政权1947—1956年'),
      (PAK, 'Islamic Republic of Pakistan', 'part', 'Q843', 'Snapshots 1947–2024; this polity from 1956', '快照1947—2024年；本政权1956年起'),
      (BGD, 'People\'s Republic of Bangladesh', 'same', 'Q902', 'Snapshots 1973–2024 (144.8 thousand km²); this polity from 1971 (date_check)', '快照1973—2024年（14.48万平方公里）；本政权1971年起（date_check）'),
      (NPL, 'Nepal', 'part', 'Q837', 'Snapshots 1775–2024; this polity from 2008 (the kingdom before, P00892)', '快照1775—2024年；本政权2008年起（此前为王国，P00892）'),
      (BHU, 'Kingdom of Bhutan', 'part', 'Q917', 'Snapshots 1636–2024 (40–42 thousand km²); this polity 1907–1910 and from 1971', '快照1636—2024年（4万—4.2万平方公里）；本政权1907—1910年及1971年起')]
for pid, name, rel, qid, en, zh in CW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=en, note_zh=zh, source=CLIO)

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #26 Republic of Ghana (typical current state), #6 Western Qin (typical small state); no S grade
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=W, rated_on=DATE, **f)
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
