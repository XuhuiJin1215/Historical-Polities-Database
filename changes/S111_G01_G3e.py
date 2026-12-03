"""S111 — S3-G01-G3e: East Asia gap-filling 617–907, part 5: the late-Tang circuits under the v1.39 I6 filter (S110 D1 a).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S111-G01-G3e.md. Template: changes/S110_G01_G3d.py and S109 (extending a polity back).

The filter row "Tang circuits, 875–907" (standards v1.39) admits the circuits of the Xin Tangshu Fanzhen monographs (ch. 210–214), the regimes of the
Five Dynasties annals, the Ten Kingdoms and the Jiu Wudai shi's hereditary houses (ch. 132–133), plus F3 (hegemony for about 25 years). This script:
  1. Dingnan before 982 (Li Renfu's house, Jiu Wudai shi ch. 132): tested under I1 — the Tuoba-Li house held Xia, Sui, Yin, You and Jing from 881,
     passed the circuit within the family, beat off a Later Tang army sent to replace it (933) and "had never come to court in person" until Li Jipeng
     (Song shi ch. 485). D1: one polity with Western Xia (P00472 extended back) or a polity of its own; D2: from 881 or 883.
  2. Xuanwu under Zhu Quanzhong before Later Liang (his career opens the Liang annals of the Jiu Wudai shi, ch. 1–2; F3 from 887): D3 Later Liang
     extended back to 883 (Later Tang precedent, S97 D1 a), to 887, or left at 907. Under D3 a/b Tang 904–907 is re-measured (the lands under Zhu
     Quanzhong are his polity's; §7b no double counting).
  3. Guiyi (P00345): the span note records that it passes the filter by F3.
  4. The circuits cut by the filter: `filter` exclusions (S110 report §2 rows 4–10, 14, 16, 18–20, 22–26, 28, 32, and Yiwu 879–907).
The count after 907 (report §5) is in the report only: about 20–24 regimes at once around 908–910, under the threshold, so no filter after 907.

Switches (recommendation first; see the report):
  D1 Dingnan: 'a' one polity with Western Xia (P00472 from 881; §3.3 and the Chengde, Lulong, Later Tang and Qi precedents) | 'b' a polity of its own
     881–982, succeeded by Western Xia (the Cambridge History's ca. 982 start of the Xia state kept as a polity boundary).
  D2 Dingnan start: 'a' 881 (Tuoba Sigong made acting governor of Xia, Sui and Yin with his own Tangut and Han army) | 'b' 883 (Duke of Xia, the
     surname Li and the five prefectures).
  D3 Xuanwu: 'a' Later Liang from 883 (appointed governor, entered Bianzhou in the seventh month) | 'b' from 887 (his victory over Qin Zongquan
     before Bianzhou; F3 hegemony from then) | 'c' unchanged (907; 883 recorded as the nominal start; Tang 904–907 unchanged).

Run from the repo root:  python changes/S111_G01_G3e.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S111_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert SW['D1'] in 'ab' and SW['D2'] in 'ab' and SW['D3'] in 'abc', SW
d = Data('.', session='S111')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
TANG, LLIANG, LTANG, LJIN, LHAN, LZHOU, NSONG = 'P00266', 'P00379', 'P00395', 'P00408', 'P00414', 'P00422', 'P00426'
WXIA, GUIYI, QI_LMZ = 'P00472', 'P00345', 'P00376'
JW1, JW2, JW132, JW133 = 'jiuwudaishi1_ws', 'jiuwudaishi2_ws', 'jiuwudaishi132_ws', 'jiuwudaishi133_ws'
SS485, ZZ256, ZZ266 = 'songshi485_ws', 'zztj256_ws', 'zztj266_ws'
X210, X211, X212, X213, X214 = (f'xintangshu{n}_ws' for n in range(210, 215))
FZ = ';'.join((X210, X211, X212, X213, X214))

WS_NOTE = 'Read in the built-in browser on 2026-11-10 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
d.add_source(JW1, 'Xue Juzheng et al., Jiu Wudai shi (旧五代史), ch. 1, Annals of Liang Taizu 1 (梁太祖纪一), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/舊五代史/卷1', '2026-11-10', WS_NOTE)
d.add_source(JW2, 'Xue Juzheng et al., Jiu Wudai shi (旧五代史), ch. 2, Annals of Liang Taizu 2 (梁太祖纪二), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/舊五代史/卷2', '2026-11-10', WS_NOTE)
d.add_source(JW133, 'Xue Juzheng et al., Jiu Wudai shi (旧五代史), ch. 133, Hereditary Houses 2 (世袭列传二: 高季兴, 马殷, 钱镠 and their heirs), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/舊五代史/卷133', '2026-11-10', WS_NOTE)
d.add_source(SS485, 'Toqto\'a et al., Song shi (宋史), ch. 485, Foreign States 1: Xia, part 1 (外国一 夏国上), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/宋史/卷485', '2026-11-10', WS_NOTE)
d.add_source(ZZ266, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 266 (Hou Liang ji 1, 907–908), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/資治通鑑/卷266', '2026-11-10', WS_NOTE)

# ------------------------------------------------------------------ helpers (as S109/S110)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def add(pid, en, zh, s='', e='', title='title.jiedushi', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role='monarch', title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, att, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def restart_attr(pid, att, val, role, old_start, new_start, src, nen=None, nzh=None):
    """Move the start of an existing attribute row (its key) by deleting and re-adding it with the same fields."""
    r = next(a for a in d.t['polity_attributes'] if (a['polity_id'], a['attribute'], a['value_id'], a['role'], a['start']) == (pid, att, val, role, str(old_start)))
    keep = {k: r[k] for k in ('start_precision', 'end_precision', 'share_pct', 'share_year', 'certainty', 'note_en', 'note_zh') if k in r}
    if nen is not None: keep['note_en'] = nen
    if nzh is not None: keep['note_zh'] = nzh
    end, prim = r['end'], r['is_primary']
    d.delete_attribute(pid, att, val, role, str(old_start), reason=f'start moved to {new_start} (S111)', source=src)
    d.add_attribute(pid, att, val, role, start=str(new_start), end=end, is_primary=prim, source=src, **keep)
def M(sid, a, ay, p, py, nen, nzh, am='estimate', asrc='enwiki', acert='disputed', pcert='disputed', psrc='enwiki'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method='estimate', population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=asrc if asrc == psrc else f'{asrc};{psrc}')
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def G(g, en, zh):
    return (g, en, zh)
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
def rerate(scope):
    """Recompute Duration, Area and Population of an existing phase (V15) and keep its six qualitative grades and lines (S109)."""
    old = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    keep = {k: v for k, v in old.items() if k not in ('scope_id', 'dur', 'area', 'pop', 'dur_why_en', 'dur_why_zh', 'area_why_en', 'area_why_zh',
                                                      'pop_why_en', 'pop_why_zh', 'method', 'rubric_version', 'prompt_version', 'rated_on') and v}
    d.set_rating(scope, source='enwiki', rubric_version=old['rubric_version'] or '2.1', prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] or 'ai_assisted', rated_on=old['rated_on'], **keep)
FILTER_EN = ('Passes the I6 filter of the Tang circuits 875–907 (standards v1.39, S110 D1 a): ')
FILTER_ZH = '通过唐末藩镇（875—907年）之I6筛选（标准v1.39，S110 D1 a）：'
DENS_N = 'Population estimate: no count survives (the circuits did not report their households to the court); an order of magnitude from the number of prefectures (D11).'
DENS_Z = '人口估计：无数可考（诸镇户口不申朝廷）；据州数所估之数量级（D11）。'

# ================================================================== 1. Dingnan before 982 (D1, D2)
DS = 881 if SW['D2'] == 'a' else 883
ONE = SW['D1'] == 'a'
SRC_D = W + ';' + JW132 + ';' + SS485
START_D_EN = {
    881: ('From Tuoba Sigong\'s rising against Huang Chao (881): the Tangut chief, who had made himself prefect of Youzhou at the end of the Xiantong era, '
          'raised "several tens of thousands" of Tangut and Han troops and was made acting governor of Xia, Sui and Yin (Zhonghe 1, 881); the court '
          'named the circuit Dingnan, created him Duke of Xia and gave him the imperial surname Li (883). Some modern accounts date the "Li regime of Xiazhou" '
          'from the dukedom (883). '),
    883: ('From Tuoba Sigong\'s creation as Duke of Xia with the imperial surname Li and the five prefectures of Xia, Sui, Yin, You and Jing (Zhonghe 3, '
          '883), after he had helped Li Keyong retake Chang\'an (S111 D2 b). Nominal start 881 (acting governor of Xia, Sui and Yin with his own Tangut and '
          'Han army). ')}[DS]
START_D_ZH = {
    881: ('自拓跋思恭起兵讨黄巢起（881年）：党项酋长思恭咸通末据宥州自称刺史，至是集党项羌与汉兵数万，授权知夏绥银节度留后（中和元年，881年）；朝廷赐夏州'
          '定难军号，883年封夏国公，赐姓李。今人或以封夏国公（883年）为“夏州李氏政权”之始。'),
    883: ('自拓跋思恭封夏国公、赐姓李、统夏绥银宥静五州起（中和三年，883年），时随李克用收复长安（S111 D2 b）。名义起始：881年（以党项、汉兵权知夏绥银节度留后）。')}[DS]
I1_D_EN = ('The house passed the circuit within the family (Sigong to his brother Sijian 886, Yichang 908 (Sijian\'s son in the Jiu Wudai shi, Sigong\'s grandson in the Song shi), the clansman Renfu chosen by '
           'the army 909), held Xiazhou against Jin and Qi (910), and when Later Tang named Li Yichao to Yanzhou and sent An Congjin with "fifty thousand '
           'horse and foot" to take his place, Yichao kept the gates shut for a hundred days until the court withdrew and confirmed him (933; Jiu Wudai shi '
           'ch. 132). The governors "had never come to court in person" until Li Jipeng (Song shi ch. 485): an I1 polity under nominal Tang, Five Dynasties '
           'and Song titles. ' + FILTER_EN + 'Li Renfu\'s house is one of the four hereditary houses of the Jiu Wudai shi (ch. 132). ')
I1_D_ZH = ('思恭卒，弟思谏继之（886年），思谏卒，三军立彝昌（908年；《旧五代史》作思谏子，《宋史》作思恭孙），彝昌遇害，军吏迎立族子仁福（909年）；910年固守夏州拒晋、岐之师；933年后唐以李彝超为延州'
           '留后、遣药彦稠以兵五万送安从进代之，彝超闭城不受代，围攻百日，朝廷班师而复授以节（《旧五代史》卷一百三十二）。“自上世以来，未尝亲觐”（《宋史》'
           '卷四百八十五）：名义上奉唐、五代及宋之官爵，实为I1政权。' + FILTER_ZH + '李仁福一家为《旧五代史》世袭列传四家之一（卷一百三十二）。')
END_D_EN = ('In 982 the young Li Jipeng, facing a revolt of his kinsmen at Yinzhou, went to Kaifeng "with his clan", handed over the five prefectures and '
            'asked to stay at the capital; the Song summoned his relatives to court and governed the prefectures (Song shi ch. 485). ')
END_D_ZH = ('982年李继捧以年少、宗族离心，银州李克远等举兵来袭，乃“率族人入朝”，献夏、绥、银、宥、静五州，愿留京师；宋召其缌麻以上亲赴阙，以其地为郡县（《宋史》卷四百八十五）。')
TIER_D = ('Evidence tier A (I4 v1.24): first contemporary record {} (Tang court records used by the Tang histories).'.format(DS),
          '证据等级A（I4 v1.24）：最早同时代记载为{}年（两唐书所据唐朝廷记录）。'.format(DS))
P_D = [P(DS, 933, 'Tuoba Sigong to Li Renfu', '拓跋思恭至李仁福时期',
         f'From {"Tuoba Sigong\'s rising against Huang Chao" if DS == 881 else "Tuoba Sigong\'s creation as Duke of Xia"} ({DS}): the Tuoba-Li house held the five '
         'prefectures of the Ordos under Tang and then Later Liang titles, kept Xiazhou against Jin and Qi (910), and took Later Tang\'s titles (924).',
         f'自{"拓跋思恭起兵讨黄巢" if DS == 881 else "拓跋思恭封夏国公"}（{DS}年）起：拓跋（李）氏据鄂尔多斯五州，先后受唐、后梁官爵，910年固守夏州拒晋、岐，924年受后唐之封。'),
       P(933, 982, 'From the siege of Xiazhou to the surrender to Song', '自夏州之围至归宋',
         'From the siege of Xiazhou (933), when Li Yichao refused to be moved and Later Tang withdrew: Li Yixing and his heirs under the later Five '
         'Dynasties and Song, until Li Jipeng handed the five prefectures to Song (982).',
         '自夏州之围（933年）起：李彝超拒不受代，后唐班师；李彝兴及其子孙历后晋、后汉、后周及宋，至982年李继捧献五州归宋。')]
if ONE:
    DX = WXIA
    d.set_polity(WXIA, source=SRC_D, founder_en='Tuoba Sigong', founder_zh='拓跋思恭')
    old = d.spans(WXIA)[0]
    tail_en = old['note_en'].split('The Cambridge History of China dates')[1]
    tail_en = 'The Cambridge History of China dates' + tail_en.split(' Nominal start 881:')[0] + ' A vassal of the Jin' + tail_en.split(' A vassal of the Jin')[1]
    tail_zh = old['note_zh'].split('《剑桥中国史》')[1]
    tail_zh = '《剑桥中国史》' + tail_zh.split('名义起始881年')[0] + '1124年起' + tail_zh.split('1124年起')[1]
    NOTE_X_EN = (START_D_EN + I1_D_EN + END_D_EN + 'His kinsman Li Jiqian, who had stayed at Yinzhou, fled to the Dijin marsh with a few dozen men and called on the '
                 'chiefs: "the Li have held the western land for generations … will you follow me to restore it?" (Song shi ch. 485). Under §3.3 his rising is the '
                 'same polity: the same house by established descent (great-great-grandson of Sigong\'s brother Sizhong), the same circuit title regained from Song '
                 '(998) and the same order, with no interval, so the polity runs on (S111 D1 a; the Chengde, Lulong, Later Tang and Qi precedents). From 982 '
                 'Li Jiqian led the Tangut tribes against Song from the Ordos. With Liao support (vassal 986, King of Xia 990) he forced Song to recognise him as '
                 'governor of Dingnan (998) and took Lingzhou (1002); his grandson Li Yuanhao proclaimed the empire of Great Xia (1038), an elevation of title '
                 'without a new state form (R1 v1.19), so a phase boundary (S98 D2 a). ' + tail_en.replace(' Evidence tier A (I4 v1.24): contemporary records throughout.', '')
                 + ' ' + TIER_D[0])
    NOTE_X_ZH = (START_D_ZH + I1_D_ZH + END_D_ZH + '族弟李继迁留居银州，率数十人奔地斤泽，谓豪右曰：“李氏世有西土，今一旦绝之，尔等不忘李氏，能从我兴复乎？”（《宋史》'
                 '卷四百八十五）。依§3.3，其起兵仍为同一政权：同一家族且世系明确（思恭弟思忠之玄孙），复得宋授定难军节度（998年），旧制如故，其间并无间断，故政权延续'
                 '（S111 D1 a；成德、卢龙、后唐、岐之先例）。982年起李继迁率党项诸部据鄂尔多斯抗宋。得辽支持（986年称臣，990年封夏国王），迫宋授以定难军节度使（998年），'
                 '取灵州（1002年）；其孙李元昊称帝建大夏（1038年），属封号升格而无新国家形式（R1 v1.19），为阶段分界（S98 D2 a）。'
                 + tail_zh.replace('证据等级A（I4 v1.24）：全期有同时代记载。', '') + TIER_D[1])
    PHA = {'name_en': P_D[0]['name_en'], 'name_zh': P_D[0]['name_zh'], 'start': str(DS), 'end': '933'}
    d.add_span(WXIA, start=DS, end=982, certainty='certain', source=SRC_D, phase=PHA)
    d.join_spans(WXIA, source=SRC_D, reason='Dingnan before 982 is the same polity as Western Xia (S111 D1 a)')
    d.set_span(WXIA, 1, certainty='probable', source=SRC_D + ';chc6;britannica', note_en=NOTE_X_EN, note_zh=NOTE_X_ZH)
    old_ph = sorted(d.phases(WXIA), key=lambda p: int(p['start']))
    keepers = [p for p in old_ph if int(p['start']) >= 982]
    newlist = P_D + [P(p['start'], p['end'], p['name_en'], p['name_zh'], p['note_en'], p['note_zh']) for p in keepers]
    newlist[2]['start'] = '982'
    PH_X = d.rephase(WXIA, newlist, source=SRC_D, reason='Western Xia extended back to the Dingnan Circuit (S111 D1 a)')
    assert PH_X[2:] == ['P00472-04', 'P00472-05', 'P00472-06', 'P00472-02', 'P00472-03'], PH_X
    d.add_name(WXIA, 'historiographic', 'Dingnan Circuit', '定难军', start=DS, end=982, source=JW132,
               note_en='The Tang circuit held by the Tuoba-Li house; also called the Xiazhou regime (夏州政权) in modern writing', note_zh='拓跋（李）氏所据之唐藩镇；今人或称“夏州政权”')
    # attributes: rows that hold from DS move their start; the rest get rows for DS–982
    gov_en = ('A Tang circuit ruled by a governor whom its own army chose or whose heir it accepted (S108 D5), then the Xia state under kings and emperors; '
              'one government type throughout (Appendix B)')
    gov_zh = '先为节帅由本镇军队拥立或世袭之唐藩镇（S108 D5），后为夏国王、皇帝之国；政体前后一致（附录B）'
    restart_attr(WXIA, 'ethnic_group', 'eth.tangut', 'ruling', 982, DS, SRC_D)
    restart_attr(WXIA, 'government_type', 'gov.mon.absolute', '', 982, DS, SRC_D, nen=gov_en, nzh=gov_zh)
    restart_attr(WXIA, 'language', 'lang.literary_chinese', 'official', 982, DS, SRC_D)
    attr(WXIA, 'religion', 'rel.mahayana_buddhism', 'official', DS, 982, primary='false', cert='probable', src='enwiki')
    attr(WXIA, 'capital', 'place.tongwan', 'seat', DS, 982, primary='false', src=SRC_D, nen='Xiazhou, the old Tongwan city of the Xia of Helian Bobo', nzh='夏州，即赫连勃勃之统万城')
    rel_from = WXIA
else:
    DX = d.add_polity(fields={'region_id': EA, 'evidence_tier': 'A', 'present_day_codes': 'CHN', 'name_en': 'Dingnan', 'name_zh': '定难',
                              'qualifier_en': 'Tuoba-Li house', 'qualifier_zh': '拓跋李氏', 'founder_en': 'Tuoba Sigong', 'founder_zh': '拓跋思恭'},
                      spans=[{'start': str(DS), 'end': '982', 'certainty': 'certain', 'source': SRC_D,
                              'note_en': START_D_EN + I1_D_EN + 'Ends 982: ' + END_D_EN + 'Li Jiqian\'s rising from the Dijin marsh, which the Cambridge History of '
                                         'China takes as the start of the Xia state (ca. 982), is counted as Western Xia (S98 D2 a; S111 D1 b). ' + TIER_D[0],
                              'note_zh': START_D_ZH + I1_D_ZH + '982年而止：' + END_D_ZH + '李继迁自地斤泽起兵，《剑桥中国史》以为夏国之始（约982年），计入西夏（S98 D2 a；S111 D1 b）。' + TIER_D[1]}],
                      phases=P_D, ratings={}, source=SRC_D, reason_en='Dingnan before 982 under the Tang circuits filter (S111 D1 b)')
    NEW['dingnan'] = DX
    attr(DX, 'ethnic_group', 'eth.tangut', 'ruling', DS, 982, src=SRC_D)
    attr(DX, 'language', 'lang.literary_chinese', 'official', DS, 982, src='enwiki')
    attr(DX, 'language', 'lang.middle_chinese', 'official', DS, 982, primary='false', src='enwiki')
    attr(DX, 'religion', 'rel.mahayana_buddhism', 'official', DS, 982, cert='probable', src='enwiki')
    attr(DX, 'government_type', 'gov.mon.absolute', '', DS, 982, src=SRC_D,
         nen='A Tang circuit ruled by a governor whom its own army chose or whose heir it accepted (S108 D5); the court confirmed him',
         nzh='唐之藩镇，节帅由本镇军队拥立或世袭，朝廷但授旌节（S108 D5）')
    attr(DX, 'capital', 'place.tongwan', 'seat', DS, 982, src=SRC_D, nen='Xiazhou, the old Tongwan city of the Xia of Helian Bobo', nzh='夏州，即赫连勃勃之统万城')
    d.add_name(DX, 'alternative', 'Xiazhou regime', '夏州政权', source='zhwiki', note_en='Modern historians\' name for the Tuoba-Li house before Western Xia', note_zh='今人对西夏以前拓跋李氏之称')
    d.add_relation(DX, WXIA, 'succeeded_by', start=982, certainty='certain', source=SS485, note_en='Li Jiqian, Li Jipeng\'s kinsman, rose to restore the Li house (982)', note_zh='李继迁起兵“兴复”李氏（982年）')
    d.add_relation(DX, NSONG, 'merged_into', start=982, certainty='certain', source=SS485, note_en='Li Jipeng handed the five prefectures to Song (982)', note_zh='李继捧献五州归宋（982年）')
    d.set_span(WXIA, 1, source='enwiki;britannica;chc6', note_en=d.spans(WXIA)[0]['note_en'].replace(
        'Nominal start 881: the Tuoba-Li house held the Dingnan Circuit from Tuoba Sigong; whether the late-Tang circuits count before their kingdoms is tested in G3 (with Zhao (Chengde) before 910, S97 Q2).',
        'The Tuoba-Li house\'s circuit before 982 is the polity Dingnan (S111 D1 b).'),
        note_zh=d.spans(WXIA)[0]['note_zh'].replace('名义起始881年：拓跋（李）氏自拓跋思恭据定难军；唐末藩镇于称王之前是否计入，于G3检验（与成德赵国910年以前同，S97 Q2）。',
                                                    '982年以前拓跋李氏之藩镇另为政权“定难”（S111 D1 b）。'))
    rel_from = DX
PH_D = [p for p in ids(DX) if int(next(x for x in d.t['phases'] if x['phase_id'] == p)['start']) < 982]
assert len(PH_D) == 2, PH_D

# nominal ties of the circuit years
for to, s, e, en, zh in [(TANG, DS, 907, 'Nominal: Tang appointment, titles and the imperial surname', '名义上：唐授节度、官爵并赐姓'),
                         (LLIANG, 907, 923, 'Nominal: Later Liang appointments (Li Renfu, 909)', '名义上：后梁授节（909年授李仁福）'),
                         (LTANG, 923, 936, 'Nominal: Later Tang titles (Prince of Shuofang, 924); the court\'s attempt to move Li Yichao failed (933)', '名义上：后唐之封（924年朔方王）；933年移镇未果'),
                         (LJIN, 936, 947, 'Nominal: Later Jin titles', '名义上：后晋官爵'),
                         (LHAN, 947, 951, 'Nominal: Later Han titles', '名义上：后汉官爵'),
                         (LZHOU, 951, 960, 'Nominal: Later Zhou titles (Prince of Xiping)', '名义上：后周官爵（西平王）'),
                         (NSONG, 960, 982, 'Nominal: Song titles and tribute of horses', '名义上：宋之官爵，贡马')]:
    d.add_relation(rel_from, to, 'vassal_of', start=max(s, DS), end=e, certainty='certain', source=JW132 if to != NSONG else SS485, note_en=en, note_zh=zh)

# rulers (Jiu Wudai shi ch. 132; Song shi ch. 485; zhwiki list of Dingnan governors)
RD = [('Tuoba Sigong', '拓跋思恭', DS, 886, 'Li Sigong', '李思恭',
       'Tangut chief; acting governor of Xia, Sui and Yin (881), Duke of Xia with the surname Li (883); took Fu and Yan for his brother Sixiao (886)' if DS == 881 else
       'Tangut chief; acting governor from 881 (nominal start), Duke of Xia with the surname Li (883); took Fu and Yan for his brother Sixiao (886)',
       '党项酋长；881年权知夏绥银节度留后，883年封夏国公、赐姓李；886年取鄜延，以弟思孝知留后'),
      ('Li Sijian', '李思谏', 886, 908, '', '',
       'Brother of Sigong (Jiu Wudai shi ch. 132; Song shi ch. 485); the Xin Tangshu table, as listed in zhwiki, puts Sigong\'s son Li Chengqing in the post 896–900',
       '思恭弟（《旧五代史》卷一百三十二；《宋史》卷四百八十五）；中文维基据《新唐书·方镇表》列思恭子李成庆于896—900年'),
      ('Li Yichang', '李彝昌', 908, 909, '', '', 'Son of Sijian (Jiu Wudai shi ch. 132) or grandson of Sigong (Song shi ch. 485), chosen by the army (908); killed in the officer Gao Zongyi\'s mutiny (spring 909)', '《旧五代史》作思谏子，《宋史》作思恭孙；908年三军立为留后；909年春牙将高宗益作乱遇害'),
      ('Li Renfu', '李仁福', 909, 933, 'Prince of Shuofang', '朔方王', 'A clansman, commander of the tribal troops, chosen by the officers (909); held Xiazhou against Jin and Qi (910); Prince of Shuofang (924)',
       '族子，蕃部指挥使，909年军吏迎立；910年拒晋、岐之围；924年封朔方王'),
      ('Li Yichao', '李彝超', 933, 935, '', '', 'Son of Renfu; refused to move to Yanzhou and held Xiazhou against An Congjin\'s army for a hundred days (933)', '仁福子；933年拒受延州之命，闭城拒安从进百日'),
      ('Li Yixing', '李彝兴', 935, 967, 'Li Yiyin', '李彝殷', 'Brother of Yichao, chosen by the army (935); renamed under Song to avoid a taboo name; Prince of Xiping (954)', '彝超弟，935年三军推为留后；入宋避讳改名；954年封西平王'),
      ('Li Kerui', '李克睿', 967, 978, 'Li Guangrui', '李光睿', 'Son of Yixing; took Wubao fort from Northern Han (976)', '彝兴子；976年破北汉吴堡砦'),
      ('Li Jiyun', '李继筠', 978, 980, '', '', 'Son of Kerui; sent troops across the Yellow River in Song\'s Northern Han campaign (979)', '克睿子；979年宋征北汉，遣兵渡河以张军势'),
      ('Li Jipeng', '李继捧', 980, 982, 'Zhao Baozhong', '赵保忠', 'Brother of Jiyun; went to Kaifeng and handed over the five prefectures (982); later Song\'s governor of Dingnan (988–994), not autonomous',
       '继筠弟；982年入朝献五州；后为宋之定难军节度使（988—994年），非自主')]
for r in RD:
    add(DX, r[0], r[1], r[2], r[3], alt_en=r[4], alt_zh=r[5], nen=r[6], nzh=r[7], src=SRC_D, cert='disputed' if r[0] == 'Li Sijian' else '')

# measures and ratings of the circuit phases
for sid, y in zip(PH_D, (900, 950)):
    M(sid, 70, y, 0.3, y, asrc='enwiki;' + JW132 + ';' + SS485, nen='Area estimate: the five prefectures of Xia, Sui, Yin, You and Jing in the Ordos (no Cliopatria polygon before 990). ' + DENS_N,
      nzh='面积估计：鄂尔多斯之夏、绥、银、宥、静五州（Cliopatria 990年前无多边形）。' + DENS_Z)
rate_ids(PH_D, [
    {'econ': G('D', 'Pastoral frontier of five prefectures; horses and salt traded with the courts', '五州边地，以畜牧为主，以马、盐与中原交易'),
     'mil': G('C', 'Tangut and Han army of tens of thousands; held Xiazhou against Jin and Qi (910)', '党项、汉兵数万；910年固守夏州拒晋、岐'),
     'cult': G('D', 'No literature or monuments of its own recorded', '未见本镇之文献或建筑'),
     'tech': G('C', 'Tang frontier fortress cities and cavalry', '唐边塞城池与骑兵'),
     'gov': G('C', 'Hereditary governorship with Tang-style offices and tribal commanders', '世袭节帅，唐式官署兼蕃部指挥'),
     'soc': G('C', 'Tangut tribes and Han settlers under one house; a mutiny killed Yichang (909)', '党项诸部与汉民同属一家；909年牙将作乱杀彝昌')},
    {'econ': G('D', 'Pastoral economy; horses sent as tribute to the Five Dynasties and Song', '畜牧经济；向五代与宋贡马'),
     'mil': G('C', 'Held Xiazhou for a hundred days against fifty thousand Later Tang troops (933)', '933年以孤城拒后唐五万之师百日'),
     'cult': G('D', 'No literature or monuments of its own recorded', '未见本镇之文献或建筑'),
     'tech': G('C', 'Tang frontier fortress cities and cavalry', '唐边塞城池与骑兵'),
     'gov': G('C', 'Hereditary governorship; the court\'s attempt to move it failed (933)', '世袭节帅；933年朝廷移镇未果'),
     'soc': G('C', 'Clan feuds: Yimin\'s revolt (943) and the kinsmen\'s attack on Xiazhou (982)', '宗族相争：943年彝敏作乱，982年族人袭夏州')}], None if ONE else DX)
if ONE:
    for sc in ('P00472-04', 'P00472-05', 'P00472-06', 'P00472-02', 'P00472-03'):
        rerate(sc)

# events
E_SIEGE = ev('Siege of Xiazhou (933)', '夏州之围（933年）', 'evt.siege', 933, 933, [(DX, 'party', 'phase'), (LTANG, 'party')],
             'Later Tang sent Yao Yanchou with fifty thousand men to install An Congjin in place of Li Yichao; after a hundred days, with Tangut horsemen cutting '
             'the supply lines, Emperor Mingzong withdrew and confirmed Yichao (Jiu Wudai shi ch. 132).',
             '后唐遣药彦稠以兵五万送安从进代李彝超；围城百日，党项万余骑钞其粮运，明宗班师，复授彝超定难军节度使（《旧五代史》卷一百三十二）。', src=W + ';' + JW132)
E_910 = ev('Jin–Qi attack on Xiazhou', '晋岐攻夏州', 'evt.siege', 910, 910, [(DX, 'affected'), (LTANG, 'party'), (QI_LMZ, 'party'), (LLIANG, 'party')],
           'Zhou Dewei of Jin with the troops of Bin and Feng, fifty thousand in all, besieged Xiazhou; Li Renfu held out for over a month until a Later Liang '
           'relief army arrived (Jiu Wudai shi ch. 132).',
           '晋将周德威会邠、凤之师五万同攻夏州，李仁福固守月余，后梁援军至，德威遁去（《旧五代史》卷一百三十二）。', src=W + ';' + JW132)
E_982 = ev('Li Jipeng\'s surrender to Song', '李继捧献地归宋', 'evt.annexation', 982, 982, [(DX, 'affected', '' if ONE else 'end'), (NSONG, 'party')],
           'Li Jipeng went to Kaifeng with his clan and handed over the five prefectures of Xia, Sui, Yin, You and Jing; the Song kept him at the capital '
           '(Song shi ch. 485).', '李继捧率族人入朝，献夏、绥、银、宥、静五州，宋留之京师（《宋史》卷四百八十五）。', src=W + ';' + SS485)
d.link_event('E00379', DX, 'party', 'start' if DS == 881 else '', source='enwiki;' + SS485,
             note_en='Tuoba Sigong rose against Huang Chao (881)', note_zh='拓跋思恭起兵讨黄巢（881年）')
if DS == 883:
    d.link_event('E00379', DX, 'party', 'start', source='enwiki;' + SS485, note_en='Tuoba Sigong helped retake Chang\'an and was made Duke of Xia (883)', note_zh='拓跋思恭从收长安，封夏国公（883年）')
if ONE:
    d.link_event('E00526', WXIA, 'party', 'phase', source='enwiki;' + SS485)

# ================================================================== 2. Xuanwu under Zhu Quanzhong (D3)
if SW['D3'] in 'ab':
    LS = 883 if SW['D3'] == 'a' else 887
    SRC_L = W + ';' + JW1 + ';' + JW2 + ';' + ZZ266
    old = d.spans(LLIANG)[0]
    START_L_EN = {883: ('From Zhu Quanzhong\'s appointment as governor of Xuanwu (third month of Zhonghe 3, 883) and his entry into Bianzhou "with a single '
                        'brigade" (seventh month): the Huang Chao general who had gone over to the Tang (882) held the circuit with his own army against Huang '
                        'Chao\'s remnants and Qin Zongquan. The start follows I1, as for Later Tang (Li Keyong, 883) and Qi (Li Maozhen, 887) (S97 D1 a; S111 D3 a). '),
                  887: ('From Zhu Quanzhong\'s victory over Qin Zongquan before Bianzhou (fourth and fifth months of Guangqi 3, 887), from which he held other circuits as '
                        'dependants (F3; S111 D3 b). Nominal start 883 (governor of Xuanwu, entered Bianzhou in the seventh month). ')}[LS]
    START_L_ZH = {883: ('自朱全忠授宣武军节度使（中和三年三月，883年）、七月“率部下一旅之众”入汴起：降唐之黄巢旧将以本部兵据镇，抗黄巢余众与秦宗权。依I1起算，与后唐'
                        '（李克用，883年）、岐（李茂贞，887年）同（S97 D1 a；S111 D3 a）。'),
                  887: ('自朱全忠破秦宗权于汴州城下起（光启三年四、五月，887年），自此兼制他镇（F3；S111 D3 b）。名义起始：883年（授宣武军节度使，七月入汴）。')}[LS]
    MID_L_EN = (FILTER_EN + 'his career as governor opens the Liang annals of the Jiu Wudai shi (ch. 1–2), one of the Five Dynasties annals of the canonical list, '
                'and from 887 he held other circuits as dependants for twenty years (F3). He took Huaixi (889; Prince of Dongping), Tianping and Taining (897), '
                'Hezhong (901; Prince of Liang the same year) and Pinglu (903), moved the court to Luoyang (904) and ruled through Emperor Ai (dual rule; the Tang '
                'continues until the title passed, R2 v1.10). At the end of 907 only Hedong, Fengxiang and Huainan kept the Tang era Tianyou and Xichuan the era '
                'Tianfu; "the rest all accepted the Liang calendar" (Zizhi tongjian ch. 266). ')
    MID_L_ZH = (FILTER_ZH + '其为节帅之事见《旧五代史·梁太祖纪》（卷一至二），属名单所列五代本纪；887年起兼制他镇二十年（F3）。889年平淮西，封东平王；897年取天平、泰宁；901年取河中，'
                '同年封梁王；903年取平卢；904年迁唐室于洛阳，挟哀帝以令（二元统治；唐至禅代方止，R2 v1.10）。907年“惟河东、凤翔、淮南称‘天祐’，西川称‘天复’年号，'
                '余皆禀梁正朔”（《资治通鉴》卷二百六十六）。')
    NOTE_L_EN = START_L_EN + MID_L_EN + old['note_en'].replace('From Emperor Ai\'s abdication', 'Emperor Ai abdicated').replace(' to the Later Tang capture of Kaifeng (923)', ' (a phase boundary); the polity ends with the Later Tang capture of Kaifeng (923)')
    NOTE_L_ZH = START_L_ZH + MID_L_ZH + old['note_zh'].replace('自哀帝禅位于朱温（907年5月12日）起，至', '哀帝禅位于朱温（907年5月12日，为阶段分界）；以').replace('朱友贞自杀（923年）止。', '朱友贞自杀（923年）为终。')
    PHL = {'name_en': 'Governor of Xuanwu', 'name_zh': '宣武节度使时期', 'start': str(LS), 'end': '897'}
    d.add_span(LLIANG, start=LS, end=907, certainty='probable', source=SRC_L, phase=PHL)
    d.join_spans(LLIANG, source=SRC_L, reason='Xuanwu under Zhu Quanzhong is the same polity as Later Liang (S111 D3)')
    d.set_span(LLIANG, 1, certainty='probable', source=SRC_L + ';britannica', note_en=NOTE_L_EN, note_zh=NOTE_L_ZH)
    p3 = next(p for p in d.phases(LLIANG) if p['phase_id'] == 'P00379-03')
    P_L = [P(LS, 897, 'Governor of Xuanwu', '宣武节度使时期',
             ('From Zhu Quanzhong\'s entry into Bianzhou (883): the wars with Huang Chao\'s remnants and Qin Zongquan (Bianzhou 887), Huaixi (889), Shi Pu\'s '
              'Xuzhou (893), until the conquest of Yun and Yan (897).') if LS == 883 else
             ('From the victory over Qin Zongquan before Bianzhou (887): Huaixi (889), Shi Pu\'s Xuzhou (893), until the conquest of Yun and Yan (897).'),
             ('自朱全忠入汴（883年）起：与黄巢余众、秦宗权交战（887年汴州之战），平淮西（889年），取时溥之徐州（893年），至897年取郓、兖。') if LS == 883 else
             '自破秦宗权于汴州城下（887年）起：平淮西（889年），取时溥之徐州（893年），至897年取郓、兖。'),
           P(897, 907, 'Master of Henan and the Tang court', '据河南挟唐室时期',
             'From the conquest of Yun and Yan (897): Zhu Quanzhong master of Henan, Prince of Liang (901), Pinglu (903), the court moved to Luoyang (904), until the abdication of Emperor Ai (907).',
             '自取郓、兖（897年）起：朱全忠据有河南，封梁王（901年），取平卢（903年），迁唐室于洛阳（904年），至哀帝禅位（907年）。'),
           P(907, 923, p3['name_en'], p3['name_zh'], p3['note_en'], p3['note_zh'])]
    PH_L = d.rephase(LLIANG, P_L, source=SRC_L, reason='Later Liang extended back to Xuanwu under Zhu Quanzhong (S111 D3)')
    assert PH_L[2] == 'P00379-03', PH_L
    d.add_name(LLIANG, 'historiographic', 'Xuanwu Circuit', '宣武军', start=LS, end=907, source=JW1,
               note_en='Zhu Quanzhong\'s circuit at Bianzhou; he later held four circuits (四镇)', note_zh='朱全忠所领汴州之镇；后兼四镇')
    for att, val, role in [('ethnic_group', 'eth.han', 'ruling'), ('language', 'lang.literary_chinese', 'official'), ('language', 'lang.middle_chinese', 'official'),
                           ('religion', 'rel.chinese_folk_religion', 'official'), ('ideology', 'ideo.confucianism', 'official'), ('capital', 'place.kaifeng', 'seat')]:
        restart_attr(LLIANG, att, val, role, 907, LS, SRC_L, **({'nen': 'Bianzhou (Daliang), the seat of Xuanwu, then the Eastern Capital Kaifeng (907)', 'nzh': '汴州（大梁），宣武军治所，907年为东京开封府'} if att == 'capital' else {}))
    restart_attr(LLIANG, 'government_type', 'gov.mon.absolute', '', 907, LS, SRC_L,
                 nen='A circuit whose governor held it with his own army and appointed its officers (S108 D5), then the Liang empire; one government type (Appendix B)',
                 nzh='先为节帅以本部兵据镇、自署将吏之藩镇（S108 D5），后为梁朝；政体前后一致（附录B）')
    add(LLIANG, 'Zhu Wen', '朱温', LS, 901, alt_en='Zhu Quanzhong', alt_zh='朱全忠', src=SRC_L,
        nen='Governor of Xuanwu (883), Prince of Wuxing (886), Prince of Dongping (889); also held Xuanyi, Tianping and Ganhua (the "four circuits")',
        nzh='883年授宣武军节度使，886年封吴兴郡王，889年进封东平王；兼领宣义、天平、感化（“四镇”）')
    add(LLIANG, 'Zhu Wen', '朱温', 901, 907, title='title.king_wang', alt_en='Prince of Liang', alt_zh='梁王', src=SRC_L,
        nen='Created Prince of Liang (first month of Tianfu 1, 901); effective ruler of the Tang court from 904 (separate row under Tang)',
        nzh='天复元年正月封梁王；904年起实际控制唐廷（唐下另有一行）')
    d.add_relation(LLIANG, TANG, 'vassal_of', start=LS, end=907, certainty='certain', source=JW1, note_en='Nominal: Tang appointments and titles; from 904 Zhu Quanzhong ruled the Tang court itself',
                   note_zh='名义上：唐授节度、官爵；904年起朱全忠实控唐廷')
    # measures and ratings
    M(PH_L[0], 120, 890, 2.5, 890, asrc='enwiki;' + JW1, nen='Area estimate: Xuanwu, Xuanyi (Hua) and the Henan prefectures he held around 890 (Bian, Song, Bo, Ying, Hua, Zheng, Cai); no '
      'Cliopatria polygon before 911. ' + DENS_N, nzh='面积估计：约890年所据宣武、宣义（滑）及河南诸州（汴、宋、亳、颍、滑、郑、蔡）；Cliopatria 911年前无多边形。' + DENS_Z)
    M(PH_L[1], 860, 905, 11, 905, 'Derived from the S97 estimate of the lands under Zhu Quanzhong at 905 (900; close to Later Liang\'s 793.6 in Cliopatria 911–921, '
      'with Guanzhong), less the Tang court\'s capital districts (about 40; S111). Population: the S97 estimate (12 M) less the capital districts (1 M).',
      '据S97所估905年朱全忠所据之地（90万；与Cliopatria 911—921年后梁79.36万相近，另加关中）减去唐廷京畿（约4万；S111）。人口：S97所估（1200万）减京畿（100万）。', am='derived')
    rate_ids(PH_L[:2], [
        {'econ': G('C', 'Bian and Song famished and treasuries empty at first; restored through the Grand Canal hub', '初汴宋连年饥馑，帑廪皆虚；据运河枢纽渐复'),
         'mil': G('B', 'Broke Qin Zongquan (887), took Huaixi and Xuzhou against larger armies', '887年破秦宗权，以少击众，取淮西、徐州'),
         'cult': G('C', 'Ordinary Tang provincial culture under a soldier governor', '武人节镇，唐地方文化如常'),
         'tech': G('C', 'Tang military and canal technology', '唐之军事与漕运技术'),
         'gov': G('C', 'Governor\'s staff (Jing Xiang) and appointed prefects; mutinous troops curbed', '幕府（敬翔）与所署刺史；骄兵渐制'),
         'soc': G('D', 'Constant war, tattooed conscripts and executions of defeated garrisons', '连年战争，黥面士卒，屠戮降卒')},
        {'econ': G('C', 'Henan and the canal under one rule; agriculture restored by Zhang Quanyi at Luoyang', '河南与运河统于一手；张全义复洛阳农桑'),
         'mil': G('B', 'Took Yun, Yan, Hezhong and Pinglu; besieged Fengxiang (902–903)', '取郓、兖、河中、平卢；902—903年围凤翔'),
         'cult': G('C', 'Tang court culture at Luoyang under his control', '其所控之洛阳唐廷文化'),
         'tech': G('C', 'Tang military and canal technology', '唐之军事与漕运技术'),
         'gov': G('C', 'Four-circuit administration under Jing Xiang; the court\'s offices in his hands', '敬翔主四镇政务；朝廷官职尽出其手'),
         'soc': G('D', 'Murder of Zhaozong (904) and of the court officials at Baimayi (905)', '904年弑昭宗，905年白马驿之祸')}])
    rerate('P00379-03')
    # Tang 904–907: the court's own lands only (§7b; the lands under Zhu Quanzhong are his polity's from LS)
    M('P00266-10', 40, 905, 1, 905, 'Area estimate (S111): the capital districts left to the court at Luoyang (Henan and Jingzhao prefectures); the lands under Zhu '
      'Quanzhong, which S97 counted here, belong to Later Liang from ' + str(LS) + ' (§7b, no double counting). ' + 'Population estimate: an order of magnitude '
      'for the two prefectures after the wars (D11); no count survives.',
      '面积估计（S111）：唐廷在洛阳所余之京畿（河南府、京兆府）；S97计入之朱全忠所据之地自' + str(LS) + '年起属后梁（§7b，不重复计算）。人口估计：两府战后之数量级（D11），无户口可考。')
    rerate('P00266-10')
    # events
    E_897 = ev('Zhu Quanzhong\'s conquest of Yun and Yan', '朱全忠取郓兖', 'evt.war', 897, 897, [(LLIANG, 'party', 'phase')],
               'Zhu Quanzhong took Yunzhou from Zhu Xuan and Yanzhou from Zhu Jin, ending the Tianping and Taining circuits and making him master of Henan.',
               '朱全忠取朱瑄之郓州、朱瑾之兖州，天平、泰宁二镇亡，河南尽归之。', src=W)
    d.link_event('E00916', LLIANG, 'party', 'start' if LS == 887 else '', source='enwiki;' + JW1)
    if LS == 883:
        d.link_event('E00379', LLIANG, 'party', 'start', source='enwiki;' + JW1, note_en='Zhu Wen went over to the Tang (882) and was made governor of Xuanwu (883)', note_zh='朱温降唐（882年），883年授宣武军节度使')
    d.link_event('E00381', LLIANG, 'party', 'phase', source='enwiki')
else:
    old = d.spans(LLIANG)[0]
    d.set_span(LLIANG, 1, source='enwiki;britannica;' + JW1, note_en=old['note_en'].replace(' Evidence tier A', ' Nominal start 883 (governor of Xuanwu; '
               'his circuit passes the Tang circuits filter but its years are recorded only here, S111 D3 c). Evidence tier A'),
               note_zh=old['note_zh'].replace('证据等级A', '名义起始：883年（宣武军节度使；其镇通过唐末藩镇筛选，但年份仅记于此，S111 D3 c）。证据等级A'))

# ================================================================== 3. Guiyi passes by F3
g = d.spans(GUIYI)[0]
d.set_span(GUIYI, 1, source='enwiki;' + ZZ256, note_en=g['note_en'].replace(' Evidence tier A', ' ' + FILTER_EN + 'not in the canonical list, it passes by F3, '
           'ruling for far more than twenty-five years territory well beyond Shazhou (the eleven prefectures Zhang Yichao recovered from Tibet, 848–866). Evidence tier A'),
           note_zh=g['note_zh'].replace('证据等级A', FILTER_ZH + '不在名单之内，依F3通过：所据远超沙州（张议潮848—866年自吐蕃收复十一州）逾二十五年。证据等级A'))

# ================================================================== 4. Circuits cut by the filter (S110 report §2)
CUT_EN = ('Cut by the I6 filter of the Tang circuits 875–907 (standards v1.39, S110 D1 a): not in the Xin Tangshu Fanzhen monographs (ch. 210–214), the Five '
          'Dynasties annals, the Ten Kingdoms or the Jiu Wudai shi hereditary houses (ch. 132–133), and it held no other circuit as a dependant for about 25 '
          'years (F3). ')
CUT_ZH = ('为唐末藩镇（875—907年）之I6筛选所截（标准v1.39，S110 D1 a）：不见于《新唐书·藩镇传》（卷二百一十至二百一十四）、五代本纪、十国及《旧五代史》'
          '世袭列传（卷一百三十二至一百三十三），亦无兼制他镇约二十五年之事（F3）。')
CUTS = [
    ('Binning under Wang Xingyu', '王行瑜之邠宁（静难军）', 887, 895, 'Held Bin and Ning; joined Li Maozhen and Han Jian in threatening the court (895); killed after Li Keyong\'s campaign',
     '据邠、宁；895年与李茂贞、韩建犯阙；李克用讨之，败死'),
    ('Zhenguo under Han Jian', '韩建之镇国军（华州）', 887, 901, 'Held Huazhou; kept Emperor Zhaozong at Huazhou (896–898); submitted to Zhu Quanzhong (901)', '据华州；896—898年留昭宗于华州；901年降朱全忠'),
    ('Hezhong under the Wang', '王氏之河中（护国军）', 880, 901, 'Wang Chongrong, Wang Chongying and Wang Ke; taken by Zhu Quanzhong (901)', '王重荣、王重盈、王珂；901年为朱全忠所取'),
    ('Tianping under Zhu Xuan', '朱瑄之天平军（郓州）', 882, 897, 'Held Yunzhou; taken by Zhu Quanzhong (897)', '据郓州；897年为朱全忠所取'),
    ('Taining under Zhu Jin', '朱瑾之泰宁军（兖州）', 886, 897, 'Held Yanzhou; fled to Yang Xingmi when Zhu Quanzhong took it (897)', '据兖州；897年朱全忠取之，奔杨行密'),
    ('Ganhua under Shi Pu', '时溥之感化军（徐州）', 881, 893, 'Held Xuzhou; killed when Zhu Quanzhong took it (893)', '据徐州；893年朱全忠破之，自焚死'),
    ('Pinglu under Wang Jingwu and Wang Shifan', '王敬武、王师范之平卢军（青州）', 882, 903, 'Held Qingzhou; Wang Shifan surrendered to Zhu Quanzhong (903). Not the Pinglu of Li Zhengji\'s house (P01502)',
     '据青州；903年王师范降朱全忠。非李正己家族之平卢（P01502）'),
    ('Yichang under Lu Yanwei', '卢彦威之义昌军（沧州）', 885, 898, 'Held Cangzhou; driven out by Liu Rengong (898)', '据沧州；898年为刘仁恭所逐'),
    ('Zhaoyi under Meng Fangli', '孟方立之昭义（邢州）', 881, 890, 'Meng Fangli and his cousin Meng Qian at Xingzhou; Meng Qian surrendered to Li Keyong (890)', '孟方立、孟迁据邢州；890年孟迁降李克用'),
    ('Zhongyi under Zhao Deyin and Zhao Kuangning', '赵德諲、赵匡凝之忠义军（襄州）', 888, 905, 'Held Xiangzhou; Zhao Kuangning was driven out by Zhu Quanzhong (905)', '据襄州；905年赵匡凝为朱全忠所逐'),
    ('Jingnan under Cheng Rui', '成汭之荆南（江陵）', 888, 903, 'Held Jiangling; drowned after his defeat by Yang Xingmi\'s generals (903). Not the later Jingnan of Gao Jixing (P00396)',
     '据江陵；903年为杨行密将所败，投水死。非后来高季兴之荆南（P00396）'),
    ('Xichuan under Chen Jingxuan', '陈敬瑄之西川', 888, 891, 'Defied the court from Chengdu until Wang Jian took the city (891; Former Shu from 891)', '据成都抗命，891年王建取之（前蜀自891年起）'),
    ('Dongchuan under Gu Yanlang', '顾彦朗之东川', 887, 891, 'Held Zizhou; his brother Gu Yanhui succeeded him (891) and lost it to Wang Jian', '据梓州；891年弟顾彦晖继之，后为王建所并'),
    ('Shannan West under Yang Shouliang', '杨守亮之山南西道', 887, 892, 'Adopted son of the eunuch Yang Fugong; driven out by Li Maozhen (892)', '宦官杨复恭养子；892年为李茂贞所逐'),
    ('Wuchang under Du Hong', '杜洪之武昌军（鄂州）', 886, 905, 'Held Ezhou; taken by Yang Xingmi\'s generals (905)', '据鄂州；905年为杨行密将所取'),
    ('Zhennan under Zhong Chuan', '钟传之镇南军（洪州）', 882, 906, 'Held Hongzhou; his son Zhong Kuangshi lost it to Wu (906)', '据洪州；906年其子钟匡时为吴所并'),
    ('Qianzhou under Lu Guangchou', '卢光稠之虔州', 885, 907, 'Held Qian and Shao; continued under Lu and Tan Quanbo to 918, a G4 test after 907', '据虔、韶；其后卢氏及谭全播据至918年，907年后之部分为G4候选'),
    ('Huainan under Sun Ru', '孙儒之淮南', 888, 892, 'Qin Zongquan\'s former general; held Yangzhou and fought Yang Xingmi until killed (892)', '秦宗权旧将；据扬州，与杨行密相争，892年败死'),
    ('Wu\'an under Zhou Yue', '周岳之武安军（潭州）', 886, 893, 'Held Tanzhou; killed by Deng Chuna (893)', '据潭州；893年为邓处讷所杀'),
    ('Yiwu under the Wang', '王氏之义武军（定州）', 879, 907, 'Wang Chucun, Wang Gao and Wang Chuzhi at Dingzhou; the only Hebei circuit still the court\'s in 885 (Zizhi tongjian ch. 256); '
     'hereditary to 929, but the Jiu Wudai shi puts Wang Chuzhi among the ordinary biographies. Its years after 907 are a G4 test (nominal start, v1.18)',
     '王处存、王郜、王处直据定州；885年“河北诸镇惟义武尚属朝廷”（《资治通鉴》卷二百五十六）；世袭至929年，然《旧五代史》列王处直于寻常列传。907年后之年份为G4候选（名义起始，v1.18）')]
XIDS = []
for en, zh, s, e, ren, rzh in CUTS:
    XIDS.append(X(name_en=en, name_zh=zh, start=s, end=e, outcome='filter', related_polity_id=TANG, source=W + ';' + ZZ256 + ';' + JW132 + ';' + JW133,
                  reason_en=CUT_EN + ren + ' (indicative years from the S110 count)', reason_zh=CUT_ZH + rzh + '（年份据S110之计数，仅供参考）'))

d.save()
print('S111: switches', SW, 'new polities', NEW, 'exclusions', XIDS[0], '…', XIDS[-1])
