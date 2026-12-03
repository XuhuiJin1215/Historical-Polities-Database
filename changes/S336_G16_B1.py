"""S336 — S3-G16-B1: the plateau and the Mutapa world. The Kingdom of Mapungubwe (P00568), the Kingdom of Great Zimbabwe (P00593), the
Kingdom of Butua (P00705), the Mutapa Empire (P00711) and the Rozvi Empire (P00844) re-phased and their ruler lists checked; the planned add
of S335 (C006, the Kingdom of Barue); the tests of C007 (Manyika, Teve, Danda) and C042 (X1458, the Zambezi prazo states, carried from G15)
under R3 a; the Shona dynasties of the plateau after the Rozvi (C016) and the Chidima remnant of Mutapa recorded under R1 a. Standards v1.63
(R1: the southern African chiefdoms, F1 applies, F3 alone; R3: an act of Portuguese vassalage is tribute, the S297 reading decides, a lease
or captain-major's title is nominal for a house that ruled by its own succession and made war on Portugal for about 25 years).
Every ruler row checked against the English Wikipedia (the polity articles named in the sources below; "List of rulers of Mutapa" read and
set aside where it departs from the main article) and an independent list: WorldStatesmen "Zimbabwe Traditional States" and "Mozambique
Traditional States" (read 2026-11-30); Barue against van Dokkum's list as given in enwiki, with van Dokkum (Brill 2020) and Isaacman.
PROPOSED 2026-11-30 (S336). Report notes/sessions/2026-11-30-S336-G16-B1.md. Templates: changes/S328_G15_B6.py, changes/S334_G15_B11.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Mapungubwe and Great Zimbabwe (tier C): 'a' kept c. 1220–c. 1300 and c. 1250–c. 1450, one phase each (T-C5), the founders' names of
     later Venda and Shona tradition removed from `founder` | 'b' the legacy three and two phases and founders kept (+3 phases).
  D2 The start of Mutapa: 'a' c. 1430 kept as the traditional start (a narrative tradition of Mutota and Matope that Mudenge, Beach and
     Pikirayi treat as faithful to the state's formation; certainty disputed) | 'b' c. 1480 at Mukombero, the first king in a record of his
     time (Alcacova, 1506) (-2 rows).
  D3 Mutapa under R3 a: 'a' three spans — c. 1430–1629 (the Portuguese defeated Kapararidze and installed Mavhura, whose treaty seated the
     Captain of Masapa at his court with a voice "in matters of war and peace"; a Portuguese garrison held his zimbabwe), 1663–1694
     (Mukombwe's revival; the Portuguese and the Tete settlers made Nyamhande king in 1694) and c. 1720–c. 1760 (after the Rozvi
     installed Samutumbu in 1712 with a Rozvi official at his court) — with dependency gaps between | 'b' one span with the vassalages
     as phases (+2 phases, +5 rows).
  D4 The end of Mutapa (R1 a): 'a' c. 1760, Mupunzagutu's murder and the civil war in which Dande broke away; the Chidima remnant
     (c. 1760–1902), whose mambos ruled "a chief of no great power" over practically independent sub-chiefs, recorded `filter`;
     Nominal end: 1902 | 'b' 1884 as now (+1 phase, +10 rows kept).
  D5 The end of the Rozvi: 'a' 1857, when Tohwechipi, recognised as Changamire and tributary to the Ndebele while making his own
     wars, was defeated and fled to the Mavangwe Hills (WorldStatesmen; Beach: Chirisamhuru's death did not destroy the state);
     Nominal end: 1866 | 'b' c. 1838, the Ndebele conquest of the royal houses (-1 row) | 'c' 1866 as now.
  D6 The Kingdom of Barue (C006, add): 'a' 1608–1881 and 1892–1902 (independence from Mutapa; Gouveia's occupation as Portugal's
     captain-major 1881–1892 a gap, R3 a); Nominal start: c. 1480 | 'b' c. 1500–1902 in one span (+1 phase).
  D7 Teve (C007 test): 'a' passes and is added for c. 1500–c. 1610 (independent of Mutapa, holding Danda through a royal brother;
     Nyamunda and Chipute in Portuguese records; ends when Portugal set up its own candidate, R3 a); the reduced Uteve of the 1690s–1830s
     recorded `filter` (R1 a) | 'b' recorded `i4`.
  D8 The other tests: 'a' Manyika recorded `filter` (R1 a: no chiefdoms held as dependants in its years of independence; earlier a vassal of
     Mutapa and of the Rozvi), Danda `i4`, the Shona dynasties after the Rozvi `filter` | 'b' Manyika added c. 1750–1890 (+1 polity).
  D9 The prazo states (X1458, R3 a): 'a' the da Cruz state of Massangano passes and is added (1849–1888: own succession and chikunda
     armies, at war with Portugal 1853–1855 and 1867–1888); X1458 re-read as `i1` for the Pereira of Makanga, the Vas dos Anjos of
     Massingire and the lesser houses | 'b' all `i1`.
Run from the repo root:  python changes/S336_G16_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S336')
DATE = '2026-11-30'
W = 'enwiki'
MAP, GZM, BUT, MUT, ROZ = 'P00568', 'P00593', 'P00705', 'P00711', 'P00844'
POR, GAZ, NDE, MAS_NG = 'P00528', 'P00968', 'P00993', 'P02364'
TAG = ('S3-G16-B1 (S336): ', 'S3-G16-B1（S336）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR, UN = 'circa', 'floruit', 'exact', 'century', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    MTW=('enwiki_mutapa_g16b1', 'English Wikipedia, "Mutapa Empire", "History of the Mutapa Empire" and "List of rulers of Mutapa" (the last a copy '
         'of Stewart 1989, neutrality disputed; read through the API in the built-in browser, S336)', 'https://en.wikipedia.org/wiki/Mutapa_Empire',
         'Mutota and Matope in tradition (Mudenge, Beach and Pikirayi treat the tradition as faithful to state formation in the 14th–15th '
         'centuries; Beach thought Mutota may be symbolic); Changamire I, a Torwa governor, killed Mukombero c. 1490 and was killed by Chikuyo c. '
         '1494 (Alcacova, 1506); Chivere c. 1550, Negomo c. 1560, Silveira killed 1561, Barreto\'s expedition 1571–1573; Gatsi Rusere from the late '
         '1580s, Matuzianhe\'s revolt to c. 1610, Barue and Manyika broke free; Kapararidze 1623/4; in 1629 the Portuguese defeated him and the '
         'strongest Portuguese faction supported Mavhura, who signed terms of vassalage (the Captain of Masapa at his zimbabwe, consulted on '
         'matters of war and peace); the Portuguese garrisoned his zimbabwe; Siti assassinated 1663; Mukombwe (1663–c. 1692) rebuilt the state, '
         'Barue and Manyika accepted his suzerainty, he refused Portuguese suzerainty in 1678; Nyakunembire c. 1692; the Portuguese and the Tete '
         'settlers made Mhande king (1694); Chirimbe c. 1698–1711; in 1712 the Changamire placed Samutumbu on the throne with a Rozvi official at '
         'his court and conditions of vassalage; João V Nyamhandu from c. 1723 (capital in the Zambezi valley); Debwe II, Debwe Mupunzagutu '
         'assassinated c. 1760, after which the state disintegrated, Dande broke away and the remnant in Chidima was contested by the Boroma '
         'and Nyamhandu houses; Kataruza "a chief of no great power" (Livingstone) whose minor chiefs were practically independent; the '
         'Portuguese attacked in 1884 and annexed Chidima in 1885; Chioko killed 1902.'),
    RZW=('enwiki_rozvi_g16b1', 'English Wikipedia, "Rozvi Empire", "Nyamazana" (built-in browser, S336)', 'https://en.wikipedia.org/wiki/Rozvi_Empire',
         'Changamire Dombo defeated the Portuguese and Mutapa in Maungwe (c. 1683), conquered Butua (c. 1683), destroyed Dambarare and the feiras '
         '(1693), conquered Manyika (1695) and died c. 1696; succession dispute; Nechasike and Nechagadsike (to 1767?); civil war 1768; '
         'Rupandamananga in the drought of 1795–1800 and civil wars to 1808; Gumboremvura by 1802; Chirisamhuru killed by Nyamazana\'s Ngoni '
         'c. 1835, the state "intact but headless"; the Ndebele subdued the royal houses from 1839; Tohwechipi returned as a tributary in the 1840s, '
         'recognised as Changamire, raided the Ndebele, was defeated by 1857 and fled to the Mavangwe Hills, surrendering after a siege in 1866.'),
    BTW=('enwiki_butua_g16b1', 'English Wikipedia, "Kingdom of Butua" (built-in browser, S336)', 'https://en.wikipedia.org/wiki/Kingdom_of_Butua',
         'Torwa kingdom at Khami (c. 1425 – c. 1683); first record Ahmad ibn Majid 1502 ("Munhu Butua"); supported Changamire I in Mutapa (1490s) '
         'and warred on Mutapa until at least 1512; in the 1640s the mambo\'s brother, backed by the Mwenye, drove him into exile and a Portuguese '
         'prazo-holder restored him (1644); about 14 provinces; conquered by Changamire Dombo c. 1683.'),
    MPW=('enwiki_mapungubwe_g16b1', 'English Wikipedia, "Kingdom of Mapungubwe" (built-in browser, S336)', 'https://en.wikipedia.org/wiki/Kingdom_of_Mapungubwe',
         'K2 (Bambandyanalo) c. 1000–1220; the elite moved onto Mapungubwe Hill c. 1220; capital of about 5,000 by 1250; the state likely covered '
         '30,000 km²; trade routes shifted north c. 1300 and the population dispersed.'),
    GZW=('enwiki_great_zimbabwe_g16b1', 'English Wikipedia, "Kingdom of Great Zimbabwe" and "Great Zimbabwe" (built-in browser, S336)',
         'https://en.wikipedia.org/wiki/Kingdom_of_Great_Zimbabwe',
         'Great Zimbabwe an important trade centre by 1250, dominant after c. 1300; the Great Enclosure built in the 13th–14th centuries; a capital of '
         'about 10,000; over 150 smaller zimbabwes and about 50,000 km²; decline from the 15th century as the Zambezi route bypassed it; oral '
         'traditions of its people did not survive (Beach).'),
    BRW=('enwiki_barue_g16b1', 'English Wikipedia, "Barue kingdom" (with van Dokkum\'s regnal list) and "Portuguese conquest of Barue" (built-in browser, S336)',
         'https://en.wikipedia.org/wiki/Barue_kingdom',
         'First written record 1512; in 1608 Barue ceased paying tribute to Gatsi Rusere and repulsed his army; a prazo-holder conquered it c. 1659 '
         'and withdrew; Makombe Gunguru (c. 1757/8, 1767–1770) against the Portuguese-backed Mutukunya; war with the Portuguese 1767–1768; Gange to '
         '1794/5, Sazua; six succession conflicts 1811–1845, vacancy 1826–1830; Maseko invasion 1838 and Gaza tribute in the 1840s–1850s; '
         'Chipapata c. 1853–1880/1; after his death Manuel António de Sousa (captain-major from 1863) occupied the state and appointed its provincial '
         'chiefs, subduing it by 1883; Kanga, Samacande, Chipitura, Cassiche and Cavunda contested the kingship 1892–1902; Coutinho\'s campaign '
         'annexed Barue in 1902 ("the Tonga vassals of Barue"); van Dokkum\'s list Gunguru c. 1757/8 … Cavunda 1900–1902.'),
    VDK=('vandokkum_barue_2020', 'A. van Dokkum, The History of the Kingdom of Barue (Brill, Leiden 2020), contents ("Barue as an Independent State"; '
         '"Activities and Defeat of Chipapata/Kabudu Kagoro"; "Barue\'s Independence, 1890/1892–1902") (Leiden repository extract); A. Isaacman, '
         'Mozambique: The Africanization of a European Institution (1972), as cited (search extracts, 2026-11-30)',
         'https://scholarlypublications.universiteitleiden.nl/access/item%3A3563864/download',
         'Barue an independent state from the early 17th century; Chipapata\'s defeat; Barue\'s independence 1890/1892–1902 after de Sousa; the 1917 '
         'revolt; Isaacman: Barue\'s historical resistance to Portuguese interference.'),
    TVW=('enwiki_teve_manyika_g16b1', 'English Wikipedia, "Teve kingdom" and "Manyika kingdom" (built-in browser, S336)', 'https://en.wikipedia.org/wiki/Teve_kingdom',
         'Teve: the Sachiteve became independent of Mutapa in the early 16th century with Changamire II\'s help and set his younger brother over '
         'Madanda as the first Sedanda; Nyamunda\'s wars for the Sofala–Manyika route from c. 1515, the Mutapa–Teve wars into the 1540s; in the '
         'early 17th century the Portuguese supported a candidate who supplanted the rightful ruler and paid them tribute; in the 1640s a settler '
         'kept the Sachiteve in power and took northern Uteve as his prazo; a coup repelled in the 1690s left Uteve sovereign "in a reduced form"; '
         'Nxaba installed a puppet in the 1830s. Manyika: founded c. 1500 as a Mutapa vassal under a Barue prince; independent in the early 17th '
         'century; conquered by Dombo in the 1690s, who installed the first Mutasa; de facto independent again in the mid-18th century; Gaza '
         'tribute in the 1840s–1850s; partitioned in 1890.'),
    WSZ=('worldstatesmen_zimbabwe_native', 'WorldStatesmen, "Zimbabwe Traditional States" (Zimbabwe_native.html), read 2026-11-30 (S336)',
         'https://www.worldstatesmen.org/Zimbabwe_native.html',
         'Changamire: c. 1480 the Changamire usurps the Karanga state and sets up a separate polity; c. 1680 absorbs the Torwa state; 1857 the last '
         'effective ruler flees (captured 1866); mambos Zharare c. 1695–c. 1700, Negamo c. 1700–1710, Chirisamuru 1712?–1788, Dhafa 1790?–1824, '
         'Gumboremvura c. 1802, Baswi c. 1825, Chirisamhuru II 1828–1836, vacant 1836–1838, Tohwechipi 1838–1857. Other Shona states: Bocha, Buhera, '
         'Govera (c. 1788), Maungwe (c. 1635), Mbire (c. 1740), Mhari (c. 1820), Nhowe (c. 1710), Shavasha (c. 1744), with mambos dated from the '
         '18th–19th centuries; 234 chiefdoms in 1951.'),
    WMN=('worldstatesmen_mozambique_native', '', '', ''),
    BCH=('beach_shona_independent', 'D. N. Beach, "The Mutapa Dynasty: A Comparison of Documentary and Traditional Evidence" (History in Africa 3, 1976) '
         'and "Ndebele Raiders and Shona Power" (JAH 15, 1974), Cambridge Core extracts and a summary (shonahistory.github.io); S. I. Mudenge, A '
         'Political History of Munhumutapa c. 1400–1902 (1988), as quoted by the Zimbabwe Field Guide (search extracts, 2026-11-30)',
         'https://www.cambridge.org/core/journals/history-in-africa/article/mutapa-dynasty-a-comparison-of-documentary-and-traditional-evidence/C065666BD00E8A6A89A7FDD27FBA8500',
         'Beach: the state dated back to at least the 15th century and branches of the dynasty still held fragments of it; "even the death of '
         'Changamire Chirisamhuru at the hands of Nyamazana\'s group did not destroy the Changamire state"; the main body of the Ndebele arrived in '
         '1838–9 and exploited the splits between the Rozvi houses. Mudenge: Chikova, Barwe, Manyika, Quiteve, Sedanda and Biri were at various '
         'times vassals of the Mutapa state; he does not accept wholeheartedly that the 18th-century Mutapa were "puny puppets of the Portuguese".'),
    NWT=('newitt_muzungos_zambezi', 'M. D. D. Newitt, "The Portuguese Muzungos and the Zambesi Wars" (SOAS seminar paper, sas-space.sas.ac.uk; OCR text read '
         'through the web fetch tool, 2026-11-30)', 'https://sas-space.sas.ac.uk/3674/1/M_Newitt_-_The_portuguese_muzungos_and_the_Zambesi_wars.pdf',
         'In 1840 Pedro Caetano Pereira (Choutama) headed the Makanga family; he died in 1849; his son Chissaka was defeated in 1853 by the da Cruz '
         'outside Massangano; state-building on the Zambezi with the leasing (1849) to Joaquim da Cruz; Paul Mariano Vas dos Anjos built up '
         'Massingire "independent of Portuguese jurisdiction"; the second phase of the fighting with the da Cruz lasted from 1867 to 1875; Andrada '
         'took Massangano without a fight late in 1887; "not until November 1888 was the governor-general, Castilho, able to take and burn the da '
         'Cruz stronghold"; the pandes could dethrone the head; chicunda armies; the Pereiras joined the 1888 resistance and later leased northern '
         'Zambezia; Chinsinga, the last Pereira chief, crushed in 1902.'),
    ZMB=('zambezi_independent', '', '', ''),
    PZW=('enwiki_prazo_g16b1', 'English Wikipedia, "Prazo", "Chikunda" (Afro-Goan statelets), "Kanyemba" (built-in browser, S336)', 'https://en.wikipedia.org/wiki/Chikunda',
         'By the 1840s five families (da Cruz, Caetano Pereira, Vas dos Anjos, Ferrão, Alves da Silva), joined by the de Sousa in the 1860s, '
         '"formed what were in effect small independent states, giving at best token allegiance to the Portuguese crown", holding African '
         'chieftaincies and Portuguese offices or ranks, with thousands of chikunda and aringas (Massangano 1,300 m long); one prazo became "the '
         'anti-Portuguese Macanga Kingdom" under Choutama and Chissaka; Kanyemba (José do Rosário Andrade) and Matakenya raided west of Zumbo.'),
    BHL=('bhila_manyika_thesis', 'H. H. K. Bhila, Manyika-Portuguese relations (PhD thesis, SOAS; published as Trade and Politics in a Shona Kingdom, 1982), '
         'contents and abstract (SOAS repository, search extract, 2026-11-30)', 'https://soas-repository.worktribe.com/OutputFile/389927',
         'The Portuguese established themselves within Manyika in the 17th century; in the 18th "the Manyika successfully defied both Changamire, who '
         'claimed suzerainty over the kingdom of Manyika, and the Portuguese"; chapters on the reigns of Inhamutota (1813–1818) and Inharugue\'s '
         'second reign (1818–1822) and on Manyika–Portuguese relations 1853–1863.'))
for k, (sid, cit, url, note) in S.items():
    if cit:
        d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (3 Wikidata requests)
d.add_term('titles', source=BRW, id='title.makombe', en='Makombe', zh='马孔贝', note_en='The king of Barue (kept untranslated, A.4)', note_zh='巴鲁埃国王之称（不译，A.4）', gender='m')
d.add_term('titles', source=TVW, id='title.sachiteve', en='Sachiteve', zh='萨奇特韦', note_en='The king of Teve (Uteve; Portuguese Quiteve)', note_zh='特韦（乌特韦；葡语基特韦）国王之称', gender='m')
d.add_term('titles', source=PZW, id='title.prazo_senhor', en='Prazo lord', zh='普拉佐领主', note_en='The head of an Afro-Portuguese house on the Zambezi prazos (senhor), with African titles and Portuguese offices',
           note_zh='赞比西普拉佐上非葡家族之首领（领主），兼有非洲称号与葡萄牙官职', gender='m')
d.add_term('languages', source=BRW, id='lang.sena', en='Sena', zh='塞纳语', parent='lang.bantu', note_en='The Bantu language of the lower Zambezi, including the Barwe (Tonga) speech of Barue',
           note_zh='赞比西河下游之班图语言，含巴鲁埃之巴尔韦（通加）语', level='language', iso639_3='seh')
d.request_wikidata('languages', 'lang.sena', 'Sena language')
d.add_term('places', source=BRW, id='place.mbombona', en='Mbombona', zh='姆邦博纳', note_en='The 19th-century capital of Barue near Mount Demera (no article; point of the district requested)',
           note_zh='19世纪巴鲁埃之都，近德梅拉山（无条目；请求所在县之坐标）', modern_en='Báruè District', modern_zh='巴鲁埃县', country='MOZ')
d.request_wikidata('places', 'place.mbombona', '~Báruè District')
d.add_term('places', source=ZMB, id='place.massangano_zambezi', en='Massangano (Zambezi)', zh='马桑加诺（赞比西）', note_en='The aringa of the da Cruz at the junction of the Luenha and the Zambezi, a few miles below Tete (not the Angolan Massangano; point of Tete requested)',
           note_zh='达克鲁斯家族之寨堡，位于卢恩哈河与赞比西河汇流处，太特下游数英里（非安哥拉之马桑加诺；请求太特之坐标）', modern_en='Tete Province', modern_zh='太特省', country='MOZ')
d.request_wikidata('places', 'place.massangano_zambezi', '~Tete, Mozambique')
d.set_term('places', 'place.mapungubwe_hill', source=MPW, reason='the hill lies on the South African side of the Limpopo (Mapungubwe National Park)', country='ZAF',
           modern_en='Mapungubwe National Park', modern_zh='马蓬古布韦国家公园')

SRC = {MAP: X2(W, MPW), GZM: X2(W, GZW), BUT: X2(W, BTW, WSZ), MUT: X2(W, MTW, BCH, WMN, WSZ), ROZ: X2(W, RZW, WSZ, BCH)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n + 1 > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [MAP, GZM, BUT, MUT, ROZ]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing (§1a)
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh, drop=True):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=drop)

# --- Mapungubwe and Great Zimbabwe (tier C; D1 a)
d.set_polity(MAP, source=SRC[MAP], enwiki='Kingdom of Mapungubwe', wikidata='Q98085401', founder_en='', founder_zh='')
SP(MAP, 1, 1220, 1300, CA, CA, DP,
   'The state centred on Mapungubwe Hill at the Shashe–Limpopo confluence, whose elite moved from K2 (Bambandyanalo) onto the hill during the '
   'drought of c. 1220 and whose people settled below it; it exported ivory and gold to the Swahili coast and dispersed when the trade routes '
   'shifted north c. 1300 (D1 a; the older dating of c. 1075–1220 counts the K2 phase, a chiefdom). Evidence tier C (I4 v1.24): no readable '
   'contemporary record; hierarchy: the hilltop capital of about 5,000 people, secondary centres such as K2 and Leokwe, and villages of the '
   'Shashe–Limpopo basin; monuments: the stone-walled elite summit and its terraces; administration: tribute stored at the capital, the elite '
   'gold burials and the state of about 30,000 km² (enwiki). The founders named in later Venda traditions are not entered (T-C5).',
   '以沙谢河与林波波河汇流处之马蓬古布韦山为中心之国家：约1220年旱灾时其精英自K2（班班迪亚纳洛）迁至山顶，民众居于山下；向斯瓦希里海岸输出象牙与黄金，约1300年商路北移后离散（D1 a；'
   '约1075—1220年之旧说计入酋邦性质之K2阶段）。证据等级C（I4 v1.24）：无可释读的同时代记载；聚落层级：约五千人之山顶都城、K2与莱奥夸等次级中心及沙谢—林波波盆地之村落；纪念性建筑：'
   '石墙环绕之精英山顶及其台地；中央管理：都城所储贡赋、精英黄金墓葬与约三万平方公里之国土（英文维基）。后世文达传说所称之开创者未录（T-C5）。')
d.set_polity(GZM, source=SRC[GZM], enwiki='Kingdom of Great Zimbabwe', wikidata='Q596092', founder_en='', founder_zh='')
SP(GZM, 1, 1250, 1450, CA, CA, DP,
   'The Shona kingdom centred on Great Zimbabwe, an important trade centre by 1250 and the dominant one of the interior after Mapungubwe\'s '
   'decline c. 1300, exporting gold through Sofala and the Swahili coast (D1 a). From the early 15th century the Zambezi route bypassed it and '
   'power passed to Mutapa and Butua; the site stayed inhabited into the 16th–17th centuries. Evidence tier C (I4 v1.24): no readable '
   'contemporary record; hierarchy: the capital of about 10,000 people, over 150 smaller zimbabwes as provincial seats and the villages of the '
   'plateau; monuments: the Hill Complex, the Valley Complex and the Great Enclosure with walls 11 m high (13th–14th centuries); administration: '
   'tribute from the outlying rulers, stone enclosures guarding the gold areas and a state of about 50,000 km² (enwiki). No tradition of its own '
   'people survived (Beach), so no rulers are entered (T-C5).',
   '以大津巴布韦为中心之绍纳王国，1250年已为重要商贸中心，约1300年马蓬古布韦衰落后为内陆之首，经索法拉与斯瓦希里海岸输出黄金（D1 a）。15世纪初赞比西商路绕过之，权力移于穆塔帕与'
   '布图阿；遗址至16—17世纪仍有人居。证据等级C（I4 v1.24）：无可释读的同时代记载；聚落层级：约一万人之都城、逾150座作为地方治所之小津巴布韦与高原村落；纪念性建筑：山丘建筑群、'
   '河谷建筑群与墙高11米之大围场（13—14世纪）；中央管理：外围统治者之贡赋、守护产金区之石围与约五万平方公里之国土（英文维基）。其民之传说未存（比奇），故不录统治者（T-C5）。')

# --- Butua
d.set_polity(BUT, source=SRC[BUT], enwiki='Kingdom of Butua', wikidata='Q986881')
SP(BUT, 1, 1425, 1683, CA, CA, DP,
   'The Kalanga kingdom of the Torwa mambos at Khami near the south-western goldfields, which rose as the Zambezi route bypassed Great Zimbabwe '
   'and held about fourteen provinces under royal chiefs; it backed Changamire I in Mutapa (1490s) and fought Mutapa until at least 1512. In the '
   '1640s the mambo\'s brother, allied with the Muslim Mwenye, drove him into exile, and a Portuguese prazo-holder restored him (1644), leaving '
   'soldiers who withdrew after their leader\'s death: a restoration, not a lasting garrison, so the kingdom goes on. Ends when Changamire Dombo '
   'conquered it (c. 1683; succeeded by the Rozvi Empire). Traditional (nominal) start: c. 1425 (Madabhale, the first Torwa mambo of Kalanga '
   'tradition, whose praise name Chibundule stands for the whole dynasty in the traditions of 1922; the stored start). Nominal end: none (the '
   'last Torwa mambo fled and disappeared; Tumbare served Dombo as a councillor). No mambo is named in a record of his time, so no rulers are '
   'entered. Evidence tier A (I4 v1.24): first contemporary record 1502 (Ahmad ibn Majid names "Munhu Butua", the king of Butua).',
   '托尔瓦家族马姆博于西南产金区附近卡米之卡兰加王国，随赞比西商路绕过大津巴布韦而兴，设约十四省由王族酋长治理；15世纪90年代支持穆塔帕之昌加米雷一世，与穆塔帕交战至少至1512年。17世纪'
   '40年代马姆博之弟联合穆斯林姆韦涅将其逐出，葡萄牙普拉佐持有者使之复位（1644年），所留士兵于其首领死后撤离：属复位而非长期驻军，故王国延续。昌加米雷·东博征服之（约1683年；由罗兹维'
   '帝国继承）而止。传统（名义）起始：约1425年（卡兰加传说中托尔瓦首位马姆博马达巴莱，其颂名奇本杜莱在1922年所录传说中代表整个王朝；即所存起始）。名义终止：无（末代托尔瓦马姆博出逃'
   '而不知所终；图姆巴雷为东博之谋臣）。无马姆博见于同时代记载，故不录统治者。证据等级A（I4 v1.24）：最早同时代记载为1502年（艾哈迈德·伊本·马吉德称“穆胡·布图阿”，即布图阿之王）。')

# --- Mutapa (D2 a, D3 a, D4 a): span 1 c. 1430–1629, span 2 1663–1694, span 3 c. 1720–c. 1760
d.set_polity(MUT, source=SRC[MUT], enwiki='Mutapa Empire', wikidata='Q854468')
SP(MUT, 1, 1430, 1629, CA, YR, DP,
   'The Shona state of the mwenemutapas on the northern Zimbabwean plateau and the Zambezi, founded in Dande by Karanga migrants from Great '
   'Zimbabwe; Matope conquered the Tavara and Tonga to the Ruenya and set vassal kings over Barue, Teve and Manyika. Start c. 1430 (D2 a): the '
   'traditional start, a narrative tradition of Mutota and Matope that Mudenge, Beach and Pikirayi treat as faithful to the state\'s formation, '
   'though Beach thought Mutota may be symbolic and Mudenge that the early reigns are telescoped. Traditional (nominal) start: c. 1430 (Nyatsimba '
   'Mutota, the founder of tradition; the stored start). Changamire I, a Torwa governor, killed Mukombero c. 1490 and ruled until Chikuyo killed '
   'him c. 1494 (a change of house, Ph2 b). The Portuguese, at Sofala from 1506, replaced the Swahili traders; Negomo had Silveira killed (1561) '
   'and outlasted Barreto\'s expedition (1571–1573); Gatsi Rusere lost his capital to Matuzianhe\'s revolt and regained it with Portuguese '
   'musketeers (c. 1610), while Barue and Manyika broke away. Ends under R3 a in 1629, when the Portuguese army defeated Kapararidze at Masapa and '
   'the strongest Portuguese faction made Mavhura king (Portugal installed the ruler); his treaty seated the Captain of Masapa at his zimbabwe '
   'with a voice "in matters of war and peace", and a Portuguese garrison later held it. Evidence tier A (I4 v1.24): first contemporary record '
   '1506 (Diogo de Alcacova\'s account of Mukombero, Changamire and Chikuyo; António Fernandes reached the court in 1511–1512).',
   '姆韦内穆塔帕之绍纳国家，据津巴布韦高原北部与赞比西河，由自大津巴布韦迁来之卡兰加人建于丹德；马托佩征服塔瓦拉与通加人直至鲁恩亚河，并于巴鲁埃、特韦与马尼卡立附庸之王。起始约1430年'
   '（D2 a）：传统起始，即穆托塔与马托佩之叙事传说，穆登格、比奇与皮基拉伊视之为忠实反映建国过程，然比奇以穆托塔或为象征性人物，穆登格以早期诸王有所压缩。传统（名义）起始：约1430年'
   '（传说之开创者尼亚钦巴·穆托塔；即所存起始）。托尔瓦家族之总督昌加米雷一世约1490年杀穆孔贝罗而自立，约1494年为奇库约所杀（王室更替，Ph2 b）。1506年起据索法拉之葡萄牙人取代'
   '斯瓦希里商人；内戈莫杀西尔韦拉（1561年）并挺过巴雷托之远征（1571—1573年）；加齐·鲁塞雷于马图济安赫之乱中失其都城，借葡萄牙火枪手复得之（约1610年），巴鲁埃与马尼卡则脱离。依R3 a'
   '止于1629年：葡萄牙军于马萨帕败卡帕拉里泽，葡人最强之一派立马武拉为王（葡萄牙所立）；其条约使马萨帕长官驻其王宫并参与“战和之事”，后又有葡萄牙驻军守之。证据等级A（I4 v1.24）：'
   '最早同时代记载为1506年（迪奥戈·德·阿尔卡索瓦关于穆孔贝罗、昌加米雷与奇库约之记述；安东尼奥·费尔南德斯1511—1512年抵其宫廷）。')
PH = {}
d.add_span(MUT, start=1663, end=1694, start_precision=YR, end_precision=YR, certainty=DP, source=SRC[MUT],
           note_en='After a dependency gap (1629–1663: Mavhura and Siti reigned as Portuguese vassals, with the Captain of Masapa at court and a '
                   'Portuguese garrison at the zimbabwe; prazo-holders raided their subjects and Siti\'s chiefs killed him in 1663 when the garrison '
                   'could not be sent), Kamharapasu Mukombwe, a son of Mavhura, took the throne (1663) and rebuilt the state: Barue and Manyika '
                   'accepted his suzerainty, he put down the Tonga revolts, fought the Portuguese in the 1670s and refused their suzerainty (1678), '
                   'and the crown ordered the settlers on the plateau to surrender their lands to him. Changamire Dombo, keeper of his herds, rose '
                   'against him and defeated his army (c. 1683). Ends under R3 a in 1694, when the Portuguese and the Tete settlers, with Mhande, '
                   'drove out Nyakunembire and made Mhande king (Portugal installed the ruler).',
           note_zh='经依附中断（1629—1663年：马武拉与西蒂为葡萄牙附庸在位，马萨帕长官驻宫廷，葡萄牙驻军守王宫；普拉佐持有者袭掠其民，1663年驻军未能派出时西蒂为其酋长所杀）后，马武拉之子'
                   '卡姆哈拉帕苏·穆孔布韦即位（1663年）并重建国家：巴鲁埃与马尼卡承认其宗主权，平定通加人之乱，17世纪70年代与葡萄牙人交战并拒其宗主权（1678年），葡王室令高原上之移民将土地交还'
                   '于他。其牧群总管昌加米雷·东博起而反之，败其军（约1683年）。依R3 a止于1694年：葡萄牙人与太特移民偕姆汉德逐尼亚库内姆比雷，立姆汉德为王（葡萄牙所立）。',
           phase={'name_en': 'Mukombwe and Nyakunembire', 'name_zh': '穆孔布韦与尼亚库内姆比雷'})
d.add_span(MUT, start=1720, end=1760, start_precision=CA, end_precision=CA, certainty=DP, source=SRC[MUT],
           note_en='After a dependency gap (1694–1720: Mhande and Chirimbe reigned with Portuguese support, Chirimbe restored by the Portuguese in '
                   '1703; in 1712 the Changamire killed Boroma Dangwarangwa and placed Samutumbu Nyamhandu on the throne with a Rozvi official at his '
                   'court and conditions of vassalage), the mwenemutapas were again independent of the Rozvi c. 1720 (WorldStatesmen; Samutumbu had '
                   'died c. 1718 after secret dealings with the Portuguese). João V Nyamhandu (from c. 1723) moved the capital into the Zambezi '
                   'valley and kept long peace; the Nyamhandu and Boroma houses alternated amid conflict, and the state became a confederal one '
                   'held together by the vanyai companies; Debwe II curbed the prazo dynasties of Massangano, Massingire and Makanga. Ends c. 1760 '
                   '(D4 a), when Zindove murdered Debwe Mupunzagutu and the state broke apart: Dande seceded under Dewere and the remnant in Chidima '
                   'was fought over by the two houses; its mambos, "a chief of no great power" (Livingstone) over sub-chiefs who were practically '
                   'independent, held no chiefdoms as dependants and are recorded `filter` under R1 a. Nominal end: 1902 (the mambos of Chidima '
                   'until the Portuguese conquest of 1884–1885, and Chioko Dambamupute\'s resistance until his death in 1902; WorldStatesmen: the '
                   'remnant extinguished in 1902).',
           note_zh='经依附中断（1694—1720年：姆汉德与奇林贝借葡萄牙支持在位，奇林贝1703年由葡人复位；1712年昌加米雷杀博罗马·当瓦朗瓦，立萨穆通布·尼亚姆汉杜，置罗兹维官员于其宫廷并'
                   '定附庸之约）后，约1720年姆韦内穆塔帕复脱离罗兹维而自主（WorldStatesmen；萨穆通布约1718年卒，生前暗与葡人往来）。若昂五世·尼亚姆汉杜（约1723年起）迁都赞比西河谷，'
                   '久享和平；尼亚姆汉杜与博罗马两家于冲突中交替，国家成为靠瓦尼艾武士连维系之联合体；德布韦二世压制马桑加诺、马辛吉雷与马坎加之普拉佐王朝。约1760年止（D4 a）：津多韦杀'
                   '德布韦·穆蓬扎古图，国家分裂：丹德于德韦雷治下分离，奇迪马之残余为两家所争；其马姆博“无甚权势”（利文斯敦），其下诸酋长实际自主，未以他酋邦为附庸，依R1 a录为`filter`。'
                   '名义终止：1902年（奇迪马之马姆博至1884—1885年葡萄牙征服，奇奥科·丹巴穆普特抵抗至其1902年战死；WorldStatesmen：残余于1902年覆灭）。',
           phase={'name_en': 'Nyamhandu and Boroma houses', 'name_zh': '尼亚姆汉杜与博罗马两家'})
PH[MUT] = d.rephase(MUT, [
    P(1430, 1490, 'Mutota to Mukombero', '穆托塔至穆孔贝罗',
      'From Mutota\'s founding in Dande (c. 1430, tradition): Matope\'s conquests of the Tavara and Tonga and the vassal kingdoms of Barue, Teve and '
      'Manyika, Mavhura and Mukombero\'s conquest of Teve, until Changamire I killed Mukombero (c. 1490).',
      '自穆托塔于丹德立国（约1430年，传说）起：马托佩征服塔瓦拉与通加人，立巴鲁埃、特韦与马尼卡附庸之国，马武拉与穆孔贝罗征服特韦，至昌加米雷一世杀穆孔贝罗（约1490年）止。'),
    P(1490, 1494, 'Changamire I', '昌加米雷一世',
      'From Changamire I\'s killing of Mukombero and his sons (c. 1490): the Torwa governor\'s rule over the empire with Butua\'s support, until '
      'Chikuyo returned with an army and killed him (c. 1494).',
      '自昌加米雷一世杀穆孔贝罗及其诸子（约1490年）起：托尔瓦家族之总督借布图阿之助统治帝国，至奇库约率军归来杀之（约1494年）止。',
      short=('four years of another house\'s rule (Ph2 b)', '他家统治四年（Ph2 b）')),
    P(1494, 1589, 'Chikuyo to Negomo', '奇库约至内戈莫',
      'From Chikuyo\'s restoration (c. 1494): the wars with Changamire II, Butua and Teve, the Portuguese at Sofala, Tete and Sena, Silveira\'s '
      'mission and death (1561) and Barreto\'s expedition (1571–1573), until Negomo\'s death (c. 1589).',
      '自奇库约复位（约1494年）起：与昌加米雷二世、布图阿及特韦之战，葡萄牙人据索法拉、太特与塞纳，西尔韦拉之传教与死难（1561年）及巴雷托之远征（1571—1573年），至内戈莫卒（约1589年）止。'),
    P(1589, 1629, 'Gatsi Rusere and Kapararidze', '加齐·鲁塞雷与卡帕拉里泽',
      'From Gatsi Rusere\'s accession (c. 1589): the Zimba invasions, Matuzianhe\'s revolt and the loss of Barue and Manyika, the restoration with '
      'Portuguese musketeers (c. 1610), the wars over the Chikova mines and Kapararidze\'s succession (1623/4), until the Portuguese installed '
      'Mavhura (1629).',
      '自加齐·鲁塞雷即位（约1589年）起：津巴人入侵，马图济安赫之乱与巴鲁埃及马尼卡之失，借葡萄牙火枪手复位（约1610年），为奇科瓦矿之争与卡帕拉里泽继位（1623/4年），至葡萄牙人立马武拉'
      '（1629年）止。'),
    P(1663, 1694, 'Mukombwe and Nyakunembire', '穆孔布韦与尼亚库内姆比雷',
      'From Mukombwe\'s accession (1663): the recovery of Barue and Manyika as vassals, the wars with the Portuguese, the epidemics and locusts of '
      'c. 1668–1680, Dombo\'s rising (c. 1683) and Nyakunembire\'s reign with Rozvi help, until the Portuguese made Mhande king (1694).',
      '自穆孔布韦即位（1663年）起：复以巴鲁埃与马尼卡为附庸，与葡萄牙人之战，约1668—1680年之疫病与蝗灾，东博起事（约1683年）与尼亚库内姆比雷借罗兹维之助在位，至葡萄牙人立姆汉德'
      '（1694年）止。'),
    P(1720, 1760, 'Nyamhandu and Boroma houses', '尼亚姆汉杜与博罗马两家',
      'From the end of Rozvi vassalage (c. 1720): João V Nyamhandu\'s reign in the Zambezi valley, the alternation of the Nyamhandu and Boroma '
      'houses, the vanyai companies and Debwe II\'s wars on the prazos, until Debwe Mupunzagutu\'s murder and the break-up (c. 1760).',
      '自罗兹维附庸结束（约1720年）起：若昂五世·尼亚姆汉杜于赞比西河谷在位，尼亚姆汉杜与博罗马两家交替，瓦尼艾武士连与德布韦二世攻普拉佐之战，至德布韦·穆蓬扎古图被杀与国家分裂（约1760年）止。')],
    source=SRC[MUT], reason='S336: re-cut under §1a in three spans (D3 a); start c. 1430 (D2 a), end c. 1760 (D4 a)')

# --- Rozvi (D5 a)
d.set_polity(ROZ, source=SRC[ROZ], enwiki='Rozvi Empire', wikidata='Q986822')
SP(ROZ, 1, 1683, 1857, CA, YR, DP,
   'The state of the Changamire mambos on the Zimbabwean plateau, founded when Changamire Dombo, keeper of Mukombwe\'s herds, defeated the '
   'Portuguese and Mutapa in Maungwe and conquered Butua (c. 1683; succeeded Butua); from Danamombe he destroyed Dambarare and the Portuguese '
   'feiras (1693) and made Manyika a vassal (1695). Its mambos installed and confirmed chiefs, took tribute from Kalanga and Shona chiefdoms far '
   'beyond Butua and installed Samutumbu in Mutapa (1712), so the Rozvi pass F3 under R1 a; Beach thought "empire" a misnomer for a core with '
   'fluctuating tributaries. The drought of 1795–1800 set off civil wars; Zwangendaba\'s and Nyamazana\'s Ngoni ravaged the state and killed '
   'Chirisamhuru (c. 1835), leaving it "intact but headless" (vacancy 1836–1838); the Ndebele subdued the royal houses from 1839. Ends in 1857 '
   '(D5 a): Tohwechipi, recognised as Changamire by the Mutinhima house and the Portuguese, tributary to Mzilikazi but raiding the Ndebele with '
   'his Shona allies (tribute is no failure, V2), was defeated and fled to the Mavangwe Hills (WorldStatesmen: "the last effective ruler flees"; '
   'Beach: Chirisamhuru\'s death "did not destroy the Changamire state"). Nominal end: 1866 (Tohwechipi held out in the Save valley until he '
   'surrendered after a siege; the Changamire title was claimed by Mutinhima and Washaya candidates in the 20th century). Evidence tier A (I4 '
   'v1.24): first contemporary record 1683 (the Portuguese reports of Changamire\'s victory over the governor of Mozambique\'s army); the '
   'Portuguese were barred from the state, so later records are second-hand.',
   '昌加米雷马姆博于津巴布韦高原之国家：穆孔布韦之牧群总管昌加米雷·东博于马翁圭败葡萄牙人与穆塔帕，并征服布图阿（约1683年；继布图阿）而建；自达纳蒙贝毁丹巴拉雷及葡萄牙诸集市'
   '（1693年），并以马尼卡为附庸（1695年）。其马姆博册立与确认酋长，向布图阿以外甚广之卡兰加与绍纳酋邦征贡，并于1712年为穆塔帕立萨穆通布，故依R1 a符合F3；比奇以“帝国”之称不确，'
   '实为核心加忽附忽叛之纳贡者。1795—1800年之旱灾引发内战；兹万根达巴与尼亚马扎纳之恩戈尼人蹂躏其国并杀奇里萨姆胡鲁（约1835年），国家“完整而无首”（1836—1838年空位）；1839年起恩德贝莱'
   '人逐一征服诸王室。止于1857年（D5 a）：托赫韦奇皮为穆廷希马家族与葡人承认为昌加米雷，向姆济利卡齐纳贡，然偕绍纳盟友袭掠恩德贝莱人（纳贡不构成不符，V2），兵败逃往马万圭山'
   '（WorldStatesmen：“末位实际统治者出逃”；比奇：奇里萨姆胡鲁之死“并未摧毁昌加米雷国家”）。名义终止：1866年（托赫韦奇皮据守萨韦河谷，经围困后投降；20世纪穆廷希马与瓦沙亚之候选人'
   '仍自称昌加米雷）。证据等级A（I4 v1.24）：最早同时代记载为1683年（葡萄牙人关于昌加米雷击败莫桑比克总督军队之报告）；葡人不得入其境，故此后记载多为转述。')
PH[ROZ] = d.rephase(ROZ, [
    P(1683, 1696, 'Changamire Dombo', '昌加米雷·东博',
      'From Dombo\'s victory in Maungwe and the conquest of Butua (c. 1683): Danamombe built, Dambarare and the feiras destroyed (1693), Manyika '
      'conquered (1695), until Dombo\'s death (c. 1696).',
      '自东博于马翁圭获胜并征服布图阿（约1683年）起：营建达纳蒙贝，毁丹巴拉雷与诸集市（1693年），征服马尼卡（1695年），至东博卒（约1696年）止。'),
    P(1696, 1795, 'Successors of Dombo', '东博之继任者',
      'From Dombo\'s death and the succession dispute (c. 1696): the Venda and Nambya offshoots, Samutumbu installed in Mutapa (1712), trade at '
      'Zumbo, the civil war of 1768 and the Tswana and Karanga migrations, until the drought and civil wars (1795).',
      '自东博卒与继承之争（约1696年）起：文达与南比亚支系之分出，1712年为穆塔帕立萨穆通布，祖姆博之贸易，1768年之内战与茨瓦纳及卡兰加人之迁入，至旱灾与内战（1795年）止。'),
    P(1795, 1835, 'Gumboremvura and Chirisamhuru', '贡博伦武拉与奇里萨姆胡鲁',
      'From the drought of 1795–1800 and Rupandamananga\'s fall: the civil wars to 1808, Gumboremvura\'s reign and the Mutinhima revolt, '
      'Chirisamhuru\'s victory over the Dyembeu house and the repulse of the first Nguni invaders, until Nyamazana\'s attack on Danamombe (c. 1835).',
      '自1795—1800年旱灾与鲁潘达马南加之败起：至1808年之内战，贡博伦武拉在位与穆廷希马之叛，奇里萨姆胡鲁胜德延贝乌家族并击退最早之恩古尼入侵者，至尼亚马扎纳攻达纳蒙贝（约1835年）止。'),
    P(1835, 1857, 'Interregnum and Tohwechipi', '空位与托赫韦奇皮',
      'From Chirisamhuru\'s death (c. 1835): the headless state, the Ndebele conquest of the royal houses from 1839, Tohwechipi\'s return as '
      'Changamire and his raids on the Ndebele, until his defeat and flight to the Mavangwe Hills (1857) (D5 a).',
      '自奇里萨姆胡鲁卒（约1835年）起：无首之国，1839年起恩德贝莱人征服诸王室，托赫韦奇皮以昌加米雷身份归来并袭掠恩德贝莱人，至其兵败逃往马万圭山（1857年）止（D5 a）。')],
    source=SRC[ROZ], reason='S336: re-cut under §1a by reigns and wars; end 1857 (D5 a)')
PH[MAP] = d.rephase(MAP, [P(1220, 1300, 'Mapungubwe Hill', '马蓬古布韦山',
    'From the move of the elite onto Mapungubwe Hill (c. 1220): sacred kingship, the gold and ivory trade with the coast and the stone-walled '
    'summit, until the shift of the trade routes and the dispersal (c. 1300).',
    '自精英迁至马蓬古布韦山（约1220年）起：神圣王权，与海岸之黄金象牙贸易及石墙环绕之山顶，至商路转移与民众离散（约1300年）止。')],
    source=SRC[MAP], reason='S336: one phase for a tier C polity (§1a Ph5, T-C5; D1 a)')
PH[GZM] = d.rephase(GZM, [P(1250, 1450, 'Great Zimbabwe', '大津巴布韦',
    'From Great Zimbabwe\'s rise as a trade centre (c. 1250): the Great Enclosure, dominance over the interior gold trade after c. 1300 and the '
    'provincial zimbabwes, until the Zambezi route bypassed it and power passed to Mutapa and Butua (c. 1450).',
    '自大津巴布韦兴为商贸中心（约1250年）起：大围场，约1300年后主导内陆黄金贸易与诸地方津巴布韦，至赞比西商路绕过之、权力移于穆塔帕与布图阿（约1450年）止。',
    long_=('a tier C polity with one phase (§1a Ph5, T-C5)', 'C级政体仅一阶段（§1a Ph5，T-C5）'))],
    source=SRC[GZM], reason='S336: one phase for a tier C polity (§1a Ph5, T-C5; D1 a)')
PH[BUT] = d.rephase(BUT, [
    P(1425, 1494, 'Torwa kings at Khami', '卡米之托尔瓦诸王',
      'From the Torwa rise at Khami (c. 1425): the gold of the south-west, the gifts to Mutapa (1493) and the support for Changamire I, until his '
      'death and Chikuyo\'s restoration in Mutapa (c. 1494).',
      '自托尔瓦家族于卡米兴起（约1425年）起：西南之黄金，赠穆塔帕之礼（1493年）与对昌加米雷一世之支持，至其死与奇库约于穆塔帕复位（约1494年）止。'),
    P(1494, 1644, 'Wars with Mutapa and the gold trade', '与穆塔帕之战与黄金贸易',
      'From Chikuyo\'s restoration in Mutapa (c. 1494): the alliance with Changamire II and the wars with Mutapa to at least 1512, the Portuguese '
      '"Mother of Gold" and the trade through African merchants, until the civil war and the Portuguese restoration of the mambo (1644).',
      '自奇库约于穆塔帕复位（约1494年）起：与昌加米雷二世结盟并与穆塔帕交战至少至1512年，葡人所称之“黄金之母”与经非洲商人之贸易，至内战与葡人使马姆博复位（1644年）止。',
      long_=('no turning point is dated between Chikuyo\'s restoration (c. 1494) and the civil war (1644)', '奇库约复位（约1494年）至内战（1644年）之间无可考之转折点')),
    P(1644, 1683, 'After the civil war', '内战之后',
      'From the mambo\'s restoration with a prazo-holder\'s army (1644): Khami\'s Hill Complex burnt and abandoned, the Portuguese soldiers '
      'withdrawn, the drought after c. 1675, until Changamire Dombo\'s conquest (c. 1683).',
      '自马姆博借普拉佐持有者之军复位（1644年）起：卡米山丘建筑群焚毁而弃，葡萄牙士兵撤离，约1675年后之旱灾，至昌加米雷·东博征服（约1683年）止。')],
    source=SRC[BUT], reason='S336: re-cut under §1a by datable turning points')

# ------------------------------------------------------------------ 2b. new polities: Barue (C006, D6 a), Teve (C007, D7 a), Massangano (X1458, D9 a)
BRSRC = X2(W, BRW, VDK, MTW)
BAR = d.add_polity(fields=dict(region_id='reg.south_africa', region2_id='reg.east_africa', evidence_tier='A', name_en='Kingdom of Barue', name_zh='巴鲁埃王国',
                               founder_en='', founder_zh='', present_day_codes='MOZ;ZWE', enwiki='Barue kingdom', wikidata='Q108730136'),
    spans=[dict(start=1608, end=1881, start_precision=YR, end_precision=CA, certainty=DP, source=BRSRC, note_en=TAG[0] +
        'The kingdom of the Makombes in the Ruenya valley and the Nyanga plateau between Sena and Manyika, planned as an add in S335 (C006, handed '
        'over by G15). Its Karanga dynasty of the pig totem took the Tonga language and culture of its subjects and ruled Tonga and Sena chiefdoms '
        'as vassals (Coutinho\'s campaign of 1902 first had to conquer "the Tonga vassals of Barue"), so it passes F3 under R1 a. Start 1608 (D6 a): '
        'Barue stopped paying tribute to the exiled Gatsi Rusere and drove back his army, gaining its independence. Nominal start: c. 1480 (Makombe, '
        'son of Mureche, a vassal king of Mutapa in Matope\'s conquests; a prince of Barue founded Manyika for Mutapa c. 1500). A prazo-holder\'s '
        'conquest (c. 1659) was withdrawn at once; Makombe Gunguru defeated the Portuguese-backed Mutukunya, fought the Portuguese (1767–1768) and '
        'kept the lands in dispute; from the late 18th century the Portuguese of Sena paid the Makombe for passage, and their representative '
        'poured the holy water (mazia manga) at his installation. Six succession wars (1811–1845), the vacancy of 1826–1830, the Maseko invasion '
        '(1838) and tribute to the Gaza (1840s–1850s, no failure) weakened it; Chipapata (c. 1853–1880/1) fought de Sousa and the da Cruz in turn. '
        'Ends under R3 a at Chipapata\'s death (c. 1881), when Manuel António de Sousa (Gouveia), Portugal\'s captain-major of Manica, occupied the '
        'kingdom and appointed its provincial chiefs, subduing it by 1883. Evidence tier A (I4 v1.24): first contemporary record 1512 (the '
        'Portuguese reports of António Fernandes\'s journeys name Barue); the Makombes are named in Portuguese records from Gunguru (1750s).',
        note_zh=TAG[1] + '马孔贝之王国，据塞纳与马尼卡之间之鲁恩亚河谷与尼扬加高原，S335计划增补（C006，自G15移交）。其猪图腾之卡兰加王朝采用臣民之通加语言与文化，以通加与塞纳诸酋邦为附庸'
        '（1902年库蒂尼奥之征讨须先征服“巴鲁埃之通加附庸”），故依R1 a符合F3。起始1608年（D6 a）：巴鲁埃停止向流亡之加齐·鲁塞雷纳贡并击退其军，遂得独立。名义起始：约1480年（穆雷切之子'
        '马孔贝，马托佩征服时为穆塔帕附庸之王；约1500年巴鲁埃王子为穆塔帕开创马尼卡）。普拉佐持有者之征服（约1659年）旋即撤出；马孔贝贡古鲁击败葡人支持之穆图昆亚，与葡人交战（1767—1768年）'
        '并保有争议之地；18世纪末起塞纳之葡人向马孔贝支付通行费，其代表于马孔贝即位时浇圣水（马齐亚曼加）。六次继承之战（1811—1845年）、1826—1830年空位、马塞科人入侵（1838年）与向加扎'
        '纳贡（19世纪40—50年代，不构成不符）使之衰弱；奇帕帕塔（约1853—1880/1年）先后与德·索萨及达克鲁斯家族交战。依R3 a止于奇帕帕塔卒（约1881年）：葡萄牙之马尼卡总长官曼努埃尔·安东尼奥·'
        '德·索萨（古韦亚）占领其国并委任各省酋长，至1883年平定之。证据等级A（I4 v1.24）：最早同时代记载为1512年（葡萄牙关于安东尼奥·费尔南德斯行程之报告提及巴鲁埃）；自贡古鲁（18世纪50年代）'
        '起马孔贝之名见于葡萄牙记载。'),
        dict(start=1892, end=1902, start_precision=YR, end_precision=YR, certainty=DP, source=BRSRC, note_en=
        'After a gap (1881–1892: Gouveia, Portugal\'s captain-major, occupied Barue and set his own provincial chiefs over it, married into the royal '
        'house and put down the rebellions of Chibudu\'s sons), Barue regained its independence when Gouveia was killed trying to reconquer it (1892; '
        'van Dokkum: "Barue\'s Independence, 1890/1892–1902"; §3.3: the same kingdom after eleven years). Kanga (Hanga), son of Chipapata, and the '
        'Chibudu line under Samacande, Chipitura, Cassiche and Cavunda contested the kingship; Kanga armed the Sena and Tonga chiefs and the Zambezi '
        'rebels against Portugal and joined Chioko\'s coalition (1900). Ends in 1902 with the Portuguese conquest under João de Azevedo Coutinho, '
        'which took Missongue and annexed Barue to Mozambique. Nominal end: 1918 (the rival Makombes Nongwe-Nongwe and Makosa led the Barue revolt '
        'of 1917–1918).',
        note_zh='经中断（1881—1892年：葡萄牙之总长官古韦亚占领巴鲁埃，自置各省酋长，与王室联姻并镇压奇布杜诸子之乱）后，古韦亚于再征巴鲁埃时被杀（1892年），巴鲁埃复得独立（范多库姆：'
        '“巴鲁埃之独立，1890/1892—1902年”；§3.3：十一年后之同一王国）。奇帕帕塔之子坎加（汉加）与奇布杜一系之萨马坎德、奇皮图拉、卡西切与卡文达争夺王位；坎加以武器援助塞纳与通加酋长'
        '及赞比西反叛者抗葡，并加入奇奥科之联盟（1900年）。止于1902年若昂·德·阿泽维多·库蒂尼奥之葡萄牙征服，攻取米松圭并将巴鲁埃并入莫桑比克。名义终止：1918年（对立之马孔贝农圭-农圭与'
        '马科萨领导1917—1918年巴鲁埃起义）。')],
    phases=[P(1608, 1757, 'From independence to Gunguru', '自独立至贡古鲁',
              'From Barue\'s refusal of tribute and victory over Gatsi Rusere (1608): control of the Sena–Manyika road, the prazo-holder\'s brief '
              'conquest (c. 1659) and the alliance with Mukombwe against Dombo, until Gunguru\'s victory over Mutukunya (c. 1757).',
              '自巴鲁埃拒贡并战胜加齐·鲁塞雷（1608年）起：控制塞纳至马尼卡之路，普拉佐持有者之短暂征服（约1659年）与联合穆孔布韦抗东博，至贡古鲁胜穆图昆亚（约1757年）止。'),
            P(1757, 1838, 'Gunguru and his successors', '贡古鲁及其继任者',
              'From Gunguru\'s accession (c. 1757): the wars with Mutukunya and the Portuguese (1767–1768), the civil war of 1781–1782, the kuruva '
              'paid by Sena under Sazua and the succession wars from 1811, until the Maseko invasion (1838).',
              '自贡古鲁即位（约1757年）起：与穆图昆亚及葡人之战（1767—1768年），1781—1782年内战，萨祖阿时塞纳所付之通行费与1811年起之继承战争，至马塞科人入侵（1838年）止。'),
            P(1838, 1881, 'Nguni invasions and Chipapata', '恩古尼入侵与奇帕帕塔',
              'From the Maseko invasion (1838): Gaza raids and tribute, Chipapata\'s victory over Chibudu (c. 1853), his wars with the da Cruz and '
              'de Sousa and his trade agreements of 1874, until his death and de Sousa\'s occupation (c. 1881).',
              '自马塞科人入侵（1838年）起：加扎之袭掠与贡赋，奇帕帕塔胜奇布杜（约1853年），其与达克鲁斯家族及德·索萨之战与1874年之贸易协定，至其卒与德·索萨之占领（约1881年）止。'),
            P(1892, 1902, 'Restoration and Portuguese conquest', '复国与葡萄牙征服',
              'From Gouveia\'s death and the recovery of independence (1892): the contest of Kanga and the Chibudu line, the arms supplied to the '
              'Zambezi rebels and Chioko\'s coalition, until Coutinho\'s conquest (1902).',
              '自古韦亚之死与复得独立（1892年）起：坎加与奇布杜一系之争，向赞比西反叛者与奇奥科联盟供应武器，至库蒂尼奥之征服（1902年）止。')],
    ratings={}, source=BRSRC, reason_en='S335 C006 planned add: the Kingdom of Barue, 1608–1881 and 1892–1902')

TVSRC = X2(W, TVW, MTW, BCH)
TEV = d.add_polity(fields=dict(region_id='reg.south_africa', region2_id='reg.east_africa', evidence_tier='A', name_en='Kingdom of Teve', name_zh='特韦王国',
                               founder_en='Bandahuma', founder_zh='班达胡马', present_day_codes='MOZ', enwiki='Teve kingdom', wikidata='Q139856352'),
    spans=[dict(start=1500, end=1610, start_precision=CA, end_precision=CA, certainty=DP, source=TVSRC, note_en=TAG[0] +
        'The Shona (Ndau) kingdom of the Sachiteves between the plateau and Sofala, tested in G16 B1 (S335 C007, handed over by G15) and passing '
        '(D7 a). Founded as a Mutapa conquest under a prince of the house (Mukombero\'s son, or Bandahuma, his brother, in Teve tradition), it became '
        'independent early in the 16th century with Changamire II\'s help; the Sachiteve set his younger brother over Madanda as the first Sedanda '
        '(a dependency held for generations, so it passes F3 where the filter would apply), fought Mutapa over Manyika and the Sofala route into the '
        '1540s and dealt with the Portuguese of Sofala as an independent king. Traditional (nominal) start: c. 1500 (Bandahuma, the first Sachiteve '
        'of Teve tradition; the stored start). Ends under R3 a early in the 17th century (c. 1610; the year is not known), when the Portuguese set '
        'up their own candidate, who supplanted the rightful ruler and paid them tribute (Portugal installed the ruler). Nominal end: c. 1835 (the '
        'Sachiteves reigned on, a settler holding northern Uteve as his prazo from the 1640s; Uteve regained a reduced sovereignty after the coup of '
        'the 1690s failed, recorded `filter` under R1 a, until Nxaba\'s Ngoni installed a puppet in the 1830s). Evidence tier A (I4 v1.24): first '
        'contemporary record c. 1515 (the Portuguese records of Sofala on Sachiteve Nyamunda\'s wars; Chipute is named at Silveira\'s mission, 1561; '
        'dos Santos described the kingdom of "Quiteve" in 1609).',
        note_zh=TAG[1] + '萨奇特韦之绍纳（恩道）王国，位于高原与索法拉之间，于G16 B1检验（S335 C007，自G15移交）并通过（D7 a）。初为穆塔帕所征服之地，由王族子弟治理（穆孔贝罗之子，'
        '或特韦传说中其弟班达胡马），16世纪初借昌加米雷二世之助独立；萨奇特韦以其幼弟治马丹达为首任塞丹达（世代据有之附庸，故筛选适用时亦符合F3），为马尼卡与索法拉商路与穆塔帕交战至16世纪'
        '40年代，并以独立之王与索法拉葡人往来。传统（名义）起始：约1500年（特韦传说中首位萨奇特韦班达胡马；即所存起始）。依R3 a止于17世纪初（约1610年；确年不详）：葡萄牙人扶立其候选人，'
        '取代正统之君并向葡人纳贡（葡萄牙所立）。名义终止：约1835年（萨奇特韦继续在位，17世纪40年代起一移民以北乌特韦为其普拉佐；17世纪90年代政变失败后乌特韦复得削弱之主权，依R1 a录为'
        '`filter`，至19世纪30年代恩沙巴之恩戈尼人立傀儡）。证据等级A（I4 v1.24）：最早同时代记载为约1515年（索法拉之葡萄牙记载述萨奇特韦尼亚蒙达之战；1561年西尔韦拉传教时提及奇普特；'
        '多斯桑托斯1609年记述“基特韦”王国）。')],
    phases=[P(1500, 1610, 'Independent Uteve', '独立之乌特韦',
              'From the Sachiteve\'s independence of Mutapa (c. 1500): the Sedanda set over Madanda, Nyamunda\'s wars for the Sofala–Manyika route '
              '(from c. 1515), the Mutapa–Teve wars into the 1540s and Homem\'s march through Uteve (1570s), until the Portuguese set up their own '
              'candidate (c. 1610).',
              '自萨奇特韦脱离穆塔帕（约1500年）起：立塞丹达治马丹达，尼亚蒙达为索法拉至马尼卡商路之战（约1515年起），穆塔帕与特韦之战至16世纪40年代与奥梅姆行经乌特韦（16世纪70年代），'
              '至葡萄牙人扶立其候选人（约1610年）止。')],
    ratings={}, source=TVSRC, reason_en='S335 C007 tested and passed (D7 a): the Kingdom of Teve, c. 1500–c. 1610')

MSSRC = X2(PZW, NWT, ZMB, MTW)
MSG = d.add_polity(fields=dict(region_id='reg.south_africa', region2_id='reg.east_africa', evidence_tier='A', name_en='Massangano', name_zh='马桑加诺',
                               qualifier_en='da Cruz state', qualifier_zh='达克鲁斯国', founder_en='Joaquim José da Cruz (Nhaude)', founder_zh='若阿金·若泽·达克鲁斯（尼亚乌德）',
                               present_day_codes='MOZ', enwiki='', wikidata=''),
    spans=[dict(start=1849, end=1888, start_precision=YR, end_precision=YR, certainty=DP, source=MSSRC, note_en=TAG[0] +
        'The state of the Afro-Goan da Cruz family on the middle Zambezi below Tete, centred on the aringa of Massangano at the Luenha confluence, '
        'tested in G16 B1 (X1458, carried from G15, S329) and passing under R3 a (D9 a). Joaquim José da Cruz (Nhaude) took the prazo in 1849 and '
        'built a state of chikunda regiments and aringas that held African chieftaincies and gave "at best token allegiance to the Portuguese '
        'crown"; its heads succeeded within the family (the pandes of the council could depose them), and it made war on Portugal with its own armies '
        'for well over 25 years: in the wars of 1853–1855 the Mutapa army killed Portuguese soldiers retreating from Massangano, and Bonga (António '
        'Vicente da Cruz) destroyed the Portuguese expeditions of 1867–1869 and fought on until 1875; nine expeditions were sent in all. The '
        'Portuguese lease and offices were therefore nominal (I1, as for hereditary governors; the Stage 3 close item on them takes this house too). '
        'Ends when Governor-General Castilho took and burned the stronghold (November 1888; Andrada had occupied it without a fight late in 1887, '
        'and the family returned to join the resistance of 1888). The family "never regained their former influence" and joined the Barue '
        'alliance of 1902 only as followers. Evidence tier A (I4 v1.24): first contemporary record 1858 (Livingstone met Bonga, "son of '
        'another half-caste chief, who bade defiance to the Tette authorities"; the Portuguese war reports from 1853).',
        note_zh=TAG[1] + '非果阿裔达克鲁斯家族于太特下游赞比西河中游之国家，以卢恩哈河汇流处之马桑加诺寨堡为中心，于G16 B1检验（X1458，自G15移交，S329）并依R3 a通过（D9 a）。若阿金·'
        '若泽·达克鲁斯（尼亚乌德）于1849年取得该普拉佐，建立以奇昆达兵团与寨堡为基础之国家，据有非洲酋长之位，对葡萄牙王室“至多仅为名义上效忠”；其首领于家族内继承（议事之潘德可废之），并'
        '以自有军队与葡萄牙交战远逾25年：1853—1855年之战中穆塔帕军截杀自马桑加诺撤退之葡兵，邦加（安东尼奥·维森特·达克鲁斯）摧毁1867—1869年之葡萄牙远征军并抗战至1875年；葡方先后'
        '派遣远征九次。故葡萄牙之租约与官职属名义（I1，同世袭总督；第三阶段收尾关于世袭总督之事项亦涵盖此家族）。止于总督卡斯蒂略攻取并焚毁其堡（1888年11月；安德拉达于1887年末不战而'
        '据之，家族复归并参加1888年之抵抗）。该家族“再未恢复昔日之影响”，1902年作为追随者加入巴鲁埃联盟。证据等级A（I4 v1.24）：最早同时代记载为1858年（利文斯敦见邦加，'
        '“另一混血酋长之子，蔑视太特当局”；1853年起之葡萄牙战报）。')],
    phases=[P(1849, 1867, 'Nhaude and Bonga', '尼亚乌德与邦加',
              'From Joaquim José da Cruz\'s lease of the prazo (1849): the aringa of Massangano, the victory over Chissaka of Makanga (1853) and the '
              'wars of 1853–1855, Bonga\'s succession, until the Portuguese expeditions began (1867).',
              '自若阿金·若泽·达克鲁斯租得普拉佐（1849年）起：马桑加诺寨堡，战胜马坎加之奇萨卡（1853年）与1853—1855年之战，邦加继位，至葡萄牙远征开始（1867年）止。'),
            P(1867, 1888, 'Zambezi wars', '赞比西战争',
              'From the first expedition against Bonga (1867): the destruction of the expeditions of 1867–1869, the fighting to 1875, the family '
              'quarrels and Andrada\'s occupation (1887), until Castilho took and burned the stronghold (1888).',
              '自首次远征邦加（1867年）起：摧毁1867—1869年之远征军，战事延至1875年，家族内争与安德拉达之占领（1887年），至卡斯蒂略攻取并焚毁其堡（1888年）止。')],
    ratings={}, source=MSSRC, reason_en='X1458 tested (S335 C042, R3 a; D9 a): the da Cruz state of Massangano, 1849–1888')
NEWP = [BAR, TEV, MSG]
SRC[BAR], SRC[TEV], SRC[MSG] = BRSRC, TVSRC, MSSRC
d.add_relation(BAR, MUT, 'split_from', start=1608, certainty=PB, source=BRSRC, note_en='Barue refused tribute to Gatsi Rusere and repulsed his army', note_zh='巴鲁埃拒向加齐·鲁塞雷纳贡并击退其军')
d.add_relation(TEV, MUT, 'split_from', start=1500, certainty=DP, source=TVSRC, note_en='The Sachiteve threw off Mutapa rule with Changamire II\'s help (early 16th century)', note_zh='萨奇特韦借昌加米雷二世之助摆脱穆塔帕统治（16世纪初）')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added and deleted (a source on every row)
N_SET = N_ADD = N_DEL = 0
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
def dele(pid_, rid, reason):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, source=SRC[pid_], reason='S336: ' + reason)
    N_DEL += 1
MW, CH, MK, SC, PS = 'title.mwenemutapa', 'title.changamire', 'title.makombe', 'title.sachiteve', 'title.prazo_senhor'

# --- Mutapa: enwiki (Mudenge and Beach) against WorldStatesmen (dated from 1694) and Stewart's list (enwiki's list page)
TR = (' (tradition; enwiki: Mudenge and Beach think the early reigns telescoped; Stewart\'s dates)', '（传说；英文维基：穆登格与比奇以早期诸王有所压缩；斯图尔特之年代）')
chk(MUT, 'R014126', 1430, 1450, DP, 'Nyatsimba Mutota, founder in tradition; perhaps symbolic (Beach)' + TR[0], '尼亚钦巴·穆托塔，传说之开创者；或为象征性人物（比奇）' + TR[1], MW, sp=CA, ep=CA)
chk(MUT, 'R014127', 1450, 1480, DP, 'Matope Nyanhehwe Nebedza, the conqueror of the Tavara and Tonga; may stand for several reigns' + TR[0], '马托佩·尼扬赫韦·内贝扎，塔瓦拉与通加之征服者；或代表数代' + TR[1], MW, sp=CA, ep=CA)
chk(MUT, 'R014128', 1480, 1480, DP, 'Mavhura, son of Matope, "about whom little is known"' + TR[0], '马托佩之子马武拉，“所知甚少”' + TR[1], MW, sp=CA, ep=CA)
chk(MUT, 'R014129', 1480, 1490, PB, 'Nyahuma Mukombero, conqueror of Teve; killed by Changamire I c. 1490 (Alcacova, 1506)', '尼亚胡马·穆孔贝罗，特韦之征服者；约1490年为昌加米雷一世所杀（阿尔卡索瓦，1506年）', MW, sp=CA, ep=CA)
dele(MUT, 'R014130', '"Mavhuramhande" 1490–1494 is not in enwiki\'s narrative or WorldStatesmen; the years are those of Changamire I\'s usurpation, entered instead')
add(MUT, 'Changamire I', '昌加米雷一世', 1490, 1494, PB, 'A Torwa governor who killed Mukombero and 21 of his sons and took the kingship; killed by Chikuyo (Alcacova, 1506; enwiki)', '托尔瓦家族之总督，杀穆孔贝罗及其二十一子而夺位；为奇库约所杀（阿尔卡索瓦，1506年；英文维基）', MW, sp=CA, ep=CA)
chk(MUT, 'R014131', 1494, 1530, PB, 'Chikuyo Chisamarengu, Mukombero\'s surviving son; fought Changamire II and Teve (enwiki; Stewart\'s end date)', '奇库约·奇萨马伦古，穆孔贝罗唯一幸存之子；与昌加米雷二世及特韦交战（英文维基；斯图尔特之终年）', MW, sp=CA, ep=CA)
chk(MUT, 'R014132', 1530, 1550, DP, 'Neshangwe Munembire, in Beach\'s and Stewart\'s lists, not in enwiki\'s narrative (which has Chivere succeed his father Chikuyo)', '内尚圭·穆内姆比雷，见于比奇与斯图尔特之表，不见于英文维基叙述（其谓奇维雷继其父奇库约）', MW, sp=CA, ep=CA)
chk(MUT, 'R014133', 1550, 1560, PB, 'Chivere Nyasoro, son of Chikuyo, who killed an older brother to reign (enwiki)', '奇维雷·尼亚索罗，奇库约之子，杀其兄而即位（英文维基）', MW, sp=CA, ep=CA)
chk(MUT, 'R014134', 1560, 1589, PB, 'Negomo Chirisamhuru Mupunzagutu, baptised by Silveira (1561) and had him killed; Barreto\'s expedition (enwiki)', '内戈莫·奇里萨姆胡鲁·穆蓬扎古图，受西尔韦拉洗礼（1561年）而杀之；巴雷托之远征（英文维基）', MW, sp=CA, ep=CA)
chk(MUT, 'R014135', 1589, 1623, PB, 'Gatsi Rusere, Negomo\'s mukomohasha; restored with Portuguese help c. 1610; died 1623/4 (enwiki)', '加齐·鲁塞雷，内戈莫之穆科莫哈沙；约1610年借葡人之助复位；1623/4年卒（英文维基）', MW, sp=CA)
add(MUT, 'Matuzianhe', '马图济安赫', 1599, 1610, DP, 'Leader of the Nengomasha revolt, proclaimed himself mwenemutapa and held Gatsi\'s capital until defeated c. 1610 (enwiki)', '内恩戈马沙之乱之首领，自称姆韦内穆塔帕，据加齐之都城至约1610年兵败（英文维基）', MW, sp=CA, ep=CA, role='rival_claimant')
chk(MUT, 'R014136', 1623, 1629, PB, 'Nyambo Kapararidze, Gatsi\'s son, defeated by the Portuguese at Masapa (1629) (enwiki)', '尼安博·卡帕拉里泽，加齐之子，1629年于马萨帕为葡人所败（英文维基）', MW)
dele(MUT, 'R014137', 'Mavhura Mhande Felipe (1629–1652): installed by the Portuguese; reigned in the dependency gap 1629–1663 (D3 a)')
dele(MUT, 'R014138', 'Siti Kazurukamusapa (1652–1663): reigned in the dependency gap 1629–1663 (D3 a)')
chk(MUT, 'R014139', 1663, 1692, PB, 'Kamharapasu Mukombwe, son of Mavhura; refused Portuguese suzerainty (1678) (enwiki)', '卡姆哈拉帕苏·穆孔布韦，马武拉之子；拒葡萄牙之宗主权（1678年）（英文维基）', MW, ep=CA)
chk(MUT, 'R014140', 1692, 1694, PB, 'Brother of Mukombwe, perhaps raised with Dombo\'s support; driven out by the Portuguese and Mhande (1694) (enwiki)', '穆孔布韦之弟，或借东博之支持即位；1694年为葡人与姆汉德所逐（英文维基）', MW, sp=CA)
d.rename_ruler('R014140', source=SRC[MUT], name_en='Nyakunembire', name_zh='尼亚库内姆比雷', alt_name_en='Nyakambira', alt_name_zh='尼亚坎比拉', reason='enwiki\'s spelling; Stewart\'s as alternative')
dele(MUT, 'R014141', 'Nyamhande (1694–1707): installed by the Portuguese and the Tete settlers; reigned in the dependency gap 1694–1720 (D3 a); enwiki: died c. 1698')
dele(MUT, 'R014142', 'Nyenyedzi Zenda (1707–1711): in the dependency gap 1694–1720 (D3 a); enwiki has Chirimbe (Dom Manuel) c. 1698–1711')
dele(MUT, 'R014143', 'Baroma Mugwagwa (1711–1712): Boroma Dangwarangwa, killed by Samutumbu and the Changamire (1712); in the dependency gap (D3 a)')
chk(MUT, 'R014144', 1723, 1735, DP, 'João V Nyamhandu, from c. 1723, received the bishop\'s visitation in 1735 and died before 1743 (enwiki); WorldStatesmen and Stewart run "Samatambira Nyamhandu I" from 1712, joining Samutumbu (1712–c. 1718, installed by the Rozvi) and João V', '若昂五世·尼亚姆汉杜，约1723年起，1735年接待主教巡视，1743年前卒（英文维基）；WorldStatesmen与斯图尔特将“萨马坦比拉·尼亚姆汉杜一世”起于1712年，合萨穆通布（1712—约1718年，罗兹维所立）与若昂五世为一', MW, sp=CA, ep=FL)
d.rename_ruler('R014144', source=SRC[MUT], name_en='João V Nyamhandu', name_zh='若昂五世·尼亚姆汉杜', alt_name_en='Samatambira Nyamhandu I', alt_name_zh='萨马坦比拉·尼亚姆汉杜一世', reason='enwiki distinguishes Samutumbu (1712) and João V (c. 1723)')
chk(MUT, 'R014145', 1735, 1740, DP, 'In WorldStatesmen and Stewart; enwiki names no ruler between João V and Debwe II but "several short reigns" of the two houses (Karidza among them)', '见于WorldStatesmen与斯图尔特；英文维基于若昂五世与德布韦二世之间未举其名，仅言两家“数度短暂在位”（卡里扎其一）', MW)
add(MUT, 'Debwe II', '德布韦二世', 1743, '', DP, 'Son of João V; took the kingship by war (perhaps 1743–1744) and curbed the prazo dynasties (enwiki)', '若昂五世之子；以战争夺位（或在1743—1744年）并压制普拉佐王朝（英文维基）', MW, sp=CA, ep=UN)
chk(MUT, 'R014146', '', 1760, PB, 'Brother of Debwe II; murdered by his brother Zindove c. 1760, after which the state broke apart (enwiki; WorldStatesmen 1740–1759)', '德布韦二世之弟；约1760年为其弟津多韦所杀，此后国家分裂（英文维基；WorldStatesmen作1740—1759年）', MW, sp=UN, ep=CA)
d.rename_ruler('R014146', source=SRC[MUT], name_en='Debwe Mupunzagutu', name_zh='德布韦·穆蓬扎古图', alt_name_en='Dehwe Mapunzagutu', alt_name_zh='德赫韦·马蓬扎古图', reason='enwiki\'s spelling')
for rid, en in [('R014147', 'Cangara II'), ('R014148', 'Mutiwapangome'), ('R014149', 'Mutiwaora'), ('R014150', 'Cipfumba'), ('R014151', 'Nyasoro'),
                ('R014152', 'Kandeya II'), ('R014153', 'Dzeka'), ('R014154', 'Kataruza'), ('R014155', 'Kandeya III'), ('R014156', 'Dzuda')]:
    dele(MUT, rid, f'{en}: a mambo of Chidima after the end of the span (c. 1760, D4 a); the Chidima remnant is recorded `filter` (R1 a) with its WorldStatesmen list')

# --- Rozvi: WorldStatesmen (the only dated list) against enwiki
chk(ROZ, 'R016016', 1683, 1696, PB, 'Founder; conquered Butua and Manyika and expelled the Portuguese from the plateau; died c. 1696 (enwiki; Portuguese records)', '开创者；征服布图阿与马尼卡并将葡人逐出高原；约1696年卒（英文维基；葡萄牙记载）', CH, sp=CA, ep=CA)
chk(ROZ, 'R016017', 1696, 1700, DP, 'WorldStatesmen c. 1695–c. 1700; enwiki: a disputed succession among Dombo\'s sons ("Sababec" in a Portuguese record), Nechasike or Nechapingura the successor in tradition', 'WorldStatesmen作约1695—约1700年；英文维基：东博诸子争位（葡萄牙记载作“萨巴贝克”），传说中继任者为内查西克或内查平古拉', CH, sp=CA, ep=CA)
chk(ROZ, 'R016018', 1700, 1710, DP, 'WorldStatesmen c. 1700–1710; the Changamire who helped Samutumbu against Chirimbe (1702)', 'WorldStatesmen作约1700—1710年；1702年助萨穆通布攻奇林贝之昌加米雷', CH, sp=CA)
chk(ROZ, 'R016019', 1712, 1788, DP, 'WorldStatesmen "1712? – 1788"; enwiki has Nechagadsike, who may have lived until 1767 (Beach), and a civil war in 1768: the long reign probably joins several', 'WorldStatesmen作“1712?—1788年”；英文维基称内查加德西克或在位至1767年（比奇），1768年有内战：此长期在位或合数代为一', CH, sp=CA)
dele(ROZ, 'R016020', 'Changamire Dhafa (1790?–1824): WorldStatesmen only, overlapping Rupandamananga and Gumboremvura, whom enwiki (Mudenge, Beach) places in the same years')
add(ROZ, 'Rupandamananga', '鲁潘达马南加', '', 1800, DP, 'Ruler in the drought of 1795–1800, remembered as Rupengo ("mad"); left to die fighting the Mhari, after which civil wars followed (enwiki, Mudenge)', '1795—1800年旱灾时之统治者，人称鲁彭戈（“疯者”）；与姆哈里人交战时被弃而死，此后内战（英文维基，穆登格）', CH, sp=UN, ep=CA)
chk(ROZ, 'R016021', 1802, '', PB, 'In power by 1802, supported by the Mhari; the Mutinhima revolt failed (enwiki; WorldStatesmen c. 1802)', '1802年已在位，得姆哈里人支持；穆廷希马之叛失败（英文维基；WorldStatesmen作约1802年）', CH, sp=FL, ep=UN)
chk(ROZ, 'R016022', 1825, 1825, DP, 'WorldStatesmen c. 1825 only; enwiki names the Dyembeu title-holder as Chirisamhuru\'s rival', '仅见WorldStatesmen约1825年；英文维基称德延贝乌称号持有者为奇里萨姆胡鲁之对手', CH, sp=CA, ep=CA)
chk(ROZ, 'R016023', 1828, 1835, PB, 'Won the kingship against the Dyembeu with the help of the Dyembeu\'s sons; killed by Nyamazana\'s Ngoni c. 1835 (enwiki; WorldStatesmen 1828–1836)', '借德延贝乌诸子之助胜德延贝乌而得位；约1835年为尼亚马扎纳之恩戈尼人所杀（英文维基；WorldStatesmen作1828—1836年）', CH, ep=CA)
chk(ROZ, 'R016024', 1838, 1857, PB, 'Son of Chirisamhuru; recognised as Changamire by the Mutinhima house and the Portuguese; defeated by the Ndebele and fled to the Mavangwe Hills (1857), surrendered 1866 (WorldStatesmen; enwiki)', '奇里萨姆胡鲁之子；为穆廷希马家族与葡人承认为昌加米雷；为恩德贝莱人所败而逃往马万圭山（1857年），1866年投降（WorldStatesmen；英文维基）', CH)

# --- Barue: van Dokkum's list (enwiki) against the narrative of enwiki and van Dokkum's chapters (no WorldStatesmen list)
VD = (' (van Dokkum\'s list in enwiki)', '（英文维基所载范多库姆之表）')
for en, zh, s, e, sp, ep, cert, nen, nzh, role in [
        ('Gunguru', '贡古鲁', 1757, 1762, CA, CA, PB, 'Katsvaganyidze; defeated the Portuguese-backed Mutukunya, granted Sena some land (first reign)', '卡茨瓦甘伊泽；击败葡人支持之穆图昆亚，割地予塞纳（第一次在位）', 'monarch'),
        ('Mutukunya', '穆图昆亚', 1762, 1767, CA, YR, DP, 'Took the kingship c. 1762 and granted more land to the Portuguese; defeated by Gunguru (1767)', '约1762年夺位并再割地予葡人；1767年为贡古鲁所败', 'monarch'),
        ('Gunguru', '贡古鲁', 1767, 1770, YR, YR, PB, 'Second reign; retook the lands, closed the Manyika road and fought the Portuguese (1767–1768), keeping the lands', '第二次在位；收回土地，封锁马尼卡之路并与葡人交战（1767—1768年），保有其地', 'monarch'),
        ('Gange', '甘格', '', 1795, UN, CA, PB, 'Ganye; reported Makombe c. 1790, succeeded by Sazua in 1794/5', '甘耶；约1790年见载为马孔贝，1794/5年由萨祖阿继位', 'monarch'),
        ('Sazua', '萨祖阿', 1795, '', CA, UN, PB, 'Received payments from the Portuguese of Sena for passage (kuruva)', '收受塞纳葡人之通行费（库鲁瓦）', 'monarch'),
        ('Nyamawanu', '尼亚马瓦努', 1811, '', FL, UN, DP, 'Nyamaranu; c. 1811, in the first of the succession wars', '尼亚马拉努；约1811年，处于首次继承战争中', 'monarch'),
        ('Chimbatata', '钦巴塔塔', 1811, '', FL, UN, DP, 'c. 1811, his rival in the succession war', '约1811年，继承战争中之对手', 'rival_claimant'),
        ('Mocuzucuto', '莫库祖库托', 1818, '', FL, UN, DP, 'Muzucutto; c. 1818', '穆祖库托；约1818年', 'monarch'),
        ('Capanga', '卡潘加', 1820, '', FL, UN, DP, 'Kapanga; c. 1820', '卡潘加；约1820年', 'monarch'),
        ('Sazua II', '萨祖阿二世', 1822, '', FL, UN, DP, 'c. 1822', '约1822年', 'monarch'),
        ('Bingo', '宾戈', 1826, '', FL, UN, DP, 'c. 1826; the kingship then lay vacant until c. 1830 amid drought, famine and locusts', '约1826年；此后王位空缺至约1830年，时有旱灾、饥荒与蝗灾', 'monarch'),
        ('Inhamaguada', '尼亚马瓜达', 1830, '', FL, UN, DP, 'c. 1830; blocked the Manyika road when the Portuguese stopped their payments (1833)', '约1830年；葡人停付贡款时封锁马尼卡之路（1833年）', 'monarch'),
        ('Chibudu', '奇布杜', 1844, 1853, FL, CA, DP, 'Cibudu; c. 1844, supported by Portuguese settlers and the Gaza prince Mzila; defeated by Chipapata c. 1853', '奇布杜；约1844年，得葡萄牙移民与加扎王子姆齐拉支持；约1853年为奇帕帕塔所败', 'monarch'),
        ('Chipapata', '奇帕帕塔', 1853, 1881, CA, CA, PB, 'Kabudu Kagoro of tradition (van Dokkum); fought the da Cruz (1853) and de Sousa (c. 1869), signed trade agreements (1874); died 1880/1', '传说中之卡布杜·卡戈罗（范多库姆）；与达克鲁斯家族（1853年）及德·索萨（约1869年）交战，签订贸易协定（1874年）；1880/1年卒', 'monarch'),
        ('Kanga', '坎加', 1892, 1893, CA, CA, PB, 'Hanga, Nyaupare, son of Chipapata; first reign after Gouveia\'s death', '汉加，尼亚乌帕雷，奇帕帕塔之子；古韦亚死后第一次在位', 'monarch'),
        ('Samacande', '萨马坎德', 1893, 1895, CA, CA, DP, 'Samakande; c. 1893–1894/5', '萨马坎德；约1893—1894/5年', 'monarch'),
        ('Kanga', '坎加', 1895, 1902, CA, YR, PB, 'Second reign; armed the Zambezi rebels; the Makombe Hanga whom Coutinho defeated (1902)', '第二次在位；以武器援助赞比西反叛者；1902年为库蒂尼奥所败之马孔贝汉加', 'monarch'),
        ('Chipitura', '奇皮图拉', 1895, 1898, CA, YR, DP, 'Chivembe, son of Chibudu; claimed the kingship 1894/5–1898 against Kanga', '奇文贝，奇布杜之子；1894/5—1898年与坎加争位', 'rival_claimant'),
        ('Cassiche', '卡西切', 1898, 1900, YR, YR, DP, 'Karici; of the Chibudu line, against Kanga', '卡里奇；奇布杜一系，与坎加对立', 'rival_claimant'),
        ('Cavunda', '卡文达', 1900, 1902, YR, YR, DP, 'Cabvunda; of the Chibudu line, against Kanga', '卡布文达；奇布杜一系，与坎加对立', 'rival_claimant')]:
    add(BAR, en, zh, s, e, cert, nen + VD[0], nzh + VD[1], MK, sp=sp, ep=ep, role=role)

# --- Teve: the Sachiteves named in Portuguese records (enwiki after Mudenge); no dated list
for en, zh, s, nen, nzh in [
        ('Nyamunda', '尼亚蒙达', 1515, 'Son of Bandahuma; fought Mutapa for Manyika, conquered Madanda and set a brother over it as Sedanda, and campaigned for the Sofala route from c. 1515 (enwiki, Mudenge)',
         '班达胡马之子；为马尼卡与穆塔帕交战，征服马丹达并以其弟为塞丹达治之，约1515年起为索法拉商路征战（英文维基，穆登格）'),
        ('Chipute', '奇普特', 1561, 'The Sachiteve whose alleged alliance with Silveira was used against the Jesuit at Negomo\'s court (1561) (enwiki)', '1561年内戈莫宫廷中被指与西尔韦拉结盟之萨奇特韦，以此构陷该耶稣会士（英文维基）')]:
    add(TEV, en, zh, s, '', PB, nen, nzh, SC, sp=FL, ep=UN)

# --- Massangano: the da Cruz heads named in Newitt, Livingstone and the Portuguese records
add(MSG, 'Joaquim José da Cruz', '若阿金·若泽·达克鲁斯', 1849, '', PB, 'Nhaude; took the prazo of Massangano by lease (1849), defeated Chissaka of Makanga outside the walls (1853) and fought the Portuguese with Kataruza\'s help (1853–1855); died in the 1850s (Newitt; enwiki "Mutapa Empire")',
    '尼亚乌德；租得马桑加诺普拉佐（1849年），于城下击败马坎加之奇萨卡（1853年），借卡塔鲁扎之助与葡人交战（1853—1855年）；19世纪50年代卒（纽伊特；英文维基《穆塔帕帝国》）', PS, ep=UN, alt_name_en='Nhaude', alt_name_zh='尼亚乌德')
add(MSG, 'António Vicente da Cruz', '安东尼奥·维森特·达克鲁斯', 1858, '', PB, 'Bonga, son of Nhaude, ruling by 1858 (Livingstone); destroyed the expeditions of 1867–1869 and fought to 1875; died after a treaty with Portugal (Newitt; the USP thesis on the war against Bonga, 1867–1889)',
    '邦加，尼亚乌德之子，1858年已在位（利文斯敦）；摧毁1867—1869年之远征军并抗战至1875年；与葡萄牙订约后卒（纽伊特；圣保罗大学关于征讨邦加之战1867—1889年之论文）', PS, sp=FL, ep=UN, alt_name_en='Bonga', alt_name_zh='邦加')

# ------------------------------------------------------------------ 4. attributes (§7): dated rows (split at gaps, V10)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
def spans_of(pid_):
    return [(int(s['start']), int(s['end']), s['start_precision'], s['end_precision']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))]
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
AT = {
    MAP: [('language', 'lang.kalanga', 'predominant', 'An early form of Shona, likely Kalanga (enwiki)', '早期绍纳语，或为卡兰加语（英文维基）', DP),
          ('religion', 'rel.shona_religion', 'official', 'Sacred kingship and rainmaking on the hill', '神圣王权与山顶祈雨', DP),
          ('ethnic_group', 'eth.kalanga', 'ruling', 'Leopard\'s Kopje people, ancestors of the Kalanga', '豹子岩文化之民，卡兰加人之祖先', DP)],
    GZM: [('language', 'lang.shona', 'predominant', 'Proto-Karanga (south-central Shona)', '原始卡兰加语（中南部绍纳语）', PB),
          ('religion', 'rel.shona_religion', 'official', 'Royal ancestors, Mwari and the soapstone bird shrines', '王室祖先、姆瓦里与皂石鸟神祠', PB),
          ('ethnic_group', 'eth.shona', 'ruling', 'The Karanga Shona', '卡兰加绍纳人', PB)],
    BUT: [('language', 'lang.kalanga', 'predominant', 'Kalanga (western Shona)', '卡兰加语（西部绍纳语）', CT),
          ('religion', 'rel.shona_religion', 'official', 'The mambo\'s mhondoro and the shumba nlume shrines', '马姆博之姆洪多罗与舒姆巴恩卢梅神祠', PB),
          ('ethnic_group', 'eth.kalanga', 'ruling', 'The Torwa dynasty of the soko totem among the Kalanga', '卡兰加人中索科图腾之托尔瓦王朝', CT)],
    MUT: [('language', 'lang.shona', 'predominant', 'Shona (Korekore and Karanga)', '绍纳语（科雷科雷与卡兰加方言）', CT),
          ('religion', 'rel.shona_religion', 'official', 'The mhondoro spirit mediums and the Dzivaguru–Karuva cult', '姆洪多罗灵媒与济瓦古鲁—卡鲁瓦崇拜', CT),
          ('ethnic_group', 'eth.shona', 'ruling', 'The Nzou Samanyanga dynasty among the Shona, Tavara and Tonga', '绍纳、塔瓦拉与通加人中之恩佐·萨曼扬加王朝', CT)],
    ROZ: [('language', 'lang.kalanga', 'predominant', 'Kalanga, adopted by the Rozvi with their own "r"', '卡兰加语，罗兹维人采用而保留其“r”音', PB),
          ('religion', 'rel.shona_religion', 'official', 'Mwari and the Rozvi mhondoro; the Nerwande and Mavudzi priestly houses', '姆瓦里与罗兹维之姆洪多罗；内尔万德与马武齐祭司家族', PB),
          ('ethnic_group', 'eth.shona', 'ruling', 'The Changamire dynasty of the moyo totem (Rozvi Shona)', '莫约图腾之昌加米雷王朝（罗兹维绍纳人）', PB),
          ('ethnic_group', 'eth.kalanga', 'majority', 'The Kalanga of former Butua, the majority', '旧布图阿之卡兰加人，占多数', DP)],
    BAR: [('language', 'lang.sena', 'predominant', 'The Barwe (Tonga) speech of its subjects, adopted by the dynasty', '王朝所采用之臣民巴尔韦（通加）语', PB),
          ('religion', 'rel.shona_religion', 'official', 'Shona religion kept by the dynasty; the mhondoro mediums of Mount Guru', '王朝保留之绍纳宗教；古鲁山之姆洪多罗灵媒', PB),
          ('ethnic_group', 'eth.shona', 'ruling', 'The Karanga dynasty of the pig (nguruve) totem', '猪（恩古鲁韦）图腾之卡兰加王朝', PB)],
    TEV: [('language', 'lang.shona', 'predominant', 'Shona (Ndau)', '绍纳语（恩道方言）', PB),
          ('religion', 'rel.shona_religion', 'official', 'Shona religion and royal ancestors', '绍纳宗教与王室祖先', PB),
          ('ethnic_group', 'eth.shona', 'ruling', 'A branch of the Mutapa dynasty among the Teve (Ndau)', '特韦（恩道）人中穆塔帕王朝之一支', PB)],
    MSG: [('language', 'lang.sena', 'predominant', 'Sena and the mixed speech of the chikunda (Portuguese at the court)', '塞纳语与奇昆达之混合语（宫廷用葡萄牙语）', PB),
          ('religion', 'rel.african_traditional', 'predominant', 'African cults patronised by the family beside nominal Catholicism', '家族所奉之非洲崇拜，兼名义上之天主教', DP)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
for pid_, nen, nzh in [(MAP, 'Sacred king on the rainmaking hill (archaeology)', '祈雨山上之神圣国王（考古）'),
                       (GZM, 'Mambo with a designated brother or sister and tributary rulers (archaeology)', '马姆博与指定之兄弟或姐妹及纳贡之统治者（考古）'),
                       (BUT, 'Torwa mambos with councillors and about fourteen royal chiefs', '托尔瓦马姆博与谋臣及约十四位王族酋长'),
                       (MUT, 'Mwenemutapas chosen by collateral succession among royal houses, with the Nengomasha, Mukomohasha and the royal wives\' houses', '诸王室间以旁系继承择立之姆韦内穆塔帕，设内恩戈马沙、穆科莫哈沙及诸王妃家'),
                       (ROZ, 'Changamire mambos with the dale of the makulukoto councillors and installed chiefs', '昌加米雷马姆博与马库卢科托谋臣之议事会及所立之酋长'),
                       (BAR, 'Makombes chosen among royal houses with the Kabudu Kagoro medium and the hereditary Mukomowasha', '诸王室间择立之马孔贝，有卡布杜·卡戈罗灵媒与世袭之穆科莫瓦沙'),
                       (TEV, 'Sachiteves of a branch of the Mutapa house', '穆塔帕王室一支之萨奇特韦'),
                       (MSG, 'Hereditary lords of the da Cruz house with the council of pandes and chikunda captains', '达克鲁斯家族之世袭领主，有潘德议事会与奇昆达将领')]:
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(MAP, 'capital', 'place.mapungubwe_hill', 'seat', 1220, 1300, 'Mapungubwe Hill (enwiki)', '马蓬古布韦山（英文维基）', cert=PB, sp=CA, ep=CA)
A(GZM, 'capital', 'place.great_zimbabwe', 'seat', 1250, 1450, 'Great Zimbabwe (enwiki)', '大津巴布韦（英文维基）', cert=PB, sp=CA, ep=CA)
A(BUT, 'capital', 'place.khami', 'seat', 1425, 1644, 'Khami, whose Hill Complex burned in the civil war; the mambo had several residences in the Matopos (enwiki)', '卡米，其山丘建筑群毁于内战；马姆博于马托波斯有数处居所（英文维基）', cert=PB, sp=CA)
A(MUT, 'capital', 'place.zvongombe', 'seat', 1430, 1629, 'Zvongombe on the Zambezi escarpment, one of the early zimbabwes; capitals moved within Dande and the Musengezi area (enwiki)', '赞比西断崖之兹冯戈姆贝，早期王宫之一；都城于丹德与穆森盖齐一带迁移（英文维基）', cert=DP, sp=CA)
A(ROZ, 'capital', 'place.danamombe', 'seat', 1683, 1835, 'Danamombe (Dhlo-Dhlo); the mambo may have used Naletale, and Manyanga at the end (enwiki)', '达纳蒙贝（德洛-德洛）；马姆博或亦用纳莱塔莱，末期或在曼扬加（英文维基）', cert=PB, sp=CA, ep=CA)
A(BAR, 'capital', 'place.mbombona', 'seat', 1853, 1881, 'Mbombona near Mount Demera, the 19th-century capital (enwiki); Missongue in 1902', '德梅拉山附近之姆邦博纳，19世纪之都（英文维基）；1902年为米松圭', cert=DP, sp=CA, ep=CA)
A(MSG, 'capital', 'place.massangano_zambezi', 'seat', 1849, 1888, 'The aringa of Massangano at the Luenha–Zambezi junction', '卢恩哈河与赞比西河汇流处之马桑加诺寨堡', cert=CT)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MAP, 'alternative', 'Mapungubwe', '马蓬古布韦', 1220, 1300, 'After the site; the original name is unknown (T-C2)', '以遗址名之；原名不详（T-C2）'),
        (GZM, 'alternative', 'Zimbabwe state', '津巴布韦国', 1250, 1450, 'The archaeological name of the state', '该国之考古名称'),
        (BUT, 'alternative', 'Butwa', '布特瓦', 1425, 1683, 'enwiki', '英文维基'),
        (MUT, 'alternative', 'Mwenemutapa', '姆韦内穆塔帕', 1430, 1760, 'The royal title applied to the kingdom', '以王号称其国'),
        (ROZ, 'alternative', 'Changamire state', '昌加米雷国', 1683, 1857, 'After the dynastic title (Beach)', '以王朝称号名之（比奇）'),
        (ROZ, 'alternative', 'Vurozvi', '武罗兹维', 1683, 1857, 'enwiki', '英文维基'),
        (BAR, 'alternative', 'Barwe', '巴尔韦', 1608, 1902, 'enwiki', '英文维基'),
        (TEV, 'alternative', 'Uteve', '乌特韦', 1500, 1610, 'enwiki', '英文维基'),
        (TEV, 'alternative', 'Quiteve', '基特韦', 1500, 1610, 'The Portuguese name, after the royal title', '葡语名称，源自王号'),
        (MSG, 'alternative', 'Bonga\'s state', '邦加之国', 1858, 1888, 'After its best-known head', '以其最著名之首领名之')]:
    for a_, b_, _, _ in spans_of(pid_):
        if a_ <= e and s <= b_:
            d.add_name(pid_, typ, en, zh, start=max(s, a_), end=min(e, b_), source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
MEAS = {
    MAP: [(30, 1250, 'enwiki: the state likely covered 30,000 km²', '英文维基：国土或约三万平方公里', 0.05, 1250, 'a capital of about 5,000 by 1250 (enwiki)', '1250年都城约五千人（英文维基）')],
    GZM: [(50, 1350, 'enwiki: about 50,000 km²', '英文维基：约五万平方公里', 0.15, 1350, 'a capital of about 10,000 (enwiki)', '都城约一万人（英文维基）')],
    BUT: [(90, 1470, 'the Torwa kingdom between the Gweru and the Motloutse', '圭洛河至莫特卢策河之间之托尔瓦王国', 0.3, 1470, *NF),
          (120, 1550, 'about fourteen provinces of some 100 km across (enwiki)', '约十四省，各径约百公里（英文维基）', 0.4, 1550, *NF),
          (90, 1660, 'the kingdom after the civil war', '内战后之王国', 0.35, 1660, *NF)],
    MUT: [(150, 1470, 'the northern plateau from Dande to the Ruenya, with vassal kingdoms not counted', '自丹德至鲁恩亚河之北部高原，附庸诸国不计', 0.6, 1470, *NF),
          (120, 1492, 'the empire under Changamire I, Guruuswa included', '昌加米雷一世时之帝国，含古鲁斯瓦', 0.5, 1492, *NF),
          (200, 1540, 'the plateau north of Guruuswa and the Zambezi valley', '古鲁斯瓦以北之高原与赞比西河谷', 0.8, 1540, *NF),
          (160, 1610, 'without Barue and Manyika after Matuzianhe\'s revolt', '马图济安赫之乱后不含巴鲁埃与马尼卡', 0.7, 1610, *NF),
          (85, 1675, 'the core after the epidemics; Barue and Manyika as vassals not counted', '疫病后之核心；附庸巴鲁埃与马尼卡不计', 0.4, 1675, 'over half the people may have died (Mudenge)', '或逾半数人口死亡（穆登格）'),
          (40, 1740, 'Dande and Chidima in the Zambezi valley', '赞比西河谷之丹德与奇迪马', 0.15, 1740, *NF)],
    ROZ: [(150, 1690, 'Butua and the south-west plateau', '布图阿与西南高原', 0.5, 1690, *NF),
          (250, 1750, 'the core with its Kalanga and Shona tributaries', '核心连同卡兰加与绍纳纳贡者', 0.8, 1750, *NF),
          (200, 1815, 'after the Tswana and Karanga migrations', '茨瓦纳与卡兰加人迁入之后', 0.7, 1815, *NF),
          (60, 1845, 'the royal houses under Ndebele rule and Tohwechipi\'s followers', '恩德贝莱人统治下之诸王室与托赫韦奇皮之追随者', 0.15, 1845, *NF)],
    BAR: [(22, 1650, 'van Dokkum: about 22,000 km² in the mid-17th century (enwiki)', '范多库姆：17世纪中叶约二万二千平方公里（英文维基）', 0.1, 1650, *NF),
          (20, 1790, 'the kingdom with its Tonga vassals', '王国连同其通加附庸', 0.1, 1790, 'V29: checked (the population is the same estimate as in the first phase)', 'V29：已核对（人口与第一阶段同一估计）'),
          (18, 1860, 'after the Gaza raids', '加扎袭掠之后', 0.08, 1860, *NF),
          (17, 1898, 'the kingdom contested between the royal lines', '诸王系争夺之王国', 0.07, 1898, *NF)],
    TEV: [(40, 1540, 'Uteve between the plateau and Sofala, with Madanda not counted', '高原与索法拉之间之乌特韦，马丹达不计', 0.2, 1540, *NF)],
    MSG: [(8, 1858, 'the prazos and chieftaincies around Massangano', '马桑加诺周边之普拉佐与酋长领地', 0.04, 1858, *NF),
          (10, 1870, 'the da Cruz lands from the Luenha to the Zambezi gorges', '自卢恩哈河至赞比西峡谷之达克鲁斯领地', 0.05, 1870, *NF)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v, asrc=SRC[pid_]); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
ST_, EN_, PH_ = 'start', 'end', 'phase'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
CAx = dict(start_precision=CA, end_precision=CA)
ev('Changamire\'s usurpation in Mutapa', '昌加米雷篡夺穆塔帕', 'evt.succession', 1490, 1494, [(MUT, 'affected', PH_), (BUT, 'party', PH_)],
   'Changamire I, a Torwa governor ordered to a poison trial, killed Mwenemutapa Mukombero and 21 of his sons and took the kingship with Butua\'s backing (c. 1490); Mukombero\'s son Chikuyo returned with an army and killed him (c. 1494), while Guruuswa stayed loyal to Changamire II.',
   '托尔瓦家族之总督昌加米雷一世被令受毒审，遂杀姆韦内穆塔帕穆孔贝罗及其二十一子，借布图阿之支持夺位（约1490年）；穆孔贝罗之子奇库约率军归来杀之（约1494年），古鲁斯瓦则仍忠于昌加米雷二世。',
   X2(SRC[MUT], BTW), certainty=DP, **CAx)
ev('Barreto\'s expedition to Mutapa', '巴雷托远征穆塔帕', 'evt.invasion', 1571, 1573, [(MUT, 'affected', ''), (POR, 'party', '')],
   'Francisco Barreto\'s army, sent to avenge Silveira and seize the gold, went up the Zambezi to Sena (1571), fought the Samungazi Tonga with Negomo\'s approval and returned empty-handed; his successor Vasco Homem marched through Uteve to Manyika and his force was destroyed at Chikova.',
   '弗朗西斯科·巴雷托之军为西尔韦拉复仇并夺取黄金，溯赞比西河至塞纳（1571年），经内戈莫同意攻萨蒙加齐通加人，空手而归；其继任者瓦斯科·奥梅姆经乌特韦进至马尼卡，其军于奇科瓦覆没。',
   X2(SRC[MUT], TVW), start_precision=YR, end_precision=CA)
ev('Barue\'s independence from Mutapa', '巴鲁埃脱离穆塔帕', 'evt.independence', 1608, 1608, [(BAR, 'party', ST_), (MUT, 'affected', '')],
   'Barue stopped paying tribute to the exiled Mwenemutapa Gatsi Rusere; his army, weakened by the Samungazi Tonga on the way, was forced to retreat, and Barue gained its independence (1608).',
   '巴鲁埃停止向流亡之姆韦内穆塔帕加齐·鲁塞雷纳贡；其军途中为萨蒙加齐通加人所削弱，被迫撤退，巴鲁埃遂得独立（1608年）。', X2(BRSRC, SRC[MUT]))
ev('Portuguese installation of Mavhura', '葡萄牙扶立马武拉', 'evt.invasion', 1629, 1629, [(MUT, 'affected', EN_), (POR, 'party', '')],
   'A Portuguese army of mainly African soldiers from Tete and Sena defeated Mwenemutapa Kapararidze at Masapa and took his zimbabwe (1629); the strongest Portuguese faction made his uncle Mavhura king, who signed terms of vassalage: Portuguese suzerainty, the expulsion of the Muslims, the Captain of Masapa at his court to be consulted on war and peace, open mines and a gold payment every three years.',
   '以太特与塞纳之非洲士兵为主之葡萄牙军于马萨帕击败姆韦内穆塔帕卡帕拉里泽并攻取其王宫（1629年）；葡人最强之一派立其叔马武拉为王，马武拉签订附庸条款：承认葡萄牙宗主权，驱逐穆斯林，马萨帕长官驻其宫廷并参与战和之议，开放矿山并每三年缴纳黄金。', SRC[MUT], certainty=CT)
ev('Butua civil war and Portuguese restoration', '布图阿内战与葡萄牙人助其复位', 'evt.civil_war', 1644, 1644, [(BUT, 'affected', PH_), (POR, 'party', '')],
   'The mambo of Butua, driven into exile in Manyika by his brother and the Mwenye traders, was restored by a Portuguese prazo-holder and his army (1644); the soldiers left at the capital withdrew after the prazo-holder was killed, and Khami\'s Hill Complex was burned and abandoned.',
   '布图阿马姆博为其弟与姆韦涅商人逐往马尼卡，葡萄牙普拉佐持有者率军使之复位（1644年）；普拉佐持有者被杀后留驻都城之士兵撤离，卡米山丘建筑群焚毁而弃。', BTW, start_precision=YR, end_precision=YR)
ev('Battle of Maungwe', '马翁圭之战', 'evt.battle', 1683, 1683, [(ROZ, 'party', ST_), (MUT, 'party', ''), (POR, 'party', '')],
   'Changamire Dombo\'s forces decisively defeated the army of the Portuguese governor of Mozambique in Maungwe and then the army Mwenemutapa Mukombwe sent against him (c. 1683); Dombo then turned south-west to conquer Butua.',
   '昌加米雷·东博之军于马翁圭大败葡萄牙莫桑比克总督之军，继败姆韦内穆塔帕穆孔布韦所遣之军（约1683年）；东博随即转向西南征服布图阿。', X2(SRC[ROZ], SRC[MUT]), certainty=PB, **CAx)
ev('Rozvi conquest of Butua', '罗兹维征服布图阿', 'evt.invasion', 1683, 1683, [(BUT, 'affected', EN_), (ROZ, 'party', '')],
   'Changamire Dombo and his followers moved from the north-east into Butua, whose mambo had lost Portuguese support and failed to bring rain, defeated the Torwa ruler Chibundule (c. 1683) and made Butua the base of the Changamire state at Danamombe.',
   '昌加米雷·东博率众自东北进入布图阿，其马姆博失去葡人支持且祈雨无效，东博击败托尔瓦统治者奇本杜莱（约1683年），以布图阿为达纳蒙贝昌加米雷国家之根据地。', X2(SRC[ROZ], BTW), certainty=PB, **CAx)
ev('Sack of Dambarare', '丹巴拉雷之劫', 'evt.invasion', 1693, 1693, [(ROZ, 'party', ''), (POR, 'affected', '')],
   'Changamire Dombo\'s army attacked the Portuguese feira of Dambarare, killed its inhabitants and burned its church (1693); every feira on the plateau except those in Manyika was abandoned and the traders fled to Tete.',
   '昌加米雷·东博之军攻葡萄牙丹巴拉雷集市，杀其居民并焚其教堂（1693年）；高原上除马尼卡外之集市尽弃，商人逃往太特。', X2(SRC[ROZ], SRC[MUT]), certainty=CT)
ev('Portuguese installation of Mhande', '葡萄牙扶立姆汉德', 'evt.succession', 1694, 1694, [(MUT, 'affected', EN_), (POR, 'party', '')],
   'After Mukombwe\'s brother Nyakunembire took the throne with Dombo\'s backing, the Portuguese and the indebted settlers of Tete joined Mukombwe\'s Christian son Mhande, drove Nyakunembire to Dombo and had Mhande declared mwenemutapa (1694).',
   '穆孔布韦之弟尼亚库内姆比雷借东博之支持即位后，葡萄牙人与负债之太特移民联合穆孔布韦之基督徒子姆汉德，逐尼亚库内姆比雷投东博，并宣布姆汉德为姆韦内穆塔帕（1694年）。', SRC[MUT])
ev('Rozvi installation of Samutumbu', '罗兹维扶立萨穆通布', 'evt.invasion', 1712, 1712, [(MUT, 'affected', ''), (ROZ, 'party', '')],
   'With the Changamire\'s army, Samutumbu Nyamhandu killed Mwenemutapa Boroma Dangwarangwa and some Portuguese in battle (c. 1712); the Changamire placed a Rozvi official in his zimbabwe and imposed conditions of vassalage until c. 1720.',
   '萨穆通布·尼亚姆汉杜偕昌加米雷之军于战中杀姆韦内穆塔帕博罗马·当瓦朗瓦及若干葡人（约1712年）；昌加米雷置罗兹维官员于其王宫并定附庸之约，至约1720年。', X2(SRC[MUT], SRC[ROZ]), certainty=PB, **CAx)
ev('Fall of Debwe Mupunzagutu', '德布韦·穆蓬扎古图之死', 'evt.assassination', 1760, 1760, [(MUT, 'affected', EN_)],
   'Mwenemutapa Debwe Mupunzagutu was murdered by his brother Zindove (c. 1760); the state broke into principalities, Dande seceded under Dewere, who killed Zindove, and the Nyamhandu and Boroma houses fought over the remnant in Chidima.',
   '姆韦内穆塔帕德布韦·穆蓬扎古图为其弟津多韦所杀（约1760年）；国家分裂为诸侯国，丹德于德韦雷治下分离并杀津多韦，尼亚姆汉杜与博罗马两家争夺奇迪马之残余。', SRC[MUT], certainty=PB, **CAx)
ev('Gunguru\'s war with the Portuguese', '贡古鲁与葡萄牙人之战', 'evt.war', 1767, 1768, [(BAR, 'party', ''), (POR, 'party', '')],
   'Makombe Gunguru retook the lands granted to the Portuguese of Sena and blocked the Manyika road (c. 1767); the Portuguese burned Chetenda, Barue\'s neighbours rallied to him, and the peace of 1768 left him the disputed lands.',
   '马孔贝贡古鲁收回割予塞纳葡人之地并封锁马尼卡之路（约1767年）；葡人焚切滕达，巴鲁埃之邻邦纷纷附之，1768年之和约使其保有争议之地。', BRSRC, start_precision=CA, end_precision=YR)
ev('Drought and civil wars in the Rozvi state', '罗兹维国家之旱灾与内战', 'evt.civil_war', 1795, 1808, [(ROZ, 'affected', PH_)],
   'A severe drought (1795–1800), in which Changamire Rupandamananga was said to have let his people starve, set off civil wars that lasted until at least 1808 (Mudenge; Beach placed the collapse in the 1830s instead).',
   '严重旱灾（1795—1800年）中据称昌加米雷鲁潘达马南加坐视其民饿死，引发至少延至1808年之内战（穆登格；比奇则将崩溃置于19世纪30年代）。', SRC[ROZ], certainty=DP, start_precision=YR, end_precision=CA)
ev('Nyamazana\'s attack on Danamombe', '尼亚马扎纳攻达纳蒙贝', 'evt.invasion', 1835, 1835, [(ROZ, 'affected', PH_)],
   'The Ngoni of the warrior-queen Nyamazana overwhelmed the Rozvi at Danamombe (c. 1835); Changamire Chirisamhuru fled towards Manyanga and was killed on the way, leaving the state without a head.',
   '女战士尼亚马扎纳之恩戈尼人于达纳蒙贝击溃罗兹维人（约1835年）；昌加米雷奇里萨姆胡鲁逃往曼扬加，途中被杀，国家遂无首。', SRC[ROZ], certainty=PB, **CAx)
ev('Maseko invasion of Barue', '马塞科人入侵巴鲁埃', 'evt.invasion', 1838, 1838, [(BAR, 'affected', PH_), (MAS_NG, 'party', '')],
   'The Maseko Ngoni, fleeing the Mfecane, invaded Barue (1838); in the 1840s Barue fell under Soshangane\'s Gaza, whose armies raided it heavily and took tribute in the 1840s and 1850s.',
   '逃避姆菲卡尼之马塞科恩戈尼人入侵巴鲁埃（1838年）；19世纪40年代巴鲁埃归索尚加内之加扎，其军大肆袭掠并于19世纪40—50年代征收贡赋。', BRSRC)
ev('Ndebele conquest of the Rozvi houses', '恩德贝莱人征服罗兹维诸王室', 'evt.invasion', 1839, 1840, [(ROZ, 'affected', ''), (NDE, 'party', '')],
   'Mzilikazi\'s Ndebele, settled north of the Limpopo, defeated the Mutinhima house, after which the other Rozvi royal houses submitted one by one, paying tribute in young men and receiving cattle (1839–1840).',
   '姆济利卡齐之恩德贝莱人定居林波波河以北后击败穆廷希马家族，其余罗兹维王室相继臣服，以青年男子为贡而受牛（1839—1840年）。', X2(SRC[ROZ], BCH), certainty=PB, start_precision=CA, end_precision=CA)
ev('Flight of Tohwechipi', '托赫韦奇皮之出逃', 'evt.invasion', 1857, 1857, [(ROZ, 'affected', EN_), (NDE, 'party', '')],
   'After years of raids on the Ndebele, Changamire Tohwechipi was defeated and fled to the Mavangwe Hills on the upper Save (1857), where he held out until he surrendered after a long siege (1866).',
   '多年袭掠恩德贝莱人之后，昌加米雷托赫韦奇皮兵败，逃往萨韦河上游之马万圭山（1857年），据守至长期围困后投降（1866年）。', X2(SRC[ROZ], WSZ))
ev('Gouveia\'s occupation of Barue', '古韦亚占领巴鲁埃', 'evt.invasion', 1881, 1883, [(BAR, 'affected', EN_), (POR, 'party', '')],
   'After Makombe Chipapata\'s death (1880/1), Manuel António de Sousa (Gouveia), Portugal\'s captain-major of Manica, occupied Barue, appointed his own provincial chiefs and put down the risings of Chibudu\'s sons Mucaka and Chipitura (by 1883).',
   '马孔贝奇帕帕塔卒（1880/1年）后，葡萄牙之马尼卡总长官曼努埃尔·安东尼奥·德·索萨（古韦亚）占领巴鲁埃，自置各省酋长，并镇压奇布杜之子穆卡卡与奇皮图拉之乱（至1883年）。', X2(BRSRC, 'enwiki'), start_precision=CA, end_precision=YR)
ev('Death of Gouveia in Barue', '古韦亚死于巴鲁埃', 'evt.battle', 1892, 1892, [(BAR, 'party', ST_), (POR, 'affected', '')],
   'Manuel António de Sousa (Gouveia) was killed by the Barue while trying to reconquer the kingdom (1892), and Barue regained its independence under the rival Makombes.',
   '曼努埃尔·安东尼奥·德·索萨（古韦亚）于再征巴鲁埃时为巴鲁埃人所杀（1892年），巴鲁埃于对立诸马孔贝治下复得独立。', X2(BRSRC, VDK), certainty=PB)
ev('Portuguese conquest of Barue', '葡萄牙征服巴鲁埃', 'evt.invasion', 1902, 1902, [(BAR, 'affected', EN_), (POR, 'party', '')],
   'João de Azevedo Coutinho led about 1,000 Portuguese soldiers and 15,000 sipaios against Barue (July–October 1902); they took Tambara and the Tonga vassals, then the capital Missongue, and annexed Barue to Mozambique.',
   '若昂·德·阿泽维多·库蒂尼奥率约一千葡萄牙士兵与一万五千名西帕约攻巴鲁埃（1902年7—10月）；先取坦巴拉与通加附庸，再取都城米松圭，将巴鲁埃并入莫桑比克。', BRSRC, wikidata='Q133892235', certainty=CT)
ev('Teve\'s independence from Mutapa', '特韦脱离穆塔帕', 'evt.independence', 1500, 1500, [(TEV, 'party', ST_), (MUT, 'affected', '')],
   'The Sachiteve of Uteve, a branch of the Mutapa house, gradually became independent with the help of Changamire II (early 16th century) and set his younger brother over Madanda as the first Sedanda.',
   '穆塔帕王室一支之乌特韦萨奇特韦借昌加米雷二世之助逐渐独立（16世纪初），并以其幼弟治马丹达为首任塞丹达。', TVSRC, certainty=DP, start_precision=CA, end_precision=CA)
ev('Portuguese installation of a Sachiteve', '葡萄牙扶立萨奇特韦', 'evt.succession', 1610, 1610, [(TEV, 'affected', EN_), (POR, 'party', '')],
   'Early in the 17th century the Portuguese supported a candidate to the kingship of Uteve, who reportedly supplanted the rightful ruler and paid tribute to them (the year is not known; c. 1610).',
   '17世纪初葡萄牙人支持一候选人争乌特韦王位，据称其取代正统之君并向葡人纳贡（确年不详；约1610年）。', TVSRC, certainty=DP, start_precision=CA, end_precision=CA)
ev('Battle of Massangano (1853)', '马桑加诺之战（1853年）', 'evt.battle', 1853, 1853, [(MSG, 'party', '')],
   'Chissaka, head of the Pereira of Makanga, and his allies were defeated by the da Cruz outside the walls of Massangano (1853); the Portuguese who fought the da Cruz in 1853–1855 lost many soldiers to Kataruza\'s army as they retreated.',
   '马坎加佩雷拉家族之首奇萨卡及其盟友于马桑加诺城下为达克鲁斯家族所败（1853年）；1853—1855年与达克鲁斯家族交战之葡军撤退时多为卡塔鲁扎之军所杀。', X2(NWT, SRC[MUT]))
ev('Portuguese expeditions against Bonga', '葡萄牙远征邦加', 'evt.war', 1867, 1875, [(MSG, 'party', PH_), (POR, 'party', '')],
   'The Portuguese sent four expeditions against Bonga of Massangano in 1867–1875; the da Cruz destroyed those of 1867–1869, and the stronghold held until the expeditions of 1887–1888 (nine in all).',
   '1867—1875年葡萄牙四次远征马桑加诺之邦加；达克鲁斯家族摧毁1867—1869年诸军，其堡坚守至1887—1888年之远征（前后共九次）。', X2(NWT, ZMB), start_precision=YR, end_precision=YR)
ev('Fall of Massangano', '马桑加诺陷落', 'evt.siege', 1888, 1888, [(MSG, 'affected', EN_), (POR, 'party', '')],
   'After Andrada occupied Massangano without a fight late in 1887, the da Cruz returned and joined the Pereiras\' resistance; Governor-General Castilho took and burned the da Cruz stronghold in November 1888.',
   '安德拉达于1887年末不战而据马桑加诺后，达克鲁斯家族复归并加入佩雷拉家族之抵抗；1888年11月总督卡斯蒂略攻取并焚毁达克鲁斯之堡。', X2(NWT, ZMB), certainty=CT)

# ------------------------------------------------------------------ 8. records (exclusions.csv): C007, C016, the Chidima remnant (D4 a, D7 a, D8 a) and X1458 (D9 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.south_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S336)', reason_zh=rzh + '（S336）'))
X('Mutapa remnant in Chidima (c. 1760–1902)', '奇迪马之穆塔帕残余（约1760—1902年）', 1760, 1902, CA, YR, 'filter', MUT, X2(W, MTW, WMN, BCH),
  'Below F3 under R1 a (S336 D4 a). After Debwe Mupunzagutu\'s murder (c. 1760) Dande seceded and the Nyamhandu and Boroma houses fought over '
  'Chidima in the Zambezi valley; its mambos (WorldStatesmen: Cangara II 1803 … Dzuda 1870–1887, Chioko to 1902) were Shona chiefs among '
  'hundreds on and below the plateau. Kataruza was "a chief of no great power" (Livingstone) whose minor chiefs were practically independent, '
  'so no chiefdom was held as a dependant for about 25 years; Chifombo\'s war on the Portuguese general (1807) and Kandeya\'s and Dzuda\'s '
  'alliance with Massangano were their own wars. The Portuguese attacked in 1884 and annexed Chidima in 1885. Under R1 b, or D4 b, it would '
  'continue the Mutapa Empire to 1884',
  '依R1 a未达F3（S336 D4 a）。德布韦·穆蓬扎古图被杀（约1760年）后丹德分离，尼亚姆汉杜与博罗马两家争夺赞比西河谷之奇迪马；其马姆博（WorldStatesmen：坎加拉二世1803年……祖达1870—1887年，'
  '奇奥科至1902年）为高原上下数百绍纳酋长之一。卡塔鲁扎“无甚权势”（利文斯敦），其下小酋长实际自主，故未以任何酋邦为附庸约25年；奇富姆巴攻葡萄牙将军之战（1807年）与坎德亚及祖达'
  '同马桑加诺之结盟皆为其自身之战。葡萄牙人1884年进攻，1885年吞并奇迪马。依R1 b或D4 b则延续穆塔帕帝国至1884年')
X('Manyika kingdom (c. 1500–1890)', '马尼卡王国（约1500—1890年）', 1500, 1890, CA, YR, 'filter', MUT, X2(W, TVW, BHL, WMN, BCH),
  'Tested (S322 C021; S335 C007; S336 D8 a). The gold kingdom of the Chikanga was founded c. 1500 as a Mutapa vassal under a prince of Barue; it '
  'broke free in the early 17th century, but a Portuguese captain conquered it in 1632 and it accepted Mukombwe\'s suzerainty; in 1695 Dombo '
  'conquered it and installed the first Mutasa (V1). From the mid-18th century it defied both the Changamire and the Portuguese (Bhila), and its '
  'chikangas are dated from 1795 in the Portuguese records (WorldStatesmen: Inhamutota 1813–1818 … Mutasa Tendayi 1870–1902), so it would pass '
  'I4; but under R1 a the Shona chiefdoms need F3, and no source read shows Manyika holding other chiefdoms as dependants for about 25 years '
  '(Maungwe and Barue attacked it; it paid tribute to the Gaza). The BSAC and Portugal partitioned it in 1890. Under R1 b or D8 b it would be '
  'added for c. 1750–1890',
  '已检验（S322 C021；S335 C007；S336 D8 a）。奇坎加之产金王国约1500年以巴鲁埃王子为穆塔帕附庸而建；17世纪初脱离，然1632年为葡萄牙一将所征服，并承认穆孔布韦之宗主权；1695年东博征服之并'
  '立首位穆塔萨（V1）。18世纪中叶起其抗拒昌加米雷与葡萄牙人（比拉），其奇坎加自1795年见于葡萄牙记载（WorldStatesmen：尼亚穆托塔1813—1818年……穆塔萨·腾代伊1870—1902年），故可过I4；'
  '然依R1 a绍纳酋邦须符合F3，所读资料未见马尼卡以他酋邦为附庸约25年（马翁圭与巴鲁埃曾攻之；其向加扎纳贡）。1890年英国南非公司与葡萄牙瓜分之。依R1 b或D8 b则增补约1750—1890年')
X('Danda (Madanda) of the Sedanda (16th–19th century)', '塞丹达之丹达（马丹达）（16—19世纪）', 1510, 1890, CE, CE, 'i4', TEV, X2(W, TVW, BCH),
  'Tested (S322 C021; S335 C007; S336 D8 a). Madanda, south of Uteve, was conquered by the Sachiteve, who set his younger brother over it as the '
  'first Sedanda (V1: an appanage of Teve); Mudenge lists Sedanda among the lands at times vassal to Mutapa, and dos Santos described the '
  'Sedanda\'s people. No record read names two successive Sedandas in their own time (I4); under R1 a its later chiefs would also need F3',
  '已检验（S322 C021；S335 C007；S336 D8 a）。乌特韦以南之马丹达为萨奇特韦所征服，以其幼弟为首任塞丹达治之（V1：特韦之封地）；穆登格列塞丹达为时为穆塔帕附庸之地，多斯桑托斯记述塞丹达之民。'
  '所读记载未见两位相继之塞丹达见于其当时（I4）；依R1 a其后之酋长亦须符合F3')
X('Reduced Uteve (c. 1695–c. 1835)', '削弱后之乌特韦（约1695—约1835年）', 1695, 1835, CA, CA, 'filter', TEV, X2(W, TVW),
  'Below F3 under R1 a (S336 D7 a). After the Portuguese coup against the Sachiteve failed in the 1690s, Uteve regained its sovereignty "in a '
  'reduced form", the north held as a settler\'s prazo since the 1640s; no source read shows it holding other chiefdoms as dependants in these '
  'years, and Nxaba\'s Ngoni installed a puppet in the 1830s. Under R1 b it would be tested as a second span of the Kingdom of Teve',
  '依R1 a未达F3（S336 D7 a）。17世纪90年代葡人对萨奇特韦之政变失败后，乌特韦复得“削弱后”之主权，北部自17世纪40年代为移民之普拉佐；所读资料未见其此间以他酋邦为附庸，19世纪30年代'
  '恩沙巴之恩戈尼人立傀儡。依R1 b则作为特韦王国之第二时段检验')
X('Shona dynasties of the plateau after the Rozvi (c. 1700–1897)', '罗兹维之后高原上之绍纳诸王朝（约1700—1897年）', 1700, 1897, CA, YR, 'filter', ROZ, X2(W, WSZ, BCH, RZW),
  'Below F3 under R1 a (S335 C016; S336). The Shona country held some hundreds of hereditary dynasties at once (234 chiefdoms in 1951; '
  'WorldStatesmen lists eight lines as examples: Bocha, Buhera, Govera from c. 1788, Maungwe from c. 1635, Mbire from c. 1740, Mhari from c. 1820, '
  'Nhowe from c. 1710, Shavasha from c. 1744, with mambos dated mostly from the 19th century); many were Rozvi tributaries or offshoots and '
  'some paid the Ndebele tribute. None held other dynasties as dependants for about 25 years in the sources read, except the Rozvi (in the '
  'data); Makoni\'s Maungwe, Mutasa\'s Manyika and the Mhari of Chivi are the strongest candidates under R1 b',
  '依R1 a未达F3（S335 C016；S336）。绍纳之地同时有数百世袭王朝（1951年有234个酋邦；WorldStatesmen举八系为例：博查、布赫拉、约1788年起之戈韦拉、约1635年起之马翁圭、约1740年起之姆比雷、约1820年'
  '起之姆哈里、约1710年起之恩霍韦、约1744年起之沙瓦沙，其马姆博多自19世纪方有年代）；多为罗兹维之纳贡者或支系，部分向恩德贝莱纳贡。除罗兹维（已在数据中）外，所读资料未见任一王朝以他王朝'
  '为附庸约25年；依R1 b则以马科尼之马翁圭、穆塔萨之马尼卡与奇维之姆哈里最有可能')
d.set_exclusion('X1458', source=X2(W, PZW, NWT, ZMB), outcome='i1', related_polity_id=MSG,
    name_en='Zambezi prazo states other than Massangano (the Pereira of Makanga, the Vas dos Anjos of Massingire, the houses of Kanyemba and Matakenya; c. 1840–1902)',
    name_zh='马桑加诺以外之赞比西普拉佐诸国（马坎加之佩雷拉、马辛吉雷之瓦斯·多斯·安若斯、坎耶姆巴与马塔肯亚诸家；约1840—1902年）',
    reason_en='Decided in G16 B1 under R3 a (S329 D7 a deferred it here; S335 C042; S336 D9 a). The Afro-Goan houses of the middle and lower '
              'Zambezi held Portuguese leases and offices beside African chieftaincies; R3 a counts the lease or captain-major\'s title as nominal '
              'only for a house that ruled by its own succession and made war on Portugal with its own armies for about 25 years. The da Cruz of '
              'Massangano did (1849–1888) and are added. The Pereira of Makanga (Choutama, d. 1849; Chissaka, beaten by the da Cruz in 1853) '
              '"knew how to pursue their aims under the Portuguese flag", made treaties with Portugal and leased northern Zambezia before their '
              'last chief Chinsinga was crushed in 1902, joining the war on Portugal only in 1888; the Vas dos Anjos of Massingire lost Shamo to '
              'the Portuguese and were annexed after their chief\'s deposition (1882; the rising of 1884); Kanyemba and Matakenya were raiders '
              'west of Zumbo under Portuguese commissions. None made war on Portugal for about 25 years: Portuguese officers (I1). Under D9 b '
              'Massangano would be recorded here too (S336)',
    reason_zh='于G16 B1依R3 a判定（S329 D7 a暂缓至此；S335 C042；S336 D9 a）。赞比西中下游之非果阿裔家族兼有葡萄牙租约与官职及非洲酋长之位；R3 a仅于家族以自身继承统治、以自有军队与葡萄牙'
              '交战约25年时视租约或总长官称号为名义。马桑加诺之达克鲁斯家族合此（1849—1888年），已增补。马坎加之佩雷拉家族（舒塔马，1849年卒；奇萨卡，1853年为达克鲁斯家族所败）“善于在葡萄牙'
              '旗帜下谋求其利”，与葡萄牙订约并租北赞比西亚，至1902年末代酋长钦辛加被灭，仅于1888年参与抗葡之战；马辛吉雷之瓦斯·多斯·安若斯家族失沙莫于葡人，其首领被废后遭吞并（1882年；'
              '1884年起事）；坎耶姆巴与马塔肯亚为持葡萄牙委任状于祖姆博以西袭掠者。无一与葡萄牙交战约25年：属葡萄牙官员（I1）。依D9 b则马桑加诺亦录于此（S336）',
    reason='S336 D9 a: deferred record decided under R3 a')

# ------------------------------------------------------------------ 9. administrations (W10): Portuguese Mozambique (A0747) already covers the Zambezi; none new

# ------------------------------------------------------------------ 10. flags (§7c): none attested

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TRAD = L('oral tradition only.', '仅有口述传说。')
ARCH = L('archaeology only.', '仅有考古证据。')
CATTLE = g('C', 'Cattle, sorghum and millet farming; tribute in kind.', '养牛与高粱粟耕作；实物贡赋。')
GOLDT = g('B', 'Gold and ivory exported through the Swahili coast.', '经斯瓦希里海岸输出黄金与象牙。')
IRON = g('C', 'Ironworking, copper and cotton weaving.', '冶铁、铜器与棉纺。')
STONE = g('B', 'Mortarless stone walling of royal enclosures.', '王室围场之无灰浆石墙。')
SPIRIT = g('C', 'Mhondoro mediums and royal ancestor cults.', '姆洪多罗灵媒与王室祖先崇拜。')
COLL = g('C', 'Collateral succession; frequent succession wars.', '旁系继承；继承之战频仍。')
TRIB = g('C', 'King with provincial chiefs and tributaries.', '国王与地方酋长及纳贡者。')
SLAV = g('D', 'Slave raiding by chikunda armies.', '奇昆达军队掠奴。')
RT = {
  MAP: [CC(GOLDT, ARCH, g('C', 'Sacred kingship; ritual hill; gold rhino figurine.', '神圣王权；祭祀之山；金犀牛像。'), IRON, ARCH, g('D', 'Rigid class divide between elite and commoners.', '精英与平民之间等级森严。'))],
  GZM: [CC(GOLDT, ARCH, g('B', 'Soapstone birds; the Great Enclosure as ritual centre.', '皂石鸟；作为祭祀中心之大围场。'), g('A', 'Largest dry-stone architecture of precolonial southern Africa.', '前殖民时代南部非洲最大之干砌石建筑。'),
            g('C', 'Tributary zimbabwes under a sacred mambo.', '神圣马姆博治下之纳贡小津巴布韦。'), g('D', 'Rigid three-tiered class structure.', '森严之三级等级结构。'))],
  BUT: [CC(g('B', 'Gold, cattle and copper; trade with Mutapa.', '黄金、牛与铜；与穆塔帕贸易。'), g('C', 'Backed Changamire I in Mutapa.', '支持穆塔帕之昌加米雷一世。'), SPIRIT, STONE, TRIB, ORDY),
        CC(g('B', 'The Portuguese "Mother of Gold".', '葡人所称之“黄金之母”。'), g('C', 'Wars with Mutapa to 1512.', '与穆塔帕交战至1512年。'), SPIRIT, STONE,
           g('C', 'About fourteen provinces under royal chiefs.', '约十四省由王族酋长治理。'), ORDY),
        CC(CATTLE, g('D', 'Civil war; restored by a prazo army.', '内战；借普拉佐军复位。'), SPIRIT, STONE, g('D', 'Mambo exiled and restored by outsiders.', '马姆博被逐后借外人复位。'), ORDY)],
  MUT: [CC(GOLDT, g('B', 'Matope\'s conquests of the Tavara and Tonga.', '马托佩征服塔瓦拉与通加人。'), TRAD, STONE, g('B', 'Vassal kings over Barue, Teve and Manyika.', '于巴鲁埃、特韦与马尼卡立附庸之王。'), ORDY),
        CC(GOLDT, g('C', 'Civil war of Changamire I.', '昌加米雷一世之内战。'), SPIRIT, STONE, g('D', 'Usurper killed the king and 21 sons.', '篡位者杀国王及其二十一子。'), ORDY),
        CC(g('B', 'Gold, ivory and the Swahili and Portuguese trade.', '黄金、象牙与斯瓦希里及葡萄牙贸易。'), g('B', 'Outlasted Barreto\'s expedition.', '挺过巴雷托之远征。'),
           g('B', 'Mhondoro and the Dzivaguru–Karuva cult; Silveira\'s mission.', '姆洪多罗与济瓦古鲁—卡鲁瓦崇拜；西尔韦拉之传教。'), STONE,
           g('B', 'Dare council and great officers of state.', '议事会与国家大员。'), ORDY),
        CC(g('C', 'Mines sold to the Portuguese; trade disrupted.', '矿山售予葡人；贸易受扰。'), g('C', 'Civil war; restored with Portuguese musketeers.', '内战；借葡萄牙火枪手复位。'), SPIRIT, IRON,
           g('D', 'Revolt of Matuzianhe; Barue and Manyika lost.', '马图济安赫之乱；失巴鲁埃与马尼卡。'), ORDY),
        CC(g('D', 'Epidemics, locusts and abandoned fields.', '疫病、蝗灾与荒废之田。'), g('C', 'Fought the Portuguese; beaten by Dombo.', '与葡人交战；为东博所败。'), SPIRIT, IRON,
           g('C', 'Barue and Manyika recovered as vassals.', '复以巴鲁埃与马尼卡为附庸。'), g('D', 'Over half the people may have died.', '或逾半数人口死亡。')),
        CC(g('C', 'Ivory and the Zumbo trade in the Zambezi valley.', '赞比西河谷之象牙与祖姆博贸易。'), g('C', 'Vanyai companies; wars on the prazos.', '瓦尼艾武士连；攻普拉佐之战。'), SPIRIT, IRON,
           g('D', 'Confederal state; two houses alternating by force.', '联合体国家；两家以武力交替。'), ORDY)],
  ROZ: [CC(CATTLE, g('A', 'Expelled the Portuguese; conquered Butua and Manyika.', '逐葡人；征服布图阿与马尼卡。'), SPIRIT, STONE, g('B', 'Installed chiefs and took tribute widely.', '册立酋长并广征贡赋。'), ORDY),
        CC(g('B', 'Cattle loans and the Zumbo gold trade.', '牛借贷制与祖姆博黄金贸易。'), g('B', 'Feared army; installed a mwenemutapa (1712).', '令人畏惧之军队；为穆塔帕立王（1712年）。'), SPIRIT, STONE,
           g('C', 'Dale council; tributaries of fluctuating loyalty.', '议事会；忠诚不定之纳贡者。'), ORDY),
        CC(g('C', 'Droughts of 1795–1800 and 1824–1829.', '1795—1800与1824—1829年之旱灾。'), g('C', 'Repelled the first Nguni invaders.', '击退最早之恩古尼入侵者。'), SPIRIT, STONE,
           g('D', 'Civil wars and the Mutinhima revolt.', '内战与穆廷希马之叛。'), g('D', 'Famine; the people left to starve.', '饥荒；民众被弃而饿死。')),
        CC(g('D', 'Herds taken by the Ngoni and Ndebele.', '牛群为恩戈尼与恩德贝莱人所夺。'), g('D', 'Defeated by Nyamazana and the Ndebele.', '为尼亚马扎纳与恩德贝莱人所败。'), SPIRIT, IRON,
           g('D', 'Headless state; houses submitted one by one.', '无首之国；诸王室相继臣服。'), ORDY)],
  BAR: [CC(g('C', 'Honey, wax and ivory; the Sena–Manyika road.', '蜂蜜、蜂蜡与象牙；塞纳至马尼卡之路。'), g('C', 'Repulsed Gatsi Rusere; held off the prazos.', '击退加齐·鲁塞雷；抵御普拉佐。'), TRAD, IRON, TRIB, ORDY),
        CC(g('C', 'Kuruva payments from Sena; iron hoe currency.', '塞纳所付之通行费；铁锄货币。'), g('C', 'War with the Portuguese (1767–1768).', '与葡人之战（1767—1768年）。'), SPIRIT, IRON, COLL, ORDY),
        CC(g('D', 'Gaza raids, drought and famine.', '加扎袭掠、旱灾与饥荒。'), g('C', 'Wars with the da Cruz and de Sousa.', '与达克鲁斯家族及德·索萨之战。'), SPIRIT, IRON, COLL, ORDY),
        CC(g('C', 'Arms trade with the Zambezi rebels.', '与赞比西反叛者之军火贸易。'), g('B', 'Aringas, firearms and artillery; anti-Portuguese coalition.', '寨堡、火器与火炮；抗葡联盟。'), SPIRIT, g('C', 'Aringa forts with guns.', '配备火炮之寨堡。'),
           g('D', 'Rival Makombes contested the throne.', '对立之马孔贝争夺王位。'), ORDY)],
  TEV: [CC(g('C', 'Trade between Sofala and Manyika.', '索法拉与马尼卡间之贸易。'), g('C', 'Wars with Mutapa into the 1540s.', '与穆塔帕交战至16世纪40年代。'), SPIRIT, IRON, g('C', 'Sachiteve with the Sedanda as dependant.', '萨奇特韦以塞丹达为附庸。'), ORDY)],
  MSG: [CC(g('C', 'Ivory and slaves from the Zambezi valley.', '赞比西河谷之象牙与奴隶。'), g('B', 'Chikunda regiments; beat Makanga and the Portuguese.', '奇昆达兵团；败马坎加与葡人。'), L('mixed Afro-Goan and African court.', '非果阿与非洲混合之宫廷。'),
            g('B', 'Large aringa with European firearms.', '配备欧洲火器之大型寨堡。'), g('C', 'Hereditary lords checked by the pandes.', '受潘德制约之世袭领主。'), SLAV),
        CC(g('C', 'Ivory and slave trade under blockade.', '封锁下之象牙与奴隶贸易。'), g('B', 'Destroyed four expeditions (1867–1875).', '摧毁四次远征（1867—1875年）。'), L('mixed Afro-Goan and African court.', '非果阿与非洲混合之宫廷。'),
            g('B', 'Aringa 1,300 m long; breech-loaders.', '长1300米之寨堡；后膛枪。'), g('D', 'Family quarrels and dethronings.', '家族内争与废立。'), SLAV)]}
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
for pid_ in NEWP:
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'spans:', [(s['start'], s['end']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))],
          'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS)
