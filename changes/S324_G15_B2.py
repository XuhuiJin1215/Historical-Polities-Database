"""S324 — S3-G15-B2: the Ethiopian Empire (P00602, 1270–1936 and 1941–1974) re-phased and its ruler list checked, with the effective rulers
of the Zemene Mesafint (the Yejju regents) and of the regency of 1916–1930; the Kingdom of Shewa (c. 1682–1856, 1865–1889) added (S322 C042);
the regional houses of the Zemene Mesafint and Medri Bahri tested under R3 a (S322 C018, C054): the house of Semien (1771–1855) passes and is
added; Tigray, Medri Bahri and the Gojjam, Damot and Dembiya lordships recorded `i5_v1`, Wollo and Wag deferred; the negus kingdoms under
Yohannes IV and his successors recorded `i5_v1` (C065); Italian-occupied Ethiopia (1936–1941) as an administration (W10). Standards v1.62.
Every ruler row checked against the English Wikipedia ("List of emperors of Ethiopia", its tables; "List of rulers of Shewa", its tables; the
articles on the emperors, regents and lords named in the notes) and an independent list: WorldStatesmen "Ethiopia" (emperors, regents,
chief ministers, the rulers of Shewa; read 2026-11-30). The house of Semien has no independent list (enwiki only, after Pearce and the
Encyclopaedia Aethiopica): its rows stay at probable or below (standards §10). Bahru Zewde, A History of Modern Ethiopia (Cambridge Core,
search extracts) for the Zemene Mesafint and the constitutions. Cliopatria v0.21 ("Ethiopian Empire", "Ethiopia").
PROPOSED 2026-11-30 (S324). Report notes/sessions/2026-11-30-S324-G15-B2.md. Templates: changes/S323_G15_B1.py, changes/S320_G14_B6.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Zemene Mesafint in phases: 'a' a kingmakers phase 1769–1784 (autocratic monarchy, Ras Mikael Sehul as effective regent 1768–1771;
     Tekle Giyorgis I "the last emperor to exercise authority on his own", Rubenson) and a dual-rule phase 1784–1855 from Ali I's victory over
     Tekle Giyorgis I to Tewodros II, with the Yejju regents as effective rulers | 'b' one dual-rule phase 1769–1855.
  D2 The government of Haile Selassie: 'a' autocratic monarchy 1930–1936 and 1941–1974 (the constitutions of 1931 and 1955 vested all power in
     the emperor, who appointed and dismissed ministers without parliament: "a legal charter for the consolidation of absolutism", Bahru Zewde);
     one phase 1941–1974; no prime-minister rows | 'b' constitutional monarchy from the revised constitution (4 November 1955): a phase
     1955–1974 and five prime-minister rows (Makonnen Endalkachew to Mikael Imru).
  D3 The start of the Kingdom of Shewa: 'a' c. 1682, Nagasi Krestos (ruling prince of Menz and Ifat; the line ruled without a governor from
     Gondar; tier A on Bruce's Amha Iyasus and the royal chronicle's Asfa Wossen) | 'b' c. 1744, Amha Iyasus, the first ruler named in a record
     of his own time (−1 phase, −3 rows).
  D4 The house of Semien: 'a' added, 1771–1855 (Ras Gebre, Haile Maryam and Wube: 84 years by their own succession, wars with Gugsa, Wolde
     Selassie, the regents and Egypt, Tigray conquered 1831, embassies to France and Egypt) | 'b' recorded `i5_v1` (the regents' recognition of
     Wube, 1827, read as the overlord's choice).
  D5 The other tests: 'a' Tigray `i5_v1` (no house held it by its own succession for 25 years), Medri Bahri `i5_v1`, the Gojjam, Damot and
     Dembiya lordships `i5_v1` (the regents disposed of them), Wollo and Wag `defer` to the Stage 3 close (no dated list reached), the negus
     kingdoms `i5_v1` | 'b' Tigray under Ras Wolde Selassie added (1788–1816, one ruler); Wollo and Wag recorded `i4`.
Run from the repo root:  python changes/S324_G15_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S324')
DATE = '2026-11-30'
W, CLIO = 'enwiki', 'cliopatria'
ETH, DERG, ITA, UK, EGY, MAH = 'P00602', 'P01244', 'P00870', 'P00859', 'P00924', 'P01041'
TAG = ('S3-G15-B2 (S324): ', 'S3-G15-B2（S324）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA, CE, YR = 'circa', 'floruit', 'unknown', 'exact', 'century', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    EMW=('enwiki_ethiopia_g15b2', 'English Wikipedia, "List of emperors of Ethiopia" (its tables), "Ethiopian Empire", "Zemene Mesafint", "Mikael Sehul", '
         '"Ali I of Yejju", "Aligaz of Yejju", "Gugsa of Yejju", "Yimam of Yejju", "Marye of Yejju", "Dori of Yejju", "Ali II of Yejju", "Mentewab", '
         '"Tekle Giyorgis I", "Tekle Haymanot II", "Three battles of Sarbakusa", "Tewodros II", "Yohannes IV", "Menelik II", "Lij Iyasu", "Zewditu", '
         '"Haile Selassie", "1931 Constitution of Ethiopia", "1955 Constitution of Ethiopia", "Flag of Ethiopia", "Battle of Ayshal", "Battle of '
         'Derasge" (read through the API in the built-in browser, S324)', 'https://en.wikipedia.org/wiki/List_of_emperors_of_Ethiopia',
         'Emperors with reign dates (Yekuno Amlak 10 August 1270 to Haile Selassie 12 September 1974); rivals marked non-dynastic or in opposition; '
         'Zemene Mesafint from the murder of Iyoas I (7 May 1769) to the coronation of Tewodros II (11 February 1855): 1771–1784 an interregnum, '
         'Ali I defeated Tekle Giyorgis I at Afara Wanat (1784) and made Iyasu III "a full puppet"; the Wara Sheh (Yejju) regents Ali I, Aligaz, '
         'Gugsa, Yimam, Marye, Dori and Ali II ruled in the emperors\' name, with tribute, attendance and confirmation of the other lords; Ras Wolde '
         'Selassie of Tigray regent 1797–1800; Mikael Sehul Ras Bitwoded and Enderase 22 January 1768, defeated at Sarbakusa (May 1771); '
         'Mentewab crowned co-ruler 1730, regent for Iyasu II and Iyoas I; Ras Tafari regent and heir 1916–1930, negus 1928; constitutions of 16 July '
         '1931 ("all power ... vested in the emperor") and 4 November 1955 ("a legal charter for the consolidation of absolutism", Bahru Zewde: the '
         'emperor appoints and dismisses ministers without parliament); the tricolour adopted by Menelik II in 1897 (red uppermost to 1914), the Lion '
         'of Judah flag of the empire.'),
    WSE=('ws_ethiopia_g15b2', 'WorldStatesmen.org, "Ethiopia" (emperors, regents, chief ministers and prime ministers; Shewa: ruling princes and kings; '
         'capitals) (built-in browser, S324)', 'https://www.worldstatesmen.org/Ethiopia.html',
         'Independent list: emperors from 1268 with month dates, those "in opposition" listed apart; Mentewab dowager empress-regent 1730–1769; Ras '
         'Tafari regent 1916–1930; chief ministers from 1909 and prime ministers from 1942; capitals Teguelat 1268–c. 1412, Danqaz 1604–1634, Gondar '
         '1636–1855, Magdella 1855–1868, Mekele 1886–1889, Finfine 1880–1886, Addis Ababa; Shewa: Negasi Krestos 1682–1703, Sebestyanos 1703–6 March '
         '1719, Qedami Qal 1719–23 February 1744, Amha Iyasus 1744–6 February 1775, Tewodros (Asfa Wossen) 1775–30 July 1807, Welde Giyorgis (Wossen '
         'Seged) 1807–7 June 1813, Sahle Selassie 1813–12 October 1847 (styled Ras to 1839, then king), Haile Melekot 1847–9 November 1855, Sahle '
         'Mariam 9 November 1855–1856; annexed 1856–1859 and 1860–1864 (Haile Mikael, Bezabeh, Seyfu); Sahle Mariam August 1865–10 March 1889.'),
    BZ=('bahru_zewde_g15b2', 'Bahru Zewde, A History of Modern Ethiopia, 1855–1991 (2nd ed., 2001), chapter 1 (Cambridge Core book part; search extracts, '
        'S322 and S324)', 'https://www.cambridge.org/core/books/history-of-modern-ethiopia/',
        'Independent: from 1769 to 1855 the emperors were "little more than puppets in the hands of the forceful nobility"; the emperor had '
        '"practically no army of his own" and about 300 thalers a year in the 1830s–1840s against 75,000 for Ras Walda-Sellase of Tegre and more for '
        'Negus Sahla-Sellase of Shewa; the 1955 constitution "a legal charter for the consolidation of absolutism" (quoted in enwiki).'),
    SKW=('enwiki_shewa_kingdom_g15b2', 'English Wikipedia, "Kingdom of Shewa", "List of rulers of Shewa" (its tables), "Nagasi Krestos", "Amha Iyasus", '
         '"Asfaw Wossen (ruler of Shewa)", "Wossen Seged", "Sahle Selassie", "Haile Melekot" (built-in browser, S324)',
         'https://en.wikipedia.org/wiki/List_of_rulers_of_Shewa',
         'Nagasi Krestos c. 1682–c. 1703 (abeto; united Menz, defeated the Arsi 1683, took Ifat, capital Debre Berhan; died at Gondar paying homage '
         'to Iyasu I); Sebestyanos c. 1703–1718 (took the title Merid Azmach unilaterally); Kidane Kale (Abuye) c. 1718–1744; Amha Iyasus c. 1744–1775 '
         '(Doqaqit, then Ankober; met by Bruce at Gondar 1771, "more like an honoured ally than a vassal"); Asfa Wossen c. 1775–1808 (tribute to Tekle '
         'Giyorgis I in 1784, the last exacted until Tewodros II); Wossen Seged c. 1808–June 1813 (styled Ras; named by Salt 1809–1810); Sahle '
         'Selassie 12 June 1813–22 October 1847 (Merid Azmach, negus after 1839, "without the authority of the Emperor"); Haile Melekot 1847–9 November '
         '1855; Sahle Mariam (Menelik) 9 November 1855–1856 and August 1865–10 March 1889; governors appointed by Tewodros II 1856–1865.'),
    SMW=('enwiki_semien_g15b2', 'English Wikipedia, "Semien Province", "Haile Maryam Gebre", "Wube Haile Maryam", "Battle of Debre Abbay", "Debarq" '
         '(built-in browser, S324)', 'https://en.wikipedia.org/wiki/Semien_Province',
         'Ras Gebre son of Dejazmach Tasfa governed Semien 1771–1815 "for more than four decades" (fortress of Amba Hay); Pearce: Gugsa\'s war on him '
         '(1812) and Wolde Selassie\'s invasion of Welkait (1813); Haile Maryam succeeded 1815, raided Tigray (1817), deposed Emperor Gigar (1826), '
         'died after Waldeba; the Semien officers chose Wube over Merso (1826); Ras Yimam recognised his governorship for his fealty (1827); '
         'Sabagadis drove him out (1830); Debre Abbay (14 February 1831) and the conquest of Tigray by 1835, Mereb Melash 1832; embassy to Louis '
         'Philippe (1840–1841), the metropolitan Salama III obtained from Egypt (1841); Debre Tabor (1842); raid on Hergigo (1849); exempt from '
         'attendance at Ras Ali II\'s court; defeated at Derasge (9 February 1855). Debarq market paid Wube 3,000 thalers (1830s).'),
    HSW=('enwiki_houses_g15b2', 'English Wikipedia, "Tigray Province", "Wolde Selassie", "Subagadis Woldu", "Medri Bahri", "Hamasien", "Gojjam", "Goshu '
         'Zewde", "Wollo Province", "Wag Province", "Yejju", "Mikael of Wollo", "Tekle Haymanot of Gojjam" (built-in browser, S324)',
         'https://en.wikipedia.org/wiki/Tigray_Province',
         'Tigray: "a Tigrayan dynasty in the proper sense never came into existence"; Mikael Sehul\'s line to c. 1788 (his son, grandson and nephew '
         '"each briefly"), Wolde Selassie of Enderta 1788–1816, civil war to 1822, Sabagadis 1822–1831, Wube 1831–1855; governors normally appointed '
         'by Gondar or confirmed. Medri Bahri: hereditary Hab Sellus lineages (Tsazzega, Hazzega) appointed under Fasilides; Mikael Sehul took '
         'Hamasen 1766; Wolde Selassie appointed over it 1795; Sabagadis appointed Embet Ellen; Wube confirmed her and was de facto head 1839–1855; '
         'Tewodros and Yohannes appointed its governors; Ras Alula 1876. Gojjam: Goshu Zewde and Birru Goshu; Ras Ali II disinherited Kenfu Hailu\'s '
         'sons for them (1839) and then gave the lands to Menen; Marye given Maru\'s Dembiya (1827). Wollo: the Mammedoch (Warra Himano) imams, '
         'hereditary through the 18th and 19th centuries (no dated list in enwiki). Wag: the wagshums of Zagwe descent (Bruce). Negus Tekle '
         'Haymanot of Gojjam crowned by Yohannes IV (1881); Mikael of Wollo crowned negus (1914).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms
for tid, en, zh, nen, nzh in [
        ('title.enderase', 'Enderase', '恩德拉塞（摄政）', 'Inderase: regent of the Ethiopian Empire, the office of the Zemene Mesafint kingmakers and of Ras Tafari (balemulu enderase, 1916–1930)',
         '埃塞俄比亚帝国之摄政，王子时代诸拥立者及塔法里（全权摄政，1916—1930年）之职'),
        ('title.meridazmach', 'Merid Azmach', '梅里德·阿兹马奇', 'The style of the rulers of Shewa from Sebestyanos (c. 1703) to Sahle Selassie, taken without a grant from Gondar',
         '自塞巴斯蒂亚诺斯（约1703年）至萨赫勒·塞拉西之舍瓦统治者称号，未经贡德尔授予'),
        ('title.abeto', 'Abeto', '阿贝托', 'A style of princes of the Solomonic house; Nagasi Krestos of Shewa', '所罗门王室诸王子之称；舍瓦之纳加西·克雷斯托斯'),
        ('title.ras', 'Ras', '拉斯', 'The highest Ethiopian title below the negus ("head")', '埃塞俄比亚内古斯之下最高称号（“首”）'),
        ('title.dejazmach', 'Dejazmach', '德贾兹马奇', 'Ethiopian title of a provincial lord or general ("commander of the gate")', '埃塞俄比亚地方领主或将领之称号（“门之统领”）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='m', source=EMW)
PLACES = [('place.tegulet', 'Tegulet', '特古莱特', 'Seat of the early Solomonic kings in Shewa (WorldStatesmen: 1268–c. 1412); the site lies in Termaber woreda',
           '早期所罗门诸王于舍瓦之驻地（WorldStatesmen：1268—约1412年）；遗址在特尔马贝尔县', 'Termaber', '特尔马贝尔', '~Termaber', WSE),
          ('place.debre_berhan', 'Debre Berhan', '德布雷伯汉', 'Zara Yaqob\'s residence (1456–1468) and Nagasi Krestos\'s seat', '扎拉·雅各布之驻地（1456—1468年）及纳加西·克雷斯托斯之驻地',
           'Debre Birhan', '德布雷伯汉', 'Debre Birhan', EMW),
          ('place.gorgora', 'Gorgora', '戈尔戈拉', 'Susenyos\'s palace on Lake Tana, with Danqaz nearby (1607–1636)', '苏塞尼奥斯于塔纳湖畔之宫，旁有丹卡兹（1607—1636年）',
           'Gorgora', '戈尔戈拉', 'Gorgora', EMW),
          ('place.debre_tabor', 'Debre Tabor', '德布雷塔博尔', 'Seat of the Yejju regents (1784–1855) and of Tewodros II', '叶朱摄政（1784—1855年）及特沃德罗斯二世之驻地',
           'Debre Tabor', '德布雷塔博尔', 'Debre Tabor', EMW),
          ('place.magdala', 'Magdala', '马格达拉', 'Tewodros II\'s fortress (Amba Mariam), stormed by the British (1868)', '特沃德罗斯二世之要塞（安巴马里亚姆），1868年为英军攻破',
           'Amba Mariam', '安巴马里亚姆', 'Amba Mariam', EMW),
          ('place.mekelle', 'Mekelle', '默克莱', 'Yohannes IV\'s capital', '约翰内斯四世之都', 'Mekelle', '默克莱', 'Mekelle', EMW),
          ('place.ankober', 'Ankober', '安科贝尔', 'Capital of the Kingdom of Shewa', '舍瓦王国之都', 'Ankober', '安科贝尔', 'Ankober', SKW),
          ('place.entoto', 'Entoto', '恩托托', 'Menelik\'s capital before Addis Ababa (1881–1886)', '梅内利克于亚的斯亚贝巴之前之都（1881—1886年）', 'Mount Entoto', '恩托托山', 'Mount Entoto', SKW),
          ('place.inchetkab', 'Inchetkab', '因切特卡卜', 'Capital of Semien in the 18th and 19th centuries; point of Debarq for coordinates', '18—19世纪瑟门之都；坐标取德巴尔克',
           'Debarq', '德巴尔克', '~Debarq', SMW)]
for pid_, en, zh, nen, nzh, men, mzh, wiki, src in PLACES:
    d.add_term('places', source=src, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='ETH')
    d.request_wikidata('places', pid_, wiki)

SRC = {ETH: X2(W, EMW, WSE, BZ, CLIO)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == ETH]:
    d.delete_attribute(ETH, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
d.delete_measure(ETH, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
d.delete_rating(ETH, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polities: the Kingdom of Shewa (C042) and the house of Semien (C054, D4 a)
SKSRC = X2(W, SKW, WSE, BZ)
SHK = d.add_polity(
    fields=dict(name_en='Kingdom of Shewa', name_zh='舍瓦王国', region_id='reg.east_africa', present_day_codes='ETH', founder_en='Nagasi Krestos',
                founder_zh='纳加西·克雷斯托斯', evidence_tier='A', enwiki='Kingdom of Shewa', wikidata='Q141270443'),
    spans=[dict(start=1682, end=1856, start_precision=CA, end_precision=YR, certainty=PB, source=SKSRC,
                note_en=TAG[0] + 'The Amhara principality of Menz and Shewa, added under S322 C042 (D3 a). Shewa had been lost to the emperors by the end of '
                'Sarsa Dengel\'s reign; Nagasi Krestos of Agancha united the Amhara districts of Menz, defeated the Arsi Oromo (1683), took Ifat and '
                'proclaimed himself ruling prince (c. 1682); no governor came from Gondar, and his successors took the style Merid Azmach without a grant '
                '(Sebestyanos, c. 1703). Amha Iyasus (from 1744) founded Ankober and kept out of the struggles at Gondar, met at court in 1771 "more like '
                'an honoured ally than a vassal"; Asfa Wossen paid tribute to Tekle Giyorgis I (1784), the last until Tewodros II; Sahle Selassie took the '
                'title negus (1839) "without the authority of the Emperor" and conquered the Oromo and Gurage south. Ends when Tewodros II conquered Shewa '
                'after Haile Melekot\'s death (9 November 1855) and took the boy Menelik (1856). Evidence tier A (I4 v1.24): the first contemporary records '
                'name Amha Iyasus (Bruce, 1771) and Asfa Wossen (the royal chronicle of Tekle Giyorgis I, 1784), within the first half (midpoint 1785).',
                note_zh=TAG[1] + '门兹与舍瓦之阿姆哈拉公国，依S322 C042增补（D3 a）。萨尔萨·丹格尔末年舍瓦已失于皇帝；阿甘查之纳加西·克雷斯托斯统一门兹诸阿姆哈拉区，败阿尔西奥罗莫人'
                '（1683年），取伊法特，自立为统治亲王（约1682年）；贡德尔未派长官，其继任者未经授予而自称梅里德·阿兹马奇（塞巴斯蒂亚诺斯，约1703年）。阿姆哈·伊亚苏斯（1744年起）'
                '建安科贝尔，不涉贡德尔之争，1771年至宫廷“与其说为附庸，不如说为受尊之盟友”；阿斯法·沃森向特克莱·基约尔吉斯一世纳贡（1784年），此后至特沃德罗斯二世无复纳贡；'
                '萨赫勒·塞拉西称内古斯（1839年）“未经皇帝授权”，征服奥罗莫与古拉格南部。海尔·梅勒科特卒（1855年11月9日）后特沃德罗斯二世征服舍瓦，携幼年梅内利克而去（1856年）而止。'
                '证据等级A（I4 v1.24）：最早之同时代记载载阿姆哈·伊亚苏斯（布鲁斯，1771年）与阿斯法·沃森（特克莱·基约尔吉斯一世之王家编年史，1784年），在前半期内（中点1785年）。'),
           dict(start=1865, end=1889, start_precision=XA, end_precision=XA, certainty=CT, source=SKSRC,
                note_en='After a gap (1856–1865: Tewodros II\'s governors, Haile Mikael and Bezabeh, with Seyfu Sahle Selassie\'s revolt of 1859–1860), '
                'Menelik escaped from Magdala and was proclaimed negus at Ankober (August 1865). He submitted to Yohannes IV at Liche (March 1878), paid '
                'tribute and kept his crown, army, wars and treaties (Italy, 1883), conquering the south from Gurage to Harar (1887). Ends when Menelik '
                'became emperor on Yohannes\'s death (10 March 1889) and Shewa was the core of the empire (S3-G15-B2, S324).',
                note_zh='经中断（1856—1865年：特沃德罗斯二世之长官海尔·米凯尔与贝扎贝，及1859—1860年赛福·萨赫勒·塞拉西之叛）后，梅内利克自马格达拉逃归，于安科贝尔称内古斯'
                '（1865年8月）。其于利切臣服约翰内斯四世（1878年3月），纳贡而保有王冠、军队、战争与条约（意大利，1883年），征服自古拉格至哈勒尔（1887年）之南部。约翰内斯卒'
                '（1889年3月10日）梅内利克即帝位，舍瓦成为帝国核心而止（S3-G15-B2，S324）。')],
    phases=[P(1682, 1744, 'Princes of Menz and Ifat', '门兹与伊法特之亲王',
              'From Nagasi Krestos\'s proclamation (c. 1682): the reconquest of Menz, Ifat and Debre Berhan from the Oromo, Sebestyanos\'s style of Merid '
              'Azmach, Abuye\'s reign, until the accession of Amha Iyasus (1744).',
              '自纳加西·克雷斯托斯自立（约1682年）起：自奥罗莫人收复门兹、伊法特与德布雷伯汉，塞巴斯蒂亚诺斯称梅里德·阿兹马奇，阿布耶之治，至阿姆哈·伊亚苏斯即位（1744年）止。'),
            P(1744, 1813, 'Ankober principality', '安科贝尔公国',
              'From Amha Iyasus (1744): Doqaqit and Ankober, firearms from the north, wars with the Karayu, Abichu and Tulama Oromo, neutrality in the '
              'Zemene Mesafint, Asfa Wossen\'s administration and tribute (1784), Wossen Seged as Ras, until his murder (1813).',
              '自阿姆哈·伊亚苏斯（1744年）起：多卡奇特与安科贝尔，自北方输入火器，与卡拉尤、阿比丘及图拉马奥罗莫人之战，于王子时代保持中立，阿斯法·沃森之治理与纳贡（1784年），'
              '沃森·塞格德称拉斯，至其遇刺（1813年）止。'),
            P(1813, 1856, 'Kingdom under Sahle Selassie and Haile Melekot', '萨赫勒·塞拉西与海尔·梅勒科特之王国',
              'From Sahle Selassie\'s accession (1813): the Tulama and Gurage conquered, the royal title (1839), British and French missions (Harris, '
              '1841–1843), famine and cholera (1829–1835), Haile Melekot\'s reign, until Tewodros II conquered Shewa (1855–1856).',
              '自萨赫勒·塞拉西即位（1813年）起：征服图拉马与古拉格，称王（1839年），英法使团（哈里斯，1841—1843年），饥荒与霍乱（1829—1835年），海尔·梅勒科特之治，'
              '至特沃德罗斯二世征服舍瓦（1855—1856年）止。'),
            P(1865, 1889, 'Menelik\'s kingdom', '梅内利克之王国',
              'From Menelik\'s return (1865): the wars with Gojjam (Embabo, 1882) and the submission to Yohannes IV (1878), Italian treaties and arms, '
              'the conquest of the south and of Harar (1887), Entoto and Addis Ababa (1886), until Menelik became emperor (1889).',
              '自梅内利克归国（1865年）起：与戈贾姆之战（恩巴博，1882年）与臣服约翰内斯四世（1878年），意大利条约与军火，征服南部与哈勒尔（1887年），恩托托与亚的斯亚贝巴'
              '（1886年），至梅内利克即帝位（1889年）止。')],
    ratings={}, source=SKSRC, reason_en='S322 C042 added (R3 a; D3 a): the Kingdom of Shewa, c. 1682–1856 and 1865–1889')
SMSRC = X2(W, SMW, BZ)
SEM = d.add_polity(
    fields=dict(name_en='Semien', name_zh='瑟门', region_id='reg.east_africa', present_day_codes='ETH;ERI', founder_en='Gebre', founder_zh='格布雷',
                evidence_tier='A', enwiki='Semien Province', wikidata='Q2918404'),
    spans=[dict(start=1771, end=1855, start_precision=CA, end_precision=XA, certainty=PB, source=SMSRC,
                note_en=TAG[0] + 'The lordship of the house of Ras Gebre in Semien, Welkait and Wogera, added under R3 a (S322 C054; D4 a). Ras Gebre, son of '
                'Dejazmach Tasfa, governed Semien from the early Zemene Mesafint (c. 1771) "for more than four decades" from Amba Hay and fought Ras Gugsa '
                '(1812) and Ras Wolde Selassie (1813); his son Haile Maryam succeeded (1815), raided Tigray and deposed an emperor (1826); the Semien '
                'officers chose Wube over his brother (1826). The regent Ras Yimam recognised Wube for his fealty after a defeat (1827): a confirmation, not '
                'a choice (R3 a). Wube conquered Tigray after Debre Abbay (1831) and the Mereb Melash (1832), sent an embassy to Louis Philippe (1840–1841) '
                'and obtained a metropolitan from Egypt (1841), raided Hergigo (1849), and was exempt from attendance at Ras Ali II\'s court. Ends with '
                'his defeat at Derasge by Kassa Hailu (9 February 1855). No independent list was read (enwiki after Pearce and the Encyclopaedia '
                'Aethiopica): certainty probable (§10). Evidence tier A (I4 v1.24): Pearce (1812–1813) names Ras Gebre and his son Haile Maryam, within '
                'the first half (midpoint 1813).',
                note_zh=TAG[1] + '拉斯格布雷家族于瑟门、韦尔凯特与沃格拉之领地，依R3 a增补（S322 C054；D4 a）。德贾兹马奇塔斯法之子拉斯格布雷自王子时代初（约1771年）治瑟门“四十余年”，'
                '据安巴海，与拉斯古格萨（1812年）及拉斯沃尔德·塞拉西（1813年）交战；其子海尔·马里亚姆继之（1815年），袭提格雷并废一帝（1826年）；瑟门军官舍其兄而立乌贝（1826年）。'
                '摄政拉斯伊玛姆于乌贝战败后因其效忠而认可之（1827年）：为确认而非择立（R3 a）。乌贝于德布雷阿拜之战后征服提格雷（1831年）及梅雷布河以北（1832年），遣使路易·菲利普'
                '（1840—1841年），自埃及请得都主教（1841年），袭赫尔吉戈（1849年），免于朝觐拉斯阿里二世之廷。1855年2月9日于德拉斯格为卡萨·海卢所败而止。未读到独立王表（英文维基据'
                '皮尔斯与《埃塞俄比亚百科全书》）：确定度为可能（§10）。证据等级A（I4 v1.24）：皮尔斯（1812—1813年）载拉斯格布雷及其子海尔·马里亚姆，在前半期内（中点1813年）。')],
    phases=[P(1771, 1815, 'Ras Gebre', '拉斯格布雷',
              'From Ras Gebre\'s succession (c. 1771): Semien, Welkait and Wogera held from Amba Hay through the wars of the kingmakers and the Yejju regents, '
              'Gugsa\'s invasion (1812) and Wolde Selassie\'s (1813), until his death (1815).',
              '自拉斯格布雷继位（约1771年）起：于拥立者与叶朱摄政之战中据安巴海而有瑟门、韦尔凯特与沃格拉，古格萨之入侵（1812年）与沃尔德·塞拉西之入侵（1813年），至其卒（1815年）止。'),
            P(1815, 1831, 'Haile Maryam and Wube in Semien', '瑟门之海尔·马里亚姆与乌贝',
              'From Haile Maryam\'s succession (1815): raids on Tigray (1817), the war with the regents and the emperor set up at Gondar (1826), Wube\'s '
              'succession, Kosso Ber (1827) and Sabagadis\'s invasion (1830), until Debre Abbay (1831).',
              '自海尔·马里亚姆继位（1815年）起：袭提格雷（1817年），与诸摄政之战及于贡德尔所立之帝（1826年），乌贝继位，科索贝尔之战（1827年）与萨巴加迪斯之入侵（1830年），'
              '至德布雷阿拜之战（1831年）止。'),
            P(1831, 1855, 'Wube\'s Semien and Tigray', '乌贝之瑟门与提格雷',
              'From Debre Abbay (1831): Tigray and the Mereb Melash conquered, the Lazarist mission and the French embassy, Abuna Salama III, Debre Tabor '
              '(1842), the raids on Hergigo and Bogos, until Kassa Hailu defeated Wube at Derasge (1855).',
              '自德布雷阿拜之战（1831年）起：征服提格雷与梅雷布河以北，遣使会传教团与法国使团，阿布纳萨拉马三世，德布雷塔博尔之战（1842年），袭赫尔吉戈与博戈斯，'
              '至卡萨·海卢于德拉斯格败乌贝（1855年）止。')],
    ratings={}, source=SMSRC, reason_en='S322 C054 tested under R3 a and added (D4 a): the house of Semien, c. 1771–1855')
SRC[SHK], SRC[SEM] = SKSRC, SMSRC

# ------------------------------------------------------------------ 3. re-phasing of the Ethiopian Empire (§1a)
PH = d.rephase(ETH, [
    P(1270, 1314, 'Early Solomonic kings', '早期所罗门诸王',
      'From Yekuno Amlak\'s victory at Ansata (1270): Tegulet in Shewa, the Hayq and Debre Libanos monasteries, the yearly succession of Yagbe\'u Seyon\'s five '
      'sons (1294–1299), Wedem Arad, until the accession of Amda Seyon (1314).',
      '自耶库诺·阿姆拉克于安萨塔之胜（1270年）起：舍瓦之特古莱特，海克与德布雷利巴诺斯修院，亚格贝乌·锡永五子逐年相继（1294—1299年），韦德姆·阿拉德，至阿姆达·锡永即位（1314年）止。'),
    P(1314, 1413, 'Amda Seyon to Dawit I', '自阿姆达·锡永至达维特一世',
      'From Amda Seyon\'s accession (1314): the conquest of Damot, Gojjam, Hadiya and Ifat (1316–1332), the Glorious Victories, the Kebra Nagast, the '
      'Ewostathian and Stephanite monks, Dawit I\'s wars with Ifat and Egypt, until his death (1413).',
      '自阿姆达·锡永即位（1314年）起：征服达莫特、戈贾姆、哈迪亚与伊法特（1316—1332年），《光荣胜利》，《王者荣耀》，尤斯塔修斯派修士，达维特一世与伊法特及埃及之战，至其卒（1413年）止。'),
    P(1413, 1434, 'Sons and grandsons of Dawit I', '达维特一世之子孙',
      'From Tewodros I\'s accession (1413): Yeshaq\'s wars with the sons of Sa\'ad ad-Din and his envoys to Aragon, the Falasha campaigns, five short '
      'reigns (1429–1434), until the accession of Zara Yaqob (1434).',
      '自特沃德罗斯一世即位（1413年）起：耶沙克与萨阿德丁诸子之战及其遣使阿拉贡，征伐法拉沙，五次短促之在位（1429—1434年），至扎拉·雅各布即位（1434年）止。'),
    P(1434, 1468, 'Reign of Zara Yaqob', '扎拉·雅各布之治',
      'From Zara Yaqob\'s accession (1434): the church councils and the Sabbath settlement, the delegation to the Council of Florence (1441), the victory '
      'at Gomit (1445), Debre Berhan, the purges of the nobility, until his death (1468).',
      '自扎拉·雅各布即位（1434年）起：教会会议与安息日之定，遣使佛罗伦萨大公会议（1441年），戈米特之胜（1445年），德布雷伯汉，清洗贵族，至其卒（1468年）止。'),
    P(1468, 1529, 'Baeda Maryam to Lebna Dengel', '自拜达·玛利亚姆至莱布纳·登格尔',
      'From Baeda Maryam\'s accession (1468): Empress Eleni\'s influence, Pêro da Covilhã and the Portuguese embassy of Alvares (1520–1526), Mahfuz\'s raids, '
      'until Imam Ahmad\'s victory at Shimbra Kure (1529).',
      '自拜达·玛利亚姆即位（1468年）起：太后埃莱尼之影响，佩罗·达科维良与阿尔瓦雷斯之葡萄牙使团（1520—1526年），马赫福兹之袭掠，至伊玛目艾哈迈德于欣布拉·库雷之胜（1529年）止。'),
    P(1529, 1543, 'Adal conquest', '阿达尔之征服',
      'From Shimbra Kure (1529): Imam Ahmad\'s occupation of most provinces, Lebna Dengel a fugitive (to 1540), the Portuguese expedition (1541), until '
      'the Imam\'s death at Wayna Daga (1543).',
      '自欣布拉·库雷之战（1529年）起：伊玛目艾哈迈德占领大部诸省，莱布纳·登格尔流亡（至1540年），葡萄牙远征（1541年），至伊玛目死于瓦伊纳·达加（1543年）止。'),
    P(1543, 1606, 'Gelawdewos to Za Dengel', '自格拉德沃斯至扎·登格尔',
      'From Wayna Daga (1543): the Oromo migrations into Bale, Shewa and Amhara, the war with Harar (1559), the Ottoman Habesh coast, Sarsa Dengel\'s '
      'campaigns, Bahrey\'s History of the Galla, until Susenyos took the throne (1606).',
      '自瓦伊纳·达加之战（1543年）起：奥罗莫人迁入巴莱、舍瓦与阿姆哈拉，与哈勒尔之战（1559年），奥斯曼哈贝什沿岸，萨尔萨·登格尔之征战，巴赫雷《加拉史》，至苏塞尼奥斯即位（1606年）止。'),
    P(1606, 1632, 'Reign of Susenyos', '苏塞尼奥斯之治',
      'From Susenyos\'s accession (1606): wars with the Oromo and Sennar, the Jesuit Pedro Páez and the palace of Gorgora, Catholicism as the state '
      'religion (1622/1626), the civil war over the faith, until his abdication and death (1632).',
      '自苏塞尼奥斯即位（1606年）起：与奥罗莫及森纳尔之战，耶稣会士佩德罗·派斯与戈尔戈拉宫，天主教为国教（1622/1626年），宗教内战，至其退位并卒（1632年）止。'),
    P(1632, 1706, 'Gondarine kings', '贡德尔诸王',
      'From Fasilides\'s accession (1632): the Jesuits expelled, Gondar founded (1636) with its castles, Yohannes I, Iyasu I\'s campaigns and reforms, '
      'until his deposition and murder (1706).',
      '自法西利德斯即位（1632年）起：驱逐耶稣会士，建贡德尔（1636年）及其城堡，约翰内斯一世，伊亚苏一世之征战与改革，至其被废遇害（1706年）止。'),
    P(1706, 1769, 'Later Gondarine kings and Mentewab', '贡德尔后期诸王与门特瓦布',
      'From Tekle Haymanot I\'s accession (1706): regicides and the non-Solomonic Yostos, Bakaffa\'s purge, Empress Mentewab as co-ruler and regent '
      '(1730–1769), the defeat on the Dinder (1744), Ras Mikael Sehul at Gondar, until the murder of Iyoas I (1769).',
      '自特克莱·海马诺特一世即位（1706年）起：弑君与非所罗门系之约斯托斯，巴卡法之清洗，皇后门特瓦布为共治者与摄政（1730—1769年），丁德尔河之败（1744年），拉斯米凯尔·塞胡勒入贡德尔，'
      '至伊约阿斯一世遇害（1769年）止。'),
    P(1769, 1784, 'Kingmakers', '拥立者',
      'From the murder of Iyoas I (1769): Ras Mikael Sehul\'s terror at Gondar and his defeat at Sarbakusa (1771), the emperors made and unmade by Fasil, '
      'Wand Bewossen and Kenfu Adam, Tekle Giyorgis I\'s attempt to rule, until Ali I deposed him at Afara Wanat (1784) (D1 a).',
      '自伊约阿斯一世遇害（1769年）起：拉斯米凯尔·塞胡勒于贡德尔之恐怖统治及其于萨尔巴库萨之败（1771年），法西勒、万德·贝沃森与肯富·亚当废立诸帝，特克莱·基约尔吉斯一世试图亲政，'
      '至阿里一世于阿法拉瓦纳特废之（1784年）止（D1 a）。'),
    P(1784, 1855, 'Yejju regency', '叶朱摄政',
      'From Ali I\'s victory (1784): the Wara Sheh regents of Debre Tabor ruling through puppet emperors, Gugsa\'s land policy, Ras Wolde Selassie\'s '
      'Tigray, the lords of Semien and Shewa beyond the regents\' reach, until Kassa Hailu defeated Ali II at Ayshal (1853) and Wube at Derasge (1855).',
      '自阿里一世之胜（1784年）起：德布雷塔博尔之瓦拉谢赫摄政经傀儡皇帝统治，古格萨之土地政策，拉斯沃尔德·塞拉西之提格雷，瑟门与舍瓦诸主不受摄政节制，'
      '至卡萨·海卢于艾沙尔败阿里二世（1853年）并于德拉斯格败乌贝（1855年）止。'),
    P(1855, 1868, 'Reign of Tewodros II', '特沃德罗斯二世之治',
      'From Tewodros II\'s coronation at Derasge (1855): Wollo and Shewa conquered, a salaried army, the Gafat foundry, the quarrel with Britain, revolts '
      'everywhere, until his death at Magdala (1868).',
      '自特沃德罗斯二世于德拉斯格加冕（1855年）起：征服沃洛与舍瓦，领饷之军队，加法特铸炮所，与英国交恶，四方叛乱，至其死于马格达拉（1868年）止。'),
    P(1868, 1889, 'Tekle Giyorgis II and Yohannes IV', '特克莱·基约尔吉斯二世与约翰内斯四世',
      'From Tekle Giyorgis II\'s accession (1868): Yohannes IV\'s victory (1871), the defeats of Egypt at Gundet and Gura (1875–1876), the kings of Shewa '
      'and Gojjam as vassals, the Boru Meda council (1878), Dogali (1887), until Yohannes fell at Metemma (1889).',
      '自特克莱·基约尔吉斯二世即位（1868年）起：约翰内斯四世之胜（1871年），于贡德特与古拉败埃及（1875—1876年），舍瓦与戈贾姆诸王为藩属，博鲁梅达会议（1878年），多加利之战'
      '（1887年），至约翰内斯死于梅特马（1889年）止。'),
    P(1889, 1916, 'Menelik II and Lij Iyasu', '梅内利克二世与利吉·伊亚苏',
      'From Menelik II\'s accession (1889): the Wuchale treaty, the victory at Adwa (1896), the conquests of the south and west, Addis Ababa, the railway '
      'and the first ministries (1907), Menelik\'s illness and the regencies, Lij Iyasu\'s reign, until his deposition (1916).',
      '自梅内利克二世即位（1889年）起：乌查莱条约，阿杜瓦之胜（1896年），征服南部与西部，亚的斯亚贝巴，铁路与首批部会（1907年），梅内利克病笃与摄政，利吉·伊亚苏之治，至其被废（1916年）止。'),
    P(1916, 1930, 'Zewditu and Ras Tafari', '泽维图与拉斯塔法里',
      'From the deposition of Lij Iyasu (1916): Empress Zewditu with Ras Tafari as regent and heir, Segale (1916), entry into the League of Nations (1923), '
      'Tafari\'s European tour (1924) and his crowning as negus (1928), until Zewditu\'s death (1930).',
      '自利吉·伊亚苏被废（1916年）起：女皇泽维图与摄政兼储君拉斯塔法里，塞加莱之战（1916年），加入国际联盟（1923年），塔法里出访欧洲（1924年）并加冕内古斯（1928年），至泽维图卒（1930年）止。'),
    P(1930, 1936, 'Haile Selassie before the Italian invasion', '意大利入侵前之海尔·塞拉西',
      'From Haile Selassie\'s accession (1930): the constitution of 1931 and its appointed parliament, the Walwal incident (1934), the Italian invasion '
      '(October 1935), until the fall of Addis Ababa (May 1936).',
      '自海尔·塞拉西即位（1930年）起：1931年宪法及其委任之议会，瓦尔瓦尔事件（1934年），意大利入侵（1935年10月），至亚的斯亚贝巴陷落（1936年5月）止。',
      short=('the regency ended with Zewditu\'s death (1930) and the span with the Italian conquest (1936)', '摄政终于泽维图之卒（1930年），存续区间终于意大利征服（1936年）')),
    P(1941, 1974, 'Restored empire', '复国之帝国',
      'From the return to Addis Ababa (May 1941): the British military mission, the Woyane rebellion (1943), the federation with Eritrea (1952) and its '
      'annexation (1962), the revised constitution (1955) with prime ministers appointed by the emperor, the coup attempt of 1960, the OAU at Addis '
      'Ababa (1963), the Wollo famine, until the Derg deposed the emperor (September 1974) (D2 a).',
      '自重返亚的斯亚贝巴（1941年5月）起：英国军事使团，沃亚内叛乱（1943年），与厄立特里亚之联邦（1952年）及其并入（1962年），修订宪法（1955年）与皇帝任命之首相，1960年政变未遂，'
      '亚的斯亚贝巴之非洲统一组织（1963年），沃洛饥荒，至德尔格废黜皇帝（1974年9月）止（D2 a）。')],
    source=SRC[ETH], reason='S324: re-cut under §1a by reigns, the Adal conquest, the Zemene Mesafint (D1 a) and the regency of 1916–1930')

# ------------------------------------------------------------------ 4. the empire's spans
d.set_polity(ETH, source=SRC[ETH], enwiki='Ethiopian Empire', wikidata='Q207521', present_day_codes='ETH;ERI')
d.set_span(ETH, 1, start=1270, end=1936, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[ETH],
           note_en=TAG[0] + 'The Solomonic empire from Yekuno Amlak\'s victory over the last Zagwe king (10 August 1270). The Adal conquest (1529–1543) and '
           'the Zemene Mesafint (1769–1855) are not gaps: the emperors kept territory and the court at Gondar (§3.3a). In the Zemene Mesafint the empire '
           'is ruled by kingmakers (1769–1784) and then by the Yejju regents as effective rulers in a dual-rule phase (1784–1855, R3 a, D1 a); the house '
           'of Semien (1771–1855) and the Kingdom of Shewa (c. 1682–1856) are separate polities whose lands count to them. Ends with the Italian conquest: '
           'Addis Ababa taken (5 May 1936) and the annexation (9 May 1936). Evidence tier A (I4 v1.24): first contemporary records under Yekuno Amlak and '
           'Amda Seyon (land grants, the chronicle of 1316/17), within the first half.',
           note_zh=TAG[1] + '自耶库诺·阿姆拉克败扎格维末王（1270年8月10日）起之所罗门帝国。阿达尔征服（1529—1543年）与王子时代（1769—1855年）不构成中断：皇帝仍据有领土与贡德尔朝廷（§3.3a）。'
           '王子时代帝国先由拥立者把持（1769—1784年），继由叶朱摄政为实际统治者，构成二元统治阶段（1784—1855年，R3 a，D1 a）；瑟门家族（1771—1855年）与舍瓦王国（约1682—1856年）'
           '为另立之政体，其土地计入各自。以意大利征服而止：亚的斯亚贝巴陷落（1936年5月5日）与兼并（1936年5月9日）。证据等级A（I4 v1.24）：最早之同时代记载见于耶库诺·阿姆拉克与'
           '阿姆达·锡永之世（土地赐予、1316/17年之编年史），在前半期内。')
d.set_span(ETH, 2, start=1941, end=1974, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[ETH],
           note_en='After a gap (1936–1941: Italian occupation as part of Italian East Africa, A0741; Haile Selassie in exile, and a government in '
           'exile alone does not continue a polity, §3.3a), Haile Selassie returned with British and Patriot forces and re-entered Addis Ababa (5 May '
           '1941): same emperor, title and order (§3.3). Eritrea federated with Ethiopia (15 September 1952) and was annexed (1962). Ends with the '
           'deposition of Haile Selassie by the Derg (12 September 1974); the monarchy was abolished on 21 March 1975 (P01244) (S3-G15-B2, S324).',
           note_zh='经中断（1936—1941年：意大利占领，并入意属东非，A0741；海尔·塞拉西流亡，而流亡政府本身不能延续政体，§3.3a）后，海尔·塞拉西随英军与爱国者武装归国，'
           '1941年5月5日重返亚的斯亚贝巴：同一皇帝、称号与秩序（§3.3）。厄立特里亚与埃塞俄比亚组成联邦（1952年9月15日）并于1962年被并入。1974年9月12日德尔格废黜海尔·塞拉西而止；'
           '君主制于1975年3月21日废除（P01244）（S3-G15-B2，S324）。')

# ------------------------------------------------------------------ 5. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

EM, EMF = 'title.emperor', 'title.empress_nvhuang'
RC = 'rival_claimant'
# --- the emperors: enwiki "List of emperors of Ethiopia" against WorldStatesmen; (rid, start, end, sp, ep, certainty, role, en, zh)
EMP = [
    ('R009997', 1270, 1285, XA, XA, CT, None, 'Restored the Solomonic line after Ansata (10 August 1270); died 19 June 1285 (WS: from 1268)', '安萨塔之战后复兴所罗门王系（1270年8月10日）；1285年6月19日卒（WS：1268年起）'),
    ('R009998', 1285, 1294, XA, YR, CT, None, 'Son of Yekuno Amlak', '耶库诺·阿姆拉克之子'),
    ('R009999', 1294, 1295, YR, YR, PB, None, 'Eldest of the five sons of Yagbe\'u Seyon, who in tradition were to reign one year each', '亚格贝乌·锡永五子之长，相传诸子约定各在位一年'),
    ('R010000', 1295, 1296, YR, YR, PB, None, 'Son of Yagbe\'u Seyon (one year each, tradition)', '亚格贝乌·锡永之子（相传各在位一年）'),
    ('R010001', 1296, 1297, YR, YR, PB, None, 'Son of Yagbe\'u Seyon (one year each, tradition)', '亚格贝乌·锡永之子（相传各在位一年）'),
    ('R010002', 1297, 1298, YR, YR, PB, None, 'Son of Yagbe\'u Seyon; Zin Asgad in WS', '亚格贝乌·锡永之子；WS作津·阿斯加德'),
    ('R010003', 1298, 1299, YR, YR, PB, None, 'Son of Yagbe\'u Seyon (one year each, tradition)', '亚格贝乌·锡永之子（相传各在位一年）'),
    ('R010004', 1299, 1314, YR, YR, CT, None, 'Brother of Yagbe\'u Seyon', '亚格贝乌·锡永之弟'),
    ('R010005', 1314, 1344, YR, YR, CT, None, 'Son of Wedem Arad; conquered Ifat, Hadiya and Damot (Glorious Victories)', '韦德姆·阿拉德之子；征服伊法特、哈迪亚与达莫特（《光荣胜利》）'),
    ('R010006', 1344, 1372, YR, YR, CT, None, 'Son of Amda Seyon I (Sayfa Arad)', '阿姆达·锡永一世之子（赛法·阿拉德）'),
    ('R010007', 1372, 1382, YR, YR, CT, None, 'Son of Newaya Krestos', '尼瓦亚·克雷斯托斯之子'),
    ('R010008', 1382, 1413, YR, XA, CT, None, 'Son of Newaya Krestos; died 6 October 1413 (WS: to 1411)', '尼瓦亚·克雷斯托斯之子；1413年10月6日卒（WS：至1411年）'),
    ('R010009', 1413, 1414, XA, XA, CT, None, 'Son of Dawit I; 12 October 1413 – 23 June 1414', '达维特一世之子；1413年10月12日—1414年6月23日'),
    ('R010010', 1414, 1429, YR, XA, CT, None, 'Son of Dawit I; to September 1429', '达维特一世之子；至1429年9月'),
    ('R010011', 1429, 1430, XA, XA, CT, None, 'Son of Yeshaq I; September 1429 – March 1430', '耶沙克一世之子；1429年9月—1430年3月'),
    ('R010012', 1430, 1433, XA, XA, CT, None, 'Son of Dawit I; March 1430 – June 1433', '达维特一世之子；1430年3月—1433年6月'),
    ('R010013', 1433, 1433, XA, XA, PB, None, 'Son of Takla Maryam; June – November 1433', '塔克拉·玛利亚姆之子；1433年6月—11月'),
    ('R010014', 1433, 1434, XA, XA, PB, None, 'Son of Takla Maryam; November 1433 – June 1434', '塔克拉·玛利亚姆之子；1433年11月—1434年6月'),
    ('R010015', 1434, 1468, XA, XA, CT, None, 'Son of Dawit I; 19/20 June 1434 – 26 August 1468', '达维特一世之子；1434年6月19/20日—1468年8月26日'),
    ('R010016', 1468, 1478, XA, XA, CT, None, 'Son of Zara Yaqob; died 8 November 1478', '扎拉·雅各布之子；1478年11月8日卒'),
    ('R010017', 1478, 1494, YR, XA, CT, None, 'Son of Baeda Maryam I; killed 7 May 1494', '拜达·玛利亚姆一世之子；1494年5月7日遇害'),
    ('R010018', 1494, 1494, XA, XA, CT, None, 'Son of Eskender, a child; died 26 October 1494', '埃斯肯德尔之子，幼主；1494年10月26日卒'),
    ('R010019', 1494, 1508, YR, XA, CT, None, 'Son of Baeda Maryam I; killed 31 July 1508', '拜达·玛利亚姆一世之子；1508年7月31日阵亡'),
    ('R010020', 1508, 1540, YR, XA, CT, None, 'Lebna Dengel, son of Na\'od; Empress Eleni regent in his minority; a fugitive in the Adal conquest; died 2 September 1540', '莱布纳·登格尔，纳奥德之子；幼年由太后埃莱尼摄政；阿达尔征服时流亡；1540年9月2日卒'),
    ('R010021', 1540, 1559, XA, XA, CT, None, 'Son of Dawit II; killed at Fatagar, 23 March 1559', '达维特二世之子；1559年3月23日战死于法塔加尔'),
    ('R010022', 1559, 1563, YR, XA, CT, None, 'Son of Dawit II; died 1 February 1563', '达维特二世之子；1563年2月1日卒'),
    ('R010023', 1563, 1597, YR, XA, CT, None, 'Son of Menas; died 4 October 1597', '米纳斯之子；1597年10月4日卒'),
    ('R010024', 1597, 1603, YR, XA, CT, None, 'Son of Sarsa Dengel; first reign, deposed September 1603', '萨尔萨·登格尔之子；第一次在位，1603年9月被废'),
    ('R010025', 1603, 1604, XA, XA, CT, None, 'Nephew of Sarsa Dengel; killed 24 October 1604', '萨尔萨·登格尔之侄；1604年10月24日遇害'),
    ('R010026', 1604, 1606, YR, XA, CT, None, 'Second reign; killed fighting Susenyos, 10 March 1606 (WS: 1607)', '第二次在位；1606年3月10日与苏塞尼奥斯交战阵亡（WS：1607年）'),
    ('R010027', 1606, 1632, YR, XA, CT, None, 'Grandson of Dawit II; Catholic from 1622; abdicated 1632 and died 17 September 1632 (WS: from 1607)', '达维特二世之孙；1622年起奉天主教；1632年退位，同年9月17日卒（WS：1607年起）'),
    ('R010028', 1632, 1667, YR, XA, CT, None, 'Son of Susenyos I; founder of Gondar; died 18 October 1667', '苏塞尼奥斯一世之子；贡德尔之建立者；1667年10月18日卒'),
    ('R010029', 1667, 1682, XA, XA, CT, None, 'Son of Fasilides; died 19 July 1682', '法西利德斯之子；1682年7月19日卒'),
    ('R010030', 1682, 1706, XA, XA, CT, None, 'Son of Yohannes I, "the Great"; deposed in favour of his son (27 March 1706) and murdered 13 October 1706', '约翰内斯一世之子，“大帝”；为其子所废（1706年3月27日），1706年10月13日遇害'),
    ('R010031', 1685, 1685, YR, YR, PB, RC, 'Claimed to be a grandson of Susenyos I; in opposition to Iyasu I', '自称苏塞尼奥斯一世之孙；与伊亚苏一世对立'),
    ('R010032', 1706, 1708, XA, XA, CT, None, 'Son of Iyasu I; murdered 30 June 1708', '伊亚苏一世之子；1708年6月30日遇害'),
    ('R010033', 1708, 1711, XA, XA, CT, None, 'Son of Yohannes I; died 14 October 1711', '约翰内斯一世之子；1711年10月14日卒'),
    ('R010034', 1709, 1710, YR, XA, PB, RC, 'Non-dynastic; in opposition to Tewoflos (enwiki, WS)', '非王朝成员；与特沃夫洛斯对立（英文维基、WS）'),
    ('R010035', 1711, 1716, XA, XA, CT, None, 'Raised by the nobles (Yostos, a grandson of Iyasu I through his mother); poisoned, deposed 19 February 1716', '由贵族拥立（约斯托斯，母系为伊亚苏一世之孙）；中毒，1716年2月19日被废'),
    ('R010036', 1716, 1721, XA, XA, CT, None, 'Son of Iyasu I; died 18 May 1721', '伊亚苏一世之子；1721年5月18日卒'),
    ('R010037', 1721, 1730, XA, XA, CT, None, 'Son of Iyasu I; restored central authority; died 19 September 1730', '伊亚苏一世之子；恢复中央权威；1730年9月19日卒'),
    ('R010038', 1730, 1755, XA, XA, CT, None, 'Son of Bakaffa; under his mother Mentewab\'s co-rule (separate row); died 27 June 1755', '巴卡法之子；其母门特瓦布共治（另行）；1755年6月27日卒'),
    ('R010039', 1736, 1737, YR, YR, PB, RC, 'In opposition to Iyasu II', '与伊亚苏二世对立'),
    ('R010040', 1755, 1769, XA, XA, CT, None, 'Son of Iyasu II; deposed by Ras Mikael Sehul (7 May 1769) and strangled', '伊亚苏二世之子；为拉斯米凯尔·塞胡勒所废（1769年5月7日）并被绞杀'),
    ('R010041', 1769, 1769, XA, XA, CT, None, 'Son of Iyasu I, raised by Mikael Sehul and murdered (18 October 1769)', '伊亚苏一世之子，为米凯尔·塞胡勒所立又遭杀害（1769年10月18日）'),
    ('R010042', 1769, 1770, XA, XA, CT, None, 'Son of Yohannes II; first reign, to August 1770 (WS: June)', '约翰内斯二世之子；第一次在位，至1770年8月（WS：6月）'),
    ('R010043', 1770, 1770, XA, XA, PB, None, 'Set up at Gondar by Mikael Sehul\'s rivals, August – December 1770', '米凯尔·塞胡勒之对手于贡德尔所立，1770年8月—12月'),
    ('R010044', 1770, 1777, XA, XA, CT, None, 'Second reign, from December 1770 to 13 April 1777', '第二次在位，1770年12月至1777年4月13日'),
    ('R010045', 1777, 1779, XA, XA, CT, None, 'Son of Abeto Adigo; 13 April 1777 – 20 July 1779', '阿贝托阿迪戈之子；1777年4月13日—1779年7月20日'),
    ('R010046', 1779, 1784, XA, XA, CT, None, 'Son of Yohannes II; first reign, deposed by Ali I and Haile Yosadiq at Afara Wanat (8 February 1784); "the last emperor to exercise authority on his own" (Rubenson)', '约翰内斯二世之子；第一次在位，于阿法拉瓦纳特为阿里一世与海尔·约萨迪克所废（1784年2月8日）；“最后一位自行行使权威之皇帝”（鲁本森）'),
    ('R010047', 1784, 1788, XA, XA, CT, None, 'Grandson of Iyasu II; "a full puppet" of Ali I (16 February 1784 – 24 April 1788)', '伊亚苏二世之孙；阿里一世之“完全傀儡”（1784年2月16日—1788年4月24日）'),
    ('R010048', 1787, 1788, YR, YR, PB, RC, 'Non-dynastic; in opposition to Iyasu III', '非王朝成员；与伊亚苏三世对立'),
    ('R010049', 1787, 1788, YR, YR, PB, RC, 'Non-dynastic; proclaimed by Haile Yosadiq, captured at Madab (1788)', '非王朝成员；海尔·约萨迪克所立，于马达布被俘（1788年）'),
    ('R010050', 1788, 1789, XA, YR, PB, RC, 'Non-dynastic; in opposition from February 1788', '非王朝成员；1788年2月起与之对立'),
    ('R010051', 1788, 1789, XA, XA, CT, None, 'Second reign (24 April 1788 – 26 July 1789), restored by Ali I', '第二次在位（1788年4月24日—1789年7月26日），阿里一世复立之'),
    ('R010052', 1789, 1794, XA, XA, CT, None, 'Son of Iyasu III; Aligaz\'s emperor (26 July 1789 – January 1794)', '伊亚苏三世之子；阿里加兹所立之帝（1789年7月26日—1794年1月）'),
    ('R010053', 1794, 1795, XA, XA, CT, None, 'Third reign (January 1794 – 15 April 1795)', '第三次在位（1794年1月—1795年4月15日）'),
    ('R010054', 1795, 1795, XA, XA, PB, None, 'Possibly a son of Salomon II; 15 April – December 1795', '或为所罗门二世之子；1795年4月15日—12月'),
    ('R010055', 1795, 1796, XA, XA, CT, None, 'Fourth reign (December 1795 – 20 May 1796)', '第四次在位（1795年12月—1796年5月20日）'),
    ('R010056', 1796, 1797, XA, XA, CT, None, 'Son of Tekle Haymanot II; first reign (20 May 1796 – 15 July 1797)', '特克莱·海马诺特二世之子；第一次在位（1796年5月20日—1797年7月15日）'),
    ('R010057', 1797, 1798, XA, XA, CT, None, 'Grandson of Fasilides\'s line; 18 August 1797 – 4 January 1798', '法西利德斯系之后裔；1797年8月18日—1798年1月4日'),
    ('R010058', 1798, 1799, XA, XA, CT, None, 'Fifth reign (4 January 1798 – 20 May 1799)', '第五次在位（1798年1月4日—1799年5月20日）'),
    ('R010059', 1799, 1799, XA, XA, PB, None, 'Second reign (20 May – 15 July 1799)', '第二次在位（1799年5月20日—7月15日）'),
    ('R010060', 1799, 1800, XA, XA, CT, None, 'Son of Arqedewos (non-dynastic in enwiki); first reign, 25 July 1799 – 24 March 1800', '阿尔凯德沃斯之子（英文维基作非王朝成员）；第一次在位，1799年7月25日—1800年3月24日'),
    ('R010061', 1800, 1800, XA, XA, PB, None, 'Sixth reign (24 March – June 1800)', '第六次在位（1800年3月24日—6月）'),
    ('R010062', 1800, 1801, XA, XA, CT, None, 'Second reign (June 1800 – June 1801)', '第二次在位（1800年6月—1801年6月）'),
    ('R010063', 1801, 1818, XA, XA, CT, None, 'Son of Hezqeyas; died 12 June 1818', '赫兹凯亚斯之子；1818年6月12日卒'),
    ('R010064', 1818, 1821, XA, XA, CT, None, 'Son of Hezqeyas; died 3 June 1821', '赫兹凯亚斯之子；1821年6月3日卒'),
    ('R010065', 1821, 1826, XA, XA, CT, None, 'Possibly a son of Iyasu II; first reign, displaced by Haile Maryam of Semien\'s emperor (April 1826; Baeda Maryam III, days, not entered)', '或为伊亚苏二世之子；第一次在位，为瑟门之海尔·马里亚姆所立之帝所代（1826年4月；拜达·玛利亚姆三世，数日，不入表）'),
    ('R010066', 1826, 1830, XA, XA, CT, None, 'Second reign, restored by Ras Yimam; deposed by Ras Dori (18 June 1830)', '第二次在位，拉斯伊玛姆复立之；为拉斯多里所废（1830年6月18日）'),
    ('R010067', 1830, 1832, XA, XA, CT, None, 'Son of Salomon III; 18 June 1830 – 18 March 1832', '所罗门三世之子；1830年6月18日—1832年3月18日'),
    ('R010068', 1832, 1832, XA, XA, PB, None, 'Allegedly of Fasilides\'s line; two brief reigns in 1832 (to 8 June 1832)', '据称为法西利德斯系后裔；1832年两度短暂在位（至1832年6月8日）'),
    ('R010069', 1832, 1832, YR, YR, PB, None, 'Brother of Gebre Krestos; first, brief reign in 1832', '格布雷·克雷斯托斯之弟；1832年第一次短暂在位'),
    ('R010070', 1832, 1832, YR, YR, PB, RC, 'Non-dynastic; in rebellion (WS)', '非王朝成员；叛立（WS）'),
    ('R010071', 1832, 1840, XA, XA, CT, None, 'Second reign (October 1832 – 29 August 1840), Ras Ali II\'s emperor', '第二次在位（1832年10月—1840年8月29日），拉斯阿里二世所立之帝'),
    ('R010072', 1840, 1841, XA, XA, CT, None, 'Son of Tekle Giyorgis I; first reign (30 August 1840 – October 1841)', '特克莱·基约尔吉斯一世之子；第一次在位（1840年8月30日—1841年10月）'),
    ('R010073', 1841, 1845, XA, YR, CT, None, 'Third reign (October 1841 – 1845)', '第三次在位（1841年10月—1845年）'),
    ('R010074', 1845, 1845, YR, YR, PB, None, 'Second reign (1845)', '第二次在位（1845年）'),
    ('R010075', 1845, 1850, YR, YR, CT, None, 'Fourth reign (1845–1850)', '第四次在位（1845—1850年）'),
    ('R010076', 1850, 1851, YR, YR, PB, None, 'Third reign (1850–1851)', '第三次在位（1850—1851年）'),
    ('R010077', 1851, 1855, YR, XA, CT, None, 'Fifth reign, to 11 February 1855', '第五次在位，至1855年2月11日'),
    ('R010078', 1855, 1868, XA, XA, CT, None, 'Kassa Hailu of Qwara; crowned at Derasge 11 February 1855 (WS: 9 February); killed himself at Magdala, 13 April 1868', '夸拉之卡萨·海卢；1855年2月11日于德拉斯格加冕（WS：2月9日）；1868年4月13日于马格达拉自尽'),
    ('R010079', 1868, 1871, XA, XA, CT, None, 'Wagshum Gobeze, son of Wagshum Gebre Medhin; defeated by Kassa Mercha (11 July 1871)', '瓦格舒姆戈贝泽，瓦格舒姆格布雷·梅德欣之子；为卡萨·默尔查所败（1871年7月11日）'),
    ('R010080', 1871, 1889, XA, XA, CT, None, 'Kassa Mercha of Tigray; crowned 21 January 1872 (WS: from September 1871); killed at Metemma (10 March 1889)', '提格雷之卡萨·默尔查；1872年1月21日加冕（WS：1871年9月起）；1889年3月10日战死于梅特马'),
    ('R010081', 1889, 1913, XA, XA, CT, None, 'King of Shewa (P02344); emperor from Yohannes IV\'s death; incapacitated by strokes from 1908, with Empress Taytu and then a regency acting; died 12 December 1913', '舍瓦国王（P02344）；约翰内斯四世卒后为帝；1908年起中风失能，先后由皇后泰图与摄政代行；1913年12月12日卒'),
    ('R010082', 1913, 1916, XA, XA, CT, None, 'Iyasu V, grandson of Menelik II; never crowned; deposed 27 September 1916', '伊亚苏五世，梅内利克二世之外孙；未加冕；1916年9月27日被废'),
    ('R010083', 1916, 1930, XA, XA, CT, None, 'Daughter of Menelik II; empress regnant with Ras Tafari as regent and heir (separate row); died 2 April 1930', '梅内利克二世之女；在位女皇，拉斯塔法里为摄政兼储君（另行）；1930年4月2日卒'),
    ('R010084', 1930, 1936, XA, XA, CT, None, 'Ras Tafari Makonnen; crowned 2 November 1930; left for exile 2 May 1936 (Addis Ababa fell 5 May)', '拉斯塔法里·马康南；1930年11月2日加冕；1936年5月2日出亡（亚的斯亚贝巴5月5日陷落）'),
    ('R023778', 1941, 1974, XA, XA, CT, None, 'Restored (5 May 1941); deposed by the Derg 12 September 1974', '复位（1941年5月5日）；1974年9月12日为德尔格所废')]
for rid, s, e, sp, ep, cert, role, en, zh in EMP:
    title = EMF if rid == 'R010083' else EM
    chk(ETH, rid, s, e, cert, en + ' (enwiki list; WorldStatesmen)', zh + '（英文维基列表；WorldStatesmen）', title, sp=sp, ep=ep, role=role or 'monarch')

# effective rulers and regents (R2 note v1.10; R3 a)
ER, ENDR = 'effective_ruler', 'title.enderase'
add(ETH, 'Mentewab', '门特瓦布', 1730, 1769, CT, 'Widow of Bakaffa; crowned co-ruler (1730) and regent for her son Iyasu II and her grandson Iyoas I, until Iyoas\'s murder (enwiki; WS: dowager empress-regent 1730–1769)',
    '巴卡法之遗孀；加冕为共治者（1730年），为其子伊亚苏二世及其孙伊约阿斯一世摄政，至伊约阿斯遇害（英文维基；WS：太后摄政1730—1769年）', 'title.empress_regent', sp=XA, ep=XA, role='regent')
add(ETH, 'Mikael Sehul', '米凯尔·塞胡勒', 1768, 1771, CT, 'Ras of Tigray; Ras Bitwoded and Enderase (22 January 1768); murdered Iyoas I and Yohannes II and made Tekle Haymanot II emperor; surrendered after Sarbakusa (4 June 1771) (D1 a)',
    '提格雷之拉斯；拉斯比特沃德与恩德拉塞（1768年1月22日）；杀伊约阿斯一世与约翰内斯二世，立特克莱·海马诺特二世；萨尔巴库萨之败后投降（1771年6月4日）（D1 a）', ENDR, sp=XA, ep=XA, role=ER)
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Ali I of Yejju', '叶朱之阿里一世', 1784, 1788, XA, XA, CT, 'Ras of Begemder; deposed Tekle Giyorgis I at Afara Wanat (1784), Ras Bitwoded (1786), founder of the Wara Sheh regency; died 18 June 1788',
         '贝格姆德尔之拉斯；于阿法拉瓦纳特废特克莱·基约尔吉斯一世（1784年），拉斯比特沃德（1786年），瓦拉谢赫摄政之开创者；1788年6月18日卒'),
        ('Aligaz', '阿里加兹', 1788, 1803, YR, YR, PB, 'Brother of Ali I; Ras and Enderase; his authority contested (Hezqeyas\'s and Tekle Giyorgis\'s rivalries; Ras Wolde Selassie of Tigray regent 1797–1800); died 1803',
         '阿里一世之弟；拉斯兼恩德拉塞；其权威屡受挑战（赫兹凯亚斯与特克莱·基约尔吉斯之争；提格雷之拉斯沃尔德·塞拉西1797—1800年为摄政）；1803年卒'),
        ('Gugsa of Yejju', '叶朱之古格萨', 1803, 1825, YR, XA, CT, 'Nephew of Aligaz; Ras of Begemder from c. 1798 and Enderase; the peak of the Yejju regency (Bahru Zewde, Henze); fought Wolde Selassie over Egwale Seyon; died 23 May 1825',
         '阿里加兹之甥；约1798年起为贝格姆德尔之拉斯兼恩德拉塞；叶朱摄政之鼎盛（巴赫鲁·泽乌德、亨策）；与沃尔德·塞拉西争夺埃格瓦莱·锡永；1825年5月23日卒'),
        ('Yimam of Yejju', '叶朱之伊玛姆', 1825, 1828, XA, YR, CT, 'Son of Gugsa; Ras and Enderase; restored Gigar (1825); died by violence at Debre Tabor 1828',
         '古格萨之子；拉斯兼恩德拉塞；复立吉加尔（1825年）；1828年于德布雷塔博尔死于暴力'),
        ('Marye of Yejju', '叶朱之马里耶', 1828, 1831, YR, XA, CT, 'Brother of Yimam; Ras and Enderase at Debre Tabor; killed at Debre Abbay (14 February 1831)',
         '伊玛姆之弟；德布雷塔博尔之拉斯兼恩德拉塞；1831年2月14日战死于德布雷阿拜'),
        ('Dori of Yejju', '叶朱之多里', 1831, 1831, XA, XA, PB, 'Brother of Marye; Ras and Enderase from February 1831; deposed Gigar for Iyasu IV; died at the end of May 1831',
         '马里耶之弟；1831年2月起为拉斯兼恩德拉塞；废吉加尔而立伊亚苏四世；1831年5月底卒'),
        ('Ali II of Yejju', '叶朱之阿里二世', 1831, 1853, XA, XA, CT, 'Son of Alula; chosen Ras and regent by the Yejju nobles at Debre Tabor aged 12 (July 1831), his mother Menen controlling the council of regents; defeated at Ayshal (29 June 1853)',
         '阿卢拉之子；12岁时为德布雷塔博尔之叶朱贵族推为拉斯兼摄政（1831年7月），其母梅嫩掌控摄政会议；1853年6月29日于艾沙尔战败'),
        ('Kassa Hailu', '卡萨·海卢', 1853, 1855, XA, XA, PB, 'Dejazmach of Qwara; de facto ruler after Ayshal (1853), proclaimed negus, crowned as Tewodros II after Derasge (1855); WS lists Ali Alula (1851–1853) and Wube (1853–1855) as usurpers',
         '夸拉之德贾兹马奇；艾沙尔之后为实际统治者（1853年），称内古斯，德拉斯格之后加冕为特沃德罗斯二世（1855年）；WS以阿里·阿卢拉（1851—1853年）与乌贝（1853—1855年）为篡位者')]:
    add(ETH, en, zh, s, e, cert, nen + ' (enwiki; WorldStatesmen; Bahru Zewde)', nzh + '（英文维基；WorldStatesmen；巴赫鲁·泽乌德）',
        'title.dejazmach' if en == 'Kassa Hailu' else ENDR, sp=sp, ep=ep, role=ER)
add(ETH, 'Tafari Makonnen', '塔法里·马康南', 1916, 1930, CT, 'Ras Tafari, son of Ras Makonnen; regent plenipotentiary and heir beside Empress Zewditu (27 September 1916 – 2 April 1930), crowned negus 7 October 1928; emperor as Haile Selassie (separate rows) (enwiki; WorldStatesmen)',
    '拉斯塔法里，拉斯马康南之子；女皇泽维图在位时之全权摄政兼储君（1916年9月27日—1930年4月2日），1928年10月7日加冕内古斯；后为皇帝海尔·塞拉西（另行）（英文维基；WorldStatesmen）', ENDR, sp=XA, ep=XA, role=ER)

# --- Shewa: enwiki "List of rulers of Shewa" against WorldStatesmen
MZ, NG = 'title.meridazmach', 'title.negus'
for en, zh, s, e, sp, ep, cert, ti, nen, nzh in [
        ('Nagasi Krestos', '纳加西·克雷斯托斯', 1682, 1703, CA, CA, PB, 'title.abeto', 'Of Agancha in Menz, of Solomonic descent in the Shewan account; united Menz, took Ifat, died of smallpox at Gondar paying homage to Iyasu I (WS: 1682–1703)',
         '门兹阿甘查人，舍瓦王家所述为所罗门后裔；统一门兹，取伊法特，朝觐伊亚苏一世时死于贡德尔天花（WS：1682—1703年）'),
        ('Sebestyanos', '塞巴斯蒂亚诺斯', 1703, 1719, CA, XA, PB, MZ, 'Son of Nagasi Krestos; took the title Merid Azmach unilaterally (enwiki c. 1703–1718; WS to 6 March 1719)',
         '纳加西·克雷斯托斯之子；自称梅里德·阿兹马奇（英文维基约1703—1718年；WS至1719年3月6日）'),
        ('Abuye', '阿布耶', 1719, 1744, XA, XA, PB, MZ, 'Kidane Kale (Qedami Qal in WS), son of Sebestyanos (enwiki c. 1718–1744; WS 6 March 1719 – 23 February 1744)',
         '基达内·卡莱（WS作凯达米·卡勒），塞巴斯蒂亚诺斯之子（英文维基约1718—1744年；WS 1719年3月6日—1744年2月23日）'),
        ('Amha Iyasus', '阿姆哈·伊亚苏斯', 1744, 1775, XA, XA, CT, MZ, 'Son of Abuye; Doqaqit and Ankober; met by Bruce at Gondar (1771) and led 1,000 horsemen at Sarbakusa; died 6 February 1775 (WS)',
         '阿布耶之子；多卡奇特与安科贝尔；1771年于贡德尔为布鲁斯所见，率千骑参与萨尔巴库萨之战；1775年2月6日卒（WS）'),
        ('Asfa Wossen', '阿斯法·沃森', 1775, 1807, XA, XA, CT, MZ, 'Son of Amha Iyasus (Tewodros in WS); paid tribute to Tekle Giyorgis I (1784); died 30 July 1807 (WS; enwiki c. 1775–1808)',
         '阿姆哈·伊亚苏斯之子（WS作特沃德罗斯）；向特克莱·基约尔吉斯一世纳贡（1784年）；1807年7月30日卒（WS；英文维基约1775—1808年）'),
        ('Wossen Seged', '沃森·塞格德', 1807, 1813, XA, XA, CT, 'title.ras', 'Son of Asfa Wossen (Welde Giyorgis in WS); the first to style himself Ras; named by Salt (1809–1810); murdered June 1813',
         '阿斯法·沃森之子（WS作韦尔德·基约尔吉斯）；首位自称拉斯者；萨尔特载之（1809—1810年）；1813年6月遇刺'),
        ('Sahle Selassie', '萨赫勒·塞拉西', 1813, 1839, XA, YR, CT, MZ, 'Son of Wossen Seged; proclaimed Ras and Merid Azmach (12 June 1813, enwiki; 7 June, WS); king from 1839 (next row)',
         '沃森·塞格德之子；称拉斯兼梅里德·阿兹马奇（1813年6月12日，英文维基；6月7日，WS）；1839年起为王（次行）'),
        ('Sahle Selassie', '萨赫勒·塞拉西', 1839, 1847, YR, XA, CT, NG, 'Negus of Shewa, Ifat, the Oromo and the Gurage from 1839 (WS), "without the authority of the Emperor"; died 22 October 1847 (WS: 12 October)',
         '自1839年起为舍瓦、伊法特、奥罗莫与古拉格之内古斯（WS），“未经皇帝授权”；1847年10月22日卒（WS：10月12日）'),
        ('Haile Melekot', '海尔·梅勒科特', 1847, 1855, XA, XA, CT, NG, 'Son of Sahle Selassie; wrote to Queen Victoria (1849); died 9 November 1855 as Tewodros II invaded',
         '萨赫勒·塞拉西之子；致书维多利亚女王（1849年）；特沃德罗斯二世入侵时于1855年11月9日卒'),
        ('Menelik', '梅内利克', 1855, 1856, XA, YR, PB, NG, 'Sahle Mariam, son of Haile Melekot, proclaimed as a boy (9 November 1855); taken by Tewodros II (1856)',
         '萨赫勒·马里亚姆，海尔·梅勒科特之子，幼年即位（1855年11月9日）；为特沃德罗斯二世所携（1856年）'),
        ('Menelik', '梅内利克', 1865, 1889, XA, XA, CT, NG, 'Second reign: escaped from Magdala and proclaimed at Ankober (August 1865); submitted to Yohannes IV at Liche (1878); emperor as Menelik II from 10 March 1889',
         '第二次在位：自马格达拉逃归，于安科贝尔称王（1865年8月）；于利切臣服约翰内斯四世（1878年）；1889年3月10日起为皇帝梅内利克二世')]:
    add(SHK, en, zh, s, e, cert, nen + ' (enwiki; WorldStatesmen)', nzh + '（英文维基；WorldStatesmen）', ti, sp=sp, ep=ep)

# --- Semien: enwiki "Semien Province", "Haile Maryam Gebre", "Wube Haile Maryam" (Pearce; Encyclopaedia Aethiopica); no independent list (≤ probable)
for en, zh, s, e, sp, ep, ti, nen, nzh in [
        ('Gebre', '格布雷', 1771, 1815, CA, YR, 'title.ras', 'Ras Gebre, son of Dejazmach Tasfa; ruled Semien, Tsegede, Welkait and Wogera for over four decades from Amba Hay; fought Gugsa (1812) and Wolde Selassie (1813) (Pearce)',
         '拉斯格布雷，德贾兹马奇塔斯法之子；据安巴海治瑟门、采格德、韦尔凯特与沃格拉四十余年；与古格萨（1812年）及沃尔德·塞拉西（1813年）交战（皮尔斯）'),
        ('Haile Maryam', '海尔·马里亚姆', 1815, 1826, YR, YR, 'title.dejazmach', 'Son of Gebre; raided Tigray (1817), set up Baeda Maryam III at Gondar (1826), died of wounds after Waldeba',
         '格布雷之子；袭提格雷（1817年），于贡德尔立拜达·马里亚姆三世（1826年），瓦尔德巴之战后伤重而卒'),
        ('Wube', '乌贝', 1826, 1855, YR, XA, 'title.dejazmach', 'Son of Haile Maryam, chosen by the Semien officers; driven out by Sabagadis (1830–1831); conquered Tigray (1831–1835) and the Mereb Melash; defeated and captured at Derasge (9 February 1855)',
         '海尔·马里亚姆之子，瑟门军官所立；为萨巴加迪斯所逐（1830—1831年）；征服提格雷（1831—1835年）与梅雷布河以北；1855年2月9日于德拉斯格战败被俘')]:
    add(SEM, en, zh, s, e, PB, nen + ' (enwiki)', nzh + '（英文维基）', ti, sp=sp, ep=ep)

# ------------------------------------------------------------------ 6. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
GA, GD = 'gov.mon.absolute', 'gov.mon.dual'
A(ETH, 'government_type', GA, '', 1270, 1784, 'Solomonic emperors (negusa nagast) over provincial governors and tributary kings, a roving court to 1636; regents (Mentewab) and kingmakers (Mikael Sehul) after 1730', '所罗门诸帝（万王之王）统辖行省长官与纳贡诸王，1636年前为巡行朝廷；1730年后有摄政（门特瓦布）与拥立者（米凯尔·塞胡勒）', cert=CT)
A(ETH, 'government_type', GD, '', 1784, 1855, 'Puppet emperors at Gondar beside the Yejju regents (Enderase) of Debre Tabor (R3 a, D1 a)', '贡德尔之傀儡皇帝与德布雷塔博尔之叶朱摄政（恩德拉塞）并存（R3 a，D1 a）', cert=CT)
A(ETH, 'government_type', GA, '', 1855, 1916, 'Emperors ruling in person: Tewodros II\'s centralisation, Yohannes IV over the vassal kings of Shewa and Gojjam, Menelik II\'s ministries (1907)', '亲政之帝：特沃德罗斯二世之集权，约翰内斯四世统辖舍瓦与戈贾姆之藩王，梅内利克二世之部会（1907年）', cert=CT)
A(ETH, 'government_type', GD, '', 1916, 1930, 'Empress Zewditu beside Ras Tafari as regent plenipotentiary and heir', '女皇泽维图与全权摄政兼储君拉斯塔法里并存', cert=CT)
A(ETH, 'government_type', GA, '', 1930, 1936, 'Haile Selassie under the constitution of 1931, which vested all power in the emperor (D2 a)', '1931年宪法下之海尔·塞拉西，宪法以全部权力归皇帝（D2 a）', cert=CT)
A(ETH, 'government_type', GA, '', 1941, 1974, 'Haile Selassie with prime ministers he appointed and dismissed (from 1942); the revised constitution of 1955 kept the emperor\'s powers (D2 a)', '海尔·塞拉西与其任免之首相（1942年起）；1955年修订宪法仍保皇权（D2 a）', cert=CT)
A(ETH, 'language', 'lang.amharic', 'official', 1270, 1936, 'Amharic, the "language of the king" at court and in government', '阿姆哈拉语，宫廷与政府之“王之语”', cert=CT)
A(ETH, 'language', 'lang.amharic', 'official', 1941, 1974, 'Amharic, official under the constitutions of 1955', '阿姆哈拉语，1955年宪法定为官方语言', cert=CT)
A(ETH, 'language', 'lang.geez', 'liturgical', 1270, 1936, 'Ge\'ez of the church, the chronicles and the land grants', '教会、编年史与土地赐予之吉兹语', cert=CT)
A(ETH, 'language', 'lang.geez', 'liturgical', 1941, 1974, 'Ge\'ez of the church', '教会之吉兹语', cert=CT)
A(ETH, 'religion', 'rel.oriental_orthodoxy', 'official', 1270, 1622, 'The Orthodox Tewahedo church under a metropolitan from Alexandria', '东正台瓦西多教会，都主教来自亚历山大', cert=CT)
A(ETH, 'religion', 'rel.catholicism', 'official', 1622, 1632, 'Susenyos\'s conversion (1622) and the Catholic establishment under Patriarch Mendes (1626), revoked on his abdication', '苏塞尼奥斯改宗（1622年）与门德斯宗主教下之天主教建制（1626年），其退位时废止', cert=CT)
A(ETH, 'religion', 'rel.oriental_orthodoxy', 'official', 1632, 1936, 'Orthodoxy restored by Fasilides', '法西利德斯恢复正教', cert=CT)
A(ETH, 'religion', 'rel.oriental_orthodoxy', 'official', 1941, 1974, 'The Ethiopian Orthodox church, autocephalous from 1959', '埃塞俄比亚正教会，1959年起自主', cert=CT)
A(ETH, 'ethnic_group', 'eth.amhara', 'ruling', 1270, 1871, 'The Solomonic house and the Amhara nobility', '所罗门王室与阿姆哈拉贵族')
A(ETH, 'ethnic_group', 'eth.oromo', 'ruling', 1784, 1855, 'The Wara Sheh regents of Yejju, of Oromo and Muslim background (enwiki "Yejju")', '叶朱之瓦拉谢赫摄政，奥罗莫与穆斯林出身（英文维基《叶朱》）', cert=DP)
A(ETH, 'ethnic_group', 'eth.tigrinya', 'ruling', 1871, 1889, 'Yohannes IV and the Tigrayan nobility', '约翰内斯四世与提格雷贵族', cert=CT)
A(ETH, 'ethnic_group', 'eth.amhara', 'ruling', 1889, 1936, 'The Shewan Amhara house of Menelik II', '梅内利克二世之舍瓦阿姆哈拉王室', cert=CT)
A(ETH, 'ethnic_group', 'eth.amhara', 'ruling', 1941, 1974, 'The Shewan Amhara house of Haile Selassie', '海尔·塞拉西之舍瓦阿姆哈拉王室', cert=CT)
A(ETH, 'capital', 'place.tegulet', 'seat', 1270, 1412, 'Tegulet in Shewa (WorldStatesmen); the court moved with the royal camp', '舍瓦之特古莱特（WorldStatesmen）；朝廷随御营迁移', cert=DP, ep=CA)
A(ETH, 'capital', 'place.debre_berhan', 'seat', 1456, 1468, 'Zara Yaqob\'s residence at Debre Berhan', '扎拉·雅各布驻德布雷伯汉', sp=CA)
A(ETH, 'capital', 'place.gorgora', 'seat', 1607, 1636, 'Susenyos\'s palace at Gorgora, with Danqaz (WS: 1604–1634)', '苏塞尼奥斯之戈尔戈拉宫，兼丹卡兹（WS：1604—1634年）', sp=CA, ep=CA)
A(ETH, 'capital', 'place.gondar', 'seat', 1636, 1784, 'Gondar, founded by Fasilides', '法西利德斯所建之贡德尔', cert=CT)
A(ETH, 'capital', 'place.gondar', 'official', 1784, 1855, 'Gondar, the puppet emperors\' city', '贡德尔，傀儡皇帝之城', cert=CT)
A(ETH, 'capital', 'place.debre_tabor', 'seat', 1784, 1855, 'Debre Tabor, seat of the Yejju regents', '德布雷塔博尔，叶朱摄政之驻地')
A(ETH, 'capital', 'place.magdala', 'seat', 1855, 1868, 'Tewodros II\'s fortress of Magdala, with Debre Tabor (WS: Magdella 1855–1868)', '特沃德罗斯二世之马格达拉要塞，兼德布雷塔博尔（WS：1855—1868年）')
A(ETH, 'capital', 'place.mekelle', 'seat', 1872, 1889, 'Yohannes IV\'s court moved between Debre Tabor and Mekelle (palace 1882–1884; WS: Mekele 1886–1889)', '约翰内斯四世朝廷往来于德布雷塔博尔与默克莱之间（宫殿1882—1884年；WS：1886—1889年）', cert=DP)
A(ETH, 'capital', 'place.addis_ababa', 'seat', 1889, 1936, 'Addis Ababa, founded by Menelik (1886)', '梅内利克所建之亚的斯亚贝巴（1886年）', cert=CT)
A(ETH, 'capital', 'place.addis_ababa', 'seat', 1941, 1974, 'Addis Ababa', '亚的斯亚贝巴', cert=CT)
# Shewa
for s, e in [(1682, 1856), (1865, 1889)]:
    A(SHK, 'government_type', GA, '', s, e, 'Ruling princes (abeto, Merid Azmach, Ras) and from 1839 kings (negus) of one house', '同一家族之统治亲王（阿贝托、梅里德·阿兹马奇、拉斯），1839年起为国王（内古斯）', cert=CT, sp=CA if s == 1682 else XA)
    A(SHK, 'language', 'lang.amharic', 'official', s, e, 'Amharic', '阿姆哈拉语', cert=CT, sp=CA if s == 1682 else XA)
    A(SHK, 'religion', 'rel.oriental_orthodoxy', 'official', s, e, 'Orthodoxy (the Sost Lidet doctrine, Debre Libanos)', '正教（三生说，德布雷利巴诺斯）', cert=CT, sp=CA if s == 1682 else XA)
    A(SHK, 'ethnic_group', 'eth.amhara', 'ruling', s, e, 'The Amhara of Menz', '门兹之阿姆哈拉人', cert=CT, sp=CA if s == 1682 else XA)
A(SHK, 'capital', 'place.debre_berhan', 'seat', 1682, 1745, 'Nagasi Krestos\'s seat at Debre Berhan (Pankhurst, in enwiki), first at Agancha', '纳加西·克雷斯托斯驻德布雷伯汉（潘克赫斯特，见英文维基），初在阿甘查', cert=DP, sp=CA, ep=CA)
A(SHK, 'capital', 'place.ankober', 'seat', 1745, 1856, 'Ankober, founded by Amha Iyasus, with Doqaqit (1745–1805) and Qundi (1808–1813) (WS)', '阿姆哈·伊亚苏斯所建之安科贝尔，兼多卡奇特（1745—1805年）与昆迪（1808—1813年）（WS）', sp=CA)
A(SHK, 'capital', 'place.ankober', 'seat', 1865, 1881, 'Ankober and Liche', '安科贝尔与利切', sp=XA, ep=CA)
A(SHK, 'capital', 'place.entoto', 'seat', 1881, 1886, 'Entoto (WS: Finfine 1880–1886)', '恩托托（WS：菲恩菲内1880—1886年）', sp=CA)
A(SHK, 'capital', 'place.addis_ababa', 'seat', 1886, 1889, 'Addis Ababa, founded below Entoto (1886)', '恩托托山下所建之亚的斯亚贝巴（1886年）', cert=CT)
# Semien
A(SEM, 'government_type', GA, '', 1771, 1855, 'Hereditary lords (Ras, Dejazmach) of one house, chosen in the house and by the Semien army', '同一家族之世袭领主（拉斯、德贾兹马奇），由家族与瑟门军队推立', sp=CA, ep=XA)
A(SEM, 'language', 'lang.amharic', 'official', 1771, 1855, 'Amharic', '阿姆哈拉语', cert=CT, sp=CA, ep=XA)
A(SEM, 'religion', 'rel.oriental_orthodoxy', 'official', 1771, 1855, 'Orthodoxy; Wube also admitted the Lazarist mission (1838)', '正教；乌贝亦接纳遣使会传教团（1838年）', cert=CT, sp=CA, ep=XA)
A(SEM, 'ethnic_group', 'eth.amhara', 'ruling', 1771, 1855, 'An Amhara house of Semien', '瑟门之阿姆哈拉家族', cert=CT, sp=CA, ep=XA)
A(SEM, 'capital', 'place.inchetkab', 'seat', 1771, 1855, 'Inchetkab and the fortress of Amba Hay; Wube also held court in Tigray', '因切特卡卜与安巴海要塞；乌贝亦于提格雷设廷', sp=CA, ep=XA)

# ------------------------------------------------------------------ 7. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ETH, 'alternative', 'Abyssinia', '阿比西尼亚', 1270, 1936, 'The usual European name (enwiki)', '欧洲通称（英文维基）'),
        (ETH, 'official', 'Mangista Ityopp\'ya', '埃塞俄比亚国', 1941, 1974, 'Official name of the state ("Ethiopian Empire") (enwiki)', '国家正式名称（“埃塞俄比亚帝国”）（英文维基）'),
        (SHK, 'alternative', 'Shoa', '绍阿', 1682, 1856, 'The older spelling (WorldStatesmen)', '旧拼法（WorldStatesmen）'),
        (SHK, 'alternative', 'Shoa', '绍阿', 1865, 1889, 'The older spelling (WorldStatesmen)', '旧拼法（WorldStatesmen）'),
        (SEM, 'alternative', 'Simien', '锡门', 1771, 1855, 'A common spelling (enwiki)', '常见拼法（英文维基）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh, asrc=W):
    return (a, ay, 'estimate', asrc, DP, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', asrc, DP, pen, pzh)
def G(a, ay, yrs_, name, p, py, pen, pzh, pm='estimate', psrc=W, pc=DP):
    return (a, ay, 'gis', CLIO, PB, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pm, psrc, pc, pen, pzh)
HL = ('the Ethiopian highlands; no census before 1984 and no published figure for the period', '埃塞俄比亚高原；1984年前无普查，亦无该时期之公开数字')
EE = 'Ethiopian Empire'
MEAS = {
    ETH: [G(209.5, 1280, '1272–1284', EE, 2, 1280, *HL),
          G(391.5, 1350, '1333–1414', EE, 3.5, 1350, *HL),
          G(391.8, 1420, '1415–1501', EE, 3.5, 1420, *HL),
          G(391.8, 1450, '1415–1501', EE, 3.5, 1450, *HL),
          G(391.8, 1510, '1502–1528', EE, 4, 1510, *HL),
          G(125.7, 1535, '1534–1539, the provinces held during the Adal conquest', EE, 1.5, 1535, 'the provinces not occupied by Adal; no figure', '未为阿达尔占领之诸省；无数字'),
          G(523, 1570, '1564–1578', EE, 4, 1570, *HL),
          G(524, 1620, '1579–1635', EE, 4, 1620, *HL),
          G(587.8, 1670, '1636–1768', EE, 4.5, 1670, *HL),
          G(587.8, 1740, '1636–1768', EE, 4.8, 1740, *HL),
          G(239.9, 1775, '1769–1889, without Shewa and the south', EE, 2, 1775, 'the provinces of Gondar and Tigray; no figure', '贡德尔与提格雷诸省；无数字'),
          G(239.9, 1820, '1769–1889; Semien and Shewa are separate polities', EE, 2.2, 1820, 'the provinces of the regents and Tigray; no figure', '诸摄政与提格雷之省份；无数字'),
          E(330, 1860, 'Cliopatria\'s 239.9 for 1769–1889 with Semien, Wollo and Shewa conquered by Tewodros II', '于Cliopatria 1769—1889年之23.99万上加特沃德罗斯二世所征服之瑟门、沃洛与舍瓦', 4, 1860, *HL, asrc=X2(W, EMW, CLIO)),
          G(239.9, 1880, '1769–1889; Shewa a separate polity to 1889', EE, 2.5, 1880, 'Tigray, Begemder, Gojjam and Wollo; no figure', '提格雷、贝格姆德尔、戈贾姆与沃洛；无数字'),
          G(962.2, 1900, '1900–1904', EE, 9, 1900, 'after Menelik\'s conquests; no census', '梅内利克征服之后；无普查'),
          G(1128.3, 1925, '1908–1935', EE, 10, 1925, 'no census; contemporary guesses about 10 million', '无普查；时人估计约千万'),
          G(1128.3, 1933, '1908–1935', EE, 11, 1933, 'no census', '无普查'),
          G(1255.3, 1960, '1960–1991, with Eritrea', 'Ethiopia', 22.6, 1960, 'UN estimate for 1960 (enwiki "Demographics of Ethiopia")', '联合国1960年估计（英文维基《埃塞俄比亚人口》）', pm='published', psrc=W, pc=PB)],
    SHK: [E(15, 1700, 'Menz, Ifat and Debre Berhan', '门兹、伊法特与德布雷伯汉', 0.3, 1700, 'no figure', '无数字', asrc=X2(W, SKW)),
          E(30, 1780, 'Menz, Ifat, Tegulet, Bulga, Morat and the Abichu lands', '门兹、伊法特、特古莱特、布尔加、莫拉特与阿比丘之地', 0.5, 1780, 'no figure', '无数字', asrc=X2(W, SKW)),
          E(50, 1840, 'with the Tulama lands to the Gurage and Arsi borders', '连同图拉马之地至古拉格与阿尔西边界', 1, 1840, 'no reliable figure (the travellers\' estimates vary widely)', '无可靠数字（旅行者之估计相差甚大）', asrc=X2(W, SKW)),
          E(250, 1885, 'with the southern conquests to Kaffa\'s borders and Harar (1887)', '连同南方征服至卡法边界与哈勒尔（1887年）', 3, 1885, 'no figure', '无数字', asrc=X2(W, SKW))],
    SEM: [E(30, 1790, 'Semien, Tsegede, Welkait and Wogera', '瑟门、采格德、韦尔凯特与沃格拉', 0.4, 1790, 'no figure', '无数字', asrc=X2(W, SMW)),
          E(30, 1820, 'the same', '疆土同前', 0.45, 1820, 'no figure', '无数字', asrc=X2(W, SMW)),
          E(90, 1840, 'with Tigray and the Mereb Melash', '连同提格雷与梅雷布河以北', 1.2, 1840, 'no figure', '无数字', asrc=X2(W, SMW))]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = [ETH, SHK, SEM]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')
d.set_crosswalk(ETH, 'Ethiopian Empire', relation='same', wikidata='Q207521', source=CLIO,
                note_en='Snapshots 1272–1935 (209.5 to 1128.3 thousand km²; 239.9 for 1769–1889 without Shewa); the data has 1270–1936 (date_check: start +2, end −1)',
                note_zh='快照1272—1935年（20.95万至112.83万平方公里；1769—1889年不含舍瓦为23.99万）；本数据为1270—1936年（date_check：起始+2，终止−1）')
d.set_crosswalk(ETH, 'Ethiopia', relation='part', wikidata='Q115', source=CLIO,
                note_en='The 1942–1974 snapshots of Cliopatria\'s "Ethiopia" (1942–2024: 1127.4, from 1953 1254.4–1255.3 thousand km² with Eritrea) are the restored empire; the later snapshots are the Derg and its successors (B9)',
                note_zh='Cliopatria“Ethiopia”（1942—2024年）之1942—1974年快照（112.74万，1953年起连同厄立特里亚为125.44万—125.53万平方公里）为复国之帝国；其后快照属德尔格及其后继者（B9）')

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
ev('Conversion of Susenyos', '苏塞尼奥斯改宗', 'evt.conversion', 1622, 1622, [(ETH, 'party', '')],
   'Emperor Susenyos, guided by the Jesuit Pedro Páez, professed Catholicism (1622); Patriarch Afonso Mendes made it the state religion (1626), provoking risings that ended with his abdication (1632).',
   '皇帝苏塞尼奥斯受耶稣会士佩德罗·派斯引导而皈依天主教（1622年）；宗主教阿丰索·门德斯定之为国教（1626年），激起叛乱，终致其退位（1632年）。', SRC[ETH])
ev('Murder of Iyoas I', '伊约阿斯一世遇害', 'evt.assassination', 1769, 1769, [(ETH, 'party', PH_)],
   'Ras Mikael Sehul deposed Emperor Iyoas I (7 May 1769) and had him strangled, the first emperor to lose his throne otherwise than by death or abdication; usually the start of the Zemene Mesafint.',
   '拉斯米凯尔·塞胡勒废皇帝伊约阿斯一世（1769年5月7日）并使人绞杀之，为首位非因死亡或退位而失位之皇帝；通常视为王子时代之始。', SRC[ETH], certainty=CT)
ev('Three battles of Sarbakusa', '萨尔巴库萨三战', 'evt.battle', 1771, 1771, [(ETH, 'party', '')],
   'Fasil of Damot and Wand Bewossen of Begemder defeated Ras Mikael Sehul and Emperor Tekle Haymanot II near Teda (May 1771); Mikael surrendered (4 June 1771), ending his hegemony.',
   '达莫特之法西勒与贝格姆德尔之万德·贝沃森于特达附近败拉斯米凯尔·塞胡勒与皇帝特克莱·海马诺特二世（1771年5月）；米凯尔投降（1771年6月4日），其霸权告终。', SRC[ETH])
ev('Battle of Afara Wanat', '阿法拉瓦纳特之战', 'evt.coup', 1784, 1784, [(ETH, 'party', PH_)],
   'Ali I of Yejju and Ras Haile Yosadiq of Gojjam defeated Emperor Tekle Giyorgis I (8 February 1784) and raised Iyasu III, "a full puppet"; the start of the Yejju regency (D1 a).',
   '叶朱之阿里一世与戈贾姆之拉斯海尔·约萨迪克败皇帝特克莱·基约尔吉斯一世（1784年2月8日），立“完全傀儡”伊亚苏三世；叶朱摄政之始（D1 a）。', SRC[ETH])
ev('Battle of Debre Abbay', '德布雷阿拜之战', 'evt.battle', 1831, 1831, [(ETH, 'party', ''), (SEM, 'party', PH_)],
   'Ras Marye of Yejju and Wube of Semien defeated Sabagadis of Tigray near the Tekeze (14 February 1831); Marye fell and Sabagadis was executed; Wube took Tigray.',
   '叶朱之拉斯马里耶与瑟门之乌贝于特克泽河附近败提格雷之萨巴加迪斯（1831年2月14日）；马里耶阵亡，萨巴加迪斯被处死；乌贝取提格雷。', X2(SRC[SEM], EMW))
ev('Battle of Debre Tabor (1842)', '德布雷塔博尔之战（1842年）', 'evt.battle', 1842, 1842, [(ETH, 'party', ''), (SEM, 'party', '')],
   'Wube of Semien, with imported firearms, nearly defeated Ras Ali II at Debre Tabor (7 February 1842) but was captured drunk in his camp; Ali kept the regency.',
   '瑟门之乌贝凭进口火器于德布雷塔博尔几败拉斯阿里二世（1842年2月7日），然醉卧营中被俘；阿里保住摄政之位。', X2(SRC[SEM], EMW))
ev('Battle of Ayshal', '艾沙尔之战', 'evt.battle', 1853, 1853, [(ETH, 'party', '')],
   'Kassa Hailu defeated Ras Ali II in eastern Gojjam (29 June 1853), ending the Yejju regency; Ali fled to Yejju.',
   '卡萨·海卢于戈贾姆东部败拉斯阿里二世（1853年6月29日），叶朱摄政告终；阿里逃往叶朱。', SRC[ETH], certainty=CT)
ev('Battle of Derasge', '德拉斯格之战', 'evt.battle', 1855, 1855, [(ETH, 'party', PH_), (SEM, 'affected', EN_)],
   'Kassa Hailu defeated and captured Wube of Semien (9 February 1855) and two days later was crowned Tewodros II at the church Wube had built for his own coronation.',
   '卡萨·海卢败俘瑟门之乌贝（1855年2月9日），两日后于乌贝为己加冕所建之教堂加冕为特沃德罗斯二世。', X2(SRC[ETH], SMW), certainty=CT)
ev('Tewodros II\'s conquest of Shewa', '特沃德罗斯二世征服舍瓦', 'evt.invasion', 1855, 1856, [(ETH, 'party', ''), (SHK, 'affected', EN_)],
   'Tewodros II invaded Shewa (October 1855); Negus Haile Melekot died (9 November 1855), and the Shewans surrendered the boy Menelik (1856), who was kept at Magdala while governors ruled Shewa.',
   '特沃德罗斯二世入侵舍瓦（1855年10月）；内古斯海尔·梅勒科特卒（1855年11月9日），舍瓦人献出幼年梅内利克（1856年），留置马格达拉，舍瓦由长官治理。', X2(SRC[SHK], EMW), end_precision=YR)
ev('Menelik\'s return to Shewa', '梅内利克归舍瓦', 'evt.restoration', 1865, 1865, [(SHK, 'party', ST_)],
   'Menelik escaped from Magdala (June 1865), overthrew Tewodros\'s governor Bezabeh and was proclaimed negus of Shewa at Ankober (August 1865).',
   '梅内利克自马格达拉出逃（1865年6月），推翻特沃德罗斯之长官贝扎贝，于安科贝尔称舍瓦内古斯（1865年8月）。', SRC[SHK])
ev('British expedition to Abyssinia', '英国远征阿比西尼亚', 'evt.war', 1867, 1868, [(ETH, 'affected', PH_), (UK, 'party', '')],
   'A British and Indian force under Napier marched from Zula to Magdala to free the consul and missionaries held by Tewodros II; the fortress fell and Tewodros killed himself (13 April 1868).',
   '纳皮尔率英印军自祖拉进军马格达拉，以救特沃德罗斯二世所囚之领事与传教士；要塞陷落，特沃德罗斯自尽（1868年4月13日）。', SRC[ETH], certainty=CT)
ev('Submission of Menelik at Liche', '梅内利克于利切臣服', 'evt.treaty', 1878, 1878, [(ETH, 'party', ''), (SHK, 'party', '')],
   'Menelik submitted to Yohannes IV at Liche (March 1878), was crowned negus of Shewa by him and paid tribute, keeping his army and his southern conquests.',
   '梅内利克于利切臣服约翰内斯四世（1878年3月），受其加冕为舍瓦内古斯并纳贡，保有军队与南方征服。', X2(SRC[SHK], EMW))
ev('Battle of Embabo', '恩巴博之战', 'evt.battle', 1882, 1882, [(SHK, 'party', '')],
   'Menelik\'s Shewans defeated and captured Negus Tekle Haymanot of Gojjam in the Gibe region (6 June 1882), deciding the contest for the south-west.',
   '梅内利克之舍瓦军于吉贝地区败俘戈贾姆之内古斯特克莱·海马诺特（1882年6月6日），决定西南之争。', SRC[SHK])
ev('Battle of Dogali', '多加利之战', 'evt.battle', 1887, 1887, [(ETH, 'party', ''), (ITA, 'party', '')],
   'Ras Alula destroyed an Italian column marching to relieve Saati near Massawa (26 January 1887).',
   '拉斯阿卢拉于马萨瓦附近歼灭驰援萨阿提之意大利纵队（1887年1月26日）。', SRC[ETH], certainty=CT)
ev('Treaty of Wuchale', '乌查莱条约', 'evt.treaty', 1889, 1889, [(ETH, 'party', ''), (ITA, 'party', '')],
   'Menelik II and Italy signed a treaty of friendship (2 May 1889) whose Italian text made Ethiopia a protectorate; Menelik rejected that reading and repudiated the treaty (1893), and Italy\'s claim ended at Adwa (1896).',
   '梅内利克二世与意大利签订友好条约（1889年5月2日），其意大利文本以埃塞俄比亚为保护国；梅内利克拒绝此解释并废约（1893年），意大利之主张终于阿杜瓦（1896年）。', SRC[ETH], certainty=CT)
ev('Battle of Segale', '塞加莱之战', 'evt.battle', 1916, 1916, [(ETH, 'party', PH_)],
   'After the Shewan nobles deposed Lij Iyasu (27 September 1916), their army defeated his father Negus Mikael of Wollo at Segale (27 October 1916).',
   '舍瓦贵族废黜利吉·伊亚苏（1916年9月27日）后，其军于塞加莱败其父沃洛内古斯米凯尔（1916年10月27日）。', SRC[ETH], certainty=CT)
ev('1931 Constitution of Ethiopia', '1931年埃塞俄比亚宪法', 'evt.constitution', 1931, 1931, [(ETH, 'party', '')],
   'Haile Selassie promulgated the first written constitution (16 July 1931), modelled on the Meiji constitution, with an appointed parliament; all power over government, legislature, courts and army stayed with the emperor.',
   '海尔·塞拉西颁布首部成文宪法（1931年7月16日），仿明治宪法，设委任之议会；政府、立法、司法与军队之全权仍归皇帝。', SRC[ETH], certainty=CT)
ev('East African campaign (World War II)', '第二次世界大战东非战役', 'evt.war', 1940, 1941, [(ETH, 'party', ST_), (UK, 'party', ''), (ITA, 'affected', '')],
   'British, Commonwealth, Free French and Ethiopian Patriot forces conquered Italian East Africa; Haile Selassie re-entered Addis Ababa (5 May 1941) and the last Italian garrison surrendered at Gondar (27 November 1941).',
   '英国、英联邦、自由法国与埃塞俄比亚爱国者武装征服意属东非；海尔·塞拉西重返亚的斯亚贝巴（1941年5月5日），意军末支驻军于贡德尔投降（1941年11月27日）。', SRC[ETH], certainty=CT)
ev('Federation of Ethiopia and Eritrea', '埃塞俄比亚与厄立特里亚联邦', 'evt.unification', 1952, 1952, [(ETH, 'party', '')],
   'Under UN resolution 390 (A) Eritrea became an autonomous unit federated with Ethiopia under the Ethiopian crown (15 September 1952); the emperor annexed it as a province in 1962.',
   '依联合国第390(A)号决议，厄立特里亚成为在埃塞俄比亚皇冠下与之组成联邦之自治单位（1952年9月15日）；皇帝于1962年将其并为一省。', SRC[ETH], certainty=CT)
ev('1955 Constitution of Ethiopia', '1955年埃塞俄比亚宪法', 'evt.constitution', 1955, 1955, [(ETH, 'party', '')],
   'The revised constitution (4 November 1955) created an elected Chamber of Deputies but kept the emperor\'s right to appoint and dismiss ministers and to rule by decree: "a legal charter for the consolidation of absolutism" (Bahru Zewde) (D2 a).',
   '修订宪法（1955年11月4日）设民选众议院，但保留皇帝任免大臣与以敕令统治之权：“巩固专制之法律宪章”（巴赫鲁·泽乌德）（D2 a）。', SRC[ETH], certainty=CT)
ev('1960 Ethiopian coup attempt', '1960年埃塞俄比亚政变未遂', 'evt.coup', 1960, 1960, [(ETH, 'party', '')],
   'The Imperial Guard under Mengistu Neway and his brother Germame seized Addis Ababa while the emperor was abroad and proclaimed Crown Prince Asfa Wossen (13–17 December 1960); loyal forces crushed the coup.',
   '帝国卫队在门格斯图·内瓦伊及其弟格尔马梅率领下趁皇帝出国占领亚的斯亚贝巴，拥立皇太子阿斯法·沃森（1960年12月13—17日）；忠于皇帝之部队平定政变。', SRC[ETH], certainty=CT)
ev('Ethiopian Revolution', '埃塞俄比亚革命', 'evt.revolution', 1974, 1974, [(ETH, 'affected', EN_), (DERG, 'party', ST_)],
   'Strikes, mutinies and the Wollo famine brought down the imperial government; the Derg arrested and deposed Haile Selassie (12 September 1974) and abolished the monarchy (21 March 1975).',
   '罢工、兵变与沃洛饥荒致帝国政府垮台；德尔格逮捕并废黜海尔·塞拉西（1974年9月12日），并废除君主制（1975年3月21日）。', SRC[ETH], certainty=CT)
ev('Sahle Selassie\'s royal title', '萨赫勒·塞拉西称王', 'evt.reform', 1839, 1839, [(SHK, 'party', '')],
   'Sahle Selassie proclaimed himself negus of Shewa, Ifat, the Oromo and the Gurage, without the emperor\'s authority (1839, WorldStatesmen).',
   '萨赫勒·塞拉西未经皇帝授权，自称舍瓦、伊法特、奥罗莫与古拉格之内古斯（1839年，WorldStatesmen）。', SRC[SHK], start_precision=YR, end_precision=YR)
ev('Foundation of Addis Ababa', '亚的斯亚贝巴之建立', 'evt.reform', 1886, 1886, [(SHK, 'party', '')],
   'Empress Taytu chose the hot springs of Finfinne below Entoto, where Menelik founded Addis Ababa (1886), the capital of Shewa and from 1889 of the empire.',
   '泰图选定恩托托山下菲恩菲内温泉，梅内利克于此建亚的斯亚贝巴（1886年），为舍瓦之都，1889年起为帝国之都。', SRC[SHK], start_precision=YR, end_precision=YR)
# existing events: links and phase marks
d.link_event('E07083', ETH, 'party', PH_, source=SRC[ETH])         # Ethiopian–Adal War, 1529
d.link_event('E07084', ETH, 'party', PH_, source=SRC[ETH])         # Battle of Wayna Daga, 1543
d.link_event('E05633', ETH, 'party', '', source=SRC[ETH])          # First Italo-Ethiopian War
d.link_event('E05640', ETH, 'affected', EN_, source=SRC[ETH])      # Second Italo-Ethiopian War
d.link_event('E05641', ETH, 'affected', '', source=SRC[ETH])       # Italy in the Second World War

# ------------------------------------------------------------------ 10. records (exclusions.csv): the tests (D5 a, C065)
XS = []
XS.append(d.add_exclusion(name_en='Lords of Tigray in the Zemene Mesafint (c. 1769–1855)', name_zh='王子时代之提格雷领主（约1769—1855年）', start=1769, end=1855,
    start_precision=CA, end_precision=XA, region_id='reg.east_africa', outcome='i5_v1', related_polity_id=ETH, source=X2(W, HSW, EMW, BZ),
    reason_en='Tested under R3 a (S322 C054; S324 D5 a): no house held Tigray by its own succession for about 25 years. "A Tigrayan dynasty in the proper '
              'sense never came into existence" (enwiki): Ras Mikael Sehul\'s line held it from 1771 to about 1788 (his son, grandson and nephew "each '
              'briefly"); Ras Wolde Selassie of Enderta ruled 1788–1816 as one man, invested by the emperors (1790) and himself regent of the empire '
              '1797–1800, and no heir of his held it; civil war followed to 1822; Sabagadis of Agame ruled 1822–1831; from 1831 Tigray was conquered by '
              'Wube and counts to Semien (P02345). The governors were "normally appointed by the court at Gondar or sought its confirmation". Ras Wolde '
              'Selassie\'s years are the alternative (D5 b) (S324)',
    reason_zh='依R3 a检验（S322 C054；S324 D5 a）：无一家族以自身继承据有提格雷约25年。“严格意义之提格雷王朝从未出现”（英文维基）：拉斯米凯尔·塞胡勒一系自1771年据之至约1788年'
              '（其子、孙与侄“各历时短暂”）；恩德尔塔之拉斯沃尔德·塞拉西一人统治1788—1816年，受诸帝册封（1790年），并于1797—1800年为帝国摄政，其后无继嗣据之；随后内战至1822年；'
              '阿加梅之萨巴加迪斯统治1822—1831年；1831年起提格雷为乌贝所征服，计入瑟门（P02345）。其长官“通常由贡德尔朝廷任命或须其确认”。拉斯沃尔德·塞拉西之年代为另一方案'
              '（D5 b）（S324）'))
XS.append(d.add_exclusion(name_en='Medri Bahri under the Bahr Negash (c. 1400–1879)', name_zh='巴赫尔·内加什治下之梅德里巴赫里（约1400—1879年）', start=1400, end=1879,
    start_precision=CA, end_precision=CA, region_id='reg.east_africa', outcome='i5_v1', related_polity_id=ETH, source=X2(W, HSW),
    reason_en='Tested under R3 a (S322 C018; S324 D5 a): a province north of the Mareb whose bahr negash the emperors appointed (Zara Yaqob extended the '
              'office over Hamasen and Seraye; Fasilides appointed Hab Sellus, c. 1663/64), held from the 17th century by the rival Tsazzega and Hazzega '
              'lineages of his house. In the Zemene Mesafint the lords of Tigray installed or confirmed its rulers: Ras Mikael Sehul took Hamasen (1766), '
              'Wolde Selassie was appointed over it (1795), Sabagadis appointed Embet Ellen over Hamasen and Wube confirmed her and was its de facto head '
              '(1839–1855); Tewodros II and Yohannes IV appointed its governors (Hailu Tewolde Medhin, Wolde Mikael Solomon) and Ras Alula (1876); the '
              'core of Italian Eritrea from 1890 (enwiki "Medri Bahri"). Its rulers were chosen by an overlord throughout (V1) (S324)',
    reason_zh='依R3 a检验（S322 C018；S324 D5 a）：梅雷布河以北之省份，其巴赫尔·内加什由诸帝任命（扎拉·雅各布扩其职权至哈马森与塞拉耶；法西利德斯约1663/64年任命哈布·塞卢斯），'
              '17世纪起为其家族之察泽加与哈泽加两支所据。王子时代其统治者由提格雷诸领主所立或确认：拉斯米凯尔·塞胡勒取哈马森（1766年），沃尔德·塞拉西受任其上（1795年），'
              '萨巴加迪斯任命恩贝特·埃伦治哈马森，乌贝确认之并于1839—1855年为其实际首领；特沃德罗斯二世与约翰内斯四世任命其长官（海卢·特沃尔德·梅德欣、沃尔德·米凯尔·所罗门）'
              '及拉斯阿卢拉（1876年）；1890年起为意属厄立特里亚之核心（英文维基《梅德里巴赫里》）。其统治者始终由宗主择立（V1）（S324）'))
XS.append(d.add_exclusion(name_en='Lordships of Gojjam, Damot and Dembiya in the Zemene Mesafint (c. 1769–1855)', name_zh='王子时代之戈贾姆、达莫特与登比亚领地（约1769—1855年）',
    start=1769, end=1855, start_precision=CA, end_precision=XA, region_id='reg.east_africa', outcome='i5_v1', related_polity_id=ETH, source=X2(W, HSW, EMW),
    reason_en='Tested under R3 a (S322 C054; S324 D5 a): the lords of Gojjam and Damot (Ras Haile Yosadiq, Zewde, Goshu Zewde and Birru Goshu), of Dembiya '
              '(Maru of the house of Fenja) and of Qwara (Kenfu Hailu) held their lands at the disposal of the Yejju regents, the empire\'s effective rulers: '
              'Ras Marye was given Maru\'s Dembiya, Wegera and Belessa (1827), and Ras Ali II disinherited Kenfu Hailu\'s sons for Goshu and Birru (1839) '
              'and then gave the lands to his mother Menen; Goshu was made Ras by the emperor (1848) and fell fighting for Ali at Gur Amba (1852). The '
              'overlord chose their rulers (V1) (S324)',
    reason_zh='依R3 a检验（S322 C054；S324 D5 a）：戈贾姆与达莫特之领主（拉斯海尔·约萨迪克、泽乌德、戈舒·泽乌德与比鲁·戈舒）、登比亚之领主（芬贾家族之马鲁）及夸拉之领主'
              '（肯富·海卢）之领地皆由帝国实际统治者叶朱摄政处置：拉斯马里耶获赐马鲁之登比亚、沃格拉与贝莱萨（1827年），拉斯阿里二世剥夺肯富·海卢诸子之继承而授戈舒与比鲁'
              '（1839年），继而转授其母梅嫩；戈舒受皇帝封为拉斯（1848年），为阿里战死于古尔安巴（1852年）。其统治者由宗主择立（V1）（S324）'))
XS.append(d.add_exclusion(name_en='Wollo and Wag under their hereditary houses (c. 1769–1876)', name_zh='世袭家族治下之沃洛与瓦格（约1769—1876年）', start=1769, end=1876,
    start_precision=CA, end_precision=CA, region_id='reg.east_africa', outcome='defer', related_polity_id=ETH, source=X2(W, HSW),
    reason_en='Tested under R3 a (S322 C054; S324 D5 a): the Mammedoch (Warra Himano) imams of Wollo ruled through the 18th and 19th centuries and the '
              'wagshums of Wag, of Zagwe descent, held Wag by inheritance (Bruce); Tewodros II campaigned in Wollo from 1855, Menelik appointed Mohammed Ali '
              'its governor (1874) and Yohannes IV converted its lords at Boru Meda (1878). No dated list of either house was reached (enwiki has no article '
              'on the Mammedoch or the wagshums; Abir, The Era of the Princes (1968), and Hussein Ahmed, Islam in Nineteenth-Century Wallo (2001), not '
              'read), so neither the 25 years of own succession nor the regents\' part in their successions can be tested. Deferred to the Stage 3 close '
              '(V40), with those works (S324)',
    reason_zh='依R3 a检验（S322 C054；S324 D5 a）：沃洛之马梅多奇（瓦拉希马诺）伊玛目于18—19世纪统治，瓦格之瓦格舒姆为扎格维后裔，世袭据有瓦格（布鲁斯）；特沃德罗斯二世'
              '自1855年征伐沃洛，梅内利克任命穆罕默德·阿里为其长官（1874年），约翰内斯四世于博鲁梅达使其领主改宗（1878年）。两家族皆无可读之有年代王表（英文维基无马梅多奇或'
              '瓦格舒姆之条目；阿比尔《王子时代》（1968年）与侯赛因·艾哈迈德《十九世纪沃洛之伊斯兰》（2001年）未读），故无法检验其自身继承之25年及诸摄政于其继位之作用。'
              '暂缓至第三阶段收尾（V40），以上述著作定之（S324）'))
XS.append(d.add_exclusion(name_en='Negus kingdoms under the emperors (Gojjam 1881–1901; Wollo and Tigray 1914–1916)', name_zh='诸帝治下之内古斯王国（戈贾姆1881—1901年；沃洛与提格雷1914—1916年）',
    start=1881, end=1916, start_precision=XA, end_precision=XA, region_id='reg.east_africa', outcome='i5_v1', related_polity_id=ETH, source=X2(W, HSW, EMW),
    reason_en='Recorded (S322 C065; S324): kings crowned by the emperor over provinces of the empire: Ras Adal Tessema crowned Negus Tekle Haymanot of '
              'Gojjam and Kaffa by Yohannes IV (January 1881), kept by Menelik II until his death (1901); Mikael of Wollo crowned negus of Wollo and '
              'Tigray by his son Lij Iyasu (1914) until Segale (1916). The overlord\'s choice of ruler fails V1. The Kingdom of Shewa, whose king took the '
              'title before he submitted (1878), is a polity (P02344) (S324)',
    reason_zh='记录（S322 C065；S324）：皇帝为帝国省份所加冕之王：拉斯阿达尔·特塞马由约翰内斯四世加冕为戈贾姆与卡法之内古斯特克莱·海马诺特（1881年1月），梅内利克二世'
              '维持之至其卒（1901年）；沃洛之米凯尔由其子利吉·伊亚苏加冕为沃洛与提格雷之内古斯（1914年），至塞加莱之战（1916年）。宗主择立君主，不符V1。舍瓦王国之王先称王后'
              '臣服（1878年），为政体（P02344）（S324）'))

# ------------------------------------------------------------------ 11. relations
d.add_relation(SHK, ETH, 'vassal_of', start='1878', end='1889', certainty=CT, source=SRC[SHK],
               note_en='Menelik\'s submission at Liche: crowned negus by Yohannes IV and paying tribute, with his own army, wars and treaties',
               note_zh='梅内利克于利切臣服：受约翰内斯四世加冕为内古斯并纳贡，保有军队、战争与条约')
d.add_relation(SHK, ETH, 'merged_into', start='1889', certainty=CT, source=SRC[SHK],
               note_en='Menelik became emperor (1889) and Shewa the core of the empire', note_zh='梅内利克即帝位（1889年），舍瓦成为帝国核心')
d.add_relation(SEM, ETH, 'vassal_of', start='1827', end='1855', certainty=PB, source=SRC[SEM],
               note_en='Wube\'s fealty to the Yejju regents (1827) and tribute to Ras Ali II, with exemption from attendance at his court; a confirmation, not a choice (R3 a)',
               note_zh='乌贝向叶朱摄政效忠（1827年）并向拉斯阿里二世纳贡，免于朝觐；为确认而非择立（R3 a）')
d.add_relation(SEM, ETH, 'merged_into', start='1855', certainty=CT, source=SRC[SEM],
               note_en='Taken by Tewodros II after Derasge (1855)', note_zh='德拉斯格之战后为特沃德罗斯二世所取（1855年）')

# ------------------------------------------------------------------ 12. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Italian-occupied Ethiopia (1936–1941)', name_zh='意大利占领之埃塞俄比亚（1936—1941年）',
    type='colony', start=1936, end=1941, start_precision=XA, end_precision=XA, admin_polity_ids=ITA, native_polity_id=ETH, present_day_codes='ETH',
    certainty=CT, source=X2(W, EMW, WSE),
    note_en='W10 (S324): annexed by Italy (9 May 1936) and joined to Eritrea and Italian Somaliland in Italian East Africa (1 June 1936), divided among '
            'the governorates of Amhara, Harar, Galla-Sidama, Addis Ababa (Showa from 1939), Eritrea (with Tigray) and Somalia (with the Ogaden), with '
            'Patriot resistance in Gojjam, Shewa and Begemder; ended by the East African campaign (Addis Ababa 5 May 1941; Gondar 27 November 1941). The '
            'other parts of Italian East Africa are treated in B9',
    note_zh='W10（S324）：意大利兼并（1936年5月9日），与厄立特里亚及意属索马里兰合为意属东非（1936年6月1日），分属阿姆哈拉、哈勒尔、加拉—锡达莫、亚的斯亚贝巴（1939年起为'
            '绍阿）、厄立特里亚（含提格雷）与索马里（含欧加登）诸总督辖区，戈贾姆、舍瓦与贝格姆德尔有爱国者抵抗；东非战役终之（亚的斯亚贝巴1941年5月5日；贡德尔1941年11月27日）。'
            '意属东非之其他部分于B9处理'))

# ------------------------------------------------------------------ 13. flags (§7c)
d.add_flag(ETH, start=1897, end=1914, commons_file='Flag of Ethiopia (1897–1914).svg', evidence='official', source=SRC[ETH],
           name_en='Tricolour of Menelik II', name_zh='梅内利克二世之三色旗', certainty=PB,
           note_en='Menelik II combined the three pennants in a tricolour, red uppermost, with the initial of his name (11 October 1897; WS: 6 October); red moved to the bottom in 1914',
           note_zh='梅内利克二世合三面三角旗为三色旗，红色居上，饰其名首字母（1897年10月11日；WS：10月6日）；1914年红色移至下方')
for s_, e_ in [(1914, 1936), (1941, 1974)]:
    d.add_flag(ETH, start=s_, end=e_, commons_file='Flag of Ethiopia (1897–1974).svg', evidence='official', source=SRC[ETH],
               name_en='Flag of the Ethiopian Empire', name_zh='埃塞俄比亚帝国国旗', certainty=PB,
               note_en='Green, yellow and red with the crowned Lion of Judah (Commons: "the flag of the Ethiopian Empire with the Lion of Judah"); the plain tricolour was the civil form',
               note_zh='绿黄红三色，中饰戴冠犹大之狮（共享资源：“饰犹大之狮之埃塞俄比亚帝国国旗”）；素色三色旗为民用式')

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
THL = g('C', 'Plough farming of teff and barley; iron working.', '犁耕苔麸与大麦；冶铁。')
HSOC = g('C', 'Peasants under a landed and church elite (gult and rist).', '农民处于地主与教会精英之下（古尔特与里斯特）。')
RT = {
  ETH: [CC(g('C', 'Highland farming; trade through Zeila under Muslim merchants.', '高原农业；经泽拉由穆斯林商人贸易。'), g('B', 'Overthrew the Zagwe; wars with Damot and Ifat.', '推翻扎格维；与达莫特及伊法特交战。'),
           g('B', 'Monastic schools of Hayq and Debre Libanos.', '海克与德布雷利巴诺斯之修院学校。'), THL, g('C', 'A roving court; yearly succession of five brothers.', '巡行朝廷；五兄弟逐年相继。'), HSOC),
        CC(g('B', 'Tribute and trade of the conquered sultanates and Gojjam.', '所征服诸苏丹国与戈贾姆之贡赋与贸易。'), g('A', 'Amda Seyon conquered Ifat, Hadiya, Damot and Gojjam.', '阿姆达·锡永征服伊法特、哈迪亚、达莫特与戈贾姆。'),
           g('A', 'The Kebra Nagast, royal chronicles and the monastic revival.', '《王者荣耀》、王室编年史与修院复兴。'), THL, g('B', 'Provinces under appointed governors; royal camp.', '委任长官治理之行省；御营。'), HSOC),
        CC(g('B', 'Tribute from the south; trade via Zeila.', '南方贡赋；经泽拉之贸易。'), g('B', 'Yeshaq\'s wars with Adal and the Falasha.', '耶沙克与阿达尔及法拉沙之战。'),
           g('B', 'Envoys to Aragon and Cairo; church literature.', '遣使阿拉贡与开罗；教会文献。'), THL, g('C', 'Five emperors in five years after 1429.', '1429年后五年五帝。'), HSOC),
        CC(g('B', 'Tribute of the south; markets under royal control.', '南方贡赋；王室控制之市场。'), g('B', 'Destroyed Badlay\'s army at Gomit (1445).', '于戈米特歼灭巴德莱之军（1445年）。'),
           g('A', 'Zara Yaqob\'s writings, councils and the Florence delegation.', '扎拉·雅各布之著作、会议与佛罗伦萨使团。'), THL, g('B', 'Centralisation, purges and appointed royal officials.', '集权、清洗与委任王室官员。'), g('D', 'Persecution of dissenting monks and nobles.', '迫害异见修士与贵族。')),
        CC(g('B', 'Red Sea and highland trade; Portuguese contacts.', '红海与高原贸易；与葡萄牙往来。'), g('C', 'Repeated losses to Adal raids.', '屡败于阿达尔之袭掠。'),
           g('B', 'Mekane Selassie church; Alvares\'s account.', '梅卡内·塞拉西教堂；阿尔瓦雷斯之记述。'), THL, g('C', 'Minority reigns under Empress Eleni.', '太后埃莱尼辅政之幼主。'), HSOC),
        CC(g('D', 'Provinces looted and occupied.', '诸省遭劫掠与占领。'), g('D', 'Defeated at Shimbra Kure; saved by the Portuguese.', '败于欣布拉·库雷；赖葡萄牙获救。'),
           g('D', 'Churches and manuscripts burnt.', '教堂与抄本被焚。'), THL, g('D', 'A fugitive emperor in the mountains.', '流亡山中之皇帝。'), g('D', 'Massacres and forced conversions.', '屠杀与强迫改宗。')),
        CC(g('C', 'Tribute shrinking as the Oromo moved north.', '奥罗莫北迁，贡赋缩减。'), g('C', 'Sarsa Dengel fought the Ottomans and Oromo.', '萨尔萨·登格尔与奥斯曼及奥罗莫交战。'),
           g('B', 'Bahrey\'s History of the Galla; royal chronicles.', '巴赫雷《加拉史》；王室编年史。'), THL, g('C', 'Succession wars after 1597.', '1597年后之继承战争。'), g('D', 'Displacement by the Oromo migrations.', '奥罗莫迁徙致民众流离。')),
        CC(g('C', 'Highland agriculture amid civil war.', '内战中之高原农业。'), g('B', 'Victories over the Oromo and Sennar.', '胜奥罗莫与森纳尔。'),
           g('B', 'Páez\'s mission; Catholic theology in Ge\'ez.', '派斯之传教；吉兹文天主教神学。'), g('B', 'Páez\'s stone palace at Gorgora.', '派斯于戈尔戈拉之石宫。'),
           g('D', 'Civil war over Catholicism; abdication.', '天主教引发内战；退位。'), g('D', 'Revolts and massacres over the faith.', '因信仰之叛乱与屠杀。')),
        CC(g('B', 'Gondar\'s caravan trade to Sennar and Massawa.', '贡德尔通森纳尔与马萨瓦之商队贸易。'), g('B', 'Iyasu I\'s campaigns to the south-west.', '伊亚苏一世西南之征。'),
           g('A', 'Gondarine castles, churches and painting.', '贡德尔之城堡、教堂与绘画。'), g('B', 'Lime-mortar castle building at Fasil Ghebbi.', '法西尔城堡以石灰砂浆营建。'),
           g('B', 'A fixed capital; Iyasu I\'s administrative reforms.', '固定都城；伊亚苏一世之行政改革。'), HSOC),
        CC(g('C', 'Trade continued at Gondar.', '贡德尔贸易延续。'), g('C', 'Defeated on the Dinder by Sennar (1744).', '丁德尔河败于森纳尔（1744年）。'),
           g('B', 'Mentewab\'s Qusquam church and court art.', '门特瓦布之库斯夸姆教堂与宫廷艺术。'), g('C', 'Gondarine building continued.', '贡德尔建筑延续。'),
           g('C', 'Regicides; a regency of Mentewab.', '弑君；门特瓦布摄政。'), HSOC),
        CC(g('D', 'An empty treasury.', '国库空虚。'), g('C', 'Sarbakusa; armies of the great lords.', '萨尔巴库萨；诸大领主之军队。'), ORDY, ORDY,
           g('D', 'Emperors made and unmade by kingmakers.', '拥立者废立诸帝。'), g('D', 'Mikael Sehul\'s terror at Gondar.', '米凯尔·塞胡勒于贡德尔之恐怖统治。')),
        CC(g('C', 'The emperor\'s revenue about 300 thalers a year (Bahru Zewde).', '皇帝岁入约三百塔勒（巴赫鲁·泽乌德）。'), g('C', 'Wars among the regents and lords.', '诸摄政与领主间之战争。'),
           g('C', 'Church disputes over Christology.', '基督论之教会争议。'), ORDY, g('D', 'Puppet emperors beside Yejju regents.', '傀儡皇帝与叶朱摄政并存。'), g('D', 'Plunder by lords\' soldiers; peasants fled.', '领主兵卒劫掠；农民逃散。')),
        CC(g('C', 'Heavy tribute; trade disrupted by revolts.', '贡赋沉重；叛乱阻断贸易。'), g('B', 'Reunified the north and Shewa; fell at Magdala.', '统一北部与舍瓦；败亡于马格达拉。'),
           g('C', 'Royal chronicles; church conflicts.', '王室编年史；与教会冲突。'), g('B', 'Mortars cast by missionaries at Gafat.', '传教士于加法特铸造臼炮。'),
           g('C', 'Centralisation attempts that collapsed in revolt.', '集权尝试以叛乱告终。'), g('D', 'Devastation, executions and famine.', '蹂躏、处决与饥荒。')),
        CC(g('C', 'Trade cut off by Egypt and Italy on the coast.', '海岸为埃及与意大利所阻之贸易。'), g('A', 'Defeated Egypt at Gundet and Gura; Dogali.', '于贡德特与古拉败埃及；多加利之战。'),
           g('B', 'The Boru Meda council and church unity.', '博鲁梅达会议与教会统一。'), ORDY, g('B', 'An emperor over vassal kings of Shewa and Gojjam.', '统辖舍瓦与戈贾姆藩王之皇帝。'), g('C', 'Forced conversions in Wollo.', '沃洛之强迫改宗。')),
        CC(g('B', 'Addis Ababa, the Bank of Abyssinia and the Djibouti railway.', '亚的斯亚贝巴、阿比西尼亚银行与吉布提铁路。'), g('A', 'Defeated Italy at Adwa; doubled the territory.', '于阿杜瓦败意大利；疆域倍增。'),
           g('B', 'Adwa\'s prestige; the first modern school (1908).', '阿杜瓦之声望；首所现代学校（1908年）。'), g('B', 'Telegraph, telephone and railway.', '电报、电话与铁路。'),
           g('B', 'The first ministries (1907).', '首批部会（1907年）。'), g('D', 'The Great Famine (1888–1892); slave raiding in the south.', '大饥荒（1888—1892年）；南方掠奴。')),
        CC(g('B', 'Coffee and hides exported by rail.', '咖啡与皮革经铁路出口。'), g('C', 'Segale; a weak regular army.', '塞加莱之战；常备军薄弱。'),
           g('B', 'Printing presses and schools at Addis Ababa.', '亚的斯亚贝巴之印刷所与学校。'), g('B', 'Motor cars and the first aircraft.', '汽车与首批飞机。'),
           g('C', 'Empress and regent in rivalry.', '女皇与摄政相争。'), g('C', 'Slavery decree of 1924 only partly applied.', '1924年奴隶制法令仅部分施行。')),
        CC(g('B', 'Coffee exports; the Bank of Ethiopia (1931).', '咖啡出口；埃塞俄比亚银行（1931年）。'), g('D', 'Defeated by Italy\'s invasion (1935–1936).', '败于意大利入侵（1935—1936年）。'),
           g('B', 'Schools and a press; Haile Selassie\'s coronation.', '学校与报刊；海尔·塞拉西之加冕。'), g('B', 'A small air force and radio.', '小型空军与无线电。'),
           g('B', 'The 1931 constitution centralising power.', '集权之1931年宪法。'), g('C', 'Gas attacks and massacres in the war.', '战争中之毒气攻击与屠杀。')),
        CC(g('B', 'Coffee exports; Ethiopian Airlines (1945).', '咖啡出口；埃塞俄比亚航空（1945年）。'), g('B', 'Korea and Congo contingents; Africa\'s largest army.', '派兵朝鲜与刚果；非洲最大军队之一。'),
           g('A', 'Addis Ababa seat of the OAU and the UN ECA.', '亚的斯亚贝巴为非洲统一组织与联合国非洲经委会驻地。'), g('B', 'University, roads and airports.', '大学、道路与机场。'),
           g('C', 'Absolutism under the 1955 constitution.', '1955年宪法下之专制。'), g('D', 'Feudal land tenure; the Wollo famine.', '封建土地制度；沃洛饥荒。'))],
  SHK: [CC(L('highland farming in Menz and Ifat.', '门兹与伊法特之高原农业。'), g('C', 'Wars of reconquest against the Arsi Oromo.', '对阿尔西奥罗莫之收复战争。'),
           ORDY, ORDY, L('ruling princes of one house.', '同一家族之统治亲王。'), HSOC),
        CC(g('C', 'Markets of Ankober and the Afar salt trade.', '安科贝尔之市场与阿法尔盐业贸易。'), g('B', 'Reconquest from the Oromo with firearms.', '以火器自奥罗莫收复失地。'),
           g('C', 'Church building at Debre Berhan and Debre Libanos.', '德布雷伯汉与德布雷利巴诺斯之教堂营建。'), ORDY, g('B', 'Asfa Wossen\'s tax reforms and district agents.', '阿斯法·沃森之税制改革与地方代理。'), HSOC),
        CC(g('B', 'Revenue above Ras Walda-Sellase\'s 75,000 thalers (Bahru Zewde).', '岁入超过拉斯沃尔德·塞拉西之七万五千塔勒（巴赫鲁·泽乌德）。'), g('B', 'Conquests of the Tulama and Gurage.', '征服图拉马与古拉格。'),
           g('B', 'Sost Lidet orthodoxy; British and French missions.', '三生说正统；英法使团。'), ORDY, g('B', 'A king with a court and provincial governors.', '有宫廷与地方长官之国王。'), g('D', 'Famine and cholera (1829–1835); slave raids.', '饥荒与霍乱（1829—1835年）；掠奴。')),
        CC(g('B', 'Southern tribute; ivory, coffee and the Harar trade.', '南方贡赋；象牙、咖啡与哈勒尔贸易。'), g('A', 'Conquered the south and Harar; won at Embabo.', '征服南部与哈勒尔；恩巴博之胜。'),
           g('B', 'Entoto churches and Addis Ababa.', '恩托托诸教堂与亚的斯亚贝巴。'), g('B', 'Imported rifles and artillery.', '进口步枪与火炮。'), g('B', 'A strong king with appointed governors.', '委任长官之强势国王。'), g('C', 'Conquest and enslavement in the south.', '南方之征服与奴役。'))],
  SEM: [CC(L('mountain farming and the Debarq market.', '山地农业与德巴尔克市场。'), g('C', 'Held off Gugsa and Wolde Selassie.', '抵御古格萨与沃尔德·塞拉西。'), ORDY, ORDY,
           L('a hereditary lord in his fortress.', '据要塞之世袭领主。'), HSOC),
        CC(L('the Debarq market on the Gondar–Massawa road.', '贡德尔至马萨瓦道上之德巴尔克市场。'), g('C', 'Raids on Tigray; defeat at Waldeba.', '袭提格雷；瓦尔德巴之败。'), ORDY, ORDY,
           g('C', 'Succession by the army\'s choice.', '由军队推立继承。'), HSOC),
        CC(g('B', 'Control of the caravan routes to Massawa.', '控制通马萨瓦之商路。'), g('B', 'Conquered Tigray; nearly won at Debre Tabor.', '征服提格雷；德布雷塔博尔几胜。'),
           g('B', 'Obtained Abuna Salama III; the Lazarist mission.', '请得阿布纳萨拉马三世；遣使会传教团。'), g('C', 'Imported firearms and French artisans.', '进口火器与法国工匠。'),
           g('B', 'Embassies to France and Egypt.', '遣使法国与埃及。'), g('D', 'Remembered for ruthless raids in Eritrea and Tigray.', '以在厄立特里亚与提格雷之残酷袭掠著称。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
for pid_ in (SHK, SEM):
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
