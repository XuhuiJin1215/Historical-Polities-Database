"""S297 — S3-G13-S, the West Africa screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R3.

The screen is notes/review/S3-G13-screening.csv (83 candidates, one outcome each, written by notes/scripts/s297_screening.py) and
the report notes/sessions/2026-11-24-S297-G13-screening.md. The Rules (R1–R3) change no data now: their standards text is written
by notes/scripts/s297_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 11 screened-out candidates in data/exclusions.csv (prehistoric cultures; ethnic groups, lineages and village
societies; the provinces of Mali and Songhai; the European forts and trading colonies; colonial Sierra Leone and Liberia; the
British, French, German and Portuguese colonies; the Republic of Benin of 1967; Azawad and the Islamists' rule in northern Mali;
insurgent administrations without a proclaimed state). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each
option of R1–R3.

Run from the repo root:  python changes/S297_G13_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S297')
WA = 'reg.west_africa'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'},
        'CI': {'start_precision': 'circa', 'end_precision': 'circa'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Prehistoric cultures and archaeological complexes of West Africa as such (the Tichitt tradition, the Nok and Kintampo '
  'cultures, the early town of Djenné-Djenno, Igbo-Ukwu, the Senegambian stone circles)',
  '西非史前文化与考古复合体本身（提希特传统、诺克与金坦波文化、杰内—杰诺早期城镇、伊博—乌库、塞内冈比亚石圈）',
  -2200,
  1000,
  'non_polity',
  '',
  'CC',
  'Cultures, sites and periods are not polities (§2a; T-C1: no single centre with a settlement hierarchy, monuments and central '
  'administration shown); Ghana, Gao and Takrur, known from Arabic records, are in the data (S297)',
  '文化、遗址与时期非政治实体（§2a；T-C1：未见具聚落层级、纪念性建筑与中央管理之单一中心）；见于阿拉伯文记载之加纳、加奥与塔克鲁尔已在数据中（S297）'),
 ('Ethnic groups, lineages and village-based societies as such (the Igbo village groups, the Tallensi and Lobi, the Dogon, the '
  'Bambara villages of the Beledougou, the Kru, the Fulani pastoral lineages, the Kunta and other Saharan tribes)',
  '民族、世系与村落社会本身（伊博村落群、塔伦西与洛比、多贡、贝莱杜古之班巴拉村落、克鲁、富拉尼游牧世系、昆塔及其他撒哈拉部落）',
  1000,
  1900,
  'non_polity',
  '',
  'CC',
  'Societies without a common ruler or standing government acting for all their units (I1); the states that rose among them '
  '(Ségou, Kaarta, Massina, the Fula imamates, the Moorish emirates) and the Igbo kingdoms (Nri, Aboh, Nnewi) are screened one '
  'by one; the Tuareg confederations are tested under the R2 a row of S284 (S297)',
  '无共同统治者或代表全体之常设政府之社会（I1）；其间兴起之国家（塞古、卡尔塔、马西纳、富拉伊玛目国、摩尔埃米尔国）与伊博诸王国（恩里、阿博、恩内维）逐一筛查；图阿雷格联盟依S284 R2 a检验（S297）'),
 ('Provinces and offices of Mali and Songhai under appointed governors (the farba of Walata and of Takrur under Mali; the '
  'Kurmina-fari, Dendi-fari, Balama and Bara-koi of Songhai)',
  '马里与桑海委任长官治下之省份与官职（马里之瓦拉塔与塔克鲁尔法尔巴；桑海之库尔米纳法里、登迪法里、巴拉马与巴拉科伊）',
  1285,
  1591,
  'i1',
  'P00731',
  '',
  'Governorships the mansa and the askia filled and recalled (the Kurmina-fari created by Askia Muhammad in 1494 and given to '
  'his brother and sons): offices of the empire (I1); Dendi after 1591, a kingdom of the Askiya line, is screened separately '
  '(S297)',
  '由曼萨与阿斯基亚任免之长官职位（库尔米纳法里由阿斯基亚·穆罕默德于1494年设立，授其弟与诸子）：属帝国之官职（I1）；1591年后阿斯基亚王系之登迪王国另行筛查（S297）'),
 ('European forts and trading colonies before c. 1850 (Portuguese São Jorge da Mina 1482–1637; the Dutch, Danish, Swedish, '
  "Brandenburg and English forts of the Gold Coast; Courland's St Andrew's Island 1651–1661; French Saint-Louis and Gorée; "
  'Portuguese Cacheu and Bissau; the Cape Verde Islands 1462–1975)',
  '约1850年以前之欧洲要塞与贸易殖民地（1482—1637年葡属圣若热达米纳；黄金海岸之荷兰、丹麦、瑞典、勃兰登堡与英国要塞；1651—1661年库尔兰之圣安德鲁岛；法属圣路易与戈雷；葡属卡谢乌与比绍；1462—1975年佛得角群岛）',
  1462,
  1975,
  'i1',
  '',
  '',
  'Forts and islands governed by officials of European crowns and chartered companies (the Dutch and Danish West India '
  'companies, the Royal African Company); they paid ground rent to the African states around them (I1); recorded as '
  'administrations of the European polities in their batches (W10) (S297)',
  '由欧洲王室与特许公司（荷兰与丹麦西印度公司、皇家非洲公司）官员治理之要塞与岛屿，并向周边非洲国家缴纳地租（I1）；于相应批次记为欧洲政治实体之行政区（W10）（S297）'),
 ("Colonial Sierra Leone and Liberia before independence (the Province of Freedom 1787–1789; the Sierra Leone Company's Freetown "
  "1792–1808; the Crown Colony and Protectorate 1808–1961; the American Colonization Society's Liberia 1822–1847 with "
  'Mississippi-in-Africa and Kentucky in Africa; Maryland in Liberia 1834–1854)',
  '独立前之殖民地塞拉利昂与利比里亚（1787—1789年自由省；1792—1808年塞拉利昂公司之弗里敦；1808—1961年直辖殖民地与保护地；1822—1847年美国殖民协会之利比里亚及密西西比在非洲与肯塔基在非洲；1834—1854年利比里亚之马里兰）',
  1787,
  1961,
  'i1',
  'P01000',
  '',
  'Settlements founded and governed by philanthropic societies and the British crown, their governors appointed by the society '
  'or the crown (I1); the Republic of Liberia (1847) and the Republic of Maryland (1854) are in the data (S297)',
  '由慈善协会与英国王室建立并治理之定居地，总督由协会或王室委任（I1）；利比里亚共和国（1847年）与马里兰共和国（1854年）已在数据中（S297）'),
 ('British colonies and protectorates in West Africa (the Gold Coast 1821–1957 with Ashanti and the Northern Territories; Lagos '
  "1861–1906; the Oil Rivers and Niger Coast Protectorate 1884–1900; the Royal Niger Company's territories 1886–1899; Northern "
  'and Southern Nigeria and Nigeria 1900–1960; the Gambia 1821–1965; British Togoland 1916–1956)',
  '英国在西非之殖民地与保护地（1821—1957年黄金海岸及阿散蒂与北方领地；1861—1906年拉各斯；1884—1900年油河与尼日尔海岸保护地；1886—1899年皇家尼日尔公司领地；1900—1960年北尼日利亚、南尼日利亚与尼日利亚；1821—1965年冈比亚；1916—1956年英属多哥兰）',
  1821,
  1965,
  'i1',
  'P00859',
  '',
  "Colonies, protectorates, a chartered company's territory and a mandate governed by British officials (I1); recorded as "
  'administrations of the United Kingdom (W10); when each African state ended is decided in its batch under R3 (S297)',
  '由英国官员治理之殖民地、保护地、特许公司领地与委任统治地（I1）；记为英国之行政区（W10）；各非洲国家之终止年份依R3于相应批次决定（S297）'),
 ('French colonies in West Africa (Senegal 1817–1960, French Sudan, Guinea, Ivory Coast, Dahomey, Upper Volta, Niger and '
  'Mauritania; French West Africa 1895–1958; French Togoland 1916–1960)',
  '法国在西非之殖民地（1817—1960年塞内加尔、法属苏丹、几内亚、科特迪瓦、达荷美、上沃尔特、尼日尔与毛里塔尼亚；1895—1958年法属西非；1916—1960年法属多哥）',
  1817,
  1960,
  'i1',
  'P01033',
  '',
  'Colonies, a federation of colonies and a mandate governed by French officials (I1); recorded as administrations of the French '
  'polities of the period (W10); the autonomous republics of the French Community (1958–1960) fail I2 T1 (S297)',
  '由法国官员治理之殖民地、殖民地联邦与委任统治地（I1）；记为同期法国诸政治实体之行政区（W10）；法兰西共同体内之自治共和国（1958—1960年）不合I2 T1（S297）'),
 ('German Togoland (1884–1914) and Portuguese Guinea (1879–1974)',
  '德属多哥兰（1884—1914年）与葡属几内亚（1879—1974年）',
  1879,
  1974,
  'i1',
  '',
  '',
  "A German protectorate and a Portuguese colony and overseas province governed by their officials (I1); the PAIGC's state "
  'counts from 1973 (P01243) (S297)',
  '由德国与葡萄牙官员治理之保护地与殖民地、海外省（I1）；几佛独立党之国家自1973年起计（P01243）（S297）'),
 ('Republic of Benin (19–20 September 1967)',
  '贝宁共和国（1967年9月19—20日）',
  1967,
  1967,
  'i3',
  'P01195',
  '',
  'Proclaimed in Benin City by the Biafran occupation forces with Albert Okonkwo as head; federal troops retook the city the '
  "next day: no territory held for about a year (I3), and a creation of Biafra's army (T3) (S297)",
  '比夫拉占领军于贝宁城宣布成立，以阿尔伯特·奥孔科沃为首；次日联邦军收复该城：未据领土约一年（I3），且为比夫拉军队之产物（T3）（S297）'),
 ("State of Azawad (2012–2013) and the Islamists' rule in northern Mali (2012–2013)",
  '阿扎瓦德国（2012—2013年）与伊斯兰武装对马里北部之统治（2012—2013年）',
  2012,
  2013,
  'i3',
  'P01175',
  '',
  'The MNLA declared independence on 6 April 2012, but Ansar Dine, MUJAO and AQIM, which did not obey it, held Timbuktu and '
  'drove it from Gao in June 2012 (I1 and the S147 R4 a note); the Islamist groups proclaimed no state of their own (S151 R6 a) '
  'and were driven out by the French and Malian offensive of January 2013 (I3) (S297)',
  '阿扎瓦德民族解放运动于2012年4月6日宣布独立，然不受其节制之伊斯兰卫士、西非统一圣战运动与伊斯兰马格里布基地组织据有廷巴克图，并于2012年6月将其逐出加奥（I1与S147 R4 a注）；伊斯兰武装未宣布自身国家（S151 R6 '
  'a），2013年1月为法马攻势逐出（I3）（S297）'),
 ('Insurgent administrations without a proclaimed state (the MFDC in Casamance from 1982, the RUF in Sierra Leone 1991–2002, '
  'JNIM in Mali and Burkina Faso from 2017)',
  '未宣布国家之叛乱行政（1982年起卡萨芒斯之卡萨芒斯民主力量运动、1991—2002年塞拉利昂之革命联合阵线、2017年起马里与布基纳法索之伊斯兰与穆斯林支持组织）',
  1982,
  2026,
  'i3',
  '',
  '',
  'Armed movements that held or taxed districts without proclaiming a state (I3; the S151 R6 a note); the Boko Haram '
  'proclamation of 2014 and ISWAP are tested separately (S297)',
  '据有或征税于若干地区而未宣布国家之武装运动（I3；S151 R6 a注）；博科圣地2014年之宣布与伊斯兰国西非省另行检验（S297）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=WA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
