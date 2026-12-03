"""S142 — S3-G02-B9: Borneo and Mindanao (Brunei, Sulu, Maguindanao, Buayan, Banjar, Sultanate of Sarawak, Lanfang, Raj of
Sarawak; adds Kutai Kartanegara, Sambas, Pontianak and the Heshun Confederation).
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S142-G02-B9.md. Template: changes/S141_G02_B8.py. One batch under W6
(8 legacy polities and 4 adds: 39 phases and about 150 ruler rows with the recommended switches).

Records: the Confederate States of Lanao defer (S128 C120 tested); Sukadana (Tanjungpura) and Mempawah defer (C122); the East
Bornean states (Bulungan, Berau, Paser, Sambaliung) defer (C124); Santiaogou i2_t1 and Kengwei i5_v3 (C127, Heshun members);
the Chinese kingdom of Tayan under Wu Yuansheng's house defer.

Switches (recommendation first; see the report):
  D1 Sulu's end:        'a' 30 April 1851, the capitulation after the fall of Jolo (R7, the Spanish text; WorldStatesmen:
                            Spanish protectorate 1851–1878) | 'b' 22 July 1878, the protocol after the occupation of Jolo (1876).
  D2 Buayan's end:      'a' 10 March 1887, the capitulation to Spain (R7) | 'b' 22 October 1905, Datu Ali killed (legacy).
  D3 Banjar's end:      'a' 13 August 1787, the contract by which the sultan held the kingdom as a fief of the VOC (R7, as Bone
                            1860 in S140) | 'b' 4 May 1826, the contract with Sultan Adam (T1 in its text; legacy).
  D4 Kutai's start:     'a' c. 1545, Aji Raja Mahkota, the first ruler with a datable episode (v1.16 rule 2; tradition from
                            c. 1300 in the note) | 'b' c. 1300, the traditional foundation by Aji Batara Agung Dewa Sakti.
  D5 Sambas's end:      'a' 1818, the Dutch protectorate contract (R7; WorldStatesmen) | 'b' 1855, the Dutch-backed deposition of
                            Abu Bakar Tajuddin II (idwiki).
  D6 Raj of Sarawak:    'a' from 1846, the outright cession by Brunei (an outsider installed by the overlord fails V1 until then;
                            Wright 1967) | 'b' from 24 September 1841, the grant of Sarawak to James Brooke (legacy).
  D7 Sultanate of Sarawak: 'a' removed (i5_v1: a Bruneian prince appointed by his brother to a frontier province; no own
                            succession or external action recorded) | 'b' kept, 1599–1641.
  D8 Lanfang's end:     'a' 1823, Dutch authority accepted (the heads Dutch-titled kapitan from Liu Taiji; R7) | 'b' 1884 (legacy).

Run from the repo root:  python changes/S142_G02_B9.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S142_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S142')
DATE = '2026-11-13'
W = 'enwiki'
SEA = 'reg.southeast_asia'
BRU, SUL, MAG, BUA, BAN, SWK, LAN, RAJ = 'P00665', 'P00728', 'P00772', 'P00653', 'P00781', 'P00814', 'P00897', 'P00997'
VOC, NL, UK, MING, MAJ, MAT, SPA, SPA2, USA, TER, GOW, WAJ, MAY, TON = ('P00812', 'P00950', 'P00859', 'P00664', 'P00616', 'P00810',
    'P00579', 'P01037', 'P00895', 'P00747', 'P01629', 'P01631', 'P00757', 'P00374')
SUL_E = 1851 if A1 else 1878
BUA_E = 1887 if A2 else 1905
BAN_E = 1787 if A3 else 1826
KUT_S = 1545 if A4 else 1300
SAM_E = 1818 if A5 else 1855
RAJ_S = 1846 if A6 else 1841
LAN_E = 1823 if A8 else 1884

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_brunei', 'Encyclopaedia Britannica, "Brunei: History"', 'https://www.britannica.com/place/Brunei/History', DATE,
         'Read through a search extract: Brunei\'s power declined through the 19th century, notably with the cession of Sarawak to James Brooke in 1841 and its expansion by further grants; Brunei became a British protectorate in 1888, and in 1906 administration was vested in a British resident whose advice the sultan was bound to accept'),
        ('wright1967', 'L. R. Wright, "The Partition of Brunei", Asian Studies 5 (2), 1967, pp. 282–', 'https://asj.upd.edu.ph/mediabox/archive/ASJ-05-02-1967/wright-partition-of-brunei.pdf', DATE,
         'Read through a search extract: Brooke was instrumental in ending the conflict and in 1841 was given the government of Sarawak; five years later he received an outright cession of Sarawak'),
        ('worldstatesmen_brunei', 'WorldStatesmen.org, "Brunei" (chronology)', 'https://worldstatesmen.org/Brunei.html', DATE,
         'Read through a search extract: 24 September 1841 Sarawak granted to James Brooke by the sultan; 8 July 1846 the British under Brooke attack and occupy Brunei; 17 September 1888 British protectorate; 1 January 1906 British protected state'),
        ('worldstatesmen_phl', 'WorldStatesmen.org, "Philippines" (sections Maguindanao, Buayan, Sulu)', 'https://worldstatesmen.org/Philippines.htm', DATE,
         'Read (summary of the page): Maguindanao founded c. 1520, Spanish suzerainty from 15 May 1845; Buayan sultanate listed from c. 1668, ceased to exist 22 October 1905, rulers Anwaruddin Uto 1875–1899 and Dato Ali 1899–1905; Sulu sultanate founded 17 November 1405, Brunei suzerainty c. 1405–1578, Spanish protectorate 1851–1878, Spanish occupation of Jolo 21 February 1876, agreement with the British syndicate over North Borneo 22 January 1878, Spanish suzerainty 22 July 1878; selected sultans of Maguindanao (Kaharuddin Kuda 1699–1702, Khairuddin Hamza 1736–1775) and Sulu (Shahabuddin c. 1685–1710, Jamalul Kiram I 1823–1842)'),
        ('worldstatesmen_borneo', 'WorldStatesmen.org, "Indonesian Traditional States Part 2" (Banjarmasin, Pontianak, Sambas)', 'https://worldstatesmen.org/Indonesia_princely_states2.html', DATE,
         'Read (first part of the page): Banjarmasin — 1526 Banjar sultanate; 13 August 1787 Dutch protectorate (largely not effected until 4 May 1826); 11 June 1860 state extinguished; rulers from Tahlilullah (1679–1708) with exact dates from 1759. Pontianak — 23 October 1771 founded; 5 July 1779 sultan recognised by the Dutch; 16 August 1819 Dutch protectorate; Syarif Abdul Rahman 23 October 1771 – 28 February 1808. Sambas — 1631 Sambas sultanate; 1813 British protectorate; 1818–1946 Dutch protectorate; rulers with exact dates from Muhammad Tajuddin (26 May 1670) to Umar Kamaluddin (23 September 1854)'),
        ('yuan2000_review', 'Review of Yuan Bingling, Chinese Democracies: A Study of the Kongsis of West Borneo (1776–1884) (Leiden, 2000), Budaya Tionghoa (2012)', 'https://www.budaya-tionghoa.net/2012/06/review-buku-chinese-democracies-a-study-of-the-kongsis-of-west-borneo-1776-1884-dr-yuan-bing-ling/', DATE,
         'Read (summary): the Heshun Zongting at Montrado, founded in 1776, was older and larger than the Lanfang kongsi (1777); the history of the kongsis is mainly that of the Montrado kongsi, which fought for its freedom until the decisive battle with the Dutch at Montrado in 1853–1854, in which Lanfang escaped attack; the Dutch subdued Lanfang after the death of its last leader in 1884'),
        ('mindanews_mastura', 'MindaNews, review of Michael O. Mastura, The Rulers of Magindanao in Modern History, 1515–1903 (Ateneo de Manila University Press, 2023)', 'https://mindanews.com/booksmindanews/2023/04/review-great-book-by-an-intellectual-giant/', DATE,
         'Read through a search extract: Mastura lists at least 13 treaties of the Sultanate of Sulu with Spain, Great Britain, the United States and France from 1646 to 1878, and later agreements (1899, 1903, 1915)'),
        ('lentera_kutai', 'Lentera: Journal of Religious Studies (UINSI Samarinda), article on Islam and the kingdom of Kutai Kartanegara', 'https://journal.uinsi.ac.id/index.php/lentera_journal/article/view/194/147', DATE,
         'Read through a search extract: the kings of Kutai and Paser refused the VOC\'s four missions and its demand for a trade monopoly and remained sovereign Islamic kingdoms; Sultan Salehuddin later accepted a treaty of friendship through the guile of George Muller; Bugis help in repelling Murray\'s fleet (1844), after which the Dutch intervened')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')
R7V = ('R7 (standards v1.42) as read in S139 D1 a, S140 D3 a and S141: monopoly, friendship and alliance contracts that left the ruler his own wars and succession do not end the polity; the contract that gives the colonial power the ruler\'s foreign relations, makes him its vassal or puts a resident over him does',
       'R7（标准v1.42）依S139 D1 a、S140 D3 a与S141之读法：仍许君主自主战和与继承之专营、友好或同盟约不使政权终止；将君主外交交予殖民国、使其为藩属或置驻扎官于其上之约则然')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('titles', id='title.datu', en='Datu', zh='达图', gender='n', source=W,
           note_en='Malay and Philippine title of a chief or ruler, used by the early rulers of Maguindanao before they took the title sultan; kept untranslated (A.4)',
           note_zh='马来与菲律宾之首领或君主称号，马京达瑙早期君主称苏丹以前所用；不译（A.4）')
d.add_term('ethnic_groups', id='eth.kutai', en='Kutai', zh='古泰人', parent='eth.austronesian', level='people', source=W,
           note_en='The Malay-speaking people of the lower Mahakam in East Kalimantan, the court people of Kutai Kartanegara (enwiki "Kutai people")',
           note_zh='东加里曼丹马哈坎河下游操马来语之民，古泰卡塔内加拉之宫廷民族（英文维基“古泰人”）')
d.add_term('languages', id='lang.kutai_malay', en='Kutai Malay', zh='古泰马来语', parent='lang.austronesian', level='language',
           iso639_3='vkt', source=W,
           note_en='Tenggarong Kutai Malay, the Malay variety of the Kutai court and the language of the Salasilah Kutai', note_zh='登加龙古泰马来语，古泰宫廷之马来语变体，《古泰世系》之语言')
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.kutai_lama', 'Kutai Lama (Jaitan Layar)', '古泰拉马（贾伊坦拉亚尔）', 'Kutai Lama, Anggana', '安加纳县古泰拉马', 'IDN', '',
     'The first seat of Kutai Kartanegara near the Mahakam delta. Point entered by hand (approximate; no enwiki article)', '古泰卡塔内加拉之最初王都，近马哈坎河三角洲。坐标手工录入（约略；无英文维基条目）', '-0.58', '117.25')
term('place.tenggarong', 'Tenggarong (Tepian Pandan)', '登加龙（特皮安潘丹）', 'Tenggarong', '登加龙', 'IDN', 'Tenggarong',
     'The seat of Kutai Kartanegara from 1782', '1782年起古泰卡塔内加拉之王都')
term('place.kayu_tangi', 'Kayu Tangi (Martapura)', '卡尤坦吉（马塔普拉）', 'Martapura, South Kalimantan', '南加里曼丹马塔普拉', 'IDN', 'Martapura, South Kalimantan',
     'The inland seat of the sultans of Banjar after the Dutch attack on Banjarmasin (1612)', '荷兰攻马辰（1612年）后班贾尔苏丹之内陆王都')
term('place.sambas', 'Sambas (Muara Ulakkan)', '三发（穆阿拉乌拉坎）', 'Sambas', '三发', 'IDN', 'Sambas (town)',
     'The seat of the sultans of Sambas at the meeting of the Sambas, Teberrau and Subah rivers from 1669 (earlier at Lubuk Madung)', '1669年起三发苏丹之王都，在三发河、特贝劳河与苏巴河交汇处（此前在卢布克马东）')
term('place.pontianak', 'Pontianak', '坤甸', 'Pontianak', '坤甸', 'IDN', 'Pontianak',
     'The seat of the Kadriyah sultans at the junction of the Kapuas and Landak rivers, founded in 1771', '1771年所建卡德里亚苏丹之王都，在卡普阿斯河与兰达河交汇处')
term('place.monterado', 'Montrado (Monterado)', '打劳鹿', 'Monterado, Bengkayang', '孟加映县打劳鹿', 'IDN', 'Monterado',
     'The mining town of the Heshun kongsi federation and the seat of its assembly hall', '和顺公司联邦之矿业城镇及其总厅所在')
for pid_, req in [('place.buansa', 'Jolo'), ('place.buayan', 'Datu Piang, Maguindanao del Sur'), ('place.cotabato', 'Cotabato City'),
                  ('place.kota_batu', 'Bandar Seri Begawan'), ('place.kuching', 'Kuching'), ('place.kuin', 'Banjarmasin')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)
d.set_term('places', 'place.mandor', lat='0.27', lon='109.33', source=W, reason='hand point for Mandor (Landak), approximate; enwiki has no article for the town')
d.set_term('places', 'place.mandor', note_en='The seat of the Lanfang kongsi (Dongwanlü) north-east of Pontianak. Point entered by hand (approximate)', note_zh='兰芳公司之总厅所在（东万律），在坤甸东北。坐标手工录入（约略）', source=W)

# ------------------------------------------------------------------ 1. polities: names, enwiki titles, founders, codes
d.set_polity(BRU, enwiki='Sultanate of Brunei (1368–1888)', present_day_codes='BRN;MYS', source=W)
d.set_polity(SUL, enwiki='Sultanate of Sulu', present_day_codes='PHL;MYS', source=W)
d.set_polity(MAG, enwiki='Sultanate of Maguindanao', founder_en='Sharif Kabungsuwan', founder_zh='谢里夫·卡本苏安', source=W)
d.set_polity(BUA, enwiki='Sultanate of Buayan', founder_en='Rajah Silongan', founder_zh='西隆安王', source=W)
d.set_polity(BAN, enwiki='Sultanate of Banjar', source=W)
d.set_polity(LAN, enwiki='Lanfang Republic', source=W)
d.set_polity(RAJ, enwiki='Raj of Sarawak', source=W)
if not A7:
    d.set_polity(SWK, enwiki='Sultanate of Sarawak', founder_en='Sultan Tengah', founder_zh='登加苏丹', source=W)

# ------------------------------------------------------------------ 2. adds (S128 C072 Kutai, C121 Sambas, C123 Pontianak, C126 Heshun)
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='IDN', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

KUT_PH = []
if not A4:
    KUT_PH.append(P(1300, 1545, 'Kings of Kutai Lama', '古泰拉马诸王',
        'Long phase: the Salasilah Kutai records no dated turning point before the 16th century. From the traditional foundation by Aji Batara Agung Dewa Sakti at Jaitan Layar (c. 1300): the Hindu kings of Kutai Lama on the Mahakam delta, named Kute among the lands of Majapahit (1365) and tributary to the Hindu court of Negara Dipa (Hikayat Banjar), until the accession of Aji Raja Mahkota Mulia Alam (c. 1545).',
        '长阶段：《古泰世系》于16世纪以前无有年代可考之转折。自传统所记阿吉·巴塔拉·阿贡·德瓦·萨克蒂于贾伊坦拉亚尔立国（约1300年）起：马哈坎河三角洲古泰拉马之印度教诸王，见列于满者伯夷属地之“Kute”（1365年），纳贡于印度教之内加拉迪帕王廷（《班贾尔纪》），至阿吉·拉惹·马科塔·穆利亚·阿兰即位（约1545年）止。'))
KUT_PH += [P(1545, 1635, 'Aji Raja Mahkota and Aji Dilanggar', '阿吉·拉惹·马科塔与阿吉·迪朗加尔',
        'From the accession of Aji Raja Mahkota Mulia Alam (c. 1545): the court at Kutai Lama on the Mahakam delta, the conversion of the king to Islam by Tuan Tunggang Parangan (c. 1575), Makassarese influence from about 1620, until Aji Pangeran Sinum Panji Mendapa\'s conquest of Martapura (1635).',
        '自阿吉·拉惹·马科塔·穆利亚·阿兰即位（约1545年）起：马哈坎河三角洲古泰拉马之王廷，国王由端·通岗·帕兰甘劝化皈依伊斯兰教（约1575年），约1620年起受望加锡影响，至阿吉·辛努姆·潘吉·门达帕亲王征服马塔普拉（1635年）止。'),
      P(1635, 1735, 'From the conquest of Martapura', '自征服马塔普拉起',
        'From the conquest of the old kingdom of Martapura at Muara Kaman (1635): one kingdom over the Mahakam basin as Kutai Kartanegara ing Martapura, claimed by Banjar as a vassal (1636) and visited by Makassarese and Bugis traders, the reign of the queen Aji Ragi, until the accession of Aji Muhammad Idris, the first ruler styled sultan (1735).',
        '自征服穆阿拉卡曼之马塔普拉古国（1635年）起：以“古泰卡塔内加拉·英·马塔普拉”之名统一马哈坎河流域，班贾尔称其为藩属（1636年），望加锡与武吉斯商人往来，女王阿吉·拉吉在位，至首位称苏丹之君阿吉·穆罕默德·伊德里斯即位（1735年）止。'),
      P(1735, 1780, 'Sultan Idris and the Wajo alliance', '伊德里斯苏丹与瓦焦同盟',
        'From the accession of Aji Muhammad Idris, the first ruler styled sultan (1735): the alliance with La Maddukelleng of Wajo against the VOC, Idris\'s death fighting in Wajo (1739), the court at Pemarangan (Jembayan) and the disputed reign of Aji Kado, until the accession of Aji Muhammad Muslihuddin (1780).',
        '自首位称苏丹之君阿吉·穆罕默德·伊德里斯即位（1735年）起：与瓦焦之拉·马杜凯伦结盟抗荷兰东印度公司，伊德里斯战殁于瓦焦（1739年），王廷居佩马朗安（詹巴延），阿吉·卡多之有争议统治，至阿吉·穆罕默德·穆斯利胡丁即位（1780年）止。'),
      P(1780, 1844, 'Muslihuddin to the treaty of 1844', '穆斯利胡丁至1844年之约',
        'From the accession of Aji Muhammad Muslihuddin (1780): the seat moved to Tenggarong (1782), the reigns of Muslihuddin and Salehuddin I, the Bugis settlement at Samarinda, VOC monopoly contracts refused and a short-lived friendship treaty with the Dutch (1825), until Murray\'s attack and the Dutch expedition forced the treaty of 11 October 1844.',
        '自阿吉·穆罕默德·穆斯利胡丁即位（1780年）起：迁都登加龙（1782年），穆斯利胡丁与萨利胡丁一世在位，武吉斯人居三马林达，拒绝荷兰东印度公司之专营约并与荷兰订短命之友好约（1825年），至默里来攻及荷兰远征迫订1844年10月11日之约止。')]
KUT_START_EN = ('Counted from c. 1545 (S142 D4 a), the accession of Aji Raja Mahkota Mulia Alam, the first ruler with a datable episode (the conversion of the court to Islam by Tuan Tunggang Parangan, c. 1575); the five earlier kings of the Salasilah Kutai (written down in 1849) are a genealogy with reigns of up to 70 years under a founder said to have come down from heaven, so the start is the first attested ruler (v1.16, rule 2). Traditional (nominal) start: 1300 (Aji Batara Agung Dewa Sakti at Jaitan Layar, Kutai Lama). '
                if A4 else
                'Counted from c. 1300 (S142 D4 b), the traditional foundation by Aji Batara Agung Dewa Sakti at Jaitan Layar (Kutai Lama), after the Salasilah Kutai (written down in 1849); the kingdom is named Kute among the lands of Majapahit in the Desawarnana (1365). ')
KUT_START_ZH = ('自约1545年起算（S142 D4 a）：阿吉·拉惹·马科塔·穆利亚·阿兰即位，为首位有可定年事迹之君（端·通岗·帕兰甘劝化宫廷皈依伊斯兰教，约1575年）；《古泰世系》（1849年成书）所载此前五王为世系，在位有长达七十年者，始祖相传自天而降，故以首位有据之君为起点（v1.16第2款）。传统（名义）起始：1300年（阿吉·巴塔拉·阿贡·德瓦·萨克蒂于古泰拉马之贾伊坦拉亚尔立国）。'
                if A4 else
                '自约1300年起算（S142 D4 b）：传统所记阿吉·巴塔拉·阿贡·德瓦·萨克蒂于贾伊坦拉亚尔（古泰拉马）立国，据《古泰世系》（1849年成书）；《爪哇史颂》（1365年）列“Kute”为满者伯夷属地。')
KUT_TIER_EN = (T_A[0] + 'the Banjar–VOC contract of 1635, which names Kutai, and the VOC visits of 1635 and 1671, within the first half.' if A4 else
               T_B[0] + 'the Desawarnana (1365) gives only the place name Kute (T-C7), and the first contemporary records of the kingdom (the Banjar–VOC contract of 1635, VOC visits) fall after the midpoint (1572); the earlier kings are known from the Salasilah Kutai.')
KUT_TIER_ZH = (T_A[1] + '1635年班贾尔与荷兰东印度公司之约（提及古泰）及1635、1671年公司之来访，在前半期。' if A4 else
               T_B[1] + '《爪哇史颂》（1365年）仅有地名“Kute”（T-C7），王国最早之同时代记载（1635年班贾尔与公司之约、公司来访）在中点（1572年）之后；早期诸王见于《古泰世系》。')
KUT = newp('kutai', fields={'name_en': 'Kutai Kartanegara', 'name_zh': '古泰卡塔内加拉', 'enwiki': 'Sultanate of Kutai', 'founder_en': 'Aji Batara Agung Dewa Sakti' if not A4 else 'Aji Raja Mahkota Mulia Alam', 'founder_zh': '阿吉·巴塔拉·阿贡·德瓦·萨克蒂' if not A4 else '阿吉·拉惹·马科塔·穆利亚·阿兰'},
    tier='A' if A4 else 'B',
    spans=[{'start': KUT_S, 'end': 1844, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;idwiki;lentera_kutai;cliopatria',
            'note_en': 'S3-G02-B9 (S142): the Malay kingdom of the lower Mahakam in East Kalimantan, Kutai Kartanegara ing Martapura (Martadipura) from its conquest of the old Hindu kingdom of Martapura at Muara Kaman (1635), styled a sultanate from 1735. ' + R1N[0] + 'it held the Mahakam basin and the coastal Bugis settlements as its own and made war and treaties itself. ' + KUT_START_EN + 'The claims of Banjar (a vassal from 1636, ceded on paper to the VOC in 1787) and the influence of Makassar (c. 1620–1667) and of Wajo (La Maddukelleng, 1730s) are read as tribute and alliance: Kutai kept its own succession and refused the VOC\'s monopoly contracts (Lentera, UINSI); the friendship treaty of 1825 (George Muller) did not last (' + R7V[0] + '). Ends on 11 October 1844 (R7), when, after the repulse of Murray\'s ships and the Dutch expedition that burnt Tenggarong, Sultan Salehuddin I signed a treaty acknowledging the government of the Netherlands Indies and obeying its Resident at Banjarmasin (idwiki); a Dutch civil administrator followed in 1846. Nominal end: 1960 (the Special Region of Kutai dissolved by Indonesia). Cliopatria counts Kutai 1648–1845 (6.8 thousand km²). ' + KUT_TIER_EN,
            'note_zh': 'S3-G02-B9（S142）：东加里曼丹马哈坎河下游之马来王国，自征服穆阿拉卡曼之印度教马塔普拉古国（1635年）起称“古泰卡塔内加拉·英·马塔普拉”，1735年起称苏丹国。' + R1N[1] + '其据马哈坎河流域与沿海武吉斯人聚落为己有，自主战和订约。' + KUT_START_ZH + '班贾尔之宣称（1636年起为藩属，1787年纸面上割予荷兰东印度公司）及望加锡（约1620—1667年）与瓦焦（拉·马杜凯伦，1730年代）之影响读作纳贡与同盟：古泰自主继承，并拒绝公司之专营约（三马林达国立伊斯兰大学《灯笼》期刊）；1825年之友好约（乔治·穆勒）未能持久（' + R7V[1] + '）。止于1844年10月11日（R7）：默里之船被击退、荷兰远征焚毁登加龙后，萨利胡丁一世苏丹签约，承认荷属东印度政府并服从驻马辰之驻扎官（印尼文维基）；1846年荷兰民政官随至。名义终止：1960年（印度尼西亚撤销古泰特区）。Cliopatria计古泰为1648—1845年（6.8千平方公里）。' + KUT_TIER_ZH}],
    phases=KUT_PH, src='enwiki;idwiki', reason='S3-G02-B9 (S142): S128 C072 tested, Kutai Kartanegara added (R1 b)')

SAM_PH = [P(1631, 1732, 'Raden Sulaiman\'s house', '拉登·苏莱曼家族',
            'From the foundation of the sultanate by Raden Sulaiman, Sultan Muhammad Shafiuddin I (c. 1631): the new seat at Lubuk Madung and then Muara Ulakkan (1669), ties of marriage with Brunei, Sukadana and Matan, the pepper and gold trade of the Sambas river, until the accession of Abu Bakar Kamaluddin (1732).',
            '自拉登·苏莱曼即苏丹穆罕默德·沙菲乌丁一世建苏丹国（约1631年）起：新都卢布克马东，后迁穆阿拉乌拉坎（1669年），与文莱、苏卡达纳、马坦联姻，三发河之胡椒与黄金贸易，至阿布·巴卡尔·卡马鲁丁即位（1732年）止。'),
          P(1732, 1776, 'Abu Bakar Kamaluddin and the gold mines', '阿布·巴卡尔·卡马鲁丁与金矿',
            'From the accession of Abu Bakar Kamaluddin (1732): Sambas at its widest from Tanjung Datuk to the Duri river and inland to Montrado, Chinese miners brought in for the gold of Montrado (from 1762), until the mining kongsis federated as the Heshun (1776).',
            '自阿布·巴卡尔·卡马鲁丁即位（1732年）起：三发疆域最广，自丹戎达图至杜里河，内及打劳鹿，招华人矿工采打劳鹿之金（1762年起），至矿业公司联合为和顺（1776年）止。'),
          P(1776, 1818 if A5 else 1818, 'The kongsis and the British', '诸公司与英国人',
            'From the federation of the mining kongsis as the Heshun (1776): the gold districts governed by the kongsis, Sambas\'s fleet in a sea war with British shipping (1805–1813) and the British expeditions (1812–1813), until the contract with the Dutch (1818).',
            '自矿业公司联合为和顺（1776年）起：金矿区由诸公司自治，三发舰队与英国船只之海战（1805—1813年）及英国之远征（1812—1813年），至与荷兰订约（1818年）止。')]
if not A5:
    SAM_PH.append(P(1818, 1855, 'The Dutch post at Sambas', '三发之荷兰站',
            'From the contract with the Dutch (1818): a Dutch post at Sambas managing the kongsis, the kongsi wars at Montrado and Pamangkat (1850–1854), until the Dutch-backed deposition of Abu Bakar Tajuddin II (1855).',
            '自与荷兰订约（1818年）起：荷兰于三发设站管理诸公司，打劳鹿与邦戛之公司战争（1850—1854年），至荷兰支持下废黜阿布·巴卡尔·塔朱丁二世（1855年）止。'))
SAM_END_EN = ('Ends in 1818 (S142 D5 a; R7), with the contract that made Sambas a Dutch protectorate (WorldStatesmen: Dutch protectorate 1818–1946; enwiki: the Dutch took control in 1819); idwiki holds that the sultan still controlled the Dutch post, which only managed the kongsis, until 1855. Nominal end: 1855 (the Dutch-backed accession of Umar Kamaluddin). The British capture of Sambas (1813; WorldStatesmen: British protectorate 1813) is told here and not made a gap. '
              if A5 else
              'Ends in 1855 (S142 D5 b), when the Dutch backed Raden Tokok (Umar Kamaluddin) against Sultan Abu Bakar Tajuddin II and exiled him to Java, an overlord\'s choice of the ruler (V1); idwiki holds that the Dutch post set up in 1818–1819 was controlled by the sultan and only managed the kongsis. The contract of 1818 (WorldStatesmen: Dutch protectorate) is read as not applied in practice. ')
SAM_END_ZH = ('止于1818年（S142 D5 a；R7）：三发与荷兰订约成为其保护国（WorldStatesmen：1818—1946年为荷兰保护国；英文维基：荷兰于1819年取得控制）；印尼文维基则谓至1855年苏丹仍掌控荷兰站，后者仅管理诸公司。名义终止：1855年（荷兰支持下乌马尔·卡马鲁丁即位）。英国攻取三发（1813年；WorldStatesmen：1813年为英国保护国）于此记述，不作中断。'
              if A5 else
              '止于1855年（S142 D5 b）：荷兰支持拉登·托科（乌马尔·卡马鲁丁）对抗阿布·巴卡尔·塔朱丁二世苏丹并将其流放爪哇，属宗主择立君主（V1）；印尼文维基谓1818—1819年所设荷兰站受苏丹掌控，仅管理诸公司。1818年之约（WorldStatesmen：荷兰保护国）读作未在实践中施行。')
SAM = newp('sambas', fields={'name_en': 'Sultanate of Sambas', 'name_zh': '三发苏丹国', 'enwiki': 'Sultanate of Sambas', 'founder_en': 'Raden Sulaiman', 'founder_zh': '拉登·苏莱曼'},
    spans=[{'start': 1631, 'end': SAM_E, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;idwiki;worldstatesmen_borneo;cliopatria',
            'note_en': 'S3-G02-B9 (S142): the Malay sultanate of the Sambas river in West Kalimantan, founded by Raden Sulaiman, son of Sultan Tengah of Sarawak (a prince of Brunei), who left the old Panembahan court at Kota Lama and set up his own kingdom. ' + R1N[0] + 'it had its own succession, army and fleet and was subject to no outside power before the 19th century (idwiki). Counted from c. 1631, the date of idwiki and WorldStatesmen (enwiki gives 1675; idwiki\'s own narrative puts the move from Kota Lama c. 1655). The older Panembahan kingdom of Sambas (1609, a VOC trade contract) was another house and is not counted. ' + SAM_END_EN + 'Cliopatria counts Sambas 1619–1821 (5.8 thousand km²). ' + T_A[0] + 'the VOC\'s dealings with the kingdoms of West Borneo and the dated reigns of WorldStatesmen from 1670, within the first half.',
            'note_zh': 'S3-G02-B9（S142）：西加里曼丹三发河之马来苏丹国，由砂拉越登加苏丹（文莱王子）之子拉登·苏莱曼所建，其离开哥打拉马之旧帕内巴汉王廷而自立。' + R1N[1] + '其自主继承，有己之军队与舰队，19世纪以前不受任何外力支配（印尼文维基）。自约1631年起算，从印尼文维基与WorldStatesmen（英文维基作1675年；印尼文维基自身叙述将迁离哥打拉马定于约1655年）。较早之三发帕内巴汉王国（1609年与荷兰东印度公司订贸易约）属另一家族，不计。' + SAM_END_ZH + 'Cliopatria计三发为1619—1821年（5.8千平方公里）。' + T_A[1] + '荷兰东印度公司与西婆罗洲诸国之往来及WorldStatesmen自1670年起之君主纪年，在前半期。'}],
    phases=SAM_PH, src='enwiki;idwiki;worldstatesmen_borneo', reason='S3-G02-B9 (S142): S128 C121 tested, Sambas added (R1 b; under R1 a it had been filtered)')

PON = newp('pontianak', fields={'name_en': 'Pontianak Sultanate', 'name_zh': '坤甸苏丹国', 'enwiki': 'Pontianak Sultanate', 'founder_en': 'Syarif Abdurrahman Alkadrie', 'founder_zh': '谢里夫·阿卜杜勒拉赫曼·卡德里'},
    spans=[{'start': 1771, 'end': 1779, 'certainty': 'probable', 'source': 'enwiki;worldstatesmen_borneo;cliopatria',
            'note_en': 'S3-G02-B9 (S142): the Arab-Malay sultanate at the junction of the Kapuas and Landak rivers, founded on 23 October 1771 by Syarif Abdurrahman Alkadrie, a Hadhrami sayyid from Mempawah married into the houses of Mempawah and Banjar. ' + R1N[0] + 'from 1771 it had its own ruler, forces and trade; included under I3 (no minimum duration). Ends on 5 July 1779 (R7), with the contract by which the VOC, holding the land by Banten\'s cession (1778), recognised Abdurrahman as sultan, took Tanah Seribu opposite the palace and seated its Resident for West Borneo at Pontianak (enwiki; WorldStatesmen: sultan recognised by the Dutch 5 July 1779). Nominal end: 1950 (the sultanate abolished by Indonesia; WorldStatesmen gives the Dutch protectorate of 16 August 1819). Cliopatria counts it 1772–1827 (4.1 thousand km²). ' + T_A[0] + 'the VOC\'s records of 1778–1779 (W. A. Palm), within the first half.',
            'note_zh': 'S3-G02-B9（S142）：卡普阿斯河与兰达河交汇处之阿拉伯—马来苏丹国，1771年10月23日由谢里夫·阿卜杜勒拉赫曼·卡德里所建，其为来自门帕瓦之哈德拉毛赛义德，与门帕瓦及班贾尔王室联姻。' + R1N[1] + '1771年起有己之君主、武力与贸易；依I3收录（无最短存续之限）。止于1779年7月5日（R7）：荷兰东印度公司以万丹之割让（1778年）据其地，依约承认阿卜杜勒拉赫曼为苏丹，取王宫对岸之坦纳塞里布，并将其西婆罗洲驻扎官驻于坤甸（英文维基；WorldStatesmen：1779年7月5日苏丹获荷兰承认）。名义终止：1950年（印度尼西亚撤销苏丹国；WorldStatesmen以1819年8月16日为荷兰保护国之始）。Cliopatria计为1772—1827年（4.1千平方公里）。' + T_A[1] + '1778—1779年荷兰东印度公司之记录（W. A. 帕尔姆），在前半期。'}],
    phases=[P(1771, 1779, 'Syarif Abdurrahman\'s foundation', '谢里夫·阿卜杜勒拉赫曼之立国',
              'From the foundation of Pontianak by Syarif Abdurrahman Alkadrie (1771): a new port at the river junction living on trade and alliances with Mempawah, Banjar and the Lanfang kongsi, until the contract by which the VOC recognised him as sultan and seated its Resident at Pontianak (1779).',
              '自谢里夫·阿卜杜勒拉赫曼·卡德里建坤甸（1771年）起：河流交汇处之新港，以贸易及与门帕瓦、班贾尔、兰芳公司之同盟为生，至荷兰东印度公司依约承认其为苏丹并驻扎官驻坤甸（1779年）止。')],
    src='enwiki;worldstatesmen_borneo', reason='S3-G02-B9 (S142): S128 C123 tested, Pontianak added (R1 b; under R1 a it had been filtered)')

HES = newp('heshun', fields={'name_en': 'Heshun Confederation', 'name_zh': '和顺总厅', 'enwiki': ''},
    tier='B',
    spans=[{'start': 1776, 'end': 1854, 'certainty': 'probable', 'source': 'enwiki;yuan2000_review',
            'note_en': 'S3-G02-B9 (S142): the federation (Fosjoen, Heshun Zongting) of the Chinese gold-mining kongsis of Montrado in West Borneo, with an assembly hall of delegates that elected a headman every four months and acted for its members towards Sambas, the other kongsis and the Dutch. A confederation with standing common institutions (I5 v1.12), counted as one polity; its members are recorded singly (Santiaogou, Kengwei). Counted from 1776, when fourteen kongsis round Montrado united (enwiki "Kongsi republics"; Yuan via the review: founded 1776). The Dutch occupation of Montrado and the treaty of 1823 in which the kongsis recognised Dutch administration (the seals of Kengwei and Lintian) are read as a phase, not the end: the Dagang kongsi rose in 1824 and the Dutch stayed out of West Borneo for about two decades, in which Heshun made its own wars (Kengwei and Xiawu, 1837–1839; Santiaogou and Sambas, 1850), so practice departed clearly from the text (I2). Ends in July 1854, when the Dutch expedition under Andresen took Montrado and declared the kongsi council disbanded (enwiki "Expedition against the Chinese in Montrado"; Yuan: the decisive battle at Montrado, 1853–1854). ' + T_B[0] + 'its history is known from the Dutch sinologists\' accounts written after 1850; the first contemporary records (the Dutch return to West Borneo, 1818) fall within 25 years of the midpoint (1815), borderline, and the earlier headmen are known only from those later accounts.',
            'note_zh': 'S3-G02-B9（S142）：西婆罗洲打劳鹿华人金矿公司之联邦（和顺总厅），设代表组成之总厅，每四个月推选总长，对三发、其他公司及荷兰代表各成员行事。为有常设共同机构之邦联（I5 v1.12），作一个政权计；其成员逐一记录（三条沟、坑尾）。自1776年起算：打劳鹿周围十四公司联合（英文维基“公司共和国”；袁冰凌经书评：1776年创立）。荷兰占领打劳鹿及1823年诸公司承认荷兰管治之约（坑尾、林田之印）读作一阶段而非终止：大港公司于1824年起事，荷兰此后约二十年不入西婆罗洲，和顺期间自主战事（坑尾与下屋，1837—1839年；三条沟与三发，1850年），实践明显背离约文（I2）。止于1854年7月：安德烈森所率荷兰远征攻取打劳鹿并宣布解散公司总厅（英文维基“打劳鹿华人远征”；袁冰凌：决定性之打劳鹿之战，1853—1854年）。' + T_B[1] + '其历史见于1850年后荷兰汉学家之记述；最早同时代记载（荷兰1818年重返西婆罗洲）在中点（1815年）前后25年内，属临界，早期总长仅见于晚出之记述。'}],
    phases=[P(1776, 1808, 'The fourteen kongsis', '十四公司',
              'From the union of fourteen mining kongsis round Montrado in the Heshun assembly hall (1776): headmen elected every four months, mines spreading to Larah, Lumar and Seminis, until the Dagang kongsi destroyed the Xin Bafen kongsi (1808).',
              '自打劳鹿周围十四矿业公司合组和顺总厅（1776年）起：总长每四个月一选，矿区扩及拉腊、卢马尔与塞米尼斯，至大港公司灭新八分公司（1808年）止。'),
            P(1808, 1823, 'Dagang and Santiaogou', '大港与三条沟',
              'From the destruction of Xin Bafen (1808): seven kongsis left under the power of Dagang and Santiaogou, the headmen Liu Zhengbao, Hu Yalu and Zhu Fenghua, the Dutch return to West Borneo (1818) and Santiaogou\'s flight from Montrado (1822), until the Dutch occupation of Montrado (1823).',
              '自新八分被灭（1808年）起：所余七公司由大港与三条沟掌权，总长刘正宝、胡亚禄与朱凤华，荷兰重返西婆罗洲（1818年），三条沟逃离打劳鹿（1822年），至荷兰占领打劳鹿（1823年）止。'),
            P(1823, 1854, 'From the Dutch occupation of Montrado', '自荷兰占领打劳鹿起',
              'From the Dutch occupation of Montrado and Tobias\'s demands (1823): Dagang\'s revolt (1824) and two decades without Dutch interference, the absorption of Kengwei and Xiawu (1839), the war with Santiaogou and Sambas (1850), until the Dutch expedition dissolved the assembly hall (1854).',
              '自荷兰占领打劳鹿及托比亚斯之要求（1823年）起：大港起事（1824年），二十年不受荷兰干预，并吞坑尾与下屋（1839年），与三条沟及三发交战（1850年），至荷兰远征解散总厅（1854年）止。')],
    src='enwiki;yuan2000_review', reason='S3-G02-B9 (S142): S128 C126 tested, the Heshun Confederation added (I5 v1.12)')

# ------------------------------------------------------------------ 3. names
NAMES = [(BRU, 'alternative', 'Bruneian Empire', '文莱帝国', '', '', 'Common English name for the sultanate at its height (enwiki)', '苏丹国极盛时之通用英文名（英文维基）'),
         (BRU, 'alternative', 'Boni', '浡泥', '', '', 'Name in the Ming records (Ming shi; also 渤泥)', '明代记载之国名（《明史》；亦作渤泥）'),
         (SUL, 'alternative', 'Lupah Sug', '苏禄地', '', '', 'Tausug name of the land of Sulu', '陶苏格语对苏禄之称'),
         (MAG, 'alternative', 'Magindanaw', '马京达瑙（马京达瑙语）', '', '', 'Maguindanaon name (Kasultanan nu Magindanaw)', '马京达瑙语国名'),
         (BUA, 'alternative', 'Rajahnate of Buayan', '布瓦延王国', '', '', 'Name after the title of its rulers, the Rajah Buayan', '依其君主称号“布瓦延王”之称'),
         (BAN, 'alternative', 'Banjarmasin', '马辰', '', '', 'Name after the capital, used by the VOC and the Dutch', '依都城之称，荷兰东印度公司与荷兰人所用'),
         (BAN, 'historiographic', 'Kayu Tangi Kingdom', '卡尤坦吉王国', '1612', str(BAN_E), 'Name used while the capital was at Kayu Tangi (Martapura)', '都卡尤坦吉（马塔普拉）时期之称'),
         (KUT, 'alternative', 'Kutai', '古泰', '', '', 'Short name', '简称'),
         (KUT, 'official', 'Kutai Kartanegara ing Martapura', '古泰卡塔内加拉·英·马塔普拉', '1635', '1844', 'The name taken after the conquest of Martapura (1635); also Martadipura (enwiki "Sultanate of Kutai")', '征服马塔普拉（1635年）后所取之国名；亦作马塔迪普拉（英文维基“古泰苏丹国”）'),
         (PON, 'alternative', 'Kadriyah Sultanate', '卡德里亚苏丹国', '', '', 'Name after the ruling house (Alkadrie)', '依王室（卡德里）之称'),
         (RAJ, 'alternative', 'Kingdom of Sarawak', '砂拉越王国（英文别称）', '', '', 'Name used in the Brookes\' treaties and the enwiki infobox', '布鲁克条约与英文维基信息框所用之名'),
         (RAJ, 'alternative', 'Brooke Raj', '布鲁克王朝', '', '', 'Name after the dynasty of the White Rajahs', '依白人拉惹王朝之称'),
         (LAN, 'alternative', 'Lanfang Kongsi', '兰芳公司', '', '', 'Its own name (Dongwanlü Lanfang Kongsi Zongting); "republic" is a later scholars\' term', '其自称（东万律兰芳公司总厅）；“共和国”为后世学者之称'),
         (HES, 'alternative', 'Fosjoen', '和顺（客家话）', '', '', 'Hakka name in the Dutch sources', '荷兰文献中之客家话称'),
         (HES, 'alternative', 'Heshun Zongting', '和顺总厅', '', '', 'Name of the federation\'s assembly hall at Montrado', '联邦设于打劳鹿之总厅之名')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans of the existing polities
d.set_span(BRU, 1, start=1368, end=1888, start_precision='circa', certainty='probable', source='enwiki;britannica_brunei;worldstatesmen_brunei;cliopatria', drop_phases=True,
    note_en='S3-G02-B9 (S142): the Malay sultanate of Brunei Bay on the north coast of Borneo, at its height under Bolkiah the overlord of the coasts of northern Borneo, the Sulu archipelago and Manila Bay. Counted from c. 1368, the conventional date of Awang Alak Betatar\'s conversion as Sultan Muhammad Shah (enwiki list: 1363/1368); the Ming envoys of 1370 found the king "Mahamosha" there, and the Song-era Boni (977) is not securely the same polity (enwiki: probably western Borneo). Traditional (nominal) start: 1363 (Muhammad Shah\'s conversion in Brunei\'s official history). Tribute to Majapahit (Desawarnana, 1365) and investiture by the Ming (1405, 1408) are read as tribute. The Anglo-Bruneian treaty of 1847 (no cessions to other powers without British consent) is a limit, not T1 (I2). Ends on 17 September 1888, with the agreement that made Brunei a British protectorate, Britain conducting its foreign relations (T1; Britannica: protectorate 1888, a resident whose advice was binding from 1906; WorldStatesmen). Nominal end: 1984 (independence; Brunei Darussalam is a separate polity). Cliopatria counts the Sultanate of Brunei from 1363 (4.8 thousand km², 231 in 1512–1581). ' + T_A[0] + 'the Ming envoys of 1370 and Brunei\'s embassies of 1371–1425 (Ming shi), within the first half.',
    note_zh='S3-G02-B9（S142）：婆罗洲北岸文莱湾之马来苏丹国，博尔基亚时极盛，为婆罗洲北部沿岸、苏禄群岛与马尼拉湾之宗主。自约1368年起算，即阿旺·阿拉克·贝塔塔尔皈依伊斯兰教为苏丹穆罕默德·沙之通行年代（英文维基名录：1363/1368年）；1370年明使见其王“马合谟沙”，宋代之浡泥（977年）未能确指为同一政权（英文维基：或在婆罗洲西部）。传统（名义）起始：1363年（文莱官方史所记穆罕默德·沙皈依）。对满者伯夷之纳贡（《爪哇史颂》，1365年）及明朝之册封（1405、1408年）读作纳贡。1847年英文之约（未经英国同意不得割地予他国）属限制而非T1（I2）。止于1888年9月17日：文莱依约成为英国保护国，外交归英国（T1；大英百科：1888年为保护国，1906年起驻扎官之意见具约束力；WorldStatesmen）。名义终止：1984年（独立；文莱达鲁萨兰国另为一政权）。Cliopatria计文莱苏丹国自1363年起（4.8千平方公里，1512—1581年为231千）。' + T_A[1] + '1370年明使及文莱1371—1425年之入贡（《明史》），在前半期。')
SUL_END_EN = ('Ends on 30 April 1851 (S142 D1 a; R7), when, after the Spanish took Jolo, Sultan Pulalun signed a treaty by which Sulu and its dependencies became part of the Philippine Islands under the sovereignty of Spain (enwiki; WorldStatesmen: Spanish protectorate 1851–1878); the Tausug text was understood differently, Spain held no post in Sulu until it occupied Jolo (1876), and the sultan granted North Borneo to Overbeck and Dent himself (22 January 1878), but the treaty text sets the presumption (I2). Nominal end: 1915 (the Carpenter Agreement; the Spanish protocol of 1878 and the Bates Treaty of 1899 in between). '
              if A1 else
              'Ends on 22 July 1878 (S142 D1 b), with the protocol by which Sultan Jamal ul-Azam accepted Spanish sovereignty after the occupation of Jolo (21 February 1876) (WorldStatesmen: Spanish suzerainty 22 July 1878); the capitulation of 30 April 1851 is read as not applied in practice: the Tausug text was understood differently, Spain held no post in Sulu until 1876, and the sultan still made his own treaties, granting North Borneo to Overbeck and Dent (22 January 1878). Nominal end: 1915 (the Carpenter Agreement). ')
SUL_END_ZH = ('止于1851年4月30日（S142 D1 a；R7）：西班牙攻取霍洛后，普拉伦苏丹签约，苏禄及其属地并入西班牙主权下之菲律宾群岛（英文维基；WorldStatesmen：1851—1878年为西班牙保护国）；陶苏格文本之理解不同，西班牙至占领霍洛（1876年）前在苏禄无驻点，苏丹仍自行将北婆罗洲授予奥弗贝克与登特（1878年1月22日），然约文定其推定（I2）。名义终止：1915年（卡彭特协定；其间有1878年之西班牙议定书与1899年之贝茨条约）。'
              if A1 else
              '止于1878年7月22日（S142 D1 b）：西班牙占领霍洛（1876年2月21日）后，贾马尔·阿扎姆苏丹依议定书承认西班牙主权（WorldStatesmen：1878年7月22日为西班牙宗主）；1851年4月30日之降约读作未在实践中施行：陶苏格文本理解不同，西班牙至1876年在苏禄无驻点，苏丹仍自订条约，将北婆罗洲授予奥弗贝克与登特（1878年1月22日）。名义终止：1915年（卡彭特协定）。')
d.set_span(SUL, 1, start=1450, end=SUL_E, start_precision='circa', certainty='probable', source='enwiki;worldstatesmen_phl;cliopatria', drop_phases=True,
    note_en='S3-G02-B9 (S142): the Tausug sultanate of the Sulu archipelago (Jolo), from the 18th century also over the north-east coast of Borneo, the centre of the Iranun and Balangingi slave raids. Counted from c. 1450, the reign of Sharif ul-Hashim (Abu Bakr), son-in-law of the Buansa chief Raja Baguinda, as the enwiki list gives it (legacy 1457). Traditional (nominal) start: 1405 (17 November 1405 in the tarsila; WorldStatesmen). The three kings of Sulu who came to the Ming court in 1417 ruled separate kingdoms on the islands and are not counted as this polity. Brunei\'s suzerainty to 1578 (WorldStatesmen) and the peace treaties with Spain (1646, 1737) are read as tribute and alliance. ' + SUL_END_EN + 'Cliopatria counts the Sultanate of Sulu 1459–1879 (1.8 to 68 thousand km², with North Borneo from 1673). ' + T_A[0] + 'Pigafetta (1521) and the Spanish records of the Castilian War (1578), within the first half.',
    note_zh='S3-G02-B9（S142）：苏禄群岛（霍洛）之陶苏格苏丹国，18世纪起兼领婆罗洲东北岸，为伊拉农与巴兰吉吉掠奴之中心。自约1450年起算，即布安萨首领拉惹·巴金达之婿谢里夫·哈希姆（阿布·伯克尔）在位，从英文维基名录（旧作1457年）。传统（名义）起始：1405年（世系谱作1405年11月17日；WorldStatesmen）。1417年入明之苏禄三王各治群岛上之别国，不计为本政权。至1578年之文莱宗主（WorldStatesmen）及与西班牙之和约（1646、1737年）读作纳贡与同盟。' + SUL_END_ZH + 'Cliopatria计苏禄苏丹国为1459—1879年（1.8至68千平方公里，1673年起含北婆罗洲）。' + T_A[1] + '皮加费塔（1521年）与卡斯蒂利亚战争之西班牙记载（1578年），在前半期。')
d.set_span(MAG, 1, start=1515, end=1861, start_precision='circa', certainty='probable', source='enwiki;worldstatesmen_phl;cliopatria', drop_phases=True,
    note_en='S3-G02-B9 (S142): the sultanate of the lower Pulangi (Cotabato) valley and the coasts of south-western Mindanao, at its height under Sultan Kudarat the leading Moro power. Counted from c. 1515, when Sharif Kabungsuwan of Johor settled at Malabang and founded the dynasty (enwiki list; WorldStatesmen: c. 1520). The Chinese Wenduling (1304) is not securely Maguindanao. The peace with Spain of 1645 and the cession of Palawan (1705) left it its own wars and succession. Ends in 1861 (R7), when Sultan Muhammad Makakwa accepted Spanish sovereignty and a Spanish garrison at Cotabato, the reading Stage 2 used and R7 records; WorldStatesmen dates Spanish suzerainty from 15 May 1845, a treaty read as not applied in practice. Nominal end: 1888 (death of Sultan Jalal ud-Din Pablu; Buayan carried on the resistance). Cliopatria counts the Sultanate of Maguindanao 1521–1852. ' + T_A[0] + 'the Spanish records from 1579 and Figueroa\'s expedition (1596), within the first half.',
    note_zh='S3-G02-B9（S142）：普朗伊河（哥打巴托）下游河谷与棉兰老西南沿岸之苏丹国，库达拉特苏丹时为摩洛首强。自约1515年起算：柔佛之谢里夫·卡本苏安定居马拉邦并立王朝（英文维基名录；WorldStatesmen：约1520年）。1304年汉文之“文杜陵”未能确指为马京达瑙。1645年与西班牙之和约及割让巴拉望（1705年）仍许其自主战和与继承。止于1861年（R7）：穆罕默德·马卡夸苏丹承认西班牙主权并许其驻军哥打巴托，为第二阶段所用、R7所载之读法；WorldStatesmen以1845年5月15日为西班牙宗主之始，该约读作未在实践中施行。名义终止：1888年（贾拉勒丁·帕布卢苏丹卒；布瓦延继续抵抗）。Cliopatria计马京达瑙苏丹国为1521—1852年。' + T_A[1] + '1579年起之西班牙记载与菲格罗亚之远征（1596年），在前半期。')
BUA_END_EN = ('Ends on 10 March 1887 (S142 D2 a; R7), with the capitulation by which Buayan became a vassal of Spain; Datu Uto saw it as a peace treaty, but Spain then built forts in its lands (Reina Regente at Tinungkup, Pikit). Nominal end: 1905 (Datu Ali killed by American forces at the Malala river, 22 October 1905; WorldStatesmen). '
              if A2 else
              'Ends on 22 October 1905 (S142 D2 b), when Datu Ali, Rajah Buayan from 1899, was killed by American forces at the Malala river and Buayan was absorbed into the American administration (enwiki; WorldStatesmen); the capitulation to Spain of 10 March 1887 is read as a peace treaty, as Datu Uto saw it. ')
BUA_END_ZH = ('止于1887年3月10日（S142 D2 a；R7）：布瓦延依降约成为西班牙之藩属；拿督乌托视之为和约，然西班牙随即于其地筑堡（廷农库普之摄政王后堡、皮基特）。名义终止：1905年（1905年10月22日拿督阿里于马拉拉河为美军所杀；WorldStatesmen）。'
              if A2 else
              '止于1905年10月22日（S142 D2 b）：1899年起为布瓦延王之拿督阿里于马拉拉河为美军所杀，布瓦延并入美国管治（英文维基；WorldStatesmen）；1887年3月10日对西班牙之降约读作和约，如拿督乌托所视。')
d.set_span(BUA, 1, start=1596, end=BUA_E, start_precision='circa', certainty='disputed', source='enwiki;worldstatesmen_phl', drop_phases=True,
    note_en='S3-G02-B9 (S142): the upriver (sa raya) sultanate of the upper Pulangi valley, rival of Maguindanao, with a port at Sarangani Bay. Counted from c. 1596, when the Spanish first met its ruler, Rajah Silongan, who repulsed the joint force of Maguindanao and Spain; the earlier rulers from Datu Mamu are known only from the tarsila genealogies (v1.16, rule 2), and the legacy span from 1350 is not kept. Traditional (nominal) start: 1350 (Datu Mamu, first ruler of the tarsila). The agreement of 1605 recognising Silongan as paramount in return for allegiance to Spain did not stop his alliance with Ternate; under Kudarat (from 1648) Buayan stood under Maguindanao\'s ascendancy, read as tribute; its 18th-century rulers are not recorded. WorldStatesmen lists the Sultanate of Buayan from c. 1668. ' + BUA_END_EN + T_A[0] + 'the Spanish accounts of 1596, at the start.',
    note_zh='S3-G02-B9（S142）：普朗伊河上游河谷之上游（萨拉亚）苏丹国，马京达瑙之劲敌，于萨兰加尼湾有港。自约1596年起算：西班牙人首遇其君西隆安王，其击退马京达瑙与西班牙联军；自拿督马穆以下之早期诸君仅见于世系谱（v1.16第2款），旧有自1350年起之时段不予保留。传统（名义）起始：1350年（世系谱所载首位君主拿督马穆）。1605年承认西隆安为最高君主以换其效忠西班牙之协议未阻其与德那第结盟；库达拉特时（1648年起）布瓦延居马京达瑙优势之下，读作纳贡；其18世纪诸君无记载。WorldStatesmen列布瓦延苏丹国自约1668年起。' + BUA_END_ZH + T_A[1] + '1596年之西班牙记载，在起始时。')
BAN_END_EN = ('Ends on 13 August 1787 (S142 D3 a; R7), with the contract by which Sultan Tahmidullah II (Sunan Nata Alam), restored with the VOC\'s help against Pangeran Amir and the Bugis, ruled his kingdom as a fief of the VOC ("peminjam tanah VOC") and ceded its dependencies to the Company, as Bone\'s fief treaty of 1860 ended Bone (S140 D3 a; WorldStatesmen: Dutch protectorate 13 August 1787, largely not effected until 1826). The VOC left Banjarmasin in 1809 and the British held the ceded districts (1812–1816); Sultan Sulaiman retook lands, but the contracts of 1817 and 1823 renewed the fief, so no real recovery is counted. Nominal end: 1860 (the sultanate abolished on 11 June 1860; resistance under Muhammad Seman to 1905). '
              if A3 else
              'Ends on 4 May 1826 (S142 D3 b), with the contract of 28 articles by which Sultan Adam gave up all foreign relations except with the Netherlands and accepted the Resident as political agent (T1; idwiki: "kedaulatan kerajaan keluar negeri hilang sama sekali"); the contract of 13 August 1787 (the kingdom as a VOC fief; WorldStatesmen: largely not effected until 1826) is read as not applied in practice. Nominal end: 1860 (the sultanate abolished on 11 June 1860). ')
BAN_END_ZH = ('止于1787年8月13日（S142 D3 a；R7）：塔赫米杜拉二世苏丹（苏南·纳塔·阿兰）得公司之助击败阿米尔亲王与武吉斯人复位后，依约以其国为荷兰东印度公司之封地（“借地于公司”）治理，并将属地割予公司，如1860年之封地约终止骨国（S140 D3 a；WorldStatesmen：1787年8月13日为荷兰保护国，至1826年多未施行）。公司于1809年撤离马辰，英国据所割诸区（1812—1816年）；苏莱曼苏丹收复部分土地，然1817与1823年之约重订封地关系，故不计真正之收复。名义终止：1860年（1860年6月11日苏丹国被废；穆罕默德·斯曼之抵抗至1905年）。'
              if A3 else
              '止于1826年5月4日（S142 D3 b）：亚当苏丹依二十八条之约放弃荷兰以外之一切对外关系，并接受驻扎官为政治代理（T1；印尼文维基：“对外主权完全丧失”）；1787年8月13日之约（以其国为公司封地；WorldStatesmen：至1826年多未施行）读作未在实践中施行。名义终止：1860年（1860年6月11日苏丹国被废）。')
d.set_span(BAN, 1, start=1526, end=BAN_E, certainty='probable', source='enwiki;idwiki;worldstatesmen_borneo;cliopatria', drop_phases=True,
    note_en='S3-G02-B9 (S142): the Malay sultanate of the Barito and Martapura rivers in South Kalimantan, the leading pepper port of southern Borneo, at its height overlord of Kotawaringin, Sukadana, Paser and Kutai. Counted from 24 September 1526, when Raden Samudra, victor in the war of succession of Negara Daha, converted to Islam as Sultan Surianshah at Banjarmasin; Negara Daha is a different, earlier kingdom (Hikayat Banjar). Tribute to Demak until c. 1548 is read as tribute. ' + BAN_END_EN + 'Cliopatria counts the Sultanate of Banjar 1526–1859 (39.2 thousand km²). ' + T_A[0] + 'the VOC\'s dealings with Banjarmasin from 1606 and its attacks of 1612 and 1633, within the first half.',
    note_zh='S3-G02-B9（S142）：南加里曼丹巴里托河与马塔普拉河之马来苏丹国，婆罗洲南部首要胡椒港，极盛时为哥打瓦林因、苏卡达纳、帕塞尔与古泰之宗主。自1526年9月24日起算：内加拉达哈继承战之胜者拉登·萨穆德拉于马辰皈依伊斯兰教为苏丹苏里安沙；内加拉达哈为另一较早之王国（《班贾尔纪》）。至约1548年对淡目之纳贡读作纳贡。' + BAN_END_ZH + 'Cliopatria计班贾尔苏丹国为1526—1859年（39.2千平方公里）。' + T_A[1] + '1606年起荷兰东印度公司与马辰之往来及其1612、1633年之攻击，在前半期。')
LAN_END_EN = ('Ends in 1823 (S142 D8 a; R7), when the Lanfang kongsi accepted Dutch authority: from Liu Taiji (1823) its heads bore the Dutch title kapitan ("kapthai" instead of "thaiko", zhwiki), the Dutch had the right to approve them, and Lanfang fought on the Dutch side against the Montrado kongsis (idwiki: a Dutch protectorate from his time). Nominal end: 1884 (the Dutch took Mandor after the death of Liu Asheng; the Mandor rebellion of 1884–1885). '
              if A8 else
              'Ends in 1884 (S142 D8 b), when the Dutch occupied Mandor after the death of Liu Asheng and put down the Mandor rebellion (1884–1885) (Yuan via the review); the Dutch right to approve its heads (kapitan from 1823) is read as investiture, the kongsi keeping its own elections, militia and revenue. ')
LAN_END_ZH = ('止于1823年（S142 D8 a；R7）：兰芳公司接受荷兰权威：自刘台二（1823年）起，其首领带荷兰所授甲必丹之衔（中文维基：由“大哥”改称“甲太”），荷兰有权批准其人选，兰芳并助荷兰对抗打劳鹿诸公司（印尼文维基：自其时起为荷兰保护国）。名义终止：1884年（刘阿生卒后荷兰占领东万律；1884—1885年东万律起事）。'
              if A8 else
              '止于1884年（S142 D8 b）：刘阿生卒后荷兰占领东万律，并平定东万律起事（1884—1885年）（袁冰凌经书评）；荷兰批准其首领之权（1823年起为甲必丹）读作册封，公司仍自行选举、自有民兵与收入。')
d.set_span(LAN, 1, start=1777, end=LAN_E, certainty='probable', source='enwiki;zhwiki;idwiki;yuan2000_review', drop_phases=True,
    note_en='S3-G02-B9 (S142): the Hakka gold-mining kongsi federation of Mandor (Dongwanlü) north-east of Pontianak, founded by Luo Fangbo, with an elected head and an assembly; the name "republic" is a later scholars\' term (zhwiki; Heidhues). Counted from 1777, when Luo Fangbo moved the Lanfang kongsi to Mandor and was elected its head (enwiki; zhwiki: Lanfang year 1 = 1777). Its alliance with the sultan of Pontianak and tribute missions to the Qing are read as alliance and tribute. ' + LAN_END_EN + ('Evidence tier B (I4 v1.24): its early history is known from the Lanfang annals of Yap Siong-yoen (translated into Dutch in 1885) and de Groot; the first contemporary records (the Dutch return to West Borneo, 1818) fall after the midpoint (1800).' if A8 else T_A[0] + 'the Dutch records of West Borneo from 1818, within the first half.'),
    note_zh='S3-G02-B9（S142）：坤甸东北东万律之客家金矿公司联邦，罗芳伯所建，有推选之首领与会议；“共和国”之称出自后世学者（中文维基；海德胡斯）。自1777年起算：罗芳伯将兰芳公司迁至东万律并被推为首领（英文维基；中文维基：兰芳元年为1777年）。其与坤甸苏丹之同盟及向清朝朝贡读作同盟与纳贡。' + LAN_END_ZH + ('证据等级B（I4 v1.24）：其早期历史见于叶湘云之《兰芳公司历代年册》（1885年译为荷兰文）与高延之记述；最早同时代记载（荷兰1818年重返西婆罗洲）在中点（1800年）之后。' if A8 else T_A[1] + '1818年起荷兰对西婆罗洲之记录，在前半期。'))
d.set_polity(LAN, evidence_tier='B' if A8 else 'A', source=W)
RAJ_START_EN = ('Counted from 1846 (S142 D6 a), when, after the British attack on Brunei (8 July 1846), Sultan Omar Ali Saifuddin II recognised Brooke\'s authority over Sarawak without tribute, an outright cession (Wright 1967: "five years later Brooke received an outright cession"). From 1841 to 1846 Brooke governed Sarawak as the sultan\'s appointee paying a yearly sum, an outsider installed by the overlord (I5 V1, as read in S134–S139). Nominal start: 1841 (Sarawak granted to James Brooke on 24 September 1841, confirmed by the sultan in July 1842). '
                if A6 else
                'Counted from 24 September 1841 (S142 D6 b), when Pengiran Muda Hashim granted Sarawak to James Brooke, confirmed by the sultan in July 1842 (WorldStatesmen; Britannica: the cession of Sarawak in 1841); Brooke governed with his own forces and revenue from the start, and the outright cession of 1846 (Wright 1967) is a phase. ')
RAJ_START_ZH = ('自1846年起算（S142 D6 a）：英国攻文莱（1846年7月8日）后，奥马尔·阿里·赛义夫丁二世苏丹承认布鲁克对砂拉越之权且免其纳贡，即完全割让（赖特1967年：“五年后布鲁克获得完全之割让”）。1841至1846年布鲁克以苏丹所任之身份治砂拉越并岁纳一款，属宗主择立之外人（I5 V1，依S134—S139之读法）。名义起始：1841年（1841年9月24日砂拉越授予詹姆斯·布鲁克，1842年7月苏丹确认）。'
                if A6 else
                '自1841年9月24日起算（S142 D6 b）：彭基兰·慕达·哈希姆将砂拉越授予詹姆斯·布鲁克，1842年7月苏丹确认（WorldStatesmen；大英百科：1841年割让砂拉越）；布鲁克自始以己之武力与收入治理，1846年之完全割让（赖特1967年）为一阶段。')
d.set_span(RAJ, 1, start=RAJ_S, end=1888, certainty='certain', source='enwiki;wright1967;worldstatesmen_brunei;britannica_brunei;cliopatria', drop_phases=True,
    note_en='S3-G02-B9 (S142): the state of the White Rajahs (Brooke) in north-western Borneo, built from Brunei\'s grants of the Sarawak river and the districts to the north. ' + RAJ_START_EN + 'Recognised as a sovereign state by the United States (1850) and by Britain (1864). Ends on 14 June 1888, when Charles Brooke secured the status of a protected state from Britain, which took over its foreign relations (T1; the agreement parallel to Brunei\'s of 1888). Nominal end: 1946 (cession to the British Crown). Cliopatria counts the Kingdom of Sarawak from 1842 (5.0 thousand km², 80.3 in 1870–1889). ' + T_A[0] + 'Brooke\'s journals and the British records of 1841–1846, at the start.',
    note_zh='S3-G02-B9（S142）：婆罗洲西北之白人拉惹（布鲁克）国家，由文莱所授砂拉越河及其以北诸区组成。' + RAJ_START_ZH + '获美国（1850年）与英国（1864年）承认为主权国家。止于1888年6月14日：查尔斯·布鲁克自英国取得受保护国地位，外交归英国（T1；与文莱1888年之约同）。名义终止：1946年（割让予英国王室）。Cliopatria计砂拉越王国自1842年起（5.0千平方公里，1870—1889年为80.3千）。' + T_A[1] + '1841—1846年布鲁克之日记与英国记录，在起始时。')
if A7:
    d.remove_polity(SWK, reason_en='S3-G02-B9 (S142) D7 a: the Sultanate of Sarawak (1599–1641) of Sultan Tengah, a prince of Brunei whom his brother Sultan Abdul Jalilul Akbar appointed to the frontier province of Sarawak to settle his rival claim to the throne (Salasilah Raja-Raja Brunei, via enwiki); no succession of its own (one ruler, after whom Brunei\'s governors returned) and no external action of its own beyond the sultan\'s marriages are recorded: an appointed office, failing I5 V1 (recorded in exclusions.csv as i5_v1).',
                    reason_zh='S3-G02-B9（S142）D7 a：登加苏丹之砂拉越苏丹国（1599—1641年）；登加为文莱王子，其兄阿卜杜勒·贾利卢尔·阿克巴苏丹任之于边地砂拉越以平息其争位（《文莱诸王世系》，据英文维基）；无己之继承（仅一君，其后文莱之总督复治），除苏丹之联姻外无己之对外行动记载：属受任之职，不合I5 V1（于exclusions.csv记录为i5_v1）。', source='enwiki')
else:
    d.set_span(SWK, 1, start=1599, end=1641, certainty='disputed', source='enwiki', drop_phases=True,
        note_en='S3-G02-B9 (S142) D7 b: the Malay sultanate of the Sarawak river (Santubong) of Sultan Tengah (Ibrahim Ali Omar Shah), a prince of Brunei whom his brother Sultan Abdul Jalilul Akbar made sultan of the frontier province in 1599 to settle his claim to the throne (Salasilah Raja-Raja Brunei, via enwiki). Kept as in Stage 2: Tengah built a fortified palace at Sungai Bedil, appointed his own datu and made his own marriage alliances with Sukadana, Sambas and Matan. Ends in 1641, when Tengah was killed at Batu Buaya and no successor was named; Brunei governed Sarawak again through four datu. ' + T_A[0] + 'the VOC\'s and Sambas\'s dealings with Sultan Tengah (c. 1600–1641), within the first half.',
        note_zh='S3-G02-B9（S142）D7 b：砂拉越河（山都望）之马来苏丹国，登加苏丹（易卜拉欣·阿里·奥马尔·沙）为文莱王子，1599年其兄阿卜杜勒·贾利卢尔·阿克巴苏丹立之为边地之苏丹以平息其争位（《文莱诸王世系》，据英文维基）。依第二阶段保留：登加于双溪贝迪尔筑设防王宫，自任达图，并与苏卡达纳、三发、马坦自行联姻。止于1641年：登加于巴都布阿亚遇刺，未立继承人；文莱复经四达图治砂拉越。' + T_A[1] + '约1600—1641年荷兰东印度公司与三发同登加苏丹之往来，在前半期。')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
for key, pid in NEW.items():
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
rp(BRU, [P(1368, 1485, 'Muhammad Shah to Sulaiman', '穆罕默德·沙至苏莱曼',
           'From the conversion of Muhammad Shah (c. 1368): the court at Kota Batu, embassies to the Ming and Abdul Majid\'s death at Nanjing (1408), the reign of Sharif Ali and Sulaiman\'s stone walls, until the accession of Bolkiah (1485).',
           '自穆罕默德·沙皈依（约1368年）起：哥打巴都之王廷，入明朝贡及阿卜杜勒·马吉德卒于南京（1408年），谢里夫·阿里在位与苏莱曼所筑石城，至博尔基亚即位（1485年）止。'),
         P(1485, 1578, 'Bolkiah to the Castilian War', '博尔基亚至卡斯蒂利亚战争',
           'From the accession of Bolkiah (1485): Brunei\'s rule over the coasts of northern Borneo, Sulu and Manila Bay, the Portuguese trade after the fall of Malacca and Pigafetta\'s visit (1521), until the Spanish attack in the Castilian War (1578).',
           '自博尔基亚即位（1485年）起：文莱统治婆罗洲北部沿岸、苏禄与马尼拉湾，马六甲陷落后之葡萄牙贸易与皮加费塔来访（1521年），至卡斯蒂利亚战争中西班牙来攻（1578年）止。'),
         P(1578, 1660, 'Castilian War to the civil war', '卡斯蒂利亚战争至内战',
           'From the Spanish occupation of the capital in the Castilian War (1578): Luzon lost to Spain, the reigns of Muhammad Hasan and Abdul Jalilul Akbar and the Sulu sultanate\'s independence, until the civil war began (1660).',
           '自卡斯蒂利亚战争中西班牙占领都城（1578年）起：吕宋失于西班牙，穆罕默德·哈桑与阿卜杜勒·贾利卢尔·阿克巴在位，苏禄苏丹国独立，至内战爆发（1660年）止。'),
         P(1660, 1673, 'Brunei civil war', '文莱内战',
           'From the murder of Sultan Muhammad Ali and the seizure of the throne by Abdul Hakkul Mubin (1660–1661): war between Abdul Hakkul Mubin and Muhyiddin, with Sulu fighting for Muhyiddin, until Muhyiddin\'s victory (1673).',
           '自穆罕默德·阿里苏丹被杀、阿卜杜勒·哈库尔·穆宾篡位（1660—1661年）起：阿卜杜勒·哈库尔·穆宾与穆希丁交战，苏禄助穆希丁，至穆希丁获胜（1673年）止。'),
         P(1673, 1740, 'Muhyiddin to Husin Kamaluddin', '穆希丁至侯赛因·卡马鲁丁',
           'From Muhyiddin\'s victory (1673): the court at Kampong Ayer, the north-east coast of Borneo granted to Sulu for its help, the Salsilah Raja-Raja Brunei written under Muhammad Alauddin, until the accession of Omar Ali Saifuddin I (1740).',
           '自穆希丁获胜（1673年）起：王廷居水村，婆罗洲东北岸授予苏禄以酬其助，穆罕默德·阿劳丁时撰《文莱诸王世系》，至奥马尔·阿里·赛义夫丁一世即位（1740年）止。'),
         P(1740, 1841, 'Omar Ali Saifuddin I to the cession of Sarawak', '奥马尔·阿里·赛义夫丁一世至割让砂拉越',
           'From the accession of Omar Ali Saifuddin I (1740): the expedition to retake Manila\'s old lands (1769), the Batu Tarsilah, a disputed succession (1804–1828) and the revolt in the Sarawak antimony districts (1836), until Sarawak was granted to James Brooke (1841).',
           '自奥马尔·阿里·赛义夫丁一世即位（1740年）起：出兵欲复马尼拉故地（1769年），立《世系碑》，继承之争（1804—1828年），砂拉越锑矿区之乱（1836年），至砂拉越授予詹姆斯·布鲁克（1841年）止。'),
         P(1841, 1888, 'From the cession of Sarawak', '自割让砂拉越起',
           'From the grant of Sarawak to James Brooke (1841): the British attack on the capital and the cession of Labuan (1846), the treaty of 1847, further losses to Sarawak and North Borneo (1877–1882), until the British protectorate (1888).',
           '自砂拉越授予詹姆斯·布鲁克（1841年）起：英国攻都城与割让纳闽（1846年），1847年之约，复失地于砂拉越与北婆罗洲（1877—1882年），至成为英国保护国（1888年）止。')], src='enwiki;britannica_brunei')
SUL_PH = [P(1450, 1578, 'Sharif ul-Hashim to the Castilian War', '谢里夫·哈希姆至卡斯蒂利亚战争',
            'From the reign of Sharif ul-Hashim (c. 1450): the sultanate and its Islamic law at Buansa on Jolo, Brunei\'s overlordship and the marriage of Bolkiah to a Sulu princess, until Spain\'s war with Brunei and Sulu (1578).',
            '自谢里夫·哈希姆在位（约1450年）起：霍洛岛布安萨之苏丹国与伊斯兰法，文莱之宗主权及博尔基亚娶苏禄公主，至西班牙与文莱、苏禄之战（1578年）止。'),
          P(1578, 1646, 'Muhammad ul-Halim to the peace of 1646', '穆罕默德·哈利姆至1646年和约',
            'From the Castilian War (1578): Sulu independent of Brunei under Muhammad ul-Halim, Spanish attacks on Jolo and Moro raids on the Visayas, Corcuera\'s capture of Jolo (1638), until the peace treaty with Spain (1646).',
            '自卡斯蒂利亚战争（1578年）起：穆罕默德·哈利姆时苏禄脱离文莱独立，西班牙攻霍洛与摩洛人袭米沙鄢，科奎拉攻取霍洛（1638年），至与西班牙订和约（1646年）止。'),
          P(1646, 1735, 'Salah ud-Din to Badar ud-Din', '萨拉赫丁至巴达尔丁',
            'From the peace with Spain (1646): Salah ud-Din Bakhtiar\'s long reign, the north-east coast of Borneo gained for helping Brunei in its civil war, Shahab ud-Din\'s war with Maguindanao, until the accession of Azim ud-Din I (1735).',
            '自与西班牙之和约（1646年）起：萨拉赫丁·巴赫蒂亚尔长期在位，因助文莱平内战而得婆罗洲东北岸，沙哈布丁与马京达瑙交战，至阿齐姆丁一世即位（1735年）止。'),
          P(1735, 1808, 'Azim ud-Din I to Sharaf ud-Din', '阿齐姆丁一世至沙拉夫丁',
            'From the accession of Azim ud-Din I (1735): his captivity in Manila (1748–1763) and restoration by the British, the treaty with the East India Company and the lease of Balambangan, Sulu\'s raids at their height, until the accession of Azim ud-Din III and Aliyud-Din (1808).',
            '自阿齐姆丁一世即位（1735年）起：其被囚于马尼拉（1748—1763年）而由英国复立，与东印度公司订约并租出巴兰班甘，苏禄袭掠极盛，至阿齐姆丁三世与阿里尤丁即位（1808年）止。'),
          P(1808, 1851, 'Aliyud-Din to the capitulation', '阿里尤丁至投降',
            'From the accession of Aliyud-Din (1808): the house of Kiram from 1823, the trade of Jolo with the Chinese and the British, the treaty of 1836 with Spain, the Spanish destruction of Balangingi (1848), '
            + ('until the fall of Jolo and the capitulation (1851).' if A1 else 'the fall of Jolo and the treaty of 1851.'),
            '自阿里尤丁即位（1808年）起：1823年起基拉姆家族，霍洛与华人及英国之贸易，1836年与西班牙之约，西班牙摧毁巴兰吉吉（1848年），'
            + ('至霍洛陷落及投降（1851年）止。' if A1 else '霍洛陷落与1851年之约。'))]
if not A1:
    SUL_PH[-1] = P(1808, 1851, 'Aliyud-Din to the treaty of 1851', '阿里尤丁至1851年之约', SUL_PH[-1]['note_en'].replace('the fall of Jolo and the treaty of 1851.', 'until the fall of Jolo and the treaty of 1851.'),
                   SUL_PH[-1]['note_zh'].replace('霍洛陷落与1851年之约。', '至霍洛陷落与1851年之约止。'))
    SUL_PH.append(P(1851, 1878, 'After the treaty of 1851', '1851年之约以后',
            'From the treaty of 1851: Sulu still trading with British and German ships and dealing with Labuan, the Spanish blockade and occupation of Jolo (1876) and the move of the court to Maimbung, the grant of North Borneo to Overbeck and Dent, until the protocol of 1878.',
            '自1851年之约起：苏禄仍与英德船只贸易并与纳闽往来，西班牙封锁并占领霍洛（1876年），王廷迁至迈姆邦，北婆罗洲授予奥弗贝克与登特，至1878年之议定书止。'))
rp(SUL, SUL_PH, src='enwiki;worldstatesmen_phl')
rp(MAG, [P(1515, 1619, 'Kabungsuwan to Buisan', '卡本苏安至布伊山',
           'From the settlement of Sharif Kabungsuwan at Malabang (c. 1515): the conversion of the Cotabato valley, rule rotating between Maguindanaon and Iranun-Maranao princes, the first Spanish contacts (1579) and Figueroa\'s defeat (1596), until the accession of Kudarat (1619).',
           '自谢里夫·卡本苏安定居马拉邦（约1515年）起：哥打巴托河谷之伊斯兰化，君位轮流于马京达瑙与伊拉农—马拉瑙诸王子之间，与西班牙初次接触（1579年），菲格罗亚败没（1596年），至库达拉特即位（1619年）止。'),
         P(1619, 1671, 'Sultan Kudarat', '库达拉特苏丹',
           'From the accession of Kudarat (1619): the union of the lower and upper valleys, the secession of Lanao, the war with Spain and Corcuera\'s capture of Lamitan (1637), the peace of 1645 and the court at Simuay, until Kudarat\'s death (1671).',
           '自库达拉特即位（1619年）起：上下游河谷之统一，拉瑙之脱离，与西班牙之战及科奎拉攻取拉米坦（1637年），1645年之和约与西穆艾之王廷，至库达拉特卒（1671年）止。'),
         P(1671, 1748, 'Kudarat\'s successors', '库达拉特之后继者',
           'From Kudarat\'s death (1671): Barahaman\'s court described by Dampier (1686), Kahar ud-Din Kuda killed by Sulu (c. 1702), Palawan ceded to Spain (1705) and succession wars between Slangan and Tamontaka, until the accession of Muhammad Khair ud-Din (1748).',
           '自库达拉特卒（1671年）起：丹皮尔所记巴拉哈曼之王廷（1686年），卡哈尔丁·库达为苏禄所杀（约1702年），巴拉望割予西班牙（1705年），斯兰甘与塔蒙塔卡之继承战，至穆罕默德·海尔丁即位（1748年）止。'),
         P(1748, 1861, 'Khair ud-Din to Makakwa', '海尔丁至马卡夸',
           'From the accession of Muhammad Khair ud-Din (1748): the sultanate narrowed to the lower valley and the coasts, Iranun raiding fleets, British and Spanish envoys, the treaty of 1845 and Buayan\'s rise, until Spain occupied Cotabato (1861).',
           '自穆罕默德·海尔丁即位（1748年）起：苏丹国缩至下游河谷与沿岸，伊拉农人之袭掠船队，英西使节，1845年之约与布瓦延之兴，至西班牙占领哥打巴托（1861年）止。')], src='enwiki;worldstatesmen_phl')
BUA_PH = [P(1596, 1648, 'Rajah Silongan and Datu Maputi', '西隆安王与拿督马普蒂',
            'From the first record of Rajah Silongan (1596): Buayan\'s confederacy with Cotabato and Tamontaka, raids on the Visayas and Luzon (1599–1603), the agreement with Spain (1605), the rise of Kudarat of Maguindanao, until the accession of Rajah Baratamay (1648).',
            '自西隆安王首见记载（1596年）起：布瓦延与哥打巴托、塔蒙塔卡之联盟，袭米沙鄢与吕宋（1599—1603年），与西班牙之协议（1605年），马京达瑙库达拉特之兴，至巴拉塔迈王即位（1648年）止。'),
          P(1648, 1875, 'Under Maguindanao\'s ascendancy', '马京达瑙优势之下',
            'Long phase: Buayan\'s 18th-century rulers and events are not recorded. From the accession of Rajah Baratamay (1648): Buayan the upriver power of the Pulangi valley in Maguindanao\'s shadow, its port at Sarangani, the Spanish occupation of Cotabato (1861) and the Talayan revolt (1864), until the accession of Datu Uto (1875).',
            '长阶段：布瓦延18世纪之君主与事件无记载。自巴拉塔迈王即位（1648年）起：布瓦延为普朗伊河谷上游之强国，居马京达瑙之下，其港在萨兰加尼，西班牙占领哥打巴托（1861年），塔拉延之乱（1864年），至拿督乌托即位（1875年）止。'),
          P(1875, 1887, 'Datu Uto', '拿督乌托',
            'From the accession of Datu Uto (1875): Buayan the leading Moro power of the Cotabato basin, allied with Sulu for firearms and raiding the Tiruray for slaves, Spanish forts among its vassal datus, '
            + ('until the capitulation of 1887.' if A2 else 'until the capitulation of 1887, read as a peace.'),
            '自拿督乌托即位（1875年）起：布瓦延为哥打巴托盆地首要之摩洛强国，与苏禄结盟以取火器，掠蒂鲁雷人为奴，西班牙于其属下诸拿督之地筑堡，'
            + ('至1887年之降约止。' if A2 else '至1887年之降约（读作和约）止。'))]
if not A2:
    BUA_PH.append(P(1887, 1905, 'Uto and Datu Ali against Spain and America', '乌托与拿督阿里抗西班牙与美国',
            'From the capitulation of 1887, read as a peace: Spanish forts at Tinungkup and Pikit, Datu Piang\'s defection (1899), Datu Ali\'s war against the Americans in the Moro Rebellion, until his death at the Malala river (1905).',
            '自1887年之降约（读作和约）起：西班牙于廷农库普与皮基特筑堡，拿督皮昂背叛（1899年），拿督阿里于摩洛起义中抗美，至其死于马拉拉河（1905年）止。'))
rp(BUA, BUA_PH, src='enwiki;worldstatesmen_phl')
BAN_PH = [P(1526, 1595, 'Surianshah to Hidayatullah I', '苏里安沙至希达亚图拉一世',
            'From the conversion of Surianshah at Banjarmasin (1526): the kingdom of the Barito and its dependants along the coasts of southern Borneo, tribute to Demak until its fall, until the accession of Mustain Billah (1595).',
            '自苏里安沙于马辰皈依（1526年）起：巴里托河之王国及其在婆罗洲南岸之属地，向淡目纳贡至其亡，至穆斯泰因·比拉即位（1595年）止。'),
          P(1595, 1663, 'Mustain Billah to Rakyatullah', '穆斯泰因·比拉至拉卡亚图拉',
            'From the accession of Mustain Billah (1595): the pepper boom, the court moved to Kayu Tangi after the Dutch attack (1612), the failed VOC attack of 1633 and the peace with the Company (1660), until the civil war began (1663).',
            '自穆斯泰因·比拉即位（1595年）起：胡椒之兴，荷兰来攻（1612年）后王廷迁至卡尤坦吉，1633年荷兰东印度公司攻击失败及与公司讲和（1660年），至内战爆发（1663年）止。'),
          P(1663, 1679, 'Civil war of Agung and Tahlilullah', '阿贡与塔赫利卢拉之内战',
            'From the seizure of Banjarmasin by Sultan Agung (1663): civil war between Agung at Banjarmasin and Tahlilullah at Batang Alai, until Tahlilullah\'s victory with Dutch support (1679).',
            '自阿贡苏丹夺取马辰（1663年）起：马辰之阿贡与巴塘阿莱之塔赫利卢拉内战，至塔赫利卢拉得荷兰之助获胜（1679年）止。'),
          P(1679, 1734, 'Tahlilullah to Hamidullah', '塔赫利卢拉至哈米杜拉',
            'From Tahlilullah\'s victory (1679): the VOC\'s growing economic hold, pepper contracts and its post at Tatas, the reigns of Tahmidullah I and Panembahan Kusuma Dilaga, until the accession of Tamjidillah I (1734).',
            '自塔赫利卢拉获胜（1679年）起：荷兰东印度公司经济控制日深，胡椒约与塔塔斯商馆，塔赫米杜拉一世与库苏马·迪拉加帕内巴汉在位，至坦吉迪拉一世即位（1734年）止。'),
          P(1734, 1787, 'Tamjidillah I and Tahmidullah II', '坦吉迪拉一世与塔赫米杜拉二世',
            'From the accession of Tamjidillah I (1734): his house recognised by the VOC (1747), lands recovered by Tamjidillah and Muhammad, Pangeran Amir\'s Bugis invasion (1757, 1785–1787), '
            + ('until the contract by which the kingdom became a VOC fief (1787).' if A3 else 'until the contract of 1787.'),
            '自坦吉迪拉一世即位（1734年）起：其家族获公司承认（1747年），坦吉迪拉与穆罕默德收复失地，阿米尔亲王率武吉斯人来攻（1757、1785—1787年），'
            + ('至依约成为公司封地（1787年）止。' if A3 else '至1787年之约止。'))]
if not A3:
    BAN_PH.append(P(1787, 1826, 'From the contract of 1787', '自1787年之约起',
            'From the contract of 1787, read as not applied: the VOC\'s withdrawal from Banjarmasin (1809), the British under Alexander Hare (1812–1816), Sultan Sulaiman\'s recovery of lands and the contracts of 1817 and 1823, until the contract with Sultan Adam (1826).',
            '自1787年之约（读作未施行）起：公司撤离马辰（1809年），亚历山大·黑尔治下之英国人（1812—1816年），苏莱曼苏丹收复土地及1817、1823年之约，至与亚当苏丹订约（1826年）止。'))
rp(BAN, BAN_PH, src='enwiki;idwiki;worldstatesmen_borneo')
LAN_PH = [P(1777, 1795, 'Luo Fangbo', '罗芳伯',
            'From Luo Fangbo\'s move of the Lanfang kongsi to Mandor and his election as head (1777): wars with the Malay and Dayak neighbours, the alliance with Pontianak and the claim of tribute to the Qing, until his death (1795).',
            '自罗芳伯将兰芳公司迁至东万律并被推为首领（1777年）起：与马来及达雅克邻邦交战，与坤甸结盟，自称朝贡于清，至其卒（1795年）止。'),
          P(1795, 1823, 'Jiang Wubo to Song Chabo', '江戊伯至宋插伯',
            'From the election of Jiang Wubo (1795): the mines and settlements round Mandor under elected heads, the Dutch return to West Borneo (1818) and the first Kongsi War (1822–1824), '
            + ('until Lanfang accepted Dutch authority under Liu Taiji (1823).' if A8 else 'until the election of Liu Taiji (1823).'),
            '自江戊伯当选（1795年）起：东万律周围之矿区与聚落由推选之首领治理，荷兰重返西婆罗洲（1818年），第一次公司战争（1822—1824年），'
            + ('至刘台二时兰芳接受荷兰权威（1823年）止。' if A8 else '至刘台二当选（1823年）止。'))]
if not A8:
    LAN_PH.append(P(1823, 1884, 'Liu Taiji to Liu Asheng', '刘台二至刘阿生',
            'From the election of Liu Taiji (1823): heads styled kapitan with Dutch approval, Lanfang spared in the second Kongsi War (1850–1854), Liu Asheng\'s long leadership, until the Dutch occupation of Mandor (1884).',
            '自刘台二当选（1823年）起：首领称甲必丹并经荷兰批准，第二次公司战争（1850—1854年）中兰芳未受攻击，刘阿生长期主政，至荷兰占领东万律（1884年）止。'))
rp(LAN, LAN_PH, src='enwiki;zhwiki;idwiki')
RAJ_PH = [P(RAJ_S, 1868, 'James Brooke', '詹姆斯·布鲁克',
            ('From the outright cession of Sarawak by Brunei (1846)' if A6 else 'From the grant of Sarawak to James Brooke (1841)')
            + ': campaigns against the Saribas and Skrang raiders, the flag of 1848, recognition by the United States (1850) and Britain (1864), the Chinese insurrection (1857) and the Rajang basin acquired (1861), until James\'s death (1868).',
            ('自文莱完全割让砂拉越（1846年）起' if A6 else '自砂拉越授予詹姆斯·布鲁克（1841年）起')
            + '：征讨沙里巴斯与斯克朗之袭掠者，1848年之旗，获美国（1850年）与英国（1864年）承认，华工起事（1857年），取得拉让河流域（1861年），至詹姆斯卒（1868年）止。'),
          P(1868, 1888, 'Charles Brooke', '查尔斯·布鲁克',
            'From the accession of Charles Brooke (1868): debts reduced and the administration rebuilt, the Baram and Limbang taken from Brunei, Chinese settlement encouraged, until the British protectorate (1888).',
            '自查尔斯·布鲁克即位（1868年）起：减债并重建行政，自文莱取得巴兰与林梦，鼓励华人移居，至成为英国受保护国（1888年）止。')]
rp(RAJ, RAJ_PH, src='enwiki;wright1967')
if not A7:
    rp(SWK, [P(1599, 1641, 'Sultan Tengah', '登加苏丹',
               'From Sultan Tengah\'s installation at Sungai Bedil (1599): a fortified palace and four datu, Tengah\'s journeys to Pahang, Sukadana, Sambas and Matan with their marriage alliances, until his death at Batu Buaya (1641).',
               '自登加苏丹于双溪贝迪尔即位（1599年）起：设防之王宫与四达图，登加出游彭亨、苏卡达纳、三发与马坦并联姻，至其死于巴都布阿亚（1641年）止。')])

# ------------------------------------------------------------------ 6. events (§4a)
B9 = [p for p in (BRU, SUL, MAG, BUA, BAN, LAN, RAJ, KUT, SAM, PON, HES) + (() if A7 else (SWK,))]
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
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B9 for p, _, _ in out):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EV = {}
# Brunei
EV['bru1371'] = ev('Brunei embassy to the Ming (1371)', '浡泥遣使于明（1371年）', 'evt.treaty', 1371, 1371, [(BRU, 'party', ''), (MING, 'party', '')],
   'After the Ming envoy Shen Zhi found the king Mahamosha (Muhammad Shah) at Brunei (1370) and persuaded him to send tribute despite his tribute to Java, a Bruneian embassy went to the Ming court with the returning envoys (1371) (enwiki "Sultanate of Brunei (1368–1888)", after the Ming shi). Named by its content.',
   '明使沈秩于1370年至浡泥见其王马合谟沙，劝其不顾向爪哇之贡而入贡，浡泥遂遣使随归使赴明廷（1371年）（英文维基“文莱苏丹国（1368—1888年）”，据《明史》）。按内容命名。', certainty='probable')
EV['castilian'] = ev('Castilian War', '卡斯蒂利亚战争', 'evt.war', 1578, 1578, [(BRU, 'affected', 'phase'), (SUL, 'party', 'phase'), (SPA, 'party', '')],
   'Governor Francisco de Sande attacked Brunei, briefly occupied its capital and installed a rival claimant (April–June 1578), and sent an expedition against Sulu; Sulu under Muhammad ul-Halim threw off Brunei\'s overlordship (enwiki "Castilian War", "List of sultans of Sulu"). The enwiki name.',
   '总督弗朗西斯科·德·桑德攻文莱，短暂占领其都城并扶立对立者（1578年4—6月），并遣兵征苏禄；苏禄在穆罕默德·哈利姆治下摆脱文莱宗主（英文维基“卡斯蒂利亚战争”“苏禄苏丹列表”）。英文维基名称。', certainty='certain')
EV['bru_civil'] = ev('Brunei civil war', '文莱内战', 'evt.civil_war', 1660, 1673, [(BRU, 'party', 'phase'), (SUL, 'party', '')],
   'Abdul Hakkul Mubin killed Sultan Muhammad Ali and took the throne (1660–1661); Muhyiddin, the late sultan\'s son-in-law, rose against him, and with Sulu\'s help defeated him (1673); Sulu was rewarded with the north-east coast of Borneo (enwiki "Brunei civil war (1660–1673)", "Sultan of Brunei"). The enwiki name.',
   '阿卜杜勒·哈库尔·穆宾杀穆罕默德·阿里苏丹而篡位（1660—1661年）；先王之婿穆希丁起兵反之，得苏禄之助败之（1673年）；苏禄以婆罗洲东北岸为酬（英文维基“文莱内战（1660—1673年）”“文莱苏丹”）。英文维基名称。', certainty='probable')
EV['bru1841'] = ev('Grant of Sarawak to James Brooke', '砂拉越授予詹姆斯·布鲁克', 'evt.treaty', 1841, 1841, [(BRU, 'party', 'phase'), (RAJ, 'party', 'start'), (UK, 'affected', '')],
   'After Brooke helped end the Malay and Bidayuh revolt in the Sarawak river districts, Pengiran Muda Hashim granted him Sarawak on 24 September 1841, and the sultan confirmed him as Raja in July 1842 (enwiki "Raj of Sarawak"; WorldStatesmen; Britannica: the cession of Sarawak in 1841). Named by its content.',
   '布鲁克助平砂拉越河流域马来人与比达友人之乱后，彭基兰·慕达·哈希姆于1841年9月24日将砂拉越授之，1842年7月苏丹确认其为拉惹（英文维基“砂拉越王国”；WorldStatesmen；大英百科：1841年割让砂拉越）。按内容命名。', start_month='9', start_day='24', src='enwiki;worldstatesmen_brunei;britannica_brunei', certainty='certain')
EV['bru1846'] = ev('British attack on Brunei (1846)', '英国攻文莱（1846年）', 'evt.invasion', 1846, 1846, [(BRU, 'affected', ''), (UK, 'party', ''), (RAJ, 'party', 'start')],
   'After Sultan Omar Ali Saifuddin II had Pengiran Muda Hashim and his family killed, Cochrane\'s ships and Brooke attacked and occupied the capital (8 July 1846); the sultan recognised Brooke\'s authority over Sarawak without tribute and ceded Labuan to Britain (enwiki "Raj of Sarawak"; WorldStatesmen; Wright 1967: an outright cession five years after 1841). Named by its content.',
   '奥马尔·阿里·赛义夫丁二世苏丹杀彭基兰·慕达·哈希姆及其家族后，科克伦之舰队与布鲁克攻占都城（1846年7月8日）；苏丹承认布鲁克对砂拉越之权且免纳贡，并割纳闽予英国（英文维基“砂拉越王国”；WorldStatesmen；赖特1967年：1841年后五年之完全割让）。按内容命名。', start_month='7', start_day='8', src='enwiki;worldstatesmen_brunei;wright1967', certainty='certain')
EV['bru1888'] = ev('British protectorate agreements of 1888', '1888年英国保护协定', 'evt.treaty', 1888, 1888, [(BRU, 'party', 'end'), (RAJ, 'party', 'end'), (UK, 'party', '')],
   'Charles Brooke secured protected-state status for Sarawak (14 June 1888) and Sultan Hashim signed the protectorate agreement for Brunei (17 September 1888), both giving Britain their foreign relations; the North Borneo Company signed the same agreement (enwiki "Raj of Sarawak", "Protectorate Agreement of Brunei (1888)"; Britannica; WorldStatesmen). Named by its content.',
   '查尔斯·布鲁克为砂拉越取得受保护国地位（1888年6月14日），哈希姆苏丹签署文莱保护协定（1888年9月17日），二者皆将外交交予英国；北婆罗洲公司亦签同约（英文维基“砂拉越王国”“1888年文莱保护协定”；大英百科；WorldStatesmen）。按内容命名。', src='enwiki;britannica_brunei;worldstatesmen_brunei', certainty='certain')
# Sulu
EV['sul1638'] = ev('Corcuera\'s capture of Jolo', '科奎拉攻取霍洛', 'evt.siege', 1638, 1638, [(SUL, 'affected', ''), (SPA, 'party', '')],
   'Governor Sebastián Hurtado de Corcuera besieged and took Jolo (1638) and left a garrison, withdrawn in 1646 after the peace (enwiki "Sultanate of Sulu"; "Spanish–Moro conflict"). Named by its content.',
   '总督塞巴斯蒂安·乌尔塔多·德·科奎拉围攻霍洛并取之（1638年），留驻守军，1646年讲和后撤回（英文维基“苏禄苏丹国”“西班牙—摩洛冲突”）。按内容命名。', certainty='probable')
EV['sul1646'] = ev('Peace between Sulu and Spain (1646)', '苏禄与西班牙之和约（1646年）', 'evt.treaty', 1646, 1646, [(SUL, 'party', 'phase'), (SPA, 'party', '')],
   'The peace of 1646 ended the Spanish occupation of Jolo and recognised Sulu\'s independence, one of the 13 treaties of Sulu with European powers from 1646 to 1878 listed by Mastura (enwiki "Sultanate of Sulu"; MindaNews review of Mastura). Named by its content.',
   '1646年之和约结束西班牙对霍洛之占领并承认苏禄独立，为马斯图拉所列1646至1878年苏禄与欧洲诸国十三约之一（英文维基“苏禄苏丹国”；MindaNews对马斯图拉之书评）。按内容命名。', src='enwiki;mindanews_mastura', certainty='probable')
EV['sul1848'] = ev('Balangingi expedition', '巴兰吉吉远征', 'evt.invasion', 1848, 1848, [(SUL, 'affected', ''), (SPA, 'party', '')],
   'Governor Narciso Clavería\'s steam-powered expedition destroyed the Balangingi Samal raiding settlements in the Sulu archipelago (1848), ending the great Moro raids (enwiki "Sultanate of Sulu"). Named by its content.',
   '总督纳西索·克拉韦里亚之蒸汽船远征摧毁苏禄群岛巴兰吉吉萨马尔人之掠奴据点（1848年），摩洛大规模袭掠遂止（英文维基“苏禄苏丹国”）。按内容命名。', certainty='certain')
EV['sul1851'] = ev('Treaty of 1851 between Sulu and Spain', '1851年苏禄与西班牙之约', 'evt.treaty', 1851, 1851, [(SUL, 'party', 'end' if A1 else 'phase'), (SPA, 'party', '')],
   'After the Spanish attack on Jolo, Sultan Pulalun signed on 30 April 1851 a treaty under which he could regain his capital only if Sulu and its dependencies became part of the Philippine Islands under Spanish sovereignty; the Spanish and Tausug texts were understood differently (enwiki "Sultanate of Sulu"; WorldStatesmen: Spanish protectorate from 1851). Named by its content.',
   '西班牙攻霍洛后，普拉伦苏丹于1851年4月30日签约：唯苏禄及其属地并入西班牙主权下之菲律宾群岛，方得收回都城；西班牙文与陶苏格文本之理解不同（英文维基“苏禄苏丹国”；WorldStatesmen：1851年起为西班牙保护国）。按内容命名。', start_month='4', start_day='30', src='enwiki;worldstatesmen_phl', certainty='certain')
if not A1:
    EV['sul1878'] = ev('Spanish protocol with Sulu (1878)', '西班牙与苏禄之议定书（1878年）', 'evt.treaty', 1878, 1878, [(SUL, 'party', 'end'), (SPA2, 'party', '')],
       'After the Spanish occupation of Jolo (21 February 1876), Sultan Jamal ul-Azam accepted Spanish sovereignty by the protocol of 22 July 1878 (WorldStatesmen: Spanish suzerainty 22 July 1878; enwiki: the formal surrender and capitulation of 1878). Named by its content.',
       '西班牙占领霍洛（1876年2月21日）后，贾马尔·阿扎姆苏丹依1878年7月22日之议定书承认西班牙主权（WorldStatesmen：1878年7月22日为西班牙宗主；英文维基：1878年正式投降）。按内容命名。', start_month='7', start_day='22', src='worldstatesmen_phl;enwiki', certainty='certain')
# Maguindanao and Buayan
EV['mag1596'] = ev('Figueroa\'s expedition to Mindanao', '菲格罗亚远征棉兰老', 'evt.invasion', 1596, 1596, [(MAG, 'party', ''), (BUA, 'party', 'start'), (SPA, 'party', '')],
   'Esteban Rodríguez de Figueroa led a Spanish expedition up the Pulangi with Maguindanao\'s help (April 1596); he was killed, and Rajah Silongan of Buayan held off the joint force and drew the Maguindanao ruler into his confederacy (enwiki "Sultanate of Buayan"). Named by its content.',
   '埃斯特万·罗德里格斯·德·菲格罗亚得马京达瑙之助率西班牙军溯普朗伊河而上（1596年4月）；其被杀，布瓦延之西隆安王击退联军，并将马京达瑙之君纳入其联盟（英文维基“布瓦延苏丹国”）。按内容命名。', start_month='4', certainty='probable')
EV['bua1605'] = ev('Buayan agreement with Spain (1605)', '布瓦延与西班牙之协议（1605年）', 'evt.treaty', 1605, 1605, [(BUA, 'party', ''), (MAG, 'party', ''), (SPA, 'party', '')],
   'A peace negotiated by Melchor Hurtado between Maguindanao, Buayan and Spain (1605); on 8 September 1605 Spain recognised Rajah Silongan as paramount ruler of Maguindanao in return for his allegiance, which did not stop his alliance with Ternate (enwiki "Sultanate of Buayan"). Named by its content.',
   '梅尔乔·乌尔塔多斡旋马京达瑙、布瓦延与西班牙之和约（1605年）；1605年9月8日西班牙承认西隆安王为马京达瑙之最高君主以换其效忠，然未阻其与德那第结盟（英文维基“布瓦延苏丹国”）。按内容命名。', start_month='9', start_day='8', certainty='probable')
EV['mag1637'] = ev('Corcuera\'s capture of Lamitan', '科奎拉攻取拉米坦', 'evt.siege', 1637, 1637, [(MAG, 'affected', ''), (SPA, 'party', '')],
   'Governor Corcuera took Kudarat\'s fortified capital at Lamitan (1637); Kudarat moved his court to Simuay and carried on the war (enwiki "Sultanate of Maguindanao", "Muhammad Kudarat"). Named by its content.',
   '总督科奎拉攻取库达拉特之设防都城拉米坦（1637年）；库达拉特迁廷西穆艾继续作战（英文维基“马京达瑙苏丹国”“穆罕默德·库达拉特”）。按内容命名。', certainty='probable')
EV['mag1645'] = ev('Peace between Kudarat and Spain (1645)', '库达拉特与西班牙之和约（1645年）', 'evt.treaty', 1645, 1645, [(MAG, 'party', ''), (SPA, 'party', '')],
   'Sultan Kudarat and the governor of Zamboanga, Francisco de Atienza Ibáñez, ratified a peace treaty (1645), after which Maguindanao reopened its harbours to trade (enwiki "Sultanate of Maguindanao"). Named by its content.',
   '库达拉特苏丹与三宝颜总督弗朗西斯科·德·阿蒂恩萨·伊巴涅斯批准和约（1645年），马京达瑙此后重开港口通商（英文维基“马京达瑙苏丹国”）。按内容命名。', certainty='probable')
EV['mag1861'] = ev('Spanish occupation of Cotabato (1861)', '西班牙占领哥打巴托（1861年）', 'evt.annexation', 1861, 1861, [(MAG, 'affected', 'end'), (BUA, 'affected', ''), (SPA, 'party', '')],
   'Sultan Muhammad Makakwa accepted Spanish sovereignty and a Spanish garrison at Cotabato (1861), closing the Pulangi mouth to Buayan\'s raiders (enwiki "Sultanate of Buayan"; the Stage 2 reading recorded in R7). Named by its content.',
   '穆罕默德·马卡夸苏丹承认西班牙主权并许其驻军哥打巴托（1861年），普朗伊河口遂对布瓦延之袭掠者关闭（英文维基“布瓦延苏丹国”；R7所载第二阶段之读法）。按内容命名。', certainty='probable')
EV['bua1864'] = ev('Talayan revolt', '塔拉延之乱', 'evt.revolt', 1864, 1864, [(BUA, 'party', ''), (SPA, 'affected', '')],
   'Sent by his father Sultan Bangon with 500 warriors to help the Spanish against the rebels of Talayan (1864), Datu Uto joined the rebels and pushed the Spanish back to Taviran, losing his left eye (enwiki "Sultanate of Buayan"). Named by its content.',
   '拿督乌托奉其父班贡苏丹之命率五百勇士助西班牙平塔拉延之乱（1864年），反投叛军，将西班牙人逐至塔维兰，失其左目（英文维基“布瓦延苏丹国”）。按内容命名。', certainty='probable')
EV['bua1887'] = ev('Buayan capitulation to Spain (1887)', '布瓦延向西班牙投降（1887年）', 'evt.treaty', 1887, 1887, [(BUA, 'party', 'end' if A2 else 'phase'), (SPA2, 'party', '')],
   'By the capitulation of 10 March 1887 Buayan became a vassal of Spain; Datu Uto regarded it as a peace treaty, and Spain built forts in Buayan\'s lands (enwiki "Sultanate of Buayan"). Named by its content.',
   '依1887年3月10日之降约，布瓦延成为西班牙之藩属；拿督乌托视之为和约，西班牙随于布瓦延之地筑堡（英文维基“布瓦延苏丹国”）。按内容命名。', start_month='3', start_day='10', certainty='probable')
if not A2:
    EV['bua1905'] = ev('Battle of the Malala River', '马拉拉河之战', 'evt.battle', 1905, 1905, [(BUA, 'affected', 'end'), (USA, 'party', '')],
       'American forces killed Datu Ali, Rajah Buayan, at the Malala river on 22 October 1905; Buayan was absorbed into the American administration (enwiki "Sultanate of Buayan"; WorldStatesmen). Named by its content.',
       '1905年10月22日美军于马拉拉河杀布瓦延王拿督阿里；布瓦延并入美国管治（英文维基“布瓦延苏丹国”；WorldStatesmen）。按内容命名。', start_month='10', start_day='22', src='enwiki;worldstatesmen_phl', certainty='certain')
# Banjar
EV['ban1612'] = ev('Dutch attack on Banjarmasin (1612)', '荷兰攻马辰（1612年）', 'evt.invasion', 1612, 1612, [(BAN, 'affected', ''), (VOC, 'party', '')],
   'A Dutch force attacked and burnt Banjarmasin (1612), and Sultan Mustain Billah moved his court inland to Kayu Tangi (Martapura) (idwiki "Kesultanan Banjar"). Named by its content.',
   '荷兰军攻焚马辰（1612年），穆斯泰因·比拉苏丹迁廷于内陆之卡尤坦吉（马塔普拉）（印尼文维基“班贾尔苏丹国”）。按内容命名。', src='idwiki', certainty='probable')
EV['ban1633'] = ev('VOC attack on Banjarmasin (1633)', '荷兰东印度公司攻马辰（1633年）', 'evt.invasion', 1633, 1633, [(BAN, 'party', ''), (VOC, 'party', '')],
   'The VOC\'s attack on Banjarmasin failed (1633), strengthening Mustain Billah; the conflict went on under Inayatullah until the peace under Rakyatullah (1660) (enwiki "Sultanate of Banjar"). Named by its content.',
   '荷兰东印度公司攻马辰失败（1633年），穆斯泰因·比拉之地位因而加强；冲突延至伊纳亚图拉时，至拉卡亚图拉时讲和（1660年）（英文维基“班贾尔苏丹国”）。按内容命名。', certainty='probable')
EV['ban_civil'] = ev('Banjar civil war (1663–1679)', '班贾尔内战（1663—1679年）', 'evt.civil_war', 1663, 1679, [(BAN, 'party', 'phase'), (VOC, 'party', '')],
   'Civil war between Sultan Agung at Banjarmasin and Tahlilullah at Batang Alai; Dutch support helped Tahlilullah to victory (1679), giving the VOC more economic authority (enwiki "Sultanate of Banjar"). Named by its content.',
   '马辰之阿贡苏丹与巴塘阿莱之塔赫利卢拉内战；荷兰之支持助塔赫利卢拉获胜（1679年），公司之经济权益因而扩大（英文维基“班贾尔苏丹国”）。按内容命名。', certainty='probable')
EV['ban1787'] = ev('Banjar contract of 1787', '1787年班贾尔之约', 'evt.treaty', 1787, 1787, [(BAN, 'party', 'end' if A3 else 'phase'), (VOC, 'party', '')],
   'After the VOC helped Sunan Nata Alam (Tahmidullah II) defeat Pangeran Amir and his Bugis (Amir exiled to Ceylon, 1787), the contract of 13 August 1787 made the rulers of Banjar govern as holders of the VOC\'s land and ceded the former dependencies to the Company (idwiki "Kesultanan Banjar"; WorldStatesmen: Dutch protectorate 13 August 1787, largely not effected until 1826). Named by its content.',
   '公司助苏南·纳塔·阿兰（塔赫米杜拉二世）击败阿米尔亲王及其武吉斯人（阿米尔于1787年流放锡兰）后，1787年8月13日之约使班贾尔君主以公司借地者之身份治国，并将昔日属地割予公司（印尼文维基“班贾尔苏丹国”；WorldStatesmen：1787年8月13日为荷兰保护国，至1826年多未施行）。按内容命名。', start_month='8', start_day='13', src='idwiki;worldstatesmen_borneo', certainty='probable')
if not A3:
    EV['ban1826'] = ev('Banjar contract of 1826', '1826年班贾尔之约', 'evt.treaty', 1826, 1826, [(BAN, 'party', 'end'), (NL, 'party', '')],
       'By the contract of 28 articles signed at Banjarmasin on 4 May 1826, Sultan Adam gave up all relations except with the Netherlands and accepted the Resident as political agent (idwiki "Kesultanan Banjar"; WorldStatesmen). Named by its content.',
       '依1826年5月4日于马辰所签二十八条之约，亚当苏丹放弃荷兰以外之一切往来，并接受驻扎官为政治代理（印尼文维基“班贾尔苏丹国”；WorldStatesmen）。按内容命名。', start_month='5', start_day='4', src='idwiki;worldstatesmen_borneo', certainty='certain')
# Kutai
EV['kut1575'] = ev('Conversion of Kutai to Islam', '古泰皈依伊斯兰教', 'evt.conversion', 1575, 1575, [(KUT, 'party', '')],
   'Under Aji Raja Mahkota Mulia Alam the court of Kutai Kartanegara accepted Islam, preached by Tuan Tunggang Parangan (enwiki "Sultanate of Kutai": 1575; idwiki places it in the 17th century). Named by its content.',
   '阿吉·拉惹·马科塔·穆利亚·阿兰时，古泰卡塔内加拉宫廷接受端·通岗·帕兰甘所传之伊斯兰教（英文维基“古泰苏丹国”：1575年；印尼文维基定于17世纪）。按内容命名。', start_precision='circa', src='enwiki;idwiki', certainty='disputed')
EV['kut1635'] = ev('Kutai conquest of Martapura', '古泰征服马塔普拉', 'evt.invasion', 1635, 1635, [(KUT, 'party', 'phase')],
   'Aji Pangeran Sinum Panji Mendapa of Kutai Kartanegara defeated the old Hindu kingdom of Kutai Martapura at Muara Kaman and annexed it, naming his realm Kutai Kartanegara ing Martapura (enwiki "Sultanate of Kutai", "Kutai"; idwiki). Named by its content.',
   '古泰卡塔内加拉之阿吉·辛努姆·潘吉·门达帕亲王击败穆阿拉卡曼之印度教古泰马塔普拉古国并兼并之，名其国为古泰卡塔内加拉·英·马塔普拉（英文维基“古泰苏丹国”“古泰”；印尼文维基）。按内容命名。', src='enwiki;idwiki', certainty='probable')
EV['kut1844'] = ev('Dutch expedition to Kutai (1844)', '荷兰远征古泰（1844年）', 'evt.invasion', 1844, 1844, [(KUT, 'affected', 'end'), (NL, 'party', '')],
   'After Kutai repulsed James Erskine Murray\'s ships at Tenggarong (February 1844), a Dutch squadron under t\'Hooft burnt Tenggarong (April 1844); on 11 October 1844 Sultan Salehuddin I signed a treaty acknowledging the government of the Netherlands Indies and obeying its Resident at Banjarmasin (idwiki; Lentera, UINSI). Named by its content.',
   '古泰于登加龙击退詹姆斯·厄斯金·默里之船（1844年2月）后，特霍夫特所率荷兰舰队焚登加龙（1844年4月）；1844年10月11日萨利胡丁一世苏丹签约，承认荷属东印度政府并服从驻马辰之驻扎官（印尼文维基；三马林达国立伊斯兰大学《灯笼》）。按内容命名。', src='idwiki;lentera_kutai', certainty='certain')
# West Borneo
EV['hes1776'] = ev('Formation of the Heshun Confederation', '和顺总厅之成立', 'evt.unification', 1776, 1776, [(HES, 'party', 'start'), (SAM, 'affected', 'phase')],
   'Fourteen mining kongsis round Montrado in Sambas territory, led by Santiaogou and Dagang (Thaikong), united in the Heshun federation with an assembly hall (1776) (enwiki "Kongsi republics", "Santiaogou Republic"; Yuan via the review). Named by its content.',
   '三发境内打劳鹿周围十四矿业公司在三条沟与大港领导下合组和顺联邦，设总厅（1776年）（英文维基“公司共和国”“三条沟公司”；袁冰凌经书评）。按内容命名。', src='enwiki;yuan2000_review', certainty='certain')
EV['hes1808'] = ev('Dagang\'s destruction of Xin Bafen', '大港灭新八分', 'evt.civil_war', 1807, 1808, [(HES, 'party', 'phase')],
   'In quarrels within the Heshun federation the Dagang kongsi, with Santiaogou and Kengwei, drove out the Jielian kongsi (1807) and destroyed Xin Bafen (1808), leaving seven kongsis with Dagang and Santiaogou holding the power (enwiki "Santiaogou Republic", "Kengwei Republic"). Named by its content.',
   '和顺联邦内讧中，大港公司联合三条沟与坑尾逐结连公司（1807年），灭新八分（1808年），所余七公司由大港与三条沟掌权（英文维基“三条沟公司”“坑尾公司”）。按内容命名。', certainty='probable')
EV['sam1813'] = ev('British expeditions against Sambas', '英国远征三发', 'evt.invasion', 1812, 1813, [(SAM, 'affected', ''), (UK, 'party', '')],
   'After Sambas\'s fleet had taken British ships (1805–1811), Raffles sent two expeditions against Sambas: the first failed (1812), the second took Sambas (1813) (enwiki "Sultanate of Sambas"; idwiki; WorldStatesmen: British protectorate 1813). Named by its content.',
   '三发舰队劫英国船只（1805—1811年）后，莱佛士两度遣兵远征三发：首次失败（1812年），第二次攻取三发（1813年）（英文维基“三发苏丹国”；印尼文维基；WorldStatesmen：1813年为英国保护国）。按内容命名。', src='enwiki;idwiki;worldstatesmen_borneo', certainty='certain')
EV['sam1818'] = ev('Sambas contract with the Dutch (1818)', '三发与荷兰之约（1818年）', 'evt.treaty', 1818, 1818, [(SAM, 'party', 'end' if A5 else 'phase'), (NL, 'party', '')],
   'On their return to West Borneo at the invitation of the sultans, the Dutch made a contract with Sambas (1818) and set up a post there; the magistrate G. Muller told the kongsis they were now Dutch subjects (WorldStatesmen: Dutch protectorate from 1818; enwiki: the Dutch took control in 1819; Heidhues via enwiki). Named by its content.',
   '荷兰应诸苏丹之邀重返西婆罗洲，与三发订约（1818年）并设站；长官G. 穆勒告诸公司已为荷兰臣民（WorldStatesmen：1818年起为荷兰保护国；英文维基：荷兰于1819年取得控制）。按内容命名。', src='worldstatesmen_borneo;enwiki', certainty='probable')
if not A5:
    EV['sam1855'] = ev('Deposition of Abu Bakar Tajuddin II', '阿布·巴卡尔·塔朱丁二世被废', 'evt.succession', 1855, 1855, [(SAM, 'affected', 'end'), (NL, 'party', '')],
       'With Dutch backing his cousin Raden Tokok (Umar Kamaluddin) took the throne, and the Dutch exiled Sultan Abu Bakar Tajuddin II to Java (1855; WorldStatesmen: Umar Kamaluddin from 23 September 1854) (idwiki "Kesultanan Sambas"). Named by its content.',
       '其堂弟拉登·托科（乌马尔·卡马鲁丁）得荷兰支持即位，荷兰将阿布·巴卡尔·塔朱丁二世苏丹流放爪哇（1855年；WorldStatesmen：乌马尔·卡马鲁丁自1854年9月23日）（印尼文维基“三发苏丹国”）。按内容命名。', src='idwiki;worldstatesmen_borneo', certainty='probable')
EV['pon1779'] = ev('Pontianak contract with the VOC (1779)', '坤甸与荷兰东印度公司之约（1779年）', 'evt.treaty', 1779, 1779, [(PON, 'party', 'end'), (VOC, 'party', '')],
   'On 5 July 1779 the VOC, holding the land by Banten\'s cession, made an agreement with Syarif Abdurrahman: it recognised him as sultan, took Tanah Seribu opposite the palace for its post and seated the Resident of West Borneo at Pontianak (enwiki "Pontianak Sultanate"; WorldStatesmen). Named by its content.',
   '1779年7月5日荷兰东印度公司以万丹之割让据其地，与谢里夫·阿卜杜勒拉赫曼订约：承认其为苏丹，取王宫对岸之坦纳塞里布设站，并以西婆罗洲驻扎官驻坤甸（英文维基“坤甸苏丹国”；WorldStatesmen）。按内容命名。', start_month='7', start_day='5', src='enwiki;worldstatesmen_borneo', certainty='certain')
EV['kongsi1'] = ev('Expedition to the West Coast of Borneo', '西婆罗洲远征', 'evt.war', 1822, 1824, [(HES, 'party', ''), (NL, 'party', ''), (SAM, 'party', '')],
   'The first Kongsi War: a Dutch force with Santiaogou and the sultan of Sambas marched on Larah (1822), General de Stuers\'s expedition took a Dagang stronghold and Montrado (1823), and Dagang burnt Dutch and Santiaogou posts (1824) (enwiki "Santiaogou Republic", "Expedition to the West Coast of Borneo"). The enwiki name.',
   '第一次公司战争：荷兰军偕三条沟与三发苏丹进军拉腊（1822年），德斯蒂尔斯将军之远征攻取大港据点与打劳鹿（1823年），大港焚毁荷兰与三条沟之据点（1824年）（英文维基“三条沟公司”“西婆罗洲远征”）。英文维基名称。', certainty='probable')
EV['kongsi1823'] = ev('Tobias\'s settlement with the kongsis (1823)', '托比亚斯与诸公司之约（1823年）', 'evt.treaty', 1823, 1823, [(HES, 'affected', 'phase'), (LAN, 'party', 'end' if A8 else 'phase'), (NL, 'party', '')],
   'After the Dutch occupied Montrado, the commissioner J. H. Tobias made the kongsis recognise the Dutch administration (1823), with demands to dissolve the Heshun assembly; the seals of Kengwei, Lintian and Santiaogou were on it, and from this year the heads of Lanfang bore the Dutch title kapitan (enwiki "Kengwei Republic", "Santiaogou Republic"; zhwiki "兰芳共和国"; idwiki "Republik Lanfang"). Named by its content.',
   '荷兰占领打劳鹿后，专员J. H. 托比亚斯令诸公司承认荷兰管治（1823年），并要求解散和顺总厅；坑尾、林田与三条沟之印在其上，兰芳首领自是年起带荷兰所授甲必丹之衔（英文维基“坑尾公司”“三条沟公司”；中文维基“兰芳共和国”；印尼文维基“兰芳共和国”）。按内容命名。', src='enwiki;zhwiki;idwiki', certainty='probable')
EV['kongsi2'] = ev('Expedition against the Chinese in Montrado', '打劳鹿华人远征', 'evt.war', 1850, 1854, [(HES, 'party', 'end'), (NL, 'party', ''), (SAM, 'party', '')],
   'The second Kongsi War: Dagang took the Santiaogou towns of Sepang, Seminis and Pamangkat (1850) and fought the Dutch; Andresen\'s expedition of 2,200 men took Singkawang and Montrado (May–July 1854), and the kongsi council was declared disbanded (enwiki "Santiaogou Republic", "Expedition against the Chinese in Montrado"; Yuan via the review: the decisive battle at Montrado, 1853–1854). The enwiki name.',
   '第二次公司战争：大港攻取三条沟之昔邦、西宜宜与邦戛（1850年）并与荷兰交战；安德烈森率二千二百人远征，攻取山口洋与打劳鹿（1854年5—7月），宣布解散公司总厅（英文维基“三条沟公司”“打劳鹿华人远征”；袁冰凌经书评：决定性之打劳鹿之战，1853—1854年）。英文维基名称。', src='enwiki;yuan2000_review', certainty='certain')
if not A8:
    EV['lan1884'] = ev('Mandor rebellion', '东万律起事', 'evt.revolt', 1884, 1885, [(LAN, 'affected', 'end'), (NL, 'party', '')],
       'After Liu Asheng\'s death the Dutch moved to take over Mandor; the Chinese of Mandor, helped by Dayaks, rose on 23 October 1884 and fought Dutch patrols into 1885 (enwiki "Mandor rebellion"; Yuan via the review). The enwiki name.',
       '刘阿生卒后荷兰欲接管东万律；东万律华人得达雅克人之助于1884年10月23日起事，与荷兰巡逻队战至1885年（英文维基“东万律起事”；袁冰凌经书评）。英文维基名称。', start_month='10', start_day='23', src='enwiki;yuan2000_review', certainty='certain')
EV['raj1857'] = ev('Chinese insurrection in Sarawak (1857)', '砂拉越华工起事（1857年）', 'evt.revolt', 1857, 1857, [(RAJ, 'affected', ''), (UK, 'affected', '')],
   'The gold-mining kongsi of Bau under Liu Shan Bang attacked Kuching and nearly killed Brooke (1857) before being crushed with Malay and Iban forces (enwiki "Raj of Sarawak", "Santiaogou Republic"). Named by its content.',
   '刘善邦所率石隆门金矿公司攻古晋，几杀布鲁克（1857年），后为马来人与伊班人之军所平（英文维基“砂拉越王国”“三条沟公司”）。按内容命名。', certainty='certain')
if not A7:
    EV['swk1641'] = ev('Death of Sultan Tengah', '登加苏丹之死', 'evt.assassination', 1641, 1641, [(SWK, 'affected', 'end')],
       'On his way back to Sarawak Sultan Tengah was stabbed by one of his followers at Batu Buaya near Santubong and died (1641); no new sultan was appointed, and Brunei governed Sarawak through four datu (enwiki "Sultanate of Sarawak"). Named by its content.',
       '登加苏丹归砂拉越途中于山都望附近之巴都布阿亚遭随从刺杀身亡（1641年）；未立新苏丹，文莱经四达图治砂拉越（英文维基“砂拉越苏丹国”）。按内容命名。', certainty='probable')

# ------------------------------------------------------------------ 6a. relations
def rel(a, b, t, **kw):
    if a and b and any(int(x['start']) <= kw.get('start', 0) <= int(x['end'] or 9999) for x in d.spans(a)):
        d.add_relation(a, b, t, **kw)
rel(SUL, BRU, 'vassal_of', start=1450, end=1578, certainty='disputed', source='worldstatesmen_phl;enwiki', note_en='Brunei\'s suzerainty over Sulu, c. 1405–1578 (WorldStatesmen); dynastic ties (Bolkiah\'s Sulu queen) and tribute, Sulu keeping its own sultans; independence under Muhammad ul-Halim in the Castilian War (enwiki)', note_zh='文莱对苏禄之宗主权，约1405—1578年（WorldStatesmen）；王室联姻（博尔基亚之苏禄王后）与纳贡，苏禄自有苏丹；卡斯蒂利亚战争中穆罕默德·哈利姆时独立（英文维基）')
rel(BUA, MAG, 'vassal_of', start=1648, end=1671, certainty='disputed', source=W, note_en='Under Kudarat, Buayan became a de facto subject state of Maguindanao, keeping its own rajahs (enwiki "Sultanate of Maguindanao", "Sultanate of Buayan")', note_zh='库达拉特时布瓦延实为马京达瑙之附属国，仍有己之王（英文维基“马京达瑙苏丹国”“布瓦延苏丹国”）')
rel(RAJ, BRU, 'split_from', start=RAJ_S, certainty='certain', source='enwiki;wright1967', note_en='Formed from Brunei\'s grants of the Sarawak river (1841) and the districts to the north (1853–1890)', note_zh='由文莱所授砂拉越河（1841年）及其以北诸区（1853—1890年）组成')

# ------------------------------------------------------------------ 7. RULERS (enwiki and idwiki lists, WorldStatesmen; about 45 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def X_(rid, why):
    d.delete_ruler(rid, reason=why, source=W)
def add(pid, en, zh, s='', e='', title='title.sultan', role='monarch', sp='', ep='', cert='probable', alt_en='', alt_zh='', nen='', nzh='', src=W):
    """Add a ruler row inside the polity's spans: clipped to the span it overlaps, skipped when it lies outside."""
    s_i = int(s) if s != '' else None
    e_i = int(e) if e != '' else None
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    hit = [(a, b) for a, b in spans_ if (s_i if s_i is not None else e_i) <= b and (e_i if e_i is not None else s_i) >= a]
    if not hit:
        return None
    a, b = hit[0]
    if e_i is not None and e_i > b:
        nen = (nen + '; ' if nen else '') + f'reigned to {e}; clipped to the span ({b})'
        nzh = (nzh + '；' if nzh else '') + f'在位至{e}年；截至时段终点（{b}年）'
        e, ep = b, ''
    if s_i is not None and s_i < a:
        nen = (nen + '; ' if nen else '') + f'from {s}; clipped to the span ({a})'
        nzh = (nzh + '；' if nzh else '') + f'自{s}年；截自时段起点（{a}年）'
        s, sp = a, ''
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
def clip(pid, rid, s, e, sp='', ep='', **f):
    """Set a legacy row to its checked dates, clipped to the polity's span (deleted when wholly outside)."""
    a, b = min(int(x['start']) for x in d.spans(pid)), max(int(x['end']) for x in d.spans(pid))
    if (e != '' and int(e) < a) or (s != '' and int(s) > b):
        X_(rid, f'outside the span ({a}–{b}) after S142')
        return
    nen, nzh = f.pop('note_en', ''), f.pop('note_zh', '')
    if e != '' and int(e) > b:
        nen += f'; reigned to {e}; clipped to the span ({b})'; nzh += f'；在位至{e}年；截至时段终点（{b}年）'; e, ep = b, ''
    if s != '' and int(s) < a:
        nen += f'; from {s}; clipped to the span ({a})'; nzh += f'；自{s}年；截自时段起点（{a}年）'; s, sp = a, ''
    R(rid, start=str(s), end=str(e), start_precision=sp, end_precision=ep, note_en=nen, note_zh=nzh, **f)

