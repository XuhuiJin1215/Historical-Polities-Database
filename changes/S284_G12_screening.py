"""S284 — S3-G12-S, the North Africa screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R3.

The screen is notes/review/S3-G12-screening.csv (92 candidates, one outcome each, written by notes/scripts/s284_screening.py) and
the report notes/sessions/2026-11-24-S284-G12-screening.md. The Rules (R1–R3) change no data now: their standards text is written
by notes/scripts/s284_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 22 screened-out candidates in data/exclusions.csv (prehistoric cultures, lands known only from Egyptian records,
the Libyan tribal confederations of the New Kingdom, the Phoenician colonies under Carthage, the Roman client kings of Numidia and
Mauretania, the Roman and Byzantine provinces and the rebels in them, the tribal confederations of the Islamic period, the
Umayyad and Abbasid provinces, the Norman Kingdom of Africa, the Iberian presidios, the Abbasid shadow caliphate, the Funj vassal
lordships, Egypt's Sudan and Syria, French Egypt and Algeria, the protectorates of Tunisia and Morocco, Egypt under British
occupation, Anglo-Egyptian Sudan, the Italian, British, French and Spanish colonies, and the GPRA). Sources: enwiki (v1.41 §10
S4). No switches: every row holds under each option of R1–R3.

Run from the repo root:  python changes/S284_G12_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S284')
NA = 'reg.north_africa'
PREC = {'': {}, 'CC': {'start_precision': 'century', 'end_precision': 'century'},
        'CI': {'start_precision': 'circa', 'end_precision': 'circa'}}

# (name_en, name_zh, start, end, outcome, related_polity_id, precision, reason_en, reason_zh)
ROWS = [('Prehistoric cultures and periods of Egypt, Nubia and the Maghreb as such (the Badarian and Naqada cultures, the Nubian '
  'A-Group, C-Group and Pan-Grave cultures, the Capsian culture)',
  '埃及、努比亚与马格里布史前诸文化与时期本身（巴达里与涅伽达文化、努比亚A族群、C族群与泛墓文化、卡普萨文化）',
  -4400,
  -1500,
  'non_polity',
  '',
  'CC',
  'Cultures and periods are not polities (§2a; T-C1); the Naqada III centres and Kerma, which may have been states, are screened '
  'separately (S284)',
  '文化与时期非政治实体（§2a；T-C1）；或为国家之涅伽达三期中心与凯尔迈另行筛查（S284）'),
 ('Lands and peoples known from Egyptian records without a ruler succession (Wawat, Irtjet, Setju and Yam in Lower and Upper '
  'Nubia; the Medjay; the Tjehenu and Tjemehu)',
  '仅见于埃及记载而无统治者继承之地域与民族（下努比亚与上努比亚之瓦瓦特、伊尔杰特、塞楚与亚姆；麦德查人；提赫努与提梅胡）',
  -2400,
  -1500,
  'i4',
  '',
  'CC',
  "Harkhuf's autobiography and the execration texts name these lands and at most one chief at a time; no succession of rulers is "
  'recorded (I4; the S184 Levant reading: two successive rulers) (S284)',
  '哈尔胡夫自传与诅咒文书仅载其地名，每次至多一位首领；无统治者继承记载（I4；S184黎凡特解读：须两位相继统治者）（S284）'),
 ("Libyan tribal confederations as such (the Libu under Meryey, the Meshwesh, the Seped and Imukehek of the Sea Peoples' wars)",
  '利比亚部落联盟本身（梅里耶率领之利布人、梅什韦什人、海上民族战争中之塞佩德与伊穆凯赫克人）',
  -1400,
  -1100,
  'non_polity',
  '',
  'CC',
  "Peoples known from Merneptah's and Ramesses III's war records with a war leader at a time and no standing government (I1, "
  'I4); their chiefs who later ruled in the Delta are screened with the Third Intermediate Period (S284)',
  '见于麦伦普塔与拉美西斯三世战争记载之民族，每次仅一位战争首领，无常设政府（I1、I4）；其后在三角洲统治之首领随第三中间期筛查（S284）'),
 ('Phoenician colonies of Africa under Carthage (Utica, Hadrumetum, Leptis Magna, Lixus, Tingis)',
  '迦太基治下之非洲腓尼基殖民城市（乌提卡、哈德鲁梅图姆、大莱普提斯、利克苏斯、廷吉斯）',
  -1100,
  -146,
  'i5_v3',
  'P00064',
  'CC',
  "Cities with their own suffetes that fought in Carthage's wars and under its treaties (the Roman treaties of 509 and 348 bind "
  "Carthage's allies); no war or treaty of their own while Carthage stood (I5 V3); Utica's defection to Rome in 149 lasted only "
  'to the Roman province (S284)',
  '各有执政官之城市，随迦太基作战并受其条约约束（前509年与前348年罗马条约约束迦太基之盟邦）；迦太基存续期间无自身战争与条约（I5 V3）；乌提卡于前149年投靠罗马后不久即入罗马行省（S284）'),
 ('Roman client kings of Numidia and Mauretania (Juba II in Numidia 30–25 BCE; Juba II and Ptolemy in Mauretania, 25 BCE–40 CE)',
  '罗马之努米底亚与毛里塔尼亚附庸王（努米底亚之朱巴二世，前30—前25年；毛里塔尼亚之朱巴二世与托勒密，前25—公元40年）',
  -30,
  40,
  'i2_t3',
  'P00118',
  '',
  'Installed by Octavian and Augustus over kingdoms Rome held (S33 D4–D5 removed them from P00123 and P00118); Roman client '
  'kings fail T3 and V1 (X0957, X0888) (S284)',
  '由屋大维与奥古斯都扶立于罗马所控之王国（S33 D4—D5已将其自P00123与P00118移除）；罗马附庸王不合T3与V1（X0957、X0888）（S284）'),
 ('Roman and Byzantine provinces of Africa and Egypt (Africa Proconsularis, Numidia, the Mauretanias, Cyrenaica, Aegyptus; the '
  'Diocese of Egypt; the Exarchate of Africa)',
  '罗马与拜占庭之非洲与埃及行省（阿非利加行省、努米底亚、两毛里塔尼亚、昔兰尼加、埃及；埃及管区；阿非利加总督区）',
  -146,
  698,
  'i1',
  'P00142',
  '',
  'Provinces governed by Roman and Byzantine appointees (I1); recorded as administrations in their batches (W10) (S284)',
  '由罗马与拜占庭委任官员治理之行省（I1）；于相应批次记为行政区（W10）（S284）'),
 ('Rebels and usurpers in Roman and Byzantine Africa and Egypt (Tacfarinas 17–24, Domitius Domitianus 297–298, Lucius Domitius '
  'Alexander 308–310, Firmus 372–375, Gildo 397–398, Heraclian 413, Gregory the Patrician 646–647)',
  '罗马与拜占庭非洲及埃及之叛乱者与僭位者（塔克法里纳斯17—24年、多米提乌斯·多米提亚努斯297—298年、卢基乌斯·多米提乌斯·亚历山大308—310年、菲尔穆斯372—375年、吉尔多397—398年、赫拉克利安413年、宗主格列高利646—647年）',
  17,
  647,
  'i3',
  'P00142',
  '',
  'Guerrilla leaders without a bounded territory (Tacfarinas), or officials who claimed the empire itself or held their province '
  'for under two years; claimants of the empire keep its name and order and are phases of it (S217 R3 a); none founded a state '
  'of its own (I3) (S284)',
  '无明确领土之游击首领（塔克法里纳斯），或自称帝国本身、据其行省不足两年之官员；争夺帝位者沿用帝国名号与秩序，属其阶段（S217 R3 a）；均未建立自身国家（I3）（S284）'),
 ('Berber and Arab tribal confederations as such (the Zenata, Sanhaja, Masmuda, Kutama and Hawwara; the Banu Hilal, Banu Sulaym '
  "and Ma'qil)",
  '柏柏尔与阿拉伯部落联盟本身（泽纳塔、桑哈贾、马斯穆达、库塔马与豪瓦拉；巴努希拉勒、巴努苏莱姆与马基勒）',
  700,
  1600,
  'non_polity',
  '',
  'CC',
  'Tribal groupings without a common ruler or standing government acting for all their tribes (I1); the dynasties that rose from '
  'them (Zirids, Almoravids, Almohads, Marinids, Zayyanids, Hilalian emirates) are screened one by one (S284)',
  '无共同统治者或代表全体部落之常设政府之部落集团（I1）；由其兴起之王朝（齐里、穆拉比特、穆瓦希德、马林、扎亚尼、希拉勒诸埃米尔国）逐一筛查（S284）'),
 ('Umayyad and Abbasid provinces of Egypt and Ifriqiya under appointed governors (642–868 in Egypt, 670–800 in Ifriqiya)',
  '伍麦叶与阿拔斯王朝委任总督治下之埃及与伊弗里基叶行省（埃及642—868年，伊弗里基叶670—800年）',
  642,
  868,
  'i1',
  'P00313',
  '',
  'Provinces under governors appointed and recalled by the caliphs (I1); the Fihrid interlude (745–757) is screened separately '
  '(S284)',
  '由哈里发委任与召回之总督治下之行省（I1）；菲赫里家族时期（745—757年）另行筛查（S284）'),
 ('Norman Kingdom of Africa (1146–1160)',
  '诺曼人之阿非利加王国（1146—1160年）',
  1146,
  1160,
  'i1',
  'P00521',
  '',
  'The coastal towns of Ifriqiya (Tripoli, Mahdia, Sfax, Sousse, Gabès) held by Roger II and William I of Sicily under governors '
  'and tributary local rulers: part of the Kingdom of Sicily (I1); recorded as its administration (S284)',
  '西西里之罗杰二世与威廉一世以总督与纳贡地方统治者治理之伊弗里基叶沿海城镇（的黎波里、马赫迪耶、斯法克斯、苏塞、加贝斯）：属西西里王国（I1）；记为其行政区（S284）'),
 ('Portuguese and Spanish possessions in North Africa (Portuguese Ceuta, Tangier, Asilah, Safi, Mazagan 1415–1769; the Spanish '
  'presidios of Melilla, Oran, Mers el-Kébir, Bougie, Tripoli and the Peñón of Algiers, 1497–1792; the plazas de soberanía)',
  '葡萄牙与西班牙在北非之属地（1415—1769年葡属休达、丹吉尔、阿西拉、萨菲、马扎甘；1497—1792年西班牙之梅利利亚、奥兰、凯比尔港、贝贾亚、的黎波里与阿尔及尔礁堡要塞；主权地）',
  1415,
  1792,
  'i1',
  'P00579',
  '',
  'Fortresses and towns governed by captains appointed by the Portuguese and Spanish crowns (I1); recorded as administrations of '
  'Portugal (P00528) and Castile–Spain (P00579), with Hospitaller Tripoli (1530–1551) in P00787 (S284)',
  '由葡萄牙与西班牙王室委任之长官治理之要塞与城镇（I1）；记为葡萄牙（P00528）与卡斯蒂利亚—西班牙（P00579）之行政区，医院骑士团之的黎波里（1530—1551年）属P00787（S284）'),
 ('Abbasid shadow caliphate of Cairo (1261–1517)',
  '开罗之阿拔斯傀儡哈里发（1261—1517年）',
  1261,
  1517,
  'i1',
  'P00590',
  '',
  'Caliphs installed and kept by the Mamluk sultans in Cairo, without territory, army or revenue of their own; an office of the '
  'Mamluk Sultanate (I1) (S284)',
  '由马穆鲁克苏丹于开罗扶立供养之哈里发，无自身领土、军队与财政；属马穆鲁克苏丹国之职位（I1）（S284）'),
 ("Funj vassal lordships (the Abdallab shaykhs of Qarri, the Ja'aliyyin meks of Shendi and Metemma, the meks of Dongola and "
  'Arqo)',
  '芬吉附庸领地（加里之阿卜杜拉卜谢赫、申迪与迈泰马之贾阿利因麦克、栋古拉与阿尔古之麦克）',
  1504,
  1821,
  'i5_v3',
  'P00763',
  '',
  "Lordships whose rulers the Funj sultans invested and which fought in Sennar's wars; their revolts were put down (I5 V3); the "
  'Shaigiya, who broke away for good, are screened separately (S284)',
  '其统治者由芬吉苏丹授封并随森纳尔作战之领地；其叛乱均被平定（I5 V3）；彻底脱离之沙伊吉亚人另行筛查（S284）'),
 ("Turco-Egyptian Sudan and Egypt's Syria (1821–1885; 1831–1840)",
  '土耳其—埃及治下之苏丹与埃及之叙利亚（1821—1885年；1831—1840年）',
  1821,
  1885,
  'i1',
  'P00924',
  '',
  "Provinces governed by Muhammad Ali's house through appointed governors (the hukumdar at Khartoum; Ibrahim Pasha in Syria): "
  'part of Egypt (P00924) (I1); recorded as administrations (S184 §8 for Syria) (S284)',
  '穆罕默德·阿里家族经委任总督治理之省份（喀土穆之总督；叙利亚之易卜拉欣帕夏）：属埃及（P00924）（I1）；记为行政区（叙利亚见S184 §8）（S284）'),
 ('Ottoman Tripolitania under direct rule (1835–1912)',
  '奥斯曼直接统治下之的黎波里塔尼亚（1835—1912年）',
  1835,
  1912,
  'i1',
  'P00621',
  '',
  'After the Karamanli house fell (1835) Tripoli, Cyrenaica and the Fezzan were governed by pashas and valis sent from Istanbul '
  '(I1); recorded as an administration of the Ottoman Empire until the Italian invasion (S284)',
  '卡拉曼利家族倒台（1835年）后，的黎波里、昔兰尼加与费赞由伊斯坦布尔派遣之帕夏与总督治理（I1）；记为奥斯曼帝国之行政区，至意大利入侵（S284）'),
 ('French Egypt (1798–1801)',
  '法国治下之埃及（1798—1801年）',
  1798,
  1801,
  'i1',
  'P00904',
  '',
  "Bonaparte's and Kléber's occupation government with the Cairo divan under French commanders (I1); an administration of the "
  'French Republic (S284)',
  '波拿巴与克莱贝尔之占领政府，开罗议事会受法国将领统辖（I1）；属法兰西共和国之行政区（S284）'),
 ('French Algeria and the Algerian departments (1830–1962)',
  '法属阿尔及利亚与阿尔及利亚诸省（1830—1962年）',
  1830,
  1962,
  'i1',
  'P01033',
  '',
  'A colony and from 1848 departments of France, governed by French officials (I1); recorded as an administration of the French '
  'polities of the period (S284)',
  '法国殖民地，自1848年起为法国本土省份，由法国官员治理（I1）；记为同期法国诸政治实体之行政区（S284）'),
 ('Protectorates in Tunisia (1881–1956) and Morocco (1912–1956), French and Spanish, and the Tangier International Zone '
  '(1923–1956)',
  '突尼斯（1881—1956年）与摩洛哥（1912—1956年）之法西保护国及丹吉尔国际区（1923—1956年）',
  1881,
  1956,
  'i2_t1',
  'P00845',
  '',
  "The Bardo (1881) and Fez (1912) treaties gave France the protected states' foreign relations and a resident-general who ran "
  'the administration (I2 T1; §3.3a v1.9: the beylik and the sultanate end in 1881 and 1912, Tunisia and Morocco are new '
  'polities in 1956, S36); the Spanish zone and the Tangier zone were governed by Spain and the powers under the same sultan '
  '(S284)',
  '巴尔杜条约（1881年）与非斯条约（1912年）使法国掌握受保护国之外交并以总驻扎官主持行政（I2 T1；§3.3a '
  'v1.9：贝伊国与苏丹国分别于1881年与1912年终止，突尼斯与摩洛哥于1956年为新政治实体，S36）；西班牙区与丹吉尔区由西班牙与列强在同一苏丹名下治理（S284）'),
 ('Egypt under British occupation and protection (the Khedivate 1882–1914, the Sultanate of Egypt 1914–1922)',
  '英国占领与保护下之埃及（1882—1914年赫迪夫国、1914—1922年埃及苏丹国）',
  1882,
  1922,
  'i2_t2',
  'P00924',
  '',
  'From 1882 the British agent and consul-general\'s "advice" bound the khedive\'s government (I2 T2; P00924 ends 1882, S36 '
  'D10); in 1914 Britain declared a protectorate and deposed Abbas II (T1, V1) until the unilateral declaration of 1922 (Kingdom '
  'of Egypt, P01086) (S284)',
  '自1882年起英国代理兼总领事之“建议”约束赫迪夫政府（I2 T2；P00924止于1882年，S36 D10）；1914年英国宣布保护并废黜阿拔斯二世（T1、V1），至1922年单方面宣布独立（埃及王国，P01086）（S284）'),
 ('Anglo-Egyptian Sudan (1899–1956)',
  '英埃苏丹（1899—1956年）',
  1899,
  1956,
  'i1',
  'P00859',
  '',
  'A condominium "governed de facto by British officials under a governor-general"; recorded as an administration of the power '
  'that actually administered it (the United Kingdom, standards §7 relations) (S284)',
  '“实际由总督治下英国官员治理”之共管地；记为实际管理国（英国，标准§7关系）之行政区（S284）'),
 ('Italian, British and French Libya (1911–1951) and the Spanish Sahara and Ifni (1884–1976)',
  '意属、英属与法属利比亚（1911—1951年）及西属撒哈拉与伊夫尼（1884—1976年）',
  1884,
  1976,
  'i1',
  'P00870',
  '',
  'Colonies and military administrations governed by Italian, British, French and Spanish officials (I1); recorded as '
  'administrations of those powers (S284)',
  '由意、英、法、西官员治理之殖民地与军政府（I1）；记为各该国之行政区（S284）'),
 ('Provisional Government of the Algerian Republic (1958–1962) and the FLN wilayas',
  '阿尔及利亚共和国临时政府（1958—1962年）与民族解放阵线诸军区',
  1958,
  1962,
  'i3',
  'P01191',
  '',
  'A government in exile in Cairo and Tunis without a governed territory (S37 D1: nominal start not counted); the wilayas held '
  'only guerrilla zones (I3; the v1.57 note) (S284)',
  '驻开罗与突尼斯之流亡政府，无治理领土（S37 D1：不计名义起始）；各军区仅控制游击区（I3；v1.57注）（S284）')]

for en, zh, s, e, out, rel, prec, why, why_zh in ROWS:
    kw = dict(PREC[prec])
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=NA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
