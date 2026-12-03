"""S314 — S3-G14-S, the Central Africa screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R4.

The screen is notes/review/S3-G14-screening.csv (52 candidates, one outcome each, written by notes/scripts/s314_screening.py) and
the report notes/sessions/2026-11-29-S314-G14-screening.md. The Rules (R1–R4) change no data now: their standards text is written
by notes/scripts/s314_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 9 screened-out candidates in data/exclusions.csv (prehistoric cultures; ethnic groups, lineages and stateless
societies; Kongo's predecessors in tradition; the provinces and offices of Kongo and Bornu; the European islands, forts and
colonies of the Gulf of Guinea; the French colonies; German Kamerun, the British Cameroons and West Cameroon; the Belgian Congo;
insurgent administrations without a proclaimed state). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each
option of R1–R4.

Run from the repo root:  python changes/S314_G14_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S314')
CA = 'reg.central_africa'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Prehistoric cultures and archaeological complexes of Central Africa as such (the Gajiganna and Sao cultures south of Lake '
  'Chad, the Upemba and Kisalian cultures, the Okanda and Nok-related sites)',
  '中部非洲史前文化与考古复合体本身（乍得湖以南之加吉甘纳与萨奥文化、乌彭巴与基萨利文化、奥坎达及相关遗址）',
  -1800,
  1600,
  'non_polity',
  '',
  'CC',
  'Cultures, sites and periods are not polities (§2a; T-C1: no single centre with a settlement hierarchy, monuments and central '
  'administration shown); the Kotoko city-states that later Bornu sources name are screened separately, and the Luba kingdom '
  'that rose from the Upemba depression is in the data (S314)',
  '文化、遗址与时期非政治实体（§2a；T-C1：未见具聚落层级、纪念性建筑与中央管理之单一中心）；后世博尔努文献所记之科托科城邦另行筛查，乌彭巴洼地兴起之卢巴王国已在数据中（S314）'),
 ('Ethnic groups, lineages and stateless societies as such (the Fang, the Mongo, the Sara, the Banda and the Gbaya, the Toubou '
  'and the Baggara or Shuwa Arab tribes, the Musgum and other "Kirdi" peoples, the forest foragers, the Chokwe chiefdoms of the '
  'expansion, the Bamileke and the Azande as peoples)',
  '民族、世系与无国家社会本身（芳族、蒙戈、萨拉、班达与巴亚、图布与巴加拉或舒瓦阿拉伯部落、穆斯古姆及其他“基尔迪”诸族、森林采集民、扩张期之乔克韦酋邦、作为民族之巴米累克与阿赞德）',
  1000,
  1910,
  'non_polity',
  '',
  'CC',
  'Societies without a common ruler or standing government acting for all their units (I1); the states that rose among them (the '
  'Grassfields chiefdoms under R2, the Zande and Bandia kingdoms, the Chokwe-held Lunda capital) are screened one by one (S314)',
  '无共同统治者或代表全体之常设政府之社会（I1）；其间兴起之国家（依R2之草原区酋邦、阿赞德与班迪亚诸王国、乔克韦所据之隆达都城）逐一筛查（S314）'),
 ("Kongo's predecessors in tradition (Mpemba Kasi, Mbata before the union of c. 1375, the Vungu confederation, the Seven "
  'Kingdoms of Kongo dia Nlaza)',
  '传说中之刚果前身（姆彭巴卡西、约1375年联合前之姆巴塔、文古联盟、刚果迪恩拉扎七王国）',
  1300,
  1583,
  'i4',
  'P00679',
  '',
  "Known only from Kongo's origin traditions and from the king's titles (Kongo dia Nlaza first named among Álvaro II's titles in "
  '1583): no contemporary record names two successive rulers (I4); their lands enter Kongo (P00679), whose traditional start '
  'stays in its span note (S314)',
  '仅见于刚果起源传说与国王称号（刚果迪恩拉扎首见于1583年阿尔瓦罗二世之称号）：无同时代记载载有两位相继统治者（I4）；其地并入刚果（P00679），其传统起始保留于跨度注释（S314）'),
 ("Provinces and offices of Kongo and Bornu under appointed governors (Kongo's Mpemba, Mbamba, Nsundi, Mpangu and Mbata; Bornu's "
  'galadima of Nguru, the kaigama and the provincial chima)',
  '刚果与博尔努委任长官治下之省份与官职（刚果之姆彭巴、姆班巴、恩松迪、姆潘古与姆巴塔；博尔努之恩古鲁加拉迪马、凯加马与地方奇马）',
  1400,
  1893,
  'i1',
  'P00679',
  '',
  'Provincial governorships the mani Kongo and the mai granted and revoked (the Kongo dukes and marquises appointed for terms '
  "from the royal lineages; Bornu's fief-holders resident at court): offices of the kingdoms (I1); Soyo after c. 1641 and the "
  'Kongo civil-war lines are screened separately (S314)',
  '由刚果国王与博尔努麦伊授予并收回之地方长官职（刚果之公爵与侯爵出自王族、有任期；博尔努之采邑持有者驻于宫廷）：属王国之官职（I1）；约1641年后之索约与刚果内战诸支系另行筛查（S314）'),
 ('European islands, forts and colonies of the Gulf of Guinea and the Loango coast before c. 1880 (Portuguese São Tomé and '
  'Príncipe 1470–1975 with the Dutch and French occupations; Fernando Po and Annobón; Spanish Guinea 1778–1968 with Elobey, '
  'Annobón and Corisco and the provinces of Fernando Po and Río Muni 1959–1968; the Dutch factories of Loango-Angola; British '
  'Ambas Bay 1858–1887)',
  '约1880年以前几内亚湾与卢安果海岸之欧洲岛屿、要塞与殖民地（1470—1975年葡属圣多美和普林西比及荷法占领；费尔南多波与安诺本；1778—1968年西属几内亚及埃洛韦、安诺本与科里斯科，1959—1968年费尔南多波与木尼河二省；荷属卢安果—安哥拉商站；1858—1887年英属安巴斯湾）',
  1470,
  1975,
  'i1',
  'P01255',
  '',
  'Islands and posts governed by captains-donatary, governors and company commanders of European crowns (I1); the republics of '
  'São Tomé and Príncipe (1975) and Equatorial Guinea (1968) are in the data; recorded as administrations of the European '
  'polities in their batches (W10) (S314)',
  '由欧洲王室之受赠领主、总督与公司指挥官治理之岛屿与据点（I1）；圣多美和普林西比（1975年）与赤道几内亚（1968年）二共和国已在数据中；于相应批次记为欧洲政治实体之行政区（W10）（S314）'),
 ('French colonies in Central Africa (the Gabon posts from 1839, French Congo 1883–1910, Ubangi-Shari 1903–1958, the Military '
  'Territory and colony of Chad 1900–1958, French Equatorial Africa 1910–1958, French Cameroon 1916–1960, Free French Africa '
  '1940–1944, the concession companies 1899–1929, the autonomous republics of the French Community 1958–1960)',
  '法国在中部非洲之殖民地（1839年起之加蓬据点、1883—1910年法属刚果、1903—1958年乌班吉沙里、1900—1958年乍得军事领地与殖民地、1910—1958年法属赤道非洲、1916—1960年法属喀麦隆、1940—1944年自由法国非洲、1899—1929年特许公司、1958—1960年法兰西共同体内之自治共和国）',
  1839,
  1960,
  'i1',
  'P01033',
  '',
  'Colonies, a federation, a mandate and concession territories governed by French officials (I1); recorded as administrations '
  'of the French polities of the period (W10); the autonomous republics of 1958–1960 fail I2 T1; when each African state ended '
  'is decided in its batch under R4 (S314)',
  '由法国官员治理之殖民地、联邦、委任统治地与特许领地（I1）；记为同期法国诸政治实体之行政区（W10）；1958—1960年之自治共和国不合I2 T1；各非洲国家之终止年份依R4于相应批次决定（S314）'),
 ('German Kamerun (1884–1916, with New Cameroon 1911–1916), the British Cameroons (1916–1961) and West Cameroon (federated '
  'state, 1961–1972)',
  '德属喀麦隆（1884—1916年，含1911—1916年新喀麦隆）、英属喀麦隆（1916—1961年）与西喀麦隆（联邦州，1961—1972年）',
  1884,
  1972,
  'i1',
  'P01169',
  '',
  'A German protectorate and a British mandate and trust territory governed by their officials (I1); West Cameroon was a member '
  'state of the Federal Republic of Cameroon (P01169) without its own foreign relations or forces (I1, I5 v1.12); the British '
  'Cameroons administration carried from G13 is written in B3 (W10) (S314)',
  '由德国与英国官员治理之保护地与委任统治地、托管地（I1）；西喀麦隆为喀麦隆联邦共和国（P01169）之成员州，无自身外交与军队（I1，I5 v1.12）；自G13转来之英属喀麦隆行政区于B4写入（W10）（S314）'),
 ('Belgian Congo (1908–1960)',
  '比属刚果（1908—1960年）',
  1908,
  1960,
  'i1',
  'P00974',
  '',
  'A colony of the Kingdom of Belgium under the Colonial Charter of 1908, governed by a governor-general and the Belgian '
  'ministry of colonies (I1); recorded as an administration of Belgium (W10); the Congo Free State before it is R1 (S314)',
  '依1908年《殖民宪章》为比利时王国之殖民地，由总督与比利时殖民部治理（I1）；记为比利时之行政区（W10）；其前之刚果自由邦见R1（S314）'),
 ("Insurgent administrations without a proclaimed state (FROLINAT's zones in Chad 1966–1979, the ex-Séléka factions and the 3R "
  'in the Central African Republic from 2014 with the FPRC\'s "Republic of Logone" declaration of December 2015, the Kamwina '
  'Nsapu, CODECO and ADF in the Democratic Republic of the Congo)',
  '未宣布国家之叛乱行政（1966—1979年乍得民族解放阵线之控制区、2014年起中非共和国之前塞雷卡各派与3R及2015年12月中非复兴人民阵线之“洛贡共和国”宣言、刚果民主共和国之卡姆维纳·恩萨普、CODECO与民主同盟军）',
  1966,
  2026,
  'i3',
  '',
  '',
  'Armed movements that held or taxed districts without a government acting as a state for about a year (I3; the S151 R6 a note; '
  "the v1.57 note: guerrilla zones); the FPRC's Logone declaration was disowned by its allies within days; the rival governments "
  'of Chad (1979–1989), the Congo (1960–1965, 1998–2003), the M23 and Ambazonia are tested separately (S314)',
  '据有或征税于若干地区而无作为国家行事约一年之政府之武装运动（I3；S151 R6 '
  'a注；v1.57注：游击区）；中非复兴人民阵线之洛贡宣言数日内即为其盟友否认；乍得（1979—1989年）、刚果（1960—1965年、1998—2003年）之敌对政府、M23与安巴佐尼亚另行检验（S314）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=CA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
