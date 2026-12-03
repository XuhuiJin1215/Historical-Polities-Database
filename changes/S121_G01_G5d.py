"""S121 — S3-G01-G5d: East Asia gap-filling after 1500, part 4: the rest of the era-name sweep — the Southern Ming-area list and the Qing
era-name regimes (zhwiki 中国年号列表, tables 南明統治地區其他勢力年號 and 清朝统治地区其他势力年号, 1644–1906).
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S121-G01-G5d.md. Template: changes/S120_G01_G5c.py.

Sizing (workflow.md, gap-batch rule of S119): about 70 era-name holders are listed; 29 are tested singly (4 adds, 25 records) and the rest, plots
and risings of weeks known only from the era lists, are named in the report. The batch stays under the rule's floor in phases and rulers (6–9
phases, 10–13 ruler rows), because almost every Qing era-name regime is a rising of months; the next theme of the era (Qing-period holders of
territory without era names: Zhang Xiumei's Miao, Ma Hualong's Jinjipu, Jahangir Khoja's Kashgar and others) needs its own screen under the I1
control rule and is proposed as G5e.

Rules applied (no new rule): the S107 rule (a rebel is a polity from the year he proclaims a state: royal or imperial title, state name, or a court
with its own era; I3 at least about one year of held territory; a roving army that holds no territory fails I3, as Gao Yingxiang in S120) and the
S114 D4 a I1 control rule.

This script:
  1. Taiwan (Lin Shuangwen) 1787–1788 — add.
  2. Great Ming (Liu Lichuan), the Small Swords' Shanghai, 1853–1855 — add.
  3. Dacheng 1855–1864 — add (D1 start, D2 end; two phases under D2 a).
  4. Great Ming (Zhu Mingyue), the White Banner regime of north-east Guizhou, 1859–1868 — add (two phases).
  5. Southern Ming (P00839): rival claimants Zhu Hengjia (Guilin, 1645) and Zhu Changqing (Nan'ao, 1648) added.
  6. Li Yonghe's Shuntian (D3), Song Jipeng's Bailianchi (D4), the Kuidong Thirteen Houses (D5).
  7. Records: 22 more era-name regimes (i3) and the Republic of Formosa (i3).

Switches (recommendation first):
  D1 'a' Dacheng starts 1855 (the state, its name, era Hongde and capital Xiujing proclaimed at Xunzhou; nominal start 1854, the Foshan rising
     with the era Sitong) | 'b' starts 1854 (Chen Kai's Foshan rising: alliance master with his own era, held Foshan about six months).
  D2 'a' Dacheng ends 1864 (Huang Dingfeng kept the Hongde era and held Guixian and Qintang, retaking Xunzhou in 1862, until captured in 1864) |
     'b' ends 1861 (the fall of Xiujing and the death of Chen Kai; Huang Dingfeng's remnant in the span note).
  D3 'a' Li Yonghe's Shuntian recorded i3 (a roving army: "everywhere they passed people fled", Xiangjun zhi ch. 13; no held territory for a
     year) | 'b' added 1859–1862 (King Shuntian with the state name Great Ming Shuntian, holding the Tieshan hills of Qianwei).
  D4 'a' Song Jipeng's Bailianchi recorded i3 (a sect's fortified marsh base; like Zhang Lian in S120 D4 a) | 'b' added 1860–1863 (era Tianzong,
     officials, three years in the Bailianchi base).
  D5 'a' Kuidong Thirteen Houses recorded non_polity (an alliance of generals without a head after the Yongli Emperor's death; the Dingwu
     emperor is doubtful) | 'b' Southern Ming extended to 1664 (the Yongli generals held the Kuidong hills until the fall of Maolu Mountain).

Run from the repo root:  python changes/S121_G01_G5d.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S121_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S121')
W = 'enwiki;zhwiki'
ZW = 'zhwiki'
EA = 'reg.east_asia'
QING, SMING, TAIPING = 'P00831', 'P00839', 'P01006'
E_WHITE_LOTUS, E_TAIPING = 'E00699', 'E00712'
DATE = '2026-11-11'
QSG = {n: f'qingshigao{n}_ws' for n in (6, 8, 13, 15, 16, 18, 20, 21, 406, 408, 420, 424, 425, 430)}
XJZ12, XJZ13, RYJ13 = 'xiangjunzhi12_ws', 'xiangjunzhi13_ws', 'rouyuanji13_ws'

# ------------------------------------------------------------------ sources
WS_NOTE = 'Read in the built-in browser on 2026-11-11 through the Wikisource API'
QSG_CH = {6: 'Basic Annals 6 (Shengzu 1): the campaign of Muliama and Tuhai against "the fugitive bandits of Yunyang, Li Laiheng, Hao Yaoqi and '
             'others" (eighth month of Kangxi 2, 1663) and their report that Li Laiheng and Hao Yaoqi of Maolu Mountain "all burnt themselves; the '
             'bandits are pacified" (eighth month of Kangxi 3, 1664)',
          8: 'Basic Annals 8 (Shengzu 3): "the Taiwan rebel Zhu Yigui rose and killed the regional commander Ouyang Kai" (fifth month of Kangxi 60, '
             '1721); Shi Shipiao "pacified Taiwan and took Zhu Yigui, sent to the capital" (sixth month of 1721)',
          13: 'Basic Annals 13 (Gaozong 4): "the Shouzhang rebel Wang Lun and others plotted treason" (ninth month of Qianlong 39, 1774); "the Linqing '
              'rebels are pacified, Wang Lun burnt himself to death" (same month)',
          16: 'Basic Annals 16 (Renzong): the Hubei sect rising and the capture of Nie Jieren (second month of Jiaqing 1, 1796); "the Zhongjia Miao '
              'woman Wang Nangxian of Nanlong rose" (first month of Jiaqing 2, 1797) and the relief of Nanlong (intercalary sixth month); Qi Wangshi '
              '(Wang Congr) and Yao Zhifu threw themselves from a cliff (third month of 1798); the pirate Cai Qian at Luermen (1804) and his taking of '
              'Fengshan (first month of Jiaqing 11, 1806), retaken in the third month; "the Eight Trigrams sect rebel Li Wencheng of Hua County" and '
              'the fall of the county seat (ninth month of Jiaqing 18, 1813), Li killed at Sizhai (eleventh month) and Hua retaken (twelfth month)',
          18: 'Basic Annals 18 (Xuanzong 2): "the Yao rebel Zhao Jinlong of Jianghua rose" (second month of Daoguang 12, 1832) and was destroyed at '
              'Yangquan (fourth month); "the Jiayi rebel chief Chen Ban executed" (first month of Daoguang 13, 1833); "the Wugang rebel Lan Zhengzun '
              'and others rose" (second month of Daoguang 16, 1836)',
          15: 'Basic Annals 15 (Gaozong 6): the rising of Lin Shuangwen at Changhua (twelfth month of Qianlong 51, January 1787), his taking of '
              'Zhuluo, Zhuqian and Fengshan (1787), the capture of Lin Shuangwen (second month of Qianlong 53, 1788), of Zhuang Datian and Lin\'s '
              'execution (third month of 1788); "the Changhua rebel Chen Zhouquan and others rose and took the county seat, soon retaken" (fourth month of '
              'Qianlong 60, 1795)',
          20: 'Basic Annals 20 (Wenzong): Jirhangga\'s report that the county city of Shanghai was recovered (first month of Xianfeng 5, 1855); the '
              'Hunan army\'s recovery of Liuzhou (second month of Xianfeng 9, 1859); the capture of the Suizhou bandit chief (1856)',
          21: 'Basic Annals 21 (Muzong 1): the recovery of Xunzhou (eighth month of Xianfeng 11, 1861); "the Sichuan army took Longkong field and the '
              'bandit chief Li Yonghe was executed" (tenth month of Tongzhi 1, 1862); "the White Lotus Pond sect bandits of Shandong were pacified" '
              '(seventh month of Tongzhi 2, 1863); Lan Dashun executed (1864); "the Guangxi army took the bandit lair of Guixian; Xunzhou is '
              'cleared" (1864)',
          406: 'Biographies 193 (Luo Bingzhang): Wang Zhen took Dong\'an and killed the Guangxi bandit chief Hu Youlu (1855)',
          408: 'Biographies 195 (Wang Zhen): "Zhu Lianying (Zhu Hongying) and Hu Youlu were the strongest, each with ten thousand men, styled kings", '
               'raiding the Hunan border from Guangxi; the recapture of Guanyang and Dong\'an and Hu Youlu\'s capture (1855)',
          420: 'Biographies 207 (Xi Baotian): Jingzhuyuan, "the old lair of the sect bandits", stormed on the first day of Tongzhi 7 (January 1868), '
               'with its thirty-six neighbouring stockades',
          424: 'Biographies 211 (Zhang Kaisong): Huang Dingfeng and Zhang Gaoyou held Guixian and Yangshuo; Liu Kunyi took Qintang (1863) and '
               '"in the third year took the Tianping stockade and captured Huang Dingfeng; Guixian was pacified" (1864)',
          425: 'Biographies 212 (Qiao Songnian; Qian Dingming): "the society bandit Liu Lichuan held Shanghai", Zhou Lichun of Qingpu rose in support '
               'and took Jiading (1853)',
          430: 'Biographies 217 (Hu Zhonghe, He Shengbi, Xiao Qinggao): the Yunnan bandit Li Yonghe besieged Jingyan, held Niufudu at Fushun (1861), '
               'retreated to Longkong field at Qianwei and was taken by a feigned surrender (1862); Lan Chaozhu besieged Mianzhou'}
for n, what in QSG_CH.items():
    d.add_source(QSG[n], f'Zhao Erxun et al., Qing shi gao (清史稿), ch. {n}, ' + what.split(':')[0] + ', read on Chinese Wikisource',
                 f'https://zh.wikisource.org/wiki/清史稿/卷{n}', DATE, WS_NOTE + ': ' + what.split(': ', 1)[1])
d.add_source(XJZ12, 'Wang Kaiyun, Xiangjun zhi (湘軍志, 1881), ch. 12, The Hunan armies in Guizhou, read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/湘軍志/卷12', DATE,
             WS_NOTE + ': the sectarians of Sinan rose in three bands, the White at Sinan, the Red at Tongren and the Yellow at Sizhou (Xianfeng 8, '
             '1858); "the Miao and sectarians of Sinan and Shiqian joined to hold Jingzhuyuan" (first month of Tongzhi 2, 1863); Li Yuandu\'s long '
             'siege; Jingzhuyuan stormed by Li Yuandu and Xi Baotian (first month of Tongzhi 7, 1868), "the White and Yellow sects ... captured or '
             'killed almost to a man"')
d.add_source(XJZ13, 'Wang Kaiyun, Xiangjun zhi (湘軍志, 1881), ch. 13, The Hunan armies in Sichuan, read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/湘軍志/卷13', DATE,
             WS_NOTE + ': the Yunnan bands of Li Yonghe and Lan Dashun through Sichuan, "everywhere they passed people fled"; Hu Zhonghe besieged Li '
             'in the Tieshan hills of Qianwei (1861); Li captured at Longkong field (intercalary eighth month of Tongzhi 1, 1862): "the disorder of Lan '
             'and Li lasted four years"')
d.add_source(RYJ13, 'Wang Zhichun, Qingchao rouyuan ji (清朝柔遠記, 1879), ch. 13, read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/清朝柔遠記/卷13', DATE,
             WS_NOTE + ': "autumn, eighth month [1853]: the Cantonese Liu Lichuan rose and took Shanghai; the magistrate Yuan Zuhui died"; Liu took '
             'Chuansha, Qingpu, Nanhui, Jiading and Baoshan; his memorial styling himself a subject of Hong Xiuquan was intercepted; "spring, first '
             'month [1855]: the Jiangsu governor Jirhangga recovered Shanghai and captured and executed Liu Lichuan", with French help')

# ------------------------------------------------------------------ vocabulary
if SW['D2'] == 'a':
    d.add_term('ethnic_groups', source=W, id='eth.zhuang', en='Zhuang', zh='壮', parent='eth.tai_peoples', level='people', wikidata='',
               note_en='The Tai-speaking people of Guangxi', note_zh='广西之壮侗语民族')
    d.request_wikidata('ethnic_groups', 'eth.zhuang', 'Zhuang people')
d.add_term('ethnic_groups', source=W + ';' + XJZ12, id='eth.miao', en='Miao', zh='苗', parent='', level='people', wikidata='',
           note_en='The Miao (Hmong and related peoples) of Guizhou and Hunan', note_zh='贵州、湖南之苗族（苗及相关诸族）')
d.request_wikidata('ethnic_groups', 'eth.miao', 'Miao people')
def place(pid, en, zh, men, mzh, nen, nzh, req, country='CHN', src=W):
    # coordinates left empty so that fetch_wikidata.py fills them (S116a lesson); '~' = coordinates only; titles checked for redirects (S120a)
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=country, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.dalijie', 'Dalijie', '大里杙', 'Dali District', '大里区', 'Dalijie, the home of Lin Shuangwen and the rebels\' base (1787); the point is '
      'that of Dali District, Taichung.', '大里杙，林爽文故里及起事之巢（1787年）；坐标取今台中市大里区。', '~Dali District', country='TWN', src=W + ';' + QSG[15])
place('place.shanghai_city', 'Shanghai county city', '上海县城', 'Old City (Shanghai)', '上海老城厢', 'The walled county city of Shanghai, held by the Small '
      'Swords (1853–1855), with their headquarters in the Dianchun hall of the Yu Garden.', '上海县城，小刀会所据（1853—1855年），总部设于豫园点春堂。',
      'Old City (Shanghai)', src=W + ';' + RYJ13)
place('place.xiujing', 'Xiujing (Xunzhou)', '秀京（浔州）', 'Guiping', '桂平', 'Xunzhou, renamed Xiujing as the capital of Dacheng (1855–1861).',
      '浔州，大成国改称秀京为都（1855—1861年）。', 'Guiping', src=W + ';' + QSG[21])
if SW['D2'] == 'a':
    place('place.qintang', 'Qintang', '覃塘', 'Qintang District', '覃塘区', 'Qintang by Guixian, the base of Huang Dingfeng (1861–1864), with the Tianping '
          'stockade on Xiaopingtian hill.', '贵县覃塘，黄鼎凤之根据地（1861—1864年），有小平天山天平寨。', 'Qintang District', src=W + ';' + QSG[424])
if SW['D1'] == 'b':
    place('place.foshan', 'Foshan', '佛山', 'Foshan', '佛山', 'Foshan, held by Chen Kai\'s Red Turbans (1854–1855).', '佛山，陈开红巾军所据（1854—1855年）。',
          'Foshan')
place('place.jingzhuyuan', 'Jingzhuyuan', '荆竹园', 'Shiqian County', '石阡县', 'Jingzhuyuan, the stockade base of the White Banner sect between Sinan '
      'and Shiqian (1863–1868); the point is that of Shiqian County.', '荆竹园，白号军于思南、石阡间之山寨老巢（1863—1868年）；坐标取今石阡县。',
      '~Shiqian County', src=W + ';' + XJZ12 + ';' + QSG[420])

# ------------------------------------------------------------------ helpers (as S120)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='CHN'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W,
        acting='false'):
    if s == '' and not sp:
        sp = 'unknown'
    if e == '' and not ep:
        ep = 'unknown'
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting=acting)
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, asrc, p, py, nen, nzh, psrc=None, acert='disputed', pcert='disputed', amethod='estimate', pmethod='estimate'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=amethod, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pmethod, population_source=psrc or asrc,
                  population_certainty=pcert, note_en=nen.strip(), note_zh=nzh.strip(), source=asrc)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def G(g, en, zh):
    return (g, en, zh)
B_ = lambda en, zh: G('B', en, zh)
C_ = lambda en, zh: G('C', en, zh)
D_ = lambda en, zh: G('D', en, zh)
def rate(pid, grades):
    phs = ids(pid)
    assert len(phs) == len(grades), (pid, phs, len(grades))
    for sid, g in zip(phs, grades):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on=DATE, **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
TECH_QING = C_('The ordinary technology of Qing China in its time.', '其时清朝通行之技术。')
def qing_attrs(pid, s, e, src, rel_en, rel_zh, cert_rel='disputed', lang_extra=None):
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.chinese', 'official', s, e, primary='false', src=W, nen='Spoken language of the administration', nzh='官府口语')
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src=W, nen='Proclamations and titles in Literary Chinese', nzh='文告名号用文言文')
    if lang_extra:
        attr(pid, 'language', lang_extra[0], 'majority', s, e, primary='false', src=W, nen=lang_extra[1], nzh=lang_extra[2])
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, cert=cert_rel, src=src, nen=rel_en, nzh=rel_zh)
NO_CLIO = ' No count survives and Cliopatria has no shape for it (D11).'
NO_CLIOZ = '无户口可考，Cliopatria无其图形（D11）。'

# ================================================================== 1. Taiwan (Lin Shuangwen), 1787–1788
SRC_T = W + ';' + QSG[15]
TAI = newp('lin', fields={'name_en': 'Taiwan', 'name_zh': '台湾', 'qualifier_en': 'Lin Shuangwen', 'qualifier_zh': '林爽文',
                          'founder_en': 'Lin Shuangwen', 'founder_zh': '林爽文', 'enwiki': ''}, codes='TWN',
    spans=[{'start': 1787, 'end': 1788, 'certainty': 'certain', 'source': SRC_T,
            'note_en': 'From 1787: when the prefect Sun Jingsui suppressed the Heaven and Earth Society and arrested his uncles, Lin Shuangwen of Dalijie, '
                       'its leader in Changhua, rose on 16 January 1787 (27th day of the eleventh month of Qianlong 51), took Changhua and killed the prefect '
                       'and the magistrate (Qing shi gao ch. 15: twelfth month of Qianlong 51), styled himself Generalissimo and Alliance Master (盟主大元帅) '
                       'with the era Shuntian (zhwiki; first Tianyun), and in January–February 1787 took Zhuqian, Zhuluo and, with Zhuang Datian in the '
                       'south, Fengshan, so that "almost all of southern Taiwan" except the prefectural city, Zhuluo and Lukang was in rebel hands (enwiki). '
                       'Zhuluo held out a year (renamed Jiayi, "praised loyalty", by the emperor). Ends 1788: Fukang\'an and Hailancha landed at Lukang '
                       '(December 1787), retook Changhua and Zhuluo, and Lin was captured at Laoquqiding (10 February 1788; reported in the second month '
                       'of Qianlong 53) and executed in Beijing (third month of 1788); Zhuang Datian was taken in the same spring. Thirteen months with a '
                       'proclaimed title, era and officials over most of western Taiwan (I3; S107 rule). Labelled "Taiwan (Lin Shuangwen)": no state '
                       'name; enwiki "Lin Shuangwen rebellion" (an event item, so no Wikidata is set). Evidence tier A (I4 v1.24): first contemporary '
                       'record 1787 (the memorials collected in the Qinding pingding Taiwan jilue).',
            'note_zh': '1787年起：台湾知府孙景燧查禁天地会、拘其叔伯，彰化天地会首领、大里杙林爽文于1787年1月16日（乾隆五十一年十一月二十七日）起事，陷彰化，杀知府、知县'
                       '（《清史稿》卷十五：乾隆五十一年十二月），自称盟主大元帅，年号顺天（中文维基；初用天运），1787年1—2月陷竹堑、诸罗，与南路庄大田陷凤山，除府城、诸罗、鹿港外'
                       '“几乎全台南部”皆入其手（英文维基）。诸罗坚守一年（帝赐名嘉义）。1788年而止：福康安、海兰察于鹿港登岸（1787年12月），复彰化、诸罗，1788年2月10日于老衢崎擒'
                       '林爽文（乾隆五十三年二月奏报），三月于北京伏诛；庄大田同春被擒。以称号、年号、官属据台湾西部大半十三个月（I3；S107规则）。标作“台湾（林爽文）”：无国号；英文维基'
                       '“Lin Shuangwen rebellion”（为事件条目，故不设Wikidata）。证据等级A（I4 v1.24）：最早同时代记载为1787年（《钦定平定台湾纪略》所收奏报）。'}],
    phases=[P(1787, 1788, 'Rising of Lin Shuangwen', '林爽文起事时期',
              'Short phase: the whole polity, from the rising at Dalijie (January 1787) to Lin Shuangwen\'s capture (February 1788).',
              '短阶段：即整个政权，自大里杙起事（1787年1月）至林爽文被擒（1788年2月）。')],
    src=SRC_T, reason='Taiwan (Lin Shuangwen) 1787–1788, Qing era-name sweep (G5d)')
add(TAI, 'Lin Shuangwen', '林爽文', 1787, 1788, title='title.dayuanshuai', src=SRC_T, alt_en='Alliance Master and Generalissimo', alt_zh='盟主大元帅',
    nen='An immigrant from Pinghe in Zhangzhou (1756–1788), leader of the Heaven and Earth Society in Changhua; captured at Laoquqiding (February 1788) '
    'and executed in Beijing', nzh='漳州平和人（1756—1788年），彰化天地会首领；1788年2月于老衢崎被擒，解京凌迟')
qing_attrs(TAI, 1787, 1788, SRC_T, 'The Heaven and Earth Society\'s oaths; Ming restoration slogans', '天地会盟誓；反清复明之号召',
           lang_extra=('lang.min_chinese', 'Hokkien, spoken by the Zhangzhou settlers who made up most of the rebels', '漳州籍移民所操闽南语，为起事者之大宗'))
attr(TAI, 'government_type', 'gov.military', '', 1787, 1788, cert='probable', src=SRC_T, nen='A society\'s alliance master ruling as generalissimo with '
     'commanders and officials', nzh='会党盟主以大元帅号令，设将帅官属')
attr(TAI, 'capital', 'place.dalijie', 'seat', 1787, 1788, src=SRC_T, nen='Dalijie, Lin\'s home and fortified base; Changhua was taken early in 1787',
     nzh='大里杙，林之故里与营垒；1787年初陷彰化')
d.add_relation(TAI, QING, 'split_from', start=1787, certainty='certain', source=SRC_T, note_en='The Changhua rising (January 1787)',
               note_zh='彰化起事（1787年1月）')
d.add_relation(TAI, QING, 'merged_into', start=1788, certainty='certain', source=SRC_T, note_en='Suppressed by Fukang\'an (1788)', note_zh='为福康安所平（1788年）')
ev('Lin Shuangwen rebellion', '林爽文事件', 'evt.revolt', 1787, 1788, [(TAI, 'party', 'start'), (QING, 'party')],
   'The Heaven and Earth Society rose under Lin Shuangwen and Zhuang Datian; the risings set Zhangzhou settlers against Quanzhou and Hakka militias, '
   'and the Qing sent Fukang\'an with some 40,000 men.', '天地会林爽文、庄大田起事；漳籍与泉籍、客家义民相攻，清廷遣福康安率兵近四万平之。', src=SRC_T,
   wikidata='Q499468')
ev('Capture of Lin Shuangwen', '林爽文被擒', 'evt.war', 1788, 1788, [(TAI, 'party', 'end'), (QING, 'party')],
   'After Fukang\'an retook Changhua and Zhuluo, Lin fled into the hills and was taken at Laoquqiding with the help of aboriginal villages.',
   '福康安复彰化、诸罗后，林爽文遁入山中，于老衢崎为番社与官兵所擒。', src=SRC_T)
M(ids(TAI)[0], 14, 1787, W + ';' + QSG[15], 0.45, 1787,
  'Estimate at 1787: the western plain of Taiwan from Zhuqian to Fengshan held by the rebels, less the prefectural city, Zhuluo and Lukang (about 14 '
  'thousand km²). Population: estimate, about half of the island\'s Han settlers.' + NO_CLIO,
  '1787年之估计：起事者所据台湾西部平原，自竹堑至凤山，除府城、诸罗、鹿港（约1.4万平方公里）。人口：估计，约全岛汉人移民之半。' + NO_CLIOZ)
rate(TAI, [dict(
    econ=D_('Rice and sugar trade cut; prices soared and the plain was laid waste.', '米糖贸易断绝；物价腾贵，平原残破。'),
    mil=C_('Took most of western Taiwan; a year\'s siege of Zhuluo failed.', '取台湾西部大半；围诸罗一年不下。'),
    cult=C_('Society oaths and Ming slogans; no lasting works.', '会党盟誓与复明口号；无传世之作。'),
    tech=TECH_QING,
    gov=C_('An alliance master with commanders over a loose league of bands.', '盟主统诸将，诸股松散联合。'),
    soc=D_('Feuds of Zhangzhou against Quanzhou and Hakka villages; massacres.', '漳籍与泉籍、客家庄互斗；屠戮。'))])

# ================================================================== 2. Great Ming (Liu Lichuan): the Small Swords' Shanghai, 1853–1855
SRC_S = W + ';' + RYJ13 + ';' + QSG[425] + ';' + QSG[20]
SHA = newp('shanghai', fields={'name_en': 'Great Ming', 'name_zh': '大明', 'qualifier_en': 'Liu Lichuan', 'qualifier_zh': '刘丽川',
                               'founder_en': 'Liu Lichuan', 'founder_zh': '刘丽川', 'enwiki': ''},
    spans=[{'start': 1853, 'end': 1855, 'certainty': 'certain', 'source': SRC_S,
            'note_en': 'From 1853: on 7 September 1853 (fifth day of the eighth month of Xianfeng 3) the Small Swords Society of Shanghai, Cantonese and '
                       'Fujianese under Liu Lichuan of Xiangshan with Chen Alin and Zhou Lichun of Qingpu, broke into the county city, killed the magistrate '
                       'Yuan Zude and seized the intendant Wu Jianzhang (Qingchao rouyuan ji ch. 13; Qing shi gao ch. 425). Liu proclaimed the state of '
                       'Great Ming (大明国) and styled himself its "Generalissimo who governs and subdues" (统理政教招讨大元帅), with the era Tianyun on his '
                       'proclamations (zhwiki); he took Chuansha, Qingpu, Nanhui, Jiading and Baoshan, lost the outer towns within weeks, and wrote to Hong '
                       'Xiuquan offering submission (the memorial was intercepted; the Taiping did not answer). The foreign settlements stayed neutral; the '
                       'Qing besiegers were beaten with British and American help at Muddy Flat (4 April 1854), but the French then walled off the city '
                       'and joined the attack (December 1854 – January 1855). Ends 1855: the city was taken on the lunar new year (17 February 1855; Qing '
                       'shi gao ch. 20: first month of Xianfeng 5) and Liu was killed near Hongqiao the next day. Seventeen months with a proclaimed state '
                       'and its own administration in the walled city (I3; S107 rule). Labelled "Great Ming (Liu Lichuan)" after the proclaimed state name; '
                       'enwiki "Small Swords Society" is the society\'s article (no Wikidata set). Evidence tier A (I4 v1.24): first contemporary record 1853 '
                       '(the North-China Herald; the Qing memorials).',
            'note_zh': '1853年起：1853年9月7日（咸丰三年八月初五）上海小刀会（广东、福建人为主），香山刘丽川与陈阿林、青浦周立春等攻入县城，杀知县袁祖德，执苏松太道吴健彰'
                       '（《清朝柔远记》卷十三；《清史稿》卷四百二十五）。刘丽川建“大明国”，自称“大明国统理政教招讨大元帅”，布告称天运元年（中文维基）；陷川沙、青浦、南汇、嘉定、宝山，'
                       '外县数周内复失；上书洪秀全请归附（书为清军所截，太平天国未应）。租界中立；清军于泥城之战为英美所败（1854年4月4日），然法人旋筑墙隔城并助攻（1854年12月—'
                       '1855年1月）。1855年而止：正月初一（1855年2月17日；《清史稿》卷二十：咸丰五年正月）城破，刘丽川次日于虹桥附近被击毙。以国号与自有官署据县城十七个月（I3；'
                       'S107规则）。标作“大明（刘丽川）”，取其所建国号；英文维基“Small Swords Society”为会党条目（不设Wikidata）。证据等级A（I4 v1.24）：最早同时代记载为1853年'
                       '（《北华捷报》；清廷奏报）。'}],
    phases=[P(1853, 1855, 'Small Swords in Shanghai', '小刀会据上海时期',
              'Short phase: the whole polity, from the seizure of the county city (September 1853) to its fall (February 1855).',
              '短阶段：即整个政权，自据县城（1853年9月）至城破（1855年2月）。')],
    src=SRC_S, reason='Great Ming (Liu Lichuan), the Small Swords\' Shanghai, 1853–1855, Qing era-name sweep (G5d)')
add(SHA, 'Liu Lichuan', '刘丽川', 1853, 1855, title='title.dayuanshuai', src=SRC_S, alt_en='Generalissimo of the State of Great Ming',
    alt_zh='大明国统理政教招讨大元帅', nen='A Cantonese merchant and physician from Xiangshan (1820–1855), head of the Guang-Zhao guild and of the Small Swords; '
    'killed near Hongqiao after the fall of the city (February 1855)', nzh='香山人（1820—1855年），商人兼医者，广肇会馆及小刀会首领；城破后于虹桥附近阵亡（1855年2月）')
qing_attrs(SHA, 1853, 1855, SRC_S, 'The society\'s oaths; Ming restoration slogans with some Christian influence on Liu', '会党盟誓；复明口号，刘丽川略受基督教影响',
           lang_extra=('lang.cantonese', 'Cantonese, spoken by about half of the insurgents', '粤语，起事者约半数所操'))
attr(SHA, 'government_type', 'gov.military', '', 1853, 1855, cert='probable', src=SRC_S, nen='A society generalissimo ruling the walled city with the '
     'guild heads', nzh='会党大元帅与各帮首领共治县城')
attr(SHA, 'capital', 'place.shanghai_city', 'seat', 1853, 1855, src=SRC_S, nen='The walled county city; headquarters in the Dianchun hall of the Yu '
     'Garden', nzh='上海县城；总部设于豫园点春堂')
d.add_relation(SHA, QING, 'split_from', start=1853, certainty='certain', source=SRC_S, note_en='The Small Swords\' rising (September 1853)',
               note_zh='小刀会起事（1853年9月）')
d.add_relation(SHA, QING, 'merged_into', start=1855, certainty='certain', source=SRC_S, note_en='Retaken by Jirhangga with French help (February 1855)',
               note_zh='为吉尔杭阿借法军之助收复（1855年2月）')
ev('Small Swords\' seizure of Shanghai', '小刀会起义（上海）', 'evt.revolt', 1853, 1853, [(SHA, 'party', 'start'), (QING, 'party')],
   'The Small Swords took the county city of Shanghai and the neighbouring towns; the foreign settlements declared neutrality and took in the refugees.',
   '小刀会攻占上海县城及邻近诸县；租界宣布中立，收容难民。', src=SRC_S)
ev('Battle of Muddy Flat', '泥城之战', 'evt.battle', 1854, 1854, [(SHA, 'affected'), (QING, 'party')],
   'British and American volunteers drove the Qing camps away from the Shanghai settlements (4 April 1854) while the Small Swords sallied against them.',
   '英美义勇队逐清军营垒于租界之外（1854年4月4日），小刀会乘机出击。', src=W)
ev('Fall of Shanghai (1855)', '上海县城收复（1855年）', 'evt.siege', 1854, 1855, [(SHA, 'party', 'end'), (QING, 'party')],
   'After the French walled off the city and breached it (January 1855), the Qing army entered on the lunar new year; Liu Lichuan was killed breaking out.',
   '法军筑墙隔城并轰开城垣（1855年1月），清军于元旦入城；刘丽川突围阵亡。', src=SRC_S)
M(ids(SHA)[0], 0.6, 1854, W + ';' + RYJ13, 0.3, 1854,
  'Estimate at 1854: the walled county city with its suburbs and the river front west of the settlements (about 0.6 thousand km² of the old Shanghai '
  'county; the outer towns were held for weeks only). Population: estimate for the city and suburbs, swollen by refugees in the settlements.' + NO_CLIO,
  '1854年之估计：上海县城及城郊、租界以西之滨江一带（约旧上海县之0.06万平方公里；外县仅据数周）。人口：县城与城郊之估计，难民多入租界。' + NO_CLIOZ)
rate(SHA, [dict(
    econ=C_('A treaty-port city whose trade went on through the neutral settlements.', '通商口岸，贸易经中立之租界继续。'),
    mil=C_('Held the walled city seventeen months against Qing and French troops.', '据县城十七个月，抗清军与法军。'),
    cult=C_('A guild leaders\' regime; no lasting works.', '会馆首领之政权；无传世之作。'),
    tech=TECH_QING,
    gov=C_('A generalissimo over feuding Cantonese and Fujianese bands.', '大元帅统驭互争之粤、闽诸帮。'),
    soc=C_('Guild migrants and city poor; the refugees fled to the settlements.', '会馆移民与城中贫民；难民避入租界。'))])
d.add_name(SHA, 'alternative', 'Small Swords Society', '小刀会', start='1853', end='1855', source=W, note_en='The society that held Shanghai (enwiki)',
           note_zh='据上海之会党（英文维基）')

# ================================================================== 3. Dacheng, 1855/1854–1864/1861 (D1, D2)
START_DC = 1855 if SW['D1'] == 'a' else 1854
END_DC = 1864 if SW['D2'] == 'a' else 1861
SRC_DC = W + ';' + QSG[20] + ';' + QSG[21] + (';' + QSG[424] if SW['D2'] == 'a' else '')
START_DC_EN = ('From 1855 (S121 D1 a): after the Red Turban rising in Guangdong (from July 1854, E: Red Turban Rebellion), in which Chen Kai held Foshan '
               'as alliance master with the era Sitong and besieged Guangzhou for half a year, Chen Kai and Li Wenmao withdrew up the West River with '
               'Liang Peiyou\'s boatmen, took Xunzhou (1855) and there founded the state of Dacheng (大成国), with the era Hongde, Xunzhou renamed '
               'Xiujing as its capital, long hair and Ming dress, offices, a mint (Hongde tongbao) and kings: Chen Kai Pingxun Wang (first Zhennan Wang), '
               'Li Wenmao Pingjing Wang, Liang Peiyou Pingdong Wang (zhwiki "大成国", "陳開"). Nominal start: 1854 (the Foshan rising with the era Sitong). ') \
    if SW['D1'] == 'a' else (
               'From 1854 (S121 D1 b): the Heaven and Earth Society rose at Foshan under Chen Kai (5 July 1854), who as alliance master used the era '
               'Sitong and, with Li Wenmao, besieged Guangzhou for half a year; driven out (January 1855), they withdrew up the West River with Liang '
               'Peiyou\'s boatmen, took Xunzhou (1855) and there founded the state of Dacheng (大成国), with the era Hongde, Xunzhou renamed Xiujing as '
               'its capital, offices, a mint and kings: Chen Kai Pingxun Wang, Li Wenmao Pingjing Wang, Liang Peiyou Pingdong Wang (zhwiki). ')
START_DC_ZH = ('1855年起（S121 D1 a）：广东红巾军起事（1854年7月起），陈开以盟主据佛山，用嗣统年号，围广州半年；陈开、李文茂率梁培友之水勇溯西江而上，陷浔州（1855年），'
               '建大成国，年号洪德，改浔州为秀京为都，蓄发易服，设官铸钱（洪德通宝），封王：陈开平浔王（初称镇南王）、李文茂平靖王、梁培友平东王（中文维基“大成国”“陳開”）。'
               '名义起始：1854年（佛山起事，用嗣统年号）。') if SW['D1'] == 'a' else (
               '1854年起（S121 D1 b）：天地会陈开于佛山起事（1854年7月5日），以盟主用嗣统年号，与李文茂围广州半年；1855年1月退出，率梁培友之水勇溯西江而上，陷浔州（1855年），'
               '建大成国，年号洪德，改浔州为秀京为都，设官铸钱，封王：陈开平浔王、李文茂平靖王、梁培友平东王（中文维基）。')
MID_DC_EN = ('Li Wenmao took Liuzhou (March 1857), renamed it Longcheng with his own mint, and failed before Guilin (1858), dying of wounds; the Hunan '
             'army retook Liuzhou (Qing shi gao ch. 20: second month of Xianfeng 9, 1859). The Qing took Xiujing (Qing shi gao ch. 21: eighth month of '
             'Xianfeng 11, 1861) and Chen Kai, fleeing to join Shi Dakai, was captured and killed. ')
MID_DC_ZH = ('李文茂取柳州（1857年3月），改称龙城府，自铸钱，攻桂林不克（1858年），伤重而卒；湘军复柳州（《清史稿》卷二十：咸丰九年二月，1859年）。清军陷秀京（《清史稿》卷二十一：'
             '咸丰十一年八月，1861年），陈开欲投石达开，途中被擒杀。')
END_DC_EN = ('Ends 1864 (S121 D2 a): Huang Dingfeng, a Zhuang of Guixian and Dacheng general, feigned surrender, gathered 40,000 of the remnant, '
             'held Guixian and retook Xunzhou (1862), kept the Hongde era and styled himself Jianzhang Wang (1863) on the fortified Xiaopingtian '
             'hill; Liu Kunyi took Qintang (1863) and "in the third year [of Tongzhi] took the Tianping stockade and captured Huang Dingfeng; Guixian '
             'was pacified" (Qing shi gao ch. 424; ch. 21: "Xunzhou is cleared", 1864). Nominal end: 1864.') if SW['D2'] == 'a' else (
            'Ends 1861 (S121 D2 b): with Xiujing and Chen Kai lost the state ended; Huang Dingfeng held Guixian with the Hongde era and the title '
            'Jianzhang Wang until captured in 1864 (Qing shi gao ch. 424), a remnant not counted. Nominal end: 1864.')
END_DC_ZH = ('1864年而止（S121 D2 a）：贵县壮族人、大成国将领黄鼎凤伪降，聚余众四万，据贵县，1862年复夺浔州，沿用洪德年号，1863年于小平天山称建章王；刘坤一1863年克覃塘，'
             '“三年，克天平寨，擒黄鼎凤，贵县平”（《清史稿》卷四百二十四；卷二十一：“潯州肃清”，1864年）。名义终止：1864年。') if SW['D2'] == 'a' else (
             '1861年而止（S121 D2 b）：秀京失、陈开死，国亡；黄鼎凤以洪德年号、建章王号据贵县至1864年被擒（《清史稿》卷四百二十四），余部不计。名义终止：1864年。')
if SW['D2'] == 'a':
    PH_DC = [P(START_DC, 1861, 'Reign of Chen Kai at Xiujing', '陈开都秀京时期',
               f'Short phase: the loss of the capital and the death of Chen Kai (1861) are a mandatory boundary (change of ruler and seat). From '
               f'{"the founding at Xunzhou (1855)" if SW["D1"] == "a" else "the Foshan rising (1854) and the founding at Xunzhou (1855)"}: Li Wenmao\'s '
               'Liuzhou (1857–1859), the failure before Guilin (1858), to the fall of Xiujing and the death of Chen Kai (1861).',
               f'短阶段：失都城、陈开死（1861年）为必设边界（君主与驻地更易）。自{"浔州建国（1855年）" if SW["D1"] == "a" else "佛山起事（1854年）、浔州建国（1855年）"}起：李文茂据柳州（1857—1859年），攻桂林不克（1858年），至秀京陷落、陈开死（1861年）。'),
             P(1861, 1864, 'Huang Dingfeng at Guixian', '黄鼎凤据贵县时期',
               'Short phase: after the loss of the capital and of Chen Kai (1861), a change of ruler and seat: Huang Dingfeng\'s Guixian and Qintang under '
               'the Hongde era, the retaking of Xunzhou (1862), to his capture (1864).',
               '短阶段：失都城、陈开死后（1861年），君主与驻地更易：黄鼎凤以洪德年号据贵县、覃塘，复夺浔州（1862年），至被擒（1864年）。')]
else:
    PH_DC = [P(START_DC, 1861, 'Reign of Chen Kai at Xiujing', '陈开都秀京时期',
               'The whole polity: from its founding to the fall of Xiujing and the death of Chen Kai (1861).', '即整个政权：自建国至秀京陷落、陈开死（1861年）。')]
DAC = newp('dacheng', fields={'name_en': 'Dacheng', 'name_zh': '大成', 'founder_en': 'Chen Kai', 'founder_zh': '陈开', 'enwiki': '', 'wikidata': 'Q10935472'},
    spans=[{'start': START_DC, 'end': END_DC, 'certainty': 'certain', 'source': SRC_DC,
            'note_en': START_DC_EN + MID_DC_EN + END_DC_EN + ' Labelled "Dacheng" (zhwiki "大成国", the Kingdom of Great Accomplishment; no enwiki article: '
                       'Wikidata Q10935472 set by hand from zhwiki). Evidence tier A (I4 v1.24): first contemporary record 1855 (the Qing memorials; the '
                       'Hongde coins).',
            'note_zh': START_DC_ZH + MID_DC_ZH + END_DC_ZH + '标作“大成”（中文维基“大成国”；无英文维基条目，Wikidata Q10935472据中文维基手设）。证据等级A（I4 v1.24）：最早同时代'
                       '记载为1855年（清廷奏报；洪德钱）。'}],
    phases=PH_DC, src=SRC_DC, reason=f'Dacheng {START_DC}–{END_DC}, Qing era-name sweep (G5d; S121 D1 {SW["D1"]}, D2 {SW["D2"]})')
add(DAC, 'Chen Kai', '陈开', START_DC, 1861, src=SRC_DC, alt_en='Pingxun Wang; Zhennan Wang', alt_zh='平浔王；镇南王',
    nen='A Heaven and Earth Society leader of Foshan (1822–1861), alliance master in 1854, king at Xiujing from 1855; captured and killed after the fall '
    'of Xiujing (1861)', nzh='佛山天地会首领（1822—1861年），1854年为盟主，1855年起于秀京称王；秀京陷后被擒杀（1861年）')
if SW['D2'] == 'a':
    add(DAC, 'Huang Dingfeng', '黄鼎凤', 1861, 1864, src=W + ';' + QSG[424], alt_en='Jianzhang Wang', alt_zh='建章王',
        nen='A Zhuang of Qintang (1830–1864), Dacheng general, who kept the Hongde era at Guixian; styled himself Jianzhang Wang (1863); captured and '
        'executed (1864)', nzh='覃塘壮族人（1830—1864年），大成国将领，于贵县沿用洪德年号；1863年称建章王；1864年被擒处死')
qing_attrs(DAC, START_DC, END_DC, SRC_DC, 'The Heaven and Earth Society\'s oaths and Ming restoration', '天地会盟誓与复明之号召',
           lang_extra=('lang.cantonese', 'Cantonese of the Pearl River and West River boat people', '珠江、西江水上人家之粤语'))
if SW['D2'] == 'a':
    attr(DAC, 'ethnic_group', 'eth.zhuang', 'major', 1861, 1864, primary='false', src=W, nen='Huang Dingfeng and many of his followers at Guixian',
         nzh='黄鼎凤及其贵县部众多为壮族')
attr(DAC, 'government_type', 'gov.mon.absolute', '', START_DC, END_DC, src=SRC_DC, nen='Kings of a society state with offices, a mint and its own dress',
     nzh='会党所建王国，设官、铸钱、易服')
attr(DAC, 'capital', 'place.xiujing', 'seat', 1855, 1861, src=SRC_DC, nen='Xunzhou, renamed Xiujing', nzh='浔州，改称秀京')
if SW['D1'] == 'b':
    attr(DAC, 'capital', 'place.foshan', 'seat', 1854, 1855, primary='false', src=W, nen='Foshan, held by Chen Kai (July 1854 – January 1855)', nzh='佛山，陈开所据（1854年7月—1855年1月）')
if SW['D2'] == 'a':
    attr(DAC, 'capital', 'place.qintang', 'seat', 1861, 1864, primary='false', src=W + ';' + QSG[424], nen='Qintang and the Tianping stockade by Guixian', nzh='贵县覃塘及天平寨')
d.add_relation(DAC, QING, 'split_from', start=START_DC, certainty='certain', source=SRC_DC, note_en='The Red Turban rising and the founding at Xunzhou',
               note_zh='红巾军起事及浔州建国')
d.add_relation(DAC, QING, 'merged_into', start=END_DC, certainty='certain', source=SRC_DC,
               note_en='Huang Dingfeng captured (1864)' if SW['D2'] == 'a' else 'Xiujing taken (1861)',
               note_zh='黄鼎凤被擒（1864年）' if SW['D2'] == 'a' else '秀京陷落（1861年）')
ERT = ev('Red Turban Rebellion (1854–1856)', '广东洪兵起义', 'evt.revolt', 1854, 1856, [(DAC, 'party', 'start'), (QING, 'party')],
         'The Heaven and Earth Society lodges of Guangdong rose under Chen Kai and Li Wenmao, besieged Guangzhou for half a year and were crushed with '
         'mass executions under Ye Mingchen; the remnant went up the West River into Guangxi.', '广东天地会诸堂随陈开、李文茂起事，围广州半年，为叶名琛所镇压，'
         '大批处决；余部溯西江入广西。', src=W, wikidata='Q11061722')
ev('Capture of Xunzhou (1855)', '大成军陷浔州', 'evt.invasion', 1855, 1855, [(DAC, 'party'), (QING, 'party')],
   'Chen Kai\'s fleet of a thousand boats took Xunzhou, which became Xiujing, capital of Dacheng.', '陈开船队千艘陷浔州，改为秀京，大成国都之。', src=W)
ev('Li Wenmao\'s capture of Liuzhou', '李文茂取柳州', 'evt.invasion', 1857, 1857, [(DAC, 'party'), (QING, 'party')],
   'Li Wenmao took Liuzhou with its small garrison, renamed it Longcheng and set up his own court and coinage there.', '李文茂攻取守兵单薄之柳州，改称龙城府，'
   '设官铸钱。', src=W)
ev('Fall of Xiujing', '秀京陷落', 'evt.siege', 1861, 1861, [(DAC, 'party', 'phase' if SW['D2'] == 'a' else 'end'), (QING, 'party')],
   'The Guangxi army destroyed Dacheng\'s fleet and took Xiujing (Xunzhou); Chen Kai fled and was captured and killed.', '广西清军尽毁大成水师，克秀京（浔州）；'
   '陈开出走，被擒杀。', src=W + ';' + QSG[21])
if SW['D2'] == 'a':
    ev('Capture of Huang Dingfeng', '黄鼎凤被擒', 'evt.war', 1864, 1864, [(DAC, 'party', 'end'), (QING, 'party')],
       'Liu Kunyi besieged the Tianping stockade on Xiaopingtian hill and took Huang Dingfeng, who surrendered for his mother\'s sake and was executed.',
       '刘坤一围小平天山天平寨，黄鼎凤为其母降，被处死。', src=W + ';' + QSG[424])
phs = ids(DAC)
M(phs[0], 60, 1857, W + ';' + QSG[20], 2.5, 1857,
  'Estimate at 1857: Xunzhou with Guiping, Pingnan and Guixian, Liuzhou and its counties, and the West River towns held at times (about 60 thousand km², '
  'roughly the modern Guigang and Liuzhou with parts of Wuzhou and Laibin). Population: estimate.' + NO_CLIO,
  '1857年之估计：浔州并桂平、平南、贵县，柳州及属县，及一度所据之西江诸城（约6万平方公里，约今贵港、柳州并梧州、来宾之一部）。人口：估计。' + NO_CLIOZ)
if SW['D2'] == 'a':
    M(phs[1], 10, 1862, W + ';' + QSG[424], 0.8, 1862,
      'Estimate at 1862: Guixian with Qintang and, for a time, Xunzhou (about 10 thousand km²). Population: estimate.' + NO_CLIO,
      '1862年之估计：贵县并覃塘，一度及浔州（约1万平方公里）。人口：估计。' + NO_CLIOZ)
G_DC1 = dict(
    econ=C_('River trade and a mint of its own coins; plunder of the gentry.', '江河贸易，自铸钱币；掠夺士绅。'),
    mil=C_('Took Xunzhou and Liuzhou; beaten before Guilin (1858).', '取浔州、柳州；败于桂林城下（1858年）。'),
    cult=C_('Ming dress restored; no lasting works.', '恢复明代衣冠；无传世之作。'),
    tech=TECH_QING,
    gov=C_('Kings with offices and prefectures renamed; rival kings at Liuzhou.', '诸王设官，改易府名；柳州另立王府。'),
    soc=C_('Society members, boat people and peasants of the West River.', '西江会众、水上人家与农民。'))
G_DC2 = dict(
    econ=D_('A remnant on a fortified hill; the Guixian countryside ruined.', '据山险之余部；贵县乡野残破。'),
    mil=C_('Retook Xunzhou (1862) and held the Tianping stockade two years.', '复夺浔州（1862年），据天平寨二年。'),
    cult=C_('No lasting works.', '无传世之作。'),
    tech=TECH_QING,
    gov=C_('A general turned king keeping the Hongde era.', '将领称王，沿用洪德年号。'),
    soc=C_('Zhuang and Han peasants of Guixian.', '贵县壮、汉农民。'))
rate(DAC, [G_DC1, G_DC2] if SW['D2'] == 'a' else [G_DC1])
d.add_name(DAC, 'alternative', 'Kingdom of Great Accomplishment', '大成国', start=str(START_DC), end=str(END_DC), source=ZW,
           note_en='Translation of the state name', note_zh='国号之意译')

# ================================================================== 4. Great Ming (Zhu Mingyue): the White Banner regime, 1859–1868
SRC_Z = W + ';' + XJZ12 + ';' + QSG[420]
ZMY = newp('zhumingyue', fields={'name_en': 'Great Ming', 'name_zh': '大明', 'qualifier_en': 'Zhu Mingyue', 'qualifier_zh': '朱明月',
                                 'founder_en': 'Liu Yishun', 'founder_zh': '刘仪顺', 'enwiki': ''},
    spans=[{'start': 1859, 'end': 1868, 'certainty': 'probable', 'source': SRC_Z,
            'note_en': 'From 1859: the Lantern-Flower sect (灯花教, of the Qinglian tradition) of Liu Yishun rose at Sinan in north-east Guizhou (1857); '
                       'the sectarians formed three bands, the White at Sinan, the Red at Tongren and the Yellow at Sizhou (Xiangjun zhi ch. 12, Xianfeng 8). '
                       'In the fourth month of 1859 the White Banner army set up Zhu Mingyue (born Zhang Baosan of Meitan), who claimed descent from the '
                       'Chongzhen emperor, as Prince of Qin, continuing Yang Longxi\'s era Jianghan as "Great Ming Jianghan" (zhwiki "朱明月", "刘仪顺"); '
                       'Liu Yishun decided all great matters. In the first month of 1863 "the Miao and sectarians of Sinan and Shiqian joined to hold '
                       'Jingzhuyuan" (Xiangjun zhi ch. 12), the fortified stockade base from which they raided Yinjiang, Tongren and the Hunan border; '
                       'in the spring of 1864 Zhu Mingyue took the title "True Lord of the Succession" (嗣统真主) with the era Sitong (zhwiki; Pingqian jilüe '
                       'dates the era 1866). Li Yuandu besieged Jingzhuyuan for two years without success. Ends 1868: Xi Baotian and Li Yuandu stormed '
                       'Jingzhuyuan on the first day of Tongzhi 7 (25 January 1868) with its thirty-six neighbouring stockades (Qing shi gao ch. 420); '
                       'Zhu Mingyue was killed in the third month of 1868 and Liu Yishun soon after. Nine years with a proclaimed royal and then imperial '
                       'title, eras and a fortified territory beyond Qing reach (I3; S107 rule). Labelled "Great Ming (Zhu Mingyue)" after the state name '
                       'of his eras; no enwiki article (the White Banner army, 白号军, is one of the Hao Army risings of Guizhou). Evidence tier A (I4 v1.24): '
                       'first contemporary record 1858 (the Hunan memorials used by Wang Kaiyun).',
            'note_zh': '1859年起：刘仪顺之灯花教（青莲教一系）于黔东北思南起事（1857年）；教众分三部，思南为白号，铜仁为红号，思州为黄号（《湘军志》卷十二，咸丰八年）。1859年四月，'
                       '白号军拥立自称崇祯帝十二代孙之朱明月（本名张保山，湄潭人）为秦王，沿用杨龙喜江汉年号，称“大明江汉”（中文维基“朱明月”“刘仪顺”）；大事取决于刘仪顺。1863年正月'
                       '“思南、石阡苗、教合踞荆竹园”（《湘军志》卷十二），以山寨为老巢，四出攻印江、铜仁及湘边；1864年春朱明月称“嗣统真主”，改元嗣统（中文维基；《平黔纪略》系于1866年）。'
                       '李元度围荆竹园二年不下。1868年而止：同治七年元旦（1868年1月25日）席宝田、李元度攻克荆竹园及旁三十六寨（《清史稿》卷四百二十）；朱明月1868年三月被杀，刘仪顺'
                       '旋亦被擒杀。以王号、帝号、年号据有清军莫及之山寨领地九年（I3；S107规则）。标作“大明（朱明月）”，取其年号所冠国号；无英文维基条目（白号军为贵州号军起义之一）。'
                       '证据等级A（I4 v1.24）：最早同时代记载为1858年（王闿运所据湖南奏报）。'}],
    phases=[P(1859, 1864, 'Prince of Qin', '秦王时期',
              'Short phase: the elevation of title in 1864 is a mandatory boundary (v1.19). From the enthronement of Zhu Mingyue as Prince of Qin '
              'under the Jianghan era (1859): the White Banner bands around Sinan and the seizure '
              'of Jingzhuyuan (1863), to his elevation as emperor (1864).', '短阶段：1864年升格称号为必设边界（v1.19）。自朱明月以江汉年号立为秦王（1859年）起：白号诸部据思南一带，取荆竹园（1863年），至称帝（1864年）。'),
            P(1864, 1868, 'Sitong emperor at Jingzhuyuan', '嗣统帝据荆竹园时期',
              'Short phase: an elevation of title (v1.19), from Zhu Mingyue\'s proclamation as True Lord of the Succession with the era Sitong (1864) '
              'to the fall of Jingzhuyuan and his death (1868).', '短阶段：升格称号（v1.19），自朱明月称嗣统真主、改元嗣统（1864年）至荆竹园陷落、其被杀（1868年）。')],
    src=SRC_Z, reason='Great Ming (Zhu Mingyue), the White Banner regime of north-east Guizhou, 1859–1868, Qing era-name sweep (G5d)')
add(ZMY, 'Zhu Mingyue', '朱明月', 1859, 1864, src=SRC_Z, alt_en='Prince of Qin; Zhang Baosan', alt_zh='秦王；张保山',
    nen='Born Zhang Baosan of Meitan; set up by the White Banner army as a descendant of the Chongzhen emperor (fourth month of 1859)',
    nzh='本名张保山，湄潭人；1859年四月白号军以崇祯帝后裔立为秦王')
add(ZMY, 'Zhu Mingyue', '朱明月', 1864, 1868, title='title.emperor', src=SRC_Z, alt_en='True Lord of the Succession', alt_zh='嗣统真主',
    nen='Proclaimed with the era Sitong (spring 1864); killed in the third month of 1868 after the fall of Jingzhuyuan',
    nzh='1864年春改元嗣统；荆竹园陷后于1868年三月被杀')
add(ZMY, 'Liu Yishun', '刘仪顺', 1859, 1868, title='title.chieftain', role='effective_ruler', src=W + ';' + XJZ12,
    nen='Founder of the Lantern-Flower sect from Baoqing, who raised the White Banner army (1857) and "decided all great matters"; captured and killed '
    '(1868)', nzh='宝庆人，灯花教创立者，1857年起白号军，“大事取决于刘仪顺”；1868年被擒杀')
qing_attrs(ZMY, 1859, 1868, SRC_Z, 'The Lantern-Flower sect of the Qinglian (Green Lotus) tradition', '青莲教一系之灯花教', cert_rel='probable')
attr(ZMY, 'ethnic_group', 'eth.miao', 'minor', 1863, 1868, primary='false', src=XJZ12, nen='"The Miao and sectarians of Sinan and Shiqian" at '
     'Jingzhuyuan (Xiangjun zhi)', nzh='荆竹园“思南、石阡苗、教”（《湘军志》）')
attr(ZMY, 'government_type', 'gov.mon.dual', '', 1859, 1868, src=SRC_Z, nen='A puppet Ming prince and emperor with the sect master holding power',
     nzh='明裔傀儡王、帝在上，教首掌实权')
attr(ZMY, 'capital', 'place.jingzhuyuan', 'seat', 1863, 1868, src=SRC_Z, nen='The Jingzhuyuan stockades between Sinan and Shiqian (before 1863 the sect\'s '
     'stockades around Sinan)', nzh='思南、石阡间之荆竹园山寨（1863年前为思南一带教寨）')
d.add_relation(ZMY, QING, 'split_from', start=1859, certainty='certain', source=SRC_Z, note_en='The White Banner rising at Sinan', note_zh='思南白号军起事')
d.add_relation(ZMY, QING, 'merged_into', start=1868, certainty='certain', source=SRC_Z, note_en='Jingzhuyuan stormed by Xi Baotian (1868)',
               note_zh='荆竹园为席宝田攻克（1868年）')
ev('Rising of the White Banner sect', '白号军起事', 'evt.revolt', 1857, 1859, [(ZMY, 'party', 'start'), (QING, 'party')],
   'The Lantern-Flower sect rose at Sinan under Liu Yishun and spread in White, Red and Yellow bands over north-east Guizhou, beside the Miao rising of '
   'the south-east.', '灯花教于思南随刘仪顺起事，分白、红、黄号蔓延黔东北，与黔东南苗民起事并起。', src=W + ';' + XJZ12)
ev('Fall of Jingzhuyuan', '荆竹园之役', 'evt.siege', 1866, 1868, [(ZMY, 'party', 'end'), (QING, 'party')],
   'After Li Yuandu\'s two-year siege failed, Xi Baotian took the north ridge and stormed Jingzhuyuan on the lunar new year of 1868, taking eighteen '
   'stockades in a day and thirty-six more after.', '李元度围攻二年不下，席宝田据北岗，1868年元旦攻克荆竹园，一日平十八寨，其旁三十六寨相继下。', src=SRC_Z)
phz = ids(ZMY)
M(phz[0], 20, 1862, W + ';' + XJZ12, 0.8, 1862,
  'Estimate at 1862: the White Banner country of Sinan, Shiqian, Meitan and Yinjiang in north-east Guizhou (about 20 thousand km²). Population: '
  'estimate.' + NO_CLIO, '1862年之估计：黔东北思南、石阡、湄潭、印江一带白号军所据之地（约2万平方公里）。人口：估计。' + NO_CLIOZ)
M(phz[1], 10, 1866, W + ';' + XJZ12, 0.4, 1866,
  'Estimate at 1866: the Jingzhuyuan stockades and the hills between Sinan and Shiqian under siege (about 10 thousand km²). Population: estimate.' + NO_CLIO,
  '1866年之估计：被围之荆竹园诸寨及思南、石阡间山地（约1万平方公里）。人口：估计。' + NO_CLIOZ)
rate(ZMY, [dict(
    econ=D_('Upland farming under war; raids on Yinjiang, Tongren and Hunan.', '战乱中之山地农耕；四出掠印江、铜仁及湘边。'),
    mil=C_('Held its hills against Guizhou and Hunan troops for years.', '据山多年，抗黔、湘官军。'),
    cult=C_('A sect\'s rites and a Ming pretender; no lasting works.', '教门仪轨与明裔名号；无传世之作。'),
    tech=TECH_QING,
    gov=C_('A sect master ruling through a Ming pretender with his own eras.', '教首借明裔号令，自立年号。'),
    soc=C_('Sectarian peasants with Miao allies in a ruined province.', '残破之省中教门农民与苗民同盟。')), dict(
    econ=D_('A besieged stockade country; granaries in the forts.', '被围之寨区；粮储于寨中。'),
    mil=C_('Withstood Li Yuandu two years; stormed by Xi Baotian (1868).', '抗李元度二年；为席宝田攻克（1868年）。'),
    cult=C_('No lasting works.', '无传世之作。'),
    tech=TECH_QING,
    gov=C_('An emperor in name under the sect master.', '名为皇帝，实由教首。'),
    soc=D_('Captured or killed "almost to a man" at the fall (Xiangjun zhi).', '城破时“俘斩略尽”（《湘军志》）。'))])
d.add_name(ZMY, 'alternative', 'White Banner Army', '白号军', start='1859', end='1868', source=W + ';' + XJZ12, note_en='The sect army that held the regime',
           note_zh='掌此政权之教军')

# ================================================================== 5. Southern Ming: two rival claimants
add(SMING, 'Zhu Hengjia', '朱亨嘉', 1645, 1645, title='title.jianguo', role='rival_claimant', src=W, alt_en='Prince of Jingjiang', alt_zh='靖江王',
    nen='Prince of Jingjiang; proclaimed himself Regent of the State at Guilin (22 September 1645) with the era Xingye, against the Longwu court; seized '
    'by Qu Shisi and Chen Bangfu (14 October 1645) and put to death in Fujian (1646)',
    nzh='靖江王；1645年9月22日于桂林自称监国，改元兴业，与隆武朝廷相抗；10月14日为瞿式耜、陈邦傅所执，1646年于福建被杀')
add(SMING, 'Zhu Changqing', '朱常清', 1648, 1648, title='title.jianguo', role='rival_claimant', src=W, alt_en='Prince of Huai', alt_zh='淮王',
    nen='Prince of Huai; set up as Regent of the State on Nan\'ao by Zheng Chenggong with the era Dongwu (first month of 1648), who did not yet know of '
    'the Yongli Emperor; the regency lapsed when Yongli\'s envoys arrived (tenth month of 1648)',
    nzh='淮王；1648年正月郑成功于南澳拥为监国，改元东武，时郑氏尚不知永历帝已立；十月永历使至，监国罢')

# ================================================================== 6a. Li Yonghe's Shuntian (D3)
SRC_LY = W + ';' + QSG[430] + ';' + XJZ13 + ';' + QSG[21]
if SW['D3'] == 'b':
    place('place.tieshan', 'Tieshan', '铁山', 'Qianwei County', '犍为县', 'The Tieshan hills of Qianwei, Li Yonghe\'s base (1860–1862); the point is that of '
          'Qianwei County.', '犍为铁山，李永和之根据地（1860—1862年）；坐标取今犍为县。', '~Qianwei County', src=SRC_LY)
    LYH = newp('liyonghe', fields={'name_en': 'Shuntian', 'name_zh': '顺天', 'qualifier_en': 'Li Yonghe', 'qualifier_zh': '李永和',
                                   'founder_en': 'Li Yonghe', 'founder_zh': '李永和', 'enwiki': ''},
        spans=[{'start': 1859, 'end': 1862, 'certainty': 'disputed', 'source': SRC_LY,
                'note_en': 'From 1859 (S121 D3 b): Li Yonghe and the brothers Lan Chaoding and Lan Chaozhu rose at Zhaotong (autumn 1859) under the name '
                           'Great Ming Shuntian, Li as King Shuntian and Lan Chaoding as grand marshal (enwiki "Li Yonghe"), crossed into Sichuan (1860), '
                           'took counties on the salt wells of Qianwei, Jingyan and Rong and made the Tieshan hills of Qianwei their base; Lan Chaoding was '
                           'killed before Mianzhou (1861) and Lan Chaozhu led the northern band into Shaanxi. Ends 1862: besieged at Longkong field, Li was '
                           'taken by a feigned surrender (Qing shi gao ch. 430; ch. 21: tenth month of Tongzhi 1). Labelled "Shuntian (Li Yonghe)". '
                           'Evidence tier A (I4 v1.24): first contemporary record 1859 (the Sichuan memorials).',
                'note_zh': '1859年起（S121 D3 b）：李永和与蓝朝鼎、蓝朝柱兄弟于昭通起事（1859年秋），号大明顺天，李称顺天王，蓝朝鼎为大元帅（英文维基“Li Yonghe”），1860年入川，'
                           '陷犍为、井研、荣县盐井诸县，以犍为铁山为根据地；蓝朝鼎1861年死于绵州城下，蓝朝柱率北股入陕。1862年而止：李永和被围于龙孔场，以诈降被擒（《清史稿》卷四百三十；'
                           '卷二十一：同治元年十月）。标作“顺天（李永和）”。证据等级A（I4 v1.24）：最早同时代记载为1859年（四川奏报）。'}],
        phases=[P(1859, 1862, 'Reign of Li Yonghe', '李永和时期', 'The whole polity (1859–1862).', '即整个政权（1859—1862年）。')],
        src=SRC_LY, reason='Shuntian (Li Yonghe) 1859–1862, Qing era-name sweep (G5d; S121 D3 b)')
    add(LYH, 'Li Yonghe', '李永和', 1859, 1862, src=SRC_LY, alt_en='King Shuntian', alt_zh='顺天王', nen='A Hui of Daguan in Yunnan; captured at Longkong '
        'field and executed at Chengdu (1862)', nzh='云南大关回民；于龙孔场被擒，解成都处死（1862年）')
    qing_attrs(LYH, 1859, 1862, SRC_LY, 'Gelaohui oaths; no religious programme is recorded', '哥老会盟誓；未见宗教号召之记载')
    attr(LYH, 'government_type', 'gov.military', '', 1859, 1862, cert='disputed', src=SRC_LY)
    attr(LYH, 'capital', 'place.tieshan', 'seat', 1860, 1862, src=SRC_LY, nen='The Tieshan hills of Qianwei', nzh='犍为铁山')
    d.add_relation(LYH, QING, 'split_from', start=1859, certainty='certain', source=SRC_LY)
    d.add_relation(LYH, QING, 'merged_into', start=1862, certainty='certain', source=SRC_LY, note_en='Li Yonghe captured', note_zh='李永和被擒')
    ev('Li–Lan rebellion', '李蓝起义', 'evt.revolt', 1859, 1865, [(LYH, 'party', 'start'), (QING, 'party')],
       'Bands from Zhaotong under Li Yonghe and the Lan brothers swept through Sichuan, Shaanxi and Gansu until 1865.', '李永和、蓝氏兄弟自昭通起，转战川、陕、甘至1865年。',
       src=SRC_LY)
    M(ids(LYH)[0], 15, 1861, W + ';' + XJZ13, 1.5, 1861, 'Estimate at 1861: the salt-well counties of Qianwei, Jingyan, Rong and Weiyuan around the Tieshan '
      'base (about 15 thousand km²); population estimate.' + NO_CLIO, '1861年之估计：铁山周围犍为、井研、荣县、威远盐井诸县（约1.5万平方公里）；人口估计。' + NO_CLIOZ)
    rate(LYH, [dict(econ=D_('Salt wells seized; the counties plundered.', '据盐井；诸县被掠。'), mil=C_('Swept forty counties; beaten by the Hunan army.', '转掠四十余州县；为湘军所败。'),
                    cult=C_('No lasting works.', '无传世之作。'), tech=TECH_QING, gov=D_('A roving command with a royal title.', '流动之军，称王号令。'),
                    soc=C_('Salt workers and poor peasants; anti-landlord slogans.', '盐工与贫农；“打富济贫”。'))])
else:
    X(name_en='Li Yonghe\'s Shuntian', name_zh='李永和顺天', start=1859, end=1862, outcome='i3', related_polity_id=QING, source=SRC_LY,
      reason_en='S121 D3 a. Li Yonghe and the Lan brothers rose at Zhaotong (1859) as Great Ming Shuntian, Li as King Shuntian, and swept through Sichuan: '
                '"everywhere they passed people fled" (Xiangjun zhi ch. 13); their camp in the Tieshan hills of Qianwei was besieged from 1861 and Li '
                'was taken at Longkong field (Qing shi gao ch. 430; ch. 21: 1862). Lan Chaozhu, as Manifested King of Great Han, roved into Shaanxi '
                'and was killed in 1864. A roving army that held no territory for a year (I3; as Gao Yingxiang, S120).',
      reason_zh='S121 D3 a。李永和与蓝氏兄弟于昭通起事（1859年），号大明顺天，李称顺天王，转掠四川，“所过逃散”（《湘军志》卷十三）；铁山营垒自1861年被围，李于龙孔场被擒'
                '（《清史稿》卷四百三十；卷二十一：1862年）。蓝朝柱称大汉显王，流入陕西，1864年战死。流动之军，无据守一年之地（I3；同高迎祥，S120）。')

# ================================================================== 6b. Song Jipeng's Bailianchi (D4)
SRC_SJ = W + ';' + QSG[21]
if SW['D4'] == 'b':
    place('place.bailianchi', 'Bailianchi', '白莲池', 'Zoucheng', '邹城', 'The White Lotus Pond, Song Jipeng\'s marsh base in Zou County (1860–1863); the '
          'point is that of Zoucheng.', '白莲池，宋继鹏于邹县之水泊根据地（1860—1863年）；坐标取今邹城。', '~Zoucheng', src=SRC_SJ)
    SJP = newp('songjipeng', fields={'name_en': 'Bailianchi', 'name_zh': '白莲池', 'qualifier_en': 'Song Jipeng', 'qualifier_zh': '宋继鹏',
                                     'founder_en': 'Song Jipeng', 'founder_zh': '宋继鹏', 'enwiki': ''},
        spans=[{'start': 1860, 'end': 1863, 'certainty': 'disputed', 'source': SRC_SJ,
                'note_en': 'From 1860 (S121 D4 b): Song Jipeng, master of the Wenxian sect of Zou County, rose with Guo Fenggang of Jining and Li Ba of '
                           'Yuncheng (1860), set up offices with the era Tianzong and held the White Lotus Pond as his base; with the Nian he took Zou '
                           'County (1862). Ends 1863: Senggelinqin stormed the base and Song was killed on Gangshan (Qing shi gao ch. 21: "the White Lotus '
                           'Pond sect bandits of Shandong were pacified", seventh month of Tongzhi 2). Labelled "Bailianchi (Song Jipeng)". Evidence tier A '
                           '(I4 v1.24): first contemporary record 1860.',
                'note_zh': '1860年起（S121 D4 b）：邹县文贤教教主宋继鹏与济宁郭凤冈、郓城李八起事（1860年），设官，年号天纵，据白莲池为根据地；1862年与捻军破邹县。1863年而止：'
                           '僧格林沁攻破其巢，宋继鹏战死于冈山（《清史稿》卷二十一：“山东白莲池教匪平”，同治二年七月）。标作“白莲池（宋继鹏）”。证据等级A（I4 v1.24）：最早同时代记载为'
                           '1860年。'}],
        phases=[P(1860, 1863, 'Reign of Song Jipeng', '宋继鹏时期', 'The whole polity (1860–1863).', '即整个政权（1860—1863年）。')],
        src=SRC_SJ, reason='Bailianchi (Song Jipeng) 1860–1863, Qing era-name sweep (G5d; S121 D4 b)')
    add(SJP, 'Song Jipeng', '宋继鹏', 1860, 1863, title='title.chieftain', src=SRC_SJ, nen='Master of the Wenxian sect, a branch of the White Lotus; killed '
        'on Gangshan (1863)', nzh='白莲教支派文贤教教主；1863年战死于冈山')
    qing_attrs(SJP, 1860, 1863, SRC_SJ, 'The Wenxian sect of the White Lotus tradition', '白莲教系之文贤教')
    attr(SJP, 'government_type', 'gov.theocracy', '', 1860, 1863, cert='disputed', src=SRC_SJ)
    attr(SJP, 'capital', 'place.bailianchi', 'seat', 1860, 1863, src=SRC_SJ, nen='The White Lotus Pond', nzh='白莲池')
    d.add_relation(SJP, QING, 'split_from', start=1860, certainty='certain', source=SRC_SJ)
    d.add_relation(SJP, QING, 'merged_into', start=1863, certainty='certain', source=SRC_SJ, note_en='Taken by Senggelinqin', note_zh='为僧格林沁所破')
    ev('Fall of the White Lotus Pond', '白莲池之役', 'evt.siege', 1863, 1863, [(SJP, 'party', 'end'), (QING, 'party')],
       'Senggelinqin stormed the sect\'s marsh base; Song Jipeng held out on Gangshan and was killed.', '僧格林沁攻破教门水泊之巢；宋继鹏据冈山死战而亡。', src=SRC_SJ)
    M(ids(SJP)[0], 1, 1861, SRC_SJ, 0.1, 1861, 'Estimate: the marsh base and villages of Zou County (about 1 thousand km²); population estimate. '
      'Qing shi gao ch. 21 dates only its end; no source giving its extent could be read (§10 S4).' + NO_CLIO,
      '估计：邹县水泊根据地及村落（约0.1万平方公里）；人口估计。《清史稿》卷二十一仅载其终；未读到记其疆域之来源（§10 S4）。' + NO_CLIOZ)
    rate(SJP, [dict(econ=D_('A marsh base living by raids.', '水泊之巢，以掠为生。'), mil=C_('Took Zou County with the Nian (1862).', '与捻军破邹县（1862年）。'),
                    cult=C_('A sect\'s rites; no lasting works.', '教门仪轨；无传世之作。'), tech=TECH_QING, gov=D_('A sect master with offices and an era.', '教主设官建元。'),
                    soc=C_('Sect members of south-west Shandong.', '鲁西南教众。'))])
else:
    X(name_en='Song Jipeng\'s Bailianchi', name_zh='宋继鹏白莲池', start=1860, end=1863, outcome='i3', related_polity_id=QING, source=SRC_SJ,
      reason_en='S121 D4 a. Song Jipeng, master of the Wenxian sect of Zou County, set up offices with the era Tianzong (1860) in his marsh base of the White '
                'Lotus Pond, took Zou County with the Nian (1862) and was destroyed by Senggelinqin (Qing shi gao ch. 21: "the White Lotus Pond sect '
                'bandits of Shandong were pacified", 1863). A fortified sect base without a held county for a year, as Zhang Lian (S120 D4 a) (I3).',
      reason_zh='S121 D4 a。邹县文贤教主宋继鹏于白莲池水泊设官，年号天纵（1860年），1862年与捻军破邹县，为僧格林沁所灭（《清史稿》卷二十一：“山东白莲池教匪平”，1863年）。'
                '据教门营垒而未据县城一年，同张琏（S120 D4 a）（I3）。')

# ================================================================== 6c. The Kuidong Thirteen Houses (D5)
SRC_K = W + ';' + QSG[6]
if SW['D5'] == 'a':
    X(name_en='Kuidong Thirteen Houses', name_zh='夔东十三家', start=1662, end=1664, outcome='non_polity', related_polity_id=SMING, source=SRC_K,
      reason_en='S121 D5 a. The former Shun generals Li Laiheng, Liu Tizhun, Hao Yongzhong and Yuan Zongdi, with the local lords Wang Guangxing and the '
                'Tan brothers, held the Kuidong hills on the Sichuan–Hubei border as dukes and marquises of the Yongli court (from 1650–1651), and fought '
                'on after the Yongli Emperor\'s execution (1662) until Liu and Hao fell (1663) and Li Laiheng burnt himself on Maolu Mountain (eighth '
                'month of Kangxi 3, 1664; Qing shi gao ch. 6). After 1662 they were an alliance of generals without a head (I5 v1.12, as the Tatars '
                'in S117): the Dingwu emperor said to have reigned among Hao Yongzhong\'s men (1646–1664) rests on Zha Jizuo\'s Zuiwei lu and is '
                'doubted by Gu Cheng and Meng Sen. The houses are in the Southern Ming span note.',
      reason_zh='S121 D5 a。大顺旧将李来亨、刘体纯、郝永忠、袁宗第与地方武装王光兴、三谭，以永历朝公侯据川鄂边夔东山区（1650—1651年起），永历帝遇害（1662年）后续战，至刘、郝败亡'
                '（1663年），李来亨于茅麓山举家自焚（康熙三年八月，1664年；《清史稿》卷六）。1662年后为无首领之诸将同盟（I5 v1.12，同S117之塔塔儿）：传于郝永忠营中称帝之定武帝'
                '（1646—1664年）仅见查继佐《罪惟录》，顾诚、孟森疑之。诸家事见南明之时段注。')
else:
    sp = d.spans(SMING)[0]
    d.set_span(SMING, 1, end=1664, source=SRC_K,
               note_en=sp['note_en'].replace('Ends with the execution of the Yongli Emperor at Kunming (1662), after his flight to Burma (1659) and his '
                                             'surrender by the Burmese (1661) (Britannica: captured, taken back to China and executed).',
                                             'The Yongli Emperor was executed at Kunming (1662), after his flight to Burma (1659) and his surrender by the '
                                             'Burmese (1661) (Britannica). Ends 1664 (S121 D5 b): the Kuidong Thirteen Houses, Yongli dukes and marquises '
                                             '(Li Laiheng, Liu Tizhun, Hao Yongzhong, Yuan Zongdi, Wang Guangxing), held the Sichuan–Hubei hills until '
                                             'Li Laiheng burnt himself on Maolu Mountain (eighth month of Kangxi 3, 1664; Qing shi gao ch. 6).'),
               note_zh=sp['note_zh'] + '（S121 D5 b）终止改为1664年：夔东十三家以永历公侯（李来亨、刘体纯、郝永忠、袁宗第、王光兴）据川鄂山区，至李来亨于茅麓山自焚（康熙三年八月，'
                                       '1664年；《清史稿》卷六）。')
    d.link_event('E00686', SMING, role='party', marks='', note_en='The emperor\'s death; the Kuidong generals fought on to 1664',
                 note_zh='皇帝遇害；夔东诸将续战至1664年', source=SRC_K)
    ev('Fall of Maolu Mountain', '茅麓山之役', 'evt.siege', 1663, 1664, [(SMING, 'party', 'end'), (QING, 'party')],
       'Qing armies of three provinces with banner troops blockaded the Kuidong hills; Li Laiheng, starved on Maolu Mountain, burnt himself with his family.',
       '三省清军会八旗围困夔东；李来亨困守茅麓山，粮尽举家自焚。', src=SRC_K)

# ================================================================== 7. Records (zhwiki 中国年号列表; 南明 and 清朝 tables)
NONE_READ = ' No independent source could be read.'
NONE_READ_ZH = '未读到独立来源。'
X(name_en='Liu Gongxian\'s Later Han', name_zh='刘公显后汉', start=1645, end=1645, outcome='i3', related_polity_id=SMING, source=ZW,
  reason_en='Liu Gongxian of Jieyang and his "nine armies" rose (sixth month of 1645) with the state name Later Han and the era Dasheng, fifteen camps '
            'and seals of office, attacked Jieyang and accepted the Longwu court\'s amnesty in the tenth month (zhwiki): about five months as a state (I3).'
            + NONE_READ,
  reason_zh='揭阳刘公显与“九军”起事（1645年六月），国号后汉，建元大昇，设十五大营及符印，攻揭阳，十月受隆武朝招安（中文维基）：建国约五个月（I3）。' + NONE_READ_ZH)
X(name_en='Qin Shangxing\'s Chongxing', name_zh='秦尚行重兴', start=1644, end=1644, outcome='i3', related_polity_id=QING, source=ZW,
  reason_en='Qin Shangxing and others rose at Qingzhou in Shandong with the era Chongxing (ninth month of 1644) and were put down by Wang Guodong in the '
            'twelfth month (zhwiki, after Li Chongzhi): four months (I3).' + NONE_READ,
  reason_zh='秦尚行等于山东青州聚众，改元重兴（1644年九月），十二月为王国栋所平（中文维基，据李崇智）：四个月（I3）。' + NONE_READ_ZH)
X(name_en='Jiang Erxun\'s Ming Zhongxing', name_zh='蒋尔恂大明中兴', start=1647, end=1647, outcome='i3', related_polity_id=QING, source=ZW,
  reason_en='The licentiate Jiang Erxun took Li County in Zhili, killed the magistrate and proclaimed "the first year of Great Ming Zhongxing" (1647), '
            'broke into Hejian and was destroyed within the year (zhwiki): I3.' + NONE_READ,
  reason_zh='生员蒋尔恂陷直隶蠡县，杀知县，建元“大明中兴元年”（1647年），东破河间，年内败灭（中文维基）：I3。' + NONE_READ_ZH)
X(name_en='Zhu Hongji\'s Tianzheng (the Yuyuan army)', name_zh='朱鸿基天正（榆园军）', start=1648, end=1648, outcome='i3', related_polity_id=QING, source=ZW,
  reason_en='The Yuyuan army of the elm groves of Caozhou (1644–1655) set up the Ming clansman Zhu Hongji as Zhongyi Wang with the era Tianzheng (fifth '
            'month of 1648), took Cao County, Caozhou, Dingtao and Chengwu, and lost them to Jirgalang in the ninth month (zhwiki "朱鴻基", "榆园军"): '
            'five months with a held territory; otherwise a band in the groves (I3).' + NONE_READ,
  reason_zh='曹州榆园军（1644—1655年）拥明宗室朱鸿基为忠义王，建元天正（1648年五月），复曹县、曹州、定陶、城武，九月为济尔哈朗所破（中文维基“朱鴻基”“榆园军”）：'
            '据地五个月，其余时为林中之众（I3）。' + NONE_READ_ZH)
X(name_en='Yang Qilong\'s Guangde', name_zh='杨起隆广德', start=1673, end=1673, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[6],
  reason_en='Yang Qilong, claiming to be Zhu Cijiong, "the third heir" of the Ming, plotted a rising in Beijing with the era Guangde (twelfth month of '
            '1673); the plot was discovered, his allies killed, and he was taken in Shaanxi in 1680 (zhwiki). A plot without territory (I3).',
  reason_zh='杨起隆诈称明“朱三太子”朱慈炯，于北京谋起事，改元广德（1673年十二月）；事泄，党羽被杀，1680年于陕西被擒（中文维基）。无据地之密谋（I3）。')
X(name_en='Zhu Yigui\'s Great Ming (Yonghe)', name_zh='朱一贵大明（永和）', start=1721, end=1721, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[8],
  reason_en='Zhu Yigui and Du Junying took the prefectural city of Taiwan (1 May 1721); Zhu was enthroned as Zhongxing Wang with the state name Great Ming '
            'and the era Yonghe and named over a thousand officials, but Shi Shipiao and Lan Tingzhen landed in June and he was captured on 28 June '
            '(enwiki "Zhu Yigui"; zhwiki "朱一貴事件"): about two months (I3).',
  reason_zh='朱一贵与杜君英陷台湾府城（1721年5月1日），朱即位为中兴王，国号大明，年号永和，封官千余；6月施世骠、蓝廷珍登岸，6月28日朱被擒（英文维基“Zhu Yigui”；中文维基'
            '“朱一貴事件”）：约两个月（I3）。')
X(name_en='Wang Lun\'s rising', name_zh='王伦起事', start=1774, end=1774, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[13],
  reason_en='Wang Lun, master of the Qingshui (White Lotus) sect, rose at Shouzhang (ninth month of 1774), took Yanggu, Tangyi and the old city of Linqing '
            'and was destroyed within a month (enwiki "White Lotus Rebellion"; zhwiki "王伦起义"). Not in the era lists (no era recorded); I3.',
  reason_zh='清水教首王伦于寿张起事（1774年九月），陷阳谷、堂邑及临清旧城，一月内败灭（英文维基“White Lotus Rebellion”；中文维基“王伦起义”）。不在年号表中（未见年号）；I3。'
)
X(name_en='Chen Zhouquan\'s Tianyun', name_zh='陈周全天运', start=1795, end=1795, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[15],
  reason_en='The Heaven and Earth Society leader Chen Zhouquan took Lukang and Changhua with the era Tianyun (third month of 1795) and was captured at '
            'Douliu within days (zhwiki "陳周全"): I3.',
  reason_zh='天地会首陈周全以天运年号陷鹿港、彰化（1795年三月），数日后于斗六被擒（中文维基“陳周全”）：I3。')
X(name_en='White Lotus sect armies (Tianyun, Wanli)', name_zh='白莲教诸军（天运、万利）', start=1796, end=1798, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[16],
  reason_en='In the White Lotus Rebellion (E00699) the bands of Nie Jieren and Zhang Zhengmo at Yidu and of Lin Zhihua and Qin Jiayao at Changyang used '
            'the era Tianyun (1796–1798), and Wang Congr\'s Xiangyang Yellow band the era Wanli (1796–1798), roving through Hubei, Henan, Sichuan and '
            'Shaanxi until Wang threw herself from a cliff (1798) (zhwiki). Roving armies without a held territory and without a proclaimed state (I3).'
           ,
  reason_zh='川楚白莲教起义（E00699）中，宜都聂杰人、张正谟及长阳林之华、覃加耀诸部用天运年号（1796—1798年），襄阳黄号王聪儿用万利年号（1796—1798年），转战鄂、豫、川、陕，'
            '1798年王聪儿跳崖死（中文维基）。流动之军，无据守之地，未建国号（I3）。')
X(name_en='Wang Nangxian\'s rising at Nanlong', name_zh='王囊仙南笼起事', start=1797, end=1797, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[16],
  reason_en='The Buyei prophetess Wang Nangxian ("Immortal Lady") and Wei Chaoyuan rose at Nanlong (first month of 1797) with the eras Xianda and Tianshun, '
            'Dongsa as capital and offices, took Nanlong, Ceheng, Zhenfeng and Xingyi and threatened Guiyang; Lebao took Dongsa and Dangzhang and '
            'captured both (eighth–ninth month of 1797) (zhwiki): about eight months (I3).',
  reason_zh='布依族“囊仙”王囊仙与韦朝元于南笼起事（1797年正月），年号仙大、天顺，以洞洒为京城，设官，陷南笼、册亨、贞丰、兴义，逼贵阳；勒保攻克洞洒、当丈，二人被擒'
            '（1797年八—九月）（中文维基）：约八个月（I3）。')
X(name_en='Cai Qian\'s Guangming', name_zh='蔡牵光明', start=1805, end=1809, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[16],
  reason_en='The pirate Cai Qian styled himself Zhenhai Wang with the era Guangming (1805) and attacked Taiwan, holding Fengshan and besieging the '
            'prefectural city (1806) before withdrawing to sea; he blew up his ship in battle with Wang Delu and Qiu Lianggong (1809) (enwiki "Cai '
            'Qian"; zhwiki). A fleet that held no land territory for a year (I3).',
  reason_zh='海盗蔡牵自称镇海王，年号光明（1805年），攻台湾，据凤山、围府城（1806年）后退回海上；1809年与王得禄、邱良功海战，自炸其船而死（英文维基“Cai Qian”；中文维基）。'
            '舰队未据陆地一年（I3）。')
X(name_en='Li Wencheng\'s Shuntian (Eight Trigrams)', name_zh='李文成顺天（天理教）', start=1813, end=1813, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[16],
  reason_en='The Heavenly Principle sect took Hua County (ninth month of 1813), proclaimed Li Wencheng "Great Ming Tianshun Li, True Lord" with the era '
            'Shuntian, while Lin Qing\'s men broke into the Forbidden City; Li burnt himself at Sizhai and Hua fell in the twelfth month (enwiki "Eight '
            'Trigrams uprising of 1813"; zhwiki): three months (I3).',
  reason_zh='天理教陷滑县（1813年九月），推李文成为“大明天顺李真主”，建元顺天，林清党攻入紫禁城；李于司寨自焚，滑县十二月破（英文维基“Eight Trigrams uprising of 1813”；'
            '中文维基）：三个月（I3）。')
X(name_en='Zhao Jinlong\'s Jinlong', name_zh='赵金龙金龙', start=1832, end=1832, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[18],
  reason_en='The Yao leader Zhao Jinlong rose at Jianghua (end of 1831), called himself Jinlong Wang with the era Jinlong, killed the Hunan provincial '
            'commander and raided a dozen counties of the Hunan–Guangdong–Guangxi border until killed at Yangquan (fourth month of 1832) (zhwiki): '
            'about five months (I3).',
  reason_zh='瑶族赵金龙于江华起事（1831年底），称金龙王，改元金龙，杀湖南提督，转掠湘粤桂边十余县，1832年四月战死于洋泉（中文维基）：约五个月（I3）。')
X(name_en='Zhang Bing\'s Tianyun', name_zh='张丙天运', start=1832, end=1832, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[18],
  reason_en='Zhang Bing rose at Jiayi (intercalary ninth month of 1832) as Generalissimo of the Founding with the era Tianyun, with Xu Cheng at Fengshan '
            'and Huang Cheng at Changhua (era "Daming zhu"), failed before Jiayi and was taken in the twelfth month (zhwiki "張丙", "黃城"): three months (I3).'
           ,
  reason_zh='张丙于嘉义起事（1832年闰九月），称开国大元帅，年号天运，许成起于凤山，黄城起于彰化（年号“大明主”），攻嘉义不克，十二月被擒（中文维基“張丙”“黃城”）：三个月（I3）。'
)
X(name_en='Lan Zhengzun\'s Gangjian', name_zh='蓝正樽刚健', start=1836, end=1836, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[18],
  reason_en='The Yao and Han of the Qinglian sect at Xinning rose under Lan Zhengzun as King Wei with the era Gangjian and thirteen articles of government '
            '(1835–1836), attacked Wugang (second month of 1836) and were dispersed (zhwiki): under a year (I3).',
  reason_zh='新宁青莲教瑶、汉众随蓝正樽起事，称卫王，改元刚健，立政纲十三条（1835—1836年），1836年二月攻武冈，旋溃散（中文维基）：不足一年（I3）。')
X(name_en='Huang Demei\'s Xiamen (Tiande)', name_zh='黄德美厦门（天德）', start=1853, end=1853, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[20],
  reason_en='The Small Swords of southern Fujian under Huang Demei and Huang Wei rose at Haicheng (May 1853), took Zhangzhou, Xiamen, Tong\'an and Zhangpu, '
            'set up a headquarters at Xiamen with the era Tiande and sought union with the Taiping; Xiamen fell to the Qing on 11 November 1853 and '
            'Huang Demei was killed (zhwiki, after Luo Ergang): about six months (I3).',
  reason_zh='闽南小刀会黄德美、黄威于海澄起事（1853年5月），陷漳州、厦门、同安、漳浦，于厦门设帅府，用天德年号，遣使求附太平天国；1853年11月11日厦门失守，黄德美被杀'
            '（中文维基，据罗尔纲）：约六个月（I3）。')
X(name_en='Lin Gong\'s Fengshan', name_zh='林恭据凤山', start=1853, end=1853, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[20],
  reason_en='Lin Gong took the Fengshan county seat in Taiwan and killed the magistrate (28 April 1853), using the Small Swords\' era Tiande, held Donggang '
            'after losing Fengshan and was handed over by his own men (27 July 1853) (zhwiki): three months (I3).',
  reason_zh='林恭陷台湾凤山县城，杀知县（1853年4月28日），用小刀会天德年号，失凤山后据东港，1853年7月27日为部将缚献（中文维基）：三个月（I3）。')
X(name_en='Lin Wanqing\'s Red Coin Society', name_zh='林万青红钱会', start=1853, end=1857, outcome='i3', related_polity_id=QING, source=ZW,
  reason_en='Lin Wanqing of Yongchun rose with the Red Coin Society (fourth month of 1853), using the era Tiande, and took Dehua, Yongchun, Yong\'an, '
            'Datian, Youxi, Sha County and Xianyou, each soon retaken; he accepted Taiping titles (1855) and was killed by militia (1857) (zhwiki): a '
            'roving band without a held territory for a year (I3).' + NONE_READ,
  reason_zh='永春林万青率红钱会起事（1853年四月），用天德年号，陷德化、永春、永安、大田、尤溪、沙县、仙游，旋皆被复；1855年受太平天国封职，1857年为团练所杀（中文维基）：'
            '流动之众，无据守一年之地（I3）。' + NONE_READ_ZH)
X(name_en='Yang Longxi\'s Jianghan', name_zh='杨龙喜江汉', start=1854, end=1855, outcome='i3', related_polity_id=NEW['zhumingyue'], source=ZW + ';' + QSG[20],
  reason_en='The vegetarian-sect leader Yang Longxi rose at Jiuba in Tongzi (eighth month of 1854) as Generalissimo with the era Jianghan, took Tongzi and '
            'Renhuai and set up Shu Guangfu as emperor; the Sichuan army retook Tongzi (first month of 1855; Qing shi gao ch. 20) and he was killed '
            'in the third month of 1855 (zhwiki): about seven months (I3). His era was revived by the White Banner regime (1859).',
  reason_zh='斋教首杨龙喜于桐梓九坝起事（1854年八月），称都督大元帅，建元江汉，陷桐梓、仁怀，尊舒光富为帝；川军复桐梓（1855年正月，《清史稿》卷二十），1855年三月被杀'
            '（中文维基）：约七个月（I3）。其年号为白号军所沿用（1859年）。')
X(name_en='Shengping Tianguo', name_zh='升平天国', start=1854, end=1857, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[406] + ';' + QSG[408],
  reason_en='The Heaven and Earth Society bands of Hu Youlu and Zhu Hongying took Guanyang (1854) and proclaimed the Shengping Tianguo with the era Taiping '
            'Tiande, Hu as Dingnan Wang and Zhu as Zhennan Wang (zhwiki); "each with ten thousand men, styled kings", they raided the Hunan border '
            '(Qing shi gao ch. 408). Wang Zhen retook Guanyang and Dong\'an and Hu was killed (1855; ch. 406); Zhu roved into Liuzhou and Guizhou until '
            '1857. A roving army whose towns were held for months (I3).',
  reason_zh='天地会胡有禄、朱洪英诸部陷灌阳（1854年），建升平天国，年号太平天德，胡称定南王，朱称镇南王（中文维基）；“各拥万人，称王号”，时扰湘边（《清史稿》卷四百零八）。'
            '王珍复灌阳、东安，胡有禄被斩（1855年；卷四百零六）；朱洪英流入柳州、贵州至1857年。流动之军，所据城邑仅数月（I3）。')
X(name_en='Zhao Bangbi\'s Later Song', name_zh='赵邦璧后宋', start=1855, end=1856, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[20],
  reason_en='Zhao Bangbi of Suizhou rose in the Dahong mountains with the state name Later Song and the era Xinmin (ninth month of 1855) and was taken '
            'in the eleventh month of 1856 (zhwiki era list; Qing shi gao ch. 20 records Guanwen\'s report that the Suizhou bandits were put down and '
            'their chief captured, 1856). Known only as a mountain band; no held county is recorded (I3).',
  reason_zh='随州赵邦璧于大洪山起事，国号后宋，建元新民（1855年九月），1856年十一月被擒（中文维基年号表；《清史稿》卷二十载官文奏剿办随州土匪、匪首就擒，1856年）。'
            '仅知为山中之众，未见据县城之记载（I3）。')
X(name_en='Mu Shenghua\'s Chengzheng', name_zh='穆生华成正', start=1863, end=1863, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[21],
  reason_en='The Jahriyya akhund Mu Shenghua, leader of the "Southern Eight Camps" of the Gansu Hui (from 1862), took Pingliang (eighth month of 1863) and '
            'proclaimed the state of Chengzheng with Ma Hualong as its nominal head, who refused it, so the state was given up; Pingliang was retaken in '
            'the tenth month (zhwiki): two months (I3). The Hui risings of Gansu are proposed for G5e.',
  reason_zh='哲赫忍耶阿訇穆生华率甘肃回民“南八营”（1862年起），1863年八月破平凉，建“成正国”，遥尊马化龙，马拒之，遂罢；十月平凉被复（中文维基）：两个月（I3）。甘肃回民诸部拟列入G5e。'
)
X(name_en='Republic of Formosa', name_zh='台湾民主国', start=1895, end=1895, outcome='i3', related_polity_id=QING, source=W,
  reason_en='Proclaimed at Taipei on 23 May 1895 against the cession of Taiwan to Japan, with Tang Jingsong as president and the era Yongqing (implying '
            'loyalty to the Qing); Tang fled after the fall of Keelung, Liu Yongfu led a second government at Tainan, and the republic ended when Tainan '
            'fell on 21 October 1895: 151 days (enwiki "Republic of Formosa"). Under the year, as the Ezo Republic (C160, five months) (I3).' + NONE_READ,
  reason_zh='1895年5月23日于台北宣布成立，以抗割台于日本，唐景崧为总统，年号永清（示奉清朝为宗主）；基隆失守后唐出走，刘永福于台南主持第二共和，1895年10月21日台南陷落而亡：'
            '151日（英文维基“Republic of Formosa”）。不足一年，同虾夷共和国（C160，五个月）（I3）。' + NONE_READ_ZH)

d.save()
print('S121 new polities:', NEW, 'switches:', SW)
