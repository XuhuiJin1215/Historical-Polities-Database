"""S322 — S3-G15-S, the East Africa screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R5.

The screen is notes/review/S3-G15-screening.csv (79 candidates, one outcome each, written by notes/scripts/s322_screening.py) and
the report notes/sessions/2026-11-30-S322-G15-screening.md. The Rules (R1–R5) change no data now: their standards text is written
by notes/scripts/s322_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 11 screened-out candidates in data/exclusions.csv (prehistoric cultures; ethnic groups, clans and stateless
societies; kingdoms known only from tradition or a single foreign notice; the provinces and offices of Ethiopia, Imerina and
Buganda; the Portuguese, Ottoman and Egyptian possessions before c. 1885; the colonial territories; autonomous units within a
state; insurgent administrations without a proclaimed state; the recognised states that lasted days or months; micronations and
claims without territory; the French posts in Madagascar). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under
each option of R1–R5.

Run from the repo root:  python changes/S322_G15_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S322')
EA = 'reg.east_africa'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Prehistoric cultures and archaeological complexes of East Africa as such (the Pastoral Neolithic and the Kansyore, the Urewe '
  'Iron Age, the Ona and Gash groups of the Eritrean highlands, Engaruka, the Ntusi and Bigo earthworks, the Gedi and Shanga '
  'sites as sites)',
  '东非史前文化与考古复合体本身（畜牧新石器与坎西奥雷、乌雷韦铁器时代、厄立特里亚高原之奥纳与加什群、恩加鲁卡、恩图西与比戈土垒、作为遗址之格迪与尚加）',
  -3000,
  1600,
  'non_polity',
  '',
  'CC',
  'Cultures, sites and periods are not polities (§2a; T-C1: no single centre with a settlement hierarchy, monuments and central '
  'administration shown); the towns of the Swahili coast that grew from them are screened under R1, and the Great Lakes kingdoms '
  'that claim the Bigo earthworks for the Bachwezi under R2 (S322)',
  '文化、遗址与时期非政治实体（§2a；T-C1：未见具聚落层级、纪念性建筑与中央管理之单一中心）；由此发展之斯瓦希里海岸城镇依R1筛查，自称比戈土垒属巴奇韦齐之大湖诸王国依R2筛查（S322）'),
 ('Ethnic groups, clans and stateless societies as such (the Maasai and the Nandi under their orkoiyot, the Kikuyu, Kamba and '
  'Mijikenda, the Nuer, Dinka and Anuak, the Oromo gadaa groups before the Gibe and Leqa states, the Afar and Somali clans as '
  'such, the Nyamwezi and Sukuma as peoples, the Luo, Ateker and Lugbara peoples of northern and eastern Uganda)',
  '民族、氏族与无国家社会本身（马赛人及其奥尔科伊约特治下之南迪人、基库尤、卡姆巴与米吉肯达、努尔、丁卡与阿努阿克、吉贝与莱卡诸国以前之奥罗莫加达集团、作为氏族之阿法尔与索马里氏族、作为民族之尼亚姆韦齐与苏库马、乌干达北部与东部之卢奥、阿泰凯尔与卢格巴拉诸族）',
  1000,
  1900,
  'non_polity',
  '',
  'CC',
  'Societies without a common ruler or standing government acting for all their units (I1); the states that rose among them (the '
  'Gibe and Leqa kingdoms, the Somali and Afar sultanates, the Nyamwezi and Sukuma chiefdoms under R2) are screened one by one '
  '(S322)',
  '无共同统治者或代表全体之常设政府之社会（I1）；其间兴起之国家（吉贝与莱卡诸王国、索马里与阿法尔诸苏丹国、依R2之尼亚姆韦齐与苏库马酋邦）逐一筛查（S322）'),
 ('Kingdoms known only from tradition or from a single foreign notice (Punt of the Egyptian records; the Chwezi "empire of '
  'Kitara"; Gudit\'s realm and the Beta Israel "Kingdom of Simien"; the Isaaq kingdom of Somali tradition; Libertalia)',
  '仅见于传说或单一外国记载之王国（埃及记载之蓬特；巴奇韦齐之“基塔拉帝国”；古迪特之国与贝塔以色列“瑟门王国”；索马里传说之伊萨克王国；利伯塔利亚）',
  -2500,
  1720,
  'i4',
  '',
  'CC',
  'No record names two successive rulers in their own time (I4): Punt is known from Egyptian expeditions that name one chief '
  '(Parahu, under Hatshepsut) and has no located centre; Kitara and the Bachwezi are the origin traditions of Bunyoro, Toro and '
  'Nkore; Gudit is a single queen named in one Arabic notice (Simien was removed in Stage 2, S35); the Isaaq kingdom is a '
  "genealogical tradition before the Isaaq Sultanate (P00885); Libertalia is known only from Johnson's *General History* (1724) "
  '(S322)',
  '无当时记载载有两位相继统治者（I4）：蓬特见于埃及远征记载，仅载一位首领（哈特谢普苏特时之帕拉胡），中心无定位；基塔拉与巴奇韦齐为布尼奥罗、托罗与恩科莱之起源传说；古迪特为一则阿拉伯记载所提之单一女王（瑟门已于第二阶段S35删除）；伊萨克王国为伊萨克苏丹国（P00885）以前之谱系传说；利伯塔利亚仅见于约翰逊《海盗通史》（1724年）（S322）'),
 ('Provinces and offices of the Ethiopian Empire, Imerina and Buganda under appointed governors (the Ethiopian provinces of '
  'Fatagar, Sharkha, Bete Amhara, Angot and Wag outside the Zemene Mesafint and after 1855; the Merina provinces of Imerina '
  'efa-toko and enin-toko; the Ganda saza chiefs)',
  '埃塞俄比亚帝国、伊默里纳与布干达委任长官治下之省份与官职（扎曼·梅萨芬特时期以外及1855年以后之埃塞俄比亚法塔加尔、沙尔卡、贝特阿姆哈拉、安戈特与瓦格诸省；伊默里纳四区与六省；干达之县长）',
  1300,
  1974,
  'i1',
  'P00602',
  '',
  'Governorships the emperor, the Merina king or the kabaka granted and revoked (I1); the regional houses of the Zemene Mesafint '
  '(1769–1855) and the Kingdom of Shewa are screened separately (R3), as are the Muslim states that Ethiopia conquered (Hadiya, '
  'Bale, Dawaro) before they became provinces (S322)',
  '由皇帝、梅里纳国王或卡巴卡授予并收回之长官职（I1）；扎曼·梅萨芬特时期（1769—1855年）之地方家族与绍阿王国另行筛查（R3），埃塞俄比亚征服前之穆斯林诸国（哈迪亚、巴莱、达瓦罗）亦然（S322）'),
 ('Portuguese, Ottoman and Egyptian possessions on the East African coast before c. 1885 (Portuguese Sofala and Mozambique from '
  '1505 and the Zambezi captaincies; Portuguese Mombasa and Fort Jesus 1593–1698 and 1728–1729; the Ottoman Habesh eyalet at '
  'Massawa, Suakin and Zeila 1557–1865; Egyptian Massawa, the Bogos, Harar, Zeila, Berbera and Equatoria 1865–1889; the prazos '
  'da coroa as estates)',
  '约1885年以前东非海岸之葡萄牙、奥斯曼与埃及属地（1505年起葡属索法拉与莫桑比克及赞比西诸长官区；1593—1698年与1728—1729年葡属蒙巴萨与耶稣堡；1557—1865年奥斯曼哈贝什省之马萨瓦、萨瓦金与泽拉；1865—1889年埃及之马萨瓦、博戈斯、哈勒尔、泽拉、柏培拉与赤道省；作为庄园之王室租地）',
  1505,
  1889,
  'i1',
  '',
  '',
  'Forts, ports and provinces governed by captains, pashas and governors of European, Ottoman and Egyptian rulers (I1); the '
  'native states they conquered or held as tributaries (Kilwa, Mombasa, Harar, the Swahili towns) and the Afro-Portuguese '
  'warlord states of the Zambezi are screened separately; recorded as administrations in their batches (W10) (S322)',
  '由欧洲、奥斯曼与埃及统治者之长官、帕夏与总督治理之要塞、港口与省份（I1）；其所征服或纳贡之本土国家（基尔瓦、蒙巴萨、哈勒尔、斯瓦希里城镇）与赞比西河之非葡军阀国家另行筛查；于相应批次记为行政区（W10）（S322）'),
 ('Colonial territories in East Africa, c. 1862–1977 (Obock, French Somaliland and the French Territory of the Afars and the '
  'Issas; Italian Eritrea, Italian Somaliland, Italian East Africa and its governorates; British Somaliland; the IBEAC, the East '
  'Africa Protectorate and Kenya Colony; the Uganda Protectorate; the DOAG and German East Africa; Tanganyika Territory; '
  'Ruanda-Urundi; the British Central Africa Protectorate and Nyasaland; the Lado Enclave; the Mozambique, Niassa and Zambezia '
  'companies; the colony of Madagascar from 1896; the Comoros as colony and territory; Mauritius under the Dutch, French and '
  'British; the Seychelles; the British military administrations and the Trust Territory of Somaliland)',
  '约1862—1977年东非殖民地（奥博克、法属索马里与法属阿法尔和伊萨领地；意属厄立特里亚、意属索马里、意属东非及其诸省；英属索马里；英帝国东非公司、东非保护地与肯尼亚殖民地；乌干达保护地；德国东非公司与德属东非；坦噶尼喀领地；卢安达-乌隆迪；英属中非保护地与尼亚萨兰；拉多飞地；莫桑比克、尼亚萨与赞比西亚诸公司；1896年起之马达加斯加殖民地；作为殖民地与领地之科摩罗；荷、法、英治下之毛里求斯；塞舌尔；英国军事管理与索马里托管领地）',
  1862,
  1977,
  'i1',
  '',
  '',
  'Colonies, protectorates, mandates and trust territories governed by France, Italy, Britain, Germany, Belgium, Portugal and '
  'their chartered companies (I1, I2); the native states placed under their protection (Zanzibar, Imerina, Witu, the Somali and '
  'Afar sultanates, Rwanda and Burundi, the Comorian sultanates) are not recorded here: their ends follow R4 in their batches; '
  'recorded as administrations in their batches (W10) (S322)',
  '由法、意、英、德、比、葡及其特许公司治理之殖民地、保护地、委任统治地与托管领地（I1、I2）；置于其保护下之本土国家（桑给巴尔、伊默里纳、维图、索马里与阿法尔诸苏丹国、卢旺达与布隆迪、科摩罗诸苏丹国）不在此记录：其终止依R4于相应批次确定；于相应批次记为行政区（W10）（S322）'),
 ('Autonomous units within a state (Eritrea in the federation with Ethiopia 1952–1962; the Southern Sudan Autonomous Region '
  '1972–1983 and 2005–2011; the federal Kingdom of Buganda 1962–1966; Zanzibar within Tanzania from 1964; the Revolutionary '
  'Government of Zanzibar)',
  '国家内之自治单位（1952—1962年与埃塞俄比亚联邦之厄立特里亚；1972—1983年与2005—2011年南苏丹自治区；1962—1966年联邦制布干达王国；1964年起坦桑尼亚内之桑给巴尔；桑给巴尔革命政府）',
  1952,
  2026,
  'i1',
  '',
  '',
  'Governments of a unit whose foreign relations and armed forces belonged to the state (I1); South Sudan (2011) and Eritrea '
  '(1991) are in the data; the regional administrations of Somalia during the collapse are screened under R5 (S322)',
  '其外交与军队属于所在国家之单位政府（I1）；南苏丹（2011年）与厄立特里亚（1991年）已在数据中；索马里崩溃期间之地方行政依R5筛查（S322）'),
 ('Insurgent administrations without a proclaimed state (Mau Mau 1952–1960; the Shifta of the Northern Frontier District '
  '1963–1967; the ELF and EPLF zones 1961–1991; the TPLF zones 1975–1991 and the Tigray administration 2020–2022; the WSLF, ONLF '
  'and OLF; FRELIMO\'s liberated zones 1964–1974; RENAMO 1977–1992; the NRA in Luwero 1981–1986 and the LRA; the SPLM/A\'s "New '
  'Sudan" 1983–2005; the Islamic Courts Union in Mogadishu, June–December 2006; al-Shabaab from 2006; the Islamic State in Cabo '
  'Delgado from 2017)',
  '未宣布国家之叛乱行政（1952—1960年茅茅；1963—1967年北方边境区之希夫塔；1961—1991年厄立特里亚解放阵线与人民解放阵线控制区；1975—1991年提格雷人民解放阵线控制区与2020—2022年提格雷行政；西索马里解放阵线、欧加登民族解放阵线与奥罗莫解放阵线；1964—1974年莫解阵解放区；1977—1992年莫抵运；1981—1986年卢韦罗之全国抵抗军与圣主抵抗军；1983—2005年苏人解之“新苏丹”；2006年6—12月摩加迪沙之伊斯兰法院联盟；2006年起青年党；2017年起德尔加杜角之伊斯兰国）',
  1952,
  2026,
  'i3',
  '',
  '',
  'Armed movements that held or taxed districts without proclaiming a state (I3; the S151 R6 a note; the v1.57 note: guerrilla '
  'zones and dual power); the Islamic Courts held Mogadishu for about six months; the proclaimed governments of southern Sudan '
  '(1967–1972), Rwenzururu, Anjouan and the regional administrations of Somalia (R5) are tested separately (S322)',
  '据有或征税于若干地区而未宣布国家之武装运动（I3；S151 R6 a注；v1.57注：游击区与双重政权）；伊斯兰法院联盟据摩加迪沙约六个月；南苏丹之宣布政府（1967—1972年）、鲁文祖鲁鲁、昂儒昂与索马里地方行政（R5）另行检验（S322）'),
 ("Recognised states that lasted only days or months (the State of Somaliland, 26 June–1 July 1960; the People's Republic of "
  'Zanzibar, 12 January–26 April 1964)',
  '仅存数日或数月之受承认国家（1960年6月26日—7月1日索马里兰国；1964年1月12日—4月26日桑给巴尔人民共和国）',
  1960,
  1964,
  'i3',
  '',
  '',
  'Each was recognised, but neither held its territory as a state for about a year (I3; the Mali Federation precedent, S308): '
  'Somaliland joined the Trust Territory in the Somali Republic (P01162) after five days, and the revolutionary republic joined '
  'Tanganyika in the United Republic (P01202) after three months; the independent sultanate of December 1963 is tested with '
  'Zanzibar (B5) (S322)',
  '二者均获承认，然均未以国家身份据有其领土约一年（I3；马里联邦先例，S308）：索马里兰五日后与托管领地合组索马里共和国（P01162），革命共和国三个月后与坦噶尼喀合组联合共和国（P01202）；1963年12月之独立苏丹国随桑给巴尔检验（B5）（S322）'),
 ("Micronations and claims without government or territory (the Sultanate of M'Simbati, 1959; the Western Galla Confederation, "
  '1936)',
  '无政府或领土之微型国家与主张（1959年姆辛巴蒂苏丹国；1936年西加拉联盟）',
  1936,
  1959,
  'i3',
  '',
  '',
  'A private estate proclaimed a sultanate by its English owner, and an Oromo petition for a British mandate that no government '
  'acted on: neither held a territory as a state (I3) (S322)',
  '一为英国业主宣布为苏丹国之私人庄园，一为无任何政府回应之奥罗莫请求英国委任统治之请愿：均未以国家身份据有领土（I3）（S322）'),
 ('French posts in Madagascar before 1885 (Fort-Dauphin 1643–1674, Île Sainte-Marie from 1750, Nosy Be from 1841; the pirate '
  'settlements of Sainte-Marie)',
  '1885年以前法国在马达加斯加之据点（1643—1674年多芬堡、1750年起圣玛丽岛、1841年起诺西贝；圣玛丽岛海盗聚落）',
  1643,
  1885,
  'i1',
  'P00792',
  '',
  'Posts governed by French commandants (I1) and pirate camps without a common government (non-polity settlements); the Malagasy '
  'kingdoms around them are screened separately; recorded as administrations in B8 (W10) (S322)',
  '由法国指挥官治理之据点（I1）与无共同政府之海盗营地；其周边马达加斯加诸王国另行筛查；于B8记为行政区（W10）（S322）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=EA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
