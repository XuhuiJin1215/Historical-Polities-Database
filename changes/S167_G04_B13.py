"""S167 — S3-G04-B13: the Rajput kingdoms, 943–1818. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S167-G04-B13.md. Template: changes/S166_G04_B12b.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the Kingdom of Mewar (P00255), the Kingdom of Amber (P00467), the Kingdom of Marwar (P00576), Bikaner State (P00732);
adds from the S151 screening: the Kingdom of Jaisalmer (C123), Bundi State (C124); tests: Kota (C125) and the other Rajputana
states (C126: Alwar added under D7; Sirohi, Karauli, Dungarpur, Banswara, Pratapgarh, Kishangarh recorded; Dholpur, Jhalawar,
Tonk recorded as British creations); administrations (W10) for the Mughal dependency gaps (R2 a).

Switches (recommendation first; see the report):
  D1 Mewar, start: 'a' 943 (R1 a: Bharttripatta II's inscription with the title maharajadhiraja; the Guhilas were Pratihara
     feudatories before; "Traditional (nominal) start: c. 566") | 'b' c. 728 (Bappa Rawal at Chittor; the Pratihara tie read as
     an alliance).
  D2 Amber, shape: 'a' two spans, c. 1503–1562 and 1708–1818 (v1.16: from Prithviraj Singh I, the first raja attested outside the
     genealogy; homage to Mewar read as V2) | 'b' one span 1708–1818 (the Kachhwaha chiefs before 1562 recorded as Mewar
     feudatories, i5_v3).
  D3 Marwar, start: 'a' 1395 (Rao Chunda takes Mandore: EB 1911, "it was not till the time of Rao Chanda that Marwar was actually
     conquered"; "Nominal start: 1243") | 'b' 1243 (Rao Siha at Pali, enwiki and zhwiki; the legacy 1226 corrected).
  D4 Marwar, resumption: 'a' 1707 (R2 a as written: dependency gap 1581–1707 with the direct Mughal occupation 1679–1707 inside it;
     Ajit Singh takes Jodhpur, 12 March 1707) | 'b' 1679 (the Rathore war for Ajit Singh, crowned by the loyalists in 1679, read as
     the house's own war: dependency gap 1581–1679).
  D5 Bundi, shape: 'a' one span 1707–1818 (R2 a default; "Nominal start: c. 1342"; for two centuries the Hadas were Mewar vassals and
     Surjan was set up by Mewar in 1554) | 'b' two spans, c. 1342–1569 and 1707–1818.
  D6 Kota (C125): 'a' add 1707–1817 (R2 a: Shah Jahan's grant of 1631 is a watan jagir; "Nominal start: 1631") | 'b' record (i5_v3).
  D7 Alwar (C126): 'a' add 1775–1811 (Pratap Singh Naruka renounced Jaipur's allegiance; ends at the engagement of 1811 barring
     political intercourse without British consent, R7 a) | 'b' record (defer to the successor states, B16).

Run from the repo root:  python changes/S167_G04_B13.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S167_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S167')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
MEW, AMB, MWR, BIK = 'P00255', 'P00467', 'P00576', 'P00732'
LEGACY = [MEW, AMB, MWR, BIK]
MUG, DLS, MLW, GJS, SUR, GWL, MRT = 'P00782', 'P00562', 'P00695', 'P00683', 'P00791', 'P01393', 'P00847'
TAG = ('S3-G04-B13 (S167): ', 'S3-G04-B13（S167）：')
EX = dict(start_precision='exact', end_precision='exact')
EBS = 'eb1911_rajputana'
MEW_S = 943 if A1 else 728
MWR_S = 1395 if A3 else 1243
MWR_R = 1707 if A4 else 1679

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
if not any(s['source_id'] == EBS for s in d.t['sources']):
    d.add_source(EBS, 'Encyclopaedia Britannica, 11th ed. (1911), "Rajputana", "Udaipur", "Jaipur", "Jodhpur", "Bikanir", "Jaisalmer", "Bundi", "Kotah", "Alwar", "Sirohi", "Karauli", "Dungarpur", "Banswara", "Kishangarh", "Dholpur", "Jhalawar", "Tonk" (read at en.wikisource)',
                 EB + 'Rajputana', DATE,
                 'Read: Rajputana — the clans were conquered, overawed or conciliated by Akbar, all except the Sisodhyia clan, which submitted to Jehangir in 1616; Aurangzeb\'s death led to a triple alliance of the three leading chiefs; by the end of the 18th century nearly the whole of Rajputana had been subdued by the Mahrattas; by the end of 1818 treaties had been executed by the Rajput states. Udaipur: the dynasty is said to have settled at Chitor in the 8th century; after Akbar took Chitor (1568) the capital moved to Udaipur; British protection 1817; 12,691 sq. m. Jaipur: said to have been founded about 1128 by Dhula Rai; Jai Singh II founded Jaipur in 1728; treaty of protection 1818; 15,579 sq. m. Jodhpur: Rathor chiefs settled at Pali after 1194, but it was not till the time of Rao Chanda that Marwar was actually conquered; Jodha founded Jodhpur (1459); Akbar invaded in 1561; Aurangzeb invaded in 1679; the triple alliance; Sindhia levied tribute. Bikanir: Bika began the conquest about 1465, built the fort in 1485 and the city in 1488; Akbar married a daughter of Kalyan Singh (1570); wars with Jodhpur through the 18th century; treaty 9 May 1818. Jaisalmer: Jaisal founded the fort and city in 1156; in 1294 Ala-ud-din\'s army sacked it and for some time it was quite deserted; Rawal Sabal Singh acknowledged Shah Jahan; decline until Mulraj (1762); relations with the British 1818. Bundi: founded about 1342 by Rao Dewa (Deoraj); Rao Surjan (1554) joined the emperors (1569); the title maharao raja for Budh Singh (1707); treaty of 10 February 1818. Kotah: bestowed on a younger son of the Bundi raja by Shah Jahan. Alwar: founded by Pratap Singh (1740–1791); Bakhtawar Singh\'s treaty of offensive and defensive alliance (1803); the engagement of 1811 prohibited political intercourse without British consent. Dungarpur and Banswara fell under the Moguls and Mahrattas in turn; Kishangarh founded under Akbar by a younger son of Jodhpur; Dholpur handed to Kirat Singh in 1806; Jhalawar created in 1838; Tonk created for Amir Khan in 1817.')
if not any(s['source_id'] == 'zhwiki' for s in d.t['sources']):
    d.add_source('zhwiki', 'Chinese Wikipedia', 'https://zh.wikipedia.org/', DATE, '')
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
R2N = ('R2 a (v1.49): the raja held his kingdom as a Mughal watan jagir, served as a mansabdar in the imperial wars and made none of his own; self-government kept',
       'R2 a（v1.49）：罗阇以莫卧儿世袭封地领其国，以曼萨布达尔身份随帝国出征而不自行用兵；保有自治')

# ------------------------------------------------------------------ 0. vocabulary
for pid_, lat, lon, qid, men, mzh, nen, nzh in [
        ('place.udaipur', '24.58', '73.68', 'Q200340', 'Udaipur', '乌代布尔', 'Founded by Udai Singh II (1559); capital of Mewar after the fall of Chittor (1568) (point by hand: the enwiki API gives no coordinates)', '乌代·辛格二世所建（1559年）；奇托尔陷落（1568年）后梅瓦尔之都（坐标手定：英文维基API未给坐标）'),
        ('place.amber', '26.99', '75.85', '', 'Amer', '阿梅尔', 'Capital of the Kachhwaha rajas until Jaipur was founded (1727) (hand point, approximate)', '卡奇瓦哈诸罗阇之都，至建斋浦尔（1727年）（手定坐标，约略）'),
        ('place.jodhpur', '26.28', '73.02', 'Q200019', 'Jodhpur', '焦特布尔', 'Founded by Rao Jodha (1459) below the Mehrangarh fort', '乔达王所建（1459年），位于梅兰加尔堡下'),
        ('place.bikaner', '28.017', '73.312', 'Q200718', 'Bikaner', '比卡内尔', 'Fort built by Rao Bika (1485), city from 1488', '比卡王建堡（1485年），1488年建城')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, modern_en=men, modern_zh=mzh, note_en=nen, note_zh=nzh, source=W,
               reason='coordinates and QID from the English Wikipedia API (S167)' if qid else 'hand point (S167)')
NEWPL = [('place.chittorgarh', 'Chittor', '奇托尔', 'Chittorgarh', '奇托尔加尔', '24.88', '74.63', 'Q41827', 'Fortress capital of the Guhilas from the 13th century and of the Sisodias to 1568', '13世纪起古希拉之要塞都城，西索迪亚沿用至1568年'),
         ('place.nagda_mewar', 'Nagda (Nagahrada)', '纳格达（那伽赫拉达）', 'Nagda, near Eklingji', '纳格达（近埃克林吉）', '24.73', '73.71', '', 'Early seat of the Guhilas of Medapata (hand point, approximate)', '梅达帕塔古希拉之早期驻地（手定坐标，约略）'),
         ('place.mandore', 'Mandore', '曼多尔', 'Mandore', '曼多尔', '26.35', '73.04', '', 'Rathore capital from Rao Chunda (1395) until Jodhpur (1459) (hand point, approximate)', '自春达王（1395年）起拉索尔之都，至焦特布尔（1459年）（手定坐标，约略）'),
         ('place.jaipur', 'Jaipur', '斋浦尔', 'Jaipur', '斋浦尔', '26.915', '75.82', 'Q66485', 'Planned city founded by Sawai Jai Singh II (1727), capital from then', '萨瓦伊·贾伊·辛格二世所建之规划城市（1727年），此后为都'),
         ('place.jaisalmer', 'Jaisalmer', '杰伊瑟尔梅尔', 'Jaisalmer', '杰伊瑟尔梅尔', '26.913', '70.915', 'Q242898', 'Fort and city founded by Rawal Jaisal (1156)', '贾伊萨尔所建之堡与城（1156年）'),
         ('place.bundi', 'Bundi', '本迪', 'Bundi', '本迪', '25.44', '75.64', 'Q862612', 'Capital of the Hada Chauhans of Bundi', '本迪哈达乔汉之都'),
         ('place.kota', 'Kota', '科塔', 'Kota', '科塔', '25.18', '75.83', 'Q330531', 'Capital of the Hada Chauhans of Kota on the Chambal', '昌巴尔河畔科塔哈达乔汉之都')]
if not A3:
    NEWPL.append(('place.pali_marwar', 'Pali', '帕利', 'Pali', '帕利', '25.77', '73.33', 'Q6634626', 'Seat of Rao Siha and the first Rathore chiefs (D3 b)', '悉哈王与早期拉索尔首领之驻地（D3 b）'))
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in NEWPL:
    kw = dict(wikidata=qid) if qid else {}
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, **kw)
d.set_term('places', 'place.alwar', note_en='Fort taken by Pratap Singh Naruka (1775); capital of Alwar State', note_zh='普拉塔普·辛格·纳鲁卡取其堡（1775年）；阿尔瓦尔土邦之都', source=W, reason='note (S167)')
for tid, en, zh, nen, nzh in [
        ('title.rawal', 'Rawal', '拉瓦尔', 'Rajput royal title of the Guhilas of Chittor and the Bhatis of Jaisalmer', '奇托尔古希拉与杰伊瑟尔梅尔巴蒂之拉其普特王号'),
        ('title.maharawal', 'Maharawal', '摩诃拉瓦尔', 'Title of the rulers of Jaisalmer from Amar Singh (1661) and of Dungarpur', '杰伊瑟尔梅尔统治者自阿马尔·辛格（1661年）起之称号，栋格尔布尔亦用之'),
        ('title.maharao', 'Maharao', '摩诃拉奥', 'Title of the Hada rulers of Kota (Maharao) and Bundi (Maharao Raja, from 1707)', '科塔（摩诃拉奥）与本迪（摩诃拉奥·罗阇，1707年起）哈达统治者之称号'),
        ('title.rao_raja', 'Rao Raja', '拉奥·罗阇', 'Title of the rajas of Bundi from Surjan (1569) and of the first rulers of Alwar', '本迪诸罗阇自苏尔詹（1569年）起及阿尔瓦尔最初统治者之称号')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m', source=W)

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(MEW, enwiki='Kingdom of Mewar', wikidata='Q17319155', present_day_codes='IND', founder_en='Guhadatta (Guhila)', founder_zh='古哈达塔（古希拉）', source='enwiki;eb1911_rajputana')
d.set_polity(AMB, enwiki='Kingdom of Amber', wikidata='Q6124144', present_day_codes='IND', name_zh='阿梅尔王国', founder_en='Dulha Rai', founder_zh='杜尔哈·拉伊', source='enwiki;eb1911_rajputana')
d.set_polity(MWR, enwiki='Kingdom of Marwar', wikidata='Q6207845', present_day_codes='IND', name_zh='马尔瓦尔王国',
             founder_en='Rao Chunda' if A3 else 'Rao Siha', founder_zh='春达王' if A3 else '悉哈王', source='enwiki;zhwiki;eb1911_rajputana')
d.set_polity(BIK, enwiki='Bikaner State', wikidata='Q859966', present_day_codes='IND', founder_en='Rao Bika', founder_zh='比卡王', source='enwiki;eb1911_rajputana')
for pid, ty, en, zh, s, e, nen, nzh in [
        (MEW, 'alternative', 'Udaipur State', '乌代布尔土邦', '', '', 'Name after the capital Udaipur (zhwiki title)', '依都城乌代布尔之称（中文维基条目名）'),
        (MEW, 'historiographic', 'Guhilas of Medapata', '梅达帕塔古希拉', '', 1303, 'The Guhila house of Nagda-Ahar and Chittor', '纳格达-阿哈尔与奇托尔之古希拉家族'),
        (MEW, 'historiographic', 'Sisodia dynasty', '西索迪亚王朝', 1326, 1615, 'The Rana branch of the Guhilas', '古希拉之拉那支'),
        (MEW, 'historiographic', 'Sisodia dynasty', '西索迪亚王朝', 1708, 1818, 'The Rana branch of the Guhilas (after the dependency gap)', '古希拉之拉那支（依附中断后）'),
        (AMB, 'alternative', 'Jaipur State', '斋浦尔土邦', 1727, 1818, 'Name after Jaipur, founded by Jai Singh II (zhwiki title)', '依贾伊·辛格二世所建之斋浦尔之称（中文维基条目名）'),
        (AMB, 'alternative', 'Dhundhar', '敦达尔', '', '', 'The region and kingdom of the Kachhwahas', '卡奇瓦哈之地区与王国'),
        (MWR, 'alternative', 'Jodhpur State', '焦特布尔土邦', 1459, 1581, 'Name after the capital Jodhpur', '依都城焦特布尔之称'),
        (MWR, 'alternative', 'Jodhpur State', '焦特布尔土邦', MWR_R, 1818, 'Name after the capital Jodhpur (after the dependency gap)', '依都城焦特布尔之称（依附中断后）'),
        (BIK, 'historiographic', 'Rathores of Bikaner', '比卡内尔拉索尔', '', '', 'The Rathore house founded by Rao Bika', '比卡王所建之拉索尔家族')]:
    d.add_name(pid, ty, en, zh, start=s, end=e, source='enwiki;zhwiki', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities (with the dependency gaps, R2 a)
def note(pid, no, src, en, zh, cert='probable', sp=None, ep=None, tag=True):
    kw = {}
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), **kw)
# --- Mewar
MT = TIER('A', 'the Guhila inscriptions (943, 951, 971, 977; the Chittor inscription of 1274) and the Persian chronicles of the Delhi sultans.', '古希拉铭文（943、951、971、977年；1274年奇托尔铭文）及德里诸苏丹之波斯编年史。')
d.set_span(MEW, 1, start=MEW_S, start_precision='exact' if A1 else 'circa', source='enwiki;eb1911_rajputana', drop_phases=True)
d.add_gap(MEW, last_year=1615, resume_year=1708, source='enwiki;eb1911_rajputana', reason_en='R2 a: Mughal dependency gap from the treaty of 1615 to the Rajput alliance of 1708')
if A1:
    note(MEW, 1, 'enwiki;eb1911_rajputana',
         'the kingdom of the Guhilas of Medapata (Mewar), counted from 943 (S167 D1 a; R1 a), when Bharttripatta II, whose forebears had acknowledged the Gurjara-Pratiharas, appears in his inscriptions with the imperial title maharajadhiraja, through Allata, who killed one Devapala (perhaps the Pratihara king), the capital at Ahar, the wars with the Paramaras, Chahamanas and Chaulukyas (Chittor under Kumarapala by 1151; Kirtipala\'s occupation, c. 1171–1182, while Samantasimha held Vagad, so not a gap), the division into the Rawal and Rana branches, Jaitrasimha\'s wars with Iltutmish, and Samarasimha\'s tribute to Alauddin Khalji, to the fall of Chittor (1303), when Ratnasimha of the Rawal branch was defeated. Traditional (nominal) start: c. 566 (Guhadatta, the founder in the dynasty\'s genealogy; Bappa Rawal took Chittor c. 728; the earliest record is Shiladitya\'s Samoli inscription of 646). '
         + MT[0],
         '梅达帕塔（梅瓦尔）古希拉之王国，自943年起计（S167 D1 a；R1 a）：其先祖曾奉古尔贾拉-普拉蒂哈拉为宗主，是年巴尔特里帕塔二世于铭文中称帝号“摩诃罗阇地罗阇”；经杀一德瓦帕拉（或即普拉蒂哈拉王）之阿拉塔，都阿哈尔，与帕拉马拉、乔汉及遮娄其诸战（1151年前奇托尔属鸠摩罗波罗；基尔蒂帕拉约1171—1182年占据，时萨曼塔辛哈据瓦加德，故不计间断），分为拉瓦尔与拉那两支，贾伊特拉辛哈与伊勒图特米什之战，萨马拉辛哈向阿拉丁·卡尔吉纳贡，至奇托尔陷落（1303年）、拉瓦尔支之拉特纳辛哈战败止。传统（名义）起始：约566年（王族谱系之始祖古哈达塔；巴帕·拉瓦尔约728年取奇托尔；最早之记载为646年希拉迪蒂亚之萨莫利铭文）。'
         + MT[1], sp='exact', ep='exact')
else:
    note(MEW, 1, 'enwiki;eb1911_rajputana',
         'the kingdom of the Guhilas of Medapata (Mewar), counted from c. 728 (S167 D1 b), when Bappa Rawal took Chittor from the Mori kings and joined Nagabhata I of the Pratiharas against the Arabs (the tie read as an alliance), through Bharttripatta II\'s imperial title (943), Allata, the capital at Ahar, the wars with the Paramaras, Chahamanas and Chaulukyas, the division into the Rawal and Rana branches and Jaitrasimha\'s wars with Iltutmish, to the fall of Chittor (1303). Traditional (nominal) start: c. 566 (Guhadatta, the founder in the dynasty\'s genealogy). '
         + MT[0],
         '梅达帕塔（梅瓦尔）古希拉之王国，自约728年起计（S167 D1 b）：时巴帕·拉瓦尔自莫里王取奇托尔，并联合普拉蒂哈拉之那伽巴塔一世抗阿拉伯人（视为同盟）；经巴尔特里帕塔二世称帝号（943年）、阿拉塔、都阿哈尔、与帕拉马拉、乔汉及遮娄其诸战、分为拉瓦尔与拉那两支及贾伊特拉辛哈与伊勒图特米什之战，至奇托尔陷落（1303年）止。传统（名义）起始：约566年（王族谱系之始祖古哈达塔）。'
         + MT[1], cert='disputed', sp='circa', ep='exact')
note(MEW, 2, 'enwiki;eb1911_rajputana',
     'After a gap (1303–1326: Alauddin Khalji took Chittor; Khizr Khan and then Maldev Songara held it for Delhi), Hammir Singh of the Sisodia (Rana) branch of the Guhila house, a descendant of Rahapa, retook Chittor (1326; §3.3, gap 23 years), through Kshetra Singh, Lakha and Mokal, Kumbha\'s victories over Malwa and Gujarat and his forts, Rana Sanga\'s victories over the sultans of Malwa, Gujarat and Delhi and his defeat by Babur at Khanwa (1527), the sacks of Chittor by Bahadur Shah of Gujarat (1535) and by Akbar (1568), Udai Singh II\'s new capital at Udaipur and Maharana Pratap\'s war after Haldighati (1576), to the treaty of February 1615, when Amar Singh I met Prince Khurram at Gogunda, sent his heir to serve the emperor with 1,000 horse and accepted Mughal suzerainty (R2 a: the submission year named in the rule; EB 1911: the Sisodhyia clan submitted to Jehangir in 1616).',
     '经中断（1303—1326年：阿拉丁·卡尔吉取奇托尔；希兹尔汗及马尔德夫·松加拉为德里守之）后，古希拉家族西索迪亚（拉那）支、拉哈帕之后裔哈米尔·辛格收复奇托尔（1326年；§3.3，中断23年），经克谢特拉·辛格、拉卡与莫卡尔，孔巴胜摩腊婆与古吉拉特并筑诸堡，拉那·桑伽胜摩腊婆、古吉拉特与德里诸苏丹而于坎瓦败于巴布尔（1527年），古吉拉特之巴哈杜尔沙（1535年）与阿克巴（1568年）两度洗劫奇托尔，乌代·辛格二世新都乌代布尔及哈尔迪加蒂（1576年）后普拉塔普大君之战，至1615年2月条约止：时阿马尔·辛格一世于戈贡达会库拉姆王子，遣储君率千骑侍奉皇帝，接受莫卧儿宗主（R2 a：规则所列之归附年；《大英百科全书》1911年版：西索迪亚1616年归顺贾汉吉尔）。',
     tag=False, sp='exact', ep='exact')
note(MEW, 3, 'enwiki;eb1911_rajputana',
     'After a dependency gap (1615–1708: Karan Singh II, Jagat Singh I, Raj Singh I and Jai Singh as Mughal vassals; Raj Singh\'s war with Aurangzeb for Ajit Singh of Marwar (1679–1681) ended in the treaty of 1681, by which Jai Singh ceded parganas and sent a contingent to the Deccan; treated as a revolt inside the gap, as Jujhar Singh\'s in Orchha (S166); ' + R2N[0] + '), Amar Singh II acted again on his own account in the Rajput alliance of 1708 with Ajit Singh of Marwar and Jai Singh II of Amber against Bahadur Shah I (Jodhpur and Sambhar retaken), through Sangram Singh II\'s victory at Bandanwara (1711) and coinage of his own (1713), the Hurda conference against the Marathas (1734), Maratha chauth, Scindia\'s and Holkar\'s exactions and the Pindari raids, to the treaty of 13 January 1818 with the East India Company (R7 a; EB 1911: British protection 1817).',
     '经依附中断（1615—1708年：卡兰·辛格二世、贾伽特·辛格一世、拉杰·辛格一世与贾伊·辛格为莫卧儿藩属；拉杰·辛格为马瓦尔之阿吉特·辛格与奥朗则布交战（1679—1681年），以1681年条约告终，贾伊·辛格割帕尔加纳并遣兵赴德干；视为中断内之叛乱，同奥尔恰之朱贾尔·辛格（S166）；' + R2N[1] + '）后，阿马尔·辛格二世于1708年与马瓦尔之阿吉特·辛格、阿梅尔之贾伊·辛格二世结盟抗巴哈杜尔沙一世（收复焦特布尔与桑巴尔），复自主行事；经桑格拉姆·辛格二世胜于班丹瓦拉（1711年）并自铸钱币（1713年），抗马拉塔之胡尔达会议（1734年），马拉塔四一税、辛迪亚与霍尔卡之勒索及品达里袭掠，至1818年1月13日与东印度公司订约止（R7 a；《大英百科全书》1911年版：1817年受英国保护）。',
     tag=False, sp='exact', ep='exact')
# --- Amber
AT = TIER('A', 'the Akbarnama on Bharmal\'s submission (1562) and the Mughal records of the Kachhwaha rajas; Jai Singh II\'s own works.', '《阿克巴本纪》记巴尔马尔归附（1562年）及莫卧儿关于卡奇瓦哈诸罗阇之记载；贾伊·辛格二世之著作。')
TRAD_AMB = ('Traditional (nominal) start: c. 1028 (Dulha Rai\'s migration from Narwar to Dausa in the family tradition; EB 1911: about 1128). ', '传统（名义）起始：约1028年（家族传统中杜尔哈·拉伊自纳尔瓦尔迁至道萨；《大英百科全书》1911年版：约1128年）。')
AMB2 = ('the Kachhwaha rajas acted again on their own account when Jai Singh II, displaced by Bahadur Shah I in favour of his brother Bijai Singh (1707), left the imperial camp with Ajit Singh and Amar Singh II and was restored at Amber by October 1708 (the Rajput alliance of 1708; Bahadur Shah accepted him in 1710), through Jai Singh\'s observatories and the foundation of Jaipur (1727), the war of succession between Ishwari Singh and Madho Singh I with Maratha intervention (1743–1750), the defeat at Bhatwara (1761), the Maratha and Pindari exactions and the battles with Mahadji Scindia (Tunga and Lalsot, 1787), to the treaty of 2 April 1818 with the East India Company (R7 a). ',
        '卡奇瓦哈诸罗阇于贾伊·辛格二世复自主行事：其为巴哈杜尔沙一世所废而立其弟比贾伊·辛格（1707年），乃与阿吉特·辛格、阿马尔·辛格二世离帝营，至1708年10月复位于阿梅尔（1708年拉其普特同盟；巴哈杜尔沙1710年承认之）；经贾伊·辛格之天文台与建斋浦尔（1727年），伊什瓦里·辛格与马多·辛格一世之继承战争及马拉塔干预（1743—1750年），巴特瓦拉之败（1761年），马拉塔与品达里之勒索及与马哈德吉·辛迪亚之战（1787年通加与拉尔索特），至1818年4月2日与东印度公司订约止（R7 a）。')
if A2:
    d.set_span(AMB, 1, start=1503, start_precision='exact', source='enwiki;eb1911_rajputana', drop_phases=True)
    d.add_gap(AMB, last_year=1562, resume_year=1708, source='enwiki;eb1911_rajputana', reason_en='R2 a: Mughal dependency gap from Bharmal\'s submission (1562) to Jai Singh II\'s restoration (1708)')
    note(AMB, 1, 'enwiki;eb1911_rajputana',
         'the Kachhwaha kingdom of Amber (Dhundhar), counted from 1503 (S167 D2 a; v1.16), the accession of Prithviraj Singh I, the first raja known outside the bardic genealogy (no earlier contemporary record was found), who did homage to Mewar as a junior ally (V2; Rima Hooja, cited by enwiki) and fought under Rana Sanga at Khanwa (1527), through Puranmal, helped by Humayun, Ratan Singh, who accepted Sur suzerainty (tribute: V2), and Bharmal, who gave hostages to the Mughal governor of Mewat (1558), to Bharmal\'s submission to Akbar at Sanganer and the marriage of his daughter to the emperor (January 1562; R2 a: the submission year named in the rule). '
         + TRAD_AMB[0] + AT[0],
         '阿梅尔（敦达尔）之卡奇瓦哈王国，自1503年起计（S167 D2 a；v1.16），即普里特维拉杰·辛格一世即位——首位见于游吟诗人谱系之外之罗阇（未见更早之同时代记载）——其以小盟友身份向梅瓦尔致敬（V2；英文维基引丽玛·胡贾），并随拉那·桑伽战于坎瓦（1527年）；经得胡马雍之助之普兰马尔、接受苏尔宗主之拉坦·辛格（纳贡：V2）及向梅瓦特莫卧儿总督交出人质之巴尔马尔（1558年），至巴尔马尔于桑加内尔归附阿克巴并以女嫁皇帝止（1562年1月；R2 a：规则所列之归附年）。'
         + TRAD_AMB[1] + AT[1], cert='disputed', sp='exact', ep='exact')
    note(AMB, 2, 'enwiki;eb1911_rajputana',
         'After a dependency gap (1562–1708: Bharmal, Bhagwant Das, Man Singh I, Bhau Singh, Mirza Raja Jai Singh I, Ram Singh I and Bishan Singh as Mughal generals and governors; ' + R2N[0] + '), ' + AMB2[0],
         '经依附中断（1562—1708年：巴尔马尔、巴格万特·达斯、曼·辛格一世、巴乌·辛格、米尔扎王贾伊·辛格一世、拉姆·辛格一世与比沙恩·辛格为莫卧儿将领与总督；' + R2N[1] + '）后，' + AMB2[1],
         tag=False, sp='exact', ep='exact')
else:
    d.set_span(AMB, 1, start=1708, start_precision='exact', source='enwiki;eb1911_rajputana', drop_phases=True)
    note(AMB, 1, 'enwiki;eb1911_rajputana',
         'the Kachhwaha kingdom of Amber (Dhundhar), counted from 1708 (S167 D2 b; R2 a), when ' + AMB2[0]
         + 'Nominal start: 1562 (Bharmal\'s submission to Akbar; the Kachhwaha chiefs before it are recorded as feudatories of Mewar, and the years 1562–1708 are Mughal vassalage). ' + TRAD_AMB[0] + AT[0],
         '阿梅尔（敦达尔）之卡奇瓦哈王国，自1708年起计（S167 D2 b；R2 a），' + AMB2[1]
         + '名义起始：1562年（巴尔马尔归附阿克巴；此前之卡奇瓦哈首领作为梅瓦尔藩属记录，1562—1708年为莫卧儿藩属）。' + TRAD_AMB[1] + AT[1], cert='disputed', sp='exact', ep='exact')
# --- Marwar
WT = TIER('A', 'the Bithu memorial stone of Rao Siha (1273), the Persian chronicles of the Delhi and Gujarat sultans and Muhnot Nainsi\'s Khyat (17th century).', '悉哈王之比图纪念碑（1273年）、德里与古吉拉特诸苏丹之波斯编年史及蒙诺特·奈恩西之《编年》（17世纪）。')
MWR1 = ('through Ranmal\'s role in Mewar and his murder (1438), Jodha\'s recovery of Mandore (1453) and foundation of Jodhpur (1459), Rao Ganga\'s alliance with Rana Sanga, Maldeo\'s conquests of Nagaur, Ajmer, Jalor and Bikaner (Ferishta: the most potent prince of Hindustan), Sher Shah\'s victory at Sammel (1544; Jodhpur held for months, Maldeo at Siwana, so not a gap), Akbar\'s occupation of Jodhpur (1565) and Chandrasen\'s resistance from Bhadrajun and in the hills, to the Mughal annexation at Chandrasen\'s death (January 1581). ',
        '经兰马尔干预梅瓦尔及被杀（1438年），乔达收复曼多尔（1453年）并建焦特布尔（1459年），甘加王与拉那·桑伽结盟，马尔德奥征服纳高尔、阿杰梅尔、贾洛尔与比卡内尔（费里什塔：印度斯坦最强之君），舍尔沙于萨梅尔之胜（1544年；焦特布尔失守数月，马尔德奥据锡瓦纳，故不计间断），阿克巴占焦特布尔（1565年）及昌德拉森自巴德拉琼与山区之抵抗，至昌德拉森卒时莫卧儿兼并（1581年1月）止。')
d.set_span(MWR, 1, start=MWR_S, start_precision='exact' if A3 else 'circa', source='enwiki;zhwiki;eb1911_rajputana', drop_phases=True)
d.add_gap(MWR, last_year=1581, resume_year=MWR_R, source='enwiki;eb1911_rajputana',
          reason_en='R2 a: Mughal annexation (1581), Udai Singh restored as a vassal (1583); ' + ('the direct occupation 1679–1707 inside the gap' if A4 else 'the gap ends with the Rathore war (1679)'))
if A3:
    note(MWR, 1, 'enwiki;zhwiki;eb1911_rajputana',
         'the Rathore kingdom of Marwar, counted from 1395 (S167 D3 a), when Rao Chunda, ruler from 1383, made Mandore, received in dowry from the Parihars, his capital and held it against Zafar Khan of Gujarat (1396) (EB 1911: "it was not till the time of Rao Chanda that Marwar was actually conquered"), '
         + MWR1[0] + 'Nominal start: 1243 (Rao Siha\'s settlement at Pali; the Rathore chiefs of Pali, Kher and Mahewa before Chunda fought their neighbours and the sultans from no fixed capital; legacy 1226). ' + WT[0],
         '马尔瓦尔之拉索尔王国，自1395年起计（S167 D3 a）：时1383年起为王之春达王以帕里哈尔所陪嫁之曼多尔为都，并于1396年拒古吉拉特之扎法尔汗（《大英百科全书》1911年版：“至春达王时马尔瓦尔方真正被征服”），'
         + MWR1[1] + '名义起始：1243年（悉哈王定居帕利；春达以前帕利、凯德与马赫瓦之拉索尔首领与邻邦及诸苏丹交战而无固定都城；旧数据作1226年）。' + WT[1], sp='exact', ep='exact')
else:
    note(MWR, 1, 'enwiki;zhwiki;eb1911_rajputana',
         'the Rathore kingdom of Marwar, counted from 1243 (S167 D3 b; enwiki and zhwiki; the legacy 1226 is the start of the enwiki list), when Rao Siha, perhaps of the Gahadavala house of Kannauj, settled at Pali and took the title rao, through his successors at Kher and Mahewa, nine of fifteen of whom fell in battle, Rao Chunda\'s capture of Mandore (1395), '
         + MWR1[0] + WT[0],
         '马尔瓦尔之拉索尔王国，自1243年起计（S167 D3 b；英文与中文维基；旧数据1226年为英文维基列表之起点）：时或出自曲女城加哈达瓦拉家族之悉哈王定居帕利并称拉奥，经其于凯德与马赫瓦之继承者——十五人中九人战死——春达王取曼多尔（1395年），'
         + MWR1[1] + WT[1], cert='disputed', sp='circa', ep='exact')
MWR2 = ('to the treaty of 6 January 1818, when Man Singh entered into a subsidiary alliance with the East India Company (R7 a).',
        '至1818年1月6日曼·辛格与东印度公司订立附属同盟止（R7 a）。')
MWR2b = ('through Abhai Singh\'s governorship of Gujarat, the battle of Gangwana with Jaipur (1741), the succession wars of Ram Singh, Bakht Singh and Vijay Singh with Maratha intervention (Jayappa Scindia), the partition imposed by Jankoji Scindia, the defeat by Mahadji Scindia\'s brigades at Merta (1790) and the tribute to the Marathas, ',
         '经阿拜·辛格任古吉拉特总督，与斋浦尔之甘格瓦纳之战（1741年），拉姆·辛格、巴赫特·辛格与维贾伊·辛格之继承战争及马拉塔干预（贾亚帕·辛迪亚），扬科吉·辛迪亚强加之分割，于梅尔塔败于马哈德吉·辛迪亚之旅团（1790年）及向马拉塔纳贡，')
if A4:
    note(MWR, 2, 'enwiki;eb1911_rajputana',
         'After a dependency gap (1581–1707: direct Mughal rule (1581–1583), then Udai Singh, Sur Singh, Gaj Singh I and Jaswant Singh as Mughal vassals and generals (' + R2N[0] + '), and from Jaswant Singh\'s death (December 1678) direct Mughal occupation of Jodhpur, a plain gap of about 28 years as R2 a states, against which the loyalists under Durgadas Rathore crowned the infant Ajit Singh (1679) and fought the Rathore war, holding much of the countryside and levying chauth (1681–1707); the §3.3 limit of 25 years is not applied because the house\'s government in arms never ceased (S167 D4 a)), Ajit Singh\'s Rathores took Jodhpur on 12 March 1707, nine days after Aurangzeb\'s death, and joined the Rajput alliance of 1708 (Jodhpur retaken from Bahadur Shah\'s governor; Ajit recognised in 1710), '
         + MWR2b[0] + MWR2[0],
         '经依附中断（1581—1707年：莫卧儿直接统治（1581—1583年），其后乌代·辛格、苏尔·辛格、伽阇·辛格一世与贾斯万特·辛格为莫卧儿藩属与将领（' + R2N[1] + '），贾斯万特·辛格卒（1678年12月）后莫卧儿直接占领焦特布尔——如R2 a所言为普通中断，约28年——杜尔加达斯·拉索尔所率忠臣立幼主阿吉特·辛格（1679年）并进行拉索尔战争，据大片乡野并征四一税（1681—1707年）；因本家之武装政权从未中断，不适用§3.3之25年限（S167 D4 a））后，阿吉特·辛格之拉索尔人于奥朗则布卒后九日（1707年3月12日）取焦特布尔，并加入1708年拉其普特同盟（自巴哈杜尔沙之总督手中收复焦特布尔；阿吉特1710年获承认），'
         + MWR2b[1] + MWR2[1], tag=False, cert='disputed', sp='exact', ep='exact')
else:
    note(MWR, 2, 'enwiki;eb1911_rajputana',
         'After a dependency gap (1581–1679: direct Mughal rule (1581–1583), then Udai Singh, Sur Singh, Gaj Singh I and Jaswant Singh as Mughal vassals and generals; ' + R2N[0] + '), the Rathore house made war on its own account from 1679 (S167 D4 b), when Aurangzeb declared Jodhpur crown land after Jaswant Singh\'s death and the loyalists under Durgadas Rathore crowned the infant Ajit Singh and fought the Rathore war against the empire, with Mewar\'s alliance (1679–1681), recovering much of the countryside and levying chauth (1681–1707), until they took Jodhpur on 12 March 1707, then the Rajput alliance of 1708, '
         + MWR2b[0] + MWR2[0],
         '经依附中断（1581—1679年：莫卧儿直接统治（1581—1583年），其后乌代·辛格、苏尔·辛格、伽阇·辛格一世与贾斯万特·辛格为莫卧儿藩属与将领；' + R2N[1] + '）后，拉索尔家族自1679年起自主用兵（S167 D4 b）：时贾斯万特·辛格卒，奥朗则布宣布焦特布尔为皇室领地，杜尔加达斯·拉索尔所率忠臣立幼主阿吉特·辛格并与帝国进行拉索尔战争，得梅瓦尔结盟（1679—1681年），收复大片乡野并征四一税（1681—1707年），至1707年3月12日取焦特布尔，继有1708年拉其普特同盟，'
         + MWR2b[1] + MWR2[1], tag=False, cert='disputed', sp='exact', ep='exact')
# --- Bikaner
BT = TIER('A', 'the Persian chronicles of the Mughals (Akbarnama on Kalyan Mal and Rai Singh) and the Bikaner inscriptions (the fort, 1594).', '莫卧儿波斯编年史（《阿克巴本纪》记卡里安·马尔与拉伊·辛格）及比卡内尔铭文（城堡，1594年）。')
d.add_gap(BIK, last_year=1542, resume_year=1544, source='enwiki;eb1911_rajputana', reason_en='Maldeo of Marwar annexed Bikaner (1542); Kalyan Mal restored after Sammel (1544)')
d.add_gap(BIK, last_year=1570, resume_year=1707, source='enwiki;eb1911_rajputana', reason_en='R2 a: Mughal dependency gap from Kalyan Mal\'s submission at Nagaur (1570)')
note(BIK, 1, 'enwiki;eb1911_rajputana',
     'the Rathore kingdom of Bikaner, counted from c. 1465, when Bika, a son of Rao Jodha of Marwar, set out to conquer Jangladesh from the Jat clans and the Bhatis (EB 1911: about 1465; the fort in 1485, the city in 1488; his brother Suja later conceded Bikaner as a separate kingdom), through Lunkaran\'s raids and Jait Singh\'s defeat of Kamran Mirza at Ratisar (1534), to 1542, when Maldeo of Marwar defeated and killed Jait Singh and annexed Bikaner. '
     + BT[0],
     '比卡内尔之拉索尔王国，自约1465年起计：时马尔瓦尔乔达王之子比卡出兵自贾特诸氏族与巴蒂人手中征服姜格拉德什（《大英百科全书》1911年版：约1465年；1485年建堡，1488年建城；其兄苏贾后承认比卡内尔为独立王国），经伦卡兰之袭掠及贾伊特·辛格于拉蒂萨尔败卡姆兰·米尔扎（1534年），至1542年马瓦尔之马尔德奥败杀贾伊特·辛格并兼并比卡内尔止。'
     + BT[1], cert='probable', sp='circa', ep='exact')
note(BIK, 2, 'enwiki;eb1911_rajputana',
     'After a gap (1542–1544: Maldeo of Marwar held Bikaner while Kalyan Mal took refuge at Sirsa), Kalyan Mal was restored when Sher Shah defeated Maldeo at Sammel (January 1544), and ruled until he submitted to Akbar at Nagaur and gave him a daughter in marriage (1570; R2 a: the submission year named in the rule).',
     '经中断（1542—1544年：马瓦尔之马尔德奥据比卡内尔，卡里安·马尔避居锡尔萨）后，舍尔沙于萨梅尔败马尔德奥（1544年1月），卡里安·马尔复位，至其于纳高尔归附阿克巴并以女嫁之（1570年；R2 a：规则所列之归附年）止。',
     tag=False, sp='exact', ep='exact')
note(BIK, 3, 'enwiki;eb1911_rajputana',
     'After a dependency gap (1570–1707: Rai Singh, Dalpat, Sur Singh, Karan Singh, deposed by Aurangzeb (1667), and Anup Singh as Mughal generals; ' + R2N[0] + '), the rajas of Bikaner acted again on their own account after Aurangzeb\'s death (1707; the year of R2 a, disputed), through the wars with Jodhpur that raged intermittently through the 18th century (EB 1911; Abhai Singh\'s siege of Bikaner, 1739–1740), Gaj Singh\'s long reign and Surat Singh\'s, whose tyranny led to the rising of his thakurs (1815), to the treaty of 9 March 1818 with the East India Company (R7 a).',
     '经依附中断（1570—1707年：拉伊·辛格、达尔帕特、苏尔·辛格、为奥朗则布所废之卡兰·辛格（1667年）及阿努普·辛格为莫卧儿将领；' + R2N[1] + '）后，比卡内尔诸罗阇于奥朗则布死后（1707年；依R2 a所定之年，有争议）复自主行事，经18世纪与焦特布尔断续之战（《大英百科全书》1911年版；阿拜·辛格围比卡内尔，1739—1740年），伽阇·辛格之长治及苏拉特·辛格之治——其暴政致诸塔库尔起事（1815年）——至1818年3月9日与东印度公司订约止（R7 a）。',
     tag=False, cert='disputed', sp='exact', ep='exact')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B13 (S167): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
# --- Jaisalmer (C123)
JT = TIER('A', 'the inscriptions of the Jain temples in the fort (15th century, under Rawal Lachman Singh and his successors) and the Persian chronicles of the Delhi sultans.', '城堡内耆那教神庙之铭文（15世纪，拉瓦尔拉赫曼·辛格及其继承者时）及德里诸苏丹之波斯编年史。')
JAI = ADD('JAI', 'Kingdom of Jaisalmer', '杰伊瑟尔梅尔王国', 'IND', 'enwiki;eb1911_rajputana', 'Kingdom of Jaisalmer', 'Q1678784', ('Rawal Jaisal', '拉瓦尔·贾伊萨尔'),
          [SP(1156, 1570, 'enwiki;eb1911_rajputana',
              'the Bhati kingdom of Jaisalmer in the Thar desert, counted from 1156, when Rawal Jaisal moved his capital from Lodhruva to the new fort of Jaisalmer (enwiki; EB 1911; the traditional date, kept on the narrative of a founder held historical, v1.16), through the sack of the fort by Alauddin Khalji\'s army (c. 1299; EB 1911: 1294), after which it lay deserted for some years until the surviving Bhatis reoccupied it (dates uncertain; not entered as a gap), the levies on the caravan trade, Lunkaran\'s defence against Humayun (1541) and Maldeo\'s pressure, to 1570, when Rawal Harraj submitted to Akbar at Nagaur and gave him a daughter in marriage (R2 a: the submission year named in the rule; EB 1911 puts the acknowledgement of the emperor under Sabal Singh, 1651–1661). Traditional (nominal) start: 1153 (Jaisal\'s accession in the list). '
              + JT[0],
              '塔尔沙漠中杰伊瑟尔梅尔之巴蒂王国，自1156年起计：时拉瓦尔·贾伊萨尔自洛德鲁瓦迁都新建之杰伊瑟尔梅尔堡（英文维基；《大英百科全书》1911年版；传统年代，依v1.16以其开创者被视为历史人物而保留），经阿拉丁·卡尔吉之军洗劫城堡（约1299年；《大英百科全书》1911年版作1294年）——此后城堡荒废数年，至幸存之巴蒂人重据（年代不详；不计为中断）——商队贸易之课税，伦卡兰抵御胡马雍（1541年）及马尔德奥之压力，至1570年拉瓦尔哈尔拉杰于纳高尔归附阿克巴并以女嫁之止（R2 a：规则所列之归附年；《大英百科全书》1911年版将承认皇帝系于萨巴尔·辛格，1651—1661年）。传统（名义）起始：1153年（列表中贾伊萨尔即位）。'
              + JT[1], cert='disputed', sp='exact', ep='exact'),
           SP(1707, 1818, 'enwiki;eb1911_rajputana',
              'After a dependency gap (1570–1707: Harraj, Bhim Singh, Kalyan Das, Manohar Das, Ramchandra, Sabal Singh, Amar Singh and Jaswant Singh as Mughal vassals; ' + R2N[0] + '), the rawals of Jaisalmer acted again on their own account after Aurangzeb\'s death (1707; the year of R2 a, disputed), through Budh Singh and Akhai Singh, when most of the outlying provinces were lost to Marwar, Bikaner and the Daudputras of Bahawalpur (EB 1911), and Mulraj II\'s long reign under his minister Salim Singh, to the treaty of 12 December 1818 with the East India Company (R7 a).',
              '经依附中断（1570—1707年：哈尔拉杰、比姆·辛格、卡利安·达斯、马诺哈尔·达斯、拉姆昌德拉、萨巴尔·辛格、阿马尔·辛格与贾斯万特·辛格为莫卧儿藩属；' + R2N[1] + '）后，杰伊瑟尔梅尔诸拉瓦尔于奥朗则布死后（1707年；依R2 a所定之年，有争议）复自主行事，经布德·辛格与阿凯·辛格——边远诸省多失于马尔瓦尔、比卡内尔与巴哈瓦尔布尔之道德普特拉（《大英百科全书》1911年版）——及穆尔拉杰二世在其大臣萨利姆·辛格当政下之长治，至1818年12月12日与东印度公司订约止（R7 a）。',
              cert='disputed', sp='exact', ep='exact', tag=False)],
          [P(1156, 1299, 'Jaisal to Jait Singh I', '贾伊萨尔至贾伊特·辛格一世', 'From the foundation of Jaisalmer (1156): the Bhati rawals in the desert and the caravan routes, until the siege and sack by Alauddin Khalji\'s army (c. 1299).',
             '自建杰伊瑟尔梅尔（1156年）起：沙漠与商路上之巴蒂诸拉瓦尔，至阿拉丁·卡尔吉之军围攻并洗劫（约1299年）止。'),
           P(1299, 1402, 'From the Khalji sack to Kehar Singh II', '自卡尔吉洗劫至凯哈尔·辛格二世', 'From the sack of Jaisalmer (c. 1299): the fort deserted and reoccupied, Gharsi Singh and the long reign of Kehar Singh II, until the accession of Lachman Singh (1402).',
             '自杰伊瑟尔梅尔被洗劫（约1299年）起：城堡荒废与重据，加尔西·辛格及凯哈尔·辛格二世之长治，至拉赫曼·辛格即位（1402年）止。'),
           P(1402, 1497, 'Lachman Singh to Devidas', '拉赫曼·辛格至德维达斯', 'From the accession of Lachman Singh (1402): the Jain temples of the fort and the caravan trade, until the accession of Jait Singh II (1497).',
             '自拉赫曼·辛格即位（1402年）起：城堡之耆那教神庙与商队贸易，至贾伊特·辛格二世即位（1497年）止。'),
           P(1497, 1570, 'Jait Singh II to Harraj', '贾伊特·辛格二世至哈尔拉杰', 'From the accession of Jait Singh II (1497): Lunkaran\'s defence against Humayun (1541), Maldeo\'s wars and the marriage alliance with Marwar, until the submission to Akbar (1570).',
             '自贾伊特·辛格二世即位（1497年）起：伦卡兰抵御胡马雍（1541年），马尔德奥之战与马尔瓦尔之联姻，至归附阿克巴（1570年）止。'),
           P(1707, 1762, 'Budh Singh and Akhai Singh', '布德·辛格与阿凯·辛格', 'From the death of Aurangzeb (1707): Jaswant Singh, Budh Singh and Akhai Singh, the loss of the outlying provinces, until the accession of Mulraj II (1762).',
             '自奥朗则布卒（1707年）起：贾斯万特·辛格、布德·辛格与阿凯·辛格，边远诸省之丧失，至穆尔拉杰二世即位（1762年）止。'),
           P(1762, 1818, 'Reign of Mulraj II', '穆尔拉杰二世时期', 'From the accession of Mulraj II (1762): the ascendancy of the minister Salim Singh and the shrinking caravan trade, until the treaty with the Company (1818).',
             '自穆尔拉杰二世即位（1762年）起：大臣萨利姆·辛格专权，商队贸易萎缩，至与公司订约（1818年）止。')],
          reason='added (S151 C123)')
# --- Bundi (C124)
UT = TIER('A', 'the Akbarnama on Rao Surjan and the siege of Ranthambore (1569) and the Mughal and Maratha records of the 18th century.', '《阿克巴本纪》记苏尔詹王与兰塔姆博尔之围（1569年）及18世纪莫卧儿与马拉塔之记载。')
UN2 = ('the Hada rajas of Bundi acted again on their own account after Aurangzeb\'s death (1707; the year of R2 a, disputed: Budh Singh fought for Bahadur Shah I at Jajau and received the title maharao raja and a mansab of 7,000), through Budh Singh\'s quarrel with Jai Singh II, who drove him out and set up his kinsman Dalel Singh (1729–1730), Umaid Singh\'s recovery of Bundi with the help of Malhar Rao Holkar (1748), the Maratha tribute and Bishan Singh\'s help to Monson\'s retreat (1804), for which the Marathas and Pindaris ravaged the state, to the treaty of 10 February 1818 with the East India Company (R7 a).',
       '本迪之哈达诸罗阇于奥朗则布死后（1707年；依R2 a所定之年，有争议：布德·辛格于贾焦为巴哈杜尔沙一世作战，获摩诃拉奥·罗阇称号及七千曼萨布）复自主行事，经布德·辛格与贾伊·辛格二世交恶——后者逐之而立其族人达莱尔·辛格（1729—1730年）——乌麦德·辛格借马尔哈尔·拉奥·霍尔卡之助收复本迪（1748年），向马拉塔纳贡及比尚·辛格助蒙森撤退（1804年）而遭马拉塔与品达里蹂躏，至1818年2月10日与东印度公司订约止（R7 a）。')
UP2 = [P(1707, 1748, 'Budh Singh and Dalel Singh', '布德·辛格与达莱尔·辛格', 'From the death of Aurangzeb (1707): Budh Singh, maharao raja under Bahadur Shah I, his expulsion by Jai Singh II and the rule of Dalel Singh, until Umaid Singh\'s recovery of Bundi (1748).',
          '自奥朗则布卒（1707年）起：巴哈杜尔沙一世所封摩诃拉奥·罗阇布德·辛格，其为贾伊·辛格二世所逐及达莱尔·辛格之治，至乌麦德·辛格收复本迪（1748年）止。'),
       P(1748, 1818, 'Umaid Singh to Bishan Singh', '乌麦德·辛格至比尚·辛格', 'From Umaid Singh\'s recovery of Bundi with Holkar\'s help (1748): Maratha tribute, the Chitrashala paintings, Bishan Singh\'s aid to Monson (1804) and the Pindari ravages, until the treaty with the Company (1818).',
          '自乌麦德·辛格借霍尔卡之助收复本迪（1748年）起：向马拉塔纳贡，奇特拉沙拉壁画，比尚·辛格援助蒙森（1804年）及品达里蹂躏，至与公司订约（1818年）止。')]
if A5:
    BUN = ADD('BUN', 'Bundi State', '本迪土邦', 'IND', 'enwiki;zhwiki;eb1911_rajputana', 'Bundi State', 'Q4997536', ('Rao Deva', '德瓦王'),
              [SP(1707, 1818, 'enwiki;zhwiki;eb1911_rajputana',
                  'the Hada Chauhan kingdom of Bundi, counted from 1707 (S167 D5 a; R2 a), when ' + UN2[0] + ' Nominal start: c. 1342 (Rao Deva took Bundi from the Minas: EB 1911 and zhwiki; enwiki gives 1241; for two centuries the Hadas were vassals of Mewar, Surjan was set up by Udai Singh II in 1554 and held Ranthambore for him, and the rajas were Mughal mansabdars from 1569). '
                  + UT[0],
                  '本迪之哈达乔汉王国，自1707年起计（S167 D5 a；R2 a），' + UN2[1] + '名义起始：约1342年（德瓦王自米纳人手中取本迪：《大英百科全书》1911年版与中文维基；英文维基作1241年；此后两百年哈达为梅瓦尔藩属，苏尔詹1554年为乌代·辛格二世所立并为之守兰塔姆博尔，1569年起诸罗阇为莫卧儿曼萨布达尔）。'
                  + UT[1], cert='disputed', sp='exact', ep='exact')],
              UP2, reason='added (S151 C124, S167 D5 a)')
else:
    BUN = ADD('BUN', 'Bundi State', '本迪土邦', 'IND', 'enwiki;zhwiki;eb1911_rajputana', 'Bundi State', 'Q4997536', ('Rao Deva', '德瓦王'),
              [SP(1342, 1569, 'enwiki;zhwiki;eb1911_rajputana',
                  'the Hada Chauhan kingdom of Bundi, counted from c. 1342 (S167 D5 b), when Rao Deva took Bundi from the Minas (EB 1911 and zhwiki; enwiki gives 1241), through two centuries in which the Hadas were often vassals of Mewar and fought Malwa for Hadoti, to Surjan Singh, set up by Udai Singh II (1554), who surrendered Ranthambore to Akbar and became a Mughal vassal with the title rao raja (1569). '
                  + UT[0],
                  '本迪之哈达乔汉王国，自约1342年起计（S167 D5 b）：时德瓦王自米纳人手中取本迪（《大英百科全书》1911年版与中文维基；英文维基作1241年），经两百年间哈达屡为梅瓦尔藩属并与摩腊婆争夺哈多蒂，至乌代·辛格二世所立之苏尔詹·辛格（1554年）以兰塔姆博尔降阿克巴，成为莫卧儿藩属并获拉奥·罗阇称号（1569年）止。'
                  + UT[1], cert='disputed', sp='circa', ep='exact'),
               SP(1707, 1818, 'enwiki;zhwiki;eb1911_rajputana',
                  'After a dependency gap (1569–1707: Surjan, Bhoj Singh, Ratan Singh, who lost Kota to his son by Shah Jahan\'s grant (1631), Chattar Sal, killed at Samugarh (1658), Bhao Singh, Anirudh Singh and Budh Singh as Mughal vassals; ' + R2N[0] + '), ' + UN2[0],
                  '经依附中断（1569—1707年：苏尔詹、博杰·辛格、因沙贾汗之赐而失科塔于其子之拉坦·辛格（1631年）、殁于萨穆加尔之查塔尔·萨尔（1658年）、巴奥·辛格、阿尼鲁德·辛格与布德·辛格为莫卧儿藩属；' + R2N[1] + '）后，' + UN2[1],
                  cert='disputed', sp='exact', ep='exact', tag=False)],
              [P(1342, 1554, 'Hada chiefs of Bundi', '本迪哈达首领', 'Long phase: no datable turning point is recorded between Rao Deva\'s capture of Bundi (c. 1342) and Surjan\'s accession; the Hadas between Mewar and Malwa.',
                 '长阶段：德瓦王取本迪（约1342年）至苏尔詹即位间无可定年之转折；哈达周旋于梅瓦尔与摩腊婆之间。'),
               P(1554, 1569, 'Reign of Surjan Singh', '苏尔詹·辛格时期', 'From the accession of Surjan Singh with Mewar\'s support (1554): the recovery of lost parganas and the defence of Ranthambore, until its surrender to Akbar (1569).',
                 '自苏尔詹·辛格得梅瓦尔支持即位（1554年）起：收复失地，守兰塔姆博尔，至其降阿克巴（1569年）止。')] + UP2,
              reason='added (S151 C124, S167 D5 b)')
KOT = ALW = None
if A6:
    KT = TIER('A', 'the Mughal grant of Kota to Madho Singh (1631) and the Mughal and Maratha records of the 18th century.', '莫卧儿以科塔赐马多·辛格（1631年）及18世纪莫卧儿与马拉塔之记载。')
    KOT = ADD('KOT', 'Kota State', '科塔土邦', 'IND', 'enwiki;zhwiki;eb1911_rajputana', 'Kota State', 'Q1785349', ('Madho Singh', '马多·辛格'),
              [SP(1707, 1817, 'enwiki;zhwiki;eb1911_rajputana',
                  'the Hada Chauhan kingdom of Kota on the Chambal, counted from 1707 (S167 D6 a; R2 a, the default year, disputed), when Bhim Singh came to the throne (18 June 1707; zhwiki dates a union of Kota and Bundi to 1707–1713, which enwiki and EB 1911 do not record: not entered), through his death fighting the Nizam at Burhanpur (1720), Durjan Sal and the Maratha tribute, the victory over Jaipur at Bhatwara (1761) and the regency of Zalim Singh Jhala for Umaid Singh (from 1771), to the treaty of 26 December 1817 with the East India Company (R7 a). Nominal start: 1631 (Shah Jahan made Kota a separate watan jagir for Madho Singh, a younger son of the raja of Bundi; R2 a). '
                  + KT[0],
                  '昌巴尔河畔科塔之哈达乔汉王国，自1707年起计（S167 D6 a；R2 a默认年，有争议）：时比姆·辛格即位（1707年6月18日；中文维基称1707—1713年科塔与本迪合一，英文维基与《大英百科全书》1911年版未载：不录），经其于布尔汉布尔与尼扎姆交战而死（1720年），杜尔詹·萨尔与向马拉塔纳贡，于巴特瓦拉胜斋浦尔（1761年）及扎利姆·辛格·贾拉为乌麦德·辛格摄政（1771年起），至1817年12月26日与东印度公司订约止（R7 a）。名义起始：1631年（沙贾汗以科塔为本迪罗阇幼子马多·辛格之单独世袭封地；R2 a）。'
                  + KT[1], cert='disputed', sp='exact', ep='exact')],
              [P(1707, 1771, 'Bhim Singh to Guman Singh', '比姆·辛格至古曼·辛格', 'From the accession of Bhim Singh (1707): his death fighting the Nizam (1720), Durjan Sal and the Maratha tribute, the victory over Jaipur at Bhatwara (1761), until the accession of Umaid Singh under Zalim Singh\'s regency (1771).',
                 '自比姆·辛格即位（1707年）起：其与尼扎姆交战而死（1720年），杜尔詹·萨尔与向马拉塔纳贡，于巴特瓦拉胜斋浦尔（1761年），至乌麦德·辛格在扎利姆·辛格摄政下即位（1771年）止。'),
               P(1771, 1817, 'Regency of Zalim Singh', '扎利姆·辛格摄政', 'From the accession of Umaid Singh (1771): the regent Zalim Singh Jhala\'s revenue reforms and army, Kota as a refuge amid the Maratha and Pindari wars, until the treaty with the Company (1817).',
                 '自乌麦德·辛格即位（1771年）起：摄政扎利姆·辛格·贾拉之田赋改革与军队，科塔于马拉塔与品达里战乱中为避难之所，至与公司订约（1817年）止。')],
              reason='added (S151 C125 test, S167 D6 a)')
if A7:
    LT_ = TIER('A', 'the Mughal grant of the Mahi Maratib to Pratap Singh and the Company\'s treaty with Bakhtawar Singh (1803).', '莫卧儿授普拉塔普·辛格鱼旗之荣及公司与巴赫塔瓦尔·辛格之条约（1803年）。')
    ALW = ADD('ALW', 'Alwar State', '阿尔瓦尔土邦', 'IND', 'enwiki;eb1911_rajputana', 'State of Alwar', 'Q1553143', ('Pratap Singh Naruka', '普拉塔普·辛格·纳鲁卡'),
              [SP(1775, 1811, 'enwiki;eb1911_rajputana',
                  'the Naruka Kachhwaha state of Alwar, counted from 1775 (S167 D7 a), when Pratap Singh Naruka, a Jaipur noble who had built Rajgarh, took the fort of Alwar from Bharatpur\'s garrison, received the Mahi Maratib from the emperor and renounced his allegiance to Jaipur (a vassal breaking away by his own action: V1 not failed), through Bakhtawar Singh, who fought with Lake at Laswari and signed a treaty of offensive and defensive alliance with the Company (1803; foreign relations not ceded), to the engagement of 1811, made after his armed intervention in Jaipur, which prohibited political intercourse with other states without British consent (R7 a: I2 T1). Nominal end: 1815 (Bakhtawar Singh\'s death). '
                  + LT_[0],
                  '阿尔瓦尔之纳鲁卡卡奇瓦哈邦，自1775年起计（S167 D7 a）：时曾筑拉杰加尔之斋浦尔贵族普拉塔普·辛格·纳鲁卡自珀勒德布尔守军手中取阿尔瓦尔堡，获皇帝授鱼旗之荣，并弃其对斋浦尔之效忠（藩属以自身行动脱离：不违V1），经随莱克战于拉斯瓦里并与公司订立攻守同盟条约之巴赫塔瓦尔·辛格（1803年；未让渡对外关系），至其武力干预斋浦尔后所订、禁止未经英国同意与他邦往来之1811年约定止（R7 a：I2 T1）。名义终止：1815年（巴赫塔瓦尔·辛格卒）。'
                  + LT_[1], cert='disputed', sp='exact', ep='exact')],
              [P(1775, 1791, 'Reign of Pratap Singh', '普拉塔普·辛格时期', 'From the seizure of Alwar (1775): Pratap Singh\'s forts and conquests from Jaipur and Bharatpur, his dealings with Mirza Najaf Khan, until his death (1791).',
                 '自取阿尔瓦尔（1775年）起：普拉塔普·辛格之诸堡与自斋浦尔、珀勒德布尔之征服，与米尔扎·纳贾夫汗之往来，至其卒（1791年）止。'),
               P(1791, 1811, 'Bakhtawar Singh', '巴赫塔瓦尔·辛格', 'From the accession of Bakhtawar Singh (1791): the alliance with the Company and the battle of Laswari (1803), the intervention in Jaipur, until the engagement of 1811.',
                 '自巴赫塔瓦尔·辛格即位（1791年）起：与公司结盟及拉斯瓦里之战（1803年），干预斋浦尔，至1811年约定止。')],
              reason='added (S151 C126 test, S167 D7 a)')
ADD_IDS = [v for v in ADDS.values() if v]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
T_STD = g('C', 'Standard Rajput arms, cavalry and hill forts.', '拉其普特通行之兵器、骑兵与山堡。')
AGR = g('C', 'Agrarian and pastoral revenue of a dry country.', '干旱地区之农牧税收。')
KG = g('C', 'Kings ruling through clan nobles holding fiefs.', '国王依靠领有封地之氏族贵族统治。')
SC = g('C', 'Ordinary for the time: recurrent famine, rigid strata.', '同时代一般水平：时有饥荒，阶层固化。')
POPN = ('Population: estimate from an assumed density over the stored area (order of magnitude; disputed).', '人口：按所存面积与假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, pn=POPN):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + pn[0], '面积：' + nzh + '（推算；数量级）。' + pn[1])
def JE(a, y, nen, nzh, p):
    return (a, y, 'derived', EBS, 'probable', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (EB 1911 figure for the state in 1901, converted; the territory of the phase was about the same). ' + POPN[0],
            '面积：' + nzh + '（《大英百科全书》1911年版所载1901年本邦面积换算；本阶段疆域大致相同）。' + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
LONG = ('Long phase: ', '长阶段：')
# --- Mewar
MS = []
if not A1:
    MS.append(X3(728, 943, 'Bappa Rawal to Khommana III', '巴帕·拉瓦尔至科曼纳三世', LONG[0] + 'no datable turning point is recorded between Bappa Rawal\'s capture of Chittor (c. 728) and Bharttripatta II. The Guhilas at Nagda in the Pratihara orbit and the wars against the Arabs.',
                 LONG[1] + '巴帕·拉瓦尔取奇托尔（约728年）至巴尔特里帕塔二世间无可定年之转折。普拉蒂哈拉势力范围内纳格达之古希拉及抗阿拉伯诸战。',
                 J(20, 800, 'Nagda, Chittor and the hills of Medapata', '梅达帕塔之纳格达、奇托尔与山地', 0.55),
                 CC(AGR, g('C', 'Joined the Pratiharas against the Arab raids.', '联合普拉蒂哈拉抗阿拉伯袭扰。'), ORD, T_STD, KG, SC)))
MS += [
    X3(943, 993, 'Bharttripatta II to Ambaprasada', '巴尔特里帕塔二世至安巴普拉萨达', 'From Bharttripatta II\'s imperial title (943 inscription): Allata\'s war with the Pratiharas, the capital at Ahar and Munja\'s sack of it, until Ambaprasada fell against the Chahamana Vakpati II (c. 993).',
       '自巴尔特里帕塔二世称帝号（943年铭文）起：阿拉塔与普拉蒂哈拉之战，都阿哈尔及其为蒙贾所劫，至安巴普拉萨达败死于乔汉之瓦克帕蒂二世（约993年）止。',
       J(26, 960, 'Medapata from Nagda and Ahar', '以纳格达与阿哈尔为中心之梅达帕塔', 0.7),
       CC(AGR, g('B', 'Allata killed a Devapala, perhaps the Pratihara king.', '阿拉塔杀一德瓦帕拉，或即普拉蒂哈拉王。'), g('B', 'Naravahana hosted debates of Buddhists, Jains and Shaivas.', '纳拉瓦哈纳主持佛教、耆那教与湿婆派之辩论。'), T_STD, KG, SC)),
    X3(993, 1108, 'Between the Paramaras and the Chahamanas', '帕拉马拉与乔汉之间', 'From the death of Ambaprasada (c. 993): the Paramara hold on eastern Mewar and Chittor under Munja and Bhoja, the short-lived kings of the senior line, until the accession of Vijayasimha (c. 1108).',
       '自安巴普拉萨达卒（约993年）起：蒙贾与博贾时帕拉马拉控制梅瓦尔东部与奇托尔，长支诸王享国短促，至维贾亚辛哈即位（约1108年）止。',
       J(18.5, 1050, 'western Mewar without Chittor', '不含奇托尔之梅瓦尔西部', 0.5),
       CC(AGR, g('D', 'Defeated by Munja and the Chahamanas; Chittor lost.', '败于蒙贾与乔汉；失奇托尔。'), ORD, T_STD, KG, SC)),
    X3(1108, 1213, 'Vijayasimha to Padmasimha', '维贾亚辛哈至帕德玛辛哈', 'From Vijayasimha (c. 1108): marriage alliances with the Paramaras and Kalachuris, the division into the Rawal and Rana branches, Chaulukya Chittor (1151) and Kirtipala\'s occupation (c. 1171–1182), until Jaitrasimha (c. 1213).',
       '自维贾亚辛哈（约1108年）起：与帕拉马拉及迦拉丘里联姻，分为拉瓦尔与拉那两支，遮娄其据奇托尔（1151年）及基尔蒂帕拉之占领（约1171—1182年），至贾伊特拉辛哈（约1213年）止。',
       J(22.5, 1160, 'Mewar under Chaulukya pressure', '遮娄其压力下之梅瓦尔', 0.6),
       CC(AGR, g('C', 'Samantasimha defeated Ajayapala but lost Mewar to Kirtipala.', '萨曼塔辛哈败阿贾亚帕拉，然失梅瓦尔于基尔蒂帕拉。'), ORD, T_STD, g('D', 'The house divided; kings ousted and restored by appeasing Gujarat.', '家族分裂；诸王被逐，复以讨好古吉拉特而复位。'), SC)),
    X3(1213, 1303, 'Jaitrasimha to Ratnasimha', '贾伊特拉辛哈至拉特纳辛哈', 'From Jaitrasimha (c. 1213): wars with Iltutmish, the Chaulukyas and the Vaghelas, Chittor the capital, Samarasimha\'s tribute to Alauddin Khalji, until the fall of Chittor (1303).',
       '自贾伊特拉辛哈（约1213年）起：与伊勒图特米什、遮娄其及瓦盖拉交战，以奇托尔为都，萨马拉辛哈向阿拉丁·卡尔吉纳贡，至奇托尔陷落（1303年）止。',
       J(31, 1260, 'Mewar from Chittor with Abu for a time', '以奇托尔为中心之梅瓦尔，一度兼阿布', 0.85),
       CC(AGR, g('B', 'Jaitrasimha fought Iltutmish, the Chaulukyas and Naddula.', '贾伊特拉辛哈与伊勒图特米什、遮娄其及纳杜拉交战。'), g('B', 'Temple building and the Chittor and Abu prashastis.', '营建神庙及奇托尔与阿布颂铭。'), T_STD, KG, SC)),
    X3(1326, 1433, 'Hammir to Mokal', '哈米尔至莫卡尔', 'From Hammir Singh\'s recapture of Chittor (1326): Kshetra Singh\'s conquests of Ajmer and Hadoti, Lakha\'s rebuilding and the Jawar mines, Mokal\'s wars, until his murder and the accession of Kumbha (1433).',
       '自哈米尔·辛格收复奇托尔（1326年）起：克谢特拉·辛格征服阿杰梅尔与哈多蒂，拉卡重建及贾瓦尔矿，莫卡尔诸战，至其遇刺而孔巴即位（1433年）止。',
       J(42, 1400, 'Mewar with Ajmer, Mandalgarh and Hadoti', '梅瓦尔兼阿杰梅尔、曼达尔加尔与哈多蒂', 1.3),
       CC(g('B', 'Silver and zinc mines at Jawar worked again under Lakha.', '拉卡时重开贾瓦尔银锌矿。'), g('B', 'Retook Chittor and won Ajmer, Hadoti and Mandalgarh.', '收复奇托尔，取阿杰梅尔、哈多蒂与曼达尔加尔。'), ORD, T_STD, KG, SC)),
    X3(1433, 1508, 'Kumbha to Raimal', '孔巴至雷马尔', 'From the accession of Kumbha (1433): the victories over Malwa and Gujarat, the Vijay Stambha and the forts of Kumbhalgarh, Kumbha\'s murder (1468) and Raimal\'s restoration of order, until the accession of Rana Sanga (1508).',
       '自孔巴即位（1433年）起：胜摩腊婆与古吉拉特，胜利塔与昆巴尔加尔诸堡，孔巴遇刺（1468年）及雷马尔恢复秩序，至拉那·桑伽即位（1508年）止。',
       J(60, 1450, 'Mewar with Ajmer, Abu, Mandalgarh and the conquests from Malwa', '梅瓦尔兼阿杰梅尔、阿布、曼达尔加尔及自摩腊婆所得之地', 2.2),
       CC(g('B', 'Jawar mines and trade between Gujarat and Hindustan.', '贾瓦尔矿及古吉拉特与印度斯坦间之贸易。'), g('B', 'Kumbha defeated and captured Mahmud Khalji of Malwa.', '孔巴击败并俘获摩腊婆之马哈茂德·卡尔吉。'),
          g('A', 'Kumbha\'s Vijay Stambha, Ranakpur temple and music treatises shaped Rajput culture.', '孔巴之胜利塔、拉纳克布尔神庙与音乐论著影响拉其普特文化。'), g('B', 'Kumbhalgarh and some 32 forts built or rebuilt.', '修建或重建昆巴尔加尔等约32座要塞。'), g('B', 'Strong kings bound vassal states to Mewar.', '强君使诸藩属附于梅瓦尔。'), SC)),
    X3(1508, 1540, 'Rana Sanga and his sons', '拉那·桑伽及其诸子', 'From the accession of Rana Sanga (1508): his victories over Malwa (Gagron), Gujarat and Ibrahim Lodi (Khatoli), the defeat by Babur at Khanwa (1527), the sack of Chittor by Bahadur Shah (1535) and Banvir\'s usurpation, until Udai Singh II took the throne (1540).',
       '自拉那·桑伽即位（1508年）起：胜摩腊婆（加格隆）、古吉拉特与易卜拉欣·洛迪（卡托利），于坎瓦败于巴布尔（1527年），巴哈杜尔沙洗劫奇托尔（1535年）及班维尔篡位，至乌代·辛格二世夺回王位（1540年）止。',
       J(90, 1522, 'Mewar with its vassals from Malwa to Bayana at Sanga\'s height', '桑伽极盛时自摩腊婆至巴亚纳之梅瓦尔及其藩属', 3.6),
       CC(g('B', 'Revenue of a wide realm and plunder of Ahmedabad (1520).', '广大疆域之岁入及劫掠艾哈迈达巴德（1520年）。'),
          g('A', 'Sanga beat Malwa, Gujarat and the Lodis; Khanwa and Chittor\'s sack count against.', '桑伽胜摩腊婆、古吉拉特与洛迪；坎瓦之败与奇托尔被劫为减分项。'), g('B', 'Patron of Rajput bards and temples.', '护持拉其普特游吟诗人与神庙。'), T_STD,
          g('C', 'Strong under Sanga; regicide and usurpation after him.', '桑伽时强盛；其后弑君与篡位。'), SC)),
    X3(1540, 1615, 'Udai Singh II to Amar Singh I', '乌代·辛格二世至阿马尔·辛格一世', 'From the accession of Udai Singh II (1540): the new capital at Udaipur, Akbar\'s siege of Chittor (1568), Maharana Pratap\'s war after Haldighati (1576) and Amar Singh\'s resistance, until the treaty with the Mughals (1615).',
       '自乌代·辛格二世即位（1540年）起：新都乌代布尔，阿克巴围奇托尔（1568年），哈尔迪加蒂（1576年）后普拉塔普大君之战及阿马尔·辛格之抵抗，至与莫卧儿订约（1615年）止。',
       J(37, 1580, 'the hills of Mewar without Chittor and Mandalgarh', '不含奇托尔与曼达尔加尔之梅瓦尔山地', 1.4),
       CC(g('C', 'War economy; Pratap forbade sowing in the plains.', '战时经济；普拉塔普禁止平原耕种。'), g('B', 'Resisted the Mughal armies for half a century in the hills.', '于山地抵御莫卧儿军达半世纪。'), g('B', 'Udaipur founded; the Pratap legend.', '建乌代布尔；普拉塔普传说。'), T_STD, KG,
          g('D', 'Massacre at Chittor (1568) and scorched earth.', '奇托尔屠城（1568年）与焦土。'))),
    X3(1708, 1734, 'Amar Singh II and Sangram Singh II', '阿马尔·辛格二世与桑格拉姆·辛格二世', 'From the Rajput alliance of 1708: Amar Singh II\'s and Sangram Singh II\'s recovery of Pur and Mandal, the victory at Bandanwara (1711) and the first Maratha raids, until the accession of Jagat Singh II (1734).',
       '自1708年拉其普特同盟起：阿马尔·辛格二世与桑格拉姆·辛格二世收复普尔与曼达尔，班丹瓦拉之胜（1711年）及马拉塔初次袭扰，至贾伽特·辛格二世即位（1734年）止。',
       J(34.5, 1720, 'Mewar with Pur and Mandal', '梅瓦尔兼普尔与曼达尔', 1.5),
       CC(AGR, g('C', 'Won at Bandanwara (1711); drove off the first Maratha raids.', '胜于班丹瓦拉（1711年）；击退马拉塔初次袭扰。'), g('B', 'The Udaipur school of painting.', '乌代布尔画派。'), T_STD, KG, SC)),
    X3(1734, 1818, 'Maratha tribute', '马拉塔纳贡', 'From the accession of Jagat Singh II and the Hurda conference (1734): chauth to the Marathas, the feuds of the nobles, Scindia\'s and Holkar\'s exactions and the Pindari raids, until the treaty with the Company (1818).',
       '自贾伽特·辛格二世即位与胡尔达会议（1734年）起：向马拉塔缴四一税，贵族纷争，辛迪亚与霍尔卡之勒索及品达里袭掠，至与公司订约（1818年）止。',
       JE(32.9, 1790, 'Udaipur, 12,691 square miles', '乌代布尔，12,691平方英里', 1.2),
       CC(g('D', 'Revenue drained by Maratha chauth and tribute.', '岁入为马拉塔四一税与贡赋所耗。'), g('D', 'Could not defend Mewar against Scindia, Holkar or the Pindaris.', '无力保卫梅瓦尔抵御辛迪亚、霍尔卡或品达里。'), g('B', 'Mewar court painting flourished.', '梅瓦尔宫廷绘画兴盛。'), T_STD,
          g('D', 'Feuds of the Chundawat and Shaktawat nobles.', '琼达瓦特与沙克塔瓦特贵族纷争。'), g('D', 'Pindari raids and famine.', '品达里袭掠与饥荒。')))]
SPEC[MEW] = MS
# --- Amber
AS2 = [
    X3(1708, 1743, 'Sawai Jai Singh II', '萨瓦伊·贾伊·辛格二世', 'From Jai Singh II\'s restoration at Amber (1708): his governorships of Malwa and Agra, the observatories, the foundation of Jaipur (1727) and the defeat by the Marathas at Mandsaur (1732), until his death (1743).',
       '自贾伊·辛格二世复位于阿梅尔（1708年）起：其任摩腊婆与阿格拉总督，建天文台，建斋浦尔（1727年）及于曼德索尔败于马拉塔（1732年），至其卒（1743年）止。',
       J(44, 1730, 'Dhundhar with Shekhawati and the lands added by Jai Singh II', '敦达尔兼谢卡瓦蒂及贾伊·辛格二世所增之地', 2.4),
       CC(g('B', 'Jaipur\'s planned markets and bankers drew trade.', '斋浦尔规划之市场与银行家吸引贸易。'), g('B', 'Recovered Amber and Sambhar; beaten by the Marathas at Mandsaur (1732).', '收复阿梅尔与桑巴尔；于曼德索尔败于马拉塔（1732年）。'),
          g('A', 'The Jantar Mantar observatories and the planned city of Jaipur.', '简塔·曼塔天文台与规划之城斋浦尔。'), g('B', 'Masonry astronomical instruments of unusual precision.', '精度罕见之砖石天文仪器。'), g('B', 'A capable king and imperial governor.', '干练之君主与帝国总督。'), SC)),
    X3(1743, 1768, 'Ishwari Singh and Madho Singh I', '伊什瓦里·辛格与马多·辛格一世', 'From the death of Jai Singh II (1743): the war of succession with Maratha and Mewar intervention, Ishwari Singh\'s suicide (1750), Madho Singh I and the defeat at Bhatwara (1761), until his death (1768).',
       '自贾伊·辛格二世卒（1743年）起：继承战争及马拉塔与梅瓦尔之干预，伊什瓦里·辛格自尽（1750年），马多·辛格一世及巴特瓦拉之败（1761年），至其卒（1768年）止。',
       J(42, 1755, 'Dhundhar after the cessions to Madho Singh', '割地予马多·辛格后之敦达尔', 2.35),
       CC(g('C', 'Trade of Jaipur, drained by Maratha ransoms.', '斋浦尔之贸易，为马拉塔赎金所耗。'), g('C', 'Won at Bagru; lost at Rajmahal and Bhatwara.', '胜于巴格鲁；败于拉杰马哈尔与巴特瓦拉。'), g('B', 'Jaipur painting and the Isarlat tower.', '斋浦尔绘画与伊萨尔拉特塔。'), T_STD,
          g('D', 'Fratricidal war; a king driven to suicide.', '兄弟相残之战；国王被迫自尽。'), g('D', 'Maratha raids and exactions.', '马拉塔袭扰与勒索。'))),
    X3(1768, 1818, 'Prithvi Singh II to Jagat Singh II', '普里特维·辛格二世至贾伽特·辛格二世', 'From the accession of Prithvi Singh II (1768): minors and regents, the loss of land to Alwar and Bharatpur, the wars with Mahadji Scindia (Lalsot 1787) and the Pindaris, until the treaty with the Company (1818).',
       '自普里特维·辛格二世即位（1768年）起：幼主与摄政，失地于阿尔瓦尔与珀勒德布尔，与马哈德吉·辛迪亚（1787年拉尔索特）及品达里之战，至与公司订约（1818年）止。',
       JE(40.3, 1800, 'Jaipur, 15,579 square miles', '斋浦尔，15,579平方英里', 2.3),
       CC(g('D', 'Impoverished by Maratha exactions (EB 1911).', '为马拉塔勒索所困（《大英百科全书》1911年版）。'), g('C', 'Held Scindia at Lalsot (1787); lost at Patan (1790).', '于拉尔索特挡住辛迪亚（1787年）；败于帕坦（1790年）。'), g('B', 'Pratap Singh\'s Hawa Mahal and court poets.', '普拉塔普·辛格之风之宫与宫廷诗人。'), T_STD,
          g('D', 'Minors, regents and internal broils (EB 1911).', '幼主、摄政与内乱（《大英百科全书》1911年版）。'), g('D', 'Pindari raids under Amir Khan.', '阿米尔汗之品达里袭掠。')))]
if A2:
    SPEC[AMB] = [
        X3(1503, 1527, 'Reign of Prithviraj Singh I', '普里特维拉杰·辛格一世时期', 'From the accession of Prithviraj Singh I (1503): the alliance with Rana Sanga and the battles against Malwa, Gujarat and the Lodis, until Khanwa and his death (1527).',
           '自普里特维拉杰·辛格一世即位（1503年）起：与拉那·桑伽结盟，与摩腊婆、古吉拉特及洛迪交战，至坎瓦之战与其卒（1527年）止。',
           J(12, 1515, 'Dhundhar around Amber', '阿梅尔周围之敦达尔', 0.75),
           CC(AGR, g('C', 'Fought beside Sanga, including at Khanwa.', '随桑伽作战，包括坎瓦之战。'), g('C', 'Vaishnava piety; the Narasimha temple at Amber.', '毗湿奴信仰；阿梅尔之那罗希摩神庙。'), T_STD, KG, SC)),
        X3(1527, 1562, 'Puranmal to Bharmal', '普兰马尔至巴尔马尔', 'From the death of Prithviraj (1527): Puranmal with Humayun\'s help, Bhim Singh and Ratan Singh under Sur suzerainty, Askaran\'s usurpation and Bharmal\'s hostages to the governor of Mewat, until the submission to Akbar (1562).',
           '自普里特维拉杰卒（1527年）起：得胡马雍之助之普兰马尔，苏尔宗主下之比姆·辛格与拉坦·辛格，阿斯卡兰篡位及巴尔马尔向梅瓦特总督交出人质，至归附阿克巴（1562年）止。',
           J(13, 1545, 'Dhundhar with Sanganer', '敦达尔兼桑加内尔', 0.8),
           CC(AGR, g('D', 'Paid tribute to the Sur and gave hostages (1558).', '向苏尔纳贡并交出人质（1558年）。'), ORD, T_STD, g('D', 'Poisonings and usurpations among Prithviraj\'s sons.', '普里特维拉杰诸子间之毒杀与篡位。'), SC))] + AS2
else:
    SPEC[AMB] = AS2
# --- Marwar
WS = []
if not A3:
    WS.append(X3(1243, 1395, 'Rathore chiefs of Pali and Kher', '帕利与凯德之拉索尔首领', LONG[0] + '152 years with no datable turning point before Chunda took Mandore. From Rao Siha\'s settlement at Pali (1243): his successors at Kher and Mahewa fighting their neighbours and the sultans, until Rao Chunda took Mandore (1395).',
                 LONG[1] + '152年，春达取曼多尔前无可定年之转折。自悉哈王定居帕利（1243年）起：其于凯德与马赫瓦之继承者与邻邦及诸苏丹交战，至春达王取曼多尔（1395年）止。',
                 J(8, 1320, 'Pali, Kher and Mahewa', '帕利、凯德与马赫瓦', 0.15),
                 CC(AGR, g('C', 'Nine of fifteen chiefs fell in battle.', '十五首领中九人战死。'), ORD, T_STD, KG, SC)))
WS += [
    X3(1395, 1438, 'Chunda to Ranmal', '春达至兰马尔', 'From Rao Chunda\'s capture of Mandore (1395): his conquests of Nagaur, Sambhar and Ajmer and death defending Nagaur (1428), Ranmal\'s role at the court of Mewar, until his murder (1438).',
       '自春达王取曼多尔（1395年）起：其征服纳高尔、桑巴尔与阿杰梅尔，守纳高尔而死（1428年），兰马尔于梅瓦尔宫廷之作用，至其遇刺（1438年）止。',
       J(24, 1420, 'Mandore with Nagaur for a time', '曼多尔，一度兼纳高尔', 0.5),
       CC(AGR, g('B', 'Chunda took Nagaur, Sambhar and Ajmer.', '春达取纳高尔、桑巴尔与阿杰梅尔。'), ORD, T_STD, KG, SC)),
    X3(1438, 1532, 'Jodha to Ganga', '乔达至甘加', 'From the murder of Ranmal (1438): Jodha\'s recovery of Mandore (1453), the foundation of Jodhpur and Mehrangarh (1459), Satal, Suja and the alliance of Rao Ganga with Rana Sanga, until Ganga\'s death (1532).',
       '自兰马尔遇刺（1438年）起：乔达收复曼多尔（1453年），建焦特布尔与梅兰加尔堡（1459年），萨塔尔、苏贾及甘加王与拉那·桑伽结盟，至甘加卒（1532年）止。',
       J(55, 1490, 'Marwar from Jodhpur', '以焦特布尔为中心之马尔瓦尔', 1.0),
       CC(g('B', 'Jodhpur grew on the caravan routes; Marwari traders.', '焦特布尔因商路兴起；马尔瓦尔商人。'), g('B', 'Jodha recovered Mandore and won Marwar back from Mewar.', '乔达收复曼多尔，自梅瓦尔夺回马尔瓦尔。'), g('B', 'Mehrangarh fort and the city of Jodhpur.', '梅兰加尔堡与焦特布尔城。'), T_STD, KG, SC)),
    X3(1532, 1562, 'Reign of Maldeo', '马尔德奥时期', 'From the accession of Maldeo (1532): the conquests of Ajmer, Nagaur, Jalor and Bikaner, the defeat by Sher Shah at Sammel (1544) and the recovery of Jodhpur, Merta taken from Mewar (1557), until his death (1562).',
       '自马尔德奥即位（1532年）起：征服阿杰梅尔、纳高尔、贾洛尔与比卡内尔，于萨梅尔败于舍尔沙（1544年）及收复焦特布尔，自梅瓦尔取梅尔塔（1557年），至其卒（1562年）止。',
       J(115, 1542, 'western Rajputana under Maldeo with Bikaner, Jalor, Nagaur and Ajmer', '马尔德奥治下之拉其普塔纳西部，兼比卡内尔、贾洛尔、纳高尔与阿杰梅尔', 1.8),
       CC(g('B', 'Revenue of a wide realm on the caravan routes.', '商路上广大疆域之岁入。'), g('B', 'Ferishta\'s "most potent prince of Hindustan"; lost at Sammel (1544).', '费里什塔称“印度斯坦最强之君”；败于萨梅尔（1544年）。'), ORD, T_STD,
          g('B', 'Maldeo ruled a large realm through his nobles.', '马尔德奥依贵族统治广大疆域。'), SC)),
    X3(1562, 1581, 'Reign of Chandrasen', '昌德拉森时期', 'From the accession of Chandrasen (1562): the war with his brothers, Akbar\'s occupation of Jodhpur (1565), the resistance from Bhadrajun and in the hills, until his death and the Mughal annexation (1581).',
       '自昌德拉森即位（1562年）起：与诸兄弟之战，阿克巴占焦特布尔（1565年），自巴德拉琼与山区抵抗，至其卒而莫卧儿兼并（1581年）止。',
       J(30, 1570, 'the hills of Marwar held by Chandrasen', '昌德拉森所据之马尔瓦尔山地', 0.55),
       CC(g('D', 'Revenue of the core lost to the Mughals.', '核心地区岁入失于莫卧儿。'), g('C', 'Guerrilla resistance to Akbar for two decades.', '对阿克巴进行二十年游击抵抗。'), ORD, T_STD, g('D', 'A king without a capital after 1576.', '1576年后国王无都城。'), g('D', 'War and dislocation in Marwar.', '马尔瓦尔战乱流离。')))]
if not A4:
    WS.append(X3(1679, 1707, 'The Rathore war', '拉索尔战争', 'From Ajit Singh\'s crowning by the loyalists (1679): the Rathore war under Durgadas against the Mughal occupation, Prince Akbar\'s revolt (1681) and the guerrilla war in the countryside, until the capture of Jodhpur (1707).',
                 '自忠臣立阿吉特·辛格（1679年）起：杜尔加达斯所领反莫卧儿占领之拉索尔战争，阿克巴王子之叛（1681年）及乡野游击战，至取焦特布尔（1707年）止。',
                 J(40, 1690, 'the parts of Marwar held by the Rathore loyalists', '拉索尔忠臣所据之马尔瓦尔部分地区', 0.7),
                 CC(g('D', 'War economy of plunder and chauth.', '以劫掠与四一税为生之战时经济。'), g('B', 'Held out against the empire for 28 years.', '抗衡帝国28年。'), ORD, T_STD, g('D', 'A hidden infant king and a war council.', '隐匿之幼主与军事会议。'), g('D', 'Occupation, war and temple destruction.', '占领、战争与神庙被毁。'))))
WS += [
    X3(1707, 1724, 'Reign of Ajit Singh', '阿吉特·辛格时期', 'From the capture of Jodhpur (1707): the Rajput alliance of 1708, Ajit Singh as kingmaker at Delhi and governor of Gujarat, until his murder by his son (1724).',
       '自取焦特布尔（1707年）起：1708年拉其普特同盟，阿吉特·辛格于德里废立皇帝并任古吉拉特总督，至其为其子所弑（1724年）止。',
       J(88, 1715, 'Marwar with Ajmer at times', '马尔瓦尔，时兼阿杰梅尔', 1.5),
       CC(AGR, g('B', 'Retook Jodhpur and Sambhar; deposed Farrukhsiyar (1719).', '收复焦特布尔与桑巴尔；废法鲁赫·西亚尔（1719年）。'), ORD, T_STD, KG, SC)),
    X3(1724, 1752, 'Abhai Singh and Bakht Singh', '阿拜·辛格与巴赫特·辛格', 'From the accession of Abhai Singh (1724): his governorship of Gujarat, the war with Jaipur at Gangwana (1741), the succession war of Ram Singh and Bakht Singh, until Bakht Singh\'s death (1752).',
       '自阿拜·辛格即位（1724年）起：其任古吉拉特总督，与斋浦尔之甘格瓦纳之战（1741年），拉姆·辛格与巴赫特·辛格之继承战争，至巴赫特·辛格卒（1752年）止。',
       J(89, 1735, 'Marwar with the Gujarat governorship\'s lands not counted', '马尔瓦尔（不计古吉拉特总督辖地）', 1.6),
       CC(AGR, g('B', 'Took Gujarat from Sarbuland Khan; bloody draw at Gangwana.', '自萨尔布兰德汗手中取古吉拉特；甘格瓦纳血战不分胜负。'), g('B', 'Jodhpur court painting.', '焦特布尔宫廷绘画。'), T_STD,
          g('D', 'Patricide and a war of succession.', '弑父与继承战争。'), SC)),
    X3(1752, 1793, 'Vijay Singh and Ram Singh', '维贾伊·辛格与拉姆·辛格', 'From the death of Bakht Singh (1752): the wars of Vijay Singh and Ram Singh with Maratha intervention, the partition imposed by the Scindias, the defeat at Merta (1790) and the tribute to Scindia, until Vijay Singh\'s death (1793).',
       '自巴赫特·辛格卒（1752年）起：维贾伊·辛格与拉姆·辛格之战及马拉塔干预，辛迪亚强加之分割，梅尔塔之败（1790年）及向辛迪亚纳贡，至维贾伊·辛格卒（1793年）止。',
       J(86, 1775, 'Marwar less the lands ceded to the Marathas', '割予马拉塔后之马尔瓦尔', 1.45),
       CC(g('D', 'Revenue halved by Maratha tribute (enwiki).', '岁入因马拉塔贡赋减半（英文维基）。'), g('D', 'Routed by de Boigne\'s brigades at Merta (1790).', '于梅尔塔为德博瓦涅之旅团击溃（1790年）。'), g('B', 'Jodhpur painting under Vijay Singh.', '维贾伊·辛格时之焦特布尔绘画。'), T_STD,
          g('D', 'Rival kings and Maratha-imposed partition.', '敌对国王与马拉塔强加之分割。'), g('D', 'Maratha exactions and famine.', '马拉塔勒索与饥荒。'))),
    X3(1793, 1818, 'Bhim Singh and Man Singh', '比姆·辛格与曼·辛格', 'From the accession of Bhim Singh (1793): the siege of Man Singh at Jalor, the war with Jaipur over Krishna Kumari (1807–1808), Amir Khan\'s ascendancy, until the treaty with the Company (1818).',
       '自比姆·辛格即位（1793年）起：围曼·辛格于贾洛尔，因克里希纳·库马丽与斋浦尔之战（1807—1808年），阿米尔汗专权，至与公司订约（1818年）止。',
       J(85, 1805, 'Marwar (enwiki: 93,424 km² as Jodhpur State)', '马尔瓦尔（英文维基：焦特布尔土邦93,424平方公里）', 1.4),
       CC(g('D', 'Bankrupted by tribute and civil war.', '因贡赋与内战而破产。'), g('D', 'Dependent on Amir Khan\'s Pindaris.', '依赖阿米尔汗之品达里。'), ORD, T_STD, g('D', 'Noble revolts and a king feigning madness.', '贵族叛乱，国王佯狂。'), g('D', 'Pindari plunder.', '品达里劫掠。')))]
SPEC[MWR] = WS
# --- Bikaner
SPEC[BIK] = [
    X3(1465, 1504, 'Reign of Bika', '比卡时期', 'From Bika\'s conquest of Jangladesh (c. 1465): the fort (1485) and city (1488) of Bikaner and his claim to independence from Jodhpur, until his death (1504).',
       '自比卡征服姜格拉德什（约1465年）起：建比卡内尔堡（1485年）与城（1488年），争取脱离焦特布尔独立，至其卒（1504年）止。',
       J(35, 1490, 'Jangladesh, taken from the Jat clans', '自贾特诸氏族所取之姜格拉德什', 0.2),
       CC(AGR, g('B', 'Conquered the Jat cantons and the Bhatis.', '征服贾特诸部与巴蒂人。'), ORD, T_STD, KG, SC)),
    X3(1504, 1542, 'Nar Singh to Jait Singh', '纳尔·辛格至贾伊特·辛格', 'From the death of Bika (1504): Lunkaran\'s raids, Jait Singh\'s defeat of Kamran Mirza at Ratisar (1534), until Maldeo of Marwar killed Jait Singh and took Bikaner (1542).',
       '自比卡卒（1504年）起：伦卡兰之袭掠，贾伊特·辛格于拉蒂萨尔败卡姆兰·米尔扎（1534年），至马尔瓦尔之马尔德奥杀贾伊特·辛格取比卡内尔（1542年）止。',
       J(49, 1525, 'Bikaner with the desert country to Bhatner', '比卡内尔兼至巴特内尔之沙漠地区', 0.3),
       CC(AGR, g('C', 'Repulsed Kamran (1534); destroyed by Maldeo (1542).', '击退卡姆兰（1534年）；为马尔德奥所灭（1542年）。'), ORD, T_STD, KG, SC)),
    X3(1544, 1570, 'Reign of Kalyan Mal', '卡里安·马尔时期', 'From Kalyan Mal\'s restoration after Sammel (1544): the alliance with Sher Shah and the rebuilding of the kingdom, until the submission to Akbar at Nagaur (1570).',
       '自萨梅尔之战后卡里安·马尔复位（1544年）起：与舍尔沙结盟，重建王国，至于纳高尔归附阿克巴（1570年）止。',
       J(52, 1555, 'Bikaner restored', '复立之比卡内尔', 0.32),
       CC(AGR, g('C', 'Restored by Sher Shah\'s victory at Sammel.', '因舍尔沙于萨梅尔之胜而复位。'), ORD, T_STD, KG, SC)),
    X3(1707, 1746, 'Sujan Singh and Zorawar Singh', '苏詹·辛格与佐拉瓦尔·辛格', 'From the death of Aurangzeb (1707): the wars with Jodhpur and Abhai Singh\'s siege of Bikaner (1739–1740), lifted with Jaipur\'s help, until the death of Zorawar Singh (1746).',
       '自奥朗则布卒（1707年）起：与焦特布尔之战及阿拜·辛格围比卡内尔（1739—1740年），得斋浦尔之助解围，至佐拉瓦尔·辛格卒（1746年）止。',
       J(58, 1725, 'Bikaner', '比卡内尔', 0.4),
       CC(AGR, g('C', 'Withstood Jodhpur\'s siege with Jaipur\'s aid.', '借斋浦尔之助抵住焦特布尔之围。'), g('B', 'The Bikaner school of miniature painting.', '比卡内尔细密画派。'), T_STD, KG, SC)),
    X3(1746, 1787, 'Reign of Gaj Singh', '伽阇·辛格时期', 'From the accession of Gaj Singh (1746): the wars with Jodhpur and Bahawalpur and his part in the Marwar succession war, until his death (1787).',
       '自伽阇·辛格即位（1746年）起：与焦特布尔及巴哈瓦尔布尔之战，参与马尔瓦尔继承战争，至其卒（1787年）止。',
       J(61, 1765, 'Bikaner with Bhatner and the northern tracts', '比卡内尔兼巴特内尔及北部地区', 0.45),
       CC(AGR, g('C', 'Wars with Jodhpur and Bahawalpur.', '与焦特布尔及巴哈瓦尔布尔交战。'), g('B', 'Bikaner painting under Gaj Singh.', '伽阇·辛格时之比卡内尔绘画。'), T_STD, KG, SC)),
    X3(1787, 1818, 'Reign of Surat Singh', '苏拉特·辛格时期', 'From the accession of Surat Singh (1787), who usurped from his nephew: the war with the Bhatis, the rising of the thakurs (1815) and the appeals for British protection, until the treaty with the Company (1818).',
       '自篡其侄位之苏拉特·辛格即位（1787年）起：与巴蒂人之战，诸塔库尔起事（1815年）及请求英国保护，至与公司订约（1818年）止。',
       JE(60.4, 1805, 'Bikanir, 23,311 square miles', '比卡内尔，23,311平方英里', 0.42),
       CC(g('D', 'Exactions on thakurs and traders.', '对塔库尔与商人之勒索。'), g('C', 'Took Bhatner from the Bhatis (1805).', '自巴蒂人手中取巴特内尔（1805年）。'), ORD, T_STD, g('D', 'Tyranny led to a general rising (EB 1911).', '暴政致全面起事（《大英百科全书》1911年版）。'), g('D', 'Lawlessness and dacoity.', '无法纪与盗匪横行。')))]
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source='enwiki;eb1911_rajputana')

ADDSPEC = {}
ADDSPEC[JAI] = [(J(40, 1230, 'the Bhati country around Jaisalmer and Lodhruva', '杰伊瑟尔梅尔与洛德鲁瓦周围之巴蒂地区', 0.16),
                 CC(g('B', 'Levies on the caravans crossing the Thar.', '对穿越塔尔沙漠商队之课税。'), ORD, ORD, T_STD, KG, SC)),
                (J(35, 1350, 'the Bhati country after the Khalji sack', '卡尔吉洗劫后之巴蒂地区', 0.12),
                 CC(g('D', 'The fort deserted for some years after the sack.', '洗劫后城堡荒废数年。'), g('D', 'Sacked by Alauddin Khalji\'s army.', '为阿拉丁·卡尔吉之军所洗劫。'), ORD, T_STD, KG, g('D', 'Jauhar and depopulation after the sack.', '洗劫后之自焚殉节与人口流失。'))),
                (J(45, 1450, 'Jaisalmer with Pokaran and the desert to the Indus', '杰伊瑟尔梅尔兼波卡兰及至印度河之沙漠', 0.18),
                 CC(g('B', 'Caravan trade between Sind, Gujarat and Hindustan.', '信德、古吉拉特与印度斯坦间之商队贸易。'), ORD, g('B', 'The Jain temples and libraries of the fort.', '城堡之耆那教神庙与藏书。'), T_STD, KG, SC)),
                (J(51, 1530, 'Jaisalmer at its widest before Maldeo', '马尔德奥以前疆域最广之杰伊瑟尔梅尔', 0.2),
                 CC(g('B', 'Caravan levies.', '商队课税。'), g('C', 'Held the fort against Humayun (1541).', '抵御胡马雍守住城堡（1541年）。'), g('B', 'Jain temple building continued.', '耆那教神庙之营建延续。'), T_STD, KG, SC)),
                (J(47, 1730, 'Jaisalmer losing its outlying provinces', '渐失边远诸省之杰伊瑟尔梅尔', 0.17),
                 CC(AGR, g('D', 'Lost outlying provinces to its neighbours (EB 1911).', '边远诸省失于邻邦（《大英百科全书》1911年版）。'), ORD, T_STD, KG, SC)),
                (JE(41.6, 1790, 'Jaisalmer, 16,062 square miles', '杰伊瑟尔梅尔，16,062平方英里', 0.14),
                 CC(g('D', 'Caravan trade declining.', '商队贸易衰落。'), g('D', 'Unable to recover the lost provinces.', '无力收复失地。'), ORD, T_STD, g('D', 'The minister Salim Singh\'s oppressive rule.', '大臣萨利姆·辛格之暴政。'), g('D', 'Merchants driven out by exactions.', '商人因勒索出走。')))]
BU2 = [(J(7.5, 1720, 'Bundi with the lands granted by Bahadur Shah I', '本迪兼巴哈杜尔沙一世所赐之地', 0.35),
        CC(AGR, g('D', 'Budh Singh driven out by Jai Singh II (1729).', '布德·辛格为贾伊·辛格二世所逐（1729年）。'), g('B', 'The Bundi school of painting.', '本迪画派。'), T_STD, g('D', 'A raja deposed and a Jaipur nominee installed.', '罗阇被废，斋浦尔所举者被立。'), SC)),
       (JE(5.75, 1790, 'Bundi, 2,220 square miles', '本迪，2,220平方英里', 0.3),
        CC(g('D', 'Maratha tribute to 1817.', '向马拉塔纳贡至1817年。'), g('C', 'Recovered Bundi with Holkar\'s help (1748).', '借霍尔卡之助收复本迪（1748年）。'), g('B', 'The Chitrashala murals of Umaid Singh.', '乌麦德·辛格之奇特拉沙拉壁画。'), T_STD, KG, g('D', 'Maratha and Pindari ravages (EB 1911).', '马拉塔与品达里之蹂躏（《大英百科全书》1911年版）。')))]
if A5:
    ADDSPEC[BUN] = BU2
else:
    ADDSPEC[BUN] = [(J(12, 1450, 'Hadoti around Bundi', '本迪周围之哈多蒂', 0.4), CC(AGR, g('C', 'Fought Malwa for Hadoti, often as Mewar\'s vassals.', '常以梅瓦尔藩属身份与摩腊婆争夺哈多蒂。'), ORD, T_STD, KG, SC)),
                    (J(14, 1560, 'Bundi with Ranthambore held for Mewar', '本迪兼为梅瓦尔守之兰塔姆博尔', 0.45), CC(AGR, g('C', 'Defended Ranthambore until 1569.', '守兰塔姆博尔至1569年。'), ORD, T_STD, KG, SC))] + BU2
if KOT:
    ADDSPEC[KOT] = [(J(13, 1740, 'Kota on the Chambal', '昌巴尔河畔之科塔', 0.5),
                     CC(AGR, g('B', 'Beat Jaipur at Bhatwara (1761).', '于巴特瓦拉败斋浦尔（1761年）。'), g('B', 'The Kota school of painting.', '科塔画派。'), T_STD, KG, SC)),
                    (JE(14.7, 1800, 'Kotah, 5,684 square miles', '科塔，5,684平方英里', 0.6),
                     CC(g('B', 'Zalim Singh\'s revenue survey and grain trade.', '扎利姆·辛格之田赋丈量与粮食贸易。'), g('B', 'Zalim Singh\'s disciplined army kept Kota safe.', '扎利姆·辛格训练有素之军队保全科塔。'), g('B', 'Kota painting and hunting scenes.', '科塔绘画与狩猎图。'), T_STD,
                        g('B', 'An able regent ruled for a puppet raja.', '干练摄政代傀儡罗阇执政。'), SC))]
if ALW:
    ADDSPEC[ALW] = [(J(6.5, 1785, 'Alwar, taken from Jaipur and Bharatpur', '自斋浦尔与珀勒德布尔所取之阿尔瓦尔', 0.5),
                     CC(AGR, g('B', 'Pratap Singh took forts from Jaipur and Bharatpur.', '普拉塔普·辛格自斋浦尔与珀勒德布尔取诸堡。'), ORD, T_STD, KG, SC)),
                    (JE(8.1, 1805, 'Alwar, 3,141 square miles', '阿尔瓦尔，3,141平方英里', 0.7),
                     CC(AGR, g('B', 'Fought with Lake at Laswari (1803); intervened in Jaipur.', '随莱克战于拉斯瓦里（1803年）；干预斋浦尔。'), ORD, T_STD, KG, SC))]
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
                      note_en=v[10], note_zh=v[11], source=W if v[3] == W else 'enwiki;' + EBS)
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
            d.move_rulers([rid], pid, reason='belongs to this polity (S167)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
RAWAL, MRWL, MRANA, RAO, RAJ, MRJ, MSAW, MRAO, RRAJ, EFF = ('title.rawal', 'title.maharawal', 'title.maharana', 'title.rao', 'title.raja', 'title.maharaja',
                                                         'title.maharaja_sawai', 'title.maharao', 'title.rao_raja', 'effective_ruler')
GAP = ('the years in the dependency gap not stored', '依附中断内之年不存')
# Mewar (enwiki "Guhila dynasty" genealogy tables and "Ranas of Mewar")
LG = ('enwiki "Guhila dynasty"', '英文维基“古希拉王朝”')
DROP('R004647', 'Rawal Guhil (566–586): the founder of the genealogy, before the start of the polity (S167 D1); in the span note as the traditional start')
if A1:
    DROP('R004648', 'Bappa Rawal (728–764): before the start of the polity (943, S167 D1 a; R1 a, Pratihara feudatory years not counted); in the span note')
else:
    R(MEW, 'R004648', 'Bappa Rawal', '巴帕·拉瓦尔', 728, 753, RAWAL, sp='circa', ep='circa', cert='disputed', lst=LG, src='enwiki;eb1911_rajputana',
      x_en='identified with Kalabhoja or another king of the Atpur list; took Chittor c. 728 (legacy end 764)', x_zh='或即阿特普尔王表之卡拉博贾等王；约728年取奇托尔（旧数据止于764年）')
for en, zh, s, e, sp, ep, xe, xz in [
        ('Bharttripatta II', '巴尔特里帕塔二世', 943, '', 'floruit', 'exact', 'inscriptions of 942 and 943 with the title maharajadhiraja; married the Rashtrakuta Mahalakshmi', '942与943年铭文称摩诃罗阇地罗阇；娶罗湿陀罗拘陀之摩诃拉克什米'),
        ('Allata', '阿拉塔', 951, 953, 'floruit', 'floruit', 'inscriptions of 951 and 953; killed one Devapala', '951与953年铭文；杀一德瓦帕拉'),
        ('Naravahana', '纳拉瓦哈纳', 971, '', 'floruit', 'exact', 'inscription of 971', '971年铭文'),
        ('Shaktikumara', '沙克蒂库马拉', 977, '', 'floruit', 'exact', 'the Atpur inscription of 977; his father Shalivahana is named without a date', '977年阿特普尔铭文；其父沙利瓦哈纳有名无年'),
        ('Ambaprasada', '安巴普拉萨达', 993, '', 'floruit', 'exact', 'inscription of 993; killed by the Chahamana Vakpati II', '993年铭文；为乔汉之瓦克帕蒂二世所杀'),
        ('Vijayasimha', '维贾亚辛哈', 1107, 1116, 'floruit', 'floruit', 'inscriptions of 1164 and 1173 VS; the kings between Ambaprasada and him are named only in later genealogies, without dates, and are not stored', '维克拉姆纪元1164与1173年铭文；安巴普拉萨达至其间诸王仅见于后世谱系且无年代，不存'),
        ('Ranasimha', '拉纳辛哈', 1166, '', 'floruit', 'exact', 'Karnasimha; inscription of 1223 VS; the Rawal and Rana branches descend from him', '卡尔纳辛哈；维克拉姆纪元1223年铭文；拉瓦尔与拉那两支出自其后'),
        ('Kshemasimha', '克谢马辛哈', 1171, '', 'floruit', 'exact', 'inscriptions from 1228 VS', '维克拉姆纪元1228年起之铭文'),
        ('Samantasimha', '萨曼塔辛哈', '', 1179, 'exact', 'circa', 'defeated the Chaulukya Ajayapala; ousted by the Naddula Chahamana Kirtipala (c. 1171–1179), then ruled Vagad', '败遮娄其之阿贾亚帕拉；为纳杜拉乔汉之基尔蒂帕拉所逐（约1171—1179年），后治瓦加德'),
        ('Kumarasimha', '库马拉辛哈', 1182, '', 'floruit', 'exact', 'regained Mewar by appeasing Bhima II by 1182; followed by Mathanasimha and Padmasimha (no dates)', '1182年前讨好比马二世而收复梅瓦尔；其后马塔纳辛哈与帕德玛辛哈（无年代）'),
        ('Jaitrasimha', '贾伊特拉辛哈', 1213, 1252, 'circa', 'circa', 'r. c. 1213–1252; inscriptions of 1270–1284 VS', '约1213—1252年在位；维克拉姆纪元1270—1284年铭文'),
        ('Tejasimha', '泰贾辛哈', 1260, 1267, 'floruit', 'floruit', 'inscriptions of 1317–1324 VS, the earliest at Chittor', '维克拉姆纪元1317—1324年铭文，奇托尔最早者'),
        ('Samarasimha', '萨马拉辛哈', 1273, 1301, 'floruit', 'floruit', 'inscriptions of 1330–1358 VS; title maharajakula', '维克拉姆纪元1330—1358年铭文；称摩诃罗阇俱罗'),
        ('Ratnasimha', '拉特纳辛哈', 1302, 1303, 'floruit', 'exact', 'inscription of 1359 VS; defeated at the siege of Chittor (1303)', '维克拉姆纪元1359年铭文；于奇托尔之围战败（1303年）')]:
    R(MEW, None, en, zh, s, e, RAWAL, sp=sp, ep=ep, cert='disputed' if sp in ('circa',) or s == '' else 'probable', lst=LG, src='enwiki', x_en=xe, x_zh=xz)
LMw = ('enwiki "Ranas of Mewar"', '英文维基“梅瓦尔诸拉那”')
for rid, en, zh, s, e, xe, xz in [
        ('R004649', 'Hammir Singh', '哈米尔·辛格', 1326, 1364, 'retook Chittor (1326)', '收复奇托尔（1326年）'),
        ('R004650', 'Kshetra Singh', '克谢特拉·辛格', 1364, 1382, '', ''), ('R004651', 'Lakha Singh', '拉卡·辛格', 1382, 1421, '', ''),
        ('R004652', 'Mokal Singh', '莫卡尔·辛格', 1421, 1433, 'murdered by his uncles', '为其叔父所杀'),
        ('R004653', 'Rana Kumbha', '拉那·孔巴', 1433, 1468, 'murdered by his son Udai Singh', '为其子乌代·辛格所杀'),
        ('R004654', 'Udai Singh I', '乌代·辛格一世', 1468, 1473, 'deposed by his brother Raimal', '为其弟雷马尔所废'),
        ('R004655', 'Rana Raimal', '拉那·雷马尔', 1473, 1508, '', ''), ('R004656', 'Rana Sanga', '拉那·桑伽', 1508, 1527, 'Sangram Singh I; died January 1528 (1527 in the list)', '桑格拉姆·辛格一世；1528年1月卒（列表作1527年）'),
        ('R004657', 'Ratan Singh II', '拉坦·辛格二世', 1528, 1531, '', ''), ('R004658', 'Vikramaditya Singh', '毗迦罗摩阿迭多·辛格', 1531, 1536, 'murdered by Banvir', '为班维尔所杀'),
        ('R004659', 'Banvir Singh', '班维尔·辛格', 1536, 1540, 'usurper', '篡位者'), ('R004660', 'Udai Singh II', '乌代·辛格二世', 1540, 1572, '', ''),
        ('R004661', 'Maharana Pratap', '拉那·普拉塔普', 1572, 1597, '', ''),
        ('R004662', 'Amar Singh I', '阿马尔·辛格一世', 1597, 1615, 'reigned to 1620 (' + GAP[0] + ')', '在位至1620年（' + GAP[1] + '）')]:
    R(MEW, rid, en, zh, s, e, MRANA, lst=LMw, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz)
for rid in ('R004663', 'R004664', 'R004665', 'R004666'):
    DROP(rid, 'reign inside the Mughal dependency gap 1615–1708 (R2 a, S167): not stored')
for rid, en, zh, s, e, xe, xz in [
        ('R004667', 'Amar Singh II', '阿马尔·辛格二世', 1708, 1710, 'reigned from 1698 (' + GAP[0] + ')', '1698年起在位（' + GAP[1] + '）'),
        ('R004668', 'Sangram Singh II', '桑格拉姆·辛格二世', 1710, 1734, '', ''), ('R004669', 'Jagat Singh II', '贾伽特·辛格二世', 1734, 1751, '', ''),
        ('R004670', 'Pratap Singh II', '普拉塔普·辛格二世', 1751, 1754, '', ''), ('R004671', 'Raj Singh II', '拉杰·辛格二世', 1754, 1762, '', ''),
        ('R004672', 'Ari Singh II', '阿里·辛格二世', 1762, 1772, '', ''), ('R004673', 'Hamir Singh II', '哈米尔·辛格二世', 1772, 1778, '', ''),
        ('R004674', 'Bhim Singh', '比姆·辛格', 1778, 1818, 'reigned to 1828', '在位至1828年')]:
    R(MEW, rid, en, zh, s, e, MRANA, lst=LMw, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz, cert='disputed' if s == 1708 else 'probable')
# Amber (enwiki "Kingdom of Amber" and the king articles)
LA = ('enwiki "Kingdom of Amber"', '英文维基“阿梅尔王国”')
for rid in ['R0078%02d' % i for i in range(40, 56)]:
    DROP(rid, 'Kachhwaha chief before Prithviraj Singh I known only from the bardic genealogy (v1.16; S167 D2): not stored; the tradition is in the span note')
if A2:
    for rid, en, zh, s, e, xe, xz in [
            ('R007856', 'Prithviraj Singh I', '普里特维拉杰·辛格一世', 1503, 1527, 'fought at Khanwa; died 4 November 1527', '战于坎瓦；1527年11月4日卒'),
            ('R007857', 'Puranmal', '普兰马尔', 1527, 1534, 'helped by Humayun', '得胡马雍之助'), ('R007858', 'Bhim Singh', '比姆·辛格', 1534, 1537, '', ''),
            ('R007859', 'Ratan Singh', '拉坦·辛格', 1537, 1548, 'accepted Sur suzerainty; poisoned by Askaran', '接受苏尔宗主；为阿斯卡兰所毒'),
            ('R007860', 'Askaran', '阿斯卡兰', 1548, 1548, 'deposed by the nobles', '为贵族所废'),
            ('R007861', 'Bharmal', '巴尔马尔', 1548, 1562, 'reigned to 1574 (' + GAP[0] + ')', '在位至1574年（' + GAP[1] + '）')]:
        R(AMB, rid, en, zh, s, e, RAJ, lst=LA, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz)
else:
    for rid in ('R007856', 'R007857', 'R007858', 'R007859', 'R007860', 'R007861'):
        DROP(rid, 'raja before 1562: the Kachhwaha chiefs recorded as Mewar feudatories (S167 D2 b)')
for rid in ('R007862', 'R007863', 'R007864', 'R007865', 'R007866', 'R007867'):
    DROP(rid, 'reign inside the Mughal dependency gap 1562–1708 (R2 a, S167): not stored')
for rid, en, zh, s, e, t, xe, xz in [
        ('R007868', 'Jai Singh II', '贾伊·辛格二世', 1708, 1743, MSAW, 'Sawai Jai Singh; reigned from 1699 (' + GAP[0] + '); restored at Amber in October 1708', '萨瓦伊·贾伊·辛格；1699年起在位（' + GAP[1] + '）；1708年10月复位于阿梅尔'),
        ('R007869', 'Ishwari Singh', '伊什瓦里·辛格', 1743, 1750, MSAW, 'took poison when Holkar besieged Jaipur', '霍尔卡围斋浦尔时服毒'),
        ('R007870', 'Madho Singh I', '马多·辛格一世', 1750, 1768, MSAW, '', ''), ('R007871', 'Prithvi Singh II', '普里特维·辛格二世', 1768, 1778, MSAW, 'a minor', '幼主'),
        ('R007872', 'Pratap Singh', '普拉塔普·辛格', 1778, 1803, MSAW, '', ''), ('R007873', 'Jagat Singh II', '贾伽特·辛格二世', 1803, 1818, MSAW, 'reigned to 1818', '在位至1818年')]:
    R(AMB, rid, en, zh, s, e, t, lst=LA, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz, cert='disputed' if s == 1708 else 'probable')
# Marwar (enwiki "List of rulers of Marwar")
LW = ('enwiki "List of rulers of Marwar"', '英文维基“马尔瓦尔统治者列表”')
EARLY = [('R009582', 'Siha', '悉哈', 1243, 1273, 'settled at Pali in 1243 (1226 in the list); died in battle 1273 (the Bithu memorial stone)', '1243年定居帕利（列表作1226年）；1273年战死（比图纪念碑）'),
         ('R009583', 'Asthan', '阿斯坦', 1273, 1292, 'took Kher', '取凯德'), ('R009584', 'Doohad', '杜哈德', 1292, 1309, '', ''), ('R009585', 'Raipal', '拉伊帕尔', 1309, 1313, '', ''),
         ('R009586', 'Kanhapal', '坎哈帕尔', 1313, 1323, '', ''), ('R009587', 'Jalansi', '贾兰西', 1323, 1328, '', ''), ('R009588', 'Chaddo', '查多', 1328, 1344, '', ''),
         ('R009589', 'Tida', '提达', 1344, 1357, '', ''), ('R009590', 'Kanhadev', '坎哈德夫', 1357, 1374, '', '')]
if A3:
    for x in EARLY:
        DROP(x[0], f'Rathore chief before the start of the polity (1395, S167 D3 a): {x[1]} {x[3]}–{x[4]}; in the span note as the nominal start')
    R(MWR, 'R009591', 'Chunda', '春达', 1395, 1428, RAO, lst=LW, src='enwiki;eb1911_rajputana', x_en='rao from 1383; Mandore his capital from 1395; killed defending Nagaur', x_zh='1383年起为王；1395年起以曼多尔为都；守纳高尔而死')
else:
    for rid, en, zh, s, e, xe, xz in EARLY:
        R(MWR, rid, en, zh, s, e, RAO, lst=LW, src='enwiki;zhwiki', x_en=xe, x_zh=xz, cert='disputed')
    R(MWR, None, 'Salkha', '萨尔卡', 1374, '', RAO, lst=LW, src='enwiki', cert='disputed', x_en='end of reign unknown', x_zh='卒年不详')
    R(MWR, None, 'Vikramdev', '维克拉姆德夫', '', 1383, RAO, lst=LW, src='enwiki', cert='disputed', x_en='start of reign unknown', x_zh='即位年不详')
    R(MWR, 'R009591', 'Chunda', '春达', 1383, 1428, RAO, lst=LW, src='enwiki;eb1911_rajputana', x_en='took Mandore (1395); killed defending Nagaur', x_zh='取曼多尔（1395年）；守纳高尔而死')
for rid, en, zh, s, e, xe, xz in [
        ('R009592', 'Kanha', '坎哈', 1428, 1428, '', ''), ('R009593', 'Ranmal', '兰马尔', 1428, 1438, 'murdered at Chittor on Kumbha\'s orders', '奉孔巴之命于奇托尔被杀'),
        ('R009594', 'Jodha', '乔达', 1438, 1489, '12 May 1438 – 6 April 1489; founded Jodhpur (1459)', '1438年5月12日—1489年4月6日；建焦特布尔（1459年）'),
        ('R009595', 'Satal', '萨塔尔', 1489, 1492, '', ''), ('R009596', 'Suja', '苏贾', 1492, 1515, '', ''), ('R009597', 'Biram Singh', '比拉姆·辛格', 1515, 1515, 'October–November 1515', '1515年10—11月'),
        ('R009598', 'Ganga', '甘加', 1515, 1532, '8 November 1515 – 9 May 1532', '1515年11月8日—1532年5月9日'),
        ('R009599', 'Maldeo', '马尔德奥', 1532, 1562, '9 May 1532 – 7 November 1562', '1532年5月9日—1562年11月7日'),
        ('R009600', 'Chandra Sen', '昌德拉森', 1562, 1581, 'died 11 January 1581', '1581年1月11日卒')]:
    R(MWR, rid, en, zh, s, e, RAO, lst=LW, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz)
for rid in ('R009601', 'R009602', 'R009603', 'R009604'):
    DROP(rid, 'reign inside the Mughal dependency gap 1581–' + str(MWR_R) + ' (R2 a, S167): not stored')
R(MWR, 'R009605', 'Ajit Singh', '阿吉特·辛格', MWR_R, 1724, MRJ, lst=LW, src='enwiki;eb1911_rajputana', cert='disputed',
  x_en=('born 19 February 1679 and crowned by the loyalists; took Jodhpur 12 March 1707; murdered 24 June 1724 (the Mughal nominee Indra Singh, June–August 1679, not a ruler of the polity)' if A4 else
        'born 19 February 1679 and crowned by the loyalists the same year; Jodhpur taken 12 March 1707; murdered 24 June 1724 (the Mughal nominee Indra Singh, June–August 1679, not a ruler of the polity)'),
  x_zh=('1679年2月19日生，由忠臣拥立；1707年3月12日取焦特布尔；1724年6月24日被弑（莫卧儿所立之因德拉·辛格，1679年6—8月，非本政权君主）' if A4 else
        '1679年2月19日生，同年由忠臣拥立；1707年3月12日取焦特布尔；1724年6月24日被弑（莫卧儿所立之因德拉·辛格，1679年6—8月，非本政权君主）'))
for rid, en, zh, s, e, xe, xz in [
        ('R009606', 'Abhai Singh', '阿拜·辛格', 1724, 1749, '', ''), ('R009607', 'Ram Singh', '拉姆·辛格', 1749, 1751, 'first reign', '第一次在位'),
        ('R009608', 'Bakht Singh', '巴赫特·辛格', 1751, 1752, '', ''), ('R009609', 'Vijay Singh', '维贾伊·辛格', 1752, 1753, 'first reign', '第一次在位'),
        ('R009610', 'Ram Singh', '拉姆·辛格', 1753, 1772, 'second reign, with Maratha support', '第二次在位，得马拉塔支持'),
        ('R009611', 'Vijay Singh', '维贾伊·辛格', 1772, 1793, 'second reign', '第二次在位'), ('R009612', 'Bhim Singh', '比姆·辛格', 1793, 1803, '', ''),
        ('R009613', 'Man Singh', '曼·辛格', 1803, 1818, 'reigned to 1843', '在位至1843年')]:
    R(MWR, rid, en, zh, s, e, MRJ, lst=LW, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz)
# Bikaner (enwiki "Bikaner State" list)
LB = ('enwiki "Bikaner State"', '英文维基“比卡内尔土邦”')
for rid, en, zh, s, e, t, xe, xz in [
        ('R014481', 'Bika', '比卡', 1465, 1504, RAO, '', ''), ('R014482', 'Nar Singh', '纳尔·辛格', 1504, 1505, RAO, '', ''),
        ('R014483', 'Lunkaran', '伦卡兰', 1505, 1526, RAO, '', ''), ('R014484', 'Jait Singh', '贾伊特·辛格', 1526, 1542, RAO, 'killed by Maldeo\'s army (1542)', '为马尔德奥之军所杀（1542年）'),
        ('R014485', 'Kalyan Mal', '卡里安·马尔', 1544, 1570, RAO, 'succeeded in 1542 in exile at Sirsa, restored 1544; reigned to 1571', '1542年于锡尔萨流亡中继位，1544年复位；在位至1571年')]:
    R(BIK, rid, en, zh, s, e, t, lst=LB, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz)
for rid in ('R014486', 'R014487', 'R014488', 'R014489', 'R014490', 'R014491'):
    DROP(rid, 'reign inside the Mughal dependency gap 1570–1707 (R2 a, S167): not stored')
for rid, en, zh, s, e, xe, xz in [
        ('R014492', 'Sujan Singh', '苏詹·辛格', 1707, 1735, 'reigned from 1700 (' + GAP[0] + ')', '1700年起在位（' + GAP[1] + '）'),
        ('R014493', 'Zorawar Singh', '佐拉瓦尔·辛格', 1735, 1746, '', ''), ('R014494', 'Gaj Singh', '伽阇·辛格', 1746, 1787, '', ''),
        ('R014495', 'Raj Singh', '拉杰·辛格', 1787, 1787, 'March–April 1787', '1787年3—4月'), ('R014496', 'Pratap Singh', '普拉塔普·辛格', 1787, 1787, 'a child, April–October 1787', '幼童，1787年4—10月'),
        ('R014497', 'Surat Singh', '苏拉特·辛格', 1787, 1818, 'regent from April and maharaja from October 1787; reigned to 1828', '1787年4月起摄政，10月起为大君；在位至1828年')]:
    R(BIK, rid, en, zh, s, e, MRJ, lst=LB, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz, cert='disputed' if s == 1707 else 'probable')
# Jaisalmer (enwiki "Kingdom of Jaisalmer" list)
LJ = ('enwiki "Kingdom of Jaisalmer"', '英文维基“杰伊瑟尔梅尔王国”')
for en, zh, s, e, xe, xz in [
        ('Jaisal Singh', '贾伊萨尔·辛格', 1156, 1168, 'from 1153 in the list; founded Jaisalmer in 1156', '列表作1153年起；1156年建杰伊瑟尔梅尔'),
        ('Shalivahan Singh II', '沙利瓦汉·辛格二世', 1168, 1200, '', ''), ('Bijal Singh', '比贾尔·辛格', 1200, 1200, '', ''), ('Kailan Singh', '凯兰·辛格', 1200, 1219, '', ''),
        ('Chachak Dev Singh', '查查克·德夫·辛格', 1219, 1241, '', ''), ('Karan Singh I', '卡兰·辛格一世', 1241, 1271, '', ''), ('Lakhan Sen', '拉坎·森', 1271, 1275, '', ''),
        ('Punpal Singh', '蓬帕尔·辛格', 1275, 1276, '', ''), ('Jait Singh I', '贾伊特·辛格一世', 1276, 1294, '', ''), ('Mulraj Singh I', '穆尔拉杰·辛格一世', 1294, 1295, 'killed in the Khalji siege', '殁于卡尔吉之围'),
        ('Durjan Sal', '杜尔詹·萨尔', 1295, 1306, 'Duda', '杜达'), ('Gharsi Singh', '加尔西·辛格', 1306, 1335, 'reoccupied the fort', '重据城堡'),
        ('Kehar Singh II', '凯哈尔·辛格二世', 1335, 1402, '', ''), ('Lachman Singh', '拉赫曼·辛格', 1402, 1436, '', ''), ('Bersi Singh', '贝尔西·辛格', 1436, 1448, '', ''),
        ('Chachak Dev Singh II', '查查克·德夫·辛格二世', 1448, 1457, '', ''), ('Devidas Singh', '德维达斯·辛格', 1457, 1497, '', ''), ('Jait Singh II', '贾伊特·辛格二世', 1497, 1530, '', ''),
        ('Karan Singh II', '卡兰·辛格二世', 1530, 1530, '', ''), ('Lunkaran Singh', '伦卡兰·辛格', 1530, 1551, 'held the fort against Humayun (1541)', '抵御胡马雍守城堡（1541年）'),
        ('Maldev Singh', '马尔德夫·辛格', 1551, 1562, '', ''), ('Harraj Singh', '哈尔拉杰·辛格', 1562, 1570, 'reigned to 1578 (' + GAP[0] + ')', '在位至1578年（' + GAP[1] + '）')]:
    R(JAI, None, en, zh, s, e, RAWAL, lst=LJ, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz, cert='disputed' if s < 1400 else 'probable')
for en, zh, s, e, xe, xz in [
        ('Jaswant Singh', '贾斯万特·辛格', 1707, 1708, 'reigned from 1702 (' + GAP[0] + ')', '1702年起在位（' + GAP[1] + '）'),
        ('Budh Singh', '布德·辛格', 1708, 1722, '', ''), ('Akhai Singh', '阿凯·辛格', 1722, 1762, '', ''), ('Mulraj Singh II', '穆尔拉杰·辛格二世', 1762, 1818, 'reigned to 1820', '在位至1820年')]:
    R(JAI, None, en, zh, s, e, MRWL, lst=LJ, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz, cert='disputed' if s == 1707 else 'probable')
# Bundi (enwiki "Bundi State" list; EB 1911)
LU = ('enwiki "Bundi State"', '英文维基“本迪土邦”')
if not A5:
    R(BUN, None, 'Rao Deva', '德瓦王', 1342, '', RAO, sp='circa', lst=('EB 1911 "Bundi"; enwiki "Bundi State"', '《大英百科全书》1911年版“本迪”；英文维基“本迪土邦”'), src=EBS + ';enwiki', cert='disputed',
      x_en='Deoraj; took Bundi from the Minas (EB 1911: about 1342; enwiki: 1241); his successors to 1531 are not dated in the sources read and are not stored', x_zh='德奥拉杰；自米纳人手中取本迪（《大英百科全书》1911年版：约1342年；英文维基：1241年）；至1531年之继承者于所读资料中无年代，不存', alt_en='Deoraj', alt_zh='德奥拉杰')
    R(BUN, None, 'Surtan Singh', '苏尔坦·辛格', '', 1554, RAO, lst=('enwiki "Rao Surjan Singh"', '英文维基“苏尔詹·辛格王”'), src='enwiki', cert='disputed', x_en='ousted by his cousin Surjan with Mewar\'s support', x_zh='为得梅瓦尔支持之堂弟苏尔詹所逐')
    R(BUN, None, 'Surjan Singh', '苏尔詹·辛格', 1554, 1569, RAO, lst=LU, src='enwiki;eb1911_rajputana', x_en='crowned with Mewar\'s support; rao raja under Akbar from 1569; reigned to 1585 (' + GAP[0] + ')', x_zh='得梅瓦尔支持即位；1569年起为阿克巴之拉奥·罗阇；在位至1585年（' + GAP[1] + '）')
for en, zh, s, e, xe, xz in [
        ('Budh Singh', '布德·辛格', 1707, 1730, 'reigned from 1696 (' + GAP[0] + ' with D5 b); maharao raja from 1707; driven out by Jai Singh II (1729–1730); died 1739', '1696年起在位（D5 b时' + GAP[1] + '）；1707年起为摩诃拉奥·罗阇；为贾伊·辛格二世所逐（1729—1730年）；1739年卒'),
        ('Dalel Singh', '达莱尔·辛格', 1730, 1749, 'a Hada kinsman set up by Jai Singh II', '贾伊·辛格二世所立之哈达族人'),
        ('Umaid Singh', '乌麦德·辛格', 1749, 1770, 'first reign; recovered Bundi with Holkar\'s help (1748)', '第一次在位；借霍尔卡之助收复本迪（1748年）'),
        ('Ajit Singh', '阿吉特·辛格', 1770, 1773, '', ''), ('Umaid Singh', '乌麦德·辛格', 1773, 1804, 'second reign', '第二次在位'),
        ('Bishan Singh', '比尚·辛格', 1804, 1818, 'reigned to 1821', '在位至1821年')]:
    R(BUN, None, en, zh, s, e, MRAO, lst=LU, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz, cert='disputed' if s in (1707, 1730, 1749) else 'probable')
if KOT:
    LK = ('enwiki "Kota State"', '英文维基“科塔土邦”')
    for en, zh, s, e, xe, xz in [
            ('Bhim Singh', '比姆·辛格', 1707, 1720, '18 June 1707 – 19 June 1720; killed fighting the Nizam', '1707年6月18日—1720年6月19日；与尼扎姆交战而死'),
            ('Arjun Singh', '阿尔琼·辛格', 1720, 1723, '', ''), ('Durjan Sal', '杜尔詹·萨尔', 1723, 1756, '', ''), ('Ajit Singh', '阿吉特·辛格', 1756, 1757, '', ''),
            ('Chatar Sal I', '查塔尔·萨尔一世', 1757, 1764, 'won at Bhatwara (1761)', '胜于巴特瓦拉（1761年）'), ('Guman Singh', '古曼·辛格', 1764, 1771, '', ''),
            ('Umaid Singh I', '乌麦德·辛格一世', 1771, 1817, 'a minor under Zalim Singh\'s regency; reigned to 1819', '幼主，处扎利姆·辛格摄政下；在位至1819年')]:
        R(KOT, None, en, zh, s, e, MRAO, lst=LK, src='enwiki;eb1911_rajputana', x_en=xe, x_zh=xz)
    R(KOT, None, 'Zalim Singh Jhala', '扎利姆·辛格·贾拉', 1771, 1817, 'title.regent', EFF, lst=('EB 1911 "Jhalawar"', '《大英百科全书》1911年版“贾拉瓦尔”'), src=EBS,
      x_en='regent of Kota from 1771 (EB 1911: the country was left to the charge of Zalim Singh); died 1824', x_zh='1771年起为科塔摄政（《大英百科全书》1911年版：国事委于扎利姆·辛格）；1824年卒')
if ALW:
    LL = ('enwiki "State of Alwar"; EB 1911 "Alwar"', '英文维基“阿尔瓦尔邦”；《大英百科全书》1911年版“阿尔瓦尔”')
    R(ALW, None, 'Pratap Singh', '普拉塔普·辛格', 1775, 1791, RRAJ, lst=LL, src='enwiki;' + EBS, x_en='Pratap Singh Naruka (1740–1791)', x_zh='普拉塔普·辛格·纳鲁卡（1740—1791年）')
    R(ALW, None, 'Bakhtawar Singh', '巴赫塔瓦尔·辛格', 1791, 1811, RRAJ, lst=LL, src='enwiki;' + EBS, x_en='adopted son of Pratap Singh; reigned to 1815', x_zh='普拉塔普·辛格之养子；在位至1815年')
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
HIN, SKT, MEWL, DHU, MRW, RJS = 'rel.hinduism', 'lang.sanskrit', 'lang.mewari', 'lang.dhundari', 'lang.marwari', 'lang.rajasthani'
RJP = 'eth.rajasthani'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', gnote[0], gnote[1])
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        role = {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
basic(MEW, [('place.nagda_mewar', None, 1213, 'Nagda (Nagahrada), with Ahar from the late 10th century', '纳格达（那伽赫拉达），10世纪末起兼阿哈尔', 'disputed'), ('place.chittorgarh', 1213, 1568, 'Chittor', '奇托尔'),
            ('place.udaipur', 1568, None, 'Udaipur (Chawand in 1585–1615)', '乌代布尔（1585—1615年为查万德）')],
      [(HIN, None, None, 'Hindu kings, devotees of Eklingji (Shiva); Jain temples patronised', '印度教诸王，奉埃克林吉（湿婆）；护持耆那教神庙')],
      [(SKT, None, 1303, 'Sanskrit inscriptions of the Guhilas', '古希拉之梵语铭文'), (MEWL, 1326, None, 'Mewari', '梅瓦尔语')],
      [(RJP, None, None, 'the Guhila and Sisodia Rajput house', '古希拉与西索迪亚拉其普特家族')], gnote=('Hereditary kings (rawal, then maharana)', '世袭国王（拉瓦尔，后为玛哈拉那）'))
basic(AMB, [('place.amber', None, 1727, 'Amber', '阿梅尔'), ('place.jaipur', 1727, None, 'Jaipur, from 1727', '斋浦尔，1727年起')],
      [(HIN, None, None, 'Hindu rajas (Vaishnava devotion of the house)', '印度教罗阇（家族奉毗湿奴）')], [(DHU, None, None, 'Dhundari', '敦达里语')],
      [(RJP, None, None, 'the Kachhwaha Rajput house', '卡奇瓦哈拉其普特家族')], gnote=('Hereditary rajas (maharaja sawai)', '世袭罗阇（摩诃罗阇萨瓦伊）'))
basic(MWR, ([('place.pali_marwar', None, 1395, 'Pali, Kher and Mahewa', '帕利、凯德与马赫瓦', 'disputed')] if not A3 else []) + [('place.mandore', 1395, 1459, 'Mandore', '曼多尔'), ('place.jodhpur', 1459, None, 'Jodhpur, from 1459', '焦特布尔，1459年起')],
      [(HIN, None, None, 'Hindu kings', '印度教诸王')], [(MRW, None, None, 'Marwari', '马瓦里语')],
      [(RJP, None, None, 'the Rathore Rajput house', '拉索尔拉其普特家族')], gnote=('Hereditary kings (rao, then raja and maharaja)', '世袭国王（拉奥，后为罗阇与摩诃罗阇）'))
basic(BIK, [('place.bikaner', None, None, 'Bikaner (Kodamdesar before the fort of 1485)', '比卡内尔（1485年建堡前为科丹德萨尔）')], [(HIN, None, None, 'Hindu kings; Jain merchants and temples', '印度教诸王；耆那教商人与神庙')],
      [(MRW, None, None, 'Marwari (Bikaneri)', '马瓦里语（比卡内尔方言）')], [(RJP, None, None, 'the Rathore Rajput house of Bikaner', '比卡内尔拉索尔拉其普特家族')], gnote=('Hereditary kings (rao, then raja and maharaja)', '世袭国王（拉奥，后为罗阇与摩诃罗阇）'))
basic(JAI, [('place.jaisalmer', None, None, 'Jaisalmer', '杰伊瑟尔梅尔')], [(HIN, None, None, 'Hindu rawals; Jain temples and merchants', '印度教诸拉瓦尔；耆那教神庙与商人')],
      [(MRW, None, None, 'Marwari (Thali)', '马瓦里语（塔利方言）')], [(RJP, None, None, 'the Bhati Rajput house', '巴蒂拉其普特家族')], gnote=('Hereditary kings (rawal, then maharawal)', '世袭国王（拉瓦尔，后为摩诃拉瓦尔）'))
basic(BUN, [('place.bundi', None, None, 'Bundi', '本迪')], [(HIN, None, None, 'Hindu rajas', '印度教罗阇')], [(RJS, None, None, 'Rajasthani (Harauti)', '拉贾斯坦语（哈劳蒂方言）')],
      [(RJP, None, None, 'the Hada Chauhan Rajput house', '哈达乔汉拉其普特家族')], gnote=('Hereditary rajas (rao raja, maharao raja)', '世袭罗阇（拉奥·罗阇、摩诃拉奥·罗阇）'))
if KOT:
    basic(KOT, [('place.kota', None, None, 'Kota', '科塔')], [(HIN, None, None, 'Hindu rajas (Vallabha devotion)', '印度教罗阇（瓦拉巴派）')], [(RJS, None, None, 'Rajasthani (Harauti)', '拉贾斯坦语（哈劳蒂方言）')],
          [(RJP, None, None, 'the Hada Chauhan Rajput house', '哈达乔汉拉其普特家族')], gnote=('Hereditary rajas (maharao), with a regent from 1771', '世袭罗阇（摩诃拉奥），1771年起有摄政'))
if ALW:
    basic(ALW, [('place.alwar', None, None, 'Alwar (Rajgarh before 1775)', '阿尔瓦尔（1775年前为拉杰加尔）')], [(HIN, None, None, 'Hindu rajas', '印度教罗阇')], [(RJS, None, None, 'Rajasthani (Mewati and Ahirwati)', '拉贾斯坦语（米瓦特与阿希尔瓦蒂方言）', 'disputed')],
          [(RJP, None, None, 'the Naruka Kachhwaha house', '纳鲁卡卡奇瓦哈家族')], gnote=('Hereditary rajas (rao raja)', '世袭罗阇（拉奥·罗阇）'))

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
# existing events checked and linked: E01941 (siege of Chittorgarh, 1303: the end of the Guhila span), E01971 (Khanwa: Amber and Marwar contingents with Rana Sanga)
d.link_event('E01941', MEW, 'affected', 'end', source='enwiki')
if A2:
    d.link_event('E01971', AMB, 'party', '', source='enwiki')
d.link_event('E01971', MWR, 'party', '', source='enwiki')
EB2 = 'enwiki;' + EBS
# Mewar
E(ev('Hammir Singh\'s recapture of Chittor', '哈米尔·辛格收复奇托尔', 'evt.restoration', 1326, 1326, [(MEW, 'party', 'start'), (DLS, 'affected', '')],
     'Hammir Singh of the Sisodia branch, after raids from Kelwara, retook Chittor from Maldev Songara, who held it for the Delhi Sultanate, and restored the Guhila house in Mewar.', '西索迪亚支之哈米尔·辛格自凯尔瓦拉袭扰后，自为德里苏丹国守城之马尔德夫·松加拉手中收复奇托尔，复兴梅瓦尔之古希拉家族。', src=EB2, certainty='disputed'))
E(ev('Kumbha\'s victory over Mahmud Khalji (1437)', '孔巴胜马哈茂德·卡尔吉（1437年）', 'evt.battle', 1437, 1437, [(MEW, 'party', ''), (MLW, 'affected', '')],
     'Rana Kumbha invaded Malwa in support of Umar Khan, defeated Sultan Mahmud Khalji and took him captive; the Vijay Stambha at Chittor commemorates the victory.', '拉那·孔巴为支持乌马尔汗入侵摩腊婆，击败并俘获苏丹马哈茂德·卡尔吉；奇托尔之胜利塔纪念此役。', src='enwiki', certainty='disputed'))
E(ev('Siege of Chittorgarh (1533–1535)', '奇托尔之围（1533—1535年）', 'evt.siege', 1533, 1535, [(GJS, 'party', ''), (MEW, 'affected', '')],
     'Bahadur Shah of Gujarat besieged Chittor, withdrew for a ransom (1533) and returned to storm and sack it (1535), the second jauhar of Chittor.', '古吉拉特之巴哈杜尔沙围奇托尔，得赎金而退（1533年），复来攻破并洗劫之（1535年），奇托尔第二次自焚殉节。', src='enwiki'))
E(ev('Siege of Chittorgarh (1567–1568)', '奇托尔之围（1567—1568年）', 'evt.siege', 1567, 1568, [(MUG, 'party', ''), (MEW, 'affected', '')],
     'Akbar besieged Chittor while Udai Singh II withdrew to the hills; the fort fell on 23 February 1568 and the garrison and people were massacred.', '阿克巴围奇托尔，乌代·辛格二世退入山区；1568年2月23日城陷，守军与居民遭屠杀。', src=EB2, end_precision='exact'))
E(ev('Battle of Haldighati', '哈尔迪加蒂之战', 'evt.battle', 1576, 1576, [(MUG, 'party', ''), (MEW, 'party', '')],
     'A Mughal army under Man Singh of Amber defeated Maharana Pratap at the Haldighati pass (18 June 1576); Pratap withdrew to the hills and continued the war.', '阿梅尔之曼·辛格所率莫卧儿军于哈尔迪加蒂山口击败普拉塔普大君（1576年6月18日）；普拉塔普退入山区继续作战。', src='enwiki', **EX))
E(ev('Mughal–Mewar treaty of 1615', '1615年莫卧儿—梅瓦尔条约', 'evt.treaty', 1615, 1615, [(MUG, 'party', ''), (MEW, 'affected', 'end')],
     'Amar Singh I met Prince Khurram at Gogunda (February 1615): his heir Karan was to serve the emperor with 1,000 horse, Chittor was not to be refortified, and no marriage alliance was required.', '阿马尔·辛格一世于戈贡达会库拉姆王子（1615年2月）：其储君卡兰率千骑侍奉皇帝，不得重修奇托尔，免于联姻。', src=EB2, **EX))
E(ev('Rajput rebellion of 1708–1710', '1708—1710年拉其普特起事', 'evt.revolt', 1708, 1710, [(MEW, 'party', 'start'), (AMB, 'party', 'start'), (MWR, 'party', ''), (MUG, 'affected', '')],
     'Amar Singh II of Mewar, Ajit Singh of Marwar and Jai Singh II of Amber allied by marriages, drove Bahadur Shah I\'s governors from Jodhpur and Amber, won at Sambhar and were recognised in their kingdoms (1710).', '梅瓦尔之阿马尔·辛格二世、马尔瓦尔之阿吉特·辛格与阿梅尔之贾伊·辛格二世以联姻结盟，逐巴哈杜尔沙一世之总督出焦特布尔与阿梅尔，胜于桑巴尔，并获承认其王国（1710年）。', src=EB2))
for pid, en, zh, y, m, dd, nen, nzh in [
        (MEW, 'Treaty of Udaipur with the East India Company', '乌代布尔与东印度公司之条约', 1818, 1, 13, 'Maharana Bhim Singh accepted British protection and a tribute under the treaty of 13 January 1818.', '比姆·辛格玛哈拉那依1818年1月13日条约接受英国保护并纳贡。'),
        (MWR, 'Treaty of Jodhpur with the East India Company', '焦特布尔与东印度公司之条约', 1818, 1, 6, 'Man Singh of Marwar entered into a subsidiary alliance with the Company (6 January 1818).', '马尔瓦尔之曼·辛格与公司订立附属同盟（1818年1月6日）。'),
        (BIK, 'Treaty of Bikaner with the East India Company', '比卡内尔与东印度公司之条约', 1818, 3, 9, 'Surat Singh of Bikaner concluded a treaty of protection with the Company (9 March 1818; EB 1911: 9 May); British troops restored order.', '比卡内尔之苏拉特·辛格与公司订立保护条约（1818年3月9日；《大英百科全书》1911年版作5月9日）；英军恢复秩序。'),
        (AMB, 'Treaty of Jaipur with the East India Company', '斋浦尔与东印度公司之条约', 1818, 4, 2, 'Jagat Singh II accepted British protection and an annual tribute (2 April 1818).', '贾伽特·辛格二世接受英国保护与年贡（1818年4月2日）。'),
        (JAI, 'Treaty of Jaisalmer with the East India Company', '杰伊瑟尔梅尔与东印度公司之条约', 1818, 12, 12, 'Mulraj II concluded a treaty with the Company that left him the fort and gave protection from invasion (12 December 1818).', '穆尔拉杰二世与公司订约，保其城堡并免受入侵（1818年12月12日）。'),
        (BUN, 'Treaty of Bundi with the East India Company', '本迪与东印度公司之条约', 1818, 2, 10, 'Bishan Singh of Bundi made a subsidiary alliance with the Company (10 February 1818).', '本迪之比尚·辛格与公司订立附属同盟（1818年2月10日）。'),
        (KOT, 'Treaty of Kota with the East India Company', '科塔与东印度公司之条约', 1817, 12, 26, 'Kota, under the regent Zalim Singh, came under British protection (26 December 1817).', '摄政扎利姆·辛格当政之科塔受英国保护（1817年12月26日）。')]:
    if pid:
        E(ev(en, zh, 'evt.treaty', y, y, [(pid, 'party', 'end')], nen, nzh, src=EB2, start_month=m, start_day=dd, **EX))
# Amber
E(ev('Bharmal\'s submission to Akbar', '巴尔马尔归附阿克巴', 'evt.treaty', 1562, 1562, [(MUG, 'party', ''), (AMB, 'affected', 'end')],
     'Bharmal met Akbar at Sanganer and gave him his daughter in marriage at Sambhar (January 1562); his sons and grandson Man Singh entered imperial service.', '巴尔马尔于桑加内尔会阿克巴，并于桑巴尔以女嫁之（1562年1月）；其诸子与孙曼·辛格入帝国效力。', src=EB2, **EX))
E(ev('Battle of Gangwana', '甘格瓦纳之战', 'evt.battle', 1741, 1741, [(MWR, 'party', ''), (AMB, 'party', '')],
     'Bakht Singh of Marwar attacked Jai Singh II\'s army at Gangwana (June 1741); after heavy losses on both sides the wounded Bakht Singh withdrew.', '马尔瓦尔之巴赫特·辛格于甘格瓦纳攻贾伊·辛格二世之军（1741年6月）；双方伤亡惨重，负伤之巴赫特·辛格撤退。', src='enwiki', **EX))
E(ev('Battle of Lalsot', '拉尔索特之战', 'evt.battle', 1787, 1787, [(GWL, 'party', ''), (AMB, 'party', ''), (MWR, 'party', '')],
     'The armies of Jaipur and Jodhpur held Mahadji Scindia\'s army under de Boigne at Lalsot (Tunga) and forced it to retreat (July 1787).', '斋浦尔与焦特布尔之军于拉尔索特（通加）挡住德博瓦涅所率马哈德吉·辛迪亚之军，迫其撤退（1787年7月）。', src='enwiki', **EX))
# Marwar
E(ev('Rao Chunda\'s capture of Mandore', '春达王取曼多尔', 'evt.invasion', 1395, 1396, [(MWR, 'party', 'start')],
     'Rao Chunda made Mandore, received in dowry from the Parihars, his capital (1395) and repelled Zafar Khan of Gujarat\'s siege (1396).', '春达王以帕里哈尔所陪嫁之曼多尔为都（1395年），并击退古吉拉特扎法尔汗之围（1396年）。', src=EB2, certainty='disputed'))
E(ev('Battle of Sammel', '萨梅尔之战', 'evt.battle', 1544, 1544, [(SUR, 'party', ''), (MWR, 'party', ''), (BIK, 'party', 'start')],
     'Sher Shah defeated Maldeo\'s army at Sammel (January 1544) after sowing distrust among his commanders; Kalyan Mal was restored at Bikaner.', '舍尔沙离间马尔德奥诸将后于萨梅尔败其军（1544年1月）；卡里安·马尔复位于比卡内尔。', src='enwiki', start_precision='exact', end_precision='exact'))
E(ev('Mughal conquest of Marwar', '莫卧儿征服马尔瓦尔', 'evt.invasion', 1576, 1581, [(MUG, 'party', ''), (MWR, 'affected', 'end')],
     'After Haldighati Mughal armies drove Chandrasen from Bhadrajun (1576); he fought on from the hills until his death (January 1581), when Marwar was annexed.', '哈尔迪加蒂之战后莫卧儿军逐昌德拉森出巴德拉琼（1576年）；其于山区坚持作战至卒（1581年1月），马尔瓦尔遂被兼并。', src='enwiki'))
E(ev('Rathore rebellion (1679–1707)', '拉索尔叛乱（1679—1707年）', 'evt.revolt', 1679, 1707, [(MWR, 'party', 'start'), (MUG, 'affected', ''), (MEW, 'party', '')],
     'Durgadas Rathore and the Marwar nobles fought for the infant Ajit Singh against Aurangzeb\'s annexation, with Mewar until 1681, and took Jodhpur on 12 March 1707.', '杜尔加达斯·拉索尔与马尔瓦尔贵族为幼主阿吉特·辛格反抗奥朗则布之兼并，1681年前得梅瓦尔相助，1707年3月12日取焦特布尔。', src=EB2))
E(ev('Battle of Merta (1790)', '梅尔塔之战（1790年）', 'evt.battle', 1790, 1790, [(GWL, 'party', ''), (MWR, 'affected', '')],
     'De Boigne\'s brigades for Mahadji Scindia routed the Rathore army at Merta (10 September 1790); Vijay Singh ceded Ajmer and agreed to a tribute.', '德博瓦涅为马哈德吉·辛迪亚所率旅团于梅尔塔击溃拉索尔军（1790年9月10日）；维贾伊·辛格割阿杰梅尔并同意纳贡。', src='enwiki', certainty='disputed', **EX))
# Bikaner and Jaisalmer
E(ev('Battle of Ratisar', '拉蒂萨尔之战', 'evt.battle', 1534, 1534, [(BIK, 'party', ''), (MUG, 'affected', '')],
     'Rao Jait Singh routed a night attack of Kamran Mirza\'s army, which had taken the fort of Bikaner, at Ratisar.', '贾伊特·辛格王于拉蒂萨尔击溃已取比卡内尔堡之卡姆兰·米尔扎军之夜袭。', src='enwiki', certainty='disputed'))
E(ev('Maldeo\'s conquest of Bikaner', '马尔德奥征服比卡内尔', 'evt.annexation', 1542, 1542, [(MWR, 'party', ''), (BIK, 'affected', 'end')],
     'Maldeo of Marwar invaded Bikaner, killed Rao Jait Singh and annexed the kingdom; Kalyan Mal fled to Sirsa and sought Sher Shah\'s help.', '马尔瓦尔之马尔德奥入侵比卡内尔，杀贾伊特·辛格王并兼并其国；卡里安·马尔逃往锡尔萨，求舍尔沙援助。', src='enwiki'))
E(ev('Akbar\'s durbar at Nagaur (1570)', '阿克巴纳高尔朝会（1570年）', 'evt.treaty', 1570, 1570, [(MUG, 'party', ''), (BIK, 'affected', 'end'), (JAI, 'affected', 'end')],
     'At Nagaur Kalyan Mal of Bikaner and Rawal Harraj of Jaisalmer submitted to Akbar and gave him daughters in marriage; Rai Singh of Bikaner entered imperial service.', '比卡内尔之卡里安·马尔与杰伊瑟尔梅尔之拉瓦尔哈尔拉杰于纳高尔归附阿克巴并以女嫁之；比卡内尔之拉伊·辛格入帝国效力。', src=EB2))
E(ev('Siege of Bikaner (1739–1740)', '比卡内尔之围（1739—1740年）', 'evt.siege', 1739, 1740, [(MWR, 'party', ''), (BIK, 'party', ''), (AMB, 'party', '')],
     'Abhai Singh of Marwar besieged Bikaner; Jai Singh II marched on Jodhpur in Bikaner\'s support, and the Rana of Mewar mediated a treaty.', '马尔瓦尔之阿拜·辛格围比卡内尔；贾伊·辛格二世进军焦特布尔以援比卡内尔，梅瓦尔拉那调停订约。', src='enwiki'))
E(ev('Siege of Jaisalmer (c. 1299)', '杰伊瑟尔梅尔之围（约1299年）', 'evt.siege', 1294, 1299, [(DLS, 'party', ''), (JAI, 'affected', 'phase')],
     'Alauddin Khalji\'s army, provoked by a Bhati raid on a treasure caravan, besieged Jaisalmer; the women committed jauhar and the fort was taken and left deserted for some years (EB 1911: 1294).', '巴蒂人劫掠财宝商队，激怒阿拉丁·卡尔吉，其军围杰伊瑟尔梅尔；妇女自焚殉节，城堡被取并荒废数年（《大英百科全书》1911年版作1294年）。', src=EB2, certainty='disputed'))
# Bundi and Kota
if not A5:
    E(ev('Siege of Ranthambore (1568–1569)', '兰塔姆博尔之围（1568—1569年）', 'evt.siege', 1568, 1569, [(MUG, 'party', ''), (BUN, 'affected', 'end')],
         'Akbar besieged Ranthambore, held by Surjan Singh of Bundi for Mewar; Surjan surrendered the fort (1569) on terms and became a Mughal vassal with the title rao raja.', '阿克巴围本迪之苏尔詹·辛格为梅瓦尔所守之兰塔姆博尔；苏尔詹议和献堡（1569年），成为莫卧儿藩属并获拉奥·罗阇称号。', src=EB2))
E(ev('Jai Singh II\'s intervention in Bundi', '贾伊·辛格二世干预本迪', 'evt.succession', 1729, 1730, [(AMB, 'party', ''), (BUN, 'affected', '')],
     'Jai Singh II, quarrelling with Budh Singh over the legitimacy of his nephew Bhawani Singh, drove him from Bundi and set up his kinsman Dalel Singh.', '贾伊·辛格二世因其甥巴瓦尼·辛格之合法性与布德·辛格交恶，逐之出本迪，立其族人达莱尔·辛格。', src='enwiki', certainty='disputed'))
E(ev('Umaid Singh\'s recovery of Bundi', '乌麦德·辛格收复本迪', 'evt.restoration', 1748, 1748, [(BUN, 'party', 'phase'), (MRT, 'party', ''), (AMB, 'affected', '')],
     'Budh Singh\'s son Umaid Singh, with the help of Malhar Rao Holkar, recovered Bundi from Jaipur\'s nominee Dalel Singh.', '布德·辛格之子乌麦德·辛格借马尔哈尔·拉奥·霍尔卡之助，自斋浦尔所立之达莱尔·辛格手中收复本迪。', src='enwiki', certainty='disputed'))
E(ev('Battle of Bhatwara', '巴特瓦拉之战', 'evt.battle', 1761, 1761, [(KOT, 'party', ''), (AMB, 'party', '')],
     'The army of Kota, led by Zalim Singh Jhala, defeated Madho Singh I of Jaipur, who had invaded Kota, at Bhatwara.', '扎利姆·辛格·贾拉所率科塔军于巴特瓦拉击败入侵科塔之斋浦尔马多·辛格一世。', src='enwiki', certainty='disputed'))
# Alwar
E(ev('Pratap Singh\'s seizure of Alwar', '普拉塔普·辛格取阿尔瓦尔', 'evt.independence', 1775, 1775, [(ALW, 'party', 'start'), (AMB, 'affected', '')],
     'Pratap Singh Naruka took possession of the fort of Alwar from Bharatpur\'s garrison and renounced his allegiance to Jaipur, founding the state of Alwar.', '普拉塔普·辛格·纳鲁卡自珀勒德布尔守军手中取阿尔瓦尔堡，并弃对斋浦尔之效忠，建阿尔瓦尔邦。', src=EB2, certainty='disputed'))
E(ev('Battle of Laswari', '拉斯瓦里之战', 'evt.battle', 1803, 1803, [(GWL, 'affected', ''), (ALW, 'party', 'phase')],
     'Lake\'s army, with Bakhtawar Singh of Alwar as an ally, destroyed Scindia\'s last regular brigades at Laswari (1 November 1803); Alwar then made a treaty of alliance with the Company.', '莱克之军以阿尔瓦尔之巴赫塔瓦尔·辛格为盟友，于拉斯瓦里歼灭辛迪亚最后之正规旅团（1803年11月1日）；阿尔瓦尔随后与公司订立同盟条约。', src=EB2, **EX))
E(ev('Alwar engagement of 1811', '1811年阿尔瓦尔约定', 'evt.treaty', 1811, 1811, [(ALW, 'party', 'end')],
     'After Bakhtawar Singh\'s armed intervention in Jaipur, a new engagement forbade him political intercourse with other states without British consent.', '巴赫塔瓦尔·辛格武力干预斋浦尔后，新约定禁止其未经英国同意与他邦往来。', src=EB2, certainty='disputed'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Sirohi', '锡罗希', 1405, 1823, 'defer', MEW,
   'The Deora Chauhan state of Sirohi (traditional start c. 1405; British treaty 1823): reduced to vassals by Kumbha of Mewar, at war with Akbar under Surtan (1583) and then a Mughal tributary, later claimed by Jodhpur as a dependency (EB 1911: the pretensions of Jodhpur to suzerainty disallowed in 1817); its own wars and treaties could not be dated from the sources read (S151 C126 test; S167)',
   '锡罗希之德奥拉乔汉邦（传统起始约1405年；1823年英国条约）：为梅瓦尔孔巴降为藩属，苏尔坦时与阿克巴交战（1583年），后为莫卧儿纳贡者，又为焦特布尔主张为属邦（《大英百科全书》1911年版：1817年否认焦特布尔之宗主主张）；据所读资料无法确定其自主战和之年代（S151 C126检验；S167）', src=EB2)
XC('Karauli', '卡劳利', 1348, 1818, 'defer', AMB,
   'The Jadon state of Karauli (traditional start 1348; British treaty 1817–1818): Mughal mansabdars from Akbar, Maratha tributaries in the 18th century; no period of its own wars and treaties could be dated from the sources read (S151 C126 test; S167)',
   '卡劳利之贾敦邦（传统起始1348年；1817—1818年英国条约）：自阿克巴起为莫卧儿曼萨布达尔，18世纪为马拉塔纳贡者；据所读资料无法确定其自主战和之时期（S151 C126检验；S167）', src=EB2)
XC('Dungarpur and Banswara (Vagad)', '栋格尔布尔与班斯瓦拉（瓦加德）', 1358, 1818, 'i5_v3', MEW,
   'The Guhila houses of Vagad: Dungarpur, founded towards the end of the 14th century by Rawal Bir Singh, divided with Banswara after Rawal Udai Singh of Bagar fell at Khanwa (1527); vassals of Mewar, then dependencies of the Moguls and Mahrattas in turn, British treaties 1818 (EB 1911); Jagat Singh I of Mewar attacked Dungarpur for enlisting in the mansabdari (enwiki): no lasting period of their own external action (S151 C126 test; S167)',
   '瓦加德之古希拉诸家：栋格尔布尔，14世纪末拉瓦尔比尔·辛格所建，巴加尔之拉瓦尔乌代·辛格殁于坎瓦（1527年）后与班斯瓦拉分立；先为梅瓦尔藩属，后先后为莫卧儿与马拉塔之属邦，1818年英国条约（《大英百科全书》1911年版）；梅瓦尔之贾伽特·辛格一世因栋格尔布尔入曼萨布达尔制而攻之（英文维基）：无持久之自主对外行动（S151 C126检验；S167）', src=EB2)
XC('Pratapgarh (Deoliya)', '普拉塔普加尔（德奥利亚）', 1425, 1818, 'i5_v3', MEW,
   'The Sisodia offshoot of Deoliya and Pratapgarh (traditional start 1425): a branch of the Mewar house, then a Mughal and Maratha tributary until the British treaty (1818) (EB 1911, the Mewar residency): no lasting period of its own external action (S151 C126 test; S167)',
   '德奥利亚与普拉塔普加尔之西索迪亚旁支（传统起始1425年）：梅瓦尔家族之一支，后为莫卧儿与马拉塔之纳贡者，至英国条约（1818年）（《大英百科全书》1911年版，梅瓦尔驻节区）：无持久之自主对外行动（S151 C126检验；S167）', src=EB2)
XC('Kishangarh', '基尚加尔', 1609, 1818, 'i5_v3', MWR,
   'Founded under Akbar and Jahangir as a Mughal grant to Kishan Singh, a younger son of the raja of Jodhpur (EB 1911); after 1707 a small state in the orbit of Jodhpur and Jaipur, first in treaty with the British in 1818: as Kota under R2 a, but no own wars and treaties of the house are recorded in the sources read (S151 C126 test; S167)',
   '阿克巴与贾汉吉尔时作为莫卧儿封赐授予焦特布尔罗阇幼子基尚·辛格而建（《大英百科全书》1911年版）；1707年后为焦特布尔与斋浦尔势力范围内之小邦，1818年始与英国订约：依R2 a同科塔，然所读资料未载其家族自主战和（S151 C126检验；S167）', src=EB2)
XC('Dholpur, Jhalawar and Tonk', '多尔布尔、贾拉瓦尔与栋格', 1806, 1838, 'i2_t3', 'P00859',
   'States created by the British: Dholpur given to the rana of Gohad in exchange for Gohad (1806), Tonk granted to the Pindari leader Amir Khan on his submission (1817), Jhalawar carved out of Kota for the descendants of Zalim Singh (1838) (EB 1911) (S151 C126 test; S167)',
   '英国所设诸邦：多尔布尔授予戈哈德拉那以换戈哈德（1806年），栋格授予归顺之品达里首领阿米尔汗（1817年），贾拉瓦尔自科塔析出予扎利姆·辛格之后裔（1838年）（《大英百科全书》1911年版）（S151 C126检验；S167）', src=EB2)
if not A2:
    XC('Kachhwaha chiefs of Dhundhar', '敦达尔之卡奇瓦哈首领', 1028, 1562, 'i5_v3', AMB,
       'The Kachhwaha chiefs of Dausa, Khoh and Amber from the traditional founder Dulha Rai (c. 1028) to Bharmal: feudatories of the Chahamanas in the tradition, tributaries and vassals of Mewar under Kumbha and Sanga, under Sur suzerainty and giving hostages to the Mughal governor of Mewat (1558), before the submission to Akbar (1562) (S167 D2 b)',
       '自传统始祖杜尔哈·拉伊（约1028年）至巴尔马尔之道萨、科赫与阿梅尔卡奇瓦哈首领：传统中为乔汉之藩属，孔巴与桑伽时为梅瓦尔之纳贡者与藩属，受苏尔宗主并向梅瓦特莫卧儿总督交出人质（1558年），至归附阿克巴（1562年）（S167 D2 b）', src=EB2)
if not A6:
    XC('Kota State', '科塔土邦', 1631, 1817, 'i5_v3', BUN,
       'The Hada state of Kota, made a separate watan jagir for Madho Singh by Shah Jahan (1631) and a Mughal mansabdari house to the 18th century, then under the regent Zalim Singh (from 1771) until the British treaty (1817): treated as a Mughal grant whose 18th-century wars (Bhatwara, 1761) do not make a lasting independent period (S151 C125 test; S167 D6 b)',
       '科塔之哈达邦，沙贾汗以之为马多·辛格之单独世袭封地（1631年），至18世纪为莫卧儿曼萨布达尔家族，后处摄政扎利姆·辛格下（1771年起）至英国条约（1817年）：视为莫卧儿封赐，其18世纪之战（巴特瓦拉，1761年）不构成持久独立时期（S151 C125检验；S167 D6 b）', src=EB2)
if not A7:
    XC('Alwar State (before 1811)', '阿尔瓦尔土邦（1811年前）', 1775, 1811, 'defer', AMB,
       'The Naruka state of Alwar from Pratap Singh\'s seizure of the fort and break with Jaipur (1775) to the engagement of 1811: deferred to the successor states (S3-G04-B16) for comparison with Bharatpur and the other 18th-century states (S151 C126 test; S167 D7 b)',
       '自普拉塔普·辛格取堡并与斋浦尔决裂（1775年）至1811年约定之纳鲁卡阿尔瓦尔邦：留待继承国批次（S3-G04-B16）与珀勒德布尔等18世纪诸邦比较（S151 C126检验；S167 D7 b）', src=EB2)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s167_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10): the Mughal dependency gaps
AD = [('Mewar under the Mughals', '莫卧儿治下之梅瓦尔', 1615, 1708, MEW,
       'The dependency gap of the Kingdom of Mewar: the maharanas as Mughal vassals after the treaty of 1615 (R2 a), with Raj Singh\'s war of 1679–1681 (S167).',
       '梅瓦尔王国之依附中断：1615年条约后诸玛哈拉那为莫卧儿藩属（R2 a），其间有拉杰·辛格1679—1681年之战（S167）。'),
      ('Marwar under the Mughals', '莫卧儿治下之马尔瓦尔', 1581, MWR_R, MWR,
       'The dependency gap of the Kingdom of Marwar: direct rule (1581–1583), then the Rathore rajas as Mughal vassals (R2 a)' + (', and direct occupation from 1679 to 1707 against the Rathore war (S167 D4 a).' if A4 else ' (S167 D4 b).'),
       '马尔瓦尔王国之依附中断：直接统治（1581—1583年），其后拉索尔诸罗阇为莫卧儿藩属（R2 a）' + ('，1679至1707年直接占领以对抗拉索尔战争（S167 D4 a）。' if A4 else '（S167 D4 b）。')),
      ('Bikaner under the Mughals', '莫卧儿治下之比卡内尔', 1570, 1707, BIK,
       'The dependency gap of Bikaner State: the rajas as Mughal generals after the submission at Nagaur (1570) (R2 a; S167).', '比卡内尔土邦之依附中断：纳高尔归附（1570年）后诸罗阇为莫卧儿将领（R2 a；S167）。'),
      ('Jaisalmer under the Mughals', '莫卧儿治下之杰伊瑟尔梅尔', 1570, 1707, JAI,
       'The dependency gap of the Kingdom of Jaisalmer: the rawals as Mughal vassals after the submission at Nagaur (1570) (R2 a; S167).', '杰伊瑟尔梅尔王国之依附中断：纳高尔归附（1570年）后诸拉瓦尔为莫卧儿藩属（R2 a；S167）。')]
if A2:
    AD.append(('Amber under the Mughals', '莫卧儿治下之阿梅尔', 1562, 1708, AMB,
               'The dependency gap of the Kingdom of Amber: the Kachhwaha rajas as Mughal generals and governors after Bharmal\'s submission (1562) (R2 a; S167 D2 a).', '阿梅尔王国之依附中断：巴尔马尔归附（1562年）后卡奇瓦哈诸罗阇为莫卧儿将领与总督（R2 a；S167 D2 a）。'))
if not A5:
    AD.append(('Bundi under the Mughals', '莫卧儿治下之本迪', 1569, 1707, BUN,
               'The dependency gap of Bundi State: the Hada rajas as Mughal vassals after the surrender of Ranthambore (1569), with Kota granted apart (1631) (R2 a; S167 D5 b).', '本迪土邦之依附中断：献兰塔姆博尔（1569年）后哈达诸罗阇为莫卧儿藩属，科塔另赐（1631年）（R2 a；S167 D5 b）。'))
for name_en, name_zh, s, e, native, note_en, note_zh in AD:
    d.add_administration(name_en=name_en, name_zh=name_zh, type='protectorate', start=s, end=e, admin_polity_ids=MUG,
                         native_polity_id=native, present_day_codes='IND', certainty='disputed', source='enwiki;' + EBS, note_en=note_en, note_zh=note_zh)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk: v0.21 has no polygons for the Rajput states (checked 2026-11-16); none set

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchor compared: #6 Western Qin (typical small state)
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;' + EBS, rated_on=DATE, **f)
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
print('S167 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
