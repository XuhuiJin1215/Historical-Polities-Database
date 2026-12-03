"""S94 — S3-G01-B5: later Sixteen Kingdoms, Northern Wei and the Rouran (350–440, with Northern Wei to 535 and the Rouran to 555).
PROPOSED 2026-11-09 (report notes/sessions/2026-11-09-S94-G01-B5.md). Template: changes/S93_G01_B4.py.

Polities (15): Former Qin P00180, Western Yan P00185, Later Yan P00186, Later Qin P00187, Western Qin P00188, Later Chouchi P01362,
Later Liang P00189, Northern Wei P00190, Southern Liang P00192, Southern Yan P00193, Western Liang P00194, Northern Liang P00200,
Rouran Khaganate P00201, Xia P00202, Northern Yan P00203. `part` questions from the screening: C072 (Wudu, Wuxing, Yinping ->
Later Chouchi, D2) and C076 (Duan Ye's Northern Liang -> Northern Liang, D4).

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes -> measures (§7b)
-> events (§4a) -> relations -> exclusion -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired (V45). Anchor #6 (Western Qin) moves to the re-cut phase 409–431 (rubric table updated by this
script); anchor #12 (Rouran, P00201-02) keeps its ID (new phase 464–520).

Switches (recommendation first; every alternative tested, see the report):
  D1 Former Qin start:
      'a' 351: Fu Jian (苻健) took Chang'an from local forces late in 350 as a declared Jin vassal and broke with Jin by taking
          the title Heavenly King of Great Qin on 4 March 351 (enwiki's establishment date); Fu Hong's "Prince of Three Qins"
          (350), claimed by a Later Zhao general whose army held no territory of its own, is the nominal start (span note)
    | 'b' 350: Fu Hong's claim as the start; his row kept as Prince of Three Qins
  D2 Wudu, Wuxing and Yinping (screening C072, `part` of Later Chouchi):
      'a' Later Chouchi ends 443, when Northern Wei took Chouchi and made it a garrison (仇池镇); the Yang kings of Wudu (443–477),
          Wuxing (477–553) and Yinping (477–6th c.) held frontier fortresses as generals and governors invested by the
          Southern and Northern courts (Zizhi tongjian ch. 124: Song named Yang Wende governor of Northern Qin and King of Wudu,
          based at Jiameng; enwiki: "puppet rulers controlled by the Northern and Southern dynasties") -> one exclusion row (I2 T1)
    | 'b' Later Chouchi continues to 477 through the kings of Wudu (enwiki: "could also be seen as a continuation"; same house,
          restored in the same year); Wuxing and Yinping excluded
  D3 Rouran end:
      'a' 555: after Anagui's death (552) khagans of the house kept armies in the east (Tiefa, Dengzhu, Kuti) and the west
          (Dengshuzi) until the Göktürks destroyed the last of them (enwiki, Britannica: the Turks destroyed the Juan-juan);
          Anluochen, installed by Northern Qi and settled inside Qi, is a rival claimant
    | 'b' 552: Bumin's victory and Anagui's suicide end the khaganate; the later khagans are named in the end note
  D4 Northern Liang start (screening C076):
      'a' 397 with Duan Ye: the Juqu cousins raised the revolt and backed Duan Ye as Duke of Jiankang; Juqu Mengxun's coup (401)
          is an internal takeover of the same state, capital and name (R2 v1.11; enwiki counts Duan Ye as the first ruler)
    | 'b' 401 (legacy): Duan Ye's rule kept outside the polity

Run from the repo root:  python changes/S94_G01_B5.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S94_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'), ('D3', 'a'), ('D4', 'a'))}
d = Data('.', session='S94')
W = 'enwiki'
FQ, WY, LY, LQ, WQ, LC, LL, NW, SL, SY, WL, NL, RR, XIA, NY = (
    'P00180', 'P00185', 'P00186', 'P00187', 'P00188', 'P01362', 'P00189', 'P00190', 'P00192', 'P00193', 'P00194', 'P00200',
    'P00201', 'P00202', 'P00203')
ALL = (FQ, WY, LY, LQ, WQ, LC, LL, NW, SL, SY, WL, NL, RR, XIA, NY)
EJ, FY, FL, DAI, FCC, TYH, SONG, EWEI, WWEI, GAOCH, NQI = ('P00171', 'P00177', 'P00170', 'P00169', 'P00165', 'P00164', 'P00208',
                                                          'P00238', 'P00239', 'P00219', 'P00243')
FQ0 = 351 if SW['D1'] == 'a' else 350
WUDU = SW['D2'] == 'b'
LC1 = 477 if WUDU else 443
RR1 = 555 if SW['D3'] == 'a' else 552
NL0 = 397 if SW['D4'] == 'a' else 401

d.add_source('zztj124_ws', 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 124, read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/資治通鑑/卷124', '2026-11-09',
             'After Northern Wei took Chouchi (443) Pi Baozi was made commander of the Chouchi garrison; Song named Yang Wende governor of Northern Qin and King of Wudu; he held Jiameng, and the Di of Wudu and Yinping went over to him')
d.add_source('songshu98_ws', 'Shen Yue, Song shu (宋书), ch. 98, Di and Hu (氐胡传), read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/宋書_(四庫全書本)/卷098', '2026-11-09',
             'The Yang of Chouchi from Yang Teng; Yang Maosou\'s return with 4,000 households (296); Yang Ding moved the seat to Licheng, 120 li from Chouchi, styled himself Duke of Chouchi and declared himself Jin\'s vassal (385)')
d.add_source('weishu101_ws', 'Wei Shou, Wei shu (魏书), ch. 101, Di (氐), read on Chinese Wikisource through search extracts',
             'https://zh.wikisource.org/wiki/魏書/卷101', '2026-11-09', 'The Yang of Chouchi, their titles under Jin and the later courts')
d.add_source('felbur2020', 'Rafal Felbur, "Kumārajīva: \'Great Man\' and Mediator of Buddhist Knowledge" (2020), open-access PDF, read as an extract',
             'https://openphilology.eu/media/pages/publications-rafal-felbur/1125482332-1625255917/2020_kumarajiva.pdf', '2026-11-09',
             'Yao Xing took Lü Guang\'s territories in 401 and brought Kumarajiva to Chang\'an, putting him to work on translation')

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(FQ, 'Former Qin'), (WY, 'Western Yan'), (LY, 'Later Yan'), (LQ, 'Later Qin'), (WQ, 'Western Qin'),
               (LL, 'Later Liang (Sixteen Kingdoms)'), (NW, 'Northern Wei'), (SL, 'Southern Liang (Sixteen Kingdoms)'),
               (SY, 'Southern Yan'), (WL, 'Western Liang (Sixteen Kingdoms)'), (NL, 'Northern Liang'), (RR, 'Rouran Khaganate'),
               (XIA, 'Xia (Sixteen Kingdoms)'), (NY, 'Northern Yan')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.set_polity(LC, source='enwiki', note_en='enwiki\'s article "Chouchi" covers all five Yang realms (296–mid-6th century), including Former Chouchi (P00165), so enwiki and wikidata stay empty (S91b rule).',
             note_zh='英文维基“仇池”一文兼述杨氏五国（296—6世纪中叶），含前仇池（P00165），故enwiki与wikidata留空（S91b规则）。')
for pid, en, zh, s, e, nen, nzh in [
        (FQ, 'Qin', '秦', FQ0, 394, 'The state\'s own name (Great Qin); "Former Qin" and "Fu Qin" in historiography', '国号为秦（大秦）；史家称前秦、苻秦'),
        (WY, 'Yan', '燕', 384, 394, 'The state\'s own name; "Western Yan" in historiography', '国号为燕；史家称西燕'),
        (LY, 'Yan', '燕', 384, 409, 'The state\'s own name; "Later Yan" in historiography', '国号为燕；史家称后燕'),
        (LQ, 'Qin', '秦', 384, 417, 'The state\'s own name (Great Qin); "Later Qin" and "Yao Qin" in historiography', '国号为秦（大秦）；史家称后秦、姚秦'),
        (WQ, 'Qin', '秦', 409, 431, 'Named after the ruler\'s title: Yuanchuan (387–388), Henan (388–389, 394, 411–414), Jincheng (389–394), Liang (394–395) and Qin (395–400, 409–411, 414–431); "Western Qin" in historiography',
         '以君主封号为国号：苑川（387—388年）、河南（388—389、394、411—414年）、金城（389—394年）、梁（394—395年）、秦（395—400、409—411、414—431年）；史家称西秦'),
        (LL, 'Liang', '凉', 396, 403, 'The state\'s name from Lü Guang\'s Heavenly King title (396); Jiuquan (387–389) and Sanhe (389–396) before; "Later Liang" in historiography', '吕光称天王（396年）后之国号；此前为酒泉（387—389年）、三河（389—396年）；史家称后凉'),
        (NW, 'Wei', '魏', 386, 535, 'The state\'s own name from 386 (Dai for its first months); "Northern Wei" in historiography', '386年起国号为魏（初数月称代）；史家称北魏'),
        (SL, 'Liang', '凉', 397, 414, 'Named after the ruler\'s title: Xiping (397), Wuwei (397–401), Hexi (401–402) and Liang (402–414); "Southern Liang" in historiography', '以君主封号为国号：西平（397年）、武威（397—401年）、河西（401—402年）、凉（402—414年）；史家称南凉'),
        (SY, 'Yan', '燕', 398, 410, 'The state\'s own name; "Southern Yan" in historiography', '国号为燕；史家称南燕'),
        (WL, 'Liang', '凉', 400, 421, 'The state\'s own name; "Western Liang" in historiography', '国号为凉；史家称西凉'),
        (NL, 'Liang', '凉', NL0, 460, 'Named after the ruler\'s title: Jiankang, Liang, Zhangye and from 412 Hexi; "Northern Liang" in historiography', '以君主封号为国号：建康、凉、张掖，412年起河西；史家称北凉'),
        (XIA, 'Xia', '夏', 407, 431, 'The state\'s own name (Great Xia); "Hu Xia" and "Helian Xia" in historiography', '国号为夏（大夏）；史家称胡夏、赫连夏'),
        (NY, 'Yan', '燕', 409, 436, 'The state\'s own name (Great Yan); "Northern Yan" in historiography', '国号为燕（大燕）；史家称北燕')]:
    d.add_name(pid, 'official', en, zh, start=s, end=e, source='enwiki', note_en=nen, note_zh=nzh)
d.add_name(WQ, 'official', 'Qin', '秦', start=385, end=400, source='enwiki', note_en='Named after the ruler\'s title before 395 (Yuanchuan, Henan, Jincheng, Liang); Qin from 395', note_zh='395年前以君主封号为国号（苑川、河南、金城、梁）；395年起称秦')
d.add_name(NW, 'official', 'Dai', '代', start=386, end=386, source='enwiki', note_en='Tuoba Gui first restored the state as Prince of Dai (386) and renamed it Wei within the year', note_zh='拓跋珪初复国称代王（386年），同年改称魏')
for pid, en, zh, nen, nzh in [(FQ, 'Fu Qin', '苻秦', 'After the ruling Fu house', '依其王室'), (LQ, 'Yao Qin', '姚秦', 'After the ruling Yao house', '依其王室'),
                              (WQ, 'Qifu Qin', '乞伏秦', 'After the ruling Qifu house', '依其王室'), (XIA, 'Helian Xia', '赫连夏', 'After the ruling Helian house; also Hu Xia (胡夏)', '依其王室；又称胡夏'),
                              (NY, 'Feng Yan', '冯燕', 'After the ruling Feng house; also Huanglong (黄龙)', '依其王室；又称黄龙'),
                              (RR, 'Ruanruan', '蠕蠕', 'Derogatory Northern Wei name ("wriggling worms"); also Ruirui (芮芮) in the Southern dynasties', '北魏之蔑称；南朝称芮芮')]:
    d.add_name(pid, 'historiographic' if pid != RR else 'alternative', en, zh, source='enwiki', note_en=nen, note_zh=nzh)
d.add_name(LC, 'historiographic', 'Chouchi', '仇池', source='enwiki', note_en='Name of the whole Yang realm; "Later Chouchi" for 385–443', note_zh='杨氏政权之总称；385—443年称后仇池')

# ------------------------------------------------------------------ 2. spans
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')
FQ_NOM = ('Nominal start: 350 (Fu Hong, a Later Zhao general, styled himself Prince of Three Qins at Fangtou and was poisoned the same year; his army held no territory of its own). ',
          '名义起始：350年（后赵将领苻洪于枋头自称三秦王，同年被毒杀；其军队无自有领土）。') if SW['D1'] == 'a' else ('', '')
d.set_span(FQ, 1, start=FQ0, source='enwiki;britannica',
           note_en=(f'From Fu Jian (苻健)\'s break with Jin as Heavenly King of Great Qin (4 March 351), after he had taken Chang\'an from local forces late in 350 as a declared Jin vassal. ' if SW['D1'] == 'a' else
                    'From Fu Hong\'s proclamation as Prince of Three Qins (350); his son Fu Jian took Chang\'an and declared himself Heavenly King (351). ') + FQ_NOM[0] +
                   'Unified the north by 376 (enwiki; Britannica). After the Fei River (383) the state broke up; Fu Pi and Fu Deng held on in Shanxi and then in eastern Gansu, and it ends with Fu Chong\'s death in battle with Western Qin (394). ' + T_A[0],
           note_zh=('自苻健以晋藩自居于350年末取长安后，称大秦天王与晋决裂（351年3月4日）起。' if SW['D1'] == 'a' else '自苻洪称三秦王（350年）起；其子苻健取长安，称天王（351年）。') + FQ_NOM[1] +
                   '376年统一北方（英文维基；大英百科）。淝水之战（383年）后国家瓦解，苻丕、苻登先后据山西、陇东，至苻崇与西秦战死（394年）而止。' + T_A[1])
d.set_span(WY, 1, source='enwiki',
           note_en='From Murong Hong\'s rising against Former Qin near Chang\'an and his new era name (384) to Later Yan\'s capture of Zhangzi and execution of Murong Yong (394). '
                   'Not counted among the Sixteen Kingdoms, but a state with its own succession and capital (enwiki). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='自慕容泓于长安附近起兵反前秦、改元（384年）起，至后燕攻克长子、杀慕容永（394年）止。虽不列十六国，然自有继承与都城（英文维基）。' + T_A[1] + '此记载仅据维基百科。')
d.set_span(LY, 1, certainty='disputed', source='enwiki;britannica',
           note_en='From Murong Chui\'s rebellion and his proclamation as Prince of Yan (384; emperor 386) to the assassination of Murong (Gao) Yun at Longcheng (409). '
                   'Gao Yun (407–409), Murong Bao\'s adopted son, is counted here as the last Later Yan ruler; some count him as the first of Northern Yan (enwiki). Lan Han\'s usurpation (398) lasted months and is a ruler row, not a break (R2 title rule). ' + T_A[0],
           note_zh='自慕容垂起兵、称燕王（384年；386年称帝）起，至慕容（高）云于龙城遇刺（409年）止。高云（407—409年）为慕容宝养子，此处计为后燕末主；亦有计为北燕首位君主者（英文维基）。兰汗篡位（398年）仅数月，列为君主一行，不构成断裂（R2称号规则）。' + T_A[1])
d.set_span(LQ, 1, source='enwiki;britannica',
           note_en='From Yao Chang\'s rising as King of Qin of Ten Thousand Years (384; emperor at Chang\'an 386) to Liu Yu\'s capture of Chang\'an and Yao Hong\'s surrender (417). ' + T_A[0],
           note_zh='自姚苌起兵称万年秦王（384年；386年于长安称帝）起，至刘裕攻克长安、姚泓出降（417年）止。' + T_A[1])
d.set_span(WQ, 1, source='enwiki',
           note_en='From Qifu Guoren\'s break with Former Qin as Grand Chanyu with his own era name (385) to Qifu Qiangui\'s surrender to Later Qin (400). '
                   'Nominal submission to Former Qin (Prince of Yuanchuan, 387) and to Later Liang (395) left its own succession and army (I1 not breached). ' + T_A[0],
           note_zh='自乞伏国仁称大单于、自建年号与前秦决裂（385年）起，至乞伏乾归降后秦（400年）止。名义上臣服前秦（苑川王，387年）与后凉（395年），自主继承与军队（未违I1）。' + T_A[1])
d.set_span(WQ, 2, source='enwiki',
           note_en='After a gap (400–409: Qifu Qiangui surrendered to Later Qin and served it as a governor while his people were ruled by Qin), Qiangui restored the state himself at Mount Dujian as King of Qin (409); '
                   'the same ruler and title returned, so the polity continues (§3.3). Later Qin\'s title King of Henan (411–414) was nominal. Ends with Qifu Mumo\'s surrender to Xia at Nan\'an and his execution (431).',
           note_zh='经中断（400—409年：乞伏乾归降后秦，任其地方长官，其部众归秦统治）后，乾归于度坚山自行复国称秦王（409年）；同一君主与称号复归，故政权延续（§3.3）。后秦所封河南王（411—414年）为名义。431年乞伏暮末于南安降夏、被杀而止。')
LC_END = ({'a': ('Ends 443: Northern Wei took Chouchi and made it a garrison. The Yang kings of Wudu (443–477), Wuxing (477–553) and Yinping (477–6th century) held frontier fortresses as generals and governors invested by Song, Wei and their successors (Zizhi tongjian ch. 124; enwiki: "puppet rulers"); they are recorded in exclusions.csv (I2 T1). ',
                     '443年止：北魏攻取仇池，置仇池镇。武都（443—477年）、武兴（477—553年）、阴平（477—6世纪）诸杨王据边境城堡，受宋、魏及其后继诸朝封为将军、刺史（《资治通鉴》卷一百二十四；英文维基称“傀儡统治者”）；见exclusions.csv（I2 T1）。'),
           'b': ('Continues through the kings of Wudu: after Northern Wei took Chouchi (443) Yang Wende rose the same year and held Jiameng as King of Wudu (Song investiture; Zizhi tongjian ch. 124), so the state is read as unbroken (enwiki: "could also be seen as a continuation of Later Chouchi"). Ends 477 with Yang Wendu\'s death; Wuxing and Yinping are recorded in exclusions.csv (I2 T1). ',
                 '经武都王延续：北魏攻取仇池（443年）后，杨文德同年起兵，据葭芦称武都王（宋封；《资治通鉴》卷一百二十四），故视为未中断（英文维基：“亦可视为后仇池之延续”）。477年杨文度死而止；武兴、阴平见exclusions.csv（I2 T1）。')}[SW['D2']])
d.set_span(LC, 1, end=LC1, source='enwiki;songshu98_ws;zztj124_ws',
           note_en='From Yang Ding\'s restoration of the Yang state (385): he moved the seat to Licheng, 120 li from Chouchi, styled himself Duke of Chouchi and declared himself Jin\'s vassal (Song shu ch. 98). '
                   'Nominal submission to Jin, Song and Wei left its own succession and army (I1 not breached). Liu Song took Chouchi in 442 and Yang Baochi held it for Song until Wei arrived (443). ' + LC_END[0] + T_A[0],
           note_zh='自杨定复兴杨氏政权（385年）起：徙治历城（去仇池百二十里），自号仇池公，称藩于晋（《宋书》卷九十八）。名义上臣服晋、宋、魏，自主继承与军队（未违I1）。442年刘宋取仇池，杨保炽为宋守之，至魏军至（443年）。' + LC_END[1] + T_A[1])
d.set_span(LL, 1, source='enwiki',
           note_en='From Lü Guang\'s capture of Guzang on his return from Kucha (386; Duke of Jiuquan c. 387, King of Sanhe 389, Heavenly King 396) to Lü Long\'s surrender of Guzang to Later Qin (403). '
                   'Lü Long\'s nominal submission to Later Qin (401–403) left him in control of Guzang (not a gap). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='自吕光自龟兹东归、取姑臧（386年；约387年称酒泉公，389年称三河王，396年称天王）起，至吕隆以姑臧降后秦（403年）止。吕隆名义臣服后秦（401—403年）期间仍据姑臧（不构成中断）。' + T_A[1] + '此记载仅据维基百科。')
d.set_span(NW, 1, source='enwiki;britannica;seshat',
           note_en='From Tuoba Gui\'s restoration of the Tuoba state as Prince of Dai (20 February 386; Prince of Wei later that year, emperor 399) to the split of 534–535: Emperor Xiaowu fled to Yuwen Tai at Chang\'an (534) and Gao Huan enthroned Emperor Xiaojing (Eastern Wei); '
                   'Xiaowu\'s death (3 February 535) ends the polity, and Eastern and Western Wei are separate polities (split_from). Britannica dates the dynasty 386–534/535. ' + T_A[0],
           note_zh='自拓跋珪复国称代王（386年2月20日；同年改称魏王，399年称帝）起，至534—535年分裂止：孝武帝西奔长安宇文泰（534年），高欢立孝静帝（东魏）；孝武帝崩（535年2月3日）而政权终，东、西魏为另两政权（分裂自）。大英百科作386—534/535年。' + T_A[1])
d.set_span(SL, 1, source='enwiki',
           note_en='From Tufa Wugu\'s proclamation as Prince of Xiping with his own era name (397) to Western Qin\'s capture of Ledu and Tufa Rutan\'s surrender (414). '
                   '404–408: Rutan accepted Later Qin\'s era name and served as its governor of Liang but kept his army and territory, so this is a nominal dependency, not a gap (§3.3a). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='自秃发乌孤称西平王、自建年号（397年）起，至西秦攻克乐都、秃发傉檀出降（414年）止。404—408年：傉檀奉后秦年号、为其凉州刺史，但保有军队与领土，属名义依附，不构成中断（§3.3a）。' + T_A[1] + '此记载仅据维基百科。')
d.set_span(SY, 1, source='enwiki',
           note_en='From Murong De\'s proclamation as Prince of Yan at Huatai (398; emperor 400) to Liu Yu\'s capture of Guanggu and Murong Chao\'s execution (410). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='自慕容德于滑台称燕王（398年；400年称帝）起，至刘裕攻克广固、慕容超被杀（410年）止。' + T_A[1] + '此记载仅据维基百科。')
d.set_span(WL, 1, source='enwiki',
           note_en='From the secession of the commanderies round Dunhuang under Li Gao as Duke of Liang (400) to Northern Liang\'s capture of Dunhuang and Li Xun\'s suicide (421). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='自敦煌周边诸郡拥李暠为凉公而自立（400年）起，至北凉攻克敦煌、李恂自杀（421年）止。' + T_A[1] + '此记载仅据维基百科。')
NL_START = ({'a': ('From the Juqu cousins\' revolt against Later Liang, in which they made Duan Ye Duke of Jiankang (397); Juqu Mengxun killed Duan Ye and took the throne himself (401), an internal takeover of the same state (R2 v1.11). ',
                   '自沮渠氏兄弟起兵反后凉、推段业为建康公（397年）起；沮渠蒙逊杀段业自立（401年），属同一国家内部之篡夺（R2 v1.11）。'),
             'b': ('From Juqu Mengxun\'s killing of Duan Ye and his proclamation as Duke of Zhangye (401). Duan Ye\'s rule (397–401) is not counted here (R2). ',
                   '自沮渠蒙逊杀段业、称张掖公（401年）起。段业时期（397—401年）此处不计（R2）。')}[SW['D4']])
d.set_span(NL, 1, start=NL0, certainty='disputed', source='enwiki',
           note_en=NL_START[0] + 'After Northern Wei took Guzang (18 October 439) the Juqu brothers held Jiuquan and Dunhuang, then ruled from Gaochang until the Rouran conquest (460) ("Northern Liang of Gaochang"); most Chinese historians end the state in 439 (enwiki). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh=NL_START[1] + '北魏攻克姑臧（439年10月18日）后，沮渠兄弟据酒泉、敦煌，后据高昌至460年为柔然所灭（“高昌北凉”）；多数中国史家以439年为终（英文维基）。' + T_A[1] + '此记载仅据维基百科。')
RR_END = ({'a': ('After Anagui\'s defeat by Bumin and suicide (552), khagans of the house kept armies in the east (Tiefa, Dengzhu, Kuti) and the west (Dengshuzi, with Western Wei\'s backing); Anluochen, installed by Northern Qi and settled inside Qi, is a rival claimant. Ends 555, when the Turks overran the last Rouran and Western Wei handed Dengshuzi over to them (enwiki). ',
                     '阿那瓌为土门所败自杀（552年）后，其族可汗仍拥兵于东（铁伐、登注、库提）、西（邓叔子，西魏支持）；庵罗辰为北齐所立、安置于齐境，列为对立君主。555年突厥破柔然余众，西魏执邓叔子交突厥而止（英文维基）。'),
           'b': ('Ends 552: Bumin\'s Turks defeated Anagui, who killed himself (enwiki; Britannica: in 552 the Turks, allied with Wei, destroyed the Juan-juan). Nominal continuation to 555 by Tiefa, Dengzhu, Kuti, Anluochen (installed by Northern Qi) and Dengshuzi (backed by Western Wei). ',
                 '552年止：土门之突厥击败阿那瓌，阿那瓌自杀（英文维基；大英百科：552年突厥联魏灭柔然）。名义延续至555年：铁伐、登注、库提、庵罗辰（北齐所立）、邓叔子（西魏支持）。')}[SW['D3']])
d.set_span(RR, 1, end=RR1, source='enwiki;britannica',
           note_en='From Yujiulü Shelun\'s proclamation as khagan (11 March 402), after he had united the Rouran and subdued the Gaoche; earlier Rouran chiefs from Mugulü (4th century) led a tribe under the Tuoba. ' + RR_END[0] + T_A[0],
           note_zh='自郁久闾社崘统一柔然、降服高车后称可汗（402年3月11日）起；此前自木骨闾（4世纪）起之柔然首领为拓跋部下之部落首领。' + RR_END[1] + T_A[1])
d.set_span(XIA, 1, source='enwiki',
           note_en='From Liu (Helian) Bobo\'s rising against Later Qin as Heavenly King of Great Xia and Grand Chanyu (407; emperor 418) to Tuyuhun\'s capture of Helian Ding as he crossed the Yellow River westward (431). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='自刘（赫连）勃勃叛后秦、称大夏天王、大单于（407年；418年称帝）起，至赫连定西渡黄河时为吐谷浑所擒（431年）止。' + T_A[1] + '此记载仅据维基百科。')
d.set_span(NY, 1, source='enwiki',
           note_en='From Feng Ba\'s acclamation as Heavenly King after Gao Yun\'s assassination (6 November 409) to Feng Hong\'s flight to Goguryeo before Northern Wei\'s army (4 June 436). '
                   'Some date the state from Gao Yun\'s accession (407); Gao Yun is counted with Later Yan here, because the Feng house took the title in 409 (R2 title rule). ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='自高云遇刺后冯跋被拥为天王（409年11月6日）起，至北魏大军压境、冯弘奔高句丽（436年6月4日）止。亦有自高云即位（407年）起算者；此处高云计入后燕，因冯氏于409年始称王号（R2称号规则）。' + T_A[1] + '此记载仅据维基百科。')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
PH[FQ] = d.rephase(FQ, [
    P(FQ0, 370, 'Founding to the conquest of Yan', '立国至灭燕',
      ('From Fu Jian (苻健)\'s proclamation as Heavenly King (351)' if SW['D1'] == 'a' else 'From Fu Hong\'s proclamation as Prince of Three Qins (350)') +
      ': emperor (352), Fu Sheng\'s rule (355–357), Fu Jian (苻坚)\'s coup against Fu Sheng (357) and Wang Meng\'s administration, until the Former Qin conquest of Former Yan (370).',
      ('自苻健称天王（351年）起' if SW['D1'] == 'a' else '自苻洪称三秦王（350年）起') + '：称帝（352年），苻生在位（355—357年），苻坚诛苻生自立（357年）、王猛执政，至前秦灭前燕（370年）。'),
    P(370, 383, 'Unification of the north', '统一北方',
      'From the Former Qin conquest of Former Yan (370): Chouchi (371), Yi Province (373), Former Liang and Dai (376) and Xiangyang (379) taken, until the Battle of the Fei River (383).',
      '自前秦灭前燕（370年）起：取仇池（371年）、益州（373年），灭前凉与代（376年），克襄阳（379年），至淝水之战（383年）。'),
    P(383, 394, 'From the Battle of the Fei River', '淝水之战以后',
      'From the defeat at the Battle of the Fei River (383): the risings of Later Yan, Later Qin and Western Yan, Fu Jian killed (385), Fu Pi at Jinyang and Fu Deng in eastern Gansu, until the Battle of Feiqiao and Fu Chong\'s death (394).',
      '自淝水之战败北（383年）起：后燕、后秦、西燕相继起兵，苻坚被杀（385年），苻丕据晋阳，苻登据陇东，至废桥之战与苻崇战死（394年）。')], source=W)
PH[WY] = d.rephase(WY, [P(384, 394, 'Western Yan', '西燕',
    'The whole polity. From Murong Hong\'s rising (384): Chang\'an taken (385), a run of coups (386) and Murong Yong\'s rule at Zhangzi, until the Later Yan conquest of Western Yan (394).',
    '政权全期。自慕容泓起兵（384年）起：取长安（385年），386年屡有政变，慕容永据长子，至后燕灭西燕（394年）。')], source=W)
PH[LY] = d.rephase(LY, [
    P(384, 396, 'Reign of Murong Chui', '慕容垂时期',
      'From Murong Chui\'s rising (384): Zhongshan the capital (386), Zhai Wei (392) and Western Yan (394) conquered, the defeat at Canhe Slope (395), until his death (396).',
      '自慕容垂起兵（384年）起：都中山（386年），灭翟魏（392年）、西燕（394年），参合陂之败（395年），至慕容垂卒（396年）。'),
    P(396, 409, 'Retreat to Longcheng', '退守龙城',
      'From the Northern Wei conquest of Hebei (396–398), after which the court held only Longcheng and Liaoxi: Lan Han\'s usurpation (398), Murong Sheng and Murong Xi, until Gao Yun\'s assassination (409).',
      '自北魏取河北（396—398年）、朝廷仅保龙城与辽西起：兰汗篡位（398年），慕容盛、慕容熙相继，至高云遇刺（409年）。')], source=W)
PH[LQ] = d.rephase(LQ, [
    P(384, 394, 'Reign of Yao Chang', '姚苌时期',
      'From Yao Chang\'s rising (384): the killing of Fu Jian (385), Chang\'an the capital (386) and war with Fu Deng, until Yao Chang\'s death (394).',
      '自姚苌起兵（384年）起：杀苻坚（385年），都长安（386年），与苻登交战，至姚苌卒（394年）。'),
    P(394, 407, 'Expansion under Yao Xing', '姚兴开拓时期',
      'From Yao Xing\'s accession (394): Luoyang (399), Western Qin (400) and Later Liang (401) brought under Qin, Kumarajiva at Chang\'an (401), the defeat at Chaibi (402), until Helian Bobo\'s revolt (407).',
      '自姚兴即位（394年）起：取洛阳（399年），西秦（400年）与后凉（401年）归附，鸠摩罗什至长安（401年），柴壁之败（402年），至赫连勃勃叛秦（407年）。'),
    P(407, 417, 'From Helian Bobo\'s revolt', '赫连勃勃叛秦以后',
      'From Helian Bobo\'s revolt (407): the north lost to Xia, Western Qin restored (409), Yao Xing\'s death (416), until the Conquest of Later Qin by Jin (417).',
      '自赫连勃勃叛秦（407年）起：北境失于夏，西秦复国（409年），姚兴卒（416年），至晋灭后秦（417年）。')], source=W)
PH[WQ] = d.rephase(WQ, [
    P(385, 400, 'Qifu Guoren and Qiangui', '乞伏国仁与乾归',
      'From Qifu Guoren\'s break with Former Qin (385): Jincheng and Xicheng as seats, Lü Guang\'s invasion of Western Qin repelled (397), until the Later Qin conquest of Western Qin (400).',
      '自乞伏国仁与前秦决裂（385年）起：先后都金城、西城，击退吕光伐西秦（397年），至后秦攻取西秦（400年）。'),
    P(409, 431, 'Restoration to the fall', '复国至亡',
      'After the gap, from the Restoration of Western Qin at Mount Dujian (409): Chipan\'s capital at Fuhan, the Western Qin conquest of Southern Liang (414), until the Xia conquest of Western Qin (431).',
      '中断后，自于度坚山复国（409年）起：乞伏炽磐都枹罕，西秦灭南凉（414年），至夏灭西秦（431年）。')], source=W)
LC_PH = [
    P(385, 394, 'Reign of Yang Ding', '杨定时期',
      'From the Restoration of Chouchi by Yang Ding (385): the seat at Licheng, war with Later Qin and Western Qin, King of Longxi (389), until his death in battle (394).',
      '自杨定复兴仇池（385年）起：治历城，与后秦、西秦交战，称陇西王（389年），至战死（394年）。'),
    P(394, 429, 'Yang Sheng and Yang Xuan', '杨盛与杨玄',
      'From Yang Sheng\'s accession (394): Hanzhong taken, vassal of Jin and then of Song (King of Wudu), until Yang Nandang\'s coup (429).',
      '自杨盛即位（394年）起：取汉中，先后称藩于晋、宋（武都王），至杨难当政变（429年）。'),
    P(429, 443, 'Reign of Yang Nandang', '杨难当时期',
      'From Yang Nandang\'s coup (429): King of Great Qin (436–440) and war with Song, the Liu Song conquest of Chouchi (442), until the Northern Wei conquest of Chouchi (443).',
      '自杨难当政变（429年）起：称大秦王（436—440年），与宋交战，刘宋取仇池（442年），至北魏取仇池（443年）。')]
if WUDU:
    LC_PH.append(P(443, 477, 'Kings of Wudu', '武都王时期',
                   'From the Northern Wei conquest of Chouchi (443): Yang Wende\'s rising and his seat at Jiameng under Song investiture, Yang Yuanhe, Yang Sengsi and Yang Wendu, until Yang Wendu\'s death (477).',
                   '自北魏取仇池（443年）起：杨文德起兵，受宋封、据葭芦，杨元和、杨僧嗣、杨文度相继，至杨文度死（477年）。'))
PH[LC] = d.rephase(LC, LC_PH, source=W)
PH[LL] = d.rephase(LL, [P(386, 403, 'Later Liang', '后凉',
    'The whole polity. From Lü Guang\'s capture of Guzang (386): Duke of Jiuquan, King of Sanhe (389) and Heavenly King (396), the breakaway of Southern and Northern Liang (397), until the surrender of Guzang to Later Qin (403).',
    '政权全期。自吕光取姑臧（386年）起：称酒泉公、三河王（389年）、天王（396年），南凉、北凉自立（397年），至姑臧降后秦（403年）。')], source=W)
PH[NW] = d.rephase(NW, [
    P(386, 398, 'Restoration of the Tuoba state', '拓跋复国',
      'From Tuoba Gui\'s restoration of Dai (386), renamed Wei: Later Yan defeated at the Battle of Canhe Slope (395) and the Northern Wei conquest of Hebei (396–398), until the move to Pingcheng (398).',
      '自拓跋珪复兴代国（386年）、改称魏起：参合陂之战大败后燕（395年），北魏取河北（396—398年），至迁都平城（398年）。'),
    P(398, 423, 'Pingcheng under Daowu and Mingyuan', '道武、明元时期之平城',
      'From the move to Pingcheng (398), when the tribes were settled and a Chinese-style court set up: emperor (399), the Battle of Chaibi (402), Mingyuan\'s reign, until his death (423).',
      '自迁都平城（398年）、离散部落、建汉式朝廷起：称帝（399年），柴壁之战（402年），明元帝在位，至明元帝崩（423年）。'),
    P(423, 439, 'Wars of Emperor Taiwu', '太武帝统一战争',
      'From Taiwu\'s accession (423): Taiwu\'s campaign against the Rouran (429), Xia, Northern Yan and Northern Liang destroyed, until the Northern Wei conquest of Northern Liang (439).',
      '自太武帝即位（423年）起：太武帝北伐柔然（429年），灭夏、北燕、北凉，至北魏灭北凉（439年）。'),
    P(439, 471, 'From the unification of the north', '统一北方以后',
      'From the Northern Wei conquest of Northern Liang (439), which ended the Sixteen Kingdoms: the Persecution of Buddhism (446–452), Taiwu\'s southern campaign (450), the Yungang caves (from 460), until Xianwen\'s abdication (471).',
      '自北魏灭北凉（439年）、十六国时代终结起：太武灭佛（446—452年），太武帝南征（450年），开凿云冈石窟（460年起），至献文帝禅位（471年）。'),
    P(471, 494, 'Taihe reforms', '太和改制',
      'From Xiaowen\'s accession (471) under Grand Empress Dowager Feng: official salaries (484), the Equal-field system (485) and the three-elders registers (486), her death (490), until the Move of the capital to Luoyang (494).',
      '自孝文帝即位（471年）、冯太皇太后临朝起：班俸禄（484年），行均田制（485年）、三长制（486年），冯太后崩（490年），至孝文帝迁都洛阳（494年）。'),
    P(494, 515, 'Luoyang under Xiaowen and Xuanwu', '孝文、宣武时期之洛阳',
      'From the Move of the capital to Luoyang (494): Xianbei dress and speech banned and the Yuan surname (495–496), Shouchun (500) and Hanzhong (504) taken from the south, the Longmen caves begun, until Xuanwu\'s death (515).',
      '自孝文帝迁都洛阳（494年）起：禁胡服胡语、改姓元（495—496年），自南朝取寿春（500年）、汉中（504年），开凿龙门石窟，至宣武帝崩（515年）。'),
    P(515, 528, 'Regency of Empress Dowager Hu', '胡太后临朝',
      'From Xiaoming\'s accession (515) under Empress Dowager Hu, with Yuan Cha in power 520–525: the Yongning pagoda (516), the Rebellion of the Six Garrisons (from 523), until the Heyin incident (528).',
      '自孝明帝即位（515年）、胡太后临朝起，520—525年元叉专权：建永宁寺塔（516年），六镇之乱（523年起），至河阴之变（528年）。'),
    P(528, 535, 'Rule of the Erzhu and Gao Huan', '尔朱氏与高欢专权',
      'Short phase: mandatory boundary (dual rule from 528). From the Heyin incident (528), after which Erzhu Rong and then Gao Huan ruled through puppet emperors, until the Partition of Northern Wei (534–535).',
      '短阶段：强制界限（528年起二元统治）。自河阴之变（528年）、此后尔朱荣与高欢先后挟傀儡皇帝执政起，至北魏分裂（534—535年）。')], source=W)
PH[SL] = d.rephase(SL, [P(397, 414, 'Southern Liang', '南凉',
    'The whole polity. From Tufa Wugu\'s breakaway from Later Liang (397): Ledu and Xiping as seats, Later Qin\'s governorship of Liang (404–408) with Guzang (406–410), the Battle of Yangwu (407), until the Western Qin conquest of Southern Liang (414).',
    '政权全期。自秃发乌孤脱离后凉自立（397年）起：都乐都、西平，受后秦凉州刺史之命（404—408年）、据姑臧（406—410年），阳武之战（407年），至西秦灭南凉（414年）。')], source=W)
PH[SY] = d.rephase(SY, [P(398, 410, 'Southern Yan', '南燕',
    'The whole polity. From Murong De\'s proclamation at Huatai (398): Guanggu taken (399), emperor (400) and Murong Chao\'s accession (405), until the Conquest of Southern Yan by Jin (410).',
    '政权全期。自慕容德于滑台称王（398年）起：取广固（399年），称帝（400年），慕容超即位（405年），至晋灭南燕（410年）。')], source=W)
PH[WL] = d.rephase(WL, [P(400, 421, 'Western Liang', '西凉',
    'The whole polity. From the secession of Dunhuang under Li Gao (400): the capital moved to Jiuquan (405), Li Xin\'s wars, until the Northern Liang conquest of Western Liang (420–421).',
    '政权全期。自敦煌拥李暠自立（400年）起：迁都酒泉（405年），李歆用兵，至北凉灭西凉（420—421年）。')], source=W)
NL_PH = []
if SW['D4'] == 'a':
    NL_PH.append(P(397, 401, 'Duan Ye\'s rule', '段业时期',
                   'Short phase: mandatory boundary (change of ruling house, 401). From the Juqu cousins\' revolt and Duan Ye\'s enthronement at Jiankang (397): Zhangye the seat (398), Western Liang\'s breakaway (400), until Juqu Mengxun\'s coup (401).',
                   '短阶段：强制界限（401年王室更替）。自沮渠兄弟起兵、段业于建康称公（397年）起：治张掖（398年），西凉分立（400年），至沮渠蒙逊政变（401年）。'))
NL_PH += [
    P(401, 412, 'Juqu Mengxun at Zhangye', '沮渠蒙逊据张掖',
      'From Juqu Mengxun\'s coup (401): Duke of Zhangye, wars with Southern Liang and Western Liang, until the Northern Liang capture of Guzang (412).',
      '自沮渠蒙逊政变（401年）起：称张掖公，与南凉、西凉交战，至北凉取姑臧（412年）。'),
    P(412, 439, 'Kings of Hexi at Guzang', '河西王都姑臧',
      'From the Northern Liang capture of Guzang (412), when Mengxun took the title King of Hexi: the Northern Liang conquest of Western Liang (420–421) and Dharmakṣema\'s translations, until the Northern Wei conquest of Northern Liang (439).',
      '自北凉取姑臧（412年）、蒙逊称河西王起：北凉灭西凉（420—421年），昙无谶译经，至北魏灭北凉（439年）。'),
    P(439, 460, 'Northern Liang of Gaochang', '高昌北凉',
      'From the Northern Wei conquest of Northern Liang (439): Juqu Wuhui at Jiuquan and Dunhuang, Juqu Wuhui\'s capture of Gaochang (442), until the Rouran conquest of Gaochang (460).',
      '自北魏灭北凉（439年）起：沮渠无讳据酒泉、敦煌，沮渠无讳取高昌（442年），至柔然灭高昌北凉（460年）。')]
PH[NL] = d.rephase(NL, NL_PH, source=W)
RR_PH = [
    P(402, 429, 'Shelun to Datan', '社崘至大檀',
      'From Shelun\'s proclamation as khagan (402): the Gaoche subdued, wars with Northern Wei, until Taiwu\'s campaign against the Rouran (429).',
      '自社崘称可汗（402年）起：降服高车，与北魏交战，至太武帝北伐柔然（429年）。'),
    P(429, 464, 'Wuti and Tuhezhen', '吴提与吐贺真',
      'From Taiwu\'s campaign against the Rouran (429): a marriage alliance with Wei (434), Wei campaigns (443, 449), Gaochang taken (460), until Tuhezhen\'s death (464).',
      '自太武帝北伐柔然（429年）起：与魏和亲（434年），魏屡北伐（443、449年），取高昌（460年），至吐贺真卒（464年）。'),
    P(464, 520, 'Yucheng to Chounu', '予成至丑奴',
      'From Yucheng\'s accession (464): the first Rouran era name, wars with Wei, the Gaoche secession (487), until Chounu\'s overthrow (520).',
      '自予成即位（464年）起：首用年号，与魏交战，高车西走自立（487年），至丑奴被废（520年）。'),
    P(520, RR1, 'Anagui and the fall' if SW['D3'] == 'a' else 'Reign of Anagui', '阿那瓌与柔然之亡' if SW['D3'] == 'a' else '阿那瓌时期',
      'From the Coup against Anagui (520): the khaganate partitioned by Wei between Anagui and Poluomen (521–524), alliances with Eastern Wei, the Göktürk revolt (552)' + (', until the Göktürk conquest of the Rouran (555).' if SW['D3'] == 'a' else ', until Anagui\'s death (552).'),
      '自阿那瓌被逐之政变（520年）起：北魏将其地分予阿那瓌与婆罗门（521—524年），与东魏联姻，突厥叛（552年）' + ('，至突厥灭柔然（555年）。' if SW['D3'] == 'a' else '，至阿那瓌死（552年）。'))]
PH[RR] = d.rephase(RR, RR_PH, source=W)
assert PH[RR][2] == 'P00201-02', PH[RR]          # anchor #12 keeps its phase ID
PH[XIA] = d.rephase(XIA, [
    P(407, 418, 'Heavenly Kings of Great Xia', '大夏天王时期',
      'From Helian Bobo\'s revolt (407): raids on Later Qin and Southern Liang, Tongwan built (413), until the Xia conquest of Guanzhong (418).',
      '自赫连勃勃叛秦（407年）起：侵扰后秦、南凉，筑统万城（413年），至夏取关中（418年）。'),
    P(418, 431, 'Emperors of Xia', '大夏皇帝时期',
      'From the Xia conquest of Guanzhong (418), after which Bobo took the imperial title: the Northern Wei conquest of Tongwan (427), Helian Chang captured (428), until the Capture of Helian Ding (431).',
      '自夏取关中（418年）、勃勃称帝起：北魏攻克统万（427年），赫连昌被擒（428年），至赫连定被擒（431年）。')], source=W)
PH[NY] = d.rephase(NY, [P(409, 436, 'Northern Yan', '北燕',
    'The whole polity. From Feng Ba\'s acclamation after the Assassination of Gao Yun (409): peace with Goguryeo and the Rouran, Feng Hong\'s accession (430), until the Northern Wei conquest of Northern Yan (436).',
    '政权全期。自高云遇刺、冯跋被拥立（409年）起：与高句丽、柔然和好，冯弘即位（430年），至北魏灭北燕（436年）。')], source=W)

# ------------------------------------------------------------------ 4. RULERS (enwiki state articles, ruler pages and lists, read through search extracts;
#     Song shu ch. 98, Wei shu ch. 101 and Zizhi tongjian ch. 124 for Chouchi; Britannica for the Wei dynasty and the Juan-juan)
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
    """Second title of the same person: end the row at `at`, add a row from `start2` (default `at`) with title2."""
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    end0, ep0 = r['end'], r['end_precision']
    d.set_ruler(rid, end=at, source=src, reason='title changes (A.2: one row per title and continuous tenure)')
    if en1:
        note(rid, en1, zh1, src)
    return add(r['polity_id'], r['name_en'], r['name_zh'], start2 if start2 is not None else at, end0, title=title2, ep=ep0,
               alt_en=r['alt_name_en'], alt_zh=r['alt_name_zh'], nen=en2, nzh=zh2, src=src)
KING, EMP, HK, DUKE = 'title.king_wang', 'title.emperor', 'title.heavenly_king', 'title.duke'

# Former Qin
if SW['D1'] == 'a':
    d.delete_ruler('R003721', reason='Fu Hong\'s claim (350) precedes the polity\'s start under S94 D1 a; named in the span note as the nominal start', source='enwiki')
else:
    R('R003721', title_id=KING, reason='Prince of Three Qins (三秦王, 350); "Emperor Huiwu" is posthumous')
    note('R003721', 'A Later Zhao general who styled himself Prince of Three Qins at Fangtou; poisoned by Ma Qiu (350)', '后赵将领，于枋头自称三秦王；为麻秋所毒杀（350年）')
R('R003722', title_id=HK, reason='Heavenly King of Great Qin (4 March 351), emperor from 2 February 352')
add(FQ, 'Fu Jian', '苻健', 352, 355, alt_en='Emperor Jingming of Qin', alt_zh='秦景明帝', nen='Proclaimed emperor (2 February 352)', nzh='称帝（352年2月2日）')
d.set_ruler('R003722', end=352, source='enwiki', reason='Heavenly King 351–352 (A.2)')
note('R003722', 'Took Chang\'an late in 350 as a declared Jin vassal; Heavenly King of Great Qin (4 March 351)', '350年末以晋藩之名取长安；称大秦天王（351年3月4日）')
R('R003723'); note('R003723', 'Killed in Fu Jian (苻坚)\'s coup (357); posthumously reduced to Prince Li of Yue', '为苻坚政变所杀（357年）；追降越厉王')
R('R003724', title_id=HK, source='enwiki;britannica', reason='ruled as Heavenly King of Great Qin (大秦天王), not emperor; "Emperor Xuanzhao" is posthumous')
note('R003724', 'Unified the north (376); defeated at the Fei River (383); killed by Yao Chang (16 October 385)', '统一北方（376年）；淝水败北（383年）；为姚苌所杀（385年10月16日）')
R('R003725'); note('R003725', 'Proclaimed emperor at Jinyang (385); killed fleeing after his defeat by Western Yan (386)', '于晋阳称帝（385年）；为西燕所败，逃亡途中被杀（386年）')
R('R003726'); note('R003726', 'A distant kinsman acclaimed in eastern Gansu (386); captured and killed by Yao Xing after the Battle of Feiqiao (394)', '远支宗室，于陇东被拥立（386年）；废桥之战后为姚兴所擒杀（394年）')
R('R003727'); note('R003727', 'Killed in battle with Western Qin (394)', '与西秦交战阵亡（394年）')
# Western Yan
R('R003777', title_id=KING, reason='Prince of Jibei (济北王, 384) with his own era name; "Emperor Liewen" is posthumous')
ren('R003777', alt_name_en='Emperor Liewen of Yan', alt_name_zh='燕烈文帝', why='posthumous name (enwiki)')
note('R003777', 'Rose near Chang\'an (384); killed by his own officials the same year', '起兵于长安附近（384年）；同年为部下所杀')
YC2 = split('R003778', 385, EMP, 'Prince of Jibei (384)', '称济北王（384年）', 'Proclaimed emperor (27 January 385); killed by his general Han Yan (386)', '称帝（385年1月27日）；为部将韩延所杀（386年）')
d.set_ruler('R003778', title_id=KING, source='enwiki', reason='Prince of Jibei 384–385')
for rid in ('R003778', YC2):
    ren(rid, alt_name_en='Emperor Wei of Yan', alt_name_zh='燕威帝', why='posthumous name (enwiki)')
R('R003779', title_id=KING, reason='Prince of Yan (燕王, 386), enthroned by Han Yan')
note('R003779', 'A general, not of the Murong house, enthroned by Han Yan and killed by Murong Yong and Murong Heng within the year', '非慕容氏之将领，为韩延所立，同年为慕容永、慕容恒所杀')
ren('R003780', name_en='Murong Yi', name_zh='慕容顗', why='慕容顗 is Murong Yi (enwiki list); the legacy romanisation "Yao" confused him with Murong Yao (慕容瑶)')
R('R003780', title_id=KING, reason='Prince of Yan (386)'); note('R003780', 'Enthroned by Murong Yong and Murong Heng; killed the same year', '为慕容永、慕容恒所立；同年被杀')
R('R003781', certainty='probable'); note('R003781', 'Son of Murong Chong; enthroned and killed in 386', '慕容冲之子；386年被立、被杀')
R('R003782', certainty='probable'); note('R003782', 'Enthroned and killed in 386', '386年被立、被杀')
R('R003783'); note('R003783', 'Took the throne at Zhangzi (386); captured and executed by Murong Chui (394)', '于长子即位（386年）；为慕容垂所擒杀（394年）')
# Later Yan
LC2 = split('R003784', 386, EMP, 'Prince of Yan (384)', '称燕王（384年）', 'Proclaimed emperor (15 February 386)', '称帝（386年2月15日）', src='enwiki;britannica')
d.set_ruler('R003784', title_id=KING, source='enwiki;britannica', reason='Prince of Yan 384–386 (Murong Wei, the last Former Yan emperor, was still alive)')
R('R003785'); note('R003785', 'Lost Hebei to Northern Wei and fled to Longcheng (397); killed by Lan Han (398)', '河北失于北魏，奔龙城（397年）；为兰汗所杀（398年）')
add(LY, 'Lan Han', '兰汗', 398, 398, title=KING, cert='probable', nen='Murong Bao\'s granduncle (enwiki), who killed him and held Longcheng for months with his own era name; killed by Murong Sheng (398)', nzh='慕容宝之叔祖辈（英文维基），弑之并据龙城数月，自建年号；为慕容盛所杀（398年）')
R('R003786', end=400, reason='emperor 398–400; Commoner Heavenly King 400–401')
add(LY, 'Murong Sheng', '慕容盛', 400, 401, title=HK, alt_en='Emperor Zhaowu of Yan', alt_zh='燕昭武帝', nen='Styled himself Commoner Heavenly King (庶人天王, 400); killed in a coup (401)', nzh='自贬称庶人天王（400年）；死于政变（401年）')
R('R003787', title_id=HK, reason='used the title Heavenly King (enwiki)'); note('R003787', 'Killed by Gao Yun after the Longcheng revolt (407)', '龙城兵变后为高云所杀（407年）')
R('R003788', title_id=HK, reason='Heavenly King of Great Yan (enwiki)')
ren('R003788', alt_name_en='Gao Yun', alt_name_zh='高云', why='he resumed his birth surname Gao (enwiki)')
note('R003788', 'Adopted son of Murong Bao, of Goguryeo descent; assassinated (6 November 409). Some count him as the first ruler of Northern Yan', '慕容宝养子，高句丽人；遇刺（409年11月6日）。亦有计为北燕首位君主者')
# Later Qin
LQ2 = split('R003789', 386, EMP, 'King of Qin of Ten Thousand Years (万年秦王, 384)', '称万年秦王（384年）', 'Proclaimed emperor at Chang\'an (386)', '于长安称帝（386年）')
d.set_ruler('R003789', title_id=KING, source='enwiki', reason='King of Qin 384–386')
LQ3 = split('R003790', 399, HK, 'Emperor from 394', '394年即帝位', 'Styled himself Heavenly King for most of his reign (399–416)', '在位大部分时期改称天王（399—416年）', src='enwiki;felbur2020')
R('R003791'); note('R003791', 'Surrendered Chang\'an to Liu Yu and was executed at Jiankang (417)', '以长安降刘裕，于建康被杀（417年）')
# Western Qin
WQ2 = split('R003792', 387, KING, 'Grand Chanyu (385) with his own era name', '称大单于、自建年号（385年）', 'Prince of Yuanchuan (苑川王, 387), a Former Qin title', '受前秦封苑川王（387年）')
d.set_ruler('R003792', title_id='title.chanyu', source='enwiki', reason='Grand Chanyu 385–387')
R('R003793'); note('R003793', 'Prince of Henan, Jincheng, Liang and from 394 Qin; surrendered to Later Qin (400)', '先后称河南王、金城王、梁王，394年起称秦王；400年降后秦')
R('R003794'); note('R003794', 'Restored the state at Mount Dujian as King of Qin (409); killed by his nephew Qifu Gongfu (412)', '于度坚山复国称秦王（409年）；为侄乞伏公府所杀（412年）')
R('R003795'); note('R003795', 'Prince of Henan (412), King of Qin from the conquest of Southern Liang (414)', '称河南王（412年），灭南凉后称秦王（414年）')
R('R003796'); note('R003796', 'Surrendered to Xia at Nan\'an and was killed with his clan (431)', '于南安降夏，与宗族同被杀（431年）')
# Later Chouchi
LCD2 = split('R003506', 389, KING, 'Duke of Chouchi (仇池公, 385), Jin\'s vassal (Song shu ch. 98)', '自号仇池公，称藩于晋（385年；《宋书》卷九十八）',
             'Styled himself King of Longxi (陇西王, 389), confirmed by Fu Deng; killed fighting Western Qin (394)', '自称陇西王（389年），苻登因而授之；与西秦交战阵亡（394年）', src='enwiki;songshu98_ws')
d.set_ruler('R003506', title_id=DUKE, source='enwiki;songshu98_ws', reason='Duke of Chouchi 385–389')
LCS2 = split('R003507', 420, KING, 'Duke of Chouchi under Jin; took Hanzhong', '晋之仇池公；取汉中', 'Made King of Wudu (武都王) by Liu Song (420s; Wei shu ch. 101)', '刘宋封武都王（420年代；《魏书》卷一百零一）', src='enwiki;weishu101_ws')
d.set_ruler('R003507', title_id=DUKE, source='enwiki;weishu101_ws', reason='Duke of Chouchi 394–420')
R('R003508', source='enwiki;weishu101_ws'); note('R003508', 'King of Wudu', '武都王')
R('R003509', end=429, reason='deposed by his uncle Yang Nandang (429)'); d.set_ruler('R003509', title_id=KING, source='enwiki', reason='King of Wudu')
note('R003509', 'Deposed by Yang Nandang (429); installed by Northern Wei as King of Wudu after its conquest (443)', '为杨难当所废（429年）；北魏取仇池后封武都王（443年）')
R('R003510', start=429, end=442, source='enwiki;zztj124_ws', reason='Liu Song took Chouchi in 442 and Nandang fled to Northern Wei')
note('R003510', 'King of Wudu; styled himself King of Great Qin with his own era name (436–440)', '武都王；自称大秦王、建元建义（436—440年）')
add(LC, 'Yang Baochi', '杨保炽', 442, 443, title=KING, cert='probable', nen='Held Chouchi for Song after its conquest (442) until Northern Wei took it (443)', nzh='宋取仇池后为宋守之（442年），至北魏取之（443年）')
if WUDU:
    for en, zh, s, e, nen, nzh in [('Yang Wende', '杨文德', 443, 454, 'Rose after the Wei conquest; King of Wudu by Song investiture, at Jiameng (Zizhi tongjian ch. 124)', '魏取仇池后起兵；受宋封武都王，据葭芦（《资治通鉴》卷一百二十四）'),
                                   ('Yang Yuanhe', '杨元和', 455, 466, '', ''), ('Yang Sengsi', '杨僧嗣', 466, 473, '', ''),
                                   ('Yang Wendu', '杨文度', 473, 477, 'King of Wuxing, then of Wudu; killed by Northern Wei (477)', '先称武兴王，后称武都王；为北魏所杀（477年）')]:
        add(LC, en, zh, s, e, title=KING, nen=nen, nzh=nzh, src='enwiki;zztj124_ws' if en == 'Yang Wende' else 'enwiki')
# Later Liang
LLG2 = split('R003797', 389, KING, 'Governor of Liang, then Duke of Jiuquan (酒泉公, c. 387)', '凉州牧，约387年称酒泉公', 'King of Sanhe (三河王, 389)', '称三河王（389年）')
d.set_ruler('R003797', title_id=DUKE, source='enwiki', reason='Duke of Jiuquan c. 387–389 (from 386 as governor)')
LLG3 = split(LLG2, 396, HK, '', '', 'Heavenly King of Great Liang (396); retired in favour of Lü Shao and died (January 400)', '称大凉天王（396年）；传位吕绍后卒（400年1月）')
d.set_ruler(LLG3, end=400, source='enwiki', reason='died at the turn of 399/400 (enwiki infobox 386–400)')
for rid in ('R003797', LLG2, LLG3):
    ren(rid, alt_name_en='Emperor Yiwu of Liang', alt_name_zh='凉懿武帝', why='posthumous name (enwiki)')
R('R003798', start=400, end=400, title_id=HK, reason='Heavenly King for days in 400; killed by Lü Zuan'); note('R003798', 'Killed by his brother Lü Zuan (400)', '为其兄吕纂所杀（400年）')
R('R003799', start=400, title_id=HK, reason='Heavenly King 400–401'); note('R003799', 'Killed by Lü Chao (401)', '为吕超所杀（401年）')
R('R003800', title_id=HK, reason='Heavenly King of Great Liang (enwiki)')
ren('R003800', alt_name_en='', alt_name_zh='', why='"Duke of Jiankang" was his later Later Qin title, not a name')
note('R003800', 'Nominal vassal of Later Qin from 401 (Duke of Jiankang); surrendered Guzang to Later Qin (403)', '401年起名义臣服后秦（建康公）；403年以姑臧降后秦')
# Northern Wei
NWG2 = split('R003801', 399, EMP, 'Prince of Dai (20 February 386), then Prince of Wei (386)', '称代王（386年2月20日），同年改称魏王', 'Proclaimed emperor (24 January 399); killed by his son Tuoba Shao (409)', '称帝（399年1月24日）；为其子拓跋绍所杀（409年）', src='enwiki;britannica')
d.set_ruler('R003801', title_id=KING, source='enwiki;britannica', reason='Prince of Dai, then of Wei, 386–399')
for rid in ('R003802', 'R003803', 'R003805', 'R003807', 'R003809', 'R003815'):
    R(rid, source='enwiki;britannica')
note('R003803', 'Unified the north (439); persecuted Buddhism (446); killed by the eunuch Zong Ai (452)', '统一北方（439年）；灭佛（446年）；为宦官宗爱所杀（452年）', src='enwiki;britannica')
R('R003804'); note('R003804', 'Enthroned by the eunuch Zong Ai, who killed him months later (452)', '为宦官宗爱所立，数月后被宗爱所杀（452年）')
R('R003803', start=423, source='enwiki;britannica', reason='acceded on Mingyuan\'s death (25 December 423)')
R('R003806', start=465, reason='enwiki: 465–471'); note('R003806', 'Abdicated to his son (471) and was killed (476)', '禅位于子（471年），后遇害（476年）')
ren('R003807', alt_name_en='Emperor Xiaowen of Wei', alt_name_zh='魏孝文帝', why='posthumous name (enwiki)')
note('R003807', 'Born Tuoba Hong; took the surname Yuan (496); moved the capital to Luoyang (494)', '本名拓跋宏；改姓元（496年）；迁都洛阳（494年）', src='enwiki;britannica')
R('R003808', start=499, reason='enwiki: 499–515')
note('R003809', 'Poisoned at the orders of his mother Empress Dowager Hu (528)', '为其母胡太后所鸩杀（528年）')
R('R003810'); note('R003810', 'Infant enthroned by Empress Dowager Hu (528); drowned with her in the Yellow River by Erzhu Rong', '胡太后所立之幼主（528年）；为尔朱荣与胡太后同沉于黄河')
R('R003811', end=531, reason='deposed by the Erzhu (January 531)'); note('R003811', 'Enthroned by Erzhu Rong (528); killed Erzhu Rong (530) and was killed by the Erzhu (531)', '尔朱荣所立（528年）；杀尔朱荣（530年），为尔朱氏所杀（531年）')
R('R003812'); note('R003812', 'Enthroned by the Erzhu (530); forced to yield the throne to Yuan Gong (531)', '尔朱氏所立（530年）；被迫让位于元恭（531年）')
R('R003813'); note('R003813', 'Enthroned by Erzhu Shilong (531); deposed by Gao Huan (532)', '尔朱世隆所立（531年）；为高欢所废（532年）')
R('R003814'); note('R003814', 'Enthroned by Gao Huan in his rising against the Erzhu (531); yielded the throne to Yuan Xiu (532)', '高欢起兵讨尔朱氏时所立（531年）；让位于元修（532年）')
note('R003815', 'Enthroned by Gao Huan (532); fled to Yuwen Tai at Chang\'an (534) and was poisoned by him (February 535)', '高欢所立（532年）；西奔长安宇文泰（534年），为其鸩杀（535年2月）')
FENG = 'title.empress_regent_shezhenghuangtaihou'
add(NW, 'Empress Dowager Feng', '冯太后', 465, 467, title=FENG, role='regent', alt_en='Empress Wenming', alt_zh='文明皇后', nen='Regent for her stepson Emperor Xianwen', nzh='为其继子献文帝临朝')
add(NW, 'Empress Dowager Feng', '冯太后', 476, 490, title=FENG, role='regent', alt_en='Empress Wenming', alt_zh='文明皇后', src='enwiki;britannica',
    nen='Grand Empress Dowager and regent for Emperor Xiaowen after Xianwen\'s death (476); the equal-field system (485)', nzh='献文帝死（476年）后以太皇太后为孝文帝临朝；行均田制（485年）')
add(NW, 'Empress Dowager Hu', '胡太后', 515, 520, title=FENG, role='regent', alt_en='Empress Dowager Ling', alt_zh='灵太后', nen='Regent for her son Emperor Xiaoming; confined by Yuan Cha (520)', nzh='为其子孝明帝临朝；为元叉所幽禁（520年）', src='enwiki;britannica')
add(NW, 'Yuan Cha', '元叉', 520, 525, title='title.dajiangjun', role='effective_ruler', nen='Confined Empress Dowager Hu and ruled in Xiaoming\'s name until she regained power (525)', nzh='幽禁胡太后，以孝明帝之名执政，至胡太后复出（525年）')
add(NW, 'Empress Dowager Hu', '胡太后', 525, 528, title=FENG, role='regent', alt_en='Empress Dowager Ling', alt_zh='灵太后', nen='Regent again; killed by Erzhu Rong (528)', nzh='再度临朝；为尔朱荣所杀（528年）', src='enwiki;britannica')
add(NW, 'Daughter of Emperor Xiaoming', '元氏', 528, 528, title='title.empress_nvhuang', cert='disputed', nen='Enthroned by Empress Dowager Hu as Xiaoming\'s "son" for a day (1 April 528) and replaced by Yuan Zhao; not commonly counted', nzh='孝明帝之女；胡太后诈称孝明帝之“子”立之一日（528年4月1日），旋以元钊代之；一般不计入')
add(NW, 'Erzhu Rong', '尔朱荣', 528, 530, title='title.chengxiang', role='effective_ruler', nen='Took Luoyang and massacred the court at Heyin (528); ruled through Emperor Xiaozhuang until Xiaozhuang killed him (530)', nzh='入洛阳，河阴屠戮朝臣（528年）；挟孝庄帝执政，至为孝庄帝所杀（530年）')
add(NW, 'Yuan Hao', '元颢', 529, 529, role='rival_claimant', nen='Prince who took Luoyang with Chen Qingzhi\'s Liang army and claimed the throne (529); killed in flight', nzh='宗室，借陈庆之梁军入洛阳称帝（529年）；败逃被杀')
add(NW, 'Erzhu Shilong', '尔朱世隆', 530, 532, title='title.dajiangjun', role='effective_ruler', cert='probable', nen='Led the Erzhu clan, which killed Emperor Xiaozhuang and made and unmade emperors, until Gao Huan destroyed it (532)', nzh='领尔朱氏，弑孝庄帝，废立皇帝，至为高欢所灭（532年）')
add(NW, 'Gao Huan', '高欢', 532, 534, title='title.chengxiang', role='effective_ruler', nen='Destroyed the Erzhu and enthroned Emperor Xiaowu (532); enthroned Emperor Xiaojing of Eastern Wei after Xiaowu fled (534)', nzh='灭尔朱氏，立孝武帝（532年）；孝武帝西奔后立东魏孝静帝（534年）')
add(NW, 'Yuwen Tai', '宇文泰', 534, 535, title='title.dajiangjun', role='effective_ruler', nen='Received Emperor Xiaowu at Chang\'an (534) and poisoned him (535); regent of Western Wei', nzh='于长安迎孝武帝（534年），并鸩杀之（535年）；后为西魏执政')
# Southern Liang
R('R003829'); note('R003829', 'Prince of Xiping (397), then of Wuwei', '称西平王（397年），后改武威王')
R('R003830'); note('R003830', 'Prince of Hexi (401)', '称河西王（401年）')
R('R003831'); note('R003831', 'King of Liang (402); accepted Later Qin\'s era name and governorship (404)', '称凉王（402年）；奉后秦年号、受其官职（404年）')
add(SL, 'Tufa Rutan', '秃发傉檀', 404, 408, title='title.governor', alt_en='King Jing of Liang', alt_zh='凉景王',
    nen='Later Qin\'s Governor of Liang, holding his own army and lands; given Guzang (406); defeated by Helian Bobo at Yangwu (407)', nzh='后秦凉州刺史，自领军队与土地；获姑臧（406年）；阳武为赫连勃勃所败（407年）')
R('R003832'); note('R003832', 'Resumed the title King of Liang and his own era (408); surrendered to Western Qin (414) and was poisoned (415)', '复称凉王、自建年号（408年）；降西秦（414年），次年被毒杀')
# Southern Yan
SYD2 = split('R003833', 400, EMP, 'Prince of Yan at Huatai (398)', '于滑台称燕王（398年）', 'Proclaimed emperor (400)', '称帝（400年）')
d.set_ruler('R003833', title_id=KING, source='enwiki', reason='Prince of Yan 398–400')
R('R003834'); note('R003834', 'Captured and executed by Liu Yu at Guanggu (410)', '广固城破，为刘裕所杀（410年）')
# Western Liang
ren('R003835', name_en='Li Gao', why='enwiki romanises 李暠 as Li Gao (also read Li Hao)')
d.set_ruler('R003835', title_id=DUKE, source='enwiki', reason='Duke of Liang (凉公, 400)'); note('R003835', 'Also romanised Li Hao; moved the capital to Jiuquan (405)', '迁都酒泉（405年）')
d.set_ruler('R003836', title_id=DUKE, source='enwiki', reason='Duke of Liang'); note('R003836', 'Killed in battle with Northern Liang (420)', '与北凉交战阵亡（420年）')
d.set_ruler('R003837', title_id=DUKE, source='enwiki', reason='held Dunhuang as Duke of Liang'); note('R003837', 'Killed himself when Dunhuang fell (421)', '敦煌城破自杀（421年）')
# Northern Liang
if SW['D4'] == 'a':
    DY = add(NL, 'Duan Ye', '段业', 397, 399, title=DUKE, nen='Administrator of Jiankang made Duke of Jiankang by the Juqu cousins (397)', nzh='建康太守，为沮渠氏兄弟推为建康公（397年）')
    add(NL, 'Duan Ye', '段业', 399, 401, title=KING, nen='King of Liang (399); killed by Juqu Mengxun (401)', nzh='称凉王（399年）；为沮渠蒙逊所杀（401年）')
NLM2 = split('R003983', 412, KING, 'Duke of Zhangye (401)', '称张掖公（401年）', 'King of Hexi at Guzang (412)', '于姑臧称河西王（412年）')
d.set_ruler('R003983', title_id=DUKE, source='enwiki', reason='Duke of Zhangye 401–412')
for rid in ('R003983', NLM2):
    ren(rid, alt_name_en='King Wuxuan of Liang', alt_name_zh='凉武宣王', why='posthumous name (enwiki)')
R('R003984'); note('R003984', 'Married a Northern Wei princess; captured when Wei took Guzang (439)', '尚北魏公主；北魏攻克姑臧时被俘（439年）')
R('R023502', start=440, reason='led the remnant from Jiuquan (440) and Dunhuang (441); King of Hexi from Song (442)')
note('R023502', 'Took Gaochang (442) and was named King of Hexi by Song', '取高昌（442年），受宋封河西王')
R('R023503'); note('R023503', 'Killed when the Rouran took Gaochang (460)', '柔然攻取高昌时被杀（460年）')
# Rouran
RRR = [f'R{n:06d}' for n in range(3985, 4004)]
for rid in RRR:
    if rid in ('R003996', 'R003997', 'R003998') or (rid >= 'R003999' and SW['D3'] == 'b'):
        continue
    R(rid, source='enwiki;britannica' if rid == 'R003985' else 'enwiki')
note('R003985', 'Proclaimed khagan (11 March 402), the first steppe ruler to take the title', '称可汗（402年3月11日），草原首位称可汗者', src='enwiki;britannica')
ren('R003987', name_en='Yujiulü Buluzhen', why='plain pinyin without tone marks, as the other names')
note('R003988', 'Routed by Emperor Taiwu (429) and died the same year', '为太武帝所败（429年），同年卒')
d.set_ruler('R003996', end=521, source='enwiki', reason='first reign 520–521; fled to Northern Wei after Shifa\'s coup')
note('R003996', 'Fled to Northern Wei after a coup (520)', '政变后奔北魏（520年）')
d.set_ruler('R003997', end=524, source='enwiki', reason='enwiki: 521–524'); note('R003997', 'Shared the khaganate with Anagui by Wei\'s partition (522); taken to Luoyang (524)', '北魏分其地予阿那瓌与之（522年）；被执至洛阳（524年）')
d.set_ruler('R003998', start=522, source='enwiki;britannica', reason='second reign 522–552 (enwiki)'); note('R003998', 'Restored with Wei support (522); defeated by Bumin\'s Turks and killed himself (552)', '借北魏之力复位（522年）；为土门之突厥所败自杀（552年）', src='enwiki;britannica')
if SW['D3'] == 'a':
    ren('R004000', name_en='Yujiulü Dengzhu', why='enwiki: Dengzhu (Sili is a title)')
    ren('R004001', name_en='Yujiulü Kangti', why='enwiki: Kangti')
    note('R003999', 'Khagan in the east after Anagui\'s death; killed by the Khitans (553)', '阿那瓌死后于东方称可汗；为契丹所杀（553年）')
    d.set_ruler('R004002', role='rival_claimant', source='enwiki', reason='installed by Northern Qi and settled inside Qi (Mayi), so no government of the Rouran\'s own (I2)')
    note('R004002', 'Son of Anagui, installed by Emperor Wenxuan of Northern Qi and settled at Mayi inside Qi', '阿那瓌之子，北齐文宣帝所立，安置于齐境马邑')
    note('R004003', 'Last khagan in the west, backed by Western Wei; handed over to the Turks (555)', '西方末代可汗，西魏所支持；被交予突厥（555年）')
else:
    for rid in ('R003999', 'R004000', 'R004001', 'R004002', 'R004003'):
        d.delete_ruler(rid, reason='after the polity\'s end (552) under S94 D3 b; named in the end note as nominal continuation', source='enwiki')
# Xia
XB2 = split('R004004', 418, EMP, 'Heavenly King of Great Xia and Grand Chanyu (407)', '称大夏天王、大单于（407年）', 'Proclaimed emperor after taking Guanzhong (418)', '取关中后称帝（418年）')
d.set_ruler('R004004', title_id=HK, source='enwiki', reason='Heavenly King 407–418')
R('R004005'); note('R004005', 'Captured by Northern Wei (428)', '为北魏所擒（428年）')
R('R004006'); note('R004006', 'Captured by Tuyuhun while crossing the Yellow River (431); handed to Wei and executed (432)', '西渡黄河时为吐谷浑所擒（431年）；送魏被杀（432年）')
# Northern Yan
R('R004007', title_id=HK, reason='Heavenly King of Great Yan (大燕天王); "Emperor Wencheng" is posthumous')
R('R004008', title_id=HK, reason='Heavenly King of Great Yan'); note('R004008', 'Fled to Goguryeo (436), where King Jangsu had him killed (438)', '奔高句丽（436年），为长寿王所杀（438年）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages, groups; codes
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
APPROX = ('Location approximate', '地望大致')
term('place.nanan_longxi', 'Nan\'an', '南安', 'Longxi County', '陇西县', 'zh:南安郡 || ~Longxi County', 'Seat of Nan\'an commandery in eastern Gansu; location approximate', '南安郡治，在陇东；地望大致')
term('place.hukong', 'Fort Hukong', '胡空堡', 'Xunyi County', '旬邑县', 'zh:胡空堡 || ~Xunyi County', *APPROX)
term('place.huangzhong', 'Huangzhong', '湟中', 'Huangzhong District', '湟中区', '~Huangzhong District', 'The Huang valley west of the Yellow River; location approximate', '湟水流域；地望大致')
term('place.yongshi', 'Yongshi', '勇士城', 'Yuzhong County', '榆中县', 'zh:勇士城 || ~Yuzhong County', *APPROX)
term('place.jincheng_lanzhou', 'Jincheng', '金城', 'Lanzhou', '兰州', 'zh:金城郡 || ~Lanzhou', 'Seat of Jincheng commandery (at or near modern Lanzhou)', '金城郡治（今兰州一带）')
term('place.xicheng_baiyin', 'Xicheng', '西城', 'Baiyin', '白银', '~Baiyin', *APPROX)
term('place.dujian', 'Mount Dujian', '度坚山', 'Jingyuan County', '靖远县', '~Jingyuan County', *APPROX)
term('place.tanjiao', 'Tanjiao', '谭郊', 'Linxia', '临夏', '~Linxia', *APPROX)
term('place.fuhan', 'Fuhan', '枹罕', 'Linxia', '临夏', 'zh:枹罕县 || ~Linxia', 'Western Qin\'s main capital (412–429)', '西秦主要都城（412—429年）')
term('place.dinglian', 'Dinglian', '定连', 'Linxia', '临夏', '~Linxia', *APPROX)
term('place.licheng_chouchi', 'Licheng', '历城', 'Xihe County', '西和县', '~Xihe County', 'Yang Ding\'s seat, 120 li from Chouchi (Song shu ch. 98); location approximate', '杨定所治，去仇池百二十里（《宋书》卷九十八）；地望大致')
term('place.pingcheng', 'Pingcheng', '平城', 'Datong', '大同', 'zh:平城 (北魏) || ~Datong', 'Northern Wei capital 398–494', '北魏都城（398—494年）')
term('place.lianchuan', 'Lianchuan', '廉川', 'Minhe County', '民和县', 'zh:廉川堡 || ~Minhe County', *APPROX)
term('place.xiping_xining', 'Xiping', '西平', 'Xining', '西宁', '~Xining', 'Seat of Xiping commandery (modern Xining)', '西平郡治（今西宁）')
term('place.huatai', 'Huatai', '滑台', 'Hua County', '滑县', 'zh:滑台 || ~Hua County, Henan', 'Not Anyang: Huatai lies in Hua County, Henan', '滑台在今河南滑县')
term('place.dunhuang', 'Dunhuang', '敦煌', 'Dunhuang', '敦煌', 'zh:敦煌郡 || ~Dunhuang')
term('place.jiankang_hexi', 'Jiankang', '建康', 'Gaotai County', '高台县', 'zh:建康郡 (十六国) || ~Gaotai County', 'Jiankang commandery in the Hexi corridor, not Jiankang (Nanjing)', '河西之建康郡，非建康（南京）')
term('place.zhangye', 'Zhangye', '张掖', 'Zhangye', '张掖', 'zh:张掖郡 || ~Zhangye')
term('place.pingliang', 'Pingliang', '平凉', 'Pingliang', '平凉', '~Pingliang')
if WUDU:
    term('place.jiameng', 'Jiameng', '葭芦', 'Wudu District', '武都区', '~Wudu District, Longnan', 'Yang Wende\'s seat (Zizhi tongjian ch. 124); location approximate', '杨文德所据（《资治通鉴》卷一百二十四）；地望大致')
for pid_, req in [('place.zhangzi', '~Zhangzi County'), ('place.zhongshan', '~Dingzhou'), ('place.ledu', '~Ledu District'), ('place.guanggu', '~Qingzhou'),
                  ('place.jiuquan', '~Jiuquan'), ('place.tongwan', 'zh:统万城 || ~Jingbian County'), ('place.mumongcheng', 'zh:木末城 || ~Kharkhorin')]:
    if not next((t for t in d.t['vocab/places'] if t['id'] == pid_), {}).get('wikidata'):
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
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda s: int(s['start']))]
def drop_rel(pid, val='rel.mahayana_buddhism', why='no evidence that Buddhism was the state cult (§7.2)'):
    r = next(x for x in d.attributes(pid, 'religion') if x['value_id'] == val and x['role'] == 'official')
    d.delete_attribute(pid, 'religion', val, 'official', r['start'], reason=why, source='enwiki')
def lit(pid, s, e, nen='Written administration of a Chinese-style court', nzh='汉式朝廷之书面行政', primary='true'):
    d.add_attribute(pid, 'language', 'lang.literary_chinese', 'official', start=s, end=e, is_primary=primary, source='enwiki', note_en=nen, note_zh=nzh)
def folk(pid, s, e, nen='The state rites of a Chinese-style court', nzh='汉式朝廷之国家祭祀', primary='true'):
    d.add_attribute(pid, 'religion', 'rel.chinese_folk_religion', 'official', start=s, end=e, is_primary=primary, source='enwiki', note_en=nen, note_zh=nzh)
for pid in ALL:
    drop_symbolic(pid)
    sp = spans_of(pid)
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and not r['start']:
            if len(sp) == 1:
                redate(pid, r['attribute'], r['value_id'], r['role'], sp[0][0], sp[0][1], src='enwiki')
            else:                                                       # Western Qin: one row per span
                d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], '', reason='re-added per span (dated)', source='enwiki')
                for i, (s, e) in enumerate(sp):
                    d.add_attribute(pid, r['attribute'], r['value_id'], r['role'], start=s, end=e, is_primary='true' if i == 0 else 'false',
                                    source='enwiki', note_en=r['note_en'], note_zh=r['note_zh'])
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and r['source'] == '':
            r['source'] = 'enwiki'; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> enwiki (checked)", 'enwiki')
AUTO = ('Rulers holding the titles Heavenly King or emperor, ruling through a Chinese-style court with separate offices for the tribes', '君主称天王或皇帝，以汉式朝廷治国，另设官署统胡人诸部')
# Former Qin
cap(FQ, 'place.changan', FQ0, 385, primary='true'); cap(FQ, 'place.taiyuan', 385, 386, nen='Fu Pi\'s court at Jinyang', nzh='苻丕之晋阳朝廷')
cap(FQ, 'place.nanan_longxi', 386, 387, cert='probable', nen='Fu Deng\'s first seat', nzh='苻登初据之所'); cap(FQ, 'place.hukong', 387, 394, cert='probable'); cap(FQ, 'place.huangzhong', 394, 394, cert='probable', nen='Fu Chong\'s last seat', nzh='苻崇最后所据')
gov(FQ, 'gov.mon.absolute', FQ0, 394, 'true', 'Heavenly Kings and emperors of the Fu house ruling through a Chinese-style court, with Wang Meng as chancellor (357–375)', '苻氏天王、皇帝以汉式朝廷治国，王猛为相（357—375年）')
drop_rel(FQ, why='Fu Jian patronised Buddhism (Dao\'an brought to Chang\'an, 379), but the state cult was the Chinese state rites (§7.2)')
folk(FQ, FQ0, 394, 'The state rites; Fu Jian patronised Buddhism (Dao\'an at Chang\'an from 379; no share assessed)', '国家祭祀；苻坚崇佛（道安379年至长安；未评估比例）')
d.add_attribute(FQ, 'ideology', 'ideo.confucianism', 'official', start=357, end=385, is_primary='true', source='enwiki', note_en='Fu Jian\'s Confucian education and Wang Meng\'s schools and law', note_zh='苻坚之儒学修养与王猛之兴学、明法')
lit(FQ, FQ0, 394)
# Western Yan
cap(WY, 'place.itinerant', 384, 385, nen='The Xianbei army before Chang\'an', nzh='长安城外之鲜卑军'); cap(WY, 'place.changan', 385, 386); cap(WY, 'place.zhangzi', 386, 394, primary='true')
gov(WY, 'gov.mon.absolute', 384, 394, 'true', 'Murong princes ruling a migrant Xianbei army-state, with frequent coups (386)', '慕容氏诸王统率东归之鲜卑军事政权，屡有政变（386年）', src='enwiki')
drop_rel(WY, why='no evidence of a state cult; not assessed (§7.1)'); lit(WY, 384, 394)
# Later Yan
cap(LY, 'place.zhongshan', 386, 397, primary='true', nen='Capital from 8 February 386', nzh='386年2月8日定都'); cap(LY, 'place.longcheng', 397, 409, nen='Murong Bao\'s court after the evacuation of Zhongshan (27 April 397)', nzh='弃中山（397年4月27日）后慕容宝之朝廷')
gov(LY, 'gov.mon.absolute', 384, 409, 'true', 'Murong princes and emperors ruling through a Chinese-style court, with the Murong nobility commanding the armies', '慕容氏王、帝以汉式朝廷治国，宗室统兵')
drop_rel(LY, why='no evidence that Buddhism was the state cult (§7.2)'); folk(LY, 384, 409); lit(LY, 384, 409)
# Later Qin
cap(LQ, 'place.changan', 386, 417, primary='true')
gov(LQ, 'gov.mon.absolute', 384, 417, 'true', AUTO[0], AUTO[1])
redate(LQ, 'religion', 'rel.mahayana_buddhism', 'official', 394, 417, src='enwiki;felbur2020', note_en='Yao Xing gave Buddhism official state support: Kumarajiva\'s translation bureau at Chang\'an (from 401)', note_zh='姚兴以国家力量扶持佛教：鸠摩罗什长安译场（401年起）')
folk(LQ, 384, 417, primary='false'); lit(LQ, 384, 417)
# Western Qin
for (s, e), seats in zip(spans_of(WQ), [[('place.yongshi', 385, 388, 'probable'), ('place.jincheng_lanzhou', 388, 395, ''), ('place.xicheng_baiyin', 395, 400, 'probable'), ('place.yuanchuan', 400, 400, '')],
                                        [('place.dujian', 409, 410, 'probable'), ('place.yuanchuan', 410, 412, ''), ('place.tanjiao', 412, 412, 'probable'), ('place.fuhan', 412, 429, ''),
                                         ('place.dinglian', 429, 430, 'probable'), ('place.nanan_longxi', 430, 431, 'probable')]]):
    for pl, a, b, c in seats:
        cap(WQ, pl, a, b, cert=c, primary='true' if pl == 'place.fuhan' else 'false')
    gov(WQ, 'gov.confed.tribal', s, e, 'true' if s == 385 else 'false', 'Xianbei clan leadership under Grand Chanyus and kings, with borrowed Chinese titles and little regular administration', '鲜卑部族统治，大单于、王借用汉式官号，常规行政薄弱')
    lit(WQ, s, e, primary='true' if s == 385 else 'false')
for r in d.attributes(WQ, 'religion'):
    r['note_en'] = 'Chipan honoured monks as state preceptors; the Bingling Temple cave 169 bears a Western Qin date (420)'; r['note_zh'] = '炽磐尊僧为国师；炳灵寺第169窟存西秦纪年（420年）'
    d._touch('polity_attributes')
# Later Chouchi
cap(LC, 'place.licheng_chouchi', 385, 443, primary='true', cert='probable', src='enwiki;songshu98_ws')
if WUDU:
    cap(LC, 'place.jiameng', 443, 477, cert='probable', src='zztj124_ws')
gov(LC, 'gov.confed.tribal', 385, LC1, 'true', 'Chiefs of the Yang house over Di tribes, dukes and kings by investiture of Jin, Song and Wei', '杨氏首领统氐人诸部，受晋、宋、魏封为公、王')
drop_rel(LC, why='no evidence of a state cult; not assessed (§7.1)')
# Later Liang
cap(LL, 'place.guzang', 386, 403, primary='true')
gov(LL, 'gov.mon.absolute', 386, 403, 'true', 'A Di general\'s house ruling Liang through a Chinese-style court, as duke, king and Heavenly King', '氐族将领家族以汉式朝廷治凉州，先后称公、王、天王', src='enwiki')
drop_rel(LL, why='Lü Guang held Kumarajiva at Guzang (386–401) but did not make Buddhism the state cult (§7.2)'); folk(LL, 386, 403); lit(LL, 386, 403)
# Northern Wei
cap(NW, 'place.shengle', 386, 398); cap(NW, 'place.pingcheng', 398, 494, primary='true'); cap(NW, 'place.luoyang', 494, 534, src='enwiki;britannica'); cap(NW, 'place.changan', 534, 535, nen='Emperor Xiaowu\'s court under Yuwen Tai', nzh='孝武帝依宇文泰之朝廷')
gov(NW, 'gov.confed.tribal', 386, 398, nen='The Tuoba tribes under their prince; the tribes were broken up and settled from 398', nzh='拓跋诸部由其王统领；398年起离散部落、计口授田', src='enwiki')
gov(NW, 'gov.mon.absolute', 398, 528, 'true', 'Emperors ruling through a Chinese-style bureaucracy; the equal-field and three-elders systems (485–486)', '皇帝以汉式官僚治国；均田制与三长制（485—486年）')
gov(NW, 'gov.mon.dual', 528, 535, nen='Erzhu Rong, the Erzhu clan and then Gao Huan ruled through puppet emperors (dual rule) from the Heyin incident', nzh='河阴之变后尔朱荣、尔朱氏及高欢先后挟傀儡皇帝执政（二元统治）')
redate(NW, 'religion', 'rel.mahayana_buddhism', 'official', 398, 446, src='enwiki;britannica', certainty='probable', note_en='State-sponsored Buddhism under a court-appointed head of the clergy (Faguo) from Daowu', note_zh='道武帝起以朝廷所任僧官（法果）统领佛教')
d.add_attribute(NW, 'religion', 'rel.mahayana_buddhism', 'official', start=452, end=535, is_primary='true', source='enwiki;britannica', note_en='Restored after Taiwu\'s persecution (452): the Yungang (from 460) and Longmen caves', note_zh='太武灭佛后复兴（452年）：云冈（460年起）、龙门石窟')
d.add_attribute(NW, 'religion', 'rel.daoism', 'official', start=440, end=452, source='britannica;enwiki', note_en='Taiwu sponsored Kou Qianzhi\'s Celestial Masters (era name Taiping Zhenjun, 440) and persecuted Buddhism (446–452)', note_zh='太武帝崇寇谦之天师道（改元太平真君，440年），灭佛（446—452年）')
lit(NW, 386, 535, nen='Written administration; Xiaowen banned Xianbei speech at court (495–496)', nzh='书面行政；孝文帝禁朝廷用鲜卑语（495—496年）')
# Southern Liang
for pl, s, e in [('place.lianchuan', 397, 399), ('place.ledu', 399, 399), ('place.xiping_xining', 399, 402), ('place.ledu', 402, 406), ('place.guzang', 406, 410), ('place.ledu', 410, 414)]:
    cap(SL, pl, s, e, primary='true' if (pl, s) == ('place.ledu', 402) else 'false')
gov(SL, 'gov.confed.tribal', 397, 414, 'true', 'Tufa Xianbei princes leading their tribes with Chinese titles', '秃发鲜卑诸王以汉式封号统领部众', src='enwiki')
drop_rel(SL, why='no evidence of a state cult; not assessed (§7.1)'); lit(SL, 397, 414)
# Southern Yan
cap(SY, 'place.huatai', 398, 399); cap(SY, 'place.guanggu', 399, 410, primary='true')
gov(SY, 'gov.mon.absolute', 398, 410, 'true', 'Murong princes and emperors with a Chinese-style court at Guanggu', '慕容氏王、帝于广固设汉式朝廷', src='enwiki')
drop_rel(SY); folk(SY, 398, 410); lit(SY, 398, 410)
# Western Liang
cap(WL, 'place.dunhuang', 400, 405); cap(WL, 'place.jiuquan', 405, 420, primary='true'); cap(WL, 'place.dunhuang', 420, 421, nen='Li Xun\'s last stand', nzh='李恂最后据守')
gov(WL, 'gov.mon.absolute', 400, 421, 'true', 'Dukes of the Li house of Longxi with a Chinese court of local gentry', '陇西李氏凉公以本地士族组成之朝廷治国', src='enwiki')
drop_rel(WL); folk(WL, 400, 421)
d.add_attribute(WL, 'ideology', 'ideo.confucianism', 'official', start=400, end=421, is_primary='true', source='enwiki', note_en='A court of Confucian gentry under Li Gao', note_zh='李暠以儒士治国')
# Northern Liang
for pl, s, e, pr in [('place.jiankang_hexi', 397, 398, 'false'), ('place.zhangye', 398, 412, 'false'), ('place.guzang', 412, 439, 'true'), ('place.jiuquan', 440, 441, 'false'),
                     ('place.dunhuang', 441, 442, 'false'), ('place.gaochang', 442, 460, 'false')]:
    if e > NL0:
        cap(NL, pl, max(s, NL0), e, primary=pr)
gov(NL, 'gov.mon.absolute', NL0, 460, 'true', 'Juqu dukes and kings ruling the Hexi corridor through a Chinese-style court', '沮渠氏公、王以汉式朝廷治河西', src='enwiki')
redate(NL, 'religion', 'rel.mahayana_buddhism', 'official', NL0, 460, src='enwiki', note_en='Juqu Mengxun\'s patronage: Dharmakṣema\'s translations at Guzang and the Tiantishan caves', note_zh='沮渠蒙逊崇佛：昙无谶于姑臧译经，开凿天梯山石窟')
lit(NL, NL0, 460)
# Rouran
cap(RR, 'place.itinerant', 402, RR1, primary='true', nen='The khagan\'s camp moved with the seasons', nzh='可汗牙帐随季节迁徙')
cap(RR, 'place.mumongcheng', 402, RR1, role='secondary', cert='disputed', nen='Mumo city, named as a Rouran seat; its location is uncertain', nzh='木末城，史载为柔然所居；地望不明')
gov(RR, 'gov.confed.tribal', 402, RR1, 'true', 'A khaganate of steppe tribes under the Yujiulü house, organised in units of thousands and hundreds (Shelun)', '郁久闾氏统草原诸部之汗国，社崘时以千、百为军制', src='enwiki')
# Xia
cap(XIA, 'place.itinerant', 407, 413, nen='Bobo\'s camp in the Ordos before Tongwan', nzh='统万城建成前勃勃于河套之营帐'); cap(XIA, 'place.tongwan', 413, 427, primary='true', nen='Built from 413 by Chile Ali', nzh='413年起叱干阿利所筑')
cap(XIA, 'place.changan', 418, 426, role='secondary', nen='Southern capital held by the crown prince', nzh='太子所镇之南台'); cap(XIA, 'place.shanggui', 427, 428); cap(XIA, 'place.pingliang', 428, 430)
gov(XIA, 'gov.mon.absolute', 407, 431, 'true', 'Heavenly King and Grand Chanyu, then emperor, ruling the Xiongnu tribes and a Chinese population', '天王兼大单于，后称帝，统匈奴诸部与汉人', src='enwiki')
lit(XIA, 407, 431, primary='false')
# Northern Yan
cap(NY, 'place.longcheng', 409, 436, primary='true')
gov(NY, 'gov.mon.absolute', 409, 436, 'true', 'Heavenly Kings of the Feng house with a Chinese-style court at Longcheng', '冯氏天王于龙城设汉式朝廷', src='enwiki')
drop_rel(NY); folk(NY, 409, 436); lit(NY, 409, 436)
# §7.5: primary = the official value covering most years (one primary per attribute)
for pid in ALL:
    for att in ('language', 'religion'):
        rows = [r for r in d.attributes(pid, att) if r['role'] == 'official']
        if not rows:
            continue
        tot = {}
        for r in rows:
            tot[r['value_id']] = tot.get(r['value_id'], 0) + int(r['end']) - int(r['start']) + 1
        if att == 'language' and any(r['value_id'] == 'lang.literary_chinese' for r in rows) and pid != XIA:
            best = 'lang.literary_chinese'
        else:
            best = max(tot, key=tot.get)
        first = True
        for r in sorted(rows, key=lambda r: int(r['start'])):
            want = 'true' if (r['value_id'] == best and first) else 'false'
            if r['value_id'] == best:
                first = False
            if r['is_primary'] != want:
                r['is_primary'] = want; d._touch('polity_attributes')
                d._note('set_attribute', pid, f"{d.label(pid)}: {att} {r['value_id']}: is_primary -> {want} (§7.5)", 'enwiki')
# present-day codes (§8 v1.30; A4 sheet)
d.set_polity(RR, present_day_codes='MNG;CHN;RUS', source='cliopatria;enwiki')   # A4: MNG 41%, CHN 44% (core MNG first), RUS 13% of the polity
for pid in ALL:
    if pid != RR:
        d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations and the Chouchi successors (D2)
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
for frm, to, s, nen, nzh in [(LY, FQ, 384, 'Murong Chui\'s rebellion against Former Qin', '慕容垂叛前秦'), (LQ, FQ, 384, 'Yao Chang\'s rising against Former Qin', '姚苌叛前秦'),
                             (WY, FQ, 384, 'Murong Hong\'s rising near Chang\'an', '慕容泓起兵于长安附近'), (WQ, FQ, 385, 'Qifu Guoren\'s break with Former Qin', '乞伏国仁与前秦决裂'),
                             (LL, FQ, 386, 'Lü Guang, a Former Qin general, seized Liang', '前秦将领吕光据凉州'), (SL, LL, 397, 'Tufa Wugu\'s breakaway from Later Liang', '秃发乌孤脱离后凉'),
                             (NL, LL, NL0, 'The Juqu revolt against Later Liang', '沮渠氏叛后凉'), 
                             (XIA, LQ, 407, 'Helian Bobo\'s revolt against Later Qin', '赫连勃勃叛后秦')]:
    d.add_relation(frm, to, 'split_from', start=s, source='enwiki', note_en=nen, note_zh=nzh)
if NL0 <= 400:
    d.add_relation(WL, NL, 'split_from', start=400, source='enwiki', note_en='Li Gao\'s secession from Northern Liang', note_zh='李暠脱离北凉自立')
for frm, to, s, e, cert, nen, nzh in [
        (WQ, FQ, 387, 394, '', 'Prince of Yuanchuan (387), then of Jincheng (389), by Former Qin investiture. ', '受前秦封苑川王（387年）、金城王（389年）。'),
        (WQ, 'P00187', 411, 414, '', 'Later Qin\'s title King of Henan (411–414). ', '受后秦封河南王（411—414年）。'),
        (LC, EJ, 385, 420, '', 'Yang Ding declared himself Jin\'s vassal (Song shu ch. 98). ', '杨定称藩于晋（《宋书》卷九十八）。'),
        (LC, SONG, 420, 436, 'probable', 'Yang Sheng was made King of Wudu by Song; Yang Nandang broke away as King of Great Qin (436). ', '宋封杨盛为武都王；杨难当自称大秦王而绝之（436年）。'),
        (LL, 'P00187', 401, 403, '', 'Lü Long submitted to Later Qin as Duke of Jiankang but kept Guzang. ', '吕隆以建康公称藩后秦，仍据姑臧。'),
        (SL, 'P00187', 404, 408, '', 'Tufa Rutan accepted Later Qin\'s era name and governorship of Liang. ', '秃发傉檀奉后秦年号，受凉州刺史之命。'),
        (WL, EJ, 405, 420, 'probable', 'Li Gao sent envoys to Jin seeking to be its vassal (405). ', '李暠遣使奉表于晋（405年）。'),
        (NL, NW, 431, 439, 'probable', 'Northern Wei named Juqu Mengxun and Mujian kings; Mujian married a Wei princess. ', '北魏封沮渠蒙逊、牧犍为王；牧犍尚魏公主。'),
        (NL, SONG, 442, 460, '', 'Song named Juqu Wuhui and Juqu Anzhou King of Hexi at Gaochang. ', '宋封沮渠无讳、安周为河西王于高昌。')]:
    d.add_relation(frm, to, 'vassal_of', start=s, end=e, certainty=cert, source='enwiki' if frm != LC or s != 385 else 'enwiki;songshu98_ws', note_en=nen + NOM[0], note_zh=nzh + NOM[1])
if WUDU:
    d.add_exclusion(name_en='Wuxing and Yinping (Chouchi successors)', name_zh='武兴、阴平（仇池后继）', start=477, end=580, region_id='reg.east_asia', outcome='i2_t1', related_polity_id=LC,
                    reason_en='After Yang Wendu\'s death (477) the Yang realm split: the kings of Wuxing (to 553) and the dukes and kings of Yinping (installed by Wei, 477; to the 6th century) held frontier seats as vassals of Wei, Qi, Liang and Western Wei (enwiki: "puppet rulers"). Screening C072 (S94 D2 b)',
                    reason_zh='杨文度死（477年）后杨氏分裂：武兴诸王（至553年）与阴平诸公、王（477年魏所立，至6世纪）据边境，为魏、齐、梁、西魏之藩属（英文维基称“傀儡统治者”）。筛选C072（S94 D2 b）', source='enwiki')
else:
    d.add_exclusion(name_en='Wudu, Wuxing and Yinping (Chouchi successors)', name_zh='武都、武兴、阴平（仇池后继）', start=443, end=580, region_id='reg.east_asia', outcome='i2_t1', related_polity_id=LC,
                    reason_en='After Northern Wei made Chouchi a garrison (443) the Yang kings held frontier fortresses as generals and governors invested by the Southern and Northern courts: Yang Wende at Jiameng as Song\'s governor of Northern Qin and King of Wudu (Zizhi tongjian ch. 124), Wuxing and Yinping as vassals of Wei, Qi, Liang and Western Wei (enwiki: "puppet rulers"). Screening C072 (S94 D2 a)',
                    reason_zh='北魏置仇池镇（443年）后，杨氏诸王据边境城堡，受南北诸朝封为将军、刺史：杨文德以宋北秦州刺史、武都王据葭芦（《资治通鉴》卷一百二十四），武兴、阴平为魏、齐、梁、西魏之藩属（英文维基称“傀儡统治者”）。筛选C072（S94 D2 a）', source='enwiki;zztj124_ws')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
E_ = ('estimate', 'enwiki', 'disputed')
def rows(pid, spec):
    assert len(PH[pid]) == len(spec), (pid, len(PH[pid]), len(spec))
    for sid, x in zip(PH[pid], spec):
        M(sid, *x)
FYP = 'Former Qin\'s count of the conquered Former Yan (370): 9.99 M (Jin shu, as reported in enwiki; not read)'
FYPZ = '前秦灭燕所得户口（370年）：999万（《晋书》，据英文维基；未读原文）'
rows(FQ, [
    (388.7, 360, *G, 3.0, 360, *E_, f'{CL}: 353–370 snapshot, Guanzhong and eastern Gansu (legacy 3,000 is the peak of 376). Population estimate for the same lands.', 'Cliopatria（gis）：353—370年快照，关中与陇东（旧值300万为376年之峰值）。人口为同一地域之估计。'),
    (1799.0, 378, *G, 15.0, 380, *E_, f'{CL}: 378–382 snapshot of the unified north (1,493 in 373–377). Population estimate: {FYP}, plus Guanzhong, Liang and Sichuan (legacy 16 M).', f'Cliopatria（gis）：378—382年统一北方之快照（373—377年149.3万）。人口估计：{FYPZ}，加关中、凉州、蜀地（旧值1600万）。'),
    (265.9, 387, *G, 1.0, 390, *E_, f'{CL}: 387–389 snapshot of Fu Deng\'s rump in eastern Gansu (1,279 in 383–386, while the empire broke up). Population estimate.', 'Cliopatria（gis）：387—389年苻登据陇东之快照（383—386年帝国瓦解中127.9万）。人口估计。')])
rows(WY, [(116.1, 387, *G, 1.0, 387, *E_, f'{CL}: 387–393 snapshots, southern Shanxi round Zhangzi (legacy 100). Population estimate (legacy).', 'Cliopatria（gis）：387—393年快照，长子一带晋南（旧值10万）。人口估计（旧值）。')])
rows(LY, [
    (503.0, 394, *G, 5.0, 394, *E_, f'{CL}: 394 snapshot after the conquest of Western Yan (334 in 387–393; legacy 600). Population estimate (legacy 5 M).', 'Cliopatria（gis）：灭西燕后394年快照（387—393年33.4万；旧值60万）。人口估计（旧值500万）。'),
    (118.6, 402, *G, 0.8, 402, *E_, f'{CL}: 402–406 snapshot, Longcheng and Liaoxi after the loss of Hebei. Population estimate.', 'Cliopatria（gis）：402—406年快照，失河北后之龙城与辽西。人口估计。')])
rows(LQ, [
    (110.4, 390, *G, 1.5, 390, *E_, f'{CL}: 387–393 snapshot. Population estimate.', 'Cliopatria（gis）：387—393年快照。人口估计。'),
    (489.9, 402, *G, 3.5, 402, *E_, f'{CL}: 402–406 snapshot with Luoyang and the Hedong lands (legacy 700). Population estimate (legacy 3.5 M).', 'Cliopatria（gis）：402—406年快照，含洛阳与河东（旧值70万）。人口估计（旧值350万）。'),
    (460.7, 410, *G, 3.0, 410, *E_, f'{CL}: 410–413 snapshot after the losses to Xia. Population estimate.', 'Cliopatria（gis）：失地于夏后410—413年快照。人口估计。')])
rows(WQ, [
    (113.9, 390, *G, 0.3, 390, *E_, f'{CL}: 387–401 snapshots (legacy 70). Population estimate.', 'Cliopatria（gis）：387—401年快照（旧值7万）。人口估计。'),
    (229.1, 420, *G, 0.4, 420, *E_, f'{CL}: 417–425 snapshot with the Southern Liang lands (414). Population estimate (legacy 0.4 M).', 'Cliopatria（gis）：417—425年快照，含南凉故地（414年）。人口估计（旧值40万）。')])
LC_M = [(30, 390, *E_, 0.1, 390, *E_, 'Area estimate: Licheng, Chouchi and Wudu (no Cliopatria polygon; legacy 50). Population estimate: "over a thousand households" gathered by Yang Ding (Song shu ch. 98), growing with the Di of the region.', '面积估计：历城、仇池与武都（Cliopatria无多边形；旧值5万）。人口估计：杨定“招合夷晋，得千余家”（《宋书》卷九十八），后附当地氐人。'),
        (60, 410, *E_, 0.3, 410, *E_, 'Area estimate: Wudu with Hanzhong (taken by Yang Sheng). Population estimate.', '面积估计：武都及杨盛所取汉中。人口估计。'),
        (60, 435, *E_, 0.3, 435, *E_, 'Area estimate as before. Population estimate.', '面积估计同前。人口估计。')]
if WUDU:
    LC_M.append((20, 450, *E_, 0.1, 450, *E_, 'Area estimate: the fortresses round Jiameng and Wudu. Population estimate.', '面积估计：葭芦、武都一带城堡。人口估计。'))
rows(LC, LC_M)
rows(LL, [(237.6, 390, *G, 0.6, 390, *E_, f'{CL}: 387–396 snapshot, the Hexi corridor before the breakaways of 397 (86 in 397–401; legacy 300). Population estimate (legacy).', 'Cliopatria（gis）：387—396年快照，397年分裂前之河西走廊（397—401年8.6万；旧值30万）。人口估计（旧值）。')])
NWA = ('median of three values (§7b D10): Cliopatria\'s 1,167 thousand km² (451–533), enwiki\'s 2.0 M (450) and Seshat\'s 1.7 M (500)', '三值之中位数（§7b D10）：Cliopatria 116.7万平方公里（451—533年）、英文维基200万（450年）与Seshat 170万（500年）')
NWP = ('Seshat: 32 M in 500 (Graff 2002)', 'Seshat：500年3200万（Graff 2002）')
NWE = 'Cliopatria\'s Northern Wei polygons for 402–438 (179 thousand km²) omit Hebei and Shanxi, held since 398, and are not used'
NWEZ = 'Cliopatria 402—438年北魏多边形（17.9万平方公里）未含398年已据之河北、山西，不用'
rows(NW, [
    (437.0, 395, *G, 1.5, 395, *E_, f'{CL}: 395–396 snapshot (321 in 387–394). Population estimate.', 'Cliopatria（gis）：395—396年快照（387—394年32.1万）。人口估计。'),
    (900, 410, 'estimate', 'cliopatria;enwiki', 'disputed', 8.0, 410, *E_, f'Area estimate: Inner Mongolia, Shanxi and Hebei; {NWE}. Population estimate.', f'面积估计：内蒙古、山西、河北；{NWEZ}。人口估计。'),
    (1200, 436, 'estimate', 'cliopatria;enwiki', 'disputed', 12.0, 436, *E_, f'Area estimate with Xia (431) and Northern Yan (436); {NWE}. Population estimate.', f'面积估计，含夏（431年）、北燕（436年）；{NWEZ}。人口估计。'),
    (1700, 450, 'estimate', 'cliopatria;enwiki;seshat', 'disputed', 20.0, 450, *E_, f'Area: {NWA[0]}. Population estimate.', f'面积：{NWA[1]}。人口估计。'),
    (1700, 480, 'estimate', 'cliopatria;enwiki;seshat', 'disputed', 25.0, 485, *E_, f'Area: {NWA[0]}. Population estimate below {NWP[0]}.', f'面积：{NWA[1]}。人口估计，低于{NWP[1]}。'),
    (1700, 500, 'estimate', 'cliopatria;enwiki;seshat', 'disputed', 32.0, 500, 'published', 'seshat', 'probable', f'Area: {NWA[0]}. Population: {NWP[0]} (a value near the A/B boundary of 30 M).', f'面积：{NWA[1]}。人口：{NWP[1]}（接近3000万之A/B界）。'),
    (1700, 520, 'estimate', 'cliopatria;enwiki;seshat', 'disputed', 32.0, 520, 'estimate', 'seshat', 'disputed', f'Area: {NWA[0]}. Population: {NWP[0]}, carried over.', f'面积：{NWA[1]}。人口：{NWP[1]}，沿用。'),
    (1700, 528, 'estimate', 'cliopatria;enwiki;seshat', 'disputed', 25.0, 530, *E_, f'Area: {NWA[0]}, before the split. Population estimate after the Six Garrisons wars.', f'面积：{NWA[1]}，分裂前。人口估计，六镇之乱后。')])
rows(SL, [(110, 407, 'estimate', 'cliopatria;enwiki', 'disputed', 0.3, 407, *E_, 'Area estimate: the Huang valley round Ledu and Xiping with Guzang (406–410); Cliopatria\'s 31 thousand km² (397–413) covers only the upper Huang valley (legacy 100). Population estimate (legacy).',
           '面积估计：乐都、西平一带湟水流域及姑臧（406—410年）；Cliopatria 3.1万平方公里（397—413年）仅含湟水上游（旧值10万）。人口估计（旧值）。')])
rows(SY, [(152.9, 405, *G, 1.5, 405, *E_, f'{CL}: 402–409 snapshots, Shandong round Guanggu (legacy 80). Population estimate (legacy 1 M).', 'Cliopatria（gis）：402—409年快照，广固一带山东（旧值8万）。人口估计（旧值100万）。')])
rows(WL, [(88.4, 408, *G, 0.2, 408, *E_, f'{CL}: 407–409 snapshot, Dunhuang and Jiuquan (legacy 120). Population estimate (legacy).', 'Cliopatria（gis）：407—409年快照，敦煌与酒泉（旧值12万）。人口估计（旧值）。')])
NL_M = [(118.5, 405, *G, 0.4, 405, *E_, f'{CL}: 402–425 snapshot round Zhangye. Population estimate (legacy 0.4 M).', 'Cliopatria（gis）：402—425年快照，张掖一带。人口估计（旧值40万）。'),
        (300, 425, 'estimate', 'cliopatria;enwiki', 'disputed', 0.6, 425, *E_, 'Area estimate: the whole Hexi corridor after Western Liang (421), as Former Liang\'s 306 thousand km² polygon; Cliopatria\'s Northern Liang polygon (119) does not change after 421. Population estimate.',
         '面积估计：灭西凉（421年）后之整个河西走廊，与前凉之30.6万平方公里多边形相当；Cliopatria北凉多边形（11.9万）421年后未变。人口估计。'),
        (50, 450, *E_, 0.1, 450, *E_, 'Area estimate: the Turfan basin round Gaochang. Population estimate.', '面积估计：高昌一带吐鲁番盆地。人口估计。')]
if SW['D4'] == 'a':
    NL_M.insert(0, (119.7, 399, *G, 0.3, 399, *E_, f'{CL}: 397–401 snapshot. Population estimate.', 'Cliopatria（gis）：397—401年快照。人口估计。'))
rows(NL, NL_M)
RRN = ('enwiki gives 2.8 M km² (405); the Cliopatria polygon is used (a single source with a polygon)', '英文维基作280万平方公里（405年）；采用Cliopatria多边形')
RRP = ('Population estimate (legacy 0.5 M): no count survives; steppe densities of about 0.15 a km²', '人口估计（旧值50万）：无户口留存；草原密度约每平方公里0.15人')
rows(RR, [(3871.6, 404, *G, 0.6, 404, *E_, f'{CL}: 402–406 snapshot; {RRN[0]}. {RRP[0]}.', f'Cliopatria（gis）：402—406年快照；{RRN[1]}。{RRP[1]}。'),
          (3870.4, 430, *G, 0.6, 430, *E_, f'{CL}: 426–438 snapshot. {RRP[0]}.', f'Cliopatria（gis）：426—438年快照。{RRP[1]}。'),
          (3870.7, 470, *G, 0.6, 470, *E_, f'{CL}: 441–475 snapshot. {RRP[0]}.', f'Cliopatria（gis）：441—475年快照。{RRP[1]}。'),
          (3853.3, 540, *G, 0.6, 540, *E_, f'{CL}: 534–545 snapshot. {RRP[0]}.', f'Cliopatria（gis）：534—545年快照。{RRP[1]}。')])
rows(XIA, [(136.5, 415, *G, 0.5, 415, *E_, f'{CL}: 414–416 snapshot, the Ordos round Tongwan (legacy 250). Population estimate.', 'Cliopatria（gis）：414—416年快照，统万一带河套（旧值25万）。人口估计。'),
           (250, 420, 'estimate', 'cliopatria;enwiki', 'disputed', 1.0, 420, *E_, 'Area estimate: the Ordos with Guanzhong (418–426); Cliopatria\'s 136 thousand km² for 417–425 omits Guanzhong. Population estimate.', '面积估计：河套及关中（418—426年）；Cliopatria 417—425年13.6万平方公里未含关中。人口估计。')])
rows(NY, [(64.1, 430, *G, 0.6, 430, *E_, f'{CL}: 426–438 snapshot, western Liaoning (legacy 50). Population estimate (legacy).', 'Cliopatria（gis）：426—438年快照，辽西（旧值5万）。人口估计（旧值）。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
LQX = 'P00187'
# existing events (S93): phase and end marks
d.link_event('E00235', FQ, 'party', 'phase', source='enwiki')                       # Former Qin conquest of Former Yan (370)
d.link_event('E00229', FQ, 'party', 'phase', source='enwiki;britannica')            # Battle of the Fei River (383)
d.link_event('E00239', XIA, 'party', 'end', source='enwiki')                        # Capture of Helian Ding (431)
d.link_event('E00232', SY, 'affected', source='enwiki'); d.link_event('E00232', LQX, 'affected', source='enwiki')   # Liu Yu's northern expeditions
ev('Fu Jian\'s capture of Chang\'an', '苻健入长安', 'evt.invasion', 350, 351, [(FQ, 'party', 'start')],
   'Fu Jian (苻健) led the Di west from Fangtou, took Chang\'an from Later Zhao\'s defectors and declared himself Heavenly King (351).', '苻健率氐众自枋头西进，自后赵降将手中取长安，称天王（351年）。')
ev('Fu Jian\'s coup against Fu Sheng', '苻坚诛苻生', 'evt.coup', 357, 357, [(FQ, 'party')], 'Fu Jian (苻坚) and his brother stormed the palace and killed the tyrannical Fu Sheng; Wang Meng\'s administration followed.', '苻坚兄弟攻入宫中，杀暴君苻生；王猛执政自此始。')
ev('Former Qin conquest of Yi Province', '前秦取益州', 'evt.invasion', 373, 373, [(FQ, 'party'), (EJ, 'affected')], 'Former Qin armies took Hanzhong and Chengdu from Eastern Jin.', '前秦军自东晋手中取汉中、成都。')
ev('Siege of Xiangyang', '襄阳之战', 'evt.siege', 378, 379, [(FQ, 'party'), (EJ, 'party')], 'Fu Pi besieged and took Xiangyang, capturing Zhu Xu.', '苻丕围攻襄阳，克之，俘朱序。')
ev('Murong Chui\'s rebellion', '慕容垂起兵', 'evt.revolt', 383, 384, [(LY, 'party', 'start'), (FQ, 'affected')], 'After the Fei River, Murong Chui broke with Fu Jian, besieged Ye and proclaimed himself Prince of Yan (384).', '淝水战后，慕容垂叛苻坚，围邺，称燕王（384年）。', src='enwiki;britannica')
ev('Yao Chang\'s rebellion', '姚苌起兵', 'evt.revolt', 384, 384, [(LQ, 'party', 'start'), (FQ, 'affected')], 'Yao Chang fled after a defeat, gathered the Qiang and proclaimed himself King of Qin of Ten Thousand Years.', '姚苌兵败出奔，聚集羌人，自称万年秦王。')
ev('Murong Hong\'s rising', '慕容泓起兵', 'evt.revolt', 384, 384, [(WY, 'party', 'start'), (FQ, 'affected')], 'Murong Hong raised the Xianbei of Guanzhong against Former Qin and adopted his own era name.', '慕容泓聚关中鲜卑反前秦，自建年号。')
ev('Siege of Chang\'an (385)', '长安之战（385年）', 'evt.siege', 384, 385, [(WY, 'party'), (FQ, 'party')], 'Murong Chong besieged Chang\'an; Fu Jian fled to Wujiang Mountain, where Yao Chang captured and killed him.', '慕容冲围长安；苻坚出奔五将山，为姚苌所擒杀。')
ev('Killing of Fu Jian', '苻坚之死', 'evt.assassination', 385, 385, [(FQ, 'affected'), (LQ, 'party')], 'Yao Chang had the captured Fu Jian strangled at a Buddhist temple near Xinping (16 October 385).', '姚苌缢杀被俘之苻坚于新平佛寺（385年10月16日）。')
ev('Qifu Guoren\'s break with Former Qin', '乞伏国仁自立', 'evt.independence', 385, 385, [(WQ, 'party', 'start'), (FQ, 'affected')], 'On news of Fu Jian\'s death Qifu Guoren took the title Grand Chanyu and his own era name.', '闻苻坚死，乞伏国仁称大单于，自建年号。')
ev('Restoration of Chouchi by Yang Ding', '杨定复兴仇池', 'evt.restoration', 385, 385, [(LC, 'party', 'start')], 'Yang Ding gathered the Di at Licheng and styled himself Duke of Chouchi, Jin\'s vassal.', '杨定于历城招合氐人，自号仇池公，称藩于晋。', src='enwiki;songshu98_ws')
ev('Lü Guang\'s capture of Guzang', '吕光取姑臧', 'evt.invasion', 385, 386, [(LL, 'party', 'start')], 'Returning from Kucha with Kumarajiva, Lü Guang defeated Former Qin\'s governor and took Guzang.', '吕光自龟兹携鸠摩罗什东归，败前秦凉州刺史，取姑臧。')
ev('Tuoba Gui\'s restoration of Dai', '拓跋珪复国', 'evt.restoration', 386, 386, [(NW, 'party', 'start')], 'The Tuoba chiefs acclaimed Tuoba Gui Prince of Dai at Niuchuan; he renamed the state Wei the same year.', '拓跋诸部于牛川推拓跋珪为代王；同年改国号魏。', src='enwiki;britannica')
ev('Later Yan conquest of Zhai Wei', '后燕灭翟魏', 'evt.invasion', 392, 392, [(LY, 'party')], 'Murong Chui besieged Huatai and destroyed Zhai Zhao\'s Dingling state.', '慕容垂围滑台，灭翟钊之丁零政权。')
ev('Later Yan conquest of Western Yan', '后燕灭西燕', 'evt.invasion', 394, 394, [(WY, 'party', 'end'), (LY, 'party')], 'Murong Chui took Zhangzi and executed Murong Yong, annexing Shanxi.', '慕容垂攻克长子，杀慕容永，并有山西。')
ev('Battle of Feiqiao', '废桥之战', 'evt.battle', 394, 394, [(FQ, 'party', 'end'), (LQ, 'party'), (WQ, 'party')], 'Yao Xing routed Fu Deng, who was captured and killed; his son Fu Chong died fighting Western Qin later in 394.', '姚兴大破苻登，擒杀之；其子苻崇同年与西秦战死。')
ev('Battle of Canhe Slope', '参合陂之战', 'evt.battle', 395, 395, [(NW, 'party'), (LY, 'party')], 'Tuoba Gui caught Murong Bao\'s retreating army and killed or captured nearly all of it.', '拓跋珪追及慕容宝退军，几尽歼之。', src='enwiki;britannica')
ev('Northern Wei conquest of Hebei', '北魏取河北', 'evt.invasion', 396, 398, [(LY, 'affected', 'phase'), (NW, 'party')], 'After Murong Chui\'s death Wei invaded, besieged Zhongshan and took Ye; Murong Bao fled to Longcheng (397).', '慕容垂死后魏军南下，围中山，取邺；慕容宝奔龙城（397年）。', src='enwiki;britannica')
ev('Lü Guang\'s invasion of Western Qin', '吕光伐西秦', 'evt.invasion', 397, 397, [(LL, 'party'), (WQ, 'party')], 'Lü Guang\'s punitive campaign failed when his brother Lü Yan fell into Qifu Qiangui\'s trap.', '吕光讨西秦，其弟吕延中乞伏乾归之伏而死，无功。')
ev('Breakaway of Southern and Northern Liang', '南凉、北凉自立', 'evt.independence', 397, 397, [(LL, 'affected'), (SL, 'party', 'start')] + ([(NL, 'party', 'start')] if NL0 == 397 else []),
   'After the defeat by Western Qin, Tufa Wugu proclaimed himself Prince of Xiping and the Juqu cousins made Duan Ye Duke of Jiankang.', '后凉败于西秦后，秃发乌孤称西平王，沮渠氏兄弟推段业为建康公。')
ev('Murong De\'s proclamation at Huatai', '慕容德称王滑台', 'evt.independence', 398, 398, [(SY, 'party', 'start'), (LY, 'affected')], 'Cut off from Longcheng, Murong De took the title Prince of Yan at Huatai; he moved to Guanggu in 399.', '与龙城隔绝，慕容德于滑台称燕王；399年移据广固。')
ev('Later Qin conquest of Luoyang', '后秦取洛阳', 'evt.invasion', 399, 399, [(LQ, 'party'), (EJ, 'affected')], 'Yao Chóng took Luoyang and the cities round it from Jin.', '姚崇自晋手中取洛阳及周边诸城。')
ev('Later Qin conquest of Western Qin', '后秦取西秦', 'evt.invasion', 400, 400, [(WQ, 'party', 'end'), (LQ, 'party')], 'Yao Xing defeated Qifu Qiangui, who surrendered and served Later Qin.', '姚兴击败乞伏乾归，乾归降秦，为其所用。')
ev('Secession of Dunhuang', '敦煌拥李暠自立', 'evt.independence', 400, 400, [(WL, 'party', 'start')] + ([(NL, 'affected')] if NL0 <= 400 else []), 'Tang Yao led the commanderies round Dunhuang out of Northern Liang and offered the rule to Li Gao.', '唐瑶率敦煌周边诸郡脱离北凉，推李暠为主。')
ev('Kumarajiva\'s arrival at Chang\'an', '鸠摩罗什至长安', 'evt.religious', 401, 401, [(LQ, 'party')], 'Yao Xing brought Kumarajiva from Guzang and set him to translating sutras, a turning point of Chinese Buddhism.', '姚兴自姑臧迎鸠摩罗什，令其译经，为汉地佛教之转折。', src='enwiki;felbur2020')
ev('Juqu Mengxun\'s coup', '沮渠蒙逊杀段业', 'evt.coup', 401, 401, [(NL, 'party', 'phase' if NL0 == 397 else 'start')], 'Juqu Mengxun killed Duan Ye and took the throne as Duke of Zhangye.', '沮渠蒙逊杀段业，自称张掖公。')
ev('Battle of Chaibi', '柴壁之战', 'evt.battle', 402, 402, [(NW, 'party'), (LQ, 'party')], 'Tuoba Gui besieged Yao Ping at Chaibi and destroyed the Later Qin relief army under Yao Xing.', '拓跋珪围姚平于柴壁，大破姚兴援军。')
ev('Surrender of Guzang to Later Qin', '吕隆以姑臧降后秦', 'evt.annexation', 403, 403, [(LL, 'party', 'end'), (LQ, 'party')], 'Pressed by Southern and Northern Liang, Lü Long surrendered Guzang and went to Chang\'an.', '迫于南凉、北凉，吕隆以姑臧降，入长安。')
ev('Helian Bobo\'s revolt', '赫连勃勃叛秦', 'evt.revolt', 407, 407, [(XIA, 'party', 'start'), (LQ, 'affected', 'phase')], 'Liu Bobo, a Later Qin governor, seized the Ordos and proclaimed himself Heavenly King of Great Xia.', '后秦地方官刘勃勃据河套，自称大夏天王。')
ev('Battle of Yangwu', '阳武之战', 'evt.battle', 407, 407, [(XIA, 'party'), (SL, 'party')], 'Helian Bobo routed Tufa Rutan\'s army at Yangwu.', '赫连勃勃于阳武大破秃发傉檀军。')
ev('Assassination of Gao Yun', '高云遇刺', 'evt.assassination', 409, 409, [(LY, 'party', 'end'), (NY, 'party', 'start')], 'Gao Yun was killed by his favourites; Feng Ba\'s men killed the assassins and the officials acclaimed Feng Ba.', '高云为宠臣所杀；冯跋之众诛凶手，群臣拥立冯跋。')
ev('Restoration of Western Qin', '西秦复国', 'evt.restoration', 409, 409, [(WQ, 'party', 'phase'), (LQ, 'affected')], 'Qifu Qiangui left Later Qin and restored his state at Mount Dujian as King of Qin.', '乞伏乾归脱离后秦，于度坚山复称秦王。')
ev('Conquest of Southern Yan by Jin', '晋灭南燕', 'evt.invasion', 409, 410, [(SY, 'party', 'end'), (EJ, 'party')], 'Liu Yu won at Linqu and took Guanggu after an eight-month siege; Murong Chao was executed.', '刘裕临朐之战获胜，围广固八月而克之；慕容超被杀。')
ev('Northern Liang capture of Guzang', '北凉取姑臧', 'evt.invasion', 411, 412, [(NL, 'party', 'phase'), (SL, 'affected')], 'Guzang went over to Juqu Mengxun, who moved there and took the title King of Hexi.', '姑臧归于沮渠蒙逊，蒙逊徙都于此，称河西王。')
ev('Western Qin conquest of Southern Liang', '西秦灭南凉', 'evt.invasion', 414, 414, [(SL, 'party', 'end'), (WQ, 'party')], 'Qifu Chipan took Ledu while Tufa Rutan was campaigning against the tribes; Rutan surrendered.', '乞伏炽磐乘秃发傉檀出征诸部之际取乐都；傉檀出降。')
ev('Conquest of Later Qin by Jin', '晋灭后秦', 'evt.invasion', 416, 417, [(LQ, 'party', 'end'), (EJ, 'party')], 'Liu Yu took Luoyang (416) and Chang\'an (417); Yao Hong surrendered.', '刘裕取洛阳（416年）、长安（417年）；姚泓出降。', src='enwiki;britannica')
ev('Xia conquest of Guanzhong', '夏取关中', 'evt.invasion', 417, 418, [(XIA, 'party', 'phase'), (EJ, 'affected')], 'After Liu Yu left, Helian Bobo routed the quarrelling Jin generals and took Chang\'an; he then proclaimed himself emperor.', '刘裕东归后，赫连勃勃大破内讧之晋军，取长安，旋即称帝。')
ev('Northern Liang conquest of Western Liang', '北凉灭西凉', 'evt.invasion', 420, 421, [(WL, 'party', 'end'), (NL, 'party')], 'Juqu Mengxun lured Li Xin into battle and killed him, took Jiuquan (420) and then Dunhuang (421).', '沮渠蒙逊诱李歆出战杀之，取酒泉（420年）、敦煌（421年）。')
ev('Northern Wei conquest of Tongwan', '北魏攻克统万', 'evt.invasion', 426, 427, [(XIA, 'party'), (NW, 'party')], 'Emperor Taiwu took Chang\'an (426) and then Tongwan (427); Helian Chang fled to Shanggui and was captured (428).', '太武帝取长安（426年），继克统万（427年）；赫连昌奔上邽，次年被擒。')
ev('Taiwu\'s campaign against the Rouran', '太武帝北伐柔然', 'evt.invasion', 429, 429, [(RR, 'affected', 'phase'), (NW, 'party')], 'Emperor Taiwu struck deep into the steppe; Datan fled and died, and many Gaoche tribes submitted to Wei.', '太武帝深入漠北；大檀败逃而死，高车诸部多降魏。')
ev('Xia conquest of Western Qin', '夏灭西秦', 'evt.invasion', 431, 431, [(WQ, 'party', 'end'), (XIA, 'party')], 'Helian Ding besieged Nan\'an; Qifu Mumo surrendered and was killed with his clan.', '赫连定围南安；乞伏暮末出降，与宗族同被杀。')
ev('Yang Nandang\'s coup', '杨难当夺位', 'evt.coup', 429, 429, [(LC, 'party', 'phase')], 'Yang Nandang deposed his nephew Yang Baozong and took the throne.', '杨难当废其侄杨保宗而自立。')
ev('Northern Wei conquest of Northern Yan', '北魏灭北燕', 'evt.invasion', 432, 436, [(NY, 'party', 'end'), (NW, 'party')], 'Yearly Wei campaigns besieged Helong; Feng Hong evacuated his people to Goguryeo (436).', '北魏连年围攻和龙；冯弘率民奔高句丽（436年）。')
ev('Northern Wei conquest of Northern Liang', '北魏灭北凉', 'evt.unification', 439, 439, [(NL, 'party', 'phase'), (NW, 'party', 'phase')], 'Emperor Taiwu took Guzang and captured Juqu Mujian, completing the unification of the north.', '太武帝攻克姑臧，俘沮渠牧犍，完成北方统一。', src='enwiki;britannica')
ev('Liu Song conquest of Chouchi', '刘宋取仇池', 'evt.invasion', 442, 442, [(LC, 'affected'), (SONG, 'party')], 'Song\'s Pei Fangming took Chouchi; Yang Nandang fled to Northern Wei.', '宋将裴方明取仇池；杨难当奔北魏。', src='enwiki;zztj124_ws')
ev('Juqu Wuhui\'s capture of Gaochang', '沮渠无讳取高昌', 'evt.invasion', 442, 442, [(NL, 'party')], 'Juqu Wuhui crossed the desert, took Shanshan and then Gaochang, and was named King of Hexi by Song.', '沮渠无讳渡沙漠，取鄯善，继取高昌，受宋封河西王。', src='enwiki;zztj124_ws')
ev('Northern Wei conquest of Chouchi', '北魏取仇池', 'evt.invasion', 443, 443, [(LC, 'party', 'end' if not WUDU else 'phase'), (NW, 'party')], 'Gu Bi and Pi Baozi drove out the Song garrison; Wei made Chouchi a garrison town.', '古弼、皮豹子逐宋军；魏置仇池镇。', src='enwiki;zztj124_ws')
ev('Persecution of Buddhism under Taiwu', '太武灭佛', 'evt.religious', 446, 452, [(NW, 'party')], 'Influenced by Cui Hao and Kou Qianzhi, Taiwu ordered monks killed and temples destroyed; reversed in 452.', '受崔浩、寇谦之影响，太武帝下诏坑沙门、毁寺塔；452年废止。', src='britannica;enwiki')
ev('Taiwu\'s southern campaign', '太武帝南征', 'evt.war', 450, 451, [(NW, 'party'), (SONG, 'party')], 'Answering a Song offensive, Taiwu marched to the Yangtze opposite Jiankang and laid waste Huainan.', '应对宋军北伐，太武帝兵临长江北岸瓜步，蹂躏淮南。')
ev('Founding of the Yungang Grottoes', '开凿云冈石窟', 'evt.religious', 460, 494, [(NW, 'party')], 'Tanyao\'s five caves with colossal Buddhas equated with the Wei emperors began the Yungang cave temples.', '昙曜五窟以巨佛象征北魏诸帝，开云冈石窟之始。', src='britannica')
ev('Rouran conquest of Gaochang', '柔然灭高昌北凉', 'evt.invasion', 460, 460, [(NL, 'party', 'end'), (RR, 'party')], 'The Rouran killed Juqu Anzhou and his clan and made Kan Bozhou king of Gaochang.', '柔然杀沮渠安周及其宗族，立阚伯周为高昌王。')
ev('Equal-field system', '均田制', 'evt.reform', 485, 486, [(NW, 'party')], 'Land was allotted to every adult for life with the three-elders registers, a model for later dynasties.', '按丁授田并立三长制，为后世所效法。', src='britannica;enwiki')
ev('Gaoche secession', '高车西走自立', 'evt.revolt', 487, 487, [(RR, 'affected')], 'Afuzhiluo led over 100,000 tents of the Gaoche west and founded his own kingdom.', '阿伏至罗率高车十余万落西走，自立为王。')
ev('Move of the capital to Luoyang', '孝文帝迁都洛阳', 'evt.reform', 493, 494, [(NW, 'party', 'phase')], 'Under cover of a southern campaign Xiaowen moved the court to Luoyang, then banned Xianbei dress and speech.', '孝文帝以南征为名迁都洛阳，继而禁胡服胡语。', src='britannica;enwiki')
ev('Rebellion of the Six Garrisons', '六镇之乱', 'evt.revolt', 523, 530, [(NW, 'party')], 'The northern frontier garrisons rose against the Luoyang court and spread civil war across the north.', '北边六镇起兵反洛阳朝廷，内战蔓延北方。', src='britannica;enwiki')
ev('Coup against Anagui', '阿那瓌被逐', 'evt.coup', 520, 520, [(RR, 'party', 'phase')], 'Ten days after Anagui\'s accession Shifa rose against him; Anagui fled to Northern Wei and Poluomen was made khagan.', '阿那瓌即位十日，示发起兵；阿那瓌奔北魏，婆罗门被立为可汗。')
ev('Heyin incident', '河阴之变', 'evt.coup', 528, 528, [(NW, 'party', 'phase')], 'Erzhu Rong took Luoyang, drowned Empress Dowager Hu and the boy emperor, and massacred about 2,000 officials.', '尔朱荣入洛阳，沉胡太后与幼主于河，屠戮朝臣约二千人。', src='britannica;enwiki')
ev('Partition of Northern Wei', '北魏分裂', 'evt.partition', 534, 535, [(NW, 'party', 'end'), (EWEI, 'party'), (WWEI, 'party')], 'Emperor Xiaowu fled to Yuwen Tai and Gao Huan enthroned Emperor Xiaojing; Xiaowu\'s death made the split final.', '孝武帝西奔宇文泰，高欢立孝静帝；孝武帝死，分裂遂成。')
if SW['D3'] == 'a':
    ev('Göktürk revolt against the Rouran', '突厥叛柔然', 'evt.revolt', 552, 552, [(RR, 'party')], 'Bumin, refused a Rouran bride, allied with Western Wei and defeated Anagui, who killed himself.', '土门求婚不得，联西魏击败阿那瓌，阿那瓌自杀。', src='enwiki;britannica')
    ev('Göktürk conquest of the Rouran', '突厥灭柔然', 'evt.invasion', 553, 555, [(RR, 'party', 'end')], 'The Turks destroyed the remaining khagans; Western Wei handed Dengshuzi and his 3,000 men over to Muqan.', '突厥灭柔然残部；西魏执邓叔子及其三千人交木杆可汗。')
else:
    ev('Göktürk revolt against the Rouran', '突厥叛柔然', 'evt.revolt', 552, 552, [(RR, 'party', 'end')], 'Bumin, refused a Rouran bride, allied with Western Wei and defeated Anagui, who killed himself.', '土门求婚不得，联西魏击败阿那瓌，阿那瓌自杀。', src='enwiki;britannica')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(FQ, 'Former Qin', 'same', 'Q1471995', 'Snapshots 353–393', '快照为353—393年'), (WY, 'Western Yan', 'same', 'Q1149230', 'Snapshots 387–393', '快照为387—393年'),
      (LY, 'Later Yan', 'same', 'Q1534482', 'Snapshots 387–409', '快照为387—409年'), (LQ, 'Later Qin', 'same', 'Q1730130', 'Snapshots 387–416', '快照为387—416年'),
      (WQ, 'Western Qin', 'same', 'Q1668970', 'Snapshots 387–438 (Cliopatria has no gap for 400–409 and runs past 431)', '快照为387—438年（Cliopatria无400—409年中断，且延至431年以后）'),
      (LL, 'Later Liang', 'same', 'Q2314869', 'Snapshots 387–406', '快照为387—406年'), (NW, 'Northern Wei', 'same', 'Q875305', 'Snapshots 387–533; the 402–438 polygons omit Hebei and Shanxi', '快照为387—533年；402—438年多边形未含河北、山西'),
      (SL, 'Southern Liang', 'same', 'Q1069868', 'Snapshots 397–413', '快照为397—413年'), (SY, 'Southern Yan', 'same', 'Q1329439', 'Snapshots 402–409', '快照为402—409年'),
      (WL, 'Western Liang', 'same', 'Q4186404', 'Snapshots 407–409 only', '快照仅407—409年'), (NL, 'Northern Liang', 'same', 'Q1539360', 'Snapshots 397–440; the Gaochang years (442–460) are not mapped', '快照为397—440年；高昌时期（442—460年）未绘'),
      (RR, 'Rouran Khaganate', 'same', 'Q155361', 'Snapshots 402–554', '快照为402—554年'), (XIA, 'Xia', 'same', 'Q7427', 'Snapshots 410–438; the QID is Cliopatria\'s and should be checked against the Hu Xia item', '快照为410—438年；QID为Cliopatria所给，待核对胡夏条目'),
      (NY, 'Northern Yan', 'same', 'Q2006864', 'Snapshots 410–438', '快照为410—438年')]
for pid, name, rel, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han (P00124-02), #2 Tang (P00266-05),
#     #6 Western Qin (re-cut phase), #12 Rouran (P00201-02); S90a Military yardstick). Duration/Area/Population computed.
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
STDS = G('C', 'The standard technology of steppe peoples in its time.', '使用当时草原民族通行技术。')
RAT = {}
RAT[FQ] = [
    dict(econ=G('B', 'Wang Meng revived Guanzhong farming with irrigation works and resettlement.', '王猛兴修水利、安置流民，复兴关中农业。'),
         mil=G('A', 'Held off Huan Wen (354) and conquered Former Yan (370).', '击退桓温（354年），灭前燕（370年）。'),
         cult=G('B', 'Fu Jian revived the Confucian schools of Chang\'an.', '苻坚于长安重兴儒学。'), tech=STD,
         gov=G('A', 'Wang Meng enforced the law on the powerful and built an efficient administration.', '王猛执法不避权贵，吏治清明。'),
         soc=G('C', 'Fu Sheng\'s terror (355–357), then order under Wang Meng.', '苻生暴政（355—357年），王猛执政后复归安定。')),
    dict(econ=G('B', 'Roads, post stations and markets linked the unified north.', '道路、驿站与市场连通统一之北方。'),
         mil=G('A', 'Unified the north: Former Yan, Chouchi, Sichuan, Former Liang and Dai conquered (370–376).', '统一北方：灭前燕，取仇池、蜀地，灭前凉与代（370—376年）。'),
         cult=G('B', 'Dao\'an\'s Buddhist translation centre at Chang\'an (from 379).', '道安于长安主持译经（379年起）。'), tech=STD,
         gov=G('B', 'One court over many peoples; defeated rulers kept in office; Wang Meng died (375).', '一朝统御诸族；降主仍居官位；王猛卒（375年）。'),
         soc=G('C', 'Mass resettlement of Xianbei, Qiang and Di across the empire.', '鲜卑、羌、氐诸族大规模迁徙。')),
    dict(econ=G('D', 'The north devastated by the wars after the Fei River.', '淝水战后北方毁于兵燹。'),
         mil=G('D', 'Routed at the Fei River (383); the rump lost to Later Qin (394).', '淝水大败（383年）；残部亡于后秦（394年）。'), cult=ORD, tech=STD,
         gov=G('D', 'The empire broke apart; rival courts in Shanxi and Gansu.', '帝国瓦解；山西、陇东并立朝廷。'),
         soc=G('D', 'Famine and war; Chang\'an besieged and plundered (385).', '饥荒与战乱；长安被围、遭劫掠（385年）。'))]
RAT[WY] = [dict(econ=G('D', 'A migrating army with no settled economy until Zhangzi.', '东迁之军，至据长子前无定居经济。'),
                mil=G('C', 'Took Chang\'an (385) but fell to Later Yan (394).', '取长安（385年），终为后燕所灭（394年）。'), cult=ORD, tech=STD,
                gov=G('D', 'Five rulers killed or deposed in 386.', '386年五主或死或废。'), soc=G('D', 'Chang\'an plundered and the Xianbei uprooted from Guanzhong.', '长安遭劫，鲜卑离关中。'))]
RAT[LY] = [
    dict(econ=G('C', 'Hebei farming restored after years of war.', '河北农业于战后恢复。'),
         mil=G('B', 'Retook Hebei and destroyed Zhai Wei (392) and Western Yan (394); routed at Canhe (395).', '收复河北，灭翟魏（392年）、西燕（394年）；参合陂大败（395年）。'),
         cult=ORD, tech=STD, gov=G('C', 'Murong princes as governors under a Chinese-style court.', '慕容宗室任方镇，行汉式朝廷。'), soc=ORD),
    dict(econ=G('D', 'Reduced to Liaoxi after the loss of Hebei.', '失河北后仅保辽西。'),
         mil=G('C', 'Held Longcheng; campaigns against Goguryeo and the Kumo Xi.', '保龙城；征高句丽、库莫奚。'), cult=ORD, tech=STD,
         gov=G('D', 'Usurpation, coups and Murong Xi\'s tyranny.', '篡位、政变与慕容熙之暴政。'), soc=G('D', 'Murong Xi\'s lavish building and cruelty.', '慕容熙大兴土木、残暴。'))]
RAT[LQ] = [
    dict(econ=ORD, mil=G('B', 'Took Chang\'an (386) and repeatedly defeated Fu Deng.', '取长安（386年），屡败苻登。'), cult=ORD, tech=STD,
         gov=G('C', 'A Qiang war leader\'s court at Chang\'an.', '羌人首领于长安所建朝廷。'), soc=ORD),
    dict(econ=G('C', 'Guanzhong farming recovered under a stable court.', '朝局稳定，关中农业恢复。'),
         mil=G('B', 'Took Luoyang (399) and Western Qin (400), Later Liang submitted (401); lost at Chaibi (402).', '取洛阳（399年）、西秦（400年），后凉归附（401年）；柴壁败绩（402年）。'),
         cult=G('A', 'Kumarajiva\'s translation bureau at Chang\'an (from 401) reshaped Chinese Buddhism.', '鸠摩罗什长安译场（401年起）重塑汉地佛教。'), tech=STD,
         gov=G('B', 'A stable court at Chang\'an under Yao Xing.', '姚兴治下长安朝局稳定。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'Lost the north to Xia and fell to Liu Yu (417).', '北境失于夏，终亡于刘裕（417年）。'),
         cult=G('B', 'Kumarajiva\'s school worked on until his death (413).', '鸠摩罗什译场延续至其卒（413年）。'), tech=STD,
         gov=G('C', 'Succession strife among Yao Xing\'s sons.', '姚兴诸子争位。'), soc=ORD)]
RAT[WQ] = [
    dict(econ=G('C', 'Mixed farming and herding in Longxi.', '陇西农牧混合经济。'), mil=G('B', 'Defeated Lü Guang\'s invasion (397).', '击败吕光来伐（397年）。'), cult=ORD, tech=STD,
         gov=G('C', 'Xianbei clan rule with borrowed Chinese titles.', '鲜卑部族统治，借用汉式官号。'), soc=C_LE()),
    dict(econ=G('C', 'Ordinary mixed farming and pastoral economy of the Longxi region.', '陇西一般的农牧混合经济。'),
         mil=G('C', 'Conquered Southern Liang (414) but never threatened the larger regional powers.', '灭南凉（414年），但无力挑战地区强国。'),
         cult=G('C', 'Part of the Chinese Buddhist tradition; Bingling Temple carries a Western Qin dated inscription (420).', '属汉地佛教传统；炳灵寺石窟存西秦纪年题记（420年）。'),
         tech=G('C', 'The standard technology of north-west China in its time.', '使用当时中国西北通行技术。'),
         gov=G('C', 'Xianbei clan leadership with borrowed Chinese titles and little regular administration.', '鲜卑部族统治，借用汉式官号，常规行政薄弱。'),
         soc=G('C', 'Limited evidence; ordinary for the Sixteen Kingdoms period.', '证据有限；十六国时期一般水平。'))]
LC_R = [
    dict(econ=C_LE('mountain farming and herding.', '山地农牧。'), mil=G('C', 'Fought Western Yan, Later Qin and Western Qin; Yang Ding fell (394).', '与西燕、后秦、西秦交战；杨定战死（394年）。'),
         cult=C_LE(), tech=C_LE('the standard technology of the region.', '本地区通行之技术。'), gov=C_LE('a Di chiefdom under Jin titles.', '受晋封号之氐人酋邦。'), soc=C_LE()),
    dict(econ=C_LE('mountain farming and herding.', '山地农牧。'), mil=G('C', 'Took Hanzhong while submitting to Jin and Song.', '取汉中，先后称藩于晋、宋。'),
         cult=C_LE(), tech=C_LE('the standard technology of the region.', '本地区通行之技术。'), gov=C_LE('a Di chiefdom.', '氐人酋邦。'), soc=C_LE()),
    dict(econ=C_LE('mountain farming and herding.', '山地农牧。'), mil=G('D', 'Lost Chouchi to Song (442) and then to Wei (443).', '仇池先失于宋（442年），继失于魏（443年）。'),
         cult=C_LE(), tech=C_LE('the standard technology of the region.', '本地区通行之技术。'), gov=G('C', 'Yang Nandang\'s coup (429) and royal title (436).', '杨难当政变（429年）并称王（436年）。'), soc=C_LE())]
if WUDU:
    LC_R.append(dict(econ=C_LE('mountain farming and herding.', '山地农牧。'), mil=G('D', 'Driven from Chouchi; held fortresses between Song and Wei.', '失仇池；据城堡周旋于宋、魏之间。'),
                     cult=C_LE(), tech=C_LE('the standard technology of the region.', '本地区通行之技术。'), gov=C_LE('a Di chiefdom under Song titles.', '受宋封号之氐人酋邦。'), soc=C_LE()))
RAT[LC] = LC_R
RAT[LL] = [dict(econ=G('C', 'Silk Road trade through Guzang.', '经姑臧之丝路贸易。'), mil=G('C', 'Lost to Western Qin (397) and lost its south and west to breakaways.', '败于西秦（397年），南、西部相继分立。'),
                cult=G('C', 'Kumarajiva lived at Guzang (386–401) but was not set to translating.', '鸠摩罗什居姑臧（386—401年），未事译经。'), tech=STD,
                gov=G('D', 'Breakaways (397) and three rulers killed in 400–401.', '诸部分立（397年），400—401年三主被杀。'), soc=G('D', 'Famine at Guzang under siege (402–403).', '姑臧被围，饥荒（402—403年）。'))]
RAT[NW] = [
    dict(econ=G('C', 'Pastoralism, with captive farmers resettled round Shengle.', '游牧，安置俘获农户于盛乐一带。'), mil=G('A', 'Crushed Later Yan at Canhe Slope (395) and took Hebei (396–398).', '参合陂大破后燕（395年），取河北（396—398年）。'),
         cult=ORD, tech=STD, gov=G('C', 'A tribal confederation under the Tuoba prince.', '拓跋王统领之部落联盟。'), soc=ORD),
    dict(econ=G('B', 'Tribes settled as farmers and peasants deported to fill Pingcheng\'s fields.', '离散部落从事农耕，迁徙农民充实平城。'), mil=G('B', 'Won at Chaibi (402); wars with the Rouran and Song.', '柴壁获胜（402年）；与柔然、宋交战。'),
         cult=ORD, tech=STD, gov=G('B', 'A Chinese-style bureaucracy with Han ministers such as Cui Hao.', '汉式官僚体制，任用崔浩等汉人大臣。'), soc=ORD),
    dict(econ=G('B', 'Captives and herds from the conquests enriched the north.', '征服所得人口牲畜充实北方。'),
         mil=G('A', 'Destroyed Xia, Northern Yan and Northern Liang and routed the Rouran (429).', '灭夏、北燕、北凉，大破柔然（429年）。'),
         cult=G('B', 'Cui Hao\'s state history and Kou Qianzhi\'s Daoist church.', '崔浩修国史，寇谦之立新天师道。'), tech=STD,
         gov=G('B', 'Cui Hao\'s administration under an active emperor.', '有为之君主下崔浩执政。'), soc=ORD),
    dict(econ=G('B', 'One northern economy, with Silk Road trade through Hexi.', '北方经济统一，丝路贸易经河西。'),
         mil=G('B', 'Reached the Yangtze (450) and took Huaibei from Song (466–469).', '兵临长江（450年），自宋取淮北（466—469年）。'),
         cult=G('A', 'The Yungang caves from 460, the first great style of Chinese Buddhist sculpture (Britannica).', '460年起开凿云冈石窟，为汉地佛教造像第一大风格（大英百科）。'),
         tech=G('B', 'Cave temples carved on a monumental scale at Yungang.', '云冈大规模开凿石窟寺。'),
         gov=G('B', 'One administration over the north; Taiwu\'s purge of Cui Hao (450).', '统一北方之行政；太武帝诛崔浩（450年）。'),
         soc=G('C', 'Persecution of Buddhists (446–452), then relief under Wencheng.', '太武灭佛（446—452年），文成帝时宽缓。')),
    dict(econ=G('A', 'The equal-field system (485) allotted land to every adult, a model for later dynasties.', '均田制（485年）按丁授田，为后世所效法。'),
         mil=G('B', 'Held the Rouran and Southern Qi at bay.', '抵御柔然与南齐。'), cult=G('A', 'The imperial caves at Yungang (471–494).', '云冈皇家石窟（471—494年）。'),
         tech=G('B', 'Yungang\'s great carved caves and temple building.', '云冈大型石窟与寺院营造。'),
         gov=G('A', 'Official salaries (484), equal fields and three-elders registers (485–486).', '班俸禄（484年），均田、三长（485—486年）。'),
         soc=G('B', 'Land allotment and registers curbed the magnates\' hold on peasants.', '授田与户籍抑制豪强对农民之控制。')),
    dict(econ=G('A', 'Luoyang, rebuilt from 494, grew into a great Buddhist and trading city.', '洛阳自494年重建，成为佛教与商贸大都会。'),
         mil=G('B', 'Took Nanyang (498), Shouchun (500) and Hanzhong (504) from the south.', '自南朝取南阳（498年）、寿春（500年）、汉中（504年）。'),
         cult=G('A', 'Luoyang rebuilt as a Chinese capital; the Guyang and Binyang caves at Longmen (Britannica).', '重建洛阳为汉式都城；龙门古阳洞、宾阳洞（大英百科）。'),
         tech=G('B', 'Luoyang\'s planned walls and wards; monumental cave temples.', '洛阳规划之城墙与里坊；大型石窟寺。'),
         gov=G('A', 'Xiaowen\'s reforms of dress, language, surnames and ranks (495–496).', '孝文帝改革服饰、语言、姓氏与门第（495—496年）。'),
         soc=G('B', 'Xianbei and Han elites merged by intermarriage and new surnames.', '鲜卑与汉人士族通婚、改姓而融合。')),
    dict(econ=G('B', 'Luoyang\'s wealth poured into monasteries amid revolts.', '洛阳财富倾注于寺院，叛乱迭起。'),
         mil=G('C', 'Lost the frontier to the Six Garrisons rising (from 523).', '六镇之乱（523年起）失北边。'),
         cult=G('A', 'The Yongning pagoda (516) and Luoyang\'s many monasteries.', '永宁寺塔（516年）与洛阳众多寺院。'), tech=G('B', 'The great wooden Yongning pagoda (516).', '巨大之木构永宁寺塔（516年）。'),
         gov=G('D', 'Empress Dowager Hu\'s corrupt regencies and Yuan Cha\'s coup (520).', '胡太后腐败临朝与元叉政变（520年）。'), soc=G('D', 'Frontier revolts, famine and the sale of offices.', '边镇叛乱、饥荒与卖官。')),
    dict(econ=G('C', 'A war-torn north after the Heyin massacre.', '河阴之变后北方饱受战乱。'), mil=G('C', 'Civil wars between the Erzhu, Gao Huan and Yuwen Tai.', '尔朱氏、高欢、宇文泰之间内战。'),
         cult=G('B', 'Work at Longmen continued; Luoyang\'s Buddhist culture.', '龙门造像延续；洛阳佛教文化。'), tech=STD,
         gov=G('D', 'Puppet emperors made and killed by generals.', '权臣废立、弑杀傀儡皇帝。'), soc=G('D', 'The massacre at Heyin (528) and civil war.', '河阴屠戮（528年）与内战。'))]
RAT[SL] = [dict(econ=G('C', 'Herding and farming in the Huang valley.', '湟水流域农牧。'), mil=G('C', 'Took Guzang (406) but lost at Yangwu (407) and fell to Western Qin (414).', '得姑臧（406年），阳武败绩（407年），亡于西秦（414年）。'),
                cult=ORD, tech=STD, gov=G('C', 'Tufa tribal leadership with Chinese titles.', '秃发部族统治，用汉式官号。'), soc=ORD)]
RAT[SY] = [dict(econ=G('C', 'Shandong farming round Guanggu.', '广固一带山东农业。'), mil=G('D', 'Lost to Liu Yu at Linqu and Guanggu (409–410).', '临朐、广固败于刘裕（409—410年）。'),
                cult=ORD, tech=STD, gov=G('C', 'Murong De\'s court at Guanggu; Murong Chao\'s misrule.', '慕容德立朝广固；慕容超失政。'), soc=ORD)]
RAT[WL] = [dict(econ=G('C', 'Oasis farming at Dunhuang and Jiuquan.', '敦煌、酒泉绿洲农业。'), mil=G('C', 'Held off Northern Liang until Li Xin\'s rash attack (420).', '抵御北凉，至李歆冒进（420年）。'),
                cult=G('B', 'Li Gao\'s Confucian schools; Dunhuang a centre of learning.', '李暠兴儒学；敦煌为学术重镇。'), tech=STD,
                gov=G('B', 'Li Gao\'s court of local gentry and moderate rule.', '李暠以本地士族治国，宽和。'), soc=ORD)]
NL_R = [
    dict(econ=ORD, mil=G('B', 'Defeated Southern Liang (406) and held Zhangye.', '击败南凉（406年），保张掖。'), cult=ORD, tech=STD, gov=G('C', 'Mengxun\'s rule as Duke of Zhangye.', '蒙逊以张掖公统治。'), soc=ORD),
    dict(econ=G('B', 'Silk Road trade through the whole Hexi corridor.', '丝路贸易贯通整个河西走廊。'), mil=G('B', 'Destroyed Western Liang (421).', '灭西凉（421年）。'),
         cult=G('B', 'Dharmakṣema translated the Nirvana Sutra at Guzang; the Tiantishan caves.', '昙无谶于姑臧译《涅槃经》；天梯山石窟。'), tech=STD,
         gov=G('B', 'Mengxun\'s long and stable rule.', '蒙逊长期稳定之治。'), soc=ORD),
    dict(econ=G('C', 'Oasis trade at Gaochang.', '高昌绿洲贸易。'), mil=G('C', 'Took Gaochang (442); destroyed by the Rouran (460).', '取高昌（442年）；为柔然所灭（460年）。'), cult=ORD, tech=STD, gov=ORD, soc=ORD)]
if SW['D4'] == 'a':
    NL_R.insert(0, dict(econ=ORD, mil=G('C', 'Broke away from Later Liang (397).', '脱离后凉（397年）。'), cult=ORD, tech=STD,
                        gov=G('C', 'Duan Ye a figurehead; power with the Juqu cousins.', '段业为名义之主；权在沮渠兄弟。'), soc=ORD))
RAT[NL] = NL_R
RR_R = [
    dict(econ=G('C', 'Steppe pastoralism with tribute and raids.', '草原游牧，辅以贡赋与掠夺。'), mil=G('B', 'Subdued the Gaoche and fought Wei along the frontier.', '降服高车，与魏缘边交战。'),
         cult=G('D', 'No script or lasting record of its own survives.', '无自有文字与传世记录。'), tech=STDS, gov=G('C', 'Shelun\'s units of thousands and hundreds under the new khagan title.', '社崘以千、百为军制，始称可汗。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。')),
    dict(econ=G('C', 'Steppe pastoralism with tribute from the Tarim states.', '草原游牧，塔里木诸国纳贡。'), mil=G('C', 'Defeated by Wei (429, 443, 449) but took Gaochang (460).', '屡败于魏（429、443、449年），然取高昌（460年）。'),
         cult=G('D', 'No script or lasting record of its own survives.', '无自有文字与传世记录。'), tech=STDS, gov=G('C', 'A tribal confederation under the khagan.', '可汗统领之部落联盟。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。')),
    dict(econ=G('C', 'An ordinary steppe pastoral economy supplemented by raids and tribute.', '一般草原游牧经济，辅以掠夺与贡赋。'),
         mil=G('B', 'Steppe hegemony and repeated pressure on Northern Wei\'s frontier.', '称霸漠北，屡犯北魏边境。'),
         cult=G('D', 'No script or lasting record of its own survives; known from Chinese sources.', '无自有文字与传世记录，事迹见于汉文史籍。'), tech=STDS,
         gov=G('C', 'Tribal confederation under the khagan, with little regular administration.', '可汗统领的部落联盟，常规行政薄弱。'),
         soc=G('C', 'Limited evidence; ordinary for steppe peoples of the period.', '证据有限；同期草原民族一般水平。')),
    dict(econ=G('C', 'Herds revived; seed and trade from the Wei states.', '畜牧复苏；自魏诸国得种子与贸易。'),
         mil=G('B', 'Ended the Gaoche threat (541); destroyed by the Göktürks (552–555).' if SW['D3'] == 'a' else 'Ended the Gaoche threat (541); defeated by the Göktürks (552).',
               '终结高车之患（541年）；为突厥所灭（552—555年）。' if SW['D3'] == 'a' else '终结高车之患（541年）；为突厥所败（552年）。'),
         cult=G('C', 'Buddhism at court; Brahmi-script inscriptions are attributed to the Rouran.', '宫廷奉佛；婆罗米文铭文归于柔然。'), tech=STDS,
         gov=G('B', 'Anagui reformed his court on Chinese lines with a Han chancellor.', '阿那瓌仿汉制改革，以汉人为相。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。'))]
RAT[RR] = RR_R
RAT[XIA] = [
    dict(econ=ORD, mil=G('B', 'Raided Later Qin and routed Southern Liang at Yangwu (407).', '侵扰后秦，阳武大破南凉（407年）。'), cult=ORD,
         tech=G('B', 'Tongwan\'s steamed-earth walls, built so hard that no awl could pierce them.', '统万城蒸土筑墙，锥不能入。'),
         gov=G('C', 'Heavenly King and Grand Chanyu over tribes and Chinese.', '天王兼大单于，统胡汉。'), soc=G('D', 'Builders were killed if an awl pierced the wall.', '筑城者若锥入墙即被杀。')),
    dict(econ=ORD, mil=G('B', 'Took Guanzhong from Jin (418); lost Tongwan to Wei (427).', '自晋取关中（418年）；统万失于魏（427年）。'), cult=ORD,
         tech=G('B', 'Tongwan, one of the strongest fortress cities of its age.', '统万城，当时最坚固之城池之一。'), gov=ORD, soc=ORD)]
RAT[NY] = [dict(econ=G('C', 'Farming and trade in Liaoxi.', '辽西农业与贸易。'), mil=G('C', 'Survived Wei\'s campaigns until 436.', '抵御魏军至436年。'), cult=ORD, tech=STD,
                gov=G('B', 'Feng Ba\'s frugal rule and peace with Goguryeo and the Rouran.', '冯跋节俭为治，与高句丽、柔然和好。'), soc=ORD)]
for pid, rows_ in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, g in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;britannica' if pid in (FQ, NW, RR, LY, LQ) else 'enwiki', rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()

# ------------------------------------------------------------------ 12. rubric anchor #6: the re-cut Western Qin phase (§1a Ph9; rubric §5 note)
WQA = PH[WQ][1]
p = 'docs/rating-rubric.md'
txt = open(p, encoding='utf-8').read()
old_row = '| 6 | Western Qin · P00188-02 (409–418) |'
if old_row in txt:
    txt = txt.replace(old_row, f'| 6 | Western Qin · {WQA} (409–431) |')
    txt = txt.replace('**6. Western Qin · Apex regional control (409–418)** — *Western Qin; Bingling Temple* — the anchor for a typical small state',
                      f'**6. Western Qin · Restoration to the fall (409–431)** — *Western Qin; Bingling Temple* — the anchor for a typical small state. '
                      f'*Re-phased in S94 (Ph9): the legacy phase P00188-02 (409–418) became {WQA} (409–431); grades and lines unchanged.*')
    open(p, 'w', encoding='utf-8', newline='').write(txt)