# --- Brunei (enwiki "Sultan of Brunei", list of sultans)
BL = ('enwiki "Sultan of Brunei" (list of sultans)', '英文维基“文莱苏丹”（苏丹列表）')
R('R013527', start_precision='circa', certainty='probable', alt_name_en='Awang Alak Betatar', alt_name_zh='阿旺·阿拉克·贝塔塔尔', note_en=BL[0] + ': 1363/1368–1402; the "Mahamosha" of the Ming envoys (1370)', note_zh=BL[1] + '：1363/1368—1402年；明使所见之“马合谟沙”（1370年）')
R('R013528', certainty='probable', alt_name_en='Maharaja Karna', alt_name_zh='麻那惹加那', note_en=BL[0] + ': 1402–1408; died at Nanjing on his visit to the Ming court (1408)', note_zh=BL[1] + '：1402—1408年；赴明廷时卒于南京（1408年）')
R('R013529', certainty='probable', alt_name_en='Awang Pateh Berbai', alt_name_zh='阿旺·帕特·贝尔拜', note_en=BL[0] + ': 1408–1425; uncle of the boy king Hsia-wang, whom the Ming emperor had invested', note_zh=BL[1] + '：1408—1425年；明帝所封幼主遐旺之叔')
R('R013530', certainty='probable', note_en=BL[0] + ': 1425–1432; an Arab sharif married into the royal house', note_zh=BL[1] + '：1425—1432年；入赘王室之阿拉伯谢里夫')
R('R013531', certainty='probable', note_en=BL[0] + ': 1432–1485', note_zh=BL[1] + '：1432—1485年')
R('R013532', certainty='probable', alt_name_en='Nakhoda Ragam', alt_name_zh='那霍达·拉甘', note_en=BL[0] + ': 1485–1524', note_zh=BL[1] + '：1485—1524年')
R('R013533', certainty='probable', note_en=BL[0] + ': 1524–1530', note_zh=BL[1] + '：1524—1530年')
R('R013534', start='1530', certainty='probable', note_en=BL[0] + ': 1530–1581 (legacy 1533); the Castilian War (1578)', note_zh=BL[1] + '：1530—1581年（旧作1533年）；卡斯蒂利亚战争（1578年）')
R('R013535', end='1582', certainty='probable', note_en=BL[0] + ': 1581–1582', note_zh=BL[1] + '：1581—1582年')
R('R013536', name_en='Muhammad Hasan', name_zh='穆罕默德·哈桑', start='1582', end='1598', certainty='probable', note_en=BL[0] + ': 1582–1598 (the legacy row gave him 1598–1659, the reign of his son)', note_zh=BL[1] + '：1582—1598年（旧行误作其子之1598—1659年）')
add(BRU, 'Abdul Jalilul Akbar', '阿卜杜勒·贾利卢尔·阿克巴', 1598, 1659, nen=BL[0] + ': 1598–1659', nzh=BL[1] + '：1598—1659年')
R('R013537', certainty='probable', note_en=BL[0] + ': 1659–1660; overthrew his elder brother', note_zh=BL[1] + '：1659—1660年；推翻其兄')
add(BRU, 'Muhammad Ali', '穆罕默德·阿里', 1660, 1661, nen=BL[0] + ': 1660–1661; killed by Abdul Hakkul Mubin, which began the civil war', nzh=BL[1] + '：1660—1661年；为阿卜杜勒·哈库尔·穆宾所杀，内战由此起')
R('R013538', start='1661', certainty='probable', note_en=BL[0] + ': 1661–1673 (legacy 1660); defeated by Muhyiddin in the civil war', note_zh=BL[1] + '：1661—1673年（旧作1660年）；内战中为穆希丁所败')
R('R013539', certainty='probable', note_en=BL[0] + ': 1673–1690; ruled from Kampong Ayer after the civil war', note_zh=BL[1] + '：1673—1690年；内战后居水村')
R('R013540', certainty='probable', note_en=BL[0] + ': 1690–1710', note_zh=BL[1] + '：1690—1710年')
R('R013541', name_en='Husin Kamaluddin', name_zh='侯赛因·卡马鲁丁', certainty='probable', note_en=BL[0] + ': 1710–1730 (first reign)', note_zh=BL[1] + '：1710—1730年（首次在位）')
R('R013542', certainty='probable', note_en=BL[0] + ': 1730–1737; had the Salsilah Raja-Raja Berunai written', note_zh=BL[1] + '：1730—1737年；令撰《文莱诸王世系》')
R('R013543', name_en='Husin Kamaluddin', name_zh='侯赛因·卡马鲁丁', certainty='probable', note_en=BL[0] + ': 1737–1740 (second reign)', note_zh=BL[1] + '：1737—1740年（再次在位）')
R('R013544', end='1778', certainty='probable', note_en=BL[0] + ': 1740–1778 (the legacy row gave 1795); sent forces to reclaim Manila\'s old lands (1769)', note_zh=BL[1] + '：1740—1778年（旧行作1795年）；出兵欲复马尼拉故地（1769年）')
R('R013545', start='1778', end='1804', certainty='probable', note_en=BL[0] + ': 1778–1804 (first reign); had the Batu Tarsilah inscribed', note_zh=BL[1] + '：1778—1804年（首次在位）；令刻《世系碑》')
R('R013546', certainty='probable', note_en=BL[0] + ': 1804', note_zh=BL[1] + '：1804年')
add(BRU, 'Muhammad Tajuddin', '穆罕默德·塔朱丁', 1804, 1807, nen=BL[0] + ': 1804–1807 (second reign)', nzh=BL[1] + '：1804—1807年（再次在位）')
R('R013547', certainty='probable', note_en=BL[0] + ': 1807–1826', note_zh=BL[1] + '：1807—1826年')
R('R013548', certainty='disputed', note_en=BL[0] + ': 1826–1828; a self-proclaimed sultan, son of Kanzul Alam', note_zh=BL[1] + '：1826—1828年；自立之苏丹，坎祖尔·阿拉姆之子')
R('R013549', certainty='probable', note_en=BL[0] + ': 1828–1852; his uncle Pengiran Muda Hashim was Bendahara', note_zh=BL[1] + '：1828—1852年；其叔彭基兰·慕达·哈希姆为宰相')
R('R013550', certainty='probable', note_en=BL[0] + ': 1852–1885', note_zh=BL[1] + '：1852—1885年')
clip(BRU, 'R013551', '1885', '1906', certainty='probable', note_en=BL[0] + ': 1885–1906; signed the protectorate agreement (1888)', note_zh=BL[1] + '：1885—1906年；签保护协定（1888年）')

