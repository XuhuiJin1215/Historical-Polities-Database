"""S224 — S3-G07-G1: the North Caucasus, c. 1440–1864 (East Europe, G batch: new polities only).
Adds (S217 screening, R4 a): the Shamkhalate of Tarki (C059; D1 a, D2 a), the Kaitag Utsmiate (C062), the Avar Khanate (C063), Kabardia (C064; D3 a),
the Gazikumukh Khanate (C085), the Derbent Khanate (C092; D4 a), the Caucasian Imamate (C094); tested and added: the Mekhtuli Khanate (C083; D6 a),
Akusha-Dargo (C070 test; D7 a), the Circassian Confederation of 1861–1864 (C095; D8 a).
Tests recorded: Sarir (D5 a, defer), the western Circassian principalities (C065, defer), the democratic Circassian tribes (C089, non_polity),
the free societies of Dagestan (C070, non_polity), the Tabasaran maysumate and qadiate (C069, defer), Lesser Kabarda (C064, non_polity),
the Mountainous Republic (C097, i3), the North Caucasian Emirate (C118, i3), Hasan Aga's Derbent (defer), the Kumyk principalities (defer).
PROPOSED 2026-11-19 (S224). Report notes/sessions/2026-11-19-S224-G07-G1.md. Template: changes/S223_G07_B6.py.
East Europe Rule R4 a (no significance filter in Dagestan and Circassia; free societies and democratic tribes non_polity unless a union has
standing common institutions acting externally, I5 v1.12) decides this batch (standards v1.52).

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Tarki start: 'a' c. 1448 (Girey-shamkhal, the first ruler of the continuous dated succession) | 'b' c. 1485 (the Great Soviet Encyclopedia:
     "formed at the end of the 15th century"; the shawkhal first named as ruler in the Persian record of 1485) | 'c' c. 1400 (the screening; Ali-bek).
  D2 Tarki end: 'a' 1800 (Mekhti II, confirmed by Paul I's charter of 1797, swore allegiance to the emperor on the Quran, 18 June 1800, and took a
     Russian general's rank) | 'b' 1813 (the Treaty of Gulistan) | 'c' 1776 (the shamkhal's first acceptance of Russian subjection, not held in practice).
  D3 Kabardia start: 'a' c. 1440 (the Mamluk chronicle al-'Uqud al-Jawhariyya names Kabarda's princes from the 1440s) | 'b' 1554 (Temryuk Idarovich,
     the first grand prince in the Russian records).
  D4 Derbent end: 'a' 1759 (Fath-Ali Khan of Quba took Derbent: Bakikhanov; the Georgian Encyclopedia; G06's Quba note) | 'b' 1765 (enwiki and ruwiki).
  D5 Sarir: 'a' recorded defer (only Wikipedia read; reigns known by floruits; Minorsky's Sharvan and Darband needed) | 'b' a polity c. 737–c. 1130.
  D6 Mekhtuli Khanate: 'a' a polity c. 1637–1818 | 'b' recorded i5_v3 (an appanage of the shamkhals' house).
  D7 Akusha-Dargo: 'a' a polity c. 1600–1819 (the qadi of Akusha as ruler, judge and commander: a standing common institution, I5 v1.12)
     | 'b' recorded non_polity with the other free societies.
  D8 Circassian Confederation: 'a' a polity 1861–1864 (the Parliament of Independence with its chairman, districts, law code and envoys)
     | 'b' recorded i1 (a wartime council of tribes, not a government).

Run from the repo root:  python changes/S224_G07_G1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S224')
DATE = '2026-11-19'
W = 'enwiki'
WR = 'enwiki;ruwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
RUS, OTT, CRI, SAF, AFS, QUBA, KKH, RST, RSF = ('P00600', 'P00621', 'P00718', 'P00761', 'P00879', 'P01976', 'P00890', 'P02014', 'P01068')
TAG = ('S3-G07-G1 (S224): ', 'S3-G07-G1（S224）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

(GSE_TAR, GAP_22, FLOOR_SD, ALIEV_KAI, BS_UTS, DRUZH_24, IVANOV_KPC, KU_CW, BRIT_SHA, ALIEV_AKU, ALIEV_19, RICH_CIR, JT_CIR, FOTW_MR,
 GE_FATALI, BS_KAZ) = (
    'gse_tarki_shamkhalate', 'gapurov_bugaev_2022', 'floor_safavid_daghestan', 'aliev_kaitag_1820', 'esbe_utsmi', 'druzhinina_kabarda_2024',
    'ivanov_kabardian_court_2024', 'kavkaz_uzel_caucasian_war', 'britannica_shamil', 'aliev_murtazaev_akusha_2024', 'aliev_yermolov_akusha_1819',
    'aheku_circassia_1861', 'jamestown_circassia', 'fotw_mountain_republic', 'georgian_encyclopedia_fatali', 'esbe_kazikumukh')
for args in [
        (GSE_TAR, 'Great Soviet Encyclopedia, 3rd ed., "Tarkovskoe shamkhalstvo" (read through a search extract of booksite.ru)', 'https://booksite.ru/FullText/1/001/008/109/020.htm', DATE,
         'Search extract: a feudal domain in north-eastern Dagestan with its centre at Tarki, formed at the end of the 15th century on Kumyk territory; from the first half '
         'of the 17th century repeatedly in subjection to Russia; reduced by the early 18th century to a small domain along the Caspian; its final annexation, with the '
         'other lands of Dagestan, was fixed by the Treaty of Gulistan (1813); the Temir-Khan-Shura district was formed on its territory in 1867.'),
        (GAP_22, 'Sh. A. Gapurov and A. M. Bugaev, "The socio-political situation in Dagestan at the beginning of the 19th century", European Proceedings of Social and Behavioural Sciences (2022) (read through a search extract)',
         'https://europeanproceedings.com/pdf/article/10.15405/epsbs.2022.12.90', DATE,
         'Search extract: Dagestan c. 1800 held the Shamkhalate of Tarki, the Kaitag utsmiyate and the khanates of Avar, Mekhtuli, Gazikumukh and others, and sixty-eight '
         '"free societies" in the mountains, most of them unions of rural communities (forty-one Avar, nine Dargin, eleven Lezgin and others).'),
        (FLOOR_SD, 'W. Floor, The Persian Textile Industry / Safavid Government Institutions (2001), and R. Matthee, Persia in Crisis (2012), as cited in enwiki "Safavid Daghestan" (read through a search extract)',
         'https://en.wikipedia.org/wiki/Safavid_Daghestan', DATE,
         'Search extract: the Shamkhal and the Utsmi played the Safavids, Ottomans and Russians against each other but were most of the time subject rulers of the Safavids; '
         'the Utsmi paid tribute from 1606 to 1719 and the Shamkhals from 1636 to 1719 (Floor 2001, p. 88).'),
        (ALIEV_KAI, 'B. G. Aliev, article on the Kaitag utsmiyate under Russian rule, History, Archeology and Ethnography of the Caucasus (caucasushistory.ru; read through a search extract)',
         'https://caucasushistory.ru/2618-6772/article/download/262/251', DATE,
         'Search extract: in his "Address to the Karakaitag people" of 26 January 1820 Yermolov declared the utsmi house deprived of the dignity of hereditary rulers of '
         'Kaitag; an utsmi could henceforth be appointed only by the Russian emperor, and the utsmis\' taxes and dues went to the Russian treasury.'),
        (BS_UTS, 'Brockhaus and Efron Encyclopaedic Dictionary, "Utsmii" and "Kazikumukhskoe khanstvo" (read through search extracts of booksite.ru)', 'https://booksite.ru/fulltext/1/001/007/105/105228.htm', DATE,
         'Search extracts: the dignity of utsmi was abolished by Yermolov\'s proclamation of 12 January 1820 and Lower Kaitag placed under a bailiff; in 1820 Surkhay was '
         'declared deposed and fled to Persia, and Aslan Khan was proclaimed khan of Kazikumukh.'),
        (DRUZH_24, 'I. A. Druzhinina, M. Yu. Iliushina and I. B. Kabardov, "Nobility and power in 15th-century Kabarda according to the source \'Precious Necklaces concerning the merits of the state of al-Ashraf al-Ghawri\'", History, Archeology and Ethnography of the Caucasus 20/4 (2024), 772–782 (read through search extracts)',
         'https://caucasushistory.ru/2618-6772/en/article/view/17170', DATE,
         'Search extracts: an anonymous Arabic manuscript in praise of the Mamluk sultan Qansuh al-Ghawri (r. 1501–1516) reveals the formation of the Kabardian polity, the '
         'generations of Kabardian princes, their civil strife and foreign contacts in the 15th century, compared with 15th-century Arabic and Italian sources and the '
         '16th–17th-century charters of the Ambassadorial Office.'),
        (IVANOV_KPC, 'G. D. Ivanov, "On the activities of the executors in the Kabardian Provisional Court in 1822–1858", Caucasology 2024/2, 48–62 (read through search extracts)',
         'https://kbsu.elpub.ru/jour/article/download/41/35', DATE,
         'Search extracts: the Kabardian Provisional Court, under the head of the centre of the Caucasian Line, operated from 1822 to 1858; local administration passed '
         'from the bailiffs (1769–1793) and the Mozdok Upper Border Court (1793–1822) to the court (1822).'),
        (KU_CW, 'Caucasian Knot (kavkaz-uzel), "Caucasian War" (13 November 2013; read through search extracts)', 'https://eng.kavkaz-uzel.media/articles/27024', DATE,
         'Search extracts: Mountainous Dagestan was united under the military-theocratic Imamate, established in 1828 or 1829 by Ghazi Muhammad of Gimry; the Avar khans '
         'had taken the Russian allegiance; Ghazi Muhammad plundered Kizlyar (1831) and fell at Gimry (1832); Vedeno was stormed in April 1859 and Shamil surrendered on '
         '6 September 1859.'),
        (BRIT_SHA, 'Encyclopaedia Britannica, "Shamil" (read through a search extract)', 'https://www.britannica.com/biography/Shamil', DATE,
         'Search extract: after the invaders stormed Shamil\'s fortress at Vedeno (April 1859) he and several hundred adherents withdrew to Mount Gunib, where he '
         'surrendered on 25 August (6 September) 1859.'),
        (ALIEV_AKU, 'B. G. Aliev and A. O. Murtazaev, "The Akusha-Dargo federation and the Kazikumukh shamkhalate: a mutually beneficial alliance in historical context", History, Archeology and Ethnography of the Caucasus 21/2 (2025), 222–232 (read through search extracts)',
         'https://caucasushistory.ru/2618-6772/en/article/view/17148', DATE,
         'Search extracts: Akusha-Dargo emerged as a key player in regional military and political affairs, establishing itself as a formidable state entity in Dagestan; '
         'the qadi, the installation of emirs and the federation\'s military power are discussed.'),
        (ALIEV_19, 'B. G. Aliev, "The campaign of A. P. Ermolov in Akusha-Dargo in 1819: reasons, course, consequences", Vestnik of the Institute of History, Archaeology and Ethnography 2005/2, 81–88 (read through a search extract)',
         'https://caucasushistory.ru/2618-6772/article/view/779', DATE,
         'Search extract: the reasons, course and consequences of Yermolov\'s campaign into Akusha-Dargo at the end of 1819.'),
        (RICH_CIR, 'Aheku.net, "Defeat and Deportation" (history of Circassia 1859–1864; read through a search extract)', 'https://aheku.net/articles/english/history/1069', DATE,
         'Search extract: by the summer of 1861 the Circassians had established a mejlis (parliament) in Sochi, divided their remaining lands into 13 administrative units '
         'and begun work on a single legal code; in 1862 they sent a delegation to Istanbul, and the Circassian Committee there forwarded the petition to Paris and London.'),
        (JT_CIR, 'Eurasia Daily Monitor (Jamestown Foundation), "Krasnaya Polyana: Breaking the 150 Years of Silence" and "Jembulat Bolotoko: The Prince of Princes" (read through search extracts)',
         'https://jamestown.org/?p=18399', DATE,
         'Search extracts: the Mejlis (the Great Free Assembly) decreed a mission to Constantinople, Paris and London to ask for protection (1861–1862); Temirgoi kept its '
         'sovereignty under its great prince after its peace with Russia (1829), unlike Kabarda, where the grand prince became head of the Kabardian Temporary Court, '
         'subordinated to the Russian administration, in 1822.'),
        (FOTW_MR, 'Flags of the World, "Mountain Republic (1918–1919)" (Ben Cahoon, 2020; read through a search extract)', 'https://cdn.fotw.info/flags/ru-da_m.html', DATE,
         'Search extract: the Republic of the Union of Mountain Peoples of the North Caucasus was founded in exile in Batumi on 11 May 1918 and abolished on 24 May 1919 with '
         'the occupation of Temir-Khan-Shura by Denikin\'s Armed Forces of South Russia (Petrovsk-Port occupied on 21 May 1919).'),
        (GE_FATALI, 'Georgian Encyclopedia (georgianencyclopedia.ge), article 4011 on Fath-Ali Khan of Quba (read through a search extract)', 'https://www.georgianencyclopedia.ge/en/pdf-export/4011', DATE,
         'Search extract: in 1759 Fath-Ali Khan, the ruler of Quba, deposed the khan of Derbent, Muhammad Husayn, took his title and annexed other khanates.'),
        (BS_KAZ, 'Herzen University journal (lib.herzen.spb.ru), Kurbanov, "The liquidation of the Kazikumukh khanate …" (read through a search extract)', 'https://lib.herzen.spb.ru/media/magazines/contents/1/117/kurbanov_117_16_24.pdf', DATE,
         'Search extract: the abolition of the Dagestani khanates (the Shamkhalate of Tarki in 1867) was preceded by the liquidation of the Kazikumukh khanate (1858); '
         'military operations in Dagestan and Chechnya ended on 25 August 1859.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API, 2026-11-19)
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in [
        ('place.tarki', 'Tarki', '塔尔基', 'Tarki, Makhachkala', '马哈奇卡拉塔尔基', '42.947', '47.499', 'Q1385112',
         'The shamkhals\' residence from the 16th century and their capital from the 1640s', '16世纪起为沙姆哈尔驻地，1640年代起为其都城'),
        ('place.kumukh', 'Kumukh', '库穆赫', 'Kumukh', '库穆赫', '42.171', '47.118', 'Q1153296',
         'Ghazi-Kumukh, the Lak centre: the shamkhals\' seat in the Lak tradition and the capital of the Gazikumukh Khanate', '加济库穆赫，拉克人中心：拉克传统中沙姆哈尔之驻地，加济库穆赫汗国之都'),
        ('place.khunzakh', 'Khunzakh', '洪扎赫', 'Khunzakh', '洪扎赫', '42.546', '46.707', 'Q2667578',
         'The seat of the Avar nutsals and khans', '阿瓦尔努察尔与汗之驻地'),
        ('place.madzhalis', 'Madzhalis', '马贾利斯', 'Madzhalis', '马贾利斯', '42.125', '47.833', 'Q3276135',
         'A residence of the Kaitag utsmis (after Kala-Koreish and Urkarakh)', '凯塔格乌兹米之驻地之一（继卡拉—科列伊什与乌尔卡拉赫之后）'),
        ('place.derbent', 'Derbent', '杰尔宾特', 'Derbent', '杰尔宾特', '42.058', '48.289', 'Q131416',
         'The Caspian gate city (Darband), seat of the Derbent khans (1747–1759)', '里海之门城市（达尔班德），杰尔宾特汗之驻地（1747—1759年）'),
        ('place.akusha', 'Akusha', '阿库沙', 'Akusha', '阿库沙', '42.276', '47.344', 'Q2000279',
         'The seat of the qadi of the Akusha-Dargo union', '阿库沙—达尔戈联盟卡迪之驻地'),
        ('place.gimry', 'Gimry', '吉姆雷', 'Gimry', '吉姆雷', '42.757', '46.846', 'Q2476794',
         'Ghazi Muhammad\'s and Shamil\'s native village, the first seat of the imams', '加齐·穆罕默德与沙米勒之故乡，伊玛目最初之驻地'),
        ('place.vedeno', 'Vedeno', '韦杰诺', 'Vedeno', '韦杰诺', '42.957', '46.110', 'Q2312752',
         'Shamil\'s residence in Chechnya (1845–1859)', '沙米勒在车臣之驻地（1845—1859年）'),
        ('place.sochi', 'Sochi', '索契', 'Sochi', '索契', '43.585', '39.720', 'Q39420',
         'Shache, where the Circassian Parliament of Independence first met (1861–1862)', '沙切，切尔克斯独立议会首次开会之地（1861—1862年）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='RUS', lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W,
               note_en=nen, note_zh=nzh)
d.add_term('places', id='place.dzhengutay', en='Dzhengutay', zh='占古泰', modern_en='Nizhny Dzhengutay', modern_zh='下占古泰', country='RUS', source=W,
           note_en='Lower Dzhengutay, the capital of the Mekhtuli khans (coordinates and QID requested from the fetch)', note_zh='下占古泰，梅赫图利汗之都（坐标与QID待抓取）')
d.request_wikidata('places', 'place.dzhengutay', 'Nizhny Dzhengutay')
for tid, en, zh, nen, nzh, gen in [
        ('title.shamkhal', 'Shamkhal', '沙姆哈尔', 'Shawkhal: the title of the rulers of Ghazi-Kumukh and Tarki (vali of Dagestan)', '沙夫哈尔：加济库穆赫与塔尔基统治者之称号（达吉斯坦瓦利）', 'm'),
        ('title.utsmi', 'Utsmi', '乌兹米', 'The title of the rulers of Kaitag', '凯塔格统治者之称号', 'm'),
        ('title.nutsal', 'Nutsal', '努察尔', 'The title of the Avar rulers of Khunzakh (khan from the 17th–18th centuries)', '洪扎赫阿瓦尔统治者之称号（17—18世纪起称汗）', 'm'),
        ('title.khalklavchi', 'Khalklavchi', '哈尔克拉夫奇', 'The elected ruler of Ghazi-Kumukh before the title of khan (1700); Lak "raised by the people"', '1700年称汗之前加济库穆赫之民选统治者；拉克语“由民众推举者”', 'm'),
        ('title.qadi_akusha', 'Qadi of Akusha', '阿库沙卡迪', 'The head of the Akusha-Dargo union: ruler, judge and military leader', '阿库沙—达尔戈联盟之首：统治者、法官与军事统帅', 'n')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gen, source=W)
d.add_term('languages', id='lang.nakh_daghestanian', en='Northeast Caucasian', zh='东北高加索语系', level='family', glottocode='nakh1245', source=W)
for lid, en, zh, par, iso, glot in [('lang.avar', 'Avar', '阿瓦尔语', 'lang.nakh_daghestanian', 'ava', 'avar1256'),
                                    ('lang.lak', 'Lak', '拉克语', 'lang.nakh_daghestanian', 'lbe', 'lakk1252'),
                                    ('lang.dargwa', 'Dargwa', '达尔金语', 'lang.nakh_daghestanian', 'dar', 'darg1241'),
                                    ('lang.kumyk', 'Kumyk', '库梅克语', 'lang.turkic', 'kum', 'kumy1244'),
                                    ('lang.kabardian', 'Kabardian', '卡巴尔达语', 'lang.abkhaz_adyge', 'kbd', 'kaba1278'),
                                    ('lang.adyghe', 'Adyghe', '阿迪格语', 'lang.abkhaz_adyge', 'ady', 'adyg1241')]:
    d.add_term('languages', id=lid, en=en, zh=zh, parent=par, level='language', iso639_3=iso, glottocode=glot, source=W)
d.add_term('ethnic_groups', id='eth.northeast_caucasian_peoples', en='Northeast Caucasian peoples', zh='东北高加索诸民族', level='grouping', source=W)
for eid, en, zh, par in [('eth.caucasian_avar', 'Avar (Caucasian)', '阿瓦尔（高加索）', 'eth.northeast_caucasian_peoples'),
                         ('eth.lak', 'Lak', '拉克', 'eth.northeast_caucasian_peoples'),
                         ('eth.dargin', 'Dargin', '达尔金', 'eth.northeast_caucasian_peoples'),
                         ('eth.chechen', 'Chechen', '车臣', 'eth.northeast_caucasian_peoples'),
                         ('eth.kumyk', 'Kumyk', '库梅克', 'eth.turkic'),
                         ('eth.kabardian', 'Kabardian', '卡巴尔达', 'eth.northwest_caucasian_peoples')]:
    d.add_term('ethnic_groups', id=eid, en=en, zh=zh, parent=par, level='people', source=W)

# ------------------------------------------------------------------ 1. adds
# --- Shamkhalate of Tarki (C059; D1 a, D2 a)
TA1_EN = ('S217 C059. The Kumyk-Lak shamkhalate of Dagestan, whose rulers (shawkhal, from the 17th century shamkhal, "vali of Dagestan") were elected within '
          'one house and held the plain and foothills between the Terek and Derbent. Starts c. 1448 with Girey-shamkhal, the first ruler of the continuous dated '
          'succession (D1 a; ruwiki "Tarkovskoe shamkhalstvo"; the Great Soviet Encyclopedia dates the state\'s formation to the end of the 15th century, D1 b); '
          'the Persian record of 1485 names the shawkhal as "padishah". Its seat in the Lak tradition was Ghazi-Kumukh, while 16th-century Russian records call Tarki '
          '"the shamkhal\'s town" (enwiki): the labels Gazikumukh and Tarki Shamkhalate are one polity, and the Lak khanate that elected its own ruler at Kumukh in '
          '1642 is P02021. Chopan-shamkhal (1569–c. 1605) campaigned in Shirvan with the Ottomans (1578) and held sanjaks of the Porte; the Safavids '
          'received tribute from 1636 to 1719 (Floor; tribute alone does not end a polity, I5); the shamkhals routed Russian armies at Karaman (1605) and Germenchik '
          '(1651). The first span ends in 1725, when Adil-Girey II attacked the Russian fortress of the Holy Cross, was captured and exiled, and Russia abolished '
          'the title (to 1734). ' + T_A[0] + 'the 1480s (the Persian record of 1485; the shamkhals\' epitaphs at Kumukh).')
TA1_ZH = ('S217 C059。达吉斯坦之库梅克—拉克沙姆哈尔国，其统治者（沙夫哈尔，17世纪起称沙姆哈尔，“达吉斯坦瓦利”）由一家族内选出，据有捷列克河至杰尔宾特间之平原与山麓。约1448年为始，'
          '以连续有年代之世系首位统治者吉雷沙姆哈尔为起点（D1 a；俄文维基“塔尔基沙姆哈尔国”；《苏联大百科全书》将其形成定于15世纪末，D1 b）；1485年波斯记载称沙夫哈尔为“帕迪沙”。'
          '拉克传统以加济库穆赫为其驻地，而16世纪俄国记载称塔尔基为“沙姆哈尔之城”（英文维基）：“加济库穆赫沙姆哈尔国”与“塔尔基沙姆哈尔国”二名为同一政权，1642年于库穆赫自选统治者之'
          '拉克汗国另为加济库穆赫汗国（P02021）。乔潘沙姆哈尔（1569—约1605年）随奥斯曼征希尔万（1578年）并领高门之桑贾克；萨法维王朝于1636—1719年受其贡赋（弗洛尔；仅纳贡不终止政权，I5）；'
          '诸沙姆哈尔于卡拉曼（1605年）与格尔缅奇克（1651年）击溃俄军。第一时段1725年终：阿迪尔—吉雷二世攻俄国圣十字要塞，被俘流放，俄国废除其称号（至1734年）。'
          + T_A[1] + '1480年代（1485年波斯记载；库穆赫沙姆哈尔墓志）。')
TA2_EN = ('After a gap (1725–1734: the Russian occupation of the Caspian coast after Peter I\'s Persian campaign, the title abolished), Nader restored the shamkhalate '
          'under Khasbulat, son of Adil-Girey II (1734; a prince of the house, investiture); the Ottoman–Crimean nominee Ildar of Kazanishche and the Mekhtuli khan '
          'Ahmad were rival shamkhals (1735–1747), and the house fought over the title until Murtuz-Ali II (1765–1785). By then the shamkhal held a small Caspian domain '
          'with the Akusha Dargins as allies (about 100,000 people, late 18th century). Ends in 1800 (D2 a): Mekhti II, confirmed by Paul I\'s charter (1797), swore '
          'allegiance to the emperor on the Quran at Tarki on 18 June 1800 and became a Russian lieutenant-general, and the shamkhals followed Russia\'s policy from then '
          'on (I2; the oath of 1776 was not held in practice, D2 c; Gulistan, 1813, fixed the annexation, D2 b; the Great Soviet Encyclopedia). Nominal end: 1867 (the '
          'shamkhalate abolished and the Temir-Khan-Shura district formed).')
TA2_ZH = ('经中断（1725—1734年：彼得一世波斯远征后俄国占领里海沿岸，称号被废）后，纳迪尔以阿迪尔—吉雷二世之子哈斯布拉特复立沙姆哈尔国（1734年；家族成员，属授职）；奥斯曼—克里米亚所立之'
          '卡扎尼谢的伊尔达尔与梅赫图利汗艾哈迈德为对立沙姆哈尔（1735—1747年），家族争位至穆尔图兹—阿里二世（1765—1785年）。其时沙姆哈尔仅据里海沿岸小块领地，以阿库沙达尔金人为盟'
          '（18世纪末约十万人）。1800年终（D2 a）：经保罗一世诏书（1797年）确认之梅赫季二世于1800年6月18日在塔尔基对《古兰经》宣誓效忠皇帝，任俄国中将，此后诸沙姆哈尔遵行俄国政策'
          '（I2；1776年之宣誓未付诸实践，D2 c；古利斯坦条约（1813年）确认兼并，D2 b；《苏联大百科全书》）。名义终止：1867年（沙姆哈尔国被废，设捷米尔—汗—舒拉区）。')
TA1_EN = TA1_EN + ' Nominal start: c. 1300 (Badr-shamkhal, to whom Ghazan Khan sent gifts in 1302, and the earlier shamkhals of the Lak and Derbent-name traditions).'
TA1_ZH = TA1_ZH + '名义起始：约1300年（1302年合赞汗遣使致礼之巴德尔沙姆哈尔，及拉克传统与《杰尔宾特书》中更早之诸沙姆哈尔）。'
TAR = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Shamkhalate of Tarki', 'name_zh': '塔尔基沙姆哈尔国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Shamkhalate of Tarki', 'wikidata': 'Q2043564',
                           'founder_en': '', 'founder_zh': ''},
                   spans=[SP(1448, 1725, WR + ';' + GSE_TAR + ';' + FLOOR_SD, TA1_EN, TA1_ZH, cert='disputed', sp='circa'),
                          SP(1734, 1800, WR + ';' + GSE_TAR, TA2_EN, TA2_ZH, tag=False)],
                   phases=[P(1448, 1569, 'The shawkhals of Kumukh', '库穆赫之沙夫哈尔',
                             'From Girey-shamkhal (c. 1448): the shawkhals of the Persian and Russian records, the embassy with an elephant to Ivan IV (1556), until Budai-shamkhal fell at the Sunzha (1567) and Chopan was elected (1569).',
                             '自吉雷沙姆哈尔（约1448年）起：波斯与俄国记载中之诸沙夫哈尔，携大象使伊凡四世（1556年），至布代沙姆哈尔战死于孙扎河（1567年）与乔潘当选（1569年）止。'),
                           P(1569, 1641, 'Chopan-shamkhal and the division of the house', '乔潘沙姆哈尔与家族分裂',
                             'From Chopan\'s election (1569): the Astrakhan campaign (1570), the Ottoman alliance in Shirvan (1578), the feud with the krym-shamkhal, Karaman (1605), until Surkhay\'s accession at Tarki (1641).',
                             '自乔潘当选（1569年）起：阿斯特拉罕之役（1570年），希尔万之奥斯曼联盟（1578年），与克里姆沙姆哈尔之争，卡拉曼之战（1605年），至苏尔海于塔尔基即位（1641年）止。'),
                           P(1641, 1725, 'Tarki under Safavid suzerainty', '萨法维宗主权下之塔尔基',
                             'From Surkhay\'s accession (1641): the Nogai alliance and Germenchik (1651), Budai\'s wars with Iran and Russia, the Safavid tribute (to 1719), until Adil-Girey II\'s capture (1725).',
                             '自苏尔海即位（1641年）起：诺盖联盟与格尔缅奇克之战（1651年），布代与伊朗及俄国之战，萨法维贡赋（至1719年），至阿迪尔—吉雷二世被俘（1725年）止。'),
                           P(1734, 1800, 'The restored shamkhalate', '复立之沙姆哈尔国',
                             'From Nader\'s restoration (1734): the rival shamkhals, the coalitions against Fath-Ali Khan of Quba (1774), until Mekhti II\'s oath to the emperor (1800).',
                             '自纳迪尔复立（1734年）起：对立诸沙姆哈尔，反库巴之法特赫—阿里汗之联盟（1774年），至梅赫季二世宣誓效忠皇帝（1800年）止。')],
                   ratings={}, source=WR + ';' + GSE_TAR, reason_en=TAG[0] + 'S217 C059 (R4 a; D1 a: from c. 1448; D2 a: to 1800; gap 1725–1734)')

# --- Kaitag Utsmiate (C062)
KA_EN = ('S217 C062. The Dargin principality of Kaitag (Kara-Kaitag) on the Caspian between the shamkhalate and Derbent, ruled by utsmis elected within one house, '
         'with residences at Kala-Koreish, Urkarakh, Madzhalis and Bashly, and its own wars and treaties with the shamkhals, Quba, Persia and Russia. Starts c. 1440 '
         'with Sultan-Muhammad, the first utsmi whom the lists place in a decade (the 1440s; the list of Murtazaev as given by ruwiki "Utsmii"); Alilbek is dated c. 1466. '
         'A Safavid tributary from 1606 to 1719 (Floor); the shah\'s choice of Amirkhan-Sultan, the late utsmi\'s nephew, in place of Rustam-khan (1645) is investiture '
         '(I5). Husayn-khan (1688–1689) and Ahmad-khan of Quba (1706–1711), members of the Quba house related to the utsmis, held the title briefly. Ahmad-khan the '
         'Great (1711–1750) fought Peter I (1722) and Nader, and his grandson Amir-Hamza led the Dagestani coalition that defeated Fath-Ali Khan at Gavdushan (1774). '
         'Ends in 1820: Adil-khan, who had sworn allegiance to Russia with his son as a hostage at Derbent, was deposed and Yermolov\'s address of 26 January 1820 '
         'abolished the utsmis\' hereditary dignity (Aliev; Brockhaus and Efron give 12 January). ' + T_A[0] + 'the 15th century (the Kaitag chronicles; the Persian '
         'and Ottoman records of the 16th century). Nominal start: c. 1350 (the utsmis of the 14th century in the Kaitag tradition, from Sultan-Muhammadkhan).')
KA_ZH = ('S217 C062。凯塔格（卡拉—凯塔格）之达尔金公国，位于沙姆哈尔国与杰尔宾特间之里海沿岸，由一家族内选出之乌兹米统治，驻卡拉—科列伊什、乌尔卡拉赫、马贾利斯与巴什雷，'
         '自与沙姆哈尔、库巴、波斯及俄国交战缔约。约1440年为始，以诸表中首位可定于十年之内之乌兹米苏丹—穆罕默德为起点（1440年代；俄文维基“乌兹米”所引穆尔塔扎耶夫之表）；'
         '阿利尔贝克约在1466年。1606—1719年为萨法维纳贡者（弗洛尔）；沙阿以已故乌兹米之侄阿米尔汗—苏丹取代鲁斯塔姆汗（1645年）属授职（I5）。与乌兹米家族有亲之库巴家族成员'
         '侯赛因汗（1688—1689年）与库巴的艾哈迈德汗（1706—1711年）曾短暂据此称号。大艾哈迈德汗（1711—1750年）抗彼得一世（1722年）与纳迪尔，其孙阿米尔—哈姆扎率达吉斯坦联军于'
         '加夫杜尚击败法特赫—阿里汗（1774年）。1820年终：曾以其子为质于杰尔宾特而宣誓效忠俄国之阿迪尔汗被废，叶尔莫洛夫1820年1月26日之告谕废除乌兹米之世袭尊号（阿利耶夫；'
         '布罗克豪斯与叶夫龙作1月12日）。' + T_A[1] + '15世纪（凯塔格编年史；16世纪波斯与奥斯曼记载）。名义起始：约1350年（凯塔格传统中14世纪之诸乌兹米，自苏丹—穆罕默德汗起）。')
KAI = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Kaitag Utsmiate', 'name_zh': '凯塔格乌兹米国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Kaitag Utsmiate', 'wikidata': 'Q4208754', 'founder_en': '', 'founder_zh': ''},
                   spans=[SP(1440, 1820, WR + ';' + FLOOR_SD + ';' + ALIEV_KAI, KA_EN, KA_ZH, cert='disputed', sp='circa')],
                   phases=[P(1440, 1578, 'The early utsmis', '早期乌兹米',
                             'From Sultan-Muhammad (c. 1440): Alilbek (c. 1466), Amir-Shamkhal and Hasan-Ali, until Sultan-Ahmad\'s accession (1578) at the start of the Ottoman–Safavid war.',
                             '自苏丹—穆罕默德（约1440年）起：阿利尔贝克（约1466年）、阿米尔—沙姆哈尔与哈桑—阿里，至奥斯曼—萨法维战争之初苏丹—艾哈迈德即位（1578年）止。'),
                           P(1578, 1711, 'Kaitag between the Ottomans and the Safavids', '奥斯曼与萨法维之间之凯塔格',
                             'From Sultan-Ahmad (1578): the Safavid tribute (from 1606), Rustam-khan and the shah\'s nominee (1645), the Quba intruders, until Ahmad-khan the Great (1711).',
                             '自苏丹—艾哈迈德（1578年）起：萨法维贡赋（1606年起），鲁斯塔姆汗与沙阿所立者（1645年），库巴入主者，至大艾哈迈德汗（1711年）止。'),
                           P(1711, 1787, 'Ahmad-khan the Great and Amir-Hamza', '大艾哈迈德汗与阿米尔—哈姆扎',
                             'From Ahmad-khan the Great (1711): the rising against Persia, Peter I\'s campaign (1722), Nader\'s wars, Gavdushan (1774), until Amir-Hamza\'s death (1787).',
                             '自大艾哈迈德汗（1711年）起：反波斯起事，彼得一世远征（1722年），纳迪尔之战，加夫杜尚之战（1774年），至阿米尔—哈姆扎卒（1787年）止。'),
                           P(1787, 1820, 'The last utsmis', '末代乌兹米',
                             'From Ustar-khan (1788): disputed successions, the Russian advance on Derbent (1796, 1806), until the abolition of the dignity (1820).',
                             '自乌斯塔尔汗（1788年）起：继承之争，俄国进军杰尔宾特（1796、1806年），至尊号被废（1820年）止。')],
                   ratings={}, source=WR + ';' + ALIEV_KAI, reason_en=TAG[0] + 'S217 C062 (R4 a)')

# --- Avar Khanate (C063)
AV_EN = ('S217 C063. The Avar nutsalate (later khanate) of Khunzakh in mountainous western Dagestan, ruled by the nutsals of one house with the beks and the '
         'communities (jamaats) of the Avar societies, which it taxed and led in war. Starts c. 1460 with Andunik, the first nutsal of the continuous dated succession '
         '(ruwiki "Avarskoe khanstvo" and "Dinastiya avarskikh nutsalov"); the nutsals before him, from the early 13th century (enwiki), are known from later '
         'genealogies. Islamised in the 16th–17th centuries; between the Ottomans and Safavids in the 16th century. The Avars defeated Nader\'s army in the mountains '
         '(1741), and Umma Khan V (1774–1801) took tribute from Heraclius II of Kartli-Kakheti, the khans of Derbent, Quba, Baku, Shirvan and Shaki and the pasha of '
         'Akhaltsikhe (enwiki). After the male line ended (1801) the Avars offered the throne to Sultan Ahmad of the Mekhtuli house, who married Umma Khan\'s widow '
         '(the heiress\'s husband: the Rus model, S30). Ends in 1803: in April 1803 Sultan Ahmad swore allegiance to Russia at Khunzakh by a sealed oath, renewed in 1807 '
         '(I2, as the South Caucasian khanates of G06; ruwiki; the Great Soviet Encyclopedia: "from 1803 part of the Russian Empire"); he rebelled in 1818–1823. '
         + T_A[0] + 'the 15th century (the Georgian and Persian records; the Arabic inscriptions of Khunzakh). Nominal start: c. 1200 (the nutsals of Khunzakh from the early '
         '13th century, after the fall of Sarir, X0851). Nominal end: 1864 (the khanate abolished and the Avar district formed; the Imamate held it in 1837–1859).')
AV_ZH = ('S217 C063。达吉斯坦西部山地洪扎赫之阿瓦尔努察尔国（后称汗国），由一家族之努察尔偕诸贝克与阿瓦尔诸社会之村社（贾马阿特）统治，向其征税并率之作战。约1460年为始，'
         '以连续有年代之世系首位努察尔安杜尼克为起点（俄文维基“阿瓦尔汗国”“阿瓦尔努察尔王朝”）；其前自13世纪初起之诸努察尔（英文维基）仅见于后世谱牒。16—17世纪伊斯兰化；'
         '16世纪处奥斯曼与萨法维之间。阿瓦尔人于山中击败纳迪尔之军（1741年），乌玛汗五世（1774—1801年）受卡尔特利—卡赫季之伊拉克利二世、杰尔宾特、库巴、巴库、希尔万与舍基诸汗'
         '及阿哈尔齐赫帕夏之贡（英文维基）。男系断绝（1801年）后，阿瓦尔人以王位奉梅赫图利家族之苏丹·艾哈迈德，其娶乌玛汗之遗孀（女继承人之夫：罗斯模式，S30）。1803年终：1803年4月'
         '苏丹·艾哈迈德于洪扎赫以加印之誓书宣誓效忠俄国，1807年重申（I2，同G06之南高加索诸汗国；俄文维基；《苏联大百科全书》：“1803年起属俄罗斯帝国”）；其于1818—1823年反叛。'
         + T_A[1] + '15世纪（格鲁吉亚与波斯记载；洪扎赫之阿拉伯文铭文）。名义起始：约1200年（萨利尔亡后13世纪初起之洪扎赫诸努察尔）。名义终止：1864年（汗国被废，设阿瓦尔区；'
         '1837—1859年为伊玛目国所据）。')
AVA = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Avar Khanate', 'name_zh': '阿瓦尔汗国',
                           'qualifier_en': 'Dagestan', 'qualifier_zh': '达吉斯坦', 'enwiki': 'Avar Khanate', 'wikidata': 'Q2450154', 'founder_en': '', 'founder_zh': ''},
                   spans=[SP(1460, 1803, WR, AV_EN, AV_ZH, cert='disputed', sp='circa')],
                   phases=[P(1460, 1570, 'The nutsals of Khunzakh', '洪扎赫之努察尔',
                             'From Andunik (c. 1460): Bulach, Amir-Hamza, Nutsal-khan I and Andunik II (to 1569), until Barti\'s death (1570).',
                             '自安杜尼克（约1460年）起：布拉奇、阿米尔—哈姆扎、努察尔汗一世与安杜尼克二世（至1569年），至巴尔季卒（1570年）止。'),
                           P(1570, 1688, 'Avaria between the Ottomans and the Safavids', '奥斯曼与萨法维之间之阿瓦尔',
                             'From the succession of Muhammad-Shvankhal (after 1570): Islamisation, Umma-khan the Just, Amir-Hamza II and Dugri I, until Umma-khan\'s accession (1688).',
                             '自穆罕默德—什万哈尔继位（1570年后）起：伊斯兰化，公正者乌玛汗，阿米尔—哈姆扎二世与杜格里一世，至乌玛汗即位（1688年）止。'),
                           P(1688, 1774, 'The khans and the wars with Nader', '诸汗与对纳迪尔之战',
                             'From Umma-khan (1688): raids into Georgia (Lekianoba), the defeat of Nader in the mountains (1741), until Umma Khan V\'s accession (1774).',
                             '自乌玛汗（1688年）起：袭掠格鲁吉亚（莱基亚诺巴），于山中败纳迪尔（1741年），至乌玛汗五世即位（1774年）止。'),
                           P(1774, 1803, 'Umma Khan the Great', '大乌玛汗',
                             'From Umma Khan V (1774): tribute from Georgia and the khanates, the invasion of Kartli-Kakheti (1785), until Sultan Ahmad\'s oath to Russia (1803).',
                             '自乌玛汗五世（1774年）起：受格鲁吉亚与诸汗国之贡，入侵卡尔特利—卡赫季（1785年），至苏丹·艾哈迈德宣誓效忠俄国（1803年）止。')],
                   ratings={}, source=WR, reason_en=TAG[0] + 'S217 C063 (R4 a)')

# --- Kabardia (C064; D3 a)
KB_EN = ('S217 C064. The principality of the Kabardians (Eastern Circassians) in the central North Caucasus, between the Urup and the Sunzha, ruled by a grand '
         'prince (pshyshkhue, "chief prince" in the Russian records) chosen by lateral seniority within the house of Inal and confirmed by the general assembly '
         '(khasa); he chaired the assembly and the court, conducted foreign relations and led the army (enwiki "Kabardia", "Grand Prince of Kabardia"). Starts c. 1440 '
         '(D3 a): the Mamluk chronicle al-\'Uqud al-Jawhariyya, written under Qansuh al-Ghawri (1501–1516), names the Kabardian princes from Qirqilish (1440s) and '
         'Minbolet, who was chosen by the council of elders and converted to Islam, and records their civil wars and foreign contacts (Druzhinina, Iliushina and Kabardov '
         '2024); the 17th-century Russian genealogies give a different early line (Inarmas, Beslan, Idar, Qeytuqo). Temryuk Idarovich (1554–1571) allied with Ivan IV '
         '(1557) and married his daughter to him (1561); the Russian-tradition list from him on is the better attested. Lesser Kabarda separated under its own princely '
         'houses in the late 16th century (X0856). Kabarda defeated the Crimean army at Kanzhal (1708); the Treaty of Belgrade (1739) declared it free, a '
         'barrier between Russia and the Ottomans, and Küçük Kaynarca (1774) left its affiliation to the Crimean khan; neither treaty between other powers ends the '
         'polity (I5). Ends in 1822, when Yermolov\'s New Kabardian Line split the country and the office of grand prince was abolished; Kuchuk Dzhankhotov became chairman '
         'of the Russian-run Kabardian Provisional Court (Ivanov; Eurasia Daily Monitor). ' + T_A[0] + 'the 15th century (Barbaro\'s report of 1486 and the Mamluk records; '
         'the Russian charters from 1552). Traditional (nominal) start: c. 1430 (Inal, the legendary ancestor of the Circassian princes).')
KB_ZH = ('S217 C064。北高加索中部卡巴尔达人（东切尔克斯人）之公国，介于乌鲁普河与孙扎河之间，由伊纳尔家族内依旁系长幼推选、经全体大会（哈萨）确认之大公（pshyshkhue，俄国记载称“首席公”）统治；'
         '大公主持大会与法庭，掌对外关系并统军（英文维基“卡巴尔达”“卡巴尔达大公”）。约1440年为始（D3 a）：作于坎苏·高里（1501—1516年）在位时之马穆鲁克编年史《珠玉之链》载卡巴尔达诸公，'
         '自基尔基利什（1440年代）与经长老会推选并改宗伊斯兰之明博列特起，并记其内战与对外往来（德鲁日尼娜、伊柳希娜与卡巴尔多夫2024）；17世纪俄国谱牒所载早期世系不同（伊纳尔马斯、'
         '别斯兰、伊达尔、凯图科）。捷姆留克·伊达罗维奇（1554—1571年）与伊凡四世结盟（1557年），以女妻之（1561年）；自其以下之俄国传统世系证据较佳。小卡巴尔达于16世纪末在其诸公家族下分立'
         '（X0856）。卡巴尔达于坎扎尔击败克里米亚军（1708年）；贝尔格莱德条约（1739年）宣布其为自由之地、俄奥斯曼间之屏障，库楚克开纳吉条约（1774年）将其归属交由克里米亚汗；二者均为他国间之条约，'
         '不终止政权（I5）。1822年终：叶尔莫洛夫之新卡巴尔达防线割裂其国，大公之职被废；库丘克·占霍托夫任俄国所辖卡巴尔达临时法庭主席（伊万诺夫；《欧亚每日观察》）。'
         + T_A[1] + '15世纪（1486年巴尔巴罗之报告与马穆鲁克记载；1552年起之俄国文书）。传统（名义）起始：约1430年（伊纳尔，切尔克斯诸公之传说始祖）。')
KAB = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Kabardia', 'name_zh': '卡巴尔达',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Kabardia', 'wikidata': 'Q2640598', 'founder_en': '', 'founder_zh': ''},
                   spans=[SP(1440, 1822, WR + ';' + DRUZH_24 + ';' + IVANOV_KPC, KB_EN, KB_ZH, cert='disputed', sp='circa')],
                   phases=[P(1440, 1554, 'The princes of the 15th and early 16th centuries', '15至16世纪初之诸公',
                             'From Qirqilish (c. 1440): Minbolet and the civil wars of the Mamluk chronicle, Sheikh Haydar\'s raid (1486), Beslan and Idar, the Crimean invasion (1545), until Temryuk (1554).',
                             '自基尔基利什（约1440年）起：马穆鲁克编年史中之明博列特与内战，谢赫·海达尔之袭（1486年），别斯兰与伊达尔，克里米亚入侵（1545年），至捷姆留克（1554年）止。'),
                           P(1554, 1654, 'Temryuk to Alegukho', '自捷姆留克至阿列古科',
                             'From Temryuk (1554): the alliance with Ivan IV (1557, 1561), the Sunzha fort, the separation of Lesser Kabarda, Kudenet and Alegukho, until Alegukho\'s death (1654).',
                             '自捷姆留克（1554年）起：与伊凡四世结盟（1557、1561年），孙扎要塞，小卡巴尔达分立，库杰涅特与阿列古科，至阿列古科卒（1654年）止。'),
                           P(1654, 1739, 'The Atazhukins and Misostovs', '阿塔茹金与米索斯托夫诸家',
                             'From Hatokhshoqo (1654): the Crimean and Kalmyk invasions, Kanzhal (1708), the civil war of 1720–1736, until the Treaty of Belgrade (1739).',
                             '自哈托赫肖科（1654年）起：克里米亚与卡尔梅克入侵，坎扎尔之战（1708年），1720—1736年内战，至贝尔格莱德条约（1739年）止。'),
                           P(1739, 1822, 'Kabardia between the empires', '诸帝国之间之卡巴尔达',
                             'From Belgrade (1739): the Mozdok fort (1763), Küçük Kaynarca (1774), the Russo-Circassian wars, the strife of 1793–1809, plague, until the abolition of the grand prince (1822).',
                             '自贝尔格莱德（1739年）起：莫兹多克要塞（1763年），库楚克开纳吉（1774年），俄切战争，1793—1809年内争，瘟疫，至大公之职被废（1822年）止。')],
                   ratings={}, source=WR + ';' + DRUZH_24, reason_en=TAG[0] + 'S217 C064 (R4 a; D3 a: from c. 1440)')

# --- Akusha-Dargo (C070 test; D7 a)
AK_EN = ('S217 C070 (test). The union of the Dargin free societies of Upper Dargo (Akusha, Tsudakhar, Mekegi, Usisha, Mugi and others) under the qadi of Akusha, who was '
         'its ruler, judge and military leader (ruwiki "Akusha-Dargo"); the office was hereditary in practice, and the union fielded up to 17,000 men, made treaties with '
         'Kaitag and its neighbours and fought the shamkhals, the nutsals and Russia. D7 a: a union with a standing common institution acting for it externally is a '
         'polity (I5 v1.12; R4 a), unlike the other free societies (X0854); Aliev and Murtazaev call it "a formidable state entity in Dagestan". Starts c. 1600 '
         'with Haji-Mahmud, the first qadi known by name; the union is older (the Usisha and Butri periods of the 14th–15th centuries). Ends in 1819: Yermolov\'s campaign '
         'defeated the Akusha army at Levashi (December 1819), Akusha swore allegiance and Russia installed its own qadi (Aliev 2005; the qadis served Russia until the '
         'office was abolished in 1854). ' + T_A[0] + 'the 17th century (the qadis\' agreements, from the 1640s; Bobrovnikov).')
AK_ZH = ('S217 C070（检验）。上达尔戈达尔金诸自由社会（阿库沙、楚达哈尔、梅克吉、乌西沙、穆吉等）之联盟，以阿库沙卡迪为统治者、法官与军事统帅（俄文维基“阿库沙—达尔戈”）；其职实际世袭，'
         '联盟可出兵至一万七千人，与凯塔格及诸邻缔约，与沙姆哈尔、努察尔及俄国交战。D7 a：有常设共同机构对外代表之联盟为政权（I5 v1.12；R4 a），与其他自由社会不同（X0854）；阿利耶夫与穆尔塔扎耶夫称之为'
         '“达吉斯坦一强大之国家实体”。约1600年为始，以首位知名之卡迪哈吉—马哈茂德为起点；联盟本身更早（14—15世纪之乌西沙与布特里时期）。1819年终：叶尔莫洛夫远征于列瓦希击败阿库沙军'
         '（1819年12月），阿库沙宣誓效忠，俄国另立卡迪（阿利耶夫2005；诸卡迪服务俄国至1854年其职被废）。' + T_A[1] + '17世纪（诸卡迪之协约，自1640年代起；鲍勃罗夫尼科夫）。')
AKU = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Akusha-Dargo', 'name_zh': '阿库沙—达尔戈',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Akusha-Dargo Union', 'wikidata': 'Q86980184', 'founder_en': '', 'founder_zh': ''},
                   spans=[SP(1600, 1819, WR + ';' + ALIEV_AKU + ';' + ALIEV_19, AK_EN, AK_ZH, cert='disputed', sp='circa')],
                   phases=[P(1600, 1709, 'The qadis of Akusha', '阿库沙之卡迪',
                             'From Haji-Mahmud (c. 1600): the union\'s wars with the nutsals and its alliance with the shamkhals, Abd al-Halim, until Ayyub-qadi\'s death (1709).',
                             '自哈吉—马哈茂德（约1600年）起：联盟与努察尔之战及与沙姆哈尔之盟，阿卜杜勒—哈利姆，至阿尤布卡迪卒（1709年）止。'),
                           P(1709, 1819, 'Akusha-Dargo in the 18th century', '18世纪之阿库沙—达尔戈',
                             'From 1709: the rising against Persia (1711), Nader\'s campaigns, the killing of the Avar nutsal (1774), the coalition of 1818, until Yermolov\'s campaign (1819).',
                             '自1709年起：反波斯起事（1711年），纳迪尔之役，杀阿瓦尔努察尔（1774年），1818年之联盟，至叶尔莫洛夫远征（1819年）止。')],
                   ratings={}, source=WR + ';' + ALIEV_AKU, reason_en=TAG[0] + 'S217 C070 test (R4 a; D7 a: a polity c. 1600–1819)')

# --- Gazikumukh Khanate (C085)
GZ_EN = ('S217 C085. The Lak state of Ghazi-Kumukh in central Dagestan, ruled by a council (divan) and an elected ruler from a branch of the shamkhals\' house: the '
         'khalklavchi, from 1700 the khan. Starts in 1642, when, after the shamkhals had moved to Tarki, the council of Ghazi-Kumukh elected Alibek II, son of Tuchelav '
         '(enwiki; ruwiki). Surkhay I (khan from 1700) took Shamakhi with Haji Davud (1721), refused the partition of Persia and held Shirvan as Ottoman khan (1728–1734); '
         'Murtazali-khan fought Nader at Andalal (1741); Muhammad-khan (1743–1789) took Derbent and Quba (1747) and Shirvan (1760); Surkhay II, khan of Kumukh and Kura, '
         'fought Russia from 1796. Ends in 1820: Madatov\'s army defeated Surkhay II at Khosrekh, he was declared deposed and fled to Persia, and Russia made his nephew '
         'Aslan, khan of Kura, khan of Kumukh (Brockhaus and Efron; I2). Nominal end: 1859 (the khanate abolished; Kurbanov gives 1858, enwiki 1860). '
         + T_A[0] + '1642 (the Lak chronicles; the Russian records of the 1610s name the Kazi-Kumukh princes).')
GZ_ZH = ('S217 C085。达吉斯坦中部加济库穆赫之拉克国家，由议会（迪万）与选自沙姆哈尔家族一支之统治者——哈尔克拉夫奇，1700年起称汗——治理。1642年为始：沙姆哈尔迁塔尔基后，加济库穆赫议会'
         '推选图切拉夫之子阿利贝克二世（英文维基；俄文维基）。苏尔海一世（1700年起称汗）与哈吉·达乌德取沙马基（1721年），拒绝瓜分波斯，以奥斯曼之希尔万汗身份据希尔万（1728—1734年）；'
         '穆尔塔扎利汗于安达拉尔抗纳迪尔（1741年）；穆罕默德汗（1743—1789年）取杰尔宾特与库巴（1747年）及希尔万（1760年）；库穆赫与库拉之汗苏尔海二世自1796年起与俄国交战。1820年终：'
         '马达托夫军于霍斯列赫败苏尔海二世，宣布其被废，其逃往波斯，俄国以其侄、库拉汗阿斯兰为库穆赫汗（布罗克豪斯与叶夫龙；I2）。名义终止：1859年（汗国被废；库尔巴诺夫作1858年，'
         '英文维基作1860年）。' + T_A[1] + '1642年（拉克编年史；1610年代之俄国记载已提及加济库穆赫诸公）。')
GAZ = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Gazikumukh Khanate', 'name_zh': '加济库穆赫汗国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Gazikumukh Khanate', 'wikidata': 'Q4208290', 'founder_en': 'Alibek II', 'founder_zh': '阿利贝克二世'},
                   spans=[SP(1642, 1820, WR + ';' + BS_UTS + ';' + BS_KAZ, GZ_EN, GZ_ZH)],
                   phases=[P(1642, 1700, 'The khalklavchis', '诸哈尔克拉夫奇',
                             'From Alibek II\'s election (1642): the council\'s rulers under the Safavid suzerainty of Dagestan, until Surkhay took the title of khan (1700).',
                             '自阿利贝克二世当选（1642年）起：萨法维对达吉斯坦宗主权下议会所立诸统治者，至苏尔海称汗（1700年）止。'),
                           P(1700, 1743, 'Surkhay I and the wars for Shirvan', '苏尔海一世与希尔万之战',
                             'From Surkhay\'s election as khan (1700): the alliance with Avaria (1710), Shamakhi (1721), the Ottoman khanate of Shirvan (1728–1734), Nader\'s invasions and Andalal (1741), until Muhammad-khan (1743).',
                             '自苏尔海称汗（1700年）起：与阿瓦尔结盟（1710年），沙马基（1721年），奥斯曼之希尔万汗位（1728—1734年），纳迪尔入侵与安达拉尔（1741年），至穆罕默德汗（1743年）止。'),
                           P(1743, 1789, 'Muhammad-khan', '穆罕默德汗',
                             'From Muhammad-khan\'s accession (1743): Sam Mirza\'s pretence, Derbent and Quba (1747), Shirvan (1760), the wars with Fath-Ali Khan, until his death (1789).',
                             '自穆罕默德汗即位（1743年）起：萨姆·米尔扎之僭称，杰尔宾特与库巴（1747年），希尔万（1760年），与法特赫—阿里汗之战，至其卒（1789年）止。'),
                           P(1789, 1820, 'Surkhay II and the Russian war', '苏尔海二世与对俄战争',
                             'From Surkhay II (1789): Kumukh and Kura, the Russian war from 1796, the siege of Kurakh (1811), the coalition of 1818, until Khosrekh (1820).',
                             '自苏尔海二世（1789年）起：库穆赫与库拉，1796年起之对俄战争，库拉赫之围（1811年），1818年之联盟，至霍斯列赫之战（1820年）止。')],
                   ratings={}, source=WR + ';' + BS_UTS, reason_en=TAG[0] + 'S217 C085 (R4 a)')

# --- Derbent Khanate (C092; D4 a)
DE_EN = ('S217 C092. The khanate of Derbent (Darband) after Nader Shah\'s death, a Shia, Persian-speaking city state with its villages between Kaitag and Quba. Starts in '
         '1747, when Muhammad Husayn Khan, son of the former naib Imam Quli Khan, took the title of khan (enwiki). Ends in 1759 (D4 a): Fath-Ali Khan of Quba, invited by '
         'the townsmen, took Derbent with the shamkhal, the utsmi and the qadi of Tabasaran, blinded the khan and annexed the khanate to Quba (Bakikhanov as given by '
         'enwiki "Fath-Ali Khan of Quba"; the Georgian Encyclopedia; P01976\'s note; enwiki "Derbent Khanate" and ruwiki give 1765, D4 b). Hasan Aga\'s Derbent of '
         '1796–1802 is recorded (X0859). ' + T_A[0] + '1747 (coins of Darband; Bakikhanov\'s Gulistan-i Iram).')
DE_ZH = ('S217 C092。纳迪尔沙死后之杰尔宾特（达尔班德）汗国，为介于凯塔格与库巴之间、操波斯语之什叶派城邦及其诸村。1747年为始：前任纳伊卜伊玛姆·库利汗之子穆罕默德·侯赛因汗称汗（英文维基）。'
         '1759年终（D4 a）：库巴之法特赫—阿里汗应市民之邀，偕沙姆哈尔、乌兹米与塔巴萨兰卡迪取杰尔宾特，刺瞎其汗，并其汗国入库巴（英文维基“库巴的法特赫—阿里汗”所引巴基哈诺夫；《格鲁吉亚百科全书》；'
         'P01976之注；英文维基“杰尔宾特汗国”与俄文维基作1765年，D4 b）。1796—1802年哈桑·阿加之杰尔宾特另录（X0859）。' + T_A[1] + '1747年（达尔班德钱币；巴基哈诺夫《伊拉姆花园》）。')
DER = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Derbent Khanate', 'name_zh': '杰尔宾特汗国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Derbent Khanate', 'wikidata': 'Q1740529', 'founder_en': 'Muhammad Husayn Khan', 'founder_zh': '穆罕默德·侯赛因汗'},
                   spans=[SP(1747, 1759, WR + ';' + GE_FATALI, DE_EN, DE_ZH, cert='disputed')],
                   phases=[P(1747, 1759, 'Muhammad Husayn Khan', '穆罕默德·侯赛因汗',
                             'From Nader Shah\'s death (1747): the khan\'s rule over the city and its villages, the Gazikumukh attack (1747), until Fath-Ali Khan took the city (1759).',
                             '自纳迪尔沙卒（1747年）起：汗对城市及其诸村之统治，加济库穆赫之攻（1747年），至法特赫—阿里汗取城（1759年）止。')],
                   ratings={}, source=WR + ';' + GE_FATALI, reason_en=TAG[0] + 'S217 C092 (R4 a; D4 a: to 1759)')

# --- Mekhtuli Khanate (C083; D6 a)
MK_EN = ('S217 C083 (test). The Kumyk khanate of Dzhengutay between the shamkhalate, Avaria and Akusha-Dargo (thirteen villages; Kumyks, Avars and Dargins), founded by '
         'Qara Mehdi of the shamkhals\' house during the shamkhalate\'s break-up (enwiki "Mehtuli Khanate"). D6 a: its khans led their own wars and alliances (the raids '
         'on the Terek forts with Endirey; Ali-Sultan in the coalition that won at Gavdushan, 1774; the marriage alliance with Avaria) and were no appanage holders of the '
         'shamkhals (V3); Ahmad II was briefly named shamkhal by the Ottoman sultan (1735). Starts c. 1637, when Ahmad-khan is first mentioned as ruler. Ends in 1818: '
         'after Yermolov\'s campaign against the Dagestani coalition of 1818 the khanate came under Russian vassalage and Hasan-khan\'s son Ahmad III ruled as Russia\'s '
         'khan (enwiki; ruwiki\'s list breaks at 1818). Nominal end: 1867 (abolished and made the Dzhengutay section of the Temir-Khan-Shura district). '
         + T_A[0] + '1637 (the Russian records of the Terek governors).')
MK_ZH = ('S217 C083（检验）。占古泰之库梅克汗国，介于沙姆哈尔国、阿瓦尔与阿库沙—达尔戈之间（十三村；库梅克人、阿瓦尔人与达尔金人），沙姆哈尔国分裂时由沙姆哈尔家族之卡拉·梅赫迪所建'
         '（英文维基“梅赫图利汗国”）。D6 a：其诸汗自主作战结盟（与恩迪雷袭掠捷列克诸要塞；阿里—苏丹参与1774年加夫杜尚获胜之联盟；与阿瓦尔联姻），并非沙姆哈尔之分封领主（V3）；艾哈迈德二世曾短暂'
         '被奥斯曼苏丹任为沙姆哈尔（1735年）。约1637年为始：是年艾哈迈德汗首见为统治者。1818年终：叶尔莫洛夫征讨1818年达吉斯坦联盟后汗国沦为俄国藩属，哈桑汗之子艾哈迈德三世以俄国之汗身份统治'
         '（英文维基；俄文维基之表断于1818年）。名义终止：1867年（被废，改为捷米尔—汗—舒拉区之占古泰段）。' + T_A[1] + '1637年（捷列克督军之俄国记载）。')
MEK = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Mekhtuli Khanate', 'name_zh': '梅赫图利汗国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Mehtuli Khanate', 'wikidata': 'Q4292226', 'founder_en': 'Qara Mehdi', 'founder_zh': '卡拉·梅赫迪'},
                   spans=[SP(1637, 1818, WR, MK_EN, MK_ZH, cert='disputed', sp='circa')],
                   phases=[P(1637, 1735, 'The early khans of Dzhengutay', '占古泰早期诸汗',
                             'From Ahmad-khan (c. 1637): the raids on the Terek forts, Mekhti II and Pir-Muhammad, until Ahmad II (1735).',
                             '自艾哈迈德汗（约1637年）起：袭掠捷列克诸要塞，梅赫季二世与皮尔—穆罕默德，至艾哈迈德二世（1735年）止。'),
                           P(1735, 1818, 'The Mekhtuli khans in the 18th century', '18世纪之梅赫图利诸汗',
                             'From Ahmad II (1735): the war with Nader (1741), Gavdushan (1774), the Avar marriage alliance, until Yermolov\'s campaign (1818).',
                             '自艾哈迈德二世（1735年）起：对纳迪尔之战（1741年），加夫杜尚（1774年），与阿瓦尔联姻，至叶尔莫洛夫远征（1818年）止。')],
                   ratings={}, source=WR, reason_en=TAG[0] + 'S217 C083 test (R4 a; D6 a: a polity c. 1637–1818)')

# --- Caucasian Imamate (C094)
IM_EN = ('S217 C094. The Islamic state of the imams of Dagestan and Chechnya, which imposed sharia in place of customary law (adat) and was governed by the imam with '
         'his council (divan) and military-administrative deputies (naibs) over districts that paid taxes to its treasury and raised its army (enwiki). Starts in 1828, '
         'when Ghazi Muhammad of Gimry was proclaimed imam and began the holy war (Caucasian Knot: "1828 or 1829"); Hamzat Bek took Khunzakh and destroyed the Avar '
         'khans\' family (1834), and Shamil, imam from 1834, survived Akhulgo (1839), extended his rule over Chechnya (1840), defeated Vorontsov at Dargo (1845) and '
         'governed from Vedeno. Ends in 1859 with the fall of Vedeno (April) and Shamil\'s surrender at Gunib (25 August O.S. / 6 September 1859) (Britannica; Caucasian '
         'Knot). ' + T_A[0] + '1828 (the imams\' letters and the Russian military reports).')
IM_ZH = ('S217 C094。达吉斯坦与车臣诸伊玛目之伊斯兰国家，以沙里亚取代习惯法（阿达特），由伊玛目偕其议会（迪万）与军政副手（纳伊卜）治理，诸区向其国库纳税并为其出兵（英文维基）。1828年为始：'
         '吉姆雷之加齐·穆罕默德被推为伊玛目并发动圣战（高加索结：“1828或1829年”）；哈姆扎特·贝克取洪扎赫，灭阿瓦尔汗族（1834年），1834年起任伊玛目之沙米勒于阿胡尔戈之围（1839年）后幸存，'
         '将统治扩及车臣（1840年），于达尔戈败沃龙佐夫（1845年），驻韦杰诺施政。1859年终：韦杰诺陷落（4月），沙米勒于古尼布投降（旧历8月25日／1859年9月6日）（《不列颠百科全书》；高加索结）。'
         + T_A[1] + '1828年（诸伊玛目之书信与俄国军报）。')
IMA = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Caucasian Imamate', 'name_zh': '高加索伊玛目国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Caucasian Imamate', 'wikidata': 'Q2088141', 'founder_en': 'Ghazi Muhammad', 'founder_zh': '加齐·穆罕默德'},
                   spans=[SP(1828, 1859, W + ';' + KU_CW + ';' + BRIT_SHA, IM_EN, IM_ZH)],
                   phases=[P(1828, 1834, 'Ghazi Muhammad and Hamzat Bek', '加齐·穆罕默德与哈姆扎特·贝克',
                             'From Ghazi Muhammad\'s proclamation (1828): the attack on Khunzakh, Kizlyar (1831), Gimry (1832), Hamzat Bek and the destruction of the Avar khans (1834), until his murder (1834).',
                             '自加齐·穆罕默德被推为伊玛目（1828年）起：攻洪扎赫，基兹利亚尔（1831年），吉姆雷（1832年），哈姆扎特·贝克与阿瓦尔汗族之灭（1834年），至其遇刺（1834年）止。'),
                           P(1834, 1840, 'Shamil in the Avar mountains', '阿瓦尔山中之沙米勒',
                             'From Shamil\'s election (1834): the war in Avaria, the Tilitl truce (1837), the siege of Akhulgo (1839), until the Chechen rising brought him to Chechnya (1840).',
                             '自沙米勒当选（1834年）起：阿瓦尔之战，季利特尔停战（1837年），阿胡尔戈之围（1839年），至车臣起义迎其入车臣（1840年）止。'),
                           P(1840, 1859, 'Shamil\'s imamate', '沙米勒之伊玛目国',
                             'From the Chechen rising (1840): the naibates, Akhulgo\'s aftermath, Dargo (1845), Vedeno, the Crimean War, until Gunib (1859).',
                             '自车臣起义（1840年）起：诸纳伊卜区，达尔戈（1845年），韦杰诺，克里米亚战争，至古尼布（1859年）止。')],
                   ratings={}, source=W + ';' + KU_CW, reason_en=TAG[0] + 'S217 C094')

# --- Circassian Confederation (C095; D8 a)
CI_EN = ('S217 C095 (test). The confederation of the western Circassians (the Ubykhs, Shapsugs, Abzakhs and others) under the Parliament of Independence (the Great Free '
         'Assembly, mejlis) proclaimed at Sochi on 13 June 1861 with Qerandiqo Berzeg as its chairman (enwiki "Parliament of Independence (Circassia)"). D8 a: it divided '
         'the remaining lands into thirteen administrative districts, began a single law code (Aheku.net), negotiated with Alexander II (September 1861) and sent envoys '
         'to Constantinople, Paris and London (1861–1862; Eurasia Daily Monitor): a union with standing common institutions acting externally (I5 v1.12) that held its land '
         'for three years (I3). The parliament moved to Mutykhwa (1862) and Qbaada (1864) as the Russian armies advanced. Ends in 1864: the last Circassian forces '
         'surrendered at Qbaada (21 May 1864) and the mass expulsion followed. ' + T_A[0] + '1861 (the parliament\'s acts and petitions; the Russian reports).')
CI_ZH = ('S217 C095（检验）。西切尔克斯诸部（乌比赫、沙普苏格、阿布扎赫等）在独立议会（大自由会议，梅吉利斯）下之联邦，该议会于1861年6月13日在索契宣告成立，以格兰迪科·别尔泽格为主席'
         '（英文维基“切尔克斯独立议会”）。D8 a：其将余地分为十三个行政区，着手统一法典（Aheku.net），与亚历山大二世谈判（1861年9月），并遣使君士坦丁堡、巴黎与伦敦（1861—1862年；《欧亚每日观察》）：'
         '有常设共同机构对外代表之联盟（I5 v1.12），据其地三年（I3）。随俄军推进，议会迁至穆特赫瓦（1862年）与克巴阿达（1864年）。1864年终：最后之切尔克斯武装于克巴阿达投降（1864年5月21日），'
         '继之以大规模驱逐。' + T_A[1] + '1861年（议会之文告与请愿；俄国报告）。')
CIR = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Circassian Confederation', 'name_zh': '切尔克斯联邦',
                           'qualifier_en': '1861–1864', 'qualifier_zh': '1861—1864年', 'enwiki': 'Parliament of Independence (Circassia)', 'wikidata': 'Q5121361',
                           'founder_en': 'Qerandiqo Berzeg', 'founder_zh': '格兰迪科·别尔泽格'},
                   spans=[SP(1861, 1864, W + ';' + RICH_CIR + ';' + JT_CIR, CI_EN, CI_ZH, cert='disputed')],
                   phases=[P(1861, 1864, 'The Parliament of Independence', '独立议会',
                             'From the Sochi assembly (1861): the districts and the law code, the embassies to Constantinople, Paris and London, the Russian offensive, until Qbaada (1864).',
                             '自索契大会（1861年）起：诸区与法典，赴君士坦丁堡、巴黎与伦敦之使团，俄军攻势，至克巴阿达（1864年）止。')],
                   ratings={}, source=W + ';' + RICH_CIR, reason_en=TAG[0] + 'S217 C095 test (R4 a; D8 a: a polity 1861–1864)')
ADDS = [TAR, KAI, AVA, KAB, AKU, GAZ, DER, MEK, IMA, CIR]
assert ADDS == ['P%05d' % i for i in range(2016, 2026)], ADDS

# ------------------------------------------------------------------ 2. names
NAMES = [(TAR, 'alternative', 'Gazikumukh Shamkhalate', '加济库穆赫沙姆哈尔国', '1448', '1641', W, 'The Lak historiography\'s name for the shamkhalate before the move to Tarki (enwiki: no source before the 1950s uses it)', '拉克史学对迁塔尔基前沙姆哈尔国之称（英文维基：1950年代前无文献用此名）'),
         (KAI, 'alternative', 'Kara-Kaitag', '卡拉—凯塔格', '', '', W, 'Kara-Qaytaq of the Persian and Ottoman records; Khaidak in the Arabic geographers', '波斯与奥斯曼记载之卡拉—凯塔格；阿拉伯地理学家称海达克'),
         (AVA, 'alternative', 'Avar Nutsalate', '阿瓦尔努察尔国', '', '', W, 'Avar Nutsallhi; also Khundzia or Avaria (enwiki)', '阿瓦尔努察尔国；亦称洪齐亚或阿瓦里亚（英文维基）'),
         (KAB, 'alternative', 'Greater Kabarda', '大卡巴尔达', '', '', W, 'The grand prince\'s Kabarda after the separation of Lesser Kabarda (late 16th century)', '小卡巴尔达分立（16世纪末）后大公之卡巴尔达'),
         (AKU, 'alternative', 'Akusha union', '阿库沙联盟', '', '', W, 'Akushinsky soyuz, Dargo or Darga in the chronicles', '阿库沙联盟，编年史称达尔戈或达尔加'),
         (GAZ, 'alternative', 'Kazikumukh Khanate', '卡济库穆赫汗国', '', '', W, 'The Russian spelling (Kazikumukhskoe khanstvo); Kura-Kazikumukh khanate from 1789', '俄文拼法；1789年起称库拉—卡济库穆赫汗国'),
         (IMA, 'alternative', 'Imamate of Dagestan and Chechnya', '达吉斯坦与车臣伊玛目国', '', '', W, 'The North Caucasian Imamate', '北高加索伊玛目国'),
         (CIR, 'alternative', 'Parliament of Independence', '独立议会', '', '', W, 'The Great Free Assembly (mejlis) that governed the confederation', '治理联邦之大自由会议（梅吉利斯）')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS (every row against enwiki and ruwiki; list notes name the lists)
def R(pid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=WR, lst=('ruwiki', '俄文维基'), alt_en='', alt_zh=''):
    f = dict(certainty=cert, start_precision=sp, end_precision=ep, is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    return d.add_ruler(pid, source=src, name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, **f)
FL = dict(sp='floruit', ep='unknown')

# --- Shamkhalate of Tarki (ruwiki "Tarkovskoe shamkhalstvo", "Kazikumukhskoe shamkhalstvo" and "Shamkhal" lists; enwiki "Shamkhalate of Tarki")
LT = ('ruwiki "Tarkovskoe shamkhalstvo", "Shamkhal"', '俄文维基“塔尔基沙姆哈尔国”“沙姆哈尔”')
SH = 'title.shamkhal'
for en, zh, s, e, kw, cert, xe, xz in [
        ('Girey-shamkhal', '吉雷沙姆哈尔', 1448, 1462, dict(sp='circa'), 'disputed', 'son of Surkhay-shamkhal I; a hajji', '苏尔海沙姆哈尔一世之子；哈吉'),
        ('Umalat I', '乌马拉特一世', 1462, 1475, {}, 'disputed', 'son of Surkhay-shamkhal I', '苏尔海沙姆哈尔一世之子'),
        ('Ghazi-Sultan-shamkhal', '加齐—苏丹沙姆哈尔', 1485, '', FL, 'disputed', 'son of Umalat I; the shawkhal "padishah" of the record of 1485 and "vali of Dagestan" of 1494/1495, c. 1500', '乌马拉特一世之子；1485年记载之沙夫哈尔“帕迪沙”与1494/1495年之“达吉斯坦瓦利”，约1500年'),
        ('Budai I', '布代一世', 1500, '', FL, 'disputed', 'son of Umalat I, early 16th century', '乌马拉特一世之子，16世纪初'),
        ('Usmi-shamkhal', '乌斯米沙姆哈尔', 1510, '', FL, 'disputed', 'grandson of Budai I, first quarter of the 16th century', '布代一世之孙，16世纪前四分之一'),
        ('Umalat II', '乌马拉特二世', 1530, 1551, dict(sp='floruit', ep='circa'), 'disputed', 'second quarter of the 16th century; mentioned 1551', '16世纪第二个四分之一；1551年见于记载'),
        ('Budai II', '布代二世', 1551, 1567, dict(sp='circa'), 'probable', 'son of Umalat II; sent the embassy with an elephant to Ivan IV (1556); fell with his son Surkhay fighting the Russians at the Sunzha (1567; enwiki dates it 1566–1567)', '乌马拉特二世之子；携大象使伊凡四世（1556年）；与其子苏尔海战死于孙扎河抗俄（1567年；英文维基作1566—1567年）'),
        ('Chopan-shamkhal', '乔潘沙姆哈尔', 1569, 1605, dict(ep='circa'), 'disputed', 'son of Budai II, elected 1569 (enwiki); enwiki\'s list gives 1571–1588; Ildar I is listed beside him (c. 1567–1586) in ruwiki', '布代二世之子，1569年当选（英文维基）；英文维基之表作1571—1588年；俄文维基并列伊尔达尔一世（约1567—1586年）'),
        ('Surkhay III', '苏尔海三世', 1605, 1609, {}, 'probable', 'son of Chopan (numbered II in some lists)', '乔潘之子（部分表编为二世）'),
        ('Adil-Girey I', '阿迪尔—吉雷一世', 1609, 1614, {}, 'probable', 'son of Surkhay III; fought the Russians in 1594 and at Karaman (1605)', '苏尔海三世之子；1594年及卡拉曼之战（1605年）抗俄'),
        ('Andiy-shamkhal', '安季沙姆哈尔', 1614, 1623, {}, 'probable', 'son of Chopan', '乔潘之子'),
        ('Ildar II', '伊尔达尔二世', 1623, 1635, {}, 'probable', 'son of Surkhay III', '苏尔海三世之子'),
        ('Aidemir', '艾杰米尔', 1635, 1641, {}, 'probable', 'son of Sultan-Mut of Endirey, Chopan\'s son', '恩迪雷的苏丹—穆特之子，乔潘之孙'),
        ('Surkhay IV', '苏尔海四世', 1641, 1667, {}, 'probable', 'grandson of Surkhay III; won at Germenchik (1651) and at the Sunzha fort (1653) (enwiki: Surkhay III, 1641–1667)', '苏尔海三世之孙；胜于格尔缅奇克（1651年）与孙扎要塞（1653年）（英文维基作苏尔海三世，1641—1667年）'),
        ('Budai III', '布代三世', 1668, 1692, {}, 'probable', 'grandson of Andiy; wars with Iran and Russia, protector of the Old Believer Cossacks (enwiki: Budai II, 1667–1692)', '安季之孙；与伊朗及俄国交战，庇护旧礼仪派哥萨克（英文维基作布代二世，1667—1692年）'),
        ('Murtazali I', '穆尔塔扎利一世', 1692, 1704, {}, 'probable', 'son of Budai III', '布代三世之子'),
        ('Khan-shamkhal', '汗沙姆哈尔', 1704, 1704, {}, 'disputed', 'son of Bammat, killed by his nephew in the year of his accession', '巴马特之子，即位当年为其侄所杀'),
        ('Umalat III', '乌马拉特三世', 1704, 1719, {}, 'probable', 'son of Khan-shamkhal', '汗沙姆哈尔之子'),
        ('Adil-Girey II', '阿迪尔—吉雷二世', 1719, 1725, {}, 'probable', 'son of Budai III; Peter I\'s ally in 1722, he attacked the Holy Cross fortress (1725), was captured and exiled; the title was abolished', '布代三世之子；1722年为彼得一世之盟友，攻圣十字要塞（1725年），被俘流放；称号被废'),
        ('Khasbulat', '哈斯布拉特', 1734, 1758, {}, 'probable', 'son of Adil-Girey II, restored by Nader (1734); ruled with interruptions', '阿迪尔—吉雷二世之子，纳迪尔复立（1734年）；在位时有中断'),
        ('Mekhti I', '梅赫季一世', 1758, 1763, {}, 'probable', 'son of Murtazali I ("the Dried")', '穆尔塔扎利一世之子（“干瘪者”）'),
        ('Bammat I', '巴马特一世', 1763, 1765, {}, 'probable', 'grandson of Ildar ("the Toothless"), lord of Kazanishche; claimant from 1747; driven out in 1765', '伊尔达尔之孙（“无齿者”），卡扎尼谢之主；1747年起争位；1765年被逐'),
        ('Murtuz-Ali II', '穆尔图兹—阿里二世', 1765, 1785, {}, 'probable', 'son of Mekhti I; allied with Fath-Ali Khan of Quba', '梅赫季一世之子；与库巴之法特赫—阿里汗结盟'),
        ('Bammat II', '巴马特二世', 1786, 1797, {}, 'probable', 'son of Mekhti I, half-brother of Murtuz-Ali II', '梅赫季一世之子，穆尔图兹—阿里二世之异母弟'),
        ('Mekhti II', '梅赫季二世', 1797, 1800, {}, 'probable', 'son of Bammat II, confirmed by Paul I (1797); swore allegiance on 18 June 1800 and ruled as a Russian vassal and lieutenant-general to 1830', '巴马特二世之子，经保罗一世确认（1797年）；1800年6月18日宣誓效忠，此后以俄国藩属与中将身份统治至1830年')]:
    R(TAR, en, zh, s, e, SH, cert=cert, x_en=xe, x_zh=xz, lst=LT, **kw)
for en, zh, s, e, xe, xz in [('Ildar III', '伊尔达尔三世', 1735, 1747, 'Ildar of Kazanishche, made shamkhal by the Crimean khan on the sultan\'s order against Khasbulat (enwiki "Gazikumukh Khanate")', '卡扎尼谢的伊尔达尔，克里米亚汗奉苏丹之命立为沙姆哈尔以对抗哈斯布拉特（英文维基“加济库穆赫汗国”）'),
                             ('Ahmad-khan of Mekhtuli', '梅赫图利的艾哈迈德汗', 1735, 1735, 'named shamkhal by the Ottoman sultan; the title was soon given to Khasbulat (enwiki "Mehtuli Khanate")', '奥斯曼苏丹任为沙姆哈尔；旋改授哈斯布拉特（英文维基“梅赫图利汗国”）')]:
    R(TAR, en, zh, s, e, SH, role='rival_claimant', cert='disputed', x_en=xe, x_zh=xz, lst=LT)

# --- Kaitag Utsmiate (ruwiki "Utsmii" and "Kaitagskoe utsmiistvo", after Murtazaev 2015)
LK = ('ruwiki "Utsmii", "Kaitagskoe utsmiistvo" (after Murtazaev 2015)', '俄文维基“乌兹米”“凯塔格乌兹米国”（据穆尔塔扎耶夫2015）')
UT = 'title.utsmi'
for en, zh, s, e, kw, cert, xe, xz in [
        ('Sultan-Muhammad', '苏丹—穆罕默德', 1440, '', FL, 'disputed', 'son of Amir-Chupan II; the 1440s', '阿米尔—乔潘二世之子；1440年代'),
        ('Alilbek', '阿利尔贝克', 1466, '', FL, 'disputed', 'son of Sultan-Muhammad, c. 1466', '苏丹—穆罕默德之子，约1466年'),
        ('Amir-Shamkhal', '阿米尔—沙姆哈尔', 1550, '', FL, 'disputed', 'son of Alilbek, mid-16th century', '阿利尔贝克之子，16世纪中叶'),
        ('Hasan-Ali', '哈桑—阿里', '', 1578, dict(sp='unknown'), 'disputed', 'son of Amir-Shamkhal, until 1578', '阿米尔—沙姆哈尔之子，至1578年'),
        ('Sultan-Ahmad', '苏丹—艾哈迈德', 1578, 1588, {}, 'probable', 'son of Hasan-Ali', '哈桑—阿里之子'),
        ('Khan-Muhammad', '汗—穆罕默德', 1588, 1595, {}, 'probable', 'son of Sultan-Ahmad', '苏丹—艾哈迈德之子'),
        ('Amir-Hamza I', '阿米尔—哈姆扎一世', 1595, 1609, dict(ep='circa'), 'probable', 'son of Khan-Muhammad; 1608 or 1609', '汗—穆罕默德之子；1608或1609年'),
        ('Rustam-khan', '鲁斯塔姆汗', 1609, 1645, {}, 'probable', 'younger brother of Amir-Hamza I; expelled by the shah, who named his nephew (1645)', '阿米尔—哈姆扎一世之弟；为沙阿所逐，沙阿立其侄（1645年）'),
        ('Amirkhan-Sultan', '阿米尔汗—苏丹', 1645, 1659, {}, 'probable', 'son of Amir-Hamza I, the shah\'s nominee (investiture, a prince of the house)', '阿米尔—哈姆扎一世之子，沙阿所立（授职，家族成员）'),
        ('Ullubiy', '乌卢比', 1659, 1669, {}, 'probable', 'son of Rustam-khan', '鲁斯塔姆汗之子'),
        ('Ali-Sultan', '阿里—苏丹', 1670, 1696, {}, 'probable', 'interrupted by Husayn-khan of Quba (1688–1689)', '其间库巴的侯赛因汗曾据位（1688—1689年）'),
        ('Amir-Hamza II', '阿米尔—哈姆扎二世', 1696, 1706, {}, 'probable', 'son of Ali-Sultan', '阿里—苏丹之子'),
        ('Ahmad-khan of Quba', '库巴的艾哈迈德汗', 1706, 1711, {}, 'disputed', 'son of Husayn-khan of Quba, of a house related to the utsmis', '库巴的侯赛因汗之子，其家族与乌兹米有亲'),
        ('Ahmad-khan the Great', '大艾哈迈德汗', 1711, 1750, {}, 'probable', 'grandson of Rustam-khan; led the rising against Persia and fought Peter I and Nader', '鲁斯塔姆汗之孙；领导反波斯起事，抗彼得一世与纳迪尔'),
        ('Amir-Hamza III', '阿米尔—哈姆扎三世', 1751, 1787, {}, 'probable', 'grandson of Ahmad-khan; led the coalition that won at Gavdushan (1774)', '艾哈迈德汗之孙；率联军胜于加夫杜尚（1774年）'),
        ('Ustar-khan', '乌斯塔尔汗', 1788, 1790, {}, 'probable', 'brother of Amir-Hamza III', '阿米尔—哈姆扎三世之弟'),
        ('Ali-bek', '阿里—贝克', 1790, 1796, {}, 'probable', 'son of Amir-Hamza III', '阿米尔—哈姆扎三世之子'),
        ('Rustam-khan II', '鲁斯塔姆汗二世', 1796, 1800, {}, 'probable', 'cousin of Ali-bek; again 1801–1804', '阿里—贝克之堂兄弟；1801—1804年复位'),
        ('Razi-bek', '拉济—贝克', 1800, 1801, {}, 'probable', 'son of Amir-Hamza III', '阿米尔—哈姆扎三世之子'),
        ('Rustam-khan II', '鲁斯塔姆汗二世', 1801, 1804, {}, 'probable', 'second tenure', '第二次在位'),
        ('Ali-khan', '阿里汗', 1804, 1809, {}, 'probable', 'son of Ustar-khan', '乌斯塔尔汗之子'),
        ('Adil-khan', '阿迪尔汗', 1809, 1820, {}, 'probable', 'son of Ustar-khan; swore allegiance to Russia with his son as a hostage at Derbent; deposed and the dignity abolished (January 1820; ruwiki\'s list ends his rule in 1819)', '乌斯塔尔汗之子；以其子为质于杰尔宾特而宣誓效忠俄国；被废，尊号撤除（1820年1月；俄文维基之表作1819年止）')]:
    R(KAI, en, zh, s, e, UT, cert=cert, x_en=xe, x_zh=xz, lst=LK, src=WR + (';' + ALIEV_KAI if en == 'Adil-khan' else ''), **kw)
R(KAI, 'Husayn-khan of Quba', '库巴的侯赛因汗', 1688, 1689, UT, role='monarch', cert='disputed', x_en='held the title against Ali-Sultan for about a year', x_zh='与阿里—苏丹争位约一年', lst=LK)

# --- Avar Khanate (ruwiki "Avarskoe khanstvo" list, checked against "Dinastiya avarskikh nutsalov"; enwiki "Umma Khan V")
LA = ('ruwiki "Avarskoe khanstvo", "Dinastiya avarskikh nutsalov"', '俄文维基“阿瓦尔汗国”“阿瓦尔努察尔王朝”')
NU = 'title.nutsal'
for en, zh, s, e, kw, cert, xe, xz in [
        ('Andunik', '安杜尼克', 1460, 1485, dict(sp='circa'), 'disputed', 'son of Ibrahim I; the nutsal list gives 1460–1486', '易卜拉欣一世之子；努察尔表作1460—1486年'),
        ('Bulach I', '布拉奇一世', 1485, 1510, {}, 'disputed', 'nephew of Andunik, son of Muhammad-Mirza', '安杜尼克之侄，穆罕默德—米尔扎之子'),
        ('Amir-Hamza I', '阿米尔—哈姆扎一世', 1510, 1523, dict(ep='circa'), 'disputed', 'grandson of Bulach I', '布拉奇一世之孙'),
        ('Shaban', '沙班', 1523, '', FL, 'disputed', 'mentioned 1523/1524, perhaps son of Amir-Hamza I', '1523/1524年见于记载，或为阿米尔—哈姆扎一世之子'),
        ('Nutsal-khan I', '努察尔汗一世', 1540, 1546, {}, 'disputed', 'perhaps son of Amir-Hamza I or of Umma-khan, son of Bulach (the nutsal list places Umma-khan before him, to 1540)', '或为阿米尔—哈姆扎一世之子，或为布拉奇之子乌玛汗之子（努察尔表于其前列乌玛汗，至1540年）'),
        ('Andunik II', '安杜尼克二世', 1546, 1569, {}, 'probable', 'died December 1569', '1569年12月卒'),
        ('Barti I', '巴尔季一世', 1569, 1570, {}, 'disputed', 'son of Andunik II', '安杜尼克二世之子'),
        ('Muhammad-Shvankhal', '穆罕默德—什万哈尔', 1578, 1589, dict(sp='circa'), 'disputed', 'son of Turarav, Andunik II\'s brother (the nutsal list: Tuchalav-Muhammad-shamkhal, 1578–1589)', '安杜尼克二世之弟图拉拉夫之子（努察尔表：图恰拉夫—穆罕默德—沙姆哈尔，1578—1589年）'),
        ('Shvankhal-nutsal I', '什万哈尔努察尔一世', 1589, 1596, dict(ep='circa'), 'disputed', 'son of the preceding, perhaps the same as Kanbuluk; until before 1596', '前者之子，或与坎布卢克为同一人；至1596年前'),
        ('Ibrahim II', '易卜拉欣二世', 1600, '', FL, 'disputed', 'mentioned 1600/1601', '1600/1601年见于记载'),
        ('Mahdi I', '马赫迪一世', 1610, '', FL, 'disputed', 'mentioned 1610 and c. 1614', '1610年与约1614年见于记载'),
        ('Umma-khan the Just', '公正者乌玛汗', 1620, 1634, dict(sp='circa'), 'disputed', 'son of Shvankhal-nutsal; to 1634/1635', '什万哈尔努察尔之子；至1634/1635年'),
        ('Amir-Hamza II', '阿米尔—哈姆扎二世', 1634, 1646, {}, 'disputed', 'son of Barti-Kikhilav', '巴尔季—基希拉夫之子'),
        ('Muldar-mirza', '穆尔达尔—米尔扎', 1650, '', FL, 'disputed', 'mentioned 1650 (the nutsal list: Ildar-mirza, 1646–1660)', '1650年见于记载（努察尔表：伊尔达尔—米尔扎，1646—1660年）'),
        ('Dugri I', '杜格里一世', 1656, 1667, dict(sp='floruit'), 'disputed', 'mentioned from 1656; died 1667/1668', '1656年起见于记载；卒于1667/1668年'),
        ('Muhammad-nutsal II', '穆罕默德努察尔二世', 1668, 1687, {}, 'probable', 'son of Dugri I', '杜格里一世之子'),
        ('Umma-khan II', '乌玛汗二世', 1688, 1698, {}, 'probable', 'son of Muhammad-nutsal II', '穆罕默德努察尔二世之子'),
        ('Dugri II', '杜格里二世', 1698, 1706, {}, 'probable', 'son of Umma-khan II; the nutsal list places Andunik III in 1703–1706', '乌玛汗二世之子；努察尔表将安杜尼克三世置于1703—1706年'),
        ('Umma-khan III', '乌玛汗三世', 1706, 1709, {}, 'disputed', 'son of Dugri II', '杜格里二世之子'),
        ('Muhammad-nutsal III', '穆罕默德努察尔三世', 1709, 1722, dict(ep='circa'), 'disputed', 'son of Dugri II; to 1713 or 1725', '杜格里二世之子；至1713或1725年'),
        ('Umma-khan IV', '乌玛汗四世', 1722, 1735, dict(sp='circa'), 'disputed', 'with his brother Khankalav as co-ruler (1722–1730)', '其弟汗卡拉夫为共治者（1722—1730年）'),
        ('Nutsal-khan II', '努察尔汗二世', 1735, 1744, {}, 'probable', 'son of Umma-khan; fought Nader', '乌玛汗之子；抗纳迪尔'),
        ('Mahmud-khan', '马哈茂德汗', 1744, '', dict(ep='unknown'), 'disputed', 'from 1744', '1744年起'),
        ('Muhammad-nutsal IV', '穆罕默德努察尔四世', 1755, 1774, dict(sp='circa'), 'probable', 'son of Umma-khan IV; killed by the Akusha men during talks with Fath-Ali Khan (1774)', '乌玛汗四世之子；于与法特赫—阿里汗谈判时为阿库沙人所杀（1774年）'),
        ('Umma Khan V', '乌玛汗五世', 1774, 1801, {}, 'probable', 'son of Muhammad-nutsal IV, "the Great"; died at Balakan 22 March 1801 (enwiki; ruwiki\'s list: April 1800)', '穆罕默德努察尔四世之子，“大者”；1801年3月22日卒于巴拉肯（英文维基；俄文维基之表作1800年4月）'),
        ('Gebek-khan', '格别克汗', 1801, 1801, {}, 'disputed', 'brother of Umma Khan V, briefly', '乌玛汗五世之弟，短暂在位'),
        ('Sultan Ahmad-khan', '苏丹·艾哈迈德汗', 1801, 1803, {}, 'probable', 'of the Mekhtuli house, married Umma Khan\'s widow and took the title; swore allegiance to Russia (April 1803); khan to 1823', '梅赫图利家族出身，娶乌玛汗之遗孀而称汗；宣誓效忠俄国（1803年4月）；为汗至1823年')]:
    R(AVA, en, zh, s, e, NU, cert=cert, x_en=xe, x_zh=xz, lst=LA, src=WR if en not in ('Umma Khan V',) else W + ';ruwiki', **kw)

# --- Kabardia (ruwiki "Knyazya-valii Kabardy"; enwiki "Grand Prince of Kabardia"; the 15th century after al-'Uqud al-Jawhariyya as given by enwiki)
LKB = ('ruwiki "Knyazya-valii Kabardy"; enwiki "Grand Prince of Kabardia"', '俄文维基“卡巴尔达瓦利诸公”；英文维基“卡巴尔达大公”')
LKM = ('enwiki "Grand Prince of Kabardia" (after al-\'Uqud al-Jawhariyya)', '英文维基“卡巴尔达大公”（据《珠玉之链》）')
GP = 'title.grand_prince'
for en, zh, s, e, kw, cert, xe, xz, lst, src in [
        ('Qirqilish', '基尔基利什', 1445, 1452, dict(sp='circa', ep='circa'), 'disputed', 'descendant of Tabuldu; ruled seven years and was killed hunting (the 1440s–1450s)', '塔布尔杜之后裔；在位七年，狩猎时被杀（1440—1450年代）', LKM, W + ';' + DRUZH_24),
        ('Minbolet', '明博列特', 1452, 1468, dict(sp='circa', ep='circa'), 'disputed', 'brother of Qirqilish, chosen by the council of elders; ruled sixteen years and sixteen days and converted to Islam in his fifth year', '基尔基利什之弟，经长老会推选；在位十六年零十六日，于第五年改宗伊斯兰', LKM, W + ';' + DRUZH_24),
        ('Bora', '博拉', 1470, '', FL, 'disputed', 'son of Minbolet, the 1470s', '明博列特之子，1470年代', LKM, W + ';' + DRUZH_24),
        ('Jilakhstan', '日拉赫斯坦', '', 1491, dict(sp='unknown'), 'disputed', 'son of Minbolet; defeated his cousin Qeytuqo with Aq Qoyunlu and Shirvan support; died 1491', '明博列特之子；得白羊王朝与希尔万之助击败其堂兄弟凯图科；卒于1491年', LKM, W + ';' + DRUZH_24),
        ('Talostan', '塔洛斯坦', 1491, '', FL, 'disputed', 'killed his nephew Mirza and ruled alone in the last years of the 15th century', '杀其侄米尔扎，15世纪末年独掌其国', LKM, W + ';' + DRUZH_24),
        ('Inarmas', '伊纳尔马斯', 1500, '', FL, 'disputed', 'son of Tabuldu in the Russian genealogies, early 16th century', '俄国谱牒中塔布尔杜之子，16世纪初', LKB, WR),
        ('Beslan', '别斯兰', 1510, 1535, dict(sp='floruit', ep='circa'), 'disputed', 'Beslan the Fat, son of Jankhot; codified the Kabardian law and estates; died in the 1530s', '胖子别斯兰，占霍特之子；编定卡巴尔达法律与等级；卒于1530年代', LKB, WR),
        ('Idar', '伊达尔', 1525, 1538, dict(sp='floruit', ep='circa'), 'disputed', 'son of Inarmas; died 1537/1538', '伊纳尔马斯之子；卒于1537/1538年', LKB, WR),
        ('Qeytuqo', '凯图科', 1538, 1554, dict(sp='circa', ep='circa'), 'disputed', 'son of Beslan; to the 1550s', '别斯兰之子；至1550年代', LKB, WR),
        ('Temryuk Idarovich', '捷姆留克·伊达罗维奇', 1554, 1571, {}, 'probable', 'eldest son of Idar; allied with Ivan IV (1557), whose wife Maria (Kuchenei) was his daughter (1561); died 1571', '伊达尔之长子；与伊凡四世结盟（1557年），其女玛丽亚（库切涅伊）嫁伊凡（1561年）；卒于1571年', LKB, WR),
        ('Shiapshuk Kaytukov', '希亚普舒克·凯图科夫', 1571, 1578, {}, 'disputed', 'eldest son of Qeytuqo (ruwiki; enwiki has Kambulat from 1571)', '凯图科之长子（俄文维基；英文维基以坎布拉特自1571年起）', LKB, WR),
        ('Kambulat Idarovich', '坎布拉特·伊达罗维奇', 1578, 1589, {}, 'probable', 'youngest son of Idar; died 1589', '伊达尔之幼子；卒于1589年', LKB, WR),
        ('Aslanbek Kaytukov', '阿斯兰别克·凯图科夫', 1589, 1589, {}, 'disputed', 'son of Qeytuqo', '凯图科之子', LKB, WR),
        ('Yansokh Kaytukov', '扬索赫·凯图科夫', 1589, 1592, dict(ep='circa'), 'disputed', 'youngest son of Qeytuqo; ruwiki 1589; enwiki to the 1590s (died between 1592 and 1596)', '凯图科之幼子；俄文维基作1589年；英文维基作至1590年代（卒于1592—1596年间）', LKB, WR),
        ('Kaytuk Kaytukov', '凯图克·凯图科夫', 1592, 1609, dict(sp='circa'), 'disputed', 'son of Qeytuqo Beslanov (ruwiki: 1589–1609; not in enwiki\'s list)', '凯图科·别斯兰诺夫之子（俄文维基：1589—1609年；英文维基之表无此人）', LKB, WR),
        ('Sholokh Tapsarukov', '肖洛赫·塔普萨鲁科夫', 1609, 1616, {}, 'probable', 'grandson of Talostan; died 1616', '塔洛斯坦之孙；卒于1616年', LKB, WR),
        ('Kudenet Kambulatovich', '库杰涅特·坎布拉托维奇', 1616, 1624, {}, 'probable', 'son of Kambulat; died 1624', '坎布拉特之子；卒于1624年', LKB, WR),
        ('Alegukho Sheganukov', '阿列古科·舍加努科夫', 1624, 1654, {}, 'probable', 'grandson of Shiapshuk; died 1654', '希亚普舒克之孙；卒于1654年', LKB, WR),
        ('Hatokhshoqo Kaziev', '哈托赫肖科·卡济耶夫', 1654, 1672, {}, 'probable', 'founder of the Atazhukin house', '阿塔茹金家族之祖', LKB, WR),
        ('Misost Kaziev', '米索斯特·卡济耶夫', 1672, 1695, {}, 'probable', 'founder of the Misostov house', '米索斯托夫家族之祖', LKB, WR),
        ('Kurgoko Atazhukin', '库尔戈科·阿塔茹金', 1695, 1709, dict(sp='circa', ep='circa'), 'probable', 'son of Hatokhshoqo; won at Kanzhal (1708); died 1709/1710', '哈托赫肖科之子；胜于坎扎尔（1708年）；卒于1709/1710年', LKB, WR),
        ('Atazhuko Misostov', '阿塔茹科·米索斯托夫', 1709, 1721, dict(sp='circa'), 'probable', 'son of Misost', '米索斯特之子', LKB, WR),
        ('Islambek Misostov', '伊斯兰别克·米索斯托夫', 1721, 1732, {}, 'probable', 'son of Misost', '米索斯特之子', LKB, WR),
        ('Tatarkhan Bekmurzin', '塔塔尔汗·别克穆尔津', 1732, 1737, {}, 'probable', 'eldest son of Bekmurza Jambulatov', '别克穆尔扎·占布拉托夫之长子', LKB, WR),
        ('Aslanbek Kaytukin', '阿斯兰别克·凯图金', 1737, 1746, {}, 'probable', 'eldest son of Kaytuko Jambulatov', '凯图科·占布拉托夫之长子', LKB, WR),
        ('Batoko Jambulatov', '巴托科·占布拉托夫', 1746, 1749, {}, 'probable', 'fourth son of Bekmurza', '别克穆尔扎之第四子', LKB, WR),
        ('Bamat Kurgokin', '巴马特·库尔戈金', 1749, 1762, {}, 'probable', 'eldest son of Kurgoko (enwiki: Jembulat 1749–1753 and Bemat 1752–1762)', '库尔戈科之长子（英文维基：占布拉特1749—1753年，别马特1752—1762年）', LKB, WR),
        ('Kasay Atazhukin', '卡赛·阿塔茹金', 1762, 1773, {}, 'probable', 'eldest son of Atazhuko Misostov', '阿塔茹科·米索斯托夫之长子', LKB, WR),
        ('Jankhot Tatarkhanov', '占霍特·塔塔尔汗诺夫', 1773, 1785, {}, 'probable', 'second son of Tatarkhan', '塔塔尔汗之次子', LKB, WR),
        ('Misost Bamatov', '米索斯特·巴马托夫', 1785, 1788, {}, 'probable', 'eldest son of Bamat', '巴马特之长子', LKB, WR),
        ('Atazhuko Hamurzin', '阿塔茹科·哈穆尔津', 1788, 1806, {}, 'probable', 'the strife of 1793–1809', '1793—1809年内争', LKB, WR),
        ('Atazhuko Atazhukin', '阿塔茹科·阿塔茹金', 1809, 1809, {}, 'probable', 'eldest son of Misost Bamatov', '米索斯特·巴马托夫之长子', LKB, WR),
        ('Kuchuk Dzhankhotov', '库丘克·占霍托夫', 1809, 1822, {}, 'probable', 'eldest son of Jankhot Tatarkhanov; the last grand prince, then chairman of the Kabardian Provisional Court (1822–1830)', '占霍特·塔塔尔汗诺夫之长子；末代大公，后任卡巴尔达临时法庭主席（1822—1830年）', LKB, WR + ';' + IVANOV_KPC)]:
    R(KAB, en, zh, s, e, GP, cert=cert, x_en=xe, x_zh=xz, lst=lst, src=src, **kw)

# --- Akusha-Dargo (ruwiki "Akusha-Dargo", list of qadis)
LQ = ('ruwiki "Akusha-Dargo" (list of qadis)', '俄文维基“阿库沙—达尔戈”（卡迪表）')
QA = 'title.qadi_akusha'
for en, zh, s, e, kw, cert, xe, xz in [
        ('Haji-Mahmud', '哈吉—马哈茂德', 1600, '', FL, 'disputed', 'son of Muhammad, late 16th – early 17th century, the first qadi known by name', '穆罕默德之子，16世纪末至17世纪初，首位知名之卡迪'),
        ('Abd al-Halim I', '阿卜杜勒—哈利姆一世', 1660, '', FL, 'disputed', 'son of Dinmuhammad, second half of the 17th century', '丁穆罕默德之子，17世纪下半叶'),
        ('Ayyub', '阿尤布', 1700, 1709, dict(sp='floruit'), 'disputed', 'early 18th century to 1709', '18世纪初至1709年'),
        ('Abd al-Halim II', '阿卜杜勒—哈利姆二世', 1709, 1712, dict(ep='circa'), 'disputed', 'ruwiki prints "1719–1712" (a slip)', '俄文维基印作“1719—1712年”（笔误）'),
        ('Aslubakar', '阿斯卢巴卡尔', '', 1730, dict(sp='unknown', ep='circa'), 'disputed', 'to the early 1730s', '至1730年代初'),
        ('Haji-Aygun', '哈吉—艾贡', 1730, 1766, dict(sp='circa'), 'probable', 'from the 1730s to 1766', '1730年代至1766年'),
        ('Abakar-Haji', '阿巴卡尔—哈吉', '', 1811, dict(sp='unknown'), 'probable', 'to 1811', '至1811年'),
        ('Zukhum', '祖胡姆', 1811, 1811, {}, 'disputed', 'briefly in 1811; again 1819–1827 as Russia\'s qadi', '1811年短暂在位；1819—1827年复为俄国所立之卡迪'),
        ('Muhammad', '穆罕默德', 1811, 1819, {}, 'probable', 'son of Abakar-Haji; deposed after Yermolov\'s campaign (1819); qadi again 1827–1847', '阿巴卡尔—哈吉之子；叶尔莫洛夫远征后被废（1819年）；1827—1847年复任卡迪')]:
    R(AKU, en, zh, s, e, QA, role='head_of_state', cert=cert, x_en=xe, x_zh=xz, lst=LQ, src=WR + ';' + ALIEV_AKU, **kw)

# --- Gazikumukh Khanate (ruwiki "Kazikumukhskoe khanstvo" and the rulers' articles; enwiki "Gazikumukh Khanate", "Surkhay II")
LG = ('ruwiki "Kazikumukhskoe khanstvo"; enwiki "Gazikumukh Khanate"', '俄文维基“卡济库穆赫汗国”；英文维基“加济库穆赫汗国”')
R(GAZ, 'Alibek II', '阿利贝克二世', 1642, '', 'title.khalklavchi', ep='unknown', cert='probable', x_en='son of Tuchelav, elected by the council (1642); his successors to 1700 are not listed', x_zh='图切拉夫之子，经议会推选（1642年）；至1700年之继任者未见于表', lst=LG)
for en, zh, s, e, kw, cert, xe, xz in [
        ('Surkhay I', '苏尔海一世', 1700, 1741, dict(sp='circa'), 'probable', 'Chulak-Surkhay, grandson of Alibek II, elected khan (1700); Ottoman khan of Shirvan 1728–1734; died 1748', '“独臂”苏尔海，阿利贝克二世之孙，选为汗（1700年）；1728—1734年为奥斯曼之希尔万汗；卒于1748年'),
        ('Murtazali-khan', '穆尔塔扎利汗', 1741, 1743, {}, 'probable', 'eldest son of Surkhay I; led the Dagestani army against Nader (1741)', '苏尔海一世之长子；率达吉斯坦军抗纳迪尔（1741年）'),
        ('Muhammad-khan', '穆罕默德汗', 1743, 1789, {}, 'probable', 'son of Surkhay I', '苏尔海一世之子'),
        ('Surkhay II', '苏尔海二世', 1789, 1820, {}, 'probable', 'Kun-Butta, son of Muhammad-khan, khan of Kumukh and Kura; deposed after Khosrekh (1820), died at Sogratl 1827', '“大父”，穆罕默德汗之子，库穆赫与库拉之汗；霍斯列赫之战后被废（1820年），1827年卒于索格拉特尔')]:
    R(GAZ, en, zh, s, e, 'title.khan', cert=cert, x_en=xe, x_zh=xz, lst=LG, src=WR + (';' + BS_UTS if en == 'Surkhay II' else ''), **kw)

# --- Derbent, Mekhtuli, the Imamate and the Circassian Confederation
R(DER, 'Muhammad Husayn Khan', '穆罕默德·侯赛因汗', 1747, 1759, 'title.khan', cert='probable', x_en='son of Imam Quli Khan; blinded by Fath-Ali Khan and died at Baku; Bakikhanov names Tahir Bey as the town\'s governor in 1759 (ruwiki\'s table: 1747–1765)', x_zh='伊玛姆·库利汗之子；为法特赫—阿里汗刺瞎，卒于巴库；巴基哈诺夫称1759年该城之长官为塔希尔·贝伊（俄文维基之表：1747—1765年）',
  lst=('enwiki "Derbent Khanate", "Fath-Ali Khan of Quba"; ruwiki "Derbentskoe khanstvo"', '英文维基“杰尔宾特汗国”“库巴的法特赫—阿里汗”；俄文维基“杰尔宾特汗国”'), src=WR + ';' + GE_FATALI)
LM_ = ('ruwiki "Mekhtulinskoe khanstvo"; enwiki "Mehtuli Khanate"', '俄文维基“梅赫图利汗国”；英文维基“梅赫图利汗国”')
for en, zh, s, e, kw, cert, xe, xz in [
        ('Ahmad-khan I', '艾哈迈德汗一世', 1637, '', FL, 'probable', 'son of Qara Mehdi; mentioned as ruler from 1637 (ruwiki: mentioned 1638–1640)', '卡拉·梅赫迪之子；1637年起见为统治者（俄文维基：1638—1640年见于记载）'),
        ('Mekhti II', '梅赫季二世', 1650, '', FL, 'disputed', 'mid-17th century', '17世纪中叶'),
        ('Pir-Muhammad', '皮尔—穆罕默德', 1700, '', FL, 'disputed', 'early 18th century', '18世纪初'),
        ('Mekhti III', '梅赫季三世', 1732, '', FL, 'disputed', 'mentioned 1732', '1732年见于记载'),
        ('Ahmad-khan II', '艾哈迈德汗二世', 1735, 1747, {}, 'probable', 'fought Nader at Andalal (1741); briefly named shamkhal by the sultan (1735); ruwiki to 1749', '于安达拉尔抗纳迪尔（1741年）；曾短暂被苏丹任为沙姆哈尔（1735年）；俄文维基作至1749年'),
        ('Mekhti IV', '梅赫季四世', 1749, 1773, {}, 'probable', '', ''),
        ('Ali-Sultan', '阿里—苏丹', 1773, 1807, {}, 'probable', 'in the coalition that won at Gavdushan (1774); died 1807 (enwiki; ruwiki 1809)', '参与胜于加夫杜尚之联盟（1774年）；卒于1807年（英文维基；俄文维基作1809年）'),
        ('Hasan-khan', '哈桑汗', 1807, 1818, {}, 'probable', 'elder son of Ali-Sultan; to Yermolov\'s campaign (1818); his son Ahmad III ruled as Russia\'s vassal (1824–1843)', '阿里—苏丹之长子；至叶尔莫洛夫远征（1818年）；其子艾哈迈德三世以俄国藩属身份统治（1824—1843年）')]:
    R(MEK, en, zh, s, e, 'title.khan', cert=cert, x_en=xe, x_zh=xz, lst=LM_, **kw)
LI = ('enwiki "Caucasian Imamate", "Ghazi Muhammad", "Hamzat Bek", "Imam Shamil"', '英文维基“高加索伊玛目国”“加齐·穆罕默德”“哈姆扎特·贝克”“伊玛目沙米勒”')
for en, zh, s, e, xe, xz, src in [('Ghazi Muhammad', '加齐·穆罕默德', 1828, 1832, 'proclaimed imam 1828 (some give 1829); fell at Gimry, 29 October (O.S. 17 October) 1832', '1828年被推为伊玛目（或作1829年）；1832年10月29日（旧历10月17日）战死于吉姆雷', W + ';' + KU_CW),
                                  ('Hamzat Bek', '哈姆扎特·贝克', 1832, 1834, 'son of an Avar noble; destroyed the Avar khans\' family (1834); murdered at Khunzakh, 1 October (O.S. 19 September) 1834', '阿瓦尔贵族之子；灭阿瓦尔汗族（1834年）；1834年10月1日（旧历9月19日）于洪扎赫遇刺', W),
                                  ('Shamil', '沙米勒', 1834, 1859, 'elected imam in 1834 (enwiki\'s infobox counts him from 1840); surrendered at Gunib, 25 August (O.S.) / 6 September 1859; died at Medina 1871', '1834年被推为伊玛目（英文维基信息框自1840年计）；1859年旧历8月25日／9月6日于古尼布投降；1871年卒于麦地那', W + ';' + BRIT_SHA)]:
    R(IMA, en, zh, s, e, 'title.imam', role='monarch', x_en=xe, x_zh=xz, lst=LI, src=src)
R(CIR, 'Qerandiqo Berzeg', '格兰迪科·别尔泽格', 1861, 1864, 'title.chairman_of_parliament', role='head_of_state', cert='probable',
  x_en='Haji Kerantukh Berzeg of the Ubykhs, chairman of the Parliament of Independence from 13 June 1861 to the surrender (1864)', x_zh='乌比赫之哈吉·克兰图赫·别尔泽格，1861年6月13日起任独立议会主席，至投降（1864年）',
  lst=('enwiki "Parliament of Independence (Circassia)"', '英文维基“切尔克斯独立议会”'), src=W + ';' + RICH_CIR)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows over each whole polity
T, F = 'true', 'false'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s or a), min(b, e or b)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else F, nen, nzh, cert, src)
            first = False
SUN = ('Sunni Islam (the Shafi\'i school)', '伊斯兰教逊尼派（沙斐仪学派）')
A(TAR, 'government_type', 'gov.mon', '', 0, 0, T, 'Shamkhals elected within one house (by the "red apple" custom), with the krym-shamkhal as heir and the beks', '沙姆哈尔由一家族内（依“红苹果”之俗）选出，以克里姆沙姆哈尔为储，偕诸贝克', src=WR)
A(TAR, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, *SUN, src=W)
A(TAR, 'language', 'lang.kumyk', 'official', 0, 0, T, 'Kumyk (Turkic), with Arabic as the written language; the language of the Kumukh period is disputed between Kumyk and Lak', '库梅克语（突厥语），以阿拉伯文为书面语；库穆赫时期之语言为库梅克语抑或拉克语有争议', cert='disputed', src=WR)
A(TAR, 'ethnic_group', 'eth.kumyk', 'ruling', 0, 0, T, 'Kumyks (the Lak historiography claims the house before the move to Tarki)', '库梅克人（拉克史学以迁塔尔基前之王族为拉克人）', cert='disputed', src=WR)
A(TAR, 'capital', 'place.kumukh', 'seat', 0, 1641, T, 'Ghazi-Kumukh in the Lak tradition; 16th-century Russian records call Tarki the shamkhal\'s town and Kumukh a residence', '拉克传统以加济库穆赫为都；16世纪俄国记载称塔尔基为沙姆哈尔之城，库穆赫为驻地', cert='disputed', src=WR)
A(TAR, 'capital', 'place.tarki', 'seat', 1641, 0, F, 'Tarki', '塔尔基', src=WR)
A(KAI, 'government_type', 'gov.mon.elective', '', 0, 0, T, 'Utsmis elected within the house by the Kaitag notables', '乌兹米由凯塔格显贵于家族内选出', src=WR)
A(KAI, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, *SUN, src=W)
A(KAI, 'language', 'lang.dargwa', 'official', 0, 0, T, 'Dargin (Kaitag dialect), with Kumyk, Tat and Arabic', '达尔金语（凯塔格方言），兼库梅克语、塔特语与阿拉伯文', src=WR)
A(KAI, 'ethnic_group', 'eth.dargin', 'ruling', 0, 0, T, 'Dargins (Kaitags), with Kumyks and Terekeme', '达尔金人（凯塔格人），兼库梅克人与捷列克梅人', src=WR)
A(KAI, 'capital', 'place.madzhalis', 'seat', 0, 0, T, 'Kala-Koreish and Urkarakh, later Madzhalis and Bashly', '卡拉—科列伊什与乌尔卡拉赫，后为马贾利斯与巴什雷', cert='disputed', src=WR)
A(AVA, 'government_type', 'gov.mon', '', 0, 0, T, 'Hereditary nutsals with the beks and the assemblies of the Avar communities', '世袭努察尔偕诸贝克与阿瓦尔村社大会', src=WR)
A(AVA, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Sunni Islam, prevailing in the 16th–17th centuries; Christian remnants into the 15th', '伊斯兰教逊尼派，16—17世纪占主导；基督教遗存延至15世纪', src=W)
A(AVA, 'language', 'lang.avar', 'official', 0, 0, T, 'Avar, with Arabic as the written language', '阿瓦尔语，以阿拉伯文为书面语', src=W)
A(AVA, 'ethnic_group', 'eth.caucasian_avar', 'ruling', 0, 0, T, 'Avars', '阿瓦尔人', src=W)
A(AVA, 'capital', 'place.khunzakh', 'seat', 0, 0, T, 'Khunzakh', '洪扎赫', src=W)
A(KAB, 'government_type', 'gov.mon.elective', '', 0, 0, T, 'The grand prince chosen by seniority in the house of Inal and confirmed by the khasa; princes (pshi) with their own villages', '大公依伊纳尔家族长幼推选、经哈萨确认；诸公（普希）各有其村', src=WR)
A(KAB, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Islam among the princes from the 15th century (Minbolet), spreading to the people in the 17th–18th; Circassian traditional religion and Christian survivals before', '15世纪起诸公奉伊斯兰（明博列特），17—18世纪传入民间；此前为切尔克斯传统宗教与基督教遗存', cert='disputed', src=W)
A(KAB, 'language', 'lang.kabardian', 'official', 0, 0, T, 'Kabardian (East Circassian)', '卡巴尔达语（东切尔克斯语）', src=W)
A(KAB, 'ethnic_group', 'eth.kabardian', 'ruling', 0, 0, T, 'Kabardians, with Abazins, Balkars, Ossetians and Ingush as dependants', '卡巴尔达人，以阿巴扎人、巴尔卡尔人、奥塞梯人与印古什人为附属', src=W)
A(AKU, 'government_type', 'gov.theo_republic', '', 0, 0, T, 'A union of rural communities under the qadi of Akusha with the councils of the member societies', '诸村社之联盟，由阿库沙卡迪偕各成员社会议会治理', src=WR)
A(AKU, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, *SUN, src=W)
A(AKU, 'language', 'lang.dargwa', 'official', 0, 0, T, 'Dargin, with Arabic as the written language', '达尔金语，以阿拉伯文为书面语', src=W)
A(AKU, 'ethnic_group', 'eth.dargin', 'ruling', 0, 0, T, 'Dargins', '达尔金人', src=W)
A(AKU, 'capital', 'place.akusha', 'seat', 0, 0, T, 'Akusha', '阿库沙', src=W)
A(GAZ, 'government_type', 'gov.mon.elective', '', 0, 0, T, 'The council (kat or divan) of viziers, qadis and commanders, which elected the ruler from the shamkhals\' branch', '由维齐尔、卡迪与将领组成之议会（卡特或迪万），自沙姆哈尔支系中选出统治者', src=W)
A(GAZ, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, *SUN, src=W)
A(GAZ, 'language', 'lang.lak', 'official', 0, 0, T, 'Lak, with Arabic as the written language', '拉克语，以阿拉伯文为书面语', src=W)
A(GAZ, 'ethnic_group', 'eth.lak', 'ruling', 0, 0, T, 'Laks, with Lezgin and Avar communities', '拉克人，兼列兹金与阿瓦尔村社', src=W)
A(GAZ, 'capital', 'place.kumukh', 'seat', 0, 0, T, 'Kumukh; Kurakh was the residence for the Kura lands', '库穆赫；库拉赫为库拉诸地之驻地', src=W)
A(DER, 'government_type', 'gov.mon', '', 0, 0, T, 'A hereditary khan in the former naib\'s family', '前纳伊卜家族之世袭汗', src=W)
A(DER, 'religion', 'rel.twelver_islam', 'official', 0, 0, T, 'Twelver Shia Islam (Bronevsky: all the townsmen of the Shia sect)', '伊斯兰教十二伊玛目派（布罗涅夫斯基：市民皆什叶派）', src=W)
A(DER, 'language', 'lang.persian', 'official', 0, 0, T, 'Persian, the language of the town', '波斯语，城市之语言', src=W)
A(DER, 'ethnic_group', 'eth.persian', 'ruling', 0, 0, T, 'Persians, with Tats, Shahsevans, Terekeme and Armenians', '波斯人，兼塔特人、沙赫塞万人、捷列克梅人与亚美尼亚人', src=W)
A(DER, 'capital', 'place.derbent', 'seat', 0, 0, T, 'Derbent', '杰尔宾特', src=W)
A(MEK, 'government_type', 'gov.mon', '', 0, 0, T, 'Hereditary khans of the Qara Mehdi line', '卡拉·梅赫迪一系之世袭汗', src=W)
A(MEK, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, *SUN, src=W)
A(MEK, 'language', 'lang.kumyk', 'official', 0, 0, T, 'Kumyk', '库梅克语', src=W)
A(MEK, 'ethnic_group', 'eth.kumyk', 'ruling', 0, 0, T, 'Kumyks, with Avars and Dargins', '库梅克人，兼阿瓦尔人与达尔金人', src=W)
A(MEK, 'capital', 'place.dzhengutay', 'seat', 0, 0, T, 'Lower Dzhengutay', '下占古泰', src=W)
A(IMA, 'government_type', 'gov.theocracy', '', 0, 0, T, 'The imam with the divan of scholars and naibs; sharia in place of adat', '伊玛目偕学者与纳伊卜之迪万；以沙里亚取代阿达特', src=W)
A(IMA, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Sunni Islam (the Naqshbandi-Khalidi order)', '伊斯兰教逊尼派（纳克什班迪—哈利迪教团）', src=W)
A(IMA, 'language', 'lang.classical_arabic', 'official', 0, 0, T, 'Arabic, the language of the imams\' letters, decrees and courts', '阿拉伯文，诸伊玛目书信、法令与法庭之语言', src=W)
A(IMA, 'ethnic_group', 'eth.caucasian_avar', 'ruling', 0, 0, T, 'Avars (the three imams), with Chechens, Dargins and other mountain peoples', '阿瓦尔人（三位伊玛目），兼车臣人、达尔金人及其他山地民族', src=W)
A(IMA, 'ethnic_group', 'eth.chechen', 'ruling', 1840, 0, F, 'Chechens, the core of Shamil\'s imamate after the rising of 1840', '车臣人，1840年起义后沙米勒伊玛目国之核心', src=W)
A(IMA, 'capital', 'place.gimry', 'seat', 0, 1839, T, 'Gimry (Ghazi Muhammad), Khunzakh (Hamzat Bek, 1834), Akhulgo (to 1839)', '吉姆雷（加齐·穆罕默德），洪扎赫（哈姆扎特·贝克，1834年），阿胡尔戈（至1839年）', cert='disputed', src=W)
A(IMA, 'capital', 'place.vedeno', 'seat', 1845, 0, F, 'Vedeno, after Dargo (1840–1845)', '韦杰诺，此前为达尔戈（1840—1845年）', src=W)
A(CIR, 'government_type', 'gov.rep.oligarchic', '', 0, 0, T, 'The Parliament of Independence of elders and nobles of the member tribes, with its chairman and district governments', '由各成员部落长老与贵族组成之独立议会，设主席与诸区政府', cert='disputed', src=W + ';' + RICH_CIR)
A(CIR, 'religion', 'rel.sunni_islam', 'official', 0, 0, T, 'Sunni Islam', '伊斯兰教逊尼派', src=W)
A(CIR, 'language', 'lang.adyghe', 'official', 0, 0, T, 'Adyghe (West Circassian), with Ubykh', '阿迪格语（西切尔克斯语），兼乌比赫语', src=W)
A(CIR, 'ethnic_group', 'eth.circassian', 'ruling', 0, 0, T, 'Circassians (Ubykhs, Shapsugs, Abzakhs and others)', '切尔克斯人（乌比赫、沙普苏格、阿布扎赫等）', src=W)
A(CIR, 'capital', 'place.sochi', 'seat', 0, 0, T, 'Shache (Sochi), then Mutykhwa (1862) and Qbaada (1864)', '沙切（索契），后为穆特赫瓦（1862年）与克巴阿达（1864年）', src=W)

# ------------------------------------------------------------------ 5. measures (§7b): one row per phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude).', '人口：估计（数量级）。')
def M(a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh)
def E(a, ay, p, aen, azh, pen=EPOP[0], pzh=EPOP[1]):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'estimate', W, 'disputed', 'Area: estimate (order of magnitude): ' + aen + ' ' + pen, '面积：估计（数量级）：' + azh + pzh)
def G(a, ay, p, yrs, aen='', azh='', pen=EPOP[0], pzh=EPOP[1]):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, 'probable', p, ay, 'estimate', W, 'disputed', f'Area: Cliopatria polygon "Caucasian Imamate" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else '') + ' ' + pen,
             f'面积：Cliopatria“Caucasian Imamate”{zy}年多边形，{a:g}千平方公里。' + azh + pzh)
MEAS = {
    TAR: [E(24, 1500, 0.15, 'the Kumyk plain and the Lak highlands from the Sulak to the approaches of Derbent.', '自苏拉克河至杰尔宾特近郊之库梅克平原与拉克高地。'),
          E(30, 1600, 0.225, 'Chopan\'s realm with the Ottoman sanjaks and the Kumyk principalities of the north.', '乔潘之领地，含奥斯曼诸桑贾克与北部库梅克诸公国。'),
          E(12, 1680, 0.13, 'the Tarki domain after the separation of Gazikumukh, Mekhtuli and the northern Kumyk principalities.', '加济库穆赫、梅赫图利与北部库梅克诸公国分立后之塔尔基领地。'),
          E(3.5, 1770, 0.1, 'the small Caspian domain (up to about 3,000 km² in the early 18th century, enwiki), with Buynak.', '里海沿岸小块领地（18世纪初至多约3,000平方公里，英文维基），含布伊纳克。',
            'Population: estimate (Russian sources of the late 18th century: 98,000–100,000 with the Akusha Dargins).', '人口：估计（18世纪末俄国资料：连阿库沙达尔金人98,000—100,000人）。')],
    KAI: [E(3.5, 1500, 0.04, 'Upper and Lower Kaitag between the Caspian and the Dargin highlands.', '里海与达尔金高地之间之上下凯塔格。'),
          E(3.4, 1640, 0.05, 'Kaitag with the coastal villages.', '凯塔格连沿海诸村。'),
          E(3.2, 1750, 0.07, 'about 3,200 km² (3,000 versts, ruwiki after Aliev and Umakhanov).', '约3,200平方公里（3,000平方俄里，俄文维基据阿利耶夫与乌马哈诺夫）。',
            'Population: estimate (30,000–75,000, ruwiki).', '人口：估计（30,000—75,000人，俄文维基）。'),
          E(3.1, 1800, 0.055, 'Kaitag before the Russian conquest.', '俄国征服前之凯塔格。')],
    AVA: [E(3.2, 1500, 0.05, 'the Khunzakh plateau and the neighbouring Avar communities.', '洪扎赫高原及邻近阿瓦尔村社。'),
          E(4.5, 1620, 0.065, 'Avaria with its tributary communities.', '阿瓦尔及其纳贡村社。'),
          E(6.5, 1730, 0.085, 'Avaria with the communities subjected in the 18th century.', '阿瓦尔连18世纪所服诸村社。'),
          E(10, 1790, 0.115, 'Umma Khan\'s Avaria with the subjected free societies and Belokani, without the tributary khanates.', '乌玛汗之阿瓦尔，含所服自由社会与别洛卡尼，不含纳贡诸汗国。')],
    KAB: [E(40, 1500, 0.225, 'Kabarda on the Malka, Baksan, Terek and Sunzha.', '马尔卡河、巴克桑河、捷列克河与孙扎河上之卡巴尔达。'),
          E(80, 1600, 0.46, 'about 80,000 km² in the late 16th and first half of the 17th century (enwiki "Kabardia", Borders).', '16世纪末至17世纪上半叶约80,000平方公里（英文维基“卡巴尔达”，疆域）。',
            'Population: estimate (Kagazezhev\'s count of about 150 large settlements of about 3,000 people, as given by enwiki, suggests about 0.45 million).', '人口：估计（英文维基所引卡加泽热夫：约150个大聚落，每处约3,000人，约合45万人）。'),
          E(50, 1700, 0.14, 'Greater Kabarda after the separation of Lesser Kabarda.', '小卡巴尔达分立后之大卡巴尔达。'),
          E(30, 1780, 0.18, 'Kabarda between the Mozdok line and the mountains.', '莫兹多克防线与山地之间之卡巴尔达。',
            'Population: estimate (Gardanov: 130,000–160,000 in the mid-18th century, 180,000–200,000 at its end).', '人口：估计（加尔达诺夫：18世纪中叶130,000—160,000人，世纪末180,000—200,000人）。')],
    AKU: [E(2.4, 1650, 0.06, 'the Upper Dargo societies around Akusha.', '阿库沙周围之上达尔戈诸社会。'),
          E(3.2, 1790, 0.09, 'the union of about 30 villages and over 130 with their hamlets (ruwiki).', '约30村、连小村逾130处之联盟（俄文维基）。',
            'Population: estimate (90,000–100,000 at the end of the 18th century, ruwiki).', '人口：估计（18世纪末90,000—100,000人，俄文维基）。')],
    GAZ: [E(3.3, 1670, 0.04, 'Lakia (the Kazikumukh Koysu valley).', '拉克地区（卡济库穆赫科伊苏河谷）。'),
          E(8.5, 1725, 0.07, 'Lakia with Kura and the Shirvan conquests (1721–1734).', '拉克地区连库拉与希尔万所得（1721—1734年）。'),
          E(5.5, 1765, 0.065, 'Lakia with the Lezgin dependencies.', '拉克地区连列兹金属地。'),
          E(7, 1800, 0.08, 'the Kura-Kazikumukh khanate.', '库拉—卡济库穆赫汗国。')],
    DER: [E(2.5, 1755, 0.03, 'the town and its seventeen villages.', '该城及其十七村。',
            'Population: estimate (Bronevsky, 1796: about 10,000 in the town and 2,000 in the villages, under Quba).', '人口：估计（布罗涅夫斯基，1796年：城内约一万，诸村两千，时属库巴）。')],
    MEK: [E(1, 1680, 0.015, 'the thirteen villages around Dzhengutay.', '占古泰周围十三村。'),
          E(1.2, 1780, 0.02, 'the khanate with its villages on the edge of Avaria.', '汗国连其阿瓦尔边缘诸村。')],
    IMA: [G(38.2, 1830, 0.3, '1828–1835', 'The polygon draws the claimed mountain zone; the imams held far less before 1834.', '多边形绘所主张之山区；1834年前诸伊玛目实控远少于此。'),
          E(15, 1837, 0.18, 'the Avar mountains held by Shamil before the Chechen rising.', '车臣起义前沙米勒所据之阿瓦尔山区。'),
          G(34.9, 1850, 0.4, '1836–1856')],
    CIR: [E(16, 1862, 0.305, 'the Black Sea coast and foothills of the Ubykhs, Shapsugs and Abzakhs not yet conquered.', '乌比赫、沙普苏格与阿布扎赫人尚未被征服之黑海沿岸与山麓。')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ADDS:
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
EVS = [
    ('Accession of Girey-shamkhal', '吉雷沙姆哈尔即位', 'evt.succession', 1448, 1448, [(TAR, 'party', 'start')],
     'Girey, son of Surkhay-shamkhal, the first shamkhal of the continuous dated succession (c. 1448).', '苏尔海沙姆哈尔之子吉雷，连续有年代之世系中首位沙姆哈尔（约1448年）。', dict(start_precision='circa', certainty='disputed', source=WR)),
    ('Minbolet chosen grand prince of Kabarda', '明博列特被推为卡巴尔达大公', 'evt.succession', 1452, 1452, [(KAB, 'party', '')],
     'After Qirqilish was killed hunting, the council of elders chose his brother Minbolet, who converted to Islam in his fifth year (al-\'Uqud al-Jawhariyya).', '基尔基利什狩猎被杀后，长老会推其弟明博列特，其于在位第五年改宗伊斯兰（《珠玉之链》）。', dict(start_precision='circa', certainty='disputed', source=W + ';' + DRUZH_24)),
    ('Accession of Andunik', '安杜尼克即位', 'evt.succession', 1460, 1460, [(AVA, 'party', 'start')],
     'Andunik, son of Ibrahim, the first nutsal of Khunzakh of the continuous dated succession (c. 1460).', '易卜拉欣之子安杜尼克，连续有年代之世系中首位洪扎赫努察尔（约1460年）。', dict(start_precision='circa', certainty='disputed', source=WR)),
    ('Sheikh Haydar\'s raid into the North Caucasus', '谢赫·海达尔袭北高加索', 'evt.invasion', 1486, 1486, [(TAR, 'affected', ''), (KAB, 'affected', ''), (KAI, 'affected', '')],
     'The Safavid sheikh Haydar\'s ghazis marched by Derbent and the Terek into Circassia; the Kabardians defeated them (Barbaro\'s report).', '萨法维之谢赫·海达尔之加齐经杰尔宾特与捷列克河入切尔克斯；卡巴尔达人败之（巴尔巴罗之报告）。', dict(certainty='disputed')),
    ('Kabardian–Muscovite alliance', '卡巴尔达—莫斯科同盟', 'evt.treaty', 1557, 1557, [(KAB, 'party', ''), (RUS, 'party', '')],
     'Temryuk Idarovich\'s envoys concluded an alliance with Ivan IV against the shamkhal, the Crimeans and the Turks (Soviet historiography: Kabarda\'s "voluntary union with Russia").', '捷姆留克·伊达罗维奇之使与伊凡四世结盟以抗沙姆哈尔、克里米亚人与土耳其人（苏联史学称卡巴尔达“自愿归并俄国”）。', {}),
    ('Marriage of Ivan IV and Maria Temryukovna', '伊凡四世与玛丽亚·捷姆留科夫娜联姻', 'evt.treaty', 1561, 1561, [(KAB, 'party', ''), (RUS, 'party', '')],
     'Temryuk\'s daughter Kuchenei, baptised Maria, married Ivan IV (21 August 1561).', '捷姆留克之女库切涅伊受洗名玛丽亚，嫁伊凡四世（1561年8月21日）。', {}),
    ('Death of Budai-shamkhal at the Sunzha', '布代沙姆哈尔战死孙扎河', 'evt.battle', 1567, 1567, [(TAR, 'party', ''), (RUS, 'party', '')],
     'Budai-shamkhal and his son Surkhay fell fighting to stop the Russian fort at the mouth of the Sunzha; Chopan was elected shamkhal (1569).', '布代沙姆哈尔与其子苏尔海为阻俄国于孙扎河口筑堡而战死；乔潘当选沙姆哈尔（1569年）。', {}),
    ('Election of Chopan-shamkhal', '乔潘沙姆哈尔当选', 'evt.succession', 1569, 1569, [(TAR, 'party', 'phase')],
     'Chopan, son of Budai, was elected shamkhal; his realm reached from beyond the Terek to Shamakhi (Gerber).', '布代之子乔潘当选沙姆哈尔；其领地自捷列克河外直抵沙马基（格贝尔）。', {}),
    ('Chopan-shamkhal\'s Shirvan campaign', '乔潘沙姆哈尔之希尔万之役', 'evt.war', 1578, 1578, [(TAR, 'party', ''), (OTT, 'party', ''), (SAF, 'party', ''), (KAI, 'party', 'phase')],
     'Chopan, his brother Tuchelav and the qadi of Tabasaran joined the Ottoman army against the Qizilbash in Shirvan; the shamkhal received the sanjak of Shaburan.', '乔潘、其弟图切拉夫与塔巴萨兰卡迪随奥斯曼军于希尔万攻红头军；沙姆哈尔受沙布兰桑贾克。', {}),
    ('Battle of Karaman', '卡拉曼之战', 'evt.battle', 1605, 1605, [(TAR, 'party', ''), (RUS, 'party', '')],
     'The Kumyk army under Sultan-Mut of Endirey surrounded and routed Buturlin\'s Russian army in the Karaman valley.', '恩迪雷的苏丹—穆特所率库梅克军于卡拉曼谷围歼布图尔林之俄军。', {}),
    ('Ahmad-khan, first ruler of Mekhtuli', '艾哈迈德汗为梅赫图利首位统治者', 'evt.succession', 1637, 1637, [(MEK, 'party', 'start')],
     'Ahmad-khan, son of Qara Mehdi of the shamkhals\' house, is first mentioned as ruler of the Dzhengutay principality (1637).', '沙姆哈尔家族卡拉·梅赫迪之子艾哈迈德汗首见为占古泰公国之统治者（1637年）。', dict(certainty='disputed')),
    ('Election of Alibek II at Ghazi-Kumukh', '阿利贝克二世于加济库穆赫当选', 'evt.succession', 1642, 1642, [(GAZ, 'party', 'start'), (TAR, 'party', '')],
     'After the shamkhal moved to Tarki, the council of Ghazi-Kumukh elected Alibek II with the title khalklavchi.', '沙姆哈尔迁塔尔基后，加济库穆赫议会推选阿利贝克二世，号哈尔克拉夫奇。', dict(source=WR)),
    ('Battle of Germenchik', '格尔缅奇克之战', 'evt.battle', 1651, 1651, [(TAR, 'party', ''), (RUS, 'party', ''), (KAB, 'party', '')],
     'Surkhay\'s Kumyks and Choban-Murza\'s Nogais defeated the tsarist troops, Cossacks and their Kabardian allies sent to bring the Nogais back.', '苏尔海之库梅克人与乔班—穆尔扎之诺盖人击败为追回诺盖人而来之沙皇军、哥萨克及其卡巴尔达盟军。', dict(certainty='disputed')),
    ('Battle of Kanzhal', '坎扎尔之战', 'evt.battle', 1708, 1708, [(KAB, 'party', ''), (CRI, 'party', '')],
     'The Kabardians under Kurgoko Atazhukin destroyed the Crimean army of Kaplan Giray on Mount Kanzhal.', '库尔戈科·阿塔茹金所率卡巴尔达人于坎扎尔山歼灭卡普兰·格来之克里米亚军。', {}),
    ('Dagestani sack of Shamakhi', '达吉斯坦人洗劫沙马基', 'evt.invasion', 1721, 1721, [(GAZ, 'party', ''), (SAF, 'affected', '')],
     'Surkhay-khan and Haji Davud took Shamakhi, Shirvan\'s capital (21 July 1721); Hanway wrote that the city was ransacked.', '苏尔海汗与哈吉·达乌德取希尔万都城沙马基（1721年7月21日）；汉韦称城遭洗劫。', {}),
    ('Peter I\'s Persian campaign', '彼得一世波斯远征', 'evt.war', 1722, 1723, [(RUS, 'party', ''), (SAF, 'party', ''), (TAR, 'party', ''), (KAI, 'party', '')],
     'Peter I marched along the Caspian, received Tarki\'s submission and Derbent\'s keys and fought the utsmi at Utamysh; Persia ceded the coast (1723).', '彼得一世沿里海进军，受塔尔基之降与杰尔宾特之钥，于乌塔梅什与乌兹米交战；波斯割让沿海（1723年）。', dict(wikidata='Q1418582')),
    ('Abolition of the shamkhalate', '沙姆哈尔国被废', 'evt.annexation', 1725, 1725, [(TAR, 'party', 'end'), (RUS, 'party', '')],
     'Adil-Girey II attacked the fortress of the Holy Cross, was defeated, captured and exiled to the north; Russia abolished the title until 1734.', '阿迪尔—吉雷二世攻圣十字要塞，兵败被俘，流放北方；俄国废除其称号至1734年。', {}),
    ('Restoration of the shamkhalate', '沙姆哈尔国复立', 'evt.restoration', 1734, 1734, [(TAR, 'party', 'start'), (SAF, 'party', '')],
     'After the Russian withdrawal Nader restored the shamkhalate under Khasbulat, son of Adil-Girey II.', '俄国撤出后纳迪尔以阿迪尔—吉雷二世之子哈斯布拉特复立沙姆哈尔国。', dict(source=WR)),
    ('Treaty of Belgrade', '贝尔格莱德条约', 'evt.treaty', 1739, 1739, [(RUS, 'party', ''), (OTT, 'party', ''), (KAB, 'affected', 'phase')],
     'The Russo-Ottoman peace declared Kabarda free, a barrier between the two empires (18 September 1739).', '俄奥斯曼和约宣布卡巴尔达为自由之地、两帝国间之屏障（1739年9月18日）。', dict(wikidata='Q11821309')),
    ('Nader Shah\'s Dagestan campaign', '纳迪尔沙之达吉斯坦之役', 'evt.war', 1741, 1742, [(AFS, 'party', ''), (GAZ, 'party', ''), (AVA, 'party', ''), (KAI, 'party', ''), (AKU, 'party', ''), (MEK, 'party', '')],
     'Nader\'s army was worn down in the mountains of Dagestan and turned back after the fighting in Andalal (September 1741).', '纳迪尔之军于达吉斯坦山中受挫，安达拉尔之战（1741年9月）后退兵。', dict(wikidata='Q20561601')),
    ('Fath-Ali Khan takes Derbent', '法特赫—阿里汗取杰尔宾特', 'evt.annexation', 1759, 1759, [(DER, 'party', 'end'), (QUBA, 'party', ''), (TAR, 'party', ''), (KAI, 'party', '')],
     'Invited by the townsmen, Fath-Ali Khan of Quba took Derbent with the shamkhal, the utsmi and the qadi of Tabasaran, blinded Muhammad Husayn Khan and joined the khanate to Quba (D4 a; enwiki and ruwiki: 1765).', '库巴之法特赫—阿里汗应市民之邀，偕沙姆哈尔、乌兹米与塔巴萨兰卡迪取杰尔宾特，刺瞎穆罕默德·侯赛因汗，并其汗国入库巴（D4 a；英文维基与俄文维基作1765年）。', dict(certainty='disputed', source=W + ';' + GE_FATALI)),
    ('Death of the utsmi Amir-Hamza', '乌兹米阿米尔—哈姆扎卒', 'evt.succession', 1787, 1787, [(KAI, 'party', 'phase')],
     'Amir-Hamza, the victor of Gavdushan, died; his brother Ustar-khan succeeded (1788) and the succession was disputed among his sons and nephews.', '加夫杜尚之胜者阿米尔—哈姆扎卒；其弟乌斯塔尔汗继位（1788年），其子侄间继承纷争。', dict(source=WR)),
    ('Battle of Gavdushan', '加夫杜尚之战', 'evt.battle', 1774, 1774, [(KAI, 'party', ''), (AVA, 'party', 'phase'), (MEK, 'party', ''), (QUBA, 'party', ''), (AKU, 'party', '')],
     'The Dagestani coalition under the utsmi Amir-Hamza defeated Fath-Ali Khan\'s army near Khudat (July 1774); the Akusha men killed the Avar nutsal Muhammad during the talks.', '乌兹米阿米尔—哈姆扎所率达吉斯坦联军于胡达特附近击败法特赫—阿里汗之军（1774年7月）；谈判时阿库沙人杀阿瓦尔努察尔穆罕默德。', {}),
    ('Umma Khan\'s invasion of Kartli-Kakheti', '乌玛汗入侵卡尔特利—卡赫季', 'evt.invasion', 1785, 1785, [(AVA, 'party', '')],
     'Umma Khan of Avaria raided Kartli-Kakheti with the pasha of Akhaltsikhe; Heraclius II paid him tribute.', '阿瓦尔之乌玛汗偕阿哈尔齐赫帕夏袭掠卡尔特利—卡赫季；伊拉克利二世向其纳贡。', dict(certainty='disputed')),
    ('Mekhti II\'s oath to the emperor', '梅赫季二世宣誓效忠皇帝', 'evt.treaty', 1800, 1800, [(TAR, 'party', 'end'), (RUS, 'party', '')],
     'Mekhti II, confirmed by Paul I in 1797, swore allegiance on the Quran at Tarki (18 June 1800) and took a Russian lieutenant-general\'s rank (D2 a).', '经保罗一世于1797年确认之梅赫季二世于塔尔基对《古兰经》宣誓效忠（1800年6月18日），受俄国中将之衔（D2 a）。', dict(source=WR)),
    ('Avar oath of allegiance to Russia', '阿瓦尔宣誓效忠俄国', 'evt.treaty', 1803, 1803, [(AVA, 'party', 'end'), (RUS, 'party', '')],
     'Sultan Ahmad-khan swore allegiance to Russia at Khunzakh by a signed and sealed oath before the notables (April 1803), renewed in 1807.', '苏丹·艾哈迈德汗于洪扎赫在显贵前以签名加印之誓书宣誓效忠俄国（1803年4月），1807年重申。', dict(source=WR)),
    ('Yermolov\'s campaign against Akusha', '叶尔莫洛夫征阿库沙', 'evt.battle', 1819, 1819, [(AKU, 'party', 'end'), (RUS, 'party', '')],
     'Yermolov defeated the Akusha army at Levashi (December 1819); Akusha swore allegiance and received a Russian-appointed qadi.', '叶尔莫洛夫于列瓦希击败阿库沙军（1819年12月）；阿库沙宣誓效忠，受俄国所立之卡迪。', dict(source=WR + ';' + ALIEV_19)),
    ('Abolition of the utsmi dignity', '乌兹米尊号被废', 'evt.annexation', 1820, 1820, [(KAI, 'party', 'end'), (RUS, 'party', '')],
     'Yermolov\'s address to the Karakaitag people (26 January 1820) deprived the utsmi house of its hereditary rule; Lower Kaitag came under a bailiff.', '叶尔莫洛夫致卡拉凯塔格人民之告谕（1820年1月26日）剥夺乌兹米家族之世袭统治；下凯塔格归一名巡官管辖。', dict(source=WR + ';' + ALIEV_KAI)),
    ('Battle of Khosrekh', '霍斯列赫之战', 'evt.battle', 1820, 1820, [(GAZ, 'party', 'end'), (RUS, 'party', '')],
     'Madatov\'s army defeated Surkhay II near Khosrekh and occupied Kumukh (June 1820); Surkhay fled to Persia and Aslan Khan was made khan.', '马达托夫军于霍斯列赫附近击败苏尔海二世，占库穆赫（1820年6月）；苏尔海逃往波斯，阿斯兰汗被立为汗。', dict(source=WR + ';' + BS_UTS)),
    ('Yermolov\'s conquest of Kabarda', '叶尔莫洛夫征服卡巴尔达', 'evt.annexation', 1822, 1822, [(KAB, 'party', 'end'), (RUS, 'party', '')],
     'Yermolov\'s New Kabardian Line of forts (Nalchik, Baksan, Chegem, Cherek, Urukh) split the country; the office of grand prince was abolished and the Kabardian Provisional Court set up at Nalchik.', '叶尔莫洛夫之新卡巴尔达要塞线（纳尔奇克、巴克桑、切格姆、切列克、乌鲁赫）割裂其国；大公之职被废，于纳尔奇克设卡巴尔达临时法庭。', dict(source=W + ';' + IVANOV_KPC)),
    ('Proclamation of Ghazi Muhammad as imam', '加齐·穆罕默德被推为伊玛目', 'evt.religious', 1828, 1828, [(IMA, 'party', 'start')],
     'Ghazi Muhammad of Gimry was proclaimed imam and called for the holy war and the rule of sharia (1828; some give 1829).', '吉姆雷之加齐·穆罕默德被推为伊玛目，号召圣战与沙里亚之治（1828年；或作1829年）。', dict(source=W + ';' + KU_CW)),
    ('Battle of Gimry', '吉姆雷之战', 'evt.battle', 1832, 1832, [(IMA, 'party', ''), (RUS, 'party', '')],
     'Rosen\'s troops stormed Gimry; Ghazi Muhammad fell (29 October 1832).', '罗森之军攻克吉姆雷；加齐·穆罕默德战死（1832年10月29日）。', dict(wikidata='Q15925422', source=W + ';' + KU_CW)),
    ('Election of Shamil as imam', '沙米勒被推为伊玛目', 'evt.succession', 1834, 1834, [(IMA, 'party', 'phase')],
     'After Hamzat Bek was murdered at Khunzakh (1 October 1834), the Dagestani murids chose Shamil as imam.', '哈姆扎特·贝克于洪扎赫遇刺（1834年10月1日）后，达吉斯坦穆里德推沙米勒为伊玛目。', dict(source=W)),
    ('Chechen rising of 1840', '1840年车臣起义', 'evt.revolt', 1840, 1840, [(IMA, 'party', 'phase'), (RUS, 'party', '')],
     'The Chechens rose against Russian disarmament and called Shamil, who made Chechnya the core of his imamate.', '车臣人起而反抗俄国缴械，迎沙米勒，沙米勒以车臣为其伊玛目国之核心。', {}),
    ('Battle of Dargo', '达尔戈之战', 'evt.battle', 1845, 1845, [(IMA, 'party', ''), (RUS, 'party', '')],
     'Vorontsov took Shamil\'s seat at Dargo but lost about 3,000 men on the retreat through the forests (July 1845).', '沃龙佐夫取沙米勒之驻地达尔戈，然于穿林撤退时损兵约三千（1845年7月）。', dict(wikidata='Q4530556')),
    ('Siege of Gunib', '古尼布之围', 'evt.siege', 1859, 1859, [(IMA, 'party', 'end'), (RUS, 'party', '')],
     'After the fall of Vedeno (April 1859) Shamil held out on Mount Gunib and surrendered to Baryatinsky (25 August O.S. / 6 September 1859).', '韦杰诺陷落（1859年4月）后沙米勒据古尼布山，向巴里亚京斯基投降（旧历8月25日／1859年9月6日）。', dict(wikidata='Q4871094', source=W + ';' + BRIT_SHA)),
    ('Sochi assembly and the Parliament of Independence', '索契大会与独立议会', 'evt.congress', 1861, 1861, [(CIR, 'party', 'start')],
     'The western Circassian tribes formed the Parliament of Independence at Sochi (13 June 1861) under Qerandiqo Berzeg and sent envoys abroad.', '西切尔克斯诸部于索契成立独立议会（1861年6月13日），以格兰迪科·别尔泽格为首，并遣使出国。', dict(source=W + ';' + RICH_CIR)),
    ('Surrender at Qbaada', '克巴阿达之降', 'evt.battle', 1864, 1864, [(CIR, 'party', 'end'), (RUS, 'party', '')],
     'The last Circassian forces surrendered at Qbaada (21 May 1864), ending the Russo-Circassian War; the mass expulsion of the Circassians followed.', '最后之切尔克斯武装于克巴阿达投降（1864年5月21日），俄切战争告终；继之以对切尔克斯人之大规模驱逐。', dict(source=W + ';' + JT_CIR))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
for eid, pid in [('E03413', DER), ('E03413', MEK), ('E03448', KAB), ('E03429', GAZ), ('E03429', MEK), ('E03429', AKU), ('E03429', KAI)]:
    d.link_event(eid, pid, 'affected' if eid != 'E03413' else 'party', 'start' if (eid, pid) == ('E03413', DER) else '', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
X = lambda **k: d.add_exclusion(region_id=k.pop('region_id', EE), **k)
X(name_en='Sarir (the kingdom of the throne)', name_zh='萨利尔（宝座之国）', start=737, end=1130, start_precision='circa', end_precision='circa', outcome='defer', related_polity_id=AVA, source=W,
  reason_en='Tested (S217 C063; D5 a): the Christian kingdom of the Avar highlands (capital Humraj, perhaps Khunzakh) known from the Arabic geographers, Caliphal tributary after '
            'Marwan\'s campaign (737–739) and strong in the 9th–11th centuries; its kings are known only by floruits (Abuhosro, Khosro, Bukht-Yishu c. 903 and c. 1025, Takhu '
            'c. 1065) and it fell in the early 12th century (enwiki). Deferred until an independent source is read (Minorsky, A History of Sharvan and Darband, 1958; Vacca '
            '2017); under D5 b it is added for c. 737–c. 1130 (S224)',
  reason_zh='经检验（S217 C063；D5 a）：阿瓦尔高地之基督教王国（都城胡姆拉吉，或即洪扎赫），见于阿拉伯地理学家，马尔万之役（737—739年）后向哈里发纳贡，9—11世纪强盛；其诸王仅知活动年代'
            '（阿布霍斯罗、霍斯罗、约903年与约1025年之布赫特—伊肖、约1065年之塔胡），12世纪初亡（英文维基）。待读独立资料后再定（米诺尔斯基《希尔万与达尔班德史》1958；瓦卡2017）；依D5 b则作为'
            '约737—约1130年之政权增补（S224）')
X(name_en='Western Circassian principalities (Chemguy/Temirgoy, Besleney, Hatuqay, Bzhedug, Zhaney, Yegeruqay, Mamkhegh)', name_zh='西切尔克斯诸公国（切姆圭/捷米尔戈伊、别斯列涅伊、哈图卡伊、布热杜格、扎涅伊、叶格鲁卡伊、马姆赫格）',
  start=1450, end=1864, start_precision='circa', end_precision='exact', outcome='defer', related_polity_id=CIR, source=W + ';' + JT_CIR,
  reason_en='Tested (S217 C065; R4 a): the aristocratic western Circassian tribes under princely houses (Boletoqo of Chemguy, Yegeruqay and Mamkhegh; Qanoqo of Besleney), '
            'most of them tributary to Crimea and the Ottomans; Temirgoy under Jembulat Bolotoko kept its own peace with Russia (1829, Eurasia Daily Monitor). The sources read give '
            'no dated succession of princes for any of them (V1–V3 cannot be tested): deferred until Khotko\'s and Kagazezhev\'s studies are read (S224)',
  reason_zh='经检验（S217 C065；R4 a）：诸公家族统治下之西切尔克斯贵族部落（切姆圭、叶格鲁卡伊与马姆赫格之博列托科家；别斯列涅伊之卡诺科家），多向克里米亚与奥斯曼纳贡；扎姆布拉特·博洛托科治下之'
            '捷米尔戈伊自与俄国议和（1829年，《欧亚每日观察》）。所读资料皆无其诸公有年代之世系（V1—V3无从检验）：待读霍特科与卡加泽热夫之研究后再定（S224）')
X(name_en='Democratic Circassian tribes (Abzakh, Shapsug, Natukhai) and the Ubykh, with the confederation leaders of 1807–1860', name_zh='民主制切尔克斯诸部（阿布扎赫、沙普苏格、纳图海）与乌比赫人，及1807—1860年之联盟首领',
  start=1700, end=1860, start_precision='circa', end_precision='exact', outcome='non_polity', related_polity_id=CIR, source=W + ';' + JT_CIR,
  reason_en='Tested (S217 C089; R4 a): tribes that overthrew their princes and governed by assemblies of free men without a ruler (I1), allied for war under leaders such as '
            'Shuwpagwe Qalawebateqo (1807), Ismail Berzeg (1827) and Muhammad Amin, Shamil\'s naib, without standing common institutions before the Parliament of 1861 (I5 v1.12), '
            'which is P02025 (S224)',
  reason_zh='经检验（S217 C089；R4 a）：推翻其诸公、由自由民大会治理而无统治者之部落（I1），在舒帕格韦·卡拉韦巴特科（1807年）、伊斯梅尔·别尔泽格（1827年）及沙米勒之纳伊卜穆罕默德·阿明等首领下'
            '为战事结盟，1861年议会之前无常设共同机构（I5 v1.12），1861年议会即切尔克斯联邦（P02025）（S224）')
X(name_en='Free societies of Dagestan (Andi, Akhty-para, Rutul, Antsukh, Gidatl and others)', name_zh='达吉斯坦诸自由社会（安迪、阿赫特帕拉、鲁图尔、安楚赫、吉达特尔等）', start=1500, end=1859,
  start_precision='circa', end_precision='exact', outcome='non_polity', related_polity_id=AVA, source=W + ';' + GAP_22,
  reason_en='Tested (S217 C070; R4 a): sixty-eight unions of rural communities (jamaats), forty-one Avar, nine Dargin and eleven Lezgin (Gapurov and Bugaev), governed by '
            'elders and assemblies without a ruler or standing common organs acting for them (I1; I5 v1.12); their mutual agreements are treaties between communities. '
            'Akusha-Dargo, whose qadi was ruler and commander, is P02020 (D7 a) (S224)',
  reason_zh='经检验（S217 C070；R4 a）：六十八个村社（贾马阿特）联盟，其中阿瓦尔四十一、达尔金九、列兹金十一（加普罗夫与布加耶夫），由长老与大会治理，无统治者或对外代表之常设共同机构'
            '（I1；I5 v1.12）；其相互协约乃村社间之约。卡迪为统治者兼统帅之阿库沙—达尔戈另为政权（P02020，D7 a）（S224）')
X(name_en='Tabasaran maysumate and qadiate', name_zh='塔巴萨兰迈苏姆国与卡迪国', start=1500, end=1813, start_precision='circa', end_precision='exact', outcome='defer', related_polity_id=KAI, source=WR,
  reason_en='Tested (S217 C069; R4 a): two Tabasaran principalities, the maysums (Akmaysum-khan 1587–1626, then poorly dated successors to Muhammad II, before 1813) and the '
            'qadis (Rustam I, Murtazali, Rustam II to 1810, Abdullabek and Muhammad to 1813), under Kaitag, Derbent and Quba overlords at different times (ruwiki). The reigns '
            'and the overlords\' hold (V3) cannot be tested from the sources read: deferred (Ramazanov and Shikhsaidov, Ocherki istorii Yuzhnogo Dagestana) (S224)',
  reason_zh='经检验（S217 C069；R4 a）：塔巴萨兰二公国：迈苏姆（阿克迈苏姆汗1587—1626年，后诸继承者年代不详，至穆罕默德二世，1813年前）与卡迪（鲁斯塔姆一世、穆尔塔扎利、鲁斯塔姆二世至1810年，'
            '阿卜杜拉贝克与穆罕默德至1813年），各时期处凯塔格、杰尔宾特与库巴宗主之下（俄文维基）。据所读资料无法检验其在位年代与宗主之控制（V3）：暂缓（拉马扎诺夫与希赫赛多夫《南达吉斯坦史纲》）（S224）')
X(name_en='Lesser Kabarda', name_zh='小卡巴尔达', start=1590, end=1822, start_precision='circa', end_precision='exact', outcome='non_polity', related_polity_id=KAB, source=WR,
  reason_en='Tested (S217 C064): the eastern Kabardian lands held after the late 16th century by two or three princely houses descended from Inal (the Talostanovs and the '
            'Gilakhstanovs with the Mudarovs and Akhlovs), each sovereign in its own villages, with no common ruler or institutions over Lesser Kabarda (ruwiki "Malaya Kabarda"); '
            'its princes allied with Russia at Mozdok from the 1760s (I1) (S224)',
  reason_zh='经检验（S217 C064）：16世纪末以后由伊纳尔后裔二三个公族（塔洛斯坦诺夫家与吉拉赫斯坦诺夫家及穆达罗夫、阿赫洛夫诸家）所据之卡巴尔达东部诸地，各族于其村自主，小卡巴尔达无共同之统治者或机构'
            '（俄文维基“小卡巴尔达”）；其诸公1760年代起于莫兹多克与俄国结盟（I1）（S224）')
X(name_en='Mountainous Republic of the Northern Caucasus', name_zh='北高加索山地共和国', start=1918, end=1919, start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=RST,
  source=W + ';' + FOTW_MR,
  reason_en='Tested (S217 C097): proclaimed in exile at Batumi (11 May 1918) under Ottoman protection by the Union of the Mountain Peoples, it entered Dagestan only with the '
            'Ottoman Army of Islam (October–November 1918), held Temir-Khan-Shura with its parliament from January 1919 and was abolished when Denikin\'s Armed Forces of South '
            'Russia occupied Petrovsk and Temir-Khan-Shura (21–24 May 1919): its own government held territory for about seven months after the Ottoman withdrawal (I3; the '
            'Ottoman backing raises T3) (S224)',
  reason_zh='经检验（S217 C097）：山地民族联盟于奥斯曼保护下在巴统流亡宣告成立（1918年5月11日），仅随奥斯曼伊斯兰军进入达吉斯坦（1918年10—11月），1919年1月起以其议会据捷米尔—汗—舒拉，'
            '邓尼金之南俄武装力量占彼得罗夫斯克与捷米尔—汗—舒拉（1919年5月21—24日）时被废：奥斯曼撤军后其政府据地约七个月（I3；奥斯曼之支持亦涉T3）（S224）')
X(name_en='North Caucasian Emirate (Uzun-Haji)', name_zh='北高加索酋长国（乌尊—哈吉）', start=1919, end=1920, start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=RSF, source=W,
  reason_en='Tested (S217 C118): proclaimed by Uzun-Haji at Vedeno (September 1919) as a monarchy under the Ottoman sultan\'s protection, it failed to drive out the Volunteer '
            'Army, depended on Bolshevik aid and ended with his death and the Soviet arrival (March 1920): about six months (I3) (S224)',
  reason_zh='经检验（S217 C118）：乌尊—哈吉于韦杰诺宣告成立（1919年9月），为奥斯曼苏丹保护下之君主国，未能驱逐志愿军，依赖布尔什维克援助，随其死与苏军到来而终（1920年3月）：约六个月（I3）（S224）')
X(name_en='Hasan Aga\'s Derbent', name_zh='哈桑·阿加之杰尔宾特', start=1796, end=1802, start_precision='exact', end_precision='exact', outcome='defer', related_polity_id=QUBA, source=WR,
  reason_en='Tested (S217 C092): Fath-Ali Khan\'s youngest son Hasan Aga held Derbent against his brother Shaykh Ali Khan of Quba in 1796–1797 and, installed by Surkhay II with '
            'the utsmi and the Tabasaran qadi, in 1800–1802 (enwiki "Surkhay II"; ruwiki: 1799–1802), until his death returned it to Quba. Whether he held it as a khan with his '
            'own foreign relations or as a prince of the Quba house in a family war cannot be decided from the sources read; the Quba Khanate (P01976, G06) is closed: deferred (S224)',
  reason_zh='经检验（S217 C092）：法特赫—阿里汗之幼子哈桑·阿加于1796—1797年与其兄库巴之谢赫·阿里汗争据杰尔宾特，1800—1802年由苏尔海二世偕乌兹米与塔巴萨兰卡迪所立（英文维基“苏尔海二世”；'
            '俄文维基：1799—1802年），至其死后城归库巴。其为有自主对外关系之汗，抑或库巴家族内战中之王子，据所读资料无法判定；库巴汗国（P01976，G06）已结束：暂缓（S224）')
X(name_en='Kumyk principalities (Endirey, Kostek, Aksay, Buynak and Kazanishche)', name_zh='库梅克诸公国（恩迪雷、科斯捷克、阿克赛、布伊纳克与卡扎尼谢）', start=1600, end=1867, start_precision='circa',
  end_precision='exact', outcome='defer', related_polity_id=TAR, source=W,
  reason_en='Not in the S217 screen, found in the batch: the northern Kumyk domains of branches of the shamkhals\' house; Sultan-Mut of Endirey routed the Russians at Karaman '
            '(1605) and the Endirey princes raided the Terek forts with Mekhtuli (enwiki). Whether they were sovereign principalities or appanages of the shamkhal (V3) needs '
            'Kusheva\'s and Kandaurov\'s studies: deferred, a later screen (S224)',
  reason_zh='S217筛选未列，本批发现：沙姆哈尔家族诸支之北部库梅克领地；恩迪雷的苏丹—穆特于卡拉曼击溃俄军（1605年），恩迪雷诸公偕梅赫图利袭掠捷列克诸要塞（英文维基）。其为主权公国抑或沙姆哈尔之分封领（V3），'
            '需读库舍娃与坎道罗夫之研究：暂缓，留待日后筛选（S224）')

assert d.next_exclusion_id() == 'X0861', d.next_exclusion_id()

# ------------------------------------------------------------------ 8. administrations (W10): the years after each end
for name_en, name_zh, typ, s, e, native, src, nen, nzh in [
        ('Shamkhalate of Tarki under Russia (1800–1867)', '俄国治下之塔尔基沙姆哈尔国（1800—1867年）', 'protectorate', 1800, 1867, TAR, WR + ';' + GSE_TAR,
         'The shamkhals as Russian generals and vassals (Mekhti II to 1830, Suleiman Pasha, Abu Muslim Khan, Shamsutdin Khan), khans of Derbent from 1806; the title of vali of Dagestan passed to the governor-general in 1860; abolished 1867.',
         '诸沙姆哈尔为俄国将军与藩属（梅赫季二世至1830年、苏莱曼帕夏、阿布·穆斯林汗、沙姆苏丁汗），1806年起兼杰尔宾特汗；达吉斯坦瓦利之号1860年归总督；1867年被废。'),
        ('Avar Khanate under Russia (1803–1864)', '俄国治下之阿瓦尔汗国（1803—1864年）', 'protectorate', 1803, 1864, AVA, WR,
         'The khans under Russian protection after the oath of 1803 (Sultan Ahmad rebelled 1818–1823), the Imamate\'s hold (1837–1859) and the Russian-appointed Ibrahim Khan of Mekhtuli; abolished 1864 and made the Avar district.',
         '1803年宣誓后俄国保护下之诸汗（苏丹·艾哈迈德1818—1823年反叛），伊玛目国之控制（1837—1859年）与俄国所立梅赫图利的易卜拉欣汗；1864年被废，设阿瓦尔区。'),
        ('Akusha-Dargo under Russia (1819–1854)', '俄国治下之阿库沙—达尔戈（1819—1854年）', 'protectorate', 1819, 1854, AKU, WR + ';' + ALIEV_19,
         'Russian-appointed qadis of Akusha (Zukhum, Muhammad, Shaban-Zukhum, Nurbagand) until the qadiate was abolished and the Dargin district divided into sections (1854).',
         '俄国所立之阿库沙卡迪（祖胡姆、穆罕默德、沙班—祖胡姆、努尔巴甘德），至卡迪制被废、达尔金区分为若干段（1854年）。'),
        ('Gazikumukh Khanate under Russia (1820–1859)', '俄国治下之加济库穆赫汗国（1820—1859年）', 'protectorate', 1820, 1859, GAZ, WR + ';' + BS_KAZ,
         'Aslan Khan and his Russian-appointed successors (Nutsal Agha, Muhammad Mirza, Umm Kulsum, Abdurrahman, Aglar Khan), invaded by Shamil (1842); abolished 1859 and made the Kazikumukh district.',
         '阿斯兰汗及其俄国所立之继任者（努察尔·阿加、穆罕默德·米尔扎、乌姆·库尔苏姆、阿卜杜拉赫曼、阿格拉尔汗），沙米勒入侵（1842年）；1859年被废，设卡济库穆赫区。'),
        ('Mekhtuli Khanate under Russia (1818–1867)', '俄国治下之梅赫图利汗国（1818—1867年）', 'protectorate', 1818, 1867, MEK, W,
         'Ahmad III, Nuh-Bike, Ibrahim Khan and Rashid Khan as Russia\'s khans of Mekhtuli; abolished 1867 and made the Dzhengutay section of the Temir-Khan-Shura district.',
         '艾哈迈德三世、努赫—比凯、易卜拉欣汗与拉希德汗为俄国所立之梅赫图利汗；1867年被废，改为捷米尔—汗—舒拉区之占古泰段。')]:
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=RUS, native_polity_id=native, present_day_codes='RUS',
                         certainty='probable', source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 9. relations
REL = [(TAR, OTT, 'vassal_of', 1578, 1606, 'Chopan held Ottoman sanjaks and the shamkhalate was officially part of the Ottoman Empire in the 1580s–1590s (enwiki).', '乔潘领奥斯曼诸桑贾克，1580—1590年代沙姆哈尔国名义上属奥斯曼帝国（英文维基）。', 'disputed'),
       (TAR, SAF, 'vassal_of', 1636, 1719, 'The shamkhals paid tribute to the Safavids from 1636 to 1719 (Floor).', '诸沙姆哈尔于1636—1719年向萨法维纳贡（弗洛尔）。', 'probable'),
       (KAI, SAF, 'vassal_of', 1606, 1719, 'The utsmis paid tribute to the Safavids from 1606 to 1719 (Floor).', '诸乌兹米于1606—1719年向萨法维纳贡（弗洛尔）。', 'probable'),
       (GAZ, TAR, 'split_from', 1642, '', 'Ghazi-Kumukh elected its own ruler after the shamkhals moved to Tarki.', '沙姆哈尔迁塔尔基后加济库穆赫自选统治者。', 'probable'),
       (MEK, TAR, 'split_from', 1637, '', 'The khanate of Qara Mehdi\'s line formed during the break-up of the shamkhalate.', '卡拉·梅赫迪一系之汗国形成于沙姆哈尔国分裂之时。', 'disputed'),
       (DER, QUBA, 'merged_into', 1759, '', 'Fath-Ali Khan of Quba annexed Derbent (D4 a).', '库巴之法特赫—阿里汗吞并杰尔宾特（D4 a）。', 'disputed'),
       (TAR, RUS, 'merged_into', 1800, '', 'Mekhti II\'s oath (1800); the shamkhals were Russian vassals to 1867.', '梅赫季二世宣誓（1800年）；诸沙姆哈尔为俄国藩属至1867年。', 'probable'),
       (AVA, RUS, 'merged_into', 1803, '', 'Sultan Ahmad\'s oath (1803); the khanate was abolished in 1864.', '苏丹·艾哈迈德宣誓（1803年）；汗国1864年被废。', 'probable'),
       (MEK, RUS, 'merged_into', 1818, '', 'Russian vassalage after Yermolov\'s campaign (1818).', '叶尔莫洛夫远征后沦为俄国藩属（1818年）。', 'disputed'),
       (AKU, RUS, 'merged_into', 1819, '', 'Yermolov\'s campaign and the Russian-appointed qadi (1819).', '叶尔莫洛夫远征与俄国所立之卡迪（1819年）。', 'probable'),
       (KAI, RUS, 'merged_into', 1820, '', 'The utsmi dignity abolished (1820).', '乌兹米尊号被废（1820年）。', 'probable'),
       (GAZ, RUS, 'merged_into', 1820, '', 'Surkhay II deposed after Khosrekh; Russia\'s khans to 1859.', '霍斯列赫之战后苏尔海二世被废；俄国所立之汗至1859年。', 'probable'),
       (KAB, RUS, 'merged_into', 1822, '', 'The grand prince abolished and the Kabardian Provisional Court set up (1822).', '大公之职被废，设卡巴尔达临时法庭（1822年）。', 'probable'),
       (IMA, RUS, 'merged_into', 1859, '', 'Shamil\'s surrender at Gunib.', '沙米勒于古尼布投降。', 'probable'),
       (CIR, RUS, 'merged_into', 1864, '', 'The surrender at Qbaada and the expulsion of the Circassians.', '克巴阿达之降与切尔克斯人被逐。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19) and flags (§7c)
d.set_crosswalk(IMA, 'Caucasian Imamate', relation='same', wikidata='Q2088141', source=CLIO,
                note_en='Snapshots 1828–1835 (38.2 thousand km²), 1836–1856 and 1857–1858 (34.9); Cliopatria v0.21 draws no other polity of this batch',
                note_zh='快照1828—1835年（38.2千平方公里）、1836—1856年与1857—1858年（34.9）；Cliopatria v0.21未绘本批其他政权')
d.add_flag(CIR, start=1861, end=1864, commons_file='Circassian flag.svg', evidence='attested', source=W, name_en='Green banner with twelve stars and three arrows', name_zh='十二星三箭绿旗',
           certainty='probable',
           note_en='The green banner with twelve gold stars and three crossed arrows, made for the Circassian national assembly in the 1830s and described by Bell and Longworth (1836–1837), the flag of the confederation (enwiki "Circassia"; Commons "Circassian National Banner – Longworth Description").',
           note_zh='十二金星三交叉箭之绿旗，1830年代为切尔克斯全民大会所制，贝尔与朗沃思有所描述（1836—1837年），为联邦之旗（英文维基“切尔克斯”；Commons“朗沃思所述切尔克斯国旗”）。')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #20 Roman Empire
#     for the upper bound; the Golden Horde successors, Crimea, Lithuania and the Rus' principalities (S218–S223), the South Caucasian khanates and Georgian kingdoms (G06).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
WQ = g('C', 'Waqf and community charity only.', '仅有瓦合甫与村社之慈善。')
MTN = g('C', 'Mountain farming, herding and crafts.', '山地农耕、畜牧与手工业。')
SMC = g('C', 'Small forces in local wars.', '小规模兵力参与地方战事。')
RT = {}
RT[TAR] = [CC(g('C', 'Plain farming, herding and the Derbent–Astrakhan trade.', '平原农牧与杰尔宾特—阿斯特拉罕贸易。'), g('B', 'Led Dagestani forces; held the Terek line.', '统率达吉斯坦诸军；据捷列克一线。'), OC, TC,
              g('C', 'Elected shamkhal with beks.', '选立之沙姆哈尔偕诸贝克。'), WQ),
           CC(g('C', 'Farming and trade; Ottoman sanjak revenues.', '农业与贸易；奥斯曼桑贾克之收入。'), g('B', 'Shirvan campaign; routed the Russians at Karaman.', '希尔万之役；于卡拉曼击溃俄军。'), OC, TC,
              g('C', 'Divided between shamkhal and krym-shamkhal.', '沙姆哈尔与克里姆沙姆哈尔分治。'), WQ),
           CC(g('C', 'Caspian plain farming; Safavid subsidy.', '里海平原农业；萨法维津贴。'), g('C', 'Won at Germenchik (1651); defensive wars.', '胜于格尔缅奇克（1651年）；防御战争。'), OC, TC,
              g('C', 'Shamkhal under Safavid suzerainty.', '萨法维宗主权下之沙姆哈尔。'), WQ),
           CC(g('C', 'Small coastal domain.', '沿海小块领地。'), g('D', 'Weak; dependent on neighbours and Russia.', '弱小；依附邻邦与俄国。'), OC, TC,
              g('D', 'Rival shamkhals and contested successions.', '对立沙姆哈尔与继承之争。'), WQ)]
RT[KAI] = [CC(MTN, SMC, OC, TC, g('C', 'Utsmi elected within the house.', '家族内选立之乌兹米。'), WQ),
           CC(MTN, SMC, g('B', 'Kubachi metalwork and Kaitag embroidery.', '库巴奇金属工艺与凯塔格刺绣。'), TC, g('C', 'Utsmi under Safavid tribute.', '萨法维贡赋下之乌兹米。'), WQ),
           CC(MTN, g('B', 'Led the coalition that beat Quba (1774).', '率联军败库巴（1774年）。'), g('B', 'Kubachi metalwork and Kaitag embroidery.', '库巴奇金属工艺与凯塔格刺绣。'), TC, g('C', 'Utsmi with the beks and village heads.', '乌兹米偕诸贝克与村长。'), WQ),
           CC(MTN, SMC, OC, TC, g('D', 'Disputed successions; Russian pressure.', '继承之争；俄国压迫。'), WQ)]
RT[AVA] = [CC(MTN, SMC, OC, TC, g('C', 'Nutsal with beks and communities.', '努察尔偕诸贝克与村社。'), WQ),
           CC(MTN, SMC, OC, TC, g('C', 'Nutsal over tributary communities.', '努察尔统领纳贡村社。'), WQ),
           CC(MTN, g('B', 'Beat Nader in the mountains (1741); raids on Georgia.', '于山中败纳迪尔（1741年）；袭掠格鲁吉亚。'), OC, TC, g('C', 'Khan with the Avar assemblies.', '汗偕阿瓦尔大会。'), WQ),
           CC(g('C', 'Mountain economy; tribute from the khanates.', '山地经济；诸汗国之贡。'), g('B', 'Took tribute from Georgia and the khanates.', '受格鲁吉亚与诸汗国之贡。'), OC, TC, g('C', 'Khan over subjected free societies.', '汗统领所服之自由社会。'), WQ)]
RT[KAB] = [CC(g('C', 'Herding, horses and slave trade.', '畜牧、马匹与奴隶贸易。'), g('B', 'Defeated Sheikh Haydar (1486); raids to Astrakhan.', '败谢赫·海达尔（1486年）；袭至阿斯特拉罕。'), OC, TC,
              g('C', 'Grand prince with princes and khasa.', '大公偕诸公与哈萨。'), g('C', 'Customary law (khabze); slavery.', '习惯法（哈布泽）；奴隶制。')),
           CC(g('C', 'Herding, horses and trade with Muscovy.', '畜牧、马匹与对莫斯科贸易。'), g('B', 'Dominant power of the central Caucasus.', '中高加索之强权。'), OC, TC,
              g('C', 'Elected grand prince; Beslan\'s courts.', '选立之大公；别斯兰之法庭。'), g('C', 'Customary law (khabze); slavery.', '习惯法（哈布泽）；奴隶制。')),
           CC(g('C', 'Herding and horse breeding.', '畜牧与养马。'), g('B', 'Destroyed the Crimean army at Kanzhal (1708).', '于坎扎尔歼灭克里米亚军（1708年）。'), OC, TC,
              g('C', 'Grand prince amid princely civil wars.', '诸公内战中之大公。'), g('C', 'Customary law (khabze); slavery.', '习惯法（哈布泽）；奴隶制。')),
           CC(g('C', 'Herding; trade at Mozdok.', '畜牧；莫兹多克之贸易。'), g('C', 'Raids and wars against the Russian line.', '对俄国防线之袭掠与战争。'), OC, TC,
              g('C', 'Grand prince and khasa; strife 1793–1809.', '大公与哈萨；1793—1809年内争。'), g('D', 'Plague and war cut the population.', '瘟疫与战争使人口锐减。'))]
RT[AKU] = [CC(g('C', 'Terraced farming and herding.', '梯田农耕与畜牧。'), SMC, OC, TC, g('C', 'Qadi with the societies\' councils.', '卡迪偕诸社会议会。'), WQ),
           CC(g('C', 'Terraced farming; noted villages.', '梯田农耕；村落著称。'), g('C', 'Army up to 17,000; killed the Avar nutsal (1774).', '兵力可达一万七千；杀阿瓦尔努察尔（1774年）。'), OC, TC,
              g('C', 'Qadi with the societies\' councils.', '卡迪偕诸社会议会。'), WQ)]
RT[GAZ] = [CC(MTN, SMC, g('B', 'Kumukh, a centre of Islamic scholarship.', '库穆赫，伊斯兰学术中心。'), TC, g('C', 'Council elects the khalklavchi.', '议会推选哈尔克拉夫奇。'), WQ),
           CC(g('C', 'Mountain economy; Shirvan booty and revenue.', '山地经济；希尔万之战利品与税收。'), g('B', 'Took Shamakhi (1721); fought Nader.', '取沙马基（1721年）；抗纳迪尔。'), g('B', 'Kumukh, a centre of Islamic scholarship.', '库穆赫，伊斯兰学术中心。'), TC,
              g('C', 'Khan with the divan.', '汗偕迪万。'), WQ),
           CC(MTN, g('B', 'Took Derbent, Quba (1747) and Shirvan (1760).', '取杰尔宾特、库巴（1747年）与希尔万（1760年）。'), OC, TC, g('C', 'Khan with the divan.', '汗偕迪万。'), WQ),
           CC(MTN, g('C', 'Long war with Russia; lost Kura.', '对俄长期战争；失库拉。'), OC, TC, g('C', 'Khan with the divan.', '汗偕迪万。'), WQ)]
RT[DER] = [CC(g('B', 'Caspian port, silk and paper workshops, mint.', '里海港口，丝绸与造纸作坊，铸币厂。'), SMC, OC, TC, g('C', 'Khan over town and villages.', '汗统城市与诸村。'), WQ)]
RT[MEK] = [CC(MTN, SMC, OC, TC, g('C', 'Khans of the Qara Mehdi line.', '卡拉·梅赫迪一系之汗。'), WQ),
           CC(MTN, SMC, OC, TC, g('C', 'Khans of the Qara Mehdi line.', '卡拉·梅赫迪一系之汗。'), WQ)]
RT[IMA] = [CC(g('D', 'War economy of the mountains.', '山地战争经济。'), g('B', 'Holy war; raided Kizlyar (1831).', '圣战；袭基兹利亚尔（1831年）。'), OC, TC,
              g('C', 'Imam with murids; sharia courts.', '伊玛目偕穆里德；沙里亚法庭。'), g('D', 'War and executions of opponents.', '战争与处决反对者。')),
           CC(g('D', 'War economy of the mountains.', '山地战争经济。'), g('C', 'Besieged at Akhulgo (1839).', '被围于阿胡尔戈（1839年）。'), OC, TC,
              g('C', 'Imam with naibs in Avaria.', '伊玛目偕阿瓦尔之纳伊卜。'), g('D', 'War and executions of opponents.', '战争与处决反对者。')),
           CC(g('C', 'Taxed mountain economy; own treasury.', '征税之山地经济；自有国库。'), g('A', 'Held off Russia for two decades; won at Dargo.', '抵御俄国二十年；胜于达尔戈。'), OC,
              g('C', 'Own gunpowder and cannon workshops.', '自有火药与火炮作坊。'),
              g('B', 'Naibates, divan, treasury and sharia law.', '纳伊卜区、迪万、国库与沙里亚法。'), g('D', 'Total war, famine and deportations.', '总体战、饥荒与迁徙。'))]
RT[CIR] = [CC(g('D', 'Herding and farming under blockade.', '封锁下之畜牧与农耕。'), g('C', 'Resisted the final Russian offensive.', '抵抗俄军最后攻势。'), OC, TC,
              g('C', 'Parliament, districts and a law code.', '议会、诸区与法典。'), g('D', 'War, famine and mass expulsion.', '战争、饥荒与大规模驱逐。'))]
RSRC = {TAR: WR + ';' + GSE_TAR, KAI: WR + ';' + FLOOR_SD, AVA: WR, KAB: WR + ';' + DRUZH_24, AKU: WR + ';' + ALIEV_AKU, GAZ: WR + ';' + BS_UTS,
        DER: WR + ';' + GE_FATALI, MEK: WR, IMA: W + ';' + KU_CW, CIR: W + ';' + RICH_CIR}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ADDS:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ADDS:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
