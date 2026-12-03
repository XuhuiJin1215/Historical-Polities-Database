"""S104 — S3-G01-G1b: East Asia gap-filling before 220 (second part): the Huai state of Xu and the regimes of the Xin–Han
transition (23–36 CE) under S86 D1 a (I3 as written).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S104-G01-G1b.md. Template: changes/S103_G01_G1a.py.

New polities (default switches): Xu (Huai), Han (Liu Yong), Yan (Peng Chong), Huainan (Li Xian), Chuli (Qin Feng),
Qi (Zhang Bu), Haixi (Dong Xian), Xizhou (Wei Xiao) = 8 (P01455 onwards). Exclusions (default): Lu Fang (i2_t3), the Chimei
court of Liu Penzi (i3), Pang Meng (i3), Dou Rong (i3), Wang Lang (i3), Liu Wang (i3), Liu Ying (i3), Yan Cen (i3),
Tian Rong (i3).

Switches (recommendation first; see the report for the tests):
  D1 Start of Xu: 'a' c. 944 BCE (King Yan's royal title and the Huaiyi coalition; tradition, disputed)
                | 'b' 822 BCE (first contemporary record of an independent Xu: King Xuan's campaign, Shijing "Changwu").
  D2 Start of Liu Yong's Han: 'a' 24 (the hereditary King of Liang breaks with Gengshi and rules in his own right)
                            | 'b' 25 (his proclamation as emperor).
  D3 Wei Xiao: 'a' added 25–34 (Xizhou: own court, recognised by Liu Xiu with the courtesy for a rival state)
             | 'b' i3 exclusion (no state proclaimed before he became Gongsun Shu's vassal king in 31).
  D4 Lu Fang: 'a' i2_t3 exclusion (installed and maintained by the Xiongnu shanyu) | 'b' added 29–36.
  D5 Chimei court (Liu Penzi): 'a' i3 exclusion (a roving army; Chang'an held twice for a few months)
                             | 'b' added 25–27.
  D6 Pang Meng: 'a' i3 exclusion (held no territory of his own for about a year) | 'b' added 29–30.

Run from the repo root:  python changes/S104_G01_G1b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S104_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')}
d = Data('.', session='S104')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
WU, CHU, WZHOU, XIONGNU, XIN, GENGSHI, CHENGJIA, EHAN = ('P00039', 'P00044', 'P00043', 'P00120', 'P00144', 'P01439', 'P00146', 'P00147')
HHS1, HHS12, HHS13 = 'houhanshu1_ws', 'houhanshu12_ws', 'houhanshu13_ws'

WS_NOTE = 'Read in full in the built-in browser on 2026-11-10 (the web fetch tool cannot reach zh.wikisource)'
for args in [
        (HHS1, 'Fan Ye, Hou Hanshu (后汉书), ch. 1a–1b, 光武帝纪, read on Chinese Wikisource (zh.wikisource.org)',
         'https://zh.wikisource.org/wiki/後漢書/卷1上', '2026-11-10', WS_NOTE + '; the dated entries for the regional regimes of 23–42 were extracted'),
        (HHS12, 'Fan Ye, Hou Hanshu (后汉书), ch. 12, 王刘张李彭卢列传 (Wang Chang, Liu Yong, Pang Meng, Zhang Bu, Wang Hong, Li Xian, Peng Chong, Lu Fang), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/後漢書/卷12', '2026-11-10', WS_NOTE),
        (HHS13, 'Fan Ye, Hou Hanshu (后汉书), ch. 13, 隗嚣公孙述列传 (Wei Xiao), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/後漢書/卷13', '2026-11-10', WS_NOTE),
        ('houhanshu85_ws', 'Fan Ye, Hou Hanshu (后汉书), ch. 85, 东夷列传 (preface: King Yan of Xu and the Huaiyi), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/後漢書/卷85', '2026-11-10', WS_NOTE),
        ('zuozhuan_zhao_ws', 'Zuozhuan (春秋左氏传), Duke Zhao (昭公), the entries on Xu 538–512 BCE, read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/春秋左氏傳/昭公', '2026-11-10', WS_NOTE)]:
    d.add_source(*args)

# ------------------------------------------------------------------ vocabulary
d.add_term('ethnic_groups', source='enwiki', id='eth.huaiyi', en='Huaiyi', zh='淮夷', level='people',
           note_en='The peoples of the Huai river valley in Zhou records, among whom Xu was the leading state; language unknown',
           note_zh='周代记载中淮河流域之族群，徐为其首要国家；语言不详')
d.request_wikidata('ethnic_groups', 'eth.huaiyi', 'Huaiyi')
PLACES = [dict(id='place.xu_city', en='Xu', zh='徐', modern_en='Sihong County', modern_zh='泗洪县', country='CHN',
               note_en='The capital of Xu in Sihong County (northern Jiangsu); the rulers\' necropolis was near Pizhou', note_zh='徐国都城，在今江苏泗洪；王陵区在邳州一带', req='Sihong County'),
          dict(id='place.shu_lujiang', en='Shu', zh='舒', modern_en='Lujiang County', modern_zh='庐江县', country='CHN',
               note_en='Seat of the Lujiang commandery in the Han; the old city lay near modern Lujiang', note_zh='汉庐江郡治；故城在今庐江县附近', req='~Lujiang County'),
          dict(id='place.liqiu', en='Liqiu', zh='黎丘', modern_en='Yicheng, Hubei', modern_zh='湖北宜城', country='CHN',
               note_en='A township of Ruo county in the Nan commandery, north-west of modern Yicheng', note_zh='南郡邔县黎丘乡，在今宜城西北', req='~Yicheng, Hubei'),
          dict(id='place.ju_beihai', en='Ju', zh='剧', modern_en='Shouguang', modern_zh='寿光', country='CHN',
               note_en='County seat in the Beihai commandery, south of modern Shouguang', note_zh='北海郡剧县，在今寿光南', req='~Shouguang'),
          dict(id='place.tan', en='Tan', zh='郯', modern_en='Tancheng County', modern_zh='郯城县', country='CHN',
               note_en='Seat of the Donghai commandery', note_zh='东海郡治', req='Tancheng County'),
          dict(id='place.ji_tianshui', en='Ji', zh='冀', modern_en='Gangu County', modern_zh='甘谷县', country='CHN',
               note_en='Ji county of the Tianshui commandery, east of modern Gangu', note_zh='天水郡冀县，在今甘谷东', req='~Gangu County')]
if SW['D4'] == 'b':
    PLACES.append(dict(id='place.jiuyuan', en='Jiuyuan', zh='九原', modern_en='Baotou', modern_zh='包头', country='CHN',
                       note_en='Seat of the Wuyuan commandery, west of modern Baotou', note_zh='五原郡治，在今包头西', req='~Baotou'))
for pl in PLACES:
    req = pl.pop('req')
    d.add_term('places', source='enwiki', **pl)
    d.request_wikidata('places', pl['id'], req)

# ------------------------------------------------------------------ helpers
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, span, phases, src, reason):
    pid = d.add_polity(fields={'region_id': EA, **fields}, spans=[span], phases=phases, ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def han_attrs(pid, s, e, src):
    for att, val, role in [('ethnic_group', 'eth.han', 'ruling'), ('language', 'lang.old_chinese', 'official'),
                           ('religion', 'rel.chinese_folk_religion', 'official'), ('ideology', 'ideo.confucianism', 'official')]:
        attr(pid, att, val, role, s, e, src=src)
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='enwiki')
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ================================================================== 1. Xu (Huai) (D1)
XA = SW['D1'] == 'a'
XU0 = -944 if XA else -822
XU = newp('xu', fields={'name_en': 'Xu', 'name_zh': '徐国', 'present_day_codes': 'CHN', 'founder_en': 'King Yan of Xu' if XA else '',
                        'founder_zh': '徐偃王' if XA else '', 'evidence_tier': 'A', 'enwiki': 'Xu (state)'},
    span={'start': str(XU0), 'end': '-512', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;zhwiki;houhanshu85_ws;zuozhuan_zhao_ws',
          'note_en': ('From the royal title of Lord Yan of Xu, who united the Huaiyi and Dongyi states (thirty-six by tradition), took the title of king '
                      'and attacked the Zhou; King Mu of Zhou had to recognise him as leader of the eastern states (c. 944 BCE by the chronology '
                      'followed in enwiki; Hou Hanshu ch. 85 and the Bamboo Annals tradition; certainty disputed, I4 case note 1: a narrative '
                      'tradition about a possibly historical ruler). ' if XA else
                      'From the first contemporary record of an independent Xu: King Xuan of Zhou\'s campaign against Xu and the Huaiyi (822 BCE), '
                      'celebrated in the Shijing ode "Changwu" ("率彼淮浦，省此徐土") (D1 b). Traditional (nominal) start: c. 944 BCE (King Yan of Xu '
                      'takes the royal title and leads thirty-six states against Zhou, Hou Hanshu ch. 85). ')
                     + 'Earlier: Xu is first recorded in 1042 BCE (Yi Zhou Shu) and was subjugated by the Zhou in 1039 BCE (a vassal for about a '
                     'century; not counted, I1). Not a Zhou member state (standards I5 table; S103 §3): an independent Huaiyi kingdom of the Ying '
                     'clan whose rulers called themselves kings on their own bronzes (徐王), centred in northern Jiangsu and Anhui (capital in Sihong). '
                     'It led a Huaiyi confederation that fought the Zhou kings Li and Xuan; the confederation broke up in the 8th century BCE, and Xu '
                     'was defeated by Chu at Loulin (645 BCE). Between Chu and Wu its king Yichu was held by Chu (538–536 BCE). Ends 512 BCE, when '
                     'King Helü of Wu dammed the hills to flood the capital and King Zhangyu surrendered; he went into exile in Chu (Zuozhuan, Duke '
                     'Zhao 30: 吴灭徐，徐子章羽奔楚). Evidence tier A (I4 v1.24): first contemporary record c. 822 BCE (the Shijing ode "Changwu"; '
                     'Western Zhou bronzes record the wars with the Huaiyi), within the first half of its years.',
          'note_zh': ('自徐偃王称王起：偃王率东夷、淮夷诸国（相传三十六国）称王伐周，周穆王不得不命之主东方诸侯（据英文维基所用年代约前944年；《后汉书·东夷列传》及'
                      '《竹书纪年》之传说；确定性有争议，I4案例说明1：关于或属实之君主之叙事传说）。' if XA else
                      '自独立之徐国首见于同时代记载起：周宣王征徐及淮夷（前822年），《诗·大雅·常武》颂之（“率彼淮浦，省此徐土”）（D1 b）。'
                      '传统（名义）起始：约前944年（徐偃王称王，率三十六国伐周，见《后汉书·东夷列传》）。')
                     + '此前：徐首见于前1042年（《逸周书》），前1039年为周所征服（附庸约一世纪；不计，I1）。非周之诸侯国（标准I5表；S103 §3）：'
                     '嬴姓淮夷独立王国，其君于自作铜器上自称“徐王”，中心在苏北、皖北（都于泗洪）。曾率淮夷联盟与周厉王、宣王交战；联盟于前8世纪瓦解，'
                     '前645年徐为楚败于娄林。介于楚、吴之间，其王仪楚为楚所执（前538—前536年）。前512年吴王阖闾防山以水之，徐子章禹降，奔楚而止'
                     '（《左传》昭公三十年：吴灭徐，徐子章羽奔楚）。证据等级A（I4 v1.24）：最早同时代记载为约前822年（《诗·大雅·常武》；西周铜器铭文记与淮夷之战），'
                     '在其存续年数前半之内。'},
    phases=(([P(-944, -822, 'Huaiyi confederation under Xu', '徐领淮夷联盟时期',
                'From King Yan\'s royal title (c. 944 BCE): Xu at the head of the Huaiyi and Dongyi states, its wars with Kings Mu and Li of Zhou, until King Xuan\'s campaign (822 BCE).',
                '自偃王称王（约前944年）起：徐为淮夷、东夷诸国之长，与周穆王、厉王交战，至周宣王征徐（前822年）。')] if XA else [])
            + [P(-822, -645, 'Xu from King Xuan\'s campaign to Loulin', '自宣王征徐至娄林之战时期',
                 'Long phase: no datable turning point for Xu itself between the two wars. From King Xuan\'s campaign (822 BCE): the confederation breaks up (8th century BCE), the Xu of Shandong are destroyed (667 BCE), until the defeat by Chu at Loulin (645 BCE).',
                 '长阶段：两场战争之间徐国本身无可确定年代之转折点。自周宣王征徐（前822年）起：联盟瓦解（前8世纪），山东之徐人为齐鲁所灭（前667年），至娄林为楚所败（前645年）。'),
               P(-645, -512, 'Xu between Chu and Wu', '介于楚、吴之间之徐国',
                 'From the defeat at Loulin (645 BCE): Xu under Chu\'s influence, then courted by Wu; King Yichu held by Chu (538–536 BCE); the Chu siege of 530–529 BCE; until Wu\'s conquest (512 BCE).',
                 '自娄林之败（前645年）起：徐受楚影响，继而倾向于吴；徐王仪楚为楚所执（前538—前536年）；前530—前529年楚围徐；至吴灭徐（前512年）。')]),
    src='enwiki;zhwiki;houhanshu85_ws', reason='S86 C008 (an independent Huaiyi kingdom, not a Zhou member; I1–I4)')
d.add_name(XU, 'alternative', 'Xu Rong', '徐戎', source='enwiki', note_en='The name used by its Zhou enemies', note_zh='周人敌称')
d.add_name(XU, 'alternative', 'Xu Yi', '徐夷', source='enwiki', note_en='The name used by its Zhou enemies', note_zh='周人敌称')
d.add_name(XU, 'alternative', 'Xufang', '徐方', source='zhwiki', note_en='The name in the Shijing', note_zh='《诗经》所称')
attr(XU, 'capital', 'place.xu_city', 'seat', XU0, -512, sp='circa', cert='probable', src='enwiki',
     nen='Xu city in Sihong County; earlier seats in south-eastern Shandong or north-western Jiangsu are not located', nzh='泗洪之徐城；更早之都邑在鲁东南或苏西北，地望未定')
attr(XU, 'government_type', 'gov.mon', '', XU0, -512, sp='circa', nen='Hereditary kings of the Ying clan; nothing more specific is attested', nzh='嬴姓世袭之王；未见更具体之记载')
attr(XU, 'ethnic_group', 'eth.huaiyi', 'ruling', XU0, -512, sp='circa', cert='probable')
attr(XU, 'language', 'lang.old_chinese', 'official', XU0, -512, sp='circa', cert='probable',
     nen='The written language of its bronzes; the spoken language of Xu is unknown (perhaps related to the Yue languages)', nzh='其铜器铭文所用之书面语；徐人口语不详（或与越语相关）')
if XA:
    add(XU, 'Yan', '偃', s=-944, sp='circa', ep='unknown', cert='disputed', alt_en='King Yan of Xu', alt_zh='徐偃王', src='enwiki;houhanshu85_ws',
        nen='Took the royal title and led the eastern states against Zhou; King Mu recognised him as their leader (Hou Hanshu ch. 85, a tradition; the Hou Hanshu\'s "King Wen of Chu" as his conqueror is an anachronism)',
        nzh='称王，率东方诸国伐周，周穆王命之主东方诸侯（《后汉书·东夷列传》，属传说；其言为“楚文王”所灭，年代不合）')
add(XU, 'Yichu', '仪楚', s=-538, sp='floruit', ep='unknown', alt_en='King Yichu of Xu', alt_zh='徐王义楚', src='enwiki;zuozhuan_zhao_ws',
    nen='Seized by King Ling of Chu at the meeting of Shen (538 BCE) for his Wu connections, escaped in 536 BCE; named on his bronzes as 徐王义楚',
    nzh='前538年申之会为楚灵王所执，以其亲吴；前536年逃归；铜器自称“徐王义楚”')
add(XU, 'Zhangyu', '章禹', e=-512, sp='unknown', alt_en='Zhangyu, Viscount of Xu', alt_zh='徐子章禹', src='enwiki;zuozhuan_zhao_ws',
    nen='Sheltered the Wu prince Yanyu; surrendered to King Helü of Wu (512 BCE) and went into exile in Chu, at Yi (Zuozhuan, Duke Zhao 30; also written 章羽)',
    nzh='纳吴公子掩余；前512年降吴王阖闾，奔楚，居夷（《左传》昭公三十年；亦作章羽）')

# ================================================================== 2. Liu Yong's Han (D2)
LYA = SW['D2'] == 'a'
LY0 = 24 if LYA else 25
LY = newp('liu_yong', fields={'name_en': 'Han', 'name_zh': '汉', 'qualifier_en': 'Liu Yong', 'qualifier_zh': '刘永', 'present_day_codes': 'CHN',
                              'founder_en': 'Liu Yong', 'founder_zh': '刘永', 'evidence_tier': 'A'},
    span={'start': str(LY0), 'end': '29', 'start_precision': 'circa' if LYA else '', 'certainty': 'probable', 'source': 'enwiki;' + HHS12 + ';' + HHS1,
          'note_en': ('From Liu Yong\'s break with the Gengshi Emperor (c. 24): the hereditary King of Liang, restored to his father\'s title by Gengshi '
                      '(23), heard of the disorder at Gengshi\'s court, "rose in his kingdom" at Suiyang, appointed his brothers and his own generals and '
                      'took 28 cities in Jiyin, Shanyang, Pei, Chu, Huaiyang and Runan (D2 a: a kingdom, recognised as such, acting on its own account; '
                      'I1 and I3 met from the break). He proclaimed himself emperor of Han after Gengshi\'s fall (late 25). ' if LYA else
                      'From Liu Yong\'s proclamation of himself as emperor of Han after the fall of the Gengshi Emperor (late 25; Hou Hanshu ch. 1a, 12) '
                      '(D2 b). Nominal start: c. 24 (the hereditary King of Liang, restored by Gengshi in 23, breaks with him and takes 28 cities). ')
                     + 'He gave royal titles to Zhang Bu (Qi) and Dong Xian (Haixi) in 27. Liu Xiu\'s generals took Suiyang (26 and again 27); Liu Yong '
                     'was killed by his own officer Qing Wu (27). His son Liu Yu, set up as King of Liang at Chuihui by Su Mao and Zhou Jian, lost '
                     'Chuihui (28) and fled to Jiao Qiang and then to Dong Xian; ends 29, when Liu Xiu took Tan and Liu Yu was killed by his soldier Gao '
                     'Hu, "and the land of Liang was all pacified" (Hou Hanshu ch. 12). Not the same polity as Gengshi\'s Han (P01439) or Liu Xiu\'s '
                     'Eastern Han (P00147): a rival claimant to the Han throne in its own territory (R2). Evidence tier A (I4 v1.24): first contemporary '
                     'record ' + str(LY0) + ' (the Eastern Han records used by the Hou Hanshu).',
          'note_zh': ('自刘永与更始帝决裂（约24年）起：刘永为世袭梁王，23年更始绍封其父爵，闻更始政乱，遂“据国起兵”于睢阳，以诸弟及所招豪杰为将帅，'
                      '攻下济阴、山阳、沛、楚、淮阳、汝南凡二十八城（D2 a：受承认之王国自主行事；自决裂起合于I1、I3）。更始败后（25年末）自称天子。' if LYA else
                      '自刘永于更始帝败后自称天子（25年末；《后汉书》卷一上、卷十二）起（D2 b）。名义起始：约24年（世袭梁王，23年为更始绍封，旋与之决裂，攻下二十八城）。')
                     + '27年立张步为齐王、董宪为海西王。刘秀诸将攻拔睢阳（26年、27年）；刘永为其将庆吾所杀（27年）。其子刘纡为苏茂、周建立为梁王于垂惠，'
                     '28年失垂惠，奔佼彊，再奔董宪；29年汉军拔郯，刘纡为军士高扈所杀，“梁地悉平”（《后汉书》卷十二）而止。与更始之汉（P01439）、刘秀之东汉（P00147）'
                     '非同一政权：据有领土之汉室争立者（R2）。证据等级A（I4 v1.24）：最早同时代记载为' + str(LY0) + '年（《后汉书》所据东汉记录）。'},
    phases=[P(LY0, 29, 'Liu Yong and Liu Yu', '刘永、刘纡时期',
              'Short phase: the whole polity. From ' + ('Liu Yong\'s break with Gengshi (c. 24)' if LYA else 'Liu Yong\'s imperial proclamation (25)') +
              ': the loss of Suiyang, Liu Yong\'s death (27) and his son\'s kingdom at Chuihui, until Liu Yu\'s death at Tan (29).',
              '短阶段：政权全期。自' + ('刘永与更始决裂（约24年）' if LYA else '刘永称帝（25年）') + '起：失睢阳，刘永死（27年），其子据垂惠称梁王，至刘纡死于郯（29年）。')],
    src='enwiki;' + HHS12, reason='S86 C047 (D1 a: I3; S104 D2 ' + SW['D2'] + ')')
d.add_name(LY, 'historiographic', 'Liang', '梁', source='zhwiki', note_en='After Liu Yong\'s kingdom and capital', note_zh='以刘永之封国及都城称之')
attr(LY, 'capital', 'place.suiyang', 'seat', LY0, 27, src='enwiki;' + HHS12, nen='Suiyang (Shangqiu), lost and regained in 26–27; Liu Yu then held Chuihui and Tan', nzh='睢阳（商丘），26—27年失而复得；其后刘纡据垂惠、郯')
attr(LY, 'government_type', 'gov.mon.absolute', '', LY0, 29, nen='A king, then an emperor with ministers of his own (a Grand Marshal, a Grandee Secretary)', nzh='先为王，后称帝，自置大司马、御史大夫')
han_attrs(LY, LY0, 29, 'enwiki;' + HHS12)
if LYA:
    add(LY, 'Liu Yong', '刘永', s=24, e=25, sp='circa', alt_en='King of Liang', alt_zh='梁王', src='enwiki;' + HHS12,
        nen='Eighth-generation descendant of Prince Xiao of Liang; restored as King of Liang by Gengshi (23), then ruled in his own right', nzh='梁孝王八世孙；23年更始绍封为梁王，旋自主')
add(LY, 'Liu Yong', '刘永', s=25, e=27, title='title.emperor', alt_en='Emperor Liu Yong of Han', alt_zh='汉帝刘永', src='enwiki;' + HHS12 + ';' + HHS1,
    nen='Proclaimed himself emperor after Gengshi\'s fall (25); killed by his officer Qing Wu after fleeing Suiyang (27)', nzh='更始败后自称天子（25年）；弃睢阳出走，为其将庆吾所杀（27年）')
add(LY, 'Liu Yu', '刘纡', s=27, e=29, alt_en='King of Liang', alt_zh='梁王', src='enwiki;' + HHS12 + ';' + HHS1,
    nen='Son of Liu Yong; set up as King of Liang at Chuihui by Su Mao and Zhou Jian (27); killed by his soldier Gao Hu at Tan (29)', nzh='刘永之子；27年苏茂、周建立为梁王于垂惠；29年于郯为军士高扈所杀')
d.add_relation(LY, GENGSHI, 'split_from', start=LY0, source='enwiki;' + HHS12, note_en='The King of Liang broke with the Gengshi Emperor', note_zh='梁王与更始帝决裂')

# ================================================================== 3. Peng Chong's Yan
PC = newp('peng_chong', fields={'name_en': 'Yan', 'name_zh': '燕', 'qualifier_en': 'Peng Chong', 'qualifier_zh': '彭宠', 'present_day_codes': 'CHN',
                                'founder_en': 'Peng Chong', 'founder_zh': '彭宠', 'evidence_tier': 'A'},
    span={'start': '27', 'end': '29', 'certainty': 'probable', 'source': 'zhwiki;' + HHS12 + ';' + HHS1,
          'note_en': 'From Peng Chong\'s capture of Ji and his proclamation of himself as King of Yan (spring 27; Hou Hanshu ch. 1a: 彭宠陷蓟城，宠自立为燕王) '
                     '(I3, S86 D1 a; as S103 D3: a governor in revolt is not a polity until he proclaims a state). Nominal start: 26, when the Administrator '
                     'of Yuyang, resentful of his treatment by Liu Xiu and of the Governor Zhu Fu, refused a summons and rebelled, defeated Deng Long and '
                     'besieged Ji. He held Yuyang, Guangyang and parts of Shanggu and Youbeiping, allied with the Xiongnu and with Zhang Bu. Ends 29, when '
                     'three of his slaves murdered him and his wife in his fasting chamber; his son Peng Wu was made king by his officials and was killed '
                     'by the State Preceptor Han Li, who surrendered to Liu Xiu\'s general Ji Zun. Evidence tier A (I4 v1.24): first contemporary record 27 '
                     '(the Eastern Han records used by the Hou Hanshu). English Wikipedia has no article on him; zhwiki and the Hou Hanshu were read.',
          'note_zh': '自彭宠攻拔蓟城、自立为燕王（27年春；《后汉书·光武帝纪上》：彭宠陷蓟城，宠自立为燕王）起（I3，S86 D1 a；同S103 D3：郡守叛乱，称国前不作政权）。'
                     '名义起始：26年，渔阳太守彭宠怨刘秀待之薄、与幽州牧朱浮交恶，拒征而反，破邓隆，围蓟。据有渔阳、广阳及上谷、右北平之一部，与匈奴、张步结盟。'
                     '29年为其苍头子密等三人杀于便室，并其妻；官属立其子彭午为王，国师韩利斩午降于祭遵而止。证据等级A（I4 v1.24）：最早同时代记载为27年（《后汉书》所据东汉记录）。'
                     '英文维基无此人条目；据中文维基与《后汉书》。'},
    phases=[P(27, 29, 'Kingdom of Yan under Peng Chong', '彭宠燕国', 'Short phase: the whole polity. From Peng Chong\'s capture of Ji (27): the Xiongnu alliance and the fighting in Zhuo and Shanggu, until his murder (29).',
              '短阶段：政权全期。自彭宠攻拔蓟城（27年）起：结援匈奴，转战涿郡、上谷，至其被杀（29年）。')],
    src='zhwiki;' + HHS12, reason='S86 C047 (D1 a: I3)')
attr(PC, 'capital', 'place.ji', 'seat', 27, 29, src='zhwiki;' + HHS12, nen='Ji (Beijing), taken from Zhu Fu in 27; Peng Chong\'s earlier seat was Yuyang', nzh='蓟（北京），27年夺自朱浮；此前驻渔阳')
attr(PC, 'government_type', 'gov.mon.absolute', '', 27, 29, nen='A king with ministers (a Secretary, a State Preceptor) of his own', nzh='自置尚书、国师之王')
han_attrs(PC, 27, 29, 'zhwiki;' + HHS12)
add(PC, 'Peng Chong', '彭宠', s=27, e=29, alt_en='King of Yan', alt_zh='燕王', src='zhwiki;' + HHS12 + ';' + HHS1,
    nen='Courtesy name Botong; Administrator of Yuyang, rebelled (26) and took the title King of Yan (27); murdered by his slaves (spring 29)', nzh='字伯通；渔阳太守，26年反，27年自立为燕王；29年春为苍头所杀')
add(PC, 'Peng Wu', '彭午', s=29, e=29, alt_en='King of Yan', alt_zh='燕王', src='zhwiki;' + HHS12,
    nen='Son of Peng Chong; made king by the Secretary Han Li and others, then killed by the State Preceptor Han Li (29)', nzh='彭宠之子；尚书韩立等立之为王，旋为国师韩利所杀（29年）')

# ================================================================== 4. Li Xian's Huainan
LX = newp('li_xian', fields={'name_en': 'Huainan', 'name_zh': '淮南', 'qualifier_en': 'Li Xian', 'qualifier_zh': '李宪', 'present_day_codes': 'CHN',
                             'founder_en': 'Li Xian', 'founder_zh': '李宪', 'evidence_tier': 'A'},
    span={'start': '23', 'end': '30', 'certainty': 'probable', 'source': 'zhwiki;' + HHS12 + ';' + HHS1,
          'note_en': 'From Li Xian\'s assumption of the title King of Huainan (1st year of Gengshi, 23; Hou Hanshu ch. 12: 更始元年，自称淮南王): Xin\'s '
                     'commandant and governor of Lujiang, who had crushed the river bandits of Wang Zhougong, held the commandery when Xin fell (I3, S86 '
                     'D1 a). In 27 he proclaimed himself emperor, "set up ministers and officials, held nine cities and over 100,000 men". Liu Xiu came to '
                     'Shouchun (autumn 28) and sent Ma Cheng to besiege Shu; the city fell in the 1st month of Jianwu 6 (30), and Li Xian was killed by his '
                     'own soldier Bo Yi while fleeing. Evidence tier A (I4 v1.24): first contemporary record 23 (the Eastern Han records used by the Hou '
                     'Hanshu). English Wikipedia has no article on him; zhwiki and the Hou Hanshu were read.',
          'note_zh': '自李宪自称淮南王（更始元年，23年；《后汉书》卷十二：更始元年，自称淮南王）起：李宪为新朝庐江属令、连率，破江贼王州公，莽败据郡自守（I3，S86 D1 a）。'
                     '27年自立为天子，“置公卿百官，拥九城，众十余万”。28年秋光武幸寿春，遣马成围舒；建武六年（30年）正月城破，李宪亡走，为其军士帛意所杀而止。'
                     '证据等级A（I4 v1.24）：最早同时代记载为23年（《后汉书》所据东汉记录）。英文维基无此人条目；据中文维基与《后汉书》。'},
    phases=[P(23, 30, 'Li Xian\'s Huainan', '李宪淮南时期', 'Short phase: the whole polity. From Li Xian\'s royal title (23): his imperial proclamation (27) and the siege of Shu (28–30), until the fall of Shu (30).',
              '短阶段：政权全期。自李宪称王（23年）起：称帝（27年），舒城被围（28—30年），至城破（30年）。')],
    src='zhwiki;' + HHS12, reason='S86 C047 (D1 a: I3)')
attr(LX, 'capital', 'place.shu_lujiang', 'seat', 23, 30, src='zhwiki;' + HHS12)
attr(LX, 'government_type', 'gov.mon.absolute', '', 23, 30, nen='A king, then an emperor with ministers and officials', nzh='先称王，后称帝，置公卿百官')
han_attrs(LX, 23, 30, 'zhwiki;' + HHS12)
add(LX, 'Li Xian', '李宪', s=23, e=27, alt_en='King of Huainan', alt_zh='淮南王', src='zhwiki;' + HHS12,
    nen='From Xuchang; Xin\'s governor (lianshuai) of Lujiang, took the title King of Huainan (23)', nzh='颍川许昌人；新朝庐江连率，23年自称淮南王')
add(LX, 'Li Xian', '李宪', s=27, e=30, title='title.emperor', alt_en='Emperor Li Xian', alt_zh='天子李宪', src='zhwiki;' + HHS12 + ';' + HHS1,
    nen='Proclaimed himself emperor (27); killed by his soldier Bo Yi after the fall of Shu (30)', nzh='27年自立为天子；30年舒城破后为军士帛意所杀')

# ================================================================== 5. Qin Feng's Chuli
QF = newp('qin_feng', fields={'name_en': 'Chuli', 'name_zh': '楚黎', 'qualifier_en': 'Qin Feng', 'qualifier_zh': '秦丰', 'present_day_codes': 'CHN',
                              'founder_en': 'Qin Feng', 'founder_zh': '秦丰', 'evidence_tier': 'A'},
    span={'start': '24', 'end': '29', 'certainty': 'probable', 'source': 'zhwiki;' + HHS1,
          'note_en': 'From Qin Feng\'s assumption of the title King of Chuli (2nd year of Gengshi, 24; Hou Hanshu ch. 1a: 秦丰自号楚黎王) (I3, S86 D1 a). '
                     'Nominal start: 21, when the county clerk of Ruo rose and held Liqiu. By 26 he held twelve counties of the Nan commandery around '
                     'Liqiu and Yicheng; he made Yan Cen and Tian Rong his sons-in-law. Cen Peng defeated him at Liqiu (27); Zhu You besieged Liqiu from 28, '
                     'and in the 6th month of Jianwu 5 (29) Qin Feng surrendered with his family and was executed at Luoyang. Evidence tier A (I4 v1.24): '
                     'first contemporary record 24 (the Eastern Han records used by the Hou Hanshu). English Wikipedia has no article on him; zhwiki '
                     '(citing the Hou Hanshu biographies of Zhu You and Cen Peng) and the Hou Hanshu annals were read.',
          'note_zh': '自秦丰自号楚黎王（更始二年，24年；《后汉书·光武帝纪上》：秦丰自号楚黎王）起（I3，S86 D1 a）。名义起始：21年，邔县县吏秦丰起兵，据黎丘。'
                     '至26年领有南郡黎丘、宜城一带十二县；招延岑、田戎为婿。27年岑彭破之于黎丘；28年起朱祐围黎丘，建武五年（29年）六月秦丰携家属肉袒出降，'
                     '押送洛阳处死而止。证据等级A（I4 v1.24）：最早同时代记载为24年（《后汉书》所据东汉记录）。英文维基无此人条目；据中文维基（引《后汉书》朱祐传、岑彭传）'
                     '与《后汉书》本纪。'},
    phases=[P(24, 29, 'Kingdom of Chuli', '楚黎国', 'Short phase: the whole polity. From Qin Feng\'s royal title (24): twelve counties around Liqiu, Cen Peng\'s campaign (27) and Zhu You\'s siege (28–29), until his surrender (29).',
              '短阶段：政权全期。自秦丰称王（24年）起：据黎丘一带十二县，岑彭来攻（27年），朱祐围城（28—29年），至其出降（29年）。')],
    src='zhwiki;' + HHS1, reason='S86 C047 (D1 a: I3)')
attr(QF, 'capital', 'place.liqiu', 'seat', 24, 29, src='zhwiki;' + HHS1)
attr(QF, 'government_type', 'gov.mon', '', 24, 29, nen='A self-styled king with his own generals and a chancellor (相); nothing more specific is attested', nzh='自号之王，置将帅及相；未见更具体之记载')
han_attrs(QF, 24, 29, 'zhwiki;' + HHS1)
add(QF, 'Qin Feng', '秦丰', s=24, e=29, alt_en='King of Chuli', alt_zh='楚黎王', src='zhwiki;' + HHS1,
    nen='A county clerk of Ruo who studied law at Chang\'an; rose in 21; surrendered at Liqiu and was executed at Luoyang (29)', nzh='邔县人，游学长安习律令，为县吏；21年起兵；29年于黎丘出降，押至洛阳处死')

# ================================================================== 6. Zhang Bu's Qi and Dong Xian's Haixi
ZB = newp('zhang_bu', fields={'name_en': 'Qi', 'name_zh': '齐', 'qualifier_en': 'Zhang Bu', 'qualifier_zh': '张步', 'present_day_codes': 'CHN',
                              'founder_en': 'Zhang Bu', 'founder_zh': '张步', 'evidence_tier': 'A'},
    span={'start': '27', 'end': '29', 'certainty': 'probable', 'source': 'enwiki;' + HHS12 + ';' + HHS1,
          'note_en': 'From Zhang Bu\'s acceptance of the title King of Qi from Liu Yong, when he killed Liu Xiu\'s envoy Fu Long (27; Hou Hanshu ch. 1a: 刘永立 '
                     '董宪为海西王，张步为齐王) (I3: recognised as a state; S86 D1 a). Nominal start: c. 23, when he made himself "Five Majestic General" and '
                     'held Langya; from c. 24 he was Liu Yong\'s General Who Supports Han and conquered twelve commanderies of Qing province, with his '
                     'capital at Ju. After Liu Yong\'s death (27) he declined to recognise Liu Yu as emperor; he allied with Peng Chong. Geng Yan '
                     'defeated him at Linzi (late 29); Zhang Bu killed Su Mao and surrendered (29) and was made Marquis of Anqiu; he was killed fleeing to '
                     'the sea in 32. A king named by a rival emperor, not appointed from outside: his own conquests and army (I5 V1–V3 met; the title '
                     'link is recorded as a nominal vassal_of Liu Yong\'s Han, 27). Evidence tier A (I4 v1.24): first contemporary record 27 (the Eastern '
                     'Han records used by the Hou Hanshu).',
          'note_zh': '自张步受刘永所封齐王、杀刘秀使者伏隆（27年；《后汉书·光武帝纪上》：刘永立董宪为海西王，张步为齐王）起（I3：被承认为国；S86 D1 a）。'
                     '名义起始：约23年，张步自为五威将军，据琅邪；约24年起为刘永之辅汉大将军，攻下青州十二郡，治剧。27年刘永死后不肯尊刘纡为天子；与彭宠结盟。'
                     '29年末耿弇破之于临淄；张步斩苏茂而降（29年），封安丘侯；32年欲入海，被杀。受敌对皇帝封王，而非外来委派：以自身兵力攻取其地（合于I5 V1—V3；'
                     '封号关系记为对刘永之汉名义上之vassal_of，27年）。证据等级A（I4 v1.24）：最早同时代记载为27年（《后汉书》所据东汉记录）。'},
    phases=[P(27, 29, 'Kingdom of Qi under Zhang Bu', '张步齐国', 'Short phase: the whole polity. From Zhang Bu\'s royal title (27): twelve commanderies of Qing province, until Geng Yan\'s campaign and his surrender (29).',
              '短阶段：政权全期。自张步受封齐王（27年）起：据青州十二郡，至耿弇来攻，张步出降（29年）。')],
    src='enwiki;' + HHS12, reason='S86 C047 (D1 a: I3)')
attr(ZB, 'capital', 'place.ju_beihai', 'seat', 27, 29, src='enwiki;' + HHS12)
attr(ZB, 'government_type', 'gov.mon', '', 27, 29, nen='A king; his brothers held his generalships and commanderies; a plan to make himself Duke Who Settles Han with a full court was dropped on Wang Hong\'s advice',
     nzh='为王；诸弟分掌将军与郡守；欲自为定汉公、置百官，从王闳谏而止')
han_attrs(ZB, 27, 29, 'enwiki;' + HHS12)
add(ZB, 'Zhang Bu', '张步', s=27, e=29, alt_en='King of Qi', alt_zh='齐王', src='enwiki;' + HHS12 + ';' + HHS1,
    nen='Courtesy name Wengong, of Langya; King of Qi by Liu Yong\'s grant (27); surrendered to Liu Xiu (29), killed in 32', nzh='字文公，琅邪不其人；27年受刘永封齐王；29年降刘秀，32年被杀')
d.add_relation(ZB, LY, 'vassal_of', start=27, end=27, certainty='probable', source='enwiki;' + HHS12, note_en='Nominal: a royal title from Liu Yong, who died the same year', note_zh='名义上：受刘永封王，刘永同年死')

DX = newp('dong_xian', fields={'name_en': 'Haixi', 'name_zh': '海西', 'qualifier_en': 'Dong Xian', 'qualifier_zh': '董宪', 'present_day_codes': 'CHN',
                               'founder_en': 'Dong Xian', 'founder_zh': '董宪', 'evidence_tier': 'A'},
    span={'start': '27', 'end': '30', 'certainty': 'probable', 'source': 'zhwiki;' + HHS12 + ';' + HHS1,
          'note_en': 'From Dong Xian\'s title King of Haixi, granted by Liu Yong in the 2nd month of 27 (Hou Hanshu ch. 1a) (I3: recognised as a state; S86 '
                     'D1 a). Nominal start: c. 23, when the former Chimei commander held the Donghai commandery; from c. 24 he was Liu Yong\'s General Who '
                     'Assists Han. After Liu Yong\'s death he was the main power of the east: he retook Lanling (28), sheltered Liu Yu, Su Mao and Jiao '
                     'Qiang and was joined by the rebel Pang Meng (29). Liu Xiu defeated him at Changlü (29); he fled to Tan and then to Qu, which Wu Han '
                     'took in the 2nd month of 30; ends 30, when Han Zhan killed him at Fangyu as he tried to surrender (Hou Hanshu ch. 12). A king '
                     'named by a rival emperor, with his own army and wars (I5 V1–V3 met; the title link is a nominal vassal_of Liu Yong\'s Han, '
                     '27–29). Evidence tier A (I4 v1.24): first contemporary record 27 (the Eastern Han records used by the Hou Hanshu). English Wikipedia '
                     'has no article on him; zhwiki and the Hou Hanshu were read.',
          'note_zh': '自董宪受刘永封海西王（27年二月；《后汉书·光武帝纪上》）起（I3：被承认为国；S86 D1 a）。名义起始：约23年，原赤眉别校董宪据东海郡；约24年起为刘永之翼汉大将军。'
                     '刘永死后为东方之主要势力：28年夺回兰陵，收容刘纡、苏茂、佼彊，29年叛将庞萌来附。29年光武帝破之于昌虑；走郯，再走朐，30年二月吴汉拔朐；'
                     '同年于方与欲降，为韩湛所斩而止（《后汉书》卷十二）。受敌对皇帝封王，自有兵力与战事（合于I5 V1—V3；封号关系记为对刘永之汉名义上之vassal_of，27—29年）。'
                     '证据等级A（I4 v1.24）：最早同时代记载为27年（《后汉书》所据东汉记录）。英文维基无此人条目；据中文维基与《后汉书》。'},
    phases=[P(27, 30, 'Dong Xian\'s Haixi', '董宪海西时期', 'Short phase: the whole polity. From Dong Xian\'s royal title (27): Lanling retaken (28), Pang Meng\'s rebellion and Liu Xiu\'s campaign (29), until the fall of Qu and his death (30).',
              '短阶段：政权全期。自董宪受封（27年）起：夺回兰陵（28年），庞萌来附，光武亲征（29年），至朐城陷落，董宪被杀（30年）。')],
    src='zhwiki;' + HHS12, reason='S86 C047 (D1 a: I3)')
attr(DX, 'capital', 'place.tan', 'seat', 27, 29, cert='probable', src='zhwiki;' + HHS12, nen='Tan, seat of the Donghai commandery, until Wu Han took it (29); then Qu', nzh='郯，东海郡治，至29年为吴汉所拔；其后据朐')
attr(DX, 'government_type', 'gov.mon', '', 27, 30, nen='A king leading a coalition of commanders', nzh='统率诸将之王')
han_attrs(DX, 27, 30, 'zhwiki;' + HHS12)
add(DX, 'Dong Xian', '董宪', s=27, e=30, alt_en='King of Haixi', alt_zh='海西王', src='zhwiki;' + HHS12 + ';' + HHS1,
    nen='Of Donghai; a Chimei commander who defeated Xin\'s Lian Dan (22); King of Haixi by Liu Yong\'s grant (27); killed at Fangyu (30)', nzh='东海人；原赤眉别校，22年破新将廉丹；27年受刘永封海西王；30年于方与被杀')
d.add_relation(DX, LY, 'vassal_of', start=27, end=29, certainty='disputed', source='zhwiki;' + HHS12,
               note_en='Nominal: a royal title from Liu Yong; after 27 Dong Xian sheltered Liu Yu rather than obeyed him', note_zh='名义上：受刘永封王；27年后董宪实为刘纡之庇护者')

# ================================================================== 7. Wei Xiao (D3)
WX = None
if SW['D3'] == 'a':
    WX = newp('wei_xiao', fields={'name_en': 'Xizhou', 'name_zh': '西州', 'qualifier_en': 'Wei Xiao', 'qualifier_zh': '隗嚣', 'present_day_codes': 'CHN',
                                  'founder_en': 'Wei Xiao', 'founder_zh': '隗嚣', 'evidence_tier': 'A'},
        span={'start': '25', 'end': '34', 'certainty': 'probable', 'source': 'zhwiki;' + HHS13 + ';' + HHS1,
              'note_en': 'From Wei Xiao\'s flight from Gengshi\'s court back to Tianshui, where he "gathered his followers again, held his old lands and '
                         'called himself Supreme General of the Western Province" (25; Hou Hanshu ch. 13). I3 is met on two grounds (S86 D1 a; S104 D3 a): '
                         'he had proclaimed a regime with its own era name (Hanfu, 23) before submitting to Gengshi, and from 27 Liu Xiu wrote to him '
                         '"with the courtesy for a rival state" (用敌国之仪); he held Tianshui, Longxi and neighbouring commanderies with his own court '
                         '(Fang Wang, Ma Yuan, Wang Yuan). Nominal start: 23 (the Hanfu proclamation at Pingxiang, with an ancestral temple for the Han '
                         'emperors). He nominally accepted Liu Xiu\'s title Grand General of the Western Province (26), broke with Han in 30 and became '
                         'Gongsun Shu\'s vassal as King of Shuoning (31). He died in the 1st month of 33; Wang Yuan and Zhou Xiang made his son Wei Chun '
                         'king. Ends 34, when Lai Xi took Luomen and Wei Chun surrendered (10th month; "Longyou was pacified", Hou Hanshu ch. 1b). '
                         'Unlike Dou Rong of Hexi, who used Han titles and submitted in 29, Wei Xiao ruled as a rival power. Evidence tier A (I4 v1.24): '
                         'first contemporary record 25 (his proclamation of 23 is quoted in the Hou Hanshu). English Wikipedia has no article on him; zhwiki '
                         'and the Hou Hanshu were read.',
              'note_zh': '自隗嚣自更始朝逃归天水，“复招聚其众，据故地，自称西州上将军”（25年；《后汉书》卷十三）起。合于I3有二（S86 D1 a；S104 D3 a）：'
                         '其于归更始前曾建复汉年号（23年）号令郡国；27年起刘秀致书“用敌国之仪”；据天水、陇西及邻郡，自有僚属（方望、马援、王元）。'
                         '名义起始：23年（于平襄建复汉年号，立汉高庙）。26年名义上受刘秀西州大将军之号，30年与汉决裂，31年称臣于公孙述，受封朔宁王。'
                         '33年正月卒；王元、周宗立其子隗纯为王。34年十月来歙等破落门，隗纯降，“陇右平”（《后汉书》卷一下）而止。与河西窦融（用汉官号，29年归附）不同，'
                         '隗嚣以敌国自处。证据等级A（I4 v1.24）：最早同时代记载为25年（其23年檄文见《后汉书》）。英文维基无此人条目；据中文维基与《后汉书》。'},
        phases=[P(25, 34, 'Wei Xiao\'s Western Province', '隗嚣西州时期',
                  'Short phase: the whole polity. From Wei Xiao\'s return to Tianshui (25): nominal friendship with Liu Xiu, the break of 30 and vassalage to Gongsun Shu (31), until Wei Chun\'s surrender (34).',
                  '短阶段：政权全期。自隗嚣归天水（25年）起：名义上与刘秀交好，30年决裂，31年称臣于公孙述，至隗纯出降（34年）。')],
        src='zhwiki;' + HHS13, reason='S86 C047 (D1 a: I3; S104 D3 a)')
    d.add_name(WX, 'official', 'Shuoning', '朔宁', start=31, end=34, source='zhwiki;' + HHS13, note_en='Wei Xiao\'s kingdom as Gongsun Shu\'s vassal', note_zh='隗嚣称臣于公孙述后之王号')
    attr(WX, 'capital', 'place.ji_tianshui', 'seat', 25, 34, cert='probable', src='zhwiki;' + HHS13, nen='Ji in Tianshui; in 32 Wei Xiao withdrew to Xicheng', nzh='天水冀县；32年隗嚣退守西城')
    attr(WX, 'government_type', 'gov.military', '', 25, 34, nen='A general ruling with a council of generals and advisers; a vassal king of Chengjia from 31', nzh='将军与诸将、谋士共治；31年起为成家之藩王')
    han_attrs(WX, 25, 34, 'zhwiki;' + HHS13)
    add(WX, 'Wei Xiao', '隗嚣', s=25, e=31, title='title.dajiangjun', alt_en='Supreme General of the Western Province', alt_zh='西州上将军', src='zhwiki;' + HHS13,
        nen='Courtesy name Jimeng, of Chengji in Tianshui; Supreme General of the Hanfu regime (23), Gengshi\'s Grandee Secretary (24–25); nominally Liu Xiu\'s Grand General of the Western Province (26–30)',
        nzh='字季孟，天水成纪人；复汉之上将军（23年），更始御史大夫（24—25年）；26—30年名义上为刘秀之西州大将军')
    add(WX, 'Wei Xiao', '隗嚣', s=31, e=33, alt_en='King of Shuoning', alt_zh='朔宁王', src='zhwiki;' + HHS13 + ';' + HHS1,
        nen='Made King of Shuoning by Gongsun Shu (31); died "ill and starving, in anger" (1st month of 33)', nzh='31年公孙述立为朔宁王；33年正月病且饿，恚愤而死')
    add(WX, 'Wei Chun', '隗纯', s=33, e=34, alt_en='King of Shuoning', alt_zh='朔宁王', src='zhwiki;' + HHS13 + ';' + HHS1,
        nen='Son of Wei Xiao; made king by Wang Yuan and Zhou Zong (33); surrendered at Luomen (34); killed fleeing to the Xiongnu (42)', nzh='隗嚣之子；33年王元、周宗立之为王；34年于落门出降；42年亡入胡，被诛')
    d.add_relation(WX, CHENGJIA, 'vassal_of', start=31, end=34, source='zhwiki;' + HHS13, note_en='King of Shuoning under Gongsun Shu, with Chengjia troops as support', note_zh='公孙述所封朔宁王，成家遣兵为援')

# ================================================================== 8. optional adds (D4 b, D5 b, D6 b)
LF = CM = PM = None
if SW['D4'] == 'b':
    LF = newp('lu_fang', fields={'name_en': 'Han', 'name_zh': '汉', 'qualifier_en': 'Lu Fang', 'qualifier_zh': '卢芳', 'present_day_codes': 'CHN',
                                 'founder_en': 'Lu Fang', 'founder_zh': '卢芳', 'evidence_tier': 'A'},
        span={'start': '29', 'end': '36', 'certainty': 'disputed', 'source': 'zhwiki;' + HHS12 + ';' + HHS1,
              'note_en': 'From Lu Fang\'s entry into the frontier with Li Xing and Min Kan and his capital at Jiuyuan (29), holding Wuyuan, Shuofang, Yunzhong, '
                         'Dingxiang and Yanmen with his own governors (12th month of 29: 卢芳自称天子于九原). He claimed to be a great-grandson of Emperor Wu '
                         '(Liu Wenbo) and had been made Emperor of Han by the Xiongnu shanyu (c. 26); I3 counts from the first government holding territory '
                         '(I3 case note, S32). Ends 36, when his general Sui Yu took Jiuyuan and he fled to the Xiongnu (S104 D4 b). Evidence tier A.',
              'note_zh': '自卢芳与李兴、闵堪入塞，都九原（29年），据五原、朔方、云中、定襄、雁门五郡，并置守令（29年十二月：卢芳自称天子于九原）起。其诈称汉武帝曾孙刘文伯，'
                         '约26年为匈奴单于立为汉帝；依I3案例说明（S32）自始据领土之政府起算。36年其将随昱据九原，卢芳亡入匈奴而止（S104 D4 b）。证据等级A。'},
        phases=[P(29, 36, 'Lu Fang at Jiuyuan', '卢芳都九原时期', 'Short phase: the whole polity. From Lu Fang\'s capital at Jiuyuan (29) until he fled to the Xiongnu (36).', '短阶段：政权全期。自卢芳都九原（29年）至亡入匈奴（36年）。')],
        src='zhwiki;' + HHS12, reason='S104 D4 b')
    attr(LF, 'capital', 'place.jiuyuan', 'seat', 29, 36, src='zhwiki;' + HHS12)
    attr(LF, 'government_type', 'gov.mon.absolute', '', 29, 36)
    han_attrs(LF, 29, 36, 'zhwiki;' + HHS12)
    add(LF, 'Lu Fang', '卢芳', s=29, e=36, title='title.emperor', alt_en='Liu Wenbo', alt_zh='刘文伯', src='zhwiki;' + HHS12)
    d.add_relation(LF, XIONGNU, 'vassal_of', start=29, end=36, source=HHS12, note_en='Installed and supported by the shanyu', note_zh='单于所立并支持')
if SW['D5'] == 'b':
    CM = newp('chimei', fields={'name_en': 'Han', 'name_zh': '汉', 'qualifier_en': 'Jianshi', 'qualifier_zh': '建世', 'present_day_codes': 'CHN',
                                'founder_en': 'Fan Chong', 'founder_zh': '樊崇', 'evidence_tier': 'A'},
        span={'start': '25', 'end': '27', 'certainty': 'disputed', 'source': 'enwiki;' + HHS1,
              'note_en': 'From the Chimei leaders\' enthronement of Liu Penzi as emperor with the era name Jianshi (6th month of 25), through their capture of '
                         'Chang\'an (9th month of 25), to their surrender to Liu Xiu at Yiyang (1st month of 27) (S104 D5 b).',
              'note_zh': '自赤眉诸帅立刘盆子为帝、建元建世（25年六月）起，经攻入长安（25年九月），至于宜阳降刘秀（27年正月）而止（S104 D5 b）。'},
        phases=[P(25, 27, 'Jianshi court of the Chimei', '赤眉建世朝', 'Short phase: the whole polity. From Liu Penzi\'s enthronement (25) to the surrender at Yiyang (27).', '短阶段：政权全期。自刘盆子即位（25年）至宜阳之降（27年）。')],
        src='enwiki;' + HHS1, reason='S104 D5 b')
    attr(CM, 'capital', 'place.changan', 'seat', 25, 26, src='enwiki;' + HHS1)
    attr(CM, 'government_type', 'gov.military', '', 25, 27, nen='A puppet emperor under the Chimei generals (Fan Chong, Xu Xuan)', nzh='赤眉诸帅（樊崇、徐宣）所立之傀儡皇帝')
    han_attrs(CM, 25, 27, 'enwiki;' + HHS1)
    add(CM, 'Liu Penzi', '刘盆子', s=25, e=27, title='title.emperor', alt_en='Jianshi Emperor', alt_zh='建世帝', src='enwiki;' + HHS1)
if SW['D6'] == 'b':
    PM = newp('pang_meng', fields={'name_en': 'Dongping', 'name_zh': '东平', 'qualifier_en': 'Pang Meng', 'qualifier_zh': '庞萌', 'present_day_codes': 'CHN',
                                   'founder_en': 'Pang Meng', 'founder_zh': '庞萌', 'evidence_tier': 'A'},
        span={'start': '29', 'end': '30', 'certainty': 'disputed', 'source': 'enwiki;' + HHS12,
              'note_en': 'From Pang Meng\'s rebellion against Liu Xiu and his title King of Dongping (3rd month of 29) until his death at Fangyu (30) (S104 D6 b).',
              'note_zh': '自庞萌叛刘秀、自号东平王（29年三月）至死于方与（30年）（S104 D6 b）。'},
        phases=[P(29, 30, 'Pang Meng\'s Dongping', '庞萌东平时期', 'Short phase: the whole polity. From Pang Meng\'s rebellion (29) to his death (30).', '短阶段：政权全期。自庞萌叛汉（29年）至其被杀（30年）。')],
        src='enwiki;' + HHS12, reason='S104 D6 b')
    attr(PM, 'government_type', 'gov.military', '', 29, 30)
    han_attrs(PM, 29, 30, 'enwiki;' + HHS12)
    add(PM, 'Pang Meng', '庞萌', s=29, e=30, alt_en='King of Dongping', alt_zh='东平王', src='enwiki;' + HHS12)
    d.add_relation(PM, DX, 'vassal_of', start=29, end=30, certainty='disputed', source=HHS12, note_en='Joined Dong Xian', note_zh='附董宪')

# ================================================================== 9. exclusions (standards §2a; S86 D1 a sweep of 23–36)
if SW['D3'] == 'b':
    X(name_en='Xizhou (Wei Xiao)', name_zh='西州（隗嚣）', start=25, end=34, outcome='i3', related_polity_id=CHENGJIA, source='zhwiki;' + HHS13,
      reason_en='Wei Xiao ruled Tianshui and Longxi as Supreme General of the Western Province under nominal Han titles and proclaimed no state before he '
                'became Gongsun Shu\'s vassal King of Shuoning (31–34); treated as Dou Rong (S104 D3 b)',
      reason_zh='隗嚣以西州上将军、汉之名义官号统治天水、陇西，至31年称臣公孙述受封朔宁王前未尝称国；同窦融处理（S104 D3 b）')
if SW['D4'] == 'a':
    X(name_en='Han (Lu Fang)', name_zh='汉（卢芳）', start=29, end=36, outcome='i2_t3', related_polity_id=XIONGNU, source='zhwiki;' + HHS12 + ';' + HHS1,
      reason_en='Lu Fang, posing as Liu Wenbo, great-grandson of Emperor Wu, was made Emperor of Han by the Xiongnu shanyu (c. 26) and brought into the '
                'frontier by them (29); he ruled five frontier commanderies from Jiuyuan with Xiongnu troops until he fled back to them (36): a state '
                'created and maintained by a patron that installed its ruler from outside (I2 T3; S104 D4 a). Made King of Dai by Han (40), he '
                'rebelled again and died among the Xiongnu',
      reason_zh='卢芳诈称汉武帝曾孙刘文伯，约26年为匈奴单于立为汉帝，29年由匈奴送入塞内；以匈奴兵据九原及五郡，至36年复亡入匈奴：由庇护者自外扶立并维持之国（I2 T3；'
                'S104 D4 a）。40年受汉封代王，旋复叛，死于匈奴')
if SW['D5'] == 'a':
    X(name_en='Han (Jianshi, the Chimei court)', name_zh='汉（建世，赤眉）', start=25, end=27, outcome='i3', related_polity_id=EHAN, source='enwiki;' + HHS1,
      reason_en='The Chimei made Liu Penzi emperor (era Jianshi, 6th month of 25) and took Chang\'an (9th month of 25), but they lived by plunder: they '
                'left Chang\'an for Anding in 26, returned and abandoned it again, and surrendered at Yiyang (1st month of 27). A roving army that held '
                'no defined territory for about a year (I3; S86 D1 a; S104 D5 a)',
      reason_zh='赤眉立刘盆子为帝（建世，25年六月），25年九月入长安，然以掳掠为生：26年弃长安西走安定，复还又弃之，27年正月降于宜阳。流动之军，未据有确定领土约一年'
                '（I3；S86 D1 a；S104 D5 a）')
if SW['D6'] == 'a':
    X(name_en='Dongping (Pang Meng)', name_zh='东平（庞萌）', start=29, end=30, outcome='i3', related_polity_id=EHAN, source='enwiki;' + HHS12 + ';' + HHS1,
      reason_en='Liu Xiu\'s general Pang Meng rebelled (3rd month of 29) and styled himself King of Dongping, but after the defeat at Taocheng (summer 29) he '
                'fought on as Dong Xian\'s ally without territory of his own until both were killed (30) (I3; S104 D6 a)',
      reason_zh='刘秀之平狄将军庞萌于29年三月叛，自号东平王；夏于桃城败后，作为董宪之盟军转战，无自有领土，至30年与董宪俱被杀（I3；S104 D6 a）')
X(name_en='Hexi (Dou Rong)', name_zh='河西（窦融）', start=23, end=29, outcome='i3', related_polity_id=EHAN, source='zhwiki;' + HHS1,
  reason_en='Dou Rong ruled the five Hexi commanderies as General-in-Chief of Hexi under Han titles; he proclaimed no state and submitted to Liu Xiu (29) (I3: as '
            'Zhang Lu, S103)',
  reason_zh='窦融以河西五郡大将军之汉官号统治河西五郡，未尝称国，29年归附刘秀（I3：同张鲁，S103）')
X(name_en='Han (Wang Lang)', name_zh='汉（王郎）', start=23, end=24, outcome='i3', related_polity_id=GENGSHI, source='enwiki;' + HHS12 + ';' + HHS1,
  reason_en='The diviner Wang Chang, posing as Liu Ziyu, son of Emperor Cheng, was made emperor at Handan (12th month of Gengshi 1, January 24); Liu Xiu took '
            'Handan in the 5th month of 24 and he was killed: about five months (I3)',
  reason_zh='卜者王昌诈称汉成帝子刘子舆，更始元年十二月（24年1月）立为天子于邯郸；24年五月刘秀拔邯郸，王郎被杀：约五个月（I3）')
X(name_en='Liu Wang', name_zh='刘望', start=23, end=23, outcome='i3', related_polity_id=GENGSHI, source='zhwiki;houhanshu_ws',
  reason_en='The Marquis of Zhongwu rose in Runan, proclaimed himself emperor (8th month of 23) with Yan You and Chen Mao as ministers, and was killed by '
            'Gengshi\'s general Liu Xin in the 10th month: about two months (I3)',
  reason_zh='锺武侯刘望起兵汝南，23年八月称天子，以严尤为大司马、陈茂为丞相；十月为更始将刘信所杀：约两个月（I3）')
X(name_en='Liu Ying (Fang Wang\'s Han)', name_zh='刘婴（方望所立）', start=25, end=25, outcome='i3', related_polity_id=GENGSHI, source='enwiki;' + HHS1,
  reason_en='Fang Wang made the former Ruzi Ying emperor at Linjing (1st month of 25); Gengshi\'s chancellor Li Song killed them within weeks (I3)',
  reason_zh='方望立前孺子刘婴为天子于临泾（25年正月）；数周内为更始丞相李松所斩（I3）')
X(name_en='Wu\'an (Yan Cen)', name_zh='武安（延岑）', start=26, end=26, outcome='i3', related_polity_id=CHENGJIA, source='zhwiki;' + HHS1,
  reason_en='Yan Cen took Nanzheng and called himself King of Wu\'an (2nd month of 26) but was driven out of Hanzhong within months; he then roved through '
            'Guanzhong and Nanyang and served Qin Feng and Gongsun Shu (I3)',
  reason_zh='延岑据南郑，26年二月自称武安王，数月内即被逐出汉中；其后转战关中、南阳，先后依附秦丰、公孙述（I3）')
X(name_en='Yiling (Tian Rong)', name_zh='夷陵（田戎）', start=23, end=29, outcome='i3', related_polity_id=CHENGJIA, source='zhwiki;' + HHS1,
  reason_en='Tian Rong held Yiling as "General Who Sweeps the Land" (23) and is said to have called himself King Cheng of Zhou; no state with a court is '
            'recorded, he joined Qin Feng (28) and fled to Gongsun Shu (29) (I3)',
  reason_zh='田戎据夷陵，自称扫地大将军（23年），或云再自称周成王；未见有朝廷之国家记载，28年附秦丰，29年奔公孙述（I3）')

# ================================================================== 10. events (§4a)
ev('King Xuan\'s campaign against Xu', '周宣王征徐', 'evt.war', -822, -822, [(XU, 'party', 'phase' if XA else 'start'), (WZHOU, 'party')],
   'King Xuan of Zhou led an army with the states of Shandong against Xu and the Huaiyi; the Shijing ode "Changwu" celebrates the submission of the Xu.',
   '周宣王会同山东诸侯征徐及淮夷；《诗·大雅·常武》颂徐方来庭。', src='enwiki;zhwiki', start_precision='circa', certainty='disputed')
ev('Battle of Loulin', '娄林之战', 'evt.battle', -645, -645, [(XU, 'party', 'phase'), (CHU, 'party')],
   'Chu defeated Xu and the relief army of Qi\'s allies at Loulin; Xu was severely weakened and fell under Chu\'s influence.',
   '楚败徐及齐所率救徐之师于娄林；徐自此大衰，渐受楚制。', src='enwiki;zhwiki')
ev('Wu conquest of Xu', '吴灭徐', 'evt.annexation', -512, -512, [(XU, 'affected', 'end'), (WU, 'party')],
   'King Helü of Wu dammed the hills to flood the Xu capital; King Zhangyu surrendered and went into exile in Chu.',
   '吴王阖闾防山以水之，灭徐；徐子章禹降，奔楚。', src='enwiki;zuozhuan_zhao_ws')
ev('Liu Yong\'s proclamation as emperor', '刘永称帝', 'evt.independence', 25, 25, [(LY, 'party', '' if LYA else 'start'), (GENGSHI, 'affected')],
   'After the Chimei overthrew the Gengshi Emperor, Liu Yong, King of Liang, proclaimed himself emperor of Han at Suiyang.',
   '赤眉推翻更始帝后，梁王刘永于睢阳自称天子。', src='enwiki;' + HHS12)
ev('Peng Chong\'s capture of Ji', '彭宠陷蓟城', 'evt.independence', 27, 27, [(PC, 'party', 'start'), (EHAN, 'affected')],
   'Peng Chong took Ji from the governor Zhu Fu and made himself King of Yan, allied with the Xiongnu and Zhang Bu.',
   '彭宠攻拔蓟城，逐幽州牧朱浮，自立为燕王，结援匈奴与张步。', src='zhwiki;' + HHS1)
ev('Murder of Peng Chong', '彭宠被杀', 'evt.assassination', 29, 29, [(PC, 'affected', 'end')],
   'Three of Peng Chong\'s slaves killed him and his wife and took their heads to Liu Xiu; his officials\' kingdom under Peng Wu collapsed.',
   '彭宠为苍头子密等三人所杀，并其妻，持首诣阙；官属所立之彭午旋亦被杀。', src='zhwiki;' + HHS12)
ev('Siege of Shu (28–30)', '马成围舒', 'evt.siege', 28, 30, [(LX, 'affected', 'end'), (EHAN, 'party')],
   'Ma Cheng besieged Li Xian at Shu from the autumn of 28; the city fell in the 1st month of 30 and Li Xian was killed by his own soldier.',
   '马成自28年秋围李宪于舒；30年正月城破，李宪为其军士所杀。', src='zhwiki;' + HHS12)
ev('Siege of Liqiu', '围黎丘', 'evt.siege', 27, 29, [(QF, 'affected', 'end'), (EHAN, 'party')],
   'Cen Peng defeated Qin Feng at Liqiu (27); Zhu You besieged the town until Qin Feng surrendered with his family (6th month of 29).',
   '岑彭破秦丰于黎丘（27年）；朱祐围之，至29年六月秦丰携家属出降。', src='zhwiki;' + HHS1)
ev('Battle of Linzi (29)', '临淄之战', 'evt.battle', 29, 29, [(ZB, 'party', 'end'), (EHAN, 'party')],
   'Geng Yan killed Fei Yi at Lixia and took Linzi; Zhang Bu\'s counter-attack failed, and he killed Su Mao and surrendered.',
   '耿弇斩费邑于历下，进拔临淄；张步反攻大败，斩苏茂以降。', src='enwiki;' + HHS12)
ev('Guangwu\'s campaign against Dong Xian', '光武帝亲征董宪', 'evt.war', 29, 30,
   [(LY, 'party', 'end'), (DX, 'party', 'end'), (EHAN, 'party')] + ([(PM, 'party', 'end')] if PM else []),
   'Liu Xiu relieved Taocheng, defeated Dong Xian at Changlü and took Tan, where Liu Yu was killed (29); Wu Han took Qu (30), and Dong Xian and Pang Meng were killed.',
   '光武帝解桃城之围，破董宪于昌虑，拔郯，刘纡被杀（29年）；吴汉拔朐（30年），董宪、庞萌被杀。', src='zhwiki;' + HHS12 + ';' + HHS1)
if WX:
    ev('Han conquest of Longyou', '东汉平陇右', 'evt.invasion', 32, 34, [(WX, 'party', 'end'), (EHAN, 'party')],
       'Lai Xi seized Lüeyang (32) and Liu Xiu advanced with Dou Rong; after Wei Xiao\'s death Lai Xi took Luomen and Wei Chun surrendered (10th month of 34).',
       '来歙袭取略阳（32年），刘秀会窦融亲征；隗嚣死后，来歙破落门，隗纯降（34年十月）。', src='zhwiki;' + HHS13 + ';' + HHS1)
if LF:
    ev('Lu Fang\'s flight to the Xiongnu', '卢芳亡入匈奴', 'evt.coup', 36, 36, [(LF, 'affected', 'end')], 'His general Sui Yu held Jiuyuan against him; Lu Fang fled to the Xiongnu.', '其将随昱据九原，卢芳亡入匈奴。', src=HHS12)
if CM:
    d.link_event('E00137', CM, 'party', '', 'The Chimei took Chang\'an in Liu Penzi\'s name', '赤眉以刘盆子之名入长安', source='enwiki')
    ev('Surrender of the Chimei at Yiyang', '赤眉宜阳之降', 'evt.treaty', 27, 27, [(CM, 'affected', 'end'), (EHAN, 'party')], 'Surrounded by Liu Xiu at Yiyang, the Chimei leaders surrendered with the imperial seals.', '赤眉为光武帝围于宜阳，君臣面缚奉玺绶以降。', src=HHS1)

# ================================================================== 11. measures (§7b): one row per phase
DENS_N = 'Population estimate: an order of magnitude; every credible value gives the same grade (D11).'
DENS_Z = '人口估计：数量级；一切可信数值所得等级相同（D11）。'
REG_N = ' The registers are those of 2 CE (Hanshu, treatise on geography) as tabulated in enwiki\'s "List of provinces and commanderies of the Han dynasty"; the wars of 18–36 reduced them sharply (the empire registered 21 M in 57 against 58 M in 2).'
REG_Z = '户口数据为2年之数（《汉书·地理志》），据英文维基“汉朝州郡列表”；18—36年战乱使之锐减（57年全国著籍2100万，2年为5800万）。'
XP = ids(XU)
xa = [(35, -900, 0.4)] if XA else []
for sid, (a, y, p) in zip(XP, xa + [(30, -700, 0.35), (15, -560, 0.2)]):
    M(sid, a, y, 'estimate', 'enwiki', 'disputed', p, y, 'estimate', 'enwiki', 'disputed',
      f'Estimate: the Xu heartland in northern Jiangsu and Anhui (about {a} thousand km²); the Huaiyi states that followed Xu are not counted (§7b: allies and vassals). ' + DENS_N,
      f'估计：苏北、皖北之徐国本土（约{a}千平方公里）；随徐之淮夷诸国不计（§7b：盟国与附庸）。' + DENS_Z)
M(ids(LY)[0], 35, 25, 'estimate', 'enwiki', 'disputed', 1.5, 25, 'estimate', 'enwiki', 'disputed',
  'Estimate: 28 cities (of about 130 counties) in Liang, Jiyin, Shanyang, Pei, Chu, Huaiyang and Runan (about 35 thousand km²). Population estimate: those counties averaged about 65,000 people in 2 CE, so about 1.8 M, fewer after the wars; any credible value is under 3 M (D).' + REG_N,
  '估计：梁、济阴、山阳、沛、楚、淮阳、汝南约一百三十县中之二十八城（约3.5万平方公里）。人口估计：诸县2年平均约6.5万口，二十八城约180万，战后更少；一切可信数值均低于300万（D）。' + REG_Z)
M(ids(PC)[0], 35, 28, 'estimate', 'zhwiki', 'disputed', 0.45, 28, 'estimate', 'enwiki', 'disputed',
  'Estimate: Yuyang and Guangyang with parts of Shanggu and Youbeiping (about 35 thousand km²). Population estimate: Yuyang 264,116 and Guangyang 70,658 in 2 CE, with the parts of the other two about 0.45 M. ' + DENS_N + REG_N,
  '估计：渔阳、广阳及上谷、右北平之一部（约3.5万平方公里）。人口估计：2年渔阳264,116口、广阳70,658口，加他郡之一部约45万。' + DENS_Z + REG_Z)
M(ids(LX)[0], 20, 27, 'estimate', 'zhwiki', 'disputed', 0.35, 27, 'estimate', 'enwiki', 'disputed',
  'Estimate: nine cities of the Lujiang commandery (about 20 thousand km²). Population estimate: Lujiang had 457,333 people in 2 CE in twelve counties. ' + DENS_N + REG_N,
  '估计：庐江郡之九城（约2万平方公里）。人口估计：2年庐江郡十二县457,333口。' + DENS_Z + REG_Z)
M(ids(QF)[0], 25, 26, 'estimate', 'zhwiki', 'disputed', 0.45, 26, 'estimate', 'enwiki', 'disputed',
  'Estimate: twelve counties of the Nan commandery around Liqiu and Yicheng (about 25 thousand km²). Population estimate: the Nan commandery had 718,540 people in 2 CE in eighteen counties. ' + DENS_N + REG_N,
  '估计：南郡黎丘、宜城一带十二县（约2.5万平方公里）。人口估计：2年南郡十八县718,540口。' + DENS_Z + REG_Z)
M(ids(ZB)[0], 85, 28, 'estimate', 'enwiki', 'disputed', 3.5, 28, 'estimate', 'enwiki', 'disputed',
  'Estimate: twelve commanderies of eastern and central Shandong (Langya, Taishan, Donglai, Chengyang, Jiaodong, Gaomi, Beihai, Zichuan, Qi, Jinan and two more), about 85 thousand km² (all of Shandong is 158). Population estimate: the named commanderies registered about 5.0 M in 2 CE and the same area about 3.3 M in 140 CE; after the Chimei wars about 3.5 M (C; a value under 3 M would give D, so the grade is uncertain).' + REG_N,
  '估计：山东东部与中部十二郡（琅邪、泰山、东莱、城阳、胶东、高密、北海、菑川、齐、济南等），约8.5万平方公里（山东全省15.8万）。人口估计：诸郡2年著籍约500万，140年同一地区约330万；赤眉战乱之后约350万（C；若低于300万则为D，等级不确定）。' + REG_Z)
M(ids(DX)[0], 25, 28, 'estimate', 'zhwiki', 'disputed', 1, 28, 'estimate', 'enwiki', 'disputed',
  'Estimate: the Donghai commandery with Lanling (about 25 thousand km²). Population estimate: Donghai registered 1,559,357 people in 2 CE; about 1 M after the wars; any credible value is under 3 M (D).' + REG_N,
  '估计：东海郡及兰陵（约2.5万平方公里）。人口估计：2年东海郡1,559,357口；战后约100万；一切可信数值均低于300万（D）。' + REG_Z)
if WX:
    M(ids(WX)[0], 120, 28, 'estimate', 'zhwiki', 'disputed', 0.7, 28, 'estimate', 'enwiki', 'disputed',
      'Estimate: Tianshui, Longxi, Wudu, Jincheng and part of Anding (about 120 thousand km²; only "two commanderies" remained in 32–34). Population estimate: these registered about 1.0 M in 2 CE. ' + DENS_N + REG_N,
      '估计：天水、陇西、武都、金城及安定之一部（约12万平方公里；32—34年仅余“两郡”）。人口估计：诸郡2年著籍约100万。' + DENS_Z + REG_Z)
if LF:
    M(ids(LF)[0], 125, 30, 'estimate', 'zhwiki', 'disputed', 0.6, 30, 'estimate', 'enwiki', 'disputed',
      'Estimate: Wuyuan, Shuofang, Yunzhong, Dingxiang and Yanmen (about 125 thousand km²). Population estimate: about 1.0 M in 2 CE, far fewer after the frontier wars. ' + DENS_N + REG_N,
      '估计：五原、朔方、云中、定襄、雁门（约12.5万平方公里）。人口估计：2年约100万，边地战乱后远少于此。' + DENS_Z + REG_Z)
if CM:
    M(ids(CM)[0], 30, 26, 'estimate', 'enwiki', 'disputed', 1.2, 26, 'estimate', 'enwiki', 'disputed',
      'Estimate: the Guanzhong commanderies around Chang\'an (about 30 thousand km²), held intermittently. ' + DENS_N, '估计：长安周围关中诸郡（约3万平方公里），时据时弃。' + DENS_Z)
if PM:
    M(ids(PM)[0], 5, 29, 'estimate', 'enwiki', 'disputed', 0.2, 29, 'estimate', 'enwiki', 'disputed',
      'Estimate: the area around Taoxiang (about 5 thousand km²). ' + DENS_N, '估计：桃乡一带（约5000平方公里）。' + DENS_Z)

# ================================================================== 12. ratings (rubric v2.1, prompt rating-v1)
LE, LZ_ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
C_LE = lambda en='ordinary for its region.', zh='本地区一般水平。': G('C', LE + en, LZ_ + zh)
TECH_T = G('C', LE + 'the standard technology of the time.', LZ_ + '当时通行之技术。')
WAR_SOC = G('D', 'Famine and war in its lands during the civil wars.', '内战期间境内饥荒战乱。')
RAT = {}
XR = []
if XA:
    XR.append(dict(econ=C_LE('rice farming and copper and tin of the Huai.', '淮河流域稻作与铜锡。'),
                   mil=G('B', 'Led the Huaiyi against Zhou and raided towards its royal domain.', '率淮夷伐周，兵锋及于王畿。'),
                   cult=C_LE(), tech=G('C', 'A bronze culture of the Huai with its own styles.', '淮河流域自成风格之青铜文化。'),
                   gov=G('B', 'Headed a confederation of many Huaiyi and Dongyi states.', '为淮夷、东夷诸国联盟之长。'), soc=C_LE()))
XR.append(dict(econ=C_LE('tribute of the Huai; copper and tin.', '淮夷贡赋；铜锡。'), mil=G('C', 'Fought Zhou and Qi\'s allies; its confederation broke up.', '与周及齐之盟国交战；联盟瓦解。'),
               cult=C_LE(), tech=G('C', 'A bronze culture of the Huai with its own styles.', '淮河流域自成风格之青铜文化。'),
               gov=G('C', 'Kings of the Ying clan over a shrinking league.', '嬴姓之王统领日渐瓦解之联盟。'), soc=C_LE()))
XR.append(dict(econ=C_LE(), mil=G('D', 'Lost to Chu at Loulin; could not resist Wu (512 BCE).', '娄林败于楚；不能抵御吴（前512年）。'),
               cult=G('B', 'Fine inscribed bronzes and bells; its cultural zenith.', '精美铭文铜器与编钟；文化鼎盛。'), tech=G('C', 'Skilled bronze casting.', '精湛之青铜铸造。'),
               gov=G('C', 'A small kingdom balancing between Chu and Wu.', '周旋于楚、吴之间之小王国。'), soc=C_LE()))
RAT[XU] = XR
RAT[LY] = [dict(econ=G('D', 'War and depopulation on the eastern plain.', '东部平原战乱，人口凋零。'), mil=G('D', 'Lost Suiyang twice; its ruler killed by his own officer.', '两失睢阳；其主为部将所杀。'),
                cult=C_LE(), tech=TECH_T, gov=G('C', 'A Han claimant with a court, granting royal titles to allies.', '自置朝廷之汉室争立者，封盟友为王。'), soc=WAR_SOC)]
RAT[PC] = [dict(econ=G('C', 'Salt and iron of Yuyang traded for grain.', '以渔阳盐铁贸谷。'), mil=G('C', 'Defeated Deng Long and took Ji, with Xiongnu help.', '败邓隆，拔蓟城，得匈奴之助。'),
                cult=C_LE(), tech=TECH_T, gov=G('D', 'Its king murdered by his own slaves.', '其王为家奴所杀。'), soc=C_LE())]
RAT[LX] = [dict(econ=C_LE(), mil=G('C', 'Held nine cities and resisted a siege of over a year.', '据九城，抗围一年有余。'), cult=C_LE(), tech=TECH_T,
                gov=G('C', 'A king, then emperor, with ministers and officials.', '先王后帝，置公卿百官。'), soc=C_LE())]
RAT[QF] = [dict(econ=C_LE(), mil=G('C', 'Held twelve counties against Cen Peng for two years.', '据十二县，与岑彭相持两年。'), cult=C_LE(), tech=TECH_T, gov=C_LE(), soc=C_LE())]
RAT[ZB] = [dict(econ=C_LE('the commanderies of Qing province.', '青州诸郡。'), mil=G('C', 'Held twelve commanderies; routed by Geng Yan at Linzi.', '据十二郡；为耿弇大破于临淄。'), cult=C_LE(), tech=TECH_T,
                gov=G('C', 'A king governing through his brothers and Wang Hong.', '以诸弟及王闳治其地之王。'), soc=C_LE())]
RAT[DX] = [dict(econ=C_LE(), mil=G('C', 'Retook Lanling; beaten by Liu Xiu at Changlü.', '夺回兰陵；昌虑为光武所败。'), cult=C_LE(), tech=TECH_T, gov=C_LE(), soc=WAR_SOC)]
if WX:
    RAT[WX] = [dict(econ=C_LE('Tianshui "intact and rich", by Wang Yuan\'s account.', '王元称“天水完富”。'),
                    mil=G('C', 'Held the Long passes against Han for four years.', '据陇坻拒汉四年。'),
                    cult=G('C', 'A court of scholars; Ma Yuan served it.', '士人辐辏，马援曾仕之。'), tech=TECH_T,
                    gov=G('C', 'An organised regional government, a rival to Liu Xiu.', '组织有序之地方政权，与刘秀相抗。'), soc=C_LE())]
if LF:
    RAT[LF] = [dict(econ=C_LE(), mil=G('C', 'Raided the frontier with Xiongnu cavalry.', '以匈奴骑兵侵扰边郡。'), cult=C_LE(), tech=TECH_T, gov=G('D', 'Governors defected to Han.', '守令叛降于汉。'), soc=C_LE())]
if CM:
    RAT[CM] = [dict(econ=G('D', 'Lived by plunder; Guanzhong starved.', '以掳掠为生；关中饥馑。'), mil=G('C', 'Overthrew Gengshi; later routed.', '推翻更始；后溃败。'), cult=C_LE(), tech=TECH_T,
                    gov=G('D', 'A boy emperor under quarrelling generals.', '少年皇帝受制于纷争之将帅。'), soc=G('D', 'Famine and pillage around Chang\'an.', '长安周围饥荒劫掠。'))]
if PM:
    RAT[PM] = [dict(econ=C_LE(), mil=G('D', 'Failed before Taocheng.', '围桃城不克。'), cult=C_LE(), tech=TECH_T, gov=G('D', 'A rebel general without a state.', '无国之叛将。'), soc=C_LE())]
for pid, rows in RAT.items():
    phs = ids(pid)
    assert len(phs) == len(rows), (pid, len(phs), len(rows))
    for sid, g in zip(phs, rows):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')

d.save()
print('S104: switches', SW, 'new polities', NEW)