# --- Sulu (enwiki "List of sultans of Sulu"; WorldStatesmen)
SL = ('enwiki "List of sultans of Sulu"', '英文维基“苏禄苏丹列表”')
R('R014397', start='1450', end='1480', start_precision='circa', end_precision='circa', certainty='disputed', alt_name_en='Abu Bakr', alt_name_zh='阿布·伯克尔', note_en=SL[0] + ': c. 1450 – c. 1480; son-in-law and heir of the Buansa chief Raja Baguinda (legacy 1457–1480)', note_zh=SL[1] + '：约1450—约1480年；布安萨首领拉惹·巴金达之婿与继承人（旧作1457—1480年）')
R('R014398', start_precision='circa', end_precision='circa', certainty='disputed', note_en=SL[0] + ': c. 1480 – c. 1505', note_zh=SL[1] + '：约1480—约1505年')
X_('R014399', 'Alaud-Din, son of Sharif ul-Hashim, "did not become sultan" (enwiki "List of sultans of Sulu")')
R('R014400', start='1505', end='1527', start_precision='circa', end_precision='circa', certainty='disputed', alt_name_en='Diraja', alt_name_zh='迪拉惹', note_en=SL[0] + ': c. 1505 – c. 1527', note_zh=SL[1] + '：约1505—约1527年')
R('R014401', start_precision='circa', end_precision='circa', certainty='disputed', alt_name_en='Upo', alt_name_zh='乌坡', note_en=SL[0] + ': c. 1527 – c. 1548', note_zh=SL[1] + '：约1527—约1548年')
R('R014402', start_precision='circa', end_precision='circa', certainty='disputed', note_en=SL[0] + ': c. 1548 – c. 1568', note_zh=SL[1] + '：约1548—约1568年')
R('R014403', start='1568', start_precision='circa', end_precision='circa', certainty='probable', alt_name_en='Pangiran Buddiman', alt_name_zh='彭基兰·布迪曼', note_en=SL[0] + ': c. 1568 – c. 1596; fought Spain in the Castilian War and declared Sulu\'s independence from Brunei', note_zh=SL[1] + '：约1568—约1596年；于卡斯蒂利亚战争中抗西班牙并宣布苏禄脱离文莱独立')
R('R014404', start_precision='circa', end_precision='circa', certainty='probable', note_en=SL[0] + ': c. 1596 – c. 1608; killed in battle with his cousin, the ruler of Basilan', note_zh=SL[1] + '：约1596—约1608年；与其堂兄巴西兰之君交战阵亡')
R('R014405', name_en='Muwallil Wasit I', name_zh='穆瓦利尔·瓦西特一世', start='1610', end='1650', start_precision='circa', end_precision='circa', certainty='probable', alt_name_en='Rajah Bongsu', alt_name_zh='拉惹·邦苏', note_en=SL[0] + ': c. 1610 – c. 1650', note_zh=SL[1] + '：约1610—约1650年')
R('R014406', role='rival_claimant', start='1645', end='1648', start_precision='circa', end_precision='circa', certainty='disputed', note_en=SL[0] + ': c. 1645 – c. 1648, within his father\'s reign; possibly Pangiran Sarikula', note_zh=SL[1] + '：约1645—约1648年，在其父在位期间；或即彭基兰·萨里库拉')
R('R014407', name_en='Salah ud-Din Bakhtiar', name_zh='萨拉赫丁·巴赫蒂亚尔', start='1650', end='1680', start_precision='circa', end_precision='circa', certainty='probable', note_en=SL[0] + ': c. 1650 – c. 1680; Ali Shah, Nur ul-Azam and Al Haqunu followed him briefly before Shahab ud-Din', note_zh=SL[1] + '：约1650—约1680年；其后阿里·沙、努尔·阿扎姆与哈古努短暂在位，然后沙哈布丁')
add(SUL, 'Nur ul-Azam', '努尔·阿扎姆', 1680, 1685, title='title.sultana', sp='circa', ep='circa', cert='disputed', nen=SL[0] + ': sister of Salah ud-Din, sultana for four or five years between him and Shahab ud-Din (c. 1680–1685)', nzh=SL[1] + '：萨拉赫丁之妹，在其与沙哈布丁之间为女苏丹四五年（约1680—1685年）')
R('R014408', start='1685', end='1710', start_precision='circa', end_precision='circa', certainty='probable', src='enwiki;worldstatesmen_phl', note_en=SL[0] + ': c. 1685 – c. 1710 (WorldStatesmen); killed Sultan Kahar ud-Din Kuda of Maguindanao', note_zh=SL[1] + '：约1685—约1710年（WorldStatesmen）；杀马京达瑙之卡哈尔丁·库达苏丹')
R('R014409', end='1718', start_precision='circa', end_precision='circa', certainty='probable', alt_name_en='Juhan Pahalawan', alt_name_zh='朱汉·帕哈拉万', note_en=SL[0] + ': c. 1710 – c. 1718; abdicated in favour of his brother', note_zh=SL[1] + '：约1710—约1718年；让位于其弟')
R('R014410', start='1718', start_precision='circa', certainty='probable', note_en=SL[0] + ': c. 1718 – 1732', note_zh=SL[1] + '：约1718—1732年')
add(SUL, 'Nasar ud-Din', '纳萨尔丁', 1732, 1735, alt_en='Dipatuan', alt_zh='迪帕图安', nen=SL[0] + ': 1732–1735', nzh=SL[1] + '：1732—1735年')
R('R014411', name_en='Azim ud-Din I', name_zh='阿齐姆丁一世', start='1735', end='1748', certainty='probable', note_en=SL[0] + ': 1735–1748 (first reign); taken captive to Manila (legacy name Alimud-Din I)', note_zh=SL[1] + '：1735—1748年（首次在位）；被俘至马尼拉（旧名阿里穆丁一世）')
R('R014412', name_en='Bantilan Muizz ud-Din', name_zh='班蒂兰·穆伊兹丁', certainty='probable', note_en=SL[0] + ': 1748–1763', note_zh=SL[1] + '：1748—1763年')
R('R014413', name_en='Azim ud-Din II', name_zh='阿齐姆丁二世', certainty='probable', note_en=SL[0] + ': 1763 – June 1764 (first reign)', note_zh=SL[1] + '：1763—1764年6月（首次在位）')
add(SUL, 'Azim ud-Din I', '阿齐姆丁一世', 1764, 1774, nen=SL[0] + ': June 1764 – 1774 (second reign), restored by the British occupiers of Manila', nzh=SL[1] + '：1764年6月—1774年（再次在位），由占领马尼拉之英国人复立')
R('R014414', name_en='Muhammad Israil', name_zh='穆罕默德·伊斯拉伊尔', end='1778', certainty='probable', note_en=SL[0] + ': 1774–1778; educated in Manila', note_zh=SL[1] + '：1774—1778年；受教育于马尼拉')
R('R014415', name_en='Azim ud-Din II', name_zh='阿齐姆丁二世', start='1778', end='1791', certainty='probable', note_en=SL[0] + ': 1778–1791 (second reign; the legacy row "Alimud-Din III 1774–1789")', note_zh=SL[1] + '：1778—1791年（再次在位；旧行作“阿里穆丁三世1774—1789年”）')
R('R014416', name_en='Sharaf ud-Din', name_zh='沙拉夫丁', start='1791', certainty='probable', note_en=SL[0] + ': 1791–1808', note_zh=SL[1] + '：1791—1808年')
add(SUL, 'Azim ud-Din III', '阿齐姆丁三世', 1808, 1808, nen=SL[0] + ': 1808, forty days', nzh=SL[1] + '：1808年，四十日')
R('R014417', name_en='Aliyud-Din', name_zh='阿里尤丁', end='1821', certainty='probable', note_en=SL[0] + ': 1808–1821 (legacy name Alimud-Din IV, to 1823)', note_zh=SL[1] + '：1808—1821年（旧名阿里穆丁四世，至1823年）')
add(SUL, 'Shakirullah', '沙基鲁拉', 1821, 1823, nen=SL[0] + ': 1821–1823', nzh=SL[1] + '：1821—1823年')
R('R014418', end='1842', certainty='probable', src='enwiki;worldstatesmen_phl', note_en=SL[0] + ': 1823–1842 (WorldStatesmen); founder of the house of Kiram', note_zh=SL[1] + '：1823—1842年（WorldStatesmen）；基拉姆家族之祖')
clip(SUL, 'R014419', '1842', '1862', certainty='probable', note_en=SL[0] + ': 1842 – 24 September 1862 (legacy 1844); signed the treaty of 1851', note_zh=SL[1] + '：1842年—1862年9月24日（旧作1844年）；签1851年之约')
add(SUL, 'Jamal ul-Azam', '贾马尔·阿扎姆', 1862, 1881, nen=SL[0] + ': 1862 – 8 April 1881; granted North Borneo to Overbeck and Dent (1878)', nzh=SL[1] + '：1862年—1881年4月8日；将北婆罗洲授予奥弗贝克与登特（1878年）')

