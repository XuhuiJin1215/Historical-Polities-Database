"""S150 — S3-G03-B3: Fiji, Melanesia and Australasia, with the G03 (Oceania) region close. PROPOSED 2026-11-14.
Report notes/sessions/2026-11-14-S150-G03-B3-close.md. Template: changes/S149_G03_B2.py. Rules R1–R5 a (standards v1.48).

Batch: the Kingdom of Fiji (P01034), Fiji (the realm, P01228), the Republic of Fiji (P01291), Papua New Guinea (P01256),
Solomon Islands (P01271), Vanuatu (P01279), Australia (P01049), New Zealand (P01055). Adds: Bau (R1 a), the Kīngitanga
(R3 a), Cakaudrove (D1 a), Rewa (D2 b). Records: Rewa (D2 a), Cakaudrove (D1 b), Lau under Maʻafu, the Confederacy of Fiji
(1865–1867), the Tovata confederation (1867), Bougainville (R4 a). Administrations (W10) for the batch's land.

Switches (recommendation first; see the report):
  D1 Cakaudrove:  'a' add the kingdom of the Tui Cakau, c. 1829–1871 (Taveuni and south-eastern Vanua Levu, ruled from
                  Somosomo) | 'b' record i1.
  D2 Rewa:        'a' record i1: the paramountcy of the Roko Tui Dreketi was contested 1839–1845, no holder is dated
                  between 1855 and 1885, and its chiefs acknowledged Cakobau as supreme ruler (12 December 1859) |
                  'b' add Rewa, c. 1825–1859 (disputed).
  D3 Bau, start:  'a' c. 1808, Naulivou's wars with the muskets of Charlie Savage (Verata subdued), when Bau became a
                  paramountcy over several districts (R1 a) | 'b' 1770, Banuve, the first Vunivalu dated in the lists.

Run from the repo root:  python changes/S150_G03_B3.py   then  python scripts/validate.py
"""
import os, sys, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3')
SW = {k: os.environ.get(f'S150_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S150')
DATE = '2026-11-14'
W = 'enwiki'
MEL, AUSR, POL = 'reg.melanesia', 'reg.australia', 'reg.polynesia'
KOF, FJR, RFJ, PNG, SLB, VUT, AUS, NZL = 'P01034', 'P01228', 'P01291', 'P01256', 'P01271', 'P01279', 'P01049', 'P01055'
LEGACY8 = (KOF, FJR, RFJ, PNG, SLB, VUT, AUS, NZL)
UK, USA, GER, JAP, TON19 = 'P00859', 'P00895', 'P01035', 'P01032', 'P01435'
FR3, FR4, FR5 = 'P01033', 'P01115', 'P01157'
BAU_START = 1808 if A3 else 1770

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_fiji', 'Encyclopaedia Britannica, "Fiji: History" (read through search extracts)', 'https://www.britannica.com/place/Fiji-republic-Pacific-Ocean/History', DATE,
         'Read through search extracts: sandalwood at Bua Bay at the beginning of the 19th century; the rise of Bau under Naulivou and his nephew Cakobau; by the 1850s Bau dominated western Fiji; Cakobau\'s main rival the Tongan chief Maʻafu with an army of Christian Tongans and allies from eastern Fiji; cession to Britain on 10 October 1874'),
        ('worldstatesmen_fiji', 'B. Cahoon, WorldStatesmen.org, "Fiji" (read through a search extract; the site itself is refused by the workspace)', 'https://worldstatesmen.org/Fiji.html', DATE,
         'Read through a search extract: Cakobau offers cession 12 October 1858; 12 December 1859 the chiefs of Rewa, Viwa, Bau, Ra and Nadroga sign an agreement to acknowledge Cakobau as supreme ruler; Confederacy of Viti 1865 (Bau, Bua, Cakaudrove, Lakeba, Macuata, Naduri); 2 May 1867 split into the Kingdom of Bau and the Confederation of Lau (Bua, Cakaudrove, Lau); Kingdom of Viti 5 June 1871; the native states listed as Bau (1770–1874), Bua (1800–1874), Cakaudrove (1829–1874), Lakeba (to 1874), Macuata (1841–1874), Rewa (1825–1874), the Confederacy of Viti (1865–1867)'),
        ('maa_fiji', 'Museum of Archaeology and Anthropology, University of Cambridge, "Fiji: chiefdoms" (search extract)', 'https://maa.cam.ac.uk/fiji-chiefdoms', DATE,
         'Read through a search extract: by the 19th century powerful chiefly confederacies in eastern Fiji, with shifting alliances; the rivalry culminated in a prolonged war (1843–1855) between Cakobau, the Vunivalu of Bau, and the chiefs of Rewa'),
        ('fijitimes_bau', 'The Fiji Times, "150th anniversary" series on the history of Bau and "The open conflict with Rewa" (search extracts, after Sahlins and Derrick)', 'https://www.fijitimes.com.fj/feature-the-open-conflict-with-rewa/', DATE,
         'Read through search extracts: the principal Fijian kingdoms of the 1800s were Bau, Rewa, Lau, Cakaudrove, Macuata and Nadroga; Rewa was more powerful than Bau until about 1820, when it split into factions; the drubbing of Rewa in 1845; in 1854 Bau sued for peace with Rewa and was rejected; Qaraniqio died of dysentery (1855) and Rewa made peace with Bau; the Cakaudrove wars of 1846'),
        ('teara_kingitanga', 'Te Ara – the Encyclopedia of New Zealand, "Kīngitanga – the Māori King movement" (Papa and Meredith), "King Country region" (Pollock) and the Dictionary of New Zealand Biography entry on Tāwhiao (Mahuta); NZHistory, "The Māori King movement 1860–94" (search extracts)', 'https://teara.govt.nz/en/kingitanga-the-maori-king-movement/page-3', DATE,
         'Read through search extracts: Pōtatau crowned 1858, died 25 June 1860; the troops crossed the Mangatāwhiri Stream, Tāwhiao\'s aukati, in July 1863; after the war Tāwhiao and Ngāti Maniapoto set an aukati along the confiscation line at the Pūniu River, forbidding European intrusion; the government did not pursue the king beyond it and no land within Ngāti Maniapoto territory was confiscated; Tāwhiao lived at Tokangamutu (Te Kūiti), Hangatiki, Waitomo, Hikurangi and Te Kakawa; he adopted Pai Mārire as Tariao (1878); in July 1881 he laid down his weapons before the resident magistrate at Alexandra (Pirongia), "This is the end of warfare in this land"'),
        ('cliopatria', 'Seshat Global History Databank, Cliopatria v0.21 (polities geojson)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE,
         'Entities read: Kingdom of Fiji (1871–1876, Q17515160), Republic of Fiji (1973–2024, Q712), Papua New Guinea (1946–2024, Q691), Solomon Islands (1979–2024, Q685), Vanuatu (1983–2024, Q686), New Hebrides (1890–1982, Q752431), Commonwealth of Australia (1905–2024, Q408), New Zealand (1948–2024, Q664)'),
        ('nz_election_2026', 'Associated Press and AFP reports on the New Zealand general election of 7 November 2026 (search extracts)', 'https://www.opb.org/article/2026/11/08/no-clear-winner-in-new-zealand-election-as-leaders-prepare-for-weeks-of-talks/', DATE,
         'Read through search extracts: no clear winner on election night; Luxon leads a caretaker government until the final count of special votes, due on 27 November 2026')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for tid, en, zh, g, nen, nzh in [
        ('title.vunivalu', 'Vunivalu', '瓦尼瓦卢', 'm', 'Paramount chief (war lord) of Bau and head of the Kubuna confederacy; kept untranslated (A.4)', '包岛之最高酋长（战酋）与库布纳联盟之首；保留原称（A.4）'),
        ('title.tui_cakau', 'Tui Cakau', '图伊萨考', 'm', 'Paramount chief of Cakaudrove; kept untranslated (A.4)', '卡考德罗韦之最高酋长；保留原称（A.4）'),
        ('title.roko_tui_dreketi', 'Roko Tui Dreketi', '罗科图伊德雷凯蒂', 'n', 'Paramount chief of Rewa and the Burebasaga confederacy; kept untranslated (A.4)', '雷瓦与布雷巴萨加联盟之最高酋长；保留原称（A.4）'),
        ('title.kingi', 'Kīngi', '基恩吉', 'm', 'The Māori King of the Kīngitanga; kept untranslated (A.4)', '毛利王运动之毛利国王；保留原称（A.4）')]:
    if tid == 'title.tui_cakau' and not A1:
        continue
    if tid == 'title.roko_tui_dreketi' and A2:
        continue
    d.add_term('titles', id=tid, en=en, zh=zh, gender=g, source=W, note_en=nen, note_zh=nzh)
for lid, en, zh, par, iso, glot in [('lang.maori', 'Māori', '毛利语', 'lang.polynesian', 'mri', 'maor1246'),
                                     ('lang.hiri_motu', 'Hiri Motu', '希里莫图语', 'lang.austronesian', 'hmo', 'hiri1237'),
                                     ('lang.fiji_hindi', 'Fiji Hindi', '斐济印地语', 'lang.indo_aryan', 'hif', 'fiji1242')]:
    d.add_term('languages', id=lid, en=en, zh=zh, parent=par, level='language', iso639_3=iso, glottocode=glot, source=W)
d.add_term('ethnic_groups', id='eth.maori', en='Māori', zh='毛利', parent='eth.polynesian_peoples', level='people', source=W)
d.add_term('ethnic_groups', id='eth.indo_fijian', en='Indo-Fijian', zh='印度裔斐济人', parent='eth.indo_aryan', level='people', source=W,
           note_en='Descendants of the indentured labourers brought from India (1879–1916) and later migrants', note_zh='印度契约劳工（1879—1916年）及其后移民之后裔')
d.add_term('religions', id='rel.fijian', en='Fijian traditional religion', zh='斐济传统宗教', parent='rel.austronesian_pacific', level='tradition', source=W)
PLACES = [('place.ngaruawahia', 'Ngāruawāhia', '恩加鲁阿瓦希亚', 'NZL', '-37.667', '175.15', 'Q771298', 'Seat of the Māori King from the coronation of Pōtatau (1858)', '自波塔陶加冕（1858年）起之毛利王驻地'),
          ('place.te_kuiti', 'Te Kūiti', '特奎蒂', 'NZL', '-38.333', '175.167', 'Q999418', 'Tokangamutu, the residence of King Tāwhiao in the King Country', '托坎加穆图，国王塔菲奥在国王领地之居所')]
for pid_, en, zh, cc, lat, lon, qid, nen, nzh in PLACES:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
# places without coordinates in the enwiki API: QID and point requested from fetch_wikidata.py (lat/lon left empty)
d.add_term('places', id='place.bau', en='Bau', zh='包岛', modern_en='Bau Island', modern_zh='包岛', country='FJI', source=W,
           note_en='The chiefly island off eastern Viti Levu, seat of the Vunivalu', note_zh='维提岛东岸外之酋长岛，瓦尼瓦卢之驻地')
d.request_wikidata('places', 'place.bau', 'Bau (island)')
if A1:
    d.add_term('places', id='place.somosomo', en='Somosomo', zh='索莫索莫', modern_en='Somosomo', modern_zh='索莫索莫', country='FJI', source=W,
               note_en='Chiefly village of the Tui Cakau on Taveuni', note_zh='塔韦乌尼岛上图伊萨考之酋长村')
    d.request_wikidata('places', 'place.somosomo', 'Somosomo')
if not A2:
    d.add_term('places', id='place.lomanikoro', en='Lomanikoro', zh='洛马尼科罗', modern_en='Lomanikoro', modern_zh='洛马尼科罗', country='FJI',
               lat='-18.104', lon='178.558', wikidata='Q29623722', source=W, note_en='Chiefly village of the Roko Tui Dreketi in the Rewa delta', note_zh='雷瓦三角洲罗科图伊德雷凯蒂之酋长村')
d.request_wikidata('places', 'place.levuka', 'Levuka')
for pid_, lat, lon, qid in [('place.suva', '-18.142', '178.442', 'Q38807'), ('place.canberra', '-35.293', '149.127', 'Q3114'),
                            ('place.wellington', '-41.289', '174.777', 'Q23661'), ('place.port_moresby', '-9.479', '147.149', 'Q36526'),
                            ('place.honiara', '-9.432', '159.956', 'Q40921'), ('place.port_villa', '-17.733', '168.317', 'Q37806')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S150)')

