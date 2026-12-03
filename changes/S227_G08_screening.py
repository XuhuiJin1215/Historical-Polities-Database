"""S227 — S3-G08-S, the North Europe screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui approves
the screening and decides the Rules R1–R4.

The screen is notes/review/S3-G08-screening.csv (43 candidates, one outcome each, written by notes/scripts/s227_screening.py) and the
report notes/sessions/2026-11-19-S227-G08-screening.md. The Rules (R1–R4) change no data now: their standards text is written by
notes/scripts/s227_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 18 screened-out candidates in data/exclusions.csv (peoples and legendary kingdoms before the Viking Age, the
Norwegian petty kingdoms, provinces, fiefs and appanages, risings, autonomous territories, and the Red, Terijoki and occupation
governments of 1918–1945). Sources: enwiki (v1.41 §10 S4). No switches: every row holds under each option of R1–R4.

Run from the repo root:  python changes/S227_G08_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S227')
NE = 'reg.north_europe'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'},
        'CI': {'start_precision': 'circa', 'end_precision': 'circa'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Cimbri, Teutones and the peoples of Jutland before the migrations (Angles, Jutes, Heruli, Harudes)',
  '民族大迁徙前日德兰诸民族（辛布里人、条顿人、盎格鲁人、朱特人、赫鲁利人、哈鲁德人）',
  -120,
  500,
  'non_polity',
  '',
  'CI',
  'Peoples named by Roman writers (Strabo, Tacitus, Ptolemy) with no named succession or government of their own (I1, I4); the '
  'Angles and Jutes in Britain are West Europe (S227)',
  '罗马作家（斯特拉波、塔西佗、托勒密）所载之民族，无具名之继承或自身政府（I1、I4）；不列颠之盎格鲁人与朱特人属西欧（S227）'),
 ('Suiones, Gutones and the Scandinavian peoples of Tacitus and Jordanes (Cliopatria "Goths", "Norse")',
  '塔西佗与约达尼斯所载之斯维奥内斯人、古托内斯人及斯堪的纳维亚诸民族（Cliopatria“哥特人”“诺斯人”）',
  30,
  499,
  'non_polity',
  '',
  'CI',
  'Tacitus\' Suiones "with a king" (Germania 44) and Jordanes\' list of Scandiza\'s peoples name no ruler and no dated '
  "succession (I1, I4); Cliopatria's polygons are culture areas, not states. The Goths on the Vistula and the Black Sea belong "
  'to G07 and G09 (S227)',
  '塔西佗所称“有王”之斯维奥内斯人（《日耳曼尼亚志》44）与约达尼斯所列斯堪扎诸民族，均无具名统治者及可考之继承（I1、I4）；Cliopatria之多边形为文化区而非国家。维斯瓦河与黑海之哥特人属G07与G09（S227）'),
 ('Scandinavian petty kingdoms of the Vendel and early Viking periods (Cliopatria "Scandinavian minor kingdoms"; Lejre, the '
  'Geats, Uppsala before c. 829)',
  '旺德尔与维京早期斯堪的纳维亚诸小王国（Cliopatria“斯堪的纳维亚小王国”；莱尔、耶阿特人、约829年前之乌普萨拉）',
  500,
  829,
  'i4',
  '',
  'CI',
  'Known from Beowulf, the Ynglingatal and the sagas, written down centuries later; the one contemporary name, Chlochilaicus '
  '(Hygelac, c. 516, Gregory of Tours), is a single record (I4; standards case note S49: rulers known only from legend are not '
  "entered). Cliopatria's 500–1002 layer was matched to the Kingdom of York (P01426) by the screen: wrong (S227)",
  '见于数百年后成书之《贝奥武甫》《英格林加塔尔》及萨迦；唯一同时代之名，即图尔的格里高利所记克洛希莱库斯（希耶拉克，约516年），仅为单一记载（I4；标准S49案例说明：仅见于传说之统治者不录）。筛查将Cliopatria之500—1002年图层匹配至约克王国（P01426），有误（S227）'),
 ('Petty kingdoms of Norway (Vestfold, Agder, Rogaland, Hordaland, Firda, Sogn, Raumarike, Ringerike, Hedmark, Oppland, '
  'Trøndelag …) before unification',
  '统一前挪威诸小王国（韦斯特福尔、阿格德尔、罗加兰、霍达兰、菲尔达、松恩、劳马里克、林格里克、海德马克、奥普兰、特伦德拉格等）',
  700,
  900,
  'i4',
  'P00356',
  'CI',
  "enwiki's category lists about thirty districts whose kings are known only from the Ynglingatal, Heimskringla and other "
  'sagas of the 12th–13th centuries; none has two successive rulers in a contemporary record (I4; S49 case note) (S227)',
  '英文维基分类所列约三十区，其王仅见于12—13世纪之《英格林加塔尔》《挪威王列传》等萨迦；无一有两位相继统治者见于同时代记载（I4；S49案例说明）（S227）'),
 ('Kvenland, Bjarmaland and the "ancient kings of Finland"',
  '克文兰、比亚马兰与“芬兰古王”',
  800,
  1100,
  'i4',
  '',
  'CI',
  "Names in Ohthere's account, the sagas and Historia Norwegiae; the kings of Kvenland and Bjarmaland are legendary and no "
  'government is attested (I4) (S227)',
  '见于奥塔尔之记述、萨迦与《挪威史》之名称；克文兰与比亚马兰之王属传说，无政府可考（I4）（S227）'),
 ('Finnic and Karelian tribal lands (Finns proper, Tavastians, Karelians) and the Sámi siidas',
  '芬兰—卡累利阿诸部落之地（芬兰本部人、塔瓦斯特人、卡累利阿人）与萨米人之锡达',
  800,
  1323,
  'non_polity',
  '',
  'CI',
  'Peoples and village communities without a ruler or common institutions before the Swedish and Novgorodian conquests (Treaty '
  'of Nöteborg, 1323); the Sámi siidas were herding and hunting communities (I1) (S227)',
  '瑞典与诺夫哥罗德征服（1323年诺特堡条约）前无统治者或共同机构之民族与村社；萨米人之锡达为放牧与狩猎共同体（I1）（S227）'),
 ('Faroe Islands under their own chieftains and the Løgting (Tróndur í Gøtu, Sigmundur Brestisson), c. 825–1035',
  '自有首领与洛格庭时期之法罗群岛（格塔的特隆杜尔、西格蒙杜尔·布雷斯蒂松），约825—1035年',
  825,
  1035,
  'i4',
  'P00356',
  'CI',
  "The Færeyinga saga (c. 1200) is the only account of the chieftains' rivalries; no contemporary record names a government or "
  "two successive heads, and the islands paid tribute to Norway from Olaf II's reign (I4; under R2 b also i4) (S227)",
  '《法罗人萨迦》（约1200年）为首领间纷争之唯一记述；无同时代记载提及政府或两位相继首领，且自奥拉夫二世时起向挪威纳贡（I4）（S227）'),
 ('Hålogaland chieftains and the jarls of Lade before Harald Fairhair (Ohthere\'s "Halgoland")',
  '哈罗加兰首领与金发哈拉尔之前的拉德伯爵（奥塔尔之“哈罗加兰”）',
  850,
  900,
  'non_polity',
  'P00356',
  'CI',
  'Ohthere (c. 890, in the Old English Orosius) describes himself as a wealthy chieftain, not a ruler of a state; the earls of '
  'Lade enter Norway (P00356) as its jarls (I1, I4) (S227)',
  '奥塔尔（约890年，古英语《奥罗修斯》）自述为富有首领，而非国家之统治者；拉德伯爵作为挪威（P00356）之伯爵录入（I1、I4）（S227）'),
 ('Danish and Swedish North Atlantic and Baltic dependencies (Iceland 1262–1904, the Faroes, Greenland colony 1721–1953; '
  'Norway 1537–1814 as a Danish province; Swedish Finland to 1809)',
  '丹麦与瑞典之北大西洋及波罗的海属地（1262—1904年冰岛、法罗群岛、1721—1953年格陵兰殖民地；1537—1814年作为丹麦省份之挪威；1809年前之瑞典属芬兰）',
  1262,
  1953,
  'i1',
  'P00409',
  '',
  'Provinces and colonies governed by the Norwegian, Danish or Swedish crowns through their officials (I1; Greenland a colony, '
  'I2); Norway 1537–1814 is a phase of Denmark (P00409, S50) and Finland to 1809 part of Sweden (S227)',
  '由挪威、丹麦或瑞典王室经其官员治理之省份与殖民地（I1；格陵兰为殖民地，I2）；1537—1814年之挪威为丹麦（P00409，S50）之一阶段，1809年前之芬兰属瑞典（S227）'),
 ("Jacob Nielsen's County of North Halland (the regicides' refuge), 1285–1305",
  '雅各布·尼尔森之北哈兰伯国（弑君者之据点），1285—1305年',
  1285,
  1305,
  'i1',
  'P00409',
  '',
  'The outlawed Danish magnates held North Halland as a fief of the king of Norway, from whom they took their castles and '
  'support (I1: a Norwegian fief) (S227)',
  '遭放逐之丹麦权贵以挪威国王封地之名据有北哈兰，城堡与支持皆得自挪威国王（I1：挪威封地）（S227）'),
 ("Engelbrekt's rising and the Swedish peasant risings (Engelbrekt 1434–1436, Dacke 1542–1543)",
  '恩格尔布雷克特起义与瑞典农民起义（1434—1436年恩格尔布雷克特，1542—1543年达克）',
  1434,
  1543,
  'i3',
  'P00432',
  '',
  'Risings within Sweden that proclaimed no state: Engelbrekt was named captain of the realm by the Swedish council (a phase '
  'of P00432), and Nils Dacke held Småland for under a year without a government of his own (I3) (S227)',
  '瑞典境内未宣告建国之起义：恩格尔布雷克特由瑞典议事会任命为王国统领（属P00432之一阶段），尼尔斯·达克据斯莫兰不足一年且无自身政府（I3）（S227）'),
 ('Vasa ducal appanages (Finland under Duke John 1556–1563, Östergötland, Södermanland under Duke Charles 1568–1604)',
  '瓦萨家族公爵封地（1556—1563年约翰公爵之芬兰、东约特兰、1568—1604年查理公爵之南曼兰）',
  1556,
  1622,
  'i5_v3',
  'P00432',
  '',
  "Duchies assigned by Gustav I's will to his younger sons inside the kingdom; Duke John's own dealings with Poland led to his "
  "arrest by Eric XIV (1563), and the dukes had no foreign relations or war of their own (I5 V3; as the appanages of the Rus' "
  'lands, S217) (S227)',
  '古斯塔夫一世遗嘱分予诸幼子之王国境内公国；约翰公爵私与波兰往来致遭埃里克十四世逮捕（1563年），诸公爵无自身之对外关系或战争（I5 V3；同罗斯诸地之封地，S217）（S227）'),
 ('Iceland under home rule, 1904–1918',
  '自治时期之冰岛，1904—1918年',
  1904,
  1918,
  'i1',
  'P00409',
  '',
  'A Danish dependency with its own minister (Hannes Hafstein) responsible to the Althing; foreign affairs, defence and the '
  'crown stayed Danish until the Act of Union (1918) (I1) (S227)',
  '设有对阿尔庭负责之本国大臣（汉内斯·哈夫斯坦）之丹麦属地；外交、国防与王位仍属丹麦，直至1918年联合法（I1）（S227）'),
 ("Finnish Socialist Workers' Republic (Red Finland), 1918",
  '芬兰社会主义工人共和国（红色芬兰），1918年',
  1918,
  1918,
  'i3',
  'P01069',
  '',
  "The People's Delegation of the Red side held southern Finland from 28 January 1918 until the fall of Helsinki, Tampere and "
  'Viipuri (April–May 1918): under a year (I3; S53 list) (S227)',
  '红方人民代表团自1918年1月28日起控制芬兰南部，至赫尔辛基、坦佩雷与维普里陷落（1918年4—5月）：不足一年（I3；S53清单）（S227）'),
 ('Faroe Islands (home rule 1948), Greenland (home rule 1979, self-government 2009) and Åland (autonomy 1920/1921)',
  '法罗群岛（1948年自治）、格陵兰（1979年自治、2009年自治政府）与奥兰（1920/1921年自治）',
  1920,
  '',
  'i1',
  'P00409',
  '',
  "Autonomous territories of Denmark and Finland: foreign affairs, defence and the crown or the republic's head of state stay "
  "with the sovereign state (I1; Greenland's Self-Government Act 2009 keeps them with Denmark); Åland is Finnish under the "
  'League of Nations decision of 1921 (S227)',
  '丹麦与芬兰之自治领土：外交、国防及王位或共和国元首仍属主权国家（I1；格陵兰2009年自治政府法仍将其留归丹麦）；奥兰依1921年国际联盟决定属芬兰（S227）'),
 ('Finnish Democratic Republic (Terijoki government), 1939–1940',
  '芬兰民主共和国（泰里约基政府），1939—1940年',
  1939,
  1940,
  'i2_t3',
  'P01069',
  '',
  'Proclaimed at Terijoki behind the Red Army on 1 December 1939 under Otto Kuusinen, recognised only by the Soviet Union and '
  'dissolved into the Karelo-Finnish SSR at the Moscow peace (March 1940): a government the patron created and staffed (T3), '
  'and under a year (I3) (S227)',
  '1939年12月1日于红军之后在泰里约基宣告成立，由奥托·库西宁领导，仅获苏联承认，莫斯科和约（1940年3月）后并入卡累利阿—芬兰苏维埃社会主义共和国：扶植国所创并配备人员之政府（T3），且不足一年（I3）（S227）'),
 ("German occupation regimes in Norway (Reichskommissariat Norwegen; Quisling's national government 1942–1945)",
  '德国在挪威之占领政权（挪威帝国专员辖区；1942—1945年吉斯林“国民政府”）',
  1940,
  1945,
  'i2_t2',
  'P00947',
  '',
  'Terboven as Reich Commissioner held supreme authority; Quisling\'s "minister president" government (1 February 1942) acted '
  'under him (T2: occupation authority). Whether Norway (P00947) has a gap is R4; the land enters administrations.csv in B2 '
  '(S227)',
  '帝国专员特尔博文握有最高权力；吉斯林之“总理”政府（1942年2月1日）在其之下行事（T2：占领当局）。挪威（P00947）是否有间断属R4；其土地于B2录入administrations.csv（S227）'),
 ('Freetown Christiania, 1971–',
  '克里斯蒂安尼亚自由城，1971年—',
  1971,
  '',
  'non_polity',
  'P00409',
  '',
  'A self-governing commune in Copenhagen under Danish law, which proclaimed no state and has no government apart from its '
  'common meeting (I1, I3) (S227)',
  '哥本哈根依丹麦法律自治之公社，未宣告建国，除其共同会议外无政府（I1、I3）（S227）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if e == '':
        kw.pop('end_precision', None)
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=NE, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