# --- Maguindanao (enwiki "Sultanate of Maguindanao", list of sultans; WorldStatesmen)
ML = ('enwiki "Sultanate of Maguindanao" (list of sultans)', '英文维基“马京达瑙苏丹国”（苏丹列表）')
R('R015091', name_en='Sharif Ali Kabungsuwan', name_zh='谢里夫·阿里·卡本苏安', start_precision='circa', certainty='probable', alt_name_en='Sultan Aliwya', alt_name_zh='阿里瓦苏丹', note_en=ML[0] + ': 1515–1543; a Johor prince who settled at Malabang', note_zh=ML[1] + '：1515—1543年；定居马拉邦之柔佛王子')
add(MAG, 'Sharif Makaalang', '谢里夫·马卡阿朗', 1543, '', title='title.datu', ep='unknown', cert='disputed', nen=ML[0] + ': 1543 – ?; son of Kabungsuwan by an Iranun princess of Malabang', nzh=ML[1] + '：1543年—？；卡本苏安与马拉邦伊拉农公主之子')
add(MAG, 'Datu Bangkaya', '拿督邦卡亚', '', 1578, title='title.datu', sp='unknown', cert='disputed', nen=ML[0] + ': ? – 1578; son of Makaalang, probably offered friendship to the Spaniards', nzh=ML[1] + '：？—1578年；马卡阿朗之子，或曾向西班牙人示好')
R('R015092', name_en='Dimasangkay', name_zh='迪马桑盖', title_id='title.datu', certainty='probable', note_en=ML[0] + ': 1578–1585; son of Bangkaya', note_zh=ML[1] + '：1578—1585年；邦卡亚之子')
R('R015093', name_en='Gugu Sarikula', name_zh='古古·萨里库拉', title_id='title.datu', certainty='probable', note_en=ML[0] + ': 1585–1597; half-brother of Dimasangkay', note_zh=ML[1] + '：1585—1597年；迪马桑盖之异母弟')
R('R015094', title_id='title.datu', certainty='probable', note_en=ML[0] + ': 1597–1619; joined Rajah Silongan of Buayan\'s confederacy (1596)', note_zh=ML[1] + '：1597—1619年；加入布瓦延西隆安王之联盟（1596年）')
R('R015095', name_en='Muhammad Kudarat', name_zh='穆罕默德·库达拉特', certainty='probable', note_en=ML[0] + ': 1619–1671; capitals Lamitan (1619–1637) and Simuay (1637–1671)', note_zh=ML[1] + '：1619—1671年；都拉米坦（1619—1637年）与西穆艾（1637—1671年）')
add(MAG, 'Dundang Tidulay', '敦当·蒂杜莱', 1671, '', sp='circa', ep='unknown', cert='disputed', nen=ML[0] + ': son of Kudarat, who probably ruled briefly after him', nzh=ML[1] + '：库达拉特之子，或在其后短暂在位')
add(MAG, 'Barahaman', '巴拉哈曼', 1683, '', sp='floruit', ep='unknown', cert='probable', alt_en='Muhammad Shah', alt_zh='穆罕默德·沙', nen=ML[0] + ': son of Tidulay, reigning in 1683 (Dampier\'s visit, 1686)', nzh=ML[1] + '：蒂杜莱之子，1683年在位（丹皮尔1686年来访）')
add(MAG, 'Kahar ud-Din Kuda', '卡哈尔丁·库达', 1699, 1702, cert='probable', alt_en='Jamal ul-Azam', alt_zh='贾马尔·阿扎姆', src='worldstatesmen_phl;enwiki', nen='WorldStatesmen: 1699–1702; ' + ML[0] + ': younger brother of Barahaman, killed by Shahab ud-Din of Sulu', nzh='WorldStatesmen：1699—1702年；' + ML[1] + '：巴拉哈曼之弟，为苏禄之沙哈布丁所杀')
add(MAG, 'Bayan ul-Anwar', '巴扬·安瓦尔', 1702, '', sp='circa', ep='unknown', cert='disputed', alt_en='Jalal ud-Din', alt_zh='贾拉勒丁', nen=ML[0] + ': son of Barahaman, at Slangan; his brother Muhammad Ja\'far Sadiq Manamir ruled at Tamontaka after or beside him (undated)', nzh=ML[1] + '：巴拉哈曼之子，居斯兰甘；其弟穆罕默德·贾法尔·萨迪克·马纳米尔继之或与之并立于塔蒙塔卡（年代不详）')
add(MAG, 'Muhammad Tahir ud-Din', '穆罕默德·塔希尔丁', '', 1748, sp='unknown', cert='probable', nen=ML[0] + ': ? – 1748; son of Bayan ul-Anwar, at Tamontaka', nzh=ML[1] + '：？—1748年；巴扬·安瓦尔之子，居塔蒙塔卡')
R('R015096', certainty='probable', alt_name_en='Pakir Maulana Kamsa', alt_name_zh='帕基尔·毛拉纳·卡姆萨', note_en=ML[0] + ': 1748–1755 (WorldStatesmen: 1736–1775)', note_zh=ML[1] + '：1748—1755年（WorldStatesmen：1736—1775年）')
add(MAG, 'Pahar ud-Din', '帕哈尔丁', 1755, 1780, ep='circa', cert='probable', alt_en='Datu Pongloc', alt_zh='拿督蓬洛克', nen=ML[0] + ': 1755 – c. 1780', nzh=ML[1] + '：1755—约1780年')
add(MAG, 'Kibad Sahriyal', '基巴德·萨赫里亚尔', 1780, 1805, sp='circa', cert='probable', alt_en='Muhammad Azim ud-Din', alt_zh='穆罕默德·阿齐姆丁', nen=ML[0] + ': c. 1780 – 1805', nzh=ML[1] + '：约1780—1805年')
R('R015097', certainty='probable', note_en=ML[0] + ': 1805–1830', note_zh=ML[1] + '：1805—1830年')
R('R015098', certainty='probable', alt_name_en='Sultan Untong', alt_name_zh='温通苏丹', note_en=ML[0] + ': 1830–1854', note_zh=ML[1] + '：1830—1854年')
clip(MAG, 'R015099', '1854', '1883', certainty='probable', note_en=ML[0] + ': 1854–1883; accepted the Spanish garrison at Cotabato (1861)', note_zh=ML[1] + '：1854—1883年；接受西班牙驻军哥打巴托（1861年）')