# ------------------------------------------------------------------ 1. adds (S147 screening)
ADD = {}
def add(key, fields, spans, phases, src, why, region=MEL):
    ADD[key] = d.add_polity(fields={'region_id': region, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
def SPAN1(start, end, prec, cert, src, note, tier):
    return [{'start': start, 'end': end, 'start_precision': prec, 'certainty': cert, 'source': src,
             'note_en': (note[0] + tier[0]).strip(), 'note_zh': (note[1] + tier[1]).strip()}]

# --- Bau (the Vunivalu's state)
if A3:
    BAU_S = ('S3-G03-B3 (S150), S147 C041 (R1 a, S150 D3 a): the state of the Vunivalu of Bau, the small chiefly island off eastern Viti Levu and head of the Kubuna confederacy, which became the leading power of Fiji. Counted from c. 1808, when Naulivou, Vunivalu from 1803 (enwiki list; 1791 in enwiki "Bau (island)"), armed by the castaway Charlie Savage and his muskets, subdued Verata and began Bau\'s rule over the districts of Tailevu and the Lomaiviti islands through subordinate chiefs, with tribute and a war fleet. Traditional (nominal) start: 1770 (Banuve, the first Vunivalu dated in the lists; Bau was then one chiefdom of the Kubuna group). ',
             'S3-G03-B3（S150），S147 C041（R1 a，S150 D3 a）：包岛瓦尼瓦卢之国。包岛为维提岛东岸外之小酋长岛，库布纳联盟之首，后成斐济头号强国。约自1808年起算：是年瑙利沃（1803年起任瓦尼瓦卢，据英文维基列表；英文维基“包岛”作1791年）得漂流者查理·萨维奇及其火枪之助，征服韦拉塔，包岛始经属下酋长统治塔伊莱武诸区与洛马伊维蒂诸岛，收取贡赋并拥有战船队。传统（名义）起始：1770年（巴努韦，列表中首位有年代之瓦尼瓦卢；时包岛仅为库布纳诸酋邦之一）。')
else:
    BAU_S = ('S3-G03-B3 (S150), S147 C041 (R1 a, S150 D3 b): the state of the Vunivalu of Bau, the small chiefly island off eastern Viti Levu and head of the Kubuna confederacy, which became the leading power of Fiji. Counted from 1770, the accession of Banuve, the first Vunivalu dated in the lists (WorldStatesmen counts Bau from 1770); under Naulivou (from 1803) and the muskets of Charlie Savage (c. 1808) Bau subdued Verata and ruled Tailevu and the Lomaiviti islands through subordinate chiefs. ',
             'S3-G03-B3（S150），S147 C041（R1 a，S150 D3 b）：包岛瓦尼瓦卢之国。包岛为维提岛东岸外之小酋长岛，库布纳联盟之首，后成斐济头号强国。自1770年巴努韦即位起算，巴努韦为列表中首位有年代之瓦尼瓦卢（WorldStatesmen自1770年计包岛）；瑙利沃（1803年起）时得查理·萨维奇之火枪（约1808年），包岛征服韦拉塔，经属下酋长统治塔伊莱武与洛马伊维蒂诸岛。')
BAU_E = ('The rebels of the Roko Tui Bau party drove out Tanoa Visawaqa (1832); his son Cakobau restored him (1837) and was the effective ruler from then on, Vunivalu from 1852. Bau defeated the Burebasaga confederacy of Rewa in the war of 1843–1855, Cakobau became a Christian (1854) and, with Tongan help, crushed the rebellion of the chiefs at Kaba (1855); he styled himself Tui Viti, offered Fiji to Britain (1858) and presided over the Confederacy of Independent Kingdoms of Viti (1865–1867), then reigned as King of Bau (1867). Ends 1871: the Kingdom of Fiji (5 June 1871) united Bau with Lau and the other states under a constitution (§3.1 R1). ',
         '罗科图伊包派之叛者逐塔诺阿·维萨瓦卡（1832年）；其子萨空鲍复立之（1837年），自此为实际统治者，1852年继为瓦尼瓦卢。包岛于1843—1855年战争中击败雷瓦之布雷巴萨加联盟；萨空鲍皈依基督教（1854年），并借汤加之助于卡巴镇压诸酋叛乱（1855年）；其自称图伊维提，向英国献斐济（1858年），主持维提独立诸王国邦联（1865—1867年），后称包王（1867年）。1871年终：斐济王国（1871年6月5日）以宪法合包岛、劳群岛及其他诸国为一（§3.1 R1）。')
BAU_PH = ([P(BAU_START, 1808, 'Kubuna chiefdom of Bau', '库布纳之包酋邦',
             'From the accession of Banuve (1770): Bau one chiefdom of the Kubuna group under the Vunivalu and the sacred Roko Tui Bau, the accession of Naulivou (1803), until Bau\'s conquest of Verata with Charlie Savage\'s muskets (c. 1808).',
             '自巴努韦即位（1770年）起：包岛为瓦尼瓦卢与神圣之罗科图伊包治下库布纳诸酋邦之一，瑙利沃即位（1803年），至借查理·萨维奇火枪征服韦拉塔（约1808年）止。')] if not A3 else []) + [
          P(1808, 1837, 'Rise of Bau under Naulivou and Tanoa', '瑙利沃与塔诺阿时包岛之崛起',
            'From the conquest of Verata with Charlie Savage\'s muskets (c. 1808): Bau\'s rule over Tailevu and the Lomaiviti islands, the reign of Tanoa Visawaqa (from 1829), his overthrow by the Roko Tui Bau party (1832), until his restoration by his son Cakobau (1837).',
            '自借查理·萨维奇之火枪征服韦拉塔（约1808年）起：包岛统治塔伊莱武与洛马伊维蒂诸岛，塔诺阿·维萨瓦卡之治（1829年起），其为罗科图伊包派所逐（1832年），至其子萨空鲍复立之（1837年）止。'),
          P(1837, 1855, 'Wars of Cakobau', '萨空鲍之战争',
            'From the restoration of Tanoa by Cakobau (1837): the wars with Rewa (1843–1855) and Cakaudrove (1846), Bau\'s domination of western Fiji, the American claims against Cakobau, his conversion (1854), until the Battle of Kaba (1855).',
            '自萨空鲍复立塔诺阿（1837年）起：与雷瓦（1843—1855年）及卡考德罗韦（1846年）之战，包岛支配斐济西部，美国对萨空鲍之索赔，其皈依（1854年），至卡巴之战（1855年）止。'),
          P(1855, 1871, 'Christian Bau and the Tui Viti claim', '基督教之包岛与图伊维提之号',
            'From the Battle of Kaba (1855): Cakobau\'s claim to be Tui Viti and his offer of cession to Britain (1858), the cotton planters and the Polynesia Company, the Confederacy of Independent Kingdoms of Viti (1865–1867) and the Kingdom of Bau (1867), until the Kingdom of Fiji (1871).',
            '自卡巴之战（1855年）起：萨空鲍自称图伊维提并向英国献地（1858年），棉花种植园主与波利尼西亚公司，维提独立诸王国邦联（1865—1867年）与包王国（1867年），至斐济王国（1871年）止。')]
BAU = add('bau', {'evidence_tier': 'A', 'present_day_codes': 'FJI', 'lineage_id': 'L0071', 'name_en': 'Bau', 'name_zh': '包岛',
                  'founder_en': 'Naulivou' if A3 else 'Banuve', 'founder_zh': '瑙利沃' if A3 else '巴努韦'},
          SPAN1(BAU_START, 1871, 'circa' if A3 else '', 'probable', 'enwiki;britannica_fiji;worldstatesmen_fiji;maa_fiji', (BAU_S[0] + BAU_E[0], BAU_S[1] + BAU_E[1]),
                (T_A[0] + 'first contemporary records from the 1800s–1810s (the sandalwood traders; Charlie Savage, killed 1813), inside the first half of the polity\'s years.', T_A[1] + '最早同时代记载在19世纪最初二十年（檀香木商人；1813年被杀之查理·萨维奇），在本政权年代之前半段内。')),
          BAU_PH, 'enwiki;britannica_fiji;worldstatesmen_fiji', 'S3-G03-B3 (S150): S147 C041 added under R1 a')

# --- Kīngitanga (R3 a)
KIN = add('kin', {'evidence_tier': 'A', 'present_day_codes': 'NZL', 'name_en': 'Kīngitanga', 'name_zh': '毛利王国（国王运动）', 'enwiki': 'Māori King movement', 'wikidata': 'Q1235723',
                  'founder_en': 'Pōtatau Te Wherowhero', 'founder_zh': '波塔陶·特费罗费罗'},
          SPAN1(1858, 1881, '', 'disputed', 'enwiki;teara_kingitanga',
                ('S3-G03-B3 (S150), S147 C056 (R3 a, standards v1.48): the government of the Māori King movement, counted from the coronation of Pōtatau Te Wherowhero at Ngāruawāhia (June 1858). It had a council of state, a code of laws, a King\'s magistrate, police, a flag and the newspaper Te Hokioi, and ruled Māori land of the Waikato behind the boundary (aukati) of the Mangatāwhiri Stream; after the invasion of the Waikato (July 1863) and the defeat at Ōrākau (April 1864) King Tāwhiao and Ngāti Maniapoto held the Rohe Pōtae (King Country) behind a new aukati at the Pūniu River, where colonial law did not run and Europeans entered under threat of death. Ends 1881 (disputed: the movement never claimed external sovereignty): Tāwhiao laid down his arms before the resident magistrate at Alexandra (Pirongia) on 11 July 1881, and the King Country was opened to surveys and the railway (1883–1885). The Māori monarchy continues as a non-constitutional institution (Tūrangawaewae). ',
                 'S3-G03-B3（S150），S147 C056（R3 a，标准v1.48）：毛利王运动之政府，自波塔陶·特费罗费罗于恩加鲁阿瓦希亚加冕（1858年6月）起算。其设国务会议、法典、国王之治安法官、警察、旗帜与报纸《特霍基奥伊》，统治曼加塔菲里溪界线（奥卡蒂）以内之怀卡托毛利土地；入侵怀卡托（1863年7月）与奥拉卡乌之败（1864年4月）后，国王塔菲奥与马尼亚波托部据守国王领地（罗赫波泰），于普尼乌河另立奥卡蒂，殖民地法律不及，欧洲人擅入者有杀身之险。1881年终（有争议：该运动从未主张对外主权）：塔菲奥于1881年7月11日在亚历山德拉（皮龙吉亚）向驻地治安法官放下武器，国王领地随即开放测量与铁路（1883—1885年）。毛利君主制作为非宪制机构延续至今（图朗加瓦埃瓦埃）。'),
                (T_A[0] + 'contemporary records from 1858 (Te Hokioi, the colonial government\'s papers).', T_A[1] + '自1858年起之同时代记载（《特霍基奥伊》、殖民地政府文件）。')),
          [P(1858, 1863, 'Kingdom at Ngāruawāhia', '恩加鲁阿瓦希亚之王国',
             'Short phase: the King\'s government at Ngāruawāhia before the war has a character of its own (§1a Ph5 rare short phase), ended by the loss of the Waikato. From the coronation of Pōtatau (1858): the council and laws of the King, the election of Tāwhiao (1860), the Kingite support for Te Āti Awa in the First Taranaki War, until the Invasion of the Waikato (1863).',
             '短阶段：战前恩加鲁阿瓦希亚之国王政府自成一期（§1a Ph5罕见短阶段），以失去怀卡托而终。自波塔陶加冕（1858年）起：国王之会议与法律，塔菲奥当选（1860年），王党支援第一次塔拉纳基战争中之特阿蒂阿瓦部，至入侵怀卡托（1863年）止。'),
           P(1863, 1881, 'Rohe Pōtae behind the aukati', '奥卡蒂之后之国王领地',
             'From the Invasion of the Waikato (1863): the defeats at Rangiriri and Ōrākau, the confiscation of the Waikato, the King\'s government in the Rohe Pōtae behind the aukati, Tāwhiao\'s Pai Mārire faith as Tariao (1878), until his submission at Pirongia (1881).',
             '自入侵怀卡托（1863年）起：兰吉里里与奥拉卡乌之败，怀卡托土地被没收，国王政府据守奥卡蒂之后之国王领地，塔菲奥奉派马里雷教为塔里奥（1878年），至其在皮龙吉亚归顺（1881年）止。')],
          'enwiki;teara_kingitanga', 'S3-G03-B3 (S150): S147 C056 added under R3 a', region=POL)

# --- Cakaudrove (D1 a)
CAK = None
if A1:
    CAK = add('cak', {'evidence_tier': 'A', 'present_day_codes': 'FJI', 'name_en': 'Cakaudrove', 'name_zh': '卡考德罗韦', 'founder_en': 'Yavala', 'founder_zh': '亚瓦拉'},
              SPAN1(1829, 1871, 'circa', 'probable', 'enwiki;worldstatesmen_fiji;fijitimes_bau',
                    ('S3-G03-B3 (S150), S147 C043 (R1 a, S150 D1 a): the kingdom of the Tui Cakau, ruling Taveuni and south-eastern Vanua Levu from Somosomo through subordinate chiefs, with Vanua Balavu and other islands as tributaries (enwiki: "effectively an independent state until 1865"). Counted from c. 1829, the accession of Yavala, the first Tui Cakau with a dated reign (the earlier holders are undated); WorldStatesmen counts Cakaudrove from 1829. Tuikilakila (1845–1854) fought Bau (1846) and gave Vanua Balavu to Maʻafu (1850); Cakaudrove joined the Confederacy of Independent Kingdoms of Viti (1865) and Maʻafu\'s Tovata confederation (1867), whose common institutions did not last (S150: neither is a polity). Ends 1871 with its entry into the Kingdom of Fiji. ',
                     'S3-G03-B3（S150），S147 C043（R1 a，S150 D1 a）：图伊萨考之王国，自索莫索莫经属下酋长统治塔韦乌尼与瓦努阿岛东南部，瓦努阿巴拉武等岛为其附庸（英文维基：“至1865年实为独立国家”）。约自1829年亚瓦拉即位起算，其为首位在位有年代之图伊萨考（此前诸任无年代）；WorldStatesmen自1829年计卡考德罗韦。图伊基拉基拉（1845—1854年）与包岛交战（1846年），并将瓦努阿巴拉武赠予马阿富（1850年）；卡考德罗韦加入维提独立诸王国邦联（1865年）与马阿富之托瓦塔联盟（1867年），二者之共同机构皆未持久（S150：均非政权）。1871年加入斐济王国而终。'),
                    (T_A[0] + 'contemporary records from the 1830s (the Wesleyan mission at Somosomo from 1839; Wilkes, 1840), inside the first half of the polity\'s years.', T_A[1] + '自19世纪30年代起之同时代记载（1839年起索莫索莫之卫斯理会传教团；威尔克斯，1840年），在本政权年代之前半段内。')),
              [P(1829, 1854, 'Somosomo under Yavala and Tuikilakila', '亚瓦拉与图伊基拉基拉时之索莫索莫',
                 'From the accession of Yavala (c. 1829): the war capital of Somosomo, the Wesleyan mission (1839) and Wilkes\'s visit (1840), the reign of Tuikilakila from 1845 and the war with Bau (1846), until his death (1854).',
                 '自亚瓦拉即位（约1829年）起：战都索莫索莫，卫斯理会传教团（1839年）与威尔克斯来访（1840年），1845年起图伊基拉基拉之治与对包岛之战（1846年），至其去世（1854年）止。'),
               P(1854, 1871, 'Cakaudrove beside Maʻafu', '马阿富之侧之卡考德罗韦',
                 'From the accession of Raivalita (1854): the alliance with Maʻafu and the war against Macuata, the cotton planters on Taveuni, the reign of Golea (from 1862), the Confederacy of Viti (1865) and the Tovata (1867), until the Kingdom of Fiji (1871).',
                 '自赖瓦利塔即位（1854年）起：与马阿富结盟并攻马夸塔，塔韦乌尼之棉花种植园主，戈莱阿之治（1862年起），维提邦联（1865年）与托瓦塔（1867年），至斐济王国（1871年）止。')],
              'enwiki;worldstatesmen_fiji', 'S3-G03-B3 (S150): S147 C043 added under R1 a (D1 a)')

# --- Rewa (D2 b)
REW = None
if not A2:
    REW = add('rew', {'evidence_tier': 'A', 'present_day_codes': 'FJI', 'name_en': 'Rewa', 'name_zh': '雷瓦', 'founder_en': 'Tabaivalu', 'founder_zh': '塔拜瓦卢'},
              SPAN1(1825, 1859, 'circa', 'disputed', 'enwiki;worldstatesmen_fiji;maa_fiji;fijitimes_bau',
                    ('S3-G03-B3 (S150), S147 C042 (R1 a, S150 D2 b): the kingdom of the Roko Tui Dreketi, head of the Burebasaga confederacy, ruling the Rewa delta from Lomanikoro with Kadavu and the south coast of Viti Levu as dependencies. Counted from c. 1825, the accession of Roko Tabaivalu, the first holder dated in the lists (WorldStatesmen counts Rewa from 1825). The title was contested in 1839–1845; Bau sacked Rewa (1845) and the war lasted to Qaraniqio\'s death (1855). Ends 1859 (disputed): the chiefs of Rewa acknowledged Cakobau as supreme ruler (12 December 1859; I5 V3). ',
                     'S3-G03-B3（S150），S147 C042（R1 a，S150 D2 b）：罗科图伊德雷凯蒂之王国，布雷巴萨加联盟之首，自洛马尼科罗统治雷瓦三角洲，以卡达武及维提岛南岸为属地。约自1825年罗科·塔拜瓦卢即位起算，其为列表中首位有年代者（WorldStatesmen自1825年计雷瓦）。1839—1845年其位有争；包岛焚掠雷瓦（1845年），战事延至卡拉尼基奥去世（1855年）。1859年终（有争议）：雷瓦诸酋承认萨空鲍为最高统治者（1859年12月12日；I5 V3）。'),
                    (T_A[0] + 'contemporary records from the 1830s (the Wesleyan mission at Rewa from 1839).', T_A[1] + '自19世纪30年代起之同时代记载（1839年起雷瓦之卫斯理会传教团）。')),
              [P(1825, 1845, 'Rewa under Tabaivalu and the contested succession', '塔拜瓦卢时之雷瓦与继位之争',
                 'From the accession of Tabaivalu (c. 1825): the Burebasaga confederacy, the contested succession of 1839, the reign of Banuve, until the sack of Rewa by Bau (1845).',
                 '自塔拜瓦卢即位（约1825年）起：布雷巴萨加联盟，1839年继位之争，巴努韦之治，至包岛焚掠雷瓦（1845年）止。'),
               P(1845, 1859, 'War with Bau', '与包岛之战',
                 'From the sack of Rewa (1845): the reigns of Cokanauto and Qaraniqio, the war with Bau to 1855, until the acknowledgement of Cakobau (1859).',
                 '自雷瓦被焚掠（1845年）起：科卡瑙托与卡拉尼基奥之治，与包岛之战至1855年，至承认萨空鲍（1859年）止。')],
              'enwiki;worldstatesmen_fiji', 'S3-G03-B3 (S150): S147 C042 added under D2 b')
NEW = [x for x in (BAU, KIN, CAK, REW) if x]
B3 = list(LEGACY8) + NEW

# ------------------------------------------------------------------ 2. names and polity fields
NAMES = [(BAU, 'alternative', 'Kingdom of Bau', '包王国', '', '', 'Name in European sources; Cakobau\'s style from 1867', '欧洲文献中之名称；1867年起萨空鲍之称号'),
         (KIN, 'alternative', 'Māori King movement', '毛利王运动', '', '', 'Name of the movement in English', '该运动之英文名称'),
         (KIN, 'alternative', 'Rohe Pōtae', '罗赫波泰', '1864', '1881', 'The King Country, the territory behind the aukati', '国王领地，奥卡蒂以内之地'),
         (KOF, 'alternative', 'Kingdom of Viti', '维提王国', '', '', 'Matanitu o Viti', '马塔尼图奥维提'),
         (FJR, 'alternative', 'Dominion of Fiji', '斐济自治领', '', '', 'Name in some references for the realm of 1970–1987', '部分文献对1970—1987年英联邦王国之称'),
         (PNG, 'alternative', 'Papua New Guinea', '巴布亚新几内亚', '', '', 'Short form', '简称'),
         (VUT, 'alternative', 'Vanuatu', '瓦努阿图', '', '', 'Short form', '简称'),
         (AUS, 'alternative', 'Australia', '澳大利亚', '', '', 'Short form', '简称')]
if CAK:
    NAMES.append((CAK, 'alternative', 'Somosomo', '索莫索莫', '', '', 'Name in early European sources, after the chiefly village', '早期欧洲文献中之名称，得自酋长村'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
for pid, en_, q in [(KOF, 'Kingdom of Fiji', 'Q17515160'), (FJR, 'Dominion of Fiji', 'Q5291089'), (RFJ, 'Fiji', 'Q712'), (PNG, 'Papua New Guinea', 'Q691'),
                    (SLB, 'Solomon Islands', 'Q685'), (VUT, 'Vanuatu', 'Q686'), (AUS, 'Australia', 'Q408'), (NZL, 'New Zealand', 'Q664')]:
    d.set_polity(pid, enwiki=en_, wikidata=q, source=W)
d.set_polity(AUS, founder_en='John Curtin', founder_zh='约翰·柯廷', source=W)
d.set_polity(NZL, founder_en='Peter Fraser', founder_zh='彼得·弗雷泽', source=W)

# ------------------------------------------------------------------ 3. spans (notes restated; nominal years in the standard form)
d.set_span(KOF, 1, source='enwiki;britannica_fiji;worldstatesmen_fiji',
           note_en='S3-G03-B3 (S150): the Kingdom of Fiji (Matanitu o Viti), the first government of all Fiji except Rotuma, proclaimed on 5 June 1871 with Seru Epenisa Cakobau, Vunivalu of Bau, as king, under a constitution with a cabinet and a legislature (first met at Levuka, November 1871) dominated by European settlers; it united Bau, Maʻafu\'s Lau and the other states (Bau ends 1871, §3.1 R1). Debt and unrest led Cakobau to offer cession (1872, final offer 21 March 1874). Ends 1874: Cakobau, Maʻafu and the senior chiefs signed the Deed of Cession to the United Kingdom on 10 October 1874 (Cliopatria\'s end, 1876, is two years late). Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='S3-G03-B3（S150）：斐济王国（马塔尼图奥维提），首个统辖除罗图马外全斐济之政府，1871年6月5日宣告成立，以包岛瓦尼瓦卢塞鲁·埃佩尼萨·萨空鲍为王，依宪法设内阁与立法会（1871年11月首次于莱武卡开会），由欧洲移民主导；其合包岛、马阿富之劳群岛及其他诸国为一（包岛1871年终，§3.1 R1）。债务与动乱使萨空鲍提出割让（1872年，最终提议于1874年3月21日）。1874年终：萨空鲍、马阿富与诸高级酋长于1874年10月10日签署向英国割让之《割让契约》（Cliopatria之终年1876年晚二年）。证据等级A（I4 v1.24）：全程有同时代记载。')
d.set_span(FJR, 1, source=W,
           note_en='S3-G03-B3 (S150): Fiji as a Commonwealth realm from independence (10 October 1970), with Elizabeth II as Queen of Fiji, a Governor-General and a prime minister responsible to Parliament; Ratu Sir Kamisese Mara\'s Alliance governed until the election of April 1987. Ends 1987: after the coups of 14 May and 25 September 1987 Sitiveni Rabuka abrogated the constitution and proclaimed a republic on 7 October 1987 (realm → republic, R1, S57). One phase: no change of government type or comparable turning point before the coups. Evidence tier A.',
           note_zh='S3-G03-B3（S150）：斐济，自独立（1970年10月10日）起为英联邦王国，以伊丽莎白二世为斐济女王，设总督与向议会负责之总理；卡米塞塞·马拉之联盟党执政至1987年4月大选。1987年终：1987年5月14日与9月25日两次政变后，西蒂韦尼·兰布卡废除宪法，于1987年10月7日宣布共和（英联邦王国→共和国，R1，S57）。一个阶段：政变以前无政体变更或相当之转折点。证据等级A。')
d.set_span(RFJ, 1, source=W,
           note_en='S3-G03-B3 (S150): the Republic of Fiji from its proclamation by Rabuka\'s interim military government (7 October 1987); President Ratu Sir Penaia Ganilau and an appointed interim government under Ratu Mara from 5 December 1987; the constitution of 1990 reserved the premiership and a majority of seats for indigenous Fijians; Republic of the Fiji Islands 1998–2011 (constitution of 1997). The coup of George Speight (May 2000), the military coup of Frank Bainimarama (5 December 2006), the abrogation of the 1997 constitution (2009) and the constitution of 2013 with the election of 2014 are phases (a republic continues through coups, v1.9). President Ratu Naiqama Lalabalavu since November 2024; Prime Minister Sitiveni Rabuka since December 2022 (general election due by February 2027). Evidence tier A.',
           note_zh='S3-G03-B3（S150）：斐济共和国，自兰布卡之临时军政府宣告成立（1987年10月7日）起；1987年12月5日起佩奈亚·加尼劳任总统，马拉领导委任之临时政府；1990年宪法将总理之职与多数议席保留给斐济原住民；1998—2011年称斐济群岛共和国（1997年宪法）。乔治·斯佩特之政变（2000年5月）、弗兰克·姆拜尼马拉马之军事政变（2006年12月5日）、1997年宪法之废除（2009年）及2013年宪法与2014年大选为阶段分界（共和国历政变而延续，v1.9）。2024年11月起总统为奈卡马·拉拉巴拉武；2022年12月起总理为西蒂韦尼·兰布卡（大选须于2027年2月前举行）。证据等级A。')
for pid, en, zh in [
        (PNG, 'S3-G03-B3 (S150): the Independent State of Papua New Guinea from independence (16 September 1975), a Commonwealth realm with a Governor-General elected by Parliament and a prime minister responsible to it. The Bougainville conflict (1988–1998) and the period after the ceasefire are phases; the Bougainville Interim Government (1990–1997) is recorded, not a polity (R4 a, S150). Prime Minister James Marape since 2019; Governor-General Sir Bob Dadae since 2017. Evidence tier A.',
         'S3-G03-B3（S150）：巴布亚新几内亚独立国，自独立（1975年9月16日）起，为英联邦王国，总督由议会选举，总理向议会负责。布干维尔冲突（1988—1998年）及停火以后为阶段；布干维尔临时政府（1990—1997年）记为排除项，非政权（R4 a，S150）。2019年起总理为詹姆斯·马拉佩；2017年起总督为鲍勃·达达埃。证据等级A。'),
        (SLB, 'S3-G03-B3 (S150): Solomon Islands from independence (7 July 1978), a Commonwealth realm with a Governor-General elected by Parliament and a prime minister responsible to it. The ethnic tensions and the coup of 2000 (1998–2003), the Regional Assistance Mission (RAMSI, 2003–2017) and the period after it are phases. Prime Minister Matthew Wale since 15 May 2026; Governor-General Sir David Tiva Kapu since July 2024. Evidence tier A.',
         'S3-G03-B3（S150）：所罗门群岛，自独立（1978年7月7日）起，为英联邦王国，总督由议会选举，总理向议会负责。族群冲突与2000年政变（1998—2003年）、地区援助团（RAMSI，2003—2017年）及其后为阶段。2026年5月15日起总理为马修·瓦莱；2024年7月起总督为戴维·蒂瓦·卡普。证据等级A。'),
        (VUT, 'S3-G03-B3 (S150): the Republic of Vanuatu from independence (30 July 1980), ending the Anglo-French condominium of the New Hebrides; a parliamentary republic with a president elected by an electoral college. The Santo rebellion (Republic of Vemerana, 1980) was suppressed within months (recorded, i3). The fall of Walter Lini (1991) and the bribery convictions and Cyclone Pam of 2015 are phases. President Nikenike Vurobaravu since 2022; Prime Minister Jotham Napat since February 2025. Evidence tier A.',
         'S3-G03-B3（S150）：瓦努阿图共和国，自独立（1980年7月30日）、英法共管之新赫布里底终止起；议会共和制，总统由选举团选出。桑托岛叛乱（韦梅拉纳共和国，1980年）数月内平定（记为排除项，i3）。沃尔特·利尼下台（1991年）与2015年之贿赂案定罪及帕姆飓风为阶段分界。2022年起总统为尼基尼克·武罗巴拉武；2025年2月起总理为约瑟姆·纳帕特。证据等级A。'),
        (AUS, 'S3-G03-B3 (S150): the Commonwealth of Australia from the Statute of Westminster Adoption Act (assent 9 October 1942), which adopted the Statute with effect backdated to 3 September 1939 (I2 v1.22 T1, S62; the year of adoption, S62 D3 a). Nominal start: 1901 (federation, 1 January 1901). Before adoption, Britain\'s declaration of war bound Australia in 1914, and in September 1939 Menzies announced that Australia was at war as a consequence of Britain\'s declaration; the dominion of 1901–1942 is an administrations row (W10). The Australia Act (1986) ended the remaining British legal links. Prime Minister Anthony Albanese since 2022; Governor-General Sam Mostyn since July 2024. Evidence tier A.',
         'S3-G03-B3（S150）：澳大利亚联邦，自《威斯敏斯特法令采纳法》（1942年10月9日御准）起，该法采纳该法令并追溯至1939年9月3日生效（I2 v1.22 T1，S62；以采纳之年为准，S62 D3 a）。名义起始：1901年（联邦成立，1901年1月1日）。采纳以前，1914年英国宣战即约束澳大利亚，1939年9月孟席斯宣布澳大利亚因英国宣战而处于战争状态；1901—1942年之自治领记为行政区划行（W10）。《澳大利亚法》（1986年）终止其余与英国之法律联系。2022年起总理为安东尼·阿尔巴尼斯；2024年7月起总督为萨姆·莫斯廷。证据等级A。'),
        (NZL, 'S3-G03-B3 (S150): New Zealand from the Statute of Westminster Adoption Act (25 November 1947) (I2 v1.22 T1, S62). Nominal start: 1907 (dominion status, 26 September 1907). Before adoption New Zealand already declared war on Germany itself (3 September 1939) and was a founding member of the United Nations (1945); the legal date is used for all dominions (S62). The colony (1841–1907) and the dominion (1907–1947) are administrations rows (W10). Governor-General Dame Cindy Kiro since 2021 (term extended to 31 March 2027); Prime Minister Christopher Luxon since 2023, leading a caretaker government after the inconclusive general election of 7 November 2026 (final results due 27 November). Evidence tier A.',
         'S3-G03-B3（S150）：新西兰，自《威斯敏斯特法令采纳法》（1947年11月25日）起（I2 v1.22 T1，S62）。名义起始：1907年（自治领地位，1907年9月26日）。采纳以前，新西兰已自行对德宣战（1939年9月3日）并为联合国创始会员国（1945年）；所有自治领皆用法定日期（S62）。殖民地（1841—1907年）与自治领（1907—1947年）记为行政区划行（W10）。2021年起总督为辛迪·基罗（任期延至2027年3月31日）；2023年起总理为克里斯托弗·拉克森，2026年11月7日大选结果未定后领导看守政府（最终结果定于11月27日公布）。证据等级A。')]:
    d.set_span(pid, 1, source=W if pid != NZL else 'enwiki;nz_election_2026', note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
rp(KOF, [P(1871, 1874, 'Kingdom of Viti', '维提王国',
           'The whole polity: from the proclamation of the kingdom (1871): the settler cabinets of Sydney Burt and George Austin Woods, the Legislative Assembly at Levuka, the debts and the labour trade, until the Deed of Cession (1874).',
           '全政权：自王国宣告成立（1871年）起：悉尼·伯特与乔治·奥斯汀·伍兹之移民内阁，莱武卡之立法会，债务与劳工贸易，至《割让契约》（1874年）止。')])
rp(FJR, [P(1970, 1987, 'Fiji under the Alliance', '联盟党时期之斐济',
           'The whole polity: from independence (1970): the governments of Ratu Mara, sugar and tourism, UN peacekeeping in Lebanon (from 1978), the Labour–NFP coalition of Timoci Bavadra (April 1987), until the coups of 1987.',
           '全政权：自独立（1970年）起：马拉之政府，制糖与旅游，参与黎巴嫩之联合国维和（1978年起），蒂莫西·巴瓦德拉之工党—民族联合党联合政府（1987年4月），至1987年政变止。')])
rp(RFJ, [P(1987, 1992, 'Interim government after the coups', '政变后之临时政府',
           'Short phase: a mandatory boundary (a change of government type, 1992). From the proclamation of the republic (1987): the interim governments of Ratu Mara under President Ganilau, the emigration of Indo-Fijians and the constitution of 1990, until the election of 1992.',
           '短阶段：强制分界（政体变更，1992年）。自宣告共和（1987年）起：加尼劳总统之下马拉之临时政府，印度裔斐济人外移与1990年宪法，至1992年大选止。'),
         P(1992, 2000, 'Parliamentary republic under Rabuka and Chaudhry', '兰布卡与乔杜里时期之议会共和国',
           'Short phase: it opens at a mandatory boundary (a change of government type, 1992) and ends with the coup of 2000. From the election of 1992: the governments of Sitiveni Rabuka, the constitution of 1997, the election of Mahendra Chaudhry as the first Indo-Fijian prime minister (1999), until the coup of 2000.',
           '短阶段：始于强制分界（政体变更，1992年），终于2000年政变。自1992年大选起：西蒂韦尼·兰布卡之政府，1997年宪法，马亨德拉·乔杜里当选首位印度裔总理（1999年），至2000年政变止。'),
         P(2000, 2006, 'From the coup of 2000 to the coup of 2006', '自2000年政变至2006年政变',
           'Short phase: a mandatory boundary (a change of government type, 2006). From the coup of George Speight (May 2000): martial law and the interim government, the governments of Laisenia Qarase, until the military coup of December 2006.',
           '短阶段：强制分界（政体变更，2006年）。自乔治·斯佩特之政变（2000年5月）起：戒严与临时政府，莱塞尼亚·卡拉塞之政府，至2006年12月军事政变止。'),
         P(2006, 2014, 'Military government of Bainimarama', '姆拜尼马拉马之军政府',
           'Short phase: a mandatory boundary (a change of government type). From the military coup (December 2006): the interim government of Frank Bainimarama, the abrogation of the 1997 constitution (2009), the suspension from the Commonwealth and the constitution of 2013, until the election of 2014.',
           '短阶段：强制分界（政体变更）。自军事政变（2006年12月）起：弗兰克·姆拜尼马拉马之临时政府，废除1997年宪法（2009年），被暂停英联邦成员资格与2013年宪法，至2014年大选止。'),
         P(2014, '', 'Republic under the constitution of 2013', '2013年宪法下之共和国',
           'From the election of 2014: the elected governments of Bainimarama, Fiji\'s Olympic rugby sevens titles (2016, 2021), Cyclone Winston (2016), the change of government to Sitiveni Rabuka (2022) and the presidency of Ratu Naiqama Lalabalavu.',
           '自2014年大选起：姆拜尼马拉马之民选政府，斐济奥运七人制橄榄球夺冠（2016、2021年），温斯顿飓风（2016年），政权移交西蒂韦尼·兰布卡（2022年）与奈卡马·拉拉巴拉武之总统任期。')])
rp(PNG, [P(1975, 1988, 'From independence to the Bougainville conflict', '自独立至布干维尔冲突',
           'From independence (1975): the governments of Michael Somare, Julius Chan and Paias Wingti, the Panguna copper mine as the main source of revenue, until the outbreak of the Bougainville conflict (1988).',
           '自独立（1975年）起：迈克尔·索马雷、陈仲民与佩亚斯·温蒂之政府，潘古纳铜矿为主要财源，至布干维尔冲突爆发（1988年）止。'),
         P(1988, 1998, 'Bougainville conflict', '布干维尔冲突',
           'From the outbreak of the Bougainville conflict (1988): the closure of Panguna (1989), the blockade of Bougainville, the Sandline affair and the fall of Julius Chan (1997), until the ceasefire of the Lincoln Agreement (1998).',
           '自布干维尔冲突爆发（1988年）起：潘古纳关闭（1989年），封锁布干维尔，桑德莱恩事件与陈仲民下台（1997年），至《林肯协议》停火（1998年）止。'),
         P(1998, '', 'Since the Bougainville ceasefire', '布干维尔停火以来',
           'From the ceasefire of the Lincoln Agreement (1998): the Bougainville Peace Agreement (2001) and the autonomous government (2005), the constitutional crisis of 2011, the PNG LNG project (exports from 2014), the governments of Peter O\'Neill and James Marape, and the Bougainville independence referendum (2019).',
           '自《林肯协议》停火（1998年）起：《布干维尔和平协议》（2001年）与自治政府（2005年），2011年宪政危机，巴新液化天然气项目（2014年起出口），彼得·奥尼尔与詹姆斯·马拉佩之政府，及布干维尔独立公投（2019年）。')])
rp(SLB, [P(1978, 1998, 'From independence to the ethnic tensions', '自独立至族群冲突',
           'From independence (1978): the governments of Peter Kenilorea and Solomon Mamaloni, logging and fisheries, until the outbreak of the ethnic tensions on Guadalcanal (1998).',
           '自独立（1978年）起：彼得·凯尼洛雷亚与所罗门·马马洛尼之政府，伐木与渔业，至瓜达尔卡纳尔岛族群冲突爆发（1998年）止。'),
         P(1998, 2003, 'Ethnic tensions and the coup of 2000', '族群冲突与2000年政变',
           'Short phase: a civil conflict that suspended normal government (§1a Ph3, Ph5 rare short phase). From the outbreak of the tensions between the Isatabu Freedom Movement and the Malaita Eagle Force (1998): the coup of June 2000, the Townsville Peace Agreement (2000) and the collapse of state finances, until the arrival of RAMSI (2003).',
           '短阶段：中止正常施政之内乱（§1a Ph3，Ph5罕见短阶段）。自伊萨塔布自由运动与马莱塔之鹰部队冲突爆发（1998年）起：2000年6月政变，《汤斯维尔和平协议》（2000年）与国家财政崩溃，至RAMSI抵达（2003年）止。'),
         P(2003, 2017, 'Regional Assistance Mission', '地区援助团时期',
           'From the arrival of the Regional Assistance Mission to Solomon Islands (2003): the restoration of policing and finances under Australian-led administration, the Honiara riots of 2006, until the end of RAMSI (2017).',
           '自所罗门群岛地区援助团抵达（2003年）起：在澳大利亚主导之管理下恢复警务与财政，2006年霍尼亚拉骚乱，至RAMSI结束（2017年）止。'),
         P(2017, '', 'Since RAMSI', 'RAMSI以来',
           'From the end of RAMSI (2017): the switch of recognition to the People\'s Republic of China (2019), the Honiara unrest of 2021 and the security agreement with China (2022), the Pacific Games (2023), and the governments of Manasseh Sogavare, Jeremiah Manele and Matthew Wale.',
           '自RAMSI结束（2017年）起：改承认中华人民共和国（2019年），2021年霍尼亚拉动乱与同中国之安全协议（2022年），太平洋运动会（2023年），及马纳西·索加瓦雷、杰里迈亚·马内莱与马修·瓦莱之政府。')])
rp(VUT, [P(1980, 1991, 'Vanuaʻaku Pati government of Walter Lini', '沃尔特·利尼之瓦努阿库党政府',
           'From independence (1980): the suppression of the Santo rebellion with Papua New Guinean troops, the non-aligned foreign policy of Walter Lini, the attempted dismissal of Lini by President Sokomanu (1988), until Lini\'s fall in a vote of no confidence (1991).',
           '自独立（1980年）起：借巴新军队平定桑托岛叛乱，沃尔特·利尼之不结盟外交，索科马努总统企图免去利尼（1988年），至利尼于不信任投票中下台（1991年）止。'),
         P(1991, 2015, 'Coalition governments', '联合政府时期',
           'From the fall of Lini (1991): coalition governments of the Union of Moderate Parties and the Vanuaʻaku Pati, frequent votes of no confidence, the Comprehensive Reform Programme (1997), until the conviction of fourteen members of Parliament for bribery and Cyclone Pam (2015).',
           '自利尼下台（1991年）起：温和党联盟与瓦努阿库党之联合政府，频繁之不信任投票，全面改革计划（1997年），至十四名议员以贿赂罪定罪与帕姆飓风（2015年）止。'),
         P(2015, '', 'Since 2015', '2015年以来',
           'From the bribery convictions and Cyclone Pam (2015): the reconstruction, the governments of Charlot Salwai and Bob Loughman, the cyclones and earthquakes of 2023–2024, and the constitutional amendments on party discipline (2024).',
           '自贿赂案定罪与帕姆飓风（2015年）起：灾后重建，夏洛特·萨尔瓦伊与鲍勃·洛夫曼之政府，2023—2024年之飓风与地震，及关于政党纪律之宪法修正（2024年）。')])
rp(AUS, [P(1942, 1972, 'From the war to the end of the Coalition era', '自战争至联盟党时代之终',
           'From the adoption of the Statute of Westminster (1942): the Pacific War under Curtin, Chifley\'s post-war reconstruction and immigration programme, the Coalition governments of Menzies and his successors, ANZUS (1951) and the war in Vietnam, until the federal election of 1972.',
           '自采纳《威斯敏斯特法令》（1942年）起：柯廷时期之太平洋战争，奇夫利之战后重建与移民计划，孟席斯及其继任者之联盟党政府，《澳新美同盟条约》（1951年）与越南战争，至1972年联邦大选止。'),
         P(1972, 1983, 'Whitlam and Fraser', '惠特拉姆与弗雷泽时期',
           'From the federal election of 1972: the Whitlam government\'s reforms, the end of the White Australia policy and the dismissal of 1975, the Fraser government and stagflation, until the federal election of 1983.',
           '自1972年联邦大选起：惠特拉姆政府之改革，白澳政策之终结与1975年罢免事件，弗雷泽政府与滞胀，至1983年联邦大选止。'),
         P(1983, 1996, 'Hawke and Keating reforms', '霍克与基廷之改革',
           'From the federal election of 1983: the floating of the dollar, the Accord with the unions and deregulation, the Australia Act (1986), native title after the Mabo decision (1992), until the federal election of 1996.',
           '自1983年联邦大选起：澳元自由浮动，与工会之《协议》及放松管制，《澳大利亚法》（1986年），马博案（1992年）后之原住民土地权，至1996年联邦大选止。'),
         P(1996, 2007, 'Howard government', '霍华德政府时期',
           'From the federal election of 1996: the gun laws after Port Arthur, the republic referendum (1999), the East Timor intervention (1999), the GST (2000) and the mining boom, until the federal election of 2007.',
           '自1996年联邦大选起：亚瑟港惨案后之枪支法，共和公投（1999年），东帝汶干预（1999年），商品服务税（2000年）与矿业繁荣，至2007年联邦大选止。'),
         P(2007, '', 'Since 2007', '2007年以来',
           'From the federal election of 2007: the apology to the Stolen Generations (2008), the avoidance of recession in the global financial crisis, frequent changes of prime minister, AUKUS (2021), and the governments of Anthony Albanese.',
           '自2007年联邦大选起：向“被偷走的一代”道歉（2008年），全球金融危机中避免衰退，总理频繁更替，奥库斯（2021年），及安东尼·阿尔巴尼斯之政府。')])
rp(NZL, [P(1947, 1984, 'Welfare state and protected economy', '福利国家与保护经济',
           'From the adoption of the Statute of Westminster (1947): the farm exports to Britain and the protected economy, ANZUS (1951) and the governments of Holland, Holyoake, Kirk and Muldoon, the shock of Britain\'s entry into the European Communities (1973), until the snap election of 1984.',
           '自采纳《威斯敏斯特法令》（1947年）起：输英农产品与受保护之经济，《澳新美同盟条约》（1951年）及霍兰德、霍利奥克、柯克与马尔登之政府，英国加入欧洲共同体之冲击（1973年），至1984年提前大选止。'),
         P(1984, 1996, 'Economic reform and the nuclear-free policy', '经济改革与无核政策',
           'From the snap election of 1984: the deregulation of the Fourth Labour Government (Rogernomics), the nuclear-free policy and the sinking of the Rainbow Warrior (1985), the Māori Language Act (1987), the National governments of Jim Bolger, until the first election under mixed-member proportional representation (1996).',
           '自1984年提前大选起：第四届工党政府之放松管制（“罗杰经济学”），无核政策与“彩虹勇士号”被炸沉（1985年），《毛利语法》（1987年），吉姆·博尔杰之国家党政府，至首次混合比例代表制大选（1996年）止。'),
         P(1996, '', 'Since the first MMP election', '首次混合比例代表制大选以来',
           'From the first election under mixed-member proportional representation (1996): coalition governments of Helen Clark, John Key, Jacinda Ardern and Christopher Luxon, Treaty of Waitangi settlements, the Christchurch earthquakes (2011) and the mosque shootings (2019).',
           '自首次混合比例代表制大选（1996年）起：海伦·克拉克、约翰·基、杰辛达·阿德恩与克里斯托弗·拉克森之联合政府，怀唐伊条约和解，基督城地震（2011年）与清真寺枪击案（2019年）。')], src='enwiki')
for pid in NEW:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 5. RULERS (enwiki lists, checked row by row; Chinese names checked
#    against PRC usage where it differs from the legacy transliteration)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGACY8}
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
def X_(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src); USED.add(rid)
MON, HOG, HOS, REG, GG, RIV, EFF = 'monarch', 'head_of_government', 'head_of_state', 'regent', 'governor_general', 'rival_claimant', 'effective_ruler'
KING, QUEEN, PRES, PM, PREM, GGT = 'title.king', 'title.queen', 'title.president', 'title.prime_minister', 'title.premier', 'title.governor_general'
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def keep(rid, lst, x_en='', x_zh='', **kw):
    """Confirm a legacy row against the list read; only the fields given change."""
    r = row(rid)
    R(r['polity_id'], rid, kw.pop('en', r['name_en']), kw.pop('zh', r['name_zh']), kw.pop('s', r['start']), kw.pop('e', r['end']),
      kw.pop('title', r['title_id']), kw.pop('role', r['role']), sp=kw.pop('sp', r['start_precision']), ep=kw.pop('ep', r['end_precision']),
      cert=kw.pop('cert', r['certainty'] or 'certain'), acting=kw.pop('acting', r['is_acting'] == 'true'), alt_en=r['alt_name_en'], alt_zh=r['alt_name_zh'],
      x_en=x_en, x_zh=x_zh, lst=lst, src=kw.pop('src', W))
    assert not kw, kw

# --- Kingdom of Fiji
LKF = ('enwiki "Kingdom of Fiji", "Seru Epenisa Cakobau", "Sydney Burt"', '英文维基“斐济王国”“塞鲁·埃佩尼萨·萨空鲍”“悉尼·伯特”')
keep('R019101', LKF, 'proclaimed King of Fiji 5 June 1871; signed the Deed of Cession 10 October 1874', '1871年6月5日称斐济国王；1874年10月10日签署《割让契约》')
keep('R024218', LKF, 'first Premier of the Kingdom of Viti (1871–1872)', '维提王国首任总理（1871—1872年）')
keep('R024219', LKF, 'premier from 1872 (the legacy list; not in a list read)', '1872年起任总理（旧数据；所读列表未载）', cert='probable')
keep('R024220', LKF, 'acting premier in 1874, later Governor of Fiji (the legacy list; not in a list read)', '1874年代理总理，后任斐济总督（旧数据；所读列表未载）', cert='probable')
# --- Fiji realm (enwiki "Governor-General of Fiji", "Prime Minister of Fiji")
LFG = ('enwiki "Governor-General of Fiji" and "Prime Minister of Fiji"', '英文维基“斐济总督”及“斐济总理”')
keep('R022022', LFG, 'Queen of Fiji from independence (10 October 1970) to the proclamation of the republic (7 October 1987)', '自独立（1970年10月10日）至宣告共和（1987年10月7日）为斐济女王')
keep('R022026', LFG, 'prime minister 13 April – 14 May 1987, deposed in Rabuka\'s first coup', '1987年4月13日至5月14日任总理，于兰布卡第一次政变中被推翻')
keep('R022025', LFG, 'Governor-General 12 February 1983 – 6 October 1987, the last', '1983年2月12日至1987年10月6日任总督，末任')
# --- Republic of Fiji (enwiki "Prime Minister of Fiji", "President of Fiji")
LRF = ('enwiki "Prime Minister of Fiji" and "President of Fiji"', '英文维基“斐济总理”及“斐济总统”')
BZH = '弗兰克·姆拜尼马拉马'
keep('R024216', LRF, 'head of the interim military government 7 October – 5 December 1987', '1987年10月7日至12月5日任临时军政府首脑')
keep('R022742', LRF, 'interim prime minister appointed after the coup (4 July 2000 – 14 March 2001), then elected (row from 2001)', '政变后受任临时总理（2000年7月4日至2001年3月14日），其后当选（2001年起另行记录）')
keep('R022747', LRF, 'acting prime minister appointed by the military, 5 December 2006 – 4 January 2007', '2006年12月5日至2007年1月4日由军方任命之代理总理', acting=True)
keep('R022746', LRF, 'commander of the armed forces, head of the military regime 5 December 2006 – 4 January 2007', '武装部队司令，2006年12月5日至2007年1月4日任军政权首脑', zh=BZH)
keep('R024217', LRF, 'head of the military regime 29 May – 13 July 2000, after the Speight coup', '斯佩特政变后，2000年5月29日至7月13日任军政权首脑', zh=BZH)
keep('R022749', LRF, 'interim (acting) prime minister of the military government, 5 January 2007 – 22 September 2014', '军政府之临时（代理）总理，2007年1月5日至2014年9月22日', zh=BZH, e='2014', acting=True)
R(RFJ, '', 'Frank Bainimarama', BZH, 2014, 2022, PM, HOG, x_en='elected prime minister after the election of September 2014, to 24 December 2022', x_zh='2014年9月大选后当选总理，至2022年12月24日', lst=LRF)
# --- Papua New Guinea (enwiki "Governor-General of Papua New Guinea", "Prime Minister of Papua New Guinea")
LPG = ('enwiki "Governor-General of Papua New Guinea"', '英文维基“巴布亚新几内亚总督”')
LPP = ('enwiki "Prime Minister of Papua New Guinea"', '英文维基“巴布亚新几内亚总理”')
JC = '陈仲民'
keep('R022292', LPG, 'acting, 31 December 1989 – 27 February 1990 (Speaker)', '代理，1989年12月31日至1990年2月27日（议长）', acting=True)
keep('R022294', LPG, 'acting, 4 October – 18 November 1991 (Speaker)', '代理，1991年10月4日至11月18日（议长）', acting=True)
keep('R022304', LPG, 'acting, 21 November 2003 – 28 May 2004 (Speaker), while Parliament failed to elect a governor-general', '代理，2003年11月21日至2004年5月28日（议长），时议会未能选出总督', acting=True)
keep('R022305', LPG, 'acting, 28 May – 29 June 2004 (Speaker)', '代理，2004年5月28日至6月29日（议长）', acting=True)
X_('R022307', 'acting Governor-General for 7 days (13–20 December 2010): under a month, omitted (A.3); the legacy row ran to 2011')
keep('R022309', LPG, 'acting from 20 December 2010, Governor-General 25 February 2011 – 18 February 2017', '2010年12月20日起代理，2011年2月25日至2017年2月18日任总督', s='2010')
X_('R022311', 'acting Governor-General for 10 days (18–28 February 2017): under a month, omitted (A.3)')
keep('R022312', LPG, 'from 28 February 2017; re-elected 2023', '2017年2月28日起；2023年连任')
keep('R022286', LPP, '11 March 1980 – 2 August 1982', '1980年3月11日至1982年8月2日', zh=JC)
keep('R022297', LPP, '30 August 1994 – 27 March 1997, stood aside during the Sandline inquiry', '1994年8月30日至1997年3月27日，桑德莱恩事件调查期间暂退', zh=JC)
keep('R022299', LPP, '2 June – 22 July 1997', '1997年6月2日至7月22日', zh=JC)
keep('R022308', LPP, 'acting prime minister 13 December 2010 – 17 January 2011 and 4 April – 2 August 2011, during Somare\'s suspension and illness', '代理总理，2010年12月13日至2011年1月17日及2011年4月4日至8月2日，时索马雷停职及患病', acting=True)
keep('R022303', LPP, '5 August 2002 – 2 August 2011 (Parliament declared the office vacant in 2011)', '2002年8月5日至2011年8月2日（2011年议会宣布其职位出缺）')
# --- Solomon Islands (enwiki "Governor-General of Solomon Islands", "Prime Minister of Solomon Islands")
LSG = ('enwiki "Governor-General of Solomon Islands"', '英文维基“所罗门群岛总督”')
LSP = ('enwiki "Prime Minister of Solomon Islands"', '英文维基“所罗门群岛总理”')
keep('R022502', LSP, '2 May 2024 – 15 May 2026', '2024年5月2日至2026年5月15日', e='2026')
R(SLB, '', 'Matthew Wale', '马修·瓦莱', 2026, '', PM, HOG, x_en='from 15 May 2026 (Democratic Party)', x_zh='2026年5月15日起（民主党）', lst=LSP)
keep('R022490', LSP, 'prime minister 20 April – 4 May 2006, resigned before a vote of no confidence (not acting: kept, A.3)', '2006年4月20日至5月4日任总理，于不信任投票前辞职（非代理：保留，A.3）')
# --- Vanuatu (enwiki "President of Vanuatu", "Prime Minister of Vanuatu")
LVP = ('enwiki "President of Vanuatu"', '英文维基“瓦努阿图总统”')
LVM = ('enwiki "Prime Minister of Vanuatu"', '英文维基“瓦努阿图总理”')
X_('R022615', 'acting president for 20 days (17 February – 8 March 1984): under a month, omitted (A.3)')
R(VUT, '', 'Alfred Maseng', '阿尔弗雷德·马森', 1994, 1994, PRES, HOS, acting=True, x_en='acting president 30 January – 2 March 1994 (President of Parliament)', x_zh='代理总统，1994年1月30日至3月2日（议长）', lst=LVP)
keep('R022630', LVP, 'president 12 April – 11 May 2004; his election was annulled by the Supreme Court (his criminal conviction)', '2004年4月12日至5月11日任总统；最高法院以其曾受刑事定罪宣告其当选无效')
R(VUT, '', 'Roger Abiut', '罗杰·阿比乌特', 2004, 2004, PRES, HOS, acting=True, x_en='acting president 11 May – 28 July 2004 (President of Parliament); also 24 March – 12 April 2004 (under a month)', x_zh='代理总统，2004年5月11日至7月28日（议长）；另于2004年3月24日至4月12日（不足一月）', lst=LVP)
keep('R022618', LVM, 'acting prime minister 6 September – 16 December 1991, after Lini\'s fall', '利尼下台后之代理总理，1991年9月6日至12月16日', acting=True)
X_('R022619', 'no such tenure: Carlot Korman took office on 16 December 1991 (the next row); duplicate legacy row')
X_('R022620', 'no such tenure: Kalpokas acted only from September to December 1991 (R022618); duplicate legacy row')
keep('R022621', LVM, '16 December 1991 – 21 December 1995', '1991年12月16日至1995年12月21日', e='1995')
keep('R022623', LVM, '21 December 1995 – 23 February 1996 (vote of no confidence)', '1995年12月21日至1996年2月23日（不信任投票）', s='1995')
keep('R022634', LVM, '22 September 2008 – 2 December 2010; removed 27 November and reinstated 5 December 2009 (Vohor acting for 8 days, omitted)', '2008年9月22日至2010年12月2日；2009年11月27日被免、12月5日复职（沃霍尔代理8日，不录）', e='2010')
X_('R022639', 'acting prime minister for 10 days (16–26 June 2011): under a month, omitted (A.3)')
keep('R022637', LVM, '24 April – 13 May 2011, removed by the courts (not acting: kept, A.3)', '2011年4月24日至5月13日，为法院所免（非代理：保留，A.3）')
keep('R022650', LVM, '4 September – 6 October 2023 (not acting: kept, A.3)', '2023年9月4日至10月6日（非代理：保留，A.3）')
# --- Australia (enwiki "List of governors-general of Australia", "Prime Minister of Australia")
LAG = ('enwiki "List of governors-general of Australia"', '英文维基“澳大利亚总督列表”')
LAP = ('enwiki "Prime Minister of Australia" (list of prime ministers)', '英文维基“澳大利亚总理”（历任总理列表）')
keep('R019390', LAG, 'Governor-General from 23 January 1936 (Lord Gowrie); row clipped to the polity\'s start (1942)', '1936年1月23日起任总督（高里勋爵）；记录截于本政权之始（1942年）')
keep('R019391', ('enwiki "Monarchy of Australia"', '英文维基“澳大利亚君主制”'), 'King from 1936; row clipped to the polity\'s start (1942)', '1936年起为国王；记录截于本政权之始（1942年）')
keep('R019395', LAP, 'prime minister from 7 October 1941; died in office 5 July 1945; row clipped to the polity\'s start (1942)', '1941年10月7日起任总理；1945年7月5日在任内去世；记录截于本政权之始（1942年）')
keep('R019396', LAP, 'prime minister 6–13 July 1945 after Curtin\'s death (not acting: kept, A.3)', '柯廷去世后于1945年7月6日至13日任总理（非代理：保留，A.3）')
keep('R019407', LAP, 'prime minister 19 December 1967 – 10 January 1968 after Holt\'s disappearance (not acting: kept, A.3)', '霍尔特失踪后于1967年12月19日至1968年1月10日任总理（非代理：保留，A.3）')
# --- New Zealand (enwiki "List of governors-general of New Zealand", "Prime Minister of New Zealand")
LNG = ('enwiki "List of governors-general of New Zealand"', '英文维基“新西兰总督列表”')
LNP = ('enwiki "Prime Minister of New Zealand" (list of prime ministers)', '英文维基“新西兰总理”（历任总理列表）')
keep('R019554', ('enwiki "Monarchy of New Zealand"', '英文维基“新西兰君主制”'), 'King from 1936; row clipped to the polity\'s start (1947)', '1936年起为国王；记录截于本政权之始（1947年）')
keep('R019555', LNP, 'prime minister from 27 March 1940; row clipped to the polity\'s start (1947)', '1940年3月27日起任总理；记录截于本政权之始（1947年）')
keep('R019557', LNG, 'Governor-General from 17 June 1946; row clipped to the polity\'s start (1947)', '1946年6月17日起任总督；记录截于本政权之始（1947年）')
keep('R019593', LNP, 'from 27 November 2023; caretaker after the general election of 7 November 2026', '2023年11月27日起；2026年11月7日大选后为看守总理', zh='克里斯托弗·拉克森', src='enwiki;nz_election_2026')
# --- the remaining legacy rows: confirmed against the same lists (dates and titles unchanged)
LISTS = {KOF: LKF, FJR: LFG, RFJ: LRF, PNG: None, SLB: None, VUT: None, AUS: None, NZL: None}
def lst_for(r):
    pid, t = r['polity_id'], r['title_id']
    if pid == PNG:
        return LPG if r['role'] == GG else (LPP if r['role'] == HOG else ('enwiki "Monarchy of Papua New Guinea"', '英文维基“巴布亚新几内亚君主制”'))
    if pid == SLB:
        return LSG if r['role'] == GG else (LSP if r['role'] == HOG else ('enwiki "Monarchy of Solomon Islands"', '英文维基“所罗门群岛君主制”'))
    if pid == VUT:
        return LVP if r['role'] == HOS else LVM
    if pid == AUS:
        return LAG if r['role'] == GG else (LAP if r['role'] == HOG else ('enwiki "Monarchy of Australia"', '英文维基“澳大利亚君主制”'))
    if pid == NZL:
        return LNG if r['role'] == GG else (LNP if r['role'] == HOG else ('enwiki "Monarchy of New Zealand"', '英文维基“新西兰君主制”'))
    return LISTS[pid]
for rid in sorted(LEGACY - USED):
    r = row(rid)
    keep(rid, lst_for(r), 'dates and title checked', '年代与称号已核')
LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# --- Bau (enwiki "Vunivalu of Bau", "Tanoa Visawaqa", "Seru Epenisa Cakobau")
LBA = ('enwiki "Vunivalu of Bau"', '英文维基“包岛瓦尼瓦卢”')
VV = 'title.vunivalu'
if not A3:
    R(BAU, '', 'Banuve Baleivavalagi', '巴努韦·巴莱伊瓦瓦拉吉', 1770, 1803, VV, MON, cert='probable', x_en='second Vunivalu in the list; died February 1803', x_zh='列表中第二任瓦尼瓦卢；1803年2月卒', lst=LBA)
R(BAU, '', 'Naulivou Ramatenikutu', '瑙利沃·拉马特尼库图', 1808 if A3 else 1803, 1829, VV, MON, sp='circa' if A3 else '', cert='probable',
  x_en=('Vunivalu from 1803 (1791 in enwiki "Bau (island)"); row from the polity\'s start (c. 1808); died 1829 (1832 in enwiki "Tanoa Visawaqa")' if A3 else 'Vunivalu from 1803 (1791 in enwiki "Bau (island)"); died 1829 (1832 in enwiki "Tanoa Visawaqa")'),
  x_zh=('1803年起任瓦尼瓦卢（英文维基“包岛”作1791年）；记录始于本政权之始（约1808年）；1829年卒（英文维基“塔诺阿·维萨瓦卡”作1832年）' if A3 else '1803年起任瓦尼瓦卢（英文维基“包岛”作1791年）；1829年卒（英文维基“塔诺阿·维萨瓦卡”作1832年）'), lst=LBA)
R(BAU, '', 'Tanoa Visawaqa', '塔诺阿·维萨瓦卡', 1829, 1832, VV, MON, cert='probable', x_en='driven out by the Roko Tui Bau party (1832), took refuge at Somosomo', x_zh='为罗科图伊包派所逐（1832年），避居索莫索莫', lst=LBA)
R(BAU, '', 'Navuaka Komainaqaranikula', '纳武阿卡·科迈纳卡拉尼库拉', 1832, 1837, VV, MON, cert='probable', alt_en='Tui Veikoso', alt_zh='图伊韦伊科索', x_en='installed by the rebels led by Ratu Ravulo Vakayaliyalo and the Roko Tui Bau party; overthrown 1837', x_zh='由拉武洛·瓦卡亚利亚洛所率叛者与罗科图伊包派所立；1837年被推翻', lst=LBA)
R(BAU, '', 'Tanoa Visawaqa', '塔诺阿·维萨瓦卡', 1837, 1852, VV, MON, x_en='restored by his son Cakobau (1837); died 8 December 1852', x_zh='为其子萨空鲍复立（1837年）；1852年12月8日卒', lst=LBA)
R(BAU, '', 'Seru Epenisa Cakobau', '塞鲁·埃佩尼萨·萨空鲍', 1837, 1852, VV, EFF, cert='probable', x_en='de facto ruler of Bau from the restoration of his father (1837): led its wars and trade negotiations (enwiki "Tanoa Visawaqa")', x_zh='自其父复位（1837年）起为包岛实际统治者：主掌其战事与贸易谈判（英文维基“塔诺阿·维萨瓦卡”）', lst=LBA)
R(BAU, '', 'Seru Epenisa Cakobau', '塞鲁·埃佩尼萨·萨空鲍', 1852, 1871, VV, MON, x_en='Vunivalu from 8 December 1852; styled himself Tui Viti, King of Bau from 1867; King of Fiji 1871–1874 (P01034)', x_zh='1852年12月8日起任瓦尼瓦卢；自称图伊维提，1867年起称包王；1871—1874年为斐济国王（P01034）', lst=LBA)
# --- Kīngitanga (enwiki "Māori King movement", "Tāwhiao"; Te Ara)
LKI = ('enwiki "Māori King movement" and "Tāwhiao"; Te Ara "Kīngitanga"', '英文维基“毛利王运动”及“塔菲奥”；《特阿拉》“国王运动”')
R(KIN, '', 'Pōtatau Te Wherowhero', '波塔陶·特费罗费罗', 1858, 1860, 'title.kingi', MON, x_en='crowned at Ngāruawāhia, June 1858; died 25 June 1860', x_zh='1858年6月于恩加鲁阿瓦希亚加冕；1860年6月25日卒', lst=LKI, src='enwiki;teara_kingitanga')
R(KIN, '', 'Tāwhiao', '塔菲奥', 1860, 1881, 'title.kingi', MON, alt_en='Matutaera', alt_zh='马图塔埃拉',
  x_en='elected king 1860 (named Tāwhiao 1864); laid down his arms at Pirongia, 11 July 1881; Māori King until his death (26 August 1894)', x_zh='1860年当选国王（1864年得名塔菲奥）；1881年7月11日于皮龙吉亚放下武器；任毛利王至其去世（1894年8月26日）', lst=LKI, src='enwiki;teara_kingitanga')
# --- Cakaudrove (enwiki "Tui Cakau")
if CAK:
    LCA = ('enwiki "Tui Cakau"', '英文维基“图伊萨考”')
    TC = 'title.tui_cakau'
    R(CAK, '', 'Yavala', '亚瓦拉', 1829, 1845, TC, MON, sp='circa', cert='probable', x_en='c. 1829–1845 (Buli mai Vuna)', x_zh='约1829—1845年（武纳之布利）', lst=LCA)
    R(CAK, '', 'Tuikilakila', '图伊基拉基拉', 1845, 1854, TC, MON, cert='probable', x_en='1845–1854; Ralulu held the title briefly in 1845 (omitted: no dates)', x_zh='1845—1854年；拉卢卢于1845年短暂持此号（无确切年代，不录）', lst=LCA)
    R(CAK, '', 'Raivalita', '赖瓦利塔', 1854, 1862, TC, MON, cert='probable', x_en='1854–1862', x_zh='1854—1862年', lst=LCA)
    R(CAK, '', 'Goleanavanua', '戈莱阿纳瓦努阿', 1862, 1871, TC, MON, cert='probable', x_en='Tui Cakau 1862–1879; row clipped to the polity\'s end (1871)', x_zh='1862—1879年任图伊萨考；记录截于本政权之终（1871年）', lst=LCA)
# --- Rewa (D2 b; enwiki "Roko Tui Dreketi")
if REW:
    LRE = ('enwiki "Roko Tui Dreketi"', '英文维基“罗科图伊德雷凯蒂”')
    RT_ = 'title.roko_tui_dreketi'
    R(REW, '', 'Roko Tabaivalu', '罗科·塔拜瓦卢', 1825, 1839, RT_, MON, sp='circa', cert='probable', x_en='1825–1839', x_zh='1825—1839年', lst=LRE)
    R(REW, '', 'Ro Banuve', '罗·巴努韦', 1839, 1845, RT_, MON, cert='disputed', x_en='1839–1845, a time of conflicting claims; died December 1845 (three short-lived claimants of 1839 omitted)', x_zh='1839—1845年，诸人争位之时；1845年12月卒（1839年三位短暂争位者不录）', lst=LRE)
    R(REW, '', 'Ro Cokanauto', '罗·科卡瑙托', 1839, 1841, RT_, RIV, cert='disputed', x_en='rival claimant 1839–1841', x_zh='1839—1841年之争位者', lst=LRE)
    R(REW, '', 'Ro Qaraniqio', '罗·卡拉尼基奥', 1839, 1840, RT_, RIV, cert='disputed', x_en='rival claimant 1839–1840', x_zh='1839—1840年之争位者', lst=LRE)
    R(REW, '', 'Ro Cokanauto', '罗·科卡瑙托', 1845, 1851, RT_, MON, cert='probable', x_en='1845–1851', x_zh='1845—1851年', lst=LRE)
    R(REW, '', 'Ro Qaraniqio', '罗·卡拉尼基奥', 1851, 1855, RT_, MON, cert='probable', x_en='1851 – 26 January 1855; no holder dated after him until 1885', x_zh='1851年至1855年1月26日；此后至1885年无有年代之持号者', lst=LRE)

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY8:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep='', share='', share_year=''):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep, share_pct=share, share_year=share_year).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
ABS, CON, ELE, REALM, PAR, AUTH = 'gov.mon.absolute', 'gov.mon.constitutional', 'gov.mon.elective', 'gov.mon.realm', 'gov.rep.parliamentary', 'gov.auth'
XN, PROT, CATH, HIN = 'rel.christianity', 'rel.protestantism', 'rel.catholicism', 'rel.hinduism'
EN = 'lang.english'
# Bau
att(BAU, 'government_type', ABS, '', BAU_START, 1871, 'true', 'The Vunivalu (war lord) with the sacred Roko Tui Bau, ruling subject districts through their chiefs; Cakobau King of Bau from 1867', '瓦尼瓦卢（战酋）与神圣之罗科图伊包共治，经属地酋长统治诸区；1867年起萨空鲍称包王', 'probable', W, 'circa' if A3 else '')
att(BAU, 'capital', 'place.bau', 'seat', BAU_START, 1871, 'true', 'The chiefly island of Bau', '包岛酋长岛', '', W, 'circa' if A3 else '')
att(BAU, 'religion', 'rel.fijian', 'official', BAU_START, 1854, 'false', 'The ancestral gods of the Vatanitawake temple and the other bure kalou', '瓦塔尼塔瓦凯神庙及其他神屋所奉之祖神', 'probable', W, 'circa' if A3 else '')
att(BAU, 'religion', PROT, 'official', 1854, 1871, 'true', 'Wesleyan Methodism from Cakobau\'s conversion (30 April 1854); Fiji\'s oldest church on Bau', '自萨空鲍皈依（1854年4月30日）起之卫斯理宗循道会；包岛有斐济最古老之教堂', '', W)
att(BAU, 'language', 'lang.fiji', 'official', BAU_START, 1871, 'true', 'The Bauan speech, later the standard of written Fijian', '包岛方言，后为斐济书面语之标准', '', W, 'circa' if A3 else '')
att(BAU, 'ethnic_group', 'eth.fijian', 'ruling', BAU_START, 1871, 'true', 'The Tui Kaba clan', '图伊卡巴氏族', '', W, 'circa' if A3 else '')
# Kīngitanga
att(KIN, 'government_type', ELE, '', 1858, 1881, 'true', 'A king chosen by the tribes of the movement, with a council of state, laws, magistrates and police (non-hereditary in principle)', '由运动诸部推选之国王，设国务会议、法律、治安法官与警察（原则上非世袭）', 'probable', 'enwiki;teara_kingitanga')
att(KIN, 'capital', 'place.ngaruawahia', 'seat', 1858, 1864, 'false', 'Ngāruawāhia, at the confluence of the Waikato and Waipā, until the Waikato war', '怀卡托河与怀帕河汇流处之恩加鲁阿瓦希亚，至怀卡托战争', '', 'enwiki;teara_kingitanga')
att(KIN, 'capital', 'place.te_kuiti', 'seat', 1864, 1881, 'true', 'Tāwhiao lived at Tokangamutu (Te Kūiti) and at Hangatiki, Waitomo, Hikurangi and Te Kakawa', '塔菲奥居于托坎加穆图（特奎蒂）及汉加蒂基、怀托摩、希库兰吉与特卡卡瓦', 'probable', 'teara_kingitanga')
att(KIN, 'religion', XN, 'predominant', 1858, 1881, 'true', 'Christian (Anglican, Methodist and Catholic) congregations; Tāwhiao took up Pai Mārire (1864) and made it the faith of the movement as Tariao (1878)', '基督教（圣公会、循道会、天主教）会众；塔菲奥信奉派马里雷（1864年），并以塔里奥之名立为运动之信仰（1878年）', 'probable', 'enwiki;teara_kingitanga')
att(KIN, 'language', 'lang.maori', 'official', 1858, 1881, 'true', 'The laws and the newspaper Te Hokioi in Māori', '法律与《特霍基奥伊》报以毛利语书写', '', W)
att(KIN, 'ethnic_group', 'eth.maori', 'ruling', 1858, 1881, 'true', 'Waikato-Tainui and Ngāti Maniapoto, with allied iwi', '怀卡托-泰努伊与马尼亚波托部，及其盟部', '', W)
# Cakaudrove, Rewa
for pid, seat, sn, s0, e0 in ([(CAK, 'place.somosomo', ('Somosomo on Taveuni', '塔韦乌尼之索莫索莫'), 1829, 1871)] if CAK else []) + \
                             ([(REW, 'place.lomanikoro', ('Lomanikoro in the Rewa delta', '雷瓦三角洲之洛马尼科罗'), 1825, 1859)] if REW else []):
    att(pid, 'government_type', ABS, '', s0, e0, 'true', 'Paramount chief over subordinate chiefs and tributary islands', '最高酋长统领属下酋长与纳贡诸岛', 'probable', W, 'circa')
    att(pid, 'capital', seat, 'seat', s0, e0, 'true', sn[0], sn[1], '', W, 'circa')
    cs = 1857 if pid == CAK else 1859
    att(pid, 'religion', 'rel.fijian', 'official', s0, min(cs, e0), 'true' if pid == REW else 'false', 'Fijian religion of the ancestral gods', '奉祖神之斐济宗教', 'probable', W, 'circa')
    if pid == CAK:
        att(pid, 'religion', PROT, 'official', cs, e0, 'true', 'Wesleyan Methodism, with the conversion of the Tui Cakau Golea\'s court (by 1857; the mission at Somosomo from 1839)', '卫斯理宗循道会，图伊萨考宫廷之皈依（至1857年；1839年起索莫索莫有传教团）', 'disputed', W)
    att(pid, 'language', 'lang.fiji', 'official', s0, e0, 'true', '', '', '', W, 'circa')
    att(pid, 'ethnic_group', 'eth.fijian', 'ruling', s0, e0, 'true', '', '', '', W, 'circa')
# Kingdom of Fiji
att(KOF, 'government_type', CON, '', 1871, 1874, 'true', 'King Cakobau under the constitution of 1871, with a cabinet and an elected Legislative Assembly dominated by European settlers', '萨空鲍国王依1871年宪法施政，内阁与民选立法会由欧洲移民主导', '', W)
att(KOF, 'capital', 'place.levuka', 'seat', 1871, 1874, 'true', 'Levuka on Ovalau', '奥瓦劳岛之莱武卡', '', W)
att(KOF, 'religion', PROT, 'official', 1871, 1874, 'true', 'Wesleyan Methodism, the faith of the king and most chiefs', '卫斯理宗循道会，国王与多数酋长之信仰', 'probable', W)
att(KOF, 'language', 'lang.fiji', 'official', 1871, 1874, 'true', 'Fijian; English in the government and the Assembly', '斐济语；政府与立法会用英语', '', W)
att(KOF, 'language', EN, 'official', 1871, 1874, 'false', '', '', '', W)
att(KOF, 'ethnic_group', 'eth.fijian', 'ruling', 1871, 1874, 'true', 'The Fijian king and chiefs, with European ministers', '斐济国王与诸酋，及欧洲籍大臣', '', W)
# Fiji realm and Republic of Fiji
att(FJR, 'government_type', REALM, '', 1970, 1987, 'true', 'Commonwealth realm: the Queen of Fiji, a Governor-General and a prime minister responsible to Parliament', '英联邦王国：斐济女王、总督与向议会负责之总理', '', W)
att(FJR, 'capital', 'place.suva', 'seat', 1970, 1987, 'true', '', '', '', W)
att(RFJ, 'capital', 'place.suva', 'seat', 1987, '', 'true', '', '', '', W)
att(RFJ, 'government_type', AUTH, '', 1987, 1992, 'false', 'The military regime of Rabuka and then the interim government appointed under President Ganilau, without an elected parliament until 1992', '兰布卡之军政权，继以加尼劳总统任命之临时政府，至1992年无民选议会', '', W)
att(RFJ, 'government_type', PAR, '', 1992, 2006, 'false', 'Parliamentary republic under the constitutions of 1990 and 1997 (a military regime and an appointed interim government in May 2000 – September 2001)', '1990年与1997年宪法下之议会共和制（2000年5月至2001年9月为军政权与委任之临时政府）', '', W)
att(RFJ, 'government_type', AUTH, '', 2006, 2014, 'false', 'The military government of Frank Bainimarama after the coup of 5 December 2006; parliament dissolved until 2014', '2006年12月5日政变后弗兰克·姆拜尼马拉马之军政府；议会解散至2014年', '', W)
att(RFJ, 'government_type', PAR, '', 2014, '', 'true', 'Parliamentary republic under the constitution of 2013; the president elected by Parliament', '2013年宪法下之议会共和制；总统由议会选举', '', W)
for pid, s0, e0 in [(FJR, 1970, 1987), (RFJ, 1987, '')]:
    att(pid, 'religion', XN, 'majority', s0, e0, 'true', 'Methodists the largest church; Christians about 64% (census of 2007)', '循道会为最大教会；基督徒约占64%（2007年人口普查）', 'probable', W)
    att(pid, 'religion', HIN, 'major', s0, e0, 'false', 'Hindus about a third in 1976, about 28% in 2007; Muslims about 6%', '印度教徒1976年约占三分之一，2007年约28%；穆斯林约6%', 'probable', W)
    att(pid, 'language', EN, 'official', s0, e0, 'true', 'English official; Fijian and Fiji Hindi given equal status by the constitution of 1997 and named official languages in that of 2013', '英语为官方语言；1997年宪法赋予斐济语与斐济印地语同等地位，2013年宪法列为官方语言', '', W)
att(RFJ, 'language', 'lang.fiji', 'official', 1998, '', 'false', 'Constitution of 1997 (in force 1998)', '1997年宪法（1998年施行）', '', W)
att(RFJ, 'language', 'lang.fiji_hindi', 'official', 1998, '', 'false', 'Constitution of 1997 ("Hindustani"), 2013 ("Fiji Hindi")', '1997年宪法（“印度斯坦语”），2013年宪法（“斐济印地语”）', '', W)
att(FJR, 'ethnic_group', 'eth.indo_fijian', 'major', 1970, 1987, 'true', 'Indo-Fijians about 50% (census of 1976)', '印度裔斐济人约占50%（1976年人口普查）', 'probable', W)
att(FJR, 'ethnic_group', 'eth.fijian', 'major', 1970, 1987, 'false', 'Indigenous Fijians about 44% (census of 1976)', '斐济原住民约占44%（1976年人口普查）', 'probable', W)
att(RFJ, 'ethnic_group', 'eth.fijian', 'ruling', 1987, 1998, 'false', 'The constitution of 1990 reserved the premiership and a majority of seats for indigenous Fijians (replaced by that of 1997)', '1990年宪法将总理之职与多数议席保留给斐济原住民（为1997年宪法所取代）', '', W)
att(RFJ, 'ethnic_group', 'eth.fijian', 'majority', 1987, '', 'true', 'Indigenous Fijians (iTaukei) a majority from the 1990s: 51% in 1996, 57% in 2007', '斐济原住民（伊陶凯）自20世纪90年代起占多数：1996年51%，2007年57%', 'probable', W)
att(RFJ, 'ethnic_group', 'eth.indo_fijian', 'major', 1987, '', 'false', 'Indo-Fijians 44% in 1996, 38% in 2007, after emigration', '外移之后印度裔斐济人1996年占44%，2007年占38%', 'probable', W)
# Papua New Guinea, Solomon Islands, Vanuatu
att(PNG, 'government_type', REALM, '', 1975, '', 'true', 'Commonwealth realm: the monarch, a Governor-General elected by Parliament and a prime minister responsible to it', '英联邦王国：君主、由议会选举之总督与向议会负责之总理', '', W)
att(PNG, 'capital', 'place.port_moresby', 'seat', 1975, '', 'true', '', '', '', W)
att(PNG, 'religion', XN, 'predominant', 1975, '', 'true', 'Christians about 95%: Catholic, Lutheran, United Church, Seventh-day Adventist, Pentecostal; Christianity named in the constitution\'s preamble', '基督徒约95%：天主教、路德宗、联合教会、基督复临安息日会、五旬节派；宪法序言提及基督教', 'probable', W)
for l, pr in [(EN, 'true'), ('lang.tok_pisin', 'false'), ('lang.hiri_motu', 'false')]:
    att(PNG, 'language', l, 'official', 1975, '', pr, 'English, Tok Pisin and Hiri Motu, the languages of Parliament (sign language added in 2015); over 800 languages spoken' if pr == 'true' else '', '英语、巴布亚皮钦语与希里莫图语为议会用语（2015年增手语）；通行800余种语言' if pr == 'true' else '', '', W)
att(PNG, 'ethnic_group', 'eth.papuan', 'predominant', 1975, '', 'true', 'Regional label kept: several hundred Papuan and Austronesian peoples, none above 5% of the population', '保留地区标签：数百个巴布亚与南岛民族，无一超过人口之5%', 'probable', W)
att(SLB, 'government_type', REALM, '', 1978, '', 'true', 'Commonwealth realm: the monarch, a Governor-General elected by Parliament and a prime minister responsible to it', '英联邦王国：君主、由议会选举之总督与向议会负责之总理', '', W)
att(SLB, 'capital', 'place.honiara', 'seat', 1978, '', 'true', '', '', '', W)
att(SLB, 'religion', PROT, 'predominant', 1978, '', 'true', 'Anglican Church of Melanesia, South Seas Evangelical, United, Adventist; Catholics about a fifth', '美拉尼西亚圣公会、南海福音会、联合教会、复临会；天主教徒约五分之一', 'probable', W)
att(SLB, 'language', EN, 'official', 1978, '', 'true', 'English official; Pijin the common language of most people', '英语为官方语言；多数人通用皮京语', '', W)
att(SLB, 'language', 'lang.pijin', 'predominant', 1978, '', 'false', 'The lingua franca, not an official language', '通用语，非官方语言', 'probable', W)
att(SLB, 'ethnic_group', 'eth.melanesian', 'predominant', 1978, '', 'true', 'Regional label kept: about 95% Melanesian peoples of many islands, none of them a majority (Malaitans the largest)', '保留地区标签：约95%为诸岛之美拉尼西亚民族，无一占多数（马莱塔人最多）', 'probable', W)
att(VUT, 'government_type', PAR, '', 1980, '', 'true', 'Parliamentary republic: a president elected by an electoral college of Parliament and the regional presidents; a prime minister responsible to Parliament', '议会共和制：总统由议会与各省主席组成之选举团选出；总理向议会负责', '', W)
att(VUT, 'capital', 'place.port_villa', 'seat', 1980, '', 'true', '', '', '', W)
att(VUT, 'religion', PROT, 'majority', 1980, '', 'true', 'Presbyterian the largest church, with Anglicans and Adventists; Catholics about an eighth', '长老会为最大教会，另有圣公会与复临会；天主教徒约八分之一', 'probable', W)
for l, pr in [('lang.bislama', 'true'), (EN, 'false'), ('lang.french', 'false')]:
    att(VUT, 'language', l, 'official', 1980, '', pr, 'Bislama the national language; Bislama, English and French official' if pr == 'true' else '', '比斯拉马语为国语；比斯拉马语、英语与法语为官方语言' if pr == 'true' else '', '', W)
att(VUT, 'ethnic_group', 'eth.ni_vanuatu', 'predominant', 1980, '', 'true', 'National label kept: about 99% Ni-Vanuatu of over a hundred language communities', '保留国家标签：约99%为一百余语言群体之瓦努阿图人', 'probable', W)
# Australia, New Zealand
att(AUS, 'government_type', REALM, '', 1942, '', 'true', 'Commonwealth realm and federation: the monarch, a Governor-General and a prime minister responsible to the House of Representatives', '英联邦王国与联邦制：君主、总督与向众议院负责之总理', '', W)
att(AUS, 'capital', 'place.canberra', 'seat', 1942, '', 'true', 'Parliament in Canberra since 1927', '议会自1927年起在堪培拉', '', W)
att(AUS, 'religion', XN, 'majority', 1942, 2021, 'true', 'Christians over 80% until the 1970s, 52% in 2016', '基督徒至20世纪70年代逾80%，2016年为52%', 'probable', W)
att(AUS, 'religion', XN, 'major', 2021, '', 'false', 'Christians 44% in the census of 2021; no religion 39%', '2021年人口普查基督徒44%；无宗教39%', 'probable', W, share='43.9', share_year='2021')
att(AUS, 'language', EN, 'official', 1942, '', 'true', 'English the de facto national language', '英语为事实上之国语', '', W)
att(AUS, 'ethnic_group', 'eth.english', 'major', 1942, '', 'true', 'English the largest ancestry (33% in the census of 2021), with Australian, Irish, Scottish and Chinese; Aboriginal and Torres Strait Islander peoples 3.8%', '英格兰为最大祖籍（2021年人口普查33%），另有澳大利亚、爱尔兰、苏格兰与华人祖籍；原住民与托雷斯海峡岛民3.8%', 'probable', W, share='33', share_year='2021')
att(NZL, 'government_type', REALM, '', 1947, '', 'true', 'Commonwealth realm: the monarch, a Governor-General and a prime minister responsible to the House of Representatives (unicameral from 1951; MMP from 1996)', '英联邦王国：君主、总督与向众议院负责之总理（1951年起一院制；1996年起混合比例代表制）', '', W)
att(NZL, 'capital', 'place.wellington', 'seat', 1947, '', 'true', '', '', '', W)
att(NZL, 'religion', XN, 'majority', 1947, 2013, 'true', 'Christians over 80% until the 1970s, under half by the census of 2013', '基督徒至20世纪70年代逾80%，至2013年人口普查不足半数', 'probable', W)
att(NZL, 'religion', XN, 'major', 2013, '', 'false', 'Christians 32% in the census of 2023; no religion 52%', '2023年人口普查基督徒32%；无宗教52%', 'probable', W)
att(NZL, 'language', EN, 'official', 1947, '', 'true', 'English de facto; Māori official from 1987, New Zealand Sign Language from 2006', '英语为事实上之官方语言；毛利语1987年起为官方语言，新西兰手语2006年起', '', W)
att(NZL, 'language', 'lang.maori', 'official', 1987, '', 'false', 'Māori Language Act 1987', '1987年《毛利语法》', '', W)
att(NZL, 'ethnic_group', 'eth.english', 'predominant', 1947, 2006, 'false', 'New Zealand Europeans, mostly of British and Irish descent: about 90% in 1951, 80% in 2001', '新西兰欧裔，多为英国与爱尔兰后裔：1951年约90%，2001年约80%', 'probable', W)
att(NZL, 'ethnic_group', 'eth.english', 'majority', 2006, '', 'true', 'New Zealand Europeans 68% in 2006 and 62% in 2023 (census self-identification)', '新西兰欧裔2006年68%，2023年62%（人口普查自我认同）', 'probable', W)
att(NZL, 'ethnic_group', 'eth.maori', 'small', 1947, 1991, 'false', 'Māori about 6% in 1951, 12% in 1991', '毛利人1951年约6%，1991年约12%', 'probable', W)
att(NZL, 'ethnic_group', 'eth.maori', 'minor', 1991, '', 'false', 'Māori 17.8% in the census of 2023', '2023年人口普查毛利人17.8%', 'probable', W, share='17.8', share_year='2023')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh, ay=''):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen.strip(), note_zh=nzh.strip(), source=W)
def AR_(en, zh):
    return ('Area: ' + en + ' (enwiki). ', '面积：' + zh + '（英文维基）。')
E, C_ = 'estimate', 'census'
A_FJ = AR_('18.27 thousand km²', '18.27千平方公里')
A_AU = AR_('7,688 thousand km²', '7,688千平方公里')
A_NZ = AR_('268 thousand km² (with the outlying islands)', '268千平方公里（含外围岛屿）')
A_PG = AR_('462.8 thousand km²', '462.8千平方公里')
A_SB = AR_('28.9 thousand km²', '28.9千平方公里')
A_VU = AR_('12.19 thousand km²', '12.19千平方公里')
DER = ('derived', 'disputed')
TABLE = {
 BAU: {1770: (0.4, 'derived', 0.008, 1800, E, W, 'disputed', ('Area: Bau and the Kubuna districts of Tailevu, about 0.4 thousand km² (derived; order of magnitude). ', '面积：包岛及塔伊莱武之库布纳诸区，约0.4千平方公里（推算；数量级）。'), 'Population: about 8,000 (estimate). ', '人口：约8,000人（估计）。'),
       1808: (1.5, 'derived', 0.025, 1830, E, W, 'disputed', ('Area: Bau with Tailevu, Verata and the Lomaiviti islands, about 1.5 thousand km² (derived from district areas; order of magnitude). ', '面积：包岛及塔伊莱武、韦拉塔与洛马伊维蒂诸岛，约1.5千平方公里（据区面积推算；数量级）。'), 'Population: about 25,000 (estimate; Fiji had perhaps 150,000–200,000 people). ', '人口：约2.5万（估计；时斐济或有15万至20万人）。'),
       1837: (4.0, 'derived', 0.05, 1850, E, W, 'disputed', ('Area: Bau\'s domain over eastern Viti Levu, Lomaiviti and its western tributaries, about 4 thousand km² (derived; order of magnitude). ', '面积：包岛所辖维提岛东部、洛马伊维蒂及其西部附庸，约4千平方公里（推算；数量级）。'), 'Population: about 50,000 (estimate). ', '人口：约5万（估计）。'),
       1855: (4.5, 'derived', 0.045, 1865, E, W, 'disputed', ('Area: as before with the gains after Kaba, about 4.5 thousand km² (derived; order of magnitude). ', '面积：如前，加卡巴之战后所得，约4.5千平方公里（推算；数量级）。'), 'Population: about 45,000 (estimate; measles and wars reduced numbers). ', '人口：约4.5万（估计；麻疹与战争致人口减少）。')},
 KIN: {1858: (25, 'derived', 0.02, 1858, E, 'teara_kingitanga', 'disputed', ('Area: the Waikato basin and the Ngāti Maniapoto lands under the King\'s mana, about 25 thousand km² (derived; order of magnitude). ', '面积：国王威权所及之怀卡托盆地与马尼亚波托土地，约25千平方公里（推算；数量级）。'), 'Population: about 20,000 Kingite Māori (estimate). ', '人口：约2万王党毛利人（估计）。'),
       1863: (18, 'derived', 0.012, 1870, E, 'teara_kingitanga', 'disputed', ('Area: the Rohe Pōtae behind the aukati, about 18 thousand km² (derived from the King Country\'s extent; order of magnitude). ', '面积：奥卡蒂以内之国王领地，约18千平方公里（据国王领地范围推算；数量级）。'), 'Population: about 12,000 (estimate). ', '人口：约1.2万（估计）。')},
 KOF: {1871: (18.27, W, 0.145, 1874, E, W, 'probable', A_FJ, 'Population: about 140,000 Fijians and 2,000–3,000 Europeans before the measles epidemic of 1875 (estimate). ', '人口：1875年麻疹流行前约14万斐济人与2,000至3,000欧洲人（估计）。')},
 FJR: {1970: (18.27, W, 0.715, 1986, C_, W, 'probable', A_FJ, 'Population: 715,375 (census of 1986). ', '人口：715,375人（1986年人口普查）。')},
 RFJ: {1987: (18.27, W, 0.74, 1992, E, W, 'probable', A_FJ, 'Population: about 740,000 (estimate; heavy Indo-Fijian emigration). ', '人口：约74万（估计；印度裔大量外移）。'),
       1992: (18.27, W, 0.775, 1996, C_, W, 'probable', A_FJ, 'Population: 775,077 (census of 1996). ', '人口：775,077人（1996年人口普查）。'),
       2000: (18.27, W, 0.81, 2005, E, W, 'probable', A_FJ, 'Population: about 810,000 (estimate). ', '人口：约81万（估计）。'),
       2006: (18.27, W, 0.837, 2007, C_, W, 'probable', A_FJ, 'Population: 837,271 (census of 2007). ', '人口：837,271人（2007年人口普查）。'),
       2014: (18.27, W, 0.926, 2025, E, W, 'probable', A_FJ, 'Population: 884,887 in the census of 2017, about 926,000 (estimate in enwiki). ', '人口：2017年人口普查884,887人，约92.6万（英文维基所引估计）。')},
 PNG: {1975: (462.84, W, 3.6, 1988, E, W, 'probable', A_PG, 'Population: about 3.6 million (estimate; 3.0 million in the census of 1980). ', '人口：约360万（估计；1980年人口普查300万）。'),
       1988: (462.84, W, 4.8, 1998, E, W, 'probable', A_PG, 'Population: about 4.8 million (estimate; 5.2 million in the census of 2000). ', '人口：约480万（估计；2000年人口普查520万）。'),
       1998: (462.84, W, 10.19, 2024, C_, W, 'probable', A_PG, 'Population: 10,185,363 (census of 2024; the national statistical office estimated 11.8 million for 2021). ', '人口：10,185,363人（2024年人口普查；国家统计局曾估计2021年为1,180万）。')},
 SLB: {1978: (28.9, W, 0.39, 1998, E, W, 'probable', A_SB, 'Population: about 390,000 (estimate; 285,176 in the census of 1986). ', '人口：约39万（估计；1986年人口普查285,176人）。'),
       1998: (28.9, W, 0.45, 2003, E, W, 'probable', A_SB, 'Population: about 450,000 (estimate; 409,042 in the census of 1999). ', '人口：约45万（估计；1999年人口普查409,042人）。'),
       2003: (28.9, W, 0.63, 2017, E, W, 'probable', A_SB, 'Population: about 630,000 (estimate; 515,870 in the census of 2009). ', '人口：约63万（估计；2009年人口普查515,870人）。'),
       2017: (28.9, W, 0.829, 2025, E, W, 'probable', A_SB, 'Population: 720,956 in the census of 2019, about 829,000 (estimate of 2025). ', '人口：2019年人口普查720,956人，约82.9万（2025年估计）。')},
 VUT: {1980: (12.19, W, 0.147, 1989, C_, W, 'probable', A_VU, 'Population: about 147,000 (census of 1989, approximate). ', '人口：约14.7万（1989年人口普查，近似）。'),
       1991: (12.19, W, 0.265, 2015, E, W, 'probable', A_VU, 'Population: about 265,000 (estimate; 234,023 in the census of 2009). ', '人口：约26.5万（估计；2009年人口普查234,023人）。'),
       2015: (12.19, W, 0.336, 2023, E, W, 'probable', A_VU, 'Population: 300,019 in the census of 2020, about 336,000 (estimate of 2023). ', '人口：2020年人口普查300,019人，约33.6万（2023年估计）。')},
 AUS: {1942: (7688.29, W, 13.1, 1972, E, W, 'probable', A_AU, 'Population: about 13.1 million in 1972 (7.2 million in 1942; estimate). ', '人口：1972年约1,310万（1942年720万；估计）。'),
       1972: (7688.29, W, 15.4, 1983, E, W, 'probable', A_AU, 'Population: about 15.4 million in 1983 (estimate). ', '人口：1983年约1,540万（估计）。'),
       1983: (7688.29, W, 18.3, 1996, E, W, 'probable', A_AU, 'Population: about 18.3 million in 1996 (estimate). ', '人口：1996年约1,830万（估计）。'),
       1996: (7688.29, W, 21.0, 2007, E, W, 'probable', A_AU, 'Population: about 21 million in 2007 (estimate). ', '人口：2007年约2,100万（估计）。'),
       2007: (7688.29, W, 27.8, 2025, E, W, 'probable', A_AU, 'Population: 25,890,773 in the census of 2021, 27.8 million in December 2025 (ABS estimate in enwiki). ', '人口：2021年人口普查25,890,773人，2025年12月2,780万（英文维基所引澳大利亚统计局估计）。')},
 NZL: {1947: (268.02, W, 3.29, 1984, E, W, 'probable', A_NZ, 'Population: about 3.29 million in 1984 (1.8 million in 1947; estimate). ', '人口：1984年约329万（1947年180万；估计）。'),
       1984: (268.02, W, 3.73, 1996, E, W, 'probable', A_NZ, 'Population: about 3.73 million in 1996 (estimate). ', '人口：1996年约373万（估计）。'),
       1996: (268.02, W, 5.3, 2026, E, W, 'probable', A_NZ, 'Population: 4,993,923 in the census of 2023, about 5.3 million in 2026 (Stats NZ population clock in enwiki). ', '人口：2023年人口普查4,993,923人，2026年约530万（英文维基所引新西兰统计局人口钟）。')},
}
if CAK:
    TABLE[CAK] = {1829: (2.82, W, 0.015, 1840, E, W, 'disputed', AR_('Cakaudrove Province with Taveuni, 2.82 thousand km²', '卡考德罗韦省含塔韦乌尼，2.82千平方公里'), 'Population: about 15,000 (estimate). ', '人口：约1.5万（估计）。'),
                  1854: (2.82, W, 0.012, 1865, E, W, 'disputed', AR_('Cakaudrove Province with Taveuni, 2.82 thousand km²', '卡考德罗韦省含塔韦乌尼，2.82千平方公里'), 'Population: about 12,000 (estimate). ', '人口：约1.2万（估计）。')}
if REW:
    TABLE[REW] = {1825: (1.2, 'derived', 0.03, 1835, E, W, 'disputed', ('Area: the Rewa delta, Kadavu and the Burebasaga districts, about 1.2 thousand km² (derived; order of magnitude). ', '面积：雷瓦三角洲、卡达武与布雷巴萨加诸区，约1.2千平方公里（推算；数量级）。'), 'Population: about 30,000 (estimate). ', '人口：约3万（估计）。'),
                  1845: (1.1, 'derived', 0.025, 1850, E, W, 'disputed', ('Area: as before less the districts lost to Bau, about 1.1 thousand km² (derived). ', '面积：如前，减去失于包岛诸区，约1.1千平方公里（推算）。'), 'Population: about 25,000 (estimate). ', '人口：约2.5万（估计）。')}
for pid in B3:
    for sid, s, e in ph_rows(pid):
        a, asrc, p, py, pm, psrc, pcert, (aen, azh), pen, pzh = TABLE[pid][s]
        M(sid, a, 'derived' if asrc == 'derived' else 'published', 'enwiki', 'probable' if asrc != 'derived' else 'disputed', p, py, pm, psrc, pcert, aen + pen, azh + pzh, ay=s)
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
    if not any(p in B3 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
# Fiji before 1874
EVS.append(ev('Conquest of Verata by Bau', '包岛征服韦拉塔', 'evt.invasion', 1808, 1808, [(BAU, 'party', 'phase' if not A3 else 'start')],
              'Naulivou of Bau, with the muskets of the castaway Charlie Savage, subdued the rival chiefdom of Verata, the start of Bau\'s paramountcy (a descriptive name; enwiki "Bau (island)").',
              '包岛之瑙利沃借漂流者查理·萨维奇之火枪征服敌对之韦拉塔酋邦，包岛霸权由此开始（描述性名称；英文维基“包岛”）。', start_precision='circa', certainty='probable', src='enwiki;britannica_fiji'))
EVS.append(ev('Bau–Rewa war', '包岛—雷瓦战争', 'evt.war', 1843, 1855, [(BAU, 'party', ''), (REW, 'party', 'phase')],
              'The war between Bau under Cakobau and the Burebasaga confederacy of Rewa, from the sack of Rewa (1845) to the death of Qaraniqio and the peace of 1855 (a descriptive name; MAA Cambridge; The Fiji Times).',
              '萨空鲍治下之包岛与雷瓦之布雷巴萨加联盟之战，自雷瓦被焚掠（1845年）至卡拉尼基奥去世与1855年之和（描述性名称；剑桥考古与人类学博物馆；《斐济时报》）。', src='enwiki;maa_fiji;fijitimes_bau'))
EVS.append(ev('Conversion of Cakobau', '萨空鲍皈依', 'evt.conversion', 1854, 1854, [(BAU, 'party', '')],
              'Cakobau accepted Wesleyan Christianity under the missionary James Calvert (30 April 1854) and renounced cannibalism (a descriptive name; enwiki "Seru Epenisa Cakobau").',
              '萨空鲍在传教士詹姆斯·卡尔弗特之下接受卫斯理宗基督教（1854年4月30日），并弃食人之俗（描述性名称；英文维基“塞鲁·埃佩尼萨·萨空鲍”）。', start_month=4, start_day=30))
EVS.append(ev('Battle of Kaba', '卡巴之战', 'evt.battle', 1855, 1855, [(BAU, 'party', 'phase'), (TON19, 'party', '')],
              'Cakobau, with the help of King George Tupou I of Tonga and his warriors, defeated the rebel chiefs at Kaba next to Bau (7 April 1855) and pardoned the captives (enwiki "Seru Epenisa Cakobau").',
              '萨空鲍得汤加国王乔治·图普一世及其战士之助，于包岛旁之卡巴击败叛乱诸酋（1855年4月7日），并赦免俘虏（英文维基“塞鲁·埃佩尼萨·萨空鲍”）。', start_month=4, start_day=7))
EVS.append(ev('Cakobau\'s offer of cession (1858)', '萨空鲍之割让提议（1858年）', 'evt.treaty', 1858, 1858, [(BAU, 'party', ''), (UK, 'party', '')],
              'Pressed by the American claims, Cakobau offered to cede Fiji to Britain in return for the payment of his debt (12 October 1858); Britain declined in 1862 (a descriptive name; enwiki "Fiji during the time of Cakobau").',
              '迫于美国之索赔，萨空鲍提出将斐济割让英国以换取代偿其债务（1858年10月12日）；英国于1862年拒绝（描述性名称；英文维基“萨空鲍时代之斐济”）。', src='enwiki;worldstatesmen_fiji', start_month=10, start_day=12))
EVS.append(ev('Confederacy of Independent Kingdoms of Viti', '维提独立诸王国邦联', 'evt.treaty', 1865, 1867, [(BAU, 'party', ''), (CAK, 'party', '')],
              'The chiefs of Bau, Bua, Cakaudrove, Lakeba, Macuata, Naduri and Rewa met at Levuka (8 May 1865) and formed a confederacy with an annual General Assembly under Cakobau as chairman; it split in May 1867 into the Kingdom of Bau and Maʻafu\'s Confederation of Lau (a descriptive name; not a polity, S150).',
              '包岛、布阿、卡考德罗韦、拉肯巴、马夸塔、纳杜里与雷瓦诸酋会于莱武卡（1865年5月8日），组成以萨空鲍为主席、每年召开大会之邦联；1867年5月分裂为包王国与马阿富之劳群岛联盟（描述性名称；非政权，S150）。', src='enwiki;worldstatesmen_fiji', start_month=5, start_day=8))
EVS.append(ev('Proclamation of the Kingdom of Fiji', '斐济王国之宣告成立', 'evt.unification', 1871, 1871, [(KOF, 'party', 'start'), (BAU, 'affected', 'end'), (CAK, 'affected', 'end')],
              'On 5 June 1871 Cakobau was proclaimed King of Fiji under a constitution prepared with the British consul John Bates Thurston and accepted by the chiefs, Maʻafu included.',
              '1871年6月5日，萨空鲍依与英国领事约翰·贝茨·瑟斯顿所拟、为诸酋（含马阿富）所接受之宪法称斐济国王。', start_month=6, start_day=5))
EVS.append(ev('Deed of Cession of Fiji', '斐济割让契约', 'evt.annexation', 1874, 1874, [(KOF, 'affected', 'end'), (UK, 'party', '')],
              'Cakobau, Maʻafu and the senior chiefs signed the cession of Fiji to the United Kingdom at Levuka on 10 October 1874 (enwiki "Kingdom of Fiji").',
              '萨空鲍、马阿富与诸高级酋长于1874年10月10日在莱武卡签署将斐济割让英国之契约（英文维基“斐济王国”）。', start_month=10, start_day=10))
# Kīngitanga
EVS.append(ev('Coronation of Pōtatau Te Wherowhero', '波塔陶·特费罗费罗加冕', 'evt.succession', 1858, 1858, [(KIN, 'party', 'start')],
              'The Waikato chief Te Wherowhero, chosen at the intertribal meetings of 1857, was crowned the first Māori King at Ngāruawāhia in June 1858 (a descriptive name; enwiki "Māori King movement").',
              '1857年诸部会议所选之怀卡托酋长特费罗费罗于1858年6月在恩加鲁阿瓦希亚加冕为首任毛利王（描述性名称；英文维基“毛利王运动”）。', src='enwiki;teara_kingitanga', start_month=6))
EVS.append(ev('Invasion of the Waikato', '入侵怀卡托', 'evt.invasion', 1863, 1864, [(KIN, 'affected', 'phase'), (UK, 'party', '')],
              'Colonial and British forces under General Cameron crossed the Mangatāwhiri Stream in July 1863; after Rangiriri (November 1863) and Ōrākau (April 1864) the Kingites withdrew into the King Country, and the Waikato was confiscated.',
              '卡梅伦将军所率殖民地与英国军队于1863年7月越过曼加塔菲里溪；经兰吉里里（1863年11月）与奥拉卡乌（1864年4月）之战，王党退入国王领地，怀卡托土地被没收。', src='enwiki;teara_kingitanga', start_month=7))
EVS.append(ev('Tāwhiao\'s submission at Pirongia (1881)', '塔菲奥于皮龙吉亚归顺（1881年）', 'evt.treaty', 1881, 1881, [(KIN, 'party', 'end')],
              'King Tāwhiao and his followers laid down their arms before the resident magistrate at Alexandra (Pirongia) on 11 July 1881: "This is the end of warfare in this land" (a descriptive name; Te Ara).',
              '国王塔菲奥及其部众于1881年7月11日在亚历山德拉（皮龙吉亚）向驻地治安法官放下武器：“此为此地战争之终”（描述性名称；《特阿拉》）。', src='enwiki;teara_kingitanga', start_month=7, start_day=11))
# Fiji since 1970
EVS.append(ev('1987 Fijian coups d\'état', '1987年斐济政变', 'evt.coup', 1987, 1987, [(FJR, 'affected', 'end'), (RFJ, 'party', 'start')],
              'Lieutenant Colonel Sitiveni Rabuka deposed the Bavadra government (14 May 1987), staged a second coup (25 September) and proclaimed a republic (7 October 1987).',
              '西蒂韦尼·兰布卡中校推翻巴瓦德拉政府（1987年5月14日），再度政变（9月25日），并宣布共和（1987年10月7日）。', start_month=5, start_day=14))
EVS.append(ev('2000 Fijian coup d\'état', '2000年斐济政变', 'evt.coup', 2000, 2000, [(RFJ, 'affected', 'phase')],
              'George Speight\'s gunmen held Prime Minister Chaudhry and his government hostage in Parliament (19 May – 13 July 2000); the army under Bainimarama declared martial law and installed an interim government.',
              '乔治·斯佩特之武装分子在议会挟持乔杜里总理及其政府为人质（2000年5月19日至7月13日）；姆拜尼马拉马所率军队宣布戒严并扶立临时政府。', start_month=5, start_day=19))
EVS.append(ev('2006 Fijian coup d\'état', '2006年斐济政变', 'evt.coup', 2006, 2006, [(RFJ, 'party', 'phase')],
              'Commodore Frank Bainimarama deposed the Qarase government (5 December 2006); Fiji was suspended from the Commonwealth (2009–2014).',
              '弗兰克·姆拜尼马拉马准将推翻卡拉塞政府（2006年12月5日）；斐济被暂停英联邦成员资格（2009—2014年）。', start_month=12, start_day=5))
EVS.append(ev('Constitution of Fiji (2013)', '斐济宪法（2013年）', 'evt.constitution', 2013, 2013, [(RFJ, 'party', '')],
              'The constitution promulgated on 6 September 2013 by the military government, with a single-chamber Parliament elected by proportional representation and the electoral roll common to all citizens.',
              '军政府于2013年9月6日颁布之宪法，设以比例代表制选出之一院制议会，全体公民共用一选民名册。', start_month=9, start_day=6))
EVS.append(ev('2014 Fijian general election', '2014年斐济大选', 'evt.election', 2014, 2014, [(RFJ, 'party', 'phase')],
              'The first election since the coup of 2006 (17 September 2014), won by Bainimarama\'s FijiFirst, restored parliamentary government.',
              '2006年政变后首次大选（2014年9月17日），姆拜尼马拉马之斐济优先党获胜，恢复议会政府。', start_month=9, start_day=17))
EVS.append(ev('Cyclone Winston', '温斯顿飓风', 'evt.natural_disaster', 2016, 2016, [(RFJ, 'affected', '')],
              'The strongest cyclone recorded in the Southern Hemisphere struck Fiji on 20 February 2016, killing 44 people.',
              '南半球有记录以来最强之飓风于2016年2月20日袭击斐济，致44人死亡。', start_month=2, start_day=20))
# Papua New Guinea
EVS.append(ev('Bougainville Civil War', '布干维尔内战', 'evt.civil_war', 1988, 1998, [(PNG, 'party', 'phase')],
              'The rising of the Bougainville Revolutionary Army against the Panguna mine and PNG rule (from November 1988), the declaration of the Interim Government (1990) and the blockade, until the ceasefire of 1998; about 15,000–20,000 dead.',
              '布干维尔革命军反对潘古纳铜矿与巴新统治而起事（1988年11月起），宣布临时政府（1990年）与封锁，至1998年停火；约1.5万至2万人死亡。', start_month=11))
EVS.append(ev('Sandline affair', '桑德莱恩事件', 'evt.revolt', 1997, 1997, [(PNG, 'party', '')],
              'The Chan government\'s contract with the mercenary firm Sandline International against the BRA provoked the army\'s revolt under Jerry Singirok and Chan\'s standing aside (March 1997).',
              '陈仲民政府与雇佣兵公司桑德莱恩国际签约对付布干维尔革命军，激起杰里·辛吉罗克所率军队之反抗，陈仲民被迫暂退（1997年3月）。', start_month=3))
EVS.append(ev('Lincoln Agreement', '林肯协议', 'evt.treaty', 1998, 1998, [(PNG, 'party', 'phase')],
              'Signed at Lincoln University, New Zealand (23 January 1998), it made the truce on Bougainville a permanent ceasefire under a regional Peace Monitoring Group, from 30 April 1998 (a descriptive name; enwiki "Bougainville Civil War").',
              '于新西兰林肯大学签署（1998年1月23日），使布干维尔之休战自1998年4月30日起转为由地区和平监察组监督之永久停火（描述性名称；英文维基“布干维尔内战”）。', start_month=1, start_day=23))
EVS.append(ev('Bougainville independence referendum', '布干维尔独立公投', 'evt.election', 2019, 2019, [(PNG, 'party', '')],
              'The non-binding referendum under the Bougainville Peace Agreement (23 November – 7 December 2019) gave 97.7% for independence; the outcome awaits ratification by the national Parliament.',
              '依《布干维尔和平协议》举行之无约束力公投（2019年11月23日至12月7日）以97.7%支持独立；其结果有待国民议会批准。', start_month=11, start_day=23))
# Solomon Islands
EVS.append(ev('Solomon Islands ethnic tensions', '所罗门群岛族群冲突', 'evt.civil_war', 1998, 2003, [(SLB, 'party', 'phase')],
              'The conflict between the Isatabu Freedom Movement of Guadalcanal and the Malaita Eagle Force (1998–2003), which forced Ulufaʻalu from office in the coup of 5 June 2000 and left the state bankrupt (enwiki "Solomon Islands ethnic violence" / "The Tensions").',
              '瓜达尔卡纳尔之伊萨塔布自由运动与马莱塔之鹰部队之冲突（1998—2003年），于2000年6月5日之政变中迫使乌卢法阿卢去职，使国家破产（英文维基“所罗门群岛族群暴力”）。'))
EVS.append(ev('Regional Assistance Mission to Solomon Islands', '所罗门群岛地区援助团', 'evt.treaty', 2003, 2017, [(SLB, 'affected', 'phase'), (AUS, 'party', ''), (NZL, 'party', ''), (PNG, 'party', ''), (RFJ, 'party', ''), (VUT, 'party', '')],
              'The Australian-led mission of the Pacific Islands Forum, invited by the government (24 July 2003 – 30 June 2017), which restored order and rebuilt the police and the public finances.',
              '应所罗门政府之邀、由澳大利亚主导之太平洋岛国论坛援助团（2003年7月24日至2017年6月30日），恢复秩序并重建警务与公共财政。', start_month=7, start_day=24))
EVS.append(ev('Solomon Islands switch of recognition to the People\'s Republic of China (2019)', '所罗门群岛改承认中华人民共和国（2019年）', 'evt.treaty', 2019, 2019, [(SLB, 'party', '')],
              'Solomon Islands ended its relations with Taiwan (from 1983) and recognised the People\'s Republic of China (September 2019); a security agreement with China followed in 2022 (a descriptive name; enwiki "China–Solomon Islands relations").',
              '所罗门群岛终止与台湾之关系（1983年起），承认中华人民共和国（2019年9月）；2022年与中国签订安全协议（描述性名称；英文维基“中国—所罗门群岛关系”）。'))
# Vanuatu
EVS.append(ev('Coconut War', '椰子战争', 'evt.revolt', 1980, 1980, [(VUT, 'party', '')],
              'Jimmy Stevens\'s Nagriamel movement declared Espiritu Santo independent as the Republic of Vemerana (May 1980); Papua New Guinean troops ended the rebellion after independence (August–September 1980).',
              '吉米·史蒂文斯之纳格里亚梅尔运动宣布圣埃斯皮里图岛独立为韦梅拉纳共和国（1980年5月）；独立后巴新军队平定叛乱（1980年8—9月）。', start_month=5))
EVS.append(ev('Fall of Walter Lini (1991)', '沃尔特·利尼下台（1991年）', 'evt.succession', 1991, 1991, [(VUT, 'party', 'phase')],
              'Prime Minister Walter Lini, in office since independence, was removed by a vote of no confidence after a split in the Vanuaʻaku Pati (6 September 1991) (a descriptive name; enwiki "Walter Lini").',
              '自独立以来执政之总理沃尔特·利尼于瓦努阿库党分裂后在不信任投票中被免（1991年9月6日）（描述性名称；英文维基“沃尔特·利尼”）。', start_month=9, start_day=6))
EVS.append(ev('Vanuatu bribery convictions and dissolution of Parliament (2015)', '瓦努阿图贿赂案定罪与议会解散（2015年）', 'evt.election', 2015, 2015, [(VUT, 'party', 'phase')],
              'Fourteen members of Parliament, among them the deputy prime minister, were convicted of bribery (October 2015); the president dissolved Parliament for a snap election (a descriptive name; enwiki "Politics of Vanuatu").',
              '包括副总理在内之十四名议员被判贿赂罪（2015年10月）；总统解散议会提前大选（描述性名称；英文维基“瓦努阿图政治”）。', start_month=10))
# Australia and New Zealand
EVS.append(ev('ANZUS Treaty', '澳新美同盟条约', 'evt.treaty', 1951, 1951, [(AUS, 'party', ''), (NZL, 'party', ''), (USA, 'party', '')],
              'The security treaty of Australia, New Zealand and the United States, signed at San Francisco (1 September 1951); the United States suspended its obligations to New Zealand in 1986 over the nuclear-free policy.',
              '澳大利亚、新西兰与美国之安全条约，于旧金山签署（1951年9月1日）；1986年美国因无核政策暂停对新西兰之义务。', start_month=9, start_day=1))
for y, name_en, name_zh, mo, dy, nen, nzh in [
        (1972, '1972 Australian federal election', '1972年澳大利亚联邦大选', 12, 2, 'Labor under Gough Whitlam ended 23 years of Coalition government (2 December 1972).', '高夫·惠特拉姆率工党结束联盟党连续23年之执政（1972年12月2日）。'),
        (1983, '1983 Australian federal election', '1983年澳大利亚联邦大选', 3, 5, 'Labor under Bob Hawke defeated the Fraser government (5 March 1983); the dollar was floated in December.', '鲍勃·霍克率工党击败弗雷泽政府（1983年3月5日）；同年12月澳元自由浮动。'),
        (1996, '1996 Australian federal election', '1996年澳大利亚联邦大选', 3, 2, 'The Coalition under John Howard defeated the Keating government (2 March 1996).', '约翰·霍华德率联盟党击败基廷政府（1996年3月2日）。'),
        (2007, '2007 Australian federal election', '2007年澳大利亚联邦大选', 11, 24, 'Labor under Kevin Rudd defeated the Howard government (24 November 2007).', '陆克文率工党击败霍华德政府（2007年11月24日）。')]:
    EVS.append(ev(name_en, name_zh, 'evt.election', y, y, [(AUS, 'party', 'phase')], nen, nzh, start_month=mo, start_day=dy))
EVS.append(ev('1975 Australian constitutional crisis', '1975年澳大利亚宪政危机', 'evt.succession', 1975, 1975, [(AUS, 'party', '')],
              'Governor-General Sir John Kerr dismissed Prime Minister Whitlam after the Senate blocked supply (11 November 1975) and appointed Malcolm Fraser caretaker.',
              '参议院阻挠拨款后，总督约翰·克尔于1975年11月11日罢免惠特拉姆总理，任命马尔科姆·弗雷泽为看守总理。', start_month=11, start_day=11))
EVS.append(ev('Australia Act 1986', '1986年澳大利亚法', 'evt.constitution', 1986, 1986, [(AUS, 'party', '')],
              'The Acts of the Australian and British parliaments, in force on 3 March 1986, ended the British Parliament\'s power to legislate for Australia and appeals to the Privy Council.',
              '澳大利亚与英国议会之法案，1986年3月3日生效，终止英国议会为澳大利亚立法之权及向枢密院之上诉。', start_month=3, start_day=3))
EVS.append(ev('1999 Australian republic referendum', '1999年澳大利亚共和公投', 'evt.election', 1999, 1999, [(AUS, 'party', '')],
              'The proposal for a republic with a president chosen by Parliament was rejected by 54.9% of voters and in every state (6 November 1999).',
              '由议会选任总统之共和方案遭54.9%选民及所有州否决（1999年11月6日）。', start_month=11, start_day=6))
EVS.append(ev('AUKUS', '奥库斯', 'evt.treaty', 2021, 2021, [(AUS, 'party', ''), (UK, 'party', ''), (USA, 'party', '')],
              'The security partnership of Australia, the United Kingdom and the United States announced on 15 September 2021, including nuclear-powered submarines for Australia.',
              '澳大利亚、英国与美国于2021年9月15日宣布之安全伙伴关系，包括为澳大利亚提供核动力潜艇。', start_month=9, start_day=15))
E727 = 'E00727'
d.link_event(E727, AUS, 'party', '', source=W)
EVS.append(ev('1984 New Zealand general election', '1984年新西兰大选', 'evt.election', 1984, 1984, [(NZL, 'party', 'phase')],
              'The snap election of 14 July 1984 brought David Lange\'s Labour government to power; a currency crisis followed and the deregulation of "Rogernomics" began.',
              '1984年7月14日提前大选使戴维·朗伊之工党政府上台；随即发生货币危机，“罗杰经济学”之放松管制开始。', start_month=7, start_day=14))
EVS.append(ev('1996 New Zealand general election', '1996年新西兰大选', 'evt.election', 1996, 1996, [(NZL, 'party', 'phase')],
              'The first election under mixed-member proportional representation (12 October 1996), adopted in the referendum of 1993.',
              '首次依1993年公投所采之混合比例代表制举行之大选（1996年10月12日）。', start_month=10, start_day=12))
EVS.append(ev('2011 Christchurch earthquake', '2011年基督城地震', 'evt.natural_disaster', 2011, 2011, [(NZL, 'affected', '')],
              'The earthquake of 22 February 2011 killed 185 people and destroyed much of central Christchurch.',
              '2011年2月22日之地震致185人死亡，摧毁基督城市中心大部。', start_month=2, start_day=22))
EVS.append(ev('Christchurch mosque shootings', '基督城清真寺枪击案', 'evt.mass_atrocity', 2019, 2019, [(NZL, 'affected', '')],
              'A white-supremacist gunman killed 51 people at two mosques in Christchurch (15 March 2019); semi-automatic weapons were banned within a month.',
              '一名白人至上主义枪手于基督城两座清真寺杀害51人（2019年3月15日）；一月之内即禁止半自动武器。', start_month=3, start_day=15))
d.link_event('E01649', VUT, 'affected', 'phase', note_en='The cyclone struck Vanuatu hardest (13–14 March 2015)', note_zh='飓风对瓦努阿图打击最重（2015年3月13—14日）', source=W)
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 9. exclusions (§2a; S147 tested groups and records)
XL = lambda **kw: d.add_exclusion(**kw)
XL(name_en='Lau under Maʻafu (Tui Lau)', name_zh='马阿富治下之劳群岛（图伊劳）', start=1848, end=1871, region_id=MEL, outcome='i5_v1', related_polity_id=KOF, source='enwiki;britannica_fiji',
   reason_en='Enele Maʻafu, cousin of King George Tupou I, went to Lakeba (1848) as the Tongan king\'s representative and governor of the Tongans in Fiji, conquered the Moala islands for the Tui Nayau and dominated northern and eastern Fiji; he held his authority from the Tongan king until Tonga disclaimed sovereignty over Fijian territory (June 1868) (I5 V1). Made Tui Lau by the Lauan chiefs (February 1869), he ruled for two years until Lau entered the Kingdom of Fiji (1871), too short a span for a polity of its own. The Tui Nayau\'s Lau before 1848 was not screened separately (S150)',
   reason_zh='恩内莱·马阿富为国王乔治·图普一世之堂弟，1848年以汤加国王代表及在斐济汤加人总督之身份至拉肯巴，为图伊瑙亚征服莫阿拉诸岛，并支配斐济北部与东部；其权力受自汤加国王，至汤加放弃对斐济领土之主权（1868年6月）止（I5 V1）。1869年2月劳群岛诸酋立为图伊劳，统治二年即随劳群岛并入斐济王国（1871年），存续过短，不成独立政权。1848年以前图伊瑙亚之劳群岛未单独筛查（S150）')
XL(name_en='Confederacy of Independent Kingdoms of Viti', name_zh='维提独立诸王国邦联', start=1865, end=1867, region_id=MEL, outcome='non_polity', related_polity_id=KOF, source='enwiki;worldstatesmen_fiji',
   reason_en='A council of the leading chiefs (Bau, Bua, Cakaudrove, Lakeba, Macuata, Naduri, Rewa) formed at Levuka under the British consul\'s encouragement (8 May 1865), meeting yearly under Cakobau\'s chairmanship; it broke up in May 1867. It had no standing common institutions acting externally (I5 v1.12): an alliance of the member states, which continue on their own (S150)',
   reason_zh='在英国领事鼓励下于莱武卡组成之主要酋长会议（包岛、布阿、卡考德罗韦、拉肯巴、马夸塔、纳杜里、雷瓦；1865年5月8日），每年由萨空鲍主持开会；1867年5月解体。其无对外行动之常设共同机构（I5 v1.12）：为成员国之同盟，各成员自行延续（S150）')
XL(name_en='Tovata (Confederation of Lau)', name_zh='托瓦塔（劳群岛联盟）', start=1867, end=1871, region_id=MEL, outcome='non_polity', related_polity_id=KOF, source='enwiki;worldstatesmen_fiji',
   reason_en='Maʻafu\'s confederation of Lau, Cakaudrove, Bua and Macuata (14 February / 2 May 1867), a league of equal chiefs with the British consul as its prime minister; it was "not a success" (enwiki) and had no lasting common institutions (I5 v1.12); its members entered the Kingdom of Fiji in 1871 (S150)',
   reason_zh='马阿富所建劳群岛、卡考德罗韦、布阿与马夸塔之联盟（1867年2月14日/5月2日），为平等诸酋之同盟，以英国领事为总理；“并不成功”（英文维基），无持久之共同机构（I5 v1.12）；其成员于1871年并入斐济王国（S150）')
XL(name_en='Bougainville Interim Government (Republic of Bougainville)', name_zh='布干维尔临时政府（布干维尔共和国）', start=1990, end=1997, region_id=MEL, outcome='i1', related_polity_id=PNG, source='enwiki',
   reason_en='Francis Ona declared Bougainville independent (17 May 1990) after PNG forces withdrew; PNG retook Buka and parts of the island from 1990–1992 and blockaded the rest until the truce of 1997. The Interim Government had little power: BRA units and allied gangs did not obey it, so the control was not the proclaimed government\'s own (R4 a, standards v1.48) (S150)',
   reason_zh='巴新军队撤出后，弗朗西斯·奥纳宣布布干维尔独立（1990年5月17日）；1990—1992年巴新收复布卡及本岛部分地区，并封锁其余部分至1997年休战。临时政府权力甚微：布干维尔革命军各部与附从团伙不听其命，故控制并非所宣告政府自身所有（R4 a，标准v1.48）（S150）')
XL(name_en='Other Fijian matanitu (Macuata, Bua, Nadroga, Lakeba under the Tui Nayau)', name_zh='斐济其他马塔尼图（马夸塔、布阿、纳德罗加、图伊瑙亚之拉肯巴）', start=1800, end=1871, start_precision='circa', region_id=MEL, outcome='defer', related_polity_id=KOF, source='worldstatesmen_fiji;fijitimes_bau',
   reason_en='Named among the principal Fijian kingdoms of the 1800s (The Fiji Times, after Sahlins) and listed by WorldStatesmen (Bua 1800–1874, Macuata 1841–1874, Lakeba to 1874), but not in the S147 screen; to be tested under R1 a with the deferred records at the Stage 3 close (S150)',
   reason_zh='为19世纪斐济主要王国之列（《斐济时报》，据萨林斯），并见于WorldStatesmen（布阿1800—1874年、马夸塔1841—1874年、拉肯巴至1874年），但未列入S147筛查；留待第三阶段收尾时与暂缓诸项一并依R1 a检验（S150）')
if A2:
    XL(name_en='Rewa (Roko Tui Dreketi)', name_zh='雷瓦（罗科图伊德雷凯蒂）', start=1825, end=1871, start_precision='circa', region_id=MEL, outcome='i1', related_polity_id=KOF, source='enwiki;worldstatesmen_fiji;maa_fiji;fijitimes_bau',
       reason_en='Rewa, head of the Burebasaga confederacy, was more powerful than Bau until about 1820, but its paramountcy is dated only from Roko Tabaivalu (1825–1839): the title was contested by several claimants in 1839–1845, Bau sacked Rewa (1845), no holder is dated between Qaraniqio\'s death (1855) and 1885, and the chiefs of Rewa acknowledged Cakobau as supreme ruler (12 December 1859). A dated, undisputed paramountcy of about 14 years does not meet the R1 a test (S150 D2 a)',
       reason_zh='雷瓦为布雷巴萨加联盟之首，至约1820年强于包岛，但其最高首领仅自罗科·塔拜瓦卢（1825—1839年）起有年代：1839—1845年诸人争位，包岛焚掠雷瓦（1845年），自卡拉尼基奥去世（1855年）至1885年无有年代之持号者，且雷瓦诸酋于1859年12月12日承认萨空鲍为最高统治者。有年代且无争之最高统治仅约14年，不符R1 a（S150 D2 a）')
if not A1:
    XL(name_en='Cakaudrove (Tui Cakau)', name_zh='卡考德罗韦（图伊萨考）', start=1829, end=1871, start_precision='circa', region_id=MEL, outcome='i1', related_polity_id=KOF, source='enwiki;worldstatesmen_fiji',
       reason_en='The Tui Cakau ruled Taveuni and south-eastern Vanua Levu from Somosomo, but the list before 1845 rests on one undated reign (Yavala, c. 1829–1845), and Cakaudrove fought and allied as a member of the Bau and Lau systems rather than as a paramountcy over several districts with appointed chiefs (S150 D1 b)',
       reason_zh='图伊萨考自索莫索莫统治塔韦乌尼与瓦努阿岛东南部，但1845年以前之列表仅有一位年代不确之统治者（亚瓦拉，约1829—1845年），且卡考德罗韦作为包岛与劳群岛体系之成员征战结盟，而非经委任酋长统治数区之最高政权（S150 D1 b）')

# ------------------------------------------------------------------ 10. flags (§7c, strict; rows in notes/review/S3-G03-flag-check.csv)
F = lambda pid, s, e, f, en, zh, nen, nzh, ev_='official', cert='probable': d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source='enwiki', name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)
F(KOF, 1871, 1874, 'Flag of the Kingdom of Fiji (1871-1874).svg', 'Flag of the Kingdom of Fiji', '斐济王国旗', 'Blue and white vertical stripes with a red shield bearing a white dove, adopted by the government before the cession (enwiki "Flag of Fiji"); dated 1871–1874 in the enwiki infobox.', '蓝白竖条，中有红盾饰白鸽，割让以前政府所采（英文维基“斐济国旗”）；英文维基信息框定为1871—1874年。', ev_='attested')
F(FJR, 1970, 1987, 'Flag of Fiji.svg', 'Flag of Fiji', '斐济国旗', 'Light blue ensign with the Union Jack and the shield of the arms, adopted on 10 October 1970.', '浅蓝船旗，饰英国国旗与国徽盾，1970年10月10日采用。')
F(RFJ, 1987, '', 'Flag of Fiji.svg', 'Flag of Fiji', '斐济国旗', 'The flag of 1970, unchanged after the proclamation of the republic; a change announced in 2013 was abandoned in 2016.', '1970年国旗，宣告共和后未变；2013年宣布之更换计划于2016年放弃。')
F(PNG, 1975, '', 'Flag of Papua New Guinea.svg', 'Flag of Papua New Guinea', '巴布亚新几内亚国旗', 'Red and black diagonal halves with the bird of paradise and the Southern Cross, designed by Susan Karike and adopted on 1 July 1971; recorded from independence.', '红黑斜分，饰天堂鸟与南十字星，苏珊·卡里克设计，1971年7月1日采用；自独立起记录。')
F(SLB, 1978, '', 'Flag of the Solomon Islands.svg', 'Flag of Solomon Islands', '所罗门群岛国旗', 'Blue and green triangles divided by a yellow diagonal with five white stars, adopted on 18 November 1977; recorded from independence.', '蓝绿二三角以黄色斜带分隔，饰五颗白星，1977年11月18日采用；自独立起记录。')
F(VUT, 1980, '', 'Flag of Vanuatu (official).svg', 'Flag of Vanuatu', '瓦努阿图国旗', 'Red and green with a black triangle, a yellow Y and a boar\'s tusk with namele leaves, adopted on 18 February 1980; recorded from independence.', '红绿二色，饰黑色三角、黄色Y形及环形野猪獠牙与纳梅莱叶，1980年2月18日采用；自独立起记录。')
F(AUS, 1942, '', 'Flag of Australia (converted).svg', 'Flag of Australia', '澳大利亚国旗', 'Blue Ensign with the Union Jack, the seven-pointed Commonwealth Star (from 1908) and the Southern Cross; the design of 1903–1908, confirmed as the national flag by the Flags Act 1953; recorded from the polity\'s start.', '蓝船旗，饰英国国旗、七角联邦星（1908年起）与南十字星；1903—1908年之设计，经1953年《国旗法》确认为国旗；自本政权之始记录。')
F(NZL, 1947, '', 'Flag of New Zealand.svg', 'Flag of New Zealand', '新西兰国旗', 'Blue Ensign with the four red stars of the Southern Cross, the national flag from 1902 (Flags, Emblems, and Names Protection Act 1981); kept after the referendums of 2015–2016; recorded from the polity\'s start.', '蓝船旗饰南十字四颗红星，1902年起为国旗（1981年《旗帜、徽章与名称保护法》）；2015—2016年公投后保留；自本政权之始记录。')

# ------------------------------------------------------------------ 11. administrations (W10, standards v1.46 §7b D13): non-polity territories over the batch's land
def ADM(en, zh, typ, s, e, admins, codes, src, nen, nzh, native='', cert='certain', wd=''):
    kw = dict(present_day_codes=codes, certainty=cert, note_en=nen, note_zh=nzh)
    if native:
        kw['native_polity_id'] = native
    if wd:
        kw['wikidata'] = wd
    return d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=admins, source=src, **kw)
ADMIN = []
# Fiji
ADMIN.append(ADM('Colony of Fiji', '斐济殖民地', 'colony', 1874, 1970, [UK], 'FJI', 'enwiki;britannica_fiji',
    'British crown colony from the Deed of Cession (10 October 1874) to independence (10 October 1970); Indian indentured labour 1879–1916; Rotuma attached from 1881.', '自《割让契约》（1874年10月10日）至独立（1970年10月10日）为英国直辖殖民地；1879—1916年输入印度契约劳工；1881年起附罗图马。', wd='Q5148320'))
# Papua New Guinea
ADMIN.append(ADM('British New Guinea', '英属新几内亚', 'protectorate', 1884, 1888, [UK], 'PNG', 'enwiki',
    'Protectorate proclaimed over south-eastern New Guinea at Port Moresby (6 November 1884), at the urging of Queensland; annexed as a colony in 1888 (next row).', '应昆士兰之请，于莫尔兹比港宣布对新几内亚东南部之保护（1884年11月6日）；1888年兼并为殖民地（见下一行）。', wd='Q2645837'))
ADMIN.append(ADM('Colony of British New Guinea', '英属新几内亚殖民地', 'colony', 1888, 1906, [UK], 'PNG', 'enwiki',
    'Crown colony from 4 September 1888, financed by Queensland, New South Wales and Victoria; transferred to the Commonwealth of Australia as the Territory of Papua (1906).', '1888年9月4日起为直辖殖民地，由昆士兰、新南威尔士与维多利亚出资；1906年移交澳大利亚联邦为巴布亚领地。'))
ADMIN.append(ADM('Territory of Papua', '巴布亚领地', 'colony', 1906, 1949, [UK, AUS], 'PNG', 'enwiki',
    'Australian territory from 1 September 1906 (Papua Act); administered with New Guinea from 1942 under military rule and merged into the Territory of Papua and New Guinea (1949). Australia, a dominion before it adopted the Statute of Westminster, is counted with the United Kingdom to 1942 (§7b D2).', '1906年9月1日起为澳大利亚领地（《巴布亚法》）；1942年起与新几内亚同受军事管制，1949年并入巴布亚和新几内亚领地。澳大利亚采纳《威斯敏斯特法令》前为自治领，1942年以前计入英国（§7b D2）。', wd='Q530560'))
ADMIN.append(ADM('German New Guinea', '德属新几内亚', 'colony', 1884, 1914, [GER], 'PNG;SLB', 'enwiki',
    'Kaiser-Wilhelmsland and the Bismarck Archipelago under the German New Guinea Company (protectorate from 1884–1885) and the Reich (colony from 1899), with Bougainville and the northern Solomons (Choiseul, Santa Isabel and the Shortlands until 1899–1900); occupied by Australia in September 1914.', '德属新几内亚公司（1884—1885年起之保护领）与帝国（1899年起之殖民地）治下之威廉皇帝领与俾斯麦群岛，含布干维尔与所罗门群岛北部（舒瓦瑟尔、圣伊莎贝尔与肖特兰诸岛至1899—1900年）；1914年9月为澳大利亚占领。', wd='Q165008'))
ADMIN.append(ADM('Australian occupation of German New Guinea', '澳大利亚占领德属新几内亚', 'military_occupation', 1914, 1921, [UK], 'PNG', 'enwiki',
    'The Australian Naval and Military Expeditionary Force took Rabaul in September 1914 and held the colony under military administration until the mandate (9 May 1921); counted with the United Kingdom (§7b D2).', '澳大利亚海陆远征军于1914年9月攻取拉包尔，以军政治理该殖民地至委任统治开始（1921年5月9日）；计入英国（§7b D2）。'))
ADMIN.append(ADM('Territory of New Guinea', '新几内亚领地', 'mandate', 1921, 1949, [UK, AUS], 'PNG', 'enwiki',
    'League of Nations C-class mandate conferred on the British Empire and administered by Australia (from 9 May 1921), a UN trust territory from 1946; counted with the United Kingdom to 1942, then with Australia.', '授予大英帝国并由澳大利亚治理之国际联盟丙类委任统治地（1921年5月9日起），1946年起为联合国托管领土；1942年以前计入英国，其后计入澳大利亚。', wd='Q1443945'))
ADMIN.append(ADM('Japanese occupation of New Guinea', '日本占领新几内亚', 'military_occupation', 1942, 1945, [JAP], 'PNG;SLB', 'enwiki',
    'Japan took Rabaul (January 1942), the north coast of New Guinea, Bougainville and the Solomons; the New Guinea and Solomon Islands campaigns drove it back, and the last garrisons surrendered in September 1945.', '日本攻占拉包尔（1942年1月）、新几内亚北岸、布干维尔与所罗门群岛；经新几内亚与所罗门群岛诸战役被逐退，最后守军于1945年9月投降。', wd='Q2276692'))
ADMIN.append(ADM('Territory of Papua and New Guinea', '巴布亚和新几内亚领地', 'trust_territory', 1949, 1975, [AUS], 'PNG', 'enwiki',
    'The administrative union of the Territory of Papua and the UN trust territory of New Guinea under Australia (Papua and New Guinea Act 1949), self-governing from 1 December 1973 and independent on 16 September 1975.', '澳大利亚治下巴布亚领地与联合国托管之新几内亚之行政联合（1949年《巴布亚和新几内亚法》），1973年12月1日起自治，1975年9月16日独立。', wd='Q2301972'))
# Solomon Islands
ADMIN.append(ADM('British Solomon Islands Protectorate', '英属所罗门群岛保护国', 'protectorate', 1893, 1978, [UK], 'SLB', 'enwiki',
    'Protectorate declared over the southern Solomons (1893), enlarged by the islands ceded by Germany (1899–1900); self-governing from 1976, independent on 7 July 1978.', '1893年宣布对所罗门群岛南部之保护，后加入德国所让诸岛（1899—1900年）；1976年起自治，1978年7月7日独立。', wd='Q13410267'))
ADMIN.append(ADM('Japanese occupation of the Solomon Islands', '日本占领所罗门群岛', 'military_occupation', 1942, 1945, [JAP], 'SLB', 'enwiki',
    'Japan occupied Tulagi and Guadalcanal (May–July 1942) and the western islands; the Guadalcanal campaign (1942–1943) and the later campaigns ended the occupation by 1945.', '日本占领图拉吉与瓜达尔卡纳尔（1942年5—7月）及西部诸岛；瓜达尔卡纳尔战役（1942—1943年）及其后诸战役至1945年终结占领。', wd='Q98355578'))
# Vanuatu
ADMIN.append(ADM('Anglo-French Joint Naval Commission for the New Hebrides', '英法新赫布里底联合海军委员会', 'condominium', 1887, 1906, [UK, FR3], 'VUT', 'enwiki',
    'British and French naval officers jointly policed the islands for the protection of their nationals under the convention of 16 November 1887, until the condominium (1906).', '依1887年11月16日之协约，英法海军军官共同维持诸岛治安以保护本国侨民，至共管（1906年）。'))
ADMIN.append(ADM('New Hebrides Condominium', '新赫布里底共管地', 'condominium', 1906, 1980, [UK, FR3, FR4, FR5], 'VUT', 'enwiki;cliopatria',
    'Anglo-French condominium from the convention of 20 October 1906 (protocol of 1914), with two administrations, two police forces and a Joint Court, until independence as Vanuatu (30 July 1980). Counted to the United Kingdom, listed first (§7b D13); Free France held the French share from 1940 (not a polity: the Third Republic is listed to 1940, the Fourth from 1946).', '依1906年10月20日协约（1914年议定书）之英法共管地，设两套行政、两支警察与联合法院，至以瓦努阿图之名独立（1980年7月30日）。计入首列之英国（§7b D13）；1940年起自由法国持有法方份额（非政权：第三共和国列至1940年，第四共和国自1946年）。', wd='Q752431'))
# Australia
for en, zh, s, e, wd, nen, nzh in [
        ('Colony of New South Wales', '新南威尔士殖民地', 1788, 1901, 'Q18348382', 'From the First Fleet at Sydney Cove (26 January 1788); responsible government from 1856; an original state of the federation (1901). Van Diemen\'s Land, Victoria, Queensland and New Zealand were separated from it.', '自第一舰队抵达悉尼湾（1788年1月26日）起；1856年起责任政府；1901年为联邦创始州之一。范迪门之地、维多利亚、昆士兰与新西兰皆自其析出。'),
        ('Van Diemen\'s Land (Colony of Tasmania)', '范迪门之地（塔斯马尼亚殖民地）', 1825, 1901, 'Q1780114', 'Separated from New South Wales (3 December 1825); renamed Tasmania (1856); a state from 1901.', '自新南威尔士析出（1825年12月3日）；1856年更名塔斯马尼亚；1901年起为州。'),
        ('Swan River Colony (Western Australia)', '天鹅河殖民地（西澳大利亚）', 1829, 1901, 'Q1162123', 'Founded in 1829, responsible government from 1890; a state from 1901.', '1829年建立，1890年起责任政府；1901年起为州。'),
        ('Province of South Australia', '南澳大利亚省', 1836, 1901, 'Q113324452', 'Proclaimed on 28 December 1836 as a free settlement; a state from 1901.', '1836年12月28日宣告为自由移民殖民地；1901年起为州。'),
        ('Colony of Victoria', '维多利亚殖民地', 1851, 1901, 'Q56850459', 'Separated from New South Wales (1 July 1851), the gold-rush colony; a state from 1901.', '自新南威尔士析出（1851年7月1日），淘金热之殖民地；1901年起为州。'),
        ('Colony of Queensland', '昆士兰殖民地', 1859, 1901, 'Q28401203', 'Separated from New South Wales (6 June 1859); a state from 1901.', '自新南威尔士析出（1859年6月6日）；1901年起为州。')]:
    ADMIN.append(ADM(en, zh, 'colony', s, e, [UK], 'AUS', 'enwiki', nen, nzh, wd=wd))
ADMIN.append(ADM('Commonwealth of Australia (dominion)', '澳大利亚联邦（自治领）', 'colony', 1901, 1942, [UK], 'AUS', 'enwiki',
    'The federation of 1 January 1901, a self-governing dominion whose foreign relations followed Britain\'s until it adopted the Statute of Westminster (1942; I2 T1, S62); counted with the United Kingdom (§7b D2).', '1901年1月1日成立之联邦，为自治领，其对外关系从属英国，至采纳《威斯敏斯特法令》（1942年；I2 T1，S62）；计入英国（§7b D2）。'))
# New Zealand (the Kīngitanga's land after 1881 is under the colony)
ADMIN.append(ADM('Colony of New Zealand', '新西兰殖民地', 'colony', 1841, 1907, [UK], 'NZL', 'enwiki',
    'From the Treaty of Waitangi (1840; part of New South Wales until 3 May 1841) a separate crown colony, with responsible government from 1856; the King Country under the Kīngitanga outside its effective rule until 1881; dominion status in 1907.', '自《怀唐伊条约》（1840年；至1841年5月3日隶属新南威尔士）起为独立之直辖殖民地，1856年起责任政府；国王领地在毛利王国治下，至1881年不受其实际统治；1907年获自治领地位。', wd='Q5148518'))
ADMIN.append(ADM('Dominion of New Zealand', '新西兰自治领', 'colony', 1907, 1947, [UK], 'NZL', 'enwiki',
    'Dominion from 26 September 1907 until it adopted the Statute of Westminster (25 November 1947; I2 T1, S62); counted with the United Kingdom (§7b D2).', '1907年9月26日起为自治领，至采纳《威斯敏斯特法令》（1947年11月25日；I2 T1，S62）；计入英国（§7b D2）。', wd='Q2594990'))

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(KOF, 'Kingdom of Fiji', 'same', 'Q17515160', 'Snapshots 1871–1876 (21,696 km²); the end is two years late (cession 1874): date_check', '快照1871—1876年（21,696平方公里）；终年晚二年（1874年割让）：date_check')
CW(FJR, 'Republic of Fiji', 'part', 'Q712', 'Cliopatria\'s entity for Fiji from 1973 (the realm of 1970–1987 and the republic in one entity)', 'Cliopatria之斐济实体自1973年（1970—1987年之英联邦王国与共和国为同一实体）')
CW(RFJ, 'Republic of Fiji', 'part', 'Q712', 'Snapshots 1973–2024 (21,696 km² with waters); the republic from 1987', '快照1973—2024年（含水域21,696平方公里）；共和国自1987年')
CW(PNG, 'Papua New Guinea', 'same', 'Q691', 'Snapshots 1946–2024 (483,568 km²); this polity from 1975, the Australian territories before (date_check)', '快照1946—2024年（483,568平方公里）；本政权自1975年，此前为澳大利亚领地（date_check）')
CW(SLB, 'Solomon Islands', 'same', 'Q685', 'Snapshots 1979–2024 (37,719 km² with waters)', '快照1979—2024年（含水域37,719平方公里）')
CW(VUT, 'Vanuatu', 'same', 'Q686', 'Snapshots 1983–2024 (16,885 km² with waters); this polity from 1980', '快照1983—2024年（含水域16,885平方公里）；本政权自1980年')
CW(AUS, 'Commonwealth of Australia', 'same', 'Q408', 'Snapshots 1905–2024; this polity from 1942 (nominal start 1901): date_check as noted in S147', '快照1905—2024年；本政权自1942年（名义起始1901年）：date_check，见S147')
CW(NZL, 'New Zealand', 'same', 'Q664', 'Snapshots 1948–2024 (296,500 km² with the outlying islands); this polity from 1947', '快照1948—2024年（含外围岛屿296,500平方公里）；本政权自1947年')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #26 Republic of Ghana 1993– (a typical
#     current state); for the region the B1 and B2 kingdoms (S148–S149) and the G02 island states.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
T_STONE = g('C', 'Stone-tool Fijian technology with large double-hulled war canoes (drua).', '斐济石器技术，有大型双体战船（德鲁阿）。')
TD = g('D', 'Little modern industry or technical capacity; imports equipment.', '现代工业与技术能力甚少；设备依赖进口。')
TC = g('C', 'Adopts the standard technology of its time.', '采用当代通行技术。')
MD = g('D', 'No army; defence by treaty partners.', '无军队；防务依赖条约伙伴。')
F_CULT = g('C', 'Fijian chiefly culture of kava rites, tapa and canoe-building, of regional reach.', '斐济酋长文化：卡瓦仪式、塔帕布与造船，影响及于区域。')
RT = {}
RT[BAU] = {1770: CC(le('C', 'tribute and exchange among the Kubuna villages.', '库布纳诸村之贡赋与交换。'), le('C', 'war canoes of a small chiefly island.', '小酋长岛之战船。'), F_CULT, T_STONE, le('C', 'Vunivalu beside the sacred Roko Tui Bau.', '瓦尼瓦卢与神圣之罗科图伊包并立。'), le('C', 'customary order.', '习惯秩序。')),
           1808: CC(g('C', 'Sandalwood and bêche-de-mer trade with foreign ships.', '与外国船只之檀香木与海参贸易。'), g('B', 'Muskets and war fleets made Bau the strongest power in Fiji.', '火枪与战船队使包岛成为斐济最强之国。'), F_CULT, g('C', 'Adopted muskets from castaways and traders.', '自漂流者与商人处采用火枪。'),
                    g('C', 'Subject districts held through their chiefs; coup of 1832.', '经属地酋长控制诸区；1832年政变。'), le('C', 'war and raiding.', '战争与劫掠。')),
           1837: CC(g('C', 'Trade monopoly with Levuka\'s European settlers.', '与莱武卡欧洲移民之贸易垄断。'), g('B', 'Dominated western Fiji; defeated Rewa after twelve years of war.', '支配斐济西部；经十二年战争击败雷瓦。'), F_CULT, T_STONE,
                    g('C', 'Cakobau ruled through his father and allied chiefs.', '萨空鲍借其父与盟酋施政。'), g('D', 'Constant warfare and ritual killing of captives.', '战事不断，俘虏遭仪式性杀戮。')),
           1855: CC(g('C', 'Cotton planters and debts to foreign claimants.', '棉花种植园主与对外国索赔者之债务。'), g('B', 'Leading military power of Fiji, with Tongan allies.', '斐济首要军事力量，有汤加盟友。'), g('C', 'Methodist Christianity spread from Bau, Fiji\'s oldest church.', '循道会基督教自包岛传播，有斐济最古老之教堂。'), T_STONE,
                    g('C', 'Tui Viti claim accepted abroad but contested by chiefs.', '图伊维提之号为外国承认，但为诸酋所争。'), g('C', 'Mission schools; cannibalism abandoned.', '传教学校；弃绝食人之俗。'))}
RT[KIN] = {1858: CC(g('C', 'Māori flour mills and farm trade with Auckland.', '毛利人磨坊与对奥克兰之农产贸易。'), g('C', 'Kingite warriors aided Te Āti Awa in Taranaki.', '王党战士援助塔拉纳基之特阿蒂阿瓦部。'), g('B', 'Te Hokioi, a Māori newspaper, and a pan-tribal monarchy.', '毛利语报纸《特霍基奥伊》与跨部落君主制。'), TC,
                    g('B', 'Council, laws, magistrates and police: a parallel government.', '会议、法律、治安法官与警察：并行之政府。'), g('C', 'Customary welfare and mission schooling.', '习惯之福利与传教教育。')),
           1863: CC(g('D', 'Loss of the Waikato farms to confiscation.', '怀卡托农地被没收而失。'), g('C', 'Pā defences at Rangiriri and Ōrākau; defeated.', '兰吉里里与奥拉卡乌之堡垒防御；战败。'), g('C', 'Pai Mārire faith and the king\'s sayings.', '派马里雷信仰与国王之箴言。'), TC,
                    g('C', 'King\'s rule behind the aukati, colonial law excluded.', '国王于奥卡蒂之后施政，殖民法律不得入。'), g('D', 'Refugees from the confiscated Waikato.', '怀卡托被没收后之难民。'))}
if CAK:
    RT[CAK] = {1829: CC(le('C', 'tribute from Taveuni and the Vanua Levu districts.', '塔韦乌尼与瓦努阿岛诸区之贡赋。'), g('C', 'War canoes; fought Bau in 1846.', '战船；1846年与包岛交战。'), F_CULT, T_STONE, le('C', 'Tui Cakau over subordinate chiefs.', '图伊萨考统领属下酋长。'), le('C', 'customary order.', '习惯秩序。')),
               1854: CC(g('C', 'Cotton planters settled on Taveuni.', '棉花种植园主定居塔韦乌尼。'), g('C', 'Allied with Maʻafu against Macuata.', '与马阿富结盟攻马夸塔。'), F_CULT, T_STONE, g('C', 'Joined the Confederacy (1865) and the Tovata (1867).', '加入邦联（1865年）与托瓦塔（1867年）。'), le('C', 'mission schools.', '传教学校。'))}
if REW:
    RT[REW] = {1825: CC(le('C', 'delta gardens and coastal trade.', '三角洲园圃与沿海贸易。'), g('C', 'Led the Burebasaga against Bau.', '率布雷巴萨加对抗包岛。'), F_CULT, T_STONE, g('D', 'Succession contested by rival claimants, 1839–1845.', '1839—1845年诸人争位。'), le('C', 'customary order.', '习惯秩序。')),
               1845: CC(le('C', 'war economy.', '战时经济。'), g('C', 'Held out against Bau until 1855.', '抵抗包岛至1855年。'), F_CULT, T_STONE, le('C', 'Roko Tui Dreketi under siege.', '被围之罗科图伊德雷凯蒂。'), g('D', 'Town sacked in 1845.', '1845年城镇被焚掠。'))}
RT[KOF] = {1871: CC(g('D', 'Government overspending led to unmanageable debt.', '政府超支致债务无法偿还。'), g('D', 'Small armed constabulary; relied on chiefs\' levies.', '小规模武装警察；依赖诸酋之征兵。'), g('C', 'Methodist Fijian culture with a written standard.', '有书面标准之循道会斐济文化。'), g('D', 'Little technology beyond imported tools.', '除输入之工具外技术甚少。'),
                    g('C', 'First all-Fiji government, dominated by settlers.', '首个全斐济政府，由移民主导。'), g('D', 'Labour trade abuses (the brig Carl).', '劳工贸易之暴行（“卡尔号”双桅船）。'))}
RT[FJR] = {1970: CC(g('C', 'Sugar and tourism exports; upper-middle income.', '糖与旅游出口；中高收入。'), g('C', 'Army served in UN peacekeeping in Lebanon from 1978.', '军队自1978年参加黎巴嫩之联合国维和。'), g('C', 'Rugby, kava and church culture; regional reach.', '橄榄球、卡瓦与教会文化；影响及于区域。'), TC,
                    g('B', 'Parliamentary government for seventeen years until 1987.', '议会政府持续十七年至1987年。'), g('B', 'High literacy and life expectancy for the Pacific.', '识字率与预期寿命在太平洋地区为高。'))}
RT[RFJ] = {1987: CC(g('C', 'Sugar and tourism; investment fell after the coups.', '糖与旅游；政变后投资减少。'), g('C', 'Army staged two coups; UN peacekeeping continued.', '军队发动两次政变；联合国维和继续。'), g('C', 'Rugby and church culture.', '橄榄球与教会文化。'), TC,
                    g('D', 'Appointed interim government; ethnic constitution of 1990.', '委任之临时政府；1990年族群宪法。'), g('C', 'Medium human development; heavy emigration of skilled workers.', '人类发展中等；技术人员大量外移。')),
           1992: CC(g('C', 'Sugar, garments and tourism; upper-middle income.', '糖、成衣与旅游；中高收入。'), g('C', 'UN peacekeeping in Lebanon and Sinai.', '黎巴嫩与西奈之联合国维和。'), g('C', 'Rugby sevens and church culture.', '七人制橄榄球与教会文化。'), TC,
                    g('C', 'Elected parliaments; the 1997 constitution.', '民选议会；1997年宪法。'), g('C', 'Medium-high human development (HDI about 0.66).', '人类发展中上（指数约0.66）。')),
           2000: CC(g('C', 'Tourism grew; sugar declined after preferences ended.', '旅游增长；优惠终止后糖业衰退。'), g('C', 'Army mutiny (2000) and peacekeeping in Iraq.', '军队兵变（2000年）与伊拉克维和。'), g('C', 'Won the Rugby World Cup Sevens (2005).', '赢得七人制橄榄球世界杯（2005年）。'), TC,
                    g('C', 'Elected governments after the 2000 hostage crisis.', '2000年人质危机后之民选政府。'), g('C', 'Medium-high human development.', '人类发展中上。')),
           2006: CC(g('C', 'Tourism-led economy; slow growth.', '以旅游为主之经济；增长缓慢。'), g('C', 'Army ruled the state; peacekeeping on the Golan.', '军队掌政；戈兰高地维和。'), g('C', 'Rugby sevens and church culture.', '七人制橄榄球与教会文化。'), TC,
                    g('D', 'Military government; suspended from the Commonwealth (2009–2014).', '军政府；被暂停英联邦成员资格（2009—2014年）。'), g('C', 'Medium-high human development.', '人类发展中上。')),
           2014: CC(g('C', 'Tourism and remittances; upper-middle income.', '旅游与侨汇；中高收入。'), g('C', 'UN peacekeeping on the Golan and in the Sinai.', '戈兰高地与西奈之联合国维和。'), g('B', 'Olympic rugby sevens champions in 2016 and 2021.', '2016与2021年奥运七人制橄榄球冠军。'), TC,
                    g('C', 'Elected governments; peaceful change of government (2022).', '民选政府；和平政权更替（2022年）。'), g('B', 'High human development (HDI about 0.73).', '人类发展高（指数约0.73）。'))}
RT[PNG] = {1975: CC(g('C', 'Copper and gold from Panguna and Ok Tedi.', '潘古纳与奥克泰迪之铜金。'), g('D', 'Small defence force; no external operations.', '小规模国防军；无对外行动。'), g('C', 'Over 800 languages and the Sepik art traditions.', '八百余种语言与塞皮克艺术传统。'), TD,
                    g('C', 'Parliamentary democracy with frequent changes of government.', '政权更替频繁之议会民主。'), g('D', 'Low human development (HDI about 0.4).', '人类发展低（指数约0.4）。')),
           1988: CC(g('C', 'Lost Panguna, its largest revenue source (1989).', '失去最大财源潘古纳（1989年）。'), g('D', 'Failed against the BRA; army revolt over Sandline.', '对布干维尔革命军失利；桑德莱恩事件中军队反抗。'), g('C', 'Linguistic diversity; regional cultural reach.', '语言多样；文化影响及于区域。'), TD,
                    g('D', 'Civil war on Bougainville and the Sandline crisis.', '布干维尔内战与桑德莱恩危机。'), g('D', 'Low human development; war dead on Bougainville.', '人类发展低；布干维尔战事伤亡。')),
           1998: CC(g('C', 'LNG exports from 2014; mining and agriculture.', '2014年起液化天然气出口；采矿与农业。'), g('D', 'Small defence force; peace monitors on Bougainville.', '小规模国防军；布干维尔有和平监察组。'), g('C', 'Linguistic diversity; regional cultural reach.', '语言多样；文化影响及于区域。'), TD,
                    g('C', 'Elections held; the constitutional crisis of 2011.', '照常选举；2011年宪政危机。'), g('D', 'Low human development (HDI about 0.56).', '人类发展低（指数约0.56）。'))}
RT[SLB] = {1978: CC(g('C', 'Logging, fish and copra exports.', '木材、鱼与椰干出口。'), MD, g('C', 'Melanesian island cultures of regional reach.', '美拉尼西亚诸岛文化，影响及于区域。'), TD,
                    g('C', 'Parliamentary government with unstable coalitions.', '联合政府不稳之议会政府。'), g('C', 'Medium-low human development.', '人类发展中下。')),
           1998: CC(g('D', 'State bankrupt; plantations and mines closed.', '国家破产；种植园与矿山关闭。'), g('D', 'No army; police overrun by militias.', '无军队；警察为民兵所制。'), g('C', 'Melanesian island cultures.', '美拉尼西亚诸岛文化。'), TD,
                    g('D', 'Coup of 2000; militias controlled Honiara.', '2000年政变；民兵控制霍尼亚拉。'), g('D', 'Displacement of about 20,000 people.', '约两万人流离失所。')),
           2003: CC(g('C', 'Recovery led by logging and aid.', '以伐木与援助带动之复苏。'), MD, g('C', 'Melanesian island cultures.', '美拉尼西亚诸岛文化。'), TD,
                    g('C', 'Order restored under RAMSI; riots of 2006.', '在地区援助团下恢复秩序；2006年骚乱。'), g('C', 'Medium-low human development.', '人类发展中下。')),
           2017: CC(g('C', 'Logging, fish and aid; lower-middle income.', '木材、鱼与援助；中低收入。'), MD, g('C', 'Hosted the Pacific Games (2023).', '主办太平洋运动会（2023年）。'), TD,
                    g('C', 'Elections held; unrest in Honiara (2021).', '照常选举；霍尼亚拉动乱（2021年）。'), g('C', 'Low-medium human development (HDI about 0.56).', '人类发展中低（指数约0.56）。'))}
RT[VUT] = {1980: CC(g('C', 'Copra, beef and an offshore finance centre.', '椰干、牛肉与离岸金融中心。'), MD, g('C', 'Kastom, sand drawing and land diving.', '传统习俗、沙画与陆地跳水。'), TD,
                    g('B', 'Stable parliamentary government under Lini for eleven years.', '利尼治下十一年稳定之议会政府。'), g('C', 'Medium-low human development.', '人类发展中下。')),
           1991: CC(g('C', 'Tourism and agriculture; lower-middle income.', '旅游与农业；中低收入。'), MD, g('C', 'Sand drawing on UNESCO\'s heritage list (2003).', '沙画列入联合国教科文组织遗产名录（2003年）。'), TD,
                    g('C', 'Frequent votes of no confidence; peaceful elections.', '不信任投票频繁；选举和平。'), g('C', 'Medium human development.', '人类发展中等。')),
           2015: CC(g('C', 'Tourism, remittances and citizenship sales.', '旅游、侨汇与出售公民身份。'), MD, g('C', 'Kastom and Bislama cultures of regional reach.', '传统习俗与比斯拉马文化，影响及于区域。'), TD,
                    g('C', 'Bribery convictions (2015); reforms of party discipline.', '贿赂案定罪（2015年）；政党纪律改革。'), g('C', 'Medium human development (HDI about 0.61).', '人类发展中等（指数约0.61）。'))}
RT[AUS] = {1942: CC(g('B', 'High-income commodity exporter; the Snowy Mountains Scheme.', '高收入之大宗商品出口国；雪山工程。'), g('B', 'Mobilised about a million for the Pacific War; Korea and Vietnam.', '为太平洋战争动员约百万人；参与朝鲜与越南战争。'), g('B', 'Film, literature and sport of wide reach; mass immigration.', '电影、文学与体育影响广泛；大规模移民。'),
                    g('B', 'CSIRO research; the Woomera rocket range; the black box flight recorder.', '联邦科工组织之研究；伍默拉火箭试验场；黑匣子飞行记录仪。'), g('A', 'Stable federal parliamentary democracy with an independent judiciary.', '稳定之联邦议会民主与独立司法。'), g('B', 'High living standards, but Aboriginal people excluded until 1967.', '生活水准高，但原住民至1967年受排斥。')),
           1972: CC(g('B', 'High income; stagflation in the late 1970s.', '高收入；20世纪70年代末滞胀。'), g('C', 'Left Vietnam (1972); regional defence only.', '撤出越南（1972年）；仅区域防务。'), g('B', 'Australian film revival and the Sydney Opera House (1973).', '澳大利亚电影复兴与悉尼歌剧院（1973年）。'),
                    g('B', 'Bionic ear (cochlear implant) developed in Melbourne.', '墨尔本研制仿生耳（人工耳蜗）。'), g('A', 'Constitutional crisis of 1975 resolved by election.', '1975年宪政危机经选举化解。'), g('A', 'Medibank, free university and the end of White Australia.', '国民医疗、大学免费与白澳政策之终结。')),
           1983: CC(g('A', 'Float, deregulation and open trade; among the richest economies.', '汇率浮动、放松管制与开放贸易；跻身最富裕经济体之列。'), g('C', 'Gulf War contingent; regional defence.', '派兵海湾战争；区域防务。'), g('B', 'Global reach of its music, film and sport.', '音乐、电影与体育影响及于全球。'),
                    g('B', 'Wi-Fi research at CSIRO and the polymer banknote (1988).', '联邦科工组织之无线局域网研究与聚合物钞票（1988年）。'), g('A', 'Peaceful transfers of power; native title recognised (1992).', '和平政权交接；承认原住民土地权（1992年）。'), g('A', 'Medicare (1984); very high human development.', '全民医保（1984年）；人类发展极高。')),
           1996: CC(g('A', 'No recession; the mining boom with China.', '无衰退；对华矿业繁荣。'), g('B', 'Led the East Timor intervention (1999).', '主导东帝汶干预（1999年）。'), g('B', 'Hosted the Sydney Olympics (2000).', '主办悉尼奥运会（2000年）。'),
                    g('B', 'Advanced research in medicine and solar cells.', '医学与太阳能电池之先进研究。'), g('A', 'Stable democracy; the republic referendum (1999).', '稳定之民主；共和公投（1999年）。'), g('A', 'Very high human development (HDI about 0.93).', '人类发展极高（指数约0.93）。')),
           2007: CC(g('A', 'Avoided recession in the global financial crisis; high income.', '全球金融危机中避免衰退；高收入。'), g('B', 'Regional power; AUKUS submarines (2021).', '区域强国；奥库斯潜艇（2021年）。'), g('B', 'Global reach of its film, music and sport.', '电影、音乐与体育影响及于全球。'),
                    g('B', 'Gardasil vaccine and strong research universities.', '加卫苗疫苗与强大之研究型大学。'), g('A', 'Peaceful transfers of power despite frequent party-room changes of leader.', '党内频繁更换领袖，仍和平交接政权。'), g('A', 'Very high human development (HDI about 0.95).', '人类发展极高（指数约0.95）。'))}
RT[NZL] = {1947: CC(g('B', 'High-income farm exporter, protected industry.', '高收入农产出口国，工业受保护。'), g('C', 'Korea, Malaya and Vietnam contingents.', '派兵朝鲜、马来亚与越南。'), g('B', 'Hillary\'s Everest ascent (1953) and the All Blacks.', '希拉里登顶珠峰（1953年）与全黑队。'),
                    g('B', 'Agricultural science and the jet boat.', '农业科学与喷气快艇。'), g('A', 'Stable parliamentary democracy and the Ombudsman (1962).', '稳定之议会民主与监察专员（1962年）。'), g('A', 'Pioneer welfare state; very high living standards.', '福利国家之先驱；生活水准极高。')),
           1984: CC(g('B', 'Radical deregulation; slow growth.', '激进之放松管制；增长缓慢。'), g('C', 'Ships barred under the nuclear-free policy.', '无核政策下禁止核舰船。'), g('B', 'Māori language revival and Kiwi film.', '毛利语复兴与新西兰电影。'),
                    g('B', 'Agricultural and geothermal technology.', '农业与地热技术。'), g('A', 'Reserve Bank independence and electoral reform.', '储备银行独立与选举改革。'), g('A', 'Very high human development (HDI about 0.87).', '人类发展极高（指数约0.87）。')),
           1996: CC(g('B', 'Dairy and tourism exports; high income.', '乳制品与旅游出口；高收入。'), g('C', 'Small defence force; peacekeeping in Timor and Solomon Islands.', '小规模国防军；帝汶与所罗门群岛维和。'), g('B', 'The Lord of the Rings films and Weta Workshop.', '《指环王》系列电影与维塔工作室。'),
                    g('B', 'Rocket Lab launches from Māhia (from 2018).', '火箭实验室自马希亚发射（2018年起）。'), g('A', 'Among the least corrupt states; Treaty settlements.', '跻身最清廉国家之列；怀唐伊条约和解。'), g('A', 'Very high human development (HDI about 0.94).', '人类发展极高（指数约0.94）。'))}
RSRC = {BAU: 'enwiki;britannica_fiji', KIN: 'enwiki;teara_kingitanga'}
for pid in B3:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in B3:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B3:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S150 applied with', SW, 'adds:', NEW, 'events:', len(EVS), 'administrations:', len(ADMIN))
