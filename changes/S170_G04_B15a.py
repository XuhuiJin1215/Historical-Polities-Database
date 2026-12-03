"""S170 — S3-G04-B15a: Nepal, Sikkim and Bhutan, 1482–2008. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S170-G04-B15a.md. Template: changes/S169_G04_B14b.py. South Asia Rules R1–R7 a (standards v1.49).

B15 was measured at about 15 polities, 53 phases and 305 ruler rows (over W1) and split by Xuhui (W6, 2026-11-16): B15a (this
script) takes the eastern Himalaya, B15b (next) the western (Katyuri, Garhwal, Kumaon, Kangra, Jammu, Ladakh).

Batch: the Kingdoms of Kantipur (P01386), Bhaktapur (P01387) and Lalitpur (P01388), the Gorkha–Nepal kingdom (P00892), Bhutan
under the Zhabdrungs and Druk Desis (P00821) and the Kingdom of Sikkim (P00836); adds from the S151 screening (R3 a, F3): Jumla
(C140), Palpa (C141), Makwanpur (C142); test: Doti (C139); records: Lamjung, Lo (C144), Vijayapur, the other Baise and Chaubisi
kingdoms (C143), Limbuwan (C145), the Simhas of Patan and Banepa; administrations (W10).

Switches (recommendation first; see the report):
  D1 Sikkim, end: 'a' 1861 (the Treaty of Tumlong: the British may intervene in the internal affairs; a de facto protectorate;
     the legacy end) | 'b' 1817 (the Treaty of Titalia: disputes with neighbours referred to the Company's arbitration; Risley's
     Gazetteer (1894): "British India has assumed the position of Lord's paramount of Sikkim").
  D2 Doti: 'a' recorded as `filter` (R3 a, F3: no tributary hill state or rule well beyond its valley is dated in the sources
     read) | 'b' added, c. 1391–1790 (the Raikas ruled the land between the Karnali and the Ramganga after the Khasa break-up).

Run from the repo root:  python changes/S170_G04_B15a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2')
SW = {k: os.environ.get(f'S170_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S170')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
KAN, BHK, LAL, NEP, BHU, SIK = 'P01386', 'P01387', 'P01388', 'P00892', 'P00821', 'P00836'
LEGACY = [KAN, BHK, LAL, NEP, BHU, SIK]
MALLA, KHASA, QING, TSANG, KHOSHUT, UK, DOM, IND, MUGHAL, FDRN, KBHU = ('P00556', 'P00479', 'P00831', 'P00803', 'P00835', 'P00859',
                                                                     'P01122', 'P01142', 'P00782', 'P01352', 'P01054')
TAG = ('S3-G04-B15a (S170): ', 'S3-G04-B15a（S170）：')
EX = dict(start_precision='exact', end_precision='exact')
EBH = 'eb1911_himalaya'
HAM = 'hamilton_nepal'
LOCB = 'loc_bhutan'
LOCM = 'loc_nepal_malla'
WSN = 'worldstatesmen_nepal'
CLIO = 'cliopatria'
SIK_E = 1861 if A1 else 1817

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
d.add_source(EBH, 'Encyclopaedia Britannica, 11th ed. (1911), "Nepal", "Sikkim", "Bhutan", "Gurkha" (read at en.wikisource)', EB + 'Nepal', DATE,
             'Read: Nepal — Yaksha-Malla\'s kingdom divided into Banepa, Bhatgaon, Kantipur and Lalitapur, one raja of Banepa who died without issue; the Malla dynasty in the other three branches up to the Gurkha conquest of 1768; Kinloch\'s force repulsed (1765); Prithwi Narayana died 1774; Bahadur Sah regent to 1795; by 1790 the Gurkha territories extended from Bhutan to the Sutlej; the Chinese dictated terms at Noakote (1792); the British resident 1801–1803; war declared November 1814, treaty March 1816; Bhimsena Thapa held the reins of government to 1839; the Kot massacre (15 September 1846), after which Jung Bahadur was in reality the ruler; the Tibetan war (1854–1856); Ranadip Singh murdered 1885, Shamsher Jung, Deb Shamsher and the palace revolution of June 1901 (Chandra Shamsher). Sikkim — area 2818 sq. m.; Penchoo Namgyé overcame the Lepcha chiefs in 1641 and established a firm government; much territory lost under Chakdor Namgyé (1700–1717); Bhutan appropriated a large tract on the east in the early 18th century; constantly at war with the Gurkhas 1776–1792; the bulk restored by the British in 1816; Darjeeling ceded 1839; the Tarai resumed 1849; the treaty imposed in 1861; the British protectorate acknowledged by China in 1890; the list of rajas 1641–1874. Bhutan — Tibetan soldiers took possession about 1670 (sic); the treaty of 1774; the Dwars annexed by proclamation of 12 November 1864 and peace of 11 November 1865.')
d.add_source(HAM, 'Francis Buchanan Hamilton, An Account of the Kingdom of Nepal and of the Territories Annexed to this Dominion by the House of Gorkha (Edinburgh, 1819), Part II ch. 1 sections I–II (Project Gutenberg ebook 30364, read in part)',
             'https://www.gutenberg.org/ebooks/30364.txt.utf-8', DATE,
             'Read (characters 160,000–360,000): Sikim — the rajas Bhotiyas of Lhasa descent (Gelpo); the Gorkha invasion of 1788–1789, the raja fled to Tankiya in Tibet while the Lapcha chief held Gandhauk, which gave the raja about 7,000 rupees a year; the raja returned to Gandhauk in 1809. Makunda Sen, son of Rudra, divided his dominions among four sons: Binayak (Butaul), Manik (Palpa), Bihangga (Tanahung) and Lohangga (Makwanpur), Lohangga acquiring the Kirat country to the Mahananda; the Lohangga line (Raghav, Harihar, Subha Sen, Mahapati and Manik, Kamdatt, Karna Sen); Vijayapur fell to the Gorkhalese in 1774; the Shah ancestors of Gorkha "in some measure dependent" on the Palpa rajas; the Palpa line (Makunda Sen I, Ambar, Gandharba, Makunda Sen II, who conquered Gulmi, Mahadatta, allied with Gorkha\'s regent, Prithwi Pal, killed by order of the Gorkha court and Palpa taken in 1804 (sic)).')
d.add_source(LOCB, 'A. M. Savada (ed.), Bhutan: A Country Study (Library of Congress, 1991), "Consolidation and Defeat of Tibetan Invasions, 1616–51" (read at countrystudies.us)',
             'https://countrystudies.us/bhutan/6.htm', DATE,
             'Read: Ngawang Namgyal arrived in 1616; Tibetan armies invaded c. 1629, 1631 and 1639 and were thwarted, leaving him supreme; the Mongol–Tibetan force of 1643 and the invasion of 1647 failed; the Je Khenpo, the druk desi elected for three years, the Zhabdrung head of state; Thimphu the seat of government, Punakha (1527) the winter capital.')
d.add_source(LOCM, 'A. M. Savada (ed.), Nepal: A Country Study (Library of Congress, 1991), "The Three Kingdoms" (read at countrystudies.us)', 'https://countrystudies.us/nepal/8.htm', DATE,
             'Read: 1482 the division; Ratnamalla seized Kathmandu in 1484 and ruled to 1520; Rayamalla at Bhadgaon; Banepa broke away under Ramamalla until reincorporated into Bhadgaon in 1649; Patan dominated by noble factions until Sivasimhamalla conquered it in 1597; it separated again under different grandsons after his death; the Chaubisi (with Makwanpur and Palpa) and the Baisi headed by the raja of Jumla; the three kingdoms sent presents to the Chinese emperor in 1729.')
d.add_source(WSN, 'Ben Cahoon, WorldStatesmen.org, "Nepal" and "Nepal princely states" (read through web-search extracts only; the site is refused by the fetch tool)', 'https://worldstatesmen.org/Nepal_princes.html', DATE,
             'Read in extracts: Doti founded c. 1200, annexed to Nepal 1786 (sic; 1790 elsewhere), restored as a vassal 1802; Raika Maharajas Rudra Shahi 1630–1642, Vikram Shahi 1642–1671, Mandhata Shahi 1671–1690, Raghunath Shahi 1690–1720, Hari Shahi 1720–1760, Krishna Shahi 1760–1785, Deep Shahi 1785–1790; Chaudandi founded 1730 (Jagat Sen, Mukunda Sen IV, Vikrama Sen) and annexed 16 July 1773; Nepal a tributary of China from 30 September 1792 to 1911.')
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
NEWPL = [('place.lalitpur', 'Lalitpur (Patan)', '帕坦（拉利特普尔）', 'Lalitpur', '拉利特普尔', '27.676', '85.317', 'Q6647', 'Seat of the kings of Lalitpur (Yala), the Patan Durbar', '拉利特普尔（亚拉）诸王之驻地，帕坦宫'),
         ('place.yuksom', 'Yuksom', '尤克松', 'Yuksom', '尤克松', '27.373', '88.221', 'Q839046', 'Where Phuntsog Namgyal was consecrated (1642); the first seat of the Chogyals', '彭措南嘉受灌顶之地（1642年）；却嘉之首个驻地'),
         ('place.rabdentse', 'Rabdentse', '拉布登孜', 'Rabdentse', '拉布登孜', '27.301', '88.254', 'Q1244570', 'Seat of the Chogyals from Tensung Namgyal (1670) until the Gorkha invasion (1788)', '自登松南嘉（1670年）至廓尔喀入侵（1788年）却嘉之驻地'),
         ('place.tumlong', 'Tumlong', '通隆', 'Tumlong', '通隆', '27.42', '88.58', 'Q1325111', 'Seat of the Chogyals from Tsugphud Namgyal (1793) until the move to Gangtok (1894)', '自祖普南嘉（1793年）至迁甘托克（1894年）却嘉之驻地'),
         ('place.chandannath', 'Jumla (Chandannath)', '久姆拉（钱丹纳特）', 'Chandannath, Jumla district', '钱丹纳特（久姆拉县）', '29.17', '82.12', 'Q3413942', 'The Jumla valley, seat of the Kalyal kings (Chhinasim and Khalanga)', '久姆拉河谷，卡利亚尔诸王之驻地（钦纳辛与卡兰加）'),
         ('place.tansen', 'Tansen (Palpa)', '丹森（帕尔帕）', 'Tansen, Palpa district', '丹森（帕尔帕县）', '27.868', '83.546', 'Q469894', 'Seat of the Sen kings of Palpa (hand point, approximate: the enwiki API gives no coordinates)', '帕尔帕森氏诸王之驻地（手定坐标，约略：英文维基API未给坐标）'),
         ('place.makwanpur_gadhi', 'Makwanpur Gadhi', '马克万普尔堡', 'Makwanpurgadhi, Makwanpur district', '马克万普尔加迪（马克万普尔县）', '27.43', '85.15', 'Q109905451', 'Hill fort and palace of the Sen kings of Makwanpur, taken by Gorkha (1762) (hand point, approximate)', '马克万普尔森氏诸王之山堡与宫殿，1762年为廓尔喀所取（手定坐标，约略）')]
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in NEWPL:
    ctry = 'IND' if pid_ in ('place.yuksom', 'place.rabdentse', 'place.tumlong') else 'NPL'
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=ctry, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
if not A2:
    d.add_term('places', id='place.ajaymerukot', en='Ajaymerukot (Ajmergadh)', zh='阿贾伊梅鲁科特', modern_en='Ajaymerukot, Dadeldhura district', modern_zh='阿贾伊梅鲁科特（达德尔杜拉县）',
               country='NPL', source=W, note_en='Hill capital of the Raikas of Doti (Ajemeru, attacked by Akbar\'s commander Husain Khan) (hand point, approximate; no Wikidata item checked)',
               note_zh='多蒂赖卡之山都（阿杰梅鲁，曾遭阿克巴将领侯赛因汗攻击）（手定坐标，约略；未查维基数据条目）', lat='29.33', lon='80.58')
for tid, en, zh, nen, nzh, gen in [
        ('title.mukhtiyar', 'Mukhtiyar', '穆赫蒂亚尔', 'Chief minister of Nepal holding the king\'s delegated authority (Bhimsen Thapa, 1806–1837)', '尼泊尔受国王委托全权之首席大臣（比姆森·塔帕，1806—1837年）', 'n'),
        ('title.trongsa_penlop', 'Penlop of Trongsa', '通萨本洛', 'Governor of central and eastern Bhutan, seated at Trongsa', '不丹中部与东部之总督，驻通萨', 'm')] + ([] if A2 else [
        ('title.raika', 'Raika', '赖卡', 'Title of the kings of Doti (Raika Maharaj)', '多蒂诸王之号（赖卡大王）', 'm')]):
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gen, source=W)
d.add_term('ethnic_groups', id='eth.thakuri', en='Thakuri', zh='塔库里', parent='eth.khasa', level='people',
           note_en='The ruling (Rajput-claiming) caste of the Khas hill kingdoms of Nepal: the Shah, Kalyal, Sen and Raika houses', note_zh='尼泊尔卡萨山地诸国之统治种姓（自称拉杰普特）：沙阿、卡利亚尔、森氏与赖卡诸家', source=W)

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(KAN, qualifier_en='', qualifier_zh='', enwiki='Kingdom of Kantipur', wikidata='Q6365496', founder_en='Ratna Malla', founder_zh='拉特纳·马拉', present_day_codes='NPL', source=W)
d.set_polity(BHK, qualifier_en='', qualifier_zh='', enwiki='Kingdom of Bhaktapur', wikidata='Q110654712', founder_en='Raya Malla', founder_zh='拉亚·马拉', present_day_codes='NPL', source=W)
d.set_polity(LAL, qualifier_en='', qualifier_zh='', enwiki='Kingdom of Lalitpur', wikidata='Q109283524', present_day_codes='NPL', source=W)
for pid_, a_en, a_zh, n_en, n_zh in [(KAN, 'Kathmandu (Yen)', '加德满都（延）', 'Name after the capital; Yen in Newar', '依都城之称；尼瓦尔语称延'),
                                     (BHK, 'Bhadgaon (Khwopa)', '巴德冈（科沃帕）', 'Name after the capital; Khwopa in Newar', '依都城之称；尼瓦尔语称科沃帕'),
                                     (LAL, 'Patan (Yala)', '帕坦（亚拉）', 'Name after the capital; Yala in Newar', '依都城之称；尼瓦尔语称亚拉')]:
    d.add_name(pid_, 'alternative', a_en.split(' (')[0], a_zh.split('（')[0], source=W, note_en=n_en, note_zh=n_zh)
    d.add_name(pid_, 'historiographic', 'Malla dynasty', '马拉王朝', source=W, note_en='The ruling house; the qualifier of the label before S170', note_zh='统治家族；S170以前标签之限定语')
d.set_polity(NEP, founder_en='Dravya Shah', founder_zh='德拉维亚·沙阿', enwiki='Kingdom of Nepal', wikidata='Q1078602', present_day_codes='NPL;IND', source=W)
d.add_name(NEP, 'official', 'Kingdom of Nepal', '尼泊尔王国', start=1768, end=2008, source=W, note_en='Nepal Adhirajya; "Gorkha" remained in use for the state into the 20th century (Gorkha Sarkar until the 1930s)', note_zh='尼泊尔王国；“廓尔喀”之称沿用至20世纪（廓尔喀政府至1930年代）')
d.add_name(NEP, 'alternative', 'Asal Hindustan', '真正的印度斯坦', start=1768, end=2008, source=W, note_en='"Real land of the Hindus", the self-description of the Shah state', note_zh='“印度教徒之真正国土”，沙阿国家之自称')
d.set_polity(BHU, qualifier_en='', qualifier_zh='', founder_en='Ngawang Namgyal', founder_zh='阿旺朗杰', enwiki='History of Bhutan', present_day_codes='BTN;IND', source=W)
d.add_name(BHU, 'historiographic', 'Druk Desi period', '第悉时期', start=1650, end=1905, source=W, note_en='The period of the Druk Desi administration; the qualifier of the label before S170 ("Druk Desi Period")', note_zh='竹第悉执政时期；S170以前标签之限定语（“神权时代”）')
d.add_name(BHU, 'alternative', 'Drukyul', '竹域', source=W, note_en='"Land of the Drukpa", the traditional name of the country since the 17th century', note_zh='“竹巴之地”，17世纪以来之传统国名')
d.set_polity(SIK, founder_en='Phuntsog Namgyal', founder_zh='彭措南嘉', enwiki='Kingdom of Sikkim', wikidata='Q3960459', present_day_codes='IND;NPL', source=W)
d.add_name(SIK, 'alternative', 'Denzong', '哲孟雄', source=W, note_en='Dejong or Denjong, "the rice country", the Tibetan name; 哲孟雄 in Qing records', note_zh='藏语“稻米之乡”；清代文献称哲孟雄')

# ------------------------------------------------------------------ 2. spans of the legacy polities
def snote(pid, no, src, en, zh, cert='probable', sp=None, ep=None, tag=True, **kw):
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), **kw)
MT = TIER('A', 'the dated colophons, inscriptions and coins of the Malla kings of the valley (Nepal Samvat) from the 15th century.', '谷地马拉诸王15世纪以来之纪年题记、铭文与钱币（尼泊尔纪元）。')
snote(KAN, 1, W + ';' + LOCM + ';' + EBH,
      'the kingdom of the Malla kings at Kathmandu (Kantipur), counted from the division of Yaksha Malla\'s kingdom on his death (1482), when Ratna Malla took Kathmandu (1484, LOC), through the trade and minting for Tibet, Shivasimha\'s conquest of Patan (1597) and its separation under his grandson Siddhi Narasimha (1620), the reign of Pratap Malla (1641–1674), the personal union with Patan under Bhaskara Malla (1717–1722, the two kingdoms remaining separate) and the Gorkha blockade, to Prithvi Narayan Shah\'s capture of Kathmandu at the Indra Jatra (September 1768). ' + MT[0],
      '加德满都（坎提普尔）马拉诸王之王国，自亚克沙·马拉卒后其王国分裂（1482年）起计：拉特纳·马拉取加德满都（1484年，美国国会图书馆）；经对藏贸易与为西藏铸币，湿婆僧诃征服帕坦（1597年）及其孙悉提·那罗僧诃时帕坦分出（1620年），普拉塔普·马拉在位（1641—1674年），巴斯卡拉·马拉时与帕坦共主（1717—1722年，两国仍各自独立）及廓尔喀封锁，至普里特维·纳拉扬·沙阿于因陀罗节攻取加德满都（1768年9月）止。' + MT[1],
      sp='exact', ep='exact')
snote(BHK, 1, W + ';' + LOCM + ';' + EBH,
      'the kingdom of the senior Malla line at Bhaktapur (Bhadgaon), counted from the division of 1482, when Raya Malla, the eldest son of Yaksha Malla, kept the old royal seat, through the reincorporation of Banepa (1649), the building of Bhupatindra Malla (1696–1722) and the wars with Kantipur and Patan, to the Gorkha capture of Bhaktapur (14 April 1769), after which Ranajit Malla was allowed to retire to Benares (EB 1911). ' + MT[0],
      '巴克塔普尔（巴德冈）马拉长支之王国，自1482年分裂起计：亚克沙·马拉长子拉亚·马拉保有旧王都；经收回巴内帕（1649年），布帕廷德拉·马拉（1696—1722年）之营建及与坎提普尔、帕坦之战，至廓尔喀攻取巴克塔普尔（1769年4月14日）止，其后兰吉特·马拉获准退居贝拿勒斯（《大英百科全书》1911年版）。' + MT[1],
      sp='exact', ep='exact')
snote(LAL, 1, W + ';' + LOCM,
      'the kingdom of the Malla kings at Patan (Lalitpur), counted from 1620, when Siddhi Narasimha Malla, governor of Patan for his grandfather Shivasimha of Kantipur, declared it independent on Shivasimha\'s death, through the reigns of Srinivasa and Yoga Narendra, the personal union under Bhaskara Malla of Kantipur (1717–1722), the rule of the kajis who set up and removed kings from 1745, and the kings brought from Kantipur, Bhaktapur and Gorkha (Dal Mardan Shah, 1764–1765), to the Gorkha capture of Patan (October 1768). The Simha house that ruled Patan before Shivasimha\'s conquest (c. 1519–1597) is recorded separately (S170). Nominal start: 1482 (the division of the valley, after which Patan was ruled jointly by Yaksha Malla\'s sons and then by local lords). ' + MT[0],
      '帕坦（拉利特普尔）马拉诸王之王国，自1620年起计：为其祖父坎提普尔湿婆僧诃治理帕坦之悉提·那罗僧诃·马拉于湿婆僧诃卒后宣布独立；经斯里尼瓦萨与约加·纳伦德拉在位，坎提普尔巴斯卡拉·马拉共主（1717—1722年），1745年起诸卡吉废立国王，及自坎提普尔、巴克塔普尔与廓尔喀迎立之王（达尔·马尔丹·沙阿，1764—1765年），至廓尔喀攻取帕坦（1768年10月）止。湿婆僧诃征服前统治帕坦之僧诃家族（约1519—1597年）另行记录（S170）。名义起始：1482年（谷地分裂，此后帕坦先由亚克沙·马拉诸子共治，后归地方领主）。' + MT[1],
      sp='exact', ep='exact')
NT = TIER('A', 'the Gorkha royal chronicles and land grants from Ram Shah (1609–1633); Prithvi Narayan Shah\'s Divya Upadesh and letters; Kirkpatrick (1793) and Hamilton (1819).', '自拉姆·沙阿（1609—1633年）以来之廓尔喀王室编年与土地赐令；普里特维·纳拉扬·沙阿之《神圣训诫》与书信；柯克帕特里克（1793年）与汉密尔顿（1819年）。')
snote(NEP, 1, W + ';' + EBH + ';' + HAM,
      'the kingdom of the Shah house, counted from 1559, when Dravya Shah, a younger son of Yasho Brahma Shah of Lamjung, took Liglig and Gorkha from their Magar chiefs, through the Gorkha principality among the Chaubisi (its rajas "in some measure dependent" on Palpa, Hamilton), Ram Shah\'s laws (1609–1633), Prithvi Narayan Shah\'s conquests from 1743 (Nuwakot 1744, Makwanpur 1762, the Kathmandu valley 1768–1769, the east 1772–1774), the move to Kathmandu and the name Kingdom of Nepal (1768), the westward expansion to the Sutlej (1790; EB 1911), the war with Tibet and the Qing (1788–1792), the quinquennial missions to Beijing (tribute; not I2), the Anglo-Nepalese War and the Treaty of Sugauli (1816; a British resident, without control of foreign relations: Nepal kept its relations with Tibet and China), the mukhtiyari of Bhimsen Thapa (1806–1837), the Rana prime ministers (1846–1951; the Shah kings kept the throne, title rule v1.10), the revolution of 1951, King Mahendra\'s coup and the Panchayat system (1960–1990), the constitutional monarchy of 1990 and the civil war (1996–2006), to the abolition of the monarchy by the Constituent Assembly (28 May 2008). ' + NT[0],
      '沙阿家族之王国，自1559年起计：拉姆琼之亚绍·布拉马·沙阿幼子德拉维亚·沙阿自马嘉尔首领手中取利格利格与廓尔喀；经乔比塞诸国中之廓尔喀公国（其诸罗阇“某种程度上依附”帕尔帕，汉密尔顿），拉姆·沙阿之法（1609—1633年），普里特维·纳拉扬·沙阿1743年起之征服（1744年努瓦科特，1762年马克万普尔，1768—1769年加德满都谷地，1772—1774年东部），迁都加德满都并称尼泊尔王国（1768年），向西扩展至萨特莱杰河（1790年；《大英百科全书》1911年版），与西藏及清朝之战（1788—1792年），五年一次赴北京之朝贡（纳贡；不违I2），英尼战争与《苏高利条约》（1816年；设英国驻节官而不控制外交：尼泊尔保有与西藏及中国之关系），比姆森·塔帕之执政（1806—1837年），拉纳家族首相（1846—1951年；沙阿诸王保有王位，称号规则v1.10），1951年革命，马亨德拉国王政变与评议会制度（1960—1990年），1990年君主立宪及内战（1996—2006年），至制宪会议废除君主制（2008年5月28日）止。' + NT[1],
      sp='exact', ep='exact')
BT = TIER('A', 'the letter of the Jesuit Estêvão Cacella from Chagri (1627) describing Ngawang Namgyal\'s court, and the Bhutanese biographies of the Zhabdrung.', '耶稣会士埃斯特旺·卡塞拉自查格里寺发出之书信（1627年）记阿旺朗杰之宫廷，及不丹之夏仲传记。')
snote(BHU, 1, W + ';' + LOCB + ';' + EBH,
      'the theocratic state of the Drukpa school under the Zhabdrung Rinpoche (the dual system of the Je Khenpo and the Druk Desi), counted from 1616, when Ngawang Namgyal, the Drukpa throne-holder of Ralung, fled the Tsang ruler into western Bhutan and founded Cheri, through the dzongs of Simtokha (1629) and Punakha, the defeat of the Tibetan invasions of c. 1629, 1631, 1634 (the Battle of Five Lamas) and 1639 (LOC), the code of the Tsa Yig, the Mongol–Tibetan invasions of 1643–1649, the concealed death of the Zhabdrung (1651–1705) and the integration of eastern Bhutan under the Druk Desis, the invasions of Sikkim (1700) and of Bhutan by Tibet (1714), the civil conflicts from 1728, the dependency of Cooch Behar and the war with the Company (1772–1774), the Duar War and the Treaty of Sinchula (1865; an annual allowance for the ceded Duars, no control of foreign relations), and the rise of Ugyen Wangchuck, Penlop of Trongsa (1885), to the assembly that ended the dual system and elected him the first hereditary Druk Gyalpo (17 December 1907), a new state form (R1: the Kingdom of Bhutan, P01054). ' + BT[0],
      '夏仲活佛统治下竹巴噶举派之神权国家（堪布与第悉之政教二元制度），自1616年起计：热龙之竹巴法座持有者阿旺朗杰避藏巴汗之迫害入不丹西部，建切里寺；经修建辛托卡宗（1629年）与普那卡宗，击退约1629年、1631年、1634年（五喇嘛之战）与1639年之西藏入侵（美国国会图书馆），颁布《法典》，1643—1649年之蒙藏入侵，夏仲之死被隐匿（1651—1705年）及第悉治下东部不丹之整合，入侵锡金（1700年）与西藏入侵不丹（1714年），1728年起之内争，库奇比哈尔之依附及与公司之战（1772—1774年），杜阿尔战争与《辛楚拉条约》（1865年；为割让之杜阿尔诸地每年给予补贴，不控制外交），及通萨本洛乌颜旺楚克之崛起（1885年），至议会终结二元制度并推举其为首任世袭竹王（1907年12月17日）止，此为新政体（R1：不丹王国，P01054）。' + BT[1],
      sp='exact', ep='exact')
ST = TIER('A', 'the Bhutia chronicles of the Namgyal house and the Tibetan records of the consecration (1642); Hamilton (1819) on the Gorkha war.', '南嘉家族之布蒂亚编年及藏文所记之灌顶（1642年）；汉密尔顿（1819年）记廓尔喀之战。')
SIK1 = ('the Buddhist kingdom of the Namgyal Chogyals, counted from the consecration of Phuntsog Namgyal at Yuksom by three lamas (1642; EB 1911: 1641), who overcame the Lepcha chiefs and divided the kingdom into twelve dzongs under Bhutia ministers, through the move to Rabdentse (1670), the Bhutanese occupation of most of the country and Chakdor Namgyal\'s exile in Tibet (1700–1706), the loss of the east to Bhutan, the Gorkha invasion (1788), when the Chogyal fled to Tibet while the Lepcha chief held Gangtok and paid him its revenue (Hamilton: so the polity kept territory and is not interrupted, §3.3a), the Qing intervention and Tsugphud Namgyal\'s return and move to Tumlong (1793), ',
        '南嘉却嘉之佛教王国，自三喇嘛于尤克松为彭措南嘉灌顶（1642年；《大英百科全书》1911年版作1641年）起计：彭措南嘉降服雷布查诸首领，以布蒂亚大臣分王国为十二宗；经迁拉布登孜（1670年），不丹占据其大部而恰朵南嘉流亡西藏（1700—1706年），东部失于不丹，廓尔喀入侵（1788年）——却嘉逃往西藏，而雷布查首领据甘托克并向其纳税（汉密尔顿：故本政权仍保有领土，不作中断，§3.3a），清朝干预及祖普南嘉归国并迁通隆（1793年），')
if A1:
    snote(SIK, 1, W + ';' + EBH + ';' + HAM,
          SIK1[0] + 'the Treaty of Titalia (1817), which restored the lands west of the Tista that Nepal had ceded to the Company and referred Sikkim\'s disputes with its neighbours to the Company\'s arbitration (the Chogyal kept his relations with Tibet: no bar on dealings with other powers, R7 a), the cession of Darjeeling (1835) and the loss of the Terai (1849), to the Treaty of Tumlong (March 1861), which allowed the British to intervene in its internal affairs and made it a de facto protectorate (S170 D1 a). Nominal end: 1975 (the merger into India, after the British (1861–1947) and Indian (1950–1975) protectorates). ' + ST[0],
          SIK1[1] + '《蒂塔利亚条约》（1817年）归还尼泊尔割予公司之提斯塔河以西诸地，锡金与邻国之争端交公司仲裁（却嘉保有与西藏之关系：无与他国往来之禁，R7 a），割让大吉岭（1835年）与失去特莱（1849年），至《通隆条约》（1861年3月）许英国干预其内政，使之成为事实上之保护国止（S170 D1 a）。名义终止：1975年（经英国（1861—1947年）与印度（1950—1975年）保护国时期后并入印度）。' + ST[1],
          sp='exact', ep='exact')
else:
    d.set_span(SIK, 1, end=1817, end_precision='exact', source=W + ';' + EBH)
    snote(SIK, 1, W + ';' + EBH + ';' + HAM,
          SIK1[0] + 'to the Treaty of Titalia (February 1817), which restored the lands west of the Tista that Nepal had ceded to the Company and referred Sikkim\'s disputes with its neighbours to the Company\'s arbitration, read as the loss of its foreign relations (I2 T1; Risley, Gazetteer of Sikhim 1894: "British India has assumed the position of Lord\'s paramount of Sikkim") (S170 D1 b). Nominal end: 1975 (the merger into India, after the British (1817–1947) and Indian (1950–1975) protectorates). ' + ST[0],
          SIK1[1] + '至《蒂塔利亚条约》（1817年2月）止：该约归还尼泊尔割予公司之提斯塔河以西诸地，锡金与邻国之争端交公司仲裁，视为丧失对外关系（I2 T1；里斯利《锡金地名志》1894年：“英属印度已取得锡金宗主之地位”）（S170 D1 b）。名义终止：1975年（经英国（1817—1947年）与印度（1950—1975年）保护国时期后并入印度）。' + ST[1],
          sp='exact', ep='exact')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B15a (S170): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}
# --- Jumla (C140)
JT = TIER('A', 'the copper plates of the Kalyal kings (Visesaraj attested in 1498) and the dated thangka of Vikram Shahi (Śaka 1530, 1609 CE).', '卡利亚尔诸王之铜版（维塞萨拉吉见于1498年）及维克拉姆·沙希之纪年唐卡（塞种纪元1530年，公元1609年）。')
JUM = ADD('JUM', 'Kingdom of Jumla', '久姆拉王国', 'NPL', W + ';' + LOCM, 'Kallala dynasty', 'Q65395224', ('Baliraj', '巴利拉吉'),
          [SP(1404, 1789, W + ';' + LOCM,
              'the kingdom of the Kalyal (Kallala) kings of the Jumla valley, counted from c. 1404, when Baliraj established the power of the Jumla state after the break-up of the Khasa Malla kingdom (P00479, to 1391), through the overlordship of the Baise kingdoms, which paid it tribute (the raja of Jumla "headed the Baisi", LOC; R3 a, F3), and of Lo (Mustang) from c. 1544, the Shahi title of the 16th century and Vikram Shahi\'s protection of Tibetan lamas, to the Gorkha conquest (1789; also given as October 1788), after which Sobhan Shahi led the Jumla rebellion (1793). ' + JT[0],
              '久姆拉河谷卡利亚尔（卡拉拉）诸王之王国，自约1404年起计：巴利拉吉于卡萨马拉王国（P00479，至1391年）瓦解后建立久姆拉国家之权力；经统辖向其纳贡之巴伊塞诸国（久姆拉罗阇为“巴伊塞之首”，美国国会图书馆；R3 a，F3），约1544年起统辖洛（木斯塘），16世纪采用沙希称号及维克拉姆·沙希庇护藏地喇嘛，至廓尔喀征服（1789年；亦作1788年10月）止，其后索班·沙希领导久姆拉起事（1793年）。' + JT[1],
              cert='probable', sp='circa', ep='exact')],
          [P(1404, 1544, 'Raj kings of the Kalyal house', '卡利亚尔家族诸拉吉王', 'From Baliraj (c. 1404): the Raj kings who rebuilt the Jumla state after the Khasa break-up and received tribute from the Baise hill states, until Jumla\'s overlordship of Lo (c. 1544).',
             '自巴利拉吉（约1404年）起：于卡萨瓦解后重建久姆拉国家、接受巴伊塞山地诸国贡赋之诸拉吉王，至久姆拉统辖洛（约1544年）止。'),
           P(1544, 1676, 'Shahi kings and the overlordship of Lo', '沙希诸王与对洛之统辖', 'From Jumla\'s overlordship of Lo (c. 1544): Bhan Shahi, Vikram Shahi and Bahadur Shahi, Jumla\'s trade and Buddhist ties with western Tibet, until the accession of Prithvipati Shahi (1676).',
             '自久姆拉统辖洛（约1544年）起：班·沙希、维克拉姆·沙希与巴哈杜尔·沙希，久姆拉与西藏西部之贸易及佛教往来，至普里特维帕蒂·沙希即位（1676年）止。'),
           P(1676, 1789, 'Prithvipati Shahi to the Gorkha conquest', '普里特维帕蒂·沙希至廓尔喀征服', 'From the accession of Prithvipati Shahi (1676): the last Kalyal kings, the rise of the Chaubisi to the east and the Gorkha advance into the west, until the Gorkha conquest of Jumla (1789).',
             '自普里特维帕蒂·沙希即位（1676年）起：卡利亚尔末代诸王，东方乔比塞诸国之兴起与廓尔喀西进，至廓尔喀征服久姆拉（1789年）止。')],
          reason='added (S151 C140)')
# --- Palpa (C141)
PT = TIER('A', 'the Malla chronicles of Mukunda Sen\'s raid on the Kathmandu valley (1524), the Sen grants of Palpa, Kirkpatrick (1793) and Hamilton (1819).', '马拉编年所记穆昆达·森袭掠加德满都谷地（1524年），帕尔帕森氏之赐令，柯克帕特里克（1793年）与汉密尔顿（1819年）。')
PAL = ADD('PAL', 'Kingdom of Palpa', '帕尔帕王国', 'NPL', W + ';' + HAM, 'Kingdom of Palpa', 'Q97693171', ('Mukunda Sen', '穆昆达·森'),
          [SP(1518, 1806, W + ';' + HAM,
              'the kingdom of the Sen kings at Palpa (Tansen), counted from the accession of Mukunda Sen (1518; Whelpton), who ruled the southern hills from the Kali Gandaki towards the Kosi and raided the Kathmandu valley (1524), through the division of his kingdom among his sons (1553: Palpa, Butwal, Tanahun and Makwanpur, Hamilton), Palpa\'s supremacy over neighbouring Chaubisi states (the Gorkha rajas "in some measure dependent" on it, Hamilton; Mukunda Sen II\'s conquest of Gulmi), and the alliance with Gorkha (1786: a Palpa princess married to Rana Bahadur Shah; Gulmi, Argha and Khanchi given to Palpa; R3 a, F3), to the killing of Prithvi Pal Sen at Kathmandu in the Bhandarkhal massacre (April 1806) and the annexation of Palpa (Hamilton dates both to 1804). Traditional (nominal) start: 1493 (Rudra Sen, founder of the united Palpa in the genealogies). ' + PT[0],
              '帕尔帕（丹森）森氏诸王之王国，自穆昆达·森即位（1518年；惠尔普顿）起计：穆昆达·森统治自卡利甘达基河至戈西河方向之南部山地并袭掠加德满都谷地（1524年）；经其王国分于诸子（1553年：帕尔帕、布德沃尔、塔纳洪与马克万普尔，汉密尔顿），帕尔帕凌驾邻近乔比塞诸国（廓尔喀诸罗阇“某种程度上依附”之，汉密尔顿；穆昆达·森二世征服古尔米），及与廓尔喀结盟（1786年：帕尔帕公主嫁拉纳·巴哈杜尔·沙阿；古尔米、阿尔加与坎奇归帕尔帕；R3 a，F3），至普里特维·帕尔·森于班达尔卡尔屠杀中在加德满都被杀（1806年4月）、帕尔帕被吞并止（汉密尔顿二者皆作1804年）。传统（名义）起始：1493年（世系所载统一帕尔帕之始祖鲁德拉·森）。' + PT[1],
              cert='probable', sp='circa', ep='exact')],
          [P(1518, 1553, 'Reign of Mukunda Sen', '穆昆达·森时期', 'From the accession of Mukunda Sen (1518): the Sen realm over the southern hills and the Terai, the raid on the Kathmandu valley (1524), until the division of his kingdom (1553).',
             '自穆昆达·森即位（1518年）起：森氏统治南部山地与特莱之疆域，袭掠加德满都谷地（1524年），至其王国分裂（1553年）止。'),
           P(1553, 1786, 'Palpa among the Chaubisi', '乔比塞诸国中之帕尔帕', 'Long phase: no dated turning point is recorded between the division and the Gorkha alliance in the sources read. From the division of Mukunda Sen\'s kingdom (1553): Palpa with Butwal, its supremacy over neighbouring Chaubisi states and Mukunda Sen II\'s conquest of Gulmi, until the alliance with Gorkha (1786).',
             '长阶段：所读资料中分裂至与廓尔喀结盟间无纪年转折。自穆昆达·森王国分裂（1553年）起：帕尔帕兼布德沃尔，凌驾邻近乔比塞诸国及穆昆达·森二世征服古尔米，至与廓尔喀结盟（1786年）止。'),
           P(1786, 1806, 'Alliance with Gorkha', '与廓尔喀之同盟', 'From the alliance with Gorkha (1786): Gulmi, Argha and Khanchi added to Palpa, Prithvi Pal Sen\'s detention at Kathmandu (to January 1803) and his part in the abdication of Rana Bahadur Shah (1799), until his killing and the annexation (1806).',
             '自与廓尔喀结盟（1786年）起：古尔米、阿尔加与坎奇归入帕尔帕，普里特维·帕尔·森被拘于加德满都（至1803年1月）及其参与拉纳·巴哈杜尔·沙阿逊位（1799年），至其被杀与帕尔帕被吞并（1806年）止。')],
          reason='added (S151 C141)')
# --- Makwanpur (C142)
KT = TIER('A', 'the Makwanpur Sen inscriptions (Harihar Sen\'s title Hindupati; Jagat Sen\'s Janakpur deed) and the Mughal and Purnea records of Subha Sen.', '马克万普尔森氏铭文（哈里哈尔·森之“印度教主”称号；贾加特·森之贾纳克布尔文书）及莫卧儿与普尔尼亚所记苏巴·森。')
MAK = ADD('MAK', 'Kingdom of Makwanpur', '马克万普尔王国', 'NPL', W + ';' + HAM, 'Senas of Makwanpur', 'Q116507913', ('Lohang Sen', '洛杭·森'),
          [SP(1553, 1762, W + ';' + HAM,
              'the kingdom of the Sen kings at Makwanpur, counted from c. 1553, when Lohang Sen, the youngest son of Mukunda Sen, received Makwanpur at the division of his father\'s kingdom and, with the Kirat chief Bidyachandra, overthrew Vijayanarayan of Vijayapur, extending his rule over the Kirat hills and the plains to the Mahananda (Hamilton; R3 a, F3), through the tribute to the Rajas of Darbhanga (to 1675; tribute does not fail V2), Harihar Sen\'s title Hindupati (1631–1672), Subha Sen\'s capture by the Nawab of Purnea and the break-away of the eastern branch at Vijayapur and Chaudandi (c. 1730), to Prithvi Narayan Shah\'s capture of Makwanpur (21 August 1762) and Hariharpur (October 1762). Nominal start: 1518 (the Sen realm of Mukunda Sen, of which Makwanpur was a part). ' + KT[0],
              '马克万普尔森氏诸王之王国，自约1553年起计：穆昆达·森幼子洛杭·森于其父王国分裂时得马克万普尔，并与基拉特首领比迪亚昌德拉推翻维贾亚布尔之维贾亚纳拉扬，将统治扩及基拉特山地与至马哈南达河之平原（汉密尔顿；R3 a，F3）；经向达班加罗阇纳贡（至1675年；纳贡不违V2），哈里哈尔·森之“印度教主”称号（1631—1672年），苏巴·森为普尔尼亚纳瓦布所擒及东支于维贾亚布尔与乔丹迪分离（约1730年），至普里特维·纳拉扬·沙阿攻取马克万普尔（1762年8月21日）与哈里哈尔布尔（1762年10月）止。名义起始：1518年（穆昆达·森之森氏疆域，马克万普尔为其一部）。' + KT[1],
              cert='disputed', sp='circa', ep='exact')],
          [P(1553, 1675, 'Lohang Sen to Harihar Sen', '洛杭·森至哈里哈尔·森', 'From the division of Mukunda Sen\'s kingdom (c. 1553): Lohang Sen\'s conquest of the Kirat country and Vijayapur, the tribute to Darbhanga and Harihar Sen\'s capture of Gondavara, until the end of the Darbhanga tribute (1675).',
             '自穆昆达·森王国分裂（约1553年）起：洛杭·森征服基拉特地区与维贾亚布尔，向达班加纳贡及哈里哈尔·森攻取贡达瓦拉，至对达班加纳贡结束（1675年）止。'),
           P(1675, 1762, 'Makwanpur and Morang to the Gorkha conquest', '马克万普尔与莫朗至廓尔喀征服', 'From the end of the Darbhanga tribute (1675): Subha Sen and the Purnea nawabs, the break-away of the Vijayapur branch (c. 1730), the marriage of Hemkarna Sen\'s daughter to Prithvi Narayan Shah, until the Gorkha conquest (1762).',
             '自对达班加纳贡结束（1675年）起：苏巴·森与普尔尼亚纳瓦布，维贾亚布尔支系分离（约1730年），赫姆卡尔纳·森之女嫁普里特维·纳拉扬·沙阿，至廓尔喀征服（1762年）止。')],
          reason='added (S151 C142)')
ADD_IDS = [JUM, PAL, MAK]
# --- Doti (C139), D2 b only
DOT = None
if not A2:
    DT = TIER('A', 'the copper plates of the Raikas (Nagi Malla 1238, Ripu Malla 1279, Mandhata Shahi Śaka 1612) and Badauni on Husain Khan\'s raid.', '赖卡之铜版（纳吉·马拉1238年，利普·马拉1279年，曼达塔·沙希塞种纪元1612年）及巴道尼记侯赛因汗之袭掠。')
    DOT = ADD('DOT', 'Kingdom of Doti', '多蒂王国', 'NPL', W + ';' + WSN, 'Doti', 'Q3663896', ('Niranjan Malla Dev', '尼兰詹·马拉·德夫'),
              [SP(1391, 1790, W + ';' + WSN,
                  'the kingdom of the Raikas of Doti, counted from c. 1391, when after the break-up of the Khasa Malla kingdom (P00479) the Raikas, a Katyuri branch, defeated the Khas Mallas and came to rule the whole land between the Karnali and the Ramganga, read as rule well beyond their own valley (R3 a, F3; S170 D2 b), through the Shahi title of the 16th century, the raid of Akbar\'s commander Husain Khan on Ajemeru (c. 1575), and the Raika copper plates of the 17th century, to the Gorkha conquest at Nari-Dang (1790), after which Deep Shahi fled to Pilibhit; Doti was restored as a vassal of Nepal (1802). Nominal start: 1238 (Nagi Malla, the first dated Raika, under the Khasa kingdom). ' + DT[0],
                  '多蒂赖卡之王国，自约1391年起计：卡萨马拉王国（P00479）瓦解后，属迦底乌里支系之赖卡击败卡萨马拉诸王，统治卡尔纳利河与拉姆甘加河间全境，视为统治远超其本河谷（R3 a，F3；S170 D2 b）；经16世纪采用沙希称号，阿克巴将领侯赛因汗袭掠阿杰梅鲁（约1575年）及17世纪之赖卡铜版，至廓尔喀于纳里-当之战征服多蒂（1790年）止，其后迪普·沙希逃往皮利比特；1802年多蒂复为尼泊尔藩属。名义起始：1238年（卡萨王国下首位有纪年之赖卡纳吉·马拉）。' + DT[1],
                  cert='disputed', sp='circa', ep='exact')],
              [P(1391, 1575, 'Raika Mallas after the Khasa break-up', '卡萨瓦解后之赖卡马拉诸王', 'Long phase: the Raikas are known from dated copper plates only, without a datable turning point. From the break-up of the Khasa kingdom (c. 1391): the Raika Mallas\' rule from the Karnali to the Ramganga and their wars with Kumaon, until Husain Khan\'s raid (c. 1575).',
                 '长阶段：赖卡仅见于纪年铜版，无可定年之转折。自卡萨王国瓦解（约1391年）起：赖卡马拉诸王统治自卡尔纳利河至拉姆甘加河之地及与库马盎之战，至侯赛因汗袭掠（约1575年）止。'),
               P(1575, 1790, 'Raika Shahis to the Gorkha conquest', '赖卡沙希诸王至廓尔喀征服', 'Long phase: no datable turning point between the Mughal raid and the Gorkha conquest in the sources read. From Husain Khan\'s raid (c. 1575): the Raika Shahis at Ajemeru and Dipayal, the wars with the Chand kings of Kumaon, until the Gorkha conquest (1790).',
                 '长阶段：所读资料中莫卧儿袭掠至廓尔喀征服间无可定年之转折。自侯赛因汗袭掠（约1575年）起：阿杰梅鲁与迪帕亚尔之赖卡沙希诸王，与库马盎钱德诸王之战，至廓尔喀征服（1790年）止。')],
              reason='added (S151 C139 test, D2 b)')
    ADD_IDS.append(DOT)
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LIM = g('C', 'Limited evidence; ordinary for the region and time.', '证据有限；本地区当时一般水平。')
T_HILL = g('C', 'Hill militia with swords, bows and matchlocks.', '持刀、弓与火绳枪之山地民兵。')
GOV_H = g('C', 'Hereditary raja ruling through kajis and local chiefs.', '依靠卡吉与地方首领统治之世袭罗阇。')
SOC_C = g('C', 'Ordinary for the time: caste strata and bonded labour.', '同时代一般水平：种姓分层与依附劳役。')
# measure tuple: (area kkm2, year, method, source, cert, pop M, year, method, source, cert, note_en, note_zh)
def M(a, y, asrc, nen, nzh, p, dens=None, amethod='estimate', acert='disputed', pmethod='estimate', psrc=W, pcert='disputed', pnote=None):
    pe = pnote or ('Population: estimate from an assumed density of {d}/km² over the stored area (order of magnitude; disputed).'.format(d=dens),
                   '人口：按所存面积与每平方公里{d}人之假定密度估计（数量级；有争议）。'.format(d=dens))
    return (a, y, amethod, asrc, acert, p, y, pmethod, psrc, pcert, 'Area: ' + nen + ' ' + pe[0], '面积：' + nzh + pe[1])
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SPEC = {}
VAL = ('estimate from the Kathmandu valley (Cliopatria "Kathmandu", 661 km² for the whole valley) with the hill lands held beyond it (order of magnitude).',
       '据加德满都谷地（Cliopatria“加德满都”，全谷地661平方公里）及其外所领山地估计（数量级）。')
NEWAR_C = g('A', 'Newar temple and palace architecture of the Durbar Squares; Newar literature and drama.', '杜巴广场之尼瓦尔神庙与宫殿建筑；尼瓦尔文学与戏剧。')
TIB_E = g('B', 'Entrepôt of the Tibet trade; silver coins minted for Tibet.', '对藏贸易之转口地；为西藏铸造银币。')
VAL_T = g('B', 'Newar metal-casting, brick and woodcarving crafts.', '尼瓦尔铸金属、砖作与木雕工艺。')
VAL_G = g('C', 'Kings ruling through pradhans and kajis of the city.', '依靠城中贵族与卡吉统治之国王。')
VAL_S = g('B', 'Guthi trusts kept temples, rest-houses and water spouts.', '古蒂信托维持神庙、客舍与石槽水口。')
# --- Kantipur
SPEC[KAN] = [
    X3(1482, 1597, 'Ratna Malla to Shivasimha Malla', '拉特纳·马拉至湿婆僧诃·马拉', 'From the division of the valley (1482): Ratna Malla\'s seizure of Kathmandu (1484), the Tibetan trade through Kuti and Kerung, and Mukunda Sen\'s raid (1524), until Shivasimha\'s conquest of Patan (1597).',
       '自谷地分裂（1482年）起：拉特纳·马拉取加德满都（1484年），经库蒂与吉隆之对藏贸易，穆昆达·森袭掠（1524年），至湿婆僧诃征服帕坦（1597年）止。',
       M(1.6, 1550, W, *VAL, 0.07, 45), CC(TIB_E, ORD, g('B', 'Newar court culture and temple building at Kathmandu.', '加德满都之尼瓦尔宫廷文化与神庙营建。'), VAL_T, VAL_G, VAL_S)),
    X3(1597, 1620, 'Kantipur and Patan united', '坎提普尔与帕坦合一', 'From Shivasimha\'s conquest of Patan (1597): Kathmandu and Patan under one king, with Patan governed by his son Harihara Simha and grandson Siddhi Narasimha, until Shivasimha\'s death and the separation of Patan (1620).',
       '自湿婆僧诃征服帕坦（1597年）起：加德满都与帕坦同属一王，帕坦由其子哈里哈拉·僧诃及孙悉提·那罗僧诃治理，至湿婆僧诃卒、帕坦分出（1620年）止。',
       M(2.75, 1610, W, *VAL, 0.13, 47), CC(TIB_E, g('B', 'Conquered Patan from its noble houses (1597).', '自帕坦诸贵族家族手中征服帕坦（1597年）。'), g('B', 'Newar court culture at Kathmandu and Patan.', '加德满都与帕坦之尼瓦尔宫廷文化。'), VAL_T, VAL_G, VAL_S)),
    X3(1620, 1736, 'Age of Pratap Malla', '普拉塔普·马拉时代', 'From the separation of Patan (1620): Lakshmi Narasimha\'s minister Bhim Malla and the Tibetan trade treaty, the reign of Pratap Malla (1641–1674) with the Hanuman Dhoka palace and Rani Pokhari, the wars with Patan and Bhaktapur, and Bhaskara Malla\'s union with Patan (1717–1722), until the accession of Jaya Prakash Malla (1736).',
       '自帕坦分出（1620年）起：拉克希米·那罗僧诃之大臣比姆·马拉与对藏贸易条约，普拉塔普·马拉在位（1641—1674年）建哈努曼多卡宫与王后池，与帕坦、巴克塔普尔之战，及巴斯卡拉·马拉与帕坦共主（1717—1722年），至贾亚·普拉卡什·马拉即位（1736年）止。',
       M(1.9, 1660, W, *VAL, 0.1, 52), CC(TIB_E, ORD, NEWAR_C, VAL_T, VAL_G, VAL_S)),
    X3(1736, 1768, 'Jaya Prakash Malla and the Gorkha blockade', '贾亚·普拉卡什·马拉与廓尔喀封锁', 'From the accession of Jaya Prakash Malla (1736): the loss of Nuwakot (1744), the Gorkha blockade of the valley and Kinloch\'s failed relief (1767), until the Gorkha capture of Kathmandu (1768).',
       '自贾亚·普拉卡什·马拉即位（1736年）起：失努瓦科特（1744年），廓尔喀封锁谷地及金洛克救援失败（1767年），至廓尔喀攻取加德满都（1768年）止。',
       M(1.5, 1740, W, *VAL, 0.11, 72), CC(g('D', 'Trade cut by the Gorkha blockade of the valley.', '廓尔喀封锁谷地，贸易断绝。'), g('D', 'Lost Nuwakot (1744) and Kathmandu (1768) to Gorkha.', '努瓦科特（1744年）与加德满都（1768年）失于廓尔喀。'), g('B', 'Kumari Ghar built (1757); Newar arts continued.', '建库玛丽神庙（1757年）；尼瓦尔艺术延续。'), VAL_T, g('D', 'Jaya Prakash deposed and restored (1746–1750).', '贾亚·普拉卡什被废又复位（1746—1750年）。'), VAL_S))]
# --- Bhaktapur
SPEC[BHK] = [
    X3(1482, 1649, 'Raya Malla to Jagat Prakasha', '拉亚·马拉至贾加特·普拉卡沙', 'Long phase: no datable turning point of Bhaktapur\'s own is recorded in the sources read between the division and the return of Banepa. From the division of the valley (1482): the senior Malla line at Bhadgaon, the wars with Kantipur and Patan and the co-rule of Trailokya Malla, until the reincorporation of Banepa (1649).',
       '长阶段：所读资料中分裂至收回巴内帕间无巴克塔普尔自身可定年之转折。自谷地分裂（1482年）起：巴德冈之马拉长支，与坎提普尔、帕坦之战及特拉伊洛基亚·马拉之共治，至收回巴内帕（1649年）止。',
       M(2.0, 1550, W, *VAL, 0.08, 40), CC(g('B', 'Trade route east to Tibet through Banepa and Dolakha.', '经巴内帕与多拉卡东通西藏之商路。'), ORD, g('B', 'Newar temples and the royal Taleju cult at Bhadgaon.', '巴德冈之尼瓦尔神庙与王室塔莱珠崇拜。'), VAL_T, VAL_G, VAL_S)),
    X3(1649, 1769, 'Banepa to the Gorkha conquest', '收回巴内帕至廓尔喀征服', 'From the reincorporation of Banepa (1649): the reigns of Jitamitra and Bhupatindra Malla (1696–1722) with the Nyatapola temple (1702) and the palace of fifty-five windows, Ranajit Malla, until the Gorkha capture of Bhaktapur (1769).',
       '自收回巴内帕（1649年）起：吉塔米特拉与布帕廷德拉·马拉在位（1696—1722年）建尼亚塔波拉神庙（1702年）与五十五窗宫，兰吉特·马拉，至廓尔喀攻取巴克塔普尔（1769年）止。',
       M(2.3, 1700, W, *VAL, 0.09, 40), CC(ORD, g('C', 'Wars with Kantipur and Patan; held out last against Gorkha.', '与坎提普尔、帕坦交战；最后抵御廓尔喀。'), NEWAR_C, VAL_T, VAL_G, VAL_S))]
# --- Lalitpur
SPEC[LAL] = [
    X3(1620, 1717, 'Siddhi Narasimha to Riddhi Narasimha', '悉提·那罗僧诃至里迪·那罗僧诃', 'From the independence of Patan (1620): Siddhi Narasimha\'s Krishna Mandir (1637), Srinivasa Malla\'s reach to Gorkha and Tanahun, and the regency of Yogamati, until the union with Kantipur under Bhaskara Malla (1717).',
       '自帕坦独立（1620年）起：悉提·那罗僧诃建黑天神庙（1637年），斯里尼瓦萨·马拉势及廓尔喀与塔纳洪，及约加马蒂摄政，至与坎提普尔共主于巴斯卡拉·马拉（1717年）止。',
       M(1.3, 1680, W, *VAL, 0.07, 55), CC(TIB_E, ORD, NEWAR_C, VAL_T, VAL_G, VAL_S)),
    X3(1717, 1768, 'Union with Kantipur and the rule of the kajis', '与坎提普尔共主及卡吉专权', 'From the union with Kantipur under Bhaskara Malla (1717): the plague of 1717–1720, the kings of unknown ancestry, the kajis who installed and removed kings from 1745 and the kings from Kantipur, Bhaktapur and Gorkha, until the Gorkha capture of Patan (1768).',
       '自与坎提普尔共主于巴斯卡拉·马拉（1717年）起：1717—1720年之瘟疫，出身不明之诸王，1745年起废立国王之诸卡吉及自坎提普尔、巴克塔普尔与廓尔喀迎立之王，至廓尔喀攻取帕坦（1768年）止。',
       M(1.1, 1740, W, *VAL, 0.075, 68), CC(ORD, g('D', 'Lost its hill lands; taken by Gorkha (1768).', '失其山地；为廓尔喀所取（1768年）。'), g('B', 'Patan Durbar Square temples kept and endowed.', '帕坦杜巴广场诸神庙得以维护与供养。'), VAL_T, g('D', 'Kajis made and unmade kings; plague killed 20,000.', '卡吉废立国王；瘟疫死者两万。'), VAL_S))]
# --- Gorkha–Nepal
CL_N = ('Cliopatria "Nepal" polygon of {y} ({a} thousand km²).', 'Cliopatria“尼泊尔”{y}年多边形（{a}千平方公里）。')
def CN(a, y, p, pnote, ysnap, pm='estimate'):
    return M(a, y, CLIO, CL_N[0].format(y=ysnap, a=a), CL_N[1].format(y=ysnap, a=a), p, amethod='gis', acert='probable', pmethod=pm, psrc=W, pcert='disputed' if pm == 'estimate' else 'probable', pnote=pnote)
GOR = ('the Gorkha principality (the later Gorkha and Dhading districts, about 5.5 thousand km², enwiki), smaller before Ram Shah; Cliopatria\'s "Gorkha Kingdom" polygon (148 thousand km², 1588–1774) is the present-day Nepal outline and is not used (date_check).',
       '廓尔喀公国（后之廓尔喀县与达丁县，约5.5千平方公里，英文维基），拉姆·沙阿以前更小；Cliopatria“廓尔喀王国”多边形（148千平方公里，1588—1774年）为今尼泊尔轮廓，不予采用（date_check）。')
SPEC[NEP] = [
    X3(1559, 1609, 'Early Gorkha kingdom', '早期廓尔喀王国', 'From Dravya Shah\'s conquest of Liglig and Gorkha (1559): the Shah house among the Chaubisi kingdoms, dependent in some measure on Palpa, until the accession of Ram Shah (1609).',
       '自德拉维亚·沙阿攻取利格利格与廓尔喀（1559年）起：乔比塞诸国中之沙阿家族，某种程度上依附帕尔帕，至拉姆·沙阿即位（1609年）止。',
       M(2.5, 1590, W, 'part of ' + GOR[0], '其一部：' + GOR[1], 0.04, 16), CC(LIM, T_HILL, LIM, T_HILL, GOV_H, SOC_C)),
    X3(1609, 1743, 'Ram Shah to Nara Bhupal Shah', '拉姆·沙阿至纳拉·布帕尔·沙阿', 'From the accession of Ram Shah (1609): his codes of law and weights, the wars with Lamjung (1706–1718) and Nara Bhupal Shah\'s failed attack on Nuwakot (1737), until the accession of Prithvi Narayan Shah (1743).',
       '自拉姆·沙阿即位（1609年）起：其法典与度量衡，与拉姆琼之战（1706—1718年）及纳拉·布帕尔·沙阿攻努瓦科特之失败（1737年），至普里特维·纳拉扬·沙阿即位（1743年）止。',
       M(5.5, 1700, W, GOR[0], GOR[1], 0.11, 20), CC(ORD, T_HILL, ORD, T_HILL, g('B', 'Ram Shah\'s codes of law, justice and weights, proverbial in the hills.', '拉姆·沙阿之法典、司法与度量衡，名闻山地。'), SOC_C)),
    X3(1743, 1768, 'Conquests of Prithvi Narayan Shah', '普里特维·纳拉扬·沙阿之征服', 'From the accession of Prithvi Narayan Shah (1743): Nuwakot (1744), the blockade of the valley, Kirtipur (1767) and Makwanpur (1762), until the conquest of Kathmandu and Patan (1768).',
       '自普里特维·纳拉扬·沙阿即位（1743年）起：努瓦科特（1744年），封锁谷地，基尔蒂普尔（1767年）与马克万普尔（1762年），至攻取加德满都与帕坦（1768年）止。',
       M(32, 1767, W, 'Gorkha with Nuwakot, the hills around the valley and Makwanpur (estimate from enwiki "Unification of Nepal"; order of magnitude).', '廓尔喀兼努瓦科特、谷地周围山地与马克万普尔（据英文维基“尼泊尔统一”估计；数量级）。', 0.8, 25),
       CC(ORD, g('A', 'Standing gulma companies; blockade and capture of the fortified valley.', '常设古尔玛连队；封锁并攻取设防之谷地。'), ORD, g('B', 'Muskets from Banaras; standing companies on the European model.', '购自贝拿勒斯之火枪；仿欧式之常备连队。'), g('B', 'Divya Upadesh: centralised rule and a closed economy.', '《神圣训诫》：中央集权与闭关经济。'), SOC_C)),
    X3(1768, 1792, 'From the conquest of the valley to the Qing war', '自征服谷地至对清之战', 'From the conquest of the Kathmandu valley (1768): the move to Kathmandu, the conquest of the east (1772–1774), the regency of Bahadur Shah and the annexation of the Baise and Chaubisi, Kumaon (1790) and the invasions of Tibet, until the Qing army dictated peace at Betrawati (1792).',
       '自征服加德满都谷地（1768年）起：迁都加德满都，征服东部（1772—1774年），巴哈杜尔·沙阿摄政及吞并巴伊塞与乔比塞诸国、库马盎（1790年）与入侵西藏，至清军于贝特拉瓦蒂议和（1792年）止。',
       CN(192.2, 1791, 2.6, ('Population: estimate (order of magnitude; Kirkpatrick and Hamilton give no total; disputed).', '人口：估计（数量级；柯克帕特里克与汉密尔顿未给总数；有争议）。'), 1791),
       CC(g('C', 'Land assignments (jagir) paid the army; Tibet trade disrupted.', '以土地分封（贾吉尔）供养军队；对藏贸易受阻。'), g('A', 'Conquered from Sikkim to Kumaon; looted Tashilhunpo (1791).', '征服自锡金至库马盎之地；劫掠扎什伦布寺（1791年）。'), ORD, g('B', 'Standing army with locally cast cannon and muskets.', '有本地铸炮与火枪之常备军。'), g('C', 'Regencies and court massacres under child kings.', '幼主在位时之摄政与宫廷杀戮。'), SOC_C)),
    X3(1792, 1816, 'From Betrawati to Sugauli', '自贝特拉瓦蒂至苏高利', 'From the Treaty of Betrawati (1792): the tribute missions to Beijing, Rana Bahadur Shah\'s abdication and return, the mukhtiyari of Bhimsen Thapa (1806), the conquest of Garhwal (1803) and the hills to the Sutlej, until the Treaty of Sugauli (1816).',
       '自《贝特拉瓦蒂条约》（1792年）起：赴北京之朝贡使团，拉纳·巴哈杜尔·沙阿之逊位与复出，比姆森·塔帕任穆赫蒂亚尔（1806年），征服加瓦尔（1803年）及至萨特莱杰河之山地，至《苏高利条约》（1816年）止。',
       CN(227.2, 1814, 2.9, ('Population: estimate (order of magnitude; disputed).', '人口：估计（数量级；有争议）。'), 1814),
       CC(ORD, g('A', 'Ruled from the Tista to the Sutlej; held the Company at Kalunga (1814).', '统治自提斯塔河至萨特莱杰河之地；于卡伦加阻遏公司（1814年）。'), ORD, g('B', 'Bhimsen Thapa\'s arsenal and drilled regiments.', '比姆森·塔帕之军械库与操练之团。'), g('C', 'Mukhtiyar rule under a minor king; massacre of 1806.', '幼主下之穆赫蒂亚尔专政；1806年屠杀。'), SOC_C)),
    X3(1816, 1846, 'Thapa and Pande factions', '塔帕与潘德派系', 'From the Treaty of Sugauli (1816): the loss of Kumaon, Garhwal, Sikkim and the Terai, the British resident, Bhimsen Thapa\'s fall (1837) and the struggles of the Thapa and Pande factions, until the Kot massacre (1846).',
       '自《苏高利条约》（1816年）起：失库马盎、加瓦尔、锡金与特莱，英国驻节官，比姆森·塔帕之倒台（1837年）及塔帕与潘德两派之争，至军械库屠杀（1846年）止。',
       CN(149.6, 1830, 3.4, ('Population: estimate (order of magnitude; disputed).', '人口：估计（数量级；有争议）。'), 1830),
       CC(ORD, ORD, ORD, ORD, g('D', 'Court faction fights; ministers fell and were killed.', '宫廷派系相争；大臣屡被推翻与杀害。'), SOC_C)),
    X3(1846, 1951, 'Rana regime', '拉纳政权', 'From the Kot massacre (1846): the hereditary Rana prime ministers with the Shah kings as figureheads, Jung Bahadur\'s Muluki Ain (1854), the Tibetan war (1855–1856), the Shumsher coup (1885), the treaty of friendship with Britain (1923) and the abolition of slavery (1924), until the revolution of 1951.',
       '自军械库屠杀（1846年）起：世袭拉纳首相掌权、沙阿国王为虚君，忠格·巴哈杜尔颁《国法》（1854年），对藏之战（1855—1856年），舒姆舍尔政变（1885年），与英国之友好条约（1923年）及废除奴隶制（1924年），至1951年革命止。',
       CN(149.1, 1941, 6.28, ('Population: the census of 1941 (6.28 million; enwiki "Demographics of Nepal").', '人口：1941年普查（628万；英文维基“尼泊尔人口”）。'), 1890, 'census'),
       CC(ORD, g('B', 'Won the Tibetan war (1856); Gurkha troops in British service.', '胜对藏之战（1856年）；廓尔喀兵为英国效力。'), ORD, ORD, g('C', 'Rana family oligarchy; Muluki Ain code (1854).', '拉纳家族寡头统治；《国法》（1854年）。'), g('C', 'Slavery abolished 1924; few schools; sati banned 1920.', '1924年废除奴隶制；学校稀少；1920年禁萨蒂。'))),
    X3(1951, 1960, 'Transition to democracy', '民主过渡', 'Short phase: the change of government type (Ph2 a). From the revolution of 1951: the Interim Government of Nepal Act, cabinets of M. P. Koirala, Tanka Prasad Acharya and K. I. Singh, the constitution and elections of 1959 and B. P. Koirala\'s government, until King Mahendra\'s coup (December 1960).',
       '短阶段：政体变更（Ph2 a）。自1951年革命起：《尼泊尔临时政府法》，M. P. 柯伊拉腊、坦卡·普拉萨德·阿查里雅与K. I. 辛格诸内阁，1959年宪法与选举及B. P. 柯伊拉腊政府，至马亨德拉国王政变（1960年12月）止。',
       CN(148.6, 1960, 9.41, ('Population: near the census of 1961 (9.41 million; enwiki "Demographics of Nepal").', '人口：接近1961年普查（941万；英文维基“尼泊尔人口”）。'), 1955, 'derived'),
       CC(ORD, ORD, ORD, ORD, g('C', 'Short-lived cabinets; the first general election (1959).', '内阁更迭频繁；首次大选（1959年）。'), ORD)),
    X3(1960, 1990, 'Panchayat system', '评议会制度', 'From King Mahendra\'s coup (1960): the partyless Panchayat constitution (1962), land reform and the East–West Highway, the referendum of 1980, until the people\'s movement and the end of the Panchayat system (1990).',
       '自马亨德拉国王政变（1960年）起：无党派评议会宪法（1962年），土地改革与东西公路，1980年公民投票，至人民运动与评议会制度终结（1990年）止。',
       CN(148.6, 1989, 18.1, ('Population: interpolated from the censuses of 1981 (15.0 million) and 1991 (18.5 million) (enwiki).', '人口：据1981年（1500万）与1991年（1850万）普查插值（英文维基）。'), 1989, 'derived'),
       CC(ORD, ORD, ORD, ORD, g('C', 'Partyless Panchayat under royal rule.', '王权之下无党派评议会制度。'), g('C', 'Land reform; literacy and health services expanded.', '土地改革；识字与医疗服务扩展。'))),
    X3(1990, 2008, 'Constitutional monarchy and civil war', '君主立宪与内战', 'From the people\'s movement (1990): the constitution of 1990 and multiparty governments, the Maoist civil war (1996–2006), the royal massacre (2001) and Gyanendra\'s direct rule (2005–2006), until the abolition of the monarchy (2008).',
       '自人民运动（1990年）起：1990年宪法与多党政府，毛派内战（1996—2006年），王室血案（2001年）及贾南德拉直接统治（2005—2006年），至废除君主制（2008年）止。',
       CN(148.6, 2007, 26.6, ('Population: estimate for 2007 between the censuses of 2001 (23.2 million) and 2011 (26.5 million) (enwiki).', '人口：介于2001年（2320万）与2011年（2650万）普查间之2007年估计（英文维基）。'), 2007, 'derived'),
       CC(ORD, g('D', 'Civil war with the Maoists (1996–2006), some 17,000 dead.', '与毛派内战（1996—2006年），死者约一万七千。'), ORD, ORD, g('D', 'Unstable cabinets, royal coup (2005) and civil war.', '内阁不稳、王室政变（2005年）与内战。'), ORD))]
# --- Bhutan
CL_B = ('Cliopatria "Kingdom of Bhutan" polygon of {y} ({a} thousand km²; the Duars it administered in the plains are not in the polygon).', 'Cliopatria“不丹王国”{y}年多边形（{a}千平方公里；其所治平原杜阿尔诸地不在多边形内）。')
def CB(a, ysnap, y, p):
    return M(a, y, CLIO, CL_B[0].format(y=ysnap, a=a), CL_B[1].format(y=ysnap, a=a), p, dens=round(p * 1000 / a, 1), amethod='gis', acert='probable')
DZONG = g('B', 'Dzong fortress architecture and Drukpa monastic arts.', '宗堡建筑与竹巴寺院艺术。')
BHU_T = g('C', 'Militia of dzong guards with bows and matchlocks.', '持弓与火绳枪之宗堡卫兵民兵。')
BHU_S = g('C', 'Ordinary for the time: monastic levy and serf labour.', '同时代一般水平：出家征调与农奴劳役。')
SPEC[BHU] = [
    X3(1616, 1651, 'Zhabdrung Ngawang Namgyal', '夏仲阿旺朗杰', 'From the Zhabdrung\'s arrival in Bhutan (1616): the dzongs of Simtokha and Punakha, the defeat of the Tibetan invasions (c. 1629–1647) and the Battle of Five Lamas (1634), the Tsa Yig and the dual system, until his death (1651).',
       '自夏仲入不丹（1616年）起：辛托卡宗与普那卡宗，击退西藏入侵（约1629—1647年）及五喇嘛之战（1634年），《法典》与政教二元制度，至其卒（1651年）止。',
       CB(41.7, 1636, 1640, 0.12), CC(ORD, g('B', 'Repelled Tsang and Mongol–Tibetan invasions (1629–1647).', '击退藏巴汗与蒙藏之入侵（1629—1647年）。'), DZONG, BHU_T, g('B', 'Tsa Yig legal code; dual system of Je Khenpo and Desi.', '《法典》；堪布与第悉之政教二元制度。'), BHU_S)),
    X3(1651, 1728, 'Administrative integration under the Desis', '第悉治下之行政整合', 'From the Zhabdrung\'s death (1651, concealed until 1705): the Desis Tenzin Drukdra, Minjur Tempa and Tenzin Rabgye, the integration of central and eastern Bhutan, the invasion of Sikkim (1700) and the Tibetan invasion of 1714, until the civil war of 1728.',
       '自夏仲卒（1651年，隐匿至1705年）起：第悉丹增竹扎、敏珠丹巴与丹增饶杰，中部与东部不丹之整合，入侵锡金（1700年）及1714年西藏入侵，至1728年内战止。',
       CB(41.7, 1636, 1700, 0.15), CC(ORD, g('B', 'United eastern Bhutan; repelled Tibet (1714); invaded Sikkim (1700).', '统一东部不丹；击退西藏（1714年）；入侵锡金（1700年）。'), DZONG, BHU_T, g('B', 'Penlops and dzongpons under the Desi; Tenzin Rabgye\'s reforms.', '第悉之下之本洛与宗本；丹增饶杰之改革。'), BHU_S)),
    X3(1728, 1772, 'Civil conflict and Cooch Behar', '内争与库奇比哈尔', 'From the civil war of 1728: the Tibetan mediation (1730), Bhutanese control of Cooch Behar from the 1730s and its garrison there by the 1760s, and the invasion of Sikkim (1770), until the war with the Company (1772).',
       '自1728年内战起：西藏调停（1730年），1730年代起不丹控制库奇比哈尔并于1760年代驻军，及入侵锡金（1770年），至与公司之战（1772年）止。',
       CB(40.3, 1683, 1760, 0.17), CC(ORD, ORD, ORD, BHU_T, g('D', 'Civil war among the penlops; the Desi\'s authority contested.', '本洛间之内战；第悉之权威受挑战。'), BHU_S)),
    X3(1772, 1865, 'British intrusion and the Duars', '英国介入与杜阿尔诸地', 'From the war with the Company over Cooch Behar (1772): the treaty of 1774, Bogle\'s and Turner\'s missions, the Bengal Duars (1784–1842), the loss of the Assam Duars (1841) and the civil wars of the 1850s, until the Duar War and the Treaty of Sinchula (1865).',
       '自因库奇比哈尔与公司之战（1772年）起：1774年条约，博格尔与特纳之使团，孟加拉杜阿尔诸地（1784—1842年），失阿萨姆杜阿尔（1841年）及1850年代内战，至杜阿尔战争与《辛楚拉条约》（1865年）止。',
       CB(40.5, 1794, 1800, 0.2), CC(g('C', 'Revenue from the Duars and the India–Tibet trade.', '杜阿尔诸地与印藏贸易之收入。'), g('D', 'Defeated by the Company (1773, 1865); lost the Duars.', '败于公司（1773年、1865年）；失杜阿尔诸地。'), ORD, BHU_T, g('D', 'Rival Desis in Thimphu and Punakha (1850s); frequent depositions.', '廷布与普那卡并立第悉（1850年代）；屡有废立。'), BHU_S)),
    X3(1865, 1907, 'Sinchula to the hereditary monarchy', '自辛楚拉至世袭君主制', 'From the Treaty of Sinchula (1865): the British allowance for the Duars, the rise of Jigme Namgyal and his son Ugyen Wangchuck, the Battle of Changlimithang (1885) and Ugyen Wangchuck\'s part in the Younghusband mission (1904), until the end of the dual system (1907).',
       '自《辛楚拉条约》（1865年）起：英国为杜阿尔诸地给予补贴，晋美朗杰与其子乌颜旺楚克之崛起，章利米塘之战（1885年）及乌颜旺楚克参与荣赫鹏使团（1904年），至二元制度终结（1907年）止。',
       CB(40.5, 1842, 1890, 0.25), CC(ORD, g('C', 'Ugyen Wangchuck won Changlimithang (1885), ending civil war.', '乌颜旺楚克胜章利米塘之战（1885年），结束内战。'), ORD, BHU_T, g('C', 'Trongsa penlop as effective ruler over the Desi.', '通萨本洛凌驾第悉而为实际统治者。'), BHU_S))]
# --- Sikkim
SK_A = ('estimate for the kingdom of the Tista and Rangit basins with {x} (EB 1911: 2818 square miles, 7.3 thousand km², after 1890; order of magnitude).',
        '据提斯塔河与朗吉特河流域之王国兼{x}估计（《大英百科全书》1911年版：1890年后2818平方英里，7.3千平方公里；数量级）。')
def SKM(a, y, xen, xzh, p):
    return M(a, y, EBH, SK_A[0].format(x=xen), SK_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1), amethod='derived')
SIK_C = g('B', 'Nyingma monasteries (Pemayangtse, Tashiding) and Bhutia–Lepcha court culture.', '宁玛派寺院（白玛央泽、扎西岗）与布蒂亚—雷布查宫廷文化。')
SIK_G = g('C', 'Chogyal ruling through twelve kazis and Lepcha dzongpons.', '依靠十二卡齐与雷布查宗本统治之却嘉。')
SPEC[SIK] = [
    X3(1642, 1700, 'Yuksom and Rabdentse', '尤克松与拉布登孜', 'From the consecration of Phuntsog Namgyal at Yuksom (1642): the twelve dzongs, the Lho-Mon-Tsong compact of the Bhutia, Lepcha and Limbu, the move to Rabdentse (1670) and the founding of Pemayangtse, until the accession of Chakdor Namgyal (1700).',
       '自彭措南嘉于尤克松受灌顶（1642年）起：十二宗，布蒂亚、雷布查与林布之“洛门宗”盟约，迁拉布登孜（1670年）及建白玛央泽寺，至恰朵南嘉即位（1700年）止。',
       SKM(11.6, 1680, 'the Chumbi valley, the Limbu lands west of the Singalila and the Darjeeling hills', '春丕河谷、辛加利拉以西之林布地区与大吉岭山地', 0.05), CC(LIM, ORD, SIK_C, ORD, SIK_G, ORD)),
    X3(1700, 1793, 'Bhutanese and Gorkha invasions', '不丹与廓尔喀之入侵', 'From the accession of Chakdor Namgyal (1700): the Bhutanese occupation and his exile (1700–1706), the loss of the east to Bhutan, the Nepalese raids, and the Gorkha invasion and capture of Rabdentse (1788), until the return of Tsugphud Namgyal with Tibetan help (1793).',
       '自恰朵南嘉即位（1700年）起：不丹占领与其流亡（1700—1706年），东部失于不丹，尼泊尔之侵掠，及廓尔喀入侵、攻取拉布登孜（1788年），至祖普南嘉借西藏之助归国（1793年）止。',
       SKM(9.8, 1720, 'the Limbu lands and the Darjeeling hills, less the eastern tract taken by Bhutan', '林布地区与大吉岭山地，不含为不丹所取之东部', 0.05), CC(ORD, g('D', 'Overrun by Bhutan (1700) and Gorkha (1788); the Chogyal fled to Tibet.', '为不丹（1700年）与廓尔喀（1788年）所占；却嘉逃往西藏。'), SIK_C, ORD, SIK_G, ORD))]
SIK3 = X3(1793, 1817 if A1 else 1817, 'Tumlong and the Gorkha war', '通隆与廓尔喀之战', 'From the return of Tsugphud Namgyal and the move to Tumlong (1793): the lands west of the Tista held by Nepal and Sikkim\'s alliance with the Company in the Anglo-Nepalese War, until the Treaty of Titalia (1817).',
          '自祖普南嘉归国并迁通隆（1793年）起：提斯塔河以西诸地为尼泊尔所据，英尼战争中锡金与公司结盟，至《蒂塔利亚条约》（1817年）止。',
          SKM(6.6, 1800, 'the lands east of the Tista only (Hamilton)', '仅提斯塔河以东诸地（汉密尔顿）', 0.04), CC(ORD, g('D', 'Lost the lands west of the Tista to Nepal.', '提斯塔河以西诸地失于尼泊尔。'), ORD, ORD, SIK_G, ORD))
SPEC[SIK].append(SIK3)
if A1:
    SPEC[SIK].append(X3(1817, 1861, 'Titalia to Tumlong', '自蒂塔利亚至通隆', 'From the Treaty of Titalia (1817): the lands west of the Tista restored, the cession of Darjeeling (1835), the detention of Campbell and Hooker (1849) and the loss of the Terai, until the Treaty of Tumlong (1861).',
                        '自《蒂塔利亚条约》（1817年）起：提斯塔河以西诸地归还，割让大吉岭（1835年），拘押坎贝尔与胡克（1849年）及失去特莱，至《通隆条约》（1861年）止。',
                        SKM(9.6, 1820, 'the lands west of the Tista restored in 1817 and the Darjeeling hills and Terai until 1835–1849', '1817年归还之提斯塔河以西诸地，及至1835—1849年之大吉岭山地与特莱', 0.06),
                        CC(ORD, ORD, SIK_C, ORD, g('D', 'Dewan\'s rule; Chogyal absent in Tibet; British pressure.', '迪万专权；却嘉久居西藏；英国施压。'), ORD)))
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

ADDSPEC = {}
JUM_A = ('estimate for the Jumla valley kingdom with Kalikot, Mugu and Humla (present-day districts, about 13 thousand km²), without the Baise tributaries (§7b) (order of magnitude).',
         '据久姆拉河谷王国兼卡利科特、穆古与胡姆拉（今诸县，约13千平方公里）估计，不含巴伊塞纳贡诸国（§7b）（数量级）。')
ADDSPEC[JUM] = [(M(12.5, 1450, W, *JUM_A, 0.09, 7), CC(g('B', 'Salt and grain trade between western Tibet and the hills.', '西藏西部与山地间之盐粮贸易。'), g('B', 'Overlord of the Baise kingdoms, which paid it tribute.', '巴伊塞诸国之宗主，诸国向其纳贡。'), LIM, T_HILL, GOV_H, SOC_C)),
                (M(13.5, 1600, W, *JUM_A, 0.1, 7.4), CC(g('B', 'Salt and grain trade between western Tibet and the hills.', '西藏西部与山地间之盐粮贸易。'), g('B', 'Overlord of Lo and the Baise kingdoms.', '洛与巴伊塞诸国之宗主。'), g('C', 'Vikram Shahi\'s thangka (1609) and patronage of Tibetan lamas.', '维克拉姆·沙希之唐卡（1609年）及对藏地喇嘛之护持。'), T_HILL, GOV_H, SOC_C)),
                (M(13.0, 1720, W, *JUM_A, 0.11, 8.5), CC(ORD, g('C', 'Conquered by Gorkha (1789).', '为廓尔喀所征服（1789年）。'), LIM, T_HILL, GOV_H, SOC_C))]
ADDSPEC[PAL] = [(M(16.5, 1530, HAM, 'estimate for Mukunda Sen\'s realm over the southern hills from the Kali Gandaki towards Makwanpur, with Butwal and the Terai (Hamilton; order of magnitude).', '据穆昆达·森自卡利甘达基河至马克万普尔方向之南部山地疆域兼布德沃尔与特莱估计（汉密尔顿；数量级）。', 0.33, 20),
                 CC(ORD, g('B', 'Raided the Kathmandu valley (1524); ruled the southern hills.', '袭掠加德满都谷地（1524年）；统治南部山地。'), LIM, T_HILL, GOV_H, SOC_C)),
                (M(4.6, 1700, HAM, 'estimate for Palpa with Butwal (the present-day Palpa district, 1.4 thousand km², and the Butwal plain) (Hamilton; order of magnitude).', '据帕尔帕兼布德沃尔（今帕尔帕县1.4千平方公里及布德沃尔平原）估计（汉密尔顿；数量级）。', 0.12, 26),
                 CC(g('C', 'Tansen on the India–Tibet trade route.', '丹森位于印藏商路上。'), g('C', 'Supremacy over neighbouring Chaubisi; took Gulmi.', '凌驾邻近乔比塞诸国；取古尔米。'), LIM, T_HILL, GOV_H, SOC_C)),
                (M(7.4, 1790, HAM, 'estimate for Palpa with Butwal, Gulmi, Argha and Khanchi (Hamilton; order of magnitude).', '据帕尔帕兼布德沃尔、古尔米、阿尔加与坎奇估计（汉密尔顿；数量级）。', 0.19, 26),
                 CC(ORD, g('D', 'Gorkha\'s junior ally; its king detained at Kathmandu.', '廓尔喀之次要盟友；国王被拘于加德满都。'), LIM, T_HILL, GOV_H, SOC_C))]
MAK_A = ('estimate for Makwanpur with the Kirat hills and the eastern Terai to the Mahananda (Hamilton; order of magnitude).', '据马克万普尔兼基拉特山地与至马哈南达河之东部特莱估计（汉密尔顿；数量级）。')
ADDSPEC[MAK] = [(M(10.5, 1620, HAM, *MAK_A, 0.3, 29), CC(ORD, g('C', 'Lohang Sen won the Kirat country and Vijayapur.', '洛杭·森取基拉特地区与维贾亚布尔。'), g('C', 'Maithili court language and Janakpur temples.', '迈蒂利语宫廷语言与贾纳克布尔诸神庙。'), T_HILL, GOV_H, SOC_C)),
                (M(11.0, 1700, HAM, *MAK_A, 0.34, 31), CC(ORD, g('D', 'Lost Morang (c. 1730) and fell to Gorkha (1762).', '失莫朗（约1730年）并亡于廓尔喀（1762年）。'), LIM, T_HILL, GOV_H, SOC_C))]
if DOT:
    DOT_A = ('estimate for the land between the Karnali and the Mahakali without Bajhang, Bajura and Achham (the present-day Doti, Dadeldhura, Baitadi, Darchula, Kailali and Kanchanpur districts, about 12 thousand km²; order of magnitude).',
             '据卡尔纳利河与马哈卡利河间之地，不含巴章、巴久拉与阿查姆（今多蒂、达德尔杜拉、拜塔迪、达尔丘拉、凯拉利与坎昌布尔诸县，约12千平方公里；数量级）估计。')
    ADDSPEC[DOT] = [(M(12.5, 1450, W, *DOT_A, 0.12, 9.6), CC(LIM, g('C', 'Defeated the Khas Mallas; wars with the Chand kings.', '击败卡萨马拉诸王；与钱德诸王交战。'), LIM, T_HILL, GOV_H, SOC_C)),
                    (M(12.0, 1650, W, *DOT_A, 0.15, 12.5), CC(LIM, g('C', 'Raided by the Mughals (c. 1575); conquered by Gorkha (1790).', '遭莫卧儿袭掠（约1575年）；为廓尔喀所征服（1790年）。'), LIM, T_HILL, GOV_H, SOC_C))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e, (sid, v[1])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(int(x['ruler_id'][1:]) for x in d.t['rulers'])
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    if en.endswith(')') and ' (' in en and not alt_en:        # "Name (other name)": the other name goes to alt_name_* (V20)
        en, alt_en = en[:-1].split(' (', 1)
        zh, alt_zh = zh[:-1].split('（', 1)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
KING, RAJA, MDR, PM, REG = 'title.king', 'title.raja', 'title.maharajadhiraja', 'title.prime_minister_shouxiang', 'title.regent'
# --- the three Malla kingdoms (enwiki "List of Malla kings of Nepal"; "Kingdom of Kantipur"; "Kingdom of Bhaktapur")
LM = ('enwiki "List of Malla kings of Nepal"', '英文维基“尼泊尔马拉诸王列表”')
for rid, en, zh, s, e, xe, xz in [
        ('R009281', 'Ratna Malla', '拉特纳·马拉', 1482, 1520, 'son of Yaksha Malla; took Kathmandu in 1484 (LOC), the row starts at the start of the polity', '亚克沙·马拉之子；1484年取加德满都（美国国会图书馆），本行始于政权起始'),
        ('R009282', 'Surya Malla', '苏利耶·马拉', 1520, 1530, '', ''), ('R009283', 'Amara Malla (Narendra Malla)', '阿马拉·马拉（纳伦德拉·马拉）', 1530, 1560, '', ''),
        ('R009284', 'Mahendra Malla', '马亨德拉·马拉', 1560, 1574, '', ''), ('R009285', 'Sadashiva Malla', '萨达湿婆·马拉', 1574, 1583, '"Kingdom of Kantipur": 1574–1578', '“坎提普尔王国”条：1574—1578年'),
        ('R009286', 'Shivasimha Malla', '湿婆僧诃·马拉', 1583, 1620, '"Kingdom of Kantipur": 1578–1619; conquered Patan (1597)', '“坎提普尔王国”条：1578—1619年；征服帕坦（1597年）'),
        ('R009287', 'Lakshmi Narasimha Malla', '拉克希米·那罗僧诃·马拉', 1620, 1641, '', ''), ('R009288', 'Pratap Malla', '普拉塔普·马拉', 1641, 1674, '', ''),
        ('R009289', 'Nripendra Malla', '尼里彭德拉·马拉', 1674, 1680, '', ''), ('R009290', 'Parthibendra Malla', '帕尔蒂本德拉·马拉', 1680, 1687, '', ''),
        ('R009291', 'Bhupalendra Malla', '布帕伦德拉·马拉', 1687, 1700, '', ''), ('R009292', 'Bhaskara Malla', '巴斯卡拉·马拉', 1700, 1722, 'also king of Lalitpur as Mahindrasimha (1717–1722)', '亦以马欣德拉僧诃之名为拉利特普尔国王（1717—1722年）'),
        ('R009293', 'Jagajjaya Malla', '贾加贾亚·马拉', 1722, 1736, '', ''), ('R009294', 'Jaya Prakash Malla', '贾亚·普拉卡什·马拉', 1736, 1746, 'deposed', '被废'),
        ('R009295', 'Jyoti Prakash Malla', '乔蒂·普拉卡什·马拉', 1746, 1750, '', ''), ('R009296', 'Jaya Prakash Malla', '贾亚·普拉卡什·马拉', 1750, 1768, 'restored; fled at the Gorkha capture of Kathmandu and died at Pashupati (EB 1911)', '复位；廓尔喀攻取加德满都时出逃，卒于帕舒帕蒂（《大英百科全书》1911年版）')]:
    R(KAN, rid, en, zh, s, e, KING, lst=LM, x_en=xe, x_zh=xz)
for rid, en, zh, s, e, xe, xz in [
        ('R023637', 'Raya Malla', '拉亚·马拉', 1482, 1505, 'eldest son of Yaksha Malla; "Kingdom of Bhaktapur": 1482–1509', '亚克沙·马拉长子；“巴克塔普尔王国”条：1482—1509年'),
        (None, 'Bhuwana Malla', '布瓦纳·马拉', 1505, 1519, '', ''), (None, 'Prana Malla', '普拉纳·马拉', 1519, 1547, '', ''), (None, 'Vishva Malla', '维什瓦·马拉', 1547, 1560, '', ''),
        (None, 'Trailokya Malla', '特拉伊洛基亚·马拉', 1560, 1613, 'with Tribhuvana Malla and Ganga Rani as co-rulers', '与特里布瓦纳·马拉及恒河王后共治'),
        (None, 'Jagajjyoti Malla', '贾加乔蒂·马拉', 1613, 1637, '', ''), (None, 'Naresha Malla', '纳雷沙·马拉', 1637, 1643, '"Kingdom of Bhaktapur": 1637–1644', '“巴克塔普尔王国”条：1637—1644年'),
        (None, 'Jagat Prakasha Malla', '贾加特·普拉卡沙·马拉', 1643, 1672, '"Kingdom of Bhaktapur": 1644–1673; Banepa reincorporated (1649)', '“巴克塔普尔王国”条：1644—1673年；收回巴内帕（1649年）'),
        (None, 'Jitamitra Malla', '吉塔米特拉·马拉', 1672, 1696, '', ''), (None, 'Bhupatindra Malla', '布帕廷德拉·马拉', 1696, 1722, 'built the Nyatapola temple (1702)', '建尼亚塔波拉神庙（1702年）'),
        ('R023638', 'Ranajit Malla', '兰吉特·马拉', 1722, 1769, 'allowed to retire to Benares after the Gorkha conquest (EB 1911)', '廓尔喀征服后获准退居贝拿勒斯（《大英百科全书》1911年版）')]:
    R(BHK, rid, en, zh, s, e, KING, lst=LM, x_en=xe, x_zh=xz)
for rid, en, zh, s, e, xe, xz in [
        ('R023639', 'Siddhi Narasimha Malla', '悉提·那罗僧诃·马拉', 1620, 1661, 'governor of Patan for Shivasimha; went on a religious exile in 1657', '为湿婆僧诃治理帕坦；1657年出家修行'),
        (None, 'Srinivasa Malla', '斯里尼瓦萨·马拉', 1661, 1685, '"Kingdom of Lalitpur": abdicated 1687', '“拉利特普尔王国”条：1687年逊位'), (None, 'Yoga Narendra Malla', '约加·纳伦德拉·马拉', 1685, 1705, '', ''),
        (None, 'Loka Prakash Malla', '洛卡·普拉卡什·马拉', 1705, 1706, 'an infant; his mother Yogamati exercised royal powers', '幼主；其母约加马蒂行使王权'), (None, 'Indra Malla (Purandara Malla)', '因陀罗·马拉（普兰达拉·马拉）', 1706, 1709, '', ''),
        (None, 'Vira Narasimha Malla', '维拉·那罗僧诃·马拉', 1709, 1709, 'of unknown ancestry, installed by Yogamati', '出身不明，为约加马蒂所立'), (None, 'Vira Mahindra Malla', '维拉·马欣德拉·马拉', 1709, 1715, '', ''),
        (None, 'Riddhi Narasimha Malla', '里迪·那罗僧诃·马拉', 1715, 1717, '', ''), (None, 'Mahindrasimha Malla (Bhaskara Malla)', '马欣德拉僧诃·马拉（巴斯卡拉·马拉）', 1717, 1722, 'king of Kantipur; the two kingdoms remained separate', '坎提普尔国王；两国仍各自独立'),
        (None, 'Yoga Prakash Malla', '约加·普拉卡什·马拉', 1722, 1729, '', ''), (None, 'Vishnu Malla', '毗湿奴·马拉', 1729, 1745, '', ''), (None, 'Rajya Prakash Malla', '拉吉亚·普拉卡什·马拉', 1745, 1758, 'the kajis held more authority than the king', '诸卡吉之权大于国王'),
        (None, 'Vishvajit Malla', '维什瓦吉特·马拉', 1758, 1760, '', ''), (None, 'Jaya Prakash Malla', '贾亚·普拉卡什·马拉', 1760, 1761, 'king of Kantipur, installed by the kajis', '坎提普尔国王，为诸卡吉所立'),
        (None, 'Ranajit Malla', '兰吉特·马拉', 1762, 1763, 'king of Bhaktapur, installed by the kajis', '巴克塔普尔国王，为诸卡吉所立'), (None, 'Dal Mardan Shah', '达尔·马尔丹·沙阿', 1764, 1765, 'brother of Prithvi Narayan Shah, chosen by the kajis of Patan', '普里特维·纳拉扬·沙阿之弟，为帕坦诸卡吉所选'),
        ('R023640', 'Tej Narasimha Malla', '特杰·那罗僧诃·马拉', 1765, 1768, 'kept in confinement after the Gorkha conquest (EB 1911)', '廓尔喀征服后被拘禁（《大英百科全书》1911年版）')]:
    R(LAL, rid, en, zh, s, e, KING, lst=LM, x_en=xe, x_zh=xz)
# --- Gorkha–Nepal (enwiki "Gorkha kingdom", "List of monarchs of Nepal", "List of prime ministers of Nepal")
LG = ('enwiki "Gorkha kingdom"', '英文维基“廓尔喀王国”')
for rid, en, zh, s, e, xe, xz in [('R015517', 'Dravya Shah', '德拉维亚·沙阿', 1559, 1570, '', ''), ('R015518', 'Purna Shah', '普尔纳·沙阿', 1570, 1605, '', ''),
                                  ('R015519', 'Chatra Shah', '恰特拉·沙阿', 1605, 1609, '', ''), ('R015520', 'Ram Shah', '拉姆·沙阿', 1609, 1633, 'lawgiver', '立法者'),
                                  ('R015521', 'Dambar Shah', '丹巴尔·沙阿', 1633, 1645, '', ''), ('R015522', 'Krishna Shah', '克里希纳·沙阿', 1645, 1661, '', ''),
                                  ('R015523', 'Rudra Shah', '鲁德拉·沙阿', 1661, 1673, '', ''), ('R015524', 'Prithvipati Shah', '普里特维帕蒂·沙阿', 1673, 1716, '', ''),
                                  ('R015525', 'Nara Bhupal Shah', '纳拉·布帕尔·沙阿', 1716, 1743, '', '')]:
    R(NEP, rid, en, zh, s, e, RAJA, lst=LG, x_en=xe, x_zh=xz)
LN = ('enwiki "List of monarchs of Nepal"', '英文维基“尼泊尔君主列表”')
for rid, en, zh, s, e, xe, xz in [
        ('R016449', 'Prithvi Narayan Shah', '普里特维·纳拉扬·沙阿', 1743, 1775, 'king of Gorkha, then of Nepal (1768)', '廓尔喀国王，1768年起为尼泊尔国王'), ('R016450', 'Pratap Singh Shah', '普拉塔普·辛格·沙阿', 1775, 1777, '', ''),
        ('R016451', 'Rana Bahadur Shah', '拉纳·巴哈杜尔·沙阿', 1777, 1799, 'abdicated', '逊位'), ('R016452', 'Girvan Yuddha Bikram Shah', '吉尔万·尤达·比克拉姆·沙阿', 1799, 1816, '', ''),
        ('R016453', 'Rajendra Bikram Shah', '拉金德拉·比克拉姆·沙阿', 1816, 1847, 'abdicated', '逊位'), ('R016454', 'Surendra Bikram Shah', '苏伦德拉·比克拉姆·沙阿', 1847, 1881, 'under the Rana prime ministers', '处拉纳首相专权之下'),
        ('R016455', 'Prithvi Bir Bikram Shah', '普里特维·比尔·比克拉姆·沙阿', 1881, 1911, '', ''), ('R016456', 'Tribhuvan Bir Bikram Shah', '特里布万·比尔·比克拉姆·沙阿', 1911, 1950, 'went into exile in India (7 November 1950)', '流亡印度（1950年11月7日）'),
        ('R016457', 'Gyanendra Bir Bikram Shah', '贾南德拉·比尔·比克拉姆·沙阿', 1950, 1951, 'proclaimed by the Ranas, not recognised abroad', '为拉纳家族所立，未获国际承认'),
        ('R016458', 'Tribhuvan Bir Bikram Shah', '特里布万·比尔·比克拉姆·沙阿', 1951, 1955, 'restored', '复位'), ('R016459', 'Mahendra Bir Bikram Shah', '马亨德拉·比尔·比克拉姆·沙阿', 1955, 1972, '', ''),
        ('R016462', 'Birendra Bir Bikram Shah', '比兰德拉·比尔·比克拉姆·沙阿', 1972, 2001, 'killed in the royal massacre', '死于王室血案'), ('R016473', 'Dipendra Bir Bikram Shah', '迪彭德拉·比尔·比克拉姆·沙阿', 2001, 2001, 'king while in a coma (3 days)', '昏迷中为王（3日）'),
        ('R016475', 'Gyanendra Bir Bikram Shah', '贾南德拉·比尔·比克拉姆·沙阿', 2001, 2008, 'deposed by the Constituent Assembly (28 May 2008)', '为制宪会议所废（2008年5月28日）')]:
    R(NEP, rid, en, zh, s, e, KING, lst=LN, x_en=xe, x_zh=xz)
LP = ('enwiki "List of prime ministers of Nepal"', '英文维基“尼泊尔首相列表”')
R(NEP, None, 'Bahadur Shah', '巴哈杜尔·沙阿', 1785, 1794, REG, role='regent', sp='circa', ep='circa', lst=LP, x_en='Mul-Chautariya and regent for Rana Bahadur Shah; EB 1911: regent to 1795', x_zh='首席乔塔里亚，为拉纳·巴哈杜尔·沙阿摄政；《大英百科全书》1911年版：摄政至1795年')
R(NEP, None, 'Bhimsen Thapa', '比姆森·塔帕', 1806, 1837, 'title.mukhtiyar', role='effective_ruler', lst=LP, x_en='the de facto ruler of Nepal (enwiki "Kingdom of Nepal"); EB 1911: held the reins of government', x_zh='尼泊尔实际统治者（英文维基“尼泊尔王国”）；《大英百科全书》1911年版：执掌政权')
for en, zh, s, e, xe, xz in [('Jung Bahadur Rana', '忠格·巴哈杜尔·拉纳', 1846, 1856, 'from the Kot massacre (15 September 1846)', '自军械库屠杀（1846年9月15日）起'), ('Bam Bahadur Kunwar', '巴姆·巴哈杜尔·昆瓦尔', 1856, 1857, '', ''),
                             ('Jung Bahadur Rana', '忠格·巴哈杜尔·拉纳', 1857, 1877, 'second time (after Krishna Bahadur Kunwar acting, May–June 1857)', '第二次（克里希纳·巴哈杜尔·昆瓦尔于1857年5—6月代理之后）'),
                             ('Ranodip Singh Kunwar', '拉诺迪普·辛格·昆瓦尔', 1877, 1885, 'assassinated', '遇刺'), ('Bir Shumsher Jung Bahadur Rana', '比尔·舒姆舍尔·忠格·巴哈杜尔·拉纳', 1885, 1901, '', ''),
                             ('Dev Shumsher Jung Bahadur Rana', '德夫·舒姆舍尔·忠格·巴哈杜尔·拉纳', 1901, 1901, 'removed by a palace revolution (June 1901)', '为宫廷政变所逐（1901年6月）'),
                             ('Chandra Shumsher Jung Bahadur Rana', '昌德拉·舒姆舍尔·忠格·巴哈杜尔·拉纳', 1901, 1929, '', ''), ('Bhim Shumsher Jung Bahadur Rana', '比姆·舒姆舍尔·忠格·巴哈杜尔·拉纳', 1929, 1932, '', ''),
                             ('Juddha Shumsher Jung Bahadur Rana', '尤达·舒姆舍尔·忠格·巴哈杜尔·拉纳', 1932, 1945, '', ''), ('Padma Shumsher Jung Bahadur Rana', '帕德马·舒姆舍尔·忠格·巴哈杜尔·拉纳', 1945, 1948, '', ''),
                             ('Mohan Shumsher Jung Bahadur Rana', '莫汉·舒姆舍尔·忠格·巴哈杜尔·拉纳', 1948, 1951, 'prime minister of the Rana–Congress cabinet until 12 November 1951', '拉纳—大会党联合内阁首相至1951年11月12日')]:
    R(NEP, None, en, zh, s, e, PM, role='effective_ruler', lst=LP, x_en=('hereditary Rana prime minister' + (f'; {xe}' if xe else '')), x_zh=('世袭拉纳首相' + (f'；{xz}' if xz else '')))
for en, zh, s, e in [('Matrika Prasad Koirala', '马特里卡·普拉萨德·柯伊拉腊', 1951, 1952), ('Matrika Prasad Koirala', '马特里卡·普拉萨德·柯伊拉腊', 1953, 1955),
                     ('Tanka Prasad Acharya', '坦卡·普拉萨德·阿查里雅', 1956, 1957), ('Kunwar Indrajit Singh', '昆瓦尔·因德拉吉特·辛格', 1957, 1957)]:
    R(NEP, None, en, zh, s, e, PM, role='head_of_government', lst=LP)
for rid, en, zh, s, e in [('R016460', 'Subarna Shamsher Rana', '苏巴尔纳·舒姆舍尔·拉纳', 1958, 1959), ('R016461', 'Bishweshwar Prasad Koirala', '比什韦什瓦尔·普拉萨德·柯伊拉腊', 1959, 1960),
                          ('R016463', 'Krishna Prasad Bhattarai', '克里希纳·普拉萨德·巴特拉伊', 1990, 1991), ('R016464', 'Girija Prasad Koirala', '吉里贾·普拉萨德·柯伊拉腊', 1991, 1994),
                          ('R016465', 'Man Mohan Adhikari', '曼·莫汉·阿迪卡里', 1994, 1995), ('R016466', 'Sher Bahadur Deuba', '谢尔·巴哈杜尔·德乌帕', 1995, 1997),
                          ('R016467', 'Lokendra Bahadur Chand', '洛肯德拉·巴哈杜尔·昌德', 1997, 1997), ('R016468', 'Surya Bahadur Thapa', '苏里亚·巴哈杜尔·塔帕', 1997, 1998),
                          ('R016469', 'Girija Prasad Koirala', '吉里贾·普拉萨德·柯伊拉腊', 1998, 1999), ('R016471', 'Krishna Prasad Bhattarai', '克里希纳·普拉萨德·巴特拉伊', 1999, 2000),
                          ('R016472', 'Girija Prasad Koirala', '吉里贾·普拉萨德·柯伊拉腊', 2000, 2001), ('R016474', 'Sher Bahadur Deuba', '谢尔·巴哈杜尔·德乌帕', 2001, 2002),
                          ('R016477', 'Lokendra Bahadur Chand', '洛肯德拉·巴哈杜尔·昌德', 2002, 2003), ('R016478', 'Surya Bahadur Thapa', '苏里亚·巴哈杜尔·塔帕', 2003, 2004),
                          ('R016479', 'Sher Bahadur Deuba', '谢尔·巴哈杜尔·德乌帕', 2004, 2005), ('R016481', 'Girija Prasad Koirala', '吉里贾·普拉萨德·柯伊拉腊', 2006, 2008)]:
    R(NEP, rid, en, zh, s, e, PM, role='head_of_government', lst=LP, x_en='deposed by the king (1 February 2005)' if rid == 'R016479' else ('also acting head of state from 2007 under the interim constitution' if rid == 'R016481' else ''),
      x_zh='为国王所罢（2005年2月1日）' if rid == 'R016479' else ('依临时宪法自2007年兼任代理国家元首' if rid == 'R016481' else ''))
DEL('R016470', 'one continuous tenure (A.2): G. P. Koirala\'s second and third cabinets (1998–1999) are one row, R016469')
DEL('R016476', 'the king\'s direct rule (October 2002) is not a head-of-government tenure; the monarch row R016475 covers it')
DEL('R016480', 'the king\'s direct rule (2005–2006) is not a head-of-government tenure; the monarch row R016475 covers it')
# --- Bhutan (enwiki "List of rulers of Bhutan": 54 Druk Desis, rival Desis in the 1850s)
LB = ('enwiki "List of rulers of Bhutan"', '英文维基“不丹统治者列表”')
for r in [x for x in d.rulers(BHU) if int(x['ruler_id'][1:]) <= MAXR]:
    if r['ruler_id'] == 'R015742':
        R(BHU, 'R015742', 'Ngawang Namgyal', '阿旺朗杰', 1616, 1651, 'title.zhabdrung_rinpoche', lst=('enwiki "Zhabdrung Rinpoche"', '英文维基“夏仲活佛”'),
          x_en='founder; his death was concealed until 1705; the later Zhabdrungs (reincarnations) have no reign dates in the sources read (A.2) and are not listed', x_zh='开创者；其死讯隐匿至1705年；后世夏仲（转世）在所读资料中无在位年代（A.2），不列')
        continue
    d.set_ruler(r['ruler_id'], source=W, note_en=LB[0] + (': ' + r['note_en'] if r['note_en'] and not r['note_en'].startswith('enwiki') else ''),
                note_zh=LB[1] + ('：' + r['note_zh'] if r['note_zh'] and not r['note_zh'].startswith('英文') else ''))
    USED.add(r['ruler_id'])
R(BHU, None, 'Ugyen Wangchuck', '乌颜旺楚克', 1885, 1907, 'title.trongsa_penlop', role='effective_ruler', lst=('enwiki "History of Bhutan"', '英文维基“不丹历史”'),
  x_en='Penlop of Trongsa from 1882; after Changlimithang (1885) the real power over the Desis; elected Druk Gyalpo (17 December 1907)', x_zh='1882年起为通萨本洛；章利米塘之战（1885年）后凌驾第悉之实权者；1907年12月17日被推举为竹王')
# --- Sikkim (enwiki "Chogyal"; EB 1911 list)
LS = ('enwiki "Chogyal"', '英文维基“却嘉”')
for rid, en, zh, s, e, xe, xz in [('R015943', 'Phuntsog Namgyal', '彭措南嘉', 1642, 1670, 'consecrated at Yuksom; EB 1911: 1641–1670', '于尤克松受灌顶；《大英百科全书》1911年版：1641—1670年'),
                                  ('R015944', 'Tensung Namgyal', '登松南嘉', 1670, 1700, 'moved the capital to Rabdentse', '迁都拉布登孜'),
                                  ('R015945', 'Chakdor Namgyal', '恰朵南嘉', 1700, 1716, 'in exile in Tibet 1700–1706 during the Bhutanese occupation; EB 1911: 1700–1717', '不丹占领期间流亡西藏（1700—1706年）；《大英百科全书》1911年版：1700—1717年'),
                                  ('R015946', 'Gyurmed Namgyal', '久美南嘉', 1716, 1733, '', ''), ('R015947', 'Phuntsog Namgyal II', '彭措南嘉二世', 1733, 1780, '', ''),
                                  ('R015948', 'Tenzing Namgyal', '丹增南嘉', 1780, 1793, 'fled to Tibet at the Gorkha invasion (1788) and died there', '廓尔喀入侵时（1788年）逃往西藏并卒于彼'),
                                  ('R015949', 'Tsugphud Namgyal', '祖普南嘉', 1793, SIK_E, f'reigned to 1863; the row ends at the end of the polity ({SIK_E})', f'在位至1863年；本行止于政权终止（{SIK_E}年）')]:
    R(SIK, rid, en, zh, s, e, 'title.chogyal', lst=LS, x_en=xe, x_zh=xz)
# --- Jumla (enwiki "Kallala dynasty"; Alsop, Tamot and Parajuli on Vikram Shahi, read through a search extract)
LJ = ('enwiki "Kallala dynasty"', '英文维基“卡拉拉王朝”')
for en, zh, s, e, sp, ep, xe, xz in [
        ('Baliraj', '巴利拉吉', 1404, 1445, 'circa', 'exact', 'the first historical ruler of the Kalyal dynasty (perhaps also Hastiraj or Nagaraj, Alsop)', '卡利亚尔王朝首位史实统治者（或亦称哈斯蒂拉吉或纳加拉吉，阿尔索普）'),
        ('Vaksaraj', '瓦克萨拉吉', 1445, '', 'exact', '', 'son of Baliraj', '巴利拉吉之子'), ('Visesaraj', '维塞萨拉吉', 1498, 1498, 'floruit', 'floruit', 'attested 1498', '见于1498年'),
        ('Bhan Shahi', '班·沙希', 1529, 1590, 'circa', 'circa', '', ''), ('Saimal Shahi', '赛马尔·沙希', 1590, 1599, 'circa', 'exact', '', ''),
        ('Vasantaraj', '瓦桑塔拉吉', 1599, 1602, 'exact', 'exact', 'the list gives 1599–1602 also to his brother Visekaraj', '王表亦以1599—1602年属其弟维塞卡拉吉'),
        ('Visekaraj', '维塞卡拉吉', 1599, 1602, 'exact', 'exact', 'brother of Vasantaraj', '瓦桑塔拉吉之弟'),
        ('Vikram Shahi', '维克拉姆·沙希', 1602, 1631, 'exact', 'exact', '1602–1631 after Alsop, Tamot and Parajuli; enwiki to c. 1635; his dated thangka of 1609', '1602—1631年据阿尔索普、塔莫特与帕拉朱利；英文维基作至约1635年；其1609年纪年唐卡'),
        ('Bahadur Shahi', '巴哈杜尔·沙希', 1635, 1665, 'circa', 'exact', '', ''), ('Virabhadra Shahi', '维拉巴德拉·沙希', 1665, 1675, 'exact', 'exact', '', ''),
        ('Prithvipati Shahi', '普里特维帕蒂·沙希', 1676, 1719, 'exact', 'exact', '', ''), ('Suratha Shahi', '苏拉塔·沙希', 1719, 1740, 'exact', 'exact', 'the enwiki list ends here; no king is recorded for 1740–1789 in the sources read', '英文维基王表止于此；所读资料无1740—1789年之王'),
        ('Sobhan Shahi', '索班·沙希', 1789, 1789, 'floruit', 'floruit', 'king at the Gorkha conquest; led the Jumla rebellion (1793)', '廓尔喀征服时之王；领导久姆拉起事（1793年）')]:
    R(JUM, None, en, zh, s, e, RAJA, sp=sp, ep=ep, cert='disputed', lst=LJ, x_en=xe, x_zh=xz)
# --- Palpa (enwiki "Mukunda Sen", "Prithvi Pal Sen"; Hamilton)
R(PAL, None, 'Mukunda Sen', '穆昆达·森', 1518, 1553, RAJA, cert='probable', lst=('enwiki "Mukunda Sen"', '英文维基“穆昆达·森”'), alt_en='Mani Mukunda Sen', alt_zh='摩尼·穆昆达·森',
  x_en='son of Rudra Sen; raided the Kathmandu valley (1524); divided his kingdom among his sons', x_zh='鲁德拉·森之子；袭掠加德满都谷地（1524年）；分其王国于诸子')
R(PAL, None, 'Mahadatta Sen', '马哈达塔·森', 1786, 1786, RAJA, sp='floruit', ep='floruit', cert='disputed', lst=('enwiki "Prithvi Pal Sen"; Hamilton', '英文维基“普里特维·帕尔·森”；汉密尔顿'),
  x_en='successor of Mukunda Sen II (Hamilton); his daughter married to Rana Bahadur Shah (1786); the kings between Mukunda Sen I and Mukunda Sen II (Manikya, Ambar, Gandharba) are undated (A.2)', x_zh='穆昆达·森二世之继承者（汉密尔顿）；其女嫁拉纳·巴哈杜尔·沙阿（1786年）；穆昆达·森一世与二世间诸王（马尼基亚、安巴尔、甘达尔巴）无年代（A.2）')
R(PAL, None, 'Prithvi Pal Sen', '普里特维·帕尔·森', 1799, 1806, RAJA, sp='floruit', ep='exact', cert='disputed', lst=('enwiki "Prithvi Pal Sen"', '英文维基“普里特维·帕尔·森”'),
  x_en='son of Mahadatta Sen, succeeded very young (Hamilton); crowned Girvan Yuddha Bikram Shah (1799); killed at Kathmandu in April 1806 (Hamilton: June 1804)', x_zh='马哈达塔·森之子，幼年继位（汉密尔顿）；为吉尔万·尤达·比克拉姆·沙阿加冕（1799年）；1806年4月于加德满都被杀（汉密尔顿：1804年6月）')
# --- Makwanpur (enwiki "Senas of Makwanpur", "Makwanpurgadhi", "Battle of Makwanpur (1762)"; Hamilton)
LK = ('enwiki "Senas of Makwanpur"; Hamilton', '英文维基“马克万普尔森氏”；汉密尔顿')
R(MAK, None, 'Lohang Sen', '洛杭·森', 1553, '', RAJA, sp='circa', cert='disputed', lst=LK, x_en='youngest son of Mukunda Sen, who received Makwanpur (enwiki "Makwanpurgadhi"; Hamilton); his successor Raghav Sen is undated', x_zh='穆昆达·森幼子，得马克万普尔（英文维基“马克万普尔加迪”；汉密尔顿）；其继承者拉加夫·森无年代')
R(MAK, None, 'Harihar Sen', '哈里哈尔·森', 1631, 1672, RAJA, cert='disputed', lst=LK, x_en='took Gondavara from a Muslim nawab and the title Hindupati', x_zh='自穆斯林纳瓦布取贡达瓦拉，号“印度教主”')
R(MAK, None, 'Digbandhan Sen', '迪格班丹·森', '', 1762, RAJA, ep='exact', cert='disputed', lst=('enwiki "Battle of Makwanpur (1762)"', '英文维基“马克万普尔之战（1762年）”'),
  x_en='fled to Hariharpur when Makwanpur fell (21 August 1762); the kings between Harihar Sen and him (Subha Sen, Hemkarna Sen) are undated in the sources read', x_zh='马克万普尔陷落时（1762年8月21日）逃往哈里哈尔布尔；哈里哈尔·森与其间诸王（苏巴·森、赫姆卡尔纳·森）在所读资料中无年代')
# --- Doti (D2 b; enwiki "Doti", Raikas attested by year; WorldStatesmen for 1630–1790)
if DOT:
    LD = ('enwiki "Doti" (years of the Raikas\' dated records)', '英文维基“多蒂”（赖卡纪年记录之年份）')
    for en, zh, y in [('Dhir Malla', '迪尔·马拉', 1400), ('Ripu Malla', '利普·马拉', 1410), ('Anand Malla', '阿南德·马拉', 1430), ('Sansar Malla', '桑萨尔·马拉', 1442),
                      ('Kalyan Malla', '卡利安·马拉', 1443), ('Suratan Malla', '苏拉坦·马拉', 1478), ('Kriti Malla', '克里蒂·马拉', 1482), ('Prithivi Malla', '普里蒂维·马拉', 1488),
                      ('Medini Jay Malla', '梅迪尼·贾伊·马拉', 1512), ('Ashok Malla', '阿肖克·马拉', 1517), ('Raj Malla', '拉吉·马拉', 1539), ('Bhupati Malla', '布帕蒂·马拉', 1558),
                      ('Sagaram Shahi', '萨加拉姆·沙希', 1567), ('Hari Malla', '哈里·马拉', 1581)]:
        R(DOT, None, en, zh, y, y, 'title.raika', sp='floruit', ep='floruit', cert='disputed', lst=LD)
    LW = ('enwiki "Doti"; WorldStatesmen (search extract)', '英文维基“多蒂”；WorldStatesmen（搜索摘录）')
    for en, zh, s, e in [('Rudra Shahi', '鲁德拉·沙希', 1630, 1642), ('Vikram Shahi', '维克拉姆·沙希', 1642, 1671), ('Mandhata Shahi', '曼达塔·沙希', 1671, 1690), ('Raghunath Shahi', '拉古纳特·沙希', 1690, 1720),
                         ('Hari Shahi', '哈里·沙希', 1720, 1760), ('Krishna Shahi', '克里希纳·沙希', 1760, 1785), ('Deep Shahi', '迪普·沙希', 1785, 1790)]:
        R(DOT, None, en, zh, s, e, 'title.raika', cert='disputed', lst=LW, src=W + ';' + WSN)
for pid in BATCH:
    left = [r['ruler_id'] for r in d.rulers(pid) if r['ruler_id'] not in USED and int(r['ruler_id'][1:]) <= MAXR]
    assert not left, (pid, left)

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end']))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        d.add_attribute(pid, attr, val, role, start=a, end=b, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ABS, DUAL, CONS, THEO, FEU = 'gov.mon.absolute', 'gov.mon.dual', 'gov.mon.constitutional', 'gov.theocracy', 'gov.mon.feudal'
HIN, VAJ = 'rel.hinduism', 'rel.vajrayana_buddhism'
def basic(pid, govs, seats, rels, langs, eths):
    s0, e0 = span_all(pid)
    for i, (val, a, b, nen, nzh) in enumerate(govs):
        att(pid, 'government_type', val, '', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh)
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            role = x[6] if len(x) > 6 else {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
MK = ('Hereditary Malla kings with the city nobles (pradhans, kajis)', '世袭马拉国王与城中贵族（普拉丹、卡吉）')
NEWAR_REL = (HIN, None, None, 'Hindu kings (the Taleju cult) with Newar Buddhism (Vajrayana) beside it', '印度教国王（塔莱珠崇拜），旁有尼瓦尔佛教（金刚乘）')
for pid, seat, sen, szh in [(KAN, 'place.kathmandu', 'Kathmandu (Hanuman Dhoka palace)', '加德满都（哈努曼多卡宫）'), (BHK, 'place.bhaktapur', 'Bhaktapur (Bhadgaon)', '巴克塔普尔（巴德冈）'),
                            (LAL, 'place.lalitpur', 'Patan (Lalitpur)', '帕坦（拉利特普尔）')]:
    basic(pid, [(ABS, None, None, *MK)], [(seat, None, None, sen, szh)], [NEWAR_REL],
          [('lang.newar', None, None, 'Newar (Nepal Bhasa) in inscriptions and drama', '铭文与戏剧用尼瓦尔语'), ('lang.sanskrit', None, None, 'Sanskrit at court; Maithili popular at court in the 17th century (LOC)', '宫廷用梵语；17世纪迈蒂利语盛行于宫廷（美国国会图书馆）')],
          [('eth.newar', None, None, 'Newar subjects; the Malla house', '尼瓦尔臣民；马拉家族')])
basic(NEP, [(ABS, 1559, 1846, 'Hereditary Shah kings, with mukhtiyars and regents', '世袭沙阿国王，兼穆赫蒂亚尔与摄政'),
            (DUAL, 1846, 1951, 'Hereditary Rana prime ministers ruling in the name of the Shah kings', '以沙阿国王名义统治之世袭拉纳首相'),
            (CONS, 1951, 1960, 'Interim constitutional order (1951) and the constitution of 1959', '临时宪政秩序（1951年）与1959年宪法'),
            (ABS, 1960, 1990, 'Partyless Panchayat system under the king (constitution of 1962)', '国王之下无党派评议会制度（1962年宪法）'),
            (CONS, 1990, 2008, 'Constitution of 1990; the king\'s direct rule 2002 and 2005–2006 is not a separate government type here', '1990年宪法；2002年与2005—2006年国王直接统治此处不另作政体')],
      [('place.gorkha', None, 1768, 'Gorkha (Gorkha Durbar)', '廓尔喀（廓尔喀宫）'), ('place.kathmandu', 1768, None, 'Kathmandu, from 1768', '加德满都，1768年起')],
      [(HIN, None, None, 'Hindu kingdom (Asal Hindustan); Hinduism the state religion', '印度教王国（真正的印度斯坦）；印度教为国教')],
      [('lang.nepali', None, None, 'Khas (Gorkhali), renamed Nepali in 1933', '卡萨语（廓尔喀语），1933年改称尼泊尔语')],
      [('eth.thakuri', None, None, 'the Shah house (Thakuri); Rana and other Chhetri families at court', '沙阿家族（塔库里）；宫廷中之拉纳等切特里家族')])
basic(BHU, [(THEO, None, None, 'Dual system (chos srid): the Zhabdrung as head of state, the Je Khenpo and the Druk Desi', '政教二元制度：夏仲为国家元首，堪布与第悉分掌')],
      [('place.punakha', None, None, 'Punakha (winter seat; Thimphu in summer)', '普那卡（冬季驻地；夏季在廷布）')],
      [(VAJ, None, None, 'Drukpa Kagyu school as the state religion', '竹巴噶举派为国教')], [('lang.dzongkha', None, None, 'Dzongkha; Classical Tibetan (Chöke) for law and religion', '宗卡语；法律与宗教用古典藏语')],
      [('eth.ngalop', None, None, 'Ngalop of western Bhutan; the Drukpa hierarchs from Tibet', '不丹西部之阿洛人；来自西藏之竹巴高僧')])
basic(SIK, [(FEU, None, None, 'Chogyal ruling through kazis holding estates (twelve dzongs)', '以领有庄园之卡齐统治之却嘉（十二宗）')],
      [('place.yuksom', None, 1670, 'Yuksom', '尤克松'), ('place.rabdentse', 1670, 1793, 'Rabdentse', '拉布登孜'), ('place.tumlong', 1793, None, 'Tumlong', '通隆')],
      [(VAJ, None, None, 'Nyingma school (Pemayangtse); Lepcha and Limbu folk religion among the subjects', '宁玛派（白玛央泽寺）；臣民中之雷布查与林布民间信仰')],
      [('lang.sikkimese_bhutia', None, None, 'Sikkimese (Bhutia); Classical Tibetan at court', '锡金语（布蒂亚语）；宫廷用古典藏语')], [('eth.bhutia', None, None, 'the Namgyal house (Bhutia of Tibetan descent)', '南嘉家族（藏裔布蒂亚）')])
HILL = ('Hereditary rajas ruling through kajis and local chiefs', '依靠卡吉与地方首领统治之世袭罗阇')
basic(JUM, [(ABS, None, None, *HILL)], [('place.chandannath', None, None, 'Jumla valley (Chhinasim, Khalanga)', '久姆拉河谷（钦纳辛、卡兰加）')],
      [(HIN, None, None, 'Hindu kings; Buddhism in the Tibetan border lands (Vikram Shahi\'s patronage)', '印度教诸王；藏边地区之佛教（维克拉姆·沙希之护持）')], [('lang.nepali', None, None, 'Khas (Old Nepali) in the copper plates', '铜版用卡萨语（古尼泊尔语）')],
      [('eth.thakuri', None, None, 'the Kalyal house (Thakuri)', '卡利亚尔家族（塔库里）')])
basic(PAL, [(ABS, None, None, *HILL)], [('place.tansen', None, None, 'Tansen (Palpa)', '丹森（帕尔帕）')], [(HIN, None, None, 'Hindu kings', '印度教诸王')],
      [('lang.nepali', None, None, 'Khas (Old Nepali); Magar among the subjects', '卡萨语（古尼泊尔语）；臣民中有马嘉尔语')], [('eth.thakuri', None, None, 'the Sen house, claiming descent from the Senas of Bengal', '自称孟加拉森那王朝后裔之森氏家族')])
basic(MAK, [(ABS, None, None, *HILL)], [('place.makwanpur_gadhi', None, None, 'Makwanpur Gadhi', '马克万普尔堡')], [(HIN, None, None, 'Hindu kings (the Janakpur monasteries)', '印度教诸王（贾纳克布尔诸寺）')],
      [('lang.maithili', None, None, 'Maithili, the official language of the Sen kings of Makwanpur', '迈蒂利语，马克万普尔森氏诸王之官方语言')], [('eth.thakuri', None, None, 'the Sen house, claiming descent from the Senas of Bengal', '自称孟加拉森那王朝后裔之森氏家族')])
if DOT:
    basic(DOT, [(ABS, None, None, *HILL)], [('place.ajaymerukot', None, None, 'Ajaymerukot (Ajemeru); later Dipayal', '阿贾伊梅鲁科特（阿杰梅鲁）；后为迪帕亚尔', 'disputed')],
          [(HIN, None, None, 'Hindu kings', '印度教诸王')], [('lang.nepali', None, None, 'Khas (Doteli dialect) in the copper plates', '铜版用卡萨语（多蒂方言）')], [('eth.thakuri', None, None, 'the Raika house (a Katyuri branch)', '赖卡家族（迦底乌里支系）')])

d.delete_term('places', 'place.gangtok', reason='unused after S170: the Sikkim capitals before 1861 are Yuksom, Rabdentse and Tumlong (Gangtok from 1894)', source=W)

# ------------------------------------------------------------------ 7. events (§4a)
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
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, pid, role, mark):
    s_, e_ = int(d.event(eid)['start']), int(d.event(eid)['end'] or d.event(eid)['start'])
    if _in(pid, s_, e_):
        d.link_event(eid, pid, role, mark if (not mark or _ok_mark(pid, mark, s_, e_)) else '', source=W)
EVS = []
E = EVS.append
lk('E02040', BHU, 'party', 'phase')   # Bhutanese invasion of Koch Bihar (1772): marks the 1772 boundary
E(ev('Mukunda Sen\'s invasion of the Kathmandu valley', '穆昆达·森入侵加德满都谷地', 'evt.invasion', 1524, 1524, [(PAL, 'party', ''), (KAN, 'affected', ''), (BHK, 'affected', '')],
     'Mukunda Sen of Palpa invaded the Kathmandu valley (1524); the valley chronicles remember his raid, after which he withdrew.', '帕尔帕之穆昆达·森入侵加德满都谷地（1524年）；谷地编年记其袭掠，其后撤兵。', certainty='disputed'))
E(ev('Division of Mukunda Sen\'s kingdom', '穆昆达·森王国之分裂', 'evt.partition', 1553, 1553, [(PAL, 'party', 'phase'), (MAK, 'party', 'start')],
     'On Mukunda Sen\'s death (1553) his dominions were divided among his sons: Palpa, Butwal (Binayakpur), Tanahun and Makwanpur (Hamilton; enwiki).', '穆昆达·森卒（1553年），其疆域分于诸子：帕尔帕、布德沃尔（比纳亚克布尔）、塔纳洪与马克万普尔（汉密尔顿；英文维基）。', src=W + ';' + HAM, certainty='disputed'))
E(ev('Shivasimha Malla\'s conquest of Patan', '湿婆僧诃·马拉征服帕坦', 'evt.annexation', 1597, 1597, [(KAN, 'party', 'phase')],
     'Shivasimha Malla of Kantipur conquered Patan from its noble houses and united it with Kathmandu, installing his son Harihara Simha as governor (LOC: 1597; enwiki: between 1597 and 1603).', '坎提普尔之湿婆僧诃·马拉自帕坦诸贵族家族手中征服帕坦，与加德满都合一，立其子哈里哈拉·僧诃为总督（美国国会图书馆：1597年；英文维基：1597—1603年间）。', src=W + ';' + LOCM))
E(ev('Separation of Patan from Kantipur', '帕坦自坎提普尔分出', 'evt.independence', 1620, 1620, [(LAL, 'party', 'start'), (KAN, 'affected', '')],
     'On Shivasimha\'s death his grandson Siddhi Narasimha, governor of Patan, declared it independent of Kantipur, which passed to his brother Lakshmi Narasimha.', '湿婆僧诃卒，其孙、帕坦总督悉提·那罗僧诃宣布帕坦脱离坎提普尔独立，坎提普尔归其弟拉克希米·那罗僧诃。', **EX))
E(ev('Reincorporation of Banepa into Bhaktapur', '巴内帕复归巴克塔普尔', 'evt.annexation', 1649, 1649, [(BHK, 'party', 'phase')],
     'Banepa, which had broken away under Rama Malla after the division of 1482, was reincorporated into Bhadgaon (LOC: 1649).', '1482年分裂后在罗摩·马拉治下分离之巴内帕复归巴德冈（美国国会图书馆：1649年）。', src=LOCM, certainty='disputed'))
E(ev('Union of Kantipur and Patan under Bhaskara Malla', '巴斯卡拉·马拉统合坎提普尔与帕坦', 'evt.succession', 1717, 1722, [(LAL, 'affected', 'phase'), (KAN, 'party', '')],
     'Through the influence of Yogamati, Bhaskara Malla of Kantipur was proclaimed king of Patan as Mahindrasimha (1717); the two kingdoms remained separate political entities and Patan separated again on his death (1722).', '经约加马蒂之影响，坎提普尔之巴斯卡拉·马拉被拥立为帕坦国王，称马欣德拉僧诃（1717年）；两国仍为独立政治实体，其卒后帕坦再度分离（1722年）。', **EX))
E(ev('Dravya Shah\'s conquest of Gorkha', '德拉维亚·沙阿征服廓尔喀', 'evt.invasion', 1559, 1559, [(NEP, 'party', 'start')],
     'Dravya Shah, a younger son of the king of Lamjung, took Ligligkot from Dalshur Ghale with the help of local Magars and then Gorkhakot from Mansingh Khadka, founding the Gorkha kingdom.', '拉姆琼国王之幼子德拉维亚·沙阿借当地马嘉尔人之助自达尔舒尔·盖莱手中取利格利格科特，继自曼辛格·卡德卡手中取廓尔喀科特，建廓尔喀王国。', **EX))
E(ev('Battle of Nuwakot', '努瓦科特之战', 'evt.battle', 1744, 1744, [(NEP, 'party', ''), (KAN, 'affected', '')],
     'Prithvi Narayan Shah\'s first campaign took the Kantipur fort of Nuwakot by a surprise attack from three sides (26 September 1744), opening the road to the Kathmandu valley.', '普里特维·纳拉扬·沙阿首役以三面突袭攻取坎提普尔之努瓦科特堡（1744年9月26日），打开通往加德满都谷地之路。', start_month=9, start_day=26, **EX))
E(ev('Gorkha conquest of Makwanpur', '廓尔喀征服马克万普尔', 'evt.siege', 1762, 1762, [(NEP, 'party', ''), (MAK, 'affected', 'end')],
     'The Gorkhalis stormed Makwanpur Gadhi (21 August 1762) after an eight-hour battle; Digbandhan Sen fled to Hariharpur, taken in October; Mir Qasim\'s relief force was defeated (January 1763).', '廓尔喀军经八小时激战攻取马克万普尔堡（1762年8月21日）；迪格班丹·森逃往哈里哈尔布尔，10月该地亦陷；米尔·卡西姆之援军被击败（1763年1月）。', start_month=8, start_day=21, **EX))
E(ev('Gorkha conquest of the Kathmandu valley', '廓尔喀征服加德满都谷地', 'evt.annexation', 1768, 1769, [(NEP, 'party', 'phase'), (KAN, 'affected', 'end'), (LAL, 'affected', 'end'), (BHK, 'affected', 'end')],
     'After Kirtipur (1767), Prithvi Narayan Shah took Kathmandu at the Indra Jatra (September 1768) and Patan (October 1768), and Bhaktapur (14 April 1769), and made Kathmandu his capital.', '基尔蒂普尔陷落（1767年）后，普里特维·纳拉扬·沙阿于因陀罗节取加德满都（1768年9月）与帕坦（1768年10月），并取巴克塔普尔（1769年4月14日），定都加德满都。', src=W + ';' + EBH, **EX))
E(ev('Gorkha conquest of the east', '廓尔喀征服东部', 'evt.invasion', 1772, 1774, [(NEP, 'party', '')],
     'Ram Krishna Kunwar crossed the Dudh Kosi (29 August 1772) against Karna Sen of Majh Kirat and the Arun to Chainpur; Vijayapur fell (1773–1774) and the Limbu chiefs submitted.', '拉姆·克里希纳·昆瓦尔渡杜德戈西河（1772年8月29日）攻马吉基拉特之卡尔纳·森，再渡阿伦河至钱布尔；维贾亚布尔陷落（1773—1774年），林布诸首领归附。', src=W + ';' + HAM))
E(ev('Palpa–Gorkha alliance', '帕尔帕—廓尔喀同盟', 'evt.treaty', 1786, 1786, [(PAL, 'party', 'phase'), (NEP, 'party', '')],
     'Mahadatta Sen of Palpa allied with the Gorkha regent Bahadur Shah and married a daughter to Rana Bahadur Shah (January 1786); for his part in the conquests Palpa received Gulmi, Argha and Khanchi.', '帕尔帕之马哈达塔·森与廓尔喀摄政巴哈杜尔·沙阿结盟，以女嫁拉纳·巴哈杜尔·沙阿（1786年1月）；因参与征服，帕尔帕获古尔米、阿尔加与坎奇。', src=W + ';' + HAM, certainty='disputed'))
E(ev('Gorkha invasion of Sikkim', '廓尔喀入侵锡金', 'evt.invasion', 1788, 1789, [(NEP, 'party', ''), (SIK, 'affected', '')],
     'A Gorkha force of about 6,000 under Tiurar Singh took Rabdentse and the Limbu lands (1788); the Chogyal fled to Tibet while the Lepcha chief held out at Gangtok (Hamilton).', '提乌拉尔·辛格所率约六千廓尔喀军攻取拉布登孜与林布地区（1788年）；却嘉逃往西藏，雷布查首领坚守甘托克（汉密尔顿）。', src=W + ';' + HAM))
E(ev('Gorkha conquest of Jumla', '廓尔喀征服久姆拉', 'evt.invasion', 1788, 1789, [(NEP, 'party', ''), (JUM, 'affected', 'end')],
     'The Gorkha army conquered Jumla, the head of the Baise kingdoms (October 1788 or September 1789); the people of Jumla rose against Gorkha rule under Sobhan Shahi (1793).', '廓尔喀军征服巴伊塞之首久姆拉（1788年10月或1789年9月）；久姆拉人民于索班·沙希领导下反抗廓尔喀统治（1793年）。'))
E(ev('Sino-Nepalese War', '廓尔喀之役', 'evt.war', 1788, 1792, [(NEP, 'party', 'phase'), (QING, 'party', '')],
     'Nepal invaded Tibet (1788) and looted Tashilhunpo (1791); the Qing army under Fuk\'anggan advanced to Nuwakot and peace was made at Betrawati (1792), after which Nepal sent tribute missions to Beijing every five years (EB 1911).', '尼泊尔入侵西藏（1788年）并劫掠扎什伦布寺（1791年）；福康安所率清军进至努瓦科特，于贝特拉瓦蒂议和（1792年），此后尼泊尔每五年遣使赴北京朝贡（《大英百科全书》1911年版）。', src=W + ';' + EBH))
E(ev('Bhandarkhal massacre and the annexation of Palpa', '班达尔卡尔屠杀与吞并帕尔帕', 'evt.annexation', 1806, 1806, [(NEP, 'party', ''), (PAL, 'affected', 'end')],
     'After the murder of Rana Bahadur Shah (25 April 1806) Bhimsen Thapa had some fifty-five officers killed, among them Prithvi Pal Sen of Palpa, and Palpa was annexed (Hamilton dates the killing and the capture of Palpa to 1804).', '拉纳·巴哈杜尔·沙阿遇害（1806年4月25日）后，比姆森·塔帕杀官员约五十五人，帕尔帕之普里特维·帕尔·森在其中，帕尔帕被吞并（汉密尔顿将其被杀与帕尔帕被取定于1804年）。', certainty='disputed'))
E(ev('Anglo-Nepalese War', '英尼战争', 'evt.war', 1814, 1816, [(NEP, 'party', 'phase'), (UK, 'party', ''), (SIK, 'party', '')],
     'The Company declared war in November 1814; after reverses at Kalunga, Ochterlony advanced on Makwanpur and the Treaty of Sugauli (March 1816) took Kumaon, Garhwal, Sikkim and the Terai and placed a British resident at Kathmandu (EB 1911).', '公司于1814年11月宣战；卡伦加受挫后，奥克特洛尼进逼马克万普尔，《苏高利条约》（1816年3月）割取库马盎、加瓦尔、锡金与特莱，并于加德满都设英国驻节官（《大英百科全书》1911年版）。', src=W + ';' + EBH))
E(ev('Kot massacre', '军械库屠杀', 'evt.mass_atrocity', 1846, 1846, [(NEP, 'party', 'phase')],
     'Jung Bahadur Kunwar and his brothers killed the leading courtiers in the Kot (armoury) courtyard (15 September 1846), after which he ruled Nepal as prime minister (EB 1911).', '忠格·巴哈杜尔·昆瓦尔及其诸弟于军械库院中杀害主要朝臣（1846年9月15日），其后以首相身份统治尼泊尔（《大英百科全书》1911年版）。', src=W + ';' + EBH, start_month=9, start_day=15, **EX))
E(ev('Nepalese–Tibetan War (1855–1856)', '尼藏战争（1855—1856年）', 'evt.war', 1855, 1856, [(NEP, 'party', ''), (QING, 'affected', '')],
     'Jung Bahadur\'s armies defeated the Tibetans on two fronts; the Treaty of Thapathali (1856) gave Nepal an annual payment, extraterritorial rights for its subjects and a resident at Lhasa.', '忠格·巴哈杜尔之军于两线击败藏军；《塔帕塔利条约》（1856年）予尼泊尔岁币、其臣民之治外法权及驻拉萨代表。', src=W + ';' + EBH))
E(ev('Revolution of 1951', '1951年革命', 'evt.revolution', 1950, 1951, [(NEP, 'party', 'phase')],
     'King Tribhuvan took refuge in the Indian embassy (November 1950) and the Nepali Congress rose against the Ranas; the Delhi compromise ended Rana rule and the king returned (February 1951).', '特里布万国王避入印度使馆（1950年11月），尼泊尔大会党起兵反拉纳；德里妥协结束拉纳统治，国王归国（1951年2月）。'))
E(ev('King Mahendra\'s royal coup', '马亨德拉国王政变', 'evt.coup', 1960, 1960, [(NEP, 'party', 'phase')],
     'King Mahendra dismissed B. P. Koirala\'s elected government and assumed direct rule (15 December 1960), introducing the partyless Panchayat constitution (1962).', '马亨德拉国王解散B. P. 柯伊拉腊民选政府，亲政（1960年12月15日），推行无党派评议会宪法（1962年）。', start_month=12, start_day=15, **EX))
E(ev('People\'s Movement of 1990', '1990年人民运动', 'evt.revolution', 1990, 1990, [(NEP, 'party', 'phase')],
     'The Jana Andolan forced King Birendra to lift the ban on parties and accept a constitutional monarchy; the constitution of November 1990 followed.', '人民运动迫使比兰德拉国王解除党禁、接受君主立宪；1990年11月颁布宪法。', **EX))
E(ev('Nepalese Civil War', '尼泊尔内战', 'evt.civil_war', 1996, 2006, [(NEP, 'party', '')],
     'The Communist Party of Nepal (Maoist) waged a people\'s war against the monarchy (February 1996 – November 2006), ending with the Comprehensive Peace Accord; some 17,000 died.', '尼泊尔共产党（毛主义）发动反对君主制之人民战争（1996年2月—2006年11月），以《全面和平协定》告终；死者约一万七千。', **EX))
E(ev('Nepalese royal massacre', '尼泊尔王室血案', 'evt.assassination', 2001, 2001, [(NEP, 'party', '')],
     'King Birendra, Queen Aishwarya and seven other members of the royal family were shot at the Narayanhiti palace (1 June 2001); Crown Prince Dipendra, held responsible, died three days later.', '比兰德拉国王、艾西瓦尔雅王后及王室另七人于纳拉扬希蒂宫遭枪杀（2001年6月1日）；被认定为凶手之迪彭德拉王储三日后死亡。', start_month=6, start_day=1, **EX))
E(ev('Abolition of the Nepalese monarchy', '尼泊尔废除君主制', 'evt.constitution', 2008, 2008, [(NEP, 'party', 'end'), (FDRN, 'party', 'start')],
     'The Constituent Assembly at its first session declared Nepal a federal democratic republic (28 May 2008).', '制宪会议于首次会议宣布尼泊尔为联邦民主共和国（2008年5月28日）。', start_month=5, start_day=28, **EX))
E(ev('Unification of Bhutan', '不丹之统一', 'evt.unification', 1616, 1634, [(BHU, 'party', 'start'), (TSANG, 'affected', '')],
     'Ngawang Namgyal fled the Tsang ruler into western Bhutan (1616), built Simtokha Dzong (1629), subdued the Lhapa and other rival schools and, after defeating Tsang\'s invasions, united the western valleys under the Drukpa state (LOC).', '阿旺朗杰避藏巴汗入不丹西部（1616年），建辛托卡宗（1629年），降服拉巴等敌对教派，击退藏巴之入侵后，统一西部诸谷于竹巴国家之下（美国国会图书馆）。', src=W + ';' + LOCB))
E(ev('Battle of Five Lamas', '五喇嘛之战', 'evt.battle', 1634, 1634, [(BHU, 'party', ''), (TSANG, 'party', '')],
     'The Zhabdrung\'s forces defeated the army of Karma Tenkyong of Tsang and the allied Bhutanese lamas at Simtokha (1634).', '夏仲之军于辛托卡击败藏巴汗噶玛丹迥之军及与之结盟之不丹喇嘛（1634年）。', **EX))
E(ev('Mongol–Tibetan invasions of Bhutan', '蒙藏入侵不丹', 'evt.invasion', 1643, 1649, [(BHU, 'party', ''), (KHOSHUT, 'party', '')],
     'Joint Mongol–Tibetan forces of the new Ganden Phodrang regime invaded Bhutan in 1643–1644 and 1647–1649 and were defeated in the southern lowlands and at Paro (LOC).', '新立甘丹颇章政权之蒙藏联军于1643—1644年与1647—1649年入侵不丹，于南部低地与帕罗被击败（美国国会图书馆）。', src=W + ';' + LOCB))
E(ev('Bhutanese invasion of Sikkim (1700)', '不丹入侵锡金（1700年）', 'evt.invasion', 1700, 1706, [(BHU, 'party', ''), (SIK, 'affected', 'phase')],
     'Called in by Pendiongmu against her half-brother Chakdor Namgyal, the Bhutanese occupied most of Sikkim (1700–1706) while he fled to Tibet; Tibetan intervention expelled them, and Bhutan kept a tract in the east.', '应彭迪翁姆之请对付其异母弟恰朵南嘉，不丹人占据锡金大部（1700—1706年），恰朵南嘉逃往西藏；西藏干预逐之，不丹保有东部一地。', src=W + ';' + EBH))
E(ev('Bhutanese civil war of 1728–1730', '1728—1730年不丹内战', 'evt.civil_war', 1728, 1730, [(BHU, 'party', 'phase')],
     'A succession dispute between rival claimants to the Zhabdrung\'s line split the regional governors into factions; Tibet under Pholhanas mediated a settlement (1730), after which Bhutan acknowledged a nominal Tibetan and Qing suzerainty.', '夏仲世系之继承争端使各地总督分裂为派系；颇罗鼐治下之西藏居中调停（1730年），此后不丹名义上承认西藏与清朝之宗主权。', certainty='disputed'))
E(ev('Tibetan invasion of Bhutan (1714)', '西藏入侵不丹（1714年）', 'evt.invasion', 1714, 1714, [(BHU, 'party', ''), (KHOSHUT, 'party', '')],
     'Tibetan forces aided by the Mongols (Lhazang Khan) invaded Bhutan but were unable to gain control (LOC).', '蒙古（拉藏汗）协助之藏军入侵不丹，未能控制之（美国国会图书馆）。', src=W + ';' + LOCB))
E(ev('Duar War', '杜阿尔战争', 'evt.war', 1864, 1865, [(BHU, 'party', 'phase'), (UK, 'party', '')],
     'After the proclamation annexing the Bengal Duars (12 November 1864) and the Bhutanese surprise of Dewangiri, the Treaty of Sinchula (11 November 1865) ceded the eighteen Duars for an annual allowance (EB 1911).', '英国宣布兼并孟加拉杜阿尔（1864年11月12日）、不丹突袭德万吉里后，《辛楚拉条约》（1865年11月11日）割让十八杜阿尔以换取年金（《大英百科全书》1911年版）。', src=W + ';' + EBH, **EX))
E(ev('Battle of Changlimithang', '章利米塘之战', 'evt.battle', 1885, 1885, [(BHU, 'party', '')],
     'Ugyen Wangchuck, Penlop of Trongsa, defeated his rivals at Changlimithang near Thimphu, ending the civil wars of 1882–1885.', '通萨本洛乌颜旺楚克于廷布附近章利米塘击败其对手，结束1882—1885年之内战。', **EX))
E(ev('Establishment of the Bhutanese monarchy', '不丹君主制之建立', 'evt.constitution', 1907, 1907, [(BHU, 'party', 'end'), (KBHU, 'party', 'start')],
     'An assembly of monks, officials and heads of families at Punakha ended the dual system and elected Ugyen Wangchuck the first hereditary Druk Gyalpo (17 December 1907).', '僧侣、官员与家族首领于普那卡集会，终结政教二元制度，推举乌颜旺楚克为首任世袭竹王（1907年12月17日）。', start_month=12, start_day=17, **EX))
E(ev('Consecration of Phuntsog Namgyal', '彭措南嘉受灌顶', 'evt.succession', 1642, 1642, [(SIK, 'party', 'start')],
     'Three lamas from the north, west and south consecrated Phuntsog Namgyal as the first Chogyal of Sikkim at Yuksom (1642; EB 1911: 1641).', '来自北、西、南之三位喇嘛于尤克松为彭措南嘉灌顶，立为锡金首任却嘉（1642年；《大英百科全书》1911年版作1641年）。', src=W + ';' + EBH, **EX))
E(ev('Treaty of Titalia', '蒂塔利亚条约', 'evt.treaty', 1817, 1817, [(SIK, 'party', 'phase' if A1 else 'end'), (UK, 'party', '')],
     'Captain Barre Latter for the Company restored to Sikkim the lands between the Mechi and the Tista ceded by Nepal at Sugauli; the Chogyal agreed to abstain from aggression and to refer disputes with neighbours to British arbitration (February 1817).', '公司之巴雷·拉特上尉将尼泊尔于苏高利割让之梅奇河与提斯塔河间诸地归还锡金；却嘉同意不行侵略并将与邻国之争端交英国仲裁（1817年2月）。', src=W + ';' + EBH, start_month=2, **EX))
E(ev('Cession of Darjeeling', '割让大吉岭', 'evt.treaty', 1835, 1835, [(SIK, 'party', ''), (UK, 'party', '')],
     'The Chogyal granted the hill of Darjeeling to the Company as a sanatorium (1835; EB 1911: 1839), for an allowance of Rs 3,000 a year from 1841.', '却嘉将大吉岭山地让予公司作疗养地（1835年；《大英百科全书》1911年版作1839年），1841年起每年得三千卢比。', src=W + ';' + EBH))
E(ev('Treaty of Tumlong', '通隆条约', 'evt.treaty', 1861, 1861, [(SIK, 'party', 'end'), (UK, 'party', '')],
     'After the British expedition of 1860–1861, Ashley Eden and Sidkeong Namgyal signed the treaty (March 1861): an indemnity, free trade and travel, and the right of the British to intervene in Sikkim\'s internal affairs.', '英国1860—1861年远征后，阿什利·伊登与悉炯南嘉签约（1861年3月）：赔款、自由贸易与通行，英国得干预锡金内政。', start_month=3, **EX))
E(ev('Jumla\'s overlordship of Lo', '久姆拉统辖洛', 'evt.annexation', 1544, 1560, [(JUM, 'party', 'phase')],
     'The growing power of Jumla reduced the king of Lo (Mustang) to his own valley and ended its independence (c. 1544); Lo was ruled in districts under Jumla until a king was restored as Jumla\'s vassal (c. 1560).', '久姆拉日盛，将洛（木斯塘）王压缩至其本谷并终结其独立（约1544年）；洛分区受久姆拉统治，至约1560年复立国王为久姆拉藩属。', certainty='disputed'))
E(ev('End of Makwanpur\'s tribute to Darbhanga', '马克万普尔停止向达班加纳贡', 'evt.independence', 1675, 1675, [(MAK, 'party', 'phase')],
     'The Sen kings of Makwanpur, tributary to the Rajas of Darbhanga, ceased to be subordinate to them (1675).', '向达班加罗阇纳贡之马克万普尔森氏诸王不再从属之（1675年）。', certainty='disputed'))
if DOT:
    E(ev('Husain Khan\'s raid on Doti', '侯赛因汗袭掠多蒂', 'evt.invasion', 1575, 1575, [(DOT, 'affected', 'phase'), (MUGHAL, 'party', '')],
         'Husain Khan, Akbar\'s commander at Lucknow, attacked the Raika capital Ajemeru for its treasures, took some towns and returned to Lucknow (Badauni).', '阿克巴驻勒克瑙之将领侯赛因汗为财宝攻击赖卡都城阿杰梅鲁，取数城后返勒克瑙（巴道尼）。', certainty='disputed'))
    E(ev('Gorkha conquest of Doti', '廓尔喀征服多蒂', 'evt.battle', 1790, 1790, [(NEP, 'party', ''), (DOT, 'affected', 'end')],
         'The Gorkhali army defeated the Doti forces at Nari-Dang on the Seti, with Dumrakot as the Doti base; the Raika fled to Pilibhit.', '廓尔喀军于塞蒂河畔纳里-当击败以杜姆拉科特为基地之多蒂军；赖卡逃往皮利比特。'))

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Other Baise and Chaubisi kingdoms of Nepal', '尼泊尔其他巴伊塞与乔比塞诸国', 1400, 1790, 'filter', NEP,
   'About 40 hereditary hill kingdoms at once in the western and central hills of Nepal (Kaski, Tanahun, Parbat, Gulmi, Argha, Khanchi, Musikot, Isma, Dhurkot, Bhirkot, Garahun, Paiyun, Satahun, Rising, Ghiring, Nuwakot, Pyuthan, Dang, Sallyana, Rukum, Jajarkot, Dailekh, Dullu, Bajhang, Bajura, Achham, Thalahara and others): F1 applies, and under R3 a only Jumla, Palpa and Makwanpur pass F3 by holding other hill states as tributaries; most were annexed by Gorkha between 1744 and 1810, some kept as vassal rajyas to 1961 (S151 C143; S170)',
   '尼泊尔西部与中部山地同时并存之约四十个世袭山地小国（卡斯基、塔纳洪、帕尔巴特、古尔米、阿尔加、坎奇、穆西科特、伊斯玛、杜尔科特、比尔科特、加拉洪、派云、萨塔洪、里辛、吉林、努瓦科特、皮乌坦、当、萨利亚纳、鲁昆、贾贾尔科特、代莱克、杜卢、巴章、巴久拉、阿查姆、塔拉哈拉等）：适用F1，依R3 a仅久姆拉、帕尔帕与马克万普尔以统辖他国为纳贡者而通过F3；多数于1744—1810年间为廓尔喀所并，部分作为藩属保留至1961年（S151 C143；S170）')
XC('Kingdom of Lamjung', '拉姆琼王国', 1500, 1782, 'filter', NEP,
   'The Shah house\'s parent kingdom (Yasho Brahma Shah, Narahari Shah) and a leader of the Chaubisi in the wars with Gorkha (1706–1718), annexed in 1782: no tributary hill state or rule well beyond its own valley is dated in the sources read (R3 a, F3; S151 test; S170)',
   '沙阿家族之母国（亚绍·布拉马·沙阿、纳拉哈里·沙阿），与廓尔喀之战（1706—1718年）中乔比塞诸国之首，1782年被吞并：所读资料中无其统辖他国为纳贡者或统治远超本谷之纪年记载（R3 a，F3；S151检验；S170）')
XC('Kingdom of Lo (Mustang)', '洛王国（木斯塘）', 1380, 1795, 'defer', NEP,
   'Founded by Ame Pal (c. 1380); its hegemony over the neighbouring Tibetan-speaking valleys ended when Jumla reduced it (c. 1544–1560), after which it was Jumla\'s and from 1795 Nepal\'s vassal (nominal end 2008). Its independent period c. 1380–1544 may pass F3, but the Tibetan sources on it were not read (S151 C144 test; S170)',
   '阿梅·帕尔所建（约1380年）；久姆拉压缩之（约1544—1560年）而其对邻近藏语诸谷之霸权终结，此后为久姆拉、1795年起为尼泊尔之藩属（名义终止2008年）。其约1380—1544年之独立时期或可通过F3，然未读相关藏文资料（S151 C144检验；S170）', src=W + ';' + WSN)
XC('Sen kingdom of Vijayapur (Morang, Chaudandi)', '维贾亚布尔森氏王国（莫朗、乔丹迪）', 1730, 1774, 'filter', MAK,
   'The eastern branch of the Makwanpur Sens in Morang and the Kirat hills (Chaudandi, c. 1730; Kamdatt, Karna Sen), nominal overlords of the Limbu chiefs, until the Gorkha conquest (1773–1774): before c. 1730 part of Makwanpur; afterwards no tributary state held in fact (R3 a, F3; S151 test; S170)',
   '马克万普尔森氏之东支，据莫朗与基拉特山地（乔丹迪，约1730年；卡姆达特、卡尔纳·森），为林布诸首领名义上之宗主，至廓尔喀征服（1773—1774年）：约1730年前为马克万普尔之一部；其后无实际统辖之纳贡国（R3 a，F3；S151检验；S170）', src=W + ';' + HAM + ';' + WSN)
XC('Limbuwan (the ten Limbu kingdoms)', '林布万（十林布王国）', 1600, 1774, 'i1', NEP,
   'Ten Limbu chiefdoms (Thibong Yakthung) under the nominal overlordship of the Sen kings of Vijayapur, without standing common institutions acting externally (I5, v1.12); annexed by Gorkha (1774) under a treaty of autonomy (S151 C145; S170)',
   '十林布酋长领（十林布议会）处维贾亚布尔森氏名义宗主之下，无对外行动之常设共同机构（I5，v1.12）；依自治条约为廓尔喀所并（1774年）（S151 C145；S170）')
XC('Simhas of Patan', '帕坦僧诃家族', 1519, 1597, 'defer', LAL,
   'A feudal house of Patan: Vishnu Simha ousted the other noble houses (by 1519), ignored the monarchy and ruled Patan as an independent kingdom, his sons and Purandara Simha after him, until Shivasimha of Kantipur conquered it (1597); "the nature of the sovereignty of Patan is still a topic of discussion among scholars" (enwiki): deferred (S170)',
   '帕坦之封建家族：毗湿奴·僧诃逐其他贵族家族（1519年以前），不奉君主，以帕坦为独立王国统治，其子与普兰达拉·僧诃继之，至坎提普尔之湿婆僧诃征服之（1597年）；“帕坦主权之性质学界仍有争论”（英文维基）：暂缓（S170）', src=W + ';' + LOCM)
XC('Kingdom of Banepa', '巴内帕王国', 1482, 1649, 'defer', BHK,
   'The fourth kingdom of the division of 1482 (Rana Malla); EB 1911 knows one raja who died without issue, enwiki says it was soon annexed by or submitted to Bhaktapur, LOC that it broke away until reincorporated into Bhadgaon in 1649: the sources conflict (S170)',
   '1482年分裂之第四国（拉纳·马拉）；《大英百科全书》1911年版仅知一王且无嗣，英文维基称其旋为巴克塔普尔所并或归附，美国国会图书馆称其分离至1649年复归巴德冈：资料相互矛盾（S170）', src=W + ';' + EBH + ';' + LOCM)
if A2:
    XC('Kingdom of Doti (Raikas)', '多蒂王国（赖卡）', 1238, 1790, 'filter', NEP,
       'The Raika kings of Doti, a Katyuri branch attested from 1238 (Nagi Malla) and conquered by Gorkha (1790): enwiki says the land between the Karnali and the Ramganga came under the Raikas, but Bajhang, Bajura and Achham in that land were Baise kingdoms of their own and no tributary state of Doti is dated in the sources read (R3 a, F3; S151 C139 test; S170 D2 a)',
       '多蒂之赖卡诸王，迦底乌里支系，自1238年（纳吉·马拉）有据，1790年为廓尔喀所征服：英文维基称卡尔纳利河与拉姆甘加河间之地归赖卡，然该地之巴章、巴久拉与阿查姆各为巴伊塞之国，所读资料中无多蒂纳贡国之纪年记载（R3 a，F3；S151 C139检验；S170 D2 a）', src=W + ';' + WSN)

# ------------------------------------------------------------------ 9. flags (§7c, strict; see notes/scripts/s170_flag_check.py)
d.add_flag(NEP, start=1962, end=2008, commons_file='Flag of Nepal.svg', evidence='official', source=W, name_en='Flag of Nepal', name_zh='尼泊尔国旗', certainty='probable',
           note_en='The double-pennon flag with the moon and sun, its construction fixed in Schedule 1 of the constitution of 16 December 1962; earlier double-pennon flags with faces on the moon and sun are not recorded (no dated attested design read).',
           note_zh='绘有月亮与太阳之双三角旗，其作图法载于1962年12月16日宪法附表一；此前月日带面孔之双三角旗不予记录（未读到有纪年之有据图式）。')

# ------------------------------------------------------------------ 10. administrations (W10)
AD = [('Sikkim under British protection', '英国保护下之锡金', 'protectorate', SIK_E, 1947, UK, SIK, 'probable',
       'The Kingdom of Sikkim\'s nominal continuation (native polity P00836): ' + ('the Treaty of Tumlong (1861)' if A1 else 'the Treaty of Titalia (1817) and the Treaty of Tumlong (1861)') + ', the Political Officer at Gangtok from 1889 and the Convention of Calcutta (1890), until Indian independence (S170).',
       '锡金王国之名义延续（本土政权P00836）：' + ('《通隆条约》（1861年）' if A1 else '《蒂塔利亚条约》（1817年）与《通隆条约》（1861年）') + '，1889年起甘托克之政治专员及《加尔各答条约》（1890年），至印度独立（S170）。'),
      ('Sikkim under the Dominion of India', '印度自治领下之锡金', 'protectorate', 1947, 1950, DOM, SIK, 'probable',
       'The standstill arrangements with the Dominion of India (1947–1950) (S170).', '与印度自治领之维持现状安排（1947—1950年）（S170）。'),
      ('Sikkim, protectorate of India', '印度保护国锡金', 'protectorate', 1950, 1975, IND, SIK, 'probable',
       'The Indo-Sikkimese Treaty (5 December 1950) gave India Sikkim\'s defence, external affairs and communications, until the referendum and merger into India (16 May 1975) (S170).',
       '《印锡条约》（1950年12月5日）将锡金之国防、外交与交通交予印度，至公民投票并入印度（1975年5月16日）（S170）。')]
for name_en, name_zh, typ, s, e, adm, native, cert, note_en, note_zh in AD:
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes='IND', certainty=cert,
                         source=W + ';' + EBH, note_en=note_en, note_zh=note_zh, native_polity_id=native)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
d.set_crosswalk(KAN, 'Kathmandu', relation='part', wikidata='Q3037', source=CLIO,
                note_en='Snapshots 1202–1761 (0.66 thousand km², the whole valley): the Malla dynasty (P00556) to 1482, then this polity with Bhaktapur and Lalitpur (date_check)', note_zh='快照1202—1761年（0.66千平方公里，全谷地）：至1482年为马拉王朝（P00556），其后为本政权与巴克塔普尔、拉利特普尔（date_check）')
d.set_crosswalk(NEP, 'Gorkha Kingdom', relation='part', wikidata='Q3332217', source=CLIO,
                note_en='Snapshots 1588–1787 drawn with the present-day Nepal outline (148–149 thousand km² from 1588; 92 thousand from 1775) and overlapping "Nepal" from 1775: not used for areas (date_check)', note_zh='快照1588—1787年以今尼泊尔轮廓绘制（1588年起148—149千平方公里；1775年起92千），且1775年起与“尼泊尔”重叠：面积不予采用（date_check）')
d.set_crosswalk(NEP, 'Nepal', relation='part', wikidata='Q837', source=CLIO,
                note_en='Snapshots 1775–2008 (57–227 thousand km²) of this polity; 2008–2024 the Federal Democratic Republic of Nepal (P01352)', note_zh='本政权之快照1775—2008年（57—227千平方公里）；2008—2024年为尼泊尔联邦民主共和国（P01352）')
d.set_crosswalk(BHU, 'Kingdom of Bhutan', relation='part', wikidata='Q917', source=CLIO,
                note_en='Snapshots 1636–1907 (40–42 thousand km²) of this polity; from 1907 the Kingdom of Bhutan (P01054); the Duars are not drawn', note_zh='本政权之快照1636—1907年（40—42千平方公里）；1907年起为不丹王国（P01054）；未绘杜阿尔诸地')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchor compared: #6 Western Qin (typical small state)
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