# --- Buayan (enwiki "Sultanate of Buayan"; WorldStatesmen)
UL = ('enwiki "Sultanate of Buayan"', '英文维基“布瓦延苏丹国”')
for rid, nm in (('R013320', 'Mamu'), ('R013321', 'Budtul'), ('R013322', 'Malang-sa-Inged')):
    X_(rid, f'{nm}: known only from the tarsila genealogies, before the first attested ruler (v1.16, rule 2; Buayan counted from Rajah Silongan, 1596)')
R('R013323', name_en='Rajah Silongan', name_zh='西隆安王', title_id='title.raja', start_precision='floruit', end_precision='circa', certainty='probable', note_en=UL[0] + ': first met by the Spanish in April 1596; may have abdicated c. 1627', note_zh=UL[1] + '：1596年4月首为西班牙人所遇；或约1627年让位')
add(BUA, 'Datu Maputi', '拿督马普蒂', 1627, 1648, title='title.raja', sp='circa', cert='disputed', alt_en='Monkay', alt_zh='蒙凯', nen=UL[0] + ': c. 1627–1648', nzh=UL[1] + '：约1627—1648年')
add(BUA, 'Rajah Baratamay', '巴拉塔迈王', 1648, '', title='title.raja', ep='unknown', cert='probable', alt_en='Balatamay', alt_zh='巴拉塔迈', nen=UL[0] + ': from 1648; married a daughter of Muwallil Wasit of Sulu', nzh=UL[1] + '：1648年起；娶苏禄穆瓦利尔·瓦西特之女')
add(BUA, 'Sultan Bangon', '班贡苏丹', '', 1872, sp='unknown', cert='probable', nen=UL[0] + ': ? – 1872; father of Datu Uto', nzh=UL[1] + '：？—1872年；拿督乌托之父')
add(BUA, 'Bayao', '巴耀', 1872, 1875, cert='probable', nen=UL[0] + ': 1872–1875; uncle of Datu Uto, ruler of Kudarangan, while Uto held real power', nzh=UL[1] + '：1872—1875年；拿督乌托之叔，库达朗安之主，实权在乌托')
clip(BUA, 'R013324', '1875', '1899', certainty='probable', src='enwiki;worldstatesmen_phl', alt_name_en='Anwaruddin Uto', alt_name_zh='安瓦鲁丁·乌托', note_en=UL[0] + ': sultan from 1875, handed the throne to Datu Ali in 1899 (WorldStatesmen: 1875–1899)', note_zh=UL[1] + '：1875年起为苏丹，1899年传位拿督阿里（WorldStatesmen：1875—1899年）')
clip(BUA, 'R013325', '1899', '1905', title_id='title.raja', certainty='certain', src='enwiki;worldstatesmen_phl', note_en=UL[0] + ': Rajah Buayan 1899 – 22 October 1905, killed at the Malala river (WorldStatesmen)', note_zh=UL[1] + '：1899年—1905年10月22日为布瓦延王，战殁于马拉拉河（WorldStatesmen）')

