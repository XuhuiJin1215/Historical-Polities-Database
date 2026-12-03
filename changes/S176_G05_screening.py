"""S176 — S3-G05-S, the Central and North Asia screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after
Xuhui approves the screening and decides the Rules R1–R7.

The screen is notes/review/S3-G05-screening.csv (96 candidates, one outcome each, written by notes/scripts/s176_screening.py) and
the report notes/sessions/2026-11-16-S176-G05-screening.md. The Rules (R1–R7) change no data now: their standards text is written
by notes/scripts/s176_apply_rules.py with the decided switches, and the batches apply them. This script records only what no rule
question touches: 15 screened-out candidates in data/exclusions.csv — the BMAC culture as such and the peoples of the steppe
(non_polity); the Achaemenid and Seleucid satrapies (i1); the Xionites (non_polity); the Kushano-Sasanian governors (i5_v1); the
Kipchaks and Cumans after the Kimeks (non_polity); the Bukey Horde (i2_t3); Kafiristan and the Turkmen tribes (non_polity);
Uryankhay Krai and Qing Tannu Uriankhai (i2_t1); the Alash and Turkestan autonomies and the Transcaspian Government (i3); the
Basmachi movement (non_polity); the Soviet republics of Central Asia (i1). Sources: enwiki (v1.41 §10 S4).
No switches: every row holds under each option of R1–R7.

Run from the repo root:  python changes/S176_G05_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S176')
CA, NA = 'reg.central_asia', 'reg.north_asia'
CC = {'start_precision': 'century', 'end_precision': 'century'}
CI = {'start_precision': 'circa', 'end_precision': 'circa'}

ROWS = [
    ('Bactria–Margiana Archaeological Complex (the culture)', '巴克特里亚-马尔吉阿纳考古文化体（文化）', -2400, -1700, CA, 'non_polity', '',
     CC,
     'A Bronze Age culture of many walled sites in Margiana and Bactria (Gonur, Togolok, Kelleli, Dashly, Sapalli), c. 2400–1700 BCE: '
     'the culture itself is not one polity (T-C1); its chief centre, Gonur Depe, is tested under the S176 rule R7 (S176)',
     '马尔吉阿纳与巴克特里亚众多带城墙遗址（戈努尔、托戈洛克、凯勒利、达什里、萨帕利）构成之青铜时代文化，约前2400—前1700年：文化本身并非单一政治实体（T-C1）；'
     '其首要中心戈努尔丘依S176规则R7另行检验（S176）'),
    ('Peoples of the steppe and the oases (Saka, Massagetae, Dahae, Issedones, eastern Scythians)', '草原与绿洲诸族（塞人、马萨革泰人、大益人、伊塞顿人、东方斯基泰人）',
     -700, -50, CA, 'non_polity', '', CC,
     'Peoples and confederations known from Herodotus, Strabo and the Persian inscriptions, without a dated government or ruler list '
     '(I1, I4); the Indo-Scythian kingdoms are South Asian polities already in the data (S176)',
     '见于希罗多德、斯特拉波与波斯铭文之族群与部落联盟，无可断代之政府或君主世系（I1、I4）；印度-斯基泰诸王国已作为南亚政治实体收录（S176）'),
    ('Achaemenid and Seleucid satrapies of Central Asia (Bactria, Sogdiana, Margiana, Aria, Arachosia, Chorasmia before 329 BCE)',
     '中亚之阿契美尼德与塞琉古行省（巴克特里亚、粟特、马尔吉阿纳、阿里亚、阿拉霍西亚、前329年以前之花剌子模）', -545, -250, CA, 'i1', 'P00085',
     CI,
     'Provinces under satraps appointed by the Persian and Seleucid kings (I1); the Greco-Bactrian Kingdom (P00114) begins with '
     'Diodotus\' secession, and Khwarazm is tested as a kingdom from its own kings (S176)',
     '由波斯与塞琉古国王任命总督治理之行省（I1）；希腊-巴克特里亚王国（P00114）自狄奥多图斯自立起算，花剌子模自其本国诸王起另行检验（S176）'),
    ('Xionites', '匈尼特人', 350, 400, CA, 'non_polity', 'P00174', CI,
     'A Hunnic people of Transoxiana and Bactria, allies of Shapur II at Amida (359) under Grumbates: one named king and no state or '
     'ruler list (I1, I4); the Kidarites (P00174) are treated as their successors (S176)',
     '河中与巴克特里亚之匈人族群，359年在格伦巴特斯率领下作为沙普尔二世之盟军参与阿米达之战：仅一位具名国王，无国家或君主世系可考（I1、I4）；寄多罗（P00174）视为其后继（S176）'),
    ('Kushano-Sasanian Kingdom', '贵霜-萨珊王国', 230, 365, CA, 'i5_v1', 'P00158', CI,
     'Sasanian governors and princes in Bactria and Gandhara who took the title Kushanshah and struck coins: appointed by the King of '
     'Kings, a sub-kingdom inside the Sasanian Empire (V1) (S176)',
     '萨珊王朝在巴克特里亚与犍陀罗之总督及王子，称"贵霜沙"并铸币：由万王之王任命，属萨珊帝国内之附属王国（V1）（S176）'),
    ('Kipchaks and Cumans after the Kimek collapse', '基马克衰亡后之钦察与库曼', 1050, 1240, CA, 'non_polity', '', CI,
     'Many khans and tribal groups from the Irtysh to the Danube with no supreme ruler or common institutions (I1; I5 v1.12: temporary '
     'alliances are not polities), until the Mongol conquest of 1237–1241 (S176)',
     '自额尔齐斯河至多瑙河之众多汗与部落集团，无最高统治者亦无共同机构（I1；I5 v1.12：临时联盟非政治实体），至1237—1241年蒙古征服（S176）'),
    ('Bukey Horde (Inner Horde)', '布克伊汗国（内帐）', 1801, 1845, CA, 'i2_t3', 'P00733', {},
     'Created with the tsar\'s permission between the Ural and the Volga (1801) for Bukey, whom Russia made khan (1812), under the '
     'Astrakhan and Orenburg authorities until Russia abolished the khanship (1845): a patron-made state without its own foreign '
     'relations (T3, T1) (S176)',
     '1801年经沙皇许可于乌拉尔河与伏尔加河之间为布克伊所设，1812年由俄国立为汗，受阿斯特拉罕与奥伦堡当局节制，1845年俄国废除汗位：由庇护国所设、无自主外交之国家（T3、T1）（S176）'),
    ('Kafiristan', '卡菲尔斯坦', 1500, 1896, CA, 'non_polity', '', {'start_precision': 'century'},
     'Valleys of the Kalasha and Nuristani peoples with tribal and village councils and no common ruler or government (I1), conquered '
     'by Abdur Rahman Khan in 1895–1896 (S176)',
     '卡拉什与努里斯坦诸族之山谷，有部落与村社议事会而无共同之统治者或政府（I1），1895—1896年为阿卜杜勒·拉赫曼汗所征服（S176）'),
    ('Turkmen tribal confederations (Tekke, Yomut, Ersari, Salor, Saryk, Göklen)', '土库曼诸部（帖克、约穆特、埃尔萨里、萨洛尔、萨雷克、果克伦）',
     1700, 1885, CA, 'non_polity', '', {'start_precision': 'century'},
     'Tribes under elected khans and elders without a standing government over a defined territory (I1); Merv under the Tekke khans '
     '(1856–1884) is tested separately in G05 B5 (S176)',
     '由推举之汗与长老统领之部落，无对确定领土之常设政府（I1）；帖克部诸汗治下之梅尔夫（1856—1884年）另于G05 B5检验（S176）'),
    ('Uryankhay Krai (Russian protectorate) and Tannu Uriankhai under the Qing', '乌梁海边区（俄国保护地）与清代唐努乌梁海', 1757, 1921, NA,
     'i2_t1', 'P01060', {},
     'Qing banners (1757–1911), then the Russian protectorate proclaimed on 17 April 1914 and reaffirmed in 1917, occupied by Chinese '
     'and White forces 1918–1921: not independent (I1; T1). The Uryankhay Republic (P01060, 1911–1914) is in the data (S176)',
     '清代旗制（1757—1911年），继为1914年4月17日宣布、1917年重申之俄国保护地，1918—1921年为中国与白军占据：并非独立（I1；T1）。乌梁海共和国（P01060，1911—1914年）已收录（S176）'),
    ('Alash Autonomy', '阿拉什自治国', 1917, 1920, CA, 'i3', '', {},
     'A Kazakh government that sought autonomy within Russia and allied with the Whites until the Bolsheviks dissolved it: never '
     'proclaimed as a state (I3) (S176)',
     '谋求在俄国内部自治之哈萨克政府，与白军结盟，后为布尔什维克解散：从未宣告为国家（I3）（S176）'),
    ('Turkestan (Kokand) Autonomy', '突厥斯坦自治国（浩罕自治）', 1917, 1918, CA, 'i3', '', {},
     'An autonomous government under the Russian Democratic Federative Republic at Kokand, 27 November 1917 – 22 February 1918: under '
     'a year and not proclaimed as a state (I3) (S176)',
     '设于浩罕、隶属俄罗斯民主联邦共和国之自治政府，1917年11月27日至1918年2月22日：不足一年，且未宣告为国家（I3）（S176）'),
    ('Transcaspian Government', '外里海政府', 1918, 1919, CA, 'i3', '', {},
     'A Menshevik and Socialist-Revolutionary committee of the railway workers at Ashgabat (July 1918 – July 1919), backed by British '
     'troops: a regional government of the Russian civil war, not a proclaimed state (I3) (S176)',
     '阿什哈巴德铁路工人之孟什维克与社会革命党委员会（1918年7月至1919年7月），得英军支持：俄国内战中之地区政府，未宣告为国家（I3）（S176）'),
    ('Basmachi movement', '巴斯马奇运动', 1916, 1934, CA, 'non_polity', '', {},
     'Armed resistance of many separate leaders (Irgash, Kurshirmat, Ibrahim Beg, Enver Pasha) without a common government or a '
     'proclaimed state (I1, I3) (S176)',
     '众多各自为战之首领（伊尔加什、库尔希尔马特、易卜拉欣伯克、恩维尔帕夏）之武装抵抗，无共同政府亦未宣告建国（I1、I3）（S176）'),
    ('Soviet republics of Central Asia (Turkestan ASSR, Kazakh and Kirghiz ASSRs, the five SSRs)', '中亚苏维埃共和国（突厥斯坦、哈萨克与吉尔吉斯自治共和国，五个加盟共和国）',
     1918, 1991, CA, 'i1', '', {},
     'Constituent republics of the RSFSR and the USSR, whose foreign relations and armed forces were the Union\'s (I1); the five '
     'independent republics (1991–) are in the data (S176)',
     '俄罗斯联邦与苏联之组成共和国，其外交与武装力量属联盟（I1）；五个独立共和国（1991年起）已收录（S176）'),
]
for en, zh, s, e, reg, out, rel, extra, why, why_zh in ROWS:
    kw = dict(extra)
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=reg, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
