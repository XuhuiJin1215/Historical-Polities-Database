"""S91 — S3-G01-B3a: Qin–Han China and its neighbours: Western Chu, Western Han (with the Gengshi restoration), Xin, Eastern Han,
Chengjia, Nanyue, Minyue, the Xiongnu and Tanshihuai's Xianbei.
PROPOSED 2026-11-09; APPLIED 2026-11-09 with D1 b (Xuhui: historians treat the Gengshi regime as a polity of its own), D2 a, D3 a
(report notes/sessions/2026-11-09-S91-G01-B3a.md). Template: changes/S90_G01_B2b.py.

Work order (docs/workflow.md, Stage 3): names -> spans (Gengshi span, Minyue start) -> re-phasing (§1a) -> rulers -> attributes ->
codes -> measures (§7b) -> events (§4a) -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired (V45). Also: P01438 wikidata cleared (S90 fetch: the item is the person Han Guang); exclusion of the
Southern Xiongnu (I2 T1, a screening find).

Switches (recommendation first; every alternative tested, see the report):
  D1 Gengshi Han (23–25):   'a' second span of Western Han: Liu Xuan, of the Liu house by established descent (Emperor Jing ->
                                Prince Ding of Changsha), restored the Han title and order after 14 years of Xin (§3.3 criteria 1–5);
                                historiography does not count it as a new dynasty (enwiki's list: "Continuation of Han"); it collapsed
                                when the Chimei took Chang'an (25), and Liu Xiu re-founded Han at Luoyang (R3: Eastern Han)
                            | 'b' a new polity "Han (Gengshi)" 23–25, linked restoration_of Western Han
                            | 'c' Eastern Han counted from 23, Gengshi as its first phase (Liu Xiu was Gengshi's general: a takeover
                                within the same house, title rule)
  D2 Start of Minyue:       'a' 333 BCE (circa, disputed): the Yue princes scattered along the coast after Chu killed King Wujiang
                                (S90 D3 a ended Yue in 333); Cliopatria starts Minyue in 333; nominal start 306 kept in the note
                            | 'b' 306 BCE (Stage 2; enwiki infobox, Yang Kuan's date for the fall of Yue)
                            | 'c' no first span: Minyue starts in 202 BCE with Wuzhu's enfeoffment; the pre-Qin kingship of Wuzhu's house
                                is known only from the Shiji's retrospective remark, so it goes into the note as "Nominal start: 333"
  D3 Southern Xiongnu:      'a' exclusion (I2 T1): from 50 CE a Han envoy with troops resided at the chanyu's court, the Southern Xiongnu
                                fought on Han's orders, and the court installed or deposed chanyus (e.g. 143); territory to Eastern Han
                            | 'b' not recorded (left for the G1 gap-filling batch)

Run from the repo root:  python changes/S91_G01_B3a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S91_{k}', v) for k, v in (('D1', 'b'), ('D2', 'a'), ('D3', 'a'))}   # Xuhui 2026-11-09: D1 b, D2 a, D3 a
d = Data('.', session='S91')
W = 'enwiki;zhwiki'
DENS = 16                     # persons per km2 (S87 D8), used only for Western Chu and Chengjia
WCHU, WHAN, XIN, EHAN, CJ, NY, MY, XN, XB = 'P00121', 'P00124', 'P00144', 'P00147', 'P00146', 'P00122', 'P00107', 'P00120', 'P01398'
ALL = (WCHU, WHAN, XIN, EHAN, CJ, NY, MY, XN, XB)
GENG = None                   # polity ID of Gengshi Han under D1 b

d.add_source('houhanshu_ws', 'Fan Ye, Hou Hanshu (后汉书), ch. 11, 刘玄刘盆子列传, read on Chinese Wikisource (zh.wikisource.org) through search extracts',
             'https://zh.wikisource.org/zh/後漢書/卷11', '2026-11-09',
             'Primary text; Liu Xuan enthroned on the Yu river (23 CE, second month), capital at Wan, then Luoyang and Chang\'an; the Chimei')
d.add_source('zztj_ws', 'Sima Guang, Zizhi Tongjian (资治通鉴), ch. 40, read on Chinese Wikisource (zh.wikisource.org) through search extracts',
             'https://zh.wikisource.org/wiki/資治通鑑/卷040', '2026-11-09',
             'Primary compilation; Gongsun Shu enthroned in the fourth month of 25 CE with the state name Chengjia (成家)')
d.add_source('quanhouhanwen_ws', 'Yan Kejun (ed.), Quan Hou Han wen (全后汉文), ch. 11 (Liu Xuan), read on Chinese Wikisource',
             'https://zh.wikisource.org/zh-hant/全後漢文/卷十一', '2026-11-09',
             'Summary of Liu Xuan\'s reign: capital Wan, Luoyang, Chang\'an; three years on the throne; surrendered to the Chimei')

# ------------------------------------------------------------------ 0. S90 follow-up: P01438 carries the person's item
d.set_polity('P01438', wikidata='', source='enwiki')

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(WCHU, 'Western Chu'), (WHAN, 'Western Han'), (XIN, 'Xin dynasty'), (EHAN, 'Eastern Han'), (CJ, 'Chengjia'),
               (NY, 'Nanyue'), (MY, 'Minyue'), (XN, 'Xiongnu'), (XB, 'Xianbei state')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.add_name(WCHU, 'alternative', 'Chu', '楚', start=-206, end=-202, source=W,
           note_en='Xiang Yu\'s state was Chu; "Western Chu" is his title "Hegemon-King of Western Chu"', note_zh='项羽之国即楚；“西楚”出自其“西楚霸王”之号')
d.add_name(MY, 'official', 'Dongyue', '东越', start=-135, end=-110, source=W,
           note_en='Yushan was recognised by Han as King of Dongyue (Eastern Yue) after 135 BCE', note_zh='前135年后余善受汉封为东越王')

# ------------------------------------------------------------------ 2. spans: tier notes, Gengshi, Minyue start
def tier(pid, add_en, add_zh, src, span=1):
    s = [x for x in d.spans(pid) if x['span_no'] == str(span)][0]
    d.set_span(pid, span, note_en=(s['note_en'] + '. ' if s['note_en'] and not s['note_en'].endswith('.') else (s['note_en'] + ' ' if s['note_en'] else '')) + add_en,
               note_zh=(s['note_zh'] + '。' if s['note_zh'] and not s['note_zh'].endswith('。') else s['note_zh']) + add_zh, source=src)
tier(WCHU, 'From Xiang Yu\'s division of the empire into the Eighteen Kingdoms (206 BCE), when he took the title Hegemon-King of Western Chu with '
     'nine commanderies of Liang and Chu, to his death at Gaixia (202 BCE). The Eighteen Kingdoms\' appointed kings are recorded in exclusions.csv (I5 V1). '
     'Evidence tier A (I4 v1.24): first contemporary record 206 BCE (the Shiji\'s monthly table, ch. 16, from the court records of the time). '
     'Only Wikipedia and ctext were read for this record.',
     '自项羽分封十八国（前206年）、自号西楚霸王、王梁楚九郡起，至前202年垓下之败。十八国所立诸王记入exclusions.csv（I5 V1）。'
     '证据等级A（I4 v1.24）：最早同时代记载为前206年（《史记》卷十六月表）。此记载仅据维基百科与ctext。', 'enwiki;ctext')
tier(WHAN, 'Evidence tier A (I4 v1.24): first contemporary record 206 BCE (the Shiji\'s monthly table; the Zhangjiashan legal texts of 186 BCE '
     'are contemporary Han documents). Only Wikipedia and ctext were read for this record.',
     '证据等级A（I4 v1.24）：最早同时代记载为前206年（《史记》月表；前186年张家山汉简律令为同时代汉代文书）。此记载仅据维基百科与ctext。', 'enwiki;ctext;archontology')
tier(XIN, 'From Wang Mang\'s enthronement (10 January 9 CE) to the fall of Chang\'an and his death (6 October 23 CE). Evidence tier A (I4 v1.24): '
     'first contemporary record 9 CE (Xin coins and measuring vessels inscribed with the reign; the Hanshu, ch. 99). Only Wikipedia was read for this record.',
     '自王莽即真（公元9年1月10日）起，至23年10月6日长安陷落、王莽死。证据等级A（I4 v1.24）：最早同时代记载为公元9年（新莽钱币与量器铭文；《汉书》卷九十九）。此记载仅据维基百科。', 'enwiki')
tier(EHAN, 'From Liu Xiu\'s enthronement at Hao (5 August 25 CE) to Emperor Xian\'s abdication to Cao Pi (11 December 220). A new polity under R3: '
     'Liu Xiu re-founded Han at Luoyang after the Gengshi regime fell to the Chimei. Evidence tier A (I4 v1.24): first contemporary record 25 CE '
     '(the Hou Hanshu\'s annals; Eastern Han stelae and bamboo documents). Only Wikipedia and Wikisource were read for this record.',
     '自刘秀于鄗即皇帝位（25年8月5日）起，至220年12月11日汉献帝禅位于曹丕。依R3为新政权：更始政权为赤眉所灭后，刘秀于洛阳重建汉朝。'
     '证据等级A（I4 v1.24）：最早同时代记载为25年（《后汉书》本纪；东汉碑刻与简牍）。此记载仅据维基百科与维基文库。', 'enwiki;houhanshu_ws')
tier(CJ, 'Gongsun Shu, Xin governor of Daoqiang, seized Chengdu (23 CE), called himself King of Shu (24) and was enthroned as emperor with the state '
     'name Chengjia in the fourth month of 25 (Zizhi Tongjian ch. 40); counted from the imperial proclamation, the kingship of 24 in the note. '
     'Ends when Wu Han took Chengdu and Gongsun Shu died of his wounds (December 36). Evidence tier A (I4 v1.24): first contemporary record 25 CE '
     '(the Hou Hanshu, ch. 13; Gongsun Shu\'s iron coins). Only Wikipedia and Wikisource were read for this record.',
     '王莽导江卒正公孙述据成都（23年），24年自立为蜀王，25年四月即皇帝位、国号成家（《资治通鉴》卷四十）；自称帝起算，24年称王见注。'
     '36年12月吴汉破成都、公孙述伤重而死而止。证据等级A（I4 v1.24）：最早同时代记载为25年（《后汉书》卷十三；公孙述铁钱）。此记载仅据维基百科与维基文库。', 'enwiki;zztj_ws')
tier(NY, 'Ends 111 BCE, when the Han generals Lu Bode and Yang Pu took Panyu and captured Zhao Jiande and Lü Jia. A Han vassal kingdom 196–183 and '
     '179–111 BCE by nominal submission only: it kept its own kings, army and administration (I1 not breached). Evidence tier A (I4 v1.24): first '
     'contemporary record 196 BCE (Lu Jia\'s mission, Shiji ch. 97 and 113); the tomb of Zhao Mo (Guangzhou, excavated 1983) holds Nanyue\'s own seals. '
     'Only Wikipedia was read for this record.',
     '前111年汉将路博德、杨仆破番禺，俘赵建德、吕嘉而止。前196—前183年与前179—前111年为汉之藩属，仅名义臣服：自有君主、军队与行政（未违I1）。'
     '证据等级A（I4 v1.24）：最早同时代记载为前196年（陆贾使南越，《史记》卷九十七、一百一十三）；广州南越王墓（1983年发掘）出土南越自用玺印。此记载仅据维基百科。', 'enwiki')
tier(XN, 'Nominal end: 93 CE (Yuchujian, set up by Han as Northern Chanyu in 91, was killed in 93); remnants in the Western Regions until '
     'the Xianbei crushed them (c. 155). Evidence tier A (I4 v1.24): first contemporary record c. 220 BCE (Touman in the Shiji, ch. 110, from Han '
     'records of the frontier; Han–Xiongnu treaties of 198 BCE onwards). Only Wikipedia and Seshat were read for this record.',
     '名义终年：93年（汉于91年所立北单于於除鞬93年被杀）；余部留西域，约155年为鲜卑所破。证据等级A（I4 v1.24）：最早同时代记载约前220年'
     '（《史记》卷一百一十所载头曼，据汉代边事记录；前198年起之汉匈和约）。此记载仅据维基百科与Seshat。', 'enwiki;seshat')
tier(XB, 'Tanshihuai\'s death: 181; Helian\'s death is dated c. 185–189 (enwiki\'s articles differ). Evidence tier A (I4 v1.24): first contemporary '
     'record 156 (the raid on Yunzhong, Hou Hanshu ch. 90). Only Wikipedia was read for this record.',
     '檀石槐卒于181年；和连之死约在185—189年（英文维基各条目不一）。证据等级A（I4 v1.24）：最早同时代记载为156年（寇云中，《后汉书》卷九十）。此记载仅据维基百科。', 'enwiki')

GENG_NOTE_EN = ('After a gap (9–23 CE: Wang Mang\'s Xin dynasty), the Lülin generals enthroned Liu Xuan, a descendant of Emperor Jing through Prince '
                'Ding of Changsha, as Emperor of Han on the Yu river (11 March 23; Hou Hanshu ch. 11). §3.3 holds: the Liu house by established descent, '
                'the Han title and imperial order restored, a gap of 14 years; historiography does not count the Gengshi regime as a new dynasty '
                '(enwiki\'s list of Han emperors: "Continuation of Han"). The capital moved from Wan to Luoyang (23) and Chang\'an (24). '
                'Ends 25 CE, when the Chimei took Chang\'an and Liu Xuan surrendered; Liu Xiu had proclaimed himself emperor at Hao in August 25 (Eastern Han, R3).')
GENG_NOTE_ZH = ('经中断（公元9—23年：王莽新朝）后，绿林诸将立汉景帝之后、长沙定王一系之刘玄为汉帝于淯水之上（23年3月11日；《后汉书》卷十一）。'
                '符合§3.3：刘氏宗室，世系明确；恢复汉之国号与帝制；中断14年；史家不以更始政权为新朝（英文维基汉帝列表作“汉之延续”）。都城自宛迁洛阳（23年）、长安（24年）。'
                '25年赤眉入长安、刘玄出降而止；刘秀已于同年8月在鄗称帝（东汉，R3）。')
GENG_PHASE = {'name_en': 'Gengshi restoration', 'name_zh': '更始政权',
              'note_en': 'Short phase: a span after a gap (§1a Ph2c). From the enthronement of Liu Xuan (23 CE): Xin fell, the court moved to Luoyang and Chang\'an, '
                         'and the regional commanders broke away until the Chimei took Chang\'an (25).',
              'note_zh': '短阶段：中断后之存续区间（§1a Ph2c）。自刘玄即位（23年）起：新朝覆灭，朝廷迁洛阳、长安，各地将领离心，至25年赤眉入长安。'}
SRC_GENG = 'enwiki;zhwiki;houhanshu_ws;quanhouhanwen_ws'
if SW['D1'] == 'a':
    d.add_span(WHAN, start=23, end=25, source=SRC_GENG, certainty='probable', note_en=GENG_NOTE_EN, note_zh=GENG_NOTE_ZH, phase=GENG_PHASE)
elif SW['D1'] == 'b':
    GB_EN = ('The Lülin generals enthroned Liu Xuan, a descendant of Emperor Jing through Prince Ding of Changsha, as Emperor of Han on the Yu river '
             '(11 March 23; Hou Hanshu ch. 11), with the era name Gengshi. A polity of its own, as historians treat it (Xuhui, S91 D1 b): known as Xuan Han '
             '(玄汉) or the Gengshi regime, it is counted neither with Western Han, whose throne had lapsed for 14 years under Xin, nor with Eastern Han, '
             'which Liu Xiu founded against it; linked restoration_of Western Han. The capital moved from Wan to Luoyang (23) and Chang\'an (24). '
             'Ends 25 CE, when the Chimei took Chang\'an and Liu Xuan surrendered. Evidence tier A (I4 v1.24): first contemporary record 23 CE '
             '(the Hou Hanshu\'s biography, from the Eastern Han court records). Only Wikipedia and Wikisource were read for this record.')
    GB_ZH = ('绿林诸将立汉景帝之后、长沙定王一系之刘玄为汉帝于淯水之上（23年3月11日；《后汉书》卷十一），建元更始。依史家通例单列为一政权（Xuhui，S91 D1 b）：'
             '史称玄汉或更始政权，既不计入西汉（新朝间帝位中断14年），亦不计入与之对立而建之东汉；以restoration_of关联西汉。都城自宛迁洛阳（23年）、长安（24年）。'
             '25年赤眉入长安、刘玄出降而止。证据等级A（I4 v1.24）：最早同时代记载为23年（《后汉书》本传，据东汉官方记录）。此记载仅据维基百科与维基文库。')
    GENG = d.add_polity(fields={'name_en': 'Han', 'name_zh': '汉', 'qualifier_en': 'Gengshi', 'qualifier_zh': '更始', 'region_id': 'reg.east_asia',
                                'present_day_codes': 'CHN', 'founder_en': 'Liu Xuan', 'founder_zh': '刘玄', 'evidence_tier': 'A'},
                        spans=[{'start': '23', 'end': '25', 'certainty': 'probable', 'source': SRC_GENG, 'note_en': GB_EN, 'note_zh': GB_ZH}],
                        phases=[dict(GENG_PHASE, start='23', end='25', note_en=GENG_PHASE['note_en'].replace('Short phase: a span after a gap (§1a Ph2c). ', 'Short phase: the whole polity. '),
                                     note_zh=GENG_PHASE['note_zh'].replace('短阶段：中断后之存续区间（§1a Ph2c）。', '短阶段：政权全期。'))],
                        ratings={}, source=SRC_GENG, reason_en='Gengshi Han as its own polity (S91 D1 b, Xuhui)')
    d.add_name(GENG, 'historiographic', 'Xuan Han', '玄汉', source=W)
    d.add_relation(GENG, WHAN, 'restoration_of', source=SRC_GENG, note_en='The Liu house restored Han after Xin', note_zh='新朝之后刘氏恢复汉朝')
    d.add_relation(XIN, GENG, 'succeeded_by', source=SRC_GENG)
    d.add_relation(GENG, EHAN, 'succeeded_by', source=SRC_GENG)
    d.delete_relation(XIN, EHAN, 'succeeded_by', reason='the Gengshi Han (23–25) now stands between Xin and Eastern Han', source=SRC_GENG)
else:  # c: Eastern Han from 23
    s = d.spans(EHAN)[0]
    d.set_span(EHAN, 1, start=23, source=SRC_GENG,
               note_en='Counted from the enthronement of Liu Xuan, the Gengshi Emperor (23 CE); Liu Xiu, his general, took the throne within the same house '
                       '(title rule) at Hao in August 25. ' + s['note_en'], note_zh='自更始帝刘玄即位（23年）起算；其将刘秀于25年8月在鄗以同宗即位（称号规则）。' + s['note_zh'])

if SW['D2'] in ('a', 'b'):
    st = -333 if SW['D2'] == 'a' else -306
    d.set_span(MY, 1, start=st, start_precision='circa', certainty='disputed', source='enwiki;cliopatria;ctext',
               note_en=('After King Wei of Chu killed King Wujiang of Yue (333 BCE), Yue princes ruled "along the coast, some calling themselves king, some lord" '
                        '(Shiji ch. 41); Wuzhu and Yao, descendants of Goujian, were kings in Min until Qin "demoted them to chieftains and made their land '
                        'the Minzhong commandery" (Shiji ch. 114). Cliopatria starts Minyue in 333 BCE. ' if st == -333 else
                        'Founded by the Yue royal house after the fall of Yue (Yang Kuan\'s date, 306 BCE). ')
               + 'Nominal start: ' + ('306 BCE (Yang Kuan\'s date for Chu\'s final conquest of Yue; enwiki\'s infobox). ' if st == -333 else '333 BCE (the Shiji). ')
               + 'Ends 222 BCE, when Qin conquered the Yue lands. No dated ruler before Wuzhu. Evidence tier A for the polity (I4 v1.24): first contemporary '
                 'record 202 BCE (Wuzhu\'s enfeoffment in the Han records used by the Shiji); none for this first span. Only Wikipedia, Cliopatria and Shiji '
                 'extracts were read for this record.',
               note_zh=('楚威王杀越王无彊（前333年）后，越诸族子“滨于江南海上，或为王，或为君”（《史记》卷四十一）；勾践之后无诸、摇为闽地之王，'
                        '秦“皆废为君长，以其地为闽中郡”（《史记》卷一百一十四）。Cliopatria以前333年为闽越之始。' if st == -333 else '越亡后越王族所建（杨宽定前306年）。')
               + '名义起始：' + ('前306年（杨宽定楚最终灭越之年；英文维基信息框）。' if st == -333 else '前333年（《史记》）。')
               + '前222年秦取越地而止。无诸以前无有纪年之君。政权证据等级A（I4 v1.24）：最早同时代记载为前202年（《史记》所据汉代记录载无诸受封）；本区间无。此记载仅据维基百科、Cliopatria与《史记》摘录。')
else:   # c: drop the first span
    s2 = d.spans(MY)[1]
    d.t['spans'].remove(d.spans(MY)[0])
    old1 = [p for p in d.phases(MY) if int(p['start']) < -202]
    for p in old1:
        d.t['phases'].remove(p); d._drop_scope(p['phase_id'], 'first span removed (S91 D2 c)')
        d._note('delete_row', p['phase_id'], 'phases: first span removed (S91 D2 c)', 'enwiki;ctext')
    d._renumber_spans(MY); d._touch('spans'); d._touch('phases'); d._recompute_dur(MY)
    d._note('set_span', MY, 'Minyue: first span (-306 to -222) removed; nominal start 333 BCE in the note (S91 D2 c)', 'enwiki;ctext')
sp = d.spans(MY)
last = sp[-1]['span_no']
d.set_span(MY, int(last), end=-110, source='enwiki;ctext',
           note_en=('After a gap (222–202 BCE: Qin made Minyue the Minzhong commandery), Han restored Wuzhu as King of Minyue (202 BCE) for his help against '
                    'Xiang Yu: the same king and house (§3.3). ' if SW['D2'] != 'c' else
                    'Nominal start: 333 BCE (Wuzhu\'s house ruled in Min until Qin "demoted them to chieftains", Shiji ch. 114). Starts 202 BCE, when Han made Wuzhu King of Minyue for his help against Xiang Yu. ')
           + 'From 135 BCE Yushan, who killed his brother King Ying and was recognised by Han as King of Dongyue, held the kingdom; Han\'s king Chou of '
             'Yue-Yao is a rival. A Han vassal by nominal submission (I1 not breached). Ends 110 BCE, when Han armies conquered Dongyue after Yushan\'s revolt '
             'and the Yue-Yao lord Jugu killed him.',
           note_zh=('经中断（前222—前202年：秦以其地为闽中郡）后，汉以无诸佐汉击项羽有功，复立为闽越王（前202年）：同一君主与王族（§3.3）。' if SW['D2'] != 'c' else
                    '名义起始：前333年（无诸一族王于闽地，秦“皆废为君长”，《史记》卷一百一十四）。前202年汉以无诸佐汉击项羽有功，立为闽越王起。')
           + '前135年余善杀其兄闽越王郢，受汉封为东越王，实据其国；汉所立越繇王丑为对立君主。名义上臣属于汉（未违I1）。前110年余善反汉，汉军平东越，越繇王居股杀余善而止。')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
PH[WCHU] = d.rephase(WCHU, [P(-206, -202, 'Hegemony of Xiang Yu', '西楚霸王时期',
    'The whole polity. From the Eighteen Kingdoms (206 BCE): Xiang Yu ruled from Pengcheng, routed Liu Bang there (205 BCE) and fought Han until Gaixia (202 BCE).',
    '政权全期。自分封十八国（前206年）起：项羽都彭城，于彭城大破刘邦（前205年），与汉相争至垓下（前202年）。')], source=W)
WHAN_PH = [
    P(-206, -180, 'Founding and the Lü regency', '开国与吕后临朝',
      'From Liu Bang\'s enfeoffment as King of Han (206 BCE): victory over Chu (202 BCE), the empire at Chang\'an, and Empress Lü\'s regency until the '
      'Lü clan disturbance (180 BCE).', '自刘邦受封汉王（前206年）起：灭楚（前202年），定都长安，吕后临朝，至诸吕之乱（前180年）。'),
    P(-180, -141, 'Rule of Wen and Jing', '文景之治',
      'From the accession of Emperor Wen (180 BCE): light taxes and laws, the Rebellion of the Seven States (154 BCE) and the reduction of the kingdoms.',
      '自汉文帝即位（前180年）起：轻徭薄赋、约法省刑，七国之乱（前154年）与削藩。'),
    P(-141, -87, 'Reign of Emperor Wu', '汉武帝时期',
      'From the accession of Emperor Wu (141 BCE): wars against the Xiongnu, the conquest of Nanyue and Gojoseon, state monopolies and Confucian orthodoxy.',
      '自汉武帝即位（前141年）起：北击匈奴，灭南越、卫满朝鲜，盐铁官营，独尊儒术。'),
    P(-87, -49, 'Zhao–Xuan restoration', '昭宣中兴',
      'From the accession of Emperor Zhao (87 BCE) under Huo Guang: the salt and iron debate (81 BCE), the Protectorate of the Western Regions (60 BCE) '
      'and the Xiongnu\'s submission (51 BCE).', '自汉昭帝即位（前87年）、霍光辅政起：盐铁会议（前81年），设西域都护（前60年），匈奴归附（前51年）。'),
    P(-49, -1, 'Yuan, Cheng and Ai', '元成哀时期',
      'From the accession of Emperor Yuan (49 BCE): the consort clans and eunuchs gained power, and the Yellow River floods (29 BCE) and land '
      'concentration weighed on the state.', '自汉元帝即位（前49年）起：外戚与宦官渐盛，黄河决溢（前29年）与土地兼并困扰国家。'),
    P(-1, 9, 'Regency of Wang Mang', '王莽辅政',
      'From the accession of Emperor Ping (1 BCE), with Wang Mang as regent: the census of 2 CE, and Wang Mang\'s rule as acting emperor (6–8 CE) '
      'until his enthronement (9 CE).', '自汉平帝即位（前1年）、王莽辅政起：元始二年（公元2年）户口统计，王莽居摄称假皇帝（6—8年），至公元9年即真。')]
PH[WHAN] = d.rephase(WHAN, WHAN_PH + ([P(23, 25, GENG_PHASE['name_en'], GENG_PHASE['name_zh'], GENG_PHASE['note_en'], GENG_PHASE['note_zh'])]
                                     if SW['D1'] == 'a' else []), source=W)
PH[XIN] = d.rephase(XIN, [P(9, 23, 'Reign of Wang Mang', '王莽时期',
    'The whole polity. From Wang Mang\'s enthronement (9 CE): land, slave and currency reforms, the Yellow River\'s change of course (11 CE), '
    'the Chimei and Lülin risings and the defeat at Kunyang (23 CE).',
    '政权全期。自王莽即真（9年）起：王田、私属与币制改革，黄河改道（11年），赤眉、绿林起事，昆阳之败（23年）。')], source=W)
EH0 = 23 if SW['D1'] == 'c' else 25
EHAN_PH = ([P(23, 25, GENG_PHASE['name_en'], GENG_PHASE['name_zh'],
              'From the enthronement of Liu Xuan, the Gengshi Emperor (23 CE), until Liu Xiu, his general, took the throne (25).',
              '自更始帝刘玄即位（23年）起，至其将刘秀即位（25年）。')] if SW['D1'] == 'c' else []) + [
    P(25, 57, 'Reign of Emperor Guangwu', '汉光武帝时期',
      ('From Liu Xiu\'s enthronement (25 CE): ' if SW['D1'] != 'c' else 'From Liu Xiu\'s enthronement (25 CE; a short phase follows the Gengshi years): ')
      + 'the Chimei crushed (27), Chengjia conquered (36), the empire reunited and the Xiongnu split (48).',
      '自刘秀即位（25年）起：平赤眉（27年），灭成家（36年），天下复归一统，匈奴分裂（48年）。'),
    P(57, 88, 'Rule of Ming and Zhang', '明章之治',
      'From the accession of Emperor Ming (57 CE): Buddhism reached the court, the Western Regions were reopened (73) and the White Tiger Hall debates held (79).',
      '自汉明帝即位（57年）起：佛教传入宫廷，重通西域（73年），白虎观会议（79年）。'),
    P(88, 146, 'Consort clans and eunuchs', '外戚与宦官时期',
      'From the accession of Emperor He (88 CE) under Empress Dowager Dou: the Northern Xiongnu destroyed (89–91), Empress Dowager Deng\'s regency, the '
      'Qiang war (107–118) and the eunuchs\' coup (125).', '自汉和帝即位（88年）、窦太后临朝起：破北匈奴（89—91年），邓太后临朝，羌乱（107—118年），宦官拥立顺帝（125年）。'),
    P(146, 184, 'Reigns of Huan and Ling', '桓灵时期',
      'From the accession of Emperor Huan (146 CE): Liang Ji\'s dominance until 159, then the eunuchs, the partisan prohibitions (166, 169) and the sale of offices.',
      '自汉桓帝即位（146年）起：梁冀专权至159年，其后宦官擅权，党锢之祸（166、169年），卖官鬻爵。'),
    P(184, 196, 'From the Yellow Turban Rebellion', '黄巾起义以后',
      'From the Yellow Turban Rebellion (184 CE): Dong Zhuo seized the court (189) and moved it to Chang\'an (190), and the provinces fell to warlords.',
      '自黄巾起义（184年）起：董卓入京专权（189年），迁都长安（190年），州郡为群雄割据。'),
    P(196, 220, 'Emperor Xian at Xu', '汉献帝都许时期',
      'From Cao Cao\'s reception of Emperor Xian at Xu (196 CE): Cao Cao ruled in the emperor\'s name, won Guandu (200), lost at Red Cliffs (208) and '
      'became King of Wei (216), until the abdication to Cao Pi (220).', '自曹操迎汉献帝都许（196年）起：曹操挟天子以令诸侯，官渡之胜（200年），赤壁之败（208年），封魏王（216年），至220年禅位于曹丕。')]
PH[EHAN] = d.rephase(EHAN, EHAN_PH, source=W)
PH[CJ] = d.rephase(CJ, [P(25, 36, 'Reign of Gongsun Shu', '公孙述时期',
    'The whole polity. From Gongsun Shu\'s enthronement at Chengdu (25 CE) to Wu Han\'s capture of the city (36).',
    '政权全期。自公孙述于成都即皇帝位（25年）起，至36年吴汉破成都。')], source=W)
PH[NY] = d.rephase(NY, [
    P(-204, -183, 'Kingdom under Zhao Tuo', '赵佗称王时期',
      'From Zhao Tuo\'s proclamation as King of Nanyue at Panyu (204 BCE): he joined Nanhai, Guilin and Xiang, and submitted nominally to Han (196 BCE).',
      '自赵佗于番禺自立为南越王（前204年）起：兼并南海、桂林、象郡，前196年名义臣服于汉。'),
    P(-183, -137, 'Imperial title of Zhao Tuo', '赵佗称帝时期',
      'From Zhao Tuo\'s proclamation as emperor (183 BCE), after Empress Lü\'s trade ban: he raided Changsha, took Âu Lạc (179 BCE) and kept the title at home after resubmitting.',
      '自吕后禁关市、赵佗自称南越武帝（前183年）起：攻长沙，取瓯雒（前179年），再臣于汉后仍于国内称帝。'),
    P(-137, -111, 'Later kings', '赵佗以后诸王',
      'From the accession of Zhao Mo (137 BCE): Han armies came against Minyue for Nanyue (135 BCE), then Lü Jia\'s coup (112 BCE) and the Han conquest (111 BCE).',
      '自赵眜即位（前137年）起：汉为南越出兵击闽越（前135年），后有吕嘉之乱（前112年）与汉灭南越（前111年）。')], source=W)
MY_PH = ([P(-333 if SW['D2'] == 'a' else -306, -222, 'Yue princes in Min', '越人王闽时期',
            'Long phase: only the Shiji\'s remark is known. From the fall of Yue (' + ('333' if SW['D2'] == 'a' else '306') + ' BCE), when Yue princes '
            'ruled along the coast, until Qin made Min the Minzhong commandery (222 BCE).',
            '长阶段：所知仅《史记》一语。自越亡（前' + ('333' if SW['D2'] == 'a' else '306') + '年）、越诸族子滨海称王起，至前222年秦置闽中郡。')]
         if SW['D2'] != 'c' else []) + [
    P(-202, -135, 'Kingdom of Minyue', '闽越国',
      ('A span after a gap (§1a Ph2c). ' if SW['D2'] != 'c' else '') + 'From Han\'s enfeoffment of Wuzhu (202 BCE), with the capital at Ye: Minyue attacked '
      'Dong\'ou (138 BCE) and Nanyue (135 BCE).', ('中断后之存续区间（§1a Ph2c）。' if SW['D2'] != 'c' else '') + '自汉封无诸（前202年）、都冶起：闽越攻东瓯（前138年）、南越（前135年）。'),
    P(-135, -110, 'Dongyue under Yushan', '余善东越时期',
      'From Yushan\'s killing of King Ying (135 BCE), recognised by Han as King of Dongyue: he called himself emperor and revolted (111 BCE) until Han conquered Dongyue (110 BCE).',
      '自余善杀闽越王郢（前135年）、受汉封为东越王起：自称武帝反汉（前111年），至前110年汉平东越。')]
PH[MY] = d.rephase(MY, MY_PH, source=W)
PH[XN] = d.rephase(XN, [
    P(-220, -209, 'Touman\'s confederation', '头曼单于时期',
      'From the first record of Touman as chanyu (c. 220 BCE): Meng Tian drove the Xiongnu out of the Ordos (215 BCE).',
      '自头曼单于始见记载（约前220年）起：蒙恬逐匈奴出河南地（前215年）。'),
    P(-209, -119, 'Empire of Modu and his heirs', '冒顿及其后继者时期',
      'From Modu\'s seizure of power (209 BCE): the Donghu and Yuezhi defeated, Han besieged at Baideng (200 BCE) and bound by the heqin treaties, until '
      'the Battle of Mobei (119 BCE).', '自冒顿弑父自立（前209年）起：破东胡、月氏，围汉高祖于白登（前200年），以和亲约汉，至漠北之战（前119年）。'),
    P(-119, -57, 'From the Battle of Mobei', '漠北之战以后',
      'From the Battle of Mobei (119 BCE): wars with Han, the loss of the Western Regions (60 BCE), until the civil war of the five chanyus (57 BCE).',
      '自漠北之战（前119年）起：与汉连年交战，失西域（前60年），至五单于争立（前57年）。'),
    P(-57, -36, 'Huhanye and Zhizhi', '呼韩邪与郅支',
      'From the civil war of the five chanyus (57 BCE): Huhanye submitted to Han (51 BCE) and Zhizhi moved west, until the Battle of Zhizhi (36 BCE).',
      '自五单于争立（前57年）起：呼韩邪附汉（前51年），郅支西迁，至郅支之战（前36年）。'),
    P(-36, 48, 'Reunited under Huhanye\'s sons', '呼韩邪诸子时期',
      'From the death of Zhizhi (36 BCE): Huhanye\'s sons succeeded in turn, broke with Wang Mang and recovered strength, until the split of 48 CE.',
      '自郅支被杀（前36年）起：呼韩邪诸子兄终弟及，与王莽决裂而复振，至48年分裂。'),
    P(48, 91, 'Northern Xiongnu', '北匈奴',
      'From the split of the Xiongnu (48 CE), when the southern tribes submitted to Han: the northern court fought Han and the Xianbei until the Battle of the Altai Mountains (91).',
      '自匈奴分裂（48年）、南部附汉起：北庭与汉及鲜卑相争，至金微山之战（91年）。')], source=W)
PH[XB] = d.rephase(XB, [P(156, 189, 'Tanshihuai\'s confederation', '檀石槐联盟',
    'The whole polity. From Tanshihuai\'s first raid on Han (156): the court at Mount Danhan, three sections from Liaodong to the Wusun, the defeat of the '
    'Han expedition (177), and its break-up after Helian\'s death (c. 189).',
    '政权全期。自檀石槐首次寇汉（156年）起：王庭设于弹汗山，自辽东至乌孙分为三部，大破汉军（177年），和连死（约189年）后瓦解。')], source=W)

# ------------------------------------------------------------------ 4. RULERS (enwiki lists; Archontology and Hou Hanshu as checks)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', W), **f)
def add(pid, en, zh, s='', e='', title='title.emperor', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src=W):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
for t in [('title.dajiangjun', 'General-in-Chief', '大将军'), ('title.xiangguo', 'Chancellor of State', '相国'), ('title.chengxiang', 'Imperial Chancellor', '丞相')]:
    if t[0] not in {x['id'] for x in d.t['vocab/titles']}:
        d.add_term('titles', id=t[0], en=t[1], zh=t[2], gender='n', source='enwiki')
AW = 'enwiki;zhwiki;archontology'
# Western Chu
d.rename_ruler('R002804', alt_name_en='Hegemon-King of Western Chu', alt_name_zh='西楚霸王', source=W, reason='A.5 designation')
R('R002804', source='enwiki;zhwiki;ctext')
note('R002804', 'Personal name Ji 籍, courtesy name Yu; King Huai II, whom he styled Emperor Yi, was his nominal overlord until killed (205 BCE) and is a ruler of Chu (P00044)',
     '名籍，字羽；其所尊之义帝（楚怀王心）为名义共主，前205年被杀，列为楚国（P00044）之君')
# Western Han: Archontology (Shiji ch. 8–9, Hanshu ch. 2) checks every reign
for rid in ['R002823', 'R002824', 'R002825', 'R002827', 'R002828', 'R002829', 'R002830', 'R002831', 'R002832', 'R002833', 'R002834',
            'R002835', 'R002836', 'R002837', 'R023917']:
    R(rid, source=AW)
d.rename_ruler('R002831', name_en='Liu Fuling', name_zh='刘弗陵', source=AW, reason='personal name is Fuling 弗陵 (enwiki; Archontology)')
d.rename_ruler('R002832', alt_name_en='Marquis of Haihun', alt_name_zh='海昏侯', source=AW, reason='enwiki lists him as Marquis of Haihun (his later title); he was Prince of Changyi before')
note('R002832', 'Prince of Changyi, deposed after 27 days by Huo Guang; later Marquis of Haihun (63 BCE)', '原为昌邑王，即位二十七日为霍光所废；后封海昏侯（前63年）', src=AW)
d.rename_ruler('R002833', name_en='Liu Bingyi', name_zh='刘病已', source=AW, reason='enwiki and Archontology give Bingyi 病已 as the personal name; renamed Xun 询 as emperor')
note('R002833', 'Renamed Liu Xun 刘询 in 64 BCE; died in the 12th month of Huanglong 1 (January 48 BCE in the Julian calendar)', '前64年改名刘询；黄龙元年十二月卒（儒略历前48年1月）', src=AW)
d.rename_ruler('R002838', alt_name_en='Ruzi Ying', alt_name_zh='孺子婴', source=W, reason='A.5 designation')
R('R002838', source=AW)
note('R002838', 'Designated heir (6 CE), never enthroned: officially the throne was vacant while Wang Mang ruled as acting emperor; deposed as Duke of Ding\'an (9 CE)',
     '6年立为皇太子而未即位：名义上帝位空缺，王莽居摄称假皇帝；9年废为定安公', src=AW)
d.set_ruler('R002826', title_id='title.empress_regent_shezhenghuangtaihou', source=W,
            reason='Empress Dowager Lü ruled as regent (临朝称制); the title is gendered (A.4)')
note('R002826', 'De facto ruler under the child emperors Qianshao and Houshao', '前少帝、后少帝在位时之实际统治者')
add(WHAN, 'Huo Guang', '霍光', -87, -68, title='title.dajiangjun', role='regent', alt_en='', nen='Grand Marshal and General-in-Chief, regent for Emperor Zhao and in power under Emperor Xuan until his death',
    nzh='大司马大将军，辅佐汉昭帝，宣帝时仍执政至卒', src=W)
add(WHAN, 'Wang Mang', '王莽', -1, 9, title='title.regent_shezheng', role='regent',
    nen='Regent for Emperor Ping from 1 BCE; acting emperor (假皇帝, 摄皇帝) from 6 CE (Archontology) until he took the throne (Xin, 9 CE)',
    nzh='前1年起辅佐汉平帝；6年起称假皇帝、摄皇帝（Archontology），至9年即真（新朝）', src=AW)
if SW['D1'] == 'a':
    add(WHAN, 'Liu Xuan', '刘玄', 23, 25, alt_en='Gengshi Emperor', alt_zh='更始帝', src=SRC_GENG,
        nen='Enthroned 11 March 23 on the Yu river; surrendered to the Chimei and was made Prince of Changsha, then killed (25); posthumously King of Huaiyang',
        nzh='23年3月11日即位于淯水之上；25年降赤眉，封长沙王，旋被杀；后追封淮阳王')
elif SW['D1'] == 'b':
    add(GENG, 'Liu Xuan', '刘玄', 23, 25, alt_en='Gengshi Emperor', alt_zh='更始帝', src=SRC_GENG,
        nen='Enthroned 11 March 23 on the Yu river; surrendered to the Chimei (25)', nzh='23年3月11日即位于淯水之上；25年降赤眉')
else:
    add(EHAN, 'Liu Xuan', '刘玄', 23, 25, alt_en='Gengshi Emperor', alt_zh='更始帝', src=SRC_GENG,
        nen='Enthroned 11 March 23 on the Yu river; surrendered to the Chimei (25)', nzh='23年3月11日即位于淯水之上；25年降赤眉')
# Xin
R('R003136', source=W)
note('R003136', 'Enthroned 10 January 9 CE; killed when Chang\'an fell (6 October 23)', '公元9年1月10日即真；23年10月6日长安陷落时被杀')
# Eastern Han
for rid in ['R003140', 'R003141', 'R003142', 'R003143', 'R003144', 'R003145', 'R003147', 'R003148', 'R003149', 'R003151', 'R003153']:
    R(rid, source=W)
R('R003150', end=168, source=W)
note('R003150', 'Died 25 January 168 (enwiki)', '168年1月25日崩（英文维基）')
d.rename_ruler('R003146', alt_name_en='Marquis of Beixiang', alt_name_zh='北乡侯', source=W, reason='A.5 designation (enwiki: Marquess of Beixiang)')
R('R003146', source=W)
note('R003146', 'Enthroned by Empress Dowager Yan (18 May 125); died within the year', '125年5月18日为阎太后所立；同年卒')
d.rename_ruler('R003152', alt_name_en='Emperor Shao of Han', alt_name_zh='汉少帝', source=W, reason='enwiki designation; posthumously Prince Huai of Hongnong')
R('R003152', source=W)
note('R003152', 'Deposed by Dong Zhuo after five months (28 September 189); posthumously Prince Huai of Hongnong', '五月后为董卓所废（189年9月28日）；谥弘农怀王')
add(EHAN, 'Deng Sui', '邓绥', 106, 121, title='title.empress_regent_shezhenghuangtaihou', role='regent',
    nen='Empress Dowager Deng, regent for Emperors Shang and An until her death', nzh='邓太后，临朝辅佐殇帝、安帝至卒')
add(EHAN, 'Liang Ji', '梁冀', 144, 159, title='title.dajiangjun', role='effective_ruler',
    nen='General-in-Chief; enthroned Emperors Zhi and Huan and had Zhi poisoned (146); destroyed by Emperor Huan and the eunuchs (159)',
    nzh='大将军；立质帝、桓帝，毒杀质帝（146年）；159年为桓帝与宦官所诛')
add(EHAN, 'Dong Zhuo', '董卓', 189, 192, title='title.xiangguo', role='effective_ruler',
    nen='Seized the court (189), deposed Liu Bian and moved the capital to Chang\'an (190); killed by Lü Bu (192)',
    nzh='189年入京专权，废刘辩，190年迁都长安；192年为吕布所杀')
add(EHAN, 'Cao Cao', '曹操', 196, 220, title='title.chengxiang', role='effective_ruler',
    nen='Held Emperor Xian at Xu from 196; Imperial Chancellor from 208 and King of Wei from 216; died 220 and his son Cao Pi took the throne',
    nzh='196年起挟献帝于许；208年为丞相，216年封魏王；220年卒，其子曹丕代汉')
# Chengjia
R('R003139', source='enwiki;zztj_ws')
note('R003139', 'King of Shu from 24, emperor from the fourth month of 25 (Zizhi Tongjian ch. 40); died of his wounds when Chengdu fell (December 36)',
     '24年称蜀王，25年四月即皇帝位（《资治通鉴》卷四十）；36年12月成都城破，伤重而死', src='enwiki;zztj_ws')
# Nanyue: enwiki infobox; Zhao Tuo's imperial title as a separate row (A.2)
R('R002805', start=-204, end=-183, source=W)
note('R002805', 'Proclaimed King of Nanyue (204 BCE); recognised by Han (196 BCE)', '前204年自立为南越王；前196年受汉册封')
add(NY, 'Zhao Tuo', '赵佗', -183, -137, alt_en='Emperor Wu of Nanyue', alt_zh='南越武帝',
    nen='Called himself emperor after Empress Lü\'s trade ban (183 BCE); renounced the title to Han in 179 BCE but kept it at home (Shiji ch. 113)',
    nzh='吕后禁关市后自称皇帝（前183年）；前179年对汉去帝号，而于国内仍称之（《史记》卷一百一十三）')
R('R002806', source=W)
note('R002806', 'The Shiji calls him Zhao Hu 赵胡; his tomb seal reads 赵眜. Seals of "Emperor Wen" (文帝行玺) show the imperial title used at home',
     '《史记》作赵胡；墓中私印作赵眜。“文帝行玺”显示其于国内称帝')
for rid in ('R002807', 'R002808'):
    R(rid, source=W)
R('R002809', source=W)
d.rename_ruler('R002809', alt_name_en='', alt_name_zh='', source=W, reason='Marquis of Gaochang was his title before the throne, not a designation as king')
note('R002809', 'Elder half-brother of Zhao Xing, installed by Lü Jia (112 BCE); fled by sea and was captured (111 BCE); formerly Marquis of Gaochang',
     '赵兴之异母兄，前112年为吕嘉所立；前111年浮海出逃被俘；先封术阳侯（一说高昌侯）')
add(NY, 'Lü Jia', '吕嘉', -112, -111, title='title.chengxiang', role='effective_ruler',
    nen='Chancellor under three kings; killed Zhao Xing and Queen Jiu (112 BCE) and ruled through Zhao Jiande until the Han conquest',
    nzh='历相三王；前112年杀赵兴及樛太后，挟赵建德执政至汉灭南越')
# Minyue (no rows before): enwiki infobox and articles
WZ1 = []
if SW['D2'] != 'c':
    WZ1.append(add(MY, 'Wuzhu', '无诸', '', -222, title='title.king_wang', sp='unknown', cert='probable', alt_en='King of Minyue', alt_zh='闽越王',
                   nen='King of Min before Qin; demoted to chieftain when Qin made Min a commandery (Shiji ch. 114)', nzh='秦以前为闽地之王；秦置闽中郡，废为君长（《史记》卷一百一十四）', src='enwiki;ctext'))
add(MY, 'Wuzhu', '无诸', -202, '', title='title.king_wang', ep='unknown', alt_en='King of Minyue', alt_zh='闽越王',
    nen='Made King of Minyue by Han (202 BCE); a descendant of Goujian of Yue, surname Zou 驺', nzh='前202年受汉封为闽越王；越王勾践之后，姓驺', src='enwiki;ctext')
add(MY, 'Ying', '郢', '', -135, title='title.king_wang', sp='unknown', alt_en='King of Minyue', alt_zh='闽越王',
    nen='Attacked Dong\'ou (138) and Nanyue (135 BCE); killed by his brother Yushan as Han armies approached', nzh='攻东瓯（前138年）、南越（前135年）；汉军将至，为其弟余善所杀')
add(MY, 'Yushan', '余善', -135, -111, title='title.king_wang', alt_en='King of Dongyue', alt_zh='东越王',
    nen='Killed King Ying and was recognised by Han as King of Dongyue (135 BCE)', nzh='杀闽越王郢，受汉封为东越王（前135年）')
add(MY, 'Yushan', '余善', -111, -110, alt_en='Emperor Wu of Dongyue', alt_zh='东越武帝',
    nen='Called himself emperor and attacked Han (autumn 111 BCE); killed by Jugu (110 BCE)', nzh='前111年秋自称武帝攻汉；前110年为居股所杀')
add(MY, 'Chou', '丑', -135, '', title='title.king_wang', role='rival_claimant', ep='unknown', alt_en='King of Yue-Yao', alt_zh='越繇王',
    nen='Grandson of Wuzhu, made king by Han after Ying\'s death; the people followed Yushan', nzh='无诸之孙，郢死后受汉封；国人多附余善')
add(MY, 'Jugu', '居股', -110, -110, title='title.king_wang', role='rival_claimant', sp='floruit', ep='floruit', alt_en='King of Yue-Yao', alt_zh='越繇王',
    nen='Lord of Yue-Yao who killed Yushan and surrendered to Han (110 BCE)', nzh='越繇王，杀余善降汉（前110年）')
# Xiongnu: enwiki "Chanyu" list and the rulers' articles
for rid in ['R002783', 'R002784', 'R002786', 'R002787', 'R002788', 'R002790', 'R002791', 'R002792', 'R002793', 'R002794', 'R002795', 'R002796',
            'R002797', 'R002798', 'R002799', 'R002800', 'R002801', 'R002802', 'R002803', 'R023499', 'R023500', 'R023501']:
    R(rid, source=W)
R('R002783', start_precision='circa', source=W)
d.rename_ruler('R002785', alt_name_en='Jiyu', alt_name_zh='稽粥', source=W, reason='personal name Jiyu (enwiki)')
R('R002785', source=W)
d.rename_ruler('R002789', name_en='Er Chanyu', alt_name_en='Wushilu', alt_name_zh='乌师庐', source=W, reason='enwiki: Er Chanyu, personal name Wushilu')
R('R002789', source=W)
note('R002790', 'Also read Goulihu 句犁湖; reigned c. 102–101 BCE', '又作句犁湖；约前102—前101年在位')
note('R002796', 'Submitted to Han and visited Chang\'an (51 BCE); rival chanyus contested the throne 57–54 BCE', '前51年附汉，入朝长安；前57—前54年诸单于争立')
add(XN, 'Zhizhi', '郅支', -56, -36, title='title.chanyu', role='rival_claimant', alt_en='', nen='Huhanye\'s elder brother; ruled the northern tribes, moved west to Kangju and was killed by Chen Tang and Gan Yanshou (36 BCE)',
    nzh='呼韩邪之兄；据漠北，西迁康居，前36年为陈汤、甘延寿所杀')
# Xianbei: rows sourced in Stage 2; checked again
for rid in ('R023684', 'R023685'):
    R(rid, source=W)
note('R023685', 'Killed in a raid on Beidi; enwiki dates his death c. 189 (Tanshihuai) or 186 (Xianbei state)', '寇北地时被射杀；英文维基作约189年（檀石槐条）或186年（鲜卑国条）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, ideology, groups
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
term('place.nanzheng', 'Nanzheng', '南郑', 'Hanzhong', '汉中', '~Hanzhong')
term('place.wancheng', 'Wan', '宛', 'Nanyang', '南阳', '~Nanyang, Henan')
term('place.xu', 'Xu', '许', 'Xuchang', '许昌', 'zh:许昌故城 || ~Xuchang')
term('place.danhan', 'Mount Danhan', '弹汗山', 'Shangyi County', '尚义县', 'zh:弹汗山 || ~Shangyi County', 'Location disputed (Shangyi, Hebei, or further north)', '地望有争议（河北尚义或更北）')
for pid_, req in [('place.changan', 'zh:汉长安城 || ~Xi\'an'), ('place.changan_xian', 'zh:汉长安城 || ~Xi\'an'), ('place.luoyang', 'zh:汉魏洛阳故城 || ~Luoyang'),
                  ('place.chengdu', '~Chengdu'), ('place.panyu', 'zh:南越国宫署遗址 || ~Guangzhou'), ('place.ye', 'zh:冶城 (福州) || ~Fuzhou'),
                  ('place.chanyuting', '~Ulaanbaatar')]:
    d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, sp='', ep='', cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert,
                    is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert=''):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=W)
def redate(pid, attr, val, role, s, e, src='enwiki', **kw):
    r = d._attr_row(pid, attr, val, role, '')
    ch = [f'{k} {r[k] or "∅"} -> {v}' for k, v in [('start', str(s)), ('end', str(e)), ('source', src)] + [(k, str(v)) for k, v in kw.items()] if r[k] != v]
    r.update({'start': str(s), 'end': str(e), 'source': src, **{k: str(v) for k, v in kw.items()}})
    d._touch('polity_attributes')
    d._note('set_attribute', pid, f'{d.label(pid)}: {attr} {val} {role}: ' + '; '.join(ch) + ' (dated in the batch)', src)
for pid in ALL:
    drop_symbolic(pid)
cap(WCHU, 'place.pengcheng', -206, -202, primary='true')
gov(WCHU, 'gov.mon.absolute', -206, -202, 'true', 'The Hegemon-King ruled his nine commanderies through his own generals and officials', '霸王以亲信将吏治其九郡')
d.set_attribute(WCHU, 'ethnic_group', 'eth.han', 'ruling', '', value_id='eth.huaxia', source='enwiki', reason='before the Han dynasty the Huaxia label is used (as for the 209–206 BCE kingdoms, S90)')
cap(WHAN, 'place.nanzheng', -206, -205, nen='Seat of Liu Bang as King of Han', nzh='刘邦为汉王时所都')
cap(WHAN, 'place.yueyang', -205, -200, nen='Liu Bang\'s base in Guanzhong during the war with Chu', nzh='楚汉相争时刘邦在关中之据点')
cap(WHAN, 'place.changan', -200, 9, primary='true')
gov(WHAN, 'gov.mon.absolute', -206, 9, 'true', 'Emperors ruling through the commandery-county administration; vassal kingdoms reduced after 154 BCE',
    '皇帝以郡县官僚治国；前154年后削弱诸侯王国')
redate(WHAN, 'ideology', 'ideo.confucianism', 'official', -136, 9, src='enwiki;zhwiki',
       note_en='From the appointment of the Erudites of the Five Classics (136 BCE); Huang–Lao thought prevailed at court before', note_zh='自置五经博士（前136年）起；此前朝廷崇尚黄老')
d.add_attribute(WHAN, 'religion', 'rel.chinese_folk_religion', 'official', start=-206, end=9, is_primary='true', source='enwiki', note_en='The state cults of Heaven, the Five Emperors and the ancestors', note_zh='郊祀天地、五帝与宗庙之国家祭祀')
redate(WHAN, 'ethnic_group', 'eth.han', 'ruling', -206, 9)
redate(WHAN, 'language', 'lang.old_chinese', 'official', -206, 9)
cap(XIN, 'place.changan_xian', 9, 23, primary='true', nen='Chang\'an renamed Chang\'an 常安 under Xin', nzh='新朝改长安为常安')
gov(XIN, 'gov.mon.absolute', 9, 23, 'true', 'Wang Mang ruled as emperor through a bureaucracy remodelled on the Rites of Zhou', '王莽依《周礼》改制，以官僚治国')
d.add_attribute(XIN, 'religion', 'rel.chinese_folk_religion', 'official', start=9, end=23, is_primary='true', source='enwiki')
EH_CAPS = [('place.luoyang', 25, 190, 'true', '', ''), ('place.changan', 190, 195, 'false', 'Dong Zhuo moved the court to Chang\'an', '董卓挟帝西迁长安'),
           ('place.luoyang', 196, 196, 'false', 'Emperor Xian returned to the ruined Luoyang', '献帝东归残破之洛阳'), ('place.xu', 196, 220, 'false', 'Cao Cao\'s seat, where he received Emperor Xian', '曹操迎献帝所都')]
for pl, s, e, prim, nen, nzh in EH_CAPS:
    cap(EHAN, pl, s, e, primary=prim, nen=nen, nzh=nzh)
gov(EHAN, 'gov.mon.absolute', EH0, 196, 'true', 'Emperors ruling through the Imperial Secretariat and the commandery-county administration; consort clans and eunuchs dominated from 88',
    '皇帝以尚书台及郡县治国；88年后外戚与宦官擅权')
gov(EHAN, 'gov.mon.dual', 196, 220, nen='Cao Cao ruled in the name of Emperor Xian (dual rule: effective ruler beside a nominal sovereign)', nzh='曹操以献帝之名执政（二元统治：实际统治者与名义君主并存）')
d.add_attribute(EHAN, 'religion', 'rel.chinese_folk_religion', 'official', start=EH0, end=220, is_primary='true', source='enwiki')
redate(EHAN, 'ideology', 'ideo.confucianism', 'official', EH0, 220)
redate(EHAN, 'ethnic_group', 'eth.han', 'ruling', EH0, 220)
redate(EHAN, 'language', 'lang.old_chinese', 'official', EH0, 220)
if SW['D1'] == 'a':
    cap(WHAN, 'place.wancheng', 23, 23, src=SRC_GENG); cap(WHAN, 'place.luoyang', 23, 24, src=SRC_GENG); cap(WHAN, 'place.changan', 24, 25, src=SRC_GENG)
    gov(WHAN, 'gov.mon.absolute', 23, 25)
    for att, val, role in [('ideology', 'ideo.confucianism', 'official'), ('religion', 'rel.chinese_folk_religion', 'official'), ('ethnic_group', 'eth.han', 'ruling'), ('language', 'lang.old_chinese', 'official')]:
        d.add_attribute(WHAN, att, val, role, start=23, end=25, source='enwiki')
elif SW['D1'] == 'b':
    cap(GENG, 'place.wancheng', 23, 23, primary='true', src=SRC_GENG); cap(GENG, 'place.luoyang', 23, 24, src=SRC_GENG); cap(GENG, 'place.changan', 24, 25, src=SRC_GENG)
    gov(GENG, 'gov.mon.absolute', 23, 25, 'true')
    for att, val, role in [('ideology', 'ideo.confucianism', 'official'), ('religion', 'rel.chinese_folk_religion', 'official'), ('ethnic_group', 'eth.han', 'ruling'), ('language', 'lang.old_chinese', 'official')]:
        d.add_attribute(GENG, att, val, role, start=23, end=25, is_primary='true', source='enwiki')
else:
    cap(EHAN, 'place.wancheng', 23, 23, src=SRC_GENG); cap(EHAN, 'place.luoyang', 23, 24, src=SRC_GENG); cap(EHAN, 'place.changan', 24, 25, src=SRC_GENG)
cap(CJ, 'place.chengdu', 25, 36, primary='true', src='enwiki;zztj_ws')
gov(CJ, 'gov.mon.absolute', 25, 36, 'true', 'Gongsun Shu ruled as emperor with Han-style ministries', '公孙述称帝，仿汉设官')
d.add_attribute(CJ, 'religion', 'rel.chinese_folk_religion', 'official', start=25, end=36, is_primary='true', source='enwiki')
cap(NY, 'place.panyu', -204, -111, primary='true')
gov(NY, 'gov.mon.absolute', -204, -111, 'true', 'Kings (emperors at home) ruling through the Qin commandery system, with Yue chiefs in office', '王（国内称帝）沿用秦郡县制，并任用越人首领')
d.add_attribute(NY, 'ethnic_group', 'eth.baiyue', 'majority', start=-204, end=-111, certainty='probable', source='enwiki',
                note_en='Most subjects were Yue; Zhao Tuo ruled "harmonising with the Yue" (Shiji ch. 113); no share is recorded', note_zh='臣民多为越人；赵佗“和集百越”（《史记》卷一百一十三）；无比例记载')
cap(MY, 'place.ye', -202, -110, primary='true', cert='probable', nen='Dongye (冶, Fuzhou); the walled Han-era palace city at Chengcun (Wuyishan) is also attributed to Minyue',
    nzh='东冶（冶，今福州）；武夷山城村汉城亦归于闽越')
for s_, e_, prim in ([(-333 if SW['D2'] == 'a' else -306, -222, 'true')] if SW['D2'] != 'c' else []) + [(-202, -110, 'true' if SW['D2'] == 'c' else 'false')]:
    gov(MY, 'gov.mon.feudal', s_, e_, prim, 'Kings of the Zou house ruling with Yue lords and marquises' if prim == 'true' else '', '驺氏之王与越人诸侯君长共治' if prim == 'true' else '')
d.set_attribute(MY, 'ethnic_group', 'eth.han', 'ruling', '', value_id='eth.baiyue', source='enwiki', reason='the Zou house were Yue, descendants of Goujian (Shiji ch. 114)')
cap(XN, 'place.chanyuting', -209, 91, primary='true', cert='disputed', nen='The chanyu\'s court moved with the seasons; its main seat lay in the Orkhon and Tuul valleys (the point is approximate)',
    nzh='单于庭随季节迁徙；主要在鄂尔浑河、土拉河流域（坐标为约略）')
gov(XN, 'gov.confed.tribal', -220, 91, 'true', 'The chanyu of the Luanti clan over the Kings of the Left and Right and twenty-four chiefs, with a decimal army organisation',
    '挛鞮氏单于统左右贤王及二十四长，军队以十进制编组')
cap(XB, 'place.danhan', 156, 181, sp='circa', primary='true', cert='probable', nen='Tanshihuai\'s court (Hou Hanshu ch. 90)', nzh='檀石槐王庭（《后汉书》卷九十）')
gov(XB, 'gov.confed.tribal', 156, 189, 'true', 'A supreme chief over three sections, each under appointed chiefs', '最高首领统三部，各部由其任命之大人统领', cert='')
for pid in ALL:          # routine status rows checked against the enwiki infoboxes (§10 S2)
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and not r['source']:
            r['source'] = 'enwiki'; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> enwiki (checked)", 'enwiki')
# present-day codes: Nanyue covered northern Vietnam after 179 BCE (Jiaozhi, Jiuzhen: A4 test, ≥ 10% of the polity) -> CHN;VNM
d.set_polity(NY, present_day_codes='CHN;VNM', source='enwiki;cliopatria')
d.set_polity(XN, present_day_codes='MNG;CHN;RUS', source='enwiki;cliopatria')
d.set_polity(XB, present_day_codes='CHN;MNG', source='enwiki')
d.set_polity(WHAN, present_day_codes='CHN;VNM;PRK;KOR', source='enwiki;cliopatria')
d.set_polity(EHAN, present_day_codes='CHN;VNM;PRK', source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations
VN = ('Nominal submission to the Han emperor; own kings, army and administration (I1 not breached)', '名义上臣服汉帝；自有君主、军队与行政（未违I1）')
d.add_relation(NY, WHAN, 'vassal_of', start=-196, end=-183, source=W, note_en=VN[0] + '; Lu Jia\'s mission (196 BCE)', note_zh=VN[1] + '；陆贾出使（前196年）')
d.add_relation(NY, WHAN, 'vassal_of', start=-179, end=-111, source=W, note_en=VN[0] + '; Zhao Tuo resubmitted after Lu Jia\'s second mission (179 BCE)', note_zh=VN[1] + '；陆贾再使后赵佗复称臣（前179年）')
d.add_relation(MY, WHAN, 'vassal_of', start=-202, end=-110, source=W, note_en=VN[0], note_zh=VN[1])
d.add_relation(XN, WHAN, 'vassal_of', start=-51, end=9, source=W, note_en='Huhanye\'s submission (51 BCE): tribute and hostages, but the Xiongnu kept their own chanyus, army and lands (I5 V1–V3 pass)',
               note_zh='呼韩邪附汉（前51年）：入贡纳质，而匈奴自有单于、军队与土地（符合I5 V1—V3）')
d.add_relation(EHAN, WHAN, 'restoration_of', source=W, note_en='Liu Xiu, of the Liu house, re-founded Han at Luoyang (R3: a new polity)', note_zh='刘氏宗室刘秀于洛阳重建汉朝（R3：新政权）')
if SW['D3'] == 'a':
    d.add_exclusion(name_en='Southern Xiongnu', name_zh='南匈奴', start=48, end=216, region_id='reg.east_asia', outcome='i2_t1', related_polity_id=XN,
                    reason_en='The southern tribes that submitted to Han in 48 CE: from 50 a Han envoy with troops (使匈奴中郎将) resided at the chanyu\'s court at '
                              'Meiji, the Southern Xiongnu fought on Han\'s orders, and the Han court installed or replaced chanyus (I2 T1; Seshat: "a vassal state of the '
                              'Han"); Cao Cao abolished the chanyu\'s office in 216; territory counts to Eastern Han (§7b) (S91)',
                    reason_zh='48年附汉之南部诸部：自50年起汉使匈奴中郎将率兵驻于美稷单于庭，南匈奴奉汉命出征，汉廷废立单于（I2 T1；Seshat：“汉之附庸”）；'
                              '216年曹操废单于之号；其地计入东汉（§7b）（S91）', source='enwiki;seshat')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;seshat')
x = PH[WCHU]
M(x[0], 354.3, -203, 'gis', 'cliopatria', 'probable', round(354.3 * DENS / 1000, 2), -203, 'derived', 'seshat;cliopatria', 'disputed',
  f'Cliopatria (gis): its "Western Chu" snapshot of 203 BCE (201.5 thousand km² in 208–207, 217.1 in 206–204). Population derived: 354.3 thousand km² × {DENS}/km² (S87 D8).',
  f'Cliopatria（gis）：其前203年“西楚”快照（前208—前207年为20.15万、前206—前204年为21.71万平方公里）。人口为推算：35.43万平方公里×每平方公里{DENS}人（S87 D8）。')
WH_M = [  # (area, year, method, source, cert, pop, pyear, pmethod, psource, pcert, note_en, note_zh)
    (2240, -200, 'derived', 'cliopatria;seshat', 'probable', 42, -200, 'published', 'enwiki;seshat', 'disputed',
     'Area: median of Cliopatria (2.04 M km², 202–198 BCE) and Seshat (2.43 M km², 200 BCE). Population: the modern estimate of 42 M for 200 BCE in enwiki\'s '
     '"Population history of China" (Seshat codes 45–60 M for the dynasty); Ge Jianxiong\'s much lower 15–18 M (reported, not read) and the Shiji\'s remark that the great cities kept only 20–30% of their households make it disputed.',
     '面积：Cliopatria（前202—前198年，204万平方公里）与Seshat（前200年，243万平方公里）之中位数。人口：英文维基“中国人口史”所列前200年现代估计4200万；'
     '（Seshat记全朝4500—6000万）；葛剑雄估计仅1500—1800万（转述，未读原书），《史记》称大城户口仅存十之二三，故有争议。'),
    (2240, -150, 'derived', 'cliopatria;seshat', 'probable', 45, -150, 'published', 'seshat', 'disputed',
     'Area: median of Cliopatria (2.04 M km², 197–127 BCE) and Seshat (2.43 M km², 200 BCE). Population: the lower bound of Seshat\'s 45–60 M for 202 BCE–9 CE.',
     '面积：Cliopatria（前197—前127年，204万平方公里）与Seshat（前200年，243万平方公里）之中位数。人口：取Seshat前202—公元9年4500—6000万之下限。'),
    (4197, -91, 'derived', 'cliopatria;seshat', 'probable', 45, -100, 'published', 'seshat', 'disputed',
     'Area: median of Cliopatria (3.83 M km², 91–78 BCE) and Seshat (4.57 M km², 100 BCE). Population: the lower bound of Seshat\'s 45–60 M; the Hanshu says Emperor Wu\'s wars halved the registered households.',
     '面积：Cliopatria（前91—前78年，383万平方公里）与Seshat（前100年，457万平方公里）之中位数。人口：取Seshat 4500—6000万之下限；《汉书》称武帝时户口减半。'),
    (4258, -60, 'derived', 'cliopatria;seshat', 'probable', 50, -60, 'published', 'seshat', 'disputed',
     'Area: median of Cliopatria (3.95 M km², 77–51 BCE) and Seshat (4.57 M km², 100 BCE). Population: within Seshat\'s 45–60 M, rising towards the census of 2 CE.',
     '面积：Cliopatria（前77—前51年，395万平方公里）与Seshat（前100年，457万平方公里）之中位数。人口：Seshat 4500—6000万区间内，向公元2年户口数增长。'),
    (4917, -49, 'derived', 'cliopatria;seshat;taagepera1997', 'probable', 57.67, -1, 'estimate', 'enwiki;seshat', 'probable',
     'Area: median of Cliopatria (4.48 M km², 50 BCE), Seshat (4.92 M km², 1 CE) and Taagepera (6.0 M km², 50 BCE, via the rubric). Population estimate: the census of 2 CE (57.67 M), taken three years after the phase ended.',
     '面积：Cliopatria（前50年，448万平方公里）、Seshat（公元1年，492万平方公里）与Taagepera（前50年，600万平方公里，据评分细则）之中位数。人口：元始二年（公元2年）户口统计5767万，晚于本阶段三年。'),
    (4692, 1, 'derived', 'cliopatria;seshat', 'probable', 57.67, 2, 'census', 'enwiki;seshat', 'probable',
     'Area: median of Cliopatria (4.47 M km², 36 BCE–5 CE) and Seshat (4.92 M km², 1 CE). Population: the census of 2 CE, 57.67 M in 12.37 M households (Seshat: 57.6 M).',
     '面积：Cliopatria（前36—公元5年，447万平方公里）与Seshat（公元1年，492万平方公里）之中位数。人口：元始二年户口统计，1237万户、5767万口（Seshat：5760万）。')]
for sid, row in zip(PH[WHAN], WH_M):
    M(sid, *row)
GENG_M = (2466, 24, 'estimate', 'cliopatria', 'disputed', 21, 24, 'estimate', 'seshat', 'disputed',
          'Estimate: Cliopatria\'s 23–29 CE snapshot (labelled Xin, 2.47 M km²), the core that recognised the Gengshi court. Population estimate: the first Eastern Han census (57 CE, 21.0 M; Seshat), after the same wars.',
          '估计：Cliopatria公元23—29年快照（标为新朝，247万平方公里），即承认更始朝廷之核心地区。人口估计：东汉首次户口统计（57年，2100万；Seshat），同一战乱之后。')
if SW['D1'] == 'a':
    M(PH[WHAN][6], *GENG_M)
elif SW['D1'] == 'b':
    M(d.phases(GENG)[0]['phase_id'], *GENG_M)
M(PH[XIN][0], 4692, 9, 'derived', 'cliopatria;seshat', 'probable', 57.67, 9, 'estimate', 'enwiki;seshat', 'probable',
  'Area: median of Cliopatria (4.47 M km², 6–13 CE) and Seshat\'s Western Han (4.92 M km², 1 CE). Population estimate: the census of 2 CE (57.67 M), taken seven years before the phase.',
  '面积：Cliopatria（公元6—13年，447万平方公里）与Seshat西汉（公元1年，492万平方公里）之中位数。人口：元始二年户口统计5767万，早于本阶段七年。')
EH_M = [
    (3706, 51, 'gis', 'cliopatria', 'probable', 21.01, 57, 'census', 'seshat', 'probable',
     'Cliopatria (gis): 51–59 CE snapshot. Population: the census of 57 CE, 21,007,820 (Seshat, after Bielenstein).',
     'Cliopatria（gis）：51—59年快照。人口：57年户口统计21,007,820（Seshat，据毕汉思）。'),
    (3706, 75, 'gis', 'cliopatria', 'probable', 43.36, 88, 'census', 'seshat', 'probable',
     'Cliopatria (gis): 68–90 CE snapshots. Population: the census of 88 CE, 43,356,367 (Seshat, after Bielenstein).',
     'Cliopatria（gis）：68—90年快照。人口：88年户口统计43,356,367（Seshat，据毕汉思）。'),
    (5541, 100, 'derived', 'cliopatria;seshat', 'probable', 53.26, 105, 'census', 'seshat', 'probable',
     'Area: median of Cliopatria (4.58 M km², 91–105 CE) and Seshat (6.5 M km², 100 CE). Population: the census of 105 CE, 53,256,219 (Seshat).',
     '面积：Cliopatria（91—105年，458万平方公里）与Seshat（100年，650万平方公里）之中位数。人口：105年户口统计53,256,219（Seshat）。'),
    (3871, 157, 'derived', 'cliopatria;seshat', 'probable', 56.49, 157, 'census', 'seshat', 'probable',
     'Area: median of Cliopatria (3.82 M km², 117–183 CE) and Seshat (3.92 M km², 160 CE). Population: the census of 157 CE, 56,486,856 (Seshat).',
     '面积：Cliopatria（117—183年，382万平方公里）与Seshat（160年，392万平方公里）之中位数。人口：157年户口统计56,486,856（Seshat）。'),
    (3516, 184, 'derived', 'cliopatria;seshat', 'probable', 56.49, 184, 'estimate', 'seshat', 'disputed',
     'Area: median of Cliopatria (3.82 M km², 184–196 CE) and Seshat (3.21 M km², 180 CE). Population estimate: the last census (157 CE), before the losses of the civil wars.',
     '面积：Cliopatria（184—196年，382万平方公里）与Seshat（180年，321万平方公里）之中位数。人口估计：最后一次户口统计（157年），未计内战之损失。'),
    (2990, 200, 'derived', 'cliopatria;seshat', 'disputed', 20, 200, 'estimate', 'enwiki', 'disputed',
     'Area: median of Cliopatria (3.48 M km², 197–206 CE) and Seshat (2.5 M km², 200 CE), the provinces that still recognised the court. Population estimate: far below '
     'the 157 census after the famines and wars (Cao Cao\'s poem: "not one in a hundred survives"); the first Three Kingdoms counts are under 8 M registered; 20 M is a middle value.',
     '面积：Cliopatria（197—206年，348万平方公里）与Seshat（200年，250万平方公里）之中位数，即仍奉朝廷之州郡。人口估计：饥荒与战乱后远低于157年之数（曹操诗：“生民百遗一”）；'
     '三国初期在籍不足800万；取中间值2000万。')]
eh_ids = PH[EHAN][1:] if SW['D1'] == 'c' else PH[EHAN]
for sid, row in zip(eh_ids, EH_M):
    M(sid, *row)
if SW['D1'] == 'c':
    M(PH[EHAN][0], *GENG_M)
M(PH[CJ][0], 500, 30, 'estimate', 'enwiki', 'disputed', 8.0, 30, 'derived', 'seshat;cliopatria', 'disputed',
  f'Estimate: the Sichuan basin with Hanzhong and the south-west commanderies (Yi province; modern Sichuan and Chongqing together are about 570 thousand km²); Cliopatria does not map Chengjia. '
  f'Population derived: 500 thousand km² × {DENS}/km² (S87 D8); the uniform density probably overstates the hill commanderies.',
  f'估计：四川盆地连同汉中及西南诸郡（益州；今四川与重庆合计约57万平方公里）；Cliopatria未绘成家。人口为推算：50万平方公里×每平方公里{DENS}人（S87 D8）；统一密度或高估山区诸郡。')
NYP = ('Population estimate: 1,302,805 for 111 BCE (enwiki\'s infobox, from the Han census of the former Nanyue commanderies), used for every phase.', '人口估计：前111年1,302,805（英文维基信息框，据汉代南越故地诸郡户口），用于各阶段。')
for sid, (a, y, n_en, n_zh) in zip(PH[NY], [(352.0, -204, 'Cliopatria (gis): 206–171 BCE snapshots. ', 'Cliopatria（gis）：前206—前171年快照。'),
                                            (620.2, -170, 'Cliopatria (gis): 170–127 BCE snapshot, with Âu Lạc (Jiaozhi, Jiuzhen). ', 'Cliopatria（gis）：前170—前127年快照，含瓯雒（交趾、九真）。'),
                                            (620.2, -137, 'Cliopatria (gis): 170–127 BCE snapshot. ', 'Cliopatria（gis）：前170—前127年快照。')]):
    M(sid, a, y, 'gis', 'cliopatria', 'probable', 1.303, y, 'estimate', 'enwiki', 'disputed', n_en + NYP[0], n_zh + NYP[1])
MYP = ('Population estimate: 400,000 for 110 BCE (enwiki\'s infobox), used for every phase.', '人口估计：前110年40万（英文维基信息框），用于各阶段。')
my_rows = ([(121, -300, 'Estimate: Min, the later Minzhong commandery, about modern Fujian (121 thousand km²); Cliopatria\'s polygon (377 thousand km², 333–219 BCE) takes in all the Yue lands. ',
             '估计：闽地即后之闽中郡，约当今福建（12.1万平方公里）；Cliopatria之多边形（前333—前219年，37.7万平方公里）涵盖全部越地。')] if SW['D2'] != 'c' else []) + [
    (121, -150, 'Estimate: about modern Fujian (121 thousand km²); Cliopatria 268 thousand km² (202–171 BCE) includes Dong\'ou\'s lands. ', '估计：约当今福建（12.1万平方公里）；Cliopatria前202—前171年26.8万平方公里含东瓯之地。'),
    (160, -120, 'Estimate: Fujian with the old Dong\'ou lands of southern Zhejiang, which Minyue took after 138 BCE (about 160 thousand km²); Cliopatria 269 thousand km² (126–111 BCE). ',
     '估计：福建连同前138年后为闽越所取之浙南东瓯故地（约16万平方公里）；Cliopatria前126—前111年26.9万平方公里。')]
for sid, (a, y, n_en, n_zh) in zip(PH[MY], my_rows):
    M(sid, a, y, 'estimate', 'cliopatria', 'disputed', 0.4, y, 'estimate', 'enwiki', 'disputed', n_en + MYP[0], n_zh + MYP[1])
XS = 'Seshat (4.0–4.2 M km², midpoint 4.1; population 1.5 M, 209–60 BCE)'
XS_ZH = 'Seshat（前209—前60年，400—420万平方公里，取中值410万；人口150万）'
XL = 'Seshat\'s Late Xiongnu (3–4 M km², midpoint 3.5; 1–1.5 M people, 60 BCE–100 CE)'
XL_ZH = 'Seshat晚期匈奴（前60—公元100年，300—400万平方公里，取中值350万；100—150万人）'
XN_M = [
    (1050, -215, 'estimate', 'seshat', 'disputed', 1.0, -215, 'estimate', 'seshat', 'disputed',
     'Estimate: Seshat\'s Early Xiongnu (0.7–1.4 M km², 400–300 BCE), before Modu\'s conquests; Cliopatria\'s first snapshot (208 BCE, 3.69 M) is already Modu\'s. Population: below Seshat\'s 1.5 M for the empire.',
     '估计：Seshat早期匈奴（前400—前300年，70—140万平方公里），冒顿征服以前；Cliopatria最早快照（前208年，369万）已属冒顿。人口：低于Seshat帝国期150万。'),
    (4860, -144, 'derived', 'cliopatria;seshat', 'probable', 1.5, -150, 'published', 'seshat', 'probable',
     'Area: median of Cliopatria (5.62 M km², 144–127 BCE) and ' + XS + '. Population: Seshat 1.5 M.', '面积：Cliopatria（前144—前127年，562万平方公里）与' + XS_ZH + '之中位数。人口：Seshat 150万。'),
    (3712, -110, 'derived', 'cliopatria;seshat', 'probable', 1.5, -110, 'published', 'seshat', 'probable',
     'Area: median of Cliopatria (3.32 M km², 110–92 BCE, the first snapshot after the losses of 121–119) and ' + XS + '. Population: Seshat 1.5 M.',
     '面积：Cliopatria（前110—前92年，332万平方公里，前121—前119年失地后首个快照）与' + XS_ZH + '之中位数。人口：Seshat 150万。'),
    (2952, -55, 'derived', 'cliopatria;seshat', 'probable', 1.25, -55, 'published', 'seshat', 'probable',
     'Area: median of Cliopatria (2.40 M km², 66–41 BCE) and ' + XL + '. Population: Seshat\'s midpoint 1.25 M.', '面积：Cliopatria（前66—前41年，240万平方公里）与' + XL_ZH + '之中位数。人口：取Seshat中值125万。'),
    (2952, 1, 'derived', 'cliopatria;seshat', 'probable', 1.25, 1, 'published', 'seshat', 'probable',
     'Area: median of Cliopatria (2.40 M km², 40 BCE–50 CE) and ' + XL + '. Population: Seshat\'s midpoint 1.25 M.', '面积：Cliopatria（前40—公元50年，240万平方公里）与' + XL_ZH + '之中位数。人口：取Seshat中值125万。'),
    (2214, 55, 'gis', 'cliopatria', 'probable', 1.0, 55, 'published', 'seshat', 'disputed',
     'Cliopatria (gis): 51–59 CE snapshot, the first after the split (its 68–77 CE snapshot of 3.0 M is an outlier). Population: the lower end of Seshat\'s 1–1.5 M, without the southern tribes.',
     'Cliopatria（gis）：51—59年快照，分裂后首个（其68—77年300万之快照为异常值）。人口：取Seshat 100—150万之下限，不含南部诸部。')]
for sid, row in zip(PH[XN], XN_M):
    M(sid, *row)
M(PH[XB][0], 5220, 165, 'gis', 'cliopatria', 'probable', 1.0, 177, 'estimate', 'enwiki', 'disputed',
  'Cliopatria (gis): 161–223 CE snapshots ("Xianbei"). Population estimate: a memorial of 177 counted about 100,000 warriors (enwiki); under 1 M people at five to ten per warrior.',
  'Cliopatria（gis）：161—223年快照（“鲜卑”）。人口估计：177年奏疏称其兵约十万（英文维基）；以每兵五至十口计，不足百万。')
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27); Western Han: the S72 check (Taagepera 6.0 M, census 57.7 M) applied per phase', source='cliopatria;seshat')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
d.link_event('E00042', WCHU, 'party', source=W, note_en='Xiang Yu sacked Xianyang and killed Ziying', note_zh='项羽屠咸阳，杀子婴')
GAI = ev('Battle of Gaixia', '垓下之战', 'evt.battle', -202, -202, [(WCHU, 'party', 'end'), (WHAN, 'party')],
         'Han Xin and the allied armies surrounded Xiang Yu at Gaixia; he broke out and killed himself by the Wu river, ending the Chu–Han war.',
         '韩信等合围项羽于垓下；项羽突围至乌江自刎，楚汉战争结束。', src='enwiki;zhwiki;ctext')
ev('Battle of Pengcheng', '彭城之战', 'evt.battle', -205, -205, [(WCHU, 'party'), (WHAN, 'party')],
   'Xiang Yu returned from Qi with 30,000 horsemen and routed Liu Bang\'s far larger allied army at Pengcheng.', '项羽自齐率精骑三万回救，于彭城大破刘邦所率诸侯联军。')
ev('Battle of Baideng', '白登之围', 'evt.battle', -200, -200, [(WHAN, 'party'), (XN, 'party')],
   'Modu surrounded Emperor Gaozu at Baideng near Pingcheng for seven days; Han then sought peace through the heqin treaties.', '冒顿围汉高祖于平城白登七日；其后汉以和亲求和。')
ev('Heqin treaty', '汉匈和亲', 'evt.treaty', -198, -198, [(WHAN, 'party'), (XN, 'party')],
   'Han sent a princess, silk, wine and grain each year and recognised the Xiongnu as an equal state.', '汉每岁奉宗室女、絮缯酒米，约为兄弟之国。')
ev('Lü Clan disturbance', '诸吕之乱', 'evt.coup', -180, -180, [(WHAN, 'party', 'phase')],
   'After Empress Lü\'s death the ministers Zhou Bo and Chen Ping destroyed the Lü clan, deposed the boy emperor and enthroned the Prince of Dai, Emperor Wen.',
   '吕后崩后，周勃、陈平诛诸吕，废少帝，迎立代王为汉文帝。')
ev('Rebellion of the Seven States', '七国之乱', 'evt.revolt', -154, -154, [(WHAN, 'party')],
   'Seven vassal kings led by Wu and Chu rose against Chao Cuo\'s reduction of the kingdoms; Zhou Yafu crushed them in three months.', '吴、楚等七国反晁错削藩；周亚夫三月平之。')
MOBEI = ev('Battle of Mobei', '漠北之战', 'evt.battle', -119, -119, [(WHAN, 'party'), (XN, 'party', 'phase')],
           'Wei Qing and Huo Qubing crossed the Gobi and defeated Yizhixie and the Eastern Worthy King; the Xiongnu court withdrew north of the desert.',
           '卫青、霍去病越漠北击伊稚斜单于与左贤王；匈奴王庭远遁漠北。')
ev('War of the Heavenly Horses', '汉伐大宛', 'evt.war', -104, -101, [(WHAN, 'party')],
   'Li Guangli\'s two expeditions to Ferghana won its horses and Han standing across the Western Regions.', '李广利两征大宛，得汗血马，汉威震西域。')
ev('Salt and iron debate', '盐铁会议', 'evt.reform', -81, -81, [(WHAN, 'party')],
   'Court scholars and officials debated the state monopolies on salt and iron; the wine monopoly was abolished.', '贤良文学与公卿辩论盐铁官营；罢酒榷。')
ev('Protectorate of the Western Regions', '设西域都护', 'evt.annexation', -60, -60, [(WHAN, 'party'), (XN, 'affected')],
   'After the Xiongnu Rizhu king surrendered, Han set up the Protector-General at Wulei over the oasis states of the Tarim basin.', '匈奴日逐王降汉后，汉于乌垒设西域都护，统辖塔里木诸国。')
FIVE = ev('Civil war of the five chanyus', '五单于争立', 'evt.civil_war', -57, -54, [(XN, 'party', 'phase')],
          'Five rival chanyus fought over the Xiongnu throne; Huhanye and his brother Zhizhi emerged as the two claimants.', '五单于争立；终成呼韩邪与其兄郅支对立之局。')
ev('Submission of Huhanye', '呼韩邪附汉', 'evt.treaty', -51, -51, [(XN, 'party'), (WHAN, 'party')],
   'Huhanye visited Chang\'an and accepted Han suzerainty, receiving gifts and border support.', '呼韩邪入朝长安，称臣于汉，受赐并得边塞之助。')
ev('Battle of Zhizhi', '郅支之战', 'evt.battle', -36, -36, [(WHAN, 'party'), (XN, 'party', 'phase')],
   'Chen Tang and Gan Yanshou led Han and Western Regions troops to Kangju and killed Zhizhi in his fort on the Talas.', '陈汤、甘延寿率汉兵与西域兵远袭康居，诛郅支于都赖水城。')
ev('Wang Mang\'s usurpation', '王莽篡汉', 'evt.coup', 9, 9, [(WHAN, 'party', 'end'), (XIN, 'party', 'start')],
   'Wang Mang, regent and acting emperor, took the throne and proclaimed the Xin dynasty, deposing the heir Ruzi Ying.', '居摄之王莽即真，建新朝，废孺子婴。')
ev('Chimei rebellion', '赤眉起义', 'evt.revolt', 18, 27, [(XIN, 'affected'), (EHAN, 'party')] + ([(WHAN, 'party')] if SW['D1'] == 'a' else [(GENG, 'party')] if SW['D1'] == 'b' else []),
   'Peasant armies of Shandong, their brows painted red, rose against Xin, sacked Chang\'an (25) and surrendered to Liu Xiu (27).', '山东农民军以朱涂眉，起而反新，25年入长安，27年降刘秀。')
ev('Yellow River change of course', '黄河改道', 'evt.natural_disaster', 11, 11, [(XIN, 'affected')],
   'The Yellow River broke its dykes at Wei commandery and shifted its course; the floods and famine on the plain fed the Chimei rising.', '黄河于魏郡决口改道；平原水灾与饥荒促成赤眉起事。')
ev('Battle of Kunyang', '昆阳之战', 'evt.battle', 23, 23, [(XIN, 'party')] + ([(WHAN, 'party')] if SW['D1'] == 'a' else [(EHAN, 'party')] if SW['D1'] == 'c' else [(GENG, 'party')]),
   'Liu Xiu\'s small garrison at Kunyang routed Wang Mang\'s great army, which broke Xin\'s power.', '刘秀等以少数守军于昆阳大破王莽大军，新朝自此瓦解。')
ev('Fall of Chang\'an to the Han rebels', '长安陷落', 'evt.invasion', 23, 23, [(XIN, 'party', 'end')] + ([(WHAN, 'party')] if SW['D1'] == 'a' else [(GENG, 'party')] if SW['D1'] == 'b' else []),
   'Rebels in the name of the Gengshi Emperor stormed Chang\'an; Wang Mang was killed in the Weiyang Palace (6 October 23).', '奉更始之名的义军攻入长安；王莽死于未央宫（23年10月6日）。')
if SW['D1'] in ('a', 'b'):
    GPID = WHAN if SW['D1'] == 'a' else GENG
    ev('Enthronement of the Gengshi Emperor', '更始帝即位', 'evt.restoration', 23, 23, [(GPID, 'party', 'start')],
       'The Lülin leaders enthroned Liu Xuan as Emperor of Han on the Yu river, restoring the Han title.', '绿林诸将立刘玄为汉帝于淯水之上，恢复汉之国号。', src=SRC_GENG)
    ev('Chimei capture of Chang\'an', '赤眉入长安', 'evt.invasion', 25, 25, [(GPID, 'party', 'end')] + ([(EHAN, 'affected')] if SW['D1'] == 'b' else []),
       'The Chimei, with their puppet emperor Liu Penzi, took Chang\'an; Liu Xuan surrendered and was later strangled.', '赤眉奉刘盆子为帝，攻入长安；刘玄出降，旋被缢杀。', src=SRC_GENG)
ev('Enthronement of Liu Xiu', '刘秀即位', 'evt.restoration', 25, 25, [(EHAN, 'party', 'start' if SW['D1'] != 'c' else 'phase')],
   'Liu Xiu, Gengshi\'s commander north of the Yellow River, was enthroned at Hao and made Luoyang his capital.', '更始所遣河北之将刘秀于鄗即皇帝位，定都洛阳。', src='enwiki;zhwiki;houhanshu_ws')
ev('Han conquest of Chengjia', '汉灭成家', 'evt.invasion', 36, 36, [(CJ, 'party', 'end'), (EHAN, 'party')],
   'Wu Han and Cen Peng took Chengdu; Gongsun Shu died of his wounds and the city was sacked.', '吴汉、岑彭攻破成都；公孙述伤重而死，城遭屠掠。', src='enwiki;zztj_ws')
SPLIT = ev('Split of the Xiongnu', '匈奴分裂', 'evt.partition', 48, 48, [(XN, 'party', 'phase'), (EHAN, 'party')],
           'Bi, ruler of the eight southern tribes, took the title chanyu and submitted to Han; the northern court continued under Punu.', '南边八部大人比自立为单于，附汉；北庭仍由蒲奴统领。')
ev('Battle of Ikh Bayan', '稽落山之战', 'evt.battle', 89, 89, [(EHAN, 'party'), (XN, 'party')],
   'Dou Xian and Geng Bing, with Southern Xiongnu allies, routed the Northern Chanyu and carved a stele on Mount Yanran.', '窦宪、耿秉率南匈奴等大破北单于，勒石燕然山。')
ev('Battle of the Altai Mountains', '金微山之战', 'evt.battle', 91, 91, [(XN, 'party', 'end'), (EHAN, 'party')],
   'Geng Kui defeated the Northern Chanyu at the Altai; the northern court fled west and the Xianbei moved into the steppe.', '耿夔于金微山大破北单于；北庭西遁，鲜卑入据漠北。')
ev('Ban Chao in the Western Regions', '班超经营西域', 'evt.war', 73, 102, [(EHAN, 'party')],
   'Ban Chao restored Han control of the Tarim states and served as Protector-General (91–102); Gan Ying reached the Persian Gulf (97).', '班超恢复汉对西域诸国之控制，任西域都护（91—102年）；甘英至条支（97年）。')
ev('Qiang rebellion', '羌乱', 'evt.revolt', 107, 118, [(EHAN, 'party')],
   'The Qiang of Liang province rose and raided as far as the capital region; the war drained the treasury.', '凉州诸羌起事，兵锋及于三辅；战事耗竭国库。')
ev('Han expedition against the Xianbei', '汉伐鲜卑', 'evt.battle', 177, 177, [(XB, 'party'), (EHAN, 'party')],
   'Three Han armies under Xia Yu, Tian Yan and Zang Min marched beyond the wall and were routed by Tanshihuai.', '夏育、田晏、臧旻三道出塞，为檀石槐所大败。')
YT = ev('Yellow Turban Rebellion', '黄巾起义', 'evt.revolt', 184, 185, [(EHAN, 'party', 'phase')],
        'Zhang Jue\'s Way of Great Peace rose across eight provinces; the main armies were crushed within a year, but risings went on.', '张角太平道起于八州；主力一年内被平，余部起事不绝。')
ev('Dong Zhuo\'s seizure of power', '董卓之乱', 'evt.coup', 189, 192, [(EHAN, 'party')],
   'Dong Zhuo entered Luoyang after the eunuchs\' massacre, deposed Liu Bian and burned Luoyang when moving the court to Chang\'an.', '宦官被诛后董卓入洛阳，废少帝，焚洛阳而迁都长安。')
ev('Battle of Red Cliffs', '赤壁之战', 'evt.battle', 208, 208, [(EHAN, 'party')],
   'Sun Quan and Liu Bei\'s allied fleet defeated Cao Cao on the Yangtze, fixing the division of the empire.', '孙权、刘备联军于长江大破曹操，奠定分裂之局。')
ev('Abdication of Emperor Xian', '汉献帝禅位', 'evt.succession', 220, 220, [(EHAN, 'party', 'end')],
   'Emperor Xian abdicated to Cao Pi, who proclaimed the Wei dynasty.', '汉献帝禅位于曹丕，曹丕建魏。')
ev('Imperial title of Zhao Tuo', '赵佗称帝', 'evt.independence', -183, -183, [(NY, 'party', 'phase'), (WHAN, 'party')],
   'After Empress Lü banned the sale of iron tools to the south, Zhao Tuo called himself Emperor Wu of Nanyue and raided Changsha.', '吕后禁南越关市铁器，赵佗自称南越武帝，发兵攻长沙。')
ev('Nanyue conquest of Âu Lạc', '南越灭瓯雒', 'evt.invasion', -179, -179, [(NY, 'party')],
   'Zhao Tuo took the kingdom of Âu Lạc in the Red River delta and made it the commanderies of Jiaozhi and Jiuzhen.', '赵佗取红河三角洲之瓯雒国，置交趾、九真二郡。')
ev('Lü Jia\'s coup', '吕嘉之乱', 'evt.coup', -112, -112, [(NY, 'party'), (WHAN, 'affected')],
   'The chancellor Lü Jia killed King Zhao Xing, Queen Jiu and the Han envoys, who were arranging Nanyue\'s annexation.', '丞相吕嘉杀南越王赵兴、樛太后及汉使，以阻内属。')
ev('Han conquest of Nanyue', '汉灭南越', 'evt.invasion', -111, -111, [(NY, 'party', 'end'), (WHAN, 'party')],
   'Lu Bode and Yang Pu took Panyu; Nanyue became nine Han commanderies.', '路博德、杨仆攻破番禺；以南越地置九郡。')
if SW['D2'] != 'c':
    ev('Qin conquest of the Yue lands', '秦取越地', 'evt.annexation', -222, -222, [(MY, 'affected', 'end')],
       'After taking Chu, Qin\'s general Wang Jian subdued the Yue lords south of the Yangtze; Min became the Minzhong commandery.', '秦将王翦灭楚后降越君；以闽地置闽中郡。', src='enwiki;ctext')
ev('Enfeoffment of Wuzhu', '汉封无诸', 'evt.restoration', -202, -202, [(MY, 'party', 'start')],
   'Emperor Gaozu made Wuzhu King of Minyue for his help against Xiang Yu.', '汉高祖以无诸佐汉击楚有功，立为闽越王。', src='enwiki;ctext')
ev('Siege of Dong\'ou', '闽越围东瓯', 'evt.siege', -138, -138, [(MY, 'party'), (WHAN, 'party')],
   'Minyue besieged Dong\'ou; a Han fleet came to its relief and Dong\'ou\'s people were moved north to the Huai.', '闽越围东瓯；汉发会稽兵浮海往救，东瓯举国徙于江淮之间。')
ev('Partition of Minyue', '闽越分立', 'evt.partition', -135, -135, [(MY, 'party', 'phase'), (WHAN, 'party')],
   'When Han armies came against Minyue for attacking Nanyue, Yushan killed King Ying; Han made Chou King of Yue-Yao and Yushan King of Dongyue.', '汉为南越出兵击闽越，余善杀闽越王郢；汉立丑为越繇王，又封余善为东越王。')
ev('Han conquest of Dongyue', '汉灭东越', 'evt.invasion', -110, -110, [(MY, 'party', 'end'), (WHAN, 'party')],
   'After Yushan\'s revolt, Han armies converged on Dongyue; the Yue-Yao lord Jugu killed Yushan and the people were moved to the Jiang–Huai region.', '余善反汉，汉军数路并进；越繇王居股杀余善降，徙其民于江淮之间。')
ev('Meng Tian\'s campaign in the Ordos', '蒙恬北击匈奴', 'evt.invasion', -215, -215, [(XN, 'affected')],
   'Qin\'s general Meng Tian drove the Xiongnu out of the Ordos and built the long wall along the Yellow River.', '秦将蒙恬北逐匈奴，收河南地，沿河筑长城。', src='enwiki;zhwiki')
ev('Destruction of the Donghu', '冒顿灭东胡', 'evt.invasion', -206, -206, [(XN, 'party')],
   'Modu surprised and destroyed the Donghu; their remnants became the Wuhuan and the Xianbei.', '冒顿袭灭东胡；其余众为乌桓、鲜卑。')
ev('Expulsion of the Yuezhi', '匈奴逐月氏', 'evt.invasion', -176, -176, [(XN, 'party')],
   'The Worthy King of the Right drove the Yuezhi from the Gansu corridor and the Xiongnu claimed twenty-six states of the Western Regions.', '右贤王逐月氏出河西，匈奴自称定楼兰、乌孙等二十六国。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
for pid, name, rel, qid, nen, nzh in [
        (WCHU, 'Western Chu', 'same', 'Q1151705', 'Snapshots 208–203 BCE; its 208–207 BCE snapshot is King Huai II\'s Chu (P00044)', '快照为前208—前203年；其前208—前207年快照为楚怀王心之楚（P00044）'),
        (WHAN, 'Han Dynasty', 'part', 'Q1068371', 'One Cliopatria entity for 202 BCE–237 CE: Western Han, with a 6–13 CE gap, then Eastern Han', 'Cliopatria以一实体覆盖前202—公元237年：西汉（6—13年空缺）及东汉'),
        (WHAN, 'Han', 'part', 'Q1968654', 'Liu Bang\'s Han of 206–203 BCE, filed under the Warring States Han\'s item (a dataset error)', '前206—前203年刘邦之汉，误归战国韩之条目（数据集之误）'),
        (WHAN, '(Alliance between Han Dynasty and Xiongnu)', 'composite', 'Q1068371', 'Composite of Han and the Xiongnu, 50 BCE–105 CE', '汉与匈奴之复合实体，前50—公元105年'),
        (XIN, 'Xin Dynasty', 'same', 'Q504769', 'Snapshots 6–29 CE; its 23–29 CE snapshot is the restored Han core', '快照为公元6—29年；其23—29年快照为复汉之核心地区'),
        (EHAN, 'Han Dynasty', 'part', 'Q1068371', 'The Eastern Han part of Cliopatria\'s Han entity (30–237 CE)', 'Cliopatria汉实体之东汉部分（30—237年）'),
        (EHAN, '(Alliance between Han Dynasty and Xiongnu)', 'composite', 'Q1068371', 'Composite of Han and the Xiongnu, 50 BCE–105 CE', '汉与匈奴之复合实体，前50—公元105年'),
        (NY, 'Nanyue', 'same', 'Q827040', 'Snapshots 206–111 BCE', '快照为前206—前111年'),
        (MY, 'Minyue', 'same', 'Q1936158', 'Snapshots 333–111 BCE; Cliopatria gives it the Wikidata item of Yue (the state)', '快照为前333—前111年；Cliopatria误用越国之维基数据条目'),
        (XN, 'Xiongnu', 'same', 'Q188836', 'Snapshots 208 BCE–153 CE; the 106–153 CE snapshots are the western remnants', '快照为前208—公元153年；106—153年快照为西迁余部'),
        (XN, '(Alliance between Han Dynasty and Xiongnu)', 'composite', 'Q1068371', 'Composite of Han and the Xiongnu, 50 BCE–105 CE', '汉与匈奴之复合实体，前50—公元105年'),
        (XB, 'Xianbei', 'part', 'Q861054', 'Cliopatria\'s Xianbei, 60–237 CE, is wider than Tanshihuai\'s confederation (156–189)', 'Cliopatria之鲜卑（60—237年）宽于檀石槐联盟（156—189年）')]:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han (P00124-02),
#     #6 Western Qin, #12 Rouran, #13 Mongol Empire; S87 Qin; S90a Military yardstick). Duration/Area/Population computed.
LE, LZ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
C_LE = lambda en='ordinary for its region.', zh='本地区一般水平。': G('C', LE + en, LZ + zh)
STEPPE_C = G('D', 'No writing of its own; little cultural output beyond oral tradition and steppe art.', '无自有文字；除口传与草原艺术外文化成就甚少。')
RAT = {}
RAT[WCHU] = [dict(
    econ=G('D', 'Xiang Yu sacked Xianyang and the Qin palaces; the war wasted the central plain.', '项羽屠咸阳、焚秦宫；战争荒废中原。'),
    mil=G('B', 'Routed Liu Bang at Pengcheng (205 BCE) but lost the war within four years.', '彭城大破刘邦（前205年），四年内终败。'),
    cult=G('C', 'The Song of Gaixia aside, an ordinary output.', '除《垓下歌》外成就一般。'),
    tech=G('C', 'The standard technology of the time.', '当时通行之技术。'),
    gov=G('D', 'The Eighteen Kingdoms fell apart within months; Xiang Yu killed Emperor Yi.', '十八国数月内即瓦解；项羽弑义帝。'),
    soc=G('D', 'Massacres at Xiangcheng, Xin\'an and Xianyang.', '襄城、新安、咸阳之屠杀。'))]
RAT[WHAN] = [
    dict(econ=G('B', 'Light land tax (one-fifteenth) and peace let the war-wasted economy recover.', '十五税一之轻赋与休养生息使凋敝之经济恢复。'),
         mil=G('B', 'Won the war against Chu, but was besieged by Modu at Baideng (200 BCE).', '战胜西楚，然于白登为冒顿所围（前200年）。'),
         cult=G('B', 'Court ritual of Shusun Tong; Lu Jia\'s New Discourses; Huang–Lao thought.', '叔孙通定朝仪；陆贾著《新语》；黄老之学。'),
         tech=G('B', 'Qin metallurgy and roads kept; Chang\'an built.', '承秦之冶铁与道路；营建长安。'),
         gov=G('B', 'Han law codified (Zhangjiashan, 186 BCE), but the Lü clan purged the princes.', '汉律成文（张家山，前186年），然诸吕屠戮宗室。'),
         soc=G('B', 'Amnesties and light corvée after the war.', '战后大赦，轻徭役。')),
    dict(econ=G('A', 'Granaries overflowed; the land tax fell to one-thirtieth; coins circulated widely.', '仓廪充实；田租减至三十税一；钱币广泛流通。'),
         mil=G('B', 'Crushed the Seven States in three months; kept the Xiongnu off by treaty.', '三月平七国之乱；以和约羁縻匈奴。'),
         cult=G('B', 'Jia Yi and Chao Cuo\'s statecraft essays; Huainanzi compiled.', '贾谊、晁错之政论；编《淮南子》。'),
         tech=G('B', 'Large state and private ironworks; early paper.', '大型官私冶铁；早期纸张。'),
         gov=G('A', 'Wen abolished mutilating punishments (167 BCE); Jing reduced the kingdoms.', '文帝废肉刑（前167年）；景帝削藩。'),
         soc=G('A', 'Lowest taxes of the dynasty, relief to the aged and the end of mutilation.', '本朝最低之赋税，养老赈济，废除肉刑。')),
    dict(econ=G('A', 'Silk Road opened by Zhang Qian\'s missions; salt-iron monopolies and the wuzhu coin (118 BCE) unified a large market.', '张骞通西域开辟丝路；盐铁官营与五铢钱（前118年）整合大市场。'),
         mil=G('A', 'Campaigns drove the Xiongnu north and reached Ferghana (104–101 BCE), thousands of kilometres from Chang\'an.', '北逐匈奴，远征大宛（前104—前101年），兵锋距长安数千公里。'),
         cult=G('S', 'Confucian orthodoxy and the Imperial Academy (124 BCE) fixed the classical canon of the East Asian sphere; Sima Qian\'s Shiji.', '独尊儒术、设太学（前124年），奠定东亚文化圈经典；司马迁著《史记》。'),
         tech=G('B', 'Large-scale cast iron and state ironworks; early paper (Fangmatan), but no frontier-wide advantage yet.', '大规模铸铁与官营冶铁；已有早期纸张，尚无全面领先。'),
         gov=G('A', 'Commandery-county administration, recommendation system (xiaolian) and codified Han law across the empire.', '郡县制、察举孝廉、汉律通行全国。'),
         soc=G('B', 'War taxation and the salt-iron monopolies strained peasants; relief granaries came later (54 BCE).', '战争赋税与盐铁专卖加重民负；常平仓迟至前54年设立。')),
    dict(econ=G('A', 'Recovery under Huo Guang and Xuan; ever-normal granaries (54 BCE) steadied prices.', '霍光与宣帝时经济复苏；常平仓（前54年）稳定粮价。'),
         mil=G('A', 'Protectorate of the Western Regions (60 BCE); the Xiongnu split and submitted (51 BCE).', '设西域都护（前60年）；匈奴分裂并归附（前51年）。'),
         cult=G('A', 'The salt and iron debate (81 BCE); the Shiji circulated; Stone Canal Pavilion council (51 BCE).', '盐铁会议（前81年）；《史记》流传；石渠阁会议（前51年）。'),
         tech=G('B', 'Zhao Guo\'s alternating-field farming and the seed drill spread.', '赵过代田法与耧车推广。'),
         gov=G('A', 'Xuan\'s close control of officials made the "Zhao–Xuan restoration".', '宣帝综核名实，成“昭宣中兴”。'),
         soc=G('A', 'Tax remissions, relief and ever-normal granaries.', '减免赋税、赈济与常平仓。')),
    dict(econ=G('B', 'Large but burdened by land concentration and the Yellow River floods (29 BCE).', '规模庞大，然受土地兼并与黄河决溢（前29年）之累。'),
         mil=G('B', 'Chen Tang killed Zhizhi (36 BCE); otherwise peace with the Xiongnu.', '陈汤诛郅支（前36年）；此外与匈奴相安。'),
         cult=G('A', 'Liu Xiang and Liu Xin catalogued the imperial library; Yang Xiong.', '刘向、刘歆校理中秘藏书；扬雄。'),
         tech=G('B', 'Fan Shengzhi\'s agricultural manual.', '《氾胜之书》。'),
         gov=G('C', 'The Wang consort clan and eunuchs gained power under weak emperors.', '王氏外戚与宦官于弱主之下渐握大权。'),
         soc=G('C', 'Land concentration and debt slavery spread.', '土地兼并与债务奴婢日增。')),
    dict(econ=G('B', 'The census of 2 CE counted 57.7 M people; land and slave problems unresolved.', '元始二年户口5770万；土地与奴婢问题未解。'),
         mil=G('C', 'No major campaigns; frontier policy turned on Wang Mang\'s diplomacy.', '无重大征战；边政取决于王莽之外交。'),
         cult=G('B', 'Old-text classics promoted by Liu Xin; the Mingtang and Biyong built.', '刘歆倡古文经；建明堂、辟雍。'),
         tech=G('B', 'Standard measures of 5 CE (the Xin measures\' basis).', '公元5年颁行之标准度量（新莽量器之本）。'),
         gov=G('C', 'A regent ruling for a child emperor and then as acting emperor.', '摄政辅佐幼主，继而居摄称假皇帝。'),
         soc=G('C', 'Relief edicts, but land concentration unchecked.', '有赈济诏令，然土地兼并未止。'))]
if SW['D1'] == 'a':
    RAT[WHAN].append(dict(econ=G('D', 'War and famine; Chang\'an and Luoyang fought over.', '战乱与饥荒；长安、洛阳屡遭争夺。'),
                          mil=G('C', 'Its armies took Chang\'an (23) but lost to the Chimei (25).', '其军攻克长安（23年），终败于赤眉（25年）。'),
                          cult=C_LE('a court in turmoil.', '朝廷动荡。'), tech=G('C', LE + 'the standard technology of the time.', LZ + '当时通行之技术。'),
                          gov=G('D', 'Feuding generals; the commanders in the provinces broke away.', '诸将内讧；地方将领纷纷自立。'),
                          soc=G('D', 'Famine and the sack of Chang\'an.', '饥荒与长安之劫掠。')))
RAT[XIN] = [dict(
    econ=G('D', 'Four failed currency reforms and the land nationalisation disrupted the economy; the Yellow River changed course (11 CE).', '四次币制改革与王田制失败扰乱经济；黄河改道（11年）。'),
    mil=G('D', 'Lost the Western Regions and the Xiongnu peace; routed at Kunyang (23).', '失西域与匈奴之和；昆阳大败（23年）。'),
    cult=G('B', 'State Confucianism remodelled on the Rites of Zhou; old-text scholarship.', '依《周礼》重塑国家儒学；古文经学。'),
    tech=G('B', 'Bronze calipers and standard measures of 9 CE.', '公元9年之铜卡尺与标准量器。'),
    gov=G('D', 'Constant renaming of offices and places; rebellions from 17 CE.', '官名地名屡改；17年起叛乱四起。'),
    soc=G('D', 'Floods, famine and the failed ban on slave sales.', '水灾、饥荒与禁奴婢买卖之失败。'))]
EH_RAT = [
    dict(econ=G('B', 'Recovery after the wars; the land survey of 39.', '战后恢复；39年度田。'),
         mil=G('B', 'Reunited China within twelve years and conquered Chengjia (36).', '十二年内重归一统，灭成家（36年）。'),
         cult=G('B', 'The Imperial Academy restored at Luoyang.', '于洛阳重建太学。'),
         tech=G('B', 'Du Shi\'s water-powered bellows (31).', '杜诗之水排（31年）。'),
         gov=G('A', 'Guangwu demobilised the armies and strengthened the Imperial Secretariat.', '光武帝裁军并加强尚书台。'),
         soc=G('B', 'Edicts freed slaves and lightened taxes (26–38).', '屡诏免奴婢、减赋（26—38年）。')),
    dict(econ=G('A', 'Peace and prosperity under Ming and Zhang; the census doubled to 43 M (88).', '明章之世安定富足；户口倍增至4336万（88年）。'),
         mil=G('B', 'Dou Gu\'s campaign (73) reopened the Western Regions.', '窦固出征（73年）重通西域。'),
         cult=G('A', 'Buddhism reached the court; the White Tiger Hall debates (79); Ban Gu\'s Hanshu.', '佛教传入宫廷；白虎观会议（79年）；班固著《汉书》。'),
         tech=G('B', 'Wang Jing\'s repair of the Yellow River dykes (69).', '王景治河（69年）。'),
         gov=G('A', 'The "Rule of Ming and Zhang": strict but able government.', '“明章之治”：严明而有效之政。'),
         soc=G('B', 'Relief and remissions; few revolts.', '赈济与减免；少有叛乱。')),
    dict(econ=G('B', 'The census of 105 counted 53 M; the Qiang war drained the treasury.', '105年户口5326万；羌乱耗竭国库。'),
         mil=G('A', 'Destroyed the Northern Xiongnu (89–91); Ban Chao held the Western Regions.', '破北匈奴（89—91年）；班超经营西域。'),
         cult=G('A', 'Xu Shen\'s Shuowen Jiezi; the Hanshu completed by Ban Zhao.', '许慎《说文解字》；班昭续成《汉书》。'),
         tech=G('A', 'Cai Lun\'s paper (105) and Zhang Heng\'s armillary sphere and seismoscope (132).', '蔡伦造纸（105年），张衡浑天仪与地动仪（132年）。'),
         gov=G('C', 'Consort clans and eunuchs ruled for child emperors; the eunuchs\' coup (125).', '外戚与宦官挟幼主专政；宦官拥立（125年）。'),
         soc=G('C', 'The Qiang war and famines; Empress Dowager Deng\'s relief.', '羌乱与饥荒；邓太后赈济。')),
    dict(econ=G('C', 'Large but strained by the Qiang wars and the sale of offices.', '规模庞大，然为羌乱与卖官所困。'),
         mil=G('C', 'Duan Jiong crushed the Qiang (167–169), but the army lost to Tanshihuai (177).', '段颎平羌（167—169年），然汉军败于檀石槐（177年）。'),
         cult=G('B', 'Zheng Xuan\'s commentaries; the Xiping stone classics (175).', '郑玄注经；熹平石经（175年）。'),
         tech=G('B', 'Improved paper in wider use.', '改良纸张更广泛使用。'),
         gov=G('D', 'Liang Ji, then the eunuchs; the partisan prohibitions and the sale of offices.', '梁冀专权，继以宦官；党锢之祸与卖官鬻爵。'),
         soc=G('D', 'Epidemics and famines; the poor turned to the Way of Great Peace.', '疫病与饥荒；贫民归附太平道。')),
    dict(econ=G('D', 'War destroyed Luoyang (190) and the central plain.', '战火焚毁洛阳（190年）与中原。'),
         mil=G('C', 'Crushed the Yellow Turban armies within a year, then lost control to the warlords.', '一年内平定黄巾主力，旋失控于群雄。'),
         cult=G('C', 'Cai Yong\'s work; the court\'s libraries burned.', '蔡邕之著述；宫廷藏书焚毁。'),
         tech=G('C', 'The standard technology of the time.', '当时通行之技术。'),
         gov=G('D', 'Dong Zhuo deposed the emperor; the provinces fell to warlords.', '董卓废立；州郡为群雄割据。'),
         soc=G('D', 'Massacres, famine and epidemics.', '屠戮、饥荒与疫病。')),
    dict(econ=G('C', 'Cao Cao\'s military-agricultural colonies (196) revived the north.', '曹操屯田（196年）恢复北方经济。'),
         mil=G('B', 'Cao Cao reunited the north (Guandu, 200) but lost at Red Cliffs (208).', '曹操统一北方（官渡，200年），然败于赤壁（208年）。'),
         cult=G('A', 'Jian\'an literature: the Three Caos and the Seven Scholars.', '建安文学：三曹与建安七子。'),
         tech=G('C', 'Hua Tuo\'s surgery aside, the standard technology.', '除华佗外科外，技术一般。'),
         gov=G('C', 'Able rule by Cao Cao in the name of a powerless emperor.', '曹操以无权之帝名义有效执政。'),
         soc=G('D', '"Bones bleach in the fields": famine and depopulation.', '“白骨露于野”：饥荒与人口锐减。'))]
if SW['D1'] == 'c':
    EH_RAT.insert(0, dict(econ=G('D', 'War and famine; Chang\'an and Luoyang fought over.', '战乱与饥荒；长安、洛阳屡遭争夺。'),
                  mil=G('C', 'Its armies took Chang\'an (23) but lost to the Chimei (25).', '其军攻克长安（23年），终败于赤眉（25年）。'),
                  cult=C_LE('a court in turmoil.', '朝廷动荡。'), tech=G('C', LE + 'the standard technology of the time.', LZ + '当时通行之技术。'),
                  gov=G('D', 'Feuding generals; the commanders in the provinces broke away.', '诸将内讧；地方将领纷纷自立。'), soc=G('D', 'Famine and the sack of Chang\'an.', '饥荒与长安之劫掠。')))
RAT[EHAN] = EH_RAT
RAT[CJ] = [dict(
    econ=G('C', 'Shu\'s rich basin, but iron coins replaced bronze.', '蜀地富庶，然以铁钱代铜钱。'),
    mil=G('C', 'Held Shu for twelve years against Han, then fell (36).', '据蜀拒汉十二年，终亡（36年）。'),
    cult=C_LE('a regional court.', '地方朝廷。'), tech=G('C', 'The standard technology of the time.', '当时通行之技术。'),
    gov=G('C', 'A Han-style court under one ruler.', '仿汉之朝廷，一人统治。'),
    soc=G('C', 'Shu was spared war until the Han invasion and the sack of Chengdu.', '蜀地免于战乱，至汉军入侵与成都遭屠。'))]
RAT[NY] = [
    dict(econ=G('C', 'An ordinary agrarian economy of its region.', '本地区一般农业经济。'),
         mil=G('C', 'Held the passes of the Nanling and the three Qin commanderies.', '据守南岭关隘与秦之三郡。'),
         cult=G('C', 'Han and Yue customs blended under Zhao Tuo.', '赵佗治下汉越风俗交融。'),
         tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('B', 'Kept the Qin commandery system and ruled "in harmony with the Yue".', '沿用秦郡县制，“和集百越”。'),
         soc=G('C', 'Ordinary for its region; no recorded relief or unusual burdens.', '本地区一般水平；无特别之赈济或苛役记载。')),
    dict(econ=G('B', 'Panyu traded with Han and the southern seas.', '番禺与汉及南海诸地贸易。'),
         mil=G('B', 'Raided Changsha (183), held off Han\'s army and took Âu Lạc (179 BCE).', '攻长沙（前183年），拒汉军，取瓯雒（前179年）。'),
         cult=G('C', 'Ordinary for its region.', '本地区一般水平。'), tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('B', 'Zhao Tuo\'s long rule held a kingdom of Han and Yue together.', '赵佗长期统治维系汉越之国。'),
         soc=G('C', 'Ordinary for its region.', '本地区一般水平。')),
    dict(econ=G('B', 'The wealth of Zhao Mo\'s tomb shows Panyu\'s trade.', '赵眜墓之富显示番禺贸易之盛。'),
         mil=G('D', 'Needed Han against Minyue (135) and fell within a year (111 BCE).', '赖汉击闽越（前135年），一年内亡国（前111年）。'),
         cult=G('B', 'Zhao Mo\'s tomb: the jade burial suit, seals and southern bronzes.', '赵眜墓：丝缕玉衣、玺印与岭南青铜器。'),
         tech=G('C', 'The standard technology of the region.', '本地区通行之技术。'),
         gov=G('D', 'Child kings, a queen mother from Han and Lü Jia\'s coup (112 BCE).', '幼主、汉女太后与吕嘉之乱（前112年）。'),
         soc=G('C', 'Ordinary for its region.', '本地区一般水平。'))]
MYLE = dict(econ=C_LE(), mil=C_LE(), cult=C_LE(), tech=G('C', LE + 'the standard technology of the region.', LZ + '本地区通行之技术。'), gov=C_LE(), soc=C_LE())
RAT[MY] = ([dict(MYLE)] if SW['D2'] != 'c' else []) + [
    dict(MYLE, mil=G('C', 'Attacked Dong\'ou (138) and Nanyue (135 BCE); withdrew before Han.', '攻东瓯（前138年）、南越（前135年）；遇汉军即退。'),
         gov=G('C', 'Kings of the Zou house enfeoffed by Han.', '受汉册封之驺氏王。')),
    dict(MYLE, mil=G('D', 'Yushan\'s revolt was crushed within a year (110 BCE).', '余善之叛一年内被平（前110年）。'),
         gov=G('C', 'A usurper recognised by Han beside Han\'s own king.', '篡位者受汉承认，与汉所立之王并存。'))]
RAT[XN] = [
    dict(econ=C_LE('a pastoral economy.', '游牧经济。'), mil=G('D', 'Driven out of the Ordos by Meng Tian (215 BCE).', '为蒙恬逐出河南地（前215年）。'),
         cult=STEPPE_C, tech=G('C', LE + 'horse archery and iron.', LZ + '骑射与铁器。'), gov=C_LE('a steppe chiefdom.', '草原酋邦。'), soc=C_LE()),
    dict(econ=G('B', 'Han silk and grain by treaty, and taxes on the Western Regions.', '依约得汉之丝绢粮米，并征西域赋税。'),
         mil=G('A', 'Modu beat the Donghu and Yuezhi and besieged the Han emperor at Baideng (200 BCE).', '冒顿破东胡、月氏，围汉帝于白登（前200年）。'),
         cult=STEPPE_C, tech=G('C', 'Horse archery and ironworking of the steppe.', '草原之骑射与冶铁。'),
         gov=G('B', 'Modu\'s decimal military-administrative order, the first steppe empire\'s model.', '冒顿之十进制军政体制，为首个草原帝国之范式。'),
         soc=G('C', 'Ordinary for a steppe people.', '草原民族一般水平。')),
    dict(econ=G('C', 'Lost the Hexi pastures and Han\'s treaty goods.', '失河西牧地与汉之岁赐。'),
         mil=G('B', 'Still beat Han armies (Li Ling 99, Li Guangli 90 BCE).', '仍能败汉军（李陵前99年、李广利前90年）。'),
         cult=STEPPE_C, tech=G('C', 'Horse archery and ironworking of the steppe.', '草原之骑射与冶铁。'),
         gov=G('C', 'Succession disputes weakened the chanyus.', '继承之争削弱单于权威。'),
         soc=G('D', 'Snowstorms and famine killed much of the herds and people (71 BCE).', '雪灾与饥荒致人畜大量死亡（前71年）。')),
    dict(econ=G('C', 'An ordinary pastoral economy.', '一般游牧经济。'), mil=G('C', 'Rival chanyus fought each other.', '诸单于互相攻伐。'),
         cult=STEPPE_C, tech=G('C', 'Horse archery and ironworking of the steppe.', '草原之骑射与冶铁。'),
         gov=G('D', 'Five rival chanyus; the state split between Huhanye and Zhizhi.', '五单于争立；国分为呼韩邪与郅支两部。'),
         soc=G('D', 'Civil war among the tribes.', '部落之间内战。')),
    dict(econ=G('C', 'Border markets and Han gifts.', '关市与汉之赏赐。'), mil=G('C', 'Raided Xin\'s frontier after 10 CE.', '10年后寇掠新朝边塞。'),
         cult=STEPPE_C, tech=G('C', 'Horse archery and ironworking of the steppe.', '草原之骑射与冶铁。'),
         gov=G('C', 'Orderly succession among Huhanye\'s sons.', '呼韩邪诸子有序相继。'), soc=G('C', 'Ordinary for a steppe people.', '草原民族一般水平。')),
    dict(econ=G('D', 'Drought and locusts (46) and the loss of the southern pastures.', '旱蝗（46年）并失南部牧地。'),
         mil=G('D', 'Destroyed by Dou Xian and Geng Kui (89–91).', '为窦宪、耿夔所灭（89—91年）。'),
         cult=STEPPE_C, tech=G('C', 'Horse archery and ironworking of the steppe.', '草原之骑射与冶铁。'),
         gov=G('D', 'A shrinking court; tribes defected to Han and the Xianbei.', '王庭日蹙；诸部降汉或归鲜卑。'),
         soc=G('D', 'Famine and flight; 200,000 surrendered to Han (87).', '饥荒与流散；87年二十万众降汉。'))]
RAT[XB] = [dict(econ=G('C', 'A pastoral economy that could not feed its growing numbers.', '游牧经济难以供养日增之人口。'),
                mil=G('B', 'Routed the Han expedition of 177; raided Han every year.', '大败汉军（177年）；连年寇边。'),
                cult=STEPPE_C, tech=G('C', 'Horse archery and ironworking of the steppe.', '草原之骑射与冶铁。'),
                gov=G('C', 'Three sections under appointed chiefs; it broke up after his death.', '三部由所任大人统领；其死后瓦解。'),
                soc=G('C', 'Ordinary for a steppe people.', '草原民族一般水平。'))]
if SW['D1'] == 'b':
    RAT[GENG] = [dict(econ=G('D', 'War and famine; Chang\'an and Luoyang fought over.', '战乱与饥荒；长安、洛阳屡遭争夺。'),
                 mil=G('C', 'Its armies took Chang\'an (23) but lost to the Chimei (25).', '其军攻克长安（23年），终败于赤眉（25年）。'),
                 cult=C_LE('a court in turmoil.', '朝廷动荡。'), tech=G('C', LE + 'the standard technology of the time.', LZ + '当时通行之技术。'),
                 gov=G('D', 'Feuding generals; the commanders in the provinces broke away.', '诸将内讧；地方将领纷纷自立。'), soc=G('D', 'Famine and the sack of Chang\'an.', '饥荒与长安之劫掠。'))]
    PH[GENG] = [d.phases(GENG)[0]['phase_id']]
for pid, rows in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows), (pid, len(ids), len(rows))
    for sid, g in zip(ids, rows):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki;seshat' if pid in (WHAN, EHAN, XN) else 'enwiki;zhwiki', rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
