"""S263 — S3-G11-B11: Venice, Pisa and the Sardinian judicates (standards v1.58; S250 screening R1 b, batch plan B11).
Treats the Republic of Venice (P00297), the Republic of Pisa (P00441) and the four judicates of Sardinia (Cagliari P00458, Gallura P00459,
Logudoro P00466, Arborea P00484); tests the Second Pisan Republic (1494–1509), which the screening did not list, and records the Byzantine
province of Venetia, the Visconti lordship of Pisa, the commune of Sassari, the Marquisate of Oristano and Enzo's royal title.
Every legacy ruler row (186) checked against the enwiki lists ("List of doges of Venice", "Judge of Cagliari/Gallura/Logudoro/Arborea" with
the reign articles) and itwiki ("Governanti della Repubblica di Pisa"), with Britannica, the Musei Civici di Venezia list of doges, the
Gregory VII letter database (Tübingen), Sardegna Cultura and the Sardinian studies named in the sources; re-phasing, dated attributes,
codes, per-phase measures, events, the flag check, relations, two personal unions, administrations (W10), records, crosswalk (Cliopatria
v0.21, cloned 2026-11-22) and ratings (rubric v2.1; the rubric anchor P00297-02 kept with its anchor grades).
PROPOSED 2026-11-22 (S263). Report notes/sessions/2026-11-22-S263-G11-B11.md. Template: changes/S262_G11_B10b.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Pisa's start: 'a' 1081 (Henry IV's diploma recognised the consuls; the marquis of Tuscany had been excluded), nominal start c. 1000 |
     'b' keep c. 1000 (the Pisan wars of 1005–1063 as the commune's own).
  D2 Pisa's interruptions: 'a' gaps 1327–1329 (Louis IV's occupation and Castruccio Castracani's lordship) and 1399–1405 (the Visconti), a last
     span 1405–1406 (the commune restored under Giovanni Gambacorta until the Florentine conquest) | 'b' one span 1081–1399 (1327–1329 a phase
     note; 1405–1406 recorded i3).
  D3 The Second Pisan Republic (1494–1509): 'a' added as a new polity (§3.3: 88 years after 1406), restoration_of Pisa | 'b' recorded i5_v3
     (kept alive by French, Venetian and Milanese help).
  D4 Venice's government type: 'a' elective monarchy 726–1172 (the dukes; the annual magistri militum 737–742 an oligarchic interval), oligarchic
     republic from 1172 (the Great Council; Britannica: the doge lost his monarchic character) | 'b' oligarchic republic throughout (phases as a).
  D5 The judicates' starts: 'a' each from its first judge attested in a contemporary document (Cagliari c. 1058, Gallura and Logudoro c. 1065,
     Arborea c. 1060), traditional starts c. 1015–1020 in the notes | 'b' keep c. 1020, c. 1020, c. 1028, c. 1060 with the legacy first judges.
  D6 Arborea under Aragon 1323–1353: 'a' a vassal phase (Ph2 d; Hugh II held the judicate as a fief of the Crown of Aragon) | 'b' no phase
     (homage read as nominal).
  D7 Pisa's ruler rows: 'a' the lords and captains who held personal power (1284–1406); the collegial consuls and annual podestà not entered |
     'b' also the podestà of 1190–1254 and 1283–1292 from itwiki's incomplete list.

Run from the repo root:  python changes/S263_G11_B11.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S263')
DATE = '2026-11-22'
W, IT, CLIO = 'enwiki', 'itwiki', 'cliopatria'
SE = 'reg.south_europe'
VEN, PIS, CAG, GAL, LOG, ARB = 'P00297', 'P00441', 'P00458', 'P00459', 'P00466', 'P00484'
BYZ, HRE, FLO, MIL, ARAC, GEN, AUS, CYP, OTT = 'P00176', 'P00338', 'P00509', 'P00685', 'P00539', 'P00502', 'P00726', 'P00548', 'P00621'
TAG = ('S3-G11-B11 (S263): ', 'S3-G11-B11（S263）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI, FL, UN = 'exact', 'circa', 'floruit', 'unknown'
MON, HOS, REG, EFF = 'monarch', 'head_of_state', 'regent', 'effective_ruler'
DOGE, JUDGE, SIG, RGT = 'title.doge', 'title.judge', 'title.signore', 'title.regent_shezheng'

# ------------------------------------------------------------------ sources (2026-11-22)
S = dict(
    ITW=('itwiki', 'Italian Wikipedia (it.wikipedia.org), articles read through the API', 'https://it.wikipedia.org/',
         'Read (S263): Repubblica di Pisa, Governanti della Repubblica di Pisa (consuls 1081–1189, podestà 1190–1254 and 1283–1318; the later years left blank), Seconda Repubblica Pisana.'),
    BR_VEN=('britannica_venice', 'Encyclopaedia Britannica, "Venice: History" (the early period; the commune), "Italy: Venice in the 14th century", "Contarini family" and "Domenico Flabanico" (britannica.com; read through search extracts, S263)', 'https://www.britannica.com/place/Venice/History',
            'A Franco-Byzantine treaty of 814 guaranteed Venice independence from the Western Empire without confirming effective dependence on Byzantium; by 840–841 the doge negotiated international agreements in his own name; in the commune the doge lost his monarchic character and the Great Council took over the powers of the state; February 1297 the Great Council enlarged (the "serrata" spread over a century); Flabanico 1032–42; Domenico Contarini 1043–70; Andrea Contarini doge 1368–1382.'),
    MUVE=('muve_doges', 'Fondazione Musei Civici di Venezia, "Il Doge / The Doge" (visitmuve.it, 2020 leaflet; read through a search extract, S263)', 'https://www.visitmuve.it/wp-content/uploads/2025/10/IL-DOGE-ITA-ENG-2020.pdf',
          'The doges\' list of the Doge\'s Palace: Pietro Orseolo II 991–1008, Ottone Orseolo 1008–1026, Pietro Centranico 1026–1032, Domenico Fabiano (Flabanico) 1032–1042, Marco Corner 1365–1368, Andrea Contarini 1368–1382.'),
    BR_PIS=('britannica_pisa', 'Encyclopaedia Britannica, "Pisa" and "Gherardesca family" (britannica.com; read through search extracts, S263)', 'https://www.britannica.com/place/Pisa-Italy',
            'Internal factional struggles brought the Florentine occupation of Pisa in 1406; when the French invaded in 1494 Pisa reasserted its independence and sustained wars and sieges until Florence reconquered it in 1509. Gherardesca: Gaddo overthrew the tyrant Uguccione della Faggiuola in 1316 and governed until his death (1320); Ranieri followed; Fazio (d. 1340/41) led the rising against Castruccio Castracani and was elected captain; his son Ranieri (d. 1347) succeeded him as lord of Pisa.'),
    SNS=('sns_pisa_1494', 'Scuola Normale Superiore, "Piazza dei Cavalieri: Early Modern Period" (piazzadeicavalieri.sns.it; read through a search extract, S263)', 'https://piazzadeicavalieri.sns.it/en/the-piazza-over-the-centuries/historical-periods/early-modern-period/',
         'In 1494 Pisa recovered the independence it had forfeited in 1406 by the Florentine conquest; in 1509 Florence regained its territories and Pisa, after a tenacious resistance, capitulated.'),
    UNIPI=('unipi_gambacorta', 'A. Poloni and others on Pietro Gambacorta, in "Il soggiorno di Caterina da Siena a Pisa nel 1375" (arpi.unipi.it; read through a search extract, S263)', 'https://arpi.unipi.it/retrieve/2f0b0ac0-1eba-429e-804b-582e119db9b9/',
           'Pietro Gambacorta, signore of Pisa, invited Catherine of Siena to the city in 1375; studies of his lordship by Cecilia Iannella and Alma Poloni.'),
    G7=('g7ldb_1073', 'Gregory VII Letter Database (Universität Tübingen), Registrum I, 29 (Caspar\'s edition; JL 4800) (read through a search extract, S263)', 'https://publikationen.uni-tuebingen.de/xmlui/static/html/EXTERN/G7LDB/l108.html',
        'Capua, 14 October 1073: Gregory VII to Mariano Turrensi, Orzocco Arborensi, item Orzocco Caralitano, Constantino Callurensi, iudicibus Sardiniae; Registrum VIII, 10 (5 October 1080) to Orzocco, iudex of Cagliari.'),
    SERRA=('serra_libellus', 'P. B. Serra, on the Libellus Judicum Turritanorum (iris.unica.it; read through a search extract, S263), citing Sanna 2001 and Serra 2015 on the Carta di Nicita', 'https://iris.unica.it/retrieve/b502ed70-2606-452c-9f1a-8b652f005d05/Serra%20Libellus.pdf',
           'The Libellus names as first judge of Torres one Andrea Tanca, never cited in the historical sources (an unreliable figure); the first historically attested judge of Torres was Barisone I, named in the Montecassino chronicle and in the donation of 1065 known as the Carta di Nicita.'),
    SCULT=('sardegnacultura_giudicati', 'Regione Autonoma della Sardegna, Sardegna Cultura, "I giudicati come regni" (sardegnacultura.it; read with the web fetch tool, S263)', 'https://www.sardegnacultura.it/en/articles/i-giudicati-come-regni',
           'Cagliari: earlier judges known from Greek inscriptions; the first judge of the Lacon-Gunale house Mariano-Salusio (before 1058). Torres: Barisone I documented in 1065; his sons founded the Lacon-Gunale house of Torres and the Lacon-Zori house of Arborea. Gallura: Manfredi; the court under direct Pisan control from 1050; the Visconti from the marriage of Lamberto and Elena (1207).'),
    OPED=('openedition_giudicati', 'Sardinian Giudicati chapter, CIDEHUS (books.openedition.org/cidehus/18425; read through a search extract, S263)', 'https://books.openedition.org/cidehus/18425',
          'Orzoccus-Torchitorius I, "Arzo rex et iudex kalaritanus", in a document issued in 1066 to the Abbey of Montecassino entitled himself Rex Sardiniae de Loco Callaro.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC_V = ';'.join((W, BR_VEN, MUVE))
SRC_P = ';'.join((W, IT, BR_PIS))
SRC_J = ';'.join((W, G7, SCULT))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-22)
def g_(x):
    return f'{float(x):g}'
for id_, en, zh, nen, nzh, gen in [
        ('title.magister_militum', 'Magister militum', '军事长官', 'The annual "master of soldiers" who replaced the doge of Venice in 737/738–742', '737/738—742年取代威尼斯总督之年任“军事长官”', 'n'),
        ('title.podesta', 'Podestà', '督政官', 'The chief magistrate of an Italian commune, usually a foreigner appointed for a year (Pisa from 1190)', '意大利公社之首席长官，通常为任期一年之外来者（比萨自1190年）', 'n'),
        ('title.captain_of_the_people', 'Captain of the People', '人民长官', 'Capitano del popolo, the head of the popular government of an Italian commune', '意大利公社平民政府之首领', 'n')]:
    d.add_term('titles', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gen, source=W)
d.add_term('languages', id='lang.sardinian', en='Sardinian', zh='撒丁语', parent='lang.romance', level='language', iso639_3='srd', glottocode='sard1257', wikidata='Q33976',
           note_en='The language of the judicates\' charters, condaghes and the Carta de Logu (1392)', note_zh='裁判官国之特许状、财产册与《地方法典》（1392年）所用之语言', source=W)
d.add_term('languages', id='lang.venetian', en='Venetian', zh='威尼斯语', parent='lang.romance', level='language', iso639_3='vec', glottocode='vene1258', wikidata='Q32724',
           note_en='The spoken language of Venice and its lagoon, used in the Republic\'s records beside Latin and later Tuscan Italian', note_zh='威尼斯及其潟湖之口语，与拉丁语及后来之托斯卡纳意大利语并用于共和国文书', source=W)
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.heraclea', 'Heraclea (Cittanova)', '赫拉克利亚（新城）', 'Civitas Nova Heracliana in the northern lagoon, seat of the first doges; the API point is the comune of Eraclea, near the site', '北潟湖之赫拉克利亚新城，首任诸总督之驻地；API坐标为遗址附近之埃拉克莱亚市镇', 'Eraclea', '埃拉克莱亚', 'ITA', '45.58333333', '12.68333333', 'Q47986'),
        ('place.malamocco', 'Malamocco', '马拉莫科', 'Metamauco on the Lido, seat of the doges 742–811', '利多岛上之梅塔毛科，742—811年总督驻地', 'Malamocco, Venice', '威尼斯马拉莫科', 'ITA', '45.3717', '12.3383', 'Q1886727'),
        ('place.tharros', 'Tharros', '塔罗斯', 'The first seat of the judges of Arborea, abandoned for Oristano about 1070', '阿尔博雷亚裁判官最初之驻地，约1070年弃之迁往奥里斯塔诺', 'Tharros (Cabras)', '塔罗斯（卡布拉斯）', 'ITA', '39.8733', '8.43972', 'Q736689'),
        ('place.sassari', 'Sassari', '萨萨里', 'Free commune from the 13th century; William of Narbonne\'s base after 1410', '13世纪起之自由公社；1410年后纳博讷之威廉之据点', 'Sassari', '萨萨里', 'ITA', '40.725', '8.55861111', 'Q13629'),
        ('place.sanluri', 'Sanluri', '桑卢里', 'Where Martin of Sicily defeated the army of Arborea (30 June 1409)', '西西里之马丁击败阿尔博雷亚军之地（1409年6月30日）', 'Sanluri', '桑卢里', 'ITA', '39.56666667', '8.9', 'Q13656')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(VEN, source=SRC_V, enwiki='Republic of Venice', wikidata='Q4948', present_day_codes='ITA;HRV;SVN;MNE;ALB;GRC;CYP')
d.set_polity(PIS, source=SRC_P, enwiki='Republic of Pisa', wikidata='Q1365493', founder_en='', founder_zh='')
d.set_polity(CAG, source=SRC_J, enwiki='Judicate of Cagliari', wikidata='Q2297073', founder_en='Torchitorio I', founder_zh='托尔基托里奥一世')
d.set_polity(GAL, source=SRC_J, enwiki='Judicate of Gallura', wikidata='Q2723760', founder_en='Constantine I', founder_zh='康斯坦丁一世')
d.set_polity(LOG, source=SRC_J, enwiki='Judicate of Logudoro', wikidata='Q1761381', founder_en='Barisone I', founder_zh='巴里索内一世')
d.set_polity(ARB, source=SRC_J, enwiki='Judicate of Arborea', wikidata='Q1241847')

d.set_span(VEN, 1, start=726, end=1797, start_precision=X, end_precision=X, certainty=C, source=SRC_V,
           note_en=TAG[0] + 'Counted from Orso Ipato (726), the first historically attested doge, chosen by the lagoon communities against the iconoclast emperor; '
           'Byzantine overlordship was nominal (I1), and the doge negotiated treaties in his own name by 840–841 (the Pactum Lotharii; Britannica). The annual '
           'magistri militum (737/738–742) are a phase. The doges ruled as elected dukes for life, often with sons as co-doges, until the commune of the twelfth '
           'century; from 1172 the Great Council chose the doge and held the powers of the state (D4 a). Ends with the abdication of Ludovico Manin and the '
           'Great Council before the French (12 May 1797); the Treaty of Campo Formio gave Venice to Austria (October 1797). '
           'Traditional (nominal) start: 697 (Paolo Lucio Anafesto, the first doge of the later chronicles, with Marcello Tegalliano, not accepted by modern scholars).',
           note_zh=TAG[1] + '自首位有史可证之总督奥尔索·伊帕托（726年）起算，彼为潟湖诸社群反对破坏圣像之皇帝而推举；拜占庭宗主权仅属名义（I1），至840—841年总督已以自身名义缔约'
           '（《洛泰尔协定》；不列颠百科）。年任军事长官时期（737/738—742年）为一阶段。总督为终身民选之公爵，常以其子为共治总督，至十二世纪公社形成；1172年起由大议会推选总督'
           '并执掌国家权力（D4 a）。1797年5月12日卢多维科·马宁与大议会于法军前逊位而止；《坎波福米奥条约》以威尼斯归奥地利（1797年10月）。'
           '传统（名义）起始：697年（后世编年史所称首任总督保罗·卢乔·安纳费斯托及马尔切洛·特加利亚诺，不为今人所采）。')

# Pisa (D1 a, D2 a)
d.set_span(PIS, 1, start=1081, end=1406, start_precision=X, end_precision=X, certainty=PR, source=SRC_P)
d.add_gap(PIS, last_year=1327, resume_year=1329, source=SRC_P, reason_en='Louis IV took Pisa (October 1327) and Castruccio Castracani ruled it as lord (1328); imperial vicars until the rising of June 1329 (D2 a)')
d.add_gap(PIS, last_year=1399, resume_year=1405, source=SRC_P, reason_en='sold to Gian Galeazzo Visconti (1399); a Visconti possession until the rising of 1405 (D2 a)')
NOM_P = ('Nominal start: c. 1000 (the Pisan wars against the Saracens of Reggio (1005), Sardinia (1015–1016) and Palermo (1063) were fought by a city still under the marquis of Tuscany).',
         '名义起始：约1000年（比萨对雷焦（1005年）、撒丁岛（1015—1016年）与巴勒莫（1063年）萨拉森人之战事，时该城仍属托斯卡纳边疆伯）。')
d.set_span(PIS, 1, start_precision=X, end_precision=X, certainty=PR, source=SRC_P,
           note_en=TAG[0] + 'The commune of Pisa, counted from Henry IV\'s diploma of 1081, which recognised the consuls and promised that no marquis would be named '
           'without Pisan consent: the marquis of Tuscany had already been excluded from power (D1 a; S250 R1 b, F2(b) maritime republics). Consuls to 1190, then '
           'podestà, the Popolo from 1254; the lordships of the Della Gherardesca counts from 1316. The span breaks when Louis IV took the city (October 1327) and '
           'made Castruccio Castracani its lord (D2 a). ' + NOM_P[0],
           note_zh=TAG[1] + '比萨公社，自亨利四世1081年之特许状起算，该状承认执政官并许诺未经比萨同意不任命边疆伯：托斯卡纳边疆伯此时已被排除于权力之外（D1 a；S250 R1 b，F2(b)海上共和国）。'
           '执政官至1190年，继以督政官，1254年起为平民政府；1316年起为德拉盖拉尔代斯卡诸伯之领主统治。路易四世取该城（1327年10月）并以卡斯特鲁乔·卡斯特拉卡尼为其领主时中断（D2 a）。' + NOM_P[1])
d.set_span(PIS, 2, start_precision=X, end_precision=X, certainty=PR, source=SRC_P,
           note_en='After a gap (1327–1329: Louis IV\'s occupation, Castruccio Castracani\'s lordship (1328) and the imperial vicars), the Pisans rose (June 1329) and '
           'restored the commune under Count Fazio della Gherardesca as captain (Britannica: he led the rising against Castruccio); the same commune and order '
           '(§3.3). The Gambacorta lordship and the Appiani signoria follow. Ends when Gherardo Appiani sold Pisa to Gian Galeazzo Visconti (13 February 1399).',
           note_zh='经中断（1327—1329年：路易四世占领、卡斯特鲁乔·卡斯特拉卡尼之领主统治（1328年）与帝国代理人）后，比萨人起事（1329年6月），以法乔·德拉盖拉尔代斯卡伯爵为长官恢复公社'
           '（不列颠百科：彼领导反卡斯特鲁乔之起事）；同一公社与秩序（§3.3）。其后为甘巴科尔塔家族领主统治与阿皮亚尼家族领主国。1399年2月13日杰拉尔多·阿皮亚尼将比萨售予吉安·加莱亚佐·维斯孔蒂而止。')
d.set_span(PIS, 3, start_precision=X, end_precision=X, certainty=PR, source=SRC_P + ';' + BR_PIS,
           note_en='After a gap (1399–1405: the city and contado sold to Gian Galeazzo Visconti; on his death (1402) the lordship of his illegitimate son Gabriele '
           'Maria, who sold it to Florence (1405)), the Pisans rose against the sale (July 1405), drove out the garrison and restored the commune under Giovanni '
           'Gambacorta, of the house that had led it to 1392 (§3.3: the same republic within 25 years). Ends with the Florentine conquest after a long siege '
           '(9 October 1406; Britannica).',
           note_zh='经中断（1399—1405年：城市及周边售予吉安·加莱亚佐·维斯孔蒂；其卒（1402年）后为其私生子加布里埃莱·马里亚之领地，后者售之于佛罗伦萨（1405年））后，比萨人反对出售而起事'
           '（1405年7月），逐驻军，以甘巴科尔塔家族之乔万尼·甘巴科尔塔恢复公社，该家族曾领导公社至1392年（§3.3：25年内恢复之同一共和国）。经长期围城，1406年10月9日为佛罗伦萨所征服而止（不列颠百科）。')

# Judicates (D5 a)
TRAD_J = ('Traditional (nominal) start: c. 1020 (the four judicates as reconstructed after the Pisan–Genoese expulsion of Mujahid, 1015–1016).',
          '传统（名义）起始：约1020年（比萨与热那亚驱逐穆贾希德（1015—1016年）后所重建之四裁判官国）。')
J_COMMON = ('One of the four judicates (giudicati), kingdoms formed as the Byzantine iudices of Sardinia came to rule on their own; its judge (iudex, judike) '
            'held royal power over a curatoriae-based state with its own coronae (assemblies), army and treaties. ',
            '撒丁岛四裁判官国之一，系拜占庭撒丁岛之法官自主统治后所成之王国；其裁判官（iudex，judike）于以库拉托里亚为基础之国家中握有王权，有自身之会议（corona）、军队与条约。')
d.set_span(CAG, 1, start=1058, end=1258, start_precision=CI, end_precision=X, certainty=PR, source=SRC_J + ';' + OPED,
           note_en=TAG[0] + J_COMMON[0] + 'Counted from its first judges attested in contemporary documents (D5 a): Marianus-Salusio I, first judge of the Lacon-Gunale '
           'house, before 1058 (Sardegna Cultura; earlier judges are known only from undated Greek inscriptions), and Orzocco-Torchitorio I, "rex et iudex '
           'kalaritanus" in his charter of 1066 to Montecassino and addressed by Gregory VII in 1073 and 1080. The Massa house of Pisa succeeded by the heiress '
           '(1188). Ends when Pisa, Arborea, Gallura and the Della Gherardesca took Santa Igia and partitioned the judicate (1258). ' + TRAD_J[0],
           note_zh=TAG[1] + J_COMMON[1] + '自同时代文献所见之首批裁判官起算（D5 a）：拉孔—古纳莱家族首位裁判官马里亚诺—萨卢西奥一世，1058年以前在位（撒丁文化网；更早之裁判官仅见于无纪年之希腊文铭文），'
           '及奥尔佐科—托尔基托里奥一世，1066年致蒙特卡西诺之特许状自称“卡利亚里国王与裁判官”，1073年与1080年格里高利七世致函于彼。马萨家族经女继承人承统（1188年）。'
           '比萨、阿尔博雷亚、加卢拉与德拉盖拉尔代斯卡家族攻取圣伊贾并瓜分裁判官国（1258年）而止。' + TRAD_J[1])
d.set_span(GAL, 1, start=1065, end=1288, start_precision=CI, end_precision=X, certainty=PR, source=SRC_J,
           note_en=TAG[0] + J_COMMON[0] + 'Counted from Constantine I (from about 1065), one of the four iudices Sardiniae of Gregory VII\'s letter of 14 October 1073 (D5 a); '
           'Manfred and Baldo (c. 1020–1065) are known only from later reconstruction, perhaps as Pisan governors, and are not entered (under D5 b the start '
           'stays c. 1020). Torchitorio de Zori (late 11th century) is the first native judge attested with certainty. Ruled by the Pisan Visconti through the '
           'heiress Elena from 1207 (§3.2). Ends when Pisa drove out Nino Visconti (1288) and annexed Gallura; he and his daughter Joanna remained titular judges. ' + TRAD_J[0],
           note_zh=TAG[1] + J_COMMON[1] + '自康斯坦丁一世（约1065年起）起算，彼为1073年10月14日格里高利七世致函之四位“撒丁岛裁判官”之一（D5 a）；曼弗雷德与巴尔多（约1020—1065年）仅见于后世重建，'
           '或为比萨所遣之总督，不予录入（依D5 b则起始仍为约1020年）。托尔基托里奥·德佐里（11世纪末）为首位确有记载之本土裁判官。1207年起经女继承人埃莱娜由比萨维斯孔蒂家族统治（§3.2）。'
           '比萨逐尼诺·维斯孔蒂（1288年）并吞并加卢拉而止；尼诺及其女乔万娜仍保名义上之裁判官称号。' + TRAD_J[1])
d.set_span(LOG, 1, start=1065, end=1259, start_precision=CI, end_precision=X, certainty=PR, source=SRC_J + ';' + SERRA,
           note_en=TAG[0] + J_COMMON[0] + 'The judicate of Torres or Logudoro, counted from Barisone I, its first judge historically attested, in the donation to '
           'Montecassino of 1065 (the Carta di Nicita; Serra) (D5 a); Gonario I and Comita (c. 1015–1060) rest on later genealogy, and Andrea Tanca of the '
           'thirteenth-century Libellus is never cited in the sources (Serra, after Sanna 2001). Capital at Ardara. Ends with the death of the heiress Adelasia '
           '(1259), when the Doria, Arborea and the commune of Sassari divided the judicate. ' + TRAD_J[0],
           note_zh=TAG[1] + J_COMMON[1] + '托雷斯或鲁古多罗裁判官国，自其首位有史可证之裁判官巴里索内一世起算，见于1065年致蒙特卡西诺之捐赠书（尼奇塔文书；塞拉）（D5 a）；贡纳里奥一世与科米塔'
           '（约1015—1060年）仅据后世谱系，十三世纪《托雷斯裁判官志》所载之安德烈亚·坦卡从未见于史料（塞拉，据桑纳2001年）。都于阿尔达拉。女继承人阿德拉西娅卒（1259年）、多里亚家族、'
           '阿尔博雷亚与萨萨里公社瓜分其地而止。' + TRAD_J[1])
d.set_span(ARB, 1, start=1060, end=1420, start_precision=CI, end_precision=X, certainty=PR, source=SRC_J,
           note_en=TAG[0] + J_COMMON[0] + 'Counted from Marianus I (c. 1060), son of Barisone I of Torres (Sardegna Cultura: the Lacon-Zori house of Arborea); his son '
           'Orzocorre I is attested by 1073 (Gregory VII) and moved the seat from Tharros to Oristano (c. 1070). Ruled by one house through the female lines of '
           'Bas (1185/1192), Doria (1383) and Narbonne (1407) (R2 v1.11). Held as a fief of the Crown of Aragon from 1323 until Marianus IV\'s war (1353; '
           'Ph2 d, D6 a). After the defeat at Sanluri (1409) and the surrender of Oristano (1410), William II of Narbonne held the north until he sold his '
           'rights to Aragon (1420): capital lost, territory held (§3.3a). ' + TRAD_J[0],
           note_zh=TAG[1] + J_COMMON[1] + '自马里亚诺一世（约1060年）起算，彼为托雷斯之巴里索内一世之子（撒丁文化网：阿尔博雷亚之拉孔—佐里家族）；其子奥尔佐科雷一世1073年已见记载（格里高利七世），'
           '约1070年自塔罗斯迁治奥里斯塔诺。经女系承统，历巴斯（1185/1192年）、多里亚（1383年）与纳博讷（1407年）诸支，仍为同一家族（R2 v1.11）。1323年起为阿拉贡联合王国之封地，至马里亚诺四世'
           '开战（1353年；Ph2 d，D6 a）。桑卢里之败（1409年）与奥里斯塔诺投降（1410年）后，纳博讷之威廉二世据守北部，至1420年将权利售予阿拉贡：失首都而保有领土（§3.3a）。' + TRAD_J[1])

# ------------------------------------------------------------------ 1b. add: the Second Pisan Republic (D3 a)
P2 = d.add_polity(fields=dict(name_en='Republic of Pisa', name_zh='比萨共和国', qualifier_en='Second Republic', qualifier_zh='第二共和国', region_id=SE,
                              present_day_codes='ITA', evidence_tier='A', wikidata='Q86668769', enwiki=''),
                  spans=[dict(start=1494, end=1509, start_precision=X, end_precision=X, certainty=PR, source=';'.join((IT, BR_PIS, SNS)),
                              note_en=TAG[0] + 'Tested (D3 a; not in the screening): when Charles VIII entered Pisa (9 November 1494) the Pisans drove out the Florentine '
                              'officials and set up a government of ten citizens, then a Signoria and councils; the republic held out against repeated Florentine sieges '
                              'for fifteen years with French, Venetian and Milanese help until Giovanni Gambacorta opened a gate to the Florentines (8 June 1509; '
                              'Britannica: Pisa "temporarily reasserted its independence"). A new polity, linked to the medieval republic by restoration_of (§3.3: 88 years '
                              'after 1406). Evidence tier A (I4 v1.24): first contemporary record 1494 (the Florentine and Pisan letters and Machiavelli\'s writings on Pisa).',
                              note_zh=TAG[1] + '已检验（D3 a；筛选未列）：查理八世入比萨（1494年11月9日）时，比萨人逐佛罗伦萨官员，设十人政府，继设执政团与议会；共和国在法国、威尼斯与米兰援助下抵御佛罗伦萨'
                              '屡次围攻十五年，至乔万尼·甘巴科尔塔开城门纳佛罗伦萨军（1509年6月8日；不列颠百科：比萨“暂时恢复独立”）。为新政体，以restoration_of与中世纪共和国相连（§3.3：距1406年88年）。'
                              '证据等级A（I4 v1.24）：最早同时代记载为1494年（佛罗伦萨与比萨之书信及马基雅维利论比萨之著述）。')],
                  phases=[P(1494, 1509, 'The siege of Pisa', '比萨之围',
                            'From the rising of 9 November 1494: a republic of the Signoria and councils at war with Florence, the French citadel bought back (1496), Venetian and Milanese aid, until the surrender of 8 June 1509.',
                            '自1494年11月9日起事起：执政团与议会之共和国与佛罗伦萨交战，赎回法国所据之城堡（1496年），得威尼斯与米兰之援，至1509年6月8日投降止。')],
                  ratings={}, source=';'.join((IT, BR_PIS, SNS)), reason_en='S263 D3 a: the Second Pisan Republic (1494–1509)')

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph2 at changes of government type, house and dependency, Ph3 and Ph4 elsewhere)
PH = {}
PH[VEN] = d.rephase(VEN, [
    P(726, 737, 'Orso Ipato at Heraclea', '赫拉克利亚之奥尔索·伊帕托',
      'From the election of Orso Ipato (726) against the iconoclast emperor: the first doge at Heraclea, until his murder in the civil strife of 737.',
      '自奥尔索·伊帕托当选（726年）以抗破坏圣像之皇帝起：赫拉克利亚之首任总督，至737年内乱中遇害止。'),
    P(737, 742, 'The magistri militum', '军事长官时期',
      'From the murder of Orso (737; Ph2 a): annual magistri militum in place of the doge, until the dogeship was restored for Orso\'s son Teodato (742).',
      '自奥尔索遇害（737年；Ph2 a）起：以年任军事长官代总督，至为奥尔索之子特奥达托恢复总督职（742年）止。'),
    P(742, 840, 'The dukes at Malamocco and Rialto', '马拉莫科与里亚尔托之公爵',
      'From Teodato\'s election and the move to Malamocco (742; Ph2 a): the Galbaio and Participazio doges, Pepin\'s attack (810), the move to Rialto (811) and the relics of St Mark (828), until the Pactum Lotharii (840).',
      '自特奥达托当选并迁治马拉莫科（742年；Ph2 a）起：加尔拜奥与帕尔蒂帕齐奥诸总督，丕平来攻（810年），迁治里亚尔托（811年）与圣马可遗骨（828年），至《洛泰尔协定》（840年）止。'),
    P(840, 976, 'From the Pactum Lotharii', '自《洛泰尔协定》起',
      'From the Pactum Lotharii (840; Ph3: treaties in the doge\'s own name): wars on the Narentines, the Participazio and Candiano doges, until the revolt that burned the ducal palace and killed Pietro IV Candiano (976).',
      '自《洛泰尔协定》（840年；Ph3：以总督自身名义缔约）起：对纳伦塔人之战，帕尔蒂帕齐奥与坎迪亚诺诸总督，至焚毁总督府、杀彼得罗四世·坎迪亚诺之起事（976年）止。'),
    P(976, 1082, 'The Orseolo and the Ducal Council', '奥尔塞奥洛家族与总督议会',
      'From the revolt of 976 (Ph3): Pietro II Orseolo\'s expedition to Dalmatia (1000), the fall of the Orseolo (1032) and the doges elected with councillors, until the Golden Bull of Alexios I (1082).',
      '自976年起事（Ph3）起：彼得罗二世·奥尔塞奥洛远征达尔马提亚（1000年），奥尔塞奥洛家族倒台（1032年）及与顾问共同当选之总督，至阿历克塞一世之金玺诏书（1082年）止。'),
    P(1082, 1172, 'From Alexios I\'s chrysobull', '自阿历克塞一世之金玺诏书起',
      'From the Golden Bull of Alexios I (1082; Ph3: tax-free trade in the Byzantine Empire): the Crusades and the Levantine quarters, the Commune Veneciarum (1143), until Vitale II Michiel\'s murder and the reform of 1172.',
      '自阿历克塞一世之金玺诏书（1082年；Ph3：于拜占庭帝国免税贸易）起：十字军与黎凡特商站，威尼斯公社（1143年），至维塔莱二世·米基耶尔遇害与1172年改革止。'),
    P(1172, 1205, 'The commune and the Fourth Crusade', '公社与第四次十字军',
      'From the reform of 1172 (Ph2 a: the Great Council elects the doge): the Peace of Venice (1177), Enrico Dandolo and the capture of Constantinople (1204), until Dandolo\'s death (1205).',
      '自1172年改革（Ph2 a：大议会推选总督）起：威尼斯和约（1177年），恩里科·丹多洛与攻取君士坦丁堡（1204年），至丹多洛卒（1205年）止。'),
    P(1205, 1508, 'The Stato da Màr and the Terraferma', '海上领地与大陆领地',
      'From Pietro Ziani\'s accession (1205): the Stato da Màr from Crete to Negroponte, the Serrata (1297), the wars with Genoa to Chioggia (1381), the Terraferma from 1404, until the League of Cambrai (1508).',
      '自彼得罗·贾尼即位（1205年）起：自克里特至内格罗蓬特之海上领地，大议会封闭（1297年），对热那亚诸战至基奥贾（1381年），1404年起之大陆领地，至康布雷同盟（1508年）止。',
      long_=('rubric anchor no. 21 kept whole with its ID and grades (rubric §5; renamed under Ph7 from "Maritime empire and commercial apex")', '评级锚点第21号连同其编号与等级保持完整（评级细则§5；依Ph7由“海上帝国与商业鼎盛”改名）')),
    P(1509, 1573, 'From Agnadello to the loss of Cyprus', '自阿尼亚代洛至失塞浦路斯',
      'From the defeat at Agnadello (1509; Ph3: the Terraferma lost and regained): the wars of Italy, the Ottoman wars of 1537–1540, until the peace that ceded Cyprus (1573).',
      '自阿尼亚代洛之败（1509年；Ph3：失而复得大陆领地）起：意大利战争，1537—1540年对奥斯曼之战，至割让塞浦路斯之和约（1573年）止。'),
    P(1573, 1669, 'From Cyprus to Candia', '自塞浦路斯至坎迪亚',
      'From the peace of 1573 (Ph3): the Interdict (1606–1607), the Uskok war and the War of Candia (1645), until the surrender of Candia (1669).',
      '自1573年和约（Ph3）起：禁行圣事令（1606—1607年），乌斯科克战争与坎迪亚战争（1645年），至坎迪亚投降（1669年）止。'),
    P(1669, 1718, 'The Morean War', '摩里亚战争',
      'From the loss of Crete (1669; Ph3): Francesco Morosini\'s conquest of the Morea (1684–1699) and the Ottoman reconquest (1715), until the Treaty of Passarowitz (1718).',
      '自失克里特（1669年；Ph3）起：弗朗切斯科·莫罗西尼征服摩里亚（1684—1699年）与奥斯曼复取（1715年），至《帕萨罗维茨条约》（1718年）止。'),
    P(1718, 1797, 'From Passarowitz to the fall', '自帕萨罗维茨至灭亡',
      'From the Treaty of Passarowitz (1718; Ph3): armed neutrality, the age of Goldoni and Tiepolo, until the abdication before the French (12 May 1797).',
      '自《帕萨罗维茨条约》（1718年；Ph3）起：武装中立，哥尔多尼与提埃波罗之时代，至1797年5月12日于法军前逊位止。')],
    source=SRC_V, reason='S263: Venice re-phased (D4 a)')
assert PH[VEN][7] == 'P00297-02', PH[VEN]

PH[PIS] = d.rephase(PIS, [
    P(1081, 1190, 'The consular commune', '执政官公社',
      'From Henry IV\'s diploma (1081): the consuls, Mahdia (1087), the First Crusade, the Balearic expedition (1113–1115) and the cathedral, until the first podestà (1190).',
      '自亨利四世之特许状（1081年）起：执政官，马赫迪亚（1087年），第一次十字军，巴利阿里远征（1113—1115年）与主教座堂，至首任督政官（1190年）止。'),
    P(1190, 1254, 'The commune of the podestà', '督政官公社',
      'From the first podestà, Tedice della Gherardesca (1190; Ph3: a new constitution of the commune): Pisa and the Hohenstaufen, the Visconti in Sardinia, until the rising of the Popolo (1254).',
      '自首任督政官泰迪切·德拉盖拉尔代斯卡（1190年；Ph3：公社新体制）起：比萨与霍亨斯陶芬王朝，维斯孔蒂家族于撒丁岛，至平民起事（1254年）止。'),
    P(1254, 1284, 'The commune of the Popolo', '平民公社',
      'From the rising of 1254 (Ph3: the captain of the people and the Anziani): the partition of Cagliari (1258) and Nicola Pisano\'s pulpit, until the defeat at Meloria (1284).',
      '自1254年起事（Ph3：人民长官与长老会）起：瓜分卡利亚里（1258年）与尼古拉·皮萨诺之讲坛，至梅洛里亚之败（1284年）止。'),
    P(1284, 1316, 'From Meloria to Uguccione', '自梅洛里亚至乌古乔内',
      'From the defeat at Meloria (1284; Ph3): Count Ugolino and Nino Visconti, Guido da Montefeltro, the Anziani, Henry VII and Uguccione della Faggiuola, until Uguccione\'s overthrow (1316).',
      '自梅洛里亚之败（1284年；Ph3）起：乌戈利诺伯爵与尼诺·维斯孔蒂，圭多·达蒙泰费尔特罗，长老会，亨利七世与乌古乔内·德拉法焦拉，至乌古乔内被推翻（1316年）止。'),
    P(1316, 1327, 'The Donoratico counts', '多诺拉蒂科诸伯',
      'From Gaddo della Gherardesca\'s rule (1316): the counts of Donoratico, the loss of Sardinia to Aragon (1323–1326), until Louis IV took the city (1327).',
      '自加多·德拉盖拉尔代斯卡执政（1316年）起：多诺拉蒂科诸伯，撒丁岛失于阿拉贡（1323—1326年），至路易四世取城（1327年）止。'),
    P(1329, 1347, 'Fazio and Ranieri Novello', '法乔与小拉涅里',
      'From the rising against the imperial vicars (1329; Ph2 c, after a gap): Count Fazio as captain, accord with Florence and Naples, his son Ranieri Novello, until Ranieri\'s death (1347).',
      '自反帝国代理人之起事（1329年；Ph2 c，中断之后）起：法乔伯爵任长官，与佛罗伦萨及那不勒斯修好，其子小拉涅里，至小拉涅里卒（1347年）止。'),
    P(1347, 1392, 'The Gambacorta and dell\'Agnello', '甘巴科尔塔家族与德拉涅洛',
      'From the rise of Andrea Gambacorta (1347): the Black Death, Charles IV\'s vicars (1355), the doge Giovanni dell\'Agnello (1364–1368) and Pietro Gambacorta\'s lordship, until his murder (1392).',
      '自安德烈亚·甘巴科尔塔崛起（1347年）起：黑死病，查理四世之代理人（1355年），总督乔万尼·德拉涅洛（1364—1368年）与彼得罗·甘巴科尔塔之领主统治，至其遇害（1392年）止。'),
    P(1392, 1399, 'The Appiani signoria', '阿皮亚尼领主国',
      'From Jacopo d\'Appiano\'s seizure of power (1392; Ph2 a: a signoria): Jacopo and his son Gherardo as lords, until the sale to Gian Galeazzo Visconti (1399).',
      '自雅科波·达皮亚诺夺权（1392年；Ph2 a：领主国）起：雅科波及其子杰拉尔多为领主，至售予吉安·加莱亚佐·维斯孔蒂（1399年）止。'),
    P(1405, 1406, 'The last republic', '最后之共和国',
      'From the rising against the sale to Florence (1405; Ph2 c, after a gap): Giovanni Gambacorta, the siege, until the Florentine conquest (October 1406).',
      '自反对售予佛罗伦萨之起事（1405年；Ph2 c，中断之后）起：乔万尼·甘巴科尔塔，围城，至佛罗伦萨征服（1406年10月）止。')],
    source=SRC_P, reason='S263: Pisa re-phased (D1 a, D2 a)')

PH[CAG] = d.rephase(CAG, [
    P(1058, 1188, 'The Lacon-Gunale judges', '拉孔—古纳莱家族诸裁判官',
      'From Torchitorio I (c. 1058): the Salusio and Torchitorio judges, the monks of Montecassino and Saint-Victor, Peter of Torres (1163), until Obert of Massa\'s conquest for Pisa (1188).',
      '自托尔基托里奥一世（约1058年）起：萨卢西奥与托尔基托里奥诸裁判官，蒙特卡西诺与圣维克多之修士，托雷斯之彼得（1163年），至马萨之奥贝托为比萨征服（1188年）止。'),
    P(1188, 1214, 'William I of Massa', '马萨之威廉一世',
      'From William I\'s accession through his mother (1188; Ph3: the Massa house): wars on Arborea, Gallura and Logudoro, Arborea under his control (1195–1206), until his death (1214).',
      '自威廉一世经其母即位（1188年；Ph3：马萨家族）起：攻阿尔博雷亚、加卢拉与鲁古多罗，控制阿尔博雷亚（1195—1206年），至其卒（1214年）止。'),
    P(1214, 1258, 'Benedetta and her successors', '贝内代塔及其继承者',
      'From Benedetta\'s succession (1214): her husbands from Arborea and Pisa, William II and John, Pisan interference and John\'s Genoese alliance (1256), until the fall of Santa Igia (1258).',
      '自贝内代塔继位（1214年）起：其来自阿尔博雷亚与比萨之诸夫，威廉二世与约翰，比萨之干预与约翰之热那亚同盟（1256年），至圣伊贾陷落（1258年）止。')],
    source=SRC_J, reason='S263: Cagliari re-phased (D5 a)')
PH[GAL] = d.rephase(GAL, [
    P(1065, 1207, 'The native judges', '本土诸裁判官',
      'From Constantine I (c. 1065): the de Zori and Lacon judges, homage to the archbishop of Pisa (1132), until Elena\'s marriage to Lamberto Visconti (1207).',
      '自康斯坦丁一世（约1065年）起：德佐里与拉孔诸裁判官，向比萨大主教效忠（1132年），至埃莱娜嫁兰贝托·维斯孔蒂（1207年）止。'),
    P(1207, 1288, 'The Visconti of Pisa', '比萨之维斯孔蒂家族',
      'From Lamberto Visconti\'s marriage to the heiress (1207; Ph3): Lamberto, Ubaldo, John and Nino, until Pisa drove out Nino (1288).',
      '自兰贝托·维斯孔蒂娶女继承人（1207年；Ph3）起：兰贝托、乌巴尔多、约翰与尼诺，至比萨逐尼诺（1288年）止。')],
    source=SRC_J, reason='S263: Gallura re-phased (D5 a)')
PH[LOG] = d.rephase(LOG, [
    P(1065, 1153, 'The first judges of Torres', '托雷斯首批裁判官',
      'From Barisone I (c. 1065): the monks of Montecassino, the move to Ardara, Constantine I and Gonario II, until Gonario\'s abdication to Clairvaux (1153).',
      '自巴里索内一世（约1065年）起：蒙特卡西诺之修士，迁治阿尔达拉，康斯坦丁一世与贡纳里奥二世，至贡纳里奥退隐明谷（1153年）止。'),
    P(1153, 1236, 'Barisone II to Barisone III', '巴里索内二世至巴里索内三世',
      'From Barisone II\'s accession (1153): the rivalry of Pisa and Genoa, Comita III\'s Genoese treaty (1211), Marianus II, until the murder of Barisone III (1236).',
      '自巴里索内二世即位（1153年）起：比萨与热那亚之争，科米塔三世与热那亚之约（1211年），马里亚诺二世，至巴里索内三世遇害（1236年）止。'),
    P(1236, 1259, 'Adelasia', '阿德拉西娅',
      'From Adelasia\'s succession (1236): her husbands Ubaldo Visconti and Enzo, Frederick II\'s son, king of Sardinia (1238), until her death (1259).',
      '自阿德拉西娅继位（1236年）起：其夫乌巴尔多·维斯孔蒂与腓特烈二世之子撒丁国王恩佐（1238年），至其卒（1259年）止。')],
    source=SRC_J + ';' + SERRA, reason='S263: Logudoro re-phased (D5 a)')
PH[ARB] = d.rephase(ARB, [
    P(1060, 1146, 'The first judges of Arborea', '阿尔博雷亚首批裁判官',
      'From Marianus I (c. 1060): Orzocorre I\'s move from Tharros to Oristano (c. 1070), the Lacon-Serra judges and homage to the archbishop of Pisa, until Barisone II\'s accession (1146).',
      '自马里亚诺一世（约1060年）起：奥尔佐科雷一世自塔罗斯迁治奥里斯塔诺（约1070年），拉孔—塞拉诸裁判官与向比萨大主教效忠，至巴里索内二世即位（1146年）止。'),
    P(1146, 1185, 'Barisone II', '巴里索内二世',
      'From Barisone II\'s accession (1146): his coronation by Frederick I as king of Sardinia (1164) and his Genoese debts, until his death and the disputed succession (1185).',
      '自巴里索内二世即位（1146年）起：腓特烈一世加冕其为撒丁国王（1164年）及其热那亚债务，至其卒与继承之争（1185年）止。'),
    P(1185, 1241, 'Hugh of Bas and Peter', '巴斯之乌格与彼得',
      'From the disputed succession (1185): Hugh I and Peter I as rival, then joint judges (1192), William of Cagliari\'s domination (1195–1206), Peter II, until his death (1241).',
      '自继承之争（1185年）起：乌格一世与彼得一世先相争，后共治（1192年），卡利亚里之威廉控制（1195—1206年），彼得二世，至其卒（1241年）止。'),
    P(1241, 1323, 'Marianus II to Hugh II', '马里亚诺二世至乌格二世',
      'From Marianus II\'s accession under the Capraia guardians (1241): the third of Cagliari (1258) and of Logudoro (1259), John, Andrew and Marianus III, until Hugh II\'s submission to Aragon (1323).',
      '自马里亚诺二世在卡普拉亚监护人下即位（1241年）起：得卡利亚里三分之一（1258年）及鲁古多罗之一部（1259年），约翰、安德烈与马里亚诺三世，至乌格二世臣服阿拉贡（1323年）止。'),
    P(1323, 1353, 'The fief of Aragon', '阿拉贡之封地',
      'From Hugh II\'s homage to James II (1323; Ph2 d: a fief of the Crown of Aragon): Arborea\'s help in the conquest of Pisan Sardinia, Peter III, until Marianus IV\'s war on Aragon (1353).',
      '自乌格二世向海梅二世臣服（1323年；Ph2 d：阿拉贡联合王国之封地）起：阿尔博雷亚助征比萨之撒丁领地，彼得三世，至马里亚诺四世对阿拉贡开战（1353年）止。'),
    P(1353, 1383, 'The war with Aragon', '与阿拉贡之战',
      'From Marianus IV\'s war (1353; Ph2 d): Arborea conquers most of the island, Hugh III, until the revolt in which Hugh III was killed (1383).',
      '自马里亚诺四世开战（1353年；Ph2 d）起：阿尔博雷亚征服全岛大部，乌格三世，至乌格三世遇害之起事（1383年）止。'),
    P(1383, 1409, 'Eleanor and the Doria-Bas', '埃莱奥诺拉与多里亚—巴斯家族',
      'From Frederick\'s succession under Eleanor\'s regency (1383): the Carta de Logu (1392), Brancaleone Doria, Marianus V, the succession of William of Narbonne (1407), until the defeat at Sanluri (1409).',
      '自弗雷德里克在埃莱奥诺拉摄政下继位（1383年）起：《地方法典》（1392年），布兰卡莱奥内·多里亚，马里亚诺五世，纳博讷之威廉继承（1407年），至桑卢里之败（1409年）止。'),
    P(1409, 1420, 'After Sanluri', '桑卢里之后',
      'From the defeat at Sanluri (1409; Ph3): Oristano surrendered (1410), William of Narbonne holding the north, until he sold his rights to Alfonso V (1420).',
      '自桑卢里之败（1409年；Ph3）起：奥里斯塔诺投降（1410年），纳博讷之威廉据守北部，至其将权利售予阿方索五世（1420年）止。')],
    source=SRC_J, reason='S263: Arborea re-phased (D6 a)')
PH[P2] = [x['phase_id'] for x in d.phases(P2)]
for pid_ in (VEN, PIS, CAG, GAL, LOG, ARB, P2):
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: the 186 legacy rows checked; rows added and deleted (a source on every row)
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == FL else 'c. ' if sp == CI else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == CI else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == FL) else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in (FL, CI) else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == CI else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == FL else '') if (s == e and sp == FL) else f'{a}—{b}'
LIST = {VEN: ('List of doges of Venice', '威尼斯总督列表'), CAG: ('Judge of Cagliari', '卡利亚里裁判官'), GAL: ('Judge of Gallura', '加卢拉裁判官'),
        LOG: ('Judge of Logudoro', '鲁古多罗裁判官'), ARB: ('Judge of Arborea', '阿尔博雷亚裁判官'), PIS: ('Governanti della Repubblica di Pisa (itwiki)', '比萨共和国统治者（意大利文维基）')}
SRCR = {VEN: SRC_V, CAG: SRC_J + ';' + OPED, GAL: SRC_J, LOG: SRC_J + ';' + SERRA, ARB: SRC_J, PIS: SRC_P}
MM = 'title.magister_militum'
# Venice: legacy rows confirmed unless corrected here; roles by government type (D4 a: monarch to 1172, head_of_state from 1172 and 737–742)
VCORR = {
    'R005261': dict(start=1009, note=('co-doge from 1008 (MUVE: 1008–1026); sole doge on his father\'s death (1009); deposed and exiled (1026)', '1008年起为共治总督（威尼斯市立博物馆：1008—1026年）；其父卒后独任（1009年）；被废流放（1026年）')),
    'R005262': dict(end=1030, cert=DI, note=('Pietro Centranico; forced out by the Orseolo party (1030; MUVE and the older tradition: 1032)', '即彼得罗·岑特拉尼科；为奥尔塞奥洛派所逐（1030年；威尼斯市立博物馆及旧说作1032年）')),
    'R005263': dict(end=1042, cert=PR, note=('Britannica and MUVE: 1032–1042 (the list: 1041; the older tradition: 1043); the doge elected with the Ducal Council', '不列颠百科与威尼斯市立博物馆：1032—1042年（列表作1041年；旧说作1043年）；首位与总督议会同时当选之总督')),
    'R005264': dict(cert=PR, note=('Britannica: 1043 (the list and the reign article: 1041)', '不列颠百科：1043年（列表与本人条目作1041年）')),
    'R005294': dict(start=1368, note=('elected 20 January 1368 after Marco Cornaro\'s death (13 January 1368; Britannica and MUVE: 1368–1382; the list: 1367)', '马尔科·科尔纳罗卒（1368年1月13日）后于1368年1月20日当选（不列颠百科与威尼斯市立博物馆：1368—1382年；列表作1367年）')),
    'R005275': dict(note=('led the Fourth Crusade to Constantinople (1204); died there (May/June 1205)', '率第四次十字军攻君士坦丁堡（1204年）；卒于该地（1205年5/6月）')),
    'R005289': dict(note=('executed for conspiracy (17 April 1355); damnatio memoriae', '因谋叛被处决（1355年4月17日）；除忆诅咒')),
    'R005299': dict(note=('the longest reign; deposed by the Council of Ten (October 1457)', '在位最久；为十人议会所废（1457年10月）')),
    'R005354': dict(note=('abdicated with the Great Council before the French (12 May 1797)', '与大议会于法军前逊位（1797年5月12日）')),
}
VADD = [
    (VEN, HOS, MM, 'Domenico Leoni', '多梅尼科·莱奥尼', 738, 738, X, X, PR, 'the first annual magister militum after Orso\'s murder', '奥尔索遇害后首位年任军事长官'),
    (VEN, HOS, MM, 'Felice Cornicola', '费利切·科尔尼科拉', 739, 739, X, X, PR, '', ''),
    (VEN, HOS, MM, 'Teodato Ipato', '狄奥达托·伊帕托', 739, 739, X, X, PR, 'Orso\'s son, magister militum before his election as doge (742)', '奥尔索之子，742年当选总督前任军事长官'),
    (VEN, HOS, MM, 'Gioviano Ceparico', '焦维亚诺·切帕里科', 741, 741, X, X, PR, 'Jovian Ceparius (Hypatus)', '即约维安·切帕里乌斯（希帕托斯）'),
    (VEN, HOS, MM, 'Giovanni Fabriaco', '乔万尼·法布里亚科', 742, 742, X, X, PR, 'John Fabriacus; deposed and blinded (742)', '即约翰·法布里亚库斯；被废并致盲（742年）'),
    (VEN, MON, DOGE, 'Giovanni II Participazio', '乔万尼二世·帕尔蒂帕齐奥', 887, 887, X, X, PR, 'second tenure of a few months after Pietro I Candiano\'s death in battle (September 887)', '彼得罗一世·坎迪亚诺阵亡（887年9月）后第二次在任数月'),
    (VEN, REG, RGT, 'Orso Orseolo', '奥尔索·奥尔塞奥洛', 1030, 1032, X, X, PR, 'patriarch of Grado; regent for his exiled brother Otto, who died before he could return', '格拉多宗主教；为其流亡之兄奥托摄政，奥托未及返国而卒')]
LEGV = sorted((r for r in d.rulers(VEN)), key=lambda r: (int(r['start']), r['ruler_id']))
assert len(LEGV) == 118, len(LEGV)
N_SET, N_ADD = 0, 0
def note_of(pol, s, e, sp, ep, cen, czh):
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    lst = LIST[pol]
    nen = (f'itwiki "{lst[0].split(" (")[0]}"' if pol == PIS else f'enwiki "{lst[0]}"') + f': {rng}' + (f'; {cen}' if cen else '')
    nzh = (f'意大利文维基“比萨共和国统治者”' if pol == PIS else f'英文维基“{lst[1]}”') + f'：{rng_zh}' + (f'；{czh}' if czh else '')
    return nen, nzh
for r in LEGV:
    c = VCORR.get(r['ruler_id'], {})
    s, e = int(c.get('start', r['start'])), int(c.get('end', r['end']))
    role = MON if s < 1172 else HOS
    cen, czh = c.get('note', ('', ''))
    nen, nzh = note_of(VEN, s, e, X, X, cen, czh)
    d.set_ruler(r['ruler_id'], source=SRCR[VEN], role=role, start=str(s), end=str(e), start_precision=X, end_precision=X, certainty=c.get('cert', C), note_en=nen, note_zh=nzh)
    N_SET += 1

# Judicates and Pisa: every legacy row listed (rid) or added (None); DEL rows deleted
ROWS = [
    # --- Cagliari (12 legacy rows)
    ('R007688', CAG, MON, JUDGE, 'Marianus I', '马里亚努斯一世', 1058, 1058, FL, FL, DI, 'Salusio I, first judge of the Lacon-Gunale house, attested before 1058 (Sardegna Cultura); the legacy start 1020 not attested', '萨卢西奥一世，拉孔—古纳莱家族首位裁判官，1058年以前见载（撒丁文化网）；旧数据起年1020年无据', SCULT),
    ('R007689', CAG, MON, JUDGE, 'Torchitorio I', '托尔基托里奥一世', 1058, 1089, CI, CI, C, 'Orzocco (Orzocorre); "rex et iudex kalaritanus" in his charter of 1066; addressed by Gregory VII (1073, 1080)', '奥尔佐科（奥尔佐科雷）；1066年特许状称“卡利亚里国王与裁判官”；格里高利七世致函（1073年、1080年）', G7 + ';' + OPED),
    ('R007690', CAG, MON, JUDGE, 'Constantine I', '康斯坦丁一世', 1089, 1103, CI, X, C, 'Salusio II; briefly displaced by Torbeno (c. 1089–1090)', '萨卢西奥二世；曾短暂为托尔贝诺所取代（约1089—1090年）'),
    ('R007691', CAG, MON, JUDGE, 'Torchitorio II', '托尔基托里奥二世', 1103, 1130, X, X, C, 'Marianus II; the list: from 1102', '马里亚诺二世；列表作1102年起'),
    ('R007692', CAG, MON, JUDGE, 'Constantine II', '康斯坦丁二世', 1130, 1163, X, X, C, 'Salusio III, "de Pluminus"', '萨卢西奥三世，“普卢米努斯之”'),
    ('R007693', CAG, MON, JUDGE, 'Torchitorio III', '托尔基托里奥三世', 1163, 1188, X, X, C, 'Peter, son of Gonario II of Torres, judge by marriage; deposed by Obert of Massa (1188)', '彼得，托雷斯之贡纳里奥二世之子，经婚姻为裁判官；为马萨之奥贝托所废（1188年）'),
    ('R007694', CAG, MON, JUDGE, 'William I', '威廉一世', 1188, 1214, X, X, C, 'Salusio IV of the Massa house, grandson of Constantine II through his mother', '马萨家族之萨卢西奥四世，经其母为康斯坦丁二世之外孙'),
    ('R007696', CAG, MON, JUDGE, 'Benedetta', '贝内代塔', 1214, 1233, X, X, C, 'William I\'s heiress; the list: to 1232', '威廉一世之女继承人；列表作至1232年'),
    ('R007695', CAG, MON, JUDGE, 'Torchitorio IV', '托尔基托里奥四世', 1214, 1217, X, X, C, 'Barisone III of Arborea, Benedetta\'s husband, co-judge (personal union with Arborea)', '阿尔博雷亚之巴里索内三世，贝内代塔之夫，共治裁判官（与阿尔博雷亚之共主邦联）'),
    ('R007697', CAG, MON, JUDGE, 'William II', '威廉二世', 1233, 1254, X, X, C, 'Salusio V; the list: 1232–1250', '萨卢西奥五世；列表作1232—1250年'),
    ('R007698', CAG, MON, JUDGE, 'Torchitorio V', '托尔基托里奥五世', 1254, 1256, X, X, C, 'John (Chiano); allied with Genoa and was killed by Pisan agents (1256)', '约翰（基亚诺）；与热那亚结盟，为比萨刺客所杀（1256年）'),
    ('R007699', CAG, MON, JUDGE, 'William III', '威廉三世', 1256, 1258, X, X, C, 'Salusio VI (Cepolla); deposed when Santa Igia fell (1258)', '萨卢西奥六世（切波拉）；圣伊贾陷落时被废（1258年）'),
    # --- Gallura (14 legacy rows; Manfred and Baldo deleted, D5 a)
    ('R007702', GAL, MON, JUDGE, 'Constantine I', '康斯坦丁一世', 1065, 1080, CI, CI, PR, 'addressed by Gregory VII among the four judges (14 October 1073); probably of the Gherardesca of Pisa', '格里高利七世致函四裁判官之一（1073年10月14日）；或出自比萨之盖拉尔代斯卡家族', G7),
    ('R007703', GAL, MON, JUDGE, 'Torchitorio', '托尔基托里奥', 1080, 1100, CI, CI, C, 'Torchitorio de Zori, the earliest judge known with certainty from contemporary sources; died before 1113', '托尔基托里奥·德佐里，同时代史料确证之最早裁判官；1113年前卒'),
    ('R007704', GAL, MON, JUDGE, 'Ittocorre', '伊托科雷', 1100, 1116, CI, X, PR, 'first mentioned in a charter of 1112', '首见于1112年之特许状'),
    ('R007705', GAL, MON, JUDGE, 'Constantine II', '康斯坦丁二世', 1116, 1133, X, CI, PR, '', ''),
    ('R007706', GAL, MON, JUDGE, 'Comita', '科米塔', 1133, 1146, CI, X, C, 'Comita Spanu; homage to the archbishop of Pisa at Ardara (26 June 1132)', '科米塔·斯帕努；于阿尔达拉向比萨大主教效忠（1132年6月26日）'),
    ('R007707', GAL, MON, JUDGE, 'Constantine III', '康斯坦丁三世', 1146, 1161, X, X, C, 'retired from the world (1161)', '遁世（1161年）'),
    ('R007708', GAL, MON, JUDGE, 'Barisone II', '巴里佐内二世', 1161, 1203, X, X, C, 'named in acts of 1182 and 1184; the list: from c. 1170', '见于1182年与1184年之文书；列表作约1170年起'),
    ('R007709', GAL, MON, JUDGE, 'Elena', '埃莱娜', 1203, 1218, X, X, C, 'Barisone II\'s heiress, the first queen regnant in Sardinia', '巴里索内二世之女继承人，撒丁岛首位女王'),
    ('R007710', GAL, MON, JUDGE, 'Lamberto Visconti', '兰贝托·维斯孔蒂', 1207, 1225, X, X, C, 'Elena\'s husband (1207), judge in his own right after her death', '埃莱娜之夫（1207年），其卒后自为裁判官'),
    ('R007711', GAL, MON, JUDGE, 'Ubaldo', '乌巴尔多', 1225, 1238, X, X, C, 'Ubaldo II Visconti; also judge of Logudoro by marriage (1236–1238)', '乌巴尔多二世·维斯孔蒂；经婚姻兼鲁古多罗裁判官（1236—1238年）'),
    ('R007712', GAL, MON, JUDGE, 'John Visconti', '乔万尼·维斯孔蒂', 1238, 1275, X, X, C, '', ''),
    ('R007713', GAL, MON, JUDGE, 'Nino Visconti', '尼诺·维斯孔蒂', 1275, 1288, X, X, C, 'Ugolino Visconti; driven out by Pisa (1288), titular judge until his death (1296)', '乌戈利诺·维斯孔蒂；为比萨所逐（1288年），至卒（1296年）仍保名义'),
    # --- Logudoro (13 legacy rows; Gonario I, Comita II and Andrew Tanca deleted, D5 a)
    ('R007829', LOG, MON, JUDGE, 'Barisone I', '巴里索内一世', 1065, 1073, FL, CI, C, 'Torchitorio-Barisone; documented in the donation to Montecassino of 1065 (Serra); the earlier reign dates (1028, 1038, 1060) are reconstructions', '托尔基托里奥—巴里索内；见于1065年致蒙特卡西诺之捐赠书（塞拉）；更早之在位年（1028、1038、1060年）系重建', SERRA),
    ('R007831', LOG, MON, JUDGE, 'Marianus I', '马里亚诺一世', 1073, 1082, X, CI, C, 'addressed by Gregory VII (14 October 1073); last mentioned 1082', '格里高利七世致函（1073年10月14日）；最后见载于1082年', G7),
    ('R007832', LOG, MON, JUDGE, 'Constantine I', '康斯坦丁一世', 1082, 1127, CI, X, PR, 'co-ruler by 1082, sole judge by 1113; his article: to 1128', '1082年已共治，1113年独治；本人条目作至1128年'),
    ('R007833', LOG, MON, JUDGE, 'Gonario II', '贡纳里奥二世', 1127, 1153, X, X, PR, 'abdicated and became a monk at Clairvaux; his article: 1128–1154', '退位于明谷为修士；本人条目作1128—1154年'),
    ('R007834', LOG, MON, JUDGE, 'Barisone II', '巴里索内二世', 1153, 1186, X, X, PR, 'associated his son and retired (1186); died 1191', '以其子共治后退隐（1186年）；1191年卒'),
    ('R007835', LOG, MON, JUDGE, 'Constantine II', '康斯坦丁二世', 1186, 1198, X, X, PR, '"de Martis"; died December 1198', '“德马尔蒂斯”；1198年12月卒'),
    ('R007836', LOG, MON, JUDGE, 'Comita III', '科米塔三世', 1198, 1218, X, X, C, 'treaty with Genoa (1211)', '与热那亚缔约（1211年）'),
    ('R007837', LOG, MON, JUDGE, 'Marianus II', '马里亚诺二世', 1218, 1232, X, X, C, 'died 1232 (the legacy end 1233 corrected; the list: 1233)', '1232年卒（旧数据止年1233年已改正；列表作1233年）'),
    ('R007838', LOG, MON, JUDGE, 'Barisone III', '巴里索内三世', 1232, 1236, X, X, C, 'murdered by the nobility opposed to the Visconti (1236)', '为反维斯孔蒂家族之贵族所杀（1236年）'),
    ('R007839', LOG, MON, JUDGE, 'Adelasia', '阿德拉西娅', 1236, 1259, X, X, C, 'Barisone III\'s sister and heiress', '巴里索内三世之姊、女继承人'),
    (None, LOG, MON, JUDGE, 'Ubaldo Visconti', '乌巴尔多·维斯孔蒂', 1236, 1238, X, X, PR, 'Ubaldo II of Gallura, Adelasia\'s husband, co-judge (jure uxoris)', '加卢拉之乌巴尔多二世，阿德拉西娅之夫，共治裁判官（因妻得位）'),
    (None, LOG, MON, JUDGE, 'Enzo', '恩佐', 1238, 1246, X, CI, PR, 'Enzo of Hohenstaufen, Frederick II\'s son, king of Sardinia (1238), co-judge by marriage until the annulment (1245/1246)', '霍亨斯陶芬之恩佐，腓特烈二世之子，撒丁国王（1238年），经婚姻共治至婚姻撤销（1245/1246年）'),
    # --- Arborea (27 legacy rows)
    ('R008059', ARB, MON, JUDGE, 'Marianus I', '马里亚诺一世', 1060, 1070, CI, CI, PR, 'son of Barisone I of Torres, founder of the Lacon-Zori line', '托雷斯之巴里索内一世之子，拉孔—佐里一支之祖', SCULT),
    ('R008060', ARB, MON, JUDGE, 'Orzocorre I', '奥尔佐科雷一世', 1070, 1100, CI, CI, C, 'attested by 1073 (Gregory VII); moved the capital from Tharros to Oristano', '1073年已见载（格里高利七世）；自塔罗斯迁都奥里斯塔诺', G7),
    ('R008061', ARB, MON, JUDGE, 'Torbeno', '托尔贝诺', 1100, 1100, FL, FL, PR, 'c. 1100', '约1100年'),
    ('R008062', ARB, MON, JUDGE, 'Orzocorre II', '奥尔佐科雷二世', 1100, 1122, CI, CI, PR, '', ''),
    ('R008063', ARB, MON, JUDGE, 'Constantine I', '康斯坦丁一世', 1101, 1131, CI, X, PR, 'of the Lacon-Serra line; homage to the archbishop of Pisa (c. 1130)', '拉孔—塞拉一支；向比萨大主教效忠（约1130年）'),
    ('R008064', ARB, MON, JUDGE, 'Comita II', '科米塔二世', 1131, 1147, X, X, C, '', ''),
    ('R008065', ARB, MON, JUDGE, 'Barisone II', '巴里索内二世', 1146, 1186, X, X, C, 'crowned king of Sardinia by Frederick I at Pavia (1164)', '1164年于帕维亚由腓特烈一世加冕为撒丁国王'),
    ('R008066', ARB, MON, JUDGE, 'Hugh I', '乌格一世', 1185, 1211, X, X, C, 'Hugh Ponç de Cervera (Bas), grandson of Barisone II; rival of Peter I to 1192, then co-judge', '乌格·蓬斯·德塞尔韦拉（巴斯），巴里索内二世之外孙；1192年前与彼得一世相争，其后共治'),
    ('R008067', ARB, MON, JUDGE, 'Peter I', '彼得罗一世', 1185, 1214, X, X, C, 'Barisone II\'s son; held prisoner by William I of Cagliari (1195–1206)', '巴里索内二世之子；为卡利亚里之威廉一世所囚（1195—1206年）'),
    ('R008068', ARB, MON, JUDGE, 'Peter II', '彼得罗二世', 1211, 1241, X, X, C, 'Hugh I\'s son; sole judge from 1217', '乌格一世之子；1217年起独治'),
    ('R008069', ARB, MON, JUDGE, 'Barisone III', '巴里索内三世', 1214, 1217, X, X, C, 'Peter I\'s son; also judge of Cagliari by marriage to Benedetta', '彼得一世之子；经娶贝内代塔兼卡利亚里裁判官'),
    ('R008070', ARB, REG, RGT, 'William of Capraia', '卡普拉亚的威廉', 1241, 1264, X, X, C, 'guardian of Marianus II; the list: co-ruler', '马里亚诺二世之监护人；列表作共治者'),
    ('R008071', ARB, MON, JUDGE, 'Marianus II', '马里亚诺二世', 1241, 1297, X, X, C, 'took a third of Cagliari (1258) and part of Logudoro (1259)', '得卡利亚里三分之一（1258年）及鲁古多罗之一部（1259年）'),
    ('R008072', ARB, REG, RGT, 'Nicholas of Capraia', '卡普拉亚的尼科洛', 1264, 1274, X, X, PR, '', ''),
    ('R008073', ARB, REG, RGT, 'Anselm of Capraia', '卡普拉亚的安塞尔莫', 1274, 1287, X, X, PR, '', ''),
    ('R008074', ARB, MON, JUDGE, 'John', '乔瓦尼', 1297, 1304, X, X, C, 'Chiano', '基亚诺'),
    ('R008075', ARB, MON, JUDGE, 'Andrew', '安德鲁', 1304, 1308, X, X, C, '', ''),
    ('R008076', ARB, MON, JUDGE, 'Marianus III', '马里亚诺三世', 1308, 1321, X, X, C, '', ''),
    ('R008077', ARB, MON, JUDGE, 'Hugh II', '乌格二世', 1321, 1336, X, X, C, 'did homage to James II of Aragon and held Arborea as his fief (1323; D6 a)', '向阿拉贡之海梅二世臣服，以阿尔博雷亚为其封地（1323年；D6 a）'),
    ('R008078', ARB, MON, JUDGE, 'Peter III', '彼得罗三世', 1336, 1347, X, X, C, '', ''),
    ('R008079', ARB, MON, JUDGE, 'Marianus IV', '马里亚诺四世', 1347, 1376, X, X, C, 'war with Aragon from 1353; died of plague (1376)', '1353年起与阿拉贡交战；死于瘟疫（1376年）'),
    ('R008080', ARB, MON, JUDGE, 'Hugh III', '乌格三世', 1376, 1383, X, X, C, 'killed in a revolt at Oristano (3 March 1383); the infobox: from 1375', '于奥里斯塔诺起事中遇害（1383年3月3日）；信息框作1375年起'),
    ('R008081', ARB, MON, JUDGE, 'Frederick', '费德里科', 1383, 1387, X, X, C, 'son of Eleanor and Brancaleone Doria, a minor', '埃莱奥诺拉与布兰卡莱奥内·多里亚之子，年幼'),
    ('R008082', ARB, REG, RGT, 'Eleanor', '埃莱奥诺拉', 1383, 1387, X, X, C, 'regent for her son Frederick (the legacy judge row re-coded as regent)', '为其子弗雷德里克摄政（旧数据之裁判官行改为摄政）'),
    ('R008083', ARB, REG, RGT, 'Eleanor', '埃莱奥诺拉', 1387, 1404, X, X, C, 'regent for Marianus V; promulgated the Carta de Logu (1392); died June 1404 (the list: to 1402)', '为马里亚诺五世摄政；颁布《地方法典》（1392年）；1404年6月卒（列表作至1402年）'),
    ('R008084', ARB, MON, JUDGE, 'Marianus V', '马里亚诺五世', 1387, 1407, X, X, C, '', ''),
    ('R008085', ARB, MON, JUDGE, 'William II of Narbonne', '纳博讷的威廉二世', 1407, 1420, X, X, C, 'viscount of Narbonne, great-grandson of Marianus IV; crowned 1409, sold his rights to Alfonso V (1420)', '纳博讷子爵，马里亚诺四世之曾外孙；1409年加冕，1420年将权利售予阿方索五世'),
    (None, ARB, REG, RGT, 'Leonardo Cubello', '莱昂纳多·库贝洛', 1407, 1410, X, X, PR, 'governed Oristano for the absent William and surrendered it to Aragon, becoming marquis of Oristano (1410)', '为不在之威廉治理奥里斯塔诺，后以之降于阿拉贡，成为奥里斯塔诺侯爵（1410年）'),
    # --- Pisa (2 legacy rows; the lords and captains added, D7 a)
    (None, PIS, EFF, 'title.podesta', 'Ugolino della Gherardesca', '乌戈利诺·德拉盖拉尔代斯卡', 1284, 1288, X, X, C, 'count of Donoratico; podestà from 18 October 1284, with Nino Visconti from 1286; starved in prison (1289)', '多诺拉蒂科伯爵；1284年10月18日起任督政官，1286年起与尼诺·维斯孔蒂共掌；饿死狱中（1289年）'),
    (None, PIS, EFF, 'title.captain_of_the_people', 'Nino Visconti', '尼诺·维斯孔蒂', 1286, 1288, X, X, PR, 'judge of Gallura; captain of the people beside his grandfather Ugolino until both were ousted (1288)', '加卢拉裁判官；与其外祖父乌戈利诺共掌为人民长官，至二人俱被逐（1288年）'),
    (None, PIS, EFF, 'title.podesta', 'Ruggieri degli Ubaldini', '鲁杰里·德利乌巴尔迪尼', 1288, 1288, X, X, PR, 'archbishop of Pisa; podestà and governor 2 July – 31 August 1288', '比萨大主教；1288年7月2日至8月31日任督政官与总督'),
    (None, PIS, EFF, 'title.podesta', 'Guido da Montefeltro', '圭多·达蒙泰费尔特罗', 1289, 1291, X, X, C, 'the Ghibelline captain called to defend Pisa against Florence and Lucca', '受召保卫比萨以抗佛罗伦萨与卢卡之吉伯林派将领'),
    (None, PIS, EFF, SIG, 'Uguccione della Faggiuola', '乌古乔内·德拉法焦拉', 1313, 1316, X, X, C, 'podestà, captain of the people and of war (September 1313), de facto lord; overthrown (1316)', '督政官、人民长官兼战争长官（1313年9月），事实上之领主；被推翻（1316年）', BR_PIS),
    (None, PIS, EFF, SIG, 'Gaddo della Gherardesca', '加多·德拉盖拉尔代斯卡', 1316, 1320, X, X, C, 'Gherardo, count of Donoratico; Britannica: overthrew Uguccione and governed until his death (1320)', '即多诺拉蒂科伯爵杰拉尔多；不列颠百科：推翻乌古乔内并执政至卒（1320年）', BR_PIS),
    (None, PIS, EFF, SIG, 'Ranieri della Gherardesca', '拉涅里·德拉盖拉尔代斯卡', 1320, 1325, X, X, PR, 'Gaddo\'s uncle; Britannica: a harsher, Ghibelline rule; died 1325 (itwiki: 1324–1327)', '加多之叔；不列颠百科：较严酷之吉伯林派统治；1325年卒（意大利文维基作1324—1327年）', BR_PIS),
    (None, PIS, EFF, 'title.captain_of_the_people', 'Fazio della Gherardesca', '法乔·德拉盖拉尔代斯卡', 1329, 1340, X, X, C, 'Fazio Novello, count of Donoratico; led the rising and was elected captain (1329); died 1340/1341', '小法乔，多诺拉蒂科伯爵；领导起事并当选长官（1329年）；1340/1341年卒', BR_PIS),
    (None, PIS, EFF, SIG, 'Ranieri Novello della Gherardesca', '小拉涅里·德拉盖拉尔代斯卡', 1340, 1347, X, X, C, 'Fazio\'s son, lord of Pisa under the guardian Tinuccio della Rocca; died 1347', '法乔之子，在监护人蒂努乔·德拉罗卡辅佐下为比萨领主；1347年卒', BR_PIS),
    (None, PIS, EFF, 'title.captain_of_the_people', 'Andrea Gambacorta', '安德烈亚·甘巴科尔塔', 1347, 1354, X, X, PR, 'leader of the Bergolini faction, captain of the city', '贝尔戈利尼派首领，城市长官'),
    (None, PIS, EFF, DOGE, 'Francesco Gambacorta', '弗朗切斯科·甘巴科尔塔', 1354, 1355, X, X, PR, 'doge of the city; executed after the revolt during Charles IV\'s visit (1355)', '城市总督；查理四世来访期间之起事后被处决（1355年）'),
    (None, PIS, HOS, DOGE, 'Giovanni dell\'Agnello', '乔万尼·德拉涅洛', 1364, 1368, X, X, C, 'doge of Pisa for life, backed by Bernabò Visconti and Charles IV; deposed (1368)', '终身比萨总督，得贝尔纳博·维斯孔蒂与查理四世支持；被废（1368年）'),
    (None, PIS, EFF, SIG, 'Pietro Gambacorta', '彼得罗·甘巴科尔塔', 1369, 1392, X, X, C, 'lord of the city (signore cittadino) after his return from exile; killed by Jacopo d\'Appiano (October 1392)', '流亡归来后为城市领主；为雅科波·达皮亚诺所杀（1392年10月）', UNIPI),
    ('R007489', PIS, MON, SIG, 'Iacopo I Appiani', '雅科波一世·阿皮亚尼', 1392, 1398, X, X, C, 'Jacopo d\'Appiano, chancellor and head of the Raspanti; seized power after killing Pietro Gambacorta', '雅科波·达皮亚诺，掌玺官与拉斯潘蒂派首领；杀彼得罗·甘巴科尔塔后夺权'),
    ('R007490', PIS, MON, SIG, 'Gherardo Appiani', '格拉尔多·阿皮亚尼', 1398, 1399, X, X, C, 'sold Pisa to Gian Galeazzo Visconti (13 February 1399) and kept Piombino', '将比萨售予吉安·加莱亚佐·维斯孔蒂（1399年2月13日），保有皮翁比诺'),
    (None, PIS, EFF, 'title.captain_of_the_people', 'Giovanni Gambacorta', '乔万尼·甘巴科尔塔', 1405, 1406, X, X, PR, 'led the restored commune through the siege and sold the city to Florence (1406)', '于围城中领导复兴之公社，后将城市售予佛罗伦萨（1406年）')]
LEGR = {r['ruler_id'] for p_ in (PIS, CAG, GAL, LOG, ARB) for r in d.rulers(p_)}
assert len(LEGR) == 68, len(LEGR)
DEL = {'R007700': (GAL, 'Manfred (c. 1020–1040): known only from later reconstruction, perhaps a Pisan governor; Gallura counted from Constantine I (D5 a; Sardegna Cultura: under direct Pisan control from 1050)'),
       'R007701': (GAL, 'Baldo (c. 1040–1065): known only from later reconstruction; Gallura counted from Constantine I, attested in 1073 (D5 a)'),
       'R007827': (LOG, 'Gonario I (c. 1015–1038): known from later genealogy only; Logudoro counted from Barisone I, documented in 1065 (D5 a; Serra)'),
       'R007828': (LOG, 'Comita (c. 1038–1060): known from later genealogy only (D5 a; Serra)'),
       'R007830': (LOG, 'Andrew Tanca (c. 1064–1073): the Libellus Judicum Turritanorum\'s first judge, never cited in the historical sources (Serra, after Sanna 2001)')}
for rid, (p_, why) in DEL.items():
    d.delete_ruler(rid, reason=why, source=SRCR[p_] + (';' + SERRA if p_ == LOG else ''))
USED = set(DEL)
for row in VADD + ROWS:
    if row[0] in (VEN,):
        rid, (pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh), extra = None, row, None
    else:
        rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh = row[:13]
        extra = row[13] if len(row) > 13 else None
    src = SRCR[pol] + (';' + extra if extra and extra not in SRCR[pol].split(';') else '')
    nen, nzh = note_of(pol, s, e, sp, ep, cen, czh)
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEGR and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert LEGR <= USED, sorted(LEGR - USED)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows
for p_ in (VEN, PIS, CAG, GAL, LOG, ARB):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == p_]:
        d.delete_attribute(p_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def rows_of(pid_, attr, items, src):
    """items = [(value, role, a, b, note_en, note_zh, cert)]; the first row primary (V8)."""
    for i, (v, ro, a, b, nen, nzh, ce) in enumerate(items):
        A(pid_, attr, v, ro, a, b, nen, nzh, cert=ce, primary=T if i == 0 else F, src=src)
CATH = ('Latin Christianity under the pope; the patriarchate of Grado, then Venice (1451)', '教宗治下之拉丁基督教；格拉多宗主教区，后为威尼斯宗主教区（1451年）')
# Venice
VS = (726, 1797)
rows_of(VEN, 'language', [('lang.latin', 'official', 726, 1797, 'Latin, the language of the ducal chancery, treaties and laws', '拉丁语，总督文书、条约与法律之语言', C),
                          ('lang.venetian', 'majority', 726, 1797, 'Venetian, the spoken language of the city and the lagoon (also used in records from the 14th century)', '威尼斯语，城市与潟湖之口语（14世纪起亦用于文书）', PR)], SRC_V)
rows_of(VEN, 'religion', [('rel.catholicism', 'official', 726, 1797, CATH[0], CATH[1], C)], SRC_V)
rows_of(VEN, 'ethnic_group', [('eth.italian', 'ruling', 726, 1797, 'The Venetian patriciate', '威尼斯贵族', C)], SRC_V)
rows_of(VEN, 'government_type', [('gov.mon.elective', '', 726, 737, 'An elected duke ruling for life', '终身之民选公爵', C),
                                 ('gov.rep.oligarchic', '', 737, 742, 'Annual magistri militum in place of the doge', '以年任军事长官代总督', PR),
                                 ('gov.mon.elective', '', 742, 1172, 'Elected dukes for life, often with sons as co-doges until 1032, then with ducal councillors (D4 a)', '终身民选公爵，1032年前常以其子共治，其后与总督顾问共治（D4 a）', PR),
                                 ('gov.rep.oligarchic', '', 1172, 1797, 'The Great Council elects the doge and holds sovereignty; the Senate and the Council of Ten (D4 a)', '大议会推选总督并握主权；元老院与十人议会（D4 a）', C)], SRC_V)
rows_of(VEN, 'capital', [('place.heraclea', 'seat', 726, 742, 'Heraclea (Cittanova), seat of the first doges', '赫拉克利亚（新城），首任诸总督之驻地', PR),
                         ('place.malamocco', 'seat', 742, 811, 'Malamocco on the Lido, from Teodato Ipato', '利多岛之马拉莫科，自特奥达托·伊帕托起', PR),
                         ('place.venice', 'seat', 811, 1797, 'Rialto, the city of Venice, from Agnello Participazio (811)', '里亚尔托即威尼斯城，自阿涅洛·帕尔蒂帕齐奥（811年）起', C)], SRC_V)
# Pisa (spans 1081–1327, 1329–1399, 1405–1406)
PS = [(1081, 1327), (1329, 1399), (1405, 1406)]
for j, (a_, b_) in enumerate(PS):
    pr = T if j == 0 else F
    A(PIS, 'language', 'lang.latin', 'official', a_, b_, 'Latin, the language of the commune\'s statutes and treaties', '拉丁语，公社法规与条约之语言', primary=pr, src=SRC_P)
    A(PIS, 'language', 'lang.italian', 'majority', a_, b_, 'Tuscan (Old Italian), the spoken language, also used in the Breve of the 14th century', '托斯卡纳语（古意大利语），口语，亦用于14世纪之法规', cert=PR, primary=F, src=SRC_P)
    A(PIS, 'religion', 'rel.catholicism', 'official', a_, b_, 'Latin Christianity; the archbishopric of Pisa (1092), primate of Sardinia and Corsica', '拉丁基督教；比萨大主教区（1092年），撒丁岛与科西嘉之首席', primary=pr, src=SRC_P)
    A(PIS, 'ethnic_group', 'eth.italian', 'ruling', a_, b_, 'The Pisan nobility and popolo', '比萨贵族与平民', primary=pr, src=SRC_P)
    A(PIS, 'capital', 'place.pisa', 'seat', a_, b_, 'Pisa', '比萨', primary=pr, src=SRC_P)
rows_of(PIS, 'government_type', [('gov.rep.oligarchic', '', 1081, 1327, 'A commune of consuls, then podestà and the Anziani, with lords holding power through its offices', '执政官公社，继以督政官与长老会，领主经其职位掌权', C),
                                 ('gov.rep.oligarchic', '', 1329, 1392, 'The commune under captains and lords from the Della Gherardesca and Gambacorta houses', '德拉盖拉尔代斯卡与甘巴科尔塔家族之长官与领主统治下之公社', C),
                                 ('gov.mon', '', 1392, 1399, 'The signoria of the Appiani', '阿皮亚尼家族之领主国', C),
                                 ('gov.rep.oligarchic', '', 1405, 1406, 'The restored commune', '复兴之公社', PR)], SRC_P)
# Second Pisan Republic
for attr, v, ro, nen, nzh in [('language', 'lang.italian', 'official', 'Italian (Tuscan), the language of the republic\'s acts and letters', '意大利语（托斯卡纳语），共和国文书与书信之语言'),
                              ('religion', 'rel.catholicism', 'official', 'Latin Christianity', '拉丁基督教'),
                              ('ethnic_group', 'eth.italian', 'ruling', 'The Pisan citizens', '比萨市民'),
                              ('government_type', 'gov.rep.oligarchic', '', 'The Signoria, the Anziani and the councils', '执政团、长老会与诸议会'),
                              ('capital', 'place.pisa', 'seat', 'Pisa', '比萨')]:
    A(P2, attr, v, ro, 1494, 1509, nen, nzh, src=';'.join((IT, BR_PIS)))
# Judicates
def judicate(pid_, s, e, ruling, caps, src, gov_note=('A judge (iudex) with royal power and the corona de logu', '具王权之裁判官（iudex）与地方会议（corona de logu）')):
    A(pid_, 'language', 'lang.sardinian', 'official', s, e, 'Sardinian, the language of the judges\' charters and condaghes', '撒丁语，裁判官特许状与财产册之语言', src=src)
    A(pid_, 'language', 'lang.latin', 'official', s, e, 'Latin, beside Sardinian in charters and in dealings with the papacy and Pisa', '拉丁语，与撒丁语并用于特许状及与教廷、比萨之往来', primary=F, src=src)
    A(pid_, 'religion', 'rel.catholicism', 'official', s, e, 'Latin Christianity; the Greek rite gave way under the Gregorian reform', '拉丁基督教；希腊礼仪于格里高利改革中让位', src=src)
    A(pid_, 'government_type', 'gov.mon', '', s, e, gov_note[0], gov_note[1], src=src)
    rows_of(pid_, 'ethnic_group', ruling, src)
    rows_of(pid_, 'capital', caps, src)
SARD = ('A Sardinian ruling house', '撒丁统治家族')
judicate(CAG, 1058, 1258, [('eth.sardinian', 'ruling', 1058, 1188, 'The Lacon-Gunale house', '拉孔—古纳莱家族', C), ('eth.italian', 'ruling', 1188, 1258, 'The Massa house of Tuscany, heirs by marriage', '托斯卡纳之马萨家族，经婚姻承统', C)],
         [('place.santa_igia', 'seat', 1058, 1258, 'Santa Igia by the Santa Gilla lagoon', '圣吉拉潟湖畔之圣伊贾', C)], SRCR[CAG])
judicate(GAL, 1065, 1288, [('eth.sardinian', 'ruling', 1065, 1207, 'The de Zori and Lacon judges (Constantine I perhaps of a Pisan house)', '德佐里与拉孔诸裁判官（康斯坦丁一世或出自比萨家族）', PR), ('eth.italian', 'ruling', 1207, 1288, 'The Visconti of Pisa', '比萨之维斯孔蒂家族', C)],
         [('place.civita', 'seat', 1065, 1288, 'Civita (Olbia)', '奇维塔（奥尔比亚）', C)], SRCR[GAL])
judicate(LOG, 1065, 1259, [('eth.sardinian', 'ruling', 1065, 1259, 'The Lacon-Gunale house', '拉孔—古纳莱家族', C)],
         [('place.ardara', 'seat', 1065, 1259, 'Ardara, with the royal church of Santa Maria del Regno', '阿尔达拉，有王家圣母堂', PR)], SRCR[LOG])
judicate(ARB, 1060, 1420, [('eth.sardinian', 'ruling', 1060, 1407, 'The Lacon-Zori and Lacon-Serra house, continued by the female lines of Bas and Doria', '拉孔—佐里与拉孔—塞拉家族，经巴斯与多里亚女系延续', C),
                           ('eth.occitan', 'ruling', 1407, 1420, 'William of Narbonne and his Occitan following', '纳博讷之威廉及其奥克随从', PR)],
         [('place.tharros', 'seat', 1060, 1070, 'Tharros', '塔罗斯', PR), ('place.oristano', 'seat', 1070, 1410, 'Oristano, from Orzocorre I', '奥里斯塔诺，自奥尔佐科雷一世起', C),
          ('place.sassari', 'seat', 1410, 1420, 'Sassari, William of Narbonne\'s base after Oristano surrendered', '萨萨里，奥里斯塔诺投降后纳博讷之威廉之据点', PR)], SRCR[ARB])

# ------------------------------------------------------------------ 5. names, relations and unions
d.add_name(VEN, 'official', 'Most Serene Republic of Venice', '最尊贵的威尼斯共和国', source=SRC_V, note_en='Serenissima Repubblica di Venezia, the style of the early modern republic', note_zh='Serenissima Repubblica di Venezia，近代早期共和国之称')
d.add_name(VEN, 'historiographic', 'Duchy of Venice', '威尼斯公国', start=726, end=1172, source=SRC_V, note_en='Ducatus Venetiae, the dukes\' state before the commune (D4 a)', note_zh='Ducatus Venetiae，公社以前之公爵国（D4 a）')
d.add_name(LOG, 'alternative', 'Judicate of Torres', '托雷斯裁判官国', source=SRC_J, note_en='After the old capital Porto Torres (locum de Torres)', note_zh='得名于旧都托雷斯港')
REL = [((VEN, BYZ, 'split_from'), dict(start='726', certainty=PR, source=SRC_V, note_en='The lagoon communities chose their own duke against the iconoclast emperor; Byzantine overlordship nominal thereafter (I1)', note_zh='潟湖诸社群反破坏圣像之皇帝而自推公爵；此后拜占庭宗主权仅属名义（I1）')),
       ((VEN, AUS, 'merged_into'), dict(start='1797', certainty=PR, source=SRC_V, note_en='After the French occupation (May 1797) the Treaty of Campo Formio gave Venice to Austria (October 1797)', note_zh='法军占领（1797年5月）后，《坎波福米奥条约》以威尼斯归奥地利（1797年10月）')),
       ((PIS, HRE, 'split_from'), dict(start='1081', certainty=PR, source=SRC_P, note_en='The commune of Pisa, recognised by Henry IV, outside the marquis of Tuscany\'s power (D1 a)', note_zh='亨利四世承认之比萨公社，脱离托斯卡纳边疆伯之权力（D1 a）')),
       ((PIS, MIL, 'merged_into'), dict(start='1399', certainty=C, source=SRC_P, note_en='Sold by Gherardo Appiani to Gian Galeazzo Visconti', note_zh='杰拉尔多·阿皮亚尼售予吉安·加莱亚佐·维斯孔蒂')),
       ((PIS, FLO, 'merged_into'), dict(start='1406', certainty=C, source=SRC_P, note_en='Conquered by Florence after a siege (9 October 1406)', note_zh='经围城为佛罗伦萨所征服（1406年10月9日）')),
       ((P2, PIS, 'restoration_of'), dict(certainty=PR, source=';'.join((IT, BR_PIS, SNS)), note_en='The Pisans restored their republic 88 years after the Florentine conquest (§3.3: a new polity)', note_zh='比萨人于佛罗伦萨征服88年后恢复其共和国（§3.3：新政体）')),
       ((P2, FLO, 'split_from'), dict(start='1494', certainty=C, source=';'.join((IT, BR_PIS)), note_en='The rising against Florence at Charles VIII\'s entry', note_zh='查理八世入城时反佛罗伦萨之起事')),
       ((P2, FLO, 'merged_into'), dict(start='1509', certainty=C, source=';'.join((IT, BR_PIS, SNS)), note_en='Pisa surrendered to Florence (8 June 1509)', note_zh='比萨降于佛罗伦萨（1509年6月8日）')),
       ((CAG, PIS, 'merged_into'), dict(start='1258', certainty=PR, source=SRCR[CAG], note_en='Partitioned: Pisa kept Castel di Castro, the Della Gherardesca, Arborea and Gallura took a third each', note_zh='遭瓜分：比萨保有卡斯特罗堡，德拉盖拉尔代斯卡家族、阿尔博雷亚与加卢拉各得三分之一')),
       ((GAL, PIS, 'merged_into'), dict(start='1288', certainty=C, source=SRCR[GAL], note_en='Pisa drove out Nino Visconti and annexed Gallura (held to 1323–1324)', note_zh='比萨逐尼诺·维斯孔蒂并吞并加卢拉（据有至1323—1324年）')),
       ((LOG, ARB, 'merged_into'), dict(start='1259', certainty=PR, source=SRCR[LOG], note_en='Divided among Arborea, the Doria and the commune of Sassari after Adelasia\'s death', note_zh='阿德拉西娅卒后为阿尔博雷亚、多里亚家族与萨萨里公社所分')),
       ((ARB, ARAC, 'vassal_of'), dict(start='1323', end='1353', certainty=C, source=SRCR[ARB], note_en='Hugh II did homage to James II and held Arborea as a fief of the Crown of Aragon (Ph2 d, D6 a)', note_zh='乌格二世向海梅二世臣服，以阿尔博雷亚为阿拉贡联合王国之封地（Ph2 d，D6 a）')),
       ((ARB, ARAC, 'merged_into'), dict(start='1420', certainty=C, source=SRCR[ARB], note_en='William of Narbonne sold his rights to Alfonso V for 100,000 florins', note_zh='纳博讷之威廉以十万弗罗林将权利售予阿方索五世'))]
for args, kw in REL:
    d.add_relation(*args, **kw)
UN = [d.add_union('Cagliari and Arborea (1214–1217)', '卡利亚里与阿尔博雷亚（1214—1217年）', [(CAG, 1214, 1217), (ARB, 1214, 1217)], source=SRC_J,
                  note_en='Barisone III of Arborea, judge of Cagliari as Torchitorio IV by his marriage to Benedetta, until his death (1217)', note_zh='阿尔博雷亚之巴里索内三世因娶贝内代塔而为卡利亚里裁判官托尔基托里奥四世，至其卒（1217年）'),
      d.add_union('Gallura and Logudoro (1236–1238)', '加卢拉与鲁古多罗（1236—1238年）', [(GAL, 1236, 1238), (LOG, 1236, 1238)], source=SRC_J,
                  note_en='Ubaldo Visconti, judge of Gallura and, by his marriage to Adelasia, of Logudoro, until his death (1238)', note_zh='乌巴尔多·维斯孔蒂为加卢拉裁判官，并因娶阿德拉西娅为鲁古多罗裁判官，至其卒（1238年）')]

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs, p, py, pen, pzh):
    return M(a, ay, f'Cliopatria "{name}" {yrs}', f'Cliopatria“{name}”{yrs}年', p, py, pen, pzh, **G)
RV, RP = 'Republic of Venice', 'Republic of Pisa'
DG = ('the dogado and the lagoon', '总督领地与潟湖')
MEAS = {
  VEN: [MG(2.5, 730, RV, '705–859', 0.05, 730, *DG), MG(2.5, 740, RV, '705–859', 0.05, 740, *DG), MG(2.5, 800, RV, '705–859', 0.06, 800, *DG),
        MG(2.5, 900, RV, '887–921', 0.07, 900, *DG), MG(7, 1030, RV, '1000–1033', 0.1, 1030, 'the dogado with Istrian and Dalmatian towns', '总督领地连同伊斯特拉与达尔马提亚城镇'),
        MG(7, 1150, RV, '1147–1151', 0.12, 1150, 'the dogado with Istrian and Dalmatian towns', '总督领地连同伊斯特拉与达尔马提亚城镇'),
        MG(7, 1190, RV, '1188–1205', 0.15, 1190, 'the city of about 70,000 and its dependencies', '约七万人之城市及其属地'),
        MG(52.6, 1450, RV, '1450–1452', 1.5, 1450, 'the Terraferma, Dalmatia and the Stato da Màr', '大陆领地、达尔马提亚与海上领地'),
        MG(63.8, 1550, RV, '1526–1563', 2, 1550, 'the Terraferma and the overseas possessions', '大陆领地与海外属地'),
        MG(49.6, 1620, RV, '1600–1644', 2, 1620, 'after the loss of Cyprus', '失塞浦路斯后'),
        MG(65, 1695, RV, '1691–1695', 1.9, 1695, 'with the Morea', '连同摩里亚'),
        MG(45.3, 1760, RV, '1748–1795', 2.3, 1760, 'the Terraferma, Dalmatia and the Ionian Islands', '大陆领地、达尔马提亚与伊奥尼亚群岛')],
  PIS: [MG(13.8, 1150, RP, '1085–1187', 0.15, 1150, 'the city and contado with Elba and the Sardinian and Corsican holdings', '城市与周边连同厄尔巴及撒丁、科西嘉属地'),
        MG(27.6, 1215, RP, '1210–1226', 0.25, 1215, 'with Pisan Sardinia and Corsica', '连同比萨之撒丁与科西嘉领地'),
        MG(27.7, 1270, RP, '1260–1394', 0.25, 1270, 'with Pisan Sardinia', '连同比萨之撒丁领地'),
        MG(27.7, 1300, RP, '1260–1394', 0.2, 1300, 'with Gallura and Castel di Castro', '连同加卢拉与卡斯特罗堡'),
        MG(27.7, 1320, RP, '1260–1394', 0.18, 1320, 'before the loss of Sardinia (1323–1326)', '失撒丁岛（1323—1326年）以前'),
        M(5, 1335, 'the contado, Elba and Piombino after the loss of Sardinia; estimate (Cliopatria still draws 27.7)', '失撒丁岛后之周边、厄尔巴与皮翁比诺；估计（Cliopatria仍绘27.7）', 0.15, 1335, 'the city and contado', '城市与周边'),
        M(5, 1370, 'the contado, Elba and Piombino; estimate', '周边、厄尔巴与皮翁比诺；估计', 0.12, 1370, 'after the Black Death', '黑死病之后'),
        MG(2.6, 1395, RP, '1395–1401', 0.1, 1395, 'the city and contado', '城市与周边'),
        M(2, 1406, 'the city and part of the contado under siege; estimate', '受围之城市及部分周边；估计', 0.06, 1406, 'the besieged city', '受围之城')],
  P2: [M(2.5, 1500, 'Pisa and its contado without Livorno; estimate, Cliopatria draws no layer', '比萨及其周边，不含里窝那；估计，Cliopatria无图层', 0.07, 1500, 'the city and contado', '城市与周边')],
  CAG: [MG(10.3, 1100, 'Giudicato of Cagliari', '1018–1176', 0.12, 1100, 'southern Sardinia', '撒丁岛南部'),
        M(10.3, 1200, 'southern Sardinia; estimate (Cliopatria\'s layer ends in 1187)', '撒丁岛南部；估计（Cliopatria图层止于1187年）', 0.13, 1200, 'southern Sardinia', '撒丁岛南部'),
        M(10.3, 1240, 'southern Sardinia; estimate', '撒丁岛南部；估计', 0.12, 1240, 'southern Sardinia', '撒丁岛南部')],
  GAL: [MG(4.6, 1150, 'Giudicato of Gallura', '1018–1205', 0.04, 1150, 'north-eastern Sardinia', '撒丁岛东北部'),
        MG(4.6, 1208, 'Giudicato of Gallura', '1206–1209', 0.045, 1208, 'north-eastern Sardinia', '撒丁岛东北部')],
  LOG: [MG(8.2, 1100, 'Giudicato of Logudoro', '1072–1249', 0.08, 1100, 'north-western Sardinia', '撒丁岛西北部'),
        MG(8.2, 1200, 'Giudicato of Logudoro', '1072–1249', 0.09, 1200, 'north-western Sardinia', '撒丁岛西北部'),
        MG(8.2, 1250, 'Giudicato of Logudoro', '1250–1259', 0.085, 1250, 'north-western Sardinia', '撒丁岛西北部')],
  ARB: [MG(3.9, 1100, 'Giudicato of Arborea', '1072–1325', 0.05, 1100, 'western Sardinia', '撒丁岛西部'),
        MG(3.9, 1160, 'Giudicato of Arborea', '1072–1325', 0.055, 1160, 'western Sardinia', '撒丁岛西部'),
        MG(3.9, 1200, 'Giudicato of Arborea', '1072–1325', 0.06, 1200, 'western Sardinia', '撒丁岛西部'),
        MG(3.9, 1300, 'Giudicato of Arborea', '1072–1325', 0.065, 1300, 'western Sardinia with the thirds of Cagliari and Logudoro', '撒丁岛西部连同卡利亚里与鲁古多罗之三分之一'),
        MG(4.1, 1330, 'Giudicato of Arborea', '1326–1343', 0.07, 1330, 'western Sardinia', '撒丁岛西部'),
        MG(26.1, 1380, 'Giudicato of Arborea', '1375–1414', 0.15, 1380, 'most of the island', '全岛大部'),
        MG(26.1, 1400, 'Giudicato of Arborea', '1375–1414', 0.14, 1400, 'most of the island', '全岛大部'),
        M(6, 1415, 'the north around Sassari; estimate (Cliopatria still draws 26.1)', '萨萨里一带之北部；估计（Cliopatria仍绘26.1）', 0.05, 1415, 'the north', '北部')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (VEN, PIS, P2, CAG, GAL, LOG, ARB)
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows = ph_rows(pid_)
    assert len(rows) == len(MEAS[pid_]), (pid_, len(rows), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Election of Orso Ipato', '奥尔索·伊帕托当选', 'evt.succession', 726, 726, [(VEN, 'party', ST_), (BYZ, 'affected', '')],
     'The communities of the lagoon, opposing Leo III\'s iconoclasm, chose Orso Ipato as their duke at Heraclea (726), the first doge attested by history.', '潟湖诸社群反对利奥三世之破坏圣像，于赫拉克利亚推奥尔索·伊帕托为公爵（726年），为首位有史可证之总督。', {'source': SRC_V}),
    ('Murder of Orso Ipato', '奥尔索·伊帕托遇害', 'evt.assassination', 737, 737, [(VEN, 'party', PH_)],
     'Orso Ipato was killed in a civil conflict between Heraclea and Jesolo (737); annual magistri militum replaced the doge until 742.', '奥尔索·伊帕托于赫拉克利亚与耶索洛之内争中遇害（737年）；至742年以年任军事长官代总督。', {'certainty': PR, 'source': SRC_V}),
    ('Pactum Lotharii', '洛泰尔协定', 'evt.treaty', 840, 840, [(VEN, 'party', PH_)],
     'Lothair I and doge Pietro Tradonico concluded a treaty of trade and mutual defence (840), the first in which Venice acted on its own; the doge\'s title dropped "province" (Britannica: by 840–841 the doge negotiated in his own name).',
     '洛泰尔一世与总督彼得罗·特拉多尼科缔结商贸与共同防御条约（840年），为威尼斯首次自主缔约；总督称号去“行省”之名（不列颠百科：至840—841年总督已以自身名义谈判）。', {'wikidata': 'Q3888694', 'source': SRC_V}),
    ('Revolt against Pietro IV Candiano', '反彼得罗四世·坎迪亚诺之起事', 'evt.revolt', 976, 976, [(VEN, 'party', PH_)],
     'Citizens set fire to the ducal palace and killed Pietro IV Candiano and his son (976); Pietro I Orseolo was elected in his place.', '市民焚总督府，杀彼得罗四世·坎迪亚诺及其子（976年）；彼得罗一世·奥尔塞奥洛继任。', {'source': SRC_V}),
    ('Golden Bull of 1082', '1082年金玺诏书', 'evt.treaty', 1082, 1082, [(VEN, 'party', PH_), (BYZ, 'party', '')],
     'Alexios I granted the Venetians tax-free trade throughout the Byzantine Empire and a quarter in Constantinople in return for their fleet against the Normans (1082; some date it 1084 or 1092).', '阿历克塞一世以威尼斯舰队助抗诺曼人，授予其于拜占庭全境免税贸易及君士坦丁堡商区（1082年；或作1084或1092年）。', {'certainty': PR, 'source': SRC_V}),
    ('Constitutional reform of 1172', '1172年体制改革', 'evt.reform', 1172, 1172, [(VEN, 'party', PH_)],
     'After the murder of Vitale II Michiel, an electoral commission of the Great Council chose Sebastiano Ziani (1172): the doge became the commune\'s official (Britannica, D4 a).', '维塔莱二世·米基耶尔遇害后，大议会之选举委员会推选塞巴斯蒂亚诺·贾尼（1172年）：总督成为公社之官员（不列颠百科，D4 a）。', {'source': SRC_V}),
    ('Treaty of Venice (1177)', '威尼斯和约（1177年）', 'evt.treaty', 1177, 1177, [(VEN, 'party', ''), (HRE, 'party', '')],
     'Frederick I and Pope Alexander III made peace at Venice under Sebastiano Ziani\'s mediation (1177).', '腓特烈一世与教宗亚历山大三世在塞巴斯蒂亚诺·贾尼斡旋下于威尼斯议和（1177年）。', {'wikidata': 'Q788050', 'source': SRC_V}),
    ('Serrata of the Great Council', '大议会封闭', 'evt.reform', 1297, 1297, [(VEN, 'party', '')],
     'The Great Council was enlarged to more than 1,000 members drawn from the families sitting in it (February 1297), the start of a closure of the patriciate that took a century (Britannica).', '大议会扩至千余名出自在任家族之成员（1297年2月），贵族阶层之封闭由此开始，历时百年（不列颠百科）。', {'wikidata': 'Q3957986', 'source': SRC_V}),
    ('War of Chioggia', '基奥贾战争', 'evt.war', 1378, 1381, [(VEN, 'party', ''), (GEN, 'party', ''), ('P00367', 'party', '')],
     'Genoa, Hungary, Padua and Aquileia against Venice; the Genoese fleet took Chioggia (1379) and was trapped and forced to surrender (1380); the Peace of Turin (1381).', '热那亚、匈牙利、帕多瓦与阿奎莱亚对威尼斯之战；热那亚舰队取基奥贾（1379年）后被困而降（1380年）；都灵和约（1381年）。', {'wikidata': 'Q1074467', 'source': SRC_V}),
    ('Battle of Agnadello', '阿尼亚代洛战役', 'evt.battle', 1509, 1509, [(VEN, 'party', PH_), ('P00339', 'party', '')],
     'Louis XII\'s army of the League of Cambrai routed the Venetians (14 May 1509); Venice lost the Terraferma for a time and recovered most of it by 1516.', '路易十二所率康布雷同盟军大败威尼斯军（1509年5月14日）；威尼斯一度尽失大陆领地，至1516年收复大部。', {'wikidata': 'Q1754732', 'source': SRC_V}),
    ('Ottoman–Venetian War (1570–1573)', '奥斯曼—威尼斯战争（1570—1573年）', 'evt.war', 1570, 1573, [(VEN, 'party', PH_), (OTT, 'party', '')],
     'The Ottomans conquered Cyprus (1570–1571) despite the Holy League\'s victory at Lepanto; by the peace of 7 March 1573 Venice ceded the island and paid an indemnity.', '奥斯曼征服塞浦路斯（1570—1571年），神圣同盟虽胜于勒班陀；依1573年3月7日之和约威尼斯割岛并赔款。', {'wikidata': 'Q961430', 'source': SRC_V}),
    ('Surrender of Candia', '坎迪亚投降', 'evt.siege', 1669, 1669, [(VEN, 'party', PH_), (OTT, 'party', '')],
     'Francesco Morosini surrendered Candia after a siege of twenty-one years (September 1669), ending the War of Candia (1645–1669) with the loss of Crete.', '弗朗切斯科·莫罗西尼于二十一年围城后献坎迪亚（1669年9月），坎迪亚战争（1645—1669年）以失克里特告终。', {'source': SRC_V}),
    ('Morean War', '摩里亚战争', 'evt.war', 1684, 1699, [(VEN, 'party', ''), (OTT, 'party', '')],
     'Venice, in the Holy League, conquered the Morea under Francesco Morosini (1685–1687), confirmed at Karlowitz (1699).', '威尼斯加入神圣同盟，由弗朗切斯科·莫罗西尼征服摩里亚（1685—1687年），经卡尔洛维茨和约确认（1699年）。', {'wikidata': 'Q2309409', 'source': SRC_V}),
    ('Treaty of Passarowitz', '帕萨罗维茨条约', 'evt.treaty', 1718, 1718, [(VEN, 'party', PH_), (OTT, 'party', ''), (AUS, 'party', '')],
     'Venice confirmed the loss of the Morea and kept its Dalmatian and Ionian gains (21 July 1718).', '威尼斯确认失摩里亚，保有达尔马提亚与伊奥尼亚之所得（1718年7月21日）。', {'wikidata': 'Q211395', 'source': SRC_V}),
    ('Fall of the Republic of Venice', '威尼斯共和国灭亡', 'evt.annexation', 1797, 1797, [(VEN, 'affected', EN_), ('P00904', 'party', ''), (AUS, 'party', '')],
     'Under Bonaparte\'s ultimatum the Great Council voted its own dissolution and Ludovico Manin abdicated (12 May 1797); French troops entered the city and the Treaty of Campo Formio gave Venice to Austria (17 October 1797).', '在波拿巴之最后通牒下大议会议决自行解散，卢多维科·马宁逊位（1797年5月12日）；法军入城，《坎波福米奥条约》以威尼斯归奥地利（1797年10月17日）。', {'wikidata': 'Q3649504', 'source': SRC_V}),
    ('Diploma of Henry IV for Pisa', '亨利四世致比萨之特许状', 'evt.constitution', 1081, 1081, [(PIS, 'party', ST_), (HRE, 'party', '')],
     'Henry IV confirmed the customs of Pisa, recognised its consuls and promised to name no marquis of Tuscany without the Pisans\' consent (1081; D1 a).', '亨利四世确认比萨之习惯法，承认其执政官，并许诺未经比萨人同意不任命托斯卡纳边疆伯（1081年；D1 a）。', {'certainty': PR, 'source': SRC_P}),
    ('Mahdia campaign of 1087', '1087年马赫迪亚远征', 'evt.siege', 1087, 1087, [(PIS, 'party', '')],
     'A Pisan and Genoese fleet sacked the Zirid capital Mahdia (1087); the spoils paid for Pisa cathedral.', '比萨与热那亚舰队洗劫齐里王朝都城马赫迪亚（1087年）；所获用以兴建比萨主教座堂。', {'wikidata': 'Q2079072', 'source': SRC_P}),
    ('Balearic Islands expedition (1113–1115)', '巴利阿里群岛远征（1113—1115年）', 'evt.invasion', 1113, 1115, [(PIS, 'party', '')],
     'A Pisan-led crusade with Catalan allies took Ibiza and Palma (1114–1115), celebrated in the Liber Maiolichinus.', '比萨主导、加泰罗尼亚盟友参与之十字军取伊维萨与帕尔马（1114—1115年），为《马略卡之书》所颂。', {'wikidata': 'Q2472795', 'source': SRC_P}),
    ('First podestà of Pisa', '比萨首任督政官', 'evt.reform', 1190, 1190, [(PIS, 'party', PH_)],
     'Tedice della Gherardesca took office as the first podestà of Pisa (29 July 1190), in place of the consuls (itwiki).', '泰迪切·德拉盖拉尔代斯卡就任比萨首任督政官（1190年7月29日），取代执政官（意大利文维基）。', {'certainty': PR, 'source': SRC_P}),
    ('Rising of the Popolo in Pisa (1254)', '比萨平民起事（1254年）', 'evt.revolt', 1254, 1254, [(PIS, 'party', PH_)],
     'After a popular rising the Popolo was institutionalised with a captain of the people and the Anziani beside the podestà (1254; itwiki).', '平民起事后，平民政府制度化，于督政官之外设人民长官与长老会（1254年；意大利文维基）。', {'certainty': PR, 'source': SRC_P}),
    ('Siege of Santa Igia', '圣伊贾之围', 'evt.siege', 1257, 1258, [(CAG, 'affected', EN_), (PIS, 'party', ''), (ARB, 'party', ''), (GAL, 'party', '')],
     'Pisa, Arborea, Gallura and the Della Gherardesca besieged and destroyed Santa Igia, capital of Cagliari (1258), and divided the judicate.', '比萨、阿尔博雷亚、加卢拉与德拉盖拉尔代斯卡家族围攻并摧毁卡利亚里都城圣伊贾（1258年），瓜分其地。', {'source': SRCR[CAG]}),
    ('Battle of Meloria (1284)', '梅洛里亚海战（1284年）', 'evt.battle', 1284, 1284, [(PIS, 'party', PH_), (GEN, 'party', '')],
     'The Genoese fleet destroyed the Pisan fleet off the Meloria shoals (6 August 1284) and took thousands of prisoners; Pisa\'s sea power never recovered.', '热那亚舰队于梅洛里亚浅滩外歼灭比萨舰队（1284年8月6日），俘数千人；比萨海上力量自此不振。', {'wikidata': 'Q118951', 'source': SRC_P}),
    ('Pisa expels Nino Visconti', '比萨逐尼诺·维斯孔蒂', 'evt.annexation', 1288, 1288, [(GAL, 'affected', EN_), (PIS, 'party', '')],
     'After the fall of Count Ugolino the Pisans drove out Nino Visconti and annexed Gallura (1288).', '乌戈利诺伯爵倒台后，比萨人逐尼诺·维斯孔蒂并吞并加卢拉（1288年）。', {'source': SRCR[GAL]}),
    ('Louis IV takes Pisa', '路易四世取比萨', 'evt.siege', 1327, 1327, [(PIS, 'affected', EN_)],
     'Louis IV besieged and took Pisa (October 1327) and made Castruccio Castracani its lord (1328) (D2 a).', '路易四世围取比萨（1327年10月），以卡斯特鲁乔·卡斯特拉卡尼为其领主（1328年）（D2 a）。', {'certainty': PR, 'source': SRC_P}),
    ('Pisan rising of 1329', '1329年比萨起事', 'evt.revolt', 1329, 1329, [(PIS, 'party', ST_)],
     'The Pisans rose against the imperial vicar (June 1329) and elected Count Fazio della Gherardesca captain (Britannica).', '比萨人起而反帝国代理人（1329年6月），推法乔·德拉盖拉尔代斯卡伯爵为长官（不列颠百科）。', {'certainty': PR, 'source': SRC_P}),
    ('Murder of Pietro Gambacorta', '彼得罗·甘巴科尔塔遇害', 'evt.coup', 1392, 1392, [(PIS, 'party', PH_)],
     'Jacopo d\'Appiano had Pietro Gambacorta and his sons killed (October 1392) and made himself lord of Pisa.', '雅科波·达皮亚诺杀彼得罗·甘巴科尔塔及其子（1392年10月），自立为比萨领主。', {'source': SRC_P}),
    ('Sale of Pisa to Gian Galeazzo Visconti', '比萨售予吉安·加莱亚佐·维斯孔蒂', 'evt.annexation', 1399, 1399, [(PIS, 'affected', EN_), (MIL, 'party', '')],
     'Gherardo Appiani sold Pisa and its contado to Gian Galeazzo Visconti for 200,000 florins and kept Piombino (13 February 1399).', '杰拉尔多·阿皮亚尼以二十万弗罗林将比萨及其周边售予吉安·加莱亚佐·维斯孔蒂，保有皮翁比诺（1399年2月13日）。', {'source': SRC_P}),
    ('Florentine conquest of Pisa (1405–1406)', '佛罗伦萨征服比萨（1405—1406年）', 'evt.siege', 1405, 1406, [(PIS, 'affected', EN_), (FLO, 'party', '')],
     'Gabriele Maria Visconti sold Pisa to Florence (1405); the Pisans rose, restored the commune and held out until the city fell (9 October 1406).', '加布里埃莱·马里亚·维斯孔蒂将比萨售予佛罗伦萨（1405年）；比萨人起事，恢复公社，坚守至城陷（1406年10月9日）。', {'source': SRC_P + ';' + BR_PIS}),
    ('Pisan revolt of 1494', '1494年比萨起事', 'evt.revolt', 1494, 1494, [(P2, 'party', ST_), (FLO, 'affected', '')],
     'At Charles VIII\'s entry (9 November 1494) the Pisans expelled the Florentine officials and proclaimed their liberty.', '查理八世入城时（1494年11月9日），比萨人逐佛罗伦萨官员，宣告自由。', {'source': ';'.join((IT, BR_PIS, SNS))}),
    ('Siege of Pisa (1509)', '比萨之围（1509年）', 'evt.siege', 1509, 1509, [(P2, 'affected', EN_), (FLO, 'party', '')],
     'Starved by the Florentine blockade organised with Machiavelli\'s militia, Pisa surrendered (8 June 1509).', '在马基雅维利所组民兵参与之佛罗伦萨封锁下饥困，比萨投降（1509年6月8日）。', {'source': ';'.join((IT, BR_PIS, SNS))}),
    ('Gregory VII\'s letter to the Sardinian judges', '格里高利七世致撒丁裁判官书', 'evt.religious', 1073, 1073, [(CAG, 'party', ''), (GAL, 'party', ''), (LOG, 'party', ''), (ARB, 'party', '')],
     'From Capua (14 October 1073) Gregory VII wrote to Marianus of Torres, Orzocco of Arborea, Orzocco of Cagliari and Constantine of Gallura, "iudices Sardiniae", announcing his legate (Registrum I, 29).', '格里高利七世自卡普阿（1073年10月14日）致函托雷斯之马里亚诺、阿尔博雷亚之奥尔佐科、卡利亚里之奥尔佐科与加卢拉之康斯坦丁四位“撒丁岛裁判官”，告以遣使（《书信集》I, 29）。', {'source': ';'.join((W, G7))}),
    ('Coronation of Barisone II of Arborea', '阿尔博雷亚之巴里索内二世加冕', 'evt.succession', 1164, 1164, [(ARB, 'party', '')],
     'Frederick I crowned Barisone II of Arborea king of Sardinia at Pavia (1164), a title he could not make good.', '腓特烈一世于帕维亚加冕阿尔博雷亚之巴里索内二世为撒丁国王（1164年），然其未能实现此号。', {'certainty': PR, 'source': SRCR[ARB]}),
    ('Marriage of Elena of Gallura and Lamberto Visconti', '加卢拉之埃莱娜与兰贝托·维斯孔蒂成婚', 'evt.succession', 1207, 1207, [(GAL, 'party', PH_)],
     'The heiress Elena married the Pisan Lamberto Visconti (1207), who repelled William I of Cagliari and founded the Visconti line of Gallura.', '女继承人埃莱娜嫁比萨人兰贝托·维斯孔蒂（1207年），后者击退卡利亚里之威廉一世，开加卢拉之维斯孔蒂一支。', {'source': SRCR[GAL]}),
    ('Arborea becomes a fief of Aragon', '阿尔博雷亚成为阿拉贡封地', 'evt.treaty', 1323, 1323, [(ARB, 'party', PH_), (ARAC, 'party', '')],
     'Hugh II of Arborea did homage to James II of Aragon and joined the conquest of Pisan Sardinia (1323; D6 a).', '阿尔博雷亚之乌格二世向阿拉贡之海梅二世臣服，参与征服比萨之撒丁领地（1323年；D6 a）。', {'source': SRCR[ARB]}),
    ('Aragonese conquest of Sardinia', '阿拉贡征服撒丁岛', 'evt.invasion', 1323, 1326, [(ARAC, 'party', ''), (ARB, 'party', ''), (PIS, 'affected', '')],
     'The infante Alfonso took Villa di Chiesa and Castel di Castro from Pisa (1323–1324); Pisa gave up its last Sardinian holdings (1326).', '王子阿方索自比萨手中取维拉迪基耶萨与卡斯特罗堡（1323—1324年）；比萨放弃其最后之撒丁属地（1326年）。', {'wikidata': 'Q3403866', 'source': SRCR[ARB] + ';' + SRC_P}),
    ('Sardinian–Aragonese war', '撒丁—阿拉贡战争', 'evt.war', 1353, 1420, [(ARB, 'party', PH_), (ARAC, 'party', '')],
     'Marianus IV of Arborea went to war with the Crown of Aragon (1353), conquered most of the island and was continued by Hugh III, Eleanor and Brancaleone Doria, until Sanluri (1409) and the sale of 1420.', '阿尔博雷亚之马里亚诺四世对阿拉贡联合王国开战（1353年），征服全岛大部，乌格三世、埃莱奥诺拉与布兰卡莱奥内·多里亚继之，至桑卢里（1409年）与1420年之出售。', {'wikidata': 'Q21190134', 'source': SRCR[ARB]}),
    ('Carta de Logu', '地方法典', 'evt.constitution', 1392, 1392, [(ARB, 'party', '')],
     'Eleanor promulgated the Carta de Logu, the code of Arborea in Sardinian, later extended to the whole island and in force until 1827.', '埃莱奥诺拉颁布以撒丁语写成之阿尔博雷亚法典《地方法典》，后推行全岛，施行至1827年。', {'source': SRCR[ARB]}),
    ('Battle of Sanluri', '桑卢里战役', 'evt.battle', 1409, 1409, [(ARB, 'party', PH_), (ARAC, 'party', '')],
     'Martin the Younger of Sicily defeated the army of William of Narbonne at Sanluri (30 June 1409); Oristano surrendered the next year.', '西西里之小马丁于桑卢里击败纳博讷之威廉之军（1409年6月30日）；次年奥里斯塔诺投降。', {'wikidata': 'Q1762486', 'place_id': 'place.sanluri', 'source': SRCR[ARB]}),
    ('Sale of Arborea to Aragon', '阿尔博雷亚售予阿拉贡', 'evt.annexation', 1420, 1420, [(ARB, 'affected', EN_), (ARAC, 'party', '')],
     'William of Narbonne sold his rights in Arborea to Alfonso V for 100,000 florins (1420).', '纳博讷之威廉以十万弗罗林将其于阿尔博雷亚之权利售予阿方索五世（1420年）。', {'source': SRCR[ARB]})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    links = [(p_, ro or 'affected', mk) for p_, ro, mk in links]
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
for eid, pid_, role, mk, nen, nzh in [
        ('E03165', VEN, 'party', '', 'Venice led the Fourth Crusade\'s fleet under Enrico Dandolo', '威尼斯在恩里科·丹多洛率领下为第四次十字军提供舰队'),
        ('E03442', VEN, 'affected', '', 'The Venetian quarter and fleet fought in the defence; the bailo was executed', '威尼斯商区与舰队参与守城；威尼斯驻节官被处决')]:
    if not any(x['event_id'] == eid and x['polity_id'] == pid_ for x in d.t['event_polities']):
        d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=SRC_V)

# ------------------------------------------------------------------ 8. flags (§7c, strict): the banner of St Mark; none for Pisa and the judicates (notes/scripts/s263_flag_check.py)
d.add_flag(VEN, start=1280, end=1797, start_precision=CI, commons_file='Flag of Most Serene Republic of Venice.svg', evidence='attested', source=SRC_V,
           name_en='Banner of St Mark', name_zh='圣马可旗', certainty=PR,
           note_en='The winged lion of St Mark on red, with six tails for the sestieri; the first recorded use of the lion on a red field dates from the late 13th century '
                   '(enwiki "Flag of the Republic of Venice", after the Genoese annals); a "triumphale vexillum" of 998 is not described. The book was replaced by a '
                   'sword in war; the Commons drawing is an early modern form.',
           note_zh='红底圣马可飞狮，六条燕尾代表六区；狮子红底旗之首次使用记载见于13世纪末（英文维基“威尼斯共和国国旗”，据热那亚编年史）；998年之“凯旋旗”未述其形制。战时以剑代书；维基共享资源之图为近代早期样式。')

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
for kw in [
        dict(name_en='Byzantine Venetia (to 726)', name_zh='拜占庭之威尼西亚（至726年）', type='colony', start=568, end=726, start_precision=CI, admin_polity_ids=BYZ, present_day_codes='ITA', certainty=PR, source=SRC_V,
             note_en='The lagoon communities of the province of Venetia under the exarch of Ravenna and its magistri militum (Mauricius, 639; Marcellus), after the Lombard invasion (568), until the first doge (726).',
             note_zh='伦巴第入侵（568年）后威尼西亚行省之潟湖诸社群，属拉韦纳总督及其军事长官（毛里修斯，639年；马尔切卢斯），至首任总督（726年）。'),
        dict(name_en='Byzantine Sardinia (to the judicates)', name_zh='拜占庭之撒丁岛（至裁判官国）', type='colony', start=534, end=1000, end_precision=CI, admin_polity_ids=BYZ, present_day_codes='ITA', certainty=PR, source=SRC_J,
             note_en='The province of Sardinia of the Exarchate of Africa, governed by a iudex provinciae at Cagliari, then an archontate cut off from Constantinople after the Arab conquest of Sicily, from which the four judicates grew.',
             note_zh='非洲总督区之撒丁行省，由驻卡利亚里之行省法官治理，阿拉伯征服西西里后与君士坦丁堡隔绝而成执政官区，四裁判官国由此而生。'),
        dict(name_en='Venetian Crete (Kingdom of Candia)', name_zh='威尼斯之克里特（坎迪亚王国）', type='colony', start=1211, end=1669, admin_polity_ids=VEN, present_day_codes='GRC', certainty=C, source=SRC_V,
             note_en='Bought from Boniface of Montferrat (1204) and settled from 1211, governed by a duke at Candia; lost in the War of Candia (1669). Venetian colonies are recorded i1 (X1018).',
             note_zh='购自蒙费拉之卜尼法斯（1204年），1211年起殖民，由驻坎迪亚之公爵治理；坎迪亚战争中失去（1669年）。威尼斯殖民地记为i1（X1018）。'),
        dict(name_en='Venetian Cyprus', name_zh='威尼斯之塞浦路斯', type='colony', start=1489, end=1571, admin_polity_ids=VEN, native_polity_id=CYP, present_day_codes='CYP', certainty=C, source=SRC_V,
             note_en='Governed through Queen Catherine Cornaro from 1474 and annexed in 1489; conquered by the Ottomans (1570–1571).', note_zh='1474年起经王后卡特琳娜·科尔纳罗治理，1489年吞并；为奥斯曼所征服（1570—1571年）。'),
        dict(name_en='Venetian Dalmatia and Albania', name_zh='威尼斯之达尔马提亚与阿尔巴尼亚', type='colony', start=1420, end=1797, admin_polity_ids=VEN, present_day_codes='HRV;MNE;ALB', certainty=C, source=SRC_V,
             note_en='The Dalmatian towns bought from Ladislaus of Naples (1409) and held from 1420, with Venetian Albania (the Bay of Kotor), under a provveditore generale.', note_zh='购自那不勒斯之拉迪斯拉斯（1409年）、1420年起据有之达尔马提亚诸城，连同威尼斯阿尔巴尼亚（科托尔湾），由总督察治理。'),
        dict(name_en='Venetian Ionian Islands', name_zh='威尼斯之伊奥尼亚群岛', type='colony', start=1386, end=1797, admin_polity_ids=VEN, present_day_codes='GRC', certainty=C, source=SRC_V,
             note_en='Corfu from 1386, Zakynthos (1485), Cephalonia (1500) and Lefkada (1684), under a provveditore generale da Mar at Corfu.', note_zh='1386年起之科孚，扎金索斯（1485年）、凯法利尼亚（1500年）与莱夫卡斯（1684年），由驻科孚之海上总督察治理。'),
        dict(name_en='Kingdom of the Morea', name_zh='摩里亚王国', type='colony', start=1688, end=1715, admin_polity_ids=VEN, present_day_codes='GRC', certainty=C, source=SRC_V,
             note_en='The Peloponnese conquered by Morosini (1685–1687), governed by a provveditore generale until the Ottoman reconquest (1715).', note_zh='莫罗西尼征服之伯罗奔尼撒（1685—1687年），由总督察治理，至奥斯曼复取（1715年）。'),
        dict(name_en='Pisan Sardinia (Castel di Castro and Gallura)', name_zh='比萨之撒丁领地（卡斯特罗堡与加卢拉）', type='colony', start=1258, end=1324, admin_polity_ids=PIS, native_polity_id=GAL, present_day_codes='ITA', certainty=C, source=SRC_P + ';' + SRC_J,
             note_en='Castel di Castro (Cagliari) and its district from the partition of 1258, Gallura from 1288 and the Della Gherardesca third, governed by Pisan castellans and captains until the Aragonese conquest (1323–1324).',
             note_zh='1258年瓜分所得之卡斯特罗堡（卡利亚里）及其地区，1288年起之加卢拉及德拉盖拉尔代斯卡之三分之一，由比萨城堡长官与长官治理，至阿拉贡征服（1323—1324年）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Byzantine Venetia and the traditional doges (697–726)', '拜占庭之威尼西亚与传统所列总督（697—726年）', 697, 726, CI, '', 'i1', VEN, SRC_V,
         'Tested (S263): Paolo Lucio Anafesto (697) and Marcello Tegalliano, the first doges of the later chronicles, are not accepted by modern scholars; the lagoon was governed by the exarch\'s magistri militum (administration). The polity starts with Orso Ipato (726).',
         '已检验（S263）：后世编年史之首二任总督保罗·卢乔·安纳费斯托（697年）与马尔切洛·特加利亚诺不为今人所采；潟湖由总督之军事长官治理（属地）。政体自奥尔索·伊帕托（726年）始。'),
        ('Visconti lordship of Pisa (1399–1405)', '维斯孔蒂家族之比萨领地（1399—1405年）', 1399, 1405, '', '', 'i1', MIL, SRC_P,
         'Tested (S263, D2 a): bought by Gian Galeazzo Visconti and ruled as part of his dominions; on his death (1402) the inherited lordship of his illegitimate son Gabriele Maria, under his brothers\' regency and from 1404 French protection (Boucicaut), who sold it to Florence (1405): no Pisan government of its own (the gap in P00441).',
         '已检验（S263，D2 a）：为吉安·加莱亚佐·维斯孔蒂购得，作为其领地之一部治理；其卒（1402年）后为其私生子加布里埃莱·马里亚所继领地，受其兄弟摄政、1404年起受法国（布西科）保护，后售予佛罗伦萨（1405年）：无比萨自身之政府（P00441之中断）。'),
        ('Commune of Sassari (1272–1323)', '萨萨里公社（1272—1323年）', 1272, 1323, CI, '', 'i5_v1', GEN, SRC_J,
         'Tested (S263): the free commune that grew in the ruins of Logudoro, with its own statutes (1294/1316), under Pisan and then Genoese protection with a podestà sent from Genoa (convention of 1294); it submitted to Aragon (1323). The chief magistrate named by the protector fails V1.',
         '已检验（S263）：于鲁古多罗废墟中兴起之自由公社，有其法规（1294/1316年），先受比萨、后受热那亚保护，由热那亚派遣督政官（1294年协定）；后臣服阿拉贡（1323年）。首席长官由保护者任命，不符V1。'),
        ('Marquisate of Oristano (1410–1478)', '奥里斯塔诺侯国（1410—1478年）', 1410, 1478, '', '', 'i5_v3', ARAC, SRC_J,
         'Tested (S263): Leonardo Cubello surrendered Oristano to Aragon and held it with the Goceano as a fief of the Crown, as marquis (1410); his successors had no foreign policy or war of their own until Leonardo de Alagón\'s revolt and defeat at Macomer (1478).',
         '已检验（S263）：莱昂纳多·库贝洛以奥里斯塔诺降于阿拉贡，以侯爵身份连同戈切阿诺作为王室封地据有（1410年）；其继承者无自主之外交与战争，至莱昂纳多·德阿拉贡起事并败于马科梅尔（1478年）。'),
        ('Enzo\'s Kingdom of Sardinia (1238–1249)', '恩佐之撒丁王国（1238—1249年）', 1238, 1249, '', '', 'non_polity', LOG, SRC_J,
         'Tested (S263): Frederick II made his son Enzo king of Sardinia on his marriage to Adelasia (1238); the title gave him no rule beyond Logudoro and his claim on Gallura, which are counted as co-judge rows of Logudoro.',
         '已检验（S263）：腓特烈二世于其子恩佐娶阿德拉西娅时（1238年）封之为撒丁国王；此号未使其统治越出鲁古多罗及其对加卢拉之主张，已作为鲁古多罗之共治裁判官行计入。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-22)
CW = [(VEN, 'Republic of Venice', 'same', 'Q4948', 'Snapshots 705–1796 (2.5 to 65.3 thousand km²; date_check: 705–725 before the first doge)', '快照705—1796年（0.25万至6.53万平方公里；date_check：705—725年早于首任总督）'),
      (PIS, 'Republic of Pisa', 'same', 'Q1365493', 'Snapshots 1010–1401 (2.6 to 27.7; date_check: 1010–1080 before the 1081 start (D1 a); 1327–1328 and 1399–1401 inside the gaps (D2 a); the 27.7 layer after 1326 still draws Sardinia)', '快照1010—1401年（0.26万至2.77万；date_check：1010—1080年早于1081年之起始（D1 a）；1327—1328年与1399—1401年在中断期内（D2 a）；1326年后之2.77万图层仍绘撒丁岛）'),
      (CAG, 'Giudicato of Cagliari', 'same', 'Q2297073', 'Snapshots 866–1187 (10.3; date_check: 866–1057 before the c. 1058 start (D5 a); no layer 1188–1258)', '快照866—1187年（1.03万；date_check：866—1057年早于约1058年之起始（D5 a）；1188—1258年无图层）'),
      (GAL, 'Giudicato of Gallura', 'same', 'Q2723760', 'Snapshots 866–1209 (4.6; date_check: 866–1064 before the c. 1065 start (D5 a); no layer 1210–1288)', '快照866—1209年（0.46万；date_check：866—1064年早于约1065年之起始（D5 a）；1210—1288年无图层）'),
      (LOG, 'Giudicato of Logudoro', 'same', 'Q1761381', 'Snapshots 866–1259 (8.2; date_check: 866–1064 before the c. 1065 start (D5 a))', '快照866—1259年（0.82万；date_check：866—1064年早于约1065年之起始（D5 a））'),
      (ARB, 'Giudicato of Arborea', 'same', 'Q1241847', 'Snapshots 866–1421 (3.9 to 26.1; date_check: 866–1059 before the c. 1060 start (D5 a); 1066–1071 at 12.2; 1410–1420 still draws 26.1)', '快照866—1421年（0.39万至2.61万；date_check：866—1059年早于约1060年之起始（D5 a）；1066—1071年为1.22万；1410—1420年仍绘2.61万）')]
for pid_, name, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B, kept); Western Qin (no. 6: C C C C C C, a typical small state);
# Kamakura shogunate 1221–1274 (no. 5: C B B C B C).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = g('C', 'Limited evidence; a typical small state of its age assumed (G5).', '证据有限；按同期典型小国评定（G5）。')
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
SMW = g('C', 'Local wars of a small state.', '小国之地方战事。')
JUD = g('C', 'A judge with his corona and curatores.', '裁判官与其会议及库拉托雷。')
SAG = g('C', 'Farming, herding and salt; trade through Pisa and Genoa.', '农牧与盐；经比萨与热那亚贸易。')
ROM = g('C', 'Romanesque churches built by the monastic orders.', '修会所建之罗马式教堂。')
SDS = g('C', 'Free peasants, serfs (servi) and a landed elite.', '自由农、农奴与土地精英。')
VT = g('B', 'The Arsenal\'s shipbuilding, Murano glass and printing.', '兵工厂造船、穆拉诺玻璃与印刷。')
RT = {
  VEN: [CC(g('C', 'Salt, fish and lagoon trade.', '盐、鱼与潟湖贸易。'), SMW, OC, NT, g('C', 'An elected duke amid lagoon factions.', '潟湖派系中之民选公爵。'), ORD),
        CC(g('C', 'Salt, fish and lagoon trade.', '盐、鱼与潟湖贸易。'), SMW, OC, NT, g('D', 'Civil strife and annual military governors.', '内争与年任军事长官。'), ORD),
        CC(g('C', 'Growing trade between Byzantium and the Franks.', '拜占庭与法兰克间日增之贸易。'), g('C', 'Held off Pepin\'s attack (810).', '抵御丕平之攻（810年）。'), g('C', 'St Mark\'s relics and the first basilica.', '圣马可遗骨与首座大教堂。'), NT,
           g('C', 'Ducal dynasties contested by blindings and exile.', '以刺目与流放相争之公爵世家。'), ORD),
        CC(g('B', 'A broker of trade between Byzantium and Italy.', '拜占庭与意大利间之贸易中介。'), SMW, OC, NT, g('C', 'Doges deposed and killed in faction fights.', '派系争斗中总督屡遭废杀。'), ORD),
        CC(g('B', 'Adriatic trade and Byzantine privileges.', '亚得里亚海贸易与拜占庭特权。'), g('B', 'Mastered the Adriatic; the Dalmatian expedition (1000).', '控制亚得里亚海；远征达尔马提亚（1000年）。'), OC, NT,
           g('B', 'Councillors checked the doge after 1032.', '1032年后顾问制衡总督。'), ORD),
        CC(g('B', 'Tax-free Byzantine trade and Levantine quarters.', '拜占庭免税贸易与黎凡特商站。'), g('B', 'Fleets for the Crusades and against the Normans.', '为十字军及抗诺曼人出动舰队。'), g('B', 'St Mark\'s Basilica rebuilt.', '重建圣马可大教堂。'), g('B', 'Large galley fleets and the early Arsenal.', '大型桨帆船队与早期兵工厂。'),
           g('B', 'The commune and its councils took shape.', '公社及其议会成形。'), ORD),
        CC(g('B', 'A leading Mediterranean port.', '地中海主要港口。'), g('B', 'Led the Fourth Crusade to Constantinople.', '率第四次十字军攻君士坦丁堡。'), g('B', 'Host of the Peace of Venice (1177).', '威尼斯和约（1177年）之东道。'), g('B', 'The Arsenal and its galleys.', '兵工厂及其桨帆船。'),
           g('B', 'The Great Council and the ducal promissione.', '大议会与总督誓约。'), ORD),
        CC(g('A', 'Hub of trade between Europe and the Levant, with the ducat as a standard gold coin.', '欧洲与黎凡特贸易枢纽，杜卡特金币为通行标准。'),
           g('B', 'Naval power in the Adriatic and Aegean after leading the Fourth Crusade\'s capture of Constantinople (1204).', '主导第四次十字军攻陷君士坦丁堡（1204年）后，称雄亚得里亚海与爱琴海。'),
           g('A', 'Venetian painting, architecture and the Aldine Press (1494) shaped Renaissance Europe.', '威尼斯绘画、建筑与阿尔定出版社（1494年）影响文艺复兴欧洲。'),
           g('B', 'The Arsenal\'s standardised shipbuilding and Murano glass.', '兵工厂标准化造船与穆拉诺玻璃。'),
           g('A', 'A stable constitution: the Great Council, elected doges and checks on personal power for centuries.', '大议会、选举总督与权力制衡，政体稳定数百年。'),
           g('B', 'Prosperous city with hospitals and confraternities (scuole); limited provision in the Stato da Màr.', '城市繁荣，有医院与兄弟会；海外领地保障有限。')),
        CC(g('B', 'Still rich, as Atlantic trade began to draw commerce away.', '仍富庶，然大西洋贸易开始分流商业。'), g('B', 'Survived Cambrai; a share of the victory at Lepanto.', '挺过康布雷战争；分享勒班陀之胜。'),
           g('A', 'Titian, Tintoretto, Palladio and the Venetian presses (Britannica).', '提香、丁托列托、帕拉第奥与威尼斯印刷业（不列颠百科）。'), VT,
           g('A', 'The Senate and Council of Ten governed a stable state (Britannica).', '元老院与十人议会治理稳定之国家（不列颠百科）。'), g('B', 'Scuole, hospitals and grain supply in the city.', '城中之兄弟会、医院与粮食供应。')),
        CC(g('B', 'Manufactures and Levantine trade in slow decline.', '制造业与黎凡特贸易缓慢衰退。'), g('B', 'Held Candia for twenty-one years.', '坚守坎迪亚二十一年。'), g('B', 'Monteverdi and the first public opera houses.', '蒙特威尔第与首批公共歌剧院。'), VT,
           g('B', 'Defied the papal Interdict; a stable oligarchy.', '抗拒教宗禁令；稳定之寡头政体。'), g('B', 'Plague of 1630 met by public health measures.', '以公共卫生措施应对1630年瘟疫。')),
        CC(g('C', 'Trade lost to Atlantic and northern rivals.', '贸易流失于大西洋与北方对手。'), g('B', 'Morosini conquered the Morea.', '莫罗西尼征服摩里亚。'), g('B', 'Baroque Venice and its music.', '巴洛克威尼斯及其音乐。'), NT,
           g('B', 'An orderly but closed patriciate.', '有序然封闭之贵族阶层。'), ORD),
        CC(g('C', 'A regional economy of the Terraferma.', '大陆领地之区域经济。'), g('D', 'Armed neutrality without a fleet able to fight.', '武装中立，无可战之舰队。'), g('B', 'Goldoni, Vivaldi, Canaletto and Tiepolo.', '哥尔多尼、维瓦尔第、卡纳莱托与提埃波罗。'), NT,
           g('C', 'A shrinking patriciate unable to reform.', '日减之贵族阶层无力改革。'), ORD)],
  PIS: [CC(g('B', 'Mediterranean trade and Levantine privileges.', '地中海贸易与黎凡特特权。'), g('B', 'Mahdia, the Crusade and the Balearics.', '马赫迪亚、十字军与巴利阿里。'), g('B', 'The cathedral and the Piazza dei Miracoli begun.', '始建主教座堂与奇迹广场。'), NT,
           g('C', 'Consuls of a self-governing commune.', '自治公社之执政官。'), ORD),
        CC(g('B', 'Sardinian and Levantine trade.', '撒丁与黎凡特贸易。'), g('B', 'Fleets in Sardinia and for the Hohenstaufen.', '于撒丁岛及为霍亨斯陶芬王朝出动舰队。'), g('B', 'The Leaning Tower and Fibonacci\'s Liber Abaci (1202).', '斜塔与斐波那契《计算之书》（1202年）。'), NT,
           g('C', 'Podestà and noble factions.', '督政官与贵族派系。'), ORD),
        CC(g('B', 'Trade and Sardinian silver.', '贸易与撒丁白银。'), g('B', 'Won Cagliari (1258); fought Genoa at sea.', '取卡利亚里（1258年）；海上与热那亚交战。'), g('B', 'Nicola Pisano\'s pulpit (1260).', '尼古拉·皮萨诺之讲坛（1260年）。'), NT,
           g('C', 'The Popolo beside the nobles.', '平民政府与贵族并立。'), ORD),
        CC(g('C', 'Trade lost after Meloria.', '梅洛里亚后贸易流失。'), g('C', 'Defeat at Meloria, wars with Florence and Lucca.', '败于梅洛里亚，与佛罗伦萨及卢卡交战。'), g('B', 'Giovanni Pisano\'s sculpture.', '乔万尼·皮萨诺之雕塑。'), NT,
           g('D', 'Ugolino\'s fall and rule by outside captains.', '乌戈利诺倒台与外来将领之统治。'), ORD),
        CC(g('C', 'A regional port losing Sardinia.', '失撒丁岛之区域港口。'), SMW, OC, NT, g('C', 'Lords from the Donoratico counts.', '多诺拉蒂科诸伯为领主。'), ORD),
        CC(g('C', 'A regional port and its contado.', '区域港口及其周边。'), SMW, g('B', 'The Camposanto frescoes; Pisan scholarship fostered.', '墓园壁画；扶持比萨学术。'), NT, g('C', 'Captains and lords with accord abroad.', '对外修好之长官与领主。'), ORD),
        CC(g('C', 'A port in decline.', '衰落之港口。'), SMW, OC, NT, g('C', 'Factions, imperial vicars and lords.', '派系、帝国代理人与领主。'), g('D', 'The Black Death and its aftermath.', '黑死病及其后果。')),
        CC(g('C', 'A port in decline.', '衰落之港口。'), g('D', 'Too weak to resist Milan and Florence.', '无力抵御米兰与佛罗伦萨。'), OC, NT, g('C', 'A usurping chancellor\'s lordship.', '篡位掌玺官之领主统治。'), ORD),
        CC(g('D', 'A blockaded city.', '受封锁之城。'), g('D', 'Besieged and starved into surrender.', '被围困饿而降。'), OC, NT, g('D', 'A commune restored in war.', '战时恢复之公社。'), g('D', 'Famine during the siege.', '围城中之饥荒。'))],
  P2: [CC(g('D', 'A blockaded city and its contado.', '受封锁之城市及周边。'), g('C', 'Held out fifteen years with foreign help.', '借外援坚守十五年。'), OC, NT, g('C', 'A citizen Signoria at war.', '战时之市民执政团。'), g('D', 'Famine and war damage.', '饥荒与战争破坏。'))],
  CAG: [CC(SAG, SMW, ROM, NT, JUD, SDS), CC(SAG, g('C', 'Wars on the other judicates.', '对其他裁判官国之战。'), ROM, NT, JUD, SDS),
        CC(SAG, g('D', 'Santa Igia besieged and destroyed.', '圣伊贾被围并遭摧毁。'), OC, NT, g('D', 'Pisan interference and contested regencies.', '比萨干预与摄政之争。'), SDS)],
  GAL: [CC(SAG, SMW, ROM, NT, JUD, SDS), CC(SAG, SMW, OC, NT, g('C', 'Absentee Visconti judges in Pisa.', '久居比萨之维斯孔蒂裁判官。'), SDS)],
  LOG: [CC(SAG, SMW, ROM, NT, JUD, SDS), CC(SAG, SMW, ROM, NT, JUD, SDS), CC(SAG, SMW, OC, NT, g('D', 'An heiress ruled through outside husbands.', '女继承人经外来丈夫统治。'), SDS)],
  ARB: [CC(SAG, SMW, ROM, NT, JUD, SDS), CC(SAG, SMW, ROM, NT, g('C', 'A royal title bought with Genoese loans.', '以热那亚贷款换得之王号。'), SDS),
        CC(SAG, SMW, OC, NT, g('D', 'Rival judges and Cagliari\'s domination.', '裁判官相争与卡利亚里之控制。'), SDS), CC(SAG, SMW, OC, NT, JUD, SDS),
        CC(SAG, g('C', 'Served Aragon in the conquest of Pisan Sardinia.', '助阿拉贡征服比萨之撒丁领地。'), OC, NT, g('C', 'A judge holding his state as a fief.', '以其国为封地之裁判官。'), SDS),
        CC(SAG, g('B', 'Conquered most of Sardinia from Aragon.', '自阿拉贡手中征服撒丁岛大部。'), OC, NT, JUD, SDS),
        CC(SAG, g('B', 'Held most of the island against Aragon.', '抗阿拉贡据有全岛大部。'), g('B', 'The Carta de Logu in Sardinian (1392).', '以撒丁语写成之《地方法典》（1392年）。'), NT,
           g('B', 'Eleanor\'s regency and the Carta de Logu code.', '埃莱奥诺拉之摄政与《地方法典》。'), SDS),
        CC(g('D', 'War and plague in the last years.', '末年之战争与瘟疫。'), g('D', 'Defeated at Sanluri; Oristano lost.', '败于桑卢里；失奥里斯塔诺。'), OC, NT, g('D', 'An absent foreign judge.', '不在之外来裁判官。'), SDS)]}
SRC_R = {VEN: SRC_V, PIS: SRC_P, P2: ';'.join((IT, BR_PIS)), CAG: SRCR[CAG], GAL: SRCR[GAL], LOG: SRCR[LOG], ARB: SRCR[ARB]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows = ph_rows(pid_)
    assert len(rows) == len(RT[pid_]), (pid_, len(rows), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows, RT[pid_]):
        rate(sid, gr, SRC_R[pid_] + (';' + 'rubric_anchor_21' if False else ''))
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', len(DEL), '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD, '| unions', UN)