# --- Banjar (idwiki "Daftar penguasa Banjar"; WorldStatesmen)
NL_ = ('idwiki "Daftar penguasa Banjar" (list of rulers)', '印尼文维基“班贾尔统治者列表”')
R('R015260', end='1540', certainty='probable', src='idwiki;enwiki', alt_name_en='Raden Samudra', alt_name_zh='拉登·萨穆德拉', note_en=NL_[0] + ': 1520/1526–1540 (legacy to 1545); converted on 24 September 1526', note_zh=NL_[1] + '：1520/1526—1540年（旧作至1545年）；1526年9月24日皈依')
R('R015261', start='1540', certainty='probable', src='idwiki;enwiki', note_en=NL_[0] + ': 1540–1570', note_zh=NL_[1] + '：1540—1570年')
R('R015262', name_en='Hidayatullah I', name_zh='希达亚图拉一世', end='1595', certainty='probable', src='idwiki', note_en=NL_[0] + ': 1570–1595 (the legacy row named Mustain Billah 1570–1620)', note_zh=NL_[1] + '：1570—1595年（旧行作穆斯泰因·比拉1570—1620年）')
add(BAN, 'Mustain Billah', '穆斯泰因·比拉', 1595, 1642, src='idwiki;enwiki', nen=NL_[0] + ': 1595–1642; moved the court to Kayu Tangi', nzh=NL_[1] + '：1595—1642年；迁廷于卡尤坦吉')
R('R015263', start='1642', end='1645', certainty='probable', src='idwiki;enwiki', note_en=NL_[0] + ': 1642–1645', note_zh=NL_[1] + '：1642—1645年')
R('R015264', start='1645', end='1660', certainty='probable', src='idwiki', note_en=NL_[0] + ': 1645–1660', note_zh=NL_[1] + '：1645—1660年')
add(BAN, 'Rakyatullah', '拉卡亚图拉', 1660, 1663, src='idwiki;enwiki', nen=NL_[0] + ': 1660–1663; made peace with the VOC', nzh=NL_[1] + '：1660—1663年；与荷兰东印度公司讲和')
add(BAN, 'Sultan Agung', '阿贡苏丹', 1663, 1679, src='idwiki;enwiki', nen=NL_[0] + ': 1663–1679, at Banjarmasin', nzh=NL_[1] + '：1663—1679年，居马辰')
add(BAN, 'Tahlilullah', '塔赫利卢拉', 1663, 1679, role='rival_claimant', src='idwiki;enwiki', nen=NL_[0] + ': 1663–1679 at Batang Alai, the rival of Sultan Agung in the civil war', nzh=NL_[1] + '：1663—1679年居巴塘阿莱，内战中与阿贡苏丹对立')
add(BAN, 'Tahlilullah', '塔赫利卢拉', 1679, 1708, src='idwiki;worldstatesmen_borneo', alt_en='Suriansyah II', alt_zh='苏里安沙二世', nen=NL_[0] + ': 1679–1708 (second reign, sole ruler after his victory; WorldStatesmen)', nzh=NL_[1] + '：1679—1708年（获胜后独掌之再次在位；WorldStatesmen）')
R('R015265', end='1717', certainty='probable', src='idwiki;worldstatesmen_borneo', note_en=NL_[0] + ': 1700–1717, beside his father Tahlilullah to 1708 (legacy to 1745)', note_zh=NL_[1] + '：1700—1717年，至1708年与其父塔赫利卢拉并立（旧作至1745年）')
add(BAN, 'Kusuma Dilaga', '库苏马·迪拉加', 1717, 1730, title='title.panembahan', src='idwiki;worldstatesmen_borneo', nen=NL_[0] + ': Panembahan, 1717–1730', nzh=NL_[1] + '：帕内巴汉，1717—1730年')
add(BAN, 'Hamidullah', '哈米杜拉', 1730, 1734, src='idwiki;worldstatesmen_borneo', nen=NL_[0] + ': 1730–1734', nzh=NL_[1] + '：1730—1734年')
R('R015266', start='1734', end='1759', certainty='probable', src='idwiki;worldstatesmen_borneo', note_en=NL_[0] + ': 1734 – 3 August 1759 (legacy 1745–1808)', note_zh=NL_[1] + '：1734年—1759年8月3日（旧作1745—1808年）')
add(BAN, 'Muhammad Aliuddin Aminullah', '穆罕默德·阿利乌丁·阿米努拉', 1759, 1761, src='idwiki;worldstatesmen_borneo', nen=NL_[0] + ': 3 August 1759 – 16 January 1761', nzh=NL_[1] + '：1759年8月3日—1761年1月16日')
add(BAN, 'Tahmidullah II', '塔赫米杜拉二世', 1761, 1801, src='idwiki;worldstatesmen_borneo', alt_en='Sunan Nata Alam', alt_zh='苏南·纳塔·阿兰', nen=NL_[0] + ': 16 January 1761 – 19 April 1801; signed the contract of 1787', nzh=NL_[1] + '：1761年1月16日—1801年4月19日；签1787年之约')
clip(BAN, 'R015267', '1801', '1825', name_en='Sulaiman Saidullah II', name_zh='苏莱曼·赛杜拉二世', certainty='probable', src='idwiki;worldstatesmen_borneo', note_en=NL_[0] + ': 19 November 1801 – 3 June 1825', note_zh=NL_[1] + '：1801年11月19日—1825年6月3日')
clip(BAN, 'R015268', '1825', '1857', certainty='probable', src='idwiki;worldstatesmen_borneo', note_en=NL_[0] + ': 3 June 1825 – 1 November 1857; signed the contract of 1826', note_zh=NL_[1] + '：1825年6月3日—1857年11月1日；签1826年之约')

# --- Kutai Kartanegara (idwiki "Daftar Sultan Kutai"; idwiki "Kesultanan Kutai Kartanegara ing Martadipura")
KL = ('idwiki "Daftar Sultan Kutai" (list of rulers)', '印尼文维基“古泰苏丹列表”')
for en, zh, s, e in ([] if A4 else [('Aji Batara Agung Dewa Sakti', '阿吉·巴塔拉·阿贡·德瓦·萨克蒂', 1300, 1325), ('Aji Batara Agung Paduka Nira', '阿吉·巴塔拉·阿贡·帕杜卡·尼拉', 1325, 1360),
                     ('Aji Maharaja Sultan', '阿吉·摩诃罗阇·苏丹', 1360, 1420), ('Aji Raja Mandarsyah', '阿吉·拉惹·曼达尔沙', 1420, 1475),
                     ('Aji Pangeran Tumenggung Bayabaya', '阿吉·通贡·巴亚巴亚亲王', 1475, 1545)]):
    add(KUT, en, zh, s, e, title='title.raja', sp='circa', ep='circa', cert='disputed', src='idwiki', nen=KL[0] + f': {s}–{e}; a reign of the Salasilah Kutai genealogy (D4 b)', nzh=KL[1] + f'：{s}—{e}年；《古泰世系》所载之世系（D4 b）')
add(KUT, 'Aji Raja Mahkota Mulia Alam', '阿吉·拉惹·马科塔·穆利亚·阿兰', 1545, 1610, title='title.raja', sp='circa', ep='circa', cert='disputed', src='idwiki;enwiki', nen=KL[0] + ': 1545–1610; converted to Islam (enwiki: 1575)', nzh=KL[1] + '：1545—1610年；皈依伊斯兰教（英文维基：1575年）')
add(KUT, 'Aji Dilanggar', '阿吉·迪朗加尔', 1610, 1635, title='title.raja', ep='circa', cert='disputed', src='idwiki', nen=KL[0] + ': 1610–1635', nzh=KL[1] + '：1610—1635年')
add(KUT, 'Aji Pangeran Sinum Panji Mendapa', '阿吉·辛努姆·潘吉·门达帕亲王', 1635, 1650, title='title.raja', cert='probable', src='idwiki;enwiki', nen=KL[0] + ': 1635–1650; conqueror of Martapura', nzh=KL[1] + '：1635—1650年；马塔普拉之征服者')
add(KUT, 'Aji Pangeran Dipati Agung', '阿吉·迪帕蒂·阿贡亲王', 1650, 1665, title='title.raja', cert='disputed', src='idwiki', nen=KL[0] + ': 1650–1665', nzh=KL[1] + '：1650—1665年')
add(KUT, 'Aji Pangeran Dipati Maja Kusuma', '阿吉·迪帕蒂·马贾·库苏马亲王', 1665, 1686, title='title.raja', cert='disputed', src='idwiki', nen=KL[0] + ': 1665–1686', nzh=KL[1] + '：1665—1686年')
add(KUT, 'Aji Ragi', '阿吉·拉吉', 1686, 1700, title='title.queen', cert='disputed', src='idwiki', alt_en='Ratu Agung', alt_zh='拉图·阿贡', nen=KL[0] + ': 1686–1700; the only daughter of Dipati Maja Kusuma, reigning queen', nzh=KL[1] + '：1686—1700年；迪帕蒂·马贾·库苏马之独女，在位之女王')
add(KUT, 'Aji Pangeran Dipati Tua', '阿吉·迪帕蒂·图亚亲王', 1700, 1710, title='title.raja', cert='disputed', src='idwiki', nen=KL[0] + ': 1700–1710', nzh=KL[1] + '：1700—1710年')
add(KUT, 'Aji Pangeran Anum Panji Mendapa', '阿吉·阿努姆·潘吉·门达帕亲王', 1710, 1735, title='title.raja', cert='disputed', src='idwiki', nen=KL[0] + ': 1710–1735', nzh=KL[1] + '：1710—1735年')
add(KUT, 'Aji Muhammad Idris', '阿吉·穆罕默德·伊德里斯', 1735, 1778, cert='disputed', src='idwiki', nen=KL[0] + ': 1735–1778, the first ruler styled sultan; the idwiki article has him die fighting in Wajo in 1739, with a council of regency', nzh=KL[1] + '：1735—1778年，首位称苏丹之君；印尼文维基正文谓其1739年战殁于瓦焦，由摄政会议理政')
add(KUT, 'Aji Muhammad Aliyeddin', '阿吉·穆罕默德·阿利耶丁', 1778, 1780, role='rival_claimant', cert='disputed', src='idwiki', alt_en='Aji Kado', alt_zh='阿吉·卡多', nen=KL[0] + ': 1778–1780, "not recognised" (a coup); the Salasilah Kutai treats Aji Kidok (Sultan Aliyeddin) as lawful', nzh=KL[1] + '：1778—1780年，“不获承认”（政变）；《古泰世系》视阿吉·基多克（阿利耶丁苏丹）为合法')
add(KUT, 'Aji Muhammad Muslihuddin', '阿吉·穆罕默德·穆斯利胡丁', 1780, 1816, cert='probable', src='idwiki', alt_en='Aji Imbut', alt_zh='阿吉·因布特', nen=KL[0] + ': 1780–1816; the idwiki article gives 1782 for his accession and the move to Tenggarong, and 1838 for his death', nzh=KL[1] + '：1780—1816年；印尼文维基正文以1782年为其即位与迁都登加龙之年，1838年为其卒年')
add(KUT, 'Aji Muhammad Salehuddin I', '阿吉·穆罕默德·萨利胡丁一世', 1816, 1845, cert='probable', src='idwiki', nen=KL[0] + ': 1816–1845 (the idwiki article: from 1838); signed the treaty of 1844', nzh=KL[1] + '：1816—1845年（印尼文维基正文：1838年起）；签1844年之约')

# --- Sambas (idwiki "Kesultanan Sambas", list; WorldStatesmen)
AL_ = ('idwiki "Kesultanan Sambas" (list of sultans)', '印尼文维基“三发苏丹国”（苏丹列表）')
for en, zh, s, e, sp, nen, nzh in [
        ('Muhammad Shafiuddin I', '穆罕默德·沙菲乌丁一世', 1631, 1669, 'circa', ': c. 1631–1669; Raden Sulaiman, son of Sultan Tengah; WorldStatesmen and enwiki date the reigns from 1670–1675', '：约1631—1669年；登加苏丹之子拉登·苏莱曼；WorldStatesmen与英文维基自1670—1675年起计'),
        ('Muhammad Tajuddin I', '穆罕默德·塔朱丁一世', 1669, 1708, '', ': 1669–1708 (WorldStatesmen: 26 May 1670 – 22 April 1708); Raden Bima', '：1669—1708年（WorldStatesmen：1670年5月26日—1708年4月22日）；拉登·比马'),
        ('Umar Aqamaddin I', '乌马尔·阿卡马丁一世', 1708, 1732, '', ': 1708–1732 (WorldStatesmen: to 24 August 1732)', '：1708—1732年（WorldStatesmen：至1732年8月24日）'),
        ('Abu Bakar Kamaluddin', '阿布·巴卡尔·卡马鲁丁', 1732, 1762, '', ': 1732–1762 (WorldStatesmen: to 3 February 1762)', '：1732—1762年（WorldStatesmen：至1762年2月3日）'),
        ('Umar Aqamaddin II', '乌马尔·阿卡马丁二世', 1762, 1786, '', ': 1762–1786 (first reign; WorldStatesmen: to 1790)', '：1762—1786年（首次在位；WorldStatesmen：至1790年）'),
        ('Achmad Tajuddin', '阿赫玛德·塔朱丁', 1786, 1793, '', ': 1786–1793', '：1786—1793年'),
        ('Umar Aqamaddin II', '乌马尔·阿卡马丁二世', 1793, 1802, '', ': 1793–1802 (second reign)', '：1793—1802年（再次在位）'),
        ('Abu Bakar Tajuddin I', '阿布·巴卡尔·塔朱丁一世', 1802, 1814, '', ': 1802–1814 (WorldStatesmen: 1790 – 14 September 1814); founded the fleet (1805)', '：1802—1814年（WorldStatesmen：1790年—1814年9月14日）；建舰队（1805年）'),
        ('Muhammad Ali Shafiuddin I', '穆罕默德·阿里·沙菲乌丁一世', 1814, 1828, '', ': 1815–1828 (WorldStatesmen: 14 September 1814 – 16 July 1828); Pangeran Anom', '：1815—1828年（WorldStatesmen：1814年9月14日—1828年7月16日）；阿诺姆亲王'),
        ('Usman Kamaluddin', '乌斯曼·卡马鲁丁', 1828, 1832, '', ': 1828–1832', '：1828—1832年'),
        ('Umar Aqamaddin III', '乌马尔·阿卡马丁三世', 1832, 1846, '', ': 1832–1846', '：1832—1846年'),
        ('Abu Bakar Tajuddin II', '阿布·巴卡尔·塔朱丁二世', 1846, 1855, '', ': 1846–1854/1855 (WorldStatesmen: to 23 September 1854); exiled to Java by the Dutch', '：1846—1854/1855年（WorldStatesmen：至1854年9月23日）；为荷兰流放爪哇')]:
    add(SAM, en, zh, s, e, sp=sp, cert='probable' if s > 1631 else 'disputed', src='idwiki;worldstatesmen_borneo', nen=AL_[0] + nen, nzh=AL_[1] + nzh)

# --- Pontianak (enwiki list; WorldStatesmen)
add(PON, 'Syarif Abdurrahman Alkadrie', '谢里夫·阿卜杜勒拉赫曼·卡德里', 1771, 1808, cert='certain', src='enwiki;worldstatesmen_borneo',
    nen='enwiki "Pontianak Sultanate" (list of sultans): 1771–1808 (WorldStatesmen: 23 October 1771 – 28 February 1808); confirmed as sultan in 1778–1779', nzh='英文维基“坤甸苏丹国”（苏丹列表）：1771—1808年（WorldStatesmen：1771年10月23日—1808年2月28日）；1778—1779年确认为苏丹')

# --- Raj of Sarawak (enwiki)
clip(RAJ, 'R018254', '1841', '1868', certainty='certain', src='enwiki;worldstatesmen_brunei', note_en='enwiki "Raj of Sarawak": Raja from 24 September 1841 (confirmed July 1842) to his death (11 June 1868)', note_zh='英文维基“砂拉越王国”：1841年9月24日（1842年7月确认）起为拉惹，至其卒（1868年6月11日）')
clip(RAJ, 'R018255', '1868', '1917', certainty='certain', note_en='enwiki "Raj of Sarawak": 1868–1917', note_zh='英文维基“砂拉越王国”：1868—1917年')

# --- Lanfang (zhwiki "兰芳共和国", list of heads; enwiki)
ZL = ('zhwiki "兰芳共和国" (list of heads, with the Dutch forms of de Groot)', '中文维基“兰芳共和国”（历任总长，附高延之荷兰文拼法）')
LAN_ROWS = {'R016613': ('Luo Fangbo', '罗芳伯', '1777', '1795', 'thaiko Lo Fong-phak, 1777–1795; the founder'), 'R016614': ('Jiang Wubo', '江戊伯', '1795', '1799', 'thaiko Kong Meeuw-pak, 1795–1799'),
            'R016615': ('Que Sibo', '阙四伯', '1799', '1804', 'thaiko Khiët Si-pak, 1799–1804 (the legacy row gave "Yan Sibo", enwiki\'s form)'), 'R016616': ('Jiang Wubo', '江戊伯', '1804', '1811', '1804–1811 (second term)'),
            'R016617': ('Song Chabo', '宋插伯', '1811', '1823', 'thaiko Soeng Tshap-pak, 1811–1823'), 'R016618': ('Liu Taiji', '刘台二', '1823', '1838', 'kapthai Lioe Thoi-ni, 1823–1838; the first head styled kapitan'),
            'R016619': ('Gu Liubo', '古六伯', '1838', '1842', 'kapthai Koe Liok, 1838–1842'), 'R016620': ('Xie Guifang', '谢桂芳', '1842', '1843', '1842–1843'), 'R016621': ('Ye Tenghui', '叶腾辉', '1843', '1845', '1843–1845'),
            'R016622': ('Liu Ganxing', '刘乾兴', '1845', '1848', '1845–1848'), 'R016623': ('Liu Asheng', '刘阿生', '1848', '1876', '1848–1876'), 'R016624': ('Liu Liang', '刘亮', '1876', '1880', '1876–1880'),
            'R016625': ('Liu Asheng', '刘阿生', '1880', '1884', '1880–1884 (second term); his death opened the Dutch takeover')}
for rid, (en, zh, s, e, nen) in LAN_ROWS.items():
    if int(s) >= LAN_E:
        X_(rid, f'{en}: head after the end of Lanfang ({LAN_E}, S142 D8)')
    else:
        R(rid, name_en=en, name_zh=zh, start=s, end=e, certainty='probable', src='zhwiki;enwiki', note_en=ZL[0] + ': ' + nen, note_zh=ZL[1] + '：' + {'R016613': '大哥罗芳伯，1777—1795年；创立者'}.get(rid, f'{s}—{e}年'))

# --- Heshun (enwiki "Santiaogou Republic", "Kengwei Republic")
HL = ('enwiki "Santiaogou Republic" and "Kengwei Republic"', '英文维基“三条沟公司”与“坑尾公司”')
add(HES, 'Liu Guibo', '刘贵伯', 1814, 1814, title='title.president_zongzhang', role='head_of_state', sp='floruit', ep='floruit', cert='disputed', src=W,
    nen=HL[0] + ': of the Xinwu kongsi, elected headman in 1814 and forced to resign after ten days', nzh=HL[1] + '：新屋公司人，1814年当选总长，十日后被迫去职')
add(HES, 'Liu Zhengbao', '刘正宝', '', 1818, title='title.president_zongzhang', role='head_of_state', sp='unknown', cert='disputed', src=W,
    nen=HL[0] + ': the fourth Heshun headman, of the Dagang, abdicated in 1818 to visit his family; recalled after 1820', nzh=HL[1] + '：和顺第四任总长，属大港，1818年辞职返乡；1820年后被召回')
add(HES, 'Hu Yalu', '胡亚禄', 1818, 1818, title='title.president_zongzhang', role='head_of_state', cert='disputed', src=W,
    nen=HL[0] + ': of the Santiaogou, headman for three months (1818)', nzh=HL[1] + '：属三条沟，任总长三月（1818年）')
add(HES, 'Zhu Fenghua', '朱凤华', 1818, 1820, title='title.president_zongzhang', role='head_of_state', cert='disputed', src=W,
    nen=HL[0] + ': of the Santiaogou, the Heshun\'s secretary and envoy to Sambas and the Dutch; headman 1818–1820, fled to Sambas when he tried to make himself headman for life', nzh=HL[1] + '：属三条沟，和顺之先生及对三发与荷兰之使者；1818—1820年任总长，图终身任职不遂而逃往三发')
add(HES, 'Liu Zhengbao', '刘正宝', 1820, '', title='title.president_zongzhang', role='head_of_state', ep='unknown', cert='disputed', src=W,
    nen=HL[0] + ': recalled from China and headman again after Zhu Fenghua\'s flight (1820)', nzh=HL[1] + '：朱凤华出逃后自中国召回再任总长（1820年）')
add(HES, 'Wen Guanshou', '温官寿', 1837, 1837, title='title.president_zongzhang', role='head_of_state', sp='floruit', ep='floruit', cert='disputed', src=W,
    nen=HL[0] + ': of the Dagang, headman during the Kengwei–Dagang conflict (1836–1839)', nzh=HL[1] + '：属大港，坑尾—大港冲突期间之总长（1836—1839年）')

# --- Sultanate of Sarawak (D7 b only)
if not A7:
    R('R015667', certainty='probable', alt_name_en='Sultan Tengah', alt_name_zh='登加苏丹', note_en='enwiki "Sultanate of Sarawak": 1599–1641, the only sultan', note_zh='英文维基“砂拉越苏丹国”：1599—1641年，唯一之苏丹')

# ------------------------------------------------------------------ 8. attributes (§7)
OLD = (BRU, SUL, MAG, BUA, BAN, LAN, RAJ) + (() if A7 else (SWK,))
for pid in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep=''):
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    pieces = [(max(s, a), min(e, b)) for a, b in spans_ if not (e < a or s > b)]
    for k, (s1, e1) in enumerate(pieces):
        kw = {kk: v for kk, v in dict(certainty=cert, note_en=nen if k == 0 else '', note_zh=nzh if k == 0 else '',
                                      start_precision=sp if s1 == s else '', end_precision=ep if e1 == e else '').items() if v}
        d.add_attribute(pid, attr, val, role, start=s1, end=e1, is_primary=primary if k == 0 else 'false', source=src, **kw)
