"""S148 — S3-G03-B1: Hawaiʻi and West Polynesia. PROPOSED 2026-11-14. Report notes/sessions/2026-11-14-S148-G03-B1.md.
Template: changes/S145_G02_B11.py. Rules R1–R5 a (standards v1.48) applied without switches.

Batch: the Tuʻi Tonga (P00421), the Hawaiian Kingdom (P00906, with the Hawaiʻi island kingdom from c. 1490 under R5 a), the Republic
of Hawaii (P01047), the Kingdom of Tonga (19th century) (P01435), the Kingdom of Tonga (P01230), the Independent State of Samoa
(P01189), Niue (P01247). Adds: the Kingdoms of Maui, Oʻahu and Kauaʻi, the Kingdom of Samoa (R2 a), the Kingdom of Uvea, and under
D2 b the Kingdom of Manuʻa. Records: Molokaʻi, Sigave and Alo, Niue's patu-iki, and under D2 a the Tui Manuʻa.

Switches (recommendation first; see the report):
  D1 Kingdom of Kauaʻi, start: 'a' c. 1350, Kukona, the first ruler of whom a narrative tradition is told (his defeat of
                              Kalaunuiohua of Hawaiʻi; v1.16: a narrative source) | 'b' c. 1500, the era in which the other three
                              island kingdoms begin (the earlier names counted as genealogy only).
  D2 Tui Manuʻa: 'a' recorded i1: a nominal paramountcy (R1 a) — an 1874 official report found the Tui Manuʻa, like the Tui Aʻana
                              and Tui Atua, with "no more authority than the Alii, or chiefs of towns", and no holder is dated
                              before 1891 | 'b' add, 1891–1904 (Matelita to the cession of Manuʻa), tier A.
  D3 Kingdom of Uvea, start: 'a' c. 1600, the first local (Takumasiva) dynasty: the first line of hau (c. 1400–1600) was installed
                              from Tonga (I5 V1 against the Tuʻi Tonga) | 'b' c. 1400, Tauloko, the first hau.

Run from the repo root:  python changes/S148_G03_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3')
SW = {k: os.environ.get(f'S148_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S148')
DATE = '2026-11-14'
W = 'enwiki'
POL = 'reg.polynesia'
TTE, HAW, RHI, TON19, TON, WSM, NIU = 'P00421', 'P00906', 'P01047', 'P01435', 'P01230', 'P01189', 'P01247'
UK, USA, NZL, GER, FR3, FR4, FR5 = 'P00859', 'P00895', 'P01055', 'P01035', 'P01033', 'P01115', 'P01157'
KAUAI_START = 1350 if A1 else 1500
UVEA_START = 1600 if A3 else 1400

# ------------------------------------------------------------------ sources
for args in [
        ('kirch2010', 'Patrick V. Kirch, How Chiefs Became Kings: Divine Kingship and the Rise of Archaic States in Ancient Hawaiʻi (University of California Press, 2010); with the ANU Press summary in "Transforming Hawaiʻi", ch. 1', 'https://press-files.anu.edu.au/downloads/press/n4217/html/ch01.xhtml', DATE,
         'Read through the publisher\'s summary, the Project MUSE contents and the ANU Press chapter (search extracts): Hawaiian polities had become archaic states before Cook (1778–1779), first on Hawaiʻi Island and Maui; agricultural intensification reached its limit in the 16th century, around the reigns of ʻUmi-a-Līloa on Hawaiʻi and Piʻilani on Maui; Māʻilikūkahi\'s land order on Oʻahu. The book itself could not be read'),
        ('ebsco_hawaii_wars', 'EBSCO Research Starters, "Wars of Hawaiian Unification" (1782–1810)', 'https://www.ebsco.com/research-starters/history/wars-hawaiian-unification', DATE,
         'Read through a search extract: from 1782 to 1810 the rulers of the islands clashed until Kamehameha I consolidated rule; Kahekili seized Molokaʻi and defeated the ruler of Oʻahu; Kahekili died in mid-1794; Kamehameha subdued Maui (Kepaniwai, 1790); Kaumualiʻi surrendered his island in 1810 and was named governor'),
        ('britannica_tonga', 'Encyclopaedia Britannica, "History of Tonga"', 'https://www.britannica.com/topic/history-of-Tonga', DATE,
         'Read through search extracts: from at least the 10th century Tonga was ruled by the sacred Tuʻi Tonga; about 1470 the reigning Tuʻi Tonga transferred his temporal powers to his brother as Tuʻi Haʻa Takalaua; between 1799 and 1852 war and disorder; Tāufaʻāhau took the title King George Tupou I in 1845; constitution of 1875; British protectorate 1900'),
        ('statesman_1890', 'The Statesman\'s Year-Book 1890 and 1891, "Samoa" (Macmillan; Springer reprint)', 'https://rd.springer.com/content/pdf/10.1057/9780230253193_45.pdf', DATE,
         'Read through search extracts: reigning king Malietoa Laupepa, restored 9 November 1889; under the Berlin conference of 1889 a supreme court of one judge, styled Chief Justice of Samoa, appointed by the three powers; Samoans to elect their king and govern according to their own laws and customs'),
        ('nie_samoa', 'The New International Encyclopaedia (Dodd, Mead, 1902), "Samoan Islands" (Wikisource)', 'https://en.wikisource.org/wiki/The_New_International_Encyclop%C3%A6dia/Samoan_Islands', DATE,
         'Read through a search extract: the Act of Berlin (14 June 1889) proclaimed the independence and neutrality of the islands and the natives\' liberty to elect their king; a Supreme Court under a Chief Justice and a municipality of Apia whose president, like the Chief Justice, was nominated by the powers; the Chief Justice declared Malietoa Tanu rightful king (1899)'),
        ('ajhr_1874_samoa', 'Appendix to the Journals of the House of Representatives of New Zealand, 1874, A-3a, "Report on the Navigators\' Islands" (Papers Past)', 'https://dynamic-rsnz.natlib.govt.nz/imageserver/parliamentary/P29pZD1BSkhSMTg3NC1JLjEuMTM0JmdldHBkZj10cnVl', DATE,
         'Read through a search extract: no principal chief had authority over the whole group; three great chiefs held the title Tui, or King — Tui Manua, Tui Aana, Tui Atua — but "really have no more authority than the Alii, or chiefs of towns, all being controlled by the councillors of the towns"; formerly there was a Tui Samoa over the whole group'),
        ('worldstatesmen_samoa', 'B. Cahoon, WorldStatesmen.org, "Samoa" (read through a search extract; the site itself is refused by the workspace)', 'https://worldstatesmen.org/Samoa.html', DATE,
         'Read through a search extract: inauguration of the central government (Kingdom of Samoa) 21 August 1873; Berlin General Act 14 June 1889; Malietoa Laupepa 1875 (first time), November 1880 – 25 August 1887 (regent to 12 July 1881); Tupua Tamasese Titimaea January 1887 – 1889; the flags of the kingdom 1873–1900'),
        ('marist_wallis', 'Wikipedia mirror and French sources on the Protectorate of Wallis and Futuna, with the 1911 Encyclopaedia Britannica and the Statesman\'s Year-Book entries on Wallis Archipelago (search extracts)', 'https://en.wikipedia.org/wiki/Protectorate_of_Wallis_and_Futuna', DATE,
         'Read through search extracts: King Lavelua\'s requests for a French protectorate in 1842 were not taken up; Queen Amelia Tokagahahau signed the protectorate treaty ratified by France on 5 April 1887; Sigave and Alo signed on 16 February 1888; overseas territory from 29 July 1961; the Lavelua and the Futunan kings kept their customary authority')]:
    d.add_source(*args)
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for tid, en, zh, g, nen, nzh in [
        ('title.alii_nui', 'Aliʻi nui', '阿利伊努伊', 'm', 'Paramount ruler of a Hawaiian island or island group before the unified kingdom; kept untranslated (A.4)', '统一王国以前夏威夷一岛或数岛之最高统治者；保留原称（A.4）'),
        ('title.alii_nui_f', 'Aliʻi nui', '阿利伊努伊', 'f', 'Female paramount ruler of a Hawaiian island; kept untranslated (A.4)', '夏威夷一岛之女性最高统治者；保留原称（A.4）'),
        ('title.tui_haatakalaua', 'Tuʻi Haʻatakalaua', '图伊哈阿塔卡劳阿', 'm', 'Holder of the temporal power of the Tuʻi Tonga from about 1470; kept untranslated (A.4)', '约1470年起掌图伊汤加世俗权力者之称号；保留原称（A.4）'),
        ('title.tui_kanokupolu', 'Tuʻi Kanokupolu', '图伊卡诺库波卢', 'm', 'Holder of the temporal power in Tonga from the 17th century, the line of the Tupou kings; kept untranslated (A.4)', '17世纪起汤加世俗权力之执掌者，图普诸王所出之系；保留原称（A.4）'),
        ('title.lavelua', 'Lavelua', '拉韦卢阿', 'm', 'King of Uvea (Wallis); kept untranslated (A.4)', '乌韦阿（瓦利斯）国王；保留原称（A.4）'),
        ('title.lavelua_f', 'Lavelua', '拉韦卢阿', 'f', 'Queen regnant of Uvea (Wallis); kept untranslated (A.4)', '乌韦阿（瓦利斯）女王；保留原称（A.4）'),
        ('title.tui_manua', 'Tui Manuʻa', '图伊马努阿', 'm', 'Paramount title of the Manuʻa Islands; kept untranslated (A.4)', '马努阿群岛之最高称号；保留原称（A.4）'),
        ('title.tui_manua_f', 'Tui Manuʻa', '图伊马努阿', 'f', 'Paramount title of the Manuʻa Islands held by a woman; kept untranslated (A.4)', '女性所持之马努阿群岛最高称号；保留原称（A.4）')]:
    if tid.startswith('title.tui_manua') and A2:
        continue  # used only by the Kingdom of Manuʻa (D2 b)
    d.add_term('titles', id=tid, en=en, zh=zh, gender=g, source=W, note_en=nen, note_zh=nzh)
d.add_term('languages', id='lang.wallisian', en='Wallisian', zh='瓦利斯语', parent='lang.polynesian', level='language', iso639_3='wls', glottocode='wall1257', source=W)
d.add_term('ethnic_groups', id='eth.wallisian', en='Wallisian', zh='瓦利斯人', parent='eth.polynesian_peoples', level='people', source=W)
# places: coordinates from the English Wikipedia API (prop=coordinates, three decimals); QIDs from pageprops; the others by request
PLACES = [('place.kailua_kona', 'Kailua-Kona', '凯卢阿-科纳', 'USA', 'Kailua-Kona, Hawaii', '19.65', '-155.994', 'Q627970', 'Royal centre of the Kona coast of Hawaiʻi Island (Kamakahonu); Kamehameha I\'s residence 1812–1819', '夏威夷岛科纳海岸之王室中心（卡马卡霍努）；卡美哈梅哈一世1812—1819年之居所'),
          ('place.lahaina', 'Lāhainā', '拉海纳', 'USA', 'Lahaina, Hawaii', '20.874', '-156.678', 'Q1012971', 'Royal residence on Maui; seat of the Hawaiian Kingdom 1820–1845', '茂宜岛王室居所；1820—1845年夏威夷王国之驻地'),
          ('place.wailuku', 'Wailuku', '怀卢库', 'USA', 'Wailuku, Hawaii', '20.892', '-156.502', 'Q2087831', 'Royal centre of the kings of Maui (Kahekili II)', '茂宜诸王之王室中心（卡赫基利二世）'),
          ('place.waikiki', 'Waikīkī', '威基基', 'USA', 'Waikiki', '21.275', '-157.831', 'Q254861', 'Royal centre of the kings of Oʻahu', '瓦胡诸王之王室中心'),
          ('place.wailua', 'Wailua', '怀卢阿', 'USA', 'Wailua', '', '', 'Q7960073', 'Royal and sacred centre of the kings of Kauaʻi at the mouth of the Wailua River', '考爱诸王于怀卢阿河口之王室与圣地中心'),
          ('place.waimea_kauai', 'Waimea (Kauaʻi)', '怀梅阿（考爱岛）', 'USA', 'Waimea, Kauaʻi County, Hawaii', '21.955', '-159.668', 'Q2989567', 'Seat of Kaumualiʻi; Cook\'s landing place (1778)', '考穆阿利伊之驻地；库克登陆处（1778年）'),
          ('place.mulinuu', 'Mulinuʻu', '穆利努乌', 'WSM', 'Mulinuʻu', '', '', 'Q6934022', 'Seat of the Samoan government (Taʻimua and Faipule) from 1873', '1873年起萨摩亚政府（塔伊穆阿与法伊普莱）之驻地'),
          ('place.mata_utu', 'Mata Utu', '马塔乌图', 'FRA', 'Mata Utu', '', '', 'Q31002', 'Royal residence of the Lavelua on Wallis', '瓦利斯岛拉韦卢阿之王室居所'),
          ('place.tau_manua', 'Taʻū', '塔乌', 'USA', 'Taʻū', '-14.233', '-169.467', 'Q21847427', 'Island and village of the Tui Manuʻa', '图伊马努阿之岛与村')]
for pid_, en, zh, cc, wt, lat, lon, qid, nen, nzh in PLACES:
    if pid_ == 'place.tau_manua' and A2:
        continue  # used only by the Kingdom of Manuʻa (D2 b)
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country=cc, lat=lat, lon=lon, wikidata=qid if lat else '', source=W, note_en=nen, note_zh=nzh)
    if not lat:
        d.request_wikidata('places', pid_, wt)
for pid_, lat, lon, qid, extra in [('place.honolulu', '21.3', '-157.85', 'Q18094', dict(modern_en='Honolulu')),
                                   ('place.nukualofa', '-21.133', '-175.2', 'Q38834', {}),
                                   ('place.apia', '-13.833', '-171.75', 'Q36260', {}),
                                   ('place.alofi', '-19.054', '-169.919', 'Q30966', {})]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S148)', **extra)
d.request_wikidata('places', 'place.mua', 'Muʻa (Tongatapu)')

# ------------------------------------------------------------------ 1. adds (S147 screening; R1 a, R2 a)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': POL, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

MAUI_NOTE = ('S3-G03-B1 (S148), S147 C015 (R1 a): the kingdom of Maui, Lānaʻi and Kahoʻolawe, united under Piʻilani (late 15th or early 16th century), whose line ruled from royal centres at Lāhainā and Wailuku through district chiefs (the chiefs of Hāna in East Maui were brought under it by Piʻilani\'s son Kiha-a-Piʻilani with ʻUmi-a-Līloa\'s help); Kirch counts Maui with Hawaiʻi Island as the first Hawaiian archaic states. Start at the first attested ruler (v1.16): the dates of the 16th–17th-century kings rest on genealogical reckoning and only Kekaulike (to 1736) and his successors are dated. Kahekili II conquered Oʻahu (1783) and Molokaʻi and held them to his death (1794); Kamehameha I took Maui in 1790 (Kepaniwai) but lost it again, and conquered Maui, Molokaʻi and Oʻahu in 1795, when the last king, Kalanikūpule, was defeated at Nuʻuanu (§3.1: external conquest). ',
             'S3-G03-B1（S148），S147 C015（R1 a）：茂宜、拉奈与卡霍奥拉韦之王国，由皮伊拉尼统一（15世纪末或16世纪初），其世系自拉海纳与怀卢库之王室中心经各区酋长统治（东茂宜哈纳之酋长由其子基哈·阿·皮伊拉尼在乌米·阿·利洛阿之助下收服）；柯克以茂宜与夏威夷岛为最早之夏威夷古国。始于首位可考统治者（v1.16）：16—17世纪诸王之年代出于世系推算，仅凯考利凯（至1736年）及其后继者有年代。卡赫基利二世征服瓦胡（1783年）与莫洛凯，据之至其去世（1794年）；卡美哈梅哈一世1790年取茂宜（凯帕尼怀）而复失之，1795年征服茂宜、莫洛凯与瓦胡，末王卡拉尼库普莱败于努乌阿努（§3.1：外部征服）。')
OAHU_NOTE = ('S3-G03-B1 (S148), S147 C016 (R1 a): the kingdom of Oʻahu, united under the aliʻi nui Māʻilikūkahi (c. 1490 by genealogical reckoning), whose land order of chiefly districts (ahupuaʻa under appointed chiefs) Kirch treats as the founding of the Oʻahu polity; the kings often held Molokaʻi, and Kūaliʻi and Peleʻioholani ruled Kauaʻi as well (a personal union, §3.2: each kingdom continues). Start at the first attested ruler (v1.16): Māʻilikūkahi, the first king of whom narrative traditions are told. Conquered by Kahekili II of Maui, who defeated and killed Kahahana (1783) (§3.1). ',
             'S3-G03-B1（S148），S147 C016（R1 a）：瓦胡王国，由阿利伊努伊马伊利库卡希统一（据世系推算约1490年），柯克视其酋领分区之土地秩序（由所任酋长管辖之阿胡普阿阿）为瓦胡政权之奠立；诸王常领莫洛凯，库阿利伊与佩莱伊奥霍拉尼兼统考爱（共主邦联，§3.2：各王国延续）。始于首位可考统治者（v1.16）：马伊利库卡希为首位有叙事传说之王。为茂宜之卡赫基利二世所征服，卡哈哈纳败死（1783年）（§3.1）。')
if A1:
    KAUAI_S = ('S3-G03-B1 (S148), S147 C017 (R1 a): the kingdom of Kauaʻi and Niʻihau under its aliʻi nui. Counted from c. 1350 (S148 D1 a): Kukona, the first ruler of whom a narrative tradition is told (his defeat and capture of Kalaunuiohua of Hawaiʻi on the coast of Kōloa), followed by Manokalanipō, after whom the island was called "Kauaʻi of Manokalanipō"; the earlier names are genealogy only (v1.16). The reign dates are genealogical estimates. ',
               'S3-G03-B1（S148），S147 C017（R1 a）：考爱与尼伊豪之王国，由其阿利伊努伊统治。约自1350年起算（S148 D1 a）：库科纳为首位有叙事传说之统治者（于科洛阿海岸击败并俘获夏威夷之卡劳努伊奥胡阿），其后为马诺卡拉尼波，该岛因称“马诺卡拉尼波之考爱”；更早之名仅见世系（v1.16）。在位年代为世系推算。')
else:
    KAUAI_S = ('S3-G03-B1 (S148), S147 C017 (R1 a): the kingdom of Kauaʻi and Niʻihau under its aliʻi nui. Counted from c. 1500 (S148 D1 b), the era in which the other Hawaiian kingdoms begin; the earlier rulers (Kukona, Manokalanipō …) are taken as genealogy (v1.16) and recorded in the traditional start. Traditional (nominal) start: 1350 (Kukona). The reign dates are genealogical estimates. ',
               'S3-G03-B1（S148），S147 C017（R1 a）：考爱与尼伊豪之王国，由其阿利伊努伊统治。约自1500年起算（S148 D1 b），即其他夏威夷王国开端之时代；更早之统治者（库科纳、马诺卡拉尼波等）视为世系（v1.16），记于传统起始。传统（名义）起始：1350年（库科纳）。在位年代为世系推算。')
KAUAI_E = ('The line of Puna was displaced by the usurper Kawelo-a-Maihuna-aliʻi (c. 1650) and the island then passed to Kūaliʻi of Oʻahu (c. 1670) and Peleʻioholani (1730–1770), who ruled both islands (personal union, §3.2). Kamakahelei and her son Kaumualiʻi held off Kamehameha I\'s invasions (1796, 1804); by the agreement of 1810 Kaumualiʻi accepted Kamehameha as his sovereign, paid tribute and ruled on as his vassal (I5 V3: the kingdom ends). Nominal end: 1821 (Kaʻahumanu removed Kaumualiʻi to Honolulu; the vassal kingship ended at his death in 1824 and his son Humehume\'s revolt of 1824 failed). ',
           '普纳世系为篡位者卡韦洛·阿·迈胡纳·阿利伊所代（约1650年），其后该岛归瓦胡之库阿利伊（约1670年）与佩莱伊奥霍拉尼（1730—1770年），二人兼统两岛（共主邦联，§3.2）。卡马卡赫莱伊与其子考穆阿利伊抵御卡美哈梅哈一世之入侵（1796、1804年）；依1810年协议，考穆阿利伊奉卡美哈梅哈为宗主、纳贡，以其藩属继续统治（I5 V3：王国终）。名义终止：1821年（卡阿胡马努将考穆阿利伊移至火奴鲁鲁；藩王之位于其1824年去世时终止，其子胡梅胡梅1824年之起事失败）。')
SAMOA_NOTE = ('S3-G03-B1 (S148), S147 C020 (R2 a): the Samoan kingdom from the inauguration of the central government of the Taʻimua and Faipule at Mulinuʻu (21 August 1873), with kings from 1875 (Malietoa Laupepa; the constitution and premiership of Albert Steinberger, 1875–1876), over Upolu, Savaiʻi and Tutuila (the Manuʻa group under its own Tui Manuʻa). The holders of the four paramount titles before 1873 (tafaʻifā) are not counted: an 1874 report found that no chief had authority over the whole group (R1 a). The kingship was contested between Malietoa Laupepa, Malietoa Talavou, Tupua Tamasese Titimaea and Mataʻafa Iosefo, and Germany installed Tamasese (1887–1889). Ends in 1889 (R2 a, I2 T2): under the General Act of Berlin (14 June 1889) a Chief Justice named by the three powers decided disputes over the kingship and its election and a President of the Apia municipality they named held the King\'s revenue; the powers restored Malietoa Laupepa (9 November 1889). Nominal end: 1900 (the Tripartite Convention of 2 December 1899, effective 16 February 1900, abolished the kingship and partitioned the islands). ',
              'S3-G03-B1（S148），S147 C020（R2 a）：自穆利努乌之塔伊穆阿与法伊普莱中央政府成立（1873年8月21日）起之萨摩亚王国，1875年起有国王（马列托阿·劳佩帕；阿尔伯特·斯坦伯格之宪法与总理任期，1875—1876年），辖乌波卢、萨瓦伊与图图伊拉（马努阿群岛由其图伊马努阿自领）。1873年以前四大至高称号之持有者（塔法伊法）不计：1874年之报告称无一酋长统辖全群岛（R1 a）。王位为马列托阿·劳佩帕、马列托阿·塔拉沃、图普阿·塔马塞塞·蒂蒂马埃阿与马塔阿法·约瑟福所争，德国扶立塔马塞塞（1887—1889年）。止于1889年（R2 a，I2 T2）：依《柏林总议定书》（1889年6月14日），三国所任之首席法官裁决王位及其选举之争，三国所任之阿皮亚市政主席掌国王之岁入；三国复立马列托阿·劳佩帕（1889年11月9日）。名义终止：1900年（1899年12月2日之《三方公约》于1900年2月16日生效，废王位并瓜分诸岛）。')
if A3:
    UVEA_S = ('S3-G03-B1 (S148), S147 C021 (R1 a): the kingdom of Uvea over the whole of Wallis Island and its islets, under the Lavelua chosen by the chiefly families. Counted from c. 1600 (S148 D3 a), the first local dynasty (Takumasiva): the first line of hau (Tauloko, c. 1400, to Siulano, d. 1600) was installed from Tonga during the Tongan occupation that built the forts of Talietumu and Tonga Toto, so it fails I5 V1 against the Tuʻi Tonga (the island counts to the Tuʻi Tonga, §7b). Nominal start: 1400 (Tauloko, the first Tongan hau). ',
              'S3-G03-B1（S148），S147 C021（R1 a）：乌韦阿王国，统辖瓦利斯全岛及其小岛，由诸酋长家族推选之拉韦卢阿统治。约自1600年起算（S148 D3 a），即首个本地王朝（塔库马西瓦）：最初之豪系（塔乌洛科，约1400年，至西乌拉诺，卒于1600年）系汤加占领时期自汤加所立，该时期筑有塔利埃图穆与汤加托托之堡垒，故对图伊汤加不合I5 V1（该岛计入图伊汤加，§7b）。名义起始：1400年（首位汤加豪塔乌洛科）。')
else:
    UVEA_S = ('S3-G03-B1 (S148), S147 C021 (R1 a): the kingdom of Uvea over the whole of Wallis Island and its islets, under the hau and later the Lavelua chosen by the chiefly families. Counted from c. 1400 (S148 D3 b), Tauloko, the first hau, although the first line was installed from Tonga during the Tongan occupation (Talietumu, Tonga Toto); its own dynasties ruled from c. 1600. ',
              'S3-G03-B1（S148），S147 C021（R1 a）：乌韦阿王国，统辖瓦利斯全岛及其小岛，由诸酋长家族推选之豪、后为拉韦卢阿统治。约自1400年起算（S148 D3 b），即首位豪塔乌洛科，虽首系系汤加占领时期（塔利埃图穆、汤加托托）自汤加所立；约1600年起由本地王朝统治。')
UVEA_E = ('The Marist mission arrived in 1837 and the island became Catholic in 1842; King Lavelua\'s requests for a French protectorate (1842) were never ratified (S147 settled reading). Ends in 1887 (I2 T1): Queen Amelia Tokagahahau signed the protectorate treaty, ratified by France on 5 April 1887, which gave France the island\'s foreign relations (Futuna followed in 1888). Nominal end: 1961 (the protectorate became an overseas territory; the Lavelua remains a customary king). ',
          '1837年圣母会传教团至，1842年全岛改宗天主教；拉韦卢阿国王请为法国保护国（1842年）从未获批准（S147既定之解读）。止于1887年（I2 T1）：女王阿梅莉亚·托卡加哈豪签署保护条约，法国于1887年4月5日批准，法国掌该岛对外关系（富图纳于1888年继之）。名义终止：1961年（保护国改为海外领地；拉韦卢阿仍为习惯法国王）。')


def SPAN1(start, end, prec, cert, src, note, tier):
    return [{'start': start, 'end': end, 'start_precision': prec, 'certainty': cert, 'source': src,
             'note_en': (note[0] + tier[0]).strip(), 'note_zh': (note[1] + tier[1]).strip()}]
CC_ = lambda s: s  # readability
MAUI = add('maui', {'evidence_tier': 'B', 'present_day_codes': 'USA', 'name_en': 'Kingdom of Maui', 'name_zh': '茂宜王国', 'founder_en': 'Piʻilani', 'founder_zh': '皮伊拉尼'},
           SPAN1(1500, 1795, 'circa', 'probable', 'enwiki;kirch2010;ebsco_hawaii_wars', MAUI_NOTE,
                 (T_B[0] + 'first contemporary record 1778–1779 (Cook\'s third voyage: Kahekili, "Titeeree, King of Mowee"); the earlier history rests on chants and genealogies collected in the 19th century and on archaeology.',
                  T_B[1] + '最早同时代记载为1778—1779年（库克第三次航行：卡赫基利，“茂宜之王蒂蒂里”）；更早之史事出于19世纪所集之颂歌与世系及考古。')),
           [P(1500, 1783, 'Kingdom of Maui from Piʻilani', '皮伊拉尼以来之茂宜王国',
              'From the unification of Maui under Piʻilani: Kiha-a-Piʻilani\'s war for the throne with ʻUmi-a-Līloa\'s help and the subjection of Hāna, Kamalālāwalu\'s failed invasion of Hawaiʻi, the wars of Kekaulike and Kamehamehanui with Hawaiʻi Island, Kahekili II\'s recovery of Hāna (1782), until his conquest of Oʻahu (1783).',
              '自皮伊拉尼统一茂宜起：基哈·阿·皮伊拉尼在乌米·阿·利洛阿之助下争位并收服哈纳，卡马拉拉瓦卢入侵夏威夷失败，凯考利凯与卡美哈梅哈努伊对夏威夷岛之战，卡赫基利二世收复哈纳（1782年），至其征服瓦胡（1783年）止。'),
            P(1783, 1795, 'Kahekili\'s realm', '卡赫基利之领域',
              'From Kahekili II\'s conquest of Oʻahu (1783): the kingdom of Maui, Molokaʻi, Lānaʻi and Oʻahu ruled from Waikīkī, Kamehameha\'s invasion of Maui (Kepaniwai, 1790), the succession war between Kalanikūpule and Kāʻeokūlani after Kahekili\'s death (1794), until the Battle of Nuʻuanu (1795).',
              '自卡赫基利二世征服瓦胡（1783年）起：自威基基统治茂宜、莫洛凯、拉奈与瓦胡之王国，卡美哈梅哈入侵茂宜（凯帕尼怀，1790年），卡赫基利去世（1794年）后卡拉尼库普莱与卡埃奥库拉尼之继位之战，至努乌阿努之战（1795年）止。')],
           'enwiki;kirch2010', 'S3-G03-B1 (S148): S147 C015 added under R1 a')
OAHU = add('oahu', {'evidence_tier': 'B', 'present_day_codes': 'USA', 'name_en': 'Kingdom of Oʻahu', 'name_zh': '瓦胡王国', 'founder_en': 'Māʻilikūkahi', 'founder_zh': '马伊利库卡希'},
           SPAN1(1490, 1783, 'circa', 'probable', 'enwiki;kirch2010;ebsco_hawaii_wars', OAHU_NOTE,
                 (T_B[0] + 'no contemporary written record before Cook\'s voyage (1778–1779) reported the rulers of the islands; the history rests on chants and genealogies collected in the 19th century and on archaeology.',
                  T_B[1] + '库克航行（1778—1779年）报道诸岛统治者以前无同时代文字记载；其史事出于19世纪所集之颂歌与世系及考古。')),
           [P(1490, 1690, 'House of Māʻilikūkahi', '马伊利库卡希家族',
              'From the unification of Oʻahu under Māʻilikūkahi and his ordering of the island into chiefly districts: the reigns of Kālonaiki, the chiefess Kūkaniloko and Kākuhihewa, whose line held the island from Waikīkī and often Molokaʻi, until the accession of Kūaliʻi (c. 1690).',
              '自马伊利库卡希统一瓦胡并将全岛划为酋领分区起：卡洛奈基、女酋库卡尼洛科与卡库希赫瓦之治世，其世系自威基基统辖全岛并常领莫洛凯，至库阿利伊即位（约1690年）止。'),
            P(1690, 1783, 'From Kūaliʻi to the Maui conquest', '自库阿利伊至茂宜征服',
              'From the accession of Kūaliʻi (c. 1690): his wars on Oʻahu and his rule of Kauaʻi, Peleʻioholani\'s realm from Niʻihau to Molokaʻi (1738–1770), the short reigns of Kūmahana and Kahahana, until Kahekili II of Maui conquered the island (1783).',
              '自库阿利伊即位（约1690年）起：其瓦胡之战与对考爱之统治，佩莱伊奥霍拉尼自尼伊豪至莫洛凯之领域（1738—1770年），库马哈纳与卡哈哈纳之短暂治世，至茂宜之卡赫基利二世征服该岛（1783年）止。')],
           'enwiki;kirch2010', 'S3-G03-B1 (S148): S147 C016 added under R1 a')
KAUAI_PH = [P(KAUAI_START, 1650, 'Line of Puna', '普纳世系',
              ('From Kukona (c. 1350), who defeated Kalaunuiohua\'s invasion from Hawaiʻi, and Manokalanipō' if A1 else 'From the rulers of the line of Puna (c. 1500)') + ': the kings of the line of Puna ruling Kauaʻi and Niʻihau from Wailua, until the usurpation of Kawelo-a-Maihuna-aliʻi (c. 1650).',
              ('自击退夏威夷卡劳努伊奥胡阿入侵之库科纳（约1350年）与马诺卡拉尼波起' if A1 else '自普纳世系诸统治者（约1500年）起') + '：普纳世系诸王自怀卢阿统治考爱与尼伊豪，至卡韦洛·阿·迈胡纳·阿利伊篡位（约1650年）止。'),
            P(1650, 1670, 'Usurpation of Kawelo-a-Maihuna', '卡韦洛·阿·迈胡纳之篡位',
              'From the overthrow of Kaweloaikanaka, the last king of the line of Puna, by Kawelo-a-Maihuna-aliʻi (c. 1650; a change of ruling house), until the island passed to Kūaliʻi (c. 1670).',
              '自普纳世系末王卡韦洛艾卡纳卡为卡韦洛·阿·迈胡纳·阿利伊所推翻（约1650年；统治家族更替）起，至该岛归库阿利伊（约1670年）止。'),
            P(1670, 1770, 'Kūaliʻi and Peleʻioholani', '库阿利伊与佩莱伊奥霍拉尼',
              'From the accession of Kūaliʻi (c. 1670; a change of ruling house): Kauaʻi under kings who also ruled Oʻahu, Kūaliʻi and Peleʻioholani (1730–1770), until the accession of Kamakahelei (1770).',
              '自库阿利伊即位（约1670年；统治家族更替）起：考爱由兼统瓦胡之库阿利伊与佩莱伊奥霍拉尼（1730—1770年）统治，至卡马卡赫莱伊即位（1770年）止。'),
            P(1770, 1810, 'Kamakahelei and Kaumualiʻi', '卡马卡赫莱伊与考穆阿利伊',
              'From the accession of Kamakahelei (1770): Cook\'s landing at Waimea (1778), her consort Kāʻeokūlani\'s wars on Maui and Oʻahu, Kaumualiʻi\'s reign from Waimea (1794) and the failed invasions of Kamehameha I (1796, 1804), until the agreement of 1810.',
              '自卡马卡赫莱伊即位（1770年）起：库克于怀梅阿登陆（1778年），其夫卡埃奥库拉尼在茂宜与瓦胡之战，考穆阿利伊自怀梅阿之治（1794年）与卡美哈梅哈一世入侵之失败（1796、1804年），至1810年协议止。')]
KAUAI = add('kauai', {'evidence_tier': 'B', 'present_day_codes': 'USA', 'name_en': 'Kingdom of Kauaʻi', 'name_zh': '考爱王国',
                      'founder_en': 'Kukona' if A1 else '', 'founder_zh': '库科纳' if A1 else ''},
            SPAN1(KAUAI_START, 1810, 'circa', 'disputed' if A1 else 'probable', 'enwiki;ebsco_hawaii_wars',
                  (KAUAI_S[0] + KAUAI_E[0], KAUAI_S[1] + KAUAI_E[1]),
                  (T_B[0] + 'first contemporary record 1778 (Cook at Waimea, in Kamakahelei\'s reign).', T_B[1] + '最早同时代记载为1778年（库克至怀梅阿，时值卡马卡赫莱伊在位）。')),
            KAUAI_PH, 'enwiki', 'S3-G03-B1 (S148): S147 C017 added under R1 a')
SAMOA = add('samoa', {'evidence_tier': 'A', 'present_day_codes': 'WSM', 'name_en': 'Kingdom of Samoa', 'name_zh': '萨摩亚王国', 'enwiki': 'Kingdom of Samoa',
                      'founder_en': 'Malietoa Laupepa', 'founder_zh': '马列托阿·劳佩帕'},
            SPAN1(1873, 1889, '', 'certain', 'enwiki;worldstatesmen_samoa;statesman_1890;nie_samoa;ajhr_1874_samoa', SAMOA_NOTE,
                  (T_A[0] + 'consular and missionary records and the government\'s own acts, contemporary.', T_A[1] + '领事与传教士记录及政府自身之文书，同时代。')),
            [P(1873, 1889, 'Kingdom of Samoa', '萨摩亚王国',
               'The whole polity: from the central government of the Taʻimua and Faipule (1873) and Steinberger\'s constitution (1875): the rival kingships of the Malietoa and Tupua lines, the Lackawanna agreement (1881), German intervention and the exile of Laupepa (1887), the Samoan crisis and the Apia cyclone (March 1889), until the General Act of Berlin (June 1889).',
               '全政权：自塔伊穆阿与法伊普莱中央政府（1873年）及斯坦伯格之宪法（1875年）起：马列托阿与图普阿两系之争王，拉克瓦纳协定（1881年），德国干预与劳佩帕被放逐（1887年），萨摩亚危机与阿皮亚飓风（1889年3月），至《柏林总议定书》（1889年6月）止。')],
            'enwiki;worldstatesmen_samoa', 'S3-G03-B1 (S148): S147 C020 added under R2 a')
UVEA = add('uvea', {'evidence_tier': 'B', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of Uvea', 'name_zh': '乌韦阿王国', 'enwiki': 'Uvea (Wallis and Futuna)',
                    'founder_en': 'Takumasiva' if A3 else 'Tauloko', 'founder_zh': '塔库马西瓦' if A3 else '塔乌洛科'},
           SPAN1(UVEA_START, 1887, 'circa', 'probable', 'enwiki;marist_wallis', (UVEA_S[0] + UVEA_E[0], UVEA_S[1] + UVEA_E[1]),
                 (T_B[0] + 'first contemporary record naming its ruler in the 1830s (the Tongan Protestant raid of 1835 and the Marist mission of 1837); the island was sighted by Samuel Wallis in 1767.',
                  T_B[1] + '最早记其统治者之同时代记载在19世纪30年代（1835年汤加新教徒之袭击与1837年圣母会传教团）；1767年塞缪尔·沃利斯曾望见该岛。')),
           [P(UVEA_START, 1842, 'Customary kingdom', '习惯法王国',
              ('From the first Takumasiva dynasty (c. 1600)' if A3 else 'From the first hau installed from Tonga (c. 1400) and the local dynasties from c. 1600') + ': the Vehiʻika, Takumasiva and Kulitea dynasties chosen by the chiefly families, the Tongan Protestant raid (1835) and the Marist mission (1837), until the conversion of the island (1842).',
              ('自首个塔库马西瓦王朝（约1600年）起' if A3 else '自汤加所立之首位豪（约1400年）及约1600年起之本地王朝起') + '：诸酋长家族推选之韦希伊卡、塔库马西瓦与库利特阿诸王朝，汤加新教徒之袭击（1835年）与圣母会传教团（1837年），至全岛改宗（1842年）止。'),
            P(1842, 1887, 'Catholic kingdom', '天主教王国',
              'From the conversion of Lavelua Soane-Patita Vaimua and the island (1842): the mission theocracy of Bishop Bataillon, the reigns of Falakika Seilala and Amelia Tokagahahau, the Lano seminary, until the French protectorate (1887).',
              '自拉韦卢阿索阿内-帕蒂塔·瓦伊穆阿与全岛改宗（1842年）起：巴塔永主教之传教神权，法拉基卡·塞伊拉拉与阿梅莉亚·托卡加哈豪之治世，拉诺修院，至法国保护国（1887年）止。')],
           'enwiki;marist_wallis', 'S3-G03-B1 (S148): S147 C021 added under R1 a')
MANUA = None
if not A2:
    MANUA = add('manua', {'evidence_tier': 'A', 'present_day_codes': 'USA', 'name_en': 'Kingdom of Manuʻa', 'name_zh': '马努阿王国', 'enwiki': 'Tui Manuʻa',
                          'founder_en': 'Matelita', 'founder_zh': '马特利塔'},
                SPAN1(1891, 1904, '', 'probable', 'enwiki',
                      ('S3-G03-B1 (S148), S147 C019 (S148 D2 b): the Manuʻa group (Taʻū, Ofu, Olosega) under the Tui Manuʻa, outside the Kingdom of Samoa and the partition of 1899, counted from the first dated holder, Matelita (crowned 1891); the earlier Tui Manuʻa are undated. Ends in 1904, when Tui Manuʻa Elisala ceded the islands to the United States (6 July 1904). Nominal end: 1909 (Elisala died as governor of Manuʻa and the title lapsed). ',
                       'S3-G03-B1（S148），S147 C019（S148 D2 b）：图伊马努阿治下之马努阿群岛（塔乌、奥福、奥洛塞加），在萨摩亚王国及1899年瓜分之外，自首位有年代之称号持有者马特利塔（1891年加冕）起算；更早之图伊马努阿无年代。1904年图伊马努阿埃利萨拉将诸岛割让美国（1904年7月6日），本政权终。名义终止：1909年（埃利萨拉以马努阿总督身份去世，称号遂废）。'),
                      (T_A[0] + 'missionary and naval records, contemporary.', T_A[1] + '传教士与海军记录，同时代。')),
                [P(1891, 1904, 'Last Tui Manuʻa', '末代图伊马努阿',
                   'The whole polity: the reigns of Matelita (1891–1895) and Elisala (1899–1904), the American naval administration of Tutuila (1900) and the "Trial of the Ipu", until the cession of 1904.',
                   '全政权：马特利塔（1891—1895年）与埃利萨拉（1899—1904年）之治世，美国海军治理图图伊拉（1900年）与“伊普审判”，至1904年割让止。')],
                'enwiki', 'S3-G03-B1 (S148): S147 C019 added under D2 b')
B1 = [TTE, HAW, RHI, TON19, TON, WSM, NIU, MAUI, OAHU, KAUAI, SAMOA, UVEA] + ([MANUA] if MANUA else [])
NEW = [MAUI, OAHU, KAUAI, SAMOA, UVEA] + ([MANUA] if MANUA else [])

# ------------------------------------------------------------------ 2. names and polity fields
NAMES = [(HAW, 'historiographic', 'Kingdom of Hawaiʻi Island', '夏威夷岛王国', '1490', '1795', 'The island kingdom from ʻUmi-a-Līloa to Kamehameha I\'s conquest of Maui and Oʻahu (R5 a)', '自乌米·阿·利洛阿至卡美哈梅哈一世征服茂宜与瓦胡之岛国（R5 a）'),
         (TTE, 'alternative', 'Tuʻi Tonga', '图伊汤加', '', '', 'Name of the line of sacred kings', '神圣君主世系之名'),
         (TON, 'alternative', 'Tonga', '汤加', '', '', 'Short form', '简称'),
         (WSM, 'alternative', 'Samoa', '萨摩亚', '', '', 'Short form', '简称'),
         (SAMOA, 'official', 'Mālō o Sāmoa', '萨摩亚政府', '1873', '1889', 'Samoan name of the government', '政府之萨摩亚语名称'),
         (UVEA, 'alternative', 'Wallis', '瓦利斯', '', '', 'Name of the island in European sources (after Samuel Wallis, 1767)', '欧洲文献中之岛名（取自塞缪尔·沃利斯，1767年）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
for pid, kw in [(HAW, dict(enwiki='Hawaiian Kingdom', founder_en='ʻUmi-a-Līloa; Kamehameha I', founder_zh='乌米·阿·利洛阿；卡美哈梅哈一世', evidence_tier='B')),
                (TTE, dict(enwiki='Tuʻi Tonga Empire')),
                (RHI, dict(enwiki='Republic of Hawaii')),
                (TON19, dict(enwiki='Tonga')),
                (TON, dict(enwiki='Tonga')),
                (WSM, dict(enwiki='Samoa')),
                (NIU, dict(enwiki='Niue'))]:
    d.set_polity(pid, source=W, **kw)
# Maui, Oʻahu and Kauaʻi: enwiki has only the ruler lists ("Aliʻi nui of Maui" …), whose Wikidata items are lists, not polities;
# no enwiki title is set (fetch_wikidata.py would store the list's QID).

# ------------------------------------------------------------------ 3. spans (notes restated; nominal years in the standard form, v1.44)
d.set_span(TTE, 1, start=950, end=1845, start_precision='circa', certainty='disputed', source='enwiki;britannica_tonga',
           note_en='S3-G03-B1 (S148): the Tuʻi Tonga maritime chiefdom ("Tongan Empire") centred on Muʻa (Lapaha), Tongatapu. Counted from c. 950 (disputed): oral tradition makes ʻAhoʻeitu, son of the god Tangaloa, the first Tuʻi Tonga, and the references treat the line as possibly historical (I4 v1.16, clause 1); Britannica dates the line of sacred kings "from at least the 10th century". About 1470 Kauʻulufonua I gave the temporal power to his brother Moʻungāmotuʻa as Tuʻi Haʻatakalaua (dual rule, a phase); from the 17th century the Tuʻi Kanokupolu, a branch of that line, eclipsed it (established in war by Mataelehaʻamea, c. 1650). The civil wars that began with the assassination of the Tuʻi Kanokupolu Tukuʻaho (1799) are a phase. Ends 1845: Tāufaʻāhau, Tuʻi Kanokupolu, was proclaimed King of Tonga as George Tupou I and founded the Tupou kingdom (P01435; a new state form). Nominal end: 1865 (the last Tuʻi Tonga, Laufilitonga, died and the title lapsed). Evidence tier B (I4 v1.24): first contemporary record 1643 (Abel Tasman met the Tuʻi Tonga and the Tuʻi Haʻatakalaua; Schouten and Le Maire visited the Niuas in 1616); tradition and archaeology (the langi tombs of Muʻa, the Haʻamonga ʻa Maui trilithon) before.',
           note_zh='S3-G03-B1（S148）：以汤加塔布岛穆阿（拉帕哈）为中心之图伊汤加海洋酋邦（“汤加帝国”）。约自950年起算（有争议）：口述传统以天神坦加洛阿之子阿霍埃图为首任图伊汤加，相关文献视此世系可能真实存在（I4 v1.16第1款）；不列颠百科称神圣君主世系“至迟自10世纪”。约1470年考乌卢福努阿一世将世俗权力授其弟莫翁加莫图阿，称图伊哈阿塔卡劳阿（二元统治，阶段）；17世纪起该系之支脉图伊卡诺库波卢凌驾其上（约1650年马塔埃莱哈阿梅阿以战争确立）。1799年图伊卡诺库波卢图库阿霍遇刺所引发之内战为阶段。1845年终：图伊卡诺库波卢陶法阿豪称汤加国王，号乔治·图普一世，建立图普王国（P01435；新国家形式）。名义终止：1865年（末代图伊汤加劳菲利汤加去世，称号遂废）。证据等级B（I4 v1.24）：最早同时代记载为1643年（阿贝尔·塔斯曼会见图伊汤加与图伊哈阿塔卡劳阿；1616年斯豪滕与勒梅尔曾至纽阿斯群岛）；此前为传统与考古（穆阿之朗吉王陵、哈阿蒙加毛伊三石门）。')
d.set_span(HAW, 1, start=1490, end=1893, start_precision='circa', certainty='probable', source='enwiki;kirch2010;ebsco_hawaii_wars',
           note_en='S3-G03-B1 (S148), R5 a (standards v1.48): one polity from the kingdom of Hawaiʻi Island to the Hawaiian Kingdom. Counted from c. 1490, when ʻUmi-a-Līloa overthrew his half-brother Hākau and became the first to rule almost the whole island through district chiefs and a priesthood of state temples (narrative traditions, v1.16 clause 1; Kirch counts Hawaiʻi and Maui as archaic states from the 16th century). The line of Līloa ruled to Keaweʻīkekahialiʻiokamoku; Alapaʻinui usurped (c. 1725) and Kalaniʻōpuʻu restored the line (1754) (internal takeovers, phases). Kamehameha I, of the same house, won the island in the civil war of 1782–1791 (title rule) and conquered Maui and Oʻahu (Nuʻuanu, 1795); Kauaʻi and Niʻihau submitted by the agreement of 1810 (§3.2: growth, no new state form). The kapu system was abolished in 1819 (ʻAi Noa); constitutional monarchy from 1840; the constitutions of 1852 and 1864, the reigns of Lunalilo and of the House of Kalākaua (1874) and the "Bayonet Constitution" of 1887 are phases (v1.4). The British occupation of 1843 (Paulet affair, five months) is not a gap. Ends 1893: Queen Liliʻuokalani was overthrown on 17 January 1893 by the Committee of Safety with the support of US marines (P01047). Evidence tier B (I4 v1.24): first contemporary record 1778 (Cook\'s third voyage: Kalaniʻōpuʻu, "Terreeoboo, King of Owhyhee"), after the polity\'s midpoint; the earlier history rests on chants and genealogies collected in the 19th century (Kamakau, Fornander) and on archaeology.',
           note_zh='S3-G03-B1（S148），R5 a（标准v1.48）：自夏威夷岛王国至夏威夷王国为一政权。约自1490年起算，是年乌米·阿·利洛阿推翻其异母兄哈考，首次经各区酋长与国家神庙祭司统治几乎全岛（叙事传说，v1.16第1款；柯克视夏威夷与茂宜为16世纪起之古国）。利洛阿世系统治至凯阿韦伊凯卡希阿利伊奥卡莫库；阿拉派努伊篡位（约1725年），卡拉尼奥普乌复其世系（1754年）（内部更替，阶段）。同一家族之卡美哈梅哈一世于1782—1791年内战中赢得全岛（称号规则），征服茂宜与瓦胡（努乌阿努，1795年）；考爱与尼伊豪依1810年协议归附（§3.2：扩张，无新国家形式）。1819年废卡普制度（共食运动）；1840年起君主立宪；1852与1864年宪法、卢纳利洛之治世与卡拉卡瓦家族（1874年）及1887年“刺刀宪法”为阶段（v1.4）。1843年英国占领（保莱特事件，五个月）不构成中断。1893年终：1893年1月17日，治安委员会在美国海军陆战队支持下推翻女王利留卡拉尼（P01047）。证据等级B（I4 v1.24）：最早同时代记载为1778年（库克第三次航行：卡拉尼奥普乌，“夏威夷之王特里奥布”），晚于本政权之中点；更早之史事出于19世纪所集之颂歌与世系（卡马考、福南德）及考古。')
d.set_span(RHI, 1, start=1893, end=1898, source='enwiki',
           note_en='S3-G03-B1 (S148): the Provisional Government proclaimed after the overthrow of the monarchy (17 January 1893), which held the islands and was recognised de facto by the foreign consuls, and the Republic of Hawaii it proclaimed under the constitution of 4 July 1894 — one regime under Sanford Dole (a founding regime counts from its first government holding territory, S53; the provisional government lasted 18 months, so I3 does not exclude it). The US minister\'s protectorate (February–April 1893) lasted under a year and is not a gap. Ends 1898: annexed by the United States (Newlands Resolution, 7 July 1898; transfer of sovereignty 12 August 1898), after which the islands were an incorporated territory of the United States (Organic Act, 1900), not a non-polity territory. Evidence tier A (I4 v1.24): contemporary records.',
           note_zh='S3-G03-B1（S148）：君主制被推翻（1893年1月17日）后成立之临时政府控制全境并获各国领事事实承认，又依1894年7月4日宪法宣布成立夏威夷共和国——为桑福德·多尔领导之同一政权（建国政权自其首个控制领土之政府起算，S53；临时政府存续18个月，I3不排除）。美国公使宣布之保护（1893年2—4月）不足一年，不构成中断。1898年终：被美国兼并（1898年7月7日纽兰兹决议；8月12日移交主权），此后诸岛为美国之合并领土（1900年组织法），非非政权领土。证据等级A（I4 v1.24）：同时代记载。')
d.set_span(TON19, 1, start=1845, end=1900, certainty='certain', source='enwiki;britannica_tonga',
           note_en='S3-G03-B1 (S148): the Tupou kingdom: Tāufaʻāhau, Tuʻi Kanokupolu, was proclaimed King of Tonga as George Tupou I (December 1845) and completed the unification of Tonga in 1852; the Code of Vavaʻu (1839, 1850), the emancipation edict (1862) and the constitution of 4 November 1875 built the modern state. Ends 1900: by the Treaty of Friendship of 18 May 1900 Tonga became a British protected state and Britain conducted its foreign relations (I2 T1). The supplementary agreement of 18 January 1905 obliged the government to consult the British Agent and take his advice (binding advice until 1958), so the protectorate is not a dependency gap (§3.3a v1.9, as Brunei). Nominal end: 1970 (the end of the protectorate, 4 June 1970); the restored kingdom is a separate polity (P01230). Evidence tier A (I4 v1.24): contemporary records.',
           note_zh='S3-G03-B1（S148）：图普王国：图伊卡诺库波卢陶法阿豪于1845年12月称汤加国王，号乔治·图普一世，1852年完成统一；《瓦瓦乌法典》（1839、1850年）、解放敕令（1862年）及1875年11月4日宪法奠定近代国家。1900年终：依1900年5月18日《友好条约》，汤加成为英国保护国，由英国处理其对外关系（I2 T1）。1905年1月18日补充协定规定政府须咨询英国代表并接受其意见（具约束力之建议至1958年），故保护国时期不属依附中断（§3.3a v1.9，同文莱）。名义终止：1970年（保护国终止，1970年6月4日）；复国后之王国另立为一政权（P01230）。证据等级A（I4 v1.24）：同时代记载。')
for pid, en, zh in [(TON, 'S3-G03-B1 (S148): the Kingdom of Tonga from the end of the British protectorate (4 June 1970), under the Tupou house and the constitution of 1875. A restoration of the kingdom of 1845–1900 (P01435) after 70 years under a protectorate with binding British advice (1905–1958), so a new polity linked by restoration_of (§3.3 criterion 5, §3.3a v1.9; as Brunei). The reforms of 2010 (a majority of the Legislative Assembly elected by the people, who choose the Prime Minister) are a phase (v1.4). King Tupou VI since 2012. Evidence tier A (I4 v1.24): contemporary records.',
                     'S3-G03-B1（S148）：汤加王国，自英国保护国终止（1970年6月4日）起，由图普王室依1875年宪法统治。在英国具约束力建议之下（1905—1958年）之70年保护国时期之后复国，为1845—1900年王国（P01435）之复辟，另立新政权并以“复辟自”关联（§3.3第5条、§3.3a v1.9；同文莱）。2010年改革（立法议会多数由民选并由其选举首相）为阶段（v1.4）。国王图普六世（2012年起）。证据等级A（I4 v1.24）：同时代记载。'),
                    (WSM, 'S3-G03-B1 (S148): the Independent State of Samoa (Western Samoa until 1997) from independence (1 January 1962), the first Pacific island state to become independent; under the Treaty of Friendship of 1962 New Zealand acts for Samoa abroad only on request, so I2 is met. Universal suffrage from the elections of 1991 and the constitutional crisis of 2021 are phases. Before 1962 the Berlin condominium, German Samoa, the New Zealand occupation, mandate and trust territory (administrations, W10). Evidence tier A (I4 v1.24): contemporary records.',
                     'S3-G03-B1（S148）：萨摩亚独立国（1997年前称西萨摩亚），自独立（1962年1月1日）起，为太平洋岛国中首个独立者；依1962年《友好条约》，新西兰仅应请求代萨摩亚处理对外事务，故符合I2。1991年选举起之普选与2021年宪政危机为阶段。1962年以前为柏林共管、德属萨摩亚、新西兰占领、委任统治与托管领土（管辖区，W10）。证据等级A（I4 v1.24）：同时代记载。'),
                    (NIU, 'S3-G03-B1 (S148): Niue as a self-governing state in free association with New Zealand from 19 October 1974, constituted after the Kirk–Henry letters had settled that New Zealand acts in its external affairs on the associated state\'s behalf (agency, I2 v1.22 T1, S62); full treaty-making capacity recognised by the UN Secretariat (1994). Cyclone Heta (2004) is a phase. Before 1974 the British protectorate (1900–1901) and New Zealand\'s rule (1901–1974) (administrations, W10); the elective patu-iki before 1900 was a nominal paramountcy (recorded, R1 a). Evidence tier A (I4 v1.24): contemporary records.',
                     'S3-G03-B1（S148）：纽埃，自1974年10月19日起为与新西兰自由联系之自治国家；成立时柯克—亨利换文已确立新西兰代联系国处理对外事务（代理，I2 v1.22 T1，S62）；联合国秘书处承认其完全缔约能力（1994年）。赫塔飓风（2004年）为阶段。1974年以前为英国保护国（1900—1901年）与新西兰统治（1901—1974年）（管辖区，W10）；1900年以前选举产生之帕图伊基为有名无实之最高首领（已记录，R1 a）。证据等级A（I4 v1.24）：同时代记载。')]:
    d.set_span(pid, 1, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
SM = 'Short phase: a mandatory boundary (a change of government type). '
SMZ = '短阶段：强制分界（政体变更）。'
rp(TTE, [P(950, 1470, 'Rule of the Tuʻi Tonga', '图伊汤加之治',
           'From the traditional first Tuʻi Tonga, ʻAhoʻeitu (c. 950): the sacred kings at Muʻa who held both religious and temporal power, the maritime chiefdom and its tribute (ʻinasi) from the outer islands, the Haʻamonga ʻa Maui of Tuʻitātui and the langi tombs, the assassinations of Havea I, Havea II and Takalaua, until the transfer of the temporal power to the Tuʻi Haʻatakalaua (c. 1470).',
           '自传统所称首任图伊汤加阿霍埃图（约950年）起：穆阿之神圣君主兼掌宗教与世俗权力，海洋酋邦及外岛之贡赋（伊纳西），图伊塔图伊之哈阿蒙加毛伊与朗吉王陵，哈韦阿一世、哈韦阿二世与塔卡劳阿之遇刺，至世俗权力移交图伊哈阿塔卡劳阿（约1470年）止。'),
         P(1470, 1799, 'Dual rule of the sacred and temporal kings', '神圣君主与世俗君主之二元统治',
           'Long phase: no datable boundary in the period (the rise of the Tuʻi Kanokupolu over the Tuʻi Haʻatakalaua in the 17th century was gradual). From the creation of the Tuʻi Haʻatakalaua (c. 1470; a change of government type): the Tuʻi Tonga as sacred king beside the temporal Tuʻi Haʻatakalaua and, from the 17th century, the Tuʻi Kanokupolu, the visits of Tasman (1643) and Cook (1773–1777), until the assassination of Tukuʻaho (1799).',
           '长阶段：期间无可确定年代之分界（17世纪图伊卡诺库波卢凌驾图伊哈阿塔卡劳阿乃渐进之事）。自图伊哈阿塔卡劳阿之设立（约1470年；政体变更）起：图伊汤加为神圣君主，与世俗之图伊哈阿塔卡劳阿、17世纪起之图伊卡诺库波卢并立，塔斯曼（1643年）与库克（1773—1777年）来访，至图库阿霍遇刺（1799年）止。'),
         P(1799, 1845, 'Tongan civil wars', '汤加内战',
           'From the assassination of the Tuʻi Kanokupolu Tukuʻaho (1799): the wars of the chiefs of Tongatapu, Haʻapai and Vavaʻu, the Methodist mission (1826), Tāufaʻāhau\'s victory at Velata (1826) and the installation of Laufilitonga and Aleamotuʻa (1827), until Tāufaʻāhau became King of Tonga (1845).',
           '自图伊卡诺库波卢图库阿霍遇刺（1799年）起：汤加塔布、哈阿派与瓦瓦乌诸酋长之战，卫理公会传教团（1826年），陶法阿豪胜于韦拉塔（1826年）与劳菲利汤加、阿莱阿莫图阿之受立（1827年），至陶法阿豪称汤加国王（1845年）止。')],
   src='enwiki;britannica_tonga')
rp(HAW, [P(1490, 1725, 'From ʻUmi-a-Līloa', '自乌米·阿·利洛阿起',
           'From ʻUmi-a-Līloa\'s overthrow of Hākau and his rule of almost the whole island (c. 1490): the royal centres of Waipiʻo and Kona, the line of Līloa through Keawenui-a-ʻUmi, Lonoikamakahiki and Keaweʻīkekahialiʻiokamoku, the defeat of Kamalālāwalu of Maui, until Alapaʻinui\'s usurpation (c. 1725).',
           '自乌米·阿·利洛阿推翻哈考并统治几乎全岛（约1490年）起：怀皮奥与科纳之王室中心，利洛阿世系经凯阿韦努伊·阿·乌米、洛诺伊卡马基希基至凯阿韦伊凯卡希阿利伊奥卡莫库，击败茂宜之卡马拉拉瓦卢，至阿拉派努伊篡位（约1725年）止。'),
         P(1725, 1754, 'Rule of Alapaʻinui', '阿拉派努伊之治',
           'From the usurpation of Alapaʻinui, nephew of Keaweʻīkekahialiʻiokamoku (c. 1725; a change of ruling house): his wars with Maui and Oʻahu and the brief rule of his son Keaweʻōpala, until Kalaniʻōpuʻu took the island (1754).',
           '自凯阿韦伊凯卡希阿利伊奥卡莫库之侄阿拉派努伊篡位（约1725年；统治家族更替）起：其与茂宜及瓦胡之战及其子凯阿韦奥帕拉之短暂统治，至卡拉尼奥普乌取得该岛（1754年）止。'),
         P(1754, 1782, 'Reign of Kalaniʻōpuʻu', '卡拉尼奥普乌之治',
           'From Kalaniʻōpuʻu\'s defeat of Keaweʻōpala, restoring the line of Līloa (1754; a change of ruling house): his conquest of Hāna on Maui, the visits of Cook and the death of Cook at Kealakekua (1779), until his death (1782).',
           '自卡拉尼奥普乌击败凯阿韦奥帕拉、恢复利洛阿世系（1754年；统治家族更替）起：其征服茂宜之哈纳，库克之来访与库克死于凯阿拉凯夸（1779年），至其去世（1782年）止。'),
         P(1782, 1795, 'Civil war and conquest of the islands', '内战与诸岛之征服',
           'From the Battle of Mokuʻōhai (1782), where Kamehameha defeated Kīwalaʻō: the war with Keōua Kūʻahuʻula and Keawemauhili for the island, which ended with Keōua\'s death at Puʻukoholā (1791), the invasion of Maui (Kepaniwai, 1790), until the Battle of Nuʻuanu (1795).',
           '自莫库奥海之战（1782年），卡美哈梅哈击败基瓦拉奥起：与凯奥瓦·库阿胡乌拉及凯阿韦毛希利争夺全岛之战，至凯奥瓦死于普乌科霍拉（1791年）而终，入侵茂宜（凯帕尼怀，1790年），至努乌阿努之战（1795年）止。'),
         P(1795, 1819, 'Reign of Kamehameha I', '卡美哈梅哈一世之治',
           'From the Battle of Nuʻuanu (1795): the kingdom of all the islands but Kauaʻi under royal governors, the failed invasions of Kauaʻi and the agreement of 1810, the sandalwood trade and the court at Honolulu and Kailua-Kona, until the death of Kamehameha I (1819).',
           '自努乌阿努之战（1795年）起：除考爱外诸岛之王国由王室总督治理，入侵考爱之失败与1810年协议，檀香木贸易与火奴鲁鲁及凯卢阿-科纳之宫廷，至卡美哈梅哈一世去世（1819年）止。'),
         P(1819, 1840, 'From the ʻAi Noa to the constitution', '自共食运动至宪法',
           'From the ʻAi Noa (1819), when Kamehameha II and Kaʻahumanu abolished the kapu system: the American missionaries (1820), the regency of Kaʻahumanu, the Hawaiian alphabet and schools, the court at Lāhainā, until the constitution of 1840.',
           '自共食运动（1819年），卡美哈梅哈二世与卡阿胡马努废卡普制度起：美国传教士（1820年），卡阿胡马努摄政，夏威夷字母与学校，拉海纳之宫廷，至1840年宪法止。'),
         P(1840, 1864, 'Constitutional kingdom of 1840 and 1852', '1840与1852年宪法之王国',
           'From the constitution of 1840 (a change of government type): the Paulet affair (1843) and the recognition of independence by Britain and France, the Great Māhele (1848), the constitution of 1852, the whaling economy and the epidemics, until the constitution of 1864.',
           '自1840年宪法（政体变更）起：保莱特事件（1843年）与英法承认独立，大分地（1848年），1852年宪法，捕鲸经济与疫病，至1864年宪法止。'),
         P(1864, 1873, 'Constitution of 1864', '1864年宪法',
           'Short phase: a mandatory boundary follows (a change of ruling house, 1873). From Kamehameha V\'s constitution of 1864, which strengthened the crown and dropped the kuhina nui: the growth of the sugar plantations, until the end of the House of Kamehameha (1872) and the election of Lunalilo (1873).',
           '短阶段：其后为强制分界（1873年统治家族更替）。自卡美哈梅哈五世之1864年宪法（加强王权、废库希纳·努伊）起：甘蔗种植园之扩展，至卡美哈梅哈家族绝嗣（1872年）与卢纳利洛当选（1873年）止。'),
         P(1873, 1874, 'Reign of Lunalilo', '卢纳利洛之治',
           'Short phase: a mandatory boundary (a change of ruling house). From the election of Lunalilo by plebiscite and the legislature (January 1873): the mutiny of the Household Guard, until his death and the election of Kalākaua (February 1874).',
           '短阶段：强制分界（统治家族更替）。自卢纳利洛经公民投票与立法机构当选（1873年1月）起：王室卫队哗变，至其去世与卡拉卡瓦当选（1874年2月）止。'),
         P(1874, 1887, 'Reign of Kalākaua to 1887', '卡拉卡瓦之治至1887年',
           'From the election of Kalākaua (1874; a change of ruling house): the Reciprocity Treaty of 1875 and the sugar boom, the king\'s world tour (1881), ʻIolani Palace and the revival of the hula, until the "Bayonet Constitution" (1887).',
           '自卡拉卡瓦当选（1874年；统治家族更替）起：1875年互惠条约与蔗糖繁荣，国王环球之行（1881年），伊奥拉尼宫与草裙舞之复兴，至“刺刀宪法”（1887年）止。'),
         P(1887, 1893, 'Bayonet Constitution and the overthrow', '刺刀宪法与推翻',
           'Short phase: a mandatory boundary follows (the end of the polity). From the constitution forced on Kalākaua by the Hawaiian League and the Honolulu Rifles (1887): the Wilcox rebellion (1889), the accession of Liliʻuokalani (1891), until her overthrow (January 1893).',
           '短阶段：其后为强制分界（政权终结）。自夏威夷联盟与火奴鲁鲁步枪队强加于卡拉卡瓦之宪法（1887年）起：威尔科克斯起事（1889年），利留卡拉尼即位（1891年），至其被推翻（1893年1月）止。')],
   src='enwiki;kirch2010')
rp(RHI, [P(1893, 1894, 'Provisional Government of Hawaii', '夏威夷临时政府',
           SM + 'From the overthrow of the monarchy (17 January 1893): the Provisional Government of the Committee of Safety under Sanford Dole, the failed annexation treaty and the Blount report, until the constitution of the republic (4 July 1894).',
           SMZ + '自推翻君主制（1893年1月17日）起：治安委员会之临时政府，由桑福德·多尔领导，兼并条约之失败与布朗特报告，至共和国宪法（1894年7月4日）止。'),
         P(1894, 1898, 'Republic of Hawaii', '夏威夷共和国',
           SM + 'From the constitution of 4 July 1894: the oligarchic republic of the planters and merchants, the royalist counter-revolution of January 1895 and the imprisonment and abdication of Liliʻuokalani, until annexation by the United States (1898).',
           SMZ + '自1894年7月4日宪法起：种植园主与商人之寡头共和国，1895年1月保皇派之反革命与利留卡拉尼之监禁及逊位，至被美国兼并（1898年）止。')])
rp(TON19, [P(1845, 1875, 'Unification under Tupou I', '图普一世之统一',
             'From the proclamation of George Tupou I (1845): the defeat of the last pagan chiefs and the unification of the islands (1852), the Code of Vavaʻu (1850), the emancipation edict (1862) and Tupou College (1866), until the constitution of 1875.',
             '自乔治·图普一世称王（1845年）起：击败最后之异教酋长并统一诸岛（1852年），《瓦瓦乌法典》（1850年），解放敕令（1862年）与图普学院（1866年），至1875年宪法止。'),
           P(1875, 1900, 'Constitutional kingdom', '立宪王国',
             'From the constitution of 4 November 1875 (a change of government type): the premiership of Shirley Baker and the Free Church of Tonga (1885), the accession of George Tupou II (1893), until the Treaty of Friendship with Britain (1900).',
             '自1875年11月4日宪法（政体变更）起：雪利·贝克之总理任期与汤加自由教会（1885年），乔治·图普二世即位（1893年），至与英国之《友好条约》（1900年）止。')],
   src='enwiki;britannica_tonga')
rp(TON, [P(1970, 2010, 'From the end of the protectorate', '自保护国终止起',
           'From the end of the British protectorate (4 June 1970): the reign of Tāufaʻāhau Tupou IV and his appointed governments, the pro-democracy movement of ʻAkilisi Pōhiva, the riots of 2006 and the accession of George Tupou V, until the reforms and election of 2010.',
           '自英国保护国终止（1970年6月4日）起：陶法阿豪·图普四世及其任命之政府，阿基利西·波希瓦之民主运动，2006年骚乱与乔治·图普五世即位，至2010年改革与选举止。'),
         P(2010, '', 'Since the reforms of 2010', '2010年改革以来',
           'From the election of November 2010, the first in which most of the Legislative Assembly was elected by the people and chose the Prime Minister: the governments of Tuʻivakanō, Pōhiva and their successors, the accession of Tupou VI (2012) and the Hunga Tonga eruption (2022).',
           '自2010年11月选举，立法议会多数首次由民选并由其选举首相起：图伊瓦卡诺、波希瓦及其继任者之政府，图普六世即位（2012年）与洪加汤加火山爆发（2022年）。')])
rp(WSM, [P(1962, 1991, 'Parliament of the matai', '马塔伊议会',
           'From independence (1 January 1962): the joint heads of state Malietoa Tanumafili II and Tupua Tamasese Meaʻole, a parliament elected by the matai (chiefs) alone, the rise of the Human Rights Protection Party (1982), until the first elections by universal suffrage (1991).',
           '自独立（1962年1月1日）起：马列托阿·塔努马菲利二世与图普阿·塔马塞塞·梅阿奥莱共任国家元首，议会仅由马塔伊（酋长）选举，人权保护党之兴起（1982年），至首次普选（1991年）止。'),
         P(1991, 2021, 'Universal suffrage and HRPP government', '普选与人权保护党执政',
           'From the elections of April 1991, the first by universal suffrage (after the referendum of 1990): the long governments of the Human Rights Protection Party under Tofilau and Tuilaʻepa, the renaming as Samoa (1997), the tsunami of 2009, until the constitutional crisis of 2021.',
           '自1991年4月选举，即首次普选（经1990年公投）起：人权保护党在托菲劳与图伊拉埃帕领导下之长期执政，更名萨摩亚（1997年），2009年海啸，至2021年宪政危机止。'),
         P(2021, '', 'Since the constitutional crisis of 2021', '2021年宪政危机以来',
           'Short phase: the open current phase, from a turning point that ends the HRPP\'s 39 years in government. From the constitutional crisis after the election of April 2021, settled by the courts in favour of Fiamē Naomi Mataʻafa\'s FAST party: her government, the split of FAST and the election of 2025 under Laʻauli Leuatea Schmidt.',
           '短阶段：当前未结束之阶段，始于结束人权保护党39年执政之转折点。自2021年4月选举后之宪政危机，法院裁决支持菲亚梅·娜奥米·马塔阿法之FAST党起：其政府，FAST分裂与2025年选举后拉奥利·莱乌阿特亚·施密特之政府。')])
rp(NIU, [P(1974, 2004, 'Self-government', '自治',
           'From self-government in free association with New Zealand (19 October 1974): the premierships of Robert Rex and his successors, the airport and emigration to New Zealand that halved the population, until Cyclone Heta (2004).',
           '自与新西兰自由联系之自治（1974年10月19日）起：罗伯特·雷克斯及其继任者之总理任期，机场与移居新西兰使人口减半，至赫塔飓风（2004年）止。'),
         P(2004, '', 'Since Cyclone Heta', '赫塔飓风以来',
           'From Cyclone Heta (January 2004), which destroyed much of Alofi: reconstruction with New Zealand aid, the governments of Young Vivian, Toke Talagi and Dalton Tagelagi, and the renaming of the premier as prime minister.',
           '自赫塔飓风（2004年1月），阿洛菲大半被毁起：新西兰援助下之重建，扬·维维安、托克·塔拉吉与道尔顿·塔格拉吉之政府，以及总理改称首相。')])
for pid in NEW:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 5. RULERS (enwiki lists, checked row by row; Chinese names from zhwiki
#    langlinks where they exist, otherwise Xinhua-style transliterations made in the batch)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in (TTE, HAW, RHI, TON19, TON, WSM, NIU)}
USED = set()
GEN = ('reign dates by genealogical reckoning (Kamakau; Fornander)', '在位年代据世系推算（卡马考；福南德）')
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
MON, HOG, HOS, REG, EFF, RIV = 'monarch', 'head_of_government', 'head_of_state', 'regent', 'effective_ruler', 'rival_claimant'
AN, ANF, KING, QUEEN = 'title.alii_nui', 'title.alii_nui_f', 'title.king', 'title.queen'
LIST_HI = ('enwiki "Aliʻi nui of Hawaiʻi"', '英文维基“夏威夷阿利伊努伊”')
# --- Hawaiian Kingdom (enwiki "Aliʻi nui of Hawaiʻi", "Hawaiian Kingdom", "Kuhina Nui"; zhwiki langlinks)
for en, zh, s, e, t, x_en, x_zh in [
        ('ʻUmi-a-Līloa', '乌米·阿·利洛阿', 1490, 1525, AN, 'overthrew his half-brother Hākau', '推翻异母兄哈考'),
        ('Keliʻiokaloa', '凯利伊奥卡洛阿', 1525, 1545, AN, '', ''),
        ('Keawenui-a-ʻUmi', '凯阿韦努伊·阿·乌米', 1545, 1575, AN, '', ''),
        ('Kaikilani', '凯基拉尼', 1575, 1605, ANF, 'with her husband Lonoikamakahiki', '与其夫洛诺伊卡马基希基共治'),
        ('Keakealani Kāne', '凯阿凯阿拉尼·卡内', 1605, 1635, AN, '', ''),
        ('Keakamāhana', '凯阿卡马哈纳', 1635, 1665, ANF, '', ''),
        ('Keakealaniwahine', '凯阿凯阿拉尼瓦希内', 1665, 1695, ANF, '', ''),
        ('Keaweʻīkekahialiʻiokamoku', '凯阿韦伊凯卡希阿利伊奥卡莫库', 1695, 1725, AN, 'co-ruler with his half-sister and wife Kalanikauleleiaiwi', '与其异母妹兼妻卡拉尼考莱莱亚伊维共治')]:
    R(HAW, '', en, zh, s, e, t, MON, sp='circa', ep='circa', cert='probable', x_en=GEN[0] + ('; ' + x_en if x_en else ''), x_zh=GEN[1] + ('；' + x_zh if x_zh else ''), lst=LIST_HI)
R(HAW, '', 'Alapaʻinui', '阿拉派努伊', 1725, 1754, AN, MON, sp='circa', cert='probable', x_en='usurper, nephew of Keaweʻīkekahialiʻiokamoku; died 1754', x_zh='篡位者，凯阿韦伊凯卡希阿利伊奥卡莫库之侄；卒于1754年', lst=LIST_HI)
R(HAW, '', 'Keaweʻōpala', '凯阿韦奥帕拉', 1754, 1754, AN, MON, cert='probable', x_en='son of Alapaʻinui; overthrown by Kalaniʻōpuʻu after about a year', x_zh='阿拉派努伊之子；约一年后为卡拉尼奥普乌所推翻', lst=LIST_HI)
R(HAW, '', 'Kalaniʻōpuʻu', '卡拉尼奥普乌', 1754, 1782, AN, MON, x_en='"Terreeoboo, King of Owhyhee" to Cook; died April 1782', x_zh='库克称“夏威夷之王特里奥布”；1782年4月卒', lst=LIST_HI)
R(HAW, '', 'Kīwalaʻō', '基瓦拉奥', 1782, 1782, AN, MON, x_en='April – July 1782; killed at Mokuʻōhai', x_zh='1782年4—7月；死于莫库奥海', lst=LIST_HI)
R(HAW, '', 'Kamehameha I', '卡美哈梅哈一世', 1782, 1795, AN, MON, x_en='aliʻi nui of Kohala and Kona from Mokuʻōhai (1782), of the whole island from 1791; king of the islands from 1795', x_zh='自莫库奥海（1782年）为科哈拉与科纳之阿利伊努伊，1791年起统全岛；1795年起为诸岛之王', lst=LIST_HI)
R(HAW, '', 'Keōua Kūʻahuʻula', '凯奥瓦·库阿胡乌拉', 1782, 1791, AN, RIV, x_en='held Kaʻū and Puna against Kamehameha; killed at Puʻukoholā (1791)', x_zh='据卡乌与普纳与卡美哈梅哈对抗；死于普乌科霍拉（1791年）', lst=LIST_HI)
R(HAW, 'R016674', 'Kamehameha I', '卡美哈梅哈一世', 1795, 1819, KING, MON, x_en='king of the islands from the conquest of Oʻahu (1795); Kauaʻi submitted in 1810', x_zh='自征服瓦胡（1795年）为诸岛之王；考爱1810年归附', lst=('enwiki "Hawaiian Kingdom"', '英文维基“夏威夷王国”'))
for rid, en, zh, s, e, t in [('R016675', 'Kamehameha II', '卡美哈梅哈二世', 1819, 1824, KING), ('R016676', 'Kamehameha III', '卡美哈梅哈三世', 1824, 1854, KING),
                             ('R016679', 'Kamehameha IV', '卡美哈梅哈四世', 1854, 1863, KING), ('R016682', 'Kamehameha V', '卡美哈梅哈五世', 1863, 1872, KING),
                             ('R016683', 'Lunalilo', '卢纳利洛', 1873, 1874, KING), ('R016684', 'Kalākaua', '卡拉卡瓦', 1874, 1891, KING),
                             ('R016685', 'Liliʻuokalani', '利留卡拉尼', 1891, 1893, QUEEN)]:
    R(HAW, rid, en, zh, s, e, t, MON, lst=('enwiki "Hawaiian Kingdom"', '英文维基“夏威夷王国”'))
R(HAW, '', 'Kaʻahumanu', '卡阿胡马努', 1819, 1832, 'title.kuhina_nui', REG, x_en='kuhina nui, co-ruler with Kamehameha II and regent for Kamehameha III to her death (1832)', x_zh='库希纳·努伊，与卡美哈梅哈二世共治，摄政卡美哈梅哈三世至其去世（1832年）', lst=('enwiki "Kuhina Nui"', '英文维基“库希纳·努伊”'))
R(HAW, 'R016677', 'Kekāuluohi', '凯卡乌卢奥希', 1840, 1845, 'title.kuhina_nui', HOG, alt_en='Kaʻahumanu III', alt_zh='卡阿胡马努三世', x_en='kuhina nui from 1839; clipped to the constitutional period (A.3)', x_zh='1839年起任库希纳·努伊；截至立宪时期（A.3）', lst=('enwiki "Kuhina Nui"', '英文维基“库希纳·努伊”'))
for rid, en, zh, s, e, ae, az in [('R016678', 'Keoni Ana', '凯奥尼·阿纳', 1845, 1855, 'John Young II', '小约翰·扬'),
                                  ('R016680', 'Victoria Kamāmalu', '维多利亚·卡玛玛鲁', 1855, 1863, '', ''),
                                  ('R016681', 'Mataio Kekūanaōʻa', '马塔约·凯库阿纳奥阿', 1863, 1864, '', '')]:
    R(HAW, rid, en, zh, s, e, 'title.kuhina_nui', HOG, alt_en=ae, alt_zh=az, x_en='the office was abolished by the constitution of 1864' if s == 1863 else '', x_zh='该职由1864年宪法废除' if s == 1863 else '', lst=('enwiki "Kuhina Nui"', '英文维基“库希纳·努伊”'))
# --- Republic of Hawaii
R(RHI, 'R019360', 'Sanford Dole', '桑福德·多尔', 1893, 1898, 'title.president', HOS, alt_en='Sanford B. Dole', alt_zh='桑福德·B·多尔', x_en='President of the Provisional Government (1893–1894), then President of the Republic of Hawaii (1894–1898)', x_zh='临时政府总统（1893—1894年），后任夏威夷共和国总统（1894—1898年）')
# --- Kingdom of Maui (enwiki "Aliʻi nui of Maui", "Kahekili II", "Kalanikūpule")
LIST_MA = ('enwiki "Aliʻi nui of Maui"', '英文维基“茂宜阿利伊努伊”')
R(MAUI, '', 'Piʻilani', '皮伊拉尼', 1500, '', AN, MON, sp='circa', ep='unknown', cert='probable', x_en='the first to unite the island (late 15th or early 16th century); later reigns undated before Kekaulike', x_zh='首位统一全岛者（15世纪末或16世纪初）；凯考利凯以前之后继诸王无年代', lst=LIST_MA)
R(MAUI, '', 'Kekaulike', '凯考利凯', '', 1736, AN, MON, sp='unknown', cert='probable', lst=LIST_MA)
R(MAUI, '', 'Kamehamehanui Ailuʻau', '卡美哈梅哈努伊·艾卢奥', 1736, 1765, AN, MON, cert='probable', lst=LIST_MA)
R(MAUI, '', 'Kahekili II', '卡赫基利二世', 1765, 1794, AN, MON, x_en='"Titeeree, King of Mowee"; conquered Oʻahu (1783); died July 1794', x_zh='“茂宜之王蒂蒂里”；征服瓦胡（1783年）；1794年7月卒', lst=LIST_MA)
R(MAUI, '', 'Kāʻeokūlani', '卡埃奥库拉尼', 1794, 1794, AN, MON, x_en='half-brother of Kahekili; ruled Maui and Molokaʻi under Kahekili\'s settlement; killed in the war with Kalanikūpule (December 1794)', x_zh='卡赫基利之异母弟；依卡赫基利之安排统治茂宜与莫洛凯；与卡拉尼库普莱交战被杀（1794年12月）', lst=LIST_MA)
R(MAUI, '', 'Kalanikūpule', '卡拉尼库普莱', 1794, 1795, AN, MON, x_en='son of Kahekili, king of Oʻahu and Maui; defeated at Nuʻuanu and killed (1795)', x_zh='卡赫基利之子，瓦胡与茂宜之王；败于努乌阿努被杀（1795年）', lst=LIST_MA)
# --- Kingdom of Oʻahu (enwiki "Aliʻi nui of Oʻahu")
LIST_OA = ('enwiki "Aliʻi nui of Oʻahu"', '英文维基“瓦胡阿利伊努伊”')
R(OAHU, '', 'Māʻilikūkahi', '马伊利库卡希', 1490, '', AN, MON, sp='circa', ep='unknown', cert='probable', x_en='around 1480–1490 by genealogical reckoning', x_zh='据世系推算约1480—1490年', lst=LIST_OA)
for en, zh, s, e in [('Kaʻihikapu-a-Kākuhihewa', '凯伊希卡普·阿·卡库希赫瓦', 1640, 1660), ('Kahoʻowahaokalani', '卡霍奥瓦哈奥卡拉尼', 1660, 1680),
                     ('Kauākahiakahoʻowaha', '考阿卡希阿卡霍奥瓦哈', 1680, 1690), ('Kūaliʻi', '库阿利伊', 1690, 1730)]:
    R(OAHU, '', en, zh, s, e, AN, MON, sp='circa', ep='circa', cert='probable', x_en=GEN[0], x_zh=GEN[1], lst=LIST_OA)
R(OAHU, '', 'Kapiʻiohoʻokalani', '卡皮伊奥霍奥卡拉尼', 1730, 1737, AN, MON, sp='circa', cert='probable', lst=LIST_OA)
for en, zh, s, e, x_en, x_zh in [('Kanahāokalani', '卡纳哈奥卡拉尼', 1737, 1738, '', ''),
                                 ('Peleʻioholani', '佩莱伊奥霍拉尼', 1738, 1770, 'also aliʻi nui of Kauaʻi (1730–1770)', '兼任考爱阿利伊努伊（1730—1770年）'),
                                 ('Kūmahana', '库马哈纳', 1770, 1773, 'deposed by the chiefs', '为诸酋长所废'),
                                 ('Kahahana', '卡哈哈纳', 1773, 1783, 'foster son of Kahekili II; defeated and killed by him', '卡赫基利二世之养子；为其所败被杀')]:
    R(OAHU, '', en, zh, s, e, AN, MON, cert='probable', x_en=x_en, x_zh=x_zh, lst=LIST_OA)
# --- Kingdom of Kauaʻi (enwiki "Aliʻi nui of Kauaʻi"); rows clipped to the span under D1 b
LIST_KA = ('enwiki "Aliʻi nui of Kauaʻi"', '英文维基“考爱阿利伊努伊”')
for en, zh, s, e, t, x_en, x_zh in [
        ('Kukona', '库科纳', 1350, 1380, AN, 'defeated Kalaunuiohua of Hawaiʻi at Kōloa', '于科洛阿击败夏威夷之卡劳努伊奥胡阿'),
        ('Manokalanipō', '马诺卡拉尼波', 1380, 1410, AN, '', ''), ('Kaumakaʻamano', '考马卡阿马诺', 1410, 1430, AN, '', ''),
        ('Kahakuʻakane', '卡哈库阿卡内', 1430, 1460, AN, '', ''), ('Kuwalupaukamoku', '库瓦卢保卡莫库', 1460, 1480, AN, '', ''),
        ('Kahakumakapaweo', '卡哈库马卡帕韦奥', 1480, 1510, AN, '', ''), ('Kalanikukuma', '卡拉尼库库马', 1510, 1540, AN, '', ''),
        ('Kahakumakaliua', '卡哈库马卡利乌阿', 1540, 1560, AN, '', ''), ('Kamakapu', '卡马卡普', 1560, 1580, AN, '', ''),
        ('Kawelo-mahamahaia', '卡韦洛·马哈马哈伊阿', 1580, 1600, AN, '', ''), ('Kawelomakualua', '卡韦洛马库阿卢阿', 1600, 1620, AN, '', ''),
        ('Kaweloaikanaka', '卡韦洛艾卡纳卡', 1620, 1650, AN, 'last of the line of Puna', '普纳世系之末'),
        ('Kawelo-a-Maihuna-aliʻi', '卡韦洛·阿·迈胡纳·阿利伊', 1650, 1670, AN, 'usurper', '篡位者'),
        ('Kūaliʻi', '库阿利伊', 1670, 1730, AN, 'also aliʻi nui of Oʻahu', '兼任瓦胡阿利伊努伊')]:
    if e <= KAUAI_START:
        continue
    s2 = max(s, KAUAI_START)
    R(KAUAI, '', en, zh, s2, e, t, MON, sp='circa', ep='circa', cert='probable', x_en=GEN[0] + ('; ' + x_en if x_en else '') + ('; clipped to the span' if s2 != s else ''),
      x_zh=GEN[1] + ('；' + x_zh if x_zh else '') + ('；截至时段' if s2 != s else ''), lst=LIST_KA)
R(KAUAI, '', 'Peleʻioholani', '佩莱伊奥霍拉尼', 1730, 1770, AN, MON, cert='probable', x_en='also aliʻi nui of Oʻahu (1738–1770)', x_zh='兼任瓦胡阿利伊努伊（1738—1770年）', lst=LIST_KA)
R(KAUAI, '', 'Kamakahelei', '卡马卡赫莱伊', 1770, 1794, ANF, MON, x_en='ruling chiefess at Cook\'s landing (1778); her consort Kāʻeokūlani led the wars abroad', x_zh='库克登陆（1778年）时在位之女酋；其夫卡埃奥库拉尼主持对外之战', lst=LIST_KA)
R(KAUAI, '', 'Kaumualiʻi', '考穆阿利伊', 1794, 1810, AN, MON, x_en='vassal of Kamehameha I from the agreement of 1810 until his death (1824)', x_zh='自1810年协议为卡美哈梅哈一世之藩属，至其去世（1824年）', lst=LIST_KA)
# --- Tuʻi Tonga Empire (enwiki "Tuʻi Tonga", "Tuʻi Haʻatakalaua", "Tuʻi Kanokupolu"; Britannica)
LIST_TT = ('enwiki "Tuʻi Tonga" (the list collected from Laufilitonga)', '英文维基“图伊汤加”（采自劳菲利汤加之名录）')
TT, THK, TKP = 'title.tui_tonga', 'title.tui_haatakalaua', 'title.tui_kanokupolu'
R(TTE, '', 'ʻAhoʻeitu', '阿霍埃图', 950, '', TT, MON, sp='circa', ep='unknown', cert='disputed', x_en='the traditional first Tuʻi Tonga, son of the god Tangaloa (I4 v1.16)', x_zh='传统所称首任图伊汤加，天神坦加洛阿之子（I4 v1.16）', lst=LIST_TT)
R(TTE, '', 'Tuʻitātui', '图伊塔图伊', 1100, '', TT, MON, sp='circa', ep='unknown', cert='probable', x_en='"around 1100"; builder of the Haʻamonga ʻa Maui', x_zh='“约1100年”；哈阿蒙加毛伊之建造者', lst=LIST_TT)
R(TTE, '', 'Talakaifaiki', '塔拉凯法伊基', 1250, '', TT, MON, sp='circa', ep='unknown', cert='probable', x_en='"around 1250"; lost Samoa to the Malietoa line', x_zh='“约1250年”；萨摩亚为马列托阿系所夺', lst=LIST_TT)
R(TTE, '', 'Kauʻulufonua I', '考乌卢福努阿一世', 1470, '', TT, MON, sp='circa', ep='unknown', cert='probable', alt_en='Kauʻulufonuafekai', alt_zh='考乌卢福努阿费凯', x_en='"around 1470"; gave the temporal power to his brother as Tuʻi Haʻatakalaua', x_zh='“约1470年”；将世俗权力授其弟，称图伊哈阿塔卡劳阿', lst=LIST_TT)
R(TTE, '', 'Fatafehi', '法塔费希', 1600, '', TT, MON, sp='circa', ep='unknown', cert='probable', x_en='"around 1600"', x_zh='“约1600年”', lst=LIST_TT)
R(TTE, '', 'Kauʻulufonua III', '考乌卢福努阿三世', 1643, 1643, TT, MON, sp='floruit', ep='floruit', x_en='met by Abel Tasman in 1643', x_zh='1643年阿贝尔·塔斯曼见之', lst=LIST_TT)
R(TTE, '', 'Paulaho', '保拉霍', 1777, 1777, TT, MON, sp='floruit', ep='floruit', x_en='"Poulaho" to Cook (1777)', x_zh='库克称之“保拉霍”（1777年）', lst=LIST_TT)
R(TTE, '', 'Fuanunuiava', '富阿努努伊阿瓦', 1795, 1810, TT, MON, sp='circa', cert='probable', x_en='took the title from his uncle Maʻulupekotofa around 1795; died 1810', x_zh='约1795年自其叔毛卢佩科托法取得称号；卒于1810年', lst=LIST_TT)
R(TTE, 'R007174', 'Laufilitonga', '劳菲利汤加', 1827, 1845, TT, MON, x_en='installed in 1827 after his defeat at Velata (1826), a sacred king without power; the title lapsed at his death (1865)', x_zh='1826年韦拉塔之败后于1827年受立，为无实权之神圣君主；其1865年去世后称号遂废', lst=LIST_TT)
R(TTE, '', 'Moʻungāmotuʻa', '莫翁加莫图阿', 1470, '', THK, EFF, sp='circa', ep='unknown', cert='probable', x_en='the first Tuʻi Haʻatakalaua, "around 1470"', x_zh='首任图伊哈阿塔卡劳阿，“约1470年”', lst=('enwiki "Tuʻi Haʻatakalaua"', '英文维基“图伊哈阿塔卡劳阿”'))
R(TTE, '', 'Fotofili', '福托菲利', 1643, 1643, THK, EFF, sp='floruit', ep='floruit', x_en='met by Abel Tasman in 1643', x_zh='1643年阿贝尔·塔斯曼见之', lst=('enwiki "Tuʻi Haʻatakalaua"', '英文维基“图伊哈阿塔卡劳阿”'))
LIST_TK = ('enwiki "Tuʻi Kanokupolu"', '英文维基“图伊卡诺库波卢”')
R(TTE, '', 'Mataelehaʻamea', '马塔埃莱哈阿梅阿', 1650, '', TKP, EFF, sp='circa', ep='unknown', cert='probable', x_en='established the supremacy of the Tuʻi Kanokupolu in war with the Tuʻi Haʻatakalaua Vaea (c. 1650)', x_zh='与图伊哈阿塔卡劳阿瓦埃亚交战，确立图伊卡诺库波卢之优势（约1650年）', lst=LIST_TK)
R(TTE, '', 'Mumui', '穆穆伊', '', 1797, TKP, EFF, sp='unknown', cert='probable', x_en='installed by his son Tukuʻaho; died soon after the LMS missionaries arrived (1797)', x_zh='由其子图库阿霍所立；伦敦传道会传教士至（1797年）后不久卒', lst=LIST_TK)
R(TTE, '', 'Tukuʻaho', '图库阿霍', 1797, 1799, TKP, EFF, x_en='assassinated in 1799', x_zh='1799年遇刺', lst=LIST_TK)
R(TTE, '', 'Tupou Mālohi', '图普·马洛希', 1808, 1809, TKP, EFF, x_en='appointed after a nine-year interregnum; resigned a year later (title kept to 1812)', x_zh='经九年空位后受任；一年后辞去（名义保有称号至1812年）', lst=LIST_TK)
R(TTE, '', 'Aleamotuʻa', '阿莱阿莫图阿', 1826, 1845, TKP, EFF, alt_en='Josiah Tupou', alt_zh='约西亚·图普', x_en='installed 7 December 1827; died 1845', x_zh='1827年12月7日受立；卒于1845年', lst=LIST_TK)
# --- Kingdom of Tonga (19th century) (enwiki "Prime Minister of Tonga", "List of monarchs of Tonga")
R(TON19, 'R024210', 'George Tupou I', '乔治·图普一世', 1845, 1893, KING, MON, alt_en='Tāufaʻāhau', alt_zh='陶法阿豪')
R(TON19, 'R024211', 'George Tupou II', '乔治·图普二世', 1893, 1900, KING, MON, x_en='reigned 1893–1918; Tonga a British protected state from 1900; clipped to the span', x_zh='在位1893—1918年；1900年起汤加为英国保护国；截至时段')
R(TON19, 'R024212', 'Tēvita ʻUnga', '泰维塔·乌恩加', 1876, 1879, 'title.premier', HOG, x_en='1 January 1876 – 18 December 1879; the office vacant to April 1881', x_zh='1876年1月1日—1879年12月18日；其后该职空缺至1881年4月')
R(TON19, 'R024213', 'Shirley Waldemar Baker', '雪利·沃尔德马·贝克', 1881, 1890, 'title.premier', HOG, x_en='April 1881 – July 1890', x_zh='1881年4月—1890年7月')
R(TON19, 'R024214', 'Siaosi Tukuʻaho', '西奥西·图库阿霍', 1890, 1893, 'title.premier', HOG)
R(TON19, 'R024215', 'Siosateki Tonga', '西奥萨特基·汤加', 1893, 1900, 'title.premier', HOG, alt_en='Siosateki Veikune', alt_zh='西奥萨特基·韦库内', x_en='premier 1893 – January 1905; clipped to the span', x_zh='1893年至1905年1月任总理；截至时段')
# --- Kingdom of Tonga (1970–)
for rid, en, zh, s, e, t in [('R022038', 'Tāufaʻāhau Tupou IV', '陶法阿豪·图普四世', 1970, 2006, KING), ('R022039', 'George Tupou V', '乔治·图普五世', 2006, 2012, KING),
                             ('R022042', 'Tupou VI', '图普六世', 2012, '', KING)]:
    R(TON, rid, en, zh, s, e, t, MON, x_en='reigned from 1965; clipped to the span' if rid == 'R022038' else '', x_zh='1965年起在位；截至时段' if rid == 'R022038' else '')
PMT = 'title.prime_minister_shouxiang'
for rid, en, zh, s, e, ae, az, x_en, x_zh in [
        ('R024221', 'Fatafehi Tuʻipelehake', '法塔费希·图伊佩莱哈克', 1970, 1991, '', '', 'premier from 1965; to 22 August 1991; clipped to the span', '1965年起任总理；至1991年8月22日；截至时段'),
        ('R024222', 'Siaosi Vaea', '西奥西·瓦埃亚', 1991, 2000, 'Baron Vaea', '瓦埃亚男爵', '', ''),
        ('R024223', 'Tupou VI', '图普六世', 2000, 2006, 'ʻUlukālala Lavaka Ata', '乌卢卡拉拉·拉瓦卡·阿塔', 'as Prince ʻUlukālala Lavaka Ata', '时为乌卢卡拉拉·拉瓦卡·阿塔亲王'),
        ('R022040', 'Feleti Sevele', '费莱蒂·塞韦莱', 2006, 2010, '', '', 'acting from 11 February 2006, appointed 30 March 2006', '2006年2月11日起代理，3月30日正式任命'),
        ('R022041', 'Sialeʻataongo Tuʻivakanō', '西亚莱阿通戈·图伊瓦卡诺', 2010, 2014, 'Lord Tuʻivakanō', '图伊瓦卡诺勋爵', '', ''),
        ('R022043', 'ʻAkilisi Pōhiva', '阿基利西·波希瓦', 2014, 2019, '', '', '', ''),
        ('R022045', 'Pōhiva Tuʻiʻonetoa', '波希瓦·图伊奥内托阿', 2019, 2021, '', '', '', ''),
        ('R022046', 'Siaosi Sovaleni', '西奥西·索瓦莱尼', 2021, 2024, '', '', '', ''),
        ('R022048', 'ʻAisake Eke', '艾萨克·埃克', 2025, 2025, '', '', '22 January – 18 December 2025', '2025年1月22日—12月18日'),
        ('R022049', 'Fatafehi Fakafānua', '法塔费希·法卡法努阿', 2025, '', 'Lord Fakafānua', '法卡法努阿勋爵', 'from 18 December 2025', '2025年12月18日起')]:
    R(TON, rid, en, zh, s, e, PMT, HOG, alt_en=ae, alt_zh=az, x_en=x_en, x_zh=x_zh, lst=('enwiki "Prime Minister of Tonga"', '英文维基“汤加首相”'))
R(TON, 'R022047', 'Samiu Vaipulu', '萨米乌·瓦伊普卢', 2024, 2025, PMT, HOG, acting=True, x_en='acting, 9 December 2024 – 22 January 2025 (44 days)', x_zh='代理，2024年12月9日—2025年1月22日（44天）', lst=('enwiki "Prime Minister of Tonga"', '英文维基“汤加首相”'))
X_('R022044', 'Sēmisi Sika: acting prime minister for 26 days (12 September – 8 October 2019), under a month (A.3)')
# --- Independent State of Samoa (enwiki "Prime Minister of Samoa", "O le Ao o le Malo")
LIST_WS = ('enwiki "Prime Minister of Samoa"', '英文维基“萨摩亚总理”')
OA = 'title.o_le_ao_o_le_malo'
R(WSM, 'R021674', 'Tupua Tamasese Meaʻole', '图普阿·塔马塞塞·梅阿奥莱', 1962, 1963, OA, HOS, x_en='joint head of state with Malietoa Tanumafili II until his death (5 April 1963)', x_zh='与马列托阿·塔努马菲利二世共任国家元首至其去世（1963年4月5日）', lst=('enwiki "O le Ao o le Malo"', '英文维基“国家元首（萨摩亚）”'))
R(WSM, 'R021676', 'Malietoa Tanumafili II', '马列托阿·塔努马菲利二世', 1962, 2007, OA, HOS, x_en='head of state for life, to 11 May 2007', x_zh='终身国家元首，至2007年5月11日', lst=('enwiki "O le Ao o le Malo"', '英文维基“国家元首（萨摩亚）”'))
R(WSM, 'R021687', 'Tui Ātua Tupua Tamasese Efi', '图伊阿图阿·图普阿·塔马塞塞·埃菲', 2007, 2017, OA, HOS, alt_en='Tui Ātua Tupua Tamasese Tupuola Tufuga Efi', alt_zh='图伊阿图阿·图普阿·塔马塞塞·图普奥拉·图富加·埃菲', lst=('enwiki "O le Ao o le Malo"', '英文维基“国家元首（萨摩亚）”'))
R(WSM, 'R021688', 'Tuimalealiʻifano Vaʻaletoʻa Sualauvi II', '图伊马莱阿利伊法诺·瓦阿莱托阿·苏阿劳维二世', 2017, '', OA, HOS, lst=('enwiki "O le Ao o le Malo"', '英文维基“国家元首（萨摩亚）”'))
for rid, en, zh, s, e, act, x_en, x_zh in [
        ('R021675', 'Mataʻafa Mulinuʻu II', '马塔阿法·穆利努乌二世', 1962, 1970, False, 'Fiamē Mataʻafa Faumuina Mulinuʻu II; prime minister from 1 October 1959; clipped to the span', '菲亚梅·马塔阿法·福穆伊纳·穆利努乌二世；1959年10月1日起任总理；截至时段'),
        ('R021677', 'Tupua Tamasese Lealofi IV', '图普阿·塔马塞塞·莱阿洛菲四世', 1970, 1973, False, '', ''),
        ('R021678', 'Mataʻafa Mulinuʻu II', '马塔阿法·穆利努乌二世', 1973, 1975, False, 'died in office (20 May 1975)', '卒于任上（1975年5月20日）'),
        ('R021679', 'Tupua Tamasese Lealofi IV', '图普阿·塔马塞塞·莱阿洛菲四世', 1975, 1976, True, 'acting, 21 May 1975 – 24 March 1976', '代理，1975年5月21日—1976年3月24日'),
        ('R021680', 'Tui Ātua Tupua Tamasese Efi', '图伊阿图阿·图普阿·塔马塞塞·埃菲', 1976, 1982, False, 'as Tupuola Efi', '时称图普奥拉·埃菲'),
        ('R021681', 'Vaʻai Kolone', '瓦阿伊·科洛内', 1982, 1982, False, '13 April – 18 September 1982', '1982年4月13日—9月18日'),
        ('R021682', 'Tui Ātua Tupua Tamasese Efi', '图伊阿图阿·图普阿·塔马塞塞·埃菲', 1982, 1982, False, '18 September – 31 December 1982', '1982年9月18日—12月31日'),
        ('R021683', 'Tofilau Eti Alesana', '托菲劳·埃蒂·阿莱萨纳', 1982, 1985, False, '', ''),
        ('R021684', 'Vaʻai Kolone', '瓦阿伊·科洛内', 1985, 1988, False, '', ''),
        ('R021685', 'Tofilau Eti Alesana', '托菲劳·埃蒂·阿莱萨纳', 1988, 1998, False, '', ''),
        ('R021686', 'Tuilaʻepa Saʻilele Malielegaoi', '图伊拉埃帕·萨伊莱莱·马利埃莱盖奥伊', 1998, 2021, False, '', ''),
        ('R021689', 'Fiamē Naomi Mataʻafa', '菲亚梅·娜奥米·马塔阿法', 2021, 2025, False, '24 May 2021 – 16 September 2025', '2021年5月24日—2025年9月16日'),
        ('R021690', 'Laʻauli Leuatea Schmidt', '拉奥利·莱乌阿特亚·施密特', 2025, '', False, 'from 16 September 2025', '2025年9月16日起')]:
    R(WSM, rid, en, zh, s, e, 'title.prime_minister', HOG, acting=act, x_en=x_en, x_zh=x_zh, lst=LIST_WS)
# --- Niue (enwiki "Prime Minister of Niue")
LIST_NU = ('enwiki "Prime Minister of Niue"', '英文维基“纽埃总理”')
for rid, en, zh, s, e, t in [('R022233', 'Elizabeth II', '伊丽莎白二世', 1974, 2022, QUEEN), ('R022240', 'Charles III', '查尔斯三世', 2022, '', KING)]:
    R(NIU, rid, en, zh, s, e, t, MON, x_en='Queen in right of New Zealand; reigned from 1952; clipped to the span' if s == 1974 else 'King in right of New Zealand', x_zh='新西兰王国之女王；1952年起在位；截至时段' if s == 1974 else '新西兰王国之国王')
for rid, en, zh, s, e, t in [('R022232', 'Robert Rex', '罗伯特·雷克斯', 1974, 1992, 'title.premier'), ('R022234', 'Young Vivian', '扬·维维安', 1992, 1993, 'title.premier'),
                             ('R022235', 'Frank Lui', '弗兰克·卢伊', 1993, 1999, 'title.premier'), ('R022236', 'Sani Lakatani', '萨尼·拉卡塔尼', 1999, 2002, 'title.premier'),
                             ('R022237', 'Young Vivian', '扬·维维安', 2002, 2008, 'title.premier'), ('R022238', 'Toke Talagi', '托克·塔拉吉', 2008, 2020, 'title.premier'),
                             ('R022239', 'Dalton Tagelagi', '道尔顿·塔格拉吉', 2020, 2024, 'title.premier'), ('R024254', 'Dalton Tagelagi', '道尔顿·塔格拉吉', 2024, '', 'title.prime_minister')]:
    R(NIU, rid, en, zh, s, e, t, HOG, lst=LIST_NU)
# --- Kingdom of Samoa (enwiki "Malietoa Laupepa", "Malietoa Talavou Tonumaipeʻa", "Tupua Tamasese Titimaea", "Mataʻafa Iosefo"; WorldStatesmen)
LIST_SK = ('enwiki "Malietoa Laupepa" and the kings\' articles; WorldStatesmen', '英文维基“马列托阿·劳佩帕”及诸王条目；WorldStatesmen')
for en, zh, s, e, role, x_en, x_zh in [
        ('Malietoa Laupepa', '马列托阿·劳佩帕', 1875, 1876, MON, 'crowned 1875 under Steinberger\'s constitution; removed by the Taʻimua (1876)', '1875年依斯坦伯格之宪法加冕；为塔伊穆阿所废（1876年）'),
        ('Malietoa Talavou Tonumaipeʻa', '马列托阿·塔拉沃·托努迈佩阿', 1879, 1880, MON, 'installed 28 August 1879; died 9 November 1880', '1879年8月28日受立；1880年11月9日卒'),
        ('Malietoa Laupepa', '马列托阿·劳佩帕', 1880, 1887, MON, 'from November 1880 (crowned by the consuls, March 1881); deposed by Germany and exiled (September 1887)', '1880年11月起（1881年3月由诸领事加冕）；为德国所废并放逐（1887年9月）'),
        ('Tupua Tamasese Titimaea', '图普阿·塔马塞塞·蒂蒂马埃阿', 1887, 1889, MON, 'installed with German backing (investiture by a foreign power of a prince of a royal house)', '在德国支持下受立（外国对王室一员之册立）'),
        ('Mataʻafa Iosefo', '马塔阿法·约瑟福', 1888, 1889, RIV, 'king chosen by Tamasese\'s opponents (September 1888)', '塔马塞塞之反对者所推之王（1888年9月）'),
        ('Malietoa Laupepa', '马列托阿·劳佩帕', 1889, 1889, MON, 'restored by the powers under the Berlin Act (9 November 1889); nominal king to his death (1898); clipped to the span', '依柏林议定书为三国所复立（1889年11月9日）；名义上为王至其去世（1898年）；截至时段')]:
    R(SAMOA, '', en, zh, s, e, KING, role, x_en=x_en, x_zh=x_zh, lst=LIST_SK)
# --- Kingdom of Uvea (enwiki "List of kings of Uvea")
LIST_UV = ('enwiki "List of kings of Uvea"', '英文维基“乌韦阿国王列表”')
LV, LVF = 'title.lavelua', 'title.lavelua_f'
if not A3:
    for en, zh, s, e in [('Tauloko', '塔乌洛科', 1400, 1426), ('Gaʻasialili', '加阿西亚利利', 1426, 1456), ('Havea Fakahau', '哈韦阿·法卡豪', 1456, 1516),
                         ('Fakahega', '法卡赫加', 1565, 1588), ('Siulano', '西乌拉诺', 1588, 1600)]:
        R(UVEA, '', en, zh, s, e, LV, MON, sp='circa', ep='circa', cert='probable', x_en='hau of the first dynasty, installed from Tonga; genealogical dates', x_zh='首王朝之豪，自汤加所立；世系年代', lst=LIST_UV)
R(UVEA, '', 'Takumasiva', '塔库马西瓦', 1600, '', LV, MON, sp='circa', ep='unknown', cert='probable', x_en='founder of the first Takumasiva dynasty (about 1600–1660)', x_zh='首个塔库马西瓦王朝（约1600—1660年）之创立者', lst=LIST_UV)
for en, zh, s, e, t, sp, x_en, x_zh, cert in [
        ('Galu Atuvaha', '加卢·阿图瓦哈', '', 1726, LV, 'unknown', '18th hau, of the Vehiʻika dynasty', '第18代豪，韦希伊卡王朝', 'probable'),
        ('Galu Fanalua', '加卢·法纳卢阿', 1726, 1756, LV, '', '', '', 'probable'),
        ('Galu Vaivaikava', '加卢·瓦伊瓦伊卡瓦', 1756, 1768, LV, '', 'joint ruler; end 1768 or 1780', '共治；止于1768或1780年', 'disputed'),
        ('Kafoka Finekata', '卡福卡·菲内卡塔', 1768, 1780, LV, '', 'joint ruler; start 1768 or 1756', '共治；始于1768或1756年', 'disputed'),
        ('Manuka', '马努卡', 1780, 1810, LV, '', 'second Takumasiva dynasty', '第二塔库马西瓦王朝', 'probable'),
        ('Tufele I', '图费莱一世', 1810, 1810, LV, '', 'assassinated in 1810', '1810年遇刺', 'probable'),
        ('Kulitea', '库利特阿', 1810, 1819, LV, '', 'Kulitea dynasty', '库利特阿王朝', 'probable'),
        ('Lavekava', '拉韦卡瓦', 1819, 1820, LV, '', 'joint ruler with Hiva', '与希瓦共治', 'probable'),
        ('Hiva', '希瓦', 1819, 1820, LV, '', 'joint ruler with Lavekava; assassinated in 1820', '与拉韦卡瓦共治；1820年遇刺', 'probable'),
        ('Muliakaaka', '穆利阿卡阿卡', 1820, 1825, LV, '', 'third Takumasiva dynasty', '第三塔库马西瓦王朝', 'certain'),
        ('Uhila', '乌希拉', 1825, 1825, LV, '', 'called "Moafa"', '称“莫阿法”', 'certain'),
        ('Toifale', '托伊法莱', 1825, 1829, LVF, '', '', '', 'certain'),
        ('Mulitoto', '穆利托托', 1829, 1829, LV, '', '', '', 'certain'),
        ('Soane-Patita Vaimua', '索阿内-帕蒂塔·瓦伊穆阿', 1829, 1831, LV, '', 'first reign', '首次在位', 'certain'),
        ('Takala', '塔卡拉', 1831, 1832, LV, '', '', '', 'certain'),
        ('Soane-Patita Vaimua', '索阿内-帕蒂塔·瓦伊穆阿', 1832, 1858, LV, '', 'second reign; baptised by the Marists, asked France for a protectorate (1842)', '再次在位；受圣母会洗礼，请为法国保护国（1842年）', 'certain'),
        ('Falakika Seilala', '法拉基卡·塞伊拉拉', 1858, 1869, LVF, '', '', '', 'certain'),
        ('Amelia Tokagahahau Aliki', '阿梅莉亚·托卡加哈豪·阿利基', 1869, 1887, LVF, '', 'reigned to 1895; signed the protectorate treaty (1887); clipped to the span', '在位至1895年；签署保护条约（1887年）；截至时段', 'certain')]:
    R(UVEA, '', en, zh, s, e, t, MON, sp=sp, cert=cert, x_en=x_en, x_zh=x_zh, lst=LIST_UV)
# --- Kingdom of Manuʻa (D2 b)
if MANUA:
    R(MANUA, '', 'Matelita', '马特利塔', 1891, 1895, 'title.tui_manua_f', MON, x_en='crowned 1891; died 1895', x_zh='1891年加冕；1895年卒', lst=('enwiki "Tui Manuʻa"', '英文维基“图伊马努阿”'))
    R(MANUA, '', 'Elisala', '埃利萨拉', 1899, 1904, 'title.tui_manua', MON, x_en='installed 25 October 1899; ceded Manuʻa to the United States (1904); governor of Manuʻa to his death (1909)', x_zh='1899年10月25日受立；将马努阿割让美国（1904年）；任马努阿总督至其去世（1909年）', lst=('enwiki "Tui Manuʻa"', '英文维基“图伊马努阿”'))
LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in (TTE, HAW, RHI, TON19, TON, WSM, NIU):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep='', share='', share_year=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep, share_pct=share, share_year=share_year).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def span_of(pid):
    s = d.spans(pid)[0]
    return int(s['start']), s['end'], s['start_precision']
ABS, CON, DUAL, ELE = 'gov.mon.absolute', 'gov.mon.constitutional', 'gov.mon.dual', 'gov.mon.elective'
# Tuʻi Tonga
att(TTE, 'government_type', ABS, '', 950, 1470, 'false', 'The sacred king held the temporal power as well', '神圣君主兼掌世俗权力', 'probable', 'enwiki;britannica_tonga', 'circa', 'circa')
att(TTE, 'government_type', DUAL, '', 1470, 1845, 'true', 'The sacred Tuʻi Tonga beside the temporal Tuʻi Haʻatakalaua and later Tuʻi Kanokupolu (effective rulers)', '神圣之图伊汤加与世俗之图伊哈阿塔卡劳阿、其后图伊卡诺库波卢（实际统治者）并立', 'probable', 'enwiki;britannica_tonga', 'circa')
att(TTE, 'capital', 'place.mua', 'seat', 950, 1845, 'true', 'Muʻa (Lapaha), the royal compound and langi of the Tuʻi Tonga; earlier residences in the Hahake district (Popua, Toloa, Heketā)', '穆阿（拉帕哈），图伊汤加之王居与朗吉；更早居于哈哈凯区（波普阿、托洛阿、赫凯塔）', 'probable', W, 'circa')
att(TTE, 'religion', 'rel.tongan_animism', 'official', 950, 1845, 'true', 'The Tuʻi Tonga as the sacred head of the traditional religion; Christianity spread among the chiefs from the 1820s', '图伊汤加为传统宗教之神圣首领；19世纪20年代起基督教在诸酋长中传播', '', W, 'circa')
att(TTE, 'language', 'lang.tongan', 'official', 950, 1845, 'true', 'Oral government; no written administration before the missions', '口头施政；传教团之前无书面行政', '', W, 'circa')
att(TTE, 'ethnic_group', 'eth.tongan', 'ruling', 950, 1845, 'true', '', '', '', W, 'circa')
# Hawaiian Kingdom
att(HAW, 'government_type', ABS, '', 1490, 1840, 'false', 'Rule of the aliʻi nui through district chiefs and the kapu system; after 1819 the king with the kuhina nui', '阿利伊努伊经各区酋长与卡普制度统治；1819年后国王与库希纳·努伊共治', 'probable', 'enwiki;kirch2010', 'circa')
att(HAW, 'government_type', CON, '', 1840, 1893, 'true', 'Constitutions of 1840, 1852, 1864 and 1887', '1840、1852、1864与1887年宪法', '', W)
for s, e, pl, prim, nen, nzh in [(1490, 1795, 'place.kailua_kona', 'false', 'The royal centres of the island kingdom moved between Waipiʻo, Kona (Kailua and Hōlualoa), Kohala and Kaʻū; Kona taken as the main seat', '岛国之王室中心于怀皮奥、科纳（凯卢阿与霍卢阿洛阿）、科哈拉与卡乌之间迁移；以科纳为主要驻地'),
                                 (1795, 1812, 'place.honolulu', 'false', 'Kamehameha I at Lāhainā and Hilo after 1795, at Honolulu (Waikīkī) from 1804', '1795年后卡美哈梅哈一世居拉海纳与希洛，1804年起居火奴鲁鲁（威基基）'),
                                 (1812, 1820, 'place.kailua_kona', 'false', 'Kamehameha I\'s residence at Kamakahonu, Kailua-Kona, to his death (1819)', '卡美哈梅哈一世居凯卢阿-科纳之卡马卡霍努至其去世（1819年）'),
                                 (1820, 1845, 'place.lahaina', 'false', '', ''),
                                 (1845, 1893, 'place.honolulu', 'true', '', '')]:
    att(HAW, 'capital', pl, 'seat', s, e, prim, nen, nzh, 'probable' if s < 1820 else '', W, 'circa' if s == 1490 else '')
att(HAW, 'religion', 'rel.hawaiian_kapu', 'official', 1490, 1819, 'true', 'The state cult of the luakini temples and the kapu system, abolished in the ʻAi Noa (1819)', '路阿基尼神庙之国家祭祀与卡普制度，于共食运动（1819年）中废除', '', W, 'circa')
att(HAW, 'religion', 'rel.protestantism', 'official', 1825, 1893, 'false', 'Congregational Protestantism of the American mission as the court\'s faith and the basis of the laws from Kaʻahumanu\'s baptism (1825); Catholicism tolerated from 1839', '自卡阿胡马努受洗（1825年）起，美国传教团之公理宗新教为宫廷之信仰与法律之基础；1839年起容许天主教', 'probable', W)
att(HAW, 'language', 'lang.hawaiian', 'official', 1490, 1893, 'true', 'Written in the missionary alphabet from the 1820s; English used beside it in government from the 1840s', '19世纪20年代起以传教士字母书写；19世纪40年代起英语并用于政府', '', W, 'circa')
att(HAW, 'ethnic_group', 'eth.kanaka_maoli', 'ruling', 1490, 1893, 'true', '', '', '', W, 'circa')
att(HAW, 'ethnic_group', 'eth.kanaka_maoli', 'predominant', 1490, 1884, 'false', 'Native Hawaiians were over 80% until the plantation immigration of the 1870s–1880s (1884 census: about 50%)', '夏威夷原住民逾80%，至19世纪70—80年代种植园移民（1884年人口普查约50%）', 'probable', W, 'circa')
# Republic of Hawaii
att(RHI, 'government_type', 'gov.provisional', '', 1893, 1894, 'false', 'The Provisional Government of the Committee of Safety', '治安委员会之临时政府', '', W)
att(RHI, 'government_type', 'gov.rep.presidential', '', 1894, 1898, 'true', 'Constitution of 4 July 1894; a narrow franchise of property owners loyal to the republic', '1894年7月4日宪法；限于效忠共和国之有产者之狭窄选举权', '', W)
att(RHI, 'capital', 'place.honolulu', 'seat', 1893, 1898, 'true', '', '', '', W)
att(RHI, 'language', 'lang.english', 'official', 1893, 1898, 'true', 'English in government, Hawaiian beside it', '政府用英语，夏威夷语并用', '', W)
# Kingdom of Tonga (19th century)
att(TON19, 'government_type', ABS, '', 1845, 1875, 'false', 'Rule of George Tupou I under the codes of 1839 and 1850', '乔治·图普一世依1839与1850年法典统治', '', 'enwiki;britannica_tonga')
att(TON19, 'government_type', CON, '', 1875, 1900, 'true', 'Constitution of 4 November 1875, with a premier and legislature', '1875年11月4日宪法，设总理与立法会', '', 'enwiki;britannica_tonga')
att(TON19, 'capital', 'place.nukualofa', 'seat', 1845, 1900, 'true', 'Nukuʻalofa; the king also resided at Lifuka (Haʻapai) in 1847–1851', '努库阿洛法；1847—1851年国王亦居利富卡（哈阿派）', '', W)
att(TON19, 'religion', 'rel.protestantism', 'official', 1845, 1900, 'true', 'Wesleyan Methodism, the king\'s faith and the basis of the codes; the Free Church of Tonga as the state church from 1885', '卫斯理宗循道会，国王之信仰与法典之基础；1885年起汤加自由教会为国教会', '', W)
att(TON19, 'language', 'lang.tongan', 'official', 1845, 1900, 'true', '', '', '', W)
att(TON19, 'ethnic_group', 'eth.tongan', 'ruling', 1845, 1900, 'true', '', '', '', W)
# Kingdom of Tonga (1970–)
att(TON, 'government_type', CON, '', 1970, '', 'true', 'Constitution of 1875 as amended; the king appointed the government until the reforms of 2010', '1875年宪法经修订；2010年改革以前由国王任命政府', '', W)
att(TON, 'capital', 'place.nukualofa', 'seat', 1970, '', 'true', '', '', '', W)
att(TON, 'religion', 'rel.christianity', 'predominant', 1970, '', 'true', 'About 98% Christian (Free Wesleyan Church, Latter-day Saints, Catholics, others)', '约98%为基督徒（自由卫斯理会、后期圣徒、天主教等）', 'probable', W, share='98', share_year='2021')
att(TON, 'language', 'lang.tongan', 'official', 1970, '', 'true', 'Tongan and English official', '汤加语与英语为官方语言', '', W)
att(TON, 'language', 'lang.english', 'official', 1970, '', 'false', '', '', '', W)
att(TON, 'ethnic_group', 'eth.tongan', 'ruling', 1970, '', 'true', '', '', '', W)
# Independent State of Samoa
att(WSM, 'government_type', 'gov.rep.parliamentary', '', 1962, '', 'true', 'Head of state elected by parliament (for life for the first holders, five-year terms from 2007); prime minister responsible to the Fono', '国家元首由议会选举（首任者终身，2007年起五年一任）；总理向议会负责', '', W)
att(WSM, 'capital', 'place.apia', 'seat', 1962, '', 'true', '', '', '', W)
att(WSM, 'religion', 'rel.christianity', 'official', 2017, '', 'false', 'The constitutional amendment of 2017 declared Samoa a Christian nation', '2017年宪法修正案宣布萨摩亚为基督教国家', '', W)
att(WSM, 'religion', 'rel.christianity', 'predominant', 1962, '', 'true', 'About 97% Christian', '约97%为基督徒', 'probable', W)
att(WSM, 'language', 'lang.samoan', 'official', 1962, '', 'true', 'Samoan and English official', '萨摩亚语与英语为官方语言', '', W)
att(WSM, 'language', 'lang.english', 'official', 1962, '', 'false', '', '', '', W)
# Niue
att(NIU, 'government_type', CON, '', 1974, '', 'true', 'A monarchy in free association with New Zealand: the King in right of New Zealand, represented by the Governor-General of New Zealand, and a premier (prime minister) chosen by the Niue Assembly', '与新西兰自由联系之君主国：新西兰王国之国王由新西兰总督代表，另设由纽埃议会选出之总理', '', W)
att(NIU, 'capital', 'place.alofi', 'seat', 1974, '', 'true', '', '', '', W)
att(NIU, 'religion', 'rel.christianity', 'predominant', 1974, '', 'true', 'Mostly the Ekalesia Niue (Congregational), with Latter-day Saints and Catholics', '多属纽埃教会（公理宗），另有后期圣徒与天主教徒', 'probable', W)
att(NIU, 'language', 'lang.niuean', 'official', 1974, '', 'true', 'Niuean and English', '纽埃语与英语', '', W)
att(NIU, 'language', 'lang.english', 'official', 1974, '', 'false', '', '', '', W)
d.delete_term('ethnic_groups', 'eth.niuean', reason='unused once the legacy Niue ruling row went: Niue\'s monarch is the King in right of New Zealand, and no group holds power by law (§7.2)', source=W)
# Maui, Oʻahu, Kauaʻi
for pid, seats in [(MAUI, [(1500, 1783, 'place.wailuku', 'true', 'Royal centres at Wailuku and Lāhainā; Wailuku taken as the main seat', '王室中心在怀卢库与拉海纳；以怀卢库为主要驻地'),
                           (1783, 1795, 'place.waikiki', 'false', 'Kahekili II ruled from Oʻahu after 1783', '1783年后卡赫基利二世自瓦胡统治')]),
                   (OAHU, [(1490, 1783, 'place.waikiki', 'true', 'Waikīkī the main royal centre; Kūaliʻi resided at Kailua', '威基基为主要王室中心；库阿利伊居凯卢阿')]),
                   (KAUAI, [(KAUAI_START, 1794, 'place.wailua', 'true', 'The royal and sacred centre at the mouth of the Wailua', '怀卢阿河口之王室与圣地中心'),
                            (1794, 1810, 'place.waimea_kauai', 'false', 'Kaumualiʻi at Waimea', '考穆阿利伊居怀梅阿')])]:
    s0, e0, p0 = span_of(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', 'Rule of the aliʻi nui through district chiefs, priests and the kapu system', '阿利伊努伊经各区酋长、祭司与卡普制度统治', 'probable', 'enwiki;kirch2010', p0)
    for s, e, pl, prim, nen, nzh in seats:
        att(pid, 'capital', pl, 'seat', s, e, prim, nen, nzh, 'probable', W, p0 if s == s0 else '')
    att(pid, 'religion', 'rel.hawaiian_kapu', 'official', s0, e0, 'true', '', '', '', W, p0)
    att(pid, 'language', 'lang.hawaiian', 'official', s0, e0, 'true', 'Oral government', '口头施政', '', W, p0)
    att(pid, 'ethnic_group', 'eth.kanaka_maoli', 'ruling', s0, e0, 'true', '', '', '', W, p0)
# Kingdom of Samoa
att(SAMOA, 'government_type', ELE, '', 1873, 1889, 'true', 'Kings chosen by the district councils and the Taʻimua and Faipule, with a constitution and premier in 1875–1876', '国王由各区会议与塔伊穆阿及法伊普莱推选，1875—1876年设宪法与总理', 'probable', 'enwiki;worldstatesmen_samoa')
att(SAMOA, 'capital', 'place.mulinuu', 'seat', 1873, 1889, 'true', 'Mulinuʻu near Apia; Tamasese\'s government at Leulumoega (1881) and the kings\' camps in the civil war', '阿皮亚附近之穆利努乌；塔马塞塞之政府在莱乌卢莫埃加（1881年），内战中诸王各有营地', 'probable', W)
att(SAMOA, 'religion', 'rel.protestantism', 'majority', 1873, 1889, 'true', 'The London Missionary Society (Congregational) and the Methodists held most Samoans; Catholics a minority', '伦敦传道会（公理宗）与循道会拥有多数萨摩亚人；天主教徒为少数', 'probable', W)
att(SAMOA, 'language', 'lang.samoan', 'official', 1873, 1889, 'true', '', '', '', W)
att(SAMOA, 'ethnic_group', 'eth.samoan', 'ruling', 1873, 1889, 'true', '', '', '', W)
# Kingdom of Uvea
s0, e0, p0 = span_of(UVEA)
att(UVEA, 'government_type', ELE, '', s0, 1887, 'true', 'The Lavelua chosen by the chiefly families from the royal lines', '拉韦卢阿由诸酋长家族自王系中推选', 'probable', W, p0)
att(UVEA, 'capital', 'place.mata_utu', 'seat', s0, 1887, 'true', 'The royal residence at Mata Utu (the palace of the 19th century)', '马塔乌图之王居（19世纪之王宫）', 'probable', W, p0)
att(UVEA, 'religion', 'rel.catholicism', 'official', 1842, 1887, 'true', 'From the conversion of the king and island (1842): the mission\'s laws and Bishop Bataillon\'s theocracy', '自国王与全岛改宗（1842年）起：传教团之法律与巴塔永主教之神权', '', 'enwiki;marist_wallis')
att(UVEA, 'language', 'lang.wallisian', 'official', s0, 1887, 'true', '', '', '', W, p0)
att(UVEA, 'ethnic_group', 'eth.wallisian', 'ruling', s0, 1887, 'true', '', '', '', W, p0)
if MANUA:
    att(MANUA, 'government_type', ELE, '', 1891, 1904, 'true', 'The Tui Manuʻa chosen by the Faletolu assembly from the royal clans', '图伊马努阿由法莱托卢会议自诸王族中推选', 'probable', W)
    att(MANUA, 'capital', 'place.tau_manua', 'seat', 1891, 1904, 'true', '', '', 'probable', W)
    att(MANUA, 'religion', 'rel.protestantism', 'majority', 1891, 1904, 'true', 'Congregational (LMS)', '公理宗（伦敦传道会）', 'probable', W)
    att(MANUA, 'language', 'lang.samoan', 'official', 1891, 1904, 'true', '', '', '', W)
    att(MANUA, 'ethnic_group', 'eth.samoan', 'ruling', 1891, 1904, 'true', '', '', '', W)

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
d.add_source('hawaii_census', 'Censuses of the Hawaiian Kingdom (1831–32 missionary count, 1850, 1866, 1872, 1884, 1890) and of the Republic (1896), as tabulated in enwiki "Demographics of Hawaii" from R. C. Schmitt, Demographic Statistics of Hawaii 1778–1965 (1968)', 'https://en.wikipedia.org/wiki/Demographics_of_Hawaii', DATE,
             'Figures used: 130,313 (1831–32), 84,165 (1850), 62,959 (1866), 56,897 (1872), 80,578 (1884), 89,990 (1890), 109,020 (1896); contact-era estimates range from about 250,000 (Schmitt) to 800,000 (Stannard). Schmitt\'s book itself was not read')
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh, ay=''):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen.strip(), note_zh=nzh.strip(), source=W)
A_HI = ('Area: Hawaiʻi Island 10.43 thousand km² (enwiki). ', '面积：夏威夷岛10.43千平方公里（英文维基）。')
A_ALL = ('Area: the eight main Hawaiian islands, 16.6 thousand km² of land (enwiki); Kauaʻi and Niʻihau count from 1810 (a vassal that fails I5 V3, §7b D2). ', '面积：夏威夷八大岛陆地16.6千平方公里（英文维基）；考爱与尼伊豪自1810年计入（不合I5 V3之藩属，§7b D2）。')
A_TON = ('Area: Tonga, 0.75 thousand km² (enwiki). ', '面积：汤加0.75千平方公里（英文维基）。')
EST = ('estimate', 'probable')
TABLE = {
 HAW: {1490: (10.43, 'enwiki', 0.08, 1700, 'estimate', W, 'disputed', A_HI, 'Population: about 80,000, an order-of-magnitude estimate for the island before contact (Kirch\'s population curves; no figure read). ', '人口：约8万，接触前该岛之数量级估计（柯克之人口曲线；未读得具体数字）。'),
       1725: (10.43, 'enwiki', 0.09, 1750, 'estimate', W, 'disputed', A_HI, 'Population: about 90,000 (estimate). ', '人口：约9万（估计）。'),
       1754: (10.9, 'enwiki', 0.1, 1778, 'estimate', W, 'disputed', ('Area: Hawaiʻi Island 10.43 and Hāna district of Maui, about 0.45 thousand km², held by Kalaniʻōpuʻu (enwiki; Hāna area estimated). ', '面积：夏威夷岛10.43与卡拉尼奥普乌所据茂宜之哈纳区约0.45千平方公里（英文维基；哈纳面积为估计）。'), 'Population: about 100,000 at Cook\'s visit (estimate; King\'s 1779 estimate for the island was higher). ', '人口：库克来访时约10万（估计；金1779年对该岛之估计更高）。'),
       1782: (10.43, 'enwiki', 0.095, 1782, 'estimate', W, 'disputed', ('Area: Hawaiʻi Island, won by 1791 (10.43 thousand km²); Maui held briefly in 1790 not counted. ', '面积：至1791年赢得之夏威夷岛（10.43千平方公里）；1790年短暂据有之茂宜不计。'), 'Population: about 95,000 (estimate). ', '人口：约9.5万（估计）。'),
       1795: (16.6, 'enwiki', 0.25, 1795, 'estimate', 'hawaii_census', 'disputed', A_ALL, 'Population: about 250,000 for the islands at unification (estimate at the lower end of the contact-era range, 250,000–800,000, after the epidemics of the 1790s–1800s). ', '人口：统一时诸岛约25万（取接触时期25万—80万之低端，计及18世纪90年代至19世纪初之疫病）。'),
       1819: (16.6, 'enwiki', 0.15, 1819, 'estimate', 'hawaii_census', 'probable', A_ALL, 'Population: about 150,000 in 1819 (estimate, from the missionary count of 130,313 in 1831–32). ', '人口：1819年约15万（估计，据1831—32年传教士统计之130,313人推算）。'),
       1840: (16.6, 'enwiki', 0.1, 1840, 'estimate', 'hawaii_census', 'probable', A_ALL, 'Population: about 100,000 in 1840 (estimate between the counts of 1836 and 1850: 108,579 and 84,165). ', '人口：1840年约10万（介于1836与1850年之统计108,579与84,165之间之估计）。'),
       1864: (16.6, 'enwiki', 0.063, 1866, 'census', 'hawaii_census', 'certain', A_ALL, 'Population: 62,959 (census of 1866). ', '人口：62,959（1866年人口普查）。'),
       1873: (16.6, 'enwiki', 0.057, 1873, 'census', 'hawaii_census', 'certain', A_ALL, 'Population: 56,897 (census of December 1872, the nearest count). ', '人口：56,897（1872年12月人口普查，最近之统计）。'),
       1874: (16.6, 'enwiki', 0.081, 1884, 'census', 'hawaii_census', 'certain', A_ALL, 'Population: 80,578 (census of 1884). ', '人口：80,578（1884年人口普查）。'),
       1887: (16.6, 'enwiki', 0.09, 1890, 'census', 'hawaii_census', 'certain', A_ALL, 'Population: 89,990 (census of 1890). ', '人口：89,990（1890年人口普查）。')},
 RHI: {1893: (16.6, 'enwiki', 0.092, 1893, 'derived', 'hawaii_census', 'probable', A_ALL, 'Population: about 92,000 in 1893 (derived between the censuses of 1890 and 1896). ', '人口：1893年约9.2万（介于1890与1896年人口普查之间推算）。'),
       1894: (16.6, 'enwiki', 0.109, 1896, 'census', 'hawaii_census', 'certain', A_ALL, 'Population: 109,020 (census of 1896). ', '人口：109,020（1896年人口普查）。')},
 TTE: {950: (0.85, 'enwiki', 0.03, 1400, 'estimate', W, 'disputed', ('Area: Tonga 0.75 and Uvea 0.1 thousand km² (Uvea under hau installed from Tonga c. 1400–1600: fails I5 V1, counted to the Tuʻi Tonga); the tributary "empire" of tradition not counted (§7b D3). ', '面积：汤加0.75与乌韦阿0.1千平方公里（乌韦阿约1400—1600年由汤加所立之豪统治：不合I5 V1，计入图伊汤加）；传说中之朝贡“帝国”不计（§7b D3）。'), 'Population: about 30,000 (estimate). ', '人口：约3万（估计）。'),
       1470: (0.85, 'enwiki', 0.04, 1777, 'estimate', W, 'disputed', ('Area: Tonga 0.75 and Uvea 0.1 thousand km² to c. 1600. ', '面积：汤加0.75与乌韦阿0.1千平方公里（至约1600年）。'), 'Population: about 40,000 at Cook\'s visits (estimate). ', '人口：库克来访时约4万（估计）。'),
       1799: (0.75, 'enwiki', 0.035, 1799, 'estimate', W, 'disputed', A_TON, 'Population: about 35,000 (estimate; losses in the civil wars). ', '人口：约3.5万（估计；内战之损耗）。')},
 TON19: {1845: (0.75, 'enwiki', 0.019, 1850, 'estimate', W, 'probable', A_TON, 'Population: about 19,000 (estimate from the missionaries\' counts). ', '人口：约1.9万（据传教士统计之估计）。'),
         1875: (0.75, 'enwiki', 0.02, 1891, 'estimate', W, 'probable', A_TON, 'Population: about 20,000 (estimate; the counts of the 1890s give about 19,000–20,000). ', '人口：约2万（估计；19世纪90年代之统计约1.9万—2万）。')},
 TON: {1970: (0.75, 'enwiki', 0.102, 2006, 'census', W, 'probable', A_TON, 'Population: 101,991 (census of 2006). ', '人口：101,991（2006年人口普查）。'),
       2010: (0.75, 'enwiki', 0.103, 2011, 'census', W, 'probable', A_TON, 'Population: 103,252 (census of 2011). ', '人口：103,252（2011年人口普查）。')},
 WSM: {1962: (2.84, 'enwiki', 0.161, 1991, 'census', W, 'probable', ('Area: 2.84 thousand km² (enwiki). ', '面积：2.84千平方公里（英文维基）。'), 'Population: 161,298 (census of 1991). ', '人口：161,298（1991年人口普查）。'),
       1991: (2.84, 'enwiki', 0.206, 2021, 'census', W, 'probable', ('Area: 2.84 thousand km² (enwiki). ', '面积：2.84千平方公里（英文维基）。'), 'Population: 205,557 (census of 2021). ', '人口：205,557（2021年人口普查）。'),
       2021: (2.84, 'enwiki', 0.219, 2025, 'estimate', W, 'probable', ('Area: 2.84 thousand km² (enwiki). ', '面积：2.84千平方公里（英文维基）。'), 'Population: about 219,000 in 2025 (projection of the Samoa Bureau of Statistics as given in enwiki). ', '人口：2025年约21.9万（英文维基所引萨摩亚统计局之推算）。')},
 NIU: {1974: (0.26, 'enwiki', 0.0039, 1974, 'estimate', W, 'probable', ('Area: 0.26 thousand km² (enwiki). ', '面积：0.26千平方公里（英文维基）。'), 'Population: about 3,900 in 1974 (between the censuses of 1971 and 1976: 4,990 and 3,843). ', '人口：1974年约3,900人（介于1971与1976年人口普查4,990与3,843人之间）。'),
       2004: (0.26, 'enwiki', 0.0018, 2004, 'estimate', W, 'probable', ('Area: 0.26 thousand km² (enwiki). ', '面积：0.26千平方公里（英文维基）。'), 'Population: about 1,800 at the cyclone (the censuses give 1,788 in 2001 and 1,719 in 2017). ', '人口：飓风时约1,800人（人口普查：2001年1,788人，2017年1,719人）。')},
 MAUI: {1500: (2.36, 'enwiki', 0.06, 1778, 'estimate', W, 'disputed', ('Area: Maui 1.88, Lānaʻi 0.36 and Kahoʻolawe 0.12 thousand km² (enwiki). ', '面积：茂宜1.88、拉奈0.36与卡霍奥拉韦0.12千平方公里（英文维基）。'), 'Population: about 60,000 before 1783 (estimate). ', '人口：1783年以前约6万（估计）。'),
        1783: (4.58, 'enwiki', 0.12, 1783, 'estimate', W, 'disputed', ('Area: Maui, Lānaʻi, Kahoʻolawe, Molokaʻi (0.67) and Oʻahu (1.55 thousand km²) (enwiki). ', '面积：茂宜、拉奈、卡霍奥拉韦、莫洛凯（0.67）与瓦胡（1.55千平方公里）（英文维基）。'), 'Population: about 120,000 (estimate). ', '人口：约12万（估计）。')},
 OAHU: {1490: (1.55, 'enwiki', 0.04, 1600, 'estimate', W, 'disputed', ('Area: Oʻahu 1.55 thousand km² (enwiki); Molokaʻi, held at times, not counted. ', '面积：瓦胡1.55千平方公里（英文维基）；时而据有之莫洛凯不计。'), 'Population: about 40,000 (estimate). ', '人口：约4万（估计）。'),
        1690: (2.22, 'enwiki', 0.06, 1770, 'estimate', W, 'disputed', ('Area: Oʻahu 1.55 and Molokaʻi 0.67 thousand km² (held under Kūaliʻi and Peleʻioholani). ', '面积：瓦胡1.55与莫洛凯0.67千平方公里（库阿利伊与佩莱伊奥霍拉尼时据有）。'), 'Population: about 60,000 (estimate). ', '人口：约6万（估计）。')},
 KAUAI: {KAUAI_START: (1.61, 'enwiki', 0.025, 1600, 'estimate', W, 'disputed', ('Area: Kauaʻi 1.43 and Niʻihau 0.18 thousand km² (enwiki). ', '面积：考爱1.43与尼伊豪0.18千平方公里（英文维基）。'), 'Population: about 25,000 (estimate). ', '人口：约2.5万（估计）。'),
         1650: (1.61, 'enwiki', 0.027, 1660, 'estimate', W, 'disputed', ('Area: Kauaʻi and Niʻihau, 1.61 thousand km². ', '面积：考爱与尼伊豪1.61千平方公里。'), 'Population: about 27,000 (estimate). ', '人口：约2.7万（估计）。'),
         1670: (1.61, 'enwiki', 0.03, 1700, 'estimate', W, 'disputed', ('Area: Kauaʻi and Niʻihau, 1.61 thousand km² (Oʻahu under the same kings counts to the Kingdom of Oʻahu). ', '面积：考爱与尼伊豪1.61千平方公里（同王统治之瓦胡计入瓦胡王国）。'), 'Population: about 30,000 (estimate). ', '人口：约3万（估计）。'),
         1770: (1.61, 'enwiki', 0.033, 1778, 'estimate', W, 'disputed', ('Area: Kauaʻi and Niʻihau, 1.61 thousand km². ', '面积：考爱与尼伊豪1.61千平方公里。'), 'Population: about 33,000 at Cook\'s visit (estimate). ', '人口：库克来访时约3.3万（估计）。')},
 SAMOA: {1873: (2.97, 'derived', 0.035, 1874, 'estimate', 'enwiki;ajhr_1874_samoa', 'probable', ('Area: Upolu, Savaiʻi, Manono, Apolima and Tutuila with Aunuʻu, about 2.97 thousand km² (derived from the island areas in enwiki; Manuʻa excluded). ', '面积：乌波卢、萨瓦伊、马诺诺、阿波利马及图图伊拉与奥努乌，约2.97千平方公里（据英文维基诸岛面积推算；马努阿除外）。'), 'Population: about 35,000 (estimate; the counts of the 1870s give 34,000–35,000). ', '人口：约3.5万（估计；19世纪70年代之统计为3.4万—3.5万）。')},
 UVEA: {UVEA_START: (0.096, 'enwiki', 0.004, 1830, 'estimate', W, 'disputed', ('Area: Wallis Island and its islets, 0.096 thousand km² (enwiki). ', '面积：瓦利斯岛及其小岛0.096千平方公里（英文维基）。'), 'Population: about 4,000 (estimate). ', '人口：约4,000人（估计）。'),
        1842: (0.096, 'enwiki', 0.0045, 1880, 'estimate', W, 'probable', ('Area: Wallis Island and its islets, 0.096 thousand km² (enwiki). ', '面积：瓦利斯岛及其小岛0.096千平方公里（英文维基）。'), 'Population: about 4,500 (estimate from the mission\'s counts). ', '人口：约4,500人（据传教团统计之估计）。')}}
if MANUA:
    TABLE[MANUA] = {1891: (0.056, 'enwiki', 0.002, 1900, 'estimate', W, 'probable', ('Area: the Manuʻa group, 0.056 thousand km² (enwiki). ', '面积：马努阿群岛0.056千平方公里（英文维基）。'), 'Population: about 2,000 (estimate). ', '人口：约2,000人（估计）。')}
for pid in B1:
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
    if not any(p in B1 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
# Tonga
EVS.append(ev('Creation of the Tuʻi Haʻatakalaua', '图伊哈阿塔卡劳阿之设立', 'evt.reform', 1470, 1470, [(TTE, 'party', 'phase')],
              'After the assassination of Takalaua, Kauʻulufonua I gave the temporal power to his brother Moʻungāmotuʻa as Tuʻi Haʻatakalaua, and the Tuʻi Tonga became a sacred king (a descriptive name; no enwiki article).',
              '塔卡劳阿遇刺后，考乌卢福努阿一世将世俗权力授其弟莫翁加莫图阿，称图伊哈阿塔卡劳阿，图伊汤加遂成神圣君主（描述性名称；无英文维基条目）。',
              src='enwiki;britannica_tonga', start_precision='circa', certainty='probable'))
EVS.append(ev('Assassination of Tukuʻaho', '图库阿霍遇刺', 'evt.assassination', 1799, 1799, [(TTE, 'party', 'phase')],
              'The Tuʻi Kanokupolu Tukuʻaho was killed by Tupouniua and Finau ʻUlukālala with the consent of Mulikihaʻamea, which began half a century of civil war (a descriptive name; no enwiki article).',
              '图伊卡诺库波卢图库阿霍为图普尼乌阿与菲瑙·乌卢卡拉拉在穆利基哈阿梅阿默许下所杀，由此开启半个世纪之内战（描述性名称；无英文维基条目）。', src='enwiki;britannica_tonga'))
EVS.append(ev('Battle of Velata', '韦拉塔之战', 'evt.battle', 1826, 1826, [(TTE, 'party', '')],
              'Tāufaʻāhau of Haʻapai defeated Laufilitonga at Velata on Lifuka, ending the Tuʻi Tonga\'s bid for power.', '哈阿派之陶法阿豪于利富卡之韦拉塔击败劳菲利汤加，图伊汤加争权之图遂告终。'))
EVS.append(ev('Constitution of Tonga', '汤加宪法', 'evt.constitution', 1875, 1875, [(TON19, 'party', 'phase')],
              'George Tupou I granted the constitution of 4 November 1875, which made Tonga a constitutional monarchy and remains in force with amendments.', '乔治·图普一世于1875年11月4日颁布宪法，使汤加成为君主立宪国，经修订沿用至今。', src='enwiki;britannica_tonga'))
EVS.append(ev('Treaty of Friendship between Tonga and Britain (1900)', '汤英友好条约（1900年）', 'evt.treaty', 1900, 1900, [(TON19, 'party', 'end'), (UK, 'party', '')],
              'By the treaty of 18 May 1900 Tonga became a British protected state, Britain conducting its foreign relations (a descriptive name; no enwiki article).', '依1900年5月18日之条约，汤加成为英国保护国，由英国处理其对外关系（描述性名称；无英文维基条目）。', src='enwiki;britannica_tonga'))
EVS.append(ev('2006 Nukuʻalofa riots', '2006年努库阿洛法骚乱', 'evt.revolt', 2006, 2006, [(TON, 'party', '')],
              'Riots in the capital after the parliament adjourned without voting on democratic reform destroyed much of the business district.', '议会未就民主改革表决即休会，首都发生骚乱，商业区大半被毁。'))
EVS.append(ev('2010 Tongan general election', '2010年汤加大选', 'evt.election', 2010, 2010, [(TON, 'party', 'phase')],
              'The first election under the reforms of 2010, in which 17 of 26 seats were elected by the people and the assembly chose the Prime Minister.', '2010年改革后之首次选举，26席中17席由民选，议会选举首相。'))
EVS.append(ev('2022 Hunga Tonga–Hunga Haʻapai eruption and tsunami', '2022年洪加汤加-洪加哈阿派火山爆发及海啸', 'evt.natural_disaster', 2022, 2022, [(TON, 'affected', '')],
              'A submarine eruption and tsunami cut Tonga\'s communications and damaged the western islands and Nukuʻalofa.', '海底火山爆发与海啸切断汤加之通讯，西部岛屿与努库阿洛法受损。'))
# Hawaiʻi
EVS.append(ev('Battle of Mokuʻōhai', '莫库奥海之战', 'evt.battle', 1782, 1782, [(HAW, 'party', 'phase')],
              'Kamehameha defeated and killed Kīwalaʻō, Kalaniʻōpuʻu\'s heir, beginning the civil war for Hawaiʻi Island.', '卡美哈梅哈击败并杀死卡拉尼奥普乌之继承人基瓦拉奥，夏威夷岛内战由此开始。'))
EVS.append(ev('Conquest of Oʻahu by Kahekili II', '卡赫基利二世征服瓦胡', 'evt.invasion', 1783, 1783, [(MAUI, 'party', 'phase'), (OAHU, 'party', 'end')],
              'Kahekili II of Maui invaded Oʻahu, defeated and later killed its king Kahahana, and ruled the island from Waikīkī (a descriptive name; enwiki "Kahekili II").', '茂宜之卡赫基利二世入侵瓦胡，击败并后杀其王卡哈哈纳，自威基基统治该岛（描述性名称；英文维基“卡赫基利二世”）。',
              src='enwiki;ebsco_hawaii_wars'))
EVS.append(ev('Battle of Kepaniwai', '凯帕尼怀之战', 'evt.battle', 1790, 1790, [(HAW, 'party', ''), (MAUI, 'party', '')],
              'Kamehameha\'s army, with cannon and foreign gunners, defeated Kalanikūpule\'s forces in the ʻĪao Valley on Maui; Maui was soon lost again.', '卡美哈梅哈之军携火炮与外籍炮手，于茂宜之伊奥谷击败卡拉尼库普莱之军；茂宜旋即复失。', src='enwiki;ebsco_hawaii_wars'))
EVS.append(ev('Battle of Nuʻuanu', '努乌阿努之战', 'evt.battle', 1795, 1795, [(HAW, 'party', 'phase'), (MAUI, 'party', 'end')],
              'Kamehameha I defeated Kalanikūpule on Oʻahu, completing the conquest of Maui, Molokaʻi and Oʻahu.', '卡美哈梅哈一世于瓦胡击败卡拉尼库普莱，完成对茂宜、莫洛凯与瓦胡之征服。', src='enwiki;ebsco_hawaii_wars'))
EVS.append(ev('ʻAi Noa', '共食运动', 'evt.religious', 1819, 1819, [(HAW, 'party', 'phase')],
              'Kamehameha II, at the urging of Kaʻahumanu and Keōpūolani, ate with women in public, abolishing the kapu system and the state temples.', '卡美哈梅哈二世在卡阿胡马努与凯奥普奥拉尼促使下公开与妇女同食，废除卡普制度与国家神庙。'))
EVS.append(ev('1840 Constitution of the Hawaiian Kingdom', '1840年夏威夷王国宪法', 'evt.constitution', 1840, 1840, [(HAW, 'party', 'phase')],
              'Kamehameha III granted the first constitution, with a legislature of nobles and elected representatives and a supreme court.', '卡美哈梅哈三世颁布首部宪法，设由贵族与民选代表组成之立法机构及最高法院。'))
EVS.append(ev('Paulet affair', '保莱特事件', 'evt.invasion', 1843, 1843, [(HAW, 'affected', ''), (UK, 'party', '')],
              'Captain George Paulet occupied the kingdom for five months until Admiral Thomas restored Kamehameha III; Britain and France then recognised its independence.', '乔治·保莱特舰长占领王国五个月，至托马斯少将复卡美哈梅哈三世之位；英法遂承认其独立。'))
EVS.append(ev('Great Māhele', '大分地', 'evt.reform', 1848, 1848, [(HAW, 'party', '')],
              'The division of lands between the king, the chiefs and the government, which introduced private land ownership.', '国王、诸酋长与政府之间分割土地，由此引入土地私有。'))
EVS.append(ev('1864 Constitution of the Hawaiian Kingdom', '1864年夏威夷王国宪法', 'evt.constitution', 1864, 1864, [(HAW, 'party', 'phase')],
              'Kamehameha V proclaimed a constitution that strengthened the crown, introduced property qualifications for voting and abolished the office of kuhina nui.', '卡美哈梅哈五世颁布宪法，加强王权，设选民财产资格，废库希纳·努伊之职。'))
EVS.append(ev('Reciprocity Treaty of 1875', '1875年互惠条约', 'evt.treaty', 1875, 1875, [(HAW, 'party', ''), (USA, 'party', '')],
              'Free entry of Hawaiian sugar into the United States, which brought the sugar boom; renewed in 1887 with the lease of Pearl Harbor.', '夏威夷蔗糖免税输入美国，带来蔗糖繁荣；1887年续约并租让珍珠港。'))
EVS.append(ev('1887 Constitution of the Hawaiian Kingdom', '1887年夏威夷王国宪法', 'evt.constitution', 1887, 1887, [(HAW, 'party', 'phase')],
              'The Hawaiian League and the Honolulu Rifles forced Kalākaua to accept the "Bayonet Constitution", which stripped the crown of power and most Native Hawaiians and Asians of the vote.', '夏威夷联盟与火奴鲁鲁步枪队迫卡拉卡瓦接受“刺刀宪法”，剥夺王权并使多数原住民与亚裔失去选举权。'))
EVS.append(ev('Wilcox rebellion of 1889', '1889年威尔科克斯起事', 'evt.revolt', 1889, 1889, [(HAW, 'party', '')],
              'Robert Wilcox\'s attempt to restore royal power and the old constitution was defeated by the government.', '罗伯特·威尔科克斯恢复王权与旧宪法之企图为政府所败。'))
EVS.append(ev('Overthrow of the Hawaiian Kingdom', '推翻夏威夷王国', 'evt.coup', 1893, 1893, [(HAW, 'affected', 'end'), (RHI, 'party', 'start'), (USA, 'party', '')],
              'The Committee of Safety, supported by US marines, deposed Queen Liliʻuokalani on 17 January 1893 and proclaimed a provisional government.', '治安委员会在美国海军陆战队支持下，于1893年1月17日废黜女王利留卡拉尼并宣布成立临时政府。'))
EVS.append(ev('Newlands Resolution', '纽兰兹决议', 'evt.annexation', 1898, 1898, [(RHI, 'affected', 'end'), (USA, 'party', '')],
              'The joint resolution of Congress (7 July 1898) annexed the Republic of Hawaii; sovereignty was transferred on 12 August 1898.', '国会联合决议（1898年7月7日）兼并夏威夷共和国；8月12日移交主权。'))
# Samoa
EVS.append(ev('Samoan Civil War', '萨摩亚内战', 'evt.civil_war', 1886, 1894, [(SAMOA, 'party', '')],
              'The war between the supporters of Malietoa Laupepa, Tupua Tamasese and Mataʻafa Iosefo for the kingship, with German, British and American intervention.', '马列托阿·劳佩帕、图普阿·塔马塞塞与马塔阿法·约瑟福之支持者争夺王位之战，德、英、美介入其间。'))
EVS.append(ev('Samoan crisis', '萨摩亚危机', 'evt.war', 1887, 1889, [(SAMOA, 'affected', ''), (USA, 'party', ''), (UK, 'party', ''), (GER, 'party', '')],
              'The standoff of the American, British and German warships at Apia over control of Samoa during the civil war.', '内战期间美、英、德军舰为控制萨摩亚而于阿皮亚对峙。'))
EVS.append(ev('1889 Apia cyclone', '1889年阿皮亚飓风', 'evt.natural_disaster', 1889, 1889, [(SAMOA, 'affected', '')],
              'The cyclone of 15–16 March 1889 wrecked six American and German warships in Apia harbour and ended the naval standoff.', '1889年3月15—16日之飓风摧毁阿皮亚港内六艘美德军舰，海上对峙遂止。'))
EVS.append(ev('Treaty of Berlin (1889)', '柏林条约（1889年）', 'evt.treaty', 1889, 1889, [(SAMOA, 'affected', 'end'), (USA, 'party', ''), (UK, 'party', ''), (GER, 'party', '')],
              'The General Act of Berlin (14 June 1889) declared Samoa neutral and set up a Chief Justice and an Apia municipality under officials named by the three powers (R2 a).', '《柏林总议定书》（1889年6月14日）宣布萨摩亚中立，设立由三国所任官员主持之首席法官与阿皮亚市政（R2 a）。', src='enwiki;statesman_1890;nie_samoa'))
EVS.append(ev('1991 Western Samoan general election', '1991年西萨摩亚大选', 'evt.election', 1991, 1991, [(WSM, 'party', 'phase')],
              'The first election by universal suffrage, after the referendum of 1990; candidates still had to hold matai titles.', '经1990年公投后之首次普选；候选人仍须持马塔伊称号。'))
EVS.append(ev('2009 Samoa earthquake and tsunami', '2009年萨摩亚地震及海啸', 'evt.natural_disaster', 2009, 2009, [(WSM, 'affected', '')],
              'The tsunami of 29 September 2009 killed about 150 people in Samoa, mostly on the south coast of Upolu.', '2009年9月29日之海啸在萨摩亚造成约150人死亡，多在乌波卢南岸。'))
EVS.append(ev('2021 Samoan constitutional crisis', '2021年萨摩亚宪政危机', 'evt.election', 2021, 2021, [(WSM, 'party', 'phase')],
              'After the election of April 2021 the outgoing HRPP government refused to cede power; the courts confirmed Fiamē Naomi Mataʻafa as prime minister in July 2021.', '2021年4月选举后，即将卸任之人权保护党政府拒不交权；法院于2021年7月确认菲亚梅·娜奥米·马塔阿法为总理。'))
# Niue
EVS.append(ev('Cyclone Heta', '赫塔飓风', 'evt.natural_disaster', 2004, 2004, [(NIU, 'affected', 'phase'), (TON, 'affected', ''), (WSM, 'affected', '')],
              'The cyclone of January 2004 destroyed much of Alofi, including the hospital and the museum, and accelerated emigration from Niue.', '2004年1月之飓风毁坏阿洛菲大半，包括医院与博物馆，加速纽埃人口外流。'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 9. exclusions (§2a; S147 tested groups and records)
d.add_exclusion(name_en='Molokaʻi', name_zh='莫洛凯', start=1500, end=1790, start_precision='century', region_id=POL, outcome='i1', related_polity_id=OAHU, source='enwiki',
                reason_en='The traditional history of Molokaʻi is fragmentary and its aliʻi are undated; for most of the known period the island was held by the kings of Oʻahu or Maui (Kapiʻiohoʻokalani, Peleʻioholani, Kahekili II). No paramount independent for about 25 years under a dated ruler (R1 a) (S148)',
                reason_zh='莫洛凯之传统史事零散，其阿利伊皆无年代；已知时期之大部分该岛为瓦胡或茂宜诸王所据（卡皮伊奥霍奥卡拉尼、佩莱伊奥霍拉尼、卡赫基利二世）。无一位有年代之最高统治者独立约25年（R1 a）（S148）')
d.add_exclusion(name_en='Sigave and Alo (Futuna)', name_zh='锡加韦与阿洛（富图纳）', start=1700, end=1888, start_precision='century', region_id=POL, outcome='i1', related_polity_id=UVEA, source='enwiki;marist_wallis',
                reason_en='Two chiefdoms dividing Futuna (Sigave, the western 53 km²; Alo, the eastern 30 km² with Alofi), with kings chosen by the chiefly families: each a chiefdom of one district, which R1 a excludes; Alo\'s occupation of Sigave (1839–1841) lasted two years. French protectorate 16 February 1888 (S148)',
                reason_zh='分治富图纳之两酋邦（锡加韦，西部53平方公里；阿洛，东部30平方公里及阿洛菲岛），国王由诸酋长家族推选：各为一区之酋邦，R1 a所排除；阿洛占领锡加韦（1839—1841年）仅两年。1888年2月16日为法国保护国（S148）')
d.add_exclusion(name_en='Niue (patu-iki)', name_zh='纽埃（帕图伊基）', start=1700, end=1900, start_precision='circa', region_id=POL, outcome='i1', related_polity_id=NIU, source='enwiki',
                reason_en='An elective "chief of chiefs" chosen from the heads of influential families from about 1700 (Puni-mata) to Togia-Pulu-toaki, who ceded Niue to Britain (1900); reported as "purely nominal, with no real power": a nominal paramountcy (R1 a) (S148)',
                reason_zh='约1700年（普尼马塔）至1900年将纽埃割让英国之托吉亚-普卢-托阿基，由有势力家族首领中推选之“酋长之酋长”；据载“纯属名义，并无实权”：有名无实之最高首领（R1 a）（S148）')
if A2:
    d.add_exclusion(name_en='Tui Manuʻa', name_zh='图伊马努阿', start=1250, end=1904, start_precision='century', region_id=POL, outcome='i1', related_polity_id=WSM, source='enwiki;ajhr_1874_samoa',
                    reason_en='The paramount title of the Manuʻa group, senior in Samoan tradition (the "Tui Manuʻa empire" is legend); an official report of 1874 found that the Tui Manuʻa, like the Tui Aʻana and Tui Atua, had "no more authority than the Alii, or chiefs of towns", the villages being governed by their councils, and no holder is dated before Matelita (1891). A nominal paramountcy (R1 a, S148 D2 a); Manuʻa was ceded to the United States in 1904 (administration: American Samoa) (S148)',
                    reason_zh='马努阿群岛之最高称号，在萨摩亚传统中居尊（“图伊马努阿帝国”属传说）；1874年之官方报告称图伊马努阿与图伊阿阿纳、图伊阿图阿一样“并不比阿利伊即村落酋长更有权威”，各村由其会议治理，且马特利塔（1891年）以前之称号持有者皆无年代。有名无实之最高首领（R1 a，S148 D2 a）；马努阿于1904年割让美国（管辖区：美属萨摩亚）（S148）')

# ------------------------------------------------------------------ 10. flags (§7c, strict; rows in notes/review/S3-G03-flag-check.csv)
F = lambda pid, s, e, f, en, zh, nen, nzh, ev_='official', cert='probable': d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source='enwiki', name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)
F(HAW, 1845, 1893, 'Flag of Hawaii.svg', 'Flag of the Hawaiian Kingdom', '夏威夷王国国旗', 'Eight stripes with the Union Jack in the canton, in use since 1845 (enwiki "Flag of Hawaii"); the earlier versions from Kamehameha I\'s reign are not recorded (no dated description read).', '八条横纹，左上角为英国国旗，1845年起使用（英文维基“夏威夷旗”）；卡美哈梅哈一世时期之早期式样不记（未读得有年代之描述）。')
F(RHI, 1893, 1898, 'Flag of Hawaii.svg', 'Flag of the Republic of Hawaii', '夏威夷共和国国旗', 'The kingdom\'s flag, kept after the overthrow (enwiki "Flag of Hawaii").', '王国之旗，推翻后沿用（英文维基“夏威夷旗”）。')
F(TON19, 1875, 1900, 'Flag of Tonga.svg', 'Flag of Tonga', '汤加国旗', 'Red with a red cross on a white canton, enshrined in the constitution of 1875 (enwiki "Flag of Tonga").', '红底，白色左上角饰红十字，载入1875年宪法（英文维基“汤加国旗”）。')
F(TON, 1970, '', 'Flag of Tonga.svg', 'Flag of Tonga', '汤加国旗', 'The constitutional flag of 1875, which the constitution says may never be changed.', '1875年之宪法国旗，宪法规定永不更改。')
F(WSM, 1962, '', 'Flag of Samoa.svg', 'Flag of Samoa', '萨摩亚国旗', 'Red with a blue canton bearing the Southern Cross; designed in 1948, the fifth star added on 24 February 1949 (enwiki "Flag of Samoa").', '红底，蓝色左上角饰南十字星；1948年设计，1949年2月24日增第五颗星（英文维基“萨摩亚国旗”）。')
F(NIU, 1975, '', 'Flag of Niue.svg', 'Flag of Niue', '纽埃旗', 'Yellow with a defaced Union Jack, adopted on 15 October 1975 (enwiki "Flag of Niue").', '黄底，左上角为饰星之英国国旗，1975年10月15日采用（英文维基“纽埃旗”）。')
F(SAMOA, 1873, 1887, 'Flag of the Kingdom of Samoa (1873–1886, 1889–1900).svg', 'Flag of the Kingdom of Samoa', '萨摩亚王国国旗', 'Red with a white cross and a white star in the canton, introduced by Malietoa Laupepa in 1873 (enwiki "Flag of Samoa"; WorldStatesmen).', '红底白十字，左上角饰白星，1873年马列托阿·劳佩帕所定（英文维基“萨摩亚国旗”；WorldStatesmen）。', 'attested')
F(SAMOA, 1887, 1889, 'Flag of the Kingdom of Samoa (1886–1889).svg', 'Flag of the Tamasese government', '塔马塞塞政府之旗', 'Laupepa\'s flag with a black cross, adopted by Tupua Tamasese Titimaea as his standard (enwiki "Flag of Samoa").', '劳佩帕之旗改为黑十字，图普阿·塔马塞塞·蒂蒂马埃阿用作其旗（英文维基“萨摩亚国旗”）。', 'attested')

# ------------------------------------------------------------------ 11. administrations (W10, standards v1.46 §7b D13): non-polity territories over the batch's land
def ADM(en, zh, typ, s, e, admins, codes, src, nen, nzh, native='', cert='certain', wd=''):
    kw = dict(present_day_codes=codes, certainty=cert, note_en=nen, note_zh=nzh)
    if native:
        kw['native_polity_id'] = native
    if wd:
        kw['wikidata'] = wd
    return d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=admins, source=src, **kw)
ADMIN = []
ADMIN.append(ADM('British protected state of Tonga', '英国保护下之汤加', 'protectorate', 1900, 1970, [UK], 'TON', 'enwiki;britannica_tonga',
    'From the Treaty of Friendship (18 May 1900) to 4 June 1970: Britain conducted Tonga\'s foreign relations and, under the agreement of 1905, the government took the British Agent\'s advice (binding to 1958); the Tupou monarchy continued under it (P01435 to P01230).', '自《友好条约》（1900年5月18日）至1970年6月4日：英国处理汤加对外关系，依1905年协定政府须接受英国代表之意见（至1958年具约束力）；图普君主制在其下延续（P01435至P01230）。',
    native=TON19, cert='probable'))
ADMIN.append(ADM('Samoa under the General Act of Berlin', '《柏林总议定书》下之萨摩亚', 'condominium', 1889, 1900, [GER, UK, USA], 'WSM;USA', 'enwiki;statesman_1890;nie_samoa',
    'From the General Act of Berlin (14 June 1889) to the Tripartite Convention (in force 16 February 1900): a Chief Justice and a President of the Apia municipality named by Germany, Britain and the United States held the decision over the kingship and the revenue (R2 a); the Samoan kings reigned nominally. Germany, the largest commercial power, is listed first.', '自《柏林总议定书》（1889年6月14日）至《三方公约》（1900年2月16日生效）：德、英、美所任之首席法官与阿皮亚市政主席掌王位之裁决与岁入（R2 a）；萨摩亚诸王名义在位。德国为最大商业势力，列于首位。',
    native=SAMOA, cert='probable'))
ADMIN.append(ADM('German Samoa', '德属萨摩亚', 'colony', 1900, 1914, [GER], 'WSM', 'enwiki',
    'Upolu, Savaiʻi and the western islands, a German protectorate (Schutzgebiet) from 1 March 1900 until the New Zealand occupation (29 August 1914).', '乌波卢、萨瓦伊与西部诸岛，1900年3月1日起为德国保护领（Schutzgebiet），至新西兰占领（1914年8月29日）止。'))
ADMIN.append(ADM('Samoa under New Zealand military occupation', '新西兰军事占领下之萨摩亚', 'military_occupation', 1914, 1920, [UK], 'WSM', 'enwiki',
    'Occupied by a New Zealand expeditionary force on 29 August 1914 until the civil administration of the mandate (1920); New Zealand, a dominion before the Statute of Westminster took effect for it (1947), is counted with the United Kingdom (§7b D2).', '1914年8月29日为新西兰远征军占领，至委任统治之民政（1920年）止；新西兰在《威斯敏斯特法令》对其生效（1947年）以前为自治领，计入英国（§7b D2）。'))
ADMIN.append(ADM('Territory of Western Samoa (League of Nations mandate)', '西萨摩亚领地（国际联盟委任统治地）', 'mandate', 1920, 1946, [UK], 'WSM', 'enwiki',
    'A C-class mandate administered by New Zealand (counted with the United Kingdom before 1947, §7b D2); the Mau movement of non-violent resistance (1920s–1930s).', 'C类委任统治地，由新西兰管理（1947年以前计入英国，§7b D2）；“马乌”非暴力抵抗运动（20世纪20—30年代）。'))
ADMIN.append(ADM('Trust Territory of Western Samoa', '西萨摩亚托管领土', 'trust_territory', 1946, 1962, [NZL], 'WSM', 'enwiki',
    'A United Nations trust territory under New Zealand from the trusteeship agreement (13 December 1946) to independence (1 January 1962); internal self-government from 1959.', '自托管协定（1946年12月13日）至独立（1962年1月1日）由新西兰管理之联合国托管领土；1959年起内部自治。'))
ADMIN.append(ADM('American Samoa', '美属萨摩亚', 'colony', 1900, '', [USA], 'USA', 'enwiki',
    'Tutuila and Aunuʻu, ceded by their chiefs in 1900, and the Manuʻa group, ceded by the Tui Manuʻa in 1904; administered by the US Navy to 1951 and the Department of the Interior after; an unincorporated territory.', '图图伊拉与奥努乌由其酋长于1900年割让，马努阿群岛由图伊马努阿于1904年割让；1951年以前由美国海军管理，其后归内政部；非合并领土。', wd='Q16641'))
ADMIN.append(ADM('Niue (British protectorate)', '纽埃（英国保护国）', 'protectorate', 1900, 1901, [UK], 'NIU', 'enwiki',
    'Proclaimed a British protectorate at the request of the patu-iki Togia (1900) and annexed to New Zealand with the Cook Islands (11 June 1901).', '应帕图伊基托吉亚之请宣布为英国保护国（1900年），与库克群岛一同并入新西兰（1901年6月11日）。'))
ADMIN.append(ADM('Niue under New Zealand', '新西兰治下之纽埃', 'colony', 1901, 1974, [UK, NZL], 'NIU', 'enwiki',
    'Part of New Zealand from 1901, with its own resident commissioner from 1904; New Zealand is counted with the United Kingdom until the Statute of Westminster took effect for it (1947, §7b D2), then on its own; self-government in free association from 1974.', '1901年起为新西兰之一部，1904年起设驻地专员；新西兰在《威斯敏斯特法令》对其生效（1947年，§7b D2）以前计入英国，其后自计；1974年起为自由联系之自治。'))
ADMIN.append(ADM('Protectorate of Wallis and Futuna', '瓦利斯和富图纳保护国', 'protectorate', 1887, 1961, [FR3, FR4, FR5], 'FRA', 'enwiki;marist_wallis',
    'Wallis from the treaty ratified on 5 April 1887, Futuna from 16 February 1888, attached to New Caledonia; the Lavelua and the Futunan kings kept their customary authority. Vichy France (1940–1942) is not a polity in the data: the Third Republic is listed to 1940, then the Fourth (from 1944) and the Fifth (from 1958).', '瓦利斯自1887年4月5日批准之条约起，富图纳自1888年2月16日起，隶属新喀里多尼亚；拉韦卢阿与富图纳诸王保有习惯法权威。维希法国（1940—1942年）在数据中非政权：列第三共和国至1940年，其后为第四（1944年起）与第五共和国（1958年起）。',
    native=UVEA, cert='probable'))
ADMIN.append(ADM('Wallis and Futuna (overseas territory)', '瓦利斯和富图纳（海外领地）', 'colony', 1961, '', [FR5], 'FRA', 'enwiki',
    'A French overseas territory from 29 July 1961 and an overseas collectivity from 2003, in which the three customary kingdoms of Uvea, Sigave and Alo keep their roles.', '1961年7月29日起为法国海外领地，2003年起为海外集体，乌韦阿、锡加韦与阿洛三个习惯法王国仍保有其角色。', wd='Q35555'))

# ------------------------------------------------------------------ 11a. relations of the new polities
d.add_relation(OAHU, MAUI, 'merged_into', start='1783', source='enwiki;ebsco_hawaii_wars', note_en='Conquered by Kahekili II of Maui', note_zh='为茂宜之卡赫基利二世所征服')
d.add_relation(MAUI, HAW, 'merged_into', start='1795', source='enwiki;ebsco_hawaii_wars', note_en='Conquered by Kamehameha I (Battle of Nuʻuanu)', note_zh='为卡美哈梅哈一世所征服（努乌阿努之战）')
d.add_relation(KAUAI, HAW, 'merged_into', start='1810', source='enwiki;ebsco_hawaii_wars', note_en='Kaumualiʻi accepted Kamehameha I as sovereign and ruled on as his vassal (agreement of 1810; I5 V3)', note_zh='考穆阿利伊奉卡美哈梅哈一世为宗主，以其藩属继续统治（1810年协议；I5 V3）')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(HAW, "Kingdom of Hawaï'i", 'contains', 'Q156418', 'Snapshots 1791–1894 (peak 24.9 thousand km² with coastal waters); this polity also includes the island kingdom from c. 1490 (R5 a); Seshat us_hawaii_k, us_kamehameha_k', '快照1791—1894年（峰值24.9千平方公里，含近岸水域）；本政权亦含约1490年以来之岛国（R5 a）；Seshat us_hawaii_k、us_kamehameha_k')
CW(RHI, "Republic of Hawai'i", 'same', 'Q1057542', 'Snapshots 1895–1897; the Provisional Government (1893–1894) is the first phase of this polity', '快照1895—1897年；临时政府（1893—1894年）为本政权之首阶段')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #26 Republic of Ghana 1993– (a typical
#     current small state) and, for the region, the island and chiefly states of G02 (S140–S144) and the Hawaiian archaic states as Kirch describes them.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
T_STONE = g('C', 'Stone-tool Polynesian technology: canoes, irrigated taro and fishponds.', '波利尼西亚石器技术：独木舟、灌溉芋田与鱼塘。')
T_STONE_D = g('D', 'Stone-tool technology; few innovations beyond Polynesian norms.', '石器技术；鲜有超出波利尼西亚常规之创新。')
H_CULT = g('C', 'Heiau temples, chant, featherwork and hula of Hawaiian reach.', '神庙、颂歌、羽饰与草裙舞，影响限于夏威夷。')
TD = g('D', 'Little modern industry or technical capacity; imports equipment.', '现代工业与技术能力甚少；设备依赖进口。')
MD = g('D', 'No army; defence by treaty partners.', '无军队；防务依赖条约伙伴。')
RT = {}
RT[HAW] = {1490: CC(le('C', 'irrigated taro and dryland field systems fed a large population.', '灌溉芋田与旱地田制养活众多人口。'),
                    le('C', 'island wars of chiefly armies; defeated Maui\'s invasion.', '酋领军队之岛内战争；击退茂宜入侵。'), H_CULT, T_STONE,
                    le('C', 'district chiefs, state temples and land redistribution at each accession.', '各区酋长、国家神庙与每次即位之土地重分。'),
                    le('C', 'commoners worked chiefly lands under kapu rules.', '平民依卡普规则耕作酋领土地。')),
           1725: CC(le('C', 'intensive agriculture at its limit; tribute economy.', '集约农业已达极限；贡赋经济。'), le('C', 'wars with Maui and Oʻahu.', '与茂宜及瓦胡交战。'), H_CULT, T_STONE,
                    le('C', 'a usurping line ruling through the same chiefly order.', '篡位之系沿用原有酋领秩序统治。'), le('C', 'kapu order unchanged.', '卡普秩序未变。')),
           1754: CC(g('C', 'Provisioned Cook\'s ships; intensive agriculture and fishponds.', '为库克船队提供补给；集约农业与鱼塘。'),
                    g('C', 'Held Hāna on Maui; large war canoe fleets observed by Cook.', '据有茂宜之哈纳；库克见其大型战船队。'), H_CULT, T_STONE,
                    g('C', 'Divine king with priests, governors and land managers.', '神圣君主辅以祭司、总督与土地管理者。'),
                    g('C', 'Stratified society; new diseases arrived with Cook (1778).', '等级社会；新疾病随库克而至（1778年）。')),
           1782: CC(g('C', 'Wartime economy; first trade in iron and guns.', '战时经济；铁器与枪炮贸易之始。'),
                    g('B', 'Won the island and Maui with cannon and foreign advisers.', '凭火炮与外籍顾问赢得全岛与茂宜。'), H_CULT,
                    g('C', 'Adopted firearms, cannon and Western sailing craft.', '采用火器、火炮与西式帆船。'),
                    g('C', 'Rival chiefs divided the island until 1791.', '诸酋分据全岛至1791年。'), g('C', 'War, famine and the first epidemics.', '战争、饥荒与最初之疫病。')),
           1795: CC(g('C', 'Royal sandalwood monopoly and provisioning of ships.', '王室檀香木专营与船只补给。'),
                    g('B', 'Conquered the islands; armed fleet and the largest army in Polynesia.', '征服诸岛；拥有武装船队与波利尼西亚最大之军队。'), H_CULT,
                    g('C', 'Western ships, firearms and foreign craftsmen at court.', '宫廷有西式船舶、火器与外籍工匠。'),
                    g('B', 'Unified kingdom under royal governors; Kauaʻi bound by treaty.', '王室总督治理之统一王国；以协议约束考爱。'),
                    g('C', 'Epidemic of 1804 and sandalwood levies burdened commoners.', '1804年疫病与檀香木徭役加重平民负担。')),
           1819: CC(g('C', 'Sandalwood exhausted; whaling ports at Honolulu and Lāhainā.', '檀香木耗尽；火奴鲁鲁与拉海纳之捕鲸港。'), g('C', 'Royal forces kept internal order; no foreign war.', '王室武力维持内部秩序；无对外战争。'),
                    g('C', 'Kapu abolished; Hawaiian written and printed from 1822.', '废卡普；1822年起夏威夷语有文字与印刷。'),
                    g('C', 'Printing press and Western building introduced.', '引入印刷机与西式建筑。'),
                    g('C', 'Regency of Kaʻahumanu; first written laws (1827).', '卡阿胡马努摄政；首批成文法（1827年）。'),
                    g('B', 'Mission schools made most adults literate by the 1830s.', '传教学校使多数成人于19世纪30年代识字。')),
           1840: CC(g('C', 'Whaling economy and first sugar plantations.', '捕鲸经济与最初之甘蔗种植园。'), g('D', 'Small force; occupied by a British frigate in 1843.', '兵力微弱；1843年为英国护卫舰所占。'),
                    g('C', 'Hawaiian-language newspapers and Christian culture.', '夏威夷语报纸与基督教文化。'), g('C', 'Adopted Western printing, shipping and building.', '采用西方印刷、航运与建筑。'),
                    g('B', 'Constitutional government, courts and recognition by the powers.', '立宪政府、法院与列强之承认。'),
                    g('C', 'Public schools, but epidemics cut the population by half.', '公立学校，但疫病使人口减半。')),
           1864: CC(g('C', 'Sugar plantations grew; whaling declined.', '甘蔗种植园扩展；捕鲸衰落。'), g('D', 'Royal guard only.', '仅有王室卫队。'),
                    g('C', 'Hawaiian press and church music.', '夏威夷语报刊与教会音乐。'), g('C', 'Steam shipping and telegraph-age imports.', '蒸汽航运与电报时代之输入。'),
                    g('B', 'Stable cabinet government under a strong king.', '强君之下稳定之内阁政府。'), g('C', 'Leprosy settlement at Kalaupapa; falling population.', '卡劳帕帕麻风病院；人口下降。')),
           1873: CC(g('C', 'Sugar economy awaiting a US treaty.', '蔗糖经济待美国条约。'), g('D', 'Household Guard mutinied (1873).', '王室卫队哗变（1873年）。'),
                    g('C', 'No distinct cultural change in a single year.', '一年之内无明显文化变化。'), g('C', 'No change from the preceding phase.', '与前一阶段无异。'),
                    g('C', 'An elected king who died within a year.', '当选之王一年内去世。'), g('C', 'Population still falling.', '人口仍在下降。')),
           1874: CC(g('B', 'Reciprocity made sugar a leading export to the United States.', '互惠条约使蔗糖成为输美主要出口品。'), g('D', 'Small volunteer companies only.', '仅有小规模志愿连队。'),
                    g('B', 'Kalākaua revived hula and chant; ʻIolani Palace built.', '卡拉卡瓦复兴草裙舞与颂歌；建伊奥拉尼宫。'),
                    g('B', 'Electric light at ʻIolani Palace (1886) and telephones.', '伊奥拉尼宫电灯（1886年）与电话。'),
                    g('C', 'Royal government amid debts and planter opposition.', '王室政府困于债务与种植园主之反对。'),
                    g('C', 'Plantation labour immigration; native population still falling.', '种植园劳工移民；原住民人口仍降。')),
           1887: CC(g('B', 'Sugar boom until the McKinley tariff (1890).', '蔗糖繁荣至麦金莱关税（1890年）。'), g('D', 'Rifle companies held power for the planters.', '步枪队为种植园主掌权。'),
                    g('C', 'Native cultural revival curtailed after 1887.', '1887年后原住民文化复兴受挫。'), g('C', 'Telephones and electric light spread in Honolulu.', '电话与电灯在火奴鲁鲁普及。'),
                    g('D', 'Crown stripped of power; most Hawaiians disfranchised.', '王权被夺；多数夏威夷人失去选举权。'), g('C', 'Schools and hospitals, unequal by race.', '学校与医院，按族群不平等。'))}
RT[RHI] = {1893: CC(g('C', 'Sugar economy depressed by the US tariff.', '蔗糖经济因美国关税而萧条。'), g('D', 'Volunteer forces and the US minister\'s backing.', '志愿武装与美国公使之支持。'),
                    g('C', 'English-language civic culture of the settler elite.', '移民精英之英语公民文化。'), g('C', 'Telephone and electric light in Honolulu.', '火奴鲁鲁之电话与电灯。'),
                    g('C', 'Unelected committee government awaiting annexation.', '未经选举之委员会政府待兼并。'), g('C', 'Schools continued; Hawaiian-language schooling curbed.', '学校照常；夏威夷语教育受限。')),
           1894: CC(g('C', 'Sugar recovered with new markets and labour.', '蔗糖借新市场与劳力复苏。'), g('D', 'National Guard defeated the royalist rising of 1895.', '国民卫队击败1895年保皇派起事。'),
                    g('C', 'English made the sole school language (1896).', '英语成为唯一教学语言（1896年）。'), g('C', 'Railways and electric power on Oʻahu.', '瓦胡之铁路与电力。'),
                    g('C', 'Oligarchic republic on a narrow franchise.', '狭窄选举权之寡头共和国。'), g('C', 'Services for citizens; Asian labourers excluded.', '公民享公共服务；亚裔劳工被排斥。'))}
RT[TTE] = {950: CC(le('C', 'tribute (ʻinasi) from the outer islands to Muʻa.', '外岛向穆阿缴纳之贡赋（伊纳西）。'),
                   le('B', 'voyaging warfare and overseas authority in Tongan and Samoan tradition.', '汤加与萨摩亚传说中之航海征战与海外权威。'),
                   g('B', 'Langi tombs and the Haʻamonga ʻa Maui trilithon, unique in Polynesia.', '朗吉王陵与哈阿蒙加毛伊三石门，波利尼西亚独有。'), T_STONE,
                   le('C', 'sacred king with chiefs and the Fale Fā counsellors.', '神圣君主辅以诸酋长与四院顾问。'), le('C', 'commoners under chiefly authority and tribute.', '平民受酋领管辖与贡赋。')),
           1470: CC(le('C', 'tribute and exchange with Fiji and Samoa.', '与斐济及萨摩亚之贡赋与交换。'), le('C', 'temporal kings waged the island wars.', '世俗君主主持岛际战争。'),
                    g('C', 'Ritual centre of Muʻa; observed by Tasman and Cook.', '穆阿之仪式中心；塔斯曼与库克所见。'), T_STONE,
                    g('C', 'Dual rule of the sacred and temporal lines.', '神圣与世俗两系之二元统治。'), le('C', 'chiefly order observed peaceful in 1777.', '1777年所见酋领秩序和平。')),
           1799: CC(g('D', 'War disrupted agriculture and exchange.', '战争破坏农业与交换。'), g('C', 'Chiefly armies with firearms in continuous war.', '持火器之酋领军队连年交战。'),
                    g('C', 'Methodist conversion from the 1820s.', '19世纪20年代起改宗卫理公会。'), T_STONE_D,
                    g('D', 'No central authority; rival chiefs.', '无中央权威；诸酋相争。'), g('D', 'Half a century of war and disorder.', '半个世纪之战乱。'))}
RT[TON19] = {1845: CC(g('C', 'Subsistence agriculture and copra trade.', '自给农业与椰干贸易。'), g('C', 'Unified the islands by 1852.', '1852年统一诸岛。'),
                      g('C', 'Methodist church, schools and printing in Tongan.', '卫理公会教会、学校与汤加语印刷。'), T_STONE_D,
                      g('B', 'Written law codes and royal government over all Tonga.', '成文法典与统辖全汤加之王室政府。'),
                      g('B', 'Emancipation of the commoners from chiefly labour (1862).', '解放平民免于酋领劳役（1862年）。')),
             1875: CC(g('C', 'Copra exports; land held by the crown, leased to commoners.', '椰干出口；土地归王室，分租平民。'), g('D', 'Small defence force.', '小规模防卫力量。'),
                      g('C', 'Tupou College and a Tongan national church.', '图普学院与汤加民族教会。'), T_STONE_D,
                      g('B', 'A written constitution still in force; stayed independent.', '沿用至今之成文宪法；保持独立。'),
                      g('B', 'Land allotments for every man; free schooling.', '每名男子分得土地；免费教育。'))}
RT[TON] = {1970: CC(g('C', 'Agriculture, remittances and aid; lower-middle income.', '农业、侨汇与援助；中低收入。'), MD,
                    g('C', 'Tongan arts and a monarchy of regional interest.', '汤加艺术与受区域关注之君主制。'), TD,
                    g('C', 'Royal and noble rule; reform movement and the 2006 riots.', '王室与贵族统治；改革运动与2006年骚乱。'),
                    g('B', 'High literacy and life expectancy for the Pacific.', '识字率与预期寿命在太平洋地区居高。')),
           2010: CC(g('C', 'Remittance and aid economy; damage from the 2022 eruption.', '侨汇与援助经济；2022年火山爆发之损失。'), MD,
                    g('C', 'Tongan arts and sport of regional reach.', '汤加艺术与体育，影响及于区域。'), TD,
                    g('C', 'Elected majority government beside royal powers.', '民选多数政府与王权并存。'),
                    g('B', 'HDI about 0.75; universal schooling.', '人类发展指数约0.75；普及教育。'))}
RT[WSM] = {1962: CC(g('D', 'Agricultural exports; among the poorer states of the region.', '农产品出口；区内较穷之国。'), MD,
                    g('C', 'Faʻa Sāmoa customs at the core of the state.', '萨摩亚之道为国家之核心。'), TD,
                    g('B', 'Stable parliamentary government of the matai.', '马塔伊稳定之议会政府。'), g('C', 'Mission schools and basic health care.', '教会学校与基本医疗。')),
           1991: CC(g('C', 'Remittances, tourism and aid; lower-middle income.', '侨汇、旅游与援助；中低收入。'), MD,
                    g('C', 'Samoan culture with a large diaspora.', '萨摩亚文化与庞大之海外社群。'), TD,
                    g('B', 'Peaceful elections and a long one-party majority.', '和平选举与一党长期多数。'), g('B', 'HDI about 0.7; near-universal schooling.', '人类发展指数约0.7；接近普及教育。')),
           2021: CC(g('C', 'Lower-middle income; recovery after the pandemic.', '中低收入；疫情后复苏。'), MD,
                    g('C', 'Samoan culture and diaspora.', '萨摩亚文化与海外社群。'), TD,
                    g('B', 'Courts settled the transfer of power in 2021.', '2021年法院裁决权力交接。'), g('B', 'HDI about 0.7.', '人类发展指数约0.7。'))}
RT[NIU] = {1974: CC(g('D', 'Aid-dependent; most income from New Zealand.', '依赖援助；收入多来自新西兰。'), MD,
                    g('C', 'Niuean language and arts of local reach.', '纽埃语与艺术，影响限于本地。'), TD,
                    g('B', 'Stable self-government under its assembly.', '议会下稳定之自治。'), g('C', 'Services funded by New Zealand; emigration halved the people.', '公共服务由新西兰出资；移民使人口减半。')),
           2004: CC(g('D', 'Aid, tourism and fishing licences.', '援助、旅游与捕鱼许可。'), MD, g('C', 'Niuean culture kept by a small community.', '小社群保存之纽埃文化。'), TD,
                    g('B', 'Stable elected government.', '稳定之民选政府。'), g('C', 'Rebuilt services after the cyclone.', '飓风后重建公共服务。'))}
RT[MAUI] = {1500: CC(le('C', 'dryland and irrigated agriculture of East and West Maui.', '东西茂宜之旱作与灌溉农业。'), le('C', 'wars with Hawaiʻi Island.', '与夏威夷岛交战。'), H_CULT, T_STONE,
                     le('C', 'archaic state of a divine king and district chiefs.', '神圣君主与各区酋长之古国。'), le('C', 'kapu order.', '卡普秩序。')),
            1783: CC(le('C', 'tribute of four islands.', '四岛之贡赋。'), g('B', 'Kahekili conquered Oʻahu and Molokaʻi, the strongest power of the 1780s.', '卡赫基利征服瓦胡与莫洛凯，为18世纪80年代最强之势力。'),
                     H_CULT, g('C', 'Acquired guns and a foreign schooner.', '获得枪炮与外国双桅船。'), g('C', 'Ruled from Oʻahu through governors.', '自瓦胡经总督统治。'),
                     g('C', 'War and the massacre of Oʻahu chiefs.', '战争与屠杀瓦胡酋长。'))}
RT[OAHU] = {1490: CC(le('C', 'irrigated taro and fishponds.', '灌溉芋田与鱼塘。'), le('C', 'local wars.', '地方战争。'), H_CULT, T_STONE,
                     le('C', 'Māʻilikūkahi\'s ordering of chiefly districts.', '马伊利库卡希之酋领分区。'), le('C', 'remembered as a peaceful reign.', '传为和平之治。')),
            1690: CC(le('C', 'irrigated taro and fishponds.', '灌溉芋田与鱼塘。'), le('C', 'Kūaliʻi\'s wars on Oʻahu.', '库阿利伊之瓦胡战争。'), H_CULT, T_STONE,
                     le('C', 'kings also ruling Kauaʻi.', '诸王兼统考爱。'), le('C', 'kapu order.', '卡普秩序。'))}
RT[KAUAI] = {s: CC(le('C', 'irrigated taro of the Wailua and Waimea valleys.', '怀卢阿与怀梅阿河谷之灌溉芋田。'), le('C', 'repelled invasions from Hawaiʻi and Oʻahu.', '击退来自夏威夷与瓦胡之入侵。'),
                   H_CULT, T_STONE, le('C', 'aliʻi nui with district chiefs.', '阿利伊努伊与各区酋长。'), le('C', 'kapu order.', '卡普秩序。'))
             for s in (KAUAI_START, 1650, 1670)}
RT[KAUAI][1770] = CC(g('C', 'Provisioned Cook and later traders.', '为库克及后来之商人提供补给。'), g('C', 'Defeated Kamehameha\'s invasions of 1796 and 1804.', '击败卡美哈梅哈1796与1804年之入侵。'),
                     H_CULT, g('C', 'Bought ships and guns from traders.', '自商人购入船只与枪炮。'), g('C', 'Kingdom kept by diplomacy until 1810.', '借外交保全王国至1810年。'),
                     g('C', 'Epidemics after contact.', '接触后之疫病。'))
RT[SAMOA] = {1873: CC(g('C', 'Copra and cotton plantations of German firms.', '德国公司之椰干与棉花种植园。'), g('D', 'Factional armies; foreign warships decided outcomes.', '派系武装；外国军舰左右胜负。'),
                      g('C', 'Samoan Christian culture and chiefly ceremony.', '萨摩亚基督教文化与酋领礼仪。'), T_STONE_D,
                      g('D', 'Contested kingship and foreign interference.', '王位之争与外国干预。'), g('C', 'Mission schools; literacy widespread.', '教会学校；识字普遍。'))}
RT[UVEA] = {UVEA_START: CC(le('C', 'subsistence agriculture and exchange with Tonga.', '自给农业与同汤加之交换。'), le('D', 'small island forces.', '岛上武力有限。'),
                           le('C', 'Polynesian customs shared with Tonga.', '与汤加共有之波利尼西亚习俗。'), T_STONE_D,
                           le('C', 'elected Lavelua and chiefly council.', '推选之拉韦卢阿与酋长会议。'), le('C', 'chiefly order.', '酋领秩序。')),
            1842: CC(g('C', 'Subsistence and copra.', '自给经济与椰干。'), g('D', 'No standing force.', '无常备武力。'), g('C', 'Catholic church and the first seminary of Oceania (Lano).', '天主教会与大洋洲首座修院（拉诺）。'),
                     T_STONE_D, g('C', 'King and mission jointly governed.', '国王与传教团共治。'), g('C', 'Mission schools and care.', '教会学校与救济。'))}
if MANUA:
    RT[MANUA] = {1891: CC(g('D', 'Subsistence on three small islands.', '三小岛之自给经济。'), g('D', 'No force.', '无武力。'), g('C', 'Seniority of the Tui Manuʻa title in Samoan tradition.', '图伊马努阿称号在萨摩亚传统中之尊位。'),
                          T_STONE_D, g('D', 'Title held under US naval pressure.', '称号在美国海军压力下维持。'), g('C', 'Mission schools.', '教会学校。'))}
RSRC = {TTE: 'enwiki;britannica_tonga', TON19: 'enwiki;britannica_tonga', HAW: 'enwiki;kirch2010', MAUI: 'enwiki;kirch2010', OAHU: 'enwiki;kirch2010', SAMOA: 'enwiki;worldstatesmen_samoa'}
for pid in B1:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in B1:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); new polities queried by their enwiki titles
import nominal_labels
for pid in B1:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S148 applied with', SW, 'adds:', NEW)
