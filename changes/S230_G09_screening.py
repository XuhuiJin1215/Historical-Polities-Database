"""S230 — S3-G09-S, the Central Europe screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R4.

The screen is notes/review/S3-G09-screening.csv (119 candidates, one outcome each, written by notes/scripts/s230_screening.py) and
the report notes/sessions/2026-11-19-S230-G09-screening.md. The Rules (R1–R4) change no data now: their standards text is written
by notes/scripts/s230_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 37 screened-out candidates in data/exclusions.csv (peoples and tribes, Roman clients, Frankish and Bohemian
fiefs, provinces, Napoleonic creations, the Rhine and German confederations, insurrectionary, revolutionary and occupation
governments of 1793–1955, and the Saar). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each option of R1–R4.

Run from the repo root:  python changes/S230_G09_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S230')
CE = 'reg.central_europe'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'},
        'CI': {'start_precision': 'circa', 'end_precision': 'circa'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Germanic peoples of Germania before the migrations (Cherusci, Chatti, Hermunduri, Semnones, Lugii, the Vandals in Silesia; '
  'Cliopatria "Saxons", "Angles", "Ripuarian Franks", "Burgundians" before Worms)',
  '民族大迁徙前日耳曼尼亚诸民族（切鲁西人、卡蒂人、赫尔蒙杜里人、塞姆农人、卢吉人、西里西亚之汪达尔人；Cliopatria“撒克逊人”“盎格鲁人”“利普里安法兰克人”及沃尔姆斯之前的“勃艮第人”）',
  -100,
  500,
  'non_polity',
  '',
  'CI',
  'Peoples named by Roman writers (Caesar, Strabo, Tacitus, Ptolemy) whose war leaders (Arminius of the Cherusci) held no '
  "kingship with a succession (I1, I4); Cliopatria's polygons are culture areas. The Franks belong to Francia (P00225, G10), the "
  'Burgundian kingdom at Worms (411–436) to P00206 (G10) (S230)',
  '罗马作家（凯撒、斯特拉波、塔西佗、托勒密）所载之民族，其军事首领（如切鲁西人阿米尼乌斯）并无有继承之王权（I1、I4）；Cliopatria之多边形为文化区。法兰克人属法兰克王国（P00225，G10），沃尔姆斯之勃艮第王国（411—436年）属P00206（G10）（S230）'),
 ('Celtic Boii, Cotini, Taurisci and Eravisci (the oppida of Bohemia and Pannonia; King Critasirus c. 60 BCE)',
  '凯尔特之波伊人、科提尼人、陶里斯克人与埃拉维斯克人（波希米亚与潘诺尼亚之城堡聚落；约前60年之克里塔西鲁斯王）',
  -300,
  -10,
  'non_polity',
  '',
  'CC',
  'Tribal peoples known from oppida, coins and Roman writers; the Boii have one named king (Critasirus, defeated by the Dacians '
  'c. 60 BCE, Strabo) and no succession or government in the record (I1, I4). Noricum is screened separately (S230)',
  '见于城堡聚落、钱币与罗马作家之部落民族；波伊人仅有一位具名之王（克里塔西鲁斯，约前60年为达契亚人所败，见斯特拉波），记载中无继承与政府（I1、I4）。诺里库姆另行筛查（S230）'),
 ("Roman client kingdoms of the Quadi and Marcomanni (Vannius' kingdom 19/20–50 CE; the client kings of the 2nd–4th centuries)",
  '罗马之夸迪人与马科曼尼人附庸王国（20—50年瓦尼乌斯王国；2—4世纪之附庸诸王）',
  19,
  375,
  'i2_t3',
  'P00142',
  'CI',
  'Vannius was installed by Drusus over the followers of Maroboduus and Catualda settled beyond the Danube (Tacitus, Annals '
  '2.63, 12.29–30) and his successors Vangio and Sido were Roman clients; later kings of the Quadi (Furtius, Ariogaesus) were '
  'named or deposed by the emperors in the Marcomannic Wars (Cassius Dio 72): a patron who installs the ruler from outside (I2 '
  'T3; I5 V1) (S230)',
  '瓦尼乌斯由德鲁苏斯立于多瑙河北岸安置之马罗博杜斯与卡图阿尔达部众之上（塔西佗《编年史》2.63、12.29—30），其继任者万吉奥与西多亦为罗马附庸；马科曼尼战争中夸迪人之后王（富尔提乌斯、阿里奥盖苏斯）由皇帝册立或废黜（卡西乌斯·狄奥72）：宗主自外立君（I2 '
  'T3；I5 V1）（S230）'),
 ('Alamannic kings before the Frankish conquest (Chnodomar, Vadomar, Macrian, Gibuld; Cliopatria "Alamannia")',
  '法兰克征服前之阿勒曼尼诸王（克诺多马尔、瓦多马尔、马克里安、吉布尔德；Cliopatria“阿勒曼尼亚”）',
  260,
  506,
  'non_polity',
  '',
  'CI',
  'Ammianus names several Alamannic kings at once (seven kings and ten princes at Strasbourg, 357), each over a district '
  '(pagus); no common king or institution held the confederation together, and the Franks conquered it c. 496–506 (I1; a '
  'temporary military alliance is not a polity, I5 v1.12). The Frankish duchy of Alamannia is screened separately (S230)',
  '阿米阿努斯同时记载数位阿勒曼尼王（357年斯特拉斯堡之战有七王十王子），各领一区（pagus）；该联盟无共同君主或机构，约496—506年为法兰克人所征服（I1；临时军事同盟非政权，I5 v1.12）。法兰克治下之阿勒曼尼亚公国另行筛查（S230）'),
 ('Danubian Suebi of Hunimund, c. 454–470',
  '多瑙河苏维汇人（胡尼蒙德），约454—470年',
  454,
  470,
  'i4',
  '',
  'CI',
  'A war band near the old Marcomannic lands known only from Jordanes (551), who calls its leader Hunimund dux and rex; one '
  'ruler with no succession or seat (I4) (S230)',
  '旧马科曼尼之地附近之一支军事集团，仅见于约达尼斯（551年），称其首领胡尼蒙德为“dux”与“rex”；仅一位统治者，无继承与驻地（I4）（S230）'),
 ('Old Saxony before the Frankish conquest (the Westphalians, Angrarians and Eastphalians; the assembly at Marklo), to 804',
  '法兰克征服前之古萨克森（威斯特伐利亚人、安格里亚人与伊斯特伐利亚人；马克洛集会），至804年',
  500,
  804,
  'non_polity',
  '',
  'CI',
  'The Saxons had no king; Bede speaks of many satraps, and the Frankish annals record the submissions of the Westphalians, '
  'Angrarians and Eastphalians separately (775), and of Widukind as one leader among them. The general assembly at Marklo is '
  'known only from the Vita Lebuini antiqua (9th century) and is not seen acting for the whole land, as the S227 R2 a reading '
  'asks (I1). Stage 2 list S49 ("Old Saxony to 804") (S230)',
  '萨克森人无王；比德称其有众多总督，法兰克年代记分别记载威斯特伐利亚人、安格里亚人与伊斯特伐利亚人之归顺（775年），维杜金德亦仅为其中一位首领。马克洛全体集会仅见于9世纪之《勒布因古传》，未见其代表全境对外行事，不合S227 R2 '
  'a之解读（I1）。第二阶段S49清单（“古萨克森，至804年”）（S230）'),
 ('Sorbian and Lusatian tribes (Dervan dux c. 631, Miliduch 806; the Milceni and Lusici)',
  '索布与卢萨蒂亚诸部（约631年之德尔万公、806年之米利杜赫；米尔岑人与卢西奇人）',
  631,
  1031,
  'i4',
  '',
  'CI',
  'Fredegar names Dervan, "dux of the Surbi" who joined Samo (631), and a Frankish chronicle Miliduch, killed in 806; no '
  'succession, seat or government links them, and the Milceni and Lusici appear only as tribes paying tribute to the Saxon kings '
  'and Poland (I4, I1) (S230)',
  '弗雷德加记载“索布人之公”德尔万归附萨摩（631年），一部法兰克编年记载806年被杀之米利杜赫；二者之间无继承、驻地或政府可联，米尔岑人与卢西奇人仅以向萨克森诸王及波兰纳贡之部落出现（I4、I1）（S230）'),
 ('Hevelli princes at Brenna (Tugumir c. 928–940; Pribislav-Henry 1127–1150)',
  '布伦纳之赫维利诸公（约928—940年之图古米尔；1127—1150年之普里比斯拉夫—亨利）',
  928,
  1150,
  'i4',
  'P01436',
  'CI',
  "Two princes about 190 years apart, each known as a tributary of the German kings: Widukind's Tugumir handed Brandenburg to "
  "Otto I (940), and Pribislav-Henry ruled as Albert the Bear's ally and left him Brandenburg (1150), the origin of the "
  'Margraviate (P01436); no succession is recorded between them (I4; I5 V3) (S230)',
  '两位公相隔约190年，皆以德意志诸王之纳贡者见知：维杜金德所记之图古米尔将勃兰登堡交予奥托一世（940年），普里比斯拉夫—亨利则为大熊阿尔布雷希特之盟友并将勃兰登堡遗赠于他（1150年），即勃兰登堡边区（P01436）之由来；二者之间无继承记载（I4；I5 '
  'V3）（S230）'),
 ('Pomeranians before Wartislaw I (Wolin, Szczecin and the Pomeranian towns)',
  '瓦尔蒂斯瓦夫一世之前的波美拉尼亚人（沃林、什切青与波美拉尼亚诸城）',
  900,
  1121,
  'non_polity',
  '',
  'CI',
  'Town communities (Wolin, Szczecin, Kołobrzeg) governed by assemblies and elders, conquered in part by Mieszko I and Bolesław '
  "III; no ruler over the land is recorded before Wartislaw I (c. 1121; Ebo and Herbord's Lives of Otto of Bamberg), and the "
  'Jomsborg of the sagas is legend (I1, I4) (S230)',
  '由集会与长老治理之城镇共同体（沃林、什切青、科沃布热格），部分为梅什科一世与博莱斯瓦夫三世所征服；瓦尔蒂斯瓦夫一世（约1121年；埃博与赫尔博德之《班贝格的奥托传》）之前无统辖全境之统治者记载，萨迦中之约姆斯堡为传说（I1、I4）（S230）'),
 ('Balaton Principality of Lower Pannonia (Pribina c. 840–861, Kocel 861–876)',
  '下潘诺尼亚之巴拉顿公国（约840—861年之普里比纳、861—876年之科采尔）',
  840,
  876,
  'i5_v1',
  'P00338',
  'CI',
  'Louis the German granted Pribina a part of Lower Pannonia as a fief (c. 840, in property 847) and his son Kocel held it as a '
  'Frankish count (dux) until it passed to Frankish counts (c. 876; Conversio): rulers appointed by the East Frankish king (I5 '
  'V1; I1) (S230)',
  '日耳曼人路易将下潘诺尼亚一部封予普里比纳（约840年，847年为其私产），其子科采尔以法兰克伯爵（dux）身份领有，至约876年转归法兰克伯爵（据《改宗记》）：统治者由东法兰克国王委任（I5 V1；I1）（S230）'),
 ('Polans, Vistulans and the Piasts before Mieszko I (Siemowit, Lestek, Siemomysł; the "very powerful pagan prince" of the '
  'Vistulans)',
  '梅什科一世之前的波兰人、维斯瓦人与皮雅斯特家族（谢莫维特、莱斯特克、谢莫米斯尔；维斯瓦人之“极有权势之异教君主”）',
  850,
  960,
  'i4',
  'P00430',
  'CI',
  'The early Piasts are known only from Gallus Anonymus (c. 1115) and the Vistulan prince only from one sentence of the Life of '
  'Methodius (c. 880); the Kingdom of Poland (P00430) starts with Mieszko I (I4; S49 case note) (S230)',
  '早期皮雅斯特家族仅见于无名氏加卢斯（约1115年），维斯瓦人之君主仅见于《美多德传》（约880年）中一句；波兰王国（P00430）自梅什科一世始（I4；S49案例说明）（S230）'),
 ('Polish fiefs inside the restored kingdom (Gniewkowo 1373–1377, Dobrzyń under Władysław of Opole 1370s, Bełz) and the duchies '
  'of Oświęcim and Zator',
  '复兴王国内之波兰封地（1373—1377年格涅夫科沃、1370年代奥波莱的瓦迪斯瓦夫治下之多布任、贝尔兹）及奥斯维辛与扎托尔公国',
  1320,
  1564,
  'i5_v3',
  'P00430',
  '',
  'Duchies held of the Polish crown inside the kingdom of 1320, without their own war or treaties (I5 V3); Oświęcim and Zator '
  'passed from Bohemian to Polish suzerainty and were bought by the crown (1457, 1494) (S230)',
  '1320年王国内领自波兰王室之公国，无自身之战争与条约（I5 V3）；奥斯维辛与扎托尔由波希米亚宗主权转归波兰，并为王室购得（1457、1494年）（S230）'),
 ('Silesian duchies, the Lusatias and the Margraviate of Moravia as lands of the Bohemian crown (Cliopatria "Margraviate of '
  'Moravia")',
  '作为波希米亚王冠领地之西里西亚诸公国、卢萨蒂亚与摩拉维亚边区（Cliopatria“摩拉维亚边区”）',
  1182,
  1742,
  'i5_v3',
  'P00355',
  '',
  'Fiefs of the Bohemian crown: the Silesian dukes after their homage (1327–1368) kept their own lines, but war and foreign '
  'relations belonged to the king; the Lusatias were held by the crown and pledged; the margraves of Moravia (Přemyslids from '
  "1182, the Luxembourg margraves John Henry and Jobst 1349–1411) were members of the royal house under the king. Jobst's "
  'election as King of the Romans (1410) did not make Moravia a state (I5 V3) (S230)',
  '波希米亚王冠之封地：西里西亚诸公效忠后（1327—1368年）仍保有各自家系，但战争与外交归于国王；卢萨蒂亚为王室所领并曾典押；摩拉维亚边区伯（1182年起之普热米斯尔家族，1349—1411年卢森堡家族之约翰·亨利与约布斯特）为国王治下之王室成员。约布斯特当选罗马人国王（1410年）未使摩拉维亚成为国家（I5 '
  'V3）（S230）'),
 ('Ottoman Hungary (the eyalets of Buda, Temesvár, Eger, Kanizsa, Várad, Uyvar)',
  '奥斯曼匈牙利（布达、特梅斯瓦尔、埃格尔、卡尼饶、瓦拉德、乌伊瓦尔诸省）',
  1541,
  1699,
  'i1',
  'P00367',
  '',
  'Provinces of the Ottoman Empire under governors appointed from Istanbul (I1); the land enters administrations.csv in B4 '
  '(S230)',
  '由伊斯坦布尔委任总督治理之奥斯曼帝国行省（I1）；其地于B4录入administrations.csv（S230）'),
 ('Old Prussian tribes before the Teutonic conquest (Sambians, Pogesanians, Warmians, Natangians, Galindians, Sudovians)',
  '条顿征服前之古普鲁士诸部（桑比亚人、波格萨尼亚人、瓦尔米亚人、纳坦吉亚人、加林迪亚人、苏多维亚人）',
  997,
  1283,
  'non_polity',
  'P00575',
  'CI',
  "Tribal lands without a common ruler or institutions before the Order's conquest (1230–1283); the Sudovians (Yotvingians) were "
  'recorded with the Baltic peoples in G07 (X0773) (I1) (S230)',
  '骑士团征服（1230—1283年）前无共同统治者或机构之部落之地；苏多维亚人（约特文吉亚人）已于G07与波罗的诸族一并记录（X0773）（I1）（S230）'),
 ('Royal Prussia (the Polish crown province with its own diet), 1466–1569',
  '王室普鲁士（拥有自身议会之波兰王室省份），1466—1569年',
  1466,
  1569,
  'i1',
  'P00430',
  '',
  'Taken from the Order at the Second Peace of Thorn (1466) and governed by the Polish king with its own diet and councillors; '
  'no foreign relations or war of its own; merged into the Crown at Lublin (1569) (I1) (S230)',
  '第二次托伦和约（1466年）自骑士团取得，由波兰国王治理，有其自身议会与参议员；无自身之外交与战争；卢布林联合时并入王国（1569年）（I1）（S230）'),
 ('Swedish Lithuania (the Union of Kėdainiai), 1655–1657',
  '瑞典治下之立陶宛（凯代尼艾联合），1655—1657年',
  1655,
  1657,
  'i2_t1',
  'P00804',
  '',
  'By the Union of Kėdainiai (20 October 1655) Janusz Radziwiłł and the Lithuanian magnates placed the Grand Duchy under the '
  'protection of Charles X Gustav, who took the title and governed through Swedish commanders; it lapsed with the Swedish '
  'defeats (1656–1657). Another state conducted its foreign relations and war (I2 T1); carried from G08 (S230)',
  '依凯代尼艾联合（1655年10月20日），雅努什·拉齐维乌与立陶宛权贵将大公国置于卡尔十世古斯塔夫保护之下，后者取其称号并经由瑞典指挥官治理；随瑞典之败（1656—1657年）而失效。其外交与战争由他国主导（I2 T1）；自G08转来（S230）'),
 ('Swedish possessions in Germany (Swedish Pomerania 1630–1815, Wismar 1648–1803, Bremen-Verden 1645–1719)',
  '瑞典之德意志属地（1630—1815年瑞属波美拉尼亚、1648—1803年维斯马、1645—1719年不来梅—费尔登）',
  1630,
  1815,
  'i1',
  'P00432',
  '',
  'Imperial fiefs held by the Swedish crown from the Peace of Westphalia and governed by Swedish governors-general with their '
  'own estates; the Swedish king sat in the Imperial Diet for them (I1: provinces of Sweden, P00432). Carried from G08 (S230)',
  '自威斯特伐利亚和约起由瑞典王室领有之帝国封地，由瑞典总督与当地等级会议治理；瑞典国王以此列席帝国议会（I1：瑞典之省份，P00432）。自G08转来（S230）'),
 ("Wallenstein's Duchy of Mecklenburg and Friedland, 1628–1631",
  '华伦斯坦之梅克伦堡与弗里德兰公国，1628—1631年',
  1625,
  1634,
  'i5_v1',
  'P00338',
  '',
  'Ferdinand II deposed the dukes of Mecklenburg and invested his general with the duchy (1628), as he had made him Duke of '
  'Friedland (1625); the Swedes restored the dukes (1631): a ruler installed from outside by the overlord (I5 V1) (S230)',
  '斐迪南二世废黜梅克伦堡诸公，将该公国授予其统帅（1628年），一如此前封其为弗里德兰公（1625年）；瑞典人恢复诸公（1631年）：宗主自外立君（I5 V1）（S230）'),
 ('Mainz Republic and the Cisrhenian Republic (French-backed, 1793 and 1797)',
  '美因茨共和国与莱茵左岸共和国（法国支持，1793年与1797年）',
  1793,
  1797,
  'i3',
  'P00338',
  '',
  'The Rhenish-German National Convention under French occupation proclaimed a free state (18 March 1793) and asked to join '
  'France; Mainz fell to the Prussians in July 1793. The Cisrhenian Republic of 1797 was a movement that never governed. Both '
  'under a year and made by the French army (I3; I2 T3) (S230)',
  '法国占领下之莱茵—德意志国民大会宣布成立自由邦（1793年3月18日）并请求并入法国；美因茨于1793年7月为普鲁士人攻陷。1797年之莱茵左岸共和国仅为一场运动，从未施政。二者皆不足一年且由法军所造（I3；I2 T3）（S230）'),
 ('Electorate of Salzburg (Ferdinand of Tuscany), 1803–1805 (Cliopatria "Electorate of Salzburg")',
  '萨尔茨堡选侯国（托斯卡纳的斐迪南），1803—1805年（Cliopatria“萨尔茨堡选侯国”）',
  1803,
  1805,
  'i5_v1',
  'P00338',
  '',
  'The Imperial Recess (1803), drawn up under French and Russian mediation, gave the secularised archbishopric to Ferdinand III, '
  'expelled from Tuscany, with an electoral vote; at Pressburg (1805) it passed to Austria and he to Würzburg. A ruler installed '
  'from outside by the overlords (I5 V1), although it held an electoral vote; the screen matched P00659 (wrong) (S230)',
  '在法俄调停下拟定之帝国代表重要决议（1803年）将世俗化之大主教区与选帝侯票授予被逐出托斯卡纳之斐迪南三世；普雷斯堡和约（1805年）后归奥地利，斐迪南改领维尔茨堡。虽有选帝侯票，但其君主由宗主自外所立（I5 '
  'V1）；筛查误配P00659（S230）'),
 ("Napoleonic creations in Germany: the Kingdom of Westphalia, the Grand Duchies of Berg, Würzburg and Frankfurt, Dalberg's "
  'Regensburg, the Free City of Danzig (1807–1814) and the General Confederation of Poland (1812)',
  '拿破仑在德意志之创设：威斯特伐利亚王国、贝格、维尔茨堡与法兰克福大公国、达尔贝格之雷根斯堡、但泽自由市（1807—1814年）与波兰总联盟（1812年）',
  1806,
  1814,
  'i2_t3',
  'P00338',
  '',
  'States that Napoleon created or re-made and gave to rulers he chose from outside (Jérôme Bonaparte, Murat, Ferdinand of '
  'Tuscany, Dalberg with Eugène de Beauharnais as heir), or governed through a French governor (Danzig under Rapp): I2 T3 (S62, '
  'which retired the Duchy of Warsaw P00934 on the same reading) (S230)',
  '拿破仑所创设或改造并交予其自外选定之君主（热罗姆·波拿巴、缪拉、托斯卡纳的斐迪南、以欧仁·德博阿尔内为继承人之达尔贝格）之国，或经法国总督治理者（拉普治下之但泽）：I2 T3（S62据同一解读将华沙公国P00934除名）（S230）'),
 ('Confederation of the Rhine, 1806–1813',
  '莱茵邦联，1806—1813年',
  1806,
  1813,
  'non_polity',
  '',
  '',
  'An alliance of sovereign German states under Napoleon as protector; its diet at Frankfurt never met and it had no common '
  'government; its members are tested singly (I5 v1.12 step 1; I2 T3 note: members that kept their own succession pass) (S230)',
  '以拿破仑为保护者之德意志诸主权国同盟；其法兰克福议会从未召开，无共同政府；其成员逐一检验（I5 v1.12第一步；I2 T3说明：保有自身继承者合格）（S230）'),
 ('German Confederation, 1815–1866 (Cliopatria "German Confederation")',
  '德意志邦联，1815—1866年',
  1815,
  1866,
  'non_polity',
  '',
  '',
  'A permanent congress of envoys of 39 sovereign states and free cities (Federal Act, 1815) with no head of state, executive or '
  'common army in peace; its members kept their own treaties (art. 11) and wars, and Austria and Prussia acted as great powers '
  'on their own, until their war (1866). Outsiders did not deal with it as one state (I5 v1.12 step 1); Stage 2 list S52 (S230)',
  '由39个主权国与自由市使节组成之常设会议（1815年《邦联条例》），无国家元首、行政机构或平时共同军队；各成员保有自身之条约（第11条）与战争，奥地利与普鲁士各以列强身份行事，直至二者开战（1866年）。外部并未将其视为一个国家（I5 '
  'v1.12第一步）；第二阶段S52清单（S230）'),
 ('Congress Poland (Kingdom of Poland under the Russian emperors), 1815–1915',
  '会议波兰（俄罗斯皇帝治下之波兰王国），1815—1915年',
  1815,
  1915,
  'i2_t1',
  'P00804',
  '',
  'A kingdom with its own constitution, Sejm and army (to 1831) whose king was the Russian emperor; the empire conducted its '
  'foreign relations and war and the emperor named the viceroy. It fails I2 T1 on the S227 R3 a reading (the Grand Duchy of '
  'Finland); autonomy was cut after 1831 and 1863 (S230)',
  '拥有自身宪法、议会与军队（至1831年）之王国，其国王为俄罗斯皇帝；帝国主导其外交与战争，皇帝任命总督。依S227 R3 a之解读（芬兰大公国）不合I2 T1；1831年与1863年后自治遭削减（S230）'),
 ('Polish insurrectionary governments (the National Government of 1831, the Kraków Uprising 1846, the National Government of '
  '1863–1864; Cliopatria "Poles")',
  '波兰起义政府（1831年国民政府、1846年克拉科夫起义、1863—1864年国民政府；Cliopatria“波兰人”）',
  1830,
  1864,
  'i3',
  'P00804',
  '',
  'The Sejm dethroned Nicholas I (25 January 1831) and its National Government held Warsaw until September 1831: under a year as '
  'a state (from the dethronement); the Kraków government of 1846 lasted nine days; the underground National Government of '
  '1863–1864 held no territory (I3) (S230)',
  '议会废黜尼古拉一世（1831年1月25日），其国民政府控制华沙至1831年9月：自废黜起作为国家不足一年；1846年克拉科夫政府仅存九日；1863—1864年地下国民政府未控制领土（I3）（S230）'),
 ('Provisional Central Power and the German Empire of the Frankfurt Parliament, 1848–1849',
  '法兰克福议会之临时中央政府与德意志帝国，1848—1849年',
  1848,
  1849,
  'i1',
  '',
  '',
  'The National Assembly elected Archduke John imperial regent (June 1848) and adopted a constitution (March 1849); a few states '
  'recognised the central power, but the armies, revenue and administration stayed with the member states, which ignored its '
  'decrees, and it lapsed in December 1849 (I1) (S230)',
  '国民议会选举约翰大公为帝国摄政（1848年6月）并通过宪法（1849年3月）；少数国家承认中央政府，但军队、财政与行政仍归各邦，各邦置其法令于不顾，于1849年12月失效（I1）（S230）'),
 ('Slovak National Council of 1848–1849 and the Hungarian State of 1849',
  '1848—1849年斯洛伐克民族委员会与1849年匈牙利国',
  1848,
  1849,
  'i3',
  'P00367',
  '',
  'The Slovak National Council led volunteer expeditions without holding territory (I3); the Hungarian declaration of '
  'independence (14 April 1849) is the last phase of the Kingdom of Hungary (P00367), which ends in 1849 (S230)',
  '斯洛伐克民族委员会领导志愿军远征而未控制领土（I3）；匈牙利独立宣言（1849年4月14日）为匈牙利王国（P00367）之最后阶段，该王国终于1849年（S230）'),
 ('Kingdom of Poland (Regency) 1916/1917–1918, the Government General of Warsaw and the Military Government of Lublin',
  '波兰王国（摄政）1916/1917—1918年、华沙总督府与卢布林军政府',
  1915,
  1918,
  'i2_t3',
  'P01075',
  '',
  'Proclaimed by Germany and Austria-Hungary (5 November 1916) on the occupied part of Congress Poland, with a Regency Council '
  'appointed by them under the German governor-general; it handed power to Piłsudski (11–14 November 1918), the start of the '
  'Second Republic (P01075). The occupation governments are T2 (I2 T3, T2) (S230)',
  '德国与奥匈帝国在会议波兰被占部分宣布成立（1916年11月5日），摄政委员会由其任命，处于德国总督之下；1918年11月11—14日移交权力予毕苏斯基，即第二共和国（P01075）之始。占领政府属T2（I2 T3、T2）（S230）'),
 ('Short-lived revolutionary and separatist states, 1918–1923 (the Bavarian, Bremen and Würzburg soviet republics, the Mainz '
  'council, the Slovak Soviet Republic, the republics of Zakopane, Tarnobrzeg, Pińczów, Komańcza, Schwenten, Heinzenland and '
  'Vorarlberg, German Bohemia and the Sudetenland, Lajtabánság, the Baranya–Baja Republic, the Rhenish Republic and the '
  'Autonomous Palatinate)',
  '1918—1923年之短命革命与分离国家（巴伐利亚、不来梅与维尔茨堡苏维埃共和国，美因茨委员会，斯洛伐克苏维埃共和国，扎科帕内、塔尔诺布热格、平丘夫、科曼恰、施文滕、海因岑兰与福拉尔贝格共和国，德意志波希米亚与苏台德省，莱塔州，巴拉尼亚—巴哈共和国，莱茵共和国与普法尔茨自治政府）',
  1918,
  1924,
  'i3',
  '',
  '',
  'Each was proclaimed or set up during the collapse of 1918–1919 or the crises of 1921–1923 and held its territory for weeks or '
  'months before the state it claimed against restored control (I3: under about a year) (S230)',
  '均于1918—1919年崩溃或1921—1923年危机中宣布或建立，控制其领土仅数周或数月，即为其所对抗之国家恢复控制（I3：不足约一年）（S230）'),
 ('Free State Bottleneck, 1919–1923',
  '瓶颈自由邦，1919—1923年',
  1919,
  1923,
  'i1',
  'P01073',
  '',
  'A strip of the Prussian province of Hesse-Nassau cut off between the Allied bridgeheads, administered by its mayor and county '
  'officials under German law until the French occupation (1923); it proclaimed no state (I1, I3) (S230)',
  '普鲁士黑森—拿骚省夹在协约国桥头堡之间之一片狭地，由其市长与县官依德国法律治理，直至法国占领（1923年）；未宣告建国（I1、I3）（S230）'),
 ('Free City of Danzig (1920–1939) and the Territory of the Saar Basin (1920–1935)',
  '但泽自由市（1920—1939年）与萨尔盆地领地（1920—1935年）',
  1920,
  1939,
  'i2_t1',
  'P01075',
  '',
  'Danzig had its own constitution, senate and citizenship under a League of Nations High Commissioner, but Poland conducted its '
  'foreign relations (Versailles art. 104; Paris Convention 1920): I2 T1. The Saar was governed by a League commission (T2; '
  'administrations.csv in B5). Stage 2 list S53 (S230)',
  '但泽在国际联盟高级专员之下有自身宪法、参议院与国籍，但其外交由波兰主导（凡尔赛和约第104条；1920年巴黎公约）：I2 T1。萨尔由国联委员会治理（T2；于B5录入administrations.csv）。第二阶段S53清单（S230）'),
 ('Free City of Asch (1938) and the Sudeten German Free Corps',
  '阿施自由市（1938年）与苏台德德意志自由军团',
  1938,
  1938,
  'i3',
  'P01074',
  '',
  'A district held by the Sudeten German Free Corps for days before the German army entered (October 1938) (I3) (S230)',
  '苏台德德意志自由军团于德军开入前控制数日之一县（1938年10月）（I3）（S230）'),
 ('Protectorate of Bohemia and Moravia, the General Government and the annexed lands, 1939–1945',
  '波希米亚和摩拉维亚保护国、波兰总督府与被并吞之地，1939—1945年',
  1939,
  1945,
  'i2_t2',
  'P01074',
  '',
  'The Protectorate kept a Czech president and government under the Reich Protector, who held supreme authority; the General '
  'Government was a German civil administration: occupation authorities (I2 T2). The land enters administrations.csv in B5 and '
  'B6 (S230)',
  '保护国在握有最高权力之帝国保护长官之下保留捷克总统与政府；波兰总督府为德国民政机构：占领当局（I2 T2）。其地于B5与B6录入administrations.csv（S230）'),
 ('Polish Underground State and the government in exile (1939–1945); Free Republic of Schwarzenberg (1945)',
  '波兰地下国与流亡政府（1939—1945年）；施瓦岑贝格自由共和国（1945年）',
  1939,
  1945,
  'i3',
  'P01075',
  '',
  'The underground state and the London government held no territory (the S47 convention); the unoccupied districts of '
  'Schwarzenberg were run by local committees for six weeks (May–June 1945) (I3) (S230)',
  '地下国与伦敦政府未控制领土（S47惯例）；施瓦岑贝格未被占领之诸县由地方委员会管理六周（1945年5—6月）（I3）（S230）'),
 ('Allied occupation of Germany (1945–1949) and Austria (1945–1955)',
  '盟国占领德国（1945—1949年）与奥地利（1945—1955年）',
  1945,
  1955,
  'i2_t2',
  'P01073',
  '',
  'The Allied Control Council held supreme authority in Germany and the Allied Council in Austria (I2 T2; the FRG, GDR and '
  'Austria count from 1955, 1954 and 1955, S62). The zones enter administrations.csv in B6 (S230)',
  '盟国管制委员会握有德国最高权力，盟国理事会握有奥地利最高权力（I2 T2；联邦德国、民主德国与奥地利分别自1955、1954、1955年起算，S62）。各占领区于B6录入administrations.csv（S230）'),
 ('Saar Protectorate, 1947–1956',
  '萨尔保护国，1947—1956年',
  1947,
  1956,
  'i2_t1',
  'P01137',
  '',
  'A state with its own constitution, government and citizenship in economic union with France, whose High Commissioner (from '
  '1952 ambassador) held its foreign affairs and defence; it joined the Federal Republic on 1 January 1957 (I2 T1). Stage 2 list '
  'S53 (S230)',
  '拥有自身宪法、政府与国籍、与法国结成经济联盟之国，其外交与国防由法国高级专员（1952年起为大使）掌握；1957年1月1日加入联邦德国（I2 T1）。第二阶段S53清单（S230）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if e == '':
        kw.pop('end_precision', None)
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=CE, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
