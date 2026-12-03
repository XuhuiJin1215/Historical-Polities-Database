"""S250 — S3-G11-S, the South Europe screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R6.

The screen is notes/review/S3-G11-screening.csv (117 candidates, one outcome each, written by notes/scripts/s250_screening.py) and
the report notes/sessions/2026-11-20-S250-G11-screening.md. The Rules (R1–R6) change no data now: their standards text is written
by notes/scripts/s250_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 30 screened-out candidates in data/exclusions.csv (Aegean and Iberian cultures, pre-Roman peoples known from one
leader at a time, Greek alliances under a hegemon, Mamertine Messana, Thracian, Illyrian and Dacian tribes, the Roman client kings
of Thrace, Byzantine provinces, Lombard duchies and Carolingian marches, Neapolitan and Sicilian baronies, Sobrarbe, Viguera and
Biscay, colonial possessions, Frankish vassal lordships in Greece, the Zealots, the Hungarian despots, the Catalan Republic of
1641, the Neapolitan Republic of 1647, the sister republics and Napoleonic creations, the Ionian Islands, Habsburg crownlands,
the Cretan State, Samos and Eastern Rumelia, the Italian regimes of 1849–1860, the Albanian governments of 1913–1921, the Iberian
cantons and short-lived regimes, the occupation regimes of 1939–1945 except Croatia, the Italian Social Republic, insurgent
governments and the Free Territory of Trieste). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each option of
R1–R6.

Run from the repo root:  python changes/S250_G11_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S250')
SE = 'reg.south_europe'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'},
        'CI': {'start_precision': 'circa', 'end_precision': 'circa'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Aegean and Iberian cultures and periods as such (the Minoan and Mycenaean civilisations, the Greek Dark Ages, the Nuragic, '
  'Villanovan and El Argar cultures)',
  '爱琴与伊比利亚诸文化与时期本身（米诺斯与迈锡尼文明、希腊黑暗时代、努拉吉、维拉诺瓦与埃尔阿尔加文化）',
  -2200,
  -700,
  'non_polity',
  '',
  'CC',
  'Civilisations, cultures and periods are not polities (§2a; T-C1); the palace centres that may have been states (Knossos, '
  'Pylos, Mycenae, Thebes) are screened separately (S250)',
  '文明、文化与时期非政治实体（§2a；T-C1）；或为国家之宫殿中心（克诺索斯、皮洛斯、迈锡尼、底比斯）另行筛查（S250）'),
 ('Pre-Roman peoples of Iberia and Italy known from one leader at a time (Tartessos under Arganthonios, Turdetani, Lusitanians, '
  'Celtiberians, Vaccaei, Ilergetes; Insubres, Boii, Senones, Veneti, Ligures, Messapians, Lucanians, Bruttii)',
  '每次仅见一位首领之前罗马伊比利亚与意大利诸族（阿尔甘托尼奥斯治下之塔尔特索斯、图尔德塔尼人、卢西塔尼亚人、凯尔特伊比利亚人、瓦凯伊人、伊莱尔盖特人；因苏布雷人、波伊人、塞农人、维内蒂人、利古里亚人、梅萨比人、卢卡尼亚人、布鲁蒂人）',
  -650,
  -19,
  'non_polity',
  '',
  'CC',
  'Peoples named by Herodotus, Polybius, Livy and Strabo with a single king or war leader at a time (Arganthonios, Indibilis, '
  'Viriathus, Britomartus) and no succession or standing government in the record (I1, I4; the G09 reading of X0887) (S250)',
  '希罗多德、波利比乌斯、李维与斯特拉波所载、每次仅有一位国王或战争首领（阿尔甘托尼奥斯、因迪比利斯、维里亚图斯、布里托马图斯）之民族，记载中无继承与常设政府（I1、I4；G09对X0887之解读）（S250）'),
 ('Alliances under a hegemon (the Peloponnesian League, the Delian League, the Hellenic League of 481, the League of Corinth of '
  '338 and 302, the Athenian coalitions of the Lamian and Chremonidean wars, the Hellenic Symmachy of 224)',
  '霸主主导之同盟（伯罗奔尼撒同盟、提洛同盟、481年之希腊同盟、338年与302年之科林斯同盟、拉米亚战争与克瑞摩尼德斯战争之雅典联军、224年之希腊同盟）',
  -550,
  -197,
  'non_polity',
  '',
  'CI',
  'Military alliances under a leading state, without standing common institutions acting for the members (I6 Greek row v1.33: '
  'alliances under a hegemon are not polities; I5 v1.12) (S250)',
  '由主导城邦率领之军事同盟，无代表成员行事之常设共同机构（I6希腊行v1.33：霸主主导之同盟非政治实体；I5 v1.12）（S250）'),
 ('Mamertine Messana (288–264 BCE)',
  '马麦尔提尼人之墨西拿（前288—前264年）',
  -288,
  -264,
  'filter',
  'P00089',
  'CI',
  'Campanian mercenaries who seized Messana (288) and called in Carthage and Rome (264): a single city holding no dependants (I6 '
  'Greek row, F3) (S250)',
  '坎帕尼亚雇佣兵于前288年夺取墨西拿，前264年先后引入迦太基与罗马：单一城市，未控制附属城邦（I6希腊行，F3）（S250）'),
 ('Dacian kings before Burebista (Oroles, Rubobostes) and Thracian and Illyrian tribes known from one ruler at a time (Triballi, '
  'Agrianes, Autariatae, Dalmatae, Daorsi, Scordisci)',
  '布雷比斯塔以前之达契亚诸王（奥罗莱斯、鲁博博斯特斯）及每次仅见一位统治者之色雷斯与伊利里亚诸部（特里巴利人、阿格里安人、奥塔里亚泰人、达尔马提亚人、达奥尔西人、斯科尔迪斯奇人）',
  -400,
  9,
  'non_polity',
  '',
  'CC',
  'Peoples known from Thucydides, Arrian, Polybius and Trogus with single rulers (Syrmus, Langarus, Oroles) and no succession or '
  'standing government in the record (I1, I4; X0887) (S250)',
  '见于修昔底德、阿里安、波利比乌斯与特罗古斯、仅有单一统治者（叙尔穆斯、朗加鲁斯、奥罗莱斯）且记载中无继承与常设政府之民族（I1、I4；X0887）（S250）'),
 ('Roman client kings in Thrace: the Sapaean–Astaean kingdom (c. 57 BCE–46 CE)',
  '罗马在色雷斯之附庸诸王：萨帕伊—阿斯泰伊王国（约前57—46年）',
  -57,
  46,
  'i2_t3',
  'P00142',
  'CI',
  'Kings confirmed, divided and removed by Rome: Augustus split the kingdom between Rhescuporis II and Cotys VIII (12 CE), '
  "Tiberius gave it to Rhoemetalces II and Cotys' sons, Claudius annexed it (46) (I2 T3, I5 V1; as X0957 and X0888) (S250)",
  '由罗马确认、分割与废黜之诸王：奥古斯都将王国分予雷斯库波里斯二世与科提斯八世（12年），提比略将其交予罗梅塔尔克斯二世与科提斯之子，克劳狄乌斯于46年吞并（I2 T3、I5 V1；同X0957与X0888）（S250）'),
 ('Byzantine provinces in Italy and the Balkans (the Exarchate of Ravenna, the Duchy of Rome and the Pentapolis to 756, the '
  'Catepanate of Italy, the themes of Sicily, Serbia and Bulgaria, the archontate of Dalmatia)',
  '拜占庭在意大利与巴尔干之行省（拉文纳总督区、756年前之罗马公国与五城区、意大利总督区、西西里、塞尔维亚与保加利亚军区、达尔马提亚执政区）',
  554,
  1071,
  'i1',
  'P00176',
  'CI',
  'Administrative districts of the Eastern Roman Empire under officials it appointed (exarchs, duces, katepano, strategoi) (I1; '
  'the land is entered in administrations.csv in its batch) (S250)',
  '由东罗马帝国任命官员（总督、公爵、卡特潘、将军）治理之行政区（I1；其地于相应批次录入administrations.csv）（S250）'),
 ('Lombard duchies other than Spoleto and Benevento (Friuli, Tuscia, Trent, Turin, Brescia, Bergamo …) and the Carolingian '
  'marches of Italy before 888 (Friuli, Spoleto, Ivrea, Verona)',
  '斯波莱托与贝内文托以外之伦巴第诸公国（弗留利、图西亚、特伦托、都灵、布雷西亚、贝加莫……）及888年前之意大利加洛林边区（弗留利、斯波莱托、伊夫雷亚、维罗纳）',
  568,
  888,
  'i5_v3',
  'P00257',
  'CI',
  "Dukes and margraves appointed and removed by the Lombard and Carolingian kings, whose wars were the kingdom's or rebellions "
  'against it (I5 V1, V3) (S250)',
  '由伦巴第与加洛林国王任免之公爵与边区伯爵，其战事为王国之战事或对王国之叛乱（I5 V1、V3）（S250）'),
 ('Aghlabid and Norman lordships of southern Italy and the Neapolitan and Sicilian baronies (the Principality of Taranto, the '
  'Counties of Aversa, Lecce, Molise and Modica, the Duchies of Sora, Alvito and Bracciano, the County of Santa Fiora)',
  '南意大利诺曼诸领地及那不勒斯与西西里诸男爵领（塔兰托亲王国，阿韦尔萨、莱切、莫利塞与莫迪卡诸伯国，索拉、阿尔维托与布拉恰诺诸公国，圣菲奥拉伯国）',
  1030,
  1806,
  'i5_v3',
  'P00521',
  'CI',
  'Fiefs of the Norman, Hohenstaufen, Angevin and Aragonese kings of Sicily and Naples and of the Papal States, whose holders '
  'made war only for or against their king (I5 V3) (S250)',
  '西西里与那不勒斯之诺曼、霍亨施陶芬、安茹与阿拉贡诸王及教宗国之采邑，其领主仅为其国王作战或反叛其国王（I5 V3）（S250）'),
 ('Kingdom of Sobrarbe',
  '索夫拉韦王国',
  724,
  1035,
  'i4',
  '',
  'CC',
  "A late-medieval legend of Aragon's origin; Sobrarbe was a county joined to Ribagorza and Aragon (I4) (S250)",
  '阿拉贡起源之中世纪晚期传说；索夫拉韦为并入里瓦戈萨与阿拉贡之伯爵领（I4）（S250）'),
 ('Kingdom of Viguera (970–c. 1005) and the Lordship of Biscay (c. 1040–1379)',
  '比格拉王国（970—约1005年）与比斯开领地（约1040—1379年）',
  970,
  1379,
  'i5_v3',
  'P00333',
  'CI',
  'A sub-kingdom created by García Sánchez I of Pamplona for his son, and a lordship of the Haro whose lords served the kings of '
  'Castile and Navarre (I5 V3) (S250)',
  '潘普洛纳之加西亚·桑切斯一世为其子所设之附属王国，及其领主效力于卡斯蒂利亚与纳瓦拉国王之阿罗家族领地（I5 V3）（S250）'),
 ('Maritime and colonial possessions (Venetian Crete, Dalmatia, Albania and the Morea, the Duchy of Durazzo; Genoese Chios and '
  'Corsica; Malta under Sicily, 1091–1530; the State of the Presidi, 1557–1801)',
  '海上与殖民属地（威尼斯之克里特、达尔马提亚、阿尔巴尼亚与摩里亚，都拉佐公国；热那亚之希俄斯与科西嘉；1091—1530年西西里治下之马耳他；1557—1801年驻军国）',
  1091,
  1801,
  'i1',
  'P00297',
  'CI',
  'Governed by officials of Venice, Genoa (the Maona of Chios), the kings of Sicily and the viceroys of Naples (I1, I2 colonies) '
  '(S250)',
  '由威尼斯、热那亚（希俄斯公司）、西西里国王与那不勒斯总督之官员治理（I1、I2殖民地）（S250）'),
 ('Frankish lordships that were vassals of Achaea, Athens or Naxos, and Euboea (Bodonitsa, Salona, Argos and Nauplia, Neopatras, '
  'Paros, the Triarchy of Negroponte)',
  '为亚该亚、雅典或纳克索斯附庸之法兰克诸领地及优卑亚（博多尼察、萨洛纳、阿尔戈斯与纳夫普利翁、新帕特拉、帕罗斯、内格罗蓬特三分领）',
  1204,
  1470,
  'i5_v3',
  'P00559',
  'CI',
  'Marquises, lords and triarchs who held of the princes of Achaea, the dukes of Athens or Naxos, or under the Venetian bailo of '
  'Negroponte, and fought in their wars (I5 V3) (S250)',
  '臣属于亚该亚亲王、雅典或纳克索斯公爵或内格罗蓬特威尼斯总督之侯爵、领主与三分领主，参与其战事（I5 V3）（S250）'),
 ('Commune of the Zealots in Thessalonica (1342–1350)',
  '塞萨洛尼基之狂热派公社（1342—1350年）',
  1342,
  1350,
  'i3',
  'P00176',
  '',
  "A faction that governed Thessalonica in the name of John V during the civil war, keeping the empire's name and order (S217 R3 "
  'a; I3) (S250)',
  '内战期间以约翰五世名义治理塞萨洛尼基之派系，沿用帝国名号与秩序（S217 R3 a；I3）（S250）'),
 ("Hungarian Despotate of Serbia (1471–1537) and Jovan Nenad's realm (1526–1527)",
  '匈牙利之塞尔维亚专制领（1471—1537年）与约万·内纳德之领地（1526—1527年）',
  1471,
  1537,
  'i1',
  'P00367',
  '',
  'Titular despots holding estates in southern Hungary as Hungarian barons (I1); Jovan Nenad held Bačka for under a year before '
  'his defeat (I3; G09 hand-over) (S250)',
  '作为匈牙利男爵、在匈牙利南部持有领地之名义专制公（I1）；约万·内纳德控制巴奇卡不足一年即败亡（I3；G09移交）（S250）'),
 ('Catalan Republic (1641) and French Catalonia (1641–1652)',
  '加泰罗尼亚共和国（1641年）与法国治下之加泰罗尼亚（1641—1652年）',
  1641,
  1652,
  'i2_t1',
  'P00539',
  '',
  'Pau Claris proclaimed a republic under French protection (17 January 1641) and a week later recognised Louis XIII as count of '
  'Barcelona; French viceroys governed until 1652 (I2 T1) (S250)',
  '保·克拉里斯于1641年1月17日宣布在法国保护下成立共和国，一周后承认路易十三为巴塞罗那伯爵；法国总督统治至1652年（I2 T1）（S250）'),
 ('Neapolitan Republic (1647–1648)',
  '那不勒斯共和国（1647—1648年）',
  1647,
  1648,
  'i3',
  'P01424',
  '',
  "Proclaimed in October 1647 during Masaniello's revolt under the Duke of Guise, suppressed in April 1648: under a year (I3) "
  '(S250)',
  '1647年10月于马萨涅洛起义期间在吉斯公爵领导下宣布，1648年4月被镇压：不足一年（I3）（S250）'),
 ('Sister republics and Napoleonic creations in Italy (Cispadane, Transpadane, Bolognese, Cisalpine, Ligurian, Roman, '
  'Parthenopean, Anconine, Tiberina, Piedmontese and Subalpine republics, the democratic Republic of Lucca, the Kingdom of '
  'Etruria, Napoleonic Naples, Lucca and Piombino, Benevento and Pontecorvo)',
  '意大利之姊妹共和国与拿破仑所设诸国（奇斯帕达纳、特兰斯帕达纳、博洛尼亚、奇萨尔皮尼、利古里亚、罗马、帕尔特诺佩亚、安科纳、蒂贝里纳、皮埃蒙特与苏巴尔皮纳诸共和国，民主之卢卡共和国，伊特鲁里亚王国，拿破仑之那不勒斯，卢卡与皮翁比诺，贝内文托与蓬泰科尔沃）',
  1796,
  1815,
  'i2_t3',
  'P00904',
  '',
  'Created by France, which installed and replaced their governments and constitutions by fiat or gave them rulers from outside '
  '(I2 T3, the S62 reading: Ligurian, Etruria, Napoleonic Naples, Lucca and Piombino); the Italian Republic counts from 1802 '
  '(P00907) (S250)',
  '由法国所建，法国以命令更替其政府与宪法或自外部为其立君（I2 T3，S62之解读：利古里亚、伊特鲁里亚、拿破仑之那不勒斯、卢卡与皮翁比诺）；意大利共和国自1802年起算（P00907）（S250）'),
 ('Septinsular Republic (1800–1807) and the United States of the Ionian Islands (1815–1864)',
  '七岛共和国（1800—1807年）与伊奥尼亚群岛合众国（1815—1864年）',
  1800,
  1864,
  'i2_t1',
  'P00859',
  '',
  'A Russo-Ottoman creation whose constitutions the patrons imposed (I2 T3, S62), then a British protectorate under a Lord High '
  'Commissioner who conducted its foreign relations (I2 T1) (S250)',
  '俄奥所建、宪法由宗主强加之国（I2 T3，S62），其后为由高级专员处理外交之英国保护国（I2 T1）（S250）'),
 ('Habsburg and French crownlands (the Kingdoms of Lombardy–Venetia, Dalmatia, Croatia-Slavonia and Slavonia, the Habsburg '
  'Kingdom of Serbia 1718–1739, the Banat, the Military Frontier, the Illyrian Provinces, Bosnia under Austria-Hungary '
  '1878–1918, the Banovina of Croatia 1939–1941)',
  '哈布斯堡与法国之王室领地（伦巴第—威尼西亚、达尔马提亚、克罗地亚—斯拉沃尼亚与斯拉沃尼亚诸王国，1718—1739年哈布斯堡之塞尔维亚王国，巴纳特，军事边区，伊利里亚行省，1878—1918年奥匈治下之波斯尼亚，1939—1941年克罗地亚自治省）',
  1718,
  1941,
  'i1',
  '',
  '',
  'Crownlands, provinces and autonomous units governed under the Habsburg, French and Yugoslav crowns, whose foreign relations '
  'and war belonged to the crown (I1) (S250)',
  '在哈布斯堡、法国与南斯拉夫王冠下治理之王室领地、行省与自治单位，其外交与战争属于王冠（I1）（S250）'),
 ('Cretan State (1898–1913)',
  '克里特国（1898—1913年）',
  1898,
  1913,
  'i2_t3',
  'P00979',
  '',
  'An autonomous state created by the four powers, whose high commissioner (Prince George, then Zaimis) the powers named and '
  'whose troops held the island until 1909 (I2 T3) (S250)',
  '由四国所建之自治国，其高级专员（乔治亲王，后为扎伊米斯）由列强任命，列强军队驻岛至1909年（I2 T3）（S250）'),
 ('Principality of Samos (1834–1912) and Eastern Rumelia (1878–1885)',
  '萨摩斯公国（1834—1912年）与东鲁米利亚（1878—1885年）',
  1834,
  1912,
  'i5_v1',
  'P00621',
  '',
  'Autonomous Ottoman provinces whose prince or governor-general the sultan appointed from outside any ruling house (I5 V1) '
  '(S250)',
  '奥斯曼自治省份，其亲王或总督由苏丹自任何统治家族以外任命（I5 V1）（S250）'),
 ('Short-lived Italian regimes of 1849–1860 (the Roman Republic and the Tuscan provisional government of 1849; the United '
  "Provinces of Central Italy and the provisional governments of 1859–1860; Garibaldi's dictatorship in Sicily, 1860)",
  '1849—1860年意大利短命诸政权（1849年罗马共和国与托斯卡纳临时政府；1859—1860年中意大利联合省与诸临时政府；1860年加里波第在西西里之独裁）',
  1849,
  1860,
  'i3',
  'P00870',
  '',
  'Regimes that held their territory for under a year (1849) or were Sardinian military governments preparing annexation '
  '(1859–1860) (I3; I2 T3) (S250)',
  '控制领土不足一年之政权（1849年），或为筹备并入之撒丁军政府（1859—1860年）（I3；I2 T3）（S250）'),
 ('Albanian proclaimed governments of 1913–1921 (the Republic of Central Albania, the Autonomous Republic of Northern Epirus, '
  'the Republic of Mirdita) and the Autonomous Province of Korçë',
  '1913—1921年阿尔巴尼亚之宣告政府（中阿尔巴尼亚共和国、北伊庇鲁斯自治共和国、米尔迪塔共和国）与科尔察自治省',
  1913,
  1921,
  'i3',
  'P01065',
  '',
  "Essad Pasha's republic (October 1913 – February 1914), the Northern Epirote republic (February–October 1914) and Mirdita "
  '(July–November 1921) held territory for under a year (I3); Korçë (1916–1920) was set up and governed under the French army '
  '(I2 T2) (S250)',
  '埃萨德帕夏之共和国（1913年10月—1914年2月）、北伊庇鲁斯共和国（1914年2—10月）与米尔迪塔（1921年7—11月）控制领土不足一年（I3）；科尔察（1916—1920年）由法军设立并治理（I2 T2）（S250）'),
 ('Spanish and Portuguese short-lived regimes (the cantons of 1873–1874, the Catalan State of 1873 and 1934, the Catalan '
  'Republic of 1931, the Monarchy of the North 1919, the Sovereign Council of Asturias and León 1936–1937)',
  '西班牙与葡萄牙短命诸政权（1873—1874年诸州、1873年与1934年加泰罗尼亚国、1931年加泰罗尼亚共和国、1919年北方君主国、1936—1937年阿斯图里亚斯与莱昂主权委员会）',
  1873,
  1937,
  'i3',
  '',
  '',
  'Each held its territory for under a year (Cartagena July 1873 – January 1874; the Monarchy of the North 19 January – 13 '
  'February 1919; the Sovereign Council sovereign from August to October 1937) (I3) (S250)',
  '各自控制领土不足一年（卡塔赫纳1873年7月—1874年1月；北方君主国1919年1月19日—2月13日；主权委员会1937年8—10月间宣布主权）（I3）（S250）'),
 ("Occupation regimes of 1941–1945 in the Balkans and Italy (Nedić's Serbia, the Hellenic State, German-occupied Albania, the "
  'Governorate of Montenegro, the Province of Ljubljana, the Principality of the Pindus)',
  '1941—1945年巴尔干与意大利之占领政权（内迪奇之塞尔维亚、希腊国、德占阿尔巴尼亚、黑山总督辖区、卢布尔雅那省、品都斯公国）',
  1941,
  1945,
  'i2_t2',
  'P01073',
  '',
  'Collaborationist administrations under German, Italian or Bulgarian military government, which held supreme authority over '
  'them (I2 T2; the land is entered in administrations.csv in its batch) (S250)',
  '处于德国、意大利或保加利亚军政府之下、由其掌握最高权力之合作政权（I2 T2；其地于相应批次录入administrations.csv）（S250）'),
 ('Albania under Italy (1939–1943)',
  '意大利治下之阿尔巴尼亚（1939—1943年）',
  1939,
  1943,
  'i2_t1',
  'P00870',
  '',
  "After the invasion of April 1939 Victor Emmanuel III took the crown, Italian governors represented him, and Albania's foreign "
  "ministry and army were merged into Italy's (I2 T1); the Albanian Kingdom (P01097) ends in 1939 (S250)",
  '1939年4月入侵后，维托里奥·埃马努埃莱三世取得王位，由意大利总督代表，阿尔巴尼亚外交部与军队并入意大利（I2 T1）；阿尔巴尼亚王国（P01097）止于1939年（S250）'),
 ('Italian Social Republic (1943–1945)',
  '意大利社会共和国（1943—1945年）',
  1943,
  1945,
  'i2_t3',
  'P00870',
  '',
  'Set up by Germany after it freed Mussolini (September 1943), with its territory under German military command and the '
  'Operational Zones annexed in practice (I2 T3, T2) (S250)',
  '德国解救墨索里尼后于1943年9月所建，其领土处于德国军事指挥之下，作战区实际被吞并（I2 T3、T2）（S250）'),
 ('Insurgent and partisan governments (the Republic of Užice 1941, the Italian partisan republics of 1944, the Political '
  'Committee of National Liberation 1944, the Provisional Democratic Government of Greece 1947–1949, the Republic of Kosova '
  '1991–1999, the Dubrovnik Republic 1991–1992; the Labin, Banat and Prekmurje republics of 1918–1921)',
  '起义与游击政府（1941年乌日采共和国、1944年意大利游击共和国、1944年民族解放政治委员会、1947—1949年希腊临时民主政府、1991—1999年科索沃共和国、1991—1992年杜布罗夫尼克共和国；1918—1921年拉宾、巴纳特与普雷克穆列共和国）',
  1918,
  1999,
  'i3',
  '',
  '',
  'Held territory for under a year, held only guerrilla zones (the Provisional Democratic Government), or ran parallel '
  'institutions beside a state still present throughout (the Republic of Kosova) (I3; the v1.57 note) (S250)',
  '控制领土不足一年、仅控制游击区（临时民主政府），或在全境仍存在之国家旁运作平行机构（科索沃共和国）（I3；v1.57注）（S250）'),
 ('Free Territory of Trieste (1947–1954)',
  '的里雅斯特自由区（1947—1954年）',
  1947,
  1954,
  'i2_t2',
  'P00859',
  '',
  'Never given its governor; Zone A was under the Allied and Zone B under the Yugoslav military government until the London '
  'Memorandum (1954) (I2 T2) (S250)',
  '始终未获委任总督；A区由盟军、B区由南斯拉夫军政府管理，至1954年伦敦备忘录（I2 T2）（S250）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=SE, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
