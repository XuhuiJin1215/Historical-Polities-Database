"""S149 — S3-G03-B2: East Polynesia and Micronesia. PROPOSED 2026-11-14. Report notes/sessions/2026-11-14-S149-G03-B2.md.
Template: changes/S148_G03_B1.py. Rules R1–R5 a (standards v1.48) applied without switches.

Batch: the Saudeleur (P00504), the Kingdom of Tahiti (P00902), the Cook Islands (P01206), Nauru (P01221), Tuvalu (P01272),
Kiribati (P01276), the FSM (P01274), the Marshall Islands (P01289), Palau (P01283). Adds: the Kingdoms of Huahine,
Raiatea and Tahaa, Bora Bora and Mangareva, the Kingdom of Kosrae, the State of Abemama (and under D3 b the Kingdom of
Rarotonga, under D4 b the Ralik chiefdom). Records: the Pohnpei chiefdoms, Rapa Nui, the Marquesan chiefdoms, the Austral
Islands, Tokelau, Butaritari and Makin, the Palau federations (and Rarotonga under D3 a, Ralik under D4 a).
Also the S148 fetch follow-ups (W8): place.wailua by hand; P01435's enwiki and wikidata cleared.

Switches (recommendation first; see the report):
  D1 Kingdom of Bora Bora, start: 'a' c. 1763, Puni's conquest of Raiatea and Tahaa (Cook met him in 1769); Bora Bora's
                              paramount line continues through his heirs and Tapoa I to 1888 | 'b' 1812, the island
                              kingdom after the death of Tapoa I (Puni's realm treated as earlier history).
  D2 Leeward kingdoms, end:   'a' 1888 for all three: the Anglo-French abrogation of the Jarnac Convention and the
                              annexation proclaimed on 16–19 March 1888 (I2 T1); nominal ends 1895, 1895, 1897 | 'b' the
                              formal submissions: Huahine 1895 (cession), Bora Bora 1895 (abdication), Raiatea and
                              Tahaa 1897 (surrender of Teraupoʻo's government).
  D3 Rarotonga:               'a' record i1: five or six ariki of equal standing in three tribal districts; the first
                              government for the whole island was the council of 1890 under the British Resident | 'b' add
                              the Kingdom of Rarotonga, 1858–1888.
  D4 Ralik chain:             'a' record i1: a single dated iroijlaplap only under Kaibuke (fl. 1855–1863); his
                              succession was disputed between Kabua and Loeak to 1885 | 'b' add the Ralik chiefdom,
                              c. 1855–1885.

Run from the repo root:  python changes/S149_G03_B2.py   then  python scripts/validate.py
"""
import os, sys, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4')
SW = {k: os.environ.get(f'S149_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S149')
DATE = '2026-11-14'
W = 'enwiki'
POL, MIC = 'reg.polynesia', 'reg.micronesia'
SAU, TAH, COK, NRU, TUV, KIR, FSM, MHL, PLW = 'P00504', 'P00902', 'P01206', 'P01221', 'P01272', 'P01276', 'P01274', 'P01289', 'P01283'
LEGACY9 = (SAU, TAH, COK, NRU, TUV, KIR, FSM, MHL, PLW)
UK, USA, NZL, AUS, GER, JAP, ESP = 'P00859', 'P00895', 'P01055', 'P01049', 'P01035', 'P01032', 'P01037'
FRJ, FR2R, FR2E, FR3, FR4, FR5 = 'P00972', 'P01001', 'P01008', 'P01033', 'P01115', 'P01157'
CHL = 'P00959'
BB_START = 1763 if A1 else 1812
LEE_END = {'hua': 1888 if A2 else 1895, 'rai': 1888 if A2 else 1897, 'bob': 1888 if A2 else 1895}

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_fpolynesia', 'Encyclopaedia Britannica, "French Polynesia: History"', 'https://www.britannica.com/place/French-Polynesia/History', DATE,
         'Read through a search extract: large chieftainships formed on Tahiti, Bora-Bora and Raiatea; Tahiti a French protectorate in 1842 and a colony in 1880; the Tuamotus part of the kingdom of the Pomare family, claimed as dependencies of Tahiti within the protectorate (1847) and part of the colony (1880); Rimatara and Rurutu sought British protection as late as 1888, French protectorate 1889, annexed 1900'),
        ('worldstatesmen_fpolynesia', 'B. Cahoon, WorldStatesmen.org, "French Polynesia" (read through a search extract; the site itself is refused by the workspace)', 'https://worldstatesmen.org/Fr_Polynesia.html', DATE,
         'Read through a search extract: Raʻiatea, Tahaʻa and Huahine annexed by France 16 March 1888, Porapora (Bora Bora) 19 March 1888; Rapa annexed 6 March 1881; Rurutu 25 August 1900; Rimatara 2 September 1901; Mangareva annexed 1881 (the extract gives 5 July 1881; enwiki 21 February 1881)'),
        ('cairn_leeward', 'Revue Le Mouvement social / Cairn.info, article on "The slow \'pacification\' of the Leeward Islands (French Polynesia)"', 'https://shs.cairn.info/article/MOND_132_0233/pdf?lang=fr', DATE,
         'Read through a search extract: the Jarnac Convention (1847), which forbade France and Britain to seize the Leeward Islands, was abrogated in 1887, allowing France to annex them in March 1888; resistance continued to 1897'),
        ('leeling_kosrae', 'D. Leeling (College of Micronesia–FSM), "Outline of Kosraen (Kusaien) History", after Cordy, The Lelu Stone Ruins (1993) and the mission records', 'https://www.comfsm.fm/~dleeling/kosrae/history.html', DATE,
         'Read in full (web fetch): the kings (Awane/Tokosra) Sa I, Likiak and Na before Salik I, who was senile when Duperrey visited (1824); Sru II deposed in 1837 by Salik and his sons, then Lepalik I ("King George", d. 1854), Sru III (1854–1856), Oa (1856–1858), Lepalik II (1858–1863), Salik II (deposed October 1874), Sru IV "the first elected king" (1874–1880); the mission from 1852; 1874 "a final de facto collapse of the traditional royal system"; Spain made no attempt to govern the island\'s internal affairs (1886)'),
        ('rulers_micronesia', 'B. Schemmel, Rulers.org, "Federated States of Micronesia: traditional polities", and WorldStatesmen "Micronesia (native states)" (search extracts)', 'https://rulers.org/micrtrad.html', DATE,
         'Read (web fetch and search extracts): Kosrae chiefs (title Tokosra, posthumously Awane): Sa I c. 1800, Likiak, Na I, Salik I (1824), Sru I, Sru II 1835–1837, Lepalik I 1837–1854, Sru III 1854–Sep 1856, Oa 1856–1858, Lepalik II 1858–1863, Salik II 1863–Oct 1874, Sru IV 1874–1880, Sru V 1880–1888, Lepalik III 1890, Sa II 1890–1910, Na II 1910–1946; chieftainship abolished 1946; the Pohnpei chiefdoms (Madolenihmw, U, Kitti, Sokehs, Nett) each under a Nahnmwarki'),
        ('micronesica_kosrae', 'R. Cordy and others, papers on Kosrae in Micronesica (1981 contact population; 2022 Lelu chiefs), search extracts', 'https://micronesica.org/sites/default/files/cordy2022.pdf', DATE,
         'Read through search extracts: four ranks identified by Kosraeans and foreigners — the ruler (Tokosra), high chiefs, 50 or more low chiefs (land managers, titled priests) and commoners; contact-era population estimates from 1,200 (Lesson, 1824) to 2,000–3,000 (d\'Urville) and later mission estimates of 5,000 or more'),
        ('worldstatesmen_kiribati', 'B. Cahoon, WorldStatesmen.org, "Kiribati" (read through a search extract)', 'https://worldstatesmen.org/Kiribati.htm', DATE,
         'Read through a search extract: Abemama kingdom established (undated); flags of the Kingdom of Abemama 1884–1892; Gilbert Islands declared a British protectorate on 27 May 1892 by Captain Davis of HMS Royalist; Ellice Islands protectorate 9–16 October 1892; Banaba annexed 1901; Abemama: Timon regent 10 November 1891 – 15 May 1892, Paul Bauro I from 15 May 1892'),
        ('ck_history', 'Cook Islands Government, "History of the Cook Islands" (www.ck), with Cook Islands News articles on the ariki of Rarotonga (search extracts)', 'https://www.ck/history.htm', DATE,
         'Read through search extracts: by 1882 four of the five ariki of Rarotonga were women, and Makea probably found it easier to achieve a paramount status since the sovereign was Queen Victoria; six ariki of equal standing on Rarotonga (Pa, Kainuku, Makea Nui, Karika, Tinomana, Vakatini) by the early 19th century'),
        ('hezel_marshalls', 'History of the Marshall Islands as summarised in enwiki from F. X. Hezel, The First Taint of Civilization (1983), with the German protectorate treaty of 1885 (search extracts)', 'https://en.wikipedia.org/wiki/History_of_the_Marshall_Islands', DATE,
         'Read through enwiki and search extracts: the Ratak and Ralik chains each under a paramount chief (iroijlaplap); Lamari of Aur conquering northern Ratak (1817, Kotzebue); Kaibuke, iroijlaplap of Ralik (met by Pierson 1855; tribute fleets; died 1863); Kabua a powerful iroij and disputed successor of Kaibuke (Jaluit, 1873); Hezel\'s book itself was not read')]:
    d.add_source(*args)
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0a. S148 fetch follow-ups (W8)
d.set_term('places', 'place.wailua', lat='22.059', lon='-159.342', wikidata='Q2106997', modern_en='Wailua, Kauaʻi County', source=W,
           reason='S148 request hit a disambiguation page; coordinates and QID of "Wailua, Kauaʻi County, Hawaii" from the English Wikipedia API (S149)')
_rq = os.path.join(d.repo, d.REQUESTS)
with open(_rq, encoding='utf-8', newline='') as f:
    d._requests = list(csv.DictReader(f))
for r in d._requests:
    if r['id'] == 'place.wailua' and r['status'] == 'disambiguation':
        r['status'] = 'superseded'
        r['note'] = (r['note'] + '; ' if r['note'] else '') + 'set by hand from "Wailua, Kauaʻi County, Hawaii" (S149)'
d.dirty.add('_requests')
# S148 follow-up: the enwiki title "Tonga" gave the QID of the present kingdom (Q678, P01230); the kingdom of 1845–1900 has
# no article of its own, so both fields are cleared.
d.set_polity('P01435', enwiki='', wikidata='', source=W)

# ------------------------------------------------------------------ 0b. vocabulary
for tid, en, zh, g, nen, nzh in [
        ('title.arii_rahi', 'Ariʻi rahi', '阿里伊拉希', 'm', 'Paramount chief of a Society Island or island group; kept untranslated (A.4)', '社会群岛一岛或数岛之最高酋长；保留原称（A.4）'),
        ('title.arii_rahi_f', 'Ariʻi rahi', '阿里伊拉希', 'f', 'Female paramount chief of a Society Island; kept untranslated (A.4)', '社会群岛一岛之女性最高酋长；保留原称（A.4）'),
        ('title.arii', 'Ariʻi', '阿里伊', 'n', 'Chief of the Society Islands holding the government of an island jointly or in place of a king; kept untranslated (A.4)', '社会群岛共掌或代国王掌一岛政务之酋长；保留原称（A.4）'),
        ('title.akariki', 'ʻAkariki', '阿卡里基', 'm', 'Paramount chief (king) of Mangareva; kept untranslated (A.4)', '芒阿雷瓦之最高酋长（国王）；保留原称（A.4）'),
        ('title.tokosra', 'Tokosra', '托科斯拉', 'm', 'Paramount ruler of Kosrae (posthumously Awane); kept untranslated (A.4)', '科斯雷之最高统治者（身后称阿瓦内）；保留原称（A.4）'),
        ('title.uea', 'Uea', '乌埃阿', 'm', 'High chief (king) in the Gilbert Islands; kept untranslated (A.4)', '吉尔伯特群岛之高级酋长（国王）；保留原称（A.4）'),
        ('title.ariki_f', 'Ariki', '阿里基', 'f', 'High chief of a tribe of the Cook Islands held by a woman; kept untranslated (A.4)', '女性所持之库克群岛部落高级酋长称号；保留原称（A.4）'),
        ('title.ariki', 'Ariki', '阿里基', 'm', 'High chief of a tribe of the Cook Islands; kept untranslated (A.4)', '库克群岛部落之高级酋长；保留原称（A.4）'),
        ('title.iroijlaplap', 'Iroijlaplap', '伊罗伊拉普拉普', 'm', 'Paramount chief of a chain of the Marshall Islands; kept untranslated (A.4)', '马绍尔群岛一列岛链之最高酋长；保留原称（A.4）')]:
    if tid.startswith('title.ariki') and A3:
        continue  # used only by the Kingdom of Rarotonga (D3 b)
    if tid == 'title.iroijlaplap' and A4:
        continue  # used only by the Ralik chiefdom (D4 b)
    d.add_term('titles', id=tid, en=en, zh=zh, gender=g, source=W, note_en=nen, note_zh=nzh)
for lid, en, zh, par, iso, glot in [('lang.mangarevan', 'Mangarevan', '芒阿雷瓦语', 'lang.polynesian', 'mrv', 'mang1401'),
                                     ('lang.kosraean', 'Kosraean', '科斯雷语', 'lang.austronesian', 'kos', 'kosr1238'),
                                     ('lang.rarotongan', 'Cook Islands Māori', '库克群岛毛利语', 'lang.polynesian', 'rar', 'raro1241')]:
    d.add_term('languages', id=lid, en=en, zh=zh, parent=par, level='language', iso639_3=iso, glottocode=glot, source=W)
d.add_term('ethnic_groups', id='eth.mangarevan', en='Mangarevan', zh='芒阿雷瓦人', parent='eth.polynesian_peoples', level='people', source=W)
d.add_term('ethnic_groups', id='eth.kosraean', en='Kosraean', zh='科斯雷人', parent='eth.austronesian', level='people', source=W)
for rid_, en, zh in [('rel.mangarevan', 'Mangarevan religion', '芒阿雷瓦宗教'), ('rel.kosraean', 'Kosraean traditional religion', '科斯雷传统宗教'),
                     ('rel.gilbertese', 'Gilbertese traditional religion', '基里巴斯传统宗教')] + ([] if A4 else [('rel.marshallese', 'Marshallese traditional religion', '马绍尔传统宗教')]):
    d.add_term('religions', id=rid_, en=en, zh=zh, parent='rel.austronesian_pacific', level='tradition', source=W)
# places: coordinates from the English Wikipedia API (prop=coordinates, three decimals); QIDs from pageprops
PLACES = [('place.koror', 'Koror', '科罗尔', 'PLW', '7.342', '134.477', 'Q189426', 'Capital of Palau to 2006; seat of the Ibedul', '帕劳至2006年之首都；伊贝杜尔之驻地'),
          ('place.kolonia', 'Kolonia', '科洛尼亚', 'FSM', '6.964', '158.208', 'Q514165', 'Capital of the FSM to 1989', '密克罗尼西亚联邦至1989年之首都'),
          ('place.fare_huahine', 'Fare (Huahine)', '法雷（华希尼岛）', 'FRA', '-16.733', '-151.033', 'Q39379944', 'Main village of Huahine and residence of its kings in the 19th century', '华希尼岛主要村落，19世纪国王之居所'),
          ('place.uturoa', 'Uturoa', '乌图罗阿', 'FRA', '-16.731', '-151.443', 'Q2119874', 'Town founded by Tamatoa III on Raiatea', '塔马托阿三世于赖阿特阿岛所建之镇'),
          ('place.vaitape', 'Vaitape', '瓦伊塔佩', 'FRA', '-16.506', '-151.749', 'Q3498189', 'Main village of Bora Bora (district of Nunue)', '波拉波拉岛主要村落（努努埃区）'),
          ('place.rikitea', 'Rikitea', '里基泰阿', 'FRA', '-23.12', '-134.969', 'Q3432042', 'Royal seat of Mangareva and centre of the Catholic mission', '芒阿雷瓦之王室驻地与天主教传教中心'),
          ('place.lelu', 'Lelu', '勒卢', 'FSM', '5.333', '163.033', 'Q1816727', 'Lelu Island, the royal city of the kings of Kosrae (Leluh)', '勒卢岛，科斯雷诸王之王城（勒卢）'),
          ('place.abemama', 'Abemama', '阿贝马马', 'KIR', '0.4', '173.867', 'Q318801', 'Atoll of the uea of Abemama, Kuria and Aranuka (royal compound at Tabontebike)', '阿贝马马、库里亚与阿拉努卡之乌埃阿所居环礁（王居在塔邦特比克）')]
for pid_, en, zh, cc, lat, lon, qid, nen, nzh in PLACES:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in [('place.avarua', '-21.207', '-159.771', 'Q170482'), ('place.funafuti', '-8.517', '179.2', 'Q34126'),
                            ('place.majuro', '7.083', '171.383', 'Q12919'), ('place.ngerulmud', '7.501', '134.624', 'Q515229'),
                            ('place.palikir', '6.917', '158.159', 'Q42751'), ('place.papeete', '-17.535', '-149.57', 'Q130800'),
                            ('place.tarawa', '1.358', '173.05', 'Q131233'), ('place.yaren', '-0.546', '166.925', 'Q31026'),
                            ('place.nan_madol', '6.842', '158.332', 'Q846967')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S149)')

