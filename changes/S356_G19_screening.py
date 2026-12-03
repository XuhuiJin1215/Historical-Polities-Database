"""S356 — S3-G19-S, the Central America screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R2.

The screen is notes/review/S3-G19-screening.csv (42 candidates, one outcome each, written by notes/scripts/s356_screening.py) and
the report notes/sessions/2026-12-01-S356-G19-screening.md. The Rules (R1–R2) change no data now: their standards text is written
by notes/scripts/s356_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 7 screened-out candidates in data/exclusions.csv (cultures, traditions and lesser centres; peoples without a
common ruler, with the Garifuna after 1797; fictitious and planned states; the European colonies before independence, with
Bermuda, the Providence Island colony and the junta of Zitácuaro; federal units, colonies and territories after independence;
risings and insurgent movements without a proclaimed state; short-lived proclaimed governments). Sources: enwiki and
WorldStatesmen (v1.41 §10 S4). No switches: every row holds under each option of R1–R2.

Run from the repo root:  python changes/S356_G19_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S356')
CA = 'reg.central_america'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Cultures, traditions and lesser centres of Mesoamerica and the Isthmo-Colombian area as such (the Archaic and Early Formative '
  'villages of the Mokaya and Paso de la Amada; Tlatilco, Capacha, Chupícuaro, the shaft-tomb and Teuchitlán traditions, Mezcala '
  'and Monte Alto; the Olmec, Epi-Olmec, Zapotec, Mixtec, Classic Veracruz, Huastec and Totonac cultures and the Maya '
  'civilisation as such; Chalcatzingo, Tres Zapotes, Izapa and Takalik Abaj; Gran Coclé with Sitio Conte, Gran Chiriquí, the '
  'Diquís culture with its stone spheres, and Guayabo)',
  '中部美洲与伊斯特莫—哥伦比亚地区之文化、传统与次要中心本身（莫卡亚人与帕索德拉阿马达之古代期与早期形成期村落；特拉蒂尔科、卡帕查、丘皮夸罗、竖穴墓与特乌奇特兰传统、梅斯卡拉与蒙特阿尔托；奥尔梅克、后奥尔梅克、萨波特克、米斯特克、古典韦拉克鲁斯、瓦斯特克与托托纳克文化及玛雅文明本身；查尔卡钦戈、特雷斯萨波特斯、伊萨帕与塔卡利克阿巴赫；大科克莱文化与孔特遗址、大奇里基、迪基斯文化及其石球、瓜亚沃）',
  -2000,
  1520,
  'non_polity',
  '',
  'CC',
  'Cultures, traditions and periods are not polities (§2a; T-C1): the centre-states the literature identifies are screened '
  'singly (San Lorenzo, La Venta, El Mirador, Kaminaljuyu, Teotihuacan, Monte Albán, El Tajín, Cholula, Xochicalco and Cacaxtla; '
  'the Classic Maya kingdoms under the I6 row of v1.33), and the sites named here show no centre dominating a three-level '
  'hierarchy with central administration, or were the seats of village chiefdoms (the Isthmo-Colombian area) (S356)',
  '文化、传统与时期非政治实体（§2a；T-C1）：学界认定之中心国家单独筛查（圣洛伦索、拉文塔、埃尔米拉多尔、卡米纳尔胡尤、特奥蒂瓦坎、阿尔班山、埃尔塔欣、乔卢拉、霍奇卡尔科与卡卡斯特拉；古典玛雅诸王国依v1.33之I6行），此处所列遗址无一中心统辖三级聚落层级并具中央管理，或仅为村落酋邦之驻地（伊斯特莫—哥伦比亚地区）（S356）'),
 ('Peoples of northern Mexico and the Central American lowlands without a common ruler as such (the Chichimeca peoples: '
  'Guachichil, Zacatec, Pame and Caxcan; the Tarahumara, Tepehuán, Acaxee and Huichol; the Lacandon of the modern Lacandon '
  'Jungle; the Lenca, Pech, Tolupan, Mayangna and Rama, with the war leaders Lempira and Urracá; the Emberá and Ngäbe; the '
  'Garifuna of the Central American coast after their deportation to Roatán in 1797)',
  '无共同统治者之墨西哥北部与中美洲低地诸民族本身（奇奇梅卡诸族：瓜奇奇尔、萨卡特克、帕梅与卡斯坎；塔拉乌马拉、特佩瓦内、阿卡谢与维乔尔；近代拉坎东丛林之拉坎东人；伦卡、佩奇、托卢潘、马扬纳与拉马人，及战争首领伦皮拉与乌拉卡；恩贝拉与恩戈贝人；1797年被流放至罗阿坦后之中美洲沿海加里富纳人）',
  1000,
  2026,
  'non_polity',
  '',
  'CC',
  'Under the settled reading for chiefly and frontier peoples (I1: the Oceania case note, S147 R1 a, and S345 R2 a) a people is '
  'a polity only under one paramount over several districts through subordinate chiefs, with tribute and a seat, for about 25 '
  'years, or a standing common government: these peoples lived in autonomous bands, villages or rancherías under their own '
  'headmen, and Lempira (1537–1538) and Urracá (to 1531) led alliances of caciques for a war. The Garifuna landed at Roatán '
  '(1797) and settled from Trujillo to the Belize coast in villages under their own headmen, under the Spanish, then Honduran, '
  'Guatemalan and British authorities (as X1566 for Saint Vincent). The Yaqui under Cajeme, the Cora of the Nayar and the Guna '
  'General Congress are tested in their batches (S356)',
  '依酋邦与边疆民族之既定解读（I1：大洋洲案例注释，S147 R1 a；S345 R2 '
  'a），一民族须在一位通过下属首领统治数区、具贡赋与驻地约25年之最高首领之下，或具常设共同政府，方为政权：诸族居于各有首领之自治游群、村落或牧场，伦皮拉（1537—1538年）与乌拉卡（至1531年）仅为一场战争统率诸酋长之联盟。加里富纳人于1797年登陆罗阿坦，自特鲁希略至伯利兹沿岸定居于各有首领之村落，先后受西班牙、洪都拉斯、危地马拉与英国当局管辖（同圣文森特之X1566）。卡赫梅治下之雅基人、纳亚尔之科拉人与古纳大会议于相应批次检验（S356）'),
 ('Fictitious and planned states (Gregor MacGregor\'s "Principality of Poyais", 1821–1837, sold to investors in London and Paris '
  'from a land grant of the Mosquito king; Linconia, the colony for freed African Americans planned in 1862)',
  '虚构与计划中之国家（格雷戈尔·麦格雷戈之“波亚伊斯公国”，1821—1837年，以米斯基托国王之土地赠予在伦敦与巴黎向投资者兜售；1862年为获释非裔美国人计划之林肯尼亚殖民地）',
  1821,
  1862,
  'non_polity',
  '',
  '',
  'Neither had a government that ruled a territory (I1, I3): Poyais was a fiction of its "cazique", whose 250 settlers of '
  '1822–1823 found untouched forest on the Black River, and Linconia was a plan of the Lincoln administration never carried out '
  '(S356)',
  '二者均无统治领土之政府（I1、I3）：波亚伊斯为其“酋长”所虚构，1822—1823年之250名移民在黑河仅见未开发之森林；林肯尼亚为林肯政府之计划，从未实施（S356）'),
 ('European colonies, settlements and company possessions before independence (New Spain with its audiencias, the captaincy of '
  'Yucatán, Nueva Galicia, the Provincias Internas, Chiapas and Soconusco; the Kingdom (Captaincy General) of Guatemala with the '
  'governorships of Honduras, Nicaragua and Costa Rica; Castilla de Oro and Tierra Firme, with Veragua and the Columbus duchy of '
  '1537–1556; Scottish New Caledonia in Darién, 1698–1700; the Providence Island colony, 1630–1641; Bermuda under the Virginia '
  "and Somers Isles companies, 1612–1684, and as a crown colony; the Baymen's Bay settlement in Belize and the Black River "
  "settlement, 1749–1787; the British posts on Roatán, 1742–1752 and 1779–1782) and the juntas that governed in Ferdinand VII's "
  'name (the Supreme National American Junta at Zitácuaro, 1811–1813)',
  '独立以前之欧洲殖民地、定居点与公司领地（新西班牙及其检审庭、尤卡坦都督辖区、新加利西亚、内陆诸省、恰帕斯与索科努斯科；危地马拉王国（都督辖区）及洪都拉斯、尼加拉瓜与哥斯达黎加诸省；黄金卡斯蒂利亚与陆地省，含贝拉瓜及1537—1556年哥伦布公爵领；1698—1700年达连之苏格兰新喀里多尼亚；1630—1641年普罗维登斯岛殖民地；1612—1684年弗吉尼亚公司与萨默斯群岛公司治下之百慕大，及其后之王室殖民地；伯利兹海湾人之海湾定居点与1749—1787年黑河定居点；1742—1752年与1779—1782年罗阿坦之英国据点）及以费尔南多七世名义施政之执政委员会（1811—1813年锡塔夸罗之美洲最高国民执政委员会）',
  1502,
  1821,
  'i1',
  '',
  '',
  'Territories governed by officers of a European crown or chartered company (I1); recorded as administrations in their batches '
  "(W10). The Bay settlement's Public Meeting and magistrates governed the logwood cutters as British subjects under the "
  'treaties of 1763, 1783 and 1786, and the Black River settlement had a superintendent from Jamaica. The junta of Zitácuaro '
  'governed in the name of Ferdinand VII (S345; the S352 R2 a note); the insurgent Congress of Anáhuac, which declared '
  'independence (1813), is tested in B3. Bermuda and the Providence Island colony, handed over by G18, are recorded here (S356)',
  '由欧洲王室或特许公司官员治理之领土（I1）；于相应批次记为行政区（W10）。海湾定居点之公众会议与治安官依1763、1783与1786年条约以英国臣民身份治理伐木者，黑河定居点设有牙买加派驻之监督官。锡塔夸罗执政委员会以费尔南多七世名义施政（S345；S352 '
  'R2 a注释）；宣布独立（1813年）之阿纳瓦克起义议会于B3检验。百慕大与普罗维登斯岛殖民地由G18移交，记于此处（S356）'),
 ('Federal units, colonies and territories after independence (the states of the Federal Republic of Central America, 1824–1840, '
  'with Los Altos, 1838–1840; the Mexican states, departments and territories, with the Federated Republic of Yucatán, '
  '1823–1835, and Tlaxcala Territory; the Free State of Panama and the Sovereign State of Panama in New Granada and Colombia, '
  '1855–1886; British Honduras, as a settlement to 1862 and a colony to 1981; the Colony of the Bay Islands, 1852–1861; Bermuda '
  'as a British territory; the Panama Canal Zone, 1903–1979; the Swan Islands, 1863–1972, and the Corn Islands lease, 1914–1971; '
  'the United States occupations of Mexico City, 1847–1848, and Veracruz, 1914; the kings of Talamanca as political chiefs under '
  'Costa Rica, 1862–1910; the comarcas of Guna Yala and Emberá-Wounaan)',
  '独立以后之联邦单位、殖民地与领地（1824—1840年中美洲联邦共和国诸州，含1838—1840年洛斯阿尔托斯；墨西哥诸州、省与领地，含1823—1835年尤卡坦联邦共和国与特拉斯卡拉领地；1855—1886年新格拉纳达与哥伦比亚之巴拿马自由州与巴拿马主权州；英属洪都拉斯，1862年前为定居点，至1981年为殖民地；1852—1861年海湾群岛殖民地；作为英国领地之百慕大；1903—1979年巴拿马运河区；1863—1972年天鹅群岛与1914—1971年科恩群岛租借；1847—1848年美国占领墨西哥城与1914年占领韦拉克鲁斯；1862—1910年作为哥斯达黎加政治首领之塔拉曼卡国王；古纳亚拉与恩贝拉—沃乌南特区）',
  1821,
  2026,
  'i1',
  'P00963',
  '',
  'Members of federal states whose constitutions kept war and foreign relations with the federation (I1; as X1525 for the '
  'Colombian and Venezuelan states; Los Altos is retired P00984, S56 D9), colonies and leased or occupied territories of another '
  "state (I1, I2 T2), and indigenous authorities that recognised the republic's sovereignty (the Talamanca kings, recognised by "
  'Costa Rica as political chiefs in 1867); recorded as administrations in their batches (W10). The State of the Isthmus '
  '(1840–1841), which declared itself sovereign, is tested in B6 (S356)',
  '宪法将战争与对外关系保留于联邦之联邦国家成员（I1；同哥伦比亚与委内瑞拉诸州之X1525；洛斯阿尔托斯为已退役之P00984，S56 D9）、他国之殖民地及租借或占领领土（I1、I2 '
  'T2），及承认共和国主权之本土权威（塔拉曼卡国王于1867年获哥斯达黎加承认为政治首领）；于相应批次记为行政区（W10）。宣布主权之地峡国（1840—1841年）于B6检验（S356）'),
 ('Risings and insurgent movements without a proclaimed state (the Mixtón War, 1540–1542; the Acaxee, 1601, and Tepehuán, '
  '1616–1620, risings; the Tipu rising, 1638; the Tzeltal rising, 1712; Jacinto Canek, 1761; the Yaqui and Mayo wars outside '
  "Cajeme's years; the Caste War of Yucatán outside Chan Santa Cruz and Icaiché; the Maderista rising, 1910–1911; Zapata's "
  "Liberation Army of the South and the Morelos Commune, 1911–1919, and Villa's Division of the North; the Cristero War, "
  "1926–1929; Sandino's army, 1927–1933; the Salvadoran rising of 1932; the guerrilla zones of the FSLN before 1979, the "
  "Contras, the FMLN and the URNG; the EZLN's autonomous municipalities and caracoles in Chiapas since 1994; the EPR)",
  '无宣布国家之起义与叛乱运动（1540—1542年米斯通战争；1601年阿卡谢与1616—1620年特佩瓦内起义；1638年蒂普起义；1712年策尔塔尔起义；1761年哈辛托·卡内克起义；卡赫梅时期以外之雅基与马约战争；昌圣克鲁斯与伊凯切以外之尤卡坦种姓战争；1910—1911年马德罗派起义；1911—1919年萨帕塔之南方解放军与莫雷洛斯公社，及比利亚之北方师；1926—1929年基督战争；1927—1933年桑地诺军；1932年萨尔瓦多起义；1979年前桑解阵、反政府军、法拉本多·马蒂民族解放阵线与危地马拉全国革命联盟之游击区；1994年以来萨帕塔民族解放军于恰帕斯之自治市镇与“蜗牛”；人民革命军）',
  1540,
  2026,
  'i3',
  '',
  '',
  'Risings that held ground for weeks or months, insurgent zones that changed hands with the campaigns, and movements that '
  'administered territory without proclaiming a state (I3; S151 R6 a; the v1.57 note on guerrilla zones): the Morelos Commune '
  'governed the state of Morelos under the Plan of Ayala as part of a Mexico it sought to reform, Sandino fought the occupation '
  'in the name of Nicaragua, and the EZLN claims autonomy within Mexico; the Maya state of Chan Santa Cruz, the Icaiché, '
  "Cajeme's Yaqui and the insurgent Congress of 1813–1815 are tested in B3 (S356)",
  '据地数周或数月之起义、随战役易手之叛乱区，及管理领土而未宣布国家之运动（I3；S151 R6 '
  'a；v1.57游击区注释）：莫雷洛斯公社依《阿亚拉计划》治理莫雷洛斯州，视之为其欲改革之墨西哥之一部，桑地诺以尼加拉瓜之名抗击占领，萨帕塔民族解放军主张墨西哥境内之自治；昌圣克鲁斯玛雅国、伊凯切人、卡赫梅之雅基人与1813—1815年起义议会于B3检验（S356）'),
 ("Short-lived proclaimed governments without a year's hold (the first Republic of Yucatán, 29 May – 23 December 1823, which "
  "joined the Mexican federation; William Walker's Republic of Baja California and Sonora, November 1853 – May 1854; the revived "
  'State of Los Altos, September 1848 – May 1849; the Federation of Central America, whose provisional federal council sat at '
  'Tegucigalpa from October 1921 to January 1922; the Guna Republic of Tule, February–March 1925)',
  '未据地一年之短暂宣布政府（1823年5月29日—12月23日之第一尤卡坦共和国，后加入墨西哥联邦；1853年11月至1854年5月威廉·沃克之下加利福尼亚与索诺拉共和国；1848年9月至1849年5月复立之洛斯阿尔托斯国；1921年10月至1922年1月临时联邦委员会驻特古西加尔巴之中美洲联邦；1925年2—3月古纳人之图莱共和国）',
  1823,
  1925,
  'i3',
  'P00994',
  '',
  'Each held its territory for less than about a year (I3; the Mali Federation precedent, S308): Walker held La Paz and Ensenada '
  'for weeks and left for the United States in May 1854; the Guatemalan coup of December 1921 ended the federation before its '
  'organs governed the three states; the Tule republic ended with the agreement of March 1925 brokered by the United States. The '
  'Republic of the Rio Grande (1840) is already recorded (X0001) (S356)',
  '各据地不足约一年（I3；马里联邦先例，S308）：沃克据拉巴斯与恩塞纳达数周，1854年5月退回美国；1921年12月危地马拉政变使联邦机构未及治理三国即告终结；图莱共和国以1925年3月美国斡旋之协议告终。格兰德河共和国（1840年）已有记录（X0001）（S356）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=CA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
