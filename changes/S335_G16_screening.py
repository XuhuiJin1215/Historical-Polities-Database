"""S335 — S3-G16-S, the South Africa screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R4.

The screen is notes/review/S3-G16-screening.csv (52 candidates, one outcome each, written by notes/scripts/s335_screening.py) and
the report notes/sessions/2026-11-30-S335-G16-screening.md. The Rules (R1–R4) change no data now: their standards text is written
by notes/scripts/s335_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 9 screened-out candidates in data/exclusions.csv (prehistoric cultures and sites; ethnic groups, clans and
stateless societies; kingdoms known only from tradition; the provinces and offices of the Zulu, Ndebele, Lozi and Rozvi states;
the European posts and colonies before c. 1885; the colonies, protectorates and mandates after c. 1885; autonomous units within a
state; short-lived revolts and proclaimed governments without a year's hold; insurgent administrations without a proclaimed
state). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each option of R1–R4.

Run from the repo root:  python changes/S335_G16_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S335')
SA = 'reg.south_africa'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [("Prehistoric cultures and archaeological sites of southern Africa as such (the Gokomere–Ziwa and Leopard's Kopje cultures, K2 "
  '(Bambandyanalo) before Mapungubwe Hill, Toutswe, Thulamela, Manekweni, Khami and Danangombe as sites)',
  '南部非洲史前文化与考古遗址本身（戈科梅雷—齐瓦与豹子丘文化、马蓬古布韦山以前之K2（班班迪亚纳洛）、图茨韦、图拉梅拉、马内奎尼、作为遗址之卡米与达南贡贝）',
  300,
  1700,
  'non_polity',
  '',
  'CC',
  'Cultures, sites and periods are not polities (§2a; T-C1): Mapungubwe and Great Zimbabwe are in the data as tier C states and '
  "Butua as the state of Khami, so the sites are their centres and K2 is noted as Mapungubwe's earlier phase; Toutswe and "
  'Manekweni show no three-level hierarchy with monuments and central administration of their own (S335)',
  '文化、遗址与时期非政治实体（§2a；T-C1）：马蓬古布韦与大津巴布韦已作为C级国家入库，布图阿为卡米之国，故诸遗址为其中心，K2作为马蓬古布韦之早期阶段注明；图茨韦与马内奎尼未见自身之三级聚落层级、纪念性建筑与中央管理（S335）'),
 ('Ethnic groups, clans and stateless societies as such (the San; the Khoikhoi groups of the Cape before the Oorlam and Griqua '
  'captaincies (the Cochoqua, Chainouqua, Gonaqua, Inqua); the Tonga, Ila and Lenje of Zambia; the Chokwe as a people; the '
  "Herero clans before Maharero's paramountcy; the Damara; the Mfengu as refugees)",
  '民族、氏族与无国家社会本身（桑人；奥尔拉姆与格里夸首领国以前开普之科伊科伊诸群（科乔夸、柴努夸、戈纳夸、因夸）；赞比亚之通加、伊拉与伦杰；作为民族之乔克韦；马哈雷罗最高酋长权以前之赫雷罗诸氏族；达马拉人；作为难民之姆芬古人）',
  1500,
  1900,
  'non_polity',
  '',
  'CC',
  'Societies without a common ruler or standing government acting for all their units (I1): the Khoikhoi chiefs of the Cape led '
  'herding clans that the VOC treated with one by one, the Tonga and Ila had no chiefs above the neighbourhood, and the Chokwe '
  'raided as independent bands; the states that rose among them (the Oorlam and Nama captaincies, the Herero paramountcy, the '
  'Griqua captaincies) are screened one by one (S335)',
  '无共同统治者或代表全体之常设政府之社会（I1）：开普之科伊科伊首领率领牧群氏族，荷兰东印度公司逐一与之交涉；通加与伊拉无邻里以上之酋长；乔克韦以独立团伙劫掠；其间兴起之国家（奥尔拉姆与纳马首领国、赫雷罗最高酋长权、格里夸首领国）逐一筛查（S335）'),
 ('Kingdoms known only from tradition (the Mbire "kingdom" of Shona tradition before the Mutapa; the Kulembe kingdom of Libolo '
  'tradition; the founding kingdoms of the Mpondo, Thembu and Xhosa king-lists before their first dated kings)',
  '仅见于传说之王国（穆塔帕以前绍纳传说中之姆比雷“王国”；利博洛传说中之库伦贝王国；姆蓬多、滕布与科萨王表首位可考国王以前之开国王国）',
  1000,
  1700,
  'i4',
  '',
  'CC',
  "No record names two successive rulers in their own time (I4): Mbire is the Mutapa dynasty's origin tradition, Kulembe a "
  'tradition behind Libolo, and the early Mpondo, Thembu and Xhosa kings (Mpondo\'s founding in "1028") are genealogies before '
  "the first rulers whom Portuguese shipwreck survivors, the VOC or missionaries recorded; those houses' later kingdoms are "
  'screened under R1 (S335)',
  '无当时记载载有两位相继统治者（I4）：姆比雷为穆塔帕王朝之起源传说，库伦贝为利博洛背后之传说，早期姆蓬多、滕布与科萨诸王（姆蓬多“1028年”立国）为葡萄牙海难幸存者、荷兰东印度公司或传教士所记首批统治者以前之谱系；此诸家族之后期王国依R1筛查（S335）'),
 ('Provinces and offices of the Zulu, Ndebele, Lozi and Rozvi states under appointed chiefs (the chiefdoms incorporated into the '
  'Zulu kingdom after 1820 under izinduna; the Ndebele regimental towns; the Lozi southern capital at Nalolo and Sesheke; the '
  'Rozvi provinces)',
  '祖鲁、恩德贝莱、洛兹与罗兹维诸国委任酋长治下之省份与官职（1820年后并入祖鲁王国、由伊津杜纳治理之酋邦；恩德贝莱团营城镇；洛兹南都纳洛洛与塞谢凯；罗兹维诸省）',
  1690,
  1900,
  'i1',
  'P00957',
  '',
  'Chiefships and commands the king granted and revoked (I1); chiefdoms that kept their own succession and wars while paying '
  'tribute (the Swazi, the Tsonga kingdoms, the Shona dynasties under the Ndebele) are screened under R1 (S335)',
  '由国王授予并收回之酋长职与统辖（I1）；纳贡而保有自身继承与战争之酋邦（斯威士、聪加诸王国、恩德贝莱治下之绍纳诸王朝）依R1筛查（S335）'),
 ('European posts and colonies before c. 1885 (the VOC Cape 1652–1795 and the Batavian Cape 1803–1806; the British Cape from '
  '1795; Port Natal 1824–1839; the Colony of Natal from 1843; Queen Adelaide Province and British Kaffraria 1835–1866; the '
  'Orange River Sovereignty 1848–1854; Griqualand West as a colony 1871–1880; the Transvaal under British rule 1877–1881; '
  'Portuguese Angola and Benguela from 1575)',
  '约1885年以前之欧洲据点与殖民地（1652—1795年荷兰东印度公司之开普与1803—1806年巴达维亚之开普；1795年起英属开普；1824—1839年纳塔尔港；1843年起纳塔尔殖民地；1835—1866年阿德莱德王后省与英属卡弗拉里亚；1848—1854年奥兰治河主权地；1871—1880年作为殖民地之西格里夸兰；1877—1881年英治德兰士瓦；1575年起葡属安哥拉与本格拉）',
  1575,
  1885,
  'i1',
  '',
  '',
  'Territories governed by officers of a company or a European state (I1; the Transvaal 1877–1881 is the South African '
  "Republic's gap, I2); the native states and the Boer and Griqua republics beside them are screened separately; recorded as "
  'administrations in their batches (W10) (S335)',
  '由公司或欧洲国家官员治理之领土（I1；1877—1881年之德兰士瓦为南非共和国之中断期，I2）；其旁之本土国家与布尔、格里夸共和国另行筛查；于相应批次记为行政区（W10）（S335）'),
 ('Colonies, protectorates and mandates after c. 1885 (British Bechuanaland and the Bechuanaland Protectorate; Basutoland from '
  '1868; the Swaziland protectorate; Zululand 1887–1897; the Transvaal and Orange River colonies 1902–1910; German South West '
  "Africa, the South West Africa mandate and Walvis Bay; the British South Africa Company's territories, Southern, "
  'North-Western, North-Eastern and Northern Rhodesia and Barotziland; Southern Rhodesia 1923–1965 and 1979–1980; the Federation '
  'of Rhodesia and Nyasaland 1953–1963; Portuguese Angola to 1975)',
  '约1885年以后之殖民地、保护国与委任统治地（英属贝专纳与贝专纳保护地；1868年起巴苏陀兰；斯威士兰保护地；1887—1897年祖鲁兰；1902—1910年德兰士瓦与奥兰治河殖民地；德属西南非洲、西南非洲委任统治地与鲸湾；英国南非公司领地、南罗得西亚、西北与东北罗得西亚、北罗得西亚与巴罗策兰；1923—1965年与1979—1980年南罗得西亚；1953—1963年罗得西亚和尼亚萨兰联邦；1975年以前葡属安哥拉）',
  1885,
  1990,
  'i1',
  '',
  '',
  'Colonies, protectorates, company territories and mandates (I1, I2); the self-governing colony of Southern Rhodesia did not '
  'conduct its own foreign relations (I2 T1, as the dominions before the Statute of Westminster); the native states that '
  'protection ended are screened with their batches (R4 of S322 sets their ends); recorded as administrations in their batches '
  '(W10). Carried from G14: North-Eastern Rhodesia (Kazembe after 1899) and Portuguese Lunda (B3); from G15: the Federation (B9) '
  '(S335)',
  '殖民地、保护国、公司领地与委任统治地（I1、I2）；自治殖民地南罗得西亚不自主对外关系（I2 '
  'T1，如威斯敏斯特法令生效前之自治领）；受保护而终止之本土国家随其批次筛查（其终止依S322之R4）；于相应批次记为行政区（W10）。自G14转来：东北罗得西亚（1899年后之卡宗贝）与葡属隆达（B3）；自G15转来：联邦（B9）（S335）'),
 ('Autonomous units within a state (the self-governing homelands of South Africa, 1971–1994: KwaZulu, Lebowa, Gazankulu, '
  'KaNgwane, KwaNdebele, QwaQwa; the second-tier authorities of South West Africa, 1968–1989: Ovamboland, Kavangoland, East '
  'Caprivi, Hereroland, Damaraland, Namaland, Tswanaland, Rehoboth; Barotseland under the Barotseland Agreement, 1964–1969)',
  '国家内之自治单位（1971—1994年南非之自治黑人家园：夸祖鲁、莱博瓦、加赞库卢、卡恩格瓦内、夸恩德贝莱、夸夸；1968—1989年西南非洲之第二级当局：奥万博兰、卡万戈兰、东卡普里维、赫雷罗兰、达马拉兰、纳马兰、茨瓦纳兰、雷霍博特；1964—1969年巴罗策兰协定下之巴罗策兰）',
  1964,
  1994,
  'i1',
  'P01181',
  '',
  "Self-governing units that claimed no statehood and stayed under the state's laws, army and foreign relations (I1); the four "
  'homelands that South Africa declared independent are screened under R4 (S335)',
  '未主张国家地位、仍受国家法律、军队与对外关系管辖之自治单位（I1）；南非宣布独立之四个黑人家园依R4筛查（S335）'),
 ("Short-lived revolts and proclaimed governments without a year's hold (the Republic of Swellendam, June–November 1795; the "
  "Klipdrift (Diamond Fields) Republic, 1870; the Maritz rebels' provisional government, 1914–1915; the Democratic People's "
  'Republic of Angola at Huambo, November 1975 – February 1976; the Republic of Cabinda proclaimed by FLEC, 1975; the Caprivi '
  'secession attempt, 1999; the Barotseland declaration, 2012)',
  '未据有领土满一年之短暂叛乱与宣布政府（1795年6—11月斯韦伦丹共和国；1870年克利普德里夫特（钻石矿区）共和国；1914—1915年马里茨叛军临时政府；1975年11月—1976年2月万博之安哥拉人民民主共和国；1975年卡宾达解放阵线宣布之卡宾达共和国；1999年卡普里维分离企图；2012年巴罗策兰宣言）',
  1795,
  2012,
  'i3',
  '',
  '',
  "None held a defined territory as a state for about a year (I3; the Mali Federation precedent, S308): Swellendam's burghers "
  "submitted when the British took the Cape after five months; the Klipdrift diggers' republic lasted months; the Maritz rebels "
  "were scattered within weeks; the FNLA–UNITA government lost Huambo in February 1976 (S217 R3 a needs a year's hold); FLEC's "
  'republic and the 1999 attack on Katima Mulilo held no territory, and the 2012 declaration was a claim. Graaff-Reinet '
  '(February 1795 – 1796) is tested under R2 (S335)',
  '均未以国家身份据有确定领土约一年（I3；马里联邦先例，S308）：斯韦伦丹市民五个月后于英军占领开普时降服；克利普德里夫特采矿者共和国仅存数月；马里茨叛军数周内溃散；民族解放阵线—争取安哥拉彻底独立全国联盟政府于1976年2月失万博（S217之R3 '
  'a须据有一年）；卡宾达解放阵线之共和国与1999年进攻卡蒂马穆利洛均未据有领土，2012年宣言仅为主张。格拉夫—里内特（1795年2月—1796年）依R2检验（S335）'),
 ("Insurgent administrations without a proclaimed state (UNITA's Free Land of Angola at Jamba, 1976–2002, after the Democratic "
  "People's Republic lapsed; the liberated zones of SWAPO, ZANLA and ZIPRA; FLEC's zones in Cabinda)",
  '未宣布国家之叛乱行政（安哥拉人民民主共和国消亡后，1976—2002年争取安哥拉彻底独立全国联盟在詹巴之“安哥拉自由地”；西南非洲人民组织、津巴布韦民族解放军与津巴布韦人民革命军之解放区；卡宾达解放阵线在卡宾达之控制区）',
  1966,
  2002,
  'i3',
  '',
  '',
  'Movements that ran territory without proclaiming a state of their own (I3; S151 R6 a); UNITA fought for the government of '
  'Angola and took part in the 1992 elections, so its Jamba administration is not the rival state order of S217 R3 a (S335)',
  '据有领土而未宣布自身国家之运动（I3；S151之R6 a）；争取安哥拉彻底独立全国联盟争夺安哥拉政府并参加1992年选举，故其詹巴行政非S217之R3 a所指之对立国家秩序（S335）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=SA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
