"""S163 — S3-G04-B10b: the Northeast, 1228–1835. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S163-G04-B10b.md. Template: changes/S162_G04_B10a.py. South Asia Rules R1–R7 a (standards v1.49).
B10 was split by Xuhui in S162 (W6): B10a applied in S162; B10b here.

Batch: the Ahom Kingdom (P01380), the Manipur Kingdom (P01391) and the Tripura Kingdom (P00694); adds: the Chutia kingdom, the
Dimasa Kingdom and the Jaintia Kingdom (S151 C106–C108); tests: Paṭṭikera (C073, D8) and the Sylhet kingdoms (C109: Gour, Laur, Ita,
Taraf, Pratapgarh, recorded) with the Koch principality of Khaspur (recorded).
Administrations (W10): Burmese and Mughal occupations; Assam, Manipur, Tripura, Cachar and Jaintia under the British.

Switches (recommendation first; see the report):
  D1 Ahom Kingdom, end: 'a' 1822 (Chandrakanta Singha's defeat at Assam Chokey; the Burmese governor Mingimaha Tilowa made Assam a
     province of Ava; "Nominal end: 1826") | 'b' 1826 (Treaty of Yandabo, legacy).
  D2 Manipur Kingdom, start: 'a' c. 1110 (Loiyumba's constitution, the chronicle's founder, a narrative tradition, v1.16; tier B) |
     'b' 1467 (Kyamba, from whom the chronicle is regular; "Traditional (nominal) start: c. 1110").
  D3 Manipur Kingdom, second span: 'a' 1826–1834 (from 1834 Britain decided Manipur's foreign affairs in fact: the Kabaw Valley
     agreement made with Burma over the raja's head, a political agent from 1835, successions settled by the British: I2 T1/T2) |
     'b' 1826–1891 (legacy: independence under British guarantee until the Anglo-Manipur War).
  D4 Tripura Kingdom, Shamsher Gazi: 'a' a gap 1748–1760 (Gazi, a Bengal zamindar, held Udaipur through a puppet raja: an outsider's
     choice, I5 V1) | 'b' no gap (Lakshman Manikya of the house reigned; Gazi the effective ruler).
  D5 Tripura Kingdom, end: 'a' 1809 (the Company installed Durga Manikya; "since 1808 each successive ruler has received investiture
     from the British government", EB 1911: R7 a T2/V1) | 'b' 1761 (Lieutenant Mathews' expedition and the Nawab's choice of Balaram
     Manikya).
  D6 Dimasa Kingdom, start: 'a' c. 1490 (the war in which the Ahoms sued the Dimasa king for peace, the first record of the kingdom
     acting as a state) | 'b' 1520 (Khorapha's victory coin, the first named king).
  D7 Jaintia Kingdom, end: 'a' 1824 (the raja's agreement with David Scott to deal only with the British: R7 a T1; "Nominal end:
     1835") | 'b' 1835 (annexation).
  D8 Paṭṭikera (S151 C073): 'a' record i4 (one king on one copper plate, a principality "confined to a small portion of Tippera",
     EI 27) | 'b' add as a polity, c. 1203–1220, tier B.

Run from the repo root:  python changes/S163_G04_B10b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S163_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S163')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
AHO, MAN, TRI = 'P01380', 'P01391', 'P00694'
LEGACY = [AHO, MAN, TRI]
KOC, HAJ, BEN, MUG, BSU, KON, TOU, RTOU, MMAO, UK, INDU, MRU = ('P00771', 'P01716', 'P00656', 'P00782', 'P01389', 'P00887', 'P00746',
                                                               'P01608', 'P01604', 'P00859', 'P01122', 'P00709')
TAG = ('S3-G04-B10b (S163): ', 'S3-G04-B10b（S163）：')
AH_E = 1822 if A1 else 1826
MN_S = 1110 if A2 else 1467
MN_E2 = 1834 if A3 else 1891
TR_E = 1809 if A5 else 1761
DM_S = 1490 if A6 else 1520
JT_E = 1824 if A7 else 1835

# ------------------------------------------------------------------ sources
for args in [
        ('eb1911_assam', 'Encyclopaedia Britannica, 11th ed. (1911), "Assam" (history section) (read at en.wikisource)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Assam', DATE,
         'Read: the province maintained an uncertain independence until the Burmese invasion and its cession to the British in 1826; Mir Jumla\'s invasion (1660–1662) ended in famine and sickness; the Burmese deposed the rajah and made Assam a dependency of Ava; after the treaty of February 1826 Assam remained a British possession; Upper Assam conferred on Purandar Singh (1832/1833) and reunited with British territory in 1838'),
        ('eb1911_ahom', 'G. A. Grierson, "Ahom", Encyclopaedia Britannica, 11th ed. (1911) (read at en.wikisource)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Ahom', DATE,
         'Read: under Su-ka-pha the Ahoms invaded Assam in 1228; for a century and a half they ruled a small territory in the Lakhimpur and Sibsagar districts; in Aurangzeb\'s time they held the whole valley from Sadiya to near Goalpara; height under Rudra Singh (from 1695); the Burmese, called in by a faction, established their power over the valley until expelled by the British (1824–1825); the buranji chronicles were written up from time to time'),
        ('eb1911_manipur', 'Encyclopaedia Britannica, 11th ed. (1911), "Manipur" (read at en.wikisource)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Manipur', DATE,
         'Read: first relations with the British in 1762, when the raja asked aid against a Burmese invasion and a treaty was made; little contact until the Burmese war of 1824, when the Burmese were expelled; disputed successions; the 1891 expedition, after which the state was preserved under a child raja and administered under British supervision'),
        ('eb1911_cachar', 'Encyclopaedia Britannica, 11th ed. (1911), "Cachar" (read at en.wikisource)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Cachar', DATE,
         'Read: the Kachari rulers were driven out of the Assam valley by the Ahoms in 1536 and from the North Cachar Hills in 1706, and settled in Cachar early in the 18th century; the Burmans threatened the raja at the close of the 18th century; the British obtained the territory under treaty on the death of the last raja without heir (1830); the North Cachar principality was taken over in 1854'),
        ('eb1911_tippera', 'Encyclopaedia Britannica, 11th ed. (1911), "Hill Tippera" (read at en.wikisource)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Hill_Tippera', DATE,
         'Read: the recorded history of the state begins in 1407, after the traditional period of the Rajmala; the Mughals obtained a footing only at the beginning of the 17th century; in 1765 the parts of Tippera on the Mughal rent-roll came under British rule; since 1808 each successive ruler has received investiture from the British government'),
        ('ei27_mehar', 'Epigraphia Indica 27 (1947–1948), the Mehar plate of Damodaradeva (Saka 1156), discussing the Mainamati plate of Ranavankamalla Harikaladeva (read at jainqq.org)', 'https://jainqq.org/explore/032581/257', DATE,
         'Read: Harikaladeva\'s Mainamati plate was issued in the 17th year of his reign, Saka 1141 (A.D. 1218/1219); he was at least a contemporary of the Deva king Vasudeva; the city of Pattikera with the Mainamati (Lalmai) hills lay close to the early Deva kingdom; "his rule would seem to have been confined to a small portion of Tippera"; a "local chieftain like ... Harikaladeva"'),
        ('gait_jaintia', 'E. A. Gait, "Some notes on Jaintia history", Journal of the Asiatic Society of Bengal 64 (1895), pp. 242–248 (read through a search extract)', 'https://biostor.org/reference/280048', DATE,
         'Read through a search extract: Jaintia was an independent state up to 1835; the kings had a mint early; Nara Narayana defeated the raja of Jaintia; dated coins of the 18th century (Saka 1696–1712); the list of kings includes Dhan Manik, Jasa Manik and Sundar Ray'),
        ('kamei_manipur', 'Gangmumei Kamei, "Emergence of Manipur in historical perspective", The Sangai Express (21 October 2024) (read through a search extract)', 'https://www.thesangaiexpress.com/Encyc/2024/10/21/Gangmumei-KameiTreaty-of-Yandabu-and-Maharaja-Gambhir-SinghThe-treaty-of-Yandabu-recognized-the-independen.html', DATE,
         'Read through a search extract: the Treaty of Yandabo recognised the independence of Manipur, guaranteed by the British; Gambhir Singh ruled 1825–1834; the agreement on the transfer of Jiribam (1833) regulated Anglo-Manipur relations until 1891; Lord William Bentinck ordered the transfer of the Kabaw valley to Burma, carried out on 9 January 1834, the day of Gambhir Singh\'s death'),
        ('sangai_cachar', '"The rise and fall of glorious Cachari kingdom", The Sangai Express (23 May 2019) (read through a search extract)', 'https://www.thesangaiexpress.com/Encyc/2019/5/23/Contd-from-previous-issueThe-Cacharis-were-therefore-compelled-to-be-satisfied-with-North-Cachar-Hills-and-Cachar-plains-as-their-sole-possession-After-the-arrival-of-Cacharis-in-the-Barak-Valley-.html', DATE,
         'Read through a search extract: Marjit Singh of Manipur invaded Cachar in 1818 and Govindachandra fled to the North Cachar Hills; the Cachar plains fell to the Manipuris; a treaty was made between David Scott and the raja on 6 March 1824'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places, languages, peoples, religions, titles)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.charaideo', 'Charaideo', '查莱碉', 'Charaideo (Sivasagar)', '查莱碉（锡布萨格尔）', 'IND', '26.9419', '94.8761', 'Q5073874', 'First settled capital of the Ahom kings (from 1253) and their burial ground (maidams)', '阿洪诸王首个定居之都（1253年起）及其陵墓群（土冢）'),
        ('place.garhgaon', 'Garhgaon', '加尔冈', 'Garhgaon (Sivasagar)', '加尔冈（锡布萨格尔）', 'IND', '26.9355', '94.7443', 'Q4887014', 'Ahom capital from Suklenmung (1540) to Gadadhar Singha; taken by Chilarai (1562) and Mir Jumla (1662)', '自苏克伦蒙（1540年）至加达塔尔·辛哈之阿洪都城；为奇拉莱（1562年）与米尔·朱木拉（1662年）所陷'),
        ('place.rangpur_assam', 'Rangpur', '朗布尔', 'Sivasagar', '锡布萨格尔', 'IND', '26.9889', '94.639', 'Q1284453', 'Ahom capital founded by Rudra Singha (1707), the present Sivasagar; not the Rangpur of Bengal', '鲁德拉·辛哈所建之阿洪都城（1707年），即今锡布萨格尔；非孟加拉之朗布尔'),
        ('place.jorhat', 'Jorhat', '焦尔哈德', 'Jorhat', '焦尔哈德', 'IND', '26.75', '94.22', 'Q1937201', 'Last Ahom capital, from Gaurinath Singha (1794)', '阿洪末代都城，自高里纳特·辛哈（1794年）起'),
        ('place.kangla', 'Kangla', '康拉', 'Kangla Fort (Imphal)', '康拉堡（因帕尔）', 'IND', '24.808', '93.94', 'Q12060953', 'Royal seat of the Meitei kings on the Imphal river', '因帕尔河畔梅泰诸王之王宫'),
        ('place.agartala', 'Agartala', '阿加尔塔拉', 'Agartala', '阿加尔塔拉', 'IND', '23.8314', '91.2869', 'Q170454', 'Seat of the Tripura kings at Old Agartala from Krishna Manikya (1760), moved to the present town in 1838', '克里希纳·马尼基亚（1760年）起特里普拉诸王驻旧阿加尔塔拉，1838年迁今城'),
        ('place.sadiya', 'Sadiya', '萨地亚', 'Sadiya', '萨地亚', 'IND', '27.83', '95.67', 'Q7397977', 'Sadhayapuri, seat of the Chutia kings; later the Ahom frontier post of the Sadiyakhowa Gohain', '萨达亚普里，楚蒂亚诸王之驻地；后为阿洪萨地亚镇守官之边镇'),
        ('place.dimapur', 'Dimapur', '迪马普尔', 'Dimapur', '迪马普尔', 'IND', '25.9092', '93.7266', 'Q867111', 'Walled brick capital of the Dimasa kings until the Ahom capture (1536)', '迪马萨诸王之砖砌城垣都城，至阿洪攻陷（1536年）'),
        ('place.maibang', 'Maibang', '迈邦', 'Maibang', '迈邦', 'IND', '25.2953', '93.1394', 'Q2563522', 'Capital of the Dimasa kings in the North Cachar Hills from Nirbhay Narayan (1558)', '自尼尔巴耶·那罗延（1558年）起北卡恰尔山区之迪马萨都城')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
for pid_, en, zh, men, mzh, cc, lat, lon, nen, nzh in [
        ('place.khaspur', 'Khaspur', '卡斯布尔', 'Khaspur (Cachar)', '卡斯布尔（卡恰尔）', 'IND', '24.86', '92.86', 'Capital of the Koch principality of Cachar and, from 1745, of the Dimasa kings (hand point)', '卡恰尔科奇公国之都，1745年起为迪马萨诸王之都（手定坐标）'),
        ('place.jaintiapur', 'Jaintiapur', '贾因蒂亚布尔', 'Jaintiapur (Sylhet)', '贾因蒂亚布尔（锡尔赫特）', 'BGD', '25.135', '92.12', 'Jaintia Rajbari, winter capital of the Jaintia kings on the plains (hand point)', '贾因蒂亚王宫，贾因蒂亚诸王平原之冬都（手定坐标）'),
        ('place.nartiang', 'Nartiang', '纳尔蒂昂', 'Nartiang (West Jaintia Hills)', '纳尔蒂昂（西贾因蒂亚山）', 'IND', '25.567', '92.209', 'Summer seat of the Jaintia kings in the hills, with the Durga temple and the megaliths (hand point)', '贾因蒂亚诸王山中之夏都，有杜尔迦神庙与巨石群（手定坐标）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon)
d.set_term('places', 'place.udaipur_udaipur', lat='23.5389', lon='91.4917', wikidata='Q2248438', modern_en='Udaipur (Tripura)', modern_zh='乌代普尔（特里普拉）',
           note_en='Rangamati on the Gomati, capital of the Tripura kings from Ratna Manikya I, renamed Udaipur after Udai Manikya; not the Udaipur of Mewar',
           note_zh='戈默蒂河畔之兰加马蒂，自罗德那·马尼基亚一世起为特里普拉诸王之都，以乌代·马尼基亚之名改称乌代普尔；非梅瓦尔之乌代布尔',
           source=W, reason='coordinates and QID from the English Wikipedia API (Udaipur, Tripura; S163)')
for args in [dict(id='lang.ahom', en='Ahom', zh='阿洪语', parent='lang.tai_kadai', level='language', iso639_3='aho', glottocode='ahom1240', note_en='The Tai language of the Ahom court and the buranji chronicles', note_zh='阿洪宫廷与编年史所用之泰语'),
             dict(id='lang.meitei', en='Meitei (Manipuri)', zh='梅泰语（曼尼普尔语）', parent='lang.sino_tibetan', level='language', iso639_3='mni', glottocode='mani1292'),
             dict(id='lang.dimasa', en='Dimasa', zh='迪马萨语', parent='lang.sino_tibetan', level='language', iso639_3='dis', glottocode='dima1251'),
             dict(id='lang.pnar', en='Pnar (Jaintia)', zh='普纳尔语（贾因蒂亚语）', parent='lang.austroasiatic', level='language', iso639_3='pbv', glottocode='pnar1238')]:
    d.add_term('languages', source=W, **args)
for args in [dict(id='eth.ahom', en='Ahom', zh='阿洪', parent='eth.tai_peoples', level='people', note_en='The Tai people of the Ahom kingdom and their Ahomised descendants', note_zh='阿洪王国之泰人及其阿洪化之后裔'),
             dict(id='eth.meitei', en='Meitei', zh='梅泰', parent='eth.sino_tibetan_peoples', level='people', note_en='The Meitei (Manipuri) people of the Imphal valley', note_zh='因帕尔谷地之梅泰（曼尼普尔）人'),
             dict(id='eth.pnar', en='Pnar (Jaintia)', zh='普纳尔（贾因蒂亚）', parent='eth.austroasiatic_peoples', level='people', note_en='The Pnar (Jaintia) people of the Jaintia Hills', note_zh='贾因蒂亚山之普纳尔（贾因蒂亚）人')]:
    d.add_term('ethnic_groups', source=W, **args)
d.add_term('religions', id='rel.sanamahism', en='Sanamahism (Meitei religion)', zh='萨纳马希教（梅泰宗教）', level='tradition', source=W,
           note_en='The traditional religion of the Meitei (Lainingthou Sanamahi and the Umang Lai), the state cult before Vaishnavism', note_zh='梅泰人之传统宗教（萨纳马希神与乌芒莱诸神），毗湿奴派以前之国家祭祀')
d.add_term('titles', id='title.swargadeo', en='Swargadeo', zh='天王（斯瓦尔加德奥）', gender='m', source=W,
           note_en='"Lord of heaven": the Assamese style of the Ahom kings (Ahom Chao-pha), taken by Suhungmung as Swarganarayana', note_zh='意为“天上之主”：阿洪诸王之阿萨姆语称号（阿洪语昭法），苏洪蒙首称斯瓦尔加那罗延')
d.add_term('titles', id='title.meidingu', en='Meidingu', zh='梅丁古', gender='m', source=W,
           note_en='The Meitei title of the kings of Kangleipak (Manipur); kept untranslated (A.4)', note_zh='坎格莱帕克（曼尼普尔）诸王之梅泰称号；保留原称（A.4）')

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(AHO, enwiki='Ahom kingdom', wikidata='Q2308237', present_day_codes='IND', founder_en='Sukaphaa', founder_zh='苏卡法', source='enwiki;eb1911_ahom')
d.set_polity(MAN, enwiki='Manipur (princely state)', wikidata='Q889030', present_day_codes='IND;MMR',
             founder_en='Loiyumba' if A2 else 'Senbi Kiyamba', founder_zh='洛伊永巴' if A2 else '森比·基扬巴', source='enwiki;eb1911_manipur')
d.set_polity(TRI, enwiki='Twipra Kingdom', wikidata='Q1620265', present_day_codes='IND;BGD', founder_en='Maha Manikya', founder_zh='摩诃·马尼基亚', source='enwiki;eb1911_tippera')
for pid, ty, en, zh, s, e, nen, nzh in [
        (AHO, 'alternative', 'Kingdom of Assam', '阿萨姆王国', '', '', 'The name taken from the ruling Ahoms, used from the 15th century', '取自统治者阿洪之名，15世纪起使用'),
        (AHO, 'historiographic', 'Mung Dun Shun Kham', '蒙敦顺坎', 1228, 1401, 'The Ahom name of the kingdom ("country of golden gardens") until the treaty with Möng Kawng (1401)', '王国之阿洪语名（“金园之国”），用至与孟拱订约（1401年）'),
        (MAN, 'alternative', 'Kangleipak', '坎格莱帕克', '', 1724, 'The Meitei name of the kingdom before Pamheiba adopted the name Manipur (1724)', '潘黑巴采用曼尼普尔之名（1724年）以前王国之梅泰语名'),
        (MAN, 'alternative', 'Meckley', '梅克利', '', '', 'The name used by the British and in Burmese and Ahom sources (Kathe, Mekhali)', '英国人所用之名，缅甸与阿洪文献称加赛、梅卡利'),
        (TRI, 'alternative', 'Twipra Kingdom', '特维普拉王国', '', '', 'The Kokborok name of the kingdom of the Manikya kings', '马尼基亚诸王王国之博罗克语名'),
        (TRI, 'alternative', 'Hill Tippera', '山地蒂珀拉', '', '', 'The British name of the hill kingdom, as distinct from the plains of Tippera district', '英国人对山地王国之称，以别于蒂珀拉县平原')]:
    d.add_name(pid, ty, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='', ep='', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
# Ahom Kingdom
AHT = TIER('A', 'the buranji chronicles, kept from Sukaphaa\'s reign and "written up from time to time" (Grierson, EB 1911; extant manuscripts later), and the Ming records of the Shan states.', '自苏卡法时起修撰、“随时续写”之布兰吉编年史（格里尔森，《大英百科全书》1911年版；现存写本较晚）及明代掸邦记载。')
AH1 = ('the Tai kingdom of the upper Brahmaputra valley, counted from 1228, when Sukaphaa, a prince of Möng Mao, crossed the Patkai with about 9,000 followers and settled among the Morans and Barahis, through the capital at Charaideo (1253), the tribute to Möng Mao and the treaty of 1401 with Möng Kawng that fixed the Patkai as the border (tribute is no failure: V2), Suhungmung\'s annexation of the Chutia kingdom (1523) and of the Kachari lands to the Kolong, the defeat of Turbak\'s Bengal army (1532–1533), the Mughal wars from 1615 to the Battle of Saraighat (1671) and of Itakhuli (1682), the Tungkhungia kings from Gadadhar Singha, the Moamoria rebellion (1769–1805) and the Company\'s expedition under Captain Welsh (1792–1794), ',
       '布拉马普特拉河上游之泰人王国，自1228年起计，时孟卯王子苏卡法率约九千人越巴凯山，定居于莫兰人与巴拉希人之间，经都查莱碉（1253年）、向孟卯纳贡及1401年与孟拱订约以巴凯山为界（纳贡不影响资格：V2）、苏洪蒙兼并楚蒂亚王国（1523年）与卡恰里之地至科隆河、击败图尔巴克之孟加拉军（1532—1533年）、1615年起至萨赖加特之战（1671年）与伊塔库利之战（1682年）之莫卧儿战争、加达塔尔·辛哈起之通昆加诸王、莫阿莫里亚起义（1769—1805年）及韦尔什上尉所率公司远征（1792—1794年），')
if A1:
    sspan(AHO, 1228, 1822, 'enwiki;eb1911_assam;eb1911_ahom',
          AH1[0] + 'to the Burmese invasions: the Burmese restored Chandrakanta Singha (1817, 1819), a prince of the house (investiture), but in 1821 Mingimaha Tilowa occupied Jorhat and installed Jogeswar Singha as a puppet, and when Chandrakanta, who had fought on from Guwahati with Sikh troops, was defeated at Assam Chokey (June 1822), the Burmese declared their general raja of Assam and governed it as a province of Ava (S163 D1 a; EB 1911: the Burmese deposed the rajah and made Assam a dependency of Ava). Nominal end: 1826 (Treaty of Yandabo; Purandar Singha\'s British-protected principality in Upper Assam, 1833–1838, is not counted, I2). ' + AHT[0],
          AH1[1] + '至缅甸入侵：缅军复立本家王子钱德拉坎塔·辛哈（1817、1819年，属授封），然1821年明吉摩诃·提洛瓦占焦尔哈德，立约盖斯瓦尔·辛哈为傀儡；率锡克兵自古瓦哈蒂续战之钱德拉坎塔于阿萨姆关败北（1822年6月）后，缅人宣布其将领为阿萨姆王，以之为阿瓦之一省（S163 D1 a；《大英百科全书》1911年版：缅人废其王，以阿萨姆为阿瓦属地）。名义终止：1826年（《扬达波条约》；布兰达尔·辛哈之上阿萨姆英国保护公国（1833—1838年）不计，I2）。' + AHT[1], ep='exact')
else:
    sspan(AHO, 1228, 1826, 'enwiki;eb1911_assam;eb1911_ahom',
          AH1[0] + 'to the Burmese invasions (1817–1826), in which the Burmese restored Chandrakanta Singha and then governed through Jogeswar Singha of the house, until the Treaty of Yandabo transferred Assam to the East India Company (1826; S163 D1 b: the Burmese years counted to the kingdom). Purandar Singha\'s British-protected principality in Upper Assam (1833–1838) is not counted (I2). ' + AHT[0],
          AH1[1] + '至缅甸入侵（1817—1826年）：缅人先复立钱德拉坎塔·辛哈，后借本家之约盖斯瓦尔·辛哈统治，至《扬达波条约》将阿萨姆移交东印度公司（1826年；S163 D1 b：缅治年代计入王国）止。布兰达尔·辛哈之上阿萨姆英国保护公国（1833—1838年）不计（I2）。' + AHT[1], ep='exact')
# Manipur Kingdom
MNT = TIER('B', 'the first contemporary records are the Burmese chronicles of Bayinnaung\'s conquest (1560) and the Ahom buranjis; the court chronicle (Cheitharol Kumbaba) survives in 18th–19th-century recensions, its historicity assured from the late 15th century.', '最早同时代记载为缅甸编年史记莽应龙之征服（1560年）及阿洪布兰吉；宫廷编年史（《王室编年史》）存18—19世纪重编本，其史实性自15世纪末起方可确认。')
MN1 = ('Burmese and Ahom contacts, Khagemba\'s wars, Pamheiba (Gharib Nawaz), who made Gaudiya Vaishnavism the state religion and named the kingdom Manipur (1724) and raided Burma, the Burmese invasions from 1758, the treaty of 1762 with the East India Company (an alliance: limits, not T1), Bhagyachandra\'s restoration with Ahom help (1768) and Marjit Singh, installed by Bodawpaya (1813/1814, a prince of the house: investiture), to the Burmese conquest of 1819, when Marjit failed to attend Bagyidaw\'s coronation (the Seven Years Devastation). ',
       '与缅甸及阿洪之往来、卡格姆巴之战、立高迪亚毗湿奴派为国教、定国名为曼尼普尔（1724年）并侵掠缅甸之潘黑巴（加里卜·纳瓦兹）、1758年起之缅甸入侵、1762年与东印度公司之条约（同盟：属限制，非T1）、借阿洪之助复位之巴格亚钱德拉（1768年）及孟云所立之本家王子马吉特·辛格（1813/1814年：属授封），至1819年马吉特不赴孟既即位礼、缅甸征服（七年浩劫）止。')
if A2:
    sspan(MAN, 1110, 1819, 'enwiki;eb1911_manipur',
          'the Meitei kingdom of Kangleipak in the Imphal valley, conventionally dated from Loiyumba\'s constitution (Loiyumba Shinyen, c. 1110), the founder of the chronicle\'s narrative, kept under v1.16 (S163 D2 a), through the regular chronicle from Kyamba (1467–1508) and his conquest of Kyang with the Pong, ' + MN1[0] + 'Traditional (nominal) start: 33 (Pakhangba, the first king of the Cheitharol Kumbaba). ' + MNT[0],
          '因帕尔谷地之梅泰王国坎格莱帕克，传统上自洛伊永巴法典（约1110年）起计——洛伊永巴为编年史叙事之创始者，依v1.16保留（S163 D2 a）——经基扬巴（1467—1508年）起有序之编年及其与孟拱合取景栋，' + MN1[1] + '传统（名义）起始：33年（《王室编年史》首王帕坎巴）。' + MNT[1], cert='disputed', sp='circa', ep='exact')
else:
    sspan(MAN, 1467, 1819, 'enwiki;eb1911_manipur',
          'the Meitei kingdom of Kangleipak in the Imphal valley, counted from 1467, the accession of Kyamba, from whom the court chronicle is regular and its historicity assured (S163 D2 b: the earlier kings, from Loiyumba\'s constitution of c. 1110, are known only from the chronicle\'s 18th-century recensions, v1.16), through his conquest of Kyang with the Pong (1470), ' + MN1[0] + 'Traditional (nominal) start: c. 1110 (Loiyumba\'s constitution; Pakhangba, 33, in the chronicle). ' + MNT[0],
          '因帕尔谷地之梅泰王国坎格莱帕克，自1467年基扬巴即位起计——宫廷编年史自其时起有序、史实可征（S163 D2 b：此前诸王，自约1110年洛伊永巴法典起，仅见于18世纪重编之编年史，v1.16）——经其与孟拱合取景栋（1470年），' + MN1[1] + '传统（名义）起始：约1110年（洛伊永巴法典；编年史作帕坎巴，33年）。' + MNT[1], cert='disputed', ep='exact')
if A3:
    d.set_span(MAN, 2, start=1826, end=1834, start_precision='', end_precision='exact', certainty='disputed', source='enwiki;eb1911_manipur;kamei_manipur', drop_phases=True,
               note_en='After a gap (1819–1826: Burmese occupation (the Seven Years Devastation)), Gambhir Singh of the same house, with a levy trained and paid by the British, expelled the Burmese from the valley and the Kabaw Valley (1825–1826) and was recognised as ruler of Manipur in the Treaty of Yandabo (1826; §3.3), until the British returned the Kabaw Valley to Burma by an agreement of their own with Ava (carried out on 9 January 1834, the day of Gambhir Singh\'s death) and placed a political agent at Imphal (1835), who settled the border disputes, while the succession of the infant Chandrakirti Singh was arranged under British authority: from 1834 another state decided Manipur\'s foreign relations in fact (I2 T1; S163 D3 a). Nominal end: 1891 (the Anglo-Manipur War made it a princely state; merged into India 1949).',
               note_zh='经中断（1819—1826年：缅甸占领（七年浩劫））后，同一王室之甘比尔·辛格率英国训练并供饷之兵逐缅军出谷地与卡包谷地（1825—1826年），《扬达波条约》承认其为曼尼普尔君主（1826年；§3.3），至英国以其与阿瓦之协议将卡包谷地还缅（1834年1月9日交割，即甘比尔·辛格卒日），并于因帕尔设政治代表（1835年）裁决边界纠纷，幼主钱德拉基尔蒂·辛格之继承亦在英国权威下安排：自1834年起他国在事实上决定曼尼普尔之对外关系（I2 T1；S163 D3 a）。名义终止：1891年（英国—曼尼普尔战争后成为土邦；1949年并入印度）。')
else:
    d.set_span(MAN, 2, start=1826, end=1891, start_precision='', end_precision='exact', certainty='disputed', source='enwiki;eb1911_manipur;kamei_manipur',
               note_en='After a gap (1819–1826: Burmese occupation (the Seven Years Devastation)), Gambhir Singh of the same house expelled the Burmese with a levy trained and paid by the British and was recognised as ruler of Manipur in the Treaty of Yandabo (1826; §3.3); the treaty of Jiribam (1833) regulated relations with the British, who guaranteed Manipur\'s independence and kept a political agent at Imphal from 1835 without administering the state (S163 D3 b, the legacy reading), until the Anglo-Manipur War made it a princely state (1891, I2). Nominal end: 1949 (merged into India).',
               note_zh='经中断（1819—1826年：缅甸占领（七年浩劫））后，同一王室之甘比尔·辛格率英国训练并供饷之兵逐缅军，《扬达波条约》承认其为曼尼普尔君主（1826年；§3.3）；吉里巴姆条约（1833年）规范其与英国之关系，英国保证曼尼普尔独立，1835年起于因帕尔驻政治代表而不治其国（S163 D3 b，沿用旧读法），至英国—曼尼普尔战争后成为土邦（1891年，I2）止。名义终止：1949年（并入印度）。')
# Tripura Kingdom
TRT = TIER('A', 'the coins of the Manikya kings from Maha Manikya (early 15th century) and the Ming Shilu (Di-wu-la); the Rajmala chronicle was begun under Dharma Manikya I (1431–1462).', '摩诃·马尼基亚（15世纪初）起马尼基亚诸王之钱币及《明实录》（底兀剌）；《拉吉马拉》编年史始撰于达摩·马尼基亚一世（1431—1462年）时。')
TR1 = ('the kingdom of the Manikya kings of Tripura, counted from c. 1400, when Chhengthung Fa (Maha Manikya), a Tripuri chief, subdued the neighbouring tribes and took the title Manikya after a victory over Bengal (numismatic dating; EB 1911 dates the recorded period from 1407; the Rajmala\'s 144 earlier kings are legendary), through Ratna Manikya\'s capital at Rangamati (Udaipur), the conquests of Dhanya Manikya and Vijaya Manikya II in Bengal, Sylhet and Chittagong, the usurpation of Udai Manikya I, a general of another house (1567–1577, an internal takeover: R2 v1.11), and Amar Manikya\'s restoration of the Manikyas, to the Mughal conquest under Ibrahim Khan Fath-i-Jang, when Yashodhar Manikya was taken to Dhaka (1618). ',
       '特里普拉马尼基亚诸王之王国，自约1400年起计，时特里普里人首领臣通法（摩诃·马尼基亚）降服邻近诸部，并于胜孟加拉后称马尼基亚（据钱币断代；《大英百科全书》1911年版以1407年为有记载时期之始；《拉吉马拉》前此144王属传说），经罗德那·马尼基亚都兰加马蒂（乌代普尔）、丹尼耶·马尼基亚与维阇耶·马尼基亚二世征孟加拉、锡尔赫特与吉大港、他族将领乌代·马尼基亚一世篡位（1567—1577年，国内掌权：R2 v1.11）及阿马尔·马尼基亚复兴马尼基亚王统，至易卜拉欣汗所率莫卧儿军征服、亚肖达尔·马尼基亚被押往达卡（1618年）止。')
sspan(TRI, 1400, 1809, 'enwiki;eb1911_tippera', TR1[0] + TRT[0], TR1[1] + TRT[1], sp='circa', ep='exact')
d.add_gap(TRI, last_year=1618, resume_year=1626, source='enwiki;eb1911_tippera', reason_en='Mughal occupation after the capture of Yashodhar Manikya')
TR2 = ('After a gap (1618–1626: the Mughal occupation after the capture of Yashodhar Manikya), the Tripuri nobles made Kalyan Manikya of a cadet branch, whom Yashodhar had named his heir, king when the Mughals withdrew (1626; §3.3: the same house within 25 years), through his wars with the Mughals, Shah Shuja\'s campaign (1658), after which Tripura was entered on the Mughal rent-roll as Sarkar Udaipur and Chhatra Manikya took the throne with Mughal help (1661, a prince of the house: investiture), the tribute of elephants under Govinda Manikya and his successors, and Jagat Manikya\'s seizure of the plains with the troops of the Nawab of Bengal (1732), ',
       '经中断（1618—1626年：亚肖达尔·马尼基亚被俘后之莫卧儿占领）后，莫卧儿撤军时特里普里贵族立亚肖达尔所指定之继承人、旁支之卡利扬·马尼基亚为王（1626年；§3.3：25年内之同一王室），经其与莫卧儿之战、沙·舒贾之役（1658年）——此后特里普拉列入莫卧儿税册为乌代普尔县，查特拉·马尼基亚借莫卧儿之助登位（1661年，本家王子：属授封）——戈文达·马尼基亚及其后诸王之贡象，及贾格特·马尼基亚借孟加拉纳瓦卜之兵夺取平原（1732年），')
TRE = (('to the Company\'s installation of Durga Manikya in place of Rama Ganga Manikya (1809; S163 D5 a: R7 a, the year the Company installs a ruler of its choice; EB 1911: "since 1808 each successive ruler has received investiture from the British government"). Nominal end: 1949 (the princely state of Tripura merged into India)',
        '至东印度公司以杜尔加·马尼基亚代罗摩·甘加·马尼基亚（1809年；S163 D5 a：R7 a，公司自择统治者之年；《大英百科全书》1911年版：“自1808年起，历任统治者皆受英国政府授封”）止。名义终止：1949年（特里普拉土邦并入印度）') if A5 else
       ('to Lieutenant Mathews\' expedition, sent by the Company at the Nawab Mir Qasim\'s request, after which the Nawab put Balaram Manikya on the throne (1761; S163 D5 b). Nominal end: 1809 (the Company installed Durga Manikya; British investiture of every ruler thereafter, EB 1911)',
        '至公司应纳瓦卜米尔·卡西姆之请所派马修斯中尉远征，此后纳瓦卜立巴拉拉姆·马尼基亚（1761年；S163 D5 b）止。名义终止：1809年（公司立杜尔加·马尼基亚；此后每任统治者皆受英国授封，《大英百科全书》1911年版）'))
if A4:
    d.set_span(TRI, 2, start=1626, end=TR_E, start_precision='', end_precision='exact', certainty='probable', source='enwiki;eb1911_tippera', drop_phases=True,
               note_en=TR2[0] + 'to the seizure of Udaipur by Shamsher Gazi, a zamindar of Roshnabad under the Nawab, who defeated Krishna Manikya (1748) and ruled through Lakshman Manikya, a puppet of his choice (S163 D4 a: an outsider\'s choice, I5 V1).',
               note_zh=TR2[1] + '至纳瓦卜治下罗什纳巴德之地主沙姆舍尔·加齐夺取乌代普尔，败克里希纳·马尼基亚（1748年），借其所立之傀儡拉克什曼·马尼基亚统治（S163 D4 a：外人所立，I5 V1）止。')
    d.add_gap(TRI, last_year=1748, resume_year=1760, source='enwiki', reason_en='Shamsher Gazi\'s rule through a puppet raja (S163 D4 a)')
    d.set_span(TRI, 3, start=1760, end=TR_E, start_precision='', end_precision='exact', certainty='probable', source='enwiki;eb1911_tippera',
               note_en='After a gap (1748–1760: Shamsher Gazi\'s rule through a puppet raja), Krishna Manikya of the house, who had held out at Agartala, recovered the kingdom when Mir Qasim, Nawab of Bengal, had Gazi arrested and killed (1760), and moved the seat to Agartala, ' + TRE[0] + '.',
               note_zh='经中断（1748—1760年：沙姆舍尔·加齐借傀儡罗阇统治）后，据守阿加尔塔拉之本家克里希纳·马尼基亚于孟加拉纳瓦卜米尔·卡西姆诱捕并处死加齐时收复王国（1760年），迁驻阿加尔塔拉，' + TRE[1] + '。')
else:
    d.set_span(TRI, 2, start=1626, end=TR_E, start_precision='', end_precision='exact', certainty='probable', source='enwiki;eb1911_tippera', drop_phases=True,
               note_en=TR2[0] + 'the years of Shamsher Gazi, a zamindar of Roshnabad who took Udaipur and ruled through Lakshman Manikya of the house (1748–1760; S163 D4 b: no gap), Krishna Manikya\'s recovery with Mir Qasim\'s help and his move to Agartala (1760), ' + TRE[0] + '.',
               note_zh=TR2[1] + '罗什纳巴德地主沙姆舍尔·加齐夺乌代普尔、借本家拉克什曼·马尼基亚统治之年（1748—1760年；S163 D4 b：不设中断），克里希纳·马尼基亚借米尔·卡西姆之助收复并迁驻阿加尔塔拉（1760年），' + TRE[1] + '。')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B10b (S163): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
# Chutia kingdom
CHT = TIER('A', 'the copper-plate grant of Satyanarayana at Dhenukhana (1392), naming his father Nandin, and the grants of 1392, 1401 and 1428.', '萨提耶那罗延之德努卡纳铜板施地文书（1392年，载其父南丁之名）及1392、1401、1428年诸施地文书。')
CHU = ADD('CHU', 'Chutia kingdom', '楚蒂亚王国', 'IND', 'enwiki', 'Chutia kingdom', 'Q7650054', ('Nandīśvara', '南迪湿婆罗'),
          [SP(1370, 1524, 'enwiki',
              'the Chutia kingdom of Sadhayapuri (Sadiya) on the north bank of the upper Brahmaputra, counted from c. 1370, the first attested ruler Nandin (Nandishvara), named in his son\'s grant of 1392, when the Ahom chronicles first mention a Chutia king, who killed the Ahom king Sutuphaa (1376), through the Sanskrit grants of Satyanarayana, Lakshminarayana and Durlabhnarayana (1392–1428) and the temple of Tamreshvari (1442), to the Ahom–Chutia war (1512–1523), in which Suhungmung took Sadiya and the king Dhirnarayan and his son were killed (1523–1524) and the kingdom became the Ahom province of the Sadiyakhowa Gohain. The origin before the late 14th century is obscure. Traditional (nominal) start: 1187 (Birpal, in a 19th-century vamshavali). ' + CHT[0],
              '上布拉马普特拉河北岸萨达亚普里（萨地亚）之楚蒂亚王国，自约1370年起计，即首位见于记载之王南丁（南迪湿婆罗，见其子1392年施地文书），时阿洪编年史首次提及杀阿洪王苏图法（1376年）之楚蒂亚王，经萨提耶那罗延、拉克什米那罗延与杜尔拉巴那罗延之梵文施地文书（1392—1428年）及檀罗湿婆利神庙（1442年），至阿洪—楚蒂亚战争（1512—1523年）——苏洪蒙取萨地亚，王提尔那罗延父子被杀（1523—1524年），其地成为阿洪萨地亚镇守官之辖区——止。14世纪末以前之起源不明。传统（名义）起始：1187年（19世纪世系所载之毗罗波罗）。' + CHT[1], cert='disputed', sp='circa', ep='exact')],
          [P(1370, 1512, 'Kings of Sadhayapuri', '萨达亚普里诸王', 'From the first attested king Nandin (c. 1370): the killing of the Ahom king Sutuphaa (1376), the grants of Satyanarayana and his successors (1392–1442) and the cult of Tamreshvari, until the Ahom–Chutia war (1512).',
             '自首位见于记载之王南丁（约1370年）起：杀阿洪王苏图法（1376年），萨提耶那罗延及其继承者之施地（1392—1442年）与檀罗湿婆利崇拜，至阿洪—楚蒂亚战争（1512年）止。'),
           P(1512, 1524, 'Ahom–Chutia war', '阿洪—楚蒂亚战争', 'From the Ahom–Chutia war (1512): Dhirnarayan\'s stockade at Dikhowmukh (1513), the fights for Mungkhrang (1520) and the Ahom pursuit to Sadiya, until the king and his son were killed (1523–1524).',
             '自阿洪—楚蒂亚战争（1512年）起：提尔那罗延筑迪科穆克栅（1513年），争夺蒙克朗（1520年）及阿洪追击至萨地亚，至王父子被杀（1523—1524年）止。')],
          reason='added (S151 C106)')
# Dimasa Kingdom
DMT = TIER('A', 'the Ahom buranjis on the war of 1490 and the silver coin of Viravijaya Narayana (Khorapha) of 1520.', '阿洪布兰吉所载1490年之战及1520年维罗维阇耶那罗延（科拉法）之银币。')
DM1 = (('the Dimasa (Kachari) kingdom of Dimapur on the Dhansiri, counted from c. 1490 (S163 D6 a), when the Ahom buranjis first record its king, whose army destroyed the Ahom post at Tangsu and made the Ahom king Suhenphaa sue for peace with the gift of a princess (the Kachari groups met by Sukaphaa in the 13th century were tribes, I1), through Khorapha\'s victory coin of 1520, ',
         '迪马萨（卡恰里）王国，都丹西里河畔之迪马普尔，自约1490年起计（S163 D6 a），时阿洪布兰吉首次记载其王，其军毁阿洪之当苏哨所，令阿洪王苏亨法献公主求和（13世纪苏卡法所遇卡恰里诸群为部落，I1），经1520年科拉法之胜利钱币，') if A6 else
       ('the Dimasa (Kachari) kingdom of Dimapur on the Dhansiri, counted from 1520 (S163 D6 b), the silver coin of Viravijaya Narayana (Khorapha) commemorating a victory, the first named king (the unnamed king of the war of 1490 is recorded in the note), through ',
         '迪马萨（卡恰里）王国，都丹西里河畔之迪马普尔，自1520年起计（S163 D6 b），即维罗维阇耶那罗延（科拉法）纪胜之银币，首位留名之王（1490年之战中未具名之王见于注释），经'))
DMS = DM1[0] + 'the Ahom wars after the fall of the Chutias (1526–1531), in which Khorapha was killed, and Detchung\'s submission to Suhungmung, to the Ahom capture of Dimapur, when Detchung was killed (1536). Traditional (nominal) start: c. 1250 (the Kachari settlements met by Sukaphaa; radiocarbon dates put occupation at Dimapur much earlier). ' + DMT[0]
DMZ = DM1[1] + '楚蒂亚亡后之阿洪战争（1526—1531年，科拉法战死）及德春臣服苏洪蒙，至阿洪攻陷迪马普尔、德春被杀（1536年）止。传统（名义）起始：约1250年（苏卡法所遇之卡恰里聚落；放射性碳测年显示迪马普尔居住远早于此）。' + DMT[1]
DM2 = ('After a gap (1536–1558: the interregnum after the fall of Dimapur, with no king recorded), Madanakumara, a son of Detchung, took the throne as Nirbhay Narayan at Maibang in the North Cachar Hills (1558; §3.3: the same house within 25 years), through Chilarai\'s campaign, after which the kingdom paid tribute to the Koch (1564; tribute is no failure: V2), the conquests of Yasho Narayan Satrudaman in Dimarua and Sylhet and his war with Jaintia and the Ahoms (1618), Rudra Singha\'s invasion and the destruction of Maibang (1706), after which Tamradhwaj returned as a tributary of the Ahoms, the union with the Koch principality of Khaspur by marriage and inheritance, where Gopichandra moved the capital (1745), and the Moamoria and Burmese troubles, to the seizure of the Cachar plains by the Manipuri princes Chourjit, Marjit and Gambhir Singh, when Govindachandra fled to Sylhet (1819; 1818 in the Sangai Express account). Govindachandra was restored under British protection by the Treaty of Badarpur (1824; R7 a: T1) and died without heir in 1830. Nominal end: 1832 (annexation of the plains; the North Cachar Hills of Tularam Senapati followed in 1854).',
       '经中断（1536—1558年：迪马普尔陷落后之空位，无王见于记载）后，德春之子马达那库马拉于北卡恰尔山区之迈邦即位，号尼尔巴耶·那罗延（1558年；§3.3：25年内之同一王室），经奇拉莱之役——此后向科奇纳贡（1564年；纳贡不影响资格：V2）——亚肖·那罗延·沙特鲁达曼征迪马鲁阿与锡尔赫特并与贾因蒂亚及阿洪交战（1618年），鲁德拉·辛哈入侵、毁迈邦（1706年）——此后坦罗特瓦阇以阿洪藩属复归——经联姻与继承并合卡斯布尔科奇公国、戈皮钱德拉迁都于此（1745年），及莫阿莫里亚与缅甸之乱，至曼尼普尔王子乔尔吉特、马吉特与甘比尔·辛格夺取卡恰尔平原、戈文达钱德拉逃往锡尔赫特（1819年；《桑盖快报》作1818年）止。戈文达钱德拉依巴达尔普尔条约在英国保护下复位（1824年；R7 a：T1），1830年无嗣而卒。名义终止：1832年（平原被兼并；图拉拉姆·塞纳帕蒂之北卡恰尔山区1854年继之）。')
DM_PH1 = P(DM_S, 1536, 'Kings at Dimapur', '迪马普尔诸王',
           ('From the war of 1490, in which the Dimasa king made the Ahoms sue for peace: Khorapha\'s victory coin (1520), the Ahom wars after 1526 and Detchung\'s submission, until the fall of Dimapur (1536).' if A6 else
            'From Khorapha\'s victory coin (1520): the Ahom wars after 1526, Khorapha\'s death and Detchung\'s submission, until the fall of Dimapur (1536).'),
           ('自1490年迪马萨王迫使阿洪求和之战起：科拉法之胜利钱币（1520年），1526年后之阿洪战争及德春臣服，至迪马普尔陷落（1536年）止。' if A6 else
            '自科拉法之胜利钱币（1520年）起：1526年后之阿洪战争、科拉法战死及德春臣服，至迪马普尔陷落（1536年）止。'))
DIM = ADD('DIM', 'Dimasa Kingdom', '底马撒王国', 'IND', 'enwiki;eb1911_cachar;sangai_cachar', 'Dimasa Kingdom', 'Q3632862', ('Khorapha (Viravijaya Nārāyaṇa)', '科拉法（维罗维阇耶那罗延）'),
          [SP(DM_S, 1536, 'enwiki;eb1911_cachar', DMS, DMZ, cert='disputed', sp='circa' if A6 else '', ep='exact'),
           SP(1558, 1819, 'enwiki;eb1911_cachar;sangai_cachar', DM2[0], DM2[1], ep='exact', tag=False)],
          [DM_PH1,
           P(1558, 1601, 'Nirbhay Narayan to Satrudaman', '尼尔巴耶·那罗延至沙特鲁达曼', 'After the gap: from Nirbhay Narayan\'s accession at Maibang (1558): Chilarai\'s campaign and the Koch tribute (1564), and the conquests of Yasho Narayan Satrudaman in Dimarua and Sylhet, until his death (1601).',
             '中断之后：自尼尔巴耶·那罗延于迈邦即位（1558年）起：奇拉莱之役与向科奇纳贡（1564年），及亚肖·那罗延·沙特鲁达曼征迪马鲁阿与锡尔赫特，至其卒（1601年）止。'),
           P(1601, 1706, 'Maibang kings to Rudra Singha', '迈邦诸王至鲁德拉·辛哈', 'From Indrapratap Narayan\'s accession (1601): the war with Jaintia and the Ahoms (1618), the withdrawal from the Dhansiri valley and the Kacharir Niyam, until Rudra Singha\'s invasion of the Dimasa and Jaintia kingdoms (1706).',
             '自因陀罗普拉塔普·那罗延即位（1601年）起：与贾因蒂亚及阿洪之战（1618年），退出丹西里河谷与《卡恰里法典》，至鲁德拉·辛哈入侵迪马萨与贾因蒂亚（1706年）止。'),
           P(1706, 1745, 'Under Ahom overlordship', '阿洪宗主权下', 'From Rudra Singha\'s invasion of the Dimasa and Jaintia kingdoms (1706): the destruction of Maibang, Tamradhwaj\'s return as an Ahom tributary (1708) and his successors at Maibang, until the union with Khaspur (1745).',
             '自鲁德拉·辛哈入侵迪马萨与贾因蒂亚（1706年）起：迈邦被毁，坦罗特瓦阇以阿洪藩属复归（1708年）及其后迈邦诸王，至与卡斯布尔并合（1745年）止。'),
           P(1745, 1819, 'Kings at Khaspur', '卡斯布尔诸王', 'From the union with the Koch principality of Khaspur, where Gopichandra moved the capital (1745): the Hindu conversion of the royal house (1790), the Moamoria refugees and the wars with the Ahoms (1803–1805), until the Manipuri princes seized the Cachar plains (1819).',
             '自与卡斯布尔科奇公国并合、戈皮钱德拉迁都于此（1745年）起：王室改宗印度教（1790年），莫阿莫里亚流亡者与对阿洪之战（1803—1805年），至曼尼普尔王子夺取卡恰尔平原（1819年）止。')],
          reason='added (S151 C107)')
# Jaintia Kingdom
JTT = TIER('A', 'the Ahom buranjis on Jasa Manik\'s embassy (1606) and the Kachari war (1618), and the dated Jaintia coins from Saka 1591 (1669).', '阿洪布兰吉所载亚沙·马尼克之遣使（1606年）与卡恰里之战（1618年），及沙迦1591年（1669年）起之纪年贾因蒂亚钱币。')
JT1 = ('the kingdom of the Syiem Sutnga rajas of the Jaintia Hills and the Sylhet plains, with the winter capital at Jaintiapur and the summer seat at Nartiang, counted from c. 1564, the first king attested outside the family list, who fought Chilarai and was killed, his son submitting to the Koch (tribute: V2) (v1.16: the earlier kings, from Prabhat Ray in 1500, come from a schematic list of 16-year reigns), through Dhan Manik\'s war with the Kachari king Satrudaman, who installed Jasa Manik of the house (1618: investiture), the alliance with the Ahoms, the Mughal campaign against the raja after his raid on Sylhet (after 1676), Rudra Singha\'s invasion (1707), in which Ram Singh died a captive while the Jaintias drove the Ahoms out within a year, and the first British expedition under Major Henniker (1774), ',
       '贾因蒂亚山与锡尔赫特平原之苏特恩加氏族罗阇之王国，冬都贾因蒂亚布尔，夏驻纳尔蒂昂，自约1564年起计，即首位见于家族王表以外记载之王——其与奇拉莱交战被杀，其子臣服科奇（纳贡：V2）（v1.16：此前诸王，自1500年普拉巴特·赖起，出自每王16年之规整王表）——经丹·马尼克与卡恰里王沙特鲁达曼之战（后者立本家之亚沙·马尼克，1618年：属授封）、与阿洪结盟、罗阇侵扰锡尔赫特后莫卧儿之讨伐（1676年后）、鲁德拉·辛哈入侵（1707年，拉姆·辛格被俘而死，贾因蒂亚人一年内逐出阿洪军）及亨尼克少校所率首次英军远征（1774年），')
JTE = (('to the raja\'s agreement with David Scott (1824) that he would deal only with the British (S163 D7 a: R7 a, T1). Nominal end: 1835 (annexed by the East India Company on 15 March 1835 after the sacrifice of British subjects; Gait: "an independent state up to 1835"). ',
        '至罗阇与大卫·斯科特之协议（1824年）——其对外仅与英国交涉（S163 D7 a：R7 a，T1）——止。名义终止：1835年（英国臣民遭献祭后，1835年3月15日为东印度公司兼并；盖特：“至1835年为独立国家”）。') if A7 else
       ('through the raja\'s agreement with David Scott (1824), to the annexation by the East India Company on 15 March 1835 after the sacrifice of British subjects (S163 D7 b; Gait: "an independent state up to 1835"). ',
        '经罗阇与大卫·斯科特之协议（1824年），至英国臣民遭献祭后1835年3月15日东印度公司兼并（S163 D7 b；盖特：“至1835年为独立国家”）止。'))
JAI = ADD('JAI', 'Jaintia Kingdom', '贾因蒂亚王国', 'IND;BGD', 'enwiki;gait_jaintia', 'Jaintia Kingdom', 'Q3825579', ('Bijay Manik', '毗阇耶·马尼克'),
          [SP(1564, JT_E, 'enwiki;gait_jaintia', JT1[0] + JTE[0] + 'Traditional (nominal) start: 1500 (Prabhat Ray, the first of the Syiem Sutnga list; the partition legend dates the kingdom to 630). ' + JTT[0],
              JT1[1] + JTE[1] + '传统（名义）起始：1500年（苏特恩加王表首王普拉巴特·赖；分国传说系于630年）。' + JTT[1], cert='disputed', sp='circa', ep='exact')],
          [P(1564, 1618, 'Bijay Manik to Dhan Manik', '毗阇耶·马尼克至丹·马尼克', 'From the war with Chilarai and the Koch tribute (c. 1564): the reigns of Bijay Manik, Pratap Ray and Dhan Manik, until the war with the Kacharis (1618).',
             '自与奇拉莱之战及向科奇纳贡（约1564年）起：毗阇耶·马尼克、普拉塔普·赖与丹·马尼克之治，至与卡恰里之战（1618年）止。'),
           P(1618, 1707, 'Jasa Manik to Ram Singh I', '亚沙·马尼克至拉姆·辛格一世', 'From the war with the Kacharis (1618): Jasa Manik\'s reign and the Ahom alliance, the first dated coins (1669) and the Mughal campaign after the raid on Sylhet, until Rudra Singha\'s invasion (1707).',
             '自与卡恰里之战（1618年）起：亚沙·马尼克之治与阿洪联盟，最早之纪年钱币（1669年）及侵扰锡尔赫特后之莫卧儿讨伐，至鲁德拉·辛哈入侵（1707年）止。'),
           P(1707, 1774, 'Jay Narayan to Chattra Singh', '阇耶·那罗延至恰特拉·辛格', 'From Rudra Singha\'s invasion and Ram Singh\'s captivity (1707): the Jaintia revolt that ended Ahom rule, Jay Narayan and Borgohain II, and the Company\'s diwani of Bengal (1765), until Henniker\'s expedition (1774).',
             '自鲁德拉·辛哈入侵与拉姆·辛格被俘（1707年）起：贾因蒂亚人起而结束阿洪统治，阇耶·那罗延与博尔戈海因二世，及公司取得孟加拉财政权（1765年），至亨尼克远征（1774年）止。'),
           P(1774, JT_E, 'Henniker\'s expedition to ' + ('the agreement of 1824' if A7 else 'the annexation'), '亨尼克远征至' + ('1824年协议' if A7 else '兼并'),
             'From Major Henniker\'s expedition (1774): the British lime trade and the forts on the plains, Ram Singh II\'s long reign and the human sacrifices that alarmed the British, until ' + ('the agreement with David Scott (1824).' if A7 else 'the annexation (1835).'),
             '自亨尼克少校远征（1774年）起：英国之石灰贸易与平原诸堡，拉姆·辛格二世之长期统治及令英国警觉之人祭，至' + ('与大卫·斯科特之协议（1824年）止。' if A7 else '兼并（1835年）止。'))],
          reason='added (S151 C108)')
PAT = None
if not A8:
    PAT = ADD('PAT', 'Paṭṭikera', '帕蒂克拉', 'BGD', 'enwiki;ei27_mehar', 'Paṭṭikera', 'Q140298974', ('Raṇavaṅkamalla Harikāladeva', '罗那万迦摩罗·诃利迦罗提婆'),
              [SP(1203, 1220, 'enwiki;ei27_mehar',
                  'the kingdom of Pattikera around the Mainamati hills (Comilla), counted from c. 1203, the first regnal year of Ranavankamalla Harikaladeva, whose Mainamati copper plate of his 17th year (Saka 1141, 1218/1219) grants land to a monastery in the city of Pattikera, to c. 1220, his last attested year (S163 D8 b; v1.16: start and end at the attested ruler). The earlier mentions of Pattikera on Chandra coins and in the Pagan chronicles (the princess Shwe Einthi, the assassins of Narathu) do not date a kingdom. ' + TIER('B', 'the Mainamati plate of Harikaladeva (1218/1219), at the end of the span; EI 27 thinks his rule "confined to a small portion of Tippera".', '诃利迦罗提婆之迈纳马蒂铜板（1218/1219年），在时段末；《印度铭文集》第27卷以为其统治“局限于蒂珀拉一隅”。')[0],
                  '迈纳马蒂山（库米拉）周围之帕蒂克拉王国，自约1203年起计，即罗那万迦摩罗·诃利迦罗提婆元年——其在位第十七年（沙迦1141年，1218/1219年）之迈纳马蒂铜板施地于帕蒂克拉城一寺院——至其最后见于记载之约1220年止（S163 D8 b；v1.16：起讫以见于记载之统治者为准）。旃陀罗钱币与蒲甘编年史（瑞英蒂公主、刺杀那罗都之刺客）中较早提及之帕蒂克拉不能断定王国年代。' + TIER('B', '', '诃利迦罗提婆之迈纳马蒂铜板（1218/1219年），在时段末；《印度铭文集》第27卷以为其统治“局限于蒂珀拉一隅”。')[1],
                  cert='disputed', sp='circa', ep='circa')],
              [P(1203, 1220, 'Reign of Harikaladeva', '诃利迦罗提婆时期', 'The whole polity: the reign of Ranavankamalla Harikaladeva at Pattikera, known from his Mainamati plate of his 17th year (1218/1219).',
                 '政权全期：罗那万迦摩罗·诃利迦罗提婆在帕蒂克拉之治，见于其在位第十七年之迈纳马蒂铜板（1218/1219年）。')],
              tier='B', reason='added (S151 C073, S163 D8 b)')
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
T_STD = g('C', 'Standard arms, building and wet-rice works of the region.', '本地区通行之兵器、营造与水稻工程。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
AGR = g('C', 'Wet-rice agriculture with local and hill trade.', '水稻农业，兼地方与山地贸易。')
AGR_LE = le('C', 'agrarian hill-valley kingdom.', '山谷农业王国。')
KG = le('C', 'hereditary kings with clan chiefs and ministers.', '世袭国王，依靠氏族首领与大臣。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p, pn=POPN):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + pn[0], '面积：' + nzh + '（推算；数量级）。' + pn[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- Ahom Kingdom (Cliopatria has no polygon for the Northeast kingdoms)
AH_LAST = ('the Burmese conquest (1822)' if A1 else 'the Treaty of Yandabo (1826)', '缅甸征服（1822年）' if A1 else '《扬达波条约》（1826年）')
SPEC[AHO] = [
    X3(1228, 1332, 'Sukaphaa to Sukhaangphaa', '苏卡法至苏康法',
       'From Sukaphaa\'s entry into Assam (1228): the settlement at Charaideo (1253), the offices of the Burhagohain and Borgohain, the tribute to Möng Mao and the Kachari withdrawal from the Namdang, until the accession of Sukhrangpha (1332).',
       '自苏卡法入阿萨姆（1228年）起：定居查莱碉（1253年），设布尔哈戈海因与博尔戈海因二职，向孟卯纳贡及卡恰里退出南当，至苏克朗法即位（1332年）止。',
       J(5, 1300, 'the Dikhow and Dihing basins of the upper Brahmaputra', '上布拉马普特拉河之迪库河与迪兴河流域', 0.06),
       CC(g('C', 'Wet-rice fields made from forest and marsh by embankments.', '以堤防将林地沼泽辟为水田。'), le('C', 'small Tai force that avoided larger neighbours.', '泰人兵力少，避免与大邻交锋。'),
          le('C', 'buranji chronicle-writing begun under Sukaphaa.', '苏卡法时始撰布兰吉编年史。'), T_LE, g('C', 'King balanced by the hereditary Burhagohain and Borgohain.', '国王受世袭之布尔哈戈海因与博尔戈海因制衡。'), ORD_LE)),
    X3(1332, 1397, 'Sukhrangpha and the interregna', '苏克朗法与空位时期',
       'From the accession of Sukhrangpha (1332): the killing of Sutuphaa by the Chutia king (1376), the murder of Tyao Khamti and three interregna in which the great Gohains governed, until the accession of Sudangphaa (1397).',
       '自苏克朗法即位（1332年）起：楚蒂亚王杀苏图法（1376年），提奥·坎提被杀及三度空位、由大戈海因执政，至苏当法即位（1397年）止。',
       J(6, 1360, 'the upper Brahmaputra between the Dihing and the Dikhow', '迪兴河与迪库河之间之上布拉马普特拉河', 0.075),
       CC(AGR_LE, le('C', 'a failed expedition against the Chutias.', '征楚蒂亚无功。'), le('C', 'chronicles kept.', '续修编年史。'), T_LE,
          g('D', 'Two regicides and three interregna without a king.', '两度弑君，三度无君空位。'), ORD_LE)),
    X3(1397, 1497, 'Sudangphaa to Supimphaa', '苏当法至苏平法',
       'From the accession of Sudangphaa (1397): the treaty with Möng Kawng fixing the Patkai border (1401), the coronation rite and the capital at Charagua, the Naga wars and the peace bought from the Dimasa king (1490), until the accession of Suhungmung (1497).',
       '自苏当法即位（1397年）起：与孟拱订约以巴凯山为界（1401年），加冕礼与查拉瓜都城，那加之战及向迪马萨王求和（1490年），至苏洪蒙即位（1497年）止。',
       J(10, 1450, 'the upper Brahmaputra south bank from the Dihing to the Dikhow with the Habung tract', '迪兴河至迪库河之上布拉马普特拉河南岸并哈邦地区', 0.13),
       CC(AGR, g('C', 'Repulsed Möng Kawng (1401) but sued the Dimasa for peace (1490).', '击退孟拱（1401年），然向迪马萨求和（1490年）。'), g('C', 'Brahmin advisers settled; singarigharutha coronation rite.', '安置婆罗门顾问；创加冕礼。'), T_STD,
          g('C', 'Royal authority replaced clan allegiances; a Rajmantri from 1492.', '王权取代氏族效忠；1492年起设首相。'), ORD)),
    X3(1497, 1603, 'Suhungmung to Sukhaamphaa', '苏洪蒙至苏坎法',
       'From the accession of Suhungmung (1497): the militia of 1510, the annexation of the Chutia kingdom (1523), the defeat of Turbak\'s Bengal army (1532–1533), the conquest of Dimapur (1536), the title Swarganarayana and the Koch occupation of Garhgaon (1562–1563), until the death of Sukhaamphaa (1603).',
       '自苏洪蒙即位（1497年）起：1510年之民兵，兼并楚蒂亚王国（1523年），击败图尔巴克之孟加拉军（1532—1533年），攻取迪马普尔（1536年），称斯瓦尔加那罗延，及科奇占加尔冈（1562—1563年），至苏坎法卒（1603年）止。',
       J(36, 1560, 'the upper and central Brahmaputra valley from Sadiya to the Kolong and Kaliabor', '自萨地亚至科隆河与卡利亚博尔之上中布拉马普特拉河谷', 0.9),
       CC(g('B', 'Chutia artisans and smiths absorbed; division of labour widened.', '吸收楚蒂亚工匠与铁匠；分工扩大。'), g('B', 'Annexed Chutia and Dimapur; routed Turbak\'s Bengal army (1533).', '兼并楚蒂亚与迪马普尔；大败图尔巴克之孟加拉军（1533年）。'),
          g('B', 'Hindu titles and Vaishnava patronage beside the Ahom cult.', '印度教称号与毗湿奴派护持，并存阿洪祭祀。'), g('C', 'Firearms taken over from the Chutias.', '自楚蒂亚接收火器。'),
          g('B', 'New Borpatrogohain and frontier governorships; a full state.', '新设博尔帕特罗戈海因与边疆镇守；成为完整国家。'), ORD)),
    X3(1603, 1682, 'Pratap Singha to Itakhuli', '普拉塔普·辛哈至伊塔库利',
       'From the accession of Pratap Singha (1603): the khel reform of the paik system (1609), the Borbarua and Borphukan, the Mughal wars from Samdhara (1616), Jayadhwaj Singha\'s conquest of Kamrup (1658), Mir Jumla\'s invasion (1662–1663) and the Battle of Saraighat (1671), until the Battle of Itakhuli (1682).',
       '自普拉塔普·辛哈即位（1603年）起：派克制度之克尔改革（1609年），设博尔巴鲁阿与博尔普坎，萨姆达拉（1616年）起之莫卧儿战争，阇耶特瓦阇·辛哈取迦摩缕波（1658年），米尔·朱木拉入侵（1662—1663年）及萨赖加特之战（1671年），至伊塔库利之战（1682年）止。',
       J(55, 1660, 'the Brahmaputra valley from Sadiya to the Barnadi, with Kamrup in 1658–1662', '自萨地亚至巴尔纳迪河之布拉马普特拉河谷，1658—1662年并迦摩缕波', 1.55),
       CC(g('B', 'Census registers of every adult male; growing towns and markets.', '登记全部成年男子之户籍；城镇集市增长。'), g('A', 'Defeated repeated Mughal invasions, notably at Saraighat (1671).', '屡败莫卧儿入侵，尤以萨赖加特（1671年）为著。'),
          g('B', 'Buranji historiography; Assamese enters the court.', '布兰吉史学；阿萨姆语进入宫廷。'), g('B', 'River fleets, brick forts and gunpowder weapons.', '河上舰队、砖堡与火药兵器。'),
          g('A', 'Professional khel system, five Patra Mantris and a census state.', '职业克尔制度、五大臣及户籍国家。'), g('B', 'Paik service ordered by registers; Ahomisation absorbed many peoples.', '派克徭役依册籍；阿洪化吸纳诸多族群。'))),
    X3(1682, 1769, 'Tungkhungia kings', '通昆加诸王',
       'From the Battle of Itakhuli (1682), which fixed the Manas as the western border: Gadadhar Singha\'s Tungkhungia line, Rudra Singha\'s subjugation of the Dimasa and Jaintia kingdoms (1706–1708) and his capital at Rangpur, Siba Singha and the Bar-Rajas, and the temples of Rajeswar Singha, until the Moamoria rebellion (1769).',
       '自伊塔库利之战（1682年）定马纳斯河为西界起：加达塔尔·辛哈之通昆加世系，鲁德拉·辛哈降服迪马萨与贾因蒂亚（1706—1708年）并都朗布尔，西巴·辛哈与女王摄政，及拉杰斯瓦尔·辛哈之神庙，至莫阿莫里亚起义（1769年）止。',
       J(68, 1740, 'the whole Brahmaputra valley from Sadiya to the Manas', '自萨地亚至马纳斯河之整个布拉马普特拉河谷', 2.4),
       CC(g('B', 'Coinage and Tibetan trade expanded under Rudra Singha.', '鲁德拉·辛哈时铸币与西藏贸易扩大。'), g('B', 'Subdued the Dimasa and Jaintia kingdoms (1706–1708).', '降服迪马萨与贾因蒂亚（1706—1708年）。'),
          g('A', 'Rang Ghar, Sivasagar temples, buranjis and Assamese literature.', '朗加尔、锡布萨格尔诸庙、布兰吉与阿萨姆语文学。'), g('B', 'Brick palaces such as the Talatal Ghar; large tanks.', '塔拉塔尔宫等砖砌宫殿；大型水池。'),
          g('A', 'Stable dynasty with council, viceroy and governors.', '有大臣会议、总督与诸镇之稳定王朝。'), g('B', 'Population growth and new towns until 1769.', '至1769年人口增长、新城兴起。'))),
    X3(1769, AH_E, 'Moamoria rebellion and Burmese invasions', '莫阿莫里亚起义与缅甸入侵',
       'From the Moamoria rebellion (1769): the rebel kings at Rangpur, Captain Welsh\'s expedition (1792–1794), the move to Jorhat, Purnananda Burhagohain\'s regime and the Burmese invasions from 1817, until ' + AH_LAST[0] + '.',
       '自莫阿莫里亚起义（1769年）起：叛军据朗布尔立王，韦尔什上尉远征（1792—1794年），迁都焦尔哈德，普尔纳南达·布尔哈戈海因执政及1817年起之缅甸入侵，至' + AH_LAST[1] + '止。',
       J(62, 1795, 'the Brahmaputra valley, with rebel-held districts in the east and the Darrang revolt in the west', '布拉马普特拉河谷，东部诸区为叛军所据，西部有达朗之乱', 1.25),
       CC(g('D', 'More than half the population died in the rebellion and famine.', '起义与饥荒中逾半人口死亡。'), g('D', 'Needed Company sepoys and Manipuri troops; fell to Burma.', '须借公司印度兵与曼尼普尔兵；终亡于缅甸。'),
          g('C', 'Buranjis and temples continued amid war.', '战乱中布兰吉与神庙犹存。'), T_STD, g('D', 'Rebel kings, regicide and a minister ruling for puppets.', '叛王、弑君及大臣挟傀儡执政。'), g('D', 'Famine, massacre and flight depopulated the valley.', '饥荒、屠戮与逃亡令河谷人口锐减。')))]

# --- Manipur Kingdom
MP = []
if A2:
    MP.append(X3(1110, 1467, 'Loiyumba to Ningthoukhomba', '洛伊永巴至宁陶孔巴',
                 'From Loiyumba\'s constitution (c. 1110): the incorporation of the valley principalities and the hills, the chronicle\'s kings and Ningthoukhomba\'s raid on Akla in the Kabaw valley (1443), until the accession of Kyamba (1467).',
                 '自洛伊永巴法典（约1110年）起：并合谷地诸公国与山地，编年史所载诸王及宁陶孔巴袭击卡包谷地之阿克拉（1443年），至基扬巴即位（1467年）止。',
                 J(2.5, 1300, 'the Imphal valley', '因帕尔谷地', 0.045),
                 CC(AGR_LE, le('C', 'valley wars known from the chronicle.', '谷地战事见于编年史。'), le('C', 'Meitei script and the Umang Lai cults.', '梅泰文字与乌芒莱祭祀。'), T_LE,
                    le('C', 'the Loiyumba Shinyen allotted duties to clans.', '洛伊永巴法典为诸氏族分派职役。'), ORD_LE)))
MP += [X3(1467, 1597, 'Kyamba to Mungyamba', '基扬巴至蒙扬巴',
          'From the accession of Kyamba (1467): the conquest of Kyang with the Pong (1470), the regular chronicle, Bayinnaung\'s conquest (1560) and Chilarai\'s campaign (1564), until the accession of Khagemba (1597).',
          '自基扬巴即位（1467年）起：与孟拱合取景栋（1470年），有序之编年，莽应龙征服（1560年）及奇拉莱之役（1564年），至卡格姆巴即位（1597年）止。',
          J(6.5, 1530, 'the Imphal valley with the surrounding hills and the Kabaw valley', '因帕尔谷地并周围山地与卡包谷地', 0.1),
          CC(AGR, g('C', 'Took Kyang (1470) but submitted to Bayinnaung (1560).', '取景栋（1470年），然臣服莽应龙（1560年）。'), ORD, T_STD, KG, ORD)),
       X3(1597, 1709, 'Khagemba to Charairongba', '卡格姆巴至查赖龙巴',
          'From the accession of Khagemba (1597): the wars with the Shans, Tripura and Cachar, the Bengali Muslim settlers (Pangals), the first gunpowder and the reigns of Khunjaoba, Paikhomba and Charairongba, until the accession of Pamheiba (1709).',
          '自卡格姆巴即位（1597年）起：与掸人、特里普拉及卡恰尔之战，孟加拉穆斯林移民（潘加尔），初造火药，及昆焦巴、派孔巴与查赖龙巴之治，至潘黑巴即位（1709年）止。',
          J(12, 1650, 'the Imphal valley, the Kabaw valley and the surrounding hills', '因帕尔谷地、卡包谷地与周围山地', 0.19),
          CC(AGR, g('B', 'Khagemba defeated the Shans and a Bengali-led invasion.', '卡格姆巴败掸人及孟加拉人所领之入侵。'), g('C', 'Meitei literature and the royal chronicle.', '梅泰文学与王室编年史。'),
             g('C', 'Gunpowder learnt from Chinese traders (c. 1630).', '自中国商人习得火药（约1630年）。'), KG, ORD)),
       X3(1709, 1748, 'Reign of Pamheiba', '潘黑巴时期',
          'From the accession of Pamheiba (1709): his initiation into Gaudiya Vaishnavism (1717) as the state religion, the name Manipur (1724), the destruction of the old Meitei texts and his raids into Burma, until his death (1748).',
          '自潘黑巴即位（1709年）起：其入高迪亚毗湿奴派并立为国教（1717年），定国名曼尼普尔（1724年），毁旧梅泰典籍及侵掠缅甸，至其卒（1748年）止。',
          J(16, 1730, 'Manipur with the Kabaw valley and raids beyond the Chindwin', '曼尼普尔并卡包谷地，袭掠及于亲敦江外', 0.3),
          CC(AGR, g('B', 'Raided Burma repeatedly, reaching Sagaing (1738).', '屡次侵掠缅甸，兵至实皆（1738年）。'), g('B', 'Vaishnava court culture in the Bengali script.', '以孟加拉文书写之毗湿奴派宫廷文化。'), T_STD,
             g('C', 'Royal religious policy imposed on the clans.', '王室宗教政策施于诸氏族。'), ORD)),
       X3(1748, 1819, 'Burmese wars and Bhagyachandra', '缅甸战争与巴格亚钱德拉',
          'From the death of Pamheiba (1748): the succession wars, Alaungpaya\'s invasion (1758), the treaty with the Company (1762), Bhagyachandra\'s exile and restoration with Ahom help (1768), the Ras Lila, and Marjit Singh as a Burmese vassal, until the Burmese conquest (1819).',
          '自潘黑巴卒（1748年）起：继承之争，雍籍牙入侵（1758年），与公司订约（1762年），巴格亚钱德拉流亡并借阿洪之助复位（1768年），拉斯舞剧，及马吉特·辛格为缅甸藩臣，至缅甸征服（1819年）止。',
          J(12.5, 1790, 'the Imphal valley and hills, the Kabaw valley ceded to Burma in 1813', '因帕尔谷地与山地，卡包谷地于1813年割让缅甸', 0.26),
          CC(AGR, g('D', 'Repeatedly overrun by Burma; kings restored by Ahom arms.', '屡为缅甸所破；王赖阿洪兵力复位。'), g('B', 'Bhagyachandra\'s Ras Lila dance-drama and Vaishnava culture.', '巴格亚钱德拉之拉斯舞剧与毗湿奴派文化。'), T_STD,
             g('D', 'Fratricidal successions and Burmese-installed kings.', '手足相残之继承与缅甸所立之王。'), ORD))]
if A3:
    MP.append(X3(1826, 1834, 'Reign of Gambhir Singh', '甘比尔·辛格时期',
                 'Short phase: the span after a gap (Ph2 c). From Gambhir Singh\'s expulsion of the Burmese (1825–1826): the Manipur Levy, the subjection of the Naga hills, the treaty of Jiribam (1833), until the Kabaw Valley agreement and his death (1834).',
                 '短阶段：中断后之新时段（Ph2 c）。自甘比尔·辛格逐缅军（1825—1826年）起：曼尼普尔兵团，征服那加山地，吉里巴姆条约（1833年），至卡包谷地协议与其卒（1834年）止。',
                 J(19, 1830, 'the Imphal valley with the Naga and Kuki hills and the Kabaw valley', '因帕尔谷地并那加与库基山地及卡包谷地', 0.06),
                 CC(g('D', 'Country laid waste in the Seven Years Devastation.', '七年浩劫中国土荒芜。'), g('C', 'The British-paid levy expelled the Burmese.', '英国供饷之兵团逐出缅军。'), ORD, T_STD, KG,
                    g('D', 'Population carried off or fled during the Burmese occupation.', '缅甸占领期间人口被掳或逃散。'))))
else:
    MP += [X3(1826, 1850, 'Gambhir Singh and the regency', '甘比尔·辛格与摄政',
              'After the gap: from Gambhir Singh\'s expulsion of the Burmese (1825–1826): the Manipur Levy, the treaty of Jiribam (1833), the Kabaw Valley agreement (1834), the political agency (1835) and Nara Singh\'s regency and reign, until the accession of Chandrakirti Singh (1850).',
              '中断之后：自甘比尔·辛格逐缅军（1825—1826年）起：曼尼普尔兵团，吉里巴姆条约（1833年），卡包谷地协议（1834年），政治代表处（1835年）及那拉·辛格摄政与在位，至钱德拉基尔蒂·辛格即位（1850年）止。',
              J(19.5, 1830, 'the Imphal valley with the Naga and Kuki hills, the Kabaw valley to 1834', '因帕尔谷地并那加与库基山地，卡包谷地至1834年', 0.065),
              CC(g('D', 'Country laid waste in the Seven Years Devastation.', '七年浩劫中国土荒芜。'), g('C', 'The British-paid levy expelled the Burmese.', '英国供饷之兵团逐出缅军。'), ORD, T_STD, KG,
                 g('D', 'Population carried off or fled during the Burmese occupation.', '缅甸占领期间人口被掳或逃散。'))),
           X3(1850, 1891, 'Chandrakirti Singh to Kulachandra', '钱德拉基尔蒂·辛格至库拉钱德拉',
              'From the accession of Chandrakirti Singh (1850): the help to the British at Kohima (1879), the disputed successions after 1886 and the palace revolt of 1890, until the Anglo-Manipur War (1891).',
              '自钱德拉基尔蒂·辛格即位（1850年）起：援英于科希马（1879年），1886年后之继承纠纷及1890年宫廷政变，至英国—曼尼普尔战争（1891年）止。',
              J(21, 1870, 'Manipur within the Pemberton line', '彭伯顿线以内之曼尼普尔', 0.15),
              CC(AGR, ORD, g('B', 'Polo, Ras Lila and Vaishnava temples flourished.', '马球、拉斯舞剧与毗湿奴派神庙兴盛。'), T_STD, KG, ORD))]
SPEC[MAN] = MP

# --- Tripura Kingdom
TP = [X3(1400, 1490, 'Maha Manikya to Mukut Manikya', '摩诃·马尼基亚至穆库特·马尼基亚',
         'From Maha Manikya\'s foundation (c. 1400): the victory over Bengal and the title Manikya, the Rajmala begun under Dharma Manikya I, Ratna Manikya\'s capital at Rangamati and the succession struggles after him, until the accession of Dhanya Manikya (1490).',
         '自摩诃·马尼基亚立国（约1400年）起：胜孟加拉而称马尼基亚，达摩·马尼基亚一世始撰《拉吉马拉》，罗德那·马尼基亚都兰加马蒂及其后继承之争，至丹尼耶·马尼基亚即位（1490年）止。',
         J(16, 1450, 'the Tripura hills and the plains of Comilla and southern Sylhet', '特里普拉山地与库米拉及锡尔赫特南部平原', 0.55),
         CC(AGR, g('C', 'Won a victory over Bengal remembered in the title Manikya.', '胜孟加拉，以马尼基亚之号志之。'), g('C', 'The Rajmala chronicle begun in Bengali verse.', '始以孟加拉文韵文撰《拉吉马拉》。'), T_STD, KG, ORD)),
      X3(1490, 1567, 'Dhanya Manikya to Ananta Manikya', '丹尼耶·马尼基亚至阿南塔·马尼基亚',
         'From the accession of Dhanya Manikya (1490): the wars with the Bengal sultans for Chittagong, the conquests of Vijaya Manikya II in Sylhet and eastern Bengal, and Chilarai\'s campaign (1564), until the death of Ananta Manikya (1567).',
         '自丹尼耶·马尼基亚即位（1490年）起：与孟加拉诸苏丹争夺吉大港，维阇耶·马尼基亚二世征锡尔赫特与东孟加拉，及奇拉莱之役（1564年），至阿南塔·马尼基亚卒（1567年）止。',
         J(34, 1540, 'the Tripura hills with Comilla, Noakhali, southern Sylhet, Cachar and at times Chittagong', '特里普拉山地并库米拉、诺阿卡利、锡尔赫特南部、卡恰尔，时及吉大港', 1.15),
         CC(g('B', 'Silver tanka coinage and the rice plains of eastern Bengal.', '银坦卡铸币与东孟加拉之稻米平原。'), g('B', 'Took Chittagong and campaigned deep into Bengal.', '取吉大港，深入孟加拉征战。'),
            g('B', 'Temples, tanks and the Rajmala at court.', '神庙、水池与宫廷之《拉吉马拉》。'), T_STD, KG, ORD)),
      X3(1567, 1577, 'Udai Manikya I and Joy Manikya I', '乌代·马尼基亚一世与阇耶·马尼基亚一世',
         'From the usurpation of Udai Manikya I, a general and father-in-law of Ananta Manikya (1567, a new house: Ph2 b): the renaming of Rangamati as Udaipur and the reign of his son Joy Manikya I, until Amar Manikya restored the Manikya line (1577).',
         '自阿南塔·马尼基亚之岳父、将领乌代·马尼基亚一世篡位（1567年，新家族：Ph2 b）起：兰加马蒂改称乌代普尔及其子阇耶·马尼基亚一世之治，至阿马尔·马尼基亚复兴马尼基亚王统（1577年）止。',
         J(29, 1572, 'the Tripura hills with Comilla and southern Sylhet', '特里普拉山地并库米拉与锡尔赫特南部', 0.98),
         CC(AGR, ORD, ORD, T_STD, g('C', 'Usurping general\'s house ruling the old administration.', '篡位将领之家族统治旧有体制。'), ORD)),
      X3(1577, 1618, 'Amar Manikya to Yashodhar Manikya', '阿马尔·马尼基亚至亚肖达尔·马尼基亚',
         'From Amar Manikya\'s restoration of the Manikya line (1577): the Amarsagar tank, the wars with Arakan and Isa Khan, Rajdhar Manikya\'s Vaishnavism and Yashodhar Manikya\'s raids on Bhulua, until the Mughal conquest (1618).',
         '自阿马尔·马尼基亚复兴马尼基亚王统（1577年）起：阿马尔萨加尔水池，与若开及伊萨汗之战，拉吉达尔·马尼基亚之毗湿奴派及亚肖达尔·马尼基亚袭布卢阿，至莫卧儿征服（1618年）止。',
         J(26, 1600, 'the Tripura hills with Comilla, the plains reduced by Arakan and the Bhuyans', '特里普拉山地并库米拉，平原为若开与布扬诸地主所削', 0.9),
         CC(AGR, g('C', 'Lost Chittagong to Arakan; the army declined under Yashodhar.', '吉大港失于若开；亚肖达尔时军力衰退。'), g('B', 'Vaishnava patronage and the Amarsagar and temple works.', '护持毗湿奴派，修阿马尔萨加尔与神庙。'), T_STD, KG, ORD)),
      X3(1626, 1661, 'Kalyan Manikya and Govinda Manikya', '卡利扬·马尼基亚与戈文达·马尼基亚',
         'After the gap: from Kalyan Manikya\'s election (1626): the restored administration and army, the wars with the Mughals, Shah Shuja\'s campaign (1658) and Govinda Manikya\'s first reign, until Chhatra Manikya took the throne with Mughal help (1661).',
         '中断之后：自卡利扬·马尼基亚被推立（1626年）起：重整政务与军队，与莫卧儿之战，沙·舒贾之役（1658年）及戈文达·马尼基亚之首次在位，至查特拉·马尼基亚借莫卧儿之助登位（1661年）止。',
         J(22, 1640, 'the Tripura hills with Comilla', '特里普拉山地并库米拉', 0.75),
         CC(AGR, g('C', 'Repulsed Mughal attacks until defeated by Shah Shuja (1658).', '屡退莫卧儿进攻，至1658年为沙·舒贾所败。'), g('C', 'Kali temple and land grants to Brahmins.', '迦梨神庙及赐婆罗门土地。'), T_STD,
            g('C', 'Administration and army reorganised after the occupation.', '占领后重整政务与军队。'), ORD)),
      X3(1661, 1732, 'Chhatra Manikya to Mukunda Manikya', '查特拉·马尼基亚至穆昆达·马尼基亚',
         'From Chhatra Manikya\'s accession with Mughal help (1661): the tribute of elephants, Govinda Manikya\'s second reign with the Rajmala\'s third part, and the reigns of Rama, Ratna II, Mahendra and Dharma II, until Jagat Manikya\'s seizure of the plains (1732).',
         '自查特拉·马尼基亚借莫卧儿之助即位（1661年）起：贡象，戈文达·马尼基亚第二次在位与《拉吉马拉》第三部，及罗摩、罗德那二世、摩亨陀罗与达摩二世诸王，至贾格特·马尼基亚夺取平原（1732年）止。',
         J(20, 1700, 'the Tripura hills with the Comilla plains on the Mughal rent-roll', '特里普拉山地并列入莫卧儿税册之库米拉平原', 0.7),
         CC(AGR, ORD, g('B', 'Govinda Manikya\'s patronage of letters and Bengali translations.', '戈文达·马尼基亚护持文学与孟加拉文译经。'), T_STD, KG, ORD))]
T_P7E = 1748 if A4 else 1760
TP.append(X3(1732, T_P7E, 'Jagat Manikya to ' + ('Vijaya Manikya III' if A4 else 'Shamsher Gazi'), '贾格特·马尼基亚至' + ('维阇耶·马尼基亚三世' if A4 else '沙姆舍尔·加齐'),
             'From Jagat Manikya\'s seizure of the plains with the Nawab\'s troops (1732): Chakla Roshnabad as a zamindari of Bengal, the succession struggles of Mukunda, Joy II and Indra II, ' + ('until Shamsher Gazi took Udaipur (1748).' if A4 else 'and Shamsher Gazi\'s rule through Lakshman Manikya (1748–1760), until Krishna Manikya\'s recovery (1760).'),
             '自贾格特·马尼基亚借纳瓦卜之兵夺取平原（1732年）起：罗什纳巴德成为孟加拉之地主领地，穆昆达、阇耶二世与因陀罗二世之继承争斗，' + ('至沙姆舍尔·加齐夺乌代普尔（1748年）止。' if A4 else '及沙姆舍尔·加齐借拉克什曼·马尼基亚统治（1748—1760年），至克里希纳·马尼基亚收复（1760年）止。'),
             J(13, 1740, 'the Tripura hills, the plains held as a Bengal zamindari', '特里普拉山地，平原作为孟加拉地主领地', 0.32),
             CC(AGR, g('D', 'Lost the plains to the Nawab\'s men and Udaipur to Shamsher Gazi.', '平原失于纳瓦卜之人，乌代普尔失于沙姆舍尔·加齐。'), ORD, T_STD,
                g('D', 'Rival princes enthroned by Bengal officials and a zamindar.', '敌对王子为孟加拉官员与地主所立。'), ORD)))
T_LAST_E = 'until the Company installed Durga Manikya (1809).' if A5 else 'until Lieutenant Mathews\' expedition and the Nawab\'s choice of Balaram Manikya (1761).'
T_LAST_Z = '至公司立杜尔加·马尼基亚（1809年）止。' if A5 else '至马修斯中尉远征及纳瓦卜立巴拉拉姆·马尼基亚（1761年）止。'
TP.append(X3(1760, TR_E, 'Krishna Manikya to Rama Ganga Manikya' if A5 else 'Krishna Manikya\'s recovery', '克里希纳·马尼基亚至罗摩·甘加·马尼基亚' if A5 else '克里希纳·马尼基亚之收复',
             ('' if A5 else 'Short phase: ' + ('the span after a gap (Ph2 c). ' if A4 else 'the last year before the end. ')) + ('After the gap: ' if A4 else '') + 'From Krishna Manikya\'s recovery with Mir Qasim\'s help and his move to Agartala (1760): ' + ('the Company\'s diwani over the plains (1765), Rajdhar Manikya II and Rama Ganga Manikya, ' if A5 else '') + T_LAST_E,
             ('' if A5 else '短阶段：' + ('中断后之新时段（Ph2 c）。' if A4 else '终结前之末一年。')) + ('中断之后：' if A4 else '') + '自克里希纳·马尼基亚借米尔·卡西姆之助收复并迁驻阿加尔塔拉（1760年）起：' + ('公司取得平原财政权（1765年），拉吉达尔·马尼基亚二世与罗摩·甘加·马尼基亚，' if A5 else '') + T_LAST_Z,
             J(11, 1790 if A5 else 1761, 'Hill Tippera, with the Roshnabad estate held as a zamindari', '山地蒂珀拉，罗什纳巴德庄园作为地主领地', 0.15),
             CC(AGR, g('D', 'Depended on the Nawab and the Company against rivals.', '仰赖纳瓦卜与公司以抗敌对者。'), ORD, T_STD, g('C' if A5 else 'D', 'Hill administration kept; plains revenue owed to Bengal.' if A5 else 'King restored by the Nawab, then displaced.', '保留山地治理；平原税赋归孟加拉。' if A5 else '王为纳瓦卜所复立，旋被取代。'), ORD)))
SPEC[TRI] = TP

for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {
    CHU: [(J(12, 1430, 'the north bank of the upper Brahmaputra from Parshuram Kund to the Subansiri (Lakhimpur, Dhemaji, Tinsukia)', '上布拉马普特拉河北岸，自帕拉舒拉姆池至苏班西里河（拉金普尔、德马吉、廷苏基亚）', 0.17),
           CC(g('B', 'Rural industries, trade and a surplus economy; the most advanced local state.', '乡村手工业、贸易与剩余经济；当地最先进之国。'), g('C', 'Killed the Ahom king Sutuphaa (1376); held off the Ahoms.', '杀阿洪王苏图法（1376年）；抵御阿洪。'),
              g('C', 'Sanskrit grants and the Tamreshvari temple.', '梵文施地文书与檀罗湿婆利神庙。'), T_STD, KG, ORD)),
          (J(11, 1518, 'the Chutia lands north of the Brahmaputra, losing Habung (1512)', '布拉马普特拉河以北之楚蒂亚领土，失哈邦（1512年）', 0.155),
           CC(g('B', 'Artisans and smiths later prized by the Ahom victors.', '工匠铁匠为阿洪胜利者所重。'), g('C', 'Lost the war of 1512–1523 to the Ahoms.', '1512—1523年之战败于阿洪。'), ORD,
              g('B', 'Hand-cannons and great guns captured by the Ahoms (1523).', '手铳与巨炮为阿洪所获（1523年）。'), KG, ORD))],
    DIM: [(J(16, 1520, 'the Dhansiri valley and the North Cachar Hills from the Dikhow to the Kolong', '自迪库河至科隆河之丹西里河谷与北卡恰尔山区', 0.17),
           CC(AGR_LE, g('C', 'Forced the Ahoms to sue for peace (1490) but lost Dimapur (1536).', '迫阿洪求和（1490年），然失迪马普尔（1536年）。'), le('C', 'carved pillars at Dimapur; Sanskrit coin legend (1520).', '迪马普尔之雕刻石柱；梵文钱币铭文（1520年）。'),
              g('C', 'Brick walls and gateway at Dimapur.', '迪马普尔之砖墙与城门。'), KG, ORD_LE)),
          (J(21, 1590, 'the North Cachar Hills with Dimarua, the Dhansiri valley and parts of eastern Sylhet', '北卡恰尔山区并迪马鲁阿、丹西里河谷与锡尔赫特东部之一部', 0.24),
           CC(AGR, g('B', 'Satrudaman conquered Dimarua and Sylhet and struck coins there.', '沙特鲁达曼征服迪马鲁阿与锡尔赫特并铸币。'), ORD, T_STD, g('C', 'King with a clan assembly (Mel) and ministers.', '国王与氏族会议（梅尔）及大臣共治。'), ORD)),
          (J(17, 1650, 'the North Cachar Hills and Dimarua, withdrawn from the Dhansiri valley', '北卡恰尔山区与迪马鲁阿，退出丹西里河谷', 0.21),
           CC(AGR, ORD, g('C', 'Kacharir Niyam rules; Sanskritised court.', '《卡恰里法典》；梵化之宫廷。'), T_STD, g('C', 'King with a clan assembly (Mel) and ministers.', '国王与氏族会议（梅尔）及大臣共治。'), ORD)),
          (J(12.5, 1725, 'the North Cachar Hills around Maibang', '迈邦周围之北卡恰尔山区', 0.15),
           CC(AGR_LE, g('D', 'Capital destroyed by Rudra Singha; an Ahom tributary.', '都城为鲁德拉·辛哈所毁；为阿洪藩属。'), ORD_LE, T_LE, KG, ORD_LE)),
          (J(11.5, 1790, 'the Cachar plains and the North Cachar Hills', '卡恰尔平原与北卡恰尔山区', 0.2),
           CC(AGR, ORD, g('C', 'Brahmanical court at Khaspur; the royal conversion (1790).', '卡斯布尔之婆罗门化宫廷；王室改宗（1790年）。'), T_STD, KG, ORD))],
    JAI: [(J(6.8, 1590, 'the Jaintia Hills and the plains north of the Barak', '贾因蒂亚山与巴拉克河以北平原', 0.19),
           CC(AGR_LE, g('C', 'Resisted Chilarai and lost its king; paid the Koch tribute.', '抵抗奇拉莱而王死；向科奇纳贡。'), le('C', 'megaliths and the Jayanti Devi cult.', '巨石与贾扬蒂女神崇拜。'), T_LE, KG, ORD_LE)),
          (J(7.5, 1660, 'the Jaintia Hills with the Sylhet plains north of the Surma and Barak', '贾因蒂亚山并苏尔马河与巴拉克河以北之锡尔赫特平原', 0.22),
           CC(g('C', 'Lime quarries and plains trade; coinage from 1669.', '石灰采场与平原贸易；1669年起铸币。'), g('C', 'Fought the Kacharis and raided Mughal Sylhet.', '与卡恰里交战，侵扰莫卧儿之锡尔赫特。'), ORD, T_STD, KG, ORD)),
          (J(7.4, 1740, 'the Jaintia Hills and the Sylhet plains', '贾因蒂亚山与锡尔赫特平原', 0.23),
           CC(g('C', 'Lime quarries and plains trade; coinage.', '石灰采场与平原贸易；铸币。'), g('D', 'Capital sacked by the Ahoms (1707); king died captive.', '都城为阿洪所掠（1707年）；王被俘而死。'), ORD, T_STD, KG, ORD)),
          (J(7.2, 1800, 'the Jaintia Hills and the plains north of the Surma', '贾因蒂亚山与苏尔马河以北平原', 0.21),
           CC(g('C', 'Lime supplied to the Bengal delta.', '向孟加拉三角洲供应石灰。'), ORD, ORD, T_STD, KG, g('C', 'Human sacrifices continued at the royal shrines.', '王室神庙仍行人祭。')))]}
if PAT:
    ADDSPEC[PAT] = [(J(2, 1215, 'the Mainamati–Lalmai hills and the surrounding Comilla plain', '迈纳马蒂—拉尔迈山及周围库米拉平原', 0.11),
                     CC(AGR_LE, le('C', 'no wars attested.', '无战事见于记载。'), le('C', 'Buddhist monastery at Pattikera.', '帕蒂克拉之佛寺。'), T_LE, KG, ORD_LE))]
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
            d.move_rulers([rid], pid, reason='belongs to this polity (S163)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
KING, RAJA, MRJ, QUEEN, SWG, MDG = 'title.king', 'title.raja', 'title.maharaja', 'title.queen', 'title.swargadeo', 'title.meidingu'

# Ahom Kingdom (enwiki "Ahom dynasty", table of kings; interregna not stored)
LA = ('enwiki "Ahom dynasty"', '英文维基“阿洪王朝”')
AH_ROWS = [
    ('R023615', 'Sukaphaa', '苏卡法', 1228, 1268, KING, 'founder; settled at Charaideo (1253)', '开国者；定居查莱碉（1253年）', ''),
    (None, 'Suteuphaa', '苏腾法', 1268, 1281, KING, 'son of Sukaphaa', '苏卡法之子', ''),
    (None, 'Subinphaa', '苏宾法', 1281, 1293, KING, 'son of Suteuphaa', '苏腾法之子', ''),
    (None, 'Sukhaangphaa', '苏康法', 1293, 1332, KING, 'son of Subinphaa; married a Kamata princess', '苏宾法之子；娶卡马塔公主', ''),
    (None, 'Sukhrangpha', '苏克朗法', 1332, 1364, KING, 'son of Sukhaangphaa; an interregnum followed (1364–1369)', '苏康法之子；其后空位（1364—1369年）', ''),
    (None, 'Sutuphaa', '苏图法', 1369, 1376, KING, 'killed by the Chutia king; an interregnum followed (1376–1380)', '为楚蒂亚王所杀；其后空位（1376—1380年）', ''),
    (None, 'Tyao Khamti', '提奥·坎提', 1380, 1389, KING, 'brother of Sutuphaa; assassinated; an interregnum followed (1389–1397)', '苏图法之弟；遇刺；其后空位（1389—1397年）', ''),
    (None, 'Sudangphaa', '苏当法', 1397, 1407, KING, 'Baamuni Konwar, raised in a Brahmin household; installed by the great Gohains', '巴穆尼王子，长于婆罗门之家；由大戈海因所立', 'Bamuni Konwar'),
    (None, 'Sujangphaa', '苏章法', 1407, 1422, KING, '', '', ''),
    (None, 'Suphakphaa', '苏帕克法', 1422, 1439, KING, '', '', ''),
    (None, 'Susenphaa', '苏森法', 1439, 1488, KING, '', '', ''),
    (None, 'Suhenphaa', '苏亨法', 1488, 1493, KING, 'assassinated', '遇刺', ''),
    (None, 'Supimphaa', '苏平法', 1493, 1497, KING, '', '', ''),
    ('R023616', 'Suhungmung', '苏洪蒙', 1497, 1539, SWG, 'Swarganarayana, Dihingia Raja I; assassinated', '斯瓦尔加那罗延，迪兴吉亚王一世；遇刺', 'Dihingia Raja'),
    (None, 'Suklenmung', '苏克伦蒙', 1539, 1552, SWG, 'Garhgayaan Raja; moved the capital to Garhgaon', '加尔冈王；迁都加尔冈', 'Garhgayan Raja'),
    (None, 'Sukhaamphaa', '苏坎法', 1552, 1603, SWG, 'Khora Raja; the Koch occupation of Garhgaon (1562–1563)', '跛王；科奇占加尔冈（1562—1563年）', 'Khora Raja'),
    ('R023617', 'Susenghphaa', '苏森格法', 1603, 1641, SWG, 'Pratap Singha, Burha Raja', '普拉塔普·辛哈，老王', 'Pratap Singha'),
    (None, 'Suramphaa', '苏拉姆法', 1641, 1644, SWG, 'Jayaditya Singha, Bhoga Raja; deposed', '阇耶迭多·辛哈，享乐王；被废', 'Jayaditya Singha'),
    (None, 'Sutingphaa', '苏廷法', 1644, 1648, SWG, 'Noriya Raja; deposed', '病王；被废', 'Noriya Raja'),
    (None, 'Sutamla', '苏塔姆拉', 1648, 1663, SWG, 'Jayadhwaj Singha, Bhoganiya Raja; first Ahom king formally initiated into Hinduism (1648)', '阇耶特瓦阇·辛哈，出逃王；首位正式入印度教之阿洪王（1648年）', 'Jayadhwaj Singha'),
    (None, 'Supangmung', '苏庞蒙', 1663, 1670, SWG, 'Chakradhwaj Singha; cousin of Sutamla', '恰克拉特瓦阇·辛哈；苏塔姆拉之堂兄弟', 'Chakradhwaj Singha'),
    (None, 'Sunyatphaa', '苏尼亚特法', 1670, 1672, SWG, 'Udayaditya Singha; deposed', '乌达亚迭多·辛哈；被废', 'Udayaditya Singha'),
    (None, 'Suklamphaa', '苏克兰法', 1672, 1674, SWG, 'Ramadhwaj Singha; poisoned', '罗摩特瓦阇·辛哈；被毒杀', 'Ramadhwaj Singha'),
    (None, 'Suhung', '苏洪', 1674, 1675, SWG, 'Samaguria Raja Khamjang; reigned 21 days, deposed', '萨马古里亚王坎章；在位21日，被废', 'Samaguria Raja'),
    (None, 'Gobar Roja', '戈巴尔王', 1675, 1675, SWG, 'great-grandson of Suhungmung; reigned 24 days, deposed', '苏洪蒙之曾孙；在位24日，被废', 'Gobar Raja'),
    (None, 'Sujinphaa', '苏金法', 1675, 1677, SWG, 'Arjun Konwar, Dihingia Raja II; deposed, suicide', '阿周那王子，迪兴吉亚王二世；被废，自尽', 'Arjun Konwar'),
    (None, 'Sudoiphaa', '苏多伊法', 1677, 1679, SWG, 'Parvatia Raja; deposed and killed', '山王；被废并被杀', 'Parvatia Raja'),
    (None, 'Sulikphaa', '苏利克法', 1679, 1681, SWG, 'Ratnadhwaj Singha, Lora Raja; deposed and killed', '罗德那特瓦阇·辛哈，童王；被废并被杀', 'Ratnadhwaj Singha'),
    ('R023618', 'Supaatphaa', '苏帕特法', 1681, 1696, SWG, 'Gadadhar Singha, son of Gobar Roja; founder of the Tungkhungia line', '加达塔尔·辛哈，戈巴尔王之子；通昆加世系之祖', 'Gadadhar Singha'),
    ('R023619', 'Sukhrungphaa', '苏克容法', 1696, 1714, SWG, 'Rudra Singha; founded Rangpur', '鲁德拉·辛哈；建朗布尔', 'Rudra Singha'),
    (None, 'Sutanphaa', '苏坦法', 1714, 1744, SWG, 'Siba Singha; gave the royal umbrella to his queens as Bar-Raja', '西巴·辛哈；以王伞授诸后为女王', 'Siba Singha'),
    (None, 'Sunenphaa', '苏嫩法', 1744, 1751, SWG, 'Pramatta Singha; built the Rang Ghar', '普拉马塔·辛哈；建朗加尔', 'Pramatta Singha'),
    (None, 'Suremphaa', '苏伦法', 1751, 1769, SWG, 'Rajeswar Singha', '拉杰斯瓦尔·辛哈', 'Rajeswar Singha'),
    (None, 'Sunyeophaa', '苏尼奥法', 1769, 1780, SWG, 'Lakshmi Singha; captured by the Moamorias (1769) and restored (11 April 1770)', '拉克什米·辛哈；为莫阿莫里亚所俘（1769年），后复位（1770年4月11日）', 'Lakshmi Singha'),
    (None, 'Suhitpangphaa', '苏希特庞法', 1780, 1795, SWG, 'Gaurinath Singha; moved to Jorhat', '高里纳特·辛哈；迁焦尔哈德', 'Gaurinath Singha'),
    (None, 'Suklingphaa', '苏克林法', 1795, 1811, SWG, 'Kamaleswar Singha; died of smallpox', '卡马莱斯瓦尔·辛哈；死于天花', 'Kamaleswar Singha'),
    ('R023620', 'Sudingphaa', '苏丁法', 1811, 1818, SWG, 'Chandrakanta Singha, first reign; restored by the Burmese (1817); deposed', '钱德拉坎塔·辛哈，首次在位；为缅军复立（1817年）；被废', 'Chandrakanta Singha'),
    ('R023621', 'Purandar Singha', '布兰达尔·辛哈', 1818, 1819, SWG, 'first reign; installed by Ruchinath Burhagohain, deposed by the Burmese', '首次在位；为鲁奇纳特·布尔哈戈海因所立，为缅军所废', ''),
    ('R023622', 'Sudingphaa', '苏丁法', 1819, 1821, SWG, 'Chandrakanta Singha, second reign; reinstated by the Burmese (9 March 1819); fled the capital (1821) and fought on until defeated at Assam Chokey (June 1822)', '钱德拉坎塔·辛哈，第二次在位；为缅军复立（1819年3月9日）；弃都出逃（1821年），续战至阿萨姆关败北（1822年6月）', 'Chandrakanta Singha'),
    ('R023623', 'Jogeswar Singha', '约盖斯瓦尔·辛哈', 1821, 1822, SWG, 'installed by Mingimaha Tilowa (November 1821), a puppet of the Burmese; removed after their victory (1822; some sources: 1825)', '为明吉摩诃·提洛瓦所立（1821年11月），缅人之傀儡；缅军获胜后被废（1822年；或作1825年）', '')]
for rid, en, zh, s, e, ti, xe, xz, ae in AH_ROWS:
    R(AHO, rid, en, zh, s, e, ti, lst=LA, src='enwiki;eb1911_ahom' if s < 1700 else 'enwiki;eb1911_assam', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh if ae else '')

# Manipur Kingdom (enwiki "List of kings of the Ningthouja dynasty"; dates before c. 1485 from the chronicle's later recensions)
LM = ('enwiki "List of kings of the Ningthouja dynasty"', '英文维基“宁托贾王朝君主列表”')
MN_EARLY = [('Loiyumba', '洛伊永巴', 1110, 1122, 'reigned 1074–1122 in the chronicle; the span is counted from his constitution (c. 1110)', '编年史作在位1074—1122年；时段自其法典（约1110年）起计'),
            ('Loitongba', '洛伊通巴', 1122, 1150, '', ''), ('Atom Yoiremba', '阿托姆·约伊伦巴', 1150, 1163, '', ''), ('Iwanthaba', '伊万塔巴', 1163, 1195, '', ''),
            ('Thawanthaba', '塔万塔巴', 1195, 1231, '', ''), ('Chingthang Lanthaba', '钦塘·兰塔巴', 1231, 1242, '', ''), ('Thingbai Shelhongba', '廷拜·谢洪巴', 1242, 1247, '', ''),
            ('Puranthaba', '普兰塔巴', '', 1263, '', ''), ('Khumomba', '库蒙巴', 1263, 1278, '', ''), ('Moiramba', '莫伊兰巴', 1278, 1302, '', ''),
            ('Thangbi Lanthaba', '唐比·兰塔巴', 1302, 1324, '', ''), ('Kongyamba', '孔扬巴', 1324, 1335, '', ''), ('Telheiba', '特尔黑巴', 1335, 1355, '', ''),
            ('Tonaba', '托纳巴', 1355, 1359, '', ''), ('Tabungba', '塔崩巴', 1359, 1394, '', ''), ('Lairenba', '莱伦巴', 1394, 1399, '', ''),
            ('Punsiba', '彭西巴', 1404, 1432, '', ''), ('Ningthoukhomba', '宁陶孔巴', 1432, 1467, 'raided Akla in the Kabaw valley (1443)', '袭卡包谷地之阿克拉（1443年）')]
if A2:
    for en, zh, s, e, xe, xz in MN_EARLY:
        R(MAN, None, en, zh, s, e, MDG, sp='circa' if s == 1110 else 'exact', cert='disputed', lst=LM, x_en=xe, x_zh=xz)
MN_LATE = [
    (None, 'Senbi Kiyamba', '森比·基扬巴', 1467, 1508, 'Kyamba; took Kyang with the Pong king Khekhomba (1470)', '基扬巴；与孟拱王克孔巴合取景栋（1470年）', 'Kyamba', 'disputed'),
    (None, 'Koiremba', '科伊伦巴', 1508, 1512, '', '', '', 'disputed'), (None, 'Lamkyamba', '兰基扬巴', 1512, 1523, '', '', '', 'probable'),
    (None, 'Nonginphaba', '农金法巴', 1523, 1524, '', '', '', 'probable'), (None, 'Kabomba', '卡蓬巴', 1524, 1542, '', '', '', 'probable'),
    (None, 'Tangjamba', '唐扎巴', 1542, 1545, '', '', '', 'probable'), (None, 'Chalamba', '查兰巴', 1545, 1562, '', '', '', 'probable'),
    (None, 'Senbi Mungyamba', '森比·蒙扬巴', 1562, 1597, 'submitted to Bayinnaung and to Chilarai', '臣服莽应龙与奇拉莱', '', 'probable'),
    (None, 'Khagemba', '卡格姆巴', 1597, 1652, 'defeated the Shans and Prince Shalungba\'s Bengali troops', '败掸人及沙隆巴王子之孟加拉兵', '', 'probable'),
    (None, 'Khunjaoba', '昆焦巴', 1652, 1666, '', '', '', 'probable'), (None, 'Paikhomba', '派孔巴', 1666, 1697, '', '', '', 'probable'),
    (None, 'Charairongba', '查赖龙巴', 1697, 1709, '', '', '', 'probable'),
    ('R023652', 'Pamheiba', '潘黑巴', 1709, 1748, 'Gharib Nawaz; made Gaudiya Vaishnavism the state religion and named the kingdom Manipur (1724)', '加里卜·纳瓦兹；立高迪亚毗湿奴派为国教，定国名为曼尼普尔（1724年）', 'Gharib Nawaz', 'probable'),
    (None, 'Chitsai', '奇特赛', 1748, 1751, '', '', '', 'probable'), (None, 'Bharatsai', '巴拉特赛', 1752, 1752, '', '', '', 'probable'),
    (None, 'Gaurisiam', '高里希亚姆', 1753, 1759, 'first reign', '首次在位', '', 'probable'),
    (None, 'Bhagyachandra', '巴格亚钱德拉', 1759, 1760, 'Ching-Thang Khomba, first reign', '钦塘孔巴，首次在位', 'Ching-Thang Khomba', 'probable'),
    (None, 'Gaurisiam', '高里希亚姆', 1761, 1763, 'second reign', '第二次在位', '', 'probable'),
    ('R023653', 'Bhagyachandra', '巴格亚钱德拉', 1763, 1798, 'second reign; exiled by the Burmese (1764) and restored with Ahom help (1768); the Ras Lila', '第二次在位；为缅军所逐（1764年），借阿洪之助复位（1768年）；拉斯舞剧', 'Ching-Thang Khomba', 'probable'),
    (None, 'Rabinchandra', '拉宾钱德拉', 1798, 1801, 'Harshachandra, Labanyachandra; son of Bhagyachandra', '哈尔沙钱德拉，拉班亚钱德拉；巴格亚钱德拉之子', 'Labanyachandra', 'probable'),
    (None, 'Madhuchandra', '马图钱德拉', 1801, 1804, '', '', '', 'probable'),
    (None, 'Chourjit Singh', '乔尔吉特·辛格', 1804, 1814, 'expelled by Marjit with Burmese help', '为马吉特借缅军所逐', '', 'probable'),
    (None, 'Marjit Singh', '马吉特·辛格', 1814, 1819, 'installed by Bodawpaya (1812/1814 in different sources) and ceded the Kabaw valley; expelled by the Burmese (1819)', '孟云所立（诸说1812或1814年），割卡包谷地；为缅军所逐（1819年）', '', 'probable')]
for rid, en, zh, s, e, xe, xz, ae, ce in MN_LATE:
    R(MAN, rid, en, zh, s, e, MDG, cert=ce, lst=LM, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh if ae else '')
R(MAN, 'R023654', 'Gambhir Singh', '甘比尔·辛格', 1826, 1834, RAJA, lst=LM, src='enwiki;kamei_manipur',
  x_en='Chinglen Nongdrenkhomba; expelled the Burmese (1825–1826); died 9 January 1834', x_zh='钦伦·农德伦孔巴；逐缅军（1825—1826年）；卒于1834年1月9日', alt_en='Chinglen Nongdrenkhomba', alt_zh='钦伦·农德伦孔巴')
if A3:
    DROP('R023655', 'Chandrakirti Singh (1850–1886) reigned after the end (1834), under British protection (S163 D3 a)')
    DROP('R023656', 'Kulachandra Singh (1890–1891) reigned after the end (1834), under British protection (S163 D3 a)')
else:
    R(MAN, None, 'Chandrakirti Singh', '钱德拉基尔蒂·辛格', 1834, 1844, RAJA, lst=LM, x_en='first reign, aged one, under the regency of Nara Singh', x_zh='首次在位，时年一岁，那拉·辛格摄政')
    R(MAN, None, 'Nara Singh', '那拉·辛格', 1844, 1850, RAJA, lst=LM, x_en='regent from 1834; took the throne after an attempt on his life', x_zh='1834年起摄政；遇刺未遂后登位')
    R(MAN, None, 'Debendro Singh', '德本德罗·辛格', 1850, 1850, RAJA, lst=LM, x_en='given the title of raja by the British; three months', x_zh='英国授以罗阇称号；在位三个月')
    R(MAN, 'R023655', 'Chandrakirti Singh', '钱德拉基尔蒂·辛格', 1850, 1886, RAJA, lst=LM, x_en='second reign; KCSI', x_zh='第二次在位；获印度之星勋章')
    R(MAN, None, 'Surchandra Singh', '苏尔钱德拉·辛格', 1886, 1890, RAJA, lst=LM, x_en='left for Cachar after the palace revolt (1890)', x_zh='宫廷政变后赴卡恰尔（1890年）')
    R(MAN, 'R023656', 'Kulachandra Singh', '库拉钱德拉·辛格', 1890, 1891, RAJA, lst=LM, x_en='deposed and transported after the Anglo-Manipur War', x_zh='英国—曼尼普尔战争后被废并流放')

# Tripura Kingdom (enwiki "Manikya dynasty", rulers table; numismatic chronology)
LT = ('enwiki "Manikya dynasty"', '英文维基“马尼基亚王朝”')
TR_ROWS = [
    ('Mahā Māṇikya', '摩诃·马尼基亚', 1400, 1431, 'circa', 'Chhengthung Fa; founder of the kingdom', '臣通法；王国创建者', 'Maha Manikya'),
    ('Dharma Māṇikya I', '达摩·马尼基亚一世', 1431, 1462, 'exact', 'Dangar Fa; the Rajmala begun at his court', '当加法；其宫廷始撰《拉吉马拉》', 'Dharma Manikya I'),
    ('Ratna Māṇikya I', '罗德那·马尼基亚一世', 1462, 1487, 'exact', 'moved the capital to Rangamati', '迁都兰加马蒂', 'Ratna Manikya I'),
    ('Pratāpa Māṇikya', '普拉塔帕·马尼基亚', 1487, 1487, 'circa', '', '', 'Pratap Manikya'),
    ('Vijaya Māṇikya I', '维阇耶·马尼基亚一世', 1488, 1488, 'exact', 'possibly son of Pratap Manikya', '或为普拉塔帕·马尼基亚之子', 'Vijaya Manikya I'),
    ('Mukuṭa Māṇikya', '穆库特·马尼基亚', 1489, 1489, 'exact', '', '', 'Mukut Manikya'),
    ('Dhanya Māṇikya', '丹尼耶·马尼基亚', 1490, 1515, 'exact', 'expanded into eastern Bengal and Chittagong', '扩张至东孟加拉与吉大港', 'Dhanya Manikya'),
    ('Dhvaja Māṇikya', '特瓦阇·马尼基亚', 1515, 1520, 'exact', '', '', 'Dhwaja Manikya'),
    ('Deva Māṇikya', '提婆·马尼基亚', 1520, 1530, 'exact', '', '', 'Deva Manikya'),
    ('Indra Māṇikya I', '因陀罗·马尼基亚一世', 1530, 1532, 'exact', '', '', 'Indra Manikya I'),
    ('Vijaya Māṇikya II', '维阇耶·马尼基亚二世', 1532, 1563, 'exact', 'campaigned in Sylhet and eastern Bengal', '征锡尔赫特与东孟加拉', 'Vijaya Manikya II'),
    ('Ananta Māṇikya', '阿南塔·马尼基亚', 1563, 1567, 'exact', '', '', 'Ananta Manikya'),
    ('Udaya Māṇikya I', '乌代·马尼基亚一世', 1567, 1573, 'exact', 'Gopi Prasad, father-in-law of Ananta Manikya; supplanted the Manikya line', '戈皮·普拉萨德，阿南塔·马尼基亚之岳父；取代马尼基亚王统', 'Udai Manikya I'),
    ('Jaya Māṇikya I', '阇耶·马尼基亚一世', 1573, 1577, 'exact', 'son of Udai Manikya I; killed by Amar Manikya', '乌代·马尼基亚一世之子；为阿马尔·马尼基亚所杀', 'Joy Manikya I'),
    ('Amara Māṇikya', '阿马尔·马尼基亚', 1577, 1586, 'exact', 'son of Deva Manikya; restored the Manikya line', '提婆·马尼基亚之子；复兴马尼基亚王统', 'Amar Manikya'),
    ('Rājadhara Māṇikya I', '拉吉达尔·马尼基亚一世', 1586, 1600, 'exact', '', '', 'Rajdhar Manikya I'),
    ('Īśvara Māṇikya', '伊湿伐罗·马尼基亚', 1600, 1600, 'exact', '', '', 'Ishwar Manikya'),
    ('Yaśodhara Māṇikya', '亚肖达尔·马尼基亚', 1600, 1618, 'exact', 'taken captive by the Mughals (1618); died at Mathura (1623)', '为莫卧儿所俘（1618年）；卒于马图拉（1623年）', 'Yashodhar Manikya'),
    ('Kalyāṇa Māṇikya', '卡利扬·马尼基亚', 1626, 1660, 'exact', 'of a cadet branch, elected by the nobles after the Mughal withdrawal', '出自旁支，莫卧儿撤军后为贵族所推立', 'Kalyan Manikya'),
    ('Govinda Māṇikya', '戈文达·马尼基亚', 1660, 1661, 'exact', 'first reign', '首次在位', 'Govinda Manikya'),
    ('Chatra Māṇikya', '查特拉·马尼基亚', 1661, 1667, 'exact', 'took the throne with Mughal help', '借莫卧儿之助登位', 'Chhatra Manikya'),
    ('Govinda Māṇikya', '戈文达·马尼基亚', 1667, 1676, 'exact', 'second reign, restored with Arakanese help; tribute of five elephants to the Mughals', '第二次在位，借若开之助复位；岁贡莫卧儿五象', 'Govinda Manikya'),
    ('Rāma Māṇikya', '罗摩·马尼基亚', 1676, 1685, 'exact', '', '', 'Rama Manikya'),
    ('Ratna Māṇikya II', '罗德那·马尼基亚二世', 1685, 1693, 'exact', 'first reign', '首次在位', 'Ratna Manikya II'),
    ('Narendra Māṇikya', '那连陀罗·马尼基亚', 1693, 1695, 'exact', '', '', 'Narendra Manikya'),
    ('Ratna Māṇikya II', '罗德那·马尼基亚二世', 1695, 1712, 'exact', 'second reign', '第二次在位', 'Ratna Manikya II'),
    ('Mahendra Māṇikya', '摩亨陀罗·马尼基亚', 1712, 1714, 'exact', '', '', 'Mahendra Manikya'),
    ('Dharma Māṇikya II', '达摩·马尼基亚二世', 1714, 1725, 'exact', 'first reign', '首次在位', 'Dharma Manikya II'),
    ('Jagat Māṇikya', '贾格特·马尼基亚', 1725, 1729, 'exact', 'seized the plains with the Nawab\'s troops; his article dates the seizure to 1732', '借纳瓦卜之兵夺取平原；其条目系于1732年', 'Jagat Manikya'),
    ('Dharma Māṇikya II', '达摩·马尼基亚二世', 1729, 1729, 'exact', 'second reign', '第二次在位', 'Dharma Manikya II'),
    ('Mukunda Māṇikya', '穆昆达·马尼基亚', 1729, 1739, 'exact', '', '', 'Mukunda Manikya'),
    ('Jaya Māṇikya II', '阇耶·马尼基亚二世', 1739, 1744, 'exact', 'first reign', '首次在位', 'Joy Manikya II'),
    ('Indra Māṇikya II', '因陀罗·马尼基亚二世', 1744, 1746, 'exact', 'Udai Manikya II claimed the throne briefly (c. 1744)', '乌代·马尼基亚二世一度争位（约1744年）', 'Indra Manikya II'),
    ('Jaya Māṇikya II', '阇耶·马尼基亚二世', 1746, 1746, 'exact', 'second reign', '第二次在位', 'Joy Manikya II'),
    ('Vijaya Māṇikya III', '维阇耶·马尼基亚三世', 1746, 1748, 'exact', '', '', 'Vijaya Manikya III')]
for en, zh, s, e, sp_, xe, xz, ae in TR_ROWS:
    R(TRI, None, en, zh, s, e, MRJ, sp=sp_, ep='circa' if e == 1487 else 'exact', lst=LT, src='enwiki;eb1911_tippera' if s < 1700 else W, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
if not A4:
    R(TRI, None, 'Lakṣmaṇa Māṇikya', '拉克什曼·马尼基亚', 1748, 1760, MRJ, sp='circa', ep='circa', cert='disputed', lst=LT,
      x_en='Banamali Thakur, grandson of Dharma Manikya II; a puppet under Shamsher Gazi for three years before Gazi ruled in his own name', x_zh='巴纳马利·塔库尔，达摩·马尼基亚二世之孙；为沙姆舍尔·加齐之傀儡三年，其后加齐自统', alt_en='Lakshman Manikya', alt_zh='拉克什曼·马尼基亚')
R(TRI, None, 'Kṛṣṇa Māṇikya', '克里希纳·马尼基亚', 1760, 1783 if A5 else 1761, MRJ, lst=LT,
  x_en='recovered the kingdom with Mir Qasim\'s help; moved to Old Agartala; displaced by Balaram Manikya (1761–1767) in another list', x_zh='借米尔·卡西姆之助收复王国；迁驻旧阿加尔塔拉；另一王表作1761—1767年为巴拉拉姆·马尼基亚所代', alt_en='Krishna Manikya', alt_zh='克里希纳·马尼基亚')
if A5:
    R(TRI, None, 'Rājadhara Māṇikya II', '拉吉达尔·马尼基亚二世', 1785, 1806, MRJ, lst=LT, x_en='1783–1804 in another list, with the regency of Jahnavi Rani', x_zh='另一王表作1783—1804年，詹纳维女王摄政', alt_en='Rajdhar Manikya II', alt_zh='拉吉达尔·马尼基亚二世')
    R(TRI, None, 'Rāmagaṅgā Māṇikya', '罗摩·甘加·马尼基亚', 1806, 1809, MRJ, lst=LT, src='enwiki;eb1911_tippera',
      x_en='first reign; displaced by Durga Manikya, whom the Company installed (18 October 1809)', x_zh='首次在位；为公司所立之杜尔加·马尼基亚所代（1809年10月18日）', alt_en='Rama Ganga Manikya', alt_zh='罗摩·甘加·马尼基亚')

# Chutia kingdom (enwiki "Chutia kingdom": Neog's list from the epigraphs)
LC = ('enwiki "Chutia kingdom" (Neog 1977)', '英文维基“楚蒂亚王国”（尼奥格1977年）')
for en, zh, s, e, sp_, ep_, xe, xz, ae in [
        ('Nandīśvara', '南迪湿婆罗', '', 1392, 'unknown', 'circa', 'Nandin, Nandisara; named as father in his son\'s grant of 1392', '南丁，南迪萨罗；见于其子1392年施地文书', 'Nandin'),
        ('Satyanārāyaṇa', '萨提耶那罗延', 1392, 1392, 'floruit', 'floruit', 'Dhenukhana plate (1392); identified with Ratnanarayana of Kamatapura', '德努卡纳铜板（1392年）；与卡马塔普拉之罗德那那罗延同为一人', 'Ratnanarayana'),
        ('Lakṣmīnārāyaṇa', '拉克什米那罗延', 1392, 1401, 'floruit', 'floruit', 'Dharmanarayana; Bormurtiya (1392) and Ghilamara (1401) plates', '达摩那罗延；博尔穆尔蒂亚（1392年）与吉拉马拉（1401年）铜板', 'Dharmanarayana'),
        ('Durlabhanārāyaṇa', '杜尔拉巴那罗延', 1428, 1428, 'floruit', 'floruit', 'Sadiya-Chepakhowa plate (1428)', '萨地亚—切帕科瓦铜板（1428年）', 'Durlabhnarayana'),
        ('Muktadharmanārāyaṇa', '穆克塔达摩那罗延', 1442, 1442, 'floruit', 'floruit', 'Paya-Tamreshvari temple inscription (1442), as son-regent of the Old King', '帕亚—檀罗湿婆利神庙铭文（1442年），以老王之子摄政', 'Muktadharmanarayana'),
        ('Dhīranārāyaṇa', '提尔那罗延', '', 1524, 'unknown', 'exact', 'the last known king; killed with his son in the Ahom conquest (1523–1524)', '最后已知之王；阿洪征服时与其子被杀（1523—1524年）', 'Dhirnarayan')]:
    R(CHU, None, en, zh, s, e, RAJA, sp=sp_, ep=ep_, cert='disputed', lst=LC, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Dimasa Kingdom (enwiki "Dimasa Kingdom", rulers table and text)
LD = ('enwiki "Dimasa Kingdom"', '英文维基“底马撒王国”')
for en, zh, s, e, sp_, ep_, xe, xz, ae in [
        ('Khorapha', '科拉法', 1520, 1526, 'floruit', 'exact', 'Viravijaya Narayana of the 1520 coin; killed in the Ahom war', '1520年钱币之维罗维阇耶那罗延；阿洪战争中战死', 'Viravijaya Narayana'),
        ('Khunkhara', '昆卡拉', 1526, 1531, 'exact', 'exact', 'brother of Khorapha; fled from Nenguriya', '科拉法之弟；自嫩古里亚出逃', 'Khuntara'),
        ('Detchung', '德春', 1531, 1536, 'exact', 'exact', 'Dersongpha, son of Khorapha; submitted to Suhungmung (1531), killed after rebelling (1536)', '德尔松法，科拉法之子；臣服苏洪蒙（1531年），叛后被杀（1536年）', 'Detsung'),
        ('Nirbhaya Nārāyaṇa', '尼尔巴耶·那罗延', 1558, '', 'circa', 'unknown', 'Madanakumara, son of Detchung; capital at Maibang (1558 or 1559)', '马达那库马拉，德春之子；都迈邦（1558或1559年）', 'Nirbhay Narayan'),
        ('Megha Nārāyaṇa', '梅迦·那罗延', 1568, 1583, 'circa', 'circa', 'coin of 1578', '1578年钱币', 'Megha Narayan'),
        ('Yaśo Nārāyaṇa', '亚肖·那罗延', 1583, 1601, 'circa', 'exact', 'Satrudaman; conquered Dimarua and Sylhet', '沙特鲁达曼；征服迪马鲁阿与锡尔赫特', 'Satrudaman'),
        ('Indrapratāpa Nārāyaṇa', '因陀罗普拉塔普·那罗延', 1601, '', 'exact', 'unknown', 'coin of 1610', '1610年钱币', 'Indrapratap Narayan'),
        ('Bhīmadarpa Nārāyaṇa', '毗摩达尔帕·那罗延', 1618, 1618, 'floruit', 'floruit', 'reigning in 1618 (enwiki table, queried)', '1618年在位（英文维基表格，存疑）', 'Bhimdarpa Narayan'),
        ('Indraballabha Nārāyaṇa', '因陀罗巴拉巴·那罗延', 1628, 1644, 'exact', 'circa', '', '', 'Indraballabh Narayan'),
        ('Bīradarpa Nārāyaṇa', '毗罗达尔帕·那罗延', 1644, 1681, 'circa', 'exact', 'the Dimasas withdrew from the Dhansiri valley', '迪马萨退出丹西里河谷', 'Birdarpa Narayan'),
        ('Garuḍadhvaja Nārāyaṇa', '迦楼罗特瓦阇·那罗延', 1681, 1695, 'exact', 'exact', '', '', 'Garurdhwaj Narayan'),
        ('Makaradhvaja Nārāyaṇa', '摩伽罗特瓦阇·那罗延', 1695, '', 'exact', 'unknown', '', '', 'Makardhwaj Narayan'),
        ('Tāmradhvaja Nārāyaṇa', '坦罗特瓦阇·那罗延', 1706, 1708, 'floruit', 'exact', 'declared independence; Maibang destroyed by Rudra Singha (1706); returned as an Ahom tributary', '宣布独立；迈邦为鲁德拉·辛哈所毁（1706年）；以阿洪藩属复归', 'Tamradhwaj Narayan'),
        ('Suradarpa Nārāyaṇa', '苏罗达尔帕·那罗延', 1708, '', 'exact', 'unknown', '', '', 'Suradarpa Narayan'),
        ('Hariścandra Nārāyaṇa I', '诃利旃陀罗·那罗延一世', 1721, 1721, 'floruit', 'floruit', '', '', 'Harischandra Narayan I'),
        ('Kīrticandra Nārāyaṇa', '吉帝旃陀罗·那罗延', 1736, 1736, 'floruit', 'floruit', '', '', 'Kirtichandra Narayan'),
        ('Sandhikārī Nārāyaṇa', '桑迪卡里·那罗延', 1736, 1736, 'floruit', 'floruit', 'alias Ramchandra', '又名罗摩旃陀罗', 'Ramchandra'),
        ('Gopīcandra Nārāyaṇa', '戈皮旃陀罗·那罗延', 1745, 1757, 'exact', 'exact', 'moved to Khaspur after the union with the Koch principality', '与科奇公国并合后迁卡斯布尔', 'Gopichandra Narayan'),
        ('Hariścandra Nārāyaṇa II', '诃利旃陀罗·那罗延二世', 1757, 1772, 'exact', 'exact', 'brother of Gopichandra', '戈皮旃陀罗之弟', 'Harischandra Narayan II'),
        ('Lakṣmīcandra Nārāyaṇa', '拉克什米旃陀罗·那罗延', 1772, 1773, 'exact', 'exact', 'brother of Gopichandra', '戈皮旃陀罗之弟', 'Laxmichandra Narayan'),
        ('Kṛṣṇacandra Nārāyaṇa', '克里希纳旃陀罗·那罗延', 1790, 1813, 'floruit', 'exact', 'proclaimed a Kshatriya Hindu (1790); sheltered Moamoria rebels', '宣称为刹帝利印度教徒（1790年）；庇护莫阿莫里亚叛众', 'Krishnachandra Narayan'),
        ('Govindacandra Nārāyaṇa', '戈文达旃陀罗·那罗延', 1814, 1819, 'exact', 'exact', 'driven out by the Manipuri princes (1819; 1818 in the Sangai Express account); restored under British protection (1824–1830)', '为曼尼普尔王子所逐（1819年；《桑盖快报》作1818年）；在英国保护下复位（1824—1830年）', 'Govindachandra Narayan')]:
    if s != '' and s < DM_S:
        continue
    R(DIM, None, en, zh, s, e, RAJA, sp=sp_, ep=ep_, cert='disputed' if (s == '' or s < 1745) else 'probable', lst=LD,
      src='enwiki;sangai_cachar' if s == 1814 else 'enwiki', x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)

# Jaintia Kingdom (enwiki "Jaintia Kingdom", "New dynasty"; the regular 16-year reigns before Dhan Manik are schematic)
LJ = ('enwiki "Jaintia Kingdom"', '英文维基“贾因蒂亚王国”')
for en, zh, s, e, xe, xz, ce in [
        ('Bijay Manik', '毗阇耶·马尼克', 1564, 1580, 'son of the king killed by Chilarai, enthroned as a Koch tributary (schematic dates)', '为奇拉莱所杀之王之子，以科奇藩属即位（王表年代规整）', 'disputed'),
        ('Pratap Ray', '普拉塔普·赖', 1580, 1596, 'schematic dates', '王表年代规整', 'disputed'),
        ('Dhan Manik', '丹·马尼克', 1596, 1612, 'died before 1606 in another reckoning', '另说卒于1606年前', 'disputed'),
        ('Jasa Manik', '亚沙·马尼克', 1612, 1625, 'installed by Satrudaman (1618); sent an envoy to the Ahom king (1606), reigning 1606–1641 in another reckoning', '为沙特鲁达曼所立（1618年）；遣使阿洪王（1606年），另说在位1606—1641年', 'disputed'),
        ('Sundar Ray', '孙达尔·赖', 1625, 1636, '', '', 'disputed'),
        ('Chota Parbat Ray', '乔塔·帕尔巴特·赖', 1636, 1647, '', '', 'disputed'),
        ('Jasamanta Ray', '亚沙曼塔·赖', 1647, 1660, '', '', 'disputed'),
        ('Ban Singh', '班·辛格', 1660, 1669, '', '', 'disputed'),
        ('Pratap Singh', '普拉塔普·辛格', 1669, 1678, 'the earliest dated coin (Saka 1591, 1669)', '最早之纪年钱币（沙迦1591年，1669年）', 'probable'),
        ('Lakshmi Narayan', '拉克什米·那罗延', 1678, 1694, '', '', 'probable'),
        ('Ram Singh I', '拉姆·辛格一世', 1694, 1708, 'seized the Kachari raja; taken captive by Rudra Singha and died a prisoner', '扣押卡恰里王；为鲁德拉·辛哈所俘，死于囚中', 'probable'),
        ('Jay Narayan', '阇耶·那罗延', 1708, 1731, '', '', 'probable'),
        ('Borgohain II', '博尔戈海因二世', 1731, 1770, '', '', 'probable'),
        ('Chattra Singh', '恰特拉·辛格', 1770, 1780, '', '', 'probable'),
        ('Yatra Narayan', '亚特拉·那罗延', 1780, 1785, '', '', 'probable'),
        ('Bijay Narayan', '毗阇耶·那罗延', 1785, 1786, '', '', 'probable'),
        ('Lakshmi Singh', '拉克什米·辛格', 1786, 1790, '', '', 'probable'),
        ('Ram Singh II', '拉姆·辛格二世', 1790, 1832, 'agreement with David Scott (1824)', '与大卫·斯科特之协议（1824年）', 'probable')]:
    R(JAI, None, en, zh, s, min(e, JT_E), RAJA, lst=LJ, src='enwiki;gait_jaintia' if s >= 1596 else 'enwiki', cert=ce, x_en=xe + ('; reigned to 1832, after the end of the span (1824)' if e > JT_E else ''), x_zh=xz + ('；在位至1832年，在时段终止（1824年）之后' if e > JT_E else ''))
if not A7:
    R(JAI, None, 'Rajendra Singh', '拉金德拉·辛格', 1832, 1835, RAJA, lst=LJ, src='enwiki;gait_jaintia', x_en='deposed at the annexation (15 March 1835) and pensioned', x_zh='兼并时被废（1835年3月15日），领年金')
if PAT:
    R(PAT, None, 'Raṇavaṅkamalla Harikāladeva', '罗那万迦摩罗·诃利迦罗提婆', 1203, 1219, RAJA, sp='circa', ep='floruit', cert='disputed', lst=('EI 27; enwiki "Paṭṭikera"', '《印度铭文集》第27卷；英文维基“帕蒂克拉”'), src='enwiki;ei27_mehar',
      x_en='Mainamati plate of his 17th year, Saka 1141 (1218/1219)', x_zh='在位第十七年之迈纳马蒂铜板，沙迦1141年（1218/1219年）', alt_en='Harikaladeva', alt_zh='诃利迦罗提婆')
for pid in BATCH:
    left = [r['ruler_id'] for r in d.rulers(pid) if r['ruler_id'] not in USED and int(r['ruler_id'][1:]) <= 26504]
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
HIN, TAI, SAN = 'rel.hinduism', 'rel.tai_folk_religion', 'rel.sanamahism'
SKT, BNG, ASM, AHL, MNI, DIS, PNR, KOK = 'lang.sanskrit', 'lang.bengali', 'lang.assamese', 'lang.ahom', 'lang.meitei', 'lang.dimasa', 'lang.pnar', 'lang.kokborok'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', gnote[0], gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed' if i and a is None else 'probable')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(eths):
        att(pid, 'ethnic_group', val, 'ruling', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
basic(AHO, [('place.charaideo', None, 1539, 'Charaideo from 1253 (earlier camps), with Charagua and other seats in the 15th century', '1253年起查莱碉（此前为营地），15世纪另有查拉瓜等驻地'),
            ('place.garhgaon', 1539, 1696, 'Garhgaon, from Suklenmung', '加尔冈，自苏克伦蒙起'), ('place.rangpur_assam', 1696, 1794, 'Rangpur, from Rudra Singha', '朗布尔，自鲁德拉·辛哈起'),
            ('place.jorhat', 1794, None, 'Jorhat, from Gaurinath Singha', '焦尔哈德，自高里纳特·辛哈起')],
      [(TAI, None, 1648, 'the Ahom religion (Lengdon and the ancestral cult), with Hindu patronage from Suhungmung', '阿洪宗教（伦东与祖先崇拜），苏洪蒙起兼护持印度教', 'probable'),
       (HIN, 1648, None, 'Hinduism from Jayadhwaj Singha\'s initiation (1648); Shakta under Siba Singha', '自阇耶特瓦阇·辛哈入教（1648年）起为印度教；西巴·辛哈时为性力派', 'probable')],
      [(AHL, None, None, 'Ahom, the language of the court and the buranjis until replaced by Assamese', '阿洪语，宫廷与布兰吉之语言，后为阿萨姆语所代', 'probable'),
       (ASM, 1603, None, 'Assamese at court from Pratap Singha', '自普拉塔普·辛哈起阿萨姆语入宫廷', 'probable')],
      [('eth.ahom', None, None, 'the Ahom royal clans', '阿洪王族诸氏族', 'probable')], gnote=('Hereditary kings checked by the great Gohains', '受大戈海因制衡之世袭国王'))
basic(MAN, [('place.kangla', None, None, 'Kangla on the Imphal river', '因帕尔河畔之康拉')],
      [(SAN, None, 1717, 'the Meitei religion (Sanamahi and the Umang Lai)', '梅泰宗教（萨纳马希与乌芒莱）', 'probable'),
       (HIN, 1717, None, 'Gaudiya Vaishnavism, the state religion from Pamheiba', '高迪亚毗湿奴派，自潘黑巴起为国教', 'probable')],
      [(MNI, None, None, 'Meitei, in the Meitei script and from Pamheiba in the Bengali script', '梅泰语，用梅泰文字，潘黑巴起用孟加拉文字', 'probable')],
      [('eth.meitei', None, None, 'the Ningthouja (Mangang) clan', '宁托贾（芒冈）氏族', 'probable')], gnote=('Hereditary kings', '世袭国王'))
basic(TRI, [('place.udaipur_udaipur', None, 1760, 'Rangamati (Udaipur), from Ratna Manikya I; earlier seats uncertain', '兰加马蒂（乌代普尔），自罗德那·马尼基亚一世起；此前驻地不明'),
            ('place.agartala', 1760, None, 'Old Agartala, from Krishna Manikya', '旧阿加尔塔拉，自克里希纳·马尼基亚起')],
      [(HIN, None, None, 'Hindu kings with the cult of the fourteen gods (Chaturdasa Devata); Vaishnavism from Rajdhar Manikya I', '印度教诸王，奉十四神（查图尔达沙神）；拉吉达尔·马尼基亚一世起奉毗湿奴派', 'probable')],
      [(BNG, None, None, 'Bengali, the language of the Rajmala and the court', '孟加拉语，《拉吉马拉》与宫廷之语言', 'probable'), (KOK, None, None, 'Kokborok, the language of the Tripuri people', '博罗克语，特里普里人之语言', 'probable')],
      [('eth.tripura', None, None, 'the Tripuri Manikya house', '特里普里马尼基亚王族', 'probable')], gnote=('Hereditary kings', '世袭国王'))
basic(CHU, [('place.sadiya', None, None, 'Sadhayapuri (Sadiya)', '萨达亚普里（萨地亚）')],
      [(HIN, None, None, 'Vaishnava grants by the kings, with the cult of Tamreshvari (Kechaikhati) under Deori priests', '诸王行毗湿奴派施地，并奉檀罗湿婆利（克柴卡蒂），由德奥里祭司主持', 'probable')],
      [(SKT, None, None, 'Sanskrit grants', '梵文施地文书', 'probable')], [('eth.bodo', None, None, 'the Chutias, a Bodo-Kachari people', '楚蒂亚人，博多—卡恰里民族', 'probable')], gnote=('Hereditary kings', '世袭国王'))
basic(DIM, [('place.dimapur', None, 1536, 'Dimapur', '迪马普尔'), ('place.maibang', 1558, 1745, 'Maibang, from Nirbhay Narayan', '迈邦，自尼尔巴耶·那罗延起'), ('place.khaspur', 1745, None, 'Khaspur, from Gopichandra', '卡斯布尔，自戈皮旃陀罗起')],
      [(HIN, None, None, 'Hindu goddess Chandi on the first coin (1520); Brahmanical court rites, the royal conversion (1790)', '首枚钱币（1520年）铸印度教女神旃迪；婆罗门化之宫廷礼仪，王室改宗（1790年）', 'disputed')],
      [(DIS, None, None, 'Dimasa, the language of the royal clans and the Mel', '迪马萨语，王族氏族与梅尔会议之语言', 'probable'), (SKT, None, None, 'Sanskrit coin legends and court Sanskrit', '梵文钱币铭文与宫廷梵语', 'probable')],
      [('eth.bodo', None, None, 'the Dimasa (Hachengsa clan), a Bodo-Kachari people', '迪马萨人（哈成萨氏族），博多—卡恰里民族', 'probable')], gnote=('Hereditary kings with a clan assembly', '世袭国王，设氏族会议'))
basic(JAI, [('place.jaintiapur', None, None, 'Jaintiapur (winter capital)', '贾因蒂亚布尔（冬都）'), ('place.nartiang', None, None, 'Nartiang (summer seat in the hills)', '纳尔蒂昂（山中夏驻）')],
      [(HIN, None, None, 'Hindu kings, worshippers of Jayanti Devi, with human sacrifice at the royal shrines', '印度教诸王，奉贾扬蒂女神，王室神庙行人祭', 'probable')],
      [(PNR, None, None, 'Pnar, the language of the ruling clan', '普纳尔语，统治氏族之语言', 'probable'), (BNG, None, None, 'Bengali coin legends and plains administration', '孟加拉文钱币铭文与平原行政', 'probable')],
      [('eth.pnar', None, None, 'the Syiem Sutnga clan', '苏特恩加酋长氏族', 'probable')], gnote=('Hereditary rajas elected from the Syiem Sutnga clan', '自苏特恩加氏族推立之世袭罗阇'))
if PAT:
    basic(PAT, [], [('rel.buddhism', None, None, 'Buddhist monastery at Pattikera', '帕蒂克拉之佛寺', 'probable')], [(SKT, None, None, 'Sanskrit copper plate', '梵文铜板', 'probable')], [], gnote=('Hereditary king', '世袭国王'))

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
# Ahom
E(ev('Sukaphaa\'s entry into Assam', '苏卡法入阿萨姆', 'evt.invasion', 1228, 1228, [(AHO, 'party', 'start')],
     'Sukaphaa, a Tai prince of Möng Mao, crossed the Patkai with about 9,000 followers, subdued or absorbed the Morans and Barahis and began the Ahom kingdom in the upper Brahmaputra valley.', '孟卯泰人王子苏卡法率约九千人越巴凯山，降服或吸纳莫兰人与巴拉希人，于上布拉马普特拉河谷肇建阿洪王国。', src='enwiki;eb1911_ahom'))
E(ev('Killing of Sutuphaa', '苏图法被杀', 'evt.assassination', 1376, 1376, [(CHU, 'party', ''), (AHO, 'affected', '')],
     'The Ahom king Sutuphaa was killed during a friendly meeting with the Chutia king; an interregnum followed and Tyao Khamti\'s expedition to avenge him failed.', '阿洪王苏图法于与楚蒂亚王会晤时被杀；其后空位，提奥·坎提复仇之征无功。', certainty='disputed'))
E(ev('Ahom–Möng Kawng treaty', '阿洪—孟拱条约', 'evt.treaty', 1401, 1401, [(AHO, 'party', ''), (MMAO, 'party', '')],
     'Sudangphaa defeated an expedition from Möng Kawng (Nara) invited by a rebel and concluded a treaty fixing the Patkai hills as the border, ending the Ahom tribute to the Shan state.', '苏当法击败叛者所引之孟拱（那罗）远征军，订约以巴凯山为界，阿洪遂止向掸国纳贡。', certainty='disputed'))
E(ev('Ahom–Dimasa war of 1490', '1490年阿洪—迪马萨之战', 'evt.war', 1490, 1490, [(DIM, 'party', 'start'), (AHO, 'party', '')],
     'The Dimasas killed the commander and men of the new Ahom post at Tangsu, and Suhenphaa sued for peace with the gift of a princess, restoring the land east of the Dikhow to the Dimasa king.', '迪马萨人杀阿洪新设当苏哨所之统领与兵士，苏亨法献公主求和，迪库河以东之地归还迪马萨王。'))
E(ev('Ahom–Chutia war', '阿洪—楚蒂亚战争', 'evt.war', 1512, 1524, [(AHO, 'party', ''), (CHU, 'party', 'phase')],
     'From Suhungmung\'s annexation of Habung (1512) the Ahoms fought the Chutias at Dikhowmukh, Mungkhrang and the Dibru until the king Dhirnarayan and his son were killed and Sadiya became an Ahom province (1523–1524).', '自苏洪蒙兼并哈邦（1512年）起，阿洪与楚蒂亚战于迪科穆克、蒙克朗与迪布鲁河，至王提尔那罗延父子被杀、萨地亚成为阿洪辖区（1523—1524年）。', start_precision='exact', end_precision='circa'))
E(ev('Turbak\'s invasion of Assam', '图尔巴克入侵阿萨姆', 'evt.invasion', 1532, 1533, [(BEN, 'party', ''), (AHO, 'affected', ''), (DIM, 'party', '')],
     'Turbak, a commander of the Bengal Sultanate, invaded the Ahom kingdom; after heavy losses the Ahoms killed him and pursued his army to the Karatoya, with Dimasa help.', '孟加拉苏丹国将领图尔巴克入侵阿洪王国；阿洪损失惨重后杀之，并在迪马萨协助下追击其军至卡拉托亚河。'))
E(ev('Ahom–Kachari war (1526–1536)', '阿洪—卡恰里战争（1526—1536年）', 'evt.war', 1526, 1536, [(AHO, 'party', ''), (DIM, 'party', 'end')],
     'After absorbing the Chutias, Suhungmung attacked the Dimasas: Khorapha was killed, Detchung submitted (1531) and, when he rebelled, was killed and Dimapur occupied (1536).', '吞并楚蒂亚后，苏洪蒙进攻迪马萨：科拉法战死，德春臣服（1531年），后叛而被杀，迪马普尔被占（1536年）。', src='enwiki;eb1911_cachar', start_precision='exact', end_precision='exact'))
E(ev('Ahom–Mughal conflicts', '阿洪—莫卧儿冲突', 'evt.war', 1615, 1682, [(AHO, 'party', ''), (MUG, 'party', '')],
     'From the Battle of Samdhara (1616) the Ahoms fought the Mughals over Kamrup, through Mir Jumla\'s invasion and the Battle of Saraighat, to the Battle of Itakhuli (1682), which fixed the Manas as the border.', '自萨姆达拉之战（1616年）起，阿洪与莫卧儿争迦摩缕波，经米尔·朱木拉入侵与萨赖加特之战，至伊塔库利之战（1682年）定马纳斯河为界。', src='enwiki;eb1911_assam', start_precision='exact', end_precision='exact'))
E(ev('Mir Jumla\'s invasion of Assam', '米尔·朱木拉入侵阿萨姆', 'evt.invasion', 1662, 1663, [(MUG, 'party', ''), (AHO, 'affected', '')],
     'Aurangzeb\'s general Mir Jumla took Garhgaon (1662), but famine and disease destroyed his army in the rains and the treaty of Ghilajharighat bought his withdrawal (1663).', '奥朗则布之将米尔·朱木拉取加尔冈（1662年），然雨季饥疫毁其军，吉拉贾里加特条约换其撤军（1663年）。', src='enwiki;eb1911_assam', certainty='certain', **EX))
E(ev('Battle of Saraighat', '萨赖加特之战', 'evt.battle', 1671, 1671, [(AHO, 'party', ''), (MUG, 'party', '')],
     'Lachit Borphukan defeated a Mughal fleet and army under Ram Singh on the Brahmaputra at Guwahati.', '拉奇特·博尔普坎于古瓦哈蒂之布拉马普特拉河上击败拉姆·辛格所率莫卧儿水陆军。', certainty='certain', **EX))
E(ev('Battle of Itakhuli', '伊塔库利之战', 'evt.battle', 1682, 1682, [(AHO, 'party', 'phase'), (MUG, 'party', '')],
     'The Ahoms drove the Mughals from Guwahati and fixed the Manas river as their western border, which held until the end of the kingdom.', '阿洪逐莫卧儿出古瓦哈蒂，定马纳斯河为西界，此界维持至王国终结。', certainty='certain', **EX))
E(ev('Rudra Singha\'s invasion of the Dimasa and Jaintia kingdoms', '鲁德拉·辛哈入侵迪马萨与贾因蒂亚', 'evt.invasion', 1706, 1708, [(AHO, 'party', ''), (DIM, 'affected', 'phase'), (JAI, 'affected', 'phase')],
     'Rudra Singha destroyed Maibang when Tamradhwaj declared independence (1706); when the Jaintia raja Ram Singh imprisoned Tamradhwaj, the Ahoms sacked Jaintiapur and took Ram Singh captive (1707), but the Jaintias soon drove them out and Tamradhwaj returned as an Ahom tributary (1708).', '坦罗特瓦阇宣布独立，鲁德拉·辛哈毁迈邦（1706年）；贾因蒂亚王拉姆·辛格囚坦罗特瓦阇，阿洪掠贾因蒂亚布尔并俘拉姆·辛格（1707年），然贾因蒂亚人旋逐阿洪军，坦罗特瓦阇以阿洪藩属复归（1708年）。', src='enwiki;eb1911_cachar', start_precision='exact', end_precision='exact'))
E(ev('Moamoria rebellion', '莫阿莫里亚起义', 'evt.revolt', 1769, 1805, [(AHO, 'affected', 'phase'), (DIM, 'affected', '')],
     'Moran and Mayamara Vaishnava rebels seized Rangpur and the king (1769), set up their own kings and ruled much of eastern Assam until about 1805; more than half the population died.', '莫兰人与马亚马拉毗湿奴派叛众夺朗布尔并执其王（1769年），自立为王，据阿萨姆东部大片地区至约1805年；逾半人口死亡。', start_precision='exact'))
E(ev('Welsh\'s expedition', '韦尔什远征', 'evt.war', 1792, 1794, [(AHO, 'party', ''), (UK, 'party', '')],
     'At Gaurinath Singha\'s request Captain Thomas Welsh led Company sepoys to Assam, retook Guwahati (25 November 1792) and Rangpur from the rebels, and withdrew on Sir John Shore\'s orders (1794).', '应高里纳特·辛哈之请，托马斯·韦尔什上尉率公司印度兵入阿萨姆，自叛军手中收复古瓦哈蒂（1792年11月25日）与朗布尔，后奉约翰·肖尔之命撤回（1794年）。', src='enwiki;eb1911_assam', **EX))
for eid in ('E01292',):
    d.link_event(eid, AHO, 'affected', 'end', source='enwiki;eb1911_assam')
# Manipur
E(ev('Kyamba\'s conquest of Kyang', '基扬巴取景栋', 'evt.invasion', 1470, 1470, [(MAN, 'party', ''), (MMAO, 'party', '')],
     'Kyamba and the Pong king Khekhomba took the Shan principality of Kyang in the Kabaw valley and divided it.', '基扬巴与孟拱王克孔巴攻取卡包谷地之掸人公国景栋并瓜分之。', certainty='disputed'))
E(ev('Bayinnaung\'s conquest of Manipur', '莽应龙征服曼尼普尔', 'evt.invasion', 1560, 1560, [(TOU, 'party', ''), (MAN, 'affected', '')],
     'The Toungoo king Bayinnaung invaded Manipur, whose king submitted and paid tribute; the Burmese chronicles are the first contemporary record of the kingdom.', '东吁王莽应龙入侵曼尼普尔，其王臣服纳贡；缅甸编年史为该王国最早之同时代记载。'))
E(ev('Chilarai\'s eastern campaigns', '奇拉莱东征', 'evt.invasion', 1563, 1564, [(KOC, 'party', ''), (DIM, 'affected', ''), (MAN, 'affected', ''), (JAI, 'affected', 'start'), (TRI, 'affected', '')],
     'After the Ahom war the Koch general Chilarai made the Dimasa king and the king of Manipur pay tribute, killed the Jaintia king in battle and enthroned his son, and campaigned against Tripura, taking the Cachar plains.', '阿洪之战后，科奇统帅奇拉莱令迪马萨王与曼尼普尔王纳贡，阵斩贾因蒂亚王而立其子，并征特里普拉，取卡恰尔平原。', src='enwiki;gait_jaintia'))
E(ev('Pamheiba\'s conversion to Vaishnavism', '潘黑巴改宗毗湿奴派', 'evt.conversion', 1717, 1717, [(MAN, 'party', '')],
     'Pamheiba was initiated into Gaudiya Vaishnavism by Shantidas Gosai and made it the state religion, replacing the Meitei religion; in 1724 he named the kingdom Manipur.', '潘黑巴由香提达斯·戈赛引入高迪亚毗湿奴派，并以之代梅泰宗教为国教；1724年定国名为曼尼普尔。', certainty='disputed'))
E(ev('Manipuri raids into Burma', '曼尼普尔侵掠缅甸', 'evt.war', 1724, 1749, [(MAN, 'party', ''), (RTOU, 'affected', '')],
     'Pamheiba (Gharib Nawaz) raided the Burmese kingdom repeatedly across the Chindwin, reaching Sagaing in 1738, without making permanent conquests.', '潘黑巴（加里卜·纳瓦兹）屡次越亲敦江侵掠缅甸王国，1738年兵至实皆，然无永久征服。'))
E(ev('Alaungpaya\'s invasion of Manipur', '雍籍牙入侵曼尼普尔', 'evt.invasion', 1758, 1759, [(KON, 'party', ''), (MAN, 'affected', '')],
     'Alaungpaya invaded Manipur and sacked Imphal, beginning the Burmese invasions that drove Bhagyachandra to seek British and Ahom help.', '雍籍牙入侵曼尼普尔，掠因帕尔，开缅甸屡侵之端，迫巴格亚钱德拉求助于英国与阿洪。'))
E(ev('Anglo-Manipuri Treaty of 1762', '1762年英国—曼尼普尔条约', 'evt.treaty', 1762, 1762, [(MAN, 'party', ''), (UK, 'party', '')],
     'Harry Verelst, chief of the Company\'s factory at Chittagong, and the envoy of Jai Singh (Bhagyachandra) concluded an alliance against Burma (14 September 1762); the Company\'s force was recalled before it reached Manipur.', '公司吉大港商馆主管哈里·维雷尔斯特与杰伊·辛格（巴格亚钱德拉）之使节缔结抗缅同盟（1762年9月14日）；公司军队未至曼尼普尔即被召回。', src='enwiki;eb1911_manipur', start_month=9, start_day=14, certainty='certain', **EX))
E(ev('Ahom restoration of Bhagyachandra', '阿洪助巴格亚钱德拉复位', 'evt.restoration', 1767, 1768, [(AHO, 'party', ''), (MAN, 'party', '')],
     'Rajeswar Singha sent two expeditions, through the Naga hills and through Raha, which restored the exiled Bhagyachandra to the throne of Manipur.', '拉杰斯瓦尔·辛哈遣二军，分经那加山与拉哈，助流亡之巴格亚钱德拉复登曼尼普尔王位。'))
E(ev('Burmese installation of Marjit Singh', '缅甸立马吉特·辛格', 'evt.succession', 1813, 1814, [(KON, 'party', ''), (MAN, 'party', '')],
     'Bodawpaya moved forces into the Kabaw valley, drove out Chourjit Singh and installed his brother Marjit Singh, who ceded the Kabaw valley to Burma.', '孟云进兵卡包谷地，逐乔尔吉特·辛格而立其弟马吉特·辛格，后者割卡包谷地予缅甸。'))
E(ev('Gambhir Singh\'s expulsion of the Burmese', '甘比尔·辛格逐缅军', 'evt.war', 1825, 1826, [(MAN, 'party', 'start'), (KON, 'party', ''), (UK, 'party', '')],
     'In the First Anglo-Burmese War Gambhir Singh, with the Manipur Levy trained and paid by the British, drove the Burmese from the Manipur valley (1825) and the Kabaw valley (January 1826).', '第一次英缅战争中，甘比尔·辛格率英国训练供饷之曼尼普尔兵团逐缅军出曼尼普尔谷地（1825年）与卡包谷地（1826年1月）。', src='enwiki;kamei_manipur', **EX))
E(ev('Kabaw Valley agreement', '卡包谷地协议', 'evt.treaty', 1834, 1834, [(MAN, 'affected', 'end'), (UK, 'party', ''), (KON, 'party', '')],
     'On Lord William Bentinck\'s orders the British returned the Kabaw valley to Burma, compensating Manipur with an annual allowance; the transfer took place on 9 January 1834, the day of Gambhir Singh\'s death.', '奉威廉·本廷克勋爵之命，英国将卡包谷地归还缅甸，以年金补偿曼尼普尔；交割于1834年1月9日，即甘比尔·辛格卒日。', src='enwiki;kamei_manipur', start_month=1, start_day=9, **EX))
E(ev('Anglo-Manipur War', '英国—曼尼普尔战争', 'evt.war', 1891, 1891, [(MAN, 'affected', 'end'), (UK, 'party', '')],
     'After the killing of the Chief Commissioner Quinton and his officers at Imphal, three British columns occupied Manipur; Tikendrajit was hanged, Kulachandra transported, and the child Churachand made raja of a princely state.', '首席专员昆顿及其属员于因帕尔被杀后，英军三路占领曼尼普尔；提肯德拉吉特被处绞，库拉钱德拉被流放，幼童丘拉钱德被立为土邦罗阇。', src='enwiki;eb1911_manipur', certainty='certain', **EX))
# Tripura
E(ev('Tripura–Bengal war (1513–1517)', '特里普拉—孟加拉战争（1513—1517年）', 'evt.war', 1513, 1517, [(TRI, 'party', ''), (BEN, 'party', '')],
     'Dhanya Manikya fought the armies of Alauddin Husain Shah for Chittagong, which changed hands several times.', '丹尼耶·马尼基亚与阿拉丁·侯赛因沙之军争夺吉大港，其地数度易手。', certainty='disputed'))
E(ev('Udai Manikya\'s seizure of the throne', '乌代·马尼基亚篡位', 'evt.coup', 1567, 1567, [(TRI, 'party', 'phase')],
     'On Ananta Manikya\'s death his father-in-law, the general Gopi Prasad, took the throne as Udai Manikya, supplanting the Manikya line, and renamed Rangamati Udaipur.', '阿南塔·马尼基亚死，其岳父、将领戈皮·普拉萨德登位，号乌代·马尼基亚，取代马尼基亚王统，并改兰加马蒂为乌代普尔。'))
E(ev('Amar Manikya\'s restoration', '阿马尔·马尼基亚复辟', 'evt.restoration', 1577, 1577, [(TRI, 'party', 'phase')],
     'Amar Manikya, a son of Deva Manikya, killed Joy Manikya I and restored the Manikya line.', '提婆·马尼基亚之子阿马尔·马尼基亚杀阇耶·马尼基亚一世，复兴马尼基亚王统。'))
E(ev('Mughal conquest of Tripura', '莫卧儿征服特里普拉', 'evt.invasion', 1618, 1618, [(MUG, 'party', ''), (TRI, 'affected', 'end')],
     'Ibrahim Khan Fath-i-Jang, governor of Bengal, sent a fleet and two armies that took Udaipur; Yashodhar Manikya was captured and taken to Dhaka and refused to return as a tributary.', '孟加拉总督易卜拉欣汗遣舰队与二军攻取乌代普尔；亚肖达尔·马尼基亚被俘押往达卡，拒以藩属身份复位。', src='enwiki;eb1911_tippera'))
E(ev('Kalyan Manikya\'s accession', '卡利扬·马尼基亚即位', 'evt.restoration', 1626, 1626, [(TRI, 'party', 'start'), (MUG, 'affected', '')],
     'When the Mughals withdrew after an epidemic, the Tripuri nobles made Kalyan Manikya, of a cadet branch named heir by Yashodhar, king.', '莫卧儿因疫撤军，特里普里贵族立亚肖达尔所指定之旁支继承人卡利扬·马尼基亚为王。'))
E(ev('Shah Shuja\'s campaign against Tripura', '沙·舒贾征特里普拉', 'evt.invasion', 1658, 1658, [(MUG, 'party', ''), (TRI, 'affected', '')],
     'Prince Shah Shuja, governor of Bengal, defeated Kalyan Manikya, entered Tripura on the revenue roll as Sarkar Udaipur and took his son Nakshatra Roy as a hostage.', '孟加拉总督沙·舒贾王子败卡利扬·马尼基亚，将特里普拉列入税册为乌代普尔县，并质其子纳克沙特拉·罗伊。'))
E(ev('Chhatra Manikya\'s usurpation', '查特拉·马尼基亚篡位', 'evt.succession', 1661, 1661, [(TRI, 'party', 'phase'), (MUG, 'party', '')],
     'Nakshatra Roy, returning with Mughal help, drove out his brother Govinda Manikya and took the throne as Chhatra Manikya.', '纳克沙特拉·罗伊借莫卧儿之助归来，逐其兄戈文达·马尼基亚，登位号查特拉·马尼基亚。'))
E(ev('Jagat Manikya\'s seizure of the plains', '贾格特·马尼基亚夺取平原', 'evt.coup', 1732, 1732, [(TRI, 'party', 'phase'), (BSU, 'party', '')],
     'Jagat Manikya, with troops of the Nawab Shuja-ud-Din\'s officers, defeated Dharma Manikya II, who fled to the hills, and ruled the plains (Chakla Roshnabad) as a vassal of the Nawab.', '贾格特·马尼基亚借纳瓦卜舒贾丁属官之兵败达摩·马尼基亚二世（后者遁入山地），以纳瓦卜藩臣身份统治平原（罗什纳巴德）。'))
E(ev('Shamsher Gazi\'s seizure of Udaipur', '沙姆舍尔·加齐夺取乌代普尔', 'evt.coup', 1748, 1748, [(TRI, 'affected', 'end' if A4 else '')],
     'Shamsher Gazi, a zamindar of Roshnabad, defeated Krishna Manikya and took Udaipur, ruling through Lakshman Manikya and then in his own name.', '罗什纳巴德地主沙姆舍尔·加齐败克里希纳·马尼基亚，夺乌代普尔，先借拉克什曼·马尼基亚统治，后自统。'))
E(ev('Krishna Manikya\'s recovery of Tripura', '克里希纳·马尼基亚收复特里普拉', 'evt.restoration', 1760, 1760, [(TRI, 'party', 'start' if A4 else 'phase')],
     'Mir Qasim, Nawab of Bengal, had Shamsher Gazi arrested and executed, and Krishna Manikya regained the kingdom, moving his seat to Old Agartala.', '孟加拉纳瓦卜米尔·卡西姆诱捕并处死沙姆舍尔·加齐，克里希纳·马尼基亚收复王国，迁驻旧阿加尔塔拉。'))
E(ev('Mathews\' expedition to Tripura', '马修斯远征特里普拉', 'evt.invasion', 1761, 1761, [(UK, 'party', ''), (TRI, 'affected', 'end' if not A5 else '')],
     'At the Nawab\'s request Harry Verelst sent Lieutenant Mathews with 200 sepoys and two guns into Tripura (February 1761); the Nawab then placed Balaram Manikya on the throne.', '应纳瓦卜之请，哈里·维雷尔斯特遣马修斯中尉率印度兵二百、炮二门入特里普拉（1761年2月）；纳瓦卜遂立巴拉拉姆·马尼基亚。', start_month=2, **EX))
E(ev('Company installation of Durga Manikya', '公司立杜尔加·马尼基亚', 'evt.succession', 1809, 1809, [(UK, 'party', ''), (TRI, 'affected', 'end')],
     'The East India Company decided the succession dispute in Tripura and installed Durga Manikya in place of Rama Ganga Manikya (18 October 1809); thereafter every raja received investiture from the British government.', '东印度公司裁决特里普拉继承之争，以杜尔加·马尼基亚代罗摩·甘加·马尼基亚（1809年10月18日）；此后每任罗阇皆受英国政府授封。', src='enwiki;eb1911_tippera', start_month=10, start_day=18, **EX))
# Dimasa, Jaintia
E(ev('Nirbhay Narayan\'s restoration at Maibang', '尼尔巴耶·那罗延复立于迈邦', 'evt.restoration', 1558, 1559, [(DIM, 'party', 'start')],
     'After a 22-year interregnum, Madanakumara, a son of Detchung, took the throne as Nirbhay Narayan and established his capital at Maibang in the North Cachar Hills.', '经二十二年空位，德春之子马达那库马拉登位，号尼尔巴耶·那罗延，建都北卡恰尔山区之迈邦。', certainty='disputed'))
E(ev('Kachari–Jaintia war (1618)', '卡恰里—贾因蒂亚战争（1618年）', 'evt.war', 1618, 1618, [(DIM, 'party', ''), (JAI, 'party', 'phase'), (AHO, 'party', '')],
     'Dhan Manik of Jaintia took Dimarua; Satrudaman defeated him, installed Jasa Manik on the Jaintia throne, and fought the Ahoms, with whom Dhan Manik had made a marriage alliance.', '贾因蒂亚之丹·马尼克取迪马鲁阿；沙特鲁达曼败之，立亚沙·马尼克为贾因蒂亚王，并与丹·马尼克之姻亲阿洪交战。', certainty='disputed'))
E(ev('Mughal campaign against Jaintia', '莫卧儿征讨贾因蒂亚', 'evt.war', 1676, 1682, [(MUG, 'party', ''), (JAI, 'affected', '')],
     'After the Jaintia raja plundered the country round Sylhet and besieged its fort, the Mughals sent Iradat Khan and Raja Tahawar Singh, who defeated him and brought him back to submission.', '贾因蒂亚罗阇劫掠锡尔赫特周围并围其堡，莫卧儿遣伊拉达特汗与塔哈瓦尔·辛格罗阇，败之并令其复归臣服。', certainty='disputed'))
E(ev('Union of Khaspur with the Dimasa Kingdom', '卡斯布尔并入迪马萨王国', 'evt.unification', 1745, 1745, [(DIM, 'party', 'phase')],
     'On the death of Bhima Singha, the last Koch ruler of Khaspur, whose daughter had married the Dimasa prince Lakshmichandra, the Dimasa kings inherited the Cachar plains and moved their capital to Khaspur.', '卡斯布尔末代科奇统治者毗摩·辛哈卒，其女已嫁迪马萨王子拉克什米旃陀罗，迪马萨诸王遂继承卡恰尔平原并迁都卡斯布尔。'))
E(ev('Henniker\'s expedition to Jaintia', '亨尼克远征贾因蒂亚', 'evt.invasion', 1774, 1774, [(UK, 'party', ''), (JAI, 'affected', 'phase')],
     'Major Henniker led the first British expedition into the Jaintia country over the lime trade; the British were attacked the same year, and the plains were later isolated by forts.', '亨尼克少校因石灰贸易率首次英军远征入贾因蒂亚；同年英军遇袭，其后平原以诸堡隔绝。'))
E(ev('Manipuri seizure of Cachar', '曼尼普尔王子夺取卡恰尔', 'evt.invasion', 1818, 1819, [(DIM, 'affected', 'end'), (MAN, 'party', '')],
     'Marjit Singh invaded Cachar; his brothers Chourjit and Gambhir Singh, at first allies of Govindachandra, drove him out, divided the plains among themselves and Govindachandra fled to Sylhet.', '马吉特·辛格入侵卡恰尔；其兄弟乔尔吉特与甘比尔·辛格初助戈文达钱德拉，后逐之，瓜分平原，戈文达钱德拉逃往锡尔赫特。', src='enwiki;sangai_cachar'))
E(ev('Scott\'s agreement with the Jaintia raja', '斯科特与贾因蒂亚罗阇之协议', 'evt.treaty', 1824, 1824, [(JAI, 'party', 'end'), (UK, 'party', '')],
     'Under threat of invasion after the sacrifice of British subjects, Ram Singh II agreed with David Scott, agent on the north-east frontier, that he would deal only with the British.', '英国臣民遭献祭后，在入侵威胁下，拉姆·辛格二世与东北边境代表大卫·斯科特议定，其对外仅与英国交涉。', certainty='disputed'))
E(ev('British annexation of Jaintia', '英国兼并贾因蒂亚', 'evt.annexation', 1835, 1835, [(JAI, 'affected', 'end'), (UK, 'party', '')],
     'After three British subjects were sacrificed at Phaljur and the raja refused to give up the culprits, the East India Company annexed the Jaintia kingdom (15 March 1835), leaving the raja his Sylhet property and a pension.', '三名英国臣民于法尔朱尔被献祭，罗阇拒交凶手，东印度公司遂兼并贾因蒂亚王国（1835年3月15日），留罗阇锡尔赫特之产业与年金。', src='enwiki;gait_jaintia', start_month=3, start_day=15, certainty='certain', **EX))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
if A8:
    XC('Paṭṭikera', '帕蒂克拉', 1203, 1220, 'i4', None,
       'A kingdom named after the city of Pattikera near the Mainamati hills (Comilla): one king, Ranavankamalla Harikaladeva, is attested by one copper plate of his 17th year (Saka 1141, 1218/1219); EI 27 finds his rule "confined to a small portion of Tippera" beside the Deva kings and calls him a local chieftain; the Pattikera of the Chandra coins and of the Pagan chronicles (Shwe Einthi, the killers of Narathu) gives no dated king or state (I4: the evidence does not establish a state over time) (S151 C073 test, S163 D8 a)',
       '以迈纳马蒂山（库米拉）附近帕蒂克拉城为名之王国：仅一王罗那万迦摩罗·诃利迦罗提婆见于其在位第十七年之一件铜板（沙迦1141年，1218/1219年）；《印度铭文集》第27卷以为其统治“局限于蒂珀拉一隅”，与提婆诸王并存，称之为地方首领；旃陀罗钱币与蒲甘编年史（瑞英蒂、刺杀那罗都者）中之帕蒂克拉未提供有纪年之王或国家（I4：证据不足以确立一持续之国家）（S151 C073检验，S163 D8 a）', src='enwiki;ei27_mehar')
for args in [
        ('Gour Kingdom (Sylhet)', '高尔王国（锡尔赫特）', 630, 1303, 'i4', None,
         'The kingdom of Gour in Sylhet is described from local traditions (the Hattanath tales and later chronicles) from its legendary foundation (630) to Gour Govinda, who fled when Sikandar Khan Ghazi and Shah Jalal took Sylhet for Shamsuddin Firuz Shah of Lakhnauti (1303); the Bhatera copper plates name a line of Srihatta kings (Navagirvana to Kesavadeva) but give no chronology that joins them to the 1303 king, whose name comes from the hagiography of Shah Jalal (I4) (S151 C109 test, recorded in S163)',
         '锡尔赫特之高尔王国见于地方传说（哈塔纳特故事与后世编年），自传说之立国（630年）至高尔·戈文达——锡坎达尔汗·加齐与沙·贾拉勒为勒克瑙蒂之沙姆斯丁·菲鲁兹沙取锡尔赫特时（1303年）出逃；巴泰拉铜板载室利诃多诸王（那婆吉尔瓦纳至盖沙婆提婆），然无年代将其与1303年之王相连，后者之名出自沙·贾拉勒之圣徒传（I4）（S151 C109检验，S163记录）'),
        ('Laur Kingdom', '劳尔王国', 640, 1566, 'i4', None,
         'A petty kingdom of the Sunamganj region whose list of kings (600–810) and Brahmin founder (640) come from tradition; its first attested rulers, Durbar Khan and Habib Khan (Gobind Singh), held Laur as feudal rulers under the Bengal sultans and the Mughals from 1566 (I4, and I5 V3 from 1566) (S151 C109 test, recorded in S163)',
         '苏纳姆甘杰地区之小王国，其王表（600—810年）与婆罗门开国者（640年）出自传说；最早见于记载之统治者杜尔巴尔汗与哈比卜汗（戈宾德·辛格）自1566年起为孟加拉诸苏丹与莫卧儿之封建领主（I4；1566年起I5 V3）（S151 C109检验，S163记录）'),
        ('Ita Kingdom', '伊塔王国', 1170, 1600, 'i4', None,
         'A small kingdom of the Moulvibazar region said to have been granted by a Tripura king to the priest Nidhipati Shastri (12th century); known only from local tradition, without a dated ruler (I4) (S151 C109 test, recorded in S163)',
         '毛尔维巴扎尔地区之小王国，据称为特里普拉王赐予祭司尼迪帕蒂·沙斯特里（12世纪）；仅见于地方传说，无有纪年之统治者（I4）（S151 C109检验，S163记录）'),
        ('Taraf (Tungachal)', '塔拉夫（通加恰尔）', 1170, 1610, 'i1', TRI,
         'A feudal territory of the Habiganj region under Brahmachal, Gour, Tripura and, after 1304, the descendants of Syed Nasiruddin, then held by Khwaja Usman until the Mughal conquest; its rulers were feudatories, never an independent state (I1) (S151 C109 test, recorded in S163)',
         '哈比甘杰地区之封建领地，先后隶属布拉马恰尔、高尔、特里普拉，1304年后为赛义德·纳西鲁丁后裔所有，后为霍加·奥斯曼所据，至莫卧儿征服；其统治者皆为藩属，从未为独立国家（I1）（S151 C109检验，S163记录）'),
        ('Pratapgarh Kingdom', '普拉塔普加尔王国', 1480, 1710, 'i4', None,
         'A Muslim kingdom of the Karimganj borderland said to have been founded by Malik Pratap in the late 15th century, to have defeated Kachar and briefly taken Sylhet under Sultan Bazid, and to have been absorbed by Kachar in the early 18th century; its history survives in family traditions and oral accounts without dated contemporary records (I4) (S151 C109 test, recorded in S163)',
         '卡里姆甘杰边地之穆斯林王国，据称15世纪末由马利克·普拉塔普建立，苏丹巴齐德时败卡恰尔并一度取锡尔赫特，18世纪初为卡恰尔所并；其史仅存于家族传说与口述，无纪年之同时代记载（I4）（S151 C109检验，S163记录）'),
        ('Koch principality of Khaspur', '卡斯布尔科奇公国', 1564, 1745, 'i5_v3', KOC,
         'The Cachar plains taken from Tripura by Chilarai (1564) were ruled from Brahmapur (Khaspur) by his brother Kamal Narayan and his descendants as tributaries of the Koch kings, until the last ruler Bhima Singha\'s daughter brought the principality to the Dimasa kings (1745); no external action of its own is recorded (I5 V3) (recorded in S163)',
         '奇拉莱自特里普拉夺取之卡恰尔平原（1564年）由其弟卡马尔·那罗延及其后裔自婆罗摩普尔（卡斯布尔）统治，为科奇诸王之藩属，至末代统治者毗摩·辛哈之女携公国归迪马萨诸王（1745年）；未见其自主对外行动（I5 V3）（S163记录）')]:
    XC(*args)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s163_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10)
ADM = lambda **kw: d.add_administration(**kw)
if A1:
    ADM(name_en='Burmese occupation of Assam', name_zh='缅甸占领阿萨姆', type='military_occupation', start=1822, end=1826, admin_polity_ids=KON, native_polity_id=AHO, present_day_codes='IND',
        certainty='probable', source='enwiki;eb1911_assam', note_en='Assam governed as a province of Ava by Mingimaha Tilowa and Burmese garrisons after Chandrakanta Singha\'s defeat (1822; S163 D1 a), until the British conquest and the Treaty of Yandabo (1826).',
        note_zh='钱德拉坎塔·辛哈败北后（1822年；S163 D1 a），阿萨姆由明吉摩诃·提洛瓦与缅甸驻军作为阿瓦之一省治理，至英国征服与《扬达波条约》（1826年）止。')
ADM(name_en='Assam (British India)', name_zh='阿萨姆（英属印度）', type='colony', start=1826, end=1947, admin_polity_ids=UK, present_day_codes='IND', certainty='probable', source='enwiki;eb1911_assam',
    note_en='The former Ahom kingdom (P01380) under the East India Company from the Treaty of Yandabo (1826), administered from Bengal, with Upper Assam a protected principality under Purandar Singha (1833–1838); a chief commissionership from 1874, part of Eastern Bengal and Assam (1905–1912) and a province until the independence of India (1947).',
    note_zh='《扬达波条约》（1826年）起前阿洪王国（P01380）归东印度公司，由孟加拉管辖，上阿萨姆为布兰达尔·辛哈之受保护公国（1833—1838年）；1874年起为首席专员省，1905—1912年属东孟加拉和阿萨姆省，此后为省，至印度独立（1947年）。')
ADM(name_en='Upper Assam under Purandar Singha', name_zh='布兰达尔·辛哈治下之上阿萨姆', type='protectorate', start=1833, end=1838, admin_polity_ids=UK, native_polity_id=AHO, present_day_codes='IND',
    certainty='probable', source='enwiki;eb1911_assam', note_en='Upper Assam given by the Company to the former king Purandar Singha as a tributary principality under British protection (1833), reunited with British territory for misgovernment (1838): not counted as the Ahom kingdom (I2).',
    note_zh='公司以上阿萨姆授前王布兰达尔·辛哈为英国保护下之纳贡公国（1833年），因治理不善于1838年收归英国领土：不计为阿洪王国（I2）。')
ADM(name_en='Burmese occupation of Manipur', name_zh='缅甸占领曼尼普尔', type='military_occupation', start=1819, end=1826, admin_polity_ids=KON, native_polity_id=MAN, present_day_codes='IND',
    certainty='probable', source='enwiki;eb1911_manipur', note_en='The Seven Years Devastation: the gap of the Manipur Kingdom (P01391) between the Burmese conquest (1819) and Gambhir Singh\'s expulsion of the Burmese (1825–1826), with puppet kings set up by the Burmese.',
    note_zh='七年浩劫：曼尼普尔王国（P01391）自缅甸征服（1819年）至甘比尔·辛格逐缅军（1825—1826年）间之中断，缅人立傀儡诸王。')
ADM(name_en='Manipur under British protection', name_zh='英国保护下之曼尼普尔', type='protectorate', start=MN_E2, end=1947, admin_polity_ids=UK, native_polity_id=MAN, present_day_codes='IND', certainty='disputed', source='enwiki;eb1911_manipur;kamei_manipur',
    note_en=('From the Kabaw Valley agreement (1834) and the political agency (1835) Britain conducted Manipur\'s foreign relations and settled its successions (S163 D3 a); a princely state after the Anglo-Manipur War (1891), under the Assam administration, until the independence of India (1947).' if A3 else
             'The princely state of Manipur after the Anglo-Manipur War (1891), administered under British supervision during Churachand\'s minority, until the independence of India (1947; S163 D3 b).'),
    note_zh=('自卡包谷地协议（1834年）与政治代表处（1835年）起，英国主持曼尼普尔之对外关系并裁定其继承（S163 D3 a）；英国—曼尼普尔战争（1891年）后为土邦，隶阿萨姆，至印度独立（1947年）。' if A3 else
             '英国—曼尼普尔战争（1891年）后之曼尼普尔土邦，丘拉钱德幼年时由英国监督治理，至印度独立（1947年；S163 D3 b）。'))
ADM(name_en='Manipur State under the Dominion of India', name_zh='印度自治领下之曼尼普尔邦', type='protectorate', start=1947, end=1949, admin_polity_ids=INDU, native_polity_id=MAN, present_day_codes='IND', certainty='probable', source=W,
    note_en='The princely state after its accession to India (11 August 1947), with its own constitution (1947), until the merger agreement of 21 September 1949, in force 15 October 1949.',
    note_zh='加入印度（1947年8月11日）后之土邦，有自己之宪法（1947年），至1949年9月21日并入协定（同年10月15日生效）。')
ADM(name_en='Mughal occupation of Tripura', name_zh='莫卧儿占领特里普拉', type='military_occupation', start=1618, end=1626, admin_polity_ids=MUG, native_polity_id=TRI, present_day_codes='IND;BGD',
    certainty='probable', source='enwiki;eb1911_tippera', note_en='The gap of the Tripura Kingdom (P00694) after the capture of Yashodhar Manikya (1618), until the Mughals withdrew after an epidemic and the nobles chose Kalyan Manikya (1626).',
    note_zh='特里普拉王国（P00694）自亚肖达尔·马尼基亚被俘（1618年）至莫卧儿因疫撤军、贵族推立卡利扬·马尼基亚（1626年）间之中断。')
ADM(name_en='Tripura under British protection', name_zh='英国保护下之特里普拉', type='protectorate', start=TR_E, end=1947, admin_polity_ids=UK, native_polity_id=TRI, present_day_codes='IND', certainty='probable', source='enwiki;eb1911_tippera',
    note_en=('From the Company\'s installation of Durga Manikya (1809) every raja received British investiture; a political agent from 1871; Hill Tippera a princely state until the independence of India (1947), the rajas also holding the Roshnabad estate in British Bengal.' if A5 else
             'From Mathews\' expedition and the Nawab\'s choice of Balaram Manikya (1761), under the Company\'s influence, with British investiture of every raja from 1809, until the independence of India (1947).'),
    note_zh=('自公司立杜尔加·马尼基亚（1809年）起每任罗阇皆受英国授封；1871年起设政治代表；山地蒂珀拉为土邦，至印度独立（1947年），罗阇并领英属孟加拉之罗什纳巴德庄园。' if A5 else
             '自马修斯远征及纳瓦卜立巴拉拉姆·马尼基亚（1761年）起受公司影响，1809年起每任罗阇皆受英国授封，至印度独立（1947年）。'))
ADM(name_en='Tripura State under the Dominion of India', name_zh='印度自治领下之特里普拉邦', type='protectorate', start=1947, end=1949, admin_polity_ids=INDU, native_polity_id=TRI, present_day_codes='IND', certainty='probable', source=W,
    note_en='The princely state after its accession to India (13 August 1947) under the regency of Kanchan Prava Devi, until the merger agreement of 9 September 1949, in force 15 October 1949.',
    note_zh='加入印度（1947年8月13日）后由甘章·普拉巴·德维摄政之土邦，至1949年9月9日并入协定（同年10月15日生效）。')
ADM(name_en='Cachar under British protection', name_zh='英国保护下之卡恰尔', type='protectorate', start=1824, end=1832, admin_polity_ids=UK, native_polity_id=DIM, present_day_codes='IND', certainty='probable', source='enwiki;eb1911_cachar;sangai_cachar',
    note_en='Govindachandra, restored by the British under the Treaty of Badarpur (6 March 1824) as a protected tributary of the Company, ruled the Cachar plains until he was killed without heir (1830); the plains were annexed in 1832.',
    note_zh='戈文达钱德拉依巴达尔普尔条约（1824年3月6日）为英国复立，作为公司之受保护纳贡者统治卡恰尔平原，至1830年无嗣被杀；平原于1832年被兼并。')
ADM(name_en='Cachar District (British India)', name_zh='卡恰尔县（英属印度）', type='colony', start=1832, end=1947, admin_polity_ids=UK, present_day_codes='IND', certainty='probable', source='enwiki;eb1911_cachar',
    note_en='The Cachar plains of the former Dimasa Kingdom (P01720 or its successor ID) annexed by the East India Company (1832), with North Cachar taken over in 1854, until the independence of India (1947).'.replace('P01720 or its successor ID', DIM),
    note_zh='前迪马萨王国（{}）之卡恰尔平原为东印度公司兼并（1832年），北卡恰尔1854年继之，至印度独立（1947年）。'.format(DIM))
if A7:
    ADM(name_en='Jaintia under British protection', name_zh='英国保护下之贾因蒂亚', type='protectorate', start=1824, end=1835, admin_polity_ids=UK, native_polity_id=JAI, present_day_codes='IND;BGD', certainty='disputed', source='enwiki;gait_jaintia',
        note_en='The Jaintia raja\'s agreement with David Scott (1824) to deal only with the British (S163 D7 a), until the annexation of 15 March 1835.',
        note_zh='贾因蒂亚罗阇与大卫·斯科特之协议（1824年），对外仅与英国交涉（S163 D7 a），至1835年3月15日兼并。')
ADM(name_en='Jaintia Hills and plains (British India)', name_zh='贾因蒂亚山与平原（英属印度）', type='colony', start=1835, end=1947, admin_polity_ids=UK, present_day_codes='IND;BGD', certainty='probable', source='enwiki;gait_jaintia',
    note_en='The Jaintia kingdom ({}) annexed by the East India Company (1835): the plains administered directly as parganas of Sylhet, the hills indirectly through fifteen dolois and four sardars, until the independence of India and the partition (1947).'.format(JAI),
    note_zh='贾因蒂亚王国（{}）为东印度公司兼并（1835年）：平原作为锡尔赫特诸帕尔加纳直接治理，山地经十五名多洛伊与四名萨达尔间接治理，至印度独立与分治（1947年）。'.format(JAI))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15): no polygons for the Northeast kingdoms

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #8 Mughal Empire
RSRC = {AHO: 'enwiki;eb1911_ahom;eb1911_assam', MAN: 'enwiki;eb1911_manipur', TRI: 'enwiki;eb1911_tippera', CHU: 'enwiki', DIM: 'enwiki;eb1911_cachar', JAI: 'enwiki;gait_jaintia'}
if PAT:
    RSRC[PAT] = 'enwiki;ei27_mehar'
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
print('S163 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
