"""S109 — S3-G01-G3c: East Asia gap-filling 617–907, part 3: the autonomous circuits of the mid-Tang (763–922) under the S108 D5 rule.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S109-G01-G3c.md. Template: changes/S108_G01_G3b.py.

Rule (S108 D5 a, decided): a circuit is a polity from the year its governors held it with their own army, administration and revenue and
the court could no longer appoint or remove them (succession settled inside the circuit; court confirmation a formality), the I1 test of
the Tahirids, Guiyi (S96) and S97 D1. Counted while that lasts; years when the court really appointed are gaps or ends (§3.3/§3.3a, a gap
only when it lasts about a year or more). Changes of house by mutiny are phases where they last (R2 internal). Titles (the Four Kings
782–784, Li Xilie's emperorship 784–786) are names and ruler-row splits.

Reference list (as the era-name table in S107): the Fanzhen monographs of the Xin Tangshu, ch. 210–214, which by their own preface take
"those who acted on their own or passed their circuits by inheritance" (擅兴若世嗣者): Weibo, Zhenji (Chengde), Lulong, Zi-Qing (Pinglu),
Cang-Jing (Henghai), Xuanwu, Zhangyi (Huaixi) and Zelu; plus the two other members of the bloc of 763 that ch. 213 names with them
(Xue Song of Xiangwei, Liang Chongyi of Shannan East). Under I6 F1 the circuits are a system under Tang, but fewer than ten pass at once
before 875, so each is tested on its own.

G3c was split by size (S88): the late-Tang regional regimes after 875 (Qin Zongquan, Dong Chang, Dingnan before 982, Xuanwu under Zhu Wen,
Yiwu under the Wang, Pinglu under the Wang, Tianping/Taining, Hezhong …), with an I6 count, and the screening of the Kumo Xi, Shiwei and
Heishui Mohe go to G3d.

New polities: Weibo, Xiangwei, Shannan East, Pinglu, Huaixi (with Li Xilie's Chu), Henghai (D3), Xuanwu (D4), Zelu (D5).
Extended: Chengde (P00386, was "Zhao", from 910 back to 763) and Lulong (P00366, was "Yan", from 897 back to 763).

Switches (recommendation first; see the report):
  D1 Weibo ends: 'a' 906 (Luo Shaowei massacred his own Yaya army with Zhu Quanzhong's troops; thereafter "no more than a prefect",
     Xin Tangshu ch. 210) | 'b' 912 (Later Liang removed Luo Zhouhan and installed Yang Shihou).
  D2 Chengde's interruption: 'a' gap 818–821 (Wang Chengzong's submission: hostages, De and Di surrendered, taxes, court-appointed
     officials — the Weibo 812 model) | 'b' no gap (only Tian Hongzheng's appointment, 820–821, under a year: §3.3a).
  D3 Henghai under the Cheng house (782–818): 'a' a polity | 'b' i1 (a loyalist circuit that let the court appoint a prefect, 787).
  D4 Xuanwu under Liu Xuanzuo's heirs (792–799): 'a' a polity | 'b' i1 (seven years of a mutinous army, not a regime).
  D5 Zelu under the Liu (825–844): 'a' a polity | 'b' i1 (an inner circuit whose succession the court allowed for bribes in 825 and
     refused successfully in 843).

Run from the repo root:  python changes/S109_G01_G3c.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S109_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S109')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
TANG, LLIANG, LTANG = 'P00266', 'P00379', 'P00395'
CHENGDE, LULONG = 'P00386', 'P00366'
X210, X211, X212, X213, X214 = 'xintangshu210_ws', 'xintangshu211_ws', 'xintangshu212_ws', 'xintangshu213_ws', 'xintangshu214_ws'

WS_NOTE = 'Read in full in the built-in browser on 2026-11-10 (the web fetch tool cannot reach zh.wikisource)'
for sid, ch, part in [(X210, 210, 'Fanzhen: Weibo (藩镇魏博)'), (X211, 211, 'Fanzhen: Zhenji (藩镇镇冀)'), (X212, 212, 'Fanzhen: Lulong (藩镇卢龙)'),
                      (X213, 213, 'Fanzhen: Zi-Qing and Henghai (藩镇淄青横海)'), (X214, 214, 'Fanzhen: Xuanwu, Zhangyi and Zelu (藩镇宣武彰义泽潞)')]:
    d.add_source(sid, f'Ouyang Xiu et al., Xin Tangshu (新唐书), ch. {ch}, {part}, read on Chinese Wikisource',
                 f'https://zh.wikisource.org/wiki/新唐書/卷{ch}', '2026-11-10', WS_NOTE)

# ------------------------------------------------------------------ vocabulary: places
PLACES = [
    dict(id='place.qingzhou_tang', en='Qingzhou', zh='青州', modern_en='Qingzhou', modern_zh='青州', country='CHN',
         note_en='Tang Qingzhou, the first seat of the Zi-Qing (Pinglu) Circuit (762–778); modern Qingzhou, Shandong.',
         note_zh='唐青州，淄青平卢节度使初治（762—778年）；今山东青州。', req='Qingzhou'),
    dict(id='place.yunzhou_tang', en='Yunzhou', zh='郓州', modern_en='Dongping County', modern_zh='东平县', country='CHN',
         note_en='Tang Yunzhou, the seat of the Zi-Qing Circuit from Li Zhengji\'s move (c. 778) to 819; the point is that of Dongping County (approximate).',
         note_zh='唐郓州，李正己徙治（约778年）至819年之淄青治所；坐标取东平县（近似）。', req='Dongping County'),
    dict(id='place.cangzhou_tang', en='Cangzhou', zh='沧州', modern_en='Cang County', modern_zh='沧县', country='CHN',
         note_en='Tang Cangzhou, the seat of the Henghai Circuit; the Tang city lay in modern Cang County (approximate).',
         note_zh='唐沧州，横海军治所；唐城在今沧县（近似）。', req='Cang County'),
    dict(id='place.luzhou_tang', en='Luzhou', zh='潞州', modern_en='Changzhi', modern_zh='长治', country='CHN',
         note_en='Tang Luzhou (Shangdang), the seat of the Zelu (Zhaoyi) Circuit; modern Changzhi, Shanxi.',
         note_zh='唐潞州（上党），泽潞（昭义）节度使治所；今山西长治。', req='Changzhi')]
if SW['D3'] != 'a':
    PLACES = [p for p in PLACES if p['id'] != 'place.cangzhou_tang']
if SW['D5'] != 'a':
    PLACES = [p for p in PLACES if p['id'] != 'place.luzhou_tang']
for pl in PLACES:
    req = pl.pop('req')
    d.add_term('places', source='enwiki', **pl)
    d.request_wikidata('places', pl['id'], req)

# ------------------------------------------------------------------ helpers (as S108)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': 'CHN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.jiedushi', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role='monarch', title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def std_attrs(pid, s, e, cap, src, eth=None):
    """The attribute set used for Zhao and Yan (S97) and Guiyi (S96): capital, ruling people, Literary and Middle Chinese, folk religion,
    Confucianism, autocratic monarchy (the governor ruled as a hereditary or army-chosen prince; Appendix B)."""
    for c in cap:
        attr(pid, 'capital', c[0], 'seat', c[1], c[2], primary=c[3] if len(c) > 3 else 'true', src=src, nen=c[4] if len(c) > 4 else '',
             nzh=c[5] if len(c) > 5 else '')
    for x in (eth or [('eth.han', s, e, '', '')]):
        attr(pid, 'ethnic_group', x[0], 'ruling', x[1], x[2], src=src, nen=x[3], nzh=x[4])
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src='enwiki')
    attr(pid, 'language', 'lang.middle_chinese', 'official', s, e, primary='false', src='enwiki')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, src='enwiki')
    attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, src='enwiki')
    attr(pid, 'government_type', 'gov.mon.absolute', '', s, e, src=src,
         nen='A Tang circuit ruled by a governor whom its own army chose or whose heir it accepted (S108 D5); the court confirmed him',
         nzh='唐之藩镇，节帅由本镇军队拥立或世袭，朝廷但授旌节（S108 D5）')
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
def rate_ids(phs, grades, pid=None):
    assert len(phs) == len(grades), (phs, len(grades))
    for sid, g in zip(phs, grades):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if pid and any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
def rate(pid, grades):
    rate_ids(ids(pid), grades, pid)
def ext_attrs(pid, segs, prim, cap, src):
    """Attribute rows for the years added to an existing polity, one row per span segment (V10); the longest segment is primary (V8),
    and the existing rows of the Five Dynasties span become non-primary."""
    for (s0, e0) in segs:
        pr = 'true' if (s0, e0) == prim else 'false'
        attr(pid, 'capital', cap[0], 'seat', s0, e0, primary=pr, src=src, nen=cap[1], nzh=cap[2])
        for a_, v, r_, p2 in [('language', 'lang.literary_chinese', 'official', pr), ('language', 'lang.middle_chinese', 'official', 'false'),
                              ('religion', 'rel.chinese_folk_religion', 'official', pr), ('ideology', 'ideo.confucianism', 'official', pr)]:
            attr(pid, a_, v, r_, s0, e0, primary=p2, src='enwiki')
        attr(pid, 'government_type', 'gov.mon.absolute', '', s0, e0, primary=pr, src=src,
             nen='A Tang circuit ruled by a governor whom its own army chose or whose heir it accepted (S108 D5); the court confirmed him', nzh='唐之藩镇，节帅由本镇军队拥立或世袭，朝廷但授旌节（S108 D5）')
    for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid and a['is_primary'] == 'true' and int(a['start'] or 0) >= 897]:
        d.set_attribute(pid, a['attribute'], a['value_id'], a['role'], a['start'], source='enwiki', reason='the earlier circuit years are primary (S109)', is_primary='false')
DENS_N = 'Population estimate: no count survives (the circuits did not report their households to the court); an order of magnitude from the number of prefectures (D11).'
DENS_Z = '人口估计：无数可考（诸镇户口不申朝廷）；据州数所估之数量级（D11）。'
D5_EN = ('Counted under the S108 D5 rule (the I1 test of the Tahirids, Guiyi and S97 D1): the circuit kept its own army, appointed its own officials '
         'and kept its revenue ("自署文武将吏，私贡赋"), its governors were chosen by its army or succeeded by inheritance, and the court\'s '
         'confirmation was a formality; the Tang titles, calendar and tribute were a nominal tie (I1).')
D5_ZH = ('依S108 D5之规则（塔希尔王朝、归义军及S97 D1所用之I1检验）计入：本镇自有军队，“自署文武将吏，私贡赋”，节帅由本镇军队拥立或父子相袭，'
         '朝廷授节徒具形式；唐之官号、正朔及贡献为名义关系（I1）。')
def TIER(y):
    return (f'Evidence tier A (I4 v1.24): first contemporary record {y} (Tang court records used by the Tang histories).',
            f'证据等级A（I4 v1.24）：最早同时代记载为{y}年（两唐书所据唐朝廷记录）。')
FZ = lambda ch: (f'The Xin Tangshu (ch. {ch}) counts it among the Fanzhen, "those who acted on their own or passed their circuits by inheritance".',
                 f'《新唐书》（卷{ch}）列入《藩镇传》，即“擅兴若世嗣者”。')
SETTLE_EN = ('From the settlement of 763: after Shi Chaoyi\'s death the Yan generals submitted, and at Pugu Huai\'en\'s request the court let them keep '
             'their armies and prefectures with iron charters (Xin Tangshu ch. 210–212)')
SETTLE_ZH = '自763年之安置起：史朝义死，燕将降唐，仆固怀恩奏请分帅河北，各领旧部州县，赐铁券（《新唐书》卷二百一十至二百一十二）'
# The settlement of 763: one event marking the starts of the four polities of 763 (Weibo, Chengde, Lulong, Xiangwei)
SETTLE_LINKS = []

# ================================================================== 1. Weibo, 763–812, 822–906 (D1)
WE = 906 if SW['D1'] == 'a' else 912
T_W = TIER(763)
END_W_A = ('Ends 906: Luo Shaowei, with troops sent by Zhu Quanzhong, massacred his own Yaya army (some eight thousand households), and Zhu\'s army put '
           'down the mutinies that followed; thereafter Weibo was "held in check by Quanzhong, no more than a prefecture" (比州刺史矣, Xin Tangshu '
           'ch. 210), Zhu\'s client and supplier, and Later Liang removed Luo Shaowei\'s son in 912 (S109 D1 a).')
END_W_B = ('Ends 912, when Later Liang removed Luo Shaowei\'s son Luo Zhouhan and installed its general Yang Shihou; the massacre of the Yaya army '
           'with Zhu Quanzhong\'s troops (906) left the Luo in office, and Luo Zhouhan succeeded his father (910) inside the circuit (S109 D1 b).')
END_W_AZ = ('906年而止：罗绍威借朱全忠之兵，尽诛本镇牙军（凡八千族），朱军又平其后之兵变；自是魏博“为全忠牵制，比州刺史矣”（《新唐书》卷二百一十），'
            '为朱氏之附庸与转输，912年后梁复废其子（S109 D1 a）。')
END_W_BZ = ('912年后梁废罗绍威之子罗周翰、以其将杨师厚代之而止；906年借朱全忠之兵诛牙军后罗氏仍在任，910年周翰继父于镇内（S109 D1 b）。')
WEIBO = newp('weibo', fields={'name_en': 'Weibo', 'name_zh': '魏博', 'founder_en': 'Tian Chengsi', 'founder_zh': '田承嗣', 'enwiki': 'Weibo (Tang dynasty)'},
    spans=[{'start': '763', 'end': '812', 'certainty': 'certain', 'source': W + ';' + X210,
            'note_en': SETTLE_EN + ': Tian Chengsi, who had delivered Shi Chaoyi\'s family to Pugu Yang at Mozhou, was made governor of Wei, Bo, De, Cang and '
                       'Ying (763). He counted the households, levied heavy taxes, raised an army of 100,000 with a guard of 10,000 (the Yaya army), '
                       '"appointed his own officials and kept the revenue", and never "faced north to the Son of Heaven"; he took Xiangwei (775) and twice '
                       'defied imperial coalitions (775, 776), and on his death (779) his nephew Tian Yue succeeded, "the first hereditary succession of a '
                       'circuit" (Xin Tangshu ch. 210). ' + D5_EN + ' ' + FZ(210)[0] + ' Ends 812 with a dependency gap (§3.3a): after Tian Ji\'an\'s death '
                       'the army set aside his child Tian Huaijian and chose Tian Xing (Tian Hongzheng), who submitted to the court, accepted its officials and '
                       'paid its taxes; the court moved him to Chengde (820) and appointed Li Su and Tian Bu ("forty-nine years in four generations of the '
                       'Tian", ch. 210). ' + T_W[0],
            'note_zh': SETTLE_ZH + '：田承嗣以史朝义妻息降仆固玚于莫州，授魏、博、德、沧、瀛五州节度使（763年）。“计户口，重赋敛”，“有众十万”，选牙兵万人，'
                       '“自署置官吏，图版税入，皆私有之”，“未尝北面天子”；775年夺相卫，两度抗诸道之师（775、776年）；779年卒，从子田悦继之，开藩镇世袭之例（《新唐书》'
                       '卷二百一十）。' + D5_ZH + FZ(210)[1] + '812年而止，为附庸间断（§3.3a）：田季安死，军中废其幼子怀谏，推田兴（田弘正），弘正归朝，请吏输赋；'
                       '820年朝廷徙之成德，以李愬、田布继任（“田氏自承嗣至怀谏，四世，凡四十九年”，卷二百一十）。' + T_W[1]},
           {'start': '822', 'end': str(WE), 'certainty': 'probable' if SW['D1'] == 'a' else 'certain', 'source': W + ';' + X210,
            'note_en': 'After a gap (812–822: Tian Hongzheng\'s submission and the court\'s appointees Li Su and Tian Bu), from Shi Xiancheng\'s mutiny (first month of 822): after Tian Bu\'s army broke up in the campaign against Chengde and he killed himself, '
                       'the soldiers made the Xi officer Shi Xiancheng their commander, "speaking of the old ways of Hebei", and Emperor Muzong, unable to '
                       'act while Lulong and Chengde were in revolt, gave him the governorship. The army then made and unmade its governors: He Jintao (829), '
                       'Han Junxiong (870), Le Yanzhen (883), Zhao Wenbian and Luo Hongxin (888) — "changed four surnames and passed through ten generations", '
                       'and "the Son of Heaven in Chang\'an, the Yaya army in Weifu" (ch. 210). ' + (END_W_A if SW['D1'] == 'a' else END_W_B),
            'note_zh': '经中断（812—822年：田弘正归朝及朝廷所授之李愬、田布）后，自史宪诚之乱起（822年正月）：田布讨成德，军溃自刎，众推奚人史宪诚，“颇言河朔旧事以摇其众”，穆宗以幽、镇方叛，即授节度使。此后牙军'
                       '废立节帅：何进滔（829年）、韩君雄（870年）、乐彦祯（883年）、赵文㺹及罗弘信（888年），“更四姓，传十世”，时语曰“长安天子，魏府牙军”'
                       '（卷二百一十）。' + (END_W_AZ if SW['D1'] == 'a' else END_W_BZ)}],
    phases=[P(763, 812, 'Tian family', '田氏时期',
              'From the settlement of 763: Tian Chengsi and his heirs Tian Yue (King of Wei 782–784), Tian Xu and Tian Ji\'an held seven prefectures with the Yaya army, until Tian Hongzheng\'s submission (812).',
              '自763年之安置起：田承嗣及其后田悦（782—784年称魏王）、田绪、田季安据七州，倚牙兵，至812年田弘正归朝。'),
            P(822, 870, 'Shi Xiancheng and the He family', '史宪诚及何氏时期',
              'From Shi Xiancheng\'s mutiny (822): Shi Xiancheng, then He Jintao (829) and his son and grandson, kept Weibo apart from the court\'s campaigns but sent tribute.',
              '自史宪诚之乱起（822年）：史宪诚，继以何进滔（829年）及其子孙，自立于朝廷征伐之外而贡献不绝。'),
            P(870, 888, 'Han Junxiong to Le Yanzhen', '韩君雄至乐彦祯时期',
              'From the mutiny against He Quanhao (870): Han Junxiong and Han Jian, then Le Yanzhen (883), who built the eighty-li wall of Weizhou, until his deposition (888).',
              '自870年兵变杀何全皞起：韩君雄、韩简，继以乐彦祯（883年），筑魏州罗城周八十里，至888年被废。'),
            P(888, WE, 'Luo family', '罗氏时期',
              'From Luo Hongxin\'s election by the army (888): Weibo between Li Keyong and Zhu Quanzhong, siding with Zhu from 896, '
              + ('until the massacre of the Yaya army (906).' if SW['D1'] == 'a' else 'until Later Liang removed Luo Zhouhan (912).'),
              '自888年牙军推罗弘信起：魏博周旋于李克用与朱全忠之间，896年后附朱氏，' + ('至906年诛牙军。' if SW['D1'] == 'a' else '至912年后梁废罗周翰。'))],
    src=W + ';' + X210, reason='S86 C104 (S108 D5 a)')
SETTLE_LINKS.append(WEIBO)
d.add_name(WEIBO, 'official', 'Wei', '魏', start=782, end=784, source=X210, note_en='Tian Yue\'s kingdom of Wei (Great Ming Prefecture as capital), one of the Four Kings', note_zh='田悦称魏王，以魏州为大名府，四王之一')
d.add_name(WEIBO, 'alternative', 'Tianxiong', '天雄', source=X210, note_en='The army name granted to Tian Chengsi\'s troops and again in 904', note_zh='赐田承嗣军号天雄，904年复赐')
ext_attrs(WEIBO, [(763, 812), (822, WE)], (822, WE) if WE - 822 > 49 else (763, 812), ('place.weizhou', 'Weizhou (Damingfu under Tian Yue)', '魏州（田悦时为大名府）'), X210)
attr(WEIBO, 'ethnic_group', 'eth.han', 'ruling', 763, 812, src=X210)
attr(WEIBO, 'ethnic_group', 'eth.han', 'ruling', 822, WE, primary='false', src=X210, nen='Shi Xiancheng (822–829) was of Xi descent', nzh='史宪诚（822—829年）为奚人后裔')
for r in [('Tian Chengsi', '田承嗣', 763, 779, 'Yan general who surrendered Mozhou (763); Prince of Yanmen; "never faced north to the Son of Heaven"', '以莫州降（763年）之燕将；雁门郡王；“未尝北面天子”'),
          ('Tian Yue', '田悦', 779, 782, 'Nephew of Tian Chengsi, named his successor; King of Wei from the tenth month of 782 (separate row)', '承嗣从子，受遗命知节度事；782年十月称魏王（另行）')]:
    add(WEIBO, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X210)
add(WEIBO, 'Tian Yue', '田悦', 782, 784, title='title.king_wang', alt_en='King of Wei', alt_zh='魏王', src=W + ';' + X210,
    nen='Proclaimed King of Wei with the Four Kings (782); renounced the title at the amnesty of 784 and was killed by his cousin Tian Xu (third month of 784)',
    nzh='782年与诸镇同称王，号魏王；784年大赦去王号，三月为从弟田绪所杀')
for r in [('Tian Xu', '田绪', 784, 796, 'Son of Tian Chengsi; killed Tian Yue and was chosen by the army; married Princess Jiacheng', '承嗣第六子；杀田悦，众推为留后；尚嘉诚公主'),
          ('Tian Ji\'an', '田季安', 796, 812, 'Son of Tian Xu, succeeded at fifteen', '田绪少子，年十五嗣位'),
          ('Tian Huaijian', '田怀谏', 812, 812, 'Child son of Tian Ji\'an; set aside by the army, which chose Tian Hongzheng (eighth month of 812)', '季安幼子；军中废之，推田弘正（812年八月）'),
          ('Shi Xiancheng', '史宪诚', 822, 829, 'Officer of Xi descent made commander by the mutinous army after Tian Bu\'s suicide; killed in a mutiny when he asked to give Weibo to the court', '奚人牙将，田布自刎后为乱军所推；请纳地入朝，为众所杀'),
          ('He Jintao', '何进滔', 829, 840, 'Chosen by the army after Shi Xiancheng\'s death; "the people were at peace with him" for over ten years', '史宪诚死后为众所推；“居魏十馀年，民安之”'),
          ('He Hongjing', '何弘敬', 840, 866, 'Son of He Jintao (originally He Chongshun); took part slowly in the Zelu campaign (844)', '进滔子（本名重顺）；讨刘稹逗留不进（844年）'),
          ('He Quanhao', '何全皞', 866, 870, 'Son of He Hongjing; killed in a mutiny (870)', '弘敬子；870年为乱兵所杀'),
          ('Han Junxiong', '韩君雄', 870, 874, 'Chosen by the mutineers; renamed Han Yunzhong by Emperor Xizong', '乱兵所推；僖宗赐名允中'),
          ('Han Jian', '韩简', 874, 883, 'Son of Han Junxiong; attacked Heyang and Yunzhou during Huang Chao\'s rebellion; died after his defeat at Xinxiang (883)', '君雄子；黄巢乱时攻河阳、郓州；新乡败后疽发背死（883年）'),
          ('Le Yanzhen', '乐彦祯', 883, 888, 'Commander chosen by the army after Han Jian\'s defeat; forced into a monastery and killed in a mutiny (888)', '韩简败后魏人立之；888年军乱，迫为桑门，寻杀之'),
          ('Zhao Wenbian', '赵文㺹', 888, 888, 'Made commander by the mutineers and killed by them within weeks', '乱军推为留后，旋为所杀'),
          ('Luo Hongxin', '罗弘信', 888, 898, 'Officer chosen by the army; defeated Le Congxun and sided with Zhu Quanzhong against Li Keyong', '众推之裨将；败乐从训，后附朱全忠以拒李克用'),
          ('Luo Shaowei', '罗绍威', 898, WE, 'Son of Luo Hongxin; massacred the Yaya army with Zhu Quanzhong\'s help (906); Prince of Ye' + ('; died 910 (Later Liang)' if SW['D1'] == 'a' else ''),
           '弘信子；906年借朱全忠之兵诛牙军；邺王' + ('；910年卒于后梁' if SW['D1'] == 'a' else ''))]:
    add(WEIBO, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X210)
if SW['D1'] != 'a':
    add(WEIBO, 'Luo Zhouhan', '罗周翰', 910, 912, nen='Son of Luo Shaowei and son-in-law of Zhu Quanzhong; expelled by Yang Shihou (912)', nzh='绍威子，朱全忠之婿；912年为杨师厚所逐', src=W + ';' + X210)
d.add_relation(WEIBO, TANG, 'vassal_of', start=763, end=812, certainty='certain', source=X210, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
d.add_relation(WEIBO, TANG, 'vassal_of', start=822, end=min(WE, 907), certainty='certain', source=X210, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
if SW['D1'] == 'a':
    d.add_relation(WEIBO, TANG, 'merged_into', start=906, source=X210, note_en='A client of Zhu Quanzhong, who ruled the Tang court, after the massacre of 906', note_zh='906年诛牙军后为控制唐廷之朱全忠所制')
else:
    d.add_relation(WEIBO, LLIANG, 'vassal_of', start=907, end=912, certainty='certain', source=X210, note_en='Luo Shaowei and Luo Zhouhan under Later Liang', note_zh='罗绍威、罗周翰臣于后梁')
    d.add_relation(WEIBO, LLIANG, 'merged_into', start=912, source=X210, note_en='Later Liang installed Yang Shihou', note_zh='后梁以杨师厚代之')
M(ids(WEIBO)[0], 45, 790, 'estimate', 'enwiki;' + X210, 2.0, 790,
  'Estimate: the seven prefectures of ch. 210 (Wei, Bo, Bei, Xiang, Wei, Ci, Ming), about 45,000 km² of the Hebei plain (§7b; no Cliopatria polygon). ' + DENS_N,
  '估计：卷二百一十所言七州（魏、博、贝、相、卫、磁、洺），河北平原约4.5万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
M(ids(WEIBO)[1], 43, 850, 'estimate', 'enwiki;' + X210, 1.8, 850,
  'Estimate: the six prefectures after 822 (Wei, Bo, Bei, Xiang, Wei, Chan; Ming and Ci went to Zelu). ' + DENS_N,
  '估计：822年后六州（魏、博、贝、相、卫、澶；洺、磁属泽潞）。' + DENS_Z)
M(ids(WEIBO)[2], 42, 880, 'estimate', 'enwiki;' + X210, 1.7, 880, 'Estimate: the six prefectures. ' + DENS_N, '估计：六州。' + DENS_Z)
M(ids(WEIBO)[3], 41, 895, 'estimate', 'enwiki;' + X210, 1.5, 895,
  'Estimate: the six prefectures, ravaged by Li Keyong\'s raids (896–898: "nine in ten of the people died", ch. 210). ' + DENS_N,
  '估计：六州，李克用游兵剽掠（896—898年，“民死十九”，卷二百一十）。' + DENS_Z)
rate(WEIBO, [
    dict(econ=C_('Heavy levies on registered households fed the army; land worked by the old and weak.', '计户口，重赋敛；使老弱耕而壮者在军。'),
         mil=G('B', 'An army of 100,000; withstood two imperial coalitions (775, 781–784).', '有众十万；两度抗诸道之师（775、781—784年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('Hereditary governors with their own officials and registers.', '父子相袭，自署官吏，自有图籍。'),
         soc=C_('Ordinary for the time.', '与时代相当。')),
    dict(econ=C_('Tribute paid while revenue stayed in the circuit.', '贡献不绝而赋入自留。'),
         mil=C_('Kept out of the court\'s wars; joined the Zelu campaign late (844).', '多不预朝廷征伐；讨刘稹逗留后进（844年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=G('D', 'Governors made and killed by the Yaya army: Shi Xiancheng, He Quanhao.', '牙军废立节帅：杀史宪诚、何全皞。'),
         soc=C_('"The people were at peace" under He Jintao.', '何进滔时“民安之”。')),
    dict(econ=C_('The circuit kept its revenue; Le Yanzhen\'s wall built in a month.', '赋入自留；乐彦祯一月筑罗城。'),
         mil=C_('Han Jian took Heyang and lost it; routed at Xinxiang (883).', '韩简取河阳旋失之；败于新乡（883年）。'),
         cult=C_('Le Yanzhen kept the poets Gongcheng Yi and Li Shanfu.', '乐彦祯辟公乘亿、李山甫入幕。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=G('D', 'Three mutinies in eighteen years; the army chose and killed governors.', '十八年三次兵变，牙军废立节帅。'),
         soc=C_('Corvée for the city wall resented.', '筑城役民，人怨其残。')),
    dict(econ=C_('Grain and horses sent to Zhu Quanzhong; land ravaged by Jin raids.', '馈朱全忠粮马；晋兵剽掠境内。'),
         mil=C_('Five defeats by Zhu (891); held Weizhou against Liu Rengong with Zhu\'s help.', '五战皆败于朱（891年）；赖朱援拒刘仁恭。'),
         cult=C_('Luo Shaowei collected ten thousand scrolls and wrote poetry.', '罗绍威聚书万卷，工诗。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('The Luo ruled through the Yaya army until destroying it.', '罗氏倚牙军而治，终诛之。'),
         soc=G('D', '"Nine in ten of the people died" under Jin raids; eight thousand families massacred (906).', '晋兵剽掠，“民死十九”；906年夷八千族。'))])

# ================================================================== 2. Xiangwei (Xue Song), 763–775
T_X = TIER(763)
XIANGWEI = newp('xiangwei', fields={'name_en': 'Xiangwei', 'name_zh': '相卫', 'founder_en': 'Xue Song', 'founder_zh': '薛嵩'},
    spans=[{'start': '763', 'end': '775', 'certainty': 'probable', 'source': W + ';' + X210 + ';' + X213,
            'note_en': SETTLE_EN + ': Xue Song, who held Yecheng (Xiangzhou) for Shi Chaoyi, submitted and was made governor of the six prefectures around '
                       'it (Xiang, Wei, Ming, Xing, Bei, Ci), under the circuit name Zhaoyi. Xin Tangshu ch. 213 names him with Tian Chengsi, Li Baochen, '
                       'Li Zhengji and Liang Chongyi as governors "supporting one another like jaw and cheek"; the four were linked by marriage. ' + D5_EN +
                       ' He is not in the Fanzhen monographs (his biography is in ch. 111, with his grandfather Xue Rengui), and he governed more mildly '
                       'than his neighbours, so the span is probable. Ends 775: after his death (first month of 773) his brother Xue E held the circuit, '
                       'asking for the court\'s commission; the officer Pei Zhiqing drove him out, and Tian Chengsi seized four of the six prefectures '
                       '(first month of 775; Xin Tangshu ch. 210). ' + T_X[0],
            'note_zh': SETTLE_ZH + '：为史朝义守邺城（相州）之薛嵩降唐，授相、卫、洺、邢、贝、磁六州节度使，号昭义。《新唐书》卷二百一十三以之与田承嗣、'
                       '李宝臣、李正己、梁崇义并称“辅牙相倚”，诸镇互为婚姻。' + D5_ZH + '薛嵩不入《藩镇传》（附卷一百一十一薛仁贵传），治较诸镇为和，故存续区间作'
                       '“可能”。775年而止：773年正月嵩卒，弟薛㟧领军求节；牙将裴志清逐㟧，田承嗣袭取六州之四（775年正月；《新唐书》卷二百一十）。' + T_X[1]}],
    phases=[P(763, 775, 'Xue Song and Xue E', '薛嵩、薛㟧时期',
              'Short phase: the whole polity. From the settlement of 763: Xue Song\'s six prefectures around Yecheng, until Tian Chengsi\'s seizure (775).',
              '短阶段：政权全期。自763年之安置起：薛嵩据邺城周围六州，至775年田承嗣袭取。')],
    src=W + ';' + X213, reason='S86 C104 (S108 D5 a; bloc of 763, Xin Tangshu ch. 213)')
SETTLE_LINKS.append(XIANGWEI)
d.add_name(XIANGWEI, 'alternative', 'Zhaoyi Circuit (Xiangzhou)', '昭义军（相州）', source='zhwiki', note_en='The circuit\'s name; the later Zhaoyi at Luzhou is Zelu', note_zh='本镇军号；后之潞州昭义即泽潞')
std_attrs(XIANGWEI, 763, 775, [('place.xiangzhou', 763, 775)], 'enwiki')
add(XIANGWEI, 'Xue Song', '薛嵩', 763, 773, src=W + ';' + X213, nen='Grandson of Xue Rengui; Yan general at Yecheng who submitted (763); Prince of Pingyang; died in the first month of 773', nzh='薛仁贵之孙；守邺城之燕将，763年降唐；平阳郡王；773年正月卒')
add(XIANGWEI, 'Xue E', '薛㟧', 773, 775, src=W + ';' + X210, nen='Brother of Xue Song; held the circuit asking for the commission; driven out by Pei Zhiqing and went over to Tian Chengsi (775)', nzh='薛嵩弟；领军求节；为裴志清所逐，奔田承嗣（775年）')
d.add_relation(XIANGWEI, TANG, 'vassal_of', start=763, end=775, certainty='certain', source=X213, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
d.add_relation(XIANGWEI, WEIBO, 'merged_into', start=775, source=X210, note_en='Tian Chengsi took Xiang, Wei, Ming and Ci; Xing and the rest went to the court', note_zh='田承嗣取相、卫、洺、磁；邢等归朝廷')
M(ids(XIANGWEI)[0], 36, 770, 'estimate', 'enwiki;' + X210, 1.4, 770,
  'Estimate: six prefectures between the Taihang and the Yellow River, about 36,000 km² (§7b; no Cliopatria polygon).7 M. ' + DENS_N,
  '估计：太行与黄河间六州，约3.6万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
rate(XIANGWEI, [dict(econ=C_('No fiscal record beyond the circuit\'s own revenue.', '赋入自留，此外无记载。'),
                     mil=C_('Fought no war of its own; lost to Tian Chengsi without resistance.', '未尝自行征战；为田承嗣所袭而失。'),
                     cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
                     tech=C_('No recorded technical change.', '史无技术变革之记载。'),
                     gov=C_('Said to have governed effectively after the wars.', '史称治理有方。'),
                     soc=C_('"The people were comforted after the lengthy warfare."', '乱后民得休息。'))])

# ================================================================== 3. Chengde (Zhao P00386 extended back to 763; D2)
G2a = SW['D2'] == 'a'
CE1 = 818 if G2a else None
T_C = TIER(763)
d.set_polity(CHENGDE, source=W + ';' + X211, name_en='Chengde', name_zh='成德', qualifier_en='', qualifier_zh='', founder_en='Li Baochen', founder_zh='李宝臣')
NOTE_C1_EN = (SETTLE_EN + ': Li Baochen (Zhang Zhongzhi), who had brought Heng, Zhao, Shen, Ding and Yi over to the Tang, was made governor of the new '
              'Chengde Circuit (763) with "five thousand horse and fifty thousand foot" and was "the strongest east of the mountains"; Li Weiyue '
              'succeeded him (781) against the emperor\'s refusal, and Wang Wujun, who killed him (782), kept the circuit in his own house, as '
              'King of Zhao 782–784 (Xin Tangshu ch. 211). ' + D5_EN + ' ' + FZ(211)[0] + ' ')
NOTE_C1_ZH = (SETTLE_ZH + '：以恒、赵、深、定、易五州归唐之李宝臣（张忠志）授成德军节度使（763年），“马五千，步卒五万”，“雄冠山东”；781年李惟岳违诏'
              '自立，782年王武俊杀惟岳，据镇传其家，782—784年称赵王（《新唐书》卷二百一十一）。' + D5_ZH + FZ(211)[1])
if G2a:
    NOTE_C1_EN += ('Ends 818 with a dependency gap (§3.3a; S109 D2 a): after the fall of Huaixi, Wang Chengzong sent two sons as hostages, gave up De '
                   'and Di, paid taxes and "waited for the Son of Heaven to appoint officials", and after 819 asked the court to fill every post in his '
                   'prefectures; his brother Wang Chengyuan "did not dare to inherit" (820) and the court appointed Tian Hongzheng (ch. 211). ')
    NOTE_C1_ZH += ('818年而止，为附庸间断（§3.3a；S109 D2 a）：淮西平后王承宗遣二子入质，献德、棣二州，“入租赋，待天子署吏”，819年后所领州县官吏'
                   '“皆丐王官”；820年弟承元“不敢世于镇”，朝廷以田弘正代之（卷二百一十一）。')
else:
    NOTE_C1_EN += ('The court\'s own appointee Tian Hongzheng held Zhenzhou only from the tenth month of 820 to his murder in the seventh month of 821, '
                   'under a year, so there is no gap (§3.3a; S109 D2 b); Wang Chengzong\'s submission of 818 (hostages, De and Di, taxes, officials '
                   'appointed by the court) is a nominal tie. ')
    NOTE_C1_ZH += ('朝廷所授之田弘正据镇州仅自820年十月至821年七月遇害，不足一年，不为间断（§3.3a；S109 D2 b）；818年王承宗之归顺（入质、献二州、'
                   '输赋、请吏）为名义关系。')
NOTE_C1_EN += T_C[0]; NOTE_C1_ZH += T_C[1]
NOTE_C2_EN = (('After a gap (818–821: Wang Chengzong\'s submission and the court\'s appointee Tian Hongzheng), from' if G2a else 'From') + ' Wang Tingcou\'s mutiny (seventh month of 821): he killed Tian Hongzheng, took Jizhou and, with Lulong in revolt, held off the armies of '
              'six circuits until the court confirmed him (second month of 822). His house held Chengde for a century, "proud of good relations with '
              'neighbours and fearful of the law" (ch. 211), until Wang Rong broke with Later Liang (910) and was killed in Zhang Wenli\'s mutiny (921). '
              'Ends when Jin took Zhenzhou (922). Under the name Zhao (Wang Rong\'s title of prince) the polity was entered from 910 in S97; '
              'G3c extended it back to 763 (S97 Q2, S108 D5 a).')
NOTE_C2_ZH = (('经中断（818—821年：王承宗归顺及朝廷所授之田弘正）后，' if G2a else '') + '自王廷凑之乱起（821年七月）：杀田弘正，取冀州，与卢龙同叛，抗六镇之师，朝廷乃授以节（822年二月）。王氏据镇凡百年，“重邻好，畏法”'
              '（卷二百一十一），至910年王镕绝后梁、921年死于张文礼之乱。922年晋取镇州而止。S97以王镕之赵自910年起录，G3c上溯至763年（S97 Q2，S108 D5 a）。')
PHA = {'name_en': 'Li Baochen and Li Weiyue', 'name_zh': '李宝臣、李惟岳时期', 'start': '763', 'end': '782'}   # rephase keeps its ID
if G2a:
    d.add_span(CHENGDE, start=763, end=818, certainty='certain', source=W + ';' + X211, note_en=NOTE_C1_EN, note_zh=NOTE_C1_ZH, phase=PHA)
    d.add_span(CHENGDE, start=821, end=910, certainty='certain', source=W + ';' + X211, phase={'name_en': 'Wang Tingcou to Wang Jingchong', 'name_zh': '王廷凑至王景崇时期', 'start': '821', 'end': '883'})
    d.join_spans(CHENGDE, source=W + ';' + X211, reason='Chengde 821–910 continues as Zhao (S108 D5 a)')
    d.set_span(CHENGDE, 2, certainty='certain', source=W + ';' + X211, note_en=NOTE_C2_EN, note_zh=NOTE_C2_ZH)
else:
    d.add_span(CHENGDE, start=763, end=910, certainty='certain', source=W + ';' + X211, phase=PHA)
    d.join_spans(CHENGDE, source=W + ';' + X211, reason='Chengde 763–910 continues as Zhao (S108 D5 a)')
    d.set_span(CHENGDE, 1, certainty='certain', source=W + ';' + X211, note_en=NOTE_C1_EN + ' ' + NOTE_C2_EN, note_zh=NOTE_C1_ZH + NOTE_C2_ZH)
P_C = [P(763, 782, 'Li Baochen and Li Weiyue', '李宝臣、李惟岳时期',
         'From the settlement of 763: Li Baochen\'s six prefectures, and his son Li Weiyue\'s refused succession (781), until Wang Wujun killed him (782).',
         '自763年之安置起：李宝臣据六州，其子惟岳求袭不许（781年），至782年王武俊杀惟岳。'),
       P(782, 818 if G2a else 820, 'Wang Wujun\'s house', '王武俊家族时期',
         'From Wang Wujun\'s killing of Li Weiyue (782): King of Zhao 782–784, then Wang Shizhen and Wang Chengzong, who fought the court twice (809–810, 815–818), '
         + ('until his submission (818).' if G2a else 'until his brother left the circuit to the court (820).'),
         '自782年王武俊杀李惟岳起：782—784年称赵王，继以王士真、王承宗，两度抗朝廷之师（809—810、815—818年），' + ('至818年归顺。' if G2a else '至820年其弟以镇归朝。')),
       P(821, 883, 'Wang Tingcou to Wang Jingchong', '王廷凑至王景崇时期',
         'From Wang Tingcou\'s mutiny (821): his house of Uyghur descent held Zhen, Ji, Shen and Zhao, at peace with its neighbours and sending tribute.',
         '自821年王廷凑之乱起：回鹘阿布思后裔之王氏据镇、冀、深、赵，重邻好而贡献不绝。'),
       P(883, 910, 'Wang Rong under the Tang and Later Liang', '王镕事唐与后梁时期',
         'From Wang Rong\'s accession at ten (883): Chengde between Li Keyong and Zhu Quanzhong, paying both, until the break with Later Liang (910).',
         '自883年王镕十岁嗣位起：成德周旋于李克用与朱全忠之间，两输币帛，至910年绝后梁。'),
       P(910, 921, 'Prince of Zhao allied with Jin', '赵王附晋时期',
         'From Wang Rong\'s break with Later Liang (910): the Prince of Zhao allied with Jin (Battle of Baixiang, 911) until Zhang Wenli\'s mutiny (921).',
         '自910年王镕绝后梁起：赵王附晋（911年柏乡之战），至921年张文礼之乱。'),
       P(921, 922, 'Zhang Wenli and Zhang Chujin', '张文礼、张处瑾时期', None, None)]
old = {p['phase_id']: p for p in d.phases(CHENGDE)}
p_last = next(p for p in old.values() if p['start'] == '921')
P_C[-1]['note_en'], P_C[-1]['note_zh'] = p_last['note_en'], p_last['note_zh']
P_C[-1]['name_en'], P_C[-1]['name_zh'] = p_last['name_en'], p_last['name_zh']
PH_C = d.rephase(CHENGDE, P_C, source=W + ';' + X211, reason='Chengde extended back to 763 (S108 D5 a, S97 Q2)')
assert PH_C[-2:] == ['P00386-01', 'P00386-02'], PH_C
d.add_name(CHENGDE, 'official', 'Zhao', '赵', start=782, end=784, source=X211, note_en='Wang Wujun\'s kingdom of Zhao (Zhendingfu as capital), one of the Four Kings', note_zh='王武俊称赵王，以恒州为真定府，四王之一')
d.add_name(CHENGDE, 'alternative', 'Zhenji', '镇冀', source=X211, note_en='The Xin Tangshu\'s name for the circuit (Zhenzhou and Jizhou)', note_zh='《新唐书》称镇冀')
d.add_name(CHENGDE, 'conventional', 'Zhao', '赵', start=910, end=922, source='enwiki', note_en='Name of the Five Dynasties regime in enwiki and the older data (S97)', note_zh='英文维基及旧数据之五代政权名（S97）')
SEGS_C = [(763, 818), (821, 910)] if G2a else [(763, 910)]
PRIM_C = SEGS_C[-1]
for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == CHENGDE and a['is_primary'] == 'true']:
    d.set_attribute(CHENGDE, a['attribute'], a['value_id'], a['role'], a['start'], source='enwiki', reason='the earlier circuit years are primary (S109)', is_primary='false')
ext_attrs(CHENGDE, SEGS_C, PRIM_C, ('place.zhenzhou', 'Hengzhou, renamed Zhenzhou in 820 (Zhengding)', '恒州，820年改名镇州（正定）'), X211)
attr(CHENGDE, 'ethnic_group', 'eth.han', 'ruling', 763, 782, primary='false', src=X211, nen='Li Baochen was of Xi descent, adopted by the Zhang family of Fanyang', nzh='李宝臣本奚人，范阳张锁高之假子')
attr(CHENGDE, 'ethnic_group', 'eth.khitan', 'ruling', 782, 818 if G2a else 820, primary='false', src=X211, nen='Wang Wujun\'s family came from the Nujie tribe of the Khitan', nzh='王武俊本出契丹怒皆部')
attr(CHENGDE, 'ethnic_group', 'eth.han', 'ruling', 821, 910, src=X211, nen='Wang Tingcou\'s family descended from the Uyghur Abusi and had served Chengde for three generations', nzh='王廷凑本回鹘阿布思之族，三世为成德裨将')
add(CHENGDE, 'Li Baochen', '李宝臣', 763, 781, alt_en='Zhang Zhongzhi', alt_zh='张忠志', src=W + ';' + X211, nen='Yan general of Xi descent who brought five prefectures over to the Tang; Prince of Longxi; poisoned by a magician\'s "elixir" (781)', nzh='奚人燕将，以五州归唐；陇西郡王；781年饮妖人所进“甘露液”而死')
add(CHENGDE, 'Li Weiyue', '李惟岳', 781, 782, src=W + ';' + X211, nen='Son of Li Baochen; chosen by the army, refused by Emperor Dezong; strangled by Wang Wujun (first month of 782)', nzh='宝臣子；军中推为留后，德宗不许；782年正月为王武俊所缢')
add(CHENGDE, 'Wang Wujun', '王武俊', 782, 784, title='title.king_wang', alt_en='King of Zhao', alt_zh='赵王', src=W + ';' + X211,
    nen='Killed Li Weiyue (782) and, denied the governorship, rose with Zhu Tao; King of Zhao (782) until the amnesty of 784', nzh='杀李惟岳（782年），不得节度，与朱滔同叛；782年称赵王，784年大赦去号')
add(CHENGDE, 'Wang Wujun', '王武俊', 784, 801, src=W + ';' + X211, nen='Governor of Heng, Ji, Shen and Zhao (784); defeated Zhu Tao at Beizhou (784); Prince of Langya', nzh='784年授恒冀深赵节度使；败朱滔于贝州；琅邪郡王')
add(CHENGDE, 'Wang Shizhen', '王士真', 801, 809, src=W + ';' + X211, nen='Son of Wang Wujun; "appointed his own officials and kept the revenue", but sent several hundred thousand strings a year', nzh='武俊长子；“虽擅置吏，私赋入，而岁贡数十万缗”')
add(CHENGDE, 'Wang Chengzong', '王承宗', 809, 818 if G2a else 820, src=W + ';' + X211,
    nen='Son of Wang Shizhen; fought the court 809–810 and 815–818' + ('; submitted in 818 and died in 820' if G2a else '; submitted in 818, died 820'),
    nzh='士真子；809—810、815—818年两抗王师' + ('；818年归顺，820年卒' if G2a else '；818年归顺，820年卒'))
if not G2a:
    add(CHENGDE, 'Wang Chengyuan', '王承元', 820, 820, src=W + ';' + X211, nen='Brother of Wang Chengzong; chosen by the army, he "did not dare to inherit" and went to Yicheng', nzh='承宗弟；军中推为留后，“不敢世于镇”，徙义成')
for r in [('Wang Tingcou', '王廷凑', 821, 834, 'Of Uyghur descent; killed Tian Hongzheng (821) and was confirmed (822); died 834', '回鹘阿布思之族；821年杀田弘正，822年受节；834年卒'),
          ('Wang Yuankui', '王元逵', 834, 855, 'Son of Wang Tingcou; "sent tribute as the rules required"; took Xingzhou in the Zelu campaign (844)', '廷凑次子；“岁时贡献如职”；讨刘稹，下邢州（844年）'),
          ('Wang Shaoding', '王绍鼎', 855, 857, 'Son of Wang Yuankui; cruel; died before the army could expel him', '元逵子；性暴，众欲逐之，会病死'),
          ('Wang Shaoyi', '王绍懿', 857, 866, 'Son of Wang Yuankui, installed by Emperor Xuanzong while his nephew was a child', '元逵次子，绍鼎子幼，宣宗以为留后'),
          ('Wang Jingchong', '王景崇', 866, 883, 'Son of Wang Shaoding; Prince of Changshan (878); sent troops against Huang Chao', '绍鼎子；878年王常山；发兵讨黄巢')]:
    add(CHENGDE, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X211)
add(CHENGDE, 'Wang Rong', '王镕', 883, 910, src=W + ';' + X211, nen='Son of Wang Jingchong, chosen by the army at ten (883); Prince of Zhao under Later Liang (907); king from his break with Liang (separate row, 910)',
    nzh='景崇子，883年十岁为军中所推；后梁封赵王（907年）；910年绝梁后另行')
for rid in ('R006770',):
    d.set_ruler(rid, source='enwiki;' + X211, note_en='Ruled Chengde from 883 (separate row); Prince of Zhao; broke with Later Liang and allied with Jin (910); killed in Zhang Wenli\'s mutiny',
                note_zh='883年起领成德（另行）；赵王；910年绝后梁附晋；死于张文礼之乱')
d.add_relation(CHENGDE, TANG, 'vassal_of', start=763, end=818 if G2a else 907, certainty='certain', source=X211, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
if G2a:
    d.add_relation(CHENGDE, TANG, 'vassal_of', start=821, end=907, certainty='certain', source=X211, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
d.add_relation(CHENGDE, LLIANG, 'vassal_of', start=907, end=910, certainty='certain', source='enwiki', note_en='Nominal: Wang Rong accepted Later Liang\'s title of Prince of Zhao', note_zh='名义上：王镕受后梁赵王之封')
d.add_relation(CHENGDE, LTANG, 'vassal_of', start=910, end=921, certainty='probable', source='enwiki', note_en='Nominal: alliance with Jin, using the Tang era name', note_zh='名义上：附晋，用唐年号')
C_ids = PH_C
M(C_ids[0], 42, 770, 'estimate', 'enwiki;' + X211, 1.6, 770,
  'Estimate: Heng, Ding, Yi, Zhao, Shen and Ji (Xin Tangshu ch. 211: "six prefectures"), about 42,000 km² (§7b; no Cliopatria polygon).6 M. ' + DENS_N,
  '估计：恒、定、易、赵、深、冀六州（《新唐书》卷二百一十一），约4.2万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
M(C_ids[1], 38, 800, 'estimate', 'enwiki;' + X211, 1.4, 800,
  'Estimate: Heng, Ji, Shen and Zhao with De and Di (784–809); Ding and Yi went to Yiwu (782). ' + DENS_N,
  '估计：恒、冀、深、赵四州，784—809年兼德、棣；定、易割属义武（782年）。' + DENS_Z)
M(C_ids[2], 31, 850, 'estimate', 'enwiki;' + X211, 1.1, 850, 'Estimate: the four prefectures of Zhen, Ji, Shen and Zhao (as for 910–922). ' + DENS_N, '估计：镇、冀、深、赵四州（同910—922年）。' + DENS_Z)
M(C_ids[3], 31, 895, 'estimate', 'enwiki;' + X211, 1.05, 895, 'Estimate: the four prefectures, raided by Li Keyong (890–893). ' + DENS_N, '估计：四州，李克用屡侵（890—893年）。' + DENS_Z)
rate_ids(C_ids[:4], [
    dict(econ=C_('"Rich in resources"; revenue kept in the circuit.', '“财用丰衍”；赋入自留。'),
         mil=C_('Fifty thousand foot and five thousand horse; fought Weibo for the court (775).', '步卒五万，马五千；奉诏讨魏博（775年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('Li Baochen killed twenty senior officers to secure his son.', '李宝臣杀骨鲠将二十馀人以安其子。'),
         soc=C_('Ordinary for the time.', '与时代相当。')),
    dict(econ=C_('Revenue kept, with yearly tribute of several hundred thousand strings.', '赋入自留，岁贡数十万缗。'),
         mil=G('B', 'Routed Li Huaiguang\'s imperial army (782) and Zhu Tao at Beizhou (784).', '大破李怀光（782年），败朱滔于贝州（784年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('Hereditary rule; a court of a kingdom set up 782–784.', '父子相袭；782—784年建国置官。'),
         soc=C_('Three years\' remission of rents granted to the circuit (782).', '782年给复三年。')),
    dict(econ=C_('Tribute sent "as the rules required".', '“岁时贡献如职”。'),
         mil=C_('Held off six circuits (821–822); took Xingzhou for the court (844).', '抗六镇之师（821—822年）；为朝廷下邢州（844年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('Stable succession in one house for sixty years.', '一家相承六十年，继承安定。'),
         soc=C_('Ordinary for the time.', '与时代相当。')),
    dict(econ=C_('Paid off Li Keyong and Zhu Quanzhong with silk and grain.', '以缣粮赂李克用、朱全忠。'),
         mil=C_('Survived Li Keyong\'s invasions with Lulong\'s help (892–893).', '赖卢龙之援抗李克用（892—893年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('The army kept the Wang house in power against Li Kuangwei (893).', '镇军忠于王氏，击杀李匡威（893年）。'),
         soc=C_('Ordinary for the time.', '与时代相当。'))])

# ================================================================== 4. Lulong (Yan P00366 extended back to 763)
T_L = TIER(763)
d.set_polity(LULONG, source=W + ';' + X212, name_en='Lulong', name_zh='卢龙', qualifier_en='', qualifier_zh='', founder_en='Li Huaixian', founder_zh='李怀仙')
NOTE_L1_EN = (SETTLE_EN + ': Li Huaixian, Shi Chaoyi\'s governor of Youzhou, shut Youzhou against him and sent his head to the Tang (763), and was made '
              'governor of Youzhou-Lulong; with Tian Chengsi, Xue Song and Zhang Zhongzhi he "gathered the scattered troops, repaired cities and arms, '
              'appointed his own officials and kept the tribute and taxes; the Son of Heaven could not control them" (Xin Tangshu ch. 212). The army '
              'then killed or expelled its governors and chose their successors: Zhu Xicai (768), Zhu Ci (772), the Liu (785), Zhu Kerong (821), '
              'Li Zaiyi (826), Yang Zhicheng (831), Shi Yuanzhong (834), Zhang Zhongwu (841), Zhang Yunshen (849/850), Zhang Gongsu (872), Li Maoxun '
              '(875), Li Quanzhong (885) — "changed three surnames and passed through five generations" before Liu Zong, and twelve after (ch. 210). '
              + D5_EN + ' ' + FZ(212)[0] + ' Liu Zong\'s offer of his circuit to the court (821) is not a gap: the court\'s governor Zhang Hongjing was '
              'imprisoned by the army within four months and Zhu Kerong confirmed in the same year (§3.3a). Ends 894 (span 1): Li Keyong drove out '
              'Li Kuangchou (twelfth month of 894) and installed Liu Rengong, with his own trusted men commanding the troops (I2 T3; ch. 212). ' + T_L[0])
NOTE_L1_ZH = (SETTLE_ZH + '：史朝义所授幽州节度使李怀仙闭关拒朝义，传首于唐（763年），授幽州卢龙节度使；与田承嗣、薛嵩、张忠志“得招还散亡，治城邑甲兵，'
              '自署文武将吏，私贡赋，天子不能制”（《新唐书》卷二百一十二）。此后军中杀逐节帅，自推继者：朱希彩（768年）、朱泚（772年）、刘氏（785年）、'
              '朱克融（821年）、李载义（826年）、杨志诚（831年）、史元忠（834年）、张仲武（841年）、张允伸（849/850年）、张公素（872年）、李茂勋（875年）、'
              '李全忠（885年），刘总以前“更三姓，传五世”，其后“传十二世”（卷二百一十）。' + D5_ZH + FZ(212)[1] + '821年刘总以地归朝不为间断：朝廷所授张弘靖'
              '四月后即为军中所囚，朱克融同年受节（§3.3a）。894年而止（第一区间）：李克用逐李匡筹（894年十二月），以刘仁恭守之，“以亲信分典其兵”'
              '（I2 T3；卷二百一十二）。' + T_L[1])
d.add_span(LULONG, start=763, end=894, certainty='certain', source=W + ';' + X212, note_en=NOTE_L1_EN, note_zh=NOTE_L1_ZH,
           phase={'name_en': 'Li Huaixian and the Zhu governors', 'name_zh': '李怀仙及诸朱时期', 'start': '763', 'end': '785'})
sp2 = [s for s in d.spans(LULONG) if s['start'] == '897'][0]
d.set_span(LULONG, int(sp2['span_no']), source=W + ';' + X212,
           note_en='After a gap (894–897: Li Keyong\'s client governor), ' + sp2['note_en'] + ' Resumes the Lulong Circuit after a gap (894–897: Jin\'s client governor); entered from 897 as Yan in S97 and extended back to 763 in G3c (S108 D5 a). '
                   'Under §3.3 the circuit continues: the same circuit, army and title, the circuit\'s own order restored, an interruption of three years.',
           note_zh='经中断（894—897年：李克用所立之节帅）后，' + sp2['note_zh'] + '间断（894—897年：晋所立之节帅）后续卢龙军；S97以燕自897年起录，G3c上溯至763年（S108 D5 a）。依§3.3为同一政权：同一军镇、军队与军号，'
                   '恢复本镇旧制，间断三年。')
P_L = [P(763, 785, 'Li Huaixian and the Zhu governors', '李怀仙及诸朱时期',
         'From the settlement of 763: Li Huaixian, then the Zhu kinsmen Zhu Xicai, Zhu Ci and Zhu Tao (King of Ji 782–784), until Zhu Tao\'s death (785).',
         '自763年之安置起：李怀仙，继以同宗之朱希彩、朱泚、朱滔（782—784年称冀王），至785年朱滔卒。'),
       P(785, 821, 'Liu family', '刘氏时期',
         'From Liu Peng\'s election by the army (785): Liu Ji, who drove the Xi a thousand li north, and Liu Zong, until Liu Zong gave the circuit to the court (821).',
         '自785年军中推刘怦起：刘济逐奚千馀里，继以刘总，至821年刘总以地归朝。'),
       P(821, 841, 'Zhu Kerong to Shi Yuanzhong', '朱克融至史元忠时期',
         'From Zhu Kerong\'s mutiny (821): four governors in twenty years, each made by the army that had driven out his predecessor, until Chen Xingtai killed Shi Yuanzhong (841).',
         '自821年朱克融之乱起：二十年间四易节帅，皆军中逐前帅而立，至841年陈行泰杀史元忠。'),
       P(841, 872, 'Zhang Zhongwu and Zhang Yunshen', '张仲武、张允伸时期',
         'From Zhang Zhongwu\'s appointment (841): victories over the Uyghurs and the Xi, then twenty-two quiet years under Zhang Yunshen, until his death (872).',
         '自841年张仲武受任起：破回鹘及奚，继以张允伸二十二年之安定，至872年允伸卒。'),
       P(872, 894, 'Zhang Gongsu and the Li governors', '张公素及诸李时期',
         'From Zhang Gongsu\'s seizure (872): Li Maoxun and Li Kechu (875), then Li Quanzhong and his sons (885), in wars with Li Keyong, until Li Kuangchou\'s flight (894).',
         '自872年张公素夺位起：李茂勋、李可举（875年），继以李全忠父子（885年），与李克用交兵，至894年李匡筹出奔。'),
       None]
p_y = next(p for p in d.phases(LULONG) if p['start'] == '897')
P_L[-1] = P(897, p_y['end'], p_y['name_en'], p_y['name_zh'], p_y['note_en'], p_y['note_zh'])
PH_L = d.rephase(LULONG, P_L, source=W + ';' + X212, reason='Lulong extended back to 763 (S108 D5 a)')
assert PH_L[-1] == 'P00366-01', PH_L
d.add_name(LULONG, 'official', 'Ji', '冀', start=782, end=784, source=X212, note_en='Zhu Tao\'s kingdom of Ji (Fanyangfu as capital), leader of the Four Kings', note_zh='朱滔称冀王，改幽州为范阳府，四王之盟主')
d.add_name(LULONG, 'alternative', 'Youzhou', '幽州', source=X212, note_en='The circuit after its seat', note_zh='以治所称幽州')
d.add_name(LULONG, 'conventional', 'Yan', '燕', start=897, end=913, source='enwiki', note_en='Name of the Five Dynasties regime in enwiki and the older data (S97)', note_zh='英文维基及旧数据之五代政权名（S97）')
for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == LULONG and a['is_primary'] == 'true']:
    d.set_attribute(LULONG, a['attribute'], a['value_id'], a['role'], a['start'], source='enwiki', reason='the earlier circuit years are primary (S109)', is_primary='false')
ext_attrs(LULONG, [(763, 894)], (763, 894), ('place.youzhou', 'Youzhou (Fanyangfu under Zhu Tao)', '幽州（朱滔时为范阳府）'), X212)
attr(LULONG, 'ethnic_group', 'eth.han', 'ruling', 763, 894, src=X212, nen='Li Huaixian was "a hu of Liucheng" in Khitan service, and Li Maoxun of Uyghur descent; the other governors were Han', nzh='李怀仙为“柳城胡”，世事契丹；李茂勋本回鹘阿布思之裔；馀皆汉人')
for r in [('Li Huaixian', '李怀仙', 763, 768, '', '', '"A hu of Liucheng"; Shi Chaoyi\'s governor who sent his head to the Tang; killed by Zhu Xicai and the Zhu brothers (768)', '“柳城胡”；朝义所授，传其首于唐；768年为朱希彩及朱泚兄弟所杀'),
          ('Zhu Xicai', '朱希彩', 768, 772, '', '', 'Killed Li Huaixian; the court\'s governor Wang Jin gave way to him; killed by his officers (772)', '杀李怀仙；朝廷所授王缙不能制而还；772年为部下所杀'),
          ('Zhu Ci', '朱泚', 772, 774, '', '', 'Kinsman of Zhu Xicai, chosen by the army; went to court (774) and left the circuit to his brother', '希彩同宗，军中所推；774年入朝，以镇付其弟'),
          ('Zhu Tao', '朱滔', 774, 782, '', '', 'Brother of Zhu Ci, acting governor from 774 and governor after the campaign against Li Weiyue (782); King of Ji 782–784 (separate row)', '朱泚弟，774年权知留后，讨李惟岳后领节度（782年）；782—784年称冀王（另行）')]:
    add(LULONG, r[0], r[1], r[2], r[3], nen=r[6], nzh=r[7], src=W + ';' + X212)
add(LULONG, 'Zhu Tao', '朱滔', 782, 784, title='title.king_wang', alt_en='King of Ji', alt_zh='冀王', src=W + ';' + X212,
    nen='Leader ("Gu") of the Four Kings, proclaimed at Weizhou (tenth month of 782); defeated at Beizhou (784) and submitted', nzh='四王盟主，称“孤”，782年十月于魏州筑坛称王；784年败于贝州，上书待罪')
add(LULONG, 'Zhu Tao', '朱滔', 784, 785, src=W + ';' + X212, nen='After his defeat; left government to Liu Peng and died (785)', nzh='败后，政事一委刘怦，785年卒')
for r in [('Liu Peng', '刘怦', 785, 785, 'Cousin of Zhu Tao, chosen by the army; died after three months', '朱滔姑子，军中尽推之；居镇三月卒'),
          ('Liu Ji', '刘济', 785, 810, 'Son of Liu Peng; drove the Xi north to the Qingdu Mountains; poisoned by his son Liu Zong (810)', '刘怦子；逐奚至青都山；810年为子刘总毒杀'),
          ('Liu Zong', '刘总', 810, 821, 'Son of Liu Ji; offered his circuit to the court and became a monk (821)', '刘济子；821年以地归朝，削发为僧'),
          ('Zhu Kerong', '朱克融', 821, 826, 'Grandson of Zhu Tao, made commander by the mutineers who imprisoned Zhang Hongjing; confirmed 821; killed in a mutiny (826)', '朱滔孙，囚张弘靖之乱军推之；821年受节；826年为乱兵所杀'),
          ('Zhu Yansi', '朱延嗣', 826, 826, 'Son of Zhu Kerong; killed with his family by Li Zaiyi', '克融次子；为李载义所杀，族其家'),
          ('Li Zaiyi', '李载义', 826, 831, 'Officer who killed Zhu Yansi; expelled by Yang Zhicheng (first month of 831)', '杀朱延嗣之牙将；831年正月为杨志诚所逐'),
          ('Yang Zhicheng', '杨志诚', 831, 834, 'Officer who expelled Li Zaiyi; made an emperor\'s robes; expelled (834) and executed', '逐李载义之兵马使；私制衮冕；834年被逐，诛'),
          ('Shi Yuanzhong', '史元忠', 834, 841, 'Officer chosen after Yang Zhicheng; killed by Chen Xingtai (841)', '杨志诚被逐后为众所推；841年为陈行泰所杀'),
          ('Chen Xingtai', '陈行泰', 841, 841, 'Officer who killed Shi Yuanzhong; the court delayed his commission and Zhang Jiang killed him', '杀史元忠之偏将；朝廷缓授节，为张绛所杀'),
          ('Zhang Jiang', '张绛', 841, 841, 'Officer who killed Chen Xingtai; expelled by the army when the court chose Zhang Zhongwu', '杀陈行泰之次将；朝廷择用张仲武，为军中所逐'),
          ('Zhang Zhongwu', '张仲武', 841, 849, 'Commander of the Xiongwu army, chosen by the court among the circuit\'s officers (Li Deyu\'s plan); defeated the Uyghurs (842) and the Xi', '雄武军使，李德裕之策，朝廷于本镇将中择之；破回鹘（842年）及奚'),
          ('Zhang Zhifang', '张直方', 849, 849, 'Son of Zhang Zhongwu; fled to the capital fearing a mutiny', '仲武子；畏变奔京师'),
          ('Zhou Lin', '周綝', 849, 850, 'Chosen by the army after Zhang Zhifang\'s flight; died within the year (zhwiki; not in ch. 212)', '张直方出奔后为军中所推，旋卒（据中文维基；卷二百一十二未载）'),
          ('Zhang Yunshen', '张允伸', 850, 872, 'Commander chosen by the army; "the people relied on him" for twenty-two years; resigned when dying (872)', '军中所推之都知兵马使；“下所安赖”二十二年；872年病笃上节'),
          ('Zhang Jianhui', '张简会', 872, 872, 'Son of Zhang Yunshen; fled when the army chose Zhang Gongsu', '允伸子；军中推张公素，出奔'),
          ('Zhang Gongsu', '张公素', 872, 875, '"White-eyed minister"; expelled by Li Maoxun (875)', '“白眼相公”；875年为李茂勋所袭，奔京师'),
          ('Li Maoxun', '李茂勋', 875, 876, 'Of Uyghur descent; killed Chen Gongyan and expelled Zhang Gongsu; retired for his son (876)', '回鹘阿布思之裔；杀陈贡言，逐张公素；876年以病致仕，表子代之'),
          ('Li Kechu', '李可举', 876, 885, 'Son of Li Maoxun; defeated the Shatuo (880); burned himself when Li Quanzhong turned on him (885)', '茂勋子；破沙陀（880年）；885年李全忠反攻，登楼自焚'),
          ('Li Quanzhong', '李全忠', 885, 886, 'Officer who overthrew Li Kechu; died within a year', '反攻李可举之牙将；未几卒'),
          ('Li Kuangwei', '李匡威', 886, 893, 'Son of Li Quanzhong; fought Li Keyong for Yun and Dai; expelled by his brother (893) and killed at Zhenzhou', '全忠子；与李克用争云、代；893年为弟所逐，死于镇州'),
          ('Li Kuangchou', '李匡筹', 893, 894, 'Brother of Li Kuangwei; fled from Li Keyong (894) and was killed by Lu Yanwei on the road', '匡威弟；894年弃城奔京师，途中为卢彦威所杀')]:
    add(LULONG, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X212)
d.add_relation(LULONG, TANG, 'vassal_of', start=763, end=894, certainty='certain', source=X212, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
SETTLE_LINKS += [CHENGDE, LULONG]
L_ids = PH_L
M(L_ids[0], 74, 775, 'estimate', 'enwiki;' + X212, 1.0, 775,
  'Estimate: the nine prefectures of ch. 210 (You, Zhuo, Ji, Gui, Tan, Ping, Ying, Mo, Ying), about 74,000 km² (§7b; Cliopatria draws 63.2 for Lulong with Yichang in 911–921); '
  '' + DENS_N,
  '估计：卷二百一十所言九州（幽、涿、蓟、妫、檀、平、营、莫、瀛），约7.4万平方公里（§7b；Cliopatria 911—921年卢龙连义昌为6.32万）。' + DENS_Z)
M(L_ids[1], 76, 800, 'estimate', 'enwiki;' + X212, 1.1, 800, 'Estimate: the nine prefectures with the lands won from the Xi. ' + DENS_N, '估计：九州及逐奚所得之地。' + DENS_Z)
M(L_ids[2], 70, 830, 'estimate', 'enwiki;' + X212, 0.9, 830, 'Estimate: Ying and Mo were separated in 821 and returned. ' + DENS_N, '估计：瀛、莫821年分置，旋复归。' + DENS_Z)
M(L_ids[3], 71, 855, 'estimate', 'enwiki;' + X212, 0.95, 855, 'Estimate: the nine prefectures. ' + DENS_N, '估计：九州。' + DENS_Z)
M(L_ids[4], 68, 885, 'estimate', 'enwiki;' + X212, 0.85, 885, 'Estimate: the nine prefectures, after the wars with Li Keyong. ' + DENS_N, '估计：九州，与李克用交兵之后。' + DENS_Z)
rate_ids(L_ids[:5], [
    dict(econ=C_('Revenue kept; Zhu Tao demanded the taxes of seven prefectures for his army.', '赋入自留；朱滔请恒定七州之赋供军。'),
         mil=C_('Led the Four Kings\' war; routed at Beizhou (784).', '为四王盟主；败于贝州（784年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=G('D', 'Governors killed by their officers (768, 772); Zhu Tao ousted his brother.', '节帅为部下所杀（768、772年）；朱滔夺兄之权。'),
         soc=C_('Ordinary for the time.', '与时代相当。')),
    dict(econ=C_('Liu Peng opened land and saved on expenses; tribute of horses.', '刘怦广垦田，节用度；献马。'),
         mil=G('B', 'Liu Ji drove the Xi a thousand li and beat them with the Shiwei.', '刘济逐奚千馀里，会室韦破之。'),
         cult=C_('Liu Ji was a jinshi graduate; no work of the circuit recorded.', '刘济进士及第；史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('Hereditary succession in the Liu house; Liu Zong poisoned his father.', '刘氏父子相袭；刘总毒父。'),
         soc=C_('Ordinary for the time.', '与时代相当。')),
    dict(econ=C_('Ten thousand horses and 100,000 sheep sent as tribute (822).', '表献马万匹、羊十万（822年）。'),
         mil=C_('Took Gonggao and besieged Shenzhou with Chengde (822).', '陷弓高，与成德共围深州（822年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=G('D', 'Five mutinies in twenty years; Yang Zhicheng made himself an emperor\'s robes.', '二十年五次兵变；杨志诚私制衮冕。'),
         soc=C_('Ordinary for the time.', '与时代相当。')),
    dict(econ=C_('Gave 500,000 hu of rice and salt for the Pang Xun campaign.', '上米五十万斛、盐二万斛助讨庞勋。'),
         mil=G('B', 'Zhang Zhongwu broke the Uyghur remnants (842) and the Xi (848).', '张仲武破回鹘馀众（842年）及奚（848年）。'),
         cult=C_('A stele for the victory over the Uyghurs (text by Li Deyu).', '立碑卢龙纪破回鹘之功（李德裕铭）。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('Twenty-two years without a mutiny under Zhang Yunshen.', '张允伸二十二年无兵变。'),
         soc=C_('"No alarms on the frontier"; the people relied on him.', '“未尝有边鄙虞”，下所安赖。')),
    dict(econ=C_('Revenue kept; no record of tribute.', '赋入自留；无贡献之记载。'),
         mil=C_('Beat the Shatuo (880) but lost Yizhou (885) and Yun and Dai.', '破沙陀（880年）而失易州（885年）及云、代。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=G('D', 'Four takeovers by force in twenty-two years.', '二十二年四次以兵夺位。'),
         soc=C_('Ordinary for the time.', '与时代相当。'))])

# ================================================================== 5. Shannan East (Liang Chongyi), 763–781
T_S = TIER(763)
SHANNAN = newp('shannan_east', fields={'name_en': 'Shannan East', 'name_zh': '山南东道', 'qualifier_en': 'Liang Chongyi', 'qualifier_zh': '梁崇义',
                                       'founder_en': 'Liang Chongyi', 'founder_zh': '梁崇义'},
    spans=[{'start': '763', 'end': '781', 'certainty': 'probable', 'source': W + ';' + X213,
            'note_en': 'From Liang Chongyi\'s seizure of Xiangzhou (763): when the court put the governor Lai Tian to death, his officers fled back to '
                       'Xiangzhou and the soldiers made Liang Chongyi their commander; Emperor Daizong, unable to act, made him governor of the six '
                       'prefectures (Xiang, Deng, Jun, Fang, Fu, Ying). Xin Tangshu ch. 213 names him with Tian Chengsi, Xue Song, Li Baochen and Li '
                       'Zhengji as governors "supporting one another like jaw and cheek"; he never went to court ("How can I, who have accumulated this '
                       'much guilt, do so?"). ' + D5_EN + ' Surrounded by loyal circuits and the weakest of the bloc, he "tended to be the most respectful" '
                       '(enwiki), so the span is probable. Ends 781: refusing a summons to Chang\'an, he was defeated by Li Xilie for the court at Man River '
                       'and Shukou and drowned himself in a well (eighth month of 781). ' + T_S[0],
            'note_zh': '自梁崇义据襄州起（763年）：朝廷赐死节度使来瑱，其部将奔还襄州，士卒推梁崇义为帅；代宗不能制，授六州（襄、邓、均、房、复、郢）节度使。'
                       '《新唐书》卷二百一十三以之与田承嗣、薛嵩、李宝臣、李正己并称“辅牙相倚”；终不入朝。' + D5_ZH + '四面皆顺命之镇，兵最弱，“最恭”（英文维基），'
                       '故存续区间作“可能”。781年而止：拒召入朝，为奉诏之李希烈败于蛮水、疎口，投井死（781年八月）。' + T_S[1]}],
    phases=[P(763, 781, 'Reign of Liang Chongyi', '梁崇义时期',
              'From Liang Chongyi\'s seizure of Xiangzhou (763): six prefectures on the Han River held apart from the court, until Li Xilie\'s conquest (781).',
              '自763年梁崇义据襄州起：汉水六州自立于朝廷之外，至781年李希烈攻灭。')],
    src=W + ';' + X213, reason='S86 C104 (S108 D5 a; bloc of 763, Xin Tangshu ch. 213)')
std_attrs(SHANNAN, 763, 781, [('place.xiangyang', 763, 781)], 'enwiki')
add(SHANNAN, 'Liang Chongyi', '梁崇义', 763, 781, src=W + ';' + X213, nen='Officer of Lai Tian chosen by the soldiers (763); Prince of Fengyi; drowned himself when Li Xilie took Xiangyang (781)', nzh='来瑱部将，士卒所推（763年）；冯翊郡王；781年李希烈破襄阳，投井死')
d.add_relation(SHANNAN, TANG, 'vassal_of', start=763, end=781, certainty='certain', source='enwiki', note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
d.add_relation(SHANNAN, TANG, 'merged_into', start=781, source='enwiki', note_en='Conquered by Li Xilie for the court; Li Cheng appointed governor', note_zh='李希烈奉诏攻灭；以李承为节度使')
M(ids(SHANNAN)[0], 66, 775, 'estimate', 'enwiki;' + X213, 0.6, 775,
  'Estimate: six prefectures of the middle Han valley, about 66,000 km² (§7b; no Cliopatria polygon).1 M. ' + DENS_N,
  '估计：汉水中游六州，约6.6万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
rate(SHANNAN, [dict(econ=C_('Revenue kept; no further fiscal record.', '赋入自留；此外无记载。'),
                    mil=G('D', 'The weakest army of the bloc; defeated at Siwang and destroyed (781).', '诸镇中兵最弱；败于四望，旋灭（781年）。'),
                    cult=C_('Built a temple to Lai Tian; no other work recorded.', '为来瑱立祠；此外无记载。'),
                    tech=C_('No recorded technical change.', '史无技术变革之记载。'),
                    gov=C_('Held by one governor for eighteen years.', '一人据镇十八年。'),
                    soc=C_('Ordinary for the time.', '与时代相当。'))])

# ================================================================== 6. Pinglu (Zi-Qing), 765–819
T_P = TIER(765)
PINGLU = newp('pinglu', fields={'name_en': 'Pinglu', 'name_zh': '平卢', 'qualifier_en': 'Zi-Qing', 'qualifier_zh': '淄青', 'founder_en': 'Li Zhengji', 'founder_zh': '李正己'},
    spans=[{'start': '765', 'end': '819', 'certainty': 'certain', 'source': W + ';' + X213,
            'note_en': 'From Li Zhengji\'s seizure of the circuit (765): the army of Pinglu-Zi-Qing shut the gates against its governor Hou Xiyi and chose '
                       'the officer Li Huaiyu, a man of Goguryeo descent, whom the court then appointed under the name Li Zhengji. He held ten prefectures, '
                       'took five more in the revolt of Li Lingyao (776–777) and moved his seat to Yunzhou; "the strongest" of the circuits, he bought Balhae '
                       'horses every year (Xin Tangshu ch. 213). His son Li Na succeeded him against the emperor\'s refusal (781) and was King of Qi '
                       '782–784; Li Shigu (792) and Li Shidao (806) followed. ' + D5_EN + ' ' + FZ(213)[0] + ' Ends 819: after a year\'s campaign by '
                       'five circuits, Li Shidao\'s general Liu Wu turned on Yunzhou and killed him and his sons (second month of 819), and the court '
                       'divided the circuit into three ("passed through five generations and was destroyed", ch. 210). ' + T_P[0],
            'note_zh': '自李正己夺镇起（765年）：平卢淄青军闭门拒节度使侯希逸，推高丽人兵马使李怀玉，朝廷授以节，赐名正己。领十州，李灵曜之乱（776—777年）'
                       '又取五州，徙治郓州；“号最强大”，岁市渤海名马（《新唐书》卷二百一十三）。781年其子李纳违诏自立，782—784年称齐王；继以李师古（792年）、'
                       '李师道（806年）。' + D5_ZH + FZ(213)[1] + '819年而止：五道兵讨之一年，李师道大将刘悟反攻郓州，斩师道父子（819年二月），朝廷分其地为三'
                       '（“淄青传五世而灭”，卷二百一十）。' + T_P[1]}],
    phases=[P(765, 819, 'Li Zhengji\'s house', '李正己家族时期',
              'From Li Zhengji\'s seizure of the circuit (765): fifteen, then twelve prefectures of Shandong under Li Zhengji, Li Na (King of Qi 782–784), Li Shigu and Li Shidao, until Liu Wu\'s turn (819).',
              '自765年李正己夺镇起：山东十五州（后为十二州），李正己、李纳（782—784年称齐王）、李师古、李师道相继，至819年刘悟反戈。')],
    src=W + ';' + X213, reason='S86 C104 (S108 D5 a)')
d.add_name(PINGLU, 'official', 'Qi', '齐', start=782, end=784, source=X213, note_en='Li Na\'s kingdom of Qi, one of the Four Kings', note_zh='李纳称齐王，四王之一')
d.add_name(PINGLU, 'alternative', 'Zi-Qing', '淄青', source=X213, note_en='The circuit after its prefectures Zi and Qing', note_zh='以淄、青二州称')
std_attrs(PINGLU, 765, 819, [('place.qingzhou_tang', 765, 778, 'false', 'The first seat', '初治青州'),
                             ('place.yunzhou_tang', 778, 819, 'true', 'Li Zhengji moved his seat to Yunzhou after taking Cao, Pu, Xu, Yan and Yun', '李正己取曹、濮、徐、兖、郓后徙治郓州')], X213,
          eth=[('eth.yemaek', 765, 819, 'Li Zhengji was "a man of Goguryeo" (高丽人, Xin Tangshu ch. 213); his house ruled four generations', '李正己“高丽人”（《新唐书》卷二百一十三）；其家四世据镇')])
for r in [('Li Zhengji', '李正己', 765, 781, 'Li Huaiyu, chosen by the army against Hou Xiyi (765) and renamed by the court; Prince of Raoyang; died of an abscess (781)', '本名怀玉，765年军中逐侯希逸而推之，朝廷赐名；饶阳郡王；781年发疽死'),
          ('Li Na', '李纳', 781, 782, 'Son of Li Zhengji; kept his father\'s death secret and took over, refused by the court; King of Qi 782–784 (separate row)', '正己子；秘丧自领军政，请袭不许；782—784年称齐王（另行）')]:
    add(PINGLU, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X213)
add(PINGLU, 'Li Na', '李纳', 782, 784, title='title.king_wang', alt_en='King of Qi', alt_zh='齐王', src=W + ';' + X213, nen='King of Qi with the Four Kings (782), "set up a hundred officials"; renounced the title at the amnesty of 784', nzh='782年与诸镇同称王，号齐王，置百官；784年大赦去号')
for r in [('Li Na', '李纳', 784, 792, 'Restored as governor of Pinglu and Prince of Longxi (784); helped break Li Xilie\'s siege of Chenzhou', '784年复授平卢节度，陇西郡王；会诸军破李希烈于陈州'),
          ('Li Shigu', '李师古', 792, 806, 'Son of Li Na, chosen by the army and confirmed', '李纳子，军中请嗣，诏许之'),
          ('Li Shidao', '李师道', 806, 819, 'Half-brother of Li Shigu, set up by his household; had the chancellor Wu Yuanheng assassinated (815); killed by Liu Wu (819)', '师古异母弟，家奴立之；815年遣人刺杀武元衡；819年为刘悟所杀')]:
    add(PINGLU, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X213)
d.add_relation(PINGLU, TANG, 'vassal_of', start=765, end=819, certainty='certain', source=X213, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
d.add_relation(PINGLU, TANG, 'merged_into', start=819, source=X213, note_en='Divided by the court into Tianping, Pinglu and Yanhai', note_zh='朝廷分为天平、平卢、兖海三镇')
M(ids(PINGLU)[0], 120, 800, 'estimate', 'enwiki;' + X213, 2.6, 800,
  'Estimate: the twelve prefectures of ch. 210 (after Xu went back to the court and De and Di to Chengde), most of modern Shandong west of the peninsula\'s tip, '
  'about 120,000 km² (§7b; no Cliopatria polygon).6 M. ' + DENS_N,
  '估计：卷二百一十所言十二州（徐州归朝、德棣属成德之后），今山东大部，约12万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
rate(PINGLU, [dict(econ=G('B', '"Taxes and labour fair and light"; salt pools and Balhae horse trade made it the richest circuit.', '“赋繇均约”；盐池及渤海马市，“号最强大”。'),
                   mil=C_('Strongest circuit, yet beaten at Xuzhou (781) and destroyed in a year (818–819).', '诸镇最强，而败于徐州（781年），一年而亡（818—819年）。'),
                   cult=C_('Li Shigu invited Zhang Ji, who declined in a famous poem.', '李师古欲辟张籍，籍作《节妇吟》辞之。'),
                   tech=C_('No recorded technical change.', '史无技术变革之记载。'),
                   gov=C_('Four generations of hereditary rule; hostages taken from every officer\'s family.', '四世相袭；凡所付遣，必质其妻子。'),
                   soc=G('D', '"Government severe; no one dared talk in the streets"; dissenters\' families exterminated.', '“政令严酷，在所不敢偶语”；有谋顺者夷其家。'))])

# ================================================================== 7. Huaixi (Zhangyi), 782–817, with Li Xilie's Chu 784–786
T_H = TIER(782)
HUAIXI = newp('huaixi', fields={'name_en': 'Huaixi', 'name_zh': '淮西', 'founder_en': 'Li Xilie', 'founder_zh': '李希烈'},
    spans=[{'start': '782', 'end': '817', 'certainty': 'certain', 'source': W + ';' + X214,
            'note_en': 'From Li Xilie\'s break with the court (twelfth month of 782): sent against Li Na, he moved his army to Xuzhou in secret league with '
                       'the Four Kings and took the titles "Supreme Commander of All Under Heaven" and Prince of Jianxing; in 783 he took Ruzhou and held '
                       'Yan Zhenqing captive, and in the first month of 784, refusing the amnesty, proclaimed himself Emperor of Chu at Daliang (Bianzhou; '
                       'era Wucheng). After losing Bianzhou he held Caizhou until his general Chen Xianqi poisoned him (fourth month of 786); Chen submitted '
                       'and was killed within three months by Wu Shaocheng, whom the court confirmed (Xin Tangshu ch. 214). Wu Shaocheng defeated the '
                       'armies of sixteen circuits (800), and Wu Shaoyang (809) and Wu Yuanji (814) followed; "not appointed by the court for fifty years, '
                       'passed through three surnames and four generals" (Han Yu, ch. 214). ' + D5_EN + ' ' + FZ(214)[0] + ' The Chu empire (784–786) is a '
                       'brief assumption of the imperial title reversed by his successors (R2 title rule, v1.10; elevations of title, v1.19): a name and a '
                       'ruler row, as S108 D5 placed it. Ends 817: Li Su took Caizhou in a night march through the snow and captured Wu Yuanji (tenth month '
                       'of 817). Nominal start 779 (Li Xilie\'s mutiny against Li Zhongchen; he then served the court against Liang Chongyi). ' + T_H[0],
            'note_zh': '自李希烈叛朝起（782年十二月）：奉诏讨李纳，阴与四王连和，移军许州，自称天下都元帅、建兴王；783年陷汝州，拘颜真卿；784年正月拒大赦，'
                       '于大梁（汴州）称楚帝，改元武成。失汴州后据蔡州，786年四月为部将陈仙奇鸩杀；仙奇归朝，三月后为吴少诚所杀，朝廷授少诚留后（《新唐书》'
                       '卷二百一十四）。800年吴少诚败十六道之师，继以吴少阳（809年）、吴元济（814年）；“蔡帅之不廷授，于今五十年，传三姓四将”（韩愈，卷二百一十四）。'
                       + D5_ZH + FZ(214)[1] + '楚帝（784—786年）为暂称帝号而其后继者复去之（R2称号规则v1.10；称号晋升v1.19）：记为名称及君主行，同S108 D5之安排。'
                       '817年而止：李愬雪夜袭蔡州，擒吴元济（817年十月）。名义起始：779年（李希烈逐李忠臣；其后奉诏讨梁崇义）。' + T_H[1]}],
    phases=[P(782, 786, 'Li Xilie and the Chu empire', '李希烈及楚国时期',
              'Short phase: a house of its own (Ph2 b). From Li Xilie\'s revolt (782) and the Chu empire at Daliang (784), until his murder (786).',
              '短阶段：自成一家（Ph2 b）。自782年李希烈叛及784年于大梁称楚帝，至786年被杀。'),
            P(786, 817, 'Wu Shaocheng and Wu Shaoyang\'s house', '吴少诚、吴少阳家族时期',
              'From Wu Shaocheng\'s takeover (786): Shen, Guang and Cai with the "mule army", Wu Shaoyang (809) and Wu Yuanji, until the fall of Caizhou (817).',
              '自786年吴少诚夺位起：据申、光、蔡三州，有“骡子军”，继以吴少阳（809年）、吴元济，至817年蔡州陷。')],
    src=W + ';' + X214, reason='S86 C102, C104 (S108 D5 a)')
d.add_name(HUAIXI, 'official', 'Chu', '楚', start=784, end=786, source=W + ';' + X214, note_en='Li Xilie\'s empire, proclaimed at Daliang (784; era Wucheng)', note_zh='李希烈于大梁称帝之国号（784年，武成）')
d.add_name(HUAIXI, 'alternative', 'Zhangyi', '彰义', source=X214, note_en='The circuit\'s army name; the Xin Tangshu\'s heading', note_zh='军号；《新唐书》题名')
d.add_name(HUAIXI, 'alternative', 'Huaixi Circuit', '淮西节度使', source='zhwiki')
std_attrs(HUAIXI, 782, 817, [('place.caizhou', 782, 817, 'true', 'Caizhou (Runan); Li Xilie\'s seat 782–783 and from late 784', '蔡州（汝南）；李希烈782—783年及784年末后之治所'),
                             ('place.daliang', 784, 784, 'false', 'Li Xilie\'s capital as Emperor of Chu, from Bianzhou\'s fall (first month of 784) to its recapture (eleventh month)', '李希烈称楚帝之都，自784年正月陷汴州至十一月失之')], X214)
add(HUAIXI, 'Li Xilie', '李希烈', 782, 784, src=W + ';' + X214, nen='Governor of Huaixi from his mutiny against Li Zhongchen (779); rebelled 782 as Prince of Jianxing', nzh='779年逐李忠臣为淮西节度；782年叛，称建兴王')
add(HUAIXI, 'Li Xilie', '李希烈', 784, 786, title='title.emperor', alt_en='Emperor of Chu', alt_zh='楚帝', src=W + ';' + X214, nen='Emperor of Chu at Daliang (first month of 784), era Wucheng; poisoned by Chen Xianqi (fourth month of 786)', nzh='784年正月于大梁称帝，国号楚，年号武成；786年四月为陈仙奇所鸩')
for r in [('Chen Xianqi', '陈仙奇', 786, 786, 'Poisoned Li Xilie and submitted to the court; killed by Wu Shaocheng within three months', '鸩杀李希烈，归朝；三月后为吴少诚所杀'),
          ('Wu Shaocheng', '吴少诚', 786, 809, 'Officer of Li Xilie, chosen by the army; defeated Han Quanyi and sixteen circuits (800); Prince of Puyang', '希烈部将，众共推之；800年败韩全义及十六道兵；濮阳郡王'),
          ('Wu Shaoyang', '吴少阳', 809, 814, 'Adopted "brother" of Wu Shaocheng; killed his son Wu Yuanqing and took over', '吴少诚养为弟；杀其子元庆而自立'),
          ('Wu Yuanji', '吴元济', 814, 817, 'Son of Wu Shaoyang; held the court\'s armies off for three years; captured by Li Su and executed (817)', '少阳长子；抗王师三年；817年为李愬所擒，斩于京师')]:
    add(HUAIXI, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X214)
d.add_relation(HUAIXI, TANG, 'vassal_of', start=786, end=817, certainty='certain', source=X214, note_en='Nominal: Tang appointment and titles (after Chu)', note_zh='名义上：唐授节度及官爵（楚亡后）')
d.add_relation(HUAIXI, TANG, 'merged_into', start=817, source=X214, note_en='Li Su took Caizhou; Ma Zong appointed governor', note_zh='李愬入蔡州；以马揔为节度使')
H_ids = ids(HUAIXI)
M(H_ids[0], 62, 784, 'estimate', 'enwiki;' + X214, 1.6, 784,
  'Estimate: Shen, Guang and Cai with the conquests of 783–784 (Ru, Bian, Hua, Zheng and the towns of Xu), about 62,000 km² at the height of Chu (§7b; no Cliopatria polygon). ' + DENS_N,
  '估计：申、光、蔡三州加783—784年所取（汝、汴、滑、郑及许州诸县），楚盛时约6.2万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
M(H_ids[1], 27, 800, 'estimate', 'enwiki;' + X214, 0.45, 800,
  'Estimate: Shen, Guang and Cai, about 27,000 km².8 M; "the soldiers of Cai, 35,000" at the end (Han Yu). ' + DENS_N,
  '估计：申、光、蔡三州，约2.7万平方公里。末年“蔡卒三万五千”（韩愈）。' + DENS_Z)
rate(HUAIXI, [
    dict(econ=G('D', 'Lived by plunder; civilians conscripted and buried alive at the siege of Bian.', '以剽掠为资；围汴州驱民填堑，生瘗之。'),
         mil=G('B', 'Took Ru, Xiangcheng and Bian (783–784); repelled at Chenzhou (785).', '陷汝州、襄城、汴州（783—784年）；败于陈州（785年）。'),
         cult=C_('No cultural work; Yan Zhenqing held captive and killed (785).', '无文化建树；拘杀颜真卿（785年）。'),
         tech=C_('No recorded technical change.', '史无技术变革之记载。'),
         gov=C_('An imperial court set up at Daliang for two years.', '于大梁建帝号两年。'),
         soc=G('D', 'Civilians buried alive as "wet wood"; massacres in the conquered towns.', '驱民填堑，谓之“湿薪”而生瘗之；屠所陷城邑。')),
    dict(econ=C_('Mules for war; Wu Shaoyang raised taxes daily without registers.', '地少马，乘骡以战；吴少阳不立繇役籍，随日赋敛。'),
         mil=G('B', 'Routed sixteen circuits (800); held off the empire for three years (814–817).', '败十六道之师（800年）；抗天下之兵三年（814—817年）。'),
         cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
         tech=C_('Armour painted with thunder-god stars; no other record.', '甲画雷公星文；此外无记载。'),
         gov=C_('Not appointed by the court for thirty years; succession by the army.', '三十年不廷授；军中推立节帅。'),
         soc=G('D', '"People of Shen and Cai cowed by harsh laws"; famine at the end.', '“申、蔡人劫于苛法”；末年大饥。'))])

# ================================================================== 8. Henghai (Cheng house), 782–818 (D3)
if SW['D3'] == 'a':
    T_HH = TIER(782)
    HENGHAI = newp('henghai', fields={'name_en': 'Henghai', 'name_zh': '横海', 'qualifier_en': 'Cang-Jing', 'qualifier_zh': '沧景', 'founder_en': 'Cheng Rihua', 'founder_zh': '程日华'},
        spans=[{'start': '782', 'end': '818', 'certainty': 'probable', 'source': W + ';' + X213,
                'note_en': 'From Cheng Rihua\'s election at Cangzhou (782): the soldiers killed their prefect and made Cheng Rihua, Zhang Xiaozhong\'s officer, '
                           'take the prefecture; he held it against Zhu Tao and Wang Wujun and asked the court for a circuit of his own, and the court '
                           're-established the Henghai army for him (782). His son Cheng Huaizhi "took charge on his own" (786) and was confirmed; his cousin '
                           'Cheng Huaixin shut him out (795) and was confirmed; Cheng Quan succeeded his father (805) (Xin Tangshu ch. 213). ' + D5_EN + ' ' +
                           FZ(213)[0] + ' It cooperated with the court more than its neighbours (Jingzhou was given a court-appointed prefect in 787), so '
                           'the span is probable (S109 D3 a). Ends 818: after the fall of Huaixi Cheng Quan, "uneasy", asked to go to court and gave up the '
                           'army ("Cang-Jing passed through three generations", ch. 210). ' + T_HH[0],
                'note_zh': '自程日华于沧州被推起（782年）：军士杀刺史，逼张孝忠牙将程日华领州；日华拒朱滔、王武俊，请自为一州，朝廷复置横海军以授之（782年）。'
                           '786年其子程怀直“擅知留事”，诏许之；795年从兄程怀信闭门拒之，又许之；805年程权袭父位（《新唐书》卷二百一十三）。' + D5_ZH + FZ(213)[1] +
                           '较诸镇恭顺（787年景州刺史由朝廷除授），故存续区间作“可能”（S109 D3 a）。818年而止：淮西平，程权惕不安，丐入朝，固辞军政（“沧景传三世”，'
                           '卷二百一十）。' + T_HH[1]}],
        phases=[P(782, 818, 'Cheng family', '程氏时期',
                  'From Cheng Rihua\'s election (782): the coastal prefectures of Cang and Jing under three generations of the Cheng, until Cheng Quan went to court (818).',
                  '自782年程日华被推起：沧、景滨海二州，程氏三世相继，至818年程权入朝。')],
        src=W + ';' + X213, reason='S108 D5 a (Xin Tangshu ch. 213)')
    d.add_name(HENGHAI, 'alternative', 'Cang-Jing', '沧景', source=X213, note_en='The circuit after its prefectures', note_zh='以沧、景二州称')
    std_attrs(HENGHAI, 782, 818, [('place.cangzhou_tang', 782, 818)], X213)
    for r in [('Cheng Rihua', '程日华', 782, 786, 'Officer of Zhang Xiaozhong forced by the soldiers to take Cangzhou; held it against Zhu Tao and Wang Wujun', '张孝忠牙将，为将士逼领沧州；拒朱滔、王武俊'),
              ('Cheng Huaizhi', '程怀直', 786, 795, 'Son of Cheng Rihua, took charge on his own and was confirmed; shut out by his cousin while hunting', '日华子，擅知留事，诏许之；出猎为从兄所拒'),
              ('Cheng Huaixin', '程怀信', 795, 805, 'Cousin of Cheng Huaizhi; seized the city and was confirmed', '怀直从兄；闭门夺位，诏擢留后'),
              ('Cheng Quan', '程权', 805, 818, 'Son of Cheng Huaixin (originally Cheng Zhigong); gave up the army and went to court (818)', '怀信子（本名执恭）；818年固辞军政入朝')]:
        add(HENGHAI, r[0], r[1], r[2], r[3], nen=r[4], nzh=r[5], src=W + ';' + X213)
    d.add_relation(HENGHAI, TANG, 'vassal_of', start=782, end=818, certainty='certain', source=X213, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
    d.add_relation(HENGHAI, TANG, 'merged_into', start=818, source=X213, note_en='Zheng Quan appointed governor', note_zh='以郑权代之')
    M(ids(HENGHAI)[0], 17, 800, 'estimate', 'enwiki;' + X213, 0.55, 800,
      'Estimate: Cang and Jing on the coast, about 17,000 km² (§7b; no Cliopatria polygon).8 M. ' + DENS_N,
      '估计：滨海之沧、景二州，约1.7万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
    rate(HENGHAI, [dict(econ=C_('Salt and fish of the coast "suffice of themselves".', '“濒海，有鱼盐利自给”。'),
                        mil=C_('Held Cangzhou against Zhu Tao and Wang Wujun (782–784).', '拒朱滔、王武俊以守沧州（782—784年）。'),
                        cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
                        tech=C_('No recorded technical change.', '史无技术变革之记载。'),
                        gov=C_('Hereditary succession; a court-appointed prefect at Jingzhou.', '父子相袭；景州刺史由朝廷除授。'),
                        soc=C_('Ordinary for the time.', '与时代相当。'))])
else:
    X(name_en='Henghai (Cheng family)', name_zh='横海（程氏）', start=782, end=818, outcome='i1', related_polity_id=TANG, source=W + ';' + X213,
      reason_en='S109 D3 b: a circuit that held Cangzhou for the court against Zhu Tao and Wang Wujun, accepted a court-appointed prefect at Jingzhou (787) and gave itself up when asked (818); its hereditary successions were confirmed, but it did not act on its own account (I1)',
      reason_zh='S109 D3 b：为朝廷守沧州以拒朱滔、王武俊，景州刺史由朝廷除授（787年），818年请入朝；父子相袭虽获许，而未自行征伐（I1）')

# ================================================================== 9. Xuanwu (Liu Xuanzuo's heirs), 792–799 (D4)
if SW['D4'] == 'a':
    T_XW = TIER(792)
    XUANWU = newp('xuanwu', fields={'name_en': 'Xuanwu', 'name_zh': '宣武', 'qualifier_en': 'Bianzhou', 'qualifier_zh': '汴州', 'founder_en': 'Liu Shining', 'founder_zh': '刘士宁'},
        spans=[{'start': '792', 'end': '799', 'certainty': 'probable', 'source': W + ';' + X214,
                'note_en': 'From the army\'s choice of Liu Shining (fourth month of 792): when the loyalist governor Liu Xuanzuo died, the court named Wu Cou, '
                           'but the soldiers killed the officers who opposed them and set Liu Xuanzuo\'s son on the dais; the chancellor Dou Can advised that '
                           '"the men of Bian, leaning on Li Na, are demanding the appointment" and the court confirmed him. Li Wanrong expelled Liu Shining '
                           '(794) and was confirmed in turn (Xin Tangshu ch. 214). ' + D5_EN + ' ' + FZ(214)[0] + ' A short polity of a mutinous army (S109 D4 a). '
                           'Ends 799: on Li Wanrong\'s death the army supervisor and Deng Weigong sent his son Li Nai to the capital, and the court\'s '
                           'governor Dong Jin took over ("Xuanwu passed through four generations and was destroyed", ch. 210). Nominal start 784 (Liu Xuanzuo '
                           'appointed to Bian, a loyalist governor). ' + T_XW[0],
                'note_zh': '自军中立刘士宁起（792年四月）：忠于朝廷之节度使刘玄佐卒，朝廷以吴凑代之，军士杀异议之将，奉玄佐子坐重榻为留后；宰相窦参谓“汴人挟李纳以邀命”，'
                           '遂授之。794年李万荣逐士宁，复授之（《新唐书》卷二百一十四）。' + D5_ZH + FZ(214)[1] + '乃骄兵所立之短期政权（S109 D4 a）。799年而止：'
                           '李万荣死，监军与邓惟恭执其子李迺送京师，朝廷以董晋代之（“宣武传四世而灭”，卷二百一十）。名义起始：784年（刘玄佐镇汴，忠于朝廷）。' + T_XW[1]}],
        phases=[P(792, 799, 'Liu Shining and Li Wanrong', '刘士宁、李万荣时期',
                  'Short phase: the whole polity. From the army\'s choice of Liu Shining (792): Bian, Song, Bo and Ying under governors made by the Xuanwu army, until Dong Jin\'s arrival (799).',
                  '短阶段：政权全期。自792年军中立刘士宁起：汴、宋、亳、颍四州，节帅由宣武军拥立，至799年董晋至镇。')],
        src=W + ';' + X214, reason='S108 D5 a (Xin Tangshu ch. 214)')
    std_attrs(XUANWU, 792, 799, [('place.daliang', 792, 799, 'true', 'Bianzhou (Daliang)', '汴州（大梁）')], X214)
    add(XUANWU, 'Liu Shining', '刘士宁', 792, 794, src=W + ';' + X214, nen='Son of Liu Xuanzuo, set up by the soldiers; cruel and dissolute; expelled by Li Wanrong while hunting', nzh='刘玄佐子，军士所立；淫乱残忍；出猎为李万荣所逐')
    add(XUANWU, 'Li Wanrong', '李万荣', 794, 799, sp='', cert='probable', src=W + ';' + X214, nen='Officer from Liu Xuanzuo\'s village; seized Bianzhou and was confirmed; died 799', nzh='玄佐同里之大将；夺汴州，授留后，进节度使；799年卒')
    d.add_relation(XUANWU, TANG, 'vassal_of', start=792, end=799, certainty='certain', source=X214, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
    d.add_relation(XUANWU, TANG, 'merged_into', start=799, source=X214, note_en='Dong Jin appointed by the court', note_zh='朝廷以董晋代之')
    M(ids(XUANWU)[0], 33, 795, 'estimate', 'enwiki;' + X214, 1.5, 795,
      'Estimate: Bian, Song, Bo and Ying, about 33,000 km² (§7b; no Cliopatria polygon).6 M. ' + DENS_N,
      '估计：汴、宋、亳、颍四州，约3.3万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
    rate(XUANWU, [dict(econ=C_('Revenue spent on the soldiers\' rewards (200,000 strings at Li Wanrong\'s accession).', '赋入以赏军（李万荣以二十万缗劳军）。'),
                       mil=C_('No war of its own; mutinies and the dispatch of troops to the west.', '无自行之征战；兵变及遣兵防秋。'),
                       cult=C_('No cultural work of its own in the record.', '史无本镇之文化建树。'),
                       tech=C_('No recorded technical change.', '史无技术变革之记载。'),
                       gov=G('D', 'Two governors expelled by their own troops; a failed mutiny (795).', '二帅为本军所逐；795年兵变未遂。'),
                       soc=G('D', 'Mutineers "killed and plundered thousands" (795); Liu Shining\'s abuses.', '乱兵“杀掠数千人”（795年）；刘士宁淫虐。'))])
else:
    X(name_en='Xuanwu (Liu Shining and Li Wanrong)', name_zh='宣武（刘士宁、李万荣）', start=792, end=799, outcome='i1', related_polity_id=TANG, source=W + ';' + X214,
      reason_en='S109 D4 b: seven years in which the Xuanwu army set up and expelled governors whom the court confirmed, without any war, treaty or administration of its own; a mutinous garrison, not a regime (I1)',
      reason_zh='S109 D4 b：七年间宣武军废立节帅而朝廷授之，无自行之征战、盟约或治理；乃骄兵之镇，非政权（I1）')

# ================================================================== 10. Zelu (the Liu), 825–844 (D5)
if SW['D5'] == 'a':
    T_Z = TIER(825)
    ZELU = newp('zelu', fields={'name_en': 'Zelu', 'name_zh': '泽潞', 'qualifier_en': 'Liu family', 'qualifier_zh': '刘氏', 'founder_en': 'Liu Congjian', 'founder_zh': '刘从谏'},
        spans=[{'start': '825', 'end': '844', 'certainty': 'probable', 'source': W + ';' + X214,
                'note_en': 'From Liu Congjian\'s succession (825): when Liu Wu died his son kept his death secret, took over and bribed the chancellor Li Fengji '
                           'and the eunuch Wang Shoucheng; against the argument that "Shangdang is an inner circuit, unlike Hebei", Emperor Jingzong confirmed him '
                           '(Xin Tangshu ch. 214). He moved the seat back to Luzhou, ran his own salt, iron and horse trade, quarrelled openly with the court after '
                           'the Ganlu Incident (835), and on his death (843) his nephew Liu Zhen took over "as in the old Hebei manner". ' + D5_EN + ' ' + FZ(214)[0] +
                           ' The court\'s acceptance of 825 was bought, and in 843 it refused and won within a year, so the span is probable (S109 D5 a). Ends 844: '
                           'with Xing, Ming and Ci gone over to Chengde and Weibo, Guo Yi killed Liu Zhen (eighth month of 844) and sent his head to Wang Zai '
                           '("three generations, twenty-six years", ch. 214). Nominal start 820 (Liu Wu, the court\'s appointee, who defied the army supervisor in 822). ' + T_Z[0],
                'note_zh': '自刘从谏袭位起（825年）：刘悟卒，其子匿丧知留后，赂宰相李逢吉、宦官王守澄；朝议谓“上党内镇，与河朔异”，敬宗终授之（《新唐书》卷二百一十四）。'
                           '还治潞州，自榷马、熬盐、货铜铁；甘露之变后公然与朝廷相猜（835年）；843年卒，从子刘稹请“如河朔故事”。' + D5_ZH + FZ(214)[1] +
                           '825年之授节系贿赂所致，843年朝廷不许而一年平之，故存续区间作“可能”（S109 D5 a）。844年而止：邢、洺、磁三州降成德、魏博，郭谊杀刘稹（844年八月），'
                           '函首送王宰（“自悟至稹三世，凡二十六年”，卷二百一十四）。名义起始：820年（朝廷所授之刘悟，822年囚监军）。' + T_Z[1]}],
        phases=[P(825, 844, 'Liu Congjian and Liu Zhen', '刘从谏、刘稹时期',
                  'From Liu Congjian\'s succession (825): the five prefectures of Ze, Lu, Xing, Ming and Ci, estranged from the court after 835, until Liu Zhen\'s death (844).',
                  '自825年刘从谏袭位起：泽、潞、邢、洺、磁五州，835年后与朝廷相猜，至844年刘稹死。')],
        src=W + ';' + X214, reason='S108 D5 a (Xin Tangshu ch. 214)')
    d.add_name(ZELU, 'alternative', 'Zhaoyi Circuit', '昭义军', source='zhwiki', note_en='The circuit\'s army name', note_zh='军号')
    std_attrs(ZELU, 825, 844, [('place.luzhou_tang', 825, 844, 'true', 'Liu Congjian moved the seat back from Xingzhou to Luzhou', '刘从谏自邢州还治潞州')], X214)
    add(ZELU, 'Liu Congjian', '刘从谏', 825, 843, src=W + ';' + X214, nen='Son of Liu Wu; succeeded by bribery (825); Prince of Pei; denounced the eunuchs after the Ganlu Incident; died 843', nzh='刘悟子；825年赂权要袭位；沛国公；甘露之变后上书论宦官；843年卒')
    add(ZELU, 'Liu Zhen', '刘稹', 843, 844, src=W + ';' + X214, nen='Nephew and adopted heir of Liu Congjian; refused by Emperor Wuzong; killed by Guo Yi (844)', nzh='从谏从子，立为嗣；武宗不许；844年为郭谊所杀')
    d.add_relation(ZELU, TANG, 'vassal_of', start=825, end=843, certainty='certain', source=X214, note_en='Nominal: Tang appointment and titles', note_zh='名义上：唐授节度及官爵')
    d.add_relation(ZELU, TANG, 'merged_into', start=844, source=X214, note_en='Lu Jun appointed governor', note_zh='以卢钧为节度使')
    M(ids(ZELU)[0], 37, 835, 'estimate', 'enwiki;' + X214, 1.0, 835,
      'Estimate: Ze, Lu, Xing, Ming and Ci, about 37,000 km² (§7b; no Cliopatria polygon).9 M. ' + DENS_N,
      '估计：泽、潞、邢、洺、磁五州，约3.7万平方公里（§7b；Cliopatria无多边形）。' + DENS_Z)
    rate(ZELU, [dict(econ=G('B', 'Own trade in horses, salt, copper and iron: 100,000 strings a year.', '岁榷马征商，熬盐，货铜铁，收缗十万。'),
                     mil=C_('Held off five circuits for a year; fell to defection (844).', '抗五镇之兵一年；以叛降而亡（844年）。'),
                     cult=C_('Gave refuge to the families of the Ganlu victims.', '收容甘露之变受害者之家属。'),
                     tech=C_('The Jinliang horse breed of Luzhou; no other record.', '潞州津梁种马；此外无记载。'),
                     gov=C_('Hereditary succession bought from the court.', '以贿赂得世袭。'),
                     soc=G('D', 'Merchants\' agents preyed on the counties; 300 families exterminated.', '贾人子为牙将，暴横州县；夷李万江三族三百馀家。'))])
else:
    X(name_en='Zelu (Liu Congjian and Liu Zhen)', name_zh='泽潞（刘从谏、刘稹）', start=825, end=844, outcome='i1', related_polity_id=TANG, source=W + ';' + X214,
      reason_en='S109 D5 b: an inner circuit whose succession the court allowed for bribes (825) and refused successfully when it chose to (843–844); the court could still appoint and remove (I1)',
      reason_zh='S109 D5 b：内镇，825年朝廷以贿赂许其袭位，843—844年不许而平之；朝廷犹能除授、废黜（I1）')

# ================================================================== 11. exclusions (standards §2a)
X(name_en='Yiwu (Zhang Xiaozhong and Zhang Maozhao)', name_zh='义武（张孝忠、张茂昭）', start=782, end=810, outcome='i1', related_polity_id=TANG, source=W + ';' + X210,
  reason_en='S109 test: Yi and Ding, split from Chengde for Zhang Xiaozhong (782), passed to his son (791) but fought for the court against Li Weiyue, Zhu Tao and Wang Chengzong, and Zhang Maozhao handed the circuit to the court (810); the Xin Tangshu puts Zhang Xiaozhong among those who "showed loyalty to shield the royal house" (ch. 210), outside the Fanzhen (I1)',
  reason_zh='S109检验：782年割成德易、定二州授张孝忠，791年传子茂昭，然屡为朝廷讨李惟岳、朱滔、王承宗，810年茂昭举族入朝；《新唐书》以孝忠为“暴忠纳诚，以屏王室”者，不入《藩镇传》（卷二百一十；I1）')
X(name_en='Henghai (Li Tongjie)', name_zh='横海（李同捷）', start=826, end=829, outcome='i1', related_polity_id=TANG, source=W + ';' + X213,
  reason_en='S109 test: Li Quanlüe was the court\'s appointee (822); his son Li Tongjie took over (826) but was never confirmed, and the armies of six circuits reduced him within three years (829) — a refused succession without a state proclaimed, not a circuit where confirmation had become a formality (I1; S108 D5)',
  reason_zh='S109检验：李全略为朝廷所授（822年）；其子同捷826年自领留后，终未受节，六镇之兵三年平之（829年）；乃求袭不许，亦未建号，非朝廷授节徒具形式之镇（I1；S108 D5）')
X(name_en='Li Lingyao\'s Bianzhou', name_zh='李灵曜据汴州', start=776, end=776, outcome='i3', related_polity_id=TANG, source=W + ';' + X210,
  reason_en='S109 test: the officer Li Lingyao seized Bianzhou on the governor\'s death (fifth month of 776) and was crushed by Ma Sui, Li Zhongchen and Li Mian with Tian Yue\'s relief army within about four months; no state, under a year (I3)',
  reason_zh='S109检验：776年五月汴宋留后田神玉卒，李灵曜据汴州，马燧、李忠臣、李勉合讨，田悦往救不克，约四月而败；未建号，不足一年（I3）')

# ================================================================== 12. events
E_SET = ev('Hebei settlement of 763', '河北之安置（763年）', 'evt.treaty', 763, 763,
           [(WEIBO, 'party', 'start'), (CHENGDE, 'party', 'start'), (LULONG, 'party', 'start'), (XIANGWEI, 'party', 'start'), (TANG, 'party')],
           'At Pugu Huai\'en\'s request the surrendered Yan generals Tian Chengsi, Li Baochen, Li Huaixian and Xue Song kept their armies and prefectures as Tang governors, with iron charters.',
           '仆固怀恩奏请分帅河北：降将田承嗣、李宝臣、李怀仙、薛嵩各领旧部州县为唐节度使，赐铁券。', src=W + ';' + X210)
d.link_event('E00369', WEIBO, 'party', note_en='The Hebei circuits were formed from the surrendered Yan generals', note_zh='河北诸镇出自降唐之燕将', source='enwiki')
ev('Proclamation of the Four Kings', '四镇称王', 'evt.revolt', 782, 784,
   [(LULONG, 'party'), (WEIBO, 'party'), (CHENGDE, 'party'), (PINGLU, 'party'), (TANG, 'affected')],
   'Zhu Tao (Ji), Tian Yue (Wei), Wang Wujun (Zhao) and Li Na (Qi) proclaimed themselves kings at an altar west of Weizhou (tenth month of 782), using the Tang calendar; they gave up the titles at the amnesty of 784.',
   '朱滔（冀）、田悦（魏）、王武俊（赵）、李纳（齐）于魏州西筑坛祀天称王（782年十月），用唐正朔；784年大赦后去号。', src=W + ';' + X212)
ev('Li Xilie\'s proclamation of Chu', '李希烈称楚帝', 'evt.revolt', 784, 784, [(HUAIXI, 'party'), (TANG, 'affected')],
   'Refusing the amnesty of 784, Li Xilie proclaimed himself Emperor of Chu at Daliang with the era Wucheng.',
   '拒784年之大赦，李希烈于大梁称帝，国号楚，改元武成。', src=W + ';' + X214)
ev('Tian Chengsi\'s seizure of Xiangwei', '田承嗣袭取相卫', 'evt.invasion', 775, 775, [(WEIBO, 'party'), (XIANGWEI, 'affected', 'end')],
   'After Pei Zhiqing drove out Xue E, Tian Chengsi seized Xiangzhou, Weizhou, Mingzhou and Cizhou on the pretext of relief, and defied the coalition of eight circuits sent against him.',
   '裴志清逐薛㟧后，田承嗣阳言救援，袭取相、卫、洺、磁，拒八道之师。', src=W + ';' + X210)
ev('Li Xilie\'s campaign against Liang Chongyi', '李希烈讨梁崇义', 'evt.invasion', 781, 781, [(SHANNAN, 'affected', 'end'), (TANG, 'party')],
   'Sent by Emperor Dezong, Li Xilie defeated Liang Chongyi\'s generals at the Man River and Shukou; Xiangyang opened its gates and Liang drowned himself.',
   '德宗命李希烈讨梁崇义，破其将于蛮水、疎口；襄阳开门，崇义投井死。', src='enwiki;' + X213)
ev('Tian Hongzheng\'s submission', '田弘正归朝', 'evt.annexation', 812, 812, [(WEIBO, 'affected', 'end'), (TANG, 'party')],
   'Chosen by the Weibo army in place of Tian Ji\'an\'s child, Tian Xing (Tian Hongzheng) offered the six prefectures to the court, asked for its officials and paid its taxes.',
   '魏博军废田季安幼子，推田兴（田弘正），弘正以六州归朝，请吏输赋。', src=W + ';' + X210)
ev('Shi Xiancheng\'s mutiny', '史宪诚之乱', 'evt.revolt', 822, 822, [(WEIBO, 'party', 'start')],
   'After Tian Bu\'s army broke up in the Chengde campaign and he killed himself, the soldiers made Shi Xiancheng commander and the court confirmed him.',
   '田布讨成德，军溃自刎，众推史宪诚，朝廷授以节。', src=W + ';' + X210)
d.link_event('E00375', HUAIXI, 'affected', marks='end', note_en='Li Su took Caizhou and captured Wu Yuanji (817)', note_zh='李愬入蔡州，擒吴元济（817年）', source=X214)
ev('Campaign against Li Shidao', '讨李师道之役', 'evt.war', 818, 819, [(PINGLU, 'affected', 'end'), (TANG, 'party')],
   'The armies of Xuanwu, Weibo, Yicheng, Wuning and Henghai invaded Zi-Qing; Liu Wu turned back on Yunzhou and killed Li Shidao (second month of 819).',
   '宣武、魏博、义成、武宁、横海五道兵讨淄青；刘悟反攻郓州，斩李师道（819年二月）。', src=W + ';' + X213)
if G2a:
    ev('Wang Chengzong\'s submission', '王承宗归顺', 'evt.treaty', 818, 818, [(CHENGDE, 'affected', 'end'), (TANG, 'party')],
       'After the fall of Huaixi Wang Chengzong sent two sons as hostages through Tian Hongzheng, gave up De and Di and asked for the court\'s officials and taxes.',
       '淮西平，王承宗因田弘正遣二子入质，献德、棣二州，入租赋，待天子署吏。', src=W + ';' + X211)
ev('Wang Tingcou\'s mutiny', '王廷凑之乱', 'evt.revolt', 821, 822, [(CHENGDE, 'party', 'start' if G2a else '')],
   'Wang Tingcou killed Tian Hongzheng at Zhenzhou (seventh month of 821) and held off the armies of six circuits until the court confirmed him (822).',
   '王廷凑杀田弘正于镇州（821年七月），抗六镇之师，822年朝廷授以节。', src=W + ';' + X211)
ev('Li Keyong\'s conquest of Youzhou', '李克用取幽州', 'evt.invasion', 894, 895, [(LULONG, 'affected', 'end'), (LTANG, 'party')],
   'Li Keyong defeated Li Kuangchou at Juyong Pass, entered Youzhou and installed Liu Rengong with his own men commanding the troops.',
   '李克用败李匡筹于居庸关，入幽州，留刘仁恭守之，以亲信分典其兵。', src=W + ';' + X212)
if SW['D1'] == 'a':
    ev('Massacre of the Weibo Yaya army', '魏博牙军之诛', 'evt.coup', 906, 906, [(WEIBO, 'party', 'end'), (TANG, 'party')],
       'Luo Shaowei, with troops sent by Zhu Quanzhong hidden in a funeral train, destroyed his own Yaya army (some eight thousand households); Zhu\'s army put down the mutinies that followed.',
       '罗绍威借朱全忠兵，藏甲于葬具以入，夷牙军凡八千族；朱军平其后之兵变。', src=W + ';' + X210)
else:
    ev('Massacre of the Weibo Yaya army', '魏博牙军之诛', 'evt.coup', 906, 906, [(WEIBO, 'party'), (TANG, 'party')],
       'Luo Shaowei, with troops sent by Zhu Quanzhong hidden in a funeral train, destroyed his own Yaya army (some eight thousand households); Zhu\'s army put down the mutinies that followed.',
       '罗绍威借朱全忠兵，藏甲于葬具以入，夷牙军凡八千族；朱军平其后之兵变。', src=W + ';' + X210)
    ev('Yang Shihou\'s seizure of Weibo', '杨师厚夺魏博', 'evt.coup', 912, 912, [(WEIBO, 'affected', 'end'), (LLIANG, 'party')],
       'The Later Liang general Yang Shihou drove out Luo Zhouhan and was made governor of Weibo.',
       '后梁将杨师厚逐罗周翰，领魏博节度使。', src='enwiki;zhwiki')
if SW['D3'] == 'a':
    ev('Cheng Quan\'s surrender of Henghai', '程权以横海入朝', 'evt.annexation', 818, 818, [(HENGHAI, 'affected', 'end'), (TANG, 'party')],
       'After the fall of Huaixi, Cheng Quan asked to go to court and gave up the army; the court appointed Zheng Quan.',
       '淮西平，程权丐入朝，固辞军政；朝廷以郑权代之。', src=W + ';' + X213)
if SW['D4'] == 'a':
    ev('Xuanwu mutiny of 792', '宣武兵变（792年）', 'evt.revolt', 792, 792, [(XUANWU, 'party', 'start')],
       'The Xuanwu soldiers rejected the court\'s nominee Wu Cou, killed the officers who opposed them and set up Liu Xuanzuo\'s son Liu Shining.',
       '宣武军拒朝廷所授之吴凑，杀异议之将，立刘玄佐子刘士宁。', src=W + ';' + X214)
if SW['D5'] == 'a':
    ev('Zelu campaign', '讨刘稹之役', 'evt.war', 843, 844, [(ZELU, 'affected', 'end'), (TANG, 'party'), (CHENGDE, 'party'), (WEIBO, 'party')],
       'Emperor Wuzong refused Liu Zhen\'s succession and sent the armies of Hedong, Heyang, Chengde, Weibo and Zhongwu; after Xing, Ming and Ci surrendered, Guo Yi killed Liu Zhen.',
       '武宗不许刘稹袭位，发河东、河阳、成德、魏博、忠武诸军讨之；邢、洺、磁三州降，郭谊杀刘稹。', src=W + ';' + X214)

# ================================================================== 13. Tang 763–904: the circuits are not counted twice (§7b)
for sid, a, ay, p, py, en_, zh_ in [
        ('P00266-03', 2770.5, 800, 42.5, 800,
         'Derived: Cliopatria (gis) 768–829 snapshot (3,093.5, drawn with the autonomous circuits; Hexi and the west under Tibet) less Weibo (45), Chengde (38), Lulong (76), '
         'Pinglu (120), Huaixi (27) and Henghai (17), polities of their own in 800 (S109). Population: the modern estimate for 800 in enwiki\'s table (50.6 M) less the '
         'same circuits\' estimates (8.1 M).',
         '推算：Cliopatria（gis）768—829年快照（309.35万，含自治诸镇；河西与西域属吐蕃）减去800年另为政权之魏博（4.5万）、成德（3.8万）、卢龙（7.6万）、平卢（12万）、'
         '淮西（2.7万）、横海（1.7万）（S109）。人口：英文维基表中800年之今人估计（5060万）减去诸镇估计（810万）。'),
        ('P00266-08', 2763.4, 855, 46.2, 850,
         'Derived: Cliopatria (gis) 850–859 snapshot (2,907.4) less Weibo (43), Chengde (31) and Lulong (71) (S109); the later snapshots (3.0–3.1 M) add Hexi, which the Guiyi '
         'Circuit (P00345), a polity of its own, held. Population estimate between the modern figures for 800 and 900, less the three circuits (3.85 M).',
         '推算：Cliopatria（gis）850—859年快照（290.74万）减去魏博（4.3万）、成德（3.1万）、卢龙（7.1万）（S109）；其后快照（302万—312万）加入河西，而河西为归义军（P00345）所据。'
         '人口估计介于800年与900年今人估计之间，减去三镇（385万）。'),
        ('P00266-09', 2766.4, 875, 41.4, 875,
         'Derived: Cliopatria (gis) 850–859 snapshot as the extent at 875 (2,907.4) less Weibo (42), Chengde (31) and Lulong (68) (S109); the regional regimes from 883 '
         '(S97 D1 a) are polities in the data and are not counted after their starts. Population estimate (45 M) less the three circuits (3.65 M).',
         '推算：以Cliopatria（gis）850—859年快照为875年疆域（290.74万），减去魏博（4.2万）、成德（3.1万）、卢龙（6.8万）（S109）；883年后之割据诸政权（S97 D1 a）在本库另为政权，'
         '自其起始不计入。人口估计（4500万）减去三镇（365万）。')]:
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=ay, area_method='derived', area_source='cliopatria;' + X210, area_certainty='probable',
                  population_m=f'{p:g}', population_year=py, population_method='estimate', population_source='enwiki', population_certainty='disputed',
                  note_en=en_, note_zh=zh_, source='cliopatria;enwiki', reason='S109: the autonomous circuits are polities of their own (§7b, no double counting)')

def rerate(scope, why=''):
    """Recompute Duration, Area and Population of an existing phase (V15) and keep its six qualitative grades and lines."""
    old = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    keep = {k: v for k, v in old.items() if k not in ('scope_id', 'dur', 'area', 'pop', 'dur_why_en', 'dur_why_zh', 'area_why_en', 'area_why_zh',
                                                      'pop_why_en', 'pop_why_zh', 'method', 'rubric_version', 'prompt_version', 'rated_on') and v}
    d.set_rating(scope, source='enwiki', rubric_version=old['rubric_version'] or '2.1', prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] or 'ai_assisted', rated_on=old['rated_on'], **keep)
for sc in ('P00266-03', 'P00266-08', 'P00266-09', 'P00386-01', 'P00386-02', 'P00366-01'):
    rerate(sc)

d.save()
print('S109: switches', SW, 'new polities', NEW)
