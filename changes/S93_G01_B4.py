"""S93 — S3-G01-B4: Three Kingdoms, Jin, Yamato, Tuyuhun and the early Sixteen Kingdoms (220–350).
PROPOSED 2026-11-09; APPLIED 2026-11-09 with D1 a, D2 a, D3 a (Xuhui: D1 a with the early reigns marked legendary and nominal in the span note; D2, D3 approved; ratings as proposed, to be calibrated in Stage 3C) (report notes/sessions/2026-11-09-S93-G01-B4.md). Template: changes/S92_G01_B3b.py.

Polities: Wei P00154, Shu Han P00156, Eastern Wu P00157, Yamato Kingship P00160, Western Jin P00161, Tuyuhun P00164,
Former Chouchi P00165, Han-Zhao P00167, Cheng-Han P00168, Dai P00169, Former Liang P00170, Eastern Jin P00171,
Later Zhao P00172, Former Yan P00177, Ran Wei P00179. Also: exclusion of Huan Xuan's Chu (403–404, I3; screening C075,
recorded here because it bears on Eastern Jin's span).

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes -> measures (§7b)
-> events (§4a) -> relations -> exclusion -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired (V45).

Switches (recommendation first; every alternative tested, see the report):
  D1 Yamato rulers before the 6th century:
      'a' attested rulers only (I4 v1.16 rules 2–3, as Gaya in S92): the Five Kings of Wa as floruit rows from the Song shu
          (San 421–425, Chin 438, Sai 443–451, Kō 462), Yūryaku as Bu (fl. 471–478: Inariyama sword, Song shu), then Keitai
          (507) onward; the 13 Nihon shoki rows enwiki marks as legendary (Jingū, Ōjin … Ankō; Seinei … Buretsu; Ankan, Senka)
          are deleted and named in the span note
    | 'b' the Nihon shoki list from Ōjin with its traditional dates, all `disputed`; Jingū deleted (a regent outside the
          official numbering); the Five Kings named in the notes
    | 'c' all rows kept, Jingū as regent
  D2 Tuyuhun under Sui (609–c. 618):
      'a' gap 609–618: after Emperor Yang's conquest Fuyun lived as a guest among the Dangxiang with a few thousand horsemen
          and Sui ruled the country as four commanderies (§3.3a: no government of its own in its territory); Fuyun himself
          recovered it as Sui collapsed (same ruler, same title: §3.3 continuity)
    | 'b' no gap (Fuyun's khanate continued in the mountains)
  D3 Tuyuhun under Tang (635–663):
      'a' kept to 663: Tang conquered it (635) and installed Murong Shun and then his son Nuohebo, both of the royal house, who
          kept their own army, succession and wars with Tibet; recorded as `vassal_of` Tang and a phase
    | 'b' ends 635 (I2 T2: Tang installed the khagans after conquest and garrisoned the country); "Nominally continued until 663"

Run from the repo root:  python changes/S93_G01_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S93_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'), ('D3', 'a'))}   # Xuhui 2026-11-09: D1 a, D2 a, D3 a
d = Data('.', session='S93')
W = 'enwiki'
WEI, SHU, WU, YAM, WJ, TYH, CHC, HZ, CH, DAI, FL, EJ, LZ, FY, RW = (
    'P00154', 'P00156', 'P00157', 'P00160', 'P00161', 'P00164', 'P00165', 'P00167', 'P00168', 'P00169', 'P00170', 'P00171',
    'P00172', 'P00177', 'P00179')
ALL = (WEI, SHU, WU, YAM, WJ, TYH, CHC, HZ, CH, DAI, FL, EJ, LZ, FY, RW)
EHAN, GG, BJ, SL, FQIN, NWEI, SONG, TANG, SUI, TIB, NARA, WHAN = (
    'P00147', 'P00141', 'P00143', 'P00139', 'P00180', 'P00190', 'P00208', 'P00266', 'P00262', 'P00265', 'P00303', 'P00124')
GAP = SW['D2'] == 'a'
TANG_END = SW['D3'] == 'b'
TY1 = 635 if TANG_END else 663

d.add_source('taipingyulan124_ws', 'Taiping yulan (太平御览), ch. 124, quoting Cui Hong, Shiliuguo chunqiu (十六国春秋), Record of Former Liang (前凉录), read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/太平御覽/0124', '2026-11-09',
             'Zhang Shi made governor and Duke of Xiping (314) and killed in 320; Zhang Mao made "Grand Preceptor, King of Liang" by Liu Yao (323); Zhang Jun styled Acting King of Liang; Zhang Zuo usurped the title and honoured his forebears as kings')
d.add_source('shiliuguo74_ws', 'Cui Hong, Shiliuguo chunqiu (十六国春秋, Siku edition), ch. 74, Former Liang: Zhang Xuanjing, read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/十六國春秋_(屠喬孫,_項琳,_四庫全書本)/卷074', '2026-11-09',
             'After Zhang Zuo was killed (355) the Heping era was abolished and the Jianxing count restored; the regent Zhang Guan styled Zhang Xuanjing King of Liang')
d.add_source('zhou2020', 'Zhou Weizhou (周伟洲), "吐谷浑晖华公主墓志与北朝北方民族关系", Minzu yanjiu (民族研究) 2020 no. 2, read as an open-access PDF extract',
             'https://mzyj.ajcass.com/Admin/UploadFile/Issue/sourkfuo.pdf', '2026-11-09',
             'The epitaph of Fulianchou\'s daughter (d. in Western Wei): her father, "Emperor Mingyuan", "modelled himself on the heavenly court and set up offices"')
d.add_source('beishi96_ws', 'Bei shi (北史), ch. 96, Tuyuhun, read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/北史_(四庫全書本)/卷096', '2026-11-09',
             'Tuyuhun, elder son of the Murong chief Shegui, was given 700 households and left after a quarrel over horses with his brother Murong Hui')

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(WEI, 'Cao Wei'), (SHU, 'Shu Han'), (WU, 'Eastern Wu'), (YAM, 'Yamato Kingship'),
               (TYH, 'Tuyuhun'), (HZ, 'Han-Zhao'), (CH, 'Cheng-Han'), (DAI, 'Dai (Sixteen Kingdoms)'),
               (FL, 'Former Liang'), (LZ, 'Later Zhao'), (FY, 'Former Yan'), (RW, 'Ran Wei')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
for pid in (WJ, EJ):
    d.set_polity(pid, source='enwiki', note_en='enwiki treats both Jin periods in one article, "Jin dynasty (266–420)"; Western and Eastern Jin are separate polities here (R3), so enwiki and wikidata stay empty (S91b rule).',
                 note_zh='英文维基以“晋朝（266—420）”一文兼述两晋；本库西晋、东晋为两个政权（R3），故enwiki与wikidata留空（S91b规则）。')
d.set_polity(CHC, source='enwiki', note_en='enwiki\'s article "Chouchi" covers all five Yang realms (296–mid-6th century), including Later Chouchi (P01362), so enwiki and wikidata stay empty (S91b rule).',
             note_zh='英文维基“仇池”一文兼述杨氏五国（296—6世纪中叶），含后仇池（P01362），故enwiki与wikidata留空（S91b规则）。')
d.add_name(WEI, 'official', 'Wei', '魏', start=220, end=266, source='enwiki', note_en='The state\'s own name; "Cao Wei" is the historians\' label', note_zh='国号为魏；“曹魏”为史家之称')
d.add_name(SHU, 'official', 'Han', '汉', start=221, end=263, source='enwiki;britannica',
           note_en='The state\'s own name, claiming the succession of the Han; "Shu" or "Shu Han" in historiography', note_zh='国号为汉，以继汉统自居；史家称蜀或蜀汉')
d.add_name(WU, 'official', 'Wu', '吴', start=222, end=280, source='enwiki', note_en='The state\'s own name; "Eastern Wu" and "Sun Wu" in historiography', note_zh='国号为吴；史家称东吴、孙吴')
d.add_name(WJ, 'official', 'Jin', '晋', start=266, end=316, source='enwiki', note_en='The dynasty\'s name; "Western Jin" is the historians\' label', note_zh='国号为晋；“西晋”为史家之称')
d.add_name(EJ, 'official', 'Jin', '晋', start=317, end=420, source='enwiki', note_en='The dynasty\'s name; "Eastern Jin" is the historians\' label', note_zh='国号为晋；“东晋”为史家之称')
d.add_name(LZ, 'official', 'Zhao', '赵', start=319, end=351, source='enwiki', note_en='The state\'s own name; "Later Zhao" distinguishes it from Liu Yao\'s Zhao', note_zh='国号为赵；“后赵”以别于刘曜之赵')
d.add_name(FY, 'official', 'Yan', '燕', start=337, end=370, source='enwiki', note_en='The state\'s own name; "Former Yan" in historiography', note_zh='国号为燕；史家称前燕')
d.add_name(RW, 'official', 'Wei', '魏', start=350, end=352, source='enwiki', note_en='The state\'s own name; "Ran Wei" in historiography', note_zh='国号为魏；史家称冉魏')
d.add_name(FL, 'official', 'Liang', '凉', start=354, end=355, source='enwiki;taipingyulan124_ws', note_en='Zhang Zuo\'s kingdom (354–355); otherwise the Zhangs ruled as Jin\'s dukes of Xiping', note_zh='张祚称凉王时之国号（354—355年）；此外张氏以晋西平公之号统治')
d.add_name(DAI, 'historiographic', 'Tuoba Dai', '拓跋代', source='enwiki', note_en='Historians\' label after the ruling house', note_zh='史家依其王室所称')
d.add_name(TYH, 'alternative', 'Azha', '阿柴', source='enwiki', note_en='Tibetan name (ʼA-zha); 阿柴虏 in Chinese sources', note_zh='藏文名称（ʼA-zha）；汉文史料称阿柴虏')
d.add_name(CHC, 'historiographic', 'Chouchi', '仇池', source='enwiki', note_en='Name of the whole Yang realm (296–mid-6th century); "Former Chouchi" for 296–371', note_zh='杨氏政权之总称（296—6世纪中叶）；296—371年称前仇池')

# ------------------------------------------------------------------ 2. spans
d.set_span(WEI, 1, source='enwiki;britannica',
           note_en='From Emperor Xian of Han\'s abdication to Cao Pi (10 December 220) to Cao Huan\'s abdication to Sima Yan (4 February 266). '
                   'Cao Cao\'s domain inside Eastern Han (Duke of Wei 213, King of Wei 216) is part of Eastern Han (P00147). '
                   'Evidence tier A (I4 v1.24): contemporary records throughout (the Sanguozhi draws on Wei court records).',
           note_zh='自东汉献帝禅位于曹丕（220年12月10日）起，至曹奂禅位于司马炎（266年2月4日）止。曹操在东汉内之封国（213年魏公、216年魏王）属东汉（P00147）。证据等级A（I4 v1.24）：全期有同时代记载（《三国志》本于魏廷档案）。')
d.set_span(SHU, 1, source='enwiki;britannica',
           note_en='From Liu Bei\'s enthronement as emperor of Han at Chengdu (221) to Liu Shan\'s surrender to the Wei armies of Deng Ai and Zhong Hui (263). '
                   'Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自刘备于成都即汉帝位（221年）起，至刘禅降于魏将邓艾、钟会（263年）止。证据等级A（I4 v1.24）：全期有同时代记载。')
d.set_span(WU, 1, source='enwiki;britannica',
           note_en='From 222, when Sun Quan, invested by Wei as King of Wu (221), broke with Wei and adopted his own era name after his victory at Xiaoting; '
                   'emperor from 229. Ends with Sun Hao\'s surrender to Jin (280). Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自222年起：孙权221年受魏封为吴王，夷陵之战后与魏决裂、自建年号；229年称帝。280年孙皓降晋而止。证据等级A（I4 v1.24）：全期有同时代记载。')
YAM_D1 = {'a': ('The Nihon shoki\'s reigns before Keitai are entered only where a contemporary record attests the ruler (v1.16 rules 2–3): the Five Kings of Wa of the Song shu (421–478) '
                'and Yūryaku (Bu; the Inariyama sword, 471). Legendary rulers, not entered, with their nominal reigns in the Nihon shoki (enwiki\'s list marks them legendary or presumed legendary): '
                'Jingū (regent, 201–269), Ōjin (270–310), Nintoku (313–399), Richū (400–405), Hanzei (406–411), Ingyō (411–453), Ankō (453–456), Seinei (480–484), Kenzō (485–487), '
                'Ninken (488–498), Buretsu (499–506), Ankan (531–536) and Senka (536–539). Traditional (nominal) start: 660 BCE (Jimmu\'s accession in the Nihon shoki; legendary). ',
                '《日本书纪》所载继体以前诸王，仅录有同时代记载者（v1.16第2—3条）：《宋书》倭五王（421—478年）及雄略（武；稻荷山铁剑，471年）。传说君主不录，其《日本书纪》名义在位年代如下（英文维基列表标为传说或推定传说）：'
                '神功（摄政，201—269年）、应神（270—310年）、仁德（313—399年）、履中（400—405年）、反正（406—411年）、允恭（411—453年）、安康（453—456年）、清宁（480—484年）、显宗（485—487年）、'
                '仁贤（488—498年）、武烈（499—506年）、安闲（531—536年）、宣化（536—539年）。传统（名义）起始：前660年（《日本书纪》神武即位；传说）。'),
          'b': ('Rulers from Ōjin follow the Nihon shoki\'s traditional dates (enwiki\'s list), all disputed; Jingū, a regent outside the official numbering, is not entered. ',
                '应神以下诸王依《日本书纪》传统纪年（英文维基列表），皆有争议；神功为官方世系之外之摄政，不录。'),
          'c': ('Rulers follow the Nihon shoki\'s traditional list and dates (enwiki), all disputed, with Jingū as regent. ', '诸王依《日本书纪》传统世系与纪年（英文维基），皆有争议；神功作摄政。')}[SW['D1']]
d.set_span(YAM, 1, start_precision='circa', source='enwiki;britannica',
           note_en='Counted from the first great keyhole tombs in the Makimuku district (c. 250), the usual start of the Yamato kingship (enwiki; Britannica: tombs clustered in the Shiki area of Yamato, '
                   'whose rulers held sway over an expanding part of the archipelago); kept under I4 v1.16 rule 1 because archaeology shows the polity. Himiko\'s Yamatai (envoys to Wei 239–266) is a G1 candidate '
                   '(S86 C051): if it lay in Kinai it may be the same polity, to be settled there. ' + YAM_D1[0] +
                   'Ends 701: the Taihō Code and the state name Nihon mark the ritsuryō state (R1). Evidence tier A (I4 v1.24): first contemporary records are the Gwanggaeto stele (Wa campaigns 391–404) '
                   'and the Song shu (421).',
           note_zh='自缠向地区最早之大型前方后圆坟（约250年）起算，为大和王权之通常起点（英文维基；大英百科：古坟集中于大和磯城一带，其统治者势力遍及列岛日广之区域）；依I4 v1.16第1条保留，因考古可证其存在。'
                   '卑弥呼之邪马台国（239—266年遣使魏晋）为G1候选（S86 C051）：若在畿内，或即同一政权，届时再定。' + YAM_D1[1] +
                   '止于701年：《大宝律令》与“日本”国号标志律令国家（R1）。证据等级A（I4 v1.24）：最早同时代记载为广开土王碑（倭兵391—404年）与《宋书》（421年）。')
d.set_span(WJ, 1, source='enwiki;britannica;seshat',
           note_en='From Sima Yan\'s enthronement (February 266; Britannica 265/266) to Emperor Min\'s surrender of Chang\'an to Han-Zhao (December 316). Reunified China with the conquest of Wu (280). '
                   'Cliopatria\'s "Western Jin" entity runs to 425 and includes Eastern Jin. Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自司马炎即位（266年2月；大英百科作265/266年）起，至晋愍帝以长安降汉赵（316年12月）止。280年灭吴统一。Cliopatria之“西晋”实体延至425年，包括东晋。证据等级A（I4 v1.24）：全期有同时代记载。')
d.set_span(EJ, 1, source='enwiki;britannica',
           note_en='From Sima Rui\'s proclamation as King of Jin at Jiankang (317; emperor 318) to Emperor Gong\'s abdication to Liu Yu (420): a re-foundation after the loss of the northern core (R3). '
                   'Huan Xuan\'s Chu (1 January–25 June 404) lasted about five months, under a year, so it is no gap (§3.3a); it is recorded in exclusions.csv (I3). '
                   'Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自司马睿于建康称晋王（317年；318年称帝）起，至晋恭帝禅位于刘裕（420年）止：失北方核心后之重建（R3）。桓玄之楚（404年1月1日—6月25日）约五月，不足一年，不构成中断（§3.3a）；另见exclusions.csv（I3）。证据等级A（I4 v1.24）：全期有同时代记载。')
d.set_span(HZ, 1, source='enwiki;cliopatria',
           note_en='From Liu Yuan\'s proclamation as King of Han at Zuoguo (late 304; emperor 308) to the fall of Shanggui, where Crown Prince Liu Xi held out after Liu Yao\'s capture (21 January 329). '
                   'The state was Han to 319 and Zhao from 319, one continuous state (enwiki). Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自刘渊于左国城称汉王（304年末）起，至刘曜被擒（329年1月21日）后太子刘熙所守之上邽陷落止。国号319年前为汉、其后为赵，为一连续国家（英文维基）。证据等级A（I4 v1.24）：全期有同时代记载。')
d.set_span(CH, 1, source='enwiki;cliopatria',
           note_en='From Li Xiong\'s proclamation as King of Chengdu (304; emperor 306) to Huan Wen\'s capture of Chengdu (347); the name changed from Cheng to Han under Li Shou (338). '
                   'Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自李雄称成都王（304年；306年称帝）起，至桓温攻克成都（347年）止；李寿时（338年）改国号成为汉。证据等级A（I4 v1.24）：全期有同时代记载。')
d.set_span(DAI, 1, source='enwiki',
           note_en='From Tuoba Yilu\'s investiture as Duke of Dai by Western Jin (310; Prince of Dai 315) to Former Qin\'s conquest (376); Tuoba chieftains led the confederation from the 3rd century. '
                   'Nominal submission to Jin, Later Zhao, Former Yan and Former Qin left its own succession and army (I1 not breached). Restored as Northern Wei (386). '
                   'Evidence tier A (I4 v1.24): contemporary records (Jin shu, Wei shu). Only Wikipedia was read for this record (no Cliopatria polygon).',
           note_zh='自拓跋猗卢受西晋封为代公（310年；315年进代王）起，至前秦攻灭（376年）止；拓跋首领自3世纪起领导部落联盟。名义上先后臣服晋、后赵、前燕、前秦，自主继承与军队（未违I1）。386年复国为北魏。证据等级A（I4 v1.24）：有同时代记载（《晋书》《魏书》）。此记载仅据维基百科（Cliopatria无多边形）。')
d.set_span(FL, 1, source='enwiki;taipingyulan124_ws',
           note_en='Counted from the fall of the Western Jin court at Chang\'an (December 316): Zhang Shi, governor of Liang and Duke of Xiping since 314, kept Emperor Min\'s Jianxing era instead of '
                   'Eastern Jin\'s (318), so Jin authority no longer reached Liang (I1; nominal submission to Eastern Jin, Han-Zhao, Later Zhao and Former Qin is not a gap). '
                   'Other conventions: 318 (Chinese works: the refusal of the Taixing era), 320 (enwiki: Zhang Mao\'s general amnesty). Nominal start: 301 (Zhang Gui made governor of Liang; a Jin official). '
                   'Ends with Zhang Tianxi\'s surrender to Former Qin (376). Evidence tier A (I4 v1.24): contemporary records.',
           note_zh='自西晋长安朝廷覆亡（316年12月）起算：张寔自314年为凉州刺史、西平公，318年不奉东晋年号而仍用愍帝建兴年号，晋之权力已不及凉州（I1；名义上臣服东晋、汉赵、后赵、前秦不构成中断）。'
                   '其他说法：318年（中文著作：不奉太兴年号）、320年（英文维基：张茂大赦）。名义起始：301年（张轨出任凉州刺史，为晋官）。376年张天锡降前秦而止。证据等级A（I4 v1.24）：有同时代记载。')
d.set_span(LZ, 1, source='enwiki;cliopatria',
           note_en='From Shi Le\'s proclamation as King of Zhao at Xiangguo (319) to the death of Shi Zhi at Xiangguo (351), after Ran Min had seized Ye and founded Ran Wei (350). '
                   'Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自石勒于襄国称赵王（319年）起，至石祇死于襄国（351年）止；其前冉闵已据邺建冉魏（350年）。证据等级A（I4 v1.24）：全期有同时代记载。')
d.set_span(FY, 1, source='enwiki;cliopatria',
           note_en='From Murong Huang\'s proclamation as Prince of Yan (23 November 337) to the fall of Ye to Former Qin (11 December 370). The Murong chiefs had ruled Liaodong as Jin\'s dukes before 337 '
                   '(Murong Hui, Duke of Liaodong). Evidence tier A (I4 v1.24): contemporary records throughout.',
           note_zh='自慕容皝称燕王（337年11月23日）起，至邺城为前秦攻陷（370年12月11日）止。337年以前慕容部首领以晋辽东公之号统治辽东（慕容廆）。证据等级A（I4 v1.24）：全期有同时代记载。')
d.set_span(RW, 1, source='enwiki',
           note_en='From Ran Min\'s killing of Shi Jian and proclamation as emperor at Ye (350) to his capture by Former Yan at Liantai and the surrender of Ye by Crown Prince Ran Zhi (352). '
                   'Evidence tier A (I4 v1.24): contemporary records. Only Wikipedia was read for this record.',
           note_zh='自冉闵杀石鉴于邺称帝（350年）起，至廉台为前燕所擒、太子冉智以邺降（352年）止。证据等级A（I4 v1.24）：有同时代记载。此记载仅据维基百科。')
d.set_span(CHC, 1, source='enwiki',
           note_en='From Yang Maosou\'s return to Chouchi with 4,000 households, styling himself General Who Supports the State and Worthy King of the Right (296; Zizhi tongjian ch. 82, as quoted in enwiki), '
                   'to Former Qin\'s conquest and the capture of Yang Cuan (371). Earlier Yang chiefs at Chouchi (from Yang Teng, late 2nd century) led a Di tribe, not a state. '
                   'Restored as Later Chouchi (385, P01362). Evidence tier A (I4 v1.24): contemporary records (Song shu, Wei shu). Only Wikipedia was read for this record.',
           note_zh='自杨茂搜率四千家还保仇池，自号辅国将军、右贤王（296年；《资治通鉴》卷八十二，据英文维基所引）起，至前秦攻灭、俘杨篡（371年）止。此前仇池杨氏首领（自2世纪末杨腾起）领氐人部落，非国家。385年复国为后仇池（P01362）。证据等级A（I4 v1.24）：有同时代记载（《宋书》《魏书》）。此记载仅据维基百科。')
TY_END_EN = ('Ends 663: Tibet routed the Tuyuhun and Murong Nuohebo fled with Princess Honghua and a few thousand tents to Tang\'s Liangzhou; Tibet held the country (enwiki; Britannica: the state '
             'lasted more than three centuries). Tang\'s attempt to restore it failed at Dafeichuan (670). Nuohebo kept the khan title as a Tang prefect until his death (688).') if not TANG_END else (
             'Ends 635 (I2 T2): Tang conquered the country and installed the khagans Murong Shun and Murong Nuohebo, supporting them with its troops. Nominally continued until 663, when Tibet '
             'took the country and Nuohebo fled to Tang (enwiki).')
TY_END_ZH = ('663年止：吐蕃大破吐谷浑，慕容诺曷钵与弘化公主率数千帐奔唐凉州；其地为吐蕃所有（英文维基；大英百科：其国延续三百余年）。670年唐欲复其国，败于大非川。诺曷钵以唐刺史身份保留可汗之号至卒（688年）。') if not TANG_END else (
             '635年止（I2 T2）：唐攻灭其国，立慕容顺、慕容诺曷钵为可汗，并以兵力扶持。名义上延续至663年，是年吐蕃取其地，诺曷钵奔唐（英文维基）。')
TY_START_EN = ('From Murong Tuyuhun\'s departure from the Murong with 700 households (c. 284; Bei shi ch. 96), who settled among the Qiang south of the Kokonor; his grandson Yeyan named the people and state after him (329). '
               'Evidence tier A (I4 v1.24): contemporary records (Jin shu, Song shu). ')
TY_START_ZH = '自慕容吐谷浑率七百户别慕容部西迁（约284年；《北史》卷九十六）、居青海湖南羌人之地起；其孙叶延以其名为族名国号（329年）。证据等级A（I4 v1.24）：有同时代记载（《晋书》《宋书》）。'
if GAP:
    d.add_gap(TYH, last_year=609, resume_year=618, source='enwiki;britannica',
              reason_en='Sui conquest: Fuyun lived among the Dangxiang and Sui ruled Tuyuhun as four commanderies',
              note_en='After a gap (609–618: Emperor Yang of Sui conquered the country, set up the Xihai, Heyuan, Shanshan and Qiemo commanderies and settled convicts there, while Fuyun lived as a guest '
                      'among the Dangxiang with a few thousand horsemen), Fuyun recovered the Tuyuhun lands as Sui collapsed; Tang\'s Gaozu (618–626) treated with him as their ruler. The same khagan '
                      'and title returned, so the polity continues (§3.3). ' + TY_END_EN,
              note_zh='经中断（609—618年：隋炀帝攻取其地，置西海、河源、鄯善、且末四郡，徙罪人实之；伏允率数千骑客居党项）后，伏允乘隋乱复其故地；唐高祖（618—626年）以其为君主交涉。同一可汗与名号复归，故政权延续（§3.3）。' + TY_END_ZH)
    d.set_span(TYH, 1, start_precision='circa', certainty='disputed', source='enwiki;beishi96_ws',
               note_en=TY_START_EN + 'Interrupted 609 by the Sui conquest (see the next span).', note_zh=TY_START_ZH + '609年因隋攻取而中断（见下一时段）。')
    d.set_span(TYH, 2, start_precision='circa', end=TY1, source='enwiki;britannica')
else:
    d.set_span(TYH, 1, end=TY1, start_precision='circa', certainty='disputed', source='enwiki;beishi96_ws;britannica',
               note_en=TY_START_EN + 'Sui\'s conquest (609) drove Fuyun into the mountains among the Dangxiang until Sui\'s collapse; read here as no break, since his khanate survived. ' + TY_END_EN,
               note_zh=TY_START_ZH + '隋攻取其地（609年）后伏允避居党项山中至隋亡；此处视为未中断，因其可汗政权仍存。' + TY_END_ZH)

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
PH[WEI] = d.rephase(WEI, [
    P(220, 239, 'Reigns of Cao Pi and Cao Rui', '文帝、明帝时期',
      'From Cao Pi\'s enthronement (220): the nine-rank system, wars with Wu and Shu, Zhuge Liang\'s northern expeditions repelled (228–234) and Liaodong conquered (238), until Cao Rui\'s death (239).',
      '自曹丕即位（220年）起：行九品中正制，与吴、蜀交战，击退诸葛亮北伐（228—234年），平辽东（238年），至明帝崩（239年）。'),
    P(239, 249, 'Regency of Cao Shuang', '曹爽辅政',
      'From the accession of the boy emperor Cao Fang (239) under the regents Cao Shuang and Sima Yi: Goguryeo\'s Hwando sacked (244), Cao Shuang\'s failed Shu campaign (244), until the incident at the Gaoping Tombs (249).',
      '自少帝曹芳即位（239年）、曹爽与司马懿辅政起：攻破高句丽丸都（244年），曹爽伐蜀无功（244年），至高平陵之变（249年）。'),
    P(249, 266, 'Sima ascendancy', '司马氏专政',
      'From Sima Yi\'s coup at the Gaoping Tombs (249), after which the Sima ruled through the Cao emperors: the Shouchun revolts (251–258), Cao Mao killed (260) and Shu conquered (263), until the abdication to Jin (266).',
      '自司马懿发动高平陵之变（249年）、司马氏挟曹氏皇帝执政起：淮南三叛（251—258年），曹髦被弑（260年），灭蜀（263年），至禅位于晋（266年）。')], source=W)
PH[SHU] = d.rephase(SHU, [
    P(221, 234, 'Liu Bei and Zhuge Liang', '刘备与诸葛亮时期',
      'From Liu Bei\'s enthronement (221): defeat by Wu at Xiaoting (222), Zhuge Liang\'s regency for Liu Shan (223), the southern campaign (225) and the northern expeditions (228–234), until Zhuge Liang\'s death (234).',
      '自刘备称帝（221年）起：夷陵败于吴（222年），诸葛亮辅刘禅（223年），南征（225年），北伐（228—234年），至诸葛亮卒（234年）。'),
    P(234, 263, 'From the death of Zhuge Liang', '诸葛亮卒后',
      'From Zhuge Liang\'s death (234): the administrations of Jiang Wan and Fei Yi, Jiang Wei\'s northern campaigns (247–262) and the eunuch Huang Hao\'s influence, until the Wei conquest (263).',
      '自诸葛亮卒（234年）起：蒋琬、费祎秉政，姜维北伐（247—262年），宦官黄皓用事，至魏灭蜀（263年）。')], source=W)
PH[WU] = d.rephase(WU, [
    P(222, 252, 'Reign of Sun Quan', '孙权时期',
      'From the break with Wei after Xiaoting (222): Sun Quan emperor and the court at Jianye (229), expeditions to Yizhou (230) and Liaodong (233), and the succession dispute of the two palaces (241–250), until his death (252).',
      '自夷陵之战后与魏决裂（222年）起：孙权称帝、都建业（229年），遣军至夷洲（230年）与辽东（233年），二宫之争（241—250年），至孙权卒（252年）。'),
    P(252, 264, 'Regencies and Sun Xiu', '权臣辅政与景帝时期',
      'From Sun Liang\'s accession (252) under the regents Zhuge Ke, Sun Jun and Sun Lin, Sun Lin\'s deposition of Sun Liang (258) and Sun Xiu\'s reign, until Sun Hao\'s accession (264).',
      '自孙亮即位（252年）、诸葛恪、孙峻、孙綝相继辅政起：孙綝废孙亮（258年），孙休在位，至孙皓即位（264年）。'),
    P(264, 280, 'Reign of Sun Hao', '孙皓时期',
      'From Sun Hao\'s accession (264): the court at Wuchang (265–266), purges of officials, until Jin\'s six-pronged invasion and his surrender at Jianye (280).',
      '自孙皓即位（264年）起：迁都武昌（265—266年），诛戮大臣，至晋六路伐吴、孙皓于建业出降（280年）。')], source=W)
PH[YAM] = d.rephase(YAM, [
    P(250, 391, 'Early Kofun period', '古坟时代前期',
      'Long phase: no datable turning point before the first Wa campaigns on the continent. From the first great keyhole tombs at Makimuku (c. 250): the tomb culture spread from Kyushu to the Kanto, until the Wa campaigns in Korea recorded from 391.',
      '长阶段：首次见于记载之渡海作战以前无可确定年代之转折。自缠向最早之大型前方后圆坟（约250年）起：古坟文化自九州扩及关东，至391年起见于记载之倭兵渡海作战。'),
    P(391, 507, 'Five kings of Wa', '倭五王时期',
      'From the Wa campaigns in Korea recorded on the Gwanggaeto stele (391–404): the giant tombs of Kawachi and Izumi and embassies of the five kings to the Southern courts (413–478), until Keitai\'s accession (507).',
      '自广开土王碑所记倭兵渡海作战（391—404年）起：河内、和泉之巨大古坟，倭五王遣使南朝（413—478年），至继体即位（507年）。'),
    P(507, 587, 'From Keitai\'s accession', '继体即位以后',
      'From Keitai\'s accession (507), a new line from Koshi: the Iwai rebellion (527), Buddhism from Baekje (538 or 552) and the loss of the Gaya foothold (562), until the Soga–Mononobe war (587).',
      '自继体即位（507年，出自越国之新王系）起：磐井之乱（527年），佛教自百济传入（538或552年），失伽倻据点（562年），至苏我、物部之战（587年）。'),
    P(587, 645, 'Soga ascendancy', '苏我氏专权时期',
      'From the Soga victory over the Mononobe (587): Suiko and Prince Shōtoku, the twelve cap ranks (603) and Seventeen-Article Constitution (604), embassies to Sui, until the Isshi incident (645).',
      '自苏我氏胜物部氏（587年）起：推古天皇与圣德太子，冠位十二阶（603年）与十七条宪法（604年），遣隋使，至乙巳之变（645年）。'),
    P(645, 672, 'Taika reforms', '大化改新时期',
      'From the Isshi incident (645): the Taika reform edicts (646), the court at Naniwa, defeat at Baekgang (663) and the Ōmi court (667), until the Jinshin War (672).',
      '自乙巳之变（645年）起：大化改新诏（646年），都难波，白村江之败（663年），迁都近江（667年），至壬申之乱（672年）。'),
    P(672, 701, 'Tenmu and Jitō', '天武、持统时期',
      'From Ōama\'s victory in the Jinshin War (672): the title tennō, the Asuka Kiyomihara code (689) and Fujiwara-kyō (694), until the Taihō Code (701).',
      '自大海人皇子于壬申之乱获胜（672年）起：天皇称号，飞鸟净御原令（689年），藤原京（694年），至《大宝律令》（701年）。')], source=W)
PH[WJ] = d.rephase(WJ, [
    P(266, 280, 'From the founding of Jin', '晋朝建立以后',
      'From Sima Yan\'s enthronement (266): the Taishi code (268) and preparations against Wu, until the conquest of Wu (280).',
      '自司马炎即位（266年）起：颁《泰始律》（268年），筹备伐吴，至灭吴（280年）。'),
    P(280, 291, 'Taikang era', '太康时期',
      'From the reunification of China (280): demobilisation of the provincial armies, the land and household rules, until Empress Jia\'s coup against the regent Yang Jun (291).',
      '自统一全国（280年）起：罢州郡兵，行占田课田制，至贾后诛杀辅政杨骏（291年）。'),
    P(291, 306, 'War of the Eight Princes', '八王之乱',
      'From Empress Jia\'s coup (291): her rule over Emperor Hui, Sima Lun\'s usurpation (301) and the princes\' civil wars, until Sima Yue\'s victory (306).',
      '自贾后政变（291年）起：贾后挟惠帝专权，司马伦篡位（301年），诸王混战，至司马越获胜（306年）。'),
    P(306, 316, 'Fall of the Western Jin', '西晋覆亡',
      'From Sima Yue\'s control of the court (306): the Han-Zhao offensives, the sack of Luoyang (311) and the last court at Chang\'an (313), until its surrender (316).',
      '自司马越掌控朝政（306年）起：汉赵进攻，洛阳陷落（311年），愍帝立于长安（313年），至长安投降（316年）。')], source=W)
TYH_PH = [
    P(284, 329, 'Founding chiefs', '建国首领',
      'From Murong Tuyuhun\'s migration from Liaodong to the Kokonor (c. 284): the Qiang subdued under him and his son Tuyan, until Yeyan\'s accession (329).',
      '自慕容吐谷浑自辽东西迁至青海（约284年）起：其与子吐延时降服羌人，至叶延即位（329年）。'),
    P(329, 431, 'From Yeyan\'s accession', '叶延即位以后',
      'From Yeyan\'s accession (329), who named the state after his grandfather and set up Chinese-style offices: wars with Western Qin, until Mugui captured the Xia ruler Helian Ding (431).',
      '自叶延即位（329年）、以祖名为国号、置汉式官职起：与西秦交战，至慕璝俘夏主赫连定（431年）。'),
    P(431, 540, 'Henan kingdom', '河南国时期',
      'From the capture of Helian Ding (431): titled Henan King by the Song and Wei courts, Northern Wei invasions (445) and Muliyan\'s flight to Khotan, Fulianchou\'s expansion to Shanshan and Qiemo, until Kualu took the title khagan (540).',
      '自俘赫连定（431年）起：受宋、魏封为河南王，北魏来伐（445年）、慕利延西走于阗，伏连筹西拓鄯善、且末，至夸吕称可汗（540年）。'),
    P(540, 609, 'Khaganate of Kualu', '夸吕可汗时期',
      'From Kualu\'s assumption of the title khagan (540) with his capital at Fuqi: wars with Western Wei, Northern Zhou and Sui, until the Sui conquest (609).',
      '自夸吕称可汗（540年）、都伏俟城起：与西魏、北周、隋交战，至隋攻取其地（609年）。')]
if GAP:
    TYH_PH.append(P(618, 635, 'Restoration under Fuyun', '伏允复国',
                    'After the Sui gap, from Fuyun\'s recovery of the country as Sui collapsed (c. 618): raids on the Tang frontier, until Emperor Taizong\'s conquest (635).',
                    '隋代中断后，自伏允乘隋亡复国（约618年）起：侵扰唐边，至唐太宗攻灭（635年）。'))
else:
    TYH_PH.append(P(609, 635, 'Sui conquest and recovery', '隋之攻取与复国',
                    'From the Sui conquest (609), when Fuyun fled into the mountains among the Dangxiang: the country recovered as Sui collapsed, until Emperor Taizong\'s conquest (635).',
                    '自隋攻取其地（609年）、伏允逃入党项山中起：乘隋亡复国，至唐太宗攻灭（635年）。'))
if not TANG_END:
    TYH_PH.append(P(635, 663, 'Tang vassalage', '唐属国时期',
                    'From Tang\'s conquest and the installation of Murong Shun and then Nuohebo (635): Princess Honghua married to Nuohebo (640), until the Tibetan conquest (663).',
                    '自唐攻灭并立慕容顺、继立诺曷钵（635年）起：弘化公主下嫁诺曷钵（640年），至吐蕃攻灭（663年）。'))
PH[TYH] = d.rephase(TYH, TYH_PH, source=W)
PH[CHC] = d.rephase(CHC, [
    P(296, 322, 'Worthy kings', '贤王时期',
      'From Yang Maosou\'s return to Chouchi (296) as Worthy King of the Right, and Yang Nandi\'s joint rule with his brother Jiantou (317), until Han-Zhao\'s invasion reduced Nandi to a duke (322).',
      '自杨茂搜以右贤王之号还保仇池（296年）、杨难敌与弟坚头分治（317年）起，至汉赵来伐、难敌降为公（322年）。'),
    P(322, 371, 'Dukes of Chouchi', '仇池公时期',
      'From Han-Zhao\'s invasion (322), after which the Yang ruled as dukes of Chouchi between Cheng-Han, the Zhaos, Jin and Former Qin, with repeated coups in the house (334, 355, 356), until Former Qin\'s conquest (371).',
      '自汉赵来伐（322年）、杨氏此后以仇池公之号周旋于成汉、二赵、晋与前秦之间起：家族内屡有篡夺（334、355、356年），至前秦攻灭（371年）。')], source=W)
PH[HZ] = d.rephase(HZ, [
    P(304, 318, 'Han under Liu Yuan and Liu Cong', '刘渊、刘聪之汉',
      'From Liu Yuan\'s proclamation as King of Han (304; emperor 308): the court at Pingyang (309), the sack of Luoyang (311) and the capture of Chang\'an (316), until Jin Zhun\'s coup (318).',
      '自刘渊称汉王（304年；308年称帝）起：都平阳（309年），陷洛阳（311年），破长安（316年），至靳准之乱（318年）。'),
    P(318, 329, 'Zhao under Liu Yao', '刘曜之赵',
      'From Jin Zhun\'s massacre of the Liu house and Liu Yao\'s accession (318): the capital at Chang\'an and the name Zhao (319), with the east lost to Shi Le, until Liu Yao\'s defeat at Luoyang and the fall of Shanggui (329).',
      '自靳准屠刘氏、刘曜即位（318年）起：都长安、改国号赵（319年），东部为石勒所据，至刘曜洛阳兵败、上邽陷落（329年）。')], source=W)
PH[CH] = d.rephase(CH, [
    P(304, 334, 'Reign of Li Xiong', '李雄时期',
      'From Li Xiong\'s proclamation as King of Chengdu (304; emperor 306), with the Daoist Fan Changsheng as chancellor: Hanzhong and Ningzhou taken, light taxes, until Li Xiong\'s death (334).',
      '自李雄称成都王（304年；306年称帝）、以道士范长生为丞相起：取汉中与宁州，轻徭薄赋，至李雄卒（334年）。'),
    P(334, 347, 'Succession struggles', '争位时期',
      'From Li Ban\'s accession and murder (334): Li Qi\'s reign, Li Shou\'s coup and the name Han (338) and Li Shi\'s misrule, until Huan Wen took Chengdu (347).',
      '自李班即位被杀（334年）起：李期在位，李寿政变、改国号汉（338年），李势失政，至桓温攻克成都（347年）。')], source=W)
PH[DAI] = d.rephase(DAI, [
    P(310, 338, 'Dukedom and succession crises', '代公与争位时期',
      'From Tuoba Yilu\'s investiture as Duke of Dai (310; Prince 315): his murder by his son (316), Lady Qi\'s regency and the alternating reigns of Hena and Yihuai, until Shiyijian\'s accession (338).',
      '自拓跋猗卢受封代公（310年；315年进代王）起：为其子所杀（316年），祁氏摄政，纥那、翳槐交替在位，至什翼犍即位（338年）。'),
    P(338, 376, 'Reign of Shiyijian', '什翼犍时期',
      'From Shiyijian\'s accession (338): offices and laws set up (338), the capital at Shengle (340), marriage alliance with Former Yan, until Former Qin\'s conquest (376).',
      '自什翼犍即位（338年）起：置百官、定法令（338年），都盛乐（340年），与前燕联姻，至前秦攻灭（376年）。')], source=W)
PH[FL] = d.rephase(FL, [
    P(317, 346, 'Zhang Shi to Zhang Jun', '张寔至张骏',
      'From the fall of the Jin court at Chang\'an (317): Zhang Mao\'s submission to Han-Zhao (323), Zhang Jun\'s Gaochang commandery (327) and conquests in the Western Regions, until his death (346).',
      '自长安晋廷覆亡（317年）起：张茂臣服汉赵（323年），张骏置高昌郡（327年）并经略西域，至张骏卒（346年）。'),
    P(346, 363, 'Zhang Chonghua to Zhang Xuanjing', '张重华至张玄靓',
      'From Zhang Chonghua\'s accession (346): Later Zhao\'s attacks repelled (347–349), Zhang Zuo\'s usurpation and kingdom (353–355), and the regency for Zhang Xuanjing, until Zhang Tianxi\'s coup (363).',
      '自张重华即位（346年）起：击退后赵（347—349年），张祚篡位称王（353—355年），张玄靓时权臣辅政，至张天锡政变（363年）。'),
    P(363, 376, 'Reign of Zhang Tianxi', '张天锡时期',
      'From Zhang Tianxi\'s coup (363): vassal of both Jin and Former Qin, until Former Qin\'s invasion and his surrender at Guzang (376).',
      '自张天锡政变（363年）起：同时称藩于晋与前秦，至前秦来伐、张天锡于姑臧出降（376年）。')], source=W)
PH[EJ] = d.rephase(EJ, [
    P(317, 328, 'Founding at Jiankang', '建康立国',
      'From Sima Rui\'s proclamation at Jiankang (317), with Wang Dao and the northern émigré clans: Wang Dun\'s rebellions (322, 324) and Su Jun\'s rebellion, until its suppression (328).',
      '自司马睿于建康称王（317年）、依王导及南渡士族起：王敦之乱（322、324年），苏峻之乱，至平定（328年）。'),
    P(328, 347, 'Aristocratic regencies', '门阀辅政时期',
      'From the end of Su Jun\'s rebellion (328): the Yu and Wang clans in power under Emperors Cheng and Kang, until Huan Wen\'s conquest of Cheng-Han (347).',
      '自苏峻之乱平定（328年）起：成帝、康帝时庾、王二氏执政，至桓温灭成汉（347年）。'),
    P(347, 373, 'Huan Wen\'s ascendancy', '桓温专权时期',
      'From the conquest of Sichuan (347): Huan Wen\'s northern expeditions (354, 356, 369), his deposition of Emperor Fei (371), until his death (373).',
      '自收复蜀地（347年）起：桓温北伐（354、356、369年），废海西公（371年），至桓温卒（373年）。'),
    P(373, 383, 'Administration of Xie An', '谢安执政时期',
      'From Huan Wen\'s death (373): Xie An\'s government and the Beifu army; Sichuan lost to Former Qin (373), until the Battle of the Fei River (383).',
      '自桓温卒（373年）起：谢安执政、组建北府兵；蜀地为前秦所夺（373年），至淝水之战（383年）。'),
    P(383, 404, 'From the Battle of the Fei River', '淝水之战以后',
      'From the victory at the Fei River (383): lands south of the Yellow River recovered, then Sima Daozi\'s regime, Sun En\'s rebellion (399–402) and Huan Xuan\'s usurpation (403–404).',
      '自淝水之战获胜（383年）起：收复黄河以南，继以司马道子专政、孙恩之乱（399—402年）、桓玄篡位（403—404年）。'),
    P(404, 420, 'Ascendancy of Liu Yu', '刘裕专权时期',
      'From Liu Yu\'s rising against Huan Xuan (404), after which he ruled in the emperor\'s name: Southern Yan (410) and Later Qin (417) conquered, until Emperor Gong\'s abdication (420).',
      '自刘裕起兵讨桓玄（404年）、此后以帝之名执政起：灭南燕（410年）、后秦（417年），至恭帝禅位（420年）。')], source=W)
PH[LZ] = d.rephase(LZ, [
    P(319, 333, 'Reign of Shi Le', '石勒时期',
      'From Shi Le\'s proclamation as King of Zhao (319): Han-Zhao destroyed (329), Heavenly King and emperor (330), until his death (333).',
      '自石勒称赵王（319年）起：灭汉赵（329年），称天王、称帝（330年），至石勒卒（333年）。'),
    P(333, 349, 'Reign of Shi Hu', '石虎时期',
      'From Shi Hu\'s seizure of power under Shi Hong (333; Heavenly King 334): the capital at Ye (335), wars with Former Yan and great building projects, until his death (349).',
      '自石虎挟石弘专权（333年；334年称天王）起：迁都邺（335年），与前燕交战，大兴土木，至石虎卒（349年）。'),
    P(349, 351, 'Succession war', '争位之乱',
      'Short phase: a civil war that ended the state. From Shi Hu\'s death (349): four emperors in a year, Ran Min\'s seizure of Ye (350), until Shi Zhi\'s death at Xiangguo (351).',
      '短阶段：终结国家之内战。自石虎卒（349年）起：一年四帝，冉闵据邺（350年），至石祇死于襄国（351年）。')], source=W)
PH[FY] = d.rephase(FY, [
    P(337, 348, 'Reign of Murong Huang', '慕容皝时期',
      'From Murong Huang\'s proclamation as Prince of Yan (337): the capital at Longcheng (342), Goguryeo\'s Hwando sacked (342) and the Yuwen destroyed (344), until his death (348).',
      '自慕容皝称燕王（337年）起：迁都龙城（342年），攻破高句丽丸都（342年），灭宇文部（344年），至慕容皝卒（348年）。'),
    P(348, 360, 'Reign of Murong Jun', '慕容儁时期',
      'From Murong Jun\'s accession (348): Ji taken (350), Ran Min captured at Liantai (352), emperor (353) and the capital at Ye (357), until his death (360).',
      '自慕容儁即位（348年）起：取蓟（350年），廉台擒冉闵（352年），称帝（353年），迁都邺（357年），至慕容儁卒（360年）。'),
    P(360, 370, 'Reign of Murong Wei', '慕容暐时期',
      'From Murong Wei\'s accession (360) under the regent Murong Ke: Luoyang taken (365), Huan Wen defeated at Fangtou (369), until Former Qin\'s conquest (370).',
      '自慕容暐即位（360年）、慕容恪辅政起：取洛阳（365年），枋头败桓温（369年），至前秦攻灭（370年）。')], source=W)
PH[RW] = d.rephase(RW, [P(350, 352, 'Reign of Ran Min', '冉闵时期',
    'The whole polity. From Ran Min\'s proclamation at Ye (350) and his massacre of the Jie: war with Shi Zhi and the Xianbei, until his capture at Liantai and the surrender of Ye (352).',
    '政权全期。自冉闵于邺称帝（350年）、屠戮羯人起：与石祇及鲜卑交战，至廉台被擒、邺城投降（352年）。')], source=W)

# ------------------------------------------------------------------ 4. RULERS (enwiki state articles and lists; Chinese primary texts via Wikisource extracts; Taiping yulan / Shiliuguo chunqiu for Former Liang)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', 'enwiki'), **f)
def add(pid, en, zh, s='', e='', title='title.emperor', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src='enwiki'):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src='enwiki'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
def ren(rid, src='enwiki', why='enwiki ruler list', **f):
    d.rename_ruler(rid, source=src, reason=why, **f)
def split(rid, at, title2, en1='', zh1='', en2='', zh2='', src='enwiki', start2=None):
    """Second tenure or title of the same person: end the row at `at`, add a row from `start2` (default `at`) with title2."""
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    end0, ep0 = r['end'], r['end_precision']
    d.set_ruler(rid, end=at, source=src, reason='title or tenure changes (A.2: one row per title and continuous tenure)')
    if en1:
        note(rid, en1, zh1, src)
    return add(r['polity_id'], r['name_en'], r['name_zh'], start2 if start2 is not None else at, end0, title=title2, ep=ep0,
               alt_en=r['alt_name_en'], alt_zh=r['alt_name_zh'], nen=en2, nzh=zh2, src=src)
for tid, en, zh, g, nen, nzh in [
        ('title.taifu', 'Grand Tutor', '太傅', 'n', '', ''),
        ('title.dasima', 'Grand Marshal', '大司马', 'n', '', ''),
        ('title.empress_consort', 'Empress', '皇后', 'f', 'Consort of an emperor', '皇帝之正妻'),
        ('title.okimi', 'Ōkimi', '大王', 'm', 'Great King of Yamato, the title before tennō (Inariyama sword: 大王); kept untranslated (A.4)', '大和之王号，天皇称号以前所用（稻荷山铁剑铭：大王）；保留原称（A.4）'),
        ('title.okimi_f', 'Ōkimi', '大王', 'f', 'Female Great King of Yamato before the title tennō; kept untranslated (A.4)', '天皇称号以前大和之女王号；保留原称（A.4）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender=g, note_en=nen, note_zh=nzh, source='enwiki')

# Wei: five emperors confirmed; regents and the Sima effective rulers added
for rid in ('R003332', 'R003333', 'R003334', 'R003335', 'R003336'):
    R(rid, source='enwiki;britannica')
note('R003334', 'Deposed by Sima Shi (254) and made Prince of Qi', '254年为司马师所废，降为齐王')
note('R003335', 'Killed in his attempt to seize power back from Sima Zhao (260)', '欲夺回司马昭之权，被弑（260年）')
add(WEI, 'Cao Shuang', '曹爽', 239, 249, title='title.dajiangjun', role='regent', nen='Co-regent for the boy Cao Fang with Sima Yi; executed after the Gaoping Tombs incident (249)',
    nzh='与司马懿共辅少帝曹芳；高平陵之变后被诛（249年）')
add(WEI, 'Sima Yi', '司马懿', 239, 249, title='title.taifu', role='regent', nen='Co-regent with Cao Shuang, who sidelined him as Grand Tutor', nzh='与曹爽共辅政，被曹爽以太傅之位架空')
add(WEI, 'Sima Yi', '司马懿', 249, 251, title='title.taifu', role='effective_ruler', nen='Seized power in the Gaoping Tombs incident (249) and ruled through Cao Fang until his death (251)',
    nzh='高平陵之变（249年）后挟曹芳执政，至卒（251年）')
add(WEI, 'Sima Shi', '司马师', 251, 255, title='title.dajiangjun', role='effective_ruler', nen='Deposed Cao Fang (254); died after crushing the Shouchun revolt (255)', nzh='废曹芳（254年）；平淮南叛乱后卒（255年）')
add(WEI, 'Sima Zhao', '司马昭', 255, 265, title='title.xiangguo', role='effective_ruler', nen='General-in-Chief, then Chancellor of State and Duke (263) and King of Jin (264); conquered Shu (263)',
    nzh='大将军，后为相国、晋公（263年）、晋王（264年）；灭蜀（263年）')
add(WEI, 'Sima Yan', '司马炎', 265, 266, title='title.xiangguo', role='effective_ruler', nen='Succeeded his father as Chancellor of State and King of Jin (265) and took the throne (266)',
    nzh='袭父位为相国、晋王（265年），次年受禅（266年）')
# Shu Han
R('R003346', source='enwiki;britannica'); R('R003347', source='enwiki;britannica')
add(SHU, 'Zhuge Liang', '诸葛亮', 223, 234, title='title.chengxiang', role='regent', nen='Chancellor entrusted by Liu Bei with the government for Liu Shan; ran the state until his death on campaign (234)',
    nzh='丞相，受刘备遗诏辅刘禅，主持国政至卒于军中（234年）')
# Eastern Wu
R('R003348', end=229, source='enwiki;britannica', reason='King of Wu until he proclaimed himself emperor (229)')
note('R003348', 'Invested as King of Wu by Wei (221); broke with Wei after Xiaoting (222)', '221年受魏封为吴王；夷陵之战后与魏决裂（222年）')
for rid in ('R003349', 'R003350', 'R003351', 'R003352'):
    R(rid, source='enwiki;britannica')
note('R003350', 'Deposed by the regent Sun Lin (258)', '为权臣孙綝所废（258年）')
note('R003352', 'Surrendered to Jin at Jianye (280)', '于建业降晋（280年）')
add(WU, 'Zhuge Ke', '诸葛恪', 252, 253, title='title.taifu', role='regent', nen='Regent for Sun Liang; killed by Sun Jun after his failed campaign against Wei (253)', nzh='辅孙亮；伐魏无功后为孙峻所杀（253年）')
add(WU, 'Sun Jun', '孙峻', 253, 256, title='title.chengxiang', role='regent', nen='Killed Zhuge Ke and ruled as chancellor until his death (256)', nzh='杀诸葛恪，以丞相执政至卒（256年）')
add(WU, 'Sun Lin', '孙綝', 256, 258, title='title.dajiangjun', role='regent', nen='Deposed Sun Liang (258); executed by Sun Xiu (258)', nzh='废孙亮（258年）；为孙休所诛（258年）')

# Yamato (D1)
YAM_ROWS = [f'R{n:06d}' for n in range(3406, 3435)]
LEG_A = ['R003406', 'R003407', 'R003408', 'R003409', 'R003410', 'R003411', 'R003412', 'R003414', 'R003415', 'R003416', 'R003417', 'R003419', 'R003420']
OKIMI_M = ['R003407', 'R003408', 'R003409', 'R003410', 'R003411', 'R003412', 'R003413', 'R003414', 'R003415', 'R003416', 'R003417', 'R003418', 'R003419', 'R003420',
           'R003421', 'R003422', 'R003423', 'R003424', 'R003426', 'R003428', 'R003430', 'R003431']
OKIMI_F = ['R003425', 'R003427', 'R003429']
for rid in OKIMI_M:
    d.set_ruler(rid, title_id='title.okimi', source='enwiki', reason='the contemporary title was Ōkimi (大王); tennō is attested from Tenmu\'s reign (A.4)')
for rid in OKIMI_F:
    d.set_ruler(rid, title_id='title.okimi_f', source='enwiki', reason='the contemporary title was Ōkimi (大王); tennō is attested from Tenmu\'s reign (A.4)')
note('R003432', 'The first ruler for whom the title tennō (天皇) is attested (wooden tablets from Asuka); earlier rulers were Ōkimi', '天皇称号始见于其时（飞鸟池木简）；此前称大王')
if SW['D1'] == 'a':
    for rid in LEG_A:
        d.delete_ruler(rid, reason='legendary or presumed legendary in enwiki\'s list; not attested in a contemporary record (I4 v1.16 rules 2–3); named in the span note', source='enwiki')
    WA = 'Five kings of Wa in the Song shu (as reported in enwiki); '
    add(YAM, 'San', '讃', 421, 425, title='title.okimi', sp='floruit', ep='floruit', alt_en='San of Wa', alt_zh='倭王讃',
        nen=WA + 'envoys in 421 and 425, named King of Wa by Liu Song; identified with Nintoku or Richū (disputed)', nzh='《宋书》倭五王（据英文维基）；421、425年遣使，刘宋封倭国王；比定为仁德或履中（有争议）')
    add(YAM, 'Chin', '珍', 438, 438, title='title.okimi', sp='floruit', ep='floruit', alt_en='Chin of Wa', alt_zh='倭王珍',
        nen=WA + 'San\'s younger brother, envoy in 438; identified with Hanzei or Nintoku (disputed)', nzh='《宋书》倭五王；讃之弟，438年遣使；比定为反正或仁德（有争议）')
    add(YAM, 'Sai', '济', 443, 451, title='title.okimi', sp='floruit', ep='floruit', alt_en='Sai of Wa', alt_zh='倭王济',
        nen=WA + 'envoys in 443 and 451; generally identified with Ingyō', nzh='《宋书》倭五王；443、451年遣使；一般比定为允恭')
    add(YAM, 'Kō', '兴', 462, 462, title='title.okimi', sp='floruit', ep='floruit', alt_en='Kō of Wa', alt_zh='倭王兴',
        nen=WA + 'Sai\'s heir, named King of Wa in 462; generally identified with Ankō', nzh='《宋书》倭五王；济之世子，462年受封倭国王；一般比定为安康')
    d.set_ruler('R003413', start=471, end=478, start_precision='floruit', end_precision='floruit', source='enwiki',
                reason='attested in 471 (Inariyama sword: Wakatakeru Ōkimi) and 477–478 (Bu of the Song shu); the Nihon shoki\'s 456–479 is traditional')
    ren('R003413', alt_name_en='Bu of Wa', alt_name_zh='倭王武', why='the Bu of the Song shu (enwiki)')
    note('R003413', 'Wakatakeru Ōkimi of the Inariyama and Eta Funayama swords; Bu of the Song shu (477–478); traditional reign 456–479 (Nihon shoki); enwiki: the first historical emperor',
         '稻荷山、江田船山铁剑铭之获加多支卤大王；《宋书》之倭王武（477—478年）；传统在位456—479年（《日本书纪》）；英文维基：首位有史可证之天皇')
    d.set_ruler('R003418', certainty='disputed', source='enwiki', reason='reign dates of the Nihon shoki')
    note('R003418', 'A new line from Koshi; reign dates traditional', '出自越国之新王系；在位年代据传统')
else:
    d.delete_ruler('R003406', reason='regent in tradition, outside the official numbering since 1926; legendary (enwiki)', source='enwiki') if SW['D1'] == 'b' else \
        d.set_ruler('R003406', role='regent', title_id='title.empress_regent', source='enwiki', reason='regent for Ōjin in tradition; outside the official numbering')
    for rid in ['R003407', 'R003408', 'R003409', 'R003410', 'R003411', 'R003412', 'R003413', 'R003414', 'R003415', 'R003416', 'R003417', 'R003418', 'R003419', 'R003420'] + (['R003406'] if SW['D1'] == 'c' else []):
        d.set_ruler(rid, certainty='disputed', source='enwiki', reason='traditional Nihon shoki dates')
    note('R003413', 'Bu of the Song shu (477–478) and Wakatakeru Ōkimi of the Inariyama sword (471)', '《宋书》倭王武（477—478年）；稻荷山铁剑铭获加多支卤大王（471年）')
    for rid, en, zh in [('R003408', 'Possibly San or Chin of the five kings of Wa (Song shu)', '或为《宋书》倭五王之讃或珍'),
                        ('R003411', 'Generally identified with Sai of the five kings of Wa (443–451)', '一般比定为倭五王之济（443—451年）'),
                        ('R003412', 'Generally identified with Kō of the five kings of Wa (462)', '一般比定为倭五王之兴（462年）')]:
        note(rid, en, zh)
for rid in [r for r in YAM_ROWS if r not in LEG_A or SW['D1'] != 'a']:
    if any(x['ruler_id'] == rid for x in d.t['rulers']):
        R(rid, source='enwiki;britannica')
d.set_ruler('R003423', start=585, source='enwiki', reason='enwiki list: Yōmei 585–587')
note('R003430', 'Ruled as crown prince from Saimei\'s death (661); enthroned at Ōmi (668); died 672', '齐明崩后以皇太子称制（661年）；于近江即位（668年）；672年崩')
note('R003431', 'His enthronement is disputed; listed since 1870', '其即位与否有争议；1870年始列入谱系')
add(YAM, 'Prince Shōtoku', '圣德太子', 593, 622, title='title.regent_shezheng', role='regent', cert='disputed',
    nen='Crown prince and regent for Suiko in the Nihon shoki; the extent of his role is debated', nzh='《日本书纪》载为推古天皇之皇太子摄政；其作用之大小有争议')

# Western Jin
for rid in ('R003436', 'R003438', 'R003439', 'R003440'):
    R(rid, source='enwiki;britannica')
R('R003437', end=301, source='enwiki', reason='deposed by Sima Lun (February 301), restored after Sima Lun\'s fall (301); a second tenure is a second row (A.2)')
add(WJ, 'Sima Zhong', '司马衷', 301, 307, alt_en='Emperor Hui of Jin', alt_zh='晋惠帝', nen='Restored after Sima Lun\'s fall (301); died January 307', nzh='司马伦败后复位（301年）；307年1月崩')
note('R003438', 'Usurped the throne from Emperor Hui (February–May 301)', '自惠帝篡位（301年2月—5月）')
note('R003439', 'Captured when Han-Zhao took Luoyang (311); executed 313', '汉赵陷洛阳时被俘（311年）；313年遇害')
note('R003440', 'Enthroned at Chang\'an (313); surrendered to Liu Yao (316)', '于长安即位（313年）；316年降刘曜')
add(WJ, 'Yang Jun', '杨骏', 290, 291, title='title.taifu', role='regent', nen='Regent for Emperor Hui as Grand Tutor; killed in Empress Jia\'s coup (291)', nzh='以太傅辅惠帝；贾后政变时被杀（291年）')
add(WJ, 'Jia Nanfeng', '贾南风', 291, 300, title='title.empress_consort', role='effective_ruler', alt_en='Empress Jia', alt_zh='贾皇后',
    nen='Ruled through her husband Emperor Hui, who was unable to govern, until Sima Lun killed her (300)', nzh='假手无力理政之夫惠帝执政，至为司马伦所杀（300年）')
add(WJ, 'Sima Yue', '司马越', 306, 311, title='title.taifu', role='effective_ruler', alt_en='Prince of Donghai', alt_zh='东海王',
    nen='Prince of Donghai; controlled the court from 306 until his death on campaign (311)', nzh='东海王；306年起掌控朝政，至卒于军中（311年）')

# Tuyuhun: dates confirmed (enwiki list); khagan title kept (enwiki infobox; Tuyuhun was so addressed by 283–289), with the conferred Chinese titles in the notes
TY_ROWS = [f'R{n:06d}' for n in range(3479, 3498)]
for rid in TY_ROWS:
    R(rid, source='enwiki')
note('R003479', 'Left the Murong with 700 households (c. 284) and settled south of the Kokonor; his general addressed him as kehan (Bei shi ch. 96, enwiki)', '率七百户别慕容部（约284年），居青海湖南；其部将称之为可寒（《北史》卷九十六，英文维基）', src='enwiki;beishi96_ws')
note('R003481', 'Named the people and state Tuyuhun after his grandfather (329)', '以祖名吐谷浑为族名国号（329年）')
note('R003492', 'Reformed the government on the model of the Chinese courts (Huihua princess epitaph)', '仿中原王朝改革官制（晖华公主墓志）', src='enwiki;zhou2020')
note('R003493', 'First to style himself khagan (540); capital Fuqi', '始自号可汗（540年）；都伏俟城')
if GAP:
    R('R003495', end=609, source='enwiki', reason='Sui conquest (609): no ruler during the gap')
    add(TYH, 'Murong Fuyun', '慕容伏允', 618, 635, title='title.khagan', sp='circa', alt_en='Busabo Qaghan', alt_zh='步萨钵可汗', nen='Recovered the Tuyuhun lands as Sui collapsed; killed by his own men during the Tang invasion (635)',
        nzh='乘隋亡复其故地；唐军来伐时为部下所杀（635年）')
else:
    note('R003495', 'Fled into the mountains among the Dangxiang after the Sui conquest (609) and recovered the country as Sui collapsed', '隋攻取其地（609年）后逃入党项山中，乘隋亡复国')
if TANG_END:
    for rid in ('R003496', 'R003497'):
        d.delete_ruler(rid, reason='installed by Tang after the conquest of 635, when the polity ends under I2 T2 (S93 D3 b); named in the span note', source='enwiki')
else:
    note('R003496', 'Installed by Tang after the conquest (635); killed by his own nobles the same year', '唐攻灭后所立（635年）；同年为国人所杀')
    note('R003497', 'Installed with Tang troops (635); married Princess Honghua (640); fled to Tang\'s Liangzhou (663); kept the khan title until his death (688)',
         '唐以兵立之（635年）；尚弘化公主（640年）；663年奔唐凉州；保留可汗之号至卒（688年）')

# Former Chouchi
CC = ['R003498', 'R003499', 'R003500', 'R003501', 'R003502', 'R003503', 'R003504', 'R003505']
for rid in CC:
    R(rid, source='enwiki')
note('R003498', 'Styled himself Worthy King of the Right (296), then Worthy King of the Left under Jin\'s Emperor Min', '自号右贤王（296年），晋愍帝时为左贤王')
note('R003499', 'Worthy King of the Left, sharing the state with his brother Yang Jiantou (Worthy King of the Right); reduced to Prince of Wudu and Duke of Chouchi by Han-Zhao (322)',
     '左贤王，与弟杨坚头（右贤王）分治；322年为汉赵降为武都王、仇池公')
for rid in CC[2:]:
    d.set_ruler(rid, title_id='title.duke', source='enwiki', reason='Duke of Chouchi (仇池公), the title held after 322 (enwiki)')
ren('R003505', name_en='Yang Cuan', name_zh='杨篡', why='enwiki and the Song shu: 楊篡')
note('R003502', 'Killed his father\'s murderer Yang Songnu (355); deposed by his uncle Yang Jun (356)', '杀弑父之杨宋奴（355年）；为叔父杨俊所废（356年）')
note('R003505', 'Captured by Former Qin (371)', '为前秦所俘（371年）')

# Han-Zhao
split('R003524', 308, 'title.emperor', 'King of Han from 304', '304年称汉王', 'Proclaimed emperor (2 November 308)', '308年11月2日称帝')
d.set_ruler('R003524', title_id='title.king_wang', source='enwiki', reason='King of Han (漢王) 304–308')
for rid in ('R003525', 'R003526', 'R003527', 'R003528'):
    R(rid, source='enwiki')
note('R003525', 'Reigned seven days; killed by his brother Liu Cong', '在位七日，为其弟刘聪所杀')
note('R003527', 'Killed with the Liu house at Pingyang in Jin Zhun\'s coup (318)', '靳准之乱时与刘氏宗族同死于平阳（318年）')
note('R003528', 'Renamed the state Zhao (319); captured by Shi Le at Luoyang (January 329); Crown Prince Liu Xi held Shanggui until it fell later in 329', '改国号赵（319年）；329年1月于洛阳为石勒所擒；太子刘熙守上邽至同年陷落')
add(HZ, 'Jin Zhun', '靳准', 318, 318, title='title.heavenly_king', role='rival_claimant', nen='Consort kinsman who killed Liu Can and the Liu house and styled himself Heavenly King of Han at Pingyang; killed by his own men (318)',
    nzh='外戚，杀刘粲及刘氏宗族，于平阳自称汉天王；为部下所杀（318年）')
# Cheng-Han
split('R003529', 306, 'title.emperor', 'King of Chengdu from 304', '304年称成都王', 'Proclaimed emperor (306)', '306年称帝')
d.set_ruler('R003529', title_id='title.king_wang', source='enwiki', reason='King of Chengdu (成都王) 304–306')
for rid in ('R003530', 'R003531', 'R003532', 'R003533'):
    R(rid, source='enwiki')
note('R003532', 'Seized the throne in a coup and renamed the state Han (338)', '政变夺位，改国号汉（338年）')
note('R003533', 'Surrendered to Huan Wen (347)', '降桓温（347年）')
# Later Zhao
R('R003562', end=330, title_id='title.king_wang', source='enwiki', reason='King of Zhao 319–330; Heavenly King and then emperor in 330')
note('R003562', 'King of Zhao (319)', '称赵王（319年）')
add(LZ, 'Shi Le', '石勒', 330, 330, title='title.heavenly_king', alt_en='Emperor Ming of Zhao', alt_zh='赵明帝', nen='Heavenly King of Zhao (330)', nzh='称赵天王（330年）')
add(LZ, 'Shi Le', '石勒', 330, 333, alt_en='Emperor Ming of Zhao', alt_zh='赵明帝', nen='Proclaimed emperor (330)', nzh='330年称帝')
R('R003563', source='enwiki')
R('R003564', end=349, title_id='title.heavenly_king', source='enwiki', reason='Regent Heavenly King (334), Heavenly King (337), emperor only in 349')
note('R003564', 'Regent Heavenly King of Zhao (居摄赵天王, 334), Heavenly King of Great Zhao (337)', '居摄赵天王（334年），大赵天王（337年）')
add(LZ, 'Shi Hu', '石虎', 349, 349, alt_en='Emperor Wu of Zhao', alt_zh='赵武帝', nen='Proclaimed emperor (349), months before his death', nzh='349年称帝，数月后卒')
add(LZ, 'Shi Hu', '石虎', 333, 334, title='title.chengxiang', role='effective_ruler', alt_en='Prince of Wei', alt_zh='魏王',
    nen='Chancellor and Prince of Wei, who held power under Shi Hong until he deposed him (334)', nzh='丞相、魏王，挟石弘专权，至废之（334年）')
for rid in ('R003565', 'R003566', 'R003567', 'R003568'):
    R(rid, source='enwiki')
add(LZ, 'Ran Min', '冉闵', 349, 350, title='title.dajiangjun', role='effective_ruler', nen='Adopted grandson of Shi Hu (as Shi Min); held Ye and ruled through Shi Jian until he killed him (350)',
    nzh='石虎养孙（名石闵）；据邺挟石鉴执政，至弑之（350年）')
note('R003568', 'Proclaimed emperor at Xiangguo (350); killed by his general Liu Xian (351)', '于襄国称帝（350年）；为部将刘显所杀（351年）')
# Former Yan
R('R003703', title_id='title.king_wang', source='enwiki', reason='Prince of Yan (燕王) 337–348; "Emperor Wenming" is posthumous')
d.set_ruler('R003704', start=348, end=353, title_id='title.king_wang', source='enwiki', reason='Prince of Yan 348–353; emperor from 4 January 353')
add(FY, 'Murong Jun', '慕容儁', 353, 360, alt_en='Emperor Jingzhao of Yan', alt_zh='燕景昭帝', nen='Proclaimed emperor (4 January 353, winter 352 in the Chinese calendar)', nzh='称帝（353年1月4日，农历352年冬）')
R('R003705', source='enwiki')
add(FY, 'Murong Ke', '慕容恪', 360, 367, title='title.regent_shezheng', role='regent', alt_en='Prince of Taiyuan', alt_zh='太原王', nen='Regent for Murong Wei until his death (367)', nzh='辅慕容暐至卒（367年）')
add(FY, 'Murong Ping', '慕容评', 367, 370, title='title.regent_shezheng', role='regent', alt_en='Prince of Shangyong', alt_zh='上庸王', nen='Regent after Murong Ke; lost the army to Former Qin at Lushan (370)', nzh='继慕容恪辅政；370年潞川兵败于前秦')
# Ran Wei
R('R003720', source='enwiki')
ren('R003720', alt_name_en='Heavenly King Daowu of Wei', alt_name_zh='魏悼武天王', why='posthumous title given by Former Yan (enwiki); the legacy "Emperor Ping" has no source')
note('R003720', 'Captured at Liantai and executed by Former Yan (352); Crown Prince Ran Zhi surrendered Ye later in 352', '廉台被擒，为前燕所杀（352年）；太子冉智同年以邺降')
# Former Liang: Jin's dukes of Xiping (title duke); Zhang Zuo king 354–355
FLR = ['R003543', 'R003544', 'R003545', 'R003546', 'R003547', 'R003548', 'R003549', 'R003550']
for rid, aen, azh in zip(FLR, ['Duke Yuan of Xiping', 'Duke Cheng of Xiping', 'Duke Zhongcheng of Xiping', 'Duke Jinglie of Xiping', 'Duke Ai of Xiping', 'Prince Wei of Liang',
                               'Duke Jingdao of Xiping', 'Duke Dao of Xiping'],
                         ['西平元公', '西平成公', '西平忠成公', '西平敬烈公', '西平哀公', '凉威王', '西平敬悼公', '西平悼公']):
    d.set_ruler(rid, title_id='title.duke', source='enwiki;taipingyulan124_ws', reason='Duke of Xiping (西平公), the Jin title used inside Former Liang; the legacy kingly names are honours given by Zhang Zuo (enwiki; Taiping yulan ch. 124)')
    ren(rid, alt_name_en=aen, alt_name_zh=azh, src='enwiki;taipingyulan124_ws', why='posthumous names (enwiki; Taiping yulan ch. 124)')
note('R003543', 'Governor of Liang and Duke of Xiping from 314; kept Emperor Min\'s Jianxing era (318); killed 320', '314年起为凉州刺史、西平公；不改愍帝建兴年号（318年）；320年被杀', src='enwiki;taipingyulan124_ws')
note('R003544', 'Submitted to Han-Zhao, which named him King of Liang (323); internally Duke of Xiping', '臣服汉赵，受封凉王（323年）；对内仍称西平公', src='enwiki;taipingyulan124_ws')
note('R003545', 'Disavowed Han-Zhao (327); styled Acting King of Liang (345)', '与汉赵绝（327年）；称假凉王（345年）', src='enwiki;taipingyulan124_ws')
split('R003548', 354, 'title.king_wang', 'Regent for Zhang Yaoling, whom he deposed (353)', '辅张曜灵而废之（353年）',
      'Proclaimed himself King of Liang (or emperor, Jin shu) with the era Heping (354); killed (355)', '自称凉王（《晋书》作帝），改元和平（354年）；355年被杀', src='enwiki;taipingyulan124_ws')
note('R003549', 'Styled King of Liang by the regent Zhang Guan (355–361), then Duke of Xiping again', '权臣张瓘奉为凉王（355—361年），后复称西平公', src='enwiki;shiliuguo74_ws')
note('R003550', 'Vassal of both Jin and Former Qin; surrendered at Guzang (376)', '同时称藩于晋与前秦；376年于姑臧出降')
# Dai
YL2 = split('R003534', 315, 'title.king_wang', 'Duke of Dai (310)', '受封代公（310年）', 'Prince of Dai (315); killed by his son Liuxiu (316)', '进代王（315年）；为其子六脩所杀（316年）')
d.set_ruler('R003534', title_id='title.duke', source='enwiki', reason='Duke of Dai (代公) 310–315')
for rid, aen, azh in [('R003534', 'Emperor Mu of Northern Wei', '北魏穆帝'), (YL2, 'Emperor Mu of Northern Wei', '北魏穆帝'), ('R003536', 'Emperor Pingwen of Northern Wei', '北魏平文帝'),
                      ('R003537', 'Emperor Hui of Northern Wei', '北魏惠帝'), ('R003538', 'Emperor Yang of Northern Wei', '北魏炀帝'), ('R003540', 'Emperor Yang of Northern Wei', '北魏炀帝'),
                      ('R003539', 'Emperor Lie of Northern Wei', '北魏烈帝'), ('R003541', 'Emperor Lie of Northern Wei', '北魏烈帝'), ('R003542', 'Emperor Zhaocheng of Northern Wei', '北魏昭成帝')]:
    ren(rid, alt_name_en=aen, alt_name_zh=azh, why='posthumous names given by Northern Wei (enwiki)')
for rid in ('R003535', 'R003536', 'R003537', 'R003538', 'R003539', 'R003540', 'R003541', 'R003542'):
    R(rid, source='enwiki')
add(DAI, 'Unnamed son of Tuoba Pugen', '拓跋普根之子', 316, 316, title='title.king_wang', nen='Infant son of Pugen, enthroned and dead within the year (enwiki)', nzh='普根幼子，即位当年而卒（英文维基）')
add(DAI, 'Lady Qi', '祁氏', 321, 324, title='title.regent_shezheng', role='regent', cert='probable', alt_en='Empress Huan', alt_zh='桓皇后',
    nen='Pugen\'s widow; killed Tuoba Yulü (321) and ruled for her son Heru, submitting to Later Zhao, whose people called Dai a "queendom"', nzh='普根之妻；杀拓跋郁律（321年），为其子贺傉摄政，臣服后赵，赵人称代为“女国”')
note('R003542', 'Hostage in Later Zhao before his accession; killed amid the Former Qin invasion (376)', '即位前质于后赵；前秦来伐时遇害（376年）')
# Eastern Jin
split('R003551', 318, 'title.emperor', 'King of Jin at Jiankang (317)', '于建康称晋王（317年）', 'Proclaimed emperor (318)', '318年称帝')
d.set_ruler('R003551', title_id='title.king_wang', source='enwiki', reason='King of Jin (晋王) 317–318')
for rid in ('R003552', 'R003553', 'R003554', 'R003555', 'R003556', 'R003557', 'R003558', 'R003559', 'R003561'):
    R(rid, source='enwiki')
note('R003557', 'Deposed by Huan Wen (371) and demoted to Duke of Haixi', '为桓温所废（371年），降为海西公')
R('R003560', end=403, source='enwiki', reason='forced to abdicate to Huan Xuan (December 403); restored 404 (second row, A.2)')
add(EJ, 'Sima Dezong', '司马德宗', 404, 419, alt_en='Emperor An of Jin', alt_zh='晋安帝', nen='Restored after Liu Yu\'s rising (404); strangled on Liu Yu\'s orders (419)', nzh='刘裕起兵后复位（404年）；419年为刘裕所遣人缢杀')
add(EJ, 'Wang Dun', '王敦', 322, 324, title='title.dajiangjun', role='effective_ruler', nen='Took Jiankang in his first rebellion (322) and dominated the court from Wuchang until his death in the second (324)',
    nzh='第一次起兵攻入建康（322年），此后坐镇武昌操控朝政，至第二次起兵时病卒（324年）')
add(EJ, 'Huan Wen', '桓温', 371, 373, title='title.dasima', role='effective_ruler', nen='Deposed Emperor Fei and enthroned Emperor Jianwen (371); held the court until his death (373)',
    nzh='废海西公、立简文帝（371年）；操控朝政至卒（373年）')
add(EJ, 'Huan Xuan', '桓玄', 402, 403, title='title.xiangguo', role='effective_ruler', nen='Took Jiankang and killed Sima Yuanxian (402); usurped the throne as emperor of Chu (December 403, recorded in exclusions.csv)',
    nzh='攻入建康、杀司马元显（402年）；403年12月篡位称楚帝（见exclusions.csv）')
add(EJ, 'Liu Yu', '刘裕', 404, 420, title='title.xiangguo', role='effective_ruler', nen='Led the rising against Huan Xuan (404) and ruled in the emperor\'s name; Grand Commandant (411), Chancellor of State and Duke, then King of Song (418–419); took the throne (420)',
    nzh='起兵讨桓玄（404年），此后以帝之名执政；太尉（411年），相国、宋公，后为宋王（418—419年）；420年受禅')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages, groups; codes
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
term('place.wuchang_ezhou', 'Wuchang', '武昌', 'Ezhou', '鄂州', 'zh:吴王城 (鄂州) || ~Ezhou', 'Sun Quan\'s Wuchang, at modern Ezhou (not the Wuchang district of Wuhan)', '孙权之武昌，在今鄂州（非武汉之武昌区）')
term('place.zuoguo', 'Zuoguo', '左国城', 'Lishi District, Lüliang', '吕梁离石区', 'zh:左国城 || ~Lishi District', 'Liu Yuan\'s first seat (304)', '刘渊初起之所（304年）')
term('place.liting', 'Liting', '黎亭', 'Lucheng, Changzhi', '长治潞城', '~Lucheng District', 'Location approximate', '地望大致')
term('place.puzi', 'Puzi', '蒲子', 'Xi County, Linfen', '临汾隰县', '~Xi County, Shanxi')
term('place.shanggui', 'Shanggui', '上邽', 'Tianshui', '天水', '~Tianshui', 'Last stand of Han-Zhao (329)', '汉赵最后据点（329年）')
term('place.jicheng_yan', 'Jicheng', '棘城', 'Yi County, Jinzhou', '锦州义县', 'zh:棘城 || ~Yi County, Liaoning', 'Dajicheng, the Murong seat before Longcheng; not Ji (Beijing)', '大棘城，龙城以前慕容氏之所；非蓟城（北京）')
term('place.dongmugen', 'Mount Dongmugen', '东木根山', 'Xinghe County', '兴和县', '~Xinghe County', 'Location approximate', '地望大致')
term('place.daning_dai', 'Daning', '大宁', 'Zhangjiakou', '张家口', '~Zhangjiakou', 'Location approximate', '地望大致')
term('place.fanji', 'Fanji', '繁畤', 'Hunyuan County', '浑源县', '~Hunyuan County', 'Location approximate', '地望大致')
term('place.naniwa', 'Naniwa', '难波', 'Osaka', '大阪', 'Naniwa-kyō || ~Osaka', country='JPN')
term('place.otsu', 'Ōmi Ōtsu', '近江大津', 'Ōtsu', '大津', 'Ōtsu Palace || ~Ōtsu', country='JPN')
term('place.fujiwara_kyo', 'Fujiwara-kyō', '藤原京', 'Kashihara', '橿原', 'Fujiwara-kyō || ~Kashihara', country='JPN')
for pid_, req in [('place.jianye', 'Jianye || ~Nanjing'), ('place.jiankang', 'Jiankang || ~Nanjing'), ('place.chengdu', '~Chengdu'), ('place.guzang', '~Wuwei, Gansu'),
                  ('place.shengle', 'zh:盛乐古城 || ~Horinger County'), ('place.chouchi', 'zh:仇池山 || ~Xihe County'), ('place.fuqi', 'zh:伏俟城 || ~Gonghe County'),
                  ('place.ye_linzhang', 'Ye (Hebei) || ~Linzhang County'), ('place.longcheng', 'zh:龙城 (前燕) || ~Chaoyang, Liaoning'), ('place.asuka', '~Asuka, Nara'),
                  ('place.xiangguo', 'Xingtai'), ('place.pingyang_wei', 'Linfen'), ('place.ji', 'zh:蓟城 || ~Beijing')]:
    d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, sp='', ep='', cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki;britannica'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def redate(pid, attr, val, role, s, e, src='enwiki', **kw):
    r = next(x for x in d.attributes(pid, attr) if x['value_id'] == val and x['role'] == role)
    ch = [f'{k} {r[k] or "∅"} -> {v}' for k, v in [('start', str(s)), ('end', str(e)), ('source', src)] + [(k, str(v)) for k, v in kw.items()] if r[k] != v]
    r.update({'start': str(s), 'end': str(e), 'source': src, **{k: str(v) for k, v in kw.items()}})
    d._touch('polity_attributes')
    d._note('set_attribute', pid, f'{d.label(pid)}: {attr} {val} {role}: ' + '; '.join(ch) + ' (dated in the batch)', src)
def span_of(pid):
    sp = sorted(d.spans(pid), key=lambda s: int(s['start']))
    return int(sp[0]['start']), int(sp[-1]['end'])
AUTO = ('Emperors ruling through the Secretariat and the commandery-county administration', '皇帝以尚书、中书与郡县官僚治国')
for pid in ALL:
    drop_symbolic(pid)
    s0, e0 = span_of(pid)
    for r in d.attributes(pid):                              # date the undated legacy status rows to the span (one span except Tuyuhun)
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and not r['start'] and pid != TYH:
            redate(pid, r['attribute'], r['value_id'], r['role'], s0, e0, src='enwiki')
# Wei
cap(WEI, 'place.luoyang', 220, 266, primary='true', nen='Luoyang, with Xuchang, Chang\'an, Qiao and Ye as the "five capitals" (221)', nzh='洛阳；221年以许昌、长安、谯、邺并称“五都”')
gov(WEI, 'gov.mon.absolute', 220, 249, 'true', *AUTO)
gov(WEI, 'gov.mon.dual', 249, 266, nen='The Sima ruled in the name of the Cao emperors (dual rule) from the Gaoping Tombs incident', nzh='高平陵之变后司马氏以曹氏皇帝之名执政（二元统治）')
# Shu Han
cap(SHU, 'place.chengdu', 221, 263, primary='true')
gov(SHU, 'gov.mon.absolute', 221, 263, 'true', 'Emperors ruling through a chancellor (Zhuge Liang, then the Masters of Writing) and the commandery-county administration', '皇帝以丞相（诸葛亮，其后尚书令等）及郡县治国')
# Eastern Wu
cap(WU, 'place.wuchang_ezhou', 222, 229, nen='Sun Quan\'s seat 221–229 (at Gong\'an before 221)', nzh='孙权221—229年所居（221年前居公安）')
cap(WU, 'place.jianye', 229, 265, primary='true')
cap(WU, 'place.wuchang_ezhou', 265, 266, nen='Sun Hao\'s move (265–266)', nzh='孙皓迁都（265—266年）')
cap(WU, 'place.jianye', 266, 280)
gov(WU, 'gov.mon.absolute', 222, 280, 'true', 'Emperors ruling with the great southern clans, whose hereditary private troops (shijia) served the state', '皇帝与江东大族共治，大族世袭部曲为国效力')
# Yamato
cap(YAM, 'place.itinerant', 250, 694, primary='true', sp='century', nen='Each ruler built a new palace, mostly in the Nara basin and Kawachi; no fixed capital before Fujiwara-kyō', nzh='每代君主另建宫室，多在奈良盆地与河内；藤原京以前无固定都城')
cap(YAM, 'place.asuka', 592, 694, role='secondary', nen='The palaces of Asuka, the main residence from Suiko (Toyura, Oharida, Okamoto, Kiyomihara)', nzh='飞鸟诸宫，推古以后之主要所居（丰浦、小垦田、冈本、净御原）')
cap(YAM, 'place.naniwa', 645, 655, role='secondary', nen='Kōtoku\'s Naniwa Nagara-Toyosaki Palace', nzh='孝德天皇之难波长柄丰碕宫')
cap(YAM, 'place.otsu', 667, 672, role='secondary', nen='Tenji\'s Ōmi Ōtsu Palace', nzh='天智天皇之近江大津宫')
cap(YAM, 'place.fujiwara_kyo', 694, 701, nen='The first planned capital on the Chinese model (694)', nzh='首座仿中国规划之都城（694年）')
gov(YAM, 'gov.mon.feudal', 250, 645, 'true', 'Great Kings ruling with the hereditary heads of the uji clans, ranked by kabane titles, who held their own lands and people (be)',
    '大王与世袭氏族首领共治，以姓（kabane）定其等级，各领私地私民（部）', cert='probable')
gov(YAM, 'gov.mon.absolute', 645, 701, nen='From the Taika reforms: land and people claimed for the crown, provinces under appointed governors, codes of 689', nzh='大化改新起：土地人民收归公有，诸国置国司，689年颁令')
redate(YAM, 'religion', 'rel.shinto', 'official', 250, 701, src='enwiki', note_en='Kami rites of the Great Kings', note_zh='大王之神祇祭祀')
d.add_attribute(YAM, 'religion', 'rel.mahayana_buddhism', 'official', start=594, end=701, source='enwiki;britannica',
                note_en='Suiko\'s edict to honour the Three Treasures (594), after the Soga victory (587); Asuka-dera, Shitennō-ji, Hōryū-ji', note_zh='苏我氏胜利（587年）后推古天皇下诏兴隆三宝（594年）；飞鸟寺、四天王寺、法隆寺')
d.add_attribute(YAM, 'language', 'lang.literary_chinese', 'official', start=471, end=701, source='enwiki', note_en='Written administration; the Inariyama sword (471) is the earliest dated inscription', note_zh='书面行政；稻荷山铁剑铭（471年）为最早之纪年铭文')
# Western Jin
cap(WJ, 'place.luoyang', 266, 311, primary='true')
cap(WJ, 'place.changan', 313, 316, nen='Emperor Min\'s court after the fall of Luoyang', nzh='洛阳陷落后愍帝之朝廷')
gov(WJ, 'gov.mon.absolute', 266, 316, 'true', 'Emperors ruling through the Secretariat, with imperial princes given armies and fiefs (from 277)', '皇帝以尚书、中书治国，宗室诸王领兵就国（277年起）')
d.add_attribute(WJ, 'religion', 'rel.chinese_folk_religion', 'official', start=266, end=316, is_primary='true', source='enwiki', note_en='The state cults of Heaven, Earth and the ancestors', note_zh='郊祀天地与宗庙之国家祭祀')
# Eastern Jin
cap(EJ, 'place.jiankang', 317, 420, primary='true')
gov(EJ, 'gov.mon.absolute', 317, 404, 'true', 'Emperors sharing power with the great émigré clans (menfa: the Wang, Yu, Huan and Xie)', '皇帝与南渡门阀（王、庾、桓、谢诸氏）共治')
gov(EJ, 'gov.mon.dual', 404, 420, nen='Liu Yu ruled in the emperors\' name (dual rule) from his rising against Huan Xuan', nzh='刘裕起兵讨桓玄后以皇帝之名执政（二元统治）')
d.delete_attribute(EJ, 'religion', 'rel.mahayana_buddhism', 'official', '317', reason='Buddhism spread among the aristocracy and Emperor Xiaowu built a palace vihara (381), but it was not the state cult (§7.2)', source='enwiki')
d.add_attribute(EJ, 'religion', 'rel.chinese_folk_religion', 'official', start=317, end=420, is_primary='true', source='enwiki',
                note_en='The state cults of Heaven, Earth and the ancestors; Buddhism spread among the aristocracy (no share assessed)', note_zh='郊祀天地与宗庙之国家祭祀；佛教流行于士族（未评估比例）')
d.add_attribute(EJ, 'ideology', 'ideo.confucianism', 'official', start=317, end=420, is_primary='true', source='enwiki', note_en='The Confucian state order, beside the prevailing Xuanxue (Neo-Daoist) learning', note_zh='儒家国家秩序，与盛行之玄学并存')
# Han-Zhao
cap(HZ, 'place.zuoguo', 304, 305); cap(HZ, 'place.liting', 305, 308, cert='probable'); cap(HZ, 'place.puzi', 308, 309)
cap(HZ, 'place.pingyang_wei', 309, 318); cap(HZ, 'place.changan', 318, 329, primary='true', nen='Liu Yao\'s capital (319; Pingyang was in ruins after Jin Zhun\'s coup)', nzh='刘曜所都（319年；靳准之乱后平阳残破）')
cap(HZ, 'place.shanggui', 329, 329, nen='Crown Prince Liu Xi\'s last stand', nzh='太子刘熙最后据守')
gov(HZ, 'gov.mon.absolute', 304, 329, 'true', 'Emperors ruling the Chinese through a Han-style court and the Xiongnu and other tribes through a separate Grand Chanyu\'s office', '皇帝以汉式朝廷治汉人，另以大单于台统胡人诸部')
d.delete_attribute(HZ, 'religion', 'rel.mahayana_buddhism', 'official', '304', reason='no evidence of Buddhism as the state cult (§7.2); replaced by the state rites', source='enwiki')
d.add_attribute(HZ, 'religion', 'rel.chinese_folk_religion', 'official', start=304, end=329, is_primary='true', source='enwiki',
                note_en='Liu Yuan sacrificed to the Han emperors as his forebears (304); Liu Yao made Modu Chanyu the ancestor of his Zhao (319)', note_zh='刘渊祭祀汉朝诸帝为祖（304年）；刘曜改以冒顿单于为赵之始祖（319年）')
d.add_attribute(HZ, 'language', 'lang.literary_chinese', 'official', start=304, end=329, source='enwiki', note_en='Written administration of the Han-style court', note_zh='汉式朝廷之书面行政')
# Cheng-Han
cap(CH, 'place.chengdu', 304, 347, primary='true')
gov(CH, 'gov.mon.absolute', 304, 347, 'true', 'Emperors of the Li house ruling through a small Chinese-style court', '李氏皇帝以小型汉式朝廷治国')
d.delete_attribute(CH, 'religion', 'rel.mahayana_buddhism', 'official', '304', reason='the Li regime was tied to the Celestial Masters, not to Buddhism (§7.2)', source='enwiki')
d.add_attribute(CH, 'religion', 'rel.daoism', 'official', start=304, end=347, is_primary='true', source='enwiki',
                note_en='The Celestial Master Fan Changsheng was chancellor (306); Li Xiong\'s regime drew on the Daoist communities of Sichuan', note_zh='天师道范长生为丞相（306年）；李雄政权依托巴蜀道教团体')
# Later Zhao
cap(LZ, 'place.xiangguo', 319, 335, primary='true'); cap(LZ, 'place.ye_linzhang', 335, 350); cap(LZ, 'place.xiangguo', 350, 351, nen='Shi Zhi\'s seat', nzh='石祇所据')
gov(LZ, 'gov.mon.absolute', 319, 351, 'true', 'Rulers holding the titles Heavenly King or emperor, with a Chinese bureaucracy and a separate administration for the tribes', '君主称天王或皇帝，汉式官僚与胡人诸部分治')
redate(LZ, 'religion', 'rel.mahayana_buddhism', 'official', 319, 351, src='enwiki', note_en='Fotudeng served Shi Le and Shi Hu as state preceptor; Shi Hu allowed his Chinese subjects to become monks (335)',
       note_zh='佛图澄为石勒、石虎所尊为国师；石虎许汉人出家（335年）')
d.add_attribute(LZ, 'language', 'lang.literary_chinese', 'official', start=319, end=351, source='enwiki', note_en='Written administration; Shi Le founded schools and had histories compiled', note_zh='书面行政；石勒立学校、修国史')
# Former Yan
cap(FY, 'place.jicheng_yan', 337, 342); cap(FY, 'place.longcheng', 342, 350); cap(FY, 'place.ji', 350, 357); cap(FY, 'place.ye_linzhang', 357, 370, primary='true')
gov(FY, 'gov.mon.absolute', 337, 370, 'true', 'Murong princes and emperors ruling through a Chinese-style court, with the Murong nobility commanding the armies', '慕容氏王、帝以汉式朝廷治国，宗室贵族统兵')
d.delete_attribute(FY, 'religion', 'rel.mahayana_buddhism', 'official', '337', reason='Murong Huang built a temple at Longcheng, but Buddhism was not the state cult (§7.2)', source='enwiki')
d.add_attribute(FY, 'religion', 'rel.chinese_folk_religion', 'official', start=337, end=370, is_primary='true', source='enwiki', note_en='The state rites of a Chinese-style court', note_zh='汉式朝廷之国家祭祀')
d.add_attribute(FY, 'language', 'lang.literary_chinese', 'official', start=337, end=370, source='enwiki', note_en='Written administration', note_zh='书面行政')
# Ran Wei
cap(RW, 'place.ye_linzhang', 350, 352, primary='true')
gov(RW, 'gov.mon.absolute', 350, 352, 'true')
d.add_attribute(RW, 'religion', 'rel.chinese_folk_religion', 'official', start=350, end=352, is_primary='true', source='enwiki')
# Former Liang
cap(FL, 'place.guzang', 317, 376, primary='true')
gov(FL, 'gov.mon.absolute', 317, 376, 'true', 'Hereditary governors and dukes of the Zhang house ruling Liang with a court of their own', '张氏世袭州牧、西平公，自置官属治凉州')
d.delete_attribute(FL, 'religion', 'rel.mahayana_buddhism', 'official', '317', reason='Buddhism grew in Hexi under the Zhangs, but it was not the state cult (§7.2)', source='enwiki')
d.add_attribute(FL, 'religion', 'rel.chinese_folk_religion', 'official', start=317, end=376, is_primary='true', source='enwiki', note_en='The state rites; Buddhism spread along the Hexi corridor (no share assessed)', note_zh='国家祭祀；佛教沿河西走廊传播（未评估比例）')
d.add_attribute(FL, 'ideology', 'ideo.confucianism', 'official', start=317, end=376, is_primary='true', source='enwiki', note_en='Confucian schools and officials of the Zhang court', note_zh='张氏立学校、用儒士')
# Dai
for pl, s, e, pr in [('place.shengle', 310, 324, 'true'), ('place.dongmugen', 324, 327, 'false'), ('place.daning_dai', 327, 337, 'false'), ('place.shengle', 337, 338, 'false'),
                     ('place.fanji', 338, 340, 'false'), ('place.shengle', 340, 376, 'false')]:
    cap(DAI, pl, s, e, primary=pr, cert='' if pl == 'place.shengle' else 'probable')
gov(DAI, 'gov.confed.tribal', 310, 376, 'true', 'A Tuoba-led confederation of tribes; Shiyijian added Chinese-style offices and laws (338)', '拓跋氏领导之部落联盟；什翼犍置百官、定法令（338年）')
# Former Chouchi
cap(CHC, 'place.chouchi', 296, 371, primary='true')
gov(CHC, 'gov.confed.tribal', 296, 371, 'true', 'Chiefs of the Yang house over Di tribes in the Chouchi mountains', '杨氏首领统仇池山区氐人诸部')
d.delete_attribute(CHC, 'religion', 'rel.mahayana_buddhism', 'official', '296', reason='no evidence of a state cult; not assessed (§7.1)', source='enwiki')
# Tuyuhun
TY_SPANS = sorted(d.spans(TYH), key=lambda s: int(s['start']))
for r in d.attributes(TYH):
    if r['attribute'] in ('language', 'religion', 'ethnic_group') and not r['start']:
        d.delete_attribute(TYH, r['attribute'], r['value_id'], r['role'], '', reason='re-added per span (dated)', source='enwiki')
for sp in TY_SPANS:
    s, e = int(sp['start']), int(sp['end'])
    first = sp is TY_SPANS[0]
    d.add_attribute(TYH, 'ethnic_group', 'eth.tuyuhun', 'ruling', start=s, end=e, is_primary='true' if first else 'false', source='enwiki')
    d.add_attribute(TYH, 'language', 'lang.tuyuhun', 'official', start=s, end=e, is_primary='true' if first else 'false', source='enwiki')
    d.add_attribute(TYH, 'religion', 'rel.tuyuhun_shamanism', 'official', start=s, end=e, is_primary='true' if first else 'false', source='enwiki')
    d.add_attribute(TYH, 'language', 'lang.literary_chinese', 'official', start=s, end=e, source='enwiki', note_en='Chinese writing used for state business (Song shu: "they know writing")', note_zh='国事用汉字（《宋书》：“颇识文字”）')
    gov(TYH, 'gov.confed.tribal', s, e, 'true' if first else 'false', 'A khanate of Xianbei and Qiang tribes under the Murong house; Chinese-style offices under Fulianchou', '慕容氏统鲜卑、羌诸部之汗国；伏连筹时设汉式官职')
    cap(TYH, 'place.itinerant', s, min(e, 540), primary='true' if first else 'false', nen='"They have walled towns but do not live in them" (Bei shi); the king\'s camp at Muhe Chuan (Nan Qi shu)',
        nzh='“有城郭而不居”（《北史》）；王治慕驾川（《南齐书》）') if s < 540 else None
    if e > 540:
        cap(TYH, 'place.fuqi', max(s, 540), e, nen='Fuqi city west of the Kokonor, from Kualu', nzh='青海湖西之伏俟城，夸吕以后所都')
# §7.5: primary = the official value covering most years
for pid in (YAM, LZ):
    rows = [r for r in d.attributes(pid, 'religion') if r['role'] == 'official']
    best = max(rows, key=lambda r: int(r['end']) - int(r['start']))
    for r in rows:
        want = 'true' if r is best else 'false'
        if r['is_primary'] != want:
            r['is_primary'] = want; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{d.label(pid)}: religion {r['value_id']}: is_primary -> {want} (§7.5, most years)", 'enwiki')
for pid in (HZ, LZ, FY):
    for r in d.attributes(pid, 'language'):
        want = 'true' if r['value_id'] == 'lang.literary_chinese' else 'false'
        if r['is_primary'] != want:
            r['is_primary'] = want; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{d.label(pid)}: language {r['value_id']}: is_primary -> {want} (§7.5: the written language of administration, all years)", 'enwiki')
for pid in ALL:          # routine status rows checked against the enwiki infoboxes (§10 S2)
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and r['source'] == '':
            r['source'] = 'enwiki'; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> enwiki (checked)", 'enwiki')
# present-day codes (§8 v1.30; A4 sheet)
d.set_polity(WEI, present_day_codes='CHN;PRK', source='enwiki;cliopatria')   # Lelang and Daifang (238–266): about a third of North Korea
d.set_polity(WU, present_day_codes='CHN;VNM', source='enwiki;cliopatria')    # Jiaozhou: 27% of Vietnam, 45 years (A4 sheet)
d.set_polity(WJ, present_day_codes='CHN;VNM;PRK', source='enwiki;cliopatria')  # KGZ dropped: the Western Regions were tributaries (§7b)
d.set_polity(EJ, present_day_codes='CHN;VNM', source='enwiki;cliopatria')
for pid in (SHU, YAM, TYH, CHC, HZ, CH, DAI, FL, LZ, FY, RW):
    d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations and the Huan Chu exclusion
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
d.add_relation(FL, EJ, 'vassal_of', start=317, end=354, source='enwiki', note_en='Duke of Xiping under Jin; kept Emperor Min\'s era name. ' + NOM[0], note_zh='以晋西平公之号称藩；沿用愍帝年号。' + NOM[1])
d.add_relation(FL, EJ, 'vassal_of', start=361, end=376, source='enwiki', note_en='Zhang Xuanjing formally accepted Jin suzerainty again (361). ' + NOM[0], note_zh='张玄靓复奉晋为正朔（361年）。' + NOM[1])
d.add_relation(FL, HZ, 'vassal_of', start=323, end=327, source='enwiki;taipingyulan124_ws', note_en='Zhang Mao submitted to Liu Yao, who named him King of Liang (323); Zhang Jun disavowed it (327). ' + NOM[0],
               note_zh='张茂臣服刘曜，受封凉王（323年）；张骏绝之（327年）。' + NOM[1])
d.add_relation(DAI, WJ, 'vassal_of', start=310, end=316, source='enwiki', note_en='Duke, then Prince of Dai by Jin investiture, allied with Liu Kun. ' + NOM[0], note_zh='受晋封为代公、代王，与刘琨结盟。' + NOM[1])
d.add_relation(FY, EJ, 'vassal_of', start=341, end=352, source='enwiki', note_en='Murong Huang obtained Jin\'s investiture as Prince of Yan (341); Murong Jun broke with Jin (352). ' + NOM[0],
               note_zh='慕容皝获晋册封燕王（341年）；慕容儁与晋绝（352年）。' + NOM[1])
if not TANG_END:
    d.add_relation(TYH, TANG, 'vassal_of', start=635, end=663, certainty='probable', source='enwiki',
                   note_en='Tang installed Murong Shun and then Nuohebo, both of the royal house (635), and married Princess Honghua to Nuohebo (640); the khagans kept their army, succession and wars with Tibet (I2 passes, S93 D3 a)',
                   note_zh='唐立王族慕容顺、继立诺曷钵（635年），以弘化公主妻诺曷钵（640年）；可汗自有军队与继承，并自与吐蕃交战（符合I2，S93 D3 a）')
d.add_exclusion(name_en='Chu (Huan Xuan)', name_zh='楚（桓玄）', start=403, end=404, region_id='reg.east_asia', outcome='i3', related_polity_id=EJ,
                reason_en='Huan Xuan forced Emperor An of Jin to abdicate and proclaimed himself emperor of Chu (1 January 404); Liu Yu\'s rising drove him from Jiankang and he was killed (19 June 404): '
                          'about five months, under the year that I3 requires; Eastern Jin\'s span runs through it (§3.3a). Screening C075, recorded in B4 instead of G2 (S93)',
                reason_zh='桓玄逼晋安帝禅位，自称楚帝（404年1月1日）；刘裕起兵逐之出建康，同年6月19日被杀：约五月，不足I3所要求之一年；东晋时段不因此中断（§3.3a）。筛选C075，改于B4而非G2记录（S93）', source='enwiki')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
def rows(pid, spec):
    assert len(PH[pid]) == len(spec), (pid, len(PH[pid]), len(spec))
    for sid, x in zip(PH[pid], spec):
        M(sid, *x)
WEIP = ('Registered population of Wei in 263: 663,423 households and 4,432,881 people (Tongdian, as reported in enwiki; not read); registers under-count',
        '263年魏在籍户口：663,423户，4,432,881口（《通典》，据英文维基；未读原文）；户籍低估实际人口')
rows(WEI, [
    (2093.4, 238, *G, 4.43, 238, 'estimate', 'enwiki', 'disputed', f'{CL}: 238–262 snapshot (2,078 in 224–237; legacy 2,910). Population: {WEIP[0]}; applied to the earlier phases.', f'Cliopatria（gis）：238—262年快照（224—237年207.8万；旧值291万）。人口：{WEIP[1]}；用于前期。'),
    (2093.4, 240, *G, 4.43, 240, 'estimate', 'enwiki', 'disputed', f'{CL}: 238–262 snapshot. Population: {WEIP[0]}.', f'Cliopatria（gis）：238—262年快照。人口：{WEIP[1]}。'),
    (2973.4, 263, *G, 5.37, 263, 'derived', 'enwiki', 'disputed', f'{CL}: 263–264 snapshot, with Shu (a value near the A/B boundary of 3 M km²). Population: Wei\'s 4.43 M and Shu\'s 0.94 M at its surrender (263); {WEIP[0]}.',
     f'Cliopatria（gis）：263—264年快照，含蜀（接近300万平方公里之A/B界）。人口：魏443万加蜀降时94万（263年）；{WEIP[1]}。')])
SHUP = ('At the surrender (263): 280,000 households, 940,000 people, 102,000 soldiers and 40,000 officials, 1.08 M in all (Sanguozhi annotation, as reported in enwiki; not read)',
        '降时（263年）：28万户，94万口，带甲将士10.2万，吏4万，合计108万（《三国志》注，据英文维基；未读原文）')
rows(SHU, [
    (880.4, 224, *G, 1.08, 230, 'estimate', 'enwiki', 'disputed', f'{CL}: 224–237 snapshot (legacy 1,060). Population: {SHUP[0]}; applied to the earlier phase.', f'Cliopatria（gis）：224—237年快照（旧值106万）。人口：{SHUP[1]}；用于前期。'),
    (879.6, 238, *G, 1.08, 263, 'published', 'enwiki', 'probable', f'{CL}: 238–262 snapshot. Population: {SHUP[0]}.', f'Cliopatria（gis）：238—262年快照。人口：{SHUP[1]}。')])
WUP = ('At the surrender (280): 523,000 households, 2.3 M people, 230,000 soldiers and 32,000 officials, 2.56 M in all (as reported in enwiki; not read)',
       '降时（280年）：52.3万户，230万口，兵23万，吏3.2万，合计256万（据英文维基；未读原文）')
rows(WU, [
    (1399.6, 238, *G, 2.56, 240, 'estimate', 'enwiki', 'disputed', f'{CL}: 238–262 snapshot (609 in 207–237, before the south was mapped; legacy 1,450). Population: {WUP[0]}; applied to the earlier phases.',
     f'Cliopatria（gis）：238—262年快照（207—237年60.9万，南方未计；旧值145万）。人口：{WUP[1]}；用于前期。'),
    (1399.8, 263, *G, 2.56, 260, 'estimate', 'enwiki', 'disputed', f'{CL}: 263–269 snapshot. Population: {WUP[0]}.', f'Cliopatria（gis）：263—269年快照。人口：{WUP[1]}。'),
    (1399.8, 270, *G, 2.56, 280, 'published', 'enwiki', 'probable', f'{CL}: 270–282 snapshot. Population: {WUP[0]}.', f'Cliopatria（gis）：270—282年快照。人口：{WUP[1]}。')])
JC = ('The census of 280: 2,459,840 households and 16,163,863 people (Seshat; enwiki)', '280年户口：2,459,840户，16,163,863口（Seshat；英文维基）')
rows(WJ, [
    (2973.3, 266, *G, 5.37, 266, 'derived', 'enwiki', 'disputed', f'{CL}: "Western Jin" 265–282 snapshot, before Wu. Population: Wei\'s and Shu\'s registers of 263 (4.43 + 0.94 M); the census of 280 counted far more, so registers under-count.',
     'Cliopatria（gis）：“西晋”265—282年快照，未含吴。人口：263年魏、蜀户籍（443万+94万）；280年户口远多于此，故户籍低估。'),
    (4373.5, 283, *G, 16.16, 280, 'published', 'seshat;enwiki', 'probable', f'{CL}: 283–286 snapshot after the conquest of Wu (legacy 5,430). Population: {JC[0]}.', f'Cliopatria（gis）：灭吴后283—286年快照（旧值543万）。人口：{JC[1]}。'),
    (4371.1, 291, *G, 16.16, 300, 'estimate', 'seshat;enwiki', 'disputed', f'{CL}: 287–305 snapshot. Population: {JC[0]}, carried over (no later count).', f'Cliopatria（gis）：287—305年快照。人口：{JC[1]}，沿用（无后来户口）。'),
    (2950.8, 306, *G, 10.9, 310, 'derived', 'seshat;enwiki', 'disputed', f'{CL}: 306–307 snapshot. Population derived: 16.16 M × 2,951/4,373.', 'Cliopatria（gis）：306—307年快照。人口推算：1616万×295.1/437.4。')])
EJN = ('No census survives; the Liu Song census of 464 (906,870 households, 5.17 M people, as reported in enwiki) frames the estimate', '无户口留存；以刘宋464年户口（906,870户，517万口，据英文维基）为参照估计')
EJC = '"Western Jin" entity, which continues as Eastern Jin to 425'
rows(EJ, [
    (2401.9, 324, 'gis', 'cliopatria', 'disputed', 4.5, 320, 'estimate', 'enwiki', 'disputed', f'{CL}: {EJC}, 324–336 snapshot (2,708 in 313–323 still draws northern claims; legacy 2,200). Population estimate: {EJN[0]}.',
     f'Cliopatria（gis）：“西晋”实体延为东晋至425年，324—336年快照（313—323年270.8万仍计北方名义领土；旧值220万）。人口估计：{EJN[1]}。'),
    (2401.9, 330, 'gis', 'cliopatria', 'disputed', 4.5, 330, 'estimate', 'enwiki', 'disputed', f'{CL}: {EJC}, 324–336 snapshot (1,889 in 337–346). Population estimate: {EJN[0]}.', f'Cliopatria（gis）：324—336年快照（337—346年188.9万）。人口估计：{EJN[1]}。'),
    (2340.1, 350, 'gis', 'cliopatria', 'disputed', 5.0, 350, 'estimate', 'enwiki', 'disputed', f'{CL}: {EJC}, 347–370 snapshot with Sichuan. Population estimate: {EJN[0]}.', f'Cliopatria（gis）：347—370年快照，含蜀地。人口估计：{EJN[1]}。'),
    (2016.8, 373, 'gis', 'cliopatria', 'disputed', 5.0, 380, 'estimate', 'enwiki', 'disputed', f'{CL}: {EJC}, 373–382 snapshot after the loss of Sichuan. Population estimate: {EJN[0]}.', f'Cliopatria（gis）：失蜀后373—382年快照。人口估计：{EJN[1]}。'),
    (2537.4, 384, 'gis', 'cliopatria', 'disputed', 5.0, 390, 'estimate', 'enwiki', 'disputed', f'{CL}: {EJC}, 383–386 snapshot after the Fei River. Population estimate: {EJN[0]}.', f'Cliopatria（gis）：淝水之战后383—386年快照。人口估计：{EJN[1]}。'),
    (2923.5, 417, 'gis', 'cliopatria', 'disputed', 5.2, 418, 'estimate', 'enwiki', 'disputed', f'{CL}: {EJC}, 417–425 snapshot (Guanzhong held 417–418). Population estimate: {EJN[0]}.', f'Cliopatria（gis）：417—425年快照（417—418年据关中）。人口估计：{EJN[1]}。')])
rows(HZ, [
    (900, 316, 'estimate', 'cliopatria;enwiki', 'disputed', 2.5, 316, 'estimate', 'enwiki', 'disputed',
     'Area: median of three values (standards §7b D10): Cliopatria\'s 648 thousand km² (311–336, the western part only), an estimate of 0.9 M (Shanxi, Guanzhong, northern Henan and Shi Le\'s conquests in Hebei and Shandong) and enwiki\'s 2.0 M (316). Population estimate (legacy 2.5 M).',
     '面积：三值之中位数（§7b D10）：Cliopatria 64.8万平方公里（311—336年，仅西部）、估计90万（山西、关中、河南北部及石勒所取河北、山东）与英文维基200万（316年）。人口估计（旧值250万）。'),
    (648.2, 324, 'gis', 'cliopatria', 'disputed', 1.5, 325, 'estimate', 'enwiki', 'disputed', f'{CL}: 324–336 snapshot (it still includes Shanxi, held by Shi Le after 319). Population estimate.', 'Cliopatria（gis）：324—336年快照（仍含319年后为石勒所据之山西）。人口估计。')])
rows(CH, [
    (451.8, 320, 'gis', 'cliopatria', 'probable', 1.5, 320, 'estimate', 'enwiki', 'disputed', f'{CL}: 311–337 snapshot with Hanzhong and Ningzhou (legacy 350). Population estimate (legacy).', 'Cliopatria（gis）：311—337年快照，含汉中与宁州（旧值35万）。人口估计（旧值）。'),
    (451.8, 340, 'gis', 'cliopatria', 'probable', 1.5, 340, 'estimate', 'enwiki', 'disputed', f'{CL}: 338–346 snapshot. Population estimate (legacy).', 'Cliopatria（gis）：338—346年快照。人口估计（旧值）。')])
LZA = ('median of three values (§7b D10): Cliopatria\'s 663 thousand km² (its polygon covers only the western half), an estimate of 1.2 M (Hebei, Shanxi, Shandong, Henan, Guanzhong and eastern Gansu) and enwiki\'s 2.5 M (329)',
       '三值之中位数（§7b D10）：Cliopatria 66.3万平方公里（其多边形仅含西半）、估计120万（河北、山西、山东、河南、关中与甘肃东部）与英文维基250万（329年）')
rows(LZ, [
    (1150, 330, 'estimate', 'cliopatria;enwiki', 'disputed', 6.0, 330, 'estimate', 'enwiki', 'disputed', f'Area: {LZA[0]}, less the lands Shi Hu added later. Population estimate (legacy 6 M).', f'面积：{LZA[1]}，减去石虎后来所增。人口估计（旧值600万）。'),
    (1200, 345, 'estimate', 'cliopatria;enwiki', 'disputed', 8.0, 345, 'estimate', 'enwiki', 'disputed', f'Area: {LZA[0]}. Population estimate: below the 10 M that Former Qin counted in the former Yan lands in 370.', f'面积：{LZA[1]}。人口估计：低于370年前秦在前燕故地所计之一千万。'),
    (1200, 349, 'estimate', 'cliopatria;enwiki', 'disputed', 8.0, 349, 'estimate', 'enwiki', 'disputed', f'Area: as the phase before, at Shi Hu\'s death. Population estimate as before.', '面积：同前期，石虎卒时。人口估计同前。')])
FYP = ('Former Qin\'s count of the conquered state (370): 2,458,969 households and 9,987,935 people (Jin shu, as reported in enwiki; not read)', '前秦灭燕所得户口（370年）：2,458,969户，9,987,935口（《晋书》，据英文维基；未读原文）')
rows(FY, [
    (250, 345, 'estimate', 'enwiki', 'disputed', 1.5, 345, 'estimate', 'enwiki', 'disputed', 'Area estimate: Liaodong, Liaoxi and the lower Liao basin (Cliopatria\'s 498 thousand km² for 337–352 already includes later conquests). Population estimate.',
     '面积估计：辽东、辽西与辽河下游（Cliopatria 337—352年49.8万平方公里已含后来所得）。人口估计。'),
    (772.1, 353, *G, 9.0, 358, 'estimate', 'enwiki', 'disputed', f'{CL}: 353–366 snapshot (legacy 800). Population estimate below the count of 370.', 'Cliopatria（gis）：353—366年快照（旧值80万）。人口估计低于370年户口。'),
    (772.1, 366, *G, 9.99, 370, 'published', 'enwiki', 'probable', f'{CL}: 353–370 snapshots. Population: {FYP[0]}.', f'Cliopatria（gis）：353—370年快照。人口：{FYP[1]}。')])
rows(RW, [(150, 350, 'estimate', 'enwiki', 'disputed', 1.5, 350, 'estimate', 'enwiki', 'disputed', 'Area estimate: Ye and southern Hebei (legacy 350). Population estimate (legacy 3 M; the massacres and flight of 350 cut it).', '面积估计：邺城与河北南部（旧值35万）。人口估计（旧值300万；350年屠戮与流亡锐减）。')])
rows(FL, [
    (305.9, 330, *G, 0.8, 330, 'estimate', 'enwiki', 'disputed', f'{CL}: 324–372 snapshot, the Hexi corridor with Gaochang (legacy 250). Population estimate (legacy 0.5 M; refugees from the east settled in Liang).', 'Cliopatria（gis）：324—372年快照，河西走廊与高昌（旧值25万）。人口估计（旧值50万；东方流民入凉）。'),
    (305.9, 350, *G, 0.8, 350, 'estimate', 'enwiki', 'disputed', f'{CL}: 324–372 snapshot. Population estimate.', 'Cliopatria（gis）：324—372年快照。人口估计。'),
    (306.1, 373, *G, 0.8, 370, 'estimate', 'enwiki', 'disputed', f'{CL}: 373–377 snapshot. Population estimate.', 'Cliopatria（gis）：373—377年快照。人口估计。')])
rows(DAI, [
    (300, 315, 'estimate', 'enwiki', 'disputed', 0.5, 315, 'estimate', 'enwiki', 'disputed', 'Area estimate: the Tuoba lands from the Yinshan to northern Shanxi (no Cliopatria polygon; legacy 500). Population estimate.', '面积估计：阴山至晋北之拓跋地（Cliopatria无多边形；旧值50万）。人口估计。'),
    (400, 360, 'estimate', 'enwiki', 'disputed', 0.6, 360, 'estimate', 'enwiki', 'disputed', 'Area estimate: Shiyijian\'s realm "from the Dai valley to the desert" (no Cliopatria polygon). Population estimate.', '面积估计：什翼犍之国（Cliopatria无多边形）。人口估计。')])
rows(CHC, [
    (30, 310, 'estimate', 'enwiki', 'disputed', 0.1, 310, 'estimate', 'enwiki', 'disputed', 'Area estimate: the Chouchi mountains and Wudu (no Cliopatria polygon; legacy 50). Population estimate: Yang Maosou brought 4,000 households (296).', '面积估计：仇池山与武都（Cliopatria无多边形；旧值5万）。人口估计：杨茂搜率四千家（296年）。'),
    (30, 350, 'estimate', 'enwiki', 'disputed', 0.1, 350, 'estimate', 'enwiki', 'disputed', 'Area estimate (no Cliopatria polygon). Population estimate.', '面积估计（Cliopatria无多边形）。人口估计。')])
TYP = ('enwiki\'s "about 3.3 million at their peak" (legacy 3 M) is not used: over 5 a km² on high pasture', '英文维基“盛时约330万”（旧值300万）不用：高原牧地每平方公里逾5人')
TY_M = [(279.4, 305, *G, 0.1, 305, 'estimate', 'enwiki;beishi96_ws', 'disputed', f'{CL}: 287–305 snapshot (legacy 800). Population estimate: 700 households at the migration (Bei shi), grown by subject Qiang; {TYP[0]}.',
         f'Cliopatria（gis）：287—305年快照（旧值80万）。人口估计：西迁时七百户（《北史》），后附羌人；{TYP[1]}。'),
        (316.5, 430, *G, 0.3, 430, 'estimate', 'enwiki', 'disputed', f'{CL}: 426–438 snapshot. Population estimate; {TYP[0]}.', f'Cliopatria（gis）：426—438年快照。人口估计；{TYP[1]}。'),
        (554.1, 480, *G, 0.5, 480, 'estimate', 'enwiki', 'disputed', f'{CL}: 476–535 snapshot, with Shanshan and Qiemo. Population estimate; {TYP[0]}.', f'Cliopatria（gis）：476—535年快照，含鄯善、且末。人口估计；{TYP[1]}。'),
        (554.9, 602, *G, 0.6, 602, 'estimate', 'enwiki', 'disputed', f'{CL}: 602–627 snapshot. Population estimate; {TYP[0]}.', f'Cliopatria（gis）：602—627年快照。人口估计；{TYP[1]}。'),
        (554.9, 620, *G, 0.5, 620, 'estimate', 'enwiki', 'disputed', f'{CL}: 602–627 snapshot. Population estimate.', 'Cliopatria（gis）：602—627年快照。人口估计。')]
if not TANG_END:
    TY_M.append((553.1, 635, *G, 0.4, 640, 'estimate', 'enwiki', 'disputed', f'{CL}: 634–637 snapshot (354.8 from 641, after Tibet took the south). Population estimate.', 'Cliopatria（gis）：634—637年快照（641年起吐蕃取其南部后35.48万）。人口估计。'))
rows(TYH, TY_M)
KITO = ('Kitō Hiroshi\'s estimates as commonly cited (0.59 M at the end of the Yayoi period, taken as c. 200, and 4.51 M in 725), interpolated linearly; not read', '鬼头宏之估计（弥生末59万，按约200年计；725年451万；通行引述），线性插值；未读原文')
rows(YAM, [
    (120, 390, 'estimate', 'enwiki', 'disputed', 2.0, 390, 'estimate', 'enwiki', 'disputed', f'Area estimate: the keyhole-tomb sphere of the 4th century (Kinai, the Inland Sea and northern Kyushu; legacy 100). Population: {KITO[0]}.', f'面积估计：4世纪前方后圆坟分布圈（畿内、濑户内与北九州；旧值10万）。人口：{KITO[1]}。'),
    (200, 480, 'estimate', 'enwiki', 'disputed', 2.68, 480, 'estimate', 'enwiki', 'disputed', f'Area estimate: Kyushu to the Kanto (the Inariyama and Eta Funayama swords name the same king at both ends). Population: {KITO[0]}.', f'面积估计：九州至关东（稻荷山与江田船山铁剑在两端记同一王）。人口：{KITO[1]}。'),
    (230.1, 540, *G, 3.2, 550, 'estimate', 'enwiki', 'disputed', f'{CL}: "Asuka Japan" 540–704 snapshot. Population: {KITO[0]}.', f'Cliopatria（gis）：“飞鸟日本”540—704年快照。人口：{KITO[1]}。'),
    (230.1, 600, *G, 3.58, 600, 'estimate', 'enwiki', 'disputed', f'{CL}: 540–704 snapshot. Population: {KITO[0]}.', f'Cliopatria（gis）：540—704年快照。人口：{KITO[1]}。'),
    (230.1, 650, *G, 4.02, 660, 'estimate', 'enwiki', 'disputed', f'{CL}: 540–704 snapshot. Population: {KITO[0]}.', f'Cliopatria（gis）：540—704年快照。人口：{KITO[1]}。'),
    (230.1, 690, *G, 4.25, 690, 'estimate', 'enwiki', 'disputed', f'{CL}: 540–704 snapshot. Population: {KITO[0]}.', f'Cliopatria（gis）：540—704年快照。人口：{KITO[1]}。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
d.link_event('E00149', WEI, 'party', 'start', source='enwiki')
ev('Battle of Xiaoting', '夷陵之战', 'evt.battle', 222, 222, [(WU, 'party', 'start'), (SHU, 'party')],
   'Lu Xun burned Liu Bei\'s camps; Sun Quan then broke with Wei and adopted his own era name.', '陆逊火烧刘备连营；孙权随后与魏决裂、自建年号。', src='enwiki;britannica')
ev('Zhuge Liang\'s Southern Campaign', '诸葛亮南征', 'evt.war', 225, 225, [(SHU, 'party')],
   'Zhuge Liang subdued the rebels and peoples of Nanzhong (Yunnan and Guizhou), the source of later troops and revenue.', '诸葛亮平定南中（今云贵）叛乱与诸族，后为兵源与财源。')
ev('Zhuge Liang\'s Northern Expeditions', '诸葛亮北伐', 'evt.war', 228, 234, [(SHU, 'party', 'phase'), (WEI, 'party')],
   'Five campaigns from Hanzhong against Wei; defeat at Jieting (228), stalemate at Wuzhang Plains, where Zhuge Liang died (234).', '自汉中五次伐魏；街亭之败（228年），五丈原相持，诸葛亮卒于军中（234年）。')
ev('Sima Yi\'s Liaodong campaign', '司马懿平辽东', 'evt.invasion', 238, 238, [(WEI, 'party')],
   'Sima Yi destroyed Gongsun Yuan\'s Yan at Xiangping; Wei took Liaodong, Lelang and Daifang.', '司马懿于襄平灭公孙渊之燕；魏得辽东、乐浪、带方。')
ev('Two Palaces Incident', '二宫之争', 'evt.succession', 241, 250, [(WU, 'party')],
   'Factions of the crown prince Sun He and Prince Sun Ba split the court; Sun Quan deposed one and forced the other to suicide (250).', '太子孙和与鲁王孙霸两派分裂朝廷；孙权废一赐死一（250年）。')
ev('Incident at the Gaoping Tombs', '高平陵之变', 'evt.coup', 249, 249, [(WEI, 'party', 'phase')],
   'While Cao Shuang escorted the emperor to the tombs, Sima Yi seized Luoyang; Cao Shuang surrendered and was executed with his clan.', '曹爽奉帝谒高平陵，司马懿据洛阳；曹爽出降，夷三族。')
ev('Three Rebellions in Shouchun', '淮南三叛', 'evt.revolt', 251, 258, [(WEI, 'party'), (WU, 'party')],
   'Wang Ling (251), Guanqiu Jian and Wen Qin (255) and Zhuge Dan with Wu\'s help (257–258) rose against the Sima and were crushed.', '王凌（251年）、毌丘俭与文钦（255年）、诸葛诞联吴（257—258年）先后起兵反司马氏，皆败。')
ev('Jiang Wei\'s Northern Expeditions', '姜维北伐', 'evt.war', 247, 262, [(SHU, 'party'), (WEI, 'party')], 'Eleven campaigns from Shu against Wei that exhausted Shu without lasting gains.', '十一次伐魏，耗尽蜀国而无持久所得。')
ev('Sun Lin\'s deposition of Sun Liang', '孙綝废孙亮', 'evt.coup', 258, 258, [(WU, 'party')], 'The regent deposed the young emperor; Sun Xiu, whom he enthroned, executed him months later.', '权臣孙綝废少帝孙亮；其所立孙休数月后诛之。')
ev('Killing of Cao Mao', '高贵乡公之死', 'evt.assassination', 260, 260, [(WEI, 'party')], 'The emperor led his guards against Sima Zhao and was killed by Cheng Ji.', '曹髦率宿卫讨司马昭，为成济所弑。')
ev('Conquest of Shu by Wei', '魏灭蜀之战', 'evt.invasion', 263, 263, [(SHU, 'party', 'end'), (WEI, 'party')],
   'Zhong Hui pinned Jiang Wei at Jiange while Deng Ai crossed the mountains by Yinping; Liu Shan surrendered at Chengdu.', '钟会困姜维于剑阁，邓艾偷渡阴平；刘禅于成都出降。', src='enwiki;britannica')
ev('Abdication of Cao Huan', '魏晋禅代', 'evt.succession', 266, 266, [(WEI, 'party', 'end'), (WJ, 'party', 'start')],
   'Cao Huan yielded the throne to Sima Yan, who founded Jin (4–8 February 266).', '曹奂禅位于司马炎，晋朝建立（266年2月4—8日）。', src='enwiki;britannica')
ev('Taishi Code', '泰始律', 'evt.constitution', 268, 268, [(WJ, 'party')], 'The Jin code of laws promulgated in 268, the model for later codes.', '268年颁行之晋律，为后世法典所宗。')
ev('Conquest of Wu by Jin', '晋灭吴之战', 'evt.invasion', 279, 280, [(WU, 'party', 'end'), (WJ, 'party', 'phase')],
   'Six Jin armies and Wang Jun\'s fleet from Sichuan converged on Jianye; Sun Hao surrendered and China was reunified.', '晋六路大军与王濬蜀中水师会于建业；孙皓出降，天下统一。', src='enwiki;britannica')
ev('War of the Eight Princes', '八王之乱', 'evt.civil_war', 291, 306, [(WJ, 'party', 'phase')],
   'From Empress Jia\'s coup (291) the imperial princes fought each other for control of Emperor Hui until Sima Yue prevailed (306).', '自贾后政变（291年）起，宗室诸王争夺对惠帝之控制，至司马越获胜（306年）。', src='enwiki;britannica')
ev('Upheaval of the Five Barbarians', '五胡乱华', 'evt.war', 304, 316, [(HZ, 'party', 'start'), (CH, 'party', 'start'), (WJ, 'affected')],
   'The risings of the Xiongnu under Liu Yuan and the Ba-Di under Li Xiong (304) began the Sixteen Kingdoms and ended the Western Jin in the north.', '刘渊之匈奴与李雄之巴氐起兵（304年），开十六国之始，终结西晋在北方之统治。')
ev('Disaster of Yongjia', '永嘉之乱', 'evt.invasion', 311, 311, [(WJ, 'affected'), (HZ, 'party')],
   'Shi Le annihilated the Jin field army and Liu Yao and Wang Mi sacked Luoyang, capturing Emperor Huai.', '石勒歼灭晋军主力，刘曜、王弥攻陷洛阳，俘晋怀帝。', src='enwiki;britannica')
ev('Fall of Chang\'an', '长安陷落', 'evt.siege', 316, 316, [(WJ, 'party', 'end'), (HZ, 'party')], 'Liu Yao besieged Chang\'an until the starving court of Emperor Min surrendered.', '刘曜围长安，晋愍帝饥困出降。')
ev('Jin Zhun\'s coup', '靳准之乱', 'evt.coup', 318, 318, [(HZ, 'party', 'phase')],
   'The consort kinsman Jin Zhun killed Liu Can and the Liu house at Pingyang; Liu Yao and Shi Le destroyed him.', '外戚靳准于平阳杀刘粲及刘氏宗族；刘曜、石勒合讨灭之。')
ev('Wang Dun\'s rebellion', '王敦之乱', 'evt.revolt', 322, 324, [(EJ, 'party')], 'The general Wang Dun took Jiankang (322) and dominated the court; his second rising failed on his death (324).', '大将军王敦攻入建康（322年）挟制朝廷；再次起兵时病卒而败（324年）。')
ev('Han-Zhao invasion of Chouchi', '汉赵伐仇池', 'evt.invasion', 322, 322, [(CHC, 'affected', 'phase'), (HZ, 'party')],
   'Liu Yao forced Yang Nandi to submit; Chouchi\'s rulers were reduced to Prince of Wudu and Duke of Chouchi.', '刘曜迫杨难敌臣服；仇池君主降为武都王、仇池公。')
ev('Su Jun\'s rebellion', '苏峻之乱', 'evt.revolt', 327, 328, [(EJ, 'party', 'phase')], 'The general Su Jun sacked Jiankang and held the boy emperor until Tao Kan and Wen Jiao crushed him (328).', '苏峻攻陷建康、挟持幼帝，至陶侃、温峤讨平（328年）。')
ev('Battle of Luoyang', '洛阳之战', 'evt.battle', 328, 329, [(HZ, 'party', 'end'), (LZ, 'party')],
   'Shi Le routed and captured Liu Yao outside Luoyang (January 329); his sons fled to Shanggui, which fell later in 329.', '石勒于洛阳城外大破并擒获刘曜（329年1月）；其子奔上邽，同年陷落。')
ev('Li Shou\'s coup', '李寿政变', 'evt.coup', 338, 338, [(CH, 'party')], 'Li Shou overthrew Li Qi and renamed the state Han.', '李寿推翻李期，改国号汉。')
ev('Siege of Jicheng', '棘城之战', 'evt.siege', 338, 338, [(FY, 'party'), (LZ, 'party')],
   'Shi Hu besieged Murong Huang\'s capital after their joint destruction of the Duan; the Yan army routed the retreating Zhao troops.', '石虎与慕容皝共灭段部后围棘城；燕军追击败退之赵军。')
ev('Former Yan destruction of the Yuwen', '前燕灭宇文部', 'evt.invasion', 344, 344, [(FY, 'party')], 'Murong Huang destroyed the Yuwen Xianbei and annexed their people.', '慕容皝攻灭宇文鲜卑，收其部众。')
ev('Huan Wen\'s conquest of Cheng-Han', '桓温灭成汉', 'evt.invasion', 347, 347, [(CH, 'party', 'end'), (EJ, 'party', 'phase')], 'Huan Wen marched up the Yangtze and took Chengdu; Li Shi surrendered.', '桓温溯江西上，攻克成都；李势出降。', src='enwiki;britannica')
ev('Later Zhao attacks on Former Liang', '后赵攻前凉', 'evt.war', 347, 349, [(FL, 'party'), (LZ, 'party')], 'Xie Ai repelled the Later Zhao invasions of Hexi for Zhang Chonghua.', '谢艾为张重华击退后赵对河西之进攻。')
ev('Wei–Jie war', '冉闵杀胡', 'evt.war', 350, 351, [(RW, 'party', 'start'), (LZ, 'party', 'end')],
   'Ran Min killed Shi Jian, proclaimed Wei and ordered the slaughter of the Jie and other non-Chinese at Ye; war with Shi Zhi ended in Shi Zhi\'s death (351).', '冉闵杀石鉴，建魏，于邺下令屠戮羯人等胡人；与石祇交战，至石祇被杀（351年）。')
ev('Battle of Liantai', '廉台之战', 'evt.battle', 352, 352, [(RW, 'party', 'end'), (FY, 'party')], 'Murong Ke\'s cavalry captured Ran Min; Ye surrendered months later.', '慕容恪骑兵擒冉闵；数月后邺城投降。')
ev('Zhang Zuo\'s usurpation', '张祚篡位', 'evt.coup', 353, 355, [(FL, 'party')], 'The regent Zhang Zuo deposed Zhang Yaoling, proclaimed himself King of Liang and was killed by his generals (355).', '辅政张祚废张曜灵，自称凉王，为诸将所杀（355年）。', src='enwiki;taipingyulan124_ws')
ev('Huan Wen\'s northern expeditions', '桓温北伐', 'evt.war', 354, 369, [(EJ, 'party'), (FY, 'party')],
   'Huan Wen reached Guanzhong (354), recovered Luoyang (356) and was routed by Former Yan at Fangtou (369).', '桓温进至关中（354年），收复洛阳（356年），枋头为前燕所败（369年）。')
ev('Battle of the Fei River', '淝水之战', 'evt.battle', 383, 383, [(EJ, 'party', 'phase'), (FQIN, 'party')],
   'Xie Xuan\'s Beifu army routed Fu Jian\'s far larger Former Qin army, saving the south and breaking Former Qin.', '谢玄北府兵大破苻坚数倍之前秦军，保全江南，前秦瓦解。', src='enwiki;britannica')
ev('Sun En rebellion', '孙恩之乱', 'evt.revolt', 399, 402, [(EJ, 'party')], 'A Daoist-led rising of the coastal commanderies of Zhejiang, fought by Liu Laozhi and Liu Yu.', '浙东沿海诸郡道教徒起事，刘牢之、刘裕讨之。')
ev('Huan Xuan\'s usurpation', '桓玄篡位', 'evt.coup', 403, 404, [(EJ, 'party', 'phase')],
   'Huan Xuan took the throne as emperor of Chu (1 January 404); Liu Yu\'s rising restored Jin within months.', '桓玄称楚帝（404年1月1日）；刘裕起兵，数月内复晋。')
ev('Liu Yu\'s northern expeditions', '刘裕北伐', 'evt.war', 409, 417, [(EJ, 'party')], 'Liu Yu conquered Southern Yan (410) and Later Qin, taking Luoyang and Chang\'an (417).', '刘裕灭南燕（410年）、后秦，收复洛阳、长安（417年）。')
ev('Abdication of Emperor Gong of Jin', '晋宋禅代', 'evt.succession', 420, 420, [(EJ, 'party', 'end'), (SONG, 'party')], 'Emperor Gong yielded the throne to Liu Yu, who founded Song.', '晋恭帝禅位于刘裕，宋朝建立。', src='enwiki;britannica')
ev('Tuoba Liuxiu\'s revolt', '拓跋六脩之乱', 'evt.revolt', 316, 316, [(DAI, 'party')], 'Yilu\'s eldest son, passed over for the succession, killed his father; Pugen killed him in turn.', '猗卢长子因失嗣位而弑父；普根又杀之。')
ev('Former Qin conquest of Former Yan', '前秦灭前燕', 'evt.invasion', 370, 370, [(FY, 'party', 'end'), (FQIN, 'party')], 'Wang Meng routed Murong Ping at Lushan and took Ye; Murong Wei was captured.', '王猛于潞川大破慕容评，攻克邺城，俘慕容暐。')
ev('Conquest of Chouchi by Former Qin', '前秦灭仇池', 'evt.invasion', 371, 371, [(CHC, 'party', 'end'), (FQIN, 'party')], 'Fu Ya defeated Yang Cuan at Jiuxia and the people of Chouchi were moved to Guanzhong.', '苻雅于鹫峡大败杨篡，仇池之民徙关中。')
ev('Former Qin conquest of Former Liang', '前秦灭前凉', 'evt.invasion', 376, 376, [(FL, 'party', 'end'), (FQIN, 'party')], 'Former Qin armies took Guzang and Zhang Tianxi surrendered.', '前秦军攻克姑臧，张天锡出降。')
ev('Former Qin conquest of Dai', '前秦灭代', 'evt.invasion', 376, 376, [(DAI, 'party', 'end'), (FQIN, 'party')], 'Former Qin invaded; Shiyijian was killed amid a palace murder and Qin took Yunzhong.', '前秦来伐；什翼犍死于宫廷变乱，秦取云中。')
ev('Capture of Helian Ding', '吐谷浑擒赫连定', 'evt.battle', 431, 431, [(TYH, 'party', 'phase')],
   'Mugui\'s army intercepted the Xia ruler Helian Ding crossing the Yellow River and handed him to Northern Wei.', '慕璝截击渡河之夏主赫连定，送交北魏。')
ev('Northern Wei invasion of Tuyuhun', '北魏伐吐谷浑', 'evt.invasion', 445, 445, [(TYH, 'affected'), (NWEI, 'party')], 'Wei armies struck the Tuyuhun heartland; Muliyan fled west to Khotan.', '北魏军深入吐谷浑腹地；慕利延西走于阗。')
ev('Sui conquest of Tuyuhun', '隋炀帝西征吐谷浑', 'evt.invasion', 608, 609, [(TYH, 'party', 'end' if GAP else 'phase'), (SUI, 'party')],
   'With the Tiele, then under Emperor Yang himself, Sui drove Fuyun from his lands and set up four commanderies.', '隋先借铁勒、后由炀帝亲征，逐伏允，置四郡。')
ev('Emperor Taizong\'s campaign against Tuyuhun', '唐灭吐谷浑之战', 'evt.invasion', 634, 635, [(TYH, 'party', 'end' if TANG_END else 'phase'), (TANG, 'party')],
   'Li Jing\'s army pursued Fuyun across the Kokonor; Fuyun was killed and Tang installed Murong Shun.', '李靖军追伏允越青海；伏允被杀，唐立慕容顺。')
if not TANG_END:
    ev('Tibetan invasion of Tuyuhun', '吐蕃灭吐谷浑', 'evt.invasion', 660, 663, [(TYH, 'party', 'end'), (TIB, 'party')], 'Tibet destroyed the Tuyuhun army; Nuohebo fled to Tang\'s Liangzhou.', '吐蕃大破吐谷浑；诺曷钵奔唐凉州。')
ev('Goguryeo–Yamato War', '倭与高句丽之战', 'evt.war', 391, 404, [(YAM, 'party', 'phase'), (GG, 'party'), (BJ, 'party')],
   'The Gwanggaeto stele records Wa crossing the sea (391), allied with Baekje, and defeated by Goguryeo (400, 404).', '广开土王碑载倭渡海（391年），与百济联合，为高句丽所败（400、404年）。')
ev('Iwai Rebellion', '磐井之乱', 'evt.revolt', 527, 528, [(YAM, 'party')], 'Iwai of Tsukushi blocked an army bound for Korea and was defeated (Nihon shoki).', '筑紫磐井阻遏渡海援军，兵败（《日本书纪》）。')
ev('Introduction of Buddhism to Japan', '佛教公传', 'evt.conversion', 552, 552, [(YAM, 'party'), (BJ, 'party')], 'King Seong of Baekje sent a Buddha image and sutras (Nihon shoki 552; Gangōji engi 538).', '百济圣王献佛像经论（《日本书纪》552年；《元兴寺缘起》538年）。')
ev('Soga–Mononobe conflict', '丁未之乱', 'evt.civil_war', 587, 587, [(YAM, 'party', 'phase')], 'Soga no Umako and the princes destroyed Mononobe no Moriya; the Soga dominated the court.', '苏我马子与诸皇子灭物部守屋；苏我氏主导朝政。')
ev('Seventeen-article constitution', '十七条宪法', 'evt.constitution', 604, 604, [(YAM, 'party')], 'Moral injunctions for officials attributed to Prince Shōtoku (Nihon shoki).', '《日本书纪》所载圣德太子为官吏所定之训诫。')
ev('Isshi incident', '乙巳之变', 'evt.coup', 645, 645, [(YAM, 'party', 'phase')], 'Prince Naka no Ōe and Nakatomi no Kamatari killed Soga no Iruka at court; the Taika reforms followed.', '中大兄皇子与中臣镰足于宫中诛苏我入鹿；继以大化改新。', src='enwiki;britannica')
ev('Jinshin War', '壬申之乱', 'evt.civil_war', 672, 672, [(YAM, 'party', 'phase')], 'Prince Ōama defeated the Ōmi court of Emperor Kōbun and took the throne as Tenmu.', '大海人皇子击败弘文天皇之近江朝廷，即位为天武天皇。', src='enwiki;britannica')
ev('Taihō Code', '大宝律令', 'evt.constitution', 701, 701, [(YAM, 'party', 'end'), (NARA, 'party', 'start')], 'The first complete ritsuryō code, with the state name Nihon.', '首部完备之律令法典，国号日本。', src='enwiki;britannica')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(WEI, 'Cao Wei', 'same', 'Q320930', 'Snapshots 224–264', '快照为224—264年'),
      (WEI, 'Cao Cao', 'part', 'Q204077', 'Cliopatria\'s Cao Cao domain (197–223) runs into Wei\'s first years; its earlier part is Eastern Han under Cao Cao (P00147)', 'Cliopatria之曹操实体（197—223年）延及魏初；其前段属曹操治下之东汉（P00147）'),
      (SHU, 'Shu Han', 'same', 'Q320925', 'Snapshots 224–262', '快照为224—262年'),
      (WU, 'Eastern Wu', 'same', 'Q274488', 'Snapshots 207–282; before 222 Sun Quan\'s domain inside Eastern Han', '快照为207—282年；222年以前为东汉内孙权之领地'),
      (WJ, 'Western Jin', 'part', 'Q7352', 'Cliopatria\'s "Western Jin" (265–425) includes Eastern Jin', 'Cliopatria之“西晋”（265—425年）包括东晋'),
      (EJ, 'Western Jin', 'part', 'Q7352', 'Eastern Jin is the 317–420 part of Cliopatria\'s "Western Jin" entity', '东晋为Cliopatria“西晋”实体之317—420年部分'),
      (HZ, 'Former Zhao', 'same', 'Q1574107', 'Snapshots 306–336', '快照为306—336年'),
      (CH, 'Cheng Han', 'same', 'Q1069905', 'Snapshots 306–346', '快照为306—346年'),
      (LZ, 'Later Zhao', 'same', 'Q2314907', 'Snapshots 337–352; its polygon covers only the western half of the state', '快照为337—352年；其多边形仅覆盖西半'),
      (FY, 'Former Yan', 'same', 'Q1472004', 'Snapshots 337–370', '快照为337—370年'),
      (FL, 'Former Liang', 'same', 'Q943392', 'Snapshots 324–377', '快照为324—377年'),
      (TYH, 'Tuyuhun', 'same', 'Q1196201', 'Snapshots 287–665', '快照为287—665年'),
      (YAM, 'Asuka Japan', 'contains', 'Q210688', 'Snapshots 540–709; the years from 701 belong to Japan (P00303)', '快照为540—709年；701年以后属日本（P00303）')]
for pid, name, rel, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han (P00124-02), #2 Tang (P00266-05),
#     #6 Western Qin (P00188-02), #12 Rouran (P00201-02); S90a Military yardstick). Duration/Area/Population computed.
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
RAT = {}
RAT[WEI] = [
    dict(econ=G('B', 'Military-agricultural colonies (tuntian) revived farming in the war-torn north.', '屯田制恢复饱经战乱之北方农业。'),
         mil=G('B', 'Held off Shu and Wu; repelled Zhuge Liang and took Liaodong (238).', '抵御蜀、吴；击退诸葛亮，平辽东（238年）。'),
         cult=G('B', 'Cao Pi\'s Discourse on Literature and Cao Zhi\'s poetry.', '曹丕《典论·论文》与曹植之诗。'),
         tech=G('B', 'Ma Jun\'s south-pointing chariot and improved looms.', '马钧之指南车与改良织机。'),
         gov=G('B', 'The nine-rank system (220) and a strengthened Secretariat.', '九品中正制（220年）与强化之中书。'), soc=G('C', 'Hereditary military households and heavy levies.', '世袭兵户与繁重征发。')),
    dict(econ=G('B', 'Tuntian and canal works on the Huai frontier.', '淮河前线之屯田与漕渠。'),
         mil=G('B', 'Sacked Hwando (244) but Cao Shuang\'s Shu campaign failed (244).', '攻破丸都（244年），然曹爽伐蜀无功（244年）。'),
         cult=G('B', 'Zhengshi Xuanxue: Wang Bi and He Yan reinterpreted the classics.', '正始玄学：王弼、何晏重释经典。'),
         tech=G('B', 'Ma Jun\'s devices and continued water engineering.', '马钧之器械与持续之水利。'),
         gov=G('C', 'A regency split between the Cao and Sima factions.', '曹、司马两派分掌之辅政。'), soc=ORD),
    dict(econ=G('B', 'The northern economy recovered; Deng Ai\'s Huai river colonies.', '北方经济恢复；邓艾淮河屯田。'),
         mil=G('A', 'Crushed three Shouchun revolts and conquered Shu (263).', '平淮南三叛，灭蜀（263年）。'),
         cult=G('B', 'The Seven Sages of the Bamboo Grove; Ji Kang and Ruan Ji.', '竹林七贤；嵇康、阮籍。'),
         tech=G('B', 'Liu Hui\'s commentary on the Nine Chapters (263), with his value of pi.', '刘徽注《九章算术》（263年）及其圆周率。'),
         gov=G('C', 'The Sima ruled through puppet emperors, purging opponents.', '司马氏挟傀儡皇帝执政，诛除异己。'), soc=ORD)]
RAT[SHU] = [
    dict(econ=G('C', 'Sichuan farming, salt and the Shu brocade trade.', '蜀中农业、盐业与蜀锦贸易。'), mil=G('C', 'Lost at Xiaoting (222); the southern campaign won, the northern ones stalled.', '夷陵之败（222年）；南征成功，北伐无功。'),
         cult=G('C', 'Zhuge Liang\'s memorials; little else.', '诸葛亮之表文；余少。'), tech=G('B', 'Zhuge Liang\'s repeating crossbow and wooden-ox supply carts.', '诸葛亮之连弩与木牛流马。'),
         gov=G('B', 'Zhuge Liang\'s strict, even-handed administration.', '诸葛亮严明公正之治理。'), soc=ORD),
    dict(econ=G('C', 'An economy strained by Jiang Wei\'s campaigns.', '为姜维北伐所困之经济。'), mil=G('C', 'Jiang Wei\'s campaigns gained nothing; Wei conquered Shu (263).', '姜维北伐无所得；为魏所灭（263年）。'),
         cult=ORD, tech=STD, gov=G('C', 'Jiang Wan and Fei Yi governed well; the eunuch Huang Hao later prevailed.', '蒋琬、费祎善治；后宦官黄皓用事。'), soc=ORD)]
RAT[WU] = [
    dict(econ=G('B', 'Opened Jiangnan to farming; sea trade with Funan and Linyi.', '开发江南农业；与扶南、林邑海上通商。'), mil=G('B', 'Won at Xiaoting (222) and Shiting (228).', '夷陵（222年）、石亭（228年）之胜。'),
         cult=ORD, tech=G('B', 'Large ocean-going ships and early Yue celadon.', '大型海船与早期越窑青瓷。'),
         gov=G('C', 'Rule shared with the great southern clans; the two-palaces dispute.', '与江东大族共治；二宫之争。'), soc=ORD),
    dict(econ=G('C', 'An ordinary agrarian economy.', '一般农业经济。'), mil=G('C', 'Zhuge Ke\'s siege of Hefei failed (253).', '诸葛恪围合肥失败（253年）。'), cult=ORD,
         tech=G('B', 'Shipbuilding and celadon kilns.', '造船与青瓷窑。'), gov=G('D', 'Regents killed one another and deposed an emperor (258).', '权臣相杀，废立皇帝（258年）。'), soc=ORD),
    dict(econ=G('C', 'Burdened by palace building and levies.', '为宫室营造与征发所累。'), mil=G('D', 'Collapsed before Jin\'s invasion (280).', '晋军来伐时土崩瓦解（280年）。'), cult=ORD, tech=STD,
         gov=G('D', 'Sun Hao\'s purges and arbitrary rule.', '孙皓滥杀与专断。'), soc=G('D', 'Heavy levies and terror at court.', '征发繁重，朝廷恐怖。'))]
RAT[WJ] = [
    dict(econ=G('B', 'A recovering northern economy under a stable court.', '朝局稳定，北方经济恢复。'), mil=G('A', 'Built the fleets and armies that conquered Wu (279–280).', '建造水陆大军，灭吴（279—280年）。'),
         cult=G('B', 'Chen Shou began the Records of the Three Kingdoms.', '陈寿始撰《三国志》。'), tech=G('B', 'Pei Xiu\'s principles of cartography.', '裴秀之“制图六体”。'),
         gov=G('B', 'The Taishi code (268), a model for later codes.', '《泰始律》（268年），后世法典所宗。'), soc=ORD),
    dict(econ=G('A', 'The Taikang prosperity: one empire of 16 million; the land-allotment rules.', '太康之治：一统帝国一千六百万口；占田课田制。'),
         mil=G('B', 'Demobilised the provincial armies after the reunification.', '统一后罢州郡兵。'),
         cult=G('B', 'Zuo Si\'s Three Capitals rhapsody and the Sanguozhi completed.', '左思《三都赋》；《三国志》成书。'), tech=G('B', 'Pei Xiu\'s maps and Huangfu Mi\'s acupuncture canon.', '裴秀之地图与皇甫谧《针灸甲乙经》。'),
         gov=G('B', 'A unified administration, with princes given armies.', '统一之行政，宗室诸王领兵。'), soc=G('C', 'Ordinary for its time; an aristocracy entrenched by the nine ranks.', '当时一般水平；九品制固化门阀。')),
    dict(econ=G('C', 'Disrupted by civil war and famine.', '为内战与饥荒所扰。'), mil=G('C', 'Princes\' armies fought each other.', '诸王军队相互攻伐。'),
         cult=G('B', 'Lu Ji\'s Rhapsody on Literature.', '陆机《文赋》。'), tech=STD, gov=G('D', 'Empress Jia\'s rule and the princes\' wars.', '贾后专权与诸王混战。'), soc=G('D', 'Famine, refugees and massacres.', '饥荒、流民与屠戮。')),
    dict(econ=G('D', 'The north ruined by war; refugees fled south.', '北方毁于战乱；流民南迁。'), mil=G('D', 'Lost Luoyang (311) and Chang\'an (316) to Han-Zhao.', '洛阳（311年）、长安（316年）为汉赵所陷。'),
         cult=ORD, tech=STD, gov=G('D', 'A court without authority over the provinces.', '朝廷无力号令州郡。'), soc=G('D', 'Mass flight and famine.', '大规模流亡与饥荒。'))]
RAT[EJ] = [
    dict(econ=G('C', 'A southern economy absorbing northern refugees.', '吸纳北方流民之南方经济。'), mil=G('C', 'Faced Wang Dun\'s and Su Jun\'s rebellions.', '遭王敦、苏峻之乱。'),
         cult=G('B', 'Ge Hong\'s Baopuzi and Guo Pu\'s works.', '葛洪《抱朴子》与郭璞之作。'), tech=G('B', 'Ge Hong\'s alchemy and medical recipes.', '葛洪之炼丹与医方。'),
         gov=G('C', 'The throne shared with the Wang clan.', '王与马共天下。'), soc=ORD),
    dict(econ=G('B', 'Land reclaimed in Jiangnan; tuduan registration of émigrés.', '开发江南田地；土断编户侨民。'), mil=G('C', 'Northern campaigns came to little.', '北伐收效甚微。'),
         cult=G('B', 'Xuanxue conversation and the rise of southern Buddhism.', '玄学清谈与南方佛教之兴。'), tech=STD, gov=G('C', 'Aristocratic clans ruled by turns.', '门阀轮流执政。'), soc=ORD),
    dict(econ=G('B', 'Recovered Sichuan; a growing south.', '收复蜀地；南方渐盛。'), mil=G('B', 'Took Chengdu (347) and Luoyang (356); routed at Fangtou (369).', '克成都（347年）、复洛阳（356年）；枋头大败（369年）。'),
         cult=G('A', 'Wang Xizhi\'s calligraphy, above all the Lanting Preface (353).', '王羲之书法，以《兰亭集序》（353年）为最。'), tech=STD,
         gov=G('C', 'Huan Wen dominated the court and deposed an emperor (371).', '桓温专权，废立皇帝（371年）。'), soc=ORD),
    dict(econ=G('B', 'A stable southern economy.', '稳定之南方经济。'), mil=G('C', 'Lost Sichuan (373) and Xiangyang (379) to Former Qin.', '蜀地（373年）、襄阳（379年）为前秦所夺。'),
         cult=G('B', 'Gu Kaizhi\'s painting begins; Xie An\'s circle.', '顾恺之绘画始兴；谢安之文士圈。'), tech=STD, gov=G('B', 'Xie An\'s balanced administration and the Beifu army.', '谢安平衡之治与北府兵。'), soc=ORD),
    dict(econ=G('B', 'Recovered lands south of the Yellow River.', '收复黄河以南。'), mil=G('B', 'The Fei River victory (383) over a far larger army.', '淝水之战（383年）以少胜多。'),
         cult=G('A', 'Huiyuan\'s Lushan community, Gu Kaizhi and Faxian\'s journey (399).', '慧远庐山僧团、顾恺之与法显西行（399年）。'), tech=STD,
         gov=G('D', 'Sima Daozi\'s misrule and Huan Xuan\'s usurpation.', '司马道子乱政与桓玄篡位。'), soc=G('D', 'Sun En\'s rebellion ravaged the coast.', '孙恩之乱蹂躏沿海。')),
    dict(econ=G('B', 'Tuduan re-registration (413) restored the tax base.', '义熙土断（413年）恢复税基。'), mil=G('B', 'Liu Yu conquered Southern Yan (410) and Later Qin (417).', '刘裕灭南燕（410年）、后秦（417年）。'),
         cult=G('A', 'Tao Yuanming\'s poetry; Faxian\'s return with scriptures (412).', '陶渊明之诗；法显携经归国（412年）。'), tech=STD,
         gov=G('B', 'Liu Yu restored order and curbed the great clans.', '刘裕整饬秩序，抑制豪族。'), soc=ORD)]
RAT[HZ] = [
    dict(econ=G('D', 'A war economy living on plunder.', '依赖掳掠之战争经济。'), mil=G('A', 'Destroyed the Western Jin: Luoyang (311) and Chang\'an (316) taken.', '灭西晋：陷洛阳（311年）、破长安（316年）。'),
         cult=ORD, tech=STD, gov=G('C', 'A Han-style court beside a Grand Chanyu\'s office for the tribes.', '汉式朝廷与统胡人之大单于台并立。'), soc=G('D', 'Massacres and famine in the north.', '北方屠戮与饥荒。')),
    dict(econ=G('D', 'Guanzhong ruined by war.', '关中毁于战乱。'), mil=G('C', 'Lost the east to Shi Le and fell at Luoyang (329).', '东部失于石勒，洛阳兵败（329年）。'),
         cult=G('C', 'Liu Yao founded an academy at Chang\'an.', '刘曜于长安立太学。'), tech=STD, gov=ORD, soc=G('D', 'War and the massacre of the Jin clan.', '战争与诛灭靳氏。'))]
RAT[CH] = [
    dict(econ=G('C', 'Sichuan farming under light taxes.', '轻徭薄赋下之蜀中农业。'), mil=ORD, cult=ORD, tech=STD,
         gov=G('B', 'Li Xiong\'s simple, lenient government (Jin shu).', '李雄简约宽和之治（《晋书》）。'), soc=G('B', 'Peace and light levies amid the northern wars.', '北方战乱中保境安民、赋役轻省。')),
    dict(econ=ORD, mil=G('D', 'Conquered by Huan Wen (347).', '为桓温所灭（347年）。'), cult=ORD, tech=STD, gov=G('D', 'Coups and Li Shi\'s misrule.', '政变迭起，李势失政。'), soc=ORD)]
RAT[LZ] = [
    dict(econ=ORD, mil=G('A', 'Conquered Han-Zhao (329) and most of north China.', '灭汉赵（329年），据北方大部。'), cult=G('C', 'Schools founded; Fotudeng at court.', '立学校；佛图澄在朝。'), tech=STD,
         gov=G('B', 'Shi Le\'s census, schools and Zhang Bin\'s administration.', '石勒校户籍、立学校，张宾佐治。'), soc=ORD),
    dict(econ=ORD, mil=G('B', 'Dominant in the north but defeated at Jicheng (338).', '雄踞北方，然棘城败退（338年）。'), cult=G('B', 'Buddhism spread widely under Fotudeng.', '佛图澄时佛教广传。'), tech=STD,
         gov=G('D', 'Shi Hu\'s tyranny and murderous court.', '石虎暴政，宫廷相残。'), soc=G('D', 'Vast corvée for palaces and hunts.', '为宫室与猎场大兴徭役。')),
    dict(econ=G('D', 'Collapse amid civil war.', '内战中崩溃。'), mil=G('D', 'Four emperors in a year; Ye lost to Ran Min.', '一年四帝；邺为冉闵所夺。'), cult=ORD, tech=STD,
         gov=G('D', 'Succession murders.', '争位相杀。'), soc=G('D', 'Ran Min\'s massacre of the Jie (350).', '冉闵屠羯（350年）。'))]
RAT[FY] = [
    dict(econ=G('C', 'Murong Huang settled refugees on farmland in Liaodong.', '慕容皝安置流民于辽东屯垦。'), mil=G('B', 'Sacked Hwando (342) and destroyed the Yuwen (344).', '破丸都（342年），灭宇文部（344年）。'),
         cult=ORD, tech=STD, gov=G('B', 'A Chinese-style court and schools at Longcheng.', '龙城汉式朝廷与学校。'), soc=ORD),
    dict(econ=ORD, mil=G('B', 'Took Ji (350), captured Ran Min (352) and conquered Hebei.', '取蓟（350年），擒冉闵（352年），据河北。'), cult=ORD, tech=STD,
         gov=G('B', 'An orderly expansion of the Murong state into the plains.', '慕容国家有序拓入平原。'), soc=ORD),
    dict(econ=ORD, mil=G('B', 'Took Luoyang (365) and routed Huan Wen at Fangtou (369).', '取洛阳（365年），枋头大败桓温（369年）。'), cult=ORD, tech=STD,
         gov=G('C', 'Murong Ke\'s able regency, then Murong Ping\'s corruption.', '慕容恪辅政有方，继以慕容评贪腐。'), soc=ORD)]
RAT[RW] = [dict(econ=G('D', 'Ye\'s region ravaged by war and famine.', '邺城一带毁于兵燹饥荒。'), mil=G('C', 'Won battles against Shi Zhi but was captured at Liantai (352).', '屡败石祇，终于廉台被擒（352年）。'),
                cult=G('D', 'No recorded output.', '无成就可记。'), tech=STD, gov=G('D', 'A short military regime.', '短暂之军事政权。'), soc=G('D', 'Ethnic massacres and mass flight.', '民族屠杀与大规模流亡。'))]
RAT[FL] = [
    dict(econ=G('B', 'Silk Road trade through Hexi; coins and Gaochang (327).', '河西丝路贸易；铸钱，置高昌郡（327年）。'), mil=G('B', 'Zhang Jun took the Western Regions oases.', '张骏经略西域诸绿洲。'),
         cult=G('B', 'Hexi became a refuge of Chinese learning.', '河西成为中原学术之避难所。'), tech=STD, gov=G('B', 'Stable rule by the Zhangs with Confucian schools.', '张氏稳定之治，兴办儒学。'),
         soc=G('B', 'Refugees from the east resettled in peace.', '东来流民得以安居。')),
    dict(econ=ORD, mil=G('B', 'Xie Ai repelled Later Zhao (347–349).', '谢艾击退后赵（347—349年）。'), cult=G('B', 'Hexi scholarship continued.', '河西学术延续。'), tech=STD,
         gov=G('D', 'Zhang Zuo\'s usurpation and regents\' feuds.', '张祚篡位与权臣相争。'), soc=ORD),
    dict(econ=ORD, mil=G('D', 'Surrendered to Former Qin (376).', '降于前秦（376年）。'), cult=ORD, tech=STD, gov=ORD, soc=ORD)]
RAT[DAI] = [
    dict(econ=G('C', 'Pastoralism with Chinese farmers settled by Yilu.', '游牧，兼有猗卢安置之汉人农户。'), mil=G('B', 'Yilu\'s cavalry helped Liu Kun against Han-Zhao.', '猗卢骑兵助刘琨抗汉赵。'),
         cult=ORD, tech=STD, gov=G('D', 'Five rulers killed or deposed in 28 years.', '二十八年间五主或死或废。'), soc=ORD),
    dict(econ=ORD, mil=G('B', 'Shiyijian\'s army of 100,000 subdued the Tiefu and Gaoche.', '什翼犍十万之众降服铁弗、高车。'), cult=ORD, tech=STD,
         gov=G('C', 'Offices and laws set up (338).', '置百官、定法令（338年）。'), soc=ORD)]
RAT[CHC] = [dict(econ=C_LE('mountain farming and herding.', '山地农牧。'), mil=C_LE('held its mountain fortress against stronger neighbours.', '据山险抗衡强邻。'), cult=C_LE(), tech=C_LE('the standard technology of the region.', '本地区通行之技术。'),
                 gov=C_LE('a Di chiefdom.', '氐人酋邦。'), soc=C_LE()),
            dict(econ=C_LE('mountain farming and herding.', '山地农牧。'), mil=C_LE('submitted in turn to stronger neighbours.', '先后臣服于强邻。'), cult=C_LE(), tech=C_LE('the standard technology of the region.', '本地区通行之技术。'),
                 gov=G('D', 'Coups within the Yang house (334, 355, 356).', '杨氏内部屡有篡夺（334、355、356年）。'), soc=C_LE())]
TY_R = [
    dict(econ=C_LE('pastoralism on the Kokonor pastures.', '青海牧业。'), mil=C_LE('subdued the Qiang.', '降服羌人。'), cult=C_LE(), tech=C_LE('the standard technology of the region.', '本地区通行之技术。'), gov=C_LE('a migrating Xianbei band.', '西迁之鲜卑部众。'), soc=C_LE()),
    dict(econ=G('C', 'Pastoralism and the Qinghai road.', '牧业与青海道。'), mil=G('B', 'Fought Western Qin and captured the Xia ruler (431).', '与西秦交战，俘夏主（431年）。'), cult=ORD, tech=STD,
         gov=G('C', 'Yeyan set up Chinese-style offices.', '叶延置汉式官职。'), soc=ORD),
    dict(econ=G('B', 'The Qinghai silk road; Sasanian coins found at Xining.', '青海丝路；西宁出土萨珊银币。'), mil=G('C', 'Routed by Northern Wei (445).', '为北魏所败（445年）。'), cult=ORD, tech=STD,
         gov=G('C', 'Fulianchou reformed offices on the Chinese model.', '伏连筹仿中原改革官制。'), soc=ORD),
    dict(econ=G('B', 'Horses and the Qinghai trade route.', '马匹与青海商道。'), mil=G('B', 'Raided Wei, Zhou and Sui and held Shanshan.', '侵扰魏、周、隋，据鄯善。'), cult=ORD, tech=STD, gov=ORD, soc=ORD),
    dict(econ=ORD, mil=G('C', 'Raided Tang\'s frontier until Li Jing\'s conquest (635).', '侵扰唐边，至李靖攻灭（635年）。'), cult=ORD, tech=STD, gov=ORD, soc=ORD)]
if not TANG_END:
    TY_R.append(dict(econ=ORD, mil=G('D', 'Destroyed by Tibet (663).', '为吐蕃所灭（663年）。'), cult=ORD, tech=STD, gov=G('D', 'Pro-Tang and pro-Tibet factions; khagans dependent on Tang troops.', '亲唐、亲蕃两派相争；可汗依赖唐兵。'), soc=ORD))
RAT[TYH] = TY_R
RAT[YAM] = [
    dict(econ=C_LE('rice farming and imported iron.', '稻作与输入之铁器。'), mil=C_LE('no recorded campaigns.', '无征战记载。'), cult=G('B', 'Monumental keyhole tombs such as Hashihaka.', '箸墓等巨大前方后圆坟。'),
         tech=C_LE('iron tools and bronze mirrors from the continent.', '大陆传入之铁器与铜镜。'), gov=C_LE('a paramount king over regional chiefs.', '统辖各地首领之大王。'), soc=C_LE()),
    dict(econ=G('C', 'Rice farming with imported iron and craftsmen.', '稻作，输入铁料与工匠。'), mil=G('B', 'Campaigns in Korea recorded on the Gwanggaeto stele (391–404).', '广开土王碑所记渡海作战（391—404年）。'),
         cult=G('B', 'The giant tombs of Kawachi, the largest at Daisen.', '河内巨大古坟，以大仙陵为最。'), tech=G('B', 'Sue stoneware and horse riding brought from Korea.', '自朝鲜传入须惠器与骑马。'),
         gov=G('C', 'Kings over clan chiefs, titled by the Song court.', '统氏族首领之王，受刘宋册封。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'Put down Iwai (528) but lost the Gaya foothold (562).', '平磐井（528年），失伽倻据点（562年）。'), cult=G('B', 'Buddhism and writing received from Baekje.', '自百济受容佛教与文字。'), tech=STD,
         gov=G('C', 'Royal granaries (miyake) and service groups (be).', '屯仓与部民制。'), soc=ORD),
    dict(econ=ORD, mil=ORD, cult=G('B', 'Asuka culture: Asuka-dera and Hōryū-ji (607), the oldest wooden buildings.', '飞鸟文化：飞鸟寺与法隆寺（607年），现存最古木构建筑。'),
         tech=G('B', 'Temple carpentry and the calendar brought from Baekje.', '自百济传入之寺院营造与历法。'), gov=G('B', 'Twelve cap ranks (603), the Seventeen Articles (604) and embassies to Sui.', '冠位十二阶（603年）、十七条宪法（604年）与遣隋使。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'Defeated with Baekje at Baekgang (663).', '与百济同败于白村江（663年）。'), cult=G('B', 'Temple building and Chinese learning at court.', '营建寺院，朝廷兴汉学。'), tech=G('B', 'Korean-style mountain forts built after Baekgang.', '白村江后所筑朝鲜式山城。'),
         gov=G('B', 'The Taika edicts claimed land and people for the crown.', '大化改新诏将土地人民收归公有。'), soc=ORD),
    dict(econ=G('C', 'Fujiwara-kyō built and the first coins (Fuhonsen) cast, still little used.', '营建藤原京，铸最早之钱币（富本钱），流通尚少。'), mil=G('C', 'Won the Jinshin War; no foreign wars.', '赢得壬申之乱；无对外战争。'),
         cult=G('B', 'Hakuhō temples and the start of the national histories (681).', '白凤寺院与国史编纂之始（681年）。'), tech=G('B', 'Fujiwara-kyō, the first grid-planned capital.', '藤原京，首座棋盘式规划都城。'),
         gov=G('B', 'The title tennō, the Asuka Kiyomihara code (689) and the census of 690.', '天皇称号、飞鸟净御原令（689年）与690年户籍。'), soc=ORD)]
for pid, rows_ in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, g in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;britannica', rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
