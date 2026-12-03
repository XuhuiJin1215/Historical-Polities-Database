"""S363 — S3-G20-S, the North America screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R2.

The screen is notes/review/S3-G20-screening.csv (38 candidates, one outcome each, written by notes/scripts/s363_screening.py) and
the report notes/sessions/2026-12-02-S363-G20-screening.md. The Rules (R1–R2) change no data now: their standards text is written
by notes/scripts/s363_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 9 screened-out candidates in data/exclusions.csv (cultures, traditions and lesser centres; peoples without a
common ruler or standing government; military alliances and pan-tribal movements; European colonies and company possessions
before independence; the states under the Continental Congress, the Articles and the Confederacy; federal units, territories
and dependencies after independence; short-lived proclaimed governments; the Dominion of Newfoundland; fictitious and legendary
states). Sources: enwiki and WorldStatesmen (v1.41 §10 S4). No switches: every row holds under each option of R1–R2.

Run from the repo root:  python changes/S363_G20_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S363')
NA = 'reg.north_america'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Cultures, traditions and lesser centres of North America as such (the Paleo-Indian and Archaic cultures; Poverty Point; the '
  'Adena and Hopewell traditions and Fort Ancient; the Mississippian, Plaquemine and Caddoan cultures as such and their lesser '
  'centres, among them Kincaid, Angel, Ocmulgee, Lake Jackson, Town Creek and Toqua; the Hohokam, Mogollon, Fremont and Patayan '
  "cultures and the Ancestral Puebloans as a culture, with Mesa Verde; the Dorset and Thule cultures; the Norse camp at L'Anse "
  'aux Meadows)',
  '北美洲之文化、传统与次要中心本身（古印第安与古代期诸文化；波弗蒂角；阿德纳与霍普韦尔传统及古堡文化；密西西比、普拉克明与卡多文化本身及其次要中心，包括金凯德、安吉尔、奥克马尔吉、杰克逊湖、汤溪与托夸；霍霍坎、莫戈隆、弗里蒙特与帕塔扬文化及作为文化之古普韦布洛人，含梅萨维德；多塞特与图勒文化；兰塞奥兹牧草地之诺斯人营地）',
  -1700,
  1700,
  'non_polity',
  '',
  'CC',
  'Cultures, traditions and periods are not polities (§2a; T-C1): the centres the literature treats as polities are screened '
  'singly (Cahokia, Chaco Canyon with Aztec, Moundville, Etowah and Spiro; the paramount chiefdoms of the 16th-century Spanish '
  'record), and the centres named here led village chiefdoms or show no centre dominating a three-level hierarchy with central '
  'administration; the Norse camp was a seasonal base of the Greenland settlement (X0882) (S363)',
  '文化、传统与时期非政治实体（§2a；T-C1）：学界视为政治实体之中心单独筛查（卡霍基亚、查科峡谷及阿兹特克遗址、蒙德维尔、埃托瓦与斯皮罗；16世纪西班牙记载之最高酋邦），此处所列中心仅为村落酋邦之驻地，或无一中心统辖三级聚落层级并具中央管理；诺斯人营地为格陵兰定居点之季节性据点（X0882）（S363）'),
 ('Peoples without a common ruler or standing government as such (the Plains peoples: the Oceti Sakowin of the Lakota, Dakota '
  'and Nakota, the Cheyenne, Arapaho, Kiowa, Crow, Pawnee and Osage, and the Blackfoot and Iron confederacies; the Apache and '
  'Navajo before their reservation governments; the peoples of the Great Basin, California, the Plateau and the Northwest Coast, '
  'with the Tlingit, Haida and Kwakwakaʼwakw; the Cree, Dene and Inuit; the Algonquian peoples of the Great Lakes and the '
  "Atlantic, with the Lenape, Shawnee, Miami, Ojibwe, Odawa and Potawatomi and their Council of Three Fires, the Mi'kmaq and the "
  'Illinois Confederation; the Yamasee, Westo and Catawba)',
  '无共同统治者或常设政府之诸民族本身（平原诸族：拉科塔、达科他与纳科塔之七议火、夏延、阿拉帕霍、基奥瓦、克罗、波尼与奥塞奇，及黑脚与铁邦联；保留地政府以前之阿帕奇与纳瓦霍；大盆地、加利福尼亚、高原与西北海岸诸族，含特林吉特、海达与夸夸嘉夸；克里、德内与因纽特；五大湖与大西洋沿岸之阿尔冈昆诸族，含伦尼莱纳佩、肖尼、迈阿密、奥吉布瓦、渥太华与波塔瓦托米及其三火议会、米克马克与伊利诺伊联盟；雅马西、韦斯托与卡托巴）',
  1500,
  1900,
  'non_polity',
  '',
  'CC',
  'Under the settled reading for chiefly and frontier peoples (I1: the Oceania case note, S147 R1 a; S345 R2 a) a people is a '
  'polity only under one paramount over several groups through subordinate chiefs he installed or confirmed, with tribute and a '
  'seat, for about 25 years, or a standing common government acting for its members (I5 v1.12 step 1): these peoples lived in '
  'autonomous bands, villages or towns under their own chiefs, whose councils met for war, the hunt or ceremony (the Sun Dance, '
  'the potlatch) and whose treaties with the colonial powers and the United States were made band by band. The Illinois were "a '
  'loosely organized group of 12 or 13 tribes" (enwiki). Peoples with a paramount or a standing council are tested in G20 B1 '
  '(the Haudenosaunee, Powhatan, the Calusa, the Natchez, the Iroquoian and Caddo confederacies, the Wabanaki, the New England '
  'sachemships, the southeastern nations, the Comanche) (S363)',
  '依酋邦与边疆民族之既定解读（I1：大洋洲案例注释，S147 R1 a；S345 R2 a），一民族须在一位通过其任命或确认之下属首领统治数群、具贡赋与驻地约25年之最高首领之下，或具代表成员对外行动之常设共同政府（I5 '
  'v1.12第一步），方为政权：诸族居于各有首领之自治游群、村落或城镇，其议会为战争、狩猎或仪式（太阳舞、夸富宴）而集，其与殖民列强及美国之条约逐群订立。伊利诺伊人为“由12或13个部落组成之松散群体”（英文维基）。有最高首领或常设议会之民族于G20 '
  'B1检验（豪德诺索尼、波瓦坦、卡卢萨、纳奇兹、易洛魁语系与卡多诸联盟、瓦巴纳基、新英格兰诸酋长国、东南诸民族、科曼奇）（S363）'),
 ("Military alliances and pan-tribal movements (Pontiac's alliance, 1763–1766; the Northwestern Confederacy or United Indian "
  "Nations, 1785–1795, with the Wabash Confederacy; Tecumseh's confederacy, 1808–1813; the Red Stick Creeks, 1813–1814; Black "
  "Hawk's band, 1832; the Ghost Dance, 1889–1890)",
  '军事同盟与泛部落运动（1763—1766年庞蒂亚克同盟；1785—1795年西北邦联即“印第安联合诸民族”，含沃巴什联盟；1808—1813年特库姆塞邦联；1813—1814年红棍克里克人；1832年黑鹰部众；1889—1890年鬼舞运动）',
  1763,
  1890,
  'non_polity',
  '',
  '',
  'Temporary military alliances and single-war leagues are not polities (I5 v1.12 step 1): each joined the warriors of many '
  'peoples under war leaders and a prophet (Tenskwatawa) for one struggle against Britain or the United States, without a '
  'standing government of the members, a territory of its own or a succession (S363)',
  '临时军事同盟与单一战争联盟非政权（I5 v1.12第一步）：各为一场对英国或美国之斗争，在战争首领与先知（滕斯克瓦塔瓦）之下聚合多族战士，无成员之常设政府、自有领土或继承（S363）'),
 ('European colonies, settlements and company possessions before independence (New France with Canada, Acadia, Île Royale and '
  'Louisiana; New Netherland and New Sweden; the English and British colonies with the Thirteen Colonies, the New England '
  'Confederation of 1643–1684, the Dominion of New England, Newfoundland, Nova Scotia, the Province of Quebec, Upper and Lower '
  "Canada, the Province of Canada and the Maritime colonies; Rupert's Land and the North-Western Territory under the Hudson's "
  'Bay Company; Spanish Florida, Santa Fe de Nuevo México, Spanish Texas, Spanish Louisiana and the Californias; Russian America '
  'under the Russian-American Company, with Fort Ross; and the provincial congresses and committees of 1774–1776)',
  '独立以前之欧洲殖民地、定居点与公司领地（新法兰西及加拿大、阿卡迪亚、皇家岛与路易斯安那；新尼德兰与新瑞典；英格兰与英国殖民地，含十三殖民地、1643—1684年新英格兰联盟、新英格兰自治领、纽芬兰、新斯科舍、魁北克省、上下加拿大、加拿大省与沿海诸殖民地；哈德逊湾公司治下之鲁珀特地与西北领地；西属佛罗里达、新墨西哥圣菲、西属得克萨斯、西属路易斯安那与加利福尼亚；俄美公司治下之俄属美洲，含罗斯堡；及1774—1776年之各省议会与委员会）',
  1534,
  1867,
  'i1',
  '',
  '',
  'Colonies, company possessions and the colonial unions of a crown are not polities (I1, I2): their governors and councils held '
  'office under the French, Dutch, Swedish, English and British, Spanish and Russian crowns or under companies chartered by '
  "them; the revolutionary congresses and committees of 1774–1776 governed in the King's name until the declaration of "
  'independence starts the United States (P00895, S51). Their administrations are recorded in G20 B1 and B2 (W10) (S363)',
  '殖民地、公司领地与一国王室下之殖民地联合非政权（I1、I2）：其总督与议会在法国、荷兰、瑞典、英格兰与英国、西班牙与俄国王室或其特许公司之下任职；1774—1776年之革命议会与委员会以国王名义施政，至宣布独立方开始美国（P00895，S51）。其行政机构于G20 '
  'B1与B2记录（W10）（S363）'),
 ('States of the United States under the Continental Congress and the Articles of Confederation (1776–1789) and states of the '
  'Confederate States (1861–1865)',
  '大陆会议与《邦联条例》下之美国各州（1776—1789年）及美利坚联盟国各州（1861—1865年）',
  1776,
  1865,
  'i5_v3',
  'P00895',
  '',
  'The thirteen states governed themselves under their own constitutions, militias and revenue, but the Articles (art. VI, IX) '
  'gave Congress the conduct of war, peace and foreign relations and barred the states from embassies, treaties and alliances '
  'without its consent; the Confederate constitution did the same for its states. Under the Swiss-canton reading (S230 R4 a; '
  'S345 R4 a) they are members that fail V3: their separate acts fell within the union or were its civil war. After 1789 the '
  'states are units of a federation (the federal units row) (S363)',
  '十三州依各自宪法、民兵与税收自治，但《邦联条例》（第六、九条）将战争、媾和与对外关系交由国会，未经其同意禁止各州遣使、缔约与结盟；联盟国宪法于其各州亦然。依瑞士州之解读（S230 R4 a；S345 R4 '
  'a），各州为不符V3之成员：其单独行动属联合之内或为其内战。1789年后各州为联邦之单位（见联邦单位一行）（S363）'),
 ('Federal units, territories and dependencies after independence, and governments that claimed a place in them (the states and '
  'territories of the United States, with Alaska and the Indian Territory as federal units; the provinces and territories of '
  'Canada, with Nunavut; Greenland after 1953 and Saint Pierre and Miquelon; the State of Deseret, 1849–1851, a provisional '
  "state government that sought admission to the Union; James Strang's kingdom on Beaver Island, 1850–1856; the tribal, First "
  'Nations and Inuit governments under federal law since 1907)',
  '独立以后之联邦单位、领地与属地，及自居其中一员之政府（美国各州与领地，含阿拉斯加与作为联邦单位之印第安领地；加拿大各省与领地，含努纳武特；1953年后之格陵兰与圣皮埃尔和密克隆；1849—1851年寻求加入联邦之德塞雷特临时州政府；1850—1856年詹姆斯·斯特朗之比弗岛王国；1907年以来依联邦法律之部落、第一民族与因纽特政府）',
  1789,
  2026,
  'i1',
  '',
  '',
  'Units of a federal state and dependencies are not polities (I1); a government that claims only to be a unit of the state it '
  "seeks to join is not one either (the S322 R5 a note): Deseret's General Assembly petitioned Congress for statehood and gave "
  'way to the Utah Territory, and Strang, a "king" of his church, sat in the Michigan legislature. Modern tribal and First '
  'Nations governments run their lands under the plenary power of Congress or the Indian Act. The self-governing nations of the '
  'treaty era (1785–1907) are rule R2 of this screening (S363)',
  '联邦国家之单位与属地非政权（I1）；仅自居其欲加入之国家一单位之政府亦非政权（S322 R5 '
  'a注释）：德塞雷特议会向国会请求建州，后为犹他领地所取代；斯特朗为其教会之“国王”，曾任密歇根州议员。近代部落与第一民族政府依国会之全权或《印第安法》治理其土地。条约时代（1785—1907年）之自治民族属本筛查之规则R2（S363）'),
 ("Short-lived proclaimed governments and proclamations without a year's hold (the Transylvania Colony, 1775–1776; Elijah "
  "Clarke's Trans-Oconee Republic, 1794; the Republic of East Florida, 1812–1814; the Gutiérrez–Magee Republic of Texas, "
  "April–August 1813; Gregor MacGregor's Republic of the Floridas on Amelia Island, 1817; James Long's Republic of Texas, 1819; "
  'the Republic of Fredonia, December 1826 – January 1827; the Republics of Lower and Upper Canada, 1837–1838; the Republic of '
  'Manitobah, 1867–1868; the Provisional Government of Saskatchewan, March–May 1885; the Free State of Jones, 1863–1864; the '
  'Republic of New Afrika, 1968; the Conch Republic, 1982; the Republic of Lakotah, 2007; micronations)',
  '未据地一年之短暂宣布政府与宣言（1775—1776年特兰西瓦尼亚殖民地；1794年以利亚·克拉克之奥科尼河外共和国；1812—1814年东佛罗里达共和国；1813年4—8月古铁雷斯—马吉之得克萨斯共和国；1817年格雷戈尔·麦格雷戈于阿米利亚岛之佛罗里达共和国；1819年詹姆斯·朗之得克萨斯共和国；1826年12月—1827年1月弗里多尼亚共和国；1837—1838年下加拿大与上加拿大共和国；1867—1868年马尼托巴共和国；1885年3—5月萨斯喀彻温临时政府；1863—1864年琼斯自由州；1968年新非洲共和国；1982年海螺共和国；2007年拉科塔共和国；微型国家）',
  1775,
  2007,
  'i3',
  '',
  '',
  "None held a defined territory under its own administration for about a year (I3; v1.57): Virginia annulled Henderson's "
  "purchase (1776); Georgia's militia dispersed Clarke's settlers within months; the East Florida Patriots held Fernandina only "
  'behind American troops (T3) and lost it on their withdrawal; the Texas republics of 1813 and 1819 and Fredonia were crushed '
  'within months; MacGregor held Amelia Island from June to December 1817; the Canadian republics were proclaimed by rebels on '
  "Navy Island and across the border; Spence's Manitobah was refused by Britain; Riel's provisional government of 1885 fell at "
  'Batoche; the Free State of Jones was a band of deserters; the rest claimed no territory. The California Republic, West '
  'Florida and the Rio Grande are recorded already (X0001–X0003) (S363)',
  '无一以自有行政据有明确领土约一年（I3；v1.57）：弗吉尼亚废止亨德森之购地（1776年）；佐治亚民兵数月内驱散克拉克之移民；东佛罗里达“爱国者”仅靠美军据费尔南迪纳（T3），美军撤离即失；1813年与1819年之得克萨斯共和国及弗里多尼亚数月内被击溃；麦格雷戈于1817年6—12月据阿米利亚岛；加拿大诸共和国由叛军于海军岛及边境外宣布；斯彭斯之马尼托巴为英国所拒；里尔1885年之临时政府败于巴托什；琼斯自由州为逃兵武装；余者未据领土。加利福尼亚共和国、西佛罗里达与格兰德河已记录（X0001—X0003）（S363）'),
 ('Dominion of Newfoundland (1907 – 1934) and the Commission of Government (1934 – 1949)',
  '纽芬兰自治领（1907—1934年）与政府委员会（1934—1949年）',
  1907,
  1949,
  'i2_t1',
  'P00859',
  '',
  'Under I2 T1 (S62) a dominion is a polity only once the Statute of Westminster took effect for it: sections 2–6 applied to '
  'Newfoundland only on adoption by its legislature, which never adopted them, so Britain conducted its foreign relations '
  'throughout; from 16 February 1934 a Commission of Government appointed by and answerable to the British government replaced '
  'its legislature (T2), until it joined Canada as its tenth province (31 March 1949) (S363)',
  '依I2 '
  'T1（S62），自治领须《威斯敏斯特法》对其生效方为政权：该法第2—6条仅于纽芬兰议会采纳后适用，而其议会从未采纳，故其对外关系始终由英国主持；1934年2月16日起，由英国政府任命并对其负责之政府委员会取代其议会（T2），至1949年3月31日作为第十省加入加拿大（S363）'),
 ('Fictitious and legendary states (the "Kingdom of Saguenay" and Norumbega; Chicora; the Republic of Madawaska; the State of '
  'Scott; the Republic of Winston; the Washitaw Nation)',
  '虚构与传说中之国家（“萨格奈王国”与诺伦贝加；奇科拉；马达瓦斯卡共和国；斯科特州；温斯顿共和国；瓦希托民族）',
  1521,
  1990,
  'non_polity',
  '',
  '',
  'None had a government that ruled a territory (I1, I3): Saguenay, Norumbega and Chicora were tales told to Cartier and the '
  'Spanish slavers; Madawaska\'s "republic" is a local jest of the border dispute; the secessions of Scott County (Tennessee) '
  'and Winston County (Alabama) are legends of the Civil War; the Washitaw Nation is a modern sovereign-citizen claim (S363)',
  '均无统治领土之政府（I1、I3）：萨格奈、诺伦贝加与奇科拉为讲给卡蒂埃与西班牙奴隶贩子之传说；马达瓦斯卡“共和国”为边界争端中之地方戏称；斯科特县（田纳西）与温斯顿县（阿拉巴马）之脱离为内战传说；瓦希托民族为近代“主权公民”式主张（S363）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=NA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
