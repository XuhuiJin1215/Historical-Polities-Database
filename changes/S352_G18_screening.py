"""S352 — S3-G18-S, the Caribbean screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui approves
the screening and decides the Rules R1–R2.

The screen is notes/review/S3-G18-screening.csv (24 candidates, one outcome each, written by notes/scripts/s352_screening.py) and
the report notes/sessions/2026-12-01-S352-G18-screening.md. The Rules (R1–R2) change no data now: their standards text is written
by notes/scripts/s352_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 8 screened-out candidates in data/exclusions.csv (prehistoric and ceramic-age cultures; island peoples without a
common ruler, with the Kalinago; the European colonies before independence; colonies, occupations and territories after 1804; the
West Indies Associated States; buccaneer and pirate communities; slave risings and insurgent movements without a proclaimed
state; short-lived proclaimed governments). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each option of
R1–R2.

Run from the repo root:  python changes/S352_G18_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S352')
CA = 'reg.caribbean'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Prehistoric and ceramic-age cultures and ceremonial sites of the Caribbean as such (the Casimiroid and Ortoiroid Archaic, '
  'Saladoid and Huecoid, Ostionoid and Meillacoid, the Igneri, Troumassoid and Suazoid; the ball-court and ceremonial centres of '
  'Tibes and Caguana, the Chican villages of Hispaniola)',
  '加勒比史前与陶器时代文化及祭祀遗址本身（卡西米罗伊德与奥托伊罗伊德古代期、萨拉多伊德与韦科伊德、奥斯蒂奥诺伊德与梅亚科伊德、伊格内里、特鲁马索伊德与苏阿索伊德；蒂韦斯与卡瓜纳之球场与祭祀中心，伊斯帕尼奥拉之奇坎村落）',
  -4000,
  1500,
  'non_polity',
  '',
  'CC',
  'Cultures, sites and periods are not polities (§2a; T-C1): no Caribbean site shows a centre dominating a three-level '
  'settlement hierarchy with central administration (Tibes and Caguana are ball-court and ceremonial complexes of village '
  'chiefdoms); the Taíno cacicazgos of the contact period are screened under R1 (S352) (S352)',
  '文化、遗址与时期非政治实体（§2a；T-C1）：加勒比无遗址显示一中心统辖三级聚落层级并具中央管理（蒂韦斯与卡瓜纳为村落酋邦之球场与祭祀建筑群）；接触时期之泰诺酋长国依R1筛查（S352）'),
 ('Peoples and chiefdoms of the islands without a common ruler as such (the Lucayans of the Bahamas; the Guanahatabey of western '
  'Cuba; the Taíno provinces of Cuba and Jamaica under their own caciques; the Kalinago (Island Caribs) of Dominica, Saint '
  'Vincent, Saint Lucia, Grenada and the Leeward Islands, with the "Carib territory" of the treaty of 1660 and the Kalinago '
  'Territory of Dominica)',
  '无共同统治者之诸岛民族与酋邦本身（巴哈马之卢卡亚人；古巴西部之瓜纳哈塔贝伊人；古巴与牙买加各由本地酋长治理之泰诺诸省；多米尼克、圣文森特、圣卢西亚、格林纳达与背风群岛之卡利纳戈人（岛屿加勒比人），含1660年条约之“加勒比领地”与多米尼克之卡利纳戈领地）',
  1000,
  1800,
  'non_polity',
  '',
  'CC',
  'S57 candidates (the Kalinago of Dominica and Saint Vincent, check I1). Under the settled reading for chiefly and frontier '
  'peoples (I1: the Oceania case note, S147 R1 a, and S345 R2 a) a people is a polity only under one paramount over several '
  'districts through subordinate chiefs, with tribute and a seat, for about 25 years, or a standing common government: the '
  'Kalinago lived in autonomous villages under their own chiefs and chose war leaders for expeditions, and the treaty of 31 '
  'March 1660 that left Dominica and Saint Vincent "for the Caribs" was made by the English and French with many chiefs; the '
  'Lucayan and Cuban caciques ruled single islands or provinces; the Black Caribs of Saint Vincent under Chatoyer are tested in '
  'B3 (S352)',
  'S57候选（多米尼克与圣文森特之卡利纳戈人，检验I1）。依酋邦与边疆民族之既定解读（I1：大洋洲案例注释，S147 R1 a；S345 R2 '
  'a），一民族须在一位通过下属首领统治数区、具贡赋与驻地约25年之最高首领之下，或具常设共同政府，方为政权：卡利纳戈人居于各有首领之自治村落，出征时推举战争首领；1660年3月31日将多米尼克与圣文森特“留给加勒比人”之条约乃英法与众多首领所订；卢卡亚与古巴酋长各治单一岛屿或省份；圣文森特沙托耶治下之黑加勒比人于B3检验（S352）'),
 ('European colonies, posts and company or order possessions before independence (Spanish Hispaniola: the Columbian Viceroyalty '
  '1492–1526 and the Captaincy General of Santo Domingo, the French occupation 1795/1801–1809 and the España Boba 1809–1821; '
  'Spanish Cuba, Puerto Rico, Jamaica (Santiago) and Trinidad; English and British Barbados, Saint Kitts, Antigua, Montserrat, '
  'Nevis, Jamaica, the Bahamas and the Leeward and Windward Islands; French Saint-Domingue and Tortuga, Martinique, Guadeloupe '
  'and the lesser French Antilles, with the islands held by the Knights of Malta 1651–1665; the British occupation of '
  'Saint-Domingue 1793–1798; the Dutch islands; the Danish West Indies 1672–1917 with the Brandenburg lease on Saint Thomas; '
  "Courland's Tobago; Swedish Saint-Barthélemy 1784–1878)",
  '独立以前之欧洲殖民地、据点与公司或修会领地（西属伊斯帕尼奥拉：1492—1526年哥伦布总督辖区与圣多明各都督辖区、1795/1801—1809年法国占领与1809—1821年“愚蠢西班牙”；西属古巴、波多黎各、牙买加（圣地亚哥）与特立尼达；英属巴巴多斯、圣基茨、安提瓜、蒙特塞拉特、尼维斯、牙买加、巴哈马与背风及向风群岛；法属圣多明克与托尔图加、马提尼克、瓜德罗普与法属小安的列斯诸岛，含1651—1665年马耳他骑士团所领诸岛；1793—1798年英国占领圣多明克；荷属诸岛；1672—1917年丹属西印度群岛，含勃兰登堡于圣托马斯之租地；库尔兰之多巴哥；1784—1878年瑞典属圣巴泰勒米）',
  1492,
  1830,
  'i1',
  '',
  '',
  'Territories governed by officers of a European crown, chartered company or military order under a crown (I1); recorded as '
  'administrations in their batches (W10). Governors and revolutionary regimes that held a colony by their own forces while '
  'professing allegiance to the metropole (Levasseur on Tortuga, Toussaint Louverture and Rigaud in Saint-Domingue, Fédon in '
  'Grenada) are screened under R2; the maroon and native polities beside the colonies separately (S352)',
  '由欧洲王室、特许公司或王室治下骑士修会之官员治理之领土（I1）；于相应批次记为行政区（W10）。以自身武力据有殖民地而自称效忠宗主国之总督与革命政权（托尔图加之勒瓦瑟、圣多明克之杜桑·卢维杜尔与里戈、格林纳达之费东）依R2筛查；殖民地旁之逃奴与本土政权另行筛查（S352）'),
 ('Colonies, occupations and territories after 1804 (the British colonies to independence and the West Indies Federation '
  '1958–1962; the remaining British territories: Anguilla, the British Virgin Islands, the Cayman Islands, Montserrat, the Turks '
  'and Caicos Islands; the Spanish annexation of the Dominican Republic 1861–1865; Puerto Rico under Spain, with its autonomy of '
  '1897–1898, and under the United States, with the Commonwealth from 1952; the United States military governments of Cuba '
  '1898–1902 and 1906–1909 and the occupations of Haiti 1915–1934 and the Dominican Republic 1916–1924; the Danish and then '
  'United States Virgin Islands; Guadeloupe and Martinique, departments from 1946, Saint-Martin and Saint-Barthélemy; the Dutch '
  'islands, the Netherlands Antilles 1954–2010 and the autonomous countries of Aruba, Curaçao and Sint Maarten)',
  '1804年以后之殖民地、占领与领地（独立以前之英国殖民地与1958—1962年西印度联邦；其余英国领地：安圭拉、英属维尔京群岛、开曼群岛、蒙特塞拉特、特克斯和凯科斯群岛；1861—1865年西班牙兼并多米尼加共和国；西班牙治下之波多黎各（含1897—1898年自治）与美国治下之波多黎各（1952年起为自由邦）；1898—1902年与1906—1909年美国驻古巴军政府及1915—1934年占领海地、1916—1924年占领多米尼加共和国；丹属及其后美属维尔京群岛；1946年起为省之瓜德罗普与马提尼克、圣马丁与圣巴泰勒米；荷属诸岛、1954—2010年荷属安的列斯及阿鲁巴、库拉索与荷属圣马丁自治国）',
  1804,
  2026,
  'i1',
  '',
  '',
  'Colonies, occupation administrations, autonomous countries without foreign relations and territories of a state (I1, I2 T1 '
  "and T2): the Charter of the Kingdom (1954) keeps defence and foreign affairs with the Kingdom; Puerto Rico's Commonwealth "
  'leaves them to the United States; the occupations of Haiti and the Dominican Republic are the gaps or interruptions already '
  'in their spans (S57, S62); recorded as administrations in their batches (W10) (S352)',
  '殖民地、占领当局、无对外关系之自治国与国家领地（I1、I2 '
  'T1与T2）：1954年王国宪章将国防与外交保留于王国；波多黎各自由邦将之留给美国；占领海地与多米尼加共和国即其跨度中已有之中断（S57、S62）；于相应批次记为行政区（W10）（S352）'),
 ('West Indies Associated States (Antigua, Dominica, Grenada, Saint Christopher-Nevis-Anguilla, Saint Lucia and Saint Vincent, '
  '1967–1983)',
  '西印度联系邦（安提瓜、多米尼克、格林纳达、圣克里斯托弗—尼维斯—安圭拉、圣卢西亚与圣文森特，1967—1983年）',
  1967,
  1983,
  'i2_t1',
  'P01284',
  '',
  'Under the West Indies Act 1967 each state had full control of its constitution and internal self-government while the United '
  'Kingdom kept responsibility for defence and external affairs: another state conducted its foreign relations (I2 T1), not as '
  'an agent at its request (the Cook Islands from 1973, S62); each state is in the data from its independence (Grenada 1974, '
  'Dominica 1978, Saint Lucia and Saint Vincent 1979, Antigua 1981, Saint Kitts and Nevis 1983), with the associated statehood '
  'in its span note (S352)',
  '依1967年《西印度法》，各邦完全掌控其宪法与内部自治，而英国保留国防与对外事务之责：由他国处理其对外关系（I2 '
  'T1），非应其请求之代理（1973年起之库克群岛，S62）；各邦自独立起入库（格林纳达1974年、多米尼克1978年、圣卢西亚与圣文森特1979年、安提瓜1981年、圣基茨和尼维斯1983年），联系邦地位载入其跨度注释（S352）'),
 ('Buccaneer and pirate communities (the buccaneers and "Brethren of the Coast" of Tortuga and Petit-Goâve, Port Royal, the '
  '"Republic of Pirates" at Nassau 1706–1718)',
  '海盗与私掠者群体（托尔图加与小戈阿沃之私掠者与“海岸兄弟会”、罗亚尔港、1706—1718年拿骚之“海盗共和国”）',
  1630,
  1718,
  'non_polity',
  '',
  '',
  'Crews under captains they elected for a voyage, with articles for each cruise, and no government that ruled a territory or '
  'acted for all of them (I1, I3): Tortuga and Petit-Goâve had French or English governors, and at Nassau the captains held the '
  "town until Woodes Rogers's arrival as governor (1718) without a common ruler, council or proclaimed state; Levasseur's "
  'Tortuga is screened under R2 (S352)',
  '由按航次推举之船长统率、每次出航立约之船队，无统治领土或代表全体之政府（I1、I3）：托尔图加与小戈阿沃有法国或英国总督，拿骚则由诸船长据守至伍兹·罗杰斯就任总督（1718年），无共同统治者、议会或宣布之国家；勒瓦瑟之托尔图加依R2筛查（S352）'),
 ('Slave risings, peasant revolts and insurgent movements without a proclaimed state (the Santo Domingo rising of 1521; the '
  "Akwamu rising on Saint John, November 1733 – August 1734; Tacky's revolt 1760; the northern Saint-Domingue rising of 1791 "
  "under Boukman, Jean-François and Biassou, who served Spain from 1793; Boca de Nigua 1796; Bussa's rebellion 1816; the Baptist "
  "War 1831–1832; Morant Bay 1865; the Cacos and Charlemagne Péralte's provisional government, 1915–1920; the July 26 Movement's "
  '"free territory" in the Sierra Maestra, 1957–1958; the armed gangs of Port-au-Prince since 2021)',
  '无宣布国家之奴隶起义、农民起义与叛乱运动（1521年圣多明各起义；1733年11月至1734年8月圣约翰岛阿夸穆人起义；1760年塔基起义；1791年布克曼、让—弗朗索瓦与比亚苏领导之圣多明克北部起义，后二人自1793年效力西班牙；1796年博卡德尼瓜起义；1816年布萨起义；1831—1832年浸信会战争；1865年莫兰特湾起义；1915—1920年卡科斯与夏勒马涅·佩拉尔特之临时政府；1957—1958年七二六运动于马埃斯特拉山之“自由领土”；2021年以来太子港之武装帮派）',
  1521,
  2026,
  'i3',
  '',
  '',
  'Risings that held ground for weeks or months, and insurgent zones that changed hands with the campaigns, without a state they '
  "proclaimed and ran within a frontier for about a year (I3; S151 R6 a; the v1.57 note on guerrilla zones): Péralte's "
  "government held only guerrilla zones under the occupation, the Sierra Maestra zone was a rebel army's, and the gangs claim no "
  "state; the Haitian Revolution's states begin with independence (1804) or are screened under R2 (S352)",
  '据地数周或数月之起义与随战役易手之叛乱区，未宣布国家并于边界内统治约一年（I3；S151 R6 '
  'a；v1.57游击区注释）：佩拉尔特政府于占领下仅据游击区，马埃斯特拉山区为一支叛军所据，帮派不主张国家；海地革命之诸国自独立（1804年）起始或依R2筛查（S352）'),
 ("Short-lived proclaimed governments without a year's hold (the Republic of Puerto Rico of the Grito de Lares, 23–24 September "
  '1868, and the Intentona de Yauco, 1897; the Little War in Cuba, 1879–1880; the Republic of Northern Haiti of Hyppolite, 27 '
  'November 1888 – 9 October 1889, whose leader became president of Haiti; the executive council of Firmin in the Artibonite, '
  'August–October 1902; Métayer\'s "liberated" Artibonite, February–March 2004)',
  '未据地一年之短暂宣布政府（拉雷斯呼声之波多黎各共和国，1868年9月23—24日，与1897年尧科起事；1879—1880年古巴小战争；1888年11月27日至1889年10月9日伊波利特之北海地共和国，其领导人成为海地总统；1902年8—10月菲尔曼于阿蒂博尼特之执行委员会；2004年2—3月梅泰耶之“解放”阿蒂博尼特）',
  1868,
  2004,
  'i3',
  'P00927',
  '',
  'Each held its territory for less than about a year (I3; the Mali Federation precedent, S308): the Lares republic lasted a '
  "day; Hyppolite's provisional government in the north fought Légitime for ten and a half months and ended when he took "
  'Port-au-Prince and became president (a civil war within the republic, v1.9); the Republic of Spanish Haiti (1821–1822) is '
  'already recorded (X0004) (S352)',
  '各据地不足约一年（I3；马里联邦先例，S308）：拉雷斯共和国仅一日；伊波利特之北方临时政府与莱吉蒂姆交战十个半月，于其攻占太子港并就任总统时终止（共和国内之内战，v1.9）；西班牙海地共和国（1821—1822年）已有记录（X0004）（S352）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=CA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