# ------------------------------------------------------------------ 1. adds (S147 screening; R1 a)
ADD = {}
def add(key, fields, spans, phases, src, why, region=POL):
    ADD[key] = d.add_polity(fields={'region_id': region, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
def SPAN1(start, end, prec, cert, src, note, tier):
    return [{'start': start, 'end': end, 'start_precision': prec, 'certainty': cert, 'source': src,
             'note_en': (note[0] + tier[0]).strip(), 'note_zh': (note[1] + tier[1]).strip()}]

# --- Kingdom of Huahine
HUA_S = ('S3-G03-B2 (S149), S147 C030 (R1 a): the kingdom of Huahine (Huahine Nui and Huahine Iti) with its dependency Maiao, under the Teururaʻi dynasty. Counted from c. 1760, when Tehaʻapapa I became the de facto paramount ruler (enwiki list of monarchs); Cook found the young Teriʻitaria I under the regent Ori in 1769 and 1777. Teriʻitaria II (1815–1852) defeated a French landing in January 1846, and the Jarnac Convention (19 June 1847) bound France and Britain to respect the independence of the three Leeward kingdoms; civil wars deposed Teriʻitaria II (1852) and Ariʻimate (1868). ',
         'S3-G03-B2（S149），S147 C030（R1 a）：华希尼王国（大华希尼与小华希尼）及其属岛迈奥，由特乌鲁拉伊王朝统治。约自1760年起算，是年特哈阿帕帕一世成为事实上之最高统治者（英文维基君主列表）；库克于1769与1777年见年幼之特里伊塔里亚一世由摄政奥里辅佐。特里伊塔里亚二世（1815—1852年）于1846年1月击退法军登陆，《雅尔纳克公约》（1847年6月19日）约束英法尊重背风群岛三王国之独立；内战先后废黜特里伊塔里亚二世（1852年）与阿里伊马特（1868年）。')
if A2:
    HUA_E = ('Ends 1888 (S149 D2 a, I2 T1): after Britain and France agreed to abrogate the Jarnac Convention (16 November 1887), Governor Lacascade proclaimed the annexation of the Leeward Islands and raised the French flag on Huahine on 16 March 1888; Queen Tehaʻapapa II and her son the regent Marama accepted the takeover, while a rebel government under Teuhe resisted to 1890. Nominal end: 1895 (Queen Tehaʻapapa III ceded the government of the island to France on 11 September 1895). ',
             '1888年终（S149 D2 a，I2 T1）：英法议定废止《雅尔纳克公约》（1887年11月16日）后，总督拉卡斯卡德宣布兼并背风群岛，并于1888年3月16日在华希尼升起法国国旗；女王特哈阿帕帕二世及其子摄政马拉马接受接管，而特乌赫之叛乱政府抵抗至1890年。名义终止：1895年（女王特哈阿帕帕三世于1895年9月11日将该岛之治权让与法国）。')
else:
    HUA_E = ('Ends 1895 (S149 D2 b): the annexation proclaimed on 16 March 1888 was nominal; the royal government under Tehaʻapapa II and her son the regent Marama defeated Teuhe\'s rebel government (1888–1890), requested a French protectorate (30 July 1890), and Queen Tehaʻapapa III ceded the government of the island to France on 11 September 1895. ',
             '1895年终（S149 D2 b）：1888年3月16日宣布之兼并有名无实；特哈阿帕帕二世及其子摄政马拉马之王室政府击败特乌赫之叛乱政府（1888—1890年），请为法国保护国（1890年7月30日），女王特哈阿帕帕三世于1895年9月11日将该岛治权让与法国。')
HUA_PH = [P(1760, 1815, 'Teururaʻi dynasty to Mahine', '特乌鲁拉伊王朝至马希内',
            'From the paramountcy of Tehaʻapapa I (c. 1760): the regency of Ori for Teriʻitaria I and Cook\'s visits (1769–1777), the reigns of Tenania and Mahine and the island\'s warriors in Pōmare II\'s war on Tahiti, until Mahine gave the kingship to his niece Teriʻitaria II (1815).',
            '自特哈阿帕帕一世成为最高统治者（约1760年）起：奥里为特里伊塔里亚一世摄政与库克来访（1769—1777年），特纳尼亚与马希内之治世及该岛战士参与波马雷二世之塔希提战争，至马希内让位于其侄女特里伊塔里亚二世（1815年）止。'),
          P(1815, 1852, 'Reign of Teriʻitaria II', '特里伊塔里亚二世之治',
            'From the accession of Teriʻitaria II (1815): the Christian kingdom of the London Missionary Society and its law code, the defeat of the French landing at Maeva (1846) and the Jarnac Convention (1847), until she was deposed in a civil war (1852).',
            '自特里伊塔里亚二世即位（1815年）起：伦敦传道会之基督教王国及其法典，于马埃瓦击退法军登陆（1846年）与《雅尔纳克公约》（1847年），至其在内战中被废（1852年）止。'),
          P(1852, LEE_END['hua'], 'From Ariʻimate to the annexation', '自阿里伊马特至兼并',
            'From the accession of Ariʻimate (January 1852): the weakened kings under district governors and the raʻatira, the deposition of Ariʻimate (1868), the reign of Tehaʻapapa II with her son Marama as regent (from 1884), until ' + ('the French annexation (1888).' if A2 else 'the cession of the island to France (1895).'),
            '自阿里伊马特即位（1852年1月）起：区长与拉阿蒂拉阶层之下王权式微，阿里伊马特被废（1868年），特哈阿帕帕二世之治及其子马拉马摄政（1884年起），至' + ('法国兼并（1888年）止。' if A2 else '该岛让与法国（1895年）止。'))]
HUA = add('hua', {'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of Huahine', 'name_zh': '华希尼王国', 'founder_en': 'Tehaʻapapa I', 'founder_zh': '特哈阿帕帕一世'},
          SPAN1(1760, LEE_END['hua'], 'circa', 'probable', 'enwiki;britannica_fpolynesia;worldstatesmen_fpolynesia;cairn_leeward', (HUA_S[0] + HUA_E[0], HUA_S[1] + HUA_E[1]),
                (T_A[0] + 'first contemporary record 1769 (Cook\'s first voyage: the regent Ori), inside the first half of the polity\'s years.', T_A[1] + '最早同时代记载为1769年（库克第一次航行：摄政奥里），在本政权年代之前半段内。')),
          HUA_PH, 'enwiki;britannica_fpolynesia', 'S3-G03-B2 (S149): S147 C030 added under R1 a')

# --- Kingdom of Raiatea and Tahaa
RAI_S = ('S3-G03-B2 (S149), S147 C031 (R1 a): the kingdom of Raiatea and Tahaa under the Tamatoa dynasty. Tamatoa III, ariʻi of Raiatea under the suzerainty of Puni and then of Tapoa I of Bora Bora (counted to Bora Bora under S149 D1 a), regained full sovereignty at Tapoa I\'s death in September 1812 (enwiki "Tamatoa III"); counted from 1812. Tahaa, held by Tapoa I\'s heir Tapoa II, joined after his defeat in the war of 1831–1832. Tamatoa III gave the island its first written code (12 May 1820) and founded Uturoa. France placed Raiatea and Tahaa under a provisional protectorate at King Tahitoe\'s request (9 April 1880), but the French government disavowed it, a British warship had the Raiatean flag rehoisted and Tahitoe was deposed by his subjects: the kingdom kept its foreign relations, so 1880 is not an end. ',
         'S3-G03-B2（S149），S147 C031（R1 a）：塔马托阿王朝统治之赖阿特阿与塔哈阿王国。塔马托阿三世原为普尼及其后波拉波拉之塔波阿一世宗主权下之赖阿特阿阿里伊（依S149 D1 a计入波拉波拉），于塔波阿一世1812年9月去世时恢复完全主权（英文维基“塔马托阿三世”）；自1812年起算。塔哈阿原为塔波阿一世之继承人塔波阿二世所据，1831—1832年战争中其战败后并入。塔马托阿三世颁布该岛首部成文法典（1820年5月12日）并建乌图罗阿。1880年4月9日法国应国王塔希托埃之请将赖阿特阿与塔哈阿置于临时保护之下，但法国政府予以否认，英国军舰令重升赖阿特阿国旗，塔希托埃为其臣民所废：王国仍掌对外关系，故1880年非终结。')
if A2:
    RAI_E = ('Ends 1888 (S149 D2 a, I2 T1): after the abrogation of the Jarnac Convention, Governor Lacascade took possession of Raiatea and Tahaa on 17 March 1888, and King Tamatoa VI abdicated rather than serve the French. Nominal end: 1897 (the resistance government of the chief Teraupoʻo with Queen Tuarii held the interior until it surrendered in January 1897; Teraupoʻo was captured on 15–16 February 1897). ',
             '1888年终（S149 D2 a，I2 T1）：《雅尔纳克公约》废止后，总督拉卡斯卡德于1888年3月17日占有赖阿特阿与塔哈阿，国王塔马托阿六世宁可退位亦不为法国效力。名义终止：1897年（酋长特劳波奥以女王图阿里伊为首之抵抗政府据守内地，1897年1月投降；特劳波奥于1897年2月15—16日被俘）。')
else:
    RAI_E = ('Ends 1897 (S149 D2 b): after the French took possession of Uturoa (17 March 1888) and Tamatoa VI abdicated, the chief Teraupoʻo set up a resistance government under Queen Tuarii at Avera, which held the interior of Raiatea and Tahaa until it surrendered (1 January 1897); Teraupoʻo was captured on 15–16 February 1897 and France ratified the annexation on 19 November 1897. ',
             '1897年终（S149 D2 b）：法国占有乌图罗阿（1888年3月17日）、塔马托阿六世退位后，酋长特劳波奥在阿韦拉以女王图阿里伊为首建立抵抗政府，据守赖阿特阿与塔哈阿内地，至1897年1月1日投降；特劳波奥于1897年2月15—16日被俘，法国于1897年11月19日批准兼并。')
RAI_PH = [P(1812, 1847, 'Tamatoa III and Tamatoa IV', '塔马托阿三世与塔马托阿四世',
            'From Tamatoa III\'s recovery of full sovereignty (1812): the Christian code of 1820 and the founding of Uturoa, the Mamaia war with Tahaa and Bora Bora (1831–1832), Queen Pōmare IV\'s exile on Raiatea (1844–1847), until the Jarnac Convention (1847).',
            '自塔马托阿三世恢复完全主权（1812年）起：1820年基督教法典与乌图罗阿之建立，与塔哈阿及波拉波拉之马马伊亚战争（1831—1832年），女王波马雷四世流亡赖阿特阿（1844—1847年），至《雅尔纳克公约》（1847年）止。'),
          P(1847, 1888, 'Under the Jarnac Convention', '《雅尔纳克公约》之下',
            'From the Jarnac Convention (1847): independence guaranteed by France and Britain, repeated depositions of Tamatoa IV and Tamatoa V by the district governors, the provisional French protectorate of 1880 and the reigns of Tehauroa and Tamatoa VI, until the French annexation (1888).',
            '自《雅尔纳克公约》（1847年）起：英法保证之独立，塔马托阿四世与五世屡为区长所废，1880年法国之临时保护，特豪罗阿与塔马托阿六世之治世，至法国兼并（1888年）止。')]
if not A2:
    RAI_PH.append(P(1888, 1897, 'Teraupoʻo\'s resistance government', '特劳波奥之抵抗政府',
                    'Short phase: a mandatory boundary (a change of ruling house). From the abdication of Tamatoa VI and the accession of Queen Tuarii (1888): the resistance of the chief Teraupoʻo in the interior of Raiatea and Tahaa against the French at Uturoa, until the surrender of 1897.',
                    '短阶段：强制分界（统治家族更替）。自塔马托阿六世退位与女王图阿里伊即位（1888年）起：酋长特劳波奥在赖阿特阿与塔哈阿内地抵抗据守乌图罗阿之法军，至1897年投降止。'))
RAI = add('rai', {'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of Raiatea and Tahaa', 'name_zh': '赖阿特阿与塔哈阿王国', 'founder_en': 'Tamatoa III', 'founder_zh': '塔马托阿三世'},
          SPAN1(1812, LEE_END['rai'], '', 'probable', 'enwiki;britannica_fpolynesia;worldstatesmen_fpolynesia;cairn_leeward', (RAI_S[0] + RAI_E[0], RAI_S[1] + RAI_E[1]),
                (T_A[0] + 'contemporary records (Turnbull 1802, the London Missionary Society from 1808).', T_A[1] + '同时代记载（特恩布尔1802年，1808年起之伦敦传道会）。')),
          RAI_PH, 'enwiki;cairn_leeward', 'S3-G03-B2 (S149): S147 C031 added under R1 a')

# --- Kingdom of Bora Bora
if A1:
    BOB_S = ('S3-G03-B2 (S149), S147 C032 (R1 a, S149 D1 a): Bora Bora under its paramount chiefs, counted from c. 1763, when Puni (Teihotumataroa), ariʻi rahi of Bora Bora, completed the conquest of Raiatea after a three-year campaign, having taken Tahaa; Cook met him on Raiatea in August 1769 and found the islands ruled by his Bora Bora warriors, the hereditary ariʻi of Raiatea confined to the district of Opoa. After Puni\'s death (c. 1786) Bora Bora, Maupiti and Tupai passed to his daughter Maevarua; his nephew Tapoa I, chief of Tahaa, retook Raiatea and Tahaa (1800) and Bora Bora (1804) and ruled them from Raiatea until his death (September 1812). From 1812 Bora Bora with Maupiti, Tupai and the western atolls formed an island kingdom under the chiefs Maʻi III and Tefaʻaora I and then Tapoa II (1831), recognised as independent by the Jarnac Convention (1847); Raiatea, regained by Tamatoa III in 1812, is a separate polity (split_from). ',
             'S3-G03-B2（S149），S147 C032（R1 a，S149 D1 a）：诸最高酋长统治之波拉波拉，约自1763年起算，是年波拉波拉之阿里伊拉希普尼（特伊霍图马塔罗阿）经三年征战，继取塔哈阿后完成对赖阿特阿之征服；库克于1769年8月在赖阿特阿见之，见诸岛由其波拉波拉战士统治，赖阿特阿世袭之阿里伊仅保奥波阿一区。普尼去世（约1786年）后，波拉波拉、毛皮蒂与图派归其女马埃瓦鲁阿；其侄、塔哈阿酋长塔波阿一世复取赖阿特阿与塔哈阿（1800年）及波拉波拉（1804年），自赖阿特阿统治至其去世（1812年9月）。1812年起，波拉波拉与毛皮蒂、图派及西部诸环礁组成岛国，由酋长马伊三世与特法阿奥拉一世、其后塔波阿二世（1831年）统治，经《雅尔纳克公约》（1847年）承认独立；1812年为塔马托阿三世收复之赖阿特阿另为一政权（分离自）。')
else:
    BOB_S = ('S3-G03-B2 (S149), S147 C032 (R1 a, S149 D1 b): the island kingdom of Bora Bora with Maupiti, Tupai and the western atolls, counted from 1812, when the death of Tapoa I left the island to the chiefs Maʻi III and Tefaʻaora I; Tapoa II, Grand Chief of Tahaa, settled on Bora Bora after his defeat in the war of 1831–1832 and reigned to 1860; independence recognised by the Jarnac Convention (1847). Puni\'s conquest of Raiatea and Tahaa (c. 1763–1786) and Tapoa I\'s domination of the Leeward Islands (1800–1812) are not counted (S149 D1 b). ',
             'S3-G03-B2（S149），S147 C032（R1 a，S149 D1 b）：波拉波拉与毛皮蒂、图派及西部诸环礁之岛国，自1812年起算，是年塔波阿一世去世，该岛归酋长马伊三世与特法阿奥拉一世；塔哈阿大酋长塔波阿二世于1831—1832年战争败后居波拉波拉，在位至1860年；经《雅尔纳克公约》（1847年）承认独立。普尼对赖阿特阿与塔哈阿之征服（约1763—1786年）与塔波阿一世对背风群岛之支配（1800—1812年）不计（S149 D1 b）。')
if A2:
    BOB_E = ('Ends 1888 (S149 D2 a, I2 T1): Governor Lacascade proclaimed the annexation and raised the French flag on Bora Bora on 19 March 1888; Queen Teriʻimaevarua III stayed in office under French sufferance while Raiatea resisted. Nominal end: 1895 (the queen abdicated on 21 September 1895 and a French vice-resident took charge). ',
             '1888年终（S149 D2 a，I2 T1）：总督拉卡斯卡德于1888年3月19日宣布兼并并在波拉波拉升起法国国旗；赖阿特阿抵抗期间，女王特里伊马埃瓦鲁阿三世在法国容许下继续在位。名义终止：1895年（女王于1895年9月21日退位，法国副驻扎官接管）。')
else:
    BOB_E = ('Ends 1895 (S149 D2 b): the annexation proclaimed on 19 March 1888 was nominal, and France could not administer the islands while Raiatea resisted; Queen Teriʻimaevarua III accepted French administration and abdicated on 21 September 1895. ',
             '1895年终（S149 D2 b）：1888年3月19日宣布之兼并有名无实，赖阿特阿抵抗期间法国无法治理诸岛；女王特里伊马埃瓦鲁阿三世接受法国治理，于1895年9月21日退位。')
BOB_LAST = P(1812, LEE_END['bob'], 'Island kingdom of Bora Bora', '波拉波拉岛国',
             'From the death of Tapoa I and the rule of the chiefs Maʻi III and Tefaʻaora I (1812): the Christian code of 1820, the Mamaia war against Raiatea (1831–1832) and the reign of Tapoa II, the Jarnac Convention (1847), the queens Teriʻimaevarua II and III and the secession of Maupiti (1876), until ' + ('the French annexation (1888).' if A2 else 'the abdication of Teriʻimaevarua III (1895).'),
             '自塔波阿一世去世、酋长马伊三世与特法阿奥拉一世执政（1812年）起：1820年基督教法典，对赖阿特阿之马马伊亚战争（1831—1832年）与塔波阿二世之治，《雅尔纳克公约》（1847年），女王特里伊马埃瓦鲁阿二世与三世及毛皮蒂之分离（1876年），至' + ('法国兼并（1888年）止。' if A2 else '特里伊马埃瓦鲁阿三世退位（1895年）止。'))
BOB_PH = ([P(1763, 1786, 'Puni\'s conquests', '普尼之征服',
             'From Puni\'s conquest of Raiatea (c. 1763), after Tahaa: the rule of the Bora Bora warriors over the two islands, the visits of Cook (1769–1777), until Puni\'s death (c. 1786).',
             '自普尼继塔哈阿之后征服赖阿特阿（约1763年）起：波拉波拉战士统治两岛，库克来访（1769—1777年），至普尼去世（约1786年）止。'),
           P(1786, 1812, 'Puni\'s heirs and Tapoa I', '普尼之继承者与塔波阿一世',
             'From the succession of Puni\'s daughter Maevarua (c. 1786): the loss and recovery of Raiatea and Tahaa by Tapoa I (1800) and his conquest of Bora Bora (1804), his warriors in Pōmare II\'s war on Tahiti (1810), until his death (1812).',
             '自普尼之女马埃瓦鲁阿继位（约1786年）起：赖阿特阿与塔哈阿之得失及塔波阿一世之收复（1800年）与其征服波拉波拉（1804年），其战士参与波马雷二世之塔希提战争（1810年），至其去世（1812年）止。')] if A1 else []) + [BOB_LAST]
BOB = add('bob', {'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of Bora Bora', 'name_zh': '波拉波拉王国', 'enwiki': 'Kingdom of Bora Bora',
                  'founder_en': 'Puni' if A1 else 'Maʻi III', 'founder_zh': '普尼' if A1 else '马伊三世'},
          SPAN1(BB_START, LEE_END['bob'], 'circa' if A1 else '', 'probable', 'enwiki;britannica_fpolynesia;worldstatesmen_fpolynesia;cairn_leeward', (BOB_S[0] + BOB_E[0], BOB_S[1] + BOB_E[1]),
                (T_A[0] + ('first contemporary record 1769 (Cook met Puni, "Opoony", on Raiatea).' if A1 else 'contemporary records (the London Missionary Society from 1818).'),
                 T_A[1] + ('最早同时代记载为1769年（库克在赖阿特阿会见普尼，“奥普尼”）。' if A1 else '同时代记载（1818年起之伦敦传道会）。'))),
          BOB_PH, 'enwiki;britannica_fpolynesia', 'S3-G03-B2 (S149): S147 C032 added under R1 a')

# --- Kingdom of Mangareva
MAN = add('man', {'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of Mangareva', 'name_zh': '芒阿雷瓦王国', 'founder_en': 'Te Mateoa', 'founder_zh': '特马特奥阿'},
          SPAN1(1825, 1871, 'circa', 'probable', 'enwiki;worldstatesmen_fpolynesia',
                ('S3-G03-B2 (S149), S147 C033 (R1 a): the kingdom of the ʻakariki of Mangareva, highest of the Gambier kings, whose vassal kings ruled Akamaru, Aukena and Taravai. Counted from c. 1825 (v1.16): the king list before Te Mateoa (Mapurure) is genealogy reaching back to the gods, and Te Mateoa is the first ruler attested in a contemporary record (alive when Beechey visited in 1825; died c. 1830). His grandson Maputeoa (1830–1857) admitted the Picpus missionaries Laval and Caret (1834) and was baptised (1836), and the island became a Catholic theocracy under Laval; Maputeoa\'s request for a French protectorate (1844) was never ratified and was withdrawn by the regent Arone (1870). The statement in enwiki "Gambier Islands" that Pōmare II of Tahiti conquered the archipelago is not supported by the references read. Ends 1871 (I2 T1): by the agreement of 30 November 1871 the regent Arone Teikatoara placed Mangareva and its dependencies under the protection of France. Nominal end: 1881 (annexed to France on 21 February 1881 under the regent Bernardo Putairi). ',
                 'S3-G03-B2（S149），S147 C033（R1 a）：芒阿雷瓦阿卡里基之王国，为甘比尔诸王之最高者，其藩王统治阿卡马鲁、奥克纳与塔拉瓦伊。约自1825年起算（v1.16）：特马特奥阿（马普鲁雷）以前之王表为上溯至诸神之世系，特马特奥阿为首位见于同时代记载之统治者（比奇1825年来访时在世；约1830年卒）。其孙马普特奥阿（1830—1857年）接纳皮克普斯会传教士拉瓦尔与卡雷（1834年）并受洗（1836年），该岛在拉瓦尔之下成为天主教神权；马普特奥阿请为法国保护国（1844年）从未获批准，并由摄政阿罗内撤回（1870年）。英文维基“甘比尔群岛”谓塔希提之波马雷二世征服该群岛，所读文献不能证实。1871年终（I2 T1）：依1871年11月30日之协定，摄政阿罗内·特伊卡托阿拉将芒阿雷瓦及其属岛置于法国保护之下。名义终止：1881年（1881年2月21日于摄政贝尔纳多·普泰里之下并入法国）。'),
                (T_A[0] + 'first contemporary record 1825 (Beechey\'s visit in HMS Blossom).', T_A[1] + '最早同时代记载为1825年（比奇乘“开花号”来访）。')),
          [P(1825, 1836, 'Kingdom before the mission', '传教以前之王国',
             'From the first attested king, Te Mateoa (c. 1825): the accession of his grandson Maputeoa under the regency of his uncle Matua, the high priest (1830), and the arrival of the Picpus missionaries (1834), until the king\'s baptism (1836).',
             '自首位可考之王特马特奥阿（约1825年）起：其孙马普特奥阿即位、由其叔大祭司马图阿摄政（1830年），皮克普斯会传教士抵达（1834年），至国王受洗（1836年）止。'),
           P(1836, 1871, 'Catholic kingdom', '天主教王国',
             'From the baptism of Maputeoa (25 August 1836): the mission theocracy of Honoré Laval, the cathedral of Rikitea and the stone churches and convents, the reign of Joseph Gregorio II and the regencies after 1868, until the French protectorate (1871).',
             '自马普特奥阿受洗（1836年8月25日）起：奥诺雷·拉瓦尔之传教神权，里基泰阿大教堂及石砌教堂与修院，约瑟夫·格雷戈里奥二世之治与1868年后之摄政，至法国保护（1871年）止。')],
          'enwiki', 'S3-G03-B2 (S149): S147 C033 added under R1 a')

# --- Kingdom of Kosrae
KOS = add('kos', {'evidence_tier': 'A', 'present_day_codes': 'FSM', 'name_en': 'Kingdom of Kosrae', 'name_zh': '科斯雷王国', 'founder_en': 'Sa I', 'founder_zh': '萨一世'},
          SPAN1(1800, 1885, 'circa', 'probable', 'enwiki;leeling_kosrae;rulers_micronesia;micronesica_kosrae',
                ('S3-G03-B2 (S149), S147 C024 (R1 a): the kingdom of Kosrae under its paramount ruler, the Tokosra (posthumously Awane), who held the land of the whole island and ruled from the walled royal city of Leluh on Lelu Island through high chiefs and land managers, with commoners as tenants. Counted from c. 1800 (v1.16): Sa I, the first king of the oral king lists, is dated c. 1800, and the kings before him are not named; the city of Leluh, built from about 1250 with its royal compounds and tombs from the 14th century, shows a centralised order earlier, but without named rulers. Sru II was deposed by Salik and his sons (1837); the American Board mission arrived in 1852, and depopulation (from several thousand to a few hundred by the 1870s) and conversion broke the old order: Salik II was deposed in 1874 and Sru IV became the first elected king. Ends 1885 (I2 T1): in the Carolines Question Germany raised its flag on Kosrae (1885) and the papal arbitration gave the Carolines to Spain, which occupied the island but made no attempt to govern its internal affairs. Nominal end: 1946 (the kingship continued under Spain, Germany and Japan until it was abolished; the last Tokosra, Na II, held it from 1910). ',
                 'S3-G03-B2（S149），S147 C024（R1 a）：科斯雷王国，由其最高统治者托科斯拉（身后称阿瓦内）统治，其人拥有全岛土地，自勒卢岛有城墙之王城勒卢经高级酋长与土地管理者统治，平民为佃户。约自1800年起算（v1.16）：口传王表之首王萨一世约在1800年，此前诸王无名；勒卢城约自1250年起修建，14世纪起有王居与王陵，表明更早已有集权秩序，但无具名统治者。斯鲁二世为萨利克父子所废（1837年）；1852年美部会传教团至，人口锐减（至19世纪70年代自数千人降至数百人）与改宗瓦解旧秩序：萨利克二世于1874年被废，斯鲁四世为首位选举之王。1885年终（I2 T1）：在加罗林群岛问题中德国于科斯雷升旗（1885年），教皇仲裁将加罗林群岛判归西班牙，西班牙占领该岛但未尝治理其内政。名义终止：1946年（王位在西班牙、德国与日本治下延续至被废除；末代托科斯拉纳二世自1910年在位）。'),
                (T_A[0] + 'first contemporary record 1824 (Duperrey\'s Coquille: Lesson and d\'Urville met the king at Lelu), inside the first half of the polity\'s years.', T_A[1] + '最早同时代记载为1824年（迪佩雷之“科基耶号”：莱松与迪尔维尔于勒卢会见国王），在本政权年代之前半段内。')),
          [P(1800, 1852, 'Kingdom of Leluh', '勒卢王国',
             'From the first king of the oral lists, Sa I (c. 1800): the feudal kingdom ruled from the walled city of Leluh, the visits of Duperrey (1824) and Lütke (1827), the deposition of Sru II (1837) and the reign of Lepalik I, "King George", until the arrival of the American Board mission (1852).',
             '自口传王表之首王萨一世（约1800年）起：自有城墙之勒卢城统治之封建王国，迪佩雷（1824年）与利特克（1827年）来访，斯鲁二世被废（1837年）与“乔治王”莱帕利克一世之治，至美部会传教团抵达（1852年）止。'),
           P(1852, 1874, 'Mission era', '传教时代',
             'From the arrival of the American Board mission under Benjamin Snow (1852): the epidemics that cut the population to under a thousand, the lapse of the chiefly titles, the conversion of the island, until the deposition of Salik II (1874).',
             '自本杰明·斯诺率美部会传教团抵达（1852年）起：疫病使人口降至千人以下，酋长称号相继废止，全岛改宗，至萨利克二世被废（1874年）止。'),
           P(1874, 1885, 'Elected kings', '选举之王',
             'From the deposition of Salik II and the election of Sru IV (1874; a change of government type): Christian kings chosen by assembly, the visit of Bully Hayes (1874), until the German flag and the Spanish occupation (1885).',
             '自萨利克二世被废与斯鲁四世当选（1874年；政体变更）起：由会议推选之基督徒国王，布利·海斯之来访（1874年），至德国升旗与西班牙占领（1885年）止。')],
          'enwiki;leeling_kosrae', 'S3-G03-B2 (S149): S147 C024 added under R1 a', region=MIC)

# --- State of Abemama
ABE = add('abe', {'evidence_tier': 'A', 'present_day_codes': 'KIR', 'name_en': 'State of Abemama', 'name_zh': '阿贝马马国', 'enwiki': 'State of Abemama', 'founder_en': 'Karotu', 'founder_zh': '卡罗图'},
          SPAN1(1840, 1892, 'circa', 'probable', 'enwiki;worldstatesmen_kiribati',
                ('S3-G03-B2 (S149), S147 C026 (R1 a): the chiefdom of the uea of Abemama, Kuria and Aranuka, of the Tuangaona clan, which had made the three atolls its tributaries in the late 18th century; Karotu consolidated its power and was recognised as the first uea, and his son Tawaia (Tewaia) became the first of the hereditary uea in the 1840s (enwiki, from Maude and Roberts). Counted from c. 1840, Tawaia\'s succession (Karotu\'s rule is undated, v1.16). Baiteke (c. 1850–1878) killed the foreigners on his islands (1851), confined trade to Abatiku and replaced the councils of the old men with his own rule, a "stratified, centralized autocracy" continued by Binoka (1878–1891), who held Nonouti briefly (December 1883 – January 1884). Ends 1892 (I2 T1): Captain Davis of HMS Royalist proclaimed the British protectorate over the Gilbert Islands on Abemama on 27 May 1892. Nominal end: 1944 (the uea kept customary authority under the protectorate until Tekinaiti was made to renounce his position). ',
                 'S3-G03-B2（S149），S147 C026（R1 a）：阿贝马马、库里亚与阿拉努卡之乌埃阿所统之酋邦，属图安加奥纳氏族，该族于18世纪末使三环礁纳贡；卡罗图巩固其权力，受认为首任乌埃阿，其子塔瓦伊阿（特瓦伊阿）于19世纪40年代成为首位世袭之乌埃阿（英文维基，据莫德与罗伯茨）。约自1840年塔瓦伊阿继位起算（卡罗图之治无年代，v1.16）。拜特克（约1850—1878年）诛杀其岛上之外国人（1851年），将贸易限于阿巴蒂库，并以己之统治取代长老会议，即“等级分明之集权专制”，由比诺卡（1878—1891年）承继，其人曾短暂占据诺诺乌蒂（1883年12月—1884年1月）。1892年终（I2 T1）：1892年5月27日，英国“保皇者号”舰长戴维斯在阿贝马马宣布吉尔伯特群岛为英国保护国。名义终止：1944年（乌埃阿在保护国下保有习惯法权威，至特基奈蒂被迫放弃其位）。'),
                (T_A[0] + 'first contemporary records from the 1840s (the US Exploring Expedition surveyed the atolls in 1841; traders recorded Baiteke\'s killing of the foreigners in 1851).', T_A[1] + '最早同时代记载在19世纪40年代（1841年美国探险队测绘诸环礁；商人记录拜特克1851年诛杀外国人）。')),
          [P(1840, 1850, 'Reign of Tawaia', '塔瓦伊阿之治',
             'From the succession of Tawaia as hereditary uea (c. 1840): the tribute of Kuria and Aranuka and the first beachcombers and trading ships, until his death and the accession of Baiteke (c. 1850).',
             '自塔瓦伊阿继为世袭乌埃阿（约1840年）起：库里亚与阿拉努卡之贡赋及最初之海滩流浪者与商船，至其去世与拜特克即位（约1850年）止。'),
           P(1850, 1892, 'Autocracy of Baiteke and Binoka', '拜特克与比诺卡之专制',
             'From the accession of Baiteke (c. 1850): the killing of the foreigners (1851), the closed borders and royal trade monopoly, the suppression of Kuria and Aranuka (1863), the reign of Binoka, his occupation of Nonouti (1883–1884) and Stevenson\'s visit (1889), until the British protectorate (1892).',
             '自拜特克即位（约1850年）起：诛杀外国人（1851年），封闭边境与王室贸易专营，镇压库里亚与阿拉努卡（1863年），比诺卡之治、其占领诺诺乌蒂（1883—1884年）与史蒂文森来访（1889年），至英国保护（1892年）止。')],
          'enwiki;worldstatesmen_kiribati', 'S3-G03-B2 (S149): S147 C026 added under R1 a', region=MIC)

# --- Kingdom of Rarotonga (D3 b)
RAR = None
if not A3:
    RAR = add('rar', {'evidence_tier': 'A', 'present_day_codes': 'COK', 'name_en': 'Kingdom of Rarotonga', 'name_zh': '拉罗汤加王国', 'enwiki': 'Kingdom of Rarotonga', 'founder_en': 'Makea Daniela', 'founder_zh': '马凯阿·达尼埃拉'},
              SPAN1(1858, 1888, '', 'disputed', 'enwiki;ck_history',
                    ('S3-G03-B2 (S149), S147 C034 (S149 D3 b): the island of Rarotonga under the ariki of the Makea line of Te Au O Tonga, counted from 1858, when enwiki dates the establishment of the kingdom under the mission law codes; Makea Takau (1871–1911) was recognised as "Queen of Rarotonga" abroad. Ends 1888 (I2 T1): a British protectorate was declared at Queen Makea Takau\'s request (1888), after a British Resident nominated by New Zealand had been given a veto over the acts of the ariki (1885). ',
                     'S3-G03-B2（S149），S147 C034（S149 D3 b）：特奥奥汤加之马凯阿系阿里基统治之拉罗汤加岛，自1858年起算，英文维基定是年依传教法典建立王国；马凯阿·塔考（1871—1911年）在海外被称为“拉罗汤加女王”。1888年终（I2 T1）：应女王马凯阿·塔考之请宣布为英国保护国（1888年），此前新西兰所提名之英国驻扎官已获否决阿里基法令之权（1885年）。'),
                    (T_A[0] + 'contemporary missionary and consular records.', T_A[1] + '同时代之传教与领事记录。')),
              [P(1858, 1888, 'Kingdom of Rarotonga', '拉罗汤加王国',
                 'The whole polity: from the establishment of the kingdom under the mission codes (1858): the reigns of the Makea ariki, Makea Takau\'s accession (1871), the British consul (1881) and Resident (1885), until the protectorate (1888).',
                 '全政权：自依传教法典建立王国（1858年）起：马凯阿诸阿里基之治，马凯阿·塔考即位（1871年），英国领事（1881年）与驻扎官（1885年），至保护国（1888年）止。')],
              'enwiki;ck_history', 'S3-G03-B2 (S149): S147 C034 added under D3 b')

# --- Ralik chiefdom (D4 b)
RAL = None
if not A4:
    RAL = add('ral', {'evidence_tier': 'A', 'present_day_codes': 'MHL', 'name_en': 'Ralik chiefdom', 'name_zh': '拉利克酋邦', 'founder_en': 'Kaibuke', 'founder_zh': '凯布克'},
              SPAN1(1855, 1885, 'circa', 'disputed', 'enwiki;hezel_marshalls',
                    ('S3-G03-B2 (S149), S147 C028 (S149 D4 b): the Ralik chain of the Marshall Islands under its paramount chief (iroijlaplap), who ruled the island iroij and took tribute with his fleets. Counted from c. 1855, when Kaibuke, iroijlaplap of Ralik, is first recorded (George Pierson, 1855); after his death (1863) the paramountcy was disputed between Kabua of Jaluit and Loeak. Ends 1885 (I2 T1): Kabua and the other chiefs signed the German protectorate treaty at Jaluit (15 October 1885). ',
                     'S3-G03-B2（S149），S147 C028（S149 D4 b）：马绍尔群岛拉利克列岛，由其最高酋长（伊罗伊拉普拉普）统治诸岛伊罗伊，以船队收贡。约自1855年起算，是年拉利克之伊罗伊拉普拉普凯布克首见记载（乔治·皮尔森，1855年）；其去世（1863年）后，最高首领之位为贾卢伊特之卡布阿与洛埃克所争。1885年终（I2 T1）：卡布阿与诸酋长于贾卢伊特签订德国保护条约（1885年10月15日）。'),
                    (T_A[0] + 'contemporary missionary and trading records.', T_A[1] + '同时代之传教与贸易记录。')),
              [P(1855, 1885, 'Ralik paramountcy', '拉利克最高酋领',
                 'The whole polity: from Kaibuke\'s rule (c. 1855): the mission at Ebon (1857), the succession dispute after Kaibuke\'s death (1863), the copra firms at Jaluit (1873), until the German protectorate (1885).',
                 '全政权：自凯布克之统治（约1855年）起：埃邦之传教站（1857年），凯布克去世后之继位之争（1863年），贾卢伊特之椰干公司（1873年），至德国保护（1885年）止。')],
              'enwiki;hezel_marshalls', 'S3-G03-B2 (S149): S147 C028 added under D4 b', region=MIC)
NEW = [x for x in (HUA, RAI, BOB, MAN, KOS, ABE, RAR, RAL) if x]
B2 = list(LEGACY9) + NEW

# ------------------------------------------------------------------ 2. names and polity fields
NAMES = [(SAU, 'alternative', 'Deleur', '德莱乌尔', '', '', 'Ancient name of Pohnpei, whence Sau Deleur, "lord of Deleur"', '波纳佩之古名，绍德雷尔意为“德莱乌尔之主”'),
         (KOS, 'alternative', 'Kusaie', '库赛埃', '', '', 'Name of the island in European and Japanese sources until 1977', '1977年以前欧洲与日本文献中之岛名'),
         (ABE, 'alternative', 'Kingdom of Abemama', '阿贝马马王国', '', '', 'Name in European sources', '欧洲文献中之名称'),
         (RAI, 'alternative', 'Kingdom of Raiatea', '赖阿特阿王国', '', '', 'Short form', '简称'),
         (NRU, 'alternative', 'Nauru', '瑙鲁', '', '', 'Short form', '简称'),
         (KIR, 'alternative', 'Kiribati', '基里巴斯', '', '', 'Short form', '简称'),
         (FSM, 'alternative', 'Micronesia', '密克罗尼西亚', '', '', 'Short form', '简称'),
         (MHL, 'alternative', 'Marshall Islands', '马绍尔群岛', '', '', 'Short form', '简称'),
         (PLW, 'alternative', 'Palau', '帕劳', '', '', 'Short form', '简称')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
# QIDs from the English Wikipedia API (prop=pageprops); the Cliopatria item for the FSM (Q3359409) differs and is noted in the crosswalk
for pid, en_, q in [(SAU, 'Saudeleur dynasty', 'Q1607505'), (TAH, 'Kingdom of Tahiti', 'Q3028514'), (COK, 'Cook Islands', 'Q26988'), (NRU, 'Nauru', 'Q697'),
                    (TUV, 'Tuvalu', 'Q672'), (KIR, 'Kiribati', 'Q710'), (FSM, 'Federated States of Micronesia', 'Q702'), (MHL, 'Marshall Islands', 'Q709'),
                    (PLW, 'Palau', 'Q695'), (BOB, 'Kingdom of Bora Bora', 'Q3446152'), (ABE, 'State of Abemama', 'Q132674848')] + \
                   ([(RAR, 'Kingdom of Rarotonga', 'Q2424187')] if RAR else []):
    d.set_polity(pid, enwiki=en_, wikidata=q, source=W)
# Huahine, Raiatea and Mangareva: enwiki has only the lists of monarchs (Wikidata items for lists); Kosrae only the state article: no enwiki set.

# ------------------------------------------------------------------ 3. spans (notes restated; nominal years in the standard form, v1.44)
d.set_span(SAU, 1, source='enwiki;rulers_micronesia',
           note_en='S3-G03-B2 (S149): the Saudeleur dynasty, the first government uniting Pohnpei, ruling from the megalithic centre of Nan Madol through the three divisions (wei) of the island, with tribute in kind and labour. Counted from c. 1100 (disputed): Pohnpeian tradition tells of the twin founders Olisihpa and Olosohpa, and the building of Nan Madol from c. 1180–1200 shows a centralised polity by then (I4 v1.16, clause 1). Tradition names Olosohpa and sixteen successors of the Dipwilap clan, none of them dated, so no ruler is listed (A.2). Ends c. 1628: the conquest by Isokelekel, who replaced the Saudeleur with the decentralised nahnmwarki chiefdoms (archaeological date; tradition places it in the 16th century; the five chiefdoms are recorded as not polities, R1 a). Evidence tier B (I4 v1.24): no written record before the Spanish sightings; oral tradition and archaeology.',
           note_zh='S3-G03-B2（S149）：绍德雷尔王朝，首个统一波纳佩岛之政权，自巨石中心南马都尔经全岛三大区（韦伊）统治，征收实物贡赋与劳役。约自1100年起算（有争议）：波纳佩传说记述双胞胎创立者奥利西帕与奥洛索帕，约1180—1200年起修建南马都尔表明其时已有集权政体（I4 v1.16第1款）。传说列出奥洛索帕及迪普维拉普氏族之十六位继承者，皆无年代，故不列君主（A.2）。约1628年终：伊索克莱克尔征服之，以分散之南姆瓦基酋邦取代绍德雷尔（考古年代；传说定于16世纪；五酋邦记为非政权，R1 a）。证据等级B（I4 v1.24）：西班牙人望见以前无文字记载；口述传统与考古。')
d.set_span(TAH, 1, source='enwiki;britannica_fpolynesia',
           note_en='S3-G03-B2 (S149): the Pōmare kingdom of Tahiti, Moʻorea, Mehetiʻa and Tetiʻaroa, with the Tuamotus and some of the Austral Islands as dependencies. Counted from 1788 (disputed; 1791 in other references), when Pōmare I, with British guns and the support of visiting captains, had united the chiefdoms of Tahiti; he abdicated in favour of his son Pōmare II (installed 13 February 1791) and acted as regent to his death (1803). Pōmare II, driven from Tahiti in December 1808, held Moʻorea and returned after the Battle of Te Feipī (12 November 1815): no gap (§3.3a). The Christian kingdom of the London Missionary Society, with the first written law (1819), is a phase. Ends 1842 (I2 T1): Queen Pōmare IV accepted a French protectorate (9 September 1842), enforced from 1843 and confirmed after the Franco-Tahitian War (1844–1847). Nominal end: 1880 (Pōmare V ceded Tahiti and its dependencies to France on 29 June 1880). Evidence tier A (I4 v1.24): contemporary records (Wallis 1767, Cook, the missionaries of the Duff from 1797).',
           note_zh='S3-G03-B2（S149）：波马雷王朝统治之塔希提王国，辖塔希提、莫雷阿、梅赫蒂亚与特蒂亚罗阿，土阿莫土与部分南方群岛为其属地。自1788年起算（有争议；另说1791年），时波马雷一世凭英国枪炮与来访船长之支持已统一塔希提诸酋邦；其让位于其子波马雷二世（1791年2月13日受立），任摄政至去世（1803年）。波马雷二世1808年12月被逐出塔希提，据守莫雷阿，1815年11月12日特费皮之战后返回：不构成中断（§3.3a）。伦敦传道会之基督教王国及首部成文法（1819年）为阶段。1842年终（I2 T1）：女王波马雷四世接受法国保护（1842年9月9日），1843年起实施，法塔战争（1844—1847年）后确认。名义终止：1880年（波马雷五世于1880年6月29日将塔希提及其属地让与法国）。证据等级A（I4 v1.24）：同时代记载（沃利斯1767年、库克、1797年起“达夫号”之传教士）。')
for pid, en, zh in [
        (COK, 'S3-G03-B2 (S149): the Cook Islands from the Kirk–Henry exchange of letters (1973), which affirmed that free association does not restrict its powers of self-government; in April 1973 it signed the agreement establishing the South Pacific Bureau for Economic Co-operation as a party separate from New Zealand, its first treaty in its own right. New Zealand acts in external affairs and defence on its behalf (agency, I2 v1.22 T1, S62); the UN Secretariat recognised its full treaty-making capacity in 1992, and the Joint Centenary Declaration (2001) confirmed that New Zealand acts only at its request (a phase). Nominal start: 1965 (self-government in free association with New Zealand, 4 August 1965). The monarch is the sovereign in right of New Zealand, represented by the King\'s Representative; the government type is recorded as constitutional monarchy, as Niue (S148). Before 1973 the British protectorate (1888–1901) and New Zealand\'s rule (1901–1973) (administrations, W10). Evidence tier A (I4 v1.24): contemporary records.',
         'S3-G03-B2（S149）：库克群岛，自1973年柯克—亨利换文起：换文确认自由联系不限制其自治权；1973年4月以独立于新西兰之缔约方签署《南太平洋经济合作局协定》，为其首个以自身名义缔结之条约。新西兰代其处理对外事务与防务（代理，I2 v1.22 T1，S62）；联合国秘书处于1992年承认其完全缔约能力，《百年联合宣言》（2001年）确认新西兰仅应其请求行事（阶段）。名义起始：1965年（1965年8月4日起与新西兰自由联系之自治）。君主为新西兰王国之君主，由国王代表代表之；政体记为君主立宪制，同纽埃（S148）。1973年以前为英国保护国（1888—1901年）与新西兰统治（1901—1973年）（管辖区，W10）。证据等级A（I4 v1.24）：同时代记载。'),
        (NRU, 'S3-G03-B2 (S149): the Republic of Nauru from independence (31 January 1968), a republic whose president, elected by Parliament, is head of state and of government (recorded as a presidential republic, Appendix B roles). The fall of Hammer DeRoburt (1989) and the opening of the Australian detention centre (2001) are phases. Before 1968 German rule (1888–1914), the Australian occupation and the mandate of the British Empire (1914–1947), the Japanese occupation (1942–1945) and the trust territory (1947–1968) (administrations, W10); the twelve clans had no paramount before 1888 (recorded, S147). Evidence tier A (I4 v1.24): contemporary records.',
         'S3-G03-B2（S149）：瑙鲁共和国，自独立（1968年1月31日）起，总统由议会选举，兼为国家元首与政府首脑（记为总统共和制，附录B之职位）。哈默·德罗伯特下台（1989年）与澳大利亚拘留中心之设立（2001年）为阶段。1968年以前为德国统治（1888—1914年）、澳大利亚占领与大英帝国委任统治（1914—1947年）、日本占领（1942—1945年）与托管领土（1947—1968年）（管辖区，W10）；1888年以前十二氏族无最高首领（已记录，S147）。证据等级A（I4 v1.24）：同时代记载。'),
        (TUV, 'S3-G03-B2 (S149): Tuvalu from independence (1 October 1978), a Commonwealth realm with a Governor-General and a Prime Minister responsible to Parliament. One phase: no change of government type or comparable turning point (the republican flag of 1995–1997 was reversed). Before 1978 the Gilbert and Ellice Islands (1892–1976) and the Colony of Tuvalu (1976–1978) (administrations, W10). Evidence tier A (I4 v1.24): contemporary records.',
         'S3-G03-B2（S149）：图瓦卢，自独立（1978年10月1日）起，为英联邦王国，设总督与向议会负责之总理。一个阶段：无政体变更或相当之转折点（1995—1997年之共和式国旗已撤回）。1978年以前为吉尔伯特和埃利斯群岛（1892—1976年）与图瓦卢殖民地（1976—1978年）（管辖区，W10）。证据等级A（I4 v1.24）：同时代记载。'),
        (KIR, 'S3-G03-B2 (S149): the Republic of Kiribati from independence (12 July 1979), whose president (Beretitenti) is elected by the people from candidates nominated by the House of Assembly and is head of state and of government. The presidency of Anote Tong (2003) is a phase. Before 1979 the Gilbert and Ellice Islands (protectorate 1892, colony 1916–1976), the Japanese occupation of the Gilberts (1941–1943) and the Gilbert Islands colony (1976–1979) (administrations, W10); the State of Abemama (c. 1840–1892) is a separate polity. Evidence tier A (I4 v1.24): contemporary records.',
         'S3-G03-B2（S149）：基里巴斯共和国，自独立（1979年7月12日）起，总统（贝雷蒂滕蒂）由人民自议会提名之候选人中选出，兼为国家元首与政府首脑。阿诺特·汤之总统任期（2003年）为阶段。1979年以前为吉尔伯特和埃利斯群岛（1892年保护国，1916—1976年殖民地）、日本占领吉尔伯特群岛（1941—1943年）与吉尔伯特群岛殖民地（1976—1979年）（管辖区，W10）；阿贝马马国（约1840—1892年）另为一政权。证据等级A（I4 v1.24）：同时代记载。'),
        (FSM, 'S3-G03-B2 (S149): the Federated States of Micronesia from the Compact of Free Association with the United States (3 November 1986), which ended the UN trusteeship for the FSM. Nominal start: 1979 (constitutional government of 10 May 1979 within the US-administered Trust Territory; sovereignty from 1986, I1/I2). Under the Compact the United States is responsible for defence; the FSM conducts its own foreign relations (UN member 1991). The amended Compact (in force 2004) is a phase. Capital Kolonia, Palikir from 1989. Before 1986 Spanish (1885–1899), German (1899–1914) and Japanese rule and the Trust Territory (administrations, W10); the Kingdom of Kosrae (c. 1800–1885) is a separate polity. Evidence tier A (I4 v1.24): contemporary records.',
         'S3-G03-B2（S149）：密克罗尼西亚联邦，自与美国之《自由联系条约》生效（1986年11月3日）、联合国托管终止起。名义起始：1979年（1979年5月10日在美国管理之托管领土内成立宪政政府；主权自1986年起，I1/I2）。依条约美国负责防务；联邦自主处理外交（1991年加入联合国）。修订之条约（2004年生效）为阶段。首都科洛尼亚，1989年起帕利基尔。1986年以前为西班牙（1885—1899年）、德国（1899—1914年）与日本统治及托管领土（管辖区，W10）；科斯雷王国（约1800—1885年）另为一政权。证据等级A（I4 v1.24）：同时代记载。'),
        (MHL, 'S3-G03-B2 (S149): the Republic of the Marshall Islands from the Compact of Free Association with the United States (21 October 1986). Nominal start: 1979 (constitution of 1 May 1979 within the Trust Territory; sovereignty from 1986, I1/I2). The president, elected by the Nitijela, is head of state and of government. The amended Compact (in force 2004) is a phase. Before 1986 the German protectorate (1885–1914), Japanese rule and the Trust Territory (administrations, W10); the paramount chiefs of the Ralik and Ratak chains are recorded (S149). Evidence tier A (I4 v1.24): contemporary records.',
         'S3-G03-B2（S149）：马绍尔群岛共和国，自与美国之《自由联系条约》生效（1986年10月21日）起。名义起始：1979年（1979年5月1日在托管领土内施行宪法；主权自1986年起，I1/I2）。总统由议会（尼蒂杰拉）选举，兼为国家元首与政府首脑。修订之条约（2004年生效）为阶段。1986年以前为德国保护国（1885—1914年）、日本统治与托管领土（管辖区，W10）；拉利克与拉塔克列岛之最高酋长已记录（S149）。证据等级A（I4 v1.24）：同时代记载。'),
        (PLW, 'S3-G03-B2 (S149): the Republic of Palau from the Compact of Free Association with the United States (1 October 1994), which ended the last UN trusteeship. Nominal start: 1981 (constitution of 1 January 1981 within the Trust Territory; sovereignty from 1994, I1/I2; presidents 1981–1993 not listed). A presidential republic. The move of the capital from Koror to Ngerulmud (7 October 2006) is a phase. Before 1994 Spanish (1885–1899), German (1899–1914) and Japanese rule and the Trust Territory (administrations, W10); the two village federations of Koror and Melekeok are recorded (S149). Evidence tier A (I4 v1.24): contemporary records.',
         'S3-G03-B2（S149）：帕劳共和国，自与美国之《自由联系条约》生效（1994年10月1日）、最后一块联合国托管领土终止起。名义起始：1981年（1981年1月1日在托管领土内施行宪法；主权自1994年起，I1/I2；1981—1993年诸总统不列）。总统共和制。首都自科罗尔迁至恩吉鲁穆德（2006年10月7日）为阶段。1994年以前为西班牙（1885—1899年）、德国（1899—1914年）与日本统治及托管领土（管辖区，W10）；科罗尔与梅莱凯奥克两村落联盟已记录（S149）。证据等级A（I4 v1.24）：同时代记载。')]:
    d.set_span(pid, 1, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(SAU, [P(1100, 1628, 'Saudeleur rule at Nan Madol', '南马都尔之绍德雷尔统治',
           'The whole polity (tier B, one phase: no datable boundary): from the founding of the dynasty by Olosohpa (c. 1100) and the building of Nan Madol: the division of the island into three wei under Mwohnmwei, the tribute of the districts and the cult of Nahn Sapwe, until the conquest by Isokelekel (c. 1628).',
           '全政权（B级，一个阶段：无可确定年代之分界）：自奥洛索帕建立王朝（约1100年）与修建南马都尔起：莫恩姆韦伊时全岛分为三韦伊，诸区之贡赋与纳恩萨普韦之祭祀，至伊索克莱克尔征服（约1628年）止。')],
   src='enwiki')
rp(TAH, [P(1788, 1815, 'Unification under Pōmare I and II', '波马雷一世与二世之统一',
           'From the unification of Tahiti by Pōmare I (1788): the accession of Pōmare II under his father\'s regency (1791), the London Missionary Society (1797), the rising of the chiefs and Pōmare II\'s exile on Moʻorea (1808), until the Battle of Te Feipī (1815).',
           '自波马雷一世统一塔希提（1788年）起：波马雷二世在其父摄政下即位（1791年），伦敦传道会（1797年），诸酋起事与波马雷二世流亡莫雷阿（1808年），至特费皮之战（1815年）止。'),
         P(1815, 1842, 'Christian kingdom', '基督教王国',
           'From the Battle of Te Feipī (1815): the conversion of the islands and the code of 1819, the reigns of Pōmare III and Pōmare IV, the Pritchard dispute and the expulsion of the Catholic missionaries, until the French protectorate (1842).',
           '自特费皮之战（1815年）起：诸岛改宗与1819年法典，波马雷三世与四世之治，普里查德之争与驱逐天主教传教士，至法国保护（1842年）止。')],
   src='enwiki;britannica_fpolynesia')
rp(COK, [P(1973, 2001, 'From free association to the Centenary Declaration', '自自由联系至百年宣言',
           'From the exchange of letters of 1973: the governments of Albert Henry, removed by the High Court for electoral bribery (1978), of Tom Davis and Geoffrey Henry, the financial crisis and public service cuts of 1996, until the Joint Centenary Declaration with New Zealand (2001).',
           '自1973年换文起：阿尔伯特·亨利之政府（1978年因贿选为高等法院免职），汤姆·戴维斯与杰弗里·亨利之政府，1996年财政危机与公职裁减，至与新西兰之《百年联合宣言》（2001年）止。'),
         P(2001, '', 'Since the Joint Centenary Declaration', '《百年联合宣言》以来',
           'From the Joint Centenary Declaration (2001), which confirmed that New Zealand acts for the Cook Islands only at its request: the governments of Jim Marurai, Henry Puna and Mark Brown, a growing foreign policy of its own and the dispute with New Zealand over the agreements with China (2025).',
           '自《百年联合宣言》（2001年）确认新西兰仅应库克群岛之请求代其行事起：吉姆·马鲁赖、亨利·普纳与马克·布朗之政府，日益独立之外交及与新西兰就同中国之协议之争（2025年）。')])
rp(NRU, [P(1968, 1989, 'Phosphate republic under DeRoburt', '德罗伯特治下之磷酸盐共和国',
           'From independence (1968): the Nauru Phosphate Corporation (1970) and the trust funds of the phosphate boom under Hammer DeRoburt, until his fall in a vote of no confidence and the case against Australia at the International Court (1989).',
           '自独立（1968年）起：瑙鲁磷酸盐公司（1970年）与磷酸盐繁荣下之信托基金，由哈默·德罗伯特主政，至其在不信任投票中下台与对澳大利亚之国际法院诉讼（1989年）止。'),
         P(1989, 2001, 'From DeRoburt\'s fall to the detention centre', '自德罗伯特下台至拘留中心',
           'From the election of Kenas Aroi (1989): frequent changes of president, the settlement with Australia (1993) and the exhaustion of the phosphate and trust funds, until the opening of the Australian detention centre (2001).',
           '自凯纳斯·阿罗伊当选（1989年）起：总统频繁更替，与澳大利亚和解（1993年），磷酸盐与信托基金之枯竭，至澳大利亚拘留中心之设立（2001年）止。'),
         P(2001, '', 'Since the Pacific Solution', '“太平洋方案”以来',
           'From the opening of the Nauru Regional Processing Centre under Australia\'s Pacific Solution (2001): the financial collapse of the 2000s, the reforms of Marcus Stephen, the reopening of the centre (2012) and the governments of Baron Waqa and David Adeang.',
           '自澳大利亚“太平洋方案”下瑙鲁区域处理中心之设立（2001年）起：21世纪00年代之财政崩溃，马库斯·斯蒂芬之改革，该中心重开（2012年）与巴伦·瓦卡、戴维·阿迪昂之政府。')])
rp(TUV, [P(1978, '', 'Independent Tuvalu', '独立之图瓦卢',
           'The whole polity: from independence (1978): the Tuvalu Trust Fund (1987), the republican flag of 1995–1997, UN membership (2000), the threat of rising seas, Cyclone Pam (2015) and the Falepili Union with Australia (2024).',
           '全政权：自独立（1978年）起：图瓦卢信托基金（1987年），1995—1997年之共和式国旗，加入联合国（2000年），海平面上升之威胁，帕姆飓风（2015年）与同澳大利亚之法莱皮利联盟（2024年）。')])
rp(KIR, [P(1979, 2003, 'From independence to Anote Tong', '自独立至阿诺特·汤',
           'From independence (1979): the governments of Ieremia Tabai, Teatao Teannaki and Teburoro Tito, the move of the date line (1995), until the election of Anote Tong (2003).',
           '自独立（1979年）起：耶雷米亚·塔巴伊、蒂阿陶·蒂安纳基与特布罗罗·蒂托之政府，国际日期变更线之东移（1995年），至阿诺特·汤当选（2003年）止。'),
         P(2003, '', 'Since Anote Tong', '阿诺特·汤以来',
           'From the election of Anote Tong (2003): relations with Taiwan (2003–2019), climate diplomacy and the land bought in Fiji (2014), the presidency of Taneti Maamau and the switch to China (2019).',
           '自阿诺特·汤当选（2003年）起：与台湾之关系（2003—2019年），气候外交与在斐济购地（2014年），塔内希·马茂之总统任期与转向中国（2019年）。')])
for pid in (FSM, MHL):
    rp(pid, [P(1986, 2004, 'First Compact of Free Association', '首个自由联系条约',
               'From the Compact of Free Association (1986): the first fifteen years of US grants and services, UN membership (1991), until the amended Compact took effect (2004).' if pid == FSM else
               'From the Compact of Free Association (1986): US grants and the Kwajalein missile range, the nuclear claims of the Bikini and Enewetak people, UN membership (1991), until the amended Compact took effect (2004).',
               '自《自由联系条约》（1986年）起：美国援款与服务之最初十五年，加入联合国（1991年），至修订之条约生效（2004年）止。' if pid == FSM else
               '自《自由联系条约》（1986年）起：美国援款与夸贾林导弹靶场，比基尼与埃尼威托克居民之核赔偿要求，加入联合国（1991年），至修订之条约生效（2004年）止。'),
             P(2004, '', 'Amended Compact', '修订之自由联系条约',
               'From the amended Compact (in force 2004): trust funds and sector grants under joint management, emigration to the United States, the presidencies of Manny Mori, Peter Christian, David Panuelo and Wesley Simina, and the third Compact agreements (2023).' if pid == FSM else
               'From the amended Compact (in force 2004): the trust fund and the Kwajalein lease to 2066, climate threats and emigration, the presidencies of Kessai Note to Hilda Heine, and the third Compact agreements (2023).',
               '自修订之条约（2004年生效）起：共同管理下之信托基金与分项援款，移居美国，曼尼·莫里、彼得·克里斯琴、戴维·帕努埃洛与韦斯利·西米纳之总统任期，及第三次条约协议（2023年）。' if pid == FSM else
               '自修订之条约（2004年生效）起：信托基金与租借夸贾林至2066年，气候威胁与移民，凯赛·诺特至希尔达·海涅之总统任期，及第三次条约协议（2023年）。')])
rp(PLW, [P(1994, 2006, 'Independence with Koror as capital', '以科罗尔为首都之独立时期',
           'From the Compact of Free Association (1994): the presidencies of Kuniwo Nakamura and Thomas Remengesau Jr., the collapse of the Koror–Babeldaob Bridge (1996) and its replacement, until the move of the capital to Ngerulmud (2006).',
           '自《自由联系条约》（1994年）起：中村国雄与小托马斯·雷门格绍之总统任期，科罗尔—巴伯尔道布大桥坍塌（1996年）与重建，至首都迁往恩吉鲁穆德（2006年）止。'),
         P(2006, '', 'Since the move to Ngerulmud', '迁都恩吉鲁穆德以来',
           'From the move of the capital to Ngerulmud (2006): the Compact review agreement (2010), the Palau National Marine Sanctuary (2015), tourism and its collapse in the pandemic, and the presidency of Surangel Whipps Jr.',
           '自首都迁往恩吉鲁穆德（2006年）起：条约审查协议（2010年），帕劳国家海洋保护区（2015年），旅游业及其在疫情中之崩落，小苏朗格尔·惠普斯之总统任期。')])
for pid in NEW:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 5. RULERS (enwiki lists, checked row by row; Chinese names from zhwiki
#    langlinks where they exist and follow PRC usage, otherwise the legacy or batch transliterations)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGACY9}
USED = set()
def R(pid, rid, en, zh, s, e, title, role, *, sp='', ep='', cert='certain', x_en='', x_zh='', acting=False, alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='true' if acting else 'false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
        assert r['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def X_(rid, why):
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
MON, HOG, HOS, REG, GG, RIV = 'monarch', 'head_of_government', 'head_of_state', 'regent', 'governor_general', 'rival_claimant'
KING, QUEEN, PRES, PM, PREM = 'title.king', 'title.queen', 'title.president', 'title.prime_minister', 'title.premier'
AR, ARF, ARI = 'title.arii_rahi', 'title.arii_rahi_f', 'title.arii'

# --- Kingdom of Tahiti (enwiki "Kingdom of Tahiti", "Pōmare II")
LT = ('enwiki "Kingdom of Tahiti"', '英文维基“塔希提王国”')
R(TAH, 'R016646', 'Pōmare I', '波马雷一世', 1788, 1791, KING, MON, x_en='united Tahiti by 1788; abdicated in favour of his son (installed 13 February 1791)', x_zh='1788年前统一塔希提；让位于其子（1791年2月13日受立）', lst=LT)
R(TAH, '', 'Pōmare I', '波马雷一世', 1791, 1803, 'title.regent', REG, x_en='regent for Pōmare II to his death (1803)', x_zh='为波马雷二世摄政至其去世（1803年）', lst=LT)
R(TAH, 'R016647', 'Pōmare II', '波马雷二世', 1791, 1821, KING, MON, x_en='installed 13 February 1791, under his father\'s regency to 1803; driven from Tahiti in December 1808, held Moʻorea and returned after the Battle of Te Feipī (12 November 1815); died 7 December 1821', x_zh='1791年2月13日受立，至1803年由其父摄政；1808年12月被逐出塔希提，据守莫雷阿，1815年11月12日特费皮之战后返回；1821年12月7日卒', lst=LT)
R(TAH, 'R016649', 'Pōmare III', '波马雷三世', 1821, 1827, KING, MON, x_en='a child under a council of regency; died 8 January 1827', x_zh='幼主，由摄政会议辅政；1827年1月8日卒', lst=LT)
R(TAH, 'R016650', 'Pōmare IV', '波马雷四世', 1827, 1842, QUEEN, MON, x_en='queen 1827–1877; accepted the French protectorate (9 September 1842); clipped to the span', x_zh='1827—1877年在位为女王；接受法国保护（1842年9月9日）；截至时段', lst=LT)
# --- Cook Islands (enwiki "Prime Minister of the Cook Islands")
LC = ('enwiki "Prime Minister of the Cook Islands"', '英文维基“库克群岛总理”')
R(COK, 'R021828', 'Elizabeth II', '伊丽莎白二世', 1973, 2022, QUEEN, MON, x_en='Queen in right of New Zealand; reigned from 1952; clipped to the span', x_zh='新西兰王国之女王；1952年起在位；截至时段')
R(COK, 'R021840', 'Charles III', '查尔斯三世', 2022, '', KING, MON, x_en='King in right of New Zealand', x_zh='新西兰王国之国王')
for rid, en, zh, s, e, t, x_en, x_zh in [
        ('R021827', 'Albert Henry', '阿尔伯特·亨利', 1973, 1978, PREM, 'premier from 4 August 1965; removed on 25 July 1978 after the High Court voided the fly-in votes; clipped to the span', '1965年8月4日起任总理；1978年7月25日高等法院宣布空运选票无效后去职；截至时段'),
        ('R021829', 'Tom Davis', '汤姆·戴维斯', 1978, 1981, PREM, 'from 25 July 1978; the office renamed Prime Minister in 1981', '1978年7月25日起；该职1981年改称首相'),
        ('R024255', 'Tom Davis', '汤姆·戴维斯', 1981, 1983, PM, 'to 13 April 1983', '至1983年4月13日'),
        ('R021830', 'Geoffrey Henry', '杰弗里·亨利', 1983, 1983, PM, '13 April – 16 November 1983', '1983年4月13日—11月16日'),
        ('R021831', 'Tom Davis', '汤姆·戴维斯', 1983, 1987, PM, '16 November 1983 – 29 July 1987', '1983年11月16日—1987年7月29日'),
        ('R021832', 'Pupuke Robati', '普普克·罗巴蒂', 1987, 1989, PM, '', ''),
        ('R021833', 'Geoffrey Henry', '杰弗里·亨利', 1989, 1999, PM, '', ''),
        ('R021834', 'Joe Williams', '乔·威廉姆斯', 1999, 1999, PM, '29 July – 18 November 1999', '1999年7月29日—11月18日'),
        ('R021835', 'Terepai Maoate', '特雷派·毛阿特', 1999, 2002, PM, '', ''),
        ('R021836', 'Robert Woonton', '罗伯特·伍恩顿', 2002, 2004, PM, '', ''),
        ('R021837', 'Jim Marurai', '吉姆·马鲁拉伊', 2004, 2010, PM, '', ''),
        ('R021838', 'Henry Puna', '亨利·普纳', 2010, 2020, PM, '', ''),
        ('R021839', 'Mark Brown', '马克·布朗', 2020, '', PM, 'from 1 October 2020', '2020年10月1日起')]:
    R(COK, rid, en, zh, s, e, t, HOG, x_en=x_en, x_zh=x_zh, lst=LC)
# --- Nauru (enwiki "President of Nauru"): presidents elected by Parliament, every tenure recorded (none acting)
LN = ('enwiki "President of Nauru"', '英文维基“瑙鲁总统”')
for rid, en, zh, s, e, x_en, x_zh in [
        ('R021968', 'Hammer DeRoburt', '哈默·德罗伯特', 1968, 1976, 'head of the Council of State from independence; president from 17 May 1968', '自独立起任国务委员会首脑；1968年5月17日起任总统'),
        ('R021969', 'Bernard Dowiyogo', '伯纳德·多威约戈', 1976, 1978, '', ''),
        ('R021970', 'Lagumot Harris', '拉古莫特·哈里斯', 1978, 1978, '19 April – 15 May 1978 (26 days)', '1978年4月19日—5月15日（26天）'),
        ('R021971', 'Hammer DeRoburt', '哈默·德罗伯特', 1978, 1986, '', ''),
        ('R021972', 'Kennan Adeang', '肯南·阿迪昂', 1986, 1986, '17 September – 1 October 1986', '1986年9月17日—10月1日'),
        ('R021973', 'Hammer DeRoburt', '哈默·德罗伯特', 1986, 1986, '1 October – 12 December 1986', '1986年10月1日—12月12日'),
        ('R021974', 'Kennan Adeang', '肯南·阿迪昂', 1986, 1986, '12–22 December 1986', '1986年12月12—22日'),
        ('R021975', 'Hammer DeRoburt', '哈默·德罗伯特', 1986, 1989, 'to 17 August 1989 (vote of no confidence)', '至1989年8月17日（不信任投票）'),
        ('R021976', 'Kenas Aroi', '凯纳斯·阿罗伊', 1989, 1989, '17 August – 12 December 1989', '1989年8月17日—12月12日'),
        ('R021977', 'Bernard Dowiyogo', '伯纳德·多威约戈', 1989, 1995, '', ''),
        ('R021978', 'Lagumot Harris', '拉古莫特·哈里斯', 1995, 1996, '', ''),
        ('R021979', 'Bernard Dowiyogo', '伯纳德·多威约戈', 1996, 1996, '11–26 November 1996', '1996年11月11—26日'),
        ('R021980', 'Kennan Adeang', '肯南·阿迪昂', 1996, 1996, '26 November – 19 December 1996', '1996年11月26日—12月19日'),
        ('R021981', 'Ruben Kun', '鲁本·昆', 1996, 1997, '', ''),
        ('R021982', 'Kinza Clodumar', '金扎·克洛杜马尔', 1997, 1998, '', ''),
        ('R021983', 'Bernard Dowiyogo', '伯纳德·多威约戈', 1998, 1999, '', ''),
        ('R021984', 'René Harris', '勒内·哈里斯', 1999, 2000, '', ''),
        ('R021985', 'Bernard Dowiyogo', '伯纳德·多威约戈', 2000, 2001, '', ''),
        ('R021986', 'René Harris', '勒内·哈里斯', 2001, 2003, 'to 9 January 2003', '至2003年1月9日'),
        ('R021987', 'Bernard Dowiyogo', '伯纳德·多威约戈', 2003, 2003, '9 January – 9 March 2003 (died in office); René Harris\'s one-day return of 17–18 January 2003 is not recorded (A.3)', '2003年1月9日—3月9日（卒于任上）；勒内·哈里斯2003年1月17—18日之一日复任不记（A.3）'),
        ('R021988', 'Derog Gioura', '德罗格·吉奥拉', 2003, 2003, '10 March – 29 May 2003', '2003年3月10日—5月29日'),
        ('R021989', 'Ludwig Scotty', '路德维希·斯科蒂', 2003, 2003, '29 May – 8 August 2003', '2003年5月29日—8月8日'),
        ('R021990', 'René Harris', '勒内·哈里斯', 2003, 2004, '', ''),
        ('R021991', 'Ludwig Scotty', '路德维希·斯科蒂', 2004, 2007, '', ''),
        ('R021992', 'Marcus Stephen', '马库斯·斯蒂芬', 2007, 2011, '', ''),
        ('R021993', 'Freddie Pitcher', '弗雷迪·皮彻', 2011, 2011, '10–15 November 2011', '2011年11月10—15日'),
        ('R021994', 'Sprent Dabwido', '斯普伦特·达布维多', 2011, 2013, '', ''),
        ('R021995', 'Baron Waqa', '巴伦·瓦卡', 2013, 2019, '', ''),
        ('R021996', 'Lionel Aingimea', '莱昂内尔·阿英吉梅亚', 2019, 2022, '', ''),
        ('R021997', 'Russ Kun', '拉斯·昆', 2022, 2023, '', ''),
        ('R021998', 'David Adeang', '戴维·阿迪昂', 2023, '', 'from 30 October 2023', '2023年10月30日起')]:
    R(NRU, rid, en, zh, s, e, PRES, HOS, x_en=x_en, x_zh=x_zh, lst=LN)
# --- Tuvalu (enwiki "Prime Minister of Tuvalu", "Governor-General of Tuvalu")
LTP = ('enwiki "Prime Minister of Tuvalu"', '英文维基“图瓦卢总理”')
LTG = ('enwiki "Governor-General of Tuvalu"', '英文维基“图瓦卢总督”')
R(TUV, 'R022505', 'Elizabeth II', '伊丽莎白二世', 1978, 2022, QUEEN, MON, x_en='reigned from 1952; clipped to the span', x_zh='1952年起在位；截至时段')
R(TUV, 'R022533', 'Charles III', '查尔斯三世', 2022, '', KING, MON)
for rid, en, zh, s, e, act, x_en, x_zh in [
        ('R022503', 'Toaripi Lauti', '托阿利皮·劳蒂', 1978, 1981, False, 'chief minister from 1975; clipped to the span', '1975年起任首席部长；截至时段'),
        ('R022506', 'Tomasi Puapua', '托马西·普阿普阿', 1981, 1989, False, '', ''), ('R022508', 'Bikenibeu Paeniu', '比肯尼贝乌·帕埃纽', 1989, 1993, False, '', ''),
        ('R022511', 'Kamuta Latasi', '卡穆塔·拉塔西', 1993, 1996, False, '', ''), ('R022513', 'Bikenibeu Paeniu', '比肯尼贝乌·帕埃纽', 1996, 1999, False, '', ''),
        ('R022515', 'Ionatana Ionatana', '伊奥纳塔纳·伊奥纳塔纳', 1999, 2000, False, 'died in office (8 December 2000)', '卒于任上（2000年12月8日）'),
        ('R022516', 'Lagitupu Tuilimu', '拉吉图普·图伊利穆', 2000, 2001, True, 'acting, 8 December 2000 – 24 February 2001 (78 days)', '代理，2000年12月8日—2001年2月24日（78天）'),
        ('R022517', 'Faimalaga Luka', '法伊马拉加·卢卡', 2001, 2001, False, '24 February – 14 December 2001', '2001年2月24日—12月14日'),
        ('R022518', 'Koloa Talake', '科洛阿·塔拉克', 2001, 2002, False, '', ''), ('R022519', 'Saufatu Sopoanga', '索法图·索波安加', 2002, 2004, False, '', ''),
        ('R022521', 'Maatia Toafa', '马蒂亚·托阿法', 2004, 2006, False, '', ''), ('R022523', 'Apisai Ielemia', '阿皮赛·伊莱米亚', 2006, 2010, False, '', ''),
        ('R022525', 'Maatia Toafa', '马蒂亚·托阿法', 2010, 2010, False, '29 September – 24 December 2010', '2010年9月29日—12月24日'),
        ('R022526', 'Willy Telavi', '威利·特拉维', 2010, 2013, False, '', ''), ('R022528', 'Enele Sopoaga', '埃内莱·索波阿加', 2013, 2019, False, '', ''),
        ('R022530', 'Kausea Natano', '考塞阿·纳塔诺', 2019, 2024, False, '', ''), ('R022534', 'Feleti Teo', '费莱蒂·特奥', 2024, '', False, 'from 26 February 2024', '2024年2月26日起')]:
    R(TUV, rid, en, zh, s, e, PM, HOG, acting=act, x_en=x_en, x_zh=x_zh, lst=LTP)
for rid, en, zh, s, e, act, x_en, x_zh in [
        ('R022504', 'Fiatau Penitala Teo', '菲亚陶·佩尼塔拉·特奥', 1978, 1986, False, '', ''), ('R022507', 'Tupua Leupena', '图普阿·莱乌佩纳', 1986, 1990, False, '', ''),
        ('R022509', 'Toaripi Lauti', '托阿利皮·劳蒂', 1990, 1993, False, '', ''), ('R022510', 'Tomu Sione', '托穆·西奥内', 1993, 1994, False, '1 December 1993 – 21 June 1994', '1993年12月1日—1994年6月21日'),
        ('R022512', 'Tulaga Manuella', '图拉加·马努埃拉', 1994, 1998, False, '', ''), ('R022514', 'Tomasi Puapua', '托马西·普阿普阿', 1998, 2003, False, '', ''),
        ('R022520', 'Faimalaga Luka', '法伊马拉加·卢卡', 2003, 2005, False, '', ''), ('R022522', 'Filoimea Telito', '菲洛伊梅亚·特利托', 2005, 2010, False, '', ''),
        ('R022527', 'Iakoba Italeli', '伊亚科巴·伊塔莱利', 2010, 2019, False, '', ''),
        ('R022529', 'Teniku Talesi', '特尼库·塔莱西', 2019, 2021, True, 'acting Governor-General, 22 August 2019 – January 2021', '代理总督，2019年8月22日—2021年1月'),
        ('R022531', 'Samuelu Teo', '萨穆埃卢·特奥', 2021, 2021, True, 'acting Governor-General, January – 28 September 2021', '代理总督，2021年1月—9月28日'),
        ('R022532', 'Tofiga Vaevalu Falani', '托菲加·瓦埃瓦卢·法拉尼', 2021, 2026, False, '28 September 2021 – 30 September 2026', '2021年9月28日—2026年9月30日')]:
    R(TUV, rid, en, zh, s, e, 'title.governor_general', GG, acting=act, x_en=x_en, x_zh=x_zh, lst=LTG)
R(TUV, '', 'Temukisa Auina Penehuro Hauma', '特穆基萨·奥伊纳·佩内胡罗·豪马', 2026, '', 'title.governor_general', GG, x_en='from 30 September 2026', x_zh='2026年9月30日起', lst=LTG)
X_('R022524', 'Kamuta Latasi: acting Governor-General for 28 days (19 March – 16 April 2010), under a month (A.3)')
# --- Kiribati (enwiki "President of Kiribati")
LK = ('enwiki "President of Kiribati"', '英文维基“基里巴斯总统”')
for rid, en, zh, s, e, act, x_en, x_zh in [
        ('R022564', 'Ieremia Tabai', '耶雷米亚·塔巴伊', 1979, 1982, False, '', ''),
        ('R022565', 'Rota Onorio', '罗塔·奥诺里奥', 1982, 1983, True, 'acting, 10 December 1982 – 18 February 1983', '代理，1982年12月10日—1983年2月18日'),
        ('R022566', 'Ieremia Tabai', '耶雷米亚·塔巴伊', 1983, 1991, False, '', ''), ('R022567', 'Teatao Teannaki', '泰阿陶·蒂阿纳基', 1991, 1994, False, '', ''),
        ('R022569', 'Ata Teaotai', '阿塔·特奥陶泰', 1994, 1994, True, 'acting, 28 May – 1 October 1994 (Council of State)', '代理，1994年5月28日—10月1日（国务委员会）'),
        ('R022570', 'Teburoro Tito', '特布罗罗·蒂托', 1994, 2003, False, '', ''),
        ('R022571', 'Tion Otang', '蒂昂·奥唐', 2003, 2003, True, 'acting, 28 March – 10 July 2003 (Council of State)', '代理，2003年3月28日—7月10日（国务委员会）'),
        ('R022572', 'Anote Tong', '汤安诺', 2003, 2016, False, '', ''), ('R022573', 'Taneti Maamau', '塔内希·马茂', 2016, '', False, 'from 11 March 2016', '2016年3月11日起')]:
    R(KIR, rid, en, zh, s, e, PRES, HOS, acting=act, x_en=x_en, x_zh=x_zh, lst=LK)
X_('R022568', 'Tekiree Tamuera: acting president for 4 days (24–28 May 1994), under a month (A.3)')
# --- Federated States of Micronesia (enwiki "President of the Federated States of Micronesia")
LF = ('enwiki "President of the Federated States of Micronesia"', '英文维基“密克罗尼西亚联邦总统”')
for rid, en, zh, s, e, act, x_en, x_zh in [
        ('R022542', 'Tosiwo Nakayama', '中山利雄', 1986, 1987, False, 'president from 11 May 1979; clipped to the span', '1979年5月11日起任总统；截至时段'),
        ('R022543', 'John Haglelgam', '约翰·哈格勒尔加姆', 1987, 1991, False, '', ''), ('R022544', 'Bailey Olter', '贝利·奥尔特', 1991, 1996, False, 'incapacitated by a stroke; to 8 November 1996', '因中风失能；至1996年11月8日'),
        ('R022545', 'Jacob Nena', '雅各布·内纳', 1996, 1997, True, 'acting, 8 November 1996 – 8 May 1997', '代理，1996年11月8日—1997年5月8日')]:
    R(FSM, rid, en, zh, s, e, PRES, HOS, acting=act, x_en=x_en, x_zh=x_zh, lst=LF)
R(FSM, '', 'Jacob Nena', '雅各布·内纳', 1997, 1999, PRES, HOS, x_en='president, 8 May 1997 – 11 May 1999', x_zh='总统，1997年5月8日—1999年5月11日', lst=LF)
for rid, en, zh, s, e in [('R022546', 'Leo Falcam', '利奥·法尔坎', 1999, 2003), ('R022547', 'Joseph Urusemal', '约瑟夫·乌鲁塞马尔', 2003, 2007),
                          ('R022548', 'Manny Mori', '曼尼·莫里', 2007, 2015), ('R022549', 'Peter Christian', '彼得·克里斯琴', 2015, 2019),
                          ('R022550', 'David Panuelo', '戴维·帕努埃洛', 2019, 2023), ('R022551', 'Wesley Simina', '韦斯利·西米纳', 2023, '')]:
    R(FSM, rid, en, zh, s, e, PRES, HOS, alt_en='Peter M. Christian' if rid == 'R022549' else '', alt_zh='彼得·M·克里斯琴' if rid == 'R022549' else '', lst=LF)
# --- Marshall Islands (enwiki "President of the Marshall Islands")
LM = ('enwiki "President of the Marshall Islands"', '英文维基“马绍尔群岛总统”')
for rid, en, zh, s, e, x_en, x_zh in [
        ('R022723', 'Amata Kabua', '阿马塔·卡布阿', 1986, 1996, 'president from 17 November 1979; died in office (20 December 1996); clipped to the span', '1979年11月17日起任总统；卒于任上（1996年12月20日）；截至时段'),
        ('R022725', 'Imata Kabua', '伊马塔·卡布阿', 1997, 2000, '', ''), ('R022726', 'Kessai Note', '凯赛·诺特', 2000, 2008, '', ''),
        ('R022727', 'Litokwa Tomeing', '利托夸·托梅因', 2008, 2009, 'removed by a vote of no confidence (21 October 2009)', '因不信任投票去职（2009年10月21日）'),
        ('R022729', 'Jurelang Zedkaia', '朱雷朗·泽德凯亚', 2009, 2012, '', ''), ('R022730', 'Christopher Loeak', '克里斯托弗·洛埃克', 2012, 2016, '', ''),
        ('R022731', 'Casten Nemra', '卡斯滕·内姆拉', 2016, 2016, '11–28 January 2016, removed by a vote of no confidence', '2016年1月11—28日，因不信任投票去职'),
        ('R022732', 'Hilda Heine', '希尔达·海因', 2016, 2020, '', ''), ('R022733', 'David Kabua', '戴维·卡布阿', 2020, 2024, '', ''),
        ('R022734', 'Hilda Heine', '希尔达·海因', 2024, '', 'from 3 January 2024', '2024年1月3日起')]:
    R(MHL, rid, en, zh, s, e, PRES, HOS, x_en=x_en, x_zh=x_zh, lst=LM)
X_('R022724', 'Kunio Lemari: acting president for 25 days (20 December 1996 – 14 January 1997), under a month (A.3)')
X_('R022728', 'Ruben Zackhras: acting president for 12 days (21 October – 2 November 2009), under a month (A.3)')
# --- Palau (enwiki "President of Palau")
LP = ('enwiki "President of Palau"', '英文维基“帕劳总统”')
for rid, en, zh, s, e, x_en, x_zh in [
        ('R022685', 'Kuniwo Nakamura', '中村国雄', 1994, 2001, 'president from 1 January 1993; clipped to the span', '1993年1月1日起任总统；截至时段'),
        ('R022686', 'Thomas Remengesau Jr.', '小托马斯·雷门格绍', 2001, 2009, '', ''), ('R022687', 'Johnson Toribiong', '陶瑞宾', 2009, 2013, '', ''),
        ('R022688', 'Thomas Remengesau Jr.', '小托马斯·雷门格绍', 2013, 2021, '', ''), ('R022689', 'Surangel Whipps Jr.', '小苏朗格尔·惠普斯', 2021, '', 'from 21 January 2021', '2021年1月21日起')]:
    R(PLW, rid, en, zh, s, e, PRES, HOS, x_en=x_en, x_zh=x_zh, lst=LP)
LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT
# --- Kingdom of Huahine (enwiki "List of monarchs of Huahine")
LH = ('enwiki "List of monarchs of Huahine"', '英文维基“华希尼君主列表”')
for en, zh, s, e, t, role, sp, cert, x_en, x_zh in [
        ('Tehaʻapapa I', '特哈阿帕帕一世', 1760, 1790, ARF, MON, 'circa', 'probable', 'de facto paramount ruler; Cook found the boy Teriʻitaria I as ariʻi rahi under the regent Ori in 1769–1777', '事实上之最高统治者；库克1769—1777年见幼童特里伊塔里亚一世为阿里伊拉希、由摄政奥里辅佐'),
        ('Teriʻitaria I', '特里伊塔里亚一世', 1790, 1793, AR, MON, '', 'probable', 'succeeded his mother in 1790 (or earlier as a minor under Ori); deposed by his half-brother (1793)', '1790年继其母（或更早幼年由奥里辅佐）；为其异母弟所废（1793年）'),
        ('Tenania', '特纳尼亚', 1793, 1810, AR, MON, '', 'probable', '', ''),
        ('Mahine Teheiura', '马希内·特黑乌拉', 1810, 1815, AR, MON, '', 'probable', 'abdicated for his niece Teriʻitaria II', '让位于其侄女特里伊塔里亚二世'),
        ('Teriʻitaria II', '特里伊塔里亚二世', 1815, 1852, QUEEN, MON, '', 'certain', 'defeated the French landing at Maeva (18–19 January 1846); deposed in a civil war (26 December 1851, effective 5 January 1852)', '于马埃瓦击退法军登陆（1846年1月18—19日）；在内战中被废（1851年12月26日，1852年1月5日生效）'),
        ('Ariʻimate', '阿里伊马特', 1852, 1868, KING, MON, '', 'certain', 'deposed in a civil war (8 July 1868)', '在内战中被废（1868年7月8日）'),
        ('Tehaʻapapa II', '特哈阿帕帕二世', 1868, LEE_END['hua'] if A2 else 1893, QUEEN, MON, '', 'certain', ('reigned to 1893; clipped to the span' if A2 else 'died 28 May 1893'), ('在位至1893年；截至时段' if A2 else '1893年5月28日卒')),
        ('Marama', '马拉马', 1884, LEE_END['hua'], 'title.regent', REG, '', 'certain', 'regent for his mother and his daughter, also prime minister (faʻaterehau)' + ('; to 1895, clipped to the span' if A2 else ''), '为其母与其女摄政，兼任首相（法阿特雷豪）' + ('；至1895年，截至时段' if A2 else ''))]:
    R(HUA, '', en, zh, s, e, t, role, sp=sp, cert=cert, x_en=x_en, x_zh=x_zh, lst=LH)
if not A2:
    R(HUA, '', 'Teuhe', '特乌赫', 1888, 1890, QUEEN, RIV, x_en='queen of the rebel government against her mother; deposed and exiled (22 July 1890)', x_zh='反对其母之叛乱政府之女王；被废并流放（1890年7月22日）', lst=LH)
    R(HUA, '', 'Tehaʻapapa III', '特哈阿帕帕三世', 1893, 1895, QUEEN, MON, x_en='ceded the government to France (11 September 1895)', x_zh='将治权让与法国（1895年9月11日）', lst=LH)
# --- Kingdom of Raiatea and Tahaa (enwiki "List of monarchs of Raiatea", "Tamatoa III")
LR = ('enwiki "List of monarchs of Raiatea"', '英文维基“赖阿特阿君主列表”')
for en, zh, s, e, t, x_en, x_zh in [
        ('Tamatoa III', '塔马托阿三世', 1812, 1831, KING, 'chief of Opoa under Puni and Tapoa I; full sovereignty from Tapoa I\'s death (1812; the list gives 1820, the article 1816); died 10 July 1831', '先后于普尼与塔波阿一世之下为奥波阿酋长；塔波阿一世去世（1812年；列表作1820年，条目作1816年）后完全自主；1831年7月10日卒'),
        ('Tamatoa IV', '塔马托阿四世', 1831, 1857, KING, 'deposed in 1853 and recalled; died 19 August 1857', '1853年被废后复位；1857年8月19日卒'),
        ('Tamatoa V', '塔马托阿五世', 1857, 1871, KING, 'deposed for the first time in 1858 and again on 8 February 1871', '1858年首次被废，1871年2月8日再废'),
        ('Tahitoe', '塔希托埃', 1871, 1881, KING, 'district governor raised to king; requested the French protectorate (9 April 1880) and was deposed by his subjects', '由区长立为国王；请为法国保护（1880年4月9日），为其臣民所废'),
        ('Tehauroa', '特豪罗阿', 1881, 1884, QUEEN, 'sought British protection under the Jarnac Convention; died 18 March 1884', '依《雅尔纳克公约》寻求英国保护；1884年3月18日卒'),
        ('Tamatoa VI', '塔马托阿六世', 1885, 1888, KING, 'from 25 January 1885; abdicated (1888) rather than serve the French', '1885年1月25日起；宁可退位（1888年）亦不为法国效力')]:
    R(RAI, '', en, zh, s, e, t, MON, cert='certain' if s > 1812 else 'probable', x_en=x_en, x_zh=x_zh, lst=LR)
if not A2:
    R(RAI, '', 'Tuarii', '图阿里伊', 1888, 1897, QUEEN, MON, x_en='queen of Teraupoʻo\'s resistance government at Avera; surrendered in January 1897', x_zh='特劳波奥在阿韦拉之抵抗政府之女王；1897年1月投降', lst=LR)
# --- Kingdom of Bora Bora (enwiki "Kingdom of Bora Bora", "List of monarchs of Bora Bora", "Tapoa I", "Uʻuru")
LB = ('enwiki "Kingdom of Bora Bora" and "List of monarchs of Bora Bora"', '英文维基“波拉波拉王国”及“波拉波拉君主列表”')
if A1:
    R(BOB, '', 'Puni', '普尼', 1763, 1786, AR, MON, sp='circa', ep='circa', cert='probable', alt_en='Teihotumataroa', alt_zh='特伊霍图马塔罗阿', x_en='ariʻi rahi of Bora Bora from his youth; conqueror of Tahaa and Raiatea (c. 1763), met by Cook in 1769 ("Opoony"); died c. 1786 (traditional date); clipped to the span', x_zh='自少年起为波拉波拉之阿里伊拉希；塔哈阿与赖阿特阿之征服者（约1763年），1769年库克见之（“奥普尼”）；约1786年卒（传统年代）；截至时段', lst=LB)
    R(BOB, '', 'Maevarua', '马埃瓦鲁阿', 1786, '', ARF, MON, sp='circa', ep='unknown', cert='probable', x_en='Puni\'s daughter, ruler of Bora Bora, Maupiti and Tupai after him; succeeded by Puni\'s great-granddaughter Teriʻimaevarua a Teʻaue before Tapoa I took the island', x_zh='普尼之女，其后统治波拉波拉、毛皮蒂与图派；塔波阿一世取该岛以前由普尼之曾孙女特里伊马埃瓦鲁阿·阿·特奥埃继之', lst=('enwiki "Uʻuru"', '英文维基“乌乌鲁”'))
    R(BOB, '', 'Tapoa I', '塔波阿一世', 1804, 1812, AR, MON, x_en='Puni\'s nephew, chief of Tahaa; took Raiatea and Tahaa (1800) and Bora Bora (December 1804); ruled from Raiatea; died September 1812 (the list gives 1778–1812)', x_zh='普尼之侄，塔哈阿酋长；取赖阿特阿与塔哈阿（1800年）及波拉波拉（1804年12月）；自赖阿特阿统治；1812年9月卒（列表作1778—1812年）', lst=LB)
for en, zh, s, e, t, x_en, x_zh, alt in [
        ('Maʻi III', '马伊三世', 1812, 1831, ARI, 'chief of Nunue; ruled the island jointly with Tefaʻaora I', '努努埃酋长；与特法阿奥拉一世共治该岛', ''),
        ('Tefaʻaora I', '特法阿奥拉一世', 1812, 1831, ARI, 'chief of Anau; ruled the island jointly with Maʻi III', '阿瑙酋长；与马伊三世共治该岛', ''),
        ('Tapoa II', '塔波阿二世', 1831, 1860, KING, 'Grand Chief of Tahaa, leader of the Mamaia alliance against Raiatea (1831); settled on Bora Bora as its ruler at the request of the Mai and Tefaʻaora clans; died 1860', '塔哈阿大酋长，马马伊亚联盟对赖阿特阿作战之首领（1831年）；应马伊与特法阿奥拉两氏族之请居波拉波拉为其统治者；1860年卒', ''),
        ('Teriʻimaevarua II', '特里伊马埃瓦鲁阿二世', 1860, 1873, QUEEN, 'adopted daughter of Tapoa II and Pōmare IV\'s daughter; crowned 30 July 1860', '塔波阿二世之养女、波马雷四世之女；1860年7月30日加冕', ''),
        ('Teriʻimaevarua III', '特里伊马埃瓦鲁阿三世', 1873, LEE_END['bob'], QUEEN, ('abdicated on 21 September 1895; clipped to the span' if A2 else 'abdicated on 21 September 1895'), ('1895年9月21日退位；截至时段' if A2 else '1895年9月21日退位'), '')]:
    R(BOB, '', en, zh, s, e, t, MON, cert='probable' if s < 1831 else 'certain', x_en=x_en, x_zh=x_zh, lst=LB)
# --- Kingdom of Mangareva (enwiki "List of monarchs of Mangareva", "Maputeoa", the regents' articles)
LMG = ('enwiki "List of monarchs of Mangareva"', '英文维基“芒阿雷瓦君主列表”')
AK = 'title.akariki'
R(MAN, '', 'Te Mateoa', '特马特奥阿', 1825, 1830, AK, MON, sp='floruit', ep='circa', cert='probable', alt_en='Mapurure', alt_zh='马普鲁雷', x_en='alive in 1825 (Beechey); died 1830 or 1832', x_zh='1825年在世（比奇）；卒于1830或1832年', lst=LMG)
R(MAN, '', 'Maputeoa', '马普特奥阿', 1830, 1857, AK, MON, alt_en='Gregorio I', alt_zh='格雷戈里奥一世', x_en='under the regency of his uncle Matua, the high priest, in his minority; baptised 25 August 1836; died 20 June 1857', x_zh='幼年由其叔大祭司马图阿摄政；1836年8月25日受洗；1857年6月20日卒', lst=LMG)
R(MAN, '', 'Joseph Gregorio II', '约瑟夫·格雷戈里奥二世', 1857, 1868, AK, MON, x_en='king at ten; died without issue (21 November 1868)', x_zh='十岁即位；1868年11月21日无嗣而卒', lst=LMG)
R(MAN, '', 'Maria Eutokia Toaputeitou', '玛丽亚·欧托基亚·托阿普特伊托乌', 1857, 1869, 'title.queen_regent', REG, x_en='regent for her son, then alone in the interregnum; died 27 August 1869', x_zh='为其子摄政，其后于空位期间独自摄政；1869年8月27日卒', lst=LMG)
R(MAN, '', 'Akakio Tematereikura', '阿卡基奥·特马特雷伊库拉', 1869, 1869, 'title.regent', REG, x_en='regent; died 24 August 1869', x_zh='摄政；1869年8月24日卒', lst=LMG)
R(MAN, '', 'Arone Teikatoara', '阿罗内·特伊卡托阿拉', 1869, 1871, 'title.regent', REG, x_en='regent 1869–1873; withdrew Maputeoa\'s protectorate request (1870) and signed the protectorate agreement (30 November 1871); clipped to the span', x_zh='1869—1873年摄政；撤回马普特奥阿之保护请求（1870年），签署保护协定（1871年11月30日）；截至时段', lst=('enwiki "Arone Teikatoara"', '英文维基“阿罗内·特伊卡托阿拉”'))
# --- Kingdom of Kosrae (Rulers.org and WorldStatesmen; Leeling after Cordy): kings dated in the sources; Likiak, Na I and Sru I undated (omitted, A.2)
LKO = ('Rulers.org "Federated States of Micronesia" (traditional polities); Leeling, "Outline of Kosraen History"', 'Rulers.org“密克罗尼西亚联邦”（传统政权）；利林《科斯雷历史大纲》')
TK = 'title.tokosra'
for en, zh, s, e, sp, ep, cert, x_en, x_zh in [
        ('Sa I', '萨一世', 1800, '', 'circa', 'unknown', 'probable', 'first king of the oral king lists; followed by Likiak and Na I (undated)', '口传王表之首王；其后为利基亚克与纳一世（无年代）'),
        ('Salik I', '萨利克一世', 1824, 1824, 'floruit', 'floruit', 'probable', 'king when Duperrey visited (1824), reported senile; Sru I followed (undated)', '迪佩雷来访时（1824年）在位，据称年老昏聩；其后为斯鲁一世（无年代）'),
        ('Sru II', '斯鲁二世', 1835, 1837, '', '', 'probable', 'called a usurper; deposed by Salik and his six sons (1837)', '被称为篡位者；为萨利克及其六子所废（1837年）'),
        ('Lepalik I', '莱帕利克一世', 1837, 1854, '', '', 'certain', '"Good King George", friendly to the whalers and the mission; died 1854', '“好国王乔治”，友待捕鲸者与传教团；1854年卒'),
        ('Sru III', '斯鲁三世', 1854, 1856, '', '', 'certain', 'son of Lepalik I; died September 1856', '莱帕利克一世之子；1856年9月卒'),
        ('Oa', '奥阿', 1856, 1858, '', '', 'certain', '', ''),
        ('Lepalik II', '莱帕利克二世', 1858, 1863, '', '', 'certain', '', ''),
        ('Salik II', '萨利克二世', 1863, 1874, '', '', 'certain', 'deposed at a meeting in October 1874', '1874年10月于会议中被废'),
        ('Sru IV', '斯鲁四世', 1874, 1880, '', '', 'certain', 'the first elected king, a supporter of the church', '首位选举之王，教会之支持者'),
        ('Sru V', '斯鲁五世', 1880, 1885, '', '', 'probable', 'reigned to 1888 (Rulers.org; Leeling names Sru I as elected in 1880); clipped to the span', '在位至1888年（Rulers.org；利林作1880年当选者为斯鲁一世）；截至时段')]:
    R(KOS, '', en, zh, s, e, TK, MON, sp=sp, ep=ep, cert=cert, x_en=x_en, x_zh=x_zh, src='rulers_micronesia;leeling_kosrae', lst=LKO)
# --- State of Abemama (enwiki "State of Abemama", "Baiteke", "Binoka"; WorldStatesmen "Kiribati")
LA = ('enwiki "State of Abemama"', '英文维基“阿贝马马国”')
UE = 'title.uea'
R(ABE, '', 'Tawaia', '塔瓦伊阿', 1840, 1850, UE, MON, sp='circa', ep='circa', cert='probable', alt_en='Tewaia', alt_zh='特瓦伊阿', x_en='son of Karotu, the first uea; first of the hereditary uea in the 1840s; a brief reign', x_zh='首任乌埃阿卡罗图之子；19世纪40年代首位世袭之乌埃阿；在位短暂', lst=LA)
R(ABE, '', 'Baiteke', '拜特克', 1850, 1878, UE, MON, sp='circa', cert='probable', alt_en='Tem Baiteke', alt_zh='特姆·拜特克', x_en='inaugurated shortly before the killing of the foreigners (1851); abdicated in favour of his son (1878)', x_zh='于诛杀外国人（1851年）前不久即位；让位于其子（1878年）', lst=('enwiki "Baiteke"', '英文维基“拜特克”'))
R(ABE, '', 'Binoka', '比诺卡', 1878, 1891, UE, MON, alt_en='Tem Binoka', alt_zh='特姆·比诺卡', x_en='died 10 November 1891', x_zh='1891年11月10日卒', lst=('enwiki "Binoka"', '英文维基“比诺卡”'))
R(ABE, '', 'Bauro', '包罗', 1891, 1892, UE, MON, alt_en='Paul Bauro I', alt_zh='保罗·包罗一世', x_en='Binoka\'s adopted son, about ten years old; proclaimed 15 May 1892 (WorldStatesmen)', x_zh='比诺卡之养子，约十岁；1892年5月15日宣布即位（WorldStatesmen）', src='enwiki;worldstatesmen_kiribati', lst=LA)
R(ABE, '', 'Timon', '蒂蒙', 1891, 1892, 'title.regent', REG, x_en='Binoka\'s brother, regent 10 November 1891 – 15 May 1892', x_zh='比诺卡之弟，1891年11月10日—1892年5月15日摄政', src='enwiki;worldstatesmen_kiribati', lst=LA)
# --- Kingdom of Rarotonga (D3 b; enwiki "Makea Takau Ariki")
if RAR:
    LRA = ('enwiki "Makea Takau Ariki"', '英文维基“马凯阿·塔考·阿里基”')
    for en, zh, s, e, t, x_en, x_zh in [('Makea Daniela', '马凯阿·达尼埃拉', 1858, 1866, 'title.ariki', 'ariki of Te Au O Tonga from 1857; died 1866; clipped to the span', '1857年起为特奥奥汤加之阿里基；1866年卒；截至时段'),
                                        ('Makea Abera', '马凯阿·阿贝拉', 1866, 1871, 'title.ariki', 'died 1871', '1871年卒'),
                                        ('Makea Takau', '马凯阿·塔考', 1871, 1888, 'title.ariki_f', 'reigned to 1911; clipped to the span', '在位至1911年；截至时段')]:
        R(RAR, '', en, zh, s, e, t, MON, x_en=x_en, x_zh=x_zh, lst=LRA)
# --- Ralik chiefdom (D4 b)
if RAL:
    LRL = ('enwiki "History of the Marshall Islands"', '英文维基“马绍尔群岛历史”')
    R(RAL, '', 'Kaibuke', '凯布克', 1855, 1863, 'title.iroijlaplap', MON, sp='floruit', cert='probable', x_en='met by George Pierson at Ailinglaplap (1855); died in the typhoid outbreak of 1863', x_zh='1855年乔治·皮尔森于艾林拉帕拉普见之；卒于1863年之伤寒疫情', src='enwiki;hezel_marshalls', lst=LRL)
    R(RAL, '', 'Kabua', '卡布阿', 1863, 1885, 'title.iroijlaplap', MON, cert='disputed', x_en='disputed successor of Kaibuke, at Jaluit; signed the German protectorate treaty (1885)', x_zh='凯布克之有争议继承者，居贾卢伊特；签订德国保护条约（1885年）', src='enwiki;hezel_marshalls', lst=LRL)
    R(RAL, '', 'Loeak', '洛埃克', 1863, 1885, 'title.iroijlaplap', RIV, cert='probable', x_en='rival claimant to the paramountcy', x_zh='最高首领之位之争夺者', src='enwiki;hezel_marshalls', lst=LRL)

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY9:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep='', share='', share_year=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep, share_pct=share, share_year=share_year).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def span_of(pid):
    s = d.spans(pid)[0]
    return int(s['start']), s['end'], s['start_precision']
ABS, CON, ELE, REALM, PRS = 'gov.mon.absolute', 'gov.mon.constitutional', 'gov.mon.elective', 'gov.mon.realm', 'gov.rep.presidential'
XN = 'rel.christianity'
# Saudeleur
att(SAU, 'government_type', ABS, '', 1100, 1628, 'true', 'Rule of one lord (Saudeleur) at Nan Madol over the three wei, with tribute and labour', '一主（绍德雷尔）自南马都尔统治三韦伊，征收贡赋与劳役', 'probable', W, 'circa')
att(SAU, 'capital', 'place.nan_madol', 'seat', 1100, 1628, 'true', 'The megalithic islet city of Nan Madol off Temwen Island', '泰蒙岛外巨石小岛城市南马都尔', 'probable', W, 'circa')
att(SAU, 'religion', 'rel.pohnpeian_animism', 'official', 1100, 1628, 'true', 'The cult of the thunder god Nahn Sapwe at Nan Madol, and the Saudeleur\'s own god Nahnisohn Sapw', '南马都尔之雷神纳恩萨普韦祭祀，及绍德雷尔自奉之神纳尼松萨普', '', W, 'circa')
att(SAU, 'language', 'lang.pohnpeian', 'official', 1100, 1628, 'true', 'Oral government', '口头施政', '', W, 'circa')
att(SAU, 'ethnic_group', 'eth.pohnpeian', 'ruling', 1100, 1628, 'true', 'Tradition makes the dynasty foreign in origin; ruling Pohnpeians in the references', '传说称王朝为外来；文献视为统治之波纳佩人', 'probable', W, 'circa')
# Tahiti
att(TAH, 'government_type', ABS, '', 1788, 1842, 'true', 'The Pōmare kings; from 1819 written laws and from 1824 a legislative assembly of chiefs beside the king', '波马雷诸王；1819年起有成文法，1824年起国王旁设酋长立法会议', 'probable', 'enwiki;britannica_fpolynesia')
att(TAH, 'capital', 'place.papeete', 'seat', 1788, 1842, 'true', 'The Pōmare residences at Pare (Arue) and Matavai, and from the 1820s Papeʻete; Pōmare II at Papetoai on Moʻorea in 1808–1815', '波马雷之居所在帕雷（阿鲁埃）与马塔瓦伊，19世纪20年代起在帕皮提；1808—1815年波马雷二世居莫雷阿之帕佩托艾', 'probable', W)
att(TAH, 'religion', 'rel.tahitian_polytheism', 'official', 1788, 1815, 'false', 'The cult of ʻOro, its marae and the arioi', '奥罗之祭祀、其马拉埃与阿里奥伊', '', W)
att(TAH, 'religion', 'rel.protestantism', 'official', 1815, 1842, 'true', 'The London Missionary Society\'s Christianity of the victors of Te Feipī; Pōmare II baptised 1819', '特费皮胜者所奉之伦敦传道会基督教；波马雷二世1819年受洗', '', W)
att(TAH, 'language', 'lang.tahitian', 'official', 1788, 1842, 'true', 'Written in the missionary alphabet from the 1810s (printing from 1817)', '19世纪10年代起以传教士字母书写（1817年起印刷）', '', W)
att(TAH, 'ethnic_group', 'eth.tahitian', 'ruling', 1788, 1842, 'true', '', '', '', W)
# Cook Islands
att(COK, 'government_type', CON, '', 1973, '', 'true', 'The sovereign in right of New Zealand, represented by the King\'s (Queen\'s) Representative; a prime minister responsible to Parliament', '新西兰王国之君主，由国王（女王）代表代表之；总理向议会负责', '', W)
att(COK, 'capital', 'place.avarua', 'seat', 1973, '', 'true', '', '', '', W)
att(COK, 'religion', XN, 'predominant', 1973, '', 'true', 'Mostly the Cook Islands Christian Church (Congregational), with Catholics, Latter-day Saints and Adventists', '多属库克群岛基督教会（公理宗），另有天主教、后期圣徒与复临派', 'probable', W)
att(COK, 'language', 'lang.english', 'official', 1973, '', 'true', 'English and, by the Te Reo Maori Act 2003, Cook Islands Māori', '英语，及依2003年《毛利语法》之库克群岛毛利语', '', W)
att(COK, 'language', 'lang.rarotongan', 'official', 2003, '', 'false', 'Te Reo Maori Act 2003', '2003年《毛利语法》', 'probable', W)
att(COK, 'ethnic_group', 'eth.cook_islands_maori', 'predominant', 1973, '', 'true', 'About 80% Cook Islands Māori (census of 2016)', '库克群岛毛利人约占80%（2016年人口普查）', 'probable', W, share='81', share_year='2016')
# Nauru
att(NRU, 'government_type', PRS, '', 1968, '', 'true', 'President elected by Parliament from its members, head of state and of government, removable by a vote of no confidence', '总统由议会自议员中选出，兼为国家元首与政府首脑，可因不信任投票去职', '', W)
att(NRU, 'capital', 'place.yaren', 'seat', 1968, '', 'true', 'No official capital; Parliament and the government offices in Yaren District', '无法定首都；议会与政府机关在亚伦区', '', W)
att(NRU, 'religion', XN, 'predominant', 1968, '', 'true', 'Nauru Congregational Church, Catholics and others', '瑙鲁公理会、天主教等', 'probable', W)
att(NRU, 'language', 'lang.nauruan', 'official', 1968, '', 'true', 'Nauruan the national language; English in government and commerce', '瑙鲁语为国语；政府与商业用英语', '', W)
att(NRU, 'language', 'lang.english', 'official', 1968, '', 'false', '', '', '', W)
att(NRU, 'ethnic_group', 'eth.nauruan', 'predominant', 1968, '', 'true', 'Nauruans over 80% of the population in recent censuses', '近年人口普查中瑙鲁人逾80%', 'probable', W)
# Tuvalu
att(TUV, 'government_type', REALM, '', 1978, '', 'true', 'Commonwealth realm: the British monarch, a Governor-General appointed on the government\'s advice, a prime minister elected by Parliament', '英联邦王国：英国君主，依政府建议任命之总督，议会选出之总理', '', W)
att(TUV, 'capital', 'place.funafuti', 'seat', 1978, '', 'true', '', '', '', W)
att(TUV, 'religion', XN, 'predominant', 1978, '', 'true', 'Mostly the Church of Tuvalu (Congregational)', '多属图瓦卢教会（公理宗）', 'probable', W)
att(TUV, 'language', 'lang.tuvaluan', 'official', 1978, '', 'true', 'Tuvaluan and English', '图瓦卢语与英语', '', W)
att(TUV, 'language', 'lang.english', 'official', 1978, '', 'false', '', '', '', W)
att(TUV, 'ethnic_group', 'eth.tuvaluan', 'predominant', 1978, '', 'true', '', '', 'probable', W)
# Kiribati
att(KIR, 'government_type', PRS, '', 1979, '', 'true', 'President (Beretitenti) elected by the people from candidates nominated by the House of Assembly, head of state and of government', '总统（贝雷蒂滕蒂）由人民自议会提名之候选人中选出，兼为国家元首与政府首脑', '', W)
att(KIR, 'capital', 'place.tarawa', 'seat', 1979, '', 'true', 'South Tarawa (Bairiki)', '南塔拉瓦（拜里基）', '', W)
att(KIR, 'religion', 'rel.catholicism', 'majority', 1979, '', 'true', 'Catholics over half; the Kiribati Uniting Church the second', '天主教徒逾半；基里巴斯联合教会次之', 'probable', W)
att(KIR, 'religion', 'rel.protestantism', 'major', 1979, '', 'false', '', '', 'probable', W)
att(KIR, 'language', 'lang.gilbertese', 'official', 1979, '', 'true', 'Gilbertese and English', '基里巴斯语与英语', '', W)
att(KIR, 'language', 'lang.english', 'official', 1979, '', 'false', '', '', '', W)
att(KIR, 'ethnic_group', 'eth.gilbertese', 'predominant', 1979, '', 'true', 'I-Kiribati over 95%', '基里巴斯人逾95%', 'probable', W)
# FSM
att(FSM, 'government_type', PRS, '', 1986, '', 'true', 'Federal republic; the president is elected by Congress from its at-large senators and is head of state and of government', '联邦共和国；总统由国会自其全州参议员中选出，兼为国家元首与政府首脑', '', W)
att(FSM, 'capital', 'place.kolonia', 'seat', 1986, 1989, 'false', '', '', '', W)
att(FSM, 'capital', 'place.palikir', 'seat', 1989, '', 'true', 'Palikir from 1989', '1989年起帕利基尔', '', W)
att(FSM, 'religion', 'rel.catholicism', 'majority', 1986, '', 'true', 'Catholics about half; Protestants most of the rest', '天主教徒约半；其余多为新教徒', 'probable', W)
att(FSM, 'religion', 'rel.protestantism', 'major', 1986, '', 'false', '', '', 'probable', W)
att(FSM, 'language', 'lang.english', 'official', 1986, '', 'true', 'English official; Chuukese, Pohnpeian, Kosraean, Yapese and others spoken', '英语为官方语言；通行丘克语、波纳佩语、科斯雷语、雅浦语等', '', W)
att(FSM, 'ethnic_group', 'eth.chuukese', 'major', 1986, '', 'true', 'Chuukese the largest group, near half', '丘克人为最大族群，近半', 'probable', W)
att(FSM, 'ethnic_group', 'eth.pohnpeian', 'major', 1986, '', 'false', 'About a quarter', '约四分之一', 'probable', W)
# Marshall Islands
att(MHL, 'government_type', PRS, '', 1986, '', 'true', 'President elected by the Nitijela from its members, head of state and of government; the Council of Iroij advises on custom', '总统由尼蒂杰拉自议员中选出，兼为国家元首与政府首脑；伊罗伊会议就习俗提供意见', '', W)
att(MHL, 'capital', 'place.majuro', 'seat', 1986, '', 'true', 'Delap-Uliga-Djarrit on Majuro Atoll', '马朱罗环礁之德拉普-乌利加-贾里特', '', W)
att(MHL, 'religion', 'rel.protestantism', 'majority', 1986, '', 'true', 'Mostly the United Church of Christ and the Assemblies of God', '多属基督联合会与神召会', 'probable', W)
att(MHL, 'language', 'lang.marshallese', 'official', 1986, '', 'true', 'Marshallese and English', '马绍尔语与英语', '', W)
att(MHL, 'language', 'lang.english', 'official', 1986, '', 'false', '', '', '', W)
att(MHL, 'ethnic_group', 'eth.marshallese', 'predominant', 1986, '', 'true', '', '', 'probable', W)
# Palau
att(PLW, 'government_type', PRS, '', 1994, '', 'true', 'Directly elected president; the Council of Chiefs advises on custom', '直选总统；酋长会议就习俗提供意见', '', W)
att(PLW, 'capital', 'place.koror', 'seat', 1994, 2006, 'false', '', '', '', W)
att(PLW, 'capital', 'place.ngerulmud', 'seat', 2006, '', 'true', 'Ngerulmud in Melekeok State from 7 October 2006', '2006年10月7日起梅莱凯奥克州之恩吉鲁穆德', '', W)
att(PLW, 'religion', 'rel.catholicism', 'major', 1994, '', 'true', 'Catholics under half; Protestants and the Modekngei movement', '天主教徒不及半数；另有新教徒与莫德克恩盖运动', 'probable', W)
att(PLW, 'language', 'lang.palauan', 'official', 1994, '', 'true', 'Palauan and English', '帕劳语与英语', '', W)
att(PLW, 'language', 'lang.english', 'official', 1994, '', 'false', '', '', '', W)
att(PLW, 'ethnic_group', 'eth.palauan', 'majority', 1994, '', 'true', 'Palauans about three quarters; Filipinos the largest minority', '帕劳人约四分之三；菲律宾人为最大少数', 'probable', W)
# Leeward kingdoms
for pid, seat, seat_n in [(HUA, 'place.fare_huahine', ('Fare; the old royal centre was at Maeva', '法雷；旧王室中心在马埃瓦')),
                          (RAI, 'place.uturoa', ('Uturoa, founded by Tamatoa III; the sacred centre of Opoa (Taputapuatea)', '塔马托阿三世所建之乌图罗阿；圣地奥波阿（塔普塔普阿泰阿）')),
                          (BOB, 'place.vaitape', ('Nunue (Vaitape) and Faʻanui on Bora Bora' + ('; Tapoa I resided on Raiatea (1800–1812)' if A1 else ''), '波拉波拉之努努埃（瓦伊塔佩）与法阿努伊' + ('；塔波阿一世居赖阿特阿（1800—1812年）' if A1 else '')))]:
    s0, e0, p0 = span_of(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', 'Ariʻi rahi and kings with the chiefs (raʻatira) and, from the 1820s, mission law codes and assemblies; royal power weakened by district governors after the 1850s', '阿里伊拉希与国王及诸酋长（拉阿蒂拉）；19世纪20年代起有传教法典与会议；19世纪50年代后王权为区长所削弱', 'probable', 'enwiki;britannica_fpolynesia', p0)
    att(pid, 'capital', seat, 'seat', s0, e0, 'true', seat_n[0], seat_n[1], 'probable', W, p0)
    cs = {HUA: 1818, RAI: 1816, BOB: 1816}[pid]
    if s0 < cs:
        att(pid, 'religion', 'rel.tahitian_polytheism', 'official', s0, cs, 'false', 'The cult of ʻOro (Taputapuatea on Raiatea)', '奥罗之祭祀（赖阿特阿之塔普塔普阿泰阿）', 'probable', W, p0)
    att(pid, 'religion', 'rel.protestantism', 'official', max(s0, cs), e0, 'true', 'London Missionary Society Christianity and its law codes (1820s); the Mamaia movement opposed it in 1826–1832', '伦敦传道会之基督教及其法典（19世纪20年代）；马马伊亚运动于1826—1832年与之对抗', 'probable', W)
    att(pid, 'language', 'lang.tahitian', 'official', s0, e0, 'true', 'Tahitian (the Leeward dialects) written in the mission alphabet', '以传教字母书写之塔希提语（背风群岛方言）', '', W, p0)
    att(pid, 'ethnic_group', 'eth.tahitian', 'ruling', s0, e0, 'true', 'Society Islanders (Māʻohi)', '社会群岛人（马奥希人）', '', W, p0)
# Mangareva
att(MAN, 'government_type', ABS, '', 1825, 1871, 'true', 'The ʻakariki with vassal kings on the smaller islands; from 1836 a Catholic theocracy of the mission beside the king', '阿卡里基与诸小岛之藩王；1836年起国王旁有传教团之天主教神权', 'probable', W, 'circa')
att(MAN, 'capital', 'place.rikitea', 'seat', 1825, 1871, 'true', '', '', 'probable', W, 'circa')
att(MAN, 'religion', 'rel.mangarevan', 'official', 1825, 1836, 'false', 'The cult of Tu and the marae, whose high priest Matua was regent', '图神与马拉埃之祭祀，大祭司马图阿任摄政', 'probable', W, 'circa')
att(MAN, 'religion', 'rel.catholicism', 'official', 1836, 1871, 'true', 'From the baptism of Maputeoa (25 August 1836); the whole people baptised', '自马普特奥阿受洗（1836年8月25日）起；全民受洗', '', W)
att(MAN, 'language', 'lang.mangarevan', 'official', 1825, 1871, 'true', 'Written by the mission from the 1830s', '19世纪30年代起由传教团书写', '', W, 'circa')
att(MAN, 'ethnic_group', 'eth.mangarevan', 'ruling', 1825, 1871, 'true', '', '', '', W, 'circa')
# Kosrae
att(KOS, 'government_type', ABS, '', 1800, 1874, 'false', 'The Tokosra owned all the land and ruled through high chiefs and land managers from Leluh', '托科斯拉拥有全岛土地，自勒卢经高级酋长与土地管理者统治', 'probable', 'leeling_kosrae;micronesica_kosrae', 'circa')
att(KOS, 'government_type', ELE, '', 1874, 1885, 'true', 'Kings chosen by an assembly from 1874 (Sru IV the first elected king)', '1874年起国王由会议推选（斯鲁四世为首位选举之王）', 'probable', 'leeling_kosrae')
att(KOS, 'capital', 'place.lelu', 'seat', 1800, 1885, 'true', 'The walled royal city of Leluh on Lelu Island', '勒卢岛上有城墙之王城勒卢', '', W, 'circa')
att(KOS, 'religion', 'rel.kosraean', 'official', 1800, 1874, 'false', 'The cult of the goddess Sinlaku and the royal tombs of Leluh', '女神辛拉库之祭祀与勒卢之王陵', 'probable', W, 'circa')
att(KOS, 'religion', 'rel.protestantism', 'official', 1874, 1885, 'true', 'The Congregational church of the American Board, the faith of the elected kings', '美部会之公理会，诸选举之王之信仰', 'probable', 'leeling_kosrae')
att(KOS, 'language', 'lang.kosraean', 'official', 1800, 1885, 'true', 'Oral government; written by the mission from the 1850s', '口头施政；19世纪50年代起由传教团书写', '', W, 'circa')
att(KOS, 'ethnic_group', 'eth.kosraean', 'ruling', 1800, 1885, 'true', '', '', '', W, 'circa')
# Abemama
att(ABE, 'government_type', ABS, '', 1840, 1892, 'true', 'Hereditary uea; from Baiteke an autocracy that replaced the councils of old men (unimane) in the meeting houses', '世袭之乌埃阿；自拜特克起以专制取代会堂中之长老（乌尼马内）会议', 'probable', W, 'circa')
att(ABE, 'capital', 'place.abemama', 'seat', 1840, 1892, 'true', 'The royal compound at Tabontebike (Binoinano) on Abemama', '阿贝马马之塔邦特比克（比诺伊纳诺）王居', 'probable', W, 'circa')
att(ABE, 'religion', 'rel.gilbertese', 'official', 1840, 1892, 'true', 'Gilbertese religion; the uea kept the mission out (one teacher admitted in 1873, later expelled)', '基里巴斯宗教；乌埃阿拒传教团于外（1873年准一名教师入岛，后遭驱逐）', 'probable', W, 'circa')
att(ABE, 'language', 'lang.gilbertese', 'official', 1840, 1892, 'true', '', '', '', W, 'circa')
att(ABE, 'ethnic_group', 'eth.gilbertese', 'ruling', 1840, 1892, 'true', '', '', '', W, 'circa')
if RAR:
    att(RAR, 'government_type', ABS, '', 1858, 1888, 'true', 'The ariki under the mission law codes, the Makea ariki paramount', '依传教法典施政之诸阿里基，马凯阿阿里基居首', 'disputed', 'enwiki;ck_history')
    att(RAR, 'capital', 'place.avarua', 'seat', 1858, 1888, 'true', '', '', 'probable', W)
    att(RAR, 'religion', 'rel.protestantism', 'official', 1858, 1888, 'true', 'London Missionary Society', '伦敦传道会', '', W)
    att(RAR, 'language', 'lang.rarotongan', 'official', 1858, 1888, 'true', '', '', '', W)
    att(RAR, 'ethnic_group', 'eth.cook_islands_maori', 'ruling', 1858, 1888, 'true', '', '', '', W)
if RAL:
    att(RAL, 'government_type', ABS, '', 1855, 1885, 'true', 'The iroijlaplap over the island iroij, with tribute fleets', '伊罗伊拉普拉普统领诸岛伊罗伊，以船队收贡', 'disputed', 'enwiki;hezel_marshalls', 'circa')
    att(RAL, 'capital', 'place.itinerant', 'seat', 1855, 1885, 'true', 'No fixed seat: Ailinglaplap and Ebon under Kaibuke, Jaluit under Kabua', '无固定驻地：凯布克时在艾林拉帕拉普与埃邦，卡布阿时在贾卢伊特', 'probable', W, 'circa')
    att(RAL, 'religion', 'rel.marshallese', 'official', 1855, 1885, 'true', 'Marshallese traditional religion', '马绍尔传统宗教', 'probable', W, 'circa')
    att(RAL, 'language', 'lang.marshallese', 'official', 1855, 1885, 'true', '', '', '', W, 'circa')
    att(RAL, 'ethnic_group', 'eth.marshallese', 'ruling', 1855, 1885, 'true', '', '', '', W, 'circa')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh, ay=''):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen.strip(), note_zh=nzh.strip(), source=W)
def AR_(en, zh):
    return ('Area: ' + en + ' (enwiki). ', '面积：' + zh + '（英文维基）。')
A_TAH1 = AR_('Tahiti 1.045, Moʻorea 0.134, Mehetiʻa and Tetiʻaroa 0.008 thousand km²', '塔希提1.045、莫雷阿0.134、梅赫蒂亚与特蒂亚罗阿0.008千平方公里')
A_TAH2 = ('Area: the Windward Islands (1.19) with the Tuamotus (about 0.85) and Tubuai and Raivavae (0.06 thousand km²) as dependencies of the kingdom (Britannica; enwiki island areas; derived). ', '面积：向风群岛（1.19）及王国属地土阿莫土（约0.85）与图布艾、赖瓦瓦埃（0.06千平方公里）（不列颠百科；英文维基诸岛面积；推算）。')
A_HUA = AR_('Huahine 0.075 and Maiao 0.009 thousand km²', '华希尼0.075与迈奥0.009千平方公里')
A_RAI = AR_('Raiatea 0.168 and Tahaa 0.088 thousand km² (Tahaa from 1832)', '赖阿特阿0.168与塔哈阿0.088千平方公里（塔哈阿自1832年）')
A_BOB = AR_('Bora Bora 0.031, Maupiti 0.011 and Tupai with the western atolls about 0.003 thousand km²', '波拉波拉0.031、毛皮蒂0.011及图派与西部诸环礁约0.003千平方公里')
A_BOB_EMP = AR_('Bora Bora with Maupiti and Tupai (0.045) and the conquered Raiatea and Tahaa (0.256 thousand km²)', '波拉波拉及毛皮蒂、图派（0.045）与所征服之赖阿特阿、塔哈阿（0.256千平方公里）')
A_MAN = AR_('the Gambier Islands, 0.028 thousand km²', '甘比尔群岛0.028千平方公里')
A_KOS = AR_('Kosrae with Lelu Island, 0.112 thousand km²', '科斯雷及勒卢岛0.112千平方公里')
A_ABE = AR_('Abemama 0.027, Kuria 0.016 and Aranuka 0.012 thousand km²', '阿贝马马0.027、库里亚0.016与阿拉努卡0.012千平方公里')
E = 'estimate'
TABLE = {
 SAU: {1100: (0.334, W, 0.025, 1500, E, W, 'disputed', AR_('Pohnpei, 0.334 thousand km²', '波纳佩0.334千平方公里'), 'Population: about 25,000 at the height of Nan Madol (order-of-magnitude estimate; no figure read). ', '人口：南马都尔鼎盛时约2.5万（数量级估计；未读得具体数字）。')},
 TAH: {1788: (1.19, W, 0.016, 1797, E, W, 'probable', A_TAH1, 'Population: about 16,000 (the missionaries\' count of 1797; contact-era estimates were much higher). ', '人口：约1.6万（1797年传教士之统计；接触时期之估计远高于此）。'),
       1815: (2.1, 'derived', 0.012, 1820, E, W, 'probable', A_TAH2, 'Population: about 12,000 (estimate; about 9,000 on Tahiti and Moʻorea by the 1840s). ', '人口：约1.2万（估计；至19世纪40年代塔希提与莫雷阿约9,000人）。')},
 HUA: {1760: (0.084, W, 0.003, 1769, E, W, 'disputed', A_HUA, 'Population: about 3,000 (estimate). ', '人口：约3,000人（估计）。'),
       1815: (0.084, W, 0.002, 1820, E, W, 'probable', A_HUA, 'Population: about 2,000 (estimate from the mission\'s counts). ', '人口：约2,000人（据传教团统计之估计）。'),
       1852: (0.084, W, 0.0015, 1860, E, W, 'probable', A_HUA, 'Population: about 1,500 (estimate; 1,237 in the census of 1897). ', '人口：约1,500人（估计；1897年人口普查为1,237人）。')},
 RAI: {1812: (0.256, W, 0.004, 1830, E, W, 'probable', A_RAI, 'Population: about 4,000 (estimate). ', '人口：约4,000人（估计）。'),
       1847: (0.256, W, 0.0033, 1884, E, W, 'probable', A_RAI, 'Population: about 3,300 (estimate; 3,237 on Raiatea and Tahaa in the census of 1897). ', '人口：约3,300人（估计；1897年人口普查赖阿特阿与塔哈阿为3,237人）。'),
       1888: (0.256, W, 0.0032, 1897, 'census', W, 'probable', A_RAI, 'Population: 3,237 (census of 1897). ', '人口：3,237人（1897年人口普查）。')},
 BOB: {1763: (0.301, W, 0.012, 1770, E, W, 'disputed', A_BOB_EMP, 'Population: about 12,000 on the three islands (estimate). ', '人口：三岛约1.2万（估计）。'),
       1786: (0.3, W, 0.008, 1800, E, W, 'disputed', ('Area: Bora Bora with Maupiti and Tupai, and Raiatea and Tahaa under Tapoa I from 1800, about 0.3 thousand km² (enwiki). ', '面积：波拉波拉及毛皮蒂、图派，1800年起加塔波阿一世之赖阿特阿与塔哈阿，约0.3千平方公里（英文维基）。'), 'Population: about 8,000 (estimate). ', '人口：约8,000人（估计）。'),
       1812: (0.045, W, 0.0018, 1880, E, W, 'probable', A_BOB, 'Population: about 1,800 (estimate; 1,264 on Bora Bora and 536 on Maupiti in the census of 1897). ', '人口：约1,800人（估计；1897年人口普查波拉波拉1,264人、毛皮蒂536人）。')},
 MAN: {1825: (0.028, W, 0.0025, 1834, E, W, 'disputed', A_MAN, 'Population: about 2,500 (estimate; the missionaries found over 2,000). ', '人口：约2,500人（估计；传教士见有2,000余人）。'),
       1836: (0.028, W, 0.0021, 1838, E, W, 'probable', A_MAN, 'Population: about 2,100 at the conversion, falling to about 1,000 by 1871 (estimates). ', '人口：改宗时约2,100人，至1871年降至约1,000人（估计）。')},
 KOS: {1800: (0.112, W, 0.005, 1820, E, 'micronesica_kosrae', 'disputed', A_KOS, 'Population: about 5,000 (the mission\'s later estimate; the visitors of 1824–1827 gave 1,200 to 3,000). ', '人口：约5,000人（传教团之后来估计；1824—1827年来访者估为1,200至3,000人）。'),
       1852: (0.112, W, 0.0015, 1852, E, 'leeling_kosrae', 'probable', A_KOS, 'Population: about 1,500 in 1852 (estimate); 950 by October 1856 (Leeling, after the mission). ', '人口：1852年约1,500人（估计）；1856年10月为950人（利林，据传教团）。'),
       1874: (0.112, W, 0.0004, 1880, E, 'leeling_kosrae', 'probable', A_KOS, 'Population: about 400 (estimate; the low point of about 200–300 in the 1870s). ', '人口：约400人（估计；19世纪70年代低点约200—300人）。')},
 ABE: {1840: (0.055, W, 0.005, 1850, E, W, 'disputed', A_ABE, 'Population: about 5,000 (estimate; over 1,000 each on Kuria and Aranuka before 1863). ', '人口：约5,000人（估计；1863年以前库里亚与阿拉努卡各逾1,000人）。'),
       1850: (0.055, W, 0.0045, 1860, E, W, 'disputed', A_ABE, 'Population: about 4,500 (estimate; Kuria and Aranuka reduced to about 100 each in 1863). ', '人口：约4,500人（估计；1863年库里亚与阿拉努卡各减至约100人）。')},
 COK: {1973: (0.237, W, 0.0181, 1976, E, W, 'probable', AR_('0.237 thousand km²', '0.237千平方公里'), 'Population: about 18,000 at the census of 1976 (approximate; the census report was not read). ', '人口：1976年人口普查约1.8万（近似；未读人口普查报告）。'),
       2001: (0.237, W, 0.018, 2001, E, W, 'probable', AR_('0.237 thousand km²', '0.237千平方公里'), 'Population: about 18,000 in 2001, 15,040 in the census of 2021 (enwiki). ', '人口：2001年约1.8万，2021年人口普查15,040人（英文维基）。')},
 NRU: {1968: (0.021, W, 0.0082, 1983, E, W, 'probable', AR_('0.021 thousand km²', '0.021千平方公里'), 'Population: about 8,000 (estimate). ', '人口：约8,000人（估计）。'),
       1989: (0.021, W, 0.0099, 1992, E, W, 'probable', AR_('0.021 thousand km²', '0.021千平方公里'), 'Population: about 9,900 (census of 1992, approximate). ', '人口：约9,900人（1992年人口普查，近似）。'),
       2001: (0.021, W, 0.012, 2025, E, W, 'probable', AR_('0.021 thousand km²', '0.021千平方公里'), 'Population: 11,680 in the census of 2021, about 12,000 in 2025 (UN estimate in enwiki). ', '人口：2021年人口普查11,680人，2025年约1.2万（英文维基所引联合国估计）。')},
 TUV: {1978: (0.026, W, 0.0106, 2022, 'census', W, 'probable', AR_('0.026 thousand km²', '0.026千平方公里'), 'Population: 10,643 (census of 2022). ', '人口：10,643人（2022年人口普查）。')},
 KIR: {1979: (0.811, W, 0.085, 2000, E, W, 'probable', AR_('0.811 thousand km²', '0.811千平方公里'), 'Population: about 85,000 in 2000 (approximate). ', '人口：2000年约8.5万（近似）。'),
       2003: (0.811, W, 0.138, 2025, E, W, 'probable', AR_('0.811 thousand km²', '0.811千平方公里'), 'Population: about 138,000 (estimate cited in enwiki). ', '人口：约13.8万（英文维基所引估计）。')},
 FSM: {1986: (0.702, W, 0.107, 2000, E, W, 'probable', AR_('0.702 thousand km²', '0.702千平方公里'), 'Population: about 107,000 at the census of 2000 (approximate). ', '人口：2000年人口普查约10.7万（近似）。'),
       2004: (0.702, W, 0.103, 2010, E, W, 'probable', AR_('0.702 thousand km²', '0.702千平方公里'), 'Population: about 103,000 in 2010, 75,817 in the census of 2023 (enwiki). ', '人口：2010年约10.3万，2023年人口普查75,817人（英文维基）。')},
 MHL: {1986: (0.181, W, 0.051, 1999, E, W, 'probable', AR_('0.181 thousand km²', '0.181千平方公里'), 'Population: about 51,000 at the census of 1999 (approximate). ', '人口：1999年人口普查约5.1万（近似）。'),
       2004: (0.181, W, 0.053, 2011, E, W, 'probable', AR_('0.181 thousand km²', '0.181千平方公里'), 'Population: about 53,000 in 2011, 42,418 in the census of 2021 (enwiki). ', '人口：2011年约5.3万，2021年人口普查42,418人（英文维基）。')},
 PLW: {1994: (0.459, W, 0.0199, 2005, E, W, 'probable', AR_('0.459 thousand km²', '0.459千平方公里'), 'Population: about 20,000 in 2005 (approximate). ', '人口：2005年约2万（近似）。'),
       2006: (0.459, W, 0.0177, 2025, E, W, 'probable', AR_('0.459 thousand km²', '0.459千平方公里'), 'Population: 16,766 in the census of 2021, about 17,700 in 2025 (UN estimate in enwiki). ', '人口：2021年人口普查16,766人，2025年约1.77万（英文维基所引联合国估计）。')}}
if RAR:
    TABLE[RAR] = {1858: (0.067, W, 0.003, 1860, E, W, 'disputed', AR_('Rarotonga, 0.067 thousand km²', '拉罗汤加0.067千平方公里'), 'Population: about 3,000 (estimate). ', '人口：约3,000人（估计）。')}
if RAL:
    TABLE[RAL] = {1855: (0.09, 'derived', 0.006, 1860, E, W, 'disputed', ('Area: the atolls of the Ralik chain, about 0.09 thousand km² (derived from the atoll areas in enwiki). ', '面积：拉利克列岛诸环礁约0.09千平方公里（据英文维基环礁面积推算）。'), 'Population: about 6,000 (estimate). ', '人口：约6,000人（估计）。')}
for pid in B2:
    for sid, s, e in ph_rows(pid):
        a, asrc, p, py, pm, psrc, pcert, (aen, azh), pen, pzh = TABLE[pid][s]
        M(sid, a, 'derived' if asrc == 'derived' else 'published', asrc if asrc != 'derived' else 'enwiki', 'probable', p, py, pm, psrc, pcert, aen + pen, azh + pzh, ay=s)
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
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e if e != '' else 2026):
            continue
        if mark and not _ok_mark(pid, mark, s, e if e != '' else 2026):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B2 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
# Society Islands
EVS.append(ev('Battle of Te Feipī', '特费皮之战', 'evt.battle', 1815, 1815, [(TAH, 'party', 'phase'), (HUA, 'party', ''), (RAI, 'party', ''), (BOB, 'party', '')],
              'Pōmare II, with warriors from Huahine, Raiatea and Bora Bora, defeated the traditionalist chiefs at Punaʻauia (12 November 1815) and recovered Tahiti; the victory of the Christian party (no enwiki article of its own; enwiki "Kingdom of Tahiti").',
              '波马雷二世率华希尼、赖阿特阿与波拉波拉之战士于普纳奥亚击败传统派酋长（1815年11月12日），收复塔希提；基督教派之胜利（英文维基无专条；见“塔希提王国”）。', start_month=11, start_day=12))
EVS.append(ev('French protectorate over Tahiti (1842)', '法国对塔希提之保护（1842年）', 'evt.treaty', 1842, 1842, [(TAH, 'party', 'end'), (FRJ, 'party', '')],
              'Admiral Dupetit-Thouars obtained Queen Pōmare IV\'s acceptance of a French protectorate (9 September 1842), ratified and enforced in 1843 (a descriptive name; enwiki "Kingdom of Tahiti").',
              '迪佩蒂-图阿尔海军少将使女王波马雷四世接受法国保护（1842年9月9日），1843年批准并实施（描述性名称；英文维基“塔希提王国”）。', src='enwiki;britannica_fpolynesia'))
EVS.append(ev('Jarnac Convention', '雅尔纳克公约', 'evt.treaty', 1847, 1847, [(RAI, 'affected', 'phase'), (HUA, 'affected', ''), (BOB, 'affected', ''), (FRJ, 'party', ''), (UK, 'party', '')],
              'France and Britain agreed (19 June 1847) to respect the independence of Huahine, Raiatea and Bora Bora and not to place them under a protectorate; abrogated in 1887.',
              '英法议定（1847年6月19日）尊重华希尼、赖阿特阿与波拉波拉之独立，不置之于保护之下；1887年废止。', start_month=6, start_day=19))
EVS.append(ev('Defeat of the French at Maeva (1846)', '马埃瓦之法军败绩（1846年）', 'evt.battle', 1846, 1846, [(HUA, 'party', ''), (FRJ, 'party', '')],
              'Queen Teriʻitaria II\'s warriors defeated a French expeditionary force landing on Huahine (18–19 January 1846), during the Franco-Tahitian War (a descriptive name; enwiki "French annexation of the Leeward Islands").',
              '法塔战争期间，女王特里伊塔里亚二世之战士击败登陆华希尼之法国远征军（1846年1月18—19日）（描述性名称；英文维基“法国兼并背风群岛”）。'))
EVS.append(ev('Provisional French protectorate over Raiatea (1880)', '法国对赖阿特阿之临时保护（1880年）', 'evt.treaty', 1880, 1880, [(RAI, 'party', ''), (FR3, 'party', '')],
              'King Tahitoe signed a request for French protection (9 April 1880); France disavowed it, a British warship had the Raiatean flag rehoisted and Tahitoe was deposed (a descriptive name; enwiki "French annexation of the Leeward Islands").',
              '国王塔希托埃签署请求法国保护之书（1880年4月9日）；法国予以否认，英国军舰令重升赖阿特阿国旗，塔希托埃被废（描述性名称；英文维基“法国兼并背风群岛”）。', certainty='certain'))
EVS.append(ev('French annexation of the Leeward Islands', '法国兼并背风群岛', 'evt.annexation', 1888, 1897, [(HUA, 'affected', 'end' if A2 else ''), (RAI, 'affected', 'end'), (BOB, 'affected', 'end' if A2 else ''), (FR3, 'party', '')],
              'After the abrogation of the Jarnac Convention France proclaimed the annexation of Huahine, Raiatea and Tahaa (16–17 March 1888) and Bora Bora (19 March 1888); the resistance of the islanders lasted until 1897.',
              '《雅尔纳克公约》废止后，法国宣布兼并华希尼、赖阿特阿与塔哈阿（1888年3月16—17日）及波拉波拉（1888年3月19日）；岛民之抵抗持续至1897年。', src='enwiki;cairn_leeward;worldstatesmen_fpolynesia'))
if A1:
    EVS.append(ev('Conquest of Raiatea by Puni', '普尼征服赖阿特阿', 'evt.invasion', 1763, 1763, [(BOB, 'party', 'start')],
                  'Puni of Bora Bora, having taken Tahaa, conquered Raiatea after a three-year campaign; Cook found the islands under his warriors in 1769 (a descriptive name; enwiki "Kingdom of Bora Bora").',
                  '波拉波拉之普尼继取塔哈阿后，经三年征战征服赖阿特阿；1769年库克见诸岛在其战士统治之下（描述性名称；英文维基“波拉波拉王国”）。', start_precision='circa', certainty='probable'))
# Mangareva
EVS.append(ev('Baptism of Maputeoa', '马普特奥阿受洗', 'evt.conversion', 1836, 1836, [(MAN, 'party', 'phase')],
              'King Maputeoa was baptised with 160 of his people at Taku (25 August 1836), and the Picpus mission of Laval and Caret converted the whole archipelago (a descriptive name; enwiki "Maputeoa").',
              '国王马普特奥阿与其民160人于塔库受洗（1836年8月25日），拉瓦尔与卡雷之皮克普斯会传教团使全群岛改宗（描述性名称；英文维基“马普特奥阿”）。', start_month=8, start_day=25))
EVS.append(ev('French protectorate over Mangareva (1871)', '法国对芒阿雷瓦之保护（1871年）', 'evt.treaty', 1871, 1871, [(MAN, 'party', 'end'), (FR3, 'party', '')],
              'The regent Arone Teikatoara and the French commissioner Girard signed the agreement placing Mangareva and its dependencies under French protection (30 November 1871) (a descriptive name; enwiki "Arone Teikatoara").',
              '摄政阿罗内·特伊卡托阿拉与法国专员吉拉尔签署协定，将芒阿雷瓦及其属岛置于法国保护之下（1871年11月30日）（描述性名称；英文维基“阿罗内·特伊卡托阿拉”）。'))
# Kosrae
EVS.append(ev('American Board mission on Kosrae', '美部会之科斯雷传教', 'evt.religious', 1852, 1852, [(KOS, 'party', 'phase')],
              'Benjamin Snow of the American Board of Commissioners for Foreign Missions arrived on 22 August 1852 with the support of King Lepalik I; the island was Christian by the 1870s (a descriptive name; enwiki "Kosrae").',
              '美部会之本杰明·斯诺于1852年8月22日在国王莱帕利克一世支持下抵达；至19世纪70年代全岛皈依基督教（描述性名称；英文维基“科斯雷”）。', src='enwiki;leeling_kosrae'))
EVS.append(ev('Carolines Question', '加罗林群岛问题', 'evt.treaty', 1885, 1885, [(KOS, 'affected', 'end'), (ESP, 'party', ''), (GER, 'party', '')],
              'The dispute between Germany and Spain over the Caroline Islands, settled by the arbitration of Pope Leo XIII in favour of Spain (December 1885), which then occupied the islands.',
              '德国与西班牙关于加罗林群岛之争端，经教皇利奥十三世仲裁判归西班牙（1885年12月），西班牙随即占领诸岛。'))
# Abemama
EVS.append(ev('Killing of the foreigners on Abemama (1851)', '阿贝马马诛杀外国人（1851年）', 'evt.mass_atrocity', 1851, 1851, [(ABE, 'party', '')],
              'The newly installed uea Baiteke had the foreigners living on Abemama, Kuria and Aranuka killed and restricted visiting ships to Abatiku (a descriptive name; enwiki "Baiteke").',
              '新即位之乌埃阿拜特克诛杀居于阿贝马马、库里亚与阿拉努卡之外国人，并将来船限于阿巴蒂库（描述性名称；英文维基“拜特克”）。', certainty='probable'))
EVS.append(ev('British protectorate over the Gilbert Islands (1892)', '英国对吉尔伯特群岛之保护（1892年）', 'evt.annexation', 1892, 1892, [(ABE, 'affected', 'end'), (UK, 'party', '')],
              'Captain Davis of HMS Royalist proclaimed the British protectorate over the Gilbert Islands at Abemama on 27 May 1892 (a descriptive name; enwiki "Gilbert and Ellice Islands").',
              '1892年5月27日，英国“保皇者号”舰长戴维斯在阿贝马马宣布吉尔伯特群岛为英国保护国（描述性名称；英文维基“吉尔伯特和埃利斯群岛”）。', src='enwiki;worldstatesmen_kiribati', start_month=5, start_day=27))
# Modern states
EVS.append(ev('1978 Cook Islands general election', '1978年库克群岛大选', 'evt.election', 1978, 1978, [(COK, 'party', '')],
              'The High Court voided the votes of voters flown in from New Zealand at public expense and awarded the election to Tom Davis\'s Democratic Party; Albert Henry was removed and later stripped of his knighthood.',
              '高等法院宣布以公款自新西兰空运选民之选票无效，判汤姆·戴维斯之民主党胜选；阿尔伯特·亨利去职，后被褫夺爵位。'))
EVS.append(ev('Joint Centenary Declaration of the Cook Islands and New Zealand', '库克群岛与新西兰《百年联合宣言》', 'evt.treaty', 2001, 2001, [(COK, 'party', 'phase'), (NZL, 'party', '')],
              'Signed on the centenary of annexation (6 June 2001), it set out the free association and confirmed that New Zealand acts in foreign affairs and defence only at the Cook Islands\' request (a descriptive name; enwiki "Cook Islands").',
              '于兼并百年时签署（2001年6月6日），阐明自由联系关系，确认新西兰仅应库克群岛之请求代其处理外交与防务（描述性名称；英文维基“库克群岛”）。', start_month=6, start_day=6))
EVS.append(ev('Nauru Regional Processing Centre', '瑙鲁区域处理中心', 'evt.treaty', 2001, '', [(NRU, 'party', 'phase'), (AUS, 'party', '')],
              'Under a memorandum of understanding with Australia, the detention centre for asylum seekers of the Pacific Solution opened in September 2001, closed in 2008 and reopened in 2012; its payments became Nauru\'s main revenue.',
              '依与澳大利亚之谅解备忘录，“太平洋方案”之寻求庇护者拘留中心于2001年9月启用，2008年关闭，2012年重开；其款项成为瑙鲁主要收入。'))
EVS.append(ev('Certain Phosphate Lands in Nauru (Nauru v. Australia)', '瑙鲁境内某些磷酸盐土地案（瑙鲁诉澳大利亚）', 'evt.treaty', 1989, 1993, [(NRU, 'party', ''), (AUS, 'party', '')],
              'Nauru sued Australia at the International Court of Justice (1989) for the rehabilitation of the lands mined before independence; settled out of court in 1993 (a descriptive name; enwiki "History of Nauru").',
              '瑙鲁于国际法院起诉澳大利亚（1989年），要求修复独立前开采之土地；1993年庭外和解（描述性名称；英文维基“瑙鲁历史”）。', certainty='certain'))
EVS.append(ev('Compact of Free Association (amended, 2003)', '自由联系条约（2003年修订）', 'evt.treaty', 2004, 2004, [(FSM, 'party', 'phase'), (MHL, 'party', 'phase'), (USA, 'party', '')],
              'The amended Compacts with the FSM and the Marshall Islands, signed in 2003, took effect in 2004: twenty years of grants under joint management and trust funds (enwiki "Compact of Free Association").',
              '与密克罗尼西亚联邦及马绍尔群岛之修订条约2003年签署，2004年生效：共同管理下之二十年援款与信托基金（英文维基“自由联系条约”）。'))
EVS.append(ev('Cyclone Pam', '帕姆飓风', 'evt.natural_disaster', 2015, 2015, [(TUV, 'affected', ''), (KIR, 'affected', '')],
              'The cyclone of March 2015 flooded much of Tuvalu and damaged the southern Gilberts; it struck Vanuatu hardest.',
              '2015年3月之飓风淹没图瓦卢大部并毁损吉尔伯特群岛南部；瓦努阿图受灾最重。'))
EVS.append(ev('Falepili Union', '法莱皮利联盟', 'evt.treaty', 2024, 2024, [(TUV, 'party', ''), (AUS, 'party', '')],
              'The treaty with Australia (signed 2023, in force 2024) offering Tuvaluans residence in Australia and a security guarantee, with Australian say over Tuvalu\'s security agreements with third states (enwiki "Australia–Tuvalu relations").',
              '与澳大利亚之条约（2023年签署，2024年生效），给予图瓦卢人在澳居留之途径与安全保证，澳大利亚对图瓦卢与第三国之安全协议享有发言权（英文维基“澳大利亚—图瓦卢关系”）。'))
EVS.append(ev('Kiribati switch of recognition to the People\'s Republic of China (2019)', '基里巴斯改承认中华人民共和国（2019年）', 'evt.treaty', 2019, 2019, [(KIR, 'party', '')],
              'Kiribati ended its relations with Taiwan (established 2003) and recognised the People\'s Republic of China (September 2019) (a descriptive name; enwiki "China–Kiribati relations").',
              '基里巴斯终止与台湾之关系（2003年建立），承认中华人民共和国（2019年9月）（描述性名称；英文维基“中国—基里巴斯关系”）。'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 9. exclusions (§2a; S147 tested groups and records)
XL = lambda **kw: d.add_exclusion(**kw)
XL(name_en='Pohnpei nahnmwarki chiefdoms (Madolenihmw, U, Kitti, Sokehs, Nett)', name_zh='波纳佩南姆瓦基诸酋邦（马多莱尼姆、乌、基蒂、索凯斯、内特）', start=1628, end=1887, start_precision='circa', region_id=MIC, outcome='i1', related_polity_id=SAU, source='enwiki;rulers_micronesia',
   reason_en='After Isokelekel ended the Saudeleur (c. 1628), Pohnpei was divided among five chiefdoms, each under two lines of title-holders (Nahnmwarki and Nahnken), with no paramount over the island; each held one district of one island, which R1 a excludes. Spanish rule from 1886 (S149)',
   reason_zh='伊索克莱克尔终结绍德雷尔（约1628年）后，波纳佩分为五酋邦，各有两系称号持有者（南姆瓦基与南肯），全岛无最高首领；各据一岛之一区，R1 a所排除。1886年起西班牙统治（S149）')
XL(name_en='Rapa Nui (ariki mau of the Miru)', name_zh='拉帕努伊（米鲁之阿里基毛）', start=1100, end=1888, start_precision='century', region_id=POL, outcome='i1', related_polity_id=CHL, source='enwiki',
   reason_en='The ariki mau of the Miru clan was a sacred chief; the island was divided between two confederations (Ko Tuʻu Aro and Hotu Iti), and from the 17th century the yearly birdman (tangata manu) contest set precedence: a sacred chief over a divided island, which R1 a excludes. Annexed by Chile in 1888 (S149)',
   reason_zh='米鲁氏族之阿里基毛为神圣酋长；全岛分属两联盟（科图乌阿罗与霍图伊蒂），17世纪起每年之鸟人（坦加塔马努）竞赛定其尊卑：分裂之岛上之神圣酋长，R1 a所排除。1888年为智利兼并（S149）')
XL(name_en='Marquesan chiefdoms (Nuku Hiva, Tahuata)', name_zh='马克萨斯诸酋邦（努库希瓦、塔瓦塔）', start=1790, end=1842, start_precision='circa', region_id=POL, outcome='non_polity', related_polity_id=TAH, source='enwiki;britannica_fpolynesia',
   reason_en='Valley tribes under their own chiefs; the "kings" of Nuku Hiva and Tahuata who ceded the islands to France (1842) held no rule over the other valleys (valley chiefdoms, R1 a) (S149)',
   reason_zh='各谷部落由其酋长统治；1842年将诸岛割让法国之努库希瓦与塔瓦塔“国王”并不统治其他谷地（谷地酋邦，R1 a）（S149）')
XL(name_en='Austral Islands kingdoms (Rurutu, Rimatara, Rapa)', name_zh='南方群岛诸王国（鲁鲁图、里马塔拉、拉帕）', start=1820, end=1901, start_precision='circa', region_id=POL, outcome='i1', related_polity_id=TAH, source='enwiki;britannica_fpolynesia;worldstatesmen_fpolynesia',
   reason_en='Single small islands (Rimatara 9, Rurutu 33, Rapa 40 km²) whose chiefs took the royal style after their conversion from Tahiti in the 1820s; each was a chiefdom of one island of district size (cf. Sigave and Alo, 53 km², S148), and Rapa\'s fourteen hill forts show no island-wide ruler. Rapa a French protectorate 1867 and annexed 1881; Rurutu and Rimatara protectorates 1889, annexed 1900–1901. Tubuai and Raivavae were dependencies of Tahiti (S149)',
   reason_zh='单一小岛（里马塔拉9、鲁鲁图33、拉帕40平方公里），其酋长于19世纪20年代受塔希提传教改宗后称王；各为一岛、规模相当于一区之酋邦（参锡加韦与阿洛，53平方公里，S148），拉帕之十四座山堡显示无全岛统治者。拉帕1867年为法国保护国，1881年被兼并；鲁鲁图与里马塔拉1889年为保护国，1900—1901年被兼并。图布艾与赖瓦瓦埃为塔希提之属地（S149）')
XL(name_en='Tokelau (Fakaofo\'s overlordship)', name_zh='托克劳（法考福之宗主权）', start=1800, end=1889, start_precision='circa', region_id=POL, outcome='i1', related_polity_id=NZL, source='enwiki',
   reason_en='Fakaofo\'s dominance over Atafu and Nukunonu (10 km² of atolls in all) rests on tradition with no dated paramount ruler; the atolls were governed by councils of elders. British protectorate 1889, part of the Gilbert and Ellice Islands 1916, New Zealand 1925 (S149)',
   reason_zh='法考福对阿塔富与努库诺努（诸环礁共10平方公里）之支配出于传说，无有年代之最高统治者；诸环礁由长老会议治理。1889年为英国保护国，1916年并入吉尔伯特和埃利斯群岛，1925年归新西兰（S149）')
XL(name_en='Butaritari and Makin (the uea)', name_zh='布塔里塔里与马金（乌埃阿）', start=1650, end=1892, start_precision='century', region_id=MIC, outcome='i1', related_polity_id=KIR, source='enwiki',
   reason_en='Maude counts the high chiefs of Butaritari and Makin among the four stable Gilbertese dynasties, but the only ruler dated in the sources read is Tebureimoa (fl. 1889, Stevenson), whose authority was shared with the meeting house and trading firms; no paramount government over the two atolls for about 25 years under dated rulers can be shown (R1 a) (S149)',
   reason_zh='莫德将布塔里塔里与马金之高级酋长列为吉尔伯特四个稳定王朝之一，但所读文献中唯一有年代之统治者为特布雷伊莫阿（1889年在位，史蒂文森），其权与会堂及商行分享；不能证明两环礁在有年代之统治者下有约25年之最高政府（R1 a）（S149）')
XL(name_en='Palau federations (Koror under the Ibedul, Melekeok under the Reklai)', name_zh='帕劳二联盟（伊贝杜尔之科罗尔，雷克莱之梅莱凯奥克）', start=1783, end=1885, start_precision='', region_id=MIC, outcome='i1', related_polity_id=PLW, source='enwiki',
   reason_en='Two rival federations of autonomous villages, each led by the chief of one village (the Ibedul of Koror, the Reklai of Melekeok); the Ibedul, called "King of Pelew" by Europeans from the wreck of the Antelope (1783), had no authority over all Palau and appointed no subordinate chiefs: alliances of villages, which R1 a excludes. Spanish claim 1885 (S149)',
   reason_zh='两个相争之自治村落联盟，各由一村之酋长领导（科罗尔之伊贝杜尔，梅莱凯奥克之雷克莱）；伊贝杜尔自“羚羊号”失事（1783年）起被欧洲人称为“帕劳王”，但无全帕劳之权威，亦不任命下属酋长：村落同盟，R1 a所排除。1885年西班牙宣称主权（S149）')
if A3:
    XL(name_en='Kingdom of Rarotonga', name_zh='拉罗汤加王国', start=1858, end=1888, start_precision='', region_id=POL, outcome='i1', related_polity_id=COK, source='enwiki;ck_history',
       reason_en='Rarotonga was divided among three tribal districts (vaka: Te Au O Tonga, Takitumu, Puaikura) under five or six ariki of equal standing; Makea Takau achieved a paramount status only by the 1880s (the Queen of Rarotonga of European usage), the first government for the whole island was the General Council formed under the British Resident in 1890, and her successor (1911) was of equal status to the other ariki. The "Kingdom of Rarotonga, 1858" rests on a blog and a flag site cited in enwiki. No paramount government (R1 a, S149 D3 a); British protectorate 1888 (administration) (S149)',
       reason_zh='拉罗汤加分为三部落区（瓦卡：特奥奥汤加、塔基图穆、普艾库拉），由五六位地位相等之阿里基统治；马凯阿·塔考至19世纪80年代方获最高地位（欧洲人所称之拉罗汤加女王），全岛首个政府为1890年英国驻扎官主持下成立之总议会，其继任者（1911年）与其他阿里基地位相等。“1858年拉罗汤加王国”之说出于英文维基所引之博客与旗帜网站。无最高政府（R1 a，S149 D3 a）；1888年为英国保护国（管辖区）（S149）')
if A4:
    XL(name_en='Ralik chain (the iroijlaplap)', name_zh='拉利克列岛（伊罗伊拉普拉普）', start=1855, end=1885, start_precision='circa', region_id=MIC, outcome='i1', related_polity_id=MHL, source='enwiki;hezel_marshalls',
       reason_en='The paramount chief Kaibuke ruled the Ralik chain with tribute fleets (fl. 1855, died 1863), but his succession was disputed between Kabua of Jaluit and Loeak until the German protectorate (1885), whose treaty was signed by several chiefs: a single paramount government under a dated ruler is shown only for about eight years (R1 a, S149 D4 a). The Ratak chain (Lamari of Aur, fl. 1817–1825) is treated alike (S149)',
       reason_zh='最高酋长凯布克以纳贡船队统治拉利克列岛（1855年在位，1863年卒），但其继位为贾卢伊特之卡布阿与洛埃克所争，直至德国保护（1885年），其条约由数位酋长签署：有年代之统治者下之单一最高政府仅可证约八年（R1 a，S149 D4 a）。拉塔克列岛（奥尔之拉马里，1817—1825年在位）同此（S149）')

# ------------------------------------------------------------------ 10. flags (§7c, strict; rows in notes/review/S3-G03-flag-check.csv)
F = lambda pid, s, e, f, en, zh, nen, nzh, ev_='official', cert='probable': d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source='enwiki', name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)
F(COK, 1973, 1979, 'Flag of the Cook Islands (1973-1979).svg', 'Flag of the Cook Islands (1973–1979)', '库克群岛旗（1973—1979年）', 'Green with fifteen gold stars in a circle, chosen by competition in 1973 and first raised on 24 January 1974 (enwiki "Flag of the Cook Islands"; the row follows the gallery date of 23 July 1973).', '绿底，十五颗金星成环，1973年经竞赛选定，1974年1月24日首次升起（英文维基“库克群岛旗”；行之年代依图库所载1973年7月23日）。')
F(COK, 1979, '', 'Flag of the Cook Islands.svg', 'Flag of the Cook Islands', '库克群岛旗', 'Blue Ensign with a ring of fifteen white stars, from 4 August 1979.', '蓝船旗，饰十五颗白星成环，1979年8月4日起。')
F(NRU, 1968, '', 'Flag of Nauru.svg', 'Flag of Nauru', '瑙鲁国旗', 'Blue with a gold stripe and a twelve-pointed white star, adopted at independence (31 January 1968).', '蓝底，金色横条与十二角白星，独立时（1968年1月31日）采用。')
F(TUV, 1978, 1995, 'Flag of Tuvalu.svg', 'Flag of Tuvalu', '图瓦卢国旗', 'Light blue with the Union Jack and nine stars, adopted at independence (1 October 1978).', '浅蓝底，饰英国国旗与九颗星，独立时（1978年10月1日）采用。')
F(TUV, 1995, 1997, 'Flag of Tuvalu (1995–1997).svg', 'Flag of Tuvalu (1995–1997)', '图瓦卢国旗（1995—1997年）', 'The republican flag of the Latasi government without the Union Jack, in the version of 22 December 1995 – 11 April 1997; its first version (1 October – 22 December 1995, Commons "Flag of Tuvalu (1995).svg") is not given a row of its own (flag rows are keyed by year).', '拉塔西政府去除英国国旗之共和式国旗，取1995年12月22日—1997年4月11日之版本；其初版（1995年10月1日—12月22日，Commons“Flag of Tuvalu (1995).svg”）不另立行（旗帜行以年份为键）。')
F(TUV, 1997, '', 'Flag of Tuvalu.svg', 'Flag of Tuvalu', '图瓦卢国旗', 'The independence flag restored by the Paeniu government on 11 April 1997.', '帕埃纽政府于1997年4月11日恢复之独立国旗。')
F(KIR, 1979, '', 'Flag of Kiribati.svg', 'Flag of Kiribati', '基里巴斯国旗', 'Frigatebird over the rising sun and the waves, hoisted at independence (12 July 1979).', '旭日与波浪之上之军舰鸟，独立时（1979年7月12日）升起。')
F(FSM, 1986, '', 'Flag of the Federated States of Micronesia.svg', 'Flag of the Federated States of Micronesia', '密克罗尼西亚联邦国旗', 'Light blue with four white stars, adopted on 30 November 1978; recorded from 1986.', '浅蓝底饰四颗白星，1978年11月30日采用；自1986年记录。')
F(MHL, 1986, '', 'Flag of the Marshall Islands.svg', 'Flag of the Marshall Islands', '马绍尔群岛国旗', 'Blue with orange and white rays and a 24-pointed star, adopted on 1 May 1979; recorded from 1986.', '蓝底饰橙白二光带与二十四角星，1979年5月1日采用；自1986年记录。')
F(PLW, 1994, '', 'Flag of Palau.svg', 'Flag of Palau', '帕劳国旗', 'Light blue with an off-centre golden moon, adopted on 1 January 1981; recorded from 1994.', '浅蓝底饰偏中之金月，1981年1月1日采用；自1994年记录。')

# ------------------------------------------------------------------ 11. administrations (W10, standards v1.46 §7b D13): non-polity territories over the batch's land
def ADM(en, zh, typ, s, e, admins, codes, src, nen, nzh, native='', cert='certain', wd=''):
    kw = dict(present_day_codes=codes, certainty=cert, note_en=nen, note_zh=nzh)
    if native:
        kw['native_polity_id'] = native
    if wd:
        kw['wikidata'] = wd
    return d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=admins, source=src, **kw)
ADMIN = []
# French Polynesia
ADMIN.append(ADM('French protectorate of Tahiti', '法国保护下之塔希提', 'protectorate', 1842, 1880, [FRJ, FR2R, FR2E, FR3], 'FRA', 'enwiki;britannica_fpolynesia',
    'From Queen Pōmare IV\'s acceptance of the protectorate (9 September 1842) to the annexation (29 June 1880): Tahiti, Moʻorea and the dependencies under a French commissioner, the Pōmare monarchy continuing beside him; the July Monarchy, the Second Republic, the Second Empire and the Third Republic in turn.', '自女王波马雷四世接受保护（1842年9月9日）至兼并（1880年6月29日）：塔希提、莫雷阿及属地由法国专员治理，波马雷君主制与之并存；先后为七月王朝、第二共和国、第二帝国与第三共和国。',
    native=TAH))
ADMIN.append(ADM('French Establishments in Oceania', '法属大洋洲', 'colony', 1880, 1946, [FR3, FR4], 'FRA', 'enwiki;britannica_fpolynesia;worldstatesmen_fpolynesia',
    'Tahiti annexed on 29 June 1880, the Gambier Islands 1881, the Leeward Islands 1888, Rurutu and Rimatara 1900–1901; the Marquesas from 1842. Free France held the colony from 1940 (not a polity in the data): the Third Republic is listed to 1940, the Fourth from 1944.', '塔希提1880年6月29日被兼并，甘比尔群岛1881年，背风群岛1888年，鲁鲁图与里马塔拉1900—1901年；马克萨斯自1842年。1940年起自由法国据有该殖民地（数据中非政权）：列第三共和国至1940年，第四共和国自1944年。'))
ADMIN.append(ADM('French Polynesia', '法属波利尼西亚', 'colony', 1946, '', [FR4, FR5], 'FRA', 'enwiki',
    'An overseas territory from 1946 (named French Polynesia from 1957), with internal autonomy from 1984 and an overseas country (collectivity) from 2004; site of the French nuclear tests at Moruroa and Fangataufa (1966–1996).', '1946年起为海外领地（1957年起称法属波利尼西亚），1984年起内部自治，2004年起为海外国家（集体）；法国于穆鲁罗瓦与方阿陶法进行核试验之地（1966—1996年）。', wd='Q30971'))
ADMIN.append(ADM('French protectorate of Mangareva', '法国保护下之芒阿雷瓦', 'protectorate', 1871, 1881, [FR3], 'FRA', 'enwiki',
    'From the agreement of 30 November 1871 to the annexation (21 February 1881), the regents ruling under French protection.', '自1871年11月30日之协定至兼并（1881年2月21日），诸摄政在法国保护下执政。', native=MAN))
# Cook Islands
ADMIN.append(ADM('Cook Islands (British protectorate)', '库克群岛（英国保护国）', 'protectorate', 1888, 1901, [UK], 'COK', 'enwiki;ck_history',
    'Declared over the Southern Group at the request of Queen Makea Takau (1888); a British Resident from 1891 with a federal parliament of the ariki (Cook Islands Federation, 1891); annexed to New Zealand (deed of cession 1900, boundaries extended 11 June 1901).', '应女王马凯阿·塔考之请宣布于南部群岛（1888年）；1891年起设英国驻扎官及阿里基之联邦议会（库克群岛联邦，1891年）；并入新西兰（1900年割让书，1901年6月11日扩展疆界）。',
    native=RAR or '', cert='certain'))
ADMIN.append(ADM('Cook Islands under New Zealand', '新西兰治下之库克群岛', 'colony', 1901, 1973, [UK, NZL], 'COK', 'enwiki',
    'Part of New Zealand from 1901 under a Resident Commissioner, self-governing in free association from 4 August 1965 until the Cook Islands acted as a state in its own right (1973); New Zealand is counted with the United Kingdom until the Statute of Westminster took effect for it (1947, §7b D2).', '1901年起为新西兰之一部，由驻地专员治理，1965年8月4日起为自由联系之自治，至库克群岛以自身名义行事（1973年）；新西兰在《威斯敏斯特法令》对其生效（1947年，§7b D2）以前计入英国。'))
# Nauru
ADMIN.append(ADM('German Nauru', '德属瑙鲁', 'colony', 1888, 1914, [GER], 'NRU', 'enwiki',
    'Annexed by Germany on 2 October 1888 and attached to the Marshall Islands protectorate, later German New Guinea; phosphate mining from 1906; occupied by Australia in November 1914.', '1888年10月2日为德国兼并，隶属马绍尔群岛保护领，后属德属新几内亚；1906年起开采磷酸盐；1914年11月为澳大利亚占领。'))
ADMIN.append(ADM('Nauru under Australian military occupation', '澳大利亚军事占领下之瑙鲁', 'military_occupation', 1914, 1920, [UK], 'NRU', 'enwiki',
    'Occupied by Australian forces in November 1914 until the mandate took effect; Australia, a dominion before it adopted the Statute of Westminster (1942), is counted with the United Kingdom (§7b D2).', '1914年11月为澳大利亚军队占领，至委任统治生效；澳大利亚在采纳《威斯敏斯特法令》（1942年）以前为自治领，计入英国（§7b D2）。'))
ADMIN.append(ADM('Territory of Nauru (League of Nations mandate)', '瑙鲁领地（国际联盟委任统治地）', 'mandate', 1920, 1947, [UK, AUS], 'NRU', 'enwiki',
    'A C-class mandate conferred on the British Empire (Britain, Australia and New Zealand), administered by Australia; the British Phosphate Commission. The Japanese occupation of 1942–1945 interrupted it. Counted with the United Kingdom to 1942, then with Australia.', '授予大英帝国（英国、澳大利亚与新西兰）之C类委任统治地，由澳大利亚管理；英国磷酸盐委员会。1942—1945年日本占领中断之。1942年以前计入英国，其后计入澳大利亚。'))
ADMIN.append(ADM('Japanese occupation of Nauru', '日本占领瑙鲁', 'military_occupation', 1942, 1945, [JAP], 'NRU', 'enwiki',
    'Occupied by Japan on 26 August 1942 until the surrender of 13 September 1945; two-thirds of the Nauruans were deported to Chuuk.', '1942年8月26日为日本占领，至1945年9月13日投降；三分之二瑙鲁人被流放至丘克。', wd='Q2072172'))
ADMIN.append(ADM('Trust Territory of Nauru', '瑙鲁托管领土', 'trust_territory', 1947, 1968, [AUS, UK, NZL], 'NRU', 'enwiki',
    'A United Nations trust territory under Australia, Britain and New Zealand jointly, administered by Australia, from 1 November 1947 to independence (31 January 1968).', '1947年11月1日至独立（1968年1月31日）由澳大利亚、英国与新西兰共同托管、澳大利亚管理之联合国托管领土。'))
# Gilbert and Ellice Islands
ADMIN.append(ADM('Gilbert and Ellice Islands Protectorate', '吉尔伯特和埃利斯群岛保护国', 'protectorate', 1892, 1916, [UK], 'KIR;TUV', 'enwiki;worldstatesmen_kiribati',
    'The Gilbert Islands (27 May 1892) and the Ellice Islands (October 1892) under a Resident Commissioner within the British Western Pacific Territories; Banaba annexed in 1900–1901.', '吉尔伯特群岛（1892年5月27日）与埃利斯群岛（1892年10月）由驻地专员治理，隶属英属西太平洋领地；巴纳巴于1900—1901年被兼并。'))
ADMIN.append(ADM('Gilbert and Ellice Islands Colony', '吉尔伯特和埃利斯群岛殖民地', 'colony', 1916, 1976, [UK], 'KIR;TUV', 'enwiki',
    'A crown colony from 1916, with the Line and Phoenix Islands added later; the Ellice Islands separated as Tuvalu (1975–1976); the Gilbert Islands colony from 1976.', '1916年起为直辖殖民地，后增莱恩与菲尼克斯群岛；埃利斯群岛分出为图瓦卢（1975—1976年）；1976年起为吉尔伯特群岛殖民地。', wd='Q1050859'))
ADMIN.append(ADM('Japanese occupation of the Gilbert Islands', '日本占领吉尔伯特群岛', 'military_occupation', 1941, 1943, [JAP], 'KIR', 'enwiki',
    'Japan occupied Butaritari, Tarawa and later Banaba from December 1941 until the battles of Tarawa and Makin (November 1943); Banaba was held until 1945.', '日本自1941年12月占领布塔里塔里、塔拉瓦及后来之巴纳巴，至塔拉瓦与马金之战（1943年11月）；巴纳巴被据至1945年。'))
ADMIN.append(ADM('Colony of Tuvalu', '图瓦卢殖民地', 'colony', 1976, 1978, [UK], 'TUV', 'enwiki',
    'The Ellice Islands, separated from the Gilberts (1 October 1975, formally 1 January 1976), until independence (1 October 1978).', '埃利斯群岛自吉尔伯特群岛分出（1975年10月1日，正式于1976年1月1日），至独立（1978年10月1日）。'))
ADMIN.append(ADM('Gilbert Islands colony', '吉尔伯特群岛殖民地', 'colony', 1976, 1979, [UK], 'KIR', 'enwiki',
    'The colony after the separation of the Ellice Islands, self-governing from 1977, until independence as Kiribati (12 July 1979).', '埃利斯群岛分出后之殖民地，1977年起自治，至以基里巴斯之名独立（1979年7月12日）。'))
# Micronesia (the South Seas Mandate, the US military government and the Trust Territory are A0062–A0064, G01 close)
ADMIN.append(ADM('Spanish Caroline and Palau Islands', '西属加罗林与帕劳群岛', 'colony', 1885, 1899, [ESP], 'FSM;PLW', 'enwiki;leeling_kosrae',
    'Part of the Spanish East Indies after the papal arbitration of the Carolines Question (1885), with posts at Pohnpei (1886) and Yap; Spain did not govern Kosrae\'s internal affairs; sold to Germany in 1899.', '加罗林群岛问题经教皇仲裁（1885年）后属西属东印度，在波纳佩（1886年）与雅浦设站；西班牙未治理科斯雷内政；1899年售予德国。'))
ADMIN.append(ADM('Marshall Islands Protectorate', '马绍尔群岛保护领', 'protectorate', 1885, 1914, [GER], 'MHL', 'enwiki;hezel_marshalls',
    'German protectorate by the treaty with the Ralik chiefs at Jaluit (15 October 1885), administered by the Jaluit Company and later as part of German New Guinea, until the Japanese occupation (1914).', '依于贾卢伊特与拉利克诸酋长所订之条约（1885年10月15日）为德国保护领，由贾卢伊特公司管理，后属德属新几内亚，至日本占领（1914年）。'))
ADMIN.append(ADM('German Caroline and Palau Islands', '德属加罗林与帕劳群岛', 'colony', 1899, 1914, [GER], 'FSM;PLW', 'enwiki',
    'Bought from Spain by the German–Spanish Treaty (1899) and governed as part of German New Guinea; the Sokehs rebellion on Pohnpei (1910–1911); occupied by Japan in October 1914.', '依《德西条约》（1899年）自西班牙购得，作为德属新几内亚之一部治理；波纳佩之索凯斯起事（1910—1911年）；1914年10月为日本占领。'))
ADMIN.append(ADM('Japanese occupation of Micronesia (1914–1920)', '日本占领密克罗尼西亚（1914—1920年）', 'military_occupation', 1914, 1920, [JAP], 'FSM;PLW;MHL', 'enwiki',
    'The Japanese navy occupied the German islands in October 1914 and governed them until the mandate (1920; A0062).', '日本海军于1914年10月占领德属诸岛并治理之，至委任统治（1920年；A0062）。'))

# ------------------------------------------------------------------ 11a. relations of the new polities
if A1:
    d.add_relation(RAI, BOB, 'split_from', start='1812', source='enwiki', certainty='probable', note_en='Tamatoa III regained full sovereignty over Raiatea at the death of Tapoa I (1812)', note_zh='塔波阿一世去世时塔马托阿三世恢复对赖阿特阿之完全主权（1812年）')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(FSM, 'Micronesia', 'same', 'Q3359409', 'Snapshots 1987–2024 (459 km²); Cliopatria\'s Wikidata item Q3359409 is not the state\'s item (Q702): date_check', '快照1987—2024年（459平方公里）；Cliopatria之维基数据条目Q3359409非该国条目（Q702）：date_check')
CW(PLW, 'Palau', 'same', 'Q695', 'Snapshots 1996–2024 (659 km² with coastal waters; this polity from 1994)', '快照1996—2024年（含近岸水域659平方公里；本政权自1994年）')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #26 Republic of Ghana 1993– (a typical
#     current state) and, for the region, the B1 island kingdoms (S148: Tonga, Samoa, Niue, the Hawaiian kingdoms) and the G02 island states.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
T_STONE = g('C', 'Stone-tool Polynesian technology with large voyaging and war canoes.', '波利尼西亚石器技术，有大型航海与作战独木舟。')
T_STONE_D = g('D', 'Stone-tool technology; few innovations beyond regional norms.', '石器技术；鲜有超出区域常规之创新。')
TD = g('D', 'Little modern industry or technical capacity; imports equipment.', '现代工业与技术能力甚少；设备依赖进口。')
MD = g('D', 'No army; defence by treaty partners.', '无军队；防务依赖条约伙伴。')
MD_US = g('D', 'No army; defence by the United States under the Compact.', '无军队；依条约由美国负责防务。')
S_CULT = g('C', 'Society Islands culture of marae, chant and tattoo, of regional reach.', '社会群岛之马拉埃、颂歌与纹身文化，影响及于区域。')
RT = {}
RT[SAU] = {1100: CC(le('C', 'seasonal tribute of breadfruit, yams and fish to Nan Madol.', '面包果、薯蓣与鱼之季节性贡赋输往南马都尔。'),
                    le('D', 'tradition says the rulers never waged war.', '传说诸主从不用兵。'),
                    g('B', 'Nan Madol\'s basalt islets, unique megalithic architecture in the Pacific.', '南马都尔之玄武岩小岛，太平洋独有之巨石建筑。'),
                    g('C', 'Quarried and moved basalt columns without metal tools.', '无金属工具而采运玄武岩石柱。'),
                    le('C', 'one ruler over three divisions with a title system.', '一主统三区，设称号体系。'),
                    le('C', 'tribute demands remembered as oppressive.', '贡赋之索传为苛重。'))}
RT[TAH] = {1788: CC(g('C', 'Pork and provisions traded to ships and New South Wales.', '向船只与新南威尔士贸易猪肉与补给。'),
                    g('C', 'Unified Tahiti with muskets; lost it to rival chiefs in 1808.', '凭火枪统一塔希提；1808年失于诸敌酋。'), S_CULT,
                    g('C', 'Adopted firearms and European boats.', '采用火器与欧洲船只。'),
                    g('C', 'Paramountcy over rival chiefs, often contested.', '对诸敌酋之最高权，常受挑战。'),
                    g('C', 'War and new diseases cut the population.', '战争与新疾病使人口减少。')),
           1815: CC(g('C', 'Mission plantations, sugar and coconut oil for trade.', '传教团种植园、蔗糖与椰油贸易。'), g('C', 'Royal forces kept order; the French navy imposed the protectorate.', '王军维持秩序；法国海军强加保护。'),
                    g('C', 'Printing in Tahitian from 1817 and a Christian culture.', '1817年起塔希提语印刷与基督教文化。'), g('C', 'Printing press, sugar mill and Western building.', '印刷机、糖坊与西式建筑。'),
                    g('C', 'Written code of 1819 and an assembly from 1824.', '1819年成文法与1824年起之会议。'),
                    g('B', 'Mission schools made most of the people literate.', '传教学校使民众多能识字。'))}
RT[COK] = {1973: CC(g('C', 'Tourism, pearls and aid; above the regional average income.', '旅游、珍珠与援助；收入高于区域平均。'), MD,
                    g('C', 'Cook Islands Māori culture of regional reach.', '库克群岛毛利文化，影响及于区域。'), TD,
                    g('B', 'Parliamentary government; courts removed a fraudulent premier.', '议会政府；法院罢免舞弊之总理。'),
                    g('B', 'Free schooling and health care; New Zealand citizenship.', '免费教育与医疗；享新西兰公民身份。')),
           2001: CC(g('C', 'Tourism-led economy, rated high income by the OECD in 2019.', '以旅游为主之经济，2019年经合组织列为高收入。'), MD,
                    g('C', 'Cook Islands Māori culture of regional reach.', '库克群岛毛利文化，影响及于区域。'), TD,
                    g('B', 'Stable elected governments and a widening foreign policy.', '稳定之民选政府与日益扩展之外交。'),
                    g('B', 'High literacy and life expectancy for the Pacific.', '识字率与预期寿命在太平洋地区居高。'))}
RT[NRU] = {1968: CC(g('B', 'Phosphate gave one of the highest incomes per head in the world.', '磷酸盐带来全球最高之人均收入之一。'), MD,
                    g('C', 'Nauruan culture of local reach.', '瑙鲁文化，影响限于本地。'), TD,
                    g('C', 'Stable rule under one leader for two decades.', '一位领导人二十年之稳定统治。'),
                    g('B', 'Free housing, health care and schooling from phosphate revenue.', '以磷酸盐收入提供免费住房、医疗与教育。')),
           1989: CC(g('C', 'Phosphate declining; trust funds lost in bad investments.', '磷酸盐衰减；信托基金因投资失当而亏损。'), MD,
                    g('C', 'Nauruan culture of local reach.', '瑙鲁文化，影响限于本地。'), TD,
                    g('D', 'Fourteen changes of president in twelve years.', '十二年间总统更替十四次。'),
                    g('C', 'Services cut as revenues fell; obesity and diabetes widespread.', '收入下降致服务削减；肥胖与糖尿病普遍。')),
           2001: CC(g('C', 'Collapse in the 2000s; revival on detention-centre and fishing revenue.', '21世纪00年代崩溃；凭拘留中心与渔业收入复苏。'), MD,
                    g('C', 'Nauruan culture of local reach.', '瑙鲁文化，影响限于本地。'), TD,
                    g('C', 'Elected governments; restrictions on courts and press after 2014.', '民选政府；2014年后限制法院与新闻。'),
                    g('C', 'Basic services restored with Australian aid.', '在澳大利亚援助下恢复基本服务。'))}
RT[TUV] = {1978: CC(g('D', 'Among the smallest economies; trust fund, licences and the .tv domain.', '最小经济体之一；信托基金、捕鱼许可与.tv域名。'), MD,
                    g('C', 'Tuvaluan culture, known abroad through climate diplomacy.', '图瓦卢文化，借气候外交为外界所知。'), TD,
                    g('C', 'Parliamentary government without parties; frequent changes by no-confidence.', '无政党之议会政府；常因不信任案更替。'),
                    g('C', 'Basic schooling and health care; overcrowding on Funafuti.', '基础教育与医疗；富纳富提过度拥挤。'))}
RT[KIR] = {1979: CC(g('D', 'Copra, fishing licences and the phosphate reserve fund.', '椰干、捕鱼许可与磷酸盐储备基金。'), MD,
                    g('C', 'Gilbertese culture of local reach.', '基里巴斯文化，影响限于本地。'), TD,
                    g('C', 'Elected presidents and peaceful transfers of power.', '民选总统与和平交接权力。'),
                    g('C', 'Basic services; crowding on South Tarawa.', '基本服务；南塔拉瓦拥挤。')),
           2003: CC(g('D', 'Aid, fishing licences and remittances; low income.', '援助、捕鱼许可与侨汇；低收入。'), MD,
                    g('C', 'Gilbertese culture, known abroad through climate diplomacy.', '基里巴斯文化，借气候外交为外界所知。'), TD,
                    g('C', 'Peaceful elections; disputed suspension of judges after 2022.', '和平选举；2022年后停职法官引发争议。'),
                    g('C', 'Basic services; water and health strained on South Tarawa.', '基本服务；南塔拉瓦供水与医疗紧张。'))}
for pid, ec1, ec2 in [(FSM, 'Compact grants and fishing licences; lower-middle income.', 'Compact grants and trust fund; emigration reduced the people.'),
                      (MHL, 'Compact grants and the Kwajalein lease; lower-middle income.', 'Compact grants, the trust fund and the ship registry.')]:
    RT[pid] = {1986: CC(g('C', ec1, '条约援款与' + ('捕鱼许可；中低收入。' if pid == FSM else '夸贾林租金；中低收入。')), MD_US,
                        g('C', 'Island cultures of local reach.', '诸岛文化，影响限于本地。'), TD,
                        g('C' if pid == FSM else 'B', 'Federal government among four states with strong local chiefs.' if pid == FSM else 'Stable parliamentary government with a council of chiefs.',
                          '四州联邦政府，地方酋长势力强。' if pid == FSM else '设酋长会议之稳定议会政府。'),
                        g('C' if pid == FSM else 'B', 'Basic schooling and health care funded by the Compact.' if pid == FSM else 'Schools and clinics funded by the Compact; nuclear health claims.',
                          '条约资助之基础教育与医疗。' if pid == FSM else '条约资助之学校与诊所；核辐射健康索赔。')),
               2004: CC(g('C', ec2, '条约援款与信托基金；移民使人口减少。' if pid == FSM else '条约援款、信托基金与船舶登记。'), MD_US,
                        g('C', 'Island cultures of local reach.', '诸岛文化，影响限于本地。'), TD,
                        g('C' if pid == FSM else 'B', 'Elected federal government; Chuuk\'s secession movement.' if pid == FSM else 'Peaceful elections and changes by no-confidence votes.',
                          '民选联邦政府；丘克之分离运动。' if pid == FSM else '和平选举与不信任投票之更替。'),
                        g('C' if pid == FSM else 'B', 'Basic services; many leave for US schooling and care.' if pid == FSM else 'Services funded by the Compact; free movement to the United States.',
                          '基本服务；多人赴美求学求医。' if pid == FSM else '条约资助之服务；可自由移居美国。'))}
RT[PLW] = {1994: CC(g('C', 'Tourism and Compact aid; upper-middle income.', '旅游与条约援助；中高收入。'), MD_US,
                    g('C', 'Palauan culture of local reach.', '帕劳文化，影响限于本地。'), TD,
                    g('B', 'Stable presidential democracy.', '稳定之总统制民主。'), g('B', 'High literacy and services for the region.', '识字率与服务在区内居高。')),
           2006: CC(g('C', 'Tourism, marine-sanctuary policy and Compact funds; high income from 2019.', '旅游、海洋保护区政策与条约资金；2019年起高收入。'), MD_US,
                    g('C', 'Palauan culture; the national marine sanctuary of global note.', '帕劳文化；国家海洋保护区受全球关注。'), TD,
                    g('B', 'Stable presidential democracy.', '稳定之总统制民主。'), g('B', 'High literacy and life expectancy for the region.', '识字率与预期寿命在区内居高。'))}
RT[HUA] = {1760: CC(g('C', 'Breadfruit, taro and pigs; provisioned Cook\'s ships.', '面包果、芋头与猪；为库克船队提供补给。'), g('C', 'Island warriors; the king\'s father fell fighting Puni.', '岛上战士；国王之父战死于对普尼之战。'), S_CULT, T_STONE,
                    g('C', 'Ariʻi rahi under regents and chiefly councils.', '摄政与酋长会议辅佐之阿里伊拉希。'), g('C', 'Chiefly order; epidemics after contact.', '酋领秩序；接触后之疫病。')),
           1815: CC(g('C', 'Mission trade in coconut oil and arrowroot.', '传教团之椰油与竹芋贸易。'), g('C', 'Repelled a French landing in 1846.', '1846年击退法军登陆。'),
                    g('C', 'Christian culture and printing in Tahitian.', '基督教文化与塔希提语印刷。'), T_STONE_D,
                    g('C', 'Queen with chiefs under a written code.', '女王与诸酋依成文法典施政。'), g('C', 'Mission schools; literacy spread.', '传教学校；识字普及。')),
           1852: CC(g('D', 'Small trade in copra and produce.', '椰干与农产品小宗贸易。'), g('D', 'Factional fighting; no standing force.', '派系相斗；无常备武力。'),
                    g('C', 'Christian culture in Tahitian.', '塔希提语之基督教文化。'), T_STONE_D,
                    g('D', 'Kings deposed in civil wars; district governors held power.', '诸王于内战中被废；区长掌权。'), g('C', 'Mission schools; population about 1,500.', '传教学校；人口约1,500。'))}
RT[RAI] = {1812: CC(g('C', 'Mission trade and the new town of Uturoa.', '传教团贸易与新镇乌图罗阿。'), g('C', 'Won the Mamaia war against Tahaa and Bora Bora (1832).', '在马马伊亚战争中胜塔哈阿与波拉波拉（1832年）。'),
                    g('C', 'Taputapuatea\'s prestige yielding to Christian culture.', '塔普塔普阿泰阿之声望让位于基督教文化。'), T_STONE_D,
                    g('C', 'King with a written code from 1820.', '国王依1820年起之成文法施政。'), g('C', 'Mission schools; epidemics.', '传教学校；疫病。')),
           1847: CC(g('D', 'Small trade in copra and produce.', '椰干与农产品小宗贸易。'), g('D', 'No standing force; factional fighting.', '无常备武力；派系相斗。'),
                    g('C', 'Christian culture in Tahitian.', '塔希提语之基督教文化。'), T_STONE_D,
                    g('D', 'Kings repeatedly deposed by district governors.', '诸王屡为区长所废。'), g('C', 'Mission schools; population about 3,000.', '传教学校；人口约3,000。')),
           1888: CC(g('D', 'Subsistence in the resistance-held interior.', '抵抗者所据内地之自给经济。'), g('C', 'Held off the French for nine years by guerrilla war.', '以游击战抵御法军九年。'),
                    g('C', 'Christian culture in Tahitian.', '塔希提语之基督教文化。'), T_STONE_D,
                    g('D', 'Rebel government of one chief beside a figurehead queen.', '一酋长之抵抗政府与名义女王并立。'), g('D', 'War and exile of the resisters.', '战争与抵抗者之流放。'))}
RT[BOB] = {1763: CC(g('C', 'Tribute and lands taken from the conquered islands.', '取自被征服诸岛之贡赋与土地。'), g('B', 'Conquered Tahaa and Raiatea; feared across the Leeward Islands.', '征服塔哈阿与赖阿特阿；为背风群岛所畏。'),
                    S_CULT, T_STONE, g('C', 'Conqueror ruling through lieutenants such as Orio.', '征服者经奥里奥等副手统治。'), g('C', 'Conquered islanders lost their lands.', '被征服岛民失其土地。')),
           1786: CC(g('C', 'Island agriculture and tribute.', '岛上农业与贡赋。'), g('C', 'Tapoa I retook Raiatea, Tahaa and Bora Bora.', '塔波阿一世复取赖阿特阿、塔哈阿与波拉波拉。'),
                    S_CULT, T_STONE, g('C', 'Divided rule after Puni, reunited by Tapoa I.', '普尼之后分治，由塔波阿一世复合。'), g('C', 'Wars and epidemics.', '战争与疫病。')),
           1812: CC(g('D', 'Small trade in copra and produce.', '椰干与农产品小宗贸易。'), g('D', 'Lost the Mamaia war (1832); no standing force.', '马马伊亚战争败北（1832年）；无常备武力。'),
                    g('C', 'Christian culture in Tahitian.', '塔希提语之基督教文化。'), T_STONE_D,
                    g('C', 'Politically stable island kingdom under a written code.', '依成文法典施政、政局稳定之岛国。'), g('C', 'Mission schools.', '传教学校。'))}
RT[MAN] = {1825: CC(le('C', 'breadfruit and fishing; frequent food shortages.', '面包果与渔业；常有粮荒。'), le('C', 'inter-clan wars.', '氏族间战争。'),
                    le('C', 'carved images and marae of East Polynesian style.', '东波利尼西亚风格之雕像与马拉埃。'), T_STONE_D,
                    le('C', 'king with vassal kings and a priest-regent.', '国王与藩王及祭司摄政。'), le('D', 'famine and cannibalism recorded.', '记有饥荒与食人。')),
           1836: CC(g('D', 'Pearl shell trade; food neglected for building works.', '珍珠贝贸易；因营建而荒废粮食。'), g('D', 'No force.', '无武力。'),
                    g('B', 'Over a hundred stone churches and convents; the largest church in the Pacific.', '百余座石砌教堂与修院；太平洋最大之教堂。'),
                    g('C', 'Coral-stone building introduced by the mission.', '传教团引入之珊瑚石建筑。'), g('C', 'Mission theocracy beside the king.', '国王旁之传教神权。'),
                    g('D', 'Forced labour, famine and population collapse.', '强迫劳动、饥荒与人口锐减。'))}
RT[KOS] = {1800: CC(g('C', 'Breadfruit, taro and fish under royal land ownership.', '王有土地制下之面包果、芋头与鱼。'), g('D', 'No war recorded; a small force.', '无战事记载；武力有限。'),
                    g('C', 'Royal city of Leluh with basalt walls and tombs.', '有玄武岩城墙与王陵之王城勒卢。'), g('C', 'Megalithic building and canals at Leluh.', '勒卢之巨石建筑与运河。'),
                    g('C', 'King owning all land, ruling through chiefs.', '国王拥有全岛土地，经酋长统治。'), g('C', 'Commoners as tenants of the nobles.', '平民为贵族之佃户。')),
           1852: CC(g('D', 'Whalers\' trade; agriculture shrank with the people.', '捕鲸者之贸易；农业随人口萎缩。'), g('D', 'No force.', '无武力。'),
                    g('C', 'Conversion to Congregational Christianity.', '改宗公理宗基督教。'), T_STONE_D,
                    g('D', 'Chiefly titles lapsed; royal authority collapsed.', '酋长称号废止；王权瓦解。'), g('D', 'Epidemics cut the population to under a thousand.', '疫病使人口降至千人以下。')),
           1874: CC(g('D', 'Subsistence and some copra.', '自给经济与少量椰干。'), g('D', 'No force.', '无武力。'),
                    g('C', 'Christian village culture.', '基督教村落文化。'), T_STONE_D,
                    g('C', 'Elected Christian kings with the church.', '与教会共治之选举基督徒国王。'), g('D', 'Population at its low point.', '人口处于低点。'))}
RT[ABE] = {1840: CC(le('C', 'copra and tribute from Kuria and Aranuka.', '椰干及库里亚与阿拉努卡之贡赋。'), le('C', 'warrior clan holding three atolls.', '据三环礁之武士氏族。'),
                    le('C', 'Gilbertese maneaba culture.', '基里巴斯会堂文化。'), T_STONE_D, le('C', 'hereditary uea beside the councils of old men.', '世袭乌埃阿与长老会议并存。'), le('C', 'customary order.', '习惯秩序。')),
           1850: CC(g('C', 'Royal monopoly of the largest copra output in the Gilberts.', '王室专营吉尔伯特最大之椰干产出。'), g('C', 'Firearms crushed revolts; held Nonouti briefly.', '以火器镇压叛乱；短暂占据诺诺乌蒂。'),
                    g('C', 'Gilbertese culture; the court of Stevenson\'s "last tyrant".', '基里巴斯文化；史蒂文森笔下“末代暴君”之宫廷。'), g('C', 'Imported guns, ships and a stone palace.', '输入枪炮、船只并建石宫。'),
                    g('B', 'Centralised autocracy unprecedented in the Gilberts.', '吉尔伯特前所未有之集权专制。'), g('D', 'Massacres and the depopulation of Kuria and Aranuka.', '屠杀及库里亚与阿拉努卡之人口锐减。'))}
if RAR:
    RT[RAR] = {1858: CC(g('C', 'Mission trade in copra and fruit.', '传教团之椰干与水果贸易。'), g('D', 'No standing force.', '无常备武力。'), g('C', 'Christian culture in Rarotongan.', '拉罗汤加语之基督教文化。'), T_STONE_D,
                        g('C', 'Ariki under mission codes, without one island government.', '依传教法典施政之诸阿里基，无全岛统一政府。'), g('C', 'Mission schools.', '传教学校。'))}
if RAL:
    RT[RAL] = {1855: CC(g('C', 'Tribute and copra exchanged with traders.', '贡赋与同商人交换之椰干。'), g('C', 'Tribute fleets across the chain.', '巡行列岛之纳贡船队。'), g('C', 'Navigation with stick charts.', '以棍图导航。'), T_STONE_D,
                        g('D', 'Paramountcy disputed after 1863.', '1863年后最高首领之位有争。'), g('C', 'Customary order; mission schools from 1857.', '习惯秩序；1857年起有传教学校。'))}
RSRC = {SAU: 'enwiki', TAH: 'enwiki;britannica_fpolynesia', KOS: 'enwiki;leeling_kosrae', ABE: 'enwiki;worldstatesmen_kiribati', BOB: 'enwiki;britannica_fpolynesia'}
for pid in B2:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in B2:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B2:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S149 applied with', SW, 'adds:', NEW)
