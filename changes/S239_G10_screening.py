"""S239 — S3-G10-S, the West Europe screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R5.

The screen is notes/review/S3-G10-screening.csv (106 candidates, one outcome each, written by notes/scripts/s239_screening.py) and
the report notes/sessions/2026-11-19-S239-G10-screening.md. The Rules (R1–R5) change no data now: their standards text is written
by notes/scripts/s239_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 21 screened-out candidates in data/exclusions.csv (Gallic and British peoples, Roman and Frankish clients and
sub-kingdoms, Anglo-Saxon sub-kingdoms, names known only from poetry, the minor French counties and the royal appanages, the
imperial principalities of the Low Countries and Lorraine, the Norse towns of Ireland, the English lordship and kingdom of
Ireland and other English possessions, the sovereign enclaves in France, Monaco under protection, insurrectionary governments
and Neutral Moresnet). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each option of R1–R5.

Run from the repo root:  python changes/S239_G10_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S239')
WE = 'reg.west_europe'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'},
        'CI': {'start_precision': 'circa', 'end_precision': 'circa'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Gallic and British peoples known from one ruler at a time (Helvetii, Sequani, Treveri, Carnutes, Senones, Nervii, Bellovaci, '
  'Veneti; Trinovantes, Cantiaci, Dobunni, Durotriges, Corieltauvi, Dumnonii, Caledonii)',
  '每次仅见一位统治者之高卢与不列颠诸族（赫尔维蒂人、塞夸尼人、特雷维里人、卡尔努特人、塞农人、内尔维人、贝洛瓦契人、维内蒂人；特里诺文特人、坎蒂亚契人、多布尼人、杜罗特里吉人、科里埃尔陶维人、杜姆诺尼人、喀里多尼亚人）',
  -300,
  84,
  'non_polity',
  '',
  'CC',
  'Peoples named by Caesar, Strabo and Tacitus with a single leader at a time (Orgetorix, Casticus, Indutiomarus, Calgacus) or a '
  'ruler installed by Caesar (Tasgetius of the Carnutes, Cavarinus of the Senones), and coin names without a sequence; no '
  'succession or standing government in the record (I1, I4; the G09 reading of X0887). Peoples with a recorded succession or '
  'government (the Arverni, Aedui, Suessiones, Catuvellauni, Atrebates, Iceni and Brigantes) are screened separately (S239)',
  '凯撒、斯特拉波与塔西佗所载、每次仅有一位首领（奥尔格托里克斯、卡斯提库斯、因杜提奥马鲁斯、卡尔加库斯）或由凯撒扶立之统治者（卡尔努特人之塔斯盖提乌斯、塞农人之卡瓦里努斯）之民族，以及无序列之钱币人名；记载中无继承与常设政府（I1、I4；G09对X0887之解读）。有继承或政府记载之民族（阿维尔尼人、埃杜维人、苏埃西翁人、卡图维劳尼人、阿特雷巴特人、爱西尼人与布里甘特人）另行筛查（S239）'),
 ('Roman client kingdom of Togidubnus (the Regni at Noviomagus), c. 43–c. 80',
  '托吉杜布努斯之罗马附庸王国（诺维奥马古斯之雷尼人），约43—约80年',
  43,
  80,
  'i2_t3',
  'P00142',
  'CI',
  'Tacitus (Agricola 14) says certain civitates were given to King Togidubnus, who stayed loyal; the Chichester inscription '
  'calls him rex magnus Britanniae: a ruler installed by the patron (I2 T3; I5 V1) (S239)',
  '塔西佗（《阿古利可拉传》14）称若干部族被赐予托吉杜布努斯王，其始终忠诚；奇切斯特铭文称其为“不列颠大王”：由宗主扶立之统治者（I2 T3；I5 V1）（S239）'),
 ('Armorican revolt and the Bagaudae (409–c. 450); sub-Roman British leaders (Vortigern, Ambrosius Aurelianus, Riothamus)',
  '阿莫里卡起事与巴高达运动（409—约450年）；后罗马时代不列颠首领（沃蒂根、安布罗修斯·奥雷利亚努斯、里奥塔穆斯）',
  409,
  500,
  'i4',
  '',
  'CI',
  'Zosimus records that the Armoricans expelled the Roman magistrates (409) and Gallic chronicles the Bagaudae of Tibatto '
  '(435–437), with no ruler or government; Vortigern and Ambrosius are known from Gildas (unnamed "proud tyrant"), Bede and the '
  'Historia Brittonum, Riothamus from Jordanes once: no succession or seat (I4, I1) (S239)',
  '佐西莫斯记载阿莫里卡人驱逐罗马官员（409年），高卢编年史记载提巴托之巴高达（435—437年），皆无统治者或政府；沃蒂根与安布罗修斯见于吉尔达斯（未具名之“傲慢暴君”）、比德与《不列颠人史》，里奥塔穆斯仅见于约达尼斯一次：无继承与驻地（I4、I1）（S239）'),
 ("Carolingian sub-kingdom of Aquitaine (781–877) and Pepin II's claim (838–864)",
  '加洛林阿基坦分国（781—877年）及丕平二世之争立（838—864年）',
  781,
  877,
  'i5_v3',
  'P00225',
  '',
  'Created by Charlemagne for his son Louis (781) and held by kings of the Carolingian house under the emperor or the West '
  "Frankish king, who named and removed them (Charles the Bald's sons, 855–877); Pepin II was a rival claimant within the house: "
  'members of the Frankish realm (I5 V3; the Rus appanage reading S184 R4 a) (S239)',
  '查理曼为其子路易所设（781年），由加洛林家族诸王在皇帝或西法兰克国王之下领有，后者可任免之（855—877年秃头查理诸子）；丕平二世为家族内之争立者：法兰克王国之成员（I5 V3；S184 R4 a之罗斯封邑解读）（S239）'),
 ('Hwicce, Magonsæte, Surrey, the Middle Angles and the Isle of Wight under Mercian or West Saxon overlords',
  '麦西亚或西撒克逊宗主下之赫威赛、马贡赛特、萨里、中盎格鲁及怀特岛',
  577,
  790,
  'i5_v3',
  'P00237',
  'CI',
  'Kings or sub-kings (reguli, subreguli) who held their lands under the kings of Mercia after Penda (Hwicce from 628, '
  "Magonsæte, the Middle Angles under Peada) or of Wessex (Wight after Cædwalla killed Arwald, 686; Surrey under Frithuwold's "
  'Mercian charter): their charters name the overlord and they made no war on their own account (I5 V3; ASC, Bede, charters) '
  '(S239)',
  '彭达以后在麦西亚诸王（赫威赛自628年、马贡赛特、皮达治下之中盎格鲁）或威塞克斯诸王（686年卡德瓦拉杀阿瓦尔德后之怀特、弗里思沃尔德之麦西亚特许状下之萨里）之下领地之王或副王：其特许状载明宗主，且无自身之战争（I5 '
  'V3；《盎格鲁-撒克逊编年史》、比德、特许状）（S239）'),
 ('Gododdin, Aeron, Manaw Gododdin, Rhos, Dunoting, the Pictish provinces of Cat and Fib, and the Kingdom of the Rhinns',
  '戈多丁、艾伦、马诺·戈多丁、罗斯、杜诺廷、皮克特之卡特与菲布诸省及林斯王国',
  550,
  1050,
  'i4',
  '',
  'CI',
  'Names known from poetry (Y Gododdin, the Book of Taliesin), genealogies and the Pictish origin legend, or from one record '
  '(the Rhinns in the Martyrology of Óengus): no recorded succession or government (I4). Gododdin fell with Din Eidyn (638) '
  '(S239)',
  '仅见于诗歌（《戈多丁》、《塔列辛之书》）、谱系与皮克特起源传说，或仅一次记载（林斯见于《奥恩古斯殉道录》）：无继承或政府记载（I4）。戈多丁随丁埃丁（638年）陷落（S239）'),
 ('Viking settlements and the Danelaw (Cliopatria "Viking settlements", "Danelaw")',
  '维京定居点与丹麦法区（Cliopatria）',
  793,
  1066,
  'non_polity',
  '',
  'CI',
  'Areas of Scandinavian settlement and law: the kingdoms within them (York, Danish East Anglia, Dublin) are in the data; the '
  'Danelaw was the part of England where English kings allowed Danish law (I1) (S239)',
  '斯堪的纳维亚人定居与法律之地区：其中之王国（约克、丹麦东盎格利亚、都柏林）已在数据中；丹麦法区乃英格兰诸王准许适用丹麦法之地（I1）（S239）'),
 ('Minor counties and lordships of the West Frankish and French kingdom (Vermandois, Maine, Vexin, Nevers, Auvergne, Rouergue, '
  'Boulogne, Ponthieu, Périgord, Angoulême, La Marche, Armagnac, Foix before 1290, Touraine, Léon)',
  '西法兰克与法兰西王国之次要伯国与领地（韦尔芒杜瓦、曼恩、韦克桑、讷韦尔、奥弗涅、鲁埃格、布洛涅、蓬蒂厄、佩里戈尔、昂古莱姆、拉马尔什、阿马尼亚克、1290年前之富瓦、都兰、莱昂）',
  900,
  1500,
  'filter',
  'P00339',
  'CI',
  'More than 30 counties and lordships passed I1 at once in the 10th–12th centuries (F1); these held no lay peerage, and none '
  "held other princes as dependants for about 25 years (F3): `filter` under either option of R1. Herbert II of Vermandois' hold "
  'on Reims and the king (923–943) lasted about 20 years (S239)',
  '10—12世纪同时通过I1之伯国与领地逾30个（F1）；此等皆未持世俗贵族院席位，亦无一将其他诸侯作为附庸约25年（F3）：在R1任一选项下均为“filter”。韦尔芒杜瓦之赫伯特二世控制兰斯与国王（923—943年）约20年（S239）'),
 ('Hiberno-Norse town kingdoms of Waterford and Limerick, 914–1170',
  '沃特福德与利默里克之爱尔兰-诺斯城镇王国，914—1170年',
  914,
  1170,
  'filter',
  'P00347',
  'CI',
  'Norse kings of a town and its district, tributary to the kings of Munster and Leinster from the late 10th century; no '
  'dependants or territory beyond their hinterland for about 25 years (F3; Dublin, P00347, passes through its York and Isles '
  'years): `filter` under either option of R2 (S239)',
  '一城及其辖区之诺斯王，10世纪末起向芒斯特与伦斯特诸王纳贡；未有约25年之附庸或超出其腹地之领土（F3；都柏林P00347凭其兼领约克与群岛之年份通过）：在R2任一选项下均为“filter”（S239）'),
 ('Low Countries and Lorraine principalities of the Empire before the Burgundian union (Lower and Upper Lorraine to 1542, '
  'Brabant, Limburg, Holland and Zeeland, Hainaut, Namur, Guelders, Loon, Luxembourg, Bar; the prince-bishoprics of Liège, '
  'Utrecht, Cambrai, Metz, Toul and Verdun)',
  '勃艮第合并之前帝国之低地与洛林诸邦（1542年前之上下洛林、布拉班特、林堡、荷兰与泽兰、埃诺、那慕尔、海尔德、洛恩、卢森堡、巴尔；列日、乌得勒支、康布雷、梅斯、图勒、凡尔登诸采邑主教区）',
  959,
  1542,
  'filter',
  'P00338',
  '',
  'Principalities of the Kingdom of Germany (Lotharingia joined East Francia in 925) without an electoral vote or a royal title; '
  "none held other princes as dependants for about 25 years (F3; the Luxembourgs' royal title belonged to Bohemia, P00355): "
  '`filter` under the G09 HRE rule (S230 R1 a), whichever option of R3 is chosen. Lorraine after the Treaty of Nuremberg (1542) '
  'is screened separately (S239)',
  '德意志王国（洛塔林吉亚于925年并入东法兰克）之诸邦，无选帝侯票或王号；无一将其他诸侯作为附庸约25年（F3；卢森堡家族之王号属波希米亚P00355）：依G09神圣罗马帝国规则（S230 R1 '
  'a）为“filter”，无论R3取何选项。1542年纽伦堡条约之后之洛林另行筛查（S239）'),
 ('Lordship of Ireland (1171–1542) and the Anglo-Norman earldoms (Ulster, Desmond, Kildare, Ormond; Cliopatria "Earldom of '
  'Ulster", "Earldom of Desmond")',
  '爱尔兰领地（1171—1542年）与盎格鲁-诺曼诸伯爵领（阿尔斯特、德斯蒙德、基尔代尔、奥蒙德；Cliopatria）',
  1171,
  1542,
  'i1',
  'P00487',
  '',
  'A dependency of England ruled by the English king as Lord of Ireland through a justiciar or lord deputy; the earls held of '
  'the English crown, and the Desmond and Kildare rebellions (1534, 1579–1583) were risings within it (I1). The land enters '
  'administrations.csv in B6. The Earldom of Desmond is not the Gaelic Kingdom of Desmond (P00511) (S239)',
  '由英格兰国王以爱尔兰领主身份经政法官或副总督治理之英格兰属地；诸伯爵领自英格兰王室，德斯蒙德与基尔代尔叛乱（1534、1579—1583年）为其内部起事（I1）。其地于B6录入administrations.csv。德斯蒙德伯爵领非盖尔之德斯蒙德王国（P00511）（S239）'),
 ('English possessions outside England: Calais (1347–1558), the Channel Islands, the Lordship of Mann (1333–1765)',
  '英格兰境外属地：加来（1347—1558年）、海峡群岛、马恩领地（1333—1765年）',
  1333,
  1765,
  'i1',
  'P00487',
  '',
  'Territories governed by the English crown through captains, bailiffs and the Stanley lords of Mann (from 1405), without their '
  'own war or foreign relations (I1); they enter administrations.csv in B4 (S239)',
  '英格兰王室经由城守、执行官与马恩之斯坦利领主（自1405年）治理之领土，无自身之战争与外交（I1）；于B4录入administrations.csv（S239）'),
 ('Appanages of the French royal house (Artois, Anjou, Berry, Orléans, Alençon, Bourbon; Cliopatria "County of Artois", "House '
  'of Bourbon")',
  '法国王室封邑（阿图瓦、安茹、贝里、奥尔良、阿朗松、波旁；Cliopatria）',
  1237,
  1527,
  'i5_v3',
  'P00339',
  '',
  'Lands granted to princes of the royal house that returned to the crown when their line failed (the Bourbon lands confiscated '
  '1527); the appanage peerages created from 1297 do not make them states: members of the crown (I5 V3; the Rus appanage reading '
  'S184 R4 a). The Valois dukes of Burgundy are screened separately (R5) (S239)',
  '授予王室亲王、其世系断绝即归还王室之领地（波旁领地1527年没收）；1297年起设立之封邑贵族院席位并不使其成为国家：王室之成员（I5 V3；S184 R4 a之罗斯封邑解读）。勃艮第瓦卢瓦诸公另行筛查（R5）（S239）'),
 ('Sovereign enclaves in France: Dombes (1523–1762), Bidache (1570–1793), Boisbelle-Henrichemont (1597–1766), Arches-Charleville '
  '(1606–1708) and Bouillon under French protection (1678–1795)',
  '法国境内之主权飞地：栋布（1523—1762年）、比达什（1570—1793年）、布瓦斯贝勒-昂里什蒙（1597—1766年）、阿尔什-沙勒维尔（1606—1708年）及法国保护下之布永（1678—1795年）',
  1523,
  1795,
  'i1',
  'P00339',
  '',
  'Lordships whose holders claimed sovereignty (their own courts and coinage) but were French princes and nobles, with no army, '
  "war or foreign relations of their own; Bouillon was held by the La Tour d'Auvergne under French garrison from 1678 (I1; I2 "
  'T1) (S239)',
  '其领主声称主权（自有法院与铸币），但皆为法国亲王与贵族，无自身之军队、战争与外交；布永自1678年在法国驻军下由拉图尔·多韦涅家族领有（I1；I2 T1）（S239）'),
 ('Monaco under Spanish and French protection (1524–1793) and the Free Cities of Menton and Roquebrune (1848–1861)',
  '西班牙与法国保护下之摩纳哥（1524—1793年）及芒通与罗克布吕讷自由市（1848—1861年）',
  1524,
  1861,
  'i2_t1',
  'P00948',
  '',
  'The treaties of Burgos and Tordesillas (1524) and Péronne (1641) placed Monaco under Spanish and then French protection with '
  'foreign garrisons; the free cities seceded in 1848 under Sardinian protection (I2 T1; S62 decided the Sardinian protectorate '
  '1815–1860) (S239)',
  '布尔戈斯与托德西利亚斯条约（1524年）及佩罗讷条约（1641年）使摩纳哥先后受西班牙与法国保护并驻有外国军队；两自由市于1848年在撒丁保护下脱离（I2 T1；S62已定1815—1860年为撒丁保护国）（S239）'),
 ('Calvinist Republic of Ghent, 1577–1584',
  '根特加尔文派共和国，1577—1584年',
  1577,
  1584,
  'i5_v3',
  'P00812',
  '',
  'A city government of the revolt that joined the Union of Utrecht and fought within its war until Parma retook Ghent (1584) '
  '(I5 V3; I3) (S239)',
  '起事中之城市政府，加入乌得勒支同盟并在其战争中作战，至1584年帕尔马收复根特（I5 V3；I3）（S239）'),
 ('Kingdom of Ireland, 1542–1800',
  '爱尔兰王国，1542—1800年',
  1542,
  1800,
  'i1',
  'P00859',
  '',
  'A dependency of England and then Great Britain administered by a viceroy appointed in London, its parliament bound by '
  "Poynings' Law (1494) and the Declaratory Act (1720) and never conducting foreign relations or war: not a polity of its own "
  '(S52, the Acts of Union record in retired_ids, P00914) (I1) (S239)',
  '英格兰及其后大不列颠之属地，由伦敦任命之总督治理，其议会受波伊宁斯法（1494年）与宣示法（1720年）约束，从未自主外交与战争：本身并非政权（S52，见retired_ids中联合法令之记录P00914）（I1）（S239）'),
 ('Insurrectionary governments in France: the Huguenot assemblies (1621–1629), the Vendée (1793–1796), the Paris Commune (1871) '
  '(Cliopatria "Huguenots")',
  '法国之起事政府：胡格诺派会议（1621—1629年）、旺代（1793—1796年）、巴黎公社（1871年）（Cliopatria）',
  1621,
  1871,
  'i3',
  'P00339',
  '',
  'Movements that administered towns or regions without proclaiming a state (the La Rochelle assembly sought rights within the '
  'kingdom; the Catholic and Royal Army fought for the king) or held Paris for about two months (18 March–28 May 1871) (I3; the '
  'S151 R6 a reading) (S239)',
  '管理城镇或地区而未宣布建国之运动（拉罗谢尔会议寻求王国内之权利；天主教王军为国王而战），或控制巴黎约两个月（1871年3月18日—5月28日）（I3；S151 R6 a之解读）（S239）'),
 ('Republic of Liège (1789–1791) and the United Belgian States (January–December 1790)',
  '列日共和国（1789—1791年）与比利时合众国（1790年1—12月）',
  1789,
  1791,
  'i3',
  'P00726',
  '',
  'Revolutionary governments of an imperial prince-bishopric and of the Austrian Netherlands (the Brabant Revolution): the '
  "United Belgian States lasted under a year, and Liège's republic was a revolutionary regime of a principality cut by the HRE "
  'filter, restored by Austrian troops (January 1791) (I3; as the Mainz Republic, S230) (S239)',
  '帝国采邑主教区与奥属尼德兰之革命政府（布拉班特革命）：比利时合众国存续不足一年，列日共和国乃被神圣罗马帝国筛选排除之公国之革命政权，1791年1月为奥军所复辟（I3；同美因茨共和国，S230）（S239）'),
 ('Republic of Connacht (1798) and the "Munster Republic" (1922)',
  '康诺特共和国（1798年）与“芒斯特共和国”（1922年）',
  1798,
  1922,
  'i3',
  '',
  '',
  'The French-backed republic of 1798 held part of Connacht for about two weeks; the "Munster Republic" was an informal name for '
  'the anti-Treaty territory of July–August 1922 that "never claimed to be a state" (I3) (S239)',
  '1798年法国支持之共和国控制康诺特部分地区约两周；“芒斯特共和国”为1922年7—8月反条约派所控地区之非正式称呼，“从未宣称为国家”（I3）（S239）'),
 ('Neutral Moresnet, 1816–1920',
  '中立莫雷斯内特，1816—1920年',
  1816,
  1920,
  'i1',
  'P00974',
  '',
  'A condominium of 3.5 km² administered by commissioners of the Netherlands (Belgium from 1830) and Prussia (I1) (S239)',
  '由荷兰（1830年起为比利时）与普鲁士专员共管之3.5平方公里共管地（I1）（S239）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=WE, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
