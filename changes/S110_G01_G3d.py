"""S110 — S3-G01-G3d: East Asia gap-filling 617–907, part 4: the I6 count for the late-Tang regional regimes (875–907), the two
proclaimed states of the period (Qin Zongquan 885–889, Dong Chang's Luoping 895–896), and the screening of the Kumo Xi, Shiwei and
Heishui Mohe (missed in S86).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S110-G01-G3d.md. Template: changes/S109_G01_G3c.py (and S108 for the Khitan).

I6 count (report §2): under the S108 D5 test, about 32–37 regional regimes held their circuits with their own armies and revenue at the same
time around 890 (Zizhi tongjian ch. 256, 885: "the court's orders reached only some dozens of prefectures in Hexi, Shannan, Jiannan and
Lingnan"; "the circuits each kept their taxes, and Henan, Hebei, Jiang and Huai no longer sent revenue"). That is over the F1 threshold of
about 30, so the circuits of 875–907 are filtered. The filter (D1, no switch here) decides G3e; the recommendation is F2(b), a canonical list:
the Xin Tangshu Fanzhen monographs (ch. 210–214) for the Tang circuits, and for the regimes that run into the Five Dynasties the Five
Dynasties annals, the Ten Kingdoms and the Jiu Wudai shi's "hereditary houses" (世袭列传, ch. 132–133); plus F3 (hegemony ≥ about 25 years).
A governor who proclaims a state of his own leaves the system and is tested under the S107 rule (proclamation of a state; about a year of
territory, I3). This script adds the two such states; the circuits cut by the filter are recorded in G3e with Dingnan and Xuanwu.

New polities: Fengguo (Qin Zongquan), Luoping (Dong Chang), Xi (D3).
Exclusions: Xi before 755 (i5_v3), Shiwei (non_polity), Heishui Mohe (D4).

Switches (recommendation first; see the report):
  D2 Qin Zongquan's start: 'a' 885 (proclaimed himself emperor and set up officials, third month of Guangqi 1; Zizhi tongjian ch. 256,
     Jiu Tangshu ch. 200b) | 'b' 883 (open revolt in alliance with Huang Chao: "Zongquan rebelled in Zhonghe 3", Xin Tangshu ch. 225b).
  D3 Kumo Xi: 'a' a polity c. 755–c. 885 (a king with a standing guard over five tribes, own wars and tribute missions; the Yaonian Khitan
     precedent, S108 D2) | 'b' defer (four kings named in 130 years; kingship and Uyghur ties too thinly recorded).
  D4 Heishui Mohe: 'a' non_polity (sixteen settlements whose chiefs "each governed themselves"; a Tang area command with a Tang overseer
     (726); then subject to Balhae) | 'b' defer.

Run from the repo root:  python changes/S110_G01_G3d.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S110_{k}', 'a') for k in ('D2', 'D3', 'D4')}
d = Data('.', session='S110')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
TANG, QI_HC, KHITAN, WUYUE, BALHAE = 'P00266', 'P01496', 'P01497', 'P00382', 'P00298'
J199, J200, X219 = 'jiutangshu199b_ws', 'jiutangshu200b_ws', 'xintangshu219_ws'
X225, ZZ256, JW132 = 'xintangshu225c_ws', 'zztj256_ws', 'jiuwudaishi132_ws'

WS_NOTE = 'Read in full in the built-in browser on 2026-11-10 (the web fetch tool cannot reach zh.wikisource)'
d.add_source(X225, 'Ouyang Xiu et al., Xin Tangshu (新唐书), ch. 225b, Rebellious Subjects (逆臣下: 黄巢, 秦宗权, 董昌), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/新唐書/卷225下', '2026-11-10', WS_NOTE)
d.add_source(ZZ256, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 256 (Tang ji 72, 884–887), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/資治通鑑/卷256', '2026-11-10', WS_NOTE)
d.add_source(JW132, 'Xue Juzheng et al., Jiu Wudai shi (旧五代史), ch. 132, Hereditary Houses 1 (世袭列传一: 李茂贞, 高万兴, 韩逊, 李仁福), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/舊五代史/卷132', '2026-11-10', WS_NOTE)

# ------------------------------------------------------------------ vocabulary: the Xi as a people (S109 left it to this screening)
if SW['D3'] == 'a':
    d.add_term('ethnic_groups', source='enwiki;' + X219, id='eth.xi', en='Xi (Kumo Xi)', zh='奚（库莫奚）', parent='eth.mongolic_peoples',
               note_en='"Of the same kind but a different stock" as the Khitan (Wei shu); language unattested, grouped with the Khitan by the sources',
               note_zh='与契丹“异种同类”（《魏书》）；语言无存，史籍与契丹并举', level='people')
    d.request_wikidata('ethnic_groups', 'eth.xi', 'Kumo Xi')

# ------------------------------------------------------------------ helpers (as S108/S109)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': 'CHN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.emperor', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role='monarch', title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, am, asrc, p, py, nen, nzh, pm='estimate', psrc='enwiki', acert='disputed', pcert='disputed'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=asrc if asrc != 'enwiki' else 'enwiki')
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def G(g, en, zh):
    return (g, en, zh)
C_ = lambda en, zh: G('C', en, zh)
def rate(pid, grades):
    phs = ids(pid)
    assert len(phs) == len(grades), (phs, len(grades))
    for sid, g in zip(phs, grades):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
def han_court(pid, s, e, src, gov_en, gov_zh):
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src=src, nen='Edicts and appointments of a Chinese-style court', nzh='汉式朝廷之诏令除授')
    attr(pid, 'language', 'lang.middle_chinese', 'official', s, e, primary='false', src='enwiki')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, src='enwiki')
    attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, cert='probable', src='enwiki')
    attr(pid, 'government_type', 'gov.mon.absolute', '', s, e, src=src, nen=gov_en, nzh=gov_zh)
DENS_N = 'Population estimate: no count survives for the regime; an order of magnitude from the number of prefectures (D11).'
DENS_Z = '人口估计：无户口可考；据州数所估之数量级（D11）。'
PROC_EN = ('It is counted from the proclamation of a state (the S107 rule for rebels and governors in revolt: an imperial or royal title, a '
           'state name or a court with its own officials, and about a year of territory, I3). A governor who proclaims a state leaves the system '
           'of circuits, so the I6 filter of the circuits (S110 D1) does not apply to these years.')
PROC_ZH = ('自建立政权起算（S107对叛乱者与叛镇之规则：称帝称王、建国号或置百官，且控制领土约一年，I3）。节帅自立为国即出于藩镇体系之外，'
           '故藩镇之I6筛选（S110 D1）不适用于此数年。')
def TIER(y, src='the Tang court records used by the Tang histories'):
    return (f'Evidence tier A (I4 v1.24): first contemporary record {y} ({src}).',
            f'证据等级A（I4 v1.24）：最早同时代记载为{y}年（两《唐书》所据唐朝廷记录）。')

# ================================================================== 1. Fengguo (Qin Zongquan), 885–889 (D2)
QS = 885 if SW['D2'] == 'a' else 883
T_Q = TIER(QS)
START_QA = ('From Qin Zongquan\'s proclamation as emperor at Caizhou (third month of Guangqi 1, 885): after Huang Chao\'s death (sixth month of 884) '
            '"Zongquan grew stronger, usurped the imperial title and appointed officials" (Jiu Tangshu ch. 200b); "Qin Zongquan called himself emperor '
            'and set up the hundred offices" (Zizhi tongjian ch. 256, 885). ' + PROC_EN + ' Nominal start: 880 (the Xu officer Qin Zongquan took '
            'Caizhou in the Zhongwu mutiny and was made prefect, then governor of the Fengguo army; in revolt from 883 in alliance with Huang Chao; '
            'the circuit years are cut by the I6 filter, S110 D1). ')
START_QB = ('From Qin Zongquan\'s open revolt (883): defeated by Huang Chao as he left Guanzhong, he "joined him in brigandage" and besieged Chenzhou '
            'with him (Jiu Tangshu ch. 200b); "Zongquan rebelled in Zhonghe 3 (883) and was executed six years later" (Xin Tangshu ch. 225b). He '
            'proclaimed himself emperor after Huang Chao\'s death (885; Zizhi tongjian ch. 256) (S110 D2 b). ')
START_QAZ = ('自秦宗权于蔡州称帝起（光启元年三月，885年）：黄巢既诛，“宗权复炽，僭称帝号，补署官吏”（《旧唐书》卷二百下）；“秦宗权称帝，置百官”'
             '（《资治通鉴》卷二百五十六，885年）。' + PROC_ZH + '名义起始：880年（许州牙将秦宗权乘忠武军乱据蔡州，授刺史，继为奉国军节度使；883年起与黄巢'
             '合从为乱；藩镇年份为I6筛选所截，S110 D1）。')
START_QBZ = ('自秦宗权公然为乱起（883年）：黄巢走关东，宗权逆战不利，“因与合从为盗”，同围陈州（《旧唐书》卷二百下）；“宗权以中和三年叛，居六年而诛”'
             '（《新唐书》卷二百二十五下）。885年巢死后称帝（《资治通鉴》卷二百五十六）（S110 D2 b）。')
QIN = newp('qin', fields={'name_en': 'Fengguo', 'name_zh': '奉国', 'qualifier_en': 'Qin Zongquan', 'qualifier_zh': '秦宗权',
                          'founder_en': 'Qin Zongquan', 'founder_zh': '秦宗权'},
    spans=[{'start': str(QS), 'end': '889', 'certainty': 'certain' if SW['D2'] == 'a' else 'probable', 'source': W + ';' + J200 + ';' + X225 + ';' + ZZ256,
            'note_en': (START_QA if SW['D2'] == 'a' else START_QB) + 'No state name is recorded (Bo Yang\'s era name Longji has no support in the standard '
                       'histories), so the polity is labelled by his circuit, Fengguo. His generals raided from Guanzhong to Qing and Qi and from Wei and Hua '
                       'to Jing and Ying, taking Xiangyang, Luoyang, Mengzhou, Shan and Guo, Ru and Zheng (Jiu Tangshu ch. 200b); Zhu Quanzhong, with Zhu Xuan '
                       'and Zhu Jin, broke his 36 camps before Bianzhou (fifth month of 887), and Sun Ru and the other generals abandoned the outlying '
                       'prefectures. Ends 889: his favourite officer Shen Cong seized him, broke his leg and handed him to Zhu Quanzhong, who sent him to '
                       'Chang\'an, where he was beheaded (second month of Longji 1; Jiu Tangshu ch. 200b). ' + T_Q[0],
            'note_zh': (START_QAZ if SW['D2'] == 'a' else START_QBZ) + '史无国号（柏杨所记年号“龙纪”正史无载），故以其藩镇名“奉国”称之。其将四出，“西至关内，东极青、齐，'
                       '南出江淮，北至卫滑”，陷襄阳、孟、洛、陕、虢、汝、郑（《旧唐书》卷二百下）；887年五月朱全忠会朱瑄、朱瑾破其汴州城下三十六屯，孙儒等弃诸州而去。'
                       '889年而止：爱将申丛执宗权，折其足，送于汴，朱全忠槛送京师，斩于独柳（龙纪元年二月；《旧唐书》卷二百下）。' + T_Q[1]}],
    phases=[P(QS, 889, 'Qin Zongquan\'s empire' if SW['D2'] == 'a' else 'Qin Zongquan\'s revolt and empire', '秦宗权称帝' if SW['D2'] == 'a' else '秦宗权叛乱与称帝',
              'Short phase: the whole polity. ' + ('From the proclamation at Caizhou (885)' if SW['D2'] == 'a' else 'From the alliance with Huang Chao (883) and the proclamation at Caizhou (885)')
              + ': the raids of Qin Zongquan\'s generals across the Central Plain and the Huai, the defeat before Bianzhou (887), until his capture (889).',
              '短阶段：政权全期。' + ('自蔡州称帝（885年）起' if SW['D2'] == 'a' else '自与黄巢合从（883年）及蔡州称帝（885年）起') + '：秦宗权诸将寇掠中原、江淮，887年败于汴州城下，至889年被执。')],
    src=W + ';' + J200 + ';' + ZZ256, reason='S110 (proclaimed state, S107 rule)')
attr(QIN, 'capital', 'place.caizhou', 'seat', QS, 889, src=J200, nen='Caizhou (Runan), his base from 880', nzh='蔡州（汝南），880年以来之根据地')
han_court(QIN, QS, 889, J200 + ';' + ZZ256, 'Proclaimed emperor with a court of officials; ruled by army commanders, his brothers and adopted officers', '称帝，置百官；以诸弟及将校统兵')
add(QIN, 'Qin Zongquan', '秦宗权', QS, 889, src=W + ';' + J200 + ';' + ZZ256,
    nen='Xu officer who took Caizhou (880) and governed the Fengguo army; proclaimed himself emperor (885); seized by Shen Cong and beheaded at Chang\'an (889)'
        + ('' if SW['D2'] == 'a' else '; governor in revolt 883–885 (row from 883 under S110 D2 b)'),
    nzh='许州牙将，880年据蔡州，领奉国军；885年称帝；889年为申丛所执，斩于长安' + ('' if SW['D2'] == 'a' else '；883—885年以节帅叛（S110 D2 b）'))
if SW['D2'] != 'a':
    d.add_relation(QIN, QI_HC, 'vassal_of', start=883, end=884, certainty='certain', source=J200, note_en='Qin Zongquan submitted to Huang Chao and joined the siege of Chenzhou', note_zh='秦宗权降黄巢，同围陈州')
d.add_relation(QIN, TANG, 'merged_into', start=889, source=J200, note_en='Caizhou went to Zhu Quanzhong\'s appointee Shen Cong under the Tang court (Xuanwu\'s own status is a G3e question)',
               note_zh='蔡州归朱全忠所署之申丛，名属唐廷（宣武本身之地位待G3e）')
ev('Qin Zongquan\'s proclamation', '秦宗权称帝', 'evt.revolt', 885, 885, [(QIN, 'party', 'start' if SW['D2'] == 'a' else ''), (TANG, 'affected')],
   'After Huang Chao\'s death Qin Zongquan called himself emperor at Caizhou and set up officials; the court made Shi Pu commander of the campaign against him.',
   '黄巢死后，秦宗权于蔡州称帝，置百官；朝廷以时溥为蔡州四面行营兵马都统讨之。', src=W + ';' + J200 + ';' + ZZ256)
ev('Battle of Bianzhou (887)', '汴州之战（887年）', 'evt.battle', 887, 887, [(QIN, 'party'), (TANG, 'party')],
   'Zhu Quanzhong, joined by Zhu Xuan of Tianping and Zhu Jin of Taining, broke Qin Zongquan\'s thirty-six camps before Bianzhou; his generals abandoned Zheng, Xu, Mengzhou and Luoyang.',
   '朱全忠会天平朱瑄、泰宁朱瑾，破秦宗权汴州城下三十六屯；其将弃郑、许、孟、洛而去。', src=W + ';' + X225)
ev('Capture of Qin Zongquan', '秦宗权被执', 'evt.coup', 889, 889, [(QIN, 'affected', 'end')],
   'His favourite officer Shen Cong seized Qin Zongquan at Caizhou, broke his leg and sent him to Zhu Quanzhong; he was beheaded at Chang\'an with his wife.',
   '爱将申丛于蔡州执秦宗权，折其足送汴，朱全忠槛送京师，与妻赵氏俱斩于独柳。', src=W + ';' + J200 + ';' + X225)
if SW['D2'] != 'a':
    d.link_event('E00379', QIN, 'party', note_en='Qin Zongquan joined Huang Chao in 883 and besieged Chenzhou with him', note_zh='883年秦宗权与黄巢合从，同围陈州', source=J200)
M(ids(QIN)[0], 50, 886, 'estimate', 'enwiki;' + J200, 1.0, 886,
  'Estimate: Caizhou and the prefectures his own garrisons held at the height (Cai, Shen, Guang, Ying, Xu, Ru and for a time Zheng and Luo), '
  'about 50 thousand km² (§7b; no Cliopatria polygon); the lands his generals only raided are not counted. Jiu Tangshu ch. 200b: "a thousand li without '
  'the smoke of a hearth". ' + DENS_N,
  '估计：其屯戍所据之蔡州及诸州（蔡、申、光、颍、许、汝，一度郑、洛），约5万平方公里（§7b；Cliopatria无多边形）；其将仅剽掠之地不计。《旧唐书》卷二百下：“人烟断绝”。' + DENS_Z)
rate(QIN, [dict(
    econ=G('D', 'No supply system: the armies marched with salted corpses for food.', '兵出未始转粮，以盐尸为粮。'),
    mil=C_('Took Luoyang and Xiangyang; broken before Bianzhou (887).', '陷洛阳、襄阳；887年败于汴州城下。'),
    cult=C_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
    tech=C_('The standard technology of Tang China.', '唐代中国通行之技术。'),
    gov=G('D', '"No plan of a ruler": officials appointed, but rule by plunder.', '“无霸王计，惟乱是恃”；虽补署官吏，以剽掠为治。'),
    soc=G('D', 'Massacres and cannibalism; "a thousand li without the smoke of a hearth".', '屠戮食人；“人烟断绝”。'))])

# ================================================================== 2. Luoping (Dong Chang), 895–896
T_D = TIER(895)
LUOPING = newp('luoping', fields={'name_en': 'Luoping', 'name_zh': '罗平', 'qualifier_en': 'Dong Chang', 'qualifier_zh': '董昌',
                                  'founder_en': 'Dong Chang', 'founder_zh': '董昌'},
    spans=[{'start': '895', 'end': '896', 'certainty': 'certain', 'source': W + ';' + X225,
            'note_en': 'From Dong Chang\'s enthronement at Yuezhou (second month of Qianning 2, 895): angry that the court would not make him King of Yue, '
                       'he took the throne as "the Sage" with the state name Great Yue Luoping and the era Tiance (Shuntian in some sources), cast the seal '
                       '"to govern the state according to Heaven" and appointed chancellors and the hundred offices; the army supervisor and his staff '
                       '"faced north and became his subjects" (Xin Tangshu ch. 225b). ' + PROC_EN + ' Nominal start: 887 (Dong Chang, a militia commander '
                       'who had held Hangzhou since 883, took Yuezhou from Liu Hanhong in 886 and was governor of the Weisheng army from 887; the circuit '
                       'years are cut by the I6 filter, S110 D1). Ends 896: Qian Liu, governor of Zhenhai, besieged Yuezhou; Dong Chang gave up the title '
                       '("now I am a governor again") but held the inner city until he surrendered to a forged edict (fifth month of 896) and was killed on '
                       'the way to Hangzhou; Qian Liu then held Zhenhai and Zhendong together (Xin Tangshu ch. 225b). The state held its seven prefectures '
                       'about fifteen months (I3). ' + T_D[0],
            'note_zh': '自董昌于越州即位起（乾宁二年二月，895年）：怨朝廷不封越王，即伪位，国号大越罗平，建元天册（一作顺天），自称“圣人”，铸“顺天治国之印”，'
                       '拜置百官；监军与官属“北面臣昌”（《新唐书》卷二百二十五下）。' + PROC_ZH + '名义起始：887年（土团将董昌自883年据杭州，886年破刘汉宏取越州，'
                       '887年起为威胜军节度使；藩镇年份为I6筛选所截，S110 D1）。896年而止：镇海节度使钱镠围越州，董昌去伪号（“今复为节度使”），保子城，'
                       '896年五月为伪诏所诱出降，押赴杭州途中被杀；钱镠遂兼镇海、镇东两军（《新唐书》卷二百二十五下）。据七州约十五月（I3）。' + T_D[1]}],
    phases=[P(895, 896, 'Great Yue Luoping', '大越罗平',
              'Short phase: the whole polity. From the enthronement at Yuezhou (895): Dong Chang\'s court of the "Sage", allied with Yang Xingmi against Qian Liu, until the fall of Yuezhou (896).',
              '短阶段：政权全期。自越州即位（895年）起：董昌“圣人”之朝，结杨行密以拒钱镠，至896年越州陷。')],
    src=W + ';' + X225, reason='S110 (proclaimed state, S107 rule)')
d.add_name(LUOPING, 'official', 'Great Yue Luoping', '大越罗平', source=X225, note_en='The state name proclaimed at Yuezhou (895), after the Luoping bird of the omens', note_zh='895年于越州所建国号，取“罗平鸟”之谶')
attr(LUOPING, 'capital', 'place.kuaiji', 'seat', 895, 896, src=X225, nen='Yuezhou (Kuaiji), the seat of the Weisheng army; the bedchamber renamed Mingguang Hall', nzh='越州（会稽），威胜军治所；以州寝为明光殿')
han_court(LUOPING, 895, 896, X225, 'An emperor styled "the Sage" with chancellors and the hundred offices; signed his own edicts', '称帝，号“圣人”，置宰相百官；制诏自署名')
add(LUOPING, 'Dong Chang', '董昌', 895, 896, src=W + ';' + X225, alt_en='The Sage', alt_zh='圣人',
    nen='Militia commander of Lin\'an; held Hangzhou (883) and Yuezhou (886), governor of Weisheng (887), Prince of Longxi; emperor of Great Yue Luoping (895); killed after surrendering to Qian Liu (896)',
    nzh='临安土团将；据杭州（883年）、越州（886年），威胜军节度使，陇西郡王；895年称帝，国号大越罗平；896年降钱镠后被杀')
d.add_relation(LUOPING, WUYUE, 'merged_into', start=896, source=X225, note_en='Qian Liu took Yuezhou and held Zhendong with Zhenhai', note_zh='钱镠取越州，兼镇海、镇东两军')
ev('Dong Chang\'s proclamation of Luoping', '董昌称帝', 'evt.revolt', 895, 895, [(LUOPING, 'party', 'start'), (TANG, 'affected')],
   'Refused the title of King of Yue, Dong Chang took the throne at Yuezhou as "the Sage" of Great Yue Luoping, with the era Tiance.',
   '董昌以朝廷不封越王，于越州即伪位，国号大越罗平，建元天册，自称“圣人”。', src=W + ';' + X225)
ev('Qian Liu\'s campaign against Dong Chang', '钱镠讨董昌', 'evt.war', 895, 896, [(LUOPING, 'affected', 'end'), (WUYUE, 'party')],
   'Qian Liu, made commander against Dong Chang by the court, besieged Yuezhou while Yang Xingmi took Suzhou to help Dong; Gu Quanwu took the city and Dong Chang was killed.',
   '钱镠受诏为浙东招讨使，围越州；杨行密取苏州以救之；顾全武克越州，董昌被杀。', src=W + ';' + X225)
M(ids(LUOPING)[0], 50, 895, 'estimate', 'enwiki;' + X225, 1.5, 895,
  'Estimate: the seven prefectures of the Zhedong (Weisheng) circuit (Yue, Ming, Tai, Wen, Wu, Qu, Chu), about 50 thousand km² of eastern Zhejiang (§7b; '
  'no Cliopatria polygon). ' + DENS_N,
  '估计：浙东（威胜）七州（越、明、台、温、婺、衢、处），浙东约5万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
rate(LUOPING, [dict(
    econ=C_('Tribute to the court three times the levy; salt monopoly lifted; grain reserves of three million hu.', '贡献常参倍；罢榷盐；败时犹积粮三百万斛。'),
    mil=G('D', 'Lost Yuezhou to Qian Liu within fifteen months, his generals surrendering.', '十五月而越州为钱镠所破，诸将多降。'),
    cult=C_('Presented the Pei family library to the court\'s archive.', '献越民裴氏藏书以补秘书之亡。'),
    tech=C_('The standard technology of Tang China.', '唐代中国通行之技术。'),
    gov=G('D', 'Lawsuits settled by dice; officials chosen by dice.', '民讼掷博决之，用人亦取胜者。'),
    soc=G('D', 'Whole clans executed for small faults; "the ground was red".', '小过辄夷族，“地为之赤”。'))])

# ================================================================== 3. Kumo Xi, c. 755–c. 885 (D3)
X(name_en='Xi under the Raole and Fengcheng area commands', name_zh='饶乐、奉诚都督府时期之奚', start=648, end=755, outcome='i5_v3', related_polity_id=TANG,
  source='enwiki;' + J199 + ';' + X219,
  reason_en='The five Xi tribes under a chief (Kedu-zhe) whom Tang made governor of the Raole Area Command (648), with prefects for the tribes, '
            'under the Yingzhou commandery; under Qapaghan 696–714, then again Tang governors and princesses (Li Dapu 717, Lusu 722), coerced into '
            'the Turks by Ketuyu (730), and from 735 kings installed or deposed by Tang (Li Shi at Guiyi, Pogu as Prince Zhaoxin 746) and An Lushan, who '
            'killed the king Li Riyue. Its wars were its overlords\' or revolts (I5 V1/V3); the independent Xi are counted from the An Lushan Rebellion (S110 D3)',
  reason_zh='奚五部，648年可度者内附，唐置饶乐都督府，各部置刺史，隶营州；696—714年附于默啜，其后复为唐之都督并和亲（717年李大酺、722年鲁苏），'
            '730年为可突于胁降突厥，735年后诸王为唐及安禄山所立所废（李诗归义州、746年婆固昭信王），安禄山诛其君李日越。其战事乃宗主之役或叛乱（I5 V1/V3）；'
            '独立之奚自安史之乱起计（S110 D3）')
XI = None
if SW['D3'] == 'a':
    XI = newp('xi', fields={'name_en': 'Xi', 'name_zh': '奚', 'founder_en': '', 'founder_zh': ''},
        spans=[{'start': '755', 'end': '885', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': W + ';' + J199 + ';' + X219,
                'note_en': 'From the An Lushan Rebellion (c. 755): the Fanyang command that had installed and killed Xi kings turned on the Tang, and the Xi '
                           'kept their own kings, sending their own missions ("twelve in the Zhide and Dali eras", Xin Tangshu ch. 219). A king held court with '
                           'a guard of five hundred over five tribes, each under an irkin (俟斤), with "30,000 troops" (Jiu Tangshu ch. 199b). It passes I1 and '
                           'I5 as the Yaonian Khitan did (S108 D2 a; S110 D3 a): its own wars — the raid on Zhenwu with the Shiwei (788), the war with Lulong '
                           '(795, 830), the revolt of the northern hills crushed by Zhang Zhongwu (847) — and kings succeeding in their own line ("Meiluo, '
                           'heir to the title Prince Guicheng", 806); the Tang titles, tribute and ties with the Uyghurs were nominal. Ends c. 885: as the '
                           'Khitan grew strong "the Xi dared not resist, and the whole people became their subjects" (Xin Tangshu ch. 219), under the khagan Qinde '
                           'in the Guangqi era (885–888), when the Khitan "raided the Xi and Shiwei and made all the small tribes serve them"; the chief Quzhu '
                           'led a branch to the hills north of Guizhou, the Western Xi (a G4 candidate). Certainty probable: four kings are named in 130 years. '
                           'Evidence tier A (I4 v1.24): first contemporary record of the period 756 (Tang court records used by the Tang histories).',
                'note_zh': '自安史之乱起（约755年）：曾立废奚王之范阳军叛唐，奚自立其王，自遣使朝贡（“至德、大历间十二”，《新唐书》卷二百一十九）。王牙中常五百人持兵'
                           '自卫，统五部，部置俟斤一人，“胜兵三万余人”（《旧唐书》卷一百九十九下）。依遥辇契丹之例（S108 D2 a；S110 D3 a）符合I1、I5：自行征战——'
                           '788年与室韦攻振武，795、830年与卢龙交战，847年北部诸山奚叛为张仲武所破——王位自相承袭（806年“襲歸誠王梅落”）；唐之官爵、朝贡及与回鹘之'
                           '往来为名义关系。约885年而止：契丹方强，“奚不敢亢，而举部役属”（《新唐书》卷二百一十九），即钦德可汗光启间（885—888年）“钞奚、室韦，'
                           '小小部种皆役服之”；酋长去诸引别部保妫州北山，是为西奚（G4待选）。确定性probable：百三十年间仅四王名可考。证据等级A（I4 v1.24）：'
                           '本期最早同时代记载为756年（两《唐书》所据唐朝廷记录）。'}],
        phases=[P(755, 847, 'From the An Lushan Rebellion', '自安史之乱',
                  'From the An Lushan Rebellion (c. 755): the Xi kings between Tang, Lulong and the Uyghurs, raiding Zhenwu (788), until Zhang Zhongwu\'s campaign (847).',
                  '自安史之乱（约755年）起：奚王周旋于唐、卢龙、回鹘之间，788年寇振武，至847年张仲武之役。'),
                P(847, 885, 'From Zhang Zhongwu\'s campaign', '自张仲武之役',
                  'From the defeat of the northern hills by Zhang Zhongwu (847): the kings Tudongsu and others under growing Khitan pressure, until the Khitan subjugation (c. 885).',
                  '自847年张仲武破北部诸山奚起：突董苏诸王受契丹日逼，至约885年为契丹所役属。')],
        src=W + ';' + J199 + ';' + X219, reason='S110 screening (Kumo Xi), D3 a')
    d.add_name(XI, 'historiographic', 'Kumo Xi', '库莫奚', source=X219, note_en='"Kumo Xi" under the Northern Wei; the Sui dropped "Kumo"', note_zh='元魏时称库莫奚，至隋去“库莫”')
    attr(XI, 'capital', 'place.itinerant', 'seat', 755, 885, src=X219 + ';' + J199, nen='The king\'s camp of felt tents and wagons on the Tuhezhen (Laoha) River, in summer at the Lengxing hills', nzh='王牙毡庐环车为营，多依土护真水，盛夏徙保冷陉山')
    attr(XI, 'ethnic_group', 'eth.xi', 'ruling', 755, 885, src=X219, nen='The five tribes: Ahui, Chuhe, Aoshi, Duji and Yuansizhe (Xin Tangshu)', nzh='五部：阿会、处和、奥失、度稽、元俟折（《新唐书》）')
    attr(XI, 'religion', 'rel.tengrism', 'official', 755, 885, cert='probable', src='enwiki;' + X219, nen='"The same customs as the Turks" (Xin Tangshu); no cult is described', nzh='“与突厥同俗”（《新唐书》）；祭祀无载')
    attr(XI, 'government_type', 'gov.confed.tribal', '', 755, 885, src=X219 + ';' + J199, nen='A king with a standing guard over five tribes, each under an irkin', nzh='王统五部，部置俟斤，牙中常五百人持兵')
    for args in [
            ('Meiluo', '梅落', 806, 806, 'floruit', 'floruit', 'Prince Guicheng', '归诚王', '', 'Came to court in person (806), "heir to the title Prince Guicheng", made acting Minister of Works; then secretly allied with the Uyghurs and Shiwei against Zhenwu',
             '806年亲入朝，“襲歸誠王”，加检校司空；后阴结回鹘、室韦犯振武', W + ';' + J199 + ';' + X219),
            ('Ruje', '茹羯', 830, 830, 'floruit', 'floruit', '', '', 'disputed', 'Called "its commander" (帥); captured by Li Zaiyi of Lulong after a raid (830) and given a Tang general\'s rank; whether he was king is unclear',
             '称“其帅”；830年寇边，为卢龙李载义所缚献，授右骁卫将军；是否为王不详', W + ';' + X219),
            ('Tudongsu', '突董苏', 868, 868, 'floruit', 'floruit', '', '', '', '"Its king" who sent the great commander Sage to court (868); the last named king before the Khitan subjugation',
             '“其王”，遣大都督萨葛入朝（868年）；契丹役属前最后可考之王', W + ';' + X219)]:
        en, zh, s, e, sp, ep, aen, azh, cert, nen, nzh, src = args
        add(XI, en, zh, s, e, title='title.king_wang', sp=sp, ep=ep, alt_en=aen, alt_zh=azh, cert=cert, nen=nen, nzh=nzh, src=src)
    d.add_relation(XI, TANG, 'vassal_of', start=755, end=885, certainty='probable', source=X219 + ';' + J199, note_en='Nominal: tribute missions and Tang titles (Raole governor, Prince Guicheng)', note_zh='名义上：朝贡及唐之官爵（饶乐都督、归诚王）')
    d.add_relation(XI, KHITAN, 'merged_into', start=885, source=X219, note_en='"The whole people became their subjects" under Qinde; the Western Xi split away under Quzhu', note_zh='钦德时“举部役属”；去诸别为西奚')
    d.link_event('E00369', XI, 'affected', marks='start', note_en='The rebellion ended the Fanyang command\'s hold over the Xi kings', note_zh='安史之乱终止范阳对奚王之控制', source='enwiki;' + X219)
    ev('Xi and Shiwei raid on Zhenwu', '奚、室韦寇振武', 'evt.invasion', 788, 788, [(XI, 'party'), (TANG, 'affected')],
       'The Xi and Shiwei attacked Zhenwu, seized the court\'s envoy and plundered people and herds (seventh month of 788).',
       '奚与室韦攻振武，执诏使，大掠人畜而去（788年七月）。', src=W + ';' + J199 + ';' + X219)
    ev('Zhang Zhongwu\'s campaign against the Xi', '张仲武破奚', 'evt.war', 847, 847, [(XI, 'affected', 'phase'), (TANG, 'party')],
       'When the Xi of the northern hills revolted, Zhang Zhongwu of Lulong captured their chiefs, burnt 200,000 tents and took 70,000 sheep and cattle.',
       '北部诸山奚悉叛，卢龙张仲武禽其酋渠，烧帐落二十万，取羊牛七万。', src=W + ';' + X219)
    ev('Khitan subjugation of the Xi', '契丹役属奚', 'evt.annexation', 885, 888, [(XI, 'affected', 'end'), (KHITAN, 'party')],
       'Under the khagan Qinde the Khitan raided the Xi and Shiwei and made the small tribes serve them; the Xi chief Quzhu led a branch away, the Western Xi.',
       '钦德可汗时契丹钞奚、室韦，小部皆役服之；奚酋去诸引别部内附，是为西奚。', src=W + ';' + X219, start_precision='circa')
    PN = ' The tribes are counted with the king (§7b); the Xi\'s own subjects, if any, are not recorded.'
    PZ = '诸部随王计（§7b）。'
    for sid, a, ay, p, py, nen, nzh in zip(ids(XI), (100, 90), (800, 860), (0.2, 0.18), (800, 860),
            ('Estimate: the five tribes on the Tuhezhen (Laoha) and upper Luan rivers, between the Khitan and the Youzhou frontier, west to Lake Daluo (about 100 thousand km²; no Cliopatria polygon). "30,000 troops" (Jiu Tangshu) suggest about 0.2 million people.',
             'Estimate: the same lands, reduced by the defeat of 847 and Khitan pressure (about 90 thousand km²).'),
            ('估计：五部居土护真水及滦河上游，介于契丹与幽州塞之间，西抵大洛泊（约10万平方公里；Cliopatria无多边形）。“胜兵三万余人”（《旧唐书》），约二十万口。',
             '估计：同一地域，847年败后又受契丹之逼而缩（约9万平方公里）。')):
        M(sid, a, ay, 'estimate', 'enwiki;' + J199, p, py, nen + PN + ' ' + DENS_N, nzh + PZ + DENS_Z)
    CULT = C_('No cultural work of its own in the record; no script.', '史无本族之文化建树；无文字。')
    TECH = C_('Herding and hunting with millet stored in pits.', '畜牧射猎，种穄窖藏。')
    rate(XI, [
        dict(econ=C_('Herds and hunting, no taxes; tribute and trade at Youzhou.', '畜牧射猎，无赋入；朝贡互市于幽州。'),
             mil=C_('Raided Zhenwu (788); 60,000 repulsed by Youzhou (795).', '788年寇振武；795年幽州却其六万之众。'),
             cult=CULT, tech=TECH, gov=C_('A king with a guard of 500 over five tribal irkins.', '王牙五百人持兵，统五部俟斤。'),
             soc=C_('No record of its treatment of the people.', '史无治民之记。')),
        dict(econ=C_('Herds and hunting; 70,000 head taken by Lulong (847).', '畜牧射猎；847年为卢龙掠羊牛七万。'),
             mil=G('D', 'Crushed by Zhang Zhongwu (847); subjected by the Khitan without recorded resistance.', '847年为张仲武所破；契丹役属之，不敢抗。'),
             cult=CULT, tech=TECH, gov=C_('Kings still sent envoys; a branch split away as the Western Xi.', '诸王仍遣使；别部分出为西奚。'),
             soc=C_('No record of its treatment of the people.', '史无治民之记。'))])
else:
    X(name_en='Xi (Kumo Xi), after the An Lushan Rebellion', name_zh='奚（库莫奚），安史之乱以后', start=755, end=885, outcome='defer', related_polity_id=KHITAN,
      source='enwiki;' + J199 + ';' + X219,
      reason_en='A king with a guard over five tribes, own raids (788) and tribute missions, until the Khitan subjugation in the Guangqi era; but only four '
                'kings are named in 130 years and the Uyghur ties are unclear (S110 D3 b); to be revisited at the Stage 3 close',
      reason_zh='王统五部，自行寇掠（788年）、朝贡，至光启间为契丹所役属；然百三十年间仅四王名可考，与回鹘之关系不明（S110 D3 b）；待第三阶段收尾复核')

# ================================================================== 4. Shiwei and Heishui Mohe (screening)
X(name_en='Shiwei', name_zh='室韦', start=631, end=907, outcome='non_polity', related_polity_id=KHITAN, source='enwiki;' + J199 + ';' + X219,
  reason_en='"The country has no ruler, only great chiefs called mohedu" (Xin Tangshu ch. 219; Jiu Tangshu: seventeen hereditary chiefs) over more '
            'than twenty tribes of a few hundred to a few thousand households that "did not submit to one another, so they never became a strong state"; '
            'they gathered to hunt or raid (788) and dispersed. Subject to the Turks, later raided and subjected by the Khitan under Qinde. A people, not a polity',
  reason_zh='“其国无君长，惟大酋，皆号莫贺咄”（《新唐书》卷二百一十九；《旧唐书》作大首领十七人，世管摄之），分部二十余，小或千户、大数千户，“不相臣制，'
            '故虽猛悍喜战，而卒不能为强国”；弋猎、寇掠（788年）则相聚，事毕即散。先附突厥，后为钦德时之契丹所钞掠役服。族群而非政权')
if SW['D4'] == 'a':
    X(name_en='Heishui Mohe', name_zh='黑水靺鞨', start=622, end=830, outcome='non_polity', related_polity_id=BALHAE, source='enwiki;' + X219,
      reason_en='The Mohe "were split into dozens of tribes whose chiefs each governed themselves"; the Heishui, the strongest, formed sixteen '
                'settlements in a northern and a southern group under a hereditary chief titled da mofu manduo, with no writing. Tang made their land the '
                'Heishui Area Command (726) with a Tang administrator "to oversee it" and a Tang name for its governor (Li Xiancheng); no war or treaty of '
                'their own is recorded beyond tribute, and "after Balhae grew strong, the Mohe all became its subjects" (under Dae Inseon, 818–830). '
                'A people under chiefs, not a polity (S110 D4 a)',
      reason_zh='靺鞨“离为数十部，酋各自治”；黑水最强，分十六落，以南北称，“其酋曰大莫拂瞒咄，世相承为长”，无书契。726年唐以其地置黑水府，以部长为都督、刺史，'
                '“朝廷为置长史监之”，赐都督姓名李献诚；除朝贡外无自主战和之记载，“后渤海盛，靺鞨皆役属之”（大仁秀时，818—830年）。有酋长之族群而非政权（S110 D4 a）')
else:
    X(name_en='Heishui Mohe', name_zh='黑水靺鞨', start=622, end=830, outcome='defer', related_polity_id=BALHAE, source='enwiki;' + X219,
      reason_en='Sixteen settlements under a hereditary chief (da mofu manduo) and a Tang area command (726) until Balhae subjected them (818–830); '
                'whether the chief ruled the settlements as a state is not recorded (S110 D4 b); to be revisited at the Stage 3 close',
      reason_zh='十六落，有世袭之大莫拂瞒咄，726年唐置黑水府，至大仁秀时（818—830年）为渤海所役属；其酋是否以国家统治诸落无记载（S110 D4 b）；待第三阶段收尾复核')

d.save()
print('S110 switches', SW, 'new polities', NEW)
