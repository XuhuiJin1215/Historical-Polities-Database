"""S345 — S3-G17-S, the South America screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R4.

The screen is notes/review/S3-G17-screening.csv (47 candidates, one outcome each, written by notes/scripts/s345_screening.py) and
the report notes/sessions/2026-12-01-S345-G17-screening.md. The Rules (R1–R4) change no data now: their standards text is written
by notes/scripts/s345_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 10 screened-out candidates in data/exclusions.csv (prehistoric and formative cultures; lowland and southern
peoples without a common ruler; legendary kingdoms; the European colonies before independence; colonies and territories after
it; units within the independent states; the member republics of the Peru-Bolivian Confederation; the juntas in the name of
Ferdinand VII; short-lived risings and proclaimed governments; insurgent movements without a proclaimed state).
Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each option of R1–R4.

Run from the repo root:  python changes/S345_G17_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S345')
SA = 'reg.south_america'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Prehistoric and formative cultures and archaeological sites of South America as such (the Paleo-Indian and Archaic sites, '
  'Chinchorro, Valdivia, Machalilla and Chorrera, Cupisnique and Casma–Sechín, Paracas and Nazca, Lima, Recuay, Virú (Gallinazo) '
  'and Salinar, Chiripa and Wankarani, Mollo, Chancay and Chiribaya, Tumaco–La Tolita, San Agustín, Calima, Marajoara)',
  '南美洲史前与形成期文化及考古遗址本身（古印第安与古代期遗址、钦乔罗、巴尔迪维亚、马查利亚与乔雷拉、库皮斯尼克与卡斯马—塞钦、帕拉卡斯与纳斯卡、利马、雷夸伊、维鲁（加利纳索）与萨利纳尔、奇里帕与万卡拉尼、莫约、昌凯与奇里巴亚、图马科—拉托利塔、圣阿古斯丁、卡利马、马拉若）',
  -9000,
  1500,
  'non_polity',
  '',
  'CC',
  'Cultures, sites and periods are not polities (§2a; T-C1): none shows one centre dominating a three-level settlement hierarchy '
  'with monumental architecture and central administration of its own (Nazca and Paracas are read as chiefdoms around ceremonial '
  'centres such as Cahuachi; Chancay and Chiribaya as valley societies); Wari and Tiwanaku are added and Caral, Chavín, Pukara, '
  'the Southern Moche and Sicán tested in B1 (S345)',
  '文化、遗址与时期非政治实体（§2a；T-C1）：均未见单一中心统辖三级聚落层级并具自身纪念性建筑与中央管理（纳斯卡与帕拉卡斯被视为围绕卡瓦奇等祭祀中心之酋邦；昌凯与奇里巴亚为河谷社会）；瓦里与蒂瓦纳库于B1增补，卡拉尔、查文、普卡拉、南莫切与西坎于B1检验（S345）'),
 ('Ethnic groups, chiefdoms and stateless societies of the lowlands and the far south as such (the Tupi-Guarani peoples: '
  'Tupinambá, Tupiniquim, Guaraní; the Arawak and Carib peoples of the Orinoco and the Guianas: Lokono, Kalina; the chiefdoms of '
  'the Amazon met by Carvajal in 1542: Aparia, Machiparo, the Omagua, the Tapajó; the Shuar; the Diaguita and Calchaquí, Huarpe '
  "and Comechingón; the Tehuelche, Selk'nam and the canoe peoples of Tierra del Fuego)",
  '低地与南端之民族、酋邦与无国家社会本身（图皮—瓜拉尼诸民族：图皮南巴、图皮尼金、瓜拉尼；奥里诺科与圭亚那之阿拉瓦克与加勒比诸民族：洛科诺、卡利纳；1542年卡瓦哈尔所遇亚马孙诸酋邦：阿帕里亚、马奇帕罗、奥马瓜、塔帕若；舒阿尔；迪亚吉塔与卡尔查基、瓦尔佩与科梅钦贡；特维尔切、塞尔克南与火地岛独木舟诸民族）',
  1500,
  1900,
  'non_polity',
  '',
  'CC',
  'Societies without a common ruler or standing government acting for all their units (I1): the Tupinambá villages made war and '
  "alliances one by one, Carvajal's Amazonian lords are known from one voyage and the Tapajó from accounts of the 1620s–1660s "
  'without a ruler list, the Diaguita "were not a unified" people and fought the Calchaquí wars as allied valleys, and the Shuar '
  'had no chiefs above the household group; the frontier peoples whose chiefs treated with Spain, Chile or Argentina as units '
  '(the Mapuche, the Pampas confederations, the Wayuu, the Chiriguano and the Chaco peoples) are screened under R2 (S345)',
  '无共同统治者或代表全体之常设政府之社会（I1）：图皮南巴各村各自作战结盟；卡瓦哈尔所记亚马孙诸首领仅见于一次航行，塔帕若仅见于1620—1660年代之记述而无统治者名单；迪亚吉塔“并非统一”之民族，以结盟河谷进行卡尔查基战争；舒阿尔无家族群以上之首领；其首领以整体身份与西班牙、智利或阿根廷交涉之边疆民族（马普切、潘帕斯诸联盟、瓦尤、奇里瓜诺与查科诸民族）依R2筛查（S345）'),
 ("Kingdoms known only from legend or late invention (the Kingdom of Quito of the Shyris in Juan de Velasco's history of 1789; "
  'Paititi and El Dorado (Manoa); the legendary rulers of the Muisca before the zipa Saguamanchica)',
  '仅见于传说或后世杜撰之王国（胡安·德·贝拉斯科1789年史书中希里斯之基多王国；帕伊蒂蒂与黄金国（马诺阿）；萨瓜曼奇卡以前穆伊斯卡之传说统治者）',
  900,
  1600,
  'i4',
  '',
  'CC',
  "No record names two successive rulers in their own time (I4): Velasco's Shyri dynasty rests on a lost chronicle that modern "
  'scholarship treats as invented, Paititi and Manoa are conquistador legends, and the Muisca rulers before Saguamanchica '
  '(Goranchacha, Meicuchuca) are myth; the Muisca zipazgo of Bacatá and zacazgo of Hunza are added in B1 from their first '
  'attested rulers, with the legend as traditional (nominal) start (S345)',
  '无当时记载载有两位相继统治者（I4）：贝拉斯科之希里王朝依据一部已佚编年史，现代学界视为杜撰；帕伊蒂蒂与马诺阿为征服者传说；萨瓜曼奇卡以前之穆伊斯卡统治者（戈兰查查、梅伊库丘卡）属神话；穆伊斯卡之巴卡塔齐帕国与洪萨萨克国于B1自首位可考统治者起增补，传说记为传统（名义）起始（S345）'),
 ('European colonies, posts and missions before independence (the Spanish viceroyalties of Peru 1542, New Granada 1717 and the '
  'Río de la Plata 1776, the audiencias of Charcas and Quito, the captaincies-general of Chile and Venezuela, the governorates '
  'of Paraguay, the Río de la Plata and Chiloé; the Jesuit missions among the Guaraní and the Moxos and Chiquitos missions; '
  'Portuguese Brazil: the captaincies, the State of Brazil, the State of Maranhão, the Viceroyalty of Brazil and the Kingdom of '
  'Brazil in the United Kingdom of 1815–1822, Colonia del Sacramento and the Cisplatine Province 1817–1828; Dutch Brazil '
  '1630–1654; France Antarctique 1555–1567 and Equinoctial France 1612–1615; the Dutch colonies of Essequibo, Berbice, Demerara '
  'and Suriname, English Willoughbyland 1650–1667, Cayenne and French Guiana, the Portuguese occupation of French Guiana '
  '1809–1817)',
  '独立以前之欧洲殖民地、据点与传教区（西班牙之秘鲁总督辖区（1542年）、新格拉纳达总督辖区（1717年）与拉普拉塔总督辖区（1776年），查尔卡斯与基多检审法院辖区，智利与委内瑞拉都督辖区，巴拉圭、拉普拉塔与奇洛埃总督辖地；瓜拉尼耶稣会传教区与莫霍斯、奇基托斯传教区；葡属巴西：诸受赠封地、巴西国、马拉尼昂国、巴西总督辖区与1815—1822年联合王国中之巴西王国、萨克拉门托殖民地与1817—1828年西斯普拉丁省；1630—1654年荷属巴西；1555—1567年南极法兰西与1612—1615年赤道法兰西；荷兰之埃塞奎博、伯比斯、德梅拉拉与苏里南殖民地，1650—1667年英属威洛比兰，卡宴与法属圭亚那，1809—1817年葡萄牙占领法属圭亚那）',
  1500,
  1830,
  'i1',
  '',
  '',
  'Territories governed by officers of a European crown, company or religious order under the crown (I1): the Jesuit provinces '
  'ruled the missions under the governors and the king, who expelled them in 1767–1768; the Kingdom of Brazil of 1815–1822 was a '
  'constituent kingdom of the United Kingdom, whose king sat in Rio de Janeiro (part of the Kingdom of Portugal, P00528); the '
  'native states and maroon polities beside them are screened separately; recorded as administrations in their batches (W10) '
  '(S345)',
  '由欧洲王室、公司或王室治下修会之官员治理之领土（I1）：耶稣会会省在总督与国王之下管理传教区，国王于1767—1768年驱逐之；1815—1822年之巴西王国为联合王国之组成王国，国王驻里约热内卢（属葡萄牙王国，P00528）；其旁之本土国家与逃奴政权另行筛查；于相应批次记为行政区（W10）（S345）'),
 ('Colonies and territories after independence (British Guiana 1831–1966; the colony of Suriname to 1954 and its autonomy within '
  'the Kingdom of the Netherlands 1954–1975; French Guiana and the Territory of Inini; the Falkland Islands and their '
  'dependencies, with the Buenos Aires settlement under Vernet 1829–1833; the Argentine Governorate of Patagonia and national '
  'territories, with the Welsh settlement of Chubut; the Brazilian federal territories of Acre, Iguaçu and Ponta Porã)',
  '独立以后之殖民地与领地（1831—1966年英属圭亚那；1954年以前之苏里南殖民地及1954—1975年其在荷兰王国内之自治；法属圭亚那与伊尼尼领地；福克兰群岛及其属地，含1829—1833年韦尔内治下之布宜诺斯艾利斯定居点；阿根廷巴塔哥尼亚总督辖地与国家领地，含丘布特之威尔士定居点；巴西之阿克里、伊瓜苏与蓬塔波朗联邦领地）',
  1831,
  2026,
  'i1',
  '',
  '',
  "Colonies, autonomous countries without foreign relations and territories of a state (I1, I2 T1): Suriname's Statute of 1954 "
  'left defence and foreign affairs to the Kingdom; Guyana (1966) and Suriname (1975) are in the data from independence; '
  'recorded as administrations in their batches (W10) (S345)',
  '殖民地、无对外关系之自治国与国家领地（I1、I2 T1）：1954年苏里南章程将国防与外交保留于王国；圭亚那（1966年）与苏里南（1975年）自独立起入库；于相应批次记为行政区（W10）（S345）'),
 ('Units within the independent states (the provinces of the Empire of Brazil and the states of the Brazilian republic; the '
  'sovereign states of the United States of New Granada and of Colombia, 1858–1886; the states of the United States of '
  'Venezuela; the departments of Peru, Bolivia and Ecuador)',
  '独立国家内之单位（巴西帝国诸省与巴西共和国诸州；1858—1886年新格拉纳达合众国与哥伦比亚合众国之主权州；委内瑞拉合众国诸州；秘鲁、玻利维亚与厄瓜多尔诸省）',
  1822,
  2026,
  'i1',
  'P01045',
  '',
  'Members of federal states whose constitutions kept foreign relations, war and the army with the federation (I1; R1 of S58: '
  'the Colombian and Venezuelan federations are one polity each); provinces that proclaimed a state of their own are screened '
  'singly (the Riograndense Republic, the Cabanagem, the State of the Isthmus) (S345)',
  '联邦国家之成员，其宪法将对外关系、战争与军队保留于联邦（I1；S58之R1：哥伦比亚与委内瑞拉联邦各为一政权）；宣布自身国家之省份逐一筛查（南里奥格兰德共和国、卡巴纳任、地峡国）（S345）'),
 ('Member republics of the Peru–Bolivian Confederation (the North Peruvian and South Peruvian Republics, 1836–1839)',
  '秘鲁—玻利维亚邦联之成员共和国（北秘鲁与南秘鲁共和国，1836—1839年）',
  1836,
  1839,
  'i5_v3',
  'P00981',
  '',
  'Stage 2 candidates (S58, check I5): created by the assemblies of Sicuani and Huaura (1836) as members of the confederation, '
  'each with its own president and congress, while foreign relations and war belonged to Santa Cruz as Supreme Protector (I5 '
  "V3); they are the confederation's members as Bolivia was (S58 D10: Bolivia's dependency gap). Orbegoso's secession of North "
  "Peru (July 1838) and La Fuente's Peruvian Republic at Arequipa (1837) are recorded with the short-lived governments (S345)",
  '第二阶段候选（S58，检验I5）：1836年由锡夸尼与瓦乌拉议会建立为邦联成员，各有总统与议会，而对外关系与战争属最高护国公圣克鲁斯（I5 V3）；与玻利维亚同为邦联成员（S58 '
  'D10：玻利维亚之依附中断）。1838年7月奥尔贝戈索之北秘鲁分离与1837年拉富恩特在阿雷基帕之秘鲁共和国与短暂政府一并记录（S345）'),
 ('Juntas and governments in the name of Ferdinand VII before the declarations of independence (Chuquisaca and La Paz 1809; the '
  'first Quito junta of 1809; the Supreme Junta of Caracas 1810–1811; the Supreme Junta of Bogotá 1810; the juntas, triumvirates '
  "and directors of Buenos Aires 1810–1816; the Patria Vieja of Chile 1810–1814; Paraguay's junta 1811–1813)",
  '独立宣言以前以费尔南多七世名义之洪他与政府（1809年丘基萨卡与拉巴斯；1809年第一次基多洪他；1810—1811年加拉加斯最高洪他；1810年波哥大最高洪他；1810—1816年布宜诺斯艾利斯之洪他、三头执政与最高督政官；1810—1814年智利“旧祖国”；1811—1813年巴拉圭洪他）',
  1809,
  1816,
  'i1',
  '',
  '',
  "Governments that ruled in the captive king's name and claimed to be part of the Spanish monarchy (I1; S322 R5 a: a government "
  'that claims only to be a unit of a state is not a polity): the declaration of independence starts the polity (S51, S58 D6), '
  'and these years are the nominal starts of the United Provinces of New Granada, Venezuela, the United Provinces of the Río de '
  'la Plata, Chile and Paraguay; Cundinamarca\'s years as a "kingdom" under Ferdinand (1811–1813) are its nominal start (B3) '
  '(S345)',
  '以被囚国王名义统治并自称属西班牙君主国之政府（I1；S322之R5 a：仅自称某国单位之政府非政权）：独立宣言为政权起点（S51、S58 '
  'D6），此等年份为新格拉纳达联合省、委内瑞拉、拉普拉塔联合省、智利与巴拉圭之名义起始；昆迪纳马卡在费尔南多名下为“王国”之年（1811—1813年）为其名义起始（B3）（S345）'),
 ('Short-lived risings, secessions and proclaimed governments without a year\'s hold (Túpac Amaru II as "Inca King of Peru", '
  "1780–1781, and Túpac Katari's siege of La Paz, 1781; the comunero governments of Paraguay 1721–1735 and New Granada 1781, "
  "which claimed the king's authority; the Cusco rebellion of 1814–1815; the Pernambucan Republic, March–May 1817; the Free "
  'Province of Cuenca, November–December 1820; the Confederation of the Equator, July–November 1824; the Republic of Upper Peru, '
  "1828; the Guanais Federation, 1832; the Sabinada's Bahian Republic, November 1837 – March 1838; the Juliana Republic, "
  "July–November 1839; La Fuente's Peruvian Republic at Arequipa, 1837, and Orbegoso's North Peru, July–August 1838; the Kingdom "
  'of Araucanía and Patagonia of Orélie-Antoine de Tounens, 1860–1862; the Republic of Counani, 1886–1887 and 1904; the Federal '
  'State of Loreto, May–July 1896; the Independent State of Acre, 1899–1900 and 1903; the Rupununi uprising, 1969)',
  '未据有领土满一年之短暂起事、分离与宣布政府（1780—1781年自称“秘鲁印加国王”之图帕克·阿马鲁二世与1781年图帕克·卡塔里围攻拉巴斯；1721—1735年巴拉圭与1781年新格拉纳达以国王权威自居之公社派政府；1814—1815年库斯科起义；1817年3—5月伯南布哥共和国；1820年11—12月昆卡自由省；1824年7—11月赤道邦联；1828年上秘鲁共和国；1832年瓜纳伊斯联邦；1837年11月—1838年3月萨比纳达之巴伊亚共和国；1839年7—11月朱利安娜共和国；1837年拉富恩特在阿雷基帕之秘鲁共和国与1838年7—8月奥尔贝戈索之北秘鲁；1860—1862年奥雷利—安托万·德·图南之阿劳卡尼亚与巴塔哥尼亚王国；1886—1887年与1904年库纳尼共和国；1896年5—7月洛雷托联邦州；1899—1900年与1903年阿克里独立国；1969年鲁普努尼起事）',
  1721,
  1969,
  'i3',
  '',
  '',
  'None held a defined territory as a state of its own for about a year (I3; the Mali Federation precedent, S308): Túpac Amaru '
  'held the Tinta country for five months and Túpac Katari besieged La Paz for six; the comuneros governed Asunción and marched '
  "on Bogotá in the king's name (S322 R5 a); the Brazilian republics of 1817, 1824, 1837 and 1839 were retaken within months; "
  'Orélie-Antoine was arrested within fourteen months without governing territory; Counani and the Acre states of Gálvez and '
  'Plácido de Castro held their seats for months; the Riograndense Republic (B2), the Cabanagem (B2), the State of Quito (B4), '
  'Iquicha (B4) and the Jungle Nation (B4) are tested (S345)',
  '均未以自身国家身份据有确定领土约一年（I3；马里联邦先例，S308）：图帕克·阿马鲁据廷塔地区五个月，图帕克·卡塔里围攻拉巴斯六个月；公社派以国王名义治理亚松森并进军波哥大（S322之R5 '
  'a）；1817、1824、1837与1839年之巴西诸共和国数月内被收复；奥雷利—安托万于十四个月内被捕且未治理领土；库纳尼及加尔韦斯与普拉西多·德·卡斯特罗之阿克里国仅据其驻地数月；南里奥格兰德共和国（B2）、卡巴纳任（B2）、基多国（B4）、伊基查（B4）与丛林国（B4）另行检验（S345）'),
 ('Insurgent movements and administrations without a proclaimed state (the republiquetas of Upper Peru, 1810–1825; the Balaiada, '
  '1838–1841; Canudos, 1893–1897, and the Contestado, 1912–1916; the "independent republics" of Marquetalia and the zones of the '
  "FARC and the ELN, with the Caguán demilitarised zone 1999–2002; the Shining Path's zones, 1980–1992; the Jungle Commando in "
  "eastern Suriname, 1986–1992; the Paraguayan People's Army; the Venezuelan interim government of 2019–2023, which held no "
  'territory)',
  '未宣布国家之叛乱运动与行政（1810—1825年上秘鲁之小共和国；1838—1841年巴拉亚达起义；1893—1897年卡努杜斯与1912—1916年孔特斯塔多；马克塔利亚“独立共和国”及哥伦比亚革命武装力量与民族解放军之控制区，含1999—2002年卡古安非军事区；1980—1992年光辉道路之控制区；1986—1992年苏里南东部之丛林突击队；巴拉圭人民军；2019—2023年未据有领土之委内瑞拉临时政府）',
  1810,
  2023,
  'i3',
  '',
  '',
  'Movements that ran territory or communities without proclaiming a state of their own (I3; S151 R6 a), or governments that '
  "held no territory (S32): the republiquetas were guerrilla zones of the United Provinces' war, Canudos and the Contestado "
  'millenarian communities, the Caguán zone a ceded area of the Colombian state during talks, and the FARC fought for the '
  'government of Colombia (S345)',
  '据有领土或社群而未宣布自身国家之运动（I3；S151之R6 '
  'a），或未据有领土之政府（S32）：小共和国为联合省战争之游击区，卡努杜斯与孔特斯塔多为千禧年社群，卡古安区为哥伦比亚国家在和谈期间让出之区域，哥伦比亚革命武装力量所争者为哥伦比亚政府（S345）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=SA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
