"""S90 — S3-G01-B2b: Yan, Zheng, Wu, Yue, the Three Jin (Han, Zhao, Wei) and Zhongshan, with the 209–206 BCE restorations.
PROPOSED 2026-11-09; APPLIED 2026-11-09 with D1 a, D2 a, D3 a (Xuhui), Dai as the official name 228–222 and the A.5 alternative names for Wu and Yue (report notes/sessions/2026-11-09-S90-G01-B2b.md). Template: changes/S89_G01_B2a.py.

Work order (docs/workflow.md, Stage 3): names -> spans (second spans, adds) -> re-phasing (§1a) -> rulers -> attributes ->
codes -> measures (§7b) -> events (§4a) -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired (V45).

Switches (recommendation first; every alternative tested, see the report):
  D1 End of Zhao:            'a' 222 BCE: after the fall of Handan (228) Prince Jia, of the same house, reigned as King of Dai
                                 over the Dai commandery until Qin captured him (222); losing the capital while holding territory
                                 is not a gap (§3.3a), as with Yan in Liaodong (226–222)
                             | 'b' 228 BCE (Stage 2), the Dai years in the span note
  D2 Han's second span:      'a' 207–206 BCE: counted from Yangzhai, the first territory Han Cheng held (I3 case note S32);
                                 'Nominal start: 208' (Han Cheng proclaimed king; the cities he took were retaken by Qin)
                             | 'b' 208–206 BCE, from the proclamation (as screened in S86)
                             | 'c' no second span: I3 not met for about a year (Han Cheng named in Han's span note)
  D3 End of Yue:             'a' 333 BCE: Chu killed King Wujiang and took the old Wu lands; the Yue princes "scattered … and
                                 paid court to Chu" (Shiji ch. 41), so no Yue state passes I1/I5 afterwards; enwiki; Seshat 334
                             | 'b' 306 BCE (Yang Kuan; Stage 2)

Run from the repo root:  python changes/S90_G01_B2b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S90_{k}', 'a') for k in ('D1', 'D2', 'D3')}
ZHAO_END = -222 if SW['D1'] == 'a' else -228
YUE_END = -333 if SW['D3'] == 'a' else -306
HAN2 = {'a': -207, 'b': -208, 'c': None}[SW['D2']]
d = Data('.', session='S90')
W = 'enwiki;zhwiki'          # routine facts (standards §10 S2)
DENS = 16                     # persons per km2 (S87 D8)
d.add_source('shiji34_ws', 'Sima Qian, Shiji (史记), ch. 34, 燕召公世家, read on Chinese Wikisource (zh.wikisource.org)',
             'https://zh.wikisource.org/wiki/史記/卷034', '2026-11-09',
             'Primary text; reign lengths of the Yan rulers, Duke Hui\'s flight (his 6th year), the royal title (King Yi\'s 10th year), '
             'the capture of King Xi in Liaodong (his 33rd year)')
d.add_source('hanshu_ws', 'Ban Gu, Hanshu (汉书), ch. 33, 魏豹田儋韩王信传, read on Chinese Wikisource (zh.wikisource.org)',
             'https://zh.wikisource.org/wiki/漢書/卷033', '2026-11-09',
             'Primary text; Wei Jiu\'s enthronement and suicide (208 BCE), Wei Bao\'s kingship, Western Wei and capture (205 BCE)')
d.add_source('archontology', 'Archontology.org: rulers of the Warring States (State of Zhao, 403–228 BC)',
             'https://archontology.org/nations/china/ws_zhao/00_rulers.php', '2026-11-09',
             'Reference list compiled from the Shiji; King Jia of Dai 228–222 BCE (capture recorded in Shiji ch. 6)')
S16 = 'enwiki;zhwiki;ctext'   # Shiji ch. 16 (秦楚之际月表), read through ctext search extracts
YAN, ZHENG, WU, YUE, HAN, ZHAO, WEI = 'P00048', 'P00065', 'P00039', 'P00038', 'P00094', 'P00095', 'P00096'
EZ, WZ = 'P00067', 'P00043'
OLD = (YAN, ZHENG, WU, YUE, HAN, ZHAO, WEI)

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(YAN, 'Yan (state)'), (ZHENG, 'Zheng (state)'), (WU, 'Wu (state)'), (YUE, 'Yue (state)'),
               (HAN, 'Han (Warring States)'), (ZHAO, 'Zhao (state)'), (WEI, 'Wei (state)')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
# alternative names Gouwu, Yuyue and Liang are already stored (Stage 2)
if SW['D1'] == 'a':
    d.add_name(ZHAO, 'official', 'Dai', '代', start=-228, end=-222, source='enwiki;archontology',
               note_en='The state\'s name under King Jia, who reigned as King of Dai after the fall of Handan (Xuhui, S90 D1)',
               note_zh='赵王嘉于邯郸陷落后称代王，是时国号为代（Xuhui，S90 D1）')

# ------------------------------------------------------------------ 2. spans: tier notes (I4 rule 4), ends, second spans
T841 = ('the Shiji\'s year table of the states (ch. 14), which from 841 BCE copies the court records of the states and names its ruler in that year',
        '《史记·十二诸侯年表》自前841年起据各国史记逐年列出，是年已载其君')
def tier_note(pid, en, zh, src, base_en=None, base_zh=None):
    s = d.spans(pid)[0]
    b_en = s['note_en'] if base_en is None else base_en
    b_zh = s['note_zh'] if base_zh is None else base_zh
    d.set_span(pid, 1, note_en=(b_en + ' ' if b_en else '') + en, note_zh=(b_zh if b_zh else '') + zh, source=src)
tier_note(YAN, 'Evidence tier A (I4 v1.24): first contemporary record in the early Western Zhou (bronzes from the Liulihe cemetery naming the '
          'Marquis of Yan, reported in enwiki but not read); the Shiji\'s year table names Marquis Hui in 841 BCE (' + T841[0] + '). '
          'Only Wikipedia and ctext were read for this record.',
          '证据等级A（I4 v1.24）：最早同时代记载为西周早期（琉璃河墓地铜器铭有燕侯，据英文维基，未经查阅）；' + T841[1] + '（燕惠侯）。此记载仅据维基百科与ctext。',
          'enwiki;ctext', 'Traditional enfeoffment date (early Western Zhou): the Duke of Shao, whose son ruled Yan at Liulihe.',
          '传统受封年代（西周初）：召公奭受封，其子就封于琉璃河。')
tier_note(ZHENG, 'Founded 806 BCE when King Xuan of Zhou enfeoffed his brother You at Zheng; the state moved east under Duke Wu (c. 770–767 BCE); '
          'annexed by Han 375 BCE. Evidence tier A (I4 v1.24): first contemporary record 806 BCE (the Shiji\'s year table, which copies the '
          'court records of the states: "郑桓公友元年始封"). Only Wikipedia and Wikisource were read for this record.',
          '前806年周宣王封其弟友于郑；武公时东迁（约前770—前767年）；前375年为韩所灭。证据等级A（I4 v1.24）：最早同时代记载为前806年'
          '（《史记·十二诸侯年表》据各国史记：“郑桓公友元年始封”）。此记载仅据维基百科与维基文库。', 'enwiki;shiji_ws', '', '')
tier_note(WU, 'Evidence tier A (I4 v1.24): first contemporary record 584 BCE (the Chunqiu, the Lu court chronicle: Wu attacks Tan); the Shiji\'s '
          'year table carries Wu from Shoumeng (585 BCE). Only Wikipedia was read for this record.',
          '证据等级A（I4 v1.24）：最早同时代记载为前584年（鲁史《春秋》：吴伐郯）；《史记》年表自寿梦（前585年）列吴。此记载仅据维基百科。', 'enwiki')
YUE_END_EN = ('Ends 333 BCE: King Wei of Chu defeated Yue, killed King Wujiang and took the old Wu lands to the Zhe river; the Yue princes "scattered, '
              'some calling themselves king, some lord, along the southern coast, and paid court to Chu" (Shiji ch. 41), so no Yue state passes I1/I5 '
              'afterwards; Seshat and Cliopatria end Yue in 334 BCE. Nominal end: 306 BCE (Yang Kuan\'s date for Chu\'s final conquest); '
              'Yue princes later founded Dong\'ou and Minyue.')
YUE_END_ZH = ('前333年终：楚威王大败越，杀越王无彊，尽取故吴地至浙江；越“以此散，诸族子争立，或为王，或为君，滨于江南海上，服朝于楚”'
              '（《史记》卷四十一），此后已无符合I1/I5之越国；Seshat与Cliopatria作前334年。名义终年：前306年（杨宽定楚最终灭越之年）；越之后裔后建东瓯、闽越。')
if SW['D3'] == 'a':
    s = d.spans(YUE)[0]
    base = s['note_en'].replace(' Conquest by Chu dated 306 BCE (Yang Kuan) or 334/333 BCE (Shiji).', '')
    base_zh = s['note_zh'].replace('为楚所灭的年代有前306年（杨宽）与前334/333年（《史记》）两说。', '')
    d.set_span(YUE, 1, end=YUE_END, certainty='probable', source='enwiki;seshat;ctext',
               note_en=base + ' ' + YUE_END_EN + ' Evidence tier A (I4 v1.24): first contemporary record 537 BCE (the Chunqiu: men of Yue join Chu '
               'against Wu). Only Wikipedia, Seshat and Shiji extracts were read for this record.',
               note_zh=base_zh + YUE_END_ZH + '证据等级A（I4 v1.24）：最早同时代记载为前537年（《春秋》：越人从楚伐吴）。此记载仅据维基百科、Seshat与《史记》摘录。')
else:
    tier_note(YUE, 'Evidence tier A (I4 v1.24): first contemporary record 537 BCE (the Chunqiu: men of Yue join Chu against Wu). Only Wikipedia was read for this record.',
              '证据等级A（I4 v1.24）：最早同时代记载为前537年（《春秋》：越人从楚伐吴）。此记载仅据维基百科。', 'enwiki')
JIN3 = ('Starts 403 BCE, when King Weilie of Zhou made its head a marquis: the lineage had held its share of Jin behind the Jin dukes since the '
        'Battle of Jinyang (453 BCE), and R2\'s title rule dates the new state from the title, not from the seizure of power. Nominal start: 453 BCE. ')
JIN3_ZH = '前403年周威烈王命其宗主为侯始：自晋阳之战（前453年）起该家族已挟晋君分据晋地，按R2称号规则，以称号而非夺权之年定新国之始。名义起始：前453年。'
for pid, rec, rec_zh in [(HAN, 'the Bamboo Annals, the Wei court chronicle (excavated 281 CE), and the Shiji\'s Six States table',
                          '魏国史书《竹书纪年》（281年出土）与《史记·六国年表》'),
                         (ZHAO, 'the Bamboo Annals and the Shiji\'s Six States table', '《竹书纪年》与《史记·六国年表》'),
                         (WEI, 'the Bamboo Annals, the Wei court chronicle itself', '魏国史书《竹书纪年》')]:
    d.set_span(pid, 1, note_en=JIN3 + f'Evidence tier A (I4 v1.24): first contemporary record 403 BCE ({rec}). Only Wikipedia was read for this record.',
               note_zh=JIN3_ZH + f'证据等级A（I4 v1.24）：最早同时代记载为前403年（{rec_zh}）。此记载仅据维基百科。', source='enwiki')
if SW['D1'] == 'a':
    d.set_span(ZHAO, 1, end=-222, certainty='probable', source='enwiki;archontology',
               note_en=d.spans(ZHAO)[0]['note_en'] + ' Ends 222 BCE: after Qin took Handan and King Youmiu (228 BCE), his half-brother Jia reigned as '
               'King of Dai over the Dai commandery until Qin captured him (222 BCE); losing the capital while holding territory is not a gap (§3.3a).',
               note_zh=d.spans(ZHAO)[0]['note_zh'] + '前222年终：前228年秦破邯郸、虏赵幽缪王后，其兄嘉称代王，据代郡至前222年为秦所俘；失都而仍据有领土不构成中断（§3.3a）。')
else:
    d.set_span(ZHAO, 1, note_en=d.spans(ZHAO)[0]['note_en'] + ' After the fall of Handan (228 BCE) Prince Jia reigned as King of Dai until 222 BCE (not counted).',
               note_zh=d.spans(ZHAO)[0]['note_zh'] + '邯郸陷落（前228年）后公子嘉称代王至前222年（未计入）。', source='enwiki')

# second spans (§3.3; S86 D2): royal heirs restored the kingdoms within 25 years of Qin's conquest
RES = ('§3.3 holds: the same royal house and title, the monarchy restored, a gap of {g} years. Xiang Yu\'s reassignments of 206 BCE '
       'lasted months and are ignored (§3.3a), as for Qi (S87).')
RES_ZH = '符合§3.3：同一王族、同一国号、恢复君主制，中断{g}年。项羽前206年之改封仅数月，不计（§3.3a），与齐（S87）同。'
d.add_span(ZHAO, start=-208, end=-204, source=S16, certainty='probable',
           note_en='After a gap (' + str(-ZHAO_END) + '–208 BCE: conquered by Qin), Zhang Er and Chen Yu enthroned Zhao Xie, of the Zhao royal house, '
                   'at Xindu (208 BCE, first month; Shiji ch. 16). ' + RES.format(g=-ZHAO_END - 208)
                   + ' Ends 204 BCE (Han 3rd year, October 205 BCE in the Julian calendar), when Han Xin destroyed the Zhao army at Jingxing and killed Zhao Xie. '
                   'Wu Chen, a Chu general who called himself King of Zhao in 209 BCE and was killed within months, is recorded in exclusions.csv (I3).',
           note_zh='经中断（前' + str(-ZHAO_END) + '—前208年：为秦所灭）后，张耳、陈馀立赵王室后裔赵歇于信都（前208年端月；《史记》卷十六）。'
                   + RES_ZH.format(g=-ZHAO_END - 208) + '前204年（汉三年，儒略历前205年十月）韩信破赵军于井陉、杀赵歇而止。'
                   '楚将武臣前209年自立为赵王，数月而死，记入exclusions.csv（I3）。',
           phase={'name_en': 'Restored kingdom', 'name_zh': '复国时期', 'note_en': 'x', 'note_zh': 'x'})
d.add_span(WEI, start=-208, end=-205, source='enwiki;zhwiki;ctext;hanshu_ws', certainty='probable',
           note_en='After a gap (225–208 BCE: conquered by Qin), Wei Jiu, of the Wei royal house, was proclaimed King of Wei (209 BCE) and returned from '
                   'Chen to rule it (208 BCE, twelfth month; Shiji ch. 16): nominal start 209 BCE (I3 case note). ' + RES.format(g=17)
                   + ' Wei Jiu killed himself when Zhang Han took Linji (208 BCE); his brother Wei Bao retook more than twenty Wei cities with Chu troops '
                   'and was made king; Xiang Yu moved him to Pingyang as King of Western Wei (206 BCE). Ends 205 BCE, when Han Xin captured Wei Bao '
                   'and made Wei the Hedong commandery (Hanshu ch. 33).',
           note_zh='经中断（前225—前208年：为秦所灭）后，魏王族魏咎于前209年被立为魏王，前208年十二月自陈归国即位（《史记》卷十六）：名义起始前209年（I3案例）。'
                   + RES_ZH.format(g=17) + '前208年章邯破临济，魏咎自焚；其弟魏豹借楚兵复下魏二十余城而立为王；前206年项羽徙之于平阳为西魏王。'
                   '前205年韩信虏魏豹、以其地为河东郡而止（《汉书》卷三十三）。',
           phase={'name_en': 'Restored kingdom', 'name_zh': '复国时期', 'note_en': 'x', 'note_zh': 'x'})
if HAN2:
    nominal = (' Nominal start: 208 BCE, when Xiang Liang, on Zhang Liang\'s advice, made Han Cheng King of Han; the cities he took were '
               'retaken by Qin until he and Liu Bang took Yangzhai (207 BCE) (I3 case note S32).' if HAN2 == -207 else
               ' Han Cheng held no lasting territory until he and Liu Bang took Yangzhai (207 BCE).')
    nominal_zh = ('名义起始：前208年项梁从张良之议立韩成为韩王；其所得数城旋为秦所复取，至前207年与刘邦取阳翟（I3案例S32）。' if HAN2 == -207 else
                  '前207年与刘邦取阳翟以前，韩成未能长期据有领土。')
    d.add_span(HAN, start=HAN2, end=-206, source=S16, certainty='disputed',
               note_en='After a gap (230–' + str(-HAN2) + ' BCE: conquered by Qin), Han Cheng, of the Han royal house, ruled the restored kingdom of Han.'
                       + nominal + ' ' + RES.format(g=230 + HAN2).replace('Xiang Yu\'s reassignments of 206 BCE lasted months and are ignored (§3.3a), as for Qi (S87).', '')
                       + 'Ends 206 BCE: Xiang Yu kept Han Cheng with him, demoted him and had him killed, then made Zheng Chang King of Han (an appointee, I5 V1).',
               note_zh='经中断（前230—前' + str(-HAN2) + '年：为秦所灭）后，韩王族韩成统治复国之韩。' + nominal_zh
                       + RES_ZH.format(g=230 + HAN2).replace('项羽前206年之改封仅数月，不计（§3.3a），与齐（S87）同。', '')
                       + '前206年项羽留韩成不遣、贬而杀之，改立郑昌为韩王（受封者，I5 V1）而止。',
               phase={'name_en': 'Restored kingdom', 'name_zh': '复国时期', 'note_en': 'x', 'note_zh': 'x'})
else:
    d.set_span(HAN, 1, note_en=d.spans(HAN)[0]['note_en'] + ' Han Cheng, made King of Han by Xiang Liang (208 BCE), held Yangzhai only from 207 BCE '
               'until Xiang Yu detained and killed him (206 BCE): not about a year of territorial control (I3), so no second span.',
               note_zh=d.spans(HAN)[0]['note_zh'] + '韩成前208年为项梁所立，前207年始据阳翟，前206年即为项羽所拘杀：领土控制不足约一年（I3），不设第二存续区间。', source=S16)

# new polities (S86 C009, C030)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
ZS_PH = [
    P(-414, -406, 'Zhongshan at Gu', '都顾时期',
      'Short phase: the span before the Wei conquest. From Duke Wu\'s settlement at Gu (414 BCE) until Yue Yang of Wei took Zhongshan (406 BCE).',
      '短阶段：魏灭中山以前之存续区间。自中山武公居顾（前414年）起，至前406年魏将乐羊取中山。'),
    P(-381, -323, 'Restored at Lingshou', '复国于灵寿',
      'A span after a gap (§1a Ph2c). From Duke Huan\'s restoration (381 BCE), with the capital at Lingshou, to the royal title.',
      '中断后之存续区间（§1a Ph2c）。自中山桓公复国（前381年）、都灵寿起，至称王。'),
    P(-323, -309, 'Kingdom of Zhongshan', '中山王国',
      'From the mutual recognition of kings (323 BCE): King Cuo took cities from Yan (314 BCE) and from Zhao.',
      '自五国相王（前323年）起：中山王厝伐燕取城（前314年），又侵赵地。'),
    P(-309, -296, 'Zhao conquest', '赵灭中山',
      'From the accession of Qieci (309 BCE): Zhao attacked almost every year from 307 BCE until it annexed Zhongshan (296 BCE).',
      '自中山王𫲨𧊒即位（前309年）起：前307年起赵几乎连年进攻，至前296年灭中山。')]
ZS = d.add_polity(fields={'name_en': 'Zhongshan', 'name_zh': '中山', 'qualifier_en': 'state', 'qualifier_zh': '诸侯国', 'region_id': 'reg.east_asia',
                          'present_day_codes': 'CHN', 'founder_en': 'Duke Wu of Zhongshan', 'founder_zh': '中山武公', 'evidence_tier': 'A',
                          'enwiki': 'Zhongshan (state)',
                          'note_en': 'A state of the Baidi (White Di), often treated as the successor of Xianyu; on the Zhou filter list (I5 table, S04)',
                          'note_zh': '白狄所建之国，常被视为鲜虞之延续；列入周代筛选名单（I5表，S04）'},
                  spans=[{'start': -414, 'end': -406, 'certainty': 'probable', 'source': 'enwiki;zhwiki;ctext',
                          'note_en': 'Starts 414 BCE, when Duke Wu established the capital at Gu (Shiji, Zhao chronicle: "中山武公初立"); ends 406 BCE with the '
                                     'conquest by Wei under Yue Yang (enwiki: 407–406 BCE). Nominal start: 506 BCE, when a Jin minister first named Zhongshan '
                                     '(Zuozhuan); the earlier Xianyu (last named 489 BCE) is often treated as the same people. Evidence tier A (I4 v1.24): first '
                                     'contemporary record 414 BCE (the Shiji\'s copy of the Zhao court record); the inscribed bronzes of King Cuo (c. 310 BCE) '
                                     'are the state\'s own records. Only Wikipedia and Shiji extracts were read for this record.',
                          'note_zh': '前414年中山武公初立、居顾始（《史记·赵世家》：“中山武公初立”）；前406年为魏将乐羊所灭而止（英文维基作前407—前406年）。'
                                     '名义起始：前506年晋臣始称中山（《左传》）；此前之鲜虞（最后见于前489年）常被视为同一族群。证据等级A（I4 v1.24）：'
                                     '最早同时代记载为前414年（《史记》据赵国史记）；中山王厝铜器铭文（约前310年）为其本国记载。此记载仅据维基百科与《史记》摘录。'},
                         {'start': -381, 'end': -296, 'certainty': 'probable', 'source': 'enwiki;zhwiki',
                          'note_en': 'After a gap (406–381 BCE: conquered by Wei, which set its princes over the land), Duke Huan, the son of Duke Wu, restored '
                                     'Zhongshan and moved the capital to Lingshou; §3.3 holds: the same house and title, a gap of 25 years. Ends 296 BCE, '
                                     'when Zhao annexed Zhongshan and exiled its last king to Fushi; the king had fled to Qi once before (301 BCE).',
                          'note_zh': '经中断（前406—前381年：为魏所灭，魏以公子治其地）后，武公之子中山桓公复国，徙都灵寿；符合§3.3：同一家族、同一国号，'
                                     '中断25年。前296年赵灭中山、迁其末王于肤施而止；此前（前301年）中山王曾奔齐。'}],
                  phases=ZS_PH, ratings={'dur': 'C', 'area': 'D', 'pop': 'D', 'econ': 'C', 'mil': 'C', 'cult': 'C', 'tech': 'C', 'gov': 'C', 'soc': 'C'},
                  source='enwiki;zhwiki;ctext', reason_en='S86 C009: Zhongshan, on the Zhou filter list (I5 table), added with its Wei-occupation gap')
HGY_PH = [P(-209, -206, 'Kingdom of Han Guang', '韩广之燕',
            'The whole polity (§1a Ph5). From Han Guang\'s proclamation at Ji (209 BCE, ninth month) until Zang Tu, Xiang Yu\'s appointee, killed him (206 BCE).',
            '政权全期（§1a Ph5）。自韩广于蓟自立（前209年九月）起，至前206年为项羽所立之臧荼所杀。')]
HGY = d.add_polity(fields={'name_en': 'Yan', 'name_zh': '燕', 'qualifier_en': 'Han Guang', 'qualifier_zh': '韩广', 'region_id': 'reg.east_asia',
                           'present_day_codes': 'CHN', 'founder_en': 'Han Guang', 'founder_zh': '韩广', 'evidence_tier': 'A', 'enwiki': 'Han Guang',
                           'note_en': 'A kingdom of the anti-Qin rising, founded by a general, not the Yan royal house', 'note_zh': '反秦起事中所立之王国，建者为将领而非燕王族'},
                   spans=[{'start': -209, 'end': -206, 'certainty': 'probable', 'source': S16,
                           'note_en': 'Han Guang, a general sent by Wu Chen\'s Zhao to take the Yan lands, made himself King of Yan at Ji (209 BCE, ninth month; '
                                      'Shiji ch. 16) and refused Zhao\'s orders (I1). §3.3 criterion 1 fails (not the Yan royal house), so this is a new polity '
                                      '(restoration_of P00048), not a second span of Yan; I3 holds (about three years). Ends 206 BCE: Xiang Yu made him King of '
                                      'Liaodong and gave Yan to Zang Tu, who killed him when he refused to move (Zang Tu\'s Yan: exclusion X0029, I5 V1). '
                                      'Evidence tier A (I4 v1.24): first contemporary record 209 BCE (the Shiji\'s monthly table, ch. 16, compiled from the Han '
                                      'archives). Only Wikipedia and ctext extracts were read for this record.',
                           'note_zh': '韩广为武臣之赵所遣略燕地之将，前209年九月于蓟自立为燕王（《史记》卷十六），不受赵命（I1）。§3.3第1条不符（非燕王族），'
                                      '故为新政权（restoration_of P00048），非燕之第二存续区间；符合I3（约三年）。前206年项羽徙之为辽东王、以燕封臧荼，'
                                      '韩广不肯徙，为臧荼所杀而止（臧荼之燕：排除记录X0029，I5 V1）。证据等级A（I4 v1.24）：最早同时代记载为前209年'
                                      '（《史记·秦楚之际月表》，据汉廷档案编成）。此记载仅据维基百科与ctext摘录。'}],
                   phases=HGY_PH, ratings={'dur': 'D', 'area': 'C', 'pop': 'D', 'econ': 'C', 'mil': 'C', 'cult': 'C', 'tech': 'C', 'gov': 'C', 'soc': 'C'},
                   source=S16, reason_en='S86 C030: Han Guang\'s Yan, restored by a general (§3.3 criterion 1 fails), a new polity of about three years')
d.add_exclusion(name_en='Zhao (Wu Chen)', name_zh='赵（武臣）', start=-209, end=-208, region_id='reg.east_asia', outcome='i3', related_polity_id=ZHAO,
                reason_en='Wu Chen, a general of Chen Sheng\'s Chu, made himself King of Zhao at Handan (209 BCE, eighth month) and was killed by his '
                          'general Li Liang three months later (208 BCE, eleventh month; Shiji ch. 16): not about a year of rule, and not the Zhao royal house (S90)',
                reason_zh='陈胜部将武臣前209年八月于邯郸自立为赵王，三月后（前208年十一月）为部将李良所杀（《史记》卷十六）：统治不足约一年，且非赵王族（S90）',
                source=S16)

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
YAN_PH = [
    P(-1044, -664, 'Western Zhou fief and early Yan', '西周封国与燕国前期',
      'Long phase: before 664 BCE little more than the ruler list is known. From the enfeoffment of the Duke of Shao, whose son ruled at Liulihe '
      '(c. 1044 BCE); dated rulers from Marquis Hui (864 BCE).',
      '长阶段：前664年以前所知几乎仅有君主世系。自召公受封、其子就封琉璃河（约前1044年）起；自燕惠侯（前864年）起君主有纪年。'),
    P(-664, -539, 'From the Shanrong war', '山戎之役以后',
      'From the Shanrong invasion (664 BCE), when Duke Huan of Qi relieved Yan and gave it the lands he crossed; Yan moved its seat to Ji.',
      '自山戎侵燕（前664年）、齐桓公救燕并以所至之地予燕起；燕徙都蓟。'),
    P(-539, -414, 'Late Spring and Autumn period', '春秋晚期',
      'Long phase: no change of house, government or a third of the territory is datable. From the flight of Duke Hui to Qi (539 BCE), '
      'driven out by his ministers.',
      '长阶段：王室、政体与三分之一以上疆域均无可确定年代之变化。自燕惠公为诸大夫所逐、奔齐（前539年）起。'),
    P(-414, -323, 'Early Warring States period', '战国前期',
      'From the accession of Duke Jian (414 BCE) to the royal title: a northern power on the edge of the Zhou world.',
      '自燕简公即位（前414年）起至称王：处于周世界北缘之强国。'),
    P(-323, -314, 'Kingdom of Yan to the Zizhi crisis', '燕王国至子之之乱',
      'Short phase: the span ends in 314 BCE. From the mutual recognition of kings (323 BCE): King Kuai handed the state to his minister Zizhi (316 BCE); '
      'civil war followed and Qi overran Yan (314 BCE).',
      '短阶段：存续区间止于前314年。自五国相王（前323年）起：燕王哙让国于相子之（前316年），继以内乱，前314年齐破燕。'),
    P(-311, -279, 'Reign of King Zhao', '燕昭王时期',
      'A span after a gap (§1a Ph2c). From the enthronement of King Zhao (311 BCE): Yue Yi led the allies into Qi (284 BCE) and Qin Kai drove the '
      'Donghu back, opening Liaodong.',
      '中断后之存续区间（§1a Ph2c）。自燕昭王即位（前311年）起：乐毅率诸国伐齐（前284年），秦开却东胡，开辽东。'),
    P(-278, -226, 'From the accession of King Hui', '燕惠王以后',
      'From the accession of King Hui (278 BCE), who recalled Yue Yi, after which Tian Dan retook Qi; to the fall of Ji to Qin (226 BCE).',
      '自燕惠王即位（前278年）召回乐毅、田单复齐起，至前226年秦破蓟。'),
    P(-226, -222, 'Liaodong remnant', '辽东残余',
      'Short phase: the final remainder (§1a Ph2e). From the fall of Ji (226 BCE), when King Xi fled to Liaodong, until Qin captured him (222 BCE).',
      '短阶段：最终残余（§1a Ph2e）。自蓟陷落、燕王喜奔辽东（前226年）起，至前222年为秦所俘。')]
PH[YAN] = d.rephase(YAN, YAN_PH, source=W)
PH[ZHENG] = d.rephase(ZHENG, [
    P(-806, -770, 'Western Zhou fief', '西周封国时期',
      'From the enfeoffment of You, brother of King Xuan, at Zheng in the royal domain (806 BCE); he died with King You when the Quanrong sacked Haojing (771 BCE).',
      '自周宣王之弟友受封于王畿之郑（前806年）起；前771年犬戎破镐京，与周幽王同死。'),
    P(-770, -701, 'From the move east', '东迁以后',
      'From the accession of Duke Wu (770 BCE), who moved Zheng east and took the lands of Kuai and Eastern Guo; Duke Zhuang defeated the king at Xuge (707 BCE).',
      '自郑武公即位（前770年）东迁、取郐与东虢之地起；郑庄公于繻葛败周王（前707年）。'),
    P(-701, -679, 'Succession wars', '继嗣之争',
      'From the death of Duke Zhuang (701 BCE): Duke Zhao, Duke Li, Ziwei and Ziying fought for the throne until Duke Li\'s return (679 BCE).',
      '自郑庄公卒（前701年）起：昭公、厉公、子亹、子婴相争，至前679年厉公复位。'),
    P(-679, -543, 'Between Jin and Chu', '晋楚之间',
      'From Duke Li\'s return (679 BCE): Zheng, in the middle of the central plain, was fought over by Jin and Chu.',
      '自郑厉公复位（前679年）起：郑居中原之中，为晋楚所争。'),
    P(-543, -423, 'From Zichan\'s government', '子产执政以后',
      'From Zichan\'s appointment as chief minister (543 BCE): land and tax reforms, the code cast in bronze (536 BCE), and a long peace between the great powers.',
      '自子产执政（前543年）起：田制与赋税改革，铸刑书（前536年），大国之间长期相安。'),
    P(-423, -375, 'Wars with Han', '与韩交战',
      'From Han\'s killing of Duke You (423 BCE) until Han annexed Zheng (375 BCE).',
      '自韩杀郑幽公（前423年）起，至前375年为韩所灭。')], source=W)
PH[WU] = d.rephase(WU, [
    P(-585, -515, 'From the royal title of Shoumeng', '寿梦称王以后',
      'From the accession of Shoumeng (585 BCE), who took the title king and, with Jin\'s help, turned against Chu (584 BCE).',
      '自寿梦即位称王（前585年）、得晋之助叛楚（前584年）起。'),
    P(-515, -496, 'Reign of Helü', '吴王阖闾时期',
      'From Prince Guang\'s seizure of the throne (515 BCE): Wu Zixu built the new capital, and Wu took the Chu capital after Boju (506 BCE).',
      '自公子光夺位（前515年）起：伍子胥营建新都，柏举之战（前506年）后吴入楚都。'),
    P(-496, -473, 'Reign of Fuchai', '吴王夫差时期',
      'From the accession of Fuchai (496 BCE) after Helü\'s death at Zuili: Wu forced Yue to submit (494 BCE), beat Qi at Ailing (484 BCE), and fell to Yue (473 BCE).',
      '自阖闾伤死于槜李、夫差即位（前496年）起：吴迫越臣服（前494年），艾陵败齐（前484年），前473年为越所灭。')], source=W)
YUE_PH = [
    P(-538, -496, 'Yue under Yunchang', '允常时期',
      'From the first record of Yunchang (c. 538 BCE): Yue allied with Chu against Wu and fought Helü.',
      '自允常始见记载（约前538年）起：越联楚攻吴，与阖闾交战。'),
    P(-496, -473, 'Reign of Goujian: the war with Wu', '勾践与吴之战',
      'From the accession of Goujian (496 BCE): victory at Zuili, defeat and submission to Wu (494 BCE), recovery, and the conquest of Wu (473 BCE).',
      '自勾践即位（前496年）起：槜李之胜，败而臣服于吴（前494年），复兴，前473年灭吴。'),
    P(-473, -379, 'Yue at Langya', '都琅琊时期',
      'From the conquest of Wu (473 BCE): Goujian led the states and moved the capital north to Langya (468 BCE); Yue joined the Jin states against Qi (404 BCE).',
      '自灭吴（前473年）起：勾践为诸侯之长，徙都琅琊（前468年）；前404年越从三晋伐齐。'),
    P(-379, YUE_END, 'Yue at Wu', '都吴时期',
      'From the return of the capital to Wu (379 BCE): murders of King Yi (376 BCE) and his successors, then King Wujiang\'s defeat by Chu.',
      '自还都于吴（前379年）起：越王翳被弑（前376年），继位者相继被杀，后越王无彊败于楚。')]
if SW['D3'] == 'b':
    YUE_PH[3]['note_en'] = YUE_PH[3]['note_en'].replace('then King Wujiang\'s defeat by Chu.', 'King Wujiang\'s defeat by Chu (333 BCE), and the remnant to 306 BCE.')
    YUE_PH[3]['note_zh'] = YUE_PH[3]['note_zh'].replace('后越王无彊败于楚。', '越王无彊败于楚（前333年），残余至前306年。')
PH[YUE] = d.rephase(YUE, YUE_PH, source=W)
HAN_PH = [
    P(-403, -375, 'Han at Yangzhai', '都阳翟时期',
      'From the recognition of Han as a state (403 BCE), with its capital at Yangzhai, until the conquest of Zheng (375 BCE).',
      '自韩受封为诸侯（前403年）、都阳翟起，至灭郑（前375年）。'),
    P(-375, -323, 'From the conquest of Zheng', '灭郑以后',
      'From the conquest of Zheng and the move to Xinzheng (375 BCE): Shen Buhai\'s administrative reforms under Marquis Xi (351–337 BCE).',
      '自灭郑、徙都新郑（前375年）起：韩厘侯（昭侯）用申不害改革吏治（前351—前337年）。'),
    P(-323, -262, 'Kingdom of Han', '韩王国',
      'From the mutual recognition of kings (323 BCE): Han lost ground to Qin, at Yique (293 BCE) among others.',
      '自五国相王（前323年）起：韩屡失地于秦，伊阙之战（前293年）等。'),
    P(-262, -230, 'From the loss of Shangdang', '失上党以后',
      'From the loss of Shangdang (262 BCE), whose governor gave it to Zhao, bringing on Changping; to Qin\'s conquest (230 BCE).',
      '自上党郡守以其地降赵（前262年）、引发长平之战起，至前230年为秦所灭。')]
if HAN2:
    HAN_PH.append(P(HAN2, -206, 'Restored kingdom', '复国时期',
                    'Short phase: a span after a gap (§1a Ph2c). Han Cheng, with Zhang Liang as chancellor, held Yangzhai until Xiang Yu took him east and killed him (206 BCE).',
                    '短阶段：中断后之存续区间（§1a Ph2c）。韩成以张良为司徒，据阳翟，至前206年为项羽挟持东去并杀害。'))
PH[HAN] = d.rephase(HAN, HAN_PH, source=W)
ZHAO_PH = [
    P(-403, -386, 'Zhao at Zhongmou', '都中牟时期',
      'From the recognition of Zhao as a state (403 BCE), with its capital at Zhongmou, until the move to Handan (386 BCE).',
      '自赵受封为诸侯（前403年）、都中牟起，至徙都邯郸（前386年）。'),
    P(-386, -325, 'From the move to Handan', '徙都邯郸以后',
      'From the move to Handan (386 BCE): wars with Wei, which held Handan in 354–352 BCE after Guiling.',
      '自徙都邯郸（前386年）起：与魏交战，桂陵之战后魏据邯郸（前354—前352年）。'),
    P(-325, -299, 'Reign of King Wuling', '赵武灵王时期',
      'From the accession of King Wuling (325 BCE): the adoption of nomad dress and mounted archery (307 BCE) and the conquest of Zhongshan.',
      '自赵武灵王即位（前325年）起：胡服骑射（前307年），攻灭中山。'),
    P(-298, -260, 'From the abdication of King Wuling', '武灵王传位以后',
      'From the first year of King Huiwen (298 BCE), after King Wuling\'s abdication (299 BCE): the Shaqiu coup (295 BCE), Lin Xiangru and Lian Po, until Changping.',
      '自武灵王传位（前299年）后惠文王元年（前298年）起：沙丘之乱（前295年），蔺相如、廉颇，至长平之战。'),
    P(-260, -228, 'From the Battle of Changping', '长平之战以后',
      'From the defeat at Changping (260 BCE): the siege of Handan (259–257 BCE) and Li Mu\'s victories, until Qin took Handan (228 BCE).',
      '自长平之败（前260年）起：邯郸之围（前259—前257年），李牧屡胜，至前228年秦破邯郸。')]
if SW['D1'] == 'a':
    ZHAO_PH.append(P(-228, -222, 'Kingdom of Dai', '代王时期',
                     'Short phase: the final remainder (§1a Ph2e). From the fall of Handan (228 BCE), when Prince Jia took the title King of Dai, until Qin captured him (222 BCE).',
                     '短阶段：最终残余（§1a Ph2e）。自邯郸陷落、公子嘉称代王（前228年）起，至前222年为秦所俘。'))
ZHAO_PH.append(P(-208, -204, 'Restored kingdom', '复国时期',
                 'Short phase: a span after a gap (§1a Ph2c). Zhao Xie reigned at Xindu, was besieged at Julu (207 BCE), was moved to Dai by Xiang Yu and restored by Chen Yu, '
                 'until Han Xin destroyed his army at Jingxing (204 BCE).',
                 '短阶段：中断后之存续区间（§1a Ph2c）。赵歇都信都，被围于巨鹿（前207年），为项羽徙于代、由陈馀复立，至前204年韩信破之于井陉。'))
PH[ZHAO] = d.rephase(ZHAO, ZHAO_PH, source=W)
PH[WEI] = d.rephase(WEI, [
    P(-403, -369, 'Marquisate of Wei', '魏侯时期',
      'From the recognition of Wei as a state (403 BCE): Marquis Wen and Marquis Wu ruled from Anyi with Li Kui, Ximen Bao and Wu Qi.',
      '自魏受封为诸侯（前403年）起：魏文侯、武侯都安邑，任用李悝、西门豹、吴起。'),
    P(-369, -342, 'From the accession of King Hui', '魏惠王以后',
      'From the accession of King Hui (369 BCE): the move to Daliang (361 BCE), the royal title (344 BCE), and defeats by Qi at Guiling and Maling (342 BCE).',
      '自魏惠王即位（前369年）起：徙都大梁（前361年），称王（前344年），桂陵、马陵（前342年）两败于齐。'),
    P(-342, -293, 'From the Battle of Maling', '马陵之战以后',
      'From the defeat at Maling (342 BCE): the loss of the lands west of the Yellow River to Qin, until Yique.',
      '自马陵之败（前342年）起：河西之地失于秦，至伊阙之战。'),
    P(-293, -225, 'From the Battle of Yique', '伊阙之战以后',
      'From the defeat at Yique (293 BCE): Qin took Wei\'s lands piece by piece; Lord Xinling relieved Handan (257 BCE); Qin flooded Daliang (225 BCE).',
      '自伊阙之败（前293年）起：秦蚕食魏地；信陵君救邯郸（前257年）；前225年秦引河水灌大梁。'),
    P(-208, -205, 'Restored kingdom', '复国时期',
      'Short phase: a span after a gap (§1a Ph2c). Wei Jiu, then his brother Wei Bao, King of Western Wei at Pingyang from 206 BCE, until Han Xin captured Wei Bao (205 BCE).',
      '短阶段：中断后之存续区间（§1a Ph2c）。魏咎，继以其弟魏豹（前206年起为西魏王，都平阳），至前205年韩信虏魏豹。')], source=W)
PH[ZS] = [p['phase_id'] for p in sorted(d.phases(ZS), key=lambda p: int(p['start']))]
PH[HGY] = [p['phase_id'] for p in d.phases(HGY)]

# ------------------------------------------------------------------ 4. RULERS: enwiki lists; Shiji (ch. 14 841/806 rows, ch. 34, ch. 16) as checks
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', W), **f)
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src=W):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
PRE841 = ('Years counted back from 841 BCE by the Shiji\'s reign lengths', '年代据《史记》在位年数自前841年上推')
Y34 = 'enwiki;zhwiki;shiji34_ws'

# --- Yan: Shiji ch. 34 reign lengths and the 841 row (Marquis Hui's 24th year); enwiki styles the rulers duke from Duke Zhuang;
#     for 492-362 BCE enwiki follows the corrected (Bamboo Annals) chronology, the Shiji's years go in notes (as Wey, S89 D3)
YAN_Y = {'R000801': (-864, -827), 'R000802': (-826, -791), 'R000803': (-790, -767), 'R000804': (-766, -765), 'R000805': (-764, -729),
         'R000806': (-728, -711), 'R000807': (-710, -698), 'R000808': (-697, -691)}
for rid, (s_, e_) in YAN_Y.items():
    f = {'start': s_, 'end': e_, 'title_id': 'title.marquis', 'source': Y34 if rid != 'R000801' else 'enwiki;zhwiki;ctext;shiji34_ws'}
    if rid == 'R000801':
        f.update(certainty='probable', note_en=PRE841[0] + '; preceded by the marquises named on Western Zhou bronzes (Ke, Zhi, Xian, He and others) '
                 'and by nine generations after the Duke of Shao that the Shiji leaves unnamed, none with a dated reign (A.2)',
                 note_zh=PRE841[1] + '；其前有西周铜器所见燕侯（克、旨、宪、和等）及《史记》所称召公以下九世，均无在位年代（A.2）')
    R(rid, **f)
d.rename_ruler('R000805', name_en='Marquis Zheng of Yan', name_zh='燕郑侯', alt_name_en='', alt_name_zh='', source=W,
               reason='Zheng 郑 is the posthumous name, not a personal name; no personal name is recorded')
DUKES = {'R000809': (-690, -658, 'Zhuang'), 'R000810': (-657, -618, 'Xiang'), 'R000811': (-617, -602, 'Huan'), 'R000812': (-601, -587, 'Xuan'),
         'R000813': (-586, -574, 'Zhao'), 'R000814': (-573, -555, 'Wu'), 'R000815': (-554, -549, 'Wen'), 'R000816': (-548, -545, 'Yi'),
         'R000818': (-535, -529, 'Dao'), 'R000819': (-528, -524, 'Gong'), 'R000820': (-523, -505, 'Ping'), 'R000821': (-504, -493, 'Jian'),
         'R000824': (-438, -415, 'Min'), 'R000826': (-369, -362, 'Huan'), 'R000827': (-361, -333, 'Wen')}
for rid, (s_, e_, nm) in DUKES.items():
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    if r['name_en'].startswith('Count '):
        d.rename_ruler(rid, name_en=f'Duke {nm} of Yan', source=W, reason='enwiki styles the rulers of Yan duke from Duke Zhuang')
    R(rid, start=s_, end=e_, title_id='title.duke', source=Y34)
for rid in ('R000817', 'R000822', 'R000823', 'R000825'):
    R(rid, title_id='title.duke', source=Y34)
R('R000817', start=-544, end=-536)
note('R000817', 'Fled to Qi in his 6th year (539 BCE), driven out by his ministers (Shiji ch. 34; Zuozhuan)', '六年（前539年）为诸大夫所逐，奔齐（《史记》卷三十四；《左传》）', src=Y34)
R('R000822', start=-492, end=-455, certainty='disputed')
note('R000822', 'Corrected chronology (enwiki); the Shiji places Duke Xian (28 years, 492–465 BCE) before him and gives him 464–450 BCE',
     '订正纪年（英文维基）；《史记》于其前列燕献公（28年，前492—前465年），孝公为前464—前450年', src=Y34)
R('R000823', start=-454, end=-439, certainty='disputed')
note('R000823', 'Shiji: 449–434 BCE', '《史记》：前449—前434年', src=Y34)
R('R000824', certainty='disputed')
note('R000824', 'Shiji: 433–403 BCE', '《史记》：前433—前403年', src=Y34)
R('R000825', start=-414, end=-370, certainty='disputed')
note('R000825', 'Corrected chronology (enwiki, after the Bamboo Annals); called Duke Li 釐公 in the Shiji, 402–373 BCE', '订正纪年（英文维基，据《竹书纪年》）；《史记》作燕釐公，前402—前373年', src=Y34)
R('R000826', certainty='disputed')
note('R000826', 'Shiji: 372–362 BCE', '《史记》：前372—前362年', src=Y34)
R('R000828', title_id='title.duke', start=-332, end=-323, source=Y34)
d.rename_ruler('R000828', name_en='Duke Yi of Yan', name_zh='燕易公', alt_name_en='King Yi of Yan', alt_name_zh='燕易王', source=W, reason='ruler of Yan before the royal title')
note('R000828', 'Duke until he took the title king in his 10th year (323 BCE; Shiji ch. 34: "十年，燕君为王")', '十年（前323年）称王以前为公（《史记》卷三十四：“十年，燕君为王”）', src=Y34)
add(YAN, 'King Yi of Yan', '燕易王', -323, -321, nen='As king, from 323 BCE', nzh='前323年称王以后', src=Y34)
R('R000829', start=-320, end=-316, certainty='disputed', source=Y34)
note('R000829', 'Handed the state to Zizhi (316 BCE; the Shiji\'s chronology puts it in 318 BCE); killed in the civil war (314 BCE)',
     '让国于子之（前316年；《史记》纪年作前318年）；前314年死于内乱', src=Y34)
R('R000830', start=-316, end=-314, certainty='disputed', source=Y34)
note('R000830', 'Minister who ruled as king after Kuai\'s abdication; killed when Qi took Yan (314 BCE)', '燕王哙禅让后称王之相；前314年齐破燕时被杀', src=Y34)
R('R000831', source=Y34)
note('R000831', 'Enthroned after Qi\'s withdrawal ("於破燕之後即位", Shiji ch. 34); enwiki counts his reign from 312 BCE', '齐军退后即位（《史记》卷三十四：“於破燕之后即位”）；英文维基自前312年起计', src=Y34)
R('R000832', start=-278, end=-272, source=Y34)
for rid in ('R000833', 'R000834'):
    R(rid, source=Y34)
R('R000835', source=Y34)
note('R000835', 'Fled to Liaodong in his 29th year (226 BCE) and was captured there in his 33rd (222 BCE; Shiji ch. 34)', '二十九年（前226年）徙居辽东，三十三年（前222年）被俘（《史记》卷三十四）', src=Y34)

# --- Zheng: enwiki table; dukes; Shiji ch. 14 (806 row: "郑桓公友元年始封")
for n in range(1210, 1235):
    rid = f'R{n:06d}'
    R(rid, title_id='title.duke', source='enwiki;zhwiki;shiji_ws' if rid == 'R001210' else W)
R('R001224', start=-584, end=-581)
note('R001224', 'Detained in Jin (581 BCE); Zheng enthroned Prince Xu, then his son Kunwan, before he returned', '前581年被晋扣留；郑先立公子繻，再立其子髡顽，后成公复位')
add(ZHENG, 'Xu', '繻', -581, -581, title='title.duke', alt_en='Prince Xu of Zheng', alt_zh='公子繻', nen='Enthroned while Duke Cheng was held in Jin; killed within the year',
    nzh='成公为晋所执时被立；当年被杀')
add(ZHENG, 'Yun', '恽', -581, -581, title='title.duke', alt_en='Duke Xi of Zheng', alt_zh='郑僖公', nen='First reign, as heir, while Duke Cheng was held in Jin; also called Kunwan 髡顽',
    nzh='成公为晋所执时以太子身份初次在位；又名髡顽')
add(ZHENG, 'Gun', '睔', -581, -571, title='title.duke', alt_en='Duke Cheng of Zheng', alt_zh='郑成公', nen='Second reign, after his return from Jin', nzh='自晋归国后复位')
d.rename_ruler('R001225', name_en='Yun', name_zh='恽', source=W, reason='Duke Xi of Zheng: personal name 恽 (enwiki); also called Kunwan 髡顽')
note('R001225', 'Second reign; also called Kunwan 髡顽', '复位；又名髡顽')
d.rename_ruler('R001233', alt_name_zh='郑繻公', source=W, reason='Duke Xu of Zheng: 繻 (the stored character was a variant form)')
note('R001234', 'Killed when Han annexed Zheng (375 BCE)', '前375年韩灭郑时被杀')

# --- Wu: enwiki ("King of Wu" list; the Zuozhuan chronology for Yuji and Yumei); kings; Wu rulers had no posthumous names
for n in range(409, 417):
    R(f'R{n:06d}', title_id='title.king_wang', source=W)
d.rename_ruler('R000411', name_en='Yuji', name_zh='余祭', source=W, reason='enwiki spelling (祭 read jì)')
note('R000411', 'Killed by a Yue captive (544 BCE, Zuozhuan); the Shiji gives him 17 years (547–531 BCE)', '为越俘所杀（前544年，《左传》）；《史记》作在位17年（前547—前531年）')
R('R000411', certainty='disputed')
d.rename_ruler('R000412', name_en='Yumei', name_zh='余昧', source=W, reason='enwiki spelling')
note('R000412', 'The Shiji gives 530–527 BCE', '《史记》作前530—前527年')
R('R000412', certainty='disputed')
note('R000413', 'Also called Zhouyu 州于 (Zuozhuan); assassinated by Zhuan Zhu for Prince Guang (515 BCE)', '又名州于（《左传》）；前515年为专诸所刺，公子光主使')
d.rename_ruler('R000414', name_en='Guang', name_zh='光', alt_name_en='King Helü of Wu', alt_name_zh='吴王阖闾', source=W,
               reason='Sinosphere rule (A.5): the personal name Guang is the main name and the well-known designation King Helü the alternative, '
                      'as Liu Che / Emperor Wu of Han (Xuhui, S90)')
note('R000414', 'Took the throne in 515 BCE by having King Liao killed; reigned from 514 BCE', '前515年刺杀王僚夺位；自前514年起计其在位')
R('R000415', role='rival_claimant', certainty='probable')
d.rename_ruler('R000415', name_en='Fugai', name_zh='夫概', source=W, reason='enwiki spelling')
note('R000415', 'Helü\'s younger brother; proclaimed himself king while Helü was in Chu (505 BCE) and fled to Chu when defeated', '阖闾之弟；前505年阖闾在楚时自立为王，兵败奔楚')
note('R000416', 'Killed himself when Yue took Gusu (473 BCE)', '前473年越破姑苏，自杀')

# --- Yue: enwiki family tree (the Bamboo Annals chronology); Yunchang is styled marquis (越侯), Goujian the first king
R('R000398', title_id='title.marquis', source=W, start_precision='circa', certainty='disputed')
d.rename_ruler('R000398', name_en='Yunchang', source=W, reason='enwiki spelling')
note('R000398', 'Styled marquis (越侯) in enwiki\'s tree, king in later texts; the son of Futan (565–538 BCE), whose line before him is genealogy only (S49)',
     '英文维基世系作越侯，后世文献称王；夫谭（前565—前538年）之子，其前世系仅见谱牒（S49）')
YUE_R = [('R000399', 'Goujian', '句践', -496, -465, ''), ('R000400', 'Luying', '鹿郢', -464, -459, 'Shiyu 鼫与 in the Shiji'),
         ('R000401', 'Bushou', '不寿', -458, -449, ''), ('R000402', 'Zhugou', '朱句', -448, -412, 'Weng 翁 in the Shiji'),
         ('R000403', 'Yi', '翳', -411, -376, 'Killed by his son Zhujiu (376 BCE)'), ('R000404', 'Zhujiu', '诸咎', -376, -376, 'Killed his father and was killed the same year'),
         ('R000405', 'Cuozhi', '错枝', -375, -375, 'Fu Cuozhi 孚错枝 in the Bamboo Annals; driven out the same year'),
         ('R000406', 'Wuyu', '无余', -374, -365, 'Chu Wuyu 初无余之 in the Bamboo Annals; the Shiji names Zhihou 之侯'),
         ('R000407', 'Wuzhuan', '无颛', -364, -357, ''), ('R000408', 'Wujiang', '无彊', -356, YUE_END if SW['D3'] == 'b' else -333, 'Killed by Chu (333 BCE)')]
YUE_ZH = {'R000400': '《史记》作鼫与', 'R000402': '《史记》作翁', 'R000403': '前376年为其子诸咎所弑', 'R000404': '弑父，当年被杀',
          'R000405': '《竹书纪年》作孚错枝；当年被逐', 'R000406': '《竹书纪年》作初无余之；《史记》作之侯', 'R000408': '前333年为楚所杀'}
for rid, en, zh, s_, e_, nen in YUE_R:
    d.rename_ruler(rid, name_en=en, name_zh=zh, source=W, reason='enwiki spelling (pinyin written as one word)')
    R(rid, start=s_, end=-333 if rid == 'R000408' else e_, title_id='title.king_wang', certainty='' if rid == 'R000399' else 'disputed')
    if nen:
        note(rid, nen, YUE_ZH[rid])
note('R000399', 'enwiki: 496–465 BCE (his father died in 497 BCE)', '英文维基：前496—前465年（其父卒于前497年）')
# A.5 (Xuhui, S90): every Wu and Yue king also carries the conventional designation (King X of Wu / 吴王X) as the alternative name,
# as King Zhuang of Chu or Emperor Wu of Han; Wu and Yue kings had no posthumous names, so the designation repeats the personal name
for rid, st, en, zh in [('R000409', 'Wu', 'Shoumeng', '寿梦'), ('R000410', 'Wu', 'Zhufan', '诸樊'), ('R000411', 'Wu', 'Yuji', '余祭'),
                        ('R000412', 'Wu', 'Yumei', '余昧'), ('R000413', 'Wu', 'Liao', '僚'), ('R000416', 'Wu', 'Fuchai', '夫差'),
                        ('R000399', 'Yue', 'Goujian', '句践'), ('R000400', 'Yue', 'Luying', '鹿郢'), ('R000401', 'Yue', 'Bushou', '不寿'),
                        ('R000402', 'Yue', 'Zhugou', '朱句'), ('R000403', 'Yue', 'Yi', '翳'), ('R000404', 'Yue', 'Zhujiu', '诸咎'),
                        ('R000405', 'Yue', 'Cuozhi', '错枝'), ('R000406', 'Yue', 'Wuyu', '无余'), ('R000407', 'Yue', 'Wuzhuan', '无颛'),
                        ('R000408', 'Yue', 'Wujiang', '无彊')]:
    d.rename_ruler(rid, alt_name_en=f'King {en} of {st}', alt_name_zh=('吴王' if st == 'Wu' else '越王') + zh, source=W,
                   reason='A.5: conventional designation as the alternative name (Xuhui, S90)')
d.rename_ruler('R000398', alt_name_en='Marquis Yunchang of Yue', alt_name_zh='越侯允常', source=W, reason='A.5: conventional designation (enwiki tree)')

# --- Han: enwiki table (marquess, king from 323 BCE)
for n in range(2499, 2510):
    R(f'R{n:06d}', source=W)
note('R002499', 'Head of the Han lineage from 408 BCE; marquis from 403 BCE', '自前408年为韩氏宗主；前403年起为侯')
d.rename_ruler('R002503', alt_name_en='Marquis Gong of Han', alt_name_zh='韩共侯', source=W, reason='enwiki: Marquess Gong (also called Zhuang 庄侯 or Yi 懿侯)')
note('R002503', 'Also called Marquis Zhuang 庄侯 or Marquis Yi 懿侯', '又称韩庄侯、韩懿侯')
d.rename_ruler('R002504', alt_name_en='Marquis Xi of Han', alt_name_zh='韩厘侯', source=W, reason='enwiki: Marquess Xi (also called Zhao 昭侯)')
note('R002504', 'Also called Marquis Zhao 昭侯; employed Shen Buhai (351–337 BCE)', '又称韩昭侯；任用申不害（前351—前337年）')
R('R002505', title_id='title.marquis', start=-332, end=-323)
d.rename_ruler('R002505', name_en='Marquis Wei of Han', name_zh='韩威侯', alt_name_en='King Xuanhui of Han', alt_name_zh='韩宣惠王', source=W,
               reason='enwiki: Marquess Wei before 323 BCE')
add(HAN, 'King Xuanhui of Han', '韩宣惠王', -323, -312, nen='As king, from 323 BCE; personal name unknown', nzh='前323年称王以后；名不详')
if HAN2:
    add(HAN, 'Cheng', '成', HAN2, -206, alt_en='Cheng, King of Han', alt_zh='韩王成', src=S16,
        nen=('Proclaimed king by Xiang Liang (208 BCE); held Yangzhai from 207 BCE; ' if HAN2 == -207 else '') + 'killed by Xiang Yu (206 BCE)',
        nzh=('前208年为项梁所立；前207年起据阳翟；' if HAN2 == -207 else '') + '前206年为项羽所杀')

# --- Zhao: enwiki infobox and articles
for n in range(2510, 2520):
    R(f'R{n:06d}', source=W)
R('R002511', title_id='title.duke', certainty='probable')
d.rename_ruler('R002511', name_en='Duke Wu of Zhao', name_zh='赵武公', source=W, reason='enwiki: Duke Wu, Marquis Lie\'s younger brother, ruled while Marquis Jing was a minor')
note('R002511', 'The Shiji has Marquis Lie reign to 387 BCE and does not count him', '《史记》作赵烈侯在位至前387年，不计此君')
note('R002513', 'Moved the capital from Zhongmou to Handan (386 BCE)', '徙都邯郸（前386年）')
note('R002515', 'Called himself lord (君) rather than king at first (Shiji); enwiki styles him king', '初自称“君”而不称王（《史记》）；英文维基称王')
d.rename_ruler('R002519', alt_name_en='King Youmiu of Zhao', alt_name_zh='赵幽缪王', source=W, reason='enwiki spelling Youmiu')
note('R002519', 'Captured when Qin took Handan (228 BCE)', '前228年秦破邯郸时被俘')
if SW['D1'] == 'a':
    add(ZHAO, 'Jia', '嘉', -228, -222, alt_en='King Jia of Dai', alt_zh='代王嘉', src='enwiki;archontology',
        nen='Half-brother of King Youmiu; proclaimed king at Dai after the fall of Handan; captured by Qin (222 BCE)', nzh='赵幽缪王之兄；邯郸陷落后于代称王；前222年为秦所俘')
add(ZHAO, 'Xie', '歇', -208, -204, alt_en='Zhao Xie', alt_zh='赵歇', src=S16,
    nen='Enthroned by Zhang Er and Chen Yu (208 BCE); King of Dai by Xiang Yu\'s assignment (206–205 BCE), restored to Zhao by Chen Yu; killed after Jingxing (204 BCE)',
    nzh='前208年为张耳、陈馀所立；前206—前205年被项羽改封代王，陈馀复立为赵王；井陉之战后被杀（前204年）')

# --- Wei: enwiki list and the King Hui article (marquess 369–344, king 344–319)
for n in range(2520, 2528):
    R(f'R{n:06d}', source=W)
note('R002520', 'Head of the Wei lineage from 445 BCE; marquis from 403 BCE', '自前445年为魏氏宗主；前403年起为侯')
R('R002522', title_id='title.marquis', start=-369, end=-344)
d.rename_ruler('R002522', alt_name_en='King Hui of Wei', alt_name_zh='魏惠王', source=W, reason='marquis until 344 BCE (enwiki)')
note('R002522', 'Marquis until he took the title king (344 BCE; the Shiji has 334 BCE at Xuzhou)', '前344年称王以前为侯（《史记》作前334年徐州相王）')
add(WEI, 'Ying', '罃', -344, -319, alt_en='King Hui of Wei', alt_zh='魏惠王', nen='As king, from 344 BCE; the Shiji has him die in 335 BCE and adds a King Ai (not generally accepted)',
    nzh='前344年称王以后；《史记》作卒于前335年，并多列一魏哀王（一般不取）')
d.rename_ruler('R002524', name_en='Chi', source=W, reason='遫 is read chì (enwiki: Chi)')
note('R002526', 'Personal name also given as Zeng 增', '名又作增')
note('R002527', 'Surrendered when Qin flooded Daliang (225 BCE)', '前225年秦水灌大梁，出降')
add(WEI, 'Jiu', '咎', -208, -208, alt_en='Wei Jiu', alt_zh='魏咎', src='enwiki;zhwiki;ctext;hanshu_ws',
    nen='Proclaimed King of Wei (209 BCE), returned from Chen (208 BCE); killed himself when Zhang Han took Linji', nzh='前209年被立为魏王，前208年自陈归国；章邯破临济时自焚')
add(WEI, 'Bao', '豹', -207, -205, alt_en='Wei Bao', alt_zh='魏豹', src='enwiki;zhwiki;hanshu_ws',
    nen='Led Wei forces from 208 BCE and was made king after Julu (207 BCE); King of Western Wei at Pingyang from 206 BCE; captured by Han Xin (205 BCE)',
    nzh='自前208年统魏军，巨鹿之战后立为魏王（前207年）；前206年起为西魏王，都平阳；前205年为韩信所虏')

# --- Zhongshan (new): enwiki articles (Zhongshan; King Cuo), Shiji (Zhao chronicle); only dated bounds kept (A.2)
add(ZS, 'Duke Wu of Zhongshan', '中山武公', -414, '', title='title.duke', ep='unknown', src='enwiki;zhwiki;ctext',
    nen='Established the capital at Gu (414 BCE; Shiji, Zhao chronicle)', nzh='居顾（前414年；《史记·赵世家》）')
add(ZS, 'Duke Huan of Zhongshan', '中山桓公', -381, '', title='title.duke', ep='unknown', cert='probable', src=W,
    nen='Son of Duke Wu; his first reign before the Wei conquest is undated; restored Zhongshan (381 BCE) and moved to Lingshou',
    nzh='中山武公之子；魏灭中山前之初次在位无纪年；前381年复国，徙都灵寿')
add(ZS, 'Duke Cheng of Zhongshan', '中山成公', '', -328, title='title.duke', sp='unknown', src=W, alt_en='King Cheng of Zhongshan', alt_zh='中山成王',
    nen='Father of Cuo, who calls him king in his inscriptions; his tomb is at Pingshan', nzh='厝之父，厝之铭文称王；墓在平山')
add(ZS, 'Cuo', '厝', -327, -323, title='title.duke', alt_en='King Cuo of Zhongshan', alt_zh='中山王厝', src=W, nen='As duke; the inscriptions write his name 𰯼', nzh='为公时；铭文作𰯼')
add(ZS, 'Cuo', '厝', -323, -309, alt_en='King Cuo of Zhongshan', alt_zh='中山王厝', src=W, nen='As king, from 323 BCE; his inscribed bronzes record the war with Yan',
    nzh='前323年称王以后；其铭文铜器记伐燕之役')
add(ZS, 'Qieci', '𫲨𧊒', -309, '', ep='unknown', cert='disputed', src=W, nen='Son of Cuo (enwiki); the reading of the name is disputed', nzh='厝之子（英文维基）；名之释读有争议')
add(ZS, 'Shang', '尚', '', -296, sp='unknown', cert='probable', src=W, nen='Last king; exiled by Zhao to Fushi (296 BCE)', nzh='末王；前296年为赵迁于肤施')

# --- Han Guang's Yan (new)
add(HGY, 'Han Guang', '韩广', -209, -206, src=S16, nen='Proclaimed king at Ji (209 BCE, ninth month); killed by Zang Tu at Wuzhong (206 BCE)',
    nzh='前209年九月于蓟自立为王；前206年为臧荼杀于无终')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, sources
def src_attr(r, src):
    if r['source'] != src:
        r['source'] = src; d._touch('polity_attributes')
        d._note('set_attribute', r['polity_id'], f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> {src} (checked)", src)
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh=''):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country='CHN', source='enwiki',
                   note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in ([('place.liulihe', 'Liulihe', '琉璃河', 'Fangshan District', '房山区', 'zh:琉璃河遗址 || ~Fangshan District'),
             ('place.xiangping', 'Xiangping', '襄平', 'Liaoyang', '辽阳', '~Liaoyang'),
             ('place.zheng_hua', 'Zheng', '郑', 'Huazhou District', '华州区', '~Huazhou District', 'The first Zheng, in the royal domain east of Xi\'an', '王畿内之初封郑地，在西安以东'),
             ('place.meili', 'Meili', '梅里', 'Wuxi', '无锡', 'zh:梅里 (无锡) || ~Wuxi', 'Traditional first seat of Wu; location disputed', '传为吴之初都；地望有争议'),
             ('place.langya', 'Langya', '琅琊', 'Huangdao District', '黄岛区', 'zh:琅琊台 || ~Huangdao District', 'Location disputed (Langya Terrace near Qingdao, or southern Shandong)', '地望有争议（青岛琅琊台或鲁南）'),
             ('place.yangzhai', 'Yangzhai', '阳翟', 'Yuzhou', '禹州', '~Yuzhou, Henan'),
             ('place.zhongmou_zhao', 'Zhongmou', '中牟', 'Hebi', '鹤壁', 'zh:中牟 (赵国) || ~Hebi', 'Location disputed (Hebi or Tangyin)', '地望有争议（鹤壁或汤阴）'),
             ('place.anyi', 'Anyi', '安邑', 'Xia County', '夏县', '~Xia County'),
             ('place.pingyang_wei', 'Pingyang', '平阳', 'Linfen', '临汾', '~Linfen'),
             ('place.linji', 'Linji', '临济', 'Fengqiu County', '封丘县', '~Fengqiu County', 'Location approximate', '地望大致'),
             ('place.gu_zhongshan', 'Gu', '顾', 'Dingzhou', '定州', '~Dingzhou'),
             ('place.lingshou', 'Lingshou', '灵寿', 'Pingshan County', '平山县', 'zh:灵寿故城 || ~Pingshan County, Hebei', 'The walled city at Sanji, Pingshan', '平山三汲之古城')]
            + ([('place.dai_zhao', 'Dai', '代', 'Yu County', '蔚县', '~Yu County, Hebei')] if SW['D1'] == 'a' else [])):
    term(*args)
for pid_, req in [('place.ji', 'zh:蓟 (古城) || ~Beijing'), ('place.xinzheng', 'zh:郑韩故城 || ~Xinzheng'), ('place.gusu', 'zh:吴国故都 || ~Suzhou'),
                  ('place.kuaiji', '~Shaoxing'), ('place.handan', 'zh:赵邯郸故城 || ~Handan'), ('place.daliang', 'zh:大梁 || ~Kaifeng'), ('place.xiangguo', '~Xingtai')]:
    d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, sp='', ep='', cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert,
                    is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert=''):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=W)
for pid in OLD:
    drop_symbolic(pid)
cap(YAN, 'place.liulihe', -1044, -664, 'circa', 'circa', 'probable', nen='The early Yan city and cemetery at Liulihe; the move to Ji is dated to the 7th century BCE',
    nzh='燕国早期都城与墓地在琉璃河；徙蓟在前7世纪')
cap(YAN, 'place.ji', -664, -314, 'circa', primary='true', cert='probable', nen='Ji, taken over from the state of Ji; Xiadu served as a second capital at times',
    nzh='蓟（并蓟国而有之）；下都时为陪都')
cap(YAN, 'place.ji', -311, -226)
cap(YAN, 'place.xiangping', -226, -222, cert='probable', nen='Seat of the Liaodong commandery, where King Xi fled', nzh='辽东郡治，燕王喜所奔')
gov(YAN, 'gov.mon.feudal', -1044, -314, 'true', 'Hereditary marquises, dukes from Duke Zhuang and kings from 323 BCE, ruling with great lineages',
    '世袭之侯，庄公以后为公，前323年起称王，与大族共治')
gov(YAN, 'gov.mon.feudal', -311, -222)
cap(ZHENG, 'place.zheng_hua', -806, -770, primary='true')
cap(ZHENG, 'place.xinzheng', -770, -375, ep='', nen='Founded under Duke Wu (c. 769–767 BCE) on the land of Kuai', nzh='武公时（约前769—前767年）建于郐地')
gov(ZHENG, 'gov.mon.feudal', -806, -375, 'true', 'Dukes of a royal cadet house, ruling with the ministerial lineages of the Seven Mu (七穆)', '周王室支裔之君，与七穆世卿共治')
cap(WU, 'place.meili', -585, -514, cert='disputed')
cap(WU, 'place.gusu', -514, -473, primary='true', nen='The city built for Helü by Wu Zixu', nzh='伍子胥为阖闾所筑之城')
gov(WU, 'gov.mon.feudal', -585, -473, 'true', 'Kings ruling with the princes of the royal house and great ministers', '王与王族公子、重臣共治')
cap(YUE, 'place.kuaiji', -538, -468, 'circa', primary='true')
cap(YUE, 'place.langya', -468, -379, cert='disputed', nen='Bamboo Annals: "于越徙都琅琊" (468 BCE)', nzh='《竹书纪年》：“于越徙都琅琊”（前468年）', src='zhwiki')
cap(YUE, 'place.gusu', -379, YUE_END, cert='probable', nen='Bamboo Annals: King Yi moved back to Wu (379 BCE)', nzh='《竹书纪年》：越王翳迁于吴（前379年）', src='zhwiki')
gov(YUE, 'gov.mon.feudal', -538, YUE_END, 'true', 'Kings of the Si (or Luo) house ruling with great ministers such as Fan Li and Wen Zhong', '姒（或雒）姓之王，与范蠡、文种等重臣共治')
cap(HAN, 'place.yangzhai', -403, -375, primary='true')
cap(HAN, 'place.xinzheng', -375, -230)
gov(HAN, 'gov.mon.absolute', -403, -230, 'true', 'Marquises, then kings, governing through appointed officials and counties; Shen Buhai\'s methods of control',
    '侯、王通过任命之官吏与县治国；申不害之术')
if HAN2:
    cap(HAN, 'place.yangzhai', HAN2, -206)
    gov(HAN, 'gov.mon.absolute', HAN2, -206)
cap(ZHAO, 'place.zhongmou_zhao', -403, -386, cert='disputed', primary='true')
cap(ZHAO, 'place.handan', -386, -228)
if SW['D1'] == 'a':
    cap(ZHAO, 'place.dai_zhao', -228, -222, src='enwiki;archontology')
gov(ZHAO, 'gov.mon.absolute', -403, ZHAO_END, 'true', 'Marquises, then kings, governing through appointed officials and counties', '侯、王通过任命之官吏与县治国')
cap(ZHAO, 'place.xiangguo', -208, -204, nen='Called Xindu (信都) under Zhao Xie; renamed Xiangguo by Xiang Yu', nzh='赵歇时称信都；项羽改名襄国', src=S16)
gov(ZHAO, 'gov.mon.absolute', -208, -204)
cap(WEI, 'place.anyi', -403, -361, primary='true')
cap(WEI, 'place.daliang', -361, -225)
gov(WEI, 'gov.mon.absolute', -403, -225, 'true', 'Marquises, then kings, governing through appointed officials; Li Kui\'s laws and land policy', '侯、王通过任命之官吏治国；李悝之法与尽地力之教')
cap(WEI, 'place.linji', -208, -208, cert='probable', nen='Wei Jiu\'s seat until Zhang Han took it', nzh='魏咎所居，至章邯破之', src='hanshu_ws')
cap(WEI, 'place.pingyang_wei', -206, -205, nen='Capital of Western Wei', nzh='西魏都城', src='hanshu_ws')
gov(WEI, 'gov.mon.absolute', -208, -205)
cap(ZS, 'place.gu_zhongshan', -414, -406, primary='true', src='enwiki;zhwiki')
cap(ZS, 'place.lingshou', -381, -296, src='enwiki;zhwiki')
gov(ZS, 'gov.mon.feudal', -414, -406, 'true', 'Hereditary dukes, kings from 323 BCE, with a chancellor (相邦) at the head of government', '世袭之公，前323年起称王，以相邦主政')
gov(ZS, 'gov.mon.feudal', -381, -296)
if 'eth.baidi' not in {t['id'] for t in d.t['vocab/ethnic_groups']}:
    d.add_term('ethnic_groups', id='eth.baidi', en='Baidi', zh='白狄', level='people', source='enwiki',
               note_en='The White Di, a non-Zhou people of the northern Taihang; the founders of Xianyu and Zhongshan', note_zh='太行山北之非周族群；鲜虞、中山之建立者')
    d.request_wikidata('ethnic_groups', 'eth.baidi', 'zh:白狄')
for (s_, e_), (att, val, role, prim, cert, nen, nzh) in [(se, a) for se in ((-414, -406), (-381, -296)) for a in [('ethnic_group', 'eth.baidi', 'ruling', 'true', 'disputed', 'The Shiji calls the rulers Beidi; their origin is disputed', '《史记》称其君为北狄；族源有争议'),
                                            ('language', 'lang.old_chinese', 'official', 'true', '', 'King Cuo\'s inscriptions are in Chinese, in a local script', '中山王厝铭文为汉语，用本地书风'),
                                            ('religion', 'rel.chinese_folk_religion', 'official', 'true', '', '', '')]]:
    d.add_attribute(ZS, att, val, role, start=s_, end=e_, is_primary=prim if s_ == -414 else 'false', certainty=cert, note_en=nen, note_zh=nzh, source='enwiki')
cap(HGY, 'place.ji', -209, -206, primary='true', src=S16)
gov(HGY, 'gov.mon.absolute', -209, -206, 'true')
for att, val, role in [('ethnic_group', 'eth.huaxia', 'ruling'), ('language', 'lang.old_chinese', 'official'), ('religion', 'rel.chinese_folk_religion', 'official')]:
    d.add_attribute(HGY, att, val, role, start=-209, end=-206, is_primary='true', source='enwiki')
for pid in OLD:                         # routine status rows checked against the enwiki infoboxes (§10 S2)
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group') and not r['source']:
            src_attr(r, 'enwiki')
# present-day codes: CHN confirmed for all (A4 candidates: all territory in China) - no change

# ------------------------------------------------------------------ 6. relations: Zhou suzerainty (S87 D5); Han Guang's Yan
NOTE = ('Nominal suzerainty of the Zhou king over an enfeoffed state (I1 not breached)', '周王对受封诸侯之名义宗主权（未违I1）')
d.add_relation(YAN, WZ, 'vassal_of', start=-1044, end=-771, source=W, note_en=NOTE[0], note_zh=NOTE[1])
d.add_relation(YAN, EZ, 'vassal_of', start=-770, end=-323, source=W, note_en=NOTE[0] + ', until the royal title (323 BCE)', note_zh=NOTE[1] + '，至称王（前323年）')
d.add_relation(ZHENG, WZ, 'vassal_of', start=-806, end=-771, source=W, note_en=NOTE[0], note_zh=NOTE[1])
d.add_relation(ZHENG, EZ, 'vassal_of', start=-770, end=-375, source=W, note_en=NOTE[0], note_zh=NOTE[1])
for pid, k, why_en, why_zh in [(HAN, -323, 'until the royal title (323 BCE)', '至称王（前323年）'), (ZHAO, -325, 'until King Wuling (325 BCE)', '至赵武灵王（前325年）'),
                               (WEI, -344, 'until the royal title (344 BCE)', '至称王（前344年）')]:
    d.add_relation(pid, EZ, 'vassal_of', start=-403, end=k, source=W, note_en=f'{NOTE[0]}, {why_en}', note_zh=f'{NOTE[1]}，{why_zh}')
d.add_relation(HGY, YAN, 'restoration_of', source=S16, note_en='A kingdom of Yan restored by a general, not the royal house (§3.3 criterion 1)',
               note_zh='由将领而非燕王族恢复之燕国（§3.3第1条）')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def meas(sid, a, ay, am, asrc, acert, nen, nzh):
    p = round(a * DENS / 1000, 3)
    a_, p_ = f'{float(a):g}', f'{float(p):g}'
    d.set_measure(sid, area_kkm2=a_, area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=p_, population_year=ay, population_method='derived', population_source='seshat;cliopatria', population_certainty='disputed',
                  note_en=nen + f' Population derived: {a:g} thousand km² × {DENS}/km² (S87 D8) = {p:g} M; the uniform density probably understates the Warring States.',
                  note_zh=nzh + f'人口为推算：{a:g}千平方公里×每平方公里{DENS}人（S87 D8）＝{p:g}百万；统一密度或低估战国人口。',
                  source='cliopatria;seshat')
CL, CLZ = 'Cliopatria (gis): the largest snapshot area in the phase.', 'Cliopatria（gis）：本阶段最大快照面积。'
def gis(sid, a, y, extra_en='', extra_zh=''):
    meas(sid, a, y, 'gis', 'cliopatria', 'probable', CL + extra_en, CLZ + extra_zh)
def est(sid, a, y, en, zh):
    meas(sid, a, y, 'estimate', 'cliopatria', 'disputed', en, zh)
def med(sid, a, y, en, zh, cert='probable'):
    meas(sid, a, y, 'derived', 'cliopatria;seshat', cert, en, zh)
x = PH[YAN]
for i, (a, y) in enumerate([(49.6, -750), (49.6, -664), (49.6, -539), (49.6, -414), (39.2, -323), (105.2, -291), (105.2, -278)]):
    gis(x[i], a, y, ' Cliopatria\'s first snapshot is 750 BCE.' if i == 0 else '', 'Cliopatria最早快照为前750年。' if i == 0 else '')
est(x[7], 70.3, -226, 'Estimate: Cliopatria\'s "Liaodong" of 206–204 BCE (Han Guang\'s kingdom) used for the Liaodong remnant.',
    '估计：以Cliopatria前206—前204年之“辽东”（韩广之国）代指辽东残余。')
x = PH[ZHENG]
est(x[0], 5.3, -806, 'Estimate: Cliopatria\'s first snapshot (750 BCE, at Xinzheng) applied to the first Zheng in the royal domain.',
    '估计：以Cliopatria最早快照（前750年，新郑一带）之面积用于王畿内之初封郑地。')
for i, (a, y) in enumerate([(5.3, -750), (5.3, -701), (5.3, -679), (10.4, -450), (10.4, -423)], start=1):
    gis(x[i], a, y, ' Cliopatria maps only the core around the capital before 450 BCE.' if a < 6 else '', '前450年以前Cliopatria仅绘都城周边核心区。' if a < 6 else '')
WU_M = ('Area: median of Cliopatria (193 thousand km², 750–481 BCE) and Seshat (150 thousand km², 585–477 BCE, from a map that may include conquests).',
        '面积：Cliopatria（前750—前481年，19.3万平方公里）与Seshat（前585—前477年，15万平方公里，据可能含征服地之地图）之中位数。')
for sid, y in zip(PH[WU], (-585, -515, -496)):
    med(sid, 171.7, y, *WU_M)
YUE_M = ('Area: median of Cliopatria ({c} thousand km², {cy} BCE) and Seshat (80–120 thousand km², 510–334 BCE; midpoint 100).',
         '面积：Cliopatria（前{cy}年，{cz}万平方公里）与Seshat（前510—前334年，8—12万平方公里，取中值10万）之中位数。')
for sid, (a, c, cy, y) in zip(PH[YUE], [(105.2, 110.4, 500, -538), (105.2, 110.4, 500, -496), (144.3, 188.6, 450, -473), (142.8, 185.6, 404, -379)]):
    med(sid, a, y, YUE_M[0].format(c=c, cy=cy), YUE_M[1].format(cz=round(c / 10, 2), cy=cy), cert='disputed' if a > 140 else 'probable')
x = PH[HAN]
for i, (a, y) in enumerate([(18.5, -403), (23.0, -350), (15.6, -323), (15.9, -256)]):
    gis(x[i], a, y)
if HAN2:
    gis(x[4], 4.5, HAN2, ' Cliopatria\'s "Han" of 208–207 BCE (its 206–204 BCE "Han" is Liu Bang\'s Han, an error of the dataset).',
        'Cliopatria前208—前207年之“韩”（其前206—前204年之“Han”为刘邦之汉，系数据集之误）。')
x = PH[ZHAO]
for i, (a, y) in enumerate([(57.6, -403), (66.7, -350), (51.5, -325), (51.5, -298), (60.6, -247)]):
    gis(x[i], a, y, ' Cliopatria does not show the lands taken from Zhongshan and the Hu.' if i in (2, 3) else '', 'Cliopatria未示取自中山与胡地之疆域。' if i in (2, 3) else '')
k = 5
if SW['D1'] == 'a':
    est(x[5], 25.6, -228, 'Estimate: Cliopatria\'s "Dai" of 208–207 BCE used for King Jia\'s Dai commandery.', '估计：以Cliopatria前208—前207年之“代”代指代王嘉之代郡。')
    k = 6
med(x[k], 91.6, -205, 'Area: Cliopatria\'s "Dai" (57.0 thousand km²) and "Chang-shan" (34.6 thousand km²) of 206–204 BCE added, the lands Zhao Xie and Chen Yu held after 205 BCE.',
    '面积：Cliopatria前206—前204年之“代”（5.70万平方公里）与“常山”（3.46万平方公里）相加，即前205年后赵歇、陈馀所据之地。', cert='disputed')
x = PH[WEI]
for i, (a, y) in enumerate([(79.3, -403), (79.3, -369), (86.3, -326), (97.2, -291), (59.9, -206)]):
    gis(x[i], a, y, ' Cliopatria\'s "Wei" of 206–204 BCE is Western Wei.' if i == 4 else '', 'Cliopatria前206—前204年之“魏”即西魏。' if i == 4 else '')
x = PH[ZS]
est(x[0], 10.7, -414, 'Estimate: Cliopatria\'s first snapshot (366 BCE) applied to the years at Gu.', '估计：以Cliopatria最早快照（前366年）之面积用于都顾时期。')
for i, y in ((1, -366), (2, -323), (3, -309)):
    gis(x[i], 10.7, y, ' King Cuo\'s conquests from Yan and Zhao are not shown.' if i == 2 else '', '未示中山王厝取自燕、赵之地。' if i == 2 else '')
gis(PH[HGY][0], 104.6, -208, ' Cliopatria\'s "Yan" of 208–207 BCE is Han Guang\'s kingdom.', 'Cliopatria前208—前207年之“燕”即韩广之国。')
LEG = {r['scope_id'] for r in d.t['measures'] if r['scope_id'] in OLD}
for pid in OLD:
    if pid in LEG:
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;seshat')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
def relink(eid, pid, role, marks, why):
    old = next(x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid)
    nen, nzh = old['note_en'], old['note_zh']
    d.unlink_event(eid, pid, reason=why, source=W)
    d.link_event(eid, pid, role, marks, nen, nzh, source=W)
relink('E00026', WEI, 'party', 'phase', 'the defeat at Maling now opens a Wei phase (§1a Ph4)')
relink('E00039', ZHAO, 'party', 'phase', 'the defeat at Changping now opens a Zhao phase (§1a Ph4)')
d.link_event('E00036', ZHAO, 'party', source=W, note_en='Zhao Xie and Zhang Er were besieged in Julu', note_zh='赵歇、张耳被围于巨鹿')
d.link_event('E00035', HGY, 'affected', source=W, note_en='Xiang Yu moved Han Guang to Liaodong and gave Yan to Zang Tu', note_zh='项羽徙韩广于辽东，以燕封臧荼')
d.link_event('E00035', ZHAO, 'affected', source=W, note_en='Zhao was split into Dai (Zhao Xie) and Changshan (Zhang Er)', note_zh='赵分为代（赵歇）与常山（张耳）')
d.link_event('E00035', WEI, 'affected', source=W, note_en='Wei Bao was moved to Pingyang as King of Western Wei', note_zh='魏豹徙平阳为西魏王')
d.link_event('E00041', HGY, 'affected', source=W, note_en='The rising that let Han Guang take Yan', note_zh='韩广借此起事而得燕地')
ev('Shanrong invasion of Yan', '山戎侵燕', 'evt.invasion', -664, -663, [(YAN, 'affected', 'phase'), ('P00045', 'party')],
   'The Shanrong invaded Yan; Duke Huan of Qi drove them back, gave Yan the lands he had crossed and bade it pay tribute to the king again.',
   '山戎侵燕；齐桓公北伐山戎，以所至之地予燕，令燕复修贡于周。', src='zhwiki;enwiki;shiji34_ws')
ev('Exile of Duke Hui of Yan', '燕惠公出奔', 'evt.coup', -539, -539, [(YAN, 'party', 'phase')],
   'Duke Hui tried to replace his ministers with favourites; the ministers killed the favourite and the duke fled to Qi.', '燕惠公欲去诸大夫而立宠臣，诸大夫共诛宠臣，惠公惧而奔齐。', src='shiji34_ws;zhwiki')
FIVE = ev('Mutual recognition of kings', '五国相王', 'evt.congress', -323, -323,
          [(YAN, 'party', 'phase'), (HAN, 'party', 'phase'), (ZS, 'party', 'phase'), (ZHAO, 'party'), (WEI, 'party')],
          'Han, Yan, Zhongshan and their partners Wei and Zhao recognised one another\'s rulers as kings, against the protests of Qi.',
          '韩、燕、中山与魏、赵互相承认其君为王，齐国表示反对。', src='zhwiki;enwiki')
ev("Abdication of King Kuai of Yan", '燕王哙让国', 'evt.succession', -316, -316, [(YAN, 'party')],
   'King Kuai, persuaded by talk of the sage kings, handed the state to his chancellor Zizhi; the heir Ping rebelled and civil war followed.',
   '燕王哙慕尧舜禅让之说，让国于相子之；太子平起兵，燕国内乱。', src='zhwiki;enwiki;shiji34_ws')
ev('Qi conquest of Yan', '齐破燕', 'evt.invasion', -314, -314, [(YAN, 'affected', 'end'), ('P00045', 'party'), (ZS, 'party')],
   'Qi, under King Xuan, overran Yan in fifty days during the civil war; Kuai and Zizhi were killed. Zhongshan took Yan cities in the same war.',
   '齐宣王乘燕乱伐之，五旬而举燕；燕王哙、子之皆死。中山亦乘机取燕城邑。', src='zhwiki;enwiki')
ev('Enthronement of King Zhao of Yan', '燕昭王即位', 'evt.restoration', -311, -311, [(YAN, 'party', 'start')],
   'After the Qi armies withdrew, the people of Yan enthroned Prince Ping (or Prince Zhi, sent back from Han by Zhao) as King Zhao.',
   '齐军退后，燕人共立太子平（或说赵自韩送回之公子职）为燕昭王。', src='shiji34_ws;zhwiki')
ev("Jing Ke's assassination attempt", '荆轲刺秦王', 'evt.assassination', -227, -227, [(YAN, 'party'), ('P00060', 'affected')],
   'Crown Prince Dan of Yan sent Jing Ke to kill the King of Qin at court; the attempt failed and Qin attacked Yan.',
   '燕太子丹遣荆轲刺秦王于廷，事败，秦遂伐燕。')
ev('Qin capture of Ji', '秦破蓟', 'evt.invasion', -226, -226, [(YAN, 'affected', 'phase'), ('P00060', 'party')],
   'Wang Jian took the Yan capital Ji; King Xi fled to Liaodong and had Crown Prince Dan killed to appease Qin.', '王翦破燕都蓟；燕王喜奔辽东，杀太子丹以谢秦。')
ev("Zichan's government in Zheng", '子产执政', 'evt.reform', -543, -543, [(ZHENG, 'party', 'phase')],
   'Gongsun Qiao (Zichan) became chief minister of Zheng; he reorganised fields and taxes and kept Zheng safe between Jin and Chu.',
   '公孙侨（子产）执郑国之政，整顿田制赋税，使郑于晋楚之间得以自保。')
ev('Bronze law code of Zheng', '郑铸刑书', 'evt.reform', -536, -536, [(ZHENG, 'party')],
   'Zichan had the laws of Zheng cast on bronze vessels, the first publication of a law code by a Chinese state.', '子产铸刑书于鼎，为中国诸侯国公布成文法之始。')
ev("Killing of Duke You of Zheng", '韩杀郑幽公', 'evt.invasion', -423, -423, [(ZHENG, 'affected', 'phase')],
   'The Han lineage of Jin attacked Zheng and killed Duke You, opening half a century of war between Han and Zheng.', '晋之韩氏伐郑，杀郑幽公，韩郑之间半个世纪之战由此开始。', src='zhwiki;enwiki')
ev('Han annexation of Zheng', '韩灭郑', 'evt.annexation', -375, -375, [(ZHENG, 'affected', 'end'), (HAN, 'party', 'phase')],
   'Marquis Ai of Han conquered Zheng and moved his capital to Xinzheng.', '韩哀侯灭郑，徙都新郑。')
ev("Wu's revolt against Chu", '吴叛楚', 'evt.war', -584, -584, [(WU, 'party'), ('P00044', 'party')],
   'Taught chariot warfare by Wuchen, a Chu exile in Jin\'s service, Wu attacked Chu\'s allies and began its wars with Chu.',
   '吴得仕晋之楚亡臣巫臣教以车战，伐楚之与国，自此与楚连年交战。', src='zhwiki;enwiki')
ev('Assassination of King Liao of Wu', '专诸刺王僚', 'evt.assassination', -515, -515, [(WU, 'party', 'phase')],
   'Zhuan Zhu, hiding a dagger in a fish, killed King Liao at a banquet; Prince Guang took the throne as Helü.', '专诸藏匕首于鱼腹，于宴中刺杀王僚；公子光即位，是为阖闾。')
ev('Battle of Zuili', '槜李之战', 'evt.battle', -496, -496, [(WU, 'party', 'phase'), (YUE, 'party', 'phase')],
   'Goujian of Yue defeated Helü\'s invading army; Helü died of his wounds.', '越王勾践大败来犯之吴军，阖闾伤重而死。')
ev('Battle of Fujiao', '夫椒之战', 'evt.battle', -494, -494, [(WU, 'party'), (YUE, 'affected')],
   'Fuchai crushed Yue; besieged at Kuaiji, Goujian submitted and served in Wu as a hostage before returning home.', '夫差大败越军；勾践困于会稽，请降入吴为质，后得归国。')
ev('Battle of Ailing', '艾陵之战', 'evt.battle', -484, -484, [(WU, 'party'), ('P00045', 'party')],
   'Wu, with Lu, destroyed a Qi army at Ailing.', '吴会鲁于艾陵大败齐军。')
ev('Huangchi conference', '黄池之会', 'evt.congress', -482, -482, [(WU, 'party'), ('P00050', 'party'), (YUE, 'party')],
   'Fuchai disputed precedence with Jin at Huangchi while Goujian took the Wu capital behind him.', '夫差与晋争长于黄池，勾践乘虚攻入吴都。', src='zhwiki;enwiki')
ev('Yue conquest of Wu', '越灭吴', 'evt.annexation', -473, -473, [(WU, 'affected', 'end'), (YUE, 'party', 'phase')],
   'After a three-year siege Goujian took Gusu; Fuchai killed himself and Yue annexed Wu.', '勾践围姑苏三年而破之，夫差自杀，越并吴。')
ev("Murder of King Yi of Yue", '越王翳被弑', 'evt.assassination', -376, -376, [(YUE, 'party')],
   'King Yi was killed by his son Zhujiu, who was killed in turn; murders of kings followed for a decade (Bamboo Annals).', '越王翳为其子诸咎所弑，诸咎旋亦被杀；此后十余年间弑君相继（《竹书纪年》）。', src='zhwiki')
ev('Chu conquest of Yue', '楚败越', 'evt.annexation', -333, -333, [(YUE, 'affected', 'end' if SW['D3'] == 'a' else ''), ('P00044', 'party')],
   'King Wei of Chu defeated Yue, killed King Wujiang and took the old Wu lands; the Yue princes scattered along the coast and paid court to Chu.',
   '楚威王大败越，杀越王无彊，尽取故吴地；越诸族子散处江南海上，服朝于楚。', src='zhwiki;enwiki;ctext')
if SW['D3'] == 'b':
    ev('Chu annexation of Yue (306 BCE)', '楚灭越（前306年）', 'evt.annexation', -306, -306, [(YUE, 'affected', 'end'), ('P00044', 'party')],
       'King Huai of Chu completed the conquest of Yue (Yang Kuan\'s dating).', '楚怀王最终灭越（杨宽说）。', src='zhwiki')
ev("Shen Buhai's reforms", '申不害变法', 'evt.reform', -351, -351, [(HAN, 'party')],
   'Marquis Xi (Zhao) of Han made Shen Buhai chancellor; his techniques of controlling officials strengthened Han for fifteen years.', '韩厘侯（昭侯）以申不害为相，以术治吏，韩国十五年间兵强国治。')
ev("Shangdang's surrender to Zhao", '上党降赵', 'evt.annexation', -262, -262, [(HAN, 'affected', 'phase'), (ZHAO, 'party'), ('P00060', 'party')],
   'Cut off by Qin, Han\'s Shangdang commandery offered itself to Zhao; Qin\'s answer was the Changping campaign.', '上党为秦所隔绝，其守献地于赵；秦遂发长平之役。')
ev('Battle of Yique', '伊阙之战', 'evt.battle', -293, -293, [(HAN, 'party'), (WEI, 'party', 'phase'), ('P00060', 'party')],
   'Bai Qi of Qin destroyed the combined armies of Han and Wei at Yique.', '秦将白起于伊阙大败韩、魏联军。')
if HAN2 == -207:
    ev("Han Cheng's capture of Yangzhai", '韩成取阳翟', 'evt.invasion', -207, -207, [(HAN, 'party', 'start')],
       'Han Cheng and Liu Bang took Yangzhai, the old Han capital, which Han Cheng then held; he had been proclaimed king in 208 BCE.', '韩成与刘邦取韩故都阳翟，韩成据守之；其于前208年已被立为王。', src='zhwiki;enwiki')
elif HAN2 == -208:
    ev('Enthronement of Han Cheng', '韩王成立', 'evt.restoration', -208, -208, [(HAN, 'party', 'start')],
       'On Zhang Liang\'s advice Xiang Liang made Han Cheng, of the Han royal house, King of Han.', '项梁从张良之议，立韩王族韩成为韩王。', src=S16)
if HAN2:
    ev("Xiang Yu's killing of Han Cheng", '项羽杀韩王成', 'evt.assassination', -206, -206, [(HAN, 'affected', 'end'), ('P00121', 'party')],
       'Xiang Yu would not let Han Cheng go to his kingdom, demoted him to marquis and had him killed, then made Zheng Chang King of Han.',
       '项羽不遣韩成就国，贬为侯而杀之，改立郑昌为韩王。')
ev('Battle of Guiling', '桂陵之战', 'evt.battle', -354, -353, [(WEI, 'party'), ('P00045', 'party'), (ZHAO, 'affected')],
   'Wei besieged and took Handan; Qi\'s Tian Ji and Sun Bin struck at Daliang and defeated the Wei army at Guiling ("besiege Wei to save Zhao").',
   '魏围邯郸而拔之；齐田忌、孙膑攻大梁，败魏军于桂陵（“围魏救赵”）。')
ev('Hufu qishe reform', '胡服骑射', 'evt.reform', -307, -307, [(ZHAO, 'party')],
   'King Wuling ordered nomad dress and mounted archery for his army, creating the first large cavalry of the central states.', '赵武灵王令军中改穿胡服、习骑射，建立中原诸国第一支大规模骑兵。')
ev('Shaqiu coup', '沙丘之乱', 'evt.coup', -295, -295, [(ZHAO, 'party')],
   'The former king Wuling, siding with his elder son, was besieged at Shaqiu by King Huiwen\'s ministers and starved to death.', '主父赵武灵王袒护长子，被惠文王之臣围于沙丘宫，饿死。')
ev('Siege of Handan', '邯郸之战', 'evt.siege', -259, -257, [(ZHAO, 'party'), ('P00060', 'party'), (WEI, 'party'), ('P00044', 'party')],
   'Qin besieged Handan after Changping; Lord Xinling of Wei and Chu\'s army relieved it.', '长平之战后秦围邯郸；魏信陵君与楚军救之。')
if SW['D1'] == 'a':
    ev('Proclamation of King Jia at Dai', '代王嘉自立', 'evt.succession', -228, -228, [(ZHAO, 'party', 'phase')],
       'After Qin took Handan, Prince Jia led the Zhao court to Dai and took the title King of Dai.', '秦破邯郸后，公子嘉率赵宗族至代，自立为代王。', src='enwiki;archontology')
ev('Enthronement of Zhao Xie', '赵歇称王', 'evt.restoration', -208, -208, [(ZHAO, 'party', 'start')],
   'After Wu Chen\'s death, Zhang Er and Chen Yu made Zhao Xie, of the Zhao royal house, King of Zhao at Xindu.', '武臣死后，张耳、陈馀立赵王族赵歇为赵王，都信都。', src=S16)
ev('Battle of Jingxing', '井陉之战', 'evt.battle', -204, -204, [(ZHAO, 'affected', 'end'), ('P00124', 'party')],
   'Han Xin, for Liu Bang, destroyed the Zhao army at the Jingxing pass with his "back to the river" array; Chen Yu was killed and Zhao Xie executed.',
   '韩信为刘邦背水列阵，于井陉大破赵军；陈馀被杀，赵歇被诛。')
ev('Enthronement of Wei Jiu', '魏咎立为魏王', 'evt.restoration', -208, -208, [(WEI, 'party', 'start')],
   'Zhou Shi, having taken the Wei lands for Chen Sheng, refused the crown and brought Wei Jiu back from Chen to be King of Wei.', '周市为陈胜略定魏地，辞王位，迎魏咎于陈立为魏王。', src='hanshu_ws;ctext')
ev('Battle of Linji', '临济之战', 'evt.battle', -208, -208, [(WEI, 'party'), ('P00060', 'party'), ('P00045', 'party')],
   'Zhang Han of Qin destroyed the Wei and Qi relief armies at Linji; Tian Dan was killed and Wei Jiu burned himself to death after arranging the surrender.',
   '秦将章邯于临济大破魏、齐援军；田儋战死，魏咎约降后自焚。', src='hanshu_ws;enwiki')
ev('Battle of Anyi', '安邑之战', 'evt.battle', -205, -205, [(WEI, 'affected', 'end'), ('P00124', 'party')],
   'Han Xin crossed the Yellow River at Xiayang, took Anyi and captured Wei Bao; Western Wei became the Hedong commandery.', '韩信自夏阳渡河袭安邑，虏魏豹；西魏地置为河东郡。', src='enwiki;hanshu_ws')
ev('Founding of Zhongshan at Gu', '中山武公居顾', 'evt.independence', -414, -414, [(ZS, 'party', 'start')],
   'Duke Wu of Zhongshan established his capital at Gu, traditionally the founding of the state.', '中山武公初立，居顾，传统上视为中山建国。', src='zhwiki;enwiki')
ev('Wei conquest of Zhongshan', '魏灭中山', 'evt.annexation', -408, -406, [(ZS, 'affected', 'end')],
   'Marquis Wen of Wei sent Yue Yang through Zhao territory; after three years he took Zhongshan, which Wei then ruled through its princes.',
   '魏文侯借道于赵，遣乐羊伐中山，三年而拔之，以公子治其地。', src='zhwiki;enwiki')
ev('Restoration of Zhongshan', '中山复国', 'evt.restoration', -381, -381, [(ZS, 'party', 'start')],
   'Duke Huan, son of Duke Wu, recovered Zhongshan from Wei and built the capital at Lingshou.', '武公之子中山桓公自魏复国，营建都城灵寿。', src='zhwiki;enwiki')
ev("Zhongshan's invasion of Yan", '中山伐燕', 'evt.invasion', -314, -314, [(ZS, 'party'), (YAN, 'affected')],
   'Chancellor Sima Zhou led Zhongshan\'s army into Yan during the Zizhi crisis and took dozens of cities; King Cuo cast the booty into inscribed vessels.',
   '相邦司马赒乘子之之乱率中山军伐燕，取城数十；中山王厝以所获铜器铸铭器。', src='zhwiki;enwiki')
ev('Zhao conquest of Zhongshan', '赵灭中山', 'evt.annexation', -296, -296, [(ZS, 'affected', 'end'), (ZHAO, 'party')],
   'After a decade of campaigns Zhao took Lingshou and moved the last king of Zhongshan to Fushi.', '赵经十年征战拔灵寿，迁中山末王于肤施。')
ev("Han Guang's proclamation as King of Yan", '韩广自立为燕王', 'evt.revolt', -209, -209, [(HGY, 'party', 'start')],
   'Sent by Wu Chen to take the Yan lands, Han Guang made himself King of Yan at Ji with the support of the Yan nobles.', '韩广奉武臣之命略燕地，得燕地豪杰拥立，于蓟自立为燕王。', src=S16)
ev("Zang Tu's killing of Han Guang", '臧荼杀韩广', 'evt.assassination', -206, -206, [(HGY, 'affected', 'end')],
   'Zang Tu, made King of Yan by Xiang Yu, attacked Han Guang when he refused to move to Liaodong and killed him at Wuzhong.', '项羽所立燕王臧荼攻不肯徙辽东之韩广，杀之于无终。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
for pid, name, rel, qid, nen, nzh in [
        (YAN, 'Yan', 'same', 'Q1472004', 'Snapshots 750–223 BCE; its 208–207 and 206–204 BCE snapshots are Han Guang\'s and Zang Tu\'s kingdoms',
         '快照为前750—前223年；其前208—前207年与前206—前204年之快照为韩广、臧荼之国'),
        (HGY, 'Yan', 'part', 'Q1472004', 'The 208–207 BCE snapshot of Cliopatria\'s Yan', 'Cliopatria之“燕”前208—前207年快照'),
        (ZHENG, 'Zheng', 'same', 'Q197598', 'Snapshots 750–367 BCE, beyond the end of Zheng (375 BCE)', '快照为前750—前367年，晚于郑亡（前375年）'),
        (WU, 'Wu', 'same', 'Q274488', 'Snapshots 750–451 BCE, beyond the end of Wu (473 BCE)', '快照为前750—前451年，晚于吴亡（前473年）'),
        (YUE, 'Yue', 'same', 'Q1936158', 'Snapshots 500–334 BCE', '快照为前500—前334年'),
        (HAN, 'Han', 'same', 'Q1968654', 'Snapshots 404–231 BCE and 208–207 BCE; the 206–203 BCE "Han" snapshots are Liu Bang\'s Han (a dataset error)',
         '快照为前404—前231年及前208—前207年；前206—前203年之“Han”快照为刘邦之汉（数据集之误）'),
        (ZHAO, 'Zhao', 'same', 'Q1574107', 'Snapshots 404–226 BCE; Zhao Xie\'s kingdom appears as "Dai" and "Chang-shan" of the Eighteen Kingdoms',
         '快照为前404—前226年；赵歇之国以十八国之“代”“常山”出现'),
        (WEI, 'Wei', 'same', 'Q320930', 'Snapshots 404–223 BCE and 208–204 BCE (Western Wei)', '快照为前404—前223年及前208—前204年（西魏）'),
        (ZS, 'Zhongshan', 'same', 'Q59223', 'Snapshots 366–292 BCE; the years at Gu (414–406 BCE) are not mapped', '快照为前366—前292年；都顾时期（前414—前406年）未绘')]:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han,
#     #6 Western Qin; S87 Qi, Jin, Chu and Qin and S89 Lu and Song for the Zhou states). Duration/Area/Population computed.
LE, LZ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
C_LE = lambda what_en='ordinary for a Zhou state.', what_zh='周代诸侯一般水平。': G('C', LE + what_en, LZ + what_zh)
TQ = G('C', 'The standard technology of the Zhou states.', '诸侯通行之技术。')
TQ_L = G('C', LE + 'the standard technology of the Zhou states.', LZ + '诸侯通行之技术。')
EQ = G('C', 'An ordinary agrarian economy of its region.', '本地区一般农业经济。')
SQ = G('C', 'Ordinary for the Zhou states; no recorded relief or unusual burdens.', '诸侯一般水平；无特别之赈济或苛役记载。')
CQ = G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。')
GQ = G('C', 'Ordinary rule by the ruling house and its ministers.', '王室与卿大夫治国，一般水平。')
LEALL = dict(econ=C_LE(), mil=C_LE(), cult=C_LE(), tech=TQ_L, gov=C_LE(), soc=C_LE())
RAT = {}
RAT[YAN] = [
    dict(LEALL, cult=G('C', LE + 'bronzes from Liulihe show a Zhou court culture in the north.', LZ + '琉璃河铜器显示北方之周礼文化。')),
    dict(econ=EQ, mil=G('D', 'Needed Qi to drive off the Shanrong invasion (664 BCE).', '赖齐国击退山戎之侵（前664年）。'), cult=C_LE(), tech=TQ,
         gov=G('C', 'Marquises, then dukes, ruling far from the central states; little recorded.', '侯、公远居北方治国；记载甚少。'), soc=SQ),
    dict(LEALL, gov=G('C', 'Duke Hui was driven out by his ministers (539 BCE).', '燕惠公为诸大夫所逐（前539年）。')),
    dict(econ=EQ, mil=G('C', 'A northern power holding its own against the Donghu and Qi.', '北方之国，与东胡、齐相持。'), cult=CQ, tech=TQ, gov=GQ, soc=SQ),
    dict(econ=EQ, mil=G('D', 'Overrun by Qi in fifty days during the civil war (314 BCE).', '内乱中五旬而为齐所破（前314年）。'), cult=CQ, tech=TQ,
         gov=G('D', 'King Kuai\'s abdication to Zizhi (316 BCE) brought civil war.', '燕王哙让国于子之（前316年），致内乱。'),
         soc=G('D', 'Civil war and conquest; "the people were terrified" (Shiji).', '内乱与外侵；“百姓恫恐”（《史记》）。')),
    dict(econ=EQ, mil=G('A', 'Yue Yi\'s allies took over seventy Qi cities (284 BCE); Qin Kai drove the Donghu back, opening Liaodong.', '乐毅率诸国下齐七十余城（前284年）；秦开却东胡，开辽东。'),
         cult=G('B', 'King Zhao\'s Golden Terrace drew scholars such as Zou Yan from other states.', '燕昭王筑黄金台，邹衍等士人自他国来归。'), tech=TQ,
         gov=G('B', 'Rebuilt the state after the Qi occupation by recruiting talent from all states.', '齐军退后招揽各国贤才，重建国家。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'Lost the Qi conquests to Tian Dan and was beaten by Zhao (251 BCE).', '所得齐地为田单所复，又败于赵（前251年）。'), cult=CQ, tech=TQ, gov=GQ, soc=SQ),
    dict(econ=C_LE('a frontier commandery in Liaodong.', '辽东一郡。'), mil=G('D', 'No army of note; Qin took Liaodong (222 BCE).', '无可称之军力；前222年秦取辽东。'),
         cult=C_LE(), tech=TQ_L, gov=G('D', 'A court in flight; King Xi had his heir killed to appease Qin.', '流亡之朝廷；燕王喜杀太子以谢秦。'), soc=C_LE())]
RAT[ZHENG] = [
    dict(LEALL, gov=G('C', LE + 'Duke Huan also served as the king\'s minister of land.', LZ + '郑桓公兼任周王之司徒。')),
    dict(econ=G('B', 'A covenant bound the duke to Zheng\'s merchants, a trading state at the centre of the plain.', '郑君与商人立盟誓，为中原中心之商贸之国。'),
         mil=G('B', 'Duke Zhuang defeated the royal army at Xuge (707 BCE) and wounded the king.', '郑庄公于繻葛败周王之师并伤王（前707年）。'), cult=CQ, tech=TQ,
         gov=G('B', 'Duke Zhuang dominated the central states, a forerunner of the hegemons.', '郑庄公称雄中原，为霸主之先声。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'Fought by turns with Song, Wey and the Rong.', '与宋、卫、戎轮番交战。'), cult=CQ, tech=TQ,
         gov=G('D', 'Four rulers in twenty years; ministers made and unmade dukes.', '二十年间四易其君；卿大夫废立国君。'), soc=SQ),
    dict(econ=G('B', 'Zheng\'s merchants were known across the states; Xian Gao saved Zheng from Qin (627 BCE).', '郑商闻名诸侯；弦高犒秦师救郑（前627年）。'),
         mil=G('C', 'Fought over by Jin and Chu and changed sides often.', '为晋楚所争，屡次易帜。'),
         cult=G('B', 'The Odes of Zheng, famed and criticised for their music.', '《郑风》以其乐闻名，亦受批评。'), tech=TQ,
         gov=G('C', 'Ruled through the ministerial lineages of the Seven Mu.', '由七穆世卿执政。'), soc=SQ),
    dict(econ=G('B', 'Zichan redrew field boundaries and reformed the land tax.', '子产整顿田界，改革赋税。'), mil=G('C', 'A middle-ranking army; Zheng kept the peace between Jin and Chu.', '中等兵力；郑于晋楚之间保持和平。'),
         cult=G('B', 'Zichan and Deng Xi, early thinkers on law and government.', '子产、邓析，早期法政思想家。'), tech=TQ,
         gov=G('A', 'Zichan\'s reforms and the first published law code (536 BCE) became models for later statecraft.', '子产改革与首部公布之成文法（前536年）为后世治国之范。'),
         soc=G('B', 'Zichan kept the village schools open to criticism and eased burdens.', '子产不毁乡校，宽其民力。')),
    dict(econ=EQ, mil=G('C', 'Held off Han for decades and once besieged Yangzhai (400 BCE).', '与韩相持数十年，曾围阳翟（前400年）。'), cult=CQ, tech=TQ,
         gov=G('C', 'Ministers killed Duke Xu (396 BCE); the last dukes ruled a shrinking state.', '大臣弑郑繻公（前396年）；末代国君治理日蹙之国。'), soc=SQ)]
RAT[WU] = [
    dict(econ=EQ, mil=G('B', 'Taught chariot warfare, Wu took Chu\'s eastern allies and Zhoulai (519 BCE).', '习车战后，吴取楚之东方与国及州来（前519年）。'),
         cult=G('B', 'Prince Jizha, famed for his learning, judged the music of the northern courts.', '公子季札以博学著称，观乐于北方诸国。'),
         tech=G('B', 'Wu\'s bronze swords were prized across the Zhou states.', '吴国青铜剑为诸侯所珍。'), gov=GQ, soc=SQ),
    dict(econ=G('B', 'Wu Zixu built the walled capital of Gusu with its water gates.', '伍子胥营建有水门之姑苏城。'),
         mil=G('A', 'Took the Chu capital after Boju (506 BCE), the greatest victory of the age.', '柏举之战后攻入楚都（前506年），为一时之最。'),
         cult=G('B', 'The Art of War is attributed to Sun Wu, Helü\'s general.', '《孙子兵法》相传出自阖闾之将孙武。'),
         tech=G('B', 'The sword of Prince Guang shows Wu\'s metalwork.', '公子光剑显示吴国冶铸水平。'),
         gov=G('B', 'Wu Zixu and Sun Wu served an effective court.', '伍子胥、孙武辅佐，朝政有力。'), soc=SQ),
    dict(econ=G('B', 'Dug the Han canal between the Yangtze and the Huai (486 BCE).', '开邗沟沟通江淮（前486年）。'),
         mil=G('B', 'Forced Yue to submit (494) and beat Qi at Ailing (484 BCE), then fell to Yue.', '迫越臣服（前494年），艾陵败齐（前484年），终亡于越。'), cult=CQ,
         tech=G('B', 'The Han canal, the first section of the later Grand Canal.', '邗沟为后世大运河之首段。'),
         gov=G('C', 'Fuchai forced Wu Zixu to kill himself (484 BCE) and ignored Yue.', '夫差赐死伍子胥（前484年），轻视越国。'),
         soc=G('D', 'Wars and building drained Wu; famine in 478 BCE.', '征战与营建耗尽民力；前478年饥荒。'))]
RAT[YUE] = [
    dict(LEALL, mil=G('C', LE + 'fought Wu as Chu\'s ally.', LZ + '作为楚之盟友与吴交战。')),
    dict(econ=G('B', 'Goujian stored grain and built up the population after defeat.', '勾践战败后积粮蓄民。'),
         mil=G('A', 'Won at Zuili, recovered from defeat and conquered Wu (473 BCE).', '槜李获胜，败后复兴，灭吴（前473年）。'), cult=CQ,
         tech=G('B', 'The Sword of Goujian shows Yue\'s mastery of bronze.', '越王勾践剑显示越之青铜技艺。'),
         gov=G('B', 'Goujian\'s long recovery under Fan Li and Wen Zhong.', '勾践用范蠡、文种，十年生聚。'),
         soc=G('B', 'Goujian rewarded births and shared his people\'s hardships.', '勾践奖励生育，与民同苦。')),
    dict(econ=EQ, mil=G('B', 'Led the states after 473 BCE and joined the Jin states against Qi (404 BCE).', '前473年后为诸侯之长；前404年从三晋伐齐。'), cult=CQ,
         tech=G('B', 'Inscribed swords of Zhugou and his heirs continue Yue\'s fine metalwork.', '朱句等越王铭文剑延续精湛冶铸。'), gov=GQ, soc=SQ),
    dict(econ=EQ, mil=G('D', 'Wujiang attacked Qi and was crushed by Chu (333 BCE).', '无彊伐齐，为楚大败（前333年）。'), cult=CQ, tech=TQ,
         gov=G('D', 'Three kings were murdered within a decade (376–365 BCE).', '十年间三王被弑（前376—前365年）。'), soc=SQ)]
RAT[HAN] = [
    dict(econ=EQ, mil=G('C', 'Took Zheng\'s lands step by step.', '逐步蚕食郑地。'), cult=CQ, tech=TQ, gov=GQ, soc=SQ),
    dict(econ=EQ, mil=G('C', 'A middle power; no major victories.', '中等国家；无重大胜仗。'),
         cult=G('B', 'Shen Buhai, a founder of Legalist theory, wrote at the Han court.', '法家奠基者申不害著述于韩廷。'),
         tech=G('B', 'Han crossbows, said to shoot six hundred paces, were famed across the states.', '韩弩号称射六百步，闻名诸侯。'),
         gov=G('A', 'Shen Buhai\'s methods of controlling officials shaped later Chinese bureaucracy.', '申不害之术治吏，影响后世官僚制度。'), soc=SQ),
    dict(econ=EQ, mil=G('D', 'Lost to Qin at Yique (293 BCE) and ceded land again and again.', '伊阙败于秦（前293年），屡次割地。'), cult=CQ,
         tech=G('B', 'Han crossbows and swords were still the best of the states.', '韩之弩与剑仍为诸侯之冠。'), gov=GQ, soc=SQ),
    dict(econ=EQ, mil=G('D', 'Gave up Shangdang (262 BCE) and was the first of the six to fall (230 BCE).', '失上党（前262年），六国中最先亡（前230年）。'),
         cult=G('A', 'Han Fei, a Han prince, wrote the Han Feizi, the summa of Legalist thought.', '韩国公子韩非著《韩非子》，集法家之大成。'), tech=TQ, gov=GQ, soc=SQ)]
if HAN2:
    RAT[HAN].append(dict(econ=C_LE('a county around Yangzhai.', '阳翟一带。'), mil=G('D', 'Held only Yangzhai, with Liu Bang\'s help.', '仅赖刘邦之助据阳翟。'), cult=C_LE(), tech=TQ_L,
                         gov=G('D', 'A king without freedom of action, killed by Xiang Yu (206 BCE).', '受制于人之王，为项羽所杀（前206年）。'), soc=C_LE()))
RAT[ZHAO] = [
    dict(econ=EQ, mil=C_LE(), cult=CQ, tech=TQ, gov=G('C', 'Marquis Lie\'s ministers reformed the choice of officials.', '赵烈侯之臣改革选官。'), soc=SQ),
    dict(econ=G('B', 'Handan grew into one of the great commercial cities.', '邯郸发展为大商业都会。'), mil=G('C', 'Wei held Handan for two years (354–352 BCE).', '魏据邯郸两年（前354—前352年）。'),
         cult=CQ, tech=TQ, gov=GQ, soc=SQ),
    dict(econ=EQ, mil=G('A', 'Nomad dress and mounted archery (307 BCE) built the first large cavalry of the central states; Zhongshan conquered.', '胡服骑射（前307年）建中原首支大规模骑兵；攻灭中山。'),
         cult=CQ, tech=G('B', 'Adopted the steppe\'s cavalry dress, saddlery and tactics.', '引入草原骑兵之服饰、鞍具与战法。'),
         gov=G('B', 'King Wuling pushed his reforms through against the court\'s resistance.', '赵武灵王排众议推行改革。'), soc=SQ),
    dict(econ=G('B', 'Handan and Guo Zong\'s ironworks made Zhao rich.', '邯郸与郭纵冶铁使赵富庶。'), mil=G('B', 'Zhao She beat Qin at Eyu (269 BCE); Lian Po held the west.', '赵奢阏与败秦（前269年）；廉颇镇西。'),
         cult=G('B', 'Xunzi and Gongsun Long, both from Zhao, shaped Warring States thought.', '赵人荀子、公孙龙影响战国思想。'), tech=TQ,
         gov=G('B', 'Lin Xiangru and Lian Po made Zhao Qin\'s main rival.', '蔺相如、廉颇使赵成为秦之主要对手。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'Lost its army at Changping (260 BCE) but held Handan; Li Mu beat the Xiongnu and Qin.', '长平之战全军覆没（前260年）仍守住邯郸；李牧败匈奴与秦。'), cult=CQ, tech=TQ, gov=GQ,
         soc=G('D', 'The massacre after Changping and the siege of Handan.', '长平坑卒与邯郸之围。'))]
if SW['D1'] == 'a':
    RAT[ZHAO].append(dict(econ=C_LE('a frontier commandery.', '边郡一地。'), mil=G('D', 'The last Zhao troops, captured by Qin (222 BCE).', '赵之残军，前222年为秦所俘。'), cult=C_LE(), tech=TQ_L,
                          gov=G('D', 'A court in exile at Dai.', '流亡于代之朝廷。'), soc=C_LE()))
RAT[ZHAO].append(dict(econ=C_LE(), mil=G('C', 'Survived the siege of Julu with Chu\'s help, then lost at Jingxing (204 BCE).', '赖楚解巨鹿之围，后败于井陉（前204年）。'), cult=C_LE(), tech=TQ_L,
                      gov=G('C', 'The ministers Zhang Er and Chen Yu fell out and divided the kingdom.', '张耳、陈馀反目，国土分裂。'), soc=C_LE()))
RAT[WEI] = [
    dict(econ=G('B', 'Ximen Bao\'s canals at Ye and Li Kui\'s use of the land raised yields.', '西门豹引漳水溉邺，李悝尽地力之教。'),
         mil=G('A', 'Wu Qi\'s picked infantry took the Hexi lands from Qin; the leading army of its day.', '吴起之武卒夺秦河西之地；当时最强之军。'),
         cult=G('B', 'Zixia\'s school at Xihe made Wei a centre of learning.', '子夏讲学西河，魏成学术中心。'),
         tech=G('B', 'Ximen Bao\'s twelve irrigation canals.', '西门豹开十二渠。'),
         gov=G('A', 'Li Kui\'s Canon of Laws became the model for the laws of Qin and later dynasties.', '李悝《法经》为秦及后世律令之范本。'),
         soc=G('B', 'Li Kui\'s granaries steadied grain prices; Ximen Bao ended the river-god sacrifices.', '李悝平籴稳定粮价；西门豹废河伯娶妇。')),
    dict(econ=G('B', 'Dug the Honggou canal linking the Yellow River and the Huai.', '开鸿沟沟通河淮。'), mil=G('B', 'Still the strongest army of the 360s, beaten at Guiling and Maling.', '前360年代仍为最强之军，后败于桂陵、马陵。'),
         cult=G('B', 'Mencius and Hui Shi at the court of King Hui of Liang.', '孟子、惠施在梁惠王之廷。'), tech=TQ,
         gov=G('B', 'King Hui\'s court, with Hui Shi as chancellor, led the alliances of the 340s.', '梁惠王以惠施为相，主导前340年代之联盟。'), soc=SQ),
    dict(econ=G('B', 'Daliang, at the hub of the Honggou canals, was a great city.', '大梁居鸿沟水系之枢纽，为大都会。'), mil=G('C', 'Lost the lands west of the Yellow River to Qin.', '河西之地失于秦。'),
         cult=CQ, tech=TQ, gov=GQ, soc=SQ),
    dict(econ=EQ, mil=G('C', 'Lord Xinling relieved Handan (257) and led the allies against Qin (247 BCE).', '信陵君救邯郸（前257年），率诸国抗秦（前247年）。'), cult=CQ, tech=TQ, gov=GQ, soc=SQ),
    dict(econ=C_LE(), mil=G('D', 'Wei Jiu died at Linji; Wei Bao was captured at Anyi.', '魏咎死于临济；魏豹于安邑被俘。'), cult=C_LE(), tech=TQ_L,
         gov=G('C', 'Kings set up and moved by Chu, then by Xiang Yu.', '王由楚所立，又为项羽所徙。'), soc=C_LE())]
RAT[ZS] = [
    dict(LEALL, mil=G('D', 'Conquered by Wei within eight years (406 BCE).', '八年内为魏所灭（前406年）。')),
    dict(econ=G('C', 'Minted its own knife coins at Lingshou.', '于灵寿铸造自己的刀币。'), mil=G('C', 'Built a long wall against Zhao and held its own.', '筑长城以御赵，自保有余。'),
         cult=CQ, tech=TQ, gov=GQ, soc=SQ),
    dict(econ=EQ, mil=G('B', 'Took dozens of Yan cities (314 BCE) and land from Zhao.', '取燕城数十（前314年），又夺赵地。'),
         cult=G('B', 'King Cuo\'s long bronze inscriptions in Zhongshan\'s own script.', '中山王厝青铜器长篇铭文，书风自成一体。'),
         tech=G('B', 'The bronze Zhaoyu tu, the oldest known Chinese architectural plan.', '铜版兆域图，为现存最早之中国建筑平面图。'),
         gov=G('C', 'King Cuo ruled with the chancellor Sima Zhou.', '中山王厝与相邦司马赒共治。'), soc=SQ),
    dict(econ=EQ, mil=G('D', 'Lost to Zhao year after year until annexed (296 BCE).', '连年败于赵，至前296年被灭。'), cult=CQ, tech=TQ,
         gov=G('C', 'The king fled to Qi once (301 BCE); the court held on at Lingshou.', '中山王曾奔齐（前301年）；朝廷守灵寿。'), soc=SQ)]
RAT[HGY] = [dict(econ=C_LE('the former Yan lands.', '燕国故地。'), mil=G('C', 'Held Yan and sent Zang Tu to the war against Qin.', '据燕地，遣臧荼参与反秦之战。'), cult=C_LE(), tech=TQ_L,
                 gov=G('C', 'A general made king with the backing of the Yan nobles.', '将领得燕地豪杰拥立为王。'), soc=C_LE())]
for pid, rows in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows), (pid, len(ids), len(rows))
    for sid, g in zip(ids, rows):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-09', **f)
    d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
