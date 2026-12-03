"""S120 — S3-G01-G5c: East Asia gap-filling after 1500, part 3: the Xinjiang regimes of 1864 (Rashidin's Kucha, Habibullah's Khotan, the Ili
Sultanate, Tuo Ming's Urumqi) and the start of the Ming–Qing era-name sweep (the regimes of 1368–1644: She Chongming's Great Liang, An Bangyan's
Shuixi, Deng Maoqi's rising and twelve records).
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S120-G01-G5c.md. Template: changes/S119_G01_G5b.py.

Sizing (workflow.md, gap-batch rule of S119): the four Xinjiang regimes alone are about 5 phases and 8 ruler rows, under the rule's floor, so the
Ming part of the era-name sweep (zhwiki 中国年号列表, table 明朝统治地区其他势力年号) is merged in. G5d keeps the rest: the Southern Ming-area and Qing
era-name regimes (the Small Swords' Shanghai, the Dacheng state of Xunzhou, etc.).

Rules applied (no new rule): the S107 rule (a rebel is a polity from the year he proclaims a state: royal or imperial title, state name, or a court
with its own era; I3 at least about one year of held territory) and the S114 D4 a I1 control rule (a holder of a defined territory counts from the
year he kept his own army, administration and revenue there beyond the court's reach, whatever his titles).

This script:
  1. Kucha (Rashidin Khoja) 1864–1867 — add.
  2. Khotan (Habibullah) 1864–1867 — add.
  3. Ili Sultanate 1864–1871 — add (two phases).
  4. Urumqi (Tuo Ming) 1864–1870/1872 — add (D1 end).
  5. Great Liang (She Chongming) 1621–1623/1629 — add (D2 end).
  6. Fujian (Deng Maoqi) 1448–1449 — D3: add, or record i3.
  7. Zhang Lian's Feilong 1560–1562 — D4: record i3, or add.
  8. Shuixi (An Bangyan) 1622–1630 — D5: add, or record i1.
  9. Records: Siddiq Beg's Kashgar (i3), Yarkand under the Dungans (defer), and the Ming era-name regimes (i3).

Switches (recommendation first):
  D1 'a' Urumqi ends 1870 (Yakub Beg took Urumqi and Tuo Ming submitted; nominal end 1872, his death at Manas) | 'b' ends 1872.
  D2 'a' Great Liang ends 1623 (the Ming took Yongning and She Chongming fled to Shuixi without territory of his own; nominal end 1629) |
     'b' ends 1629 (He called himself King of Great Liang again in 1628 and led his own army until killed in 1629).
  D3 'a' Deng Maoqi's regime 1448–1449 added (King Who Levels, officials, twenty-odd counties; about twelve months, with his nephew to late
     1449) | 'b' recorded i3 (under the year with the proclaimed title alone).
  D4 'a' Zhang Lian recorded i3 (the Ming shi calls him a bandit who took towns; his emperor title and state name are known only from a later
     private history via zhwiki, as Meng Haigong in S107 D2) | 'b' added 1560–1562 (Feilong, emperor "Feilong renzhu", a mountain palace).
  D5 'a' Shuixi under An Bangyan 1622–1630 added under the S114 D4 a I1 control rule (own army and territory beyond the court's reach for eight
     years) | 'b' recorded i1 (a Ming native commission in revolt that proclaimed no state; the child tusi An Wei remained its head).

Run from the repo root:  python changes/S120_G01_G5c.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S120_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S120')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
MING, QING, YET, RUSSIA = 'P00664', 'P00831', 'P01541', 'P00600'
E_DUNGAN = 'E00704'
DATE = '2026-11-11'
SCHUYLER, KUROP, BOULGER = 'schuyler1876', 'kuropatkin1882', 'boulger1878'
MS = {n: f'mingshi{n}_ws' for n in (11, 117, 165, 166, 172, 178, 206, 212, 257, 309, 312, 316)}

# ------------------------------------------------------------------ sources
WS_NOTE = 'Read in the built-in browser on 2026-11-11 through the Wikisource API'
d.add_source(SCHUYLER, 'Eugene Schuyler, Turkistan: Notes of a Journey in Russian Turkistan, Khokand, Bukhara and Kuldja, vol. 2 (New York: Scribner, '
             'Armstrong, 1877; first published 1876), ch. on Kuldja, pp. 173–187', 'https://archive.org/details/turkistannotes02schu', DATE,
             'Read through the archive.org full text in the built-in browser: the Dungan and Taranchi rising at Kuldja (November 1864), the fall of Ili '
             '(Huiyuan) in January 1866, the Taranchi defeat of the Dungans (April–May 1867), the succession Abdrasul Amir, Mazam Khan, Patcha Hodja, '
             'his successor, Maltchet Akhun and Abil Ogla (Ala Khan), who "took the title of Sultan"; the Sultan\'s envoys to Vierny (March 1868); '
             'the Russian campaign of June–July 1871: the Sultan surrendered on 3 July and Kolpakovsky entered the capital on 4 July')
d.add_source(KUROP, 'A. N. Kuropatkin, Kashgaria, Eastern or Chinese Turkistan, trans. W. E. Gowan (Calcutta: Thacker, Spink, 1882), ch. VI',
             'https://archive.org/details/kashgariaeastern00kurorich', DATE,
             'Read through the distantreader.org full text (web fetch, in parts): Rasheddin of Koocha "proclaimed Khan", his rule recognised in Aksu, '
             'Kashgar, Karashar and Turfan "with the exception of the town of Khotan" (pp. 156–158); Habi-Boolla of Khotan "assumed the title of '
             'padshah (king) and began to coin money in his own name" (p. 158); Yakoob Bek united Kashgar, Yarkand and Khotan in 1866–67 and Habi-Boolla '
             'was slain in his camp (p. 170); the campaign against Rasheddin at Koocha in the summer of 1867 (pp. 170–171); Urumchi occupied in '
             '1869–70 (p. 177). Kuropatkin dates the first rising to 1862–1863')
d.add_source(BOULGER, 'Demetrius Charles Boulger, The Life of Yakoob Beg, Athalik Ghazi and Badaulet, Ameer of Kashgar (London: W. H. Allen, 1878)',
             'https://archive.org/details/lifeofyakoobbega00boul', DATE,
             'Read through the distantreader.org full text (web fetch, parts only): Habibulla the Mufti held supreme control in Khotan; Khotan seized '
             'and its leaders massacred "early in the year 1867" (pp. 122–123); Kucha taken in 1867 after a siege (pp. 129–130); the Russians entered '
             'Kuldja in 1871 (p. 133)')
MS_CH = {11: 'Basic Annals 11 (Jingtai): Huang Xiaoyang\'s rising (1449) and his death (fifth month of Jingtai 1, 1450)',
         117: 'Biographies 5, Princes 2: Zhu Chenhao, Prince of Ning, whose revolt lasted 43 days (1519)',
         165: 'Biographies 53: Ding Xuan, with Deng Maoqi, who styled himself King Who Levels, set up officials and took twenty-odd counties (1448), '
              'and was killed before Yanping (second month of 1449)',
         166: 'Biographies 54: Li Zhen, with Li Tianbao, who "usurped the title of king" with the era Wulie and was captured (1460)',
         172: 'Biographies 60: Yang Xinmin and the siege of Guangzhou by Huang Xiaoyang; the zan names Liu Tong and Shi Long as leaders of the '
              'Jing–Xiang refugees',
         178: 'Biographies 66: Xiang Zhong, with Liu Tong\'s band and Li Yuan, who "falsely styled himself King Ping" among the Jing–Xiang refugees '
              '(1470–1471)',
         206: 'Biographies 94: the great bandit Cai Boguan of Sichuan captured in the first month of Jiajing 45 (1566)',
         212: 'Biographies 100: Yu Dayou, with the Raoping bandit Zhang Lian, who "took towns for years" and was captured (1561–1562)',
         257: 'Biographies 145: Zhao Yan, with Xu Hongru, who styled himself Emperor Zhongxing Fulie with the era Dacheng Xingsheng (1622)',
         309: 'Biographies 197, Roving Bandits: Gao Yingxiang, who called himself Chuang Wang, and Wang Daliang, who called himself King of Daliang '
              '(1628–1629)',
         312: 'Biographies 200, Native Chieftains of Sichuan 2: Yongning — She Chongming\'s revolt, his state name Great Liang (1621), the fall of '
              'Chongqing (1622) and Yongning (1623), his flight to Shuixi, his title King of Great Liang (1628) and death (1629)',
         316: 'Biographies 204, Native Chieftains of Guizhou: Shuixi — An Bangyan\'s revolt with the child tusi An Wei (1622), Song Wanhua\'s title King '
              'of Luodian, the siege of Guiyang, An Bangyan\'s title Grand Elder of the Four Borders (1628), his death (1629) and An Wei\'s surrender (1630)'}
for n, what in MS_CH.items():
    d.add_source(MS[n], f'Zhang Tingyu et al., Ming shi (明史), ch. {n}, ' + what.split(':')[0] + ', read on Chinese Wikisource',
                 f'https://zh.wikisource.org/wiki/明史/卷{n}', DATE, WS_NOTE + ': ' + what.split(': ', 1)[1] if ': ' in what else WS_NOTE)

# ------------------------------------------------------------------ vocabulary
d.add_term('religions', source=W, id='rel.bimoism', en='Bimoism', zh='毕摩教', parent='rel.east_asian_religions', level='tradition', wikidata='',
           note_en='The traditional religion of the Yi (Nuosu), led by bimo priests', note_zh='彝族（诺苏）之传统宗教，由毕摩主持')
if SW['D5'] == 'a':
  d.add_term('titles', source=W + ';' + MS[316], id='title.xuanweishi', en='Pacification Commissioner', zh='宣慰使', parent='', gender='m',
           note_en='The highest rank of Ming and Qing native chieftain (tusi), hereditary under court investiture',
             note_zh='明清土司之最高职，世袭而须朝廷授职')
def place(pid, en, zh, men, mzh, nen, nzh, req, country='CHN', src=W):
    # coordinates left empty so that fetch_wikidata.py fills them (S116a lesson); '~' = coordinates only
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=country, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.kuqa', 'Kucha', '库车', 'Kuqa', '库车', 'The town of Kucha, seat of Rashidin Khoja (1864–1867).', '库车城，热西丁和卓所驻（1864—1867年）。', 'Kuqa')
place('place.ilchi', 'Ilchi (Khotan)', '额里齐（和阗）', 'Hotan', '和田', 'Ilchi, the city of Khotan, seat of Habibullah (1864–1867).',
      '额里齐，即和阗城，哈比布拉所驻（1864—1867年）。', 'Hotan')
place('place.urumqi', 'Ürümqi (Dihua)', '乌鲁木齐（迪化）', 'Ürümqi', '乌鲁木齐', 'Ürümqi, the Han city of Dihua with the Manchu fort of Gongning, '
      'seat of Tuo Ming (1864–1870).', '乌鲁木齐，迪化汉城与巩宁满城，妥明所驻（1864—1870年）。', 'Ürümqi')
place('place.yongning_ming', 'Yongning', '永宁', 'Xuyong County', '叙永县', 'Yongning, seat of the She family\'s Pacification Commission and of '
      'She Chongming (to 1623); the point is that of Xuyong County.', '永宁宣抚司及奢崇明所驻（至1623年）；坐标取今叙永县。', '~Xuyong County',
      src=W + ';' + MS[312])
if SW['D5'] == 'a':
  place('place.dafang', 'Dafang', '大方', 'Dafang County', '大方县', 'Dafang, the stronghold of the An family of Shuixi.', '大方，水西安氏之巢。',
      '~Dafang County', src=W + ';' + MS[316])
if SW['D3'] == 'a':
  place('place.shaxian', 'Sha County', '沙县', 'Shaxian District', '沙县区', 'Sha County, where Deng Maoqi rose and held the Chenshan stockade (1448).',
      '沙县，邓茂七起事并据陈山寨（1448年）。', '~Shaxian District', src=W + ';' + MS[165])

# ------------------------------------------------------------------ helpers (as S119)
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
TECH_OASIS = C_('The ordinary technology of the oases in its time.', '其时绿洲通行之技术。')
TECH_MING = C_('The ordinary technology of Ming China in its time.', '其时明朝通行之技术。')
def oasis_attrs(pid, s, e, src, eth='eth.uyghur', eth_en='The Turki of the oases (later called Uyghurs)', eth_zh='诸绿洲之突厥语居民（后称维吾尔）'):
    attr(pid, 'ethnic_group', eth, 'ruling', s, e, src=src, nen=eth_en, nzh=eth_zh)
    attr(pid, 'language', 'lang.chagatai_turkic', 'official', s, e, src=W, nen='Chagatai, the written language of the oases', nzh='察合台文，诸绿洲之书面语')
    attr(pid, 'religion', 'rel.sunni_islam', 'official', s, e, src=src, nen='A holy war against the "infidels" proclaimed by its leaders',
         nzh='其首领宣布对“异教徒”之圣战')
def ming_attrs(pid, s, e, src, rel_en, rel_zh, cert_rel='disputed'):
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.chinese', 'official', s, e, primary='false', src=W, nen='Spoken language of the administration', nzh='官府口语')
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src=W, nen='Titles and documents in Literary Chinese', nzh='名号文书用文言文')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, cert=cert_rel, src=src, nen=rel_en, nzh=rel_zh)

SRC_X = W + ';' + KUROP + ';' + BOULGER
TIER_X = ('Evidence tier A (I4 v1.24): first contemporary record 1864 (the Qing memorials and the Muslim chronicles used by Kim 2004; '
          'Russian and British reports from 1865).')
TIER_XZ = '证据等级A（I4 v1.24）：最早同时代记载为1864年（清廷奏报及金浩东2004所用穆斯林史书；1865年起有俄、英报告）。'
NO_CLIO = ' No count survives and Cliopatria has no shape for it (D11).'
NO_CLIOZ = '无户口可考，Cliopatria无其图形（D11）。'

# ================================================================== 1. Kucha (Rashidin Khoja), 1864–1867
KUC = newp('kucha', fields={'name_en': 'Kucha', 'name_zh': '库车', 'qualifier_en': 'Rashidin Khoja', 'qualifier_zh': '热西丁和卓',
                            'founder_en': 'Rashidin Khoja', 'founder_zh': '热西丁和卓', 'enwiki': ''},
    spans=[{'start': 1864, 'end': 1867, 'certainty': 'probable', 'source': SRC_X,
            'note_en': 'From 1864: on the night of 3–4 June 1864 the Dungans of Kucha rose, joined by the Turki townsmen, killed the Qing amban Saling\'a '
                       'and the hakim beg, and, when the old prince Ahmad refused to lead them and was killed, raised the dervish Rashidin (c. 1808–1867), '
                       'custodian of the shrine of his ancestor Arshad al-Din, as Khan Khoja (enwiki "Dungan Revolt"; zhwiki). Kuropatkin, writing from '
                       'Kashgarian informants, has him "proclaimed Khan" and dates the first rising to 1862–1863 (Russian reckoning of the Muslim risings). '
                       'His armies took Aksu, Ush and Bai in the west and, under his kinsman Ishaq (Isa) Khoja, Bugur, Korla, Karashahr and Turfan in the east, '
                       'attacking Hami without success; his kin governed the conquered towns, and for a time his rule was recognised "throughout the whole of '
                       'Kashgaria with the exception of the town of Khotan" (Kuropatkin pp. 157–158). His western army was beaten by Yakub Beg before Kashgar '
                       '(1865). Ends 1867: Yakub Beg marched on Kucha in the summer of 1867, lured Rashidin to his camp and had him killed (Kuropatkin p. 171; '
                       'zhwiki: condemned with three brothers on 17 June 1867); Kucha, Aksu and the eastern towns passed to Yettishar. Labelled "Kucha '
                       '(Rashidin Khoja)": no enwiki article; zhwiki "熱西丁和卓" (Kuropatkin\'s Koocha). ' + TIER_X,
            'note_zh': '1864年起：1864年6月3日夜库车回民起事，缠回（维吾尔）响应，杀库车办事大臣萨凌阿及阿奇木伯克；旧郡王爱玛特拒为首领被杀，众乃推其先祖额什丁麻札之守护人、'
                       '依禅热西丁（约1808—1867年）为“汗和卓”（英文维基“同治回乱”；中文维基）。库罗帕特金据喀什噶尔人所述，称其“被宣布为汗”，并将起事系于1862—1863年'
                       '（俄人对穆斯林起事之系年）。其军西取阿克苏、乌什、拜城，东由其族叔伊斯哈克（伊萨）和卓取布古尔、库尔勒、喀喇沙尔、吐鲁番，攻哈密不克；诸城由其族人分守，'
                       '一度“除和阗外，全喀什噶尔皆奉其统治”（库罗帕特金第157—158页）。其西征军于喀什噶尔城下为阿古柏所败（1865年）。1867年而止：1867年夏阿古柏进兵库车，'
                       '诱热西丁至营杀之（库罗帕特金第171页；中文维基：6月17日与三弟同被判死），库车、阿克苏及东部诸城并入哲德沙尔。标作“库车（热西丁和卓）”：无英文维基条目；'
                       '中文维基“熱西丁和卓”（库罗帕特金作Koocha）。' + TIER_XZ}],
    phases=[P(1864, 1867, 'Reign of Rashidin Khoja', '热西丁和卓时期',
              'The whole polity: from the rising at Kucha and Rashidin\'s elevation as Khan Khoja (1864) to his death at the hands of Yakub Beg (1867).',
              '即整个政权：自库车起事、热西丁被推为汗和卓（1864年）至为阿古柏所杀（1867年）。')],
    src=SRC_X, reason='Kucha (Rashidin Khoja) 1864–1867, a regime of the Xinjiang rising of 1864 (G5c)')
add(KUC, 'Rashidin Khoja', '热西丁和卓', 1864, 1867, title='title.khan', src=SRC_X, alt_en='Khan Khoja; Rashid al-Din Khwaja', alt_zh='汗和卓；黄和卓',
    nen='A dervish of the Arshad al-Din line (c. 1808–1867), raised as Khan Khoja after the rising of June 1864; killed by Yakub Beg in 1867',
    nzh='额什丁一系之依禅（约1808—1867年），1864年6月起事后被推为汗和卓；1867年为阿古柏所杀')
oasis_attrs(KUC, 1864, 1867, SRC_X)
attr(KUC, 'ethnic_group', 'eth.hui', 'minor', 1864, 1867, primary='false', src=W, nen='The Dungans who began the rising (zhwiki: Ma Long and others)',
     nzh='首倡起事之回民（中文维基：马漋等）')
attr(KUC, 'government_type', 'gov.theocracy', '', 1864, 1867, cert='probable', src=SRC_X,
     nen='A khoja of a saintly line ruling as khan, his kin as governors of the towns and as qadis', nzh='圣裔和卓称汗，族人分守诸城并任喀孜')
attr(KUC, 'capital', 'place.kuqa', 'seat', 1864, 1867, src=SRC_X, nen='Kucha', nzh='库车')
d.add_relation(KUC, QING, 'split_from', start=1864, certainty='certain', source=SRC_X, note_en='The Kucha rising of June 1864', note_zh='1864年6月库车起事')
d.add_relation(KUC, YET, 'merged_into', start=1867, certainty='certain', source=SRC_X, note_en='Conquered by Yakub Beg (summer 1867)',
               note_zh='为阿古柏所并（1867年夏）')
EK = ev('Yakub Beg\'s conquest of Kucha', '阿古柏取库车', 'evt.invasion', 1867, 1867, [(KUC, 'party', 'end'), (YET, 'party')],
        'Yakub Beg marched east from Kashgar, took Aksu and besieged Kucha, where his son fell in the assault; Rashidin Khoja was lured to his camp '
        'and killed, and the eastern towns as far as Korla passed to Yettishar.', '阿古柏自喀什噶尔东进，取阿克苏，围库车，其子战殁于城下；热西丁和卓被诱至营中杀之，'
        '东至库尔勒诸城归哲德沙尔。', src=SRC_X)
M(ids(KUC)[0], 300, 1865, W + ';' + KUROP, 0.4, 1865,
  'Estimate at 1865: the "four eastern cities" (Kucha, Aksu, Ush, Karashahr with Korla and Bugur) and Turfan: the modern Aksu prefecture with the '
  'northern counties of Bayingolin and the Turpan basin (about 300 thousand km²). Population: estimate for these oases.' + NO_CLIO,
  '1865年之估计：“东四城”（库车、阿克苏、乌什、喀喇沙尔，并库尔勒、布古尔）及吐鲁番，即今阿克苏地区、巴音郭楞北部诸县与吐鲁番盆地（约30万平方公里）。人口：诸绿洲之估计。' + NO_CLIOZ)
rate(KUC, [dict(
    econ=C_('Oasis farming and caravan trade, disrupted by the war.', '绿洲农业与驼队贸易，为战事所扰。'),
    mil=C_('Took the eastern Tarim and Turfan; its western army lost to Yakub Beg.', '取塔里木东部及吐鲁番；西征军败于阿古柏。'),
    cult=C_('A khoja shrine centre; no lasting works.', '和卓麻札之中心；无传世之作。'),
    tech=TECH_OASIS,
    gov=C_('A khoja khan whose kinsmen held the towns and courts.', '和卓称汗，族人分掌诸城与法庭。'),
    soc=D_('Massacres of Han, Mongols and "apostates" in Kucha, Aksu and Karashahr.', '库车、阿克苏、喀喇沙尔屠杀汉人、蒙古人及“叛教者”。'))])
d.add_name(KUC, 'alternative', 'Kucha Khanate', '库车汗国', start='1864', end='1867', source=W, note_en='Descriptive name in some modern accounts',
           note_zh='部分今人著述之描述性名称')

# ================================================================== 2. Khotan (Habibullah), 1864–1867
KHO = newp('khotan', fields={'name_en': 'Khotan', 'name_zh': '和阗', 'qualifier_en': 'Habibullah', 'qualifier_zh': '哈比布拉',
                             'founder_en': 'Habibullah', 'founder_zh': '哈比布拉', 'enwiki': ''},
    spans=[{'start': 1864, 'end': 1867, 'certainty': 'probable', 'source': SRC_X,
            'note_en': 'From 1864: after the Kucha rising the people of Khotan "slew the Chinese and chose as their ruler Habi-Boolla, who was also a moollah, '
                       'and who had lately returned from Mecca"; he "assumed the title of padshah (king) and began to coin money in his own name" '
                       '(Kuropatkin p. 158). Habibullah, a mufti, was raised as padishah with the son of the Khotan hakim beg, fought Rashidin\'s army and '
                       'sought help from Kokand and from British India (zhwiki); in 1865 he invited the surveyor W. H. Johnson to Khotan (enwiki '
                       '"Shahidulla"). Khotan alone did not acknowledge Rashidin of Kucha (Kuropatkin). Ends 1867: Yakub Beg came to Khotan as if on '
                       'pilgrimage, seized Habibullah and had him killed (zhwiki: the twelfth month of Tongzhi 5, January 1867; Boulger: "early in the year '
                       '1867"; Kuropatkin: in 1866–67 Yakub united Kashgar, Yengisar, Yarkand and Khotan). Labelled "Khotan (Habibullah)": no enwiki '
                       'article; zhwiki "哈比布拉". ' + TIER_X,
            'note_zh': '1864年起：库车起事后和阗人“杀汉人，推新自麦加归来之毛拉哈比布拉为首领”，其“自称帕迪沙（王），以己名铸钱”（库罗帕特金第158页）。哈比布拉为穆夫提，'
                       '与和阗阿奇木伯克之子共举事被推为帕夏，与热西丁之军相战，并遣使求援于浩罕及英属印度（中文维基）；1865年邀测绘员约翰逊至和阗（英文维基“赛图拉”）。'
                       '唯和阗不奉库车热西丁（库罗帕特金）。1867年而止：阿古柏假称朝圣至和阗，擒哈比布拉杀之（中文维基：同治五年十二月，即1867年1月；鲍尔杰：“1867年初”；'
                       '库罗帕特金：阿古柏于1866—1867年并喀什噶尔、英吉沙尔、叶尔羌、和阗）。标作“和阗（哈比布拉）”：无英文维基条目；中文维基“哈比布拉”。' + TIER_XZ}],
    phases=[P(1864, 1867, 'Reign of Habibullah', '哈比布拉时期',
              'The whole polity: from the rising at Khotan and Habibullah\'s elevation as padishah (1864) to Yakub Beg\'s seizure of Khotan (1867).',
              '即整个政权：自和阗起事、哈比布拉被推为帕迪沙（1864年）至阿古柏取和阗（1867年）。')],
    src=SRC_X, reason='Khotan (Habibullah) 1864–1867, a regime of the Xinjiang rising of 1864 (G5c)')
add(KHO, 'Habibullah', '哈比布拉', 1864, 1867, title='title.padishah', src=SRC_X, alt_en='Haji Habibullah Mufti', alt_zh='哈吉哈比布拉穆夫提',
    nen='A mufti who had made the pilgrimage (returned 1857); raised as padishah in 1864, coined money in his own name; killed by Yakub Beg (1867)',
    nzh='曾朝觐之穆夫提（1857年归）；1864年被推为帕迪沙，以己名铸钱；为阿古柏所杀（1867年）')
oasis_attrs(KHO, 1864, 1867, SRC_X)
attr(KHO, 'government_type', 'gov.mon.absolute', '', 1864, 1867, src=SRC_X, nen='A mufti ruling as padishah with the local begs', nzh='穆夫提称帕迪沙，与当地伯克共治')
attr(KHO, 'capital', 'place.ilchi', 'seat', 1864, 1867, src=SRC_X, nen='Ilchi, the city of Khotan', nzh='额里齐，即和阗城')
d.add_relation(KHO, QING, 'split_from', start=1864, certainty='certain', source=SRC_X, note_en='The Khotan rising of 1864', note_zh='1864年和阗起事')
d.add_relation(KHO, YET, 'merged_into', start=1867, certainty='certain', source=SRC_X, note_en='Seized by Yakub Beg (January 1867)',
               note_zh='为阿古柏所取（1867年1月）')
ev('Yakub Beg\'s seizure of Khotan', '阿古柏取和阗', 'evt.invasion', 1867, 1867, [(KHO, 'party', 'end'), (YET, 'party')],
   'Yakub Beg entered Khotan as if on pilgrimage to its shrines, seized Habibullah and had him and the unarmed leaders of the city killed.',
   '阿古柏假称朝拜圣墓入和阗，擒哈比布拉，并杀城中手无寸铁之首领。', src=SRC_X)
M(ids(KHO)[0], 248, 1865, W + ';' + KUROP, 0.2, 1865,
  'Estimate at 1865: the Khotan oases with the desert and the Kunlun slopes to the south (the modern Hotan prefecture, about 248 thousand km²). '
  'Population: estimate for the Khotan oases.' + NO_CLIO,
  '1865年之估计：和阗诸绿洲及南至昆仑山之沙漠山地（今和田地区，约24.8万平方公里）。人口：和阗诸绿洲之估计。' + NO_CLIOZ)
rate(KHO, [dict(
    econ=C_('Oasis farming, silk and jade; coins struck in the padishah\'s name.', '绿洲农业、丝绸与玉石；以帕迪沙之名铸钱。'),
    mil=C_('Held Khotan against Kucha; taken by Yakub Beg through a ruse.', '据和阗以拒库车；为阿古柏以诈取之。'),
    cult=C_('A mufti\'s court; no lasting works.', '穆夫提之廷；无传世之作。'),
    tech=TECH_OASIS,
    gov=C_('A padishah with coinage and envoys to Kokand and British India.', '帕迪沙铸钱，遣使浩罕及英属印度。'),
    soc=C_('Oasis society under its begs and mullahs.', '伯克与毛拉治下之绿洲社会。'))])

# ================================================================== 3. Ili Sultanate, 1864–1871
SRC_I = W + ';' + SCHUYLER
ILI = newp('ili', fields={'name_en': 'Ili Sultanate', 'name_zh': '伊犁苏丹国', 'founder_en': 'Muzzamzat', 'founder_zh': '迈孜木杂特',
                          'enwiki': '', 'wikidata': 'Q4199254'},
    spans=[{'start': 1864, 'end': 1871, 'certainty': 'certain', 'source': SRC_I,
            'note_en': 'From 1864: on 10 November 1864 the Dungans rose at Ningyuan (the Taranchi Kuldja) and Huiyuan (the Manchu Kuldja), and the Taranchis '
                       'of the Ili valley joined them (enwiki "Dungan Revolt"); the Taranchi leader Abdurasul (Schuyler\'s "Abdrasul Amir") was soon '
                       'displaced by the dismissed hakim beg Muzzamzat (Mazam Khan), who made himself sultan (zhwiki, November 1864). The insurgents took '
                       'Huining (April 1865) and the Ili fortress of Huiyuan (January–March 1866), where the general Mingsioi blew himself up. The sultans '
                       'followed fast: Mazam Khan was killed by Patcha (Mahmud) Khoja, an Andijani, who was himself disposed of, and the akhund Shawkat '
                       '(Schuyler: Maltchet Akhun) was drowned by Abil Oghlan (Ala Khan), who "took the title of Sultan" (Schuyler p. 183; zhwiki: March 1866). '
                       'The Dungans, with their own sultan, were defeated by the Taranchis near Old Kuldja and at Bayandai (April–May 1867), "from that time '
                       'on the Tarantchis ruled the country" (Schuyler p. 183). The Sultan sent envoys to Vierny (March 1868) and treated with Kaulbars '
                       '(1870). Ends 1871: General Kolpakovsky crossed the frontier on 24 June 1871; the Sultan surrendered near Bayandai on 3 July and the '
                       'Russians entered Kuldja on 4 July (Schuyler pp. 186–187); Russia held the Ili valley until the Treaty of Saint Petersburg (1881) '
                       'returned most of it to the Qing. Labelled "Ili Sultanate" (zhwiki "伊犁苏丹国", also the Taranchi Sultanate; no enwiki article). '
                       'Evidence tier A (I4 v1.24): first contemporary record 1865 (Colonel Reinthal\'s reports from Kuldja, July and September 1865, used '
                       'by Schuyler).',
            'note_zh': '1864年起：1864年11月10日宁远（塔兰奇固勒扎）、惠远（满洲固勒扎）回民起事，伊犁河谷塔兰奇（维吾尔屯民）响应（英文维基“同治回乱”）；塔兰奇首领阿布都鲁素'
                       '（斯凯勒作Abdrasul Amir）旋为已革阿奇木伯克迈孜木杂特（Mazam Khan）所代，自立为苏丹（中文维基，1864年11月）。起事者取惠宁（1865年4月）及伊犁将军驻地'
                       '惠远（1866年1—3月），明绪自焚。苏丹更迭甚速：迈孜木杂特为安集延人帕夏（马合木提）和卓所杀，帕夏旋亦被除，阿訇肖开特（斯凯勒作Maltchet Akhun）为'
                       '艾拉汗（阿比勒·奥古拉）沉于河，艾拉汗“自称苏丹”（斯凯勒第183页；中文维基：1866年3月）。另有苏丹之回民于固勒扎旧城及巴彦岱为塔兰奇所败（1867年4—5月），'
                       '“自此塔兰奇统治其地”（斯凯勒第183页）。苏丹遣使维尔内（1868年3月），并与考尔巴斯交涉（1870年）。1871年而止：科尔帕科夫斯基1871年6月24日越界，苏丹7月3日'
                       '于巴彦岱附近投降，俄军7月4日入固勒扎（斯凯勒第186—187页）；俄占伊犁至《圣彼得堡条约》（1881年）归还其大部于清。标作“伊犁苏丹国”（中文维基，又称塔兰奇苏丹国；'
                       '无英文维基条目）。证据等级A（I4 v1.24）：最早同时代记载为1865年（赖因塔尔上校1865年7月、9月自固勒扎所发报告，斯凯勒所用）。'}],
    phases=[P(1864, 1866, 'Dungan and Taranchi rising', '回民与塔兰奇起事时期',
              'Short phase: from the rising at Kuldja (1864), with sultans following one another, until the fall of Huiyuan and Ala Khan\'s accession '
              '(1866).', '短阶段：自固勒扎起事（1864年），苏丹相继更迭，至惠远陷落、艾拉汗立（1866年）。'),
            P(1866, 1871, 'Reign of Ala Khan', '艾拉汗时期',
              'Short phase: from Ala Khan\'s accession as sultan (1866), a change of ruler after the fall of Huiyuan: the Taranchi victory over the '
              'Dungans (1867) and envoys to Russia, until the Russian occupation (1871).',
              '短阶段：自惠远陷落后艾拉汗立为苏丹（1866年）起：塔兰奇胜回民（1867年），遣使于俄，至俄军占领（1871年）。')],
    src=SRC_I, reason='Ili Sultanate 1864–1871, a regime of the Xinjiang rising of 1864 (G5c)')
add(ILI, 'Abdurasul', '阿布都鲁素', 1864, 1864, title='title.amir', cert='probable', src=SRC_I, alt_en='Abdrasul Amir', alt_zh='阿布都鲁疏勒',
    nen='Hakim beg of Ningyuan who led the Taranchi rising (October–November 1864); murdered by Mazam Khan (Schuyler p. 183)',
    nzh='宁远阿奇木伯克，率塔兰奇起事（1864年10—11月）；为迈孜木杂特所杀（斯凯勒第183页）')
add(ILI, 'Muzzamzat', '迈孜木杂特', 1864, 1865, title='title.sultan', src=SRC_I, alt_en='Mazam Khan', alt_zh='马赞汗',
    nen='A dismissed hakim beg released by the Qing to calm the rebels, who made himself sultan; killed at the capture of Bayandai (Huining, 1865)',
    nzh='已革阿奇木伯克，清官释之以抚乱众，反自立为苏丹；取巴彦岱（惠宁，1865年）时被杀')
add(ILI, 'Mahmud Khoja', '马合木提和卓', 1865, 1865, title='title.sultan', cert='probable', src=SRC_I, alt_en='Patcha Khoja', alt_zh='帕夏和卓',
    nen='An adventurer from Andijan (Schuyler: Patcha Hodja) who killed Mazam Khan and was soon disposed of; Schuyler names a further successor '
    'before the akhund', nzh='安集延来之冒险者（斯凯勒作Patcha Hodja），杀迈孜木杂特，旋被除；斯凯勒于其后、阿訇之前另记一继任者')
add(ILI, 'Shawkat Akhun', '肖开特阿訇', 1865, 1866, title='title.sultan', cert='disputed', src=SRC_I, alt_en='Maltchet Akhun', alt_zh='马尔切特阿訇',
    nen='The Taranchi akhund who led at the capture of Ili (1866) (Schuyler: Maltchet Akhun); drowned by Ala Khan',
    nzh='取伊犁（1866年）时之塔兰奇阿訇（斯凯勒作Maltchet Akhun）；为艾拉汗所沉杀')
add(ILI, 'Ala Khan', '艾拉汗', 1866, 1871, title='title.sultan', src=SRC_I, alt_en='Abil Oghlan; Abu\'l-Ala', alt_zh='阿比勒·奥古拉；婆鲁屋拉',
    nen='A leading man of Kuldja, sultan from 1866 (zhwiki: March); surrendered to Kolpakovsky on 3 July 1871 and lived at Vierny',
    nzh='固勒扎之头人，1866年（中文维基：3月）立为苏丹；1871年7月3日降于科尔帕科夫斯基，后居维尔内')
attr(ILI, 'ethnic_group', 'eth.uyghur', 'ruling', 1864, 1871, src=SRC_I, nen='The Taranchis, Turki farmers settled in the Ili valley (later called Uyghurs)',
     nzh='塔兰奇，伊犁河谷之突厥语农民（后称维吾尔）')
attr(ILI, 'ethnic_group', 'eth.hui', 'minor', 1864, 1867, primary='false', src=SRC_I, nen='The Dungans, partners in the rising with a sultan of their own '
     'until their defeat by the Taranchis (1867)', nzh='回民，与塔兰奇共起事，另有其苏丹，至1867年为塔兰奇所败')
attr(ILI, 'language', 'lang.chagatai_turkic', 'official', 1864, 1871, src=W, nen='Chagatai, the written language of the Taranchis', nzh='察合台文，塔兰奇之书面语')
attr(ILI, 'religion', 'rel.sunni_islam', 'official', 1864, 1871, src=SRC_I)
attr(ILI, 'government_type', 'gov.mon.absolute', '', 1864, 1871, src=SRC_I, nen='A sultan with begs and akhunds; four sultans in a year and a half',
     nzh='苏丹与伯克、阿訇共治；一年半中四易苏丹')
attr(ILI, 'capital', 'place.ghulja', 'seat', 1864, 1871, src=SRC_I, nen='Ningyuan, the Taranchi (Old) Kuldja', nzh='宁远，即塔兰奇（旧）固勒扎')
d.add_relation(ILI, QING, 'split_from', start=1864, certainty='certain', source=SRC_I, note_en='The Kuldja rising of November 1864', note_zh='1864年11月固勒扎起事')
d.add_relation(ILI, RUSSIA, 'merged_into', start=1871, certainty='certain', source=SRC_I,
               note_en='Occupied by Russia (July 1871); returned to the Qing by the Treaty of Saint Petersburg (1881)',
               note_zh='为俄所占（1871年7月）；《圣彼得堡条约》（1881年）归还清朝')
ev('Fall of Huiyuan', '惠远陷落', 'evt.siege', 1866, 1866, [(ILI, 'party', 'phase'), (QING, 'party')],
   'The insurgents broke into the Ili fortress of Huiyuan (January 1866) and the citadel (March), where the general Mingsioi blew up his mansion with '
   'his family and staff; Qing rule in the Ili valley ended.', '起事者攻入伊犁将军驻地惠远（1866年1月）及其内城（3月），明绪与眷属僚佐自焚于署中；清在伊犁河谷之统治告终。',
   src=SRC_I)
ev('Taranchi–Dungan war in Ili', '伊犁塔兰奇与回民之战', 'evt.war', 1867, 1867, [(ILI, 'party')],
   'The Taranchis beat the Dungans near Old Kuldja (April 1867), killing their leader, and routed a Dungan army reinforced from Urumqi at Bayandai; '
   'the survivors fled to Urumqi or Russia.', '塔兰奇于固勒扎旧城附近败回民（1867年4月），杀其首领，复于巴彦岱大败得乌鲁木齐援兵之回军；余众逃往乌鲁木齐或俄境。',
   src=SCHUYLER)
ev('Russian occupation of Ili', '俄占伊犁', 'evt.invasion', 1871, 1881, [(ILI, 'party', 'end'), (RUSSIA, 'party'), (QING, 'affected')],
   'Kolpakovsky\'s column defeated the Taranchis at Alimtu and Chinchahodzi (28–30 June 1871), took Suidun and received the Sultan\'s surrender; '
   'Russia held the valley "in trust" until the Treaty of Saint Petersburg (1881).', '科尔帕科夫斯基军于阿里木图、清水河子败塔兰奇（1871年6月28—30日），取绥定，受苏丹之降；'
   '俄以“代收”为名占伊犁河谷至《圣彼得堡条约》（1881年）。', src=SRC_I)
I1, I2 = ids(ILI)
M(I1, 56, 1865, W + ';' + SCHUYLER, 0.15, 1865,
  'Estimate at 1865: the Ili valley from the Khorgos to the Tekes (the directly administered part of the modern Ili prefecture, about 56 thousand '
  'km²). Population: estimate after the war losses (Schuyler counts about 60,000 Dungans in the province in 1862, and thousands fled to Russia).' + NO_CLIO,
  '1865年之估计：霍尔果斯河至特克斯之伊犁河谷（今伊犁州直辖部分，约5.6万平方公里）。人口：战损后之估计（斯凯勒记1862年全区回民约6万，数千人逃入俄境）。' + NO_CLIOZ, psrc=SCHUYLER)
M(I2, 56, 1868, W + ';' + SCHUYLER, 0.13, 1868,
  'Estimate at 1868: the same valley (about 56 thousand km²). Population: estimate after the Dungan war and the flight of the Solons, Sibos and '
  'Kalmyks.' + NO_CLIO, '1868年之估计：河谷同前（约5.6万平方公里）。人口：回民之战及索伦、锡伯、厄鲁特出逃后之估计。' + NO_CLIOZ, psrc=SCHUYLER)
rate(ILI, [dict(
    econ=D_('War, famine and plague in the valley; trade with Russia cut.', '河谷兵燹、饥荒与疫病；对俄贸易中断。'),
    mil=C_('Took the Qing forts of the valley after long sieges.', '久围后尽取河谷清军诸城。'),
    cult=C_('Taranchi mosques and schools; no lasting works.', '塔兰奇清真寺与经学；无传世之作。'),
    tech=TECH_OASIS,
    gov=D_('Four sultans in a year and a half, each killing his predecessor.', '一年半中四易苏丹，后者皆弑前者。'),
    soc=D_('Massacres of the Manchu, Solon and Han population.', '屠戮满洲、索伦及汉人。')),
  dict(
    econ=C_('Taranchi farming of the valley; quarrels with Russia over Kazakh raiders.', '塔兰奇耕作河谷；与俄因哈萨克劫掠而相争。'),
    mil=C_('Beat the Dungans (1867); broken by a Russian column in a week (1871).', '败回民（1867年）；俄军一周内破之（1871年）。'),
    cult=C_('Taranchi mosques and schools; no lasting works.', '塔兰奇清真寺与经学；无传世之作。'),
    tech=TECH_OASIS,
    gov=C_('A sultan with begs; envoys and letters to the Russian governor.', '苏丹与伯克共治；遣使致书俄国总督。'),
    soc=D_('The Sibos and remaining Manchus and Chinese persecuted and fleeced.', '锡伯及残存满汉之民受迫害勒索。'))])
d.add_name(ILI, 'alternative', 'Taranchi Sultanate', '塔兰奇苏丹国', start='1864', end='1871', source=W, note_en='zhwiki\'s other name', note_zh='中文维基别称')
d.add_name(ILI, 'alternative', 'Sultanate of Kuldja', '固勒扎苏丹国', start='1864', end='1871', source=SCHUYLER,
           note_en='Schuyler calls it "this little principality" of Kuldja', note_zh='斯凯勒称之为固勒扎“此小公国”')

# ================================================================== 4. Urumqi (Tuo Ming), 1864–1870/1872 (D1)
END_U = 1870 if SW['D1'] == 'a' else 1872
SRC_U = W + ';' + KUROP + ';' + SCHUYLER
END_U_EN = ('Ends 1870 (S120 D1 a): Yakub Beg, after taking Turfan, defeated Tuo Ming\'s Dungans and took Urumqi (Kuropatkin: in 1869–70; enwiki '
            '"Battle of Ürümqi (1870)"); Tuo Ming sued for peace in the autumn (zhwiki). Nominal end: 1872 (allied with the Han militia of Xu Xuegong '
            'he regained Urumqi for a time, but when Yakub Beg returned in 1872 he fell back on Manas and killed himself when it fell, zhwiki).') \
    if SW['D1'] == 'a' else (
           'Ends 1872 (S120 D1 b): after his defeat by Yakub Beg (1870) Tuo Ming, allied with the Han militia of Xu Xuegong, held on around Urumqi and '
           'Manas until Yakub Beg returned in 1872; he fell back on Manas and killed himself when it fell (zhwiki).')
END_U_ZH = ('1870年而止（S120 D1 a）：阿古柏取吐鲁番后败妥明之回军，取乌鲁木齐（库罗帕特金：1869—1870年；英文维基“乌鲁木齐之战（1870年）”）；妥明秋间求和（中文维基）。'
            '名义终止：1872年（与汉人团练徐学功联手一度复据乌鲁木齐，1872年阿古柏再至，退守玛纳斯，城破自尽，中文维基）。') if SW['D1'] == 'a' else (
            '1872年而止（S120 D1 b）：1870年为阿古柏所败后，妥明与汉人团练徐学功联手据乌鲁木齐、玛纳斯一带，至1872年阿古柏再至，退守玛纳斯，城破自尽（中文维基）。')
URU = newp('urumqi', fields={'name_en': 'Urumqi', 'name_zh': '乌鲁木齐', 'qualifier_en': 'Tuo Ming', 'qualifier_zh': '妥明',
                             'founder_en': 'Tuo Ming', 'founder_zh': '妥明', 'enwiki': ''},
    spans=[{'start': 1864, 'end': END_U, 'certainty': 'probable', 'source': SRC_U,
            'note_en': 'From 1864: three weeks after the Kucha rising the Dungan soldiers of the Urumqi garrison rose (26 June 1864) under Tuo Ming (Tuo '
                       'Delin, Daud), a New Teaching akhund from Gansu, and the officer Suo Huanzhang; the Manchu fortress fell on 3 October 1864 (enwiki '
                       '"Dungan Revolt"). Tuo Ming called himself Qingzhen Wang ("King of the Pure and True", i.e. caliph) with his own era, and held the '
                       'country from Kur Kara Usu (Wusu) to Jimsar with Manas and, for a time, Turfan (zhwiki); Dungans from Urumqi reinforced those of '
                       'Ili against the Taranchis (1867, Schuyler p. 182). ' + END_U_EN + ' Labelled "Urumqi (Tuo Ming)": no enwiki article for the regime; '
                       'zhwiki "妥得璘" (Kuropatkin\'s Ooroomtcha). ' + TIER_X,
            'note_zh': '1864年起：库车起事三周后乌鲁木齐绿营回兵起事（1864年6月26日），首领为甘肃新教阿訇妥明（妥得璘，经名达吾提）与参将索焕章；巩宁满城于1864年10月3日陷落'
                       '（英文维基“同治回乱”）。妥明自称“清真王”（哈里发），建元，据库尔喀喇乌苏（乌苏）以东至济木萨，兼玛纳斯，一度及吐鲁番（中文维基）；乌鲁木齐回兵曾援伊犁回民'
                       '以拒塔兰奇（1867年，斯凯勒第182页）。' + END_U_ZH + '标作“乌鲁木齐（妥明）”：其政权无英文维基条目；中文维基“妥得璘”（库罗帕特金作Ooroomtcha）。' + TIER_XZ}],
    phases=[P(1864, END_U, 'Reign of Tuo Ming', '妥明时期',
              f'The whole polity: from the Urumqi rising (1864) to ' + ('Yakub Beg\'s capture of Urumqi (1870).' if SW['D1'] == 'a' else 'the fall of Manas (1872).'),
              '即整个政权：自乌鲁木齐起事（1864年）至' + ('阿古柏取乌鲁木齐（1870年）。' if SW['D1'] == 'a' else '玛纳斯陷落（1872年）。'))],
    src=SRC_U, reason=f'Urumqi (Tuo Ming) 1864–{END_U}, a regime of the Xinjiang rising of 1864 (G5c; S120 D1 {SW["D1"]})')
add(URU, 'Tuo Ming', '妥明', 1864, END_U, src=SRC_U, alt_en='Daud Khalifa; Tuo Delin; Qingzhen Wang', alt_zh='妥得璘；达吾提；清真王',
    nen='A New Teaching akhund from Gansu (d. 1872); styled himself Qingzhen Wang (caliph) with his own era', nzh='甘肃新教阿訇（卒于1872年）；自称清真王（哈里发），建元')
attr(URU, 'ethnic_group', 'eth.hui', 'ruling', 1864, END_U, src=SRC_U, nen='The Dungans of the Urumqi garrison and its towns', nzh='乌鲁木齐绿营及诸城之回民')
attr(URU, 'language', 'lang.chinese', 'official', 1864, END_U, src=W, nen='The spoken language of the Dungans and of the administration', nzh='回民及官府之口语')
attr(URU, 'religion', 'rel.sunni_islam', 'official', 1864, END_U, src=W, nen='The New Teaching (Jahriyya) of its akhund ruler', nzh='其阿訇统治者奉新教（哲赫忍耶）')
attr(URU, 'government_type', 'gov.theocracy', '', 1864, END_U, cert='probable', src=W, nen='An akhund ruling as caliph and king, with Suo Huanzhang as commander',
     nzh='阿訇以哈里发兼王号统治，索焕章统兵')
attr(URU, 'capital', 'place.urumqi', 'seat', 1864, END_U, src=SRC_U, nen='Urumqi (Dihua)', nzh='乌鲁木齐（迪化）')
d.add_relation(URU, QING, 'split_from', start=1864, certainty='certain', source=SRC_U, note_en='The Urumqi rising of June 1864', note_zh='1864年6月乌鲁木齐起事')
d.add_relation(URU, YET, 'merged_into', start=END_U, certainty='certain', source=SRC_U,
               note_en='Urumqi taken by Yakub Beg (1870); Manas fell in 1872', note_zh='阿古柏取乌鲁木齐（1870年）；玛纳斯陷于1872年')
ev('Battle of Ürümqi (1870)', '乌鲁木齐之战（1870年）', 'evt.battle', 1870, 1870, [(URU, 'party', 'end' if SW['D1'] == 'a' else ''), (YET, 'party')],
   'Yakub Beg\'s army, with Han militia under Xu Xuegong, defeated Tuo Ming\'s Dungans and took Urumqi in a bid to conquer Dzungaria.',
   '阿古柏之军联合徐学功之汉人团练，败妥明回军，取乌鲁木齐，图并准噶尔之地。', src=W + ';' + KUROP)
if SW['D1'] == 'b':
    ev('Fall of Manas (1872)', '玛纳斯陷落（1872年）', 'evt.siege', 1872, 1872, [(URU, 'party', 'end'), (YET, 'party')],
       'Yakub Beg returned against Urumqi; Tuo Ming fell back on Manas and killed himself when the town fell.', '阿古柏再攻乌鲁木齐；妥明退守玛纳斯，城破自尽。', src=W)
M(ids(URU)[0], 120, 1866, W, 0.2, 1866,
  'Estimate at 1866: Urumqi and the towns of the northern foothills from Wusu to Jimsar (the modern Ürümqi and Changji with Shihezi and Wusu, about '
  '120 thousand km²); Turfan, contested with Kucha, not counted. Population: estimate after the massacres of 1864. No independent source giving its extent could be read (§10 S4).' + NO_CLIO,
  '1866年之估计：乌鲁木齐及天山北麓乌苏至济木萨诸城（今乌鲁木齐、昌吉并石河子、乌苏，约12万平方公里）；与库车相争之吐鲁番不计。人口：1864年屠戮后之估计。未读到记其疆域之独立来源（§10 S4）。' + NO_CLIOZ)
rate(URU, [dict(
    econ=D_('Tea stores burnt and towns sacked; trade on the northern road cut.', '茶库被焚，诸城残破；北路商贸断绝。'),
    mil=C_('Took the forts of the northern road; beaten by Yakub Beg (1870).', '尽取北路诸城；为阿古柏所败（1870年）。'),
    cult=C_('An akhund\'s court; no lasting works.', '阿訇之廷；无传世之作。'),
    tech=TECH_OASIS,
    gov=C_('An akhund king with his own era and commanders.', '阿訇称王，建元，置帅。'),
    soc=D_('Over twenty thousand officials and civilians killed (zhwiki).', '屠杀官民二万余人（中文维基）。'))])
d.add_name(URU, 'alternative', 'Qingzhen Kingdom', '清真国', start='1864', end=str(END_U), source=W,
           note_en='After Tuo Ming\'s title Qingzhen Wang', note_zh='因妥明“清真王”之号')
for pid in (KUC, KHO, ILI, URU):
    d.link_event(E_DUNGAN, pid, role='party', marks='start', note_en='Its rising of 1864', note_zh='1864年之起事', source=W)

# ================================================================== 5. Great Liang (She Chongming), 1621–1623/1629 (D2)
END_L = 1623 if SW['D2'] == 'a' else 1629
SRC_L = W + ';' + MS[312] + ';' + MS[316]
END_L_EN = ('Ends 1623 (S120 D2 a): the Sichuan army retook Zunyi, beat She Yin at Tudikan and took Yongning, burnt the Jiufeng tower at Lanzhou, and '
            'She Chongming "fled stumbling to Shuixi"; the Ming abolished the Yongning commission and set a circuit and prefecture there (Ming shi ch. 312). '
            'Nominal end: 1629 (in Shuixi he called himself King of Great Liang again, 1628, and was killed with An Bangyan at Wufeng Mountain and '
            'Hongtuchuan, eighth month of 1629).') if SW['D2'] == 'a' else (
           'Ends 1629 (S120 D2 b): driven from Yongning (1623) he lived in Shuixi under An Bangyan\'s protection, called himself King of Great Liang '
           'again (1628) with "countless" commanders, and was killed with An Bangyan at Wufeng Mountain and Hongtuchuan (eighth month of 1629; Ming shi ch. 312).')
END_L_ZH = ('1623年而止（S120 D2 a）：川军复遵义，败奢寅于土地坎，克永宁，焚蔺州九凤楼，奢崇明“踉跄走，投水西”；明废永宁宣抚司，设道府（《明史》卷三百十二）。'
            '名义终止：1629年（在水西复称大梁王，1628年，与安邦彦同败死于五峰山、红土川，1629年八月）。') if SW['D2'] == 'a' else (
            '1629年而止（S120 D2 b）：1623年失永宁后依安邦彦居水西，1628年复称大梁王，“诸称元帅者不可胜计”，与安邦彦同败死于五峰山、红土川（1629年八月；《明史》卷三百十二）。')
LIA = newp('liang', fields={'name_en': 'Great Liang', 'name_zh': '大梁', 'qualifier_en': 'She Chongming', 'qualifier_zh': '奢崇明',
                            'founder_en': 'She Chongming', 'founder_zh': '奢崇明', 'enwiki': ''},
    spans=[{'start': 1621, 'end': END_L, 'certainty': 'certain', 'source': SRC_L,
            'note_en': 'From 1621: She Chongming, the Yi Pacification Commissioner of Yongning, sent 20,000 men under his son-in-law Fan Long for the '
                       'Liaodong war; at Chongqing they rose (ninth month of Tianqi 1, 1621), killed the governor Xu Kequ and twenty-odd officials, took '
                       'Hejiang, Naxi, Luzhou and Zunyi and besieged Chengdu for a hundred days, and She "falsely styled [his state] Great Liang" (Ming shi '
                       'ch. 312) with the era Ruiying and a chancellor and five commands (zhwiki). The siege of Chengdu broke (1622) and the Ming retook '
                       'Chongqing (fifth month of 1622; Ming shi ch. 22). ' + END_L_EN + ' Labelled "Great Liang (She Chongming)": no enwiki article; enwiki '
                       '"She–An Rebellion", zhwiki "奢崇明", "奢安之亂". Evidence tier A (I4 v1.24): first contemporary record 1621 (the memorials in the Ming '
                       'veritable records; Zhu Xieyuan\'s reports).',
            'note_zh': '1621年起：永宁宣抚使彝人奢崇明请调兵二万援辽，遣其婿樊龙等至重庆，久驻不发，天启元年（1621年）九月起事，杀巡抚徐可求等二十余员，据重庆，陷合江、纳溪、'
                       '泸州、遵义，围成都百日，“伪号大梁”（《明史》卷三百十二），建元瑞应，设丞相、五府等官（中文维基）。成都围解（1622年），明军复重庆（1622年五月，《明史》卷二十二）。'
                       + END_L_ZH + '标作“大梁（奢崇明）”：无英文维基条目；英文维基“She–An Rebellion”，中文维基“奢崇明”“奢安之亂”。证据等级A（I4 v1.24）：最早同时代记载为1621年'
                       '（明实录所载奏报；朱燮元疏稿）。'}],
    phases=[P(1621, END_L, 'Reign of She Chongming', '奢崇明时期',
              'The whole polity: from the rising at Chongqing and the state name Great Liang (1621) to ' +
              ('the fall of Yongning (1623).' if SW['D2'] == 'a' else 'She Chongming\'s death (1629).'),
              '即整个政权：自重庆起事、号大梁（1621年）至' + ('永宁失陷（1623年）。' if SW['D2'] == 'a' else '奢崇明败死（1629年）。'))],
    src=SRC_L, reason=f'Great Liang (She Chongming) 1621–{END_L}, era-name regime of the She–An rebellion (G5c; S120 D2 {SW["D2"]})')
add(LIA, 'She Chongming', '奢崇明', 1621, END_L, src=SRC_L, alt_en='King of Great Liang', alt_zh='大梁王',
    nen='Pacification Commissioner of Yongning from 1608 (acting); proclaimed the state Great Liang with the era Ruiying (1621); King of Great Liang '
    '(1628); killed 1629', nzh='1608年起暂管永宁宣抚司事；1621年号大梁，建元瑞应；1628年称大梁王；1629年败死')
attr(LIA, 'ethnic_group', 'eth.yi', 'ruling', 1621, END_L, src=SRC_L, nen='The Yi (Luo) of the Yongning commission', nzh='永宁宣抚司之彝（罗罗）')
attr(LIA, 'language', 'lang.nuosu', 'official', 1621, END_L, primary='false', cert='probable', src=W, nen='The Yi language of the She family\'s people',
     nzh='奢氏属民之彝语')
attr(LIA, 'language', 'lang.literary_chinese', 'official', 1621, END_L, src=SRC_L, nen='State name, era and offices in Literary Chinese',
     nzh='国号、年号与官制用文言文')
attr(LIA, 'religion', 'rel.bimoism', 'official', 1621, END_L, cert='probable', src=W, nen='The Yi tradition of the bimo priests', nzh='彝族毕摩之传统')
attr(LIA, 'government_type', 'gov.mon.absolute', '', 1621, END_L, src=SRC_L, nen='A tusi house proclaiming a state with chancellor and five commands',
     nzh='土司之家建国号，设丞相、五府')
attr(LIA, 'capital', 'place.yongning_ming', 'seat', 1621, min(END_L, 1623), src=SRC_L, nen='Yongning, the She family\'s seat', nzh='永宁，奢氏世居')
d.add_relation(LIA, MING, 'split_from', start=1621, certainty='certain', source=SRC_L, note_en='The Chongqing rising (1621)', note_zh='重庆起事（1621年）')
d.add_relation(LIA, MING, 'merged_into', start=END_L, certainty='certain', source=SRC_L,
               note_en='Yongning taken and its commission abolished (1623); She Chongming killed (1629)', note_zh='永宁被克，废宣抚司（1623年）；奢崇明败死（1629年）')
ESA = ev('She–An Rebellion', '奢安之乱', 'evt.revolt', 1621, 1630, [(LIA, 'party', 'start'), (MING, 'party')],
         'The Yi chieftains She Chongming of Yongning and An Bangyan of Shuixi rose against the Ming; the war spread over Sichuan and Guizhou until Zhu '
         'Xieyuan destroyed them (1629) and An Wei surrendered (1630).', '永宁彝族土司奢崇明、水西安邦彦起兵反明，战火遍及川黔，至朱燮元平之（1629年），安位降（1630年）。',
         src=SRC_L)
ev('Siege of Chengdu (1621–1622)', '成都之围（1621—1622年）', 'evt.siege', 1621, 1622, [(LIA, 'party'), (MING, 'party')],
   'She Chongming\'s army besieged Chengdu for about a hundred days with siege towers and land boats; Zhu Xieyuan held it, and Luo Qianxiang\'s defection '
   'broke the siege.', '奢崇明之军以云梯、旱船围成都百余日；朱燮元固守，罗乾象内应，围解。', src=SRC_L)
ev('Fall of Yongning (1623)', '永宁之役（1623年）', 'evt.siege', 1623, 1623, [(LIA, 'party', 'end' if SW['D2'] == 'a' else ''), (MING, 'party')],
   'The Sichuan army beat She Yin at Tudikan, took Yongning and Lanzhou with twenty thousand surrenders, and She Chongming fled to Shuixi.',
   '川军败奢寅于土地坎，克永宁、蔺州，降者二万，奢崇明投水西。', src=MS[312])
EWF = ev('Battle of Wufeng Mountain', '五峰山之战', 'evt.battle', 1629, 1629, [(LIA if SW['D2'] == 'b' else '', 'party', 'end'), (MING, 'party')],
         'Zhu Xieyuan drew the joint army of She Chongming and An Bangyan towards Yongning and destroyed it at Wufeng Mountain, Taohongba and '
         'Hongtuchuan; both leaders were killed.', '朱燮元诱奢崇明、安邦彦联军深入永宁，大破之于五峰山桃红坝及红土川，二人皆授首。', src=SRC_L)
M(ids(LIA)[0], 15, 1622, W + ';' + MS[312], 0.3, 1622,
  'Estimate at 1622: the Yongning commission (the modern Xuyong and Gulin counties) with the towns held in 1621–1622 between the Chishui and the Yangtze '
  '(about 15 thousand km²; Chongqing and Zunyi lost in 1622). Population: estimate. No count survives and Cliopatria has no shape for it (D11).',
  '1622年之估计：永宁宣抚司（今叙永、古蔺二县）及1621—1622年所据赤水至长江间诸城（约1.5万平方公里；重庆、遵义于1622年失）。人口：估计。无户口可考，Cliopatria无其图形（D11）。')
rate(LIA, [dict(
    econ=C_('A Yi chieftaincy\'s farming and the loot of Sichuan towns.', '彝族土司之农耕与川中诸城之掳掠。'),
    mil=C_('Took Chongqing and besieged Chengdu; lost both within a year.', '取重庆，围成都；一年内尽失之。'),
    cult=C_('No lasting works.', '无传世之作。'),
    tech=TECH_MING,
    gov=C_('A chieftaincy turned kingdom with chancellor, five commands and its own era.', '土司改称国，设丞相、五府，建元。'),
    soc=C_('Yi lords and their subjects; Han towns plundered.', '彝族头目与其属民；汉地诸城被掠。'))])

# ================================================================== 6. Shuixi (An Bangyan), 1622–1630 (D5)
SRC_S = W + ';' + MS[316]
if SW['D5'] == 'a':
    SHU = newp('shuixi', fields={'name_en': 'Shuixi', 'name_zh': '水西', 'qualifier_en': 'An Bangyan', 'qualifier_zh': '安邦彦',
                                 'founder_en': 'An Bangyan', 'founder_zh': '安邦彦', 'enwiki': ''},
        spans=[{'start': 1622, 'end': 1630, 'certainty': 'probable', 'source': SRC_S,
                'note_en': 'From 1622 (S120 D5 a, under the I1 control rule of S114 D4 a): when She Chongming rose and called on Shuixi, An Bangyan, uncle '
                           'of the child Pacification Commissioner An Wei, "took An Wei with him into revolt" (the boy "could not restrain him"), took Bijie, '
                           'Anshun, Pingba and Zhanyi and, with Song Wanhua of Shuidong, laid siege to Guiyang for over ten months (second month of Tianqi 2, '
                           '1622; of 400,000 inside only 200 survived) (Ming shi ch. 316). Driven back across the Luguang river (1622–1623), he killed the '
                           'governor Wang Sanshan and the commander Lu Qin (1624), received She Chongming as a refugee (1623), and in 1628 took the title '
                           '"Grand Elder of the Four Borders" with "all his followers styled marshals". For eight years Shuixi kept its own army, territory '
                           'and stronghold at Dafang beyond the court\'s reach, though no state name was proclaimed. Ends 1630: An Bangyan was killed at '
                           'Wufeng Mountain and Hongtuchuan (1629); blockaded and starved, An Wei "led his forty-eight chiefs out to surrender" (1630), and '
                           'Shuixi was again a Ming native commission until his death (1637) (Ming shi ch. 316). Labelled "Shuixi (An Bangyan)": no enwiki '
                           'article; zhwiki "安邦彦", "奢安之亂". Evidence tier A (I4 v1.24): first contemporary record 1622 (the Guizhou memorials of Li Yun '
                           'and Wang Sanshan).',
                'note_zh': '1622年起（S120 D5 a，依S114 D4 a之I1控制规则）：奢崇明起事，调兵水西，幼宣慰使安位之叔安邦彦“遂挟位叛以应之，位幼弱不能制”，陷毕节，分兵破安顺、平坝、'
                           '沾益，与水东宋万化围贵阳十余月（天启二年二月，1622年；城中四十万仅存二百人）（《明史》卷三百十六）。退屯陆广河外（1622—1623年）后，袭杀巡抚王三善与总理鲁钦'
                           '（1624年），收纳奔投之奢崇明（1623年），1628年自号“四裔大长老”，“其部众悉号元帅”。八年间水西自有军队、土地与大方之巢，朝廷不能制，唯未建国号。1630年而止：'
                           '安邦彦败死于五峰山、红土川（1629年）；安位被围困乏粮，“率四十八目出降”（1630年），水西复为明之土司至其卒（1637年）（《明史》卷三百十六）。标作“水西（安邦彦）”：'
                           '无英文维基条目；中文维基“安邦彦”“奢安之亂”。证据等级A（I4 v1.24）：最早同时代记载为1622年（贵州巡抚李枟、王三善之奏报）。'}],
        phases=[P(1622, 1630, 'An Bangyan\'s revolt', '安邦彦叛明时期',
                  'The whole polity: from An Bangyan\'s revolt and the siege of Guiyang (1622) to An Wei\'s surrender (1630).',
                  '即整个政权：自安邦彦叛、围贵阳（1622年）至安位出降（1630年）。')],
        src=SRC_S, reason='Shuixi (An Bangyan) 1622–1630, a native commission in revolt under the I1 control rule (G5c; S120 D5 a)')
    add(SHU, 'An Wei', '安位', 1622, 1630, title='title.xuanweishi', src=SRC_S, nen='Child Pacification Commissioner of Shuixi from 1613 under his mother '
        'She Shehui (She Chongming\'s sister); carried into the revolt by An Bangyan; surrendered 1630, died 1637',
        nzh='1613年嗣水西宣慰使，母奢社辉（奢崇明之妹）摄事；为安邦彦挟以叛；1630年出降，1637年卒')
    add(SHU, 'An Bangyan', '安邦彦', 1622, 1629, role='effective_ruler', title='title.chieftain', src=SRC_S, alt_en='Grand Elder of the Four Borders',
        alt_zh='四裔大长老', nen='Uncle of An Wei and assistant commissioner (tu tongzhi); led the revolt; styled Grand Elder of the Four Borders (1628); '
        'killed 1629', nzh='安位之叔，宣慰司土同知；主叛；1628年自号四裔大长老；1629年败死')
    attr(SHU, 'ethnic_group', 'eth.yi', 'ruling', 1622, 1630, src=SRC_S, nen='The Yi (Luo) of Shuixi under the An family and their forty-eight chiefs',
         nzh='安氏及四十八目统辖之水西彝（罗罗）')
    attr(SHU, 'language', 'lang.nuosu', 'official', 1622, 1630, cert='probable', src=W, nen='The Yi language and script of the Shuixi court', nzh='水西之彝语彝文')
    attr(SHU, 'religion', 'rel.bimoism', 'official', 1622, 1630, cert='probable', src=W, nen='The Yi tradition of the bimo priests', nzh='彝族毕摩之传统')
    attr(SHU, 'government_type', 'gov.mon.dual', '', 1622, 1630, src=SRC_S, nen='A child commissioner as nominal head; his uncle ruled and led the army',
         nzh='幼宣慰使名为首领，其叔掌政统兵')
    attr(SHU, 'capital', 'place.dafang', 'seat', 1622, 1630, src=SRC_S, nen='Dafang, the An family\'s stronghold', nzh='大方，安氏之巢')
    d.add_relation(SHU, MING, 'split_from', start=1622, certainty='certain', source=SRC_S, note_en='An Bangyan\'s revolt (1622)', note_zh='安邦彦叛（1622年）')
    d.add_relation(SHU, MING, 'merged_into', start=1630, certainty='certain', source=SRC_S, note_en='An Wei surrendered (1630)', note_zh='安位出降（1630年）')
    d.link_event(ESA, SHU, role='party', marks='start', note_en='An Bangyan joined the rising (1622)', note_zh='安邦彦响应（1622年）', source=SRC_S)
    d.link_event(EWF, SHU, role='party', marks='', note_en='An Bangyan killed', note_zh='安邦彦败死', source=SRC_S)
    ev('Siege of Guiyang (1622)', '贵阳之围（1622年）', 'evt.siege', 1622, 1622, [(SHU, 'party'), (MING, 'party')],
       'An Bangyan and Song Wanhua besieged Guiyang for over ten months; of 400,000 people inside only a few hundred survived when Wang Sanshan relieved it.',
       '安邦彦与宋万化围贵阳十余月；王三善解围时城中四十万人仅存数百。', src=SRC_S)
    ev('Surrender of An Wei', '安位出降', 'evt.treaty', 1630, 1630, [(SHU, 'party', 'end'), (MING, 'party')],
       'Blockaded and starved by Zhu Xieyuan, the commissioner An Wei led his forty-eight chiefs out to surrender and was pardoned.',
       '为朱燮元所围困乏粮，宣慰使安位率四十八目出降，获赦。', src=MS[316])
    M(ids(SHU)[0], 30, 1625, W + ';' + MS[316], 0.4, 1625,
      'Estimate at 1625: the Shuixi commission west of the Yachi and Luguang rivers (the modern Dafang, Qianxi, Zhijin, Nayong, Bijie and Jinsha, about '
      '30 thousand km²). Population: estimate. No count survives and Cliopatria has no shape for it (D11).',
      '1625年之估计：鸭池、陆广河以西之水西宣慰司（今大方、黔西、织金、纳雍、毕节、金沙，约3万平方公里）。人口：估计。无户口可考，Cliopatria无其图形（D11）。')
    rate(SHU, [dict(
        econ=C_('Yi chieftaincy farming and herding; granaries burnt in the blockade.', '彝族土司之农牧；围困中仓廪被焚。'),
        mil=B_('Besieged Guiyang ten months and killed a governor and a commander (1624).', '围贵阳十月，杀巡抚、总兵（1624年）。'),
        cult=C_('Yi script and bimo tradition; no new works of note.', '彝文与毕摩传统；无新著。'),
        tech=TECH_MING,
        gov=C_('A child commissioner ruled by his uncle with the forty-eight chiefs.', '幼宣慰使由其叔与四十八目共掌。'),
        soc=C_('Yi lords and subject Miao and Han; Guiyang starved.', '彝族头目与所属苗、汉；贵阳饿殍。'))])
else:
    X(name_en='Shuixi under An Bangyan', name_zh='安邦彦据水西', start=1622, end=1630, outcome='i1', related_polity_id=MING, source=SRC_S,
      reason_en='S120 D5 b. An Bangyan carried the child Pacification Commissioner An Wei of Shuixi into revolt (1622), besieged Guiyang, killed the '
                'governor Wang Sanshan (1624) and styled himself Grand Elder of the Four Borders (1628) until killed (1629); An Wei surrendered (1630) '
                '(Ming shi ch. 316). Recorded as a Ming native commission in revolt: no state was proclaimed and An Wei remained its head.',
      reason_zh='S120 D5 b。安邦彦挟水西幼宣慰使安位叛（1622年），围贵阳，杀巡抚王三善（1624年），1628年自号四裔大长老，1629年败死；安位1630年出降（《明史》卷三百十六）。'
                '记为叛明之土司：未建国号，安位仍为其首。')

# ================================================================== 7. Fujian (Deng Maoqi), 1448–1449 (D3)
SRC_D = W + ';' + MS[165]
if SW['D3'] == 'a':
    DEN = newp('deng', fields={'name_en': 'Fujian', 'name_zh': '福建', 'qualifier_en': 'Deng Maoqi', 'qualifier_zh': '邓茂七',
                               'founder_en': 'Deng Maoqi', 'founder_zh': '邓茂七', 'enwiki': ''},
        spans=[{'start': 1448, 'end': 1449, 'certainty': 'probable', 'source': SRC_D,
                'note_en': 'From 1448 (S120 D3 a): Deng Maoqi, a tenant and village headman of Sha County, led the tenants in refusing the customary gifts '
                           'to landlords; when the county sent troops he killed them, the patrol officer and the magistrate (second month of 1448), "falsely '
                           'styled himself King Who Levels, set up officials, with followers in tens of thousands, and took twenty-odd counties" (Ming shi '
                           'ch. 165), holding the Chenshan stockade by Sha County and besieging Yanping (fourth month of 1448), in league with Ye Zongliu\'s '
                           'miners. Ends 1449: drawn to attack Yanping again, he was killed (second month of Zhengtong 14, February 1449); his nephew Deng '
                           'Bosun fought on until Chen Mao\'s army ended the rising later in 1449. About twelve months with a proclaimed royal title and '
                           'officials (I3; S107 rule). Labelled "Fujian (Deng Maoqi)"; zhwiki "鄧茂七". Evidence tier A (I4 v1.24): first contemporary record '
                           '1448 (the memorials in the Ming veritable records).',
                'note_zh': '1448年起（S120 D3 a）：沙县佃户、甲长邓茂七倡佃户不馈田主冬牲，县遣兵捕之，杀弓兵、巡检及知县（1448年二月），“伪称铲平王，设官属，党数万人，陷二十余县”'
                           '（《明史》卷一百六十五），据沙县陈山寨，围延平（1448年四月），与叶宗留矿徒相声援。1449年而止：被诱复攻延平，中箭死（正统十四年二月，1449年）；其侄邓伯孙'
                           '继战，至1449年稍后为陈懋所平。以王号置官属约十二个月（I3；S107规则）。标作“福建（邓茂七）”；中文维基“鄧茂七”。证据等级A（I4 v1.24）：最早同时代记载为'
                           '1448年（明实录所载奏报）。'}],
        phases=[P(1448, 1449, 'Rising of Deng Maoqi', '邓茂七起事时期',
                  'Short phase: the whole polity, from the rising at Sha County (1448) to Deng Maoqi\'s death and his nephew\'s defeat (1449).',
                  '短阶段：即整个政权，自沙县起事（1448年）至邓茂七死、其侄败（1449年）。')],
        src=SRC_D, reason='Fujian (Deng Maoqi) 1448–1449, era-name sweep 1368–1644 (G5c; S120 D3 a)')
    add(DEN, 'Deng Maoqi', '邓茂七', 1448, 1449, src=SRC_D, alt_en='King Who Levels; Chanping Wang; Deng Yun', alt_zh='铲平王；邓云',
        nen='A tenant from Jianchang who moved to Sha County; styled himself King Who Levels (1448); killed before Yanping (February 1449)',
        nzh='建昌人，徙沙县为佃；1448年称铲平王；1449年二月死于延平城外')
    add(DEN, 'Deng Bosun', '邓伯孙', 1449, 1449, title='title.chieftain', cert='probable', src=SRC_D, nen='Nephew of Deng Maoqi, leading the remnants in 1449',
        nzh='邓茂七之侄，1449年率余众')
    ming_attrs(DEN, 1448, 1449, SRC_D, 'Village cults; no religious programme is recorded', '乡里祠祀；未见宗教号召之记载')
    attr(DEN, 'government_type', 'gov.mon.absolute', '', 1448, 1449, src=SRC_D, nen='A rebel king with officials of his own', nzh='自设官属之起事王')
    attr(DEN, 'capital', 'place.shaxian', 'seat', 1448, 1449, src=SRC_D, nen='The Chenshan stockade by Sha County', nzh='沙县陈山寨')
    d.add_relation(DEN, MING, 'split_from', start=1448, certainty='certain', source=SRC_D, note_en='The Sha County rising (1448)', note_zh='沙县起事（1448年）')
    d.add_relation(DEN, MING, 'merged_into', start=1449, certainty='certain', source=SRC_D, note_en='Suppressed by Ding Xuan and Chen Mao (1449)',
                   note_zh='为丁瑄、陈懋所平（1449年）')
    ev('Deng Maoqi rebellion', '邓茂七之乱', 'evt.revolt', 1448, 1449, [(DEN, 'party', 'start'), (MING, 'party')],
       'Tenants and miners rose in western Fujian under Deng Maoqi, in league with Ye Zongliu\'s miners of the Zhejiang–Fujian–Jiangxi border.',
       '闽西佃户、矿徒随邓茂七起事，与浙闽赣边叶宗留之矿徒相声援。', src=SRC_D)
    ev('Battle of Yanping (1449)', '延平之战（1449年）', 'evt.battle', 1449, 1449, [(DEN, 'party', 'end'), (MING, 'party')],
       'Lured into a second attack on Yanping, Deng Maoqi\'s army was routed by Ding Xuan\'s converging columns and Deng was killed.',
       '邓茂七被诱复攻延平，为丁瑄分道合击所败，邓茂七被斩。', src=MS[165])
    M(ids(DEN)[0], 20, 1448, W + ';' + MS[165], 0.6, 1448,
      'Estimate at 1448: the counties of the Yanping and Tingzhou region of western Fujian held or overrun in 1448 (about 20 thousand km²). Population: '
      'estimate. No count survives and Cliopatria has no shape for it (D11).',
      '1448年之估计：1448年所据或所陷闽西延平、汀州一带诸县（约2万平方公里）。人口：估计。无户口可考，Cliopatria无其图形（D11）。')
    rate(DEN, [dict(
        econ=D_('A tenants\' rising; rents refused and towns plundered.', '佃户起事；抗租并掠诸城。'),
        mil=C_('Took twenty-odd counties and killed two Ming commanders.', '陷二十余县，杀明都指挥、指挥。'),
        cult=C_('No lasting works.', '无传世之作。'),
        tech=TECH_MING,
        gov=C_('A rebel king with officials; no lasting institutions.', '起事王设官属；无持久制度。'),
        soc=C_('Tenants against landlords; "level the injustice of the world".', '佃户抗田主；“铲平天下不平”。'))])
else:
    X(name_en='Deng Maoqi\'s rising', name_zh='邓茂七起事', start=1448, end=1449, outcome='i3', related_polity_id=MING, source=SRC_D,
      reason_en='S120 D3 b. Deng Maoqi of Sha County styled himself King Who Levels, set up officials and took twenty-odd counties (1448) and was killed '
                'before Yanping (February 1449) (Ming shi ch. 165): under about a year with the royal title (I3).',
      reason_zh='S120 D3 b。沙县邓茂七自称铲平王，设官属，陷二十余县（1448年），1449年二月死于延平城外（《明史》卷一百六十五）：称王不足约一年（I3）。')

# ================================================================== 8. Zhang Lian's Feilong, 1560–1562 (D4)
SRC_Z = W + ';' + MS[212]
if SW['D4'] == 'b':
    place('place.baisong', 'Baisong ridge', '柏嵩岭', 'Raoping County', '饶平县', 'The mountain stronghold of Zhang Lian (1560–1562); the point is that of '
          'Raoping County.', '张琏山寨（1560—1562年）；坐标取今饶平县。', '~Raoping County', src=SRC_Z)
    FEI = newp('feilong', fields={'name_en': 'Feilong', 'name_zh': '飞龙', 'qualifier_en': 'Zhang Lian', 'qualifier_zh': '张琏',
                                  'founder_en': 'Zhang Lian', 'founder_zh': '张琏', 'enwiki': ''},
        spans=[{'start': 1560, 'end': 1562, 'certainty': 'disputed', 'source': SRC_Z,
                'note_en': 'From 1560 (S120 D4 b): Zhang Lian of Raoping, leader of the White Fan society, called himself emperor ("Feilong renzhu", Lord of '
                           'Men of the Flying Dragon) with the state name Feilong and the era Zaoli (fourth month of Jiajing 39, 1560), built a palace and '
                           'hundreds of stockades in the mountains and raided Tingzhou, Zhangzhou and Yanping (zhwiki, after Mao Qiling\'s Houjianlu; Li Chongzhi '
                           'doubts the era). The Ming shi calls him a bandit who "took towns for years". Ends 1562: Yu Dayou climbed the Baisong ridge above '
                           'his base, drew him out and seized him (Ming shi ch. 212; zhwiki: fourth month of 1562). The title rests on a later private history '
                           'only (no independent source read). Labelled "Feilong (Zhang Lian)"; zhwiki "張璉 (民變首領)". Evidence tier A (I4 v1.24): first '
                           'contemporary record 1561 (the court\'s order to Yu Dayou).',
                'note_zh': '1560年起（S120 D4 b）：饶平白扇会首领张琏自称“飞龙人主”，国号飞龙，年号造历（嘉靖三十九年四月，1560年），于山中建宫殿大寨及小寨数百，攻汀、漳、延平等地'
                           '（中文维基，据毛奇龄《后鉴录》；李崇智疑其年号）。《明史》称之为“数攻陷城邑，积年不能平”之贼。1562年而止：俞大猷登柏嵩岭俯瞰其巢，诱出擒之（《明史》卷二百十二；'
                           '中文维基：1562年四月）。称号仅见于后世私史（未读到独立来源）。标作“飞龙（张琏）”；中文维基“張璉 (民變首領)”。证据等级A（I4 v1.24）：最早同时代记载为1561年'
                           '（命俞大猷讨之之诏）。'}],
        phases=[P(1560, 1562, 'Reign of Zhang Lian', '张琏时期', 'Short phase: the whole polity (1560–1562).', '短阶段：即整个政权（1560—1562年）。')],
        src=SRC_Z, reason='Feilong (Zhang Lian) 1560–1562, era-name sweep 1368–1644 (G5c; S120 D4 b)')
    add(FEI, 'Zhang Lian', '张琏', 1560, 1562, title='title.emperor', cert='disputed', src=SRC_Z, alt_en='Feilong renzhu', alt_zh='飞龙人主',
        nen='A tenant\'s son and former county clerk of Raoping; leader of the White Fan society; captured by Yu Dayou (1562)', nzh='饶平佃农之子，曾为县库吏；白扇会首领；为俞大猷所擒（1562年）')
    ming_attrs(FEI, 1560, 1562, SRC_Z, 'The White Fan society\'s cult', '白扇会之信仰')
    attr(FEI, 'government_type', 'gov.mon.absolute', '', 1560, 1562, cert='disputed', src=SRC_Z)
    attr(FEI, 'capital', 'place.baisong', 'seat', 1560, 1562, src=SRC_Z, nen='The mountain palace below the Baisong ridge', nzh='柏嵩岭下之山寨宫殿')
    d.add_relation(FEI, MING, 'split_from', start=1560, certainty='disputed', source=SRC_Z)
    d.add_relation(FEI, MING, 'merged_into', start=1562, certainty='certain', source=SRC_Z, note_en='Captured by Yu Dayou', note_zh='为俞大猷所擒')
    M(ids(FEI)[0], 5, 1561, W, 0.1, 1561, 'Estimate: the mountains between Raoping, Dabu and Pinghe (about 5 thousand km²); population: the "over a hundred '
      'thousand" followers of zhwiki. No Cliopatria shape (D11).', '估计：饶平、大埔、平和间山地（约5千平方公里）；人口：中文维基所称“十万余”之众。无Cliopatria图形（D11）。')
    rate(FEI, [dict(econ=D_('Raiding from mountain stockades.', '据山寨劫掠。'), mil=C_('Took towns for years; seized by Yu Dayou.', '数陷城邑；为俞大猷所擒。'),
                    cult=C_('No lasting works.', '无传世之作。'), tech=TECH_MING, gov=D_('A bandit court with a doubtful era.', '寨中称帝，年号存疑。'),
                    soc=C_('Tenants and society members of the Guangdong–Fujian hills.', '粤闽山区佃农与会众。'))])
else:
    X(name_en='Zhang Lian\'s Feilong', name_zh='张琏飞龙', start=1560, end=1562, outcome='i3', related_polity_id=MING, source=SRC_Z,
      reason_en='S120 D4 a. Zhang Lian of Raoping "took towns for years" and was seized by Yu Dayou (Ming shi ch. 212; 1561–1562). His emperor title '
                '"Feilong renzhu", state name Feilong and era Zaoli are known only from a later private history (Mao Qiling\'s Houjianlu, via zhwiki), and '
                'Li Chongzhi reads Zaoli and Longfei as a calendar and a seal legend, not eras; the Ming shi records no proclamation. As with Meng '
                'Haigong (S107 D2), a band without an attested proclaimed state (I3). No independent source for the title could be read.',
      reason_zh='S120 D4 a。饶平张琏“数攻陷城邑，积年不能平”，为俞大猷所擒（《明史》卷二百十二；1561—1562年）。其“飞龙人主”帝号、飞龙国号、造历年号仅见于后世私史（毛奇龄'
                '《后鉴录》，据中文维基），李崇智以造历、龙飞为历法与印文而非年号；《明史》不载其建国。同孟海公（S107 D2），无可考之建国（I3）。未读到其称号之独立来源。')

# ================================================================== 9. Records
# Xinjiang 1864
X(name_en='Siddiq Beg\'s Kashgar', name_zh='思的克据喀什噶尔', start=1864, end=1865, outcome='i3', related_polity_id=YET, source=W + ';' + KUROP,
  reason_en='The Kyrgyz beg Siddiq took the Muslim town of Kashgar in 1864 but could not take its Manchu fort, and with the Dungans called on Kokand '
            'for a khoja; Buzurg Khan and Yakub Beg arrived in January 1865 and put him down (March). No state proclaimed and under a year (I3); the '
            'episode is in Yettishar\'s span note.',
  reason_zh='柯尔克孜伯克思的克1864年取喀什噶尔回城，攻满城不下，与回民同请浩罕遣和卓；1865年1月布素鲁克与阿古柏至，3月制服之。未建国，不足一年（I3）；事见哲德沙尔之时段注。')
X(name_en='Yarkand under the Dungans', name_zh='回民据叶尔羌', start=1864, end=1866, outcome='defer', related_polity_id=YET, source=W + ';' + KUROP,
  reason_en='The Dungan soldiers of Yarkand rose on 26 July 1864 and set up Ghulam Husayn, of a Kabul noble family, as their puppet padishah (enwiki); '
            'Kuropatkin has Abdurrahman ruling the town and Khoja Burhaneddin the fort with the Dungans until Yakub Beg, and counts Yarkand among the '
            'towns that recognised Rashidin of Kucha. Yakub Beg took Yarkand in 1866. Whether it was a polity of its own or under Kucha (I5 V3) needs '
            'Kim (2004), which could not be read; deferred to the Stage 3 close.',
  reason_zh='叶尔羌回兵1864年7月26日起事，立喀布尔贵族古拉姆·侯赛因为傀儡帕迪沙（英文维基）；库罗帕特金记阿布都拉合曼据回城、布尔汉丁和卓与回民据满城至阿古柏来，并以叶尔羌为奉库车热西丁之城。'
            '阿古柏1866年取之。其为独立政权抑或从属库车（I5 V3），须读金浩东（2004）而未得；留待Stage 3结束时定。')
# Ming era-name regimes (zhwiki 中国年号列表, 明朝统治地区其他势力年号)
X(name_en='Tian Jiucheng\'s Han Ming', name_zh='田九成汉明', start=1397, end=1397, outcome='i3', related_polity_id=MING, source=W,
  reason_en='The White Lotus leader Tian Jiucheng of Mian County called himself Emperor of Han Ming with the Red Turban era Longfeng (second month of '
            '1397), took Yangping pass, Lüeyang and Wen County, and was captured by Geng Bingwen (ninth month); his followers under Wang Jingangnu '
            'held out in the mountains to 1409 (zhwiki). Under a year (I3). No independent source could be read.',
  reason_zh='勉县白莲教首田九成自称汉明皇帝，沿用红巾龙凤年号（1397年二月），陷阳平关、略阳、文县，为耿炳文所擒（九月）；余众随王金刚奴据山至1409年（中文维基）。不足一年（I3）。未读到独立来源。')
X(name_en='Chen Jianhu\'s Taiping', name_zh='陈鉴胡太平国', start=1448, end=1449, outcome='i3', related_polity_id=MING, source=W,
  reason_en='The miner Chen Jianhu broke with Ye Zongliu (1448), joined Deng Maoqi, took Songyang and Longquan, called himself King of the State of '
            'Taiping with the era Taiding, and surrendered in 1449 (zhwiki; Li Chongzhi: to the fourth or sixth month). Under about a year as a king, '
            'within Deng Maoqi\'s rising (I3). No independent source could be read.',
  reason_zh='矿徒陈鉴胡与叶宗留不合（1448年），投邓茂七，陷松阳、龙泉，自称太平国王，年号泰定，1449年受招抚（中文维基；李崇智：至四月或六月）。称王不足约一年，属邓茂七之乱（I3）。未读到独立来源。')
X(name_en='Huang Xiaoyang\'s Dongyang', name_zh='黄萧养东阳', start=1449, end=1450, outcome='i3', related_polity_id=MING, source=W + ';' + MS[11] + ';' + MS[172],
  reason_en='Huang Xiaoyang broke out of the Guangzhou prison (third month of 1449), destroyed Zhang An\'s fleet (ninth month) and besieged Guangzhou, '
            'calling himself King Who Obeys the People (or King of Dongyang) with the era Dongyang at the old Southern Han palace; Dong Xing\'s army '
            'killed him in the fifth month of 1450 (Ming shi ch. 11, 172). About eight months with a royal title, no city held (I3; S107 rule).',
  reason_zh='黄萧养越广州狱（1449年三月），破张安水师（九月），围广州，于南汉离宫故址称顺民天王（或东阳王），年号东阳；1450年五月为董兴所杀（《明史》卷十一、一百七十二）。'
            '称王约八个月，未据城（I3；S107规则）。')
X(name_en='Li Tianbao\'s rising', name_zh='李添保起事', start=1460, end=1460, outcome='i3', related_polity_id=MING, source=W + ';' + MS[166],
  reason_en='Li Tianbao of Macheng, a tax fugitive among the Miao, claimed descent from Tang Taizong and "usurped the title of king" with the era Wulie '
            '(1460), raiding Wugang; Li Zhen defeated and captured him (Ming shi ch. 166). Under a year (I3).',
  reason_zh='麻城逃赋入苗之李添保，伪称唐太宗之后，“僭王，建元武烈”（1460年），掠武冈；李震破而擒之（《明史》卷一百六十六）。不足一年（I3）。')
X(name_en='Liu Tong\'s Han', name_zh='刘通汉', start=1465, end=1466, outcome='i3', related_polity_id=MING, source=W + ';' + MS[172] + ';' + MS[178],
  reason_en='Liu Tong ("Liu Qianjin") led the refugees of the Jing–Xiang mountains as King of Han with the era Desheng (1465), attacked Xiangyang and '
            'Dengzhou and was killed in the fifth month of 1466 (zhwiki); the Ming shi files him with Shi Long as chiefs of "the Jing–Xiang refugees '
            'massing" (ch. 172). A roving refugee band without a held territory (I3).',
  reason_zh='刘通（刘千斤）以荆襄流民称汉王，年号德胜（1465年），攻襄阳、邓州，1466年五月阵亡（中文维基）；《明史》以之与石龙为“荆、襄流民啸聚”之魁（卷一百七十二）。流民之众，无据守之地（I3）。')
X(name_en='Li Yuan\'s King Ping', name_zh='李原平王', start=1470, end=1471, outcome='i3', related_polity_id=MING, source=MS[178],
  reason_en='Li Yuan ("Li Huzi"), of Liu Tong\'s band, "falsely styled himself King Ping" among the Jing–Xiang refugees with Xiao Wang Hong and Wang Biao, '
            'raiding Nanzhang, Fang, Neixiang and Weinan; Xiang Zhong dispersed the refugees and captured him at Zhushan (1470–1471; Ming shi ch. 178). '
            'A refugee band without a held territory (I3).',
  reason_zh='刘通余党李原（李胡子）“伪称平王”，与小王洪、王彪掠南漳、房、内乡、渭南诸县；项忠招散流民，于竹山擒之（1470—1471年；《明史》卷一百七十八）。流民之众，无据守之地（I3）。')
X(name_en='Prince of Ning\'s rebellion', name_zh='宁王之乱', start=1519, end=1519, outcome='i3', related_polity_id=MING, source=W + ';' + MS[117],
  reason_en='Zhu Chenhao, Prince of Ning, rose at Nanchang (1519), planning the era Shunde, and was captured by Wang Shouren: "from his rising to his '
            'defeat, forty-three days" (Ming shi ch. 117). I3.',
  reason_zh='宁王朱宸濠于南昌起兵（1519年），拟元顺德，为王守仁所擒：“自举事至败，盖四十有三日”（《明史》卷一百十七）。I3。')
X(name_en='Cai Boguan\'s Great Tang', name_zh='蔡伯贯大唐', start=1565, end=1566, outcome='i3', related_polity_id=MING, source=W + ';' + MS[206],
  reason_en='The White Lotus adept Cai Boguan of Dazu proclaimed the state of Great Tang with the era Dabao (end of 1565), took seven towns around Hechuan '
            'and Dazu, and was captured in the first month of 1566 (Ming shi ch. 206): thirty-six days (I3).',
  reason_zh='大足白莲教徒蔡伯贯建国号大唐，年号大宝（1565年底），连克合川、大足等七城，1566年正月就擒（《明史》卷二百零六）：三十六日（I3）。')
X(name_en='Song Wanhua\'s Luodian', name_zh='宋万化罗甸', start=1622, end=1622, outcome='i3', related_polity_id=NEW.get('shuixi', MING), source=MS[316],
  reason_en='Song Wanhua, former commissioner\'s heir of Shuidong, joined An Bangyan, took Longli with the Miao and "called himself King of Luodian" '
            '(second month of 1622); Wang Sanshan\'s campaign captured him within the year (Ming shi ch. 316; zhwiki "奢安之亂"). I3.',
  reason_zh='水东故宣慰土舍宋万化助安邦彦，率苗陷龙里，“自称罗甸王”（1622年二月）；王三善进兵，年内擒之（《明史》卷三百十六；中文维基“奢安之亂”）。I3。')
X(name_en='Xu Hongru\'s rising', name_zh='徐鸿儒起事', start=1622, end=1622, outcome='i3', related_polity_id=MING, source=W + ';' + MS[257],
  reason_en='The White Lotus leader Xu Hongru of Juye called himself Emperor Zhongxing Fulie with the era Dacheng Xingsheng (fifth month of 1622), took '
            'Yuncheng, Zou, Teng and Yi, and was destroyed in the tenth month (Ming shi ch. 257; zhwiki). About six months (I3).',
  reason_zh='钜野白莲教首徐鸿儒自号中兴福烈帝，称大成兴胜元年（1622年五月），陷郓城、邹、滕、峄，十月败灭（《明史》卷二百五十七；中文维基）。约六个月（I3）。')
X(name_en='Gao Yingxiang\'s Chuang Wang', name_zh='高迎祥闯王', start=1628, end=1636, outcome='i3', related_polity_id=MING, source=W + ';' + MS[309],
  reason_en='Gao Yingxiang of Ansai called himself Chuang Wang (1628), with Wang Daliang styling himself King of Daliang (killed 1629), and by the '
            'zhwiki era lists used the era Xingwu (1635–1636) until captured (seventh month of 1636) (Ming shi ch. 309). A roving army that held no '
            'territory (I3); his nephew Li Zicheng\'s Great Shun (P00837) is in the data.',
  reason_zh='安塞高迎祥自称闯王（1628年），王大梁自称大梁王（1629年被斩），据中文维基年号表用兴武（1635—1636年），1636年七月被擒（《明史》卷三百零九）。流动之军，无据守之地（I3）；'
            '其甥李自成之大顺（P00837）已在数据中。')
X(name_en='Zhang Puwei\'s rising', name_zh='张普薇起事', start=1637, end=1638, outcome='i3', related_polity_id=MING, source=W,
  reason_en='Zhang Puwei of Yanshan, leader of the Mimi sect, rose with the era Tianyun (1637), attacked Nanfeng (second month of 1638) and was captured '
            'and killed in the fourth month of 1638 (zhwiki). Under a year with an era and no state name (I3). No independent source could be read.',
  reason_zh='铅山密密教首张普薇起事，改元天运（1637年），攻南丰（1638年二月），四月被擒杀（中文维基）。建元不足一年，无国号（I3）。未读到独立来源。')

d.save()
print('S120 new polities:', NEW, 'switches:', SW)
