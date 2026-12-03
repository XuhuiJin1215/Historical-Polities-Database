"""S346 — S3-G17-B1: South America before independence. The Kingdom of Chimor (P00373), the Inca Empire (P00715) and the Neo-Inca State
(P01432) re-phased and checked; Wari, Tiwanaku, the Southern Moche and Sicán added under tier C; the Muisca zipazgo of Bacatá and zacazgo of
Hunza (R1 a, F3), Palmares (R3 a) and the rebel government of Berbice (I3, v1.57) added; the formative centres, the Andean señoríos, Sugamuxi
and Tundama, the maroons of Esmeraldas, Cartagena and Suriname, the Aluku and Juan Santos Atahualpa's rising recorded; Spanish Peru,
Portuguese Brazil and Dutch Brazil as administrations (W10).
Standards v1.64 (S345 R1 a: F1 and F3 for the Andean señoríos and the Muisca; R3 a: maroon peace treaties read as protection treaties; I4 tier C
T-C1–T-C7; the v1.57 I3 note on proclaimed governments; the S328 labels: every span note states its start and end status in both languages).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent source: J. H. Rowe's
chronologies of the Inca and of Chimor (as reported in the radiocarbon studies), WorldStatesmen "Peru" (read 2026-12-01), the Academia de
Historia de Cundinamarca (Radio Nacional de Colombia) for the zipas, Lara and Schwartz for Palmares, Kars for Berbice.
PROPOSED 2026-12-01 (S346). Report notes/sessions/2026-12-01-S346-G17-B1.md. Templates: changes/S342_G16_B7.py, S344_G16_B9.py, S336_G16_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Wari (C004): 'a' added c. 600 – c. 1000, tier C | 'b' end c. 1100 (enwiki's collapse date; +100 years).
  D2 Tiwanaku (C003): 'a' added c. 600 – c. 1000, tier C, gov.theocracy | 'b' recorded non_polity (the "network of lineages" reading).
  D3 The Southern Moche (C002): 'a' added c. 200 – c. 800, tier C, centre the Huacas de Moche | 'b' recorded non_polity with the Moche culture.
  D4 Caral, Chavín de Huántar and Pukara (C002): 'a' non_polity (X1530): no evidence of central administration, and Caral one of some thirty
     centres | 'b' Caral added c. 2600–1800 BCE, tier C (+1 polity).
  D5 Sicán (C005): 'a' added c. 900–1375, tier C, two phases (Batán Grande; Túcume); the Naymlap dynasty not entered (T-C5) | 'b' start c. 750.
  D6 The zipazgo of Bacatá and the zacazgo of Hunza (C010, C011): 'a' added from c. 1470 (tier B), to the founding of the Spanish cities on their
     seats (Santafé 1538, Tunja 1539); traditional (nominal) starts c. 1450 (Meicuchuca) and Hunzahúa | 'b' ends 1537 (Quesada's seizure).
  D7 The Andean señoríos of C009 (Chincha, the Lupaca, the Colla, Ichma, the Chanka, the Chachapoya, the Cañari, the Caranqui): 'a' `filter`
     (X1531) | 'b' Ichma added c. 1100–1470 on Rostworowski's reading (+1).
  D8 Sugamuxi and Tundama (C009): 'a' `i4` (X1532) | 'b' `filter`.
  D9 Palmares (C018): 'a' added c. 1640–1694 (Zumbi rejected the peace of 1678) | 'b' end 1678 (−16 years).
  D10 The maroons of Esmeraldas and the Cartagena palenques (C015): 'a' `defer` to the Stage 3 close (X1534) | 'b' Illescas's lordship
     c. 1568–1600 and Benkos Biohó's palenque 1599–1619 added (+2).
  D11 The Ndyuka, Saramaka and Matawai (C020): 'a' `defer` to the Stage 3 close (X1535) | 'b' `non_polity`.
  D12 The Aluku under Boni (C020): 'a' `i3` (X1536) | 'b' `defer` with the other Suriname maroons.
  D13 Juan Santos Atahualpa's rising (C022): 'a' `i3` (X1537) | 'b' added 1742–1752 (+1).
  D14 The Berbice rising (C023): 'a' the rebel government added 1763–1764 (I3: a proclaimed governor holding the upper river for over a year)
     | 'b' `i3`.
Run from the repo root:  python changes/S346_G17_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S346')
DATE = '2026-12-01'
W = 'enwiki'
CHI, INC, NEO = 'P00373', 'P00715', 'P01432'
CAS, POR, DUT = 'P00579', 'P00528', 'P00812'
TAG = ('S3-G17-B1 (S346): ', 'S3-G17-B1（S346）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.south_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    WTW=('enwiki_wari_tiwanaku_g17b1', 'English Wikipedia, "Wari Empire", "Wari (archaeological site)", "Pikillaqta", "Tiwanaku polity", "Tiwanaku" '
         '(read through the API in the built-in browser, S346)', 'https://en.wikipedia.org/wiki/Wari_Empire',
         'Wari: a political formation from about 600 in the Ayacucho basin, "a second-generation state", provincial centres (Pikillaqta, occupied about '
         '550-1100; Viracochapampa), an imperial road through the Sondondo valley, the earliest khipus (Castillo de Huarmey); collapse given as about 1100. '
         'Tiwanaku: the capital of the southern Titicaca basin, 600-1000, raised fields, 10,000-20,000 people on 3.8-4.2 km2, secondary centres (Lukurmata, '
         'Khonkho Wankane), colonies in Moquegua and Azapa; the bureaucratic-state and the federation readings (Janusek 2004).'),
    MSW=('enwiki_moche_sican_g17b1', 'English Wikipedia, "Moche culture", "Huaca del Sol", "Sican culture", "Batán Grande", "Túcume", "Caral–Supe '
         'civilization", "Chavín culture", "Pukara culture" (built-in browser, S346)', 'https://en.wikipedia.org/wiki/Sican_culture',
         'Moche 100-800, "the capital of a Southern Moche polity was near present-day Moche", the Huaca del Sol of over 130 million adobes with makers\' '
         'marks from over a hundred communities; Sicán (Shimada) 750-1375, Middle Sicán 900-1100 "a theocratic state" at Batán Grande (50 pyramids), the '
         'drought of about 1020 and the burning of the temples (1050-1100), Late Sicán at Túcume to the Chimú conquest about 1375, the Naymlap legend '
         '(Cabello Valboa 1586); Caral-Supe "as many as thirty major population centers", one undeciphered quipu at Caral reported but unpublished; '
         'Chavín 900-250 BCE, a temple centre of a religious cult; Pukara "a hierarchy of smaller centers and villages" of the northern Titicaca basin.'),
    ANW=('enwiki_andes_g17b1', 'English Wikipedia, "Chimor", "Inca Empire", "Neo-Inca State", "Chincha culture", "Lupaca", "Colla Kingdom", "Ichma '
         'culture", "Chanka", "Chachapoya culture", "Cañari", "Caranqui culture" (built-in browser, S346)', 'https://en.wikipedia.org/wiki/Neo-Inca_State',
         'Chimor from about 900 to the conquest by Topa Inca about 1470, the Taycanamo tradition (Guacricur, Ñancempinco), the conquest of Sicán; the '
         'Inca from Cusco to Tawantinsuyu; the Neo-Inca State 1537-1572 (Manco to 1544, Sayri Túpac to his surrender in 1557-1558, Titu Cusi to 1571, '
         'Túpac Amaru executed 1572); the señoríos: Chincha a kingdom of one valley (Inca about 1480), the Lupaca of seven towns, the Colla "a more '
         'politically fragmented landscape, covered by defensive forts", Ichma of the Lurín and Rímac (about 1100-1469), the Chanka a "loose defensive '
         'alliance", the Chachapoya known from fragmentary second-hand accounts, the Cañari a "tribal confederation", the Caranqui with the Cayambi.'),
    MUW=('enwiki_muisca_g17b1', 'English Wikipedia, "Muisca rulers", "Muisca confederations", "Bacatá", "Saguamanchica", "Nemequene", "Tisquesusa", '
         '"Sagipa", "Michuá", "Quemuenchatocha", "Aquiminzaque", "Sugamuxi", "Tundama", "Funza", "Muisca religion", "Muisca language" (built-in browser, '
         'S346)', 'https://en.wikipedia.org/wiki/Muisca_rulers',
         'Four confederations at the conquest (Bogotá, Tunja, Duitama, Sogamoso); zipas Meicuchuca (about 1450-1470), Saguamanchica (1470-1490), '
         'Nemequene (1490-1514), Tisquesusa ("Bogotá" in the earliest sources, 1514-1537), Sagipa (1537-1539); zaques Hunzahúa, Michuá (1470-1490), '
         'Quemuenchatocha ("Eucaneme", 1490-1537, taken prisoner 20 August 1537), Aquiminzaque (1537, executed 1540); the battles of Chocontá (about 1490) '
         'and the Arroyo de las Vueltas (1514); Sagipa\'s alliance at Tocarema (20 August 1538); the iraca Sugamuxi, successor of Nompanim; Tundama over '
         'Cerinza, Soatá and five other caciques, killed December 1539; the chroniclers\' histories "likely exaggerated" (Herrera Angel) or moral stories '
         '(Langebaek).'),
    MUX=('muisca_independent_g17b1', 'Independent sources (search extracts, 2026-12-01): Radio Nacional de Colombia, "Zipaquirá: cultura muisca, ¿quién era '
         'el zipa?" (Ernesto Campos García, Academia de Historia de Cundinamarca); F. Correa, "El imperio muisca: invención de la historia y colonialidad '
         'del poder" (2005) and J. Gamboa Mendoza (2006), as cited', 'https://radionacional.co/actualidad/historiacolombiana/zipaquira-cultura-muiscas-quien-era-el-zipa',
         'The zipas ruled from Funza and "manejaban los hilos políticos y comerciales" of the region; Saguamanchica extended the Muisca territory and '
         'Nemequene fought the other cacicazgos; Correa and Gamboa on the colonial invention of a Muisca "empire" and the name Bogotá for Tisquesusa.'),
    INX=('andes_independent_g17b1', 'Independent sources (search extracts, 2026-12-01): J. H. Rowe, "Absolute Chronology in the Andean Area" (American '
         'Antiquity 10, 1945) and "The Kingdom of Chimor" (Acta Americana 6, 1948), as reported by the radiocarbon studies of Inca expansion (Radiocarbon; '
         'Marsh et al., CONICET) and "Reconceiving the Chronology of Inca Imperial Expansion" (Cambridge); A. Adamska and A. Michczyński, "Towards '
         'radiocarbon chronology of the Inca State" (1996); with the S345 extracts (Bauer, Kellett and Aráoz Silva; Covey; Housse; Arkush)',
         'https://www.cambridge.org/core/journals/american-antiquity/article/absolute-chronology-in-the-andean-area/B3538521C1DCB33B0BC4E5989BDE0200',
         'The traditional chronology "based primarily on the dates of the chronicler Cabello Balboa": Pachacuti from 1438, Topa Inca from 1471, Huayna '
         'Capac to 1525-1527; "the beginnings of their state about 1200 AD ... From 1200 to 1438 AD the Incas was a small tribe" (Rowe 1945, 1963); the '
         'radiocarbon dates place the expansion earlier; Rowe 1948 the source of the Chimú king list and its dates.'),
    WSP=('worldstatesmen_peru_g17b1', 'WorldStatesmen, "Peru" (Peru.htm), read 2026-12-01 (S346)', 'https://www.worldstatesmen.org/Peru.htm',
         'Chronology: the Kingdom of Cusco founded by Manco Cápac c. 1197 according to tradition; the Inca Empire established by Pachacuti 1438; Atahualpa '
         'captured 16 November 1532 and killed 26 July 1533; Cusco taken 15 November 1533; the Governorate of New Castile from 18 January 1535 (subordinate '
         'to Panama until 20 November 1542); the Viceroyalty of Peru from 20 November 1542; Vilcabamba taken 24 June 1572 and Túpac Amaru executed 24 '
         'September 1572; independence 28 July 1821; the Real Felipe surrendered 22 January 1826; governors from Francisco Pizarro (26 July 1533).'),
    PAW=('enwiki_palmares_g17b1', 'English Wikipedia, "Palmares (quilombo)", "Ganga Zumba", "Zumbi", "Serra da Barriga" (built-in browser, S346)',
         'https://en.wikipedia.org/wiki/Palmares_(quilombo)',
         'Mocambos from 1605; by the 1640s consolidated into larger entities ruled by kings (Barlaeus 1647, Nieuhof; Blaer\'s visit of 1645: 220 buildings, '
         'a church, four smithies and a council house); the Relação das Guerras de Palmares (1678) and Injosa (1677): nine major settlements under a king, '
         '"Ganga Zumba", whose family ruled the others, with officials, judges and a standing army; the governor\'s letter of 1678 to "Ganazumba"; the peace '
         'that Zumbi refused; Zumbi king from 1678; the final assault on Macaco (January-February 1694); Schwartz: some 11,000 people.'),
    MRW=('enwiki_maroons_g17b1', 'English Wikipedia, "Alonso de Illescas", "The Mulattos of Esmeraldas", "Benkos Biohó", "San Basilio de Palenque", "Ndyuka '
         'people", "Saramaka", "Matawai people", "Boni (guerrilla leader)", "Juan Santos Atahualpa" (built-in browser, S346)',
         'https://en.wikipedia.org/wiki/Alonso_de_Illescas',
         'Illescas leader of the Esmeraldas maroons from the late 1560s, the Audiencia\'s offer of the governorship (1577), his letter of 1586, his death '
         'between 1587 and 1596, his son Sebastián "recognized as leader over the Illescas Maroons by 1600"; Francisco de Arobe\'s treaty (1599); Benkos '
         'Biohó "semi-legendary", the treaty of 18 July 1605 and the peace of 1612, captured 1619 and hanged 16 March 1621; the royal decrees of 1691 and '
         '1713; the Ndyuka treaty of 10 October 1760, the Saramaka of 1762 ("Since the 18th-century treaty, the Saramaka have had a government-approved '
         'paramount chief"), the Matawai of 1769; Boni leader from 1765, Fort Buku, killed 19 February 1793; Juan Santos from 1742, 23 missions expelled, '
         'Andamarca held three days (1752), "disappeared from the historical record after 1752".'),
    MRX=('maroons_independent_g17b1', 'Independent sources (search extracts, 2026-12-01): K. Lane, Quito 1599 (review, Project MUSE: Illescas "the leader '
         'of an independent chiefdom of maroons"); J.-P. Tardieu, El negro en la Real Audiencia de Quito (IFEA, OpenEdition: "La sumisión de don Francisco de '
         'Arobe y de don Alonso Sebastián de Illescas"; the "Asiento hecho con Alonso Sebastián de Illescas ... reduzidos al servicio del Rey"); the '
         'article on the oidor Juan del Barrio de Sepúlveda and the Esmeraldas frontier, 1600-1610 (Redalyc); C. Beatty-Medina in The Americas; with the '
         'S345 extracts (Pakosie; de Groot; the Encyclopedia of Latin American History; Lara on Palmares in Pesquisa FAPESP)',
         'https://books.openedition.org/ifea/4624',
         'The asiento of 1600 with Sebastián de Illescas and Barrio de Sepúlveda\'s "pacification and indirect control", of "limited success"; the '
         'Suriname treaties and the posthouders; the Palmares peace of 1678 recognised by a royal charter of 1682.'),
    BEW=('enwiki_berbice_g17b1', 'English Wikipedia, "Berbice Rebellion", "Cuffy" (built-in browser, S346)', 'https://en.wikipedia.org/wiki/Berbice_Rebellion',
         'The rising of 23 February (Magdalenenberg) and 27 February 1763 (Hollandia); Cuffy "installed as the political leader, and Accara as the military '
         'leader"; "For almost a year, the rebels held on to southern Berbice, while the Dutch were able to hold on to the north"; Cuffy\'s letter of 2 April '
         '1763 proposing a partition; Atta\'s revolt and Cuffy\'s suicide (reported 19 October 1763); the six ships of 1 January 1764; Atta and Accara '
         'captured, Accabre on 15 April 1764.'),
    BEX=('berbice_independent_g17b1', 'Independent sources (search extracts, 2026-12-01): M. Kars, Blood on the River (2020), as reviewed in History Today, '
         'AAIHS (Black Perspectives) and NPR; Stabroek News, "Grand plans, tactics and letters" (27 February 2013, after I. Velzing); UMBC news (2020)',
         'https://www.historytoday.com/archive/review/berbice-rebellion',
         '"As self-proclaimed Governor, holding the upper hand militarily, Coffij put forward the radical proposal that the colony be divided in two"; "the '
         'rebels controlled most of the colony"; Coffij "declared himself Governor and appointed a man named Accara as Captain"; the rebels "held off their '
         'masters for nearly a year"; "The rebellion lasted fifteen months".'),
    COW=('enwiki_colonial_g17b1', 'English Wikipedia, "Viceroyalty of Peru", "Colonial Brazil", "Dutch Brazil" (built-in browser, S346)',
         'https://en.wikipedia.org/wiki/Dutch_Brazil',
         'The Viceroyalty of Peru created 1542 by the New Laws, Lima from 1535; Colonial Brazil from 1500 to the kingdom of 1815; Dutch Brazil 1630-1654, '
         'the capitulation of 26 January 1654 and the Treaty of The Hague (6 August 1661).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (9 Wikidata requests)
for src, tid, en, zh, nen, nzh, gnd in [
        (MUW, 'title.zipa', 'Zipa', '齐帕', 'Ruler of the southern Muisca at Bacatá (psihipqua); kept untranslated (A.4)', '巴卡塔南穆伊斯卡之统治者（psihipqua）；保留原称（A.4）', 'm'),
        (MUW, 'title.zaque', 'Zaque', '萨克', 'Ruler of the northern Muisca at Hunza (hoa); the term\'s validity is disputed; kept untranslated (A.4)',
         '洪萨北穆伊斯卡之统治者（hoa）；此称是否成立有争议；保留原称（A.4）', 'm')]:
    d.add_term('titles', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gnd)
d.add_term('titles', source=BEW, id='title.captain', en='Captain', zh='首领', note_en='Leader of a rising styled captain after the colonial military rank (the Berbice rebels, 1763–1764)',
           note_zh='起事领袖，仿殖民地军阶称上尉（伯比斯起事者，1763—1764年）', gender='n')
d.add_term('ethnic_groups', source=MUW, id='eth.muisca', en='Muisca', zh='穆伊斯卡', parent='', note_en='The Chibcha-speaking people of the Altiplano Cundiboyacense',
           note_zh='昆迪博亚卡高原讲奇布查语之民族', level='people')
d.request_wikidata('ethnic_groups', 'eth.muisca', 'Muisca')
d.add_term('languages', source=MUW, id='lang.muisca', en='Muisca (Muysccubun)', zh='穆伊斯卡语（穆伊斯库本语）', parent='', note_en='The Chibchan language of the Muisca, also called Chibcha',
           note_zh='穆伊斯卡人之奇布查语系语言，亦称奇布查语', level='language')
d.request_wikidata('languages', 'lang.muisca', 'Muisca language')
d.add_term('religions', source=MUW, id='rel.muisca_religion', en='Muisca religion', zh='穆伊斯卡宗教', parent='rel.american_indigenous',
           note_en='Sué and Chía, the Sun Temple of Sugamuxi and the lake offerings', note_zh='苏埃与奇亚、苏加穆西太阳神庙与湖祭', level='tradition')
d.request_wikidata('religions', 'rel.muisca_religion', 'Muisca religion')
for src, tid, en, zh, nen, nzh, men, mzh, cc, req in [
        (WTW, 'place.huari', 'Huari', '瓦里', 'The Wari capital near Quinua, Ayacucho', '阿亚库乔基努阿附近之瓦里都城', 'Huari (Ayacucho)', '瓦里（阿亚库乔）', 'PER', 'Wari (archaeological site)'),
        (WTW, 'place.tiwanaku', 'Tiwanaku', '蒂瓦纳库', 'The capital of the southern Titicaca basin', '的的喀喀湖南岸盆地之都城', 'Tiwanaku', '蒂瓦纳库', 'BOL', 'Tiwanaku'),
        (MSW, 'place.huacas_de_moche', 'Huacas de Moche', '莫切神庙', 'The Huaca del Sol and Huaca de la Luna at Cerro Blanco, the Southern Moche capital',
         '塞罗布兰科之太阳神庙与月亮神庙，南莫切之都', 'Moche (Trujillo)', '莫切（特鲁希略）', 'PER', 'Huaca del Sol'),
        (MSW, 'place.batan_grande', 'Batán Grande', '巴坦格兰德', 'The Sicán precinct of the La Leche valley (Poma), Middle Sicán capital', '拉莱切河谷之西坎圣域（波马），中西坎之都',
         'Batán Grande (Pítipo)', '巴坦格兰德（皮蒂波）', 'PER', 'Batán Grande'),
        (MSW, 'place.tucume', 'Túcume', '图库梅', 'El Purgatorio, the Late Sicán capital of 26 pyramids', '“炼狱”，晚西坎二十六座金字塔之都', 'Túcume', '图库梅', 'PER', 'Túcume'),
        (MUW, 'place.funza', 'Funza (Bacatá)', '丰萨（巴卡塔）', 'Muyquytá, the seat of the zipa on the Bogotá savanna', '波哥大草原上齐帕之驻地穆伊奎塔', 'Funza', '丰萨', 'COL', 'Funza'),
        (PAW, 'place.macaco', 'Macaco (Serra da Barriga)', '马卡科（巴里加山）', 'The royal town of Palmares on the Serra da Barriga', '巴里加山上之帕尔马里斯王城',
         'Serra da Barriga, União dos Palmares', '巴里加山（帕尔马里斯联合市）', 'BRA', 'Serra da Barriga')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', tid, req)


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def NEW(fields, spans, phases, src):
    return d.add_polity(fields=dict(region_id=REG, **fields), spans=spans, phases=phases, ratings={}, source=src)


def SPAN(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [CHI, INC, NEO]
SRC = {CHI: X2(W, ANW, INX), INC: X2(W, ANW, INX, WSP), NEO: X2(W, ANW, WSP)}
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(m['scope_id'] == pid_ for m in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. legacy polities: spans and re-phasing
d.set_polity(CHI, source=SRC[CHI], enwiki='Chimor', wikidata='Q581741')
d.set_span(CHI, 1, start=900, end=1470, start_precision=CA, end_precision=CA, certainty=DP, source=SRC[CHI],
    note_en=TAG[0] + 'The Chimú state of the north coast of Peru, capital Chan Chan in the Moche valley. Counted from c. 900, when Chan Chan was founded '
    '(archaeology; the stored start). The dynasty of Taycanamo, his son Guacricur and his grandson Ñancempinco, who began the expansion beyond the Moche '
    'valley, is known from the Anónimo de 1604; its reign dates are modern estimates (Rowe 1948), later than the archaeological start, so no earlier '
    'start is claimed (I4 v1.16: kept on archaeology plus a narrative tradition, tier B). Chimor conquered Sicán (c. 1375) and at its '
    'height ruled the coast from Tumbes to the Chillón valley. Ends c. 1470: Topa Inca, commanding for Pachacuti, defeated and captured Minchançaman, and '
    'Chimor was absorbed into the Inca state (V1). The line held no state after the conquest. Evidence tier B (I4 v1.24): no contemporary '
    'record before the Inca conquest.',
    note_zh=TAG[1] + '秘鲁北部沿海之奇穆国家，都莫切河谷之昌昌。自约900年昌昌建城起算（考古；即所存起始）。塔伊卡纳莫、其子瓜克里库尔与其孙尼安森平科（始向莫切河谷以外扩张）之王朝'
    '见于《1604年无名氏编年史》；在位年代为现代推算（罗1948年），晚于考古起始，故不另立更早之起始（I4 v1.16：依考古与叙事传统保留，证据等级B）。奇穆约1375年征服西坎，'
    '极盛时统治自通贝斯至奇永河谷之沿海。约1470年终：图帕克·印加奉帕查库蒂之命击败并俘获明昌卡曼，奇穆并入印加国家（V1）。征服后该王系不复有国。证据等级B（I4 v1.24）：'
    '印加征服前无同时代记载。')
PH_CHI = d.rephase(CHI, [
    P(900, 1345, 'Chan Chan and the Moche valley', '昌昌与莫切河谷', 'From the founding of Chan Chan (c. 900): the Moche-valley state and its irrigation works, '
      'the first royal compounds (ciudadelas), Taycanamo and Guacricur of tradition.', '自昌昌建城（约900年）起：莫切河谷之国家及其灌溉工程，最初之王家围院（ciudadela），传说之塔伊卡纳莫与瓜克里库尔。'),
    P(1345, 1470, 'The coastal kingdom', '沿海王国', 'From Ñancempinco\'s accession (c. 1345, Rowe): the conquest of the valleys north and south, of Sicán (c. 1375) and of the coast '
      'from Tumbes to the Chillón, until the Inca conquest (c. 1470).', '自尼安森平科即位（约1345年，罗）起：征服南北诸河谷、西坎（约1375年）与自通贝斯至奇永之沿海，至印加征服（约1470年）止。')],
    source=SRC[CHI], reason='two phases (A.3): the Moche-valley state and the coastal kingdom from Ñancempinco')

d.set_polity(INC, source=SRC[INC], enwiki='Inca Empire', wikidata='Q28573')
d.set_span(INC, 1, start=1200, end=1533, start_precision=CA, end_precision=XA, certainty=DP, source=SRC[INC],
    note_en=TAG[0] + 'The Inca state of Cusco and its empire, Tawantinsuyu. Traditional (nominal) start: c. 1200 (Manco Cápac, founder of the Kingdom of '
    'Cusco in the chronicles of Betanzos, Cieza and Sarmiento; WorldStatesmen c. 1197; the stored start), supported by the Killke-period archaeology of the '
    'Cusco valley, which shows a regional polity by the 13th century (I4 v1.16, clause 1); the eight early reigns carry schematic dates (Rowe 1945). '
    'Pachacuti (c. 1438) seized the throne within the dynasty, defeated the Chanka and reorganised the state as Tawantinsuyu: a phase, not a new polity (§3.2, '
    'v1.19; S58 D3). Ends 1533: Atahualpa, captured at Cajamarca (16 November 1532), was executed on 26 July 1533 and Pizarro took Cusco on 15 November 1533. '
    'Nominal end: 1536 (Sapa Incas installed by Pizarro: Túpac Huallpa in 1533 and Manco Inca from December 1533 until his revolt; Manco\'s state at '
    'Vilcabamba is the Neo-Inca State, P01432). Evidence tier B (I4 v1.24): first contemporary record 1527 (Pizarro\'s expedition at Tumbes); the chronicles '
    'of the reigns were written after the conquest from Inca tradition.',
    note_zh=TAG[1] + '库斯科之印加国家及其帝国塔万廷苏尤。传统（名义）起始：约1200年（贝坦索斯、谢萨、萨尔米恩托编年史中库斯科王国之创立者曼科·卡帕克；WorldStatesmen作约1197年；'
    '即所存起始），并有库斯科河谷基尔克期考古支持，显示13世纪已有区域性政体（I4 v1.16第1款）；早期八代在位年代为示意性推算（罗1945年）。帕查库蒂（约1438年）于王朝内部夺位，击败昌卡人，'
    '将国家改组为塔万廷苏尤：属阶段而非新政体（§3.2，v1.19；S58 D3）。1533年终：阿塔瓦尔帕于卡哈马卡被俘（1532年11月16日），1533年7月26日被处决，皮萨罗于1533年11月15日取库斯科。'
    '名义终止：1536年（皮萨罗所立之萨帕·印加：1533年之图帕克·瓦尔帕，与1533年12月起至起事之曼科·印加；曼科于比尔卡班巴之国为新印加国，P01432）。证据等级B（I4 v1.24）：'
    '最早同时代记载为1527年（皮萨罗远征队至通贝斯）；诸王事迹之编年史均系征服后据印加传统写成。')
PH_INC = d.rephase(INC, [
    P(1200, 1350, 'The Kingdom of Cusco', '库斯科王国', 'From Manco Cápac of tradition (c. 1200): the Killke-period polity of the Cusco valley under the early '
      'Sapa Incas, rival to the Ayarmaca and Pinagua lordships.', '自传说之曼科·卡帕克（约1200年）起：早期萨帕·印加治下库斯科河谷之基尔克期政体，与阿亚尔马卡、皮纳瓜诸领争衡。'),
    P(1350, 1438, 'Cusco\'s regional conquests', '库斯科之区域征服', 'From Inca Roca: raids and conquests in the Cusco region under Inca Roca, Yawar Waqaq and '
      'Viracocha Inca, until the Chanka attack on Cusco (c. 1438).', '自印卡·罗卡起：印卡·罗卡、亚瓦尔·瓦卡克与维拉科查·印卡治下于库斯科地区之劫掠与征服，至昌卡人进攻库斯科（约1438年）止。'),
    P(1438, 1493, 'Tawantinsuyu under Pachacuti and Topa Inca', '帕查库蒂与图帕克·印加治下之塔万廷苏尤', 'From Pachacuti\'s victory over the Chanka '
      '(c. 1438): the rebuilding of Cusco, the conquest of the Titicaca basin, Chimor (c. 1470), Quito and Chile, the decimal administration and the roads, '
      'until Topa Inca\'s death (c. 1493).', '自帕查库蒂胜昌卡人（约1438年）起：重建库斯科，征服的的喀喀盆地、奇穆（约1470年）、基多与智利，十进制行政与道路，至图帕克·印加之卒（约1493年）止。'),
    P(1493, 1527, 'Huayna Capac', '瓦伊纳·卡帕克', 'From Huayna Capac\'s accession (c. 1493): the northern wars and Tumebamba, the empire at its height, until his '
      'death in the epidemic (c. 1527).', '自瓦伊纳·卡帕克即位（约1493年）起：北方之战与图梅班巴，帝国极盛，至其死于疫病（约1527年）止。'),
    P(1527, 1533, 'The civil war and the conquest', '内战与征服', 'From Huayna Capac\'s death: Huáscar\'s reign at Cusco and the war with Atahualpa (1529–1532), '
      'Pizarro\'s landing and Cajamarca (1532), until Atahualpa\'s execution (1533).', '自瓦伊纳·卡帕克之卒起：瓦斯卡尔于库斯科在位及与阿塔瓦尔帕之战（1529—1532年），'
      '皮萨罗登陆与卡哈马卡（1532年），至阿塔瓦尔帕被处决（1533年）止。',
      short=('the war of succession and the Spanish conquest, six years', '继承战争与西班牙征服，六年'))],
    source=SRC[INC], reason='five phases (A.3): the Cusco kingdom, its regional conquests, Tawantinsuyu, Huayna Capac, the civil war and conquest')

d.set_polity(NEO, source=SRC[NEO], enwiki='Neo-Inca State', wikidata='Q10715354')
d.set_span(NEO, 1, start=1537, end=1572, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[NEO],
    note_en=TAG[0] + 'Manco Inca, crowned by Pizarro in 1533, revolted in 1536 (siege of Cusco) and in 1537 withdrew to Vitcos and Vilcabamba, where he and his '
    'sons kept an independent Inca state with its own army and diplomacy. A re-foundation in exile, separate from the Inca Empire (§3.3 c4: historiography '
    'treats it as a distinct state; S58 D4). The stored start is the withdrawal (1537); no earlier start is claimed (the claim continued that of P00715). '
    'Sayri Túpac left for Lima and Yucay (1557–1558) and Titu Cusi ruled from Vilcabamba; the Treaty of Acobamba (1566) admitted missionaries but no Spanish '
    'official or garrison, so the state went on (R3 a). Ends 1572: Viceroy Toledo\'s expedition took Vilcabamba (24 June) and Túpac Amaru was executed in '
    'Cusco (24 September 1572). The Inca line under Spanish rule held no state. Evidence tier A (I4 v1.24): first contemporary record 1537 '
    '(the Spanish accounts of Manco\'s war; Titu Cusi\'s own Instrucción of 1570).',
    note_zh=TAG[1] + '曼科·印加1533年由皮萨罗扶立，1536年起事（围攻库斯科），1537年退守比特科斯与比尔卡班巴，与其子维持一个拥有军队与外交之独立印加国家。为流亡中之重建，与印加帝国分立'
    '（§3.3 c4：史学视为独立国家；S58 D4）。所存起始即退守之年（1537年）；不另立更早之起始（其主张延续P00715）。赛里·图帕克前往利马与尤凯（1557—1558年），蒂图·库西据比尔卡班巴统治；'
    '《阿科班巴条约》（1566年）准传教士入境，然无西班牙官员或驻军，故国家延续（R3 a）。1572年终：托莱多总督远征攻占比尔卡班巴（6月24日），图帕克·阿马鲁于库斯科被处决（1572年9月24日）。'
    '西班牙统治下之印加王系不复有国。证据等级A（I4 v1.24）：最早同时代记载为1537年（西班牙人关于曼科之战之记述；蒂图·库西1570年之《陈述》）。')
PH_NEO = d.rephase(NEO, [
    P(1537, 1544, 'Manco Inca\'s war', '曼科·印加之战', 'From the withdrawal to Vitcos and Vilcabamba (1537): Manco\'s raids on the Huanca and the roads, the '
      'Spanish expeditions of 1537 and 1539, until his murder by the Almagrist refugees (1544).', '自退守比特科斯与比尔卡班巴（1537年）起：曼科袭击万卡人与道路，1537、1539年西班牙之远征，'
      '至其为阿尔马格罗派避难者所杀（1544年）止。', short=('the founder\'s reign, ended by his murder; seven years', '开创者之在位，以其遇害告终；七年')),
    P(1544, 1572, 'Vilcabamba under Manco\'s sons', '曼科诸子治下之比尔卡班巴', 'From Sayri Túpac\'s accession under regents (1544): the peace with the '
      'viceroys, Sayri\'s surrender (1557–1558), Titu Cusi\'s rule and the Treaty of Acobamba (1566), Túpac Amaru\'s accession (1571), until Toledo\'s '
      'conquest (1572).', '自赛里·图帕克在摄政辅佐下即位（1544年）起：与诸总督之和平，赛里之归降（1557—1558年），蒂图·库西之统治与《阿科班巴条约》（1566年），图帕克·阿马鲁即位（1571年），'
      '至托莱多之征服（1572年）止。')],
    source=SRC[NEO], reason='two phases (A.3): Manco\'s war and his sons\' kingdom')

# ------------------------------------------------------------------ 3. new polities
TC = ('Evidence tier C (I4 v1.24): no readable contemporary record; ', '证据等级C（I4 v1.24）：无可释读的同时代记载；')
WASRC = X2(W, WTW, INX)
WAR = NEW(dict(evidence_tier='C', name_en='Wari', name_zh='瓦里', founder_en='', founder_zh='', present_day_codes='PER', enwiki='Wari Empire', wikidata='Q923516'),
    [SPAN(600, 1000, CA, CA, DP, WASRC,
        'The Middle Horizon state centred on the city of Huari in the Ayacucho basin, "a second-generation state" that expanded over much of highland and coastal '
        'Peru (S345 C004; named in T-C2; D1 a). The stored start is the city\'s growth and the first provincial centres (c. 600); no earlier start is claimed. '
        + TC[0] + 'hierarchy: the capital of some 15 km² with its planned hinterland, provincial administrative centres (Pikillaqta near Cusco, '
        'Viracochapampa near Huamachuco, Cerro Baúl in Moquegua) and local villages; monuments: the walled compounds and D-shaped temples of Huari, the '
        'orthogonal enclosures of Pikillaqta; administration: the earliest khipus (Castillo de Huarmey), storage rooms and an imperial road linking the '
        'provincial cities (enwiki). Ends c. 1000, when Huari and the provincial centres were abandoned (D1 b: c. 1100, enwiki\'s date for the collapse). '
        'The state did not live on. No rulers are known, so none are entered (T-C5).',
        '以阿亚库乔盆地瓦里城为中心之中期地平线国家，“第二代国家”，扩张至秘鲁大部分高地与沿海（S345 C004；T-C2列名；D1 a）。所存起始为都城之兴起与最初之地方中心（约600年）；'
        '不另立更早之起始。' + TC[1] + '聚落层级：约十五平方公里且腹地经规划之都城、地方行政中心（库斯科附近之皮基利亚克塔、瓦马丘科附近之维拉科查潘帕、莫克瓜之塞罗包尔）与地方村落；'
        '纪念性建筑：瓦里之围墙院落与D形神庙、皮基利亚克塔之正交围院；中央管理：最早之结绳（瓦尔梅堡）、储藏室与连接诸地方城市之帝国道路（英文维基）。约1000年瓦里与诸地方中心废弃而止'
        '（D1 b：约1100年，英文维基所定崩溃之年）。国家未延续。统治者不详，故不录（T-C5）。')],
    [P(600, 1000, 'The Middle Horizon state', '中期地平线国家', 'From the growth of Huari (c. 600): the provincial centres, the roads and the colonies, until the '
       'abandonment of the capital (c. 1000).', '自瓦里之兴起（约600年）起：地方中心、道路与殖民地，至都城废弃（约1000年）止。')], WASRC)

TWSRC = X2(W, WTW, INX)
TIW = NEW(dict(evidence_tier='C', name_en='Tiwanaku', name_zh='蒂瓦纳库', founder_en='', founder_zh='', present_day_codes='BOL;PER;CHL', enwiki='Tiwanaku polity',
               wikidata='Q1307407'),
    [SPAN(600, 1000, CA, CA, DP, TWSRC,
        'The state of the southern Lake Titicaca basin centred on the city of Tiwanaku (S345 C003; named in T-C2; D2 a). The stored start is the city\'s '
        'transformation of c. 600, when the other large settlements of the basin had been abandoned and Tiwanaku became the pre-eminent centre; no earlier '
        'start is claimed. ' + TC[0] + 'hierarchy: the capital of 10,000–20,000 people on about 4 km², secondary centres (Lukurmata, Khonkho Wankane, '
        'Qeya Kuntu) and hundreds of smaller settlements, with colonies in the Moquegua and Azapa valleys; monuments: the Akapana, the Kalasasaya, the '
        'Pumapunku and the carved monoliths; administration: the raised-field systems of the core, elite redistribution and the llama caravans (enwiki). '
        'Recent work reads it as a network of lineages rather than a bureaucratic state (Janusek; D2 b: recorded non_polity). Ends c. 1000, with the decline '
        'of the capital and the colonies. The state did not live on. No rulers are known (T-C5).',
        '以蒂瓦纳库城为中心之的的喀喀湖南部盆地国家（S345 C003；T-C2列名；D2 a）。所存起始为约600年都城之转变，时盆地其他大聚落已废，蒂瓦纳库成为首要中心；不另立更早之起始。' + TC[1]
        + '聚落层级：约四平方公里、一至二万人之都城，次级中心（卢库尔马塔、孔霍万卡内、凯亚昆图）与数百小聚落，并于莫克瓜与阿萨帕河谷设殖民地；纪念性建筑：阿卡帕纳、卡拉萨萨亚、普马彭古与雕刻巨石；'
        '中央管理：核心区之台田系统、精英再分配与骆马商队（英文维基）。新近研究视之为诸世系之网络而非官僚国家（亚努塞克；D2 b：录为非政体）。约1000年随都城与殖民地衰落而止。国家未延续。'
        '统治者不详（T-C5）。')],
    [P(600, 1000, 'The Titicaca basin state', '的的喀喀盆地国家', 'From the rebuilding of Tiwanaku (c. 600): the monuments, the raised fields and the colonies '
       'of Moquegua and Azapa, until the decline (c. 1000).', '自蒂瓦纳库之重建（约600年）起：纪念性建筑、台田与莫克瓜、阿萨帕之殖民地，至衰落（约1000年）止。')], TWSRC)

MOSRC = X2(W, MSW, INX)
MOC = NEW(dict(evidence_tier='C', name_en='Moche', name_zh='莫切', founder_en='', founder_zh='', present_day_codes='PER', enwiki='Moche culture', wikidata='Q208188'),
    [SPAN(200, 800, CA, CA, DP, MOSRC,
        'The Southern Moche state centred on the Huacas de Moche at Cerro Blanco in the Moche valley, tested as a centre-state under T-C1 (S345 C002; D3 a): '
        '"the capital of a Southern Moche polity was near present-day Moche", while the northern valleys (Sipán, San José de Moro) held possibly independent '
        'polities of the same culture (enwiki). The stored start is the rise of the Huacas de Moche (c. 200); no earlier start is claimed. ' + TC[0]
        + 'hierarchy: the urban centre between the two huacas, provincial centres in the conquered Chicama, Virú, Santa and Nepeña valleys and villages; '
        'monuments: the Huaca del Sol, the largest adobe structure of the pre-Columbian Americas (over 130 million adobes), and the Huaca de la Luna; '
        'administration: makers\' marks of over a hundred communities on the adobes (a labour levy), irrigation canals and the valley conquests (enwiki). Ends '
        'c. 800, when the Huacas de Moche were abandoned after the Late Moche crisis (D3 b: recorded non_polity with the culture). The state did not live on. No rulers are '
        'known (T-C5).',
        '以莫切河谷塞罗布兰科之莫切神庙为中心之南莫切国家，依T-C1作为中心国家检验（S345 C002；D3 a）：“南莫切政体之都城在今莫切附近”，北部诸河谷（西潘、圣何塞德莫罗）或另有同一文化之独立政体'
        '（英文维基）。所存起始为莫切神庙之兴起（约200年）；不另立更早之起始。' + TC[1] + '聚落层级：两神庙间之城市中心、所征服之奇卡马、维鲁、圣塔与内佩尼亚河谷之地方中心与村落；纪念性建筑：'
        '前哥伦布美洲最大之土坯建筑太阳神庙（逾1.3亿块土坯）与月亮神庙；中央管理：土坯上逾百社群之制砖者标记（劳役征派）、灌溉渠与河谷征服（英文维基）。约800年晚莫切危机后莫切神庙废弃而止'
        '（D3 b：随文化录为非政体）。国家未延续。统治者不详（T-C5）。')],
    [P(200, 800, 'The Southern Moche state', '南莫切国家', 'From the rise of the Huacas de Moche (c. 200): the building of the Huaca del Sol, the conquest of the '
       'southern valleys and the Late Moche crisis, until the abandonment of the capital (c. 800).', '自莫切神庙之兴起（约200年）起：太阳神庙之营建、南部诸河谷之征服与晚莫切危机，至都城废弃（约800年）止。')],
    MOSRC)

SISRC = X2(W, MSW, ANW)
SIC = NEW(dict(evidence_tier='C', name_en='Sicán', name_zh='西坎', founder_en='', founder_zh='', present_day_codes='PER', enwiki='Sican culture', wikidata='Q175801'),
    [SPAN(900, 1375, CA, CA, DP, SISRC,
        'The Sicán (Lambayeque) state of the La Leche and Lambayeque valleys, tested under tier C and under R1 a (S345 C005; D5 a): the Middle Sicán "theocratic '
        'state" ruled the Motupe, La Leche, Lambayeque and Zaña valleys from the religious capital at Batán Grande (F3: other valleys held as dependants for '
        'well over 25 years). The stored start is the Middle Sicán florescence (c. 900; D5 b: c. 750, the Early Sicán town of Poma); no earlier start is '
        'claimed. ' + TC[0] + 'hierarchy: the Sicán precinct at Batán Grande with some 50 pyramids, regional centres (Túcume, Chotuna, Apurlec) and villages; '
        'monuments: Huaca Loro, Huaca Las Ventanas and the platform mounds; administration: shaft-tomb elites, arsenical-copper smelting on a large scale and '
        'the standardised naipes (enwiki). After the drought of c. 1020 the temples of Batán Grande were burned and the capital moved to Túcume (c. 1100). The '
        'Naymlap dynasty of twelve rulers in Cabello Valboa (1586) is legend without dates, so no rulers are entered (T-C5). Ends with the Chimú conquest of '
        'Lambayeque (c. 1375; V1). The state did not live on.',
        '拉莱切与兰巴耶克河谷之西坎（兰巴耶克）国家，依C级及R1 a检验（S345 C005；D5 a）：中西坎之“神权国家”自巴坦格兰德宗教之都统治莫图佩、拉莱切、兰巴耶克与萨尼亚诸河谷（F3：以其他河谷为附庸远逾二十五年）。'
        '所存起始为中西坎之繁荣（约900年；D5 b：约750年，早西坎之波马城）；不另立更早之起始。' + TC[1] + '聚落层级：巴坦格兰德约五十座金字塔之西坎圣域、地区中心（图库梅、乔通纳、阿普尔莱克）与村落；'
        '纪念性建筑：洛罗神庙、拉斯文塔纳斯神庙与诸平台土丘；中央管理：竖穴墓之精英、大规模砷铜冶炼与规格统一之“纸牌”铜币（英文维基）。约1020年旱灾后巴坦格兰德之神庙被焚，都城迁往图库梅（约1100年）。'
        '卡韦略·巴尔沃亚（1586年）所记纳伊姆拉普王朝十二王为无年代之传说，故不录统治者（T-C5）。止于奇穆征服兰巴耶克（约1375年；V1）。国家未延续。')],
    [P(900, 1100, 'Middle Sicán at Batán Grande', '巴坦格兰德之中西坎', 'From the Middle Sicán florescence (c. 900): the theocratic capital and its pyramids, the '
       'shaft tombs and the metal industry, the drought of c. 1020 and the burning of the temples, until the move to Túcume (c. 1100).',
       '自中西坎之繁荣（约900年）起：神权之都及其金字塔，竖穴墓与金属工业，约1020年之旱灾与神庙被焚，至迁都图库梅（约1100年）止。'),
     P(1100, 1375, 'Late Sicán at Túcume', '图库梅之晚西坎', 'From the new capital at Túcume (c. 1100): the 26 pyramids of El Purgatorio and the revived valley '
       'cults, until the Chimú conquest (c. 1375).', '自图库梅新都（约1100年）起：“炼狱”二十六座金字塔与复兴之河谷崇拜，至奇穆征服（约1375年）止。')], SISRC)

BASRC = X2(W, MUW, MUX)
BAC = NEW(dict(evidence_tier='B', name_en='Zipazgo of Bacatá', name_zh='巴卡塔齐帕国', founder_en='Saguamanchica', founder_zh='萨瓜曼奇卡', present_day_codes='COL',
               enwiki='', wikidata=''),
    [SPAN(1470, 1538, CA, XA, DP, BASRC,
        'The southern Muisca confederation under the zipa (psihipqua) of Muyquytá (Bacatá, at Funza), tested under R1 a (S345 C010; D6 a). From Saguamanchica, '
        'cacique of Chía, who became zipa c. 1470 and with his vassal Pasca annexed Fusagasugá and Tibacuy and submitted Zipaquirá, Ubaté, Simijaca and Susa; '
        'Nemequene subdued Guatavita, Ubaque, Ubaté, Susa and Fúquene (F3: cacicazgos held as dependants for well over 25 years; enwiki; Academia de Historia de '
        'Cundinamarca). Traditional (nominal) start: c. 1450 (Meicuchuca, the first zipa of tradition, recorded i4 with the earlier legendary rulers, X1522). '
        'The chroniclers\' histories (Castellanos, Simón, Piedrahita) may be "exaggerated or modified" or moral stories (Herrera Angel, Langebaek), and Correa '
        'and Gamboa question the "Muisca empire"; certainty disputed. Gonzalo Jiménez de Quesada entered the savanna in March 1537 and founded Funza on 20 April; '
        'Tisquesusa ("Bogotá" in the earliest sources) died fighting him in 1537; Sagipa allied with Quesada against the Panche at Tocarema (20 August 1538). '
        'Ends with the founding of Santafé de Bogotá (6 August 1538), when the Spanish city and its encomienda replaced the zipa\'s rule (V1; D6 b: 1537). '
        'Nominal end: 1539 (Sagipa, held by the Spanish for his treasure, died under torture). Evidence tier B (I4 v1.24): first contemporary record 1537 '
        '(Jiménez de Quesada\'s expedition: Tisquesusa and Sagipa, two successive rulers recorded in their own time); the earlier reigns are known from the '
        'chronicles. No article of its own in enwiki ("Bacatá" is the settlement; S312a).',
        '穆伊奎塔（巴卡塔，今丰萨）齐帕（psihipqua）治下之南穆伊斯卡联合体，依R1 a检验（S345 C010；D6 a）。自奇亚酋长萨瓜曼奇卡约1470年为齐帕起：其与附庸帕斯卡并吞富萨加苏加与蒂巴奎，'
        '并降服锡帕基拉、乌巴特、西米哈卡与苏萨；内梅肯内降服瓜塔维塔、乌巴克、乌巴特、苏萨与富克内（F3：以诸酋长领为附庸远逾二十五年；英文维基；昆迪纳马卡历史学会）。传统（名义）起始：约1450年'
        '（传说中首位齐帕梅伊库丘卡，与更早之传说统治者一并录为i4，X1522）。编年史家（卡斯特利亚诺斯、西蒙、彼德拉伊塔）之叙述或“经夸大或改动”，或为道德故事（埃雷拉·安赫尔、兰赫贝克），'
        '科雷亚与甘博亚质疑“穆伊斯卡帝国”之说；可信度有争议。贡萨洛·希门尼斯·德克萨达1537年3月进入草原，4月20日建丰萨；蒂斯克苏萨（早期资料称“波哥大”）1537年抗之而死；萨吉帕与克萨达结盟，'
        '于托卡雷马共击潘切人（1538年8月20日）。止于圣菲波哥大建城（1538年8月6日），西班牙城市及其委托监护制取代齐帕之统治（V1；D6 b：1537年）。名义终止：1539年（萨吉帕为西班牙人所执，'
        '索其财宝，受刑而死）。证据等级B（I4 v1.24）：最早同时代记载为1537年（希门尼斯·德克萨达远征：蒂斯克苏萨与萨吉帕，两位相继统治者见于同时代记载）；此前诸王见于编年史。'
        '英文维基无专条（“Bacatá”为聚落条目；S312a）。')],
    [P(1470, 1514, 'Saguamanchica and Nemequene', '萨瓜曼奇卡与内梅肯内', 'From Saguamanchica\'s accession (c. 1470): the wars with the Panche and Sutagao, the '
       'conquest of Guatavita\'s allies, the Battle of Chocontá (c. 1490), Nemequene\'s code and conquests, until his death after the battle of the Arroyo de '
       'las Vueltas (1514).', '自萨瓜曼奇卡即位（约1470年）起：与潘切人、苏塔高人之战，征服瓜塔维塔之盟友，乔孔塔之战（约1490年），内梅肯内之法典与征服，至其于阿罗约德拉斯布埃尔塔斯之战后死去（1514年）止。'),
     P(1514, 1538, 'Tisquesusa and the Spanish conquest', '蒂斯克苏萨与西班牙征服', 'From Tisquesusa\'s accession (1514): the truce with Hunza through the iraca, '
       'Quesada\'s arrival (1537), Tisquesusa\'s death and Sagipa\'s alliance, until the founding of Santafé (1538).', '自蒂斯克苏萨即位（1514年）起：经伊拉卡与洪萨休战，'
       '克萨达到来（1537年），蒂斯克苏萨之死与萨吉帕之结盟，至圣菲建城（1538年）止。')], BASRC)

HUSRC = X2(W, MUW, MUX)
HUN = NEW(dict(evidence_tier='B', name_en='Zacazgo of Hunza', name_zh='洪萨萨克国', founder_en='Michuá', founder_zh='米丘阿', present_day_codes='COL', enwiki='', wikidata=''),
    [SPAN(1470, 1539, CA, XA, DP, HUSRC,
        'The northern Muisca confederation under the zaque (hoa) of Hunza (Tunja), tested under R1 a (S345 C011; D6 a). From Michuá (c. 1470), who fought a '
        'sixteen-year war with Saguamanchica and fell at Chocontá (c. 1490); Quemuenchatocha ("Eucaneme" in the earliest sources) led the caciques of Gámeza, '
        'Sugamuxi, Tundama and Sáchica against Nemequene (1514) and ruled from Hunza with the caciques of Ramiriquí, Turmequé, Samacá and the others as '
        'dependants (F3; enwiki). Traditional (nominal) start: Hunzahúa, the founder of Hunza in tradition, before c. 1470 (recorded i4 with the legendary '
        'rulers, X1522). The term "zaque" is of disputed validity and the chronicles\' accounts are disputed as for Bacatá. Quesada took Hunza and Eucaneme '
        '(20 August 1537); his nephew Aquiminzaque succeeded by Muisca rule and ruled the northern Muisca while the Spanish campaigned. Ends with the founding '
        'of Tunja on the site of Hunza by Gonzalo Suárez Rendón (6 August 1539; V1; D6 b: 1537). Nominal end: 1540 (Aquiminzaque, who had revolted, was '
        'beheaded at Tunja by Hernán Pérez de Quesada). Evidence tier B (I4 v1.24): first contemporary record 1537 (Quesada\'s expedition); the earlier reigns '
        'are known from the chronicles. No article of its own in enwiki (S312a).',
        '洪萨（通哈）萨克（hoa）治下之北穆伊斯卡联合体，依R1 a检验（S345 C011；D6 a）。自米丘阿（约1470年）起：其与萨瓜曼奇卡交战十六年，殁于乔孔塔（约1490年）；凯门查托查（早期资料称“埃乌卡内梅”）'
        '率加梅萨、苏加穆西、通达马与萨奇卡诸酋长抗内梅肯内（1514年），自洪萨统治，以拉米里基、图尔梅克、萨马卡等酋长为附庸（F3；英文维基）。传统（名义）起始：约1470年以前之洪萨胡阿'
        '（传说中洪萨之建立者；与传说统治者一并录为i4，X1522）。“萨克”一称是否成立有争议，编年史之叙述亦如巴卡塔有争议。克萨达取洪萨并执埃乌卡内梅（1537年8月20日）；其外甥阿基明萨克依穆伊斯卡继承法即位，'
        '于西班牙人征战期间统治北穆伊斯卡。止于贡萨洛·苏亚雷斯·伦东于洪萨故址建通哈城（1539年8月6日；V1；D6 b：1537年）。名义终止：1540年（起事之阿基明萨克为埃尔南·佩雷斯·德克萨达斩首于通哈）。'
        '证据等级B（I4 v1.24）：最早同时代记载为1537年（克萨达之远征）；此前诸王见于编年史。英文维基无专条（S312a）。')],
    [P(1470, 1539, 'The zaques of Hunza', '洪萨诸萨克', 'From Michuá (c. 1470): the wars with Bacatá, the Battle of Chocontá (c. 1490), Quemuenchatocha\'s long reign, '
       'the coalition of 1514 and the truce, Quesada\'s capture of Hunza (1537) and Aquiminzaque\'s rule, until the founding of Tunja (1539).',
       '自米丘阿（约1470年）起：与巴卡塔之战，乔孔塔之战（约1490年），凯门查托查之长期统治，1514年之联盟与休战，克萨达攻取洪萨（1537年）与阿基明萨克之统治，至通哈建城（1539年）止。')], HUSRC)

PASRC = X2(W, PAW, MRX)
PAL = NEW(dict(evidence_tier='A', name_en='Palmares', name_zh='帕尔马里斯', founder_en='Ganga Zumba', founder_zh='甘加·宗巴', present_day_codes='BRA',
               enwiki='Palmares (quilombo)', wikidata='Q1542741'),
    [SPAN(1640, 1694, CA, XA, PB, PASRC,
        'The kingdom of the mocambos of the Serra da Barriga in the interior of Pernambuco (Angola Janga), tested under R3 a (S345 C018; D9 a). From the 1640s, '
        'when the mocambos had "consolidated into larger entities ruled by kings" (Barlaeus 1647; Blaer\'s expedition of 1645 found a town of 220 buildings with a '
        'church, four smithies and a council house; enwiki): a king and council over some ten settlements headed by his kin, with officials, judges and a '
        'standing army, in a territory where colonial law did not run (the Kīngitanga reading, S147 R3 a). Nominal start: 1605 (runaways\' mocambos in the '
        'Palmares backlands from 1602–1605, small and scattered). Ganga Zumba ("Ganazumba" in the governor\'s letter of 1678) accepted the governor of '
        'Pernambuco\'s peace of 1678 and moved his followers to Cucaú; Zumbi rejected it and ruled the rest as king, so the peace did not bind his state (R3 a). '
        'Ends when Domingos Jorge Velho\'s army stormed Macaco (February 1694; I2). Nominal end: 1695 (Zumbi, betrayed, was killed on 20 November 1695). '
        'Evidence tier A (I4 v1.24): first contemporary record 1645 (Blaer\'s journal; the Dutch accounts of Barlaeus and Nieuhof).',
        '伯南布哥内地巴里加山诸逃奴村（莫坎博）之王国（小安哥拉），依R3 a检验（S345 C018；D9 a）。自17世纪40年代起，诸莫坎博已“合并为由国王统治之较大实体”（巴莱乌斯1647年；1645年布莱尔之远征'
        '见一城有二百二十栋房屋，附教堂、四座铁匠铺与议事屋；英文维基）：国王与议会统辖约十处由其亲属主持之聚落，设官员、法官与常备军，所据之地殖民地法律不行（基恩吉坦加解读，S147 R3 a）。'
        '名义起始：1605年（1602—1605年起帕尔马里斯腹地已有零散之小逃奴村）。甘加·宗巴（1678年总督信中作“加纳宗巴”）接受伯南布哥总督1678年之和约，率部众迁往库考；宗比拒之，以国王身份统治其余部众，'
        '故该和约不约束其国（R3 a）。止于多明戈斯·若热·韦柳之军攻破马卡科（1694年2月；I2）。名义终止：1695年（宗比遭出卖，于1695年11月20日被杀）。证据等级A（I4 v1.24）：最早同时代记载为1645年'
        '（布莱尔之日志；巴莱乌斯与纽霍夫之荷兰记述）。')],
    [P(1640, 1678, 'The kings of Palmares', '帕尔马里斯诸王', 'From the consolidation of the mocambos (1640s): the Dutch expeditions of 1644–1645, the Portuguese '
       'entradas after 1654, Ganga Zumba\'s court at Macaco, until Fernão Carrilho\'s campaign and the peace of 1678.', '自诸莫坎博之合并（17世纪40年代）起：1644—1645年荷兰之远征，'
       '1654年后葡萄牙之征讨，甘加·宗巴于马卡科之宫廷，至费尔南·卡里略之战役与1678年和约止。'),
     P(1678, 1694, 'Zumbi\'s Angola Janga', '宗比之小安哥拉', 'From Zumbi\'s rejection of the peace (1678): Ganga Zumba\'s death at Cucaú, the war against the '
       'expeditions of 1680–1686 and the bandeirantes, until the fall of Macaco (1694).', '自宗比拒绝和约（1678年）起：甘加·宗巴死于库考，抗击1680—1686年诸远征与开拓者，至马卡科陷落（1694年）止。')],
    PASRC)

BESRC = X2(W, BEW, BEX)
BER = NEW(dict(evidence_tier='A', name_en='Rebel Government of Berbice', name_zh='伯比斯起义政府', founder_en='Coffij', founder_zh='科菲', present_day_codes='GUY',
               enwiki='', wikidata=''),
    [SPAN(1763, 1764, XA, XA, PB, BESRC,
        'The government of the rising enslaved people of the Dutch colony of Berbice, tested under I3 and the v1.57 note (S345 C023; D14 a). From the rising on '
        'the plantations of the Canje (23 February) and the Berbice river (Hollandia, 27 February 1763): Coffij was installed as political leader and '
        '"self-proclaimed Governor", appointed Accara captain of the army, kept the captured plantations working and corresponded with Governor van Hoogenheim, '
        'proposing (2 April 1763) a partition with the Dutch on the coast and his people on the upper river. "For almost a year, the rebels held on to southern '
        'Berbice, while the Dutch were able to hold on to the north" (enwiki; Kars, Blood on the River, 2020): a frontier, not a patchwork. The stored start is '
        'the rising (1763); no earlier start is claimed. Atta revolted against Coffij, who killed himself (reported 19 October 1763), and led to the end. Ends '
        'with the Dutch reconquest after the six ships of 1 January 1764: Atta and Accara were captured and the last captain, Accabre, taken on 15 April 1764 (I2). '
        'The state did not live on. Evidence tier A (I4 v1.24): first contemporary record 1763 (Coffij\'s letters and the governor\'s reports; the interrogations of 1764). '
        'No article of its own in enwiki ("Berbice Rebellion" is the event; S312a).',
        '荷属伯比斯殖民地起事被奴役者之政府，依I3及v1.57注解检验（S345 C023；D14 a）。自坎耶河诸种植园（2月23日）与伯比斯河（霍兰迪亚，1763年2月27日）之起事起：科菲被立为政治领袖，'
        '“自称总督”，任命阿卡拉为军队首领，维持所夺种植园之生产，并与范霍亨海姆总督通信，提议（1763年4月2日）分治：荷兰人据沿海，其民据上游。“近一年间起事者据有伯比斯南部，荷兰人仅保住北部”'
        '（英文维基；卡斯《河上之血》，2020年）：为一条前线，而非犬牙交错。所存起始即起事之年（1763年）；不另立更早之起始。阿塔起而反科菲，科菲自尽（1763年10月19日报知），阿塔领导至终。'
        '止于1764年1月1日六艘船抵达后荷兰之收复：阿塔与阿卡拉被俘，最后之首领阿卡布雷于1764年4月15日被擒（I2）。国家未延续。证据等级A（I4 v1.24）：最早同时代记载为1763年（科菲之书信与总督之报告；'
        '1764年之审讯记录）。英文维基无专条（“Berbice Rebellion”为事件条目；S312a）。')],
    [P(1763, 1764, 'The rebel government on the Berbice', '伯比斯河上之起义政府', 'From the rising (February 1763): Coffij\'s government, the letters to van '
       'Hoogenheim, the attack on Dageraad, Atta\'s revolt and Coffij\'s death, until the Dutch reconquest (1764).', '自起事（1763年2月）起：科菲之政府，致范霍亨海姆之书信，进攻达赫拉德，'
       '阿塔之反叛与科菲之死，至荷兰收复（1764年）止。', short=('the whole polity, fifteen months', '政体之全部，十五个月'))], BESRC)

NEWP = [WAR, TIW, MOC, SIC, BAC, HUN, PAL, BER]
SRC.update({WAR: WASRC, TIW: TWSRC, MOC: MOSRC, SIC: SISRC, BAC: BASRC, HUN: HUSRC, PAL: PASRC, BER: BESRC})
ALL = OLD + NEWP

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = 0
def chk(pid_, rid, s, e, cert, nen, nzh, sp=XA, ep=XA, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role='monarch', acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
AN04 = ('Named in the Anónimo de 1604 (Historia anónima de Trujillo); reign dates are modern estimates (Rowe 1948).', '见于《1604年无名氏编年史》（特鲁希略无名氏史）；在位年代为现代推算（罗1948年）。')
# --- Chimor: the Anónimo de 1604 via enwiki and Rowe 1948
chk(CHI, 'R006712', 1275, 1310, DP, *AN04, sp=CA, ep=CA)
chk(CHI, 'R006713', 1310, 1345, DP, 'Guacricur in enwiki, son of Taycanamo; he took the lower Moche valley. ' + AN04[0], '英文维基作瓜克里库尔，塔伊卡纳莫之子；取莫切河谷下游。' + AN04[1], sp=CA, ep=CA)
chk(CHI, 'R006714', 1345, 1380, DP, 'Taycanamo\'s grandson, who conquered the upper valley and began the expansion north and south. The chronicle places about seven '
    'unnamed rulers between him and Minchançaman. ' + AN04[0], '塔伊卡纳莫之孙，取河谷上游并始向南北扩张。编年史于其与明昌卡曼之间置约七位无名之君。' + AN04[1], sp=CA, ep=CA)
chk(CHI, 'R006715', 1450, 1470, DP, 'The last independent king, defeated and taken to Cusco by Topa Inca (c. 1470). ' + AN04[0], '末代独立之王，为图帕克·印加击败并押往库斯科（约1470年）。'
    + AN04[1], sp=CA, ep=CA)
# --- Inca: the chronicles via enwiki; Rowe 1945 (Cabello Valboa's dates); WorldStatesmen for 1532–1533
EARLY = ('Early ruler of the Kingdom of Cusco in the chronicles; the dates are schematic (Rowe 1945).', '编年史中库斯科王国之早期君主；年代为示意性推算（罗1945年）。')
for rid, s, e in [('R009259', 1200, 1230), ('R009260', 1230, 1260), ('R009261', 1260, 1290), ('R009262', 1290, 1320), ('R009263', 1320, 1350),
                  ('R009264', 1350, 1380), ('R009265', 1380, 1410), ('R009266', 1410, 1438)]:
    chk(INC, rid, s, e, DP, *EARLY, sp=CA, ep=CA)
chk(INC, 'R014196', 1438, 1471, PB, 'Seized the throne after the defeat of the Chanka (c. 1438; Rowe 1945, after Cabello Valboa); WorldStatesmen: the Inca Empire established 1438',
    '击败昌卡人后夺位（约1438年；罗1945年，据卡韦略·巴尔沃亚）；WorldStatesmen：1438年建立印加帝国', sp=CA, ep=CA)
chk(INC, 'R014197', 1471, 1493, PB, 'Conqueror of Chimor, Quito and Chile as his father\'s general and as Sapa Inca from c. 1471 (Rowe 1945)', '以父之将及约1471年起之萨帕·印加身份征服奇穆、基多与智利（罗1945年）',
    sp=CA, ep=CA)
chk(INC, 'R014198', 1493, 1527, PB, 'Died in the epidemic at Quito; Rowe gives 1525, enwiki c. 1527', '卒于基多之疫病；罗作1525年，英文维基作约1527年', sp=CA, ep=CA)
chk(INC, 'R014199', 1527, 1532, PB, 'Sapa Inca at Cusco; defeated and captured by Atahualpa\'s generals (1532), killed on his orders (1532–1533)', '库斯科之萨帕·印加；为阿塔瓦尔帕之将击败俘获（1532年），依其命被杀（1532—1533年）',
    sp=CA, ep=YR)
chk(INC, 'R014200', 1532, 1533, CT, 'Victor of the civil war; captured by Pizarro at Cajamarca (16 November 1532) and executed (26 July 1533; WorldStatesmen)',
    '内战之胜者；于卡哈马卡为皮萨罗所俘（1532年11月16日），1533年7月26日被处决（WorldStatesmen）', sp=YR, ep=XA)
# --- Neo-Inca State: enwiki against WorldStatesmen
chk(NEO, 'R014202', 1537, 1544, CT, 'Son of Huayna Capac; crowned by Pizarro in December 1533; revolted in 1536 (siege of Cusco) and withdrew to Vitcos and Vilcabamba in 1537; '
    'murdered by Almagrist refugees (1544)', '瓦伊纳·卡帕克之子；1533年12月由皮萨罗加冕；1536年起事（围攻库斯科），1537年退守比特科斯与比尔卡班巴；1544年为阿尔马格罗派避难者所杀')
chk(NEO, 'R024197', 1544, 1558, CT, 'Son of Manco, nine years old at his accession, with regents; left Vilcabamba for Lima and accepted a pardon and Yucay (1557–1558); died 1560',
    '曼科之子，即位时九岁，由摄政辅佐；离比尔卡班巴赴利马，受赦并得尤凯（1557—1558年）；卒于1560年', sp=XA, ep=YR)
chk(NEO, 'R024198', 1558, 1571, CT, 'Half-brother of Sayri Túpac; ruled Vilcabamba from his brother\'s departure; Treaty of Acobamba (1566); baptised 1568; dictated his '
    'Instrucción (1570); died 1571', '赛里·图帕克之异母兄弟；自其兄离去起统治比尔卡班巴；《阿科班巴条约》（1566年）；1568年受洗；1570年口述《陈述》；卒于1571年', sp=YR, ep=XA)
chk(NEO, 'R024199', 1571, 1572, CT, 'Last Sapa Inca; captured by Toledo\'s expedition and executed in Cusco (24 September 1572; WorldStatesmen)', '末代萨帕·印加；为托莱多远征军俘获，'
    '1572年9月24日于库斯科被处决（WorldStatesmen）')
# --- Bacatá (zipas): enwiki "Muisca rulers" against the Academia de Historia de Cundinamarca
ZP, ZQ = 'title.zipa', 'title.zaque'
add(BAC, 'Saguamanchica', '萨瓜曼奇卡', 1470, 1490, DP, 'Cacique of Chía; zipa from c. 1470; fell at Chocontá (c. 1490) (enwiki; Academia de Historia de Cundinamarca: "Samaguachica" '
    'enlarged the Muisca territory)', '奇亚酋长；约1470年起为齐帕；殁于乔孔塔（约1490年）（英文维基；昆迪纳马卡历史学会：“萨马瓜奇卡”扩大穆伊斯卡疆域）', ZP, sp=CA, ep=CA,
    alt_name_en='Sacuan Machica', alt_name_zh='萨昆·马奇卡')
add(BAC, 'Nemequene', '内梅肯内', 1490, 1514, DP, 'Nephew of Saguamanchica; author of the code of Nemequene; wounded at the Arroyo de las Vueltas and died five days later (1514)',
    '萨瓜曼奇卡之外甥；内梅肯内法典之制定者；于阿罗约德拉斯布埃尔塔斯负伤，五日后卒（1514年）', ZP, sp=CA, ep=XA)
add(BAC, 'Tisquesusa', '蒂斯克苏萨', 1514, 1537, PB, 'Nephew of Nemequene; zipa at the conquest; killed by a Spanish soldier near Facatativá (1537); called "Bogotá" in the '
    'earliest sources (the name Tisquesusa is Castellanos\'s)', '内梅肯内之外甥；征服时之齐帕；1537年于法卡塔蒂瓦附近为西班牙士兵所杀；早期资料称“波哥大”（蒂斯克苏萨之名出自卡斯特利亚诺斯）', ZP,
    alt_name_en='Bogotá', alt_name_zh='波哥大')
add(BAC, 'Sagipa', '萨吉帕', 1537, 1538, PB, 'Brother of Tisquesusa, against the rule that the nephew (the cacique of Chía) succeed; allied with Quesada at Tocarema (20 August '
    '1538); this row to the founding of Santafé; held by the Spanish and died under torture (1539)', '蒂斯克苏萨之弟，违外甥（奇亚酋长）继位之规；于托卡雷马与克萨达结盟（1538年8月20日）；'
    '本行至圣菲建城；为西班牙人所执，受刑而死（1539年）', ZP, alt_name_en='Saquezazipa', alt_name_zh='萨克萨齐帕')
# --- Hunza (zaques)
add(HUN, 'Michuá', '米丘阿', 1470, 1490, DP, 'Second zaque in the chronicles; fell at Chocontá with Saguamanchica (c. 1490)', '编年史中之第二位萨克；与萨瓜曼奇卡同殁于乔孔塔（约1490年）', ZQ,
    sp=CA, ep=CA, alt_name_en='Michica', alt_name_zh='米奇卡')
add(HUN, 'Quemuenchatocha', '凯门查托查', 1490, 1537, PB, 'Zaque from c. 1490; taken prisoner by Quesada at Hunza (20 August 1537) and died soon after at Ramiriquí; '
    '"Eucaneme" in the earliest sources', '约1490年起为萨克；1537年8月20日于洪萨为克萨达所俘，不久卒于拉米里基；早期资料称“埃乌卡内梅”', ZQ, sp=CA, ep=XA,
    alt_name_en='Eucaneme', alt_name_zh='埃乌卡内梅')
add(HUN, 'Aquiminzaque', '阿基明萨克', 1537, 1539, PB, 'Nephew of Eucaneme, zaque from his capture (August 1537); revolted and was beheaded at Tunja (1540); this row to the '
    'founding of Tunja', '埃乌卡内梅之外甥，自其被俘（1537年8月）起为萨克；起事，1540年于通哈被斩首；本行至通哈建城', ZQ, alt_name_en='Quiminza', alt_name_zh='基明萨')
# --- Palmares: enwiki against Lara (Pesquisa FAPESP) and Schwartz
add(PAL, 'Ganga Zumba', '甘加·宗巴', 1670, 1678, PB, 'King at Macaco by the 1670s ("Ganazumba" in the governor\'s letter of 1678); accepted the peace of 1678 and moved to Cucaú, '
    'where he died (poisoned, 1678); earlier kings are not named', '17世纪70年代已为马卡科之王（1678年总督信中作“加纳宗巴”）；接受1678年和约迁往库考，卒于彼（中毒，1678年）；更早之王不详',
    'title.king', sp=CA, ep=XA, alt_name_en='Ganazumba', alt_name_zh='加纳宗巴')
add(PAL, 'Zumbi', '宗比', 1678, 1694, CT, 'Nephew of Ganga Zumba; rejected the peace and ruled Angola Janga as king; this row to the fall of Macaco (1694); killed on 20 November 1695',
    '甘加·宗巴之外甥；拒和约，以国王身份统治小安哥拉；本行至马卡科陷落（1694年）；1695年11月20日被杀', 'title.king')
# --- Berbice: enwiki against Kars (History Today, AAIHS) and Stabroek News
add(BER, 'Coffij', '科菲', 1763, 1763, CT, 'Cooper of Lilienburg; "self-proclaimed Governor" from February–March 1763; killed himself after Atta\'s revolt (reported 19 October 1763)',
    '利连堡之箍桶匠；1763年2—3月起“自称总督”；阿塔反叛后自尽（1763年10月19日报知）', 'title.governor', role='head_of_state', alt_name_en='Cuffy', alt_name_zh='卡菲')
add(BER, 'Atta', '阿塔', 1763, 1764, PB, 'Captain who revolted against Coffij and led the rebels from October 1763 until his capture by the Dutch (early 1764)',
    '反科菲之首领，自1763年10月领导起事者，至1764年初为荷兰人所俘', 'title.captain', role='head_of_state')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows over the whole polity
def span1(pid_):
    s_ = d.spans(pid_)[0]
    return int(s_['start']), int(s_['end']), s_['start_precision'], s_['end_precision']
def A(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, sp=None, ep=None):
    s0, e0, sp0, ep0 = span1(pid_)
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s or s0), end=str(e or e0), start_precision=sp if sp is not None else sp0,
                    end_precision=ep if ep is not None else ep0, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])
for pid_, gv, nen, nzh, cert in [
        (CHI, 'gov.mon', 'Divine kingship at Chan Chan, each king building his own compound (ciudadela)', '昌昌之神圣王权，诸王各建其围院', PB),
        (INC, 'gov.mon', 'The Sapa Inca, son of the Sun, with the royal panacas and, from Pachacuti, the decimal administration', '太阳之子萨帕·印加，偕王家帕纳卡，自帕查库蒂起行十进制行政', CT),
        (NEO, 'gov.mon', 'The Sapa Inca in exile with his captains', '流亡之萨帕·印加偕其将领', CT),
        (WAR, 'gov.mon', 'An expansive state of unknown form (archaeology)', '形态不详之扩张国家（考古）', DP),
        (TIW, 'gov.theocracy', 'A ceremonial capital ruled through temple cults and powerful lineages (archaeology)', '借神庙崇拜与强大世系统治之礼仪之都（考古）', DP),
        (MOC, 'gov.mon', 'Warrior-priest lords at the Huacas de Moche (archaeology)', '莫切神庙之武士祭司领主（考古）', DP),
        (SIC, 'gov.theocracy', 'The "theocratic state" of the Sicán lords (Shimada)', '西坎领主之“神权国家”（岛田）', DP),
        (BAC, 'gov.mon', 'The zipa, succeeded by his eldest sister\'s son, with the caciques of the confederation', '齐帕，由其长姊之子继位，偕联合体诸酋长', PB),
        (HUN, 'gov.mon', 'The zaque (hoa), succeeded by his nephew, with the caciques of the confederation', '萨克（hoa），由其外甥继位，偕联合体诸酋长', PB),
        (PAL, 'gov.mon', 'A king, perhaps elected by the chiefs of the mocambos, with his kin over the settlements and a council', '或由诸莫坎博首领推举之国王，其亲属分掌诸聚落，并设议会', PB),
        (BER, 'gov.military', 'A self-proclaimed governor and the captains of the rising', '自称之总督与起事诸首领', PB)]:
    A(pid_, 'government_type', gv, '', nen, nzh, cert)
for pid_, pl, role, nen, nzh, cert in [
        (CHI, 'place.chan_chan', 'seat', 'Chan Chan (enwiki)', '昌昌（英文维基）', CT), (INC, 'place.cusco', 'seat', 'Cusco (enwiki)', '库斯科（英文维基）', CT),
        (NEO, 'place.vilcabamba', 'seat', 'Vilcabamba (Espíritu Pampa), with Vitcos (enwiki)', '比尔卡班巴（埃斯皮里图潘帕），并比特科斯（英文维基）', CT),
        (WAR, 'place.huari', 'seat', 'Huari near Ayacucho', '阿亚库乔附近之瓦里', PB), (TIW, 'place.tiwanaku', 'seat', 'Tiwanaku', '蒂瓦纳库', PB),
        (MOC, 'place.huacas_de_moche', 'seat', 'The Huacas de Moche at Cerro Blanco', '塞罗布兰科之莫切神庙', PB),
        (BAC, 'place.funza', 'seat', 'Muyquytá (Bacatá) at modern Funza', '今丰萨之穆伊奎塔（巴卡塔）', PB), (HUN, 'place.tunja', 'seat', 'Hunza, modern Tunja', '洪萨，今通哈', PB),
        (PAL, 'place.macaco', 'seat', 'Macaco on the Serra da Barriga', '巴里加山之马卡科', PB)]:
    A(pid_, 'capital', pl, role, nen, nzh, cert)
A(SIC, 'capital', 'place.batan_grande', 'seat', 'The Sicán precinct at Batán Grande', '巴坦格兰德之西坎圣域', PB, s=900, e=1100, sp=CA, ep=CA)
A(SIC, 'capital', 'place.tucume', 'seat', 'Túcume (El Purgatorio)', '图库梅（“炼狱”）', PB, s=1100, e=1375, sp=CA, ep=CA)
for pid_, attr, val, role, nen, nzh, cert in [
        (CHI, 'language', 'lang.mochica', 'predominant', 'Mochica (Yunga), the language of the north coast', '莫奇卡语（云加语），北部沿海之语言', PB),
        (CHI, 'ethnic_group', 'eth.chimu', 'ruling', 'The Chimú', '奇穆人', PB), (CHI, 'religion', 'rel.chimu_polytheism', 'official', 'The moon cult of Si and the sea', '月神西与海之崇拜', PB),
        (INC, 'ethnic_group', 'eth.inca', 'ruling', 'The Inca nobility of Cusco', '库斯科之印加贵族', CT),
        (INC, 'language', 'lang.quechuan', 'official', 'Quechua, the general language of the empire (runa simi)', '克丘亚语，帝国之通用语（runa simi）', CT),
        (INC, 'religion', 'rel.inca_religion', 'official', 'The cult of Inti and the huacas', '因蒂与瓦卡之崇拜', CT),
        (NEO, 'ethnic_group', 'eth.inca', 'ruling', 'The Inca of Manco\'s court', '曼科宫廷之印加人', CT), (NEO, 'language', 'lang.quechuan', 'official', 'Quechua', '克丘亚语', CT),
        (NEO, 'religion', 'rel.inca_religion', 'official', 'The Inca cult, kept at Vilcabamba', '于比尔卡班巴延续之印加崇拜', CT),
        (MOC, 'language', 'lang.mochica', 'predominant', 'Probably an ancestor of Mochica (the language of the north coast)', '或为莫奇卡语之先祖（北部沿海之语言）', DP),
        (SIC, 'language', 'lang.mochica', 'predominant', 'Mochica, the language of Lambayeque at the conquest', '莫奇卡语，征服时兰巴耶克之语言', DP),
        (BAC, 'ethnic_group', 'eth.muisca', 'ruling', 'The southern Muisca', '南穆伊斯卡人', CT), (BAC, 'language', 'lang.muisca', 'predominant', 'Muysccubun', '穆伊斯库本语', CT),
        (BAC, 'religion', 'rel.muisca_religion', 'official', 'Sué and Chía; the offerings at Lake Guatavita', '苏埃与奇亚；瓜塔维塔湖之献祭', PB),
        (HUN, 'ethnic_group', 'eth.muisca', 'ruling', 'The northern Muisca', '北穆伊斯卡人', CT), (HUN, 'language', 'lang.muisca', 'predominant', 'Muysccubun', '穆伊斯库本语', CT),
        (HUN, 'religion', 'rel.muisca_religion', 'official', 'The sun cult of the Iraca valley', '伊拉卡河谷之太阳崇拜', PB),
        (PAL, 'language', 'lang.mbundu', 'major', 'Kimbundu of the Angolan majority (the names Ganazumba, Angola Janga)', '安哥拉裔多数之金本杜语（加纳宗巴、小安哥拉等名）', DP),
        (PAL, 'language', 'lang.portuguese', 'major', 'Portuguese, the language of the letters and of many settlers', '葡萄牙语，书信与众多居民之语言', DP),
        (PAL, 'religion', 'rel.catholicism', 'major', 'Churches in the mocambos (Blaer 1645), with African practices', '诸莫坎博设教堂（布莱尔1645年），兼有非洲习俗', DP)]:
    A(pid_, attr, val, role, nen, nzh, cert)

# ------------------------------------------------------------------ 6. names and relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (CHI, 'alternative', 'Chimú Empire', '奇穆帝国', 900, 1470, 'enwiki', '英文维基'),
        (WAR, 'alternative', 'Huari', '瓦里', 600, 1000, 'The capital\'s name, also the culture\'s (T-C2)', '都城之名，亦为文化之名（T-C2）'),
        (WAR, 'historiographic', 'Wari Empire', '瓦里帝国', 600, 1000, 'enwiki', '英文维基'),
        (TIW, 'alternative', 'Tiahuanaco', '蒂亚瓦纳科', 600, 1000, 'The Spanish form', '西班牙语形式'),
        (MOC, 'historiographic', 'Southern Moche polity', '南莫切政体', 200, 800, 'enwiki; the culture\'s name (T-C2)', '英文维基；文化之名（T-C2）'),
        (SIC, 'alternative', 'Lambayeque', '兰巴耶克', 900, 1375, 'The Lambayeque culture (enwiki)', '兰巴耶克文化（英文维基）'),
        (BAC, 'alternative', 'Muyquytá', '穆伊奎塔', 1470, 1538, 'The seat in Muysccubun', '穆伊斯库本语之驻地名', ),
        (BAC, 'historiographic', 'Bogotá confederation', '波哥大联合体', 1470, 1538, 'enwiki "Muisca rulers"', '英文维基“Muisca rulers”'),
        (HUN, 'historiographic', 'Tunja confederation', '通哈联合体', 1470, 1539, 'enwiki "Muisca rulers"', '英文维基“Muisca rulers”'),
        (PAL, 'alternative', 'Angola Janga', '小安哥拉', 1640, 1694, '"Little Angola" in the Portuguese accounts', '葡萄牙记述中之“小安哥拉”'),
        (PAL, 'historiographic', 'Quilombo dos Palmares', '帕尔马里斯逃奴堡', 1640, 1694, 'The modern name (contemporaries said mocambo)', '现代之称（时人称mocambo）'),
        (BER, 'historiographic', 'Berbice Rebellion', '伯比斯起义', 1763, 1764, 'enwiki', '英文维基')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)
d.add_relation(SIC, CHI, 'merged_into', start=1375, certainty=PB, source=SRC[SIC], note_en='Lambayeque conquered by Chimor (c. 1375)', note_zh='兰巴耶克为奇穆所征服（约1375年）')

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, aen, azh, p, py, psrc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=psrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NC = ('no Cliopatria layer', 'Cliopatria无图层')
MEAS = {
    CHI: [(3, 1100, 'gis', 'Cliopatria\'s "Chimor" 911–1187: 2,661 km²', 'Cliopatria“Chimor”911—1187年：2,661平方公里', 0.05, 1100, 'the Moche valley', '莫切河谷'),
          (98, 1450, 'gis', 'Cliopatria\'s "Chimu Empire" 1188–1481, peak 97,568 km²', 'Cliopatria“Chimu Empire”1188—1481年，峰值97,568平方公里', 0.5, 1450,
           'the coastal valleys from Tumbes to the Chillón', '自通贝斯至奇永之沿海诸河谷')],
    INC: [(4, 1300, 'estimate', 'the Cusco valley; ' + NC[0], '库斯科河谷；' + NC[1], 0.05, 1300, 'the Cusco valley', '库斯科河谷'),
          (9, 1400, 'gis', 'Cliopatria\'s "Cuzco" 1294–1439, peak 8,783 km²', 'Cliopatria“Cuzco”1294—1439年，峰值8,783平方公里', 0.1, 1400, 'the Cusco region', '库斯科地区'),
          (1700, 1490, 'estimate', 'the empire before the northern wars, from Quito to central Chile; Cliopatria\'s "Inca Empire" peak 2,095,032 km²',
           '北方战争前之帝国，自基多至智利中部；Cliopatria“Inca Empire”峰值2,095,032平方公里', 8, 1490, 'below the common 10–12 million of the 1520s', '低于通行之16世纪20年代一千至一千二百万'),
          (2095, 1525, 'gis', 'Cliopatria\'s "Inca Empire" 1440–1571, peak 2,095,032 km²', 'Cliopatria“Inca Empire”1440—1571年，峰值2,095,032平方公里', 10, 1525,
           'common estimates of 10–12 million', '通行估计一千至一千二百万'),
          (2000, 1530, 'estimate', 'the empire divided by the civil war', '为内战所分之帝国', 9, 1530, 'after the epidemic of the 1520s', '16世纪20年代疫病之后')],
    NEO: [(30, 1540, 'estimate', 'Vilcabamba and the montaña with Manco\'s raids; ' + NC[0], '比尔卡班巴与山林地带并曼科之袭掠所及；' + NC[1], 0.08, 1540, 'Manco\'s followers', '曼科之部众'),
          (20, 1560, 'estimate', 'the province of Vilcabamba; ' + NC[0], '比尔卡班巴省；' + NC[1], 0.05, 1560, 'the Vilcabamba population', '比尔卡班巴之人口')],
    WAR: [(300, 800, 'estimate', 'the highlands and coast from Cajamarca to Moquegua under Wari centres; ' + NC[0], '瓦里诸中心所辖自卡哈马卡至莫克瓜之高地与沿海；' + NC[1], 1, 800,
           'the Ayacucho basin and the provinces', '阿亚库乔盆地与诸省')],
    TIW: [(60, 800, 'estimate', 'the southern Titicaca basin with the Moquegua and Azapa colonies; ' + NC[0], '的的喀喀湖南部盆地并莫克瓜与阿萨帕殖民地；' + NC[1], 0.3, 800,
           'a capital of 10,000–20,000 and hundreds of settlements (enwiki)', '一至二万人之都城与数百聚落（英文维基）')],
    MOC: [(15, 500, 'estimate', 'the Moche valley and the conquered southern valleys to Nepeña; ' + NC[0], '莫切河谷及所征服至内佩尼亚之南部诸河谷；' + NC[1], 0.15, 500,
           'the southern valleys', '南部诸河谷')],
    SIC: [(10, 1000, 'estimate', 'the Motupe, La Leche, Lambayeque and Zaña valleys; ' + NC[0], '莫图佩、拉莱切、兰巴耶克与萨尼亚诸河谷；' + NC[1], 0.1, 1000, 'the Lambayeque valleys',
           '兰巴耶克诸河谷'),
          (8, 1250, 'estimate', 'the Lambayeque valley complex from Túcume; ' + NC[0], '自图库梅统辖之兰巴耶克河谷群；' + NC[1], 0.08, 1250, 'the Lambayeque valleys', '兰巴耶克诸河谷')],
    BAC: [(10, 1500, 'estimate', 'the southern Altiplano and the conquered cacicazgos; the Muisca as a whole held about 25,000 km² (enwiki "Bacatá")',
           '南部高原与所征服之诸酋长领；穆伊斯卡全境约25,000平方公里（英文维基“Bacatá”）', 0.3, 1500, 'a share of the Muisca population', '穆伊斯卡人口之一部'),
          (12, 1530, 'estimate', 'the zipa\'s confederation at the conquest; ' + NC[0], '征服时齐帕之联合体；' + NC[1], 0.4, 1530, 'a share of the Muisca population', '穆伊斯卡人口之一部')],
    HUN: [(8, 1520, 'estimate', 'the northern Altiplano around Hunza; ' + NC[0], '洪萨周边之北部高原；' + NC[1], 0.25, 1520, 'a share of the Muisca population', '穆伊斯卡人口之一部')],
    PAL: [(6, 1670, 'estimate', 'the Serra da Barriga and the mocambos of the Palmares backlands; ' + NC[0], '巴里加山与帕尔马里斯腹地之诸莫坎博；' + NC[1], 0.011, 1670,
           'Schwartz: about 11,000 (enwiki); older estimates of 20,000', '施瓦茨：约一万一千（英文维基）；旧估计二万'),
          (5, 1690, 'estimate', 'Macaco and the remaining mocambos; ' + NC[0], '马卡科与残余之莫坎博；' + NC[1], 0.008, 1690, 'after Ganga Zumba\'s followers left for Cucaú',
           '甘加·宗巴部众迁往库考之后')],
    BER: [(4, 1763, 'estimate', 'the upper Berbice and Canje rivers held by the rebels; ' + NC[0], '起事者所据之伯比斯河与坎耶河上游；' + NC[1], 0.003, 1763,
           'about 3,000 rebels of some 4,000 enslaved people (enwiki)', '约四千被奴役者中约三千起事者（英文维基）')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), m in zip(rows_, MEAS[pid_]):
        a, ay, am, aen, azh, p, py, pen, pzh = m
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        MS(sid, a, ay, am, asrc, aen, azh, p, py, SRC[pid_], pen, pzh)
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a)
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
ev('Chimú conquest of Lambayeque', '奇穆征服兰巴耶克', 'evt.annexation', 1375, 1375, [(CHI, 'party', ''), (SIC, 'affected', EN_)],
   'Chimor took the Lambayeque valleys and the Late Sicán capital of Túcume (c. 1375), ending the Sicán state (enwiki "Sican culture", "Chimor").',
   '奇穆夺取兰巴耶克诸河谷与晚西坎之都图库梅（约1375年），西坎国家告终（英文维基“Sican culture”“Chimor”）。', X2(SISRC, ANW), certainty=PB, start_precision=CA, end_precision=CA)
ev('Inca–Chanka war', '印加—昌卡战争', 'evt.war', 1438, 1438, [(INC, 'party', PH_)],
   'The Chanka attacked Cusco; Viracocha Inca fled and his son Cusi Yupanqui defeated them, took the throne as Pachacuti and began the empire (c. 1438; the '
   'chronicles, Rowe 1945).', '昌卡人进攻库斯科；维拉科查·印卡出逃，其子库西·尤潘基击败之，登位为帕查库蒂并开创帝国（约1438年；编年史，罗1945年）。', SRC[INC], certainty=PB,
   start_precision=CA, end_precision=CA)
ev('Inca conquest of Chimor', '印加征服奇穆', 'evt.invasion', 1470, 1470, [(INC, 'party', ''), (CHI, 'affected', EN_)],
   'Topa Inca, commanding for Pachacuti, defeated Minchançaman and took Chan Chan; the king was taken to Cusco (c. 1470; enwiki "Chimor").',
   '图帕克·印加奉帕查库蒂之命击败明昌卡曼并取昌昌；国王被押往库斯科（约1470年；英文维基“Chimor”）。', X2(SRC[CHI], SRC[INC]), certainty=PB, start_precision=CA, end_precision=CA)
ev('Inca Civil War', '印加内战', 'evt.civil_war', 1529, 1532, [(INC, 'party', '')],
   'The war between Huáscar at Cusco and Atahualpa in the north after Huayna Capac\'s death, ended by Atahualpa\'s generals\' capture of Huáscar (1532).',
   '瓦伊纳·卡帕克死后库斯科之瓦斯卡尔与北方之阿塔瓦尔帕之战，以阿塔瓦尔帕之将俘获瓦斯卡尔告终（1532年）。', SRC[INC], certainty=PB, start_precision=CA)
ev('Battle of Cajamarca', '卡哈马卡之战', 'evt.battle', 1532, 1532, [(INC, 'party', '')],
   'Francisco Pizarro\'s men seized Atahualpa in the square of Cajamarca and killed his escort (16 November 1532; WorldStatesmen).', '弗朗西斯科·皮萨罗之部众于卡哈马卡广场擒阿塔瓦尔帕并杀其扈从'
   '（1532年11月16日；WorldStatesmen）。', SRC[INC], start_month='11', start_day='16')
ev('Execution of Atahualpa', '阿塔瓦尔帕被处决', 'evt.assassination', 1533, 1533, [(INC, 'affected', EN_)],
   'Atahualpa was garrotted at Cajamarca on 26 July 1533; Pizarro crowned Túpac Huallpa and took Cusco on 15 November 1533 (WorldStatesmen).',
   '阿塔瓦尔帕于1533年7月26日在卡哈马卡被绞杀；皮萨罗立图帕克·瓦尔帕，并于1533年11月15日取库斯科（WorldStatesmen）。', SRC[INC], start_month='7', start_day='26')
ev('Manco Inca\'s withdrawal to Vilcabamba', '曼科·印加退守比尔卡班巴', 'evt.independence', 1537, 1537, [(NEO, 'party', ST_)],
   'After the siege of Cusco (1536–1537) and the battle of Ollantaytambo, Manco Inca abandoned the highlands and withdrew to Vitcos and Vilcabamba, where he '
   'set up the Neo-Inca State (1537; enwiki).', '围攻库斯科（1536—1537年）与奥扬泰坦博之战后，曼科·印加放弃高地，退守比特科斯与比尔卡班巴，建立新印加国（1537年；英文维基）。', SRC[NEO])
ev('Treaty of Acobamba', '阿科班巴条约', 'evt.treaty', 1566, 1566, [(NEO, 'party', '')],
   'Titu Cusi agreed with Governor García de Castro\'s envoys to accept missionaries and Spanish suzerainty in name; no official or garrison entered Vilcabamba '
   '(1566; enwiki).', '蒂图·库西与总督加西亚·德卡斯特罗之使者议定接纳传教士并名义上承认西班牙宗主权；无官员或驻军进入比尔卡班巴（1566年；英文维基）。', SRC[NEO], certainty=PB)
ev('Spanish capture of Vilcabamba', '西班牙攻占比尔卡班巴', 'evt.invasion', 1572, 1572, [(NEO, 'affected', EN_)],
   'Viceroy Toledo\'s expedition took Vilcabamba (24 June 1572); Túpac Amaru was captured and executed in Cusco on 24 September 1572 (WorldStatesmen).',
   '托莱多总督之远征军攻占比尔卡班巴（1572年6月24日）；图帕克·阿马鲁被俘，9月24日于库斯科被处决（WorldStatesmen）。', SRC[NEO], start_month='6', start_day='24')
ev('Battle of Chocontá', '乔孔塔之战', 'evt.battle', 1490, 1490, [(BAC, 'party', ''), (HUN, 'party', '')],
   'The zipa Saguamanchica and the zaque Michuá met at Chocontá with armies the chronicles put at 50,000 and 60,000; both fell, the zipa\'s side winning (c. 1490; '
   'enwiki).', '齐帕萨瓜曼奇卡与萨克米丘阿会战于乔孔塔，编年史称双方各五万与六万之众；二王俱殁，齐帕一方获胜（约1490年；英文维基）。', X2(BASRC, HUSRC), certainty=DP, start_precision=CA, end_precision=CA)
ev('Battle of the Arroyo de las Vueltas', '阿罗约德拉斯布埃尔塔斯之战', 'evt.battle', 1514, 1514, [(BAC, 'party', PH_), (HUN, 'party', '')],
   'Nemequene\'s army fought the zaque Quemuenchatocha and the caciques of Gámeza, Iraca, Tundama and Sáchica; the zipa was wounded by an arrow and died five days '
   'later (1514; enwiki).', '内梅肯内之军与萨克凯门查托查及加梅萨、伊拉卡、通达马、萨奇卡诸酋长交战；齐帕中箭，五日后卒（1514年；英文维基）。', X2(BASRC, HUSRC), certainty=DP)
ev('Spanish conquest of the Muisca', '西班牙征服穆伊斯卡', 'evt.invasion', 1537, 1540, [(BAC, 'affected', EN_), (HUN, 'affected', EN_)],
   'Gonzalo Jiménez de Quesada\'s expedition from Santa Marta entered the Altiplano (March 1537), took Bacatá and Hunza (20 August 1537) and burned the Sun Temple '
   'of Sugamuxi; Santafé de Bogotá (1538) and Tunja (1539) were founded on the Muisca seats; Aquiminzaque was beheaded (1540; enwiki).',
   '贡萨洛·希门尼斯·德克萨达自圣玛尔塔出发之远征进入高原（1537年3月），取巴卡塔与洪萨（1537年8月20日），焚苏加穆西太阳神庙；圣菲波哥大（1538年）与通哈（1539年）建于穆伊斯卡故地；'
   '阿基明萨克被斩首（1540年；英文维基）。', X2(BASRC, HUSRC), start_month='3')
ev('Blaer\'s expedition to Palmares', '布莱尔远征帕尔马里斯', 'evt.invasion', 1645, 1645, [(PAL, 'affected', '')],
   'Johan Blaer\'s Dutch expedition reached one of the great mocambos, abandoned, with 220 buildings, a church, four smithies and a council house (1645; enwiki).',
   '约翰·布莱尔之荷兰远征抵一大莫坎博，已遭遗弃，有二百二十栋房屋、教堂、四座铁匠铺与议事屋（1645年；英文维基）。', PASRC)
ev('Peace of Cucaú', '库考和约', 'evt.treaty', 1678, 1678, [(PAL, 'party', PH_)],
   'Ganga Zumba accepted the governor of Pernambuco\'s pardon on condition that his people move to Cucaú and return runaways not born in Palmares; Zumbi refused, '
   'and the peace was recognised by a royal charter of 1682 (1678; enwiki; Lara).', '甘加·宗巴接受伯南布哥总督之赦免，条件为其民迁往库考并交还非生于帕尔马里斯之逃奴；宗比拒之，'
   '该和约于1682年获王室特许状承认（1678年；英文维基；拉腊）。', PASRC)
ev('Fall of Macaco', '马卡科陷落', 'evt.siege', 1694, 1694, [(PAL, 'affected', EN_)],
   'Domingos Jorge Velho and Bernardo Vieira de Melo stormed the royal town of Macaco on the Serra da Barriga (January–February 1694); Zumbi escaped and was '
   'killed on 20 November 1695 (enwiki).', '多明戈斯·若热·韦柳与贝尔纳多·维埃拉·德梅洛攻破巴里加山之王城马卡科（1694年1—2月）；宗比出逃，1695年11月20日被杀（英文维基）。', PASRC)
ev('Rising on Plantation Hollandia', '霍兰迪亚种植园起事', 'evt.revolt', 1763, 1763, [(BER, 'party', ST_)],
   'The enslaved people of Hollandia on the Berbice river rose on 27 February 1763, after the Magdalenenberg rising of 23 February, and the revolt spread down '
   'the river; Fort Nassau was abandoned (enwiki).', '伯比斯河霍兰迪亚之被奴役者继2月23日马格达莱嫩贝赫起事之后，于1763年2月27日起事，起事沿河而下蔓延；拿骚堡被弃（英文维基）。', BESRC,
   start_month='2', start_day='27')
ev('Dutch reconquest of Berbice', '荷兰收复伯比斯', 'evt.war', 1764, 1764, [(BER, 'affected', EN_)],
   'Six ships with 600 men arrived on 1 January 1764; the expeditions captured Atta and Accara, and Accabre, the last rebel captain, on 15 April 1764; some 1,800 '
   'rebels died (enwiki).', '1764年1月1日六艘船载六百人抵达；诸远征俘获阿塔与阿卡拉，最后之起事首领阿卡布雷于1764年4月15日被擒；约一千八百名起事者丧生（英文维基）。', BESRC)

# ------------------------------------------------------------------ 9. records (exclusions.csv): D4, D7, D8, C008, D10–D13
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=REG, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S346)', reason_zh=rzh + '（S346）'))
X('Formative centres without evidence of central administration (Caral and the Caral–Supe centres, c. 2600–1800 BCE; Chavín de Huántar, c. 900–250 BCE; Pukara, '
  'c. 400 BCE – 400 CE)', '无中央管理证据之形成期中心（卡拉尔与卡拉尔—苏佩诸中心，约前2600—前1800年；查文德万塔尔，约前900—前250年；普卡拉，约前400—400年）', -2600, 400, CA, CA,
  'non_polity', '', X2(W, MSW),
  'Tested under tier C (S345 C002; S346 D4 a). Caral–Supe had "as many as thirty major population centers" in the Supe, Pativilca and Fortaleza valleys, the '
  'oldest at Huaricanga, with platform mounds and sunken plazas but no evidence that one centre ruled the others (T-C1), and its only sign of administration, '
  'a quipu reported from Caral, is single, undeciphered and unpublished; Chavín de Huántar was the temple centre of a religious cult spread over the Early '
  'Horizon, without a settlement hierarchy or administration; Pukara headed "a hierarchy of smaller centers and villages" in the northern Titicaca basin '
  'but shows no central administration. Under D4 b Caral would be added c. 2600–1800 BCE (Shady\'s state reading)',
  '依C级检验（S345 C002；S346 D4 a）。卡拉尔—苏佩于苏佩、帕蒂维尔卡与福塔莱萨河谷有“多达三十处主要人口中心”，最古者在瓦里坎加，有平台土丘与下沉广场，然无一中心统辖他者之证据（T-C1），'
  '其唯一之管理迹象即卡拉尔所报一件结绳，孤例、未释读且未刊布；查文德万塔尔为早期地平线所传宗教崇拜之神庙中心，无聚落层级与管理；普卡拉于的的喀喀湖北部盆地居“小中心与村落之层级”之首，'
  '然无中央管理之迹。依D4 b，卡拉尔将作为约前2600—前1800年之政体新增（沙迪之国家说）')
X('Andean señoríos that held no other señoríos as dependants (Chincha, the Lupaca of Chucuito, the Colla of Hatuncolla, Ichma at Pachacamac, the Chanka, the '
  'Chachapoya, the Cañari and the Caranqui; c. 1000–1500)', '未以其他领主国为附庸之安第斯诸领主国（钦查、丘奎托之卢帕卡、哈通科利亚之科利亚、帕查卡马克之伊奇玛、昌卡、查查波亚、卡尼亚里与卡兰基；约1000—1500年）',
  1000, 1500, CA, CA, 'filter', INC, X2(W, ANW, INX),
  'Tested under R1 a, F3 (S345 C009; S346 D7 a). Chincha was the kingdom of one valley, prominent in sea trade, which joined the Inca about 1480; the Lupaca held '
  'their own seven towns and the Colla, "often described as a powerful, unified state", show "a more politically fragmented landscape, covered by defensive '
  'forts" (295 pucaras in the Lupaca and Pacajes lands, Housse); Ichma held the Lurín and later the Rímac valley (c. 1100–1469) but its dependants and lords '
  'are not recorded; the Chanka were "a loose defensive alliance" and "one among many other political entities" (Bauer); the Chachapoya are known from '
  'fragmentary second-hand accounts; the Cañari were a "tribal confederation" and the Caranqui fought with the Cayambi as allies: none is shown holding other '
  'señoríos as dependants for about 25 years in a record of its own time or in an archaeology with a narrative tradition (I4). Each ended in the Inca '
  'conquest. Under D7 b Ichma would be added c. 1100–1470 on Rostworowski\'s reading',
  '依R1 a、F3检验（S345 C009；S346 D7 a）。钦查为一河谷之王国，以海上贸易著称，约1480年并入印加；卢帕卡仅据其自身七镇，科利亚“常被描述为强大统一之国家”，考古则显示“政治上更为分散、'
  '遍布防御堡垒之格局”（卢帕卡与帕卡赫斯之地有295座普卡拉，豪斯）；伊奇玛据卢林河谷，后及里马克河谷（约1100—1469年），然其附庸与领主无记载；昌卡为“松散之防御联盟”，乃“众多政治实体之一”'
  '（鲍尔）；查查波亚仅见于零碎之转述；卡尼亚里为“部落联盟”，卡兰基与卡扬比为盟：无一可见于同时代记载或附叙事传统之考古中以其他领主国为附庸约二十五年（I4）。皆终于印加征服。依D7 b，'
  '伊奇玛将依罗斯特沃罗夫斯基之说作为约1100—1470年之政体新增')
X('Muisca confederations of Sugamuxi (Iraca) and Tundama (Duitama) (c. 1450–1539)', '苏加穆西（伊拉卡）与通达马（杜伊塔马）之穆伊斯卡联合体（约1450—1539年）', 1450, 1539, CA, XA, 'i4', '',
  X2(W, MUW),
  'Tested under R1 a (S345 C009; S346 D8 a). The iraca of Sugamuxi, keeper of the Sun Temple, was elected in turn from the caciques of Firavitoba and Tobasía, and '
  'Tundama had the caciques of Cerinza, Chitagoto, Icabuco, Lupacoche, Sátiva, Soatá and Susacón as loyal dependants; both were "described as independent of '
  'Tunja in colonial documents". But each is known in its own time only from the conquest: the iraca Sugamuxi (baptised Don Alonso, died 1539; his '
  'predecessor Nompanim is a name in the chronicles) and Tundama (killed December 1539, his successor Don Juan soon after), so the 25 years of dependants '
  'cannot be dated and the start rests on no record or tradition with dates (I4). Under D8 b they would be recorded `filter`',
  '依R1 a检验（S345 C009；S346 D8 a）。苏加穆西之伊拉卡掌太阳神庙，轮流自菲拉维托巴与托巴西亚酋长中推举；通达马以塞林萨、奇塔戈托、伊卡布科、卢帕科切、萨蒂瓦、索亚塔与苏萨孔诸酋长为忠顺之附庸；'
  '二者“于殖民地文献中被描述为独立于通哈”。然二者于其时代仅见于征服时：伊拉卡苏加穆西（受洗名唐阿隆索，卒于1539年；其前任农帕宁仅为编年史中之名）与通达马（1539年12月被杀，其继任者唐胡安旋亦被杀），'
  '故附庸之二十五年无从断代，起始亦无记载或带年代之传统可据（I4）。依D8 b，录为`filter`')
X('Other señoríos, curacazgos and chiefdoms of the Andes and Colombia (the Huanca, Yauyos, Pacajes, Charcas and Qhara Qhara, the Cusco-valley lordships of '
  'Ayarmaca and Pinagua, the Tallán, the other Muisca cacicazgos; the Tairona, Zenú and Quimbaya; c. 1000–1540)',
  '安第斯与哥伦比亚之其他领主国、库拉卡领地与酋邦（万卡、尧约斯、帕卡赫斯、查尔卡斯与卡拉卡拉、库斯科河谷之阿亚尔马卡与皮纳瓜、塔扬、其他穆伊斯卡酋长领；泰罗纳、塞努与金巴亚；约1000—1540年）',
  1000, 1540, CA, CA, 'filter', INC, X2(W, ANW, INX),
  'Recorded under R1 a (S345 C008): F1 applies to the Late Intermediate Andes and the Colombian highlands, and none of these held other señoríos or cacicazgos as '
  'dependants for about 25 years beyond its own valley or moiety (F3); the Ayarmaca and Pinagua lordships were the Inca\'s rivals in the Cusco valley, '
  'conquered before c. 1438',
  '依R1 a录入（S345 C008）：F1适用于晚中期之安第斯与哥伦比亚高地，此诸领无一于其河谷或半族以外以其他领主国或酋长领为附庸约二十五年（F3）；阿亚尔马卡与皮纳瓜为印加于库斯科河谷之对手，约1438年前已被征服')
X('Maroon polities of the Spanish Pacific and Caribbean coasts (the zambo lordship of Alonso de Illescas and his sons in Esmeraldas, c. 1568–1600 and after; '
  'Benkos Biohó\'s palenque of La Matuna, 1599–1619, and the later palenques of the Montes de María to San Basilio, 1713)',
  '西班牙太平洋与加勒比沿岸之逃奴政权（埃斯梅拉达斯之阿隆索·德·伊列斯卡斯及其子之桑博领，约1568—1600年及其后；本科斯·比奥霍之拉马图纳帕伦克，1599—1619年，及蒙特斯德玛丽亚至1713年圣巴西利奥之后来诸帕伦克）',
  1568, 1713, CA, XA, 'defer', '', X2(W, MRW, MRX),
  'Tested under R3 a (S345 C015; S346 D10 a). Illescas led the Esmeraldas maroons from the late 1560s with indigenous allies, refused the Audiencia\'s offer of '
  'the governorship (1577) and the Ribadeneyra grant, and was succeeded by his son Sebastián, "recognized as leader over the Illescas Maroons by 1600"; '
  'Lane calls it "an independent chiefdom of maroons": I1, I3 and I4 (two rulers in records of their time) are met. But the asiento of 1600 with Sebastián '
  '("reduzidos al servicio del Rey"), read as a protection treaty, ends the polity only when the Audiencia first acted on it, and the sources read show '
  'Barrio de Sepúlveda\'s "indirect control" of 1600–1610 with "limited success" and the family ruling "for at least two more generations", without the '
  'act. Benkos Biohó, "king of Arcabuco", held the Montes de María under the treaties of 1605 and 1612 until his capture (1619), but enwiki calls him '
  '"semi-legendary" and the details rest on later writing; the later palenques were under captains (Domingo Padilla) and San Basilio\'s entente of 1713 '
  'placed it within the Mahates district. Deferred to the Stage 3 close, to be decided from Tardieu, El negro en la Real Audiencia de Quito (IFEA), '
  'Beatty-Medina in The Americas, Lane, Quito 1599, and Navarrete on the Cartagena palenques. Under D10 b the Esmeraldas lordship (c. 1568–1600) and '
  'Benkos\'s palenque (1599–1619) would be added now',
  '依R3 a检验（S345 C015；S346 D10 a）。伊列斯卡斯自16世纪60年代末偕原住民盟友领导埃斯梅拉达斯之逃奴，拒受检审庭授予之总督之职（1577年）与里瓦德内拉之特许，其子塞巴斯蒂安继之，'
  '“1600年前已被承认为伊列斯卡斯逃奴之领袖”；莱恩称之为“独立之逃奴酋邦”：符合I1、I3与I4（两位统治者见于同时代记载）。然1600年与塞巴斯蒂安所订之协议（“归顺国王”）作为保护条约解读，'
  '政权仅于检审庭首次依约行事时终止，所读资料显示1600—1610年巴里奥·德塞普尔韦达之“间接控制”“成效有限”，其家族“至少又统治两代”，未见该行事之举。本科斯·比奥霍号“阿尔卡武科之王”，'
  '依1605与1612年之约据蒙特斯德玛丽亚至被擒（1619年），然英文维基称其“半传说”，细节出自后世著述；后来之帕伦克由首领（多明戈·帕迪利亚）统领，1713年之协议使圣巴西利奥归入马哈特斯区。'
  '暂缓至第三阶段收尾，届时据塔迪厄《基多检审庭之黑人》（IFEA）、贝蒂-梅迪纳于The Americas之论文、莱恩《基多1599》与纳瓦雷特关于卡塔赫纳帕伦克之研究裁定。依D10 b，埃斯梅拉达斯领'
  '（约1568—1600年）与本科斯之帕伦克（1599—1619年）将即时新增')
X('Maroon peoples of Suriname under the peace treaties (the Ndyuka from 1760, the Saramaka from 1762, the Matawai from 1767–1769)',
  '和约下之苏里南逃奴诸民族（1760年起之恩丢卡、1762年起之萨拉马卡、1767—1769年起之马塔瓦伊）', 1760, 1863, XA, XA, 'defer', '', X2(W, MRW, MRX),
  'Tested under R3 a (S345 C020; S346 D11 a). Before the treaties the maroons lived in clans under their own captains (Abini of the Saramaka; the Ndyuka lo), '
  'with no paramount ruler over the clans, so no polity begins before 1760 (I1); the treaties of 10 October 1760, 19 September 1762 and 1767–1769 gave them '
  'freedom and territory, and from them "a government-approved paramount chief" (the gaanman, with the governor\'s staff) and a resident posthouder. Under '
  'R3 a a gaanman of the people\'s choosing confirmed by the governor is investiture, and the polity would last until the colony first acted on the treaty; '
  'the sources read say the Saramaka "lived almost as a state-within-a-state until the mid-20th century" and the posthouders mostly reported (de Groot), '
  'but do not date the first posthouder order obeyed or the first gaanman of the colony\'s choosing. Deferred to the Stage 3 close (end year placeholder: '
  'the abolition of slavery, 1863), to be decided from R. Price, Alabi\'s World (1990), Thoden van Velzen and van Wetering on the Ndyuka, and Pakosie. Under '
  'D11 b they would be recorded `non_polity`',
  '依R3 a检验（S345 C020；S346 D11 a）。和约前逃奴分氏族居住，各有首领（萨拉马卡之阿比尼；恩丢卡之lo），诸氏族之上无最高统治者，故1760年前无政权成立（I1）；1760年10月10日、'
  '1762年9月19日与1767—1769年之和约予之自由与领土，并自此有“政府认可之最高首领”（持总督所赐权杖之大酋长）与常驻之岗哨官。依R3 a，由民众推选、经总督确认之大酋长属授封，政权延续至殖民地首次依约行事；'
  '所读资料称萨拉马卡“几乎以国中之国生活至20世纪中叶”，岗哨官多仅报告（德赫罗特），然未载首次受遵从之岗哨官命令或首位由殖民地选定之大酋长之年。暂缓至第三阶段收尾（终止年份暂作1863年废奴），'
  '届时据普赖斯《阿拉比之世界》（1990年）、托登·范费尔岑与范韦特灵关于恩丢卡之研究及帕科西裁定。依D11 b，录为`non_polity`')
X('The Aluku (Boni maroons) under Boni (1765–1793)', '博尼治下之阿卢库（博尼逃奴）（1765—1793年）', 1765, 1793, XA, XA, 'i3', '', X2(W, MRW),
  'Tested (S345 C020; S346 D12 a). Boni led some 200 maroons of the Cottica from 1765, was refused the peace the Ndyuka had received, held Fort Buku in the '
  'Commewijne swamps until the Dutch took it (1772) and then raided from French Guiana until he was killed (19 February 1793): a war band with a fortress and '
  'guerrilla zones, not a territory with a frontier held for about a year (I3, v1.57 note). Under D12 b it would be deferred with the Suriname maroons',
  '依检验（S345 C020；S346 D12 a）。博尼自1765年领导科蒂卡约二百名逃奴，未获恩丢卡所得之和约，据守科默韦讷沼泽之布库堡至荷兰人攻取（1772年），此后自法属圭亚那出击，至被杀（1793年2月19日）：'
  '为据堡与游击区之战团，而非据有前线约一年之领土（I3，v1.57注解）。依D12 b，与苏里南逃奴一并暂缓')
X('Juan Santos Atahualpa\'s rising in the central selva (1742–1752)', '胡安·桑托斯·阿塔瓦尔帕在中部雨林之起事（1742—1752年）', 1742, 1752, XA, XA, 'i3', '', X2(W, MRW),
  'Tested (S345 C022; S346 D13 a). Juan Santos proclaimed himself Apu-Inca, raised the Asháninka, Yanesha and Nomatsiguenga, expelled the Franciscans from 23 '
  'missions of the Gran Pajonal and the Chanchamayo and beat the expeditions of 1742–1746 (the siege of Quimiri, 1743); in 1752 he held Andamarca for three '
  'days and "disappeared from the historical record". The selva central stayed closed to Spanish and Peruvian settlement for a century, but the sources show '
  'a messianic rising of allied peoples, not a government with its own administration and courts over a bounded territory (I3, v1.57 note; I1). Under D13 b '
  'it would be added for 1742–1752',
  '依检验（S345 C022；S346 D13 a）。胡安·桑托斯自称阿普印加，发动阿沙宁卡、亚内沙与诺马齐冈加人，自大帕霍纳尔与昌查马约23处传教站逐出方济各会士，并击败1742—1746年诸远征（1743年围基米里）；'
  '1752年据安达马卡三日后“自史册中消失”。中部雨林此后百年不容西班牙与秘鲁人定居，然资料所示为诸盟族之弥赛亚式起事，而非于有界之领土上自有行政与法庭之政府（I3，v1.57注解；I1）。依D13 b，'
  '将作为1742—1752年之政体新增')

# ------------------------------------------------------------------ 10. administrations (W10)
AD = []
def ADM(**k):
    AD.append(d.add_administration(start_precision=XA, end_precision=XA, certainty=CT, **k))
ADM(name_en='Spanish Peru (1532–1824)', name_zh='西属秘鲁（1532—1824年）', type='colony', start=1532, end=1824, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='PER;BOL;ECU;CHL', wikidata='Q211435', source=X2(W, COW, WSP),
    note_en='W10 (S346; S345 X1523): the Governorate of New Castile from Pizarro\'s conquest (Cajamarca 1532; governors from 26 July 1533; Lima founded 1535) and '
            'the Viceroyalty of Peru from 20 November 1542, at first over all Spanish South America; New Granada (1717/1739) and the Río de la Plata (1776) were '
            'separated from it and are treated in B3 and B6. It took the land of the Inca Empire (' + INC + ') and, from 1572, of the Neo-Inca State (' + NEO + '); '
            'Chile and Charcas are treated with their regions. Ended by the war of independence: Peru declared independent on 28 July 1821, the royalist army '
            'capitulated after Ayacucho (9 December 1824) and the Real Felipe at Callao surrendered on 22 January 1826 (WorldStatesmen). Counted with the Crown '
            'of Castile, to which the Indies were incorporated.',
    note_zh='W10（S346；S345 X1523）：自皮萨罗之征服（1532年卡哈马卡；1533年7月26日起有总督；1535年建利马）起之新卡斯蒂利亚总督辖区，及1542年11月20日起之秘鲁总督辖区，初辖西属南美全境；'
            '新格拉纳达（1717/1739年）与拉普拉塔（1776年）自其分出，于B3与B6处理。其辖印加帝国（' + INC + '）之地，1572年起并新印加国（' + NEO + '）之地；智利与查尔卡斯随其地区处理。'
            '止于独立战争：1821年7月28日秘鲁宣布独立，阿亚库乔之战（1824年12月9日）后保王军投降，卡亚俄之雷亚尔费利佩堡于1826年1月22日投降（WorldStatesmen）。计入西印度群岛所并入之卡斯蒂利亚王国。')
ADM(name_en='Portuguese Brazil (1534–1822)', name_zh='葡属巴西（1534—1822年）', type='colony', start=1534, end=1822, admin_polity_ids=POR, native_polity_id='',
    present_day_codes='BRA', wikidata='Q2088324', source=X2(W, COW),
    note_en='W10 (S346; S345 X1523): Portuguese America from the hereditary captaincies (1534), the Governorate General at Salvador (1549), the State of Brazil and '
            'the State of Maranhão, the Viceroyalty of Brazil (capital Rio de Janeiro from 1763), and the Kingdom of Brazil in the United Kingdom of Portugal, Brazil '
            'and the Algarves (1815–1822), which belongs to the Kingdom of Portugal (S345), to independence (7 September 1822). Palmares (' + PAL + ') held the '
            'Pernambuco backlands c. 1640–1694; the north-east was Dutch 1630–1654 (the next record). Cabral\'s landing (1500) and the factories before 1534 are '
            'not counted.',
    note_zh='W10（S346；S345 X1523）：葡属美洲，历世袭领地（1534年）、萨尔瓦多之总督府（1549年）、巴西国与马拉尼昂国、巴西总督辖区（1763年起都里约热内卢），及葡萄牙、巴西和阿尔加维联合王国中之'
            '巴西王国（1815—1822年，属葡萄牙王国，S345），至独立（1822年9月7日）。帕尔马里斯（' + PAL + '）约1640—1694年据伯南布哥腹地；东北部1630—1654年属荷兰（见下条）。'
            '卡布拉尔登陆（1500年）与1534年前之商站不计。')
ADM(name_en='Dutch Brazil (1630–1654)', name_zh='荷属巴西（1630—1654年）', type='colony', start=1630, end=1654, admin_polity_ids=DUT, native_polity_id='',
    present_day_codes='BRA', wikidata='Q221357', source=X2(W, COW),
    note_en='W10 (S346; S345 X1523): New Holland, the Dutch West India Company\'s colony from the capture of Olinda and Recife (February 1630), governed from '
            'Mauritsstad by John Maurice of Nassau (1637–1644) and over the coast from the São Francisco to Maranhão; its expeditions fought Palmares (' + PAL + '); '
            'the Portuguese insurrection from 1645, the battles of Guararapes (1648, 1649) and the capitulation of 26 January 1654; ceded by the Treaty of The Hague '
            '(6 August 1661).',
    note_zh='W10（S346；S345 X1523）：新荷兰，荷兰西印度公司自攻取奥林达与累西腓（1630年2月）起之殖民地，由毛里茨·范拿骚（1637—1644年）自毛里茨施塔德治理，辖自圣弗朗西斯科河至马拉尼昂之沿海；'
            '其远征军与帕尔马里斯（' + PAL + '）交战；1645年起葡萄牙人起事，瓜拉拉皮斯之战（1648、1649年），1654年1月26日投降；依《海牙条约》（1661年8月6日）割让。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21; the A7 screen, S345)
for pid_, name, rel_, q, nen, nzh in [
        (CHI, 'Chimor', 'part', 'Q581741', 'The layer 911–1187 (2.7) is this polity\'s first phase; the data starts c. 900', '图层911—1187年（2.7）为本政体第一阶段；本数据自约900年起'),
        (CHI, 'Chimu Empire', 'part', 'Q581741', 'The layer 1188–1481 (97.6); the data ends c. 1470 (date_check: end +11)', '图层1188—1481年（97.6）；本数据约1470年止（date_check：终止+11）'),
        (INC, 'Cuzco', 'part', 'Q5582862', 'The layer 1294–1439 (8.8) is the Kingdom of Cusco before Pachacuti; the data starts c. 1200 (date_check: start +94)',
         '图层1294—1439年（8.8）为帕查库蒂前之库斯科王国；本数据自约1200年起（date_check：起始+94）'),
        (INC, 'Inca Empire', 'part', 'Q28573', 'The layer 1440–1571 (2,095.0) runs on through the Neo-Inca State (P01432); this polity ends 1533 (date_check: end +38)',
         '图层1440—1571年（2,095.0）延至新印加国（P01432）；本政体1533年止（date_check：终止+38）'),
        (NEO, 'Inca Empire', 'part', 'Q28573', 'The layer\'s years 1537–1571 are this polity, with the empire\'s full extent; the data ends 1572',
         '图层1537—1571年部分为本政体，然沿用帝国全境；本数据1572年止')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = g('C', 'Limited evidence; archaeology only.', '证据有限；仅有考古证据。')
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
IRR = g('B', 'Irrigated coastal valleys and craft production.', '灌溉之沿海河谷与手工业生产。')
RT = {
  CHI: [CC(IRR, OR, g('B', 'Chan Chan, the largest adobe city of the Americas.', '昌昌，美洲最大之土坯城市。'), g('B', 'Canals and metalwork.', '水渠与金属工艺。'),
           g('C', 'Royal compounds; little known.', '王家围院；所知甚少。'), OR),
        CC(g('A', 'Irrigation across the north coast; metal crafts.', '北部沿海之灌溉；金属工艺。'), g('B', 'Conquered a 1,000 km coast.', '征服千公里海岸。'),
           g('B', 'Chan Chan and Chimú metalwork.', '昌昌与奇穆金属工艺。'), g('B', 'Intervalley canals and metallurgy.', '跨河谷水渠与冶金。'),
           g('B', 'Provincial centres over conquered valleys.', '统辖所征服河谷之地方中心。'), g('C', 'Strict hierarchy; craftsmen moved to the capital.', '等级森严；工匠迁至都城。'))],
  INC: [CC(OR, OR, LE, OR, g('C', 'A valley kingdom; tradition only.', '河谷王国；仅有传说。'), OR),
        CC(OR, g('C', 'Raids in the Cusco region.', '库斯科地区之劫掠。'), OR, OR, g('C', 'Regional chiefdom-kingdom.', '区域性酋邦王国。'), OR),
        CC(g('A', 'Storehouses, terraces and labour tax.', '仓储、梯田与劳役税。'), g('S', 'Conquered the Andes in a lifetime.', '一代之间征服安第斯。'),
           g('A', 'Cusco, Sacsayhuamán and the sun cult.', '库斯科、萨克塞瓦曼与太阳崇拜。'), g('A', 'Roads, khipus and terracing.', '道路、结绳与梯田。'),
           g('A', 'Decimal administration and mitma.', '十进制行政与移民制。'), g('B', 'Redistribution; resettlement of peoples.', '再分配；迁徙诸民族。')),
        CC(g('A', 'Storehouses and the road economy at the height.', '极盛时之仓储与道路经济。'), g('A', 'Northern wars to Ecuador.', '北至厄瓜多尔之战。'),
           g('A', 'Machu Picchu and Tumebamba.', '马丘比丘与图梅班巴。'), g('A', 'Qhapaq Ñan and khipu accounting.', '印加路网与结绳记账。'),
           g('A', 'Imperial administration at its height.', '极盛之帝国行政。'), g('B', 'Redistribution with forced resettlement.', '再分配兼强制迁徙。')),
        CC(g('B', 'Disrupted by war and epidemic.', '为战争与疫病所扰。'), g('C', 'Civil war; fell to Pizarro.', '内战；为皮萨罗所败。'), g('B', 'The imperial culture intact.', '帝国文化尚存。'),
           g('A', 'The imperial roads and stores.', '帝国道路与仓储。'), g('D', 'Succession war and conquest.', '继承战争与征服。'), g('D', 'Epidemic, war and collapse.', '疫病、战争与崩溃。'))],
  NEO: [CC(g('D', 'Raids from the montaña.', '自山林出击之劫掠。'), g('C', 'Raids and the defence of Vilcabamba.', '劫掠与据守比尔卡班巴。'), OR, OR,
           g('C', 'A court in exile.', '流亡之宫廷。'), g('D', 'War and flight.', '战争与流亡。')),
        CC(g('D', 'A small forest province.', '小林地省份。'), g('D', 'A small army in the forest.', '林中小军。'), g('C', 'Titu Cusi\'s Instrucción.', '蒂图·库西之《陈述》。'), OR,
           g('C', 'Court and regents; treaty diplomacy.', '宫廷与摄政；条约外交。'), OR)],
  WAR: [CC(g('B', 'Terraces, storage and an imperial road.', '梯田、仓储与帝国道路。'), g('B', 'Expansion over the Peruvian highlands.', '扩张至秘鲁高地。'),
           g('B', 'Wari ceramics and textiles across Peru.', '瓦里陶器与织物遍及秘鲁。'), g('B', 'Planned centres and early khipus.', '规划之中心与早期结绳。'), LE, LE)],
  TIW: [CC(g('B', 'Raised fields and llama caravans.', '台田与骆马商队。'), g('C', 'No defensive works; soft power.', '无防御工事；软实力。'),
           g('A', 'Monumental stone city and its iconography.', '巨石之城及其图像。'), g('B', 'Raised fields and stone masonry.', '台田与石作。'), LE, LE)],
  MOC: [CC(g('B', 'Irrigated valleys and fine crafts.', '灌溉河谷与精美工艺。'), g('B', 'Conquest of the southern valleys.', '征服南部诸河谷。'),
           g('A', 'Moche ceramics and murals.', '莫切陶器与壁画。'), g('B', 'Adobe pyramids, canals and metalwork.', '土坯金字塔、水渠与金属工艺。'), LE, LE)],
  SIC: [CC(g('B', 'Metal industry and long-distance trade.', '金属工业与远程贸易。'), LE, g('B', 'Sicán gold and the deity icon.', '西坎黄金与神像。'),
           g('B', 'Arsenical-copper smelting on a large scale.', '大规模砷铜冶炼。'), LE, LE),
        CC(g('C', 'Valley agriculture and trade.', '河谷农业与贸易。'), LE, LE, g('B', 'Metallurgy and pyramid building.', '冶金与金字塔营建。'), LE, LE)],
  BAC: [CC(g('C', 'Salt, emeralds and markets.', '盐、祖母绿与集市。'), g('C', 'Wars with the Panche and Hunza.', '与潘切人及洪萨之战。'), g('C', 'Goldwork and the lake offerings.', '金器与湖祭。'),
           OR, g('C', 'Confederation of cacicazgos.', '酋长领之联合体。'), OR),
        CC(g('C', 'Salt, emeralds and markets.', '盐、祖母绿与集市。'), g('D', 'Fell to 200 Spaniards.', '败于二百西班牙人。'), g('C', 'Goldwork and the lake offerings.', '金器与湖祭。'),
           OR, g('C', 'Confederation of cacicazgos.', '酋长领之联合体。'), OR)],
  HUN: [CC(g('C', 'Emerald and gold trade.', '祖母绿与黄金贸易。'), g('C', 'Wars with Bacatá.', '与巴卡塔之战。'), g('C', 'Goldwork and the sun cult.', '金器与太阳崇拜。'), OR,
           g('C', 'Confederation of cacicazgos.', '酋长领之联合体。'), OR)],
  PAL: [CC(g('D', 'Farming in a forest refuge.', '林中避难地之农业。'), g('B', 'Repulsed Dutch and Portuguese expeditions.', '击退荷兰与葡萄牙之远征。'), OR,
           g('C', 'Smithies and fortified towns.', '铁匠铺与设防城镇。'), g('C', 'King, council and judges.', '国王、议会与法官。'), g('C', 'Free refuge for runaways.', '逃奴之自由避难地。')),
        CC(g('D', 'Farming under siege.', '围困下之农业。'), g('B', 'Fourteen years of war.', '十四年之战。'), OR, g('C', 'Palisaded towns.', '栅栏城镇。'),
           g('C', 'War kingship under Zumbi.', '宗比之战时王权。'), g('C', 'Free refuge for runaways.', '逃奴之自由避难地。'))],
  BER: [CC(g('D', 'Captured plantations, little worked.', '所夺种植园，少有耕作。'), g('C', 'Held the colony for a year.', '据殖民地一年。'), OR, OR,
           g('D', 'Rival captains; the governor killed.', '首领相争；总督身亡。'), g('C', 'Freedom from slavery.', '摆脱奴役。'))]}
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
    if pid_ in NEWP:
        d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
assert NEWP == ['P02410', 'P02411', 'P02412', 'P02413', 'P02414', 'P02415', 'P02416', 'P02417'], NEWP
assert XS == ['X1530', 'X1531', 'X1532', 'X1533', 'X1534', 'X1535', 'X1536', 'X1537'], XS
assert AD == ['A0807', 'A0808', 'A0809'], AD

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
