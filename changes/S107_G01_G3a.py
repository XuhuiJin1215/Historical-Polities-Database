"""S107 — S3-G01-G3a: East Asia gap-filling 617–907 (first part): the Sui–Tang transition regimes, 616–628.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S107-G01-G3a.md. Template: changes/S106_G01_G2b.py.

G3 (S86 plan) was split by size (S88): G3a = the regimes of the Sui–Tang transition; G3b = Xueyantuo, the later Tang rebel
states (Li Xilie, Huang Chao, Zhu Ci), the Hebei and Dingnan circuits, the Yaonian Khitan, Kabhanda and Zhao before 907.

Rule applied throughout (S103 D3, S104): a governor or rebel leader in revolt is a polity from the year he proclaims a state
(a royal or imperial title, a ducal court with its own era, a state name), and from then only if he holds a defined territory for
about a year (I3). Nominal suzerainty (Sui's Luoyang court, Tang titles, Eastern Turkic khan titles) does not disqualify (I1).
Reference list: the regimes with era names in Li Chongzhi, Zhongguo lidai nianhao kao (2001), as tabulated in zhwiki 中国年号列表,
checked against the Jiu Tangshu biographies (ch. 53–56) and the Zizhi tongjian (ch. 182–190).

New polities (default switches): Wei (Li Mi), Qin (Xue Ju), Liang (Liang Shidu), Xia (Dou Jiande), Zheng (Wang Shichong),
Chu (Lin Shihong), Wu (Li Zitong), Yan (Gao Kaidao), Liang (Xiao Xian), Dingyang (Liu Wuzhou), Liang (Li Gui), Liang (Shen Faxing),
Handong (Liu Heita), Yongle (Guo Zihe), Lu (Xu Yuanlang), Wu (Wang Hua) = 16 (P01479 onwards).

Switches (recommendation first; see the report for the tests):
  D1 Shen Faxing's start: 'a' 618 (seized Piling and ten commanderies; Duke of Tianmen with his own court "by delegated authority")
     | 'b' 619 (King of Liang, era Yankang): the span is then about a year.
  D2 Du Fuwei, Luo Yi and Meng Haigong: 'a' i3 — autonomous holders who never proclaimed a state (governor titles from Sui and Tang;
     S103 D3) | 'b' defer to G3b, to be judged with the Hebei circuits.
  D3 Guo Zihe's Yongle (617–618, Yulin, about 16 months): 'a' add (I3 sets no minimum size) | 'b' i3.
  D4 Wang Hua's Wu (Shezhou, "king for over ten years", submitted 621): 'a' add from c. 617 | 'b' defer (start undatable).
  D5 Liu Heita: 'a' from 622 (King of Handong, era Tianzao) with the 621 rising as nominal start | 'b' from 621 (rising as
     Grand General and recovery of the Xia lands).

Run from the repo root:  python changes/S107_G01_G3a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S107_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S107')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
SUI, ETURK, TANG = 'P00262', 'P00263', 'P00266'
J53, J54, J55, J56, ZZ = 'jiutangshu53_ws', 'jiutangshu54_ws', 'jiutangshu55_ws', 'jiutangshu56_ws', 'zztj_s107_ws'

WS_NOTE = 'Read in full in the built-in browser on 2026-11-10 (the web fetch tool cannot reach zh.wikisource)'
for args in [
        (J53, 'Liu Xu et al., Jiu Tangshu (旧唐书), ch. 53, biography of Li Mi (李密), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/舊唐書/卷53',
         '2026-11-10', WS_NOTE),
        (J54, 'Liu Xu et al., Jiu Tangshu (旧唐书), ch. 54, biographies of Wang Shichong and Dou Jiande (王世充、窦建德), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/舊唐書/卷54', '2026-11-10', WS_NOTE),
        (J55, 'Liu Xu et al., Jiu Tangshu (旧唐书), ch. 55, biographies of Xue Ju, Li Gui, Liu Wuzhou, Gao Kaidao, Liu Heita and Xu Yuanlang, read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/舊唐書/卷55', '2026-11-10', WS_NOTE),
        (J56, 'Liu Xu et al., Jiu Tangshu (旧唐书), ch. 56, biographies of Xiao Xian, Du Fuwei, Fu Gongshi, Shen Faxing, Li Zitong, Zhu Can, Lin Shihong, Luo Yi, Liang Shidu and Li Zihe (Guo Zihe), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/舊唐書/卷56', '2026-11-10', WS_NOTE),
        (ZZ, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 182–190 (614–622), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/資治通鑑/卷183',
         '2026-11-10', WS_NOTE + '; searched in full for each regime: proclamations, era names, conquests')]:
    d.add_source(*args)

# ------------------------------------------------------------------ vocabulary: capitals
PLACES = [
    dict(id='place.luokou', en='Luokou', zh='洛口', modern_en='Gongyi', modern_zh='巩义', country='CHN',
         note_en='The walled city Li Mi built round the Xingluo granary (617), north-east of modern Gongyi; the point is that of Gongyi (approximate).',
         note_zh='李密于兴洛仓周围所筑之城（617年），在今巩义东北；坐标取巩义（近似）。', req='~Gongyi'),
    dict(id='place.jincheng_lanzhou', en='Jincheng (Lanzhou)', zh='金城（兰州）', modern_en='Lanzhou', modern_zh='兰州', country='CHN',
         note_en='Sui Jincheng commandery (Lanzhou), where Xue Ju rose and took the imperial title (617).', note_zh='隋金城郡（兰州），薛举起兵称帝之地（617年）。', req='Lanzhou'),
    dict(id='place.qinzhou_tianshui', en='Qinzhou (Tianshui)', zh='秦州（天水）', modern_en='Tianshui', modern_zh='天水', country='CHN',
         note_en='Xue Ju\'s capital after Xue Rengao took Qinzhou (617); the point is that of Tianshui (approximate).', note_zh='薛仁杲克秦州后薛举之都（617年）；坐标取天水（近似）。', req='~Tianshui'),
    dict(id='place.leshou', en='Leshou', zh='乐寿', modern_en='Xian County', modern_zh='献县', country='CHN',
         note_en='Dou Jiande\'s first capital, the "Jincheng Palace" (617–619); the point is that of Xian County (approximate).', note_zh='窦建德初都，号金城宫（617—619年）；坐标取献县（近似）。', req='~Xian County'),
    dict(id='place.mingzhou', en='Mingzhou', zh='洺州', modern_en='Yongnian District', modern_zh='永年区', country='CHN',
         note_en='Dou Jiande\'s capital from 619 (the "Wanchun Palace") and Liu Heita\'s (622–623); the point is that of Yongnian (approximate).',
         note_zh='窦建德619年起之都（号万春宫），刘黑闼亦都之（622—623年）；坐标取永年（近似）。', req='~Yongnian District'),
    dict(id='place.qianzhou', en='Qianzhou', zh='虔州', modern_en='Ganzhou', modern_zh='赣州', country='CHN',
         note_en='Lin Shihong\'s capital from 617; the point is that of Ganzhou (approximate).', note_zh='林士弘617年起之都；坐标取赣州（近似）。', req='~Ganzhou'),
    dict(id='place.yuyang_sui', en='Yuyang', zh='渔阳', modern_en='Jizhou District, Tianjin', modern_zh='天津蓟州区', country='CHN',
         note_en='Sui Yuyang commandery, Gao Kaidao\'s capital (618–624); the point is that of Jizhou (approximate).', note_zh='隋渔阳郡，高开道之都（618—624年）；坐标取蓟州（近似）。', req='~Jizhou District, Tianjin'),
    dict(id='place.baling', en='Baling', zh='巴陵', modern_en='Yueyang', modern_zh='岳阳', country='CHN',
         note_en='Yuezhou (Baling), where Xiao Xian proclaimed himself King of Liang (617), before the move to Jiangling (618).', note_zh='岳州（巴陵），萧铣自称梁王之地（617年），618年迁都江陵。', req='Yueyang'),
    dict(id='place.mayi', en='Mayi', zh='马邑', modern_en='Shuozhou', modern_zh='朔州', country='CHN',
         note_en='Sui Mayi commandery, Liu Wuzhou\'s base (617–620); the point is that of Shuozhou (approximate).', note_zh='隋马邑郡，刘武周之根据地（617—620年）；坐标取朔州（近似）。', req='~Shuozhou'),
    dict(id='place.piling', en='Piling', zh='毗陵', modern_en='Changzhou', modern_zh='常州', country='CHN',
         note_en='Sui Piling commandery, Shen Faxing\'s capital (618–620); the point is that of Changzhou (approximate).', note_zh='隋毗陵郡，沈法兴之都（618—620年）；坐标取常州（近似）。', req='~Changzhou'),
    dict(id='place.yulin_sui', en='Yulin', zh='榆林', modern_en='Jungar Banner', modern_zh='准格尔旗', country='CHN',
         note_en='Sui Yulin commandery on the northern loop of the Yellow River, held by Guo Zihe (617–618); the point is that of Jungar Banner (approximate).',
         note_zh='隋榆林郡，在黄河北曲，郭子和所据（617—618年）；坐标取准格尔旗（近似）。', req='~Jungar Banner'),
    dict(id='place.yanzhou_lu', en='Yanzhou', zh='兖州', modern_en='Yanzhou District', modern_zh='兖州区', country='CHN',
         note_en='Xu Yuanlang\'s base (Lu, 621–623); the point is that of Yanzhou (approximate).', note_zh='徐圆朗之根据地（鲁，621—623年）；坐标取兖州（近似）。', req='~Yanzhou District'),
    dict(id='place.shezhou', en='Shezhou', zh='歙州', modern_en='She County, Anhui', modern_zh='歙县', country='CHN',
         note_en='Wang Hua\'s seat; the point is that of She County (approximate).', note_zh='汪华之治所；坐标取歙县（近似）。', req='~She County, Anhui')]
for pl in PLACES:
    req = pl.pop('req')
    d.add_term('places', source='enwiki', **pl)
    d.request_wikidata('places', pl['id'], req)

# ------------------------------------------------------------------ helpers
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': 'A', **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king_wang', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role='monarch', title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def base_attrs(pid, s, e, src, gov='gov.mon.absolute', gov_en='', gov_zh='', eth_note=('', '')):
    """The attributes every transition regime shares (as Sui and Tang, S95–S96; the Xin–Han regimes, S104)."""
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src, nen=eth_note[0], nzh=eth_note[1])
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src=src, nen='Written administration of a Chinese-style court', nzh='汉式朝廷之书面行政')
    attr(pid, 'language', 'lang.middle_chinese', 'official', s, e, primary='false', src='enwiki')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, src=src, nen='The state rites of a Chinese-style court', nzh='汉式朝廷之国家祭祀')
    attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, cert='probable', src='enwiki')
    attr(pid, 'government_type', gov, '', s, e, src=src, nen=gov_en, nzh=gov_zh)
def M(sid, a, ay, am, asrc, p, py, nen, nzh, pm='estimate', psrc='enwiki', acert='disputed', pcert='disputed'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='enwiki')
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def short(s, e, en, zh, nen, nzh):
    return [P(s, e, en, zh, 'Short phase: the whole polity. ' + nen, '短阶段：政权全期。' + nzh)]

I3 = ('counted from the proclamation of a state (I3; S103 D3: a rebel or governor in revolt is a polity once he proclaims a state and holds territory)',
      '自建立政权起算（I3；S103 D3：起兵者或叛乱之地方官自立政权并据有领土，方为政权）')
TIER = ('Evidence tier A (I4 v1.24): first contemporary record {y} (Sui and Tang court records used by the Jiu Tangshu and the Zizhi tongjian).',
        '证据等级A（I4 v1.24）：最早同时代记载为{y}年（《旧唐书》《资治通鉴》所据隋唐朝廷记录）。')
def tier(y):
    return TIER[0].format(y=y), TIER[1].format(y=y)

# ================================================================== 1. Wei (Li Mi), 617–618
t_en, t_zh = tier(617)
WEI = newp('wei_limi', fields={'name_en': 'Wei', 'name_zh': '魏', 'qualifier_en': 'Li Mi', 'qualifier_zh': '李密', 'present_day_codes': 'CHN',
                               'founder_en': 'Li Mi', 'founder_zh': '李密'},
    spans=[{'start': '617', 'end': '618', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J53 + ';' + ZZ,
            'note_en': 'From Li Mi\'s enthronement as Duke of Wei at an altar south of Gong (second month of 617), after the Wagang leader Zhai Rang had '
                       'yielded the command to him; his documents ran in the name of "the Duke of Wei, Marshal of the Army", with an era of his own '
                       '(Yongping) and a court of chief clerks and generals (Jiu Tangshu ch. 53). ' + I3[0] + '. He held the Luokou (Xingluo) and Liyang '
                       'granaries and the land east of Luoyang; Dou Jiande, Zhu Can, Meng Haigong and Xu Yuanlang urged him to take the imperial title, '
                       'which he never did. He accepted Yang Tong\'s titles of Grand Commandant and Duke of Wei against Yuwen Huaji (sixth month of 618; '
                       'nominal, I1). Ends 618, when Wang Shichong routed him at Yanshi (ninth month), his officers gave up Luokou and he went over to Tang '
                       'with his remaining army (tenth month); he was killed early in 619 after breaking away again. ' + t_en,
            'note_zh': '自李密于巩南设坛即魏公位起（617年二月）：瓦岗首领翟让推之为主，其文书称“行军元帥魏公府”，自建年号（永平），置长史、将军（《旧唐书》卷五十三）。' +
                       I3[1] + '。据洛口（兴洛）、黎阳二仓及洛阳以东之地；窦建德、朱粲、孟海公、徐圆朗等劝进，密终未称帝。618年六月受杨侗太尉、魏国公之命以拒宇文化及'
                       '（名义，I1）。618年王世充破之于偃师（九月），洛口守将降世充，密率余众归唐（十月）而止；619年初复叛被杀。' + t_zh}],
    phases=short(617, 618, 'Li Mi as Duke of Wei', '李密魏公时期',
                 'From Li Mi\'s enthronement as Duke of Wei (617): the granaries of Luokou and Liyang, the siege of Luoyang and the war with Yuwen Huaji, until the defeat at Yanshi (618).',
                 '自李密即魏公位（617年）起：据洛口、黎阳二仓，围洛阳，拒宇文化及，至偃师之败（618年）。'),
    src='enwiki;' + J53, reason='S86 C084')
d.add_name(WEI, 'historiographic', 'Wagang Army', '瓦岗军', source='zhwiki', note_en='The rebel army of Wagang under Zhai Rang and Li Mi', note_zh='翟让、李密之瓦岗义军')
attr(WEI, 'capital', 'place.luokou', 'seat', 617, 618, src=J53, nen='The walled city round the Xingluo granary; from early 618 Li Mi lived at Jinyong (Luoyang)', nzh='兴洛仓城；618年初起李密居金墉城（洛阳）')
base_attrs(WEI, 617, 618, J53, gov_en='A duke with his own era and a marshal\'s court of chief clerks and generals', gov_zh='自建年号之公，置行军元帥府长史、将军')
add(WEI, 'Li Mi', '李密', 617, 618, title='title.duke', alt_en='Duke of Wei', alt_zh='魏公', src='enwiki;' + J53,
    nen='Strategist of Yang Xuangan (613); enthroned as Duke of Wei (617); went over to Tang after Yanshi (618) and was killed early in 619',
    nzh='杨玄感之谋主（613年）；617年即魏公位；偃师败后归唐（618年），619年初被杀')
d.add_relation(WEI, SUI, 'vassal_of', start=618, end=618, certainty='certain', source=J53, note_en='Nominal: accepted Yang Tong\'s titles against Yuwen Huaji', note_zh='名义上：受杨侗之命以拒宇文化及')
d.add_relation(WEI, SUI, 'merged_into', start=618, source=J53 + ';' + J54, note_en='Its lands passed to Wang Shichong, regent of Yang Tong\'s court, after Yanshi', note_zh='偃师之败后其地归杨侗朝廷之摄政王世充')

# ================================================================== 2. Qin (Xue Ju), 617–618
t_en, t_zh = tier(617)
QIN = newp('qin_xueju', fields={'name_en': 'Qin', 'name_zh': '秦', 'qualifier_en': 'Xue Ju', 'qualifier_zh': '薛举', 'present_day_codes': 'CHN',
                               'founder_en': 'Xue Ju', 'founder_zh': '薛举', 'enwiki': 'Xue Ju'},
    spans=[{'start': '617', 'end': '618', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J55 + ';' + ZZ,
            'note_en': 'From Xue Ju\'s seizure of Jincheng (fourth month of 617), where he called himself Hegemonic King of Western Qin with the era Qinxing '
                       '(Jiu Tangshu ch. 55). ' + I3[0] + '. He took all of Longxi within days ("130,000 men"), proclaimed himself emperor at Lanzhou '
                       '(seventh month) and moved to Qinzhou; he routed Li Shimin\'s army at Qianshuiyuan (618). Ends 618, when his son Xue Rengao, '
                       'emperor for three months, surrendered at Zhezhi to Li Shimin after the second battle of Qianshuiyuan (eleventh month) and was '
                       'executed at Chang\'an. ' + t_en,
            'note_zh': '自薛举劫金城郡起（617年四月），自称西秦霸王，建元秦兴（《旧唐书》卷五十五）。' + I3[1] + '。数日间尽有陇西之地（“众至十三万”），七月僭号于'
                       '兰州，旋迁都秦州；618年败李世民于浅水原。618年其子薛仁杲（在位三月）于浅水原再战后在折墌城降于李世民（十一月），押至长安处斩而止。' + t_zh}],
    phases=short(617, 618, 'Western Qin of Xue Ju and Xue Rengao', '薛举、薛仁杲西秦',
                 'From Xue Ju\'s rising at Jincheng (617): the conquest of Longxi, the imperial title and the victory over Tang at Qianshuiyuan, until Xue Rengao\'s surrender (618).',
                 '自薛举起兵金城（617年）起：取陇西，称帝，浅水原败唐，至薛仁杲降（618年）。'),
    src='enwiki;' + J55, reason='S86 C085')
d.add_name(QIN, 'alternative', 'Western Qin', '西秦', source=J55, note_en='"Hegemonic King of Western Qin" (西秦霸王), Xue Ju\'s first title', note_zh='薛举初号西秦霸王')
attr(QIN, 'capital', 'place.jincheng_lanzhou', 'seat', 617, 617, primary='false', src=J55, nen='Lanzhou, where he took the imperial title', nzh='兰州，僭号之地')
attr(QIN, 'capital', 'place.qinzhou_tianshui', 'seat', 617, 618, src=J55, nen='Moved here after Xue Rengao took Qinzhou', nzh='仁杲克秦州后迁都于此')
base_attrs(QIN, 617, 618, J55, gov_en='Emperors with an empress, ancestral temples and princes of the blood', gov_zh='称帝，立皇后，置宗庙，封诸子为王')
add(QIN, 'Xue Ju', '薛举', 617, 618, title='title.emperor', alt_en='Emperor Wu', alt_zh='武皇帝', src='enwiki;' + J55,
    nen='Hegemonic King of Western Qin (617), emperor from the seventh month of 617; died of illness (618)', nzh='617年称西秦霸王，七月称帝；618年病死')
add(QIN, 'Xue Rengao', '薛仁杲', 618, 618, title='title.emperor', alt_en='Xue Renguo', alt_zh='薛仁果', src='enwiki;' + J55,
    nen='Son of Xue Ju; emperor for three months; surrendered to Li Shimin and was executed (618)', nzh='薛举长子；在位三月；降李世民后被斩（618年）')
d.add_relation(QIN, TANG, 'merged_into', start=618, source=J55, note_en='Xue Rengao surrendered to Li Shimin; Longxi taken by Tang', note_zh='薛仁杲降李世民；陇西归唐')

# ================================================================== 3. Liang (Liang Shidu), 617–628
t_en, t_zh = tier(617)
LSD = newp('liang_shidu', fields={'name_en': 'Liang', 'name_zh': '梁', 'qualifier_en': 'Liang Shidu', 'qualifier_zh': '梁师都', 'present_day_codes': 'CHN',
                                 'founder_en': 'Liang Shidu', 'founder_zh': '梁师都', 'enwiki': 'Liang Shidu'},
    spans=[{'start': '617', 'end': '628', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J56 + ';' + ZZ,
            'note_en': 'From Liang Shidu\'s rising at Shuofang (second month of 617; Zizhi tongjian ch. 183), when he killed the commandery assistant and '
                       'called himself Grand Chancellor; after taking Diaoyin, Honghua and Yan\'an he took the imperial title as Emperor of Liang with the '
                       'era Yonglong (617 in the Zizhi tongjian; an epitaph dates Yonglong 2 to 619, so 618 by that count). ' + I3[0] + '. Shibi Khan gave '
                       'him a wolf-head standard and the title Dadu Bilge Khan, and he brought the Turks into the Ordos (nominal suzerainty, I1). Tang '
                       'took his eastern city (c. 621) and his generals deserted, but Turkic support kept him for over a decade. Ends 628, when his '
                       'cousin Liang Luoren killed him and surrendered Shuofang to Chai Shao (fourth month of Zhenguan 2; Jiu Tangshu ch. 56), the last '
                       'of the transition regimes. ' + t_en,
            'note_zh': '自梁师都据朔方郡起兵起（617年二月；《资治通鉴》卷一百八十三），杀郡丞，自称大丞相；略定雕阴、弘化、延安等郡后即皇帝位，国号梁，'
                       '建元永隆（《通鉴》作617年；墓志称永隆二年岁在己卯，即以618年为元年）。' + I3[1] + '。始毕可汗遗以狼头纛，号为大度毗伽可汗，师都引突厥'
                       '居河南之地（名义宗主，I1）。唐拔其东城（约621年），诸将相继来降，然恃突厥支撑十余年。628年（贞观二年四月）其从父弟梁洛仁斩之，以朔方降柴绍而止'
                       '（《旧唐书》卷五十六），为隋末群雄之最后者。' + t_zh}],
    phases=short(617, 628, 'Liang under Liang Shidu', '梁师都之梁',
                 'From the rising at Shuofang (617): the imperial title, the Turkic alliance and the raids on Tang, until Liang Shidu\'s murder and the surrender of Shuofang (628).',
                 '自朔方起兵（617年）起：称帝，结援突厥，寇唐，至梁师都被杀、朔方降唐（628年）。'),
    src='enwiki;' + J56, reason='S86 C086')
attr(LSD, 'capital', 'place.tongwan', 'seat', 617, 628, src=J56, nen='Shuofang (Xiazhou), the old Tongwan city', nzh='朔方（夏州），即统万城')
base_attrs(LSD, 617, 628, J56, gov_en='An emperor with ministers, backed by the Eastern Turks', gov_zh='称帝置百官，依附东突厥')
add(LSD, 'Liang Shidu', '梁师都', 617, 628, title='title.emperor', alt_en='Dadu Bilge Khan', alt_zh='大度毗伽可汗', src='enwiki;' + J56,
    nen='Sui wolf-soaring commandant of Shuofang; emperor of Liang (617); killed by his cousin Liang Luoren (628)', nzh='隋鹰扬郎将；617年称帝；628年为从父弟梁洛仁所杀')
d.add_relation(LSD, ETURK, 'vassal_of', start=617, end=628, certainty='certain', source=J56 + ';' + ZZ, note_en='Nominal: a wolf-head standard and a khan\'s title from Shibi Khan; Turkic troops in his defence', note_zh='名义上：始毕可汗遗以狼头纛并赐可汗号；突厥出兵救援')
d.add_relation(LSD, TANG, 'merged_into', start=628, source=J56, note_en='Liang Luoren surrendered Shuofang; made Xiazhou', note_zh='梁洛仁以朔方降；以其地为夏州')

# ================================================================== 4. Xia (Dou Jiande), 617–621
t_en, t_zh = tier(617)
XIA = newp('xia_dou', fields={'name_en': 'Xia', 'name_zh': '夏', 'qualifier_en': 'Dou Jiande', 'qualifier_zh': '窦建德', 'present_day_codes': 'CHN',
                             'founder_en': 'Dou Jiande', 'founder_zh': '窦建德', 'enwiki': 'Dou Jiande'},
    spans=[{'start': '617', 'end': '621', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J54 + ';' + ZZ,
            'note_en': 'From Dou Jiande\'s proclamation as King of Changle at an altar at Leshou (first month of 617), with the era Dingchou and his own officials '
                       '(Jiu Tangshu ch. 54). ' + I3[0] + '. He destroyed Xue Shixiong\'s army at Qilijing (617), took Hejian and most of Hebei, named his '
                       'state Xia at the winter solstice of 618 (era Wufeng), destroyed Yuwen Huaji at Liaocheng (619) and moved his capital to Mingzhou. '
                       'He sent envoys to Yang Tong until Wang Shichong deposed him (nominal, I1) and kept up ties with the Eastern Turks. Ends 621, when '
                       'Li Shimin defeated and captured him at Hulao (fifth month) and his ministers surrendered the land and the eight seals; he was '
                       'executed at Chang\'an. His general Liu Heita rose in the same lands (621) and is a separate polity (Handong). ' + t_en,
            'note_zh': '自窦建德于河间乐寿设坛自称长乐王起（617年正月），年号丁丑，署置官属（《旧唐书》卷五十四）。' + I3[1] + '。617年破薛世雄于七里井，取河间及河北'
                       '大部，618年冬至改年五凤，称夏国，619年破宇文化及于聊城，迁都洺州。曾遣使朝越王杨侗，至王世充废侗乃绝（名义，I1），并依倚突厥。621年李世民'
                       '破之于虎牢而擒之（五月），其臣以山东之地及八玺降而止；建德于长安被斩。其将刘黑闼同年复起于其地，另为一政权（汉东）。' + t_zh}],
    phases=short(617, 621, 'Changle and Xia under Dou Jiande', '窦建德长乐、夏国',
                 'From the proclamation as King of Changle (617): the conquest of Hebei, the name Xia (618), the defeat of Yuwen Huaji (619), until the capture at Hulao (621).',
                 '自称长乐王（617年）起：取河北，号夏（618年），破宇文化及（619年），至虎牢被擒（621年）。'),
    src='enwiki;' + J54, reason='S86 C087')
d.add_name(XIA, 'alternative', 'Changle', '长乐', start=617, end=618, source=J54, note_en='Dou Jiande\'s first title, King of Changle', note_zh='窦建德初号长乐王')
attr(XIA, 'capital', 'place.leshou', 'seat', 617, 619, primary='false', src=J54, nen='The Jincheng Palace at Leshou', nzh='乐寿金城宫')
attr(XIA, 'capital', 'place.mingzhou', 'seat', 619, 621, src=J54, nen='The Wanchun Palace at Mingzhou', nzh='洺州万春宫')
base_attrs(XIA, 617, 621, J54, gov_en='A king with a Chinese-style court of ministers, many of them former Sui officials (Pei Ju)', gov_zh='自置朝官之王，多用隋旧官（裴矩等）')
add(XIA, 'Dou Jiande', '窦建德', 617, 621, alt_en='King of Xia', alt_zh='夏王', src='enwiki;' + J54,
    nen='King of Changle (617), King of Xia (618); captured at Hulao and executed at Chang\'an (621)', nzh='617年称长乐王，618年称夏王；621年虎牢被擒，斩于长安')
d.add_relation(XIA, SUI, 'vassal_of', start=618, end=619, certainty='probable', source=J54, note_en='Nominal: envoys to Yang Tong at Luoyang', note_zh='名义上：遣使朝越王杨侗于洛阳')
d.add_relation(XIA, TANG, 'merged_into', start=621, source=J54, note_en='Its ministers surrendered Shandong and the seals after Hulao', note_zh='虎牢之败后其臣以山东之地及玺降')

# ================================================================== 5. Zheng (Wang Shichong), 619–621
t_en, t_zh = tier(619)
ZHENG = newp('zheng_wang', fields={'name_en': 'Zheng', 'name_zh': '郑', 'qualifier_en': 'Wang Shichong', 'qualifier_zh': '王世充', 'present_day_codes': 'CHN',
                                  'founder_en': 'Wang Shichong', 'founder_zh': '王世充', 'enwiki': 'Wang Shichong'},
    spans=[{'start': '619', 'end': '621', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J54 + ';' + ZZ,
            'note_en': 'From Wang Shichong\'s accession as emperor at Luoyang after a forged abdication of Yang Tong (fourth month of 619), with the era Kaiming '
                       'and the state name Zheng (Jiu Tangshu ch. 54). ' + I3[0] + '. He had ruled Yang Tong\'s court as regent since the seventh month of 618 '
                       'and taken Li Mi\'s lands; Sui counts to 619 (S95 D1), so his regency belongs to Sui. He held Henan from Luoyang to Xuzhou. Ends 621, '
                       'when Li Shimin, after besieging Luoyang from 620 and capturing Dou Jiande at Hulao, received his surrender (fifth month); he was '
                       'killed on his way into exile by Dugu Xiude. ' + t_en,
            'note_zh': '自王世充矫杨侗诏禅位，于洛阳即皇帝位起（619年四月），建元开明，国号郑（《旧唐书》卷五十四）。' + I3[1] + '。618年七月起已以摄政专杨侗之朝，'
                       '并取李密之地；隋至619年止（S95 D1），故其摄政期属隋。据河南自洛阳至徐州。620年李世民围洛阳，621年于虎牢擒窦建德后受其降（五月）而止；'
                       '世充于流徙途中为独孤修德所杀。' + t_zh}],
    phases=short(619, 621, 'Zheng under Wang Shichong', '王世充郑国',
                 'From Wang Shichong\'s accession (619): harsh rule in a starving Luoyang, the Tang siege (620) and the appeal to Dou Jiande, until the surrender (621).',
                 '自王世充即位（619年）起：严刑治饥困之洛阳，唐军围城（620年），求救于窦建德，至出降（621年）。'),
    src='enwiki;' + J54, reason='S86 C088')
attr(ZHENG, 'capital', 'place.luoyang_luoyang', 'seat', 619, 621, src=J54)
base_attrs(ZHENG, 619, 621, J54, gov_en='An emperor with princes of his house commanding the cities', gov_zh='称帝，封宗室为王，分镇诸城',
           eth_note=('Wang Shichong\'s family was of Western Regions (Hu) descent, surnamed Zhi, and had taken the name Wang', '王世充本姓支，西域胡人，冒姓王氏'))
add(ZHENG, 'Wang Shichong', '王世充', 619, 621, title='title.emperor', src='enwiki;' + J54,
    nen='Sui general and regent of Yang Tong (618); emperor of Zheng (619); surrendered to Li Shimin and was murdered on the way to exile (621)', nzh='隋将，618年为杨侗摄政；619年称帝；621年降李世民，徙蜀途中被杀')
d.add_relation(ZHENG, TANG, 'merged_into', start=621, source=J54, note_en='Surrendered to Li Shimin after Hulao', note_zh='虎牢之后降李世民')

# ================================================================== 6. Chu (Lin Shihong), 616–622
t_en, t_zh = tier(616)
CHU = newp('chu_lin', fields={'name_en': 'Chu', 'name_zh': '楚', 'qualifier_en': 'Lin Shihong', 'qualifier_zh': '林士弘', 'present_day_codes': 'CHN',
                             'founder_en': 'Cao Shiqi', 'founder_zh': '操师乞', 'enwiki': 'Lin Shihong'},
    spans=[{'start': '616', 'end': '622', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + J56 + ';' + ZZ,
            'note_en': 'From Cao Shiqi\'s proclamation as King of Yuanxing with the era Shixing and his capture of Yuzhang (616; Zizhi tongjian ch. 183). '
                       + I3[0] + '. Cao was killed fighting the Sui censor Liu Ziyi; his general Lin Shihong destroyed Liu\'s army on Lake Pengli and '
                       'proclaimed himself emperor of Chu (era Taiping; twelfth month of 616 in the Zizhi tongjian, 617 in the Jiu Tangshu, ch. 56), moved '
                       'to Qianzhou and held the land from Jiujiang to Panyu. Zhang Shan\'an and Xiao Xian took Yuzhang from him (617–618) and Feng Ang '
                       'turned to Xiao Xian. Ends 622: Tang won over Xun and Chao, his brother Lin Yaoshi was destroyed before Xunzhou, and Lin Shihong fled '
                       'to the caves of Ancheng and died; his followers scattered. One polity from Cao to Lin: the same army and court, with the state name '
                       'proclaimed under Lin. ' + t_en,
            'note_zh': '自操师乞自称元兴王、建元始兴并攻陷豫章郡起（616年；《资治通鉴》卷一百八十三）。' + I3[1] + '。操师乞与隋治书侍御史刘子翊战死，其大将林士弘破子翊于'
                       '彭蠡湖，自称皇帝，国号楚，建元太平（《通鉴》作616年十二月，《旧唐书》卷五十六作617年），徙据虔州，北至九江，南洎番禺。张善安、萧铣先后夺其豫章'
                       '（617—618年），冯盎转附萧铣。622年唐招降循、潮二州，其弟林药师兵败于循州，士弘遁保安成山洞而死，部众溃散而止。自操至林为同一政权：同一军队与'
                       '朝廷，国号立于林士弘时。' + t_zh}],
    phases=short(616, 622, 'Chu under Cao Shiqi and Lin Shihong', '操师乞、林士弘之楚',
                 'From Cao Shiqi\'s capture of Yuzhang (616): Lin Shihong\'s empire from Jiujiang to Panyu, its losses to Xiao Xian and Zhang Shan\'an, until his death (622).',
                 '自操师乞陷豫章（616年）起：林士弘据九江至番禺，为萧铣、张善安所削，至其死（622年）。'),
    src='enwiki;' + J56, reason='S86 C089')
attr(CHU, 'capital', 'place.qianzhou', 'seat', 617, 622, src=J56, nen='Yuzhang (Nanchang) until 617; then Qianzhou, later Nankang and Yugan', nzh='617年前在豫章（南昌）；其后虔州，又迁南康、余干')
base_attrs(CHU, 616, 622, J56, gov_en='An emperor with a Minister of Works and princes of his house', gov_zh='称帝，置司空，封宗室为王')
add(CHU, 'Cao Shiqi', '操师乞', 616, 617, sp='', ep='', alt_en='King of Yuanxing', alt_zh='元兴王', src='zhwiki;' + J56 + ';' + ZZ,
    nen='Took Yuzhang (616); killed by an arrow fighting Liu Ziyi', nzh='616年陷豫章；与刘子翊战，中流矢死')
add(CHU, 'Lin Shihong', '林士弘', 617, 622, title='title.emperor', src='enwiki;' + J56 + ';' + ZZ,
    nen='Emperor of Chu (era Taiping); fled to the caves of Ancheng and died (622)', nzh='称楚帝，建元太平；遁保安成山洞而死（622年）')
d.add_relation(CHU, TANG, 'merged_into', start=622, source=J56, note_en='His prefectures submitted to Tang one by one', note_zh='其州县相继降唐')

# ================================================================== 7. Wu (Li Zitong), 619–621
t_en, t_zh = tier(619)
WULZ = newp('wu_lizitong', fields={'name_en': 'Wu', 'name_zh': '吴', 'qualifier_en': 'Li Zitong', 'qualifier_zh': '李子通', 'present_day_codes': 'CHN',
                                  'founder_en': 'Li Zitong', 'founder_zh': '李子通', 'enwiki': 'Li Zitong'},
    spans=[{'start': '619', 'end': '621', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J56 + ';' + ZZ,
            'note_en': 'From Li Zitong\'s capture of Jiangdu from Chen Leng and his accession as emperor of Wu with the era Mingzheng (ninth month of 619; '
                       'Jiu Tangshu ch. 56). ' + I3[0] + '. Driven from Jiangdu by Fu Gongshi (620), he crossed the Yangtze, destroyed Shen Faxing at Wu '
                       'commandery and ruled from Yuhang the land from Lake Tai to Kuaiji and Xuancheng. Ends 621, when Du Fuwei\'s general Wang Xiongdan '
                       'defeated him at Dusongling and Hangzhou and he surrendered (eleventh month); he was killed in 622 trying to escape from Chang\'an. '
                       'Nominal start: c. 616 (a rebel general at Hailing, "calling himself general"). ' + t_en,
            'note_zh': '自李子通攻陷江都、逐陈棱，即皇帝位，国号吴，建元明政起（619年九月；《旧唐书》卷五十六）。' + I3[1] + '。620年为辅公祏所败，弃江都，渡江于吴郡'
                       '破沈法兴，都余杭，北自太湖，南至会稽，西距宣城。621年杜伏威将王雄诞败之于独松岭及杭州，子通穷蹙请降（十一月）而止；622年自长安亡归，被获伏诛。'
                       '名义起始：约616年（据海陵，“自称将军”）。' + t_zh}],
    phases=short(619, 621, 'Wu under Li Zitong', '李子通之吴',
                 'From the capture of Jiangdu (619): the war with Du Fuwei and Shen Faxing and the move to Yuhang (620), until the surrender to Wang Xiongdan (621).',
                 '自攻陷江都（619年）起：与杜伏威、沈法兴交战，迁都余杭（620年），至降于王雄诞（621年）。'),
    src='enwiki;' + J56, reason='S86 C090')
attr(WULZ, 'capital', 'place.jiangdu', 'seat', 619, 620, primary='false', src=J56)
attr(WULZ, 'capital', 'place.hangzhou', 'seat', 620, 621, src=J56, nen='Yuhang', nzh='余杭')
base_attrs(WULZ, 619, 621, J56, gov_en='An emperor with ministers, among them Shen Faxing\'s former officials (Li Baiyao)', gov_zh='称帝置百官，用沈法兴旧僚（李百药等）')
add(WULZ, 'Li Zitong', '李子通', 619, 621, title='title.emperor', src='enwiki;' + J56,
    nen='Emperor of Wu (619); surrendered (621); killed after fleeing Chang\'an (622)', nzh='619年称帝；621年降；622年自长安亡归被杀')
d.add_relation(WULZ, TANG, 'merged_into', start=621, source=J56, note_en='Taken by Du Fuwei in Tang\'s name', note_zh='杜伏威以唐之名取之')

# ================================================================== 8. Yan (Gao Kaidao), 618–624
t_en, t_zh = tier(618)
YAN = newp('yan_gao', fields={'name_en': 'Yan', 'name_zh': '燕', 'qualifier_en': 'Gao Kaidao', 'qualifier_zh': '高开道', 'present_day_codes': 'CHN',
                             'founder_en': 'Gao Kaidao', 'founder_zh': '高开道', 'enwiki': 'Gao Kaidao'},
    spans=[{'start': '618', 'end': '624', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J55 + ';' + ZZ,
            'note_en': 'From Gao Kaidao\'s proclamation as King of Yan at Yuyang with the era Shixing (618), after Li Jing abandoned Beiping (Jiu Tangshu ch. 55). '
                       + I3[0] + '. For some months he served the Buddhist monk-emperor Gao Tancheng as King of Qi, then killed him and took his army (618–619). '
                       'He submitted to Tang (620) and was named Prince of Beiping with the surname Li, but kept his army and broke away in 621, seizing Luo '
                       'Yi\'s grain convoy and "reviving the state of Yan" (the Tang tie was nominal, I1); he raided Hebei with the Eastern Turks. Ends 624, '
                       'when his general Zhang Jinshu turned his guards against him and he killed himself (second month); the land became Guizhou. ' + t_en,
            'note_zh': '自高开道于渔阳自立为燕王、建元始兴起（618年；李景弃北平后）（《旧唐书》卷五十五）。' + I3[1] + '。数月间受僧人高昙晟所封齐王，旋袭杀昙晟，并其众'
                       '（618—619年）。620年降唐，封北平郡王，赐姓李，然拥兵如故，621年留罗艺之粟车，“复称燕国”（唐之关系为名义，I1），引突厥寇河北。624年其将张金树'
                       '袭其义儿，开道自杀（二月）而止；以其地为妫州。' + t_zh}],
    phases=short(618, 624, 'Yan under Gao Kaidao', '高开道之燕',
                 'From the proclamation at Yuyang (618): the episode of Gao Tancheng, the brief submission to Tang (620–621) and the raids with the Turks, until Gao Kaidao\'s suicide (624).',
                 '自渔阳自立（618年）起：高昙晟之事，短暂降唐（620—621年），引突厥入寇，至高开道自杀（624年）。'),
    src='enwiki;' + J55, reason='S86 C091')
attr(YAN, 'capital', 'place.yuyang_sui', 'seat', 618, 624, src=J55)
base_attrs(YAN, 618, 624, J55, gov_en='A king with an era name and a full set of officials (620)', gov_zh='建元并署置百官之王（620年）')
add(YAN, 'Gao Kaidao', '高开道', 618, 624, alt_en='Li Kaidao', alt_zh='李开道', src='enwiki;' + J55,
    nen='King of Yan (618); Tang Prince of Beiping (620); broke away (621); killed himself during his general\'s coup (624)', nzh='618年称燕王；620年受唐封北平郡王；621年复叛；624年部将作乱，自杀')
d.add_relation(YAN, TANG, 'vassal_of', start=620, end=621, certainty='certain', source=J55, note_en='Nominal: Prince of Beiping and Weizhou area commander, with his own army', note_zh='名义上：北平郡王、蔚州总管，拥兵自如')
d.add_relation(YAN, TANG, 'merged_into', start=624, source=J55, note_en='Zhang Jinshu surrendered the land, made Guizhou', note_zh='张金树以其地降，置妫州')
d.set_crosswalk(YAN, 'Gao Kaidao', relation='same', wikidata='Q712564', note_en='Cliopatria 623–625 (ours 618–624)', note_zh='Cliopatria为623—625年（本库618—624年）', source='cliopatria')

# ================================================================== 9. Liang (Xiao Xian), 617–621
t_en, t_zh = tier(617)
LXX = newp('liang_xiao', fields={'name_en': 'Liang', 'name_zh': '梁', 'qualifier_en': 'Xiao Xian', 'qualifier_zh': '萧铣', 'present_day_codes': 'CHN;VNM',
                                'founder_en': 'Xiao Xian', 'founder_zh': '萧铣', 'enwiki': 'Xiao Xian'},
    spans=[{'start': '617', 'end': '621', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J56 + ';' + ZZ,
            'note_en': 'From Xiao Xian\'s proclamation as Duke, then King, of Liang at Baling with the era Fengming (tenth month of 617), when the officers of '
                       'Yuezhou chose the great-grandson of Emperor Xuan of Western Liang as their lord (Jiu Tangshu ch. 56). ' + I3[0] + '. He took the '
                       'imperial title (618), moved to Jiangling and ruled from the Three Gorges to Jiaozhi and from the Han River to Lingnan, "400,000 '
                       'men". His purges of his generals (Dong Jingzhen, Zhang Xiu) weakened him. Ends 621, when Li Xiaogong and Li Jing came down the '
                       'Yangtze and he surrendered Jiangling (tenth month) days before his relief armies arrived; he was beheaded at Chang\'an. The Liang '
                       'title revived his family\'s Western Liang (555–587), a separate polity ended by Sui. ' + t_en,
            'note_zh': '自萧铣于巴陵自称梁公，旋称梁王、建元凤鸣起（617年十月）：岳州校尉等推西梁宣帝曾孙为主（《旧唐书》卷五十六）。' + I3[1] + '。618年称帝，迁都江陵，'
                       '东至三峡，南尽交址，北拒汉川，“胜兵四十余万”。诛戮诸将（董景珍、张绣），兵势日弱。621年李孝恭、李靖沿江而下，铣于救兵将至之前以江陵出降（十月）而止；'
                       '斩于长安。梁号承其家之西梁（555—587年），后者另为一政权，为隋所灭。' + t_zh}],
    phases=short(617, 621, 'Liang under Xiao Xian', '萧铣之梁',
                 'From the proclamation at Baling (617): the imperial title and the move to Jiangling (618), rule from the Gorges to Jiaozhi, until the surrender of Jiangling (621).',
                 '自巴陵起事（617年）起：称帝并迁都江陵（618年），据三峡至交址，至江陵出降（621年）。'),
    src='enwiki;' + J56, reason='S86 C092')
attr(LXX, 'capital', 'place.baling', 'seat', 617, 618, primary='false', src=J56)
attr(LXX, 'capital', 'place.jiangling', 'seat', 618, 621, src=J56)
base_attrs(LXX, 617, 621, J56, gov_en='An emperor ruling "entirely after the Liang precedent", with princes and governors-general', gov_zh='称帝，“一准梁故事”，封诸王，置总管')
add(LXX, 'Xiao Xian', '萧铣', 617, 621, title='title.emperor', src='enwiki;' + J56,
    nen='Duke, then King, of Liang (617); emperor (618); surrendered Jiangling and was executed (621)', nzh='617年称梁公、梁王；618年称帝；621年出降，被斩')
d.add_relation(LXX, TANG, 'merged_into', start=621, source=J56, note_en='Surrendered to Li Xiaogong and Li Jing', note_zh='降于李孝恭、李靖')

# ================================================================== 10. Dingyang (Liu Wuzhou), 617–620
t_en, t_zh = tier(617)
DY = newp('dingyang', fields={'name_en': 'Dingyang', 'name_zh': '定杨', 'qualifier_en': 'Liu Wuzhou', 'qualifier_zh': '刘武周', 'present_day_codes': 'CHN',
                             'founder_en': 'Liu Wuzhou', 'founder_zh': '刘武周', 'enwiki': 'Liu Wuzhou'},
    spans=[{'start': '617', 'end': '620', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J55 + ';' + ZZ,
            'note_en': 'From Liu Wuzhou\'s proclamation as emperor with the era Tianxing (617), after he killed the Administrator Wang Rengong at Mayi (second '
                       'month), took Yanmen, Loufan and Dingxiang and was named Dingyang Khan by Shibi Khan with a wolf-head standard (Jiu Tangshu ch. 55). '
                       + I3[0] + '; his first title, Administrator, was a governor\'s (nominal start 617, second month). The Turkic title was nominal '
                       'suzerainty (I1). With Song Jingang he took Taiyuan and most of Shanxi (619). Ends 620, when Li Shimin defeated Song Jingang at '
                       'Queshugu and Jiexiu (fourth month) and Liu fled to the Turks, who later killed him. Nominally continued until 627: his minister Yuan '
                       'Junzhang held Shuozhou and Heng\'an as a Turkic "Grand Branch Department" with a Turkic shad over his troops (I2 T2), until he '
                       'submitted to Tang. The state name is not given in the Tang histories; zhwiki gives "Great Han". ' + t_en,
            'note_zh': '自刘武周僭称皇帝、建元天兴起（617年）：先于马邑杀太守王仁恭（二月），取雁门、楼烦、定襄，始毕可汗立为定杨可汗，遗以狼头纛（《旧唐书》卷五十五）。' +
                       I3[1] + '；其初号太守，属地方官（名义起始617年二月）。突厥之号为名义宗主（I1）。619年与宋金刚取太原及山西大部。620年李世民破宋金刚于雀鼠谷、介州'
                       '（四月），武周北奔突厥，后为突厥所杀而止。名义上延续至627年：其内史令苑君璋以突厥大行台据朔州、恒安，突厥郁射设督兵（I2 T2），至降唐。唐史不载国号；'
                       '中文维基作“大汉”。' + t_zh}],
    phases=short(617, 620, 'Dingyang under Liu Wuzhou', '刘武周定杨',
                 'From the imperial title at Mayi (617): Turkic patronage, the conquest of Taiyuan and most of Shanxi (619), until the defeat by Li Shimin and the flight to the Turks (620).',
                 '自马邑称帝（617年）起：受突厥册立，取太原及山西大部（619年），至为李世民所败、北奔突厥（620年）。'),
    src='enwiki;' + J55, reason='S86 C093')
d.add_name(DY, 'alternative', 'Han', '汉', source='zhwiki', note_en='State name given by zhwiki ("Great Han", 大汉); not in the Jiu Tangshu or the Zizhi tongjian', note_zh='中文维基所载国号（大汉）；《旧唐书》《资治通鉴》不载')
attr(DY, 'capital', 'place.mayi', 'seat', 617, 620, src=J55)
base_attrs(DY, 617, 620, J55, gov_en='An emperor and Turkic-named khan with an empress, ministers and a Prince of Song (Song Jingang)', gov_zh='称帝并受突厥可汗号，立皇后，置仆射、内史令，封宋金刚为宋王')
add(DY, 'Liu Wuzhou', '刘武周', 617, 620, title='title.emperor', alt_en='Dingyang Khan', alt_zh='定杨可汗', src='enwiki;' + J55,
    nen='Emperor and Dingyang Khan (617); fled to the Turks (620) and was killed by them', nzh='617年称帝、定杨可汗；620年北奔突厥，为突厥所杀')
d.add_relation(DY, ETURK, 'vassal_of', start=617, end=620, certainty='certain', source=J55 + ';' + ZZ, note_en='Nominal: Dingyang Khan, with a wolf-head standard from Shibi Khan', note_zh='名义上：始毕可汗立为定杨可汗，遗以狼头纛')
d.add_relation(DY, TANG, 'merged_into', start=620, source=J55, note_en='Li Shimin recovered Bingzhou and Liu\'s lands', note_zh='李世民尽复并州故地')

# ================================================================== 11. Liang (Li Gui), 617–619
t_en, t_zh = tier(617)
LLG = newp('liang_ligui', fields={'name_en': 'Liang', 'name_zh': '凉', 'qualifier_en': 'Li Gui', 'qualifier_zh': '李轨', 'present_day_codes': 'CHN',
                                 'founder_en': 'Li Gui', 'founder_zh': '李轨'},
    spans=[{'start': '617', 'end': '619', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J55 + ';' + ZZ,
            'note_en': 'From Li Gui\'s seizure of Wuwei and his proclamation as Great King of Liang of Hexi with the era Anle (seventh month of 617 in the Sui '
                       'shu and an epitaph of Anle 1; the Zizhi tongjian dates the era to 618; Jiu Tangshu ch. 55). ' + I3[0] + '. He defeated Xue Ju\'s army '
                       'at Changsong, took Zhangye, Dunhuang, Xiping and Fuhan, "all five commanderies of Hexi", and took the imperial title (winter of '
                       '618). He styled himself to Tang "Emperor of Great Liang, the emperor\'s cousin" but refused a Tang office (619). Ends 619, when An '
                       'Xinggui and An Xiuren raised the Hu of Liangzhou against him and handed him to Tang (fifth month); he was executed. ' + t_en,
            'note_zh': '自李轨据武威、自称河西大凉王、建元安乐起（617年七月，据《隋书》及刘和墓志“安乐元年岁次丁丑”；《通鉴》作618年改元；《旧唐书》卷五十五）。' + I3[1] +
                       '。破薛举之兵于昌松，攻陷张掖、敦煌、西平、枹罕，“尽有河西五郡之地”，618年冬僭称尊号。619年上表唐称“皇从弟大凉皇帝臣轨”而不受官。619年安兴贵、'
                       '安修仁引诸胡众起兵执之以闻（五月）而止；轨伏诛。' + t_zh}],
    phases=short(617, 619, 'Great Liang of Hexi under Li Gui', '李轨河西大凉',
                 'From the rising at Wuwei (617): the five commanderies of Hexi and the imperial title (618), until the Hu rising of the An brothers and Li Gui\'s capture (619).',
                 '自武威起兵（617年）起：尽有河西五郡，僭称尊号（618年），至安氏兄弟引诸胡起兵执轨（619年）。'),
    src='enwiki;' + J55, reason='S86 C094')
d.add_name(LLG, 'alternative', 'Great Liang', '大凉', source=J55, note_en='"Great King of Liang of Hexi", then "Emperor of Great Liang"', note_zh='河西大凉王，后称大凉皇帝')
attr(LLG, 'capital', 'place.guzang', 'seat', 617, 619, src=J55, nen='Liangzhou (Wuwei)', nzh='凉州（武威）')
base_attrs(LLG, 617, 619, J55, gov_en='A king, then an emperor, with officials on the Kaihuang model', gov_zh='先称王后称帝，署置官属并拟开皇故事')
attr(LLG, 'ethnic_group', 'eth.sogdian', 'major', 617, 619, primary='false', cert='probable', src=J55,
     nen='The Hu of Liangzhou under the An family (An Xiuren, minister of revenue), whose rising ended the state', nzh='安氏所领凉州诸胡（户部尚书安修仁），其起兵终结此国')
add(LLG, 'Li Gui', '李轨', 617, 619, title='title.emperor', src='enwiki;' + J55,
    nen='Great King of Liang of Hexi (617); emperor (618); captured by An Xinggui and executed (619)', nzh='617年称河西大凉王；618年称帝；619年为安兴贵所执，伏诛')
d.add_relation(LLG, TANG, 'merged_into', start=619, source=J55, note_en='An Xinggui handed Li Gui and Hexi to Tang', note_zh='安兴贵执李轨，以河西归唐')

# ================================================================== 12. Liang (Shen Faxing), 618/619–620 (D1)
S1 = SW['D1'] == 'a'
SF_START = 618 if S1 else 619
t_en, t_zh = tier(618)
SFX = newp('liang_shen', fields={'name_en': 'Liang', 'name_zh': '梁', 'qualifier_en': 'Shen Faxing', 'qualifier_zh': '沈法兴', 'present_day_codes': 'CHN',
                                'founder_en': 'Shen Faxing', 'founder_zh': '沈法兴', 'enwiki': 'Shen Faxing'},
    spans=[{'start': str(SF_START), 'end': '620', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + J56 + ';' + ZZ,
            'note_en': (('From Shen Faxing\'s seizure of Piling (618), after he rose at Dongyang in the name of avenging Emperor Yang and took Yuhang and '
                         'Danyang: he made himself Governor-General of Jiangnan, then, writing to Yang Tong, Grand Marshal and Duke of Tianmen, and "by '
                         'delegated authority set up the hundred officials" over more than ten commanderies (Jiu Tangshu ch. 56) (S107 D1 a: a court of '
                         'his own under a nominal Sui title, as Li Mi\'s ducal court; I1). He took the title King of Liang with the era Yankang (619). ')
                        if S1 else
                        ('From Shen Faxing\'s proclamation as King of Liang at Piling with the era Yankang (ninth month of 619; Zizhi tongjian ch. 187) '
                         '(S107 D1 b). Nominal start: 618, when he rose at Dongyang, took Piling and more than ten commanderies and set up officials as Duke '
                         'of Tianmen under Yang Tong. ')) +
                       I3[0] + '. Ends 620, when Li Zitong crossed the Yangtze, took Jingkou and Piling and then routed him at Wu commandery; Shen drowned '
                       'himself in the river on his way to Kuaiji (Jiu Tangshu ch. 56: "rose in Yining 2, destroyed in Wude 3"). ' + t_en,
            'note_zh': (('自沈法兴据毗陵起（618年）：以讨宇文化及为名起兵东阳，下余杭、丹阳，自署江南道总管，复上表杨侗，自称大司马、录尚书事、天门公，“承制置百官”，'
                         '据江表十余郡（《旧唐书》卷五十六）（S107 D1 a：以名义隋号自建朝廷，同李密之魏公府；I1）。619年称梁王，建元延康。')
                        if S1 else
                        ('自沈法兴于毗陵称梁王、建元延康起（619年九月；《资治通鉴》卷一百八十七）（S107 D1 b）。名义起始：618年（起兵东阳，据毗陵等江表十余郡，'
                         '以天门公之号受杨侗之命，置百官）。')) +
                       I3[1] + '。620年李子通渡江取京口、毗陵，又破之于吴郡，法兴欲投会稽，中途赴江溺死而止（《旧唐书》卷五十六：“以义宁二年起兵，至武德三年而灭”）。' + t_zh}],
    phases=short(SF_START, 620, 'Liang under Shen Faxing', '沈法兴之梁',
                 'From the seizure of Piling (618): rule over the commanderies south of the Yangtze, the title King of Liang (619), until the defeat by Li Zitong and Shen\'s death (620).'
                 if S1 else 'From the proclamation as King of Liang (619): the war with Li Zitong and Du Fuwei, until Shen\'s defeat and death (620).',
                 '自据毗陵（618年）起：统江表诸郡，称梁王（619年），至为李子通所败而死（620年）。' if S1 else '自称梁王（619年）起：与李子通、杜伏威交战，至败死（620年）。'),
    src='enwiki;' + J56, reason='S86 C095 (S107 D1 ' + SW['D1'] + ')')
attr(SFX, 'capital', 'place.piling', 'seat', SF_START, 620, src=J56)
base_attrs(SFX, SF_START, 620, J56, gov_en='A duke, then a king, with a full court on the Chen model and harsh punishments', gov_zh='先为公后称王，置百官，颇依陈氏故事，专尚威刑')
add(SFX, 'Shen Faxing', '沈法兴', SF_START, 620, src='enwiki;' + J56, alt_en='Duke of Tianmen', alt_zh='天门公',
    nen='Sui Administrator of Wuxing; Duke of Tianmen (618); King of Liang (619); drowned himself after his defeat (620)', nzh='隋吴兴太守；618年为天门公；619年称梁王；620年败后赴江死')
if S1:
    d.add_relation(SFX, SUI, 'vassal_of', start=618, end=619, certainty='certain', source=J56, note_en='Nominal: titles requested from Yang Tong', note_zh='名义上：上表杨侗受官号')

# ================================================================== 13. Handong (Liu Heita), 621/622–623 (D5)
H5 = SW['D5'] == 'a'
HD_START = 622 if H5 else 621
t_en, t_zh = tier(HD_START)
HD = newp('handong', fields={'name_en': 'Handong', 'name_zh': '汉东', 'qualifier_en': 'Liu Heita', 'qualifier_zh': '刘黑闼', 'present_day_codes': 'CHN',
                            'founder_en': 'Liu Heita', 'founder_zh': '刘黑闼', 'enwiki': 'Liu Heita'},
    spans=[{'start': str(HD_START), 'end': '623', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J55 + ';' + ZZ,
            'note_en': (('From Liu Heita\'s proclamation as King of Handong at Xiangzhou with the era Tianzao (first month of 622), with Dou Jiande\'s ministers '
                         'restored to their posts and his capital at Mingzhou (Jiu Tangshu ch. 55) (S107 D5 a). Nominal start: 621 (seventh month), when '
                         'Dou\'s officers raised him at Zhangnan and, as Grand General, he recovered all Dou\'s lands in half a year. ')
                        if H5 else
                        ('From the rising at Zhangnan, where Dou Jiande\'s officers made Liu Heita Grand General (seventh month of 621); within half a year he '
                         'recovered all Dou\'s lands, and he took the title King of Handong with the era Tianzao (622; Jiu Tangshu ch. 55) (S107 D5 b). ')) +
                       I3[0] + '. Li Shimin broke him on the Ming River (third month of 622) and he fled to the Turks, but he returned with Turkic troops in the '
                       'sixth month and retook Hebei within ten days (an interruption of under a year, ignored, §3.3). Ends 623, when Li Jiancheng defeated '
                       'him at Guantao (second month) and his own prefect Zhuge Dewei seized him at Raoyang; he was beheaded at Mingzhou. Not a restoration '
                       'of Xia: a new ruler and title, with Dou\'s court revived (§3.1). ' + t_en,
            'note_zh': (('自刘黑闼于相州僭称汉东王、建元天造起（622年正月），复建德时文武本位，都洺州（《旧唐书》卷五十五）（S107 D5 a）。名义起始：621年七月'
                         '（建德故将推之于漳南起兵，自称大将军，半岁悉复建德故地）。')
                        if H5 else
                        ('自漳南起兵、建德故将推刘黑闼为大将军起（621年七月）：半岁悉复建德故地，622年称汉东王，建元天造（《旧唐书》卷五十五）（S107 D5 b）。')) +
                       I3[1] + '。622年三月李世民破之于洺水，黑闼奔突厥；六月借突厥兵复来，旬日间尽复河北（中断不足一年，不计，§3.3）。623年李建成破之于馆陶（二月），'
                       '其饶州刺史诸葛德威于饶阳执之，斩于洺州而止。非夏之复国：君主与称号皆新，仅复建德之朝（§3.1）。' + t_zh}],
    phases=short(HD_START, 623, 'Handong under Liu Heita', '刘黑闼汉东',
                 'From the proclamation as King of Handong (622): Dou Jiande\'s court revived at Mingzhou, defeat on the Ming River and return with the Turks, until Liu\'s capture (623).'
                 if H5 else 'From the rising at Zhangnan (621): the recovery of Dou Jiande\'s lands, the title King of Handong (622), until Liu\'s capture (623).',
                 '自称汉东王（622年）起：复建德之朝于洺州，洺水之败，借突厥兵复来，至被执（623年）。' if H5 else '自漳南起兵（621年）起：尽复建德故地，称汉东王（622年），至被执（623年）。'),
    src='enwiki;' + J55, reason='S86 C096 (S107 D5 ' + SW['D5'] + ')')
attr(HD, 'capital', 'place.mingzhou', 'seat', HD_START, 623, src=J55)
base_attrs(HD, HD_START, 623, J55, gov_en='A king who restored Dou Jiande\'s ministers and laws', gov_zh='复建德文武本位，其设法行政皆师建德之王')
add(HD, 'Liu Heita', '刘黑闼', HD_START, 623, src='enwiki;' + J55, alt_en='King of Handong', alt_zh='汉东王',
    nen='Dou Jiande\'s general; rose in 621; King of Handong (622); seized by Zhuge Dewei and beheaded (623)', nzh='窦建德之将；621年起兵；622年称汉东王；623年为诸葛德威所执，被斩')
d.add_relation(HD, ETURK, 'vassal_of', start=622, end=623, certainty='probable', source=J55, note_en='Nominal: Turkic troops under Illig Khan\'s officers fought for him', note_zh='名义上：颉利可汗遣兵随之')
d.add_relation(HD, TANG, 'merged_into', start=623, source=J55, note_en='Shandong recovered by Li Jiancheng', note_zh='李建成平山东')

# ================================================================== 14. Yongle (Guo Zihe), 617–618 (D3)
GZ = None
if SW['D3'] == 'a':
    GZ = newp('yongle', fields={'name_en': 'Yongle', 'name_zh': '永乐', 'qualifier_en': 'Guo Zihe', 'qualifier_zh': '郭子和', 'present_day_codes': 'CHN',
                               'founder_en': 'Guo Zihe', 'founder_zh': '郭子和', 'enwiki': 'Guo Zihe'},
        spans=[{'start': '617', 'end': '618', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J56 + ';' + ZZ,
                'note_en': 'From Guo Zihe\'s seizure of Yulin, where he killed the commandery assistant, called himself King of Yongle and changed the era to '
                           'Zhengping (or Chouping) (third month of 617; Jiu Tangshu ch. 56, Zizhi tongjian ch. 183). ' + I3[0] + '; I3 sets no minimum size '
                           '(S107 D3 a). He had over 2,000 horsemen, sent sons as hostages to Liang Shidu and the Turks, and declined Shibi Khan\'s title '
                           '"Pingyang Son of Heaven", taking that of a shad instead (nominal, I1). Ends 618, when he submitted to Tang (seventh month) and became '
                           'Governor of Yulin, later area commander of Yunzhou. ' + tier(617)[0],
                'note_zh': '自郭子和据榆林起（617年三月）：杀郡丞，自称永乐王，改元正平（或作丑平）（《旧唐书》卷五十六、《资治通鉴》卷一百八十三）。' + I3[1] +
                           '；I3不设最小规模（S107 D3 a）。有骑二千余，遣子为质于梁师都及突厥，辞始毕“平杨天子”之号，受屋利设之号（名义，I1）。618年遣使降唐（七月），'
                           '授榆林郡守，后为云州总管而止。' + tier(617)[1]}],
        phases=short(617, 618, 'Yongle under Guo Zihe', '郭子和永乐',
                     'From the seizure of Yulin (617): a small kingdom between Liang Shidu and the Turks, until the submission to Tang (618).',
                     '自据榆林（617年）起：介于梁师都与突厥间之小国，至降唐（618年）。'),
        src='enwiki;' + J56, reason='S107 sweep (era-name list; Jiu Tangshu ch. 56), D3 a')
    attr(GZ, 'capital', 'place.yulin_sui', 'seat', 617, 618, src=J56)
    base_attrs(GZ, 617, 618, J56, gov='gov.mon', gov_en='A king with his father as Grand Duke and his nephews as ministers', gov_zh='自称王，尊父为太公，以弟子为尚书令、仆射')
    add(GZ, 'Guo Zihe', '郭子和', 617, 618, alt_en='Li Zihe', alt_zh='李子和', src='enwiki;' + J56,
        nen='Exiled guardsman; King of Yongle (617); submitted to Tang (618), surnamed Li (622); died 664', nzh='隋左翊卫，坐事徙榆林；617年称永乐王；618年降唐，622年赐姓李；664年卒')
    d.add_relation(GZ, ETURK, 'vassal_of', start=617, end=618, certainty='certain', source=J56, note_en='Nominal: hostages to Shibi Khan and the title of shad', note_zh='名义上：送子为质于始毕可汗，受屋利设之号')
    d.add_relation(GZ, TANG, 'merged_into', start=618, source=J56 + ';' + ZZ, note_en='Submitted; Governor of Yulin', note_zh='降唐，授榆林郡守')
else:
    X(name_en='Yongle (Guo Zihe)', name_zh='永乐（郭子和）', start=617, end=618, outcome='i3', related_polity_id=TANG, source='enwiki;' + J56 + ';' + ZZ,
      reason_en='King of Yongle at Yulin for about sixteen months with some 2,000 horsemen, between Liang Shidu and the Turks; judged too slight a territorial state (S107 D3 b)',
      reason_zh='据榆林称永乐王约十六月，有骑二千余，介于梁师都与突厥之间；判为领土国家不足（S107 D3 b）')

# ================================================================== 15. Lu (Xu Yuanlang), 621–623
t_en, t_zh = tier(621)
LU = newp('lu_xu', fields={'name_en': 'Lu', 'name_zh': '鲁', 'qualifier_en': 'Xu Yuanlang', 'qualifier_zh': '徐圆朗', 'present_day_codes': 'CHN',
                          'founder_en': 'Xu Yuanlang', 'founder_zh': '徐圆朗', 'enwiki': 'Xu Yuanlang'},
    spans=[{'start': '621', 'end': '623', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J55 + ';' + ZZ,
            'note_en': 'From Xu Yuanlang\'s proclamation as King of Lu (ninth month of 621; Zizhi tongjian ch. 189), when he seized the Tang envoy Sheng Yanshi '
                       'and joined Liu Heita, who made him Marshal of the Grand Branch Department; the strongmen of eight prefectures (Yan, Yun, Chen, Qi, '
                       'Yi, Luo, Cao, Dai) killed their officials to join him (Jiu Tangshu ch. 55). ' + I3[0] + '. Ends 623, when Li Shimin and then Li '
                       'Shentong and Li Shiji besieged him; he fled by night and was killed by country people (second month). Nominal start: c. 617, when as a '
                       'rebel chief he held Donghai to Dongping with 20,000 men, nominally under Li Mi, Wang Shichong, Dou Jiande and Tang in turn (S103 D3: '
                       'no state proclaimed before 621). ' + t_en,
            'note_zh': '自徐圆朗自称鲁王起（621年九月；《资治通鉴》卷一百八十九）：执唐使盛彦师以应刘黑闼，黑闼以为大行台元帅；兖、郓、陈、杞、伊、洛、曹、戴等八州豪猾皆杀'
                       '长吏以应之（《旧唐书》卷五十五）。' + I3[1] + '。623年李世民、李神通、李世勣相继攻之，圆朗弃城夜遁，为野人所杀（二月）而止。名义起始：约617年（为群盗'
                       '据琅邪以西至东平，胜兵二万余，先后附于李密、王世充、窦建德与唐；S103 D3：621年前未建政权）。' + t_zh}],
    phases=short(621, 623, 'Lu under Xu Yuanlang', '徐圆朗之鲁',
                 'From the proclamation as King of Lu (621): alliance with Liu Heita over eight prefectures of Shandong and Henan, until the flight and death of Xu (623).',
                 '自称鲁王（621年）起：与刘黑闼连兵，据山东、河南八州，至徐圆朗夜遁被杀（623年）。'),
    src='enwiki;' + J55, reason='S107 sweep (Jiu Tangshu ch. 55, Zizhi tongjian ch. 189)')
attr(LU, 'capital', 'place.yanzhou_lu', 'seat', 621, 623, src=J55)
base_attrs(LU, 621, 623, J55, gov='gov.mon', gov_en='A king allied with Handong, holding eight prefectures through local strongmen', gov_zh='与汉东连兵之王，借地方豪强据八州')
add(LU, 'Xu Yuanlang', '徐圆朗', 621, 623, src='enwiki;' + J55, nen='Rebel chief of Yanzhou; Tang Duke of Lu (621); King of Lu (621); killed in flight (623)', nzh='兖州群盗；621年受唐封鲁郡公，旋自称鲁王；623年遁走被杀')
d.add_relation(LU, HD, 'vassal_of', start=622 if H5 else 621, end=623, certainty='probable', source=J55, note_en='Nominal: Marshal of Liu Heita\'s Grand Branch Department', note_zh='名义上：刘黑闼之大行台元帅')
d.add_relation(LU, TANG, 'merged_into', start=623, source=J55, note_en='Its land pacified by Tang', note_zh='其地悉平')

# ================================================================== 16. Wu (Wang Hua), c. 617–621 (D4)
WH = None
if SW['D4'] == 'a':
    WH = newp('wu_wanghua', fields={'name_en': 'Wu', 'name_zh': '吴', 'qualifier_en': 'Wang Hua', 'qualifier_zh': '汪华', 'present_day_codes': 'CHN',
                                   'founder_en': 'Wang Hua', 'founder_zh': '汪华'},
        spans=[{'start': '617', 'end': '621', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'zhwiki;' + J56 + ';' + ZZ,
                'note_en': 'From Wang Hua\'s rising late in the Sui: "the bandit chief of Shezhou, Wang Hua, held Yi, She and other prefectures, five in all, '
                           'with 10,000 men, and called himself King of Wu" (Zizhi tongjian ch. 189); "he held his commandery and was king for over ten years" '
                           '(Jiu Tangshu ch. 56). ' + I3[0] + '; the year of the proclamation is not recorded, so the start is set c. 617, when the Sui order '
                           'broke down in the south (S107 D4 a; "over ten years" would put it earlier, which the histories do not support). Ends 621, when '
                           'Du Fuwei\'s general Wang Xiongdan trapped his army outside the Xin\'an cave pass and Wang Hua surrendered (ninth month); Tang made '
                           'him area commander of Shezhou. Evidence tier A (I4 v1.24): first contemporary record 621 (Tang court records used by the Zizhi '
                           'tongjian), borderline: the start is known only from the retrospective "over ten years".',
                'note_zh': '自汪华隋末起事起：“隋末，歙州贼帅汪华据黟、歙等五州，有众一万，自称吴王”（《资治通鉴》卷一百八十九）；“据本郡称王十余年”（《旧唐书》卷五十六）。' +
                           I3[1] + '；称王之年不载，故起始定为约617年，即隋在江南统治瓦解之时（S107 D4 a；“十余年”则更早，史无佐证）。621年杜伏威将王雄诞伏兵断其新安洞口，'
                           '汪华窘迫请降（九月）而止；唐以为歙州总管。证据等级A（I4 v1.24）：最早同时代记载为621年（《资治通鉴》所据唐朝廷记录），属边缘：起始仅见于“十余年”之追述。'}],
        phases=short(617, 621, 'Wu under Wang Hua', '汪华之吴',
                     'From Wang Hua\'s rising in Shezhou (c. 617): a mountain kingdom of five or six prefectures in southern Anhui and western Zhejiang, until the surrender to Wang Xiongdan (621).',
                     '自汪华起事歙州（约617年）起：据皖南、浙西五六州之山地小国，至降于王雄诞（621年）。'),
        src='zhwiki;' + ZZ, reason='S107 sweep (Zizhi tongjian ch. 189), D4 a')
    attr(WH, 'capital', 'place.shezhou', 'seat', 617, 621, src=ZZ, sp='circa')
    base_attrs(WH, 617, 621, ZZ, gov='gov.mon', gov_en='A local king over the prefectures of the Huangshan hills', gov_zh='据黄山山区诸州之地方王')
    add(WH, 'Wang Hua', '汪华', 617, 621, sp='circa', src='zhwiki;' + ZZ + ';' + J56, nen='King of Wu; surrendered (621); Tang area commander of six prefectures and Duke of Yue; died 649; later worshipped in Huizhou',
        nzh='称吴王；621年降；唐授六州总管、越国公；649年卒；后为徽州所祀')
    d.add_relation(WH, TANG, 'merged_into', start=621, source=ZZ, note_en='Surrendered to Wang Xiongdan; made area commander of Shezhou', note_zh='降于王雄诞；拜歙州总管')
else:
    X(name_en='Wu (Wang Hua)', name_zh='吴（汪华）', start=617, start_precision='circa', end=621, outcome='defer', related_polity_id=TANG, source='zhwiki;' + ZZ + ';' + J56,
      reason_en='King of Wu over five prefectures around Shezhou until 621; the year of the proclamation is not recorded (S107 D4 b); to be revisited at the Stage 3 close',
      reason_zh='据歙州等五州称吴王至621年；称王之年不载（S107 D4 b）；待第三阶段收尾复核')

# ================================================================== 17. exclusions (standards §2a)
X(name_en='Xu (Yuwen Huaji)', name_zh='许（宇文化及）', start=618, end=619, outcome='i3', related_polity_id=SUI, source='enwiki;' + J54 + ';' + ZZ,
  reason_en='After the Jiangdu coup (third month of 618) Yuwen Huaji led the Xiaoguo army north as regent of the puppet Yang Hao, then poisoned him and called '
            'himself emperor of Xu with the era Tianshou (ninth month of 618) until Dou Jiande took Liaocheng (second month of 619): an army on the march '
            'that held towns (Wei county, Liaocheng) only briefly, and an imperial title of five months. Screening C097',
  reason_zh='江都之变后（618年三月）宇文化及挟傀儡杨浩率骁果北归，旋鸩杀杨浩，自称许帝，建元天寿（618年九月），至窦建德攻陷聊城（619年二月）：行进中之军队，仅短暂据魏县、聊城，'
            '帝号五月。筛选C097')
X(name_en='Song (Fu Gongshi)', name_zh='宋（辅公祏）', start=623, end=624, outcome='i3', related_polity_id=TANG, source='enwiki;' + J56 + ';' + ZZ,
  reason_en='Du Fuwei\'s deputy rose at Danyang while Du was at Chang\'an and called himself emperor of Song (era Tianming, eighth month of 623) until Li '
            'Xiaogong took Danyang (third month of 624): about seven months. Screening C098',
  reason_zh='杜伏威入朝时其长史辅公祏据丹阳反，自称宋帝，建元天明（623年八月），至李孝恭克丹阳（624年三月）：约七月。筛选C098')
X(name_en='Chu (Zhu Can)', name_zh='楚（朱粲）', start=618, end=619, outcome='i3', related_polity_id=SUI, source='enwiki;' + J56 + ';' + ZZ,
  reason_en='The "Kedahan bandits" roamed Jingmian and Shannan from 615; Zhu Can called himself King Jialuolou, then emperor of Chu at Guanjun (era Changda, '
            '618) before going over to Tang and then to Wang Shichong (619). "He moved without fixed abode, burning what he left": no defined territory '
            '(Jiu Tangshu ch. 56). Screening C099',
  reason_zh='“可达寒贼”615年起转掠荆沔、山南；朱粲自称迦楼罗王，618年僭称楚帝于冠军（建元昌达），旋降唐，复奔王世充（619年）。“迁徙无常，去辄焚余赀”：无确定领土'
            '（《旧唐书》卷五十六）。筛选C099')
X(name_en='Qi (Gao Tancheng)', name_zh='齐（高昙晟）', start=618, end=619, outcome='i3', related_polity_id=TANG, source='zhwiki;' + J55 + ';' + ZZ,
  reason_en='The monk Gao Tancheng of Huairong called himself "Emperor of the Great Vehicle" (era Falun, twelfth month of 618) and made Gao Kaidao his King of '
            'Qi; Gao Kaidao killed him a few months later and took his followers (now part of Yan (Gao Kaidao)). Screening C100 (dated 616–617 in S86, '
            'corrected)',
  reason_zh='怀戎僧人高昙晟自称大乘皇帝（618年十二月建元法轮），封高开道为齐王；数月后为开道所袭杀，并其众（今属燕（高开道））。筛选C100（S86作616—617年，今更正）')
X(name_en='Tongsheng (Cao Wuche)', name_zh='通圣（曹武彻）', start=617, end=617, outcome='i3', related_polity_id=SUI, source='zhwiki;' + ZZ,
  reason_en='Cao Wuche raided Lingnan and used the era Tongsheng for one month (twelfth month of 617; Li Chongzhi); he failed to take Shi\'an and held no '
            'recorded territory (Zizhi tongjian ch. 185)',
  reason_zh='曹武彻寇岭南，用通圣年号一月（617年十二月；李崇智）；攻始安不克，无可考之领土（《资治通鉴》卷一百八十五）')
X(name_en='Baiwu (Xiang Haiming)', name_zh='白乌（向海明）', start=613, end=613, outcome='i3', related_polity_id=SUI, source='zhwiki;' + ZZ,
  reason_en='The Fufeng monk who called himself the Maitreya and emperor (era Baiwu, twelfth month of 613) and was crushed by Yang Yichen within a month '
            '(Zizhi tongjian ch. 182)',
  reason_zh='扶风沙门自称弥勒出世，自称皇帝，改元白乌（613年十二月），月内为杨义臣所破（《资治通鉴》卷一百八十二）')
X(name_en='Dashi (Liu Jialun)', name_zh='大世（刘迦论）', start=614, end=614, outcome='i3', related_polity_id=SUI, source='zhwiki;' + ZZ,
  reason_en='The Yan\'an rebel who called himself "Imperial King" (era Dashi, fifth month of 614) with the Jihu; Qutu Tong killed him the same year '
            '(Zizhi tongjian ch. 182)',
  reason_zh='延安贼帅自称皇王，建元大世（614年五月），与稽胡相表里；同年为屈突通所斩（《资治通鉴》卷一百八十二）')
X(name_en='Yan (Wang Xuba)', name_zh='燕（王须拔）', start=615, end=616, outcome='i3', related_polity_id=SUI, source='zhwiki;' + J54 + ';' + ZZ,
  reason_en='The Shanggu bandit chief "King Mantian" with the state name Yan (615) roamed Yan and Zhao and was killed by an arrow raiding Youzhou: a raiding '
            'army without a defined territory (Zizhi tongjian ch. 182; Jiu Tangshu ch. 54)',
  reason_zh='上谷贼帅自称漫天王，国号燕（615年），南寇燕、赵，掠幽州中流矢死：无确定领土之流动军队（《资治通鉴》卷一百八十二；《旧唐书》卷五十四）')
X(name_en='Wei (Wei Daoer)', name_zh='魏（魏刀儿）', start=615, end=618, outcome='i3', related_polity_id=SUI, source='zhwiki;' + J54,
  reason_en='Wang Xuba\'s lieutenant, "Lishan Fei", held Shenze with 100,000 followers and is said to have called himself emperor of Wei (zhwiki; the date is '
            'not recorded) until Dou Jiande seized him (618): a bandit host whose state, if proclaimed, cannot be dated or shown to have held territory for '
            'a year (Jiu Tangshu ch. 54)',
  reason_zh='王须拔之亚将“历山飞”据深泽，有徒十万，传称魏帝（中文维基；年份不载），至窦建德袭破之（618年）：群盗之众，即使曾称帝，亦无从系年或证明据地一年（《旧唐书》卷五十四）')
D2_EN = ('an autonomous holder who never proclaimed a state: {why} (I3; S103 D3, S107 D2 a)', 'deferred to G3b, to be judged with the Hebei circuits: {why} (S107 D2 b)')
D2_ZH = ('未建政权之割据者：{why}（I3；S103 D3，S107 D2 a）', '暂缓至G3b，与河朔诸镇同判：{why}（S107 D2 b）')
k = 0 if SW['D2'] == 'a' else 1
for en, zh, s, e, why_en, why_zh, src in [
        ('Du Fuwei', '杜伏威', 616, 622,
         'from Liyang and then Danyang he held the land between the Huai and the Yangtze as "Governor-General", took Yang Tong\'s title Prince of Chu (618) and '
         'Tang\'s Prince of Wu (619), and went to Chang\'an in 622',
         '据历阳、丹阳，以“总管”统江淮之间，受杨侗楚王之封（618年）及唐吴王之封（619年），622年入朝长安', J56 + ';' + ZZ),
        ('Luo Yi', '罗艺', 617, 620,
         'a Sui general who called himself "Area Commander of Youzhou" (617), mourned Emperor Yang and submitted to Tang as Prince of Yan (620)',
         '隋将，自称幽州总管（617年），为炀帝发丧，620年降唐，封燕王', J56 + ';' + ZZ),
        ('Meng Haigong', '孟海公', 613, 620,
         'a bandit chief who held Zhouqiao, Caozhou and Daizhou with 30,000 men from 613 and sent memorials to Li Mi; the title "King of Songyi" (618) is given '
         'only by zhwiki, not by the histories; Dou Jiande took Zhouqiao (620–621)',
         '群盗，613年起据周桥，有曹、戴二州，众三万，曾奉表于李密；“宋义王”之号（618年）仅见中文维基，史不载；窦建德克周桥（620—621年）', ZZ + ';' + J54)]:
    X(name_en=en, name_zh=zh, start=s, end=e, outcome='i3' if k == 0 else 'defer', related_polity_id=TANG, source='enwiki;zhwiki;' + src,
      reason_en=('Not a polity: ' if k == 0 else 'Deferred: ') + D2_EN[k].format(why=why_en),
      reason_zh=('非政权：' if k == 0 else '暂缓：') + D2_ZH[k].format(why=why_zh))

# ================================================================== 18. events (§4a)
E351 = 'E00351'   # Wang Shichong's usurpation (S95): marks the end of Sui and the start of Zheng
d.link_event(E351, ZHENG, 'party', marks='start', note_en='Wang Shichong took the throne as emperor of Zheng', note_zh='王世充即皇帝位，国号郑', source=J54)
ev('Battle of Qilijing', '七里井之战', 'evt.battle', 617, 617, [(XIA, 'party'), (SUI, 'party')],
   'Dou Jiande ambushed and destroyed Xue Shixiong\'s army of 30,000 south of Hejian in fog, opening Hebei to him.',
   '窦建德于河间南界设伏，乘雾大破薛世雄三万之众，河北郡县多下。', src='zhwiki;' + J54)
ev('Battle of Tongshan', '童山之战', 'evt.battle', 618, 618, [(WEI, 'party')],
   'Li Mi defeated Yuwen Huaji\'s Xiaoguo army near Liyang, but lost his best troops; Yuwen withdrew north to Wei county.',
   '李密于黎阳附近大破宇文化及之骁果，然精兵良马多战死；化及北走魏县。', src='enwiki;' + J53 + ';' + ZZ)
ev('Battle of Yanshi', '偃师之战', 'evt.battle', 618, 618, [(WEI, 'affected', 'end'), (SUI, 'party')],
   'Wang Shichong, for Yang Tong\'s court, surprised and routed Li Mi at Yanshi; Luokou was surrendered and Li Mi went over to Tang.',
   '王世充代杨侗朝廷于偃师袭破李密；洛口降，李密归唐。', src='enwiki;' + J53 + ';' + J54)
ev('Battle of Qianshuiyuan', '浅水原之战', 'evt.battle', 618, 618, [(QIN, 'affected', 'end'), (TANG, 'party')],
   'Xue Ju first routed Liu Wenjing\'s Tang army here; in the second battle Li Shimin destroyed Zong Luohou and Xue Rengao surrendered at Zhezhi.',
   '薛举先于此败刘文静所部唐军；再战李世民破宗罗睺，薛仁杲于折墌城出降。', src='enwiki;' + J55)
ev('Battle of Liaocheng', '聊城之战', 'evt.siege', 619, 619, [(XIA, 'party')],
   'Dou Jiande stormed Liaocheng with siege engines, captured Yuwen Huaji and executed the regicides of Emperor Yang.',
   '窦建德以撞车抛石攻陷聊城，擒宇文化及，斩弑炀帝者。', src='zhwiki;' + J54 + ';' + ZZ)
ev('Fall of Li Gui', '李轨之亡', 'evt.coup', 619, 619, [(LLG, 'affected', 'end'), (TANG, 'party')],
   'An Xinggui and An Xiuren raised the Hu of Liangzhou, captured Li Gui and gave Hexi to Tang.',
   '安兴贵、安修仁引诸胡众起兵，执李轨，以河西归唐。', src='zhwiki;' + J55)
ev('Liu Wuzhou\'s capture of Taiyuan', '刘武周陷太原', 'evt.invasion', 619, 619, [(DY, 'party'), (TANG, 'affected')],
   'With Song Jingang and Turkic troops, Liu Wuzhou took Tang\'s original base Taiyuan and most of Shanxi, alarming Chang\'an.',
   '刘武周与宋金刚引突厥兵陷唐之根本太原及山西大部，关中大骇。', src='enwiki;' + J55)
ev('Battle of Queshugu', '雀鼠谷之战', 'evt.battle', 620, 620, [(DY, 'affected', 'end'), (TANG, 'party')],
   'Li Shimin caught Song Jingang\'s retreating army at Queshugu, won eight battles in a day and took Jiexiu; Liu Wuzhou abandoned Bingzhou for the Turks.',
   '李世民追及宋金刚于雀鼠谷，一日八战皆捷，取介州；刘武周弃并州奔突厥。', src='zhwiki;' + J55)
ev('Li Zitong\'s conquest of Shen Faxing', '李子通破沈法兴', 'evt.invasion', 620, 620, [(SFX, 'affected', 'end'), (WULZ, 'party')],
   'Driven from Jiangdu, Li Zitong crossed Lake Tai, routed Shen Faxing at Wu commandery and took his land; Shen drowned himself.',
   '李子通弃江都后东走太湖，于吴郡大破沈法兴，尽收其地；法兴赴江死。', src='zhwiki;' + J56 + ';' + ZZ)
ev('Siege of Luoyang (620–621)', '洛阳之战', 'evt.siege', 620, 621, [(ZHENG, 'affected', 'end'), (TANG, 'party')],
   'Li Shimin besieged Wang Shichong in Luoyang from the seventh month of 620; after Hulao, Wang surrendered (fifth month of 621).',
   '李世民自620年七月围王世充于洛阳；虎牢之后世充出降（621年五月）。', src='enwiki;' + J54)
ev('Battle of Hulao', '虎牢之战', 'evt.battle', 621, 621, [(XIA, 'affected', 'end'), (ZHENG, 'affected'), (TANG, 'party')],
   'Li Shimin held the Hulao pass against Dou Jiande\'s relief army, then defeated and captured him on the Si River.',
   '李世民据虎牢以拒窦建德援军，于汜水破而擒之。', src='enwiki;' + J54)
ev('Tang conquest of Xiao Xian\'s Liang', '唐灭萧梁', 'evt.invasion', 621, 621, [(LXX, 'affected', 'end'), (TANG, 'party')],
   'Li Xiaogong and Li Jing sailed down the Yangtze from Kuizhou and besieged Jiangling; Xiao Xian surrendered before his relief arrived.',
   '李孝恭、李靖自夔州沿江而下，围江陵；萧铣于援兵至前出降。', src='enwiki;' + J56)
ev('Wang Xiongdan\'s campaigns in Jiangnan', '王雄诞平江南', 'evt.invasion', 621, 621, [(WULZ, 'affected', 'end'), (WH, 'affected', 'end'), (TANG, 'party')],
   'Du Fuwei\'s general defeated Li Zitong at Dusongling and Hangzhou and then forced Wang Hua\'s surrender at the Xin\'an cave pass, in Tang\'s name.',
   '杜伏威将王雄诞以唐之名破李子通于独松岭、杭州，又于新安洞口迫汪华出降。', src='zhwiki;' + J56 + ';' + ZZ)
ev('Battle of the Ming River', '洺水之战', 'evt.battle', 622, 622, [(HD, 'affected'), (TANG, 'party')],
   'Li Shimin dammed the Ming River and broke the dam as Liu Heita crossed; Liu fled to the Turks, but returned within months.',
   '李世民壅洺水上流，待刘黑闼半渡决堰；黑闼奔突厥，数月后复来。', src='enwiki;' + J55)
ev('Death of Lin Shihong', '林士弘之死', 'evt.invasion', 622, 622, [(CHU, 'affected', 'end'), (TANG, 'party')],
   'After the loss of Xun and Chao and his brother\'s defeat before Xunzhou, Lin Shihong fled to the caves of Ancheng and died; his followers scattered.',
   '失循、潮二州，其弟败于循州后，林士弘遁保安成山洞而死，部众溃散。', src='zhwiki;' + J56)
ev('Battle of Guantao', '馆陶之战', 'evt.battle', 623, 623, [(HD, 'affected', 'end'), (LU, 'affected', 'end'), (TANG, 'party')],
   'Li Jiancheng routed Liu Heita at Guantao; Liu was betrayed at Raoyang and beheaded, and Xu Yuanlang, his ally, fled and was killed.',
   '李建成大破刘黑闼于馆陶；黑闼于饶阳被执斩首，其盟友徐圆朗遁走被杀。', src='enwiki;' + J55)
ev('Zhang Jinshu\'s coup', '张金树之变', 'evt.coup', 624, 624, [(YAN, 'affected', 'end'), (TANG, 'party')],
   'Gao Kaidao\'s general cut the bowstrings of his adopted sons and stormed his hall; Gao killed his family and himself, and Zhang surrendered to Tang.',
   '高开道部将张金树断其义儿弓弦，攻其阁；开道缢妻子后自杀，金树降唐。', src='zhwiki;' + J55)
ev('Tang conquest of Liang Shidu', '唐灭梁师都', 'evt.invasion', 628, 628, [(LSD, 'affected', 'end'), (TANG, 'party'), (ETURK, 'party')],
   'Chai Shao drove off Illig Khan\'s relief force and besieged Shuofang; Liang Luoren killed Liang Shidu and surrendered.',
   '柴绍击退颉利可汗援军，进逼朔方；梁洛仁斩梁师都出降。', src='enwiki;' + J56)

# ================================================================== 19. measures (§7b): one row per phase
DENS_N = 'Population estimate: an order of magnitude; every credible value gives the same grade (D11).'
DENS_Z = '人口估计：数量级；一切可信数值所得等级相同（D11）。'
REG_N = ' The Sui registers of 609 (Sui shu, treatise on geography) for the commanderies held give an upper bound; the wars of 611–621 left far fewer.'
REG_Z = '所据诸郡之隋大业五年（609年）户籍（《隋书·地理志》）为上限；611—621年战乱后实数远少。'
MEAS = [
    (WEI, 160, 618, 'estimate', 'enwiki', 4.5, 618, 'Estimate: the commanderies east of Luoyang that Li Mi held from Gong and Xingyang to Dong and Liyang (about 160 thousand km²); towns that only sent envoys are not counted (§7b).',
     '估计：李密所据洛阳以东自巩、荥阳至东郡、黎阳诸郡（约16万平方公里）；仅遣使归附者不计（§7b）。'),
    (QIN, 190, 618, 'estimate', 'enwiki', 1.1, 618, 'Estimate: Longxi from Jincheng and Fuhan to Tianshui, with Shanzhou and Kuozhou (about 190 thousand km²).',
     '估计：陇西自金城、枹罕至天水，含鄯、廓二州（约19万平方公里）。'),
    (LSD, 130, 620, 'estimate', 'enwiki', 0.4, 620, 'Estimate: Shuofang, Yanchuan, Diaoyin, Honghua and the Ordos south of the Yellow River (about 130 thousand km²).',
     '估计：朔方、盐川、雕阴、弘化及河南之地（约13万平方公里）。'),
    (XIA, 240, 620, 'estimate', 'enwiki', 6, 620, 'Estimate: Hebei from Hejian and Mingzhou to Xiangzhou and Liyang, with Qi and Ji south of the Yellow River (about 240 thousand km²).',
     '估计：河北自河间、洺州至相州、黎阳，兼齐、济二州（约24万平方公里）。'),
    (ZHENG, 150, 620, 'estimate', 'enwiki', 2.2, 620, 'Estimate: Henan from Luoyang to Xuzhou and Huazhou (about 150 thousand km²).',
     '估计：河南自洛阳至徐州、滑州（约15万平方公里）。'),
    (CHU, 330, 618, 'estimate', 'enwiki', 1.6, 618, 'Estimate: at its height, Jiangxi from Jiujiang to Qianzhou with Panyu and Lingnan commanderies through Feng Ang (about 330 thousand km²).',
     '估计：极盛时自九江至虔州之江西，并冯盎所附番禺等岭南诸郡（约33万平方公里）。'),
    (WULZ, 60, 621, 'estimate', 'enwiki', 1.2, 621, 'Estimate: from Lake Tai to Kuaiji and Xuancheng, ruled from Yuhang (about 60 thousand km²).',
     '估计：北自太湖，南至会稽，西距宣城，都余杭（约6万平方公里）。'),
    (YAN, 82, 623, 'gis', 'cliopatria', 0.3, 623, 'Area: Cliopatria\'s "Gao Kaidao" (81,783 km², 623–625).',
     '面积：Cliopatria“高开道”（81,783平方公里，623—625年）。'),
    (LXX, 800, 620, 'estimate', 'enwiki', 4.6, 620, 'Estimate: "east to the Three Gorges, south to Jiaozhi, north to the Han River": Hubei, Hunan, Guangxi, much of Guangdong and northern Vietnam (about 800 thousand km²).',
     '估计：“东至三峡，南尽交址，北拒汉川”：湖北、湖南、广西、广东大部及越南北部（约80万平方公里）。'),
    (DY, 160, 619, 'estimate', 'enwiki', 1.5, 619, 'Estimate: at its height in 619, Mayi, Yanmen, Loufan, Dingxiang and Taiyuan with most of Shanxi (about 160 thousand km²).',
     '估计：619年极盛时马邑、雁门、楼烦、定襄及太原并山西大部（约16万平方公里）。'),
    (LLG, 290, 618, 'estimate', 'enwiki', 0.5, 618, 'Estimate: the five commanderies of Hexi, Wuwei, Zhangye, Dunhuang, Xiping and Fuhan (about 290 thousand km², with wide desert margins).',
     '估计：河西五郡武威、张掖、敦煌、西平、枹罕（约29万平方公里，含大片沙漠边缘）。'),
    (SFX, 130, 619, 'estimate', 'enwiki', 1.3, 619, 'Estimate: "more than ten commanderies south of the Yangtze", from Piling and Danyang to Yuhang and Dongyang (about 130 thousand km²).',
     '估计：“江表十余郡”，自毗陵、丹阳至余杭、东阳（约13万平方公里）。'),
    (HD, 210, 622, 'estimate', 'enwiki', 3.8, 622, 'Estimate: Dou Jiande\'s former lands in Hebei, recovered in half a year (about 210 thousand km²).',
     '估计：半岁尽复之窦建德河北故地（约21万平方公里）。'),
    (LU, 70, 622, 'estimate', 'enwiki', 1.4, 622, 'Estimate: the eight prefectures Yan, Yun, Chen, Qi, Yi, Luo, Cao and Dai (about 70 thousand km²).',
     '估计：兖、郓、陈、杞、伊、洛、曹、戴八州（约7万平方公里）。')]
if GZ:
    MEAS.append((GZ, 20, 617, 'estimate', 'enwiki', 0.06, 617, 'Estimate: Yulin commandery on the northern loop of the Yellow River (about 20 thousand km²).', '估计：黄河北曲之榆林郡（约2万平方公里）。'))
if WH:
    MEAS.append((WH, 55, 620, 'estimate', 'enwiki', 0.45, 620, 'Estimate: Shezhou and the neighbouring prefectures of the Huangshan hills (about 55 thousand km²).', '估计：歙州及黄山山区诸邻州（约5.5万平方公里）。'))
for pid, a, ay, am, asrc, p, py, nen, nzh in MEAS:
    M(ids(pid)[0], a, ay, am, asrc, p, py, nen + REG_N + ' ' + DENS_N, nzh + REG_Z + DENS_Z, acert='disputed' if am == 'estimate' else 'probable')

# ================================================================== 20. ratings (rubric v2.1, prompt rating-v1)
def G(g, en, zh):
    return (g, en, zh)
C_ = lambda en, zh: G('C', en, zh)
TECH_T = G('C', 'The standard technology of Sui China.', '隋代中国通行之技术。')
WAR_E = C_('A war economy living on the Sui granaries and requisitions.', '依隋仓与征敛之战时经济。')
CULT_T = C_('No cultural work of its own in the record.', '史无本朝之文化建树。')
RAT = {
    WEI: dict(econ=G('B', 'Opened the Xingluo and Liyang granaries to the starving; the largest grain stores in China.', '开兴洛、黎阳仓赈饥民；据天下最大之粮仓。'),
              mil=G('B', 'Destroyed Zhang Xutuo and Liu Changgong and checked Yuwen Huaji; routed at Yanshi.', '破张须陀、刘长恭，挫宇文化及；偃师败绩。'),
              cult=G('C', 'Zu Junyan\'s famous manifesto against Emperor Yang; Wei Zheng among his staff.', '祖君彦檄炀帝十罪之文；魏征在其幕府。'),
              tech=TECH_T, gov=C_('A marshal\'s court of chief clerks; murder of Zhai Rang split his officers.', '行军元帥府置长史；杀翟让，将卒离心。'),
              soc=C_('Fed the refugees from the granaries, but no rewards for soldiers.', '以仓粟济流民，然战士无赏。')),
    QIN: dict(econ=WAR_E, mil=G('B', 'Took Longxi in days and routed Tang at Qianshuiyuan (618).', '数日尽有陇西，浅水原败唐（618年）。'), cult=CULT_T, tech=TECH_T,
              gov=C_('An imperial court with princes of the blood as commanders.', '帝制朝廷，诸子为王统兵。'),
              soc=G('D', 'Prisoners killed, tongues cut and noses sliced; Xue Rengao roasted a captive (Jiu Tangshu).', '杀俘断舌割鼻；仁杲磔人于火（《旧唐书》）。')),
    LSD: dict(econ=C_('Frontier farming and herding; Tang trampled his harvests.', '边地农牧；唐军践其禾稼。'), mil=C_('Brought the Turks south; lost every major battle with Tang.', '引突厥南下；与唐大战皆败。'),
              cult=CULT_T, tech=TECH_T, gov=C_('An emperor depending on Turkic support.', '依突厥支撑之帝。'), soc=C_('Killed his own supporters on slander (Liu Qiancheng).', '信谗杀刘仚成。')),
    XIA: dict(econ=WAR_E, mil=G('B', 'Destroyed Xue Shixiong and Yuwen Huaji; held Hebei four years.', '破薛世雄、宇文化及；据河北四年。'), cult=CULT_T, tech=TECH_T,
              gov=C_('Employed Sui officials such as Pei Ju; later killed honest ministers.', '用裴矩等隋官；后杀直臣。'),
              soc=G('B', 'Spared officials and prisoners, freed palace women, ate no meat (Jiu Tangshu).', '不杀降官，放宫人，不啖肉（《旧唐书》）。')),
    ZHENG: dict(econ=G('D', 'Famine in Luoyang: people ate mud cakes and starved in the streets.', '洛阳大饥：民食泥饼，饿殍枕道。'), mil=C_('Routed Li Mi but lost every city to Li Shimin.', '破李密，然城镇尽降李世民。'),
                cult=CULT_T, tech=TECH_T, gov=C_('Endless edicts; princes of his house commanding the cities.', '诏令繁复；宗室分镇诸城。'),
                soc=G('D', 'Collective punishment of families and neighbours; 10,000 hostages in the palace.', '逃亡者族诛，邻保连坐；宫城囚质近万。')),
    CHU: dict(econ=C_('Rice lands of Jiangxi and the Lingnan coast.', '江西稻田与岭南沿海。'), mil=C_('Destroyed Liu Ziyi\'s army; then lost Yuzhang and Lingnan.', '破刘子翊；后失豫章与岭南。'),
              cult=CULT_T, tech=TECH_T, gov=C_('An emperor with a Minister of Works; generals defected.', '置司空之帝；诸将离叛。'), soc=C_('No record of its treatment of the people.', '史无治民之记。')),
    WULZ: dict(econ=C_('The rich Jiangnan land around Lake Tai.', '太湖周围之江南沃土。'), mil=C_('Took Jiangdu by ruse; routed by Fu Gongshi and Wang Xiongdan.', '以计取江都；败于辅公祏、王雄诞。'),
               cult=C_('Li Baiyao, later a Tang historian, served as his secretary.', '后为唐史家之李百药为其内史侍郎。'), tech=TECH_T,
               gov=C_('An imperial court that drew Jiangnan officials.', '江南士人多归之之帝制朝廷。'), soc=C_('"Alone among the rebels he was humane" (Jiu Tangshu).', '“唯子通独行仁恕”（《旧唐书》）。')),
    YAN: dict(econ=C_('Salt and the frontier towns of Yuyang and Beiping.', '盐与渔阳、北平边城。'), mil=C_('Raided Hebei with the Turks; took Mayi for Illig Khan.', '引突厥寇河北；为颉利陷马邑。'),
              cult=CULT_T, tech=G('C', 'Skilled at siege engines, which Illig Khan borrowed.', '善为攻具，颉利借以攻城。'), gov=C_('A king with officials; changed sides repeatedly.', '置百官之王；数度反复。'),
              soc=C_('No record of its treatment of the people.', '史无治民之记。')),
    LXX: dict(econ=C_('The middle Yangtze and Lingnan, with the Jiaozhi trade.', '长江中游与岭南，兼交址之贸易。'), mil=C_('"400,000 men", but disbanded them and fell to one Tang campaign.', '“胜兵四十余万”，然罢兵后亡于唐一役。'),
              cult=G('C', 'Restored the Liang ancestral temples; Cen Wenben as secretary.', '修复梁之园庙；岑文本掌机密。'), tech=TECH_T,
              gov=C_('A revived Liang court; purges of his chief generals.', '复梁故事之朝廷；诛戮大将。'), soc=C_('Surrendered to spare the people, "the people have no guilt".', '为免黎元涂炭而降，“百姓非有罪也”。')),
    DY: dict(econ=WAR_E, mil=G('B', 'With Song Jingang took Taiyuan and most of Shanxi, threatening Chang\'an (619).', '与宋金刚取太原及山西大部，威胁关中（619年）。'), cult=CULT_T, tech=TECH_T,
             gov=C_('An emperor under a Turkic khan\'s title.', '受突厥可汗号之帝。'), soc=C_('No record of its treatment of the people.', '史无治民之记。')),
    LLG: dict(econ=C_('Hexi oases and the Silk Road; famine and cannibalism in 619.', '河西绿洲与丝路；619年饥，人相食。'), mil=C_('Defeated Xue Ju at Changsong and took all Hexi.', '于昌松破薛举之兵，尽有河西。'),
              cult=CULT_T, tech=TECH_T, gov=C_('Kaihuang-model officials; later ruled by a shaman\'s advice.', '官制拟开皇；后惑于胡巫。'),
              soc=C_('Spared Sui officials and released prisoners; refused to open the granaries in famine.', '不杀隋官，放还俘虏；饥年拒开仓。')),
    SFX: dict(econ=C_('The Jiangnan commanderies south of the Yangtze.', '江南诸郡。'), mil=C_('Took Piling by treachery; defeated by Li Zitong.', '以诈取毗陵；败于李子通。'), cult=CULT_T, tech=TECH_T,
              gov=C_('A full court on the Chen model.', '颇依陈氏故事之朝廷。'), soc=G('D', 'Officers killed for small faults, "laughing as he did so" (Jiu Tangshu).', '将士小过即诛，“言笑自若”（《旧唐书》）。')),
    HD: dict(econ=WAR_E, mil=G('B', 'Recovered Hebei twice and killed two Tang generals in battle (Luo Shixin, Li Daoxuan).', '两度尽复河北，阵斩唐将罗士信、李道玄。'), cult=CULT_T, tech=TECH_T,
             gov=C_('Restored Dou Jiande\'s ministers and laws.', '复建德文武与法令。'), soc=C_('No record of its treatment of the people.', '史无治民之记。')),
    LU: dict(econ=C_('The farmland of south-western Shandong.', '鲁西南农田。'), mil=C_('Held eight prefectures briefly; fled when besieged.', '短据八州；被围即遁。'), cult=CULT_T, tech=TECH_T,
             gov=C_('A king through local strongmen who killed Tang officials.', '借杀唐官之豪强为王。'), soc=C_('No record of its treatment of the people.', '史无治民之记。'))}
if GZ:
    RAT[GZ] = dict(econ=C_('Opened Yulin\'s granary to the famine-stricken.', '开榆林仓赈饥民。'), mil=G('D', '2,000 horsemen, protected by hostages to his neighbours.', '骑二千余，以质子自固。'),
                   cult=CULT_T, tech=TECH_T, gov=C_('A king with his family as ministers.', '以家人为宰辅之王。'), soc=C_('No record of its treatment of the people.', '史无治民之记。'))
if WH:
    RAT[WH] = dict(econ=C_('Hill farming and timber of the Huangshan prefectures.', '黄山诸州之山地农业与林木。'), mil=C_('Held the Xin\'an passes; trapped and surrendered (621).', '据新安洞口；中伏请降（621年）。'),
                   cult=G('C', 'Later worshipped as the protector god of Huizhou.', '后世为徽州之保护神。'), tech=TECH_T,
                   gov=C_('A local king of five prefectures.', '据五州之地方王。'), soc=C_('Kept the hill prefectures at peace for years (local tradition).', '保境安民（地方传说）。'))
for pid, g in RAT.items():
    phs = ids(pid)
    assert len(phs) == 1, (pid, phs)
    f = {}
    for dim, (grade_, en, zh) in g.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (pid, dim, en, zh)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(phs[0], source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')

d.save()
print('S107: switches', SW, 'new polities', NEW)
