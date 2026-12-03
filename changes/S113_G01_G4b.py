"""S113 — S3-G01-G4b: East Asia gap-filling 907–1500, part 2: the proclaimed states of 907–1279 (era-name sweep), Jeongan and the
Korean and Japanese cases. PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S113-G01-G4b.md. Template: changes/S112_G01_G4a.py.

G4b as planned in S112 was split again by size (S88 rule): G4b (this) = the sweep of 907–1279 (the "other powers" groups of the zhwiki
era-name navboxes for the Five Dynasties, Song, Liao and Jin), the S86 screening records, Jeongan, and the Korean (Xingliao, Daewi,
Sambyeolcho) and Japanese (Taira no Masakado) cases; G4c = the Yuan sweep (1280–1368) and the five Red Turban states; G4d = the Tibetan,
steppe and south-western (Ziqi, Luodian) states.

This script (each regime tested singly under I1–I4; S86 D1: a proclaimed state holding defined territory for about a year or more):
  1. Jeongan (Chŏngan) c. 938–c. 991 — add (S86 C121).
  2. Chu (Zhong Xiang and Yang Yao, Dongting) 1130–1135 — add.
  3. D1: Weiwu under Li Renda (Fuzhou) 945–947 — add (a) or exclusion i1 (b).
  4. D2: Xingliao (Da Yanlin, Dongjing) 1029–1030 and Daewi (Myocheong and Jo Gwang, the Western Capital) 1135–1136 — add both (a) or
     exclusion i3 for both (b).
  5. D3: the Sambyeolcho government (Wang On, Jindo and Jeju) 1270–1273 — add (a) or exclusion defer (b).
  6. 23 exclusion records (no switch): the sweep's short regimes (i3), Dongdan and Da Chu (i2_t3), the 1147 Mongol era name (i4).

Switches (recommendation first):
  D1 'a' add Weiwu 945–947 (I1 as for Qianzhou, S112: own army, war with Quanzhou and Southern Tang, nominal ties to three courts; I3: a
     proclaimed emperor and Fuzhou held two years) | 'b' exclusion i1 (he accepted Southern Tang's, Later Jin's and Wuyue's titles).
  D2 'a' add both (I3 as written: each proclaimed a state with its own era and held its capital a full year; Liao shi ch. 17, Goryeosa ch. 16)
     | 'b' exclusion i3 for both (each held little beyond a besieged city).
  D3 'a' add (a rival government with its own king and offices that held islands and coasts for three years against Goryeo and the Yuan)
     | 'b' exclusion defer (to be decided with Goryeo's 1270–1356 gap in the Stage 3 close).

Run from the repo root:  python changes/S113_G01_G4b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S113_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S113')
W = 'enwiki;zhwiki'
Z = 'zhwiki'
EA = 'reg.east_asia'
BALHAE, LIAO, NSONG, SSONG, JIN, GORYEO, YUAN, MONGOL = 'P00298', 'P00390', 'P00426', 'P00519', 'P00507', 'P00392', 'P00603', 'P00561'
MIN, STANG, WUYUE, LJIN, SHAN, DCH, HEIAN, KHAMAG = 'P00384', 'P00410', 'P00382', 'P00408', 'P00391', 'P00377', 'P00303', 'P00522'
SS491, SS365, LS17 = 'songshi491_ws', 'songshi365_ws', 'liaoshi17_ws'
GS16, GS26, GS27 = 'goryeosa16_ws', 'goryeosa26_ws', 'goryeosa27_ws'
XW68, Z285, YS119 = 'xinwudaishi68_ws', 'zztj285_ws', 'yuanshi119_ws'
ERA = 'zhwiki'   # the era-name navboxes (宋朝年号, 辽朝年号, 金朝年号, 五代十国年号) and the articles they link, read 2026-11-10

WS_NOTE = 'Read in the built-in browser on 2026-11-10 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
for sid, cit, url in (
        (SS491, 'Toqto\'a et al., Song shi (宋史), ch. 491, Foreign States 7 (外国七: 流求国, 定安国, 渤海国, 日本国, 党项), read on Chinese Wikisource', '宋史/卷491'),
        (SS365, 'Toqto\'a et al., Song shi (宋史), ch. 365, Biography of Yue Fei (岳飞传), read on Chinese Wikisource', '宋史/卷365'),
        (LS17, 'Toqto\'a et al., Liao shi (辽史), ch. 17, Annals of Shengzong 8 (圣宗纪八, 1027–1031), read on Chinese Wikisource', '遼史/卷17'),
        (GS16, 'Jeong In-ji et al., Goryeosa (高丽史), ch. 16, Hereditary House of Injong 2 (世家 仁宗二, 1129–1136), read on Chinese Wikisource', '高麗史/卷十六'),
        (GS26, 'Jeong In-ji et al., Goryeosa (高丽史), ch. 26, Hereditary House of Wonjong 2 (世家 元宗二, 1266–1270), read on Chinese Wikisource', '高麗史/卷二十六'),
        (GS27, 'Jeong In-ji et al., Goryeosa (高丽史), ch. 27, Hereditary House of Wonjong 3 (世家 元宗三, 1271–1274), read on Chinese Wikisource', '高麗史/卷二十七'),
        (XW68, 'Ouyang Xiu, Xin Wudai shi (新五代史), ch. 68, Hereditary House of Min (闽世家), read on Chinese Wikisource', '新五代史/卷68'),
        (Z285, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 285 (Hou Jin ji 6, 945–946), read on Chinese Wikisource', '資治通鑑/卷285'),
        (YS119, 'Song Lian et al., Yuan shi (元史), ch. 119, Biography of Muqali (木华黎传), read on Chinese Wikisource', '元史/卷119')):
    d.add_source(sid, cit, 'https://zh.wikisource.org/wiki/' + url, '2026-11-10', WS_NOTE)

# ------------------------------------------------------------------ vocabulary
d.add_term('titles', source='enwiki', id='title.leader', en='Leader', zh='领袖', gender='n',
           note_en='Head of a regime that proclaimed a state but no monarch (for example the Western Capital under Myocheong and Jo Gwang)',
           note_zh='称国而未立君主之政权的首领（如妙清、赵匡之西京）')
d.add_term('places', source='enwiki;zhwiki', id='place.amnok', en='Amnok', zh='鸭渌府', modern_en='Linjiang', modern_zh='临江', country='CHN', lat=41.8105, lon=126.9180,
           note_en='The Balhae Western Capital, Amnok prefecture, on the middle Yalu, held by Wada Sei and Hino Kaisaburō to be the base of Jeongan; the point is '
                   'that of Linjiang, Jilin (approximate, and the identification is disputed).',
           note_zh='渤海西京鸭渌府，在鸭绿江中游，和田清、日野开三郎以为定安国之根据地；坐标取吉林临江（近似，比定有争议）。')
d.request_wikidata('places', 'place.amnok', 'Linjiang, Jilin')
d.add_term('places', source='enwiki', id='place.jindo', en='Jindo (Yongjang fortress)', zh='珍岛（龙藏城）', modern_en='Jindo County', modern_zh='珍岛郡', country='KOR',
           lat=34.4867, lon=126.2636, note_en='The Sambyeolcho palace fortress of Yongjang-seong on Jindo Island (1270–1271); the point is that of Jindo County (approximate).',
           note_zh='三别抄之龙藏城宫城，在珍岛（1270—1271年）；坐标取珍岛郡（近似）。')
d.request_wikidata('places', 'place.jindo', 'Jindo County')

# ------------------------------------------------------------------ helpers (as S112)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, asrc, p, py, nen, nzh, acert='disputed', pcert='disputed'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method='estimate', area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method='estimate', population_source='enwiki', population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=asrc)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def G(g, en, zh):
    return (g, en, zh)
C_ = lambda en, zh: G('C', en, zh)
D_ = lambda en, zh: G('D', en, zh)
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
def han(pid, s, e, src, place, pnen, pnzh, gov_en, gov_zh, ideo=True, rel_note=('', '')):
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src='enwiki')
    attr(pid, 'language', 'lang.middle_chinese', 'official', s, e, primary='false', src='enwiki')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, src='enwiki', nen=rel_note[0], nzh=rel_note[1])
    if ideo:
        attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, cert='probable', src='enwiki')
    attr(pid, 'government_type', 'gov.mon.absolute', '', s, e, src=src, nen=gov_en, nzh=gov_zh)
    attr(pid, 'capital', place, 'seat', s, e, src=src, nen=pnen, nzh=pnzh)
def korean(pid, s, e, src, place, pnen, pnzh, gov, gov_en, gov_zh):
    attr(pid, 'ethnic_group', 'eth.korean', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src='enwiki')
    attr(pid, 'language', 'lang.middle_korean', 'official', s, e, primary='false', src='enwiki')
    attr(pid, 'religion', 'rel.mahayana_buddhism', 'official', s, e, src='enwiki')
    attr(pid, 'government_type', gov, '', s, e, src=src, nen=gov_en, nzh=gov_zh)
    if place:
        attr(pid, 'capital', place, 'seat', s, e, src=src, nen=pnen, nzh=pnzh)
def TIER(y, src_en, src_zh, extra_en='', extra_zh=''):
    return (f'Evidence tier A (I4 v1.24): first contemporary record {y} ({src_en}).{extra_en}',
            f'证据等级A（I4 v1.24）：最早同时代记载为{y}年（{src_zh}）。{extra_zh}')
I3_EN = 'I3: it proclaimed a state and held defined territory for about a year or more (S86 D1 a). '
I3_ZH = 'I3：称国并据有确定领土约一年以上（S86 D1 a）。'
DENS_N = 'Population estimate: no count survives for the regime; an order of magnitude from the registers of its prefectures and the numbers in the texts (D11).'
DENS_Z = '人口估计：本政权无户口可考；据其州县户籍及史文所载人数估其数量级（D11）。'
TECH_C = C_('The standard technology of its region and time.', '其时其地通行之技术。')

# ================================================================== 1. Jeongan (Chŏngan), c. 938–c. 991
SRC_J = W + ';' + SS491
TJ = TIER(970, 'Song shi ch. 491: King Lie Wanhua sent tribute with the Jurchen envoys', '《宋史》卷四百九十一：国王烈万华因女真使入贡',
          ' Borderline (within 25 years of the midpoint, 964): the founding years are reconstructed, but the record of 970 names the reigning king and the '
          '981 memorial is dated in the state\'s own era (Wonheung 6), so tier A.',
          '临界（距中点964年不足25年）：建国之年系后人推定，然970年之记载已载在位之王，981年表文署本国年号（元兴六年），故定为A。')
JEON = newp('jeongan', fields={'name_en': 'Jeongan', 'name_zh': '定安', 'founder_en': 'Lie Wanhua', 'founder_zh': '烈万华', 'present_day_codes': 'CHN',
                               'enwiki': 'Chŏngan'},
    spans=[{'start': '938', 'end': '991', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': SRC_J,
            'note_en': 'From about 938: after Liao destroyed Balhae (926) and withdrew its Dongdan court (928), the Balhae magnate Lie Wanhua (Yŏl Manhwa) '
                       '"gathered the remaining people, held the western borderland, founded a state, changed the era and called it Jeongan" (Song shi ch. 491); '
                       'the year 938 is the scholars\' reconstruction (Wada Sei, Hino Kaisaburō) used by enwiki and zhwiki. Lie Wanhua sent tribute to Song '
                       'with the Jurchen envoys (970); in 976 the O (Wu) house replaced the Lie, and King Wu Xuanming\'s memorial of 981, dated "Wonheung 6", '
                       'proposed a joint war on the Liao and recorded that Buyeo prefecture had "turned its back on the Khitan and come over to our state" '
                       '(Yan Po\'s revolt of 975). A prince sent tribute in 989 and Prince Taiwon in 991, "and after that they came no more" (Song shi ch. 491). '
                       'Ends about 991: the last record, the year the Liao occupied the lower Yalu with three garrisons (enwiki); enwiki dates the fall to 986 '
                       '(the Liao campaigns of 985–986), but the Song records show the court still sending envoys in 989 and 991. The Liao called the '
                       'people the Wure tribes and never named the state; Hino\'s "Later Balhae" and the identity of Jeongan with the Wure of the Liao '
                       'shi are disputed. I1: its own kings, era names and war with the Liao; the tribute to Song was a nominal tie. ' + I3_EN + TJ[0],
            'note_zh': '自约938年起：辽灭渤海（926年），东丹南迁（928年）后，渤海豪族烈万华“纠合余众，保于西鄙，建国改元，自称定安国”（《宋史》卷四百九十一）；'
                       '938年系学者（和田清、日野开三郎）之推定，中英文维基从之。970年烈万华因女真使入贡于宋；976年乌氏代烈氏，981年国王乌玄明上表，题“元兴六年”，'
                       '请与宋共讨契丹，并言“扶余府昨背契丹，并归本国”（975年燕颇之叛）。989年王子、991年王子太元因女真使贡献，“其后不复至”（《宋史》卷四百九十一）。'
                       '约991年而止：为最后之记载，亦即辽于鸭绿江下游置三栅、尽占其地之年（英文维基）；英文维基以986年为亡年（985—986年辽之征讨），然宋之记载'
                       '989、991年犹见遣使。辽称其民为兀惹诸部，未尝称其国名；日野氏“后渤海”之说及定安与《辽史》兀惹是否为一，均有争议。I1：自有君主、年号，'
                       '与辽交战；朝贡于宋为名义关系。' + I3_ZH + TJ[1]}],
    phases=[P(938, 976, 'The Lie house', '烈氏时期',
              'From the founding (c. 938): Lie Wanhua\'s Balhae successor state on the middle Yalu, at war with the Liao, with tribute to Song (970), until the O house replaced the Lie (976).',
              '自建国（约938年）起：烈万华于鸭绿江中游所建之渤海继承国，与辽为敌，970年入贡于宋，至976年乌氏代烈氏。'),
            P(976, 991, 'The O house', '乌氏时期',
              'From the change of house (976): King Wu Xuanming (era Wonheung) and his successors, allied in vain with Song against the Liao (981), until the last envoys (991).',
              '自易姓（976年）起：国王乌玄明（年号元兴）及其后嗣，981年请与宋共讨契丹而未果，至991年最后遣使。')],
    src=SRC_J, reason='Jeongan c. 938–c. 991, the Balhae successor state (S86 C121; S113)')
add(JEON, 'Lie Wanhua', '烈万华', 938, 976, sp='circa', ep='circa', cert='probable', alt_en='Yŏl Manhwa', alt_zh='열만화', src=SRC_J,
    nen='Founder; named as king in the Song record of 970; replaced by the O house c. 976', nzh='开国之君；宋970年之记载称国王；约976年为乌氏所代')
add(JEON, 'Wu Xuanming', '乌玄明', 976, 986, sp='circa', ep='floruit', alt_en='O Hyŏnmyŏng', alt_zh='오현명', src=SRC_J,
    nen='King from c. 976 (era Wonheung); memorial to Song dated Wonheung 6 (981); enwiki ends his reign with the Liao campaign of 986', nzh='约976年起为王（年号元兴）；981年上宋表题元兴六年；英文维基以986年辽之征讨为其终')
add(JEON, 'Taiwon', '太元', 989, 991, sp='floruit', ep='floruit', cert='probable', src=SS491,
    nen='Styled "prince" (王子) in the Song records of 989 and 991, the last of the state', nzh='宋989、991年之记载称“王子”，为本国最后之记载')
attr(JEON, 'ethnic_group', 'eth.mohe', 'ruling', 938, 991, src=SS491, nen='The Balhae people ("remnants of Balhae on the old soil of Goguryeo", 981), as for Balhae', nzh='渤海遗民（981年表“高丽旧壤，渤海遗黎”），同渤海之例')
attr(JEON, 'language', 'lang.literary_chinese', 'official', 938, 991, src=SS491, nen='The memorial of 981 is in Literary Chinese', nzh='981年表文用汉文')
attr(JEON, 'religion', 'rel.mahayana_buddhism', 'official', 938, 991, cert='probable', src='enwiki', nen='As in Balhae; no record of the state\'s own cults', nzh='同渤海；本国祀典无可考')
attr(JEON, 'government_type', 'gov.mon.absolute', '', 938, 991, src=SS491, nen='A hereditary kingship with its own era names (Wonheung)', nzh='世袭王权，自建年号（元兴）')
attr(JEON, 'capital', 'place.amnok', 'seat', 938, 991, cert='disputed', src='zhwiki', nen='Unrecorded; Wada and Hino place its base at the Balhae Amnok (Western Capital) and Namhae prefectures', nzh='史无明文；和田清、日野开三郎以渤海鸭渌府（西京）及南海府为其根据地')
d.add_relation(BALHAE, JEON, 'succeeded_by', start=926, certainty='probable', source=SS491, note_en='Founded (c. 938) by Balhae magnates after the Liao conquest (926); the 981 memorial calls its people "remnants of Balhae"', note_zh='辽灭渤海（926年）后渤海豪族所建（约938年）；981年表称其民为“渤海遗黎”')
d.add_relation(JEON, NSONG, 'vassal_of', start=970, end=991, certainty='probable', source=SS491, note_en='Nominal: tribute with the Jurchen envoys (970, 981, 989, 991); "your servant" in the memorials', note_zh='名义上：因女真使入贡（970、981、989、991年）；表文称臣')
d.add_relation(JEON, LIAO, 'merged_into', start=991, certainty='probable', source='enwiki', note_en='The Liao occupied the lower Yalu with three garrisons; the last Song record of Jeongan', note_zh='辽于鸭绿江下游置三栅，尽占其地；宋之定安记载止于是年')
ev('Yan Po\'s revolt at Huanglong', '燕颇黄龙府之叛', 'evt.revolt', 975, 975, [(JEON, 'party'), (LIAO, 'affected')],
   'The Balhae commander Yan Po killed the Liao governor of Huanglong (old Buyeo), was beaten on the Yalu and fled; Jeongan\'s 981 memorial says Buyeo "came over to our state".',
   '黄龙府卫将燕颇杀守臣以叛，败于鸭绿江，走保乌舍城；981年定安国表言“扶余府昨背契丹，并归本国”。', src=W + ';' + SS491)
M(ids(JEON)[0], 40, 960, 'enwiki;zhwiki', 0.14, 960,
  'Estimate: the middle Yalu basin around the Balhae Amnok prefecture (about 40 thousand km²; extent unrecorded, no Cliopatria polygon). ' + DENS_N,
  '估计：渤海鸭渌府一带之鸭绿江中游（约4万平方公里；疆域无明文，Cliopatria无多边形）。' + DENS_Z)
M(ids(JEON)[1], 45, 981, 'enwiki;' + SS491, 0.16, 981,
  'Estimate at 981, with the Buyeo (Huanglong) district that had "come over" after Yan Po\'s revolt (about 45 thousand km²). ' + DENS_N,
  '981年之估计，含燕颇之叛后“并归本国”之扶余府地（约4.5万平方公里）。' + DENS_Z)
rate(JEON, [
    dict(econ=D_('Too poor to send its own embassies; tribute went with Jurchen envoys.', '国力不足，无独立使团，皆附女真使入贡。'),
         mil=C_('Held the Yalu valley against the Liao for four decades.', '据鸭绿江谷地抗辽四十年。'),
         cult=D_('No cultural work of its own survives.', '无本国文化遗存可考。'),
         tech=TECH_C,
         gov=C_('Kingship with its own era names over Balhae refugees.', '统渤海遗民，有王号、年号。'),
         soc=D_('Repeated Liao raids took captives and broke its forts.', '屡遭辽兵攻破城砦，俘掠人民。')),
    dict(econ=D_('No economic record beyond horses and arrows sent as tribute.', '除贡马及鸣镝外无经济记载。'),
         mil=D_('Could only offer to join a Song attack; the Liao closed in.', '仅能请随宋师助讨；辽兵日逼。'),
         cult=D_('No cultural work of its own survives.', '无本国文化遗存可考。'),
         tech=TECH_C,
         gov=D_('A change of house (976) and weak princes after 989.', '976年易姓，989年后王子执政，政局不稳。'),
         soc=D_('Tens of thousands of Balhae refugees fled to Goryeo (979).', '979年数万渤海人逃往高丽。'))])

# ================================================================== 2. Chu (Zhong Xiang and Yang Yao, Dongting), 1130–1135
SRC_C = W + ';' + SS365
TC = TIER(1130, 'the Song court records used by the Song shi and the Jianyan yilai xinian yaolu', '《宋史》及《建炎以来系年要录》所据宋廷记录')
CHUD = newp('chu_dongting', fields={'name_en': 'Chu', 'name_zh': '楚', 'qualifier_en': 'Zhong Xiang', 'qualifier_zh': '锺相',
                                     'founder_en': 'Zhong Xiang', 'founder_zh': '锺相', 'present_day_codes': 'CHN'},
    spans=[{'start': '1130', 'end': '1135', 'certainty': 'certain', 'source': SRC_C,
            'note_en': 'From Zhong Xiang\'s proclamation (second month of 1130): the Dingzhou sorcerer, who preached that "the law shall level noble and base, '
                       'rich and poor", rose as the Song officials fled Kong Yanzhou\'s raid, called himself King of Chu with the era Tianzai and took most '
                       'of the counties round Lake Dongting (Ding, Li, parts of Jingnan, Tanzhou, Yuezhou and Chenzhou). Kong Yanzhou took and killed him in '
                       'the third month; his son Zhong Ziyi, styled crown prince, and Yang Tai ("Yang Yao") carried on, and Yang Yao ruled as "Great Sage '
                       'Heavenly King" (era from 1133), with thirty treadmill paddle-wheel warships, "farming on land and fighting on water"; he beat '
                       'Cheng Changyu and Wang Xie\'s army of 50,000 (1133) and dealt with Liu Yu\'s Qi ("the lake bandit Yang Yao also communicated with the '
                       'false Qi", Song shi ch. 365). Ends 1135: Yue Fei, sent with Zhang Jun, won over Huang Zuo and Yang Qin, blocked the lake channels '
                       'with rafts and weeds and took Yang Yao, who was beheaded (sixth month); more than 200,000 people were resettled or enlisted. '
                       'I1: its own king, era names, army and fleet; it fought the Song and dealt with Qi. ' + I3_EN + TC[0],
            'note_zh': '自锺相称王（1130年二月）起：鼎州巫师锺相倡言“法分贵贱贫富，非善法也；我行法，当等贵贱，均贫富”，乘孔彦舟作乱、官吏逃遁而起，自称楚王，'
                       '改元天载，据洞庭湖滨州县之大半（鼎、澧及荆南、潭、岳、辰诸州县）。三月为孔彦舟所擒杀；其子锺子义号“太子”，与杨太（杨幺）继之，杨幺称“大圣天王”'
                       '（1133年改元），造车船三十余艘，“陆耕水战”，1133年败程昌㝢及王𤫉五万之众，且通伪齐（“湖寇杨么亦与伪齐通”，《宋史》卷三百六十五）。'
                       '1135年而止：岳飞随张浚征之，招降黄佐、杨钦，以巨筏、乱草塞湖汊，擒杨幺斩之（六月），二十余万众或遣归或编入军。I1：自有王号、年号、军队、水师，'
                       '与宋交战，通伪齐。' + I3_ZH + TC[1]}],
    phases=[P(1130, 1135, 'Zhong Xiang and Yang Yao', '锺相、杨幺时期',
              'From Zhong Xiang\'s proclamation as King of Chu (1130): after his death (1130) Yang Yao, "Great Sage Heavenly King", with Zhong Ziyi as crown prince, held the Dongting water forts against Song armies until Yue Fei\'s campaign (1135).',
              '自锺相称楚王（1130年）起：锺相死后（1130年）杨幺称“大圣天王”，奉锺子义为太子，据洞庭水寨拒宋师，至1135年岳飞讨平。')],
    src=SRC_C, reason='Chu (Zhong Xiang and Yang Yao) 1130–1135, a proclaimed state of the Song sweep (S113)')
add(CHUD, 'Zhong Xiang', '锺相', 1130, 1130, src=W, nen='King of Chu (era Tianzai, second to third month of 1130); captured and killed by Kong Yanzhou', nzh='楚王（年号天载，1130年二月至三月）；为孔彦舟所擒杀')
add(CHUD, 'Yang Yao', '杨幺', 1130, 1135, alt_en='Yang Tai', alt_zh='杨太', src=SRC_C,
    nen='"Great Sage Heavenly King" (era from 1133); Zhong Ziyi was styled crown prince; captured and beheaded (sixth month of 1135)', nzh='“大圣天王”（1133年改元）；奉锺子义为太子；1135年六月被擒斩')
han(CHUD, 1130, 1135, W, 'place.langzhou', 'The Dongting water forts round Dingzhou (the former Langzhou, Wuling) and Longyang; no walled capital',
    '鼎州（旧朗州，武陵）及龙阳一带之洞庭水寨；无城郭之都', 'A king proclaimed by a religious rising, whose successor ruled through the water-fort leaders',
    '因宗教起事而称王，其后继者倚诸水寨首领为治', ideo=False,
    rel_note=('Zhong Xiang\'s sect is called a sorcerer\'s cult in the sources (perhaps Manichaean); no state rites recorded', '锺相之教史称巫教（或为摩尼教）；无祀典可考'))
d.add_relation(CHUD, SSONG, 'split_from', start=1130, certainty='certain', source=W, note_en='Rose in Song\'s Dingzhou as the officials fled', note_zh='乘官吏逃遁而起于宋之鼎州')
d.add_relation(CHUD, SSONG, 'merged_into', start=1135, source=SRC_C, note_en='Yue Fei\'s campaign; the people resettled or enlisted', note_zh='岳飞讨平，其众或归业或编入军')
ev('Defeat of Wang Xie at Lake Dongting', '王𤫉洞庭之败', 'evt.battle', 1133, 1133, [(CHUD, 'party'), (SSONG, 'party')],
   'Yang Yao\'s paddle-wheel fleet destroyed ten thousand of Wang Xie\'s marines and routed his Shenwu Front Army; the Song recalled Wang Xie and Cheng Changyu.',
   '杨幺以车船全歼崔增、吴全水军万人，又击溃王𤫉神武前军；宋召还王𤫉、程昌㝢。', src=W)
ev('Yue Fei\'s campaign against Yang Yao', '岳飞平杨幺', 'evt.war', 1135, 1135, [(CHUD, 'affected', 'end'), (SSONG, 'party')],
   'Yue Fei won over Huang Zuo and Yang Qin, blocked the lake channels with rafts and weeds that fouled the paddle wheels, and took Yang Yao in about two weeks.',
   '岳飞招降黄佐、杨钦，以巨筏、乱草塞湖汊，车船轮为草所缠，旬日间擒杨幺。', src=W + ';' + SS365)
M(ids(CHUD)[0], 30, 1133, 'zhwiki', 0.22, 1135,
  'Estimate: the lake shore counties of Ding and Li and parts of four neighbouring prefectures (about 30 thousand km²; held as water forts and fields, the walled towns '
  'changing hands; no Cliopatria polygon). Population from the "more than 200,000 able-bodied, old and young" Yue Fei disposed of (1135). ' + DENS_N,
  '估计：鼎、澧二州及邻近四州之滨湖诸县（约3万平方公里；据水寨田亩，城邑或得或失；Cliopatria无多边形）。人口据岳飞所处置“二十余万”壮丁老小（1135年）。' + DENS_Z)
rate(CHUD, [dict(
    econ=D_('Farmed in high water and fought in low; no fiscal system recorded.', '水涨耕田、水落迎战；无财政制度可考。'),
    mil=C_('Beat several Song armies, including Wang Xie\'s 50,000 (1133).', '屡败宋师，含1133年王𤫉五万之众。'),
    cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
    tech=C_('Large treadmill paddle-wheel warships carrying a thousand men.', '载千人之大型车船，以人力踏轮。'),
    gov=D_('Rule through rival water-fort leaders, who defected in 1135.', '倚诸水寨首领为治，1135年相继降宋。'),
    soc=C_('An egalitarian programme; no massacre of its own recorded.', '倡“等贵贱，均贫富”；无屠戮之载。'))])

# ================================================================== 3. Weiwu under Li Renda (Fuzhou), 945–947 (D1)
WEIWU = None
SRC_WW = W + ';' + XW68 + ';' + Z285
if SW['D1'] == 'a':
    TW_ = TIER(945, 'Xin Wudai shi ch. 68; Zizhi tongjian ch. 285', '《新五代史》卷六十八；《资治通鉴》卷二百八十五')
    WEIWU = newp('weiwu', fields={'name_en': 'Weiwu', 'name_zh': '威武', 'qualifier_en': 'Li Renda', 'qualifier_zh': '李仁达',
                                  'founder_en': 'Li Renda', 'founder_zh': '李仁达', 'present_day_codes': 'CHN'},
        spans=[{'start': '945', 'end': '947', 'certainty': 'certain', 'source': SRC_WW,
                'note_en': 'From Li Renda\'s coup at Fuzhou (third month of 945): as Southern Tang besieged Wang Yanzheng at Jianzhou, the Min officer killed '
                           'Wang Jichang, enthroned the Xuefeng monk Zhuo Yanming "in the imperial robes, the officers facing north as his subjects", killed '
                           'him (fifth month) and made himself acting governor of the Weiwu army (Xin Wudai shi ch. 68). He took Southern Tang\'s title and '
                           'name (Li Hongyi), sent tribute to Later Jin, attacked Quanzhou (946), refused Southern Tang\'s summons to court and, when Chen Jue '
                           'attacked, "called himself acting governor of Weiwu and acting ruler of the Min state" under Later Jin and asked Wuyue for help '
                           '(Zizhi tongjian ch. 285). Ends 947: Wuyue\'s fleet broke the Southern Tang siege (third month of 947) and Li Renda handed his army '
                           'to the Wuyue commander Yu An; Bao Xiurang\'s Wuyue garrison held Fuzhou, and killed him when he plotted to return to Southern Tang '
                           '(first month of 948). Tested singly as the regimes after 907 (S112): I1 as for Qianzhou — its own army, war with Quanzhou and '
                           'Southern Tang, nominal ties to three courts. ' + I3_EN + TW_[0],
                'note_zh': '自李仁达据福州（945年三月）起：南唐围王延政于建州，闽将李仁达杀王继昌，以雪峰寺僧卓俨明“被以衮冕，率诸将吏北面而臣之”，旋杀之（五月），'
                           '自称威武军留后（《新五代史》卷六十八）。受南唐节钺，赐名弘义，又入贡于后晋；946年攻泉州；拒南唐入朝之召；陈觉来攻，乃“自称威武留后，权知闽国事”，'
                           '请命于晋，乞师于吴越（《资治通鉴》卷二百八十五）。947年而止：吴越水军破南唐之围（947年三月），李仁达以兵权授吴越将余安；鲍修让以吴越兵戍福州，'
                           '948年正月李仁达谋复附南唐，为修让所杀。依907年后诸政权之例单独检验（S112）：I1同虔州——自有军队，与泉州、南唐交战，名义上三属。' + I3_ZH + TW_[1]}],
        phases=[P(945, 947, 'Li Renda', '李仁达时期',
                  'From the coup at Fuzhou (945): Li Renda with the monk-emperor Zhuo Yanming, then in his own name under the titles of Southern Tang, Later Jin and Wuyue in turn, through the Southern Tang siege, until Wuyue took over the army (947).',
                  '自福州之变（945年）起：李仁达先立僧卓俨明为帝，旋自立，历受南唐、后晋、吴越官爵，经南唐围城，至947年兵权归吴越。')],
        src=SRC_WW, reason='Weiwu under Li Renda 945–947, a regime tested singly (S113 D1 a)')
    add(WEIWU, 'Zhuo Yanming', '卓俨明', 945, 945, title='title.emperor', src=W + ';' + XW68,
        nen='Xuefeng monk enthroned by Li Renda (third month of 945) and killed by him (fifth month)', nzh='雪峰寺僧，945年三月为李仁达所立，五月被杀')
    add(WEIWU, 'Li Renda', '李仁达', 945, 947, title='title.jiedushi', alt_en='Li Hongyi; Li Hongda; Li Da; Li Ruyun', alt_zh='李弘义；李弘达；李达；李孺赟', src=SRC_WW,
        nen='Held power from the coup (945), in his own name from the fifth month; gave his army to Wuyue (947); killed by Bao Xiurang (948)', nzh='945年政变起掌权，五月起自立；947年兵权归吴越；948年为鲍修让所杀')
    han(WEIWU, 945, 947, XW68, 'place.fuzhou', 'Fuzhou, seat of the Weiwu army', '福州，威武军治所',
        'A warlord who enthroned a monk and then ruled as acting governor, chosen by no court', '先立僧为帝、后自称留后之军阀，非朝廷所命')
    d.add_relation(MIN, WEIWU, 'succeeded_by', start=945, certainty='probable', source=XW68, note_en='Li Renda seized Fuzhou from Wang Yanzheng\'s nephew as Southern Tang took Jianzhou', note_zh='南唐取建州之际，李仁达夺福州于王延政之侄')
    d.add_relation(WEIWU, STANG, 'vassal_of', start=945, end=946, certainty='certain', source=XW68 + ';' + Z285, note_en='Nominal: Southern Tang titles and era', note_zh='名义上：受南唐节钺、用其年号')
    d.add_relation(WEIWU, LJIN, 'vassal_of', start=946, end=947, certainty='certain', source=Z285, note_en='Nominal: Later Jin titles ("acting ruler of the Min state")', note_zh='名义上：受后晋官爵（“知闽国事”）')
    d.add_relation(WEIWU, WUYUE, 'merged_into', start=947, source=W + ';' + XW68, note_en='Wuyue relieved Fuzhou and garrisoned it; its own governor from 948', note_zh='吴越解福州之围并戍之；948年起自置节度')
    ev('Li Renda\'s attack on Quanzhou', '李仁达攻泉州', 'evt.battle', 946, 946, [(WEIWU, 'party')],
       'Angered that Quanzhou treated him as an equal, Li Renda sent his brother with ten thousand men; Liu Congxiao deposed Quanzhou\'s prefect and beat them.',
       '李仁达怒泉州抗礼，遣弟弘通将兵万人伐之；留从效废刺史王继勋，大破其军。', src=W + ';' + Z285)
    ev('Southern Tang siege of Fuzhou', '南唐围福州', 'evt.siege', 946, 947, [(WEIWU, 'affected', 'end'), (STANG, 'party'), (WUYUE, 'party')],
       'Chen Jue and Feng Yanlu took the outer city; Li Renda held the inner city with Wuyue\'s help until Yu An\'s fleet broke the siege and took over the defence.',
       '陈觉、冯延鲁克其外郭，李仁达固守第二城，乞师吴越；余安水军破南唐之围，李仁达以兵权授之。', src=W + ';' + Z285)
    M(ids(WEIWU)[0], 12, 946, 'enwiki;' + XW68, 0.35, 946,
      'Estimate: Fuzhou prefecture (about 12 thousand km²; Quanzhou and Zhangzhou went their own way; no Cliopatria polygon). ' + DENS_N,
      '估计：福州一州（约1.2万平方公里；泉、漳自立；Cliopatria无多边形）。' + DENS_Z)
    rate(WEIWU, [dict(
        econ=D_('A single prefecture; no fiscal work recorded.', '仅一州；财政无可考。'),
        mil=C_('Held Fuzhou\'s inner city through a winter\'s siege.', '经冬固守福州第二城。'),
        cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
        tech=TECH_C,
        gov=D_('Killed his monk-emperor and allies; changed masters three times.', '杀所立僧帝及同谋；三易其主。'),
        soc=D_('Siege of the city; his name changed with each overlord.', '城被围困；随所附而屡易其名。'))])
else:
    X(name_en='Weiwu under Li Renda (Fuzhou)', name_zh='李仁达之威武军（福州）', start=945, end=947, outcome='i1', related_polity_id=WUYUE,
      reason_en='Li Renda seized Fuzhou (945), enthroned and then killed the monk Zhuo Yanming and ruled as acting governor of Weiwu, but took his titles from '
                'Southern Tang, Later Jin and Wuyue in turn and handed his army to Wuyue (947) (S113 D1 b: I1 read strictly)',
      reason_zh='李仁达据福州（945年），立僧卓俨明为帝旋杀之，自称威武留后，然先后受南唐、后晋、吴越官爵，947年兵权归吴越（S113 D1 b：严格适用I1）',
      source=SRC_WW)

# ================================================================== 4. Xingliao and Daewi (D2)
XING = DAEWI = None
SRC_X = W + ';' + LS17
SRC_D = W + ';' + GS16
if SW['D2'] == 'a':
    TX = TIER(1029, 'Liao shi ch. 17', '《辽史》卷十七')
    XING = newp('xingliao', fields={'name_en': 'Xingliao', 'name_zh': '兴辽', 'founder_en': 'Da Yanlin', 'founder_zh': '大延琳', 'present_day_codes': 'CHN',
                                    'enwiki': 'Xingliao'},
        spans=[{'start': '1029', 'end': '1030', 'certainty': 'certain', 'source': SRC_X,
                'note_en': 'From Da Yanlin\'s rising at Dongjing (eighth month of 1029): the Balhae commander of the Eastern Capital\'s Sheli army, a descendant '
                           'of Dae Joyeong, imprisoned the regent Xiao Xiaoxian, killed the fiscal commissioners whose salt and wine monopolies and grain levies '
                           'had driven the people to revolt, "usurped the throne, named his state Xingliao and his era Tianqing" (Liao shi ch. 17). Huanglong '
                           'and Baozhou refused him and he failed to take Shenzhou, but "the southern and northern Jurchens all followed Yanlin, and Goryeo held '
                           'back its tribute"; he sent four embassies to Goryeo. As the Liao armies gathered he "held the city firmly". Ends 1030: his officer '
                           'Yang Xiangshi "opened the south gate by night to the Liao army" in the eighth month (Liao shi ch. 17), a full year after the rising. '
                           'Screening C122 (S86) recorded it as under a year; the annals show a year (S113 D2 a). I1: its own emperor, era and army. '
                           + I3_EN + TX[0],
                'note_zh': '自大延琳东京起事（1029年八月）起：东京舍利军详稳、渤海人大延琳（大祚荣之后）囚留守萧孝先，杀以燕地之法行榷酤、征敛致民怨之户部使韩绍勋等，'
                           '“遂僭位，号其国为兴辽，年为天庆”（《辽史》卷十七）。黄龙府、保州不附，攻沈州不克，然“南、北女直皆从延琳，高丽亦稽其贡”；四遣使于高丽。'
                           '诸道兵至，延琳“婴城固守”。1030年而止：八月贼将杨详世“夜开南门纳辽军”（《辽史》卷十七），距起事整一年。筛选C122（S86）记为不足一年，'
                           '本纪所载为一年（S113 D2 a）。I1：自有皇帝、年号、军队。' + I3_ZH + TX[1]}],
        phases=[P(1029, 1030, 'Da Yanlin', '大延琳时期',
                  'From the rising at Dongjing (1029): Da Yanlin\'s Balhae empire with the Jurchens\' support and envoys to Goryeo, besieged by the Liao armies, until Yang Xiangshi opened the gate (1030).',
                  '自东京起事（1029年）起：大延琳之渤海政权，得女真之附，遣使高丽，为辽军所围，至1030年杨详世开门纳辽军。')],
        src=SRC_X, reason='Xingliao 1029–1030 (S86 C122 corrected; S113 D2 a)')
    add(XING, 'Da Yanlin', '大延琳', 1029, 1030, title='title.emperor', alt_en='Tae Yŏllim', alt_zh='대연림', src=SRC_X,
        nen='Emperor of Xingliao (era Tianqing); captured when Dongjing fell (eighth month of 1030)', nzh='兴辽皇帝（年号天庆）；1030年八月东京陷落被擒')
    attr(XING, 'ethnic_group', 'eth.mohe', 'ruling', 1029, 1030, src=LS17, nen='The Balhae people of the Eastern Capital, as for Balhae', nzh='东京之渤海人，同渤海之例')
    attr(XING, 'language', 'lang.literary_chinese', 'official', 1029, 1030, src='enwiki')
    attr(XING, 'religion', 'rel.mahayana_buddhism', 'official', 1029, 1030, cert='probable', src='enwiki')
    attr(XING, 'government_type', 'gov.mon.absolute', '', 1029, 1030, src=LS17, nen='An emperor proclaimed by the Eastern Capital garrison', nzh='东京戍军所立之皇帝')
    attr(XING, 'capital', 'place.dongjing_liaoyang', 'seat', 1029, 1030, src=LS17, nen='The Liao Eastern Capital (Liaoyang)', nzh='辽东京（辽阳）')
    d.add_relation(XING, LIAO, 'split_from', start=1029, certainty='certain', source=LS17, note_en='Rising of the Eastern Capital garrison', note_zh='东京戍军起事')
    d.add_relation(XING, LIAO, 'merged_into', start=1030, source=LS17, note_en='Dongjing retaken; the Balhae families resettled near the Supreme Capital', note_zh='东京收复；渤海旧族分徙来、隰、迁、润等州')
    ev('Fall of Dongjing (1030)', '东京之陷（1030年）', 'evt.siege', 1030, 1030, [(XING, 'affected', 'end'), (LIAO, 'party')],
       'After a year\'s siege under Xiao Xiaomu, the Xingliao officer Yang Xiangshi opened the south gate by night; Da Yanlin was captured.',
       '萧孝穆围东京经年，兴辽将杨详世夜开南门纳辽军，擒大延琳。', src=SRC_X)
    M(ids(XING)[0], 35, 1029, 'enwiki;' + LS17, 0.3, 1029,
      'Estimate: Dongjing and the Liaodong districts that followed it, without Huanglong, Baozhou and Shenzhou (about 35 thousand km²; no Cliopatria polygon). ' + DENS_N,
      '估计：东京及从附之辽东诸地，不含黄龙府、保州、沈州（约3.5万平方公里；Cliopatria无多边形）。' + DENS_Z)
    rate(XING, [dict(
        econ=D_('Rose against salt and wine monopolies; no fiscal work of its own.', '因榷酤盐曲之苛而起；本身无财政建树。'),
        mil=C_('Held the walled Eastern Capital for a year against Liao armies.', '据东京坚城抗辽军一年。'),
        cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
        tech=TECH_C,
        gov=D_('Its own garrisons refused it; an officer opened the gates.', '诸戍不附；终为部将开门献城。'),
        soc=D_('A famine-driven rising; the Balhae families deported after its fall.', '因饥荒苛敛而起；败后渤海旧族被迁徙。'))])

    TD = TIER(1135, 'Goryeosa ch. 16', '《高丽史》卷十六')
    DAEWI = newp('daewi', fields={'name_en': 'Daewi', 'name_zh': '大为', 'founder_en': 'Myocheong', 'founder_zh': '妙清', 'present_day_codes': 'PRK'},
        spans=[{'start': '1135', 'end': '1136', 'certainty': 'certain', 'source': SRC_D,
                'note_en': 'From the rising of the Western Capital (first month of 1135): the geomancer monk Myocheong, whose plan to move the capital to '
                           'Pyongyang and make war on the Jin King Injong had dropped, rose with Yu Cham and Jo Gwang, "proclaimed the era Cheongae and named '
                           'their army the Heaven-sent Loyal Army" (Goryeosa ch. 16), with the state name Daewi (enwiki). The court sent Kim Busik; Jo Gwang '
                           'had Myocheong killed and sued for peace, then rose again when the court would not pardon him, and the city "shut its gates and '
                           'held out" through a year\'s siege (Goryeosa ch. 16). Ends 1136: Kim Busik stormed the Western Capital in the second month and Jo '
                           'Gwang burnt himself (Goryeosa ch. 16). No king is recorded. I1: its own era, army and offices, at war with Goryeo. '
                           + I3_EN + TD[0],
                'note_zh': '自西京起事（1135年正月）起：堪舆僧妙清劝仁宗迁都平壤、北伐金国，事寝，乃与柳旵、赵匡据西京反，“以天开表其年元，以忠义号其军额”'
                           '（《高丽史》卷十六），国号大为（英文维基）。朝廷以金富轼为元帅讨之；赵匡斩妙清请降，朝廷不赦，复叛，“嬰城而固拒”，围城经年（《高丽史》卷十六）。'
                           '1136年而止：二月金富轼攻陷西京，赵匡自焚（《高丽史》卷十六）。史不载其立君。I1：自有年号、军号、官署，与高丽交战。' + I3_ZH + TD[1]}],
        phases=[P(1135, 1136, 'Myocheong and Jo Gwang', '妙清、赵匡时期',
                  'From the rising of the Western Capital (1135): Myocheong\'s state with the era Cheongae; after his murder Jo Gwang held Pyongyang through a year\'s siege by Kim Busik until it fell (1136).',
                  '自西京起事（1135年）起：妙清所建之国，年号天开；妙清被杀后赵匡据平壤，经金富轼围城一年，至1136年城陷。')],
        src=SRC_D, reason='Daewi 1135–1136, the state of the Western Capital (S113 D2 a)')
    add(DAEWI, 'Myocheong', '妙清', 1135, 1135, title='title.leader', role='effective_ruler', src=SRC_D,
        nen='Geomancer monk; led the rising; killed by his own side in the first month of 1135', nzh='堪舆僧；倡乱者；1135年正月为其党所杀')
    add(DAEWI, 'Jo Gwang', '赵匡', 1135, 1136, title='title.leader', role='effective_ruler', src=SRC_D,
        nen='Rose again after the court refused his surrender; burnt himself when the city fell (second month of 1136)', nzh='请降不赦而复叛；1136年二月城陷自焚')
    korean(DAEWI, 1135, 1136, GS16, 'place.pyongyang', 'The Goryeo Western Capital (Pyongyang)', '高丽西京（平壤）', 'gov.military',
           'The Western Capital officials and army under Myocheong and then Jo Gwang; no king is recorded', '西京官吏与军队，先后由妙清、赵匡主之；史不载其立君')
    d.add_relation(DAEWI, GORYEO, 'split_from', start=1135, certainty='certain', source=GS16, note_en='Rising of the Western Capital', note_zh='西京之叛')
    d.add_relation(DAEWI, GORYEO, 'merged_into', start=1136, source=GS16, note_en='Taken by Kim Busik', note_zh='为金富轼所克')
    ev('Siege of the Western Capital (1135–1136)', '西京之役（1135—1136年）', 'evt.siege', 1135, 1136, [(DAEWI, 'affected', 'end'), (GORYEO, 'party')],
       'Kim Busik besieged Pyongyang rather than storm it, built siege mounds through the year and took the city in the second month of 1136; Jo Gwang burnt himself.',
       '金富轼围平壤而不急攻，经年筑土山，1136年二月破城，赵匡自焚。', src=SRC_D)
    M(ids(DAEWI)[0], 8, 1135, 'enwiki;' + GS16, 0.1, 1135,
      'Estimate: the Western Capital and its districts; the north-western towns that first joined soon went back to the court (about 8 thousand km²; no Cliopatria polygon). ' + DENS_N,
      '估计：西京及其属县；初附之西北诸城旋复归朝廷（约0.8万平方公里；Cliopatria无多边形）。' + DENS_Z)
    rate(DAEWI, [dict(
        econ=D_('A besieged city that soon ran short of food.', '围城之中，粮食日乏。'),
        mil=C_('Held Pyongyang for a year against Kim Busik\'s armies.', '据平壤拒金富轼之军一年。'),
        cult=C_('Myocheong\'s geomantic revivalism; Shin Chaeho later called it a turning point.', '妙清之风水复兴思想；申采浩称之为一大转折。'),
        tech=TECH_C,
        gov=D_('Its leaders killed one another; no king or settled government.', '首领相残；无君主与定制。'),
        soc=D_('A year of siege and famine in the Western Capital.', '西京围城经年，饥困。'))])
else:
    X(name_en='Xingliao (Da Yanlin)', name_zh='兴辽（大延琳）', start=1029, end=1030, outcome='i3', related_polity_id=LIAO,
      reason_en='Da Yanlin proclaimed the state Xingliao with the era Tianqing at Dongjing (eighth month of 1029) and held the city until Yang Xiangshi opened the '
                'gate (eighth month of 1030; Liao shi ch. 17): beyond the besieged Eastern Capital it held little ground (S113 D2 b)',
      reason_zh='大延琳1029年八月于东京称兴辽国，改元天庆，至1030年八月杨详世开门纳辽军（《辽史》卷十七）：除被围之东京外所据甚少（S113 D2 b）', source=SRC_X)
    X(name_en='Daewi (Myocheong)', name_zh='大为（妙清）', start=1135, end=1136, outcome='i3', related_polity_id=GORYEO,
      reason_en='Myocheong and Jo Gwang held the Western Capital with the era Cheongae from the first month of 1135 until Kim Busik took it in the second month of '
                '1136 (Goryeosa ch. 16): beyond the besieged city it held little ground (S113 D2 b)',
      reason_zh='妙清、赵匡自1135年正月据西京，年号天开，至1136年二月金富轼破城（《高丽史》卷十六）：除被围之城外所据甚少（S113 D2 b）', source=SRC_D)

# ================================================================== 5. The Sambyeolcho government (D3)
SAMB = None
SRC_SB = W + ';' + GS26 + ';' + GS27
if SW['D3'] == 'a':
    TSB = TIER(1270, 'Goryeosa ch. 26', '《高丽史》卷二十六')
    SAMB = newp('sambyeolcho', fields={'name_en': 'Sambyeolcho', 'name_zh': '三别抄', 'founder_en': 'Pae Jung-son', 'founder_zh': '裴仲孙', 'present_day_codes': 'KOR'},
        spans=[{'start': '1270', 'end': '1273', 'certainty': 'certain', 'source': SRC_SB,
                'note_en': 'From the Sambyeolcho\'s revolt on Ganghwa (sixth month of 1270): when King Wonjong ended the military regime, returned to Gaegyeong '
                           'under the Mongols and dissolved the Sambyeolcho, "the general Pae Jung-son and No Yeong-hui led the Sambyeolcho in revolt, forced the '
                           'Marquis of Seunghwa, Wang On, to be king and set up offices" (Goryeosa ch. 26). They sailed south and "entered and held Jindo, raiding '
                           'the prefectures" (eighth month), took Jeju (eleventh month) and held the south-western islands and much of the Jeolla coast, '
                           'answering a Yuan envoy\'s edict that it "was not addressed to us" and writing to Japan as the government of Goryeo. The Goryeo and '
                           'Mongol armies under Kim Bang-gyeong, Hindu and Hong Dagu stormed Jindo and "beheaded the false king Wang On" (fifth month of 1271); '
                           'Kim Tong-jeong took the survivors to Jeju (Goryeosa ch. 27). Ends 1273: the allied fleet took Jeju in the fourth month and Kim '
                           'Tong-jeong died; the Yuan put Jeju under its own administration. A rival government with its own king, offices, army and '
                           'diplomacy, outside the Yuan vassal Goryeo of 1270–1356 (its dependency gap): I1 met. ' + I3_EN + TSB[0],
                'note_zh': '自三别抄于江华起事（1270年六月）起：元宗罢武臣政权，奉蒙古之命还都开京，罢三别抄，“将军裴仲孙、指谕卢永禧等领三别抄叛，逼承化侯温为王，'
                           '署置官府”（《高丽史》卷二十六）。乘舟南下，八月“入据珍岛，侵掠州郡”，十一月陷济州，据西南诸岛及全罗沿海大半；元使所赍之诏，答以“此诏非谕我也”，'
                           '并以高丽政府之名致书日本。1271年五月金方庆、忻都、洪茶丘等率丽蒙之军破珍岛，“斩伪王承化侯温”，金通精率余众入耽罗（《高丽史》卷二十七）。'
                           '1273年而止：四月联军取济州，金通精死；元以济州直属于己。自有君主、官署、军队与外交之对立政府，在1270—1356年为元藩属之高丽（其依附中断）之外：'
                           '合I1。' + I3_ZH + TSB[1]}],
        phases=[P(1270, 1273, 'Jindo and Jeju', '珍岛、济州时期',
                  'From the revolt on Ganghwa (1270): King Wang On and Pae Jung-son\'s government at Jindo, holding the south-western islands and coast, until Jindo fell (1271); then Kim Tong-jeong on Jeju until the allied conquest (1273).',
                  '自江华起事（1270年）起：王温为王，裴仲孙主政，据珍岛及西南岛屿沿海，至1271年珍岛陷；继以金通精据济州，至1273年联军攻克。')],
        src=SRC_SB, reason='The Sambyeolcho government 1270–1273 (S113 D3 a)')
    add(SAMB, 'Wang On', '王温', 1270, 1271, title='title.king_wang', alt_en='Marquis of Seunghwa', alt_zh='承化侯', src=SRC_SB,
        nen='A Goryeo royal kinsman forced to be king (sixth month of 1270); beheaded when Jindo fell (fifth month of 1271)', nzh='高丽宗室，1270年六月被逼为王；1271年五月珍岛陷落被斩')
    add(SAMB, 'Pae Jung-son', '裴仲孙', 1270, 1271, title='title.leader', role='effective_ruler', src=SRC_SB,
        nen='General who led the revolt; died in the fall of Jindo', nzh='领三别抄起事之将军；死于珍岛之役')
    add(SAMB, 'Kim Tong-jeong', '金通精', 1271, 1273, title='title.leader', role='effective_ruler', src=SRC_SB,
        nen='Led the survivors to Jeju; died when it fell (1273)', nzh='率余众入耽罗；1273年城陷而死')
    korean(SAMB, 1270, 1273, GS26, None, '', '', 'gov.military', 'A king installed by the Sambyeolcho commanders, who held the real power',
           '三别抄将领所立之王，实权在将领')
    attr(SAMB, 'capital', 'place.jindo', 'seat', 1270, 1271, primary='false', src=GS26, nen='Yongjang fortress on Jindo (eighth month of 1270 to the fifth month of 1271)', nzh='珍岛龙藏城（1270年八月至1271年五月）')
    attr(SAMB, 'capital', 'place.jeju', 'seat', 1271, 1273, src=GS27, nen='The Hangpaduri fortress on Jeju under Kim Tong-jeong', nzh='金通精据济州缸坡头里城')
    d.add_relation(SAMB, GORYEO, 'split_from', start=1270, certainty='certain', source=GS26, note_en='Revolt against the return to Gaegyeong under the Mongols', note_zh='反对奉蒙古之命还都开京而叛')
    d.add_relation(SAMB, YUAN, 'merged_into', start=1273, source=W + ';' + GS27, note_en='Jeju taken by the Goryeo–Mongol fleet and put under Yuan administration', note_zh='丽蒙联军取济州，元直辖之')
    ev('Fall of Jindo (1271)', '珍岛之陷（1271年）', 'evt.battle', 1271, 1271, [(SAMB, 'affected'), (GORYEO, 'party'), (YUAN, 'party')],
       'Kim Bang-gyeong, Hindu and Hong Dagu stormed Jindo with three armies, beheaded Wang On and captured more than ten thousand; Kim Tong-jeong fled to Jeju.',
       '金方庆、忻都、洪茶丘率三军破珍岛，斩王温，俘万余人；金通精走耽罗。', src=SRC_SB)
    ev('Fall of Jeju (1273)', '济州之陷（1273年）', 'evt.invasion', 1273, 1273, [(SAMB, 'affected', 'end'), (GORYEO, 'party'), (YUAN, 'party')],
       'After two years of raids on the mainland and appeals to Japan, the Sambyeolcho on Jeju were overwhelmed by the Goryeo–Mongol fleet in the fourth month of 1273.',
       '三别抄据济州两年，袭扰沿海并致书日本；1273年四月为丽蒙舰队所破。', src=W + ';' + GS27)
    M(ids(SAMB)[0], 4, 1271, 'enwiki;' + GS26, 0.08, 1271,
      'Estimate: Jindo, Jeju and the south-western islands with the coastal districts they controlled (about 4 thousand km²; no Cliopatria polygon). ' + DENS_N,
      '估计：珍岛、济州及西南诸岛，连同所控沿海之地（约0.4万平方公里；Cliopatria无多边形）。' + DENS_Z)
    rate(SAMB, [dict(
        econ=D_('Lived by raiding the coast and seizing tax ships.', '以袭掠沿海、劫夺漕船为生。'),
        mil=C_('Naval raids for three years against Goryeo and Mongol armies.', '以水军抗丽蒙之师三年。'),
        cult=C_('The Yongjang palace fortress; letters to Japan as Goryeo.', '龙藏城宫城；以高丽之名致书日本。'),
        tech=TECH_C,
        gov=D_('A puppet king under the generals; offices but no settled rule.', '将领所立之傀儡王；虽置官府而无定制。'),
        soc=D_('Forced evacuations of the coast; ten thousand captured at Jindo.', '强迁沿海之民；珍岛之役被俘万余。'))])
else:
    X(name_en='Sambyeolcho government (Wang On)', name_zh='三别抄政府（王温）', start=1270, end=1273, outcome='defer', related_polity_id=GORYEO,
      reason_en='The Sambyeolcho made Wang On king with his own offices (sixth month of 1270) and held Jindo and then Jeju until 1273 (Goryeosa ch. 26–27); whether '
                'it is a polity of its own or Goryeo\'s independent remnant during its 1270–1356 dependency gap is left to the Stage 3 close (S113 D3 b)',
      reason_zh='三别抄1270年六月立王温为王，署置官府，据珍岛、继据济州至1273年（《高丽史》卷二十六至二十七）；其为独立政权抑或高丽1270—1356年依附中断期间之独立残余，'
                '留待第三阶段收尾决定（S113 D3 b）', source=SRC_SB)

# ================================================================== 6. Exclusion records (no switch)
I3_TAIL_EN = ' Under about a year (I3).'
I3_TAIL_ZH = '不足约一年（I3）。'
SWEEP_EN = 'S113 era-name sweep (zhwiki era-name navboxes; only Wikipedia was read for this record): '
SWEEP_ZH = 'S113年号普查（中文维基年号导航；此条只读维基百科）：'
RECS = [
    # name_en, name_zh, start, end, outcome, related, reason_en, reason_zh, source
    ('Datianxing (Zhao Shanzheng)', '大天兴（赵善政）', 928, 929, 'i3', DCH,
     'Yang Ganzhen killed the Dachanghe emperor Zheng Longdan and set up the Bai noble Zhao Shanzheng as ruler of Datianxing with the era Zunsheng (928); Yang '
     'deposed him about ten months later and founded Dayining (929): a ten-month reign inside the Nanzhao succession (screening C118).',
     '杨干贞杀大长和皇帝郑隆亶，立白蛮贵族赵善政，国号大天兴，改元尊圣（928年）；约十月后杨干贞废之，自建大义宁（929年）：南诏故地政权更迭中之十月在位（筛选C118）。', Z),
    ('Zhang Yuxian (King of the Eight Kingdoms of Middle Heaven)', '张遇贤（中天八国王）', 942, 943, 'i3', SHAN,
     'The Boluo clerk rose against Southern Han (seventh month of 942) as "King of the Eight Kingdoms of Middle Heaven" with the era Yongle, took Xunzhou, '
     'crossed into Southern Tang\'s Qianzhou and built a palace at Baiyun cave, and was handed over by his general Li Tai (tenth month of 943): about fifteen '
     'months in all, but a moving host that held no one territory for about a year.',
     '博罗县吏张遇贤942年七月起兵反南汉，称中天八国王，年号永乐，破循州，越岭入南唐虔州，于白云洞建宫室，943年十月为部将李台所执：前后约十五月，然为流动之众，无一处据守约一年。', W),
    ('Zhu Wenjin\'s Min (Fuzhou)', '朱文进之闽（福州）', 944, 945, 'i3', MIN,
     'Zhu Wenjin and Lian Chongyu killed the Min emperor Wang Xi; Zhu ruled Fuzhou as Prince of Min under Later Jin titles from the third month of 944 until '
     'Lin Renhan killed his colleague and he was killed (second month of 945): about ten months inside the Min span, while Wang Yanzheng held Jianzhou.',
     '朱文进、连重遇弑闽帝王曦；朱文进自944年三月以闽主据福州，受后晋官爵，945年二月林仁翰杀连重遇，朱文进亦被杀：约十月，在闽之存续期内（王延政据建州）。', W + ';' + XW68),
    ('Shu (Li Shun)', '蜀（李顺）', 994, 994, 'i3', NSONG,
     SWEEP_EN + 'Wang Xiaobo\'s successor Li Shun took Chengdu and called himself King of Shu with the era Yingyun (first month of 994) until Wang Jien retook '
     'the city (fifth month of 994): five months; his followers fought on as bands into 995.',
     SWEEP_ZH + '王小波之后继者李顺攻下成都，称蜀王，改元应运（994年正月），五月王继恩收复成都：五个月；余众散为盗至995年。', ERA),
    ('Shu (Wang Jun)', '蜀（王均）', 1000, 1000, 'i3', NSONG,
     SWEEP_EN + 'The Yizhou garrison mutineer Wang Jun held Chengdu as King of Great Shu with the era Huashun from the first to the tenth month of 1000, when '
     'Lei Yougong took the city: about nine months.',
     SWEEP_ZH + '益州戍卒王均据成都，称大蜀王，改元化顺，自1000年正月至十月雷有终破城：约九个月。', ERA),
    ('Anyang (Wang Ze)', '安阳（王则）', 1047, 1048, 'i3', NSONG,
     SWEEP_EN + 'The Beizhou soldier Wang Ze, of the Maitreya sect, seized the city and called his state Anyang with the era Desheng (eleventh month of 1047) '
     'until Wen Yanbo tunnelled in (intercalary first month of 1048): sixty-five days in one city.',
     SWEEP_ZH + '贝州宣毅军小校王则（弥勒教徒）据城，国号安阳，改元得圣（1047年十一月），至1048年闰正月文彦博穴地入城：六十五日，一城而已。', ERA),
    ('Fang La\'s rising (Yongle)', '方腊（永乐）', 1120, 1121, 'i3', NSONG,
     SWEEP_EN + 'The Manichaean leader Fang La rose at Qingxi (tenth month of 1120), took Hangzhou and six prefectures and proclaimed the era Yongle (eleventh '
     'month) until Tong Guan\'s armies took him (fourth month of 1121): about six months.',
     SWEEP_ZH + '明教首领方腊起于青溪（1120年十月），陷杭州等六州，十一月改元永乐，至1121年四月为童贯之军所擒：约六个月。', ERA),
    ('Da Chu (Zhang Bangchang)', '大楚（张邦昌）', 1127, 1127, 'i2_t3', JIN,
     'The Jin made the Song minister Zhang Bangchang emperor of Chu at Kaifeng after taking the two Song emperors (third month of 1127); he stepped down to the '
     'Song after about a month: a state created by a patron, with a ruler installed by it (I2 T3; screening C124).',
     '金掳宋二帝后立宋臣张邦昌为大楚皇帝于开封（1127年三月）；月余即还政于宋：扶植国家，其君为金所立（I2 T3；筛选C124）。', W),
    ('Shu (Wu Xi)', '蜀（吴曦）', 1207, 1207, 'i3', SSONG,
     SWEEP_EN + 'The Sichuan commander Wu Xi went over to the Jin, took the Jin title King of Shu and the era Zhuanyun (first month of 1207), and was killed by '
     'An Bing and Yang Juyuan forty-one days later: a Jin investiture of about six weeks.',
     SWEEP_ZH + '四川宣抚副使吴曦降金，受金封为蜀王，改元转运（1207年正月），四十一日后为安丙、杨巨源所杀：受金册封，约六周。', ERA),
    ('Liao Sen\'s rising (Chongde)', '廖森（重德）', 1229, 1229, 'i3', SSONG,
     SWEEP_EN + 'Liao Sen took Nanfeng in Jiangxi and proclaimed the era Chongde (1229): a rising within one year with no state or territory beyond a county recorded.',
     SWEEP_ZH + '廖森攻克江西南丰，改元重德（1229年）：一年内之起事，所据不过一县，无国号可考。', ERA),
    ('Great Balhae (Gao Yongchang)', '大渤海（高永昌）', 1116, 1116, 'i3', LIAO,
     SWEEP_EN + 'The Balhae officer Gao Yongchang seized Dongjing, called himself Emperor of Great Balhae with the era Longji (first month of 1116) and was crushed '
     'by the Jin (fifth month): five months (screening C122).',
     SWEEP_ZH + '渤海人高永昌据东京，称大渤海皇帝，改元隆基（1116年正月），五月为金所灭：五个月（筛选C122）。', ERA),
    ('Northern Liao (Yelü Chun)', '北辽（耶律淳）', 1122, 1123, 'i3', LIAO,
     'With the Tianzuo emperor in flight, Yelü Dashi and Huilibao made Yelü Chun emperor at the Southern Capital (third month of 1122), who asked to be a Jin '
     'vassal and died in the sixth month; Empress Xiao ruled until the Jin took Yanjing (twelfth month of 1122): about nine months (screening C123).',
     '天祚帝出奔，耶律大石、回离保拥立耶律淳于南京（1122年三月），淳遣使请为金附庸，六月卒；萧德妃摄政，至十二月金取燕京：约九个月（筛选C123）。', W),
    ('Yelü Yali\'s Liao', '耶律雅里政权', 1123, 1123, 'i3', LIAO,
     SWEEP_EN + 'Liao officers made the Tianzuo emperor\'s son Yelü Yali emperor at Shaling with the era Shenli (fifth month of 1123); he died in the tenth month and '
     'his successor Yelü Shulie was killed in the eleventh: a moving court of about six months.',
     SWEEP_ZH + '辽将拥天祚帝子耶律雅里于沙岭称帝，改元神历（1123年五月）；十月病卒，继立之耶律术烈十一月被杀：约六个月之流动朝廷。', ERA),
    ('Yelü Wohan\'s rising (Tianzheng)', '移剌窝斡（天正）', 1161, 1162, 'i3', JIN,
     SWEEP_EN + 'The Khitan rising against Hailing\'s levies (1161) made Yelü Wohan emperor with the era Tianzheng (twelfth month of 1161); his army ranged over the '
     'Liao steppe until he was beaten and handed over (ninth month of 1162): about ten months as emperor, with no fixed territory.',
     SWEEP_ZH + '契丹人因海陵签军而起（1161年），十二月拥移剌窝斡称帝，改元天正；转战辽地草原，1162年九月兵败被执：称帝约十月，无固定领土。', ERA),
    ('Yelü Deshou\'s rising (Shensheng)', '耶律德寿（身圣）', 1196, 1196, 'i3', JIN,
     SWEEP_EN + 'The Khitan leader Yelü Deshou proclaimed the era Shensheng (tenth month of 1196) and was put down in the eleventh month: two months.',
     SWEEP_ZH + '契丹首领耶律德寿改元身圣（1196年十月），十一月败亡：两个月。', ERA),
    ('Liu Yongchang\'s rising (Tianci)', '刘永昌（天赐）', 1214, 1214, 'i3', JIN,
     SWEEP_EN + 'Liu Yongchang rose near Wuqing (second month of 1214) with the era Tianci and was seized and killed by the local inspector Liang Zuo when he came to '
     'demand his surrender: a rising of days.',
     SWEEP_ZH + '刘永昌于武清一带起事（1214年二月），署年号天赐，至巡检梁佐处招降，为其所擒斩：数日之事。', ERA),
    ('Yang Anr\'s Red Coats (Tianshun)', '杨安儿（天顺）', 1214, 1214, 'i3', JIN,
     SWEEP_EN + 'The Red Coat leader Yang Anr proclaimed the era Tianshun in Shandong (fifth month of 1214) and was beaten and drowned in the twelfth month: eight months.',
     SWEEP_ZH + '红袄军首领杨安儿于山东改元天顺（1214年五月），十二月兵败溺死：八个月。', ERA),
    ('Zhang Jing (Prince of Linhai)', '张鲸（临海郡王）', 1215, 1215, 'i3', MONGOL,
     'Zhang Jing killed the Jin governor of Jinzhou and called himself Prince of Linhai (the Shengwu qinzheng lu gives an era, Dahan), then submitted to Muqali, '
     'who had him arrested and executed for plotting to desert (Yuan shi ch. 119): months, and a Mongol subordinate.',
     '张鲸杀锦州节度使，称临海郡王（《圣武亲征录》载其年号大汉），旋降木华黎，谋遁，为监军所执诛之（《元史》卷一百一十九）：数月，且已为蒙古部属。', Z + ';' + YS119),
    ('Zhang Zhi\'s Han (Jinzhou)', '张致之汉（锦州）', 1215, 1216, 'i3', MONGOL,
     'Avenging his brother Zhang Jing, Zhang Zhi held Jinzhou, called himself emperor (era Xinglong or Longxing) and overran Ping, Luan, Rui and other prefectures; '
     'Muqali\'s campaign (seventh month of 1216) took Xingzhong and, after a siege of "over a month", his officer Gao Yi handed him over (Yuan shi ch. 119). The '
     'start month is unrecorded and the sources disagree on the years (1215–1216 or 1216–1217); he also went back to the Jin in 1216: about a year cannot be shown.',
     '张致愤其兄被诛，据锦州称帝（年号兴隆或龙兴），略平、滦、瑞等州；1216年七月木华黎来讨，克兴中府，围锦州“月余”，部将高益缚致出降（《元史》卷一百一十九）。'
     '起事之月失载，诸书年份不一（1215—1216或1216—1217年）；1216年又复降金：约一年无从证明。', Z + ';' + YS119),
    ('Hao Ding\'s Han (Shuntian)', '郝定之汉（顺天）', 1216, 1216, 'i3', JIN,
     SWEEP_EN + 'The Red Coat leader Hao Ding took Tai\'an, Teng, Yan and other Shandong prefectures and called himself Emperor of Great Han with the era Shuntian '
     '(1216) until Puxian Anzhen\'s army captured him the same year: months.',
     SWEEP_ZH + '红袄军首领郝定陷泰安、滕、兖等州，自称大汉皇帝，年号顺天（1216年），同年为仆散安贞之军所擒：数月。', ERA),
    ('Dongdan', '东丹', 926, 936, 'i2_t3', LIAO,
     'Abaoji made conquered Balhae the kingdom of Dongdan under his eldest son Yelü Bei (926); its court was moved south (928), the king fled to Later Tang (930) '
     'and it lingered as a name to 952 or 982: a kingdom created by the Liao with a ruler installed by them (I2 T3).',
     '阿保机灭渤海后以其地为东丹国，以长子耶律倍为王（926年）；928年南迁其民，930年耶律倍奔后唐，此后名存实亡，至952年或982年：辽所设之国，其君为辽所立（I2 T3）。', W),
    ('Mongol era name of 1147 (Aoluo bojilie)', '熬罗孛极烈之蒙古年号（1147年）', 1147, 1147, 'i4', KHAMAG,
     SWEEP_EN + 'Southern Song notes say a Mongol chief "Aoluo bojilie" proclaimed the era Tianxing (1147) after a peace with the Jin; the man is unidentified (perhaps '
     'Qabul or Qutula of the Khamag Mongol) and the report\'s authenticity is questioned: no reliable record (I4), and if real it falls within the Khamag Mongol.',
     SWEEP_ZH + '南宋笔记载蒙古首领“熬罗孛极烈”与金议和后改元天兴（1147年）；其人未详（或为合不勒、忽图剌），记载真伪存疑：无可靠记载（I4），若属实则在合木黑蒙古之内。', ERA),
    ('Taira no Masakado\'s "New Emperor"', '平将门之“新皇”', 939, 940, 'i3', HEIAN,
     'Taira no Masakado took the provincial offices of the Bandō, appointed governors and called himself "New Emperor" (shinnō, twelfth month of 939), and was '
     'killed by Fujiwara no Hidesato and Taira no Sadamori (fourteenth day of the second month of 940): about two months.',
     '平将门攻占坂东诸国国衙，任命国司，自称“新皇”（939年十二月），940年二月十四日为藤原秀乡、平贞盛所杀：约两个月。', W),
]
for en, zh, s, e, out, rel, ren, rzh, src in RECS:
    tail_en = I3_TAIL_EN if out == 'i3' else ''
    tail_zh = I3_TAIL_ZH if out == 'i3' else ''
    if set(src.split(';')) <= {'enwiki', 'zhwiki'} and 'only Wikipedia' not in ren:
        tail_en += ' Only Wikipedia was read for this record.'
        tail_zh += '此条只读维基百科。'
    X(name_en=en, name_zh=zh, start=s, end=e, outcome=out, related_polity_id=rel, reason_en=ren + tail_en, reason_zh=rzh + tail_zh, source=src)

d.save()
print('S113 new polities:', NEW, 'switches:', SW)