def span_of(pid):
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ISL = ('Sunni Islam of the Shafi\'i school', '沙斐仪派逊尼伊斯兰教')
# Brunei
s_, e_ = span_of(BRU)
att(BRU, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan with the four wazir (Bendahara, Di-Gadong, Pemancha, Temenggong) and the cheteria; outlying rivers held as kuripan and tulin by nobles', '苏丹与四大臣（宰相、财政、内政、军务）及贵族共治；外围诸河以官地与世袭私地分属贵族', 'probable')
att(BRU, 'capital', 'place.kota_batu', 'seat', s_, e_, 'true', 'Kota Batu on the Brunei river, then the water town of Kampong Ayer after the civil war (1673)', '文莱河畔之哥打巴都，内战（1673年）后为水上之水村', 'probable')
att(BRU, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true', 'The Brunei Malays and Kedayan', '文莱马来人与克达扬人', 'probable')
att(BRU, 'language', 'lang.brunei_malay', 'official', s_, e_, 'true')
att(BRU, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(BRU, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0], ISL[1], 'certain')
# Sulu
s_, e_ = span_of(SUL)
att(SUL, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan with the ruma bichara (council of datu), the datu governing their own followers; a segmentary state (Kiefer)', '苏丹与议事会（达图会议）共治，达图各治其属民；分节式国家（基弗）', 'probable')
att(SUL, 'capital', 'place.buansa', 'seat', s_, e_, 'true', 'Buansa, then Jolo; Maimbung after the Spanish took Jolo (1876)', '布安萨，后为霍洛；西班牙取霍洛（1876年）后为迈姆邦', 'probable')
att(SUL, 'ethnic_group', 'eth.tausug', 'ruling', s_, e_, 'true')
att(SUL, 'language', 'lang.tausug', 'official', s_, e_, 'true')
att(SUL, 'language', 'lang.malay', 'official', s_, e_, 'false', 'Malay in Jawi script for letters and treaties', '书信与条约用爪夷文马来语', 'probable')
att(SUL, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(SUL, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0], ISL[1], 'certain')
# Maguindanao
s_, e_ = span_of(MAG)
att(MAG, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan over autonomous datu and rajas of the river towns, with shahbandars and royal monopolies under Kudarat', '苏丹统辖各河镇自治之拿督与王，库达拉特时设港务官并行王室专营', 'probable')
att(MAG, 'capital', 'place.cotabato', 'seat', s_, e_, 'true', 'Malabang and Slangan (Cotabato), Lamitan (1619–1637), Simuay (1637–), Tamontaka', '马拉邦与斯兰甘（哥打巴托）、拉米坦（1619—1637年）、西穆艾（1637年起）、塔蒙塔卡', 'probable')
att(MAG, 'ethnic_group', 'eth.maguindanao', 'ruling', s_, e_, 'true')
att(MAG, 'language', 'lang.maguindanao', 'official', s_, e_, 'true')
att(MAG, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(MAG, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0], ISL[1], 'certain')
# Buayan
s_, e_ = span_of(BUA)
att(BUA, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A rajah, from the 19th century sultan, over vassal sultanates of the upper valley (Kabuntalan, Talayan, Tinungkup …) and districts under direct rule ("sa-Buayan")', '王，19世纪起称苏丹，统辖上游河谷之藩属苏丹国（卡本塔兰、塔拉延、廷农库普……）与直辖区（“萨布瓦延”）', 'probable')
att(BUA, 'capital', 'place.buayan', 'seat', s_, e_, 'true', 'Buayan-sa-Buayan (Datu Piang) on the Pulangi; Bacat under Datu Uto', '普朗伊河畔之布瓦延（大都皮昂）；拿督乌托时为巴卡特', 'probable')
att(BUA, 'ethnic_group', 'eth.maguindanao', 'ruling', s_, e_, 'true')
att(BUA, 'language', 'lang.maguindanao', 'official', s_, e_, 'true')
att(BUA, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0], ISL[1], 'probable')
# Banjar
s_, e_ = span_of(BAN)
att(BAN, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan with the mangkubumi (chief minister) and the pangeran; the dependent states governed by their own rulers', '苏丹与宰相（曼库布米）及亲王共治；属国由其己之君治理', 'probable')
att(BAN, 'capital', 'place.kuin', 'seat', s_, 1612, 'true', 'Kuin (Banjarmasin)', '库因（马辰）', 'probable')
att(BAN, 'capital', 'place.kayu_tangi', 'seat', 1612, e_, 'false', 'Kayu Tangi (Martapura) after the Dutch attack on Banjarmasin', '荷兰攻马辰后之卡尤坦吉（马塔普拉）', 'probable')
att(BAN, 'ethnic_group', 'eth.banjarese', 'ruling', s_, e_, 'true')
att(BAN, 'language', 'lang.banjarese', 'official', s_, e_, 'true')
att(BAN, 'language', 'lang.malay', 'official', s_, e_, 'false', 'Malay in Jawi script, the language of the Hikayat Banjar and of the court\'s letters', '爪夷文马来语，《班贾尔纪》与宫廷书信之语言', 'probable')
att(BAN, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(BAN, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0] + ' (Muhammad Arsyad al-Banjari)', ISL[1] + '（穆罕默德·阿尔沙德·班贾里）', 'certain')
# Kutai Kartanegara
s_, e_ = span_of(KUT)
att(KUT, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A king (aji), from 1735 a sultan, with the Dewan Menteri and the mangkubumi; the old Martapura lands under the king after 1635', '国王（阿吉），1735年起为苏丹，与大臣会议及宰相共治；1635年后马塔普拉故地归王', 'probable')
att(KUT, 'capital', 'place.kutai_lama', 'seat', s_, 1732, 'true', 'Jaitan Layar and Tepian Batu (Kutai Lama)', '贾伊坦拉亚尔与特皮安巴图（古泰拉马）', 'disputed')
att(KUT, 'capital', 'place.tenggarong', 'seat', 1782, e_, 'false', 'Tenggarong (Tepian Pandan, Tangga Arung), after Pemarangan (Jembayan, 1732–1782)', '登加龙（特皮安潘丹、坦加阿伦），此前为佩马朗安（詹巴延，1732—1782年）', 'probable')
att(KUT, 'ethnic_group', 'eth.kutai', 'ruling', s_, e_, 'true')
att(KUT, 'language', 'lang.kutai_malay', 'official', s_, e_, 'true')
if s_ < 1575:
    att(KUT, 'religion', 'rel.hinduism', 'official', s_, 1575, 'true', 'Hindu kingship of the Kutai Lama kings (Salasilah Kutai)', '古泰拉马诸王之印度教王权（《古泰世系》）', 'disputed', ep='circa')
att(KUT, 'religion', 'rel.sunni_islam', 'official', 1575, e_, 'true' if s_ >= 1575 else 'false', ISL[0] + ' from the conversion under Aji Raja Mahkota; Kaharingan among the Dayak of the interior', ISL[1] + '，自阿吉·拉惹·马科塔时改宗；内地达雅克人奉卡哈林甘', 'probable', sp='circa')
att(KUT, 'language', 'lang.arabic', 'liturgical', 1575, e_, 'false', sp='circa')
# Sambas
s_, e_ = span_of(SAM)
att(SAM, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan with the Pangeran Bendahara (first minister) and the wazir; the mining districts governed by the Chinese kongsis from 1776', '苏丹与本达哈拉亲王（首相）及大臣共治；1776年起矿区由华人公司自治', 'probable')
att(SAM, 'capital', 'place.sambas', 'seat', s_, e_, 'true', 'Lubuk Madung, then Muara Ulakkan (from 1669)', '卢布克马东，后为穆阿拉乌拉坎（1669年起）', 'probable')
att(SAM, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true', 'The Sambas Malays, with a court descended from Brunei', '三发马来人，宫廷出自文莱', 'probable')
att(SAM, 'language', 'lang.malay', 'official', s_, e_, 'true')
att(SAM, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(SAM, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0], ISL[1], 'probable')
# Pontianak
s_, e_ = span_of(PON)
att(PON, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan of the Hadhrami Alkadrie house', '哈德拉毛卡德里家族之苏丹', 'probable')
att(PON, 'capital', 'place.pontianak', 'seat', s_, e_, 'true', 'The Kadriyah palace at the river junction', '河流交汇处之卡德里亚王宫', 'certain')
att(PON, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true', 'A Malay and Bugis population under an Arab-descended house', '阿拉伯裔王室治下之马来与武吉斯居民', 'probable')
att(PON, 'language', 'lang.malay', 'official', s_, e_, 'true')
att(PON, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0], ISL[1], 'certain')
# Raj of Sarawak
s_, e_ = span_of(RAJ)
att(RAJ, 'government_type', 'gov.mon.absolute', '', s_, e_, 'true', 'A hereditary White Rajah ruling by his own orders, with the Supreme Council and the Council Negri (1867) of Malay chiefs as advisory bodies', '世袭之白人拉惹以己令治国，以最高议会与马来首领之国家议会（1867年）为咨询机构', 'probable')
att(RAJ, 'capital', 'place.kuching', 'seat', s_, e_, 'true', 'Kuching on the Sarawak river', '砂拉越河畔之古晋', 'certain')
att(RAJ, 'ethnic_group', 'eth.english', 'ruling', s_, e_, 'true', 'The Brooke family and British officers over Malay, Iban, Bidayuh, Melanau and Chinese subjects', '布鲁克家族与英国官员统治马来、伊班、比达友、马兰诺与华人臣民', 'certain')
att(RAJ, 'language', 'lang.english', 'official', s_, e_, 'true')
att(RAJ, 'language', 'lang.malay', 'official', s_, e_, 'false', 'Malay, the language of the Council Negri and of government with the native chiefs', '马来语，国家议会及与土著首领施政之语言', 'probable')
# Lanfang
s_, e_ = span_of(LAN)
att(LAN, 'government_type', 'gov.rep', '', s_, e_, 'true', 'A kongsi federation: an elected head (taiko, from 1823 kapitan) and assembly ("matters of state decided by all"), with provincial, prefectural and county officers and a conscript militia', '公司联邦：推选之首领（大哥，1823年起甲必丹）与会议（“国之大事皆众议而行”），设省、州、县各级首领与征兵之民兵', 'probable')
att(LAN, 'capital', 'place.mandor', 'seat', s_, e_, 'true', 'The Lanfang hall at Mandor (Dongwanlü)', '东万律之兰芳总厅', 'certain')
att(LAN, 'ethnic_group', 'eth.han', 'ruling', s_, e_, 'true', 'Hakka miners from Jiaying (Meizhou)', '来自嘉应（梅州）之客家矿工', 'certain')
att(LAN, 'language', 'lang.hakka_chinese', 'official', s_, e_, 'true')
att(LAN, 'language', 'lang.literary_chinese', 'official', s_, e_, 'false', 'Literary Chinese for the kongsi\'s records (the Lanfang annals)', '公司记录（兰芳年册）用文言', 'probable')
att(LAN, 'religion', 'rel.chinese_folk_religion', 'predominant', s_, e_, 'true', 'Chinese popular religion; the kongsi hall cult of Guandi and the founder', '华人民间信仰；公司总厅祀关帝与创立者', 'probable')
# Heshun
s_, e_ = span_of(HES)
att(HES, 'government_type', 'gov.rep', '', s_, e_, 'true', 'A federation of kongsis with an assembly hall (zongting) of delegates elected every four months, a headman (taiko) and a secretary (xiansheng)', '公司联邦：设代表每四个月一选之总厅、总长（大哥）与先生', 'probable')
att(HES, 'capital', 'place.monterado', 'seat', s_, e_, 'true', 'The assembly hall at Montrado', '打劳鹿之总厅', 'certain')
att(HES, 'ethnic_group', 'eth.han', 'ruling', s_, e_, 'true', 'Hakka miners from Huizhou and Jiaying (Lufeng, Huilai, Guishan)', '来自惠州与嘉应（陆丰、惠来、归善）之客家矿工', 'certain')
att(HES, 'language', 'lang.hakka_chinese', 'official', s_, e_, 'true')
att(HES, 'religion', 'rel.chinese_folk_religion', 'predominant', s_, e_, 'true', 'Chinese popular religion; the temple cults (Tua Pek Kong) from which the founding kongsis traced their origins', '华人民间信仰；创始公司所由出之庙会（大伯公）', 'probable')
# Sultanate of Sarawak (D7 b)
if not A7:
    s_, e_ = span_of(SWK)
    att(SWK, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan with four datu (Patinggi, Shahbandar, Amar, Temenggong)', '苏丹与四达图（帕廷吉、港务、阿马尔、天猛公）', 'probable')
    att(SWK, 'capital', 'place.santubong', 'seat', s_, e_, 'true', 'The fortified palace at Sungai Bedil, Santubong', '山都望双溪贝迪尔之设防王宫', 'probable')
    att(SWK, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true')
    att(SWK, 'language', 'lang.malay', 'official', s_, e_, 'true')
    att(SWK, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true')
    d.request_wikidata('places', 'place.santubong', 'Santubong')
else:
    d.delete_term('places', 'place.santubong', reason='used only by the Sultanate of Sarawak, removed under S142 D7 a', source=W)

# ------------------------------------------------------------------ 9. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    ay, py = min(max(int(ay), int(ph['start'])), pe_), min(max(int(py), int(ph['start'])), pe_)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=W)
VAS = ('Vassal and tributary rulers are not counted (§7b).', '藩属与纳贡之君不计（§7b）。')
POPS = ('Population: estimate; the river and coastal states of Borneo and Mindanao held at most a few hundred thousand people each (Kutai about 100,000 in 1853, idwiki), far below the 3 M threshold (D).', '人口：估计值；婆罗洲与棉兰老之河流与沿海诸国各至多数十万人（古泰1853年约十万，印尼文维基），远低于300万门槛（D）。')
TABLE = {
    BRU: {1368: (6, 0.05, 'Area: estimate; Brunei Bay and its rivers; Cliopatria\'s Sultanate of Brunei (1363–1491) is 4.8 thousand km².', '面积：估计值；文莱湾及其诸河；Cliopatria之文莱苏丹国（1363—1491年）为4.8千平方公里。'),
          1485: (150, 0.26, 'Area: estimate; the coastal river states of northern Borneo under Bruneian nobles; Cliopatria 49–231 thousand km² (1492–1581) includes Sulu, Luzon and loose claims, not counted here.', '面积：估计值；文莱贵族所治之婆罗洲北部沿海河流诸邦；Cliopatria 49—231千平方公里（1492—1581年）含苏禄、吕宋与松散之宣称，此处不计。'),
          1578: (115, 0.22, 'Area: estimate; Cliopatria 117–120 thousand km² (1582–1628).', '面积：估计值；Cliopatria 117—120千平方公里（1582—1628年）。'),
          1660: (100, 0.18, 'Area: estimate; the north-east coast passing to Sulu; Cliopatria 112 thousand km² (1629–1672).', '面积：估计值；东北岸渐归苏禄；Cliopatria 112千平方公里（1629—1672年）。'),
          1673: (70, 0.16, 'Area: estimate; Cliopatria 68.7 thousand km² (1673–1841).', '面积：估计值；Cliopatria 68.7千平方公里（1673—1841年）。'),
          1740: (66, 0.15, 'Area: estimate; the river chiefs semi-autonomous; Cliopatria 68.7 thousand km².', '面积：估计值；诸河首领半自治；Cliopatria 68.7千平方公里。'),
          1841: (35, 0.1, 'Area: estimate; Sarawak, Labuan and the northern districts lost; Cliopatria 54.7 (1842–1858), 21.7 (1870–1884) and 11.8 thousand km² (1885–1889).', '面积：估计值；失砂拉越、纳闽与北部诸区；Cliopatria 54.7（1842—1858年）、21.7（1870—1884年）与11.8千平方公里（1885—1889年）。')},
    SUL: {1450: (2.5, 0.05, 'Area: estimate; Jolo and the nearer islands; Cliopatria\'s Sultanate of Sulu (1459–1506) is 1.8 thousand km².', '面积：估计值；霍洛及附近诸岛；Cliopatria之苏禄苏丹国（1459—1506年）为1.8千平方公里。'),
          1578: (4, 0.07, 'Area: estimate; the Sulu archipelago; Cliopatria 3.8 thousand km² (1529–1672).', '面积：估计值；苏禄群岛；Cliopatria 3.8千平方公里（1529—1672年）。'),
          1646: (20, 0.09, 'Area: estimate; with the coast of north-east Borneo gained from Brunei; Cliopatria 48 thousand km² (1673–1747) counts the whole claim.', '面积：估计值；含得自文莱之婆罗洲东北岸；Cliopatria 48千平方公里（1673—1747年）计其全部宣称。'),
          1735: (30, 0.12, 'Area: estimate; Cliopatria 68 thousand km² (1748–1829) includes the loosely held Bornean coast and Palawan.', '面积：估计值；Cliopatria 68千平方公里（1748—1829年）含松散控制之婆罗洲海岸与巴拉望。'),
          1808: (28, 0.15, 'Area: estimate; Cliopatria 67.9 thousand km² (1830–1876).', '面积：估计值；Cliopatria 67.9千平方公里（1830—1876年）。'),
          1851: (26, 0.14, 'Area: estimate; as before, Jolo occupied from 1876.', '面积：估计值，同前，1876年起霍洛被占。')},
    MAG: {1515: (10, 0.085, 'Area: estimate; the lower Pulangi valley and Illana Bay; Cliopatria\'s 106.5 thousand km² (1521–1608) covers all south-western Mindanao.', '面积：估计值；普朗伊河下游河谷与伊拉纳湾；Cliopatria 106.5千平方公里（1521—1608年）覆盖棉兰老西南全部。'),
          1619: (25, 0.15, 'Area: estimate; the lower and upper valleys united under Kudarat, with the coasts to Sarangani and Davao; Iranun and Buayan vassals not counted.', '面积：估计值；库达拉特统一上下游河谷，并及萨兰加尼与达沃沿岸；伊拉农与布瓦延藩属不计。'),
          1671: (18, 0.13, 'Area: estimate; the valley and coasts under Kudarat\'s successors.', '面积：估计值；库达拉特后继者所治之河谷与沿岸。'),
          1748: (12, 0.11, 'Area: estimate; the lower valley and the coasts; Cliopatria gives only the Cotabato area (0.4 thousand km², 1612–1852).', '面积：估计值；下游河谷与沿岸；Cliopatria仅计哥打巴托一带（0.4千平方公里，1612—1852年）。')},
    BUA: {1596: (7, 0.06, 'Area: estimate; the upper Pulangi valley with its port on Sarangani Bay; not in Cliopatria.', '面积：估计值；普朗伊河上游河谷及萨兰加尼湾之港；Cliopatria无此实体。'),
          1648: (6.5, 0.07, 'Area: estimate; as before.', '面积：估计值，同前。'),
          1875: (8, 0.08, 'Area: estimate; the Cotabato basin under Datu Uto\'s direct rule.', '面积：估计值；拿督乌托直辖之哥打巴托盆地。'),
          1887: (7.5, 0.075, 'Area: estimate; the lands left after the Spanish forts and Datu Piang\'s defection.', '面积：估计值；西班牙筑堡与拿督皮昂背叛后所余之地。')},
    BAN: {1526: (25, 0.14, 'Area: estimate; the Barito and Martapura basins; Cliopatria\'s Sultanate of Banjar (1526–1858) is 39.2 thousand km².', '面积：估计值；巴里托河与马塔普拉河流域；Cliopatria之班贾尔苏丹国（1526—1858年）为39.2千平方公里。'),
          1595: (39.2, 0.25, 'Area: Cliopatria 39.2 thousand km²; the dependent states of southern Borneo (Kotawaringin, Sukadana, Paser, Kutai) not counted.', '面积：Cliopatria 39.2千平方公里；婆罗洲南部之属国（哥打瓦林因、苏卡达纳、帕塞尔、古泰）不计。'),
          1663: (36, 0.24, 'Area: estimate; divided between the two courts in the civil war.', '面积：估计值；内战中分属二廷。'),
          1679: (38, 0.26, 'Area: estimate; Cliopatria 39.2 thousand km².', '面积：估计值；Cliopatria 39.2千平方公里。'),
          1734: (39, 0.3, 'Area: estimate; Cliopatria 39.2 thousand km².', '面积：估计值；Cliopatria 39.2千平方公里。'),
          1787: (33, 0.28, 'Area: estimate; the core lands left after the cessions of 1787.', '面积：估计值；1787年割让后所余之核心地区。')},
    KUT: {1300: (3.8, 0.03, 'Area: estimate; the Mahakam delta round Kutai Lama.', '面积：估计值；古泰拉马周围之马哈坎河三角洲。'),
          1545: (5, 0.042, 'Area: estimate; the lower Mahakam; Cliopatria\'s Kutai Kingdom (1648–1733) is 6.8 thousand km².', '面积：估计值；马哈坎河下游；Cliopatria之古泰王国（1648—1733年）为6.8千平方公里。'),
          1635: (12, 0.06, 'Area: estimate; with the Martapura lands of the middle Mahakam; Cliopatria 6.8 thousand km².', '面积：估计值；含马哈坎河中游之马塔普拉故地；Cliopatria 6.8千平方公里。'),
          1735: (15, 0.07, 'Area: estimate; Cliopatria\'s Sultanate of Kutai Kartanegara (1734–1845) is 6.8 thousand km².', '面积：估计值；Cliopatria之古泰卡塔内加拉苏丹国（1734—1845年）为6.8千平方公里。'),
          1780: (20, 0.11, 'Area: estimate; with Samarinda and the upper Mahakam; population about 100,000 in 1853 (idwiki).', '面积：估计值；含三马林达与马哈坎河上游；人口1853年约十万（印尼文维基）。')},
    SAM: {1631: (3, 0.028, 'Area: estimate; the Sambas and Paloh rivers; Cliopatria\'s Sultanate of Sambas (1619–1821) is 5.8 thousand km².', '面积：估计值；三发河与帕洛河；Cliopatria之三发苏丹国（1619—1821年）为5.8千平方公里。'),
          1732: (6, 0.04, 'Area: estimate; from Tanjung Datuk to the Duri river and inland to Montrado; Cliopatria 5.8 thousand km².', '面积：估计值；自丹戎达图至杜里河，内及打劳鹿；Cliopatria 5.8千平方公里。'),
          1776: (4.5, 0.035, 'Area: estimate; the mining districts held by the kongsis not counted.', '面积：估计值；诸公司所据之矿区不计。'),
          1818: (4.2, 0.04, 'Area: estimate; as before.', '面积：估计值，同前。')},
    PON: {1771: (2, 0.012, 'Area: estimate; the river junction and the lower Kapuas; Cliopatria\'s Pontianak Kadriyah Sultanate (1772–1827) is 4.1 thousand km².', '面积：估计值；河流交汇处与卡普阿斯河下游；Cliopatria之坤甸卡德里亚苏丹国（1772—1827年）为4.1千平方公里。')},
    RAJ: {1841: (5, 0.05, 'Area: Cliopatria\'s Kingdom of Sarawak 5.0 thousand km² (1842–1858), the Sarawak river districts.', '面积：Cliopatria之砂拉越王国5.0千平方公里（1842—1858年），砂拉越河流域诸区。'),
          1846: (5.2, 0.06, 'Area: Cliopatria 5.0 thousand km² (1842–1858) and 13.8 (1859–1867), with the Saribas and Skrang districts (1853) and the Rajang (1861).', '面积：Cliopatria 5.0千平方公里（1842—1858年）与13.8（1859—1867年），含沙里巴斯与斯克朗诸区（1853年）及拉让河（1861年）。'),
          1868: (65, 0.25, 'Area: Cliopatria 50.8 (1868–1869) and 80.3 thousand km² (1870–1889), with the Baram (1882) and Trusan (1884).', '面积：Cliopatria 50.8（1868—1869年）与80.3千平方公里（1870—1889年），含巴兰（1882年）与特鲁桑（1884年）。')},
    LAN: {1777: (4, 0.02, 'Area: estimate; the mines and settlements round Mandor; not in Cliopatria.', '面积：估计值；东万律周围之矿区与聚落；Cliopatria无此实体。'),
          1795: (5, 0.025, 'Area: estimate; as before.', '面积：估计值，同前。'),
          1823: (4.8, 0.022, 'Area: estimate; as before.', '面积：估计值，同前。')},
    HES: {1776: (4, 0.032, 'Area: estimate; the gold districts round Montrado; not in Cliopatria.', '面积：估计值；打劳鹿周围之金矿区；Cliopatria无此实体。'),
          1808: (6, 0.052, 'Area: estimate; with Larah, Lumar, Seminis and Pamangkat.', '面积：估计值；含拉腊、卢马尔、塞米尼斯与邦戛。'),
          1823: (5.5, 0.045, 'Area: estimate; after Santiaogou\'s departure to Sepang and Pamangkat.', '面积：估计值；三条沟迁往昔邦与邦戛之后。')}}
if not A7:
    TABLE[SWK] = {1599: (3, 0.02, 'Area: estimate; the Sarawak river and Santubong; not in Cliopatria.', '面积：估计值；砂拉越河与山都望；Cliopatria无此实体。')}
MSRC = {BRU: 'cliopatria;enwiki', SUL: 'cliopatria;enwiki', MAG: 'cliopatria;enwiki', BUA: 'enwiki', BAN: 'cliopatria;enwiki', KUT: 'cliopatria;idwiki',
        SAM: 'cliopatria;idwiki', PON: 'cliopatria;enwiki', RAJ: 'cliopatria;enwiki', LAN: 'enwiki', HES: 'enwiki', SWK: 'enwiki'}
for pid in B9:
    for sid, s, e in ph_rows(pid):
        a, p, en, zh = TABLE[pid][s]
        acert = 'probable' if pid == RAJ else 'disputed'
        M(sid, a, s + 10, 'estimate', MSRC[pid], acert, p, s + 10, 'estimate', 'enwiki', 'disputed', en + ' ' + VAS[0] + ' ' + POPS[0], zh + VAS[1] + POPS[1])
for pid in OLD:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 10. exclusions (§2a)
XR = {}
XR['lanao'] = d.add_exclusion(name_en='Confederate States of Lanao (Pat a Pangampong sa Ranao)', name_zh='拉瑙联合邦（拉瑙四国）', start=1616, end=1904, region_id=SEA, outcome='defer', related_polity_id=MAG, source='enwiki',
    reason_en='S3-G02-B9 (S142), S128 C120 (screened as an add under I5 v1.12): the four Maranao states (pangampong) of Bayabao, Masiu, Unayan and Balo-i round Lake Lanao, which seceded from Maguindanao when Kudarat took the throne (1616) and resisted Spain (1639–1640) and the Americans (to 1906). The articles read describe sixteen royal houses, forty-three sultans and an agama court, but also a "segmentary society" of autonomous towns without a centralised authority, and name no council, war or treaty of the confederation as a unit; the "legislative confederation" may be a modern framing. Whether it had standing common institutions acting externally (step 1) could not be decided without Saber, Madale or Mednick: deferred to the region close.',
    reason_zh='S3-G02-B9（S142），S128 C120（筛选时依I5 v1.12列为增补）：拉瑙湖周围马拉瑙四国（巴亚堡、马西乌、乌纳延、巴洛伊），库达拉特即位（1616年）时脱离马京达瑙，先后抵抗西班牙（1639—1640年）与美国（至1906年）。所读条目记有十六王室、四十三苏丹与宗教法庭，然亦称其为无中央权威之自治城镇“分节社会”，未记联合邦作为整体之会议、战争或条约；“立法联合邦”之称或出今人。其是否有对外行事之常设共同机构（第一步）非读萨贝尔、马达勒或梅德尼克不能定：暂缓至区域收尾。')
XR['sukadana'] = d.add_exclusion(name_en='Sukadana (Tanjungpura, Matan) and Mempawah', name_zh='苏卡达纳（丹戎布拉、马坦）与门帕瓦', start=1550, end=1787, start_precision='circa', region_id=SEA, outcome='defer', related_polity_id=BAN, source='enwiki',
    reason_en='S3-G02-B9 (S142), S128 C122: the West Bornean kingdoms of Tanjungpura (Sukadana, later Matan; Islamic from c. 1550, conquered by Mataram 1622, claimed by Banjar and Banten, whose claim passed to the VOC in 1778) and Mempawah (under Opu Daeng Menambun from 1740, conquered by Pontianak with the VOC in 1787). The enwiki articles give genealogical dates and long periods under Mataram, Banjar or Banten without a source for their independence: deferred to the region close. Cliopatria counts the Sultanates of Sukadana and Mempawah 1619–1833 and 1619–1827.',
    reason_zh='S3-G02-B9（S142），S128 C122：西婆罗洲之丹戎布拉王国（苏卡达纳，后称马坦；约1550年伊斯兰化，1622年为马打兰所征服，班贾尔与万丹皆有宣称，万丹之宣称1778年移交荷兰东印度公司）与门帕瓦（1740年起由欧普·达恩·梅南本治理，1787年为坤甸偕公司所征服）。英文维基条目所给为世系年代，且长期在马打兰、班贾尔或万丹之下，其独立无出处：暂缓至区域收尾。Cliopatria计苏卡达纳与门帕瓦苏丹国为1619—1833年与1619—1827年。')
XR['eastborneo'] = d.add_exclusion(name_en='Bulungan, Berau, Paser and Sambaliung', name_zh='布伦干、贝劳、帕塞尔与桑巴里翁', start=1700, end=1850, start_precision='circa', region_id=SEA, outcome='defer', related_polity_id=KUT, source='enwiki;idwiki',
    reason_en='S3-G02-B9 (S142), S128 C124: the East Bornean states — Paser (a sultanate from 1703, a dependency of Banjar ceded on paper to the VOC in 1787), Berau (a vassal of Kutai, split into Gunung Tabur and Sambaliung in the 1810s, conquered by the Dutch in 1834) and Bulungan (a sultanate from 1731 under Berau, independent of Berau after Sulu\'s raid of 1789 and in Sulu\'s sphere until 1855, under Dutch contract from 1850). Bulungan 1789–1850 is the likeliest add, but its independence from Sulu and its ruler list could not be checked: deferred to the region close.',
    reason_zh='S3-G02-B9（S142），S128 C124：东婆罗洲诸国——帕塞尔（1703年起为苏丹国，班贾尔之属国，1787年纸面上割予荷兰东印度公司）、贝劳（古泰之藩属，1810年代分为古农塔布尔与桑巴里翁，1834年为荷兰所征服）与布伦干（1731年起为苏丹国，属贝劳，1789年苏禄袭掠后脱离贝劳，至1855年在苏禄势力范围内，1850年起与荷兰订约）。布伦干1789—1850年最可能增补，然其相对苏禄之独立与君主名录未能核查：暂缓至区域收尾。')
XR['santiaogou'] = d.add_exclusion(name_en='Santiaogou kongsi (Samtiaokioe)', name_zh='三条沟公司', start=1822, end=1854, region_id=SEA, outcome='i2_t1', related_polity_id=HES, source='enwiki',
    reason_en='S3-G02-B9 (S142), S128 C127: a member of the Heshun from 1776 (recorded with it, I5 v1.12 step 2), which left Montrado in 1822 for Sepang and Pamangkat under the protection of the sultan of Sambas and the Dutch, fought beside them against Dagang, signed Tobias\'s treaty (1823), paid the Dutch 10 taels of gold a year for Sepang and was renamed by the Dutch magistrate (1851–1853); from 1822 a Dutch and Sambas client (T1), not a polity of its own; its miners moved to Sarawak (to 1857).',
    reason_zh='S3-G02-B9（S142），S128 C127：1776年起为和顺成员（随之记录，I5 v1.12第二步），1822年离打劳鹿迁往昔邦与邦戛，受三发苏丹与荷兰保护，与之并肩对抗大港，签托比亚斯之约（1823年），每年为昔邦向荷兰纳金十两，并由荷兰长官改名（1851—1853年）；1822年起为荷兰与三发之附从（T1），非独立政权；其矿工迁往砂拉越（至1857年）。')
XR['kengwei'] = d.add_exclusion(name_en='Kengwei kongsi', name_zh='坑尾公司', start=1776, end=1839, region_id=SEA, outcome='i5_v3', related_polity_id=HES, source='enwiki',
    reason_en='S3-G02-B9 (S142), S128 C127: a member of the Heshun from 1776 to its absorption by Dagang (1839), fighting within the federation\'s quarrels and signing the federation\'s treaties (1823); no war or treaty of its own outside the federation (I5 V3; enwiki redirects "Heshun Confederation" to its article).',
    reason_zh='S3-G02-B9（S142），S128 C127：1776年起为和顺成员，至1839年为大港所并，参与联邦内讧并签联邦之约（1823年）；联邦以外无己之战事或条约（I5 V3；英文维基将“和顺总厅”重定向至其条目）。')
XR['tayan'] = d.add_exclusion(name_en='Tayan under Wu Yuansheng\'s house', name_zh='吴元盛家族治下之戴燕', start=1783, end=1855, start_precision='circa', end_precision='circa', region_id=SEA, outcome='defer', related_polity_id=LAN, source='zhwiki',
    reason_en='S3-G02-B9 (S142): zhwiki "兰芳共和国" records that Wu Yuansheng, Luo Fangbo\'s former chief, killed the king of Tayan on the Kapuas (1783) and was made king by its people, the throne passing for about seventy years through his wife, son and grandson. No independent account, date of its end or relation to Lanfang and Pontianak could be read: deferred to the region close.',
    reason_zh='S3-G02-B9（S142）：中文维基“兰芳共和国”载罗芳伯旧上司吴元盛杀卡普阿斯河畔戴燕之王（1783年），为其民所立为王，王位经其妻、子、孙传约七十年。未读到独立记述、其终止年代及其与兰芳、坤甸之关系：暂缓至区域收尾。')
if A7:
    XR['swk'] = d.add_exclusion(name_en='Sultanate of Sarawak (Sultan Tengah)', name_zh='砂拉越苏丹国（登加苏丹）', start=1599, end=1641, region_id=SEA, outcome='i5_v1', related_polity_id=BRU, source='enwiki',
        reason_en='S3-G02-B9 (S142) D7 a: removed from the data (legacy P00814). Sultan Tengah, a prince of Brunei, was appointed sultan of the frontier province of Sarawak by his brother Sultan Abdul Jalilul Akbar (1599) to settle his rival claim (Salasilah Raja-Raja Brunei, via enwiki); no succession of its own followed (after his death in 1641 Brunei governed Sarawak through four datu), and no war or treaty of its own is recorded beyond the sultan\'s marriage alliances. An office conferred by the overlord fails V1 (as Kalmyk 1724); the province stayed part of Brunei.',
        reason_zh='S3-G02-B9（S142）D7 a：自数据中移除（旧P00814）。文莱王子登加苏丹为其兄阿卜杜勒·贾利卢尔·阿克巴苏丹任为边地砂拉越之苏丹（1599年）以平息其争位（《文莱诸王世系》，据英文维基）；其后无己之继承（1641年其卒后文莱经四达图治砂拉越），除苏丹之联姻外无己之战事或条约记载。宗主所授之职不合V1（如1724年之卡尔梅克）；该省仍属文莱。')

# ------------------------------------------------------------------ 11. flags (§7c, strict; rows in notes/review/S3-G02-flag-check.csv)
d.add_flag(RAJ, start=1848, end=1870, commons_file='Raj of Sarawak (1848) Merchant flag (1870).svg', evidence='attested', source='enwiki',
           name_en='Flag of Sarawak', name_zh='砂拉越旗', certainty='certain',
           note_en='Yellow with a cross divided black and red, first flown on 21 September 1848 (Commons file description; enwiki "Flag of Sarawak"); after 1870 kept as the merchant flag.',
           note_zh='黄底，黑红二分之十字，1848年9月21日首次升起（维基共享资源文件说明；英文维基“砂拉越旗”）；1870年后保留为商船旗。')
d.add_flag(RAJ, start=1870, end=1888, commons_file='Flag of Sarawak (1870–1946).svg', evidence='attested', source='enwiki',
           name_en='Flag of Sarawak', name_zh='砂拉越旗', certainty='certain',
           note_en='The flag of 1848 with a crown at the centre, the government flag from 1870 (Commons file description; enwiki "Flag of Sarawak").',
           note_zh='1848年之旗中央加王冠，1870年起为政府旗（维基共享资源文件说明；英文维基“砂拉越旗”）。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-13)
d.set_crosswalk(BRU, 'Sultanate of Brunei', relation='same', wikidata='Q887803', note_en='Snapshots 1363–1889 (4.8 to 230.9 thousand km²; the shapes of 1492–1628 include Sulu, Luzon and claims), with later snapshots (1987–2024) that belong to Brunei Darussalam', note_zh='快照1363—1889年（4.8至230.9千平方公里；1492—1628年之形状含苏禄、吕宋与宣称），另有属于文莱达鲁萨兰国之晚期快照（1987—2024年）', source='cliopatria')
d.set_crosswalk(SUL, 'Sultanate of Sulu', relation='same', wikidata='Q422065', note_en='Snapshots 1459–1879, 1.8 to 68.3 thousand km² (North Borneo from 1673)', note_zh='快照1459—1879年，1.8至68.3千平方公里（1673年起含北婆罗洲）', source='cliopatria')
d.set_crosswalk(MAG, 'Sultanate of Maguindanao', relation='same', wikidata='Q248572', note_en='Snapshots 1521–1852: 106.5 thousand km² (1521–1608), then only the Cotabato area (0.4)', note_zh='快照1521—1852年：106.5千平方公里（1521—1608年），其后仅哥打巴托一带（0.4）', source='cliopatria')
d.set_crosswalk(BAN, 'Sultanate of Banjar', relation='same', wikidata='Q1660566', note_en='Snapshots 1526–1859, 39.2 thousand km²; Cliopatria runs past the end of 1787 to the abolition', note_zh='快照1526—1859年，39.2千平方公里；Cliopatria延至废除，晚于1787年之终止', source='cliopatria')
d.set_crosswalk(KUT, 'Kutai Kingdom', relation='same', wikidata='Q1794655', note_en='Snapshots 1648–1733, 6.8 thousand km²; continued as the Sultanate of Kutai Kartanegara (1734–1845)', note_zh='快照1648—1733年，6.8千平方公里；续为古泰卡塔内加拉苏丹国（1734—1845年）', source='cliopatria')
d.set_crosswalk(KUT, 'Sultanate of Kutai Kartanegara', relation='same', wikidata='Q1794655', note_en='Snapshots 1734–1845, 6.8 thousand km²', note_zh='快照1734—1845年，6.8千平方公里', source='cliopatria')
d.set_crosswalk(SAM, 'Sultanate of Sambas', relation='same', wikidata='Q3109927', note_en='Snapshots 1619–1821, 5.8 thousand km²', note_zh='快照1619—1821年，5.8千平方公里', source='cliopatria')
d.set_crosswalk(PON, 'Pontianak Kadriyah Sultanate', relation='same', wikidata='Q3048747', note_en='Snapshots 1772–1827, 4.1 thousand km²; Cliopatria runs past the end of 1779', note_zh='快照1772—1827年，4.1千平方公里；Cliopatria晚于1779年之终止', source='cliopatria')
d.set_crosswalk(RAJ, 'Kingdom of Sarawak', relation='same', wikidata='Q1658411', note_en='Snapshots 1842–1946, 5.0 to 128.4 thousand km²; Cliopatria runs past the protectorate of 1888', note_zh='快照1842—1946年，5.0至128.4千平方公里；Cliopatria晚于1888年之保护国', source='cliopatria')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #18 Benin 1440–1600
#     (a regional power); for the region Malacca, Johor, Aceh, Gowa and Ternate.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice and swidden farming, iron tools, boats and swivel guns: the ordinary technology of the archipelago.', '水稻与刀耕火种、铁器、舟船与回旋炮：群岛之通行技术。')
SOC = g('C', 'Nobles, freemen and slaves under adat and sharia; no relief beyond the ordinary.', '依习俗与教法分贵族、自由民与奴隶；赈济未逾常例。')
SOCL = g('C', L + 'customary obligations.', LZ + '习俗之义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov, tech=TECH):
    return CC(econ, mil, cult, gov, tech=tech, soc=SOCL)
KONG_SOC = g('B', 'Brotherhood kongsi shares, mutual aid and schools for members.', '公司兄弟股份、互助与会员子弟之学校。')
RT = {}
RT[BRU] = {1368: LL(g('B', 'Camphor and forest produce traded to China; Ming tribute missions.', '樟脑与林产输华；入明朝贡。'), g('C', 'Recovering from the Sulu sack of 1369.', '自1369年苏禄劫掠中恢复。'),
                    g('C', 'A new Muslim court with Chinese ties.', '与华人有往来之新穆斯林宫廷。'), g('C', 'A sultan and his wazir.', '苏丹与大臣。')),
           1485: CC(g('B', 'Entrepôt of the Borneo and Philippine trade after Malacca fell.', '马六甲陷落后婆罗洲与菲律宾贸易之商埠。'), g('B', 'Fleets that set up Maynila and held the coasts of Borneo.', '其舰队立马尼拉并控制婆罗洲沿岸。'),
                    g('B', 'Spread of Islam to Sulu and Luzon; stone-walled capital.', '伊斯兰教传至苏禄与吕宋；石城都城。'), g('B', 'Wazir and nobles governing a coastal empire.', '大臣与贵族治理沿海帝国。')),
           1578: CC(g('B', 'Trade with Manila and the Chinese junks continued.', '与马尼拉及华人帆船之贸易延续。'), g('C', 'Capital taken by Spain (1578); Luzon lost.', '都城为西班牙所占（1578年）；失吕宋。'),
                    g('B', 'Malay letters and the Brunei legal code.', '马来文献与文莱法典。'), g('C', 'Royal quarrels; Sulu breaks away.', '王室纷争；苏禄脱离。')),
           1660: CC(g('C', 'Trade disrupted by the war.', '贸易为战争所扰。'), g('C', 'Civil war won with Sulu\'s help.', '借苏禄之助赢得内战。'),
                    g('C', 'Court culture maintained.', '宫廷文化维持。'), g('D', 'Two rival sultans at war.', '二苏丹交战。')),
           1673: CC(g('C', 'Brunei pitis coinage; reduced trade.', '文莱铜币；贸易缩减。'), g('C', 'Lost the north-east coast to Sulu.', '失东北岸于苏禄。'),
                    g('B', 'The Salsilah Raja-Raja Berunai written.', '撰《文莱诸王世系》。'), g('C', 'A water capital over semi-autonomous rivers.', '水上都城，诸河半自治。')),
           1740: CC(g('C', 'Antimony and forest produce; the junk trade.', '锑与林产；帆船贸易。'), g('C', 'Failed attempt on Manila\'s lands (1769).', '图复马尼拉故地未成（1769年）。'),
                    g('B', 'The Batu Tarsilah and Malay court letters.', '《世系碑》与马来宫廷文书。'), g('C', 'Disputed successions; autonomous river chiefs.', '继承之争；诸河首领自主。')),
           1841: CC(g('C', 'Revenue lost with the ceded districts.', '割地而失收入。'), g('D', 'Capital taken by the British (1846).', '都城为英国所占（1846年）。'),
                    g('C', 'Court culture continued.', '宫廷文化延续。'), g('C', 'Ministers killed; territory sold off piecemeal.', '大臣被杀；土地零星出让。'))}
RT[SUL] = {1450: LL(g('B', 'Pearl and trepang port on the China route.', '中国航线上之珍珠与海参港。'), g('C', L + 'local wars of the datu.', LZ + '达图之地方战事。'),
                    g('B', 'Islamic law and the sultanate founded at Buansa.', '布安萨所立之苏丹国与伊斯兰法。'), g('C', 'Sultan and datu under Brunei\'s overlordship.', '文莱宗主下之苏丹与达图。')),
           1578: CC(g('B', 'Trade with China and the Spanish ports.', '与中国及西班牙诸港贸易。'), g('B', 'Raids on the Visayas; resisted Spanish attacks.', '袭米沙鄢；抵御西班牙之攻击。'),
                    g('C', 'Court Islam and Malay letters.', '宫廷伊斯兰教与马来文献。'), g('C', 'Segmentary state of datu.', '达图之分节国家。')),
           1646: CC(g('B', 'Jolo the entrepôt of the Sulu Sea.', '霍洛为苏禄海之商埠。'), g('B', 'Won the north-east coast of Borneo; fought Maguindanao.', '取婆罗洲东北岸；与马京达瑙交战。'),
                    g('C', 'Islamic learning and tarsila genealogies.', '伊斯兰学术与世系谱。'), g('C', 'Ruma bichara of datu around the sultan.', '苏丹周围之达图议事会。')),
           1735: CC(g('B', 'Trepang, pearls and slaves for the China tea trade.', '海参、珍珠与奴隶以供对华茶叶贸易。'), g('B', 'Raiding fleets across the Sulu and Celebes seas.', '袭掠船队遍及苏禄海与苏拉威西海。'),
                    g('B', 'Azim ud-Din I\'s law code and Arabic learning.', '阿齐姆丁一世之法典与阿拉伯学术。'), g('C', 'Sultans deposed and restored; datu autonomy.', '苏丹屡废屡立；达图自主。')),
           1808: CC(g('B', 'Jolo\'s trade with British and Chinese ships.', '霍洛与英国及华人船只之贸易。'), g('C', 'Raids ended by Spanish steamers (1848).', '袭掠为西班牙汽船所止（1848年）。'),
                    g('C', 'Court Islam; the house of Kiram.', '宫廷伊斯兰教；基拉姆家族。'), g('C', 'Strong datu, weak sultans.', '达图强而苏丹弱。'))}
if not A1:
    RT[SUL][1851] = CC(g('C', 'Trade shifting to the Chinese junks.', '贸易转赖华人帆船。'), g('C', 'Could not stop the occupation of Jolo (1876).', '未能阻西班牙占领霍洛（1876年）。'),
                       g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Court moved to Maimbung.', '王廷迁至迈姆邦。'))
RT[MAG] = {1515: LL(g('C', 'Rice, wax and slaves of the Cotabato valley.', '哥打巴托河谷之米、蜡与奴隶。'), g('C', 'Defeated Figueroa\'s expedition (1596).', '败菲格罗亚之远征（1596年）。'),
                    g('C', 'Islam brought by Kabungsuwan.', '卡本苏安所传之伊斯兰教。'), g('C', 'Rotating rule of Maguindanaon and Iranun princes.', '马京达瑙与伊拉农王子轮流为君。')),
           1619: CC(g('B', 'Royal wax monopoly, shahbandars and open harbours.', '王室蜡专营、港务官与开放港口。'), g('B', 'Held Spain to a peace (1645) with Ternate\'s help.', '得德那第之助迫西班牙讲和（1645年）。'),
                    g('B', 'Kudarat\'s court and the spread of Islam in Mindanao.', '库达拉特之宫廷与伊斯兰教在棉兰老之传布。'), g('B', 'Kudarat united the valley and the coasts.', '库达拉特统一河谷与沿岸。')),
           1671: CC(g('B', 'Trade expeditions to Ternate, Manila and Batavia.', '赴德那第、马尼拉与巴达维亚之贸易船队。'), g('C', 'Wars with Sulu; Palawan ceded.', '与苏禄交战；割巴拉望。'),
                    g('C', 'Court Islam; Dampier\'s description.', '宫廷伊斯兰教；丹皮尔之记述。'), g('C', 'Succession wars between rival seats.', '诸都之继承战。')),
           1748: CC(g('C', 'Trade narrowed to the lower valley.', '贸易缩至下游河谷。'), g('C', 'Iranun raids; no major wars of the sultan.', '伊拉农人之袭掠；苏丹无大战。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Weak sultans; Buayan rising.', '苏丹势弱；布瓦延兴起。'))}
RT[BUA] = {1596: LL(g('C', 'Rice of the upper valley.', '上游河谷之米。'), g('B', 'Repulsed Spain (1596); raids on the Visayas and Luzon.', '击退西班牙（1596年）；袭米沙鄢与吕宋。'),
                    g('C', L + 'rajah\'s court.', LZ + '王廷。'), g('C', 'A confederacy with Cotabato and Tamontaka.', '与哥打巴托及塔蒙塔卡结盟。')),
           1648: LL(g('C', L + 'rice and forest produce.', LZ + '米与林产。'), g('C', L + 'under Maguindanao.', LZ + '居马京达瑙之下。'),
                    g('C', L + 'tarsila.', LZ + '世系谱。'), g('C', L + 'vassal sultanates of the upper valley.', LZ + '上游河谷之藩属苏丹国。')),
           1875: CC(g('C', 'Rice and slaves sold through Sarangani.', '经萨兰加尼出售之米与奴隶。'), g('B', 'Resisted Spain with Sulu firearms.', '以苏禄火器抗西班牙。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Datu Uto over a web of vassal datu.', '拿督乌托统辖众藩属拿督。'))}
if not A2:
    RT[BUA][1887] = CC(g('C', 'Granaries closed in famine.', '饥荒中闭仓。'), g('C', 'Datu Ali\'s war against the Americans.', '拿督阿里抗美之战。'),
                       g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('D', 'Datu Piang\'s defection split the realm.', '拿督皮昂背叛使国分裂。'))
RT[BAN] = {1526: LL(g('C', 'River trade of the Barito.', '巴里托河贸易。'), g('C', L + 'expeditions to the coasts.', LZ + '远征沿岸。'),
                    g('C', 'Islam adopted; the Hikayat Banjar tradition.', '皈依伊斯兰教；《班贾尔纪》之传统。'), g('C', 'A sultan over dependent coastal states.', '苏丹统辖沿海属国。')),
           1595: CC(g('B', 'The pepper port of southern Borneo.', '婆罗洲南部之胡椒港。'), g('B', 'Beat off the VOC (1633).', '击退荷兰东印度公司（1633年）。'),
                    g('C', 'Court culture at Kayu Tangi.', '卡尤坦吉之宫廷文化。'), g('B', 'Overlord of Kotawaringin, Sukadana, Paser and Kutai.', '哥打瓦林因、苏卡达纳、帕塞尔与古泰之宗主。')),
           1663: CC(g('C', 'Trade disrupted by war.', '贸易为战争所扰。'), g('C', 'Civil war decided by Dutch support.', '内战因荷兰之助而定。'),
                    g('C', 'Court culture.', '宫廷文化。'), g('D', 'Two courts at war.', '二廷交战。')),
           1679: CC(g('B', 'Pepper under VOC contracts.', '依公司之约输出胡椒。'), g('C', 'No major wars.', '无重大战事。'),
                    g('C', 'Court culture.', '宫廷文化。'), g('C', 'Co-rulers and panembahan; VOC influence.', '共治之君与帕内巴汉；公司影响。')),
           1734: CC(g('B', 'Pepper and diamonds.', '胡椒与钻石。'), g('C', 'Bugis invasions repelled with VOC help.', '借公司之助击退武吉斯人入侵。'),
                    g('B', 'Muhammad Arsyad al-Banjari\'s Islamic learning.', '穆罕默德·阿尔沙德·班贾里之伊斯兰学术。'), g('C', 'Usurping house dependent on the VOC.', '篡位之家族依赖公司。'))}
if not A3:
    RT[BAN][1787] = CC(g('C', 'Pepper and diamonds; ceded lands.', '胡椒与钻石；割地。'), g('C', 'No major wars.', '无重大战事。'),
                       g('B', 'Al-Banjari\'s school at Martapura.', '班贾里于马塔普拉之学派。'), g('C', 'A fief of the VOC on paper.', '纸面上为公司封地。'))
RT[KUT] = {1545: LL(g('C', 'River trade of the Mahakam delta.', '马哈坎河三角洲贸易。'), g('C', L + 'local wars.', LZ + '地方战事。'),
                    g('C', 'Conversion of the court to Islam.', '宫廷皈依伊斯兰教。'), g('C', 'A king (aji) at Kutai Lama.', '古泰拉马之国王（阿吉）。')),
           1635: CC(g('C', 'Forest produce and gold of the Mahakam.', '马哈坎河之林产与黄金。'), g('B', 'Conquered the old kingdom of Martapura.', '征服马塔普拉古国。'),
                    g('C', 'Court Islam; the Salasilah tradition.', '宫廷伊斯兰教；世系传统。'), g('C', 'One kingdom over the Mahakam basin.', '统一马哈坎河流域之王国。')),
           1735: CC(g('C', 'Bugis trade at Samarinda.', '三马林达之武吉斯贸易。'), g('C', 'Fought the VOC beside Wajo.', '助瓦焦抗公司。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Regency and a disputed succession.', '摄政与继承之争。')),
           1780: CC(g('B', 'Coal, forest produce and the Samarinda trade.', '煤、林产与三马林达贸易。'), g('C', 'Repulsed Murray (1844).', '击退默里（1844年）。'),
                    g('C', 'The Erau festival and court letters.', '埃劳节与宫廷文书。'), g('C', 'A sultan with ministers at Tenggarong.', '登加龙之苏丹与大臣。'))}
if not A4:
    RT[KUT][1300] = LL(g('C', L + 'river trade.', LZ + '河流贸易。'), g('C', L + 'local wars.', LZ + '地方战事。'), g('C', L + 'Hindu kingship.', LZ + '印度教王权。'), g('C', L + 'a king at Kutai Lama.', LZ + '古泰拉马之王。'))
RT[SAM] = {1631: LL(g('C', 'Pepper and gold of the Sambas river.', '三发河之胡椒与黄金。'), g('C', L + 'no wars recorded.', LZ + '无战事记载。'),
                    g('C', 'Islam with Brunei ties.', '与文莱相连之伊斯兰教。'), g('C', 'A sultan of a new house.', '新家族之苏丹。')),
           1732: CC(g('B', 'Gold of Montrado worked by Chinese miners.', '华人矿工所采打劳鹿之金。'), g('C', 'No major wars.', '无重大战事。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Widest territory under the sultan.', '苏丹治下疆域最广。')),
           1776: CC(g('C', 'Gold revenue lost to the kongsis.', '黄金收入为诸公司所夺。'), g('B', 'A fleet that took British ships.', '劫英国船只之舰队。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Kongsis governing the mining districts.', '诸公司自治矿区。'))}
if not A5:
    RT[SAM][1818] = CC(g('C', 'Trade under a Dutch post.', '荷兰站下之贸易。'), g('C', 'No wars of its own.', '无己之战事。'),
                       g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Sultans contending with the Dutch post.', '苏丹与荷兰站相争。'))
RT[PON] = {1771: LL(g('C', 'A new river-junction port.', '河流交汇处之新港。'), g('C', L + 'alliances rather than wars.', LZ + '以同盟而非战争。'),
                    g('C', 'Hadhrami sayyid court; Jami mosque.', '哈德拉毛赛义德之宫廷；大清真寺。'), g('C', 'A founder\'s new sultanate.', '创立者之新苏丹国。'))}
RT[RAJ] = {1846: CC(g('C', 'Antimony and sago; debts.', '锑与西米；负债。'), g('B', 'Suppressed the coastal raiders; crushed the 1857 rising.', '平沿海袭掠者；镇压1857年起事。'),
                    g('C', 'Missions and a Malay–English court.', '传教与马来—英语宫廷。'), g('B', 'Personal rule with Malay datu; written laws.', '与马来达图共行之亲政；成文法令。'), tech=g('B', 'Steamers, firearms and forts.', '汽船、火器与堡垒。')),
           1868: CC(g('B', 'Debts paid; pepper, gambier and Chinese settlers.', '偿清债务；胡椒、甘蜜与华人移民。'), g('B', 'Expanded to the Baram and Limbang.', '扩张至巴兰与林梦。'),
                    g('C', 'Schools and missions.', '学校与传教。'), g('B', 'Council Negri and a residency service.', '国家议会与驻扎官制度。'), tech=g('B', 'Steamers, firearms and forts.', '汽船、火器与堡垒。'))}
if not A6:
    RT[RAJ][1841] = RT[RAJ].pop(1846)
RT[LAN] = {1777: CC(g('B', 'Gold mining with a kongsi share system.', '以公司股份制采金。'), g('C', 'Militia wars with Malay and Dayak neighbours.', '民兵与马来、达雅克邻邦交战。'),
                    g('C', 'Hakka hall cults and a Chinese school.', '客家会馆祭祀与华文学校。'), g('B', 'Elected head and assembly.', '推选之首领与会议。'), soc=KONG_SOC),
           1795: CC(g('B', 'Gold, agriculture and trade via Pontianak.', '黄金、农业与经坤甸之贸易。'), g('C', 'Militia; no major wars.', '民兵；无重大战事。'),
                    g('C', 'Hall cults; the Lanfang annals.', '会馆祭祀；兰芳年册。'), g('B', 'Elected heads; tiered officers.', '推选之首领；分级官员。'), soc=KONG_SOC)}
if not A8:
    RT[LAN][1823] = CC(g('C', 'Mining declining.', '采矿衰落。'), g('C', 'Spared in the Kongsi Wars.', '公司战争中幸免。'),
                       g('C', 'Hall cults.', '会馆祭祀。'), g('C', 'Kapitans approved by the Dutch.', '经荷兰批准之甲必丹。'), soc=KONG_SOC)
RT[HES] = {1776: CC(g('B', 'Gold of Montrado with a kongsi share system.', '以公司股份制采打劳鹿之金。'), g('C', 'Wars with older kongsis and Malay chiefs.', '与旧公司及马来首领交战。'),
                    g('C', 'Temple cults and Hakka halls.', '庙会与客家会馆。'), g('B', 'Assembly hall electing headmen every four months.', '每四个月推选总长之总厅。'), soc=KONG_SOC),
           1808: CC(g('B', 'Gold, bazaars and trade to Singapore.', '黄金、市集与对新加坡之贸易。'), g('C', 'Wars between member kongsis.', '成员公司间之战。'),
                    g('C', 'Temple cults and Hakka halls.', '庙会与客家会馆。'), g('C', 'Factional headmen; Zhu Fenghua\'s bid for life tenure.', '派系之总长；朱凤华图终身任职。'), soc=KONG_SOC),
           1823: CC(g('B', 'Trade to Singapore bypassing the Dutch.', '绕过荷兰与新加坡贸易。'), g('B', 'Held off the Dutch for three decades.', '抗荷兰三十年。'),
                    g('C', 'Temple cults and Hakka halls.', '庙会与客家会馆。'), g('C', 'Dagang dominant in the assembly.', '大港主导总厅。'), soc=KONG_SOC)}
if not A7:
    RT[SWK] = {1599: LL(g('C', L + 'river trade.', LZ + '河流贸易。'), g('C', L + 'no wars recorded.', LZ + '无战事记载。'), g('C', 'Islam spread by Tengah.', '登加所传之伊斯兰教。'), g('C', 'A sultan and four datu.', '苏丹与四达图。'))}
RSRC = {BRU: 'enwiki;britannica_brunei', SUL: 'enwiki;worldstatesmen_phl', MAG: 'enwiki;worldstatesmen_phl', BUA: 'enwiki;worldstatesmen_phl', BAN: 'enwiki;idwiki',
        KUT: 'enwiki;idwiki', SAM: 'enwiki;idwiki', PON: 'enwiki;worldstatesmen_borneo', RAJ: 'enwiki;wright1967', LAN: 'enwiki;zhwiki', HES: 'enwiki;yuan2000_review', SWK: 'enwiki'}
for pid in B9:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in B9:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years: every span note of the batch in the standard form (standards v1.44; V46 asserted)
import nominal_labels
for pid in B9:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
