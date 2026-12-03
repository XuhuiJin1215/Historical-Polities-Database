"""S166 — S3-G04-B12b: the Mughal age and central India, 1513–1812. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S166-G04-B12b.md. Template: changes/S165_G04_B12a.py. South Asia Rules R1–R7 a (standards v1.49).
B12 split by Xuhui (W6, 2026-11-15): B12a (S165) and B12b here.

Batch: the Mughal Empire (P00782) and the Sur Empire (P00791); adds from the S151 screening: the Garha kingdom (C129), Orchha (C127),
Rewa (C128); tests: the Gonds of Deogarh and the Chanda kingdom (C130), Panna under Chhatrasal (C127 note), the later Haihayas of
Ratanpur (S160 carry); records: Hemu's kingship at Delhi (1556); administrations (W10) for the new Mughal dependency gaps.

Switches (recommendation first; see the report):
  D1 Mughal Empire, end: 'a' 1784 (Mahadji Scindia made vakil-i-mutlaq: the Marathas became the emperor's protectors and held Delhi
     and the imperial army; I2 T2 as the Abbasids under the Buyids, 945; "Nominal end: 1857") | 'b' 1803 (legacy: the British
     capture of Delhi).
  D2 Sur Empire, end: 'a' 1557 (Adil Shah killed at Fathpur, April 1557; Sikandar Shah surrendered Mankot, 25 July 1557) | 'b' 1555
     (legacy: Humayun's victory at Sirhind and entry into Delhi).
  D3 Garha kingdom, shape: 'a' two spans, c. 1513–1564 and 1707–1781, with a dependency gap 1564–1707 (R2 a: Mughal conquest, then
     Chandra Shah's restoration as a vassal) | 'b' one span c. 1513–1564 (the restored house recorded, i5_v3).
  D4 Gonds of Deogarh (C130): 'a' add 1700–1739 (Bakht Buland Shah's rebellion against Aurangzeb to Raghuji Bhonsle's seizure of
     Nagpur) | 'b' record (i5_v3).
  D5 Chanda kingdom (C130): 'a' add c. 1572–1751 (v1.16: from Babaji Ballal Shah, the first king attested in a contemporary record,
     the Ain-i-Akbari; a Mughal tributary keeping its own wars, R2 a not applied) | 'b' record (defer).
  D6 Panna (C127): 'a' add 1675–1807 (Chhatrasal to the Company's sanad) | 'b' add 1675–1731 (Chhatrasal's kingdom only; his
     successors at Panna recorded).
  D7 Later Haihayas of Ratanpur (S160 carry): 'a' record (defer: no ruler between Vahara, 1513, and the Maratha conquest, 1741, is
     attested in a contemporary record) | 'b' add c. 1494–1741 (tier B).

Run from the repo root:  python changes/S166_G04_B12b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S166_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S166')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
MUG, SUR = 'P00782', 'P00791'
LEGACY = [MUG, SUR]
DEL, MEW, BAZ, GUJ, MAL, AFS, DUR, OUD, MAR, GWL, NAG, BEN2, SAF, CHD = (
    'P00562', 'P00255', 'P01379', 'P00683', 'P00695', 'P00879', 'P00883', 'P00872', 'P00847', 'P01393', 'P01395', 'P01377', 'P00761', 'P00334')
TAG = ('S3-G04-B12b (S166): ', 'S3-G04-B12b（S166）：')
MUG_E = 1784 if A1 else 1803
SUR_E = 1557 if A2 else 1555
EX = dict(start_precision='exact', end_precision='exact')

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
for args in [
        ('eb1911_mughal', 'Encyclopaedia Britannica, 11th ed. (1911), "Humayun" and "Shah Alam" (read at en.wikisource)', EB + 'Shah_Alam', DATE,
         'Read: Humayun succeeded Baber in 1530 while his brother Kamran obtained the sovereignty of Kabul and Lahore; after ten years of fighting Humayun was driven out of India and fled to Persia; Sher Shah was killed at Kalinjar (1545); Humayun returned and reoccupied Delhi (1555) and was killed by a fall six months later (1556). Shah Alam: proclaimed on his father\'s death (1759); after Buxar he sought British protection and granted the diwani of Bengal (1765); in 1771 he fell into the power of the Mahrattas and was installed at Delhi; in 1788 Ghulam Kadir put out his eyes; Sindhia restored him, and after the Mahratta war of 1803 he was taken under British protection; died 1806'),
        ('eb1911_bundelkhand', 'Encyclopaedia Britannica, 11th ed. (1911), "Bundelkhand", "Orchha" and "Panna" (read at en.wikisource)', EB + 'Bundelkhand', DATE,
         'Read: the Bundelas established themselves on the right bank of the Jumna at the close of the 14th century and took Orchha; Bir Singh assassinated Abul Fazl; Jajhar Singh revolted unsuccessfully and his country was incorporated for a short time with the empire; the struggles of the Bundelas led to the admission of several petty states as feudatories of the empire on condition of military service; Champat Rai and Chhatar Sal resisted Aurangzeb; on a Mahommedan invasion in 1732 Chhatar Sal obtained the help of the peshwa, whom he adopted, giving him a third of his dominions; in 1792 the peshwa was acknowledged lord paramount of Bundelkhand. Orchha: the oldest and highest in rank of the Bundela principalities, the only one not held in subjection by the peshwa; 2080 sq. m. in 1901. Panna: the chief descended from Chhatar Sal, the champion of the independence of Bundelkhand in the 18th century; 2492 sq. m.'),
        ('eb1911_gondwana', 'Encyclopaedia Britannica, 11th ed. (1911), "Gondwana", "Chanda", "Chhindwara", "Mandla" and "Bilaspur" (read at en.wikisource)', EB + 'Gondwana', DATE,
         'Read: from the 12th to the 18th century three or four Gond dynasties reigned over the region; they maintained their independence fairly well against the Mahommedans, being subject only to a nominal submission and occasional payment of tribute; when the Mahrattas appeared soon after 1700 the Gond kingdoms offered a feeble resistance and Gondwana was included in the dominions of the Bhonsla raja of Nagpur. Chanda: the capital of the Gond kingdom of Chanda, which survived until 1751. Chhindwara: the seat of the Gond dynasty of Chhindwara and Nagpur was at Deogarh until Chand Sultan, son of Bakht Buland (founder of the city of Nagpur), removed it to Nagpur. Bilaspur: the Haihaya rajas of Ratanpur and Raipur kept a genealogical list to the 55th representative in 1741, when the country was seized without a struggle by the Mahrattas of Nagpur'),
        ('eb1911_rewa', 'Encyclopaedia Britannica, 11th ed. (1911), "Rewa" (read at en.wikisource)', EB + 'Rewa', DATE,
         'Read: the only large state in Bagelkhand, about 13,000 sq. m.; population 1,327,385 in 1901; the state first came under British influence in 1812; the chief is a Rajput of the Baghela branch of the Solanki race'),
        ('malleson_akbar', 'G. B. Malleson, Akbar (Rulers of India; Oxford, 1890), chapters 7–8 (read at ibiblio.org)', 'https://www.ibiblio.org/britishraj/MallesonAkbar/chapter08.html', DATE,
         'Read: Humayun marched from Kabul for the Indus in November 1554, defeated Sikandar Shah at Sirhind and occupied Delhi on 23 July 1555; Adil (Muhammad Shah Adil) had seized the throne after the murder of the young prince, and Hemu, his minister, held the power of the state; Ibrahim Sur and Sikandar Sur contested Agra and Delhi; Hemu took Agra and Delhi and was defeated and killed at Panipat on 5 November 1556; Sikandar Shah retreated to the fort of Mankot, which Akbar\'s commanders blockaded'),
        ('historyfiles_gondwana', 'The History Files, "Far East Kingdoms: Gondwana" (king lists of Garha-Mandla, Chandrapur and Deogarh; read at historyfiles.co.uk)', 'https://www.historyfiles.co.uk/KingListsFarEast/IndiaGondwana.htm', DATE,
         'Read (secondary compilation): Chandrapur — Babaji Ballal Shah (before 1563–1597), Dhundia Ram (1597–1622), Krishna Shah (1622–1640), Bir Shah (1640–1691; stopped the tribute after Shah Jahan\'s confinement until Diler Khan forced him to seek peace), Ram Shah (1691–1735, his mother Rani Hirai regent), Nilkanth Shah (1735–1751; imprisoned by Raghuji Bhonsle, the kingdom annexed in 1751). Deogarh — Jatba (fl. 1580s), Bakht Buland (fl. c. 1700; converted and recognised by Aurangzeb, then rebelled), Chand Sultan (to 1739), Wali Khan (1739), Akbar Shah and Burhan Shah (1739–1743; real power with Raghuji Bhonsle from 1743)')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for pid_, lat, lon, qid, men, mzh, nen, nzh in [
        ('place.nagpur', '21.15', '79.09', 'Q1513', 'Nagpur', '那格浦尔', 'Founded by Bakht Buland Shah (1702); capital of the Gonds of Deogarh under Chand Sultan, then of the Bhonsles', '巴赫特·布兰德沙所建（1702年）；钱德苏丹时为德奥加尔贡德之都，后为蓬斯勒之都'),
        ('place.sasaram', '24.95', '84.03', 'Q1949410', 'Sasaram', '瑟瑟拉姆', 'Home of Sher Shah Suri and seat of the Sur house; his tomb', '舍尔沙·苏尔之故乡与苏尔家族驻地；其陵墓所在')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, modern_en=men, modern_zh=mzh, note_en=nen, note_zh=nzh, source=W,
               reason='coordinates and QID from the English Wikipedia API (S166)')
NEWPL = [('place.fatehpur_sikri', 'Fatehpur Sikri', '法塔赫布尔西格里', 'Fatehpur Sikri', '法塔赫布尔西格里', '27.091', '77.661', 'Q179046', 'Akbar\'s capital, 1571–1585', '阿克巴之都，1571—1585年'),
         ('place.chunar', 'Chunar', '丘纳尔', 'Chunar', '丘纳尔', '25.13', '82.9', 'Q1192683', 'Fortress of Sher Shah and last seat of Adil Shah Sur', '舍尔沙之要塞，阿迪尔沙·苏尔最后驻地'),
         ('place.singorgarh', 'Singorgarh', '辛戈尔加尔', 'Singorgarh Fort (near Jabera)', '辛戈尔加尔堡（近贾贝拉）', '23.52', '79.65', '', 'Capital of Sangram Shah of Garha (hand point, approximate)', '加尔哈桑格拉姆沙之都（手定坐标，约略）'),
         ('place.chauragarh', 'Chauragarh', '乔拉加尔', 'Chauragarh Fort (near Gadarwara)', '乔拉加尔堡（近加达尔瓦拉）', '22.9', '79.17', '', 'Fort of Sangram Shah, capital under Rani Durgavati (hand point, approximate)', '桑格拉姆沙所建之堡，杜尔加瓦蒂王后时为都（手定坐标，约略）'),
         ('place.mandla', 'Mandla', '曼德拉', 'Mandla', '曼德拉', '22.598', '80.371', 'Q605197', 'Capital of the Garha kingdom from Hriday Shah (Ramnagar nearby) to 1781', '自赫里德沙起加尔哈王国之都（附近有拉姆纳加尔），至1781年'),
         ('place.orchha', 'Orchha', '奥尔恰', 'Orchha', '奥尔恰', '25.35', '78.64', 'Q201631', 'Founded by Rudra Pratap Singh (1531) as the Bundela capital', '鲁德拉·普拉塔普·辛格所建（1531年），本德拉之都'),
         ('place.tikamgarh', 'Tikamgarh (Tehri)', '蒂卡姆格尔（特赫里）', 'Tikamgarh', '蒂卡姆格尔', '24.747', '78.85', 'Q2287213', 'Capital of Orchha from 1783', '1783年起奥尔恰之都'),
         ('place.bandhavgarh', 'Bandhavgarh', '班达夫加尔', 'Bandhavgarh Fort', '班达夫加尔堡', '23.69', '81.02', 'Q4854558', 'Baghela capital until Akbar took it (1597) (hand point, approximate)', '阿克巴取之（1597年）以前之巴盖尔都城（手定坐标，约略）'),
         ('place.rewa', 'Rewa', '雷瓦', 'Rewa', '雷瓦', '24.538', '81.295', 'Q1000495', 'Baghela capital from Vikramaditya (1618)', '自维克拉马迪蒂亚（1618年）起巴盖尔之都'),
         ('place.panna', 'Panna', '潘纳', 'Panna', '潘纳', '24.72', '80.186', 'Q593695', 'Capital chosen by Chhatrasal; diamond mines', '查特拉萨尔所选之都；钻石矿')]
if A4:
    NEWPL.append(('place.deogarh_gond', 'Deogarh', '德奥加尔', 'Deogarh Fort (Chhindwara district)', '德奥加尔堡（钦德瓦拉县）', '21.98', '78.73', '', 'Seat of the Gond rajas of Deogarh until Chand Sultan moved to Nagpur (hand point, approximate)', '德奥加尔贡德诸罗阇之驻地，至钱德苏丹迁那格浦尔（手定坐标，约略）'))
if A5:
    NEWPL.append(('place.chanda', 'Chanda', '钱达', 'Chandrapur', '钱德拉普尔', '19.95', '79.297', 'Q861194', 'Capital of the Gond kings of Chanda', '钱达贡德诸王之都'))
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in NEWPL:
    kw = dict(wikidata=qid) if qid else {}
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, **kw)
d.add_term('ethnic_groups', id='eth.gond', en='Gond', zh='贡德（达罗毗荼）', parent='eth.dravidian_peoples', level='people', source=W,
           note_en='The Gondi-speaking people of central India, whose Raj Gond houses ruled Garha, Deogarh and Chanda', note_zh='印度中部操贡德语之民，其拉吉贡德家族统治加尔哈、德奥加尔与钱达')
d.add_term('languages', id='lang.gondi', en='Gondi', zh='贡德语', parent='lang.dravidian', level='language', iso639_3='gon', glottocode='nort3258', source=W,
           note_en='The Dravidian language of the Gonds (macrolanguage; Glottolog Northwest Gondi)', note_zh='贡德人之达罗毗荼语（宏语言；Glottolog西北贡德语）')

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(MUG, enwiki='Mughal Empire', wikidata='Q33296', present_day_codes='IND;PAK;BGD;AFG', founder_en='Babur', founder_zh='巴布尔', source='enwiki;eb1911_mughal')
d.set_polity(SUR, enwiki='Sur Empire', wikidata='Q373650', present_day_codes='IND;PAK;BGD', founder_en='Sher Shah Suri', founder_zh='舍尔沙·苏尔', source='enwiki;malleson_akbar')
for pid, ty, en, zh, nen, nzh in [
        (MUG, 'historiographic', 'Timurid dynasty of India', '印度帖木儿王朝', 'The house of Babur, descended from Timur (the Gurkani)', '巴布尔家族，帖木儿之后裔（古尔干尼）'),
        (MUG, 'alternative', 'Hindustan', '印度斯坦', 'The name of the realm in Mughal usage (Gurkani Hindustan)', '莫卧儿时代对其国之称（古尔干尼印度斯坦）'),
        (SUR, 'historiographic', 'Sur dynasty', '苏尔王朝', 'The Afghan house of Sher Shah', '舍尔沙之阿富汗家族')]:
    d.add_name(pid, ty, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='exact', ep='exact', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
MT = TIER('A', 'the Baburnama and the contemporary Persian chronicles of the dynasty.', '《巴布尔回忆录》与本朝同时代之波斯编年史。')
M1 = ('the empire of the house of Babur, counted from his victory over Ibrahim Lodi at Panipat (21 April 1526), through Humayun\'s loss of Hindustan to Sher Shah (Chausa 1539, Kannauj 1540), when the Mughal princes held Kabul and Kandahar (Kamran Mirza; Humayun took Kabul in 1545), so not a gap (§3.3a), his return with Safavid help (Sirhind and Delhi, 1555), Akbar\'s conquests and the mansabdari, the Deccan wars and the conquest of Bijapur and Golconda (1686–1687), the war of the succession after Aurangzeb (1707), the Sayyid brothers, the independence of Hyderabad, Awadh and Bengal, Nader Shah\'s sack of Delhi (1739), the Durrani invasions, Shah Alam II\'s exile at Allahabad under Company protection (1761–1771) and his return to Delhi with Maratha help (1771), the regency of Najaf Khan (1772–1782), ',
      '巴布尔家族之帝国，自其于帕尼帕特败易卜拉欣·洛迪（1526年4月21日）起计，经胡马雍失印度斯坦于舍尔沙（1539年乔萨、1540年曲女城）——其时莫卧儿诸王子据喀布尔与坎大哈（卡姆兰·米尔扎；胡马雍1545年取喀布尔），故不计间断（§3.3a）——其借萨非援助归来（1555年锡尔欣德与德里），阿克巴之征服与曼萨布达尔制，德干战争及征服比贾布尔与戈尔康达（1686—1687年），奥朗则布死后之继承战争（1707年），赛义德兄弟，海得拉巴、奥德与孟加拉之独立，纳迪尔沙洗劫德里（1739年），杜兰尼入侵，沙·阿拉姆二世于公司保护下流亡安拉阿巴德（1761—1771年）及借马拉塔之助返回德里（1771年），纳贾夫汗摄政（1772—1782年），')
if A1:
    sspan(MUG, 1526, 1784, 'enwiki;eb1911_mughal',
          M1[0] + 'to December 1784, when Shah Alam II made Mahadji Scindia vakil-i-mutlaq (regent) on behalf of the Peshwa: from then the Marathas held Delhi and the imperial army and governed in the emperor\'s name (enwiki: "in 1784 the Marathas officially became the protectors of the emperor"; S166 D1 a; I2 T2, as the Abbasid caliphate under the Buyids, 945; EB 1911 has Shah Alam fall "into the power of the Mahrattas" in 1771). Nominal end: 1857 (Bahadur Shah II deposed after the rebellion; Maratha protection to 1803, then the Company\'s). ' + MT[0],
          M1[1] + '至1784年12月沙·阿拉姆二世代佩什瓦任马哈德吉·辛迪亚为全权摄政止：此后马拉塔据德里与帝国军队，以皇帝之名施政（英文维基：“1784年马拉塔正式成为皇帝之保护者”；S166 D1 a；I2 T2，同945年白益治下之阿拔斯哈里发；《大英百科全书》1911年版称1771年沙·阿拉姆“落入马拉塔人之手”）。名义终止：1857年（起义后巴哈杜尔沙二世被废；1803年前受马拉塔保护，此后受公司保护）。' + MT[1])
else:
    sspan(MUG, 1526, 1803, 'enwiki;eb1911_mughal',
          M1[0] + 'Mahadji Scindia\'s regency (1784) and Ghulam Qadir\'s seizure of Delhi (1788), to the British capture of Delhi (1803), when the emperors became Company pensioners without army or foreign relations (I2; S166 D1 b). Nominal end: 1857 (Bahadur Shah II deposed after the rebellion). ' + MT[0],
          M1[1] + '马哈德吉·辛迪亚摄政（1784年）及古拉姆·卡迪尔夺德里（1788年），至1803年英军占领德里——皇帝成为公司年金领受者，无军队亦无外交——止（I2；S166 D1 b）。名义终止：1857年（起义后巴哈杜尔沙二世被废）。' + MT[1])
ST = TIER('A', 'the Tarikh-i Sher Shahi of Abbas Khan Sarwani and the coins of Sher Shah (from 1538).', '阿拔斯汗·萨尔瓦尼之《舍尔沙史》及舍尔沙之钱币（1538年起）。')
S1 = ('the Afghan empire of Sher Khan Sur, counted from his first coronation after the fall of Gaur (April 1538), through his victories over Humayun at Chausa (1539) and Kannauj (1540) and his second coronation as Sher Shah, the conquest of Malwa, Raisen, Marwar and Kalinjar, where he was killed (1545), the reign of Islam Shah (1545–1554), the murder of Firuz Shah by Muhammad Adil Shah (1554) and the division of the empire between Adil, Ibrahim Shah, Sikandar Shah and Muhammad Shah of Bengal, ',
      '舍尔汗·苏尔之阿富汗帝国，自高尔陷落后其首次加冕（1538年4月）起计，经其于乔萨（1539年）与曲女城（1540年）败胡马雍并二次加冕为舍尔沙，征服摩腊婆、赖森、马瓦尔与卡林贾尔——其于此战殁（1545年）——伊斯兰沙之治（1545—1554年），穆罕默德·阿迪尔沙弑菲鲁兹沙（1554年）及帝国分裂于阿迪尔、易卜拉欣沙、西坎达尔沙与孟加拉之穆罕默德沙，')
if A2:
    sspan(SUR, 1538, 1557, 'enwiki;malleson_akbar',
          S1[0] + 'Humayun\'s victory at Sirhind and recovery of Delhi (1555), Hemu\'s campaigns for Adil and his defeat at Panipat (5 November 1556), to 1557 (S166 D2 a), when Adil Shah was defeated and killed by Bahadur Shah of Bengal at Fathpur near Munger (April 1557) and Sikandar Shah surrendered Mankot to Akbar (25 July 1557). Muhammad Shah\'s Sur house in Bengal (1554–1564) is a separate polity (P01377). ' + ST[0],
          S1[1] + '胡马雍于锡尔欣德之胜并收复德里（1555年），赫穆为阿迪尔征战及其于帕尼帕特之败（1556年11月5日），至1557年止（S166 D2 a）：时阿迪尔沙于蒙格尔附近法特普尔为孟加拉之巴哈杜尔沙所败杀（1557年4月），西坎达尔沙以曼科特降阿克巴（1557年7月25日）。孟加拉穆罕默德沙之苏尔家族（1554—1564年）另为一政权（P01377）。' + ST[1])
else:
    sspan(SUR, 1538, 1555, 'enwiki;malleson_akbar',
          S1[0] + 'to Humayun\'s victory over Sikandar Shah at Sirhind and recovery of Delhi (July 1555; S166 D2 b). Nominal end: 1557 (Adil Shah killed at Fathpur; Sikandar Shah surrendered Mankot to Akbar). ' + ST[0],
          S1[1] + '至胡马雍于锡尔欣德败西坎达尔沙并收复德里（1555年7月；S166 D2 b）止。名义终止：1557年（阿迪尔沙于法特普尔被杀；西坎达尔沙以曼科特降阿克巴）。' + ST[1])

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B12b (S166): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
R2N = ('R2 a (v1.49): the raja held his kingdom as a Mughal vassal, served in the imperial wars and made none of his own; self-government kept', 'R2 a（v1.49）：罗阇以莫卧儿藩属领其国，随帝国出征而不自行用兵；保有自治')
# --- Garha kingdom (C129)
GT = TIER('A', 'the Akbarnama on Rani Durgavati and the conquest of Garha-Katanga (1564); Sangram Shah\'s coins.', '《阿克巴本纪》记杜尔加瓦蒂王后及征服加尔哈-卡坦加（1564年）；桑格拉姆沙之钱币。')
G1 = ('the Raj Gond kingdom of Garha-Katanga (Garha-Mandla), counted from c. 1513 (v1.16), the accession of Sangram Shah (Aman Das), the first king attested outside the dynastic genealogy (his coins; Abul Fazl\'s account of his rise), who took the 52 forts (garhs) from the Narmada valley to Sagar and Bhopal, through Dalpat Shah, the regency of Rani Durgavati for Vir Narayan and her defeat of Baz Bahadur of Malwa, to the Mughal conquest under Asaf Khan (1564), when Durgavati fell at Narrai and Vir Narayan at Chauragarh. Traditional (nominal) start: c. 1440 (Kharji, the first king of the later lists; the Ramnagar inscription of 1667 counts Sangram Shah the 48th of the house). ',
      '加尔哈-卡坦加（加尔哈-曼德拉）之拉吉贡德王国，自约1513年起计（v1.16），即桑格拉姆沙（阿曼·达斯）即位——首位见于王族谱系之外者（其钱币；阿布勒·法兹勒记其崛起）——其取自讷尔默达河谷至萨加尔与博帕尔之52座要塞，经达尔帕特沙、杜尔加瓦蒂王后为维尔·纳拉扬摄政并击败摩腊婆之巴兹·巴哈杜尔，至阿萨夫汗率莫卧儿军征服（1564年）——杜尔加瓦蒂殁于纳莱，维尔·纳拉扬殁于乔拉加尔——止。传统（名义）起始：约1440年（后世王表之首王卡尔吉；1667年拉姆纳加尔铭文以桑格拉姆沙为本家第48代）。')
GARP = [P(1513, 1543, 'Reign of Sangram Shah', '桑格拉姆沙时期', 'From the accession of Sangram Shah (c. 1513): the conquest of the 52 forts, the capital at Singorgarh and the alliance with the Chandelas of Mahoba, until his death (1543).',
          '自桑格拉姆沙即位（约1513年）起：征服52座要塞，都辛戈尔加尔，与马霍巴昌德拉结盟，至其卒（1543年）止。'),
        P(1543, 1564, 'Dalpat Shah and Rani Durgavati', '达尔帕特沙与杜尔加瓦蒂王后', 'From the accession of Dalpat Shah (1543): the capital at Chauragarh, Rani Durgavati\'s regency for Vir Narayan (from c. 1550) and the repulse of Baz Bahadur, until the Mughal conquest (1564).',
          '自达尔帕特沙即位（1543年）起：都乔拉加尔，杜尔加瓦蒂王后为维尔·纳拉扬摄政（约1550年起）并击退巴兹·巴哈杜尔，至莫卧儿征服（1564年）止。')]
if A3:
    GSP = [SP(1513, 1564, 'enwiki;historyfiles_gondwana;eb1911_gondwana', G1[0] + GT[0], G1[1] + GT[1], cert='disputed', sp='circa', ep='exact'),
           SP(1707, 1781, 'enwiki;historyfiles_gondwana;eb1911_gondwana',
              'After a dependency gap (1564–1707: the Mughal conquest and direct rule to c. 1567, then the house restored under Mughal suzerainty — Chandra Shah, recognised by Akbar on ceding ten forts, Madhukar Shah, Prem Narayan, killed by Jujhar Singh of Orchha and avenged by Mughal intervention, Hriday Shah at the imperial court; ' + R2N[0] + '), the Garha rajas at Mandla acted again on their own account after Aurangzeb\'s death (1707; the year of R2 a, disputed: Narendra Shah had already bought Bakht Buland Shah\'s aid against the Pathan jagirdars with Seoni and other districts), through Maharaj Shah, killed when the Peshwa Balaji Baji Rao and the Sagar Marathas stormed Mandla (1742), and his successors as Maratha tributaries (installed from the house: investiture; tribute: V2), to the annexation by the Sagar Marathas (1781), when Narhar Shah was imprisoned at Khurai (S166 D3 a).',
              '经依附中断（1564—1707年：莫卧儿征服并直接统治至约1567年，其后本家在莫卧儿宗主下复立——昌德拉沙割十堡而获阿克巴承认，马杜卡尔沙，为奥尔恰之朱贾尔·辛格所杀、经莫卧儿干预报复之普雷姆·纳拉扬，赫里德沙入朝；' + R2N[1] + '）后，曼德拉之加尔哈诸罗阇于奥朗则布死后（1707年；依R2 a所定之年，有争议：纳伦德拉沙此前已以锡奥尼等区换取巴赫特·布兰德沙之助以平帕坦封地主）复自主行事，经马哈拉杰沙——佩什瓦巴拉吉·巴吉·拉奥与萨加尔马拉塔攻破曼德拉时被杀（1742年）——及其作为马拉塔纳贡者之继承人（由本家立：册封；纳贡：V2），至萨加尔马拉塔兼并（1781年）、纳尔哈尔沙被囚于库赖止（S166 D3 a）。',
              cert='disputed', sp='exact', ep='exact', tag=False)]
    GARP += [P(1707, 1742, 'Narendra Shah and Maharaj Shah', '纳伦德拉沙与马哈拉杰沙', 'From the death of Aurangzeb (1707): Narendra Shah at Mandla, the cessions to Deogarh and the loss of forts to Chhatrasal and the Mughal governors, until the Peshwa\'s storming of Mandla (1742).',
                 '自奥朗则布卒（1707年）起：纳伦德拉沙据曼德拉，割地予德奥加尔，失诸堡于查特拉萨尔与莫卧儿总督，至佩什瓦攻破曼德拉（1742年）止。'),
             P(1742, 1781, 'Maratha tributaries', '马拉塔纳贡者', 'From the Peshwa\'s storming of Mandla (1742): Shivraj Shah and Nizam Shah paying four lakhs a year to the Sagar Marathas, the loss of the south to Mudhoji Bhonsle (1780), until the annexation (1781).',
                 '自佩什瓦攻破曼德拉（1742年）起：希夫拉杰沙与尼扎姆沙岁纳四十万卢比于萨加尔马拉塔，南部失于穆德霍吉·蓬斯勒（1780年），至兼并（1781年）止。')]
else:
    GSP = [SP(1513, 1564, 'enwiki;historyfiles_gondwana;eb1911_gondwana', G1[0] + 'Nominal end: 1781 (the restored house under the Mughals and the Marathas, recorded under I5 V3; S166 D3 b). ' + GT[0],
              G1[1] + '名义终止：1781年（莫卧儿与马拉塔治下复立之本家，依I5 V3记录；S166 D3 b）。' + GT[1], cert='disputed', sp='circa', ep='exact')]
GAR = ADD('GAR', 'Garha kingdom', '加尔哈王国', 'IND', 'enwiki;historyfiles_gondwana;eb1911_gondwana', 'Garha kingdom', 'Q31073471', ('Sangram Shah', '桑格拉姆沙'), GSP, GARP, reason='added (S151 C129, S166 D3)')
# --- Orchha (C127)
OT = TIER('A', 'the Akbarnama on Madhukar Shah\'s wars (1577, 1588) and the court poet Keshavdas.', '《阿克巴本纪》记马杜卡尔沙之战（1577、1588年）及宫廷诗人凯沙夫达斯。')
ORC = ADD('ORC', 'Orchha State', '奥尔恰土邦', 'IND', 'enwiki;eb1911_bundelkhand', 'Orchha State', 'Q668415', ('Rudra Pratap Singh', '鲁德拉·普拉塔普·辛格'),
          [SP(1531, 1605, 'enwiki;eb1911_bundelkhand',
              'the Bundela kingdom of Orchha, counted from 1531, when Rudra Pratap Singh, the Bundela chief of Garh Kundar, founded Orchha on the Betwa as his capital (enwiki), through Bharatichand\'s wars with Islam Shah Sur, Madhukar Shah\'s wars with Akbar (1577, 1588), his submission as a tributary and rebellion (Badauni: a rebel in 1583), to 1605, when Jahangir\'s favourite Bir Singh Deo, who had killed Abul Fazl for him (1602), displaced Ram Shah and held Orchha as a Mughal vassal (R2 a: the submission year named in the rule). Nominal start: 1501 (Rudra Pratap Singh\'s accession at Garh Kundar). '
              + OT[0],
              '奥尔恰之本德拉王国，自1531年起计，时加尔昆达尔之本德拉首领鲁德拉·普拉塔普·辛格于贝特瓦河畔建奥尔恰为都（英文维基），经巴拉蒂昌德与伊斯兰沙·苏尔之战，马杜卡尔沙与阿克巴之战（1577、1588年）、其归顺纳贡与叛离（巴达乌尼：1583年为叛者），至1605年止：时贾汉吉尔之宠臣比尔·辛格·德奥（1602年为其杀阿布勒·法兹勒）取代拉姆沙，以莫卧儿藩属领奥尔恰（R2 a：规则所列之归附年）。名义起始：1501年（鲁德拉·普拉塔普·辛格于加尔昆达尔即位）。'
              + OT[1], cert='probable', sp='exact', ep='exact'),
           SP(1707, 1812, 'enwiki;eb1911_bundelkhand',
              'After a dependency gap (1605–1707: Mughal vassalage under Bir Singh Deo and his successors — the house built the Jahangir Mahal and served in the imperial wars — with Jujhar Singh\'s revolt (1634–1635) and direct Mughal rule until Shah Jahan placed Pahar Singh on the throne (1641; EB 1911: incorporated for a short time with the empire, then admitted as a feudatory on condition of military service); ' + R2N[0] + '), the Bundela rajas of Orchha acted again on their own account after Aurangzeb\'s death (1707; the year of R2 a, disputed), through Udwat Singh and Prithvi Singh, the wars with the Marathas, of whom Orchha alone among the Bundela states was not a subject (EB 1911), and the move of the capital to Tikamgarh (1783), to the treaty of alliance with the East India Company (23 December 1812), when Orchha came under British protection in the Bundelkhand Agency (R7 a).',
              '经依附中断（1605—1707年：比尔·辛格·德奥及其继承人为莫卧儿藩属——建贾汉吉尔宫并随帝国出征——其间朱贾尔·辛格叛乱（1634—1635年）及莫卧儿直接统治，至沙贾汗立帕哈尔·辛格（1641年；《大英百科全书》1911年版：短暂并入帝国，后以服兵役为条件许为藩属）；' + R2N[1] + '）后，奥尔恰本德拉诸罗阇于奥朗则布死后（1707年；依R2 a所定之年，有争议）复自主行事，经乌德瓦特·辛格与普里特维·辛格，与马拉塔之战——本德拉诸邦中唯奥尔恰未臣属之（《大英百科全书》1911年版）——及迁都蒂卡姆格尔（1783年），至与东印度公司订立同盟条约（1812年12月23日）、奥尔恰入本德尔坎德代理处受英国保护止（R7 a）。',
              cert='disputed', sp='exact', ep='exact', tag=False)],
          [P(1531, 1554, 'Rudra Pratap Singh and Bharatichand', '鲁德拉·普拉塔普·辛格与巴拉蒂昌德', 'From the foundation of Orchha (1531): Bharatichand\'s wars with the Sur sultans, until the accession of Madhukar Shah (1554).',
             '自建奥尔恰（1531年）起：巴拉蒂昌德与苏尔诸苏丹之战，至马杜卡尔沙即位（1554年）止。'),
           P(1554, 1605, 'Madhukar Shah and Ram Shah', '马杜卡尔沙与拉姆沙', 'From the accession of Madhukar Shah (1554): the Raj Mandir and the court of Keshavdas, the wars with Akbar and the cessions of 1577 and 1588, until Bir Singh Deo displaced Ram Shah (1605).',
             '自马杜卡尔沙即位（1554年）起：王宫与凯沙夫达斯之宫廷，与阿克巴之战及1577、1588年之割地，至比尔·辛格·德奥取代拉姆沙（1605年）止。'),
           P(1707, 1765, 'Udwat Singh to Sanwant Singh', '乌德瓦特·辛格至桑万特·辛格', 'From the death of Aurangzeb (1707): Udwat Singh, Prithvi Singh and Sanwant Singh amid the Bundela states and the Maratha advance, until the accession of Hati Singh (1765).',
             '自奥朗则布卒（1707年）起：乌德瓦特·辛格、普里特维·辛格与桑万特·辛格周旋于本德拉诸邦与马拉塔扩张之间，至哈蒂·辛格即位（1765年）止。'),
           P(1765, 1812, 'Hati Singh to Vikramajit', '哈蒂·辛格至维克拉马吉特', 'From the accession of Hati Singh (1765): short reigns, the move of the capital to Tikamgarh (1783) and Vikramajit Mahendra\'s long reign, until the treaty with the Company (1812).',
             '自哈蒂·辛格即位（1765年）起：短促诸朝，迁都蒂卡姆格尔（1783年）及维克拉马吉特·马亨德拉之长治，至与公司订约（1812年）止。')],
          reason='added (S151 C127)')
# --- Rewa (C128)
RT = TIER('A', 'the Baburnama (Bir Singh Deo at Khanwa, 1527) and the Lodi and Mughal chronicles of Bandhogarh.', '《巴布尔回忆录》（比尔·辛格·德奥参与坎瓦之战，1527年）及洛迪与莫卧儿编年史所记班达夫加尔。')
REW = ADD('REW', 'Rewa State', '雷瓦土邦', 'IND', 'enwiki;eb1911_rewa', 'Rewa (princely state)', 'Q176466', ('Shalivahan Deo', '沙利瓦汉·德奥'),
          [SP(1495, 1564, 'enwiki;eb1911_rewa',
              'the Baghela kingdom of Bandhogarh (Bandhavgarh) in Baghelkhand, counted from c. 1495 (v1.16), the accession of Shalivahan Deo, the first raja named outside the dynastic genealogy (Sikandar Lodi\'s failed siege of Bandhogarh, 1498–1499), through Bir Singh Deo, who brought 4,000 horse to Rana Sanga at Khanwa (1527; Baburnama), Virbhan Singh, who fought Sher Shah, and Ramchandra Singh, at whose court Tansen sang, to the submission of Ramchandra to Akbar after Asaf Khan\'s campaign (1564; disputed: he came to court in person in 1584). Traditional (nominal) start: c. 1234 (Vyaghra Deo at Marpha; the legend of the state dates its foundation to 1140). '
              + RT[0],
              '巴盖尔坎德班达夫加尔之巴盖尔王国，自约1495年起计（v1.16），即沙利瓦汉·德奥即位——首位见于王族谱系之外之罗阇（西坎达尔·洛迪围攻班达夫加尔未果，1498—1499年）——经率四千骑助拉纳·桑加于坎瓦之比尔·辛格·德奥（1527年；《巴布尔回忆录》），与舍尔沙交战之维尔班·辛格，及坦森献艺于其宫廷之拉姆昌德拉·辛格，至阿萨夫汗用兵后拉姆昌德拉归附阿克巴（1564年；有争议：其1584年亲自入朝）止。传统（名义）起始：约1234年（马尔法之维亚格拉·德奥；本邦传说以1140年为建国之年）。'
              + RT[1], cert='disputed', sp='circa', ep='exact'),
           SP(1707, 1812, 'enwiki;eb1911_rewa',
              'After a dependency gap (1564–1707: Mughal vassalage of the Baghela rajas, Bandhogarh in the subah of Allahabad (1580), Akbar\'s siege and capture of Bandhogarh after Birbhadra\'s death (1597) and the installation of Duryodhan Singh (1602), the capital moved to Rewa (1618); ' + R2N[0] + '), the Baghela rajas acted again on their own account after Aurangzeb\'s death (1707; the year of R2 a, disputed), through the long reign of Avadhut Singh, when Harde Sah of Panna sacked Rewa and the raja fled to Awadh (c. 1731), and Ajit Singh, whose troops defeated a Maratha force at Naikhai (1796), to the treaty of 5 October 1812, when Rewa became a British protectorate (R7 a; EB 1911: first came under British influence in 1812).',
              '经依附中断（1564—1707年：巴盖尔诸罗阇为莫卧儿藩属，班达夫加尔入安拉阿巴德省（1580年），比尔巴德拉卒后阿克巴围取班达夫加尔（1597年）并立杜尔约丹·辛格（1602年），迁都雷瓦（1618年）；' + R2N[1] + '）后，巴盖尔诸罗阇于奥朗则布死后（1707年；依R2 a所定之年，有争议）复自主行事，经阿瓦杜特·辛格之长治——潘纳之哈尔德·萨赫洗劫雷瓦、罗阇逃往奥德（约1731年）——及阿吉特·辛格——其军于奈凯败马拉塔（1796年）——至1812年10月5日条约、雷瓦成为英国保护国止（R7 a；《大英百科全书》1911年版：1812年始受英国影响）。',
              cert='disputed', sp='exact', ep='exact', tag=False)],
          [P(1495, 1540, 'Shalivahan and Bir Singh Deo', '沙利瓦汉与比尔·辛格·德奥', 'From the accession of Shalivahan Deo (c. 1495): the defence of Bandhogarh against Sikandar Lodi and Bir Singh Deo\'s part in the war of Rana Sanga, until the accession of Virbhan Singh (1540).',
             '自沙利瓦汉·德奥即位（约1495年）起：抵御西坎达尔·洛迪保卫班达夫加尔，比尔·辛格·德奥参与拉纳·桑加之战，至维尔班·辛格即位（1540年）止。'),
           P(1540, 1564, 'Virbhan Singh and Ramchandra Singh', '维尔班·辛格与拉姆昌德拉·辛格', 'From the accession of Virbhan Singh (1540): the wars with the Sur sultans, Ramchandra Singh\'s court and Tansen, until the submission to Akbar (1564).',
             '自维尔班·辛格即位（1540年）起：与苏尔诸苏丹之战，拉姆昌德拉·辛格之宫廷与坦森，至归附阿克巴（1564年）止。'),
           P(1707, 1755, 'Reign of Avadhut Singh', '阿瓦杜特·辛格时期', 'From the death of Aurangzeb (1707): the long reign of Avadhut Singh, who came to the throne as an infant, and the sack of Rewa by Panna (c. 1731), until the accession of Ajit Singh (1755).',
             '自奥朗则布卒（1707年）起：幼年即位之阿瓦杜特·辛格之长治，潘纳洗劫雷瓦（约1731年），至阿吉特·辛格即位（1755年）止。'),
           P(1755, 1812, 'Ajit Singh and Jai Singh', '阿吉特·辛格与贾伊·辛格', 'From the accession of Ajit Singh (1755): the Maratha raids from Banda and the battle of Naikhai (1796), the accession of Jai Singh (1809), until the treaty with the Company (1812).',
             '自阿吉特·辛格即位（1755年）起：班达马拉塔之袭扰与奈凯之战（1796年），贾伊·辛格即位（1809年），至与公司订约（1812年）止。')],
          reason='added (S151 C128)')
DEO = CHA = PAN = RAT = None
if A4:
    DT = TIER('A', 'the Mughal records of Bakht Buland Shah\'s conversion and recognition (1686) and of his rebellion (1700).', '莫卧儿记载巴赫特·布兰德沙之改宗与受封（1686年）及其叛离（1700年）。')
    DEO = ADD('DEO', 'Gond kingdom of Deogarh', '德奥加尔贡德王国', 'IND', 'enwiki;eb1911_gondwana;historyfiles_gondwana', 'Gondwana kingdoms', '', ('Bakht Buland Shah', '巴赫特·布兰德沙'),
              [SP(1700, 1739, 'enwiki;eb1911_gondwana;historyfiles_gondwana',
                  'the Raj Gond kingdom of Deogarh and Nagpur, counted from 1700 (S166 D4 a; R2 a), when Bakht Buland Shah, recognised as raja by Aurangzeb after his conversion (1686: a prince of the house, investiture), rebelled and plundered Mughal territory on both sides of the Wardha, through his annexations from Chanda and Garha (Seoni and other districts), the foundation of Nagpur (1702) and the reign of Chand Sultan, who moved the capital to Nagpur, to 1739, when, after the usurpation of Wali Khan, Raghuji Bhonsle of Berar took Nagpur and set up Chand Sultan\'s sons Akbar Shah and Burhan Shah under his control (the Kingdom of Nagpur, P01395, counted from 1739). Nominal start: c. 1580 (Jatba, founder of the Deogarh fort, a vassal of Chanda and the Mughals). Nominal end: 1743 (Burhan Shah made a pensioner). '
                  + DT[0],
                  '德奥加尔与那格浦尔之拉吉贡德王国，自1700年起计（S166 D4 a；R2 a），时改宗后获奥朗则布承认为罗阇（1686年：本家王子，册封）之巴赫特·布兰德沙叛离并劫掠瓦尔达河两岸莫卧儿领土，经其自钱达与加尔哈兼并（锡奥尼等区），建那格浦尔（1702年）及迁都那格浦尔之钱德苏丹之治，至1739年止：时瓦利汗篡位后，贝拉尔之拉古吉·蓬斯勒取那格浦尔，立钱德苏丹之子阿克巴沙与布尔汉沙而控之（那格浦尔王国P01395自1739年起计）。名义起始：约1580年（德奥加尔堡之建立者贾特巴，钱达与莫卧儿之藩属）。名义终止：1743年（布尔汉沙成为年金领受者）。'
                  + DT[1], cert='disputed', sp='exact', ep='exact')],
              [P(1700, 1739, 'Bakht Buland Shah and Chand Sultan', '巴赫特·布兰德沙与钱德苏丹', 'From Bakht Buland Shah\'s rebellion (1700): the conquests from Chanda and Garha, the foundation of Nagpur (1702) and Chand Sultan\'s reign at Nagpur, until Raghuji Bhonsle took Nagpur (1739).',
                 '自巴赫特·布兰德沙叛离（1700年）起：自钱达与加尔哈之征服，建那格浦尔（1702年）及钱德苏丹据那格浦尔之治，至拉古吉·蓬斯勒取那格浦尔（1739年）止。')],
              reason='added (S151 C130, S166 D4 a)')
if A5:
    CT = TIER('A', 'the Ain-i-Akbari (1590s) on Babaji Ballal Shah and the kingdom of Chanda.', '《阿克巴则例》（1590年代）记巴巴吉·巴拉尔沙与钱达王国。')
    CHA = ADD('CHA', 'Chanda kingdom', '钱达王国', 'IND', 'enwiki;eb1911_gondwana;historyfiles_gondwana', 'Chanda kingdom', 'Q112913288', ('Babaji Ballal Shah', '巴巴吉·巴拉尔沙'),
              [SP(1572, 1751, 'enwiki;eb1911_gondwana;historyfiles_gondwana',
                  'the Raj Gond kingdom of Chanda, counted from c. 1572 (S166 D5 a; v1.16), the accession of Babaji Ballal Shah, the first king attested in a contemporary record (the Ain-i-Akbari, which describes the kingdom as independent), who added Wairagarh and began to pay tribute when the Mughals formed the subah of Berar (tribute: V2; no mansab recorded, so R2 a does not apply; EB 1911: nominal submission and occasional tribute), through Krishna Shah, Bir Shah, who stopped the tribute until Diler Khan forced him to terms, the wars with Deogarh and the regency of Rani Hirai for Ram Shah, to Nilkanth Shah, who lost two-thirds of the revenue to Raghuji Bhonsle by the treaty of 1749 and was imprisoned at Ballarpur when he rose again (1751). Traditional (nominal) start: c. 1240 (Bhim Ballal Singh at Sirpur, the founder of the dynastic tradition; the city of Chanda founded by Khandkya Ballal Shah, c. 1472). '
                  + CT[0],
                  '钱达之拉吉贡德王国，自约1572年起计（S166 D5 a；v1.16），即巴巴吉·巴拉尔沙即位——首位见于同时代记载之君主（《阿克巴则例》称其国独立）——其增瓦伊拉加尔，莫卧儿设贝拉尔省后开始纳贡（纳贡：V2；未见授曼萨布，故不适用R2 a；《大英百科全书》1911年版：名义臣服与时而纳贡），经克里希纳沙，停贡至迪莱尔汗迫其议和之比尔沙，与德奥加尔之战及希拉伊王后为拉姆沙摄政，至尼尔坎特沙——1749年条约以三分之二岁入让予拉古吉·蓬斯勒，再叛后被囚于巴拉尔布尔（1751年）——止。传统（名义）起始：约1240年（锡尔普尔之比姆·巴拉尔·辛格，王族传统之开创者；钱达城为坎德基亚·巴拉尔沙所建，约1472年）。'
                  + CT[1], cert='disputed', sp='circa', ep='exact')],
              [P(1572, 1640, 'Babaji Ballal Shah to Krishna Shah', '巴巴吉·巴拉尔沙至克里希纳沙', 'From the accession of Babaji Ballal Shah (c. 1572): the conquest of Wairagarh, the Mughal tribute under Akbar, Dhundia Ram Shah and Krishna Shah, until the accession of Bir Shah (1640).',
                 '自巴巴吉·巴拉尔沙即位（约1572年）起：征服瓦伊拉加尔，阿克巴时向莫卧儿纳贡，敦迪亚·拉姆沙与克里希纳沙，至比尔沙即位（1640年）止。'),
               P(1640, 1735, 'Bir Shah and Ram Shah', '比尔沙与拉姆沙', 'From the accession of Bir Shah (1640): the refusal of tribute and Diler Khan\'s expedition, the wars with Deogarh, Rani Hirai\'s regency and Ram Shah\'s reign, until the accession of Nilkanth Shah (1735).',
                 '自比尔沙即位（1640年）起：拒贡与迪莱尔汗之远征，与德奥加尔之战，希拉伊王后摄政及拉姆沙之治，至尼尔坎特沙即位（1735年）止。'),
               P(1735, 1751, 'Reign of Nilkanth Shah', '尼尔坎特沙时期', 'From the accession of Nilkanth Shah (1735): his intervention in Deogarh, the defeat by Raghuji Bhonsle and the treaty of 1749, until his imprisonment (1751).',
                 '自尼尔坎特沙即位（1735年）起：干预德奥加尔，败于拉古吉·蓬斯勒及1749年条约，至其被囚（1751年）止。')],
              reason='added (S151 C130, S166 D5 a)')
PT = TIER('A', 'the Mughal and Maratha records of Chhatrasal\'s wars and the poems of his court poets (Bhushan, Lal Kavi\'s Chhatraprakash).', '莫卧儿与马拉塔关于查特拉萨尔诸战之记载及其宫廷诗人之作（布尚、拉尔·卡维之《查特拉光明》）。')
PSP = ('the Bundela kingdom of Chhatrasal, counted from 1675, when, four years after raising the revolt against Aurangzeb (1671), he made Panna his capital (enwiki: maharaja from 1675), through his conquest of Mahoba (1680) and of most of Bundelkhand, his accommodation with Bahadur Shah I (1707; nominal: he kept his own wars) and the invasion of Muhammad Khan Bangash, repelled with the help of the Peshwa Baji Rao I (1728–1729), ',
       '查特拉萨尔之本德拉王国，自1675年起计，时其起兵反奥朗则布（1671年）四年后定都潘纳（英文维基：1675年起为大君），经其征服马霍巴（1680年）及本德尔坎德大部，与巴哈杜尔沙一世和解（1707年；名义：仍自行征战）及穆罕默德汗·班加什入侵——借佩什瓦巴吉·拉奥一世之助击退（1728—1729年）——')
if A6:
    PAN = ADD('PAN', 'Panna State', '潘纳土邦', 'IND', 'enwiki;eb1911_bundelkhand', 'Panna State', 'Q1588594', ('Chhatrasal', '查特拉萨尔'),
              [SP(1675, 1807, 'enwiki;eb1911_bundelkhand',
                  PSP[0] + 'the division of his kingdom at his death (1731), Panna passing to his eldest son Harde Sah, a third to the Peshwa and Banda to Jagat Raj, the Panna diamond mines, the succession war (1779–1785), Ali Bahadur\'s Maratha conquests in Bundelkhand and the Peshwa\'s paramountcy (1792; EB 1911), to the Company\'s sanad of 1807, when Kishor Singh was confirmed as a British dependant (R7 a; S166 D6 a). '
                  + PT[0],
                  PSP[1] + '其卒时（1731年）分国：潘纳归长子哈尔德·萨赫，三分之一归佩什瓦，班达归贾加特·拉杰，潘纳钻石矿，继承战争（1779—1785年），阿里·巴哈杜尔之马拉塔征服本德尔坎德及佩什瓦之宗主地位（1792年；《大英百科全书》1911年版），至1807年公司颁授册书、基肖尔·辛格获确认为英国附属止（R7 a；S166 D6 a）。'
                  + PT[1], cert='disputed', sp='exact', ep='exact')],
              [P(1675, 1731, 'Reign of Chhatrasal', '查特拉萨尔时期', 'From Chhatrasal\'s establishment at Panna (1675): the conquest of Bundelkhand, the wars with the Mughal governors and Bangash\'s invasion, until his death and the division of the kingdom (1731).',
                 '自查特拉萨尔定都潘纳（1675年）起：征服本德尔坎德，与莫卧儿总督之战及班加什入侵，至其卒并分国（1731年）止。'),
               P(1731, 1779, 'Harde Sah to Anirudh Singh', '哈尔德·萨赫至阿尼鲁德·辛格', 'From the division of Chhatrasal\'s kingdom (1731): Harde Sah\'s sack of Rewa, Sabha Singh and Hindupat Singh, until the death of Anirudh Singh (1779).',
                 '自查特拉萨尔分国（1731年）起：哈尔德·萨赫洗劫雷瓦，萨巴·辛格与欣杜帕特·辛格，至阿尼鲁德·辛格卒（1779年）止。'),
               P(1779, 1807, 'Interregnum and Dhokal Singh', '空位与多卡尔·辛格', 'From the death of Anirudh Singh (1779): the succession war, Dhokal Singh\'s reign amid Ali Bahadur\'s conquests and the Peshwa\'s paramountcy, until the Company\'s sanad (1807).',
                 '自阿尼鲁德·辛格卒（1779年）起：继承战争，多卡尔·辛格于阿里·巴哈杜尔征服与佩什瓦宗主地位之间之治，至公司册书（1807年）止。')],
              reason='added (S166 D6 a; the C127 note)')
else:
    PAN = ADD('PAN', 'Panna State', '潘纳土邦', 'IND', 'enwiki;eb1911_bundelkhand', 'Panna State', '', ('Chhatrasal', '查特拉萨尔'),
              [SP(1675, 1731, 'enwiki;eb1911_bundelkhand',
                  PSP[0] + 'to his death (1731), when the kingdom was divided between his sons and the Peshwa (S166 D6 b; Harde Sah\'s Panna recorded). ' + PT[0],
                  PSP[1] + '至其卒（1731年）、其国分予诸子与佩什瓦止（S166 D6 b；哈尔德·萨赫之潘纳另行记录）。' + PT[1], cert='disputed', sp='exact', ep='exact')],
              [P(1675, 1731, 'Reign of Chhatrasal', '查特拉萨尔时期', 'The whole polity: from Chhatrasal\'s establishment at Panna (1675), the conquest of Bundelkhand, the wars with the Mughal governors and Bangash\'s invasion, until his death (1731).',
                 '政权全期：自查特拉萨尔定都潘纳（1675年）起，征服本德尔坎德，与莫卧儿总督之战及班加什入侵，至其卒（1731年）止。')],
              reason='added (S166 D6 b; the C127 note)')
if not A7:
    RATT = TIER('A', 'the Ratanpur inscriptions of Vahara (1494, 1513).', '拉坦普尔之瓦哈拉铭文（1494、1513年）。')
    RAT = ADD('RAT', 'Haihaya kingdom of Ratanpur', '拉坦普尔海哈耶王国', 'IND', 'enwiki;eb1911_gondwana', 'Kalachuris of Ratnapura', '', ('Vahara (Bahar Sahai)', '瓦哈拉（巴哈尔·萨海）'),
              [SP(1494, 1741, 'enwiki;eb1911_gondwana',
                  'the later Haihaya (Kalachuri) kingdom of Ratanpur in Chhattisgarh, counted from c. 1494 (S166 D7 b), the first inscription of Vahara (Bahar Sahai), who fought the Afghans and moved his capital to Kosanga, through the line traced from him in the records of Ratanpur (Raj Singh, c. 1689–1712), the Raipur branch ruling apart, to the seizure of the country without a struggle by Bhaskar Pant for the Bhonsles of Nagpur (1741; EB 1911: the genealogy kept to the 55th king in 1741). Nominal end: 1758 (Mohan Singh, the last king, under Maratha suzerainty). '
                  + RATT[0],
                  '恰蒂斯加尔拉坦普尔之后期海哈耶（迦拉丘里）王国，自约1494年起计（S166 D7 b），即瓦哈拉（巴哈尔·萨海）之首件铭文——其与阿富汗人交战并迁都科桑加——经拉坦普尔记录所载出自其后之世系（拉杰·辛格，约1689—1712年），赖布尔支系另治，至巴斯卡尔·潘特为那格浦尔蓬斯勒不战而取其地（1741年；《大英百科全书》1911年版：谱系记至1741年第55代王）止。名义终止：1758年（末王莫汉·辛格，处马拉塔宗主下）。'
                  + RATT[1], cert='disputed', sp='circa', ep='exact')],
              [P(1494, 1689, 'Vahara and his successors', '瓦哈拉及其继承人', 'Long phase: no datable turning point is recorded between Vahara\'s inscriptions (1494, 1513) and the reign of Raj Singh; the line known from the later records of Ratanpur.',
                 '长阶段：瓦哈拉铭文（1494、1513年）至拉杰·辛格之治间无可定年之转折；世系见于拉坦普尔后世记录。'),
               P(1689, 1741, 'Raj Singh to the Maratha conquest', '拉杰·辛格至马拉塔征服', 'From the accession of Raj Singh (c. 1689): the last kings before the Marathas, until Bhaskar Pant\'s conquest (1741).',
                 '自拉杰·辛格即位（约1689年）起：马拉塔到来前之末代诸王，至巴斯卡尔·潘特征服（1741年）止。')],
              tier='A', reason='added (S160 carry, S166 D7 b)')
ADD_IDS = [v for v in ADDS.values() if v]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
T_STD = g('C', 'Standard arms and hill forts of central India.', '印度中部通行之兵器与山堡。')
AGR = g('C', 'Agrarian revenue from forest and plateau villages.', '森林与高原村落之农业税收。')
KG = g('C', 'Kings ruling through kin, clan chiefs and fort holders.', '国王依靠亲族、氏族首领与堡主统治。')
SC = g('C', 'Ordinary for the time: recurrent famine, rigid strata.', '同时代一般水平：时有饥荒，阶层固化。')
POPN = ('Population: estimate from an assumed density over the stored area (order of magnitude; disputed).', '人口：按所存面积与假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, pn=POPN):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + pn[0], '面积：' + nzh + '（推算；数量级）。' + pn[1])
def JG(a, y, cname, yrs, p, xen='', xzh='', pn=POPN):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed',
            f'Area: Cliopatria ({cname}) polygon {yrs} CE, {a} thousand km².' + (' ' + xen if xen else '') + ' ' + pn[0],
            f'面积：Cliopatria（{cname}）{yrs}年多边形，{a}千平方公里。' + xzh + pn[1])
MPOP = ('Population: estimate for the Mughal realm after the modern reconstructions cited by enwiki (India c. 110–150 million in 1600–1700; disputed).', '人口：依英文维基所引现代重建对莫卧儿疆域之估计（1600—1700年印度约1.1—1.5亿；有争议）。')
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SHORT = ('Short phase: ', '短阶段：')
MC = 'Mughal Empire'
# --- Mughal Empire (Cliopatria "Mughal Empire", 1529–1858); P00782-02 (1556–1707) is rubric anchor #8 and is kept whole
MS = [
    X3(1526, 1540, 'Babur and Humayun', '巴布尔与胡马雍', 'From the battle of Panipat (1526): Babur\'s victories at Khanwa and the Ghaghra, Humayun\'s campaigns in Gujarat and Bengal and his defeats by Sher Khan at Chausa and Kannauj, until the loss of Hindustan (1540).',
       '自帕尼帕特之战（1526年）起：巴布尔于坎瓦与戈格拉之胜，胡马雍征古吉拉特与孟加拉及于乔萨与曲女城败于舍尔汗，至失印度斯坦（1540年）止。',
       JG(1200.1, 1530, MC, '1529–1533', 45, pn=MPOP),
       CC(g('B', 'Revenue of conquered Hindustan, assigned to commanders rather than surveyed.', '征服之印度斯坦岁入，分授将领而未丈量。'),
          g('A', 'Field artillery and matchlocks won Panipat and Khanwa against larger armies.', '野战炮与火绳枪于帕尼帕特与坎瓦胜过更大军队。'),
          g('B', 'Babur\'s Turki memoirs and Timurid court culture.', '巴布尔之突厥语回忆录与帖木儿宫廷文化。'),
          g('B', 'Ottoman-style gunpowder tactics new to northern India.', '奥斯曼式火药战术，于北印度为新事物。'),
          g('C', 'Conquest rule through appanages to brothers and nobles.', '以封地分予兄弟与贵族之征服统治。'), SC)),
    X3(1540, 1556, 'Kabul and the return', '喀布尔与归来', 'From the battle of Kannauj (1540): Humayun\'s exile in Sindh and Persia, Kamran\'s rule at Kabul and Kandahar, Humayun\'s capture of Kabul (1545), his victory at Sirhind and recovery of Delhi (1555), until his death (1556).',
       '自曲女城之战（1540年）起：胡马雍流亡信德与波斯，卡姆兰据喀布尔与坎大哈，胡马雍取喀布尔（1545年），于锡尔欣德获胜并收复德里（1555年），至其卒（1556年）止。',
       JG(344.7, 1545, MC, '1540–1546', 4.5, 'The Delhi and Punjab lands regained in 1555 are not in this polygon (the 1556 polygon, 506.1, is counted with Akbar).', '1555年收复之德里与旁遮普不在此多边形内（1556年多边形506.1千平方公里计入阿克巴阶段）。'),
       CC(g('C', 'Revenue of Kabul and Kandahar only.', '仅有喀布尔与坎大哈之岁入。'),
          g('B', 'Recovered Kabul and won Sirhind with Safavid troops.', '借萨非军收复喀布尔并胜于锡尔欣德。'),
          g('B', 'Persian painters Mir Sayyid Ali and Abd al-Samad joined Humayun\'s court.', '波斯画家米尔·赛义德·阿里与阿卜杜·萨马德入胡马雍宫廷。'),
          g('C', 'No notable advance in exile.', '流亡中无显著进展。'),
          g('C', 'Princes divided between Humayun, Kamran and Askari.', '诸王子分属胡马雍、卡姆兰与阿斯卡里。'), SC)),
    X3(1556, 1707, 'Akbar to Aurangzeb', '阿克巴至奥朗则布', 'Long phase: 152 years, kept whole as rubric anchor #8. From the accession of Akbar (1556): the mansabdari and the zabt survey, Jahangir and Shah Jahan, the Deccan conquests of Aurangzeb (1686–1687), until his death (1707).',
       '长阶段：152年，作为评分锚定#8保持完整。自阿克巴即位（1556年）起：曼萨布达尔制与扎布特丈量，贾汉吉尔与沙贾汗，奥朗则布征服德干（1686—1687年），至其卒（1707年）止。',
       JG(3760.2, 1702, MC, '1700–1705', 150, pn=MPOP),
       CC(g('A', 'Among the world\'s largest economies; cotton textiles exported across the Indian Ocean drew in world silver.', '居世界最大经济体之列；棉纺织品行销印度洋，吸纳全球白银。'),
          g('A', 'Dominated the subcontinent from Kabul to the Deccan with a mansabdari army.', '依曼萨布达尔军制，自喀布尔至德干称雄次大陆。'),
          g('A', 'Indo-Persian art and architecture (the Taj Mahal) shaped Rajput and Deccani courts.', '印度—波斯艺术与建筑（泰姬陵）深刻影响拉其普特与德干诸宫廷。'),
          g('B', 'Advanced textile techniques and gunpowder artillery, largely adopted from Persian and Ottoman models.', '纺织技术先进；火炮多取法波斯与奥斯曼。'),
          g('A', 'Mansabdari ranks and the zabt land-revenue survey under Akbar; recurrent succession wars count against.', '阿克巴推行曼萨布达尔品级与扎布特田赋丈量；屡次继承战争为减分项。'),
          g('B', 'Prosperous cities but recurrent famines (Deccan, 1630–1632).', '城市繁荣，但饥荒反复（1630—1632年德干大饥荒）。'))),
    X3(1707, 1739, 'The later Mughals to Nader Shah', '后期莫卧儿至纳迪尔沙', 'From the death of Aurangzeb (1707): the wars of succession, the Sayyid brothers, Muhammad Shah and the independence of Hyderabad, Awadh and Bengal, until Nader Shah\'s victory at Karnal and sack of Delhi (1739).',
       '自奥朗则布卒（1707年）起：继承战争，赛义德兄弟，穆罕默德沙及海得拉巴、奥德与孟加拉之独立，至纳迪尔沙胜于卡尔纳尔并洗劫德里（1739年）止。',
       JG(3712.4, 1707, MC, '1706–1708', 140, pn=MPOP),
       CC(g('B', 'Large textile economy, but provincial revenue increasingly withheld.', '纺织经济仍大，但各省岁入日益截留。'),
          g('C', 'Kingmaker nobles, Maratha raids into Malwa and Gujarat; routed at Karnal (1739).', '权臣废立，马拉塔袭掠摩腊婆与古吉拉特；卡尔纳尔大败（1739年）。'),
          g('B', 'Muhammad Shah\'s court patronised Urdu poetry and music.', '穆罕默德沙宫廷护持乌尔都诗歌与音乐。'),
          g('B', 'Mughal crafts and artillery still regional leaders.', '莫卧儿工艺与火炮仍居地区前列。'),
          g('D', 'Puppet emperors of the Sayyids; the great provinces became autonomous.', '赛义德兄弟所立之傀儡皇帝；大省自立。'), SC)),
    X3(1739, 1760, 'From Nader Shah to Shah Alam II', '自纳迪尔沙至沙·阿拉姆二世', 'From Nader Shah\'s sack of Delhi (1739): Ahmad Shah Bahadur and Alamgir II, the Durrani invasions and the sack of Delhi (1757), Imad-ul-Mulk\'s control of the court, until Shah Alam II\'s accession in exile (1760).',
       '自纳迪尔沙洗劫德里（1739年）起：艾哈迈德沙·巴哈杜尔与阿拉姆吉尔二世，杜兰尼入侵与洗劫德里（1757年），伊马德·穆尔克控制朝廷，至沙·阿拉姆二世于流亡中即位（1760年）止。',
       JG(2565.5, 1739, MC, '1738–1740', 90, 'Peak at the start of the phase; the polygon falls to 537.5 from 1744.', '阶段起始时之峰值；1744年起多边形降至537.5千平方公里。'),
       CC(g('C', 'Treasury emptied by Nader Shah; revenue of the core provinces only.', '国库为纳迪尔沙所掠空；仅有核心诸省岁入。'),
          g('D', 'Unable to defend Delhi against the Durranis or the Marathas.', '无力保卫德里抵御杜兰尼或马拉塔。'),
          g('B', 'Delhi poets Mir and Sauda; Urdu literature flourished.', '德里诗人米尔与绍达；乌尔都文学兴盛。'),
          g('C', 'No advance; artillery passed to provincial powers.', '无进展；火炮技术流入各省势力。'),
          g('D', 'Wazirs deposed and blinded emperors.', '维齐尔废黜并刺瞎皇帝。'),
          g('D', 'Repeated sacks and massacres in Delhi.', '德里屡遭洗劫与屠杀。'))),
    X3(1760, 1771, 'Shah Alam II at Allahabad', '沙·阿拉姆二世于安拉阿巴德', 'From the accession of Shah Alam II in exile (1760): the defeat at Buxar (1764), the treaty of Allahabad and the grant of the diwani of Bengal to the Company (1765), his residence at Allahabad while Najib-ud-Daula held Delhi, until his return to Delhi (1771).',
       '自沙·阿拉姆二世于流亡中即位（1760年）起：巴克萨尔之败（1764年），安拉阿巴德条约与授公司孟加拉财政权（1765年），其居安拉阿巴德而纳吉布·道拉据德里，至其返回德里（1771年）止。',
       JG(134.7, 1765, MC, '1762–1771', 6.5),
       CC(g('C', 'Kora and Allahabad and the Company\'s annual tribute from Bengal.', '科拉与安拉阿巴德及公司每年之孟加拉贡金。'),
          g('D', 'Defeated with Awadh at Buxar (1764).', '与奥德同败于巴克萨尔（1764年）。'), ORD, ORD,
          g('D', 'An emperor in exile, Delhi governed by an Afghan regent.', '流亡之皇帝，德里由阿富汗摄政治理。'),
          g('D', 'War and dislocation around Delhi.', '德里周边战乱流离。'))),
    X3(1771, 1784, 'Return to Delhi and Najaf Khan', '返回德里与纳贾夫汗', 'From Shah Alam II\'s return to Delhi with Maratha help (1771): the regency of Mirza Najaf Khan, who defeated the Jats and the Rohillas, until Mahadji Scindia\'s appointment as regent (1784).',
       '自沙·阿拉姆二世借马拉塔之助返回德里（1771年）起：米尔扎·纳贾夫汗摄政，败贾特人与罗希拉人，至马哈德吉·辛迪亚任摄政（1784年）止。',
       JG(327.8, 1778, MC, '1772–1782', 13),
       CC(g('C', 'Revenue of the Delhi and Agra districts.', '德里与阿格拉诸区之岁入。'),
          g('C', 'Najaf Khan\'s army took Agra and Deeg from the Jats (1773–1776).', '纳贾夫汗之军自贾特人手中取阿格拉与迪格（1773—1776年）。'), ORD, ORD,
          g('C', 'A capable regent under a weak emperor.', '弱主之下之干练摄政。'),
          g('D', 'The Chalisa famine around Delhi (1783–1784).', '德里周边之查利萨饥荒（1783—1784年）。')))]
if not A1:
    MS.append(X3(1784, 1803, 'Under Mahadji Scindia', '马哈德吉·辛迪亚治下', 'From Mahadji Scindia\'s appointment as regent (1784): Maratha garrisons in Delhi, Ghulam Qadir\'s seizure of the city and blinding of Shah Alam II (1788) and his restoration by the Scindias, until the British capture of Delhi (1803).',
                 '自马哈德吉·辛迪亚任摄政（1784年）起：马拉塔驻军德里，古拉姆·卡迪尔夺城并刺瞎沙·阿拉姆二世（1788年）及辛迪亚家族使其复位，至英军占领德里（1803年）止。',
                 JG(364.4, 1786, MC, '1783–1790', 12, 'The polygon includes the Doab districts held by the Scindias in the emperor\'s name.', '多边形包括辛迪亚以皇帝名义所据之多阿布诸区。'),
                 CC(g('C', 'Revenue collected by Scindia\'s agents.', '岁入由辛迪亚之代理人征收。'),
                    g('D', 'No army of its own; Delhi defended by Scindia\'s brigades.', '无自有军队；德里由辛迪亚之旅团防守。'), ORD, ORD,
                    g('D', 'An emperor under a Maratha regent; blinded by Ghulam Qadir (1788).', '马拉塔摄政下之皇帝；为古拉姆·卡迪尔刺瞎（1788年）。'),
                    g('D', 'Sack and massacre in Delhi (1788).', '德里遭洗劫与屠杀（1788年）。'))))
SPEC[MUG] = MS
# --- Sur Empire (Cliopatria "Sur Empire", 1540–1594)
SC_ = 'Sur Empire'
SS = [
    X3(1538, 1545, 'Reign of Sher Shah', '舍尔沙时期', SHORT[0] + 'the reign of Sher Shah, a period of its own in historiography (the Sur interregnum\'s founder). From Sher Khan\'s first coronation after the fall of Gaur (1538): the victories at Chausa and Kannauj, the rupiya coinage, the Grand Trunk Road and the sarais, the conquest of Malwa and Marwar, until his death at Kalinjar (1545).',
       SHORT[1] + '舍尔沙之治，史家视为自成一期（苏尔中断期之开创者）。自高尔陷落后舍尔汗首次加冕（1538年）起：乔萨与曲女城之胜，卢比钱币，大干道与驿舍，征服摩腊婆与马瓦尔，至其殁于卡林贾尔（1545年）止。',
       JG(865.4, 1543, SC_, '1540–1546', 50, pn=MPOP),
       CC(g('A', 'The silver rupiya, a reformed revenue assessment and the Grand Trunk Road unified northern trade.', '银卢比、改良之田赋估定与大干道统一北方贸易。'),
          g('A', 'Drove the Mughals from India and took Malwa, Raisen, Marwar and Kalinjar.', '逐莫卧儿出印度，取摩腊婆、赖森、马瓦尔与卡林贾尔。'),
          g('B', 'Indo-Afghan architecture: the tomb at Sasaram and the Qila-i-Kuhna mosque.', '印度—阿富汗建筑：瑟瑟拉姆陵与旧堡清真寺。'),
          g('B', 'The Rohtas fort and road and sarai building.', '罗赫塔斯堡与道路驿舍之营建。'),
          g('A', 'Measured revenue, sarkars and parganas, posts; methods later kept by Akbar.', '丈量田赋、设萨尔卡尔与帕尔加纳及驿传；其法后为阿克巴所沿用。'),
          g('B', 'Safe roads and sarais for travellers.', '道路安全，驿舍便利行旅。'))),
    X3(1545, 1554, 'Reign of Islam Shah', '伊斯兰沙时期', 'From the accession of Islam Shah (1545): the suppression of the Niazis and the Gakhars, the regulations sent to every sarkar and the move to Gwalior, until his death (1554).',
       '自伊斯兰沙即位（1545年）起：镇压尼亚齐人与加卡尔人，向各萨尔卡尔颁行条令，移驻瓜廖尔，至其卒（1554年）止。',
       JG(1254.3, 1550, SC_, '1547–1551', 55, pn=MPOP),
       CC(g('B', 'Sher Shah\'s currency and roads kept up.', '维持舍尔沙之货币与道路。'),
          g('B', 'Crushed revolts and held the Punjab frontier.', '平定叛乱，守住旁遮普边疆。'), g('B', 'Persian and Hindavi literature at court (Jayasi).', '宫廷之波斯语与印地语文学（贾亚西）。'),
          g('B', 'Forts on the Punjab frontier (Mankot).', '旁遮普边疆诸堡（曼科特）。'),
          g('B', 'Centralised rule through written regulations.', '以成文条令实行集权统治。'), SC)),
    X3(1554, SUR_E, 'Division of the empire', '帝国分裂', SHORT[0] + 'civil war among four rival sultans. From the murder of Firuz Shah by Muhammad Adil Shah (1554): the rival sultans Ibrahim and Sikandar, Muhammad Shah\'s revolt in Bengal, Hemu\'s campaigns' + (', Humayun\'s recovery of Delhi (1555) and Panipat (1556), until the fall of Adil and Sikandar (1557).' if A2 else ', until Humayun\'s recovery of Delhi (1555).'),
       SHORT[1] + '四苏丹内战。自穆罕默德·阿迪尔沙弑菲鲁兹沙（1554年）起：易卜拉欣与西坎达尔诸苏丹相争，穆罕默德沙于孟加拉叛离，赫穆征战' + ('，胡马雍收复德里（1555年）及帕尼帕特之战（1556年），至阿迪尔与西坎达尔败亡（1557年）止。' if A2 else '，至胡马雍收复德里（1555年）止。'),
       JG(1209.8, 1554, SC_, '1552–1555', 50, 'Peak at the start of the phase, when Adil still claimed the whole empire.', '阶段起始时之峰值，时阿迪尔仍号称全境。', pn=MPOP),
       CC(g('C', 'Trade disrupted; famine around Agra and Delhi (1555–1556).', '贸易受扰；阿格拉与德里周边饥荒（1555—1556年）。'),
          g('C', 'Hemu won many battles for Adil but lost at Panipat.', '赫穆为阿迪尔屡战屡胜，然败于帕尼帕特。'), ORD, ORD,
          g('D', 'Four rival sultans divided the empire.', '四位敌对苏丹瓜分帝国。'),
          g('D', 'Famine and civil war in the Doab.', '多阿布饥荒与内战。')))]
SPEC[SUR] = SS
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

ADDSPEC = {}
ADDSPEC[GAR] = [(J(65, 1530, 'the 52 forts from the Narmada valley to Sagar, Damoh and Bhopal (the Akbarnama: 70,000 villages)', '自讷尔默达河谷至萨加尔、达莫与博帕尔之52座要塞（《阿克巴本纪》：七万村）', 2.6),
                 CC(AGR, g('B', 'Sangram Shah took 52 forts from his neighbours.', '桑格拉姆沙自邻邦取52座要塞。'), g('B', 'Sangram Shah\'s Sanskrit learning; Bhanudatta at his court.', '桑格拉姆沙通梵学；巴努达塔在其宫廷。'), T_STD, KG, SC)),
                (J(70, 1555, 'the 52 forts of Garha-Katanga under Durgavati', '杜尔加瓦蒂治下加尔哈-卡坦加之52座要塞', 2.5),
                 CC(g('B', 'A prosperous kingdom: the Akbarnama on Garha\'s wealth and elephants.', '富庶之国：《阿克巴本纪》记加尔哈之财富与战象。'), g('C', 'Repelled Baz Bahadur; defeated by the Mughals (1564).', '击退巴兹·巴哈杜尔；败于莫卧儿（1564年）。'), ORD, T_STD, KG, SC))]
if A3:
    ADDSPEC[GAR] += [(J(30, 1710, 'the Mandla country with 29 of the 52 forts', '曼德拉地区，52堡存29', 1.2),
                      CC(AGR, g('D', 'Lost forts to Deogarh, Panna and the Mughal governors.', '失诸堡于德奥加尔、潘纳与莫卧儿总督。'), ORD, T_STD, g('D', 'Court intrigue and rebellious jagirdars.', '宫廷倾轧与封地主叛乱。'), SC)),
                     (J(26, 1760, 'Mandla under Maratha tribute', '马拉塔纳贡下之曼德拉', 1.05),
                      CC(g('D', 'Four lakhs a year to the Sagar Marathas.', '岁纳四十万卢比于萨加尔马拉塔。'), g('D', 'Stormed by the Peshwa (1742); annexed (1781).', '为佩什瓦攻破（1742年）；被兼并（1781年）。'), ORD, T_STD,
                         g('D', 'Maratha-installed rajas.', '马拉塔所立之罗阇。'), g('D', 'Maratha raids and exactions.', '马拉塔袭掠与勒索。')))]
ADDSPEC[ORC] = [(J(10, 1540, 'the Bundela lands around Orchha and Garh Kundar', '奥尔恰与加尔昆达尔周围之本德拉领地', 0.6), CC(AGR, g('C', 'Fought the Sur sultans.', '与苏尔诸苏丹交战。'), ORD, T_STD, KG, SC)),
                (J(12.5, 1580, 'Orchha with the lands later ceded to Akbar', '奥尔恰及后割予阿克巴之地', 0.8),
                 CC(AGR, g('C', 'Wars with Akbar; ceded lands (1577, 1588).', '与阿克巴交战；割地（1577、1588年）。'), g('B', 'The Raj Mandir and the poet Keshavdas.', '王宫与诗人凯沙夫达斯。'), T_STD, KG, SC)),
                (J(9, 1730, 'Orchha among the Bundela states', '本德拉诸邦中之奥尔恰', 0.62), CC(AGR, g('C', 'Held off the Marathas.', '抵御马拉塔。'), ORD, T_STD, KG, SC)),
                (J(5.4, 1790, 'Orchha (EB 1911: 2,080 square miles in 1901)', '奥尔恰（《大英百科全书》1911年版：1901年2,080平方英里）', 0.35),
                 CC(AGR, g('D', 'Lost lands to the Marathas and neighbours.', '失地于马拉塔与邻邦。'), ORD, T_STD, KG, SC))]
ADDSPEC[REW] = [(J(38, 1520, 'Bandhogarh and the Baghela lands of Baghelkhand', '班达夫加尔与巴盖尔坎德之巴盖尔领地', 1.0), CC(AGR, g('C', 'Held Bandhogarh against Sikandar Lodi; sent horse to Khanwa.', '抵御西坎达尔·洛迪守住班达夫加尔；遣骑兵赴坎瓦。'), ORD, T_STD, KG, SC)),
                (J(41, 1555, 'Baghelkhand from Bandhogarh to Gahora', '自班达夫加尔至加霍拉之巴盖尔坎德', 1.1), CC(AGR, g('C', 'Wars with the Sur sultans.', '与苏尔诸苏丹交战。'), g('B', 'Tansen at Ramchandra\'s court.', '坦森在拉姆昌德拉宫廷。'), T_STD, KG, SC)),
                (J(33.7, 1730, 'Rewa (EB 1911: about 13,000 square miles)', '雷瓦（《大英百科全书》1911年版：约13,000平方英里）', 1.0),
                 CC(AGR, g('D', 'Sacked by Panna; the raja fled to Awadh (c. 1731).', '为潘纳所洗劫；罗阇逃往奥德（约1731年）。'), ORD, T_STD, g('D', 'An infant raja and regents.', '幼主与摄政。'), SC)),
                (J(33.5, 1790, 'Rewa', '雷瓦', 1.1), CC(AGR, g('C', 'Defeated a Maratha force at Naikhai (1796).', '于奈凯败马拉塔军（1796年）。'), ORD, T_STD, KG, SC))]
if DEO:
    ADDSPEC[DEO] = [(J(62, 1720, 'Chhindwara, Betul, Nagpur, Seoni, Balaghat and Bhandara under Bakht Buland Shah', '巴赫特·布兰德沙治下之钦德瓦拉、贝图尔、那格浦尔、锡奥尼、巴拉加特与班达拉', 1.5),
                     CC(g('B', 'Settlers drawn in, villages founded, trade grew (Jenkins).', '招徕移民，建立村落，商业增长（詹金斯）。'), g('C', 'Raided Mughal territory and took districts from Chanda and Garha.', '袭扰莫卧儿领土，自钱达与加尔哈取地。'), ORD, T_STD,
                        g('B', 'Bakht Buland employed able Hindus and Muslims and brought order (Jenkins).', '巴赫特·布兰德任用干练之印度教徒与穆斯林，建立秩序（詹金斯）。'), SC))]
if CHA:
    ADDSPEC[CHA] = [(J(36, 1600, 'the Chanda country with Wairagarh and Sirpur', '钱达地区，含瓦伊拉加尔与锡尔普尔', 0.8),
                     CC(g('C', 'Tank irrigation and a land-revenue system.', '水塘灌溉与田赋制度。'), g('C', 'Took Wairagarh; paid tribute to Akbar.', '取瓦伊拉加尔；向阿克巴纳贡。'), ORD, T_STD, KG, SC)),
                    (J(34, 1690, 'Chanda after the wars with Deogarh', '与德奥加尔交战后之钱达', 0.78), CC(g('C', 'Tank irrigation.', '水塘灌溉。'), g('C', 'Defied the Mughal tribute; lost land to Deogarh.', '抗拒莫卧儿贡赋；失地于德奥加尔。'), ORD, T_STD, KG, SC)),
                    (J(30, 1745, 'Chanda under Nilkanth Shah', '尼尔坎特沙治下之钱达', 0.7),
                     CC(AGR, g('D', 'Defeated by Raghuji Bhonsle (1749, 1751).', '败于拉古吉·蓬斯勒（1749、1751年）。'), ORD, T_STD, g('D', 'A ruler who killed his own dewan.', '杀其迪万之君主。'), g('D', 'Maratha exactions of two-thirds of the revenue.', '马拉塔勒索三分之二岁入。')))]
if A6:
    ADDSPEC[PAN] = [(J(50, 1720, 'most of Bundelkhand under Chhatrasal', '查特拉萨尔治下之本德尔坎德大部', 2.0),
                     CC(g('B', 'The Panna diamond mines.', '潘纳钻石矿。'), g('B', 'Resisted the Mughal governors for fifty years.', '与莫卧儿总督周旋五十年。'), g('B', 'Court poets Bhushan and Lal Kavi.', '宫廷诗人布尚与拉尔·卡维。'), T_STD, KG, SC)),
                    (J(16, 1750, 'Panna, Harde Sah\'s share of the kingdom', '潘纳，哈尔德·萨赫所分之国', 0.65), CC(g('C', 'The diamond mines.', '钻石矿。'), g('C', 'Sacked Rewa (c. 1731).', '洗劫雷瓦（约1731年）。'), ORD, T_STD, KG, SC)),
                    (J(6.5, 1795, 'Panna (EB 1911: 2,492 square miles in 1901)', '潘纳（《大英百科全书》1911年版：1901年2,492平方英里）', 0.3),
                     CC(AGR, g('D', 'Lost ground to Ali Bahadur\'s Marathas.', '失地于阿里·巴哈杜尔之马拉塔。'), ORD, T_STD, g('D', 'A six-year interregnum (1779–1785).', '六年空位（1779—1785年）。'), SC))]
else:
    ADDSPEC[PAN] = [(J(50, 1720, 'most of Bundelkhand under Chhatrasal', '查特拉萨尔治下之本德尔坎德大部', 2.0),
                     CC(g('B', 'The Panna diamond mines.', '潘纳钻石矿。'), g('B', 'Resisted the Mughal governors for fifty years.', '与莫卧儿总督周旋五十年。'), g('B', 'Court poets Bhushan and Lal Kavi.', '宫廷诗人布尚与拉尔·卡维。'), T_STD, KG, SC))]
if RAT:
    ADDSPEC[RAT] = [(J(45, 1550, 'the Ratanpur half of the Chhattisgarh plain', '恰蒂斯加尔平原之拉坦普尔半部', 0.8), CC(AGR, ORD, ORD, T_STD, KG, SC)),
                    (J(44, 1720, 'Ratanpur', '拉坦普尔', 0.85), CC(AGR, ORD, ORD, T_STD, KG, SC))]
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
                      note_en=v[10], note_zh=v[11], source=W if v[3] == W else 'enwiki;cliopatria')
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(int(x['ruler_id'][1:]) for x in d.t['rulers'])
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S166)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
PAD, SUL, RAJ, MRJ, RANI, MIRZA, EFF = 'title.padishah', 'title.sultan', 'title.raja', 'title.maharaja', 'title.rani', 'title.mirza', 'effective_ruler'
# Mughal Empire (enwiki "List of emperors of the Mughal Empire"; EB 1911)
LM = ('enwiki "List of emperors of the Mughal Empire"', '英文维基“莫卧儿帝国皇帝列表”')
MSRC = 'enwiki;eb1911_mughal'
for rid, en, zh, s, e, xe, xz in [
        ('R015269', 'Babur', '巴布尔', 1526, 1530, '21 April 1526 – 26 December 1530', '1526年4月21日—1530年12月26日'),
        ('R015270', 'Humayun', '胡马雍', 1530, 1540, '26 December 1530 – 17 May 1540 (Kannauj); then in exile in Sindh and Persia', '1530年12月26日—1540年5月17日（曲女城）；此后流亡信德与波斯')]:
    R(MUG, rid, en, zh, s, e, PAD, lst=LM, src=MSRC, x_en=xe, x_zh=xz)
R(MUG, None, 'Kamran Mirza', '卡姆兰·米尔扎', 1540, 1545, MIRZA, EFF, lst=LM, src=MSRC, x_en='Babur\'s son, holding Kabul and Kandahar while Humayun was in exile (EB 1911: sovereign of Kabul and Lahore from 1530), until Humayun took Kabul (1545)', x_zh='巴布尔之子，胡马雍流亡时据喀布尔与坎大哈（《大英百科全书》1911年版：1530年起为喀布尔与拉合尔之主），至胡马雍取喀布尔（1545年）')
R(MUG, 'R015273', 'Humayun', '胡马雍', 1545, 1556, PAD, lst=LM, src=MSRC, x_en='took Kabul (1545); recovered Delhi on 23 July 1555 (22 February 1555 in the list); died 27 January 1556', x_zh='取喀布尔（1545年）；1555年7月23日收复德里（列表作1555年2月22日）；1556年1月27日卒')
for rid, en, zh, s, e, xe, xz in [
        ('R015274', 'Akbar', '阿克巴', 1556, 1605, '11 February 1556 – 27 October 1605', '1556年2月11日—1605年10月27日'),
        ('R015275', 'Jahangir', '贾汉吉尔', 1605, 1627, '3 November 1605 – 28 October 1627', '1605年11月3日—1627年10月28日'),
        ('R015276', 'Shah Jahan', '沙贾汗', 1628, 1658, '19 January 1628 – 31 July 1658 (deposed)', '1628年1月19日—1658年7月31日（被废）'),
        ('R015277', 'Aurangzeb', '奥朗则布', 1658, 1707, 'Alamgir; 31 July 1658 – 3 March 1707', '阿拉姆吉尔；1658年7月31日—1707年3月3日'),
        ('R015278', 'Azam Shah', '阿扎姆沙', 1707, 1707, '14 March – 20 June 1707; killed at Jajau', '1707年3月14日—6月20日；殁于贾焦'),
        ('R015279', 'Bahadur Shah I', '巴哈杜尔沙一世', 1707, 1712, '19 June 1707 – 27 February 1712', '1707年6月19日—1712年2月27日'),
        ('R015280', 'Jahandar Shah', '贾汉达尔沙', 1712, 1713, '27 February 1712 – 11 February 1713', '1712年2月27日—1713年2月11日'),
        ('R015281', 'Farrukh Siyar', '法鲁赫·西亚尔', 1713, 1719, '11 February 1713 – 28 February 1719 (deposed by the Sayyid brothers)', '1713年2月11日—1719年2月28日（为赛义德兄弟所废）'),
        ('R015282', 'Rafi ud-Darajat', '拉菲·乌德·达拉贾特', 1719, 1719, '28 February – 6 June 1719; installed by the Sayyids', '1719年2月28日—6月6日；赛义德兄弟所立'),
        ('R015283', 'Shah Jahan II', '沙贾汗二世', 1719, 1719, '6 June – 17 September 1719; installed by the Sayyids', '1719年6月6日—9月17日；赛义德兄弟所立'),
        ('R015284', 'Muhammad Shah', '穆罕默德沙', 1719, 1748, '27 September 1719 – 26 April 1748', '1719年9月27日—1748年4月26日'),
        ('R015285', 'Ahmad Shah Bahadur', '艾哈迈德沙·巴哈杜尔', 1748, 1754, '29 April 1748 – 2 June 1754 (deposed and blinded)', '1748年4月29日—1754年6月2日（被废并刺瞎）'),
        ('R015286', 'Alamgir II', '阿拉姆吉尔二世', 1754, 1759, '3 June 1754 – 29 November 1759 (murdered); installed by Imad-ul-Mulk', '1754年6月3日—1759年11月29日（被杀）；伊马德·穆尔克所立'),
        ('R015287', 'Shah Jahan III', '沙贾汗三世', 1759, 1760, '10 December 1759 – 10 October 1760; installed by Imad-ul-Mulk while Shah Alam II was proclaimed in exile', '1759年12月10日—1760年10月10日；伊马德·穆尔克所立，时沙·阿拉姆二世于流亡中称帝')]:
    R(MUG, rid, en, zh, s, e, PAD, lst=LM, src=MSRC, x_en=xe, x_zh=xz)
if A1:
    R(MUG, 'R015288', 'Shah Alam II', '沙·阿拉姆二世', 1760, 1784, PAD, lst=LM, src=MSRC, x_en='from 10 October 1760 (proclaimed in exile in 1759); under Maratha protection from 1784; reigned to 1806', x_zh='1760年10月10日起（1759年于流亡中称帝）；1784年起受马拉塔保护；在位至1806年')
    DROP('R015289', 'Jahan Shah (Bidar Bakht), installed by Ghulam Qadir in 1788: after the end of the polity (1784, S166 D1 a); not stored')
    DROP('R015290', 'Shah Alam II restored by Mahadji Scindia (1788): after the end of the polity (1784, S166 D1 a); not stored')
else:
    R(MUG, 'R015288', 'Shah Alam II', '沙·阿拉姆二世', 1760, 1788, PAD, lst=LM, src=MSRC, x_en='10 October 1760 – 31 July 1788 (deposed and blinded by Ghulam Qadir)', x_zh='1760年10月10日—1788年7月31日（为古拉姆·卡迪尔所废并刺瞎）')
    R(MUG, 'R015289', 'Jahan Shah', '贾汉沙', 1788, 1788, PAD, lst=LM, src=MSRC, x_en='Bidar Bakht; 31 July – 11 October 1788, installed by Ghulam Qadir', x_zh='比达尔·巴赫特；1788年7月31日—10月11日，古拉姆·卡迪尔所立', alt_en='Bidar Bakht', alt_zh='比达尔·巴赫特')
    R(MUG, 'R015290', 'Shah Alam II', '沙·阿拉姆二世', 1788, 1803, PAD, lst=LM, src=MSRC, x_en='restored by Mahadji Scindia on 16 October 1788; under British protection from 1803; died 1806', x_zh='1788年10月16日为马哈德吉·辛迪亚复立；1803年起受英国保护；1806年卒')
# Sur Empire (enwiki "Sur Empire" list and the king articles; Malleson)
LS = ('enwiki "Sur Empire"', '英文维基“苏尔王朝”')
SSRC = 'enwiki;malleson_akbar'
R(SUR, 'R015367', 'Sher Shah Suri', '舍尔沙·苏尔', 1538, 1545, SUL, lst=LS, src=SSRC, x_en='first coronation 6 April 1538, second 17 May 1540; killed at Kalinjar on 22 May 1545', x_zh='1538年4月6日首次加冕，1540年5月17日二次加冕；1545年5月22日殁于卡林贾尔', alt_en='Sher Khan', alt_zh='舍尔汗')
R(SUR, 'R015368', 'Islam Shah Suri', '伊斯兰沙·苏尔', 1545, 1554, SUL, lst=LS, src=SSRC, x_en='26 May 1545 – 22 November 1554', x_zh='1545年5月26日—1554年11月22日', alt_en='Salim Shah', alt_zh='萨利姆沙')
R(SUR, 'R015369', 'Firuz Shah Suri', '菲鲁兹沙·苏尔', 1554, 1554, SUL, lst=LS, src=SSRC, x_en='a boy, murdered by his uncle Mubariz Khan within days (November–December 1554)', x_zh='幼主，数日内为其舅穆巴里兹汗所杀（1554年11—12月）')
R(SUR, 'R015370', 'Muhammad Adil Shah', '穆罕默德·阿迪尔沙', 1554, SUR_E, SUL, lst=LS, src=SSRC, cert='disputed',
  x_en='Mubariz Khan (Adali); from late 1554 at Agra and Gwalior, then at Chunar; killed by Bahadur Shah of Bengal at Fathpur, April 1557 (enwiki has a second row "Adil Shah Suri", 1555–1556, for the same king)' if A2 else 'Mubariz Khan (Adali); from late 1554; lost Agra and Delhi to his rivals (1555); killed at Fathpur, April 1557',
  x_zh='穆巴里兹汗（阿达利）；1554年末起据阿格拉与瓜廖尔，后据丘纳尔；1557年4月于法特普尔为孟加拉之巴哈杜尔沙所杀（英文维基另列“阿迪尔沙·苏尔”1555—1556年一行，实为同一君主）' if A2 else '穆巴里兹汗（阿达利）；1554年末起；1555年失阿格拉与德里于诸敌；1557年4月殁于法特普尔', alt_en='Mubariz Khan', alt_zh='穆巴里兹汗')
R(SUR, 'R015371', 'Ibrahim Shah Suri', '易卜拉欣沙·苏尔', 1555, 1555, SUL, lst=LS, src=SSRC, x_en='rival sultan at Agra and Delhi (January–February 1555), defeated by Sikandar at Farah', x_zh='阿格拉与德里之敌对苏丹（1555年1—2月），于法拉为西坎达尔所败')
R(SUR, 'R015372', 'Sikandar Shah Suri', '西坎达尔沙·苏尔', 1555, SUR_E, SUL, lst=LS, src=SSRC,
  x_en='Ahmad Khan; at Delhi from February 1555 to his defeat at Sirhind (22 June 1555), then in the Siwaliks until he surrendered Mankot (25 July 1557)' if A2 else 'Ahmad Khan; at Delhi from February 1555 to his defeat at Sirhind (22 June 1555)',
  x_zh='艾哈迈德汗；1555年2月起据德里，至锡尔欣德之败（1555年6月22日），后退入锡瓦利克山至以曼科特投降（1557年7月25日）' if A2 else '艾哈迈德汗；1555年2月起据德里，至锡尔欣德之败（1555年6月22日）', alt_en='Ahmad Khan Sur', alt_zh='艾哈迈德汗·苏尔')
DROP('R015373', 'duplicate: "Adil Shah Suri" (1555) is the same king as Muhammad Adil Shah (R015370); enwiki\'s list carries him twice')
R(SUR, None, 'Hemu', '赫穆', 1555, 1556, 'title.raja', EFF, lst=('enwiki "Hemu"', '英文维基“赫穆”'), src=SSRC, cert='disputed',
  x_en='Adil Shah\'s minister and general, who took Agra and Delhi and was proclaimed raja (Vikramaditya) at Delhi (October 1556); killed after Panipat (5 November 1556)', x_zh='阿迪尔沙之大臣与将领，取阿格拉与德里，于德里称罗阇（超日王，1556年10月）；帕尼帕特之战后被杀（1556年11月5日）', alt_en='Vikramaditya', alt_zh='超日王')
# Garha kingdom (enwiki "Garha kingdom" list; History Files)
LG = ('enwiki "Garha kingdom"', '英文维基“加尔哈王国”')
GSRC = 'enwiki;historyfiles_gondwana'
for en, zh, s, e, role, t, xe, xz, cert in [
        ('Sangram Shah', '桑格拉姆沙', 1513, 1543, 'monarch', RAJ, 'Aman Das; 48th king of the house in the Ramnagar inscription', '阿曼·达斯；拉姆纳加尔铭文中本家第48代王', 'disputed'),
        ('Dalpat Shah', '达尔帕特沙', 1543, 1550, 'monarch', RAJ, 'husband of Rani Durgavati; 1543–1550 in the list (died 1548 in other accounts)', '杜尔加瓦蒂王后之夫；列表作1543—1550年（他说1548年卒）', 'disputed'),
        ('Vir Narayan', '维尔·纳拉扬', 1550, 1564, 'monarch', RAJ, 'son of Dalpat Shah, a minor under his mother\'s regency; killed at Chauragarh (1564)', '达尔帕特沙之子，幼年由其母摄政；殁于乔拉加尔（1564年）', 'probable'),
        ('Rani Durgavati', '杜尔加瓦蒂王后', 1550, 1564, EFF, RANI, 'regent; a Chandela princess; killed at Narrai (24 June 1564)', '摄政；昌德拉公主；殁于纳莱（1564年6月24日）', 'probable')]:
    R(GAR, None, en, zh, s, e, t, role, sp='circa' if s == 1513 else 'exact', lst=LG, src=GSRC, x_en=xe, x_zh=xz, cert=cert)
if A3:
    for en, zh, s, e, xe, xz in [
            ('Narendra Shah', '纳伦德拉沙', 1707, 1732, 'reigned from 1688 (the years in the dependency gap not stored)', '1688年起在位（依附中断内之年不存）'),
            ('Maharaj Shah', '马哈拉杰沙', 1732, 1742, 'killed when the Peshwa stormed Mandla (1742)', '佩什瓦攻破曼德拉时被杀（1742年）'),
            ('Shivraj Shah', '希夫拉杰沙', 1742, 1749, 'installed on paying four lakhs a year to the Marathas', '以岁纳四十万卢比于马拉塔而立'),
            ('Durjan Shah', '杜尔詹沙', 1749, 1749, '', ''),
            ('Nizam Shah', '尼扎姆沙', 1749, 1776, '', ''),
            ('Narhar Shah', '纳尔哈尔沙', 1776, 1781, 'deposed by the Sagar Marathas and imprisoned at Khurai', '为萨加尔马拉塔所废，囚于库赖')]:
        R(GAR, None, en, zh, s, e, RAJ, lst=LG, src=GSRC, x_en=xe, x_zh=xz, cert='disputed')
# Orchha State (enwiki "Orchha State" list)
LO = ('enwiki "Orchha State"', '英文维基“奥尔恰土邦”')
OSRC = 'enwiki;eb1911_bundelkhand'
for en, zh, s, e, xe, xz in [
        ('Rudra Pratap Singh', '鲁德拉·普拉塔普·辛格', 1531, 1531, 'chief at Garh Kundar from 1501; founded Orchha and died the same year', '1501年起为加尔昆达尔首领；建奥尔恰，同年卒'),
        ('Bharatichand', '巴拉蒂昌德', 1531, 1554, '', ''),
        ('Madhukar Shah', '马杜卡尔沙', 1554, 1592, 'wars with Akbar; ceded lands in 1577 and 1588', '与阿克巴交战；1577与1588年割地'),
        ('Ram Shah', '拉姆沙', 1592, 1605, 'displaced by Bir Singh Deo with Jahangir\'s support', '为贾汉吉尔所支持之比尔·辛格·德奥取代')]:
    R(ORC, None, en, zh, s, e, RAJ, lst=LO, src=OSRC, x_en=xe, x_zh=xz)
for en, zh, s, e, xe, xz in [
        ('Udwat Singh', '乌德瓦特·辛格', 1707, 1735, 'reigned from 1689 (the years in the dependency gap not stored)', '1689年起在位（依附中断内之年不存）'),
        ('Prithvi Singh', '普里特维·辛格', 1735, 1752, '', ''), ('Sanwant Singh', '桑万特·辛格', 1752, 1765, '', ''),
        ('Hati Singh', '哈蒂·辛格', 1765, 1768, '', ''), ('Man Singh', '曼·辛格', 1768, 1775, '', ''), ('Bharti Singh', '巴尔蒂·辛格', 1775, 1776, '', ''),
        ('Vikramajit Mahendra', '维克拉马吉特·马亨德拉', 1776, 1812, 'reigned to 1817', '在位至1817年')]:
    R(ORC, None, en, zh, s, e, RAJ, lst=LO, src=OSRC, x_en=xe, x_zh=xz, cert='disputed' if s == 1707 else 'probable')
# Rewa State (enwiki "Rewa (princely state)" list)
LR = ('enwiki "Rewa (princely state)"', '英文维基“雷瓦（土邦）”')
RSRC_ = 'enwiki;eb1911_rewa'
for en, zh, s, e, xe, xz, sp in [
        ('Shalivahan Deo', '沙利瓦汉·德奥', 1495, 1500, 'raja of Bandhogarh, c. 1495–1500', '班达夫加尔罗阇，约1495—1500年', 'circa'),
        ('Bir Singh Deo', '比尔·辛格·德奥', 1500, 1540, 'Veer Singh Deo; with 4,000 horse at Khanwa (Baburnama)', '维尔·辛格·德奥；率四千骑参与坎瓦之战（《巴布尔回忆录》）', 'exact'),
        ('Virbhan Singh', '维尔班·辛格', 1540, 1555, '', '', 'exact'),
        ('Ramchandra Singh', '拉姆昌德拉·辛格', 1555, 1564, 'reigned to 1592; Tansen at his court', '在位至1592年；坦森在其宫廷', 'exact')]:
    R(REW, None, en, zh, s, e, RAJ, sp=sp, lst=LR, src=RSRC_, x_en=xe, x_zh=xz, alt_en='Veer Singh Deo' if en == 'Bir Singh Deo' else '', alt_zh='维尔·辛格·德奥' if en == 'Bir Singh Deo' else '')
for en, zh, s, e, xe, xz in [
        ('Avadhut Singh', '阿瓦杜特·辛格', 1707, 1755, 'reigned from 1700, an infant at accession (the years in the dependency gap not stored)', '1700年起在位，即位时为婴儿（依附中断内之年不存）'),
        ('Ajit Singh', '阿吉特·辛格', 1755, 1809, '', ''), ('Jai Singh', '贾伊·辛格', 1809, 1812, 'reigned to 1835', '在位至1835年')]:
    R(REW, None, en, zh, s, e, RAJ, lst=LR, src=RSRC_, x_en=xe, x_zh=xz, cert='disputed' if s == 1707 else 'probable')
if DEO:
    LD = ('enwiki "Bakht Buland Shah"; History Files', '英文维基“巴赫特·布兰德沙”；History Files')
    R(DEO, None, 'Bakht Buland Shah', '巴赫特·布兰德沙', 1700, 1706, RAJ, lst=LD, src='enwiki;historyfiles_gondwana', ep='circa', x_en='raja from 1686 with Aurangzeb\'s help after his conversion; rebelled in 1700; died about 1706', x_zh='1686年改宗后借奥朗则布之助为罗阇；1700年叛离；约1706年卒')
    R(DEO, None, 'Chand Sultan', '钱德苏丹', 1706, 1739, RAJ, lst=LD, src='enwiki;historyfiles_gondwana', sp='circa', cert='disputed', x_en='moved the capital to Nagpur; died 1739', x_zh='迁都那格浦尔；1739年卒')
if CHA:
    LC = ('History Files "Gondwana"; enwiki "Chanda kingdom"', 'History Files“贡德瓦纳”；英文维基“钱达王国”')
    for en, zh, s, e, xe, xz, sp in [
            ('Babaji Ballal Shah', '巴巴吉·巴拉尔沙', 1572, 1597, 'in the Ain-i-Akbari', '见于《阿克巴则例》', 'circa'),
            ('Dhundia Ram Shah', '敦迪亚·拉姆沙', 1597, 1622, '', '', 'exact'), ('Krishna Shah', '克里希纳沙', 1622, 1640, '', '', 'exact'),
            ('Bir Shah', '比尔沙', 1640, 1691, '1640–1672 in other lists', '他表作1640—1672年', 'exact'),
            ('Ram Shah', '拉姆沙', 1691, 1735, 'his mother Rani Hirai regent at first', '初由其母希拉伊王后摄政', 'exact'),
            ('Nilkanth Shah', '尼尔坎特沙', 1735, 1751, 'imprisoned at Ballarpur by Raghuji Bhonsle (1751)', '为拉古吉·蓬斯勒囚于巴拉尔布尔（1751年）', 'exact')]:
        R(CHA, None, en, zh, s, e, RAJ, sp=sp, lst=LC, src='historyfiles_gondwana;enwiki', x_en=xe, x_zh=xz, cert='disputed')
LP = ('enwiki "Panna State"', '英文维基“潘纳土邦”')
for en, zh, s, e, xe, xz in ([('Chhatrasal', '查特拉萨尔', 1675, 1731, 'raised the revolt in 1671; died 20 December 1731', '1671年起兵；1731年12月20日卒')]
                             + ([('Harde Sah', '哈尔德·萨赫', 1731, 1739, '', ''), ('Sabha Singh', '萨巴·辛格', 1739, 1752, '', ''), ('Aman Singh', '阿曼·辛格', 1752, 1758, '', ''),
                                 ('Hindupat Singh', '欣杜帕特·辛格', 1758, 1777, '', ''), ('Anirudh Singh', '阿尼鲁德·辛格', 1777, 1779, 'followed by an interregnum (1779–1785)', '其后空位（1779—1785年）'),
                                 ('Dhokal Singh', '多卡尔·辛格', 1785, 1798, '', ''), ('Kishor Singh', '基肖尔·辛格', 1798, 1807, 'reigned to 1834', '在位至1834年')] if A6 else [])):
    R(PAN, None, en, zh, s, e, MRJ if en == 'Chhatrasal' else RAJ, lst=LP, src='enwiki;eb1911_bundelkhand', x_en=xe, x_zh=xz)
if RAT:
    LT = ('enwiki "Kalachuris of Ratnapura"', '英文维基“拉特纳补罗迦拉丘里”')
    R(RAT, None, 'Vahara', '瓦哈拉', 1494, 1513, RAJ, sp='floruit', ep='floruit', lst=LT, src='enwiki', cert='disputed', alt_en='Bahar Sahai', alt_zh='巴哈尔·萨海', x_en='attested by inscriptions of 1494 and 1513', x_zh='见于1494与1513年铭文')
    R(RAT, None, 'Raj Singh', '拉杰·辛格', 1689, 1712, RAJ, sp='circa', ep='circa', lst=LT, src='enwiki', cert='disputed', x_en='of the "long unbroken line" in the Ratanpur records (Chisholm)', x_zh='拉坦普尔记录中“绵延不绝之世系”（奇泽姆）')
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
ABS = 'gov.mon.absolute'
HIN, SUN = 'rel.hinduism', 'rel.sunni_islam'
PER, HND, SKT, GON, MRT, CHG = 'lang.persian', 'lang.hindi', 'lang.sanskrit', 'lang.gondi', 'lang.marathi', 'lang.chagatai_turkic'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', gnote[0], gnote[1])
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        role = {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
basic(MUG, [('place.agra', None, 1540, 'Agra', '阿格拉'), ('place.kabul', 1540, 1555, 'Kabul, during Humayun\'s exile and after 1545', '喀布尔，胡马雍流亡期间及1545年后'),
            ('place.agra', 1555, 1571, 'Agra (Delhi in 1555–1556)', '阿格拉（1555—1556年为德里）'), ('place.fatehpur_sikri', 1571, 1585, 'Fatehpur Sikri', '法塔赫布尔西格里'),
            ('place.lahore', 1585, 1598, 'Lahore', '拉合尔'), ('place.agra', 1598, 1648, 'Agra', '阿格拉'), ('place.delhi', 1648, None, 'Shahjahanabad (Delhi), from 1648', '沙贾汉纳巴德（德里），1648年起')],
      [(SUN, None, None, 'Sunni Islam of the dynasty (Akbar\'s Din-i Ilahi a court cult only)', '王朝之逊尼派伊斯兰教（阿克巴之神圣信仰仅为宫廷崇拜）')],
      [(PER, None, None, 'Persian, the language of administration', '波斯语，行政语言'), (CHG, None, 1556, 'Chagatai Turki of Babur\'s court', '巴布尔宫廷之察合台突厥语', 'disputed')],
      [('eth.turkic', None, None, 'the Timurid house (Barlas Turks of Chagatai-Mongol descent)', '帖木儿家族（察合台-蒙古后裔之巴鲁剌思突厥人）', 'probable')], gnote=('Hereditary emperors (padishah)', '世袭皇帝（帕迪沙）'))
basic(SUR, [('place.sasaram', None, 1540, 'Sasaram', '瑟瑟拉姆'), ('place.delhi', 1540, 1554, 'Delhi and Agra', '德里与阿格拉'), ('place.chunar', 1554, None, 'Chunar, Adil Shah\'s seat', '丘纳尔，阿迪尔沙驻地')],
      [(SUN, None, None, 'Sunni Islam', '逊尼派伊斯兰教')], [(PER, None, None, 'Persian, with Hindavi on the coins', '波斯语，钱币兼用印地语')],
      [('eth.pashtun', None, None, 'the Sur house (Afghan)', '苏尔家族（阿富汗）')], gnote=('Hereditary sultans', '世袭苏丹'))
basic(GAR, [('place.singorgarh', None, 1543, 'Singorgarh', '辛戈尔加尔'), ('place.chauragarh', 1543, 1564, 'Chauragarh', '乔拉加尔')] + ([('place.mandla', 1707, None, 'Mandla (Ramnagar nearby)', '曼德拉（附近有拉姆纳加尔）')] if A3 else []),
      [(HIN, None, None, 'Hinduised Raj Gond kings, patrons of Sanskrit learning', '印度教化之拉吉贡德诸王，护持梵学')],
      [(SKT, None, None, 'Sanskrit inscriptions and court literature', '梵语铭文与宫廷文学'), (GON, None, None, 'Gondi of the people', '民间之贡德语', 'disputed')],
      [('eth.gond', None, None, 'the Raj Gond house of Garha', '加尔哈之拉吉贡德家族')], gnote=('Hereditary rajas', '世袭罗阇'))
basic(ORC, [('place.orchha', None, 1783, 'Orchha', '奥尔恰'), ('place.tikamgarh', 1783, None, 'Tikamgarh (Tehri), from 1783', '蒂卡姆格尔（特赫里），1783年起')],
      [(HIN, None, None, 'Hindu rajas (the Ram Raja temple)', '印度教罗阇（拉姆王神庙）')], [(HND, None, None, 'Hindi (Bundeli and Braj literature)', '印地语（本德尔与布拉吉文学）')],
      [('eth.indo_aryan', None, None, 'the Bundela Rajput house', '本德拉拉其普特家族')], gnote=('Hereditary rajas', '世袭罗阇'))
basic(REW, [('place.bandhavgarh', None, 1564, 'Bandhogarh', '班达夫加尔'), ('place.rewa', 1707, None, 'Rewa (from 1618)', '雷瓦（1618年起）')],
      [(HIN, None, None, 'Hindu rajas', '印度教罗阇')], [(HND, None, None, 'Hindi (Bagheli)', '印地语（巴盖利）')],
      [('eth.indo_aryan', None, None, 'the Baghela Rajput house', '巴盖尔拉其普特家族')], gnote=('Hereditary rajas', '世袭罗阇'))
if DEO:
    basic(DEO, [('place.deogarh_gond', None, 1706, 'Deogarh', '德奥加尔'), ('place.nagpur', 1706, None, 'Nagpur, from Chand Sultan', '那格浦尔，自钱德苏丹起')],
          [(SUN, None, None, 'Islam of the converted rajas over Gond and Hindu subjects', '改宗诸罗阇之伊斯兰教，臣民为贡德人与印度教徒', 'disputed')], [(GON, None, None, 'Gondi', '贡德语', 'disputed'), (PER, None, None, 'Persian in dealings with the Mughals', '与莫卧儿往来用波斯语', 'disputed')],
          [('eth.gond', None, None, 'the Raj Gond house of Deogarh', '德奥加尔之拉吉贡德家族')], gnote=('Hereditary rajas', '世袭罗阇'))
if CHA:
    basic(CHA, [('place.chanda', None, None, 'Chanda (Chandrapur), with Ballarpur', '钱达（钱德拉普尔），兼巴拉尔布尔')], [(HIN, None, None, 'Hinduised Raj Gond kings', '印度教化之拉吉贡德诸王')],
          [(GON, None, None, 'Gondi', '贡德语', 'disputed'), (MRT, None, None, 'Marathi in records', '记录用马拉地语', 'disputed')], [('eth.gond', None, None, 'the Atram Raj Gond house of Chanda', '钱达之阿特拉姆拉吉贡德家族')], gnote=('Hereditary rajas', '世袭罗阇'))
basic(PAN, [('place.panna', None, None, 'Panna', '潘纳')], [(HIN, None, None, 'Hindu rajas (Pranami sect of Chhatrasal)', '印度教罗阇（查特拉萨尔之普拉纳米派）')], [(HND, None, None, 'Hindi (Bundeli and Braj poetry)', '印地语（本德尔与布拉吉诗歌）')],
      [('eth.indo_aryan', None, None, 'the Bundela Rajput house', '本德拉拉其普特家族')], gnote=('Hereditary rajas (maharaja)', '世袭罗阇（大君）'))
if RAT:
    basic(RAT, [('place.ratnapura', None, None, 'Ratanpur', '拉坦普尔')], [(HIN, None, None, 'Hindu kings', '印度教诸王')], [(SKT, None, None, 'Sanskrit inscriptions', '梵语铭文')],
          [('eth.indo_aryan', None, None, 'the Haihaya house', '海哈耶家族', 'disputed')])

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
# existing events checked and linked: E01971 (Khanwa: Bir Singh Deo of Bandhogarh with Rana Sanga), E02022 (Sher Shah's sack of Gaur, Sur start)
d.link_event('E01971', REW, 'party', '', source='enwiki')
# Mughal and Sur
E(ev('Battle of Chausa', '乔萨之战', 'evt.battle', 1539, 1539, [(SUR, 'party', ''), (MUG, 'party', '')],
     'Sher Khan surprised and routed Humayun\'s army on the Ganges at Chausa (26 June 1539) and was crowned again as Sher Shah.', '舍尔汗于恒河畔乔萨突袭并击溃胡马雍之军（1539年6月26日），复加冕为舍尔沙。', src='enwiki;malleson_akbar', **EX))
E(ev('Battle of Kannauj', '曲女城之战', 'evt.battle', 1540, 1540, [(SUR, 'party', ''), (MUG, 'affected', 'phase')],
     'Sher Shah defeated Humayun near Kannauj (17 May 1540); Humayun fled to Lahore, Sindh and Persia and the Sur took Hindustan.', '舍尔沙于曲女城附近败胡马雍（1540年5月17日）；胡马雍逃往拉合尔、信德与波斯，苏尔取印度斯坦。', src='enwiki;eb1911_mughal', **EX))
E(ev('Siege of Kalinjar (1545)', '卡林贾尔之围（1545年）', 'evt.siege', 1544, 1545, [(SUR, 'party', 'phase'), (REW, 'party', '')],
     'Sher Shah besieged the Chandela fort of Kalinjar, where Virbhan Singh of Bandhogarh had taken refuge; he was killed by an explosion of his own powder as the fort fell (22 May 1545).', '舍尔沙围昌德拉之卡林贾尔堡——班达夫加尔之维尔班·辛格避难于此；城破时其为己方火药爆炸所杀（1545年5月22日）。', src='enwiki;eb1911_mughal', end_precision='exact'))
E(ev('Battle of Sirhind (1555)', '锡尔欣德之战（1555年）', 'evt.battle', 1555, 1555, [(MUG, 'party', ''), (SUR, 'affected', 'end' if not A2 else '')],
     'Humayun\'s army under Bairam Khan defeated Sikandar Shah Sur at Sirhind (22 June 1555); Humayun entered Delhi on 23 July.', '胡马雍之军由拜拉姆汗统率于锡尔欣德败西坎达尔沙·苏尔（1555年6月22日）；胡马雍7月23日入德里。', src='enwiki;malleson_akbar', **EX))
E(ev('Second Battle of Panipat', '第二次帕尼帕特之战', 'evt.battle', 1556, 1556, [(MUG, 'party', ''), (SUR, 'affected', '')],
     'Akbar\'s army under Bairam Khan defeated Hemu, who had taken Agra and Delhi for Adil Shah and proclaimed himself raja; Hemu was captured and killed (5 November 1556).', '阿克巴之军由拜拉姆汗统率击败为阿迪尔沙取阿格拉与德里并自立为罗阇之赫穆；赫穆被俘处死（1556年11月5日）。', src='enwiki;malleson_akbar', **EX))
if A2:
    E(ev('Battle of Fathpur (1557)', '法特普尔之战（1557年）', 'evt.battle', 1557, 1557, [(BEN2, 'party', ''), (SUR, 'affected', 'end')],
         'Bahadur Shah of Bengal, avenging his father Muhammad Shah, defeated and killed Adil Shah at Fathpur near Munger (April 1557).', '孟加拉之巴哈杜尔沙为其父穆罕默德沙复仇，于蒙格尔附近法特普尔败杀阿迪尔沙（1557年4月）。', src='enwiki', certainty='disputed', start_precision='exact', end_precision='exact'))
    E(ev('Siege of Mankot (1557)', '曼科特之围（1557年）', 'evt.siege', 1557, 1557, [(MUG, 'party', ''), (SUR, 'affected', '')],
         'Akbar and Bairam Khan besieged Sikandar Shah Sur in Mankot for six months; he surrendered on 25 July 1557 and entered Mughal service.', '阿克巴与拜拉姆汗围西坎达尔沙·苏尔于曼科特六月；其于1557年7月25日投降并入莫卧儿效力。', src='enwiki;malleson_akbar', **EX))
E(ev('Mughal conquest of Garha', '莫卧儿征服加尔哈', 'evt.invasion', 1564, 1564, [(MUG, 'party', ''), (GAR, 'affected', 'end')],
     'Asaf Khan invaded Garha-Katanga; Rani Durgavati was defeated at Narrai and took her own life (24 June 1564), and Vir Narayan fell at Chauragarh, whose treasure went to the Mughals.', '阿萨夫汗入侵加尔哈-卡坦加；杜尔加瓦蒂王后于纳莱战败自尽（1564年6月24日），维尔·纳拉扬殁于乔拉加尔，其财宝归莫卧儿。', src='enwiki;historyfiles_gondwana', **EX))
E(ev('Akbar\'s campaigns against Madhukar Shah', '阿克巴征马杜卡尔沙', 'evt.war', 1577, 1588, [(MUG, 'party', ''), (ORC, 'party', '')],
     'Mughal armies forced Madhukar Shah of Orchha to cede lands (1577, 1588); he agreed to become a tributary but was still called a rebel in 1583.', '莫卧儿军迫奥尔恰之马杜卡尔沙割地（1577、1588年）；其同意纳贡，然1583年仍被称为叛者。', src='enwiki;eb1911_bundelkhand', certainty='disputed'))
E(ev('Battle of Karnal', '卡尔纳尔之战', 'evt.battle', 1739, 1739, [(AFS, 'party', ''), (MUG, 'affected', 'phase')],
     'Nader Shah routed Muhammad Shah\'s army at Karnal (24 February 1739), entered Delhi, massacred its people and carried off the treasury and the Peacock Throne.', '纳迪尔沙于卡尔纳尔击溃穆罕默德沙之军（1739年2月24日），入德里屠城，掠走国库与孔雀宝座。', src='enwiki', **EX))
E(ev('Durrani sack of Delhi (1757)', '杜兰尼洗劫德里（1757年）', 'evt.invasion', 1757, 1757, [(DUR, 'party', ''), (MUG, 'affected', '')],
     'Ahmad Shah Durrani took Delhi and plundered it and Mathura; he left Najib-ud-Daula as his agent at the court.', '艾哈迈德沙·杜兰尼取德里并劫掠德里与马图拉；留纳吉布·道拉为其在朝之代理人。', src='enwiki'))
E(ev('Battle of Buxar', '巴克萨尔之战', 'evt.battle', 1764, 1764, [(MUG, 'party', ''), (OUD, 'party', '')],
     'The East India Company defeated the allied armies of Shah Alam II, Shuja-ud-Daula of Awadh and Mir Qasim of Bengal (23 October 1764); the emperor sought British protection.', '东印度公司击败沙·阿拉姆二世、奥德之舒贾·道拉与孟加拉之米尔·卡西姆之联军（1764年10月23日）；皇帝求英国保护。', src='enwiki;eb1911_mughal', **EX))
E(ev('Treaty of Allahabad', '安拉阿巴德条约', 'evt.treaty', 1765, 1765, [(MUG, 'party', ''), (OUD, 'party', '')],
     'Shah Alam II granted the Company the diwani of Bengal, Bihar and Orissa for an annual tribute of 26 lakhs and received Kora and Allahabad, where he lived under Company protection (12 August 1765).', '沙·阿拉姆二世授公司孟加拉、比哈尔与奥里萨财政权，换取每年二百六十万卢比贡金及科拉与安拉阿巴德，居此受公司保护（1765年8月12日）。', src='enwiki;eb1911_mughal', **EX))
E(ev('Shah Alam II\'s return to Delhi', '沙·阿拉姆二世返回德里', 'evt.restoration', 1771, 1772, [(MUG, 'party', 'phase'), (GWL, 'party', '')],
     'Escorted by Mahadji Scindia\'s Maratha army, Shah Alam II left Allahabad and re-entered Delhi (January 1772), losing the Company\'s subsidy.', '沙·阿拉姆二世由马哈德吉·辛迪亚之马拉塔军护送离安拉阿巴德，重入德里（1772年1月），失公司之津贴。', src='enwiki;eb1911_mughal'))
E(ev('Mahadji Scindia\'s regency', '马哈德吉·辛迪亚摄政', 'evt.treaty', 1784, 1784, [(GWL, 'party', ''), (MUG, 'affected', 'end' if A1 else 'phase')],
     'Shah Alam II made the Peshwa vakil-i-mutlaq with Mahadji Scindia as his deputy (December 1784); Maratha troops held Delhi and the regent governed in the emperor\'s name.', '沙·阿拉姆二世任佩什瓦为全权摄政，以马哈德吉·辛迪亚为其代理（1784年12月）；马拉塔军据德里，摄政以皇帝之名施政。', src='enwiki', start_precision='exact', end_precision='exact'))
if not A1:
    E(ev('Ghulam Qadir\'s seizure of Delhi', '古拉姆·卡迪尔夺德里', 'evt.coup', 1788, 1788, [(MUG, 'affected', ''), (GWL, 'party', '')],
         'The Rohilla Ghulam Qadir seized Delhi, deposed and blinded Shah Alam II and set up Bidar Bakht; Mahadji Scindia retook the city and restored the emperor (October 1788).', '罗希拉人古拉姆·卡迪尔夺德里，废并刺瞎沙·阿拉姆二世，立比达尔·巴赫特；马哈德吉·辛迪亚收复德里并复立皇帝（1788年10月）。', src='enwiki;eb1911_mughal', **EX))
    E(ev('Battle of Delhi (1803)', '德里之战（1803年）', 'evt.battle', 1803, 1803, [(GWL, 'party', ''), (MUG, 'affected', 'end')],
         'General Lake defeated the Scindia\'s army outside Delhi (11 September 1803) and took the emperor under British protection.', '莱克将军于德里城外败辛迪亚之军（1803年9月11日），将皇帝置于英国保护之下。', src='enwiki;eb1911_mughal', **EX))
# Garha
if A3:
    E(ev('Peshwa\'s storming of Mandla', '佩什瓦攻破曼德拉', 'evt.invasion', 1742, 1742, [(MAR, 'party', ''), (GAR, 'affected', 'phase')],
         'The Peshwa Balaji Baji Rao and the Sagar Marathas attacked Garha-Mandla and killed Maharaj Shah; his son Shivraj Shah was installed on paying four lakhs a year.', '佩什瓦巴拉吉·巴吉·拉奥与萨加尔马拉塔攻加尔哈-曼德拉，杀马哈拉杰沙；其子希夫拉杰沙以岁纳四十万卢比而立。', src='enwiki;historyfiles_gondwana'))
    E(ev('Maratha annexation of Garha-Mandla', '马拉塔兼并加尔哈-曼德拉', 'evt.annexation', 1781, 1781, [(MAR, 'party', ''), (GAR, 'affected', 'end')],
         'The Sagar Marathas deposed Narhar Shah, the last Gond raja of Mandla, and imprisoned him at Khurai; Mandla passed to the Bhonsles in 1799.', '萨加尔马拉塔废曼德拉末代贡德罗阇纳尔哈尔沙，囚于库赖；曼德拉于1799年归蓬斯勒。', src='enwiki;historyfiles_gondwana'))
# Orchha and Rewa
E(ev('Treaty of Orchha with the East India Company', '奥尔恰与东印度公司之条约', 'evt.treaty', 1812, 1812, [(ORC, 'party', 'end')],
     'The raja of Orchha concluded a treaty of alliance with the Company (23 December 1812) and the state entered the Bundelkhand Agency.', '奥尔恰罗阇与公司订立同盟条约（1812年12月23日），入本德尔坎德代理处。', src='enwiki', **EX))
E(ev('Treaty of Rewa with the East India Company', '雷瓦与东印度公司之条约', 'evt.treaty', 1812, 1812, [(REW, 'party', 'end')],
     'After a Pindari raid through Rewa, Jai Singh accepted a treaty that made Rewa a British protectorate (5 October 1812).', '品达里人过境劫掠后，贾伊·辛格接受条约，雷瓦成为英国保护国（1812年10月5日）。', src='enwiki;eb1911_rewa', **EX))
E(ev('Siege of Bandhogarh (1498–1499)', '班达夫加尔之围（1498—1499年）', 'evt.siege', 1498, 1499, [(DEL, 'party', ''), (REW, 'party', '')],
     'Sikandar Lodi besieged the Baghela fort of Bandhogarh and failed to take it.', '西坎达尔·洛迪围巴盖尔之班达夫加尔堡未克。', src='enwiki', certainty='disputed'))
E(ev('Battle of Naikhai', '奈凯之战', 'evt.battle', 1796, 1796, [(REW, 'party', ''), (MAR, 'party', '')],
     'Rewa troops defeated a Maratha force of Ali Bahadur of Banda under Yashwant Rao, who was killed.', '雷瓦军击败班达阿里·巴哈杜尔麾下亚什万特·拉奥所率马拉塔军，亚什万特·拉奥战死。', src='enwiki', certainty='disputed'))
# Panna (Chhatrasal)
E(ev('Bangash\'s invasion of Bundelkhand', '班加什入侵本德尔坎德', 'evt.war', 1728, 1729, [(MUG, 'party', ''), (PAN, 'party', ''), (MAR, 'party', '')],
     'Muhammad Khan Bangash, the Mughal governor of Allahabad, defeated Chhatrasal and besieged him at Jaitpur; Baji Rao I relieved him (March 1729) and Bangash withdrew.', '莫卧儿安拉阿巴德总督穆罕默德汗·班加什败查特拉萨尔并围之于杰特布尔；巴吉·拉奥一世解围（1729年3月），班加什撤退。', src='enwiki;eb1911_bundelkhand'))
if A6:
    E(ev('Partition of Chhatrasal\'s kingdom', '查特拉萨尔分国', 'evt.partition', 1731, 1731, [(PAN, 'affected', 'phase'), (MAR, 'party', '')],
         'At Chhatrasal\'s death his kingdom was divided: Panna to Harde Sah, Banda to Jagat Raj and a third to the Peshwa Baji Rao I.', '查特拉萨尔卒，其国分割：潘纳归哈尔德·萨赫，班达归贾加特·拉杰，三分之一归佩什瓦巴吉·拉奥一世。', src='enwiki;eb1911_bundelkhand'))
    E(ev('Sack of Rewa by Panna', '潘纳洗劫雷瓦', 'evt.invasion', 1731, 1731, [(PAN, 'party', ''), (REW, 'affected', '')],
         'Harde Sah of Panna sacked Rewa and Avadhut Singh fled to Pratapgarh in Awadh.', '潘纳之哈尔德·萨赫洗劫雷瓦，阿瓦杜特·辛格逃往奥德之普拉塔普格尔。', src='enwiki', certainty='disputed'))
    E(ev('Panna succession war', '潘纳继承战争', 'evt.succession', 1779, 1785, [(PAN, 'affected', 'phase')],
         'After the death of Anirudh Singh (1779) the throne of Panna stood vacant for six years amid a war among the claimants, until Dhokal Singh succeeded (1785).', '阿尼鲁德·辛格卒（1779年）后潘纳王位虚悬六年，诸王位争夺者相争，至多卡尔·辛格继位（1785年）。', src='enwiki', certainty='disputed'))
    E(ev('Company sanad to Panna (1807)', '公司授潘纳册书（1807年）', 'evt.treaty', 1807, 1807, [(PAN, 'party', 'end')],
         'After the Company took over the Peshwa\'s rights in Bundelkhand (1803), Kishor Singh of Panna received a sanad confirming him as a British dependant.', '公司接管佩什瓦在本德尔坎德之权利（1803年）后，潘纳之基肖尔·辛格获册书确认为英国附属。', src='enwiki;eb1911_bundelkhand', certainty='disputed'))
# Deogarh, Chanda, Ratanpur
if DEO:
    E(ev('Bakht Buland Shah\'s rebellion', '巴赫特·布兰德沙叛离', 'evt.revolt', 1700, 1700, [(DEO, 'party', 'start'), (MUG, 'affected', '')],
         'Bakht Buland Shah of Deogarh rebelled against Aurangzeb and plundered Mughal territory on both sides of the Wardha; Aurangzeb renamed him "Nigun Bakht".', '德奥加尔之巴赫特·布兰德沙叛奥朗则布，劫掠瓦尔达河两岸莫卧儿领土；奥朗则布改称其为“卑运”。', src='enwiki;historyfiles_gondwana', certainty='disputed'))
    E(ev('Raghuji Bhonsle\'s seizure of Nagpur', '拉古吉·蓬斯勒取那格浦尔', 'evt.annexation', 1739, 1743, [(NAG, 'party', 'start'), (DEO, 'affected', 'end')],
         'Raghuji Bhonsle of Berar killed the usurper Wali Khan, set up Akbar Shah and Burhan Shah at Nagpur (1739) and took the administration into his own hands (1743).', '贝拉尔之拉古吉·蓬斯勒杀篡位者瓦利汗，立阿克巴沙与布尔汉沙于那格浦尔（1739年），并自掌政务（1743年）。', src='enwiki;historyfiles_gondwana'))
if CHA:
    E(ev('Raghuji Bhonsle\'s conquest of Chanda', '拉古吉·蓬斯勒征服钱达', 'evt.annexation', 1749, 1751, [(NAG, 'party', ''), (CHA, 'affected', 'end')],
         'Raghuji Bhonsle defeated Nilkanth Shah, who ceded two-thirds of the revenue by treaty (1749); when he rose again Raghuji imprisoned him at Ballarpur and annexed Chanda (1751).', '拉古吉·蓬斯勒败尼尔坎特沙，后者以条约让出三分之二岁入（1749年）；其再叛，拉古吉囚之于巴拉尔布尔并兼并钱达（1751年）。', src='enwiki;eb1911_gondwana', end_precision='exact'))
if RAT:
    E(ev('Maratha conquest of Ratanpur', '马拉塔征服拉坦普尔', 'evt.invasion', 1740, 1741, [(NAG, 'party', ''), (RAT, 'affected', 'end')],
         'Bhaskar Pant, general of the Bhonsles of Nagpur, took the Haihaya kingdom of Ratanpur without a struggle and made it recognise Nagpur\'s suzerainty.', '那格浦尔蓬斯勒之将巴斯卡尔·潘特不战而取拉坦普尔海哈耶王国，令其承认那格浦尔之宗主地位。', src='enwiki;eb1911_gondwana'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Hemu\'s kingship at Delhi', '赫穆于德里称王', 1556, 1556, 'i3', SUR,
   'Hemu, Adil Shah\'s minister, took Agra and Delhi and was proclaimed raja (Vikramaditya) at Delhi in October 1556, a month before his defeat and death at Panipat (5 November 1556): under a year (I3); stored as an effective ruler of the Sur Empire (S166)',
   '阿迪尔沙之大臣赫穆取阿格拉与德里，1556年10月于德里称罗阇（超日王），一月后于帕尼帕特败亡（1556年11月5日）：不足一年（I3）；作为苏尔王朝之实际统治者存录（S166）', src='enwiki;malleson_akbar')
if not A3:
    XC('Garha kingdom under the Mughals and the Marathas', '莫卧儿与马拉塔治下之加尔哈王国', 1567, 1781, 'i5_v3', GAR,
       'The Raj Gond house of Garha restored by Akbar (Chandra Shah, c. 1567) on ceding ten forts, then at Mandla under Mughal and, from 1742, Maratha overlordship until the annexation by the Sagar Marathas (1781): no lasting period of its own wars and treaties is shown (S166 D3 b)',
       '阿克巴复立之加尔哈拉吉贡德家族（昌德拉沙，约1567年）割十堡，后据曼德拉，先后处莫卧儿与（1742年起）马拉塔宗主之下，至萨加尔马拉塔兼并（1781年）：未见持久之自主战和（S166 D3 b）', src='enwiki;historyfiles_gondwana')
if not A4:
    XC('Gond kingdom of Deogarh', '德奥加尔贡德王国', 1580, 1743, 'i5_v3', NAG,
       'The Raj Gond rajas of Deogarh from Jatba (fl. 1580s), vassals of Chanda and then of the Mughals in the subah of Berar; Bakht Buland Shah, recognised by Aurangzeb (1686), rebelled in 1700 and founded Nagpur (1702), but his kingdom is treated as a Mughal vassal turned Bhonsle client (Raghuji, 1739–1743) without a lasting independent period (S151 C130 test; S166 D4 b)',
       '自贾特巴（1580年代）起之德奥加尔拉吉贡德诸罗阇，先为钱达、后为贝拉尔省内莫卧儿之藩属；巴赫特·布兰德沙获奥朗则布承认（1686年），1700年叛离并建那格浦尔（1702年），然其国视为由莫卧儿藩属转为蓬斯勒附庸（拉古吉，1739—1743年），无持久独立时期（S151 C130检验；S166 D4 b）', src='enwiki;historyfiles_gondwana')
if not A5:
    XC('Chanda kingdom', '钱达王国', 1572, 1751, 'defer', NAG,
       'The Raj Gond kingdom of Chanda (traditional start c. 1240, annexed by the Bhonsles of Nagpur in 1751): its king list and dates rest on the district gazetteers and secondary compilations, which could not be read, and the extent of its Mughal subordination is unclear (S151 C130 test; S166 D5 b)',
       '钱达之拉吉贡德王国（传统起始约1240年，1751年为那格浦尔蓬斯勒兼并）：其王表与年代依县志与二手汇编，未能读取，其对莫卧儿之从属程度不明（S151 C130检验；S166 D5 b）', src='enwiki;eb1911_gondwana')
if not A6:
    XC('Panna State after Chhatrasal', '查特拉萨尔之后之潘纳土邦', 1731, 1807, 'filter', PAN,
       'The Bundela rajas of Panna from Harde Sah (1731) to the Company\'s sanad (1807): one of the successor shares of Chhatrasal\'s kingdom, under the Peshwa\'s influence and, from 1792, paramountcy (EB 1911) (S166 D6 b)',
       '自哈尔德·萨赫（1731年）至公司册书（1807年）之潘纳本德拉诸罗阇：查特拉萨尔之国分割后之一份，处佩什瓦影响下，1792年起受其宗主（《大英百科全书》1911年版）（S166 D6 b）', src='enwiki;eb1911_bundelkhand')
if A7:
    XC('Later Haihaya kingdom of Ratanpur', '拉坦普尔后期海哈耶王国', 1494, 1741, 'defer', 'P01712',
       'The Haihaya kings of Ratanpur in Chhattisgarh from Vahara (inscriptions of 1494 and 1513) to the Maratha conquest (1741; Mohan Singh to 1758): no ruler between 1513 and the late 17th century is attested in a contemporary record, the house split with a Raipur branch, and the later line rests on the deshbahi records and the genealogy of 55 kings examined in the 19th century (S160 carry; S166 D7 a)',
       '恰蒂斯加尔拉坦普尔之海哈耶诸王，自瓦哈拉（1494与1513年铭文）至马拉塔征服（1741年；莫汉·辛格至1758年）：1513年至17世纪末无君主见于同时代记载，家族另分赖布尔支系，后期世系依19世纪所考之地方记录与55代王谱系（S160遗留；S166 D7 a）', src='enwiki;eb1911_gondwana')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s166_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10): the Mughal dependency gaps of the new polities
for name_en, name_zh, s, e, native, note_en, note_zh in (
        [('Orchha under the Mughals', '莫卧儿治下之奥尔恰', 1605, 1707, ORC,
          'The dependency gap of Orchha State: Bir Singh Deo and his successors held Orchha as Mughal vassals serving in the imperial wars (R2 a), with direct Mughal rule after Jujhar Singh\'s revolt (1635–1641) (S166).',
          '奥尔恰土邦之依附中断：比尔·辛格·德奥及其继承人以莫卧儿藩属领奥尔恰并随帝国出征（R2 a），朱贾尔·辛格叛乱后莫卧儿直接统治（1635—1641年）（S166）。'),
         ('Rewa under the Mughals', '莫卧儿治下之雷瓦', 1564, 1707, REW,
          'The dependency gap of Rewa State: the Baghela rajas as Mughal vassals (R2 a), with Bandhogarh taken by Akbar (1597) and Duryodhan Singh installed (1602) (S166).',
          '雷瓦土邦之依附中断：巴盖尔诸罗阇为莫卧儿藩属（R2 a），阿克巴取班达夫加尔（1597年）并立杜尔约丹·辛格（1602年）（S166）。')]
        + ([('Garha-Mandla under the Mughals', '莫卧儿治下之加尔哈-曼德拉', 1564, 1707, GAR,
             'The dependency gap of the Garha kingdom: direct Mughal rule after the conquest (1564–c. 1567), then the restored rajas as Mughal vassals (R2 a; S166 D3 a).',
             '加尔哈王国之依附中断：征服后莫卧儿直接统治（1564—约1567年），其后复立之诸罗阇为莫卧儿藩属（R2 a；S166 D3 a）。')] if A3 else
           [('Garha-Mandla under the Mughals and the Marathas', '莫卧儿与马拉塔治下之加尔哈-曼德拉', 1564, 1781, GAR,
             'The land of the Garha kingdom after the Mughal conquest (1564): Mughal rule and the restored rajas as vassals, then Maratha overlordship from 1742 to the annexation (1781) (S166 D3 b).',
             '莫卧儿征服（1564年）后加尔哈王国之地：莫卧儿统治及复立诸罗阇为藩属，1742年起受马拉塔宗主至兼并（1781年）（S166 D3 b）。')])):
    d.add_administration(name_en=name_en, name_zh=name_zh, type='protectorate', start=s, end=e, admin_polity_ids=MUG if e <= 1707 else f'{MUG};{MAR}',
                         native_polity_id=native, present_day_codes='IND', certainty='disputed', source='enwiki', note_en=note_en, note_zh=note_zh)
if A1:
    d.add_administration(name_en='Delhi under the Scindias', name_zh='辛迪亚治下之德里', type='client_state', start=1784, end=1803, admin_polity_ids=GWL,
                         native_polity_id=MUG, present_day_codes='IND', certainty='disputed', source='enwiki;eb1911_mughal',
                         note_en='The emperor\'s remaining lands around Delhi under Mahadji Scindia and Daulat Rao Scindia as vakil-i-mutlaq, with Maratha garrisons, until the British capture of Delhi (1803) (S166 D1 a).',
                         note_zh='马哈德吉·辛迪亚与道拉特·拉奥·辛迪亚以全权摄政控制德里周围皇帝余领，有马拉塔驻军，至英军占领德里（1803年）（S166 D1 a）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
d.set_crosswalk(MUG, 'Mughal Empire', relation='same', wikidata='Q33296',
                note_en=f'Snapshots 1529–1858 (peak 3,760.2 thousand km², 1700–1705; 1540–1555 polygons are Kabul and Kandahar); this polity 1526–{MUG_E} (date_check: the polygons run to 1858)',
                note_zh=f'快照1529—1858年（峰值376.02万平方公里，1700—1705年；1540—1555年多边形为喀布尔与坎大哈）；本政权1526—{MUG_E}年（date_check：多边形延至1858年）', source='cliopatria')
d.set_crosswalk(SUR, 'Sur Empire', relation='same', wikidata='Q373650',
                note_en=f'Snapshots 1540–1594 (peak 1,254.3 thousand km², 1547–1551; the polygons from 1556 are the Bengal Sur and Karrani lands); this polity 1538–{SUR_E} (date_check)',
                note_zh=f'快照1540—1594年（峰值125.43万平方公里，1547—1551年；1556年起多边形为孟加拉苏尔与卡拉尼之地）；本政权1538—{SUR_E}年（date_check）', source='cliopatria')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #8 Mughal Empire (P00782-02 kept), #6 Western Qin (typical small state)
RSRC = {MUG: 'enwiki;eb1911_mughal', SUR: 'enwiki;malleson_akbar', GAR: 'enwiki;historyfiles_gondwana;eb1911_gondwana', ORC: 'enwiki;eb1911_bundelkhand', REW: 'enwiki;eb1911_rewa', PAN: 'enwiki;eb1911_bundelkhand'}
for k in (DEO, CHA, RAT):
    if k:
        RSRC[k] = 'enwiki;eb1911_gondwana;historyfiles_gondwana'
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
assert any(p['phase_id'] == 'P00782-02' and p['start'] == '1556' and p['end'] == '1707' for p in d.t['phases']), 'anchor phase P00782-02 must be kept'

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in BATCH:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S166 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
