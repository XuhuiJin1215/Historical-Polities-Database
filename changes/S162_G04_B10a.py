"""S162 — S3-G04-B10a: Bengal, Mithila and the Himalaya, c. 1100–1773. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S162-G04-B10a.md. Template: changes/S161_G04_B9.py. South Asia Rules R1–R7 a (standards v1.49).
B10 was split by Xuhui (W6, 2026-11-15: measured about 317 ruler rows and 44–48 phases): B10a here, B10b (the Northeast) next.

Batch: the Karnats of Mithila (P00498), the Khasa Kingdom (P00479), the Malla dynasty (P00556), the Khalji dynasty of Bengal
(P00557), the Bengal Sultanate (P00656) and its Muhammad Shahi–Karrani restoration (P01377), the Kamata Kingdom (P00597) and the
Koch dynasty (P00771); adds: Koch Hajo and (D3 a) the Sultanate of Lakhnauti and the Sonargaon Sultanate, (D4 b) the Oiniwars.
Records: (D4 a) the Oiniwars (i5_v3); tests Mallabhum (i5_v3), Bastar (i4) and the Chero chieftaincy of Palamu (i5_v3).
Administrations (W10): (D6 a) Koch Bihar under the Mughals 1609–1658; Cooch Behar under British protection 1773–1949.

Switches (recommendation first; see the report):
  D1 Khalji dynasty of Bengal, end: 'a' 1227 (Nasir al-Din Mahmud, son of Iltutmish, took Bengal; the revolt of Daulat Shah and
     Balka Khalji, 1229–1231, as the nominal end) | 'b' spans 1204–1227 and 1229–1231 with a gap for the Delhi governorship.
  D2 Bengal Sultanate, start: 'a' 1339 (Alauddin Ali Shah's proclamation at Lakhnauti; Ilyas Shah, his officer and foster-brother,
     killed him and took the same kingdom in 1342: an internal takeover, R2 v1.11) | 'b' 1352 (Ilyas Shah's unification, legacy).
  D3 Two Bengal sultanates not in the S151 plan: 'a' add the Sultanate of Lakhnauti (1287–1324: Bughra Khan's house and Shamsuddin
     Firuz Shah's) and the Sonargaon Sultanate (1338–1352: Fakhruddin Mubarak Shah and Ikhtiyaruddin Ghazi Shah) | 'b' not added
     (carried to a later screen).
  D4 Oiniwars of Mithila (S151 C105): 'a' record i5_v3 (feudatories who "owed allegiance to Delhi", installed by Firuz Shah Tughluq
     and Ibrahim Shah of Jaunpur, with only brief independent years: EI 32) | 'b' add as a polity 1353–1526.
  D5 Khasa Kingdom, end: 'a' c. 1391 (Abhaya Malla, the last king attested over the whole kingdom) | 'b' c. 1358 (Prithvi Malla, the
     last king in the Tibetan chronicles).
  D6 Koch dynasty, Mughal vassalage: 'a' a dependency gap 1609–1658 (Lakshmi Narayan's submission in person to Islam Khan until
     Pran Narayan's declaration of independence) and a gap 1661–1663 (Mir Jumla's occupation) | 'b' the occupation gap only.

Run from the repo root:  python changes/S162_G04_B10a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S162_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S162')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
KAR, KHA, MAL, KHB, BEN, BNR, KAM, KOC = ('P00498', 'P00479', 'P00556', 'P00557', 'P00656', 'P01377', 'P00597', 'P00771')
LEGACY = [KAR, KHA, MAL, KHB, BEN, BNR, KAM, KOC]
DEL, MUG, SUR, JAU, SEN, PALE, KPAL, AHO, TRI, MRU, GAJ, EGA, KAN, BHK, LAL, BHU, GUG, MING, KCH, TIB = (
    'P00562', 'P00782', 'P00791', 'P00682', 'P00488', 'P00312', 'P00371', 'P01380', 'P00694', 'P00709', 'P00713', 'P00494',
    'P01386', 'P01387', 'P01388', 'P00821', 'P01532', 'P00664', 'P00291', 'P01063')
UK, INDU = 'P00859', 'P01122'
TAG = ('S3-G04-B10a (S162): ', 'S3-G04-B10a（S162）：')
KB_E = 1227                                   # Khalji Bengal end of span 1
BN_S = 1339 if A2 else 1352
KH_E = 1391 if A5 else 1358

# ------------------------------------------------------------------ sources
for args in [
        ('chi3_bengal', 'W. Haig (ed.), The Cambridge History of India, vol. 3: Turks and Afghans (1928), ch. XI "The kingdom of Bengal" (read at cristoraul.org)', 'https://cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/Turks-and-Afghans/11-HISTORY-OF-INDIA-THE-KINGDOM-OF-BENGAL.html', DATE,
         'Read: Nasir al-Din Mahmud (Bughra Khan) died in 1291; Kaikaus died in 1302; Shams al-Din Firuz reigned until his death in 1318, when his sons Shihab al-Din Bughra and Ghiyas al-Din Bahadur contended; Ghiyas al-Din Tughluq carried Bahadur captive to Delhi (1324); Fakhr al-Din Mubarak Shah assumed the royal title at Sonargaon after Bahram Khan\'s death (1336) and disappears in 1349; Ala al-Din Ali Shah proclaimed king at Lakhnawati in 1339 and moved the capital to Pandua; Iliyas killed him and became king (1345 in this older reckoning); Ikhtiyar al-Din Ghazi Shah expelled from Sonargaon in 1352; Firuz Tughluq recognised Bengal\'s independence (December 1356); the dates of the kings to Ghiyas al-Din Mahmud, whose capital Sher Khan sacked (6 April 1538); Humayun at Gaur (1539)'),
        ('ei32_oinvar', 'D. C. Sircar, article on inscriptions of the Oinvar kings of Mithila, Epigraphia Indica 32 (1957–1958), pp. 444–447 (read at jainqq.org and whatisindia.com)', 'https://whatisindia.com/inscriptions/epigraphica_indica/vol32_1957-1958/sircar181.html', DATE,
         'Read: Kamesvara and Bhogisvara obtained rulership from Firuz Shah Tughluq, Kirtisimha from Ibrahim Shah of Jaunpur; the Oinvars owed allegiance to Delhi and sometimes had to submit to Jaunpur and Bengal; as feudatories they were not expected to issue coins in their own names; Sivasimha and Bhairavasimha aspired to independence and a few gained temporary independence; Ganesvara killed c. 1371; Sivasimha ruling Tirhut in 1411, defeated and taken to Delhi; Lakhima 12 years, Padmasimha, Visvasadevi 12 years'),
        ('asianart_khasa', 'asianart.com, articles on the art of the Khasa Mallas (read through search extracts)', 'https://www.asianart.com/articles/vikram_shahi/index.html', DATE,
         'Read through search extracts: in the early 13th century the Khasa kings become historical with Kracalla, the first to leave a surviving contemporary record (copper plate of 1223); Prithvimalla, the last fully documented king, ruled between 1338 and 1358; Abhayamalla appears briefly in at least one inscription and not in the Tibetan chronicles'),
        ('ons_coochbehar', 'Oriental Numismatic Society, Information Sheet 10, on the coinage of Cooch Behar (read through a search extract)', 'https://orientalnumismaticsociety.org/archive/IS_010.pdf', DATE,
         'Read through a search extract: Lakshmi Narayan declared himself a vassal of the Mughals (1596); in 1661 the Mughals occupied the capital for two years, striking coins in Aurangzeb\'s name at Alamgirnagar, and withdrew in 1663; Pran Narayan returned from Bhutan; the Bhutanese invaded in 1772'),
        ('banglapedia_mirjumla', 'Banglapedia, "Mir Jumla" (read through a search extract)', 'https://en.banglapedia.org/index.php/Mir_Jumla', DATE,
         'Read through a search extract: Koch Behar was a vassal state, but Raja Pran Narayan took advantage of the war of succession and shook off his allegiance; Mir Jumla occupied Koch Behar in about a month and a half (1661); Mir Jumla died on 30 March 1663'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places, languages, peoples, titles)
for tid, lat, lon, qid, title in [('place.sinja_valley', '29.398', '81.996', 'Q7524492', 'Sinja Valley'), ('place.simraungadh', '26.8894', '85.1169', 'Q21013701', 'Simraungadh'),
                                  ('place.kamatapur', '26.032', '89.484', 'Q5587133', 'Gosanimari')]:
    d.set_term('places', tid, lat=lat, lon=lon, wikidata=qid, source=W, reason=f'coordinates and QID from the English Wikipedia API ({title}; S162)')
d.recode_term('places', 'place.gaur', 'place.lakhnauti', reason='the same city (Gauḍa), called Lakhnauti by the sultans and Gaur later; merged as a duplicate (S154 practice; S162)', source=W)
d.set_term('places', 'place.lakhnauti', note_en='Gauḍa, called Lakhnauti by the sultans of Bengal and Gaur from the 15th century; capital of the Khaljis, the sultans of Lakhnauti and, from about 1450, of the Bengal Sultanate',
           note_zh='高达城，孟加拉诸苏丹称勒克瑙蒂，15世纪起称高尔；哈尔吉、勒克瑙蒂诸苏丹及约1450年起孟加拉苏丹国之都', source=W, reason='Gaur merged into this term (S162)')
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.pandua', 'Pandua', '潘杜阿', 'Pandua (Malda)', '潘杜阿（马尔达）', 'IND', '25.14', '88.153', 'Q7130759', 'Firuzabad-Pandua, capital of the Bengal Sultanate from Alauddin Ali Shah to about 1450 (the Adina Mosque)', '菲鲁扎巴德—潘杜阿，自阿拉丁·阿里沙至约1450年孟加拉苏丹国之都（阿迪纳清真寺）'),
        ('place.sonargaon', 'Sonargaon', '索纳尔冈', 'Sonargaon', '索纳尔冈', 'BGD', '23.6475', '90.5978', 'Q3350313', 'Capital of eastern Bengal and of Fakhruddin Mubarak Shah\'s sultanate; second seat of Ghiyasuddin Azam Shah', '东孟加拉与法赫鲁丁·穆巴拉克沙苏丹国之都；吉亚斯丁·阿扎姆沙之第二驻地'),
        ('place.tanda', 'Tanda', '坦达', 'Tanda (Malda)', '坦达（马尔达）', 'IND', '25.15', '87.75', 'Q25586686', 'Capital of the Karrani sultans from 1565; the site was later washed away by the Ganges', '1565年起卡拉尼诸苏丹之都；其址后为恒河冲毁'),
        ('place.bhaktapur', 'Bhaktapur', '巴克塔普尔', 'Bhaktapur', '巴克塔普尔', 'NPL', '27.6722', '85.4278', 'Q843138', 'Bhaktapur (Khwopa), the main royal seat of the early Malla kings (Tripura palace)', '巴克塔普尔（科沃帕），早期摩腊诸王之主要驻地（特里普拉宫）'),
        ('place.darbhanga', 'Darbhanga', '达尔彭加', 'Darbhanga', '达尔彭加', 'IND', '26.17', '85.9', 'Q1136189', 'Second capital of the Karnats under Gangadeva', '伽伽提婆时迦尔纳塔之第二都城'),
        ('place.cooch_behar', 'Koch Bihar', '库奇比哈尔', 'Cooch Behar', '库奇比哈尔', 'IND', '26.3242', '89.451', '', 'Guriahati on the Torsa (Koch Bihar town), seat of the Koch Bihar rajas from Rup Narayan (1693) (hand point)', '托尔萨河畔之古里亚哈蒂（库奇比哈尔城），鲁普·那罗延（1693年）起库奇比哈尔诸罗阇之驻地（手定坐标）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
if not A4:
    d.add_term('places', id='place.sugauna', en='Sugauna', zh='苏高纳', modern_en='Sugauna (Madhubani)', modern_zh='苏高纳（马图巴尼）', country='IND', source=W,
               note_en='Village seat of the Oiniwar kings, who gave the dynasty its other name (Sugauna dynasty)', note_zh='奥伊尼瓦尔诸王所居之村，王朝别名苏高纳王朝由此而来', lat='26.4067', lon='86.2178', wikidata='Q134654723')
d.add_term('languages', id='lang.maithili', en='Maithili', zh='迈蒂利语', parent='lang.indo_aryan', level='language', iso639_3='mai', glottocode='mait1250', source=W)
d.add_term('languages', id='lang.assamese', en='Assamese', zh='阿萨姆语', parent='lang.indo_aryan', level='language', iso639_3='asm', glottocode='assa1263', source=W,
           note_en='Includes Early Assamese (Kamatapuri), the court language of Durlabhnarayan\'s and Nara Narayan\'s poets', note_zh='含早期阿萨姆语（卡马塔普里语），杜尔拉巴那罗延与那罗·那罗延宫廷诗人所用')
if not A4:
    d.add_term('ethnic_groups', id='eth.maithil', en='Maithil', zh='迈蒂利（印度-雅利安）', parent='eth.indo_aryan', level='people', source=W,
               note_en='The Maithili-speaking people of Mithila (Tirhut)', note_zh='弥提罗（蒂鲁特）之迈蒂利语民族')
d.add_term('ethnic_groups', id='eth.koch', en='Koch', zh='科奇', parent='eth.sino_tibetan_peoples', level='people', source=W,
           note_en='The Koch (Koch-Rajbongshi) of western Assam and north Bengal, of Bodo-Garo speech in origin', note_zh='阿萨姆西部与北孟加拉之科奇（科奇—拉杰邦什）人，原操博多—加罗语')
d.add_term('titles', id='title.hazrat_i_ala', en='Hazrat-i-Ala', zh='至尊', gender='m', source=W,
           note_en='"Most exalted": the style of Sulaiman Khan Karrani, who did not take the title of sultan and had the khutba read for Akbar', note_zh='意为“至尊”：苏莱曼汗·卡拉尼不称苏丹，呼图白为阿克巴诵读时所用之称号')

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(KAR, enwiki='Karnats of Mithila', wikidata='Q12418527', present_day_codes='IND;NPL', founder_en='Nānyadeva', founder_zh='那尼耶提婆', source=W)
d.set_polity(KHA, enwiki='Khasa Kingdom', wikidata='Q11980573', present_day_codes='NPL;CHN;IND', founder_en='Nāgarāja', founder_zh='那伽罗阇', source='enwiki;asianart_khasa')
d.set_polity(MAL, enwiki='Malla dynasty (Nepal)', wikidata='Q2366229', present_day_codes='NPL', founder_en='Arideva Malla', founder_zh='阿里提婆·摩腊', source=W)
d.set_polity(KHB, enwiki='Khalji dynasty (Bengal)', wikidata='Q110823783', present_day_codes='IND;BGD', founder_en='Muḥammad Bakhtiyār Khaljī', founder_zh='穆罕默德·巴赫提亚尔·哈尔吉', source=W)
d.set_polity(BEN, enwiki='Bengal Sultanate', wikidata='Q4083686', present_day_codes='BGD;IND',
             founder_en='ʿAlāʾ al-Dīn ʿAlī Shāh' if A2 else 'Shams al-Dīn Ilyās Shāh', founder_zh='阿拉丁·阿里沙' if A2 else '沙姆斯丁·伊利亚斯沙', source='enwiki;chi3_bengal')
d.set_polity(BNR, enwiki='Karrani dynasty', wikidata='Q6373352', present_day_codes='IND;BGD', founder_en='Shams al-Dīn Muḥammad Shāh (Muḥammad Khān Sūr)', founder_zh='沙姆斯丁·穆罕默德沙（穆罕默德汗·苏尔）', source=W)
d.set_polity(KAM, enwiki='Kamata Kingdom', wikidata='Q3932032', present_day_codes='IND;BGD', founder_en='Sandhyā', founder_zh='桑提耶', source=W)
d.set_polity(KOC, enwiki='Koch dynasty', wikidata='Q6424771', present_day_codes='IND;BGD', founder_en='Biśva Siṃha', founder_zh='毗湿婆·辛哈', source=W)
for pid, en, zh, s, e, nen, nzh in [
        (KAR, 'Karnata dynasty', '卡尔纳塔王朝', '', '', 'The kings of Tirhut from Nanyadeva, of Karnata (south Indian) origin', '那尼耶提婆起之蒂鲁特诸王，出自卡尔纳塔（南印度）'),
        (KHA, 'Khasa Malla kingdom', '卡萨马拉王国', '', '', 'The Malla kings of western Nepal (not the Mallas of the Kathmandu valley)', '尼泊尔西部之摩腊诸王（非加德满都谷地之摩腊）'),
        (KHA, 'Yatse', '亚泽', '', '', 'The Tibetan name (Ya rtse) of the kingdom in the chronicles', '编年史中该王国之藏文名（Ya rtse）'),
        (MAL, 'Early Malla dynasty', '早期摩腊王朝', '', '', 'The Malla kings of the whole Kathmandu valley before its division (1482)', '谷地分裂（1482年）前统治整个加德满都谷地之摩腊诸王'),
        (BNR, 'Muhammad Shahi dynasty', '穆罕默德沙希王朝', 1554, 1564, 'The house of Muhammad Khan Sur', '穆罕默德汗·苏尔之家族'),
        (BNR, 'Karrani dynasty', '卡拉尼王朝', 1564, 1576, 'The Afghan Karrani sultans', '卡拉尼阿富汗诸苏丹'),
        (KOC, 'Kamata Kingdom (Koch)', '卡马塔王国（科奇）', 1515, 1581, 'The Koch kings styled themselves Kamateshvara, lords of Kamata', '科奇诸王自称卡马塔之主'),
        (KOC, 'Koch Bihar', '库奇比哈尔', '', '', 'The western Koch kingdom after the division of 1581', '1581年分裂后之西部科奇王国')]:
    d.add_name(pid, 'alternative', en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
for r in d.t['polity_names']:                 # the Ilyas Shahi name row starts with Ilyas Shah's seizure of Lakhnauti
    if r['polity_id'] == BEN and r['name_en'] == 'Ilyas Shahi dynasty' and r['start'] == '1352' and A2:
        r['start'] = '1342'; d._touch('polity_names'); d._note('set_name', BEN, 'Ilyas Shahi dynasty: start 1352 -> 1342 (Ilyas Shah\'s seizure of Lakhnauti; S162 D2 a)', 'enwiki;chi3_bengal')
if A2:
    d.add_name(BEN, 'historiographic', 'Sultanate of Lakhnauti (Alauddin Ali Shah)', '勒克瑙蒂苏丹国（阿拉丁·阿里沙）', start=1339, end=1342, source='enwiki;chi3_bengal',
               note_en='Alauddin Ali Shah\'s kingdom at Lakhnauti and Pandua before Ilyas Shah', note_zh='伊利亚斯沙之前阿拉丁·阿里沙在勒克瑙蒂与潘杜阿之王国')

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='', ep='', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
# Karnats of Mithila
sspan(KAR, 1097, 1324, 'enwiki',
      'the Karnata kingdom of Mithila (Tirhut), counted from 1097, when Nanyadeva, a commander of Karnata origin in the service of the Palas, "took the land" (Simraungadh pillar, 10 July 1097) and made himself independent as Pala power waned, through the invasion of the Kalachuri Yashahkarna (c. 1122–1124), Gangadeva\'s pargana revenue system and his second capital at Darbhanga, Narasimhadeva\'s troubled reign beside the Senas and the Ghurids, and the court of Harisimhadeva and his minister Candeshvara, to Ghiyath al-Din Tughluq\'s capture of Simraungadh (1324), when Harisimhadeva fled to the hills. ' + TIER('A', 'first contemporary record the Simraungadh pillar inscription of Nanyadeva (1097).', '最早同时代记载为那尼耶提婆之辛姆朗加德石柱铭文（1097年）。')[0],
      '弥提罗（蒂鲁特）之卡尔纳塔王国，自1097年起计，时卡尔纳塔出身、仕于波罗王朝之将领那尼耶提婆“取得其地”（辛姆朗加德石柱，1097年7月10日），乘波罗势衰而自立，经迦拉丘里之耶舍迦尔那入侵（约1122—1124年）、伽伽提婆之帕尔加纳税制与达尔彭加第二都城、那罗僧诃提婆在犀那与古尔之间之动荡统治，及诃利僧诃提婆与其大臣旃德湿婆罗之宫廷，至吉亚斯丁·图格鲁克攻取辛姆朗加德（1324年），诃利僧诃提婆遁入山地止。' + TIER('A', '', '最早同时代记载为那尼耶提婆之辛姆朗加德石柱铭文（1097年）。')[1], ep='')
# Khasa Kingdom
KHT = TIER('A', 'first contemporary record the copper plate of Kracalla (Baleshwar, Kumaon, 1223), in the first half of the span; the earlier kings are known from the genealogy of Prithvi Malla\'s Dullu pillar (1357) and the Tibetan chronicles.',
           '最早同时代记载为克拉恰拉之铜板（库马盎之巴雷什瓦尔，1223年），在本政权年代之前半；更早诸王见于普利提维·摩腊之杜卢石柱（1357年）所列世系与藏文编年。')
KHB_ = ('through Kracalla\'s conquests in Kumaon (1223), Ashokachalla\'s grants at Bodh Gaya (1255, 1278) as "emperor of the Khasas", the raids into the Kathmandu valley (from 1287), Ripu Malla\'s pilgrimage to Lumbini and the valley (1312) and the reign of Prithvi Malla, under whom the kingdom held Guge, Purang and western Nepal from Dullu to Kaskikot (inscriptions of 1356–1357)',
        '经克拉恰拉征服库马盎（1223年）、阿育恰拉以“卡萨众王之王”之名于菩提伽耶施地（1255、1278年）、入寇加德满都谷地（1287年起）、利普·摩腊朝礼蓝毗尼与谷地（1312年）及普利提维·摩腊之治——其时王国据古格、普兰与尼泊尔西部，自杜卢至卡斯基果德（1356—1357年铭文）')
KHE = (('to Abhaya Malla, the last king attested over the whole kingdom (c. 1376–1391), after whom it broke up into the Baise principalities (S162 D5 a). ', '至阿跋耶·摩腊——最后见于记载统治全国之王（约1376—1391年）——止，此后王国分裂为巴伊塞诸邦（S162 D5 a）。')
       if A5 else
       ('to the death of Prithvi Malla (c. 1358), the last king in the Tibetan chronicles (S162 D5 b). Nominal end: c. 1391 (Abhaya Malla, attested briefly in an inscription, before the kingdom broke up into the Baise principalities). ',
        '至普利提维·摩腊之卒（约1358年）——藏文编年所载之末王——止（S162 D5 b）。名义终止：约1391年（阿跋耶·摩腊，短暂见于一铭文，其后王国分裂为巴伊塞诸邦）。'))
sspan(KHA, 1100, KH_E, 'enwiki;asianart_khasa',
      'the Khasa Malla kingdom of the Karnali basin with its capital at Semja (Sinja), counted from c. 1100, the date Petech and Tucci give to its founder Nagaraja (Javeshvara), who came from Ngari and set up his capital at Semja (a narrative tradition about a possibly historical founder, kept under v1.16), ' + KHB_[0] + ', ' + KHE[0] + 'Traditional (nominal) start: c. 1050 (enwiki: "around the 11th century"). ' + KHT[0],
      '卡尔纳利河流域之卡萨摩腊王国，都塞姆贾（辛贾），自约1100年起计，此为伯戴克与图齐所定其开国者那伽罗阇（贾维什瓦拉）之年代，其自阿里来，立都塞姆贾（关于可能真实之开国者之叙事传统，按v1.16保留），' + KHB_[1] + '，' + KHE[1] + '传统（名义）起始：约1050年（英文维基：“约11世纪”）。' + KHT[1],
      cert='disputed', sp='circa', ep='circa')
# Malla dynasty
sspan(MAL, 1201, 1482, 'enwiki',
      'the early Malla kingdom of the Kathmandu valley, counted from 1201, when Arideva took the title Malla, through the earthquake of 1255, the joint rule of the Bhonta and Tripura houses (1258), the Khasa raids (1287–1335) and Ripu Malla\'s overlordship display (1312), Shamsuddin Ilyas Shah\'s raid (1349), the regency of Devaladevi and the reunification and legal reforms of Jayasthiti Malla (1382–1395), to the death of Yaksha Malla (1482), after which the valley was divided among his sons into the kingdoms of Kantipur, Bhaktapur and Lalitpur (and Banepa). ' + TIER('A', 'first contemporary record colophons and inscriptions dated in the Nepal era from Arideva\'s reign (the Gopalarajavamsavali is late 14th century).', '最早同时代记载为阿里提婆在位时以尼泊尔纪年所记之题记与铭文（《牧牛王族谱》为14世纪末）。')[0],
      '加德满都谷地之早期摩腊王国，自1201年阿里提婆称摩腊起计，经1255年大地震、彭塔与特里普拉两家共治（1258年）、卡萨入寇（1287—1335年）与利普·摩腊之示威宗主（1312年）、沙姆斯丁·伊利亚斯沙之袭掠（1349年）、德瓦拉德维之摄政及阇耶悉提·摩腊之统一与法典改革（1382—1395年），至耶乞叉·摩腊之卒（1482年）止，其后谷地为其诸子分为加德满都（康提普尔）、巴克塔普尔、拉利特普尔（及巴内帕）诸国。' + TIER('A', '', '最早同时代记载为阿里提婆在位时以尼泊尔纪年所记之题记与铭文（《牧牛王族谱》为14世纪末）。')[1], ep='exact')
# Khalji dynasty of Bengal
KBT = TIER('A', 'first contemporary record the Tabaqat-i Nasiri of Minhaj al-Siraj (1260), who visited Lakhnauti in 1242, and the coins of Iwaz.', '最早同时代记载为1242年曾至勒克瑙蒂之明哈吉所著《纳西尔史话》（1260年）及伊瓦兹之钱币。')
KBB = ('the Khalji kingdom of Lakhnauti, counted from 1204, when Muhammad Bakhtiyar Khalji, a Ghurid commander, took Navadvipa and Lakhnauti from Lakshmanasena and had the khutba read in his own name, through the succession of Khalji nobles after his death (1206), the Delhi intervention of 1208, which put the Khalji Iwaz in charge as a vassal (an overlord\'s choice among the Khalji leaders, investiture), Ali Mardan\'s assumption of the title of sultan (1210) and the independent reign of Iwaz as Sultan Ghiyath al-Din (1212–1227), with his fleet, embankments and roads, ',
       '勒克瑙蒂之哈尔吉王国，自1204年起计，时古尔将领穆罕默德·巴赫提亚尔·哈尔吉自罗乞什摩那犀那手中取那婆提波与勒克瑙蒂，以己名诵读呼图白，经其卒后（1206年）哈尔吉诸贵族相继，1208年德里干预——令哈尔吉人伊瓦兹以藩臣身份执掌（宗主于哈尔吉首领中择立，属授封）——阿里·马尔丹称苏丹（1210年）及伊瓦兹称苏丹吉亚斯丁之独立统治（1212—1227年）——其水师、堤防与道路——')
if A1:
    sspan(KHB, 1204, 1227, 'enwiki',
          KBB[0] + 'to Nasir al-Din Mahmud, son of Iltutmish, who defeated and killed Iwaz and took Bengal for Delhi (1227; S162 D1 a). Nominal end: 1231 (the revolt of Daulat Shah and Balka Khalji, 1229–1231, suppressed by Iltutmish). No independent source on the end could be read. ' + KBT[0],
          KBB[1] + '至伊勒图特米什之子纳西尔丁·马哈茂德败杀伊瓦兹、为德里取孟加拉（1227年；S162 D1 a）止。名义终止：1231年（道拉特沙与巴尔卡·哈尔吉之叛，1229—1231年，为伊勒图特米什所平）。未能读到关于终止之独立来源。' + KBT[1], ep='exact')
else:
    sspan(KHB, 1204, 1231, 'enwiki',
          KBB[0] + 'to Nasir al-Din Mahmud\'s conquest (1227); after his death Daulat Shah and Balka Khalji took power at Lakhnauti (1229–1231) until Iltutmish defeated them (S162 D1 b). No independent source on the end could be read. ' + KBT[0],
          KBB[1] + '至纳西尔丁·马哈茂德之征服（1227年）；其卒后道拉特沙与巴尔卡·哈尔吉于勒克瑙蒂掌权（1229—1231年），至伊勒图特米什败之（S162 D1 b）。未能读到关于终止之独立来源。' + KBT[1], ep='exact')
    d.add_gap(KHB, last_year=1227, resume_year=1229, source=W, reason_en='Nasir al-Din Mahmud governed Bengal for Delhi (1227–1229)')
    d.set_span(KHB, 2, start=1229, end=1231, start_precision='', end_precision='', certainty='disputed', source=W,
               note_en='After a gap (1227–1229: Nasir al-Din Mahmud, son of Iltutmish, governed Bengal for Delhi), Daulat Shah, styled Shahanshah Ala al-Din, and then Balka Khalji ruled at Lakhnauti on their own account until Iltutmish marched on Bengal and Balka was defeated and killed (1231; S162 D1 b).',
               note_zh='经中断（1227—1229年：伊勒图特米什之子纳西尔丁·马哈茂德为德里治理孟加拉）后，称“众王之王阿拉丁”之道拉特沙及其后之巴尔卡·哈尔吉自主统治勒克瑙蒂，至伊勒图特米什进军孟加拉，巴尔卡战败被杀（1231年；S162 D1 b）。')
# Bengal Sultanate
BNT = TIER('A', 'first contemporary record the coins of Alauddin Ali Shah and Ilyas Shah (from 1339–1342) and Ibn Battuta\'s account of Bengal (1346).', '最早同时代记载为阿拉丁·阿里沙与伊利亚斯沙之钱币（1339—1342年起）及伊本·白图泰之孟加拉记述（1346年）。')
BNB = ('Ilyas Shah\'s unification of Lakhnauti, Satgaon and Sonargaon (1352), the wars with Firuz Shah Tughluq at Ekdala (1353–1354, 1359), after which Delhi recognised Bengal\'s independence, the Ilyas Shahi sultans at Pandua (Sikandar Shah\'s Adina Mosque, Azam Shah\'s embassies to Ming China), the House of Ganesha (1414–1435), the restored Ilyas Shahis, who moved the capital to Gaur (c. 1450), the Abyssinian sultans (1487–1494) and the Hussain Shahis (1494–1538), who conquered Kamata and Chittagong, to Sher Shah Suri\'s sack of Gaur (1538)',
       '伊利亚斯沙统一勒克瑙蒂、萨德冈与索纳尔冈（1352年），与菲鲁兹·沙·图格鲁克战于埃克达拉（1353—1354、1359年）——此后德里承认孟加拉独立——潘杜阿之伊利亚斯沙希诸苏丹（西坎达尔沙之阿迪纳清真寺、阿扎姆沙遣使明朝），加内沙家族（1414—1435年），迁都高尔（约1450年）之复辟伊利亚斯沙希，阿比西尼亚诸苏丹（1487—1494年）及征服卡马塔与吉大港之侯赛因沙希（1494—1538年），至舍尔沙·苏里劫掠高尔（1538年）止')
if A2:
    sspan(BEN, 1339, 1538, 'enwiki;chi3_bengal',
          'the Sultanate of Bengal, counted from 1339 (S162 D2 a), when Alauddin Ali Shah, the war minister of the Delhi governor Qadar Khan, proclaimed himself king at Lakhnauti and moved the capital to Pandua; Ilyas Shah, his foster-brother and officer, killed him and took the kingdom (1342; 1345 in CHI III), an internal takeover (R2 v1.11), through ' + BNB[0] + '. Humayun\'s brief occupation of Gaur (1538–1539) is the Mughal–Sur war, not a return of the sultanate. ' + BNT[0],
          '孟加拉苏丹国，自1339年起计（S162 D2 a），时德里总督卡达尔汗之兵部大臣阿拉丁·阿里沙于勒克瑙蒂自立为王，迁都潘杜阿；其义兄弟兼部将伊利亚斯沙杀之而取其国（1342年；《剑桥印度史》第3卷作1345年），属国内掌权（R2 v1.11），经' + BNB[1] + '。胡马雍短暂占领高尔（1538—1539年）属莫卧儿与苏尔之战，非苏丹国复归。' + BNT[1], ep='exact')
else:
    sspan(BEN, 1352, 1538, 'enwiki;chi3_bengal',
          'the Sultanate of Bengal, counted from 1352 (S162 D2 b), when Ilyas Shah, king at Lakhnauti and Pandua since he killed Alauddin Ali Shah (1342), took Sonargaon and united Bengal, through ' + BNB[0][BNB[0].index('the wars'):] + '. Nominal start: 1339 (Alauddin Ali Shah\'s proclamation at Lakhnauti, whose kingdom Ilyas Shah took in 1342). ' + BNT[0],
          '孟加拉苏丹国，自1352年起计（S162 D2 b），时自杀阿拉丁·阿里沙（1342年）起即为勒克瑙蒂与潘杜阿之王之伊利亚斯沙取索纳尔冈而统一孟加拉，经' + BNB[1][BNB[1].index('与菲鲁兹'):] + '。名义起始：1339年（阿拉丁·阿里沙于勒克瑙蒂自立，1342年其国为伊利亚斯沙所取）。' + BNT[1], ep='exact')
# Bengal Sultanate (Muhammad Shahi and Karrani)
sspan(BNR, 1554, 1576, 'enwiki;chi3_bengal',
      'the restored Bengal Sultanate, counted from 1554, when Muhammad Khan Sur, the Sur governor of Bengal, declared his independence on the death of Islam Shah Suri as Sultan Shams al-Din Muhammad Shah, through his sons (Ghiyath al-Din Bahadur Shah II and Jalal al-Din), the seizure of power by the Afghan Taj Khan Karrani (1564), Sulaiman Khan Karrani\'s move to Tanda (1565) and conquest of Orissa (1568), with the khutba read for Akbar (nominal suzerainty, I1), and Daud Khan Karrani\'s war with the Mughals (Tanda lost 1574, Tukaroi and the Treaty of Cuttack 1575), to the battle of Rajmahal (12 July 1576), where Daud was captured and executed. A new polity, not a restoration of P00656: the house of Muhammad Khan Sur did not descend from the earlier sultans and returned after 16 years of Sur rule (§3.3). ' + TIER('A', 'first contemporary record the coins of Muhammad Shah and the Akbarnama.', '最早同时代记载为穆罕默德沙之钱币与《阿克巴纳玛》。')[0],
      '复立之孟加拉苏丹国，自1554年起计，时苏尔之孟加拉总督穆罕默德汗·苏尔于伊斯兰沙·苏里死时独立，称苏丹沙姆斯丁·穆罕默德沙，经其诸子（吉亚斯丁·巴哈杜尔沙二世与贾拉勒丁），阿富汗人塔吉汗·卡拉尼夺权（1564年），苏莱曼汗·卡拉尼迁都坦达（1565年）、征服奥里萨（1568年）——呼图白为阿克巴诵读（名义宗主，I1）——及达乌德汗·卡拉尼与莫卧儿之战（1574年失坦达，1575年图卡罗伊之战与卡塔克条约），至拉杰默哈尔之战（1576年7月12日）达乌德被俘处死止。此为新政权，非P00656之复辟：穆罕默德汗·苏尔之家族非前代苏丹后裔，且于苏尔统治16年后方立（§3.3）。' + TIER('A', '', '最早同时代记载为穆罕默德沙之钱币与《阿克巴纳玛》。')[1], ep='exact')
# Kamata Kingdom
sspan(KAM, 1257, 1498, 'enwiki',
      'the Kamata kingdom of western Kamarupa, counted from c. 1257, when Sandhya, ruler of Kamarupanagara, withstood the invasion of Malik Ikhtiyar al-Din Yuzbak of Lakhnauti, who was killed, and moved his capital west to Kamatapur, styling himself Kamateshvara, through the usurpation of the minister Pratapdhvaj (fl. 1321), the division between Durlabhnarayan and Dharmanarayan, the court poets of Durlabhnarayan and Indranarayan, the usurpation of the Bhuyan Arimatta after Sikandar Shah\'s invasion, and the Khen kings Niladhvaj, Chakradhvaj and Nilambar, to Alauddin Husain Shah\'s capture of Kamatapur (1498). The chronology before the Khens rests on later traditions; the rulers took power inside the same kingdom (R2 v1.11). ' + TIER('A', 'first contemporary record the Tabaqat-i Nasiri on Yuzbak\'s campaign against the Rai of Kamrud (1257).', '最早同时代记载为《纳西尔史话》所载尤兹巴克征伐迦摩缕波罗阇（1257年）。')[0],
      '迦摩缕波西部之卡马塔王国，自约1257年起计，时迦摩缕波城之统治者桑提耶抵御勒克瑙蒂之马利克·伊赫蒂亚尔丁·尤兹巴克入侵（尤兹巴克战死），西迁都卡马塔普尔，自称卡马塔之主，经大臣普拉塔普特瓦阇篡位（1321年见于记载）、杜尔拉巴那罗延与达摩那罗延之分治、杜尔拉巴那罗延与因陀罗那罗延之宫廷诗人、西坎达尔沙入侵后布扬阿里马塔之篡位，及肯王朝尼拉特瓦阇、恰克拉特瓦阇与尼兰巴拉诸王，至阿拉丁·侯赛因沙攻取卡马塔普尔（1498年）止。肯王朝以前之年代据后世传统；诸统治者皆于同一王国内掌权（R2 v1.11）。' + TIER('A', '', '最早同时代记载为《纳西尔史话》所载尤兹巴克征伐迦摩缕波罗阇（1257年）。')[1], cert='disputed', sp='circa', ep='exact')
# Koch dynasty
KOT = TIER('A', 'first contemporary record the coins of Nara Narayan (1555) and the Akbarnama.', '最早同时代记载为那罗·那罗延之钱币（1555年）与《阿克巴纳玛》。')
KO1 = ('the Koch kingdom of Kamata, counted from 1515, when Bisu (Biswa Singha), having united the Koch tribes and subdued the Baro-Bhuyans from about 1509, proclaimed himself king of Kamata between the Karatoya and the Barnadi, through the zenith under Nara Narayan and his brother and general Chilarai (the Ahom war of 1562–1563, the campaigns against the Kacharis, Manipur, Jaintia, Tripura and Sylhet, the patronage of Sankardev), the division of 1581, when Raghudev took the east as Koch Hajo, and the reign of Lakshmi Narayan in Koch Bihar, ',
       '卡马塔之科奇王国，自1515年起计，时毕苏（毗湿婆·辛哈）统一科奇诸部、约1509年起平定巴罗-布扬诸地主后，于卡拉托亚河与巴尔纳迪河之间自立为卡马塔王，经那罗·那罗延及其弟兼统帅奇拉莱之鼎盛（1562—1563年阿洪之战，征卡恰里、曼尼普尔、贾因蒂亚、特里普拉与锡尔赫特，护持商羯罗提婆），1581年拉古提婆取东部为科奇哈约之分裂，及拉克什米·那罗延在库奇比哈尔之统治，')
KOE = ('Pran Narayan\'s return after Mir Jumla withdrew (1663) and his pact with Shaista Khan (1664), with tribute to the Mughals while the rajas kept their own wars (with the Mughal faujdars of Rangpur, 1711, and with Bhutan), the Bhutanese domination of the court from 1765, when Bhutan\'s envoy governed and Bhutan chose among the princes of the house (investiture), to the treaty of 5 April 1773, by which Dharendra Narayan accepted the East India Company\'s protection and paid tribute in return for its help against Bhutan (I2, R7 a). Nominal end: 1949 (the princely state of Cooch Behar merged into India)',
       '1663年米尔·朱木拉撤军后普兰·那罗延复归，1664年与沙伊斯塔汗议和——向莫卧儿纳贡而罗阇仍自行征战（1711年与兰格布尔之莫卧儿军政长官、及与不丹之战）——1765年起不丹控制宫廷，其使节执政并于本家王子中择立（属授封），至1773年4月5日条约——达伦陀罗·那罗延接受东印度公司保护并纳贡以换取其助抗不丹（I2，R7 a）——止。名义终止：1949年（库奇比哈尔土邦并入印度）')
if A6:
    sspan(KOC, 1515, 1773, 'enwiki;ons_coochbehar;banglapedia_mirjumla',
          KO1[0] + 'to his submission in person to Islam Khan, the Mughal subahdar of Bengal (1609; S162 D6 a), after which he fought only beside the Mughals and was held at their camp, a dependency gap until 1658. ' + KOT[0],
          KO1[1] + '至其亲赴孟加拉莫卧儿总督伊斯兰汗处归附（1609年；S162 D6 a）止，此后其仅随莫卧儿出征，并被留于莫卧儿营中，至1658年为依附中断。' + KOT[1], ep='exact')
    d.add_gap(KOC, last_year=1609, resume_year=1658, source='enwiki;ons_coochbehar', reason_en='dependency gap: Mughal vassalage (S162 D6 a)')
    d.add_gap(KOC, last_year=1661, resume_year=1663, source='enwiki;ons_coochbehar;banglapedia_mirjumla', reason_en='Mir Jumla\'s occupation of Koch Bihar')
    d.set_span(KOC, 2, start=1658, end=1661, start_precision='', end_precision='', certainty='probable', source='enwiki;banglapedia_mirjumla',
               note_en='After a dependency gap (1609–1658: Lakshmi Narayan submitted in person to Islam Khan in 1609 and he and his successors fought only in Mughal campaigns, while their own government of Koch Bihar went on), Pran Narayan shook off his allegiance in the Mughal war of succession, invaded Mughal Bengal and occupied Kamrup (1658), until Mir Jumla invaded Koch Bihar (1661).',
               note_zh='经依附中断（1609—1658年：拉克什米·那罗延于1609年亲赴伊斯兰汗处归附，此后其与继承者仅随莫卧儿出征，而库奇比哈尔之自治照旧）后，普兰·那罗延于莫卧儿继承战争中摆脱臣属，入侵莫卧儿孟加拉并占领迦摩缕波（1658年），至米尔·朱木拉入侵库奇比哈尔（1661年）止。')
    d.set_span(KOC, 3, start=1663, end=1773, start_precision='', end_precision='exact', certainty='probable', source='enwiki;ons_coochbehar',
               note_en='After a gap (1661–1663: Mir Jumla occupied Koch Bihar, renamed it Alamgirnagar and struck coins in Aurangzeb\'s name), ' + KOE[0] + '.',
               note_zh='经中断（1661—1663年：米尔·朱木拉占领库奇比哈尔，改名阿拉姆吉尔纳加尔，以奥朗则布之名铸钱）后，' + KOE[1] + '。')
else:
    sspan(KOC, 1515, 1773, 'enwiki;ons_coochbehar;banglapedia_mirjumla',
          KO1[0] + 'who declared himself a Mughal vassal (1596) and submitted in person to Islam Khan (1609), a vassalage that left the Koch Bihar rajas their own government and, with Pran Narayan\'s revolt in the Mughal war of succession (1658), their own wars (S162 D6 b: tribute and allegiance, not a dependency gap), to Mir Jumla\'s invasion (1661). ' + KOT[0],
          KO1[1] + '其于1596年自称莫卧儿藩臣，1609年亲赴伊斯兰汗处归附——此臣属令库奇比哈尔诸罗阇保有自治，且随普兰·那罗延于莫卧儿继承战争中起兵（1658年）而保有自主征战（S162 D6 b：纳贡与效忠，非依附中断）——至米尔·朱木拉入侵（1661年）止。' + KOT[1], ep='exact')
    d.add_gap(KOC, last_year=1661, resume_year=1663, source='enwiki;ons_coochbehar;banglapedia_mirjumla', reason_en='Mir Jumla\'s occupation of Koch Bihar')
    d.set_span(KOC, 2, start=1663, end=1773, start_precision='', end_precision='exact', certainty='probable', source='enwiki;ons_coochbehar',
               note_en='After a gap (1661–1663: Mir Jumla occupied Koch Bihar, renamed it Alamgirnagar and struck coins in Aurangzeb\'s name), ' + KOE[0] + '.',
               note_zh='经中断（1661—1663年：米尔·朱木拉占领库奇比哈尔，改名阿拉姆吉尔纳加尔，以奥朗则布之名铸钱）后，' + KOE[1] + '。')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, tier='A', reason='added', cert='probable', sp='', ep=''):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B10a (S162): ' + reason)
    ADDS[key] = pid
    return pid
HAJ = ADD('HAJ', 'Koch Hajo', '科奇哈约', 1581, 1613, 'IND;BGD', 'enwiki', 'Koch Hajo', 'Q6424763', ('Raghudeva Nārāyaṇa', '拉古提婆·那罗延'),
          'the eastern Koch kingdom between the Sankosh and the Bhareli, counted from 1581, when Raghudev, son of Chilarai and heir apparent until a son was born to Nara Narayan, proclaimed himself king at Barnagar and the kingdom was divided, Raghudev promising tribute (tribute is no failure: V2), through his full independence on Nara Narayan\'s death (1587), the wars with Koch Bihar and its Mughal allies (1596–1597), the alliance with the Ahoms (1603) and the reign of Parikshit Narayan, to the Mughal conquest under Mukarram Khan and Parikshit\'s surrender (1612–1613). ' + TIER('A', 'first contemporary record the Akbarnama and the Baharistan-i-Ghaibi of Mirza Nathan.', '最早同时代记载为《阿克巴纳玛》与米尔扎·纳坦之《隐士之春园》。')[0],
          '萨科什河与巴雷利河之间之东部科奇王国，自1581年起计，时奇拉莱之子、那罗·那罗延得子前之储君拉古提婆于巴尔纳加尔自立为王，王国遂分，拉古提婆许纳贡（纳贡不影响资格：V2），经那罗·那罗延卒时（1587年）完全独立、与库奇比哈尔及其莫卧儿盟军之战（1596—1597年）、与阿洪结盟（1603年）及帕里克希特·那罗延之治，至穆卡拉姆汗所率莫卧儿军征服、帕里克希特投降（1612—1613年）止。' + TIER('A', '', '最早同时代记载为《阿克巴纳玛》与米尔扎·纳坦之《隐士之春园》。')[1],
          [P(1581, 1603, 'Reign of Raghudev', '拉古提婆时期', 'From Raghudev\'s proclamation at Barnagar (1581): independence on Nara Narayan\'s death (1587), the wars with Koch Bihar, Isa Khan and the Mughals, the move to North Guwahati and the Ahom marriage alliance, until his death (1603).',
             '自拉古提婆于巴尔纳加尔自立（1581年）起：那罗·那罗延卒时独立（1587年），与库奇比哈尔、伊萨汗及莫卧儿之战，迁都北古瓦哈蒂及与阿洪联姻，至其卒（1603年）止。'),
           P(1603, 1613, 'Reign of Parikshit Narayan', '帕里克希特·那罗延时期', 'From Parikshit Narayan\'s accession (1603): the seizure of Bahirbandh from Koch Bihar, the first Mughal expedition repulsed and the second under Mukarram Khan, until his surrender (1613).',
             '自帕里克希特·那罗延即位（1603年）起：自库奇比哈尔夺取巴希尔班德，击退莫卧儿首次远征，及穆卡拉姆汗之第二次远征，至其投降（1613年）止。')],
          reason='added (S151 C110)')
LAK = SON = OIN = None
if A3:
    LAK = ADD('LAK', 'Sultanate of Lakhnauti', '勒克瑙蒂苏丹国', 1287, 1324, 'IND;BGD', 'enwiki;chi3_bengal', 'Nasiruddin Bughra Khan', '', ('Nāṣir al-Dīn Maḥmūd Bughrā Khān', '纳西尔丁·马哈茂德·布格拉汗'),
              'the independent Muslim kingdom of Lakhnauti (Bengal), counted from 1287, when Bughra Khan, son of the Delhi sultan Balban and his governor of Bengal since 1281, declared himself Sultan Nasir al-Din Mahmud on his father\'s death; his son Kaiqubad, sultan of Delhi, acknowledged his independence at their meeting on the Sarayu (1288). Through Rukn al-Din Kaikaus, who began the conquest of eastern Bengal, and Shams al-Din Firuz Shah, a noble of Bughra Khan\'s court who took the throne (1301: an internal takeover, R2 v1.11) and added Sonargaon, Satgaon, Mymensingh and Sylhet (1303), to Ghiyath al-Din Tughluq\'s campaign, in which Ghiyath al-Din Bahadur was carried captive to Delhi and Bengal became a province again (1324). The dates follow the coins (enwiki); CHI III has Kaikaus to 1302 and Firuz to 1318. ' + TIER('A', 'first contemporary record the coins of Bughra Khan and Kaikaus and Amir Khusrau\'s Qiran al-Sa\'dain (1289) on the meeting of 1288.', '最早同时代记载为布格拉汗与凯考斯之钱币及阿米尔·库斯劳记1288年会晤之《双星会》（1289年）。')[0],
              '勒克瑙蒂（孟加拉）之独立穆斯林王国，自1287年起计，时德里苏丹巴尔班之子、1281年起任孟加拉总督之布格拉汗于其父死时自称苏丹纳西尔丁·马哈茂德；其子德里苏丹凯库巴德于萨拉尤河之会（1288年）承认其独立。经始征东孟加拉之鲁克努丁·凯考斯，及布格拉汗宫廷贵族沙姆斯丁·菲鲁兹沙登位（1301年：国内掌权，R2 v1.11）并取索纳尔冈、萨德冈、迈门辛与锡尔赫特（1303年），至吉亚斯丁·图格鲁克之役——吉亚斯丁·巴哈杜尔被俘往德里，孟加拉复为行省（1324年）——止。年代从钱币（英文维基）；《剑桥印度史》第3卷作凯考斯至1302年、菲鲁兹至1318年。' + TIER('A', '', '最早同时代记载为布格拉汗与凯考斯之钱币及阿米尔·库斯劳记1288年会晤之《双星会》（1289年）。')[1],
              [P(1287, 1301, 'Bughra Khan and Kaikaus', '布格拉汗与凯考斯', 'From Bughra Khan\'s declaration of independence (1287): the meeting on the Sarayu with his son Kaiqubad (1288), his abdication (1291) and the reign of Rukn al-Din Kaikaus, until Shams al-Din Firuz took the throne (1301).',
                 '自布格拉汗宣布独立（1287年）起：与其子凯库巴德会于萨拉尤河（1288年），其退位（1291年）及鲁克努丁·凯考斯之治，至沙姆斯丁·菲鲁兹登位（1301年）止。'),
               P(1301, 1324, 'Shams al-Din Firuz Shah and his sons', '沙姆斯丁·菲鲁兹沙及其诸子', 'From Shams al-Din Firuz Shah\'s accession (1301): the conquest of Sonargaon, Satgaon and Sylhet (1303) and the rivalry of his sons, until Ghiyath al-Din Tughluq\'s conquest (1324).',
                 '自沙姆斯丁·菲鲁兹沙即位（1301年）起：征服索纳尔冈、萨德冈与锡尔赫特（1303年）及诸子之争，至吉亚斯丁·图格鲁克之征服（1324年）止。')],
              reason='added (not in the S151 plan; found in B10a, S162 D3 a)', ep='exact')
    SON = ADD('SON', 'Sonargaon Sultanate', '索纳尔冈苏丹国', 1338, 1352, 'BGD', 'enwiki;chi3_bengal', 'Mubarak Shahi dynasty', 'Q131860821', ('Fakhr al-Dīn Mubārak Shāh', '法赫鲁丁·穆巴拉克沙'),
              'the independent sultanate of eastern Bengal at Sonargaon, counted from 1338, when Fakhruddin Mubarak Shah, armour-bearer of the Tughluq governor Bahram Khan, declared his independence after Bahram\'s death and struck coins (CHI III dates his royal title to 1336), through his defeat of the Lakhnauti governor Qadar Khan, the conquest of Chittagong (1340) and Ibn Battuta\'s visit (1346), and the reign of his son Ikhtiyaruddin Ghazi Shah, to Ilyas Shah\'s conquest of Sonargaon (1352). ' + TIER('A', 'first contemporary record the coins of Fakhruddin Mubarak Shah (from 1338) and Ibn Battuta\'s account (1346).', '最早同时代记载为法赫鲁丁·穆巴拉克沙之钱币（1338年起）及伊本·白图泰之记述（1346年）。')[0],
              '东孟加拉索纳尔冈之独立苏丹国，自1338年起计，时图格鲁克总督巴赫拉姆汗之掌甲官法赫鲁丁·穆巴拉克沙于巴赫拉姆死后宣布独立并铸钱（《剑桥印度史》第3卷系其称王于1336年），经其败勒克瑙蒂总督卡达尔汗、征服吉大港（1340年）与伊本·白图泰来访（1346年），及其子伊赫蒂亚尔丁·加齐沙之治，至伊利亚斯沙攻取索纳尔冈（1352年）止。' + TIER('A', '', '最早同时代记载为法赫鲁丁·穆巴拉克沙之钱币（1338年起）及伊本·白图泰之记述（1346年）。')[1],
              [P(1338, 1352, 'Mubarak Shahi sultans of Sonargaon', '索纳尔冈之穆巴拉克沙希诸苏丹', 'The whole polity: from Fakhruddin Mubarak Shah\'s declaration of independence (1338): the conquest of Chittagong (1340), the wars with Lakhnauti and the reign of Ikhtiyaruddin Ghazi Shah (1349), until Ilyas Shah took Sonargaon (1352).',
                 '政权全期：自法赫鲁丁·穆巴拉克沙宣布独立（1338年）起：征服吉大港（1340年），与勒克瑙蒂之战及伊赫蒂亚尔丁·加齐沙之治（1349年），至伊利亚斯沙取索纳尔冈（1352年）止。')],
              reason='added (not in the S151 plan; found in B10a, S162 D3 a)', ep='exact')
if not A4:
    OIN = ADD('OIN', 'Oiniwar dynasty', '奥伊尼瓦尔王朝', 1353, 1526, 'IND;NPL', 'enwiki;ei32_oinvar', 'Oiniwar dynasty', 'Q58399542', ('Kāmeśvara Ṭhakkura', '迦梅湿婆罗·塔库尔'),
              'the Brahmin kingdom of Mithila (Tirhut), counted from 1353 (S162 D4 b), when Firuz Shah Tughluq gave the rulership of Tirhut to Kameshvara Thakkura of the Oini family, whose ancestor had served the Karnats, through Bhogishvara, Firuz\'s friend, the killing of Ganeshvara (c. 1371), the restoration of Kirtisimha with the help of Ibrahim Shah of Jaunpur, the reign of Shivasimha, who struck gold coins and styled himself lord of the five Gaudas before he was defeated and taken to Delhi, the queens Lakhima and Vishvasadevi and the poet Vidyapati, and Bhairavasimha\'s silver coins (c. 1490), to Lakshminatha (Kamsanarayana), killed by Nusrat Shah of Bengal (1526). The Oinvars "owed allegiance to Delhi" and at times to Jaunpur and Bengal (EI 32): tribute and investiture of princes of the house, no failure (V1–V2). Nominal start: 1325 (enwiki: the Oiniwar rule after the fall of the Karnats). ' + TIER('A', 'first contemporary record Vidyapati\'s Kirtilata on Kirtisimha and manuscript colophons dated in the Lakshmana era (from 1347).', '最早同时代记载为维迪亚帕蒂记吉帝僧诃之《吉帝蔓》及以罗乞什摩那纪年所记之写本题记（1347年起）。')[0],
              '弥提罗（蒂鲁特）之婆罗门王国，自1353年起计（S162 D4 b），时菲鲁兹·沙·图格鲁克以蒂鲁特统治权授奥伊尼家族之迦梅湿婆罗·塔库尔——其先人曾仕卡尔纳塔——经菲鲁兹之友博吉湿婆罗、伽内湿婆罗被杀（约1371年）、借江布尔伊卜拉欣沙之助复立之吉帝僧诃、铸金币并自称五高达之主而后败亡被押往德里之湿婆僧诃、拉基玛与维希瓦萨两女王及诗人维迪亚帕蒂，及拜拉瓦僧诃之银币（约1490年），至为孟加拉之努斯拉特沙所杀之拉克什米纳塔（甘沙那罗延，1526年）止。奥伊尼瓦尔“效忠于德里”，有时亦臣服江布尔与孟加拉（《印度铭文集》第32卷）：纳贡及宗主对本家王子之授封，不影响资格（V1—V2）。名义起始：1325年（英文维基：卡尔纳塔亡后奥伊尼瓦尔之统治）。' + TIER('A', '', '最早同时代记载为维迪亚帕蒂记吉帝僧诃之《吉帝蔓》及以罗乞什摩那纪年所记之写本题记（1347年起）。')[1],
              [P(1353, 1400, 'Kameshvara to Ganeshvara', '迦梅湿婆罗至伽内湿婆罗', 'From Firuz Shah Tughluq\'s grant of Tirhut to Kameshvara (1353): Bhogishvara\'s reign, the killing of Ganeshvara (c. 1371) and the years under the Jaunpur sultans, until Kirtisimha\'s restoration (c. 1400).',
                 '自菲鲁兹·沙·图格鲁克以蒂鲁特授迦梅湿婆罗（1353年）起：博吉湿婆罗之治，伽内湿婆罗被杀（约1371年）及江布尔诸苏丹时期，至吉帝僧诃复立（约1400年）止。'),
               P(1400, 1526, 'Kirtisimha to Lakshminatha', '吉帝僧诃至拉克什米纳塔', 'From Kirtisimha\'s restoration with Jaunpur\'s help (c. 1400): Devasimha, Shivasimha\'s gold coins and his defeat, the queens Lakhima and Vishvasadevi and the poet Vidyapati, Bhairavasimha\'s silver coins (c. 1490), Ramabhadra, until Lakshminatha was killed by Nusrat Shah (1526).',
                 '自吉帝僧诃借江布尔之助复立（约1400年）起：德瓦僧诃，湿婆僧诃之金币及其败亡，拉基玛与维希瓦萨两女王及诗人维迪亚帕蒂，拜拉瓦僧诃之银币（约1490年），罗摩跋陀罗，至拉克什米纳塔为努斯拉特沙所杀（1526年）止。')],
              reason='added (S151 C105, S162 D4 b)', cert='disputed', ep='exact')
ADD_IDS = [v for v in ADDS.values() if v]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
ORD_LE = le('C', 'ordinary for the region.', '本地区一般水平。')
T_STD = g('C', 'Standard arms, building and irrigation of the region.', '本地区通行之兵器、营造与灌溉。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
AGR = g('C', 'Agrarian economy with local exchange.', '农业经济，地方交换。')
AGR_LE = le('C', 'agrarian kingdom.', '农业王国。')
KG = le('C', 'hereditary rulers with chiefs and kin.', '世袭统治者，依靠首领与宗族。')
FAC = g('C', 'Rule through nobles and factions; succession often fought over.', '依靠贵族与派系统治；继承常起争端。')
DELTA = g('B', 'Rice, cotton cloth and river trade; silver tanka coinage struck at many mints.', '稻米、棉布与河运贸易；多处造币厂铸银坦卡。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
POPA = ('Population: estimate from an assumed density over the stored area (order of magnitude; disputed).', '人口：按所存面积与假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, pn=POPN):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + pn[0], '面积：' + nzh + '（推算；数量级）。' + pn[1])
def G(a, y, snap, p, ent, extra=('', ''), pn=POPN):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: Cliopatria {ent} polygon {snap}, {a} thousand km².{extra[0]} ' + pn[0], f'面积：Cliopatria {ent} {snap}多边形，{a}千平方公里。{extra[1]}' + pn[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- Karnats of Mithila
SPEC[KAR] = [
    X3(1097, 1187, 'Nanyadeva and Gangadeva', '那尼耶提婆与伽伽提婆',
       'From Nanyadeva\'s taking of the land (1097): Simraungadh as the capital, the Kalachuri invasion repulsed (c. 1122–1124), the clash with Vijayasena, Gangadeva\'s pargana system and his second capital at Darbhanga, until the accession of Narasimhadeva (1187).',
       '自那尼耶提婆取得其地（1097年）起：以辛姆朗加德为都，击退迦拉丘里入侵（约1122—1124年），与维阇耶犀那交战，伽伽提婆之帕尔加纳制度与达尔彭加第二都城，至那罗僧诃提婆即位（1187年）止。',
       J(42, 1150, 'Tirhut between the Gandak, the Kosi and the Ganges with the adjoining Terai', '甘达克河、戈西河与恒河之间之蒂鲁特及毗邻之特赖', 1.5),
       CC(AGR, g('C', 'Repulsed the Kalachuri Yashahkarna but was defeated by Vijayasena.', '击退迦拉丘里之耶舍迦尔那，然为维阇耶犀那所败。'), g('C', 'Nanyadeva\'s commentary on the Natyashastra; Pala-Sena style steles.', '那尼耶提婆注《舞论》；波罗—犀那风格碑像。'), T_STD,
          g('C', 'Gangadeva\'s pargana revenue units with chaudharis.', '伽伽提婆设帕尔加纳税区与乔杜里。'), ORD)),
    X3(1187, 1285, 'Narasimhadeva and Ramasimhadeva', '那罗僧诃提婆与罗摩僧诃提婆',
       'From the accession of Narasimhadeva (1187): the loss of ground to the Senas and of Nepal to the Mallas, the Ghurid and Khalji conquests on its borders and the long reign of Ramasimhadeva, until the accession of Shaktisimhadeva (1285).',
       '自那罗僧诃提婆即位（1187年）起：失地于犀那、失尼泊尔于摩腊，古尔与哈尔吉征服及于其境，及罗摩僧诃提婆之长期统治，至奢底僧诃提婆即位（1285年）止。',
       J(38, 1240, 'Tirhut, reduced on the east and in the hills', '蒂鲁特，东部与山地缩减', 1.35),
       CC(AGR, g('C', 'Kept Tirhut between the Senas, the Ghurids and the Khaljis of Lakhnauti.', '在犀那、古尔与勒克瑙蒂哈尔吉之间保有蒂鲁特。'), le('C', 'little datable output.', '可断代之成就甚少。'), T_STD, KG, ORD)),
    X3(1285, 1324, 'Shaktisimhadeva and Harisimhadeva', '奢底僧诃提婆与诃利僧诃提婆',
       'From the accession of Shaktisimhadeva (1285): Harisimhadeva\'s court with the minister Candeshvara, the raids into Nepal and the Varnaratnakara, until Ghiyath al-Din Tughluq took Simraungadh (1324).',
       '自奢底僧诃提婆即位（1285年）起：诃利僧诃提婆与大臣旃德湿婆罗之宫廷，入寇尼泊尔及《辞藻宝库》，至吉亚斯丁·图格鲁克攻取辛姆朗加德（1324年）止。',
       J(45, 1310, 'Tirhut with raids and claims into the Nepal valley', '蒂鲁特，并入寇与主张尼泊尔谷地', 1.75),
       CC(AGR, g('C', 'Raided Nepal under Candeshvara but abandoned Simraungadh to the Tughluqs.', '旃德湿婆罗领兵入寇尼泊尔，然弃辛姆朗加德于图格鲁克。'),
          g('B', 'Varnaratnakara, first Maithili prose, and Candeshvara\'s legal digests.', '首部迈蒂利语散文《辞藻宝库》与旃德湿婆罗之法典汇编。'), T_STD, KG, ORD))]

# --- Khasa Kingdom
KH3_E = 'until the death of Abhaya Malla and the break-up into the Baise principalities (c. 1391)' if A5 else 'until the death of Prithvi Malla (c. 1358)'
KH3_Z = '至阿跋耶·摩腊之卒与分裂为巴伊塞诸邦（约1391年）止' if A5 else '至普利提维·摩腊之卒（约1358年）止'
SPEC[KHA] = [
    X3(1100, 1223, 'Nagaraja and his successors', '那伽罗阇及其继承者',
       'From Nagaraja\'s foundation at Semja (c. 1100, the Tibetological dating): the kings Capa, Capilla, Krashichalla and Kradhichalla, known from the Dullu genealogy and the Tibetan chronicles, until Kracalla\'s first dated record (1223).',
       '自那伽罗阇建都塞姆贾（约1100年，藏学家之断代）起：恰帕、恰毗拉、克拉希恰拉与克拉提恰拉诸王，见于杜卢世系与藏文编年，至克拉恰拉首件纪年记录（1223年）止。',
       J(45, 1180, 'the upper Karnali basin with Ngari', '卡尔纳利河上游流域及阿里', 0.22),
       CC(AGR_LE, le('C', 'known only from later genealogy.', '仅见于后世世系。'), le('C', 'known only from later genealogy.', '仅见于后世世系。'), T_LE, KG, ORD_LE)),
    X3(1223, 1312, 'Kracalla to Ananda Malla', '克拉恰拉至阿难陀·摩腊',
       'From Kracalla\'s copper plate (1223): his conquests in Kumaon, Ashokachalla\'s grants at Bodh Gaya as emperor of the Khasas (1255, 1278), the raids into the Kathmandu valley from 1287 and Jitari Malla and Ananda Malla, until Ripu Malla\'s pilgrimage to Lumbini and the valley (1312).',
       '自克拉恰拉之铜板（1223年）起：其征服库马盎，阿育恰拉以卡萨众王之王之名于菩提伽耶施地（1255、1278年），1287年起入寇加德满都谷地及吉多利·摩腊与阿难陀·摩腊，至利普·摩腊朝礼蓝毗尼与谷地（1312年）止。',
       J(85, 1270, 'the Karnali basin, Kumaon and Ngari', '卡尔纳利河流域、库马盎与阿里', 0.45),
       CC(AGR_LE, g('B', 'Conquered Kumaon (1223) and raided the Kathmandu valley repeatedly from 1287.', '征服库马盎（1223年），1287年起屡次入寇加德满都谷地。'), g('C', 'Buddhist patronage at Bodh Gaya; earliest Devanagari records of the hills.', '于菩提伽耶护持佛教；山地最早之天城体记录。'), T_LE, KG, ORD_LE)),
    X3(1312, KH_E, 'Ripu Malla to ' + ('Abhaya Malla' if A5 else 'Prithvi Malla'), '利普·摩腊至' + ('阿跋耶·摩腊' if A5 else '普利提维·摩腊'),
       'From Ripu Malla\'s pilgrimage to Lumbini and his overlordship display in the Kathmandu valley (1312): Aditya Malla\'s raids, the accession of Punya Malla of the Purang house, the empire of Prithvi Malla over Guge, Purang and western Nepal (inscriptions of 1356–1357), ' + KH3_E + '.',
       '自利普·摩腊朝礼蓝毗尼并于加德满都谷地示威宗主（1312年）起：阿迭多·摩腊之入寇，普兰家族之布尼耶·摩腊即位，普利提维·摩腊统治古格、普兰与尼泊尔西部之帝国（1356—1357年铭文），' + KH3_Z + '。',
       J(130, 1350, 'western Nepal from Dullu to Kaskikot with Guge and Purang', '尼泊尔西部自杜卢至卡斯基果德，并古格与普兰', 0.7),
       CC(AGR_LE, g('B', 'Held Guge, Purang and western Nepal; raided the Kathmandu valley (1328, 1335).', '据古格、普兰与尼泊尔西部；入寇加德满都谷地（1328、1335年）。'),
          g('B', 'Bilingual pillar inscriptions, Sinja temples and the earliest Khas (Nepali) writing.', '双语石柱铭文、辛贾神庙及最早之卡斯（尼泊尔）语书写。'), T_LE, KG, ORD_LE))]

# --- Malla dynasty
SPEC[MAL] = [
    X3(1201, 1258, 'Arideva and Abhaya Malla', '阿里提婆与阿跋耶·摩腊',
       'From Arideva\'s assumption of the Malla title (1201): Abhaya Malla\'s reign of internal and external strife and the earthquake of 1255, in which he died, and Jayadeva, deposed in 1258, the last of Arideva\'s line.',
       '自阿里提婆称摩腊（1201年）起：阿跋耶·摩腊内外交困之治及其殒命之1255年大地震，至阿里提婆一系末王阇耶提婆被废（1258年）止。',
       G(0.661, 1220, '1202–1743 CE', 0.12, 'Kathmandu'),
       CC(g('C', 'Valley agriculture and the trade route between India and Tibet.', '谷地农业与印藏间商路。'), le('C', 'internal and external conflicts.', '内外冲突。'), g('B', 'Newar Buddhist and Hindu art and manuscript copying flourished.', '尼瓦尔佛教与印度教艺术及写本抄写兴盛。'),
          g('C', 'Brick and timber temples of the valley.', '谷地砖木神庙。'), FAC, g('C', 'The 1255 earthquake killed a third of the valley\'s people.', '1255年地震致谷地三分之一人口丧生。'))),
    X3(1258, 1382, 'The Bhonta and Tripura houses', '彭塔与特里普拉两家',
       'From the agreement of 1258 between the Bhonta and Tripura houses: the joint and alternating kings, Ananta Malla, the Khasa raids and Ripu Malla\'s display of overlordship (1312), Shamsuddin Ilyas Shah\'s raid (1349) and the regency of Devaladevi, until Jayasthiti Malla took the throne (1382).',
       '自1258年彭塔与特里普拉两家之协议起：共治与轮流之诸王，阿难多·摩腊，卡萨入寇与利普·摩腊之示威宗主（1312年），沙姆斯丁·伊利亚斯沙之袭掠（1349年）及德瓦拉德维之摄政，至阇耶悉提·摩腊登位（1382年）止。',
       G(0.661, 1320, '1202–1743 CE', 0.14, 'Kathmandu'),
       CC(g('B', 'Newar crafts traded to Tibet and the Yuan court; valley towns grew.', '尼瓦尔工艺远销西藏与元廷；谷地城镇成长。'), g('D', 'Could not stop the Khasa raids or Ilyas Shah\'s sack of the valley (1349).', '无力阻止卡萨入寇与伊利亚斯沙劫掠谷地（1349年）。'),
          g('A', 'Araniko and eighty Newar artists sent to Tibet (1260) shaped Yuan Buddhist art.', '阿尼哥与八十名尼瓦尔匠人赴藏（1260年），塑造元代佛教艺术。'), g('B', 'Newar bronze casting and pagoda building carried to Tibet and Beijing.', '尼瓦尔青铜铸造与塔式建筑传入西藏与北京。'),
          g('D', 'Rival houses, joint kings and nobles of the towns divided authority.', '敌对家族、共治诸王与诸城贵族分权。'), ORD)),
    X3(1382, 1482, 'Jayasthiti Malla and his successors', '阇耶悉提·摩腊及其继承者',
       'From Jayasthiti Malla\'s accession (1382): the reunification of the valley, the codification of laws and castes, the reigns of Jayadharma and Jayajyotir Malla and the long reign of Yaksha Malla, until his death (1482) and the division of the valley.',
       '自阇耶悉提·摩腊即位（1382年）起：谷地重归统一，法律与种姓之编纂，阇耶达摩与阇耶耆多尔·摩腊之治及耶乞叉·摩腊之长期统治，至其卒（1482年）与谷地分裂止。',
       J(4, 1450, 'the Kathmandu valley with Banepa, Pharping and the surrounding hills', '加德满都谷地及巴内帕、帕尔平与周围山地', 0.25),
       CC(g('B', 'Revived coinage and trans-Himalayan trade; growing towns of Kathmandu, Patan and Bhaktapur.', '恢复铸币与跨喜马拉雅贸易；加德满都、帕坦与巴克塔普尔诸城成长。'), g('C', 'Yaksha Malla extended rule beyond the valley to the plains.', '耶乞叉·摩腊统治伸出谷地至平原。'),
          g('B', 'Temples, the Gopalarajavamsavali chronicle and Newar literature.', '神庙、《牧牛王族谱》编年与尼瓦尔文学。'), g('B', 'Newar architecture and metalwork at their medieval height.', '尼瓦尔建筑与金工达中世纪高峰。'),
          g('B', 'Jayasthiti Malla\'s legal code ordered castes, land and offices.', '阇耶悉提·摩腊之法典规定种姓、土地与官职。'), ORD))]

# --- Khalji dynasty of Bengal
SPEC[KHB] = [
    X3(1204, KB_E, 'Khalji maliks and sultans', '哈尔吉诸马利克与苏丹',
       'From Bakhtiyar Khalji\'s capture of Navadvipa and Lakhnauti (1204): his failed Tibet campaign and death (1206), Shiran\'s rule, the Delhi intervention (1208), Ali Mardan\'s sultanate (1210) and the reign of Iwaz as Sultan Ghiyath al-Din (1212), with the first Bengal fleet, embankments and roads, until Nasir al-Din Mahmud\'s conquest (1227).',
       '自巴赫提亚尔·哈尔吉攻取那婆提波与勒克瑙蒂（1204年）起：其西藏远征失败与卒（1206年），希兰之统治，德里干预（1208年），阿里·马尔丹之苏丹统治（1210年）及伊瓦兹称苏丹吉亚斯丁之治（1212年）——孟加拉首支水师、堤防与道路——至纳西尔丁·马哈茂德之征服（1227年）止。',
       J(125, 1220, 'Lakhnauti, Varendra, Radha and south Bihar', '勒克瑙蒂、瓦伦德拉、拉达与南比哈尔', 4.2),
       CC(g('B', 'Embankments, roads and coinage in Iwaz\'s name opened trade.', '堤防、道路与伊瓦兹名号之钱币开通贸易。'), g('B', 'Conquered northern Bengal; Iwaz built the first river fleet and took tribute from four neighbours.', '征服北孟加拉；伊瓦兹建首支河上水师，受四邻之贡。'),
          g('C', 'Mosques and madrasas at Lakhnauti; patron of scholars.', '勒克瑙蒂之清真寺与经学院；礼遇学者。'), g('B', 'Flood embankments and the causeway roads of Lakhnauti.', '防洪堤与勒克瑙蒂之堤道。'),
          g('C', 'Khalji maliks and iqtas; leaders killed or deposed one another until Iwaz.', '哈尔吉马利克与伊克塔；伊瓦兹以前首领相互杀废。'), ORD))]
if not A1:
    SPEC[KHB].append(X3(1229, 1231, 'Daulat Shah and Balka Khalji', '道拉特沙与巴尔卡·哈尔吉',
       'Short phase: the span after a gap (Ph2 c). From the seizure of power at Lakhnauti after Nasir al-Din Mahmud\'s death (1229): Daulat Shah and Balka Khalji, until Iltutmish defeated Balka (1231).',
       '短阶段：中断后之新时段（Ph2 c）。自纳西尔丁·马哈茂德卒后于勒克瑙蒂夺权（1229年）起：道拉特沙与巴尔卡·哈尔吉，至伊勒图特米什败巴尔卡（1231年）止。',
       J(118, 1230, 'Lakhnauti and Varendra', '勒克瑙蒂与瓦伦德拉', 3.9),
       CC(AGR, g('D', 'Defeated by Iltutmish within two years.', '两年内为伊勒图特米什所败。'), le('C', 'coins in Daulat Shah\'s name.', '道拉特沙名号之钱币。'), T_STD, FAC, ORD)))

# --- Bengal Sultanate
B1_E = 'From Alauddin Ali Shah\'s proclamation at Lakhnauti (1339): the capital at Pandua, Ilyas Shah\'s seizure of the kingdom (1342), ' if A2 else 'From Ilyas Shah\'s unification of Bengal (1352): '
B1_Z = '自阿拉丁·阿里沙于勒克瑙蒂自立（1339年）起：都潘杜阿，伊利亚斯沙夺其国（1342年），' if A2 else '自伊利亚斯沙统一孟加拉（1352年）起：'
SPEC[BEN] = [
    X3(BN_S, 1390, 'Ilyas Shah and Sikandar Shah', '伊利亚斯沙与西坎达尔沙',
       B1_E + ('the conquest of Sonargaon (1352), ' if A2 else '') + 'raids on Nepal, Tirhut and Orissa, the sieges of Ekdala by Firuz Shah Tughluq (1353–1354, 1359) and Delhi\'s recognition of Bengal\'s independence, Sikandar Shah\'s Adina Mosque, until Azam Shah took the throne (1390).',
       B1_Z + ('攻取索纳尔冈（1352年），' if A2 else '') + '入寇尼泊尔、蒂鲁特与奥里萨，菲鲁兹·沙·图格鲁克两围埃克达拉（1353—1354、1359年）及德里承认孟加拉独立，西坎达尔沙之阿迪纳清真寺，至阿扎姆沙登位（1390年）止。',
       G(331.702, 1370, '1352–1394 CE', 11.6, 'Sultanate of Bengal', (' The 1344–1351 snapshot (5 thousand km²) covers Lakhnauti only.', '1344—1351年快照（5千平方公里）仅含勒克瑙蒂。') if A2 else ('', ''), pn=POPA),
       CC(DELTA, g('B', 'Withstood two Delhi invasions at Ekdala and won recognition of independence.', '于埃克达拉两拒德里入侵，赢得独立之承认。'),
          g('B', 'The Adina Mosque (1373), the largest in the subcontinent.', '阿迪纳清真寺（1373年），次大陆最大之清真寺。'), T_STD, g('B', 'Iqta governors, mint towns and a standing army under hereditary sultans.', '伊克塔总督、造币城镇与常备军，世袭苏丹统领。'), ORD)),
    X3(1390, 1414, 'Azam Shah and his successors', '阿扎姆沙及其继承者',
       'From Ghiyath al-Din Azam Shah\'s accession (1390): the embassies to Ming China and Zheng He\'s visits, the letters exchanged with Hafez, Saif al-Din Hamza Shah and the rise of Raja Ganesha, until Ganesha seized power (1414).',
       '自吉亚斯丁·阿扎姆沙即位（1390年）起：遣使明朝与郑和来访，与哈菲兹通信，赛福丁·哈姆扎沙及拉贾·加内沙之兴起，至加内沙夺权（1414年）止。',
       G(305.893, 1400, '1395–1481 CE', 11.8, 'Sultanate of Bengal', pn=POPA),
       CC(g('B', 'Muslin and silk exports through Sonargaon and Chittagong; Ma Huan\'s rich markets.', '经索纳尔冈与吉大港输出平纹细布与丝绸；马欢所记繁盛市集。'), g('C', 'No major wars; the nobles\' rivalries weakened the throne.', '无大战；贵族之争削弱王权。'),
          g('B', 'Persian poetry and Hafez\'s correspondence; Sufi centres at Pandua.', '波斯诗歌与哈菲兹之通信；潘杜阿之苏非中心。'), T_STD, FAC, ORD)),
    X3(1414, 1435, 'House of Ganesha', '加内沙家族',
       'From Raja Ganesha\'s seizure of power (1414): Ibrahim Shah of Jaunpur\'s invasion, the reign of his son Jalal al-Din Muhammad Shah, a convert to Islam, who restored Saw Mon to Arakan, and Shams al-Din Ahmad Shah, until the Ilyas Shahi restoration (1435).',
       '自拉贾·加内沙夺权（1414年）起：江布尔伊卜拉欣沙之入侵，其子改宗伊斯兰教之贾拉勒丁·穆罕默德沙——助梭蒙复位若开——及沙姆斯丁·艾哈迈德沙之治，至伊利亚斯沙希复辟（1435年）止。',
       G(305.893, 1425, '1395–1481 CE', 12.2, 'Sultanate of Bengal', pn=POPA),
       CC(DELTA, g('B', 'Repelled Jaunpur and restored the king of Arakan (1430).', '拒江布尔，并助若开王复位（1430年）。'), g('B', 'Bengali elements in the architecture of the Eklakhi tomb.', '埃克拉基陵墓建筑中之孟加拉元素。'), T_STD, FAC, ORD)),
    X3(1435, 1487, 'Restored Ilyas Shahis', '复辟伊利亚斯沙希',
       'From the accession of Nasir al-Din Mahmud Shah (1435): the move of the capital to Gaur (c. 1450), Khan Jahan Ali in the Sundarbans, the loss of Chittagong to Mrauk U (1459) and the reigns of Barbak, Yusuf and Fath Shah, until the Abyssinian guards killed Fath Shah (1487).',
       '自纳西尔丁·马哈茂德沙即位（1435年）起：迁都高尔（约1450年），汗贾汗·阿里经营孙德尔本斯，失吉大港于妙乌（1459年），巴尔巴克、优素福与法特赫沙之治，至阿比西尼亚卫队杀法特赫沙（1487年）止。',
       G(305.893, 1460, '1395–1481 CE', 12.6, 'Sultanate of Bengal', pn=POPA),
       CC(DELTA, g('C', 'Lost Chittagong to Mrauk U (1459) but held the delta.', '失吉大港于妙乌（1459年），仍据三角洲。'), g('B', 'Gaur\'s mosques and the Sixty Dome Mosque at Bagerhat; Bengali poets at court.', '高尔诸清真寺与巴盖尔哈特之六十圆顶清真寺；宫中之孟加拉语诗人。'), T_STD,
          g('B', 'Mint towns and frontier governors such as Khan Jahan Ali.', '造币城镇与汗贾汗·阿里等边疆总督。'), ORD)),
    X3(1487, 1494, 'Abyssinian sultans', '阿比西尼亚诸苏丹',
       'Short phase: a ruling house of its own (Ph2 b). From the Abyssinian guards\' killing of Fath Shah (1487): Barbak Shah, Saif al-Din Firuz Shah, Mahmud Shah II and Shams al-Din Muzaffar Shah, until the nobles elected Ala al-Din Husain Shah (1494).',
       '短阶段：自成一家（Ph2 b）。自阿比西尼亚卫队杀法特赫沙（1487年）起：巴尔巴克沙、赛福丁·菲鲁兹沙、马哈茂德沙二世与沙姆斯丁·穆扎法尔沙，至贵族推举阿拉丁·侯赛因沙（1494年）止。',
       G(331.702, 1490, '1482–1496 CE', 13, 'Sultanate of Bengal', pn=POPA),
       CC(DELTA, g('C', 'Muzaffar Shah began the conquest of Kamata (1492–1493).', '穆扎法尔沙始征卡马塔（1492—1493年）。'), g('C', 'The Firuz Minar at Gaur.', '高尔之菲鲁兹塔。'), T_STD, g('D', 'Four sultans in seven years, made and killed by the palace guards.', '七年四易苏丹，皆由宫廷卫队废立弑杀。'), ORD)),
    X3(1494, 1538, 'Hussain Shahi dynasty', '侯赛因沙希王朝',
       'From the election of Ala al-Din Husain Shah (1494): the conquest of Kamata (1498), the war with Arakan for Chittagong (1512–1516), the Bengali Mahabharata and Chaitanya\'s movement, Nusrat Shah\'s defeat by Babur on the Ghaghra (1529) and Ghiyath al-Din Mahmud\'s war with Sher Khan, until the sack of Gaur (1538).',
       '自阿拉丁·侯赛因沙被推举（1494年）起：征服卡马塔（1498年），与若开争夺吉大港之战（1512—1516年），孟加拉语《摩诃婆罗多》与柴坦尼亚运动，努斯拉特沙于格格拉河败于巴布尔（1529年）及吉亚斯丁·马哈茂德与舍尔汗之战，至高尔被劫（1538年）止。',
       G(361.167, 1505, '1502–1511 CE', 14.5, 'Sultanate of Bengal', pn=POPA),
       CC(g('B', 'Height of the Bengal trade; the Portuguese reached Chittagong (1517).', '孟加拉贸易之巅峰；葡萄牙人至吉大港（1517年）。'), g('B', 'Conquered Kamata and Chittagong; beaten by Babur and Sher Khan.', '征服卡马塔与吉大港；败于巴布尔与舍尔汗。'),
          g('A', 'Bengali Mahabharata, Chaitanya\'s Vaishnava movement and the Bara Sona and Chhoto Sona mosques.', '孟加拉语《摩诃婆罗多》、柴坦尼亚之毗湿奴派运动及大小金色清真寺。'), T_STD,
          g('B', 'Hindus and Muslims in the royal administration; the court of Gaur.', '印度教徒与穆斯林共任王廷官职；高尔宫廷。'), ORD))]

# --- Bengal Sultanate (Muhammad Shahi and Karrani)
SPEC[BNR] = [
    X3(1554, 1564, 'Muhammad Shahi sultans', '穆罕默德沙希诸苏丹',
       'From Muhammad Khan Sur\'s declaration of independence (1554): his death in battle against Hemu (1555), the reigns of his sons Ghiyath al-Din Bahadur Shah II and Jalal al-Din, and Ghiyath al-Din Bahadur Shah III, until Taj Khan Karrani seized power (1564).',
       '自穆罕默德汗·苏尔宣布独立（1554年）起：其与赫穆交战阵亡（1555年），其子吉亚斯丁·巴哈杜尔沙二世与贾拉勒丁之治，及吉亚斯丁·巴哈杜尔沙三世，至塔吉汗·卡拉尼夺权（1564年）止。',
       G(331.702, 1560, '1556–1563 CE', 13.5, 'Sur Empire', (' The Bengal polygon carries the Sur label in Cliopatria.', 'Cliopatria中此孟加拉多边形标为苏尔。'), pn=POPA),
       CC(DELTA, g('C', 'Defeated Adil Shah Suri (1557) but lost Muhammad Shah to Hemu.', '败阿迪尔沙·苏里（1557年），然穆罕默德沙死于赫穆之手。'), le('C', 'coins and little else.', '仅有钱币等少量遗存。'), T_STD, FAC, ORD)),
    X3(1564, 1576, 'Karrani dynasty', '卡拉尼王朝',
       'From Taj Khan Karrani\'s seizure of power (1564): Sulaiman Khan Karrani\'s capital at Tanda (1565) and conquest of Orissa (1568), his nominal allegiance to Akbar, Daud Khan\'s war with the Mughals (Tanda lost 1574, Tukaroi 1575), until the battle of Rajmahal (1576).',
       '自塔吉汗·卡拉尼夺权（1564年）起：苏莱曼汗·卡拉尼都坦达（1565年）、征服奥里萨（1568年），其对阿克巴之名义效忠，达乌德汗与莫卧儿之战（1574年失坦达，1575年图卡罗伊），至拉杰默哈尔之战（1576年）止。',
       G(369.294, 1572, '1572–1578 CE', 15, 'Sur Empire', pn=POPA),
       CC(DELTA, g('B', 'Conquered Orissa (1568) and ruled from Koch Bihar to Puri.', '征服奥里萨（1568年），统治自库奇比哈尔至布里。'), le('C', 'mosques at Tanda, now lost.', '坦达诸清真寺，今已无存。'), T_STD,
          g('B', 'Sulaiman\'s Afghan administration kept order and the peace with Akbar.', '苏莱曼之阿富汗行政维持秩序与对阿克巴之和平。'), ORD))]

# --- Kamata Kingdom
SPEC[KAM] = [
    X3(1257, 1305, 'Sandhya and his successors', '桑提耶及其继承者',
       'From Sandhya\'s victory over Yuzbak and move to Kamatapur (c. 1257): the kings Sindhu Rai, Rup Narayan and Singhadhvaj, known from later traditions, until the minister Pratapdhvaj took the throne (c. 1305).',
       '自桑提耶胜尤兹巴克并迁都卡马塔普尔（约1257年）起：信度·拉伊、鲁普·那罗延与辛哈特瓦阇诸王，见于后世传统，至大臣普拉塔普特瓦阇登位（约1305年）止。',
       J(45, 1280, 'western Kamarupa between the Karatoya and the Barnadi', '卡拉托亚河与巴尔纳迪河之间之西迦摩缕波', 0.9),
       CC(AGR_LE, g('C', 'Repulsed and killed Yuzbak of Lakhnauti (1257).', '击退并杀勒克瑙蒂之尤兹巴克（1257年）。'), le('C', 'later traditions only.', '仅见后世传统。'), T_LE, KG, ORD_LE)),
    X3(1305, 1440, 'Pratapdhvaj to Arimatta\'s line', '普拉塔普特瓦阇至阿里马塔一系',
       'From the usurpation of the minister Pratapdhvaj (c. 1305): the raid of Ghiyath al-Din Bahadur (1321), the division under Durlabhnarayan and Dharmanarayan, the first Assamese poetry at their courts, Sikandar Shah\'s invasion and the Bhuyan Arimatta and his sons, until the Khens took power (c. 1440).',
       '自大臣普拉塔普特瓦阇篡位（约1305年）起：吉亚斯丁·巴哈杜尔之袭掠（1321年），杜尔拉巴那罗延与达摩那罗延之分治，其宫廷之首批阿萨姆语诗歌，西坎达尔沙之入侵及布扬阿里马塔父子，至肯王朝掌权（约1440年）止。',
       J(55, 1370, 'western Kamarupa with Rangpur and northern Mymensingh', '西迦摩缕波并兰格布尔与迈门辛北部', 1.1),
       CC(AGR_LE, g('C', 'Weathered raids from Bengal; power seized by ministers and Bhuyans.', '经受孟加拉之袭掠；权柄为大臣与布扬所夺。'),
          g('B', 'Hema Saraswati and Harivara Vipra wrote the first Assamese literature at court.', '赫马·萨拉斯瓦蒂与诃利伐罗·毗普罗于宫廷写成首批阿萨姆语文学。'), T_LE, FAC, ORD_LE)),
    X3(1440, 1498, 'Khen dynasty', '肯王朝',
       'From Niladhvaj\'s removal of Arimatta\'s last successor (c. 1440): the Khen kings Niladhvaj, Chakradhvaj and Nilambar, who extended the kingdom over Koch Bihar, Kamrup, Darrang and northern Mymensingh, the Bengal invasion of 1492–1493, until Alauddin Husain Shah took Kamatapur (1498).',
       '自尼拉特瓦阇除阿里马塔末代继承人（约1440年）起：肯王朝尼拉特瓦阇、恰克拉特瓦阇与尼兰巴拉诸王，王国扩及库奇比哈尔、迦摩缕波、达朗与迈门辛北部，1492—1493年孟加拉入侵，至阿拉丁·侯赛因沙攻取卡马塔普尔（1498年）止。',
       J(72, 1480, 'Koch Bihar, Kamrup, Darrang, Goalpara and northern Mymensingh', '库奇比哈尔、迦摩缕波、达朗、戈阿尔帕拉与迈门辛北部', 1.55),
       CC(AGR_LE, g('C', 'Expanded under Nilambar but fell to Bengal after a long siege.', '尼兰巴拉时扩张，然久围后为孟加拉所灭。'), le('C', 'the fortress city of Kamatapur.', '卡马塔普尔堡城。'), T_LE, KG, ORD_LE))]

# --- Koch dynasty
K_P1 = X3(1515, 1540, 'Reign of Biswa Singha', '毗湿婆·辛哈时期',
          'From Biswa Singha\'s proclamation as king of Kamata (1515): the subjection of the Bhuyans, the adoption of Hinduism and the Kshatriya genealogy, and the capital at Kamatapur, until his death (1540).',
          '自毗湿婆·辛哈称卡马塔王（1515年）起：降服诸布扬，改宗印度教并立刹帝利世系，都卡马塔普尔，至其卒（1540年）止。',
          J(62, 1530, 'the plains between the Karatoya and the Barnadi', '卡拉托亚河与巴尔纳迪河之间之平原', 1.55),
          CC(AGR, g('B', 'Subdued the Baro-Bhuyans and united the Koch country.', '降服巴罗-布扬，统一科奇地区。'), le('C', 'Brahmanical court rites adopted.', '采纳婆罗门宫廷礼仪。'), T_STD, KG, ORD))
K_P2 = X3(1540, 1581, 'Nara Narayan and Chilarai', '那罗·那罗延与奇拉莱',
          'From Nara Narayan\'s accession (1540): Chilarai\'s campaigns against the Ahoms (1562–1563), the Kacharis, Manipur, Jaintia, Tripura and Sylhet, the coinage and the Sanskrit and Assamese literature of the court, Sankardev\'s Vaishnava movement, until the division of the kingdom with Raghudev (1581).',
          '自那罗·那罗延即位（1540年）起：奇拉莱征阿洪（1562—1563年）、卡恰里、曼尼普尔、贾因蒂亚、特里普拉与锡尔赫特，宫廷之铸币及梵语与阿萨姆语文学，商羯罗提婆之毗湿奴派运动，至与拉古提婆分国（1581年）止。',
          J(125, 1565, 'western Assam and north Bengal from the Karatoya to the Bhareli', '自卡拉托亚河至巴雷利河之阿萨姆西部与北孟加拉', 3.5),
          CC(g('B', 'Silver coinage from 1555; roads such as the Gohain Kamal Ali.', '1555年起铸银币；修戈汉·卡马尔大道等道路。'), g('A', 'Chilarai took Garhgaon (1562–1563) and made Manipur, Jaintia and Tripura pay tribute.', '奇拉莱取加尔冈（1562—1563年），令曼尼普尔、贾因蒂亚与特里普拉纳贡。'),
             g('A', 'Sankardev\'s Ekasarana movement and the court\'s Assamese literature.', '商羯罗提婆之一皈依运动与宫廷之阿萨姆语文学。'), T_STD, g('B', 'A royal court with ministers, provinces under Chilarai and a standing army.', '有大臣之王廷，奇拉莱辖诸省，并有常备军。'), ORD))
K_P3E = 1609 if A6 else 1626
K_P3 = X3(1581, K_P3E, 'Koch Bihar after the division', '分裂后之库奇比哈尔',
          'From the division of the kingdom (1581): Nara Narayan\'s last years in Koch Bihar, Lakshmi Narayan\'s wars with Koch Hajo, his alliance with and submission to the Mughals (1596, 1609)' + ('' if A6 else ', his detention by Islam Khan and Bir Narayan\'s reign') + ', until ' + ('his submission in person to Islam Khan (1609).' if A6 else 'the accession of Pran Narayan (1626).'),
          '自王国分裂（1581年）起：那罗·那罗延在库奇比哈尔之晚年，拉克什米·那罗延与科奇哈约之战，其与莫卧儿结盟并归附（1596、1609年）' + ('' if A6 else '，其被伊斯兰汗扣留及毗罗·那罗延之治') + '，至' + ('其亲赴伊斯兰汗处归附（1609年）止。' if A6 else '普兰·那罗延即位（1626年）止。'),
          J(35, 1595, 'Koch Bihar west of the Sankosh', '萨科什河以西之库奇比哈尔', 0.9),
          CC(AGR, g('C', 'Lost ground to Raghudev and Isa Khan; relied on Mughal help.', '失地于拉古提婆与伊萨汗；仰赖莫卧儿援助。'), g('B', 'Ekasarana made the court religion; the Jalpesh temple restored.', '奉一皈依派为宫廷宗教；修复贾尔佩什神庙。'), T_STD, KG, ORD))
K_P5 = X3(1663, 1714, 'Pran Narayan\'s return to Rup Narayan', '普兰·那罗延复归至鲁普·那罗延',
          'After the gap: from Pran Narayan\'s return (1663): his pact with Shaista Khan (1664), Madan Narayan\'s survey, the murders of the royal family by the Nazir\'s sons with Bhutanese troops (1682) and the Raikats\' help, Mahendra Narayan, and Rup Narayan\'s war with the Mughal faujdar and the move to Guriahati (1693), until his death (1714).',
          '中断之后：自普兰·那罗延复归（1663年）起：与沙伊斯塔汗议和（1664年），马丹·那罗延之丈量，纳齐尔诸子借不丹兵屠戮王族（1682年）及赖卡特之援，摩亨陀罗·那罗延，及鲁普·那罗延与莫卧儿军政长官之战、迁都古里亚哈蒂（1693年），至其卒（1714年）止。',
          J(22, 1690, 'Koch Bihar, reduced by Mughal annexations in the south', '库奇比哈尔，南部为莫卧儿兼并而缩减', 0.6),
          CC(AGR, g('C', 'Fought the Mughal faujdars and Bhutanese-backed rivals, losing southern parganas.', '与莫卧儿军政长官及不丹支持之对手交战，失南部诸帕尔加纳。'), le('C', 'the Madan Mohan temple at Guriahati.', '古里亚哈蒂之马丹·莫汉神庙。'), T_STD, FAC, ORD))
K_P6 = X3(1714, 1773, 'Upendra Narayan to Dharendra Narayan', '乌彭陀罗·那罗延至达伦陀罗·那罗延',
          'From Upendra Narayan\'s accession (1714): the war with the Mughal faujdar backed by the pretender Deena Narayan, the Company\'s rule in Bengal (1765), the Bhutanese envoy\'s domination of the court and the kings chosen by Bhutan (1765–1772), until Dharendra Narayan\'s treaty with the East India Company (1773).',
          '自乌彭陀罗·那罗延即位（1714年）起：与莫卧儿军政长官及其所支持之觊觎者迪纳·那罗延之战，公司统治孟加拉（1765年），不丹使节控制宫廷及不丹所择之王（1765—1772年），至达伦陀罗·那罗延与东印度公司订约（1773年）止。',
          J(13, 1750, 'Koch Bihar after the Mughal and Bhutanese annexations', '经莫卧儿与不丹兼并后之库奇比哈尔', 0.37),
          CC(AGR, g('D', 'Lost northern lands to Bhutan and needed the Company to expel it.', '北部之地失于不丹，须借公司之力驱逐之。'), ORD, T_STD, g('D', 'Child kings, assassinations and a Bhutanese envoy in charge.', '幼主、行刺与不丹使节专权。'), g('D', 'The famine of 1770 struck Koch Bihar.', '1770年饥荒袭击库奇比哈尔。')))
if A6:
    K_P4 = X3(1658, 1661, 'Pran Narayan\'s independence', '普兰·那罗延之独立',
              'Short phase: the span after a gap (Ph2 c). From Pran Narayan\'s declaration of independence in the Mughal war of succession (1658): his invasion of Mughal Bengal and occupation of Kamrup, until Mir Jumla invaded Koch Bihar (1661).',
              '短阶段：中断后之新时段（Ph2 c）。自普兰·那罗延于莫卧儿继承战争中宣布独立（1658年）起：入侵莫卧儿孟加拉并占领迦摩缕波，至米尔·朱木拉入侵库奇比哈尔（1661年）止。',
              J(32, 1660, 'Koch Bihar with Mughal Kamrup', '库奇比哈尔并莫卧儿迦摩缕波', 0.85),
              CC(AGR, g('C', 'Overran Mughal Kamrup but fled before Mir Jumla.', '席卷莫卧儿迦摩缕波，然于米尔·朱木拉前出逃。'), ORD, T_STD, KG, ORD))
    SPEC[KOC] = [K_P1, K_P2, K_P3, K_P4, K_P5, K_P6]
else:
    K_P4 = X3(1626, 1661, 'Reign of Pran Narayan', '普兰·那罗延时期',
              'From Pran Narayan\'s accession (1626): peace with the Mughals until the war of succession, his invasion of Mughal Bengal and Kamrup (1658), until Mir Jumla invaded Koch Bihar (1661).',
              '自普兰·那罗延即位（1626年）起：与莫卧儿相安至继承战争，其入侵莫卧儿孟加拉与迦摩缕波（1658年），至米尔·朱木拉入侵库奇比哈尔（1661年）止。',
              J(31, 1645, 'Koch Bihar', '库奇比哈尔', 0.82),
              CC(AGR, g('C', 'Overran Mughal Kamrup (1658) but fled before Mir Jumla.', '席卷莫卧儿迦摩缕波（1658年），然于米尔·朱木拉前出逃。'), ORD, T_STD, KG, ORD))
    SPEC[KOC] = [K_P1, K_P2, K_P3, K_P4, K_P5, K_P6]

for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {
    HAJ: [(J(46, 1590, 'western Assam between the Sankosh and the Bhareli with Goalpara', '萨科什河与巴雷利河之间之阿萨姆西部并戈阿尔帕拉', 0.92),
           CC(AGR, g('C', 'Held off Koch Bihar but lost the south to Isa Khan and the Mughals.', '抵住库奇比哈尔，然南部失于伊萨汗与莫卧儿。'), le('C', 'the Hayagriva Madhava temple restored at Hajo.', '于哈约重修哈耶揭利婆摩陀婆神庙。'), T_STD, KG, ORD)),
          (J(40, 1608, 'western Assam with Bahirbandh taken from Koch Bihar', '阿萨姆西部并自库奇比哈尔夺取之巴希尔班德', 0.86),
           CC(AGR, g('C', 'Repulsed one Mughal expedition and fell to the second.', '击退莫卧儿一次远征，亡于第二次。'), ORD, T_STD, KG, ORD))]}
if LAK:
    ADDSPEC[LAK] = [(J(150, 1295, 'Lakhnauti, Varendra, Radha and south Bihar with the first conquests in Vanga', '勒克瑙蒂、瓦伦德拉、拉达与南比哈尔，并初征梵伽之地', 4.6),
                     CC(AGR, g('C', 'Bughra Khan met his son\'s Delhi army on equal terms (1288).', '布格拉汗以对等之势会其子之德里大军（1288年）。'), g('C', 'Amir Khusrau\'s poem on the meeting of 1288.', '阿米尔·库斯劳咏1288年会晤之诗。'), T_STD, FAC, ORD)),
                    (J(190, 1310, 'northern and western Bengal with Sonargaon, Satgaon, Mymensingh and Sylhet, and south Bihar', '北孟加拉与西孟加拉，并索纳尔冈、萨德冈、迈门辛、锡尔赫特及南比哈尔', 6.1),
                     CC(g('B', 'Mints at Lakhnauti, Sonargaon and Satgaon; the delta drawn into one economy.', '勒克瑙蒂、索纳尔冈与萨德冈设造币厂；三角洲连为一体。'), g('B', 'Conquered Sonargaon, Satgaon and Sylhet (1303).', '征服索纳尔冈、萨德冈与锡尔赫特（1303年）。'), g('C', 'Madrasa Dar al-Khairat at Tribeni (1313).', '特里贝尼之达尔海拉特经学院（1313年）。'), T_STD, FAC, ORD))]
    ADDSPEC[SON] = [(J(50, 1345, 'eastern Bengal around Sonargaon with Comilla, Noakhali, Chittagong and northern Sylhet', '索纳尔冈周围之东孟加拉，并库米拉、诺阿卡利、吉大港与锡尔赫特北部', 1.9),
                     CC(g('B', 'Ibn Battuta found Sonargaon prosperous and cheap; roads and embankments built.', '伊本·白图泰见索纳尔冈富庶物贱；修筑道路与堤防。'), g('B', 'Took Chittagong (1340) and beat Lakhnauti in river warfare.', '取吉大港（1340年），于河战中胜勒克瑙蒂。'), g('C', 'Mosques and tombs; patron of Sufis.', '清真寺与陵墓；礼遇苏非。'), T_STD, KG, ORD))]
if OIN:
    ADDSPEC[OIN] = [(J(40, 1370, 'Tirhut north of the Ganges', '恒河以北之蒂鲁特', 1.45),
                     CC(AGR, g('D', 'Kings installed and removed by Delhi; Ganeshvara killed by Aslan.', '国王由德里立废；伽内湿婆罗为阿斯兰所杀。'), le('C', 'Sanskrit learning at Mithila.', '弥提罗之梵学。'), T_STD, g('D', 'Feudatory kings appointed by the Tughluq sultan.', '图格鲁克苏丹所任之藩属国王。'), ORD)),
                    (J(43, 1450, 'Tirhut', '蒂鲁特', 1.6),
                     CC(AGR, g('C', 'Shivasimha and Bhairavasimha claimed victories but were checked by Delhi and Bengal.', '湿婆僧诃与拜拉瓦僧诃自称胜绩，然为德里与孟加拉所制。'), g('A', 'Vidyapati\'s Maithili songs and the Navya-nyaya school of Mithila.', '维迪亚帕蒂之迈蒂利语歌诗与弥提罗之新正理学派。'), T_STD, KG, ORD))]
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
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S162)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
SUL, MALIK, KING, QUEEN, RAJA, MRJ, MRJD, HAZ = ('title.sultan', 'title.malik', 'title.king', 'title.queen', 'title.raja', 'title.maharaja',
                                                'title.maharajadhiraja', 'title.hazrat_i_ala')

# Karnats of Mithila (enwiki "Karnats of Mithila", rulers table)
LK = ('enwiki "Karnats of Mithila"', '英文维基“弥提罗之迦尔纳塔”')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R008220', 'Nānyadeva', '那尼耶提婆', 1097, 1147, 'took the land on 10 July 1097 (Simraungadh pillar)', '1097年7月10日取得其地（辛姆朗加德石柱）', 'Nanyadeva'),
        ('R008221', 'Gaṅgadeva', '伽伽提婆', 1147, 1187, 'his brother Malladeva held the north-east', '其弟摩罗提婆据东北部', 'Gangadeva'),
        ('R008222', 'Narasiṃhadeva', '那罗僧诃提婆', 1187, 1227, 'enwiki text: succeeded in 1188', '英文维基正文：1188年继位', 'Narsimhadeva'),
        ('R008223', 'Rāmasiṃhadeva', '罗摩僧诃提婆', 1227, 1285, '', '', 'Ramasimhadeva'),
        ('R008224', 'Śaktisiṃhadeva', '奢底僧诃提婆', 1285, 1304, 'the enwiki text gives Harisimhadeva from 1295', '英文维基正文作诃利僧诃提婆1295年起', 'Shaktisimhadeva'),
        ('R008225', 'Harisiṃhadeva', '诃利僧诃提婆', 1304, 1324, 'fled to the hills when Ghiyath al-Din Tughluq took Simraungadh (1324)', '吉亚斯丁·图格鲁克攻取辛姆朗加德时遁入山地（1324年）', 'Harisimhadeva')]:
    R(KAR, rid, en, zh, s, e, MRJ, lst=LK, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Khasa Kingdom (enwiki "Khasa Kingdom": Tucci's list and the Tibetological list of Petech, Vitali and Tucci)
LKH = ('enwiki "Khasa Kingdom" (Tucci; Petech)', '英文维基“卡萨王国”（图齐；伯戴克）')
KHR = [('Nāgarāja', '那伽罗阇', 1100, '', 'circa', 'exact', RAJA, 'disputed', 'Javeshvara; Naga lde of the Tibetan chronicles, early 12th century (Petech)', '贾维什瓦拉；藏文编年之那嘎德，12世纪初（伯戴克）', 'Nagaraja'),
       ('Krācalla', '克拉恰拉', 1207, 1223, 'circa', 'circa', MRJD, 'probable', 'copper plate of Pausha, Shaka 1145 (1223) at Baleshwar; Grags pa lde, fl. 1225', '巴雷什瓦尔之沙迦1145年（1223年）铜板；扎巴德，1225年见于记载', 'Krachalla'),
       ('Aśokacalla', '阿育恰拉', 1223, 1287, 'circa', 'circa', MRJD, 'probable', 'grants at Bodh Gaya as Khasha-rajadhiraja (1255, 1278)', '以卡萨众王之王之名于菩提伽耶施地（1255、1278年）', 'Ashoka Challa'),
       ('Jitārimalla', '吉多利·摩腊', 1287, 1293, 'floruit', 'floruit', MRJD, 'probable', 'fl. 1287–1293 (Petech); raided the Kathmandu valley', '1287—1293年见于记载（伯戴克）；入寇加德满都谷地', 'Jitari Malla'),
       ('Ripumalla', '利普·摩腊', 1312, 1314, 'floruit', 'floruit', MRJD, 'probable', 'Lumbini and Nigali Sagar inscriptions (Shaka 1234 = 1312)', '蓝毗尼与尼加利萨加尔铭文（沙迦1234年＝1312年）', 'Ripu Malla'),
       ('Ādityamalla', '阿迭多·摩腊', 1321, 1328, 'circa', 'circa', MRJD, 'probable', 'son of Jitari Malla', '吉多利·摩腊之子', 'Aditya Malla'),
       ('Puṇyamalla', '布尼耶·摩腊', 1336, 1338, 'floruit', 'circa', MRJD, 'probable', 'of the Purang royal house; fl. 1336–1339', '出自普兰王族；1336—1339年见于记载', 'Punya Malla'),
       ('Pṛthvīmalla', '普利提维·摩腊', 1338, 1358, 'circa', 'circa', MRJD, 'probable', 'ruled 1338–1358 (asianart.com); Dullu pillar 1357, Jumla gold plate 1356; fl. 1354–1358 (Petech)', '在位1338—1358年（asianart.com）；杜卢石柱1357年、久姆拉金板1356年；1354—1358年见于记载（伯戴克）', 'Prithvi Malla')]
for en, zh, s, e, sp_, ep_, ti, ce, xe, xz, ae in KHR:
    R(KHA, None, en, zh, s, e, ti, sp=sp_, ep=ep_, cert=ce, lst=LKH, src='enwiki;asianart_khasa', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
if A5:
    R(KHA, None, 'Abhayamalla', '阿跋耶·摩腊', 1376, 1391, MRJD, sp='circa', ep='circa', cert='disputed', lst=LKH, src='enwiki;asianart_khasa',
      x_en='son of Surya Malla; appears briefly in an inscription, not in the Tibetan chronicles', x_zh='苏利耶·摩腊之子；短暂见于一铭文，不见于藏文编年', alt_en='Abhaya Malla', alt_zh='阿跋耶·摩腊')

# Malla dynasty (enwiki "List of Malla kings of Nepal")
LM = ('enwiki "List of Malla kings of Nepal"', '英文维基“尼泊尔摩腊诸王列表”')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R009267', 'Arideva Malla', '阿里提婆·摩腊', 1201, 1216, 'first Malla king; lineage debated', '首位摩腊王；世系有争议', 'Ari Malla'),
        ('R009268', 'Abhaya Malla', '阿跋耶·摩腊', 1216, 1255, 'died in the earthquake of 1255', '殁于1255年地震', ''),
        ('R009269', 'Jayadeva Malla', '阇耶提婆·摩腊', 1255, 1258, 'deposed; the last of Arideva\'s line', '被废；阿里提婆一系之末', ''),
        ('R009270', 'Jayabhīmadeva', '阇耶毗摩提婆', 1258, 1271, 'of the Bhonta house; joint king under the agreement of 1258', '彭塔家族；依1258年协议为共治王', 'Jayabhimadeva'),
        ('R009271', 'Jayasiṃha Malla', '阇耶僧诃·摩腊', 1258, 1271, 'of the Tripura house; joint king under the same agreement; deposed', '特里普拉家族；依同一协议为共治王；被废', 'Jayasimha Malla'),
        ('R009272', 'Ananta Malla', '阿难多·摩腊', 1274, 1308, 'died 14 August 1308; the throne then vacant for five years', '卒于1308年8月14日；此后王位空悬五年', ''),
        ('R009273', 'Jayānandadeva', '阇耶难陀提婆', 1313, 1320, 'administration held by Rudra Malla', '政务操于鲁陀罗·摩腊', 'Jayanandadeva'),
        ('R009274', 'Jayāri Malla', '阇耶利·摩腊', 1320, 1344, 'faced two Khasa invasions', '两遭卡萨入侵', 'Jayari Malla'),
        ('R009275', 'Jayarājadeva', '阇耶罗阇提婆', 1348, 1361, 'figurehead; Devaladevi controlled the kingdom; Ilyas Shah\'s raid', '傀儡；德瓦拉德维掌国；伊利亚斯沙袭掠', 'Jayarajadeva'),
        ('R009276', 'Jayārjunadeva', '阇耶阿周那提婆', 1360, 1381, 'exiled by Jayasthiti Malla', '为阇耶悉提·摩腊所逐', 'Jayarjunadeva'),
        ('R009277', 'Jayasthiti Malla', '阇耶悉提·摩腊', 1382, 1395, 'reunited the valley and codified its laws', '统一谷地并编纂法律', ''),
        ('R009278', 'Jayadharma Malla', '阇耶达摩·摩腊', 1395, 1408, '', '', ''),
        ('R009279', 'Jayajyotir Malla', '阇耶耆多尔·摩腊', 1408, 1428, '', '', ''),
        ('R009280', 'Jayayakṣa Malla', '阇耶耶乞叉·摩腊', 1428, 1482, 'died 1 March 1482; the valley divided among his sons', '卒于1482年3月1日；谷地为其诸子所分', 'Yaksha Malla')]:
    R(MAL, rid, en, zh, s, e, MRJ, lst=LM, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh if ae else '')

# Khalji dynasty of Bengal (enwiki "Khalji dynasty (Bengal)", list of rulers)
LKB = ('enwiki "Khalji dynasty (Bengal)"', '英文维基“哈尔吉王朝（孟加拉）”')
for rid, en, zh, s, e, ti, xe, xz, ae in [
        ('R009297', 'Ikhtiyār al-Dīn Muḥammad Bakhtiyār Khaljī', '伊赫蒂亚尔丁·穆罕默德·巴赫提亚尔·哈尔吉', 1204, 1206, MALIK, 'Ghurid commander, Malik al-Ghazi; died after the Tibet campaign', '古尔将领，号胜利之马利克；西藏远征后卒', 'Bakhtiyar Khalji'),
        ('R009298', 'ʿIzz al-Dīn Muḥammad Shīrān Khaljī', '伊兹丁·穆罕默德·希兰·哈尔吉', 1206, 1208, MALIK, 'chosen by the Khalji nobles; defeated by the Delhi army', '哈尔吉贵族所推；为德里军所败', 'Muhammad Shiran Khalji'),
        ('R009299', 'Ḥusām al-Dīn ʿIwaḍ Khaljī', '侯赛姆丁·伊瓦兹·哈尔吉', 1208, 1210, MALIK, 'first term, as Delhi\'s vassal', '首任，为德里藩臣', 'Iwaz Khalji'),
        ('R009300', 'ʿAlāʾ al-Dīn ʿAlī Mardān Khaljī', '阿拉丁·阿里·马尔丹·哈尔吉', 1210, 1212, SUL, 'took the title of sultan after Aibak\'s death; killed by the Khalji nobles', '艾伊拜克死后称苏丹；为哈尔吉贵族所杀', 'Ali Mardan Khalji'),
        ('R009301', 'Ghiyāth al-Dīn ʿIwaḍ Shāh', '吉亚斯丁·伊瓦兹沙', 1212, 1227, SUL, 'second term, as sultan; killed by Nasir al-Din Mahmud', '第二任，称苏丹；为纳西尔丁·马哈茂德所杀', 'Iwaz Shah')]:
    R(KHB, rid, en, zh, s, e, ti, lst=LKB, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
if A1:
    DROP('R009302', 'Daulat Shah (1229–1230) ruled after the span ends (1227); his revolt is the nominal end (S162 D1 a)')
    DROP('R009303', 'Balka Khalji (1231) ruled after the span ends (1227); his revolt is the nominal end (S162 D1 a)')
else:
    R(KHB, 'R009302', 'ʿAlāʾ al-Dīn Dawlat Shāh', '阿拉丁·道拉特沙', 1229, 1230, SUL, lst=LKB, cert='disputed', x_en='styled Shahanshah on his coins', x_zh='钱币上称众王之王', alt_en='Daulat Shah bin Maudud', alt_zh='道拉特沙·本·毛杜德')
    R(KHB, 'R009303', 'Ikhtiyār al-Dīn Balkā Khaljī', '伊赫蒂亚尔丁·巴尔卡·哈尔吉', 1231, 1231, MALIK, lst=LKB, cert='disputed', x_en='defeated by Iltutmish', x_zh='为伊勒图特米什所败', alt_en='Balka Khalji', alt_zh='巴尔卡·哈尔吉')

# Bengal Sultanate (enwiki "Bengal Sultanate", rulers tables; CHI III's older dates noted where they differ)
LB = ('enwiki "Bengal Sultanate"', '英文维基“孟加拉苏丹国”')
SB = 'enwiki;chi3_bengal'
if A2:
    R(BEN, None, 'ʿAlāʾ al-Dīn ʿAlī Shāh', '阿拉丁·阿里沙', 1339, 1342, SUL, lst=LB, src=SB, x_en='proclaimed king at Lakhnauti (1339) and moved the capital to Pandua; killed by Ilyas Shah (1345 in CHI III)', x_zh='于勒克瑙蒂称王（1339年）并迁都潘杜阿；为伊利亚斯沙所杀（《剑桥印度史》第3卷作1345年）', alt_en='Alauddin Ali Shah', alt_zh='阿拉丁·阿里沙')
for rid, en, zh, s, e, ti, xe, xz, ae in [
        ('R013380', 'Shams al-Dīn Ilyās Shāh', '沙姆斯丁·伊利亚斯沙', 1342 if A2 else 1352, 1358, SUL, 'king at Lakhnauti from 1342 (1345 in CHI III); united Bengal (1352)', '1342年起为勒克瑙蒂之王（《剑桥印度史》第3卷作1345年）；统一孟加拉（1352年）', 'Shamsuddin Ilyas Shah'),
        ('R013381', 'Sikandar Shāh', '西坎达尔沙', 1358, 1390, SUL, 'killed fighting his son Azam Shah', '与其子阿扎姆沙交战而死', 'Sikandar Shah'),
        ('R013382', 'Ghiyāth al-Dīn Aʿẓam Shāh', '吉亚斯丁·阿扎姆沙', 1390, 1411, SUL, 'CHI III: died 1396', '《剑桥印度史》第3卷：卒于1396年', 'Ghiyasuddin Azam Shah'),
        ('R013383', 'Sayf al-Dīn Ḥamza Shāh', '赛福丁·哈姆扎沙', 1411, 1413, SUL, '', '', 'Saifuddin Hamza Shah'),
        ('R013385', 'Nāṣir al-Dīn Muḥammad Shāh', '纳西尔丁·穆罕默德沙', 1413, 1413, SUL, 'son of Hamza Shah; coins of Muazzamabad', '哈姆扎沙之子；穆阿扎马巴德钱币', 'Nasiruddin Muhammad Shah'),
        ('R013384', 'Shihāb al-Dīn Bāyazīd Shāh', '希哈卜丁·巴亚济德沙', 1413, 1414, SUL, 'killed by Raja Ganesha', '为拉贾·加内沙所杀', 'Shihabuddin Bayazid Shah'),
        ('R013387', 'ʿAlāʾ al-Dīn Fīrūz Shāh I', '阿拉丁·菲鲁兹沙一世', 1414, 1414, SUL, 'son of Bayazid Shah; killed by Raja Ganesha', '巴亚济德沙之子；为拉贾·加内沙所杀', 'Alauddin Firuz Shah I'),
        ('R013386', 'Rājā Gaṇeśa', '拉贾·加内沙', 1414, 1415, RAJA, 'Hindu landowner who seized power; first period', '夺权之印度教地主；第一次', 'Raja Ganesha'),
        ('R013388', 'Jalāl al-Dīn Muḥammad Shāh', '贾拉勒丁·穆罕默德沙', 1415, 1416, SUL, 'son of Raja Ganesha, a convert to Islam; first period', '拉贾·加内沙之子，改宗伊斯兰教；第一次', 'Jalaluddin Muhammad Shah'),
        ('R013389', 'Rājā Gaṇeśa', '拉贾·加内沙', 1416, 1418, RAJA, 'second period', '第二次', 'Raja Ganesha'),
        ('R013390', 'Jalāl al-Dīn Muḥammad Shāh', '贾拉勒丁·穆罕默德沙', 1418, 1433, SUL, 'second period; CHI III: 1414–1431', '第二次；《剑桥印度史》第3卷：1414—1431年', 'Jalaluddin Muhammad Shah'),
        ('R013391', 'Shams al-Dīn Aḥmad Shāh', '沙姆斯丁·艾哈迈德沙', 1433, 1435, SUL, 'CHI III: 1431–1442', '《剑桥印度史》第3卷：1431—1442年', 'Shamsuddin Ahmad Shah'),
        ('R013392', 'Nāṣir al-Dīn Maḥmūd Shāh I', '纳西尔丁·马哈茂德沙一世', 1435, 1459, SUL, 'restored the Ilyas Shahi house; moved the capital to Gaur', '复辟伊利亚斯沙希家族；迁都高尔', 'Nasiruddin Mahmud Shah'),
        ('R013393', 'Rukn al-Dīn Bārbak Shāh', '鲁克努丁·巴尔巴克沙', 1459, 1474, SUL, '', '', 'Rukunuddin Barbak Shah'),
        ('R013394', 'Shams al-Dīn Yūsuf Shāh', '沙姆斯丁·优素福沙', 1474, 1481, SUL, '', '', 'Shamsuddin Yusuf Shah'),
        ('R013395', 'Sikandar Shāh II', '西坎达尔沙二世', 1481, 1481, SUL, 'deposed almost at once', '几乎即刻被废', 'Nuruddin Sikandar Shah'),
        ('R013396', 'Jalāl al-Dīn Fatḥ Shāh', '贾拉勒丁·法特赫沙', 1481, 1487, SUL, 'killed by the Abyssinian guards (1486 in CHI III)', '为阿比西尼亚卫队所杀（《剑桥印度史》第3卷作1486年）', 'Jalaluddin Fateh Shah'),
        ('R013397', 'Bārbak Shāh', '巴尔巴克沙', 1487, 1487, SUL, 'the Abyssinian eunuch Sultan Shahzada; killed by Indil Khan', '阿比西尼亚宦官苏丹·沙扎达；为因迪尔汗所杀', 'Shahzada Barbak'),
        ('R013398', 'Sayf al-Dīn Fīrūz Shāh', '赛福丁·菲鲁兹沙', 1487, 1489, SUL, 'Indil Khan, an Abyssinian commander', '阿比西尼亚将领因迪尔汗', 'Saifuddin Firuz Shah'),
        ('R013399', 'Nāṣir al-Dīn Maḥmūd Shāh II', '纳西尔丁·马哈茂德沙二世', 1489, 1490, SUL, 'killed by Sidi Badr', '为西迪·巴德尔所杀', 'Mahmud Shah II'),
        ('R013400', 'Shams al-Dīn Muẓaffar Shāh', '沙姆斯丁·穆扎法尔沙', 1490, 1494, SUL, 'Sidi Badr; killed in a sortie at Gaur', '西迪·巴德尔；于高尔突围时被杀', 'Shamsuddin Muzaffar Shah'),
        ('R013401', 'ʿAlāʾ al-Dīn Ḥusayn Shāh', '阿拉丁·侯赛因沙', 1494, 1518, SUL, 'elected by the nobles (1493 in CHI III)', '贵族推举（《剑桥印度史》第3卷作1493年）', 'Alauddin Husain Shah'),
        ('R013402', 'Nāṣir al-Dīn Nuṣrat Shāh', '纳西尔丁·努斯拉特沙', 1518, 1533, SUL, 'murdered (1533)', '被杀（1533年）', 'Nasiruddin Nasrat Shah'),
        ('R013403', 'ʿAlāʾ al-Dīn Fīrūz Shāh II', '阿拉丁·菲鲁兹沙二世', 1533, 1533, SUL, 'murdered after about three months', '约三月后被杀', 'Alauddin Firuz Shah'),
        ('R013404', 'Ghiyāth al-Dīn Maḥmūd Shāh', '吉亚斯丁·马哈茂德沙', 1533, 1538, SUL, 'Sher Khan sacked Gaur (6 April 1538: CHI III)', '舍尔汗劫掠高尔（1538年4月6日：《剑桥印度史》第3卷）', 'Ghiyasuddin Mahmud Shah')]:
    R(BEN, rid, en, zh, s, e, ti, lst=LB, src=SB, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Bengal Sultanate (Muhammad Shahi and Karrani) (enwiki "Bengal Sultanate" and "Karrani dynasty")
LBR = ('enwiki "Bengal Sultanate"; "Karrani dynasty"', '英文维基“孟加拉苏丹国”；“卡拉尼王朝”')
for rid, en, zh, s, e, ti, xe, xz, ae in [
        ('R013405', 'Shams al-Dīn Muḥammad Shāh', '沙姆斯丁·穆罕默德沙', 1554, 1555, SUL, 'Muhammad Khan Sur, the Sur governor; killed fighting Hemu', '苏尔总督穆罕默德汗·苏尔；与赫穆交战阵亡', 'Muhammad Khan Sur'),
        ('R013406', 'Ghiyāth al-Dīn Bahādur Shāh II', '吉亚斯丁·巴哈杜尔沙二世', 1555, 1561, SUL, 'Khizr Khan Suri, son of Muhammad Shah', '穆罕默德沙之子希兹尔汗·苏里', 'Khizr Khan Suri'),
        ('R013407', 'Ghiyāth al-Dīn Jalāl Shāh', '吉亚斯丁·贾拉勒沙', 1561, 1563, SUL, 'brother of Bahadur Shah II', '巴哈杜尔沙二世之弟', 'Ghiyasuddin Jalal Shah'),
        ('R013408', 'Ghiyāth al-Dīn Bahādur Shāh III', '吉亚斯丁·巴哈杜尔沙三世', 1563, 1564, SUL, 'killed by Taj Khan Karrani', '为塔吉汗·卡拉尼所杀', 'Ghiyasuddin Bahadur Shah III'),
        ('R013409', 'Tāj Khān Karrānī', '塔吉汗·卡拉尼', 1564, 1566, SUL, 'former officer of Sher Shah', '舍尔沙旧部', 'Taj Khan Karrani'),
        ('R013410', 'Sulaymān Khān Karrānī', '苏莱曼汗·卡拉尼', 1566, 1572, HAZ, 'did not take the title of sultan; had the khutba read for Akbar', '不称苏丹；呼图白为阿克巴诵读', 'Sulaiman Khan Karrani'),
        ('R013411', 'Bāyazīd Khān Karrānī', '巴亚济德汗·卡拉尼', 1572, 1572, SUL, 'murdered within the year', '当年被杀', 'Bayazid Khan Karrani'),
        ('R013412', 'Dāʾūd Khān Karrānī', '达乌德汗·卡拉尼', 1572, 1576, SUL, 'captured at Rajmahal (12 July 1576) and executed', '于拉杰默哈尔被俘（1576年7月12日）后处死', 'Daud Khan Karrani')]:
    R(BNR, rid, en, zh, s, e, ti, lst=LBR, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Kamata Kingdom (enwiki "Kamata Kingdom" and "Khen dynasty": the list is undated; only rulers with a dated bound are entered)
LKM = ('enwiki "Kamata Kingdom"; "Khen dynasty"', '英文维基“卡马塔王国”；“肯王朝”')
for en, zh, s, e, sp_, ep_, ce, xe, xz, ae in [
        ('Sandhyā', '桑提耶', 1257, '', 'floruit', 'exact', 'probable', 'withstood Yuzbak (1257) and moved to Kamatapur', '抵御尤兹巴克（1257年）并迁都卡马塔普尔', 'Sandhya'),
        ('Pratāpadhvaja', '普拉塔普特瓦阇', 1305, 1325, 'circa', 'circa', 'disputed', 'usurping minister; fought Ghiyath al-Din Bahadur (1321)', '篡位大臣；与吉亚斯丁·巴哈杜尔交战（1321年）', 'Pratapdhvaj'),
        ('Nīladhvaja', '尼拉特瓦阇', 1440, '', 'circa', 'exact', 'disputed', 'first Khen king; removed Mriganka, the last of Arimatta\'s line', '肯王朝首王；除阿里马塔一系末王密里甘卡', 'Niladhwaj'),
        ('Nīlāmbara', '尼兰巴拉', '', 1498, 'exact', 'exact', 'probable', 'last Khen king; Kamatapur taken by Alauddin Husain Shah (1498)', '肯王朝末王；卡马塔普尔为阿拉丁·侯赛因沙所取（1498年）', 'Nilambar')]:
    R(KAM, None, en, zh, s, e, RAJA, sp=sp_, ep=ep_, cert=ce, lst=LKM, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Koch dynasty (enwiki "Koch dynasty"; "Cooch Behar State", list of rajas)
LKC = ('enwiki "Koch dynasty"; "Cooch Behar State"', '英文维基“科奇王朝”；“库奇比哈尔土邦”')
R(KOC, 'R015089', 'Biśva Siṃha', '毗湿婆·辛哈', 1515, 1540, MRJ, lst=LKC, x_en='Bisu; proclaimed king of Kamata (1515)', x_zh='毕苏；称卡马塔王（1515年）', alt_en='Biswa Singha', alt_zh='毗湿婆·辛哈')
R(KOC, 'R015090', 'Naranārāyaṇa', '那罗·那罗延', 1540, 1587, MRJ, lst=LKC, x_en='Cooch Behar list: 1533–1587; his brother Chilarai commanded the army', x_zh='库奇比哈尔列表：1533—1587年；其弟奇拉莱统军', alt_en='Nara Narayan', alt_zh='那罗·那罗延')
KB_ROWS = [('Lakṣmīnārāyaṇa', '拉克什米·那罗延', 1587, 1621, 'exact', 'exact', 'submitted in person to Islam Khan (1609)', '亲赴伊斯兰汗处归附（1609年）', 'Lakshmi Narayan'),
           ('Vīranārāyaṇa', '毗罗·那罗延', 1621, 1626, 'exact', 'exact', '', '', 'Bir Narayan'),
           ('Prāṇanārāyaṇa', '普兰·那罗延', 1626, 1665, 'exact', 'exact', 'fled to Bhutan before Mir Jumla (1661) and returned (1663)', '于米尔·朱木拉前逃往不丹（1661年），后复归（1663年）', 'Pran Narayan'),
           ('Madanārāyaṇa', '马丹·那罗延', 1665, 1680, 'exact', 'exact', 'Mod Narayan', '莫德·那罗延', 'Mad Narayan'),
           ('Vāsudevanārāyaṇa', '婆薮提婆·那罗延', 1680, 1682, 'exact', 'exact', 'killed with the royal family by the Nazir\'s sons', '与王族同为纳齐尔诸子所杀', 'Basudev Narayan'),
           ('Mahendranārāyaṇa', '摩亨陀罗·那罗延', 1682, 1693, 'exact', 'exact', 'crowned aged five by the Raikats', '五岁时由赖卡特拥立', 'Mahendra Narayan'),
           ('Rūpanārāyaṇa', '鲁普·那罗延', 1693, 1714, 'exact', 'circa', 'grandson of the Nazir Mahi Narayan; moved the capital to Guriahati; to 1714 or 1715', '纳齐尔摩希·那罗延之孙；迁都古里亚哈蒂；至1714或1715年', 'Rup Narayan'),
           ('Upendranārāyaṇa', '乌彭陀罗·那罗延', 1714, 1763, 'circa', 'exact', '', '', 'Upendra Narayan'),
           ('Devendranārāyaṇa', '提婆因陀罗·那罗延', 1763, 1765, 'exact', 'exact', 'assassinated (12 August 1765) aged six', '六岁时遇刺（1765年8月12日）', 'Debendra Narayan'),
           ('Dhairjendranārāyaṇa', '代尔金陀罗·那罗延', 1765, 1770, 'exact', 'exact', 'first reign; a puppet of the Bhutanese envoy, taken to Punakha', '第一次在位；不丹使节之傀儡，被押往普那卡', 'Dhairjendra Narayan'),
           ('Rājendranārāyaṇa', '罗阇因陀罗·那罗延', 1770, 1772, 'exact', 'exact', 'crowned by the Deb Raja of Bhutan as nominal ruler', '不丹第悉所立之名义统治者', 'Rajendra Narayan'),
           ('Dharendranārāyaṇa', '达伦陀罗·那罗延', 1772, 1773, 'exact', 'exact', 'enthroned by the court; made the treaty with the East India Company (1773); the list gives 1772 and 1774–1775', '朝臣所立；与东印度公司订约（1773年）；列表作1772年及1774—1775年', 'Dharendra Narayan')]
if A6:                                         # rows inside the dependency gap are not stored (Goryeo precedent); rows across a gap are cut
    KB_ROWS[0] = ('Lakṣmīnārāyaṇa', '拉克什米·那罗延', 1587, 1609, 'exact', 'exact', 'reigned to 1621; the row ends at his submission in person to Islam Khan (1609), which opens the dependency gap', '在位至1621年；本行止于其亲赴伊斯兰汗处归附（1609年），依附中断自此始', 'Lakshmi Narayan')
    del KB_ROWS[1]
    KB_ROWS[1] = ('Prāṇanārāyaṇa', '普兰·那罗延', 1658, 1661, 'exact', 'exact', 'raja from 1626; the row starts with span 2 (his declaration of independence, 1658) and ends at Mir Jumla\'s invasion (1661)', '1626年起为罗阇；本行始于第二时段（其宣布独立，1658年），止于米尔·朱木拉入侵（1661年）', 'Pran Narayan')
else:
    KB_ROWS[2] = ('Prāṇanārāyaṇa', '普兰·那罗延', 1626, 1661, 'exact', 'exact', 'fled to Bhutan before Mir Jumla (1661)', '于米尔·朱木拉前逃往不丹（1661年）', 'Pran Narayan')
KB_ROWS.insert(3 if not A6 else 2, ('Prāṇanārāyaṇa', '普兰·那罗延', 1663, 1665, 'exact', 'exact', 'second row: returned from Bhutan when the Mughals withdrew (1663); pact with Shaista Khan (1664)', '第二行：莫卧儿撤军后自不丹复归（1663年）；与沙伊斯塔汗议和（1664年）', 'Pran Narayan'))
for en, zh, s, e, sp_, ep_, xe, xz, ae in KB_ROWS:
    R(KOC, None, en, zh, s, e, RAJA, sp=sp_, ep=ep_, lst=LKC, src='enwiki;ons_coochbehar', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Koch Hajo (enwiki "Koch Hajo")
LKH2 = ('enwiki "Koch Hajo"', '英文维基“科奇哈约”')
R(HAJ, None, 'Raghudeva Nārāyaṇa', '拉古提婆·那罗延', 1581, 1603, RAJA, lst=LKH2, x_en='son of Chilarai; proclaimed king at Barnagar (1581)', x_zh='奇拉莱之子；于巴尔纳加尔自立为王（1581年）', alt_en='Raghudev', alt_zh='拉古提婆')
R(HAJ, None, 'Parīkṣit Nārāyaṇa', '帕里克希特·那罗延', 1603, 1613, RAJA, lst=LKH2, x_en='surrendered to the Mughals and died before taking up his vassal rule', x_zh='降于莫卧儿，未及就藩而卒', alt_en='Parikshit Narayan', alt_zh='帕里克希特·那罗延')
if LAK:
    LL = ('enwiki "Nasiruddin Bughra Khan"; "Rukunuddin Kaikaus"; "Shamsuddin Firuz Shah"; "Ghiyasuddin Bahadur Shah"', '英文维基布格拉汗、凯考斯、菲鲁兹沙、巴哈杜尔沙诸条')
    for en, zh, s, e, xe, xz, ae in [
            ('Nāṣir al-Dīn Maḥmūd Bughrā Khān', '纳西尔丁·马哈茂德·布格拉汗', 1287, 1291, 'son of Balban; abdicated (1291)', '巴尔班之子；退位（1291年）', 'Bughra Khan'),
            ('Rukn al-Dīn Kaykāʾūs', '鲁克努丁·凯考斯', 1291, 1301, 'son of Bughra Khan; CHI III: died 1302', '布格拉汗之子；《剑桥印度史》第3卷：卒于1302年', 'Rukunuddin Kaikaus'),
            ('Shams al-Dīn Fīrūz Shāh', '沙姆斯丁·菲鲁兹沙', 1301, 1322, 'probably Firuz Aitigin, a noble of Bughra Khan\'s court; CHI III: died 1318', '或即布格拉汗宫廷贵族菲鲁兹·艾提金；《剑桥印度史》第3卷：卒于1318年', 'Shamsuddin Firuz Shah'),
            ('Ghiyāth al-Dīn Bahādur Shāh', '吉亚斯丁·巴哈杜尔沙', 1322, 1324, 'son of Firuz Shah; carried captive to Delhi (1324)', '菲鲁兹沙之子；被俘往德里（1324年）', 'Ghiyasuddin Bahadur Shah I')]:
        R(LAK, None, en, zh, s, e, SUL, lst=LL, src='enwiki;chi3_bengal', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
    LS = ('enwiki "Mubarak Shahi dynasty"', '英文维基“穆巴拉克沙希王朝”')
    R(SON, None, 'Fakhr al-Dīn Mubārak Shāh', '法赫鲁丁·穆巴拉克沙', 1338, 1349, SUL, lst=LS, src='enwiki;chi3_bengal', x_en='CHI III: royal title from 1336', x_zh='《剑桥印度史》第3卷：1336年起称王', alt_en='Fakhruddin Mubarak Shah', alt_zh='法赫鲁丁·穆巴拉克沙')
    R(SON, None, 'Ikhtiyār al-Dīn Ghāzī Shāh', '伊赫蒂亚尔丁·加齐沙', 1349, 1352, SUL, lst=LS, src='enwiki;chi3_bengal', x_en='probably the son of Mubarak Shah; expelled by Ilyas Shah (1352)', x_zh='或为穆巴拉克沙之子；为伊利亚斯沙所逐（1352年）', alt_en='Ikhtiyaruddin Ghazi Shah', alt_zh='伊赫蒂亚尔丁·加齐沙')
if OIN:
    LO = ('enwiki "Oiniwar dynasty"; dates from EI 32', '英文维基“奥伊尼瓦尔王朝”；年代据《印度铭文集》第32卷')
    for en, zh, s, e, sp_, ep_, ti, xe, xz, ae in [
            ('Kāmeśvara Ṭhakkura', '迦梅湿婆罗·塔库尔', 1353, '', 'circa', 'exact', RAJA, 'given Tirhut by Firuz Shah Tughluq, who soon replaced him', '菲鲁兹·沙·图格鲁克授以蒂鲁特，旋即更替', 'Kameshwar Thakur'),
            ('Bhogīśvara Ṭhakkura', '博吉湿婆罗·塔库尔', '', 1360, 'exact', 'circa', RAJA, 'son of Kameshvara, friend of Firuz Shah; death 1360 in a doubtful tradition', '迦梅湿婆罗之子，菲鲁兹沙之友；卒年1360据存疑传统', 'Bhogishvara'),
            ('Gaṇeśvara Ṭhakkura', '伽内湿婆罗·塔库尔', '', 1371, 'exact', 'circa', RAJA, 'killed by Aslan (c. 1371)', '为阿斯兰所杀（约1371年）', 'Ganeshvara'),
            ('Kīrtisiṃha', '吉帝僧诃', 1400, '', 'circa', 'exact', RAJA, 'restored with the help of Ibrahim Shah of Jaunpur; subject of Vidyapati\'s Kirtilata', '借江布尔伊卜拉欣沙之助复立；维迪亚帕蒂《吉帝蔓》所颂', 'Kirti Singh'),
            ('Devasiṃha', '德瓦僧诃', '', 1413, 'exact', 'circa', RAJA, 'Garudanarayana; ruled from Devakuli', '迦楼罗那罗延；都德瓦库利', 'Devasimha'),
            ('Śivasiṃha', '湿婆僧诃', 1413, 1416, 'circa', 'circa', RAJA, 'ruling Tirhut in 1411 with his father; gold coins; defeated and taken to Delhi', '1411年与其父共治蒂鲁特；铸金币；败后被押往德里', 'Shiva Singh'),
            ('Lakhimādevī', '拉基玛女王', 1416, 1428, 'circa', 'circa', QUEEN, 'queen of Shivasimha; ruled 12 years', '湿婆僧诃之后；在位十二年', 'Lakhima Devi'),
            ('Padmasiṃha', '钵头摩僧诃', 1428, 1431, 'circa', 'circa', RAJA, 'brother of Shivasimha', '湿婆僧诃之弟', 'Padma Singh'),
            ('Viśvāsadevī', '维希瓦萨女王', 1431, 1443, 'circa', 'circa', QUEEN, 'queen of Padmasimha; ruled 12 years', '钵头摩僧诃之后；在位十二年', 'Vishwasa Devi'),
            ('Bhairavasiṃha', '拜拉瓦僧诃', 1490, 1490, 'floruit', 'floruit', RAJA, 'Harinarayana; silver coins of about his 15th year (c. 1489–1490)', '诃利那罗延；约其在位第十五年之银币（约1489—1490年）', 'Bhairav Singh'),
            ('Lakṣmīnātha', '拉克什米纳塔', '', 1526, 'exact', 'exact', RAJA, 'Kamsanarayana; killed by Nusrat Shah of Bengal', '甘沙那罗延；为孟加拉之努斯拉特沙所杀', 'Laxminath Singh Deva')]:
        R(OIN, None, en, zh, s, e, ti, sp=sp_, ep=ep_, cert='disputed', lst=LO, src='enwiki;ei32_oinvar', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
for pid in BATCH:
    left = [r['ruler_id'] for r in d.rulers(pid) if r['ruler_id'] not in USED and int(r['ruler_id'][1:]) <= 26470]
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
ABS = 'gov.mon.absolute'
SUN, HIN, BUD = 'rel.sunni_islam', 'rel.hinduism', 'rel.buddhism'
PER, SKT, BNG, NEW, NEP, MAI, ASM = 'lang.persian', 'lang.sanskrit', 'lang.bengali', 'lang.newar', 'lang.nepali', 'lang.maithili', 'lang.assamese'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', gnote[0], gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed' if i else 'probable')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(eths):
        att(pid, 'ethnic_group', val, 'ruling', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
L_PER = (PER, None, None, 'Persian chancery and court', '波斯文书衙署与宫廷', 'probable')
R_SUN = (SUN, None, None, 'Sunni (Hanafi) sultans', '逊尼派（哈乃斐派）苏丹', 'probable')
R_HIN = (HIN, None, None, 'Hindu kings', '印度教诸王', 'probable')
basic(KAR, [('place.simraungadh', None, None, 'Simraungadh', '辛姆朗加德'), ('place.darbhanga', 1147, None, 'Darbhanga, second capital from Gangadeva', '达尔彭加，伽伽提婆起之第二都城')],
      [R_HIN], [(SKT, None, None, 'Sanskrit inscriptions and learning', '梵语铭文与学术', 'probable'), (MAI, 1285, None, 'Maithili prose at Harisimhadeva\'s court (Varnaratnakara)', '诃利僧诃提婆宫廷之迈蒂利语散文（《辞藻宝库》）', 'probable')],
      [('eth.kannadiga', None, None, 'a house of Karnata (south Indian) origin ruling a Maithil population', '出自卡尔纳塔（南印度）之家族，统治迈蒂利民众', 'disputed')])
basic(KHA, [('place.sinja_valley', None, None, 'Semja (Sinja), with Dullu as the winter seat', '塞姆贾（辛贾），以杜卢为冬都')],
      [(BUD, None, 1336, 'Buddhist kings (Kracalla a "parama saugata"; Bodh Gaya grants)', '佛教诸王（克拉恰拉自称“最胜善逝信徒”；菩提伽耶施地）', 'probable'), (HIN, 1336, None, 'Hindu rites from Punya Malla and Prithvi Malla, with Buddhist formulas kept', '布尼耶·摩腊与普利提维·摩腊起行印度教礼仪，兼存佛教咒语', 'disputed')],
      [(SKT, None, None, 'Sanskrit inscriptions', '梵语铭文', 'probable'), (NEP, 1223, None, 'Khas (early Nepali) in the inscriptions', '铭文中之卡斯语（早期尼泊尔语）', 'disputed')],
      [('eth.khasa', None, None, 'the Khasa Mallas; a Tibetan (Ya rtse) origin of the house in Petech\'s view', '卡萨摩腊；伯戴克以为其家族出自藏人（亚泽）', 'disputed')])
basic(MAL, [('place.bhaktapur', None, None, 'Bhaktapur (Tripura palace)', '巴克塔普尔（特里普拉宫）'), ('place.kathmandu', None, None, 'Kathmandu and Patan, seats of rival houses', '加德满都与帕坦，敌对家族之驻地')],
      [(HIN, None, None, 'Hindu kings, patrons of Newar Buddhism', '印度教诸王，护持尼瓦尔佛教', 'probable')],
      [(SKT, None, None, 'Sanskrit', '梵语', 'probable'), (NEW, None, None, 'Newar (Nepal Bhasa) documents and chronicles', '尼瓦尔语（尼泊尔巴沙）文书与编年', 'probable')],
      [('eth.newar', None, None, 'Newar', '尼瓦尔', 'probable')])
basic(KHB, [('place.lakhnauti', None, None, 'Lakhnauti (Gauda)', '勒克瑙蒂（高达）')], [R_SUN], [L_PER],
      [('eth.turkic', None, None, 'Khalaj, Turkic or Turkified Afghans', '哈拉吉人，突厥人或突厥化之阿富汗人', 'disputed')], gnote=('Khalji maliks and sultans', '哈尔吉诸马利克与苏丹'))
BSEAT = ([('place.pandua', 1339, 1450, 'Pandua (Firuzabad), from Alauddin Ali Shah', '潘杜阿（菲鲁扎巴德），自阿拉丁·阿里沙起')] if A2 else [('place.pandua', 1352, 1450, 'Pandua (Firuzabad)', '潘杜阿（菲鲁扎巴德）')])
basic(BEN, BSEAT + [('place.lakhnauti', 1450, 1538, 'Gaur (Lakhnauti), from Nasir al-Din Mahmud Shah', '高尔（勒克瑙蒂），自纳西尔丁·马哈茂德沙起'), ('place.sonargaon', 1390, 1411, 'Sonargaon, second seat of Azam Shah', '索纳尔冈，阿扎姆沙之第二驻地')],
      [R_SUN], [L_PER, (BNG, 1414, None, 'Bengali at court and in royal patronage of literature', '宫廷与王室文学赞助中之孟加拉语', 'probable')],
      [('eth.persian', None, 1414, 'the Ilyas Shahis, of Sistani origin', '伊利亚斯沙希，出自锡斯坦', 'disputed'), ('eth.bengali', 1414, 1435, 'the House of Ganesha', '加内沙家族', 'probable'),
       ('eth.persian', 1435, 1487, 'the restored Ilyas Shahis', '复辟之伊利亚斯沙希', 'disputed'), ('eth.arab', 1494, None, 'the Hussain Shahis, claiming Sayyid (Arab) descent', '侯赛因沙希，自称赛义德（阿拉伯）后裔', 'disputed')],
      gnote=('Hereditary sultans', '世袭苏丹'))
basic(BNR, [('place.lakhnauti', None, 1565, 'Gaur', '高尔'), ('place.tanda', 1565, None, 'Tanda, from Sulaiman Khan Karrani', '坦达，自苏莱曼汗·卡拉尼起')], [R_SUN], [L_PER],
      [('eth.pashtun', None, None, 'Afghan houses (Sur, Karrani)', '阿富汗家族（苏尔、卡拉尼）', 'probable')], gnote=('Hereditary sultans', '世袭苏丹'))
basic(KAM, [('place.kamatapur', None, None, 'Kamatapur (Gosanimari)', '卡马塔普尔（戈萨尼马里）')], [R_HIN],
      [(SKT, None, None, 'Sanskrit', '梵语', 'probable'), (ASM, 1305, None, 'Early Assamese at the courts of Durlabhnarayan and Indranarayan', '杜尔拉巴那罗延与因陀罗那罗延宫廷之早期阿萨姆语', 'probable')],
      [('eth.assamese', None, None, 'Kamarupi rulers; the Khens of Tibeto-Burman origin', '迦摩缕波统治者；肯王朝或出自藏缅族群', 'disputed')])
basic(KOC, [('place.kamatapur', None, 1693, 'Kamatapur and Atharokotha', '卡马塔普尔与阿塔罗科塔'), ('place.cooch_behar', 1693, None, 'Guriahati (Koch Bihar town), from Rup Narayan', '古里亚哈蒂（库奇比哈尔城），自鲁普·那罗延起')],
      [(HIN, None, None, 'Hindu kings; Ekasarana Vaishnavism the court religion under Lakshmi Narayan', '印度教诸王；拉克什米·那罗延时以一皈依毗湿奴派为宫廷宗教', 'probable')],
      [(SKT, None, None, 'Sanskrit', '梵语', 'probable'), (ASM, None, None, 'Assamese (Kamatapuri) court literature and coins', '阿萨姆语（卡马塔普里语）宫廷文学与钱币', 'probable')],
      [('eth.koch', None, None, 'the Koch royal house', '科奇王族', 'probable')], gnote=('Hereditary rajas', '世袭罗阇'))
basic(HAJ, [('place.kamarupanagara', None, None, 'North Guwahati from about 1596; Barnagar before', '约1596年起北古瓦哈蒂；此前巴尔纳加尔')], [R_HIN],
      [(ASM, None, None, 'Assamese', '阿萨姆语', 'probable')], [('eth.koch', None, None, 'a branch of the Koch royal house', '科奇王族之一支', 'probable')], gnote=('Hereditary rajas', '世袭罗阇'))
if LAK:
    basic(LAK, [('place.lakhnauti', None, None, 'Lakhnauti', '勒克瑙蒂')], [R_SUN], [L_PER], [('eth.turkic', None, None, 'Turkic houses of Balban\'s line and his officers', '巴尔班一系及其部将之突厥家族', 'probable')], gnote=('Hereditary sultans', '世袭苏丹'))
    basic(SON, [('place.sonargaon', None, None, 'Sonargaon', '索纳尔冈')], [R_SUN], [L_PER], [('eth.bengali', None, None, 'a Bengali Muslim house from Noakhali', '出自诺阿卡利之孟加拉穆斯林家族', 'disputed')], gnote=('Hereditary sultans', '世袭苏丹'))
if OIN:
    basic(OIN, [('place.sugauna', None, None, 'Sugauna and other village seats (Devakuli, Gajarathpura)', '苏高纳及其他村邑驻地（德瓦库利、加贾拉塔普拉）')], [R_HIN],
          [(SKT, None, None, 'Sanskrit', '梵语', 'probable'), (MAI, None, None, 'Maithili (Vidyapati)', '迈蒂利语（维迪亚帕蒂）', 'probable')], [('eth.maithil', None, None, 'Maithil Brahmins of the Oini family', '奥伊尼家族之迈蒂利婆罗门', 'probable')])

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
EVS = []
E = EVS.append
EX = dict(start_precision='exact', end_precision='exact')
# Mithila
E(ev('Nanyadeva\'s conquest of Mithila', '那尼耶提婆取弥提罗', 'evt.independence', 1097, 1097, [(KAR, 'party', 'start'), (PALE, 'affected', '')],
     'Nanyadeva, a commander of Karnata origin, "took the land" of Mithila (Simraungadh pillar, 10 July 1097) as Pala power declined after the Varendra rebellion.', '卡尔纳塔出身之将领那尼耶提婆于瓦伦德拉叛乱后波罗衰落之际“取得”弥提罗之地（辛姆朗加德石柱，1097年7月10日）。', start_month=7, start_day=10, **EX))
E(ev('Yashahkarna\'s invasion of Mithila', '耶舍迦尔那入侵弥提罗', 'evt.invasion', 1122, 1124, [(KCH, 'party', ''), (KAR, 'affected', '')],
     'The Kalachuri king Yashahkarna invaded Mithila to recover it and devastated the country, but withdrew without holding it (Berighati inscription).', '迦拉丘里王耶舍迦尔那入侵弥提罗欲收复之，蹂躏其地，然未能据守而退（贝里加蒂铭文）。'))
E(ev('Ghiyath al-Din Tughluq\'s Bengal campaign', '吉亚斯丁·图格鲁克之孟加拉之役', 'evt.invasion', 1324, 1324, [(DEL, 'party', ''), (LAK, 'affected', 'end'), (KAR, 'affected', 'end')],
     'Ghiyath al-Din Tughluq marched into Bengal, put Nasir al-Din on the throne of Lakhnauti as his vassal and carried Ghiyath al-Din Bahadur captive to Delhi; on the way back his army took Simraungadh, and the Karnat king Harisimhadeva fled to the hills.', '吉亚斯丁·图格鲁克进军孟加拉，立纳西尔丁为勒克瑙蒂藩王，俘吉亚斯丁·巴哈杜尔往德里；归途中攻取辛姆朗加德，迦尔纳塔王诃利僧诃提婆遁入山地。', src='enwiki;chi3_bengal', certainty='certain'))
# Khasa and the Kathmandu valley
E(ev('Kracalla\'s conquest of Kumaon', '克拉恰拉征服库马盎', 'evt.invasion', 1223, 1223, [(KHA, 'party', 'phase')],
     'Kracalla\'s copper plate of 1223 at Baleshwar records his victory and the destruction of Kartikeyapura, the old Katyuri capital, and the grant of land east of the Mahakali.', '克拉恰拉1223年之巴雷什瓦尔铜板记其胜利、毁旧卡蒂尤里都城迦絺吉夜补罗，及于马哈卡利河以东施地。', src='enwiki;asianart_khasa'))
E(ev('Khasa raids into the Kathmandu valley', '卡萨入寇加德满都谷地', 'evt.invasion', 1287, 1335, [(KHA, 'party', ''), (MAL, 'affected', '')],
     'The Khasa kings raided the Kathmandu valley repeatedly from 1287 (Jitari Malla) to 1335 (Aditya Malla), sacking towns and taking tribute.', '卡萨诸王自1287年（吉多利·摩腊）至1335年（阿迭多·摩腊）屡寇加德满都谷地，劫掠城镇，索取贡赋。'))
E(ev('Ripu Malla\'s pilgrimage to Lumbini and the Kathmandu valley', '利普·摩腊朝礼蓝毗尼与加德满都谷地', 'evt.invasion', 1312, 1312, [(KHA, 'party', 'phase'), (MAL, 'affected', '')],
     'Ripu Malla had his inscription carved on the Ashokan pillars at Lumbini and Nigali Sagar (Shaka 1234) and entered the Kathmandu valley to worship publicly at Matsyendranath, Pashupatinath and Swayambhunath, a display of his overlordship.', '利普·摩腊于蓝毗尼与尼加利萨加尔阿育王石柱刻铭（沙迦1234年），并入加德满都谷地公开礼拜摩差因陀罗那塔、兽主与斯瓦扬布，以示宗主。'))
E(ev('Earthquake of 1255', '1255年地震', 'evt.natural_disaster', 1255, 1255, [(MAL, 'affected', '')],
     'An earthquake centred under the Kathmandu valley killed about a third of its people, King Abhaya Malla among them (7 June 1255).', '震中位于加德满都谷地下之地震致约三分之一人口丧生，国王阿跋耶·摩腊亦殁（1255年6月7日）。', start_month=6, start_day=7, certainty='certain', **EX))
E(ev('Araniko\'s mission to Tibet', '阿尼哥赴藏', 'evt.treaty', 1260, 1260, [(MAL, 'party', '')],
     'At the request of the Sakya lama Phagpa, Jayabhimadeva sent eighty Newar artisans to Tibet; among them Araniko rose to high office at the Yuan court of Kublai Khan.', '应萨迦八思巴之请，阇耶毗摩提婆遣八十名尼瓦尔匠人赴藏；其中阿尼哥后于忽必烈之元廷位居高官。'))
E(ev('Shamsuddin Ilyas Shah\'s raid on the Kathmandu valley', '沙姆斯丁·伊利亚斯沙袭掠加德满都谷地', 'evt.invasion', 1349, 1349, [(BEN, 'party', ''), (MAL, 'affected', '')],
     'Ilyas Shah of Bengal led the first Muslim army into Nepal and plundered the Kathmandu valley for three days, damaging its temples and shrines (1345–1346 in another account).', '孟加拉之伊利亚斯沙率首支穆斯林军队入尼泊尔，劫掠加德满都谷地三日，损毁诸神庙（另一说为1345—1346年）。', certainty='disputed'))
E(ev('Jayasthiti Malla\'s legal code', '阇耶悉提·摩腊之法典', 'evt.reform', 1380, 1382, [(MAL, 'party', 'phase')],
     'Jayasthiti Malla, master of Patan (1370) and Banepa (1374) before he took the throne, codified the laws of the valley, including the caste system, land measurement and offices.', '阇耶悉提·摩腊于登位前已取帕坦（1370年）与巴内帕（1374年），编纂谷地法律，含种姓制度、土地丈量与官职。', certainty='disputed'))
E(ev('Division of the Kathmandu valley', '加德满都谷地之分裂', 'evt.partition', 1482, 1482, [(MAL, 'party', 'end'), (KAN, 'party', 'start'), (BHK, 'party', 'start')],
     'On the death of Yaksha Malla (1 March 1482) his sons divided the valley into the kingdoms of Kantipur, Bhaktapur and Banepa, with Patan separating later.', '耶乞叉·摩腊卒（1482年3月1日）后，其诸子分谷地为康提普尔、巴克塔普尔与巴内帕诸国，帕坦其后亦分立。', certainty='certain'))
# Bengal: Khaljis, Lakhnauti, Sonargaon
E(ev('Bakhtiyar Khalji\'s Tibet campaign', '巴赫提亚尔·哈尔吉之西藏远征', 'evt.invasion', 1206, 1206, [(KHB, 'party', '')],
     'Bakhtiyar Khalji led an army through Kamrup towards Tibet with the help of the tribal chief Ali Mech; it was destroyed on the return, and he died at Devkot (Tabaqat-i Nasiri).', '巴赫提亚尔·哈尔吉在部族首领阿里·梅奇协助下经迦摩缕波向西藏进军；归途覆没，其卒于德夫科特（《纳西尔史话》）。'))
E(ev('Qaymaz Rumi\'s Bengal campaign', '凯马兹·鲁米之孟加拉之役', 'evt.invasion', 1208, 1208, [(DEL, 'party', ''), (KHB, 'affected', '')],
     'At Ali Mardan\'s request Qutb al-Din Aibak sent Qaymaz Rumi, governor of Awadh, against Muhammad Shiran Khalji; Shiran was defeated and Iwaz Khalji was put in charge of Bengal as Delhi\'s vassal.', '应阿里·马尔丹之请，库特布丁·艾伊拜克遣阿瓦德总督凯马兹·鲁米讨穆罕默德·希兰·哈尔吉；希兰战败，伊瓦兹·哈尔吉以德里藩臣身份执掌孟加拉。'))
E(ev('Nasir al-Din Mahmud\'s conquest of Bengal', '纳西尔丁·马哈茂德征服孟加拉', 'evt.invasion', 1227, 1227, [(DEL, 'party', ''), (KHB, 'affected', 'end')],
     'Iltutmish\'s son Nasir al-Din Mahmud, governor of Awadh, took Lakhnauti while Iwaz was campaigning in the east, and defeated and killed him on his return.', '伊勒图特米什之子、阿瓦德总督纳西尔丁·马哈茂德乘伊瓦兹东征之际取勒克瑙蒂，并于其回师时败杀之。', certainty='certain'))
E(ev('Iltutmish\'s campaign against Balka Khalji', '伊勒图特米什讨巴尔卡·哈尔吉', 'evt.invasion', 1230, 1231, [(DEL, 'party', ''), (KHB, 'affected', 'end')],
     'Iltutmish marched to Bengal and defeated Balka Khalji, who had seized Lakhnauti after the death of Nasir al-Din Mahmud.', '伊勒图特米什进军孟加拉，败纳西尔丁·马哈茂德死后夺取勒克瑙蒂之巴尔卡·哈尔吉。'))
E(ev('Bughra Khan\'s declaration of independence', '布格拉汗宣布独立', 'evt.independence', 1287, 1287, [(LAK, 'party', 'start'), (DEL, 'affected', '')],
     'On the death of his father Balban, Bughra Khan, governor of Bengal, declared his independence as Sultan Nasir al-Din Mahmud, while his son Kaiqubad became sultan of Delhi.', '其父巴尔班卒，孟加拉总督布格拉汗宣布独立，称苏丹纳西尔丁·马哈茂德，其子凯库巴德则为德里苏丹。', src='enwiki;chi3_bengal'))
E(ev('Meeting on the Sarayu', '萨拉尤河之会', 'evt.treaty', 1288, 1288, [(LAK, 'party', ''), (DEL, 'party', '')],
     'Bughra Khan and his son Kaiqubad met with their armies on the banks of the Sarayu; instead of fighting they reached an understanding by which Kaiqubad acknowledged Bengal\'s independence (Amir Khusrau\'s Qiran al-Sa\'dain).', '布格拉汗与其子凯库巴德各率大军会于萨拉尤河畔，未战而成约，凯库巴德承认孟加拉独立（阿米尔·库斯劳《双星会》）。'))
E(ev('Conquest of Sylhet', '征服锡尔赫特', 'evt.invasion', 1303, 1303, [(LAK, 'party', '')],
     'The army of Shams al-Din Firuz Shah, with the saint Shah Jalal, defeated Govinda of Gour and took Sylhet.', '沙姆斯丁·菲鲁兹沙之军偕圣徒沙·贾拉勒败高尔之戈文达，取锡尔赫特。'))
E(ev('Fakhruddin Mubarak Shah\'s independence at Sonargaon', '法赫鲁丁·穆巴拉克沙于索纳尔冈独立', 'evt.independence', 1338, 1338, [(SON, 'party', 'start'), (DEL, 'affected', '')],
     'After the death of Bahram Khan, the Tughluq governor of Sonargaon, his armour-bearer Fakhruddin declared himself sultan, defeated the Lakhnauti governor Qadar Khan and recovered Sonargaon (CHI III dates the royal title to 1336).', '索纳尔冈之图格鲁克总督巴赫拉姆汗死后，其掌甲官法赫鲁丁自立为苏丹，败勒克瑙蒂总督卡达尔汗，收复索纳尔冈（《剑桥印度史》第3卷系其称王于1336年）。', src='enwiki;chi3_bengal'))
E(ev('Fakhruddin Mubarak Shah\'s conquest of Chittagong', '法赫鲁丁·穆巴拉克沙征服吉大港', 'evt.invasion', 1340, 1340, [(SON, 'party', '')],
     'Fakhruddin Mubarak Shah took Chittagong, the first Muslim ruler to hold the port, and built a road and embankment to it.', '法赫鲁丁·穆巴拉克沙取吉大港，为据有该港之首位穆斯林统治者，并修通往该港之道路与堤防。'))
E(ev('Alauddin Ali Shah\'s proclamation at Lakhnauti', '阿拉丁·阿里沙于勒克瑙蒂自立', 'evt.independence', 1339, 1339, [(BEN, 'party', 'start'), (DEL, 'affected', '')],
     'Alauddin Ali Shah, war minister of the governor Qadar Khan, killed by his troops, proclaimed himself king at Lakhnauti and moved the capital to Pandua.', '为部下所杀之总督卡达尔汗之兵部大臣阿拉丁·阿里沙于勒克瑙蒂自立为王，迁都潘杜阿。', src='enwiki;chi3_bengal'))
E(ev('Ilyas Shah\'s seizure of Lakhnauti', '伊利亚斯沙夺取勒克瑙蒂', 'evt.coup', 1342, 1342, [(BEN, 'party', '')],
     'Ilyas Shah, foster-brother and officer of Alauddin Ali Shah, had him killed and took the throne of Lakhnauti as Shams al-Din Ilyas Shah (1345 in CHI III).', '阿拉丁·阿里沙之义兄弟兼部将伊利亚斯沙杀之，以沙姆斯丁·伊利亚斯沙之号登勒克瑙蒂王位（《剑桥印度史》第3卷作1345年）。', src='enwiki;chi3_bengal', certainty='disputed'))
E(ev('Ilyas Shah\'s conquest of Sonargaon', '伊利亚斯沙攻取索纳尔冈', 'evt.unification', 1352, 1352, [(BEN, 'party', 'start'), (SON, 'affected', 'end')],
     'Ilyas Shah defeated Ikhtiyaruddin Ghazi Shah and took Sonargaon, uniting Lakhnauti, Satgaon and Sonargaon as the Sultanate of Bengal.', '伊利亚斯沙败伊赫蒂亚尔丁·加齐沙，取索纳尔冈，合勒克瑙蒂、萨德冈与索纳尔冈为孟加拉苏丹国。', src='enwiki;chi3_bengal', certainty='certain'))
E(ev('Embassies between Bengal and Ming China', '孟加拉与明朝之互使', 'evt.treaty', 1405, 1439, [(BEN, 'party', ''), (MING, 'party', '')],
     'From Ghiyath al-Din Azam Shah onward the sultans sent embassies to the Ming court, and Zheng He\'s fleets visited Bengal (Ma Huan\'s account of Sonargaon and Pandua); the sultan\'s gift of a giraffe reached Beijing in 1414.', '自吉亚斯丁·阿扎姆沙起诸苏丹遣使明廷，郑和船队访孟加拉（马欢记索纳尔冈与潘杜阿）；苏丹所献长颈鹿于1414年抵北京。'))
E(ev('Raja Ganesha\'s seizure of power', '拉贾·加内沙夺权', 'evt.coup', 1414, 1414, [(BEN, 'party', 'phase')],
     'Raja Ganesha, a Hindu landowner dominant at court, had Shihab al-Din Bayazid Shah and his son killed and took power, later placing his converted son Jalal al-Din on the throne.', '于宫中专权之印度教地主拉贾·加内沙杀希哈卜丁·巴亚济德沙父子而夺权，后立其改宗之子贾拉勒丁为王。', src='enwiki;chi3_bengal', certainty='disputed'))
E(ev('Abyssinian seizure of the throne', '阿比西尼亚人夺位', 'evt.coup', 1487, 1487, [(BEN, 'party', 'phase')],
     'The eunuch Sultan Shahzada of the Abyssinian palace guard murdered Jalal al-Din Fath Shah and took the throne as Barbak Shah, opening seven years of Abyssinian rule (1486 in CHI III).', '阿比西尼亚宫廷卫队之宦官苏丹·沙扎达杀贾拉勒丁·法特赫沙，以巴尔巴克沙之号登位，开阿比西尼亚七年之治（《剑桥印度史》第3卷作1486年）。', src='enwiki;chi3_bengal'))
E(ev('Election of Alauddin Husain Shah', '阿拉丁·侯赛因沙被推举', 'evt.succession', 1494, 1494, [(BEN, 'party', 'phase')],
     'After Shams al-Din Muzaffar Shah was killed in a sortie during the siege of Gaur, the nobles elected his wazir Sayyid Alauddin Husain as sultan (1493 in CHI III).', '沙姆斯丁·穆扎法尔沙于高尔被围时突围战死，贵族推举其瓦齐尔赛义德·阿拉丁·侯赛因为苏丹（《剑桥印度史》第3卷作1493年）。', src='enwiki;chi3_bengal'))
E(ev('Bengal conquest of Kamata', '孟加拉征服卡马塔', 'evt.invasion', 1493, 1498, [(BEN, 'party', ''), (KAM, 'affected', 'end')],
     'After Muzaffar Shah\'s invasion (1492–1493), Alauddin Husain Shah besieged Kamatapur and took it (1498), removing the Khen king Nilambar; his son Danyal governed the country until the Bhuyans killed him.', '穆扎法尔沙入侵（1492—1493年）后，阿拉丁·侯赛因沙围攻卡马塔普尔并取之（1498年），废肯王尼兰巴拉；其子达尼亚尔治其地，至为诸布扬所杀。', certainty='certain'))
E(ev('Bengal–Arakan war for Chittagong', '孟加拉与若开争夺吉大港之战', 'evt.war', 1512, 1516, [(BEN, 'party', ''), (MRU, 'party', '')],
     'Alauddin Husain Shah\'s forces fought Mrauk U and the Tripura kingdom for Chittagong and restored Bengal\'s hold on the port and northern Arakan.', '阿拉丁·侯赛因沙之军与妙乌及特里普拉争夺吉大港，恢复孟加拉对该港与若开北部之控制。'))
E(ev('Battle of the Ghaghra', '格格拉河之战', 'evt.battle', 1529, 1529, [(MUG, 'party', ''), (BEN, 'party', '')],
     'Babur defeated the Bengal army of Nasir al-Din Nusrat Shah and the Afghan chiefs on the Ghaghra (6 May 1529), and Nusrat Shah made peace.', '巴布尔于格格拉河败纳西尔丁·努斯拉特沙之孟加拉军与阿富汗诸首领（1529年5月6日），努斯拉特沙求和。', start_month=5, start_day=6, certainty='certain', **EX))
E(ev('Sher Shah\'s sack of Gaur', '舍尔沙劫掠高尔', 'evt.invasion', 1538, 1538, [(SUR, 'party', 'start'), (BEN, 'affected', 'end')],
     'Sher Khan defeated Ghiyath al-Din Mahmud Shah and completed the sack of Gaur (6 April 1538); Mahmud fled to Humayun and died of his wounds.', '舍尔汗败吉亚斯丁·马哈茂德沙，劫掠高尔毕（1538年4月6日）；马哈茂德投奔胡马雍，伤重而卒。', src='enwiki;chi3_bengal', start_month=4, start_day=6, certainty='certain', **EX))
E(ev('Muhammad Khan Sur\'s declaration of independence', '穆罕默德汗·苏尔宣布独立', 'evt.independence', 1554, 1554, [(BNR, 'party', 'start'), (SUR, 'affected', '')],
     'On the death of Islam Shah Suri, Muhammad Khan Sur, governor of Bengal, declared his independence as Sultan Shams al-Din Muhammad Shah.', '伊斯兰沙·苏里死，孟加拉总督穆罕默德汗·苏尔宣布独立，称苏丹沙姆斯丁·穆罕默德沙。', certainty='certain'))
E(ev('Battle of Chhapparghatta', '恰帕尔加塔之战', 'evt.battle', 1555, 1555, [(BNR, 'party', ''), (SUR, 'party', '')],
     'Muhammad Shah marched on Delhi and was defeated and killed by Hemu, general of Adil Shah Suri, at Chhapparghatta near Kalpi.', '穆罕默德沙进军德里，于卡尔皮附近之恰帕尔加塔为阿迪尔沙·苏里之将赫穆所败杀。'))
E(ev('Taj Khan Karrani\'s seizure of Bengal', '塔吉汗·卡拉尼夺取孟加拉', 'evt.coup', 1564, 1564, [(BNR, 'party', 'phase')],
     'Taj Khan Karrani, who had taken south-eastern Bihar and western Bengal (1562–1564), killed the last Muhammad Shahi ruler and seized the sultanate.', '已取东南比哈尔与西孟加拉（1562—1564年）之塔吉汗·卡拉尼杀穆罕默德沙希末代统治者而夺苏丹国。'))
E(ev('Sulaiman Khan Karrani\'s conquest of Orissa', '苏莱曼汗·卡拉尼征服奥里萨', 'evt.invasion', 1568, 1568, [(BNR, 'party', '')],
     'Sulaiman Khan Karrani\'s army under Kalapahar defeated the last independent king of Orissa, Mukunda Deva, and annexed Orissa.', '苏莱曼汗·卡拉尼之军由卡拉帕哈尔统领，败奥里萨末代独立国王穆昆达·提婆，兼并奥里萨。', certainty='certain'))
E(ev('Battle of Tukaroi', '图卡罗伊之战', 'evt.battle', 1575, 1575, [(MUG, 'party', ''), (BNR, 'party', '')],
     'The Mughal army defeated Daud Khan Karrani at Tukaroi (3 March 1575); by the Treaty of Cuttack he gave up Bengal and Bihar and kept Orissa, then broke the treaty after Munim Khan\'s death.', '莫卧儿军于图卡罗伊败达乌德汗·卡拉尼（1575年3月3日）；依卡塔克条约其让出孟加拉与比哈尔、保有奥里萨，蒙伊姆汗死后又毁约。', start_month=3, start_day=3, certainty='certain', **EX))
E(ev('Battle of Rajmahal', '拉杰默哈尔之战', 'evt.battle', 1576, 1576, [(MUG, 'party', ''), (BNR, 'affected', 'end')],
     'Khan Jahan defeated Daud Khan Karrani at Rajmahal (12 July 1576); Daud was captured and executed, and Bengal became a Mughal province.', '汗贾汗于拉杰默哈尔败达乌德汗·卡拉尼（1576年7月12日）；达乌德被俘处死，孟加拉成为莫卧儿行省。', start_month=7, start_day=12, certainty='certain', **EX))
# Kamata, Koch
E(ev('Yuzbak\'s expedition against Kamrud', '尤兹巴克征伐迦摩缕波', 'evt.invasion', 1257, 1257, [(DEL, 'party', ''), (KAM, 'party', 'start')],
     'Malik Ikhtiyar al-Din Yuzbak, the Delhi governor of Lakhnauti who had styled himself sultan, invaded Kamrud; the Rai withdrew, then attacked in the rains, and Yuzbak was captured and died (Tabaqat-i Nasiri).', '自称苏丹之德里勒克瑙蒂总督马利克·伊赫蒂亚尔丁·尤兹巴克入侵迦摩缕波；罗阇先退，雨季反击，尤兹巴克被俘而死（《纳西尔史话》）。', certainty='probable'))
E(ev('Ghiyath al-Din Bahadur\'s raid on Kamata', '吉亚斯丁·巴哈杜尔袭掠卡马塔', 'evt.invasion', 1321, 1322, [(LAK, 'party', ''), (KAM, 'affected', '')],
     'Ghiyath al-Din Bahadur advanced from Sonargaon up the Brahmaputra, defeated the usurping minister Pratapdhvaj of Kamata and raided as far as Nagaon, where the Kacharis drove him back.', '吉亚斯丁·巴哈杜尔自索纳尔冈沿布拉马普特拉河上溯，败卡马塔篡位大臣普拉塔普特瓦阇，袭掠至瑙贡，为卡恰里人所逐。', certainty='disputed'))
E(ev('Biswa Singha\'s proclamation as king of Kamata', '毗湿婆·辛哈称卡马塔王', 'evt.independence', 1515, 1515, [(KOC, 'party', 'start')],
     'Having subdued the Bhuyans of Ouguri, Jhargaon, Karnapur, Phulaguri, Bijni and Pandu from about 1509, Bisu proclaimed himself king of Kamata between the Karatoya and the Barnadi and took the name Biswa Singha.', '约1509年起平定乌古里、贾尔冈、卡尔纳普尔、富拉古里、比吉尼与潘杜诸布扬后，毕苏于卡拉托亚河与巴尔纳迪河之间自立为卡马塔王，取名毗湿婆·辛哈。'))
E(ev('Koch–Ahom war (1562–1563)', '科奇—阿洪战争（1562—1563年）', 'evt.war', 1562, 1563, [(KOC, 'party', ''), (AHO, 'party', '')],
     'Chilarai led the Koch army up the Brahmaputra and occupied the Ahom capital Garhgaon; the Ahom king Sukhaamphaa withdrew and made peace, giving hostages.', '奇拉莱率科奇军沿布拉马普特拉河上溯，占领阿洪都城加尔冈；阿洪王苏坎法退避求和，交出人质。', certainty='certain'))
E(ev('Division of the Koch kingdom', '科奇王国之分裂', 'evt.partition', 1581, 1581, [(KOC, 'party', 'phase'), (HAJ, 'party', 'start')],
     'Raghudev, son of Chilarai and heir until a son was born to Nara Narayan, proclaimed himself king at Barnagar; Nara Narayan accepted the division at the Sankosh in return for tribute.', '奇拉莱之子、那罗·那罗延得子前之储君拉古提婆于巴尔纳加尔自立；那罗·那罗延以纳贡为条件接受以萨科什河为界之分治。'))
E(ev('Koch Bihar–Mughal war against Raghudev', '库奇比哈尔与莫卧儿联军讨拉古提婆', 'evt.war', 1596, 1597, [(KOC, 'party', ''), (MUG, 'party', ''), (HAJ, 'party', '')],
     'When Raghudev and Isa Khan attacked Bahirbandh, Lakshmi Narayan submitted to Mughal vassalage; the Koch Bihar–Mughal alliance defeated Raghudev (May 1597), who recovered with Isa Khan\'s help in the same year.', '拉古提婆与伊萨汗攻巴希尔班德，拉克什米·那罗延遂臣属莫卧儿；库奇比哈尔与莫卧儿联军败拉古提婆（1597年5月），其同年借伊萨汗之助复振。', src='enwiki;ons_coochbehar'))
E(ev('Lakshmi Narayan\'s submission to Islam Khan', '拉克什米·那罗延归附伊斯兰汗', 'evt.treaty', 1609, 1609, [(KOC, 'party', 'end'), (MUG, 'party', '')],
     'Lakshmi Narayan appeared in person before Islam Khan, the Mughal subahdar of Bengal, and became a Mughal vassal (Baharistan-i-Ghaibi); he joined the campaign against Koch Hajo and was later detained at the Mughal camp.', '拉克什米·那罗延亲赴孟加拉莫卧儿总督伊斯兰汗处，成为莫卧儿藩臣（《隐士之春园》）；其随征科奇哈约，后被留于莫卧儿营中。', src='enwiki;ons_coochbehar'))
E(ev('Mughal conquest of Koch Hajo', '莫卧儿征服科奇哈约', 'evt.invasion', 1612, 1613, [(MUG, 'party', ''), (HAJ, 'affected', 'end'), (KOC, 'party', '')],
     'The Mughal army and fleet under Mukarram Khan advanced from near Dhaka (July 1612) and defeated Parikshit Narayan, who surrendered at Pandu and died before taking up his rule as a vassal; Kamrup became a Mughal sarkar.', '穆卡拉姆汗所率莫卧儿陆军与水师自达卡附近出发（1612年7月），败帕里克希特·那罗延，其于潘杜投降，未及就藩而卒；迦摩缕波成为莫卧儿之萨尔卡尔。', certainty='certain'))
E(ev('Pran Narayan\'s revolt', '普兰·那罗延起事', 'evt.revolt', 1658, 1658, [(KOC, 'party', 'start'), (MUG, 'affected', '')],
     'Taking advantage of the Mughal war of succession, Pran Narayan shook off his allegiance, invaded Mughal Bengal and moved to occupy Kamrup, while the Ahoms took Guwahati.', '乘莫卧儿继承战争，普兰·那罗延摆脱臣属，入侵莫卧儿孟加拉并欲占迦摩缕波，阿洪则取古瓦哈蒂。', src='enwiki;banglapedia_mirjumla'))
E(ev('Mir Jumla\'s occupation of Koch Bihar', '米尔·朱木拉占领库奇比哈尔', 'evt.invasion', 1661, 1663, [(MUG, 'party', ''), (KOC, 'affected', 'end')],
     'Mir Jumla occupied Koch Bihar in about a month and a half (December 1661), renamed the capital Alamgirnagar and struck coins in Aurangzeb\'s name; the Mughals withdrew in 1663 and Pran Narayan returned from Bhutan.', '米尔·朱木拉约一月半即占领库奇比哈尔（1661年12月），改都城名阿拉姆吉尔纳加尔，以奥朗则布之名铸钱；1663年莫卧儿撤军，普兰·那罗延自不丹复归。', src='ons_coochbehar;banglapedia_mirjumla', certainty='certain'))
E(ev('Massacre of the Koch Bihar royal family', '库奇比哈尔王族遭屠戮', 'evt.invasion', 1682, 1682, [(BHU, 'party', ''), (KOC, 'affected', '')],
     'Yajna Narayan and Jagat Narayan, sons of the Nazir Mahi Narayan, attacked Koch Bihar with Bhutanese troops, took the palace and killed Basudev Narayan and the royal family; the Raikats of Baikunthapur defeated them and crowned the young Mahendra Narayan.', '纳齐尔摩希·那罗延之子耶若与阇格特·那罗延借不丹兵攻库奇比哈尔，夺王宫，杀婆薮提婆·那罗延及王族；拜昆塔普尔之赖卡特败之，立幼主摩亨陀罗·那罗延。'))
E(ev('Bhutanese invasion of Koch Bihar', '不丹入侵库奇比哈尔', 'evt.invasion', 1772, 1772, [(BHU, 'party', ''), (KOC, 'affected', '')],
     'Bhutan, which had governed Koch Bihar through its envoy and carried off Dhairjendra Narayan, invaded when the court enthroned Dharendra Narayan, and set up a puppet ruler.', '已借使节治理库奇比哈尔并掳走代尔金陀罗·那罗延之不丹，于朝臣立达伦陀罗·那罗延时入侵，另立傀儡。', src='enwiki;ons_coochbehar'))
E(ev('Anglo–Koch Bihar treaty', '英国与库奇比哈尔条约', 'evt.treaty', 1773, 1773, [(KOC, 'party', 'end'), (UK, 'party', '')],
     'Dharendra Narayan signed a treaty with the East India Company (5 April 1773) accepting its supremacy and an annual tribute in return for military help, and a Company force drove the Bhutanese out.', '达伦陀罗·那罗延与东印度公司订约（1773年4月5日），接受其宗主地位并岁纳贡赋以换取军事援助，公司军队遂逐不丹人。', start_month=4, start_day=5, certainty='certain', **EX))
if OIN:
    E(ev('Firuz Shah\'s grant of Tirhut to Kameshvara', '菲鲁兹沙以蒂鲁特授迦梅湿婆罗', 'evt.succession', 1353, 1353, [(OIN, 'party', 'start'), (DEL, 'party', '')],
         'Firuz Shah Tughluq gave the rulership of Tirhut to Kameshvara Thakkura and soon replaced him by his son Bhogishvara (EI 32).', '菲鲁兹·沙·图格鲁克以蒂鲁特统治权授迦梅湿婆罗·塔库尔，旋以其子博吉湿婆罗代之（《印度铭文集》第32卷）。', src='enwiki;ei32_oinvar', certainty='disputed'))
    E(ev('Kirtisimha\'s restoration in Tirhut', '吉帝僧诃复立于蒂鲁特', 'evt.restoration', 1400, 1402, [(OIN, 'party', 'phase'), (JAU, 'party', '')],
         'After the killing of Ganeshvara, his son Kirtisimha recovered the throne of Tirhut with the help of Ibrahim Shah Sharqi of Jaunpur, as Vidyapati\'s Kirtilata relates.', '伽内湿婆罗被杀后，其子吉帝僧诃借江布尔之伊卜拉欣沙·沙尔基之助收复蒂鲁特王位，维迪亚帕蒂《吉帝蔓》述其事。', src='enwiki;ei32_oinvar', certainty='disputed'))
    E(ev('Nusrat Shah\'s conquest of Tirhut', '努斯拉特沙征服蒂鲁特', 'evt.invasion', 1526, 1526, [(BEN, 'party', ''), (OIN, 'affected', 'end')],
         'Lakshminatha, who tried to make himself independent, was killed by Nusrat Shah of Bengal, who put Tirhut under a governor.', '欲自立之拉克什米纳塔为孟加拉之努斯拉特沙所杀，蒂鲁特置于总督之下。', certainty='disputed'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
if A4:
    XC('Oiniwar dynasty (Mithila)', '奥伊尼瓦尔王朝（弥提罗）', 1353, 1526, 'i5_v3', DEL,
       'Brahmin kings of Tirhut from Kameshvara Thakkura, to whom Firuz Shah Tughluq gave the rulership (c. 1353), to Lakshminatha, killed by Nusrat Shah of Bengal (1526). The Oinvars "owed allegiance to Delhi" and at times had to submit to Jaunpur and Bengal; Firuz installed Kameshvara and replaced him, Ibrahim Shah of Jaunpur restored Kirtisimha, and as feudatories they were not expected to coin in their own names (EI 32). Shivasimha (c. 1413–1416) and Bhairavasimha (c. 1490) struck coins and claimed victories over Gauda, but only briefly; no lasting period of their own wars and diplomacy is attested (R1 a, I5 V1/V3). Rich in culture (Vidyapati) (S151 C105 test, S162 D4 a)',
       '自菲鲁兹·沙·图格鲁克授以统治权之迦梅湿婆罗·塔库尔（约1353年）至为孟加拉之努斯拉特沙所杀之拉克什米纳塔（1526年）之蒂鲁特婆罗门诸王。奥伊尼瓦尔“效忠于德里”，有时须臣服江布尔与孟加拉；菲鲁兹立迦梅湿婆罗又更替之，江布尔之伊卜拉欣沙复立吉帝僧诃，作为藩属不得以己名铸钱（《印度铭文集》第32卷）。湿婆僧诃（约1413—1416年）与拜拉瓦僧诃（约1490年）曾铸钱并自称胜高达，然为时甚短；未见其自主征战与外交之持久时期（R1 a，I5 V1/V3）。文化成就丰富（维迪亚帕蒂）（S151 C105检验，S162 D4 a）', src='enwiki;ei32_oinvar')
XC('Mallabhum (Malla kings of Bishnupur)', '马拉布姆（比什努普尔之马拉诸王）', 1586, 1715, 'i5_v3', MUG,
   'The Malla rajas of Bishnupur count an era of their own from 694 and a list of more than fifty kings, but the list rests on the family genealogy (I4); the first king attested by a contemporary source, Bir Hambir (late 16th century), already served Man Singh in Akbar\'s Orissa campaign, and the house held its country as a tributary zamindari of the Bengal sultans and the Mughals, paying revenue and fighting in their campaigns (I5 V3); after 1715 it is one of the Bengal zamindari estates (C113) (S151 C114 test, recorded in S162)',
   '比什努普尔之马拉诸罗阇自定纪年始于694年，王表五十余王，然王表据家族世系（I4）；首位见于同时代记载之王比尔·汉比尔（16世纪末）已随曼·辛格从阿克巴征奥里萨，其家以纳贡地主身份据其地，向孟加拉诸苏丹与莫卧儿纳税并从征（I5 V3）；1715年后为孟加拉地主庄园之一（C113）（S151 C114检验，S162记录）')
XC('Bastar (Kakatiya branch)', '巴斯塔尔（卡卡提亚支系）', 1324, 1778, 'i4', None,
   'The rajas of Bastar trace their house to Annamaraja, a brother of Prataparudra II of the Kakatiyas (c. 1324), but the chronology comes from a genealogy the family published in 1703, giving eight generations for almost four centuries, and is judged historical revisionism (Talbot, as quoted in enwiki); no contemporary record of an independent Bastar state before the 18th century was found (I4). From 1778 it was tributary to the Bhonsles of Nagpur (S151 C118 test, recorded in S162)',
   '巴斯塔尔诸罗阇自称出自卡卡提亚王普拉塔帕鲁陀罗二世之弟安那摩罗阇（约1324年），然其年代据该家族1703年所刊世系，以八代当近四百年，被视为后世改写（塔尔博特，据英文维基所引）；18世纪以前未见独立巴斯塔尔国之同时代记载（I4）。1778年起向那格浦尔之蓬斯莱纳贡（S151 C118检验，S162记录）')
XC('Chero chieftaincy of Palamu', '帕拉穆之切罗酋长领', 1572, 1813, 'i5_v3', MUG,
   'Bhagwant Rai drove out the Raksel chief of Palamu (1572); from Man Singh\'s campaign (1590) Palamu was brought under Mughal administration, and the later Chero rajas (Anant Chero, Pratap Rai) rebelled and submitted in turn until the Mughal conquest (1660); their independent years (1572–1590) are short and no state institutions are recorded, and later they held Palamu as tributary chiefs of the Bihar Subah (I1, I5 V3) (S151 C177 test, recorded in S162)',
   '巴格万特·拉伊逐帕拉穆之拉克塞尔首领（1572年）；自曼·辛格之役（1590年）起帕拉穆纳入莫卧儿治理，其后切罗诸罗阇（阿南特·切罗、普拉塔普·拉伊）时叛时降，至莫卧儿征服（1660年）；其独立年代（1572—1590年）甚短且未见国家制度之记载，此后以比哈尔省之纳贡首领身份据帕拉穆（I1，I5 V3）（S151 C177检验，S162记录）')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s162_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10)
if A6:
    d.add_administration(name_en='Koch Bihar under the Mughals', name_zh='莫卧儿治下之库奇比哈尔', type='protectorate', start=1609, end=1658,
                         admin_polity_ids=MUG, native_polity_id=KOC, present_day_codes='IND;BGD', certainty='probable', source='enwiki;ons_coochbehar',
                         note_en='The dependency gap of the Koch dynasty (P00771): from Lakshmi Narayan\'s submission in person to Islam Khan (1609) the rajas fought only in Mughal campaigns while governing Koch Bihar themselves, until Pran Narayan shook off his allegiance in the war of succession (1658; S162 D6 a).',
                         note_zh='科奇王朝（P00771）之依附中断：自拉克什米·那罗延亲赴伊斯兰汗处归附（1609年）起，诸罗阇自治库奇比哈尔而仅随莫卧儿出征，至普兰·那罗延于继承战争中摆脱臣属（1658年；S162 D6 a）止。')
d.add_administration(name_en='Cooch Behar under British protection', name_zh='英国保护下之库奇比哈尔', type='protectorate', start=1773, end=1947,
                     admin_polity_ids=UK, native_polity_id=KOC, present_day_codes='IND', wikidata='Q509572', certainty='probable', source=W,
                     note_en='The Koch dynasty\'s nominal continuation (native polity P00771): under the treaty of 5 April 1773 the raja paid tribute to the East India Company and accepted its supremacy; a princely state of the British Raj from 1858 (Bengal States Agency), until the independence of India (1947).',
                     note_zh='科奇王朝之名义延续（本土政权P00771）：依1773年4月5日条约，罗阇向东印度公司纳贡并承认其宗主地位；1858年起为英属印度之土邦（孟加拉诸邦代理处），至印度独立（1947年）止。')
d.add_administration(name_en='Cooch Behar State under the Dominion of India', name_zh='印度自治领下之库奇比哈尔邦', type='protectorate', start=1947, end=1949,
                     admin_polity_ids=INDU, native_polity_id=KOC, present_day_codes='IND', certainty='probable', source=W,
                     note_en='The princely state between the independence of India and its merger into India (agreement of 28 August 1949, in force 12 September 1949).',
                     note_zh='印度独立至并入印度（1949年8月28日协定，9月12日生效）间之土邦。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(BEN, 'Sultanate of Bengal', 'same', 'Q4083686', f'Snapshots 1344–1533 (5 thousand km² for Lakhnauti 1344–1351, then 306–361 thousand km²); this polity is {BN_S}–1538 (date_check)', f'快照1344—1533年（1344—1351年勒克瑙蒂5千平方公里，其后30.6万至36.1万平方公里）；本政权为{BN_S}—1538年（date_check）')
CW(BEN, 'Hussain Shahi Dynasty', 'contains', 'Q5949588', 'Snapshot 1534–1539 (261 thousand km²): the last years of this polity under the Hussain Shahis (date_check)', '快照1534—1539年（26.1万平方公里）：本政权侯赛因沙希末年（date_check）')
CW(BNR, 'Sur Empire', 'part', 'Q373650', 'The Sur Empire entity\'s 1556–1578 snapshots (331–369 thousand km²) are the Bengal polygon of this polity (date_check)', 'Sur Empire实体1556—1578年之快照（33.1万至36.9万平方公里）即本政权之孟加拉多边形（date_check）')
CW(MAL, 'Kathmandu', 'part', 'Q3037', 'Snapshots 1202–1761 (0.66 thousand km², the valley): this polity to 1482, then the Kingdom of Kantipur (P01386) (date_check)', '快照1202—1761年（0.66千平方公里，谷地）：本政权至1482年，其后为康提普尔王国（P01386）（date_check）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #8 Mughal Empire
RSRC = {KAR: 'enwiki', KHA: 'enwiki;asianart_khasa', MAL: 'enwiki', KHB: 'enwiki', BEN: 'enwiki;chi3_bengal', BNR: 'enwiki', KAM: 'enwiki', KOC: 'enwiki;ons_coochbehar', HAJ: 'enwiki'}
if LAK:
    RSRC[LAK] = RSRC[SON] = 'enwiki;chi3_bengal'
if OIN:
    RSRC[OIN] = 'enwiki;ei32_oinvar'
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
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
print('S162 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
